'use strict';

// Sélectionne la prochaine carte dans la banque commune selon la difficulté et les pondérations. Les combos suivent les liens de la base clinique.

// Le tirage applique la pondération aux items avant de choisir une carte.
const comboLinks = new Map();
for (const [from, to, label] of ednGraph.transitions) {
  if (!comboLinks.has(from)) comboLinks.set(from, []);
  comboLinks.get(from).push({ to, label });
}
const cardsByAnswer = new Map(cards.map((card) => [card.idNode, card]));
// La fenêtre inclut les étapes de combo et reste valable après rechargement.
const varietyWindow = Math.max(8, Math.min(120, Math.floor(cards.length * 0.4)));
const cardsWithoutLca = cards.filter((card) => card.item !== 'lca');
const playable = () => (lcaEnabled ? cards : cardsWithoutLca);
// Difficulté ressentie : la note de l’auteur, corrigée par les réponses du
// joueur sur cette carte. Une erreur ou une réponse lente la rend plus dure,
// des réussites rapides la ramènent vers la note de départ (a priori 20 %
// d’échec, pesant comme une réponse).
function effectiveDifficulty(card, history) {
  const base = card.difficulty ?? 3;
  const record = history?.get(card.id);
  if (!record || !record.count) return base;
  const misses = record.count - record.correct + 0.3 * (record.slow ?? 0);
  return Math.max(1, Math.min(12, base + 4 * ((misses + 0.2) / (record.count + 1) - 0.2)));
}
// Le niveau ne restreint plus la banque : chaque carte garde une chance, qui
// décroît avec l’écart entre sa difficulté et le niveau. Quand aucune carte
// n’atteint le niveau, l’écart se compte depuis les cartes les plus proches.
const levelSpread = 1.5;
// Retourne la proximité de chaque carte, dans l’ordre de la liste.
function levelWeights(level, pool, history) {
  const gaps = pool.map((card) => Math.abs(effectiveDifficulty(card, history) - level));
  const nearest = gaps.reduce((best, gap) => Math.min(best, gap), Infinity);
  return gaps.map((gap) => Math.exp(-Math.max(0, gap - nearest) / levelSpread));
}
// Fenêtre de difficulté des combos : au moins ±2 autour du niveau, élargie
// jusqu’aux cartes existantes les plus proches.
function comboRadius(level) {
  const nearest = playable().reduce((best, card) => Math.min(best, Math.abs((card.difficulty ?? 3) - level)), Infinity);
  return Math.max(2, nearest + 1);
}

// Mots des réponses et des choix d’une carte (plus de 3 lettres).
function answerWords(card) {
  const input = card.input ?? {};
  const labels = [
    ...card.answers,
    ...(input.options ?? []).map((option) => option.label),
    ...(input.steps ?? []),
    ...(input.pairs ?? []).flat(),
    ...(input.items ?? []).map((entry) => entry[0]),
    ...(input.statements ?? []).map((entry) => entry[0]),
  ];
  return new Set(labels.flatMap((label) => labelKey(String(label)).split(' ')).filter((w) => w.length > 3));
}

// Cartes jumelles : deux items posent parfois la même question avec presque
// les mêmes réponses. Elles ne reviennent pas dans la même fenêtre de variété.
const twins = new Map();
const findTwins = inSteps(function* () {
  const groups = new Map();
  for (const [index, card] of cards.entries()) {
    if (index % 50 === 49) yield;
    const key = labelKey(card.opening?.context ?? '');
    if (key.split(' ').length < 4) continue;
    if (!groups.has(key)) groups.set(key, []);
    groups.get(key).push(card);
  }
  for (const group of groups.values()) {
    if (group.length < 2 || group.length > 12) continue;
    yield;
    const sets = group.map(answerWords);
    for (let a = 0; a < group.length; a++)
      for (let b = a + 1; b < group.length; b++) {
        const shared = [...sets[a]].filter((w) => sets[b].has(w)).length;
        if (shared / (sets[a].size + sets[b].size - shared) < 0.4) continue;
        for (const [x, y] of [[group[a].id, group[b].id], [group[b].id, group[a].id]]) {
          if (!twins.has(x)) twins.set(x, []);
          twins.get(x).push(y);
        }
      }
  }
});
// Les calculs qui portent sur toute la banque (jumelles, parenté) avancent
// pendant les temps libres (warmUp, game.js). Temps qu’un tirage peut encore leur
// donner s’ils ne sont pas finis : sans limite pour le simulateur, quelques
// millisecondes en jeu. Une partie lancée dès l’ouverture de la page fait donc
// ses premiers tirages sur un calcul partiel plutôt que de figer l’écran.
let drawPatience = Infinity;
const drawDeadline = () => (drawPatience === Infinity ? Infinity : performance.now() + drawPatience);
const twinsOf = (id) => twins.get(id) ?? [];
function withTwins(ids) {
  findTwins(drawDeadline());
  for (const id of [...ids]) for (const twin of twinsOf(id)) ids.add(twin);
  return ids;
}
function recentCardIds() {
  return withTwins(new Set(sessionAttempts().slice(-varietyWindow).map((attempt) => attempt.card)));
}

// Entraînement ciblé : une case, un item, une matière ou une liste d’erreurs.
// Le tirage se limite à ces cartes, sans combo. En mode « erreurs », une carte
// réussie sort de la liste ; l’entraînement s’arrête quand la liste est vide.
let focusPlan = null;
function setFocus(plan) {
  focusPlan = plan && plan.ids.size ? { ...plan, total: plan.ids.size, solved: 0 } : null;
  renderFocus();
}
function focusSelect(history) {
  const targets = cards.filter((card) => focusPlan.ids.has(card.id));
  const kept = targets.filter((card) => !isReported(card.id));
  const pool = kept.length ? kept : targets;
  const recent = new Set(
    sessionAttempts().slice(-Math.floor(pool.length / 2)).map((attempt) => attempt.card),
  );
  let candidates = pool.filter((card) => card.id !== lastCard && !recent.has(card.id));
  if (!candidates.length) candidates = pool.filter((card) => card.id !== lastCard);
  if (!candidates.length) candidates = pool;
  return weightedPick(candidates, (card) => {
    const record = history.get(card.id);
    return !record ? 4 : record.last.outcome === 'correct' ? 1 : 3;
  });
}
// Répétition espacée dans le tirage normal. Une carte ratée revient, d’abord
// en variante, après trois autres questions et 1 min au moins (puis plus loin
// si elle est encore ratée) ; une carte apprise revient quand
// son rappel estimé passe sous 85 %, plus souvent quand beaucoup sont dues (au plus ≈ 35 % des tirages).
const RELEARN_SHARE = 0.75;
function dueReview() {
  const now = Date.now();
  const states = memoryStates();
  const recent = withTwins(new Set(sessionAttempts().slice(-3).map((attempt) => attempt.card)));
  const due = [];
  for (const [id, state] of states) {
    if (state.due > now || id === lastCard || recent.has(id) || !cardsById.has(id)) continue;
    if (!drawable(cardsById.get(id))) continue;
    due.push({ card: cardsById.get(id), state });
  }
  if (!due.length) return null;
  const relearning = due.filter(({ state }) => !state.lastOk);
  // Les rappels d’erreurs occupent au plus ≈ RELEARN_SHARE des tirages : un
  // joueur qui rate beaucoup voit encore surtout des questions nouvelles.
  if (relearning.length && Math.random() < RELEARN_SHARE) {
    // Les erreurs du jour passent d’abord (3 fois sur 4) : celles des jours
    // précédents, revenues toutes ensemble, ne doivent pas retarder la
    // correction des nouvelles erreurs.
    const fresh = relearning.filter(({ state }) => state.last > now - 3 * 3600e3);
    const stale = relearning.filter(({ state }) => state.last <= now - 3 * 3600e3);
    const queue = fresh.length && (!stale.length || Math.random() < 0.75) ? fresh : stale;
    const { card, state } = queue.reduce((a, b) => (a.state.due <= b.state.due ? a : b));
    // Premier rappel : une variante (autre carte du même objectif), pour
    // réapprendre la notion et pas la forme ; la carte ratée revient ensuite
    // telle quelle, et ainsi de suite en alternance (choix de Neperion,
    // 2026-12-07 : retour plus rapide et en variante). Depuis le 2026-12-09,
    // la variante est proposée même quand beaucoup d’erreurs attendent : une
    // variante réussie ne fait revenir l’originale que 30 min plus tard, et une
    // carte ratée plusieurs fois s’espace (progression.js, relearnSteps), si bien
    // qu’un joueur qui rate beaucoup ne tourne plus sur les mêmes questions.
    const sibling = state.recalls % 2 === 0 ? siblingFor(card, states, recent, now) : null;
    if (sibling) {
      standInFor.set(sibling.id, card.id);
      return sibling;
    }
    return card;
  }
  const longTerm = due.filter(({ state }) => state.lastOk);
  // Les révisions occupent au plus ≈ 35 % des tirages : la banque reste à découvrir.
  if (!longTerm.length || Math.random() >= Math.min(0.35, 0.15 + 0.02 * longTerm.length)) return null;
  // Les plus probables aux EDN et les plus oubliées d’abord.
  const { card } = weightedPick(longTerm, ({ card, state }) =>
    cardShare(card) * (1.2 - cardMemory(state, now).green),
  );
  const relay = relayFor(card, states, recent, now);
  if (relay) relayedBy.set(relay.id, card.id);
  return relay ?? card;
}
// Carte posée à la place d’une carte ratée (id posée → id ratée), notée dans la tentative.
const standInFor = new Map();
// Carte voisine posée à la place d’une révision à échéance (id posée → id révisée).
const relayedBy = new Map();
const cardsByObjective = new Map();
for (const card of cards) {
  if (!cardsByObjective.has(card.objective)) cardsByObjective.set(card.objective, []);
  cardsByObjective.get(card.objective).push(card);
}
// Autre carte du même objectif, hors cartes récentes, jumelles ou en cours de
// réapprentissage ; de préférence jamais vue, et d’autant plus probable
// qu’elle partage de mots-réponses avec la carte ratée (même notion, autre forme).
function siblingFor(card, states, recent, now) {
  countKinWords(drawDeadline());
  const twins = new Set(twinsOf(card.id));
  const options = (cardsByObjective.get(card.objective) ?? []).filter((other) => {
    if (other.id === card.id || other.id === lastCard || twins.has(other.id) || recent.has(other.id)) return false;
    if (!cardsById.has(other.id) || isReported(other.id)) return false;
    const state = states.get(other.id);
    return !state || (state.lastOk && state.last < now - 10 * 60e3);
  });
  if (!options.length) return null;
  return weightedPick(options, (other) => (states.has(other.id) ? 1 : 3) * (0.15 + kinship(card, other)) ** 2);
}

// Parenté de deux cartes (0 à 1) : mots pleins communs des bonnes réponses
// (60 %) et de l’ensemble énoncé + bonnes réponses (40 %), les mots rares de la
// banque pesant plus. À partir de 0,4, les deux cartes portent presque toujours
// sur la même notion, sous un autre angle ou une autre modalité.
const kinWords = new Map();
const kinCount = new Map();
const kinStop = new Set(
  ('chez dans pour avec sans sont quel quelle quels quelles vrai faux plus chaque associer associe classer classe ' +
    'ordonner ordonne ranger range entre leur leurs cette').split(' '),
);
// Racines d’un mot de l’énoncé ; les mêmes mots reviennent sans cesse d’une carte à l’autre.
const kinStems = new Map();
function kinStemsOf(token) {
  let stems = kinStems.get(token);
  if (!stems) {
    stems = labelKey(token)
      .split(' ')
      .filter((word) => (word.length > 3 || /\d/.test(word)) && !kinStop.has(word))
      .map((word) => word.replace(/(ques|que|es|e|s|x)$/, ''));
    kinStems.set(token, stems);
  }
  return stems;
}
function kinWordsOf(card) {
  const input = card.input ?? {};
  const right =
    input.options?.filter((option) => option.correct).map((option) => option.label) ??
    input.pairs?.flat() ?? input.steps ?? input.statements?.map(([text]) => text) ??
    (input.items ? [...input.items.map(([label]) => label), ...input.columns] : card.answers.slice(0, 1));
  const collect = (words, texts) => {
    for (const text of texts) for (const token of String(text).split(' ')) for (const stem of kinStemsOf(token)) words.add(stem);
    return words;
  };
  const answer = collect(new Set(), right);
  return [answer, collect(new Set(answer), [card.opening?.context ?? ''])];
}
// Une carte sur cent, puis les suivantes : même inachevé, le compte reste
// représentatif de toute la banque.
let kinCounted = 0;
const countKinWords = inSteps(function* () {
  for (let start = 0; start < 100; start++)
    for (let index = start; index < cards.length; index += 100) {
      for (const word of kinWordsOf(cards[index])[1]) kinCount.set(word, (kinCount.get(word) ?? 0) + 1);
      if (++kinCounted % 25 === 0) yield;
    }
});
function kinSets(card) {
  if (!kinWords.has(card.id)) kinWords.set(card.id, kinWordsOf(card));
  return kinWords.get(card.id);
}
function kinship(card, other) {
  const weigh = (words) => words.reduce((sum, word) => sum + Math.log(Math.max(2, kinCounted) / (kinCount.get(word) ?? 1)) ** 2, 0);
  const cosine = (a, b) => {
    const norm = Math.sqrt(weigh([...a]) * weigh([...b]));
    return norm ? weigh([...a].filter((word) => b.has(word))) / norm : 0;
  };
  const [answerA, allA] = kinSets(card);
  const [answerB, allB] = kinSets(other);
  return 0.6 * cosine(answerA, answerB) + 0.4 * cosine(allA, allB);
}
// Révision à échéance : plutôt que de reposer la même carte, une voisine qui
// interroge la même notion (parenté ≥ 0,4), de préférence jamais vue. Le rappel
// réussi compte pour la carte d’origine (progression.js) : la notion est
// espacée normalement sans que la question elle-même soit apprise par cœur.
const KIN_THRESHOLD = 0.4;
function relayFor(card, states, recent, now) {
  countKinWords(drawDeadline());
  const twins = new Set(twinsOf(card.id));
  const options = [];
  for (const other of cardsByObjective.get(card.objective) ?? []) {
    if (other.id === card.id || other.id === lastCard || twins.has(other.id) || recent.has(other.id) || isReported(other.id)) continue;
    const state = states.get(other.id);
    if (state && !(state.lastOk && state.last < now - 5 * day)) continue;
    const kin = kinship(card, other);
    if (kin >= KIN_THRESHOLD) options.push({ other, weight: (state ? 1 : 4) * kin * kin, fresh: !state });
  }
  if (!options.length || Math.random() > (options.some((option) => option.fresh) ? 0.9 : 0.5)) return null;
  return weightedPick(options, (option) => option.weight).other;
}

// Appelé après chaque réponse notée : retire les erreurs corrigées.
function focusAnswered(cardId, outcome) {
  if (!focusPlan || !focusPlan.ids.has(cardId)) return false;
  if (outcome === 'correct') {
    focusPlan.solved++;
    if (focusPlan.mode !== 'theme') focusPlan.ids.delete(cardId);
  }
  const over = !focusPlan.ids.size;
  if (over) focusPlan = null;
  renderFocus();
  return over;
}
function renderFocus() {
  const banner = el('focusBanner');
  banner.hidden = !focusPlan;
  el('arena').toggleAttribute('data-focus', Boolean(focusPlan));
  if (!focusPlan) return;
  el('focusLabel').textContent = focusPlan.label;
  el('focusCount').textContent =
    focusPlan.mode !== 'theme'
      ? focusPlan.ids.size + ' à revoir · ' + focusPlan.solved + ' réussie' + (focusPlan.solved > 1 ? 's' : '')
      : focusPlan.ids.size + ' questions · ' + focusPlan.solved + ' réussie' + (focusPlan.solved > 1 ? 's' : '');
}

function selectCard() {
  const history = historyIndex();
  if (focusPlan) return focusSelect(history);
  const review = dueReview();
  if (review) return review;
  const duel = confusionDuel();
  if (duel) return duel;
  // Certaines phases secrètes tirent des questions un cran plus difficiles.
  const level = Math.min(maxLevel, calculate().level + secretLevelBoost());
  const recent = recentCardIds();
  const isFresh = (card) => card.id !== lastCard && !recent.has(card.id) && !isReported(card.id);
  let pool = playable().filter(isFresh);
  if (pool.length) pool = whatIfPool(pool, history);
  else {
    const alternatives = playable().filter((card) => card.id !== lastCard);
    const candidates = alternatives.length ? alternatives : playable();
    return candidates.reduce((oldest, card) =>
      (history.get(card.id)?.last.date ?? 0) < (history.get(oldest.id)?.last.date ?? 0) ? card : oldest,
    );
  }
  // Poids d’une carte = probabilité de son objectif aux EDN (data/modele.json),
  // partagée entre les cartes de l’objectif, × proximité de sa difficulté avec
  // le niveau × priorité aux cartes jamais vues. Les cartes déjà vues ne
  // reviennent presque que par la répétition espacée (dueReview), qui sait quand
  // les reposer et sous quelle variante.
  const closeness = levelWeights(level, pool, history);
  return weightedPick(pool, (card, index) => {
    const record = history.get(card.id);
    const review = !record ? 4 : record.last.outcome === 'correct' ? 0.15 : 0.6;
    return card.drawWeight * closeness[index] * review;
  });
}

// Probabilité de l’objectif répartie entre ses cartes.
const cardsPerObjective = new Map();
for (const card of cards)
  cardsPerObjective.set(card.objective, (cardsPerObjective.get(card.objective) ?? 0) + 1);
const objectiveProbability = (id) => ednProgramme.objectiveP[id] ?? 1e-5;
const cardShare = (card) => objectiveProbability(card.objective) / cardsPerObjective.get(card.objective);
// Poids d’un item : somme des probabilités de ses objectifs qui ont au moins une carte.
const coveredItemWeights = new Map();
for (const objective of cardsPerObjective.keys()) {
  const item = itemByObjective.get(objective);
  coveredItemWeights.set(item, (coveredItemWeights.get(item) ?? 0) + objectiveProbability(objective));
}
// Part de la LCA dans les tirages. Son coefficient aux EDN est élevé (≈ 15 %
// des points), mais elle porte sur 7 objectifs de cours seulement : bien moins
// d’informations à apprendre que le clinique. Elle est donc pondérée à la baisse
// (choix de Neperion, 2026-12-06). Son poids suit celui des items couverts.
const LCA_SHARE = 0.06;
{
  const lcaShare = LCA_SHARE;
  const clinical = [...coveredItemWeights].reduce((sum, [item, w]) => (item === 'lca' ? sum : sum + w), 0);
  if (coveredItemWeights.has('lca') && clinical)
    coveredItemWeights.set('lca', (clinical * lcaShare) / (1 - lcaShare));
}
const coveredItemWeight = (item) => coveredItemWeights.get(item) ?? 1e-5;
// Facteur appliqué aux cartes d’un item pour que leur somme vaille le poids de
// l’item (il ne diffère de 1 que pour la LCA, recalée à sa part réelle).
const rawItemWeights = new Map();
for (const card of cards) rawItemWeights.set(card.item, (rawItemWeights.get(card.item) ?? 0) + cardShare(card));
const itemScale = (item) => coveredItemWeight(item) / (rawItemWeights.get(item) || 1);
// Part fixe du poids d’une carte : elle ne dépend ni du joueur ni du niveau.
for (const card of cards) card.drawWeight = cardShare(card) * itemScale(card.item);

// Chaque candidat occupe une portion de la somme des poids. On tire un
// point dans cette somme, puis on repère la portion correspondante.
function weightedPick(list, weight) {
  const weights = list.map(weight);
  let draw = Math.random() * weights.reduce((sum, value) => sum + value, 0);
  for (let index = 0; index < list.length; index++) {
    draw -= weights[index];
    if (draw <= 0) return list[index];
  }
  return list.at(-1);
}
// Affecte une seule observation à chaque combo terminé ou interrompu.
function comboResults() {
  const results = [];
  const history = sessionAttempts();
  for (let i = history.length - 1; i >= 0 && results.length < 12; i--) {
    if (typeof history[i].comboCompleted === 'boolean' && history[i].outcome !== 'ungraded')
      results.push(history[i].comboCompleted);
  }
  return results;
}

// Rampe des combos : 10 % de chances au départ, jusqu’à 70 % en maîtrise.
// La longueur maximale vaut 2 + le nombre de combos réussis d’affilée (plafond 8) :
// un échec ramène le plafond à 2, si bien que les combos longs sont coupés court.
const comboMaxLength = 8;
function comboStreak(results) {
  let streak = 0;
  while (streak < results.length && results[streak]) streak++;
  return streak;
}
function planCombo(card, level) {
  if (focusPlan) return null;
  const results = comboResults();
  const completed = results.filter(Boolean).length;
  const mastery = completed / (results.length + 3);
  const aurora = activeSecret?.def.id === 'aurore' ? 0.45 : 0;
  if (Math.random() >= 0.1 + 0.6 * mastery + aurora) return null;

  const cap = Math.min(comboMaxLength, 2 + comboStreak(results));
  let limit = 2;
  while (limit < cap && Math.random() < 0.5 + 0.4 * mastery) limit++;
  const path = [{ card, label: '' }];
  const visited = new Set([card.idNode]);
  const recent = recentCardIds();
  const radius = comboRadius(level);

  // Essayer les branches dans un ordre aléatoire. Une branche plus courte
  // ne doit pas masquer un parcours complet de la taille tirée.
  function extend(length) {
    if (path.length === length) return true;
    const choices = (comboLinks.get(path.at(-1).card.idNode) || []).filter(
      (link) =>
        !visited.has(link.to) &&
        !recent.has(cardsByAnswer.get(link.to).id) &&
        drawable(cardsByAnswer.get(link.to)) &&
        Math.abs((cardsByAnswer.get(link.to).difficulty ?? 3) - level) <= radius,
    );
    while (choices.length) {
      const [next] = choices.splice(Math.floor(Math.random() * choices.length), 1);
      visited.add(next.to);
      path.push({ card: cardsByAnswer.get(next.to), label: next.label });
      if (extend(length)) return true;
      path.pop();
      visited.delete(next.to);
    }
    return false;
  }

  for (let length = limit; length >= 2; length--) {
    if (extend(length)) return { path, done: 0 };
  }
  return null;
}
