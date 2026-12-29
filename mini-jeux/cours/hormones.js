'use strict';

// Scène du cours « Les hormones » : en haut, l’hypothalamus et l’hypophyse ; en bas, la ou les glandes
// du cas. Les ordres (jaune) descendent, l’hormone de la glande (bleu) remonte et serre le frein de
// l’hypophyse. Le déroulé du cours est dans moteur.js.
{
  const chefs = ['tsh', 'acth', 'fsh'];
  // Chaque glande : son ordre, son hormone, son nom.
  const glandes = {
    thyroide: { ordre: 'tsh', hormone: 't4', nom: 'Thyroïde', dit: ['TSH', 'T4'] },
    surrenale: {
      ordre: 'acth',
      hormone: 'cortisol',
      nom: 'Surrénale',
      dit: ['ACTH', 'Cortisol'],
    },
    gonades: { ordre: 'fsh', hormone: 'sexuelle', nom: 'Ovaires', dit: ['FSH, LH', 'Œstradiol'] },
  };
  const thyroide = { axe: 'thyroide' };
  const gestes = [
    {
      ...thyroide,
      nom: 'L’hypophyse commande',
      coup: 'Elle envoie ses ordres à la thyroïde : c’est la TSH.',
      consigne: 'Envoie de la TSH.',
      curseur: 'TSH envoyée',
      bouts: ['Aucune', 'Normale'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        poser(thyroide);
        if (x > 50) regler('tsh', 0);
        else eteindre('tsh');
        regler('t4', x > 50 ? 0 : -1);
        for (const k of ['scinti', 'pouls', 'cholesterol']) eteindre(k);
      },
      retenir: 'Sans ordre, la glande ne fabrique rien. Avec la TSH, la T4 devient normale.',
    },
    {
      ...thyroide,
      nom: 'La glande freine l’hypophyse',
      coup: 'La T4 remonte dans le sang et serre le frein.',
      consigne: 'Ajoute de la T4 dans le sang.',
      curseur: 'T4 dans le sang',
      bouts: ['Normale', 'Trop'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const trop = x > 45;
        poser({ ...thyroide, panne: trop ? { dehors: 't4' } : {} });
        regler('t4', trop ? 1 : 0);
        regler('tsh', trop ? -1 : 0);
        regler('pouls', trop ? 1 : 0);
        for (const k of ['scinti', 'cholesterol']) eteindre(k);
      },
      retenir: 'T4 haute : la TSH est freinée. Une hypophyse saine fait toujours l’inverse.',
    },
    {
      ...thyroide,
      nom: 'La glande tombe en panne',
      coup: 'L’hypophyse, elle, va bien.',
      consigne: 'Abîme la thyroïde.',
      curseur: 'État de la thyroïde',
      bouts: ['Intacte', 'Détruite'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        poser({
          ...thyroide,
          panne: { thyroide: x > 60 ? 'detruite' : x > 20 ? 'fatiguee' : null },
        });
        // L’hypophyse réagit la première : la TSH monte alors que la T4 est encore normale.
        regler('tsh', x > 20 ? 1 : 0);
        regler('t4', x > 60 ? -1 : 0);
        regler('pouls', x > 60 ? -1 : 0);
        regler('cholesterol', x > 60 ? 1 : 0);
        eteindre('scinti');
      },
      retenir: 'T4 basse, TSH haute : plus de frein, l’hypophyse réclame. La panne est en bas.',
    },
    {
      ...thyroide,
      nom: 'L’hypophyse tombe en panne',
      coup: 'La thyroïde, elle, va bien.',
      consigne: 'Abîme l’hypophyse.',
      curseur: 'État de l’hypophyse',
      bouts: ['Intacte', 'Détruite'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const morte = x > 50;
        poser({ ...thyroide, panne: morte ? { hypo: 'eteinte' } : {} });
        regler('tsh', morte ? 2 : 0);
        regler('t4', morte ? -1 : 0);
        regler('pouls', morte ? -1 : 0);
        regler('cholesterol', morte ? 1 : 0);
        eteindre('scinti');
      },
      retenir: 'T4 basse, TSH qui ne monte pas : elle est « inadaptée ». La panne est en haut.',
    },
    {
      ...thyroide,
      nom: 'Qui travaille sans écouter ?',
      coup: 'Un adénome fabrique trop, en bas ou en haut.',
      consigne: 'Monte l’adénome jusqu’à l’hypophyse.',
      curseur: 'Place de l’adénome',
      bouts: ['Thyroïde', 'Hypophyse'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const haut = x > 50;
        poser({
          ...thyroide,
          panne: haut ? { hypo: 'tumeur', pousse: 'thyroide' } : { thyroide: 'nodule' },
        });
        regler('t4', 1);
        regler('tsh', haut ? 2 : -1);
        regler('pouls', 1);
        if (haut) eteindre('scinti');
        else regler('scinti', 1);
        eteindre('cholesterol');
      },
      retenir: 'T4 haute : TSH freinée, c’est la thyroïde ; TSH pas freinée, c’est l’hypophyse.',
    },
  ];

  const or = '#ffd166',
    bleu = '#6fb7ff',
    rose = '#f2a0e8',
    violet = '#c9a6ff',
    orange = '#ffb27a',
    gris = '#5b6480',
    grisClair = '#8f9ab8',
    nuit = '#0b1020';

  function creerScene({ c, etat, calme, stopper }) {
    let tube = null,
      noeuds = {},
      cas = null,
      panne = {},
      figee = false,
      temps = 0,
      grains = [],
      g = null;
    const dus = {},
      doux = {}; // ce qui bouge en douceur : le frein, la taille d’un adénome
    const visible = (k) => noeuds[k]?.l > 0,
      vue = (k) => !figee && visible(k) && etat[k].connu,
      valeur = (k) => etat[k].but;

    // ---------- Géométrie ----------
    function courbe(a, b, d, e) {
      return Array.from({ length: 19 }, (_, i) => {
        const t = i / 18,
          v = 1 - t;
        return [0, 1].map(
          (k) => v ** 3 * a[k] + 3 * v * v * t * b[k] + 3 * v * t * t * d[k] + t ** 3 * e[k],
        );
      });
    }
    const longueur = (chemin) =>
      chemin
        .slice(1)
        .reduce((n, [x, y], i) => n + Math.hypot(x - chemin[i][0], y - chemin[i][1]), 0);
    // Debout, l’hypophyse est en haut ; sur un cadre large et bas, elle est à gauche.
    function mesurer() {
      const { x, y, l, h } = tube,
        couche = l > h * 1.75,
        liste = Object.keys(glandes).filter(
          (nom) => visible(glandes[nom].ordre) || visible(glandes[nom].hormone),
        ),
        n = liste.length || 1,
        // La longueur entre l’hypophyse et les glandes, et la largeur pour les poser côte à côte.
        long = couche ? l : h,
        large = couche ? h : l,
        u = Math.min(long / 100, large / (n === 1 ? 92 : n * 46)),
        P = (a, b) => (couche ? [x + a, y + h / 2 + b] : [x + l / 2 + b, y + a]);
      const chefA = couche ? u * 24 : u * 27,
        chef = P(chefA, 0),
        cerveau = P(chefA - u * (couche ? 15 : 16), 0),
        bas = Math.min(long - u * 26, chefA + u * 62);
      const places = liste.map((nom, i) => {
        const ecart = n === 1 ? 0 : (i - (n - 1) / 2) * (large / n) * 0.98,
          lieu = P(bas, ecart),
          r = u * (n === 1 ? 15 : 12),
          cote = n === 1 ? 1 : ecart < 0 ? -1 : 1,
          bombe = n === 1 ? u * 30 : u * 9,
          part = (sens, jeu) => {
            const sortie = P(chefA + u * 1.5, sens * u * 7.5),
              arrivee = P(
                bas - r * (n === 1 ? 0.3 : 1.15),
                ecart + sens * r * (n === 1 ? 1.75 : 0.45),
              ),
              a = P(chefA + u * 8, sens * jeu + ecart * 0.25),
              b = P(bas - r * 2, ecart + sens * jeu * (n === 1 ? 1.15 : 0.6));
            return courbe(sortie, a, b, arrivee);
          };
        return {
          nom,
          lieu,
          r,
          ordre: part(cote, bombe),
          retour: part(-cote, bombe).reverse(),
        };
      });
      g = { x, y, l, h, u, couche, n, P, chef, cerveau, places, bas, chefA, large };
      g.tige = [cerveau, chef];
      // Deux petits témoins de chaque côté de la glande : cœur, main, os.
      const recul = Math.min(large / 2 - u * 9, u * 38);
      g.temoins = [P(bas + u * 11, -recul), P(bas + u * 11, recul)];
    }

    // ---------- Quantités ----------
    const genre = (nom) => glandes[nom];
    // Ce que l’hypophyse envoie : 0 freinée, 1 normale, plus si elle réclame ou s’emballe.
    function ordres(nom) {
      const { ordre } = genre(nom);
      if (!vue(ordre)) return null;
      const v = valeur(ordre);
      if (v === 2) return debordante(nom) ? 2.2 : 0.25;
      return v > 0.25 ? 2.4 : v < -0.25 ? 0 : 1;
    }
    // Ce qui serre le frein : l’hormone de la glande, ou le comprimé.
    function serre(nom) {
      const v = verse(nom);
      if (nom !== 'surrenale' || !panne.dehors?.startsWith('corticoide')) return v;
      return vue('acth') || vue('cortisol') ? (panne.dehors === 'corticoide' ? 2.4 : 0.5) : null;
    }
    const debordante = (nom) => panne.pousse === nom || panne.hypo === 'tropDOrdre';
    // Ce que la glande verse dans le sang : null tant qu’on ne le sait pas.
    function verse(nom) {
      const { hormone, ordre } = genre(nom);
      if (visible(hormone)) return vue(hormone) ? [0.22, 1, 2.4][valeur(hormone) + 1] : null;
      return vue(ordre) ? 0.22 : null; // un duo où l’énoncé dit qu’elle est basse
    }
    const duDehors = { t4: 'thyroide', t4faible: 'thyroide', oestradiol: 'gonades' };
    // Qui apporte l’hormone : la glande, ou un comprimé.
    const parComprime = (nom) =>
      duDehors[panne.dehors] === nom ||
      (nom === 'surrenale' && panne.dehors?.startsWith('corticoide'));

    // ---------- Particules ----------
    function semer(dt) {
      const naitre = (cle, rythme, faire) => {
        dus[cle] = (dus[cle] ?? 0) + dt * rythme;
        while (dus[cle] >= 1) {
          dus[cle]--;
          faire();
        }
      };
      for (const p of g.places) {
        const o = ordres(p.nom),
          v = serre(p.nom);
        if (o) naitre(`o-${p.nom}`, o * 1.5, () => partir(p.ordre, or, 1));
        if (v) naitre(`h-${p.nom}`, v * 1.5, () => partir(source(p), bleu, 1));
        // La glande qui fuit perd aussi ses réserves tout autour.
        if (panne[p.nom] === 'fuite' && v)
          naitre('fuite', 5, () => {
            const a = Math.random() * 7,
              d = p.r * (1.5 + Math.random());
            partir(
              [p.lieu, [p.lieu[0] + Math.cos(a) * d, p.lieu[1] + Math.sin(a) * d * 0.8]],
              bleu,
              0.6,
            );
          });
        if (p.nom === 'surrenale' && vue('aldosterone')) {
          const [x, y] = p.lieu,
            combien = [0, 1, 2][valeur('aldosterone') + 1];
          if (combien)
            naitre('aldo', combien * 1.4, () => {
              const d = (Math.random() - 0.5) * p.r * 0.7;
              partir(
                [
                  [x + d, y - p.r * 0.62],
                  [x + d * 1.3, y + p.r * 0.5],
                ],
                rose,
                0.8,
              );
            });
        }
        if (p.nom === 'gonades' && vue('progestatif') && valeur('progestatif') === 0)
          naitre('regles', 2.2, () => {
            const [x, y] = p.lieu,
              d = (Math.random() - 0.5) * p.r * 0.2;
            partir(
              [
                [x + d, y + p.r * 0.75],
                [x + d, y + p.r * 1.5],
              ],
              '#ff6f6f',
              0.8,
            );
          });
      }
      if (vue('prolactine')) {
        const v = valeur('prolactine'),
          [x, y] = g.chef,
          u = g.u;
        naitre('prl', [0.2, 0.7, 3.4][v + 1], () => {
          // Elle quitte l’hypophyse par le côté ; en excès, elle remonte faire taire l’hypothalamus.
          const s = Math.random() < 0.5 ? -1 : 1,
            fin = v > 0 ? g.cerveau : [x + s * u * 24, y - u * (2 + Math.random() * 8)];
          partir([[x + s * u * 6, y], [x + s * u * 15, y - u * 5], fin], violet, 0.8);
        });
      }
      // L’ordre de l’hypothalamus, par impulsions.
      const appel = appels();
      if (appel) naitre('gnrh', appel, () => partir(g.tige, '#f2f5fb', 0.55));
    }
    const source = (p) => (parComprime(p.nom) ? [comprime(), ...p.retour.slice(9)] : p.retour);
    function partir(chemin, couleur, taille) {
      if (grains.length < 220)
        grains.push({ chemin, couleur, taille, d: 0, fin: longueur(chemin) });
    }
    function appels() {
      if (panne.hypo === 'sansOrdre') return 0;
      if (visible('prolactine') && vue('prolactine') && valeur('prolactine') > 0) return 0;
      if (panne.hypo === 'tropDOrdre') return 4;
      if (panne.dehors === 'impulsions') return Math.sin(temps * 2.4) > 0.55 ? 9 : 0;
      if (panne.dehors === 'continu') return 7;
      return 1;
    }

    // ---------- Pinceaux ----------
    function rond(x, y, r, plein, bord, large = 1.5) {
      c.beginPath();
      c.arc(x, y, Math.max(0, r), 0, 7);
      if (plein) ((c.fillStyle = plein), c.fill());
      if (bord) ((c.strokeStyle = bord), (c.lineWidth = large), c.stroke());
    }
    function ovale(x, y, a, b, tour, plein, bord, large = 1.5) {
      c.beginPath();
      c.ellipse(x, y, a, b, tour, 0, 7);
      if (plein) ((c.fillStyle = plein), c.fill());
      if (bord) ((c.strokeStyle = bord), (c.lineWidth = large), c.stroke());
    }
    function ligne(points, couleur, large, tirets = []) {
      c.strokeStyle = couleur;
      c.lineWidth = large;
      c.lineCap = c.lineJoin = 'round';
      c.setLineDash(tirets);
      c.beginPath();
      points.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y)));
      c.stroke();
      c.setLineDash([]);
    }
    function mots(texte, x, y, couleur, taille, cote = 'center') {
      c.font = `700 ${taille}px system-ui`;
      c.textAlign = cote;
      c.textBaseline = 'middle';
      c.lineWidth = 4;
      c.lineJoin = 'round';
      c.strokeStyle = nuit;
      // Un nom ne sort jamais du cadre.
      const demi = c.measureText(texte).width / 2;
      if (cote === 'center') x = Math.min(Math.max(x, tube.x + demi), tube.x + tube.l - demi);
      c.strokeText(texte, x, y);
      c.fillStyle = couleur;
      c.fillText(texte, x, y);
    }
    function lueur(couleur, force, dessin) {
      c.save();
      c.shadowColor = couleur;
      c.shadowBlur = force;
      dessin();
      c.restore();
    }
    // Deux traits brisés : la partie est morte.
    function fissure(x, y, r) {
      ligne(
        [
          [x - r * 0.5, y - r * 0.6],
          [x - r * 0.05, y - r * 0.15],
          [x - r * 0.3, y + r * 0.15],
          [x + r * 0.25, y + r * 0.65],
        ],
        nuit,
        Math.max(2, r * 0.14),
      );
    }
    function dodo(x, y, taille) {
      const t = calme ? 0.5 : (temps * 0.5) % 1;
      for (const [i, d] of [0, 0.5].entries()) {
        const p = (t + d) % 1;
        c.globalAlpha = Math.sin(p * Math.PI);
        mots(
          'z',
          x + taille * (0.3 + p * 0.9),
          y - taille * p * 1.5,
          '#cfe0ff',
          taille * (0.8 + i * 0.25),
        );
      }
      c.globalAlpha = 1;
    }
    const pouls = () => {
      const rythme = { '-1': 0.75, 0: 1.2, 1: 2.4 }[valeur('pouls')] ?? 1.2,
        t = (temps * rythme) % 1;
      return calme ? 0 : Math.max(0, Math.sin(t * 9)) * Math.exp(-t * 5);
    };
    const palpite = (v = 3) => (calme ? 0.5 : 0.5 + 0.5 * Math.sin(temps * v));

    // ---------- L’hypophyse ----------
    const comprime = () => {
      const p = g.places[0];
      // Un comprimé qui ne remplace pas l’hormone de cette glande reste à l’écart.
      if (!parComprime(p.nom)) return g.P(g.chefA - g.u * 6, -g.u * 31);
      return p.retour[9].map((v, i) => v + (p.retour[9][i] - p.ordre[9][i]) * 0.17);
    };
    function dessinerChef() {
      const { u, chef, cerveau, couche } = g,
        [x, y] = chef,
        [a, b] = cerveau,
        etatH = panne.hypo,
        enHaut = etatH === 'sansOrdre' || etatH === 'tropDOrdre';
      // L’hypothalamus : le dessous du cerveau.
      c.save();
      c.translate(a, b);
      if (couche) c.rotate(-Math.PI / 2);
      const actif = etatH === 'tropDOrdre';
      c.fillStyle = etatH === 'sansOrdre' ? '#4b5270' : '#6d5a8c';
      c.strokeStyle = etatH === 'sansOrdre' ? grisClair : '#c9b4ef';
      c.lineWidth = 2;
      c.beginPath();
      c.moveTo(-u * 14, -u * 6);
      c.quadraticCurveTo(-u * 13, u * 1.5, -u * 4, u * 2.6);
      c.quadraticCurveTo(0, u * 6, u * 4, u * 2.6);
      c.quadraticCurveTo(u * 13, u * 1.5, u * 14, -u * 6);
      c.quadraticCurveTo(0, -u * 10, -u * 14, -u * 6);
      c.fill();
      c.stroke();
      c.restore();
      if (actif) lueur(orange, 14 + 10 * palpite(5), () => rond(a, b, u * 3.6, orange, '#fff3cf'));
      // La tige.
      const plie = etatH === 'tige' ? u * 3 : 0,
        milieu = [(a + x) / 2 + (couche ? 0 : plie), (b + y) / 2 + (couche ? plie : 0)];
      ligne([cerveau, milieu, chef], '#8a76ad', u * 2.6);
      ligne([cerveau, milieu, chef], nuit, u * 0.9);
      // La glande elle-même.
      const morte = etatH === 'eteinte' || etatH === 'ecrasee',
        dort = etatH === 'endormie',
        plein = morte ? gris : dort ? '#5f6f9c' : '#d98fb0',
        bord = morte ? grisClair : dort ? '#a9bbe6' : '#ffd0e2',
        crie = chefs.some((k) => vue(k) && valeur(k) === 1);
      const corps = () =>
        ovale(x, y, u * (couche ? 5.4 : 7), u * (couche ? 7 : 5.4), 0, plein, bord, 2);
      if (crie) lueur(or, 16 + 12 * palpite(6), corps);
      else corps();
      if (morte) fissure(x, y, u * 4.6);
      if (dort) dodo(x - u * 14, y - u * 4, u * 6);
      const grosse = { ecrasee: 8, tige: 8.5, tumeur: 4.4, calmee: 2 }[etatH];
      if (grosse) {
        doux.tumeur += (grosse - (doux.tumeur ?? 0)) * 0.12;
        const muette = etatH === 'ecrasee' || etatH === 'tige',
          s = panne.pousse === 'prolactine' ? violet : or,
          ou = muette
            ? couche
              ? [x + u * 1, y - u * 5]
              : [x - u * 5, y - u * 2.5]
            : [x + u * 2, y + u * 1];
        const boule = () =>
          rond(...ou, u * doux.tumeur, muette ? '#7a6a58' : s, muette ? '#cdb795' : '#fff3cf', 2);
        if (muette || etatH === 'calmee') boule();
        else lueur(s, 10 + 10 * palpite(4), boule);
      } else doux.tumeur = 0;
      // Où l’ordre de l’hypothalamus s’arrête.
      const coupee =
        etatH === 'sansOrdre' ||
        (visible('prolactine') && vue('prolactine') && valeur('prolactine') > 0);
      if (coupee) stopper(milieu[0], milieu[1], Math.max(8, u * 3.2));
      const police = Math.max(12, Math.min(16, u * 4.6));
      if (couche) {
        mots('Hypophyse', x + u * 2, y - u * 13, '#ffd0e2', police);
        if (enHaut) mots('Hypothalamus', a + u * 8, b + u * 18, '#dccdf7', police);
      } else {
        mots('Hypophyse', x + u * 9, y - u * 3.5, '#ffd0e2', police, 'left');
        if (enHaut) mots('Hypothalamus', a + u * 15.5, b - u * 4, '#dccdf7', police, 'left');
      }
    }
    // Le frein : une mâchoire que l’hormone de la glande serre contre l’hypophyse.
    function dessinerFrein(p) {
      const { chef, u } = g,
        fin = p.retour.at(-1),
        avant = p.retour.at(-3),
        angle = Math.atan2(chef[1] - avant[1], chef[0] - avant[0]),
        v = serre(p.nom),
        but = v === null ? 0.35 : v > 1.5 ? 1 : v < 0.5 ? 0 : 0.6,
        cle = `frein-${p.nom}`;
      doux[cle] = (doux[cle] ?? 0.35) + (but - (doux[cle] ?? 0.35)) * 0.1;
      const s = doux[cle],
        d = u * 4.6 * (1 - s) - u * 1.2,
        x = fin[0] - Math.cos(angle) * d,
        y = fin[1] - Math.sin(angle) * d;
      c.save();
      c.translate(x, y);
      c.rotate(angle);
      c.fillStyle = v === null ? '#46506e' : s > 0.8 ? bleu : '#4f7fb5';
      c.strokeStyle = '#cfe0ff';
      c.lineWidth = 1.5;
      c.shadowColor = bleu;
      c.shadowBlur = v !== null && s > 0.8 ? 14 : 0;
      c.beginPath();
      c.roundRect(-u * 1.5, -u * 5, u * 2.6, u * 10, u);
      c.fill();
      c.stroke();
      c.restore();
    }

    // ---------- Les glandes ----------
    function dessinerThyroide(x, y, r) {
      const e = panne.thyroide,
        morte = e === 'detruite',
        teinte = {
          detruite: [gris, grisClair],
          fatiguee: ['#8a6d7a', '#cbb0b8'],
          fuite: ['#c4483f', '#ffb0a0'],
          vide: ['#3a3550', '#a99bc4'],
          endormie: ['#5f5f86', '#a9b0d6'],
          bloquee: ['#7d6470', '#c9adb6'],
        }[e] ?? ['#b86a63', '#f3c2b0'];
      // La trachée, derrière.
      c.fillStyle = '#26304d';
      c.fillRect(x - r * 0.26, y - r * 1.05, r * 0.52, r * 2.1);
      for (let i = -3; i <= 3; i++)
        ligne(
          [
            [x - r * 0.26, y + i * r * 0.3],
            [x + r * 0.26, y + i * r * 0.3],
          ],
          '#52608a',
          2,
        );
      const lobe = (s) =>
          ovale(x + s * r * 0.62, y - r * 0.12, r * 0.42, r * 0.82, s * 0.2, ...teinte, 2),
        tout = () => {
          ovale(x, y + r * 0.34, r * 0.5, r * 0.2, 0, ...teinte, 2);
          lobe(-1);
          lobe(1);
        };
      const scinti = vue('scinti') ? valeur('scinti') : null;
      if (e === 'poussee') lueur(orange, 10 + 10 * palpite(4), tout);
      else tout();
      if (morte) for (const s of [-1, 1]) fissure(x + s * r * 0.62, y - r * 0.1, r * 0.55);
      if (e === 'endormie') dodo(x + r * 0.9, y - r * 0.6, r * 0.5);
      if (e === 'bloquee') stopper(x, y + r * 0.34, r * 0.3);
      // Ce que la glande capte, comme sur la scintigraphie.
      if (scinti === 0)
        for (const s of [-1, 1])
          for (let i = 0; i < 9; i++)
            lueur('#fff3cf', 8, () =>
              rond(
                x + s * r * (0.62 + 0.2 * Math.sin(i * 2.4)),
                y - r * 0.12 + r * 0.15 * (i - 4),
                r * 0.09,
                '#fff3cf',
              ),
            );
      const nodules = {
        nodule: [[0.66, 0.05, 0.3]],
        nodules: [
          [-0.6, -0.4, 0.22],
          [-0.62, 0.25, 0.26],
          [0.6, -0.1, 0.27],
          [0.66, -0.6, 0.17],
          [0.05, 0.36, 0.16],
        ],
      }[e];
      for (const [a, b, d] of nodules ?? []) {
        const capte = scinti > 0,
          boule = () => rond(x + a * r, y + b * r, d * r, capte ? '#fff3cf' : orange, '#ffe2c2', 2);
        if (capte) lueur('#fff3cf', 14, boule);
        else boule();
      }
      // Des anticorps en Y : ils détruisent, ou ils poussent.
      if (e === 'poussee' || (morte && !panne.dehors))
        for (let i = 0; i < 6; i++) {
          const a = i * 1.05 + 0.5 + (calme ? 0 : Math.sin(temps + i) * 0.06),
            px = x + Math.cos(a) * r * 1.35,
            py = y - r * 0.1 + Math.sin(a) * r * 1.02;
          anticorps(px, py, a, r * 0.2, e === 'poussee' ? orange : '#ff9b91');
        }
    }
    function anticorps(x, y, angle, t, couleur) {
      c.save();
      c.translate(x, y);
      c.rotate(angle + Math.PI / 2);
      ligne(
        [
          [0, -t],
          [0, 0],
          [-t * 0.7, t * 0.8],
        ],
        couleur,
        Math.max(1.6, t * 0.22),
      );
      ligne(
        [
          [0, 0],
          [t * 0.7, t * 0.8],
        ],
        couleur,
        Math.max(1.6, t * 0.22),
      );
      c.restore();
    }
    function dessinerSurrenale(x, y, r) {
      const e = panne.surrenale,
        ky = y + r * 0.72;
      // Le rein, dessous.
      c.fillStyle = '#8d4f5c';
      c.strokeStyle = '#d9a0a8';
      c.lineWidth = 2;
      c.beginPath();
      c.moveTo(x - r * 0.75, ky);
      c.bezierCurveTo(x - r * 0.95, ky - r * 0.85, x + r * 0.95, ky - r * 0.85, x + r * 0.75, ky);
      c.bezierCurveTo(
        x + r * 0.7,
        ky + r * 0.6,
        x + r * 0.3,
        ky + r * 0.6,
        x + r * 0.12,
        ky + r * 0.25,
      );
      c.quadraticCurveTo(x, ky + r * 0.12, x - r * 0.12, ky + r * 0.25);
      c.bezierCurveTo(x - r * 0.3, ky + r * 0.6, x - r * 0.7, ky + r * 0.6, x - r * 0.75, ky);
      c.fill();
      c.stroke();
      // La surrénale, en chapeau : la couche du dehors fait l’aldostérone, le dedans fait le cortisol.
      const morte = e === 'detruite' || e === 'sang',
        chapeau = (k, plein, bord, large) => {
          c.beginPath();
          c.moveTo(x - r * 0.95 * k, y + r * 0.3 * k);
          c.quadraticCurveTo(x - r * 0.5 * k, y - r * 0.35 * k, x, y - r * 0.95 * k);
          c.quadraticCurveTo(x + r * 0.5 * k, y - r * 0.35 * k, x + r * 0.95 * k, y + r * 0.3 * k);
          c.quadraticCurveTo(x, y - r * 0.12 * k, x - r * 0.95 * k, y + r * 0.3 * k);
          c.fillStyle = plein;
          c.fill();
          if (bord) ((c.strokeStyle = bord), (c.lineWidth = large), c.stroke());
        };
      const gonfle = e === 'bloc' ? 1.18 : 1,
        dort = e === 'endormie';
      const dehors = morte || e === 'bloc' ? '#6a6580' : '#b368ab';
      chapeau(gonfle, dehors, morte ? grisClair : '#f7c6f1', 2);
      c.save();
      c.translate(0, -r * 0.06);
      chapeau(gonfle * 0.68, morte ? gris : dort ? '#5f5f86' : '#e0a04f');
      c.restore();
      if (e === 'detruite') fissure(x, y - r * 0.15, r * 0.7);
      if (e === 'detruite' && !panne.dehors)
        for (const a of [-2.7, -2.1, -1.05, -0.45])
          anticorps(x + Math.cos(a) * r * 1.05, y + Math.sin(a) * r * 0.85, a, r * 0.2, '#ff9b91');
      if (e === 'sang')
        lueur('#ff4d4d', 12, () => {
          ovale(x - r * 0.1, y - r * 0.25, r * 0.42, r * 0.3, 0.3, '#c42d35', '#ff9b91');
          rond(x + r * 0.42, y - r * 0.02, r * 0.17, '#c42d35', '#ff9b91');
        });
      if (dort) dodo(x + r * 0.7, y - r * 0.55, r * 0.5);
      if (e === 'bloc') stopper(x, y - r * 0.28, r * 0.27);
      if (e === 'nodule')
        lueur(orange, 10 + 10 * palpite(4), () =>
          rond(x + r * 0.42, y - r * 0.32, r * 0.32, orange, '#ffe2c2', 2),
        );
    }
    function dessinerGonades(x, y, r) {
      const e = panne.gonades,
        morte = e === 'detruite';
      if (panne.homme) {
        for (const s of [-1, 1]) {
          ligne(
            [
              [x + s * r * 0.45, y - r * 0.9],
              [x + s * r * 0.55, y - r * 0.3],
            ],
            '#b98ab0',
            r * 0.12,
          );
          ovale(
            x + s * r * 0.5,
            y + r * 0.15,
            r * 0.4,
            r * 0.55,
            s * 0.12,
            '#c98a9a',
            '#ffd0dc',
            2,
          );
          c.beginPath();
          c.arc(x + s * r * 0.5, y + r * 0.15, r * 0.52, s > 0 ? -1.2 : 1.9, s > 0 ? 1.2 : 4.3);
          c.strokeStyle = '#e9b6c6';
          c.lineWidth = r * 0.1;
          c.stroke();
        }
        return;
      }
      // Les trompes, puis l’utérus, puis les ovaires.
      for (const s of [-1, 1])
        ligne(
          courbe(
            [x + s * r * 0.3, y - r * 0.42],
            [x + s * r * 0.7, y - r * 0.9],
            [x + s * r * 1.25, y - r * 0.75],
            [x + s * r * 1.25, y - r * 0.2],
          ),
          '#b9748c',
          r * 0.13,
        );
      c.fillStyle = '#a85a75';
      c.strokeStyle = '#f0b3c6';
      c.lineWidth = 2;
      c.beginPath();
      c.moveTo(x - r * 0.42, y - r * 0.42);
      c.quadraticCurveTo(x, y - r * 0.75, x + r * 0.42, y - r * 0.42);
      c.quadraticCurveTo(x + r * 0.42, y + r * 0.05, x + r * 0.17, y + r * 0.35);
      c.lineTo(x + r * 0.17, y + r * 0.8);
      c.lineTo(x - r * 0.17, y + r * 0.8);
      c.lineTo(x - r * 0.17, y + r * 0.35);
      c.quadraticCurveTo(x - r * 0.42, y + r * 0.05, x - r * 0.42, y - r * 0.42);
      c.fill();
      c.stroke();
      // La muqueuse : épaisse si l’œstradiol est là, et si on le sait.
      const v = verse('gonades'),
        epaisse = v === null ? 0.12 : v > 0.5 ? 0.2 : 0.05;
      doux.muqueuse = (doux.muqueuse ?? 0.12) + (epaisse - (doux.muqueuse ?? 0.12)) * 0.08;
      const m = doux.muqueuse;
      c.beginPath();
      c.moveTo(x - r * (0.06 + m), y - r * 0.38);
      c.lineTo(x + r * (0.06 + m), y - r * 0.38);
      c.lineTo(x + r * 0.05, y + r * 0.35);
      c.lineTo(x - r * 0.05, y + r * 0.35);
      c.closePath();
      c.fillStyle = '#ff8fa8';
      c.fill();
      if (panne.uterus)
        for (const [i, h] of [-0.28, -0.1, 0.1].entries())
          ligne(
            [
              [x - r * (0.24 - i * 0.05), y + r * h],
              [x + r * (0.24 - i * 0.05), y + r * (h + 0.08)],
            ],
            '#f2f5fb',
            Math.max(2, r * 0.08),
          );
      for (const s of [-1, 1]) {
        const ox = x + s * r * 1.12,
          oy = y + r * 0.12;
        ovale(
          ox,
          oy,
          r * 0.36,
          r * 0.27,
          s * 0.3,
          morte ? gris : '#e3b27c',
          morte ? grisClair : '#ffe2b8',
          2,
        );
        if (morte) fissure(ox, oy, r * 0.28);
        else
          for (const [a, b, d] of [
            [-0.13, -0.04, 0.07],
            [0.1, 0.07, 0.09],
            [0.08, -0.1, 0.05],
          ])
            rond(ox + a * r, oy + b * r, d * r, '#fff3cf');
      }
      if (e === 'kyste')
        lueur(orange, 10 + 10 * palpite(4), () =>
          rond(x + r * 1.2, y + r * 0.1, r * 0.4, orange, '#ffe2c2', 2),
        );
    }

    // ---------- Les témoins : cœur, main, os ----------
    function coeur([x, y], t) {
      const b = 1 + pouls() * 0.3;
      c.save();
      c.translate(x, y);
      c.scale(b, b);
      c.beginPath();
      c.moveTo(0, t * 0.8);
      c.bezierCurveTo(-t * 1.3, -t * 0.1, -t * 0.7, -t, 0, -t * 0.35);
      c.bezierCurveTo(t * 0.7, -t, t * 1.3, -t * 0.1, 0, t * 0.8);
      c.fillStyle = '#d9485a';
      c.fill();
      c.strokeStyle = '#ffb3bd';
      c.lineWidth = 2;
      c.stroke();
      c.restore();
    }
    // Une goutte de sang, avec le potassium que le rein a gardé.
    function sang([x, y], t) {
      const places = [
          [0, 0],
          [-0.5, -0.32],
          [0.5, -0.32],
          [0, 0.58],
          [0, -0.62],
          [-0.52, 0.32],
          [0.52, 0.32],
        ],
        v = valeur('potassium'),
        choisies = v < 0 ? places.slice(0, 1) : v > 0 ? places : places.slice(1, 4);
      rond(x, y, t * 1.15, '#7d2433', '#ff9b91', 2);
      for (const [a, b] of choisies) {
        rond(x + a * t, y + b * t, t * 0.29, nuit, orange, 1.5);
        c.font = `700 ${t * 0.3}px system-ui`;
        c.textAlign = 'center';
        c.textBaseline = 'middle';
        c.fillStyle = orange;
        c.fillText('K⁺', x + a * t, y + b * t + 0.5);
      }
    }
    // La paume : ses plis brunissent quand l’ACTH déborde.
    function paume([x, y], t) {
      const v = valeur('peau'),
        [chair, pli] = [
          ['#f6e3da', '#d9bcb0'],
          ['#e6b89a', '#b98667'],
          ['#b98458', '#4d2b17'],
          ['#f0c9b8', '#c99583'],
        ][v + 1];
      c.save();
      c.translate(x, y);
      c.lineCap = 'round';
      for (const [a, b, d, e] of [
        [-0.5, 0.15, -0.95, -0.25],
        [-0.32, -0.3, -0.42, -0.95],
        [-0.08, -0.35, -0.08, -1.12],
        [0.16, -0.33, 0.24, -1.02],
        [0.38, -0.2, 0.56, -0.75],
      ])
        ligne(
          [
            [a * t, b * t],
            [d * t, e * t],
          ],
          chair,
          t * 0.25,
        );
      c.fillStyle = chair;
      c.beginPath();
      c.roundRect(-t * 0.58, -t * 0.42, t * 1.12, t * 1.2, t * 0.35);
      c.fill();
      const plis = v === 1 ? 0.13 : 0.06;
      ligne(
        [
          [-t * 0.4, t * 0.02],
          [0, -t * 0.08],
          [t * 0.4, -t * 0.12],
        ],
        pli,
        t * plis,
      );
      ligne(
        [
          [-t * 0.42, t * 0.12],
          [0, t * 0.18],
          [t * 0.3, t * 0.42],
        ],
        pli,
        t * plis,
      );
      ligne(
        [
          [-t * 0.36, t * 0.05],
          [-t * 0.12, t * 0.35],
          [-t * 0.14, t * 0.65],
        ],
        pli,
        t * plis,
      );
      if (v === 2)
        for (const [a, b, d] of [
          [0.25, 0.1, 0.17],
          [-0.2, 0.45, 0.13],
          [0.1, -0.28, 0.1],
        ])
          rond(a * t, b * t, d * t, '#7c4a9ccc');
      c.restore();
    }
    function osseux([x, y], t) {
      const v = valeur('os'),
        k = v === 1 ? 1.25 : 1;
      c.save();
      c.translate(x, y);
      c.rotate(-0.5);
      c.fillStyle = v === -1 ? '#cfc7b4' : '#f4ecd8';
      c.strokeStyle = '#8b8069';
      c.lineWidth = 1.5;
      for (const s of [-1, 1])
        for (const h of [-1, 1])
          rond(s * t * 0.85 * k, h * t * 0.24, t * 0.3, c.fillStyle, '#8b8069');
      c.fillStyle = v === -1 ? '#cfc7b4' : '#f4ecd8';
      c.beginPath();
      c.roundRect(-t * 0.85 * k, -t * 0.22, t * 1.7 * k, t * 0.44, t * 0.1);
      c.fill();
      if (v === -1) {
        for (const [a, b] of [
          [-0.5, 0.02],
          [-0.2, -0.08],
          [0.1, 0.06],
          [0.4, -0.04],
        ])
          rond(a * t, b * t, t * 0.09, '#4a4335');
        ligne(
          [
            [t * 0.2, -t * 0.24],
            [t * 0.28, 0],
            [t * 0.18, t * 0.24],
          ],
          '#4a4335',
          2,
        );
      }
      c.restore();
    }

    // ---------- Ce qui vient de dehors ----------
    function dessinerDehors() {
      const d = panne.dehors,
        { u } = g;
      if (!d) return;
      if (d === 'iode') {
        const p = g.places[0],
          [x, y] = p.lieu;
        for (let i = 0; i < 5; i++) {
          const t = calme ? i / 5 : (temps * 0.35 + i / 5) % 1,
            a = 2.2 + i * 0.35,
            r = p.r * (2.3 - 1.4 * t);
          c.globalAlpha = Math.sin(t * Math.PI);
          const px = x + Math.cos(a) * r,
            py = y + Math.sin(a) * r * 0.8;
          rond(px, py, Math.max(8, u * 2.6), nuit, '#b79cff', 1.5);
          c.font = `700 ${Math.max(10, u * 3.2)}px system-ui`;
          c.textAlign = 'center';
          c.textBaseline = 'middle';
          c.fillStyle = '#d6c6ff';
          c.fillText('I', px, py + 1);
        }
        c.globalAlpha = 1;
        return;
      }
      if (d === 'impulsions' || d === 'continu') {
        const [x, y] = g.cerveau;
        rond(x, y, u * 4.2, nuit, '#f2f5fb', 2);
        mots('GnRH', x, y, '#f2f5fb', Math.max(10, u * 2.9));
        return;
      }
      const [x, y] = comprime(),
        t = Math.max(9, u * 3.6);
      c.save();
      c.translate(x, y);
      c.rotate(-0.5);
      c.beginPath();
      c.roundRect(-t, -t * 0.5, t * 2, t, t * 0.5);
      c.fillStyle = '#f2f5fb';
      c.fill();
      c.beginPath();
      c.roundRect(-t, -t * 0.5, t, t, [t * 0.5, 0, 0, t * 0.5]);
      c.fillStyle = bleu;
      c.fill();
      c.strokeStyle = nuit;
      c.lineWidth = 1.5;
      c.beginPath();
      c.roundRect(-t, -t * 0.5, t * 2, t, t * 0.5);
      c.stroke();
      c.restore();
      if (!parComprime(g.places[0].nom))
        mots('T4', x, y + t * 1.7, bleu, Math.max(12, Math.min(16, u * 4.6)));
    }

    function dessiner() {
      if (!tube || !g) return;
      const { u, couche, n } = g,
        police = Math.max(12, Math.min(16, u * 4.6));
      // Les deux trajets : l’ordre en jaune, le retour en bleu.
      for (const p of g.places) {
        c.globalAlpha = 0.32;
        ligne(p.ordre, or, Math.max(2, u * 1.1));
        ligne(source(p), bleu, Math.max(2, u * 1.1));
        c.globalAlpha = 1;
        const { ordre, hormone, nom, dit } = glandes[p.nom],
          sait = visible(hormone) || verse(p.nom) !== null;
        ({
          thyroide: dessinerThyroide,
          surrenale: dessinerSurrenale,
          gonades: dessinerGonades,
        })[p.nom](...p.lieu, p.r);
        const titre = p.nom === 'gonades' && panne.homme ? 'Testicules' : nom,
          bas = p.r * (p.nom === 'surrenale' ? 1.35 : 1.18) + police * 0.6;
        if (couche && n > 1)
          mots(titre, p.lieu[0] + p.r * 1.9 + u * 12, p.lieu[1], '#dfe6f5', police);
        else
          mots(
            titre,
            p.lieu[0],
            Math.min(p.lieu[1] + bas, g.y + g.h - police * 0.55),
            '#dfe6f5',
            police,
          );
        // Les noms des hormones, au milieu de leur trajet.
        const pose = (chemin, texte, couleur, vu) => {
          const [x, y] = chemin[Math.round(chemin.length * (n === 1 ? 0.5 : 0.62))],
            ecart = n === 1 ? 1 : 0;
          c.globalAlpha = vu ? 1 : 0.6;
          const loin = c.measureText(texte).width;
          if (couche)
            mots(texte, x, y + (y > p.lieu[1] ? 1 : -1) * police * 0.95 * ecart, couleur, police);
          else
            mots(
              texte,
              x + (x > p.lieu[0] ? 1 : -1) * ecart * (loin * 0.5 + 8),
              y,
              couleur,
              police,
            );
          c.globalAlpha = 1;
        };
        c.font = `700 ${police}px system-ui`;
        if (n === 1) {
          pose(p.ordre, dit[0], or, vue(ordre));
          if (sait && !(panne.dehors && parComprime(p.nom)))
            pose(p.retour, panne.homme ? 'Testostérone' : dit[1], bleu, verse(p.nom) !== null);
        }
      }
      for (const { chemin, couleur, taille, d, fin } of grains) {
        const point = surChemin(chemin, d);
        if (!point) continue;
        c.globalAlpha = Math.min(1, d / 14, (fin - d) / 14 + 0.15);
        rond(...point, Math.max(2.6, u * 1.7 * taille), couleur, nuit);
      }
      c.globalAlpha = 1;
      for (const p of g.places) dessinerFrein(p);
      dessinerChef();
      dessinerDehors();
      if (n === 1) {
        const t = Math.max(12, u * 6.5),
          [a, b] = g.temoins;
        if (vue('pouls')) coeur(a, t);
        if (vue('potassium')) sang(a, t * 1.45);
        if (vue('peau')) paume(b, t * 1.1);
        if (vue('os')) osseux(b, t);
      }
    }

    return {
      poser(nouveau) {
        if (nouveau?.panne?.hypo !== panne.hypo) doux.tumeur = 0;
        // Un autre cas : ce qui flottait encore du précédent disparaît.
        if (cas?.nom !== nouveau?.nom) grains = [];
        cas = nouveau;
        panne = cas?.panne ?? {};
        if (tube) mesurer();
      },
      placer(t, n) {
        tube = t;
        noeuds = n;
        grains = [];
        mesurer();
      },
      avancer(dt, e) {
        figee = e.figee;
        temps += dt;
        if (!tube || !g) return;
        semer(dt);
        const pas = dt * g.u * 26;
        for (const p of grains) p.d += pas;
        grains = grains.filter((p) => p.d < p.fin);
      },
      dessiner,
    };
  }

  lancerCours({
    cle: 'hormones',
    cours,
    questions: questionsDuCours,
    gestes,
    creerScene,
  });
}
