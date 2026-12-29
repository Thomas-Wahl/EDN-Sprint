'use strict';

// Questions de la banque que ce cours aide à trouver, copiées telles quelles par
// questions-cours.cjs : corriger la banque, jamais ce fichier. La première réponse est la bonne.
// « proches » : autres questions de la même idée, pour repérer où le joueur se trompe.
const questionsDuCours = {
  hashimoto: {
    posees: [
      {
        id: 'r61-v71-243-22',
        question:
          'Glande thyroïde défaillante, axe hypothalamo-hypophysaire intact : que fait la TSH ?',
        reponses: [
          'Elle augmente',
          'Elle s’effondre',
          'Elle reste normale',
          'Elle devient indétectable',
        ],
      },
      {
        id: 'r61-hypot-y-do3',
        question: 'TSH élevée confirmée : dosage pour rechercher une thyroïdite de Hashimoto ?',
        reponses: [
          'Anticorps anti-TPO',
          'Anticorps anti-récepteur de la TSH',
          'Calcitonine sérique',
          'Thyroglobuline',
        ],
      },
      {
        id: 'r61-v71-243-24',
        question: 'Déficit thyroïdien franc : quel résultat du bilan lipidique attendre ?',
        reponses: ['LDL élevé', 'HDL effondré', 'LDL effondré', 'Triglycérides indosables'],
      },
      {
        id: 'r61-goit-v-bilan',
        question: 'Goitre, TSH élevée. Examen biologique suivant ?',
        reponses: [
          'Anticorps anti-TPO',
          'Calcitonine',
          'Thyroglobuline',
          'Anti-récepteur de la TSH',
        ],
      },
    ],
    proches: [
      'edn-243-biologie',
      'r61-hypot-v-clin',
      'r61-hypot-w-bio-cpk',
      'r61-v70-243-01',
      'r61-v70-243-08',
      'r61-v70-243-17',
      'r61-v70-243-20',
      'r61-v71-243-17',
      'r61-v71-243-19',
      'r61-v71-243-25',
      'r61-v71-243-27',
      'r61-v71-243-32',
      'r61-hypot-ov1-levo',
      'r61-hypot-b-bio2',
      'r61-goit-w-etiol-hashi',
      'r61-v70-241-11',
      'r61-v71-241-16',
      'r61-hypot-w-clin-myx',
      'r61-v70-243-02',
      'r61-dysl-w-sec',
      'r61-v71-223-36',
      'r61-hypot-w-dos-amio',
      'r61-v71-243-18',
      'r61-hypot-s3-wc1',
      'r61-v71-243-20',
      'r61-v70-243-10',
      'r61-v71-243-08',
    ],
  },
  thyreotrope: {
    posees: [
      {
        id: 'r61-v71-243-16',
        question: 'T4 basse et TSH normale : où siège la panne ?',
        reponses: [
          'Atteinte hypothalamo-hypophysaire',
          'Destruction auto-immune de la glande',
          'Carence en iode',
          'Résistance rénale',
        ],
      },
      {
        id: 'r61-adhy-tsh-piege',
        question: 'T4 libre basse, TSH normale : interprétation ?',
        reponses: [
          'Insuffisance thyréotrope',
          'Hypothyroïdie périphérique',
          'Euthyroïdie',
          'Hyperthyroïdie infraclinique',
        ],
      },
      {
        id: 'r61-hypot-y-do2',
        question: 'Atteinte hypophysaire connue, suspicion d’hypothyroïdie : dosage à demander ?',
        reponses: ['T4L', 'TSH isolée', 'Anticorps anti-TPO', 'Thyroglobuline sérique'],
      },
      {
        id: 'r61-v71-244-19',
        question: 'Lésion hypophysaire et lévothyroxine : sur quel dosage régler les comprimés ?',
        reponses: ['T4 libre', 'TSH seule', 'Thyroglobuline', 'Calcitonine'],
      },
    ],
    proches: [
      'r61-hypot-v-centrale',
      'r61-hypot-t3-cen1',
      'r61-adhy-a3-thy1',
      'r61-adhy-f3-ant1',
      'r61-v71-244-04',
      'r61-v71-244-18',
      'r61-adhy-urgence-hc',
      'r61-adhy-n2-cor1',
      'r61-adhy-z2-cor1',
      'r61-v71-244-03',
      'r61-v71-244-48',
    ],
  },
  basedow: {
    posees: [
      {
        id: 'r61-thyx-t3-bas1',
        question: 'Scintigraphie : fixation homogène et diffuse, TSH effondrée : diagnostic ?',
        reponses: [
          'Maladie de Basedow',
          'Adénome toxique',
          'Thyroïdite subaiguë',
          'Goitre multinodulaire toxique',
        ],
      },
      {
        id: 'r61-thyx-v-trak',
        question: 'Thyrotoxicose avec goitre diffus : dosage confirmant une maladie de Basedow ?',
        reponses: [
          'Anticorps anti-récepteur de la TSH',
          'Anticorps anti-thyroglobuline circulants',
          'Thyroglobuline',
          'Calcitonine',
        ],
      },
      {
        id: 'r61-v71-242-10',
        question: 'TRAK : contre quel récepteur ces anticorps sont-ils dirigés ?',
        reponses: [
          'Récepteur de la TSH',
          'Transporteur de l’iode',
          'Thyroperoxydase',
          'Récepteur de la TRH',
        ],
      },
      {
        id: 'r61-thyx-q3-t41',
        question: 'Basedow sous antithyroïdiens : dosage de suivi les premiers mois ?',
        reponses: ['T4 libre', 'TSH seule', 'Anticorps anti-TPO', 'Thyroglobuline'],
      },
    ],
    proches: [
      'r61-thyx-w-basedow-trab',
      'r61-thyx-r3-trak1',
      'r61-v71-242-09',
      'r61-v71-242-27',
      'r61-goit-v-etiol',
      'r61-thyx-w-signes',
      'r61-v71-242-13',
      'r61-v71-242-26',
      'r61-thyx-u-bas2',
      'r61-thyx-ov1-scin',
      'r61-v71-242-11',
    ],
  },
  tshome: {
    posees: [
      {
        id: 'r61-thyx-j-dos1',
        question: 'TSH normale ou élevée avec T4 libre élevée : hypothèse ?',
        reponses: [
          'Adénome thyréotrope',
          'Maladie de Basedow',
          'Thyroïdite du post-partum',
          'Surdosage en lévothyroxine',
        ],
      },
      {
        id: 'r61-v70-244-25',
        question: 'Adénome thyréotrope : quel profil sanguin ?',
        reponses: [
          'TSH normale ou haute, T4L haute',
          'TSH basse, T4L haute',
          'TSH haute, T4L basse',
          'TSH basse, T4L basse',
        ],
      },
      {
        id: 'r61-v71-244-31',
        question: 'Thyrotoxicose, goitre et IRM hypophysaire anormale : quels dosages attendre ?',
        reponses: [
          'TSH normale ou haute, T4L haute',
          'TSH effondrée et T4L haute',
          'TSH haute et T4L basse',
          'TSH et T4L basses',
        ],
      },
    ],
    proches: ['r61-v71-242-22'],
  },
  toxique: {
    posees: [
      {
        id: 'edn-242-chaud',
        question: 'Aspect scintigraphique d’un adénome toxique ?',
        reponses: [
          'Nodule chaud extinctif',
          'Hyperfixation diffuse homogène',
          'Absence de fixation globale',
          'Fixation en damier',
        ],
      },
      {
        id: 'r61-thyx-w-nodule-scinti',
        question:
          'Nodule thyroïdien avec TSH basse : examen confirmant son caractère hypersécrétant ?',
        reponses: [
          'Scintigraphie thyroïdienne',
          'Cytoponction',
          'IRM thyroïdienne',
          'Échographie Doppler des artères carotides',
        ],
      },
      {
        id: 'r61-thyx-c3-cyto1',
        question: 'Nodule hyperfixant à la scintigraphie : cytoponction ?',
        reponses: [
          'Non nécessaire',
          'À faire en première intention',
          'Seulement si le nodule fait 5 mm',
          'À faire avant la scintigraphie',
        ],
      },
      {
        id: 'r61-v71-242-29',
        question: 'Adénome toxique : que devient le reste du parenchyme à la scintigraphie ?',
        reponses: [
          'Il est éteint',
          'Il est en damier',
          'Il est hyperactif',
          'Il est inflammatoire',
        ],
      },
    ],
    proches: [
      'r61-thyx-g-eti1',
      'r61-thyx-h3-nod1',
      'r61-v70-242-12',
      'r61-v70-241-05',
      'r61-v71-241-41',
    ],
  },
  quervain: {
    posees: [
      {
        id: 'r61-thyx-h-def1',
        question: 'Thyroïdite subaiguë de De Quervain avec thyrotoxicose : mécanisme ?',
        reponses: [
          'Lyse des vésicules',
          'Anticorps anti-récepteur de la TSH',
          'Nodule autonome',
          'Adénome thyréotrope',
        ],
      },
      {
        id: 'r61-v70-242-14',
        question: 'Scintigraphie blanche et VS élevée, cou douloureux : quel diagnostic ?',
        reponses: [
          'Thyroïdite subaiguë',
          'Cancer anaplasique',
          'Adénome toxique',
          'Thyroïdite d’Hashimoto',
        ],
      },
      {
        id: 'r61-v70-242-13',
        question: 'Thyrotoxicose sans hyperfonctionnement : que montre la scintigraphie ?',
        reponses: ['Fixation blanche', 'Fixation diffuse', 'Nodule chaud', 'Damier'],
      },
      {
        id: 'r61-v71-242-25',
        question: 'Cou douloureux, fièvre, scintigraphie blanche : quelle thyroïdite ?',
        reponses: [
          'Thyroïdite subaiguë',
          'Thyroïdite de Hashimoto',
          'Thyroïdite du post-partum',
          'Thyroïdite de Riedel',
        ],
      },
    ],
    proches: ['r61-v71-242-14', 'r61-v71-241-09', 'r61-hypot-w-etio-quervain', 'r61-hypot-b-cau3'],
  },
  factice: {
    posees: [
      {
        id: 'r61-thyx-w-def-thyrotox',
        question: 'Thyrotoxicose par prise excessive de lévothyroxine : hyperthyroïdie ?',
        reponses: ['Non', 'Oui', 'Oui, forme auto-immune', 'Non, simple anxiété'],
      },
      {
        id: 'r61-v70-242-08',
        question:
          'Hyperthyroïdie sans goitre, scintigraphie blanche, thyroglobuline basse : quelle cause ?',
        reponses: ['Prise cachée d’hormones', 'Basedow', 'Adénome toxique', 'Thyroïdite subaiguë'],
      },
      {
        id: 'r61-v71-242-16',
        question: 'Prise cachée de lévothyroxine : quel aspect scintigraphique ?',
        reponses: [
          'Fixation blanche',
          'Fixation en damier',
          'Foyer unique intense',
          'Fixation diffuse et homogène',
        ],
      },
    ],
    proches: ['r61-v71-242-31', 'r61-v71-242-23'],
  },
  goitre: {
    posees: [
      {
        id: 'r61-thyx-w-etio-gmnt',
        question: 'Femme âgée, goitre ancien nodulaire, hyperthyroïdie progressive : cause ?',
        reponses: [
          'Goitre multinodulaire toxique',
          'Maladie de Basedow',
          'Thyroïdite du post-partum',
          'Goitre diffus basedowien',
        ],
      },
      {
        id: 'r61-thyx-f-nod1',
        question: 'Scintigraphie : fixation hétérogène en damier, TSH basse : diagnostic ?',
        reponses: [
          'Goitre multinodulaire toxique',
          'Maladie de Basedow',
          'Thyroïdite subaiguë',
          'Adénome toxique',
        ],
      },
      {
        id: 'r61-thyx-z2-io1',
        question: 'Goitre multinodulaire : facteur déclenchant fréquent d’hyperthyroïdie ?',
        reponses: [
          'Surcharge iodée',
          'Carence en sélénium',
          'Vaccination antigrippale',
          'Grossesse molaire',
        ],
      },
      {
        id: 'r61-v71-242-12',
        question: 'Cou bosselé depuis trente ans, FA et TSH effondrée : quel diagnostic ?',
        reponses: [
          'Goitre multinodulaire toxique',
          'Thyroïdite de Hashimoto débutante',
          'Maladie de Basedow',
          'Cancer vésiculaire',
        ],
      },
    ],
    proches: [
      'r61-goit-w-compl-iode',
      'r61-v71-242-30',
      'r61-v71-241-30',
      'r61-v70-242-03',
      'r61-v71-242-28',
    ],
  },
  hypoFruste: {
    posees: [
      {
        id: 'r61-hypot-w-def-fruste',
        question: 'TSH à 7 mUI/L et T4L normale : diagnostic ?',
        reponses: [
          'Hypothyroïdie fruste',
          'Hypothyroïdie avérée',
          'Hypothyroïdie centrale',
          'Hyperthyroïdie',
        ],
      },
      {
        id: 'r61-v70-243-12',
        question: 'Dans l’hypothyroïdie, pourquoi la TSH monte-t-elle avant que la T4 baisse ?',
        reponses: [
          'Relation logarithmique',
          'Relation linéaire',
          'Stockage dans la graisse',
          'Rythme circadien',
        ],
      },
      {
        id: 'r61-v70-243-21',
        question: 'TSH à 7, T4 libre normale : que faire avant de traiter ?',
        reponses: ['Recontrôler à distance', 'Traiter à vie', 'Scintigraphie', 'Thyroïdectomie'],
      },
      {
        id: 'r61-hypot-v-levo',
        question: 'Lévothyroxine : délai de contrôle de la TSH après un changement de dose ?',
        reponses: [
          '6 à 8 semaines',
          '48 heures après la prise',
          'Une semaine plus tard',
          'Un an après',
        ],
      },
    ],
    proches: [
      'r61-hypot-n-def2',
      'r61-v71-243-23',
      'r61-v71-243-34',
      'r61-v71-243-35',
      'r61-v71-243-01',
      'r61-v71-243-39',
    ],
  },
  hyperFruste: {
    posees: [
      {
        id: 'r61-thyx-v-fruste',
        question: 'TSH effondrée, T4L et T3L normales ?',
        reponses: [
          'Hyperthyroïdie fruste',
          'Hypothyroïdie centrale',
          'Euthyroïdie',
          'Résistance aux hormones',
        ],
      },
      {
        id: 'r61-thyx-w-dosage-t3',
        question: 'TSH effondrée, T4L normale : dosage complémentaire ?',
        reponses: ['T3 libre', 'Thyroglobuline', 'Calcitonine', 'Anticorps anti-thyroperoxydase'],
      },
      {
        id: 'r61-v70-242-11',
        question: 'TSH basse au premier trimestre, T4 normale : quelle hormone en cause ?',
        reponses: ['hCG', 'Prolactine', 'Progestérone', 'Ocytocine'],
      },
      {
        id: 'r61-v71-242-15',
        question: 'Hyperthyroïdie infraclinique : que montre la prise de sang ?',
        reponses: [
          'TSH basse, T4 normale',
          'TSH haute, T4 basse',
          'TSH haute, T4 haute',
          'TSH basse, T4 basse',
        ],
      },
    ],
    proches: ['r61-v70-242-09', 'r61-v71-242-24', 'r61-nod-w-prob-tsh', 'r61-nod-r3-tsh1'],
  },
  addison: {
    posees: [
      {
        id: 'edn-245-acth',
        question: 'Cortisol de 8 h effondré, ACTH très élevée : interprétation ?',
        reponses: [
          'Insuffisance surrénale primaire',
          'Insuffisance corticotrope',
          'Syndrome de Cushing',
          'Résultat normal',
        ],
      },
      {
        id: 'r61-isur-w-2types',
        question: 'Signe distinguant l’insuffisance surrénale primaire de la corticotrope ?',
        reponses: ['Mélanodermie', 'Asthénie', 'Hypotension', 'Hypoglycémie à jeun'],
      },
      {
        id: 'r61-isur-ov2-iono',
        question:
          'Asthénie, hypotension, natrémie 128 et kaliémie 5,8 mmol/L : diagnostic à évoquer ?',
        reponses: [
          'Insuffisance surrénale primaire',
          'Insuffisance corticotrope',
          'Sécrétion inappropriée d’ADH',
          'Hypothyroïdie',
        ],
      },
      {
        id: 'r61-isur-w-prim',
        question: 'Insuffisance surrénale primaire : anomalie du ionogramme ?',
        reponses: [
          'Hyperkaliémie',
          'Hypokaliémie',
          'Hypernatrémie',
          'Alcalose métabolique hypokaliémique',
        ],
      },
    ],
    proches: [
      'r61-isur-e-prim1',
      'r61-isur-b-sig2',
      'r61-isur-a-eti2',
      'r61-v71-245-20',
      'r61-fer-x2-mel1',
      'r61-v70-332-16',
      'r61-v70-192-15',
      'r61-isur-ov1-vit',
      'r61-v71-245-23',
    ],
  },
  corticotrope: {
    posees: [
      {
        id: 'edn-245-aldosterone',
        question: 'Pourquoi n’y a-t-il pas d’hyperkaliémie dans l’insuffisance corticotrope ?',
        reponses: [
          'L’aldostérone est préservée',
          'L’ACTH est élevée',
          'Le cortisol est normal',
          'La rénine est effondrée',
        ],
      },
      {
        id: 'r61-adhy-w-ia1',
        question:
          'Insuffisance corticotrope : différence clinique avec l’insuffisance surrénale primaire ?',
        reponses: [
          'Pas de mélanodermie',
          'Mélanodermie',
          'Hyperkaliémie',
          'Hypertension artérielle avec hypokaliémie',
        ],
      },
      {
        id: 'r61-isur-ov2-gly1',
        question: 'Insuffisance corticotrope : anomalie glycémique attendue ?',
        reponses: [
          'Hypoglycémie',
          'Hyperglycémie à jeun',
          'Glycémie normale',
          'Hyperglycémie post-prandiale',
        ],
      },
      {
        id: 'r61-isur-i-def2',
        question: 'Insuffisance surrénale centrale : pourquoi l’aldostérone est-elle préservée ?',
        reponses: [
          'Régulation par la rénine-angiotensine',
          'Sécrétion d’aldostérone par l’hypophyse',
          'Compensation par le cortisol',
          'Production hépatique d’aldostérone',
        ],
      },
    ],
    proches: [
      'r61-isur-e-cort1',
      'r61-v71-244-02',
      'r61-isur-b3-k1',
      'r61-isur-b-cor3',
      'r61-isur-r3-mel1',
      'r61-adhy-d-cort1',
      'r61-v70-245-05',
      'r61-v71-245-08',
      'r61-v71-245-09',
      'r61-v71-245-17',
      'r61-v71-245-18',
      'r61-v71-245-21',
      'r61-v70-244-04',
      'r61-v71-244-05',
      'r61-v70-245-03',
      'r61-v71-245-07',
      'r61-v70-244-05',
      'r61-v70-244-26',
    ],
  },
  sevrage: {
    posees: [
      {
        id: 'r61-isur-w-cort',
        question: 'Insuffisance corticotrope : cause la plus fréquente ?',
        reponses: [
          'Sevrage de glucocorticoïdes prolongés',
          'Tuberculose surrénalienne',
          'Adrénalite auto-immune',
          'Hémorragie bilatérale des surrénales sous anticoagulant',
        ],
      },
      {
        id: 'r61-v71-245-14',
        question: 'Taux de cortisol et d’ACTH bas ensemble : quelle est la première explication ?',
        reponses: [
          'Arrêt d’une corticothérapie prolongée',
          'Tuberculose des surrénales',
          'Maladie d’Addison',
          'Métastases surrénaliennes',
        ],
      },
      {
        id: 'r61-isur-b-cor2',
        question: 'Corticothérapie longue : pourquoi décroître les doses ?',
        reponses: [
          'Hypophyse mise au repos',
          'Risque de rebond infectieux',
          'Prévention de l’ostéoporose',
          'Toxicité rénale',
        ],
      },
      {
        id: 'r61-v70-322-19',
        question: 'Arrêt brutal d’une corticothérapie longue : quel risque ?',
        reponses: ['Insuffisance surrénale', 'Hypercorticisme', 'Diabète', 'Acidose'],
      },
    ],
    proches: [
      'r61-isur-b-cor1',
      'r61-isur-b3-cort1',
      'r61-v71-245-10',
      'r61-v71-245-16',
      'r61-v71-332-25',
      'r61-v71-322-20',
      'r61-v70-330-03',
    ],
  },
  prednisone: {
    posees: [
      {
        id: 'r61-v70-245-02',
        question: 'Quelles formes locales de corticoïdes peuvent freiner la surrénale ?',
        reponses: [
          'Infiltrations et inhalés',
          'Collyres occasionnels',
          'Aucun autre',
          'Bain de bouche unique',
        ],
      },
      {
        id: 'r61-v70-188-72',
        question: 'CSI à forte dose au long cours : quelle complication endocrinienne rechercher ?',
        reponses: [
          'Insuffisance surrénalienne',
          'Hyperthyroïdie',
          'Hypothyroïdie',
          'Diabète insipide',
        ],
      },
    ],
    proches: ['r61-v71-245-12', 'r61-v71-188-18'],
  },
  adenomeCortisol: {
    posees: [
      {
        id: 'r61-obes-x-ex2',
        question:
          'Obèse, vergetures pourpres larges, amyotrophie proximale, ecchymoses : diagnostic à éliminer ?',
        reponses: [
          'Hypercorticisme',
          'Hypothyroïdie',
          'Acromégalie',
          'Insuffisance surrénale lente',
        ],
      },
      {
        id: 'r61-v71-253-16',
        question:
          'Obésité du tronc, ecchymoses et faiblesse des cuisses : quelle cause endocrinienne ?',
        reponses: [
          'Syndrome de Cushing',
          'Syndrome de Prader-Willi',
          'Hypothyroïdie',
          'Acromégalie',
        ],
      },
    ],
    proches: ['r61-v70-253-03', 'r61-v71-253-45'],
  },
  cushing: {
    posees: [
      {
        id: 'r61-dgk-b-pns2',
        question: 'Cushing par ACTH ectopique : cancer classique ?',
        reponses: [
          'Bronchique à petites cellules',
          'Adénocarcinome prostatique',
          'Carcinome épidermoïde ORL',
          'Lymphome de Hodgkin',
        ],
      },
      {
        id: 'r61-v70-053-05',
        question: 'Petite taille avec frein de croissance et prise de poids : hormone en excès ?',
        reponses: ['Cortisol', 'GH', 'T4', 'Insuline'],
      },
    ],
    proches: ['r61-v71-053-05'],
  },
  bloc: {
    posees: [
      {
        id: 'r61-isur-w-enf',
        question: 'Nouveau-née avec ambiguïté sexuelle et perte de sel : cause ?',
        reponses: [
          'Hyperplasie congénitale des surrénales',
          'Syndrome de Turner',
          'Hypothyroïdie congénitale',
          'Syndrome de Klinefelter à révélation néonatale',
        ],
      },
      {
        id: 'r61-isur-u2-enf1',
        question:
          'Nourrisson, vomissements, déshydratation, hyponatrémie, hyperkaliémie : diagnostic ?',
        reponses: [
          'Hyperplasie congénitale des surrénales',
          'Sténose hypertrophique du pylore du nourrisson',
          'Gastroentérite aiguë virale',
          'Tubulopathie de Bartter',
        ],
      },
      {
        id: 'r61-v70-245-09',
        question:
          'Dépistage néonatal : quel dosage détecte l’hyperplasie congénitale des surrénales ?',
        reponses: ['17-hydroxyprogestérone', 'TSH', 'Trypsine', 'Cortisol salivaire'],
      },
    ],
    proches: [
      'r61-isur-b-enf1',
      'r61-isur-b-enf2',
      'r61-isur-i-hcs2',
      'r61-isur-a-phy2',
      'r61-v71-245-02',
      'r61-v71-245-27',
      'r61-pub-l-adr2',
      'r61-v70-032-12',
      'r61-amen-n-hyp2',
    ],
  },
  hemorragie: {
    posees: [
      {
        id: 'edn-245-revelation',
        question:
          'Choc, douleurs abdominales et hyperkaliémie sous anticoagulant, sans antécédent : hypothèse ?',
        reponses: [
          'Insuffisance surrénale aiguë',
          'Occlusion intestinale aiguë sur bride',
          'Pancréatite aiguë',
          'Choc anaphylactique',
        ],
      },
      {
        id: 'r61-isur-i-isa2',
        question: 'Choc avec douleurs abdominales, hyponatrémie et hyperkaliémie : diagnostic ?',
        reponses: [
          'Insuffisance surrénale aiguë',
          'Pancréatite aiguë',
          'Occlusion intestinale',
          'Acidocétose diabétique',
        ],
      },
      {
        id: 'r61-isur-w-isa1',
        question: 'Suspicion d’insuffisance surrénale aiguë : conduite vis-à-vis des dosages ?',
        reponses: [
          'Traiter sans attendre les résultats',
          'Attendre le cortisol',
          'Faire un test au Synacthène d’abord',
          'Programmer une IRM hypophysaire en urgence',
        ],
      },
      {
        id: 'r61-isur-i-isa3',
        question: 'Purpura fulminans avec choc réfractaire : atteinte surrénale ?',
        reponses: [
          'Hémorragie surrénalienne bilatérale',
          'Adénome surrénalien sécrétant du cortisol',
          'Hyperplasie congénitale',
          'Phéochromocytome',
        ],
      },
    ],
    proches: [
      'r61-isur-n-urg1',
      'r61-v71-245-25',
      'r61-isur-w-isa2',
      'r61-isur-w-isa-sign',
      'r61-v70-151-35',
      'r61-v71-151-25',
      'r61-v70-215-07',
      'r61-v71-215-04',
      'r61-eos-o-np2',
      'r61-isur-o-dg2',
      'edn-245-prelevements',
    ],
  },
  iop: {
    posees: [
      {
        id: 'r61-amen-e-iop1',
        question: 'Insuffisance ovarienne prématurée : critère biologique ?',
        reponses: [
          'FSH > 25 UI/L deux fois',
          'AMH > 5 ng/mL',
          'Estradiol > 200 pg/mL',
          'LH < 1 UI/L',
        ],
      },
      {
        id: 'r61-v70-042-03',
        question: 'Aménorrhée avant 40 ans, FSH > 25 UI/L à deux reprises : diagnostic ?',
        reponses: [
          'Insuffisance ovarienne prématurée',
          'SOPK',
          'Prolactinome',
          'Aménorrhée hypothalamique',
        ],
      },
      {
        id: 'r61-v70-124-02',
        question: 'Femme de 51 ans hystérectomisée : quel dosage aide au diagnostic de ménopause ?',
        reponses: ['FSH', 'Prolactine', 'Testostérone', 'TSH'],
      },
      {
        id: 'r61-amen-e-iop2',
        question: 'Insuffisance ovarienne prématurée : durée du traitement hormonal substitutif ?',
        reponses: [
          'Jusqu’à l’âge de la ménopause',
          'Six mois',
          'Deux ans',
          'Pendant les symptômes',
        ],
      },
    ],
    proches: [
      'r61-v71-042-22',
      'r61-amen-h3-iop1',
      'r61-amen-w-iop',
      'r61-v71-042-29',
      'r61-v70-124-09',
      'r61-v71-124-27',
      'r61-v71-124-28',
      'r61-meno-g-hypo1',
      'r61-osp-ov1-meno',
    ],
  },
  marathon: {
    posees: [
      {
        id: 'r61-amen-w-ahf',
        question: 'Aménorrhée hypothalamique fonctionnelle : profil hormonal ?',
        reponses: [
          'FSH et LH basses ou normales',
          'FSH très haute',
          'FSH et LH hautes',
          'Testostérone haute',
        ],
      },
      {
        id: 'r61-amen-x2-axe2',
        question: 'Sport intensif et aménorrhée : mécanisme ?',
        reponses: [
          'Baisse de la pulsatilité de la GnRH',
          'Insuffisance ovarienne primitive auto-immune',
          'Hyperprolactinémie tumorale',
          'Synéchies utérines',
        ],
      },
      {
        id: 'r61-v71-042-16',
        question: 'Marathonienne, IMC à 17, règles absentes : quelle cause ?',
        reponses: [
          'Aménorrhée hypothalamique fonctionnelle',
          'Syndrome des ovaires polykystiques',
          'Ménopause précoce',
          'Synéchies',
        ],
      },
      {
        id: 'r61-v70-042-04',
        question: 'Aménorrhée hypothalamique fonctionnelle : quel risque à long terme ?',
        reponses: ['Ostéoporose', 'Cancer de l’endomètre', 'Hirsutisme', 'Obésité'],
      },
    ],
    proches: [
      'r61-v71-042-13',
      'r61-v71-042-14',
      'r61-v71-042-10',
      'r61-v71-042-11',
      'r61-v70-042-15',
      'r61-amen-d-gona1',
      'r61-v70-042-10',
      'r61-ifer-n-cau2',
      'r61-v71-038-14',
      'r61-v71-042-21',
      'r61-amen-x-se3',
      'r61-amen-d-gona2',
      'r61-adhy-w-ia2',
      'r61-v71-244-01',
      'r61-v71-244-50',
      'r61-v71-042-17',
    ],
  },
  prolactinome: {
    posees: [
      {
        id: 'r61-adhy-q-prl3',
        question: 'Prolactinome : traitement de première intention ?',
        reponses: [
          'Agoniste dopaminergique',
          'Chirurgie transsphénoïdale',
          'Radiothérapie hypophysaire',
          'Neuroleptique',
        ],
      },
      {
        id: 'r61-adhy-prl-homme',
        question: 'Mode de révélation habituel d’un prolactinome chez l’homme ?',
        reponses: [
          'Baisse de libido, impuissance',
          'Galactorrhée abondante isolée',
          'Hyperthyroïdie biologique',
          'Polyurie',
        ],
      },
      {
        id: 'r61-v71-035-10',
        question: 'Aménorrhée et galactorrhée : quelle hormone doser ?',
        reponses: ['Prolactine', 'Progestérone en phase lutéale', 'Ocytocine', 'Testostérone'],
      },
      {
        id: 'r61-v71-244-14',
        question: 'Hyperprolactinémie : que deviennent les gonadotrophines ?',
        reponses: ['FSH et LH basses', 'FSH et LH hautes', 'FSH basse, LH haute', 'ACTH haute'],
      },
    ],
    proches: [
      'r61-v71-244-23',
      'r61-v71-244-32',
      'r61-v70-244-11',
      'r61-v71-244-11',
      'r61-v69-312-13',
      'r61-amen-e-prl1',
    ],
  },
  risperidone: {
    posees: [
      {
        id: 'r61-amen-w-prl',
        question: 'Hyperprolactinémie modérée chez une patiente sous rispéridone : cause ?',
        reponses: [
          'Médicamenteuse',
          'Prolactinome',
          'Grossesse',
          'Insuffisance surrénale lente primitive',
        ],
      },
      {
        id: 'r61-adhy-prl-neuroleptique',
        question: 'Aménorrhée sous rispéridone, prolactine élevée : première démarche ?',
        reponses: [
          'Cause médicamenteuse, avis psy',
          'Arrêt immédiat de la rispéridone',
          'IRM hypophysaire d’emblée',
          'Cabergoline d’emblée',
        ],
      },
      {
        id: 'r61-v71-035-02',
        question: 'Quelle hormone élevée arrête les règles sous neuroleptique ?',
        reponses: ['Prolactine', 'TSH', 'Progestérone', 'Testostérone'],
      },
      {
        id: 'r61-v71-244-33',
        question:
          'Règles disparues, prolactine à 90 µg/L, neuroleptique récent : quelle hypothèse d’abord ?',
        reponses: [
          'Cause médicamenteuse',
          'Macroprolactinome',
          'Grossesse méconnue de six mois',
          'Insuffisance ovarienne prématurée',
        ],
      },
    ],
    proches: ['r61-v71-042-01', 'r61-v71-312-42', 'r61-v70-330-20', 'r61-v70-074-12'],
  },
  tige: {
    posees: [
      {
        id: 'r61-adhy-f-irm1',
        question: 'Macroadénome non sécrétant avec prolactine modérément élevée : mécanisme ?',
        reponses: [
          'Déconnexion de la tige',
          'Sécrétion tumorale',
          'Insuffisance rénale',
          'Hypothyroïdie',
        ],
      },
      {
        id: 'r61-adhy-q-prl1',
        question:
          'Macroadénome non sécrétant comprimant la tige pituitaire : effet sur la prolactine ?',
        reponses: [
          'Hyperprolactinémie modérée',
          'Prolactine effondrée',
          'Prolactine inchangée',
          'Hyperprolactinémie > 500 ng/mL',
        ],
      },
      {
        id: 'r61-amen-d3-prl1',
        question: 'Macroadénome non sécrétant : mécanisme de l’hyperprolactinémie ?',
        reponses: [
          'Levée du frein dopaminergique',
          'Sécrétion tumorale de prolactine',
          'Stimulation par la TRH',
          'Excès d’œstrogènes',
        ],
      },
      {
        id: 'r61-v71-244-34',
        question:
          'Tumeur non sécrétante de 25 mm écrasant la tige pituitaire : quelle anomalie hormonale en résulte ?',
        reponses: [
          'Hyperprolactinémie modérée',
          'Hypercortisolisme',
          'Hyperthyroïdie centrale',
          'Excès d’hormone de croissance',
        ],
      },
    ],
    proches: ['r61-amen-e-prl2', 'r61-v71-042-02', 'r61-v71-042-03', 'r61-v71-244-44'],
  },
  kallmann: {
    posees: [
      {
        id: 'r61-amen-w-gona',
        question: 'Aménorrhée primaire, impubérisme, anosmie : diagnostic ?',
        reponses: [
          'Syndrome de Kallmann',
          'Syndrome de Turner',
          'Syndrome de Sheehan',
          'Syndrome des ovaires polykystiques',
        ],
      },
      {
        id: 'r61-pub-b-ret2',
        question: 'Retard pubertaire avec anosmie : diagnostic ?',
        reponses: [
          'Syndrome de Kallmann',
          'Syndrome de Turner',
          'Retard simple constitutionnel',
          'Syndrome de Prader-Willi',
        ],
      },
      {
        id: 'r61-pub-a-img2',
        question: 'Hypogonadisme hypogonadotrope avec anosmie : structure à voir en IRM ?',
        reponses: ['Bulbes olfactifs', 'Glandes surrénales', 'Corps calleux', 'Thyroïde'],
      },
      {
        id: 'r61-v71-042-15',
        question: 'Défaut de migration des neurones à GnRH et odorat absent : quel syndrome ?',
        reponses: [
          'Syndrome de Kallmann',
          'Syndrome de Rokitansky',
          'Syndrome de Klinefelter',
          'Syndrome d’Asherman',
        ],
      },
    ],
    proches: ['r61-v71-049-01', 'r61-adhy-ov2-gon1', 'r61-v71-244-21'],
  },
  turner: {
    posees: [
      {
        id: 'r61-v70-049-01',
        question: 'Retard pubertaire avec FSH et LH élevées : origine ?',
        reponses: ['Gonadique', 'Hypothalamique', 'Fonctionnelle', 'Hypophysaire'],
      },
      {
        id: 'r61-meno-q-and1',
        question: 'Testostérone basse : dosage distinguant origine testiculaire et centrale ?',
        reponses: ['LH', 'TSH', 'Prolactine', 'Cortisol'],
      },
      {
        id: 'r61-v71-053-13',
        question: 'Quel examen affirme un syndrome de Turner ?',
        reponses: ['Caryotype', 'Échographie des ovaires', 'Dosage de FSH', 'Âge osseux'],
      },
      {
        id: 'r61-v71-042-12',
        question: 'Syndrome de Turner découvert au lycée : quel trouble des règles le révèle ?',
        reponses: [
          'Aménorrhée primaire',
          'Aménorrhée secondaire à un stress',
          'Oligoménorrhée',
          'Ménorragies',
        ],
      },
    ],
    proches: ['r61-rcsp-x-dg5', 'r61-v71-053-04', 'r61-v71-038-07'],
  },
  hamartome: {
    posees: [
      {
        id: 'r61-v70-049-13',
        question: 'Crises de rire incontrôlables et puberté à 3 ans : quelle lésion ?',
        reponses: [
          'Hamartome hypothalamique',
          'Craniopharyngiome',
          'Méningiome',
          'Kyste arachnoïdien',
        ],
      },
      {
        id: 'r61-v70-049-08',
        question: 'Puberté précoce centrale chez un garçon : quelle imagerie systématique ?',
        reponses: ['IRM cérébrale', 'Scanner thoracique', 'Scintigraphie', 'Échographie cardiaque'],
      },
      {
        id: 'r61-v70-049-04',
        question: 'Puberté précoce : quel volume ovarien indique une stimulation centrale ?',
        reponses: ['Plus de 2 mL', 'Moins de 0,5 mL', 'Plus de 20 mL', 'Exactement 1 mL'],
      },
      {
        id: 'r61-v71-049-11',
        question:
          'Testicules développés à 8 ans, LH élevée : quel examen réaliser dans tous les cas ?',
        reponses: [
          'IRM cérébrale',
          'Scanner abdominal',
          'Radiographie du thorax',
          'Échographie rénale',
        ],
      },
    ],
    proches: [
      'r61-pub-u3-sex1',
      'r61-v71-049-13',
      'r61-v71-049-10',
      'r61-v70-049-10',
      'r61-v71-049-17',
      'r61-v71-049-18',
      'r61-v70-049-09',
      'r61-v70-053-15',
    ],
  },
  mccune: {
    posees: [
      {
        id: 'r61-pub-l-pp3',
        question: 'Puberté précoce, réponse plate au test LHRH : origine ?',
        reponses: [
          'Périphérique',
          'Centrale idiopathique',
          'Hamartome hypothalamique',
          'Prémature thélarche',
        ],
      },
      {
        id: 'r61-pub-d-prec2',
        question: 'Puberté précoce avec taches café au lait et dysplasie osseuse : syndrome ?',
        reponses: [
          'McCune-Albright',
          'Neurofibromatose de type 2',
          'Syndrome de Kallmann',
          'Syndrome de Turner',
        ],
      },
      {
        id: 'r61-pub-a-pp2',
        question:
          'Taches café au lait à bords en « côte du Maine » et puberté précoce : diagnostic ?',
        reponses: [
          'McCune-Albright',
          'Neurofibromatose de type 1',
          'Syndrome de Turner',
          'Syndrome de Kallmann',
        ],
      },
    ],
    proches: ['r61-v70-049-07'],
  },
  synechies: {
    posees: [
      {
        id: 'r61-amen-w-uterin',
        question: 'Aménorrhée secondaire après curetage endo-utérin : diagnostic ?',
        reponses: [
          'Synéchie utérine',
          'Atrophie utérine congénitale',
          'Hyperprolactinémie',
          'Syndrome des ovaires polykystiques',
        ],
      },
      {
        id: 'r61-v70-042-02',
        question: 'Aménorrhée après curetage, test aux progestatifs négatif, FSH normale : cause ?',
        reponses: ['Synéchies utérines', 'Insuffisance ovarienne', 'Prolactinome', 'Anorexie'],
      },
      {
        id: 'r61-v70-042-07',
        question: 'Saignement après 10 jours de progestatif : que prouve-t-il ?',
        reponses: [
          'Imprégnation en œstrogènes',
          'Grossesse débutante',
          'Insuffisance ovarienne',
          'Synéchies utérines',
        ],
      },
      {
        id: 'r61-amen-g3-ash1',
        question: 'Synéchie utérine suspectée : examen diagnostique de référence ?',
        reponses: [
          'Hystéroscopie',
          'Scanner abdomino-pelvien',
          'Cœlioscopie diagnostique',
          'Dosage de la FSH',
        ],
      },
    ],
    proches: [
      'r61-v71-042-23',
      'r61-v71-042-27',
      'r61-amen-d-ash1',
      'r61-amen-e-mrkh1',
      'r61-v71-042-26',
      'r61-v71-042-25',
    ],
  },
};
