'use strict';

// Questions à corriger (2026-12-28, idées approuvées par l’auteur). Deux sources :
//  - le drapeau « question bizarre » : la question sort du tirage et l’erreur ne
//    compte pas, jusqu’à ce que son texte change ;
//  - ce que les réponses trahissent : question nouvelle réussie trop vite pour
//    avoir été lue, piège que personne ne choisit jamais.
// Le jeu n’envoie rien : la liste se copie depuis l’onglet « À corriger ».
const reportKey = 'edn-sprint-signalements';
let reports = [];
{
  try {
    const kept = JSON.parse(savedItem(reportKey) ?? '[]');
    if (Array.isArray(kept)) reports = kept.filter((report) => typeof report?.card === 'string');
  } catch {}
}
const saveReports = () => saveItem(reportKey, JSON.stringify(reports));

// Empreinte du texte d’une question, reformulations comprises : elle change quand
// la question est corrigée, et le signalement tombe de lui-même.
const cardPrints = new Map();
function cardPrint(id) {
  if (typeof ednVariantes === 'undefined') return null;
  if (!cardPrints.has(id)) {
    const card = cardsById.get(id);
    cardPrints.set(id, card ? textPrint(JSON.stringify([card.opening?.context, card.input, card.answers, variantsOf(card), ...(whatIfs.get(id) ?? [])])) : 'retirée');
  }
  return cardPrints.get(id);
}
const stillSame = (id, print) => !print || !cardPrint(id) || cardPrint(id) === print;
// Défaut corrigé dans l’affichage, sans toucher au texte de la question : le
// signalement fait avant cette date tombe aussi (liste collée par l’auteur).
const handledReports = {
  'lot-054-07': Date.UTC(2026, 11, 30, 15, 34),
  'r61-infl-proteines': Date.UTC(2026, 11, 30, 15, 34),
};
const stillOpen = (report) => stillSame(report.card, report.print) && !(report.date <= handledReports[report.card]);
const openReports = () => reports.filter(stillOpen);
const isReported = (id) => reports.some((report) => report.card === id && stillOpen(report));
// Question que le tirage peut poser.
const drawable = (card) => inScope(card.item) && !isReported(card.id);

function shownContent(card) {
  const input = card.input;
  if (!input) return 'réponse à écrire';
  if (input.options) return input.options.map(({ label, correct }) => (correct ? '✓ ' : '✗ ') + label).join(' / ');
  if (input.statements) return input.statements.map(([text, right]) => (right ? 'V ' : 'F ') + text).join(' / ');
  return [input.mode, ...(input.steps ?? input.pairs?.map((pair) => pair.join(' → ')) ?? input.items?.map(([label]) => label) ?? [])].join(' / ');
}
function addReport(card, given, seconds, step) {
  removeReport(card.id);
  reports.push({
    card: card.id,
    date: Date.now(),
    print: cardPrint(card.id) ?? undefined,
    question: card.clues?.[0]?.text ?? card.opening.context,
    contenu: shownContent(card) + (step?.whatIf ? ' :: ' + step.prompt + ' ' + shownContent(step) : ''),
    forme: card.form ?? card.input?.mode ?? 'texte',
    reponse: given || undefined,
    secondes: seconds,
  });
  saveReports();
}
// Le motif et le commentaire, ajoutés après coup depuis la fiche de retour.
function explainReport(id, motifs, note) {
  const report = reports.find((entry) => entry.card === id);
  if (report) Object.assign(report, { motifs, note: note || undefined });
  saveReports();
}
function removeReport(id) {
  reports = reports.filter((report) => report.card !== id);
  saveReports();
}

// Réponse donnée avant d’avoir pu lire l’énoncé et les choix : moins de 35 % du
// temps de lecture (3,5 mots par seconde), à la première rencontre d’une notion
// pas encore réussie. Le champ garde l’empreinte de la question.
function skimmed(card, elapsed) {
  if (!card.input?.options || historyIndex().has(card.id)) return undefined;
  if ((cardsByObjective.get(card.objective) ?? []).some((other) => historyIndex().get(other.id)?.correct)) return undefined;
  const words = wordsIn([card.clues[0].text, ...card.input.options.map(({ label }) => label)]);
  return elapsed / 1000 < 0.35 * (1 + words / 3.5) ? (cardPrint(card.id) ?? undefined) : undefined;
}
// Pièges affichés (empreintes) d’un choix unique resté sous sa forme d’origine.
const shownTraps = (card) =>
  card.form || card.input?.mode !== 'single'
    ? undefined
    : card.input.options.filter((option) => !option.correct).map((option) => textPrint(option.label)).join('.');

function tooEasy() {
  const found = new Map();
  for (const attempt of attempts)
    if (attempt.eclair && attempt.outcome === 'correct' && cardsById.has(attempt.card) && stillSame(attempt.card, attempt.eclair))
      found.set(attempt.card, attempt.elapsed);
  return [...found].map(([id, elapsed]) => ({ card: cardsById.get(id), elapsed })).reverse();
}
// Un piège plausible est choisi une fois sur trois quand le joueur se trompe, et
// ne l’est presque jamais quand il sait. « expected » : nombre de fois attendu.
function trapStats() {
  const traps = new Map();
  const kinds = { proche: { shown: 0, chosen: 0 }, autre: { shown: 0, chosen: 0 } };
  for (const attempt of attempts) {
    const card = attempt.pieges && cardsById.get(attempt.card);
    if (card?.input?.mode !== 'single' || !['correct', 'incorrect'].includes(attempt.outcome)) continue;
    const labels = new Map(
      [...card.input.options.map((option) => option.label), ...(variantsOf(card)?.d ?? [])].map((label) => [textPrint(label), label]),
    );
    const shown = attempt.pieges.split('.').map((print) => labels.get(print)).filter(Boolean);
    const family = notionOf(rightLabel(card))?.family;
    for (const label of shown) {
      const key = notionKey(label);
      const trap = traps.get(key) ?? { label, expected: 0, shown: 0, chosen: 0, cards: new Set() };
      traps.set(key, trap);
      const chosen = attempt.rate === textPrint(label);
      trap.shown++;
      trap.chosen += chosen;
      trap.expected += attempt.outcome === 'incorrect' ? 1 / shown.length : 0.05;
      trap.cards.add(card.id);
      if (attempt.outcome === 'incorrect' && family) {
        const kind = kinds[notionOf(label)?.family === family ? 'proche' : 'autre'];
        kind.shown++;
        kind.chosen += chosen;
      }
    }
  }
  return { traps: [...traps.values()], kinds };
}
const neverChosen = (stats = trapStats()) =>
  stats.traps.filter((trap) => !trap.chosen && trap.expected >= 1).sort((a, b) => b.expected - a.expected);

// Texte à coller dans le projet : une ligne par question, avec son numéro.
function reportText() {
  const line = (text) => text.replace(/\s+/g, ' ');
  const stats = trapStats();
  const flagged = openReports().map((report) =>
    line('- ' + report.card + ' [' + [report.forme, ...(report.motifs ?? [])].join(', ') + '] ' + report.question + ' :: ' + report.contenu +
      (report.reponse ? ' :: répondu « ' + report.reponse + ' »' : '') + (report.secondes ? ' :: ' + report.secondes + ' s' : '') +
      (report.note ? ' :: commentaire : ' + report.note : '')));
  const easy = tooEasy().slice(0, 40).map(({ card, elapsed }) =>
    line('- ' + card.id + ' ' + card.opening.context + ' :: ' + shownContent(card) + ' :: ' + (elapsed / 1000).toFixed(1) + ' s'));
  const dull = neverChosen(stats).slice(0, 40).map((trap) =>
    line('- « ' + trap.label + ' » montré ' + trap.shown + ' fois, jamais choisi :: ' + [...trap.cards].slice(0, 6).join(' ')));
  const games = newFeedback();
  const share = ({ shown, chosen }) => chosen + ' / ' + shown;
  return [
    'EDN Sprint · questions à corriger · ' + new Date().toLocaleDateString('fr-FR') + ' · ' + attempts.length + ' réponses',
    ...(flagged.length ? ['', 'Signalées', ...flagged] : []),
    ...(games.length ? ['', 'Retours sur les jeux', ...games.map(feedbackLine)] : []),
    ...(easy.length ? ['', 'Réussies trop vite pour avoir été lues', ...easy] : []),
    ...(dull.length ? ['', 'Pièges jamais choisis', ...dull] : []),
    '', 'Pièges choisis lors d’une erreur : même famille ' + share(stats.kinds.proche) + ', autre ' + share(stats.kinds.autre),
  ].join('\n');
}

// Rend vrai si la liste est dans le presse-papiers, faux si elle est devenue un fichier.
async function copyReportText() {
  const sent = newFeedback().map((entry) => entry.id);
  const copied = await copyOrSave(reportText(), 'edn-sprint-a-corriger.txt');
  markFeedback(sent, Date.now());
  return copied;
}
async function copyReports(button) {
  const copied = await copyReportText();
  button.textContent = copied ? 'Liste copiée' : 'Liste enregistrée dans un fichier';
}
// Onglet « À corriger » du tableau de bord.
function reportPanel(refresh) {
  const flagged = openReports();
  const easy = tooEasy();
  const dull = neverChosen();
  const games = newFeedback();
  const sent = readFeedback().filter((entry) => entry.copie);
  const section = (title, hint, rows) => {
    if (!rows.length) return [];
    const list = dashboardNode('ul', undefined, 'plain-list');
    list.append(...rows.slice(0, 40));
    return [dashboardNode('h3', title + ' · ' + rows.length), dashboardNode('p', hint, 'dashboard-hint'), list];
  };
  const action = (label, run) => {
    const button = dashboardNode('button', label);
    button.type = 'button';
    button.onclick = () => {
      run();
      refresh();
    };
    return button;
  };
  const feedbackRow = (entry, ...actions) => {
    const about = [entry.motifs?.join(', '), entry.carte ?? 'tout le jeu', entry.note].filter(Boolean).join(' · ');
    const row = dashboardNode('li', feedbackWhere(entry) + ' : ' + about + ' ');
    row.append(...actions);
    return row;
  };
  const nodes = [
    dashboardNode('p', 'Une question te paraît bizarre ? Appuie sur le drapeau pendant la question ou sa correction (touche R). Les cours et les mini-jeux ont le même drapeau. Le jeu repère aussi tout seul les questions trop faciles.', 'dashboard-hint'),
  ];
  if (flagged.length || games.length || easy.length || dull.length) {
    const copy = dashboardNode('button', 'Copier la liste à corriger', 'focus-start');
    copy.type = 'button';
    copy.onclick = () => copyReports(copy);
    nodes.push(copy, dashboardNode('p', 'Colle-la dans ton projet EDN Sprint sur Claude : tout ce qui s’y trouve sera corrigé, avec les questions qui ont le même défaut.', 'dashboard-hint'));
  }
  nodes.push(
    ...section('Signalées', 'Hors du tirage jusqu’à leur correction.', flagged.map((report) => {
      const row = dashboardNode('li', report.question + ' ');
      const why = [report.motifs?.join(', '), report.note].filter(Boolean).join(' · ');
      if (why) row.append(dashboardNode('small', why), ' ');
      row.append(action('Retirer', () => removeReport(report.card)));
      return row;
    })),
    ...section('Retours sur les jeux', 'Pas encore copiés.',
      games.map((entry) => feedbackRow(entry, action('Retirer', () => removeFeedback(entry.id))))),
    ...section('Trop faciles', 'Réussies du premier coup, plus vite que le temps de les lire.',
      easy.map(({ card, elapsed }) => dashboardNode('li', fillTemplate(card.opening.context, false) + ' · ' + (elapsed / 1000).toFixed(1).replace('.', ',') + ' s'))),
    ...section('Pièges jamais choisis', 'Montrés souvent, même quand tu t’es trompé, et jamais retenus.',
      dull.map((trap) => dashboardNode('li', trap.label + ' · montré ' + trap.shown + ' fois'))),
    ...section('Retours déjà copiés', 'Ils ne sont plus dans la liste à copier.',
      sent.map((entry) => feedbackRow(entry, action('Recopier', () => markFeedback([entry.id])), ' ', action('Effacer', () => removeFeedback(entry.id))))),
  );
  return nodes;
}
