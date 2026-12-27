'use strict';

// Questions de la banque que ce cours aide à trouver, copiées telles quelles par
// questions-cours.cjs : corriger la banque, jamais ce fichier. La première réponse est la bonne.
// « proches » : autres questions de la même idée, pour repérer où le joueur se trompe.
const questionsDuCours = {
  calcul: {
    posees: [
      {
        id: 'r61-v71-279-71',
        question: 'TP bas, facteur V normal, selles décolorées : quelle cause ?',
        reponses: ['Cholestase', 'Insuffisance hépatocellulaire', 'Hémophilie', 'CIVD'],
      },
      {
        id: 'r61-ict-w-tp',
        question: 'Ictère cholestatique, TP 50 %, facteur V normal : interprétation ?',
        reponses: [
          'Carence en vitamine K',
          'Insuffisance hépatocellulaire sévère',
          'Coagulation intravasculaire disséminée',
          'Surdosage en héparine',
        ],
      },
      {
        id: 'r61-ict-d-bil1',
        question: 'Ictère avec TP bas qui se corrige après vitamine K IV : mécanisme ?',
        reponses: [
          'Malabsorption de la vitamine K',
          'Insuffisance hépatocellulaire',
          'Surdosage en antagoniste de la vitamine K',
          'Déficit en facteur V',
        ],
      },
      {
        id: 'r61-v71-278-83',
        question: 'Prurit, urines foncées, canaux du foie élargis : que conclure ?',
        reponses: [
          'Obstacle extrahépatique',
          'Cirrhose biliaire débutante',
          'Hépatite virale cholestatique',
          'Atteinte des hépatocytes',
        ],
      },
    ],
    proches: [
      'r61-v69-279-03',
      'r61-v71-278-16',
      'r61-v71-216-20',
      'r61-v70-277-14',
      'r61-v71-277-30',
      'r61-ict-w-echo',
      'r61-v70-278-54',
      'r61-v70-278-15',
      'r61-v71-278-124',
    ],
  },
  paracetamol: {
    posees: [
      {
        id: 'r61-v70-167-27',
        question: 'Transaminases qui chutent mais TP qui baisse encore : pronostic ?',
        reponses: ['Aggravation', 'Régénération', 'Passage à la chronicité', 'Erreur de dosage'],
      },
      {
        id: 'r61-v70-167-09',
        question: 'Hépatite aiguë : examen qui juge la gravité ?',
        reponses: ['TP et facteur V', 'Phosphatases alcalines', 'Bilirubine', 'Gamma-GT'],
      },
      {
        id: 'r61-ict-w-grav',
        question: 'Hépatite aiguë, TP 35 %, facteur V 40 %, confusion : définition ?',
        reponses: [
          'Hépatite fulminante',
          'Hépatite aiguë bénigne',
          'Cirrhose compensée Child A',
          'Cholestase intrahépatique simple',
        ],
      },
    ],
    proches: [
      'r61-v71-167-52',
      'r61-v71-167-18',
      'r61-v71-278-96',
      'r61-v71-278-13',
      'r61-ict-e-tx1',
      'r61-v71-278-30',
      'r61-v71-167-31',
      'r61-hep-w-causes-med',
      'r61-v70-167-46',
      'r61-ict-x-iha1',
    ],
  },
  hemolyse: {
    posees: [
      {
        id: 'r61-v70-278-17',
        question: 'Ictère avec urines claires et selles normales : quel mécanisme ?',
        reponses: ['Hémolyse', 'Obstacle cholédocien', 'Cirrhose biliaire', 'Tumeur de la tête'],
      },
      {
        id: 'r61-ict-w-hemol',
        question: 'Ictère, anémie, haptoglobine effondrée, LDH élevées : mécanisme ?',
        reponses: [
          'Hémolyse',
          'Cholestase extrahépatique',
          'Syndrome de Gilbert',
          'Hépatite alcoolique',
        ],
      },
      {
        id: 'r61-v71-213-124',
        question: 'Hémolyse : quel marqueur s’effondre dans le sang ?',
        reponses: ['L’haptoglobine', 'La LDH', 'La bilirubine libre', 'Les réticulocytes'],
      },
    ],
    proches: [
      'r61-v70-278-21',
      'r61-v70-213-37',
      'r61-v71-213-82',
      'r61-ict-v2-urgence-hemolyse',
      'r61-v71-278-123',
    ],
  },
  gilbert: {
    posees: [
      {
        id: 'r61-ict-ov1-gil',
        question:
          'Bilirubine libre modérément élevée, majorée par le jeûne, sans hémolyse : diagnostic ?',
        reponses: [
          'Syndrome de Gilbert',
          'Maladie de Crigler-Najjar',
          'Cholestase intrahépatique',
          'Hépatite virale aiguë',
        ],
      },
      {
        id: 'r61-v71-278-118',
        question: 'Bilirubine à 40 µmol/L, NFS et transaminases normales à 20 ans : que conclure ?',
        reponses: [
          'Syndrome de Gilbert',
          'Hépatite virale B',
          'Cirrhose débutante',
          'Lithiase cholédocienne',
        ],
      },
      {
        id: 'r61-ict-w-gilbert',
        question: 'Syndrome de Gilbert : mécanisme ?',
        reponses: [
          'Défaut de glucuronoconjugaison',
          'Hémolyse chronique compensée',
          'Obstruction intermittente des voies biliaires',
          'Excès de production de bilirubine',
        ],
      },
    ],
    proches: ['r61-ict-t3-gil1', 'r61-v71-278-99', 'r61-v71-278-116'],
  },
  hepatite: {
    posees: [
      {
        id: 'r61-hep-g-def1',
        question: 'Profil biologique dominant d’une hépatite aiguë ?',
        reponses: ['Cytolyse', 'Cholestase', 'Insuffisance hépatocellulaire', 'Hémolyse'],
      },
      {
        id: 'r61-v71-278-44',
        question:
          'Fièvre, courbatures puis jaunisse, ALAT à 1 500, voies biliaires fines : quel diagnostic ?',
        reponses: [
          'Hépatite virale aiguë',
          'Angiocholite',
          'Maladie de Gilbert',
          'Cancer du pancréas',
        ],
      },
      {
        id: 'r61-v70-278-40',
        question: 'Ictère avec ASAT et ALAT à 50 fois la normale : quel mécanisme ?',
        reponses: [
          'Cytolyse aiguë',
          'Cholestase extra-hépatique',
          'Hémolyse',
          'Défaut de conjugaison',
        ],
      },
    ],
    proches: [
      'r61-v71-278-20',
      'r61-v71-167-26',
      'r61-v71-167-27',
      'r61-ict-w-tableau-hepa',
      'r61-v70-167-01',
      'r61-v71-167-59',
    ],
  },
  cirrhose: {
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
        id: 'r61-v71-167-51',
        question:
          'TP à 40 % chez un ictérique : quel test sépare cholestase et insuffisance hépatique ?',
        reponses: [
          'Doser le facteur V',
          'Doser la bilirubine',
          'Refaire le TP à une heure',
          'Doser les ALAT',
        ],
      },
      {
        id: 'r61-v71-216-70',
        question:
          'Saignements avec ascite et angiomes stellaires : quelle orientation étiologique ?',
        reponses: [
          'Une insuffisance hépatocellulaire',
          'Une vascularite',
          'Une hémophilie',
          'Une maladie de Willebrand',
        ],
      },
    ],
    proches: ['r61-v70-216-37', 'r61-v70-167-26', 'r61-v71-278-56', 'r61-ict-d-bil2'],
  },
  cbp: {
    posees: [
      {
        id: 'r61-ict-h-ech1',
        question:
          'Ictère cholestatique, voies biliaires non dilatées à l’échographie : orientation ?',
        reponses: [
          'Atteinte intrahépatique',
          'Lithiase de la voie biliaire principale',
          'Cancer du pancréas céphalique',
          'Ampullome vatérien',
        ],
      },
      {
        id: 'r61-v71-278-49',
        question: 'Femme de 50 ans, PAL à 4 N, anti-mitochondries positifs : quelle maladie ?',
        reponses: [
          'Cholangite biliaire primitive',
          'Cholangite sclérosante avec rectocolite',
          'Hépatite B chronique',
          'Lithiase intrahépatique',
        ],
      },
      {
        id: 'r61-ict-g-2e1',
        question: 'Femme, cholestase anictérique, voies biliaires fines : dosage ?',
        reponses: [
          'Anticorps anti-mitochondries',
          'Anticorps anti-transglutaminase',
          'Facteur rhumatoïde',
          'Anticorps anti-TPO',
        ],
      },
    ],
    proches: [
      'r61-v69-278-04',
      'r61-v69-278-05',
      'r61-ict-g3-cbp1',
      'r61-v70-278-23',
      'r61-v71-279-102',
      'r61-v71-116-23',
    ],
  },
  avk: {
    posees: [
      {
        id: 'r61-v71-278-17',
        question: 'Quel dosage de coagulation reste normal en carence de vitamine K ?',
        reponses: ['Facteur V', 'Facteur II', 'Facteur VII', 'Facteur X'],
      },
      {
        id: 'r61-v70-251-03',
        question:
          'Malabsorption étendue : quelle anomalie de la coagulation corrigée par la vitamine K ?',
        reponses: [
          'TP bas, facteur V normal',
          'TCA isolé allongé',
          'Plaquettes basses',
          'Fibrinogène haut',
        ],
      },
    ],
    proches: ['r61-v71-251-04'],
  },
};
