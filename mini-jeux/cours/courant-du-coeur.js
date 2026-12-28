'use strict';

// Scène du cours « Le courant du cœur » : le cœur s’allume là où passe le courant, et le tracé
// s’écrit dessous, de la même couleur. Oreillettes en bleu, nœud en violet, ventricules en orange.
// Le cœur et ses ondes viennent de ../ecg/traces.js ; le déroulé du cours est dans moteur.js.
{
  const gestes = [
    {
      nom: 'Un seul battement',
      coup: 'Le courant naît en haut, attend au nœud, puis descend.',
      consigne: 'Pousse le courant jusqu’en bas.',
      curseur: 'Avancée du courant',
      bouts: ['Haut', 'Bas'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const p = x / 100;
        poser({ panne: { types: ['sinusal'], pas: p } });
        for (const [k, seuil] of [
          ['p', 0.22],
          ['pr', 0.42],
          ['qrs', 0.6],
        ])
          if (p > seuil) regler(k, 0);
          else eteindre(k);
        for (const k of ['frequence', 'rr', 'frein']) eteindre(k);
      },
      retenir:
        'Oreillettes : onde P. Attente au nœud : PR. Descente par les branches, les deux ventricules ensemble : QRS fin.',
    },
    {
      nom: 'Et s’il partait d’ailleurs ?',
      coup: 'Le courant peut naître plus bas.',
      consigne: 'Fais-le partir d’un ventricule.',
      curseur: 'Endroit où naît le courant',
      bouts: ['Oreillette', 'Ventricule'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const lieu = x < 33 ? 0 : x < 67 ? 1 : 2,
          foyer = { fc: 75, origine: lieu === 1 ? 'noeud' : 'gauche' };
        poser({
          panne: lieu
            ? { types: ['sinusal'], reglages: { oreillettes: 'muettes', foyer } }
            : { types: ['sinusal'] },
        });
        regler('p', lieu ? -1 : 0);
        regler('qrs', lieu === 2 ? 1 : 0);
        regler('frequence', 0);
        regler('rr', 0);
        if (lieu) eteindre('pr');
        else regler('pr', 0);
        eteindre('frein');
      },
      retenir:
        'Parti du nœud ou d’au-dessus, il prend les branches : QRS fin. Parti d’un ventricule, il avance de cellule en cellule : QRS large.',
    },
    {
      nom: 'Le frein du nœud',
      coup: 'Ici, le courant tourne en rond dans l’oreillette.',
      consigne: 'Freine le nœud : manœuvre vagale ou adénosine.',
      curseur: 'Frein sur le nœud',
      bouts: ['Libre', 'Freiné'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const cran = Math.min(3, Math.floor(x / 25)),
          rapport = [2, 3, 4, 6][cran];
        poser({ panne: { types: ['flutter'], reglages: { rapport }, freine: cran > 0 } });
        regler('p', 1);
        regler('frequence', [1, 0, 0, -1][cran]);
        regler('rr', 0);
        regler('qrs', 0);
        eteindre('pr');
        if (cran) regler('frein', -1);
        else eteindre('frein');
      },
      retenir:
        'Une boucle qui passe par le nœud s’arrête net. Une boucle qui n’y passe pas continue : les ventricules ralentissent, c’est tout.',
    },
  ];

  // Le temps passe à peu près deux fois moins vite que dans un vrai cœur : on suit le courant à l’œil.
  const allure = 0.55,
    cadence = 200, // points de tracé par seconde de cœur
    bleu = '#8fd0ff',
    violet = '#cfa6ff',
    orange = '#ffb45c',
    pale = '#dfe6f5';

  // Le cœur, dans une boîte de 1 sur 1. L’oreillette droite est à gauche du dessin, comme en face
  // d’un patient.
  const sinus = [0.25, 0.13],
    noeud = [0.47, 0.41],
    fourche = [0.505, 0.57],
    oreilleDroite = [0.29, 0.26, 0.2, 0.19],
    oreilleGauche = [0.7, 0.25, 0.2, 0.17],
    routes = {
      droite: [fourche, [0.47, 0.8], [0.3, 0.75], [0.17, 0.58]],
      gauche: [fourche, [0.64, 0.86], [0.82, 0.76], [0.87, 0.57]],
    },
    kent = [
      [0.885, 0.35],
      [0.9, 0.53],
    ],
    foyers = { droit: [0.24, 0.62], gauche: [0.8, 0.68] };

  function creerScene({ c, etat, cles, teinte, accent, calme, stopper }) {
    let zone = null, // place du cœur
      papier = null, // place du tracé
      coeur = null,
      panne = null,
      cle = '',
      sousFrein = false, // le frein est serré en ce moment
      minuteur = 0,
      figee = false,
      temps = 0,
      points = [], // [valeur, couleur]
      duree = 5, // secondes visibles
      pas = null; // geste « un seul battement » : avancée du courant, de 0 à 1

    const contenu = (p) => JSON.stringify([p.types, p.reglages, p.pas !== undefined]);
    function charger(p, graine = 5) {
      coeur = ECG.creer(p.types, p.reglages, graine);
      temps = duree;
      remplir();
    }
    // Le tracé est déjà plein quand un cas arrive : rien à attendre pour le lire.
    function remplir() {
      if (!coeur) return;
      points = [];
      coeur.etendre(temps + 1);
      for (let i = Math.round((temps - duree) * cadence); i < temps * cadence; i++)
        points.push(lirePoint(i / cadence));
    }
    // La couleur dit où est le courant : l’onde en cours, ou l’attente au nœud.
    function lirePoint(t) {
      let couleur = pale;
      for (const o of coeur.ondes) {
        if (o.debut > t) break;
        if (o.fin < t) continue;
        if (o.genre === 'QRS') {
          couleur = orange;
          break;
        }
        if ('PFf'.includes(o.genre)) couleur = bleu;
      }
      if (couleur === pale && attente(t)) couleur = violet;
      return [coeur.valeur(panne?.derivation ?? 'D2', t), couleur];
    }
    const attente = (t) =>
      coeur.battements.findLast((b) => b.pr && b.visible && b.t > t && b.t - b.pr + 0.095 < t);

    // ---------- Le tracé ----------
    function ecrire() {
      const { x, y, l, h } = papier,
        carreau = l / (duree / 0.2), // un grand carreau : 200 ms
        ligne = y + h * 0.57,
        echelle = h * 0.27; // pixels par millivolt
      c.save();
      c.beginPath();
      c.roundRect(x, y, l, h, 10);
      c.fillStyle = '#070b16';
      c.fill();
      c.clip();
      c.strokeStyle = `hsl(${teinte} 45% 30% / .5)`;
      c.lineWidth = 1;
      c.beginPath();
      const glisse = pas === null && !figee ? (temps * (carreau / 0.2)) % carreau : 0;
      for (let i = x + carreau - glisse; i < x + l; i += carreau)
        (c.moveTo(i, y), c.lineTo(i, y + h));
      for (let i = ligne % carreau; i < y + h; i += carreau)
        if (i > y) (c.moveTo(x, i), c.lineTo(x + l, i));
      c.stroke();
      c.lineWidth = papier.h < 90 ? 2 : 2.6;
      c.lineJoin = 'round';
      if (figee || !points.length) {
        // La machine attend la réponse : la ligne reste vide, sinon elle la donnerait.
        c.strokeStyle = '#8292af88';
        c.setLineDash([6, 8]);
        c.beginPath();
        c.moveTo(x, ligne);
        c.lineTo(x + l, ligne);
        c.stroke();
      } else {
        const ici = (i) => x + (i / (duree * cadence)) * l,
          bout = pas === null ? points.length : Math.max(2, Math.round(points.length * pas));
        for (let i = 1; i < bout;) {
          const couleur = points[i][1];
          c.beginPath();
          c.moveTo(ici(i - 1), ligne - points[i - 1][0] * echelle);
          for (; i < bout && points[i][1] === couleur; i++)
            c.lineTo(ici(i), ligne - points[i][0] * echelle);
          c.strokeStyle = couleur;
          c.stroke();
        }
        const [v, couleur] = points[bout - 1];
        c.beginPath();
        c.arc(Math.min(ici(bout - 1), x + l - 5), ligne - v * echelle, 4.5, 0, 7);
        c.fillStyle = couleur;
        c.fill();
        if (pas !== null) nommer(ici, ligne, echelle, bout);
      }
      c.restore();
      if (!figee && pas === null && points.length) compteur();
    }
    // Dans le premier geste, chaque morceau reçoit son nom dès qu’il est écrit.
    function nommer(ici, ligne, echelle, bout) {
      const t0 = temps - duree;
      c.font = `700 ${papier.h < 90 ? 13 : 17}px system-ui`;
      c.textAlign = 'center';
      c.textBaseline = 'alphabetic';
      const [b] = coeur.battements.filter((b) => b.t > t0 && b.t < temps);
      if (!b) return;
      for (const [nom, de, a, haut, couleur] of [
        ['P', b.t - b.pr, b.t - b.pr + 0.1, 0.3, bleu],
        ['PR', b.t - b.pr + 0.1, b.t, -0.42, violet],
        ['QRS', b.t, b.t + b.qrs, 1.45, orange],
      ]) {
        if ((a - t0) * cadence > bout) continue;
        c.fillStyle = couleur;
        c.fillText(nom, ici(((de + a) / 2 - t0) * cadence), ligne - haut * echelle);
      }
    }
    // La dérivation à gauche, la fréquence à droite, comme sur un moniteur.
    function compteur() {
      const derniers = coeur.battements.filter((b) => b.t > temps - 6 && b.t <= temps);
      if (derniers.length < 3) return;
      const cycle = (derniers.at(-1).t - derniers[0].t) / (derniers.length - 1),
        petit = papier.h < 90,
        haut = papier.y + (petit ? 5 : 9);
      c.font = `700 ${petit ? 13 : 17}px system-ui`;
      c.textBaseline = 'top';
      c.lineWidth = 4;
      c.strokeStyle = '#070b16';
      for (const [texte, cote, x] of [
        [`${Math.round(60 / cycle)}/min`, 'right', papier.x + papier.l - 10],
        [panne?.derivation ?? 'D2', 'left', papier.x + 10],
      ]) {
        c.textAlign = cote;
        c.strokeText(texte, x, haut);
        c.fillStyle = cote === 'left' ? '#8f9cb6' : pale;
        c.fillText(texte, x, haut);
      }
    }

    // ---------- Le cœur ----------
    const ici = ([x, y]) => [zone.x + x * zone.l, zone.y + y * zone.h];
    function ventricules() {
      c.beginPath();
      c.moveTo(...ici([0.09, 0.45]));
      c.bezierCurveTo(...ici([0.04, 0.72]), ...ici([0.36, 0.96]), ...ici([0.6, 0.99]));
      c.bezierCurveTo(...ici([0.86, 0.93]), ...ici([0.99, 0.68]), ...ici([0.92, 0.45]));
      c.closePath();
    }
    function oreille([x, y, rx, ry]) {
      const [a, b] = ici([x, y]);
      c.beginPath();
      c.ellipse(a, b, rx * zone.l, ry * zone.h, 0, 0, 7);
    }
    function rond(point, rayon, couleur, alpha = 1) {
      const [x, y] = ici(point);
      c.globalAlpha = alpha;
      c.beginPath();
      c.arc(x, y, rayon, 0, 7);
      c.fillStyle = couleur;
      c.fill();
      c.globalAlpha = 1;
    }
    function ligneDe(chemin) {
      c.beginPath();
      chemin.forEach((p, i) => (i ? c.lineTo(...ici(p)) : c.moveTo(...ici(p))));
    }
    const enPixels = (chemin) => chemin.map(ici),
      longueur = (chemin) =>
        chemin
          .slice(1)
          .reduce((n, [x, y], i) => n + Math.hypot(x - chemin[i][0], y - chemin[i][1]), 0);
    // Une étincelle à la fraction u d’un chemin, avec sa traînée.
    function etincelle(chemin, u, couleur) {
      const lignes = enPixels(chemin),
        long = longueur(lignes),
        r = Math.max(4, zone.l * 0.024);
      for (let i = 5; i >= 0; i--) {
        const p = surChemin(lignes, Math.max(0, Math.min(0.999, u) * long - i * r * 0.9));
        if (!p) continue;
        c.globalAlpha = i ? 0.35 - i * 0.05 : 1;
        c.beginPath();
        c.arc(...p, i ? r * (1 - i * 0.1) : r, 0, 7);
        c.fillStyle = i ? couleur : '#ffffff';
        c.shadowColor = couleur;
        c.shadowBlur = i ? 0 : 14;
        c.fill();
      }
      c.globalAlpha = 1;
      c.shadowBlur = 0;
    }
    // Ce qui est allumé : des disques qui grandissent depuis chaque point de départ.
    function allumer(forme, departs, couleur, alpha) {
      if (alpha <= 0) return;
      c.save();
      forme();
      c.clip();
      c.globalAlpha = alpha;
      c.fillStyle = couleur;
      for (const [point, rayon] of departs) {
        if (rayon <= 0) continue;
        c.beginPath();
        c.arc(...ici(point), rayon * zone.l, 0, 7);
        c.fill();
      }
      c.restore();
    }
    const formeOreilles = () => {
      const [a, b] = [oreilleDroite, oreilleGauche];
      c.beginPath();
      for (const [x, y, rx, ry] of [a, b]) {
        const [px, py] = ici([x, y]);
        c.moveTo(px + rx * zone.l, py);
        c.ellipse(px, py, rx * zone.l, ry * zone.h, 0, 0, 7);
      }
    };
    // D’où les ventricules s’allument, u allant de 0 à 1 pendant le QRS.
    function departsDe(b, r, u) {
      const bouts = (cote) => [
        [routes[cote][1], 0],
        [routes[cote][2], 0.02],
        [routes[cote][3], 0.05],
      ];
      const depuis = (liste, rayon, retard = 0) =>
        liste.map(([p, d]) => [p, Math.max(0, u - retard - d) * rayon]);
      if (b.origine in foyers) return [[foyers[b.origine], 0.08 + u * 0.95]];
      if (b.delta)
        return [
          [kent[1], u * 0.62],
          ...depuis([...bouts('droite'), ...bouts('gauche')], 0.5, 0.35),
        ];
      const coupee = b.branche;
      if (coupee) {
        const saine = coupee === 'gauche' ? 'droite' : 'gauche';
        // La branche coupée : son ventricule est pris de proche en proche, à partir de l’autre.
        return [
          ...depuis(bouts(saine), 0.7),
          [coupee === 'gauche' ? [0.52, 0.72] : [0.58, 0.72], Math.max(0, u - 0.3) * 0.75],
        ];
      }
      return depuis([...bouts('droite'), ...bouts('gauche')], r.qrs >= 0.12 ? 0.42 : 0.5);
    }

    function battant() {
      const petit = zone.l < 200,
        r = coeur?.reglages() ?? ECG.repos,
        t = pas === null ? temps : temps - duree + pas * duree,
        eteint = figee || !coeur;
      const trait = Math.max(1.5, zone.l * 0.009);
      // Les murs.
      ventricules();
      c.fillStyle = `hsl(${teinte} 42% 15%)`;
      c.fill();
      for (const o of [oreilleDroite, oreilleGauche]) {
        oreille(o);
        c.fillStyle = `hsl(${teinte} 36% 18%)`;
        c.fill();
      }
      if (!eteint) lumieres(t, r);
      c.lineWidth = trait;
      c.strokeStyle = accent;
      ventricules();
      c.stroke();
      for (const o of [oreilleDroite, oreilleGauche]) (oreille(o), c.stroke());
      // La cloison.
      c.strokeStyle = `hsl(${teinte} 40% 45% / .8)`;
      ligneDe([
        [0.5, 0.45],
        [0.53, 0.7],
        [0.59, 0.95],
      ]);
      c.stroke();
      // Le câblage : nœud sinusal, nœud, tronc, deux branches.
      c.strokeStyle = '#c6d3ed';
      c.lineWidth = trait * 1.1;
      c.lineJoin = 'round';
      c.setLineDash([2, trait * 3.4]);
      ligneDe([sinus, noeud]);
      c.stroke();
      c.setLineDash([]);
      ligneDe([noeud, fourche]);
      c.stroke();
      const coupee = eteint ? '' : branche(t, r);
      for (const cote of ['droite', 'gauche']) {
        c.globalAlpha = cote === coupee ? 0.35 : 1;
        ligneDe(routes[cote]);
        c.stroke();
      }
      c.globalAlpha = 1;
      // Le faisceau accessoire : une seconde route entre oreillette et ventricule.
      if (panne?.types && /White|ortho/.test(panne.types.join())) {
        c.lineWidth = trait * 3;
        c.strokeStyle = orange;
        ligneDe(kent);
        c.stroke();
      }
      rond(sinus, zone.l * 0.026, '#c6d3ed');
      rond(noeud, zone.l * 0.034, violet);
      if (!eteint) courants(t, r);

      // Où la route est coupée.
      const sceau = petit ? 9 : 14;
      if (!eteint) {
        const haut = [noeud[0] + 0.012, noeud[1] + 0.065],
          bas = [fourche[0], fourche[1] - 0.01];
        if (r.noeud === 'coupe') stopper(...ici(r.foyer?.origine === 'noeud' ? noeud : bas), sceau);
        else if (perdue(t)) stopper(...ici(r.noeud === 'wenckebach' ? haut : bas), sceau);
        if (coupee) stopper(...ici(routes[coupee][1]), sceau * 0.85);
      }
      const freine = sousFrein && !eteint;
      if (freine) {
        c.beginPath();
        c.arc(...ici(noeud), zone.l * 0.06, 0, 7);
        c.lineWidth = trait * 1.8;
        c.strokeStyle = violet;
        c.stroke();
      }
      c.font = `700 ${petit ? 13 : 14}px system-ui`;
      c.textAlign = 'right';
      c.textBaseline = 'middle';
      c.lineWidth = 4;
      c.strokeStyle = '#0b1020';
      for (const [nom, y, couleur] of petit
        ? freine
          ? [['Frein', 0.41, violet]]
          : []
        : [
            ['Oreillettes', 0.1, bleu],
            [freine ? 'Nœud freiné' : 'Nœud', 0.41, violet],
            ['Ventricules', 0.74, orange],
          ]) {
        const [px, py] = ici([petit ? -0.02 : 0.02, y]);
        c.strokeText(nom, px, py);
        c.fillStyle = couleur;
        c.fillText(nom, px, py);
      }
    }
    // Quand les deux branches lâchent tour à tour, celle du battement en cours.
    const branche = (t, r) =>
      r.branche === 'alternante'
        ? coeur.battements.findLast((b) => b.t - 0.3 <= t)?.branche
        : r.branche;
    // Une onde P que rien ne suit : le courant s’arrête en route.
    function perdue(t) {
      if (!coeur || !coeur.ondes.length) return false;
      const p = coeur.ondes.findLast(
        (o) => o.genre === 'P' && o.origine === 'sinus' && o.fin <= t && o.fin > t - 0.4,
      );
      return (
        p &&
        coeur.reglages().noeud !== 'passe' &&
        !coeur.battements.some((b) => b.pr && Math.abs(b.t - b.pr - p.debut) < 0.004)
      );
    }

    // Les parois qui s’allument, puis s’éteignent.
    function lumieres(t, r) {
      const fondu = (fin, long) => (t < fin ? 1 : Math.max(0, 1 - (t - fin) / long));
      if (r.oreillettes === 'fibrillation') {
        // Des foyers partout, jamais ensemble.
        c.save();
        formeOreilles();
        c.clip();
        for (let i = 0; i < 9; i++) {
          const vie = (t * (calme ? 1.2 : 3.4) + i * 0.37) % 1,
            tour = Math.floor(t * (calme ? 1.2 : 3.4) + i * 0.37) * 13 + i * 7,
            [x, y, rx, ry] = tour % 2 ? oreilleDroite : oreilleGauche,
            a = tour * 2.4,
            loin = 0.25 + 0.6 * ((tour * 0.618) % 1);
          rond(
            [x + rx * loin * Math.cos(a), y + ry * loin * Math.sin(a)],
            zone.l * (0.02 + 0.06 * vie),
            bleu,
            0.75 * (1 - vie),
          );
        }
        c.restore();
      } else if (r.oreillettes === 'flutter') {
        allumer(formeOreilles, [[[0.3, 0.26], 0.9]], bleu, 0.22);
      }
      for (const o of coeur.ondes) {
        if (o.debut > t) break;
        if (o.genre !== 'P' || o.fin < t - 0.25) continue;
        const u = Math.min(1, (t - o.debut) / (o.fin - o.debut)),
          retro = o.origine === 'retrograde';
        allumer(
          formeOreilles,
          [[retro ? noeud : sinus, 0.08 + u * 0.68]],
          bleu,
          0.62 * fondu(o.fin, 0.22),
        );
      }
      for (const b of coeur.battements) {
        if (b.t > t || b.t + b.qrs < t - 0.4) continue;
        allumer(
          ventricules,
          departsDe(
            { ...b, delta: r.kent && b.origine === 'sinus' },
            r,
            Math.min(1.15, (t - b.t) / b.qrs),
          ),
          orange,
          0.62 * fondu(b.t + b.qrs, 0.28),
        );
      }
    }

    // Les étincelles : où est le courant, en ce moment.
    function courants(t, r) {
      const boucle = (centre, rx, ry, u, couleur) => {
        const tour = [];
        for (let i = 0; i <= 24; i++) {
          const a = (i / 24) * 2 * Math.PI - Math.PI / 2;
          tour.push([centre[0] + rx * Math.cos(a), centre[1] + ry * Math.sin(a)]);
        }
        c.strokeStyle = couleur;
        c.globalAlpha = 0.5;
        c.lineWidth = Math.max(1.5, zone.l * 0.008);
        ligneDe(tour);
        c.stroke();
        c.globalAlpha = 1;
        etincelle(tour, u, couleur);
      };
      if (r.oreillettes === 'flutter') {
        const f = coeur.ondes.findLast((o) => o.genre === 'F' && o.debut <= t);
        if (f) boucle([0.29, 0.26], 0.13, 0.12, (t - f.debut) / (f.fin - f.debut), bleu);
      }
      const reentre = r.foyer?.retro && r.foyer.origine === 'noeud',
        dernier = coeur.battements.findLast((b) => b.t <= t),
        prochain = coeur.battements.find((b) => b.t > t);
      if (reentre && dernier && prochain) {
        const u = (t - dernier.t) / (prochain.t - dernier.t);
        if (r.foyer.retro > 0.08) {
          // La grande boucle : descend par le nœud, remonte par le faisceau.
          const tour = [noeud, ...routes.gauche, ...[...kent].reverse(), [0.7, 0.25], noeud];
          etincelle(tour, u, u < 0.5 ? orange : bleu);
        } else boucle(noeud, 0.07, 0.055, u, violet);
      }
      // Descente d’un battement commandé d’en haut.
      for (const b of coeur.battements) {
        const p = b.pr && b.visible ? b.t - b.pr : null;
        if (p !== null && t >= p && t < b.t) {
          const arrive = p + 0.1,
            part = b.t - 0.045;
          if (r.kent && t > arrive - 0.03) {
            etincelle([[0.62, 0.3], ...kent], (t - arrive + 0.03) / 0.04, orange);
            etincelle([sinus, noeud], 1, violet);
          } else if (t < arrive) etincelle([sinus, noeud], (t - p) / 0.1, bleu);
          else if (t < part) {
            etincelle([sinus, noeud], 1, violet);
            if (!calme)
              rond(noeud, zone.l * (0.04 + 0.022 * Math.abs(Math.sin(t * 20))), violet, 0.35);
          } else etincelle([noeud, fourche], (t - part) / 0.045, violet);
        }
        const duNoeud = b.origine === 'sinus' || b.origine === 'noeud';
        if (duNoeud && t >= b.t && t < b.t + b.qrs * 0.75 && !(reentre && r.foyer.retro > 0.08)) {
          const u = (t - b.t) / (b.qrs * 0.6),
            coupee = b.branche;
          for (const cote of ['droite', 'gauche'])
            if (cote !== coupee && u < 1) etincelle(routes[cote], u, orange);
        }
        if (b.origine in foyers && t >= b.t - 0.05 && t < b.t + 0.09)
          etincelle([foyers[b.origine], foyers[b.origine].map((n) => n + 0.001)], 1, orange);
      }
      if (perdue(t)) etincelle([sinus, noeud], 1, violet);
    }

    // Un cas dont le frein est connu : quelques secondes sans, puis quelques secondes avec.
    function freiner(dt) {
      const { frein } = panne ?? {};
      if (!frein || !etat.frein.connu) return;
      minuteur += dt;
      if (minuteur < (sousFrein ? 4 : 2.6)) return;
      minuteur = 0;
      sousFrein = !sousFrein;
      const autre = sousFrein ? frein : panne;
      coeur.changer(autre.types, autre.reglages);
    }

    return {
      placer({ x, y, l, h }) {
        // Côte à côte sur un écran couché, l’un sous l’autre sinon.
        if (l / h > 1.9) {
          const large = Math.min(l * 0.4, h * 1.12);
          zone = { x, y: y + 2, l: large, h: h - 4 };
          papier = { x: x + large + 14, y: y + h * 0.08, l: l - large - 14, h: h * 0.84 };
        } else {
          const bas = Math.min(180, h * 0.37),
            haut = h - bas - 12,
            large = Math.min(l * 0.62, haut * 1.12);
          zone = { x: x + (l - large) / 2, y, l: large, h: haut };
          papier = { x, y: y + h - bas, l, h: bas };
        }
        const avant = duree;
        if (pas === null) duree = Math.max(2.6, Math.min(5.2, papier.l / 118));
        if (duree !== avant && coeur && pas === null) charger(panne);
      },
      poser(cas) {
        const nouvelle = cas?.panne ?? { types: ['sinusal'] },
          signature = contenu(nouvelle);
        sousFrein = !!nouvelle.freine;
        pas = nouvelle.pas ?? null;
        if (signature === cle && !cas?.id) {
          panne = nouvelle;
          return;
        }
        cle = signature;
        minuteur = 0;
        panne = nouvelle;
        if (pas !== null) {
          // Un battement et un seul, de l’onde P à la fin de T.
          coeur = ECG.creer('sinusal', { fc: 60, respiration: 0 }, 5).etendre(4);
          const b = coeur.battements.find((b) => b.t > 1);
          duree = 0.72;
          temps = b.t - b.pr - 0.06 + duree;
          remplir();
          return;
        }
        duree = papier ? Math.max(2.6, Math.min(5.2, papier.l / 118)) : 5;
        charger(nouvelle);
      },
      avancer(dt, options) {
        const degele = figee && !options.figee;
        figee = options.figee;
        if (degele && panne) charger(panne);
        const colle = 1 - Math.exp(-dt * 5);
        for (const k of cles) etat[k].v += (etat[k].but - etat[k].v) * colle;
        if (figee || !coeur || pas !== null) return;
        freiner(dt);
        const debut = temps;
        temps += dt * allure;
        coeur.etendre(temps + 0.6);
        for (let i = Math.ceil(debut * cadence); i < temps * cadence; i++)
          points.push(lirePoint(i / cadence));
        const trop = points.length - Math.round(duree * cadence);
        if (trop > 0) points.splice(0, trop);
        coeur.oublier(temps - 1.5);
      },
      dessiner() {
        if (!zone) return;
        battant();
        ecrire();
      },
    };
  }

  lancerCours({ cle: 'courant', cours, questions: questionsDuCours, gestes, creerScene });
}
