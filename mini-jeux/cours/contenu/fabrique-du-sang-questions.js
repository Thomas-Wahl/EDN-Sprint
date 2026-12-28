'use strict';

// Questions de la banque que ce cours aide à trouver, copiées telles quelles par
// questions-cours.cjs : corriger la banque, jamais ce fichier. La première réponse est la bonne.
// « proches » : autres questions de la même idée, pour repérer où le joueur se trompe.
const questionsDuCours = {
  fer: {
    posees: [
      {
        id: 'r61-an-v2-arbre',
        question:
          'Anémie microcytaire, ferritine basse : étape suivante chez une femme ménopausée ?',
        reponses: [
          'Endoscopies digestives',
          'Électrophorèse de l’hémoglobine',
          'Myélogramme',
          'Fer IV sans bilan',
        ],
      },
      {
        id: 'r61-fer-ov1-ferr',
        question: 'Anémie microcytaire : premier examen biologique du bilan martial ?',
        reponses: ['Ferritinémie', 'Fer sérique', 'Électrophorèse de l’hémoglobine', 'Myélogramme'],
      },
      {
        id: 'r61-v70-219-11',
        question: 'Carence martiale : que devient la transferrine ?',
        reponses: ['Elle augmente', 'Elle s’effondre', 'Elle est stable', 'Elle disparaît'],
      },
      {
        id: 'r61-v71-219-09',
        question: 'Fer oral commencé il y a huit jours : quelles cellules augmentent d’abord ?',
        reponses: ['Réticulocytes', 'Plaquettes', 'Lymphocytes', 'Hématies âgées'],
      },
    ],
    proches: [
      'r61-v71-213-78',
      'r61-v70-213-04',
      'r61-v71-219-05',
      'r61-fer-w-causes-homme',
      'r61-v71-213-31',
      'r61-v71-219-48',
      'r61-v70-219-17',
      'r61-fer-b-def2',
      'r61-an-ov3-fer1',
      'r61-fer-b-trt3',
      'r61-fer-t3-dur1',
      'r61-v71-219-11',
      'r61-fer-v-ttt',
      'r61-v71-213-76',
      'r61-v71-219-02',
      'r61-v71-219-54',
      'r61-an-w-premiere',
      'r61-fer-v-bilan',
      'r61-fer-c-bil2',
      'r61-v71-213-111',
      'r61-an-x-mi3',
      'r61-fer-s-bio1',
      'r61-v71-219-22',
      'r61-v70-219-10',
    ],
  },
  inflammation: {
    posees: [
      {
        id: 'r61-an-x-ty3',
        question: 'Anémie inflammatoire : hormone responsable de la séquestration du fer ?',
        reponses: ['Hepcidine', 'Érythropoïétine', 'Transferrine', 'Haptoglobine'],
      },
      {
        id: 'r61-v71-219-18',
        question: 'Ferritine élevée avec fer sérique bas : quelle cause ?',
        reponses: ['Inflammation', 'Hémochromatose', 'Transfusions répétées', 'Hémolyse chronique'],
      },
      {
        id: 'r61-v71-219-03',
        question: 'Ferritine rendue ininterprétable par l’inflammation : quel rapport calculer ?',
        reponses: [
          'Coefficient de saturation de la transferrine',
          'Rapport albumine/créatinine',
          'Index mitotique',
          'Clairance de la créatinine',
        ],
      },
      {
        id: 'r61-v70-219-16',
        question: 'Inflammation et carence en fer : quel dosage départage ?',
        reponses: [
          'Coefficient de saturation de la transferrine',
          'Fer sérique isolé',
          'Vitamine B12',
          'Haptoglobine',
        ],
      },
    ],
    proches: [
      'r61-v71-213-16',
      'r61-v70-219-09',
      'r61-v71-219-47',
      'r61-v71-213-48',
      'r61-v71-219-36',
      'r61-fer-w-bio-recep',
      'r61-fer-g-bil1',
      'r61-fer-ferritine',
      'r61-v71-219-31',
      'r61-fer-m-def1',
      'r61-v70-219-21',
      'r61-v71-219-27',
    ],
  },
  b12: {
    posees: [
      {
        id: 'r61-an-w-arbre-macro',
        question: 'Anémie macrocytaire arégénérative : premiers dosages ?',
        reponses: [
          'Vitamine B12 et folates',
          'Électrophorèse de l’hémoglobine',
          'Haptoglobine',
          'Test de Coombs direct',
        ],
      },
      {
        id: 'r61-v71-213-03',
        question:
          'Macrocytose sans dosage vitaminique : quel danger à donner l’acide folique isolément ?',
        reponses: [
          'Aggraver des lésions neurologiques',
          'Déclencher une hémolyse',
          'Provoquer une thrombose',
          'Bloquer l’absorption du fer',
        ],
      },
      {
        id: 'r61-v71-213-02',
        question: 'Folates : combien de temps durent les réserves de l’organisme ?',
        reponses: ['3 à 4 mois', '3 à 4 jours', '3 à 5 ans', '10 à 15 ans'],
      },
      {
        id: 'r61-v71-213-01',
        question: 'Carence en vitamine B12 : combien de temps tiennent les réserves du foie ?',
        reponses: ['Plusieurs années', 'Quelques jours', 'Trois semaines', 'Quatre mois'],
      },
    ],
    proches: [
      'r61-v71-213-55',
      'r61-v70-212-06',
      'r61-v71-214-73',
      'r61-v71-192-18',
      'r61-smdy-z-hg3',
      'r61-v71-213-04',
      'r61-v71-213-54',
      'r61-v71-213-52',
      'r61-v71-303-08',
      'r61-v70-303-05',
    ],
  },
  rein: {
    posees: [
      {
        id: 'r61-v71-213-46',
        question: 'DFG à 18 mL/min, hémoglobine à 9 g/dL, fer normal : quel mécanisme ?',
        reponses: [
          'Défaut d’érythropoïétine',
          'Hémolyse chronique',
          'Carence en folates',
          'Envahissement médullaire',
        ],
      },
      {
        id: 'r61-an-w-types-ira',
        question:
          'Insuffisance rénale chronique stade 4, anémie normocytaire arégénérative : mécanisme principal ?',
        reponses: [
          'Défaut d’érythropoïétine',
          'Hémolyse intravasculaire',
          'Carence en vitamine B12',
          'Saignement digestif occulte',
        ],
      },
      {
        id: 'r61-v70-213-05',
        question: 'Anémie normocytaire arégénérative : trois dosages courants à demander ?',
        reponses: [
          'Créatinine, TSH, CRP',
          'Ferritine, plomb, cuivre',
          'Amylase, lipase, CA 19-9',
          'IgE, tryptase, histamine',
        ],
      },
    ],
    proches: ['r61-irc-w-clin-anemie', 'r61-v71-213-73', 'r61-v70-264-22', 'r61-irc-ov3-epo1'],
  },
  hemorragie: {
    posees: [
      {
        id: 'r61-an-w-hemorr',
        question: 'Hémorragie aiguë récente, hémoglobine initiale normale : pourquoi ?',
        reponses: [
          'L’hémodilution n’a pas eu lieu',
          'L’hémorragie est sans gravité',
          'Le prélèvement est forcément erroné',
          'Une polyglobulie préexistait',
        ],
      },
      {
        id: 'r61-v71-213-81',
        question: 'Anémie régénérative, haptoglobine normale : quelle cause évoquer ?',
        reponses: [
          'Hémorragie aiguë récente',
          'Insuffisance rénale chronique',
          'Carence en folates',
          'Aplasie médullaire',
        ],
      },
      {
        id: 'r61-an-u-urg1',
        question: 'Hémorragie aiguë : délai d’apparition de la réticulocytose ?',
        reponses: ['3 à 5 jours', 'Immédiate', 'Après 3 semaines', 'Après 2 mois'],
      },
      {
        id: 'r61-nfs-g3-reti1',
        question: 'Anémie normocytaire avec réticulocytes à 250 G/L : orientation ?',
        reponses: [
          'Hémolyse ou hémorragie',
          'Insuffisance médullaire',
          'Carence en folates',
          'Anémie inflammatoire',
        ],
      },
    ],
    proches: [
      'r61-v70-213-36',
      'r61-v71-213-21',
      'r61-an-v-diag-reticulo',
      'r61-an-w-diag-retic',
      'r61-v71-212-01',
      'r61-v71-213-49',
      'r61-an-x-no1',
      'r61-nfs-t-val2',
    ],
  },
  hemolyse: {
    posees: [
      {
        id: 'r61-v70-213-24',
        question: 'Anémie hémolytique : premier test à demander ?',
        reponses: ['Coombs direct', 'Myélogramme', 'Endoscopie', 'Électrophorèse des protéines'],
      },
      {
        id: 'r61-v71-213-45',
        question:
          'Ictère, réticulocytes à 280 G/L, IgG fixées sur les hématies : quel diagnostic ?',
        reponses: [
          'Anémie hémolytique auto-immune',
          'Anémie de Biermer',
          'Sphérocytose héréditaire',
          'Anémie inflammatoire',
        ],
      },
      {
        id: 'r61-v71-213-124',
        question: 'Hémolyse : quel marqueur s’effondre dans le sang ?',
        reponses: ['L’haptoglobine', 'La LDH', 'La bilirubine libre', 'Les réticulocytes'],
      },
      {
        id: 'r61-v71-213-47',
        question: 'Hémolyse à IgG chaudes : par quel traitement commencer ?',
        reponses: ['Corticothérapie', 'Splénectomie', 'Ferrothérapie', 'Plasmaphérèse'],
      },
    ],
    proches: [
      'r61-v70-213-09',
      'r61-an-w-types-hemol',
      'r61-v71-213-125',
      'r61-v71-275-27',
      'r61-v70-213-37',
      'r61-v71-213-82',
      'r61-v71-213-74',
      'r61-an-ov3-cmb1',
      'r61-v70-275-06',
      'r61-v71-192-21',
      'r61-v70-192-08',
      'r61-v70-278-17',
      'r61-ict-w-hemol',
      'r61-v70-278-21',
    ],
  },
  microangiopathie: {
    posees: [
      {
        id: 'r61-an-z2-sch1',
        question: 'Anémie hémolytique avec schizocytes et thrombopénie : diagnostic à évoquer ?',
        reponses: [
          'Microangiopathie thrombotique',
          'Sphérocytose héréditaire',
          'Purpura thrombopénique immunologique',
          'Carence en folates',
        ],
      },
      {
        id: 'r61-v71-212-34',
        question: 'Anémie hémolytique avec thrombopénie : que chercher en urgence sur le frottis ?',
        reponses: [
          'Des schizocytes',
          'Des plasmocytes',
          'Des cellules de Sternberg',
          'Des corps d’Auer',
        ],
      },
      {
        id: 'r61-v70-214-12',
        question: 'Fièvre, confusion, anémie hémolytique, plaquettes à 12 G/L : urgence ?',
        reponses: ['PTT', 'PTI', 'Carence en B12', 'MNI'],
      },
    ],
    proches: [
      'r61-v71-212-09',
      'r61-tf-ov4-ptt1',
      'r61-v70-214-26',
      'r61-dia-b-ret2',
      'r61-nfs-s3-mat1',
      'r61-v70-213-26',
      'r61-thr-ov3-ptt1',
      'r61-nfs-w-qualit-schizo',
      'r61-v70-355-37',
      'r61-v71-355-03',
    ],
  },
  thalassemie: {
    posees: [
      {
        id: 'r61-v71-213-80',
        question: 'Pseudopolyglobulie microcytaire et HbA2 élevée : quel diagnostic ?',
        reponses: [
          'Thalassémie mineure',
          'Carence en fer',
          'Drépanocytose homozygote',
          'Saturnisme',
        ],
      },
      {
        id: 'r61-fer-c3-elec1',
        question: 'Microcytose de l’enfant, ferritine normale sans inflammation : examen ?',
        reponses: [
          'Électrophorèse de l’hémoglobine',
          'Myélogramme',
          'Fibroscopie œso-gastro-duodénale',
          'Dosage de la vitamine B12',
        ],
      },
      {
        id: 'r61-an-w-enf-thal',
        question:
          'Enfant d’origine méditerranéenne, microcytose marquée, ferritine normale : examen ?',
        reponses: [
          'Électrophorèse de l’hémoglobine',
          'Myélogramme',
          'Dosage de la vitamine B12 sérique',
          'Test de Coombs direct polyspécifique',
        ],
      },
    ],
    proches: [
      'r61-nfs-b-lig2',
      'r61-v71-212-13',
      'r61-an-ov1-thal',
      'r61-v71-212-06',
      'r61-v69-212-01',
    ],
  },
  erythroblastopenie: {
    posees: [
      {
        id: 'r61-v70-212-20',
        question: 'Anémie profonde, réticulocytes à 5 G/L : quelle urgence virale évoquer ?',
        reponses: [
          'Érythroblastopénie',
          'Hémolyse aiguë',
          'Séquestration splénique',
          'Hémorragie occulte',
        ],
      },
      {
        id: 'r61-v71-212-11',
        question: 'Drépanocytose et parvovirus B19 : quel accident hématologique ?',
        reponses: ['Érythroblastopénie', 'Myélofibrose', 'Hémolyse aiguë', 'Agranulocytose'],
      },
      {
        id: 'r61-v70-213-30',
        question: 'Drépanocytaire, anémie profonde, réticulocytes à 5 G/L : virus ?',
        reponses: ['Parvovirus B19', 'Rotavirus', 'VRS', 'Adénovirus'],
      },
    ],
    proches: ['r61-v71-213-65', 'r61-v70-213-52'],
  },
  aplasie: {
    posees: [
      {
        id: 'r61-an-w-arbre-normo',
        question:
          'Anémie normocytaire arégénérative, bilan simple négatif, autres lignées basses : examen ?',
        reponses: [
          'Myélogramme',
          'Test de Coombs direct',
          'Scanner abdominal',
          'Dosage de l’haptoglobine',
        ],
      },
      {
        id: 'r61-nfs-s3-ret1',
        question: 'Anémie normocytaire, réticulocytes à 40 G/L : origine ?',
        reponses: [
          'Centrale (médullaire)',
          'Hémolyse périphérique',
          'Saignement aigu récent',
          'Phase de réparation',
        ],
      },
      {
        id: 'r61-v71-213-23',
        question: 'Anémie avec 30 G/L de réticulocytes : quel qualificatif ?',
        reponses: ['Arégénérative', 'Régénérative', 'Hémolytique', 'Mégaloblastique'],
      },
    ],
    proches: ['r61-agra-y-nf2', 'r61-v71-315-05'],
  },
  myelodysplasie: {
    posees: [
      {
        id: 'r61-smdy-w-diff',
        question: 'Anémie macrocytaire : dosages à faire avant d’évoquer un SMD ?',
        reponses: [
          'Vitamine B12 et folates',
          'Ferritine sans autre dosage',
          'Troponine',
          'Électrophorèse de l’hémoglobine',
        ],
      },
      {
        id: 'r61-v71-316-21',
        question: 'Cytopénie macrocytaire : que faut-il éliminer avant d’évoquer un SMD ?',
        reponses: [
          'Une carence en B12',
          'Un déficit en G6PD',
          'Un manque de zinc',
          'Une thalassémie',
        ],
      },
      {
        id: 'r61-v71-214-56',
        question:
          'Macrocytose, cytopénies et dysplasie après 70 ans : quelle maladie de la moelle ?',
        reponses: ['Myélodysplasie', 'Aplasie médullaire', 'Myélome indolent', 'Polyglobulie'],
      },
    ],
    proches: [
      'r61-an-ov3-smd1',
      'r61-smdy-v-nfs',
      'r61-smdy-w-nfs',
      'r61-smdy-h-def1',
      'r61-v71-212-07',
      'r61-v71-316-20',
      'r61-v71-316-19',
    ],
  },
};
