'use strict';

// Calcule les scores et la difficulté à partir des tentatives admissibles. La démo garde son propre historique.

// Les anciennes tentatives restent exportables. La couverture clinique se calcule sur les cartes actives.
const graded = ['correct', 'incorrect', 'timeout', 'skipped'];
const previousCurveVersion = 6;
const recoveryLength = 3;
let demoAttempts = null;
const sessionAttempts = () => demoAttempts ?? attempts;
// Option : la LCA peut être retirée du tirage et des statistiques.
let lcaEnabled = true;
try {
  lcaEnabled = localStorage.getItem('edn-sprint-lca') !== 'off';
} catch {}
const inScope = (item) => lcaEnabled || item !== 'lca';

// Bilans de l’historique (niveau, réponses par carte, mémoire) : chacun garde son
// résultat et n’ajoute que les nouvelles réponses, au lieu de tout relire
// plusieurs fois par question. Il repart de zéro quand la liste change (démo,
// import) ou quand une réponse déjà comptée est corrigée (attemptEdited).
let attemptEdits = 0;
const attemptEdited = () => attemptEdits++;
function runningTally(begin, add) {
  let list = null,
    last = null,
    seen = 0,
    edits = 0,
    tally;
  return () => {
    const all = sessionAttempts();
    if (all !== list || edits !== attemptEdits || (seen && all[seen - 1] !== last)) {
      list = all;
      edits = attemptEdits;
      seen = 0;
      tally = begin();
    }
    for (; seen < all.length; seen++) add(tally, all[seen]);
    last = all[seen - 1];
    return tally;
  };
}
const levelTally = runningTally(
  () => ({
    accuracy: 0.78,
    level: 2,
    bestLevel: 2,
    recovery: 0,
    correctCount: 0,
    streak: 0,
    count: 0,
    changed: 0,
    score: 0,
  }),
  (tally, attempt) => {
    let { accuracy, level, bestLevel, recovery, correctCount, streak, count, changed, score } = tally;
    score += attempt.points;
    // Les anciens points restent dans le total. Seules les cartes actives calibrent la difficulté.
    if (
      retiredCardIds.has(attempt.card) ||
      !attempt.timed ||
      (attempt.curve !== curveVersion && attempt.curve !== previousCurveVersion) ||
      attempt.outcome === 'ungraded'
    ) {
      tally.score = score;
      return;
    }
    // Série : bonnes réponses consécutives, rapides ou non.
    streak = attempt.outcome === 'correct' ? streak + 1 : 0;
    const legacy = attempt.curve === previousCurveVersion;
    if (!graded.includes(attempt.outcome) || (legacy && attempt.outcome === 'skipped')) {
      Object.assign(tally, { streak, score });
      return;
    }

    const correct = attempt.outcome === 'correct';
    count++;
    correctCount += Number(correct);
    accuracy += 0.18 * (Number(correct) - accuracy);
    recovery = !legacy && level < bestLevel && correct ? recovery + 1 : 0;

    // Un palier déjà atteint se récupère en trois bonnes réponses de suite.
    // Pour un nouveau palier, la cadence dépend aussi du taux de réussite cumulé.
    const recovering = recovery >= recoveryLength;
    const newMilestone = !legacy && level === bestLevel && accuracy > 0.85;
    const extra = newMilestone
      ? Math.max(0, Math.min(3, Math.round((0.96 - correctCount / count) * 16)))
      : 0;
    if (recovering || (count >= 8 && count - changed >= 7 + extra)) {
      const change = recovering || accuracy > 0.85 ? 1 : accuracy < 0.7 ? -1 : 0;
      const next = Math.max(1, Math.min(maxLevel, level + change));
      if (next !== level) {
        changed = count;
        recovery = 0;
        bestLevel = Math.max(bestLevel, next);
      }
      level = next;
    }
    Object.assign(tally, { accuracy, level, bestLevel, recovery, correctCount, streak, count, changed, score });
  },
);
function calculate() {
  const { level, bestLevel, recovery, streak, score } = levelTally();
  return {
    level,
    bestLevel,
    recovery,
    streak,
    score,
    intensity: Math.min(4, Math.floor(streak / 3) + Math.floor((level - 1) / 3)),
  };
}
function render() {
  const stats = calculate();
  el('streak').textContent = stats.streak;
  el('level').textContent = stats.level + ' / ' + maxLevel;
  const recoveryStatus = el('levelRecovery');
  recoveryStatus.hidden = stats.level >= stats.bestLevel;
  recoveryStatus.textContent = recoveryStatus.hidden
    ? ''
    : 'Remontée ' + stats.recovery + ' / ' + recoveryLength;
  el('arena').style.setProperty('--intensity', stats.intensity);
  el('arena').dataset.intensity = stats.intensity;
  renderDashboard(historyIndex());
  renderSecretCollection();
}

// Regroupe les tentatives par identifiant de carte pour alimenter les vues
// diagrammées sans rescanner tout l’historique pour chaque objectif.
const historyIndex = runningTally(
  () => new Map(),
  (entries, attempt) => {
    if (!cardsById.has(attempt.card)) return;
    if (!entries.has(attempt.card))
      entries.set(attempt.card, {
        correct: 0,
      });
    const record = entries.get(attempt.card);
    record.last = attempt;
    // Énoncés déjà lus (0 = celui de la carte) : le prochain passage en prend un autre.
    (record.enonces ??= []).push(attempt.enonce ?? 0);
    if (attempt.vu) (record.vus ??= []).push(attempt.vu);
    if (attempt.outcome === 'correct') record.correct++;
    if (attempt.etsi) record.whatIfs = (record.whatIfs ?? 0) + 1; // « Et si… » réussis
    // Réponses notées et réussites lentes : elles ajustent la difficulté ressentie.
    if (attempt.outcome !== 'ungraded') {
      record.count = (record.count ?? 0) + 1;
      if (attempt.outcome === 'correct' && attempt.fast === false) record.slow = (record.slow ?? 0) + 1;
    }
  },
);

// Mémoire par carte : courbe d’oubli à demi-vie, recalculée depuis l’historique
// (aucun champ de sauvegarde en plus). Le rappel estimé vaut 2^(−t / demi-vie).
// Une première réussite donne 2 jours de demi-vie (6 jours si elle est rapide
// dès la première rencontre) ; chaque réussite la multiplie par 1,6 à 3,2,
// d’autant plus que la carte était près d’être oubliée (effet d’espacement),
// × 1,2 si la réponse est rapide, × 0,8 si elle est lente. Une erreur la divise par 3 (12 h au moins) et colore la carte
// en rouge ; ce rouge s’estompe à son tour (demi-vie 7 jours) : une erreur
// ancienne redevient une notion à retester.
const day = 864e5;
const firstHalfLife = 2 * day;
const knownHalfLife = 6 * day;
const errorHalfLife = 7 * day;
const reviewThreshold = 0.85;
const consolidationScale = 7 * day;
// Retour d’une carte ratée : 1 min (≈ 3 questions) après la première erreur,
// puis de plus en plus loin si elle est ratée encore (5 min, 20 min, 2 h, le
// lendemain) : revoir sans cesse une carte qu’on ne sait pas encore lasse sans
// faire apprendre, et l’espacement aide à retenir (2026-12-09).
const relearnSteps = [60e3, 5 * 60e3, 20 * 60e3, 2 * 3600e3, day];
const relearnDelay = relearnSteps[0];
const relearnStep = (misses) => relearnSteps[Math.max(0, Math.min(relearnSteps.length - 1, misses - 1))];
// Variante réussie : la carte ratée revient plus tard, pour vérifier la notion
// sous sa forme d’origine sans doubler la file des erreurs.
const standInSuccessDelay = 30 * 60e3;
// Réponse trouvée avec l’aide (1 : réponse montrée, 2 : un ou plusieurs indices). Elle est
// enregistrée « non notée » : ni le niveau, ni le grade, ni la série ne bougent.
const wasAided = (attempt) => attempt.outcome === 'ungraded' && Boolean(attempt.aide);
// Aide progressive (Thomas, 2026-12-27), par objectif du programme : une question ne
// revient presque jamais à l’identique, l’aide suit donc la notion.
//   1 : si le joueur hésite, l’aide avance pas à pas (pièges éteints un à un, lettres…)
//       jusqu’à montrer la réponse ;
//   2 : les premiers pas seulement, il reste toujours à choisir ;
//   3 : plus d’aide.
// Trouver sans aide mène au bout. Trouver avec l’aide avance d’un seul cran, car deux
// pièges éteints laissent une chance sur deux.
// Rien n’est acquis pour toujours (Thomas, 2026-12-28) : une erreur recule d’un cran,
// donc deux erreurs de suite rallument la réponse sur une notion qui était sue, même
// pour une question déjà réussie. À partir de deux erreurs de suite, l’aide arrive
// aussi plus tôt (helpDelay). Dans une matière bien sue ces derniers temps (moyenne
// glissante sur une trentaine de réponses), une notion nouvelle commence au cran 2.
const strongSubject = (record) => Boolean(record) && record.n >= 20 && record.share > 0.8;
const helpTally = runningTally(
  () => ({ notions: new Map(), slips: new Map(), subjects: new Map() }),
  ({ notions, slips, subjects }, attempt) => {
    const card = cardsById.get(attempt.card);
    if (!card) return;
    const step = notions.get(card.objective) ?? (strongSubject(subjects.get(card.subject)) ? 2 : 1);
    if (wasAided(attempt)) notions.set(card.objective, attempt.aide === 1 ? Math.max(step, 2) : Math.min(3, step + 1));
    else if (attempt.outcome === 'correct') notions.set(card.objective, 3);
    else if (attempt.outcome === 'incorrect' || attempt.outcome === 'timeout')
      notions.set(card.objective, Math.max(1, step - 1));
    if (attempt.outcome !== 'correct' && attempt.outcome !== 'incorrect' && attempt.outcome !== 'timeout') return;
    const ok = attempt.outcome === 'correct';
    slips.set(card.objective, ok ? 0 : (slips.get(card.objective) ?? 0) + 1);
    const record = subjects.get(card.subject) ?? { n: 0, share: 0 };
    record.n++;
    record.share += (Number(ok) - record.share) / Math.min(record.n, 30);
    subjects.set(card.subject, record);
  },
);
// Aide à proposer sur une carte : 1, 2, ou 0 s’il n’y en a pas.
function helpLevel(card) {
  const { notions, subjects } = helpTally();
  const step = notions.get(card.objective) ?? (strongSubject(subjects.get(card.subject)) ? 2 : 1);
  return step < 3 ? step : 0;
}
// Part du temps à attendre avant l’aide : 62 %, la limite d’une réponse rapide ; 35 %
// après deux erreurs de suite sur la notion, sinon celui qui répond vite et se trompe
// ne la verrait jamais.
const helpDelay = (card) => (helpTally().slips.get(card.objective) >= 2 ? 0.35 : 0.62);
// Mémoire d’une carte trouvée avec l’aide : ni sue ni ratée. Elle revient au rythme
// d’une erreur, d’abord par une autre question de la même notion.
function rememberAided(states, attempt) {
  const state = states.get(attempt.card) ?? { half: 0, ok: 0, ko: 0, recalls: -1, misses: 0 };
  const replaced = attempt.standIn && states.get(attempt.standIn);
  const pending = replaced && !replaced.lastOk;
  if (pending) {
    replaced.recalls++;
    replaced.due = attempt.date + relearnStep(replaced.misses);
  }
  const relayed = attempt.relais && states.get(attempt.relais);
  if (relayed?.lastOk) relayed.due = attempt.date + standInSuccessDelay;
  state.recalls++;
  state.misses++;
  state.aided = !state.ko;
  // Carte autrefois sue qui a eu besoin d’aide : elle est à consolider, comme après une erreur.
  if (state.lastOk) state.half = Math.max(day / 2, state.half / 3);
  state.lastOk = false;
  state.last = attempt.date;
  state.due = attempt.date + Math.max(pending ? 10 * 60e3 : 0, relearnStep(state.misses));
  states.set(attempt.card, state);
}
const memoryStates = runningTally(
  () => new Map(),
  (states, attempt) => {
    if (!cardsById.has(attempt.card)) return;
    if (wasAided(attempt)) return rememberAided(states, attempt);
    if (attempt.outcome === 'ungraded') return;
    const state = states.get(attempt.card) ?? { half: 0, ok: 0, ko: 0, recalls: 0, misses: 0 };
    const ok = attempt.outcome === 'correct';
    // Variante posée à la place d’une carte ratée du même objectif : ce rappel
    // compte pour la carte ratée, qui revient ensuite telle quelle (≈ 5 min
    // plus tard si la variante est réussie, aussitôt que possible sinon).
    const replaced = attempt.standIn && states.get(attempt.standIn);
    if (replaced && !replaced.lastOk) {
      replaced.recalls++;
      if (!ok) replaced.misses++;
      replaced.due = attempt.date + (ok ? standInSuccessDelay : relearnStep(replaced.misses));
    }
    // Relais : carte voisine posée à la place d’une révision arrivée à échéance
    // (selection.js). Réussie, elle vaut un rappel de la notion ; ratée, la carte
    // d’origine revient vite sans être comptée comme oubliée.
    const relayed = attempt.relais && states.get(attempt.relais);
    if (relayed?.lastOk) {
      if (ok) {
        const recall = 2 ** (-(attempt.date - relayed.last) / relayed.half);
        relayed.half *= (1.6 + 1.6 * (1 - recall)) * 0.9;
        relayed.last = attempt.date;
        relayed.due = relayed.last + relayed.half * Math.log2(1 / reviewThreshold);
      } else relayed.due = attempt.date + standInSuccessDelay;
    }
    const relearning = state.ko > 0 && !state.lastOk;
    if (ok) {
      const recall = state.lastOk ? 2 ** (-(attempt.date - state.last) / state.half) : 0;
      // Réponse rapide : la carte est mieux sue, elle revient plus tard. Une carte
      // trouvée vite dès la première rencontre attend ≈ 1,4 jour au lieu de 11 h.
      const ease = attempt.fast === false ? 0.8 : 1.2;
      state.half = !state.half
        ? (!state.ko && !state.aided && attempt.fast !== false ? knownHalfLife : firstHalfLife)
        : state.half * (1.6 + 1.6 * (1 - recall)) * ease;
      state.ok++;
    } else {
      state.half = state.half ? Math.max(day / 2, state.half / 3) : 0;
      state.ko++;
      // Nouvelle erreur : le compte des rappels repart ; erreur répétée : il avance.
      state.recalls = relearning ? state.recalls + 1 : 0;
      // Erreurs d’affilée sur cette notion (variantes ratées comprises).
      state.misses = relearning ? state.misses + 1 : 1;
    }
    state.lastOk = ok;
    state.aided = false;
    state.last = attempt.date;
    // Échéance : rappel estimé sous 85 %, ou 1 min à 1 jour après une erreur selon
    // les erreurs d’affilée (la sélection attend en plus trois autres questions).
    state.due = ok ? state.last + state.half * Math.log2(1 / reviewThreshold) : state.last + relearnStep(state.misses);
    // Variante ratée : la carte d’origine revient et porte la notion ; la
    // variante attend au moins 10 min pour ne pas embouteiller les rappels.
    if (!ok && replaced && !replaced.lastOk) state.due = state.last + Math.max(10 * 60e3, relearnStep(state.misses));
    states.set(attempt.card, state);
  },
);
// Part verte (rappel estimé) et rouge (erreur récente) d’une carte, entre 0 et 1.
function cardMemory(state, now = Date.now()) {
  if (!state || state.aided) return { green: 0, red: 0 };
  const age = Math.max(0, now - state.last);
  // « Acquis » = rappel estimé × consolidation. Une seule réussite (demi-vie de
  // 2 jours) ne compte qu’à ≈ 18 % ; il faut trois ou quatre rappels espacés
  // (demi-vie de plusieurs semaines) pour approcher 100 %.
  const consolidation = 1 - 2 ** (-state.half / consolidationScale);
  return state.lastOk
    ? { green: 2 ** (-age / state.half) * consolidation, red: 0 }
    : { green: 0, red: 2 ** (-age / errorHalfLife) };
}
function formatDelay(ms) {
  const minutes = Math.max(1, Math.round(ms / 60e3));
  if (minutes < 60) return minutes + ' min';
  if (minutes < 1440) return Math.round(minutes / 60) + ' h';
  const days = Math.round(minutes / 1440);
  return days + ' jour' + (days > 1 ? 's' : '');
}
