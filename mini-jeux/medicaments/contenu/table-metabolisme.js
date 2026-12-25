'use strict';

// La table de mixage, famille « Métabolisme » (objectifs 330-13 à 330-15). Même format que table-tension.js ;
// « pronom » d’une mesure : « elle monte ». Sens 0 dans « rares » : la mesure peut aller dans les deux sens.
{
  const mesures = {
    ldl: { nom: 'LDL', symbole: 'LDL', voie: 'bass' },
    tg: { nom: 'Triglycérides', symbole: 'TG', voie: 'pad', pronom: 'ils' },
    gly: { nom: 'Glycémie', symbole: 'Glu', voie: 'lead', pronom: 'elle' },
    poids: { nom: 'Poids', symbole: 'kg', voie: 'drums' },
  };
  const zones = {
    tete: ['Tête', 150, 33, -1, 22],
    foie: ['Foie', 124, 214, -1, 200],
    estomac: ['Estomac', 176, 216, 1, 196],
    vesicule: ['Vésicule biliaire', 122, 254, -1, 284],
    pancreas: ['Pancréas', 174, 256, 1, 272],
    ventre: ['Intestin', 148, 291, 1, 312],
    genital: ['Organes génitaux', 149, 331, -1, 338],
    muscle: ['Muscles', 183, 356, 1, 368],
    sang: ['Prise de sang', 63, 242, -1, 242],
    peau: ['Peau', 238, 236, 1, 234],
  };
  const MONTE = 1,
    BAISSE = -1,
    possible = 'Possible aussi, mais ce n’est pas l’effet à trouver ici.',
    peu = 'Un peu, mais ce n’est pas son but. Cherche l’effet principal.',
    bilan = 'C’est dans Le bilan. Cherche une autre zone.';

  contenus.metabolisme = {
    matiere: 'endo',
    classes: {
      statine: [
        'Statine',
        'une statine',
        'Atorvastatine',
        'Rosuvastatine',
        'Simvastatine',
        'Pravastatine',
      ],
      ezetimibe: ['Ézétimibe', 'un inhibiteur de l’absorption du cholestérol', 'Ézétimibe'],
      fibrate: ['Fibrate', 'un fibrate', 'Fénofibrate', 'Gemfibrozil'],
      antipcsk9: ['Anti‑PCSK9', 'un anticorps anti‑PCSK9', 'Évolocumab', 'Alirocumab'],
      metformine: ['Metformine', 'un biguanide', 'Metformine'],
      sulfamide: [
        'Sulfamide hypoglycémiant',
        'un sulfamide hypoglycémiant',
        'Gliclazide',
        'Glimépiride',
        'Glibenclamide',
      ],
      glinide: ['Glinide', 'un glinide', 'Répaglinide'],
      gliptine: ['Gliptine', 'un inhibiteur de la DPP‑4', 'Sitagliptine', 'Vildagliptine'],
      aglp1: [
        'Agoniste du GLP‑1',
        'un agoniste du GLP‑1',
        'Sémaglutide',
        'Dulaglutide',
        'Tirzépatide',
      ],
      gliflozine: ['Gliflozine', 'un inhibiteur de SGLT2', 'Dapagliflozine', 'Empagliflozine'],
      insuline: [
        'Insuline',
        'un analogue de l’insuline',
        'Insuline glargine',
        'Insuline asparte',
        'Insuline lispro',
        'Insuline dégludec',
        'Insuline glulisine',
      ],
    },
    niveaux: [
      {
        cle: 'edn-sprint-mini-table-metabolisme',
        nom: 'Le bilan',
        quoi: 'Règle ce que chaque médicament fait monter ou baisser',
        question: 'qu’est-ce qui monte, qu’est-ce qui baisse ?',
        depart:
          'Pousse un curseur si le médicament fait monter, tire-le s’il fait baisser. Un voyant sur la boîte par réglage à trouver, avant le drop.',
        tempos: [118, 122, 126, 130],
        cibles: mesures,
        cartes: [
          [
            'statine',
            { ldl: BAISSE, gly: MONTE },
            'La glycémie monte à peine : ce n’est pas une raison d’arrêter.',
            { rares: { tg: [BAISSE, 'Vrai aussi, mais bien moins que le LDL.'] } },
          ],
          [
            'ezetimibe',
            { ldl: BAISSE },
            'Environ 20 % de moins, en plus de la statine.',
            { rares: { tg: [BAISSE, peu] } },
          ],
          [
            'fibrate',
            { tg: BAISSE },
            'Environ la moitié en moins. Le LDL, lui, bouge peu.',
            { rares: { ldl: [0, peu] } },
          ],
          [
            'antipcsk9',
            { ldl: BAISSE },
            'Plus de moitié en moins : les plus puissants sur le LDL.',
            { rares: { tg: [BAISSE, peu] } },
          ],
          [
            'metformine',
            { gly: BAISSE },
            'Le poids reste stable, et seule elle ne donne pas d’hypoglycémie.',
            { rares: { poids: [BAISSE, peu], tg: [BAISSE, peu], ldl: [BAISSE, peu] } },
          ],
          [
            'sulfamide',
            { gly: BAISSE, poids: MONTE },
            'Plus d’insuline : le glucose est stocké, et le poids monte.',
            { rares: { tg: [BAISSE, peu] } },
          ],
          [
            'glinide',
            { gly: BAISSE, poids: MONTE },
            'Comme un sulfamide, en plus court.',
            { rares: { tg: [BAISSE, peu] } },
          ],
          [
            'gliptine',
            { gly: BAISSE },
            'Neutre sur le poids, à la différence des agonistes du GLP‑1.',
            { rares: { tg: [BAISSE, peu], ldl: [BAISSE, peu] } },
          ],
          [
            'aglp1',
            { gly: BAISSE, poids: BAISSE },
            'La classe qui fait perdre le plus de poids.',
            { rares: { tg: [BAISSE, peu], ldl: [BAISSE, peu] } },
          ],
          [
            'gliflozine',
            { gly: BAISSE, poids: BAISSE },
            'Du sucre part dans les urines : autant de calories perdues.',
            { rares: { ldl: [MONTE, peu], tg: [BAISSE, peu] } },
          ],
          [
            'insuline',
            { gly: BAISSE, poids: MONTE },
            'La plus puissante sur la glycémie, et celle qui fait prendre le plus de poids.',
            { rares: { tg: [BAISSE, peu] } },
          ],
        ],
      },
      {
        cle: 'edn-sprint-mini-table-metabolisme-2',
        nom: 'Le corps',
        quoi: 'Touche le corps là où chaque médicament peut se faire sentir',
        question: 'où peut-il se faire sentir ?',
        depart:
          'Touche la zone de chaque effet indésirable à connaître. Un voyant sur la boîte par effet à trouver, avant le drop.',
        tempos: [128, 132, 136, 140],
        cibles: zones,
        cartes: [
          [
            'statine',
            { muscle: 'Douleurs musculaires', foie: 'Cytolyse' },
            'Muscles douloureux : doser les CPK. Au‑dessus de 5 fois la normale, on arrête.',
            { rares: { sang: `La glycémie monte un peu. ${bilan}`, pancreas: possible } },
          ],
          [
            'fibrate',
            {
              vesicule: 'Calculs biliaires',
              muscle: 'Douleurs musculaires',
              foie: 'Cytolyse',
            },
            'Avec une statine, le risque pour les muscles augmente encore.',
            {
              rares: {
                sang: 'La créatinine peut monter, vrai aussi. Cherche une autre zone.',
                peau: 'Il craint le soleil, vrai aussi. Cherche une autre zone.',
                pancreas: possible,
              },
            },
          ],
          [
            'metformine',
            { ventre: 'Diarrhée', sang: 'Acidose lactique' },
            'Pendant le repas, moins de diarrhée. Au long cours, la vitamine B12 peut manquer.',
            { aussi: { estomac: 'ventre' } },
          ],
          [
            'sulfamide',
            { tete: 'Hypoglycémie' },
            'Tremblements, sueurs, puis confusion : 15 g de sucre tout de suite.',
            {
              nom: 'Insulinosécréteur',
              est: 'un insulinosécréteur',
              noms: ['Gliclazide', 'Glimépiride', 'Glibenclamide', 'Répaglinide'],
              aussi: { sang: 'tete' },
              rares: { foie: possible, peau: possible },
            },
          ],
          [
            'gliptine',
            { pancreas: 'Pancréatite', peau: 'Pemphigoïde bulleuse' },
            'Deux effets rares, mais graves : on arrête dès qu’on y pense.',
            {
              rares: {
                foie: 'Avec la vildagliptine, vrai aussi. Cherche les effets de toute la classe.',
                sang: possible,
                muscle: possible,
              },
            },
          ],
          [
            'aglp1',
            {
              estomac: 'Nausées, diarrhée',
              vesicule: 'Calculs biliaires',
              pancreas: 'Pancréatite',
            },
            'La dose monte par paliers, pour limiter les nausées.',
            { aussi: { ventre: 'estomac' }, rares: { sang: possible, peau: possible } },
          ],
          [
            'gliflozine',
            { genital: 'Mycoses', sang: 'Acidocétose' },
            'Acidocétose sans grosse hyperglycémie : au moindre doute, doser les cétones.',
            { rares: { peau: possible, muscle: possible, pancreas: possible } },
          ],
          [
            'insuline',
            { tete: 'Hypoglycémie', peau: 'Boules sous la peau' },
            'Changer d’endroit à chaque injection évite ces lipodystrophies.',
            { aussi: { sang: 'tete' }, rares: { muscle: possible } },
          ],
        ],
      },
    ],
    // Ce qui arrive avec presque tous les médicaments.
    courants: { tete: possible, ventre: possible, estomac: possible },
    morceaux: [
      // La mécanique : une house vive, basse en balancier et accords qui se posent comme sur un plateau.
      {
        id: 'table-plateau',
        key: 46,
        scale: [0, 2, 4, 5, 7, 9, 10],
        kick: 'x... x... x... x..x',
        snare: '.... x..x .... x...',
        hat: '.xx. x.x. .xx. x.xx',
        bass: { synth: 'saw', pattern: '0... 0.2. ..4. 2..0' },
        arp: 'bell',
        lead: 'square',
        bright: 5300,
        swing: 0.11,
        pianoChords: true,
        chords: [
          [0, 4, 3, 0],
          [5, 3, 4, 6],
        ],
        melodies: [
          '2..4 ..5. 4--- .... 2..4 ..6. 5-4- 2...',
          '..7. 6.5. 4... 2.4. ..5. 4.2. 0--- ....',
          '4--- 5.6. ..7. 9--- 7--- 5.4. 2.4. 0---',
        ],
      },
      // Le pic : un breakbeat qui grimpe et retombe, comme une glycémie après un repas.
      {
        id: 'table-pic',
        key: 38,
        scale: [0, 2, 3, 5, 7, 9, 10],
        kick: 'x.x. .... ..x. .x..',
        snare: '.... x..x .x.. x...',
        hat: 'x.x. x.x. xxx. x.x.',
        bass: { synth: 'square', pattern: '0..0 --3. ..5. 4-2-' },
        arp: 'pluck',
        lead: 'saw',
        bright: 5500,
        stabs: true,
        chords: [
          [0, 2, 3, 6],
          [5, 3, 0, 4],
        ],
        melodies: [
          '0.2. 4.5. 7--- 5.4. ..2. 4.2. 0--- ....',
          '7..5 ..4. 5-4- 2... 7..9 ..7. 5-4- ....',
          '4.4. ..2. 5--- 4--- 2.2. ..0. 4--- 2---',
        ],
      },
    ],
  };
}
