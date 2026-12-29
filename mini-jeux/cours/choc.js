'use strict';

// Scène du cours « Le choc » : le circuit du sang. Les veines (bleu) ramènent le sang au cœur droit, il
// traverse les poumons, et le cœur gauche le pousse dans les artères (rouge). Les petites artères, à
// droite, serrent ou s’ouvrent ; la main, en bas, dit ce que reçoit la peau. La panne se voit tout de
// suite ; ce qu’elle entraîne, seulement une fois trouvé. Le déroulé du cours est dans moteur.js.
{
  const gestes = [
    {
      nom: 'Le volume',
      coup: 'Le cœur ne pompe que ce qui lui revient.',
      consigne: 'Vide le circuit.',
      curseur: 'Sang perdu',
      bouts: ['Plein', 'Vide'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        poser({ panne: x > 8 ? { fuite: 'sang' } : {} });
        regler('jugulaires', x > 30 ? -1 : 0);
        regler('debit', x > 55 ? -1 : 0);
        regler('tension', x > 80 ? -1 : 0);
        for (const k of ['resistances', 'poumons', 'peau', 'pouls']) eteindre(k);
      },
      retenir: 'Circuit vide : jugulaires plates, donc débit bas, donc tension basse.',
    },
    {
      nom: 'La pompe',
      coup: 'Le circuit est plein, mais rien ne le pousse.',
      consigne: 'Affaiblis le cœur gauche.',
      curseur: 'Force du cœur',
      bouts: ['Fort', 'Épuisé'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        poser({ panne: x > 25 ? { coeur: 'gauche' } : {} });
        regler('debit', x > 25 ? -1 : 0);
        regler('poumons', x > 50 ? 1 : 0);
        regler('jugulaires', x > 75 ? 1 : 0);
        regler('tension', x > 75 ? -1 : 0);
        for (const k of ['resistances', 'peau', 'pouls']) eteindre(k);
      },
      retenir: 'Le sang s’accumule derrière la pompe : dans les poumons, puis dans les jugulaires.',
    },
    {
      nom: 'L’obstacle',
      coup: 'Un caillot part d’une jambe et remonte.',
      consigne: 'Pousse le caillot dans l’artère des poumons.',
      curseur: 'Caillot',
      bouts: ['Petit', 'Bouche tout'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        poser({ panne: x > 8 ? { obstacle: 'caillot', taille: x / 100 } : {} });
        const bouche = x > 60;
        regler('jugulaires', bouche ? 1 : 0);
        regler('poumons', 0);
        regler('debit', bouche ? -1 : 0);
        regler('tension', bouche ? -1 : 0);
        for (const k of ['resistances', 'peau', 'pouls']) eteindre(k);
      },
      retenir: 'Tout s’accumule devant le bouchon : jugulaires pleines, mais poumons clairs.',
    },
    {
      nom: 'Les tuyaux',
      coup: 'Les petites artères règlent la résistance au passage.',
      consigne: 'Ouvre les petites artères en grand.',
      curseur: 'Calibre des petites artères',
      bouts: ['Normal', 'Ouvert'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const ouvert = x > 45;
        poser({ panne: {} });
        regler('resistances', ouvert ? -1 : 0);
        regler('tension', ouvert ? -1 : 0);
        regler('peau', ouvert ? 1 : 0);
        regler('debit', x > 75 ? 1 : 0);
        for (const k of ['jugulaires', 'poumons', 'pouls']) eteindre(k);
      },
      retenir: 'Tuyaux ouverts : tension basse et peau chaude, alors que le cœur pompe plus.',
    },
    {
      nom: 'Le corps se défend',
      coup: 'Hémorragie : le débit est bas. L’adrénaline arrive.',
      consigne: 'Envoie l’adrénaline du corps.',
      curseur: 'Adrénaline du corps',
      bouts: ['Aucune', 'Beaucoup'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        poser({ panne: { fuite: 'sang' } });
        regler('debit', -1);
        regler('jugulaires', -1);
        regler('pouls', x > 25 ? 1 : 0);
        regler('resistances', x > 50 ? 1 : 0);
        regler('peau', x > 50 ? -1 : 0);
        regler('tension', x > 75 ? 0 : -1);
        eteindre('poumons');
      },
      retenir: 'Tension sauvée, peau sacrifiée. Froide, elle annonce le choc avant la tension.',
    },
  ];

  const rouge = '#ff6f6f',
    bleu = '#6f9bff',
    or = '#ffd166',
    orange = '#ffb27a',
    vert = '#9fe870',
    plasma = '#f3d9a4',
    eau = '#8fd8ff',
    gris = '#5b6480',
    grisClair = '#9aa5c3',
    nuit = '#0b1020';

  function creerScene({ c, etat, calme, fleche, stopper }) {
    let tube = null,
      cas = null,
      panne = {},
      figee = false,
      temps = 0,
      battement = 0,
      avance = 0,
      gouttes = [],
      du = 0,
      g = null;
    const doux = {}; // ce qui change en douceur : calibres, niveau d’eau, aiguille
    const vue = (k) => !figee && etat[k].connu,
      valeur = (k) => etat[k].but;
    // Une grandeur pas encore trouvée reste à sa place moyenne, en gris.
    const glisser = (cle, but, vite = 0.12) =>
      (doux[cle] = (doux[cle] ?? but) + (but - (doux[cle] ?? but)) * vite);

    // ---------- Géométrie ----------
    // Une courbe qui passe par tous les points.
    function lisser(points, pas = 10) {
      const p = (i) => points[Math.max(0, Math.min(points.length - 1, i))],
        sortie = [];
      for (let i = 0; i < points.length - 1; i++)
        for (let j = 0; j < pas; j++) {
          const t = j / pas,
            [a, b, d, e] = [p(i - 1), p(i), p(i + 1), p(i + 2)];
          sortie.push(
            [0, 1].map(
              (k) =>
                0.5 *
                (2 * b[k] +
                  (d[k] - a[k]) * t +
                  (2 * a[k] - 5 * b[k] + 4 * d[k] - e[k]) * t * t +
                  (3 * b[k] - a[k] - 3 * d[k] + e[k]) * t ** 3),
            ),
          );
        }
      sortie.push(points.at(-1));
      return sortie;
    }
    function mesurer() {
      const { x, y, l, h } = tube,
        couche = l > h * 1.75,
        u = couche ? Math.min(h / 62, l / 170) : Math.min(l / 100, h / 92),
        P = (a, b) => [x + (a / 100) * l, y + (b / 100) * h],
        // Le thorax : le cœur entre les deux poumons.
        T = couche ? P(38, 44) : P(48, 34),
        D = (a, b) => [T[0] + a * u, T[1] + b * u],
        coeur = D(0, 5),
        t = 14.5 * u;
      const droit = [coeur[0] - t * 0.42, coeur[1] + t * 0.05],
        gauche = [coeur[0] + t * 0.42, coeur[1] + t * 0.05],
        lobes = [D(-19, 0), D(19, 0)];
      const main = couche ? P(91, 50) : P(42, 87);
      // Le circuit, dans le sens du sang.
      const veine = couche
          ? [
              [main[0] - u * 3, main[1] + u * 11],
              P(80, 95),
              P(60, 96),
              P(41, 95),
              [droit[0], coeur[1] + t * 1.2],
              droit,
            ]
          : [
              [main[0] - u * 10, main[1] + u * 3],
              P(24, 89),
              P(9, 80),
              P(8, 66),
              [x + 0.2 * l, T[1] + 27 * u],
              [droit[0] - t * 0.5, coeur[1] + t * 0.75],
              droit,
            ],
        aller = [
          droit,
          [coeur[0] - t * 0.1, coeur[1] - t * 0.8],
          [coeur[0] - t * 0.6, T[1] - 11 * u],
          [lobes[0][0], T[1] - 6 * u],
          [lobes[0][0] - 3 * u, T[1] + 4 * u],
        ],
        retour = [
          [lobes[1][0] + 3 * u, T[1] + 4 * u],
          [lobes[1][0], T[1] - 5 * u],
          [coeur[0] + t * 0.75, T[1] - 8 * u],
          gauche,
        ],
        aorte = couche
          ? [
              gauche,
              [coeur[0] + t * 0.15, coeur[1] - t * 0.95],
              [coeur[0] + t * 0.6, y + 5 * u],
              P(56, 9),
              P(66, 12),
            ]
          : [
              gauche,
              [coeur[0] + t * 0.12, coeur[1] - t * 0.95],
              [coeur[0] + t * 0.55, y + 5 * u],
              P(76, 5),
              P(91, 16),
              P(92, 42),
            ],
        petites = couche ? [P(66, 12), P(74, 13), P(83, 16)] : [P(92, 42), P(92, 55), P(92, 68)],
        fin = couche
          ? [P(83, 16), P(89, 22), [main[0], main[1] - u * 8]]
          : [P(92, 68), P(88, 80), [main[0] + u * 10, main[1] + u * 3]],
        cou = couche
          ? [P(6, 4), P(6, 50), P(9, 86), P(20, 95), P(32, 95), [droit[0], coeur[1] + t * 1.4]]
          : [P(8, 5), P(7, 30), P(7, 50), P(8, 66)];
      const morceaux = {
        veine: lisser(veine),
        aller: lisser(aller),
        retour: lisser(retour),
        aorte: lisser(aorte),
        petites: lisser(petites),
        fin: lisser(fin),
        cou: lisser(cou),
      };
      // Le trajet des grains, et la distance où chacun change de couleur.
      const trajet = [],
        bornes = {};
      let long = 0;
      for (const nom of ['veine', 'aller', 'retour', 'aorte', 'petites', 'fin']) {
        bornes[nom] = long;
        for (const p of morceaux[nom]) {
          const avant = trajet.at(-1);
          if (avant && nom !== 'retour') long += Math.hypot(p[0] - avant[0], p[1] - avant[1]);
          // D’un poumon à l’autre, le sang ne traverse pas la scène.
          else if (avant && p !== morceaux.retour[0])
            long += Math.hypot(p[0] - avant[0], p[1] - avant[1]);
          trajet.push([...p, long]);
        }
      }
      g = {
        x,
        y,
        l,
        h,
        u,
        couche,
        P,
        T,
        coeur,
        t,
        droit,
        gauche,
        lobes,
        main,
        ...morceaux,
        trajet,
        bornes,
        long,
        // Debout, il est vissé sur l’aorte ; couché, au bout d’une tige.
        cadran: couche ? P(74, 54) : P(90, 17),
        demiL: 14 * u,
        demiH: (couche ? 24 : 21) * u,
      };
    }
    function surTrajet(d) {
      const { trajet, long } = g;
      d = ((d % long) + long) % long;
      let i = 1;
      while (i < trajet.length - 1 && trajet[i][2] < d) i++;
      const a = trajet[i - 1],
        b = trajet[i],
        t = b[2] > a[2] ? (d - a[2]) / (b[2] - a[2]) : 1;
      return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, d];
    }

    // ---------- Pinceaux ----------
    function rond(x, y, r, plein, bord, large = 1.5) {
      c.beginPath();
      c.arc(x, y, Math.max(0, r), 0, 7);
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
    function tuyau(points, plein, bord, large) {
      ligne(points, bord, large + 3);
      ligne(points, plein, large);
    }
    function mots(texte, x, y, couleur, taille, cote = 'center') {
      c.font = `700 ${taille}px system-ui`;
      c.textAlign = cote;
      c.textBaseline = 'middle';
      c.lineWidth = 4;
      c.lineJoin = 'round';
      c.strokeStyle = nuit;
      // Un nom ne sort jamais du cadre.
      const large = c.measureText(texte).width,
        [avant, apres] = { center: [large / 2, large / 2], left: [0, large], right: [large, 0] }[
          cote
        ];
      x = Math.min(Math.max(x, tube.x + avant + 2), tube.x + tube.l - apres - 2);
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
    const palpite = (v = 3) => (calme ? 0.5 : 0.5 + 0.5 * Math.sin(temps * v));

    // ---------- Les poumons ----------
    function lobe([x, y], sens, l, h) {
      const a = (p, q) => [x + sens * p * l, y + q * h];
      c.beginPath();
      c.moveTo(...a(-0.3, -1));
      c.bezierCurveTo(...a(0.55, -1.08), ...a(0.95, -0.6), ...a(1, -0.05));
      c.bezierCurveTo(...a(1.06, 0.4), ...a(1.02, 0.85), ...a(0.88, 1));
      c.bezierCurveTo(...a(0.3, 1.05), ...a(-0.3, 0.9), ...a(-0.72, 0.62));
      c.bezierCurveTo(...a(-0.55, 0.2), ...a(-0.62, -0.7), ...a(-0.3, -1));
      c.closePath();
    }
    function dessinerPoumons() {
      const { lobes, demiL, demiH, u, T } = g,
        sait = vue('poumons'),
        noye = sait && valeur('poumons') > 0,
        niveau = glisser('eau', noye ? 0.62 : 0, 0.06),
        ecrase = panne.obstacle === 'air';
      lobes.forEach((lieu, i) => {
        const sens = i ? 1 : -1;
        let l = demiL,
          h = demiH,
          ou = lieu;
        // L’air sous pression : le poumon se ratatine contre le cœur.
        if (ecrase && i) {
          lobe(lieu, sens, l * 1.12, h * 1.05);
          c.fillStyle = '#05070f';
          c.fill();
          c.strokeStyle = '#d7f8ff';
          c.lineWidth = 2;
          c.stroke();
          const pousse = calme ? 0 : 1.6 * u * palpite(4);
          for (const q of [-0.45, 0.05, 0.55])
            fleche(
              [
                [lieu[0] + l * 0.86, lieu[1] + h * q],
                [lieu[0] + l * 0.3 - pousse, lieu[1] + h * q],
              ],
              '#d7f8ff',
              Math.max(2, u * 0.7),
            );
          l *= 0.4;
          h *= 0.5;
          ou = [T[0] + 11 * u, lieu[1]];
        }
        lobe(ou, sens, l, h);
        c.fillStyle = sait ? '#8a5a78' : '#4a4a66';
        c.fill();
        c.save();
        c.clip();
        if (niveau > 0.02) {
          const haut = ou[1] + h - 2 * h * niveau,
            vague = calme ? 0 : Math.sin(temps * 2 + i) * u * 0.6;
          c.fillStyle = '#4f9fe0';
          c.fillRect(ou[0] - l * 1.2, haut + vague, l * 2.4, h * 2.2);
          // Les crépitants : des bulles qui éclatent.
          for (let n = 0; n < 7; n++) {
            const q = calme ? (n * 0.37) % 1 : (temps * 0.55 + n * 0.37) % 1,
              bx = ou[0] + l * (((n * 0.61) % 1) * 1.6 - 0.75),
              by = ou[1] + h - 2 * h * niveau * q;
            c.globalAlpha = 1 - q * 0.6;
            rond(bx, by, u * (0.8 + q * 1.4), null, '#e6f7ff', 1.5);
          }
          c.globalAlpha = 1;
        }
        // Clairs : l’air entre partout.
        if (sait && !noye && !(ecrase && i))
          for (let n = 0; n < 9; n++) {
            c.globalAlpha = calme ? 0.7 : 0.35 + 0.5 * Math.abs(Math.sin(temps * 1.1 + n));
            rond(
              ou[0] + l * (((n * 0.47) % 1) * 1.4 - 0.6),
              ou[1] + h * (((n * 0.31) % 1) * 1.7 - 0.85),
              u * 0.9,
              '#e6f7ff',
            );
          }
        c.globalAlpha = 1;
        c.restore();
        lobe(ou, sens, l, h);
        c.strokeStyle = sait ? '#e7b9cf' : grisClair;
        c.lineWidth = 2;
        c.stroke();
      });
    }

    // ---------- Le cœur ----------
    function contour(t) {
      c.beginPath();
      c.moveTo(0, t * 1.02);
      c.bezierCurveTo(-t * 1.45, t * 0.1, -t * 0.95, -t * 1.05, 0, -t * 0.5);
      c.bezierCurveTo(t * 0.95, -t * 1.05, t * 1.45, t * 0.1, 0, t * 1.02);
      c.closePath();
    }
    const faible = () =>
      ['gauche', 'poison', 'valve'].includes(panne.coeur) || panne.obstacle === 'poche';
    function dessinerCoeur() {
      const { coeur, t, u } = g,
        [x, y] = coeur,
        etatC = panne.coeur,
        bat = Math.max(0, Math.sin(battement * 9)) * Math.exp(-battement * 5),
        gros = 1 + (calme ? 0 : bat * (faible() ? 0.1 : 0.3)),
        tremble = etatC === 'fou' && !calme ? Math.sin(temps * 40) * u * 0.5 : 0;
      if (panne.obstacle === 'poche') {
        // Le liquide autour du cœur, qui serre.
        c.save();
        c.translate(x, y + t * 0.05);
        contour(t * 1.62);
        c.fillStyle = '#c9a24ccc';
        c.fill();
        c.strokeStyle = '#ffe3a2';
        c.lineWidth = 2.5;
        c.stroke();
        c.restore();
        const pousse = calme ? 0 : u * 1.5 * palpite(4);
        for (const a of [-0.35, Math.PI + 0.35, Math.PI / 2 + 0.55, Math.PI / 2 - 0.55]) {
          const [p, q] = [Math.cos(a), Math.sin(a)];
          fleche(
            [
              [x + p * t * 1.5, y + q * t * 1.4],
              [x + p * (t * 1.12 - pousse), y + q * (t * 1.1 - pousse)],
            ],
            '#fff3cf',
            Math.max(2, u * 0.6),
          );
        }
      }
      c.save();
      c.translate(x + tremble, y);
      const s = gros * (panne.obstacle === 'poche' ? 0.82 : 1);
      c.scale(s, s);
      contour(t);
      c.save();
      c.clip();
      const mort = '#5d5a6e';
      // À gauche du dessin, le cœur droit ; à droite, le cœur gauche, plus épais.
      c.fillStyle = etatC === 'poison' ? '#5f74a8' : '#5277cf';
      c.fillRect(-t * 1.5, -t * 1.5, t * 1.5, t * 3);
      c.fillStyle = etatC === 'poison' ? '#8d5a7c' : '#dc4a5c';
      c.fillRect(0, -t * 1.5, t * 1.5, t * 3);
      if (etatC === 'gauche' || etatC === 'droite') {
        const m = etatC === 'gauche' ? 1 : -1;
        c.fillStyle = mort;
        c.beginPath();
        c.ellipse(m * t * 0.6, t * 0.42, t * 0.62, t * 0.72, m * 0.5, 0, 7);
        c.fill();
        ligne(
          [
            [m * t * 0.35, -t * 0.12],
            [m * t * 0.62, t * 0.16],
            [m * t * 0.38, t * 0.36],
            [m * t * 0.55, t * 0.6],
          ],
          nuit,
          Math.max(2, t * 0.1),
        );
      }
      c.restore();
      ligne(
        [
          [0, -t * 0.45],
          [0, t * 0.95],
        ],
        '#ffd9de',
        Math.max(1.5, t * 0.07),
      );
      contour(t);
      c.strokeStyle = '#ffd9de';
      c.lineWidth = 2;
      c.stroke();
      if (etatC === 'valve') {
        // La valve arrachée, qui claque.
        const v = calme ? 0.3 : Math.sin(temps * 9) * 0.6;
        ligne(
          [
            [t * 0.12, -t * 0.05],
            [t * (0.4 + 0.12 * v), -t * (0.18 + 0.2 * v)],
          ],
          '#fff',
          Math.max(2, t * 0.12),
        );
      }
      c.restore();
      if (etatC === 'fou' || etatC === 'bloc') {
        const eclair = [
          [x + t * 0.42, y - t * 0.55],
          [x + t * 0.05, y + t * 0.12],
          [x + t * 0.38, y + t * 0.1],
          [x + t * 0.05, y + t * 0.75],
        ];
        if (etatC === 'fou')
          lueur(or, 10 + 10 * palpite(18), () => ligne(eclair, or, Math.max(2.5, t * 0.15)));
        else stopper(x, y - t * 0.1, Math.max(8, t * 0.42));
      }
      if (panne.obstacle === 'caillot') {
        const k = panne.taille ?? 1,
          [a, b] = g.aller[19];
        const boule = (p, q, r) =>
          rond(a + p * u, b + q * u, r * u * (0.45 + 0.55 * k), '#8c1f33', '#ff9b91', 2);
        lueur('#ff4d4d', 8, () => boule(0, 0, 4.4));
        boule(-3, 2.4, 2.8);
        boule(3, -2, 2.4);
      }
    }

    // ---------- Les vaisseaux ----------
    const teinteVeine = () => (vue('jugulaires') ? '#4b6fd1' : '#48557f');
    function dessinerVaisseaux() {
      const { u } = g,
        plein =
          glisser('veines', vue('jugulaires') ? [2, 5, 9][valeur('jugulaires') + 1] : 4.4) * u,
        calibre =
          glisser('calibre', vue('resistances') ? [9.5, 5, 1.7][valeur('resistances') + 1] : 5) * u,
        serre = vue('resistances');
      // Le petit circuit, vers les poumons et retour.
      ligne(g.aller, '#2c3a63', u * 4);
      ligne(g.aller, '#4b6fd1', u * 2.6);
      ligne(g.retour, '#5e2836', u * 4);
      ligne(g.retour, '#c8485c', u * 2.6);
      // Les bords d’abord : la jonction des deux veines reste nette.
      const large = plein * 0.55 + u * 2;
      ligne(g.veine, '#a9c0ff', large + 3);
      ligne(g.cou, '#a9c0ff', plein + 3);
      ligne(g.veine, teinteVeine(), large);
      ligne(g.cou, teinteVeine(), plein);
      tuyau(g.aorte, '#c23c50', '#ffb3bd', u * 5);
      tuyau(g.fin, '#c23c50', '#ffb3bd', u * 2.6);
      tuyau(g.petites, serre ? '#e0556a' : '#7b4a5c', serre ? '#ffb3bd' : '#b08a98', calibre);
      // Les anneaux de muscle : ils font le calibre.
      const n = 4,
        pts = g.petites;
      for (let i = 0; i < n; i++) {
        const k = Math.round(((i + 0.7) / (n + 0.4)) * (pts.length - 1)),
          [x, y] = pts[k],
          [a, b] = pts[Math.max(0, k - 1)],
          angle = Math.atan2(y - b, x - a);
        c.save();
        c.translate(x, y);
        c.rotate(angle);
        const demi = calibre / 2 + u * 1.7;
        c.fillStyle = !serre ? gris : valeur('resistances') > 0 ? orange : '#b98a72';
        for (const m of [-1, 1]) {
          c.beginPath();
          c.roundRect(-u * 1.3, m * demi - u * 1.4, u * 2.6, u * 2.8, u);
          c.fill();
        }
        c.restore();
      }
    }
    function dessinerGrains() {
      if (!vue('debit')) return;
      const { u, long, bornes } = g,
        v = valeur('debit'),
        ecart = u * [17, 10, 8][v + 1],
        n = Math.max(6, Math.round(long / ecart));
      for (let i = 0; i < n; i++) {
        const [x, y, d] = surTrajet(avance + (i / n) * long),
          retour = d < bornes.retour;
        rond(x, y, u * 1.35, retour ? '#b9ccff' : '#ffc2c2', nuit, 1);
      }
      // La valve lâche : une partie repart en arrière.
      if (panne.coeur === 'valve')
        for (let i = 0; i < 4; i++) {
          const q = calme ? i / 4 : (temps * 0.7 + i / 4) % 1,
            [x, y] = g.retour[Math.round((1 - q) * (g.retour.length - 1))];
          rond(x, y, u * 1.7, or, nuit, 1);
        }
    }

    // ---------- Le manomètre et la main ----------
    function dessinerCadran() {
      const { cadran, u, couche } = g,
        [x, y] = cadran,
        r = u * (couche ? 10 : 9.5),
        sait = vue('tension'),
        v = sait ? valeur('tension') : 0;
      if (couche) ligne([g.aorte.at(-1), [x, y - r]], '#8292af', u * 1.4);
      rond(x, y, r, '#101830', sait ? '#f2f5fb' : gris, 2);
      const arc = (a, b, couleur) => {
        c.beginPath();
        c.arc(x, y, r * 0.76, a, b);
        c.strokeStyle = couleur;
        c.lineWidth = r * 0.2;
        c.lineCap = 'butt';
        c.stroke();
      };
      arc(Math.PI * 0.85, Math.PI * 1.28, sait ? '#ff8d8d' : '#46506e');
      arc(Math.PI * 1.32, Math.PI * 1.68, sait ? vert : '#46506e');
      arc(Math.PI * 1.72, Math.PI * 2.15, sait ? orange : '#46506e');
      if (!sait) return mots('?', x, y + r * 0.1, grisClair, Math.max(12, r * 0.9));
      const angle =
        -Math.PI / 2 +
        glisser('aiguille', v * 1.35, 0.1) +
        (calme ? 0 : Math.sin(temps * 7) * 0.03);
      ligne(
        [
          [x, y],
          [x + Math.cos(angle) * r * 0.72, y + Math.sin(angle) * r * 0.72],
        ],
        '#fff',
        Math.max(2, r * 0.12),
      );
      rond(x, y, r * 0.14, '#fff');
    }
    function dessinerMain() {
      const [x, y] = g.main,
        t = g.u * (g.couche ? 12 : 11),
        sait = vue('peau'),
        v = sait ? valeur('peau') : 0,
        [plein, bord] = !sait
          ? ['#3a4260', grisClair]
          : [
              ['#b9c6e6', '#eaf1ff'],
              ['#d99a7c', '#ffd9c2'],
              ['#ef5f58', '#ffc7b0'],
            ][v + 1];
      const paume = () => {
        c.save();
        c.translate(x, y);
        c.fillStyle = plein;
        c.strokeStyle = bord;
        c.lineWidth = 2;
        c.lineJoin = 'round';
        c.beginPath();
        // Quatre doigts, un pouce, une paume.
        c.moveTo(-t * 0.42, t * 0.9);
        c.lineTo(-t * 0.5, t * 0.1);
        for (const [i, haut] of [-0.75, -0.98, -0.92, -0.62].entries()) {
          const a = -0.5 + i * 0.27;
          c.lineTo(t * a, -t * 0.05);
          c.lineTo(t * (a - 0.02 + i * 0.015), t * haut);
          c.quadraticCurveTo(t * (a + 0.12), t * (haut - 0.16), t * (a + 0.23), t * haut);
          c.lineTo(t * (a + 0.23), -t * 0.05);
        }
        c.lineTo(t * 0.62, t * 0.2);
        c.lineTo(t * 0.98, -t * 0.2);
        c.quadraticCurveTo(t * 1.2, -t * 0.22, t * 1.14, t * 0.02);
        c.lineTo(t * 0.62, t * 0.68);
        c.lineTo(t * 0.44, t * 0.9);
        c.closePath();
        c.fill();
        c.stroke();
        if (v < 0) {
          // Marbrée.
          c.globalAlpha = 0.7;
          for (const [a, b, d, e] of [
            [-0.3, 0.2, 0, 0.35],
            [0, 0.35, 0.15, 0.6],
            [0, 0.35, 0.3, 0.2],
            [-0.3, 0.2, -0.25, 0.62],
          ])
            ligne(
              [
                [a * t, b * t],
                [d * t, e * t],
              ],
              '#7d77b8',
              Math.max(1.5, t * 0.07),
            );
        }
        // L’urticaire de l’anaphylaxie.
        if (v > 0 && panne.toxine === 'histamine')
          for (const [a, b, r] of [
            [-0.2, 0.3, 0.13],
            [0.15, 0.55, 0.11],
            [0.3, 0.2, 0.1],
          ])
            rond(a * t, b * t, r * t, '#ffd9c2');
        c.restore();
      };
      if (v > 0) lueur('#ff6a4d', 14 + 10 * palpite(2.4), paume);
      else paume();
      if (v < 0)
        for (const s of [-1, 1]) {
          // Des cristaux de froid de chaque côté.
          const fx = x + s * t * 1.42,
            fy = y - t * 0.45;
          for (let i = 0; i < 3; i++) {
            const a = (i * Math.PI) / 3 + 0.5;
            ligne(
              [
                [fx - Math.cos(a) * t * 0.24, fy - Math.sin(a) * t * 0.24],
                [fx + Math.cos(a) * t * 0.24, fy + Math.sin(a) * t * 0.24],
              ],
              '#d7efff',
              Math.max(1.5, t * 0.07),
            );
          }
        }
    }

    // ---------- Les causes ----------
    // Où le circuit fuit : la veine, en bas ; le plasma suinte autour de la main.
    function trou() {
      const { veine } = g;
      return veine[Math.round(veine.length * (g.couche ? 0.42 : 0.3))];
    }
    function verser(dt) {
      const quoi = panne.fuite;
      if (!quoi) return;
      du += dt * (quoi === 'plasma' ? 9 : 7);
      while (du >= 1) {
        du--;
        const { u } = g,
          p = quoi === 'plasma' ? g.main : trou(),
          a = quoi === 'plasma' ? Math.random() * 7 : Math.PI / 2 + (Math.random() - 0.5) * 1.6,
          v = u * (quoi === 'plasma' ? 7 : 9) * (0.7 + Math.random() * 0.6),
          d = quoi === 'plasma' ? u * 10 : 0;
        if (gouttes.length < 60)
          gouttes.push({
            x: p[0] + Math.cos(a) * d,
            y: p[1] + Math.sin(a) * d * 0.8,
            vx: Math.cos(a) * v,
            vy: Math.sin(a) * v,
            t: 0,
            quoi,
          });
      }
    }
    function dessinerFuite() {
      const { u } = g,
        teinte = { sang: '#ff4d5a', eau, plasma };
      if (panne.fuite === 'sang' || panne.fuite === 'eau') {
        const [x, y] = trou();
        rond(x, y, u * 2.6, nuit, teinte[panne.fuite], 2);
      }
      for (const q of gouttes) {
        c.globalAlpha = Math.max(0, 1 - q.t / 1.3);
        const r = u * (q.quoi === 'sang' ? 1.7 : 1.4);
        c.beginPath();
        c.moveTo(q.x, q.y - r * 1.9);
        c.quadraticCurveTo(q.x + r * 1.3, q.y, q.x, q.y + r);
        c.quadraticCurveTo(q.x - r * 1.3, q.y, q.x, q.y - r * 1.9);
        c.fillStyle = teinte[q.quoi];
        c.fill();
      }
      c.globalAlpha = 1;
    }
    // Des microbes ou de l’histamine, portés par le sang.
    function dessinerToxine() {
      const { toxine } = panne;
      if (!toxine) return;
      const { u, long, bornes } = g,
        germes = toxine === 'germes',
        r = u * (germes ? 2.5 : 1.9),
        n = germes ? 6 : 10;
      for (let i = 0; i < n; i++) {
        const part = calme ? i / n : (i / n + temps * 0.03) % 1,
          [x, y] = surTrajet(part * long),
          d = Math.sin(temps * 1.3 + i * 2) * u * 1.4;
        if (part * long > bornes.aller && part * long < bornes.aorte) continue;
        if (germes) {
          for (let k = 0; k < 7; k++) {
            const a = (k / 7) * Math.PI * 2 + temps * 0.6;
            ligne(
              [
                [x + d, y + d],
                [x + d + Math.cos(a) * r * 1.6, y + d + Math.sin(a) * r * 1.6],
              ],
              vert,
              Math.max(1.2, u * 0.5),
            );
          }
          rond(x + d, y + d, r, '#3f7a35', vert, 1.5);
        } else rond(x + d, y + d, r, orange, '#fff3cf', 1.5);
      }
    }
    // L’ordre des nerfs : de la moelle vers le cœur et les petites artères.
    function dessinerNerf() {
      const { nerf } = panne;
      if (!nerf) return;
      const { P, couche, coeur, t, u } = g,
        depart = couche ? P(50, 2) : P(62, 2),
        noeudN = couche ? P(52, 30) : P(74, 22),
        bout = g.petites[Math.round(g.petites.length / 2)],
        vers = [coeur[0] + t * 0.5, coeur[1] - t * 0.35];
      if (nerf === 'vague') {
        const fil = lisser([depart, noeudN, vers]);
        lueur(or, 8 + 12 * palpite(7), () => ligne(fil, or, Math.max(2.5, u * 1.2)));
        stopper(...vers, Math.max(7, u * 3));
        return;
      }
      ligne([depart, noeudN], or, Math.max(2.5, u * 1.2));
      for (const fin of [vers, bout])
        ligne(
          lisser([noeudN, [(noeudN[0] + fin[0]) / 2, (noeudN[1] + fin[1]) / 2], fin]),
          gris,
          Math.max(2, u),
          [u * 2, u * 1.6],
        );
      stopper(...noeudN, Math.max(8, u * 3.6));
    }
    // Debout ou jambes levées : un bonhomme, et où va le sang.
    function dessinerPosture() {
      const { posture } = panne;
      if (!posture) return;
      const { P, couche, u } = g,
        [x, y] = couche ? P(56, 66) : P(23, 73),
        t = u * (couche ? 11 : 9),
        trait = (...p) =>
          ligne(
            p.map(([a, b]) => [x + a * t, y + b * t]),
            '#f2f5fb',
            Math.max(2, u * 1.1),
          );
      if (posture === 'debout') {
        rond(x, y - t * 0.82, t * 0.2, '#f2f5fb');
        trait([0, -0.6], [0, 0.15], [-0.22, 0.95]);
        trait([0, 0.15], [0.22, 0.95]);
        trait([-0.3, 0], [0, -0.45], [0.3, 0]);
        fleche(
          [
            [x + t * 0.62, y - t * 0.4],
            [x + t * 0.62, y + t * (0.75 + 0.15 * palpite(3))],
          ],
          bleu,
          Math.max(2, u),
        );
      } else {
        rond(x - t * 1.05, y + t * 0.5, t * 0.2, '#f2f5fb');
        trait([-0.82, 0.55], [0.1, 0.6], [0.75, -0.35]);
        fleche(
          [
            [x + t * 0.95, y - t * 0.1],
            [x + t * (0.42 - 0.12 * palpite(3)), y + t * 0.72],
          ],
          bleu,
          Math.max(2, u),
        );
      }
    }
    // Ce que le traitement apporte, et où il agit.
    function dessinerApport() {
      if (!panne.apport) return;
      const [texte, ou] = panne.apport,
        { P, couche, u, coeur, t, lobes, h } = g,
        police = Math.max(12, Math.min(16, u * 4.4)),
        [x, y, cote] = {
          tuyaux: couche ? [...P(99, 30), 'right'] : [...P(99, 74), 'right'],
          coeur: [coeur[0], Math.min(coeur[1] + t * 1.45, g.y + h - police), 'center'],
          veine: couche ? [...P(1, 88), 'left'] : [...P(1, 95), 'left'],
          poumon: [lobes[1][0], lobes[1][1] - u * 2, 'center'],
        }[ou];
      c.font = `700 ${police}px system-ui`;
      const l = c.measureText(texte).width + police * 1.1,
        a = Math.min(
          Math.max(cote === 'center' ? x - l / 2 : cote === 'right' ? x - l : x, tube.x + 1),
          tube.x + tube.l - l - 1,
        ),
        b = Math.min(Math.max(y - police * 0.85, tube.y + 1), tube.y + tube.h - police * 1.7 - 1);
      lueur('#d7f8ff', 6 + 6 * palpite(3), () => {
        c.beginPath();
        c.roundRect(a, b, l, police * 1.7, police * 0.85);
        c.fillStyle = '#12304a';
        c.fill();
        c.strokeStyle = '#d7f8ff';
        c.lineWidth = 2;
        c.stroke();
      });
      c.fillStyle = '#f2fbff';
      c.textAlign = 'center';
      c.textBaseline = 'middle';
      c.fillText(texte, a + l / 2, b + police * 0.88);
    }

    function dessiner() {
      if (!tube || !g) return;
      const { u, P, couche, h } = g,
        police = Math.max(12, Math.min(15, u * 4));
      dessinerPoumons();
      dessinerVaisseaux();
      dessinerGrains();
      dessinerCoeur();
      dessinerNerf();
      dessinerToxine();
      dessinerCadran();
      dessinerFuite();
      dessinerMain();
      dessinerPosture();
      if (h > 170) {
        if (couche) mots('Jugulaires', ...P(10, 10), '#c6d5ff', police, 'left');
        else mots('Jugulaires', P(8, 0)[0] + 6.5 * u, P(0, 3)[1], '#c6d5ff', police, 'left');
        if (couche) mots('Petites artères', ...P(75, 30), '#ffc9d0', police);
        else if (g.l > 220) mots('Petites artères', ...P(85, 63), '#ffc9d0', police, 'right');
      }
      dessinerApport();
    }

    return {
      poser(nouveau) {
        // Un nouveau malade part de poumons vides et de tuyaux au repos.
        if (cas?.nom !== nouveau?.nom) {
          gouttes = [];
          for (const cle in doux) delete doux[cle];
        }
        cas = nouveau;
        panne = cas?.panne ?? {};
      },
      placer(t) {
        tube = t;
        gouttes = [];
        if (t.l && t.h) mesurer();
      },
      avancer(dt, e) {
        figee = e.figee;
        temps += dt;
        if (!tube || !g) return;
        const rythme = vue('pouls') ? [0.7, 1.2, 2.5][valeur('pouls') + 1] : 0;
        battement = rythme ? (battement + dt * rythme) % 1 : 0;
        if (!calme && vue('debit')) avance += dt * g.u * [5, 17, 34][valeur('debit') + 1];
        if (!calme) verser(dt);
        for (const q of gouttes) {
          q.t += dt;
          q.x += q.vx * dt;
          q.y += q.vy * dt;
          if (q.quoi !== 'plasma') q.vy += g.u * 26 * dt;
        }
        gouttes = gouttes.filter((q) => q.t < 1.3);
      },
      dessiner,
    };
  }

  lancerCours({
    cle: 'choc',
    cours,
    questions: questionsDuCours,
    gestes,
    creerScene,
  });
}
