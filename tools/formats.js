// Contrôle des formats de réponse : node tools/formats.js [--liste]
// Vérifie sur toute la banque que chaque forme convient à la réponse (PASSATION.md, section 4) :
//  - un choix unique ne devient jamais une rafale vrai/faux ;
//  - une réponse chiffrée ne s’écrit jamais au clavier, elle se règle au curseur ;
//  - une réponse n’est à écrire que si c’est une notion de data/notions.js ;
//  - une rafale vrai/faux tirée d’un QRM a au moins deux vraies et une fausse ;
//  - une question à l’envers montre quatre descriptions de noms différents, sans le nom donné ;
//  - une forme « associations » ne montre jamais deux fois un vis-à-vis unique ;
//  - une autre forme ne garde pas un énoncé qui dicte le geste d’origine (« Relie », « Trie »…),
//    et chaque association a ses deux noms (« quel âge », « quelle cause », src/paires.js) ;
//  - « Et si… » (data/etsi.js) : cartes à choix unique, quatre choix différents, textes courts,
//    et assez de réponses qui ne changent pas pour que « ça change » ne se devine pas.
// --liste montre aussi les cartes à écrire d’origine absentes de data/notions.js.
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const root = path.join(__dirname, '..');
const read = (file) => fs.readFileSync(path.join(root, file), 'utf8').replace(/'use strict';/g, '');
const inert = () =>
  new Proxy(function () {}, { get: (_, key) => (key === Symbol.toPrimitive ? () => '' : inert()), set: () => true, apply: () => inert() });
const context = {
  console,
  document: inert(),
  navigator: inert(),
  addEventListener() {},
  localStorage: { getItem: () => null, setItem() {}, removeItem() {} },
  el: () => inert(),
  renderDashboard() {},
  renderSecretCollection() {},
  secretLevelBoost: () => 0,
  activeSecret: null,
};
context.window = context;
vm.createContext(context);
const before = [
  'data/offline-data.js',
  'data/offline-data-2.js',
  'data/offline-data-3.js',
  'data/offline-programme.js',
  'data/offline-variantes.js',
  'data/themes.js',
  'data/notions.js',
  'src/questions.js',
];
const after = ['src/sauvegarde.js', 'src/progression.js', 'src/selection.js', 'src/chiffres.js', 'data/paires.js', 'src/paires.js', 'src/formes.js', 'src/signalements.js', 'src/confusions.js', 'src/envers.js', 'data/etsi.js', 'src/etsi.js'];
vm.runInContext(
  before.map(read).join('\n') +
    '\nconst maxLevel = 12, curveVersion = 7; let lastCard = null;' +
    'const formatQuantity = (value, field) => (field.crans ? field.crans[value] : String(value));' +
    'function shuffledCopy(list) { return shuffled(list); }\n' +
    after.map(read).join('\n') +
    ';globalThis.game = { cards, enrichCard, formsFor, buildForm, notionOf, quantityOf, ednNotions, labelKey, namesIn, listCaseHomes, whatIfs, whatIfStep, pairNouns, gestureStem };',
  context,
);
const { cards, enrichCard, formsFor, buildForm, notionOf, quantityOf, ednNotions, labelKey, namesIn, listCaseHomes, whatIfs, whatIfStep, pairNouns, gestureStem } = context.game;
listCaseHomes();

const seen = { correct: 1, last: { outcome: 'correct' } };
const faults = [];
const counts = {};
const unlisted = [];
const count = (key) => (counts[key] = (counts[key] ?? 0) + 1);
for (const card of cards) {
  if (!card.input && !notionOf(card.answers[0])) unlisted.push(card.id + ' · ' + card.opening.context + ' ⇒ ' + card.answers[0]);
  const enriched = enrichCard(card);
  const forms = formsFor(enriched, seen).map(([form]) => form);
  const mode = card.input?.mode ?? 'texte';
  if (mode === 'match' && !(pairNouns(card).left && pairNouns(card).right)) faults.push(card.id + ' : association sans nom à demander (data/paires.js)');
  if (!forms.length) count(mode + ' · sans autre forme');
  for (const form of forms) {
    count(mode + ' · ' + form);
    const shown = buildForm(enriched, form);
    if (!shown) {
      if (form !== 'curseur') faults.push(card.id + ' : forme ' + form + ' impossible');
      else count('single · curseur sans échelle (reste en choix unique)');
      continue;
    }
    if (['tri', 'colonne', 'rang', 'valeur'].includes(form)) {
      const stem = shown.opening.context.replace(/ · Trouve tout ce qui va dans « .*$/, '');
      if (gestureStem.test(stem)) faults.push(card.id + ' : forme ' + form + ', mais l’énoncé dicte un autre geste : ' + stem);
    }
    if (mode === 'single' && form === 'vf') faults.push(card.id + ' : choix unique en vrai/faux');
    if (form === 'rappel' && (/^\D{0,12}\d+([.,]\d+)?\D{0,12}$/.test(shown.answers[0]) && quantityOf(card)))
      faults.push(card.id + ' : chiffre au clavier');
    if (form === 'rappel' && !notionOf(shown.answers[0])) faults.push(card.id + ' : « ' + shown.answers[0] + ' » n’est pas une notion');
    if (form === 'curseur') {
      const [field] = shown.input.fields;
      const right = field.crans.slice(field.low, field.high + 1);
      if (!right.length || field.value < field.low || field.value > field.high) faults.push(card.id + ' : curseur sans cran juste');
      if (new Set(field.crans).size !== field.crans.length) faults.push(card.id + ' : deux crans identiques');
    }
    if (form === 'envers') {
      const names = shown.input.options.map((option) => labelKey(notionOf(option.name).names[0]));
      if (new Set(names).size !== 4) faults.push(card.id + ' : à l’envers, deux descriptions du même nom');
      const given = notionOf(shown.input.options[0].name);
      if (shown.input.options.some((option) => namesIn(option.label, given))) faults.push(card.id + ' : à l’envers, une description cite le nom');
    }
    if (mode === 'multi' && form === 'vf') {
      const right = shown.input.statements.filter(([, truth]) => truth).length;
      if (right < 2 || right === shown.input.statements.length) faults.push(card.id + ' : rafale déductible');
    }
    if (form === 'liens') {
      const rights = shown.input.statements.map(([text]) => text.split(' → ').pop());
      const unique = new Set(card.input.pairs.map((pair) => pair[1])).size === card.input.pairs.length;
      if (unique && new Set(rights).size !== rights.length) faults.push(card.id + ' : vis-à-vis répété');
    }
  }
}
// Deux lignes de data/notions.js ne portent pas le même nom.
const names = new Map();
for (const lines of Object.values(ednNotions))
  for (const line of lines.trim().split('\n'))
    for (const name of line.split(' = ')) {
      if (names.has(labelKey(name))) faults.push('notion en double : ' + name);
      names.set(labelKey(name), line);
    }
const words = (text) => text.split(/[ ’'-]+/).filter(Boolean).length;
const asked = new Map();
for (const [id, list] of whatIfs) {
  const card = cards.find((card) => card.id === id);
  if (card?.input?.mode !== 'single') faults.push(id + ' : « Et si… » sur une carte absente ou sans choix unique');
  else
    for (const step of list) {
      const { prompt, answer, traps, why } = step;
      const labels = whatIfStep({ id }) && [card.input.options.find((option) => option.correct).label, ...traps, ...(answer === '=' ? [] : [answer])];
      asked.set(prompt + answer, answer === '=');
      if (labels.length !== 4 || new Set(labels.map(labelKey)).size !== 4) faults.push(id + ' : « ' + prompt + ' » n’a pas quatre choix différents');
      if (!/^Et si .*\u00a0\?$/.test(prompt) || prompt.split(' ').length > 15) faults.push(id + ' : « ' + prompt + ' » trop long ou mal formé');
      if (labels.some((label) => words(label) > 9)) faults.push(id + ' : « ' + prompt + ' » a un choix trop long');
      if (!why?.endsWith('.')) faults.push(id + ' : « ' + prompt + ' » sans explication');
    }
}
const same = [...asked.values()].filter(Boolean).length / asked.size;
if (same < 0.2 || same > 0.5) faults.push('« Et si… » : ' + Math.round(same * 100) + ' % de réponses inchangées');
console.log(counts);
console.log(asked.size + ' questions « Et si… » sur ' + whatIfs.size + ' cartes, réponse inchangée ' + Math.round(same * 100) + ' %');
console.log(names.size + ' noms de notions, ' + unlisted.length + ' cartes à écrire hors liste');
if (process.argv.includes('--liste')) console.log(unlisted.join('\n'));
console.log(faults.length ? faults.length + ' défauts\n' + faults.slice(0, 40).join('\n') : 'aucun défaut');
process.exitCode = faults.length ? 1 : 0;
