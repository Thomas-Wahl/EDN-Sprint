'use strict';

// Scène du cours « Le caillot » : en haut, les facteurs, rangés selon l’entrée que mesure chaque test,
// fabriquent des gouttes de filet ; elles tombent dans le vaisseau, percé en bas. Les plaquettes
// bouchent la brèche, le filet la solidifie. Le déroulé du cours est dans moteur.js.
{
  const tousFermes = ['XI', 'IX', 'VIII', 'VII'];
  const gestes = [
    {
      nom: 'Le bouchon',
      coup: 'Les plaquettes se collent au bord de la brèche.',
      consigne: 'Retire les plaquettes.',
      curseur: 'Plaquettes retirées',
      bouts: ['Toutes', 'Aucune'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const reste = 1 - x / 100;
        poser({ panne: { plaquettes: Math.max(0.02, reste) } });
        regler('plaquettes', reste > 0.6 ? 1 : reste > 0.15 ? 0 : -1);
        regler('occlusion', reste > 0.4 ? -1 : 0);
        regler('tp', -1);
        regler('tca', -1);
        if (reste > 0.15) eteindre('clinique');
        else regler('clinique', -1);
        eteindre('fibrinogene');
      },
      retenir:
        'Ça suinte aussitôt, par la peau et les muqueuses. Le TP et le TCA ne voient pas les plaquettes.',
    },
    {
      nom: 'Le filet',
      coup: 'Les facteurs transforment le fibrinogène en filet.',
      consigne: 'Ferme les deux entrées.',
      curseur: 'Fermeture des deux entrées',
      bouts: ['Ouvertes', 'Fermées'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const n = Math.round((x / 100) * tousFermes.length);
        poser({ panne: { manque: tousFermes.slice(0, n) } });
        regler('plaquettes', 1);
        regler('occlusion', -1);
        if (n) regler('tca', null, '', 'long');
        else regler('tca', -1);
        if (n > 3) regler('tp', null, '', 'bas');
        else regler('tp', -1);
        if (n > 3) regler('clinique', 0);
        else eteindre('clinique');
        eteindre('fibrinogene');
      },
      retenir:
        'Le bouchon tient un moment, puis il cède : hématomes, articulations, saignements tardifs.',
    },
    {
      nom: 'Deux entrées, deux tests',
      coup: 'Chaque test entre d’un côté ; X, V et II servent aux deux.',
      consigne: 'Déplace la panne d’une entrée à l’autre.',
      curseur: 'Place de la panne',
      bouts: ['Côté TCA', 'Côté TP'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const manque = x < 20 ? ['VIII'] : x < 45 ? ['IX'] : x > 75 ? ['VII'] : [];
        poser({ panne: { manque } });
        if (x < 45) regler('tca', null, '', 'long');
        else regler('tca', -1);
        if (x > 75) regler('tp', 0);
        else regler('tp', -1);
        regler('plaquettes', 1);
        for (const k of ['occlusion', 'fibrinogene', 'clinique']) eteindre(k);
      },
      retenir:
        'VIII, IX, XI : TCA. VII : TP. Les deux touchés : le tronc commun, ou plusieurs facteurs.',
    },
    {
      nom: 'Il manque, ou il est bloqué ?',
      coup: 'Le TCA est long. On ajoute du plasma normal au tube.',
      consigne: 'Verse le plasma normal.',
      curseur: 'Plasma normal ajouté',
      bouts: ['Rien', 'Moitié'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const p = x / 100;
        poser({ panne: { manque: p > 0.9 ? [] : ['VIII'], plasma: p } });
        if (p > 0.9) regler('tca', 0);
        else regler('tca', null, '', 'long');
        regler('tp', -1);
        for (const k of ['plaquettes', 'occlusion', 'fibrinogene', 'clinique']) eteindre(k);
      },
      retenir:
        'Le TCA se corrige : un facteur manquait. S’il était resté long, un anticorps le bloquait.',
    },
    {
      nom: 'Un caillot de trop',
      coup: 'Le vaisseau est intact, mais le sang n’avance plus.',
      consigne: 'Arrête le courant.',
      curseur: 'Arrêt du courant',
      bouts: ['Rapide', 'Arrêté'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const p = x / 100;
        poser({ panne: { breche: 0, vitesse: 1 - 0.65 * p, caillot: 0.95 * p, debris: p } });
        regler('tp', -1);
        regler('tca', -1);
        regler('plaquettes', 1);
        if (p > 0.8) regler('clinique', 1);
        else eteindre('clinique');
        for (const k of ['occlusion', 'fibrinogene']) eteindre(k);
      },
      retenir:
        'Le corps découpe le filet : ses débris sont les D‑dimères. Le TP et le TCA, eux, restent normaux.',
    },
  ];

  // Un vaisseau percé qui se répare. « plaquettes » : leur nombre ; « colle » : part qui adhère ;
  // « muettes » : bloquées par un médicament ; « willebrand » : colle au bord de la brèche ;
  // « manque » : facteurs absents ; « fibrinogene » : matière du filet ; « breche » : paroi percée ou
  // non ; « caillot » : part du vaisseau bouchée, « blanc » s’il est fait de plaquettes ; « micro » :
  // petits caillots partout, de « plaquettes » ou de « filets » ; « debris » : D-dimères ;
  // « anticorps » : ce qu’ils visent ; « paroi » : inflammation ; « tube » : amas dans un tube.
  const sain = {
    plaquettes: 1,
    colle: 1,
    muettes: false,
    willebrand: 1,
    manque: [],
    fibrinogene: 1,
    breche: 1,
    caillot: 0,
    blanc: false,
    micro: null,
    debris: 0,
    anticorps: null,
    paroi: 0,
    tube: false,
    vitesse: 1,
    plasma: 0,
  };
  const creme = '#fff3cf',
    or = '#ffd166',
    rouge = '#ff6f6f',
    blanc = '#cfa6ff',
    cyan = '#7fdfe6';

  function creerScene({ c, etat, cles, calme }) {
    let tube = null,
      panne = { ...sain },
      figee = false,
      grains = [], // ce qui circule
      gouttes = [], // ce que les facteurs fabriquent
      taches = [], // le sang sorti
      temps = 0,
      caillot = 0,
      flaque = 0,
      cycle = 0; // où en est un bouchon sans filet : il tient, puis il cède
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
    const petit = () => tube.l < 420,
      jeton = () => Math.min(tube.h * 0.062, tube.l * 0.045, 19),
      grain = () => (petit() ? 6 : 10);

    // ---------- Géométrie ----------
    const haut = 0.47, // paroi du haut
      bas = 0.76, // paroi du bas
      brecheU = [0.5, 0.62],
      milieu = 0.56;
    // Chaque facteur, sur le trajet de son entrée : TCA à gauche, TP à droite, tronc commun au milieu.
    const places = {
      XI: [0.15, 0.08],
      IX: [0.255, 0.08],
      VIII: [0.36, 0.08],
      VII: [0.83, 0.08],
      X: [0.47, 0.26],
      V: [0.56, 0.26],
      II: [0.65, 0.26],
    };
    const la = (f) => !panne.manque.includes(f) && !(f === 'VIII' && panne.anticorps === 'VIII');
    const entrees = {
      tca: ['XI', 'IX', 'VIII', 'X', 'V', 'II'],
      tp: ['VII', 'X', 'V', 'II'],
    };
    const passe = (cle) => entrees[cle].every(la),
      // Une entrée fermée laisse un filet lâche ; le fibrinogène en est la matière.
      filet = () =>
        ((passe('tca') ? 0.6 : 0) + (passe('tp') ? 0.4 : 0)) * Math.min(1, panne.fibrinogene * 1.1),
      bouchon = () => Math.min(1, panne.plaquettes * 1.6) * panne.colle;
    // Fuite : 0 rien, 1 suintement en surface, 2 le bouchon a cédé.
    function fuite() {
      if (!panne.breche) return 0;
      if (bouchon() < 0.45) return 1;
      return filet() < 0.7 && cycle > 3.4 ? 2 : 0;
    }

    // ---------- Ce qui bouge ----------
    function lancerGoutte(cle) {
      const chemin = [[X(cle === 'tca' ? 0.09 : 0.91), Y(0.08)]];
      let bloque = false;
      for (const f of entrees[cle]) {
        // Du bout de la conduite à la boîte.
        if (f === 'X') chemin.push([X(cle === 'tca' ? 0.41 : 0.71), Y(0.08)]);
        chemin.push([X(places[f][0]), Y(places[f][1])]);
        if (!la(f)) {
          bloque = true;
          // Elle s’arrête au bord du jeton barré.
          chemin.at(-1)[0] += jeton() * (cle === 'tca' ? -1.1 : 1.1);
          break;
        }
      }
      if (!bloque) {
        chemin.push([X(milieu), Y(0.34)], [X(milieu), Y(haut)]);
        if (panne.breche) chemin.push([X(entre(brecheU[0], brecheU[1])), Y(bas - 0.03)]);
        else chemin.push([X(entre(0.5, 0.64)), Y(entre(0.55, 0.7))]);
      }
      gouttes.push({ chemin, d: 0, bloque });
    }
    function lancerGrain(genre) {
      const v = entre(haut + 0.055, bas - 0.055),
        sortie = fuite(),
        bouche = caillot > 0.75;
      // Une part du sang s’échappe par la brèche.
      if (genre === 'rouge' && sortie && r() < (sortie > 1 ? 0.75 : 0.4)) {
        const u = entre(brecheU[0] + 0.02, brecheU[1] - 0.02),
          surface = sortie === 1,
          fin = surface
            ? [X(entre(0.24, 0.9)), Y(entre(bas + 0.05, bas + 0.1))]
            : [X(milieu + entre(-0.13, 0.13)), Y(entre(0.86, 0.95))];
        grains.push({
          genre,
          chemin: [[X(0) - 14, Y(v)], [X(0.4), Y(v)], [X(u), Y(bas + 0.02)], fin],
          d: 0,
          phase: r() * 7,
          sort: surface ? 'peau' : 'profond',
        });
        return;
      }
      // La paroi enflammée laisse suinter du sang un peu partout.
      if (genre === 'rouge' && panne.paroi && r() < 0.4) {
        const b = bosses[Math.floor(r() * bosses.length)],
          u = b + entre(-0.03, 0.03);
        grains.push({
          genre,
          chemin: [
            [X(0) - 14, Y(v)],
            [X(Math.max(0.02, u - 0.1)), Y(v)],
            [X(u), Y(bas + 0.055)],
          ],
          d: 0,
          phase: r() * 7,
          sort: 'bosse',
        });
        return;
      }
      const bout = bouche && r() < 0.9 ? X(entre(0.12, 0.44)) : X(1) + 14;
      grains.push({
        genre,
        chemin: [
          [X(0) - 14, Y(v)],
          [bout, Y(v)],
        ],
        d: 0,
        phase: r() * 7,
        pose: bout < X(1),
        coupe: genre === 'rouge' && panne.micro === 'plaquettes' && r() < 0.5,
      });
    }
    const bosses = [0.14, 0.33, 0.72, 0.9]; // purpura en relief
    function tourner(dt) {
      temps += dt;
      cycle = (cycle + dt) % 8;
      const colle = 1 - Math.exp(-dt * 2.2);
      caillot += (panne.caillot - caillot) * colle;
      flaque += ((panne.breche && bouchon() >= 0.45 && filet() < 0.7 ? 1 : 0) - flaque) * dt * 0.35;
      if (!figee) {
        const debit = 0.35 + 0.65 * panne.vitesse;
        if (du('rouge', dt * 3.4 * debit)) lancerGrain('rouge');
        if (du('plaquette', dt * 3.6 * Math.max(0.03, panne.plaquettes) * debit))
          lancerGrain('plaquette');
        if (du('blanc', dt * 0.25 * debit)) lancerGrain('blanc');
        if (du('tca', dt * 1.1)) lancerGoutte('tca');
        if (du('tp', dt * 0.8)) lancerGoutte('tp');
        if (panne.debris && du('debris', dt * 2.6 * panne.debris)) {
          const v = entre(haut + 0.06, bas - 0.06);
          grains.push({
            genre: 'debris',
            chemin: [
              [X(panne.micro ? entre(0.1, 0.6) : 0.7), Y(v)],
              [X(1) + 14, Y(v + entre(-0.03, 0.03))],
            ],
            d: 0,
            phase: r() * 7,
          });
        }
      }
      const pas = Math.max(60, tube.l / 4) * dt;
      for (const g of grains) g.d += pas * (g.genre === 'debris' ? 1 : panne.vitesse);
      for (const g of gouttes) g.d += pas * 1.1;
      grains = grains.filter((g) => {
        if (surChemin(g.chemin, g.d)) return true;
        if (g.sort) {
          const [x, y] = g.chemin.at(-1);
          taches.push({ x, y, genre: g.sort, ne: temps });
          return false;
        }
        g.fin ??= temps;
        return g.pose && caillot > 0.6 && temps - g.fin < 9;
      });
      gouttes = gouttes.filter((g) => {
        if (surChemin(g.chemin, g.d)) return true;
        g.fin ??= temps;
        return temps - g.fin < (g.bloque ? 0.7 : 0.3);
      });
      taches = taches.filter((t) => temps - t.ne < (t.genre === 'peau' ? 11 : 7));
    }

    // ---------- Dessin ----------
    function rond(x, y, rayon, fond, bord = '#0b1020', trait = 1.5) {
      c.beginPath();
      c.arc(x, y, rayon, 0, 7);
      if (fond) {
        c.fillStyle = fond;
        c.fill();
      }
      if (!bord) return;
      c.strokeStyle = bord;
      c.lineWidth = trait;
      c.stroke();
    }
    function anticorps(x, y, t, angle) {
      c.save();
      c.translate(x, y);
      c.rotate(angle);
      for (const [couleur, trait] of [
        ['#0b1020', t * 0.75],
        [cyan, t * 0.36],
      ]) {
        c.strokeStyle = couleur;
        c.lineWidth = trait;
        c.lineCap = 'round';
        c.beginPath();
        c.moveTo(0, -t * 1.4);
        c.lineTo(0, -t * 0.6);
        c.lineTo(-t * 0.6, 0);
        c.moveTo(0, -t * 0.6);
        c.lineTo(t * 0.6, 0);
        c.stroke();
      }
      c.lineCap = 'butt';
      c.restore();
    }
    function plaquette(x, y, rayon, p = panne) {
      if (p.muettes) rond(x, y, rayon * 0.9, '#3a3f4f', '#a9b2c8', 1.5);
      else rond(x, y, rayon, creme);
    }
    // Un filet : des brins qui se croisent dans l’ellipse donnée.
    function tisser(x, y, l, h, n, force = 1) {
      c.save();
      c.beginPath();
      c.ellipse(x, y, l, h, 0, 0, 7);
      c.clip();
      c.strokeStyle = or;
      c.lineWidth = (petit() ? 1.6 : 2.4) * force;
      c.beginPath();
      for (let i = 0; i < n; i++) {
        const k = n > 1 ? (i / (n - 1)) * 2 - 1 : 0;
        c.moveTo(x + l * (k - 0.75), y - h);
        c.lineTo(x + l * (k + 0.75), y + h);
        c.moveTo(x + l * (k + 0.75), y - h);
        c.lineTo(x + l * (k - 0.75), y + h);
      }
      c.stroke();
      c.restore();
    }

    function dessinerFacteurs(p) {
      const t = jeton(),
        large = t * 2 + (petit() ? 7 : 11);
      const conduite = (points) => {
        for (const [couleur, trait] of [
          ['hsl(45 45% 48%)', large],
          ['#17150f', large - 4],
        ]) {
          c.strokeStyle = couleur;
          c.lineWidth = trait;
          c.lineJoin = 'round';
          c.beginPath();
          points.forEach(([u, v], i) => (i ? c.lineTo(X(u), Y(v)) : c.moveTo(X(u), Y(v))));
          c.stroke();
        }
      };
      conduite([
        [0.0, 0.08],
        [0.41, 0.08],
        [0.47, 0.25],
      ]);
      conduite([
        [1, 0.08],
        [0.71, 0.08],
        [0.65, 0.25],
      ]);
      conduite([
        [milieu, 0.26],
        [milieu, haut],
      ]);
      const [bx, by] = [X(0.41), Y(0.26) - large * 0.6];
      c.beginPath();
      c.roundRect(bx, by, X(0.71) - bx, large * 1.2, 9);
      c.fillStyle = '#17150f';
      c.fill();
      c.strokeStyle = 'hsl(45 45% 48%)';
      c.lineWidth = 2;
      c.stroke();
      // Les gouttes passent sous les jetons, pour ne pas cacher leur nom.
      if (!figee)
        for (const g of gouttes) {
          const [x, y] = surChemin(g.chemin, g.d) ?? g.chemin.at(-1);
          rond(x, y, petit() ? 3.5 : 5, or, '#0b1020', 1.5);
        }
      c.textAlign = 'center';
      c.textBaseline = 'middle';
      for (const [f, [u, v]] of Object.entries(places)) {
        const absent = p.manque.includes(f),
          x = X(u),
          y = Y(v);
        c.setLineDash(absent ? [4, 4] : []);
        rond(x, y, t, absent ? '#151a28' : 'hsl(45 70% 42%)', absent ? '#8292af' : '#ffe7a3', 2);
        c.setLineDash([]);
        if (absent) {
          c.strokeStyle = '#ff6f6f';
          c.lineWidth = 2.5;
          c.beginPath();
          c.moveTo(x - t * 0.7, y + t * 0.7);
          c.lineTo(x + t * 0.7, y - t * 0.7);
          c.stroke();
        }
        c.font = `800 ${Math.round(t * (f.length > 3 ? 0.72 : 0.92))}px system-ui`;
        if (absent) {
          c.strokeStyle = '#151a28';
          c.lineWidth = 4;
          c.lineJoin = 'round';
          c.strokeText(f, x, y + 0.5);
        }
        c.fillStyle = absent ? '#c3cde0' : '#fff';
        c.fillText(f, x, y + 0.5);
        if (f === 'VIII' && p.anticorps === 'VIII')
          for (const a of [0.6, -0.7, 2.4]) {
            anticorps(x + Math.sin(a) * t, y - Math.cos(a) * t, petit() ? 6 : 9, a);
          }
      }
      // Le plasma normal, versé sur l’entrée du TCA.
      if (p.plasma) {
        const h = Y(0.36) - Y(0.17);
        c.fillStyle = 'hsl(48 80% 62% / .35)';
        c.strokeStyle = '#f2f5fb';
        c.lineWidth = 2;
        c.beginPath();
        c.roundRect(X(0.02), Y(0.17), X(0.12) - X(0.02), h, [2, 2, 12, 12]);
        c.stroke();
        c.save();
        c.clip();
        const plein = h * (0.35 + 0.5 * p.plasma);
        c.fillRect(X(0), Y(0.36) - plein, tube.l, plein);
        c.restore();
      }
    }

    function dessinerVaisseau(p) {
      const enfle = (petit() ? 3 : 5) * p.paroi,
        mur = (petit() ? 5 : 7) + enfle,
        couleurMur = p.paroi ? '#b07de0' : 'hsl(350 50% 62%)';
      // La peau, dessous.
      c.fillStyle = 'hsl(24 35% 30% / .35)';
      c.fillRect(X(0), Y(bas), tube.l, Y(1) - Y(bas));
      c.fillStyle = 'hsl(350 60% 50% / .2)';
      c.fillRect(X(0), Y(haut), tube.l, Y(bas) - Y(haut));
      // Le sang répandu en profondeur.
      if (flaque > 0.04 && !figee) {
        c.beginPath();
        c.ellipse(X(milieu), Y(0.9), tube.l * 0.2 * flaque, tube.h * 0.085 * flaque, 0, 0, 7);
        c.fillStyle = 'hsl(352 70% 38% / .85)';
        c.fill();
        c.strokeStyle = 'hsl(352 80% 62%)';
        c.lineWidth = 2;
        c.stroke();
      }
      // Purpura en relief : la peau se soulève.
      if (p.paroi)
        for (const u of bosses) {
          c.beginPath();
          c.ellipse(X(u), Y(bas) + mur, tube.l * 0.06, tube.h * 0.085, 0, 0, Math.PI);
          c.fillStyle = 'hsl(345 55% 36%)';
          c.fill();
          c.strokeStyle = 'hsl(345 70% 62%)';
          c.lineWidth = 2;
          c.stroke();
        }
      c.fillStyle = couleurMur;
      c.fillRect(X(0), Y(haut) - mur, X(milieu) - X(0) - jeton() * 0.9, mur);
      c.fillRect(X(milieu) + jeton() * 0.9, Y(haut) - mur, X(1) - X(milieu) - jeton() * 0.9, mur);
      if (p.breche) {
        c.fillRect(X(0), Y(bas), X(brecheU[0]) - X(0), mur);
        c.fillRect(X(brecheU[1]), Y(bas), X(1) - X(brecheU[1]), mur);
        // La colle au bord de la brèche (facteur Willebrand).
        c.strokeStyle = cyan;
        c.lineWidth = petit() ? 1.6 : 2.2;
        c.beginPath();
        if (p.willebrand)
          for (const [u, sens] of [
            [brecheU[0], 1],
            [brecheU[1], -1],
          ])
            for (let i = 0; i < 4; i++) {
              const y = Y(bas) + (mur * (i + 0.5)) / 4;
              c.moveTo(X(u), y);
              c.lineTo(X(u) + sens * (petit() ? 5 : 9), y - 2 + (i % 2) * 4);
            }
        c.stroke();
      } else c.fillRect(X(0), Y(bas), tube.l, mur);
      if (p.paroi)
        for (let i = 0; i < 12; i++) {
          const x = X(0.05 + 0.082 * i) + (calme ? 0 : Math.sin(temps * 1.2 + i) * 2);
          if (i !== 6) rond(x, Y(bas) + mur * 0.4, petit() ? 5 : 8, blanc);
        }
    }

    // Le bouchon sur la brèche, puis le filet.
    function dessinerBouchon(p, solide) {
      if (!p.breche) return;
      const t = petit() ? 5 : 8,
        n = Math.round(16 * Math.min(1, p.plaquettes * 1.6) * p.colle),
        cede = !solide && fuite() === 2,
        large = X(brecheU[1]) - X(brecheU[0]);
      for (let i = 0; i < n; i++) {
        const rang = i % 2,
          colonne = (i * 5) % 8,
          x = X(brecheU[0]) + (large * (colonne + 0.5 + rang * 0.3)) / 8,
          chute = cede ? (cycle - 3.4) * (6 + ((i * 7) % 5) * 5) : 0;
        if (chute > tube.h * 0.16) continue;
        plaquette(x, Y(bas) + 2 - rang * t * 1.5 + chute, t, p);
      }
      // Sans bouchon, le filet n’a rien à tenir.
      const brins = Math.round(9 * (solide ? 1 : filet() * (bouchon() < 0.45 ? 0.35 : 1)));
      if (brins && !cede)
        tisser(X(milieu), Y(bas), large * 0.68, (petit() ? 11 : 18) * 1.1, brins, 1);
    }
    function dessinerCaillots(p) {
      const lumiere = Y(bas) - Y(haut);
      if (caillot > 0.05) {
        const h = (lumiere * caillot) / 2,
          x = X(0.57),
          l = tube.l * 0.13;
        c.save();
        c.beginPath();
        c.rect(X(0), Y(haut), tube.l, lumiere);
        c.clip();
        const y = Y(bas) - h;
        c.beginPath();
        c.ellipse(x, y, l, h * 1.04, 0, 0, 7);
        c.fillStyle = p.blanc ? '#5a5145' : 'hsl(352 65% 34%)';
        c.fill();
        const t = petit() ? 5 : 8;
        // Des plaquettes dans un caillot blanc, des globules rouges dans l’autre.
        for (let i = 0; i < 26; i++) {
          const a = i * 2.4,
            k = Math.sqrt((i + 0.5) / 26) * 0.9;
          rond(
            x + Math.cos(a) * l * k,
            y + Math.sin(a) * h * k,
            p.blanc ? t : t * 1.15,
            p.blanc ? creme : rouge,
          );
        }
        tisser(x, y, l, h, p.blanc ? 4 : 9, p.blanc ? 0.7 : 1);
        c.restore();
      }
      if (p.micro)
        for (const [i, [u, enHaut]] of [
          [0.1, 0],
          [0.24, 1],
          [0.37, 0],
          [0.72, 1],
          [0.83, 0],
          [0.93, 1],
        ].entries()) {
          const x = X(u),
            t = petit() ? 5 : 8,
            y = enHaut ? Y(haut) + t * 1.6 : Y(bas) - t * 1.6;
          for (let j = 0; j < 7; j++) {
            const a = j * 1.05 + i;
            rond(
              x + (j ? Math.cos(a) * t * 1.7 : 0),
              y + (j ? Math.sin(a) * t * 1.1 : 0),
              t,
              p.micro === 'filets' && j % 2 ? rouge : creme,
            );
          }
          if (p.micro === 'filets') tisser(x, y, t * 3, t * 2.3, 5, 0.8);
        }
    }
    function dessinerGrain(g) {
      const [x, y0] = surChemin(g.chemin, g.d) ?? g.chemin.at(-1),
        y = y0 + (calme ? 0 : Math.sin(g.phase + g.d / 24) * 2),
        t = grain();
      if (g.genre === 'plaquette') {
        plaquette(x, y, t * 0.72);
        if (panne.anticorps === 'plaquettes') anticorps(x, y - t * 0.6, t * 0.8, 0.3);
      } else if (g.genre === 'debris') {
        c.save();
        c.translate(x, y);
        c.rotate(g.phase);
        c.strokeStyle = '#0b1020';
        c.lineWidth = petit() ? 5 : 7;
        c.beginPath();
        c.moveTo(-t * 0.7, 0);
        c.lineTo(t * 0.7, 0);
        c.stroke();
        c.strokeStyle = or;
        c.lineWidth = petit() ? 2.6 : 4;
        c.stroke();
        c.restore();
      } else if (g.coupe && x > X(0.3)) {
        // Schizocyte : le globule a été tranché.
        c.beginPath();
        c.arc(x, y, t * 1.1, g.phase, g.phase + Math.PI);
        c.closePath();
        c.fillStyle = rouge;
        c.fill();
        c.strokeStyle = '#0b1020';
        c.lineWidth = 1.5;
        c.stroke();
      } else {
        rond(x, y, t, g.genre === 'rouge' ? rouge : blanc);
        rond(x, y, t * 0.42, g.genre === 'rouge' ? '#c94a50' : '#7d52b8', null);
      }
    }
    // Le tube au bouchon violet, où l’EDTA colle les plaquettes en amas.
    function dessinerTube() {
      const l = Math.max(46, tube.l * 0.17),
        x = X(0.985) - l,
        y0 = Y(0.41),
        y1 = Y(0.99);
      c.fillStyle = '#0b1020f2';
      c.fillRect(x - 7, y0 - 6, l + 14, y1 - y0 + 10);
      c.beginPath();
      c.roundRect(x + 3, y0 + 8, l - 6, y1 - y0 - 8, [2, 2, l / 2.6, l / 2.6]);
      c.fillStyle = 'hsl(352 50% 24%)';
      c.fill();
      c.strokeStyle = '#dfe6f5';
      c.lineWidth = 2;
      c.stroke();
      c.fillStyle = '#9a6bd6';
      c.beginPath();
      c.roundRect(x, y0, l, (y1 - y0) * 0.13, 5);
      c.fill();
      const t = petit() ? 4.5 : 7;
      for (const [i, [u, v]] of [
        [0.36, 0.34],
        [0.66, 0.54],
        [0.38, 0.74],
      ].entries())
        for (let j = 0; j < 9; j++) {
          const a = j * 0.8 + i;
          rond(
            x + l * u + (j ? Math.cos(a) * t * 1.6 : 0),
            y0 + (y1 - y0) * v + (j ? Math.sin(a) * t * 1.5 : 0),
            t,
            creme,
          );
        }
    }
    function dessiner() {
      if (!tube) return;
      // Pendant que le joueur règle les jauges, le vaisseau reste sain : il ne répond pas à sa place.
      const p = figee ? sain : panne,
        police = petit() ? 12 : 16;
      c.save();
      c.beginPath();
      c.rect(X(0) - 1, Y(0) - 4, tube.l + 2, tube.h + 8);
      c.clip();
      dessinerVaisseau(p);
      dessinerFacteurs(p);
      if (!figee) {
        for (const t of taches) {
          c.globalAlpha = Math.min(1, (t.genre === 'peau' ? 11 : 7) - (temps - t.ne));
          if (t.genre !== 'bosse')
            rond(t.x, t.y, grain() * (t.genre === 'peau' ? 0.5 : 0.8), '#e0364a', null);
          c.globalAlpha = 1;
        }
        dessinerCaillots(p);
        for (const g of grains) dessinerGrain(g);
      }
      dessinerBouchon(p, figee);
      if (!figee && p.anticorps === 'paroi')
        for (let i = 0; i < 7; i++)
          anticorps(X(0.06 + 0.055 * i), Y(bas) - 1, petit() ? 7 : 10, Math.sin(i * 2) * 0.3);
      if (!figee && p.tube) dessinerTube();
      c.restore();

      c.font = `700 ${police}px system-ui`;
      c.textBaseline = 'middle';
      c.lineWidth = 5;
      c.lineJoin = 'round';
      c.strokeStyle = '#0b1020';
      c.fillStyle = '#dfe6f5';
      const ecrire = (texte, u, v, cote = 'left') => {
        c.textAlign = cote;
        c.strokeText(texte, X(u), Y(v));
        c.fillText(texte, X(u), Y(v));
      };
      ecrire('TCA', 0.012, 0.08);
      ecrire('TP', 0.988, 0.08, 'right');
      ecrire('Sang', 0.012, haut - 0.075);
      if (p.debris > 0.3 && !figee) ecrire('D‑dimères', 0.988, haut - 0.075, 'right');
      if (p.plasma) ecrire('Plasma normal', 0.14, 0.32);
    }
    return {
      dessiner,
      placer(t) {
        const h = Math.min(t.h, 390);
        tube = { ...t, y: t.y + (t.h - h) / 2, h };
        this.remplir();
      },
      poser(cas) {
        panne = { ...sain, ...cas?.panne };
        if (!cas || cas.id) this.remplir();
      },
      // Ce qui coulait dans le cas précédent ne doit pas tromper sur le nouveau.
      remplir() {
        grains = [];
        gouttes = [];
        taches = [];
        caillot = panne.caillot;
        flaque = cycle = 0;
        if (tube) for (let i = 0; i < 150; i++) tourner(0.05);
      },
      avancer(dt, options) {
        const reprise = figee && !options.figee;
        figee = options.figee;
        // Dès que la réponse est validée, le vaisseau montre la panne, sans attendre.
        if (reprise) this.remplir();
        const colle = 1 - Math.exp(-dt * 5);
        for (const k of cles) etat[k].v += (etat[k].but - etat[k].v) * colle;
        if (tube) tourner(dt);
      },
    };
  }

  lancerCours({ cle: 'caillot', cours, questions: questionsDuCours, gestes, creerScene });
}
