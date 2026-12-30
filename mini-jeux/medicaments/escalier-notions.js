'use strict';

// Les quatre niveaux de « L’escalier » : les patients, ce qu’il faut retenir, la musique.
// signes : trois jeux de valeurs, du plus franc au plus proche du critère ; [a, b] = au hasard entre les deux.
// La bonne marche n’est jamais écrite ici : « attendu » ne sert qu’aux contrôles, qui la comparent au moteur
// (escalier.js). Sources et oublis volontaires : contenu-escalier-souffle.md.

// ---------- 1. L’escalier de l’asthme ----------
const ASTHME_ESCALIER = [
  {
    id: 'leger',
    nom: 'Gêne rare, nuits calmes',
    attendu: [1, 2],
    signes: [
      { gene: 1, reveils: 0, vems: [94, 104] },
      { gene: 2, reveils: 0, vems: [88, 96] },
      { gene: [2, 3], reveils: 0, vems: [82, 88] },
    ],
    retenir:
      'Même léger, l’asthme se soigne avec un corticoïde inhalé à petite dose, jamais avec un bêta‑2 seul.',
    phrase: 'même léger, un asthme a besoin d’un corticoïde inhalé, à petite dose.',
  },
  {
    id: 'seul',
    nom: 'Un bêta‑2 de courte durée, seul',
    attendu: [1, 2],
    depuis: 'Rien d’autre depuis 2 ans',
    deja: { courte: 1 },
    signes: [
      { gene: 2, reveils: 0, secours: 3, vems: [92, 100] },
      { gene: 3, reveils: 0, secours: 3, vems: [86, 94] },
      { gene: 3, reveils: 0, secours: 4, vems: [82, 88] },
    ],
    retenir:
      'Seul, il soulage et laisse l’inflammation avancer : le risque de crise grave augmente.',
    phrase: 'seul, son bêta‑2 soulageait et laissait l’inflammation avancer.',
  },
  {
    id: 'jours',
    nom: 'Gêne presque tous les jours',
    attendu: [3],
    signes: [
      { gene: 7, reveils: 0, vems: [90, 98] },
      { gene: 6, reveils: 0, vems: [86, 92] },
      { gene: 5, reveils: 0, vems: [82, 88] },
    ],
    retenir:
      'Marche 3 : corticoïde à petite dose et bêta‑2 de longue durée, dans le même inhalateur.',
    phrase: 'le corticoïde à petite dose et le bêta‑2 de longue durée, dans un seul inhalateur.',
  },
  {
    id: 'reveils',
    nom: 'Réveils chaque semaine',
    attendu: [3],
    signes: [
      { gene: 4, reveils: 3, vems: [90, 98] },
      { gene: 3, reveils: 2, vems: [86, 92] },
      { gene: 2, reveils: 1, vems: [82, 88] },
    ],
    retenir: 'Un seul réveil par semaine suffit pour commencer à la marche 3.',
    phrase: 'un réveil par semaine suffit pour commencer ici.',
  },
  {
    id: 'bas',
    nom: 'Gêne et réveils, souffle bas',
    attendu: [4],
    signes: [
      { gene: 7, reveils: [4, 5], vems: [52, 60] },
      { gene: 7, reveils: [2, 3], vems: [60, 68] },
      { gene: 7, reveils: 1, vems: [70, 76] },
    ],
    retenir: 'Marche 4 : la même association, avec le corticoïde à dose moyenne.',
    phrase: 'la même association, mais le corticoïde passe à dose moyenne.',
  },
  {
    id: 'versTrois',
    nom: 'Gêné malgré une petite dose',
    attendu: [3],
    marche: 2,
    signes: [
      { gene: 6, reveils: 2, secours: 6 },
      { gene: 4, reveils: 1, secours: 4 },
      { gene: 3, reveils: 0, secours: 3 },
    ],
    retenir: 'On ajoute un bêta‑2 de longue durée avant d’augmenter la dose de corticoïde.',
    phrase: 'on ajoute un bêta‑2 de longue durée avant d’augmenter le corticoïde.',
  },
  {
    id: 'versQuatre',
    nom: 'Gêné malgré les deux ensemble',
    attendu: [4],
    marche: 3,
    signes: [
      { gene: 6, reveils: 3, secours: 6 },
      { gene: 4, reveils: 1, secours: 5 },
      { gene: 3, reveils: 0, secours: 4 },
    ],
    retenir: 'L’association ne suffit pas : le corticoïde passe à dose moyenne.',
    phrase: 'l’association ne suffisait plus, le corticoïde passe à dose moyenne.',
  },
  {
    id: 'versCinq',
    nom: 'Gêné malgré la dose moyenne',
    attendu: [5],
    marche: 4,
    signes: [
      { gene: 7, reveils: 4, secours: 9 },
      { gene: 5, reveils: 2, secours: 6 },
      { gene: 3, reveils: 1, secours: 4 },
    ],
    retenir:
      'Marche 5 : un anticholinergique de longue durée en plus, l’avis du pneumologue, puis un anticorps.',
    phrase: 'un anticholinergique en plus, puis, avec le pneumologue, un anticorps.',
  },
  {
    id: 'enceinte',
    nom: 'Enceinte',
    enceinte: true,
    attendu: [3],
    signes: [
      { gene: 6, reveils: 2, vems: [88, 94] },
      { gene: 5, reveils: 1, vems: [84, 90] },
      { gene: 3, reveils: 1, vems: [82, 88] },
    ],
    retenir: 'Enceinte, même escalier : le danger pour l’enfant, c’est la crise, pas l’inhalateur.',
    phrase: 'même escalier pendant la grossesse. Le danger pour l’enfant, c’est la crise.',
  },
].map((n) => ({ ...n, id: `asthme-${n.id}`, maladie: 'asthme', genre: 'marche' }));

// ---------- 2. L’escalier de la BPCO ----------
const BPCO_ESCALIER = [
  {
    id: 'effort',
    nom: 'Essoufflé dans les côtes',
    attendu: [1],
    signes: [
      { plat: false, poussees: 0, eosino: [80, 180], vems: [66, 76] },
      { plat: false, poussees: 0, eosino: [120, 240], vems: [56, 64] },
      { plat: false, poussees: 0, eosino: [310, 380], vems: [52, 60] },
    ],
    retenir: 'Un seul bronchodilatateur de longue durée : anticholinergique ou bêta‑2.',
    phrase: 'un seul bronchodilatateur de longue durée suffit.',
  },
  {
    id: 'plat',
    nom: 'S’arrête à plat pour souffler',
    attendu: [2],
    signes: [
      { plat: true, poussees: 0, eosino: [80, 180], vems: [40, 50] },
      { plat: true, poussees: 0, eosino: [120, 240], vems: [48, 58] },
      { plat: true, poussees: 0, eosino: [310, 380], vems: [55, 64] },
    ],
    retenir: 'Gêné à plat : les deux bronchodilatateurs ensemble, sans corticoïde.',
    phrase: 'le souffle manque même à plat, un seul ne suffirait pas.',
  },
  {
    id: 'basses',
    nom: 'Poussées, éosinophiles bas',
    attendu: [2],
    marche: [0, 2, 2],
    signes: [
      { plat: true, poussees: 3, eosino: [30, 60], vems: [40, 50] },
      { plat: true, poussees: 2, eosino: [40, 80], vems: [42, 54] },
      { plat: false, poussees: 2, eosino: [60, 95], vems: [48, 58] },
    ],
    retenir:
      'Éosinophiles sous 100 : le corticoïde n’évite pas les poussées, et il expose aux pneumonies.',
    phrase: 'sous 100 éosinophiles, un corticoïde n’apporterait que des pneumonies.',
  },
  {
    id: 'hautes',
    nom: 'Poussées, éosinophiles hauts',
    attendu: [3],
    signes: [
      { plat: true, poussees: 3, eosino: [420, 560], vems: [38, 48] },
      { plat: true, hopital: true, poussees: 1, eosino: [360, 460], vems: [42, 52] },
      { plat: false, poussees: 2, eosino: [305, 340], vems: [46, 56] },
    ],
    retenir: 'Poussées et au moins 300 éosinophiles : les trois ensemble, d’emblée.',
    phrase: 'poussées et éosinophiles hauts, les trois ensemble.',
  },
  {
    id: 'versDeux',
    nom: 'Toujours essoufflé avec un seul',
    attendu: [2],
    marche: 1,
    signes: [
      { plat: true, poussees: 0, eosino: [60, 160], vems: [44, 54] },
      { plat: true, poussees: 0, eosino: [120, 240], vems: [48, 58] },
      { plat: true, poussees: 0, eosino: [310, 390], vems: [50, 60] },
    ],
    retenir: 'Essoufflé malgré un bronchodilatateur : on ajoute l’autre.',
    phrase: 'on ajoute l’autre bronchodilatateur, pas un corticoïde.',
  },
  {
    id: 'versTrois',
    nom: 'Poussées malgré les deux',
    attendu: [3],
    marche: 2,
    signes: [
      { plat: true, poussees: 3, eosino: [420, 560], vems: [34, 44] },
      { plat: true, poussees: 2, eosino: [340, 420], vems: [38, 48] },
      { plat: false, hopital: true, poussees: 1, eosino: [305, 340], vems: [44, 54] },
    ],
    retenir:
      'Poussées malgré les deux bronchodilatateurs, éosinophiles hauts : on ajoute le corticoïde.',
    phrase: 'éosinophiles hauts et poussées : le corticoïde s’ajoute aux deux autres.',
  },
  {
    id: 'vems',
    nom: 'VEMS bas, peu gêné',
    attendu: [1],
    signes: [
      { plat: false, poussees: 0, eosino: [80, 180], vems: [40, 46] },
      { plat: false, poussees: 0, eosino: [120, 240], vems: [36, 42] },
      { plat: false, poussees: 0, eosino: [310, 380], vems: [32, 38] },
    ],
    retenir: 'Le VEMS dit la gravité. La gêne et les poussées choisissent la marche.',
    phrase: 'le VEMS dit la gravité, mais ce sont la gêne et les poussées qui choisissent.',
  },
].map((n) => ({ ...n, id: `bpco-${n.id}`, maladie: 'bpco', genre: 'marche' }));

// ---------- 3. Trois mois plus tard ----------
// Ce qu’on peut régler avant de changer de marche. « va » : rien à redire ; « mal » : ce qui empêche le traitement d’agir.
const REGLAGES_ESCALIER = {
  prise: {
    nom: 'Le prendre chaque jour',
    va: ['Boîte du mois : reste 3 sur 60', 'Boîte du mois : reste 5 sur 60'],
    mal: ['Boîte du mois : reste 52 sur 60', 'Boîte du mois : reste 41 sur 60'],
  },
  geste: {
    nom: 'Le geste',
    va: ['Expire, appuie en inspirant, bloque'],
    mal: ['Appuie, puis inspire trop tard', 'N’expire pas avant, ne bloque pas'],
  },
  tabac: {
    nom: 'Le tabac',
    va: ['N’a jamais fumé', 'Ne fume plus depuis dix ans'],
    mal: ['Fume un paquet par jour', 'Fume dix cigarettes par jour'],
  },
  autre: {
    nom: 'Un autre médicament',
    va: ['Prend aussi du paracétamol', 'Prend aussi de la lévothyroxine'],
  },
};
const SUIVI_ESCALIER = [
  {
    id: 'descendre',
    nom: 'Équilibré depuis des mois',
    attendu: 'descendre',
    marches: [4, 3, 3],
    mois: [
      [6, 9],
      [5, 6],
      [4, 5],
    ],
    va: true,
    retenir:
      'Équilibré depuis au moins trois mois : on descend d’une marche, vers la plus petite dose utile.',
    phrase: 'trois mois d’équilibre sont passés, on cherche la plus petite dose qui suffit.',
  },
  {
    id: 'tot',
    nom: 'Équilibré depuis peu',
    attendu: 'rester',
    marches: [4, 3, 4],
    mois: [1, 1, 2],
    va: true,
    retenir: 'Avant trois mois d’équilibre, on ne descend pas.',
    phrase: 'on attend trois mois d’équilibre avant de descendre.',
  },
  {
    id: 'monter',
    nom: 'Rien à corriger, et toujours gêné',
    attendu: 'monter',
    marches: [2, 3, 3],
    retenir: 'Bien pris, bon geste, rien autour : on monte d’une marche.',
    phrase: 'tout est bien pris et rien ne le gêne autour, le traitement est trop faible.',
  },
  {
    id: 'prise',
    nom: 'Boîte presque pleine',
    attendu: 'regler',
    ennui: 'prise',
    marches: [3, 3, 4],
    retenir: 'Avant de monter, on regarde ce qui reste dans la boîte.',
    phrase: 'la boîte du mois est presque pleine, le traitement n’est pas pris.',
  },
  {
    id: 'geste',
    nom: 'Mauvais geste',
    attendu: 'regler',
    ennui: 'geste',
    marches: [3, 2, 4],
    retenir:
      'On fait refaire le geste à chaque visite : mal inhalé, le produit reste dans la bouche.',
    phrase: 'mal inhalé, le produit reste dans la bouche.',
  },
  {
    id: 'tabac',
    nom: 'Tabac',
    attendu: 'regler',
    ennui: 'tabac',
    marches: [3, 3, 4],
    retenir: 'La fumée entretient l’inflammation et rend le corticoïde moins efficace.',
    phrase: 'la fumée entretient l’inflammation et rend le corticoïde moins efficace.',
  },
  {
    id: 'beta',
    nom: 'Bêtabloquant',
    attendu: 'regler',
    ennui: 'autre',
    marches: [3, 2, 4],
    autres: ['Propranolol, pour ses migraines', 'Timolol en gouttes, pour l’œil'],
    retenir: 'Un bêtabloquant serre les bronches, même en collyre.',
    phrase: 'un bêtabloquant serre les bronches, même en gouttes dans l’œil.',
  },
  {
    id: 'ains',
    nom: 'AINS et polypes du nez',
    attendu: 'regler',
    ennui: 'autre',
    marches: [3, 4, 3],
    autres: ['Ibuprofène ; polypes dans le nez', 'Kétoprofène ; polypes dans le nez'],
    retenir:
      'Asthme, polypes du nez, crises sous AINS : c’est la maladie de Widal. AINS et aspirine interdits.',
    phrase: 'asthme, polypes du nez et AINS, c’est la maladie de Widal.',
  },
  {
    id: 'dernier',
    nom: 'Équilibré sur la marche 1',
    attendu: 'rester',
    marches: [1, 1, 1],
    mois: [
      [6, 9],
      [6, 9],
      [10, 12],
    ],
    va: true,
    retenir: 'Même équilibré, un asthmatique garde un corticoïde inhalé.',
    phrase: 'plus bas, il n’aurait plus de corticoïde, et la crise pourrait revenir.',
  },
  {
    id: 'enceinte',
    nom: 'Enceinte, équilibrée',
    enceinte: true,
    attendu: 'rester',
    marches: [3, 3, 4],
    mois: [
      [4, 5],
      [5, 6],
      [6, 7],
    ],
    va: true,
    retenir: 'Pendant la grossesse, on garde le traitement qui marche.',
    phrase: 'on ne touche pas à un traitement qui marche pendant la grossesse.',
  },
  {
    id: 'pneumonies',
    nom: 'BPCO, pneumonies, éosinophiles bas',
    maladie: 'bpco',
    attendu: 'descendre',
    marches: [3, 3, 3],
    signes: { pneumonies: 2, eosino: [40, 80], poussees: 0 },
    retenir:
      'BPCO, éosinophiles bas et pneumonies : on retire le corticoïde, pas les bronchodilatateurs.',
    phrase: 'le corticoïde favorise ses pneumonies et ne lui sert à rien. Les deux autres restent.',
  },
].map((n) => ({ maladie: 'asthme', ...n, id: `suivi-${n.id}`, genre: 'suivi' }));

// ---------- 4. Tout en haut ----------
// lieu : ce qu’il faut toucher sur la cascade. « titre » : la question posée par son effet, sans le nom.
const ANTICORPS_ESCALIER = [
  {
    id: 'omalizumab',
    anticorps: 'Omalizumab',
    lieu: 'ige',
    retenir: 'Anti‑IgE.',
    phrase: 'il attrape l’IgE avant le mastocyte.',
  },
  {
    id: 'mepolizumab',
    anticorps: 'Mépolizumab',
    lieu: 'il5',
    retenir: 'Anti‑IL‑5.',
    phrase: 'il attrape l’IL‑5 avant l’éosinophile.',
  },
  {
    id: 'benralizumab',
    anticorps: 'Benralizumab',
    lieu: 'ril5',
    retenir: 'Anti‑récepteur de l’IL‑5.',
    phrase: 'posé sur le récepteur de l’IL‑5, il fait détruire l’éosinophile.',
  },
  {
    id: 'dupilumab',
    anticorps: 'Dupilumab',
    lieu: 'ril4',
    retenir: 'Anti‑récepteur de l’IL‑4 : il bloque aussi l’IL‑13.',
    phrase: 'il ferme le récepteur de l’IL‑4, et l’IL‑13 reste dehors aussi.',
  },
  {
    id: 'tezepelumab',
    anticorps: 'Tézépélumab',
    lieu: 'tslp',
    retenir: 'Anti‑TSLP, tout en haut de la cascade.',
    phrase: 'il attrape la TSLP, l’alarme de la bronche.',
  },
  {
    id: 'zero',
    anticorps: 'Benralizumab',
    lieu: 'ril5',
    titre: 'Il fait disparaître presque tous les éosinophiles du sang.',
    nom: 'Plus d’éosinophiles',
    retenir: 'Posé sur le récepteur de l’IL‑5, le benralizumab fait détruire l’éosinophile.',
    phrase: 'c’est le benralizumab : l’éosinophile qui le porte est détruit.',
  },
  {
    id: 'urticaire',
    anticorps: 'Omalizumab',
    lieu: 'ige',
    titre: 'Il soigne aussi l’urticaire chronique, quand les antihistaminiques ne suffisent plus.',
    nom: 'Urticaire chronique',
    retenir: 'L’omalizumab, anti‑IgE, soigne aussi l’urticaire chronique.',
    phrase: 'c’est l’omalizumab, l’anti‑IgE : le mastocyte se calme.',
  },
  {
    id: 'eczema',
    anticorps: 'Dupilumab',
    lieu: 'ril4',
    titre: 'Il soigne aussi l’eczéma atopique.',
    nom: 'Eczéma atopique',
    retenir: 'Le dupilumab, anti‑récepteur de l’IL‑4, soigne aussi l’eczéma atopique.',
    phrase: 'c’est le dupilumab : IL‑4 et IL‑13 abîment aussi la barrière de la peau.',
  },
  {
    id: 'sans',
    anticorps: 'Tézépélumab',
    lieu: 'tslp',
    titre: 'Il aide même sans allergie et sans éosinophiles.',
    nom: 'Ni allergie, ni éosinophiles',
    retenir:
      'Le tézépélumab agit avant toutes les branches : ni allergie ni éosinophiles à attendre.',
    phrase: 'c’est le tézépélumab : il agit avant toutes les branches.',
  },
].map((n) => ({
  ...n,
  id: `cible-${n.id}`,
  genre: 'cible',
  nom: n.nom ?? n.anticorps,
}));
const LIEUX_ESCALIER = {
  tslp: ['TSLP', 'Ici, la TSLP : l’alarme lancée par la bronche, avant toutes les branches.'],
  ril4: [
    'récepteur de l’IL‑4',
    'Ici, le récepteur de l’IL‑4 : le lymphocyte B se met à fabriquer des IgE.',
  ],
  il5: ['IL‑5', 'Ici, l’IL‑5 : elle appelle et nourrit l’éosinophile.'],
  ril5: ['récepteur de l’IL‑5', 'Ici, l’éosinophile lui‑même, par son récepteur de l’IL‑5.'],
  ige: ['IgE', 'Ici, l’IgE : elle arme le mastocyte contre l’allergène.'],
};

const NIVEAUX_ESCALIER = [
  {
    id: 'asthme',
    nom: 'L’escalier de l’asthme',
    depart: 'Lis ses signes, touche la marche où il commence, puis pose ce qu’il y faut.',
    morceau: 0,
    notions: ASTHME_ESCALIER,
    taille: 14,
  },
  {
    id: 'bpco',
    nom: 'L’escalier de la BPCO',
    depart: 'Trois marches. La gêne, les poussées et les éosinophiles choisissent.',
    morceau: 1,
    notions: BPCO_ESCALIER,
    taille: 12,
  },
  {
    id: 'suivi',
    nom: 'Trois mois plus tard',
    depart:
      'Le patient revient te voir. Monter, rester, descendre, ou régler autre chose d’abord ?',
    morceau: 2,
    notions: SUIVI_ESCALIER,
    taille: 14,
  },
  {
    id: 'cible',
    nom: 'Tout en haut',
    depart: 'Au sommet, les anticorps. Touche l’endroit où chacun agit.',
    morceau: 3,
    notions: ANTICORPS_ESCALIER,
    taille: 12,
  },
];
NIVEAUX_ESCALIER.forEach((n, i) => {
  if (i) n.rappels = NIVEAUX_ESCALIER[i - 1].notions;
});

// ---------- Les marques de chaque marche ----------
// Part des boîtes de marque délivrées en ville de 2023 à 2025, pour toute la classe (même calcul que marques.js).
// Marche 5 : seules les triples associations autorisées dans l’asthme.
const MARQUES_ESCALIER = {
  'asthme-1': { Flixotide: 41, Bécotide: 7, Qvar: 7, Pulmicort: 6 },
  'asthme-2': { Flixotide: 41, Bécotide: 7, Qvar: 7, Pulmicort: 6 },
  'asthme-3': { Symbicort: 27, Innovair: 22, Relvar: 20, Seretide: 19 },
  'asthme-4': { Symbicort: 27, Innovair: 22, Relvar: 20, Seretide: 19 },
  'asthme-5': { Trimbow: 93, Enerzair: 7 },
  'bpco-1': { Spiriva: 52, Incruse: 18, Onbrez: 12, Seebri: 8 },
  'bpco-2': { Ultibro: 46, Anoro: 44, Laventair: 10 },
  'bpco-3': { Trimbow: 40, Trelegy: 38, Elebrato: 11, Trixeo: 8 },
};

// ---------- Les morceaux ----------
// Chaque marche ajoute un instrument ; tant que la bronche est serrée, tout est étouffé (l-escalier.js).
const MORCEAUX_ESCALIER = [
  // Cinq marches : la mélodie monte degré par degré, s’arrête, et repart une marche plus haut.
  {
    id: 'escalier-cinq-marches',
    bpm: 100,
    key: 43,
    scale: [0, 2, 4, 5, 7, 9, 11],
    kick: 'x... x... x..x x...',
    snare: '.... x... .... x...',
    hat: '..x. ..x. ..x. ..xx',
    bass: { synth: 'pluck', pattern: '0... 1... 2... 4.2.' },
    arp: 'triangle',
    lead: 'piano',
    bright: 5200,
    chords: [
      [0, 3, 4, 0],
      [5, 1, 4, 0],
    ],
    melodies: [
      '0.1. 2... 1.2. 4... 2.4. 5... 7--- ....',
      '7... 5.4. 5... 4.2. 4... 2.1. 0--- ....',
      '4.5. 7... 5.7. 9... 7.9. b... 9--- ----',
    ],
  },
  // Le souffle court : une phrase coupée avant la fin, comme une montée où l’on s’arrête.
  {
    id: 'escalier-souffle-court',
    bpm: 86,
    key: 38,
    scale: [0, 2, 3, 5, 7, 9, 10],
    kick: 'x..x .... x... ..x.',
    snare: '.... x... .... x...',
    hat: 'x.x. x... x.x. x...',
    bass: { synth: 'sub', pattern: '0--- ..4. 3--- ..2.' },
    arp: 'pluck',
    lead: 'saw',
    bright: 4300,
    swing: 0.12,
    chords: [
      [0, 6, 3, 4],
      [2, 3, 5, 4],
    ],
    melodies: [
      '4... 5.4. 2--- .... 4... 5.7. .... ....',
      '7.6. 4... 5.3. .... 4.2. 1... 0--- ....',
      '9... 7.6. 7--- .... 5... 4.2. 4--- ----',
    ],
  },
  // Trois mois plus tard : un carillon de salle d’attente, qui revient presque pareil.
  {
    id: 'escalier-trois-mois',
    bpm: 108,
    key: 45,
    scale: [0, 2, 4, 6, 7, 9, 10],
    kick: 'x... ..x. x... ....',
    snare: '.... x... ..x. x...',
    hat: 'x.xx x.x. x.xx x.x.',
    bass: { synth: 'square', pattern: '0..4 ..0. 6..4 ..2.' },
    arp: 'bell',
    lead: 'triangle',
    bright: 5000,
    chords: [
      [0, 6, 0, 4],
      [3, 1, 6, 0],
    ],
    melodies: [
      '4.2. 0... 4.2. 0... 6.4. 2... 1--- ....',
      '4.2. 0... 4.5. 7... 6.4. 2... 0--- ....',
      '7... 9.7. 6... 4... 6... 7.6. 4--- ----',
    ],
  },
  // Tout en haut : une cascade d’arpèges, du plus aigu vers la basse.
  {
    id: 'escalier-cascade',
    bpm: 118,
    key: 40,
    scale: [0, 2, 3, 5, 7, 8, 10],
    kick: 'x... x... x... x.x.',
    snare: '.... x... .... x..x',
    hat: 'x.x. x.xx x.x. x.xx',
    bass: { synth: 'reese', pattern: '0--- .... 5--- 4---' },
    arp: 'triangle',
    lead: 'bell',
    bright: 5600,
    chords: [
      [0, 5, 2, 6],
      [3, 5, 4, 0],
    ],
    melodies: [
      'b.9. 7.5. 4--- .... 9.7. 5.4. 2--- ....',
      '7.5. 4.2. 0--- .... 5.4. 2.1. 4--- ....',
      'b... 9... 7... 5... 4.5. 4.2. 0--- ----',
    ],
  },
];
