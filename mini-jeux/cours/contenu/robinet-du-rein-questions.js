'use strict';

// Questions de la banque que ce cours aide à trouver, copiées telles quelles par
// questions-cours.cjs : corriger la banque, jamais ce fichier. La première réponse est la bonne.
// « proches » : autres questions de la même idée, pour repérer où le joueur se trompe.
const questionsDuCours = {
  hemorragie: {
    posees: [
      {
        id: 'r61-crea-w-fonc',
        question: 'Insuffisance rénale fonctionnelle : natriurèse ?',
        reponses: ['< 20 mmol/L', '> 40 mmol/L', '> 100 mmol/L', '> 200 mmol/L'],
      },
      {
        id: 'r61-ira-v-fonct',
        question:
          'IRA avec natriurèse < 20 mmol/L et rapport urée urinaire/plasmatique élevé. Type ?',
        reponses: ['Fonctionnelle', 'Nécrose tubulaire aiguë', 'Obstructive', 'Glomérulaire'],
      },
    ],
    proches: ['r61-crea-e-fena1', 'r61-isur-e-ir1', 'r61-v70-280-11', 'r61-v71-280-22'],
  },
  primaire: {
    posees: [
      {
        id: 'r61-hta-w-sec-hyperaldo',
        question: 'HTA avec hypokaliémie spontanée : cause secondaire à évoquer ?',
        reponses: [
          'Hyperaldostéronisme primaire',
          'Phéochromocytome',
          'Hypothyroïdie',
          'Coarctation de l’aorte de l’enfant',
        ],
      },
      {
        id: 'r61-v71-224-33',
        question:
          '170/105, crampes, K+ à 2,9 mmol/L sans diurétique : quelle maladie surrénalienne ?',
        reponses: [
          'Hyperaldostéronisme primaire',
          'Phéochromocytome',
          'Maladie d’Addison',
          'Bloc en 21-hydroxylase',
        ],
      },
      {
        id: 'r61-v70-224-02',
        question: 'Bilan initial d’HTA : quel ionogramme oriente vers un hyperaldostéronisme ?',
        reponses: ['Hypokaliémie', 'Hypercalcémie', 'Hyponatrémie', 'Hyperkaliémie'],
      },
    ],
    proches: ['r61-v71-224-06', 'r61-v71-224-54', 'r61-hta-n-sec1', 'r61-v71-224-27'],
  },
  addison: {
    posees: [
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
        id: 'r61-isur-i-isa2',
        question: 'Choc avec douleurs abdominales, hyponatrémie et hyperkaliémie : diagnostic ?',
        reponses: [
          'Insuffisance surrénale aiguë',
          'Pancréatite aiguë',
          'Occlusion intestinale',
          'Acidocétose diabétique',
        ],
      },
    ],
    proches: [
      'r61-isur-revelatrice',
      'r61-isur-b-enf2',
      'r61-isur-a-phy2',
      'r61-isur-u2-enf1',
      'r61-v71-245-20',
    ],
  },
  corticotrope: {
    posees: [
      {
        id: 'r61-isur-b3-k1',
        question: 'Insuffisance corticotrope : pourquoi la kaliémie est-elle normale ?',
        reponses: [
          'Aldostérone préservée',
          'Excès de mélatonine',
          'Perte digestive de potassium',
          'Hypersécrétion de catécholamines',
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
      {
        id: 'r61-v71-245-21',
        question: 'Addison ou déficit en ACTH : quelle différence sur l’ionogramme du second ?',
        reponses: [
          'Pas d’hyperkaliémie',
          'Pas d’hyponatrémie',
          'Hypernatrémie franche',
          'Hyperchlorémie',
        ],
      },
    ],
    proches: [
      'r61-isur-corticotrope',
      'r61-isur-e-cort1',
      'r61-v70-245-05',
      'r61-v71-245-09',
      'r61-v71-245-18',
      'r61-adhy-d-cort1',
      'r61-v71-244-02',
    ],
  },
  iec: {
    posees: [
      {
        id: 'r61-v71-234-86',
        question:
          'Bloqueur du SRAA et antialdostérone : quel danger impose un ionogramme à une semaine ?',
        reponses: ['Hyperkaliémie', 'Hypercalcémie', 'Hypernatrémie', 'Hypophosphatémie'],
      },
      {
        id: 'r61-v71-264-27',
        question: 'MRC sous ARA2 et spironolactone : quel dosage surveiller surtout ?',
        reponses: ['Kaliémie', 'Uricémie', 'Phosphorémie', 'Calcémie'],
      },
    ],
    proches: [
      'r61-irc-w-iec-kali',
      'r61-v71-264-71',
      'r61-v71-224-64',
      'r61-ekg-ov4-hk1',
      'r61-ic-ov3-hk1',
    ],
  },
  spironolactone: {
    posees: [
      {
        id: 'r61-v70-257-18',
        question: 'Spironolactone et insuffisance rénale : quel danger ?',
        reponses: ['Hyperkaliémie', 'Hypokaliémie', 'Hypercalcémie', 'Alcalose'],
      },
      {
        id: 'r61-v71-257-18',
        question: 'Quel diurétique s’oppose à l’aldostérone du cirrhotique ?',
        reponses: ['Spironolactone', 'Hydrochlorothiazide', 'Mannitol', 'Acétazolamide'],
      },
      {
        id: 'r61-v71-234-26',
        question: 'Quel sel de régime proscrire sous spironolactone ?',
        reponses: ['Sel de potassium', 'Sel iodé', 'Fleur de sel', 'Sel marin'],
      },
    ],
    proches: ['r61-v71-257-33', 'r61-v71-234-113', 'r61-v71-231-16', 'r61-v70-264-16'],
  },
  furosemide: {
    posees: [
      {
        id: 'r61-v71-231-17',
        question: 'Laxatifs ou diurétique, dépression de ST, onde après T : quel trouble ?',
        reponses: ['Hypokaliémie', 'Hypercalcémie', 'Hyperkaliémie', 'Hypernatrémie'],
      },
      {
        id: 'r61-v71-237-11',
        question: 'Extrasystoles sous diurétique : quel résultat du ionogramme redouter ?',
        reponses: ['Hypokaliémie', 'Hypernatrémie', 'Hypercalcémie', 'Hyperchlorémie'],
      },
    ],
    proches: ['r61-ekg-ov4-hpk1', 'r61-v71-257-32', 'r61-ic-f-oap1', 'r61-v70-237-18'],
  },
  vomissements: {
    posees: [
      {
        id: 'r61-bou-w-bilan',
        question: 'Boulimie avec vomissements fréquents : anomalie ionique à rechercher ?',
        reponses: [
          'Hypokaliémie',
          'Hyperkaliémie',
          'Hypercalcémie',
          'Hypernatrémie par diabète insipide',
        ],
      },
      {
        id: 'r61-dab-x-pyl4',
        question: 'Sténose du pylore : trouble ionique attendu ?',
        reponses: [
          'Alcalose hypochlorémique hypokaliémique',
          'Acidose hyperchlorémique',
          'Acidose lactique',
          'Alcalose respiratoire',
        ],
      },
      {
        id: 'r61-v71-090-47',
        question:
          'Parotides hypertrophiées, dents érodées et kaliémie basse : quelle cause commune ?',
        reponses: [
          'Vomissements répétés',
          'Prise de corticoïdes pendant un an',
          'Oreillons récidivants',
          'Port d’un appareil dentaire',
        ],
      },
    ],
    proches: [
      'r61-occ-c-bio2',
      'r61-am-s-cli2',
      'r61-tca-q-am2',
      'r61-am-q3-kal1',
      'r61-v71-071-17',
      'r61-v71-071-20',
      'r61-v71-071-24',
      'r61-v71-071-52',
    ],
  },
};
