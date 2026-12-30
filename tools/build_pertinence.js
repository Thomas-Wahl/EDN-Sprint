// Chance de tomber aux EDN de chaque item, cours et mini-jeu : produit data/pertinence.js.
//
//   python3 -B tools/build_model.py      (d'abord, si une session a été codée)
//   node tools/build_pertinence.js
//
// À relancer après une nouvelle session, un nouveau cours, un nouveau mini-jeu ou un gros
// ajout de questions.
//
// Item : « rate » et « seen » de data/modele.json (méthode en tête de build_model.py).
// Cours et mini-jeux : les questions de la banque que src/cours.js leur relie disent quelle
// part de chaque item ils expliquent. Un cas qui porte sur un item pose en moyenne
// « perCase » questions ; une page qui explique la part f de l'item est donc concernée avec
// la probabilité 1 - (1 - f) ** perCase. Les items s'additionnent ensuite.
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const racine = path.resolve(__dirname, '..');
const lire = (nom) => fs.readFileSync(path.join(racine, nom), 'utf8');
const modele = JSON.parse(lire('data/modele.json'));

// Les pages qui n'ont pas leur entrée dans src/cours.js prennent celle de leur famille.
const famillesDe = {
  tension: ['le-tri'],
  sang: ['la-cascade'],
  antibiotiques: ['le-spectre-antibiotiques'],
  metabolisme: ['le-tri-metabolisme'],
  douleur: ['le-tri-douleur'],
  psy: ['le-tri-psy'],
  neuro: ['le-tri-neuro'],
  virus: ['le-tri-virus'],
  immuno: ['le-tri-immuno'],
  os: ['le-tri-os'],
  gyneco: ['le-tri-gyneco'],
  souffle: ['le-tri-souffle'],
  oeil: ['le-tri-oeil'],
  addictions: ['addictions'],
};
const pagesDe = {
  'vaccins/une-vie.html': ['centre-de-vaccination'],
  'vaccins/calendrier-efface.html': ['centre-de-vaccination'],
  'medicaments/table-de-mixage.html': ['le-tri'],
  'medicaments/ordonnance.html': ['le-tri'],
  'medicaments/la-synapse.html': ['le-tri-neuro'],
  'medicaments/le-calendrier.html': ['le-tri-psy'],
  'medicaments/l-invasion.html': ['le-tri-virus'],
  'medicaments/les-courbes.html': ['insulines'],
  'medicaments/la-balance.html': ['le-tri-douleur'],
  'medicaments/la-plaquette.html': ['le-tri-gyneco'],
};
// Sujets sans entrée dans src/cours.js : items, puis énoncé et réponse.
const sujets = {
  addictions: {
    items: [76, 77, 78, 322, 337],
    idea: /opiace|opioid|heroine|methadone|buprenorphine|naloxone|naltrexone|cocaine|amphetamine|ecstasy|mdma|cannabi|\bthc\b|benzodiazepine|flumazenil|nalmefene|acamprosate|disulfirame|baclofene|drogue|\bghb\b|ketamine|sevrage|manque|craving/,
  },
  insulines: { items: [247], idea: /insulin/ },
};

const vide = () =>
  new Proxy(function () {}, {
    get: (_, cle) => (cle === Symbol.toPrimitive ? () => '' : vide()),
    set: () => true,
    apply: () => vide(),
  });
const contexte = {
  console,
  document: vide(),
  navigator: vide(),
  addEventListener() {},
  localStorage: { getItem: () => null, setItem() {}, removeItem() {} },
  el: () => vide(),
  dashboardNode: () => vide(),
  renderDashboard() {},
  renderSecretCollection() {},
  secretLevelBoost: () => 0,
  activeSecret: null,
  ResizeObserver: class { observe() {} },
};
contexte.window = contexte;
vm.createContext(contexte);
const fichiers = [
  'data/offline-data.js', 'data/offline-data-2.js', 'data/offline-data-3.js', 'data/offline-programme.js',
  'data/themes.js', 'data/notions.js', 'src/questions.js',
  'src/sauvegarde.js', 'src/progression.js', 'src/selection.js', 'src/confusions.js', 'src/cours.js',
];
vm.runInContext(
  "const maxLevel=12,curveVersion=7;let lastCard=null;\n" +
    fichiers.map(lire).join('\n').replace(/'use strict';/g, '') +
    ';globalThis.API={cards,courses,coursesOf,labelKey,cardShare,programme:ednProgramme};',
  contexte,
);
const { cards, courses, coursesOf, labelKey, cardShare, programme } = contexte.API;

const annees = modele.years.length;
const cas = modele.papers.reduce((n, p) => n + p.cases, 0);
const questions = modele.clinical_mass / annees; // par session
const mentions = lire('data/annales.txt').split('\n')
  .filter((l) => l && !/^(#|LCA\||\d{4}\|)/.test(l))
  .flatMap((l) => l.split(';')).reduce((n, c) => n + c.split(':')[1].split(',').length, 0);
const perCase = modele.clinical_mass / mentions;

const poidsItem = {};
for (const [id, item] of programme.objectives) poidsItem[item] = (poidsItem[item] ?? 0) + (programme.objectiveP[id] ?? 0);
const total = Object.entries(modele.items).reduce((s, [i, x]) => (i === 'lca' ? s : s + x.p), 0);

function mesurer(liste) {
  const part = {};
  let masse = 0;
  for (const card of liste) {
    if (card.item === 'lca') continue;
    const share = cardShare(card);
    part[card.item] = (part[card.item] ?? 0) + share / poidsItem[card.item];
    masse += share;
  }
  const taux = Object.entries(part)
    .map(([item, f]) => [Number(item), modele.items[item].rate * (1 - (1 - Math.min(1, f)) ** perCase)])
    .sort((a, b) => b[1] - a[1]);
  const somme = taux.reduce((s, [, t]) => s + t, 0);
  return {
    chance: arrondi(1 - Math.exp(-somme)),
    parSession: +((masse / total) * questions).toFixed(1),
    // Les items qui comptent : trois au plus, chacun au moins un dixième du total.
    items: taux.filter(([, t]) => t >= somme / 10).slice(0, 3).map(([item]) => item),
  };
}
const arrondi = (x) => +x.toFixed(3);

const parCle = new Map(courses.map((c) => [c.key, cards.filter((card) => coursesOf(card).includes(c))]));
for (const [cle, { items, idea }] of Object.entries(sujets))
  parCle.set(cle, cards.filter((card) =>
    items.includes(card.item) && idea.test(labelKey(card.opening.context + ' ; ' + card.answers.join(' ; ')))));
const cleDePage = new Map(courses.map((c) => [c.page, [c.key]]));

// Toutes les pages proposées par les écrans « Cours » et « Mini-jeux ».
const pages = ['cours', 'index'].flatMap((nom) =>
  [...lire(`mini-jeux/${nom}.html`).matchAll(/class="carte"[^>]*? href="([^"]+)"/g)].map((m) => m[1]));
const jeux = {};
for (const page of pages) {
  const famille = page.match(/famille=(\w+)/)?.[1];
  const cles = cleDePage.get(page) ?? pagesDe[page] ?? famillesDe[famille];
  if (!cles) throw Error(`${page} : pas de questions reliées, compléter famillesDe ou pagesDe`);
  const liste = [...new Set(cles.flatMap((cle) => parCle.get(cle)))];
  if (!liste.length) throw Error(`${page} : aucune question reliée`);
  const { chance, parSession, items } = mesurer(liste);
  // Le titre des items, pour les pages qui n'ont pas le programme.
  jeux[page] = [chance, parSession, items.map((i) => [i, titre(i)])];
}
function titre(item) {
  return programme.items[item][0].replace(/\s*\((voir|cf)[^)]*\)/gi, '').split(/\.\s/)[0].replace(/\.\s*$/, '');
}

const items = {};
for (const [id, x] of Object.entries(modele.items))
  items[id] = [id === 'lca' ? 1 : arrondi(1 - Math.exp(-x.rate)), x.seen];

fs.writeFileSync(
  path.join(racine, 'data/pertinence.js'),
  '// Produit par tools/build_pertinence.js : ne pas modifier à la main.\n' +
    '// items : chance de tomber à la prochaine session, sessions où l’item est tombé.\n' +
    '// jeux : chance, questions par session, items principaux.\n' +
    `const ednPertinence = {\nsessions: ${JSON.stringify(modele.years)},\nitems: {\n` +
    Object.entries(items).map(([i, v]) => `${JSON.stringify(i)}:${JSON.stringify(v)}`).join(',\n') +
    '},\njeux: {\n' +
    Object.entries(jeux).map(([i, v]) => `${JSON.stringify(i)}:${JSON.stringify(v)}`).join(',\n') +
    '},\n};\n',
);
console.log(`${cas} cas, ${mentions} mentions d'items, ${perCase.toFixed(2)} questions par mention`);
for (const [page, [chance, n, liste]] of Object.entries(jeux).sort((a, b) => b[1][0] - a[1][0]))
  console.log(String(Math.round(chance * 100)).padStart(3) + ' %', String(n).padStart(4), page, liste.map(([i]) => i).join(' '));
