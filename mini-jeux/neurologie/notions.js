'use strict';

// Les onze niveaux de La lésion : ce que l’on teste, où l’on peut couper, et ce qu’il faut en retenir.
//
// cadres : le patient montré ; « points » les endroits à examiner, « lieux » ceux où l’on peut couper.
// carte  : où l’on coupe, quand ce n’est pas sur le patient lui-même.
// notion.lieu(s) : la lésion, pour des signes du côté s. « phrase » et « plaintes » reçoivent les mots du côté.
const cotesMots = {
  G: { m: 'gauche', f: 'gauche', am: 'droit', af: 'droite' },
  D: { m: 'droit', f: 'droite', am: 'gauche', af: 'gauche' },
};
const TOUTES_BANDES = Array.from({ length: 11 }, (_, i) => `p-t${i + 2}`);
const RACINES_DU_BRAS = ['racine.C4', 'racine.C5', 'racine.C6', 'racine.C7', 'racine.C8T1'];
const NERFS_DU_BRAS = [
  'nerf.axillaire',
  'nerf.musculocutane',
  'nerf.radialBras',
  'nerf.medianPoignet',
  'nerf.ulnaireCoude',
  'nerf.ulnairePoignet',
];
const RACINES_DE_LA_JAMBE = ['racine.L2', 'racine.L3', 'racine.L4', 'racine.L5', 'racine.S1'];
const NERFS_DE_LA_JAMBE = ['nerf.femoral', 'nerf.cutaneLateral', 'nerf.fibulaire', 'nerf.tarse'];
const deuxCotes = (l) => l.flatMap((x) => [`${x}.G`, `${x}.D`]);
const memeCote = (id) => (s) => `${id}.${s}`,
  croise = (id) => (s) => `${id}.${LESION.autre(s)}`,
  milieu = (id) => () => id;

const LESIONS_DU_CERVEAU = [
  {
    id: 'sylvienG',
    nom: 'Artère sylvienne gauche',
    lieu: milieu('sylvien.G'),
    cote: 'D',
    retenir: 'Bras et bas du visage à droite, champ visuel droit, et la parole.',
    plaintes: () => [
      'Sa main droite est tombée d’un coup.',
      'Il a lâché son verre et ne finit plus ses phrases.',
    ],
    phrase: () => 'Artère sylvienne gauche : le bras et le visage du côté droit, plus la parole.',
  },
  {
    id: 'sylvienD',
    nom: 'Artère sylvienne droite',
    lieu: milieu('sylvien.D'),
    cote: 'G',
    retenir: 'Bras et bas du visage à gauche, et il ignore tout ce qui est à gauche.',
    plaintes: () => [
      'Sa main gauche pend, il dit que tout va bien.',
      'Il a laissé la moitié gauche de son assiette.',
    ],
    phrase: () =>
      'Artère sylvienne droite : le bras et le visage à gauche, et le côté gauche n’existe plus.',
  },
  {
    id: 'anterieure',
    nom: 'Artère cérébrale antérieure',
    lieu: croise('anterieure'),
    retenir: 'La jambe, presque seule, du côté opposé.',
    plaintes: (c) => [
      `Il traîne la jambe ${c.f} depuis ce matin.`,
      `Sa jambe ${c.f} ne le porte plus.`,
    ],
    phrase: (c) => `Artère cérébrale antérieure ${c.af} : la jambe ${c.f}, presque seule.`,
  },
  {
    id: 'posterieure',
    nom: 'Artère cérébrale postérieure',
    lieu: croise('posterieure'),
    retenir: 'La moitié du champ visuel, du côté opposé, sans paralysie.',
    plaintes: (c) => [
      `Il se cogne dans les portes, à ${c.f}.`,
      `Il a accroché une voiture qu’il n’avait pas vue.`,
    ],
    phrase: (c) =>
      `Artère cérébrale postérieure ${c.af} : tout ce qui est à ${c.f} a disparu, la force est là.`,
  },
  {
    id: 'capsule',
    nom: 'Capsule interne',
    lieu: croise('capsule'),
    retenir: 'Visage, bras et jambe à égalité, du côté opposé, et rien d’autre.',
    plaintes: (c) => [
      `Tout son côté ${c.m} est devenu lourd.`,
      `Bras et jambe ${c.f}s : plus rien ne répond.`
        .replace('droites', 'droits')
        .replace('gauches', 'gauches'),
    ],
    phrase: (c) =>
      `Capsule interne ${c.af} : visage, bras et jambe ${c.m}s à égalité, sans autre signe.`,
  },
  {
    id: 'thalamus',
    nom: 'Thalamus',
    lieu: croise('thalamus'),
    retenir: 'Toute la sensibilité d’une moitié du corps, du côté opposé, sans paralysie.',
    plaintes: (c) => [
      `Tout son côté ${c.m} est comme endormi.`,
      `Il ne sent plus l’eau chaude du côté ${c.m}.`,
    ],
    phrase: (c) =>
      `Thalamus ${c.am} : toute la sensibilité du côté ${c.m}, visage compris, et la force est là.`,
  },
  {
    id: 'cervelet',
    nom: 'Hémisphère du cervelet',
    lieu: memeCote('cervelet'),
    retenir: 'Geste maladroit du même côté : le cervelet ne croise pas.',
    plaintes: (c) => [
      `Sa main ${c.f} rate la poignée de la porte.`,
      `Il renverse tout de la main ${c.f}.`,
    ],
    phrase: (c) => `Cervelet ${c.m} : la main ${c.f} tremble vers sa cible, du même côté.`,
  },
];

const NIVEAUX = [
  {
    id: 'etages',
    nom: 'Les deux étages',
    morceau: 0,
    depart:
      'Du cerveau à la moelle, puis de la moelle au muscle. Coupé en haut : réflexes vifs (+++), l’orteil se lève. Coupé en bas : réflexes abolis (0), le muscle fond.',
    outils: ['bouger', 'marteau'],
    cadres: {
      corps: {
        points: ['visage', 'brasEntier', 'jambeEntiere', 'rTriceps', 'rGenou', 'rPlante'],
        lieux: [
          ...deuxCotes(['cortexBras', 'cortexJambe', 'plexusBras', 'plexusJambe']),
          'section.C4',
          'section.T6',
          'racinesBas',
        ],
      },
    },
    notions: [
      {
        id: 'cortexJambe',
        nom: 'Le cerveau, pour la jambe',
        lieu: croise('cortexJambe'),
        retenir: 'Une jambe, réflexes vifs, Babinski : le cerveau, près du milieu, côté opposé.',
        plaintes: (c) => [
          `Il traîne la jambe ${c.f}, raide comme un bâton.`,
          `Sa jambe ${c.f} ne plie plus bien.`,
        ],
        phrase: (c) => `Jambe ${c.f} raide, réflexes vifs : le cerveau ${c.am}, près du milieu.`,
      },
      {
        id: 'cortexBras',
        nom: 'Le cerveau, pour le bras',
        lieu: croise('cortexBras'),
        retenir: 'Bras et bouche, réflexes vifs : le cerveau, sur le côté, à l’opposé.',
        plaintes: (c) => [
          `Sa main ${c.f} ne tient plus rien.`,
          `Son bras ${c.m} reste collé au corps.`,
        ],
        phrase: (c) => `Bras ${c.m} et bouche, réflexes vifs : le bord du cerveau ${c.am}.`,
      },
      {
        id: 'dos',
        nom: 'La moelle du dos',
        lieu: milieu('section.T6'),
        retenir: 'Deux jambes raides, réflexes vifs, Babinski, et des bras normaux.',
        plaintes: () => [
          'Ses deux jambes sont raides, il ne marche plus.',
          'Il ne monte plus l’escalier, les jambes bloquent.',
        ],
        phrase: () => 'Deux jambes raides, réflexes vifs, bras normaux : la moelle, dans le dos.',
      },
      {
        id: 'racinesBas',
        nom: 'Les racines du bas du dos',
        lieu: milieu('racinesBas'),
        retenir: 'Deux jambes molles, réflexes abolis, pas de Babinski : la moelle est déjà finie.',
        plaintes: () => [
          'Ses deux jambes se dérobent, toutes molles.',
          'Il ne monte plus l’escalier, les jambes plient.',
        ],
        phrase: () =>
          'Deux jambes molles, réflexes abolis : les racines, sous la fin de la moelle.',
      },
      {
        id: 'cou',
        nom: 'La moelle du cou',
        lieu: milieu('section.C4'),
        retenir: 'Les quatre membres raides, réflexes vifs partout, visage normal.',
        plaintes: () => [
          'Ni ses bras ni ses jambes ne le portent.',
          'Il ne boutonne plus sa chemise et marche raide.',
        ],
        phrase: () => 'Quatre membres raides, visage normal : la moelle du cou.',
      },
      {
        id: 'nerfsBras',
        nom: 'Les fils du bras',
        lieu: memeCote('plexusBras'),
        retenir: 'Un bras mou qui fond, réflexe aboli, du même côté ; la bouche ne bouge pas.',
        plaintes: (c) => [
          `Son bras ${c.m} pend, tout maigre.`,
          `Sa main ${c.f} ne tient plus rien.`,
        ],
        phrase: (c) => `Bras ${c.m} fondu, réflexe aboli : ses propres fils, du même côté.`,
      },
      {
        id: 'nerfsJambe',
        nom: 'Les fils de la jambe',
        lieu: memeCote('plexusJambe'),
        retenir: 'Une jambe molle qui fond, réflexe aboli, du même côté, pas de Babinski.',
        plaintes: (c) => [
          `Sa jambe ${c.f} se dérobe, toute maigre.`,
          `Sa jambe ${c.f} ne le porte plus.`,
        ],
        phrase: (c) => `Jambe ${c.f} fondue, réflexe aboli : ses propres fils, du même côté.`,
      },
    ],
  },
  {
    id: 'hauteur',
    nom: 'Moelle : hauteur',
    morceau: 0,
    depart:
      'À la hauteur de la coupure, un réflexe manque ; au-dessous, tout est raide. T4 aux mamelons, T10 à l’ombilic ; après L1, il n’y a plus que des racines.',
    outils: ['bouger', 'piquer', 'marteau'],
    carte: 'rachis',
    cadres: {
      corps: {
        points: [
          'epaule',
          'tendre',
          'main',
          'hanche',
          'cheville',
          'pointe',
          'pEpaule',
          'pMajeur',
          ...TOUTES_BANDES,
          'pCuisse',
          'pJambe',
          'pPied',
          'pSelle',
          'rBiceps',
          'rTriceps',
          'rGenou',
          'rCheville',
          'rPlante',
        ],
        lieux: ['section.C5', 'section.C7', 'section.T4', 'section.T10', 'cone', 'queue'],
      },
    },
    notions: [
      {
        id: 't4',
        nom: 'T4, les mamelons',
        lieu: milieu('section.T4'),
        retenir: 'Plus rien ne sent sous les mamelons ; bras normaux, jambes raides.',
        plaintes: () => [
          'Ses jambes sont raides et sa poitrine est serrée.',
          'Il ne sent plus l’eau de la douche sur le ventre.',
        ],
        phrase: () => 'La piqûre s’arrête aux mamelons : T4.',
      },
      {
        id: 't10',
        nom: 'T10, l’ombilic',
        lieu: milieu('section.T10'),
        retenir: 'Plus rien ne sent sous l’ombilic ; jambes raides, réflexes vifs.',
        plaintes: () => [
          'Ses jambes sont raides, il ne sent plus sa ceinture.',
          'Il ne marche plus depuis deux jours.',
        ],
        phrase: () => 'La piqûre s’arrête à l’ombilic : T10.',
      },
      {
        id: 'c5',
        nom: 'C5, l’épaule',
        lieu: milieu('section.C5'),
        retenir:
          'Épaule fondue, réflexe bicipital aboli ; tout le reste au-dessous est raide et vif.',
        plaintes: () => [
          'Il ne lève plus les bras et marche raide.',
          'Ses quatre membres sont faibles.',
        ],
        phrase: () => 'Réflexe bicipital aboli, tout vif au-dessous : la coupure est en C5.',
      },
      {
        id: 'c7',
        nom: 'C7, le triceps',
        lieu: milieu('section.C7'),
        retenir: 'Épaule normale, réflexe tricipital aboli ; au-dessous, raide et vif.',
        plaintes: () => [
          'Il lève les bras mais ne pousse plus sur ses mains.',
          'Ses mains et ses jambes sont faibles.',
        ],
        phrase: () => 'Réflexe tricipital aboli, bicipital présent : la coupure est en C7.',
      },
      {
        id: 'cone',
        nom: 'Le cône terminal',
        lieu: milieu('cone'),
        retenir:
          'Selle insensible, achilléens abolis et Babinski : le bout de la moelle, en face de L1.',
        plaintes: () => [
          'Il n’arrive plus à uriner et ne sent plus la chaise.',
          'Il est tombé sur le dos : le siège est endormi.',
        ],
        phrase: () =>
          'Selle insensible et Babinski ensemble : la pointe de la moelle, le cône terminal.',
      },
      {
        id: 'queue',
        nom: 'La queue de cheval',
        lieu: milieu('queue'),
        retenir: 'Selle insensible, pieds mous, achilléens abolis, jamais de Babinski. Urgence.',
        plaintes: () => [
          'Il n’arrive plus à uriner et ne sent plus la chaise.',
          'Sciatique des deux côtés, le siège est endormi.',
        ],
        phrase: () =>
          'Selle insensible, pieds mous, pas de Babinski : la queue de cheval. Urgence.',
      },
    ],
  },
  {
    id: 'tranche',
    nom: 'Moelle : tranche',
    morceau: 0,
    depart:
      'La force passe sur le côté, la vibration à l’arrière, sans croiser. Le chaud et la piqûre croisent par le centre, puis passent à l’avant. Peins ce qui est abîmé.',
    outils: ['bouger', 'piquer', 'diapason'],
    carte: 'tranche',
    cadres: {
      corps: {
        points: [
          'brasEntier',
          'jambeEntiere',
          'pEpaule',
          'pMain',
          ...TOUTES_BANDES,
          'pCuisse',
          'pJambe',
          'pPied',
          'vMain',
          'vPied',
        ],
        lieux: [],
      },
    },
    notions: [
      {
        id: 'complete',
        nom: 'Toute la tranche',
        etage: 'T6',
        parties: () => ['cote', 'arriere', 'avantCote', 'corne'],
        retenir: 'Au-dessous, plus de force, plus de piqûre, plus de vibration, des deux côtés.',
        plaintes: () => ['Plus rien ne bouge ni ne sent sous la poitrine.'],
        phrase: () =>
          'Toute la tranche : force, piqûre et vibration disparaissent au-dessous, des deux côtés.',
      },
      {
        id: 'demi',
        nom: 'Une moitié (Brown-Séquard)',
        etage: 'T6',
        demi: true,
        parties: () => ['cote', 'arriere', 'avantCote', 'corne'],
        retenir: 'Force et vibration perdues du côté coupé, chaud et piqûre de l’autre.',
        plaintes: (c) => [`Sa jambe ${c.f} est faible, l’autre ne sent plus l’eau chaude.`],
        phrase: (c) =>
          `Moitié ${c.f} : force et vibration à ${c.f}, piqûre à ${c.af}. Syndrome de Brown-Séquard.`,
      },
      {
        id: 'centre',
        nom: 'Le centre (syringomyélie)',
        etage: 'cou',
        parties: () => ['centre'],
        retenir:
          'Une cavité au milieu ne coupe que les fils du chaud qui croisent : bras et épaules, en pèlerine.',
        plaintes: () => ['Il se brûle les mains en cuisine sans le sentir.'],
        phrase: () =>
          'Le centre : seuls le chaud et la piqûre des bras manquent, en pèlerine. Syringomyélie.',
      },
      {
        id: 'avant',
        nom: 'L’avant (artère spinale antérieure)',
        etage: 'T6',
        parties: () => ['cote', 'avantCote', 'corne', 'centre'],
        retenir: 'Force et piqûre perdues, vibration gardée : l’arrière a sa propre artère.',
        plaintes: () => ['Ses jambes ont lâché d’un coup après l’opération de l’aorte.'],
        phrase: () =>
          'Tout sauf l’arrière : la vibration reste. Artère spinale antérieure bouchée.',
      },
      {
        id: 'arriere',
        nom: 'L’arrière (cordons postérieurs)',
        etage: 'T6',
        parties: () => ['arriere'],
        retenir:
          'Vibration et position perdues, force et piqûre gardées : il tombe les yeux fermés.',
        plaintes: () => ['Dans le noir, il ne sait plus où sont ses pieds.'],
        phrase: () =>
          'L’arrière seul : la vibration et la position manquent, la force et la piqûre restent.',
      },
      {
        id: 'arriereCotes',
        nom: 'L’arrière et les côtés (vitamine B12)',
        etage: 'T6',
        parties: () => ['arriere', 'cote'],
        retenir:
          'Vibration perdue et jambes raides, piqûre gardée : sclérose combinée, manque de vitamine B12.',
        plaintes: () => ['Il marche raide et ne sait plus où sont ses pieds.'],
        phrase: () =>
          'L’arrière et les côtés, la piqûre reste : sclérose combinée, il manque de vitamine B12.',
      },
    ],
  },
  {
    id: 'racinesBras',
    nom: 'Racines du bras',
    morceau: 1,
    depart:
      'De haut en bas, les racines descendent le bras, puis remontent : C5 l’épaule, C6 le pouce, C7 le majeur, C8 et T1 le petit doigt.',
    outils: ['bouger', 'piquer', 'marteau'],
    cadres: {
      bras: {
        points: [
          'epaule',
          'plier',
          'tendre',
          'ecarter',
          'poignet',
          'pEpaule',
          'pDehors',
          'pDedans',
          'pPouce',
          'pMajeur',
          'pPetit',
          'rBiceps',
          'rTriceps',
          'rRadial',
          'rUlnaire',
        ],
        lieux: RACINES_DU_BRAS,
      },
    },
    notions: [
      {
        id: 'c5',
        nom: 'C5',
        lieu: memeCote('racine.C5'),
        retenir: 'Écarter le bras ; épaule ; réflexe bicipital.',
        plaintes: () => ['La douleur part du cou et s’arrête à l’épaule.'],
        phrase: () =>
          'C5 : il n’écarte plus le bras, l’épaule est endormie, réflexe bicipital aboli.',
      },
      {
        id: 'c6',
        nom: 'C6',
        lieu: memeCote('racine.C6'),
        retenir: 'Plier le coude ; pouce ; réflexe stylo-radial.',
        plaintes: () => [
          'La douleur part du cou et descend dans la main.',
          'Un doigt est endormi depuis un mois.',
        ],
        phrase: () =>
          'C6 : il plie mal le coude, le pouce est endormi, réflexe stylo-radial aboli.',
      },
      {
        id: 'c7',
        nom: 'C7',
        lieu: memeCote('racine.C7'),
        retenir: 'Tendre le coude et relever le poignet ; majeur ; réflexe tricipital.',
        plaintes: () => [
          'La douleur part du cou et descend dans la main.',
          'Un doigt est endormi depuis un mois.',
        ],
        phrase: () =>
          'C7 : il ne tend plus le coude, le majeur est endormi, réflexe tricipital aboli.',
      },
      {
        id: 'c8',
        nom: 'C8 et T1',
        lieu: memeCote('racine.C8T1'),
        retenir:
          'Écarter les doigts ; petit doigt et bord interne ; avec Horner, penser au sommet du poumon.',
        plaintes: () => [
          'La douleur part du cou et descend dans la main.',
          'Un doigt est endormi depuis un mois.',
        ],
        phrase: () =>
          'C8 et T1 : il n’écarte plus les doigts, le petit doigt et le bord interne sont endormis.',
      },
    ],
  },
  {
    id: 'racinesJambe',
    nom: 'Racines de la jambe',
    morceau: 1,
    depart:
      'L3 le devant de la cuisse, L4 le bord interne de la jambe, L5 le dessus du pied et le gros orteil, S1 le petit orteil et la plante.',
    outils: ['bouger', 'piquer', 'marteau'],
    cadres: {
      jambe: {
        points: [
          'genou',
          'releve',
          'pointe',
          'pDehors',
          'pDevant',
          'pJambeDedans',
          'pJambeDehors',
          'pDos',
          'pBord',
          'pPlante',
          'rGenou',
          'rTalon',
        ],
        lieux: RACINES_DE_LA_JAMBE,
      },
    },
    notions: [
      {
        id: 'l5',
        nom: 'L5',
        lieu: memeCote('racine.L5'),
        retenir: 'Relever le pied ; dos du pied et gros orteil ; aucun réflexe perdu.',
        plaintes: () => [
          'La douleur part du dos et descend jusqu’au pied.',
          'Il accroche le tapis avec le pied.',
        ],
        phrase: () =>
          'L5 : il ne relève plus le pied, le dos du pied est endormi, les deux réflexes sont là.',
      },
      {
        id: 's1',
        nom: 'S1',
        lieu: memeCote('racine.S1'),
        retenir: 'Pousser sur la pointe ; petit orteil et plante ; réflexe achilléen.',
        plaintes: () => [
          'La douleur part du dos et descend jusqu’au pied.',
          'Il ne tient plus sur la pointe.',
        ],
        phrase: () =>
          'S1 : il ne pousse plus sur la pointe, le petit orteil est endormi, achilléen aboli.',
      },
      {
        id: 'l4',
        nom: 'L4',
        lieu: memeCote('racine.L4'),
        retenir:
          'Tendre le genou et relever un peu le pied ; bord interne de la jambe ; réflexe rotulien.',
        plaintes: () => [
          'La douleur part du dos et passe devant la cuisse.',
          'Son genou lâche dans les escaliers.',
        ],
        phrase: () =>
          'L4 : le genou lâche, le bord interne de la jambe est endormi, rotulien aboli.',
      },
      {
        id: 'l3',
        nom: 'L3',
        lieu: memeCote('racine.L3'),
        retenir: 'Tendre le genou ; devant de la cuisse ; réflexe rotulien.',
        plaintes: () => [
          'La douleur part du dos et passe devant la cuisse.',
          'Son genou lâche dans les escaliers.',
        ],
        phrase: () => 'L3 : le genou lâche, le devant de la cuisse est endormi, rotulien aboli.',
      },
    ],
  },
  {
    id: 'nerfs',
    nom: 'Nerfs coincés',
    morceau: 1,
    depart:
      'Un nerf se coince toujours aux mêmes endroits : poignet, coude, bras, genou, cheville, aine. Seul ce qui est après l’endroit coincé est perdu.',
    outils: ['bouger', 'piquer'],
    cadres: {
      bras: {
        points: [
          'epaule',
          'tendre',
          'ecarter',
          'pouce',
          'poignet',
          'doigts',
          'pEpaule',
          'pDehors',
          'pPouce',
          'pMajeur',
          'pPetit',
          'pDosPouce',
          'pDosPetit',
        ],
        lieux: NERFS_DU_BRAS,
      },
      jambe: {
        points: [
          'genou',
          'releve',
          'dedans',
          'pDehors',
          'pDevant',
          'pJambeDehors',
          'pDos',
          'pPlante',
        ],
        lieux: NERFS_DE_LA_JAMBE,
      },
    },
    notions: [
      {
        id: 'median',
        nom: 'Médian au poignet (canal carpien)',
        cadre: 'bras',
        lieu: memeCote('nerf.medianPoignet'),
        retenir: 'Pouce, index, majeur côté paume, surtout la nuit ; le petit doigt est épargné.',
        plaintes: () => ['Des fourmis le réveillent la nuit, il secoue la main.'],
        phrase: () =>
          'Médian au poignet, le canal carpien : les trois premiers doigts, pas le petit.',
      },
      {
        id: 'ulnaireCoude',
        nom: 'Ulnaire au coude',
        cadre: 'bras',
        lieu: memeCote('nerf.ulnaireCoude'),
        retenir: 'Petit doigt et dos de la main côté petit doigt ; il n’écarte plus les doigts.',
        plaintes: () => ['Il travaille accoudé et sa main maigrit.'],
        phrase: () => 'Ulnaire au coude : petit doigt endormi, dos de la main compris.',
      },
      {
        id: 'radial',
        nom: 'Radial au bras',
        cadre: 'bras',
        lieu: memeCote('nerf.radialBras'),
        retenir: 'La main tombe ; il tend encore le coude ; dos de la main côté pouce.',
        plaintes: () => ['Il a dormi le bras sur une chaise, la main ne répond plus.'],
        phrase: () => 'Radial au bras : la main tombe, mais le coude se tend encore.',
      },
      {
        id: 'fibulaire',
        nom: 'Fibulaire au genou',
        cadre: 'jambe',
        lieu: memeCote('nerf.fibulaire'),
        retenir: 'Il ne relève plus le pied ; il le tourne encore en dedans.',
        plaintes: () => ['Il a gardé un plâtre serré, le pied accroche.'],
        phrase: () =>
          'Fibulaire, sous le genou : le pied ne se relève plus, mais tourne encore en dedans.',
      },
      {
        id: 'cutaneLateral',
        nom: 'Cutané latéral de la cuisse',
        cadre: 'jambe',
        lieu: memeCote('nerf.cutaneLateral'),
        retenir:
          'Une plaque endormie sur le côté de la cuisse, aucune faiblesse : ceinture trop serrée.',
        plaintes: () => ['Sa ceinture serre et la cuisse brûle.'],
        phrase: () =>
          'Nerf cutané latéral, à l’aine : une plaque sur la cuisse, sans aucune faiblesse.',
      },
      {
        id: 'ulnairePoignet',
        nom: 'Ulnaire au poignet (canal de Guyon)',
        cadre: 'bras',
        lieu: memeCote('nerf.ulnairePoignet'),
        retenir: 'Comme au coude, mais le dos de la main sent encore.',
        plaintes: () => ['Il fait beaucoup de vélo, sa main maigrit.'],
        phrase: () =>
          'Ulnaire au poignet : même main, mais le dos sent encore. Son rameau est parti avant.',
      },
      {
        id: 'tarse',
        nom: 'Tibial à la cheville',
        cadre: 'jambe',
        lieu: memeCote('nerf.tarse'),
        retenir: 'La plante du pied brûle, aucun mouvement du pied n’est perdu.',
        plaintes: () => ['Son pied brûle après la marche.'],
        phrase: () =>
          'Tibial, derrière la cheville : la plante est endormie, le pied bouge normalement.',
      },
    ],
  },
  {
    id: 'racineOuNerf',
    nom: 'Racine ou nerf ?',
    morceau: 1,
    depart:
      'Une racine nourrit plusieurs nerfs. Cherche ce qu’elle donne ailleurs : pied en dedans pour L5, triceps pour C7, avant-bras pour C6 et C8.',
    outils: ['bouger', 'piquer', 'marteau'],
    cadres: {
      bras: {
        points: [
          'plier',
          'tendre',
          'ecarter',
          'pouce',
          'poignet',
          'pDehors',
          'pDedans',
          'pPouce',
          'pMajeur',
          'pPetit',
          'pDosPouce',
          'pDosPetit',
          'rBiceps',
          'rTriceps',
          'rRadial',
          'rUlnaire',
        ],
        lieux: [...RACINES_DU_BRAS.slice(1), ...NERFS_DU_BRAS],
      },
      jambe: {
        points: [
          'genou',
          'releve',
          'dehors',
          'dedans',
          'pointe',
          'bassin',
          'pJambeDedans',
          'pJambeDehors',
          'pDos',
          'pBord',
          'pPlante',
          'rGenou',
          'rTalon',
        ],
        lieux: [...RACINES_DE_LA_JAMBE.slice(1), ...NERFS_DE_LA_JAMBE],
      },
    },
    notions: [
      {
        id: 'l5',
        nom: 'Racine L5',
        cadre: 'jambe',
        lieu: memeCote('racine.L5'),
        retenir: 'Pied tombant, et il ne le tourne plus en dedans ; le bassin bascule.',
        plaintes: () => ['Son pied accroche le tapis.', 'Il lève haut le genou pour marcher.'],
        phrase: () =>
          'Racine L5 : le pied ne tourne plus en dedans et le bassin bascule. Le fibulaire ne fait pas cela.',
      },
      {
        id: 'fibulaire',
        nom: 'Nerf fibulaire',
        cadre: 'jambe',
        lieu: memeCote('nerf.fibulaire'),
        retenir: 'Pied tombant, mais il le tourne encore en dedans ; bassin droit.',
        plaintes: () => ['Son pied accroche le tapis.', 'Il lève haut le genou pour marcher.'],
        phrase: () =>
          'Nerf fibulaire : le pied tourne encore en dedans, le bassin tient. L5 est donc intacte.',
      },
      {
        id: 'c7',
        nom: 'Racine C7',
        cadre: 'bras',
        lieu: memeCote('racine.C7'),
        retenir: 'Main tombante, et il ne tend plus le coude ; réflexe tricipital aboli.',
        plaintes: () => ['Sa main tombe quand il tend le bras.'],
        phrase: () => 'Racine C7 : le triceps lâche aussi et le majeur est endormi côté paume.',
      },
      {
        id: 'radial',
        nom: 'Nerf radial au bras',
        cadre: 'bras',
        lieu: memeCote('nerf.radialBras'),
        retenir: 'Main tombante, mais il tend encore le coude ; réflexe tricipital présent.',
        plaintes: () => ['Sa main tombe quand il tend le bras.'],
        phrase: () =>
          'Nerf radial au bras : le triceps marche encore, il est servi plus haut. C7 est intacte.',
      },
      {
        id: 'c8',
        nom: 'Racines C8 et T1',
        cadre: 'bras',
        lieu: memeCote('racine.C8T1'),
        retenir: 'Petit doigt et bord interne de l’avant-bras ; le pouce faiblit aussi.',
        plaintes: () => ['Son petit doigt est endormi et sa main maigrit.'],
        phrase: () =>
          'Racines C8 et T1 : l’avant-bras est endormi aussi, et le pouce ne pince plus.',
      },
      {
        id: 'ulnaire',
        nom: 'Nerf ulnaire au coude',
        cadre: 'bras',
        lieu: memeCote('nerf.ulnaireCoude'),
        retenir: 'Petit doigt endormi, mais l’avant-bras sent et le pouce pince encore.',
        plaintes: () => ['Son petit doigt est endormi et sa main maigrit.'],
        phrase: () => 'Nerf ulnaire : l’endormissement s’arrête au poignet, le pouce pince encore.',
      },
      {
        id: 'c6',
        nom: 'Racine C6',
        cadre: 'bras',
        lieu: memeCote('racine.C6'),
        retenir:
          'Pouce, dos compris, et avant-bras ; réflexe stylo-radial aboli ; il plie mal le coude.',
        plaintes: () => ['Son pouce est endormi.'],
        phrase: () =>
          'Racine C6 : l’avant-bras est endormi aussi, le coude plie mal, stylo-radial aboli.',
      },
      {
        id: 'median',
        nom: 'Nerf médian au poignet',
        cadre: 'bras',
        lieu: memeCote('nerf.medianPoignet'),
        retenir: 'Pouce, index et majeur côté paume ; l’avant-bras et le dos de la main sentent.',
        plaintes: () => ['Son pouce est endormi.'],
        phrase: () =>
          'Nerf médian au poignet : la paume seule, l’avant-bras sent et les réflexes sont là.',
      },
    ],
  },
  {
    id: 'partout',
    nom: 'Partout à la fois',
    morceau: 2,
    depart:
      'Tous les fils sont malades, au même étage. Depuis la moelle : cellule motrice, racines, ganglion, bout du nerf, jonction, muscle.',
    outils: ['bouger', 'piquer', 'marteau'],
    carte: 'chaine',
    cadres: {
      corps: {
        points: [
          'epaule',
          'main',
          'hanche',
          'pointe',
          'yeux',
          'pMain',
          'pCuisse',
          'pPied',
          'rTriceps',
          'rGenou',
          'rCheville',
          'rPlante',
        ],
        lieux: [
          'diffus.motoneurone',
          'diffus.racines',
          'diffus.ganglion',
          'diffus.longueur',
          'diffus.jonction',
          'diffus.muscle',
        ],
      },
    },
    notions: [
      {
        id: 'longueur',
        nom: 'Le bout des nerfs (polyneuropathie)',
        lieu: milieu('diffus.longueur'),
        retenir:
          'Les fils les plus longs d’abord : pieds, en chaussettes, achilléens abolis. Diabète, alcool.',
        plaintes: () => [
          'Il a l’impression de marcher sur du coton.',
          'Ses pieds sont endormis, comme dans des chaussettes.',
        ],
        phrase: () =>
          'Le bout des nerfs les plus longs : des chaussettes, achilléens abolis. Polyneuropathie.',
      },
      {
        id: 'racines',
        nom: 'Les racines (Guillain-Barré)',
        lieu: milieu('diffus.racines'),
        retenir:
          'Quatre membres mous, près comme loin, tous les réflexes abolis. Surveiller le souffle.',
        plaintes: () => [
          'La faiblesse est montée des jambes aux bras en une semaine.',
          'Après une diarrhée, ses quatre membres ont lâché.',
        ],
        phrase: () => 'Les racines de tous les étages, réflexes abolis partout : Guillain-Barré.',
      },
      {
        id: 'jonction',
        nom: 'La jonction (myasthénie)',
        lieu: milieu('diffus.jonction'),
        retenir: 'Force qui s’épuise, paupières qui tombent ; réflexes et piqûre normaux.',
        plaintes: () => [
          'Le matin tout va bien, le soir il voit double.',
          'Il doit se reposer entre deux bouchées.',
        ],
        phrase: () =>
          'La jonction s’épuise à l’effort, réflexes et sensibilité normaux : myasthénie.',
      },
      {
        id: 'muscle',
        nom: 'Le muscle (myopathie)',
        lieu: milieu('diffus.muscle'),
        retenir: 'Épaules et hanches faibles, extrémités fortes ; réflexes et piqûre normaux.',
        plaintes: () => [
          'Il ne se relève plus d’une chaise sans les mains.',
          'Il n’arrive plus à se coiffer.',
        ],
        phrase: () =>
          'Le muscle lui-même : épaules et hanches, la piqûre et les réflexes sont normaux.',
      },
      {
        id: 'motoneurone',
        nom: 'La cellule motrice (SLA)',
        lieu: milieu('diffus.motoneurone'),
        retenir:
          'Muscles fondus ET réflexes vifs, piqûre normale : sclérose latérale amyotrophique.',
        plaintes: () => [
          'Ses mains fondent et ses muscles sautillent.',
          'Il maigrit des mains et trébuche.',
        ],
        phrase: () => 'Fonte et réflexes vifs ensemble, sans perte de sensibilité : SLA.',
      },
      {
        id: 'ganglion',
        nom: 'Le ganglion (neuronopathie sensitive)',
        lieu: milieu('diffus.ganglion'),
        retenir: 'La piqûre manque partout, près comme loin, réflexes abolis, force intacte.',
        plaintes: () => [
          'Il ne sent plus rien, ni les mains ni les cuisses.',
          'Il lâche les objets dès qu’il ne les regarde plus.',
        ],
        phrase: () => 'Le ganglion : la sensibilité seule, partout, avec une force intacte.',
      },
    ],
  },
  {
    id: 'cerveau',
    nom: 'Le cerveau',
    morceau: 2,
    depart:
      'Il commande l’autre côté : au milieu, la jambe ; au bord, le bras, le visage et la parole ; à l’arrière, la vue ; au fond, tout à la fois. Le cervelet ne croise pas.',
    outils: ['bouger', 'piquer', 'parler'],
    carte: 'cerveau',
    cadres: {
      corps: {
        points: [
          'visage',
          'brasEntier',
          'jambeEntiere',
          'pJoue',
          'pMain',
          'pTronc',
          'pJambeTout',
          'dBouche',
          'dDoigt',
        ],
        lieux: deuxCotes([
          'anterieure',
          'sylvien',
          'posterieure',
          'capsule',
          'thalamus',
          'cervelet',
        ]),
      },
    },
    notions: LESIONS_DU_CERVEAU,
  },
  {
    id: 'tronc',
    nom: 'Tronc cérébral',
    morceau: 2,
    depart:
      'Le visage est malade d’un côté, le corps de l’autre : le grand fil croise plus bas. Le nerf donne l’étage : III en haut, VII au milieu, IX et X en bas.',
    outils: ['bouger', 'piquer', 'parler'],
    carte: 'tronc',
    cadres: {
      corps: {
        points: [
          'visage',
          'yeux',
          'brasEntier',
          'jambeEntiere',
          'pJoue',
          'pMain',
          'pTronc',
          'pJambeTout',
          'dBouche',
        ],
        lieux: deuxCotes([
          'capsule',
          'pedoncule',
          'nerf.III',
          'pontMedian',
          'nerf.VII',
          'cervelet',
          'bulbeMedian',
          'bulbeLateral',
        ]),
      },
    },
    rappels: LESIONS_DU_CERVEAU.filter((x) => ['capsule', 'cervelet'].includes(x.id)),
    notions: [
      {
        id: 'weber',
        nom: 'Le pédoncule (Weber)',
        lieu: memeCote('pedoncule'),
        retenir: 'III du côté de la lésion, bras et jambe de l’autre côté.',
        plaintes: (c) => [`Un œil s’est fermé et son côté ${c.am} a lâché.`],
        phrase: (c) => `Pédoncule ${c.m} : le III à ${c.f}, le corps à ${c.af}. Syndrome de Weber.`,
      },
      {
        id: 'millard',
        nom: 'Le pont (Millard-Gubler)',
        lieu: memeCote('pontMedian'),
        retenir: 'VII du côté de la lésion, front compris, bras et jambe de l’autre côté.',
        plaintes: (c) => [`Son visage est tombé et son côté ${c.am} a lâché.`],
        phrase: (c) =>
          `Pont ${c.m} : le VII à ${c.f}, le corps à ${c.af}. Syndrome de Millard-Gubler.`,
      },
      {
        id: 'wallenberg',
        nom: 'Le bulbe, sur le côté (Wallenberg)',
        lieu: memeCote('bulbeLateral'),
        retenir:
          'Visage, Horner, voix et maladresse du côté de la lésion ; chaud et piqûre du corps de l’autre côté ; aucune paralysie.',
        plaintes: () => ['Grand vertige, il avale de travers.', 'Tout tourne et sa voix a changé.'],
        phrase: (c) =>
          `Bulbe ${c.m} : visage et main maladroite à ${c.f}, chaud du corps à ${c.af}. Wallenberg.`,
      },
      {
        id: 'vii',
        nom: 'Le nerf VII seul',
        lieu: memeCote('nerf.VII'),
        retenir:
          'Front et bouche paralysés du même côté, corps normal : paralysie faciale périphérique.',
        plaintes: () => ['Il s’est réveillé le visage de travers.'],
        phrase: (c) => `Nerf VII ${c.m}, sorti du tronc : front et bouche, le corps va bien.`,
      },
      {
        id: 'iii',
        nom: 'Le nerf III seul',
        lieu: memeCote('nerf.III'),
        retenir:
          'Paupière tombée, œil en dehors, pupille large, corps normal : chercher un anévrisme.',
        plaintes: () => ['Un œil s’est fermé, avec un grand mal de tête.'],
        phrase: (c) =>
          `Nerf III ${c.m}, sorti du tronc : l’œil seul. Pupille large : anévrisme à chercher.`,
      },
    ],
  },
  {
    id: 'garde',
    nom: 'La garde',
    morceau: 2,
    garde: true,
    depart:
      'Quatre patients attendent. Un seul est en danger : celui qui peut perdre ses jambes, ses sphincters, son souffle ou son cerveau. Lequel ?',
    outils: [],
    cadres: { corps: { points: [], lieux: [] } },
    // Ceux qui peuvent attendre, et pourquoi.
    calmes: [
      ['nerf.medianPoignet', 'un canal carpien'],
      ['nerf.ulnaireCoude', 'un nerf ulnaire coincé au coude'],
      ['nerf.radialBras', 'un nerf radial comprimé au bras'],
      ['nerf.cutaneLateral', 'une plaque de peau endormie, sans faiblesse'],
      ['nerf.VII', 'une paralysie faciale périphérique, à traiter dans les trois jours'],
      ['racine.S1', 'une sciatique S1 d’un seul côté, la selle sent'],
      ['diffus.longueur', 'une polyneuropathie, installée depuis longtemps'],
    ],
    notions: [
      {
        id: 'moelle',
        nom: 'La moelle comprimée',
        lieu: () => (Math.random() < 0.5 ? 'section.T4' : 'section.T10'),
        retenir:
          'Niveau sensitif et jambes raides : IRM de toute la moelle, puis décompression en urgence.',
        phrase: () =>
          'Niveau sensitif et jambes raides : moelle comprimée. IRM et chirurgie en urgence.',
      },
      {
        id: 'queue',
        nom: 'La queue de cheval',
        lieu: milieu('queue'),
        retenir:
          'Selle insensible des deux côtés : IRM et chirurgie en urgence, avant l’incontinence.',
        phrase: () => 'Selle insensible : queue de cheval. IRM et chirurgie sans attendre.',
      },
      {
        id: 'guillain',
        nom: 'Le Guillain-Barré',
        lieu: milieu('diffus.racines'),
        retenir:
          'Quatre membres mous sans réflexe : mesurer la capacité vitale, le souffle peut lâcher.',
        phrase: () =>
          'Quatre membres mous, réflexes abolis : Guillain-Barré. Mesure sa capacité vitale.',
      },
      {
        id: 'avc',
        nom: 'L’artère sylvienne bouchée',
        lieu: (s) => croise('sylvien')(s),
        retenir:
          'Bras, visage, parole ou regard d’un côté : IRM, puis déboucher l’artère au plus vite.',
        phrase: () =>
          'Bras et visage du même côté : artère sylvienne bouchée. IRM, puis déboucher l’artère.',
      },
      {
        id: 'crise',
        nom: 'La crise de myasthénie',
        lieu: milieu('diffus.jonction'),
        retenir:
          'Voix nasonnée, fausses routes, force qui s’épuise : réanimation, le souffle peut lâcher.',
        phrase: () => 'Voix nasonnée et force qui s’épuise : crise de myasthénie. Réanimation.',
      },
    ],
  },
];

// ---------- Les mots ----------
const NOMS_LIEUX = {
  cortexBras: 'le bord du cerveau %m',
  cortexJambe: 'le milieu du cerveau %m',
  plexusBras: 'les fils du bras %m',
  plexusJambe: 'les fils de la jambe %f',
  racinesBas: 'les racines du bas du dos',
  'section.C4': 'la moelle du cou',
  'section.T6': 'la moelle du dos',
  'section.C5': 'la moelle en C5',
  'section.C7': 'la moelle en C7',
  'section.T4': 'la moelle en T4',
  'section.T10': 'la moelle en T10',
  cone: 'le cône terminal',
  queue: 'la queue de cheval',
  'racine.C8T1': 'les racines C8 et T1',
  'nerf.axillaire': 'le nerf axillaire, à l’épaule',
  'nerf.musculocutane': 'le nerf musculo-cutané, au bras',
  'nerf.radialBras': 'le nerf radial, au bras',
  'nerf.medianPoignet': 'le nerf médian, au poignet',
  'nerf.ulnaireCoude': 'le nerf ulnaire, au coude',
  'nerf.ulnairePoignet': 'le nerf ulnaire, au poignet',
  'nerf.femoral': 'le nerf fémoral, à l’aine',
  'nerf.cutaneLateral': 'le nerf cutané latéral, à l’aine',
  'nerf.fibulaire': 'le nerf fibulaire, sous le genou',
  'nerf.tarse': 'le nerf tibial, à la cheville',
  'nerf.III': 'le nerf III %m',
  'nerf.VII': 'le nerf VII %m',
  'diffus.motoneurone': 'la cellule motrice',
  'diffus.racines': 'les racines',
  'diffus.ganglion': 'le ganglion',
  'diffus.longueur': 'le bout du nerf',
  'diffus.jonction': 'la jonction',
  'diffus.muscle': 'le muscle',
  anterieure: 'l’artère cérébrale antérieure %f',
  sylvien: 'l’artère sylvienne %f',
  posterieure: 'l’artère cérébrale postérieure %f',
  capsule: 'la capsule interne %f',
  thalamus: 'le thalamus %m',
  cervelet: 'le cervelet %m',
  pedoncule: 'le pédoncule %m',
  pontMedian: 'le pont, à %f',
  bulbeMedian: 'le bulbe, au milieu, à %f',
  bulbeLateral: 'le bulbe, sur le côté %m',
};
const accorder = (texte, s) =>
  texte.replaceAll('%m', cotesMots[s]?.m ?? '').replaceAll('%f', cotesMots[s]?.f ?? '');
function nomLieu(id) {
  const s = /\.([GD])$/.exec(id)?.[1],
    base = id.replace(/\.[GD]$/, ''),
    nom = NOMS_LIEUX[base] ?? base.replace('racine.', 'la racine ');
  return accorder(nom, s);
}
const majuscule = (t) => t[0].toUpperCase() + t.slice(1);

// Ce que chaque signe veut dire : le geste, ou l’endroit.
const GESTES = {
  epaule: 'écarter le bras %m',
  coude: 'plier le coude %m',
  triceps: 'tendre le coude %m',
  poignet: 'relever le poignet %m',
  doigtsLeve: 'tendre les doigts à %f',
  serrer: 'serrer le poing %m',
  ecarter: 'écarter les doigts à %f',
  pouce: 'pincer avec le pouce %m',
  hanche: 'monter la cuisse %f',
  genou: 'tendre le genou %m',
  releve: 'relever le pied %m',
  dehors: 'tourner le pied %m en dehors',
  dedans: 'tourner le pied %m en dedans',
  bassin: 'tenir le bassin droit',
  pointe: 'pousser sur la pointe du pied %m',
};
const ENDROITS = {
  cou: 'sur le cou à %f',
  epaule: 'sur l’épaule %f',
  avantBrasDehors: 'sur l’avant-bras %m, côté pouce',
  avantBrasDedans: 'sur l’avant-bras %m, côté petit doigt',
  poucePaume: 'sur le pouce %m',
  pouceDos: 'sur le dos de la main %f, côté pouce',
  majeurPaume: 'sur le majeur %m',
  majeurDos: 'sur le dos de la main %f',
  petitDoigt: 'sur le petit doigt %m',
  dosMainDedans: 'sur le dos de la main %f, côté petit doigt',
  t4: 'aux mamelons',
  t10: 'à l’ombilic',
  aine: 'à l’aine',
  cuisseDehors: 'sur le côté de la cuisse %f',
  cuisseDevant: 'devant la cuisse %f',
  jambeDedans: 'sur le bord interne de la jambe %f',
  jambeDehors: 'sur le bord externe de la jambe %f',
  dosPied: 'sur le dos du pied %m',
  bordPied: 'sur le petit orteil %m',
  plante: 'sous le pied %m',
  selle: 'sur la selle',
};
const TENDONS = {
  bicipital: 'bicipital',
  styloradial: 'stylo-radial',
  tricipital: 'tricipital',
  ulnopronateur: 'ulno-pronateur',
  rotulien: 'rotulien',
  achilleen: 'achilléen',
};
const etatReflexe = (v) => (v < 0 ? 'aboli' : v > 0 ? 'vif' : 'normal');
const endroit = (z) => ENDROITS[z] ?? (/^t\d/.test(z) ? `en ${z.toUpperCase()}` : '');

// Ce qui distingue deux patients, en une phrase : « ici » la coupure du joueur, puis « ton patient ».
// Un bras ou une jambe seuls à l’écran : le côté ne se dit pas. « base » : le geste qui l’a montré.
const GESTES_LARGES = {
  brasEntier: 'lever le bras %m',
  jambeEntiere: 'lever la jambe %f',
  main: 'serrer la main %f',
  cheville: 'relever le pied %m',
};
const PEAUX_LARGES = {
  pMain: 'sur le bras %m',
  pTronc: 'sur le tronc à %f',
  pJambeTout: 'sur la jambe %f',
  pAvantBras: 'sur l’avant-bras %m',
  vMain: 'à la main %f',
  vPied: 'au pied %m',
};
const ECARTS = {
  'visage.front': [
    'le front serait paralysé aussi à %f. Celui de ton patient se plisse.',
    'le front se plisserait encore. Celui de ton patient est lisse à %f.',
  ],
  'visage.bouche': [
    'la bouche tomberait à %f. Pas chez ton patient.',
    'la bouche resterait droite à %f. Chez ton patient, elle tombe.',
  ],
  'visage.peau': [
    'la joue %f ne sentirait plus. Ton patient la sent.',
    'la joue %f sentirait encore. Ton patient ne la sent plus.',
  ],
  'oeil.III': [
    'l’œil %m se fermerait, pupille large. Pas chez ton patient.',
    'l’œil %m resterait ouvert. Chez ton patient, il est fermé, pupille large.',
  ],
  'oeil.Horner': [
    'la paupière %f baisserait, pupille serrée. Pas chez ton patient.',
    'la pupille %f serait normale. Chez ton patient, elle est serrée.',
  ],
  'oeil.fatigue': [
    'les paupières tomberaient à l’effort. Pas chez ton patient.',
    'les paupières tiendraient. Chez ton patient, elles tombent à l’effort.',
  ],
  adresse: [
    'la main %f raterait sa cible. Celle de ton patient vise juste.',
    'la main %f viserait juste. Celle de ton patient tremble.',
  ],
  champ: [
    'on ne verrait plus à %f. Ton patient voit des deux côtés.',
    'on verrait encore à %f. Ton patient n’y voit plus.',
  ],
  voix: [
    'la voix changerait. Celle de ton patient est claire.',
    'la voix resterait claire. Celle de ton patient a changé.',
  ],
  parole: [
    'la parole serait coupée. Ton patient parle bien.',
    'la parole serait normale. Ton patient cherche ses mots.',
  ],
  neglige: [
    'le côté gauche serait ignoré. Pas chez ton patient.',
    'le côté gauche compterait encore. Ton patient l’ignore.',
  ],
};
function direEcart(cle, vrai, ici, sansCote, base) {
  const [genre, nom, c] = cle.split('.'),
    s = [c, nom].find((x) => x === 'G' || x === 'D') ?? '',
    mots = (t) =>
      (sansCote ? t.replace(/ à %f| %[mf]/g, '') : accorder(t, s)).replace(/ {2,}/g, ' ');
  if (genre === 'force') {
    if (ici && vrai)
      return ici === 'fonte'
        ? 'le muscle fondrait. Chez ton patient, il est raide.'
        : 'le muscle resterait raide. Chez ton patient, il a fondu.';
    const g = mots(GESTES_LARGES[base] ?? GESTES[nom]);
    return ici
      ? `on n’arriverait plus à ${g}. Ton patient y arrive.`
      : `on arriverait encore à ${g}. Ton patient n’y arrive plus.`;
  }
  if (genre === 'chaud' || genre === 'position') {
    const quoi = genre === 'chaud' ? 'la piqûre' : 'la vibration',
      ou = mots(PEAUX_LARGES[base] ?? endroit(nom));
    return ici
      ? `on ne sentirait plus ${quoi} ${ou}. Ton patient la sent.`
      : `on sentirait encore ${quoi} ${ou}. Ton patient ne la sent plus.`;
  }
  if (genre === 'reflexe')
    return `le réflexe ${mots(`${TENDONS[nom]} %m`)} serait ${etatReflexe(ici)}. Chez ton patient, il est ${etatReflexe(vrai)}.`;
  if (genre === 'babinski')
    return ici
      ? 'le gros orteil se lèverait (Babinski). Pas chez ton patient.'
      : 'l’orteil se baisserait. Chez ton patient, il se lève (Babinski).';
  return mots((ECARTS[`${genre}.${nom}`] ?? ECARTS[genre])[ici ? 0 : 1]);
}
// Le signe le plus parlant entre deux patients passe devant.
const POIDS = [
  [/^visage\.front/, 12],
  [/^parole/, 11],
  [/^oeil/, 10],
  [/^chaud\.selle/, 10],
  [/^force\.dedans/, 10],
  [/^chaud\.dosMainDedans/, 10],
  [/^force\.(triceps|bassin)/, 9],
  [/^babinski/, 9],
  [/^chaud\.avantBras/, 8],
  [/^(champ|adresse|voix)/, 8],
  [/^position/, 7],
  [/^reflexe/, 7],
  [/^visage/, 6],
  [/^force/, 5],
  [/^chaud/, 4],
  [/^neglige/, 3], // se voit mal côte à côte : le bras ou le visage le montrent mieux
];
const poidsDe = (cle) => POIDS.find(([r]) => r.test(cle))?.[1] ?? 1;

// Ce que l’on lit après avoir touché un endroit.
function direSigne(point, e, sansCote) {
  const s = point.cote,
    mal = point.cles.filter((k) => e[k]).sort((a, b) => poidsDe(b) - poidsDe(a)),
    mots = (t) =>
      (sansCote ? t.replace(/ à %f| %[mf]/g, '') : accorder(t, s)).replace(/ {2,}/g, ' '),
    cle = mal[0] ?? point.cles[0],
    [genre, nom] = cle.split('.'),
    v = e[cle];
  const force = {
    raide: 'faible et raide',
    fonte: 'faible, muscle fondu',
    fatigue: 'tient, puis lâche',
    0: 'oui',
  };
  if (point.base === 'brasEntier' || point.base === 'jambeEntiere') {
    const quoi = point.base === 'brasEntier' ? 'Bras %m' : 'Jambe %f';
    if (genre === 'adresse') return `${mots(quoi)} : fort, mais tremble vers sa cible`;
    return `${mots(quoi)} : ${v ? force[v] : 'force normale'}`;
  }
  switch (genre) {
    case 'force':
      return `${majuscule(mots(GESTES[nom]))} : ${force[v]}`;
    case 'chaud':
      return `Piqûre ${mots(point.base === 'pTronc' ? 'sur le tronc à %f' : point.base === 'pMain' ? 'sur le bras %m' : point.base === 'pJambeTout' ? 'sur la jambe %f' : endroit(nom))} : ${v ? 'rien' : 'sentie'}`;
    case 'position':
      return `Vibration ${mots(point.base === 'vMain' ? 'à la main %f' : 'au pied %m')} : ${v ? 'rien' : 'sentie'}`;
    case 'reflexe':
      return `Réflexe ${mots(`${TENDONS[nom]} %m`)} : ${v < 0 ? 'aboli (0)' : v > 0 ? 'vif (+++)' : 'normal (+)'}`;
    case 'babinski':
      return `Plante ${mots('%f')} grattée : ${v ? 'l’orteil se lève, Babinski' : 'l’orteil se baisse, normal'}`;
    case 'visage':
      if (nom === 'peau') return `Piqûre sur la joue ${mots('%f')} : ${v ? 'rien' : 'sentie'}`;
      if (!v) return 'Front et bouche : normaux';
      return nom === 'front'
        ? 'Front et bouche paralysés du même côté'
        : 'Bouche tombante, front normal';
    case 'oeil':
      if (!v) return 'Yeux et pupilles : normaux';
      return {
        III: 'Paupière fermée, œil en dehors, pupille large',
        Horner: 'Paupière un peu basse, pupille serrée',
        fatigue: 'Les paupières tombent à l’effort',
      }[nom];
    case 'champ':
    case 'neglige':
      return e.neglige && s === 'G'
        ? 'Doigt à gauche : il l’ignore, comme tout le côté gauche'
        : `Doigt à ${mots('%f') || cotesMots[s].f} : ${e[`champ.${s}`] ? 'pas vu' : 'vu'}`;
    default:
      return e.parole
        ? 'Il cherche ses mots'
        : e.voix
          ? 'Voix nasonnée, il avale de travers'
          : 'Parole normale';
  }
}
if (typeof module !== 'undefined')
  module.exports = { NIVEAUX, direEcart, direSigne, nomLieu, poidsDe };
