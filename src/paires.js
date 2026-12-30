'use strict';

// Une association posée seule (« Épiphysiolyse : quel âge typique ? »). L’énoncé
// « Relie chaque maladie à son âge » demande un autre geste : on en tire les deux
// noms, celui de gauche et celui de droite, pour poser une vraie question.
// Quand aucun énoncé de la carte ne s’y prête : data/paires.js, écrit à la main.
const pairVerb = 'relie[zr]?|associe[zr]?|rattache[zr]?|attribue[zr]?|apparie[zr]?';
const pairPatterns = [
  // « Relie chaque X à son Y », « associez le X au Y »
  new RegExp(
    '(?:^|: |, |\\? |\\. )(?:' + pairVerb + ') (?:(?:chaque|le|la|les|un|une|ces|ce|cette|cet) |l’)?(.+?) ' +
      '((?:aux?|(?:à|avec) (?:sa|son|ses|leurs?|la|le|les|une?))(?= )|(?:à|avec) l’)\\s?(.+)$', 'iu'),
  // « X et Y : appariez »
  /^(?:.+? : )?()?(.+?) et (.+?)(?: : |, )appari(?:ez|e)$/iu,
  // « Associer X et Y »
  new RegExp('(?:^|: )(?:' + pairVerb + ') (?:(?:chaque|le|la|les) |l’)?(.+?) (et) (?:(?:le|la|les|sa|son) |l’)?(.+)$', 'iu'),
];
// Un nom qui tient seul dans une question : ni liste, ni proposition, ni verbe.
const plainNoun = (text) =>
  text.split(' ').length <= 8 &&
  !/[,:?;()]|(?<!\p{L})(?:et|ou|chac\p{L}+|chaque|sa|son|ses|leurs?|sien\p{L}*|elles?|ils?|ce|celui|celle|autres|l’éliminer|l[ae] rechercher)(?!\p{L})/iu.test(text);
// « l’étape qu’elle bloque » → « étape » ; « trouble provoqué » reste entier.
const bareNoun = (text) =>
  text
    .replace(/^(?:(?:sa|son|ses|leurs?|la|le|les|une?|des) |l’)/iu, '')
    .replace(/(?:,| )(?:qu’|que |qui |dont |où |auquel |à laquelle |en cause|correspondante?s?$|associée?s?$|adéquate?$).*$/iu, '')
    .trim();
function readPairNouns(wording) {
  const text = wording.replace(/\s*[.?:!…]+\s*$/u, '');
  for (const [rank, pattern] of pairPatterns.entries()) {
    const found = text.match(pattern);
    if (!found) continue;
    const [left, link, right] = rank === 1 ? [found[2], '', found[3]] : [found[1], found[2], found[3]];
    const article = link.split(' ').pop().toLowerCase();
    return { left: bareNoun(left), right: bareNoun(right), article };
  }
  return null;
}
const pluralNouns = /^(?:niveaux|opioïdes|cancers|symptômes|métrorragies|précautions|signes|structures|pathogènes|vertiges|petits|gammaglobulines|bénéficiaires|polynucléaires|lésions|caractéristiques|dérivations)$/;
function askNoun(noun, article = '') {
  const [first] = noun.toLowerCase().split(/[ ’]/);
  const plural = /^(?:ses|les|leurs|aux)$/.test(article) || pluralNouns.test(first);
  const she = /^(?:sa|la|une)$/.test(article) || (!/^(?:au|le|un)$/.test(article) && feminineNouns.has(first));
  // Un sigle garde ses capitales, un mot perd la sienne.
  const word = /^\p{Lu}\p{Ll}/u.test(noun) && !properNouns.test(noun) ? noun[0].toLowerCase() + noun.slice(1) : noun;
  return (she ? 'quelle' : 'quel') + (plural ? 's' : '') + ' ' + word;
}
const pairQuestions = new Map();
// Ce que demande une paire : { left, right }, « quelle cause », « quel âge ».
function pairNouns(card) {
  if (pairQuestions.has(card.id)) return pairQuestions.get(card.id);
  const home = cardsById.get(card.id);
  const asked = {};
  const written = ednPaires.get(card.id);
  if (written) [asked.left, asked.right] = written;
  for (const wording of [home.opening.context, ...(variantsOf(home)?.e ?? [])]) {
    const nouns = readPairNouns(wording);
    if (!nouns) continue;
    if (!asked.left && nouns.left && plainNoun(nouns.left)) asked.left = askNoun(nouns.left);
    if (!asked.right && nouns.right && plainNoun(nouns.right)) asked.right = askNoun(nouns.right, nouns.article);
  }
  if (typeof ednVariantes !== 'undefined') pairQuestions.set(card.id, asked);
  return asked;
}
