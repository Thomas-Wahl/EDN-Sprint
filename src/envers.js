'use strict';

// La question à l’envers (2026-12-28, idée approuvée par l’auteur) : le nom est
// donné, il faut retrouver sa description parmi quatre. Rien n’est écrit pour elle :
// les descriptions sont les énoncés de la banque, sans leur question finale
// (« Frottement péricardique, sous-décalage de PQ : quel diagnostic ? »).
// Une fausse description vient toujours d’une question qui propose ce nom comme
// piège : la banque dit donc déjà qu’il y est faux.
const namingTail =
  /^(?:(?:à )?quel(?:le)?s? (?:est (?:le|la|ce|cette) )?(?:diagnostic|maladie|syndrome|tumeur|infection|cancer|affection|pathologie|tableau|intoxication|carence|vascularite|arthrite|trouble|germe|bactérie|virus|agent|parasitose|parasite|champignon|urgence)(?: (?:évoquer|suspecter|retenir|redouter|poser|chercher|penser|responsable|en cause|probable|évoques-tu|suspectes-tu))?(?: d’abord| en premier)?|diagnostic(?: à évoquer| probable)?|que suspecter|à quoi penser|qu’évoquer|qui suspecter|germe|maladie)$/;
// Description qui renvoie à autre chose qu’elle-même, ou qui dit ce qu’elle n’est pas.
const looseCase = /^(?:même|idem|autre|cette|cet|ce|ces|sauf|hors)\b|\b(?:sauf|hormis|autre cause|autre que)\b|[{}?]/i;
const MIN_CASE_WORDS = 5;
const askedIn = (text) => text.slice(text.lastIndexOf(' : ') + 3).replace(/\s*\?\s*$/, '').toLowerCase();
function caseOf(text) {
  const at = text.lastIndexOf(' : ');
  if (at < 0) return null;
  const said = text.slice(0, at);
  return namingTail.test(askedIn(text)) && !looseCase.test(said) && said.split(' ').length >= MIN_CASE_WORDS ? said : null;
}
const notionName = (label) => {
  const notion = notionOf(label);
  return notion ? labelKey(notion.names[0]) : null;
};
const casesOf = (card) =>
  [card.opening.context, ...(variantsOf(card)?.e ?? [])].map((text, enonce) => ({ text: caseOf(text), enonce })).filter(({ text }) => text);

// Descriptions de chaque nom, et noms que la banque oppose dans un même choix
// unique (l’un juste, l’autre piège) : ceux-là ne se confondent pas. Préparé
// pendant les temps libres, une fois les reformulations arrivées.
const caseHomes = new Map();
const rivals = new Map();
let caseHomesReady = false;
const listCaseHomes = inSteps(function* () {
  const oppose = (a, b) => (rivals.get(a) ?? rivals.set(a, new Set()).get(a)).add(b);
  for (const [index, card] of cards.entries()) {
    if (index % 200 === 199) yield;
    if (card.input?.mode !== 'single') continue;
    const name = notionName(rightLabel(card));
    if (!name || ![card.opening.context, ...(variantsOf(card)?.e ?? [])].some((text) => namingTail.test(askedIn(text)))) continue;
    if (casesOf(card).length) (caseHomes.get(name) ?? caseHomes.set(name, []).get(name)).push(card);
    for (const option of card.input.options) {
      const other = option.correct ? null : notionName(option.label);
      if (!other || other === name) continue;
      oppose(name, other);
      oppose(other, name);
    }
  }
  caseHomesReady = true;
});

// Une description qui contient un mot du nom donné se trouverait sans rien savoir.
function namesIn(text, notion) {
  const words = new Set(fullWords(text));
  return notion.names.some((name) => fullWords(name).some((word) => words.has(word)) || labelKey(text).split(' ').includes(labelKey(name)));
}
// « Lymphome » et « lymphome de Hodgkin » : l’un est un cas de l’autre.
const sameFamily = (a, b) => a.includes(b) || b.includes(a);
const apart = (names) => names.reduce((kept, name) => (kept.some((other) => sameFamily(other, name)) ? kept : [...kept, name]), []);
function reverseChoices(card) {
  if (!caseHomesReady) return null;
  const answer = card.input.options.find((option) => option.correct).label;
  const notion = notionOf(answer);
  if (!notion) return null;
  const origin = cardsById.get(card.id);
  const right = casesOf(origin).filter(({ text }) => !namesIn(text, notion));
  if (!right.length) return null;
  const name = labelKey(notion.names[0]);
  const wrong = new Map();
  for (const other of rivals.get(name) ?? []) {
    if (sameFamily(name, other)) continue;
    const found = { near: false, cases: [] };
    for (const home of caseHomes.get(other) ?? []) {
      const texts = casesOf(home).map(({ text }) => text).filter((text) => !namesIn(text, notion));
      found.near ||= texts.length > 0 && home.item === card.item;
      found.cases.push(...texts.map((text) => ({ text, label: rightLabel(home) })));
    }
    if (found.cases.length) wrong.set(other, found);
  }
  return apart([...wrong.keys()]).length >= 3 ? { answer, right, wrong } : null;
}

// Les fausses descriptions viennent d’abord des notions les plus proches : celle
// qui a trompé le joueur la dernière fois, puis celles que la question propose
// aussi comme pièges ou qui sont du même item.
function reverseForm(card) {
  const choices = reverseChoices(card);
  if (!choices) return null;
  const traps = new Set(card.input.options.filter((option) => !option.correct).map((option) => notionName(option.label)));
  const mistaken = card.missedPrint && card.input.options.find((option) => textPrint(option.label) === card.missedPrint);
  const closeness = ([name, { near }]) => (mistaken && name === notionName(mistaken.label) ? 3 : 0) + (traps.has(name) ? 1 : 0) + (near ? 1 : 0);
  const ranked = shuffled([...choices.wrong])
    .map((entry) => ({ name: entry[0], rank: closeness(entry) }))
    .sort((a, b) => b.rank - a.rank);
  const names = apart(ranked.map(({ name }) => name)).slice(0, 3);
  if (names.length < 3) return null;
  const picked = names.map((name) => sample(choices.wrong.get(name).cases, 1)[0]);
  // La formulation que la carte devait montrer, si elle décrit bien la réponse.
  const right = choices.right.find(({ enonce }) => enonce === card.enonce) ?? sample(choices.right, 1)[0];
  return formCard(card, 'envers', {
    enonce: right.enonce,
    opening: { ...card.opening, context: choices.answer + ' : quelle description correspond le mieux ?' },
    // « name » : ce que chaque description désignait, montré à la correction.
    input: {
      mode: 'single',
      options: [{ label: right.text, correct: true, name: choices.answer }, ...picked.map(({ text, label }) => ({ label: text, correct: false, name: label }))],
    },
    answers: [right.text],
    formParts: [right.text],
    formLeak: [right.text],
  });
}
