'use strict';

// Questions de la banque que ce cours aide à trouver, copiées telles quelles par
// questions-cours.cjs : corriger la banque, jamais ce fichier. La première réponse est la bonne.
// « proches » : autres questions de la même idée, pour repérer où le joueur se trompe.
const questionsDuCours = {
  hemorragie: {
    posees: [
      {
        id: 'r61-v71-332-31',
        question:
          'Accident de scooter, ventre tendu, pouls à 130, hémoglobine à 13 : quel choc redouter ?',
        reponses: ['Hémorragique', 'Vagal', 'Septique', 'Neurogénique'],
      },
      {
        id: 'r61-v70-332-13',
        question: 'Choc et pâleur, hémoglobine normale à l’arrivée : quel type craindre ?',
        reponses: ['Hémorragique', 'Neurogénique', 'Anaphylactique', 'Septique'],
      },
      {
        id: 'r61-choc-t3-sto1',
        question: 'Choc hémorragique traumatique : priorité thérapeutique ?',
        reponses: [
          'Arrêt rapide du saignement',
          'Remplissage massif par cristalloïdes',
          'Corticothérapie à forte dose',
          'Imagerie corps entier avant tout geste',
        ],
      },
      {
        id: 'r61-v71-213-35',
        question: 'Choc hémorragique, Hb à 13 g/dL à l’arrivée : comment l’expliquer ?',
        reponses: [
          'L’hémodilution n’a pas eu lieu',
          'La rate a libéré ses réserves',
          'La moelle a déjà compensé',
          'Le laboratoire a hémolysé le tube',
        ],
      },
    ],
    proches: [
      'r61-v71-332-16',
      'r61-choc-w-hemorr',
      'r61-v70-332-05',
      'r61-choc-b-hem1',
      'r61-choc-ov1-ns',
      'r61-abd-ov3-rate1',
      'r61-artm-u-aaa1',
      'r61-v71-225-29',
      'r61-v71-225-30',
      'r61-tf-w-cgr-hemorr',
      'r61-v71-279-121',
      'r61-v71-355-23',
      'r61-v71-035-14',
    ],
  },
  debutante: {
    posees: [
      {
        id: 'r61-choc-t3-pa1',
        question: 'État de choc débutant : pression artérielle ?',
        reponses: [
          'Peut rester normale',
          'Toujours effondrée',
          'Toujours élevée',
          'Imprenable dès le début du choc',
        ],
      },
      {
        id: 'r61-v70-332-11',
        question: 'Choc : que traduit un temps de recoloration allongé ?',
        reponses: ['Vasoconstriction cutanée', 'Anémie ferriprive', 'Fièvre', 'Jaunisse'],
      },
      {
        id: 'r61-v70-332-12',
        question: 'Choc : que mesure la pression pulsée pincée ?',
        reponses: [
          'Baisse du volume d’éjection',
          'Hausse des résistances seules',
          'Excès de volume',
          'Fièvre',
        ],
      },
      {
        id: 'r61-v71-203-41',
        question: 'Dyspnée, extrémités froides, recoloration à cinq secondes : que craindre ?',
        reponses: ['État de choc', 'Crise d’angoisse aiguë', 'Anémie chronique', 'Alcalose'],
      },
    ],
    proches: [
      'r61-choc-w-signes',
      'r61-v71-332-35',
      'r61-v70-332-02',
      'r61-v71-332-39',
      'r61-v70-203-07',
      'r61-v71-203-16',
      'r61-v70-203-26',
      'r61-v71-213-110',
      'r61-v71-269-07',
      'r61-v71-269-15',
      'r61-v70-230-14',
      'r61-gu-b-geu1',
      'r61-v70-025-05',
      'r61-algp-w-geu',
      'r61-algp-z-kyste',
      'r61-sep3-w-diag-marb',
    ],
  },
  gastro: {
    posees: [
      {
        id: 'r61-choc-t3-hyp1',
        question: 'Choc avec diarrhée profuse et pli cutané : mécanisme ?',
        reponses: ['Hypovolémique', 'Cardiogénique', 'Obstructif', 'Anaphylactique'],
      },
      {
        id: 'r61-v71-332-23',
        question:
          'Vomissements depuis trois jours, veines plates, langue sèche, pression à 75 : quel type de choc ?',
        reponses: ['Hypovolémique', 'Cardiogénique', 'Anaphylactique', 'Obstructif'],
      },
      {
        id: 'r61-v70-234-26',
        question: 'Choc avec jugulaires plates : cardiogénique ou autre ?',
        reponses: [
          'Plutôt hypovolémique',
          'Plutôt tamponnade',
          'Cardiogénique droit',
          'Pneumothorax',
        ],
      },
      {
        id: 'r61-v71-332-41',
        question: 'Échographie en état de choc : quel aspect évoque une hypovolémie ?',
        reponses: [
          'Veine cave collabée',
          'Ventricule droit dilaté',
          'Épanchement compressif',
          'FEVG effondrée',
        ],
      },
    ],
    proches: [
      'r61-v71-234-114',
      'r61-el-y-na1',
      'r61-v71-268-44',
      'r61-v70-268-31',
      'r61-v71-264-39',
      'r61-v71-354-93',
      'r61-occ-r3-ren1',
      'r61-el-w-hypona-cause',
      'r61-v71-332-03',
      'r61-choc-v-remplissage',
    ],
  },
  brulure: {
    posees: [
      {
        id: 'r61-v71-334-45',
        question:
          'Brûlure de l’adulte : à partir de quelle étendue le choc hypovolémique menace-t-il ?',
        reponses: ['> 20 %', '> 1 %', '> 5 %', '> 70 %'],
      },
      {
        id: 'r61-mb-o-bru1',
        question: 'Brûlé grave : remplissage des 24 premières heures (Baxter) ?',
        reponses: [
          '4 mL/kg/% de surface brûlée',
          '1 mL/kg/% de surface brûlée',
          '10 mL/kg/% de surface brûlée',
          '20 mL/kg en bolus unique',
        ],
      },
      {
        id: 'r61-mb-q3-rem1',
        question: 'Brûlure grave : part du remplissage des 24 h à passer en 8 heures ?',
        reponses: ['La moitié', 'Le quart', 'Le tiers', 'La totalité'],
      },
    ],
    proches: ['r61-mb-g3-brl1', 'r61-v71-334-43', 'r61-v71-334-44'],
  },
  debout: {
    posees: [
      {
        id: 'r61-syn-s3-tac1',
        question: 'Hypotension orthostatique avec accélération nette du pouls : orientation ?',
        reponses: [
          'Hypovolémie',
          'Dysautonomie de la maladie de Parkinson',
          'Traitement par bêtabloquant',
          'Neuropathie diabétique autonome',
        ],
      },
      {
        id: 'r61-v71-342-40',
        question: 'Debout : 95/60 et pouls passant de 75 à 115 : quelle cause ?',
        reponses: ['Hypovolémie', 'Dysautonomie diabétique', 'Maladie de Parkinson', 'Amylose'],
      },
    ],
    proches: [
      'r61-v70-103-24',
      'r61-v71-103-30',
      'r61-vert-v-ddx',
      'edn-131-15-v58',
      'r61-tme-o-hto2',
      'r61-tme-x2-hto2',
    ],
  },
  infarctus: {
    posees: [
      {
        id: 'r61-v71-332-26',
        question:
          'Infarctus antérieur étendu, extrémités froides, œdème pulmonaire : quel type de choc ?',
        reponses: ['Cardiogénique', 'Distributif', 'Obstructif', 'Neurogénique'],
      },
      {
        id: 'r61-v70-234-50',
        question: 'Choc cardiogénique : que deviennent les résistances vasculaires ?',
        reponses: ['Élevées', 'Effondrées', 'Inchangées', 'Nulles'],
      },
      {
        id: 'r61-v71-332-04',
        question: 'Choc avec orthopnée et veines du cou saillantes : perfuse-t-on deux litres ?',
        reponses: [
          'Non, contre-indiqué',
          'Oui, en dix minutes',
          'Oui, avec de l’albumine',
          'Oui, avant tout examen',
        ],
      },
      {
        id: 'r61-v71-234-48',
        question:
          'Infarctus antérieur, 78/50 mmHg : par quel mécanisme les tissus manquent-ils d’oxygène ?',
        reponses: [
          'Baisse du débit cardiaque',
          'Vasodilatation périphérique',
          'Perte de sang',
          'Obstacle embolique',
        ],
      },
    ],
    proches: [
      'r61-choc-w-etio-cardio',
      'r61-choc-j-imm1',
      'r61-ic-w-choc-def',
      'r61-ic-w-choc-ttt',
      'r61-ic2-e-remp1',
      'r61-ic2-e-etio1',
      'r61-v70-332-04',
      'r61-v71-332-29',
      'r61-v70-234-04',
      'r61-v70-234-25',
      'r61-v70-234-27',
      'r61-v71-234-115',
      'r61-v70-234-36',
      'r61-v71-234-47',
      'r61-v71-234-50',
      'r61-v71-234-92',
      'r61-v71-234-96',
      'r61-v71-234-104',
      'r61-v70-332-17',
      'r61-v71-332-02',
      'r61-ic-t3-ecg1',
      'r61-v71-359-49',
      'r61-dra-w-orient-orthopnee',
      'r61-sca-ov1-coro',
    ],
  },
  ventriculeDroit: {
    posees: [
      {
        id: 'r61-v71-332-01',
        question:
          'Infarctus inférieur, poumons clairs, jugulaires pleines, choc : quelle extension ?',
        reponses: [
          'Infarctus du ventricule droit',
          'Rupture du septum',
          'Infarctus de l’oreillette gauche',
          'Anévrisme de l’apex',
        ],
      },
      {
        id: 'r61-v70-234-59',
        question:
          'Choc cardiogénique : quel sous-type a des poumons clairs et une turgescence jugulaire ?',
        reponses: [
          'Extension au cœur droit',
          'Rupture de pilier mitral',
          'Crise hypertensive',
          'Myocardite gauche',
        ],
      },
      {
        id: 'r61-choc-n-car2',
        question: 'Choc cardiogénique avec remplissage indiqué : situation ?',
        reponses: [
          'Infarctus du ventricule droit',
          'Œdème pulmonaire',
          'Cardiomyopathie dilatée',
          'Rétrécissement mitral',
        ],
      },
      {
        id: 'r61-v71-339-59',
        question:
          'Infarctus du ventricule droit : quel médicament antiangineux aggrave l’hypotension ?',
        reponses: ['Dérivés nitrés', 'Aspirine à faible dose', 'Statine', 'Héparine'],
      },
    ],
    proches: [
      'r61-sca-x-ec3',
      'r61-v71-339-70',
      'r61-v71-231-51',
      'r61-v71-234-120',
      'r61-v70-339-08',
      'r61-v71-339-18',
      'r61-v70-230-16',
    ],
  },
  pilier: {
    posees: [
      {
        id: 'r61-v70-339-26',
        question:
          'Souffle systolique nouveau et choc trois jours après un infarctus : quelle cause ?',
        reponses: [
          'Rupture septale ou de pilier',
          'Rétrécissement aortique',
          'Péricardite',
          'Embolie',
        ],
      },
      {
        id: 'r61-v71-234-117',
        question:
          'Choc cardiogénique après infarctus : que cherche l’échocardiographie, outre la FEVG ?',
        reponses: [
          'Une complication mécanique',
          'Une embolie graisseuse',
          'Un anévrisme cérébral',
          'Une ascite',
        ],
      },
    ],
    proches: ['r61-ic-n-cho2'],
  },
  tachycardie: {
    posees: [
      {
        id: 'r61-fa-v2-mal-toleree',
        question: 'FA rapide avec hypotension et confusion. Traitement immédiat ?',
        reponses: [
          'Choc électrique externe',
          'Digoxine par voie orale',
          'Bêtabloquant par voie orale',
          'Surveillance simple',
        ],
      },
      {
        id: 'r61-v71-231-25',
        question: 'TV mal tolérée avec pouls : quel traitement ?',
        reponses: [
          'Choc électrique externe',
          'Amiodarone par voie orale',
          'Manœuvre vagale',
          'Isoprénaline',
        ],
      },
      {
        id: 'r61-v71-237-38',
        question: 'Bouveret avec collapsus et confusion : quel geste ?',
        reponses: [
          'Choc électrique externe',
          'Compression carotidienne répétée',
          'Bêtabloquant oral',
          'Pose d’un défibrillateur implantable',
        ],
      },
    ],
    proches: ['r61-palp-t3-ce1', 'r61-v71-232-113'],
  },
  bloc: {
    posees: [
      {
        id: 'r61-v71-236-11',
        question:
          'Bloc complet mal toléré, atropine sans effet : que perfuser avant l’entraînement ?',
        reponses: ['Isoprénaline IV', 'Amiodarone', 'Bisoprolol', 'Vérapamil'],
      },
      {
        id: 'r61-bav-v-grav',
        question:
          'BAV complet, FC à 32/min, PA 75/40, confusion. Traitement médicamenteux immédiat ?',
        reponses: ['Isoprénaline IV', 'Bêtabloquant IV', 'Amiodarone IV', 'Surveillance'],
      },
    ],
    proches: [
      'r61-bav-w-urg',
      'r61-bav-q-urg1',
      'r61-bav-b3-iso1',
      'r61-v70-236-04',
      'r61-v71-236-04',
      'r61-v71-231-59',
      'r61-v71-236-26',
    ],
  },
  betabloquant: {
    posees: [
      {
        id: 'r61-v70-236-03',
        question: 'Intoxication aux bêtabloquants avec bradycardie : antidote ?',
        reponses: ['Glucagon', 'Naloxone', 'Vitamine K', 'Flumazénil'],
      },
      {
        id: 'r61-v71-338-15',
        question: 'Quel antidote contourne le blocage bêta et stimule le cœur ?',
        reponses: ['Glucagon IV', 'Flumazénil', 'Naloxone', 'Vitamine K'],
      },
      {
        id: 'r61-v71-337-162',
        question: 'Choc au vérapamil : quel traitement métabolique améliore la contractilité ?',
        reponses: [
          'Insuline à forte dose',
          'Corticoïde à forte dose',
          'Hormone thyroïdienne',
          'Vitamine B6',
        ],
      },
    ],
    proches: ['r61-v71-236-13', 'r61-tox-w-hypoT', 'r61-v70-337-53'],
  },
  embolie: {
    posees: [
      {
        id: 'r61-choc-w-etio-obstr',
        question:
          'Choc avec turgescence jugulaire et poumons clairs après une chirurgie orthopédique : cause ?',
        reponses: [
          'Embolie pulmonaire grave',
          'Choc septique',
          'Hémorragie',
          'Infarctus du ventricule gauche avec OAP',
        ],
      },
      {
        id: 'r61-v71-203-42',
        question: 'Embolie pulmonaire grave : quel mécanisme cardiaque explique le choc ?',
        reponses: [
          'Défaillance du ventricule droit',
          'Rupture de la valve mitrale',
          'Tamponnade',
          'Vasoplégie',
        ],
      },
      {
        id: 'r61-v71-332-27',
        question:
          'Prothèse de hanche à J8, collapsus au premier lever, cœur droit dilaté : quelle cause ?',
        reponses: [
          'Embolie pulmonaire grave',
          'Infarctus inférieur',
          'Sepsis de prothèse',
          'Choc hémorragique',
        ],
      },
      {
        id: 'r61-mtev-w-hr-thrombolyse',
        question: 'EP confirmée avec choc, sans contre-indication : traitement de reperfusion ?',
        reponses: [
          'Thrombolyse intraveineuse',
          'AOD par voie orale en ambulatoire',
          'Filtre cave en première intention',
          'Compression élastique de classe 3',
        ],
      },
    ],
    proches: [
      'r61-mtev-haut-risque',
      'r61-mtev-g3-thr1',
      'r61-mtev-s-hr2',
      'r61-mtev-v-haut-risque',
      'r61-v71-226-46',
      'r61-v71-226-47',
      'r61-v71-226-86',
      'r61-v71-226-94',
      'r61-v70-226-17',
      'r61-dthx-t3-vd1',
      'r61-v71-230-19',
      'r61-v71-230-35',
      'r61-v70-230-21',
      'r61-v70-332-19',
      'r61-v70-359-40',
      'r61-v70-203-08',
    ],
  },
  tamponnade: {
    posees: [
      {
        id: 'r61-choc-v-tamp',
        question: 'Choc, turgescence jugulaire, poumons clairs, pouls paradoxal ?',
        reponses: [
          'Choc obstructif par tamponnade',
          'Choc cardiogénique gauche',
          'Choc septique',
          'Choc hypovolémique',
        ],
      },
      {
        id: 'r61-v71-235-04',
        question: 'Dans la tamponnade, que fait le pouls quand le patient inspire ?',
        reponses: ['Il faiblit', 'Il se renforce', 'Il s’accélère', 'Il se dédouble'],
      },
      {
        id: 'r61-v70-332-18',
        question: 'Tamponnade : quel médicament éviter ?',
        reponses: ['Diurétique', 'Cristalloïde', 'Noradrénaline', 'Atropine'],
      },
      {
        id: 'r61-v71-332-19',
        question:
          'Suites d’une chirurgie cardiaque, pression basse, bruits du cœur assourdis : quelle cause de choc ?',
        reponses: ['Tamponnade', 'Embolie gazeuse', 'Sepsis', 'Hémorragie digestive'],
      },
    ],
    proches: [
      'r61-dthx-w-grav-tamp',
      'r61-dthx-u-tamp2',
      'r61-dthx-p-gra2',
      'r61-v70-230-03',
      'r61-v71-230-41',
      'r61-v71-230-47',
      'r61-v71-230-63',
      'r61-peric-g3-tam1',
      'r61-peric-n2-dr1',
      'r61-peric-w-grav',
      'r61-peric-w-tamp',
      'edn-235-tamponnade',
      'r61-v71-235-02',
      'r61-v71-235-07',
      'r61-choc-n-obs2',
      'r61-v71-332-33',
      'r61-thx-j-sauv2',
      'r61-v71-334-51',
      'r61-v71-232-08',
      'r61-v71-232-96',
      'r61-v71-234-17',
      'r61-v71-234-18',
      'r61-plr-w-grav2',
      'r61-v71-206-25',
      'r61-v70-206-21',
      'r61-v71-206-31',
    ],
  },
  pneumothorax: {
    posees: [
      {
        id: 'r61-choc-s-et2',
        question:
          'Choc, turgescence jugulaire, abolition unilatérale du murmure vésiculaire : cause ?',
        reponses: [
          'Pneumothorax compressif',
          'Tamponnade',
          'Embolie pulmonaire',
          'Choc septique pulmonaire',
        ],
      },
      {
        id: 'r61-dthx-v-gravite',
        question:
          'Douleur thoracique, choc, turgescence jugulaire, abolition unilatérale du murmure, tympanisme. Geste ?',
        reponses: [
          'Exsufflation à l’aiguille',
          'Thrombolyse intraveineuse',
          'Ponction péricardique',
          'Coronarographie en urgence',
        ],
      },
      {
        id: 'r61-thx-g-sus1',
        question:
          'Traumatisé thoracique, choc et jugulaires turgescentes, murmure aboli : geste immédiat ?',
        reponses: [
          'Exsufflation à l’aiguille',
          'Radiographie de thorax d’abord',
          'Remplissage vasculaire rapide d’abord',
          'Ponction péricardique',
        ],
      },
      {
        id: 'r61-v70-360-23',
        question: 'Pneumothorax compressif : quel signe apparaît aux veines du cou ?',
        reponses: ['Turgescence', 'Effacement', 'Pulsation systolique', 'Souffle'],
      },
    ],
    proches: ['r61-choc-c-eti2', 'r61-dthx-s3-exs1'],
  },
  septique: {
    posees: [
      {
        id: 'r61-choc-ov2-dis1',
        question:
          'Choc, extrémités chaudes, pression diastolique basse, VG hyperkinétique : type de choc ?',
        reponses: ['Distributif', 'Cardiogénique', 'Hypovolémique', 'Obstructif'],
      },
      {
        id: 'r61-v70-158-17',
        question: 'Choc septique : que devient la pression diastolique ?',
        reponses: [
          'Elle s’effondre',
          'Elle monte',
          'Elle reste stable',
          'Elle dépasse la systolique',
        ],
      },
      {
        id: 'r61-choc-a-phy2',
        question: 'Choc septique après remplissage : débit cardiaque habituel ?',
        reponses: ['Normal ou élevé', 'Effondré', 'Nul', 'Bas et fixe'],
      },
      {
        id: 'r61-v71-332-07',
        question: 'Choc d’origine infectieuse, PAM à 52 malgré 30 mL/kg : quelle amine brancher ?',
        reponses: ['Noradrénaline', 'Dopamine', 'Dobutamine', 'Isoprénaline'],
      },
    ],
    proches: [
      'r61-v70-158-16',
      'r61-v71-158-14',
      'r61-v71-158-15',
      'r61-v70-158-12',
      'r61-v71-158-02',
      'r61-v71-158-17',
      'r61-v71-158-18',
      'r61-v71-158-59',
      'r61-v71-158-60',
      'r61-v71-158-67',
      'r61-sep3-w-pec-nad',
      'r61-v70-332-07',
      'r61-peri-v-grav',
      'r61-v71-357-32',
      'r61-choc-w-immediat',
      'r61-choc-f-def1',
      'r61-v71-332-40',
      'r61-sep3-y-ch3',
    ],
  },
  toxique: {
    posees: [
      {
        id: 'r61-v70-114-10',
        question:
          'Nappes rouges scarlatiniformes et hypotension chez une femme réglée : quelle cause ?',
        reponses: ['Choc toxique staphylococcique', 'Rubéole', 'Syphilis', 'Dengue'],
      },
      {
        id: 'r61-v71-114-14',
        question: 'Érythrodermie fébrile et collapsus pendant les règles : quelle maladie ?',
        reponses: [
          'Choc toxique staphylococcique',
          'Choc septique à méningocoque',
          'Syndrome sérotoninergique',
          'Rubéole compliquée',
        ],
      },
      {
        id: 'r61-v70-164-08',
        question: 'Fièvre, érythrodermie, choc chez une adolescente sous tampon : quelle toxine ?',
        reponses: ['Toxine TSST-1', 'Toxine tétanique', 'Toxine botulique', 'Toxine cholérique'],
      },
    ],
    proches: ['r61-v71-164-28', 'r61-v71-177-62', 'r61-v71-149-44'],
  },
  anaphylaxie: {
    posees: [
      {
        id: 'r61-v70-187-30',
        question: 'Choc anaphylactique : pourquoi la tension s’effondre-t-elle ?',
        reponses: [
          'Vasodilatation et fuite capillaire',
          'Hémorragie interne occulte',
          'Infarctus massif d’emblée',
          'Tamponnade cardiaque',
        ],
      },
      {
        id: 'r61-choc-g-et1',
        question:
          'Choc avec urticaire généralisée quelques minutes après une injection d’antibiotique : type ?',
        reponses: [
          'Distributif anaphylactique',
          'Cardiogénique',
          'Hypovolémique',
          'Obstructif par embolie gazeuse',
        ],
      },
      {
        id: 'r61-v71-332-20',
        question: 'Guêpe avalée, plaques, voix rauque, pression à 60 : quel type de choc ?',
        reponses: ['Anaphylactique', 'Cardiogénique', 'Obstructif', 'Hémorragique'],
      },
      {
        id: 'r61-v71-187-86',
        question: 'Choc après piqûre de guêpe, adulte : quelle dose d’adrénaline dans la cuisse ?',
        reponses: ['0,5 mg', '0,05 mg', '1,5 mg', '5 mg'],
      },
    ],
    proches: [
      'r61-v71-187-90',
      'r61-choc-s-et1',
      'r61-v71-332-28',
      'r61-choc-anaphylaxie',
      'r61-choc-w-anaph-dose',
      'r61-choc-v-voie',
      'r61-ur-w-anaph-adre',
      'r61-toxi-e-adr1',
      'r61-anaph-r3-del1',
      'r61-v71-338-10',
      'r61-anaph-w-adr-rep',
      'r61-v71-338-48',
      'r61-anaph-w-sympt1',
      'r61-anaph-w-sympt2',
      'r61-v71-338-35',
      'r61-v70-332-08',
      'r61-v70-329-23',
      'r61-v71-329-26',
      'r61-anaph-x-bb1',
      'r61-anaph-v-bb',
      'r61-v70-338-25',
      'r61-v71-338-51',
    ],
  },
  moelle: {
    posees: [
      {
        id: 'r61-v71-332-30',
        question:
          'Plongeon en eau peu profonde, tétraplégie, 45 battements par minute, peau chaude : quel choc ?',
        reponses: ['Neurogénique', 'Hémorragique', 'Cardiogénique', 'Septique'],
      },
      {
        id: 'r61-v71-093-12',
        question: 'Traumatisé du cou, tension basse, pouls lent, peau chaude : quel choc ?',
        reponses: [
          'Choc neurogénique',
          'Choc hémorragique',
          'Choc septique',
          'Choc anaphylactique',
        ],
      },
      {
        id: 'r61-v71-334-61',
        question:
          'Traumatisé du rachis à 80/40 mmHg : quel pouls oriente vers un choc neurogénique ?',
        reponses: [
          'Une bradycardie',
          'Une tachycardie à 140',
          'Un pouls paradoxal',
          'Un pouls alternant',
        ],
      },
      {
        id: 'r61-v70-332-03',
        question: 'Choc avec bradycardie après traumatisme du rachis : quel type ?',
        reponses: ['Neurogénique', 'Hémorragique', 'Septique', 'Anaphylactique'],
      },
    ],
    proches: ['r61-v70-093-12', 'r61-v71-334-64'],
  },
  nourrisson: {
    posees: [
      {
        id: 'r61-v70-158-26',
        question: 'Choc septique de l’enfant : quel signe est tardif ?',
        reponses: ['Hypotension', 'Tachycardie', 'Marbrures', 'Temps de recoloration long'],
      },
      {
        id: 'r61-v71-215-29',
        question: 'Enfant infecté : quel signe périphérique précède l’hypotension ?',
        reponses: [
          'Temps de recoloration allongé',
          'Pouls lent et bien frappé',
          'Rougeur des pommettes',
          'Turgescence jugulaire',
        ],
      },
      {
        id: 'r61-v71-158-50',
        question: 'Choc de l’enfant : quel signe n’apparaît qu’à la phase décompensée ?',
        reponses: ['Hypotension', 'Tachycardie', 'Polypnée', 'Recoloration allongée'],
      },
      {
        id: 'r61-sep3-u-enf',
        question: 'Enfant fébrile : signe précoce d’hypoperfusion ?',
        reponses: [
          'Temps de recoloration allongé',
          'Hypotension artérielle',
          'Bradycardie',
          'Hypertension artérielle systolique',
        ],
      },
    ],
    proches: [
      'r61-v70-215-05',
      'r61-v71-176-50',
      'r61-v70-151-10',
      'r61-v71-151-36',
      'r61-v71-147-35',
      'r61-v71-147-36',
      'r61-v70-357-11',
      'r61-v71-357-56',
      'r61-dia-f-iv1',
      'r61-v70-354-28',
    ],
  },
  medicaments: {
    posees: [
      {
        id: 'edn-332-01-v58',
        question: 'Définition de l’état de choc ?',
        reponses: [
          'Défaillance circulatoire avec hypoxie',
          'Pression artérielle systolique < 120 mmHg',
          'Perte de connaissance brève',
          'Tachycardie isolée',
        ],
      },
      {
        id: 'r61-v71-267-36',
        question: 'À partir de quel lactate suspecte-t-on une mauvaise perfusion des tissus ?',
        reponses: ['2 mmol/L', '0,2 mmol/L', '12 mmol/L', '20 mmol/L'],
      },
    ],
    proches: ['r61-choc-w-def', 'r61-choc-s-sig1', 'r61-v70-267-01'],
  },
  vagal: {
    posees: [
      {
        id: 'r61-v70-146-17',
        question:
          'Perte de connaissance dans la minute suivant un vaccin, pâleur, pouls lent : diagnostic ?',
        reponses: ['Malaise vagal', 'Anaphylaxie', 'Épilepsie', 'Choc septique'],
      },
      {
        id: 'r61-v71-342-09',
        question: 'Comment installer quelqu’un qui vient de faire un malaise vagal ?',
        reponses: [
          'Allongée, jambes levées',
          'Assise, tête en arrière',
          'Debout, soutenue',
          'À genoux',
        ],
      },
      {
        id: 'r61-v71-025-63',
        question:
          'Hémopéritoine, tension à 80, fréquence cardiaque à 55 : quel mécanisme ralentit le cœur ?',
        reponses: [
          'Réflexe vagal',
          'Bloc de conduction acquis',
          'Hypothyroïdie',
          'Effet d’un bêtabloquant',
        ],
      },
    ],
    proches: [
      'r61-v71-146-12',
      'r61-v70-025-07',
      'r61-syn-sympto',
      'r61-v71-342-106',
      'r61-syn-w-vagal-prev',
      'r61-syn-e-tilt1',
      'r61-v71-342-83',
      'r61-v70-342-48',
      'r61-v71-342-81',
      'r61-v71-342-45',
    ],
  },
  oap: {
    posees: [
      {
        id: 'r61-ic-w-oap-nitres',
        question: 'OAP avec PAS à 190 mmHg : traitement à associer au diurétique ?',
        reponses: [
          'Dérivés nitrés IV',
          'Bêtabloquant IV',
          'Remplissage vasculaire rapide',
          'Inotrope positif',
        ],
      },
      {
        id: 'r61-v71-203-08',
        question: 'Quelle urgence traite-t-on par dérivés nitrés, furosémide et VNI ?',
        reponses: ['Œdème aigu du poumon', 'Pneumothorax', 'Embolie pulmonaire', 'Crise d’asthme'],
      },
      {
        id: 'r61-ic-v2-oap-mecanisme',
        question: 'OAP cardiogénique : mécanisme initial ?',
        reponses: [
          'Pression capillaire pulmonaire élevée',
          'Lésion de la membrane alvéolo-capillaire',
          'Baisse de la pression oncotique isolée',
          'Obstruction lymphatique tumorale',
        ],
      },
    ],
    proches: ['r61-ic-d-oap1', 'r61-ic-w-oap-crach', 'r61-v70-234-32', 'r61-v71-234-110'],
  },
};
