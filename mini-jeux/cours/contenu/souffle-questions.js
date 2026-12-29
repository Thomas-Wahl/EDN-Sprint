'use strict';

// Questions de la banque que ce cours aide à trouver, copiées telles quelles par
// questions-cours.cjs : corriger la banque, jamais ce fichier. La première réponse est la bonne.
// « proches » : autres questions de la même idée, pour repérer où le joueur se trompe.
const questionsDuCours = {
  crise: {
    posees: [
      {
        id: 'r61-v71-188-45',
        question: 'Crise d’asthme récente, polypnée : que montre la PaCO2 ?',
        reponses: ['Hypocapnie', 'Hypercapnie modérée', 'Normocapnie', 'Acidose lactique'],
      },
      {
        id: 'r61-v70-203-03',
        question: 'Dyspnée à prédominance expiratoire : obstacle à quel étage ?',
        reponses: ['Bronches', 'Larynx', 'Nez', 'Trachée cervicale'],
      },
      {
        id: 'r61-v71-359-39',
        question:
          'Crise d’asthme, pneumonie, œdème pulmonaire : quel mécanisme d’hypoxémie partagent-ils ?',
        reponses: ['Effet shunt', 'Hypoventilation alvéolaire pure', 'Baisse de la FiO2', 'Anémie'],
      },
      {
        id: 'r61-as-w-efr',
        question: 'EFR : VEMS/CVF à 0,62 chez un adulte. Interprétation ?',
        reponses: [
          'Trouble ventilatoire obstructif',
          'Trouble ventilatoire restrictif',
          'Spirométrie normale',
          'Syndrome mixte certain',
        ],
      },
    ],
    proches: [
      'r61-v70-188-67',
      'r61-dysp-w-exam-temps',
      'r61-v70-359-02',
      'r61-v70-359-08',
      'r61-v71-359-50',
      'r61-as-r3-tvo1',
      'r61-as-w-def',
      'r61-v71-188-95',
      'r61-v71-188-12',
      'r61-v70-188-56',
      'r61-v70-188-62',
    ],
  },
  opioides: {
    posees: [
      {
        id: 'r61-dra-ov4-pomp1',
        question: 'Surdosage en opioïdes, bradypnée, somnolence : gazométrie attendue ?',
        reponses: [
          'Hypercapnie, gradient alvéolo-artériel normal',
          'Hypoxémie pure, gradient alvéolo-artériel élevé',
          'Hypocapnie, gradient alvéolo-artériel normal',
          'Hypercapnie, gradient alvéolo-artériel élevé',
        ],
      },
      {
        id: 'r61-el-w-acidose-respi',
        question: 'Intoxication aux opiacés, pH 7,22, PaCO2 70 mmHg : mécanisme ?',
        reponses: [
          'Hypoventilation alvéolaire centrale',
          'Acidose lactique par état de choc',
          'Acidocétose diabétique inaugurale',
          'Perte digestive de bicarbonates par diarrhée',
        ],
      },
      {
        id: 'r61-v70-359-20',
        question: 'Hypoxémie avec CO₂ élevé et poumons sains : quel mécanisme ?',
        reponses: [
          'Hypoventilation alvéolaire',
          'Effet shunt',
          'Trouble de diffusion',
          'Embolie pulmonaire',
        ],
      },
      {
        id: 'r61-v71-359-40',
        question: 'Surdose d’opioïde : par quel mécanisme la PaO2 baisse-t-elle ?',
        reponses: [
          'Hypoventilation alvéolaire',
          'Trouble de diffusion membranaire',
          'Effet shunt',
          'Court-circuit cardiaque',
        ],
      },
    ],
    proches: [
      'r61-v71-267-137',
      'r61-v71-267-21',
      'r61-tox-v-opioide',
      'r61-v70-337-74',
      'r61-v71-337-159',
      'r61-v71-359-78',
      'r61-coma-w-orient',
      'r61-v70-337-14',
      'r61-med-z-op2',
      'r61-v71-330-40',
      'r61-v71-337-146',
      'lot-078-15',
      'r61-abzd-t-com1',
      'r61-v70-330-15',
      'r61-psyt-e-bzd1',
      'r61-v71-337-94',
      'r61-tox-w-enf-buprenor',
      'r61-v70-081-07',
      'r61-v71-081-56',
      'r61-tox-z2-nal1',
      'r61-v71-337-26',
      'r61-v71-337-39',
      'r61-alg-s-p3a',
      'r61-tox-w-naloxone',
      'r61-tox-b3-met1',
      'r61-alg-t3-nal1',
      'r61-v71-135-21',
      'r61-adro-i-od2',
    ],
  },
  fibrose: {
    posees: [
      {
        id: 'r61-ircr-w-efr',
        question: 'Trouble ventilatoire restrictif : critère aux EFR ?',
        reponses: [
          'CPT < 80 % de la théorique',
          'VEMS/CVF < 0,7',
          'DEP augmenté',
          'Volume résiduel augmenté avec distension',
        ],
      },
      {
        id: 'r61-pid-w-efr',
        question: 'PID fibrosante : anomalie de la diffusion aux EFR ?',
        reponses: [
          'DLCO diminuée',
          'VEMS/CVF effondré',
          'CPT augmentée',
          'Distension thoracique avec piégeage',
        ],
      },
      {
        id: 'r61-v71-210-10',
        question:
          'Homme de 70 ans, crépitants velcro, kystes empilés des bases : quel diagnostic ?',
        reponses: [
          'Fibrose idiopathique',
          'Sarcoïdose',
          'Asbestose professionnelle',
          'Pneumopathie organisée',
        ],
      },
      {
        id: 'r61-v71-359-80',
        question: 'Hypoxémie surtout à l’effort dans une fibrose pulmonaire : quel mécanisme ?',
        reponses: ['Un trouble de diffusion', 'Une hypoventilation', 'Un shunt vrai', 'Une anémie'],
      },
    ],
    proches: [
      'r61-v70-210-01',
      'r61-v70-210-07',
      'r61-v71-210-18',
      'r61-dysp-s3-pid1',
      'r61-v71-203-80',
      'r61-ircr-q-cl2',
      'r61-dysp-w-second-scanner',
      'edn-211-restriction',
      'r61-pid-w-def',
      'r61-v71-210-19',
      'r61-pid-q3-int1',
      'r61-v71-210-20',
      'r61-pid-m-efr2',
      'r61-v71-210-14',
      'r61-v71-210-17',
    ],
  },
  angoisse: {
    posees: [
      {
        id: 'r61-v71-352-01',
        question: 'Crise d’angoisse avec hyperventilation : quel trouble acidobasique ?',
        reponses: [
          'Alcalose respiratoire',
          'Acidose métabolique',
          'Acidose hypercapnique',
          'Alcalose par vomissements',
        ],
      },
      {
        id: 'r61-v70-352-03',
        question: 'Panique : pourquoi des fourmillements des mains ?',
        reponses: ['Hypocapnie', 'Hyperkaliémie', 'Anémie', 'Hypoglycémie'],
      },
      {
        id: 'r61-dysp-a3-hyv1',
        question: 'Syndrome d’hyperventilation : gaz du sang typiques ?',
        reponses: [
          'Hypocapnie, PaO2 normale',
          'Hypercapnie, PaO2 basse',
          'Hypoxémie sévère isolée',
          'Acidose métabolique compensée',
        ],
      },
      {
        id: 'r61-v71-203-91',
        question:
          'Fourmillements et soupirs, jeune anxieuse : avant de parler d’hyperventilation, que faut-il ?',
        reponses: [
          'Avoir écarté une cause organique',
          'Un score d’anxiété élevé',
          'Une alcalose prouvée',
          'Un avis psychiatrique',
        ],
      },
    ],
    proches: [
      'r61-v71-352-03',
      'r61-dysp-t3-hyv1',
      'r61-v71-342-58',
      'r61-v71-267-44',
      'r61-el-t3-tet1',
      'edn-267-alcalose-calcium',
    ],
  },
  exacerbation: {
    posees: [
      {
        id: 'r61-bpco-w-para-gds',
        question: 'Exacerbation de BPCO : anomalie gazométrique de gravité ?',
        reponses: [
          'Acidose respiratoire',
          'Alcalose métabolique',
          'Hypocapnie modérée',
          'Bicarbonates bas',
        ],
      },
      {
        id: 'r61-v71-209-53',
        question: 'BPCO somnolent, PaCO2 à 70 : quel trouble indique la VNI ?',
        reponses: [
          'Acidose respiratoire',
          'Alcalose respiratoire',
          'Acidose lactique',
          'Alcalose métabolique',
        ],
      },
      {
        id: 'r61-bpco-v-ast',
        question: 'Exacerbation de BPCO : signe neurologique de gravité lié à l’hypercapnie ?',
        reponses: ['Astérixis', 'Tremblement de repos', 'Paralysie faciale', 'Hémianopsie'],
      },
      {
        id: 'r61-v70-209-23',
        question: 'BPCO hypercapnique : que risque un excès d’oxygène ?',
        reponses: [
          'Augmenter la PaCO₂',
          'Brûler la trachée',
          'Provoquer un AVC',
          'Baisser le pH urinaire',
        ],
      },
    ],
    proches: [
      'r61-bpco-v-vni',
      'r61-bpco-v-ph',
      'r61-bpco-w-exa-encephalo',
      'r61-bpco-w-urg-o2',
      'r61-bpco-w-urg-vni',
      'r61-bpco-x-ex4',
      'r61-bpco-b-gaz1',
      'r61-v70-209-38',
      'r61-v70-209-48',
      'r61-v71-209-33',
      'r61-v71-209-34',
      'r61-v71-209-62',
      'r61-v71-209-66',
      'edn-208-surveillance',
      'r61-ircr-v-decomp',
      'r61-ircr-z2-gaz1',
      'r61-ircr-f3-o2',
      'r61-v70-208-07',
      'r61-v71-208-03',
      'r61-v71-208-17',
      'r61-v71-208-19',
      'r61-v71-208-20',
      'r61-v71-208-21',
      'r61-dra-w-moyens',
      'r61-dra-b-vni1',
      'r61-v71-359-36',
      'r61-v71-359-37',
      'r61-v70-359-32',
      'r61-dra-z2-gds1',
      'r61-dysp-b-grv1',
      'r61-dysp-b-grv2',
      'r61-v71-203-18',
      'r61-v70-203-57',
      'r61-v71-203-106',
      'r61-v71-359-85',
      'r61-v70-203-39',
      'r61-v70-203-15',
      'r61-agit-y-ag4',
      'r61-v71-351-30',
      'r61-v70-108-13',
      'r61-v71-108-69',
      'r61-v70-209-39',
      'r61-v71-209-64',
      'r61-v70-359-27',
      'r61-v71-359-34',
      'r61-v71-208-08',
    ],
  },
  embolie: {
    posees: [
      {
        id: 'r61-v70-203-30',
        question: 'Dyspnée aiguë, gaz du sang : quel profil évoque l’embolie pulmonaire ?',
        reponses: [
          'Hypoxémie et hypocapnie',
          'Hypercapnie avec acidose',
          'PaO2 et PaCO2 hautes',
          'Acidose métabolique',
        ],
      },
      {
        id: 'r61-v71-359-81',
        question: 'Embolie pulmonaire : quel mécanisme d’hypoxémie domine ?',
        reponses: [
          'Inégalités ventilation-perfusion',
          'Hypoventilation alvéolaire',
          'Trouble de diffusion',
          'Hypoxie d’altitude',
        ],
      },
      {
        id: 'r61-v70-359-09',
        question: 'Dyspnée aiguë à auscultation et radiographie normales : quelle hypothèse ?',
        reponses: [
          'Embolie pulmonaire',
          'Pneumonie',
          'Pleurésie purulente',
          'Atélectasie complète',
        ],
      },
      {
        id: 'r61-v70-226-24',
        question: 'Scintigraphie : quelle image évoque une EP ?',
        reponses: [
          'Zone ventilée non perfusée',
          'Foyer très fixant',
          'Fixation diffuse',
          'Zone ni ventilée ni perfusée',
        ],
      },
    ],
    proches: ['r61-dysp-w-aigu-ep', 'r61-v71-230-53', 'r61-dra-ov4-ep1', 'r61-v71-226-88'],
  },
  emphyseme: {
    posees: [
      {
        id: 'r61-v70-209-10',
        question: 'TLCO effondrée dans une BPCO : composante prédominante ?',
        reponses: ['Emphysème', 'Bronchite simple', 'Asthme', 'Trachéomalacie'],
      },
      {
        id: 'r61-v70-209-37',
        question: 'BPCO : quel volume pulmonaire augmenté définit la distension ?',
        reponses: [
          'Volume résiduel',
          'Volume courant',
          'Capacité vitale',
          'Volume de réserve expiratoire',
        ],
      },
      {
        id: 'r61-bpco-w-def-emph',
        question:
          'Destruction des parois alvéolaires avec élargissement des espaces aériens distaux : nom ?',
        reponses: ['Emphysème', 'Bronchectasies', 'Fibrose', 'Atélectasie lobaire chronique'],
      },
      {
        id: 'r61-v70-209-09',
        question: 'BPCO avec distension : signe sur la radio de thorax ?',
        reponses: ['Coupoles aplaties', 'Coupoles surélevées', 'Côtes verticales', 'Cœur élargi'],
      },
    ],
    proches: [
      'r61-bpco-w-radio',
      'r61-bpco-ov3-rx1',
      'r61-v71-209-25',
      'r61-v71-209-26',
      'r61-v71-209-43',
      'r61-v71-209-79',
      'r61-v71-209-81',
      'r61-v71-209-89',
      'r61-v70-209-43',
      'r61-v70-209-51',
      'r61-v70-209-53',
      'r61-v71-188-123',
      'r61-v70-209-32',
      'r61-v71-209-11',
      'r61-bpco-w-fond-tabac',
      'r61-ircr-w-clin',
    ],
  },
  laryngite: {
    posees: [
      {
        id: 'r61-v70-203-37',
        question: 'Dyspnée laryngée ou trachéale : quel temps respiratoire est allongé ?',
        reponses: ['Inspiration', 'Expiration', 'Pause', 'Les deux également'],
      },
      {
        id: 'r61-v71-203-29',
        question:
          'Obstacle au-dessus du thorax : quel temps respiratoire devient bruyant et long ?',
        reponses: ['Inspiration', 'Expiration', 'Pause expiratoire', 'Les deux temps à égalité'],
      },
      {
        id: 'r61-dysp-v-insp-cause',
        question: 'Dyspnée inspiratoire avec stridor chez l’adulte : niveau de l’obstacle ?',
        reponses: ['Larynx ou trachée', 'Petites bronches distales', 'Alvéoles', 'Cavité pleurale'],
      },
      {
        id: 'r61-v70-359-10',
        question: 'Dyspnée inspiratoire avec cornage : où est l’obstacle ?',
        reponses: ['Larynx', 'Alvéoles', 'Bronchioles', 'Diaphragme'],
      },
    ],
    proches: [
      'r61-dysp-u-def',
      'r61-dysp-p-def2',
      'r61-dysp-r3-ins1',
      'r61-v70-203-62',
      'r61-v70-203-64',
      'r61-dysp-b-lar1',
      'r61-v71-359-53',
      'r61-v70-188-37',
    ],
  },
  obesite: {
    posees: [
      {
        id: 'r61-obes-x-co1',
        question: 'Obèse sévère, hypercapnie diurne sans autre cause respiratoire : diagnostic ?',
        reponses: [
          'Syndrome obésité-hypoventilation',
          'Asthme sévère',
          'BPCO post-tabagique',
          'Syndrome d’apnées centrales isolé',
        ],
      },
      {
        id: 'r61-v71-203-79',
        question: 'IMC à 47, CPT abaissée, VEMS/CVF normal : quel type de trouble ?',
        reponses: [
          'Restrictif',
          'Obstructif réversible',
          'Mixte avec distension',
          'De la diffusion isolé',
        ],
      },
      {
        id: 'r61-v70-203-65',
        question:
          'Dyspnée d’effort, ronflements, IMC à 42, PaCO2 à 50 mmHg au réveil : quel syndrome ?',
        reponses: ['Obésité-hypoventilation', 'BPCO emphysémateuse', 'Asthme', 'Hépatopulmonaire'],
      },
      {
        id: 'r61-v70-267-58',
        question: 'Hypercapnie chronique sans maladie pulmonaire, IMC à 45 : quel syndrome ?',
        reponses: [
          'Syndrome obésité-hypoventilation',
          'Syndrome de Gougerot',
          'Syndrome des ovaires polykystiques',
          'Syndrome métabolique',
        ],
      },
    ],
    proches: ['r61-v71-203-06', 'r61-v70-203-60', 'r61-v71-253-39', 'r61-v71-253-56'],
  },
  oap: {
    posees: [
      {
        id: 'r61-v70-234-71',
        question: 'OAP : quel gaz du sang trouve-t-on au début ?',
        reponses: [
          'Hypoxémie et hypocapnie',
          'Hyperoxie isolée',
          'Alcalose métabolique',
          'Hypercapnie et alcalose',
        ],
      },
      {
        id: 'r61-v71-234-78',
        question:
          'OAP qui dure, somnolence, sueurs : quelle anomalie gazeuse annonce la ventilation ?',
        reponses: [
          'Hypercapnie',
          'Alcalose respiratoire profonde',
          'Hyperoxie',
          'Hypocapnie qui s’accentue',
        ],
      },
      {
        id: 'r61-v70-203-06',
        question: 'Dyspnée, crépitants bilatéraux et HTA à 210/110 : cause ?',
        reponses: ['Œdème aigu pulmonaire', 'Pneumothorax', 'Asthme', 'Embolie'],
      },
      {
        id: 'r61-v70-359-17',
        question: 'OAP hypercapnique conscient : quel support en premier ?',
        reponses: [
          'Ventilation non invasive',
          'Trachéotomie',
          'Oxygène à 1 L/min',
          'Intubation systématique',
        ],
      },
    ],
    proches: [
      'r61-v70-234-09',
      'r61-v70-234-63',
      'r61-v71-234-44',
      'r61-v71-234-74',
      'r61-dra-w-orient-orthopnee',
      'r61-v71-203-97',
    ],
  },
  acidocetose: {
    posees: [
      {
        id: 'r61-ab-s-def1',
        question: 'Acidose métabolique : réponse compensatrice attendue ?',
        reponses: [
          'Baisse de la PaCO₂',
          'Hausse de la PaCO₂',
          'Hausse des bicarbonates',
          'Baisse du chlore',
        ],
      },
      {
        id: 'r61-dysp-b-rar2',
        question: 'Polypnée ample sans anomalie pulmonaire : piste ?',
        reponses: ['Acidose métabolique', 'Alcalose respiratoire', 'Asthme', 'Pneumopathie'],
      },
      {
        id: 'r61-dra-p-eti2',
        question: 'Enfant polypnéique, auscultation normale : examen immédiat ?',
        reponses: [
          'Glycémie et cétonémie capillaires',
          'Radiographie thoracique de face',
          'Test viral nasopharyngé',
          'Échographie cardiaque',
        ],
      },
      {
        id: 'r61-v71-267-141',
        question: 'pH 7,10, bicarbonates 12, PaCO₂ 42 : quel trouble acido-basique ?',
        reponses: [
          'Une acidose mixte',
          'Une acidose métabolique pure',
          'Une alcalose respiratoire',
          'Une alcalose mixte',
        ],
      },
    ],
    proches: [
      'r61-v70-203-04',
      'r61-v70-203-45',
      'r61-v71-203-35',
      'r61-v71-203-90',
      'r61-dysp-w-etio-acidose',
      'r61-el-g3-ab1',
      'r61-v71-267-110',
      'r61-el-o-ab1',
      'r61-v71-267-117',
      'r61-v71-267-119',
      'r61-dra-j-enf2',
      'r61-v71-359-26',
      'r61-v71-359-27',
      'r61-v71-332-24',
      'r61-v71-337-115',
    ],
  },
  htp: {
    posees: [
      {
        id: 'r61-v70-208-02',
        question: 'DLCO basse et spirométrie normale : quel compartiment est malade ?',
        reponses: ['Vasculaire', 'Bronchique', 'Pariétal', 'Laryngé'],
      },
      {
        id: 'r61-v71-208-15',
        question: 'Dyspnée, spirométrie intacte, transfert du CO effondré : quel lit est atteint ?',
        reponses: ['Vasculaire', 'Bronchique', 'Pleural', 'Musculaire'],
      },
      {
        id: 'r61-v70-203-59',
        question: 'Dyspnée chronique avec EFR normales sauf DLCO basse : que chercher ?',
        reponses: ['Hypertension pulmonaire', 'Asthme', 'Obésité', 'Myasthénie'],
      },
      {
        id: 'r61-v70-203-40',
        question: 'Dyspnée d’effort, B2 éclatant, radiographie propre : quelle maladie ?',
        reponses: ['Hypertension pulmonaire', 'Asthme', 'Pleurésie', 'Fibrose'],
      },
    ],
    proches: [
      'r61-v71-211-02',
      'r61-v70-203-43',
      'r61-v70-203-11',
      'r61-mtev-t-ltc2',
      'r61-mtev-d3-htp1',
      'r61-v71-226-58',
    ],
  },
  asthmeGrave: {
    posees: [
      {
        id: 'r61-as-w-grave-pco2',
        question: 'Asthme aigu grave de l’adulte : PaCO2 à 45 mmHg. Interprétation ?',
        reponses: [
          'Signe d’épuisement',
          'Valeur rassurante normale',
          'Signe d’alcalose métabolique',
          'Erreur de prélèvement veineux',
        ],
      },
      {
        id: 'r61-v71-188-41',
        question:
          'Asthmatique épuisé, FR à 35 : quel résultat de gaz du sang fait appeler la réanimation ?',
        reponses: [
          'PaCO2 normale ou élevée',
          'PaCO2 à 30 mmHg avec pH à 7,48',
          'Bicarbonates à 24 mmol/L',
          'PaO2 à 95 mmHg',
        ],
      },
      {
        id: 'r61-v70-188-54',
        question: 'Crise d’asthme : quel signe annonce l’arrêt respiratoire ?',
        reponses: [
          'Silence auscultatoire',
          'Sibilants bruyants',
          'Toux sèche',
          'Expiration prolongée',
        ],
      },
      {
        id: 'r61-v71-203-19',
        question: 'Crise d’asthme grave : que signifie une fréquence qui chute avec somnolence ?',
        reponses: [
          'Épuisement respiratoire',
          'Amélioration clinique',
          'Crise d’angoisse résolue',
          'Effet de l’oxygène seul',
        ],
      },
    ],
    proches: [
      'r61-as-g-exa1',
      'r61-as-ov3-mv1',
      'r61-v71-188-71',
      'r61-v70-203-25',
      'r61-v70-188-14',
      'r61-dysp-epuisement',
      'r61-v71-203-110',
      'r61-v71-203-112',
      'r61-v70-359-22',
      'r61-v70-359-29',
      'r61-v71-359-51',
      'r61-v71-359-41',
      'r61-v71-188-73',
      'r61-v71-188-86',
    ],
  },
  bpcoStable: {
    posees: [
      {
        id: 'r61-v70-209-15',
        question: 'Bicarbonates à 36 mmol/L, pH 7,37, PaCO₂ 60 mmHg : interprétation ?',
        reponses: [
          'Hypercapnie chronique compensée',
          'Acidose aiguë',
          'Hyperventilation',
          'Alcalose métabolique compensée',
        ],
      },
      {
        id: 'r61-v71-209-60',
        question: 'BPCO, 7,39 de pH, PaCO2 à 55 : faut-il débuter la VNI ?',
        reponses: [
          'Non, pH normal',
          'Oui, à cause de la PaCO2',
          'Oui, dès 50 mmHg',
          'Oui, avant tout aérosol',
        ],
      },
      {
        id: 'r61-ab-u-resp2',
        question: 'Acidose respiratoire chronique : compensation attendue ?',
        reponses: [
          'Rétention rénale de bicarbonates',
          'Hyperventilation alvéolaire compensatrice',
          'Fuite urinaire de bicarbonates',
          'Baisse de la PaCO2 par le rein',
        ],
      },
      {
        id: 'r61-v71-209-44',
        question: 'VEMS/CVF à 0,58, non corrigé par le salbutamol : quel trouble conclure ?',
        reponses: [
          'Trouble ventilatoire obstructif',
          'Trouble ventilatoire restrictif',
          'Trouble mixte certain',
          'Résultat normal pour l’âge',
        ],
      },
    ],
    proches: [
      'r61-bpco-def',
      'r61-bpco-w-diag-efr',
      'r61-bpco-g-def1',
      'r61-v71-267-22',
      'r61-v70-267-49',
      'r61-v70-267-50',
      'r61-v71-209-07',
      'r61-v70-188-05',
      'r61-dysp-g3-efr1',
      'r61-v71-188-113',
      'r61-ab-s-def2',
    ],
  },
  myasthenie: {
    posees: [
      {
        id: 'r61-v70-098-01',
        question: 'Crise myasthénique : quelle mesure respiratoire surveiller ?',
        reponses: ['Capacité vitale', 'VEMS', 'Débit de pointe', 'DLCO'],
      },
      {
        id: 'r61-v71-267-138',
        question: 'Acidose respiratoire et ptosis variable : quelle maladie neuromusculaire ?',
        reponses: [
          'Une myasthénie en crise',
          'Une sclérose en plaques',
          'Une migraine',
          'Une maladie de Parkinson',
        ],
      },
      {
        id: 'r61-ircr-q-cl1',
        question:
          'Insuffisance respiratoire restrictive neuromusculaire : signe clinique évocateur ?',
        reponses: [
          'Balancement thoraco-abdominal',
          'Sibilants diffus',
          'Distension thoracique',
          'Expiration prolongée avec freinage labial',
        ],
      },
      {
        id: 'r61-v71-091-42',
        question: 'Syndrome de Guillain-Barré : quelle mesure surveille-t-on au lit ?',
        reponses: [
          'La capacité vitale',
          'La diurèse horaire',
          'La pression oculaire',
          'La clairance',
        ],
      },
    ],
    proches: [
      'r61-pra-v-cv',
      'r61-v71-098-04',
      'r61-v71-098-05',
      'r61-myas-o-urg1',
      'r61-v70-097-11',
      'r61-v71-097-22',
      'r61-pra-z2-gb2',
      'r61-v71-267-140',
      'r61-dysp-b-rar1',
      'r61-dysp-ov3-diaph1',
      'r61-v71-203-10',
      'r61-dysp-w-grav-resp',
      'r61-v70-203-55',
      'r61-v71-203-115',
      'r61-ircr-i-efr2',
    ],
  },
  vomissements: {
    posees: [
      {
        id: 'r61-v70-267-48',
        question: 'Alcalose métabolique : quelle réponse respiratoire ?',
        reponses: ['Hypoventilation', 'Respiration de Kussmaul', 'Apnée du sommeil', 'Toux'],
      },
      {
        id: 'r61-v71-267-112',
        question:
          'Vomissements prolongés, bicarbonates à 38 : que fait la respiration pour compenser ?',
        reponses: ['Hypoventilation', 'Polypnée ample', 'Apnée complète', 'Toux réflexe'],
      },
      {
        id: 'r61-el-y-gr3',
        question: 'Alcalose métabolique : facteur limitant l’hypoventilation compensatrice ?',
        reponses: ['Hypoxémie', 'Hyperkaliémie', 'Hypocalcémie', 'Hypoglycémie'],
      },
      {
        id: 'r61-v71-267-105',
        question: 'Vomissements répétés et alcalose : qu’est-ce qui limite la montée du CO2 ?',
        reponses: ['Hypoxémie', 'Hypokaliémie', 'Hyperthermie', 'Hypernatrémie'],
      },
    ],
    proches: [],
  },
  sdra: {
    posees: [
      {
        id: 'r61-v70-208-05',
        question: 'Oxygène pur sans correction de la SpO2 : quel mécanisme ?',
        reponses: ['Shunt vrai', 'Effet shunt', 'Hypoventilation', 'Altitude'],
      },
      {
        id: 'r61-v71-208-09',
        question: 'Alvéoles pleines mais perfusées : quel mécanisme d’hypoxémie ?',
        reponses: ['Shunt vrai', 'Hypoventilation', 'Espace mort', 'Trouble de diffusion'],
      },
      {
        id: 'r61-ic-d-oap2',
        question: 'SDRA : type d’œdème pulmonaire ?',
        reponses: ['Lésionnel', 'Hémodynamique', 'Cardiogénique', 'Hydrostatique'],
      },
      {
        id: 'r61-v71-234-119',
        question: 'SDRA, œdème lésionnel : comment est la pression capillaire pulmonaire ?',
        reponses: ['Non élevée', 'Très haute', 'Négative', 'Instable'],
      },
    ],
    proches: [
      'r61-v71-359-79',
      'r61-v70-234-05',
      'r61-v70-234-28',
      'r61-v70-234-39',
      'r61-v71-234-54',
      'r61-v71-234-55',
      'r61-v71-170-70',
    ],
  },
  pneumothorax: {
    posees: [
      {
        id: 'r61-dra-q-ca2',
        question:
          'Dyspnée brutale, douleur latérothoracique, abolition du murmure, tympanisme : cause ?',
        reponses: ['Pneumothorax', 'Pleurésie', 'Atélectasie', 'OAP cardiogénique'],
      },
      {
        id: 'r61-dysp-ov3-pno1',
        question: 'Longiligne, tabagisme, douleur thoracique brutale puis dyspnée : diagnostic ?',
        reponses: ['Pneumothorax', 'Péricardite aiguë', 'Pleurésie', 'Embolie pulmonaire'],
      },
      {
        id: 'r61-v71-209-87',
        question: 'BPCO sous VNI, aggravation brutale, silence unilatéral : quelle complication ?',
        reponses: ['Pneumothorax', 'Atélectasie en bande', 'Bronchorrhée', 'Épanchement abondant'],
      },
      {
        id: 'r61-v70-188-68',
        question:
          'Asthme aigu grave : quelle complication mécanique fait chuter brutalement la SpO2 ?',
        reponses: [
          'Pneumothorax',
          'Épanchement chylo-thoracique',
          'Volet costal',
          'Embolie graisseuse',
        ],
      },
    ],
    proches: ['r61-v71-359-16', 'r61-v71-359-30'],
  },
  co: {
    posees: [
      {
        id: 'r61-tox-x-co1',
        question: 'Intoxication au CO : valeur de l’oxymétrie de pouls classique ?',
        reponses: [
          'Faussement normale',
          'Effondrée',
          'Diminuée de moitié',
          'Ininterprétable par arrêt circulatoire',
        ],
      },
      {
        id: 'r61-v70-337-86',
        question: 'CO : à quelle protéine se fixe-t-il plus fort que l’oxygène ?',
        reponses: ['Hémoglobine', 'Albumine', 'Insuline', 'Ferritine'],
      },
      {
        id: 'r61-tox-g3-co1',
        question: 'Intoxication au monoxyde de carbone : examen diagnostique ?',
        reponses: [
          'Carboxyhémoglobine',
          'Oxymétrie de pouls standard',
          'Méthémoglobinémie',
          'Lactatémie isolée',
        ],
      },
      {
        id: 'r61-taba-a-tox2',
        question: 'Monoxyde de carbone de la fumée : mécanisme toxique ?',
        reponses: [
          'Fixation sur l’hémoglobine',
          'Inhibition de la cholinestérase',
          'Blocage des canaux sodiques',
          'Destruction des plaquettes',
        ],
      },
    ],
    proches: ['r61-tox-ov3-co2', 'r61-v71-337-15', 'r61-tox-a3-co1', 'r61-v70-359-43'],
  },
  eleveur: {
    posees: [
      {
        id: 'r61-pid-v-cause',
        question: 'PID chez un éleveur d’oiseaux, dyspnée après exposition : catégorie ?',
        reponses: [
          'Pneumopathie d’hypersensibilité',
          'Fibrose pulmonaire idiopathique',
          'Sarcoïdose médiastino-pulmonaire',
          'Lymphangite carcinomateuse',
        ],
      },
      {
        id: 'r61-v70-210-05',
        question:
          'Fièvre et toux quelques heures après avoir manipulé du foin moisi : quelle maladie ?',
        reponses: ['Poumon de fermier', 'Asbestose', 'Byssinose', 'Légionellose'],
      },
      {
        id: 'r61-v71-210-15',
        question: 'Toux et crépitants le soir de chaque nettoyage de volière : quel diagnostic ?',
        reponses: [
          'Pneumopathie d’hypersensibilité',
          'Asthme professionnel',
          'Silicose',
          'BPCO post-tabagique',
        ],
      },
      {
        id: 'r61-pid-b-bio2',
        question: 'PID chez un éleveur d’oiseaux : examen biologique ?',
        reponses: [
          'Précipitines sériques',
          'Enzyme de conversion de l’angiotensine',
          'IgE totales et éosinophiles',
          'Sérologie de la psittacose',
        ],
      },
    ],
    proches: ['r61-pid-e-ph1', 'r61-pid-e-ph2', 'r61-pid-w-ph', 'r61-v71-210-16', 'r61-v71-210-28'],
  },
  scoliose: {
    posees: [
      {
        id: 'r61-v71-208-16',
        question: 'Fibrose, obésité ou cyphoscoliose : quel chiffre signe la restriction ?',
        reponses: [
          'CPT < 80 % théorique',
          'VR > 120 % théorique',
          'DLCO < 40 % théorique',
          'VEMS < 30 % théorique',
        ],
      },
      {
        id: 'r61-dra-e3-pomp1',
        question: 'Atteinte de la pompe ventilatoire : anomalie gazométrique ?',
        reponses: [
          'Hypercapnie avec gradient alvéolo-artériel normal',
          'Hypoxémie avec hypocapnie',
          'Gradient alvéolo-artériel élevé isolé sans hypercapnie',
          'Alcalose respiratoire',
        ],
      },
    ],
    proches: ['r61-v71-359-75', 'r61-ircr-b3-def1'],
  },
  asthmeCalme: {
    posees: [
      {
        id: 'r61-as-y-dg2',
        question: 'Suspicion d’asthme, spirométrie normale : examen à proposer ?',
        reponses: [
          'Test à la méthacholine',
          'Scanner thoracique injecté',
          'Fibroscopie bronchique',
          'Scintigraphie pulmonaire',
        ],
      },
      {
        id: 'r61-v71-188-111',
        question: 'VEMS normalisé quinze minutes après un bronchodilatateur : comment conclure ?',
        reponses: [
          'Trouble obstructif réversible',
          'Trouble restrictif pur',
          'Trouble obstructif fixé',
          'Trouble de la diffusion',
        ],
      },
      {
        id: 'r61-bpco-w-diag-asthme',
        question:
          'Obstruction réversible avec normalisation sous bronchodilatateur : diagnostic plus probable ?',
        reponses: [
          'Asthme',
          'BPCO',
          'Fibrose pulmonaire',
          'Pneumopathie d’hypersensibilité chronique',
        ],
      },
      {
        id: 'r61-v71-188-47',
        question: 'Sifflements nocturnes, VEMS normalisé après salbutamol : quelle maladie ?',
        reponses: [
          'Asthme',
          'Bronchopneumopathie chronique obstructive',
          'Dilatation des bronches',
          'Insuffisance cardiaque',
        ],
      },
    ],
    proches: [
      'r61-as-x-ef1',
      'r61-as-w-diag-rev',
      'r61-as-r-efr1',
      'r61-v70-188-51',
      'r61-v71-188-93',
      'r61-v71-188-99',
      'r61-v71-188-100',
      'r61-v71-188-110',
      'r61-v71-188-138',
    ],
  },
  alpha: {
    posees: [
      {
        id: 'r61-v69-209-01',
        question: 'Emphysème avant 45 ans, tabac modéré : quel dosage ?',
        reponses: ['Alpha-1-antitrypsine', 'BNP', 'Enzyme de conversion', 'Céruléoplasmine'],
      },
      {
        id: 'r61-bpco-b-fdr1',
        question: 'Emphysème panlobulaire des bases chez un jeune : cause ?',
        reponses: ['Déficit en alpha-1 antitrypsine', 'Mucoviscidose', 'Asthme', 'Sarcoïdose'],
      },
      {
        id: 'r61-v71-209-24',
        question: 'Quelle protéine manque dans un emphysème familial avec cirrhose ?',
        reponses: ['Alpha-1-antitrypsine', 'Céruloplasmine', 'Transferrine', 'Haptoglobine'],
      },
      {
        id: 'r61-v71-209-78',
        question: 'Bulles des bases à 38 ans sans tabac : quel type d’emphysème ?',
        reponses: ['Panlobulaire', 'Centrolobulaire', 'Paraseptal', 'Interstitiel'],
      },
    ],
    proches: ['r61-v70-209-33', 'r61-v70-209-34', 'r61-v71-209-51'],
  },
  hepato: {
    posees: [
      {
        id: 'r61-v70-203-41',
        question: 'Essoufflé debout et mieux allongé, SpO2 qui baisse assis : quelle maladie ?',
        reponses: [
          'Syndrome hépatopulmonaire',
          'Insuffisance cardiaque gauche',
          'Asthme',
          'Ascite',
        ],
      },
      {
        id: 'r61-v71-203-24',
        question: 'Cirrhose et hypoxémie aggravée en position debout : quel syndrome ?',
        reponses: [
          'Syndrome hépatopulmonaire',
          'Syndrome hépatorénal',
          'Syndrome d’hyperperfusion',
          'Syndrome cave supérieur',
        ],
      },
      {
        id: 'r61-v70-279-14',
        question: 'Cirrhose et dyspnée : quel signe pulmonaire de shunt chercher ?',
        reponses: ['Platypnée', 'Sibilants expiratoires', 'Hémoptysie', 'Pectoriloquie'],
      },
      {
        id: 'r61-v71-203-63',
        question: 'Syndrome hépatopulmonaire : quelle dyspnée positionnelle ?',
        reponses: ['Platypnée', 'Orthopnée', 'Trépopnée', 'Bradypnée'],
      },
    ],
    proches: [
      'r61-v71-279-10',
      'r61-v71-279-66',
      'r61-v70-203-01',
      'r61-v70-203-53',
      'r61-v71-203-05',
      'r61-v70-203-51',
      'r61-v71-203-39',
    ],
  },
  anemie: {
    posees: [
      {
        id: 'r61-v70-203-09',
        question: 'Dyspnée chronique, radio et EFR normales, pâleur : que doser ?',
        reponses: ['Hémoglobine', 'TSH seule', 'Ferritine urinaire', 'Cortisol'],
      },
      {
        id: 'r61-v71-203-98',
        question: 'Anémie profonde et hypoxémie : pourquoi la peau ne devient-elle pas bleue ?',
        reponses: [
          'Trop peu d’hémoglobine réduite',
          'Trop de carboxyhémoglobine',
          'Trop de plasma',
          'Trop de fer sérique',
        ],
      },
      {
        id: 'r61-dysp-z-et2',
        question:
          'Dyspnée d’effort inexpliquée, auscultation normale : examen biologique systématique ?',
        reponses: ['NFS', 'Troponine', 'Lipasémie', 'TSH ultrasensible'],
      },
    ],
    proches: [],
  },
};
