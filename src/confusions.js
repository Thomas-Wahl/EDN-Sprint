'use strict';

// Confusions du joueur (2026-12-28, idée approuvée par l’auteur). Répondre X quand
// la réponse est Y dit que les deux notions se ressemblent pour lui. Le couple est
// alors gardé, et X revient comme piège dans les autres questions dont la réponse
// est Y (ou Y dans celles dont la réponse est X), jusqu’à deux réussites à un jour
// d’écart. X n’est jamais ajouté à une question qui ne le contient pas déjà : là
// où la banque le propose, on sait qu’il est faux.

// Un même nom sous toutes ses formes (« Maladie de Crohn », « Crohn »).
const notionKey = (label) => labelKey(notionOf(label)?.names[0] ?? bareName(label));
const pairKey = (a, b) => [notionKey(a), notionKey(b)].sort().join(' | ');
const rightLabel = (card) =>
  card.input ? card.input.mode === 'single' && card.input.options.find((option) => option.correct).label : card.answers[0];
const CONFUSION_WINS = 2;

// Mauvaise réponse gardée avec la tentative (champ « faux »). Une réponse écrite
// ne compte que si c’est une notion connue.
function confusedLabel(card, missed, typed) {
  if (!missed || (card.form && !['rappel', 'envers'].includes(card.form))) return undefined;
  const origin = cardsById.get(card.id);
  const right = origin && rightLabel(origin);
  if (!right || (origin.input && quantityOf(origin))) return undefined;
  if (typed ? !notionOf(typed) : origin.input?.mode !== 'single') return undefined;
  // À l’envers, choisir la description d’une angine pour « péricardite » confond les deux noms.
  const label = typed ? notionOf(typed).names[0] : (missed.name ?? missed.label);
  return notionKey(label) === notionKey(right) ? undefined : label;
}

const confusions = runningTally(
  () => new Map(),
  (pairs, attempt) => {
    const card = cardsById.get(attempt.card);
    if (!card || attempt.outcome === 'ungraded') return;
    if (attempt.piege && attempt.outcome === 'correct') {
      const entry = pairs.get(attempt.piege);
      // Deux réussites le même jour n’en font qu’une.
      if (entry && !(entry.won > attempt.date - day / 2)) {
        entry.wins++;
        entry.won = attempt.date;
      }
    }
    if (!attempt.faux || attempt.outcome !== 'incorrect') return;
    const right = rightLabel(card);
    if (!right) return;
    const key = pairKey(right, attempt.faux);
    const entry = pairs.get(key) ?? { key, count: 0 };
    pairs.set(key, Object.assign(entry, { right, said: attempt.faux, last: attempt.date, won: 0, wins: 0, count: entry.count + 1, home: card.id }));
  },
);
const activeConfusion = (entry) => entry && entry.wins < CONFUSION_WINS;

// Piège à montrer dans ce tirage : l’autre moitié d’un couple confondu.
function confusionIn(right, wrong) {
  if (!confusions().size) return null;
  let best = null;
  for (const option of wrong) {
    const entry = confusions().get(pairKey(right, option.label));
    if (activeConfusion(entry) && !(best?.entry.last > entry.last)) best = { entry, option };
  }
  return best;
}

// Question qui oppose un couple confondu, posée plus tard : dix minutes après
// l’erreur, puis un jour après une réussite. Jamais une question vue depuis moins
// d’un jour. Au plus un tirage sur quatre, et seulement quand un couple attend.
const DUEL_SHARE = 0.25;
function confusionDuel() {
  if (typeof homesOf !== 'function' || demoAttempts || Math.random() >= DUEL_SHARE) return null;
  const now = Date.now();
  const waiting = [...confusions().values()]
    .filter((entry) => activeConfusion(entry) && now > (entry.won ? entry.won + day : entry.last + 10 * 60e3))
    .sort((a, b) => a.last - b.last);
  for (const entry of waiting.slice(0, 12)) {
    const card = duelCard(entry, now);
    if (card) return card;
  }
  return null;
}
function duelCard(entry, now) {
  const history = historyIndex();
  const recent = recentCardIds();
  const options = [];
  for (const [right, other] of [[entry.right, entry.said], [entry.said, entry.right]]) {
    const key = notionKey(other);
    for (const card of homesOf(right)) {
      if (card.input?.mode !== 'single' || recent.has(card.id) || !drawable(card)) continue;
      const last = history.get(card.id)?.last.date;
      if (last > now - day) continue;
      const traps = [...card.input.options.filter((option) => !option.correct).map((option) => option.label), ...(variantsOf(card)?.d ?? [])];
      if (traps.some((label) => notionKey(label) === key)) options.push({ card, weight: last ? 1 : 4 });
    }
  }
  return options.length ? weightedPick(options, ({ weight }) => weight).card : null;
}

// Mot de correction sur le couple : ce que cette question vient de prouver.
// « before » : le couple tel qu’il était avant la réponse.
const shortDate = (time) => new Date(time).toLocaleDateString('fr-FR', { day: 'numeric', month: 'long' });
function confusionNote(before, attempt) {
  if (!before) return null;
  const pair = '« ' + before.said + ' » et « ' + before.right + ' »';
  const now = confusions().get(before.key);
  if (attempt.outcome === 'correct')
    return (activeConfusion(now) ? 'Bien distingués · ' : 'Confusion levée · ') + pair + ', confondus le ' + shortDate(before.last);
  return attempt.faux && now?.count > before.count ? 'Encore confondus · ' + pair : null;
}

// Couples encore à départager, pour l’onglet Mémoire.
function confusionList() {
  const pairs = [...confusions().values()].filter(activeConfusion).sort((a, b) => b.last - a.last);
  if (!pairs.length) return [];
  const list = dashboardNode('ul', undefined, 'plain-list');
  for (const { said, right, last, wins } of pairs.slice(0, 20))
    list.append(dashboardNode('li', said + ' ↔ ' + right + ' · confondus le ' + shortDate(last) + (wins ? ' · une réussite, encore une à confirmer' : '')));
  return [
    dashboardNode('h3', 'Confusions à lever · ' + pairs.length),
    dashboardNode('p', 'Chaque couple revient en piège dans d’autres questions, jusqu’à deux réussites à un jour d’écart.', 'dashboard-hint'),
    list,
  ];
}
