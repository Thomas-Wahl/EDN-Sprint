'use strict';

// Scène du cours « Le souffle » : le tuyau (larynx, trachée, bronches), le soufflet (commande, nerf,
// diaphragme, cage) et, sous la loupe, l’échangeur : une alvéole et le sang qui en fait le tour. Bleu :
// l’oxygène ; orange : le CO₂. En bas du thorax, ce qu’entend le stéthoscope ; sous la loupe, le papier
// pH. La panne se voit tout de suite ; ce qu’elle entraîne, seulement une fois trouvé. Le déroulé du
// cours est dans moteur.js.
{
  const gestes = [
    {
      nom: 'Le tuyau',
      coup: 'Un muscle entoure les bronches.',
      consigne: 'Serre les bronches.',
      curseur: 'Muscle des bronches',
      bouts: ['Relâché', 'Serré'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        poser({ panne: { bronches: 'serrees', serre: x / 100 } });
        regler('frein', x > 35 ? 1 : 0);
        regler('auscultation', x > 55 ? -1 : 0);
        regler('volume', x > 80 ? 1 : 0);
        for (const k of ['transfert', 'oxygene', 'co2', 'ph']) eteindre(k);
      },
      retenir: 'L’air sort plus mal qu’il n’entre : il siffle, puis il s’accumule.',
    },
    {
      nom: 'Le soufflet',
      coup: 'Chaque souffle renouvelle l’air, et chasse du CO₂.',
      consigne: 'Ralentis la respiration, jusqu’à presque rien.',
      curseur: 'Respiration',
      bouts: ['Très rapide', 'Presque rien'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        poser({ panne: { cadence: 2.4 - 2.15 * (x / 100), ampleur: 1.2 - x / 160 } });
        regler('co2', x < 30 ? -1 : x > 65 ? 1 : 0);
        regler('ph', x < 30 ? 1 : x > 65 ? -1 : 0);
        regler('oxygene', x > 82 ? -1 : 0);
        for (const k of ['frein', 'volume', 'transfert', 'auscultation']) eteindre(k);
      },
      retenir: 'Respirer plus chasse le CO₂. Respirer moins l’entasse, et le sang devient acide.',
    },
    {
      nom: 'L’échangeur',
      coup: 'Le sang fait le tour de l’alvéole pour se charger.',
      consigne: 'Remplis les alvéoles d’eau.',
      curseur: 'Eau dans les alvéoles',
      bouts: ['Sèches', 'Noyées'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        poser({ panne: { alveole: 'eau', niveau: x / 100, cadence: 1 + x / 90 } });
        regler('auscultation', x > 30 ? 1 : 0);
        regler('oxygene', x > 50 ? -1 : 0);
        regler('co2', x > 70 ? -1 : 0);
        for (const k of ['frein', 'volume', 'transfert', 'ph']) eteindre(k);
      },
      retenir: 'L’oxygène ne passe plus. Le CO₂, lui, baisse : on respire plus vite.',
    },
    {
      nom: 'La crise qui s’épuise',
      coup: 'Bronches serrées : d’abord elle lutte, puis ses muscles lâchent.',
      consigne: 'Laisse passer les heures.',
      curseur: 'Heures',
      bouts: ['Début', 'Épuisée'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        poser({
          panne: {
            bronches: x > 75 ? 'fermees' : 'serrees',
            muscle: x > 45 ? 'fatigue' : undefined,
            cadence: 2.3 - x / 70,
            ampleur: 1 - x / 150,
          },
        });
        regler('frein', 1);
        regler('co2', x < 35 ? -1 : x > 70 ? 1 : 0);
        regler('ph', x < 35 ? 1 : x > 70 ? -1 : 0);
        for (const k of ['volume', 'transfert', 'auscultation', 'oxygene']) eteindre(k);
      },
      retenir: 'Dans une crise, un CO₂ normal ne rassure pas : il est en train de monter.',
    },
    {
      nom: 'Le rein rattrape',
      coup: 'Le CO₂ est monté d’un coup : le sang est acide.',
      consigne: 'Laisse passer une semaine.',
      curseur: 'Jours',
      bouts: ['Premier jour', 'Une semaine'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        poser({ panne: { rythme: 'court', bicarbonates: x / 100 } });
        regler('co2', 1);
        regler('ph', x > 60 ? 0 : -1);
        for (const k of ['frein', 'volume', 'transfert', 'auscultation', 'oxygene']) eteindre(k);
      },
      retenir: 'CO₂ haut et sang acide : c’est récent. CO₂ haut et pH normal : c’est ancien.',
    },
  ];

  const air = '#8fe3ff',
    gaz = '#ffb03a',
    rouge = '#ff5d5d',
    or = '#ffd166',
    vert = '#9fe870',
    bleu = '#6f9bff',
    gris = '#5b6480',
    grisClair = '#9aa5c3',
    nuit = '#0b1020';

  function creerScene({ c, etat, calme, fleche, stopper }) {
    let tube = null,
      cas = null,
      panne = {},
      figee = false,
      temps = 0,
      cycle = 0.2, // 0 à 0,4 : l’air entre ; 0,4 à 1 : il sort
      avance = 0,
      influx = 0,
      g = null;
    const doux = {}; // ce qui change en douceur : volume, calibres, niveau d’eau
    const vue = (k) => !figee && etat[k].connu,
      valeur = (k) => etat[k].but;
    const glisser = (cle, but, vite = 0.12) =>
      (doux[cle] = (doux[cle] ?? but) + (but - (doux[cle] ?? but)) * vite);
    const rythme = () => {
      const [cadence, ampleur] = {
        vite: [2.1, 1],
        lent: [0.4, 0.8],
        court: [1.5, 0.35],
        ample: [1.6, 1.7],
      }[panne.rythme] ?? [1, 1];
      return [panne.cadence ?? cadence, panne.ampleur ?? ampleur];
    };
    // 0 poumons vides, 1 poumons pleins.
    const plein = () =>
      calme
        ? 0.5
        : cycle < 0.4
          ? 0.5 - 0.5 * Math.cos((cycle / 0.4) * Math.PI)
          : 0.5 + 0.5 * Math.cos(((cycle - 0.4) / 0.6) * Math.PI);
    const palpite = (v = 3) => (calme ? 0.5 : 0.5 + 0.5 * Math.sin(temps * v));

    // ---------- Géométrie ----------
    // Une courbe qui passe par tous les points.
    function lisser(points, pas = 8) {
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
    // Le thorax tient dans 62 × 76, la loupe dans 44 × 52 : côte à côte, ou l’une sous l’autre.
    function mesurer() {
      const { x, y, l, h } = tube,
        a = Math.min(l / 106, h / 76),
        b = Math.min(l / 62, h / 124),
        cote = a >= b,
        u = Math.max(a, b),
        v = Math.min(h / (cote ? 76 : 124), u * 1.3),
        ecart = cote ? Math.min((l - 106 * u) / 3, 14 * u) : 0,
        // De la place en trop sur les côtés : la loupe grossit.
        marge = l - 106 * u - ecart,
        r = 20.5 * u + (cote ? Math.max(0, Math.min(6 * u, marge * 0.3)) : 0),
        T = cote
          ? [x + marge / 2 + 51.5 * u - r, y + (h - 76 * v) / 2]
          : [x + l / 2, y + (h - 124 * v) / 2],
        P = (p, q) => [T[0] + p * u, T[1] + q * v],
        E = cote ? [T[0] + 32.5 * u + r + ecart * 0.7, T[1] + 39 * v] : [T[0], T[1] + 78 * v + r];
      const branches = [-1, 1].map((s) => [
        lisser([P(0, 22), P(s * 4, 27), P(s * 10, 33), P(s * 14, 45)]),
        lisser([P(s * 10, 33), P(s * 15, 36), P(s * 19, 43)]),
        lisser([P(s * 6, 29), P(s * 8, 36), P(s * 8, 46)]),
      ]);
      g = {
        ...{ x, y, l, h, u, v, cote, T, P, r, E, branches },
        trachee: [P(0, 1), P(0, 23)],
        cerveau: P(22, 7),
        nerf: lisser([P(20, 10), P(13, 13), P(4.5, 24), P(2.5, 44), P(0, 58)]),
      };
    }
    // L’écran du stéthoscope et le papier pH, sous le thorax et sous la loupe.
    const ecran = () => [g.P(-19, 0)[0], g.P(0, 68)[1], 38 * g.u, 7 * g.v],
      papier = () => [g.E[0] - 13 * g.u, g.E[1] + g.r + 3 * g.u, 26 * g.u, 5.4 * g.u];

    // ---------- Pinceaux ----------
    function rond(x, y, r, dedans, bord, large = 1.5) {
      c.beginPath();
      c.arc(x, y, Math.max(0, r), 0, 7);
      if (dedans) ((c.fillStyle = dedans), c.fill());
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
    // Un nombre qui a l’air tiré au sort, mais toujours le même : les dessins ne sautent pas.
    const sort = (n) => {
      const s = Math.sin(n * 127.1 + 11.7) * 43758.5;
      return s - Math.floor(s);
    };

    // ---------- Le corps et la cage ----------
    function corps() {
      const { P } = g;
      c.beginPath();
      c.moveTo(...P(-6, 0));
      c.lineTo(...P(-6, 8));
      c.bezierCurveTo(...P(-8, 15), ...P(-28, 12), ...P(-30, 24));
      c.lineTo(...P(-28, 76));
      c.lineTo(...P(28, 76));
      c.lineTo(...P(30, 24));
      c.bezierCurveTo(...P(28, 12), ...P(8, 15), ...P(6, 8));
      c.lineTo(...P(6, 0));
      c.closePath();
    }
    // La colonne tordue : une courbe en S.
    const devier = (q) => Math.sin((q - 14) / 9) * 6.5;
    function dessinerCorps() {
      const { P, u, v } = g;
      corps();
      c.fillStyle = '#ffffff12';
      c.fill();
      if (panne.paroi === 'graisse') {
        c.save();
        c.clip();
        corps();
        c.strokeStyle = '#d9a441';
        c.lineWidth = 11 * u;
        c.stroke();
        c.fillStyle = '#d9a441';
        c.beginPath();
        c.ellipse(...P(0, 82), 34 * u, 21 * v, 0, 0, 7);
        c.fill();
        c.restore();
      }
      corps();
      c.strokeStyle = panne.paroi === 'graisse' ? '#ffd98a' : '#8f9bbb';
      c.lineWidth = 2;
      c.stroke();
      if (panne.paroi === 'tordue') {
        c.save();
        corps();
        c.clip();
        for (let q = 19; q <= 60; q += 5.8) {
          const pente = Math.cos((q - 14) / 9) * 0.6;
          // Les côtes suivent : serrées d’un côté, écartées de l’autre.
          for (const s of [-1, 1])
            ligne(
              lisser([
                P(devier(q), q),
                P(devier(q) + s * 12, q - 1 + s * pente * 4),
                P(s * 27, q + 7 + s * pente * 5),
              ]),
              '#dfe6f766',
              Math.max(1.5, u * 1.1),
            );
        }
        for (let q = 14; q <= 62; q += 5.8) {
          const pente = Math.cos((q - 14) / 9) * 0.6;
          c.save();
          c.translate(...P(devier(q), q));
          c.rotate(-pente * 0.8);
          c.beginPath();
          c.roundRect(-3.4 * u, -2.3 * v, 6.8 * u, 4.6 * v, u);
          c.fillStyle = '#f0ead6';
          c.fill();
          c.strokeStyle = nuit;
          c.lineWidth = 1.5;
          c.stroke();
          c.restore();
        }
        c.restore();
      }
      if (panne.paroi === 'graisse') {
        // Ce qu’il faut soulever à chaque souffle.
        const pousse = calme ? 0 : u * 1.5 * palpite(3);
        for (const [a, b, d, e] of [
          [-29, 40, 9, 0],
          [29, 40, -9, 0],
          [-10, 76, 0, -9],
          [10, 76, 0, -9],
        ]) {
          const [x, y] = P(a, b);
          fleche(
            [
              [x, y],
              [x + d * u + Math.sign(d) * pousse, y + e * v + Math.sign(e) * pousse],
            ],
            '#3a2505',
            Math.max(2.5, u * 1.1),
          );
        }
      }
    }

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
    // Où sont les poumons en ce moment : taille trouvée, et respiration.
    function tailles() {
      const { P, u, v } = g,
        [, ampleur] = rythme(),
        repos = glisser('volume', vue('volume') ? [0.74, 1, 1.2][valeur('volume') + 1] : 1),
        s = repos * (1 + 0.055 * Math.min(1.7, ampleur) * (plein() - 0.5) * 2),
        haut = 21;
      return [-1, 1].map((sens) => {
        const e = panne.paroi === 'tordue' ? (sens > 0 ? 0.8 : 0.92) : 1;
        return {
          sens,
          l: 11.2 * u * (0.5 + 0.5 * s) * e,
          h: 19 * v * s * e,
          ou: P(sens * 14.5, haut + 19 * s * e),
        };
      });
    }
    function dessinerPoumons() {
      const { u } = g,
        sait = vue('volume'),
        noye = { eau: 0.42, inondee: 0.8 }[panne.alveole] ?? 0,
        niveau = glisser('eau', noye * (panne.niveau ?? 1), 0.1);
      for (const { sens, l, h, ou } of tailles()) {
        let [demiL, demiH, lieu] = [l, h, ou];
        if (panne.plevre === 'air' && sens > 0) {
          lobe(ou, sens, l * 1.06, h * 1.04);
          c.fillStyle = '#05070f';
          c.fill();
          c.strokeStyle = '#d7f8ff';
          c.lineWidth = 2;
          c.stroke();
          const pousse = calme ? 0 : 1.6 * u * palpite(4);
          for (const q of [-0.4, 0.1, 0.6])
            fleche(
              [
                [ou[0] + l * 0.88, ou[1] + h * q],
                [ou[0] + l * 0.32 - pousse, ou[1] + h * q],
              ],
              '#d7f8ff',
              Math.max(2, u * 0.7),
            );
          demiL *= 0.42;
          demiH *= 0.5;
          lieu = [ou[0] - l * 0.38, ou[1]];
        }
        lobe(lieu, sens, demiL, demiH);
        c.fillStyle = sait ? '#a8688a' : '#6a5a7c';
        c.fill();
        c.save();
        c.clip();
        const place = (n, bas = 0) => [
          lieu[0] + demiL * (sort(n) * 1.7 - 0.8),
          lieu[1] + demiH * (bas ? 0.95 - sort(n + 40) * bas : sort(n + 40) * 1.8 - 0.9),
        ];
        if (niveau > 0.02) {
          const haut = lieu[1] + demiH - 2 * demiH * niveau,
            vague = calme ? 0 : Math.sin(temps * 2 + sens) * u * 0.5;
          c.fillStyle = panne.alveole === 'inondee' ? '#b99a5a' : '#4f9fe0';
          c.fillRect(lieu[0] - demiL * 1.2, haut + vague, demiL * 2.4, demiH * 2.4);
        }
        // Les bulles de l’emphysème, partout.
        if (panne.alveole === 'detruite')
          for (let n = 0; n < 11; n++)
            rond(...place(n + sens * 20), u * (1.6 + 1.7 * sort(n + 9)), '#120d1c', '#d9b3c8', 1.2);
        // Les cicatrices de la fibrose, en rayon de miel aux bases ; l’inflammation, en taches.
        if (panne.membrane === 'fibrose')
          for (let i = 0; i < 4; i++)
            for (let j = 0; j < 3; j++) {
              const x = lieu[0] + demiL * (-0.7 + i * 0.5 + (j % 2) * 0.25),
                y = lieu[1] + demiH * (0.92 - j * 0.2);
              c.beginPath();
              for (let k = 0; k <= 6; k++) {
                const a = (k * Math.PI) / 3 + Math.PI / 6;
                c.lineTo(x + Math.cos(a) * u * 2.5, y + Math.sin(a) * u * 2.5);
              }
              c.fillStyle = '#2c1c2c';
              c.fill();
              c.strokeStyle = '#f0ead6';
              c.lineWidth = Math.max(1.4, u * 0.6);
              c.stroke();
            }
        if (panne.membrane === 'enflammee')
          for (let n = 0; n < 9; n++)
            rond(...place(n + sens * 13), u * (1.7 + 1.4 * sort(n)), '#ff9a6bb0');
        c.restore();
        lobe(lieu, sens, demiL, demiH);
        c.strokeStyle = sait ? '#f3c6da' : grisClair;
        c.lineWidth = 2;
        c.stroke();
      }
    }

    // ---------- Le tuyau ----------
    function dessinerTuyau() {
      const { u, v, P, trachee, branches } = g,
        etatB = panne.bronches,
        serre = panne.serre ?? 1,
        calibre =
          glisser(
            'calibre',
            { serrees: 3.6 - 2.3 * serre, fermees: 0.6, glaires: 2.4 }[etatB] ?? 3.6,
          ) * u,
        dedans = '#d7f3ff';
      const parois = [
        [trachee, 5 * u],
        ...branches.flatMap(([a, b, d]) => [
          [a, calibre],
          [b, calibre * 0.72],
          [d, calibre * 0.72],
        ]),
      ];
      for (const [p, large] of parois) ligne(p, '#4d6a8f', large + 3.5);
      for (const [p, large] of parois) ligne(p, dedans, large);
      // Les anneaux de la trachée.
      for (let q = 12; q <= 21; q += 3)
        ligne([P(-1.9, q), P(1.9, q)], '#7fa7c9', Math.max(1, u * 0.6));
      // Le muscle des bronches, serré.
      if ((etatB === 'serrees' && serre > 0.25) || etatB === 'fermees')
        for (const [a] of branches)
          for (const i of [7, 12, 17, 21]) {
            const [x, y] = a[i],
              [p, q] = a[i - 1],
              angle = Math.atan2(y - q, x - p),
              demi = calibre / 2 + u * 1.3;
            c.save();
            c.translate(x, y);
            c.rotate(angle);
            c.fillStyle = '#ff9a5a';
            for (const m of [-1, 1]) {
              c.beginPath();
              c.roundRect(-u, m * demi - u * 0.9, u * 2, u * 1.8, u * 0.6);
              c.fill();
            }
            c.restore();
          }
      if (etatB === 'glaires')
        for (const [i, [a, b, d]] of branches.entries())
          for (const [p, k, r] of [
            [a, 10, 1.5],
            [a, 19, 1.7],
            [b, 10, 1.2],
            [d, 9, 1.3],
          ]) {
            const [x, y] = p[k];
            rond(x + (i ? 0.5 : -0.5) * u, y, r * u, '#b6cf4d', '#5f7320', 1.2);
          }
      if (etatB === 'cacahuete') {
        const [x, y] = branches[1][0][14];
        c.save();
        c.translate(x, y);
        c.rotate(0.9);
        lueur('#ffcf8a', 8, () => {
          c.beginPath();
          c.ellipse(-1.7 * u, 0, 2.3 * u, 2 * u, 0, 0, 7);
          c.ellipse(1.7 * u, 0, 2.5 * u, 2.2 * u, 0, 0, 7);
          c.fillStyle = '#c98a45';
          c.fill();
        });
        c.restore();
      }
      // Le larynx, à l’entrée.
      const [x, y] = P(0, 5.5);
      if (panne.larynx === 'gonfle') {
        lueur('#ff6a4d', 8 + 8 * palpite(3), () => {
          for (const s of [-1, 1]) {
            c.beginPath();
            c.ellipse(x + s * 2.6 * u, y, 2.2 * u, 3.6 * v, 0, 0, 7);
            c.fillStyle = '#ff5a4d';
            c.fill();
          }
        });
      }
      for (const s of [-1, 1])
        ligne(
          [
            [x + s * 4.6 * u, y - 3.4 * v],
            [x + s * 3.9 * u, y + 3.2 * v],
          ],
          '#a9c6e6',
          Math.max(2, u * 1.3),
        );
    }
    // L’air qui entre porte l’oxygène, l’air qui sort emporte le CO₂.
    function dessinerAir() {
      const { u, trachee, branches } = g,
        entre = calme || cycle < 0.4,
        q = calme ? 0.55 : entre ? cycle / 0.4 : (cycle - 0.4) / 0.6,
        chemins = branches.map(([a]) => [...lisser(trachee, 12), ...a.slice(1)]),
        mince = ['serrees', 'fermees'].includes(panne.bronches);
      for (const [i, chemin] of chemins.entries())
        for (let n = 0; n < 4; n++) {
          if (panne.plevre === 'air' && i) continue;
          const t = q * 1.35 - n * 0.12 - i * 0.05;
          if (t < 0 || t > 1) continue;
          const k = (entre ? t : 1 - t) * (chemin.length - 1),
            [x, y] = chemin[Math.round(k)];
          rond(x, y, u * (mince && k > 12 ? 0.8 : 1.15), entre ? air : gaz, nuit, 1);
        }
    }
    // Dans quel sens l’air peine.
    function dessinerFrein() {
      if (!vue('frein')) return;
      const { P, u } = g,
        sens = valeur('frein'),
        large = Math.max(3, u * 1.5),
        ou = -11;
      if (!sens) {
        fleche([P(ou, 12), P(ou, 2)], vert, large * 0.8);
        fleche([P(ou, 2), P(ou, 12)], vert, large * 0.8);
        return;
      }
      const bouge = calme ? 0 : palpite(4) * 1.2;
      if (sens < 0) fleche([P(ou, -0.5), P(ou, 8 + bouge)], '#ff8d5c', large);
      else fleche([P(ou, 17), P(ou, 8.5 - bouge)], '#ff8d5c', large);
      const y = sens < 0 ? 11.5 : 4.5;
      ligne([P(ou - 4, y), P(ou + 4, y)], '#ff8d5c', large * 1.1);
      // Le bruit, là où ça coince.
      const [x, b] = sens < 0 ? P(7.5, 5) : P(0, 31);
      if (sens < 0)
        for (let n = 1; n < 4; n++) {
          c.beginPath();
          c.arc(x - 2 * u, b, n * 1.9 * u, -0.7, 0.7);
          c.strokeStyle = or;
          c.lineWidth = Math.max(1.5, u * 0.7);
          c.globalAlpha = calme ? 1 : 0.35 + 0.65 * palpite(6 - n);
          c.stroke();
          c.globalAlpha = 1;
        }
    }

    // ---------- Le soufflet ----------
    // Le cerveau et son nerf, derrière les bronches.
    function dessinerCommande() {
      const { u, cerveau, nerf } = g,
        coupe = panne.muscle === 'paralyse',
        endormi = panne.commande === 'lente',
        excite = panne.commande === 'vite';
      const teinte = endormi ? gris : excite ? or : '#f4b6c8';
      ligne(nerf, nuit, u * 2.2);
      ligne(nerf, endormi ? '#6f7894' : or, u * 1.1, coupe ? [u * 2.4, u * 1.8] : []);
      const tete = () => {
        const [x, y] = cerveau;
        for (const [a, b, r] of [
          [-2.6, 0.4, 3.1],
          [2.6, 0.4, 3.1],
          [-1.2, -2, 3],
          [1.7, -1.9, 2.8],
          [0, 1.8, 2.8],
        ])
          rond(x + a * u, y + b * u, r * u, teinte);
        for (const [a, b, d] of [
          [-2.6, -0.6, 1.5],
          [2.3, -0.8, 1.5],
          [0, 1.6, 1.3],
        ]) {
          c.beginPath();
          c.arc(x + a * u, y + b * u, d * u, 0.4, 3.4);
          c.strokeStyle = '#6b3a50';
          c.lineWidth = Math.max(1.2, u * 0.5);
          c.stroke();
        }
      };
      if (excite) lueur(or, 10 + 14 * palpite(8), tete);
      else tete();
      if (endormi) stopper(...cerveau, Math.max(7, 3.4 * u));
      // Un ordre par souffle.
      if (!calme && !(endormi && influx > 0.5)) {
        const [x, y] =
          nerf[Math.round(Math.min(1, influx * (coupe ? 1.1 : 1.4)) * (nerf.length - 1))];
        if (influx * 1.4 < 1) lueur('#fff', 8, () => rond(x, y, u * 1.4, '#fff'));
      }
    }
    function dessinerSoufflet() {
      const { P, u } = g,
        coupe = panne.muscle === 'paralyse',
        las = panne.muscle === 'fatigue',
        [, ampleur] = rythme(),
        creux = (coupe ? 0.15 : las ? 0.4 : 1) * Math.min(1.5, ampleur) * plein(),
        dome = vue('volume') ? [8, 5, 1][valeur('volume') + 1] : 5,
        monte = glisser('dome', dome) + (panne.paroi === 'graisse' ? 2.5 : 0) - creux * 4,
        tremble = las && !calme ? Math.sin(temps * 26) * 0.35 : 0;
      // Le diaphragme : un muscle en voûte, qui descend pour faire entrer l’air.
      const bord = 63.5 + tremble,
        voute = lisser([
          P(-28, bord + 1),
          P(-15, bord - 1 - monte),
          P(0, bord + 0.5 - monte * 0.35),
          P(15, bord - 1 - monte),
          P(28, bord + 1),
        ]);
      ligne(voute, nuit, 4.2 * u);
      ligne(voute, coupe ? '#7d8196' : las ? '#c79a93' : '#e0605e', 3 * u);
      if (las)
        for (const [a, b] of [
          [-24, 55],
          [24, 55],
          [-7, 66],
        ]) {
          // Des gouttes de sueur : le muscle fatigue.
          const [x, y] = P(a, b + (calme ? 0 : ((temps * 0.8 + a) % 1) * 3));
          c.beginPath();
          c.moveTo(x, y - 2.2 * u);
          c.quadraticCurveTo(x + 1.8 * u, y + 0.6 * u, x, y + 1.3 * u);
          c.quadraticCurveTo(x - 1.8 * u, y + 0.6 * u, x, y - 2.2 * u);
          c.fillStyle = '#8fd8ff';
          c.fill();
        }
      if (coupe) stopper(...P(0, 58), Math.max(7, 3.4 * u));
    }

    // ---------- Le stéthoscope ----------
    function dessinerEcoute() {
      const { P, u } = g,
        [x, y, l, h] = ecran(),
        sait = vue('auscultation'),
        v = sait ? valeur('auscultation') : null,
        milieu = y + h / 2,
        couleur = { [-1]: or, 0: vert, 1: '#8fd8ff', 2: '#ff8d8d' }[v] ?? gris;
      const pavillon = P(-17, 51);
      ligne(lisser([pavillon, P(-25, 58), [x + 1, milieu]]), '#c5cee3', Math.max(1.8, u * 0.8));
      rond(...pavillon, 2.8 * u, '#dfe6f7', '#5b6480', Math.max(1.5, u * 0.6));
      rond(...pavillon, 1.3 * u, '#8f9bbb');
      c.beginPath();
      c.roundRect(x, y, l, h, h * 0.3);
      c.fillStyle = '#060a16';
      c.fill();
      c.strokeStyle = sait ? couleur : gris;
      c.lineWidth = 1.6;
      c.stroke();
      if (!sait) return mots('?', x + l / 2, milieu, grisClair, Math.max(11, h * 0.75));
      const t = calme ? 0 : temps,
        n = Math.max(120, Math.round(l)),
        trace = [];
      for (let i = 0; i <= n; i++) {
        const q = i / n,
          vague = Math.sin(q * 12 - t * 2.2);
        let s = 0;
        if (v === 0) s = vague * 0.5;
        // Un sifflement : un son pur, plus fort quand l’air sort.
        if (v === -1) s = Math.sin(q * 95 - t * 14) * (0.35 + 0.5 * Math.max(0, vague));
        // Des crépitants : des pics brefs sur un bruit doux.
        if (v === 1) {
          const z = q * 26 + t * 5,
            k = Math.floor(z),
            pic = Math.max(0, 1 - Math.abs(z - k - 0.5) * 3.4);
          s =
            vague * 0.12 +
            (sort(k) > 0.4 ? (k % 2 ? 1 : -1) * pic * (0.55 + 0.45 * sort(k + 3)) : 0);
        }
        trace.push([x + h * 0.3 + q * (l - h * 0.6), milieu + s * h * 0.38]);
      }
      ligne(trace, couleur, Math.max(1.5, u * 0.5));
    }

    // ---------- L’échangeur, sous la loupe ----------
    function dessinerLoupe() {
      const { E, r, u, P, cote } = g,
        N = (a, b) => [E[0] + a * r, E[1] + b * r],
        detruite = panne.alveole === 'detruite',
        centre = -0.36,
        R = detruite ? 0.76 : 0.6,
        paroi = { fibrose: 0.25, enflammee: 0.2 }[panne.membrane] ?? 0.05,
        lumiere = { epais: 0.12, dilate: 0.46 }[panne.vaisseau] ?? 0.24,
        gaine = panne.vaisseau === 'epais' ? 0.11 : 0.03,
        rayon = R + paroi + gaine + lumiere / 2,
        [a0, a1] = [Math.PI * 1.02, -Math.PI * 0.02],
        autour = (q, d = rayon) => {
          const a = a0 + (a1 - a0) * q;
          return N(Math.cos(a) * d, centre + Math.sin(a) * d);
        },
        arc = (d, couleur, large, tirets = []) => {
          c.beginPath();
          c.arc(...N(0, centre), d * r, a1, a0);
          c.strokeStyle = couleur;
          c.lineWidth = large * r;
          c.lineCap = 'butt';
          c.setLineDash(tirets.map((t) => t * r));
          c.stroke();
          c.setLineDash([]);
        };
      // D’où vient l’image : une petite zone du poumon, agrandie.
      const source = P(18, 46);
      const face = cote ? [N(-0.72, -0.7), N(-0.86, 0.5)] : [N(-0.8, -0.6), N(0.8, -0.6)];
      for (const f of face) ligne([source, f], '#dfe6f766', Math.max(1.2, u * 0.4));
      rond(...source, 2.4 * u, '#ffffff22', '#dfe6f7', Math.max(1.5, u * 0.5));
      c.save();
      c.beginPath();
      c.arc(...E, r, 0, 7);
      c.fillStyle = '#171d36';
      c.fill();
      c.clip();
      // Le capillaire, et sa gaine.
      const sombre = panne.vaisseau === 'epais' ? '#c98f9c' : '#7a3c4c';
      arc(rayon, sombre, lumiere + gaine * 2, detruite ? [0.42, 0.3] : []);
      arc(rayon, '#3a1522', lumiere, detruite ? [0.42, 0.3] : []);
      // La membrane.
      const [tissu, bord] = { fibrose: ['#b7a58c', '#f0ead6'], enflammee: ['#d9764f', '#ffc7a0'] }[
        panne.membrane
      ] ?? ['#e6a9bd', '#e6a9bd'];
      arc(R + paroi / 2, tissu, paroi, detruite ? [0.36, 0.36] : []);
      if (panne.membrane)
        for (let n = 0; n < 13; n++) {
          const q = (n + 0.5) / 13,
            d = R + paroi * (0.25 + 0.5 * sort(n));
          if (panne.membrane === 'fibrose')
            ligne([autour(q - 0.03, d), autour(q + 0.035, d + paroi * 0.2)], bord, r * 0.028);
          else rond(...autour(q, d), r * 0.05, bord, '#8a3a1e', 1);
        }
      // L’alvéole, ouverte vers le haut.
      c.beginPath();
      c.arc(...N(0, centre), R * r, 0, 7);
      c.fillStyle = '#29466f';
      c.fill();
      c.fillRect(...N(-0.17, -1), 0.34 * r, 0.3 * r);
      if (detruite)
        // Des moignons de cloisons : il y avait ici plusieurs alvéoles.
        for (const a of [-2.5, -0.6, 0.5, 1.5, 2.6])
          ligne(
            [
              N(Math.cos(a) * R, centre + Math.sin(a) * R),
              N(Math.cos(a + 0.12) * R * 0.72, centre + Math.sin(a + 0.12) * R * 0.72),
            ],
            '#e6a9bd',
            r * 0.05,
          );
      const noye = { eau: 0.62, inondee: 1 }[panne.alveole] ?? 0,
        eau = glisser('flaque', noye * (panne.niveau ?? 1), 0.1);
      if (eau > 0.02) {
        c.save();
        c.beginPath();
        c.arc(...N(0, centre), R * r, 0, 7);
        c.clip();
        const [x, y] = N(-R, centre + R - 2 * R * eau * 0.94);
        c.fillStyle = panne.alveole === 'inondee' ? '#b99a5a' : '#4f9fe0';
        c.fillRect(x, y + (calme ? 0 : Math.sin(temps * 2) * r * 0.02), 2 * R * r, 2 * R * r);
        for (let n = 0; n < 6; n++) {
          const q = calme ? sort(n) : (temps * 0.4 + sort(n)) % 1,
            [bx, by] = N(R * (sort(n + 5) * 1.3 - 0.65), centre + R * (0.9 - 1.7 * eau * q));
          rond(bx, by, r * 0.04 * (1 + q), null, '#e6f7ff', 1.4);
        }
        c.restore();
      }
      grains(N, { centre, R, eau, rayon, lumiere, autour, detruite });
      echange(N, { centre, R, paroi, rayon });
      c.restore();
      rond(...E, r, null, '#dfe6f7', Math.max(2.5, u * 1.1));
    }
    function grains(N, { centre, R, eau, rayon, lumiere, autour, detruite }) {
      const { r } = g,
        flotte = (n, haut) => {
          // Un grain se promène dans l’air de l’alvéole, au-dessus de l’eau.
          const a = sort(n) * 6.28 + (calme ? 0 : temps * (0.25 + 0.3 * sort(n + 2))),
            d = R * 0.78 * Math.sqrt(sort(n + 7)),
            bas = centre + R - 2 * R * eau * 0.94 - 0.07;
          return N(Math.cos(a) * d, Math.min(centre + Math.sin(a) * d * haut, bas));
        };
      const sait = vue('oxygene'),
        riche = sait && valeur('oxygene') >= 0,
        saitGaz = vue('co2'),
        tas = saitGaz ? [1, 4, 10][valeur('co2') + 1] : 3;
      // Dans l’alvéole.
      for (let n = 0; n < 6; n++) rond(...flotte(n, 1), r * 0.045, sait ? air : '#7d95b5');
      for (let n = 0; n < tas; n++)
        rond(...flotte(n + 30, 1), r * 0.045, saitGaz ? gaz : '#8d8a94');
      // Dans le sang : les globules, puis le CO₂ autour.
      const { sang, vaisseau } = panne,
        nombre = sang === 'pale' ? 3 : 8,
        bouche = vaisseau === 'caillot' ? 0.5 : 1;
      for (let n = 0; n < nombre; n++) {
        const q = (n / nombre + (calme ? 0.06 : avance)) % 1;
        if (q > bouche - 0.05 && bouche < 1) continue;
        // Trop large : une partie des globules passe loin de l’alvéole.
        const d = rayon + (vaisseau === 'dilate' ? (n % 2 ? 0.13 : -0.1) : 0),
          loin = vaisseau === 'dilate' && n % 2,
          charge = !sait ? null : riche || (n % 3 === 0 && q > 0.45 && !loin),
          teinte = charge === null ? '#93606b' : charge && q > 0.3 ? '#ff4f4f' : '#6a4a9c',
          taille = Math.min(0.1, lumiere * 0.42) * (detruite ? 0.9 : 1),
          [x, y] = autour(q, d);
        rond(x, y, taille * r, teinte, '#ffd9de99', 1.2);
        rond(x, y, taille * r * 0.42, '#00000030');
        if (sang === 'co') rond(x, y, taille * r * 0.62, '#2a2d38', '#c5cee3', 1.2);
      }
      for (let n = 0; n < tas; n++) {
        const q = (sort(n + 60) + (calme ? 0 : avance)) % 1;
        if (q > bouche - 0.05 && bouche < 1) continue;
        rond(
          ...autour(q, rayon + (sort(n + 70) - 0.5) * lumiere * 0.8),
          r * 0.042,
          saitGaz ? gaz : '#8d8a94',
          nuit,
          1,
        );
      }
      if (vaisseau === 'caillot')
        lueur('#ff4d4d', 10, () => {
          for (const [q, t] of [
            [0.5, 0.15],
            [0.57, 0.11],
            [0.44, 0.1],
          ])
            rond(...autour(q), t * r, '#8c1f33', '#ff9b91', 1.6);
        });
      // Ce qui rend le sang acide ou alcalin, quand c’est la cause.
      const [mot, couleur] =
          { acide: ['H⁺', '#ff8d8d'], alcalin: ['HCO₃⁻', '#9fb8ff'] }[sang] ?? [],
        rein = panne.bicarbonates ?? 0,
        combien = mot ? 4 : Math.round(rein * 4);
      for (let n = 0; n < combien; n++) {
        const [x, y] = autour(0.27 + n * 0.153, rayon + lumiere / 2 + 0.13);
        if (r > 48)
          mots(
            mot ?? 'HCO₃⁻',
            x,
            y,
            couleur ?? '#9fb8ff',
            Math.max(10, r * (sang === 'acide' ? 0.17 : 0.13)),
          );
        else rond(x, y, r * 0.06, couleur ?? '#9fb8ff');
      }
    }
    // Ce qui traverse : une flèche franche, ou un filet.
    function echange(N, { centre, R, paroi, rayon }) {
      if (!vue('transfert')) return;
      const { r } = g,
        bon = valeur('transfert') >= 0,
        bouge = calme ? 0 : palpite(4) * 0.05;
      for (const a of [Math.PI * 0.33, Math.PI * 0.67]) {
        const [p, q] = [Math.cos(a), Math.sin(a)],
          de = N(p * R * 0.5, centre + q * R * 0.5),
          vers = bon ? rayon + bouge : R + paroi * 0.3 - 0.04;
        if (bon) fleche([de, N(p * vers, centre + q * vers)], air, Math.max(3, r * 0.07));
        else {
          ligne([de, N(p * vers, centre + q * vers)], air, Math.max(1.5, r * 0.025), [
            r * 0.05,
            r * 0.06,
          ]);
          stopper(...N(p * (R + paroi / 2), centre + q * (R + paroi / 2)), Math.max(5, r * 0.09));
        }
      }
    }

    // ---------- Le papier pH ----------
    function dessinerPapier() {
      const [x, y, l, h] = papier(),
        sait = vue('ph'),
        part = l / 3;
      c.save();
      c.beginPath();
      c.roundRect(x, y, l, h, h * 0.3);
      c.clip();
      ['#ff6b5a', '#7ccf5e', '#5a7dff'].forEach((teinte, i) => {
        c.globalAlpha = !sait ? 0.28 : i === valeur('ph') + 1 ? 1 : 0.3;
        c.fillStyle = teinte;
        c.fillRect(x + i * part, y, part + 1, h);
      });
      c.restore();
      c.beginPath();
      c.roundRect(x, y, l, h, h * 0.3);
      c.strokeStyle = sait ? '#f2f5fb' : gris;
      c.lineWidth = 1.6;
      c.stroke();
      const police = Math.max(11, Math.min(14, h * 0.8));
      mots('pH', x - police * 0.4, y + h / 2, '#dfe6f7', police, 'right');
      if (!sait) return mots('?', x + l / 2, y + h / 2, grisClair, Math.max(11, h * 0.85));
      const ou = x + part * (1.5 + glisser('ph', valeur('ph'), 0.12));
      c.beginPath();
      c.moveTo(ou, y + h * 0.35);
      c.lineTo(ou - h * 0.5, y - h * 0.42);
      c.lineTo(ou + h * 0.5, y - h * 0.42);
      c.closePath();
      c.fillStyle = '#fff';
      c.fill();
      c.strokeStyle = nuit;
      c.lineWidth = 1.5;
      c.stroke();
    }

    // Ce que le traitement apporte, et où il agit.
    function dessinerApport() {
      if (!panne.apport) return;
      const [texte, ou] = panne.apport,
        { P, u, E, r } = g,
        police = Math.max(12, Math.min(16, u * 3.6)),
        [x, y] = {
          bouche: P(0, 2),
          larynx: P(0, 6),
          bronches: P(0, 33),
          commande: P(20, 16),
          alveole: [E[0], E[1] - r * 0.3],
        }[ou];
      c.font = `700 ${police}px system-ui`;
      const l = c.measureText(texte).width + police * 1.1,
        a = Math.min(Math.max(x - l / 2, tube.x + 1), tube.x + tube.l - l - 1),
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
      const { u, P, E, r, cote, h } = g,
        police = Math.max(12, Math.min(15, u * 3.4));
      dessinerCorps();
      dessinerPoumons();
      dessinerCommande();
      dessinerTuyau();
      dessinerAir();
      dessinerSoufflet();
      dessinerFrein();
      dessinerEcoute();
      dessinerLoupe();
      dessinerPapier();
      if (h > 170 && u > 1.9) {
        mots('Tuyau', ...P(-7, 20), '#c9ecff', police, 'right');
        mots('Soufflet', ...P(28, 58), '#ffb3b1', police, 'right');
        if (cote) mots('Échangeur', E[0], E[1] - r - police, '#dfe6f7', police);
      }
      dessinerApport();
    }

    return {
      poser(nouveau) {
        // Un nouveau malade part de poumons ordinaires.
        if (cas?.nom !== nouveau?.nom) for (const cle in doux) delete doux[cle];
        cas = nouveau;
        panne = cas?.panne ?? {};
      },
      placer(t) {
        tube = t;
        if (t.l && t.h) mesurer();
      },
      avancer(dt, e) {
        figee = e.figee;
        if (calme) return;
        temps += dt;
        const [cadence] = rythme();
        cycle = (cycle + dt * cadence * 0.32) % 1;
        influx = (influx + dt * cadence * 0.32) % 1;
        avance = (avance + dt * 0.11) % 1;
      },
      dessiner,
    };
  }

  lancerCours({
    cle: 'souffle',
    cours,
    questions: questionsDuCours,
    gestes,
    creerScene,
  });
}
