'use strict';

// Scène du cours « Les nerfs » : à gauche, le fil qui commande (jaune) descend du cerveau à la moelle,
// puis va au visage, au bras et à la jambe ; un marteau teste la boucle du réflexe à la cheville. À
// droite, le corps du patient, vu de face : sa droite est à gauche. Rouge : faible ; bleu : insensible.
// Le déroulé du cours est dans moteur.js.
{
  const entier = ['epaule', 'bras', 'avant', 'main', 'cuisse', 'jambe', 'pied'],
    deuxJambes = ['cuisse', 'jambe', 'pied'];
  const pannes = {
    t8: { coupes: ['t8'], faible: deuxJambes, sourd: { niveau: 0.42 } },
    c5: { coupes: ['c5'], faible: entier.slice(1), sourd: { niveau: 0.04, bras: true } },
    cortex: { coupes: ['cortex'], cote: 'D', faible: entier, sourd: { cote: 'D' }, visage: 'bas' },
  };
  const gestes = [
    {
      nom: 'La boucle du réflexe',
      coup: 'Le marteau étire le muscle, la moelle répond toute seule.',
      consigne: 'Coupe le nerf.',
      curseur: 'Section du nerf',
      bouts: ['Entier', 'Coupé'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const p = x / 100;
        poser({
          panne: {
            coupes: x > 10 ? ['nerf'] : [],
            reste: 1 - p,
            reflexe: -p,
            fonte: Math.max(0, p - 0.6) * 1.75,
            cote: 'G',
            faible: p > 0.6 ? ['jambe', 'pied'] : [],
            sourd: p > 0.6 ? { pied: true, cote: 'G' } : {},
          },
        });
        regler('reflexes', p > 0.6 ? -1 : 0);
        regler('babinski', -1);
        regler('muscle', p > 0.9 ? 0 : -1);
        regler('force', p > 0.6 ? 3 : -1);
        regler('sens', p > 0.6 ? 3 : -1);
        eteindre('visage');
      },
      retenir: 'Au-dessous : réflexe aboli, et le muscle fond en quelques semaines.',
    },
    {
      nom: 'Le frein',
      coup: 'Le cerveau commande, mais il retient aussi la boucle.',
      consigne: 'Coupe la moelle, plus haut.',
      curseur: 'Section de la moelle',
      bouts: ['Entière', 'Coupée'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const p = x / 100,
          coupee = p > 0.5;
        poser({
          panne: {
            ...(coupee ? pannes.t8 : {}),
            coupes: x > 10 ? ['t8'] : [],
            reste: 1 - p,
            reflexe: p,
            orteil: p,
          },
        });
        regler('reflexes', coupee ? 1 : 0);
        regler('babinski', coupee ? 0 : -1);
        regler('muscle', -1);
        regler('force', coupee ? 1 : -1);
        regler('sens', coupee ? 1 : -1);
        eteindre('visage');
      },
      retenir:
        'Au-dessus : réflexes vifs et Babinski. Les premiers jours, ils peuvent être absents.',
    },
    {
      nom: 'Plus c’est haut, plus c’est large',
      coup: 'Le même fil, coupé à trois étages.',
      consigne: 'Remonte la panne.',
      curseur: 'Hauteur de la panne',
      bouts: ['Dos', 'Cerveau'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, poser }) {
        const etage = x < 35 ? 't8' : x < 70 ? 'c5' : 'cortex';
        poser({ panne: { ...pannes[etage], reflexe: 1, orteil: 1 } });
        regler('force', { t8: 1, c5: 2, cortex: 0 }[etage]);
        regler('sens', etage === 'cortex' ? 0 : 1);
        regler('visage', etage === 'cortex' ? 0 : -1);
        regler('reflexes', 1);
        regler('babinski', 0);
        regler('muscle', -1);
      },
      retenir:
        'Deux jambes : le dos. Quatre membres : le cou. Un côté, visage compris : le cerveau.',
    },
    {
      nom: 'Le front',
      coup: 'Les deux moitiés du cerveau commandent chaque côté du front.',
      consigne: 'Descends la panne jusqu’au nerf du visage.',
      curseur: 'Place de la panne',
      bouts: ['Cerveau', 'Nerf'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const nerf = x > 50;
        poser({
          panne: nerf
            ? { coupes: ['facial'], cote: 'D', visage: 'tout' }
            : { ...pannes.cortex, reflexe: 1, orteil: 1 },
        });
        regler('visage', nerf ? 1 : 0);
        regler('force', nerf ? -1 : 0);
        regler('reflexes', nerf ? 0 : 1);
        regler('babinski', nerf ? -1 : 0);
        for (const k of ['sens', 'muscle']) eteindre(k);
      },
      retenir: 'Front qui plisse : cerveau, appeler le 15. Front lisse, œil ouvert : nerf facial.',
    },
    {
      nom: 'Le bout du fil',
      coup: 'Nerf, jonction, muscle : trois pannes voisines.',
      consigne: 'Pousse la panne jusqu’au muscle.',
      curseur: 'Place de la panne',
      bouts: ['Nerf', 'Muscle'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const lieu = x < 35 ? 'nerf' : x < 70 ? 'jonction' : 'muscle';
        poser({
          panne: {
            nerf: {
              coupes: ['bout'],
              reflexe: -1,
              faible: ['pied'],
              sourd: { chaussettes: true },
            },
            jonction: { coupes: ['jonction'], fatigue: true, faible: ['epaule', 'bras', 'cuisse'] },
            muscle: { coupes: ['muscle'], faible: ['epaule', 'bras', 'cuisse'] },
          }[lieu],
        });
        regler('force', { nerf: 4, jonction: 6, muscle: 5 }[lieu]);
        regler('sens', lieu === 'nerf' ? 4 : -1);
        regler('reflexes', lieu === 'nerf' ? -1 : 0);
        regler('babinski', -1);
        for (const k of ['visage', 'muscle']) eteindre(k);
      },
      retenir:
        'Sensibilité intacte, réflexes normaux : jonction ou muscle. Si la force varie : jonction.',
    },
  ];

  // « coupes » : où le fil est coupé ; « reste » : ce qui passe encore (0 à 1) ; « reflexe » : -1 aboli,
  // 0 normal, 1 vif ; « orteil » : il se lève (Babinski) ; « fonte » : part du mollet perdue ;
  // « tressaille » ; « gaine » : gaine des nerfs attaquée ; « fatigue » : la force va et vient ;
  // « cote » : côté atteint du patient, G ou D (rien : les deux) ; « faible », « sourd » : parties
  // faibles, parties insensibles ; « visage » : bas, tout ou paupieres ; « pied » : tombe.
  const sain = {
    coupes: [],
    reste: 0,
    reflexe: 0,
    orteil: 0,
    fonte: 0,
    fonteMain: false,
    tressaille: false,
    gaine: 0,
    fatigue: false,
    cote: null,
    faible: [],
    sourd: {},
    visage: null,
    visageCote: null,
    pied: null,
  };
  const or = '#ffd166',
    bleu = '#6fb7ff',
    rouge = '#ff6f6f',
    creme = '#fff3cf',
    gris = '#5b6480';

  function creerScene({ c, etat, calme }) {
    let tube = null,
      panne = { ...sain },
      figee = false,
      temps = 0,
      coup = 0, // temps écoulé depuis le dernier coup de marteau
      messages = [], // ordres qui descendent
      dus = 0;
    const lisse = { orteil: 0, fonte: 0, reflexe: 0, force: 1 }; // ce qui bouge en douceur
    const vue = (k) => !figee && etat[k].connu; // une conséquence se montre une fois trouvée
    const CYCLE = 2.6;

    // ---------- Géométrie ----------
    // Le corps prend la droite, à hauteur du cadre ; le fil prend le reste.
    let g = null;
    function mesurer() {
      const { x, y, l, h } = tube,
        haut = Math.min(h, l * 0.92),
        large = haut * 0.43,
        y0 = y + (h - haut) / 2,
        cx = x + l - large / 2 - 2,
        gauche = l - large - 10; // largeur du schéma
      const X = (u) => x + gauche * u,
        Y = (v) => y0 + haut * v;
      const moelle = X(0.13),
        mollet = X(0.6);
      g = {
        X,
        Y,
        u: haut / 100, // unité de dessin
        haut,
        cx,
        gauche,
        moelle,
        mollet,
        cerveau: [moelle + haut * 0.02, Y(0.09)],
        pont: [moelle, Y(0.23)],
        c5: Y(0.35),
        t8: Y(0.5),
        corne: [moelle, Y(0.62)],
        bout: Y(0.67),
        // Du bas de la moelle au mollet : la racine descend, puis le nerf traverse.
        nerfJambe: courbe(
          [moelle, Y(0.62)],
          [moelle + gauche * 0.01, Y(0.98)],
          [X(0.32), Y(0.84)],
          [mollet - haut * 0.07, Y(0.7)],
        ),
        // Le nerf fibulaire contourne le genou, puis descend devant la jambe jusqu’au pied.
        nerfPied: courbe(
          [mollet - haut * 0.07, Y(0.64)],
          [mollet + haut * 0.05, Y(0.65)],
          [mollet + haut * 0.035, Y(0.78)],
          [mollet + haut * 0.075, Y(0.91)],
        ),
        nerfBras: [
          [moelle, Y(0.36)],
          [X(0.32), Y(0.38)],
          [X(0.66), Y(0.41)],
        ],
        nerfVisage: [
          [moelle, Y(0.23)],
          [X(0.45), Y(0.2)],
          [cx - haut * 0.13, Y(0.12)],
        ],
      };
    }
    // Une courbe de Bézier, en petits segments.
    function courbe(a, b, d, e) {
      return Array.from({ length: 21 }, (_, i) => {
        const t = i / 20,
          v = 1 - t;
        return [0, 1].map(
          (k) => v ** 3 * a[k] + 3 * v * v * t * b[k] + 3 * v * t * t * d[k] + t ** 3 * e[k],
        );
      });
    }
    const partDe = (chemin, p) => surChemin(chemin, longueur(chemin) * p);
    const longueur = (chemin) =>
      chemin
        .slice(1)
        .reduce((n, [x, y], i) => n + Math.hypot(x - chemin[i][0], y - chemin[i][1]), 0);
    // Chaque coupure : le point où la dessiner, et le bout de fil qui ne reçoit plus rien.
    function lieu(nom) {
      const { nerfJambe, nerfBras, nerfVisage, cerveau, pont, moelle, c5, t8, corne, bout } = g;
      return {
        // Vu de face : le cerveau gauche est à droite de l’image, il commande la droite du corps.
        cortex: () => [cerveau[0] + (panne.cote === 'G' ? -1 : 1) * g.u * 5.6, cerveau[1]],
        pont: () => pont,
        // Le noyau du nerf facial seul : les fils du corps, à côté, passent encore.
        noyau: () => [moelle + g.u * 4.4, pont[1]],
        c5: () => [moelle, c5],
        c7: () => [moelle, g.Y(0.42)],
        cavite: () => [moelle, g.Y(0.4)],
        t8: () => [moelle, t8],
        hemi: () => [moelle - g.u * 1.6, t8],
        voie: () => [moelle, g.Y(0.42)],
        corne: () => corne,
        cone: () => [moelle, bout],
        queue: () => partDe(nerfJambe, 0.26),
        racine: () => partDe(nerfJambe, 0.26),
        racineBras: () => partDe(nerfBras, 0.18),
        l5: () => [moelle - g.u * 2.9, g.Y(0.8)],
        nerf: () => partDe(nerfJambe, 0.66),
        fibulaire: () => partDe(g.nerfPied, 0.42),
        bout: () => partDe(nerfJambe, 0.9),
        jonction: () => nerfJambe.at(-1),
        muscle: () => [g.mollet, g.Y(0.73)],
        poignet: () => partDe(nerfBras, 0.8),
        facial: () => partDe(nerfVisage, 0.4),
      }[nom]();
    }
    const coupe = (...noms) => noms.some((nom) => panne.coupes.includes(nom));
    const surJambe = { queue: 0.26, racine: 0.26, nerf: 0.66 };
    // Ce qui arrête un ordre du cerveau, étage par étage.
    const passeHaut = () => !coupe('cortex', 'pont', 'c5', 'c7', 'cavite', 't8', 'voie');
    function lancerOrdre() {
      const vers = ['nerfJambe', 'nerfBras', 'nerfVisage'][Math.floor(Math.random() * 3)],
        { cerveau, moelle } = g,
        arrivee = g[vers],
        etages = {
          nerfVisage: ['cortex', 'pont', 'noyau'],
          nerfBras: ['cortex', 'pont', 'c5'],
          nerfJambe: ['cortex', 'pont', 'c5', 'c7', 'cavite', 'voie', 't8', 'hemi', 'cone'],
        }[vers],
        barre = etages.find((nom) => coupe(nom));
      let chemin = [cerveau, [moelle, g.Y(0.18)], ...arrivee];
      if (barre) {
        const [, y] = lieu(barre);
        chemin = barre === 'cortex' ? null : [cerveau, [moelle, g.Y(0.18)], [moelle, y - g.u * 3]];
      } else {
        const local = {
          nerfVisage: [['facial', 0.4]],
          nerfBras: [
            ['racineBras', 0.18],
            ['poignet', 0.8],
          ],
          nerfJambe: Object.entries(surJambe),
        }[vers].find(([nom]) => coupe(nom));
        if (local) {
          const fin = longueur(arrivee) * (local[1] - 0.03);
          chemin = [cerveau, [moelle, g.Y(0.18)], ...couper(arrivee, fin)];
        }
      }
      if (chemin)
        messages.push({ chemin, d: 0, perdu: panne.gaine && Math.random() < panne.gaine });
    }
    // Le début d’un chemin, jusqu’à la distance d.
    function couper(chemin, d) {
      const debut = [chemin[0]];
      for (let i = 1; i < chemin.length; i++) {
        const long = longueur(chemin.slice(0, i + 1));
        if (long >= d) return [...debut, surChemin(chemin, d)];
        debut.push(chemin[i]);
      }
      return debut;
    }

    function tourner(dt) {
      temps += dt;
      coup = (coup + dt) % CYCLE;
      const colle = 1 - Math.exp(-dt * 5);
      const but = {
        orteil: vue('babinski') ? panne.orteil : 0,
        fonte: vue('muscle') ? panne.fonte : 0,
        reflexe: vue('reflexes') ? panne.reflexe : 0,
        force: panne.fatigue ? 0.5 + 0.5 * Math.cos(temps * 1.1) : 1,
      };
      for (const k in lisse) lisse[k] += (but[k] - lisse[k]) * colle;
      dus += dt * (figee ? 0 : 1.7);
      if (dus > 1) {
        dus--;
        lancerOrdre();
      }
      const pas = g.haut * 0.75 * dt;
      for (const m of messages) m.d += pas;
      messages = messages.filter(
        (m) => surChemin(m.chemin, m.d) && !(m.perdu && m.d > longueur(m.chemin) * 0.7),
      );
    }

    // ---------- Dessin ----------
    function ligne(points, couleur, epaisseur, tirets = []) {
      c.strokeStyle = couleur;
      c.lineWidth = epaisseur;
      c.setLineDash(tirets);
      c.beginPath();
      points.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y)));
      c.stroke();
      c.setLineDash([]);
    }
    function rond(x, y, r, fond, bord) {
      c.beginPath();
      c.arc(x, y, r, 0, 7);
      c.fillStyle = fond;
      c.fill();
      if (!bord) return;
      c.strokeStyle = bord;
      c.lineWidth = 1.5;
      c.stroke();
    }
    function etiquette(texte, x, y, align = 'left') {
      c.font = `700 ${Math.max(11, Math.min(14, g.u * 4.4))}px system-ui, sans-serif`;
      c.textAlign = align;
      c.textBaseline = 'middle';
      c.lineWidth = 4;
      c.strokeStyle = '#0b1020';
      c.strokeText(texte, x, y);
      c.fillStyle = '#e4eaf7';
      c.fillText(texte, x, y);
    }
    // Une coupure : le fil manque, une croix rouge le dit.
    function croix([x, y]) {
      const r = Math.max(7, g.u * 3.6);
      rond(x, y, r, '#2a0d16', rouge);
      c.lineWidth = Math.max(2, r * 0.28);
      c.strokeStyle = rouge;
      c.beginPath();
      c.moveTo(x - r * 0.42, y - r * 0.42);
      c.lineTo(x + r * 0.42, y + r * 0.42);
      c.moveTo(x + r * 0.42, y - r * 0.42);
      c.lineTo(x - r * 0.42, y + r * 0.42);
      c.stroke();
    }

    function systeme() {
      const { u, cerveau, pont, moelle, bout, Y, nerfJambe, nerfBras, nerfVisage } = g,
        large = u * 7;
      // Le cerveau : deux moitiés, le tronc cérébral, puis la moelle dans son étui.
      c.fillStyle = '#4a3f78';
      c.strokeStyle = '#a99be6';
      c.lineWidth = 2;
      for (const s of [-1, 1]) {
        c.beginPath();
        c.ellipse(cerveau[0] + s * u * 5.6, cerveau[1], u * 6.6, u * 8, 0, 0, 7);
        c.fill();
        c.stroke();
      }
      c.beginPath();
      c.roundRect(moelle - large * 0.72, Y(0.17), large * 1.44, u * 11, u * 3);
      c.fill();
      c.stroke();
      c.fillStyle = '#2b2550';
      c.beginPath();
      c.roundRect(moelle - large / 2, Y(0.28), large, bout - Y(0.28), [0, 0, u * 3.4, u * 3.4]);
      c.fill();
      c.stroke();
      if (coupe('cavite')) {
        c.fillStyle = '#0b1020';
        c.beginPath();
        c.ellipse(moelle, Y(0.4), u * 2, u * 6.5, 0, 0, 7);
        c.fill();
        c.strokeStyle = bleu;
        c.stroke();
      }
      // Les fils : jaune, la commande. Coupé, il est éteint au-delà.
      const trait = Math.max(2, u * 1.3),
        etages = [
          ['cortex', cerveau[1]],
          ['pont', pont[1]],
          ['c5', g.c5],
          ['c7', Y(0.42)],
          ['voie', Y(0.42)],
          ['t8', g.t8],
          ['cone', bout],
        ],
        bas = etages.find(([nom]) => coupe(nom))?.[1] ?? Infinity;
      const vif = (y) => (y < bas ? or : gris);
      ligne(nerfVisage, coupe('cortex') ? gris : or, trait);
      if (coupe('facial'))
        ligne([lieu('facial'), partDe(nerfVisage, 0.7), nerfVisage.at(-1)], gris, trait);
      if (coupe('pont', 'noyau')) ligne(nerfVisage, gris, trait);
      ligne(nerfBras, vif(g.c5 - 1), trait);
      for (const nom of ['racineBras', 'poignet'])
        if (coupe(nom)) ligne([lieu(nom), nerfBras.at(-1)], gris, trait);
      // La queue de cheval : plusieurs racines descendent sous la moelle.
      for (const d of [-2.6, -1.3, 1.3, 2.6])
        ligne(
          [
            [moelle + d * u * 0.7, bout - u],
            [moelle + d * u * 1.1, Y(0.9)],
          ],
          coupe('queue') ? gris : '#8f7c3a',
          Math.max(1, u * 0.6),
        );
      ligne(
        [
          [moelle, cerveau[1]],
          [moelle, Math.min(bas, g.corne[1])],
        ],
        or,
        trait,
      );
      if (bas < g.corne[1]) ligne([[moelle, bas], g.corne], gris, trait, [3, 4]);
      // De la moelle au mollet, la boucle est entière tant qu’elle n’est pas coupée elle-même.
      const local = Object.keys(surJambe).find((nom) => coupe(nom)),
        apres = (p) =>
          Array.from({ length: 12 }, (_, i) => partDe(nerfJambe, p + ((1 - p) * i) / 11.01));
      ligne(nerfJambe, creme, trait * 1.5);
      if (local) {
        c.globalAlpha = 1 - panne.reste;
        ligne(apres(surJambe[local]), gris, trait * 1.5);
        c.globalAlpha = 1;
      }
      if (coupe('bout')) {
        ligne(apres(0.72), '#0b1020', trait * 1.6);
        ligne(apres(0.72), gris, trait, [2, 5]);
      }
      if (coupe('corne')) ligne(nerfJambe, '#a88f4d', trait * 1.5, [5, 4]);
      // La gaine : des perles claires le long des nerfs, qui manquent quand elle est attaquée.
      for (const [chemin, n] of [
        [nerfJambe, 9],
        [nerfBras, 6],
      ])
        for (let i = 1; i <= n; i++) {
          const [x, y] = partDe(chemin, i / (n + 1)),
            partie = panne.gaine && (i * 7) % 10 < panne.gaine * 9;
          if (chemin === nerfJambe && coupe('bout') && i > 6) continue;
          rond(
            x,
            y,
            Math.max(2.2, u * 1.35),
            partie ? '#0b1020' : '#cfd6ea',
            partie ? rouge : null,
          );
        }
      // La corne : le relais de la boucle. Sans frein, il s’emballe.
      const [hx, hy] = g.corne,
        feu = Math.max(0, lisse.reflexe);
      if (feu > 0.1 && !calme) {
        c.globalAlpha = feu * (0.35 + 0.2 * Math.sin(temps * 9));
        rond(hx, hy, u * 6.5, rouge);
        c.globalAlpha = 1;
      }
      rond(hx, hy, u * 2.7, coupe('corne') ? gris : or, '#0b1020');
    }

    // La jambe témoin, de profil : mollet, talon, pied, gros orteil, et le marteau sur l’achilléen.
    function jambe() {
      const { u, mollet: x, Y } = g,
        rot = mouvement(),
        ventre = u * (7.2 - 4.4 * lisse.fonte),
        secoue =
          panne.tressaille && vue('muscle') && !calme
            ? Math.sin(temps * 38) * u * 0.7 * bouffee()
            : 0;
      const flamme = coupe('muscle'),
        cy = Y(0.89);
      const mollet = new Path2D();
      mollet.moveTo(x - u * 4.6, Y(0.55));
      mollet.quadraticCurveTo(x, Y(0.52), x + u * 5, Y(0.55));
      mollet.bezierCurveTo(x + u * 6, Y(0.68), x + u * 4, Y(0.78), x + u * 3.4, cy + u);
      mollet.lineTo(x - u * 3.6, cy + u);
      mollet.bezierCurveTo(
        x - ventre - secoue,
        Y(0.78),
        x - ventre - u * 4 + secoue,
        Y(0.66),
        x - u * 4.6,
        Y(0.55),
      );
      const pied = new Path2D();
      pied.moveTo(-u * 3.4, -u * 3);
      pied.quadraticCurveTo(-u * 6.4, u * 5, -u * 2, u * 6);
      pied.lineTo(u * 14.5, u * 6);
      pied.quadraticCurveTo(u * 16.5, u * 2.4, u * 12, u * 1.4);
      pied.quadraticCurveTo(u * 6, u * 0.2, u * 3.4, -u * 5);
      const orteil = new Path2D();
      orteil.ellipse(u * 3, 0, u * 4.2, u * 2.3, 0, 0, 7);
      // Le contour d’abord, puis la peau : la cheville n’a pas de couture.
      for (const contour of [true, false]) {
        const peindre = (forme, couleur, bord = '#b9acf0') => {
          c.fillStyle = couleur;
          c.strokeStyle = bord;
          c.lineWidth = 3.6;
          if (contour) c.stroke(forme);
          else c.fill(forme);
        };
        c.save();
        c.translate(x, cy);
        c.rotate(rot);
        peindre(pied, '#6b5ca8');
        // Le gros orteil, qui s’étend quand rien ne le retient.
        c.translate(u * 14, u * 4);
        c.rotate(-1.15 * lisse.orteil * (0.75 + 0.25 * Math.sin(temps * 1.6)));
        peindre(orteil, lisse.orteil > 0.5 ? or : '#6b5ca8');
        c.restore();
        // Le mollet s’amincit quand il perd son nerf.
        peindre(mollet, flamme ? '#a8485e' : '#6b5ca8', flamme ? rouge : undefined);
      }
      // Le nerf fibulaire, qui relève le pied, passe devant la jambe.
      const mort = coupe('fibulaire', 'l5', 'nerf', 'queue');
      c.globalAlpha = mort ? 1 : 0.55;
      ligne(g.nerfPied, mort ? gris : creme, Math.max(1.5, u * 0.9));
      c.globalAlpha = 1;
      marteau();
    }
    const bouffee = () => (Math.sin(temps * 2.1) > 0.2 ? 1 : 0.1);
    // L’angle du pied après le coup : plus la boucle est libre, plus il part, et plus il rebondit.
    function mouvement() {
      const t = coup - 1.05,
        chute = panne.pied === 'tombe' && vue('force') ? 0.42 : 0;
      if (t < 0 || !vueReflexe()) return chute;
      const f = lisse.reflexe;
      if (f <= 0) return chute + 0.3 * (1 + f) * Math.sin(Math.min(1, t / 0.4) * Math.PI);
      return (
        chute +
        (0.3 + 0.35 * f) * Math.exp(-t * (3 - 1.6 * f)) * Math.abs(Math.sin(t * (7 + 2 * f)))
      );
    }
    // Le marteau ne frappe que si le réflexe est connu, sinon il donnerait la réponse, ou une fausse.
    const vueReflexe = () => vue('reflexes');
    function marteau() {
      const { u, mollet: x, Y } = g;
      const actif = vueReflexe(),
        frappe = Math.min(1, coup / 0.35),
        angle = !actif
          ? -0.9
          : coup < 0.35
            ? -0.9 * (1 - frappe ** 3)
            : -0.9 * Math.min(1, (coup - 0.35) / 1.2),
        px = x - u * 17,
        py = Y(0.99);
      c.save();
      c.translate(px, py);
      c.rotate(angle + 0.75);
      c.strokeStyle = '#cfd6ea';
      c.lineWidth = Math.max(2, u * 1.3);
      c.beginPath();
      c.moveTo(0, 0);
      c.lineTo(0, -u * 15);
      c.stroke();
      c.fillStyle = '#e2705f';
      c.beginPath();
      c.roundRect(-u * 4, -u * 18, u * 8, u * 4.4, u * 1.6);
      c.fill();
      c.restore();
      if (!actif) return;
      // Le message remonte (bleu), la moelle répond (jaune).
      const chemin = g.nerfJambe,
        aller = (coup - 0.35) / 0.35,
        retour = (coup - 0.7) / 0.35,
        bloque = vue('reflexes') && panne.reflexe < 0,
        point = (p, couleur) => {
          const [a, b] = partDe(chemin, p) ?? chemin.at(-1);
          rond(a, b, Math.max(3, g.u * 1.9), couleur, '#0b1020');
        };
      // Où il se perd : à la coupure ; dans une moelle sidérée, il arrive mais rien ne repart ; à la
      // jonction, l’ordre revient mais le muscle ne l’entend pas.
      const mur = coupe('queue', 'racine')
        ? 0.3
        : coupe('nerf')
          ? 0.7
          : coupe('bout')
            ? 0.88
            : panne.gaine
              ? 0.45
              : 0;
      if (aller > 0 && aller < 1) {
        const p = 1 - aller;
        if (!bloque || p > mur) point(p, bleu);
      } else if (retour > 0 && retour < 1 && (!bloque || coupe('jonction'))) point(retour, or);
    }

    // Une petite main au bout du nerf du bras.
    function mainTemoin() {
      const { u } = g,
        [x, y] = g.nerfBras.at(-1),
        bleus = vue('sens') && panne.sourd.main;
      c.save();
      c.translate(x + u * 1, y);
      c.lineCap = 'round';
      const doigts = [
        [2, -6.5, 6, -9.5], // pouce
        [8, -4, 15.5, -5.5],
        [8.6, -1.4, 17, -1.8],
        [8.4, 1.2, 16, 1.8],
        [7.6, 3.6, 13.5, 5.2],
      ];
      doigts.forEach(([a, b, d, e], i) => {
        const touche = bleus && i < 3;
        for (const [couleur, l] of [
          ['#b9acf0', 3.6],
          [touche ? bleu : '#6b5ca8', 2.6],
        ]) {
          c.strokeStyle = couleur;
          c.lineWidth = u * l;
          c.beginPath();
          c.moveTo(a * u, b * u);
          c.lineTo(d * u, e * u);
          c.stroke();
        }
      });
      c.fillStyle = '#6b5ca8';
      c.strokeStyle = '#b9acf0';
      c.lineWidth = 1.5;
      c.beginPath();
      c.roundRect(-u * 1.5, -u * 5.4, u * 10.5, u * 11, u * 3);
      c.fill();
      c.stroke();
      // Le relief du pouce, creusé quand le nerf médian souffre depuis longtemps.
      const creux = panne.fonteMain && vue('muscle');
      c.beginPath();
      c.ellipse(u * 2.6, -u * 2.6, u * 3, u * (creux ? 1 : 2.3), 0.3, 0, 7);
      c.fillStyle = creux ? '#2b2550' : '#8b7bcf';
      c.fill();
      c.restore();
    }

    // ---------- Le corps, de face ----------
    // Chaque partie : une ligne et son épaisseur, en centièmes de la hauteur ; s vaut -1 pour la droite
    // du patient, à gauche de l’image.
    const membres = {
      epaule: [9, 31, 12.5, 34, 7],
      bras: [13, 34, 15.5, 44, 5.4],
      avant: [15.8, 45, 17, 54.5, 4.6],
      main: [17.2, 57, 17.4, 58.5, 5.2],
      cuisse: [5, 60, 5.6, 73, 7.6],
      jambe: [5.7, 75, 5.9, 89, 5.8],
      pied: [6.2, 93.5, 9, 95, 5],
    };
    const cotes = { D: -1, G: 1 };
    function traits(liste, cote) {
      // « main » : les deux côtés ou celui de la panne ; « mainG » : la gauche seulement.
      return liste.flatMap((nom) =>
        /[GD]$/.test(nom)
          ? [[nom.slice(0, -1), cotes[nom.at(-1)]]]
          : (cote ? [cote] : ['G', 'D']).map((x) => [nom, cotes[x]]),
      );
    }
    function membre(nom, s, couleur, gros = 0) {
      const { u, cx, Y } = g,
        [x1, y1, x2, y2, r] = membres[nom];
      c.strokeStyle = couleur;
      c.lineWidth = (r + gros) * u;
      c.lineCap = 'round';
      c.beginPath();
      c.moveTo(cx + s * x1 * u, Y(y1 / 100));
      c.lineTo(cx + s * x2 * u, Y(y2 / 100));
      c.stroke();
    }
    function tronc(couleur) {
      const { u, cx, Y } = g;
      c.fillStyle = couleur;
      c.beginPath();
      c.moveTo(cx - u * 10, Y(0.285));
      c.quadraticCurveTo(cx, Y(0.262), cx + u * 10, Y(0.285));
      c.quadraticCurveTo(cx + u * 9, Y(0.44), cx + u * 9, Y(0.6));
      c.quadraticCurveTo(cx, Y(0.64), cx - u * 9, Y(0.6));
      c.quadraticCurveTo(cx - u * 9, Y(0.44), cx - u * 10, Y(0.285));
      c.fill();
    }
    const tous = Object.keys(membres);
    function corps() {
      const { u, cx, Y } = g,
        peau = '#54498a',
        bord = '#a99be6';
      for (const s of [-1, 1]) for (const nom of tous) membre(nom, s, bord, 1);
      c.save();
      c.translate(cx, 0);
      c.scale(1.05, 1);
      c.translate(-cx, 0);
      tronc(bord);
      c.restore();
      for (const s of [-1, 1]) for (const nom of tous) membre(nom, s, peau);
      tronc(peau);
      // La SLA ne demande pas la carte de la faiblesse : elle se montre avec la fonte.
      if (vue('force') || (panne.tressaille && vue('muscle'))) {
        c.globalAlpha = panne.fatigue ? 0.15 + 0.85 * (1 - lisse.force) : 1;
        for (const [nom, s] of traits(panne.faible, panne.cote)) membre(nom, s, '#d9485c');
        c.globalAlpha = 1;
      }
      if (vue('sens')) insensible();
      tete(cx, Y(0.125), u * 11.5, peau, bord);
    }
    // Des hachures bleues sur ce qui ne sent plus.
    function insensible() {
      const { u, cx, Y } = g,
        { niveau, cote, selle, bande, dos, chaussettes, pelerine, bras, main, pied } = panne.sourd,
        zones = new Path2D(),
        droite = cx + (cote === 'D' ? -1 : 1) * u * 6;
      const cadre = (x, y, l, h) => zones.rect(cx + x * u, Y(y / 100), l * u, h * u),
        demi = (y, h) => (cote ? cadre(cote === 'D' ? -24 : 0, y, 24, h) : cadre(-24, y, 48, h));
      if (niveau !== undefined) {
        const y = 27 + niveau * 36;
        if (bras || cote) demi(y, 100 - y);
        else {
          cadre(-11.5, y, 23, 100 - y);
        }
      } else if (selle) cadre(-6, 57.5, 12, 7);
      else if (bande) zones.rect(droite, Y(0.66), u * 5 * (cote === 'D' ? -1 : 1), u * 34);
      else if (dos) zones.rect(droite, Y(0.8), u * 9 * (cote === 'D' ? -1 : 1), u * 20);
      else if (pied) demi(86, 14);
      else if (chaussettes) {
        cadre(-24, 78, 48, 22);
      } else if (pelerine) {
        cadre(-11, 26, 22, 15);
        for (const x of [-24, 11]) cadre(x, 26, 13, 36);
      } else if (main) demi(54, 8);
      else if (cote) demi(26, 74);
      else return;
      c.save();
      c.clip(zones);
      // Les hachures ne doivent couvrir que le corps : un second pochoir, membre par membre.
      const calque = new Path2D();
      const capsule = (x1, y1, x2, y2, r) => {
        const a = Math.atan2(y2 - y1, x2 - x1);
        calque.moveTo(x1 + r * Math.cos(a + Math.PI / 2), y1 + r * Math.sin(a + Math.PI / 2));
        calque.arc(x1, y1, r, a + Math.PI / 2, a - Math.PI / 2);
        calque.arc(x2, y2, r, a - Math.PI / 2, a + Math.PI / 2);
        calque.closePath();
      };
      for (const s of [-1, 1])
        for (const nom of tous) {
          // Un niveau du tronc ne touche pas les bras, sortis plus haut.
          if (niveau !== undefined && !bras && /epaule|bras|avant|main/.test(nom)) continue;
          if (selle && nom !== 'cuisse') continue;
          if (main && nom !== 'main') continue;
          const [x1, y1, x2, y2, r] = membres[nom];
          capsule(cx + s * x1 * u, Y(y1 / 100), cx + s * x2 * u, Y(y2 / 100), (r / 2) * u);
        }
      if (!main) calque.rect(cx - u * 9.4, Y(0.28), u * 18.8, u * 33);
      c.clip(calque);
      c.strokeStyle = bleu;
      c.lineWidth = Math.max(1.6, u * 0.9);
      c.beginPath();
      const pas = Math.max(4.5, u * 2.6);
      for (let x = cx - u * 125; x < cx + u * 30; x += pas) {
        c.moveTo(x, Y(1));
        c.lineTo(x + g.haut * 0.8, Y(0.2));
      }
      c.stroke();
      c.restore();
      if (niveau !== undefined) {
        const y = Y((27 + niveau * 36) / 100),
          a = cote === 'G' ? 0 : -11,
          b = cote === 'D' ? 0 : 11;
        ligne(
          [
            [cx + a * u, y],
            [cx + b * u, y],
          ],
          bleu,
          Math.max(2, u * 1.2),
        );
      }
    }
    // Le visage : rides, yeux, bouche. Un clignement régulier trahit l’œil qui ne ferme plus.
    function tete(x, y, r, peau, bord) {
      rond(x, y, r, peau, bord);
      const genre = vue('visage') || panne.visage === 'paupieres' ? panne.visage : null,
        malade = cotes[panne.visageCote ?? panne.cote ?? 'G'],
        cligne = vue('visage') && temps % 3.4 < 0.7,
        paupieres = genre === 'paupieres' && !figee ? 0.35 + 0.4 * (1 - lisse.force) : 0;
      c.lineCap = 'round';
      c.strokeStyle = creme;
      c.lineWidth = Math.max(1.4, r * 0.09);
      for (const s of [-1, 1]) {
        const pris = genre === 'tout' && s === malade,
          ex = x + s * r * 0.4,
          ey = y - r * 0.08;
        // Le front se plisse : deux rides, sauf si le nerf est coupé.
        if (!pris)
          for (const d of [0.5, 0.68]) {
            c.beginPath();
            c.moveTo(ex - r * 0.2, y - r * d);
            c.quadraticCurveTo(ex, y - r * (d + 0.08), ex + r * 0.2, y - r * d);
            c.stroke();
          }
        if (cligne && !pris) {
          c.beginPath();
          c.moveTo(ex - r * 0.17, ey);
          c.lineTo(ex + r * 0.17, ey);
          c.stroke();
          continue;
        }
        const o = r * (pris ? 0.23 : 0.18);
        rond(ex, ey, o, '#fff');
        // Charles Bell : en voulant fermer, l’œil atteint file vers le haut.
        rond(ex, ey - (pris && cligne ? o * 0.62 : 0), o * 0.52, '#151a33');
        if (paupieres) {
          c.save();
          c.beginPath();
          c.arc(ex, ey, o * 1.15, 0, 7);
          c.clip();
          c.fillStyle = peau;
          c.fillRect(ex - o * 1.2, ey - o * 1.2, o * 2.4, o * 2.4 * paupieres);
          c.restore();
          c.beginPath();
          c.moveTo(ex - o, ey - o * 1.2 + o * 2.4 * paupieres);
          c.lineTo(ex + o, ey - o * 1.2 + o * 2.4 * paupieres);
          c.stroke();
        }
      }
      // La bouche, tirée du côté sain.
      const by = y + r * 0.48,
        tire = genre === 'tout' || genre === 'bas' ? malade : 0;
      c.strokeStyle = tire ? rouge : creme;
      c.lineWidth = Math.max(1.8, r * 0.12);
      c.beginPath();
      if (tire) {
        c.moveTo(x + tire * r * 0.38, by + r * 0.2);
        c.quadraticCurveTo(x, by + r * 0.08, x - tire * r * 0.42, by - r * 0.16);
      } else {
        c.moveTo(x - r * 0.36, by);
        c.quadraticCurveTo(x, by + r * 0.22, x + r * 0.36, by);
      }
      c.stroke();
    }

    function dessiner() {
      if (!tube?.l) return;
      c.lineJoin = 'round';
      c.lineCap = 'round';
      systeme();
      mainTemoin();
      jambe();
      corps();
      for (const m of messages) {
        const [x, y] = surChemin(m.chemin, m.d) ?? m.chemin.at(-1);
        rond(x, y, Math.max(2.6, g.u * 1.6), or, '#0b1020');
      }
      for (const nom of panne.coupes) if (nom !== 'cavite') croix(lieu(nom));
      const { X, Y, u } = g;
      etiquette('Cerveau', g.cerveau[0] + u * 14, Y(0.05));
      etiquette('Moelle', g.moelle + u * 6, Y(0.555));
    }

    return {
      placer(place) {
        tube = place;
        if (tube.l) mesurer();
      },
      poser(cas) {
        panne = { ...sain, ...cas?.panne };
        if (panne.coupes.length) messages = messages.filter(() => passeHaut());
      },
      avancer(dt, contexte) {
        if (!g) return;
        figee = contexte.figee;
        tourner(calme ? dt * 0.5 : dt);
      },
      dessiner,
    };
  }

  lancerCours({ cle: 'nerfs', cours, questions: questionsDuCours, gestes, creerScene });
}
