'use strict';

// Le compas : un tracé, des mesures. Le geste est la mesure elle-même (poser les pointes, compter, tourner
// la flèche), puis le verdict. Seuils et normes : collège de cardiologie, item 231 ; ST et onde Q : 4e
// définition universelle de l’infarctus (2018). Une mesure n’est jamais demandée là où elle se discute.
{
  const $ = (id) => document.getElementById(id);
  const toile = $('toile'),
    c = toile.getContext('2d');
  const ORANGE = '#ffb45c',
    VERT = '#5fdc9a',
    ROUGE = '#ff7d8c',
    ENCRE = '#e8edf8',
    PALE = '#9fb0d0',
    BLEU = '#8fd0ff',
    FOND = '#070b16';
  const fr = (x, n = 0) =>
    (Math.abs(x) < 0.05 && n ? 0 : x)
      .toLocaleString('fr-FR', { minimumFractionDigits: 0, maximumFractionDigits: n })
      .replace('-', '−');
  const pluriel = (n, mot) => (Math.abs(n) >= 2 ? mot.replace(/(\S+)/g, '$1s') : mot);

  // ---------- Lire le tracé ----------
  // La tension d’une dérivation à un instant, en millivolts.
  const tension = (x, d, t) => {
    if (!x.vrai) return x.coeur.valeur(d, t);
    const y = x.trace.signaux[d],
      i = Math.max(0, Math.min(y.length - 1.001, t * x.trace.cadence)),
      k = Math.floor(i);
    return y[k] + (y[k + 1] - y[k]) * (i - k);
  };
  const PAS = 0.002;
  // Une onde naît et meurt un peu après et un peu avant dans une dérivation seule : on accepte les deux.
  function debutVisible(x, d, t) {
    const y0 = tension(x, d, t);
    for (let u = 0; u < 0.05; u += PAS)
      if (Math.abs(tension(x, d, t + u) - y0) > 0.035) return t + u;
    return t + 0.05;
  }
  function finQrs(x, d, b) {
    const pente = (t) => Math.abs(tension(x, d, t + PAS) - tension(x, d, t - PAS)) / (2 * PAS);
    let max = 0;
    for (let t = b.t; t < b.t + b.qrs; t += PAS) max = Math.max(max, pente(t));
    for (let t = b.t + b.qrs + 0.012; t > b.t + b.qrs * 0.5; t -= PAS)
      if (pente(t) > Math.max(1.6, 0.09 * max)) return t;
    return b.t + b.qrs;
  }
  function finT(x, d, b) {
    const fin = b.t + b.qt,
      y0 = tension(x, d, fin + 0.03);
    for (let t = fin + 0.02; t > fin - 0.12; t -= PAS)
      if (Math.abs(tension(x, d, t) - y0) > 0.045) return t;
    return fin;
  }
  const extremes = (x, d, de, a) => {
    let min = Infinity,
      max = -Infinity,
      ouMin = de,
      ouMax = de;
    for (let t = de; t <= a; t += PAS) {
      const v = tension(x, d, t);
      if (v < min) [min, ouMin] = [v, t];
      if (v > max) [max, ouMax] = [v, t];
    }
    return { min, max, ouMin, ouMax };
  };
  const ondePde = (x, b) =>
    x.coeur.ondes.find(
      (o) => o.genre === 'P' && o.debut < b.t && Math.abs(b.t - b.pr - o.debut) < 0.012,
    );
  const principaux = (x) => {
    const l = x.coeur.battements.filter((b) => b.t > 0.35 && b.t + b.qt < 9.9),
      sinus = l.filter((b) => b.origine === 'sinus');
    return sinus.length * 2 >= l.length ? sinus : l;
  };
  // La dérivation où l’onde se lit le mieux.
  const meilleure = (liste, note) => liste.map((d) => [note(d), d]).sort((a, b) => a[0] - b[0])[0];
  const milieu = (l) => l[Math.floor(l.length / 2)];

  // ---------- Les mesures ----------
  // « preparer » rend ce qu’il faut montrer et où sont les bonnes pointes, ou null si la mesure se discute.
  const classe3 = (bas, haut, noms) => (v) => (v < bas ? noms[0] : v > haut ? noms[2] : noms[1]);
  const mesures = {
    fc: {
      question: 'Mesure la fréquence',
      geste: 'Une pointe sur un QRS, l’autre sur le suivant.',
      bornes: ['sur un QRS', 'sur le QRS suivant, au même endroit'],
      classes: [
        ['lente', 'Bradycardie'],
        ['normale', 'Normale'],
        ['rapide', 'Tachycardie'],
      ],
      classer: classe3(50, 100, ['lente', 'normale', 'rapide']),
      tolerance: [0.04, 0.03, 0.02],
      outil: 'intervalle',
      preparer(x) {
        if (!x.lecture.regulier) return null;
        const cycle = 60 / x.lecture.frequence,
          [, d] = meilleure(['D2', 'V5', 'V1', 'D1'], (d) => {
            const { min, max } = extremes(x, d, 2, 2 + cycle);
            return -(max - min) - (d === 'D2' ? 0.6 : 0);
          }),
          l = principaux(x).filter((b, i, t) => t[i + 1]),
          tous = x.coeur.battements,
          paires = l.map((b) => [b, tous[tous.indexOf(b) + 1]]).filter(([, s]) => s),
          sommet = (b) => {
            const { min, max, ouMin, ouMax } = extremes(x, d, b.t, b.t + b.qrs);
            return max > -min * 0.8 ? ouMax : ouMin;
          };
        return {
          derivation: d,
          duree: Math.max(2, cycle * 1.45),
          cibles: paires.map(([b, s]) => ({ a: [sommet(b)], b: [sommet(s)], b1: b, b2: s })),
          // Deux points semblables de deux QRS voisins : le début, le sommet ou la pointe basse.
          convient: (de, a, tol, { b1, b2 }) => {
            const place = (t, b) => t > b.t - tol && t < b.t + b.qrs + tol;
            return [place(de, b1), place(a, b2) && Math.abs(a - de - (b2.t - b1.t)) <= tol];
          },
          valeur: x.lecture.frequence,
        };
      },
      lire(ecart, cran) {
        const carreaux = Math.round(ecart / 0.02) / 10; // grands carreaux, au dixième
        return {
          valeur: 60 / ecart,
          texte:
            `${fr(carreaux, 1)} ${carreaux >= 2 ? 'grands carreaux' : 'grand carreau'}` +
            (cran < 2 ? `, 300 ÷ ${fr(carreaux, 1)} = ${fr(300 / carreaux)}/min` : ''),
        };
      },
      dire: (v) => `300 ÷ ${fr(300 / v, 1)} grands carreaux = ${fr(v)}/min`,
    },
    irr: {
      question: 'Compte les QRS de ces 6 secondes',
      geste: 'Le rythme est irrégulier : touche chaque QRS.',
      classes: [
        ['lente', 'Bradycardie'],
        ['normale', 'Normale'],
        ['rapide', 'Tachycardie'],
      ],
      classer: classe3(50, 100, ['lente', 'normale', 'rapide']),
      outil: 'compter',
      preparer(x) {
        const l = x.coeur.battements.filter((b) => b.t >= 0 && b.t + b.qrs <= 10);
        // Six secondes dont les bords ne coupent aucun QRS.
        for (let de = 0.4; de <= 3.8; de += 0.1) {
          const dedans = l.filter((b) => b.t >= de && b.t + b.qrs <= de + 6),
            propre = l.every(
              (b) =>
                (b.t > de + 0.1 || b.t + b.qrs < de - 0.06) &&
                (b.t + b.qrs < de + 5.9 || b.t > de + 6.06),
            );
          if (!propre || dedans.length < 2) continue;
          const v = dedans.length * 10;
          if (mesures.irr.classer(v) !== mesures.irr.classer(x.lecture.frequence)) continue;
          if (v === 50 || v === 100) continue;
          const [, d] = meilleure(['D2', 'V5', 'V1'], (d) => {
            const { min, max } = extremes(x, d, 1, 4);
            return -(max - min) - (d === 'D2' ? 0.6 : 0);
          });
          return { derivation: d, de, battements: dedans, valeur: v };
        }
        return null;
      },
      dire: (v) => `${v / 10} QRS en 6 secondes, × 10 = ${v}/min`,
    },
    pr: {
      question: 'Mesure le PR',
      geste: 'Du début de P au début du QRS.',
      bornes: ['au début de P', 'au début du QRS'],
      classes: [
        ['court', 'Court'],
        ['normal', 'Normal'],
        ['long', 'Long'],
      ],
      classer: classe3(120, 200, ['court', 'normal', 'long']),
      tolerance: [0.036, 0.028, 0.02],
      outil: 'intervalle',
      preparer(x) {
        const l = principaux(x).filter((b) => b.pr && ondePde(x, b));
        if (!l.length || x.lecture.pr === null) return null;
        const b = milieu(l),
          o = ondePde(x, b),
          [note, d] = meilleure(['D2', 'V1', 'V2', 'D1', 'V5'], (d) => {
            const p = extremes(x, d, o.debut, o.fin),
              haut = Math.max(p.max - tension(x, d, o.debut), tension(x, d, o.debut) - p.min);
            return (
              (haut < 0.09 ? 3 : 0) +
              (debutVisible(x, d, b.t) - b.t) * 60 -
              Math.min(haut, 0.15) * 4 +
              (d === 'D2' ? -0.4 : 0)
            );
          });
        if (note > 2) return null;
        return {
          derivation: d,
          duree: Math.max(1.05, b.pr + 0.75),
          cibles: l.map((b) => ({
            a: [b.t - b.pr, debutVisible(x, d, b.t - b.pr)],
            b: [b.t, debutVisible(x, d, b.t)],
          })),
          valeur: x.lecture.pr,
        };
      },
      dire: (v) => `PR de ${fr(Math.round(v / 10) * 10)} ms`,
      norme: { court: 'moins de 120', normal: 'entre 120 et 200', long: 'plus de 200' },
    },
    qrs: {
      question: 'Mesure la durée du QRS',
      geste: 'De la première déflexion au point J.',
      bornes: ['au début du QRS', 'à la fin du QRS'],
      classes: [
        ['normal', 'Normal'],
        ['large', 'Large'],
      ],
      classer: (v) => (v >= 120 ? 'large' : 'normal'),
      tolerance: [0.03, 0.022, 0.017],
      outil: 'intervalle',
      preparer(x) {
        const l = principaux(x),
          b = milieu(l),
          [note, d] = meilleure(['D2', 'V1', 'V2', 'V5', 'V6', 'D1', 'aVF'], (d) => {
            const { min, max } = extremes(x, d, b.t, b.t + b.qrs);
            return (
              (debutVisible(x, d, b.t) - b.t + Math.abs(b.t + b.qrs - finQrs(x, d, b))) * 60 +
              (max - min < 0.5 ? 2 : 0) +
              (max - min > 2.6 ? 0.5 : 0)
            );
          });
        if (note > 1.6) return null;
        return {
          derivation: d,
          duree: Math.max(0.8, b.qrs + 0.6),
          cibles: l.map((b) => ({
            a: [b.t, debutVisible(x, d, b.t)],
            b: [finQrs(x, d, b), b.t + b.qrs],
          })),
          valeur: x.lecture.qrs,
        };
      },
      dire: (v) => `QRS de ${fr(Math.round(v / 10) * 10)} ms`,
      norme: { normal: 'moins de 120', large: '120 ou plus' },
    },
    axe: {
      question: 'Tourne la flèche vers l’axe du QRS',
      geste: 'Vers les dérivations où le QRS est positif.',
      classes: [
        ['gauche', 'Gauche'],
        ['normal', 'Normal'],
        ['droit', 'Droit'],
      ],
      classer: (v) => (v > 90 ? 'droit' : v < -30 ? 'gauche' : 'normal'),
      tolerance: [30, 24, 18],
      outil: 'cadran',
      preparer(x) {
        const { signes } = x,
          b = milieu(principaux(x).filter((b) => b.t > 0.6 && b.t + b.qt < 9.6));
        // Un bloc droit, un infarctus ou un QRS presque nul : l’axe s’y discute.
        if (!b || (signes?.aspectDroit && x.lecture.qrs >= 110) || signes?.susDecalage) return null;
        const net = (d) => {
            const y0 = tension(x, d, b.t),
              { min, max } = extremes(x, d, b.t, b.t + b.qrs);
            return Math.max(0, max - y0) + Math.min(0, min - y0);
          },
          n1 = net('D1'),
          nf = net('aVF'),
          vu = (Math.atan2((nf * 2) / Math.sqrt(3), n1) * 180) / Math.PI,
          { axe } = x.lecture,
          ecart = Math.abs(((vu - axe + 540) % 360) - 180);
        if (axe === null || ecart > 12 || Math.hypot(n1, nf) < 0.45) return null;
        return { valeur: axe, vu, battement: b, net: { D1: n1, aVF: nf, D2: net('D2') } };
      },
      dire: (v, { net }) =>
        `D1 ${net.D1 >= 0 ? 'positif' : 'négatif'}, aVF ${net.aVF >= 0 ? 'positif' : 'négatif'}` +
        `${net.D1 >= 0 && net.aVF < 0 ? `, D2 ${net.D2 >= 0 ? 'positif' : 'négatif'}` : ''} : ` +
        `axe à ${fr(Math.round(v / 5) * 5)}°`,
      norme: { gauche: 'au-delà de −30°', normal: 'entre −30° et +90°', droit: 'au-delà de +90°' },
      noms: { gauche: 'dévié à gauche', normal: 'normal', droit: 'dévié à droite' },
    },
    qtc: {
      question: 'Mesure le QT, juge le QTc',
      geste: 'Du début du QRS à la fin de T.',
      bornes: ['au début du QRS', 'à la fin de T'],
      classes: [
        ['court', 'Court'],
        ['normal', 'Normal'],
        ['long', 'Long'],
      ],
      classer: classe3(350, 450, ['court', 'normal', 'long']),
      tolerance: [0.045, 0.036, 0.026],
      outil: 'intervalle',
      preparer(x) {
        const { lecture } = x,
          l = principaux(x).filter((b) => b.t + b.qt < 9.5);
        if (!l.length || !lecture.qt || lecture.qrs >= 120 || !lecture.regulier) return null;
        if (lecture.frequence > 104 || lecture.frequence < 44) return null;
        const b = milieu(l),
          [note, d] = meilleure(['D2', 'V5', 'V4', 'V2', 'V3', 'D1'], (d) => {
            const { min, max } = extremes(x, d, b.t + b.qrs + 0.08, b.t + b.qt),
              y0 = tension(x, d, b.t + b.qt),
              haut = Math.max(max - y0, y0 - min);
            return (
              (haut < 0.2 ? 3 : 0) -
              Math.min(haut, 0.45) +
              Math.abs(finT(x, d, b) - b.t - b.qt) * 25 +
              (d === 'D2' ? -0.2 : 0)
            );
          });
        if (note > 1.5) return null;
        const rr = 60 / lecture.frequence;
        return {
          derivation: d,
          duree: Math.max(1.15, b.qt + 0.55),
          cibles: l.map((b) => ({
            a: [b.t, debutVisible(x, d, b.t)],
            b: [finT(x, d, b), b.t + b.qt],
          })),
          rr,
          valeur: lecture.qtc,
          qt: lecture.qt,
        };
      },
      lire(ecart, cran, { rr }) {
        const qt = Math.round(ecart * 100) * 10,
          racine = Math.round(Math.sqrt(rr) * 100) / 100,
          valeur = Math.round(qt / racine);
        return {
          valeur,
          texte:
            cran < 2
              ? `QT ${qt} ms ÷ √RR ${fr(racine, 2)} = ${valeur} ms`
              : `QT ${qt} ms, RR ${fr(rr, 2)} s (√ = ${fr(racine, 2)})`,
        };
      },
      dire: (v, { qt, rr }) =>
        `QTc = ${fr(Math.round(qt / 10) * 10)} ÷ ${fr(Math.sqrt(rr), 2)} = ${fr(Math.round(v / 5) * 5)} ms`,
      norme: {
        court: 'moins de 350',
        normal: 'jusqu’à 440 homme, 460 femme',
        long: 'plus de 440 homme, 460 femme',
      },
    },
    dp: {
      question: 'Mesure la durée de P',
      geste: 'Du début à la fin de P.',
      bornes: ['au début de P', 'à la fin de P'],
      classes: [
        ['normale', 'Normale'],
        ['longue', 'Allongée'],
      ],
      classer: (v) => (v > 120 ? 'longue' : 'normale'),
      tolerance: [0.028, 0.022, 0.018],
      outil: 'intervalle',
      preparer(x) {
        const l = principaux(x).filter((b) => b.pr && ondePde(x, b));
        if (!l.length || !x.lecture.p?.duree) return null;
        const b = milieu(l),
          o = ondePde(x, b),
          bords = (d, o) => {
            const y0 = tension(x, d, o.debut),
              y1 = tension(x, d, o.fin);
            let a = o.debut,
              z = o.fin;
            while (a < o.debut + 0.05 && Math.abs(tension(x, d, a) - y0) < 0.018) a += PAS;
            while (z > o.fin - 0.05 && Math.abs(tension(x, d, z) - y1) < 0.018) z -= PAS;
            return [a, z];
          },
          [note, d] = meilleure(['D2', 'D1', 'aVF', 'V1', 'V2'], (d) => {
            const p = extremes(x, d, o.debut, o.fin),
              [a, z] = bords(d, o);
            return (
              (a - o.debut + o.fin - z) * 50 +
              (p.max - p.min < 0.1 ? 3 : 0) +
              (d === 'D2' ? -0.5 : 0)
            );
          });
        if (note > 1.8) return null;
        return {
          derivation: d,
          duree: 0.75,
          vertical: [0.35, 0.35],
          cibles: l.map((b) => {
            const o = ondePde(x, b),
              [a, z] = bords(d, o);
            return { a: [o.debut, a], b: [z, o.fin] };
          }),
          valeur: x.lecture.p.duree * 1000,
        };
      },
      dire: (v) => `P dure ${fr(Math.round(v / 5) * 5)} ms`,
      norme: { normale: 'jusqu’à 120', longue: 'plus de 120' },
    },
    hp: {
      question: 'Mesure la hauteur de P',
      geste: 'De la ligne de base au sommet de P.',
      bornes: ['sur la ligne de base', 'au sommet de P'],
      classes: [
        ['normale', 'Normale'],
        ['haute', 'Trop haute'],
      ],
      classer: (v) => (v > 2.5 ? 'haute' : 'normale'),
      tolerance: [0.8, 0.65, 0.5], // en millimètres
      outil: 'hauteur',
      preparer(x) {
        const l = principaux(x).filter((b) => b.pr && ondePde(x, b));
        if (!l.length || !x.lecture.p?.D2) return null;
        const b = milieu(l),
          o = ondePde(x, b),
          y0 = tension(x, 'D2', o.debut);
        return {
          panneaux: [
            {
              derivation: 'D2',
              centre: (o.debut + o.fin) / 2,
              duree: 0.62,
              vertical: [0.45, 0.35],
              bas: y0,
              haut: y0 + x.lecture.p.D2.max,
            },
          ],
          valeur: x.lecture.p.D2.max * 10,
        };
      },
      dire: (v) => `P haute de ${fr(Math.round(v * 2) / 2, 1)} mm en D2`,
      norme: { normale: 'jusqu’à 2,5', haute: 'plus de 2,5' },
    },
    sokolow: {
      question: 'Mesure l’indice de Sokolow',
      geste: 'Le creux de S en V1, le sommet de R en V5 ou V6.',
      bornes: ['sur la ligne de base', 'au bout de l’onde'],
      classes: [
        ['normal', 'Normal'],
        ['haut', 'Augmenté'],
      ],
      classer: (v) => (v > 35 ? 'haut' : 'normal'),
      tolerance: [1.8, 1.4, 1.1],
      outil: 'hauteur',
      preparer(x) {
        const { d } = x.lecture;
        if (!d || x.lecture.qrs >= 118) return null;
        const b = milieu(principaux(x)),
          s = Math.min(d.V1.s, d.V1.q),
          gauche = d.V5.r >= d.V6.r ? 'V5' : 'V6',
          r = d[gauche].r,
          y1 = tension(x, 'V1', b.t),
          y5 = tension(x, gauche, b.t);
        if (-s < 0.35 || r < 0.5) return null;
        return {
          panneaux: [
            {
              derivation: 'V1',
              centre: b.t + 0.12,
              duree: 0.7,
              vertical: [0.8, -s + 0.4],
              bas: y1,
              haut: y1 + s,
              onde: 'S',
            },
            {
              derivation: gauche,
              centre: b.t + 0.12,
              duree: 0.7,
              vertical: [r + 0.4, 0.8],
              bas: y5,
              haut: y5 + r,
              onde: 'R',
            },
          ],
          valeur: (r - s) * 10,
          parts: [-s * 10, r * 10],
          gauche,
        };
      },
      dire: (v, { parts, gauche }) =>
        `S de V1 + R de ${gauche} = ${fr(Math.round(parts[0]))} + ${fr(Math.round(parts[1]))} = ${fr(Math.round(parts[0]) + Math.round(parts[1]))} mm`,
      norme: { normal: 'jusqu’à 35', haut: 'plus de 35' },
      noms: { normal: 'normal', haut: 'augmenté' },
    },
    st: {
      question: 'Mesure le décalage de ST',
      geste: 'Pose la pointe sur le point J.',
      bornes: ['sur le point J, à la fin du QRS'],
      classes: [
        ['sous', 'Sous-décalage'],
        ['normal', 'Normal'],
        ['sus', 'Sus-décalage'],
      ],
      classer: (v, { derivation }) =>
        v >= (/V[23]/.test(derivation) ? 2 : 1) ? 'sus' : v <= -0.5 ? 'sous' : 'normal',
      tolerance: [0.032, 0.026, 0.02],
      outil: 'curseur',
      preparer(x, { notion }) {
        const { signes, lecture } = x,
          b = milieu(principaux(x)),
          sorte = notion.classe,
          deriv = ECG.derivations.filter((d) => {
            if (d === 'aVR') return false;
            const { j } = lecture.d[d],
              { min, max } = extremes(x, d, b.t, b.t + b.qrs);
            if (max - min < 0.4) return false;
            if (sorte === 'sus')
              return signes.sus[d] === true && j >= (/V[23]/.test(d) ? 0.22 : 0.115);
            if (sorte === 'sous') return signes.sous[d] === true && j <= -0.075;
            // Un millimètre en V2 ou V3 est normal : c’est le piège de cette mesure.
            return (
              signes.sus[d] === false &&
              signes.sous[d] === false &&
              j > -0.03 &&
              j < (/V[23]/.test(d) ? 0.15 : 0.06)
            );
          });
        if (!deriv.length) return null;
        const piege = sorte === 'normal' && deriv.filter((d) => lecture.d[d].j >= 0.07),
          d = (piege?.length ? piege : deriv)[
            Math.floor(x.graine % (piege?.length || deriv.length))
          ];
        return {
          derivation: d,
          duree: 1,
          cibles: principaux(x).map((b) => ({
            a: [finQrs(x, d, b), b.t + b.qrs],
            base: tension(x, d, b.t),
          })),
          valeur: lecture.d[d].j * 10,
        };
      },
      dire: (v, { derivation }) =>
        `Point J à ${v >= 0.25 ? '+' : ''}${fr(Math.round(v * 2) / 2, 1)} mm en ${derivation}`,
      norme: {
        sous: '0,5 mm ou plus vers le bas',
        normal: 'seuil : 2 mm en V2 et V3, 1 mm ailleurs',
        sus: 'au moins 2 mm en V2 et V3, 1 mm ailleurs',
      },
      noms: { sous: 'sous-décalage', normal: 'normal', sus: 'sus-décalage' },
    },
    q: {
      question: 'Mesure l’onde Q',
      geste: 'Du début à la fin du premier creux.',
      bornes: ['au début de Q', 'à la fin de Q'],
      classes: [
        ['fine', 'Physiologique'],
        ['large', 'De nécrose'],
      ],
      classer: (v) => (v >= 30 ? 'large' : 'fine'),
      tolerance: [0.014, 0.012, 0.01],
      outil: 'intervalle',
      preparer(x, { notion }) {
        const { d } = x.lecture,
          deriv = ['D3', 'aVF', 'D2'].filter((n) => {
            const { q, dureeQ, r, qs } = d[n];
            if (qs || r < 0.12) return false;
            return notion.classe === 'large'
              ? dureeQ >= 0.038 && dureeQ < 0.075 && q < -0.12
              : dureeQ >= 0.012 && dureeQ <= 0.022 && q <= -0.055;
          });
        if (!deriv.length) return null;
        const n = deriv[x.graine % deriv.length],
          l = principaux(x),
          b = milieu(l),
          // Le retour à la ligne de base, là où R commence.
          retour = (b) => {
            const y0 = tension(x, n, b.t),
              { ouMin } = extremes(x, n, b.t, b.t + d[n].dureeQ + 0.01);
            let t = ouMin;
            while (t < b.t + 0.09 && tension(x, n, t) < y0) t += PAS;
            return t;
          },
          debut = (b) => {
            const y0 = tension(x, n, b.t);
            let t = b.t;
            while (t < b.t + 0.04 && tension(x, n, t) > y0 - 0.02) t += PAS;
            return t - PAS;
          },
          [min, max] = notion.classe === 'large' ? [0.034, 0.1] : [0.01, 0.026];
        // Sur chaque battement, une onde Q qui commence, descend et revient vraiment.
        if (l.some((b) => retour(b) - debut(b) < min || retour(b) - debut(b) > max)) return null;
        return {
          derivation: n,
          duree: 0.55,
          cibles: l.map((b) => ({ a: [debut(b)], b: [retour(b)] })),
          valeur: (retour(b) - debut(b)) * 1000,
        };
      },
      dire: (v, { derivation }) => `Q de ${fr(Math.round(v / 5) * 5)} ms en ${derivation}`,
      norme: { fine: 'moins de 30, elle est normale', large: '30 ou plus, et 1 mm de profondeur' },
      noms: { fine: 'physiologique', large: 'nécrose' },
    },
  };
  // Durée lue entre deux pointes : des petits carreaux, et les millisecondes tant que l’aide est là.
  const lireDuree = (ecart, cran) => {
    const petits = Math.round((ecart / 0.04) * 4) / 4;
    return {
      valeur: ecart * 1000,
      texte:
        `${fr(petits, 2)} ${pluriel(petits, 'petit carreau').replace('carreaus', 'carreaux')}` +
        (cran < 2 ? ` = ${fr(Math.round(petits * 40))} ms` : ''),
    };
  };

  // ---------- Notions et niveaux ----------
  const notion = (id, mesure, classe, nom, retenir, cas, avec, reels, accepte) => {
    const n = { id, mesure, classe, nom, retenir, cas, avec, reels };
    // Un vrai ECG ne sert que si la mesure s’y lit sans discussion.
    if (accepte)
      n.accepte = (r) => {
        if (!accepte(r)) return false;
        const plan = mesures[mesure].preparer(r, { notion: n });
        return !!plan && mesures[mesure].classer(plan.valeur, plan) === classe;
      };
    return n;
  };
  // Selon la netteté, une plage large ou serrée autour du seuil : [franc, moyen, limite].
  const selon = (franc, ...plages) => plages[franc];
  const SINUS = ['normal'];
  const niveaux = [
    {
      id: 'frequence',
      nom: 'Rythme régulier',
      depart: 'Entre deux QRS, compte les grands carreaux. Fréquence = 300 ÷ ce nombre.',
      morceau: 0,
      notions: [
        notion(
          'fc-lente',
          'fc',
          'lente',
          'Bradycardie',
          'Moins de 50/min : plus de 6 grands carreaux.',
          ['bradycardieSinusale', 'bavCompletFin'],
          (e, f) => ({ fc: selon(f, e(36, 42), e(38, 46), e(41, 46)) }),
          ['bradycardieSinusale'],
          (r) => r.lecture.frequence <= 47,
        ),
        notion(
          'fc-normale',
          'fc',
          'normale',
          'Fréquence normale',
          'De 50 à 100/min : entre 6 et 3 grands carreaux.',
          ['normal', 'bav1', 'blocGauche'],
          (e, f) => ({ fc: selon(f, e(62, 86), e(60, 92), e(59, 94)) }),
          ['normal'],
          (r) => r.lecture.frequence >= 58 && r.lecture.frequence <= 92,
        ),
        notion(
          'fc-rapide',
          'fc',
          'rapide',
          'Tachycardie',
          'Plus de 100/min : moins de 3 grands carreaux.',
          ['tachycardieSinusale', 'jonctionnelle'],
          (e, f) => ({ fc: selon(f, e(116, 142), e(110, 138), e(108, 120)) }),
          ['tachycardieSinusale'],
          (r) => r.lecture.frequence >= 108,
        ),
      ],
    },
    {
      id: 'irregulier',
      nom: 'Rythme irrégulier',
      depart: '6 secondes font 30 grands carreaux. Fréquence = nombre de QRS × 10.',
      morceau: 0,
      notions: [
        notion(
          'irr-lente',
          'irr',
          'lente',
          'Bradycardie irrégulière',
          'QRS de 6 secondes × 10 : moins de 50.',
          ['fibrillation'],
          (e) => ({ fc: e(36, 43) }),
          ['fibrillation'],
          (r) => r.lecture.frequence <= 46,
        ),
        notion(
          'irr-normale',
          'irr',
          'normale',
          'Fréquence normale, irrégulière',
          'QRS de 6 secondes × 10 : de 50 à 100.',
          ['fibrillation', 'extrasystoleVentriculaire', 'wenckebach'],
          (e, f, nom) =>
            nom === 'fibrillation' ? { fc: selon(f, e(64, 86), e(60, 92), e(58, 94)) } : {},
          ['fibrillation'],
          (r) => r.lecture.frequence >= 58 && r.lecture.frequence <= 92,
        ),
        notion(
          'irr-rapide',
          'irr',
          'rapide',
          'Tachycardie irrégulière',
          'QRS de 6 secondes × 10 : plus de 100.',
          ['fibrillation', 'flutterVariable'],
          (e, f, nom) =>
            nom === 'fibrillation' ? { fc: selon(f, e(120, 150), e(116, 150), e(112, 140)) } : {},
          ['fibrillation'],
          (r) => r.lecture.frequence >= 112 && r.lecture.frequence < 165,
        ),
      ],
    },
    {
      id: 'pr-qrs',
      nom: 'PR et QRS',
      depart: 'Un petit carreau dure 40 ms. PR normal : 3 à 5 petits carreaux. QRS : moins de 3.',
      morceau: 1,
      notions: [
        notion(
          'pr-normal',
          'pr',
          'normal',
          'PR normal',
          'De 120 à 200 ms : 3 à 5 petits carreaux.',
          ['normal', 'hemiblocAnterieur', 'ventriculeGauche'],
          (e, f) => ({ pr: selon(f, e(0.15, 0.17), e(0.143, 0.176), e(0.138, 0.18)) }),
          ['normal'],
          (r) => r.lecture.pr >= 140 && r.lecture.pr <= 182,
        ),
        notion(
          'pr-long',
          'pr',
          'long',
          'PR long',
          'Plus de 200 ms : bloc atrioventriculaire du 1er degré.',
          ['bav1'],
          (e, f) => ({ pr: selon(f, e(0.27, 0.34), e(0.24, 0.3), e(0.222, 0.26)), fc: e(58, 78) }),
          ['bav1'],
          (r) => r.lecture.pr >= 222,
        ),
        notion(
          'pr-court',
          'pr',
          'court',
          'PR court',
          'Moins de 120 ms : préexcitation par un faisceau accessoire.',
          ['preexcitation'],
          () => ({}),
        ),
        notion(
          'qrs-normal',
          'qrs',
          'normal',
          'QRS fins',
          'Moins de 120 ms : les ventricules s’activent par les deux branches.',
          ['normal', 'bav1', 'necroseInferieure'],
          (e, f) => ({ qrs: selon(f, e(0.08, 0.09), e(0.08, 0.096), e(0.082, 0.1)) }),
          ['normal'],
          (r) => r.lecture.qrs <= 98,
        ),
        notion(
          'qrs-large',
          'qrs',
          'large',
          'QRS larges',
          '120 ms ou plus : bloc de branche, ventricule ou stimulateur.',
          ['blocGauche', 'blocDroit', 'stimulationVentriculaire'],
          (e, f) => ({ qrs: selon(f, e(0.15, 0.17), e(0.138, 0.165), e(0.13, 0.15)) }),
          ['blocDroit', 'blocGauche'],
          (r) => r.lecture.qrs >= 132,
        ),
      ],
    },
    {
      id: 'axe',
      nom: 'Axe du QRS',
      depart:
        'QRS positif en D1 et en aVF : axe normal. L’axe pointe là où le QRS est le plus haut.',
      morceau: 1,
      taille: 11,
      notions: [
        notion(
          'axe-normal',
          'axe',
          'normal',
          'Axe normal',
          'Entre −30° et +90°. D1 et aVF positifs ; si aVF est négatif, D2 reste positif.',
          SINUS,
          (e, f) => ({ axeVise: selon(f, e(20, 70), e(0, 80), e(-22, 82)) }),
          ['normal'],
          (r) => r.lecture.axe >= -18 && r.lecture.axe <= 78,
        ),
        notion(
          'axe-gauche',
          'axe',
          'gauche',
          'Axe gauche',
          'Au-delà de −30° : D1 positif, aVF et D2 négatifs.',
          ['hemiblocAnterieur'],
          () => ({}),
          ['hemiblocAnterieur'],
          (r) => r.lecture.axe <= -42 && r.lecture.axe > -85,
        ),
        notion(
          'axe-droit',
          'axe',
          'droit',
          'Axe droit',
          'Au-delà de +90° : D1 négatif, aVF positif.',
          ['hemiblocPosterieur', 'ventriculeDroit'],
          () => ({}),
        ),
      ],
    },
    {
      id: 'qt',
      nom: 'QT et QT corrigé',
      depart:
        'Le QT raccourcit quand le cœur accélère. On le corrige : QTc = QT ÷ √RR, en secondes.',
      morceau: 2,
      notions: [
        notion(
          'qtc-normal',
          'qtc',
          'normal',
          'QTc normal',
          'Jusqu’à 440 ms chez l’homme, 460 chez la femme.',
          ['normal', 'bav1'],
          (e, f) => ({
            fc: e(62, 82),
            qtc: selon(f, e(0.385, 0.405), e(0.38, 0.41), e(0.375, 0.415)),
          }),
          ['normal'],
          (r) => r.lecture.qtc >= 385 && r.lecture.qtc <= 420,
        ),
        notion(
          'qtc-long',
          'qtc',
          'long',
          'QTc long',
          'Plus de 440 ms chez l’homme, 460 chez la femme : risque de torsades.',
          ['qtLong', 'hypocalcemie'],
          (e, f, nom) => ({
            fc: e(60, 80),
            ...(nom === 'qtLong'
              ? { qtc: selon(f, e(0.53, 0.58), e(0.51, 0.56), e(0.495, 0.53)) }
              : {}),
          }),
          ['qtLong'],
          (r) => r.lecture.qtc >= 490,
        ),
        notion(
          'qtc-court',
          'qtc',
          'court',
          'QTc court',
          'Moins de 350 ms environ : hypercalcémie, plus rarement anomalie génétique.',
          ['hypercalcemie'],
          (e) => ({ fc: e(60, 80), segment: e(0.05, 0.2), qtc: e(0.355, 0.375) }),
        ),
        notion(
          'qt-lent',
          'qtc',
          'normal',
          'QT long d’un cœur lent',
          'Un QT de 460 ms à 48/min : corrigé, il est normal.',
          ['bradycardieSinusale'],
          (e) => ({ fc: e(46, 49), qtc: e(0.42, 0.438) }),
          ['bradycardieSinusale'],
          (r) => r.lecture.qt >= 440 && r.lecture.qtc <= 425 && r.lecture.frequence >= 45,
        ),
        notion(
          'qt-rapide',
          'qtc',
          'long',
          'QTc long d’un cœur rapide',
          'Un QT de 390 ms à 98/min paraît normal : corrigé, il est long.',
          ['qtLong'],
          (e) => ({ fc: e(93, 99.5), qtc: e(0.495, 0.53) }),
        ),
      ],
    },
    {
      id: 'p-sokolow',
      nom: 'Onde P et Sokolow',
      depart:
        'P normale : 120 ms et 2,5 mm au plus. Sokolow : S de V1 + R de V5 ou V6, 35 mm au plus.',
      morceau: 2,
      notions: [
        notion(
          'p-duree',
          'dp',
          'normale',
          'P de durée normale',
          '120 ms au plus : 3 petits carreaux.',
          SINUS,
          (e, f) => ({
            dureeP: selon(f, e(0.085, 0.095), e(0.085, 0.1), e(0.09, 0.104)),
            pr: e(0.16, 0.19),
          }),
        ),
        notion(
          'p-longue',
          'dp',
          'longue',
          'P allongée',
          'Plus de 120 ms, à double bosse : hypertrophie atriale gauche.',
          ['atriumGauche'],
          (e, f) => ({ dureeP: selon(f, e(0.142, 0.155), e(0.138, 0.15), e(0.134, 0.145)) }),
        ),
        notion(
          'p-hauteur',
          'hp',
          'normale',
          'P de hauteur normale',
          '2,5 mm au plus en D2.',
          SINUS,
          () => ({}),
        ),
        notion(
          'p-haute',
          'hp',
          'haute',
          'P trop haute',
          'Plus de 2,5 mm en D2, pointue : hypertrophie atriale droite.',
          ['atriumDroit'],
          () => ({}),
        ),
        notion(
          'sokolow-normal',
          'sokolow',
          'normal',
          'Sokolow normal',
          'S de V1 + R de V5 ou V6 : 35 mm au plus.',
          ['normal', 'bav1'],
          () => ({}),
          ['normal'],
          (r) => r.lecture.d && r.lecture.sokolow <= 31,
        ),
        notion(
          'sokolow-haut',
          'sokolow',
          'haut',
          'Sokolow augmenté',
          'Plus de 35 mm : hypertrophie ventriculaire gauche.',
          ['ventriculeGauche'],
          () => ({}),
          ['ventriculeGauche'],
          (r) => r.lecture.d && r.lecture.sokolow >= 39,
        ),
      ],
    },
    {
      id: 'st-q',
      nom: 'ST et onde Q',
      depart:
        'Le point J finit le QRS. Sus-décalage : 1 mm, mais 2 mm en V2 et V3. Onde Q de nécrose : 30 ms ou plus.',
      morceau: 3,
      notions: [
        notion(
          'st-sus',
          'st',
          'sus',
          'Sus-décalage de ST',
          'Au moins 1 mm au point J, 2 mm en V2 et V3, dans deux dérivations voisines.',
          ['susAnterieur', 'susInferieur', 'susLateral', 'susAnteroseptal', 'pericardite'],
          () => ({}),
        ),
        notion(
          'st-normal',
          'st',
          'normal',
          'ST normal',
          'En V2 et V3, un millimètre est normal.',
          ['normal', 'bav1'],
          () => ({}),
        ),
        notion(
          'st-sous',
          'st',
          'sous',
          'Sous-décalage de ST',
          'Au moins 0,5 mm vers le bas : ischémie, ou miroir d’un sus-décalage.',
          ['sousDecalage', 'susBasal', 'susInferieur'],
          () => ({}),
        ),
        notion(
          'q-necrose',
          'q',
          'large',
          'Onde Q de nécrose',
          '30 ms ou plus et 1 mm de profondeur, dans deux dérivations voisines.',
          ['necroseInferieure'],
          () => ({}),
        ),
        notion(
          'q-fine',
          'q',
          'fine',
          'Onde q physiologique',
          'Fine et peu profonde : le septum s’active de gauche à droite.',
          SINUS,
          () => ({}),
        ),
      ],
    },
    {
      id: 'complet',
      nom: 'Lecture complète',
      depart: 'Un patient, cinq mesures, toujours dans cet ordre : fréquence, PR, QRS, axe, QTc.',
      morceau: 3,
      taille: 15,
      notions: [
        notion('tout-fc', 'fc', '', 'Fréquence', '300 ÷ grands carreaux. De 50 à 100/min.'),
        notion('tout-pr', 'pr', '', 'PR', 'De 120 à 200 ms.'),
        notion('tout-qrs', 'qrs', '', 'QRS', 'Moins de 120 ms.'),
        notion('tout-axe', 'axe', '', 'Axe', 'De −30° à +90°.'),
        notion('tout-qtc', 'qtc', '', 'QTc', 'QT ÷ √RR : 440 ms chez l’homme, 460 chez la femme.'),
      ],
      patients: [
        'normal',
        'bav1',
        'hemiblocAnterieur',
        'hemiblocPosterieur',
        'qtLong',
        'bradycardieSinusale',
        ['bav1', 'hemiblocAnterieur'],
        ['bav1', 'qtLong'],
        ['hemiblocAnterieur', 'qtLong'],
        ['bradycardieSinusale', 'bav1'],
        ['bradycardieSinusale', 'hemiblocAnterieur'],
        'hypercalcemie',
        'necroseInferieure',
      ],
      vrais: ['normal', 'bradycardieSinusale', 'qtLong', 'necroseInferieure', 'atriumGauche'],
      // Le même patient cinq fois de suite, une mesure après l’autre.
      choisir(partie) {
        const rang = partie.rang % 5;
        if (!rang) this.dossier = null;
        return {
          notion: this.notions[rang],
          dossier: () => (this.dossier ??= patientComplet(partie)),
        };
      },
    },
  ];
  const vraisComplets = [];

  const bruits = [0.005, 0.01, 0.017],
    derives = [0.0, 0.02, 0.035];
  const auHasard = (l) => l[Math.floor(Math.random() * l.length)];
  function enregistrer(x, franc) {
    x.trace ??= ECG.echantillonner(
      ECG.creer('sinusal', { ...x.reglages, bruit: bruits[franc], derive: 0 }, x.graine),
      { duree: 10, cadence: 500 },
    );
    return x;
  }
  // Un patient pour cette notion : tiré jusqu’à ce que la mesure soit nette et du bon côté du seuil.
  function patient(carte) {
    const { notion: n, franc } = carte,
      m = mesures[n.mesure];
    for (let k = 0; k < 250; k++) {
      const noms = auHasard(n.cas),
        x = ECG.tirer(noms, Math.floor(Math.random() * 2 ** 31), {
          avec: (e) => n.avec(e, franc, noms),
          essais: 60,
        }),
        plan = x && m.preparer(x, carte);
      if (plan && m.classer(plan.valeur, plan) === n.classe)
        return { x: enregistrer(x, franc), plan };
    }
    throw new Error(`aucun patient pour ${n.id}`);
  }
  function patientComplet(partie) {
    const dernier = partie.rang + 5 >= partie.total && vraisComplets.length;
    for (let k = 0; k < 400; k++) {
      const x = dernier
          ? auHasard(vraisComplets)
          : ECG.tirer(auHasard(niveaux.at(-1).patients), Math.floor(Math.random() * 2 ** 31), {
              avec: (e) => (Math.random() < 0.5 ? { fc: e(60, 84) } : {}),
              essais: 12,
            }),
        plans = x && lireTout(x);
      if (plans) return { x: dernier ? x : enregistrer(x, 1), plans, reponses: [] };
    }
    throw new Error('aucun patient complet');
  }
  // Les cinq mesures d’un même patient, ou null dès que l’une d’elles se discute.
  function lireTout(x) {
    const plans = [];
    for (const { mesure } of niveaux.at(-1).notions) {
      const plan = mesures[mesure].preparer(x, { notion: {} });
      if (!plan || !loinDuSeuil(mesure, plan)) return null;
      plans.push(plan);
    }
    return plans;
  }
  // À la bonne distance du seuil pour que deux lecteurs soigneux tombent d’accord.
  function loinDuSeuil(m, plan) {
    const marge = { fc: 5, pr: 16, qrs: 14, axe: 8, qtc: 18 }[m];
    return (
      mesures[m].classer(plan.valeur - marge, plan) ===
      mesures[m].classer(plan.valeur + marge, plan)
    );
  }

  // ---------- Mise en page ----------
  let L = 0,
    H = 0,
    carte = null, // { x, plan, m, outil… }
    pointes = [], // positions, en secondes ou en millivolts
    active = 0,
    fautes = [], // pointes à refaire, en rouge un instant
    faute = null, // ce que le joueur avait posé, montré à côté de la correction
    touches = [], // QRS comptés
    angle = -135,
    lu = null; // instant que l’on entend

  // Une fenêtre du tracé : quel instant à gauche, combien de pixels par millimètre, où passe le zéro.
  function fenetre({
    derivation,
    de,
    duree,
    vertical,
    x: gx = 0,
    y: gy = 0,
    l = L,
    h = H,
    centre,
  }) {
    const { x } = carte,
      [haut, bas] = vertical,
      marge = 30,
      mm = Math.min(l / (duree * 25), (h - 2 * marge) / ((haut + bas) * 10), 34),
      vue = l / (mm * 25),
      milieuT = centre ?? de + duree / 2,
      t0 = Math.max(0, Math.min(x.trace.duree - vue, milieuT - vue / 2)),
      libre = h - 2 * marge - (haut + bas) * 10 * mm;
    return {
      derivation,
      x: gx,
      y: gy,
      l,
      h,
      mm,
      de: t0,
      a: t0 + vue,
      base: gy + marge + libre * 0.5 + haut * 10 * mm,
    };
  }
  const X = (f, t) => f.x + (t - f.de) * 25 * f.mm;
  const T = (f, px) => f.de + (px - f.x) / (25 * f.mm);
  const Y = (f, v) => f.base - (v - f.zero) * 10 * f.mm;
  const V = (f, py) => (f.base - py) / (10 * f.mm) + f.zero;

  function disposer() {
    if (!carte || !L || !H) return;
    const { x, plan, m } = carte;
    carte.fenetres = [];
    const amplitude = (d, de, a) => {
      const { min, max } = extremes(x, d, Math.max(0, de), Math.min(x.trace.duree, a)),
        zero = plan.zero ?? tension(x, d, de);
      return {
        zero,
        vertical: [Math.max(0.35, max - zero + 0.12), Math.max(0.35, zero - min + 0.12)],
      };
    };
    if (m.outil === 'intervalle' || m.outil === 'curseur') {
      const cible = cibleDuMilieu(),
        centre =
          m.outil === 'curseur'
            ? cible.a[0] + 0.05
            : (cible.a[0] + cible.b.at(-1)) / 2 + plan.duree * 0.04,
        { zero, vertical } = amplitude(
          plan.derivation,
          cible.a[0] - 0.05,
          cible.a[0] + plan.duree * 0.8,
        ),
        f = fenetre({
          derivation: plan.derivation,
          centre,
          duree: plan.duree,
          vertical: plan.vertical ?? vertical,
        });
      f.zero = zero;
      carte.fenetres = [f];
    } else if (m.outil === 'hauteur') {
      const n = plan.panneaux.length;
      // Deux panneaux à la même échelle, sinon les millimètres ne s’additionnent plus à l’œil.
      const essai = plan.panneaux.map((p, i) => fenetre({ ...p, x: (i * L) / n, l: L / n })),
        mm = Math.min(...essai.map((f) => f.mm));
      carte.fenetres = plan.panneaux.map((p, i) => {
        const f = fenetre({ ...p, x: (i * L) / n, l: L / n, duree: L / n / (mm * 25) });
        f.zero = p.bas;
        f.panneau = p;
        return f;
      });
    } else if (m.outil === 'compter') {
      const { zero, vertical } = amplitude(plan.derivation, plan.de, plan.de + 6),
        lignes = L < 620 ? 2 : 1, // deux fois trois secondes sur un écran étroit
        part = 6 / lignes;
      carte.fenetres = Array.from({ length: lignes }, (_, i) => {
        const h = H / lignes,
          f = fenetre({
            derivation: plan.derivation,
            centre: plan.de + part * (i + 0.5),
            duree: part + 0.12 / lignes,
            vertical,
            y: i * h,
            h,
          });
        f.zero = zero;
        f.part = [plan.de + part * i, plan.de + part * (i + 1)];
        return f;
      });
    } else {
      // Les six dérivations des membres, et le cadran.
      const haut = H > L * 0.75,
        zl = haut ? L : L * 0.56,
        zh = haut ? H * 0.5 : H,
        [cols, rangs] = haut ? [3, 2] : [2, 3],
        noms = haut
          ? ['D1', 'D2', 'D3', 'aVR', 'aVL', 'aVF']
          : ['D1', 'aVR', 'D2', 'aVL', 'D3', 'aVF'],
        b = plan.battement;
      const mesurees = noms.map((d) => {
          const { min, max } = extremes(x, d, b.t - 0.02, b.t + b.qrs + 0.02),
            zero = tension(x, d, b.t);
          return {
            d,
            zero,
            vertical: [Math.max(0.3, max - zero + 0.1), Math.max(0.3, zero - min + 0.1)],
          };
        }),
        l = zl / cols,
        h = zh / rangs,
        mm = Math.max(
          2.2,
          Math.min(9, l / 13, ...mesurees.map(({ vertical: [a, z] }) => (h - 22) / ((a + z) * 10))),
        );
      carte.fenetres = mesurees.map(({ d, zero, vertical: [a, z] }, i) => {
        const vue = l / (mm * 25),
          gx = (i % cols) * l,
          gy = Math.floor(i / cols) * h,
          t0 = Math.max(0, Math.min(x.trace.duree - vue, b.t + 0.05 - vue / 2));
        return {
          derivation: d,
          x: gx,
          y: gy,
          l,
          h,
          mm,
          zero,
          de: t0,
          a: t0 + vue,
          base: gy + 14 + (h - 18 - (a + z) * 10 * mm) / 2 + a * 10 * mm,
        };
      });
      const cl = haut ? L : L - zl,
        ch = haut ? H - zh : H;
      carte.cadran = {
        x: haut ? L / 2 : zl + cl / 2,
        y: haut ? zh + ch / 2 : H / 2,
        r: Math.max(40, Math.min(cl * 0.5 - 44, ch / 2 - 30, 170)),
        zone: haut ? [0, zh, L, ch] : [zl, 0, cl, H],
      };
    }
  }
  // La cible montrée par l’aide et la correction : la plus proche du milieu du tracé.
  function cibleDuMilieu() {
    const { cibles } = carte.plan;
    return cibles.reduce((m, k) => (Math.abs(k.a[0] - 4.4) < Math.abs(m.a[0] - 4.4) ? k : m));
  }
  const centreDe = (borne) => (borne[0] + borne.at(-1)) / 2;

  // ---------- Dessin ----------
  function quadrille(f) {
    c.fillStyle = FOND;
    c.fillRect(f.x, f.y, f.l, f.h);
    // Les grands carreaux tombent où ils veulent : jamais pile sur l’onde.
    const ox = f.x - ((f.de * 25 + carte.decalage) % 5) * f.mm,
      oy = f.base;
    for (const [pas, alpha] of [
      [f.mm, 0.17],
      [5 * f.mm, 0.5],
    ]) {
      if (pas < 3) continue;
      c.strokeStyle = `hsl(350 60% 42% / ${alpha})`;
      c.lineWidth = 1;
      c.beginPath();
      for (let x = ox; x < f.x + f.l; x += pas)
        if (x >= f.x)
          (c.moveTo(Math.round(x) + 0.5, f.y), c.lineTo(Math.round(x) + 0.5, f.y + f.h));
      for (let y = oy; y > f.y; y -= pas)
        (c.moveTo(f.x, Math.round(y) + 0.5), c.lineTo(f.x + f.l, Math.round(y) + 0.5));
      for (let y = oy + pas; y < f.y + f.h; y += pas)
        (c.moveTo(f.x, Math.round(y) + 0.5), c.lineTo(f.x + f.l, Math.round(y) + 0.5));
      c.stroke();
    }
  }
  function courbe(f, couleur = ENCRE) {
    const { signaux, cadence } = carte.x.trace,
      y = signaux[f.derivation],
      i0 = Math.max(0, Math.floor(f.de * cadence)),
      i1 = Math.min(y.length - 1, Math.ceil(f.a * cadence));
    c.save();
    c.beginPath();
    c.rect(f.x, f.y, f.l, f.h);
    c.clip();
    c.strokeStyle = couleur;
    c.lineWidth = Math.max(1.5, Math.min(2.8, f.mm * 0.24));
    c.lineJoin = 'round';
    c.beginPath();
    for (let i = i0; i <= i1; i++) c.lineTo(X(f, i / cadence), Y(f, y[i]));
    c.stroke();
    c.restore();
    ecrire(f.derivation, f.x + 9, f.y + 8, { px: 15, couleur: PALE, cale: 'top' });
  }
  function ecrire(
    texte,
    x,
    y,
    { px = 14, couleur = ENCRE, aligne = 'left', cale = 'middle' } = {},
  ) {
    c.font = `700 ${px}px system-ui, sans-serif`;
    c.textAlign = aligne;
    c.textBaseline = cale;
    c.lineWidth = 4;
    c.lineJoin = 'round';
    c.strokeStyle = FOND;
    c.strokeText(texte, x, y);
    c.fillStyle = couleur;
    c.fillText(texte, x, y);
  }
  const rond = (x, y, r, couleur, plein = true) => {
    c.beginPath();
    c.arc(x, y, r, 0, 7);
    if (plein) {
      c.fillStyle = couleur;
      c.fill();
    } else {
      c.strokeStyle = couleur;
      c.lineWidth = 2;
      c.stroke();
    }
  };
  // Le compas : deux branches qui descendent sur le tracé, une charnière en haut, deux prises en bas.
  function compas(f, a, b, couleurs, prises = true) {
    const haut = f.y + 34,
      bas = f.y + f.h - 24,
      xa = X(f, a),
      xb = X(f, b);
    c.fillStyle = couleurs[0] + '20';
    c.fillRect(Math.min(xa, xb), haut, Math.abs(xb - xa), bas - haut);
    c.lineWidth = 2;
    [xa, xb].forEach((x, i) => {
      c.strokeStyle = couleurs[i];
      c.beginPath();
      c.moveTo(x, haut);
      c.lineTo(x, bas);
      c.moveTo(x, haut);
      c.lineTo((xa + xb) / 2, f.y + 14);
      c.stroke();
      if (prises) {
        rond(x, bas, 12, couleurs[i]);
        if (i === active && jeu.libre()) rond(x, bas, 16, couleurs[i], false);
      }
    });
    rond((xa + xb) / 2, f.y + 14, 5, couleurs[0]);
  }
  // La ligne de base se tient à droite, le sommet à gauche : deux traits proches ne se gênent pas.
  function traitHorizontal(f, v, couleur, prise) {
    const y = Y(f, v);
    c.strokeStyle = couleur;
    c.lineWidth = 2;
    c.beginPath();
    c.moveTo(f.x + 24, y);
    c.lineTo(f.x + f.l - 24, y);
    c.stroke();
    if (prise !== undefined) {
      const x = prise % 2 ? f.x + 22 : f.x + f.l - 22;
      rond(x, y, 12, couleur);
      if (prise === active && jeu.libre()) rond(x, y, 16, couleur, false);
    }
  }

  function dessiner(t = lu) {
    if (!L || !H) return;
    lu = t;
    c.clearRect(0, 0, L, H);
    if (!carte) {
      decor();
      return;
    }
    const { m, plan, cran } = carte,
      fini = !!jeu.carte?.etat,
      aide = !fini && cran < 2;
    for (const f of carte.fenetres) quadrille(f);
    ({ intervalle, hauteur, curseur, compter, cadran })[m.outil](m, plan, fini, aide);
    // Le curseur suit le cœur que l’on entend.
    if (fini && t !== null)
      for (const f of carte.fenetres) {
        const l = f.a - f.de,
          u = m.outil === 'compter' ? t - f.de : (((t - f.de) % l) + l) % l;
        if (u < 0 || u > l || l < 1.6) continue;
        if (f.part && (t < f.part[0] || t > f.part[1])) continue;
        c.fillStyle = '#ffffff40';
        c.fillRect(X(f, f.de + u) - 1.5, f.y, 3, f.h);
      }
    if (m.outil === 'hauteur' && carte.fenetres.length === 2) {
      c.fillStyle = '#35425c';
      c.fillRect(L / 2 - 1, 0, 2, H);
    }
  }
  const couleurDe = (i, fini) => (fini ? VERT : fautes.includes(i) ? ROUGE : ORANGE);
  function intervalle(m, plan, fini, aide) {
    const [f] = carte.fenetres,
      cible = cibleDuMilieu(),
      a = centreDe(cible.a),
      b = centreDe(cible.b);
    if (aide) {
      c.fillStyle = BLEU + '30';
      c.fillRect(X(f, a), f.y, X(f, b) - X(f, a), f.h);
    }
    courbe(f);
    if (faute) compas(f, ...faute, [ROUGE, ROUGE], false);
    compas(f, ...pointes, [couleurDe(0, fini), couleurDe(1, fini)]);
  }
  function hauteur(m, plan, fini, aide) {
    carte.fenetres.forEach((f, i) => {
      const { bas, haut } = f.panneau,
        [b, h] = [pointes[i * 2], pointes[i * 2 + 1]];
      if (aide) {
        c.fillStyle = BLEU + '30';
        c.fillRect(f.x, Math.min(Y(f, bas), Y(f, haut)), f.l, Math.abs(Y(f, haut) - Y(f, bas)));
      }
      courbe(f);
      const y = [Y(f, b), Y(f, h)];
      c.fillStyle = (fini ? VERT : ORANGE) + '20';
      c.fillRect(f.x + 26, Math.min(...y), f.l - 50, Math.abs(y[1] - y[0]));
      if (faute) for (const v of faute.slice(i * 2, i * 2 + 2)) traitHorizontal(f, v, ROUGE);
      traitHorizontal(f, b, couleurDe(i * 2, fini), i * 2);
      traitHorizontal(f, h, couleurDe(i * 2 + 1, fini), i * 2 + 1);
    });
  }
  function curseur(m, plan, fini, aide) {
    const [f] = carte.fenetres,
      cible = cibleDuMilieu(),
      j = centreDe(cible.a);
    if (aide) {
      c.fillStyle = BLEU + '30';
      c.fillRect(X(f, j - 0.022), f.y, X(f, j + 0.022) - X(f, j - 0.022), f.h);
    }
    // La référence : le niveau du tracé juste avant le QRS.
    const base = Y(f, baseDe(pointes[0]));
    c.strokeStyle = PALE;
    c.setLineDash([7, 6]);
    c.lineWidth = 1.6;
    c.beginPath();
    c.moveTo(f.x, base);
    c.lineTo(f.x + f.l, base);
    c.stroke();
    c.setLineDash([]);
    courbe(f);
    const poser = (t, couleur, prise) => {
      const x = X(f, t),
        y = Y(f, tension(carte.x, plan.derivation, t)),
        bas = f.y + f.h - 24;
      c.strokeStyle = couleur;
      c.lineWidth = 2;
      c.beginPath();
      c.moveTo(x, f.y + 24);
      c.lineTo(x, bas);
      c.stroke();
      c.lineWidth = 5;
      c.beginPath();
      c.moveTo(x, base);
      c.lineTo(x, y);
      c.stroke();
      rond(x, y, 6, couleur);
      if (prise) {
        rond(x, bas, 12, couleur);
        if (jeu.libre()) rond(x, bas, 16, couleur, false);
      }
    };
    if (faute) poser(faute[0], ROUGE);
    poser(pointes[0], couleurDe(0, fini), true);
  }
  // La ligne où tombe un QRS : celle qui montre son milieu.
  const ligneDe = (b) =>
    carte.fenetres.find((f) => b.t + b.qrs / 2 < f.part[1]) ?? carte.fenetres.at(-1);
  function compter(m, plan, fini) {
    for (const f of carte.fenetres) {
      const [g, d] = f.part.map((t) => X(f, t));
      c.fillStyle = '#ffffff0c';
      c.fillRect(g, f.y, d - g, f.h);
      courbe(f);
      c.strokeStyle = PALE;
      c.lineWidth = 2;
      c.beginPath();
      if (f === carte.fenetres[0]) (c.moveTo(g, f.y + 6), c.lineTo(g, f.y + f.h - 6));
      if (f === carte.fenetres.at(-1)) (c.moveTo(d, f.y + 6), c.lineTo(d, f.y + f.h - 6));
      c.stroke();
    }
    ecrire('6 secondes', L / 2, carte.fenetres[0].y + 16, {
      couleur: PALE,
      aligne: 'center',
      px: 13,
    });
    plan.battements.forEach((b, i) => {
      const f = ligneDe(b),
        x = X(f, b.t + b.qrs / 2),
        fait = touches.includes(b);
      if (!fait && !fini && carte.cran === 0) rond(x, f.y + f.h - 22, 6, BLEU, false);
      if (!fait && !fini) return;
      const couleur = fini ? VERT : ORANGE;
      c.fillStyle = couleur + '26';
      c.fillRect(X(f, b.t) - 4, f.y + 28, X(f, b.t + b.qrs) - X(f, b.t) + 8, f.h - 62);
      rond(x, f.y + f.h - 22, 11, couleur);
      c.fillStyle = FOND;
      c.font = '800 12px system-ui, sans-serif';
      c.textAlign = 'center';
      c.textBaseline = 'middle';
      c.fillText(
        (fini ? i : [...touches].sort((p, q) => p.t - q.t).indexOf(b)) + 1,
        x,
        f.y + f.h - 21,
      );
    });
  }
  const rad = (deg) => (deg * Math.PI) / 180;
  function cadran(m, plan, fini, aide) {
    const { x, y, r, zone } = carte.cadran;
    for (const f of carte.fenetres) {
      const { D1, aVF } = plan.net,
        net = { D1, aVF }[f.derivation];
      if ((aide || fini) && net !== undefined) {
        c.fillStyle = (fini ? VERT : BLEU) + '1c';
        c.fillRect(f.x, f.y, f.l, f.h);
      }
      courbe(f);
      if ((aide || fini) && net !== undefined)
        ecrire(net >= 0 ? '+' : '−', f.x + f.l - 10, f.y + 16, {
          px: 24,
          couleur: fini ? VERT : BLEU,
          aligne: 'right',
        });
      c.strokeStyle = '#35425c';
      c.lineWidth = 1;
      c.strokeRect(f.x + 0.5, f.y + 0.5, f.l - 1, f.h - 1);
    }
    c.fillStyle = '#0b1020';
    c.fillRect(...zone);
    // Les zones du verdict ne se voient qu’avec l’aide, ou une fois la réponse donnée.
    if (aide || fini) {
      const part = (de, a, couleur, nom) => {
        c.beginPath();
        c.moveTo(x, y);
        c.arc(x, y, r, rad(de), rad(a));
        c.closePath();
        c.fillStyle = couleur;
        c.fill();
        const q = rad((de + a) / 2);
        ecrire(nom, x + Math.cos(q) * r * 0.62, y + Math.sin(q) * r * 0.62, {
          px: 13,
          couleur: PALE,
          aligne: 'center',
        });
      };
      part(-30, 90, '#5b7cff2c', 'normal');
      part(-90, -30, '#ffffff10', 'gauche');
      part(90, 180, '#ffffff10', 'droit');
    }
    c.strokeStyle = '#4a5b80';
    c.lineWidth = 2;
    c.beginPath();
    c.arc(x, y, r, 0, 7);
    c.stroke();
    for (const [nom, deg] of [
      ['D1', 0],
      ['D2', 60],
      ['aVF', 90],
      ['D3', 120],
      ['aVR', -150],
      ['aVL', -30],
    ]) {
      const cos = Math.cos(rad(deg)),
        sin = Math.sin(rad(deg));
      c.strokeStyle = '#8292af';
      c.lineWidth = 1;
      c.setLineDash([3, 5]);
      c.beginPath();
      c.moveTo(x - cos * r, y - sin * r);
      c.lineTo(x + cos * r, y + sin * r);
      c.stroke();
      c.setLineDash([]);
      ecrire(nom, x + cos * (r + 20), y + sin * (r + 15), {
        px: 13,
        couleur: PALE,
        aligne: 'center',
      });
    }
    const fleche = (deg, couleur, large = 5) => {
      const cos = Math.cos(rad(deg)),
        sin = Math.sin(rad(deg)),
        px = x + cos * r * 0.94,
        py = y + sin * r * 0.94;
      c.strokeStyle = couleur;
      c.lineWidth = large;
      c.lineCap = 'round';
      c.beginPath();
      c.moveTo(x, y);
      c.lineTo(px, py);
      for (const s of [-1, 1]) {
        const q = rad(deg + 180 + s * 28);
        c.moveTo(px, py);
        c.lineTo(px + Math.cos(q) * 18, py + Math.sin(q) * 18);
      }
      c.stroke();
      c.lineCap = 'butt';
    };
    if (aide && carte.cran === 0) {
      c.globalAlpha = 0.55;
      fleche(plan.valeur, BLEU, 9);
      c.globalAlpha = 1;
    }
    if (faute) fleche(faute[0], ROUGE, 3);
    fleche(fini ? plan.valeur : angle, fini ? VERT : fautes.length ? ROUGE : ORANGE);
    rond(x, y, 7, fini ? VERT : ORANGE);
  }
  // Avant et entre les parties : une ligne calme.
  function decor() {
    c.fillStyle = FOND;
    c.fillRect(0, 0, L, H);
    const mm = 9;
    for (const [pas, alpha] of [
      [mm, 0.1],
      [5 * mm, 0.28],
    ]) {
      c.strokeStyle = `hsl(350 60% 42% / ${alpha})`;
      c.beginPath();
      for (let x = 0.5; x < L; x += pas) (c.moveTo(x, 0), c.lineTo(x, H));
      for (let y = 0.5; y < H; y += pas) (c.moveTo(0, y), c.lineTo(L, y));
      c.stroke();
    }
  }
  // « neuf » : un patient vient d’arriver, les pointes reviennent à leur place de départ.
  function taille(neuf = false) {
    const r = $('scene').getBoundingClientRect(),
      d = Math.min(3, devicePixelRatio || 1);
    if (!r.width || !r.height) return;
    L = r.width;
    H = r.height;
    toile.width = Math.round(L * d);
    toile.height = Math.round(H * d);
    c.setTransform(d, 0, 0, d, 0, 0);
    const avant = carte?.fenetres?.[0];
    disposer();
    // La fenêtre a changé d’échelle : une pointe hors du papier y revient.
    if (neuf) initiales();
    else if (avant && carte.m.outil === 'intervalle') {
      const [f] = carte.fenetres;
      pointes = pointes.map((t) => Math.max(f.de, Math.min(f.a, t)));
    }
    dessiner();
  }

  // ---------- Jouer ----------
  const baseDe = (t) => {
    const { cibles } = carte.plan;
    return cibles.reduce((m, k) => (Math.abs(k.a[0] - t) < Math.abs(m.a[0] - t) ? k : m)).base;
  };
  function lectureDe() {
    const { m, plan, cran } = carte;
    if (m.outil === 'intervalle')
      return (m.lire ?? lireDuree)(Math.abs(pointes[1] - pointes[0]), cran, plan);
    if (m.outil === 'curseur') {
      const v = (tension(carte.x, plan.derivation, pointes[0]) - baseDe(pointes[0])) * 10;
      return {
        valeur: v,
        texte: `${v >= 0.25 ? '+' : ''}${fr(Math.round(v * 2) / 2, 1)} mm en ${plan.derivation}`,
      };
    }
    if (m.outil === 'hauteur') {
      const mm = plan.panneaux.map((_, i) => Math.abs(pointes[i * 2 + 1] - pointes[i * 2]) * 10),
        [s, r] = mm.map((v) => Math.round(v));
      return plan.panneaux.length === 1
        ? { valeur: mm[0], texte: `${fr(Math.round(mm[0] * 2) / 2, 1)} mm` }
        : { valeur: s + r, texte: `S ${s} mm, R ${r} mm${cran < 2 ? ` : ${s + r} mm` : ''}` };
    }
    if (m.outil === 'compter') {
      const n = touches.length;
      return {
        valeur: n * 10,
        texte: `${n} QRS en 6 secondes${cran < 2 && n ? `, × 10 = ${n * 10}/min` : ''}`,
      };
    }
    return { valeur: angle, texte: `${angle > 0 ? '+' : ''}${fr(Math.round(angle / 5) * 5)}°` };
  }
  const lireAuDessous = () => {
    $('lu').textContent = carte ? jeu.lier(lectureDe().texte) : '';
  };

  function poser(k) {
    const { notion: n } = k,
      m = mesures[n.mesure];
    faute = null;
    fautes = [];
    touches = [];
    angle = -135;
    active = 0;
    if (k.dossier) {
      const d = typeof k.dossier === 'function' ? k.dossier() : k.dossier; // déjà tiré si l’aide change en route
      k.dossier = d;
      k.x = d.x;
      k.plan = d.plans[jeu.niveau.notions.indexOf(n)];
      k.vrai = d.x.vrai ? d.x : null;
      $('vrai').hidden = !k.vrai;
    } else if (k.vrai) {
      k.plan = m.preparer(k.vrai, k);
      if (k.plan && m.classer(k.plan.valeur, k.plan) === n.classe) k.x = k.vrai;
      else k.vrai = null;
      $('vrai').hidden = !k.vrai;
    }
    if (!k.x) Object.assign(k, patient(k));
    carte = Object.assign(k, {
      m,
      classe: m.classer(k.plan.valeur, k.plan),
      decalage: Math.random() * 5,
    });
    const numero = k.dossier ? `Patient ${Math.ceil(jeu.partie.rang / 5)}. ` : '';
    jeu.demander(numero + m.question);
    jeu.dire(m.geste);
    jeu.boutons(
      m.classes.map(([id, nom]) => ({ id, nom, guide: k.cran === 0 && id === k.classe })),
      trancher,
    );
    // Les boutons prennent leur place avant le papier.
    $('lu').textContent = '\u00a0';
    taille(true);
    lireAuDessous();
  }
  // Les pointes attendent au bord gauche, loin de toute bonne réponse.
  function initiales() {
    const [f] = carte.fenetres,
      { outil } = carte.m,
      l = f.a - f.de;
    if (outil === 'intervalle')
      pointes = [f.de + l * 0.06, f.de + l * 0.06 + Math.min(l * 0.12, 0.2)];
    else if (outil === 'curseur') pointes = [f.de + l * 0.08];
    else if (outil === 'hauteur')
      pointes = carte.fenetres.flatMap((f) => [V(f, f.y + f.h - 40), V(f, f.y + f.h - 78)]);
    else pointes = [];
  }

  // Où les pointes sont-elles fausses ? Rend leurs rangs.
  function pointesFausses() {
    const { m, plan, franc } = carte,
      tol = m.tolerance?.[franc],
      dans = (t, borne, plus = 1, moins = 1) =>
        t >= Math.min(...borne) - tol * moins && t <= Math.max(...borne) + tol * plus;
    if (m.outil === 'intervalle') {
      const [a, b] = [...pointes].sort((p, q) => p - q);
      let mieux = [0, 1];
      for (const k of plan.cibles) {
        const [oa, ob] = plan.convient ? plan.convient(a, b, tol, k) : [dans(a, k.a), dans(b, k.b)],
          ratees = [!oa && 0, !ob && 1].filter((v) => v !== false);
        if (ratees.length < mieux.length) mieux = ratees;
      }
      return mieux;
    }
    if (m.outil === 'curseur')
      return plan.cibles.some((k) => dans(pointes[0], k.a, 1.4, 0.7)) ? [] : [0];
    if (m.outil === 'hauteur')
      return plan.panneaux.flatMap(({ bas, haut }, i) => {
        const l = [pointes[i * 2], pointes[i * 2 + 1]],
          ok = ([p, q]) => [Math.abs(p - bas) * 10 <= tol, Math.abs(q - haut) * 10 <= tol],
          droit = ok(l),
          envers = ok([l[1], l[0]]);
        if (envers.every(Boolean)) return [];
        return [!droit[0] && i * 2, !droit[1] && i * 2 + 1].filter((v) => v !== false);
      });
    if (m.outil === 'compter') return touches.length === plan.battements.length ? [] : [0];
    const ecart = (v) => Math.abs(((angle - v + 540) % 360) - 180);
    return Math.min(ecart(plan.valeur), ecart(plan.vu)) <= tol ? [] : [0];
  }
  function reproche(fausses) {
    const { m, plan } = carte;
    if (m.outil === 'compter')
      return touches.length
        ? `Il manque des QRS : ${touches.length} touchés.`
        : 'Touche chaque QRS du tracé.';
    if (m.outil === 'cadran')
      return 'La flèche ne pointe pas là où les QRS sont les plus positifs.';
    if (m.outil === 'curseur') return `La pointe va ${m.bornes[0]}.`;
    if (m.outil === 'hauteur') {
      const i = fausses[0],
        ou = plan.panneaux.length > 1 ? ` en ${plan.panneaux[i >> 1].derivation}` : '';
      return `Un trait va ${m.bornes[i % 2]}${ou}.`;
    }
    return `La pointe ${fausses[0] ? 'de droite' : 'de gauche'} va ${m.bornes[fausses[0]]}.`;
  }
  // Le verdict vaut validation : les pointes d’abord, puis le mot.
  function trancher(choix) {
    if (!jeu.libre()) return;
    const { m, plan, classe } = carte;
    if (m.outil === 'intervalle') pointes.sort((a, b) => a - b);
    let fausses = pointesFausses();
    const juste = choix === classe;
    // Bien placé à la tolérance près, mais la valeur lue tombe de l’autre côté du seuil : la pointe est en cause.
    if (!fausses.length && !juste && m.classer(lectureDe().valeur, plan) === choix)
      fausses = [plusLoin()];
    const phrase = `${m.dire(plan.valeur, plan)} : ${verdict()}`;
    if (fausses.length) {
      fautes = fausses;
      dessiner();
      if (jeu.reprise(reproche(fausses))) {
        setTimeout(() => {
          fautes = [];
          dessiner();
        }, 1400);
        return;
      }
    }
    fautes = [];
    if (fausses.length || !juste) {
      faute =
        m.outil === 'cadran'
          ? [angle]
          : m.outil === 'compter'
            ? null
            : fausses.length
              ? [...pointes]
              : null;
      corrigerPointes();
      jeu.corriger(classe, juste ? null : choix);
      jeu.faux(phrase, carte.x);
    } else {
      corrigerPointes();
      jeu.corriger(classe);
      jeu.juste(phrase, carte.x);
    }
    if (carte.dossier) carte.dossier.reponses.push(classe);
    $('lu').textContent = conclusion();
    dessiner();
  }
  function plusLoin() {
    const { m, plan } = carte;
    if (m.outil !== 'intervalle') return 0;
    const cible = plan.cibles.reduce((x, k) =>
      Math.abs(centreDe(k.a) - pointes[0]) < Math.abs(centreDe(x.a) - pointes[0]) ? k : x,
    );
    return Math.abs(centreDe(cible.a) - pointes[0]) > Math.abs(centreDe(cible.b) - pointes[1])
      ? 0
      : 1;
  }
  const NOMS = {
    lente: 'bradycardie',
    normale: 'normale',
    rapide: 'tachycardie',
    court: 'court',
    normal: 'normal',
    long: 'long',
    large: 'large',
    longue: 'allongée',
    haute: 'trop haute',
  };
  function verdict() {
    const { m, classe, x } = carte,
      nom = m.noms?.[classe] ?? NOMS[classe],
      norme = m.norme?.[classe] ? ` (${m.norme[classe]})` : '',
      // Le diagnostic que cette mesure révèle.
      sens =
        x.noms
          .map(
            (n) =>
              SENS[carte.notion.mesure]?.[classe]?.[n] ??
              SENS[carte.notion.mesure]?.[classe]?.['*'],
          )
          .find(Boolean) ?? '';
    return `${nom}${norme}.${sens ? ` ${sens}.` : ''}`;
  }
  const SENS = {
    pr: { long: { '*': 'Bloc atrioventriculaire du 1er degré' }, court: { '*': 'Préexcitation' } },
    qrs: {
      large: {
        blocDroit: 'Bloc de branche droit',
        blocGauche: 'Bloc de branche gauche',
        stimulationVentriculaire: 'Stimulateur ventriculaire',
      },
    },
    axe: {
      gauche: { hemiblocAnterieur: 'Hémibloc antérieur gauche' },
      droit: {
        hemiblocPosterieur: 'Hémibloc postérieur gauche',
        ventriculeDroit: 'Hypertrophie ventriculaire droite',
      },
    },
    qtc: { long: { hypocalcemie: 'Hypocalcémie' }, court: { hypercalcemie: 'Hypercalcémie' } },
    dp: { longue: { '*': 'Hypertrophie atriale gauche' } },
    hp: { haute: { '*': 'Hypertrophie atriale droite' } },
    sokolow: { haut: { '*': 'Hypertrophie ventriculaire gauche' } },
  };
  // Après la dernière mesure d’un patient complet, tout l’ECG en une ligne.
  function conclusion() {
    if (carte.vrai && !carte.dossier) return `Vrai patient, PTB-XL nº ${carte.vrai.vrai}`;
    if (!carte.dossier || jeu.partie.rang % 5) return '';
    const noms = carte.x.noms.filter((n) => n !== 'normal').map((n) => ECG.cas[n].nom);
    return noms.length ? noms.join(' et ') : 'ECG normal';
  }
  function corrigerPointes() {
    const { m, plan } = carte;
    if (m.outil === 'intervalle') {
      const k = cibleDuMilieu();
      pointes = [centreDe(k.a), centreDe(k.b)];
    } else if (m.outil === 'curseur') pointes = [centreDe(cibleDuMilieu().a)];
    else if (m.outil === 'hauteur') pointes = plan.panneaux.flatMap(({ bas, haut }) => [bas, haut]);
  }

  // ---------- Gestes ----------
  let prise = null; // { rang, ecart } : la pointe tenue, et de combien le doigt la manque
  const place = (e) => {
    const r = toile.getBoundingClientRect();
    return [e.clientX - r.left, e.clientY - r.top];
  };
  toile.addEventListener('pointerdown', (e) => {
    if (!jeu.libre() || !carte) return;
    e.preventDefault();
    const [px, py] = place(e),
      { outil } = carte.m;
    fautes = [];
    if (outil === 'compter') {
      const proche = carte.plan.battements
        .filter((b) => {
          const f = ligneDe(b);
          return py >= f.y && py < f.y + f.h;
        })
        .map((b) => [Math.abs(X(ligneDe(b), b.t + b.qrs / 2) - px), b])
        .sort((a, b) => a[0] - b[0])[0];
      if (proche?.[0] < 26) {
        const [, b] = proche;
        touches = touches.includes(b) ? touches.filter((v) => v !== b) : [...touches, b];
      }
    } else if (outil === 'cadran') {
      prise = { rang: 0, ecart: 0 };
      viser(px, py);
    } else {
      const { rang, distance, ici } = plusProche(px, py);
      active = rang;
      // Saisie de près, la pointe suit sans sauter ; de loin, elle vient sous le doigt.
      prise = { rang, ecart: distance < 30 ? ici : 0 };
      deplacer(px, py);
    }
    toile.setPointerCapture(e.pointerId);
    lireAuDessous();
    dessiner();
  });
  toile.addEventListener('pointermove', (e) => {
    if (!prise || !jeu.libre()) return;
    const [px, py] = place(e);
    if (carte.m.outil === 'cadran') viser(px, py);
    else deplacer(px, py);
    lireAuDessous();
    dessiner();
  });
  for (const fin of ['pointerup', 'pointercancel'])
    toile.addEventListener(fin, () => (prise = null));
  function plusProche(px, py) {
    const { outil } = carte.m;
    let mieux = { note: Infinity };
    pointes.forEach((v, i) => {
      const f = carte.fenetres[outil === 'hauteur' ? i >> 1 : 0];
      if (outil === 'hauteur' && (px < f.x || px >= f.x + f.l)) return;
      const ici = outil === 'hauteur' ? Y(f, v) - py : X(f, v) - px,
        distance = Math.abs(ici),
        // Près d’un bord, c’est la prise de ce bord que l’on veut.
        cote = (px - f.x) / f.l,
        loin = outil !== 'hauteur' ? 0 : Math.max(0, i % 2 ? cote - 0.7 : 0.3 - cote),
        note = distance + loin * 400;
      if (note < mieux.note) mieux = { rang: i, distance, ici, note };
    });
    return mieux;
  }
  function deplacer(px, py) {
    const { rang, ecart } = prise,
      hauteur = carte.m.outil === 'hauteur',
      f = carte.fenetres[hauteur ? rang >> 1 : 0];
    pointes[rang] = hauteur
      ? V(f, Math.max(f.y + 4, Math.min(f.y + f.h - 4, py + ecart)))
      : T(f, Math.max(f.x + 2, Math.min(f.x + f.l - 2, px + ecart)));
  }
  function viser(px, py) {
    const { x, y } = carte.cadran;
    if (Math.hypot(px - x, py - y) < 8) return;
    angle = (Math.atan2(py - y, px - x) * 180) / Math.PI;
  }
  // ---------- Partie ----------
  const jeu = creerJeu({
    cle: 'le-compas',
    nom: 'Le compas',
    unite: 'Mesures',
    niveaux,
    morceaux: morceauxCompas,
    poser,
    ranger() {
      carte = null;
      faute = null;
      $('lu').textContent = '';
      dessiner(null);
      if (jeuPret && niveauComplet()) chargerComplets();
    },
    carteDite: (k) =>
      `${k.m?.question ?? ''}, ${k.vrai ? `vrai ECG ${k.vrai.vrai}` : `tracé ${k.x?.noms.map((n) => Object.keys(ECG.cas).indexOf(n)).join('+')}.${k.x?.graine}`}`,
  });
  // Au clavier : les flèches déplacent la pointe en cours, Tab passe à l’autre.
  jeu.auClavier((e) => {
    if (!jeu.libre()) return false;
    const { outil } = carte.m,
      sens = { ArrowLeft: -1, ArrowRight: 1, ArrowDown: -1, ArrowUp: 1 }[e.key];
    if (e.key === 'Tab' && !e.shiftKey && pointes.length > 1) {
      if (!e.repeat) active = (active + 1) % pointes.length;
    } else if (!sens) return false;
    else if (outil === 'cadran')
      angle =
        ((angle + (e.key === 'ArrowRight' || e.key === 'ArrowDown' ? 5 : -5) + 540) % 360) - 180;
    else if (outil === 'compter') {
      const suite = [...carte.plan.battements];
      if (sens > 0) touches = suite.slice(0, touches.length + 1);
      else touches = suite.slice(0, Math.max(0, touches.length - 1));
    } else if (outil === 'hauteur') pointes[active] += sens * 0.025;
    else {
      const [f] = carte.fenetres;
      pointes[active] = Math.max(
        f.de,
        Math.min(f.a, pointes[active] + sens * (e.shiftKey ? 0.04 : 0.01)),
      );
    }
    lireAuDessous();
    dessiner();
    return true;
  });
  jeu.peindre(dessiner);
  function niveauComplet() {
    return jeu.niveau.id === 'complet';
  }
  function chargerComplets() {
    for (const nom of niveaux.at(-1).vrais)
      ECG.vrais(nom).then((l) => {
        for (const x of l) {
          if (vraisComplets.some((v) => v.vrai === x.vrai)) continue;
          if (lireTout(x)) vraisComplets.push(x);
        }
      });
  }
  const jeuPret = true;
  new ResizeObserver(() => taille()).observe($('scene'));
  jeu.accueillir();
  // Pour les contrôles automatiques.
  globalThis.leCompas = {
    jeu,
    mesures,
    niveaux,
    patient,
    etat: () => ({ carte, pointes, angle, touches }),
    viserJuste,
  };
  function viserJuste(decale = 0) {
    const { m, plan } = carte;
    if (m.outil === 'cadran') angle = plan.valeur + decale;
    else if (m.outil === 'compter') touches = [...plan.battements];
    else corrigerPointes();
    lireAuDessous();
    dessiner();
  }
}
