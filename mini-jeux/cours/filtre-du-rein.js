'use strict';

// Scène du cours « Le filtre du rein » : le sang descend à gauche et longe le tubule ; entre les
// deux, le filtre. À droite, l’urine descend jusqu’à la vessie. Le déroulé du cours est dans moteur.js.
{
  const gestes = [
    {
      nom: 'Avant le filtre',
      coup: 'Le sang pousse l’eau et le sel à travers.',
      consigne: 'Fais tomber la pression.',
      curseur: 'Baisse de la pression du sang',
      bouts: ['Normale', 'Basse'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const p = x / 100;
        poser({ panne: { pression: 1 - 0.7 * p, garde: 0.75 + 0.21 * p } });
        regler('tension', -p);
        regler('creatinine', p);
        regler('natriurese', -p);
        regler('proteinurie', 0);
        for (const k of ['hematurie', 'leucocyturie']) eteindre(k);
      },
      retenir:
        'Moins de filtration : la créatinine reste dans le sang. Le tubule, intact, récupère tout le sel.',
    },
    {
      nom: 'Le filtre',
      coup: 'Il garde l’albumine et les globules dans le sang.',
      consigne: 'Perce-le, puis déchire-le.',
      curseur: 'Trous dans le filtre',
      bouts: ['Intact', 'Déchiré'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const trous = Math.min(1, x / 50),
          dechire = Math.max(0, x / 50 - 1);
        poser({ panne: { trous, dechire } });
        regler('proteinurie', trous);
        regler('hematurie', dechire);
        for (const k of ['tension', 'creatinine', 'natriurese', 'leucocyturie']) eteindre(k);
      },
      retenir: 'Petits trous : l’albumine passe. Déchirures : les globules rouges passent aussi.',
    },
    {
      nom: 'Le tubule',
      coup: 'Il récupère le sel et le rend au sang.',
      consigne: 'Détruis ses cellules.',
      curseur: 'Destruction des cellules du tubule',
      bouts: ['Vivantes', 'Mortes'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const p = x / 100;
        poser({ panne: { tubule: 1 - 0.95 * p } });
        regler('creatinine', p);
        regler('natriurese', p);
        regler('proteinurie', 0);
        regler('hematurie', 0);
        for (const k of ['tension', 'leucocyturie']) eteindre(k);
      },
      retenir:
        'Le sel part dans l’urine, et les débris bouchent le tubule. L’albumine, elle, ne passe toujours pas.',
    },
    {
      nom: 'Après le filtre',
      coup: 'L’urine descend dans la vessie, puis sort.',
      consigne: 'Bouche la sortie.',
      curseur: 'Bouchon sur la sortie de la vessie',
      bouts: ['Ouverte', 'Bouchée'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const p = x / 100;
        poser({ panne: { sortie: 1 - p } });
        regler('creatinine', p);
        for (const k of ['proteinurie', 'hematurie', 'leucocyturie']) regler(k, 0);
        for (const k of ['tension', 'natriurese']) eteindre(k);
      },
      retenir:
        'L’urine remonte, les cavités se dilatent, le filtre ne filtre plus. Mais rien d’anormal ne passe.',
    },
  ];

  // Un rein qui marche. « pression » : ce qui pousse à travers le filtre ; « filtre » : part encore
  // ouverte ; « trous » : l’albumine passe ; « dechire » : les globules passent ; « tubule » : part
  // vivante ; « garde » : part du sel récupérée ; « blancs » : globules blancs autour du tubule ;
  // « sortie » : ouverture de la vessie, ou des uretères avec une « tumeur », qui saigne.
  const sain = {
    pression: 1,
    filtre: 1,
    trous: 0,
    dechire: 0,
    tubule: 1,
    garde: 0.75,
    diuretique: false,
    blancs: 0,
    sortie: 1,
    tumeur: 0,
  };
  const barreaux = 7,
    // Les barreaux arrachés, du premier au dernier.
    arraches = (dechire) => (dechire > 0.6 ? [2, 4] : dechire > 0.05 ? [4] : []);

  function creerScene({ c, etat, cles, teinte, accent, calme, fleche, stopper }) {
    const genres = {
      sel: { couleur: '#9cd0ff', rayon: [4, 6] },
      creatinine: { couleur: '#ffb45c', rayon: [4, 6] },
      albumine: { couleur: '#fff3cf', rayon: [5.5, 9] },
      rouge: { couleur: '#ff6f6f', rayon: [7, 11] },
      blanc: { couleur: '#cfa6ff', rayon: [7, 11] },
    };
    let tube = null,
      panne = { ...sain },
      figee = false,
      grains = [],
      temps = 0,
      gonfle = 0; // cavités dilatées
    const dus = {};
    const r = Math.random,
      entre = (a, b) => a + (b - a) * r();
    const X = (u) => tube.x + tube.l * u,
      Y = (v) => tube.y + tube.h * v;
    const du = (cle, combien) => {
      dus[cle] = (dus[cle] ?? 0) + combien;
      if (dus[cle] < 1) return false;
      dus[cle]--;
      return true;
    };
    const naitre = (genre, chemin, options) =>
      grains.push({ genre, chemin, d: 0, phase: r() * 7, ...options });

    // Les trajets, morceau par morceau.
    const entree = () => [X(entre(0.035, 0.165)), Y(0) - 12],
      dansSang = (de) => {
        const v = Y(entre(0.75, 0.93));
        return [
          [de, v],
          [X(0.7), v],
        ];
      },
      hauteurDe = (i) => Y(0.07 + (0.46 * i) / barreaux),
      fente = () => hauteurDe(1 + Math.floor(r() * (barreaux - 1))),
      dechirure = () => {
        const la = arraches(panne.dechire);
        return hauteurDe(la[Math.floor(r() * la.length)] + 0.5);
      };
    // De l’intérieur du tubule jusqu’au dehors, ou jusqu’au bouchon.
    function versDehors(v) {
      const bas = X(entre(0.85, 0.87));
      const debut = [
        [X(entre(0.82, 0.9)), v],
        [bas, Y(0.62)],
      ];
      if (panne.sortie < 0.1 && panne.tumeur)
        return { chemin: [debut[0], [X(entre(0.79, 0.94)), Y(entre(0.16, 0.5))]], pose: true };
      if (panne.sortie < 0.1)
        return {
          chemin: [...debut, [bas, Y(0.74)], [X(entre(0.78, 0.95)), Y(entre(0.79, 0.89))]],
          pose: true,
        };
      return { chemin: [...debut, [bas, Y(0.78)], [X(0.86), Y(0.9)], [X(0.86), Y(1) + 12]] };
    }
    function uriner(genre, avant) {
      const v = Y(entre(0.26, 0.34)),
        { chemin, pose } = versDehors(v);
      naitre(genre, [...avant, [X(0.43), v], ...chemin], { pose });
    }
    function semer(dt) {
      const vivant = panne.tubule,
        debit =
          panne.pression *
          panne.filtre *
          (0.25 + 0.75 * vivant) *
          (1 - 0.6 * panne.blancs) *
          (0.12 + 0.88 * panne.sortie),
        garde = Math.min(panne.garde, 0.06 + 0.94 * vivant);
      const rester = (genre) => {
        const [x, y] = entree();
        naitre(genre, [[x, y], ...dansSang(x)]);
      };
      const traverser = (y) => {
        const [x, haut] = entree();
        return [
          [x, haut],
          [x, y],
          [X(entre(0.29, 0.38)), y],
        ];
      };
      // Le sang : ce qui reste dedans.
      if (du('rouge', dt * 2.1 * (1 - 0.4 * panne.dechire))) rester('rouge');
      if (du('blanc', dt * 0.3)) rester('blanc');
      if (du('albumine', dt * 1.2 * (1 - 0.6 * panne.trous))) rester('albumine');
      // Moins le filtre filtre, plus la créatinine s’accumule dans le sang.
      if (du('creatinine', dt * 0.4 * Math.min(6, 1 / debit))) rester('creatinine');
      // Ce qui passe le filtre.
      if (du('dechet', dt * 0.75 * debit)) uriner('creatinine', traverser(fente()));
      if (du('fuite', dt * 1.5 * panne.trous)) uriner('albumine', traverser(fente()));
      if (panne.dechire && du('sang', dt * 1.1 * panne.dechire))
        uriner('rouge', traverser(dechirure()));
      if (du('sel', dt * 2 * Math.sqrt(debit))) {
        if (r() > garde) uriner('sel', traverser(fente()));
        else {
          const v = Y(entre(0.26, 0.34)),
            u = X(entre(0.48, 0.7));
          naitre('sel', [...traverser(fente()), [X(0.43), v], [u, v], ...dansSang(u)]);
        }
      }
      if (du('pus', dt * 1.1 * panne.blancs)) {
        const u = X(entre(0.48, 0.66)),
          v = Y(entre(0.27, 0.33)),
          { chemin, pose } = versDehors(v);
        naitre('blanc', [[u, Y(r() < 0.5 ? 0.09 : 0.56)], [u, v], ...chemin], { pose });
      }
      if (du('tumeur', dt * 1.6 * panne.tumeur)) {
        const chemin = [
          [X(0.8), Y(0.82)],
          // Le sang tourne dans la vessie avant de sortir.
          ...[0.93, 0.8, 0.92].map((u) => [X(u + entre(-0.02, 0.02)), Y(entre(0.8, 0.9))]),
          [X(0.86), Y(0.92)],
          [X(0.86), Y(1) + 12],
        ];
        naitre('rouge', chemin, { caillot: r() < 0.4 });
      }
    }
    function couler(dt) {
      temps += dt;
      // Pendant que le joueur règle les jauges, rien ne coule : la machine attend sa réponse.
      if (!figee) semer(dt);
      const pas = Math.max(70, tube.l / 3.4) * dt;
      for (const g of grains) g.d += pas;
      grains = grains.filter((g) => {
        if (surChemin(g.chemin, g.d)) return true;
        g.fin ??= temps;
        return g.pose && panne.sortie < 0.1 && temps - g.fin < 14;
      });
      gonfle += (1 - panne.sortie - gonfle) * (1 - Math.exp(-dt * 2.2));
    }

    const boite = (u0, u1, v0, v1, fond, bord, rayon = 10) => {
      c.beginPath();
      c.roundRect(X(u0), Y(v0), X(u1) - X(u0), Y(v1) - Y(v0), rayon);
      c.fillStyle = fond;
      c.fill();
      c.strokeStyle = bord;
      c.lineWidth = 2;
      c.stroke();
    };
    function dessinerSang() {
      const a = 10;
      c.beginPath();
      c.moveTo(X(0), Y(0) + a);
      c.arcTo(X(0), Y(0), X(0.2), Y(0), a);
      c.arcTo(X(0.2), Y(0), X(0.2), Y(1), a);
      c.arcTo(X(0.2), Y(0.68), X(0.7), Y(0.68), a);
      c.arcTo(X(0.7), Y(0.68), X(0.7), Y(1), a);
      c.arcTo(X(0.7), Y(1), X(0), Y(1), a);
      c.arcTo(X(0), Y(1), X(0), Y(0), a);
      c.closePath();
      c.fillStyle = 'hsl(350 60% 50% / .16)';
      c.fill();
      c.strokeStyle = 'hsl(350 60% 62% / .75)';
      c.lineWidth = 2;
      c.stroke();
    }
    // Les barreaux du filtre : les fentes s’élargissent, puis des barreaux manquent.
    function dessinerFiltre() {
      const pas = (Y(0.53) - Y(0.07)) / barreaux,
        jour = pas * (0.14 + 0.3 * panne.trous),
        large = X(0.235) - X(0.205),
        malade = panne.filtre < 0.7,
        manque = arraches(panne.dechire);
      c.fillStyle = '#050914';
      c.fillRect(X(0.2) - 1, Y(0.07), X(0.24) - X(0.2) + 2, Y(0.53) - Y(0.07));
      for (let i = 0; i < barreaux; i++) {
        const haut = Y(0.07) + pas * i + jour / 2,
          h = pas - jour;
        if (manque.includes(i)) {
          // Il en reste deux éclats.
          c.fillStyle = '#ff9b91';
          for (const [y0, sens] of [
            [haut - jour / 2, 1],
            [haut + h + jour / 2, -1],
          ]) {
            c.beginPath();
            c.moveTo(X(0.205), y0);
            c.lineTo(X(0.205) + large, y0);
            c.lineTo(X(0.205) + large * 0.35, y0 + sens * h * 0.3);
            c.fill();
          }
          continue;
        }
        const enfle = malade ? large * 0.45 : 0;
        c.beginPath();
        c.roundRect(X(0.205) - enfle, haut, large + enfle * 2, h, 4);
        c.fillStyle = malade ? '#7a2430' : `hsl(${teinte} 45% 38%)`;
        c.fill();
        c.strokeStyle = malade ? '#ff9b91' : accent;
        c.lineWidth = 1.5;
        c.stroke();
      }
    }
    function dessinerTubule() {
      const n = 4,
        large = (X(0.74) - X(0.44)) / n,
        vivantes = Math.round(n * 2 * panne.tubule),
        malade = panne.blancs > 0.3;
      // La lumière du tubule.
      c.fillStyle = `hsl(${teinte} 60% 60% / .13)`;
      c.fillRect(X(0.42), Y(0.22), X(0.77) - X(0.42), Y(0.38) - Y(0.22));
      for (let i = 0; i < n * 2; i++) {
        const bas = i % 2,
          x = X(0.44) + large * (i >> 1),
          vive = (i * 3) % 8 < vivantes,
          enfle = malade ? 0.018 : 0;
        c.beginPath();
        c.roundRect(x + 1.5, Y(bas ? 0.38 - enfle : 0.12), large - 3, Y(0.22 + enfle) - Y(0.12), 5);
        c.fillStyle = !vive
          ? 'hsl(210 8% 18%)'
          : malade
            ? 'hsl(270 30% 32%)'
            : `hsl(${teinte} 45% 30%)`;
        c.fill();
        c.strokeStyle = !vive ? '#62718f' : malade ? '#cfa6ff' : accent;
        c.lineWidth = 1.5;
        c.setLineDash(vive ? [] : [4, 4]);
        c.stroke();
        c.setLineDash([]);
      }
      // Les débris des cellules mortes encombrent le passage.
      if (panne.tubule < 0.6) {
        c.fillStyle = '#62718f';
        for (let i = 0; i < 9; i++) {
          const taille = tube.h * (0.014 + 0.006 * (i % 3));
          c.fillRect(
            X(0.47 + 0.028 * i),
            Y(0.27 + 0.045 * ((i * 2) % 3)) - taille / 2,
            taille * 1.6,
            taille,
          );
        }
      }
      // Les globules blancs autour du tubule.
      const combien = Math.round(8 * panne.blancs);
      for (let i = 0; i < combien; i++) {
        const dessus = i % 3 === 2,
          x = X(0.46 + 0.036 * i) + (calme ? 0 : Math.sin(temps * 1.3 + i) * 3),
          y = Y(dessus ? 0.07 : 0.54 + 0.06 * (i % 2)) + (calme ? 0 : Math.cos(temps + i * 2) * 2);
        dessinerGrain('blanc', x, y, tube.l < 420 ? 6 : 9, i);
      }
    }
    function dessinerVoies() {
      const g = gonfle,
        haut = panne.tumeur ? g : g * 0.8, // cavités du rein
        plein = panne.tumeur ? 0 : g, // vessie
        fond = `hsl(48 70% 55% / ${0.13 + 0.16 * g})`,
        bord = 'hsl(48 60% 66% / .8)';
      c.beginPath();
      const x0 = 0.78 - 0.025 * haut,
        x1 = 0.94 + 0.045 * haut,
        demi = 0.025 + 0.022 * haut;
      // Le bassinet, puis l’uretère.
      c.moveTo(X(0.77), Y(0.22));
      c.lineTo(X(x0), Y(0.2 - 0.05 * haut));
      c.quadraticCurveTo(X(x0), Y(0.1 - 0.07 * haut), X(0.86), Y(0.1 - 0.07 * haut));
      c.quadraticCurveTo(X(x1), Y(0.1 - 0.07 * haut), X(x1), Y(0.32));
      c.quadraticCurveTo(X(x1), Y(0.5 + 0.05 * haut), X(0.86 + demi), Y(0.58));
      c.lineTo(X(0.86 + demi), Y(0.74 - 0.03 * plein));
      c.moveTo(X(0.86 - demi), Y(0.74 - 0.03 * plein));
      c.lineTo(X(0.86 - demi), Y(0.58));
      c.quadraticCurveTo(X(x0), Y(0.5 + 0.05 * haut), X(x0), Y(0.4));
      c.lineTo(X(0.77), Y(0.38));
      c.strokeStyle = bord;
      c.lineWidth = 2;
      c.stroke();
      c.beginPath();
      c.moveTo(X(0.77), Y(0.22));
      c.lineTo(X(x0), Y(0.2 - 0.05 * haut));
      c.quadraticCurveTo(X(x0), Y(0.1 - 0.07 * haut), X(0.86), Y(0.1 - 0.07 * haut));
      c.quadraticCurveTo(X(x1), Y(0.1 - 0.07 * haut), X(x1), Y(0.32));
      c.quadraticCurveTo(X(x1), Y(0.5 + 0.05 * haut), X(0.86 + demi), Y(0.58));
      c.lineTo(X(0.86 + demi), Y(0.74 - 0.03 * plein));
      c.lineTo(X(0.86 - demi), Y(0.74 - 0.03 * plein));
      c.lineTo(X(0.86 - demi), Y(0.58));
      c.quadraticCurveTo(X(x0), Y(0.5 + 0.05 * haut), X(x0), Y(0.4));
      c.lineTo(X(0.77), Y(0.38));
      c.closePath();
      c.fillStyle = fond;
      c.fill();
      // La vessie, et sa sortie.
      boite(0.75 - 0.015 * plein, 0.97 + 0.02 * plein, 0.74 - 0.03 * plein, 0.95, fond, bord, 14);
      c.fillStyle = '#050914';
      c.fillRect(X(0.835), Y(0.95) - 2, X(0.885) - X(0.835), Y(1) - Y(0.95) + 2);
      c.strokeStyle = bord;
      c.beginPath();
      for (const u of [0.835, 0.885]) (c.moveTo(X(u), Y(0.95)), c.lineTo(X(u), Y(1)));
      c.stroke();
      if (panne.tumeur) {
        c.fillStyle = '#a3324a';
        c.strokeStyle = '#ff9b91';
        c.lineWidth = 1.5;
        for (const [u, v, t] of [
          [0.762, 0.86, 0.035],
          [0.785, 0.82, 0.03],
          [0.79, 0.88, 0.026],
        ]) {
          c.beginPath();
          c.arc(X(u), Y(v), t * tube.h, 0, 7);
          c.fill();
          c.stroke();
        }
      }
    }
    function dessinerGrain(genre, x, y, taille, phase, forme) {
      c.beginPath();
      if (forme === 'epines') {
        // Un globule qui a traversé le filtre en ressort cabossé.
        for (let i = 0; i < 10; i++) {
          const a = (i * Math.PI) / 5 + phase,
            t = taille * (i % 2 ? 0.72 : 1.12);
          c.lineTo(x + t * Math.cos(a), y + t * Math.sin(a));
        }
        c.closePath();
      } else c.arc(x, y, taille, 0, 7);
      c.fillStyle = genres[genre].couleur;
      c.fill();
      c.strokeStyle = '#0b1020';
      c.lineWidth = 1.5;
      c.stroke();
      if (genre !== 'rouge' && genre !== 'blanc') return;
      c.beginPath();
      c.arc(x, y, taille * (genre === 'rouge' ? 0.4 : 0.5), 0, 7);
      c.fillStyle = genre === 'rouge' ? '#c94a50' : '#7d52b8';
      c.fill();
    }
    function dessiner() {
      if (!tube) return;
      const { l } = tube,
        petit = l < 420,
        police = petit ? 12 : 16;
      dessinerSang();
      // La capsule, qui recueille ce que le filtre laisse passer.
      boite(0.24, 0.43, 0.05, 0.55, `hsl(${teinte} 60% 60% / .13)`, `hsl(${teinte} 60% 60% / .75)`);
      dessinerFiltre();
      dessinerTubule();
      dessinerVoies();

      // La pression du sang sur le filtre, et celle de l’urine qui remonte.
      const force = 1 + 0.6 * (etat.tension.connu ? etat.tension.v : 0);
      fleche(
        [
          [X(0.17 - 0.09 * force), Y(0.3)],
          [X(0.185), Y(0.3)],
        ],
        '#f2f5fb',
        (petit ? 3 : 5) * force,
      );
      if (gonfle > 0.5 && !figee)
        fleche(
          [
            [X(0.37), Y(0.3)],
            [X(0.27), Y(0.3)],
          ],
          '#ffe08a',
          petit ? 3 : 5,
        );

      for (const g of grains) {
        const p = surChemin(g.chemin, g.d) ?? g.chemin.at(-1);
        if (p[1] < Y(0) + 5 || p[1] > Y(1) - 4) continue;
        const { rayon } = genres[g.genre],
          passe = p[0] > X(0.24) && p[1] < Y(0.68) + 2,
          taille = rayon[petit ? 0 : 1] * (g.caillot ? 1.5 : 1),
          y = p[1] + (calme ? 0 : Math.sin(g.phase + g.d / 26) * 2);
        c.globalAlpha =
          p[1] > Y(0.68) && p[0] > X(0.6) && p[0] < X(0.72)
            ? Math.max(0, (X(0.69) - p[0]) / (l * 0.09))
            : 1;
        dessinerGrain(
          g.genre,
          p[0],
          y,
          taille,
          g.phase,
          g.genre === 'rouge' &&
            !g.caillot &&
            (passe || (p[0] > X(0.72) && !panne.tumeur)) &&
            'epines',
        );
      }
      c.globalAlpha = 1;

      const sceau = petit ? 9 : 13;
      if (panne.sortie < 0.15) {
        if (panne.tumeur) stopper(X(0.86), Y(0.7), sceau);
        else stopper(X(0.86), Y(0.955), sceau);
      }
      if (panne.diuretique) stopper(X(0.59), Y(0.45), sceau);

      c.font = `700 ${police}px system-ui`;
      c.textBaseline = 'middle';
      c.textAlign = 'center';
      c.lineWidth = 5;
      c.strokeStyle = '#0b1020';
      c.fillStyle = '#dfe6f5';
      for (const [nom, u, v] of [
        ['Sang', 0.1, 0.05],
        ['Filtre', 0.335, 0.12],
        ['Tubule', 0.59, 0.055],
        ['Vessie', 0.86, petit ? 0.8 : 0.79],
      ]) {
        c.strokeText(nom, X(u), Y(v));
        c.fillText(nom, X(u), Y(v));
      }
    }
    return {
      dessiner,
      placer(t) {
        const h = Math.min(t.h, 380);
        tube = { ...t, y: t.y + (t.h - h) / 2, h };
        grains = [];
        for (let i = 0; i < 130; i++) couler(0.05);
      },
      poser(cas) {
        panne = { ...sain, ...cas?.panne };
        // Ce qui coulait dans le cas précédent ne doit pas tromper sur le nouveau.
        if (cas?.id) {
          grains = [];
          gonfle = 1 - panne.sortie;
        }
      },
      avancer(dt, options) {
        // La machine à l’arrêt ne garde rien du cas précédent.
        if (options.figee && !figee) grains = [];
        // Dès que la réponse est validée, l’urine montre ce qu’elle contient, sans attendre.
        if (figee && !options.figee && tube) {
          figee = false;
          for (let i = 0; i < 70; i++) couler(0.05);
        }
        figee = options.figee;
        const colle = 1 - Math.exp(-dt * 5);
        for (const k of cles) etat[k].v += (etat[k].but - etat[k].v) * colle;
        if (tube) couler(dt);
      },
    };
  }

  lancerCours({ cle: 'filtre', cours, questions: questionsDuCours, gestes, creerScene });
}
