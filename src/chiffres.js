'use strict';

// Questions chiffrées au curseur (2026-12-28, demande de l’auteur : « le slider est
// la variation la plus évidente » quand on demande un seuil, une dose, un délai).
// L’échelle est tirée des propositions du choix unique : même unité, mêmes ordres
// de grandeur. La question n’est convertie que si presque toutes ses propositions
// se lisent comme des nombres comparables ; les autres restent en choix unique.
const numberText = '\\d{1,3}(?:[ \\u00a0\\u202f]\\d{3})+|\\d+(?:[.,]\\d+)?';
const quantityPattern = new RegExp('^(\\D*?)(' + numberText + ')(?: ?(?:à|et|-|–) ?(' + numberText + '))?(\\D*|\\s*(?:/|sur) ?\\d+)$', 'iu');
const numberOf = (text) => parseFloat(text.replace(/[ \u00a0\u202f]/g, '').replace(',', '.'));
// Ce qui peut précéder un nombre sans en faire un nom (« Stade 3 », « Classe 2 »).
const comparators =
  /^(?:[<>≤≥]|moins de|plus de|au moins|au plus|jusqu’à|jusqu’au|à partir de|dès|avant|après|dans les|sous|toutes les|tous les|chaque|au-delà de|au-dessous de|en dessous de|au-dessus de|supérieure?s? à|inférieure?s? à|maximum|minimum|sur|pendant|à)$/iu;
const rounding = /^(?:≈|~|environ|vers|autour de|près de)$/iu;
const hoursIn = { seconde: 1 / 3600, minute: 1 / 60, heure: 1, h: 1, jour: 24, j: 24, semaine: 168, mois: 730.5, an: 8766 };
// Durées usuelles, de la minute à la vie entière, quand les propositions mêlent les unités.
const durations = [
  ...[5, 10, 20, 30].map((n) => [n, 'secondes']),
  ...[1, 2, 5, 10, 15, 20, 30, 45].map((n) => [n, 'minutes']),
  ...[1, 2, 3, 4, 6, 8, 12, 24, 48, 72].map((n) => [n, 'heures']),
  ...[5, 7, 10, 14, 21].map((n) => [n, 'jours']),
  ...[[1, 'mois'], [6, 'semaines'], [2, 'mois'], [3, 'mois'], [4, 'mois'], [6, 'mois'], [9, 'mois'], [1, 'ans'], [18, 'mois']],
  ...[2, 3, 5, 7, 10, 15, 20, 30, 40].map((n) => [n, 'ans']),
];
const singular = (word) => (/(?:mois|fois|temps|pas|cas|os|[^s]ss)$/i.test(word) ? word : word.replace(/s$/i, ''));
const unitWord = /^\p{Ll}{2,}$/u;
const shortUnits = /^(?:mg|kg|cg|ng|ml|cl|dl|sa|min|ms|µ\S+|μ\S+|cm|mm|km|mol|mmol|kcal|log|bpm|met|ds|tr|db|gy|sur)$/i;
// « 2 critères », « 1 critère » : seul le premier mot de l’unité s’accorde.
function agree(value, unit) {
  const [, space, word, rest] = unit.match(/^(\s*)([^\s/]*)([^]*)$/u);
  if (!unitWord.test(word) || shortUnits.test(word)) return unit;
  const base = singular(word);
  return space + (value < 2 || /[sxz]$/.test(base) ? base : base + 's') + rest;
}
// « Tous les ans », « toutes les 6 heures ».
const everyPhrase = (text) =>
  text
    .replace(/^tou(?:te)?s les(?= .*(?:heure|semaine|minute|seconde))/i, 'Toutes les')
    .replace(/^toutes les(?= .*(?:mois|ans?|jour)s?)/i, 'Tous les')
    .replace(/^(Tous les) 1 (mois|jour|an)s?/i, (_, every, unit) => every + ' ' + unit + (unit === 'mois' ? '' : 's'))
    .replace(/^(Toutes les) 1 (heure|semaine|minute|seconde)s?/i, '$1 $2s');
const writeNumber = (value, useGrouping = true) => value.toLocaleString('fr-FR', { maximumFractionDigits: 4, useGrouping });

// Proportions écrites en toutes lettres ou en fraction : « environ un tiers », « 1 sur 4 »,
// « neuf cas sur dix ». Elles se règlent en pour cent ; en dessous d’une sur dix,
// c’est le rapport lui-même qui se retient (« 1 sur 250 », « 1/160 »).
const numberWords = {
  un: 1, une: 1, deux: 2, trois: 3, quatre: 4, cinq: 5, six: 6, sept: 7, huit: 8, neuf: 9, dix: 10,
  quinze: 15, vingt: 20, trente: 30, quarante: 40, cinquante: 50, cent: 100, mille: 1000,
};
const partWords = {
  demi: 2, tiers: 3, quart: 4, cinquième: 5, dixième: 10, quinzième: 15, vingtième: 20, trentième: 30, cinquantième: 50, centième: 100, millième: 1000,
};
const wordNumber = (text) => {
  if (/\d/.test(text)) return numberOf(text);
  const words = text.toLowerCase().split(' ');
  return words.reduce((product, word) => product * (numberWords[word.replace(/^(cent|mille)s$/, '$1')] ?? NaN), 1);
};
const aboutWords = '(≈|~|environ|vers|près de|près d’|jusqu’à)?\\s*';
const ratioPattern = new RegExp(
  '^' + aboutWords + '(' + numberText + '|\\p{L}+)(?: \\p{Ll}+)?(?: ?/ ?| (?:sur|pour) )(' + numberText + '|\\p{L}+(?: \\p{L}+)?)(?: \\p{Ll}+)?$',
  'iu',
);
const partPattern = new RegExp(
  '^' + aboutWords + '(?:l[ae]s? |les )?(?:(moitié)|(un|deux|trois|quatre|neuf)? ?(tiers|quart|\\p{L}+ième)s?)(?: des cas)?(?: environ)?$',
  'iu',
);
function readRatio(label) {
  const part = label.match(partPattern);
  if (part) return part[2] ? [1, 2] : [numberWords[part[3]?.toLowerCase()] ?? 1, partWords[part[4].toLowerCase()]];
  const ratio = label.match(ratioPattern);
  if (ratio) return [wordNumber(ratio[2]), wordNumber(ratio[3])];
  if (/^(?:presque|quasi|la quasi)[ -](?:tou(?:te)?s|totalité)$/i.test(label)) return [95, 100];
  if (/^(?:tou(?:te)?s|(?:environ |presque )?la totalité)$/i.test(label)) return [1, 1];
  return null;
}
const aboutRatio = /^(?:≈|~|vers |près d|jusqu’)|environ/i;
function readProportion(label) {
  const ratio = readRatio(label);
  if (!ratio) return readQuantity(label);
  const percent = (100 * ratio[0]) / ratio[1];
  if (!(percent > 0) || percent > 100) return null;
  // « Un tiers » : entre 30 et 35 % ; un nombre rond reste seul.
  const round = percent < 10 || isMultiple(percent, 5);
  const [low, high] = round ? [rounded(percent), rounded(percent)] : [Math.floor(percent / 5) * 5, Math.ceil(percent / 5) * 5];
  return { low, high, before: '', about: aboutRatio.test(label), after: ' %', unit: '%', rest: '' };
}
function readOdds(label) {
  const ratio = readRatio(label);
  if (!ratio || ratio[0] !== 1 || !(ratio[1] > 1)) return null;
  return { low: ratio[1], high: ratio[1], before: /\//.test(label) ? '1/' : '1 sur', after: '', unit: '1 sur', rest: '' };
}

function readQuantity(label) {
  const parts = label.match(quantityPattern);
  if (!parts) return null;
  const between = /^entre$/i.test(parts[1].trim());
  // « 48 et 96 heures » : deux dates, pas une fourchette.
  if (parts[3] && !between && / et /.test(label)) return null;
  const before = between ? '' : parts[1].trim();
  const after = parts[4].trimEnd();
  if (before && !comparators.test(before) && !rounding.test(before)) return null;
  // « 3e jour », « 2 premiers mois », « 10^3 », « 12, modéré » : pas une quantité à régler.
  if (/^(?:,|(?:e|er|re|ère|ème)(?!\p{L})| premi|[\^×:]|\/$)/iu.test(after)) return null;
  const low = numberOf(parts[2]);
  const high = parts[3] ? numberOf(parts[3]) : low;
  if (!(low >= 0) || high < low) return null;
  const words = after.trim().split(/\s+/);
  const time = hoursIn[singular(words[0].toLowerCase())];
  return {
    low,
    high,
    before,
    about: rounding.test(before),
    after,
    unit: words.map(singular).join(' ').toLowerCase(),
    hours: time,
    rest: words.slice(1).join(' '),
  };
}
const sameSide = (a, b) => (a.about || !a.before) === (b.about || !b.before) && (a.about || !a.before || a.before.toLowerCase() === b.before.toLowerCase());

const linearSteps = [0.01, 0.05, 0.1, 0.5, 1, 5, 10, 50, 100, 500, 1000, 5000, 10000, 50000, 100000, 500000, 1000000];
const isMultiple = (value, step) => Math.abs(value / step - Math.round(value / step)) < 1e-6;
const rounded = (value) => Number(value.toPrecision(10));
// Crans réguliers : le plus grand pas rond qui passe par la réponse et laisse au moins
// huit crans, dont un de chaque côté de la réponse (« bound » : valeur indépassable).
function linearScale(low, high, from, to, whole, bound) {
  for (const step of [...linearSteps].reverse()) {
    if (whole && step < 1) break;
    if (!isMultiple(low, step) || !isMultiple(high, step)) continue;
    const first = Math.max(whole && step === 1 && from < 1 ? 0 : 1, Math.ceil(from / step - 1e-6));
    const last = Math.floor(to / step + 1e-6);
    const size = last - first + 1;
    const finest = whole && step === 1;
    if (size < 8 && !(finest && size >= 5)) continue;
    if (first * step > low - step / 2 && !(finest && low <= 1)) continue;
    if (last * step < high + step / 2 && high !== bound) continue;
    // Échelle trop fine pour tout montrer : seulement les environs de la réponse.
    const start = Math.max(first, Math.round(low / step) - 18);
    const end = Math.min(last, Math.round(high / step) + 18);
    if (size > 40 && high - low > 10 * step) return null;
    return Array.from({ length: end - start + 1 }, (_, i) => rounded((start + i) * step));
  }
  return null;
}
// Crans de plus en plus larges (10, 15, 20, 30, 40, 50…) quand les propositions vont du simple au centuple.
function wideScale(low, high, from, to, whole) {
  const values = [low, high];
  for (let power = -3; power <= 7; power++)
    for (const mantissa of [1, 1.5, 2, 3, 4, 5, 6, 8]) {
      const value = rounded(mantissa * 10 ** power);
      const near = (target) => Math.max(value / target, target / value) < 1.15;
      if (value >= from && value <= to && !near(low) && !near(high) && (!whole || Number.isInteger(value))) values.push(value);
    }
  return [...new Set(values)].sort((a, b) => a - b);
}

// Un sérum se dilue de moitié en moitié : 1/10, 1/20, 1/40…
function titreScale({ before, low }) {
  const titres = Array.from({ length: 10 }, (_, i) => 10 * 2 ** i);
  return before === '1/' && titres.includes(low) ? titres : null;
}

// Grandeurs qui se retiennent à peu près : une proportion, une fréquence, une moyenne.
const roughQuestion =
  /\b(proportion|part|pourcentage|frequence|taux de (?:guerison|recidive|succes|reussite|reponse|mortalite|survie)|survie|mortalite|letalite|prevalence|incidence|en moyenne|moyenne?|habituel|habituelle|ordre de grandeur|estimation|quelle fraction)\b/;
const firmQuestion = /\b(seuil|cible|objectif|au dessus|en dessous|au dela|a partir|limite|minimum|maximum|minimale?|maximale?|dose|definit|definition|critere|separe|distingue|recommandee?|legale?|rembourse)\b/;
// Ni quantité ni mesure : un numéro de téléphone, un article de loi, un type.
const labelQuestion = /\b(numero|appeler|article|tableau|quels? types?|types de|quelle classe|quel stade|quelle categorie|quelle cote|score oms|performance status|quel chiffre|quel serogroupe|quel genotype|quelle annee|en quelle annee)\b/;
// « 2 critères sur 3 », « ≥ 3 sur 5 » : un compte, pas une proportion.
const countQuestion = /\b(criteres?|score|echelle|zones?|dimensions?|categories|points?|note|schema|rythme|rapport|sex ratio|repartition)\b/;
const boundsQuestion = /\b(bornes|intervalle|fourchette|tranche|plage|entre quel|entre quelles?|quelles valeurs)\b/;

const quantityCache = new Map();
// Lecture d’un choix unique chiffré : réponse, valeurs proposées, unité ; null s’il n’en est pas un.
function quantityOf(card) {
  if (quantityCache.has(card.id)) return quantityCache.get(card.id);
  // Lue sur la carte d’origine : le résultat ne dépend pas de la reformulation tirée.
  const { input, opening, item } = cardsById.get(card.id) ?? card;
  const options = [...new Set([...input.options.map((option) => option.label), ...(variantsOf(card)?.d ?? [])])];
  const answer = input.options.find((option) => option.correct)?.label ?? '';
  const context = labelKey(opening?.context ?? '');
  let found = null;
  if (!labelQuestion.test(context) && !negativeStem.test(context)) {
    const ratio = countQuestion.test(context) ? null : readRatio(answer);
    found = scaleOf(readQuantity, answer, options, context);
    if (!found && ratio) found = scaleOf(ratio[0] / ratio[1] >= 0.1 ? readProportion : readOdds, answer, options, context);
  }
  if (found) {
    const { right } = found;
    found.rough = item !== 'lca' && (right.about || (!right.before && roughQuestion.test(context) && !firmQuestion.test(context)));
  }
  quantityCache.set(card.id, found);
  return found;
}
function scaleOf(read, answer, options, context) {
  const right = read(answer);
  // « Quelle fourchette ? » : une position isolée du curseur ne répondrait pas.
  if (!right || (right.high > right.low && (right.low === 0 || boundsQuestion.test(context)))) return null;
  const like = options.map(read).filter((other) => other && sameSide(right, other));
  const same = like.filter((other) => other.unit === right.unit);
  const timed = right.hours ? like.filter((other) => other.hours && other.rest === right.rest) : [];
  const pool = same.length === like.length || same.length >= timed.length ? same : timed;
  return pool.length >= 4 && pool.length >= options.length * 0.55 ? { right, pool, context, mixed: pool === timed } : null;
}

// Curseur tiré au sort autour de la réponse : bornes différentes à chaque passage,
// bonne valeur jamais à la même place, zone acceptée pour une fourchette.
function quantityField(card) {
  const quantity = quantityOf(card);
  if (!quantity) return null;
  const { right, pool, context, rough } = quantity;
  const side = right.about || !right.before ? '' : right.before + (right.before === '1/' ? '' : ' ');
  // Valeur indépassable : 100 %, une note « 6/10 », « combien sur 9 ? », un Glasgow à 15.
  const total = Number((right.after.match(/^\s*(?:\/|sur )\s*(\d+)/) ?? context.match(/\bsur (\d+)\b/))?.[1]);
  const percent = /^\s*%/.test(right.after) || (/\b(?:sur|pour) (?:cent|100)\b/.test(context) && right.high <= 100);
  const bound = percent ? 100 : /glasgow/.test(context) && !right.after ? 15 : total >= right.high ? total : Infinity;
  // Une heure, un an : l’échelle descend aussi sous l’unité.
  const mixed = quantity.mixed || (right.hours && right.low <= 2);
  let crans;
  let low = right.low;
  let high = right.high;
  if (mixed) {
    low *= right.hours;
    high *= right.hours;
    const reach = pool.flatMap((other) => [other.low * other.hours, other.high * other.hours]);
    const from = Math.min(...reach, low / 3);
    const to = Math.max(...reach, high * 3);
    const own = [...new Set([right.low, right.high])].map((n) => [n * right.hours, n, right.after.trim().split(/\s+/)[0]]);
    crans = [
      ...own,
      ...durations
        .map(([n, unit]) => [n * hoursIn[singular(unit)], n, unit])
        .filter(([hours]) => hours >= from && hours <= to && own.every(([mine]) => Math.max(mine / hours, hours / mine) > 1.15)),
    ]
      .sort((a, b) => a[0] - b[0])
      .map(([hours, n, unit]) => ({ size: hours, text: everyPhrase(side + writeNumber(n) + agree(n, ' ' + unit) + (right.rest ? ' ' + right.rest : '')) }));
  } else {
    const reach = pool.flatMap((other) => [other.low, other.high]);
    // Une dose de 1 mg se règle aussi au dixième ; « 1 critère », non.
    const whole = reach.every(Number.isInteger) && !(low <= 2 && (percent || shortUnits.test(right.unit.split(/[\s/]/)[0])));
    // « 2024 » est une année, « 2 000 » un nombre.
    const grouping = !card.input.options.some((option) => /\d{4}/.test(option.label));
    // Réponse au bord des propositions : l’échelle continue un peu plus loin.
    let from = Math.min(...reach);
    let to = Math.max(...reach);
    if (from >= low) from = low / 2;
    if (to <= high) to = high * 1.5;
    to = Math.max(high, Math.min(to, bound));
    const wide = to / Math.max(from, high / 1000) > 15;
    const near = [Math.max(from, low / 5), Math.min(to, Math.max(high * 4, low + 6))];
    const values =
      titreScale(right) ??
      (!wide || total || (percent && high >= 20) ? linearScale(low, high, near[0], near[1], whole, bound) : null) ??
      wideScale(low, high, Math.max(from, low / 30), Math.min(to, high * 30), whole);
    crans = values.map((n) => ({ size: n, text: everyPhrase(side + writeNumber(n, grouping) + agree(n, right.after)) }));
  }
  // Ordre de grandeur : à 20 % près, à 5 points près pour un pourcentage, à 10 % près pour un âge.
  let slack = 0;
  if (rough && low === high && !(percent && low >= 99) && !/°/.test(right.after))
    slack = percent && low >= 15 ? Math.min(5, (100 - low) / 3) : low * (percent || !/^ans?$/.test(right.unit) || right.low < 30 ? 0.2 : 0.1);
  const fits = ({ size }) => size >= low - slack - 1e-9 && size <= high + slack + 1e-9;
  const first = crans.findIndex(fits);
  const last = crans.findLastIndex(fits);
  if (crans.length < 5 || (last - first + 1) / Math.min(crans.length, 16) > 0.4) return null;
  // Fenêtre d’au plus seize crans (un peu plus pour une large fourchette), décalée au hasard.
  const size = Math.min(crans.length, Math.max(16, (last - first + 1) * 3));
  // La réponse n’est au bord que si l’échelle s’y arrête vraiment.
  const start = randomInt(
    Math.max(0, Math.min(last - size + 2, crans.length - size)),
    Math.max(0, Math.min(first - 1, crans.length - size)),
  );
  const shown = crans.slice(start, start + size);
  return {
    label: 'Valeur',
    answer: card.input.options.find((option) => option.correct).label,
    min: 0,
    max: shown.length - 1,
    step: 1,
    value: shown.findIndex(({ size: n }) => Math.abs(n - low) < 1e-9),
    low: first - start,
    high: last - start,
    crans: shown.map(({ text }) => text),
  };
}
