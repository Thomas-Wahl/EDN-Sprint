'use strict';

// Questions de la banque que ce cours aide à trouver, copiées telles quelles par
// questions-cours.cjs : corriger la banque, jamais ce fichier. La première réponse est la bonne.
// « proches » : autres questions de la même idée, pour repérer où le joueur se trompe.
const questionsDuCours = {
  pti: {
    posees: [
      {
        id: 'r61-hem-w-purpura',
        question: 'Purpura pétéchial et gingivorragies : anomalie d’hémostase suspectée ?',
        reponses: ['Hémostase primaire', 'Hémostase secondaire', 'Fibrinolyse', 'Vitamine K'],
      },
      {
        id: 'r61-v70-214-03',
        question: 'Thrombopénie : saignements spontanés ou retardés ?',
        reponses: ['Immédiats, muqueux', 'Retardés, articulaires', 'Internes seuls', 'Aucun'],
      },
      {
        id: 'r61-thr-w-demarche-pti',
        question: 'Enfant, purpura après une varicelle, plaquettes isolées à 12 G/L : diagnostic ?',
        reponses: [
          'PTI',
          'Leucémie aiguë',
          'Aplasie médullaire',
          'Syndrome hémolytique et urémique',
        ],
      },
      {
        id: 'r61-v71-214-51',
        question: 'Destruction ou défaut de production des plaquettes : quel prélèvement tranche ?',
        reponses: ['Myélogramme', 'Ponction de rate', 'Biopsie cutanée', 'Temps de saignement'],
      },
    ],
    proches: [
      'r61-v71-214-50',
      'r61-v71-214-61',
      'r61-v71-215-48',
      'r61-v70-214-23',
      'r61-v71-216-23',
      'r61-v69-216-02',
      'r61-v71-214-52',
      'r61-thr-b3-cen1',
      'r61-thr-z-myelo',
      'r61-v71-214-70',
      'r61-v71-214-74',
      'r61-thr-c3-myelo1',
      'r61-thr-n-ex3',
      'r61-v70-214-02',
      'r61-purp-w-diff1',
      'r61-v71-215-38',
      'r61-v71-214-38',
      'r61-thr-w-myelo',
      'r61-v70-215-26',
      'r61-thr-b3-pti1',
      'r61-v70-315-08',
      'r61-v71-315-22',
      'r61-v71-194-62',
      'r61-v70-194-41',
    ],
  },
  hemophilie: {
    posees: [
      {
        id: 'r61-hem-ov4-hemo1',
        question:
          'Garçon, hémarthrose du genou après chute minime, TCA allongé, TP normal : diagnostic ?',
        reponses: [
          'Hémophilie',
          'Maladie de Willebrand',
          'Thrombopénie immunologique',
          'Carence en vitamine K',
        ],
      },
      {
        id: 'r61-v70-216-12',
        question: 'TCA allongé corrigé par le plasma témoin : interprétation ?',
        reponses: [
          'Déficit en facteur',
          'Anticoagulant circulant',
          'Lupus anticoagulant',
          'Erreur de tube',
        ],
      },
      {
        id: 'r61-v71-216-22',
        question: 'Hématome tardif après un choc, temps d’occlusion normal : quelle étape échoue ?',
        reponses: ['Coagulation', 'Agrégation plaquettaire', 'Vasoconstriction', 'Adhésion'],
      },
      {
        id: 'r61-v71-214-69',
        question: 'Que font évoquer des hémarthroses plutôt qu’une thrombopénie ?',
        reponses: ['Une hémophilie', 'Une leucémie', 'Une drépanocytose', 'Une cirrhose'],
      },
    ],
    proches: [
      'r61-hem-w-hemarthr',
      'r61-v70-216-07',
      'r61-v71-216-63',
      'r61-v71-216-71',
      'r61-hem-w-bilan2',
      'r61-v71-216-39',
      'r61-hem-q-def1',
      'r61-v70-216-29',
      'r61-v70-215-09',
      'r61-v71-215-51',
      'r61-hem-hemophilie',
      'r61-hem-tca-mix',
      'r61-hem-hemoph-acq',
      'r61-hem-n-bio2',
      'r61-hem-q2-mel1',
      'r61-hem-d3-mel1',
    ],
  },
  willebrand: {
    posees: [
      {
        id: 'r61-v71-216-18',
        question: 'Ménorragies et épistaxis de mère en fille : quelle maladie constitutionnelle ?',
        reponses: ['Willebrand', 'Hémophilie A', 'Hémophilie B', 'Thalassémie'],
      },
      {
        id: 'r61-v71-216-62',
        question: 'Ménorragies dès les premières règles, bilan standard normal : quel dosage ?',
        reponses: ['Facteur Willebrand', 'Facteur XII', 'D-dimères', 'Antithrombine'],
      },
      {
        id: 'r61-v71-216-27',
        question: 'Artère blessée : à quoi sert le Willebrand fixé au collagène ?',
        reponses: [
          'Coller les plaquettes au vaisseau',
          'Dissoudre le caillot',
          'Activer la vitamine K',
          'Dilater l’artère',
        ],
      },
    ],
    proches: [
      'r61-hem-vwf',
      'r61-hem-d-phy1',
      'r61-v70-216-46',
      'r61-purp-b3-will1',
      'r61-v70-215-09',
      'r61-v71-215-51',
      'r61-v71-216-33',
      'r61-v71-216-36',
    ],
  },
  vitaminek: {
    posees: [
      {
        id: 'r61-v71-216-20',
        question: 'Obstacle biliaire et TP bas : quelle explication si le facteur V est normal ?',
        reponses: [
          'Déficit en vitamine K',
          'Insuffisance hépatocellulaire grave',
          'CIVD',
          'Hémophilie',
        ],
      },
      {
        id: 'r61-v70-216-03',
        question: 'Facteur de coagulation à la demi-vie la plus courte ?',
        reponses: ['VII', 'VIII', 'XIII', 'X'],
      },
      {
        id: 'r61-v71-214-47',
        question: 'Surdosage en AVK : quelles lésions cutanées attendre ?',
        reponses: [
          'Hématomes, pas de pétéchies',
          'Pétéchies sans ecchymose',
          'Purpura palpable des jambes',
          'Bulles hémorragiques buccales',
        ],
      },
      {
        id: 'r61-v71-278-17',
        question: 'Quel dosage de coagulation reste normal en carence de vitamine K ?',
        reponses: ['Facteur V', 'Facteur II', 'Facteur VII', 'Facteur X'],
      },
    ],
    proches: [
      'r61-v70-216-02',
      'r61-hem-ov4-vitk1',
      'r61-v70-214-36',
      'r61-ict-w-tp',
      'r61-ict-d-bil1',
      'r61-v71-278-22',
      'r61-v70-216-10',
      'r61-v71-216-32',
      'r61-v70-216-45',
      'r61-ict-facteur-v',
    ],
  },
  foie: {
    posees: [
      {
        id: 'r61-v71-216-41',
        question: 'Ascite, ictère, TP à 38 %, facteurs V, VII et X abaissés : quelle origine ?',
        reponses: [
          'Insuffisance hépatique',
          'Carence en vitamine K',
          'Traitement par AVK',
          'Hémophilie A',
        ],
      },
      {
        id: 'r61-v70-216-37',
        question: 'Déficit acquis en facteur V avec facteurs VII et X bas : quelle origine ?',
        reponses: [
          'Insuffisance hépatique',
          'Carence en vitamine K',
          'Ictère par obstacle seul',
          'Prise d’héparine',
        ],
      },
      {
        id: 'r61-v71-278-56',
        question: 'TP à 35 % : quel dosage distingue carence en vitamine K et foie défaillant ?',
        reponses: ['Facteur V', 'Facteur VII', 'Facteur IX', 'Facteur X'],
      },
    ],
    proches: [
      'r61-hem-ov4-ihc1',
      'r61-v71-216-15',
      'r61-v71-216-61',
      'r61-v70-214-40',
      'r61-v70-214-34',
      'r61-v71-214-59',
      'r61-hem-q-def2',
    ],
  },
  civd: {
    posees: [
      {
        id: 'r61-thr-w-bilan-hemostase',
        question:
          'Thrombopénie avec TP bas, fibrinogène effondré et D-dimères élevés : diagnostic ?',
        reponses: ['CIVD', 'PTI', 'Fausse thrombopénie', 'Thrombopénie gestationnelle'],
      },
      {
        id: 'r61-v71-216-54',
        question: 'CIVD : quelle anomalie biologique traduit la fibrinolyse ?',
        reponses: [
          'Des D-dimères élevés',
          'Un fibrinogène haut',
          'Des plaquettes hautes',
          'Un facteur V élevé',
        ],
      },
      {
        id: 'r61-hem-ov4-civd1',
        question:
          'Hématome rétroplacentaire, saignement incoagulable, fibrinogène effondré : complication ?',
        reponses: ['CIVD', 'HELLP syndrome', 'Thrombopénie gestationnelle', 'Embolie amniotique'],
      },
      {
        id: 'r61-v71-215-30',
        question: 'Purpura fulminans : quel trouble de la coagulation s’y associe ?',
        reponses: ['CIVD', 'Hémophilie', 'Maladie de Willebrand', 'Anticoagulant lupique'],
      },
    ],
    proches: [
      'r61-v71-214-15',
      'r61-hem-civd',
      'r61-hem-q-civd1',
      'r61-v70-215-06',
      'r61-v71-151-57',
      'r61-v70-151-52',
      'r61-v70-315-07',
      'r61-v70-315-02',
      'r61-hem-q-civd2',
      'r61-v70-329-52',
      'r61-v71-329-32',
      'r61-lam-n-cat2',
      'r61-lam-v-civd',
      'r61-lam-c-gra2',
    ],
  },
  lupique: {
    posees: [
      {
        id: 'r61-v70-192-18',
        question:
          'TCA allongé sans saignement, thromboses répétées : que rechercher dans le plasma ?',
        reponses: [
          'Anticoagulant lupique',
          'Anti-facteur VIII',
          'Déficit en facteur XI',
          'Héparine résiduelle',
        ],
      },
      {
        id: 'r61-v71-192-23',
        question: 'Fausses couches et TCA long non corrigé par le témoin : quelle anomalie ?',
        reponses: [
          'Anticoagulant lupique',
          'Maladie de Willebrand',
          'Carence en vitamine K',
          'Déficit en facteur VIII',
        ],
      },
      {
        id: 'r61-v70-194-03',
        question: 'SAPL : quel test de coagulation est faussement allongé ?',
        reponses: ['TCA', 'TP', 'INR isolé', 'D-dimères'],
      },
      {
        id: 'r61-v70-194-28',
        question: 'Antiphospholipides : à quel intervalle confirmer leur présence ?',
        reponses: ['12 semaines', '2 semaines', '4 semaines', '1 an'],
      },
    ],
    proches: [
      'r61-hem-ov4-lup1',
      'r61-v71-194-45',
      'r61-lup-ov3-sapl1',
      'r61-lup-r3-apl1',
      'r61-v71-194-47',
      'r61-sapl-ac',
      'r61-lup-ov3-crit1',
      'r61-lup2-sapl',
    ],
  },
  tih: {
    posees: [
      {
        id: 'r61-thr-w-causes-med',
        question: 'Thrombopénie à J8 d’une héparine, thrombose veineuse : diagnostic ?',
        reponses: ['TIH', 'PTI', 'Fausse thrombopénie', 'Thrombopénie gestationnelle'],
      },
      {
        id: 'r61-v70-214-15',
        question: 'TIH suspectée : que faire de l’héparine ?',
        reponses: ['Arrêt immédiat', 'Demi-dose', 'Attendre 48 h', 'Passage aux HBPM'],
      },
      {
        id: 'r61-v71-330-92',
        question: 'TIH confirmée, aucun saignement : quel produit sanguin ne pas donner ?',
        reponses: [
          'Transfusion de plaquettes',
          'Transfusion de globules rouges',
          'Perfusion d’albumine',
          'Perfusion de cristalloïdes',
        ],
      },
      {
        id: 'r61-v70-214-32',
        question: 'TIH : à quel moment du traitement par héparine survient-elle ?',
        reponses: ['Entre J5 et J10', 'Dans la première heure', 'Entre J1 et J2', 'Entre J2 et J3'],
      },
    ],
    proches: [
      'r61-thr-ov3-tih1',
      'r61-v71-214-09',
      'r61-v71-214-54',
      'r61-thr-s3-tih1',
      'r61-v71-214-25',
      'r61-v71-214-10',
      'r61-v70-214-33',
      'r61-thr-z-tih',
      'r61-med-hep',
      'r61-med-ov3-hep1',
      'r61-med-d-hep2',
      'r61-med-w-tih',
      'r61-v71-330-91',
    ],
  },
  edta: {
    posees: [
      {
        id: 'r61-thr-v2-fausse',
        question:
          'Plaquettes à 35 G/L sur EDTA, aucun saignement, agrégats au frottis. Conclusion ?',
        reponses: [
          'Fausse thrombopénie',
          'PTI de l’adulte',
          'Leucémie aiguë',
          'Coagulation intravasculaire disséminée',
        ],
      },
      {
        id: 'r61-v71-216-43',
        question:
          'Thrombopénie sur tube violet, compte normal sur tube bleu : que s’est-il passé ?',
        reponses: [
          'Agrégation plaquettaire in vitro',
          'Destruction par des anticorps circulants dans la rate',
          'Hémolyse du prélèvement',
          'Aplasie passagère',
        ],
      },
      {
        id: 'r61-v70-214-39',
        question: 'Fausse thrombopénie méconnue : quel risque pour le patient ?',
        reponses: ['Traitement inutile', 'Hémorragie grave', 'Thrombose', 'Infection'],
      },
      {
        id: 'r61-thr-w-fausse-signe',
        question: 'Fausse thrombopénie : anomalie visible au frottis sanguin ?',
        reponses: [
          'Agrégats plaquettaires',
          'Schizocytes',
          'Blastes',
          'Corps de Howell-Jolly dans les hématies',
        ],
      },
    ],
    proches: [
      'r61-v71-214-01',
      'r61-hem-citrate',
      'r61-hem-v-citrate',
      'r61-thr-ov3-edta1',
      'r61-purp-u-edta1',
      'r61-purp-w-bio2',
      'r61-v71-216-44',
      'r61-thr-fausse',
      'r61-thr-n-ex1',
      'r61-thr-e-edta1',
      'r61-purp-pseudo',
      'r61-v71-212-33',
      'r61-thr-h3-edta1',
      'r61-hem-w-citr',
      'r61-v70-216-16',
      'r61-v70-214-49',
      'r61-v71-215-59',
      'r61-v71-214-03',
      'r61-v70-214-16',
    ],
  },
  aspirine: {
    posees: [
      {
        id: 'r61-purp-y-vt3',
        question:
          'Purpura plan, saignements muqueux, plaquettes normales : anomalie à rechercher ?',
        reponses: [
          'Thrombopathie',
          'Vascularite à IgA',
          'Déficit en facteur VIII',
          'Cryoglobulinémie',
        ],
      },
      {
        id: 'r61-v71-216-29',
        question: 'PFA allongé, plaquettes à 250 G/L : quelle phase est anormale ?',
        reponses: ['Primaire', 'Coagulation plasmatique', 'Lyse du caillot', 'Phase tissulaire'],
      },
      {
        id: 'r61-v71-216-67',
        question: 'Thrombopathie : quelle expression clinique attendre ?',
        reponses: [
          'Saignements cutanéomuqueux',
          'Hémarthroses répétées',
          'Thromboses artérielles',
          'Hématomes du psoas',
        ],
      },
    ],
    proches: [
      'r61-v71-215-12',
      'r61-hem-ov4-aspi1',
      'r61-hem-q-thp2',
      'r61-hem-thrombopathie',
      'r61-v69-216-06',
      'r61-v70-216-32',
    ],
  },
  ptt: {
    posees: [
      {
        id: 'r61-thr-w-grav-mat',
        question:
          'Thrombopénie, anémie hémolytique à schizocytes, confusion et fièvre : diagnostic ?',
        reponses: [
          'Purpura thrombotique thrombocytopénique',
          'PTI',
          'Fausse thrombopénie',
          'Hypersplénisme d’une cirrhose avec hypertension portale',
        ],
      },
      {
        id: 'r61-v70-214-13',
        question: 'PTT : pourquoi éviter la transfusion de plaquettes ?',
        reponses: [
          'Aggrave les microthromboses',
          'Provoque une hémolyse aiguë',
          'Inutile car virale',
          'Allergie constante',
        ],
      },
      {
        id: 'r61-v71-214-14',
        question: 'Quel examen simple sépare une microangiopathie d’un PTI ?',
        reponses: ['Frottis sanguin', 'Temps de saignement', 'Groupe sanguin', 'Dosage du fer'],
      },
    ],
    proches: [
      'r61-v70-214-12',
      'r61-thr-ov3-ptt1',
      'r61-v71-214-08',
      'r61-v71-214-24',
      'r61-thr-u-mat',
      'r61-thr-n2-mat1',
      'r61-thr-r3-sch1',
      'r61-v71-329-12',
      'r61-tf-ov4-ptt1',
      'r61-v70-215-22',
      'r61-v71-212-34',
      'r61-v71-212-09',
    ],
  },
  phlebite: {
    posees: [
      {
        id: 'r61-v70-226-18',
        question: 'D-dimères : que marquent-ils ?',
        reponses: [
          'Dégradation de la fibrine',
          'Activation des plaquettes',
          'Synthèse de prothrombine',
          'Lésion hépatique',
        ],
      },
      {
        id: 'r61-v71-226-15',
        question: 'Quel test sanguin dépiste la mutation du facteur V Leiden ?',
        reponses: [
          'Résistance à la protéine C activée',
          'Temps de saignement',
          'Test de Coombs',
          'Dosage du fibrinogène',
        ],
      },
      {
        id: 'r61-v71-226-69',
        question: 'D-dimères contre-productifs dans l’EP : à quel niveau de probabilité clinique ?',
        reponses: ['Forte', 'Faible', 'Intermédiaire', 'Très faible'],
      },
      {
        id: 'r61-v70-226-33',
        question: 'Triade de Virchow : quels trois mécanismes ?',
        reponses: [
          'Stase, lésion pariétale, hypercoagulabilité',
          'Fièvre, douleur, œdème',
          'Anémie, fièvre, thrombopénie',
          'Hypotension, turgescence, bruits assourdis',
        ],
      },
    ],
    proches: [
      'r61-v71-226-74',
      'r61-mtev-l-vir2',
      'r61-mtev-ddimeres',
      'r61-mtev-s3-dd1',
      'r61-mtev-y-dd3',
      'r61-v71-226-65',
      'r61-mtev-y-dd2',
    ],
  },
  vascularite: {
    posees: [
      {
        id: 'r61-purp-w-diff2',
        question: 'Purpura infiltré des membres inférieurs, plaquettes normales : mécanisme ?',
        reponses: [
          'Vasculaire',
          'Thrombopénique',
          'Thrombopathique',
          'Lié à un déficit en facteurs de coagulation',
        ],
      },
      {
        id: 'r61-v71-215-40',
        question: 'Purpura palpable des jambes et numération normale : quel mécanisme ?',
        reponses: ['Vasculaire', 'Plaquettaire', 'Plasmatique', 'Médullaire'],
      },
      {
        id: 'r61-v71-215-13',
        question: 'Purpura des jambes : quel caractère oriente vers une vascularite ?',
        reponses: ['Relief palpable', 'Disparition à la pression', 'Couleur jaune', 'Prurit isolé'],
      },
      {
        id: 'r61-v71-215-60',
        question: 'Purpura vasculaire guéri : quelle analyse répéter pour surveiller le rein ?',
        reponses: ['La bandelette urinaire', 'La cystoscopie', 'La scintigraphie', 'L’uroscanner'],
      },
    ],
    proches: [
      'r61-v70-215-02',
      'r61-v71-215-47',
      'r61-purp-iga',
      'r61-thr-w-purp-vasc',
      'r61-thr-ov3-vas1',
      'r61-v70-214-07',
      'r61-v71-214-32',
      'r61-v71-215-50',
      'r61-v70-215-10',
      'r61-purp-vasc-thrombo',
      'r61-thr-v-purpura',
    ],
  },
};
