'use strict';

// La table de mixage, famille « Psychiatrie et neurologie » (objectifs 330-09 à 330-12). Même format que
// table-tension.js ; « pronom » d’une mesure : « elle monte ». Sens 0 dans « rares » : dans les deux sens.
{
  const mesures = {
    vig: { nom: 'Vigilance', symbole: 'Zz', voie: 'pad', pronom: 'elle' },
    poids: { nom: 'Poids', symbole: 'kg', voie: 'drums' },
    qt: { nom: 'QT', symbole: 'QT', voie: 'lead' },
    na: { nom: 'Sodium', symbole: 'Na⁺', voie: 'bass' },
  };
  const zones = {
    tete: ['Tête', 150, 33, -1, 22],
    oeil: ['Œil', 177, 76, 1, 66],
    bouche: ['Bouche', 148, 126, -1, 126],
    bronches: ['Poumons', 126, 170, -1, 156],
    coeur: ['Cœur', 176, 180, 1, 176],
    seins: ['Seins', 114, 208, -1, 190],
    foie: ['Foie', 134, 246, -1, 222],
    sang: ['Prise de sang', 63, 242, -1, 254],
    ventre: ['Intestin', 176, 250, 1, 260],
    foetus: ['Grossesse', 151, 288, 1, 296],
    vessie: ['Voies urinaires', 121, 324, -1, 304],
    genital: ['Sexualité', 166, 332, -1, 340],
    muscle: ['Muscles', 184, 376, 1, 376],
    peau: ['Peau', 238, 236, 1, 230],
  };
  const MONTE = 1,
    BAISSE = -1,
    possible = 'Possible aussi, mais ce n’est pas l’effet à trouver ici.',
    peu = 'Possible aussi, mais cherche l’effet principal.',
    bilan = 'C’est dans Le bilan. Cherche une autre zone.',
    humeur = 'Idées suicidaires au début, vrai pour tout antidépresseur. Cherche une autre zone.',
    neuroleptique = {
      coeur: `Le QT peut s’allonger. ${bilan}`,
      oeil: possible,
      bouche: possible,
      foie: possible,
      sang: possible,
      foetus: possible,
      vessie: possible,
      genital: possible,
      peau: possible,
    };

  contenus.psy = {
    matiere: 'psy',
    classes: {
      bzd: [
        'Benzodiazépine ou apparenté',
        'une benzodiazépine ou un apparenté',
        'Alprazolam',
        'Oxazépam',
        'Diazépam',
        'Zopiclone',
        'Bromazépam',
        'Zolpidem',
        'Lorazépam',
      ],
      isrs: ['ISRS', 'un ISRS', 'Sertraline', 'Paroxétine', 'Fluoxétine'],
      escitalopram: ['Escitalopram', 'un ISRS', 'Escitalopram'],
      irsna: ['IRSNa', 'un IRSNa', 'Venlafaxine', 'Duloxétine'],
      imipraminique: [
        'Imipraminique',
        'un antidépresseur imipraminique',
        'Amitriptyline',
        'Clomipramine',
      ],
      haloperidol: ['Halopéridol', 'un antipsychotique de 1re génération', 'Halopéridol'],
      sedatif: [
        'Loxapine, cyamémazine',
        'un antipsychotique de 1re génération',
        'Cyamémazine',
        'Loxapine',
      ],
      atypique: [
        'Antipsychotique de 2e génération',
        'un antipsychotique de 2e génération',
        'Olanzapine',
        'Quétiapine',
        'Clozapine',
        'Rispéridone',
      ],
      risperidone: ['Rispéridone', 'un antipsychotique de 2e génération', 'Rispéridone'],
      clozapine: ['Clozapine', 'un antipsychotique de 2e génération', 'Clozapine'],
      valproate: ['Valproate', 'un antiépileptique', 'Valproate'],
      topiramate: ['Topiramate', 'un antiépileptique', 'Topiramate'],
      carbamazepine: ['Carbamazépine', 'un antiépileptique', 'Carbamazépine'],
      lamotrigine: ['Lamotrigine', 'un antiépileptique', 'Lamotrigine'],
      levetiracetam: ['Lévétiracétam', 'un antiépileptique', 'Lévétiracétam'],
    },
    niveaux: [
      {
        cle: 'edn-sprint-mini-table-psy',
        nom: 'Le bilan',
        quoi: 'Règle ce que chaque médicament fait monter ou baisser',
        question: 'qu’est-ce qui monte, qu’est-ce qui baisse ?',
        depart:
          'Pousse un curseur si le médicament fait monter, tire-le s’il fait baisser. Un voyant sur la boîte par réglage à trouver, avant le drop.',
        tempos: [116, 120, 124, 128],
        cibles: mesures,
        cartes: [
          [
            'bzd',
            { vig: BAISSE },
            'Avec l’alcool ou un opioïde, les effets s’additionnent.',
            { rares: { poids: [0, peu] } },
          ],
          [
            'isrs',
            { na: BAISSE },
            'Surtout chez la personne âgée : confuse, on dose le sodium.',
            { rares: { vig: [BAISSE, peu], poids: [0, peu], qt: [MONTE, peu] } },
          ],
          [
            'escitalopram',
            { na: BAISSE, qt: MONTE },
            'Comme le citalopram : l’ISRS à éviter quand le QT est déjà long.',
            { rares: { vig: [BAISSE, peu], poids: [0, peu] } },
          ],
          [
            'irsna',
            { na: BAISSE },
            'Comme un ISRS. La tension, elle, peut monter.',
            { rares: { vig: [BAISSE, peu], poids: [0, peu], qt: [MONTE, peu] } },
          ],
          [
            'imipraminique',
            { vig: BAISSE, poids: MONTE, qt: MONTE },
            'En surdosage, le cœur est menacé : ECG tout de suite.',
            {
              rares: { na: [BAISSE, 'Vrai aussi, mais moins connu qu’avec un ISRS.'] },
            },
          ],
          [
            'haloperidol',
            { qt: MONTE },
            'Un ECG avant de commencer. Il endort peu.',
            { rares: { vig: [BAISSE, peu], poids: [MONTE, peu], na: [BAISSE, peu] } },
          ],
          [
            'sedatif',
            { vig: BAISSE },
            'Très sédatifs : ils servent dans l’agitation.',
            { rares: { poids: [MONTE, peu], qt: [MONTE, peu], na: [BAISSE, peu] } },
          ],
          [
            'atypique',
            { vig: BAISSE, poids: MONTE },
            'Surtout l’olanzapine et la clozapine. L’aripiprazole, lui, y touche peu.',
            { rares: { qt: [MONTE, peu], na: [BAISSE, peu] } },
          ],
          [
            'valproate',
            { poids: MONTE },
            'Le prévenir dès le début. Il fait aussi trembler.',
            { rares: { vig: [BAISSE, peu], na: [BAISSE, peu] } },
          ],
          [
            'topiramate',
            { poids: BAISSE, vig: BAISSE },
            'L’inverse du valproate : il coupe l’appétit.',
          ],
          [
            'carbamazepine',
            { na: BAISSE, vig: BAISSE },
            'Dose montée peu à peu, sinon vertiges et vision double.',
            { rares: { poids: [MONTE, peu] } },
          ],
          [
            'levetiracetam',
            { vig: BAISSE },
            'Somnolence très fréquente au début. Le bilan sanguin, lui, bouge peu.',
            { rares: { poids: [0, peu], na: [BAISSE, peu], qt: [MONTE, peu] } },
          ],
        ],
      },
      {
        cle: 'edn-sprint-mini-table-psy-2',
        nom: 'Le corps',
        quoi: 'Touche le corps là où chaque médicament peut se faire sentir',
        question: 'où peut-il se faire sentir ?',
        depart:
          'Touche la zone de chaque effet indésirable à connaître. Un voyant sur la boîte par effet à trouver, avant le drop.',
        tempos: [126, 130, 134, 138],
        cibles: zones,
        cartes: [
          [
            'bzd',
            { tete: 'Mémoire, dépendance', bronches: 'Respiration freinée' },
            'Jamais d’arrêt brutal : risque de convulsions.',
            {
              rares: {
                muscle: 'Ils se relâchent, d’où des chutes, vrai aussi. Cherche une autre zone.',
                bouche: 'Goût amer avec la zopiclone, vrai aussi. Cherche une autre zone.',
                oeil: possible,
                foetus: possible,
                genital: possible,
                peau: possible,
              },
            },
          ],
          [
            'isrs',
            { ventre: 'Nausées', genital: 'Libido en baisse' },
            'Comme avec tout antidépresseur, surveiller les idées suicidaires au début.',
            {
              noms: ['Escitalopram', 'Paroxétine', 'Sertraline', 'Fluoxétine'],
              rares: {
                tete: humeur,
                sang: 'Il saigne plus facilement, vrai aussi. Cherche une autre zone.',
                coeur: `Le QT peut s’allonger. ${bilan}`,
                bouche: possible,
                peau: possible,
                seins: possible,
                oeil: possible,
                muscle: possible,
                foetus: possible,
              },
            },
          ],
          [
            'irsna',
            { coeur: 'Tension qui monte', ventre: 'Nausées', genital: 'Libido en baisse' },
            'Les effets d’un ISRS, plus ceux de la noradrénaline.',
            {
              rares: {
                tete: humeur,
                sang: `Le sodium baisse. ${bilan}`,
                foie: 'Avec la duloxétine, vrai aussi. Cherche les effets de toute la classe.',
                bouche: possible,
                vessie: possible,
                peau: possible,
                oeil: possible,
                muscle: possible,
                foetus: possible,
              },
            },
          ],
          [
            'imipraminique',
            {
              bouche: 'Bouche sèche',
              ventre: 'Constipation',
              vessie: 'Rétention d’urine',
              coeur: 'Rythme cardiaque',
            },
            'Trois effets atropiniques, et le cœur. ECG avant, si la personne est âgée.',
            {
              rares: {
                tete: humeur,
                oeil: 'Il peut fermer l’angle : glaucome, vrai aussi. Cherche une autre zone.',
                genital: possible,
                seins: possible,
                peau: possible,
                muscle: possible,
                foie: possible,
                sang: possible,
                foetus: possible,
              },
            },
          ],
          [
            'haloperidol',
            { muscle: 'Raideur, tremblements', seins: 'Prolactine en hausse' },
            'Fièvre et raideur ensemble : syndrome malin, on arrête et on appelle.',
            {
              nom: 'Antipsychotique de 1re génération',
              noms: ['Halopéridol', 'Loxapine', 'Cyamémazine'],
              rares: neuroleptique,
            },
          ],
          [
            'risperidone',
            { muscle: 'Raideur, tremblements', seins: 'Prolactine en hausse' },
            'La 2e génération qui ressemble le plus à la 1re.',
            { rares: neuroleptique },
          ],
          [
            'atypique',
            { sang: 'Sucre et graisses' },
            'Glycémie et lipides : à doser avant, puis à suivre.',
            {
              nom: 'Olanzapine, quétiapine',
              noms: ['Olanzapine', 'Quétiapine'],
              rares: { ...neuroleptique, sang: possible, muscle: possible, seins: possible },
            },
          ],
          [
            'clozapine',
            {
              sang: 'Neutrophiles bas',
              ventre: 'Constipation grave',
              coeur: 'Myocardite',
            },
            'Fièvre ou mal de gorge : numération le jour même.',
            {
              rares: {
                tete: 'Elle peut faire convulser, vrai aussi. Cherche une autre zone.',
                bouche: 'Elle fait saliver, vrai aussi. Cherche une autre zone.',
                bronches: possible,
                foie: possible,
                vessie: possible,
                oeil: possible,
                muscle: possible,
                peau: possible,
                foetus: possible,
              },
            },
          ],
          [
            'valproate',
            { foie: 'Hépatite', foetus: 'Malformations' },
            'L’enfant exposé risque aussi un QI plus bas. Vomissements : bilan du foie.',
            {
              rares: {
                sang: 'Les plaquettes baissent, vrai aussi. Cherche une autre zone.',
                muscle: 'Il fait trembler, vrai aussi. Cherche une autre zone.',
                ventre: 'Pancréatite, vrai aussi. Cherche une autre zone.',
                genital: possible,
                peau: possible,
                bouche: possible,
                vessie: possible,
              },
            },
          ],
          [
            'carbamazepine',
            {
              peau: 'Éruption grave',
              foie: 'Enzymes accélérées',
              sang: 'Globules blancs bas',
            },
            'Inducteur enzymatique : pilule et anticoagulants perdent leur effet.',
            {
              rares: {
                oeil: 'Il voit double, vrai aussi. Cherche une autre zone.',
                coeur:
                  'Contre-indiquée si la conduction est bloquée, vrai aussi. Cherche une autre zone.',
                foetus: 'À éviter aussi pendant la grossesse. Cherche une autre zone.',
                bouche: possible,
                muscle: possible,
                genital: possible,
              },
            },
          ],
          [
            'lamotrigine',
            { peau: 'Éruption grave' },
            'On monte la dose très lentement, et moitié moins vite avec le valproate.',
            {
              rares: {
                sang: possible,
                foie: possible,
                coeur: possible,
                oeil: possible,
                muscle: possible,
              },
            },
          ],
          [
            'topiramate',
            {
              vessie: 'Calculs rénaux',
              oeil: 'Glaucome aigu',
              foetus: 'Malformations',
            },
            'Bien boire. Œil rouge et douloureux : on arrête.',
            {
              rares: {
                tete: 'Il fait chercher ses mots, vrai aussi. Cherche une autre zone.',
                sang: 'Acidose métabolique, vrai aussi. Cherche une autre zone.',
                foie: possible,
                peau: possible,
                muscle: possible,
                bouche: possible,
                genital: possible,
              },
            },
          ],
          [
            'levetiracetam',
            { tete: 'Irritabilité, tristesse' },
            'Il ne gêne pas la pilule. Dose à adapter au rein.',
            { rares: { sang: possible, muscle: possible, peau: possible, vessie: possible } },
          ],
        ],
      },
    ],
    // Ce qui arrive avec presque tous les médicaments.
    courants: { tete: possible, ventre: possible },
    morceaux: [
      // Le reflet : un garage de nuit, basse qui répond à la caisse et cloches en miroir.
      {
        id: 'table-reflet',
        key: 41,
        scale: [0, 2, 3, 5, 7, 8, 10],
        kick: 'x... ..x. ..x. ....',
        snare: '.... x... .... x..x',
        hat: '..x. .xx. ..x. x.x.',
        bass: { synth: 'triangle', pattern: '0..3 --.. 5.4- ..0.' },
        arp: 'bell',
        lead: 'pluck',
        bright: 4900,
        swing: 0.16,
        chords: [
          [5, 3, 0, 4],
          [2, 6, 5, 3],
        ],
        melodies: [
          '..4. 2.0. 4--- 2... ..5. 4.2. 6--- ....',
          '7--- ..6. 4.2. 4... 5--- ..4. 2.0. 2---',
          '0.2. 4... 6.4. 7--- ..5. 4.2. 3.1. 0---',
        ],
      },
      // Le dédale : un psytrance souple, la basse court entre les temps et la mélodie revient sur ses pas.
      {
        id: 'table-dedale',
        key: 40,
        scale: [0, 1, 4, 5, 7, 8, 10],
        kick: 'x... x... x... x...',
        snare: '.... x... .... x.x.',
        hat: '.x.x ..x. .x.x .xx.',
        bass: { synth: 'square', pattern: '.000 .000 .333 .110' },
        arp: 'pluck',
        lead: 'triangle',
        bright: 5400,
        chords: [
          [0, 1, 3, 0],
          [5, 3, 1, 4],
        ],
        melodies: [
          '0.1. 2.1. 0... 4... 5.4. 2.1. 0--- ....',
          '4..5 ..7. 5.4. 2... 4..5 ..4. 2.1. 1---',
          '7.5. 4.5. 7--- 8... 7.5. 4.2. 1.2. 0---',
        ],
      },
    ],
  };
}
