'use strict';

// Questions de la banque que ce cours aide à trouver, copiées telles quelles par
// questions-cours.cjs : corriger la banque, jamais ce fichier. La première réponse est la bonne.
// « proches » : autres questions de la même idée, pour repérer où le joueur se trompe.
const questionsDuCours = {
  moelle: {
    posees: [
      {
        id: 'r61-defn-v-moelle',
        question: 'Paraplégie aiguë avec niveau sensitif. Examen urgent ?',
        reponses: ['IRM médullaire', 'IRM cérébrale', 'Électromyogramme', 'Ponction lombaire'],
      },
      {
        id: 'r61-cm-ov3-cen1',
        question:
          'Rétention urinaire, Babinski bilatéral, réflexes vifs : localisation de l’atteinte ?',
        reponses: ['Moelle épinière', 'Queue de cheval', 'Nerf sciatique', 'Racines lombaires'],
      },
      {
        id: 'r61-cm-w-signes',
        question: 'Compression médullaire thoracique : signes sous la lésion ?',
        reponses: [
          'Syndrome pyramidal',
          'Syndrome cérébelleux',
          'Syndrome extrapyramidal',
          'Syndrome vestibulaire',
        ],
      },
      {
        id: 'r61-v71-093-10',
        question: 'Section brutale de moelle : pourquoi les réflexes sont-ils d’abord absents ?',
        reponses: ['Choc spinal', 'Atteinte des muscles', 'Sédation', 'Neuropathie périphérique'],
      },
    ],
    proches: [
      'r61-v71-091-48',
      'r61-dms-z-to3',
      'r61-v71-093-54',
      'r61-v71-093-87',
      'r61-v69-093-01',
      'r61-v70-093-50',
      'r61-v71-093-89',
      'r61-v71-093-15',
      'r61-cm-w-irm-entier',
      'r61-cm-e-irm1',
      'r61-v70-093-47',
      'r61-v71-093-08',
      'r61-v71-093-80',
      'r61-v71-093-109',
      'r61-v71-093-104',
      'r61-dms-c-loc3',
      'r61-cm-ov3-niv1',
      'r61-cm-w-urg-sphinct',
      'r61-cm-w-urg-delai',
      'r61-v71-093-63',
      'r61-v71-093-09',
      'r61-v71-093-01',
      'r61-brown-q-t2',
      'r61-v70-092-03',
      'r61-v70-093-68',
      'r61-v71-092-03',
      'r61-v71-093-96',
      'r61-v71-093-114',
      'r61-v70-093-49',
      'r61-v71-093-100',
      'r61-dms-n-bs2',
      'r61-v71-092-02',
      'r61-v71-093-32',
      'r61-diff-q-q2',
    ],
  },
  queue: {
    posees: [
      {
        id: 'r61-qdc-w-diag-reflexe',
        question: 'Syndrome de la queue de cheval : état des réflexes achilléens ?',
        reponses: [
          'Abolis',
          'Vifs et polycinétiques',
          'Normaux et symétriques',
          'Avec signe de Babinski',
        ],
      },
      {
        id: 'r61-v71-093-70',
        question: 'Moelle intacte, racines écrasées : quel type de paraplégie ?',
        reponses: ['Flasque', 'Spastique', 'Rigide', 'Dystonique'],
      },
      {
        id: 'r61-dms-n-bs3',
        question: 'Syndrome de la queue de cheval : type d’atteinte ?',
        reponses: ['Périphérique', 'Centrale pyramidale', 'Cérébelleuse', 'Extrapyramidale'],
      },
      {
        id: 'r61-v71-093-93',
        question: 'Fracture de L1, Babinski et anesthésie en selle associés : quel syndrome ?',
        reponses: [
          'Cône terminal',
          'Syndrome de Brown-Séquard',
          'Syndrome centromédullaire',
          'Sciatique',
        ],
      },
    ],
    proches: [
      'r61-v71-092-05',
      'r61-v69-093-05',
      'r61-v70-093-38',
      'r61-cm-w-cone',
      'r61-v70-093-27',
      'r61-v70-093-46',
      'r61-v71-093-112',
      'r61-v71-093-91',
      'r61-v70-093-37',
      'r61-qdc-w-alerte',
      'r61-qdc-w-diag-bilat',
      'r61-qdc-w-diag-anal',
      'r61-qdc-w-irm',
      'r61-v70-093-31',
      'r61-v70-093-39',
      'r61-v71-093-52',
      'r61-v71-093-53',
      'r61-v71-093-59',
      'r61-v71-093-115',
      'r61-v71-093-111',
      'r61-rch-ov4-cauda1',
      'r61-rad-ov3-qdc1',
      'r61-rch-w-int2',
      'r61-v70-093-62',
      'r61-cm-ov3-ret1',
      'r61-cone',
      'r61-v71-093-74',
    ],
  },
  avc: {
    posees: [
      {
        id: 'r61-defn-w-centr',
        question: 'Déficit moteur avec réflexes vifs et signe de Babinski : origine ?',
        reponses: ['Centrale', 'Périphérique', 'Musculaire', 'Jonction neuromusculaire'],
      },
      {
        id: 'r61-v71-101-93',
        question: 'Front plissé des deux côtés malgré un AVC sylvien : par quel mécanisme ?',
        reponses: [
          'Une double innervation corticale',
          'Une régénération axonale',
          'Une compensation par le V',
          'Une hypertonie musculaire',
        ],
      },
      {
        id: 'r61-v70-101-30',
        question:
          'Photo : pli nasogénien effacé et front plissé des deux côtés. Où est la lésion ?',
        reponses: ['Hémisphère opposé', 'Glande sous-maxillaire', 'Parotide', 'Oreille moyenne'],
      },
      {
        id: 'r61-defn-t3-ton1',
        question: 'Déficit central aigu : tonus à la phase initiale ?',
        reponses: [
          'Souvent flasque au début',
          'Spasticité d’emblée maximale, dès la 1re heure',
          'Rigidité plastique en tuyau de plomb',
          'Hypertonie extrapyramidale',
        ],
      },
    ],
    proches: [
      'r61-v71-091-43',
      'r61-v70-091-16',
      'r61-v71-091-14',
      'r61-v71-091-12',
      'r61-v71-091-16',
      'r61-v70-101-01',
      'r61-pf-s3-fro1',
      'r61-v69-101-03',
      'r61-v71-101-45',
      'r61-v71-101-10',
      'r61-v71-101-85',
      'r61-v71-101-91',
      'r61-v70-101-60',
      'r61-v71-101-04',
      'r61-v70-101-11',
      'r61-v70-101-38',
      'r61-dms-u-hlh',
      'r61-v70-091-21',
    ],
  },
  facial: {
    posees: [
      {
        id: 'r61-pf-w-peri-centrale',
        question: 'Paralysie faciale avec fermeture incomplète de l’œil : nature ?',
        reponses: ['Périphérique', 'Centrale', 'Fonctionnelle', 'Myopathique'],
      },
      {
        id: 'r61-v71-101-66',
        question:
          'Front sans rides, paupière ouverte, bouche de travers depuis ce matin : quelle paralysie ?',
        reponses: [
          'Paralysie faciale périphérique',
          'Paralysie faciale centrale',
          'Paralysie du III',
          'Névralgie du trijumeau',
        ],
      },
      {
        id: 'r61-pf-w-peri-photo',
        question: 'PFP gauche : du côté paralysé, aspect du front ?',
        reponses: [
          'Lisse, sans rides',
          'Plissé normalement',
          'Plissé plus que le côté sain',
          'Siège de vésicules',
        ],
      },
      {
        id: 'r61-v70-101-36',
        question: 'Paralysie faciale périphérique : quel signe quand le patient ferme l’œil ?',
        reponses: [
          'Signe de Charles Bell',
          'Signe de Prehn',
          'Signe d’Argyll Robertson',
          'Signe de Kernig',
        ],
      },
    ],
    proches: [
      'r61-pf-r3-bel1',
      'r61-pf-v-unilat',
      'r61-v71-101-01',
      'r61-v71-101-13',
      'r61-v71-101-41',
      'r61-v71-101-74',
      'r61-v71-101-103',
      'r61-pf-ov1-co',
      'r61-v71-101-82',
      'r61-v71-101-17',
      'r61-v70-101-58',
      'r61-v70-101-35',
      'r61-v71-101-53',
      'r61-v71-101-75',
      'r61-pf-w-frigore-lyme',
      'r61-pf-w-pec-oeil',
      'r61-v70-101-63',
      'r61-v71-101-99',
      'r61-v71-101-26',
    ],
  },
  racine: {
    posees: [
      {
        id: 'r61-v70-091-02',
        question: 'Déficit d’un seul myotome et d’un seul dermatome, réflexe aboli : siège ?',
        reponses: ['Racine', 'Nerf optique', 'Cortex', 'Tronc cérébral'],
      },
      {
        id: 'r61-rad-ov3-s1',
        question: 'Douleur postérieure de jambe jusqu’au bord externe du pied : racine ?',
        reponses: ['S1', 'L5', 'L4', 'L3'],
      },
      {
        id: 'r61-v71-093-75',
        question: 'Compression des racines S1 : que devient l’achilléen ?',
        reponses: ['Aboli', 'Vif et diffusé', 'Polycinétique', 'Inversé avec clonus'],
      },
      {
        id: 'r61-v70-093-24',
        question: 'Impossible de marcher sur la pointe : quelle racine ?',
        reponses: ['S1', 'L4', 'L5', 'L1'],
      },
    ],
    proches: [
      'r61-v70-093-21',
      'r61-v70-093-22',
      'r61-v70-093-23',
      'r61-v71-091-13',
      'r61-v71-091-24',
      'r61-rch-ov4-s1',
      'r61-v71-094-33',
      'r61-v71-095-16',
      'r61-defn-s-top2',
      'r61-rad-g3-urg1',
      'r61-rad-j-urg1',
      'r61-rad-w-urg-hyperalg',
      'r61-v71-093-56',
      'r61-v71-095-49',
      'r61-rad-h-topo1',
      'r61-v71-093-55',
      'r61-v71-092-10',
      'r61-rad-irm2',
      'r61-rch-d-comp1',
    ],
  },
  polyneuro: {
    posees: [
      {
        id: 'r61-defn-s-top1',
        question: 'Déficit distal symétrique avec aréflexie : topographie ?',
        reponses: [
          'Polyneuropathie',
          'Lésion capsulaire',
          'Lésion du tronc cérébral',
          'Mononeuropathie',
        ],
      },
      {
        id: 'r61-v71-091-23',
        question:
          'Hypoesthésie des deux pieds montant aux genoux, achilléens absents : quelle topographie ?',
        reponses: [
          'Polyneuropathie',
          'Mononeuropathie multiple',
          'Syndrome médullaire',
          'Radiculopathie L5',
        ],
      },
      {
        id: 'r61-npp-w-poly',
        question: 'Polyneuropathie : topographie typique des troubles sensitifs ?',
        reponses: ['En chaussettes puis en gants', 'Hémicorps', 'Niveau sensitif', 'Mononévrite'],
      },
      {
        id: 'r61-npp-d-poly1',
        question: 'Polyneuropathie : quand les mains sont-elles atteintes ?',
        reponses: [
          'Troubles remontés aux genoux',
          'Dès le début',
          'Atteinte des chevilles',
          'Après dix ans d’évolution',
        ],
      },
    ],
    proches: [
      'r61-v70-096-03',
      'r61-v71-096-15',
      'r61-v70-092-08',
      'r61-v71-092-09',
      'r61-defn-v-periph',
      'r61-v71-091-11',
    ],
  },
  myasthenie: {
    posees: [
      {
        id: 'r61-v71-091-47',
        question:
          'Atteinte de la jonction neuromusculaire post-synaptique : que donne le marteau ?',
        reponses: [
          'Des réflexes ostéotendineux normaux',
          'Un signe de Babinski',
          'Un clonus de la rotule',
          'Une aréflexie complète',
        ],
      },
      {
        id: 'r61-v70-091-01',
        question:
          'Déficit moteur sans aucun trouble sensitif, réflexes conservés, fluctuant à l’effort : siège ?',
        reponses: ['Jonction neuromusculaire', 'Cortex', 'Moelle', 'Racine'],
      },
      {
        id: 'r61-v71-092-07',
        question: 'Où est la lésion d’une faiblesse qui varie au cours de la journée ?',
        reponses: ['Jonction neuromusculaire', 'Muscle', 'Racine', 'Cortex moteur'],
      },
      {
        id: 'r61-defn-w-jnm',
        question: 'Ptosis et diplopie fluctuants, aggravés à l’effort : diagnostic ?',
        reponses: [
          'Myasthénie',
          'Sclérose en plaques',
          'AVC du tronc cérébral',
          'Paralysie du nerf oculomoteur par anévrisme',
        ],
      },
    ],
    proches: [
      'r61-myas-d-diag2',
      'r61-v70-091-25',
      'r61-v71-091-15',
      'r61-v70-092-04',
      'r61-v71-091-46',
      'r61-myas-w-diag',
      'r61-v71-098-08',
      'r61-v71-102-17',
      'r61-v71-102-05',
      'r61-dipl-w-myas1',
      'r61-defn-y-jm4',
      'r61-v71-091-52',
      'r61-myas-w-urg',
    ],
  },
  sla: {
    posees: [
      {
        id: 'r61-npp-w-sla',
        question:
          'Déficit moteur avec réflexes vifs et fasciculations, sans trouble sensitif : diagnostic ?',
        reponses: [
          'Sclérose latérale amyotrophique',
          'Polyneuropathie diabétique',
          'Syndrome du canal carpien',
          'Guillain-Barré',
        ],
      },
      {
        id: 'r61-v71-095-66',
        question:
          'Main qui s’atrophie, réflexes vifs, sensibilité intacte : quelle maladie craindre ?',
        reponses: [
          'SLA débutante',
          'Canal carpien',
          'Syndrome du défilé',
          'Neuropathie diabétique',
        ],
      },
      {
        id: 'r61-npp-d-sla1',
        question: 'SLA : potentiels sensitifs à l’ENMG ?',
        reponses: ['Normaux', 'Abolis', 'Diminués', 'Retardés'],
      },
      {
        id: 'r61-v70-092-13',
        question:
          'Fasciculations, amyotrophie et réflexes vifs dans le même membre : quelle maladie ?',
        reponses: ['SLA', 'Myasthénie', 'Polynévrite', 'Dermatomyosite'],
      },
    ],
    proches: [
      'r61-rad-b-can2',
      'r61-v71-096-06',
      'r61-v70-092-12',
      'r61-v71-092-06',
      'r61-npp-i-neu2',
      'r61-v70-096-08',
    ],
  },
  cervicale: {
    posees: [
      {
        id: 'r61-v70-092-09',
        question: 'Tétraplégie avec face indemne : quel siège ?',
        reponses: ['Moelle cervicale', 'Protubérance', 'Capsule interne', 'Queue de cheval'],
      },
      {
        id: 'r61-v71-092-21',
        question: 'Quatre membres paralysés, nerfs crâniens normaux : où est la lésion ?',
        reponses: [
          'La moelle cervicale',
          'La capsule interne',
          'Le tronc cérébral',
          'Le renflement lombaire',
        ],
      },
      {
        id: 'r61-v70-093-44',
        question: 'Lésion médullaire au-dessus de C4 : quel danger immédiat ?',
        reponses: [
          'Paralysie du diaphragme',
          'Rétention d’urines',
          'Escarre du talon',
          'Paralysie faciale',
        ],
      },
      {
        id: 'r61-v70-093-06',
        question:
          'Reflexe tricipital aboli, membres inférieurs spastiques : niveau de compression ?',
        reponses: ['C7', 'C3', 'T6', 'L2'],
      },
    ],
    proches: [
      'r61-rch-ov4-myelo1',
      'r61-v71-093-07',
      'r61-v71-093-11',
      'r61-v70-093-11',
      'r61-v70-092-05',
      'r61-v71-092-15',
      'r61-v71-093-04',
      'r61-v70-091-04',
    ],
  },
  gbs: {
    posees: [
      {
        id: 'r61-defn-gbs',
        question: 'Déficit ascendant symétrique, aréflexie, après une diarrhée : diagnostic ?',
        reponses: [
          'Syndrome de Guillain-Barré',
          'Myasthénie',
          'Compression médullaire',
          'Myopathie inflammatoire',
        ],
      },
      {
        id: 'r61-v71-091-08',
        question: 'Faiblesse qui monte des pieds aux bras, sans réflexes : quel diagnostic ?',
        reponses: ['Guillain-Barré', 'Myasthénie', 'Sclérose en plaques', 'Poliomyélite'],
      },
      {
        id: 'r61-v71-097-17',
        question: 'Syndrome de Guillain-Barré, clinique : que montre le marteau ?',
        reponses: [
          'Les réflexes sont abolis',
          'Les réflexes sont vifs',
          'Les réflexes sont pendulaires',
          'Les réflexes sont polycinétiques',
        ],
      },
      {
        id: 'r61-v70-097-08',
        question: 'Ophtalmoplégie, ataxie, aréflexie : quel syndrome ?',
        reponses: ['Miller-Fisher', 'Wernicke', 'Lambert-Eaton', 'Parinaud'],
      },
    ],
    proches: [
      'r61-pra-d-def2',
      'r61-v71-097-12',
      'r61-pra-pl',
      'r61-pra-u-gb3',
      'r61-pra-g3-lcr1',
      'r61-pra-c3-def1',
      'r61-pra-v-cv',
      'r61-v71-091-42',
      'r61-pra-c-pha3',
      'r61-pra-s-ph1',
      'r61-v70-097-09',
      'r61-pra-w-def',
      'r61-v71-097-19',
      'r61-v70-097-07',
    ],
  },
  fibulaire: {
    posees: [
      {
        id: 'r61-rad-formes2',
        question:
          'Pied tombant, sensibilité du dos du pied altérée, inversion conservée : atteinte ?',
        reponses: ['Nerf fibulaire commun', 'Racine L5', 'Racine S1', 'Nerf fémoral'],
      },
      {
        id: 'r61-rad-u-l5',
        question: 'Pied tombant avec déficit de l’inversion du pied : atteinte ?',
        reponses: [
          'Radiculopathie L5',
          'Nerf fibulaire commun au col',
          'Nerf fémoral à l’aine',
          'Radiculopathie S1 isolée',
        ],
      },
      {
        id: 'r61-rad-n2-top2',
        question: 'Pied tombant : signe distinguant L5 d’une paralysie fibulaire ?',
        reponses: [
          'Inversion du pied déficitaire',
          'Abolition du réflexe achilléen',
          'Hypoesthésie du dos du pied',
          'Steppage à la marche',
        ],
      },
      {
        id: 'r61-v71-095-34',
        question:
          'Steppage et faiblesse du tibial postérieur : quelle atteinte plutôt que le nerf fibulaire ?',
        reponses: [
          'Radiculopathie L5',
          'Radiculopathie S1',
          'Atteinte du nerf fémoral',
          'Neuropathie du nerf obturateur',
        ],
      },
    ],
    proches: ['r61-rad-ov3-fib1', 'r61-rad-ov1-emg', 'r61-v71-095-06'],
  },
  myosite: {
    posees: [
      {
        id: 'r61-v70-092-02',
        question:
          'Déficit proximal des membres, réflexes conservés, sans trouble sensitif : quel niveau ?',
        reponses: ['Muscle', 'Corne antérieure', 'Racine', 'Capsule interne'],
      },
      {
        id: 'r61-v71-092-08',
        question: 'Quel siège évoque un déficit des épaules et hanches avec réflexes présents ?',
        reponses: ['Muscle', 'Nerf périphérique', 'Moelle', 'Racine'],
      },
      {
        id: 'r61-kbp-ov4-lambert1',
        question: 'Tabagisme, faiblesse proximale améliorée par l’effort, aréflexie : diagnostic ?',
        reponses: [
          'Syndrome de Lambert-Eaton',
          'Myasthénie',
          'Polyradiculonévrite chronique',
          'Myopathie cortisonique',
        ],
      },
    ],
    proches: [],
  },
  protuberance: {
    posees: [
      {
        id: 'r61-defn-t3-alt1',
        question: 'Atteinte d’un nerf crânien d’un côté, hémiplégie de l’autre : localisation ?',
        reponses: ['Tronc cérébral', 'Moelle cervicale', 'Cortex frontal', 'Nerf périphérique'],
      },
      {
        id: 'r61-dms-u-alt',
        question: 'Paralysie faciale droite et hémiplégie gauche : localisation ?',
        reponses: ['Tronc cérébral', 'Capsule interne', 'Moelle cervicale', 'Cortex frontal'],
      },
      {
        id: 'r61-v70-101-06',
        question: 'Paralysie faciale périphérique et hémiplégie opposée : siège ?',
        reponses: ['Protubérance', 'Mésencéphale', 'Rocher', 'Parotide'],
      },
      {
        id: 'r61-v71-091-25',
        question: 'Paralysie du III gauche et déficit droit : quel étage du névraxe ?',
        reponses: ['Tronc cérébral', 'Cortex frontal', 'Moelle cervicale', 'Capsule interne'],
      },
    ],
    proches: [
      'r61-v71-092-20',
      'r61-dms-x2-alt1',
      'r61-v71-101-08',
      'r61-v71-092-19',
      'r61-v70-092-10',
      'r61-v70-102-18',
      'r61-v71-102-38',
      'r61-v70-101-47',
      'r61-v71-101-14',
      'lot-092-04',
      'r61-dmot-m-alt1',
    ],
  },
  hemimoelle: {
    posees: [
      {
        id: 'r61-dms-v-brown',
        question: 'Déficit moteur droit et perte de la sensibilité thermoalgique gauche ?',
        reponses: [
          'Syndrome de Brown-Séquard',
          'Syndrome médullaire antérieur',
          'Syndrome cordonal postérieur',
          'Syndrome de la queue de cheval',
        ],
      },
      {
        id: 'r61-v71-092-14',
        question: 'Lésion d’une moitié de la moelle : de quel côté perd-on chaud et froid ?',
        reponses: ['Côté opposé', 'Même côté', 'Des deux côtés', 'Aucun côté'],
      },
      {
        id: 'r61-brown-q-t1',
        question: 'Hémisection médullaire : côté du déficit proprioceptif ?',
        reponses: [
          'Homolatéral à la lésion',
          'Controlatéral à la lésion',
          'Bilatéral et symétrique',
          'Limité aux membres supérieurs',
        ],
      },
      {
        id: 'r61-v71-093-94',
        question:
          'Cavité au centre de la moelle cervicale : quelle sensibilité s’éteint en premier ?',
        reponses: ['Thermoalgésique', 'Vibratoire', 'Tactile fine', 'Proprioceptive'],
      },
    ],
    proches: [
      'r61-dms-n-bs1',
      'r61-v71-092-01',
      'r61-v70-093-57',
      'r61-v70-093-67',
      'r61-v71-093-06',
      'r61-v71-093-95',
      'r61-v71-093-103',
      'r61-dms-d3-wall1',
      'r61-v70-093-01',
      'r61-v70-093-58',
      'r61-v71-093-101',
    ],
  },
  carpien: {
    posees: [
      {
        id: 'r61-rad-w-cc-signes',
        question: 'Paresthésies nocturnes du pouce, de l’index et du majeur : nerf comprimé ?',
        reponses: ['Nerf médian', 'Nerf ulnaire', 'Nerf radial', 'Nerf musculocutané'],
      },
      {
        id: 'r61-v71-095-42',
        question: 'Engourdissement nocturne épargnant l’auriculaire : quel nerf est en cause ?',
        reponses: ['Nerf médian', 'Nerf ulnaire', 'Nerf radial', 'Nerf musculocutané'],
      },
      {
        id: 'r61-rad-s-cc2',
        question: 'Canal carpien évolué : signe moteur ?',
        reponses: [
          'Amyotrophie thénarienne latérale',
          'Griffe cubitale',
          'Main tombante',
          'Amyotrophie hypothénarienne',
        ],
      },
      {
        id: 'r61-rad-w-formes-ulnaire',
        question:
          'Paresthésies des 4e et 5e doigts, amyotrophie hypothénarienne : site de compression le plus fréquent ?',
        reponses: ['Coude', 'Canal carpien', 'Creux axillaire', 'Tunnel tarsien'],
      },
    ],
    proches: [
      'r61-rad-v-cc-grav',
      'r61-rad-p-cc3',
      'r61-rad-z2-cc1',
      'r61-v70-095-20',
      'r61-v71-095-51',
      'r61-v71-095-37',
      'r61-v71-095-56',
      'r61-v71-095-43',
      'r61-rad-j-cc1',
      'r61-rad-ov3-opp1',
      'r61-v71-095-33',
      'r61-frac-v-median',
      'r61-v71-363-06',
    ],
  },
};
