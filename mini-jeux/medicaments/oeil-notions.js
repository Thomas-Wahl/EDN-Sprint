'use strict';

// Les quatre niveaux de « L’œil sous pression » : ce qu’on demande, ce qu’on répond, ce qu’il faut retenir.
// genre : « lieu » (toucher l’endroit où il agit), « signe » (retrouver la goutte d’après l’œil), « patient »
// (atteindre la cible), « crise » (angle fermé). Sources : HAS 2022 et Vidal (glaucome), RCP, La Revue du praticien
// (fermeture de l’angle) ; détail dans contenu-pression-oeil.md, au même endroit que les contrôles.

// ---------- 1. Où agit‑il ? ----------
const LIEUX_OEIL = [
  {
    id: 'beta',
    nom: 'Bêtabloquant',
    retenir: 'Le corps ciliaire fabrique moins d’eau.',
    phrase: 'le corps ciliaire fabrique près d’un tiers d’eau en moins.',
  },
  {
    id: 'anhydrase',
    nom: 'Inhibiteur de l’anhydrase carbonique',
    retenir: 'Le corps ciliaire fabrique moins d’eau, faute de bicarbonate.',
    phrase: 'sans bicarbonate, le corps ciliaire fabrique moins d’eau.',
  },
  {
    id: 'alpha2',
    nom: 'Agoniste alpha‑2',
    retenir: 'Moins d’eau fabriquée, et un peu plus par la petite sortie.',
    phrase: 'moins d’eau fabriquée, et un peu plus par la voie uvéosclérale.',
  },
  {
    id: 'prosta',
    nom: 'Analogue des prostaglandines',
    retenir: 'Il ouvre la petite sortie, la voie uvéosclérale.',
    phrase: 'la petite sortie, la voie uvéosclérale, s’élargit.',
  },
  {
    id: 'pilo',
    nom: 'Parasympathomimétique',
    retenir: 'Le muscle ciliaire se contracte et ouvre le trabéculum.',
    phrase: 'le muscle ciliaire tire et ouvre le trabéculum, la grande sortie.',
  },
  {
    id: 'osmotique',
    nom: 'Osmotique',
    retenir: 'Le sang, plus concentré, attire l’eau du vitré.',
    phrase: 'le sang, plus concentré, attire l’eau du vitré.',
  },
  {
    id: 'cortico',
    nom: 'Corticoïde',
    retenir: 'En quelques semaines, il encrasse le trabéculum.',
    phrase: 'en quelques semaines, il encrasse le trabéculum : l’eau sort mal.',
  },
  {
    id: 'mydria',
    nom: 'Mydriatique sur un angle étroit',
    retenir: 'L’iris relâché bouche le trabéculum : c’est la crise.',
    phrase: 'l’iris se tasse et bouche le trabéculum : c’est la crise.',
    contexte: 'L’angle de cet œil est étroit.',
  },
].map((n) => ({ ...n, id: `lieu-${n.id}`, classe: n.id, genre: 'lieu' }));

// Ce qui se passe à chaque endroit : dit après une erreur, sans donner la réponse.
const ICI = {
  ciliaire: 'Ici, le corps ciliaire fabrique l’eau.',
  trabeculum: 'Ici, l’eau sort par la grande porte, le trabéculum.',
  uveo: 'Ici passe la petite sortie, entre les fibres du muscle.',
  vitre: 'Ici, l’eau du vitré est presque immobile.',
};

// ---------- 2. Quelle goutte a fait ça ? ----------
// groupes : la première réponse, lue sur l’eau ; puis la classe, lue sur le patient.
const GROUPES_OEIL = {
  moins: { nom: 'Moins d’eau fabriquée', classes: ['beta', 'anhydrase', 'alpha2'] },
  mieux: { nom: 'L’eau sort mieux', classes: ['prosta', 'pilo'] },
  mal: { nom: 'L’eau sort mal', classes: ['cortico', 'mydria'] },
};
// signes : pouls, potassium, plainte, et « yeux », ce qui change sur l’œil (REGARD.oeil). « trace » : ce que la
// classe laisse, dit quand on la choisit à tort.
const SIGNES_OEIL = [
  {
    id: 'beta',
    molecules: ['Timolol', 'Cartéolol'],
    retenir: 'Le pouls ralentit, les bronches se serrent.',
    trace: 'Un bêtabloquant ralentit le pouls',
    pouls: [44, 50],
    plaintes: ['Essoufflé dans l’escalier', 'Fatigué au moindre effort'],
    phrase: 'pouls lent, il est passé dans le sang. Appuyer sur le coin de l’œil l’évite.',
  },
  {
    id: 'anhydrase',
    molecules: ['Acétazolamide'],
    retenir: 'En comprimé : fourmillements, potassium bas.',
    trace:
      'Un inhibiteur de l’anhydrase carbonique fait baisser le potassium et fourmiller les doigts',
    potassium: ['2,9', '3,0', '3,1'],
    plaintes: ['Des fourmis dans les doigts'],
    phrase: 'en comprimé, il fait fuir le potassium et fourmiller les doigts.',
  },
  {
    id: 'alpha2',
    molecules: ['Brimonidine'],
    retenir: 'Bouche sèche, envie de dormir.',
    trace: 'Un agoniste alpha‑2 endort et sèche la bouche',
    plaintes: ['Bouche sèche, envie de dormir'],
    essentielle: true,
    yeux: { somnole: true },
    phrase: 'il sèche la bouche et endort, comme la clonidine.',
  },
  {
    id: 'prosta',
    molecules: ['Latanoprost', 'Bimatoprost', 'Travoprost'],
    retenir: 'Cils plus longs, iris plus foncé.',
    trace: 'Une prostaglandine allonge les cils et fonce l’iris',
    plaintes: ['On remarque son regard'],
    yeux: { cils: 50, fonce: 1 },
    phrase: 'les cils ont poussé et l’iris a foncé.',
  },
  {
    id: 'pilo',
    molecules: ['Pilocarpine'],
    retenir: 'Pupille serrée, mal au front, la nuit paraît noire.',
    trace: 'La pilocarpine serre la pupille',
    plaintes: ['Mal au front, voit mal la nuit'],
    yeux: { pupille: 8 },
    phrase: 'la pupille est toute petite, le muscle ciliaire tire.',
  },
  {
    id: 'cortico',
    molecules: ['Dexaméthasone'],
    retenir: 'La pression monte en silence, le cristallin se trouble.',
    trace: 'Un corticoïde fait monter la pression en silence et trouble le cristallin',
    plaintes: ['Voit comme à travers un voile'],
    yeux: { opaque: true },
    phrase: 'la pression monte en silence, et le cristallin se trouble.',
  },
  {
    id: 'mydria',
    molecules: ['Atropine', 'Tropicamide'],
    retenir: 'Pupille large. Si l’angle est étroit, il se ferme.',
    trace: 'Un mydriatique ouvre grand la pupille',
    plaintes: ['Très mal à l’œil, vomit', 'Voit des halos, très mal à l’œil'],
    yeux: { pupille: 42, rouge: true, voile: true },
    phrase: 'la pupille est large, et l’angle, étroit, s’est fermé.',
  },
].map((n) => ({
  ...n,
  id: `signe-${n.id}`,
  classe: n.id,
  genre: 'signe',
  nom: OEIL.CLASSES[n.id].nom,
}));

// ---------- 3. Atteins la cible ----------
// interdit : les classes dangereuses pour lui ; « torts » : ce qu’elles lui feraient, et l’organe qui souffre.
// dits : la maladie, telle quelle ; « caches » : la même, à deviner d’après une ordonnance ou un examen.
// recus : ce qu’il prend déjà. « avec » : une seconde maladie, tirée au sort, qui ne laisse qu’une bonne goutte.
const SANS_BETA = ['asthme', 'bloc', 'coeur'];
const PATIENTS_OEIL = [
  {
    id: 'sain',
    nom: 'Aucune autre maladie',
    interdit: [],
    dits: ['Aucune maladie'],
    caches: ['Aucune maladie'],
    seul: true,
    retenir: 'Prostaglandine ou bêtabloquant : les seules à atteindre −25 % sans aide.',
  },
  {
    id: 'asthme',
    nom: 'Asthme, BPCO',
    interdit: ['beta'],
    dits: ['Asthme', 'BPCO'],
    caches: ['Salbutamol, béclométasone inhalés', 'Tiotropium inhalé chaque matin'],
    torts: {
      beta: ['poumons', 'Même en goutte, il passe dans le sang : ses bronches se ferment.'],
    },
    retenir: 'Jamais de bêtabloquant, même en goutte.',
  },
  {
    id: 'bloc',
    nom: 'Bloc, pouls trop lent',
    interdit: ['beta'],
    dits: ['Bloc auriculo‑ventriculaire', 'Pouls à 44 au repos'],
    caches: ['ECG : une onde P sur deux reste seule', 'Pose d’un pacemaker en discussion'],
    torts: {
      beta: ['coeur', 'Même en goutte, il ralentit encore ce cœur : il peut s’arrêter.'],
    },
    retenir: 'Jamais de bêtabloquant : le cœur ralentit encore.',
  },
  {
    id: 'coeur',
    nom: 'Insuffisance cardiaque instable',
    interdit: ['beta'],
    dits: ['Insuffisance cardiaque instable'],
    caches: ['Œdème du poumon la semaine dernière'],
    torts: {
      beta: ['coeur', 'Même en goutte, il affaiblit ce cœur déjà débordé.'],
    },
    retenir: 'Pas de bêtabloquant tant que le cœur n’est pas équilibré.',
  },
  {
    id: 'grossesse',
    nom: 'Dernier trimestre de grossesse',
    interdit: ['prosta'],
    dits: ['Enceinte de 8 mois'],
    caches: ['Accouchement prévu dans 5 semaines'],
    seul: true,
    enceinte: true,
    torts: {
      prosta: [
        'ventre',
        'Au dernier trimestre, une prostaglandine est interdite : elle peut contracter l’utérus.',
      ],
    },
    retenir: 'Pas de prostaglandine au dernier trimestre.',
  },
  {
    id: 'sulfamides',
    nom: 'Allergie aux sulfamides',
    interdit: ['anhydrase'],
    dits: ['Allergie aux sulfamides'],
    caches: ['Syndrome de Lyell sous cotrimoxazole'],
    recus: ['prosta'],
    avec: SANS_BETA,
    torts: {
      anhydrase: [
        'peau',
        'Un inhibiteur de l’anhydrase carbonique est un sulfamide : l’allergie recommence.',
      ],
    },
    retenir: 'L’inhibiteur de l’anhydrase carbonique est un sulfamide.',
  },
  {
    id: 'imao',
    nom: 'IMAO ou tricyclique',
    interdit: ['alpha2'],
    dits: ['Antidépresseur tricyclique', 'Antidépresseur IMAO'],
    caches: ['Clomipramine chaque soir', 'Iproniazide depuis un an'],
    recus: ['prosta'],
    avec: SANS_BETA,
    torts: {
      alpha2: [
        'tension',
        'Avec un IMAO ou un tricyclique, un agoniste alpha‑2 est interdit : la tension se dérègle.',
      ],
    },
    retenir: 'Jamais d’agoniste alpha‑2 avec un IMAO ou un tricyclique.',
  },
  {
    id: 'bebe',
    nom: 'Moins de 2 ans',
    interdit: ['alpha2', 'beta'],
    dits: ['8 mois, né avec un glaucome', '14 mois, opération dans 3 jours'],
    caches: ['Gros yeux larmoyants depuis la naissance'],
    plus: ['Ancien prématuré, pauses respiratoires'],
    recus: ['prosta'],
    bebe: true,
    torts: {
      alpha2: [
        'sommeil',
        'Avant 2 ans, un agoniste alpha‑2 endort au point de couper la respiration.',
      ],
      beta: [
        'sommeil',
        'Un bêtabloquant peut provoquer d’autres pauses respiratoires chez cet enfant.',
      ],
    },
    retenir: 'Jamais d’agoniste alpha‑2 avant 2 ans.',
  },
  {
    id: 'deux',
    nom: 'Ni prostaglandine, ni bêtabloquant',
    interdit: ['prosta'],
    dits: ['Œil enflammé sous latanoprost'],
    caches: ['Latanoprost arrêté : uvéite'],
    avec: SANS_BETA,
    torts: {
      prosta: ['', 'Il a déjà essayé : une prostaglandine enflamme son œil.'],
    },
    retenir: 'Une seule ne suffit plus : on associe les deux autres.',
  },
].map((n) => ({ torts: {}, recus: [], ...n, id: `patient-${n.id}`, genre: 'patient' }));
// Des maladies sans conséquence ici : le patient réel en a toujours.
const SANS_EFFET = [
  'Hypothyroïdie : lévothyroxine',
  'Cholestérol : atorvastatine',
  'Goutte : allopurinol',
  'Reflux : oméprazole',
  'Hypertension : ramipril',
  'Arthrose : paracétamol',
  'Diabète : metformine',
];

// ---------- 4. La crise ----------
// temps : « debut » (faire tomber la pression), « oeil » (ne pas oublier l’autre œil), « laser » (éviter la suivante).
const CRISES_OEIL = [
  {
    id: 'simple',
    nom: 'La crise, sans autre maladie',
    temps: 'debut',
    interdit: [],
    dits: ['Aucune maladie'],
    caches: ['Aucune maladie'],
    seul: true,
    retenir: 'Acétazolamide ou mannitol dans la veine, tout de suite.',
  },
  {
    id: 'sulfamides',
    nom: 'La crise et l’allergie aux sulfamides',
    temps: 'debut',
    interdit: ['acetazolamide'],
    dits: ['Allergie aux sulfamides'],
    caches: ['Syndrome de Lyell sous cotrimoxazole'],
    tort: ['acetazolamide', 'L’acétazolamide est un sulfamide : l’allergie recommence.'],
    retenir: 'Mannitol : l’acétazolamide est un sulfamide.',
  },
  {
    id: 'potassium',
    nom: 'La crise et le potassium bas',
    temps: 'debut',
    interdit: ['acetazolamide'],
    dits: ['Potassium à 2,8'],
    caches: ['Crampes, ondes U à l’ECG'],
    tort: ['acetazolamide', 'L’acétazolamide fait encore fuir le potassium : trouble du rythme.'],
    retenir: 'Mannitol : l’acétazolamide ferait encore baisser le potassium.',
  },
  {
    id: 'coeur',
    nom: 'La crise et le cœur débordé',
    temps: 'debut',
    interdit: ['mannitol'],
    dits: ['Insuffisance cardiaque instable'],
    caches: ['Œdème du poumon la semaine dernière'],
    tort: ['mannitol', 'Le mannitol remplit d’abord les vaisseaux : ce cœur se noie.'],
    retenir: 'Acétazolamide : le mannitol remplirait un cœur déjà débordé.',
  },
  {
    id: 'oeil',
    nom: 'L’autre œil',
    temps: 'oeil',
    interdit: [],
    dits: ['Perfusion en cours'],
    caches: ['Perfusion en cours'],
    seul: true,
    retenir: 'Pilocarpine dans l’œil sain aussi : son angle est le même.',
  },
  {
    id: 'laser',
    nom: 'Éviter la prochaine crise',
    temps: 'laser',
    interdit: [],
    dits: ['Pression redescendue, cornée claire'],
    caches: ['Pression redescendue, cornée claire'],
    seul: true,
    retenir: 'Laser dans les deux yeux : un trou dans l’iris, et l’eau passe.',
  },
].map((n) => ({ ...n, id: `crise-${n.id}`, genre: 'crise' }));
const GESTES_OEIL = {
  acetazolamide: 'Acétazolamide',
  mannitol: 'Mannitol',
  pilocarpine: 'Pilocarpine',
  laser: 'Laser',
};
const COTES_OEIL = { malade: 'L’œil en crise', sain: 'L’autre œil', deux: 'Les deux yeux' };

const NIVEAUX_OEIL = [
  {
    id: 'lieu',
    nom: 'Où agit‑il ?',
    depart: 'L’œil fabrique de l’eau et la laisse sortir. Touche l’endroit où le médicament agit.',
    morceau: 0,
    notions: LIEUX_OEIL,
    taille: 12,
  },
  {
    id: 'signe',
    nom: 'Quelle goutte ?',
    depart:
      'Un œil a changé depuis son traitement. Lis l’eau, puis le patient, et nomme la classe.',
    morceau: 1,
    notions: SIGNES_OEIL,
    taille: 12,
  },
  {
    id: 'patient',
    nom: 'Atteins la cible',
    depart: 'Choisis la goutte qui descend la pression jusqu’à la cible, sans danger pour lui.',
    morceau: 2,
    notions: PATIENTS_OEIL,
    taille: 12,
  },
  {
    id: 'crise',
    nom: 'La crise',
    depart: 'L’angle vient de se fermer. Choisis le geste, puis l’œil.',
    morceau: 3,
    notions: CRISES_OEIL,
    taille: 11,
  },
];
NIVEAUX_OEIL.forEach((n, i) => {
  if (i) n.rappels = NIVEAUX_OEIL[i - 1].notions;
});

// ---------- Les morceaux ----------
// Voilés tant que la pression est haute, ils s’ouvrent quand elle descend (partie.js, « voile »).
const MORCEAUX_OEIL = [
  // Le courant d’eau : une basse qui coule sans s’arrêter, des gouttes de cloche.
  {
    id: 'oeil-courant-d-eau',
    bpm: 96,
    key: 41,
    scale: [0, 2, 4, 6, 7, 9, 11],
    kick: 'x... .... x..x ....',
    snare: '.... x... .... x...',
    hat: 'x.x. x.x. x.x. x.xx',
    bass: { synth: 'sub', pattern: '0--. 4.0. 2--. 4.6.' },
    arp: 'bell',
    lead: 'triangle',
    bright: 5400,
    chords: [
      [0, 1, 4, 0],
      [5, 4, 1, 2],
    ],
    melodies: [
      '4... 6.7. 9--- .... 7... 6.4. 2--- ....',
      '7.6. 4... 6--- .... 4.2. 1... 0--- ....',
      '9... b... 9.7. 6... 7--- 4... 2--- ----',
    ],
  },
  // Les deux regards : une phrase, et la même un peu changée, comme deux yeux qui ne se ressemblent plus.
  {
    id: 'oeil-deux-regards',
    bpm: 104,
    key: 46,
    scale: [0, 2, 3, 5, 7, 9, 10],
    kick: 'x..x ..x. .... x...',
    snare: '.... x... .... x..x',
    hat: 'x.xx x.x. x.xx x.x.',
    bass: { synth: 'pluck', pattern: '0..0 ..4. 3..3 ..2.' },
    arp: 'pluck',
    lead: 'bell',
    bright: 5200,
    swing: 0.08,
    chords: [
      [0, 3, 0, 4],
      [2, 5, 6, 0],
    ],
    melodies: [
      '0.2. 4... 5.4. 2... 0.2. 4... 6.5. 3...',
      '7.5. 4... 5.7. 9... 7.5. 4... 5.6. 7...',
      '4.4. 7... 6.5. 4... 4.4. 7... 9.7. 6...',
    ],
  },
  // La cible : l’aiguille cherche sa place, un pas en avant, un demi-pas en arrière.
  {
    id: 'oeil-aiguille',
    bpm: 112,
    key: 44,
    scale: [0, 2, 3, 5, 7, 8, 10],
    kick: 'x... x..x x... x...',
    snare: '.... x... .... x.x.',
    hat: '..xx ..x. ..xx ..x.',
    bass: { synth: 'square', pattern: '0.0. 4... 0.0. 5.4.' },
    arp: 'triangle',
    lead: 'piano',
    bright: 4900,
    chords: [
      [0, 5, 3, 4],
      [6, 5, 4, 0],
    ],
    melodies: [
      '7... 6... 7... 5... 6... 4... 5... 2...',
      '9--- 7... 8... 7--- 5... 4--- .... 2...',
      '4... 5... 4... 7... 5... 9... 7--- ----',
    ],
  },
  // La crise : une alarme sourde, deux notes qui insistent ; elle se délie quand l’eau repasse.
  {
    id: 'oeil-angle-ferme',
    bpm: 126,
    key: 40,
    scale: [0, 1, 3, 5, 7, 8, 10],
    kick: 'x.x. x... x.x. x..x',
    snare: '.... x... .... x...',
    hat: 'xxxx x.x. xxxx x.x.',
    bass: { synth: 'reese', pattern: '0--- --0. 1--- --0.' },
    arp: 'chip',
    lead: 'square',
    bright: 5000,
    chords: [
      [0, 1, 0, 6],
      [3, 1, 6, 0],
    ],
    melodies: [
      '7.7. .... 8.8. .... 7.7. .... 5--- ....',
      '4... 5.7. 8--- .... 7... 5.3. 4--- ....',
      'a... 8.7. 8... 5... 7.5. 3.1. 0--- ....',
    ],
  },
];
