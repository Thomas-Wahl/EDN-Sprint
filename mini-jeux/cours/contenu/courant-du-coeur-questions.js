'use strict';

// Questions de la banque que ce cours aide à trouver, copiées telles quelles par
// questions-cours.cjs : corriger la banque, jamais ce fichier. La première réponse est la bonne.
// « proches » : autres questions de la même idée, pour repérer où le joueur se trompe.
const questionsDuCours = {
  sinusale: {
    posees: [
      {
        id: 'r61-palp-w-sinus',
        question: 'Critère ECG d’une tachycardie sinusale ?',
        reponses: [
          'P positive en DII avant chaque QRS',
          'Absence d’onde P',
          'Onde P négative en DII',
          'Dissociation entre ondes P et complexes QRS',
        ],
      },
      {
        id: 'r61-v71-237-18',
        question: 'Fièvre, anémie, anxiété : quelle tachycardie provoquent-elles ?',
        reponses: [
          'Sinusale',
          'Jonctionnelle réciproque',
          'Ventriculaire monomorphe',
          'Atriale focale',
        ],
      },
      {
        id: 'r61-v70-237-07',
        question: 'Tachycardie sinusale : comment débute-t-elle ?',
        reponses: ['Progressivement', 'Par une syncope', 'Par une pause', 'Par un choc'],
      },
      {
        id: 'r61-ekg-w-sinus',
        question: 'ECG : absence brutale d’onde P, pause non multiple du cycle de base ?',
        reponses: [
          'Arrêt sinusal',
          'BAV du 2e degré',
          'Bloc de branche gauche',
          'Extrasystole ventriculaire non conduite',
        ],
      },
    ],
    proches: [
      'r61-v71-237-24',
      'r61-v71-237-43',
      'r61-v70-237-06',
      'r61-v70-237-20',
      'r61-ekg-d-tsv1',
      'r61-ekg-j-ds2',
      'r61-bav-v-bradytachy',
      'r61-bav-w-tdc3',
      'r61-fa-w-formes-rares',
      'r61-v71-232-104',
      'r61-fa-z2-mo1',
      'r61-ekg-g3-pace1',
      'r61-v71-231-30',
    ],
  },
  branche: {
    posees: [
      {
        id: 'r61-bav-x-bb2',
        question: 'Bloc de branche complet : durée minimale des QRS ?',
        reponses: ['120 ms', '80 ms', '200 ms', '60 ms'],
      },
      {
        id: 'r61-ekg-j-bb2',
        question: 'BBG complet : aspect en V6 ?',
        reponses: ['R exclusif sans onde q', 'rSR’ en V6', 'Onde S profonde', 'Onde delta'],
      },
      {
        id: 'r61-ekg-e3-bbd1',
        question: 'Bloc de branche droit complet : aspect en V1 ?',
        reponses: ["Aspect rSR' en M", 'Aspect QS large', 'Onde delta', 'Onde epsilon isolée'],
      },
    ],
    proches: [
      'r61-ekg-bbinc',
      'r61-v70-231-03',
      'r61-v71-231-40',
      'r61-v71-231-41',
      'r61-bav-q-pac2',
      'r61-bav-z2-hv1',
    ],
  },
  fa: {
    posees: [
      {
        id: 'r61-fa-ov3-ecg1',
        question: 'Palpitations, ECG : QRS fins, RR irréguliers, pas d’onde P : diagnostic ?',
        reponses: [
          'Fibrillation atriale',
          'Flutter atrial',
          'Tachycardie sinusale',
          'Extrasystoles ventriculaires',
        ],
      },
      {
        id: 'r61-ekg-w-fa',
        question: 'Fibrillation atriale : aspect des intervalles RR ?',
        reponses: [
          'Irréguliers',
          'Fixes et réguliers',
          'Allongés progressivement',
          'Réguliers avec une pause compensatoire',
        ],
      },
      {
        id: 'r61-v71-232-20',
        question: 'Que signifie un rythme lent et régulier chez un patient en FA ?',
        reponses: [
          'BAV complet',
          'Retour en rythme sinusal',
          'Flutter 2/1',
          'Dissociation isorythmique',
        ],
      },
      {
        id: 'r61-ekg-d3-faba1',
        question: 'FA à rythme ventriculaire lent et régulier : mécanisme ?',
        reponses: [
          'BAV complet avec échappement',
          'Flutter atrial à conduction 2/1',
          'Retour en rythme sinusal',
          'Tachycardie jonctionnelle réciproque',
        ],
      },
    ],
    proches: [
      'r61-v71-232-15',
      'r61-v71-232-98',
      'r61-v71-232-99',
      'r61-v70-231-05',
      'r61-v71-232-43',
      'r61-v70-232-32',
      'r61-ekg-bav-tdr',
      'r61-ekg-t-bav1',
      'r61-v71-231-55',
      'r61-v71-231-56',
      'r61-v70-232-12',
      'r61-v71-232-18',
    ],
  },
  flutter: {
    posees: [
      {
        id: 'r61-ekg-w-tsv',
        question: 'Tachycardie régulière à 150/min, QRS fins : diagnostic à évoquer en premier ?',
        reponses: [
          'Flutter atrial 2/1',
          'Tachycardie ventriculaire',
          'Fibrillation atriale',
          'Fibrillation ventriculaire à petites mailles',
        ],
      },
      {
        id: 'r61-fa-w-ecg-flutter',
        question: 'ECG : flutter atrial avec conduction 2/1. Fréquence ventriculaire attendue ?',
        reponses: [
          '150 battements par minute',
          '75 battements par minute',
          '300 battements par minute',
          '40 battements par minute',
        ],
      },
      {
        id: 'r61-ekg-d-tsv2',
        question: 'Tachycardie régulière à 150/min : effet des manœuvres vagales sur un flutter ?',
        reponses: [
          'Démasque les ondes F',
          'Réduit l’arythmie',
          'Élargit les QRS',
          'Accélère l’arythmie',
        ],
      },
    ],
    proches: [
      'r61-ekg-ov4-flu1',
      'r61-ekg-w-flut',
      'r61-ekg-j-flu1',
      'r61-ekg-f3-flut1',
      'r61-ekg-q3-flu2',
      'r61-ekg-a3-flu1',
      'r61-v71-231-18',
      'r61-v71-231-44',
      'r61-v71-231-45',
      'r61-v71-231-46',
      'r61-v71-231-52',
      'r61-v70-232-10',
      'r61-v71-232-16',
      'r61-v70-232-56',
      'r61-v71-232-23',
    ],
  },
  bouveret: {
    posees: [
      {
        id: 'r61-v71-237-37',
        question: 'Début et fin brusques, 190/min, QRS fins sans onde P : quel trouble du rythme ?',
        reponses: [
          'Tachycardie jonctionnelle',
          'Tachycardie sinusale',
          'Fibrillation atriale',
          'Tachycardie ventriculaire',
        ],
      },
      {
        id: 'r61-ekg-c3-ado1',
        question: 'Adénosine dans une tachycardie régulière : mécanisme d’action ?',
        reponses: [
          'Bloc transitoire du nœud AV',
          'Blocage des canaux sodiques ventriculaires',
          'Stimulation bêta-adrénergique',
          'Allongement du QT durable',
        ],
      },
      {
        id: 'r61-v71-237-17',
        question: 'Manœuvre vagale stoppant net les palpitations : quel trouble du rythme ?',
        reponses: [
          'Tachycardie jonctionnelle',
          'Fibrillation atriale permanente',
          'Tachycardie ventriculaire',
          'Flutter atypique',
        ],
      },
    ],
    proches: [
      'r61-palp-w-jonc',
      'r61-palp-v-jonct',
      'r61-ekg-w-jonc',
      'r61-ekg-d-tsv3',
      'r61-ekg-q-jonc1',
      'r61-ekg-q-jonc2',
      'r61-v71-231-19',
      'r61-palp-z-jo2',
      'r61-palp-z-jo3',
      'r61-palp-t3-ce1',
      'r61-v70-237-01',
      'r61-v71-237-01',
      'r61-v71-237-36',
      'r61-v71-237-38',
      'r61-v71-237-05',
      'r61-v70-237-16',
      'r61-v70-237-22',
      'r61-v70-237-21',
      'r61-v71-237-35',
    ],
  },
  tv: {
    posees: [
      {
        id: 'r61-ekg-w-tv',
        question: 'Tachycardie à QRS larges : signe ECG affirmant une origine ventriculaire ?',
        reponses: ['Dissociation atrioventriculaire', 'Ondes f', 'Onde delta', 'Dents de scie'],
      },
      {
        id: 'r61-ekg-q-tv1',
        question: 'Tachycardie régulière à QRS larges mal caractérisée : conduite diagnostique ?',
        reponses: [
          'La considérer comme une TV',
          'Tachycardie jonctionnelle',
          'Injecter du vérapamil',
          'Surveiller simplement',
        ],
      },
      {
        id: 'r61-v71-231-24',
        question: 'Complexes de capture et de fusion : quel diagnostic prouvent-ils ?',
        reponses: [
          'Tachycardie ventriculaire',
          'Flutter à conduction 2/1',
          'Tachycardie sinusale',
          'Maladie de Bouveret',
        ],
      },
    ],
    proches: ['r61-ekg-q-tv2', 'r61-v71-231-23', 'r61-palp-w-grav2'],
  },
  esv: {
    posees: [
      {
        id: 'r61-palp-v-esv',
        question: 'ECG : QRS large prématuré, sans onde P avant, repos compensateur ?',
        reponses: [
          'Extrasystole ventriculaire',
          'Extrasystole auriculaire',
          'Bloc de branche droit complet',
          'Tachycardie jonctionnelle',
        ],
      },
      {
        id: 'r61-ekg-w-esv',
        question: 'Extrasystole ventriculaire : aspect du QRS ?',
        reponses: [
          'Large, prématuré',
          'Fin, retardé',
          'Précédé d’une onde P',
          'Fin avec onde P prématurée de morphologie différente',
        ],
      },
      {
        id: 'r61-ekg-h-esv1',
        question: 'Extrasystole ventriculaire : pause qui la suit ?',
        reponses: [
          'Pause compensatrice complète',
          'Pause non compensatrice courte',
          'Pause brève non mesurable',
          'Pause suivie d’une onde P rétrograde',
        ],
      },
    ],
    proches: [
      'r61-palp-w-esa',
      'r61-v70-237-05',
      'r61-v71-237-10',
      'r61-v71-237-08',
      'r61-v70-237-19',
      'r61-v71-231-63',
      'r61-v70-237-11',
      'r61-v71-237-09',
      'r61-palp-q-es1',
      'r61-v70-237-18',
    ],
  },
  complet: {
    posees: [
      {
        id: 'r61-ekg-v-grav',
        question: 'Syncope, ECG : ondes P non suivies de QRS, échappement à 30/min : diagnostic ?',
        reponses: [
          'Bloc auriculoventriculaire complet',
          'Bloc sino-auriculaire du 2e degré',
          'Bloc de branche droit isolé',
          'Bradycardie sinusale physiologique',
        ],
      },
      {
        id: 'r61-v71-231-58',
        question: 'P à 80 et QRS à 32, sans lien entre eux : quel diagnostic électrique ?',
        reponses: [
          'Un bloc auriculoventriculaire complet',
          'Une dysfonction sinusale',
          'Un bloc de type Wenckebach',
          'Un bloc bifasciculaire',
        ],
      },
      {
        id: 'r61-v71-236-26',
        question: 'BAV à QRS larges : pourquoi passer directement à l’isoprénaline ?',
        reponses: [
          'Pas d’action sous le nœud',
          'Risque de convulsions',
          'Délai d’une heure',
          'Allergie croisée',
        ],
      },
      {
        id: 'r61-v71-231-60',
        question: 'Bradycardie : quel échappement signe la gravité à l’ECG ?',
        reponses: [
          'Lent à QRS larges',
          'Rapide à QRS fins',
          'Régulier à 60',
          'Précédé d’une onde P',
        ],
      },
    ],
    proches: [
      'r61-bav-w-tdc2',
      'r61-v71-236-07',
      'r61-v71-236-27',
      'r61-v70-236-12',
      'r61-v70-236-06',
      'r61-v70-236-02',
      'r61-v71-231-59',
      'r61-bav-v-grav',
      'r61-bav-q-urg1',
      'r61-v71-231-10',
      'r61-bav-w-tol3',
      'r61-v71-236-23',
    ],
  },
  mobitz1: {
    posees: [
      {
        id: 'r61-bav-w-tdc1',
        question: 'ECG : PR qui s’allonge jusqu’à une onde P bloquée ?',
        reponses: ['BAV 2 Mobitz 1', 'BAV 2 Mobitz 2', 'BAV 3', 'BAV 1 isolé'],
      },
      {
        id: 'r61-ekg-ov4-mob1',
        question: 'Malaises, PR qui s’allonge jusqu’à une onde P bloquée : diagnostic ?',
        reponses: ['BAV 2 Mobitz 1', 'BAV 2 Mobitz 2', 'BAV du premier degré', 'BAV complet'],
      },
      {
        id: 'r61-v71-236-30',
        question: 'Holter d’un jeune sportif : quel bloc nocturne peut être physiologique ?',
        reponses: ['Un BAV Mobitz I', 'Un BAV Mobitz II', 'Un BAV complet', 'Un bloc alternant'],
      },
      {
        id: 'r61-v71-236-20',
        question: 'BAV corrigé par l’atropine : où siège le bloc ?',
        reponses: [
          'Un BAV nodal',
          'Un BAV infrahissien',
          'Un bloc de branche',
          'Un bloc sino-auriculaire',
        ],
      },
    ],
    proches: ['r61-bav-h3-atr2', 'r61-v70-236-01', 'r61-v71-236-17'],
  },
  mobitz2: {
    posees: [
      {
        id: 'r61-v70-236-08',
        question: 'BAV 2 Mobitz 2 : que montre l’ECG ?',
        reponses: [
          'PR fixe, P bloquée soudaine',
          'PR croissant',
          'Absence d’onde P',
          'QRS de plus en plus larges',
        ],
      },
      {
        id: 'r61-ekg-q-bav1',
        question: 'Onde P bloquée brutalement sans allongement préalable du PR : diagnostic ?',
        reponses: ['BAV 2 Mobitz 2', 'BAV 2 Mobitz 1', 'BAV du premier degré', 'Bloc sino-atrial'],
      },
      {
        id: 'r61-bav-w-pace',
        question: 'BAV 2 Mobitz 2 asymptomatique : stimulateur définitif ?',
        reponses: [
          'Oui',
          'Non, surveillance',
          'Non, bêtabloquant',
          'Oui, si la pause dépasse 10 secondes',
        ],
      },
    ],
    proches: ['r61-v71-236-08'],
  },
  wpw: {
    posees: [
      {
        id: 'r61-ekg-ov4-wpw1',
        question: 'Palpitations, PR court, onde delta, QRS élargis : diagnostic ?',
        reponses: [
          'Wolff-Parkinson-White',
          'Bloc de branche gauche',
          'Syndrome de Brugada',
          'Syndrome du QT long',
        ],
      },
      {
        id: 'r61-v70-342-37',
        question: 'Syncope, PR court et QRS empâté au début : quel syndrome ?',
        reponses: ['Wolff-Parkinson-White', 'Brugada', 'Jervell-Lange-Nielsen', 'Romano-Ward'],
      },
      {
        id: 'r61-palp-y-ur2',
        question: 'Tachycardie irrégulière à QRS larges variables chez un jeune : diagnostic ?',
        reponses: [
          'FA pré-excitée',
          'Tachycardie sinusale',
          'Flutter atrial commun 2/1',
          'Extrasystoles auriculaires',
        ],
      },
    ],
    proches: [
      'r61-palp-q3-ecg1',
      'r61-v71-342-32',
      'r61-palp-b-wpw3',
      'r61-palp-c3-wpw1',
      'r61-palp-g3-wpw1',
      'r61-v71-237-31',
      'r61-v71-237-32',
      'r61-palp-c-urg2',
      'r61-v71-237-27',
      'r61-ekg-c3-fapre1',
      'r61-v71-231-21',
      'r61-fa-w-ecg-wpw',
      'r61-fa-g-form2',
    ],
  },
  potassium: {
    posees: [
      {
        id: 'r61-ekg-z-hyperk',
        question: 'ECG : ondes T pointues, QRS élargis, bradycardie : urgence ?',
        reponses: [
          'Hyperkaliémie sévère',
          'Hypokaliémie profonde',
          'Hypercalcémie modérée',
          'Péricardite aiguë débutante',
        ],
      },
      {
        id: 'r61-v71-231-15',
        question: 'Potassium à 7,5 mmol/L, ondes T déjà pointues : que modifie ensuite l’ECG ?',
        reponses: [
          'Allongement de PR puis QRS larges',
          'Raccourcissement du QT puis ondes U',
          'Sus-décalage de ST puis ondes Q',
          'Ondes delta puis PR court',
        ],
      },
      {
        id: 'r61-v71-267-143',
        question: 'Kaliémie à 8,2 mmol/L : que montre l’activité atriale à l’ECG ?',
        reponses: [
          'L’onde P disparaît',
          'L’onde P devient géante',
          'L’onde P s’inverse',
          'L’onde P se dédouble',
        ],
      },
    ],
    proches: [
      'r61-ekg-q-kal1',
      'r61-v70-267-04',
      'r61-v70-267-27',
      'r61-v71-267-153',
      'r61-v71-267-154',
      'r61-el-w-ecg-hyperk',
      'r61-ekg-w-kal',
      'r61-v71-231-61',
      'r61-v71-236-31',
      'r61-v71-231-09',
      'r61-v70-267-52',
      'r61-v71-267-40',
      'r61-k-b-sym2',
      'r61-el-w-hyperk-calcium',
      'r61-v71-231-16',
    ],
  },
};
