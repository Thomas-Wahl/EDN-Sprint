'use strict';

// La table de mixage, famille « Drogues et addictions » (items 75 à 78, objectif 337-04). Même format que
// table-psy.js. Le bilan : les quatre signes qui orientent devant un coma ou une agitation, pendant l’effet, puis à
// l’envers pendant le manque. « mention » : ce qui change tout pour un même produit (en manque, injectée).
{
  formules.Crack = formules.Cocaïne;
  formules.Tabac = formules.Nicotine;
  const mesures = {
    pupilles: {
      nom: 'Pupilles',
      symbole: `<svg viewBox="0 0 24 24"><path d="${organes.oeil}"/></svg>`,
      voie: 'lead',
      pronom: 'elles',
      mots: ['larges', 'serrées'],
    },
    pouls: { nom: 'Pouls', symbole: '♥', voie: 'drums' },
    temp: { nom: 'Température', symbole: '°C', voie: 'pad', pronom: 'elle' },
    souffle: { nom: 'Respiration', symbole: 'FR', voie: 'bass', pronom: 'elle' },
  };
  const zones = {
    tete: ['Tête', 150, 33, -1, 22],
    oeil: ['Œil', 177, 76, 1, 66],
    nez: ['Nez', 122, 84, -1, 70],
    bouche: ['Bouche', 150, 118, -1, 116],
    bronches: ['Poumons', 116, 184, -1, 168],
    coeur: ['Cœur', 184, 188, 1, 180],
    peau: ['Peau', 238, 236, 1, 230],
    foie: ['Foie', 126, 234, -1, 222],
    ventre: ['Ventre', 172, 254, 1, 278],
    sang: ['Prise de sang', 63, 242, -1, 268],
    foetus: ['Grossesse', 140, 288, -1, 314],
    vessie: ['Vessie', 114, 328, -1, 358],
    nerfs: ['Nerfs et moelle', 174, 326, 1, 328],
    muscle: ['Muscles', 184, 376, 1, 376],
  };
  const MONTE = 1,
    BAISSE = -1,
    possible = 'Possible aussi, mais ce n’est pas l’effet à trouver ici.',
    peu = 'Possible aussi, mais cherche l’effet principal.';

  contenus.addictions = {
    matiere: 'psy',
    titre: 'Drogues et addictions',
    cardiaque: true,
    classes: {
      opioide: ['Opioïde', 'un opioïde', 'Héroïne', 'Morphine', 'Fentanyl', 'Méthadone'],
      manqueOpioide: ['Manque d’opioïde', 'en manque', 'Héroïne', 'Morphine'],
      naloxone: ['Naloxone', 'l’antidote des opioïdes', 'Naloxone'],
      cocaine: ['Cocaïne', 'un psychostimulant', 'Cocaïne', 'Crack'],
      amphetamine: ['Amphétamine', 'un psychostimulant', 'MDMA', 'Métamphétamine', 'Amphétamine'],
      cathinone: ['Cathinone', 'un psychostimulant', '3‑MMC', 'Méphédrone'],
      nicotine: ['Tabac', 'un psychostimulant', 'Tabac'],
      cannabis: ['Cannabis', 'un cannabinoïde', 'Cannabis'],
      synthese: [
        'Cannabinoïde de synthèse',
        'un agoniste complet du récepteur CB1',
        'Cannabinoïde de synthèse',
      ],
      psychedelique: ['Psychédélique', 'un psychédélique', 'LSD', 'Psilocybine', 'Mescaline'],
      dissociatif: ['Dissociatif', 'un dissociatif', 'Kétamine', 'Phencyclidine'],
      ketamine: ['Kétamine', 'un dissociatif', 'Kétamine'],
      protoxyde: ['Protoxyde d’azote', 'un dissociatif', 'Protoxyde d’azote'],
      ghb: ['GHB, GBL', 'un sédatif GABAergique', 'GHB', 'GBL'],
      bzd: ['Benzodiazépine ou apparenté', 'un sédatif GABAergique', 'Alprazolam', 'Zolpidem'],
      alcool: ['Alcool', 'un sédatif GABAergique', 'Alcool'],
      manqueAlcool: ['Manque d’alcool', 'en manque', 'Alcool'],
      poppers: ['Poppers', 'des nitrites volatils', 'Poppers'],
      heroine: ['Héroïne', 'un opioïde', 'Héroïne'],
      methadone: ['Méthadone', 'un traitement de substitution', 'Méthadone'],
      mdma: ['MDMA', 'une amphétamine', 'MDMA'],
      meth: ['Métamphétamine', 'une amphétamine', 'Métamphétamine'],
      varenicline: ['Varénicline', 'un agoniste partiel nicotinique', 'Varénicline'],
      bupropion: ['Bupropion', 'un inhibiteur de la recapture', 'Bupropion'],
      acamprosate: ['Acamprosate', 'une aide à l’abstinence', 'Acamprosate'],
      disulfirame: ['Disulfirame', 'une aide à l’abstinence', 'Disulfirame'],
    },
    niveaux: [
      {
        cle: 'edn-sprint-mini-table-addictions',
        nom: 'Les signes',
        quoi: 'Règle ce que chaque produit fait au corps',
        question: 'qu’est-ce qui monte, qu’est-ce qui baisse ?',
        depart:
          'Pousse un curseur si le produit fait monter, tire-le s’il fait baisser. Pour les pupilles : larges ou serrées. Un voyant par réglage, avant le drop.',
        tempos: [112, 117, 122, 127],
        cibles: mesures,
        cartes: [
          [
            'opioide',
            { pupilles: BAISSE, souffle: BAISSE, pouls: BAISSE },
            'Coma, pupilles serrées, souffle lent : on ventile, puis naloxone.',
            { rares: { temp: [BAISSE, peu] } },
          ],
          [
            'manqueOpioide',
            { pupilles: MONTE, pouls: MONTE },
            'Tout l’inverse de l’effet. Très pénible, mais ce manque ne tue pas.',
            {
              mention: 'en manque',
              rares: { temp: [MONTE, peu], souffle: [MONTE, peu] },
            },
          ],
          [
            'naloxone',
            { souffle: MONTE, pupilles: MONTE },
            'Elle dure moins longtemps que l’opioïde : on surveille, on en redonne.',
            {
              mention: 'après l’héroïne',
              rares: { pouls: [MONTE, peu], temp: [MONTE, peu] },
            },
          ],
          [
            'cocaine',
            { pupilles: MONTE, pouls: MONTE, temp: MONTE },
            'D’abord une benzodiazépine. Pas de bêtabloquant.',
            { rares: { souffle: [MONTE, peu] } },
          ],
          [
            'amphetamine',
            { pupilles: MONTE, pouls: MONTE, temp: MONTE },
            'Au‑delà de 40 °C, la vie est en jeu : refroidir tout de suite.',
            { rares: { souffle: [MONTE, peu] } },
          ],
          [
            'cathinone',
            { pupilles: MONTE, pouls: MONTE, temp: MONTE },
            'Les mêmes signes qu’une amphétamine. Envie d’en reprendre toute la nuit.',
            { rares: { souffle: [MONTE, peu] } },
          ],
          [
            'nicotine',
            { pouls: MONTE },
            'La nicotine accélère le cœur, la fumée bouche les artères.',
            {
              rares: { pupilles: [0, peu], temp: [0, peu], souffle: [MONTE, peu] },
            },
          ],
          [
            'cannabis',
            { pouls: MONTE },
            'Yeux rouges, bouche sèche, grande faim.',
            { rares: { pupilles: [0, 'Les yeux sont surtout rouges.'], temp: [BAISSE, peu] } },
          ],
          [
            'psychedelique',
            { pupilles: MONTE, pouls: MONTE, temp: MONTE },
            'Un lieu calme et une voix rassurante suffisent souvent.',
            { rares: { souffle: [MONTE, peu] } },
          ],
          [
            'dissociatif',
            { pouls: MONTE },
            'La tension monte aussi, et les yeux battent : nystagmus.',
            {
              rares: {
                pupilles: [MONTE, peu],
                temp: [MONTE, 'Seulement à forte dose. Cherche l’effet principal.'],
                souffle: [0, 'Seulement à forte dose. Cherche l’effet principal.'],
              },
            },
          ],
          [
            'ghb',
            { souffle: BAISSE, pouls: BAISSE, temp: BAISSE },
            'Coma soudain, réveil brutal. Pas d’antidote : on protège le souffle.',
            { rares: { pupilles: [0, 'Elles varient. Cherche les autres signes.'] } },
          ],
          [
            'bzd',
            { souffle: BAISSE },
            'Seule, elle tue rarement. Avec l’alcool ou un opioïde, si.',
            {
              rares: { pupilles: [0, peu], pouls: [BAISSE, peu], temp: [BAISSE, peu] },
            },
          ],
          [
            'alcool',
            { souffle: BAISSE, temp: BAISSE },
            'Coma ivre : toujours doser le sucre, chercher un choc à la tête.',
            {
              mention: 'en excès',
              rares: { pupilles: [0, peu], pouls: [0, peu] },
            },
          ],
          [
            'manqueAlcool',
            { pouls: MONTE, temp: MONTE },
            'Tremblements et sueurs, puis convulsions : ce manque peut tuer.',
            {
              mention: 'en manque',
              rares: { pupilles: [MONTE, peu], souffle: [MONTE, peu] },
            },
          ],
          [
            'poppers',
            { pouls: MONTE },
            'Les vaisseaux s’ouvrent, la tension chute, le cœur s’accélère.',
            { rares: { pupilles: [MONTE, peu], temp: [0, peu], souffle: [0, peu] } },
          ],
        ],
      },
      {
        cle: 'edn-sprint-mini-table-addictions-2',
        nom: 'Le corps',
        quoi: 'Touche le corps là où chaque produit fait des dégâts',
        question: 'où fait-il des dégâts ?',
        depart:
          'Touche la zone de chaque complication à connaître. Un voyant sur la boîte par réponse à trouver, avant le drop.',
        tempos: [122, 127, 132, 137],
        cibles: zones,
        cartes: [
          [
            'cocaine',
            { nez: 'Cloison percée', coeur: 'Infarctus', tete: 'AVC, convulsions' },
            'Douleur dans la poitrine après une prise : ECG, même à 20 ans.',
            {
              noms: ['Cocaïne'],
              rares: {
                bronches: 'Oui, si elle est fumée : le crack. Cherche une autre zone.',
                foetus: 'Risque d’hématome et de petit poids, vrai aussi. Cherche une autre zone.',
                muscle: possible,
                peau: possible,
              },
            },
          ],
          [
            'heroine',
            {
              foie: 'Hépatites B et C',
              sang: 'VIH',
              coeur: 'Endocardite',
              peau: 'Abcès',
            },
            'Une seringue neuve à chaque fois évite presque tout cela.',
            {
              mention: 'injectée',
              rares: {
                bronches:
                  'Elle freine la respiration, vrai aussi. Cherche ce que l’aiguille apporte.',
                ventre: 'Elle constipe, vrai aussi. Cherche ce que l’aiguille apporte.',
                tete: 'Dépendance, vrai aussi. Cherche ce que l’aiguille apporte.',
                foetus: possible,
                oeil: possible,
              },
            },
          ],
          [
            'methadone',
            { coeur: 'QT allongé', bronches: 'Respiration freinée' },
            'Une seule dose peut tuer un enfant : à garder sous clé.',
            {
              rares: {
                ventre: 'Constipation, vrai aussi. Cherche une autre zone.',
                foetus: 'Manque du nouveau‑né, vrai aussi. Cherche une autre zone.',
                peau: 'Elle fait transpirer, vrai aussi. Cherche une autre zone.',
                bouche: possible,
              },
            },
          ],
          [
            'mdma',
            { foie: 'Hépatite grave', sang: 'Sodium bas', muscle: 'Muscles détruits' },
            'Chaleur, danse et eau à volonté : les trois pièges d’une nuit.',
            {
              rares: {
                coeur: 'Il s’emballe, vrai aussi. Cherche une autre zone.',
                bouche: 'Mâchoires serrées, vrai aussi. Cherche une autre zone.',
                tete: 'Humeur au plus bas ensuite, vrai aussi. Cherche une autre zone.',
              },
            },
          ],
          [
            'meth',
            { bouche: 'Dents détruites', tete: 'Idées de persécution', coeur: 'Infarctus' },
            'Il maigrit, ne dort plus et se croit suivi.',
            {
              rares: {
                peau: 'Il se gratte jusqu’au sang, vrai aussi. Cherche une autre zone.',
                muscle: possible,
                foetus: possible,
                foie: possible,
              },
            },
          ],
          [
            'cannabis',
            {
              tete: 'Psychose, mémoire',
              bronches: 'Bronchite',
              ventre: 'Vomissements',
              foetus: 'Petit poids',
            },
            'Plus on commence jeune, plus le risque de psychose est grand.',
            {
              rares: {
                coeur: 'Il bat vite, vrai aussi. Cherche une autre zone.',
                oeil: 'Yeux rouges : un signe, pas un dégât.',
                bouche: possible,
              },
            },
          ],
          [
            'synthese',
            { tete: 'Convulsions', coeur: 'Infarctus' },
            'Souvent vapoté, et bien plus fort que le cannabis.',
            {
              rares: {
                vessie: 'Les reins peuvent lâcher, vrai aussi. Cherche une autre zone.',
                ventre: possible,
                bronches: possible,
              },
            },
          ],
          [
            'psychedelique',
            { tete: 'Angoisse, flash‑back' },
            'Presque pas de dépendance ; le danger, c’est l’accident.',
            {
              rares: {
                oeil: 'Pupilles larges : un signe, pas un dégât.',
                coeur: possible,
                ventre: possible,
              },
            },
          ],
          [
            'ketamine',
            { vessie: 'Cystite', tete: 'Mémoire, dépendance' },
            'Il urine sans arrêt : penser à demander la kétamine.',
            {
              rares: {
                foie: 'Voies biliaires abîmées, vrai aussi. Cherche une autre zone.',
                coeur: possible,
                nez: possible,
                ventre: possible,
              },
            },
          ],
          [
            'protoxyde',
            { nerfs: 'Moelle abîmée', sang: 'Caillots' },
            'Fourmis dans les pieds : IRM et homocystéine, car la B12 peut sembler normale.',
            {
              rares: {
                peau: 'Brûlures par le froid, vrai aussi. Cherche une autre zone.',
                bouche: 'Brûlures par le froid, vrai aussi. Cherche une autre zone.',
                bronches: 'Asphyxie ou embolie, vrai aussi. Cherche une autre zone.',
                tete: 'Vertiges et mémoire, vrai aussi. Cherche une autre zone.',
                coeur: possible,
                muscle: possible,
              },
            },
          ],
          [
            'alcool',
            {
              foie: 'Cirrhose',
              tete: 'Wernicke, démence',
              nerfs: 'Nerfs des jambes',
              foetus: 'Cerveau du fœtus',
            },
            'Enceinte : aucun verre, à aucun moment.',
            {
              mention: 'chaque jour',
              rares: {
                ventre: 'Pancréatite, vrai aussi. Cherche une autre zone.',
                bouche: 'Cancers de la gorge, vrai aussi. Cherche une autre zone.',
                coeur: 'Tension et cœur dilaté, vrai aussi. Cherche une autre zone.',
                sang: 'Gros globules rouges, vrai aussi. Cherche une autre zone.',
                peau: possible,
                muscle: possible,
              },
            },
          ],
          [
            'nicotine',
            {
              bronches: 'Cancer, BPCO',
              coeur: 'Infarctus, artères',
              vessie: 'Cancer de la vessie',
              foetus: 'Petit poids',
            },
            'Première cause de mort évitable. Arrêter rapporte à tout âge.',
            {
              rares: {
                bouche: 'Cancers de la gorge, vrai aussi. Cherche une autre zone.',
                tete: 'AVC, vrai aussi. Cherche une autre zone.',
                ventre: 'Cancer du pancréas, vrai aussi. Cherche une autre zone.',
                oeil: possible,
                peau: possible,
                foie: possible,
                sang: possible,
              },
            },
          ],
          [
            'poppers',
            { sang: 'Méthémoglobine', oeil: 'Rétine abîmée' },
            'Jamais avec du sildénafil. Lèvres bleues : bleu de méthylène.',
            {
              rares: {
                coeur: 'La tension chute, vrai aussi. Cherche une autre zone.',
                peau: 'Brûlures autour du nez, vrai aussi. Cherche une autre zone.',
                nez: 'Brûlures autour du nez, vrai aussi. Cherche une autre zone.',
                tete: possible,
                bronches: possible,
              },
            },
          ],
          [
            'varenicline',
            { ventre: 'Nausées', tete: 'Rêves étranges' },
            'Prise en mangeant, elle passe mieux. 12 semaines.',
            { rares: { bouche: possible, coeur: possible, peau: possible } },
          ],
          [
            'bupropion',
            { tete: 'Convulsions, insomnie' },
            'Interdit en cas d’épilepsie, d’anorexie ou de sevrage d’alcool.',
            {
              rares: {
                bouche: 'Bouche sèche, vrai aussi. Cherche une autre zone.',
                coeur: 'La tension peut monter, vrai aussi. Cherche une autre zone.',
                peau: possible,
                ventre: possible,
              },
            },
          ],
          [
            'acamprosate',
            { ventre: 'Diarrhée' },
            'Interdit si les reins fonctionnent mal. Un an.',
            { rares: { peau: possible, foetus: possible } },
          ],
          [
            'disulfirame',
            { foie: 'Hépatite', nerfs: 'Nerfs abîmés', coeur: 'Danger avec l’alcool' },
            'Aucun alcool, jusqu’à deux semaines après l’arrêt.',
            {
              rares: {
                peau: 'Rougeur avec l’alcool, vrai aussi. Cherche une autre zone.',
                ventre: 'Nausées avec l’alcool, vrai aussi. Cherche une autre zone.',
                tete: possible,
                bouche: possible,
              },
            },
          ],
        ],
      },
    ],
    courants: {},
    morceaux: [
      // Le vertige : une basse qui tourne en rond, la caisse toujours un peu en avance.
      {
        id: 'table-vertige',
        key: 43,
        scale: [0, 1, 3, 5, 7, 9, 10],
        kick: 'x..x .... x... ..x.',
        snare: '.... x... ...x x...',
        hat: 'x.x. xx.. x.x. xx.x',
        bass: { synth: 'pluck', pattern: '0..1 ..0. 3..2 ..1.' },
        arp: 'bell',
        lead: 'saw',
        bright: 4600,
        swing: 0.12,
        chords: [
          [0, 3, 1, 4],
          [5, 4, 3, 0],
        ],
        melodies: [
          '0..2 ..4. 3..1 .... 2..4 ..5. 4--- ....',
          '7... 5.4. 5... 3.2. 4... 3.1. 0--- ....',
          '..2. 4.5. 7--- 5... ..4. 3.1. 2.1. 0---',
        ],
      },
      // Le sous‑sol : un hard techno sourd, une seule note qui cogne et des éclats très haut.
      {
        id: 'table-sous-sol',
        key: 36,
        scale: [0, 2, 3, 5, 7, 8, 10],
        kick: 'x... x... x... x..x',
        snare: '.... ..x. .... ..x.',
        hat: '..x. ..x. ..xx ..x.',
        bass: { synth: 'reese', pattern: '0.0. 00.0 0.0. 3.1.' },
        arp: 'supersaw',
        lead: 'square',
        bright: 5700,
        gate: true,
        chords: [
          [0, 5, 0, 6],
          [3, 0, 5, 6],
        ],
        melodies: [
          '7... ..9. 7--- .... 5... ..7. 4--- ....',
          '..7. 9.7. 5... 4... ..5. 7.5. 4.2. 0---',
          '0.0. 7... 0.0. 5... 0.0. 4... 2.1. 0---',
        ],
      },
    ],
  };
}
