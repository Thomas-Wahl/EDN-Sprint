'use strict';

// Questions de la banque que ce cours aide à trouver, copiées telles quelles par
// questions-cours.cjs : corriger la banque, jamais ce fichier. La première réponse est la bonne.
// « proches » : autres questions de la même idée, pour repérer où le joueur se trompe.
const questionsDuCours = {
  deshydratation: {
    posees: [
      {
        id: 'r61-ira-q-bil2',
        question: 'IRA : FENa < 1 % oriente vers ?',
        reponses: [
          'IRA fonctionnelle',
          'Nécrose tubulaire aiguë',
          'IRA obstructive',
          'Néphrite interstitielle',
        ],
      },
      {
        id: 'r61-v70-258-06',
        question: 'IRA fonctionnelle : quelle évolution après remplissage ?',
        reponses: [
          'Correction en 72 heures',
          'Dialyse définitive',
          'Correction en trois semaines',
          'Correction en six mois',
        ],
      },
      {
        id: 'r61-v71-348-90',
        question: 'Créatinine qui double chez un patient déshydraté à domicile : quel mécanisme ?',
        reponses: ['Fonctionnel', 'Obstructif', 'Glomérulaire', 'Vasculaire'],
      },
    ],
    proches: [
      'r61-crea-w-fonc',
      'r61-crea-e-fena1',
      'r61-ira-v-fonct',
      'r61-crea-e-uree1',
      'r61-crea-o-fon2',
      'r61-v70-258-05',
      'r61-v71-258-11',
      'r61-v71-258-25',
      'r61-irc-u-ag2',
      'r61-v70-348-48',
      'r61-v71-348-86',
      'r61-v70-348-02',
    ],
  },
  necrose: {
    posees: [
      {
        id: 'r61-v71-258-26',
        question:
          'Choc septique puis IRA persistante malgré le remplissage : quelle lésion rénale ?',
        reponses: [
          'Une nécrose tubulaire aiguë',
          'Une néphrite interstitielle',
          'Une glomérulonéphrite',
          'Une néphropathie vasculaire',
        ],
      },
      {
        id: 'r61-v70-348-03',
        question: 'Nécrose tubulaire aiguë : quelle natriurèse ?',
        reponses: ['Plus de 40 mmol/L', 'Moins de 5 mmol/L', 'Moins de 10 mmol/L', 'Nulle'],
      },
      {
        id: 'r61-v71-348-44',
        question: 'Hypoperfusion rénale négligée plusieurs jours : quelle lésion s’installe ?',
        reponses: [
          'Nécrose tubulaire',
          'Glomérulonéphrite',
          'Sclérose du mésangium',
          'Kyste cortical',
        ],
      },
    ],
    proches: [
      'r61-v70-258-09',
      'r61-v70-348-20',
      'r61-ira-v-iode',
      'r61-ira-w2-nta2',
      'r61-v70-334-12',
      'r61-v71-334-78',
    ],
  },
  nephrotique: {
    posees: [
      {
        id: 'r61-snep-v-def',
        question: 'Œdèmes, protéinurie à 5 g/24 h, albuminémie à 22 g/L ?',
        reponses: [
          'Syndrome néphrotique',
          'Syndrome néphritique',
          'Insuffisance cardiaque',
          'Cirrhose',
        ],
      },
      {
        id: 'r61-v71-261-15',
        question:
          'Syndrome néphrotique avant 10 ans sans HTA ni hématurie : de quelle situation s’agit-il ?',
        reponses: [
          'SNLGM corticosensible de l’enfant',
          'Glomérulonéphrite extracapillaire',
          'Amylose secondaire',
          'Lupus',
        ],
      },
      {
        id: 'r61-v71-259-19',
        question:
          'Œdèmes blancs, albumine effondrée et thrombose veineuse : quel syndrome évoquer ?',
        reponses: [
          'Syndrome néphrotique',
          'Syndrome néphritique aigu',
          'Syndrome hépatorénal',
          'Syndrome cave supérieur',
        ],
      },
    ],
    proches: [
      'edn-259-definition',
      'r61-snep-s3-def1',
      'r61-snep-w-eval2',
      'r61-v70-259-18',
      'r61-v71-259-03',
      'r61-v70-257-12',
      'r61-v70-280-08',
      'r61-lup-w-rein-oedemes',
      'r61-v71-194-16',
      'r61-oedm-nephrotique',
    ],
  },
  gna: {
    posees: [
      {
        id: 'r61-hemu-v-arbre',
        question: 'Hématurie macroscopique sans caillots, avec protéinurie et HTA. Origine ?',
        reponses: ['Néphrologique', 'Urologique', 'Gynécologique (métrorragie)', 'Digestive'],
      },
      {
        id: 'r61-v71-348-82',
        question: 'Hématurie avec acanthocytes : quelle provenance ?',
        reponses: ['Glomérulaire', 'Vésicale', 'Urétérale', 'Urétrale'],
      },
      {
        id: 'r61-v71-155-34',
        question: 'Impétigo il y a trois semaines, urines bouillon sale : quelle complication ?',
        reponses: ['Glomérulonéphrite aiguë', 'Pyélonéphrite', 'Lithiase', 'Tubulopathie'],
      },
    ],
    proches: [
      'r61-nglo-w-types',
      'r61-v71-261-22',
      'r61-v70-261-02',
      'r61-v71-261-23',
      'r61-v70-348-39',
      'r61-v71-258-28',
      'r61-v70-260-20',
      'r61-v70-155-03',
      'r61-hemu-s-arb2',
    ],
  },
  interstitielle: {
    posees: [
      {
        id: 'r61-ira-q-bil1',
        question: 'IRA avec leucocyturie aseptique : orientation ?',
        reponses: [
          'Néphrite interstitielle aiguë',
          'Nécrose tubulaire aiguë',
          'Glomérulonéphrite rapidement progressive',
          'Insuffisance rénale fonctionnelle',
        ],
      },
      {
        id: 'r61-v71-348-85',
        question: 'Éruption sous antibiotique et leucocyturie stérile : quelle atteinte du rein ?',
        reponses: [
          'Néphrite interstitielle aiguë',
          'Nécrose corticale',
          'Glomérulonéphrite extracapillaire',
          'Néphroangiosclérose',
        ],
      },
      {
        id: 'r61-v71-348-76',
        question:
          'Pantoprazole depuis un mois, leucocyturie, créatinine à 250 : quelle néphropathie ?',
        reponses: [
          'Interstitielle aiguë',
          'Glomérulaire à croissants',
          'Vasculaire thrombotique',
          'Obstructive basse',
        ],
      },
    ],
    proches: [
      'r61-v70-348-28',
      'r61-nic-w-leuco',
      'r61-nic-w-prot',
      'r61-nic-s3-pro1',
      'r61-v70-262-01',
      'r61-v71-262-04',
      'r61-v71-259-25',
    ],
  },
  obstacle: {
    posees: [
      {
        id: 'r61-crea-w-obst',
        question: 'Argument échographique d’insuffisance rénale obstructive ?',
        reponses: [
          'Dilatation des cavités pyélocalicielles',
          'Reins de petite taille',
          'Kystes corticaux',
          'Hyperéchogénicité corticale diffuse bilatérale',
        ],
      },
      {
        id: 'r61-v71-264-52',
        question:
          'Créatinine en hausse chez un homme prostatique : quelle cause éliminer par échographie ?',
        reponses: [
          'Obstacle urinaire',
          'Sténose de l’artère rénale',
          'Kyste simple',
          'Glomérulonéphrite',
        ],
      },
      {
        id: 'r61-v71-348-29',
        question: 'Anurie avec globe : quel geste lève l’obstacle tout de suite ?',
        reponses: ['Sonde urinaire', 'Néphrostomie', 'Dialyse', 'Lithotritie'],
      },
    ],
    proches: [
      'r61-ira-v-obst',
      'r61-ira-w-obst-echo',
      'r61-v71-348-36',
      'r61-v71-258-13',
      'r61-v70-348-23',
      'r61-v71-348-06',
      'r61-v71-348-09',
      'r61-v71-347-18',
      'r61-v71-264-55',
      'r61-pros-local-avance',
      'r61-v71-310-07',
    ],
  },
  vessie: {
    posees: [
      {
        id: 'r61-hemu-g-ph1',
        question: 'Hématurie macroscopique avec caillots, homme fumeur : cause à éliminer ?',
        reponses: [
          'Tumeur de vessie',
          'Néphropathie à IgA',
          'Glomérulonéphrite post-infectieuse',
          'Rhabdomyolyse d’effort',
        ],
      },
      {
        id: 'r61-hemu-p-eti2',
        question: 'Hématurie macroscopique sous anticoagulant à dose efficace : conduite ?',
        reponses: [
          'Bilan urologique complet',
          'Arrêt de l’anticoagulant et surveillance',
          'Simple ECBU',
          'Bilan inutile si INR élevé',
        ],
      },
      {
        id: 'r61-v71-260-04',
        question: 'Fumeur qui urine rouge sans douleur : quel cancer chercher ?',
        reponses: [
          'Tumeur de vessie',
          'Tumeur du testicule',
          'Tumeur de la verge',
          'Tumeur de la surrénale',
        ],
      },
    ],
    proches: [
      'r61-hemu-w-uro',
      'r61-hemu-j-uro1',
      'r61-hemu-z2-ac1',
      'r61-rein-x-hu',
      'r61-v70-348-24',
      'r61-v70-314-02',
    ],
  },
  diabete: {
    posees: [
      {
        id: 'r61-dt-w-nephro-stade',
        question: 'Néphropathie diabétique : signe biologique initial le plus précoce ?',
        reponses: [
          'Albuminurie modérée',
          'Hématurie macroscopique',
          'Hyperkaliémie isolée',
          'Syndrome néphrotique d’emblée',
        ],
      },
      {
        id: 'r61-irc-ov3-rac1',
        question: 'Diabète de type 2, dépistage de néphropathie : examen urinaire ?',
        reponses: [
          'Rapport albuminurie sur créatininurie',
          'Bandelette urinaire',
          'Protéinurie des 24 heures',
          'ECBU',
        ],
      },
      {
        id: 'r61-v71-224-42',
        question:
          'Rein d’un hypertendu encore normal à la créatinine : quel marqueur s’élève en premier ?',
        reponses: ['Albuminurie', 'Leucocyturie', 'Glycosurie', 'Hyperkaliémie'],
      },
    ],
    proches: [
      'r61-dt-f-neph1',
      'r61-dt-t3-alb1',
      'r61-v71-247-31',
      'r61-v70-247-14',
      'r61-v71-259-26',
      'r61-hta-ov4-diab1',
      'r61-v71-224-37',
      'r61-v71-264-61',
      'r61-irc-w-prog-prot',
    ],
  },
};
