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
//   ECG.tracer('blocGauche', { patient: true }, 7); // un patient crédible, appris sur de vrais ECG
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
  // Un vecteur peut porter en plus, de 4 à 11, les tensions propres à D1, D2 et V1 à V6 : les battements
  // appris sur de vrais ECG ne tiennent pas dans un seul vecteur. Einthoven donne les autres.
  const membres = {
    D1: [1, 0],
    D2: [0, 1],
    D3: [-1, 1],
    aVR: [-0.5, -0.5],
    aVL: [1, -0.5],
    aVF: [-0.5, 1],
  };
  const projeter = (nom, v) => {
    const [x, y, z, h] = v,
      [a, b, d] = projections[nom],
      dipole = a * (nom[0] === 'V' ? h : x) + b * y + d * z;
    if (v.length < 12) return dipole;
    return nom[0] === 'V'
      ? dipole + v[5 + +nom[1]]
      : dipole + membres[nom][0] * v[4] + membres[nom][1] * v[5];
  };
  const propres = ['D1', 'D2', 'V1', 'V2', 'V3', 'V4', 'V5', 'V6'];

  // Les électrodes que l’on ajoute dans le dos (V7 à V9) et à droite (V3R, V4R). Les huit tensions donnent
  // d’abord le vecteur du cœur (matrice inverse de Dower : Edenbrandt et Pahlm, 1988 ; ici z va vers le dos),
  // qu’elles regardent chacune de leur place, d’un peu plus loin que V6 ou V1.
  const retour = [
    [0.156, -0.01, -0.172, -0.074, 0.122, 0.231, 0.239, 0.194],
    [-0.227, 0.887, 0.057, -0.019, -0.106, -0.022, 0.041, 0.048],
    [0.022, 0.102, -0.229, -0.31, -0.246, -0.063, 0.055, 0.108],
  ];
  const lointaines = {
    V3R: [-0.5, 0.1, -0.35],
    V4R: [-0.45, 0.08, -0.13],
    V7: [0.6, 0.06, 0.42],
    V8: [0.38, 0.05, 0.55],
    V9: [0.15, 0.04, 0.6],
  };
  // Le treizième nombre d’un vecteur : la lésion du ventricule droit, vue par V4R seule ou presque.
  const projeterLoin = (nom, v) => {
    const huit = propres.map((d) => projeter(d, v)),
      [x, y, z] = retour.map((l) => l.reduce((n, k, i) => n + k * huit[i], 0)),
      [a, b, c] = lointaines[nom];
    return a * x + b * y + c * z + (v[12] ?? 0) * ({ V4R: 1, V3R: 0.8 }[nom] ?? 0);
  };

  // ---------- Réglages ----------
  const repos = {
    oreillettes: 'sinus', // ou 'fibrillation', 'flutter', 'muettes'
    fc: 75, // ce que donne le nœud sinusal ; dans la fibrillation, ce que laisse passer le nœud
    respiration: 0.02, // variation de la fréquence sinusale
    pause: null, // { apres: battements, duree: secondes } : le nœud sinusal s’arrête
    p: 1, // amplitude de P
    dureeP: 0.1,
    // 'passe', 'wenckebach', 'bloque' (une onde sur « rapport »), 'hautDegre' (une seule passe sur
    // « rapport »), 'coupe' (aucune)
    noeud: 'passe',
    cycleF: 0.2, // durée d’une onde de flutter : 300 par minute
    // Une onde P sur quatre est bloquée ; dans le flutter, un QRS toutes les n ondes F, ou 'variable'.
    rapport: 4,
    pr: 0.16,
    kent: false, // faisceau accessoire : PR court et onde delta
    branche: '', // ou 'droite', 'gauche', 'alternante' (chacune son tour)
    hemibloc: '', // ou 'anterieur', 'posterieur'
    qrs: 0.09,
    axe: 50, // en degrés
    qtc: 0.41, // en secondes
    // Décalage de ST, en millivolts : vecteur (gauche, pieds, avant), ou { D1, D2, V1, … V6 }.
    st: [0, 0, 0],
    stDroit: 0, // sus-décalage propre à V3R et V4R : infarctus étendu au ventricule droit
    formeSt: '', // '' : plateau qui s’efface ; ou 'dome', 'pente', 'cupule', 'horizontal'
    t: 1, // amplitude de T
    pointue: 0, // 1 : ondes T étroites, amples et symétriques
    u: 0, // onde U, en millivolts
    // { fc, origine, qrs, retro } : il commande dès qu’il va plus vite que ce qui arrive. « origine » :
    // 'noeud', ou un ventricule ; « retro » : retard de l’onde P rétrograde, en secondes.
    foyer: null,
    capture: 0, // part des ondes P qui passent entre deux battements d’une tachycardie ventriculaire
    esa: 0, // une extrasystole atriale tous les n battements
    suiteEsa: 'conduite', // ou 'bloquee' (aucun QRS), 'aberrante' (bloc de branche droit pour elle seule)
    esv: 0, // une extrasystole ventriculaire tous les n battements
    origineEsv: 'droit',
    // ---------- Avec « patient » seulement ----------
    patient: false, // vrai : formes apprises sur de vrais ECG (patients.js) ; un nom : cette population-là
    atrium: 'normal', // onde P : ou 'atriumGauche', 'atriumDroit'
    axeVise: null, // tourne le QRS et T dans le plan des membres jusqu’à cet axe
    taille: 1, // amplitude des QRS et de T : microvoltage
    alternance: 0, // part que perd un QRS sur deux : cœur qui balance dans un épanchement
    tPar: null, // { V1: 0, … } : ce que l’on garde du ST-T du patient, dérivation par dérivation
    tPlus: null, // onde T ajoutée à celle du patient, même écriture que st
    qrsPlus: null, // [{ place, large, v }, …] : bosses ajoutées au QRS, place et largeur en part de sa durée
    pq: null, // décalage du segment PQ, même écriture
    segment: 1, // durée du segment ST, T gardant la sienne : calcium
    ventricules: '', // 'fibrillation' : plus aucun battement ; « maille » en millivolts
    maille: 0.35,
    acces: null, // { fin, pause } en secondes : la fibrillation atriale s’arrête, le sinus tarde à repartir
    torsade: null, // { debut, fin } en secondes : la pointe des QRS tourne autour de la ligne
    spicules: '', // stimulateur : 'atrial', 'ventriculaire', 'double'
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
  // « allure » : 'ronde', 'molle' (elle monte en douceur, comme T), 'pointe' (une tente) ou 'dent' (dent de scie).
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
    if (b.allure === 'apprise') return (1 - u * u) ** 2;
    // Une tente : flancs presque droits, sommet à peine arrondi.
    if (b.allure === 'pointe') return Math.max(0, (1 - Math.hypot(u, 0.12)) / 0.88) ** 1.3;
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
  // Un décalage écrit en vecteur ou dérivation par dérivation.
  const etendu = (v) =>
    Array.isArray(v) ? plein(v) : [0, 0, 0, 0, ...propres.map((d) => v[d] ?? 0)];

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

  // ---------- Patients appris ----------
  // Une onde est une somme de bosses régulièrement espacées de son début (0) à sa fin (1).
  const grille = (n) =>
    Array.from({ length: n }, (_, k) => {
      const c = (k + 1) / (n + 1);
      return [c, Math.min(2 / (n + 1), c, 1 - c)];
    });
  const lues = new Map();
  function population(genre, nom) {
    const cle = genre + nom;
    if (!lues.has(cle)) {
      const { moyenne, echelles, axes } = moteur.apprises[genre][nom],
        octets = (b) => Uint8Array.from(atob(b), (c) => c.charCodeAt(0));
      lues.set(cle, {
        moyenne: new Int16Array(octets(moyenne).buffer),
        echelles,
        axes: new Int8Array(octets(axes).buffer),
      });
    }
    return lues.get(cle);
  }
  // Une personne de cette population : la moyenne, plus un peu de chacune de ses variations.
  // Rend un tableau de bosses, chacune avec ses huit tensions, en millivolts.
  function personne(genre, nom, hasard) {
    const { moyenne, echelles, axes } = population(genre, nom),
      n = moyenne.length,
      total = Float64Array.from(moyenne);
    echelles.forEach((e, k) => {
      let g;
      do g = Math.sqrt(-2 * Math.log(1 - hasard())) * Math.cos(2 * Math.PI * hasard());
      while (Math.abs(g) > 1.9);
      for (let i = 0; i < n; i++) total[i] += g * e * axes[k * n + i];
    });
    return Array.from({ length: n / 8 }, (_, b) =>
      Array.from(total.subarray(b * 8, b * 8 + 8), (x) => x / 1000),
    );
  }
  const angleDe = (bosses, largeurs) => {
    const [d1, d2] = [0, 1].map((j) => bosses.reduce((n, b, k) => n + b[j] * largeurs[k], 0));
    return (Math.atan2((d2 - d1 / 2) / pied, d1) * 180) / Math.PI;
  };
  // Tourne D1 et D2 ensemble, dans le plan des membres ; les précordiales ne bougent pas.
  const tourner = (bosses, degres) => {
    const a = (degres * Math.PI) / 180;
    return bosses.map(([d1, d2, ...v]) => {
      const y = (d2 - d1 / 2) / pied,
        x = d1 * Math.cos(a) - y * Math.sin(a);
      return [x, x / 2 + pied * (d1 * Math.sin(a) + y * Math.cos(a)), ...v];
    });
  };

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
    // Son propre hasard : le même patient garde les mêmes formes quel que soit son rythme.
    const inne = semer(graine ^ 0x2f6b1c3d),
      formesApprises = {};
    const apprise = (genre, nom) => (formesApprises[genre + nom] ??= personne(genre, nom, inne));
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
      depuisEsa = 0,
      prematuree = false, // la prochaine onde P est une extrasystole atriale
      aberrante = false, // le prochain QRS descend par la seule branche gauche
      visee = 0, // flutter variable : ondes F avant le prochain QRS
      depuisPause = 0;

    // Les oreillettes fibrillent-elles à cet instant ? Un accès a une fin.
    const fibrillent = (t) => (r.acces ? t < r.acces.fin : r.oreillettes === 'fibrillation');
    const onde = (genre, debut, fin, bosses, origine, battement = battements.length) =>
      ondes.push({ genre, battement, origine, debut, fin, bosses });

    // Le stimulateur : une décharge d’une milliseconde ou deux, sans épaisseur sur le papier.
    const spicule = (t, ou) =>
      onde(
        'spicule',
        t - 0.003,
        t + 0.003,
        [
          bosse(t, 0.003, 0.003, [
            0,
            0,
            0,
            0,
            ...(ou === 'atrial'
              ? [0.1, 0.32, 0.1, 0.18, 0.2, 0.22, 0.2, 0.18]
              : [-0.2, -0.75, -0.25, -0.4, -0.5, -0.6, -0.6, -0.5]),
          ]),
        ],
        ou,
      );

    // ---------- Oreillettes ----------
    function allumerP(t, taille, retrograde, ectopique) {
      if (r.patient) {
        let formes = apprise('p', r.atrium);
        // Née ailleurs que dans le sinus, l’onde P change de sens.
        if (ectopique)
          formes = tourner(formes, 125).map(([a, b, ...v]) => [a, b, ...fois(v, -0.8)]);
        const e = t + r.dureeP,
          bosses = grille(moteur.apprises.bosses.P).map(([c, l], i) =>
            bosse(
              t + c * r.dureeP,
              l * r.dureeP,
              l * r.dureeP,
              [0, 0, 0, 0, ...fois(formes[i], taille * (retrograde ? -1 : 1))],
              'apprise',
            ),
          );
        if (r.spicules === 'atrial' || r.spicules === 'double') spicule(t - 0.012, 'atrial');
        onde('P', t, e, bosses, retrograde ? 'retrograde' : ectopique ? 'ectopique' : 'sinus');
        return;
      }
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
        retrograde ? 'retrograde' : ectopique ? 'ectopique' : 'sinus',
      );
    }
    function oreillette(t) {
      if (r.oreillettes === 'flutter') {
        // Dents de scie : une descente lente, une remontée brusque, sans ligne plate entre deux.
        const d = r.cycleF;
        onde('F', t, t + d, [
          bosse(t + d * 0.68, d * 0.68, d * 0.32, plein([-0.03, -0.24, 0.13]), 'dent'),
        ]);
        prochaineP = t + d;
        const but =
          r.rapport === 'variable'
            ? (visee ||= [2, 2, 3, 4, 4][Math.floor(hasard() * 5)])
            : r.rapport;
        if (++rang >= but && !prochainQrs && r.noeud !== 'coupe') {
          rang = visee = 0;
          descendre(t + (d + 0.02));
        }
        return;
      }
      if (fibrillent(t)) {
        const d = entre(0.09, 0.17),
          k = entre(0.35, 1) * (hasard() < 0.5 ? -1 : 1);
        onde('f', t, t + d, [
          bosse(t + d / 2, d / 2, d / 2, plein([0.02 * k, 0.05 * k, 0.075 * k])),
        ]);
        prochaineP = t + d;
        if (r.acces && prochaineP >= r.acces.fin) prochaineP = r.acces.fin + r.acces.pause;
        return;
      }
      const cycle = 60 / r.fc;
      if (prematuree) {
        // Une onde P en avance, d’une autre forme ; le sinus se recale sur elle.
        prematuree = false;
        allumerP(t, 1, false, true);
        prochaineP = t + cycle * entre(1.02, 1.1);
        if (r.suiteEsa !== 'bloquee') {
          aberrante = r.suiteEsa === 'aberrante';
          descendre(t + r.pr, r.pr);
        }
        return;
      }
      const cachee = r.torsade && t > r.torsade.debut - 0.1 && t < r.torsade.fin;
      if (r.p && !cachee) allumerP(t, r.p);
      prochaineP = t + cycle * (1 + r.respiration * Math.sin(t * 1.6) + entre(-0.005, 0.005));
      if (r.esa && ++depuisEsa >= r.esa) {
        depuisEsa = 0;
        prematuree = true;
        prochaineP =
          t +
          Math.max(
            r.suiteEsa === 'bloquee' ? 0.3 : 0.4,
            cycle * (r.suiteEsa === 'bloquee' ? 0.42 : entre(0.56, 0.66)),
          );
      }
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
      if (r.noeud === 'hautDegre' && place !== 0) return;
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
      if (r.torsade && t > r.torsade.debut - 0.1 && t < r.torsade.fin + 0.25) return false;
      if (r.patient) return battreAppris(t, origine, pr);
      const rr = t - dernier,
        fibrille = fibrillent(t),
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
      suivre(t, origine, numero);
      return true;
    }
    // Ce qui suit un battement : les oreillettes prises à revers, l’extrasystole à venir.
    function suivre(t, origine, numero) {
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
    }
    // Un battement appris : QRS et ST-T viennent du même patient, donc s’accordent entre eux.
    function battreAppris(t, origine, pr) {
      const rr = t - dernier,
        fibrille = fibrillent(t),
        ectopique = origine in foyers,
        numero = battements.length,
        branche = ectopique
          ? ''
          : r.branche === 'alternante'
            ? ['gauche', 'droite'][numero % 2]
            : aberrante
              ? 'droite'
              : r.branche;
      aberrante = false;
      let nom = typeof r.patient === 'string' ? r.patient : 'normal';
      // Un foyer dans le nœud d’un cœur appareillé : c’est la sonde qui commande.
      if (ectopique) nom = origine === 'droit' ? 'esvDroite' : 'esvGauche';
      else if (branche === 'gauche') nom = 'blocGauche';
      else if (branche === 'droite')
        nom = r.hemibloc === 'anterieur' ? 'bifasciculaire' : 'blocDroit';
      else if (r.hemibloc) nom = 'hemibloc' + r.hemibloc[0].toUpperCase() + r.hemibloc.slice(1);
      let delta = 0; // part prise par le faisceau accessoire
      let duree = ectopique ? Math.max(0.13, r.foyer?.qrs ?? 0.145) : r.qrs;
      if (branche) duree = Math.max(0.126, duree);
      let bosses = apprise('qrs', nom);
      if (r.kent && !ectopique) {
        // Entre le chemin normal et le faisceau accessoire : plus il prend d’avance, plus c’est large.
        const degre = origine !== 'sinus' ? 0 : fibrille ? entre(0.25, 1.45) : 1,
          kent = apprise('qrs', 'preexcitation');
        bosses = bosses.map((b, i) => plus(fois(b, 1 - degre), fois(kent[i], degre)));
        duree = 0.09 + 0.035 * degre;
        delta = Math.min(1, degre);
      }
      const nQrs = moteur.apprises.bosses.QRS,
        nT = moteur.apprises.bosses.T,
        largeurs = grille(nQrs).map(([, l]) => l);
      if (r.axeVise !== null && !ectopique) {
        // Dans un bloc droit, seul tourne ce qui précède le retard.
        const tourne = (i) => branche !== 'droite' || ((i + 1) / (nQrs + 1)) * duree < 0.08,
          debut = bosses.slice(0, nQrs).filter((_, i) => tourne(i)),
          ecart = r.axeVise - angleDe(debut, largeurs),
          tour = ((ecart + 540) % 360) - 180,
          tournees = tourner(bosses, tour),
          adoucies = tourner(bosses, 0.75 * tour);
        bosses = bosses.map((b, i) => (i >= nQrs ? adoucies[i] : tourne(i) ? tournees[i] : b));
      }
      const k = r.taille * entre(0.98, 1.02) * (numero % 2 ? 1 - r.alternance : 1),
        fin = t + duree,
        // Le QT se règle sur le cycle d’avant ; un QRS large le prolonge d’autant.
        cycle = fibrille ? 60 / r.fc : Math.min(rr, 2.5),
        base = r.qtc * (cycle < 1 ? Math.sqrt(cycle) : Math.cbrt(cycle)),
        entier = Math.max(duree + 0.13, base + Math.max(0, duree - 0.1)),
        // Le calcium ne change que le segment ST ; T garde sa durée.
        jt = entier - duree,
        borne = 0.36 * jt,
        ajout = borne * (r.segment - 1),
        qt = entier + ajout,
        etirer = (x) => (x < 0 ? x : x < borne ? x * r.segment : x + ajout);
      if (!ectopique && (r.spicules === 'ventriculaire' || r.spicules === 'double'))
        spicule(t - 0.008, 'ventriculaire');
      const large = duree + 0.016,
        // L’onde delta prend le début : le reste du QRS se serre derrière elle.
        avance = 0.3 * delta,
        ventriculaires = grille(nQrs).map(([c, l], i) =>
          bosse(
            t + (avance + c * (1 - avance)) * large,
            l * (1 - avance) * large,
            l * (1 - avance) * large,
            [0, 0, 0, 0, ...fois(bosses[i], k)],
            'apprise',
          ),
        );
      // Le faisceau accessoire allume un bout de ventricule, de cellule en cellule : une pente lente
      // qui rejoint la grande déflexion, dans le même sens qu’elle.
      if (delta) {
        // Il part avant le septum : les premières bosses, celles de l’onde q, s’effacent.
        ventriculaires.slice(0, 4).forEach((b, i) => {
          b.vecteur = fois(b.vecteur, 1 - delta * (1 - 0.22 * i));
        });
        const sommet = ventriculaires.reduce((a, b) =>
          Math.hypot(...b.vecteur) > Math.hypot(...a.vecteur) ? b : a,
        ).centre;
        ventriculaires.push(
          bosse(
            sommet,
            sommet - t,
            0.75 * (fin - sommet),
            fois(cime(ventriculaires), 0.42 * delta),
            'dent',
          ),
        );
      }
      if (!ectopique)
        for (const { place, large: l, v } of r.qrsPlus ?? [])
          ventriculaires.push(
            bosse(
              t + place * duree,
              Math.min(l, place) * duree,
              Math.min(l, 1.08 - place) * duree,
              fois(etendu(v), k),
              'apprise',
            ),
          );
      onde('QRS', t, fin, ventriculaires, origine, numero);
      // ST-T : de douze millisecondes avant la fin du QRS à vingt après la fin de T, qui s’éteint en douceur.
      const retouche = !ectopique,
        depart = -0.012,
        // Le pied de T dure autant à toutes les fréquences : il ne rétrécit pas avec le cycle.
        long = jt + 0.032 - Math.max(0, 0.11 * (0.355 - jt)),
        garder = propres.map((d) => (retouche ? r.t * (r.tPar?.[d] ?? 1) : 1)),
        ondesT = [];
      grille(nT).forEach(([c, l], i) => {
        const m = depart + c * long,
          a = etirer(m - l * long),
          b = etirer(m),
          z = etirer(m + l * long);
        ondesT.push(
          bosse(
            fin + b,
            b - a,
            z - b,
            [0, 0, 0, 0, ...bosses[nQrs + i].map((x, j) => x * k * garder[j])],
            'apprise',
          ),
        );
      });
      const reste = qt - duree,
        sommet = t + qt - 0.3 * reste;
      if (retouche && r.pointue) {
        // Potassium haut : T devient étroite, ample et symétrique, dans son sens d’avant.
        const large = Math.min(0.12, 0.4 * reste),
          pic = cime(ondesT);
        for (const b of ondesT) b.vecteur = fois(b.vecteur, 1 - 0.93 * r.pointue);
        ondesT.push(bosse(t + qt - large, large, large, fois(pic, 2.7 * r.pointue), 'pointe'));
      }
      if (retouche && r.tPlus)
        ondesT.push(bosse(sommet, 0.36 * reste, 0.28 * reste, etendu(r.tPlus), 'molle'));
      const st = retouche ? etendu(r.st) : [0];
      if (r.stDroit && retouche) st.push(r.stDroit);
      if (st.some(Boolean)) {
        // Un plateau s’efface vers T ; un dôme l’emporte avec lui ; une pente descend dès le point J ;
        // une cupule se creuse puis remonte ; l’horizontal reste plat, puis laisse voir T.
        const [montee, descente, duree = 1] = {
            dome: [0.035, 0.62],
            pente: [0.02, 0.92],
            horizontal: [0.03, 0.26, 0.66],
          }[r.formeSt] ?? [0.03, 0.55],
          forme =
            r.formeSt === 'cupule'
              ? [bosse(fin + 0.36 * reste, 0.5 * reste, 0.4 * reste, st)]
              : // Au point J, le décalage est entier.
                [plateau(fin - montee, fin + duree * reste, montee, descente * reste, st)];
        // Ce que le segment du patient monte vers T, l’horizontal le reprend.
        if (r.formeSt === 'horizontal')
          forme.push(bosse(fin + 0.34 * reste, 0.34 * reste, 0.26 * reste, fois(st, 0.45)));
        onde('ST', fin, t + qt - 0.45 * reste, forme, origine, numero);
      }
      onde('T', fin + depart, t + qt, ondesT, origine, numero);
      if (r.u)
        onde(
          'U',
          t + qt - 0.01,
          t + qt + 0.17,
          [bosse(t + qt + 0.075, 0.085, 0.095, plein([0.35 * r.u, 0.3 * r.u, 0.6 * r.u]))],
          origine,
          numero,
        );
      if (retouche && r.pq && pr)
        onde(
          'PQ',
          t - pr + 0.5 * r.dureeP,
          t,
          [plateau(t - pr + 0.45 * r.dureeP, t + 0.02, 0.05, 0.025, etendu(r.pq))],
          origine,
          numero,
        );
      battements.push({
        t,
        origine,
        pr,
        qrs: duree,
        qt,
        rr,
        visible: r.p > 0,
        branche,
        axe: axeLu(
          branche === 'droite'
            ? ventriculaires.filter((b) => b.centre < t + 0.085)
            : ventriculaires,
        ),
      });
      suivre(t, origine, numero);
      return true;
    }
    // L’axe d’un bloc droit se lit avant le retard : les premiers centièmes de seconde.
    const axeLu = (bosses) =>
      angleDe(
        bosses.map((b) => b.vecteur.slice(4)),
        bosses.map((b) => b.avant + b.apres),
      );
    // La plus grande valeur que prend une onde T, avec son sens dans chaque dérivation.
    function cime(bosses) {
      let mieux = [0];
      for (const { centre } of bosses) {
        const v = new Array(12).fill(0);
        for (const b of bosses) {
          const n = hauteur(b, centre);
          if (n) b.vecteur.forEach((x, j) => (v[j] += n * x));
        }
        if (Math.hypot(...v) > Math.hypot(...mieux)) mieux = v;
      }
      return mieux;
    }

    // ---------- Déroulé ----------
    // Chaque ventricule tremble pour son compte : trois oscillations qui dérivent, une par direction.
    const derives = Array.from({ length: 6 }, () => [inne(), inne(), inne(), inne()]);
    function tremblement(t, total) {
      const avant = total[0];
      if (r.ventricules === 'fibrillation')
        for (let j = 0; j < 6; j++) {
          const [a, b, c, d] = derives[j],
            // La cadence et la force changent sans cesse : aucun cycle ne ressemble au précédent.
            phase =
              (3.6 + 3 * a) * t +
              0.55 * Math.sin(2.3 * t + 6.3 * b) +
              0.33 * Math.sin(6.1 * t + 6.3 * c) +
              0.16 * Math.sin(11.3 * t + 6.3 * d),
            force =
              0.55 + 0.3 * Math.sin((1.1 + b) * t + 6.3 * d) + 0.25 * Math.sin((4.3 + 2 * c) * t),
            onde1 = Math.sin(6.283 * phase) + 0.3 * Math.sin(12.566 * phase + 6.3 * c);
          total[j % 3] += r.maille * [0.8, 0.8, 0.45][j % 3] * force * (j < 3 ? 1 : 0.75) * onde1;
        }
      if (r.torsade && t > r.torsade.debut && t < r.torsade.fin) {
        // Une onde large et rapide dont l’amplitude passe d’un côté à l’autre de la ligne.
        const { debut, fin, fc = 220 } = r.torsade,
          u = t - debut,
          bord = doux(u / 0.35) * doux((fin - t) / 0.2),
          x = (u * fc) / 60 + 0.22 * Math.sin(1.9 * u),
          oscille = Math.sin(6.283 * x) + 0.28 * Math.sin(12.566 * x + 0.9);
        [0, 1, 2].forEach((j) => {
          total[j] +=
            bord *
            [0.55, 0.8, 0.75][j] *
            oscille *
            Math.cos(1.75 * u + derives[j][0] * 1.6 + j * 0.8);
        });
      }
      total[3] += total[0] - avant;
    }

    function etendre(jusqua) {
      while (calcule < jusqua) {
        const fibrille = fibrillent(prochainHasard) && r.noeud !== 'coupe',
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
      const total = new Array(r.patient ? 13 : 4).fill(0);
      // Une onde ne dure jamais plus d’une seconde ; la liste est triée.
      for (let i = debutDe(t + 0.05) - 1; i >= 0 && ondes[i].debut > t - 1.2; i--)
        for (const b of ondes[i].bosses) {
          const n = niveau(b, t);
          if (n) for (let j = 0; j < b.vecteur.length; j++) total[j] += n * b.vecteur[j];
        }
      if (r.ventricules || r.torsade) tremblement(t, total);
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
      return battementSeul(battement)(t);
    }
    function battementSeul(battement) {
      const numero = battements.indexOf(battement),
        siennes = ondes.filter((o) => o.battement === numero && 'QRSTSTU'.includes(o.genre));
      return (t) => {
        const total = new Array(r.patient ? 13 : 4).fill(0);
        for (const o of siennes)
          for (const b of o.bosses) {
            const n = niveau(b, t);
            if (n) for (let j = 0; j < b.vecteur.length; j++) total[j] += n * b.vecteur[j];
          }
        return total;
      };
    }
    // Une onde toute seule : P, F, f.
    const ondeSeule = (o) => (t) => {
      const total = new Array(12).fill(0);
      for (const b of o.bosses) {
        const n = niveau(b, t);
        if (n) b.vecteur.forEach((x, j) => (total[j] += n * x));
      }
      return total;
    };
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
      battementSeul,
      ondeSeule,
      mesures,
      oublier,
      reglages: () => ({ ...r }),
      // « attente » : les oreillettes se taisaient, le sinus repart après ce délai.
      regler({ attente, ...nouveaux }) {
        r = { ...r, ...nouveaux };
        if (attente !== undefined) prochaineP = calcule + attente;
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
    return echantillonner(creer(noms, reglages, graine), { duree, cadence });
  }
  // « loin » : y ajouter V3R, V4R et V7 à V9.
  function echantillonner(coeur, { duree = 10, cadence = 500, loin = false } = {}) {
    coeur.etendre(duree);
    const n = Math.round(duree * cadence),
      bruit = coeur.reglages().bruit,
      grain = semer(coeur.graine ^ 0x5bd1e995),
      signaux = Object.fromEntries(derivations.map((d) => [d, new Float32Array(n)]));
    for (let i = 0; i < n; i++) {
      const v = coeur.vecteur(i / cadence);
      for (const d of derivations) signaux[d][i] = projeter(d, v);
      if (loin)
        for (const d in lointaines)
          (signaux[d] ??= new Float32Array(n))[i] =
            projeterLoin(d, v) + (grain() - 0.5) * 2 * bruit;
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

  const moteur = {
    semer,
    derivations,
    propres,
    types,
    repos,
    projeter,
    projeterLoin,
    lointaines: Object.keys(lointaines),
    creer,
    tracer,
    echantillonner,
    apprises: null,
  };
  return moteur;
})();
if (typeof module !== 'undefined') module.exports = ECG;
