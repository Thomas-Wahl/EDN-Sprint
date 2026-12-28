'use strict';

// Générateur d’ECG. Un cœur simulé bat sans fin ; chaque onde est un vecteur dans l’espace, et les
// dérivations ne font que regarder ce vecteur sous des angles différents. Rien n’est dessiné à la
// main : l’axe, le miroir et la progression de R découlent du calcul.
//
//   const coeur = ECG.creer(['fibrillation', 'blocGauche'], { fc: 110 }, 42); // graine : même tracé
//   coeur.etendre(10); // calcule les ondes jusqu’à dix secondes
//   coeur.valeur('D2', 3.2); // en millivolts
//   coeur.ondes; // [{ genre, battement, origine, debut, fin }, …], en secondes, dans l’ordre
//   coeur.mesures(); // fréquence, PR, QRS, QT, QTc, axe : les valeurs exactes, pas une lecture
//   coeur.regler({ fc: 60 }); // change un réglage en marche, à partir du battement suivant
//   ECG.tracer('sinusal', { bruit: 0.02 }, 7); // les douze dérivations d’un coup, échantillonnées
//
// Un type n’est qu’un lot de réglages ; plusieurs types s’additionnent, le dernier l’emporte.
// Oreillettes, nœud, branches et foyers se règlent à part, comme dans le cœur.
//
// Repère : x vers la gauche du patient, y vers les pieds, z vers l’avant. Les dérivations des
// membres suivent le triangle d’Einthoven ; les précordiales, la matrice de Dower (Dower et al.,
// 1980), rapportée à l’amplitude de D1.
const ECG = (() => {
  // ---------- Dérivations ----------
  const pied = Math.sqrt(3) / 2;
  const projections = {
    D1: [1, 0, 0],
    D2: [0.5, pied, 0],
    D3: [-0.5, pied, 0],
    aVR: [-0.75, -pied / 2, 0],
    aVL: [0.75, -pied / 2, 0],
    aVF: [0, pied, 0],
    V1: [-0.77, 0.15, 0.92],
    V2: [0.07, 0.16, 1.39],
    V3: [1.32, 0.1, 1.28],
    V4: [1.82, 0.13, 0.6],
    V5: [1.69, 0.13, 0.09],
    V6: [1.25, 0.08, -0.23],
  };
  const derivations = Object.keys(projections);
  // Le quatrième nombre d’un vecteur est sa part gauche-droite vue du thorax : quand l’axe tourne
  // dans le plan des membres, les précordiales changent bien moins.
  const projeter = (nom, [x, y, z, h]) => {
    const [a, b, d] = projections[nom];
    return a * (nom[0] === 'V' ? h : x) + b * y + d * z;
  };

  // ---------- Réglages ----------
  const repos = {
    oreillettes: 'sinus', // ou 'fibrillation', 'flutter', 'muettes'
    fc: 75, // ce que donne le nœud sinusal ; dans la fibrillation, ce que laisse passer le nœud
    respiration: 0.02, // variation de la fréquence sinusale
    pause: null, // { apres: battements, duree: secondes } : le nœud sinusal s’arrête
    p: 1, // amplitude de P
    dureeP: 0.1,
    noeud: 'passe', // ou 'wenckebach', 'bloque' (une onde sur « rapport »), 'coupe' (aucune)
    rapport: 4, // une onde P sur quatre est bloquée ; dans le flutter, un QRS toutes les n ondes F
    pr: 0.16,
    kent: false, // faisceau accessoire : PR court et onde delta
    branche: '', // ou 'droite', 'gauche', 'alternante' (chacune son tour)
    hemibloc: '', // ou 'anterieur', 'posterieur'
    qrs: 0.09,
    axe: 50, // en degrés
    qtc: 0.41, // en secondes
    st: [0, 0, 0], // décalage de ST, en millivolts, vecteur (gauche, pieds, avant)
    t: 1, // amplitude de T
    pointue: 0, // 1 : ondes T étroites, amples et symétriques
    u: 0, // onde U, en millivolts
    // { fc, origine, qrs, retro } : il commande dès qu’il va plus vite que ce qui arrive. « origine » :
    // 'noeud', ou un ventricule ; « retro » : retard de l’onde P rétrograde, en secondes.
    foyer: null,
    capture: 0, // part des ondes P qui passent entre deux battements d’une tachycardie ventriculaire
    esv: 0, // une extrasystole ventriculaire tous les n battements
    origineEsv: 'droit',
    bruit: 0, // en millivolts
    derive: 0, // ondulation de la ligne de base, en millivolts
  };
  const types = {
    sinusal: {},
    tachycardieSinusale: { fc: 125, pr: 0.14 },
    bradycardieSinusale: { fc: 45 },
    pauseSinusale: { fc: 62, pause: { apres: 3, duree: 2.7 } },
    fibrillation: { oreillettes: 'fibrillation', fc: 125 },
    flutter: { oreillettes: 'flutter', rapport: 2, t: 0.6 },
    // Le circuit tourne dans le nœud : les oreillettes s’allument en même temps que les ventricules.
    jonctionnelle: { oreillettes: 'muettes', foyer: { fc: 185, origine: 'noeud', retro: 0.05 } },
    // Il descend par le nœud et remonte par le faisceau accessoire.
    orthodromique: { oreillettes: 'muettes', foyer: { fc: 190, origine: 'noeud', retro: 0.12 } },
    tachycardieVentriculaire: { fc: 82, foyer: { fc: 170, origine: 'gauche', qrs: 0.16 } },
    extrasystoleVentriculaire: { fc: 72, esv: 3 },
    bav1: { pr: 0.28 },
    wenckebach: { noeud: 'wenckebach', rapport: 4, pr: 0.2 },
    mobitz2: { noeud: 'bloque', rapport: 3, branche: 'droite' },
    // Bloc dans le nœud : le secours part juste dessous et prend les branches.
    blocCompletHaut: { noeud: 'coupe', fc: 84, foyer: { fc: 46, origine: 'noeud' } },
    // Bloc sous le nœud : le secours part d’un ventricule.
    blocCompletBas: { noeud: 'coupe', fc: 84, foyer: { fc: 32, origine: 'gauche' } },
    blocDroit: { branche: 'droite' },
    blocGauche: { branche: 'gauche', axe: 15 },
    hemiblocAnterieur: { hemibloc: 'anterieur', axe: -55, qrs: 0.1 },
    hemiblocPosterieur: { hemibloc: 'posterieur', axe: 115, qrs: 0.1 },
    wolffParkinsonWhite: { kent: true },
    // Les ondes P ont disparu, le courant traîne dans tous les ventricules.
    hyperkaliemie: { fc: 46, p: 0, qrs: 0.17, pointue: 1 },
    hyperkaliemieDebutante: { pointue: 1 },
    hypokaliemie: { t: 0.25, u: 0.16, st: [-0.05, -0.05, -0.05] },
    qtLong: { qtc: 0.52 },
  };
  const reunir = (noms, reglages) =>
    Object.assign({}, repos, ...[noms].flat().map((n) => types[n]), reglages);

  // ---------- Formes ----------
  // Une bosse : nulle hors de [centre - avant, centre + apres], donc un début et une fin exacts.
  // « allure » : 'ronde', 'molle' (elle monte en douceur, comme T) ou 'dent' (dent de scie).
  const bosse = (centre, avant, apres, vecteur, allure = 'ronde') => ({
    centre,
    avant,
    apres,
    vecteur,
    allure,
  });
  const hauteur = (b, t) => {
    const u = (t - b.centre) / (t < b.centre ? b.avant : b.apres);
    if (u <= -1 || u >= 1) return 0;
    if (b.allure === 'dent') return 1 - Math.abs(u) ** 1.1;
    return (1 - u * u) ** (b.allure === 'molle' && u < 0 ? 2.3 : 1.5);
  };
  const doux = (u) => (u <= 0 ? 0 : u >= 1 ? 1 : u * u * (3 - 2 * u));
  const plateau = (debut, fin, montee, descente, vecteur) => ({
    debut,
    fin,
    montee,
    descente,
    vecteur,
  });
  const niveau = (b, t) =>
    b.montee ? doux((t - b.debut) / b.montee) * doux((b.fin - t) / b.descente) : hauteur(b, t);

  const fois = (v, k) => v.map((n) => n * k);
  const plus = (a, b) => a.map((n, i) => n + b[i]);
  const plein = ([x, y, z, h = x]) => [x, y, z, h];

  // Les ventricules, en temps relatif à la durée du QRS : [centre, avant, apres, vecteur].
  // « fixe » : cette part ne tourne pas avec l’axe. « tardif » : elle ne compte pas dans l’axe, qui se
  // lit avant le retard droit.
  const septum = [0.17, 0.17, 0.17, [-0.09, 0.02, 0.3], 'fixe'],
    // La boucle tourne : d’abord vers la gauche, puis vers la gauche et l’arrière.
    paroi = [
      [0.39, 0.23, 0.25, [0.34, 0.4, -0.02]],
      [0.55, 0.27, 0.27, [0.42, 0.5, -0.6]],
    ],
    base = [0.79, 0.21, 0.21, [-0.06, -0.12, -0.2]];
  const formes = {
    normal: [septum, ...paroi, base],
    anterieur: [[0.17, 0.17, 0.17, [-0.16, 0.26, 0.22], 'fixe'], ...paroi, base],
    posterieur: [[0.17, 0.17, 0.17, [0.16, -0.24, 0.22], 'fixe'], ...paroi, base],
    // Tout le ventricule traîne (hyperkaliémie, stabilisant de membrane), sans retard d’un côté.
    diffus: [
      [0.15, 0.15, 0.2, [-0.09, 0.02, 0.3], 'fixe'],
      [0.4, 0.34, 0.36, [0.34, 0.4, -0.1]],
      [0.6, 0.38, 0.4, [0.4, 0.46, -0.6]],
    ],
    gauche: [
      [0.31, 0.31, 0.33, [0.42, 0.2, -0.75]],
      [0.66, 0.36, 0.34, [0.58, 0.28, -1.05]],
    ],
    droite: [
      [0.1, 0.1, 0.11, [-0.09, 0.02, 0.32], 'fixe'],
      [0.3, 0.2, 0.2, [0.58, 0.66, -0.42]],
      [0.72, 0.3, 0.28, [-0.36, -0.02, 0.62], 'tardif'],
    ],
  };
  // Un foyer dans un ventricule : le courant s’éloigne de lui, de cellule en cellule.
  const foyers = {
    droit: [0.42, 1.05, -1],
    gauche: [-0.62, -0.75, 1],
    septum: [0.7, -0.85, -0.75],
  };
  const depuis = (nom) => [
    [0.34, 0.34, 0.34, fois(foyers[nom], 0.55)],
    [0.62, 0.36, 0.38, foyers[nom]],
  ];

  // Tourne ce qui peut tourner pour que l’aire du QRS, dans le plan des membres, pointe vers l’axe.
  function orienter(forme, axe) {
    const angle = (axe * Math.PI) / 180,
      aire = (genre) =>
        forme
          .filter((f) => f[4] === genre)
          .reduce(([x, y], [, a, b, v]) => [x + v[0] * (a + b), y + v[1] * (a + b)], [0, 0]),
      [fx, fy] = aire('fixe'),
      [mx, my] = aire(undefined),
      ecart = fy * Math.cos(angle) - fx * Math.sin(angle),
      tour = angle - Math.asin(ecart / Math.hypot(mx, my)) - Math.atan2(my, mx),
      cos = Math.cos(tour),
      sin = Math.sin(tour);
    return forme.map(([c, a, b, [x, y, z], genre]) => {
      if (genre) return [c, a, b, [x, y, z, x], genre];
      const tourne = x * cos - y * sin;
      return [c, a, b, [tourne, x * sin + y * cos, z, 0.75 * x + 0.25 * tourne]];
    });
  }

  // ---------- Hasard ----------
  // Toujours le même pour une même graine (mulberry32).
  function semer(graine) {
    let a = graine >>> 0;
    return () => {
      a = (a + 0x6d2b79f5) | 0;
      let n = Math.imul(a ^ (a >>> 15), 1 | a);
      n = (n + Math.imul(n ^ (n >>> 7), 61 | n)) ^ n;
      return ((n ^ (n >>> 14)) >>> 0) / 4294967296;
    };
  }

  // ---------- Le cœur ----------
  function creer(noms = 'sinusal', reglages = {}, graine = Math.floor(Math.random() * 2 ** 32)) {
    const hasard = semer(graine),
      entre = (a, b) => a + (b - a) * hasard();
    let r = reunir(noms, reglages);
    // Ce qui change d’un patient à l’autre sans rien vouloir dire.
    const corps = {
      qrs: entre(0.85, 1.2),
      avant: entre(0.85, 1.15),
      t: entre(0.85, 1.2),
      p: entre(0.85, 1.15),
      phases: [hasard(), hasard(), hasard()],
    };
    const ondes = [],
      battements = []; // { t, origine, pr, qrs, qt, rr }
    // Le cœur bat déjà quand le tracé commence.
    let calcule = -3,
      prochaineP = calcule + entre(0, 0.5),
      prochainQrs = null, // descendu par le nœud, il n’est pas encore arrivé
      prochaineEsv = Infinity,
      prochainHasard = calcule + entre(0, 0.5),
      dernier = calcule - entre(0.1, 0.4), // début du dernier QRS
      sourds = -Infinity, // les ventricules ne répondent plus jusque-là
      avale = false, // l’onde P qui suit une extrasystole ne passe pas
      rang = 0, // place dans le cycle de Wenckebach, de Mobitz 2 ou du flutter
      depuisEsv = 0,
      depuisPause = 0;

    const onde = (genre, debut, fin, bosses, origine, battement = battements.length) =>
      ondes.push({ genre, battement, origine, debut, fin, bosses });

    // ---------- Oreillettes ----------
    function allumerP(t, taille, retrograde) {
      const d = r.dureeP,
        k = taille * corps.p,
        // L’oreillette droite d’abord, vers l’avant ; la gauche ensuite, vers l’arrière.
        droite = [0.055, 0.1, 0.05],
        gauche = [0.07, 0.055, -0.05];
      onde(
        'P',
        t,
        t + d,
        [
          bosse(t + d * 0.38, d * 0.38, d * 0.4, plein(fois(droite, k))),
          bosse(t + d * 0.62, d * 0.4, d * 0.38, plein(fois(gauche, k))),
        ],
        retrograde ? 'retrograde' : 'sinus',
      );
    }
    function oreillette(t) {
      if (r.oreillettes === 'flutter') {
        // Dents de scie : une descente lente, une remontée brusque, sans ligne plate entre deux.
        const d = 0.2;
        onde('F', t, t + d, [
          bosse(t + d * 0.68, d * 0.68, d * 0.32, plein([-0.03, -0.24, 0.13]), 'dent'),
        ]);
        prochaineP = t + d;
        if (++rang >= r.rapport && !prochainQrs && r.noeud !== 'coupe') {
          rang = 0;
          descendre(t + 0.22);
        }
        return;
      }
      if (r.oreillettes === 'fibrillation') {
        const d = entre(0.09, 0.17),
          k = entre(0.35, 1) * (hasard() < 0.5 ? -1 : 1);
        onde('f', t, t + d, [
          bosse(t + d / 2, d / 2, d / 2, plein([0.02 * k, 0.05 * k, 0.075 * k])),
        ]);
        prochaineP = t + d;
        return;
      }
      const cycle = 60 / r.fc;
      if (r.p) allumerP(t, r.p);
      prochaineP = t + cycle * (1 + r.respiration * Math.sin(t * 1.6) + entre(-0.005, 0.005));
      if (r.pause && ++depuisPause >= r.pause.apres) {
        depuisPause = 0;
        prochaineP = t + r.pause.duree;
      }
      if (avale) {
        avale = false;
        return;
      }
      const place = rang;
      rang = (rang + 1) % r.rapport;
      if (r.noeud === 'coupe') return;
      if (r.noeud === 'bloque' && place === r.rapport - 1) return;
      let pr = r.kent ? Math.min(r.pr, 0.1) : r.pr;
      if (r.noeud === 'wenckebach') {
        if (place === r.rapport - 1) return;
        // Le nœud ralentit à chaque passage, surtout au deuxième.
        pr += [0, 0.09, 0.14, 0.17][Math.min(place, 3)];
      }
      if (r.foyer && r.foyer.origine !== 'noeud' && 60 / r.foyer.fc < cycle) {
        // Le nœud vient d’être pris à revers : rien ne passe, sauf une capture, jamais deux de suite.
        const arrive = t + pr,
          suivant = dernier + 60 / r.foyer.fc;
        if (
          hasard() >= r.capture ||
          arrive < sourds ||
          arrive > suivant - 0.03 ||
          battements.slice(-4).some((b) => b.origine === 'sinus')
        )
          return;
      }
      descendre(t + pr, pr);
    }
    const descendre = (t, pr) => (prochainQrs = { t, pr });

    // ---------- Ventricules ----------
    function complexe(origine, branche, degre) {
      if (origine in foyers)
        return { forme: depuis(origine), duree: Math.max(0.15, r.qrs, r.foyer?.qrs ?? 0) };
      if (branche)
        return {
          forme: orienter(formes[branche], r.axe),
          duree: Math.max(0.14, r.qrs),
        };
      const forme = orienter(formes[r.hemibloc || (r.qrs >= 0.12 ? 'diffus' : 'normal')], r.axe);
      if (!degre) return { forme, duree: r.qrs };
      // Une part du ventricule est prise d’avance, lentement : l’onde delta, puis le reste.
      const but = plus(forme[1][3], forme[2][3]),
        tard = 0.2 + 0.18 * degre;
      return {
        forme: [
          [tard + 0.1, tard + 0.1, 0.3, fois(but, 0.2 + 0.25 * degre)],
          [tard + 0.28, 0.26, 0.27, fois(but, 1 - 0.15 * degre)],
          [0.86, 0.14, 0.14, forme[3][3]],
        ],
        duree: r.qrs + (r.oreillettes === 'fibrillation' ? 0.065 : 0.05) * degre,
      };
    }
    function battre(t, origine, pr) {
      if (t < sourds) return false;
      const rr = t - dernier,
        fibrille = r.oreillettes === 'fibrillation',
        degre = r.kent && origine === 'sinus' ? (fibrille ? entre(0.15, 1.3) : 0.8) : 0,
        paire = battements.length % 2,
        branche =
          origine in foyers
            ? ''
            : r.branche === 'alternante'
              ? ['gauche', 'droite'][paire]
              : r.branche,
        { forme, duree } = complexe(origine, branche, degre),
        large = duree >= 0.12 || degre > 0,
        k = corps.qrs * entre(0.98, 1.02),
        fin = t + duree;
      const vecteurs = forme.map(([c, a, b, v, genre]) => [
        c,
        a,
        b,
        ((w) => [w[0] * k, w[1] * k, w[2] * k * corps.avant, w[3] * k])(plein(v)),
        genre,
      ]);
      const numero = battements.length;
      onde(
        'QRS',
        t,
        fin,
        vecteurs.map(([c, a, b, v]) => bosse(t + c * duree, a * duree, b * duree, v)),
        origine,
        numero,
      );

      // Repolarisation. Un ventricule qui s’est allumé dans le désordre s’éteint à l’opposé.
      const cycle = fibrille ? 60 / r.fc : Math.min(rr, 2.5),
        qt = Math.max(
          duree + 0.13,
          r.qtc * (cycle < 1 ? Math.sqrt(cycle) : Math.cbrt(cycle)) + Math.max(0, duree - 0.1),
        ),
        reste = qt - duree,
        net = vecteurs
          .filter((v) => branche !== 'droite' || v[4] === 'tardif')
          .reduce((n, [, a, b, v]) => plus(n, fois(v, (a + b) / 1.2)), [0, 0, 0, 0]);
      const normale = plein([0.2, 0.17, 0.13]),
        inverse = fois(net, -0.42);
      let repolarisation = normale;
      if (origine in foyers || branche === 'gauche') repolarisation = inverse;
      else if (branche === 'droite')
        // Négative en V1 et V2 ; à gauche, elle garde son sens.
        repolarisation = [normale[0], normale[1], normale[2] - 0.75 * net[2], normale[3]];
      else if (degre)
        repolarisation = normale.map((n, i) => n + (inverse[i] - n) * Math.min(0.9, 0.5 * degre));
      repolarisation = fois(repolarisation, corps.t * r.t * (1 + 1.7 * r.pointue));
      const etroit = 1 - 0.38 * r.pointue,
        apres = reste * 0.31 * etroit,
        avant = reste * (0.6 - 0.27 * r.pointue) * etroit,
        sommet = t + qt - apres,
        discordant = large && !r.pointue ? fois(net, -0.09) : [0, 0, 0, 0],
        st = plus(plein(r.st), discordant);
      if (st.some(Boolean))
        onde(
          'ST',
          fin,
          sommet - avant,
          [plateau(fin - 0.02, t + qt, 0.03, Math.max(0.04, reste * 0.55), st)],
          origine,
          numero,
        );
      onde(
        'T',
        sommet - avant,
        t + qt,
        [bosse(sommet, avant, apres, repolarisation, 'molle')],
        origine,
        numero,
      );
      if (r.u)
        onde(
          'U',
          t + qt - 0.01,
          t + qt + 0.16,
          [bosse(t + qt + 0.07, 0.08, 0.09, plein([0.35 * r.u, 0.3 * r.u, 0.6 * r.u]))],
          origine,
          numero,
        );
      // L’axe du QRS rendu : son aire dans le plan des membres, retard droit mis à part.
      const [ax, ay] = vecteurs
        .filter((v) => v[4] !== 'tardif')
        .reduce(([x, y], [, a, b, v]) => [x + v[0] * (a + b), y + v[1] * (a + b)], [0, 0]);
      battements.push({
        t,
        origine,
        pr,
        qrs: duree,
        qt,
        rr,
        visible: r.p > 0,
        branche,
        axe: (Math.atan2(ay, ax) * 180) / Math.PI,
      });
      dernier = t;
      sourds = t + (r.kent ? 0.19 : 0.26);

      if (origine === 'noeud' && r.foyer?.retro) {
        const p = fois([-0.03, -0.16, 0.06], 0.8 * corps.p),
          d = 0.08,
          a = t + r.foyer.retro;
        onde('P', a, a + d, [bosse(a + d / 2, d / 2, d / 2, plein(p))], 'retrograde', numero);
      }
      if (r.esv && origine === 'sinus' && ++depuisEsv >= r.esv) {
        depuisEsv = 0;
        prochaineEsv = t + Math.max(0.3, Math.min(0.5, 0.56 * (60 / r.fc)));
      }
      return true;
    }

    // ---------- Déroulé ----------
    function etendre(jusqua) {
      while (calcule < jusqua) {
        const fibrille = r.oreillettes === 'fibrillation' && r.noeud !== 'coupe',
          possibles = [
            [r.oreillettes === 'muettes' ? Infinity : prochaineP, 'p'],
            [prochainQrs?.t ?? Infinity, 'qrs'],
            [prochaineEsv, 'esv'],
            [fibrille ? prochainHasard : Infinity, 'hasard'],
            [r.foyer ? Math.max(calcule, sourds, dernier + 60 / r.foyer.fc) : Infinity, 'foyer'],
          ].sort((a, b) => a[0] - b[0]),
          [t, quoi] = possibles[0];
        if (t > jusqua) break;
        calcule = Math.max(calcule, t);
        if (quoi === 'p') oreillette(t);
        else if (quoi === 'qrs') {
          const { pr } = prochainQrs;
          prochainQrs = null;
          battre(t, 'sinus', pr);
        } else if (quoi === 'esv') {
          prochaineEsv = Infinity;
          if (battre(t, r.origineEsv)) {
            avale = r.oreillettes === 'sinus';
            prochainHasard = Math.max(prochainHasard, t + 0.55);
          }
        } else if (quoi === 'hasard') {
          battre(t, 'sinus');
          // Au hasard, mais jamais deux fois de suite presque le même intervalle.
          const moyen = 60 / r.fc;
          let suivant;
          do suivant = moyen * entre(0.58, 1.42);
          while (Math.abs(suivant - (battements.at(-1)?.rr ?? 0)) < moyen * 0.07);
          prochainHasard = t + Math.max(r.kent ? 0.2 : 0.3, suivant);
        } else battre(t, r.foyer.origine);
      }
      calcule = Math.max(calcule, jusqua);
      ondes.sort((a, b) => a.debut - b.debut);
      return api;
    }

    // ---------- Lecture ----------
    function vecteur(t) {
      const total = [0, 0, 0, 0];
      // Une onde ne dure jamais plus d’une seconde ; la liste est triée.
      for (let i = debutDe(t + 0.05) - 1; i >= 0 && ondes[i].debut > t - 1.2; i--)
        for (const b of ondes[i].bosses) {
          const n = niveau(b, t);
          if (n) for (let j = 0; j < 4; j++) total[j] += n * b.vecteur[j];
        }
      if (r.derive) {
        const [a, b, d] = corps.phases;
        total[0] += r.derive * Math.sin(1.5 * t + a * 6.3);
        total[1] += r.derive * 0.8 * Math.sin(1.1 * t + b * 6.3);
        total[2] += r.derive * 0.6 * Math.sin(1.9 * t + d * 6.3);
        total[3] = total[3] + r.derive * 0.5 * Math.sin(1.3 * t + a * 6.3);
      }
      return total;
    }
    // Rang de la première onde qui commence après t.
    function debutDe(t) {
      let a = 0,
        b = ondes.length;
      while (a < b) {
        const m = (a + b) >> 1;
        if (ondes[m].debut <= t) a = m + 1;
        else b = m;
      }
      return a;
    }
    const valeur = (nom, t) => projeter(nom, vecteur(t));

    // Les valeurs du tracé rendu sur une fenêtre, sans bruit ni ondulation. Durées en millisecondes,
    // décalages en millivolts. Le PR est nul quand aucune onde P ne commande les ventricules ; quand
    // des battements de deux origines se mêlent, QRS, QT, axe et ST sont ceux des plus nombreux.
    function mesures(de = 0, a = calcule) {
      const dedans = battements.filter((b) => b.t >= de && b.t + b.qt <= a),
        rr = dedans.slice(1).map((b) => b.rr),
        moyenne = (l) => (l.length ? l.reduce((n, x) => n + x, 0) / l.length : null),
        ms = (s) => (s === null ? null : Math.round(s * 1000)),
        conduits = dedans.filter((b) => b.origine === 'sinus'),
        autres = dedans.filter((b) => b.origine !== 'sinus'),
        principaux = conduits.length >= autres.length ? conduits : autres,
        prs = conduits.filter((b) => b.pr && b.visible).map((b) => b.pr),
        cycle = moyenne(rr),
        qt = moyenne(principaux.map((b) => b.qt)),
        atriales = ondes.filter((o) => 'PF'.includes(o.genre) && o.debut >= de && o.debut <= a),
        cycleAtrial =
          atriales.length > 1 &&
          (atriales.at(-1).debut - atriales[0].debut) / (atriales.length - 1);
      const st = {};
      for (const d of derivations) {
        const decalage = (plusTard) =>
          moyenne(
            principaux.map(
              (b) => projeter(d, seul(b, b.t + b.qrs + plusTard)) - projeter(d, seul(b, b.t)),
            ),
          );
        st[d] = { j: decalage(0), j60: decalage(0.06) };
      }
      return {
        frequence: cycle && Math.round(60 / cycle),
        frequenceAtriale: cycleAtrial ? Math.round(60 / cycleAtrial) : null,
        regulier: rr.length > 0 && Math.max(...rr) - Math.min(...rr) < 0.08 + 0.04 * cycle,
        pr: ms(moyenne(prs)),
        prConstant: prs.length > 0 && Math.max(...prs) - Math.min(...prs) < 0.02,
        qrs: ms(moyenne(principaux.map((b) => b.qrs))),
        qt: ms(qt),
        qtc: cycle && ms(qt / Math.sqrt(cycle)), // Bazett
        axe: principaux.length ? Math.round(principaux[0].axe) : null,
        st,
      };
    }
    // Les ondes d’un seul battement, sans celles des oreillettes ni du battement voisin.
    function seul(battement, t) {
      const numero = battements.indexOf(battement),
        total = [0, 0, 0, 0];
      for (const o of ondes)
        if (o.battement === numero && 'QRSTSTU'.includes(o.genre))
          for (const b of o.bosses) {
            const n = niveau(b, t);
            for (let j = 0; j < 4; j++) total[j] += n * b.vecteur[j];
          }
      return total;
    }
    // Oublie ce qui est passé : utile à un tracé qui défile sans fin.
    function oublier(avant) {
      const n = ondes.findIndex((o) => o.fin > avant);
      if (n > 0) ondes.splice(0, n);
    }

    const api = {
      graine,
      ondes,
      battements,
      etendre,
      vecteur,
      valeur,
      mesures,
      oublier,
      reglages: () => ({ ...r }),
      regler(nouveaux) {
        r = { ...r, ...nouveaux };
        if (!r.esv) prochaineEsv = Infinity;
        return api;
      },
      // Repart d’autres types sans repartir de zéro : le tracé continue.
      changer(autres, nouveaux = {}) {
        r = reunir(autres, nouveaux);
        rang = depuisEsv = depuisPause = 0;
        avale = false;
        prochaineEsv = Infinity;
        prochaineP = Math.max(prochaineP, calcule);
        prochainHasard = Math.max(prochainHasard, calcule);
        return api;
      },
    };
    return api;
  }

  // Les douze dérivations d’un coup, avec le bruit d’un vrai enregistrement si on le demande.
  function tracer(noms, { duree = 10, cadence = 500, ...reglages } = {}, graine) {
    const coeur = creer(noms, reglages, graine).etendre(duree),
      n = Math.round(duree * cadence),
      bruit = coeur.reglages().bruit,
      grain = semer(coeur.graine ^ 0x5bd1e995),
      signaux = Object.fromEntries(derivations.map((d) => [d, new Float32Array(n)]));
    for (let i = 0; i < n; i++) {
      const v = coeur.vecteur(i / cadence);
      for (const d of derivations) signaux[d][i] = projeter(d, v);
      if (bruit) {
        // Einthoven reste vrai avec le bruit : D3 et les dérivations unipolaires en découlent.
        const un = (grain() - 0.5) * 2 * bruit,
          deux = (grain() - 0.5) * 2 * bruit;
        signaux.D1[i] += un;
        signaux.D2[i] += deux;
        signaux.D3[i] += deux - un;
        signaux.aVR[i] -= (un + deux) / 2;
        signaux.aVL[i] += un - deux / 2;
        signaux.aVF[i] += deux - un / 2;
        for (const d of derivations.slice(6)) signaux[d][i] += (grain() - 0.5) * 2 * bruit;
      }
    }
    return {
      graine: coeur.graine,
      duree,
      cadence,
      signaux,
      ondes: coeur.ondes.filter((o) => o.fin > 0 && o.debut < duree),
      mesures: coeur.mesures(0, duree),
      reglages: coeur.reglages(),
    };
  }

  return { derivations, types, repos, projeter, creer, tracer };
})();
if (typeof module !== 'undefined') module.exports = ECG;
