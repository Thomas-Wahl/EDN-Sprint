'use strict';

// La table de mixage, famille « Tension et cœur » (objectifs 330-02 à 330-05).
{
  // Le bilan : les quatre pistes, toujours les mêmes. « voie » : la piste du morceau que le curseur ouvre.
  const mesures = {
    k: { nom: 'Potassium', symbole: 'K<sup>+</sup>', voie: 'bass' },
    na: { nom: 'Sodium', symbole: 'Na<sup>+</sup>', voie: 'pad' },
    ca: { nom: 'Calcium', symbole: 'Ca<sup>2+</sup>', voie: 'lead' },
    pouls: { nom: 'Pouls', symbole: '♥', voie: 'drums' },
  };
  // Le corps : ses zones, toujours les mêmes : [nom, x, y, côté et hauteur de la légende] (dessins : corps.js).
  const zones = {
    tete: ['Tête', 150, 33, -1, 22],
    oreille: ['Oreille', 84, 86, -1, 74],
    visage: ['Visage', 194, 100, 1, 90],
    bouche: ['Bouche', 148, 126, -1, 126],
    bronches: ['Bronches', 150, 183, 1, 156],
    coeur: ['Cœur', 184, 216, 1, 222],
    seins: ['Seins', 116, 216, -1, 194],
    ventre: ['Ventre', 150, 258, -1, 246],
    main: ['Mains', 52, 272, -1, 298],
    peau: ['Peau', 238, 236, 1, 288],
    cheville: ['Chevilles', 118, 352, -1, 352],
    orteil: ['Gros orteil', 196, 388, 1, 386],
  };
  const MONTE = 1,
    BAISSE = -1,
    possible = 'Possible aussi, mais ce n’est pas l’effet à trouver ici.',
    commun = 'Vrai pour tous les bêtabloquants. Cherche ce qui est propre au sotalol.';

  contenus.tension = {
    matiere: 'cardio',
    // Une carte par classe : à chaque passage, un autre médicament de la classe est sur la boîte.
    classes: {
      anse: ['Diurétique de l’anse', 'un diurétique de l’anse', 'Furosémide', 'Bumétanide'],
      thiazidique: [
        'Thiazidique ou apparenté',
        'un thiazidique ou apparenté',
        'Hydrochlorothiazide',
        'Indapamide',
      ],
      aldosterone: [
        'Antagoniste minéralocorticoïde',
        'un antagoniste minéralocorticoïde',
        'Spironolactone',
        'Éplérénone',
        'Finérénone',
      ],
      enac: ['Inhibiteur du canal ENaC', 'un inhibiteur du canal ENaC', 'Amiloride'],
      selectif: [
        'Bêtabloquant cardiosélectif',
        'un bêtabloquant cardiosélectif',
        'Bisoprolol',
        'Métoprolol',
        'Nébivolol',
      ],
      nonselectif: [
        'Bêtabloquant non cardiosélectif',
        'un bêtabloquant non cardiosélectif',
        'Propranolol',
        'Carvédilol',
        'Labétalol',
        'Sotalol',
      ],
      iec: ['IEC', 'un IEC', 'Ramipril', 'Périndopril', 'Énalapril'],
      ara: ['ARA II', 'un ARA II', 'Valsartan', 'Candésartan', 'Losartan'],
      dihydro: [
        'Dihydropyridine',
        'une dihydropyridine',
        'Amlodipine',
        'Nifédipine',
        'Nicardipine',
        'Lercanidipine',
      ],
      nondihydro: [
        'Non-dihydropyridine',
        'un inhibiteur calcique non-dihydropyridine',
        'Vérapamil',
        'Diltiazem',
      ],
    },
    // Cartes : [classe, réglages à trouver, phrase à retenir, options]. Options : « noms », médicaments à montrer
    // si ce n’est pas toute la classe, avec le « nom » de la carte au bilan ; « aussi », deux zones pour un même
    // effet ; « rares », ce qui peut arriver sans être à trouver ici, ni juste ni faux.
    niveaux: [
      {
        cle: 'edn-sprint-mini-table-tension',
        nom: 'Le bilan',
        quoi: 'Règle ce que chaque médicament fait monter ou baisser',
        question: 'qu’est-ce qui monte, qu’est-ce qui baisse ?',
        depart:
          'Pousse un curseur si le médicament fait monter, tire-le s’il fait baisser. Un voyant sur la boîte par réglage à trouver, avant le drop.',
        tempos: [120, 124, 128, 132],
        cibles: mesures,
        cartes: [
          [
            'anse',
            { k: BAISSE, na: BAISSE, ca: BAISSE },
            'Tout baisse, même le calcium : il part dans les urines.',
          ],
          [
            'thiazidique',
            { k: BAISSE, na: BAISSE, ca: MONTE },
            'Le calcium monte, à l’inverse des diurétiques de l’anse.',
          ],
          [
            'aldosterone',
            { k: MONTE, na: BAISSE },
            'Épargneur de potassium : il le garde et perd du sodium.',
          ],
          [
            'enac',
            { k: MONTE, na: BAISSE },
            'Épargneur de potassium lui aussi, sans passer par l’aldostérone.',
          ],
          [
            'selectif',
            { pouls: BAISSE },
            'Il ralentit le cœur.',
            { rares: { k: [MONTE, 'Possible, mais peu marqué. Cherche l’effet principal.'] } },
          ],
          [
            'nonselectif',
            { pouls: BAISSE },
            'Il ralentit le cœur, comme les cardiosélectifs.',
            { rares: { k: [MONTE, 'Possible, mais peu marqué. Cherche l’effet principal.'] } },
          ],
          [
            'iec',
            { k: MONTE },
            'Moins d’aldostérone, donc plus de potassium.',
            { rares: { na: [BAISSE, 'Possible, mais rare. Cherche l’effet principal.'] } },
          ],
          [
            'ara',
            { k: MONTE },
            'Comme un IEC : moins d’aldostérone, donc plus de potassium.',
            { rares: { na: [BAISSE, 'Possible, mais rare. Cherche l’effet principal.'] } },
          ],
          [
            'dihydro',
            { pouls: MONTE },
            'Les artères s’ouvrent et le cœur accélère par réflexe, surtout avec les formes rapides.',
          ],
          [
            'nondihydro',
            { pouls: BAISSE },
            'Il freine le cœur : pas d’association avec un bêtabloquant.',
          ],
        ],
      },
      {
        cle: 'edn-sprint-mini-table-tension-2',
        nom: 'Le corps',
        quoi: 'Touche le corps là où chaque médicament peut se faire sentir',
        question: 'où peut-il se faire sentir ?',
        depart:
          'Touche la zone de chaque effet indésirable à connaître. Un voyant sur la boîte par effet à trouver, avant le drop.',
        tempos: [130, 134, 138, 142],
        cibles: zones,
        cartes: [
          [
            'anse',
            { oreille: 'Surdité', orteil: 'Goutte' },
            'L’oreille craint les fortes doses, et l’acide urique monte.',
            { rares: { peau: possible } },
          ],
          [
            'thiazidique',
            { peau: 'Photosensibilité', orteil: 'Goutte' },
            'Cancers de la peau avec l’hydrochlorothiazide.',
          ],
          [
            'aldosterone',
            { seins: 'Gynécomastie' },
            'L’éplérénone prend alors le relais.',
            { nom: 'Spironolactone', noms: ['Spironolactone'] },
          ],
          [
            'selectif',
            { bronches: 'Bronchospasme', main: 'Extrémités froides', tete: 'Cauchemars' },
            'Un effet de classe, cardiosélectif ou non. L’asthme est une contre-indication.',
            {
              nom: 'Bêtabloquant',
              est: 'un bêtabloquant',
              noms: ['Propranolol', 'Bisoprolol', 'Métoprolol', 'Nébivolol'],
            },
          ],
          [
            'nonselectif',
            { coeur: 'Torsades de pointes' },
            'Il allonge le QT : ECG et potassium à surveiller.',
            {
              nom: 'Sotalol',
              noms: ['Sotalol'],
              rares: { bronches: commun, main: commun, tete: commun },
            },
          ],
          [
            'iec',
            { bronches: 'Toux sèche', visage: 'Angio-œdème' },
            'La bradykinine s’accumule. Un sartan ne fait pas tousser.',
            { aussi: { bouche: 'visage' } },
          ],
          [
            'dihydro',
            { cheville: 'Chevilles gonflées', visage: 'Bouffées de chaleur', tete: 'Céphalées' },
            'Trois effets de la dilatation des artérioles.',
            { rares: { bouche: 'Gencives épaissies : possible, mais rare.', seins: possible } },
          ],
          [
            'nondihydro',
            { ventre: 'Constipation' },
            'L’intestin ralentit, comme le cœur.',
            {
              nom: 'Vérapamil',
              noms: ['Vérapamil'],
              rares: { cheville: possible, visage: possible, bouche: possible, seins: possible },
            },
          ],
        ],
      },
    ],
    // Ce qui arrive avec presque tous les médicaments.
    courants: {
      tete: possible,
      ventre: possible,
      coeur: 'Le cœur et le potassium se règlent dans Le bilan. Cherche une autre zone.',
    },
    // Deux morceaux propres à ce jeu.
    morceaux: [
      // House filtrée, à la pulsation d’un cœur au repos : la caisse à chaque temps, un contretemps qui la suit.
      {
        id: 'table-sinusal',
        key: 45,
        scale: [0, 2, 3, 5, 7, 9, 10],
        chords: [
          [0, 3, 6, 3],
          [5, 6, 0, 0],
        ],
        kick: 'x... x..x x... x...',
        snare: '.... x... .... x...',
        hat: '..x. ..x. ..x. .xx.',
        bass: { synth: 'square', pattern: '0..0 ..4. .0.. 2.4.' },
        arp: 'pluck',
        lead: 'saw',
        bright: 5600,
        swing: 0.14,
        stabs: true,
        melodies: [
          '4..2 ..0. 2--- .... 4..6 ..4. 2-0- ....',
          '..0. 2.4. 6--- 4... ..4. 2.0. 2--- ....',
          '7--- 6.4. ..2. 4--- 7--- 6.4. 2.0. 0---',
        ],
      },
      // Two-step : la caisse saute un temps, comme un cœur qui trébuche.
      {
        id: 'table-galop',
        key: 41,
        scale: [0, 2, 3, 5, 7, 8, 10],
        chords: [
          [0, 5, 2, 6],
          [3, 5, 6, 0],
        ],
        kick: 'x... .... ..x. ....',
        snare: '.... x... .... x..x',
        hat: 'x.x. ..xx x.x. ..x.',
        bass: { synth: 'sub', pattern: '0--. ..0. ..4- 2.0.' },
        arp: 'bell',
        lead: 'square',
        bright: 5200,
        swing: 0.24,
        pianoChords: true,
        melodies: [
          '..4. ..4. 2..0 .... ..4. ..6. 7--- 4---',
          '7..6 ..4. ..2. 4--- 7..6 ..4. 2..0 ....',
          '0..2 ..4. 6--- ..4. 0..2 ..4. 2--- 0---',
        ],
      },
    ],
  };
}
