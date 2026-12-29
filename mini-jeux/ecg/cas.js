'use strict';

// Les diagnostics de l’item 231 et de ses voisins. Chaque cas dit comment tirer ses réglages, les signes
// qu’il doit montrer (« attendus ») et ceux qu’il peut montrer (« permis »). Tout autre signe fait
// rejeter le tirage : le tracé affiché remplit ses critères, et aucun de ceux d’un autre diagnostic.
//
//   const { coeur, lecture, signes } = ECG.tirer('blocGauche', 42);
//   ECG.tirer(['fibrillation', 'blocGauche'], 42); // deux diagnostics sur le même tracé
(() => {
  // « e » tire entre deux nombres, « un » choisit dans une liste.
  const base = (e) => ({
    patient: true,
    fc: e(62, 94),
    pr: e(0.13, 0.19),
    qrs: e(0.08, 0.098),
    qtc: e(0.375, 0.422),
    dureeP: e(0.085, 0.11),
  });
  const larges = [
      'qrsLarge',
      'sokolow',
      'cornell',
      'tNegatives',
      'sousDecalage',
      'susDecalage',
      'qNecrose',
      'grandRV1',
      'tPointues',
      'microvoltage',
      'tPlates',
    ],
    axes = ['axeGauche', 'axeDroit', 'axeExtreme'];
  // Une lésion : ST en millivolts, dérivation par dérivation, à un facteur commun près.
  const lesion = (e, profil, force) =>
    Object.fromEntries(Object.entries(profil).map(([d, v]) => [d, v * force * e(0.88, 1.12)]));

  const cas = {
    normal: { nom: 'ECG normal', tirer: () => ({}) },

    // ---------- Sinus ----------
    bradycardieSinusale: {
      nom: 'Bradycardie sinusale',
      tirer: (e) => ({ fc: e(36, 48) }),
      attendus: ['bradycardie'],
    },
    tachycardieSinusale: {
      nom: 'Tachycardie sinusale',
      tirer: (e) => ({
        fc: e(108, 138),
        pr: e(0.124, 0.15),
        qtc: e(0.38, 0.41),
        dureeP: e(0.08, 0.095),
      }),
      attendus: ['tachycardie'],
    },
    arretSinusal: {
      nom: 'Pause par arrêt sinusal',
      tirer(e, un) {
        const fc = e(58, 74),
          cycle = 60 / fc;
        // Jamais un multiple du cycle : ce serait un bloc sino-atrial.
        return {
          fc,
          respiration: 0,
          pause: { apres: un([4, 5, 6]), duree: cycle * (un([2, 3]) + e(0.35, 0.65)) },
        };
      },
      attendus: ['irregulier'],
      permis: ['bradycardie', 'qtLong', 'qtCourt'],
    },
    blocSinoAtrial: {
      nom: 'Bloc sino-atrial du 2e degré',
      tirer(e, un) {
        const fc = e(62, 80);
        return { fc, respiration: 0, pause: { apres: un([3, 4, 5]), duree: 120 / fc } };
      },
      attendus: ['irregulier'],
      permis: ['bradycardie', 'qtLong', 'qtCourt'],
    },

    bradycardieTachycardie: {
      nom: 'Syndrome bradycardie-tachycardie',
      tirer(e) {
        const fin = e(3.4, 5);
        return {
          fc: e(88, 118),
          maille: 0.35,
          acces: { fin, pause: e(2.6, 3.8) },
          qtc: e(0.38, 0.4),
        };
      },
      attendus: ['irregulier'],
      permis: ['bradycardie', 'tachycardie', 'qtLong', 'qtCourt'],
      // Le sinus repart assez tôt pour être vu.
      verifier: ({ ondesP }) => ondesP.length >= 2,
    },

    // ---------- Conduction atrioventriculaire ----------
    bav1: {
      nom: 'Bloc atrioventriculaire du 1er degré',
      tirer: (e) => ({ fc: e(58, 84), pr: e(0.225, 0.34) }),
      attendus: ['prLong'],
    },
    wenckebach: {
      nom: 'Bloc atrioventriculaire du 2e degré, Mobitz 1',
      tirer: (e, un) => ({
        fc: e(64, 90),
        noeud: 'wenckebach',
        rapport: un([3, 4, 5]),
        pr: e(0.17, 0.21),
      }),
      attendus: ['irregulier'],
      permis: ['prLong', 'bradycardie', 'qtLong', 'qtCourt'],
    },
    mobitz2: {
      nom: 'Bloc atrioventriculaire du 2e degré, Mobitz 2',
      tirer: (e, un) => ({
        fc: e(66, 92),
        noeud: 'bloque',
        rapport: un([3, 4, 5]),
        pr: e(0.14, 0.19),
      }),
      attendus: ['irregulier'],
      permis: ['bradycardie', 'qtLong', 'qtCourt'],
    },
    bav21: {
      nom: 'Bloc atrioventriculaire du 2e degré, 2/1',
      tirer: (e) => ({ fc: e(70, 98), noeud: 'bloque', rapport: 2, pr: e(0.14, 0.19) }),
      permis: ['bradycardie', 'qtLong', 'qtCourt'],
    },
    bavHautDegre: {
      nom: 'Bloc atrioventriculaire de haut degré',
      tirer: (e, un) => ({
        fc: e(84, 108),
        noeud: 'hautDegre',
        rapport: un([3, 4]),
        pr: e(0.14, 0.19),
      }),
      attendus: ['bradycardie'],
      permis: ['qtLong', 'qtCourt'],
    },
    bavCompletFin: {
      nom: 'Bloc atrioventriculaire complet, échappement à QRS fins',
      tirer: (e) => ({
        fc: e(74, 104),
        noeud: 'coupe',
        foyer: { fc: e(38, 48), origine: 'noeud' },
      }),
      attendus: ['bradycardie'],
      permis: ['qtLong', 'qtCourt'],
    },
    bavCompletLarge: {
      nom: 'Bloc atrioventriculaire complet, échappement à QRS larges',
      tirer: (e, un) => ({
        fc: e(74, 104),
        noeud: 'coupe',
        foyer: { fc: e(26, 38), origine: un(['gauche', 'droit']), qrs: e(0.145, 0.175) },
      }),
      attendus: ['bradycardie', 'qrsLarge'],
      permis: [...larges, ...axes, 'qtLong', 'qtCourt', 'aspectDroit', 'blocGauche'],
    },

    // ---------- Troubles du rythme atriaux et jonctionnels ----------
    fibrillation: {
      nom: 'Fibrillation atriale',
      tirer: (e) => ({ oreillettes: 'fibrillation', fc: e(72, 155), maille: 0.35 }),
      attendus: ['irregulier', 'sansP'],
      permis: ['tachycardie', 'bradycardie', 'qtLong', 'qtCourt'],
    },
    fibrillationBloquee: {
      nom: 'Fibrillation atriale avec bloc atrioventriculaire complet',
      tirer: (e) => ({
        oreillettes: 'fibrillation',
        noeud: 'coupe',
        foyer: { fc: e(32, 46), origine: 'noeud' },
      }),
      attendus: ['bradycardie', 'sansP'],
      permis: ['qtLong', 'qtCourt'],
    },
    flutter: {
      nom: 'Flutter atrial 2/1',
      tirer: (e) => ({ oreillettes: 'flutter', cycleF: 60 / e(270, 325), rapport: 2, t: 0.6 }),
      attendus: ['tachycardie', 'sansP'],
      permis: ['qtLong', 'qtCourt', 'tPlates'],
    },
    flutterVariable: {
      nom: 'Flutter atrial à conduction variable',
      tirer: (e) => ({
        oreillettes: 'flutter',
        cycleF: 60 / e(265, 320),
        rapport: 'variable',
        t: 0.7,
      }),
      attendus: ['irregulier', 'sansP'],
      permis: ['tachycardie', 'qtLong', 'qtCourt', 'tPlates'],
    },
    jonctionnelle: {
      nom: 'Tachycardie jonctionnelle',
      tirer: (e, un) => ({
        oreillettes: 'muettes',
        foyer: { fc: e(162, 215), origine: 'noeud', retro: un([0.05, 0.05, 0.12]) },
        qtc: e(0.38, 0.41),
        qrs: e(0.08, 0.092),
        t: 0.8,
      }),
      attendus: ['tachycardie', 'sansP'],
      permis: ['qtLong', 'qtCourt', 'tPlates'],
    },
    extrasystoleAtriale: {
      nom: 'Extrasystoles atriales',
      tirer: (e, un) => ({ fc: e(62, 84), esa: un([3, 4, 5]), pr: e(0.13, 0.17) }),
      attendus: ['irregulier'],
      permis: ['qtLong', 'qtCourt'],
    },
    extrasystoleBloquee: {
      nom: 'Extrasystoles atriales bloquées',
      tirer: (e, un) => ({
        fc: e(60, 74),
        esa: un([3, 4]),
        suiteEsa: 'bloquee',
        pr: e(0.13, 0.17),
        qtc: e(0.37, 0.39),
      }),
      attendus: ['irregulier'],
      permis: ['qtLong', 'qtCourt', 'bradycardie'],
    },
    blocFonctionnel: {
      nom: 'Extrasystoles atriales conduites avec un bloc de branche droit fonctionnel',
      tirer: (e, un) => ({
        fc: e(62, 80),
        esa: un([3, 4, 5]),
        suiteEsa: 'aberrante',
        pr: e(0.13, 0.17),
      }),
      attendus: ['irregulier'],
      permis: ['qtLong', 'qtCourt'],
    },

    // ---------- Troubles du rythme ventriculaires ----------
    extrasystoleVentriculaire: {
      nom: 'Extrasystoles ventriculaires',
      tirer: (e, un) => ({
        fc: e(62, 84),
        esv: un([2, 3, 4, 5]),
        origineEsv: un(['droit', 'gauche']),
      }),
      attendus: ['irregulier'],
      permis: ['qtLong', 'qtCourt'],
    },
    tachycardieVentriculaire: {
      nom: 'Tachycardie ventriculaire',
      tirer: (e, un) => ({
        fc: e(70, 96),
        foyer: { fc: e(142, 205), origine: un(['droit', 'gauche']), qrs: e(0.145, 0.18) },
        capture: un([0, 0.12]),
      }),
      attendus: ['tachycardie', 'qrsLarge'],
      permis: [
        ...larges,
        ...axes,
        'irregulier',
        'qtLong',
        'qtCourt',
        'aspectDroit',
        'blocGauche',
        'prCourt',
        'prLong',
      ],
    },
    fibrillationVentriculaire: {
      nom: 'Fibrillation ventriculaire',
      tirer: (e) => ({
        oreillettes: 'muettes',
        ventricules: 'fibrillation',
        maille: e(0.18, 0.42),
      }),
      sansBattement: true,
    },
    torsades: {
      nom: 'Torsade de pointes',
      tirer(e) {
        const debut = e(3.4, 4.6);
        return {
          fc: e(50, 64),
          qtc: e(0.51, 0.6),
          torsade: { debut, fin: debut + e(3.8, 5), fc: e(200, 245) },
        };
      },
      attendus: ['qtLong'],
      permis: ['bradycardie'],
      // Le QT se lit avant la crise.
      jusqua: ({ torsade }) => torsade.debut - 0.1,
    },

    asystolie: {
      nom: 'Asystolie',
      tirer: () => ({ oreillettes: 'muettes', noeud: 'coupe' }),
      sansBattement: true,
    },

    // ---------- Branches et hémibranches ----------
    blocDroit: {
      nom: 'Bloc de branche droit complet',
      tirer: (e) => ({ branche: 'droite', qrs: e(0.128, 0.158) }),
      attendus: ['qrsLarge', 'aspectDroit'],
      permis: ['grandRV1', 'tNegatives', 'sousDecalage', 'qtLong'],
    },
    blocGauche: {
      nom: 'Bloc de branche gauche complet',
      tirer: (e) => ({ branche: 'gauche', qrs: e(0.132, 0.168) }),
      attendus: ['qrsLarge', 'blocGauche'],
      permis: [
        'sokolow',
        'cornell',
        'tNegatives',
        'sousDecalage',
        'susDecalage',
        'qtLong',
        'axeGauche',
        'tPointues',
        'qNecrose',
      ],
    },
    blocDroitIncomplet: {
      nom: 'Bloc de branche droit incomplet',
      tirer: (e) => ({ patient: 'blocDroitIncomplet', qrs: e(0.104, 0.116) }),
      attendus: ['qrsInter', 'aspectDroit'],
      permis: ['grandRV1'],
    },
    hemiblocAnterieur: {
      nom: 'Hémibloc antérieur gauche',
      tirer: (e) => ({ hemibloc: 'anterieur', qrs: e(0.088, 0.108) }),
      attendus: ['axeGauche', 'axeTresGauche'],
      permis: ['qrsInter'],
      verifier: ({ d }) =>
        d.aVL.q < -0.03 && d.aVL.r > 0.2 && d.D3.r > 0.02 && d.D3.s < -0.3 && d.aVF.r > 0.02,
    },
    hemiblocPosterieur: {
      nom: 'Hémibloc postérieur gauche',
      tirer: (e) => ({ hemibloc: 'posterieur', qrs: e(0.088, 0.108), axeVise: e(104, 135) }),
      attendus: ['axeDroit'],
      permis: ['qrsInter'],
      verifier: ({ d }) =>
        d.D1.r > 0.03 && d.D1.s < -0.2 && d.D3.q < -0.03 && d.D3.r > 0.3 && d.aVL.s < -0.2,
    },
    bifasciculaireAnterieur: {
      nom: 'Bloc de branche droit et hémibloc antérieur gauche',
      tirer: (e) => ({ branche: 'droite', hemibloc: 'anterieur', qrs: e(0.128, 0.158) }),
      attendus: ['qrsLarge', 'aspectDroit', 'axeGauche', 'axeTresGauche'],
      permis: ['grandRV1', 'tNegatives', 'sousDecalage', 'qtLong', 'cornell'],
    },

    bifasciculairePosterieur: {
      nom: 'Bloc de branche droit et hémibloc postérieur gauche',
      tirer: (e) => ({ branche: 'droite', axeVise: e(106, 135), qrs: e(0.128, 0.158) }),
      attendus: ['qrsLarge', 'aspectDroit', 'axeDroit'],
      permis: ['grandRV1', 'tNegatives', 'sousDecalage', 'qtLong'],
      verifier: ({ d }) => d.D3.q < -0.03 && d.D3.r > 0.3 && d.aVL.r < 0.25,
    },

    // ---------- Préexcitation ----------
    preexcitation: {
      nom: 'Préexcitation ventriculaire (Wolff‑Parkinson‑White)',
      tirer: (e) => ({ kent: true, pr: 0.1, dureeP: e(0.08, 0.092), taille: e(0.72, 0.88) }),
      attendus: ['prCourt'],
      permis: [
        'qrsLarge',
        'qrsInter',
        'cornell',
        'sokolow',
        'grandRV1',
        'tNegatives',
        'sousDecalage',
        'susDecalage',
        'qNecrose',
        'axeGauche',
        'axeTresGauche',
        'blocGauche',
        'qtLong',
      ],
    },
    fibrillationPreexcitee: {
      nom: 'Fibrillation atriale préexcitée',
      tirer: (e) => ({
        oreillettes: 'fibrillation',
        kent: true,
        fc: e(185, 235),
        qtc: 0.39,
        taille: 0.8,
      }),
      attendus: ['tachycardie', 'irregulier', 'sansP'],
      permis: [...larges, ...axes, 'qrsInter', 'blocGauche', 'aspectDroit', 'qtLong', 'qtCourt'],
    },

    // ---------- Hypertrophies ----------
    atriumGauche: {
      nom: 'Hypertrophie atriale gauche',
      tirer: (e) => ({ atrium: 'atriumGauche', dureeP: e(0.128, 0.15), pr: e(0.16, 0.19) }),
      attendus: ['pLarge'],
      // La fin de P plonge d’un millimètre en V1, pendant au moins 40 ms.
      verifier: ({ p }) => p.V1.fin < -0.095 && p.V1.dureeNegative >= 0.04,
    },
    atriumDroit: {
      nom: 'Hypertrophie atriale droite',
      tirer: (e) => ({ atrium: 'atriumDroit', dureeP: e(0.088, 0.108) }),
      attendus: ['pHaute'],
    },
    ventriculeGauche: {
      nom: 'Hypertrophie ventriculaire gauche',
      tirer: (e) => ({
        patient: 'hypertrophieGauche',
        qrs: e(0.088, 0.099),
        taille: e(1.05, 1.3),
        t: 0.85,
      }),
      attendus: ['sokolow'],
      permis: ['cornell', 'tNegatives', 'sousDecalage', 'tPlates'],
    },
    ventriculeDroit: {
      nom: 'Hypertrophie ventriculaire droite',
      tirer: (e) => ({
        patient: 'hemiblocPosterieur',
        axeVise: e(108, 138),
        qrs: e(0.088, 0.099),
        qrsPlus: [
          {
            place: 0.42,
            large: 0.32,
            v: { V1: e(0.8, 1.2), V2: e(0.35, 0.6), V5: -0.35, V6: -0.35 },
          },
          {
            place: 0.72,
            large: 0.26,
            v: { V1: e(0.45, 0.7), V2: 0.2, V4: -0.2, V5: e(-0.8, -0.55), V6: e(-0.8, -0.55) },
          },
        ],
        tPar: { V1: 0.2, V2: 0.15, V3: 0.4 },
        tPlus: { V1: e(-0.25, -0.15), V2: e(-0.25, -0.14), V3: e(-0.15, -0.05) },
      }),
      attendus: ['axeDroit', 'grandRV1'],
      permis: ['tNegatives', 'tPlates', 'aspectDroit'],
      verifier: ({ d }) => d.V1.r > 0.7 && d.V1.r2 < 0.05 && d.V6.s < -0.25,
    },

    // ---------- Ions et médicaments ----------
    hyperkaliemie: {
      nom: 'Hyperkaliémie',
      tirer: (e) => ({ pointue: e(0.85, 1), qtc: e(0.37, 0.4) }),
      attendus: ['tPointues'],
    },
    hyperkaliemieGrave: {
      nom: 'Hyperkaliémie menaçante',
      tirer: (e) => ({
        fc: e(38, 52),
        p: 0,
        qrs: e(0.15, 0.19),
        pointue: 1,
        qtc: e(0.38, 0.42),
        axeVise: e(0, 80),
        // Tout le ventricule traîne : une onde S large, qui rejoint presque T.
        qrsPlus: [
          {
            place: 0.76,
            large: 0.3,
            v: lesion(
              e,
              { D1: -0.25, D2: -0.3, V1: -0.25, V2: -0.55, V3: -0.6, V4: -0.5, V5: -0.4, V6: -0.3 },
              e(0.8, 1.3),
            ),
          },
        ],
      }),
      attendus: ['qrsLarge', 'sansP'],
      permis: [...larges, 'bradycardie', 'qtLong', 'aspectDroit', 'blocGauche'],
      verifier: ({ d }) => Math.max(d.V2.t, d.V3.t, d.V4.t) > 0.8,
    },
    hypokaliemie: {
      nom: 'Hypokaliémie',
      tirer: (e) => ({
        fc: e(62, 80),
        t: e(0.12, 0.28),
        u: e(0.17, 0.26),
        st: lesion(
          e,
          { D1: -0.07, D2: -0.08, V2: -0.05, V3: -0.09, V4: -0.1, V5: -0.09, V6: -0.07 },
          1,
        ),
      }),
      attendus: ['sousDecalage', 'tPlates'],
      permis: ['tNegatives', 'qtLong'],
    },
    hypocalcemie: {
      nom: 'Hypocalcémie',
      tirer: (e) => ({ segment: e(1.9, 2.4), qtc: e(0.39, 0.41), fc: e(62, 82) }),
      attendus: ['qtLong'],
    },
    hypercalcemie: {
      nom: 'Hypercalcémie',
      tirer: (e) => ({ segment: e(0.15, 0.3), qtc: e(0.365, 0.385), fc: e(62, 84) }),
      attendus: ['qtCourt'],
    },
    qtLong: {
      nom: 'QT long',
      tirer: (e) => ({ qtc: e(0.495, 0.58), fc: e(58, 78) }),
      attendus: ['qtLong'],
    },
    digitaliques: {
      nom: 'Imprégnation digitalique',
      tirer: (e) => ({
        fc: e(56, 74),
        qtc: e(0.355, 0.375),
        t: 0.45,
        st: lesion(
          e,
          { D1: -0.09, D2: -0.12, V3: -0.05, V4: -0.13, V5: -0.16, V6: -0.13 },
          e(1.1, 1.4),
        ),
        formeSt: 'cupule',
      }),
      attendus: ['sousDecalage'],
      permis: ['qtCourt', 'tPlates', 'tNegatives'],
    },

    // ---------- Péricarde ----------
    pericardite: {
      nom: 'Péricardite aiguë',
      tirer(e) {
        const f = e(0.95, 1.35);
        return {
          fc: e(74, 98),
          st: lesion(
            e,
            { D1: 0.1, D2: 0.16, V1: 0.03, V2: 0.16, V3: 0.2, V4: 0.2, V5: 0.17, V6: 0.14 },
            f,
          ),
          pq: lesion(
            e,
            { D1: -0.05, D2: -0.09, V2: -0.05, V3: -0.06, V4: -0.08, V5: -0.08, V6: -0.07 },
            f,
          ),
        };
      },
      attendus: ['susDecalage'],
      // Diffus, sans miroir : seules aVR et V1 peuvent descendre.
      verifier: ({ d }) =>
        ['D1', 'D2', 'aVF', 'V4', 'V5', 'V6'].every((x) => d[x].j >= 0.07) &&
        ['D3', 'aVL', 'V2', 'V3'].every((x) => d[x].j > -0.03),
    },
    epanchement: {
      nom: 'Épanchement péricardique abondant',
      tirer: (e) => ({
        fc: e(102, 125),
        pr: 0.14,
        taille: e(0.28, 0.4),
        alternance: e(0.35, 0.5),
        dureeP: 0.09,
      }),
      attendus: ['microvoltage', 'tachycardie'],
      permis: ['tPlates'],
    },

    // ---------- Coronaires ----------
    susAnterieur: infarctus(
      'antéro-septo-apical',
      { D1: 0.02, D2: -0.04, V1: 0.13, V2: 0.36, V3: 0.42, V4: 0.24, V5: 0.03, V6: 0 },
      ['V1', 'V2', 'V3', 'V4'],
    ),
    susAnteroseptal: infarctus(
      'antéroseptal',
      { D1: 0.01, D2: -0.02, V1: 0.2, V2: 0.4, V3: 0.38, V4: 0.04, V5: -0.02, V6: -0.03 },
      ['V1', 'V2', 'V3'],
    ),
    susAnterieurEtendu: infarctus(
      'antérieur étendu',
      { D1: 0.2, D2: 0.0, V1: 0.13, V2: 0.38, V3: 0.48, V4: 0.42, V5: 0.32, V6: 0.22 },
      ['V1', 'V2', 'V3', 'V4', 'V5', 'V6', 'D1', 'aVL'],
      ['D3', 'aVF'],
    ),
    susInferieur: infarctus(
      'inférieur',
      { D1: -0.1, D2: 0.2, V1: 0.0, V2: -0.09, V3: -0.1, V4: -0.05, V5: 0.01, V6: 0.03 },
      ['D2', 'D3', 'aVF'],
      ['aVL', 'D1'],
      ['prLong'],
    ),
    // Le même, et la droite monte aussi : seules V3R et V4R le disent.
    susInferieurDroit: infarctus(
      'inférieur étendu au ventricule droit',
      { D1: -0.13, D2: 0.17, V1: 0.03, V2: -0.05, V3: -0.06, V4: -0.04, V5: 0.0, V6: 0.02 },
      ['D2', 'D3', 'aVF'],
      ['aVL', 'D1'],
      ['prLong'],
      (e) => ({ stDroit: e(0.12, 0.26) }),
    ),
    susLateral: infarctus(
      'latéral',
      { D1: 0.18, D2: 0.0, V1: -0.06, V2: -0.05, V3: 0.0, V4: 0.05, V5: 0.2, V6: 0.2 },
      ['D1', 'aVL', 'V5', 'V6'],
      ['D3', 'aVF'],
    ),
    // Vu de dos : sous-décalage de V1 à V3, grande onde R, T positive. Les dérivations V7 à V9 le montrent.
    susBasal: {
      nom: 'Syndrome coronarien aigu avec sus‑décalage, basal (postérieur)',
      tirer: (e) => ({
        st: lesion(
          e,
          { D1: -0.01, D2: 0.01, V1: -0.14, V2: -0.27, V3: -0.24, V4: -0.05, V5: 0.02, V6: 0.04 },
          e(1, 1.5),
        ),
        qrsPlus: [{ place: 0.42, large: 0.34, v: { V1: e(0.35, 0.6), V2: e(0.5, 0.8) } }],
        tPlus: { V1: 0.15, V2: 0.2, V3: 0.1 },
      }),
      attendus: ['sousDecalage'],
      permis: ['grandRV1', 'tPointues'],
      territoire: ['V1', 'V2', 'V3'],
      verifier: ({ d }) => ['V1', 'V2', 'V3'].every((x) => d[x].j <= -0.055 && d[x].t > 0),
    },
    sousDecalage: {
      nom: 'Syndrome coronarien aigu sans sus‑décalage, sous‑décalage de ST',
      tirer: (e) => ({
        fc: e(74, 98),
        st: lesion(
          e,
          { D1: -0.09, D2: -0.11, V2: -0.05, V3: -0.13, V4: -0.19, V5: -0.19, V6: -0.14 },
          e(1, 1.5),
        ),
        formeSt: 'horizontal',
        t: e(0.4, 0.8),
      }),
      attendus: ['sousDecalage'],
      permis: ['tNegatives', 'tPlates'],
      territoire: ['V3', 'V4', 'V5', 'V6'],
    },
    tNegatives: {
      nom: 'Syndrome coronarien aigu sans sus‑décalage, ondes T négatives',
      tirer: (e) => ({
        tPar: { V1: 0.3, V2: 0, V3: 0, V4: 0, V5: 0.1, V6: 0.3, D1: 0.3 },
        tPlus: lesion(
          e,
          { V1: -0.1, V2: -0.35, V3: -0.5, V4: -0.42, V5: -0.25, V6: -0.08 },
          e(0.8, 1.4),
        ),
      }),
      attendus: ['tNegatives'],
      permis: ['tPlates'],
      territoire: ['V2', 'V3', 'V4', 'V5'],
    },
    necroseInferieure: {
      nom: 'Séquelle d’infarctus inférieur',
      tirer: (e) => ({ patient: 'necroseInferieure', qrs: e(0.086, 0.1) }),
      attendus: ['qNecrose'],
      permis: ['tNegatives', 'tPlates'],
      territoire: ['D2', 'D3', 'aVF'],
      verifier: ({ d }, s) => s.q.D3 && s.q.aVF && !s.q.V4 && !s.q.V5 && !s.q.D1 && d.V2.r > 0.12,
    },
    necroseAnterieure: {
      nom: 'Séquelle d’infarctus antérieur',
      tirer: (e) => ({ patient: 'necroseAnterieure', qrs: e(0.086, 0.1) }),
      attendus: ['qNecrose'],
      permis: ['tNegatives', 'tPlates'],
      territoire: ['V1', 'V2', 'V3', 'V4'],
      verifier: (l, s) => s.q.V2 && s.q.V3 && !s.q.D3 && !s.q.aVF && !s.q.D2,
    },

    // ---------- Canaux et poumon ----------
    brugada: {
      nom: 'Syndrome de Brugada',
      tirer: (e) => ({
        st: { V1: e(0.24, 0.34), V2: e(0.29, 0.42), V3: e(0.03, 0.08) },
        formeSt: 'pente',
        tPar: { V1: 0, V2: 0, V3: 0.6 },
        tPlus: { V1: e(-0.28, -0.16), V2: e(-0.34, -0.2) },
        qrsPlus: [{ place: 0.9, large: 0.18, v: { V1: 0.12, V2: 0.14 } }],
      }),
      attendus: ['susDecalage'],
      permis: ['tNegatives', 'aspectDroit'],
      territoire: ['V1', 'V2'],
      verifier: ({ d }) =>
        ['V1', 'V2'].every((x) => d[x].j >= 0.2 && d[x].tFin < -0.08 && d[x].j60 < d[x].j) &&
        d.V4.j < 0.07,
    },
    emboliePulmonaire: {
      nom: 'Embolie pulmonaire : cœur pulmonaire aigu',
      tirer: (e) => ({
        fc: e(104, 126),
        pr: e(0.125, 0.15),
        dureeP: 0.088,
        qtc: e(0.38, 0.41),
        qrs: e(0.092, 0.099),
        axeVise: e(35, 70),
        // S en D1, Q en D3, et le ventricule droit qui finit en dernier.
        qrsPlus: [
          { place: 0.16, large: 0.17, v: { D1: 0.12, D2: -0.04 } },
          {
            place: 0.8,
            large: 0.24,
            v: { D1: e(-0.5, -0.32), D2: e(-0.12, 0), V1: e(0.1, 0.25), V5: -0.2, V6: -0.2 },
          },
        ],
        tPar: { D2: 0.5, V1: 0, V2: 0, V3: 0, V4: 0.2 },
        tPlus: {
          D1: 0.1,
          D2: -0.03,
          V1: e(-0.22, -0.12),
          V2: e(-0.3, -0.18),
          V3: e(-0.28, -0.16),
          V4: e(-0.16, -0.08),
        },
      }),
      attendus: ['tachycardie', 'tNegatives'],
      permis: ['aspectDroit', 'tPlates', 'axeDroit'],
      verifier: ({ d }) =>
        d.D1.s < -0.15 &&
        d.D3.q < -0.08 &&
        d.D3.t < -0.05 &&
        d.V1.tFin < -0.05 &&
        d.D3.dureeQ < 0.03,
    },

    // ---------- Stimulateur ----------
    stimulationAtriale: {
      nom: 'Électroentraînement atrial',
      tirer: (e) => ({ fc: e(60, 80), respiration: 0, spicules: 'atrial', pr: e(0.15, 0.19) }),
    },
    stimulationVentriculaire: {
      nom: 'Électroentraînement ventriculaire',
      tirer: (e) => ({
        patient: 'entraine',
        fc: e(66, 92),
        noeud: 'coupe',
        foyer: { fc: e(58, 74), origine: 'noeud' },
        spicules: 'ventriculaire',
        qrs: e(0.15, 0.185),
        qtc: e(0.38, 0.41),
      }),
      attendus: ['qrsLarge'],
      permis: [...larges, ...axes, 'aspectDroit', 'blocGauche', 'qtLong', 'bradycardie'],
    },
    stimulationDouble: {
      nom: 'Électroentraînement séquentiel, atrial puis ventriculaire',
      tirer: (e) => ({
        patient: 'entraine',
        fc: e(60, 80),
        respiration: 0,
        spicules: 'double',
        pr: e(0.15, 0.19),
        qrs: e(0.15, 0.185),
        qtc: e(0.38, 0.41),
      }),
      attendus: ['qrsLarge'],
      permis: [...larges, ...axes, 'aspectDroit', 'blocGauche', 'qtLong'],
    },
  };

  function infarctus(ou, profil, territoire, miroir = [], permis = [], enPlus = () => ({})) {
    return {
      nom: `Syndrome coronarien aigu avec sus‑décalage, ${ou}`,
      tirer(e) {
        const force = e(0.95, 1.5);
        return {
          fc: e(60, 96),
          formeSt: 'dome',
          st: lesion(e, profil, force),
          tPlus: Object.fromEntries(
            Object.entries(profil).map(([d, v]) => [d, 0.4 * Math.max(v, -0.1) * force]),
          ),
          ...enPlus(e),
        };
      },
      attendus: ['susDecalage'],
      permis: ['tPointues', 'sousDecalage', 'tNegatives', 'tPlates', ...permis],
      territoire,
      miroir,
      // Le territoire entier monte, le reste non ; le miroir descend.
      verifier: ({ d }, s) =>
        territoire.every((x) => s.sus[x] === true) &&
        Object.keys(d).every((x) => territoire.includes(x) || x === 'aVR' || s.sus[x] === false) &&
        miroir.every((x) => d[x].j <= -0.05),
    };
  }

  // ---------- Preuves ----------
  // Où toucher le tracé pour prouver chaque diagnostic : ce qu’il faut y voir, et dans quelles
  // dérivations (toutes si rien n’est dit).
  const membresBas = ['D2', 'D3', 'aVF'],
    preuves = {
      bradycardieSinusale: { RR: null },
      tachycardieSinusale: { RR: null },
      arretSinusal: { pause: null },
      blocSinoAtrial: { pause: null },
      bradycardieTachycardie: { pause: null },
      bav1: { PR: null },
      wenckebach: { PR: null, Pbloquee: null },
      mobitz2: { Pbloquee: null },
      bav21: { Pbloquee: null },
      bavHautDegre: { Pbloquee: null },
      bavCompletFin: { P: null },
      bavCompletLarge: { P: null },
      fibrillation: { RR: null },
      fibrillationBloquee: { ligne: null },
      flutter: { ligne: [...membresBas, 'V1'] },
      flutterVariable: { ligne: [...membresBas, 'V1'] },
      jonctionnelle: { RR: null },
      extrasystoleAtriale: { Pprecoce: null },
      extrasystoleBloquee: { Pprecoce: null, pause: null },
      blocFonctionnel: { Pprecoce: null },
      extrasystoleVentriculaire: { ventricule: null },
      tachycardieVentriculaire: { ventricule: null },
      fibrillationVentriculaire: { partout: null },
      asystolie: { partout: null },
      torsades: { torsade: null },
      blocDroit: { QRS: ['V1', 'V2', 'V6', 'D1'] },
      blocGauche: { QRS: ['V1', 'V2', 'V5', 'V6', 'D1', 'aVL'] },
      blocDroitIncomplet: { QRS: ['V1', 'V2', 'V6', 'D1'] },
      hemiblocAnterieur: { QRS: ['D1', 'aVL', ...membresBas] },
      hemiblocPosterieur: { QRS: ['D1', 'aVL', ...membresBas] },
      bifasciculaireAnterieur: { QRS: ['V1', 'V6', 'D1', 'aVL', ...membresBas] },
      bifasciculairePosterieur: { QRS: ['V1', 'V6', 'D1', 'aVL', ...membresBas] },
      preexcitation: { PR: null, QRS: null },
      fibrillationPreexcitee: { QRS: null, RR: null },
      atriumGauche: { P: [...membresBas, 'V1'] },
      atriumDroit: { P: membresBas },
      ventriculeGauche: { QRS: ['V1', 'V2', 'V3', 'V5', 'V6', 'aVL'] },
      ventriculeDroit: { QRS: ['V1', 'D1', 'V6'] },
      hyperkaliemie: { T: ['V2', 'V3', 'V4', 'V5', 'D2'] },
      hyperkaliemieGrave: { QRS: null, T: null },
      hypokaliemie: { T: null, ST: null },
      hypocalcemie: { QT: null },
      hypercalcemie: { QT: null },
      qtLong: { QT: null },
      digitaliques: { ST: ['D1', 'D2', 'V4', 'V5', 'V6'] },
      pericardite: { ST: ['D1', 'D2', 'aVF', 'V2', 'V3', 'V4', 'V5', 'V6'], PR: null },
      epanchement: { QRS: null },
      emboliePulmonaire: { QRS: ['D1', 'D3'], T: ['V1', 'V2', 'V3', 'D3'] },
      brugada: { ST: ['V1', 'V2'] },
      necroseInferieure: { QRS: ['D3', 'aVF', 'D2'] },
      necroseAnterieure: { QRS: ['V1', 'V2', 'V3', 'V4'] },
      tNegatives: { T: ['V2', 'V3', 'V4', 'V5'] },
      susBasal: { ST: ['V1', 'V2', 'V3', 'V7', 'V8', 'V9'] },
      susInferieurDroit: { ST: [...membresBas, 'V3R', 'V4R'] },
      stimulationAtriale: { spicule: null },
      stimulationVentriculaire: { spicule: null },
      stimulationDouble: { spicule: null },
    };
  for (const [nom, fiche] of Object.entries(cas))
    fiche.preuves = preuves[nom] ?? (fiche.territoire ? { ST: fiche.territoire } : {});

  // Les endroits du tracé qui prouvent un diagnostic : { derivation, de, a, quoi }.
  function zones({ coeur, reglages }, nom, duree = 10) {
    const { ondes, battements } = coeur,
      precede = (o) => battements.find((b) => b.t > o.debut && b.t - o.debut < 0.42 && b.pr),
      suivant = (b) => battements[battements.indexOf(b) + 1],
      P = ondes.filter((o) => o.genre === 'P'),
      rr = battements.filter(suivant).map((b) => [b.t, suivant(b).t]),
      long = Math.max(0, ...rr.filter(([d]) => d > 0 && d < duree - 1).map(([d, a]) => a - d)),
      ventriculaire = (b) => b.origine === 'droit' || b.origine === 'gauche',
      lire = {
        P: () => P.map((o) => [o.debut, o.fin]),
        PR: () => battements.filter((b) => b.pr && b.visible).map((b) => [b.t - b.pr, b.t]),
        QRS: () => battements.map((b) => [b.t, b.t + b.qrs]),
        ventricule: () => battements.filter(ventriculaire).map((b) => [b.t, b.t + b.qrs]),
        ST: () => battements.map((b) => [b.t + b.qrs, b.t + b.qrs + 0.45 * (b.qt - b.qrs)]),
        T: () => battements.map((b) => [b.t + b.qrs + 0.4 * (b.qt - b.qrs), b.t + b.qt]),
        QT: () => battements.map((b) => [b.t, b.t + b.qt]),
        RR: () => rr,
        pause: () => rr.filter(([d, a]) => a - d > long - 0.05),
        ligne: () => battements.filter(suivant).map((b) => [b.t + b.qrs, suivant(b).t]),
        Pbloquee: () => P.filter((o) => !precede(o)).map((o) => [o.debut, o.fin]),
        Pprecoce: () =>
          P.filter((o) => o.origine === 'ectopique').map((o) => [
            o.debut,
            Math.max(o.fin, (precede(o)?.t ?? 0) + (precede(o)?.qrs ?? 0)),
          ]),
        torsade: () => [[reglages.torsade.debut, reglages.torsade.fin]],
        partout: () => [[0, duree]],
        spicule: () =>
          ondes.filter((o) => o.genre === 'spicule').map((o) => [o.debut - 0.04, o.fin + 0.04]),
      };
    return Object.entries(cas[nom].preuves).flatMap(([quoi, ou]) =>
      lire[quoi]()
        .filter(([de, a]) => a > 0 && de < duree)
        .flatMap(([de, a]) =>
          (ou ?? ECG.derivations).map((derivation) => ({ derivation, de, a, quoi })),
        ),
    );
  }

  // Ce qui sort de l’ordinaire. Un signe ni attendu ni permis fait recommencer le tirage.
  const anomalies = [
    'tachycardie',
    'bradycardie',
    'irregulier',
    'sansP',
    'prLong',
    'prCourt',
    'qrsLarge',
    'qrsInter',
    'qtLong',
    'qtCourt',
    'axeGauche',
    'axeDroit',
    'axeExtreme',
    'pLarge',
    'pHaute',
    'sokolow',
    'cornell',
    'grandRV1',
    'aspectDroit',
    'blocGauche',
    'microvoltage',
    'susDecalage',
    'sousDecalage',
    'tNegatives',
    'tPlates',
    'tPointues',
    'qNecrose',
  ];
  // Un tracé conforme, ou null au bout de « essais » tirages.
  function tirer(
    noms,
    graine = Math.floor(Math.random() * 2 ** 31),
    // « avec » impose des réglages après ceux du cas ; « accepter » refuse un tirage conforme.
    { duree = 10, essais = 400, avec = () => ({}), accepter = () => true } = {},
  ) {
    const fiches = [noms].flat().map((n) => cas[n]),
      attendus = new Set(fiches.flatMap((f) => f.attendus ?? [])),
      permis = new Set(fiches.flatMap((f) => f.permis ?? []));
    for (let k = 0; k < essais; k++) {
      const g = (graine + k * 7919) % 2147483647,
        hasard = ECG.semer(g ^ 0x3c6ef372),
        e = (a, b) => a + (b - a) * hasard(),
        un = (l) => l[Math.floor(hasard() * l.length)],
        reglages = Object.assign(base(e), ...fiches.map((f) => f.tirer(e, un)), avec(e, un)),
        coeur = ECG.creer('sinusal', reglages, g).etendre(duree),
        lecture = ECG.lire(
          coeur,
          0,
          fiches.reduce((n, f) => (f.jusqua ? f.jusqua(reglages) : n), duree),
        ),
        signes = ECG.signes(lecture),
        conforme =
          fiches.some((f) => f.sansBattement) ||
          (anomalies.every((a) =>
            attendus.has(a)
              ? signes[a] === true
              : permis.has(a) || (!signes[a] && signes[a] !== null),
          ) &&
            fiches.every((f) => !f.verifier || f.verifier(lecture, signes)));
      const x = conforme && {
        noms: [noms].flat(),
        graine: g,
        essais: k + 1,
        reglages,
        coeur,
        lecture,
        signes,
      };
      if (x && accepter(x)) return x;
    }
    return null;
  }
  // Ce qui va ensemble chez un même patient. Le second réglage l’emporte sur le premier.
  const associations = [
    ['fibrillation', 'blocGauche'],
    ['fibrillation', 'blocDroit'],
    ['fibrillation', 'ventriculeGauche'],
    ['fibrillation', 'digitaliques'],
    ['fibrillation', 'extrasystoleVentriculaire'],
    ['flutterVariable', 'blocGauche'],
    ['bav1', 'blocDroit'],
    ['bav1', 'blocGauche'],
    ['bav1', 'hemiblocAnterieur'],
    ['bav1', 'bifasciculaireAnterieur'],
    ['mobitz2', 'blocDroit'],
    ['bav1', 'susInferieur'],
    ['bavCompletFin', 'susInferieur'],
    ['susInferieur', 'bradycardieSinusale'],
    ['susAnterieurEtendu', 'tachycardieSinusale'],
    ['fibrillation', 'susAnterieur'],
    ['atriumGauche', 'ventriculeGauche'],
    ['atriumDroit', 'ventriculeDroit'],
    ['extrasystoleVentriculaire', 'necroseAnterieure'],
    ['extrasystoleVentriculaire', 'hypokaliemie'],
    ['torsades', 'hypokaliemie'],
  ];
  Object.assign(ECG, { cas, associations, anomalies, zones, tirer });
})();
