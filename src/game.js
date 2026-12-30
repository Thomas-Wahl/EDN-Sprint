'use strict';

// Orchestre la boucle de jeu et les transitions entre manches. La piste reçoit la distance cumulée, tandis que les indices utilisent la distance de la manche.
const el = (id) => document.getElementById(id);
let frame;
let round = null;
let queuedCard;
let queuedCombo;
let lastCard;
let running = false;
let braking = false;
let nextAt = Infinity;
let nextSpan = 1;
let readingHold = false;
let touchHold = false;
let previousTime;
let pausedAt = null;
let pausedDuration = 0;

// Les délais, les figures de la piste et le chrono utilisent le temps de jeu.
function gameTime(now = performance.now()) {
  return (pausedAt ?? now) - pausedDuration;
}
let offset = 0;
let velocity = 0;
let lastDriveTarget = null;
const lastVariants = new Map();
const standardCourseLength = 1700;

// La distance dépend du nombre d’indices et du texte affiché : chaque indice
// dispose d’un intervalle de lecture, ajusté à sa longueur moyenne, puis il
// reste un intervalle pour répondre, allongé par les choix proposés.
const clueInterval = standardCourseLength / 5;
function clueSpacingFor(card) {
  const words = card.clues
    .map(({ label, text }) => [label, text].filter(Boolean).join(' '))
    .join(' ')
    .match(/[\p{L}\p{N}]+(?:[’'-][\p{L}\p{N}]+)*/gu)?.length ?? 0;
  const perClue = words / Math.max(1, card.clues.length);
  return Math.round(clueInterval * Math.max(0.85, Math.min(1.45, 0.75 + perClue * 0.045)));
}
// Charge de réponse : nombre d’intervalles de lecture nécessaires pour répondre,
// selon la modalité et la quantité d’éléments à traiter. Elle règle la durée de
// la phase de réponse et pondère les points.
function answerLoad(input) {
  const n = (list) => list?.length ?? 0;
  const loads = {
    single: () => 0.6 + 0.12 * n(input.options),
    multi: () => 0.5 + 0.2 * n(input.options),
    truefalse: () => 0.4 + 0.4 * n(input.statements),
    range: () => 1.1 * n(input.fields),
    interval: () => 1.6,
    order: () => 0.5 + 0.3 * n(input.steps),
    match: () => 0.5 + 0.45 * n(input.pairs),
    sort: () => 0.4 + 0.3 * n(input.items),
  };
  return Math.max(1, Math.min(3.2, input ? loads[input.mode]() : 1));
}
function readingCourseLength(card) {
  const spacing = clueSpacingFor(card);
  const input = card.input;
  const responseText = input?.options?.map(({ label }) => label)
    ?? input?.steps
    ?? input?.fields?.map(({ label, unit }) => label + ' ' + unit)
    ?? input?.pairs?.flat()
    ?? input?.items?.map(([text]) => text)
    ?? input?.statements?.map(([text]) => text)
    ?? (input?.field ? [input.field.label, input.field.unit] : []);
  const responseWords =
    responseText.join(' ').match(/[\p{L}\p{N}]+(?:[’'-][\p{L}\p{N}]+)*/gu)?.length ?? 0;
  // Une autre forme peut fixer sa propre charge (rappel écrit : plus long qu’un clic).
  const answerTime = spacing * Math.min(3.6, (card.formLoad ?? answerLoad(card.input)) + responseWords * 0.02);
  return Math.round(spacing * (card.clues.length - 1) + answerTime);
}
// Temps de lecture et de réponse en secondes (2026-12-09, demande de Neperion :
// plus de temps, et à proportion du texte). Le temps vient du nombre de mots à
// lire (énoncé, indices, choix ou affirmations, ≈ 3,5 mots/s) et du geste de
// réponse ; le niveau ne le réduit plus qu’un peu (× 1,46 au niveau 2, × 1,0
// au niveau 12) au lieu de le diviser par la vitesse (≈ 3 fois moins de temps
// au niveau 10 qu’au niveau 2 auparavant). La piste garde sa structure
// (indices espacés, puis phase de réponse), étirée pour durer ce temps.
const wordsIn = (texts) =>
  texts.join(' ').match(/[\p{L}\p{N}]+(?:[’'-][\p{L}\p{N}]+)*/gu)?.length ?? 0;
function answerSeconds(input) {
  const n = (list) => list?.length ?? 0;
  if (!input) return 3.5; // saisie au clavier
  return {
    single: () => 1 + 0.25 * n(input.options),
    multi: () => 0.6 * n(input.options),
    truefalse: () => 1.2 * n(input.statements),
    range: () => 2.5 * n(input.fields),
    interval: () => 3.5,
    order: () => 0.9 * n(input.steps),
    match: () => 1 * n(input.pairs),
    sort: () => 0.8 * n(input.items),
  }[input.mode]?.() ?? 2;
}
function roundSeconds(card, level) {
  const input = card.input;
  const words = wordsIn([
    ...card.clues.map(({ label, text }) => [label, text].filter(Boolean).join(' ')),
    ...(input?.options?.map(({ label }) => label) ?? []),
    ...(input?.steps ?? []),
    ...(input?.pairs?.flat() ?? []),
    ...(input?.items?.map(([text]) => text) ?? []),
    ...(input?.statements?.map(([text]) => text) ?? []),
    ...(input?.fields?.map(({ label, unit }) => label + ' ' + unit) ?? []),
    ...(input?.field ? [input.field.label, input.field.unit] : []),
  ]);
  const levelFactor = 1.5 - 0.045 * (Math.max(1, level) - 1);
  return (2.5 + words / 3.5 + answerSeconds(input)) * levelFactor;
}
const speeds = [0, 78, 94, 112, 132, 154, 178, 204, 232, 261, 291, 317, 344];
const maxLevel = speeds.length - 1;
const curveVersion = 7;
const bankKey = 'edn-sprint-music-bank';
let musicBank;
function selectMusicBank(id) {
  let previous;
  try {
    previous = localStorage.getItem(bankKey);
  } catch {}
  musicBank =
    musicBanks.find((bank) => bank.id === id) ||
    pick(musicBanks.filter((bank) => bank.id !== previous));
  el('musicBank').value = musicBank.id;
  try {
    localStorage.setItem(bankKey, musicBank.id);
  } catch {}
}
let audio;
let music;
let musicStep = 0;
let pendingLink = null;
let chain = [];
let rotateSubject = false;
let combo = null;
let beatTimer;
let sound = false;

function renderCombo(state) {
  const track = el('comboTrack');
  track.hidden = !combo;
  if (!combo) {
    track.replaceChildren();
    return;
  }
  track.replaceChildren(
    ...combo.path.map((step, index) => {
      const node = document.createElement('li');
      node.dataset.state = index < combo.done ? 'done' : index === combo.done ? state : 'waiting';
      node.textContent = index < combo.done ? '✓' : String(index + 1);
      node.setAttribute(
        'aria-label',
        'Étape ' + (index + 1) + (index < combo.done ? ' réussie' : ''),
      );
      return node;
    }),
  );
}

let rewardUntil = Infinity;
function celebrate(kind, label = '', comboSize = 0) {
  const burst = el('burst');
  burst.dataset.kind = kind;
  burst.replaceChildren();
  const count = kind === 'step' ? 6 : comboSize ? Math.min(60, 10 + comboSize * 6) : 14;
  for (let i = 0; i < count; i++) {
    const shard = document.createElement('i');
    shard.style.setProperty('--angle', (i * 360) / count + 'deg');
    shard.style.setProperty('--reach', 55 + ((i * 31) % 115) + comboSize * 8 + 'px');
    burst.append(shard);
  }
  el('reward').textContent = label;
  el('reward').hidden = !label;
  rewardUntil = gameTime() + (kind === 'combo' ? 1500 + 100 * Math.max(0, comboSize - 2) : 850);
}
// Effets « juicy » des réponses : son accordé et animation de l’élément touché.
function sfx(kind, index = 0, total = 1) {
  if (sound && audio?.state === 'running') music.sfx(kind, index, total);
}
function juice(element, kind, index = 0, total = 1) {
  sfx(kind, index, total);
  if (!element || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  element.classList.remove('juice-' + kind);
  void element.offsetWidth;
  element.classList.add('juice-' + kind);
  if (kind === 'right' || kind === 'tf-right' || kind === 'precision') {
    // Étincelles qui jaillissent de l’élément.
    const sparks = document.createElement('span');
    sparks.className = 'sparks' + (kind === 'precision' ? ' gold' : '');
    const count = kind === 'precision' ? 14 : 8 + Math.min(6, index * 2);
    for (let i = 0; i < count; i++) {
      const spark = document.createElement('i');
      spark.style.setProperty('--angle', (i * 360) / count + (index * 17) + 'deg');
      spark.style.setProperty('--reach', 26 + ((i * 13) % 24) + index * 4 + 'px');
      sparks.append(spark);
    }
    element.append(sparks);
    setTimeout(() => sparks.remove(), 700);
  }
  if (kind === 'wrong') {
    const arena = document.querySelector('.arena');
    arena?.classList.remove('juice-shake');
    void arena?.offsetWidth;
    arena?.classList.add('juice-shake');
  }
}
function clearReward() {
  rewardUntil = Infinity;
  el('reward').hidden = true;
  el('burst').replaceChildren();
}

let nextBeatTime = null;
let playingBank = null;
const visualBeats = [];
let lastKick = -Infinity;
let lastDrop = -Infinity;
let heldLayer = null;

function beat() {
  clearTimeout(beatTimer);
  if (!sound || !running || pausedAt !== null || audio?.state !== 'running') return;
  const now = audio.currentTime;
  if (nextBeatTime === null || nextBeatTime < now) nextBeatTime = now + 0.025;
  const pace = Math.max(0, Math.min(1, (velocity - speeds[1]) / (speeds[maxLevel] - speeds[1])));
  const live = round && (round.active || demoAttempts);
  // Pendant la correction, le tempo suit le ralenti mais les couches de la
  // manche restent en place jusqu’à la suivante.
  if (live || heldLayer === null) {
    const intensity = live ? round.intensity : 0;
    // Les couches suivent l’allure visée par la manche : elles ne retombent pas
    // non plus au départ de la manche suivante, le temps que la vitesse remonte.
    const cruise = live
      ? (Math.min(speeds[maxLevel], speeds[round.level] + round.intensity * 4) - speeds[1]) /
        (speeds[maxLevel] - speeds[1])
      : 0;
    const layerPace = Math.max(pace, Math.min(1, cruise));
    heldLayer = Math.min(
      4,
      Math.floor(layerPace * 3) + Math.min(2, intensity) + (chain.length > 1 ? 1 : 0),
    );
  }
  const layer = heldLayer;
  while (nextBeatTime < now + 0.085) {
    if (!playingBank || musicStep % 16 === 0) playingBank = secretBankFor() ?? musicBank;
    // L’allure accélère le tempo d’au plus 16 %.
    const seconds = 15 / (playingBank.bpm * (1 + 0.16 * pace));
    const event = music.pulse(
      musicStep++,
      seconds,
      layer,
      themes[round?.card.theme || 'neuro'],
      playingBank,
      round?.level || 2,
      nextBeatTime,
    );
    visualBeats.push({ ...event, time: nextBeatTime, step: musicStep - 1, seconds });
    nextBeatTime += seconds;
  }
  beatTimer = setTimeout(beat, 25);
}

function animateBeat() {
  if (!sound || audio?.state !== 'running') return;
  const now = audio.currentTime;
  while (visualBeats.length && visualBeats[0].time <= now) {
    const event = visualBeats.shift();
    if (event.kick) lastKick = event.time;
    if (event.drop) {
      lastDrop = event.time;
      const reward = el('reward');
      if (reward.hidden || el('burst').dataset.kind !== 'combo')
        celebrate('drop', reward.hidden ? '' : reward.textContent);
    }
    el('course').dataset.phase = event.phase;
  }
  setPulse('--beat', Math.max(0, 1 - (now - lastKick) * 5).toFixed(3));
  setPulse('--drop', Math.max(0, 1 - (now - lastDrop) * 1.6).toFixed(3));
}
// Une valeur inchangée n’est pas réécrite : chaque écriture fait recalculer le style de la piste.
const pulses = {};
function setPulse(name, value) {
  if (pulses[name] === value) return;
  pulses[name] = value;
  el('course').style.setProperty(name, value);
}
const setText = (node, text) => {
  if (node.textContent !== text) node.textContent = text;
};

// Numéro de version des fichiers (?v=… dans index.html), repris pour les suivants.
const fileVersion = document.currentScript.src.split('?')[1] ?? '';

// Fichiers dont le jeu peut se passer pour démarrer. Une balise de script marche
// aussi quand index.html est ouvert par double-clic. Trois essais, puis false.
async function loadLater(address) {
  for (const wait of [0, 3000, 10000]) {
    if (wait) await new Promise((next) => setTimeout(next, wait));
    const loaded = await new Promise((done) => {
      const script = document.createElement('script');
      script.src = address + (fileVersion && '?' + fileVersion);
      script.onload = () => done(true);
      script.onerror = () => done(false);
      document.head.append(script);
    });
    if (loaded) return true;
  }
  return false;
}
// Les reformulations d’abord : elles servent dès les premières questions.
const variantsReady = loadLater('data/offline-variantes.js');
const detailsReady = variantsReady.then(() => loadLater('data/offline-details.js'));

// Calculs longs faits à l’avance, par tranches de quelques millisecondes : le jeu
// n’attend plus leur résultat au milieu d’une question. Avant la partie, les
// tranches s’enchaînent ; pendant, elles prennent surtout les temps libres, avec
// un minimum pour avancer aussi sur une machine chargée.
const warmUps = [];
const whenIdle = window.requestIdleCallback
  ? (task) => requestIdleCallback((idle) => task(idle.timeRemaining()), { timeout: 100 })
  : (task) => setTimeout(() => task(4), 30);
function warmUp(work) {
  if (warmUps.includes(work)) return;
  warmUps.push(work);
  if (warmUps.length === 1) whenIdle(runWarmUps);
}
function runWarmUps(free) {
  const budget = running ? Math.max(4, Math.min(8, free)) : 24;
  if (warmUps[0](performance.now() + budget)) warmUps.shift();
  if (warmUps.length) whenIdle(runWarmUps);
}

function resetBeatVisuals() {
  nextBeatTime = null;
  playingBank = null;
  visualBeats.length = 0;
  lastKick = lastDrop = -Infinity;
  el('course').dataset.phase = 'intro';
  setPulse('--beat', '0');
  setPulse('--drop', '0');
}
// Tailles relevées par le navigateur quand elles changent. Les lire à chaque
// image, entre deux déplacements, l’obligeait à recalculer la page plusieurs fois.
const courseSize = { width: el('course').clientWidth, height: el('course').clientHeight };
new ResizeObserver(() => {
  courseSize.width = el('course').clientWidth;
  courseSize.height = el('course').clientHeight;
}).observe(el('course'));
const clueWidths = new WeakMap();
const clueObserver = new ResizeObserver((entries) => {
  for (const { target } of entries) if (target.offsetWidth) clueWidths.set(target, target.offsetWidth);
});
function clueWidth(node) {
  if (!clueWidths.has(node)) clueWidths.set(node, node.offsetWidth);
  return clueWidths.get(node);
}
function showCourse(now = gameTime()) {
  const { width } = courseSize;
  drawObstacleTrack(offset, now, width);
  const topSpeed = speeds[maxLevel];
  // La vitesse converge vers la consigne. Le compteur affiche un entier.
  const atTopSpeed = lastDriveTarget === topSpeed && Math.round(velocity) >= topSpeed;
  drawScenery(offset, atTopSpeed);
  el('ticks').setAttribute(
    'patternTransform',
    'translate(' + (((-offset * trackScale(width)) / sceneryView.unit) % 90) + ' 0)',
  );
  if (!round?.active) return;
  const travel = round.distance;
  const clueSpacing = round.spacing;
  const count = Math.min(round.card.clues.length, 1 + Math.floor(travel / clueSpacing));
  if (count > round.seen) {
    for (let i = round.seen; i < count; i++) el('clues').children[i].classList.add('revealed');
    const clue = round.card.clues[count - 1];
    el('clueAnnouncement').textContent = [clue.label, clue.text].filter(Boolean).join(' · ');
    round.seen = count;
  }
  for (const [i, node] of [...el('clues').children].entries()) {
    const age = (travel - i * clueSpacing) / clueSpacing;
    const hidden = i >= round.seen || age > 3.8;
    if (node.hidden !== hidden) node.hidden = hidden;
    if (i >= round.seen) continue;
    const x = Math.round(Math.min(width * 0.68, width - clueWidth(node) - 9) - width * 0.3 * age);
    if (!hidden) node.style.transform = 'translateX(' + x + 'px)';
    // Quand l’énoncé quitte la piste, il reste lisible au-dessus de la réponse.
    if (i === 0 && !round.recall && i < round.seen && (x < 0 || age > 3.8)) {
      round.recall = true;
      el('questionRecall').hidden = false;
    }
  }
}
// Aide progressive (helpLevel, progression.js) : elle arrive quand le joueur hésite,
// soit passé 62 % du temps, la limite d’une réponse rapide (helpDelay), et sans geste récent.
// Elle avance ensuite d’un pas chaque fois qu’il hésite encore (response.help) : elle dit
// d’abord peu, puis de plus en plus. Notion nouvelle ou perdue (help à 1) : jusqu’à montrer la
// réponse, et le chrono l’attend. Notion en cours (help à 2) : trois indices au plus.
// Chaque pas laisse au moins quatre secondes pour répondre.
const HELP_AT = 0.62;
const HELP_HINTS = 3;
function offerHelp(now) {
  if (!round.help || round.phase !== 'core') return;
  const all = round.help === 1;
  if (round.helpNext !== undefined) {
    if (!all && round.hints >= HELP_HINTS) return;
    if (all && !round.helpDone) round.length = Math.max(round.length, round.distance + velocity * 4);
    const pace = round.response.pace?.() ?? (round.aided === 1 ? 1500 : 2300);
    if (now < Math.max(round.helpNext, round.touchedAt) + pace) return;
  } else {
    const calm = round.touched / round.length + 0.15;
    if (round.distance < round.length * Math.min(0.85, Math.max(round.helpAt, calm))) return;
  }
  const shown = round.response.help(all);
  round.helpNext = now;
  round.helpDone = shown === 'same';
  if (shown !== 'hint' && shown !== 'answer') return;
  round.hints++;
  // Ce qui a suffi au joueur : 1, la réponse montrée ; 2, un ou plusieurs indices.
  round.aided = shown === 'answer' || round.aided === 1 ? 1 : 2;
  sfx('select');
  round.length = Math.max(round.length, round.distance + velocity * 4);
}
const noteGesture = () => {
  if (!round?.active) return;
  round.touched = round.distance;
  round.touchedAt = gameTime();
  round.helpDone = false;
};
el('response').addEventListener('pointerdown', noteGesture, true);
el('response').addEventListener('input', noteGesture, true);
document.addEventListener('keydown', noteGesture, true);
// Une seule horloge anime le décor, révèle les indices et fait avancer le chrono.
// Le pas est borné pour qu’une reprise après un onglet inactif reste progressive.
function tick(timestamp) {
  if (!running || pausedAt !== null) return;
  const now = gameTime(timestamp);
  if (now >= rewardUntil) clearReward();
  animateBeat();
  const delta = Math.max(0, Math.min(0.075, (now - previousTime) / 1000));
  previousTime = now;
  const target =
    round && (round.active || demoAttempts)
      ? Math.min(speeds[maxLevel], speeds[round.level] + round.intensity * 4) *
        secretSpeed() *
        (braking ? 0.48 : 1)
      : pendingLink
        ? Math.max(115, velocity * 0.97)
        : 50;
  // Une seule impulsion au changement de consigne, dès le départ de la poussée.
  const thrust =
    lastDriveTarget !== null && target - lastDriveTarget >= 12 && target - velocity >= 10;
  lastDriveTarget = target;
  velocity += (target - velocity) * (1 - Math.exp(-4 * delta));
  offset += velocity * delta;
  if (round?.active) {
    round.distance = Math.min(round.length, round.distance + velocity * delta);
    el('timer').value = 1 - round.distance / round.length;
    setText(el('clock'), Math.round(velocity) + ' px/s');
    showCourse(now);
    if (round.nextStepAt != null) {
      // Courte pause entre la réponse principale et la précision bonus.
      if (now >= round.nextStepAt) beginPrecision();
    } else {
      if (demoAttempts && round.distance >= round.demoThinkUntil) playDemoAnswer();
      if (round.active) offerHelp(now);
      if (round.active && round.distance >= round.length) finish('timeout');
    }
  } else {
    showCourse(now);
    // La correction survolée ou parcourue au clavier retient la question suivante.
    const holding = (readingHold || touchHold) && !demoAttempts && round && nextAt !== Infinity;
    if (holding) nextAt = Math.max(nextAt, now + 1200);
    el('arena').toggleAttribute('data-reading', Boolean(holding));
    if (round && nextAt !== Infinity)
      el('timer').value = Math.max(0, Math.min(1, (nextAt - now) / nextSpan));
    if (now >= nextAt) startRound();
  }
  drawTrackEffects(delta, thrust);
  frame = requestAnimationFrame(tick);
}
// Le tirage, la variante et le terrain sont actés avant de rendre la main au joueur.
function planRoundCombo(card) {
  return planCombo(card, calculate().level);
}

function startRound() {
  if (round?.active) return;
  el('arena').removeAttribute('data-reading');
  touchHold = false;
  const connection = pendingLink;
  // Énoncé et contenu tirés au sort ; hors combo, une carte déjà réussie peut
  // aussi revenir sous une autre forme (formes.js).
  const drawn = connection?.card ?? queuedCard ?? selectCard();
  const card = presentCard(drawn, Boolean(connection));
  const wasQueued = Boolean(queuedCard);
  queuedCard = null;
  if (!connection) {
    chain = [];
    combo = wasQueued ? queuedCombo : planRoundCombo(card);
  }
  queuedCombo = null;
  trackSequenceTimers.forEach(clearTimeout);
  clearSpotlight();
  renderCombo('active');
  if (combo && !connection) sfx('combo-start', 0, combo.path.length);
  chain.push(card.id);
  pendingLink = null;
  rotateSubject = false;
  const stats = calculate();
  const previous =
    lastVariants.get(card.id) ||
    sessionAttempts()
      .filter((a) => a.card === card.id && a.variant)
      .slice(-12)
      .map((a) => a.variant);
  const variant = makeVariant(card, previous);
  if (card.form) variant.clues = formClues(variant);
  lastVariants.set(card.id, [...previous.slice(-11), variant.key]);
  round = {
    card: variant,
    active: true,
    start: gameTime(),
    seen: 0,
    distance: 0,
    length: readingCourseLength(variant),
    spacing: clueSpacingFor(variant),
    level: stats.level,
    intensity: stats.intensity,
    beat: 0,
    // Cette question fait suite à l’erreur précédente (followUpFor).
    followed: followUp?.id === card.id ? followUp : null,
  };
  followUp = null;
  {
    // Étire la piste pour que la manche dure roundSeconds à la vitesse du niveau.
    const nominal = speeds[stats.level] + stats.intensity * 4;
    const stretch = (roundSeconds(variant, stats.level) * nominal) / round.length;
    round.length = Math.round(round.length * stretch);
    round.spacing = Math.round(round.spacing * stretch);
  }
  if (demoAttempts) {
    round.demoThinkUntil = round.length * (0.17 + Math.random() * 0.09);
    round.demoSubmitAt = round.length * (0.43 + Math.random() * 0.1);
  }
  lastCard = card.id;
  el('arena').style.setProperty('--subject-hue', activeSecret?.def.hue ?? themes[variant.theme].hue);
  el('arena').dataset.theme = variant.theme;
  el('type').textContent = 'Suis les indices sur la piste';
  el('signature').replaceChildren(glyph(themes[variant.theme].emblem));
  el('subjectName').textContent = variant.subject;
  // Barres seules : l’item n’est nommé qu’à la correction, son titre peut contenir la réponse.
  el('subjectChance').replaceChildren(pertinence.deItem(card.item, { court: true }) ?? '');
  el('subjectBadge').hidden = false;
  prepareObstacle(variant, offset, Boolean(combo), stats.streak);
  el('clues').replaceChildren(
    ...variant.clues.map((clue) => {
      const node = document.createElement('li');
      const text = document.createElement('span');
      if (clue.label) {
        const title = document.createElement('strong');
        title.textContent = clue.label;
        text.append(title);
        node.classList.add('opening');
      }
      text.append(document.createTextNode(clue.text));
      node.append(glyph(clue.icon), text);
      node.hidden = true;
      return node;
    }),
  );
  clueObserver.disconnect();
  for (const node of el('clues').children) clueObserver.observe(node);
  el('response').parentElement.scrollTop = 0;
  el('answer').value = '';
  el('clueAnnouncement').textContent = '';
  closeSuggestions();
  el('feedback').textContent = 'À toi de répondre. La correction s’affichera ici.';
  el('nextHint').textContent = connection
    ? 'Combo · ' + connection.label
    : ednProgramme.priority[variant.item]
      ? 'Item repéré dans les annales'
      : 'Observe les indices sur la piste.';
  // Les toutes premières questions disent comment marche l’aide.
  if (!demoAttempts && attempts.length < 3) el('nextHint').textContent = 'Si tu hésites, l’aide arrive petit à petit.';
  el('next').textContent = 'Question suivante';
  el('next').disabled = true;
  for (const id of ['brake', 'skip', 'validate']) el(id).disabled = false;
  renderReport();
  el('response').hidden = false;
  el('timer').value = 1;
  showCourse();
  round.phase = 'core';
  round.current = variant;
  round.precisions = planPrecisions(variant, stats.level);
  round.help = demoAttempts ? 0 : helpLevel(card);
  round.helpAt = helpDelay(card);
  round.touched = 0;
  round.touchedAt = 0;
  round.hints = 0;
  round.bonus = 0;
  round.precisionLog = [];
  el('answerPrompt').hidden = true;
  // Sur téléphone, l'énoncé est lisible dans le panneau dès le début (style.css).
  round.recall = compactScreen();
  el('questionRecall').hidden = !round.recall;
  el('questionRecall').textContent = variant.clues[0].text;
  el('questionRecall').title = variant.clues[0].text;
  el('questionRecall').dataset.label = variant.clues[0].label || 'Énoncé';
  el('precisionTrack').replaceChildren();
  round.response = prepareResponse(variant, resolveAnswer);
  round.coreMode = round.response.mode;
  if (variant.formHint) el('answerHint').textContent = variant.formHint;
  if (!demoAttempts) round.response.focus.focus({ preventScroll: true });
}
function start() {
  if (pausedAt !== null) return;
  // Clic avant la fin de la lecture de la sauvegarde : la partie suit.
  if (!saveLoaded) {
    saveReady.then(start);
    return;
  }
  if (!demoAttempts) protectSave();
  el('launch').hidden = true;
  if (!running) {
    running = true;
    el('pause').disabled = false;
    musicStep = 0;
    music?.resetArrangement();
    resetBeatVisuals();
    previousTime = gameTime();
    velocity = speeds[calculate().level];
    frame = requestAnimationFrame(tick);
    startRound();
    beat();
    return;
  }
  startRound();
}
// Précisions bonus : après une réponse parfaite, la carte peut enchaîner une ou
// plusieurs questions de précision. Leur fréquence et leur nombre augmentent
// avec la difficulté, avec une part de hasard.
function planPrecisions(card, level) {
  const whatIf = demoAttempts ? null : whatIfStep(card);
  if (whatIf) return [whatIf];
  const available = card.precisions ?? [];
  if (!available.length) return [];
  const crystal = activeSecret?.def.id === 'cristal';
  if (!crystal && Math.random() >= Math.min(0.8, 0.08 + 0.07 * (level - 2))) return [];
  const cap = Math.min(available.length, 1 + Math.floor((level - 1) / 4));
  let count = 1;
  while (count < cap && Math.random() < 0.35 + 0.05 * level) count++;
  return available.slice(0, count);
}
function resolveAnswer(fraction) {
  if (!round?.active || pausedAt !== null) return;
  if (round.phase === 'core') {
    round.coreFraction = fraction;
    round.coreGiven = round.response.given?.();
    round.coreTypo = round.response.typo ?? null;
    if (fraction === 1 && round.precisions.length && !round.aided) {
      round.nextStepAt = gameTime() + 550;
      round.stepIndex = 0;
      return;
    }
    finish(fraction);
    return;
  }
  const marker = el('precisionTrack').children[round.stepIndex];
  if (marker) marker.dataset.state = fraction === 1 ? 'done' : 'failed';
  if (fraction < 1) sfx('miss');
  round.precisionLog.push({ step: round.precisions[round.stepIndex], ok: fraction === 1 });
  if (fraction === 1) {
    round.bonus++;
    juice(marker, 'precision');
    juice(el('answerPrompt'), 'precision');
    celebrate('step', round.precisions[round.stepIndex].whatIf ? 'Et si… bien vu' : 'Précision réussie');
    if (round.stepIndex + 1 < round.precisions.length) {
      round.stepIndex++;
      round.nextStepAt = gameTime() + 450;
      return;
    }
  }
  finish(round.coreFraction);
}
function beginPrecision() {
  round.nextStepAt = null;
  const step = round.precisions[round.stepIndex];
  const stepCard = {
    answers: step.answers ?? [],
    input: step.input,
    category: step.category ?? round.card.category,
  };
  round.phase = 'precision';
  round.current = stepCard;
  if (round.stepIndex === 0)
    el('precisionTrack').replaceChildren(
      ...round.precisions.map((_, i) => {
        const dot = document.createElement('li');
        dot.textContent = '+' + (i + 1);
        return dot;
      }),
    );
  el('precisionTrack').children[round.stepIndex].dataset.state = 'active';
  el('answerPrompt').hidden = false;
  el('answerPrompt').textContent = step.whatIf ? '' : 'Précision bonus · ' + step.prompt;
  // « Et si… » : le cas de départ reste lisible au-dessus du détail qui change.
  if (step.whatIf)
    el('answerPrompt').append(dashboardNode('small', round.card.clues[0].text), dashboardNode('span', step.prompt));
  el('answerPrompt').classList.toggle('what-if', Boolean(step.whatIf));
  el('answerPrompt').title = step.prompt;
  el('obstacleLabel').textContent = step.whatIf ? 'Un détail change, la réponse aussi ?' : precisionTypeLabel(step, round.card);
  juice(el('answerPrompt'), 'bonus', round.stepIndex, round.precisions.length);
  // Chaque précision ouvre une courte fenêtre supplémentaire sur la piste.
  // « Et si… » demande de reprendre le raisonnement : le double de temps.
  const extra = round.spacing * Math.max(1, answerLoad(step.input) * 0.9) * (step.whatIf ? 2 : 1);
  round.length = round.distance + extra;
  if (demoAttempts) {
    round.demoThinkUntil = round.distance + extra * 0.25;
    round.demoSubmitAt = round.distance + extra * 0.6;
  }
  round.response = prepareResponse(stepCard, resolveAnswer);
  if (!demoAttempts) round.response.focus.focus({ preventScroll: true });
}
// Les points récompensent la vitesse, le peu d’indices utilisés, la difficulté
// de la carte et l’effort de la modalité ; une réussite partielle rapporte au prorata.
const difficultyFactor = (card) => 1 + ((card.difficulty ?? 3) - 3) * 0.07;
const precisionPoints = (card) => Math.round(40 * difficultyFactor(card));
function roundPoints(card, fraction, distance, length, seen) {
  if (!fraction) return 0;
  const reading = card.clues.length > 1 ? (card.clues.length - seen) / (card.clues.length - 1) : 0;
  const base = 100 + 50 * Math.max(0, 1 - distance / length) + 50 * reading;
  const effort = 0.75 + 0.25 * (card.formLoad ?? answerLoad(card.input));
  return Math.round(base * difficultyFactor(card) * effort * fraction);
}
// Projecteur : chaque sous-réponse trouvée s’affiche en grand sur la piste,
// une à la fois, au lieu d’une liste complète à la fin.
let spotlightTimer;
function spotlight(text, index = 0, total = 1, tone = 'right') {
  const item = document.createElement('div');
  item.className = 'spot';
  item.dataset.tone = tone;
  const count = document.createElement('small');
  count.textContent = total > 1 ? index + 1 + ' / ' + total : '';
  const label = document.createElement('strong');
  label.textContent = text;
  item.append(count, label);
  el('spotlight').replaceChildren(item);
  clearTimeout(spotlightTimer);
  spotlightTimer = setTimeout(() => item.classList.add('spot-out'), 950);
}
function clearSpotlight() {
  clearTimeout(spotlightTimer);
  el('spotlight').replaceChildren();
}
// « 6 justes sur 7 » se lit mieux qu’un pourcentage, quand la réponse a des éléments à compter.
function partialScore(fraction, input) {
  const list = input?.options?.filter((option) => option.correct) ?? input?.pairs ?? input?.steps ?? input?.items ?? input?.statements;
  const right = Math.round(fraction * (list?.length ?? 0));
  return right && Math.abs(right / list.length - fraction) < 0.001
    ? right + ' juste' + (right > 1 ? 's' : '') + ' sur ' + list.length
    : Math.round(fraction * 100) + ' % réussi';
}
// Correction sur la piste : les réponses composées défilent une par une en grand.
let trackSequenceTimers = [];
function trackSequence(parts, caption, gap, start) {
  trackSequenceTimers.forEach(clearTimeout);
  trackSequenceTimers = [];
  if (parts.length < 2) return;
  el('trackSolution').textContent = '';
  parts.forEach((part, index) =>
    trackSequenceTimers.push(
      setTimeout(() => {
        const solution = showSolution(part);
        el('trackOutcome').textContent = caption + ' · ' + (index + 1) + ' / ' + parts.length;
        solution.classList.remove('seq-pop');
        void solution.offsetWidth;
        solution.classList.add('seq-pop');
        sfx('reveal', index, parts.length);
      }, start + index * gap),
    ),
  );
}
function revealAnswer(parts, precisionLog, success, timing = null) {
  const list = document.createElement('ol');
  list.className = 'answer-reveal' + (success ? ' success' : '');
  // Sans réponse (grille déjà corrigée à côté), seules les précisions sont listées.
  const items = (parts ?? []).map((part) => ({ text: part, kind: 'main' }));
  for (const { step, ok } of precisionLog)
    items.push({ text: (step.whatIf ? step.prompt + ' ' : step.prompt.replace(/\s*\?$/, '') + ' · ') + preciseAnswer(step), kind: ok ? 'bonus' : 'missed' });
  const gap = timing ? timing.gap : items.length > 1 ? Math.max(140, Math.min(320, 1300 / items.length)) : 0;
  const start = timing ? timing.start : 0;
  items.forEach((item, index) => {
    const li = document.createElement('li');
    li.textContent = item.text;
    li.dataset.kind = item.kind;
    li.style.setProperty('--delay', start + index * gap + 'ms');
    list.append(li);
    // Avec le défilé sur la piste, seules les précisions gardent leur son ici.
    if (timing && item.kind === 'main') return;
    setTimeout(() => {
      if (!li.isConnected) return;
      sfx(item.kind === 'bonus' ? 'precision' : item.kind === 'missed' ? 'select' : 'reveal', index, items.length);
    }, start + index * gap + 60);
  });
  return { node: list, delay: start + items.length * gap + 120 };
}
function preciseAnswer(step) {
  if (step.answers?.length) return step.answers[0];
  const input = step.input;
  if (input?.mode === 'range') return input.fields.map((f) => formatQuantity(f.value, f)).join(', ');
  if (input?.options) return input.options.filter((o) => o.correct).map((o) => o.label).join(', ');
  return '';
}
// Leçon d’une erreur (2026-12-24). Une mauvaise réponse est souvent la bonne
// réponse d’une autre question : la rappeler montre ce qui sépare les deux
// notions. Bonnes réponses de la banque → leurs cartes, préparé pendant les temps
// libres (warmUp) ; tant que ce n’est pas prêt, la correction s’en passe.
const answerHomes = new Map();
let answerHomesReady = false;
const listAnswerHomes = inSteps(function* () {
  for (const [index, card] of cards.entries()) {
    if (index % 200 === 199) yield;
    const answer = card.input
      ? card.input.mode === 'single' && card.input.options.find((option) => option.correct).label
      : card.answers[0];
    if (!answer) continue;
    const key = labelKey(answer);
    if (answerHomes.has(key)) answerHomes.get(key).push(index);
    else answerHomes.set(key, [index]);
  }
  answerHomesReady = true;
});
// Réponses trop banales pour désigner une autre question.
const plainAnswers = new Set([
  'oui', 'non', 'vrai', 'faux', 'aucun', 'aucune', 'normal', 'normale', 'normaux', 'augmente', 'augmentee',
  'diminue', 'diminuee', 'eleve', 'elevee', 'bas', 'basse', 'les deux', 'aucun des deux', 'tous', 'toutes',
]);
// Cartes dont ce nom, ou un autre nom de la même notion, est la bonne réponse.
const homesOf = (label) =>
  answerHomesReady
    ? [...new Set([label, ...otherNames(label)].map(labelKey))].flatMap((key) => (answerHomes.get(key) ?? []).map((index) => cards[index]))
    : [];
// Hors de l’item, seules ces cases donnent un rappel utile (« 10 % » ou « Tous les
// ans » répondent à trop de questions sans rapport).
const contrastKinds = new Set(['maladies', 'germes', 'medicaments', 'imagerie', 'biologie', 'signes', 'scores', 'mecanismes']);
function contrastFor(label, card, usable = () => true) {
  const key = labelKey(label);
  if (!answerHomesReady || key.length < 3 || plainAnswers.has(key)) return null;
  if (card.answers.some((answer) => labelKey(answer) === key)) return null;
  const kind = kindByCard.get(card.id);
  let best = null;
  for (const index of answerHomes.get(key) ?? []) {
    const home = cards[index];
    if (home.id === card.id || !usable(home)) continue;
    const near = home.item === card.item;
    if (!near && (/\d/.test(key) || !contrastKinds.has(kind) || kindByCard.get(home.id) !== kind)) continue;
    // Le plus proche d’abord (item, puis matière), puis le plus simple.
    const rank = (near ? 0 : home.theme === card.theme ? 100 : 200) + home.difficulty;
    if (!best || rank < best.rank) best = { rank, home };
  }
  return best?.home ?? null;
}
// Question suivante liée à l’erreur (Thomas, 2026-12-24) : celle dont la mauvaise
// réponse donnée est la bonne réponse. Jamais une question vue depuis moins d’un
// jour, ni deux fois de suite : le but est de distinguer deux notions sur le
// moment, sans faire revenir plus souvent les mêmes questions.
let followUp = null;
function followUpFor(label, card) {
  if (focusPlan || demoAttempts || round.followed) return null;
  const history = historyIndex();
  const recent = recentCardIds();
  return contrastFor(label, card, (home) => {
    const last = history.get(home.id)?.last.date;
    return drawable(home) && !recent.has(home.id) && !(last > Date.now() - day);
  });
}
// Explication courte : la phrase de la correction qui parle de l’erreur est
// surlignée. Deux au plus (la bonne notion et celle
// qu’on a confondue) ; si trop de phrases conviennent, aucune ne l’est.
const lessonWords = (text) =>
  labelKey(text)
    .split(' ')
    .filter((word) => word.length >= 5 || /\d/.test(word))
    .map((word) => word.slice(0, 6)); // « surélevé » et « surélévation » se répondent
function markLesson(node, text, words, context) {
  node.textContent = text;
  const parts = text.split(/(?<=[.;])\s+/);
  if (!words || parts.length < 2) return;
  const common = new Set(lessonWords(context));
  const wanted = new Set(lessonWords(words).filter((word) => !common.has(word)));
  const scores = parts.map((part) => new Set(lessonWords(part).filter((word) => wanted.has(word))).size);
  const top = Math.max(...scores);
  const ties = scores.filter((score) => score === top).length;
  if (!top || ties > 2 || ties > parts.length / 2) return;
  node.replaceChildren(
    ...parts.flatMap((part, i) => [scores[i] === top ? dashboardNode('mark', part) : part, ' ']),
  );
}
// Après une erreur, le temps de lire l’explication et les notes, à environ 28
// caractères par seconde, 12 secondes au plus. « Question suivante » passe avant.
const lessonDuration = (length) => Math.max(correctionDuration(false), Math.min(12000, 2500 + length * 36));
function correctionDuration(comboSuccess) {
  if (!demoAttempts) return braking ? 7600 : 4800;
  if (comboSuccess) return 1900;
  return pendingLink ? 1200 : 1000;
}

// Cette transition est commune au formulaire, au bouton Passer et au chrono.
// Le garde empêche deux événements de noter la même manche.
function finish(result) {
  if (pausedAt !== null || !round?.active) return;
  // Pendant les précisions, le temps écoulé ou « Passer » conservent la réponse principale.
  if (round.phase === 'precision' && typeof result === 'string') {
    const step = round.precisions[round.stepIndex];
    if (step.whatIf && result !== 'ungraded') round.precisionLog.push({ step, ok: false });
    result = round.coreFraction;
  }
  const fraction = typeof result === 'number' ? result : result === 'correct' ? 1 : 0;
  const verdict = typeof result === 'string' ? result : fraction >= 0.75 ? 'correct' : 'incorrect';
  // Trouvée avec l’aide : réussie à l’écran, « non notée » dans l’historique.
  const aided = verdict === 'correct' ? (round.aided ?? 0) : 0;
  const outcome = aided ? 'ungraded' : verdict;
  clearLights();
  const perfect = fraction === 1;
  round.active = false;
  renderReport();
  el('answerPrompt').hidden = true;
  el('questionRecall').hidden = true;
  el('clues').replaceChildren();
  el('clueAnnouncement').textContent = '';

  const { card, seen, start, distance, length } = round;
  if (combo && perfect) combo.done++;
  const comboSuccess = Boolean(combo && combo.done === combo.path.length);
  pendingLink =
    combo && perfect && !comboSuccess
      ? combo.path[combo.done]
      : null;
  if (combo) renderCombo(perfect ? 'ready' : 'failed');
  rotateSubject = !pendingLink && Boolean(combo);
  el('nextHint').textContent = pendingLink
    ? 'Combo · ' + pendingLink.label
    : comboSuccess
      ? 'Combo terminé'
      : 'La prochaine question arrive automatiquement · ' +
        (matchMedia('(hover: none)').matches ? 'touche' : 'survole') + ' la correction pour la garder.';
  // Tri, appariement, ordre : la grille se corrige en place (vert, rouge, liens manquants).
  if (round.phase === 'core' && fraction < 1) round.response.reveal?.();
  // Réussite partielle : seul ce qui était faux ou manquant défile, jamais ce qui était
  // juste, sinon l’erreur passe pour une bonne réponse (retour de Thomas, 2026-12-30).
  const faults = (round.phase === 'core' && fraction < 1 && round.response.faults?.()) || [];
  // Ce qui a trompé le joueur : affirmation mal jugée, option ou réponse fausse.
  const typed = round.coreMode === 'text' && round.coreFraction === 0 ? round.coreGiven : null;
  const missed =
    round.phase !== 'core' || fraction === 1
      ? null
      : typed
        ? { label: typed, words: card.answers[0] }
        : (round.response.missed?.() ?? null);
  const elapsed = Math.max(0, gameTime() - start);
  const fast = !aided && distance < length * HELP_AT;
  const bonus = comboSuccess ? combo.path.length * 75 : 0;
  const bonusPoints = round.bonus * precisionPoints(card);
  const earned = Math.round(roundPoints(card, fraction, distance, length, seen) * (aided ? 0.5 : 1)) + bonusPoints;
  const points = earned ? earned + bonus : 0;
  const id = globalThis.crypto?.randomUUID?.() ?? Date.now() + '-' + Math.random();
  const attempt = {
    id,
    card: card.id,
    date: Date.now(),
    outcome,
    timed: true,
    curve: curveVersion,
    fast,
    points,
    elapsed: Math.round(elapsed),
    clues: seen,
    variant: card.key,
    comboCompleted: combo && !pendingLink ? comboSuccess : undefined,
    fraction: Math.round(fraction * 100) / 100,
    precisions: round.bonus,
    standIn: standInFor.get(card.id),
    form: card.form,
    relais: relayedBy.get(card.id),
    enonce: card.enonce || undefined,
    vu: card.vu,
    rate: missed ? textPrint(missed.source ?? missed.label) : undefined,
    aide: round.aided || undefined,
    faux: round.phase === 'core' && verdict === 'incorrect' ? confusedLabel(card, missed, typed) : undefined,
    piege: card.confusion?.key,
    pieges: shownTraps(card),
    eclair: outcome === 'correct' && !demoAttempts ? skimmed(card, elapsed) : undefined,
    etsi: round.precisionLog.find(({ step }) => step.whatIf)?.ok,
  };
  round.attempt = attempt;
  standInFor.delete(card.id);
  relayedBy.delete(card.id);
  const previousLevel = calculate().level;
  sessionAttempts().push(attempt);
  const focusDone = focusAnswered(card.id, outcome);
  const secretEvent =
    outcome === 'ungraded'
      ? null
      : secretAfterRound({
          outcome,
          level: calculate().level,
          streak: calculate().streak,
          comboLength: comboSuccess ? combo.path.length : 0,
          precisions: round.precisions.length && round.bonus === round.precisions.length ? round.bonus : 0,
          hour: new Date().getHours(),
          answers: sessionAttempts().length,
        });
  const level = calculate().level;
  if (focusDone) el('nextHint').textContent = 'Liste terminée, tout est réussi · retour au tirage normal.';
  el('clock').textContent = (elapsed / 1000).toFixed(1) + ' s';
  el('type').textContent = card.item === 'lca' ? 'Correction · LCA' : 'Correction · Item ' + card.item;
  const finale = comboSuccess ? combo.path.length : 0;
  // Réponse choisie ou écrite, fausse, qui est la bonne réponse d’une autre question.
  const confused =
    missed?.label &&
    typeof result === 'number' &&
    (round.coreMode === 'single' || typed || card.form === 'vf') &&
    (!card.form || card.form === 'vf' || card.form === 'rappel')
      ? missed.label
      : null;
  const next = confused && !pendingLink ? followUpFor(confused, card) : null;
  followUp = next && { id: next.id, answer: card.answers[0], question: card.clues[0].text };
  queuedCard = pendingLink?.card ?? next ?? selectCard();
  queuedCombo = pendingLink || next ? null : planRoundCombo(queuedCard);
  showObstacleResult(
    verdict,
    card,
    pendingLink,
    queuedCard,
    combo?.done || 0,
    finale,
    offset,
    gameTime(),
    Boolean(pendingLink || queuedCombo),
    calculate().streak,
  );
  closeSuggestions();
  el('response').hidden = true;
  for (const id of ['brake', 'skip', 'validate']) el(id).disabled = true;
  el('next').disabled = false;
  nextAt = gameTime() + correctionDuration(comboSuccess);
  nextSpan = correctionDuration(comboSuccess);
  el('next').textContent = 'Question suivante';
  const partial = fraction > 0 && fraction < 1 ? ' · ' + partialScore(fraction, card.input) : '';
  const whatIf = round.precisionLog.find(({ step }) => step.whatIf);
  const precisionLabel = whatIf
    ? whatIf.ok ? ' · « Et si » réussi' : ' · « Et si » à revoir'
    : round.bonus ? ' · ' + round.bonus + ' précision' + (round.bonus > 1 ? 's' : '') : '';
  const label = {
    correct: (perfect ? 'Correct' : 'Presque') + partial + precisionLabel,
    incorrect: 'À revoir' + partial,
    timeout: 'Temps écoulé',
    skipped: 'Question passée',
    ungraded: !aided ? 'Question signalée' : aided === 1 ? 'Trouvée avec l’aide' : 'Trouvée avec un coup de pouce',
  };
  const title = document.createElement('strong');
  title.textContent = label[outcome];
  // Rafale d’origine : la version juste de l’affirmation ratée remplace la réponse type.
  const factOnly = Boolean(missed?.fact) && !card.form;
  if (factOnly) {
    el('trackOutcome').textContent = 'À retenir';
    showSolution(missed.fact);
  }
  // Sous-réponses : défilé en grand sur la piste, synchronisé avec les pastilles.
  const multi = round.coreMode === 'multi';
  const parts = solutionParts(card);
  const shown = faults.length ? faults : parts;
  if (verdict === 'correct' && !perfect) el('trackOutcome').textContent = 'À retenir';
  if (!factOnly) showSolution(shown[0]);
  const sequenced = shown.length > 1 && !(multi && fraction === 1) && !factOnly;
  const timing = sequenced
    ? { start: 320, gap: Math.max(demoAttempts ? 180 : 420, Math.min(verdict === 'correct' ? 560 : 760, (correctionDuration(comboSuccess) - 900) / shown.length)) }
    : null;
  clearSpotlight();
  if (multi && fraction === 1 && parts.length > 1) showSolution(parts.length + ' / ' + parts.length + ' trouvées');
  if (sequenced) trackSequence(shown, el('trackOutcome').textContent, timing.gap, timing.start);
  const answeredGrid =
    round.phase === 'core' && fraction < 1 && (round.response.live || Boolean(round.response.reveal));
  const reveal = revealAnswer(
    // La grille corrigée, juste à côté, donne déjà la réponse.
    (['multi', 'match', 'sort', 'order'].includes(round.coreMode) && answeredGrid) || factOnly ? null : parts,
    round.precisionLog,
    perfect,
    timing,
  );
  const detail = document.createElement('p');
  const explain = () =>
    markLesson(detail, detailOf(card) ?? '', missed && missed.words + (factOnly ? '' : ' ' + card.answers[0]), card.opening.context);
  explain();
  // Réponse donnée avant l’arrivée des corrections : le texte se complète tout seul.
  if (detailOf(card) === null)
    detailsReady.then((ready) => {
      if (ready) explain();
      else detail.textContent = 'Explication indisponible : recharge la page.';
    });
  const source = document.createElement('a');
  [source.textContent, source.href] = card.source;
  source.target = '_blank';
  source.rel = 'noopener noreferrer';
  const footer = document.createElement('div');
  footer.className = 'row';
  footer.append(source);
  const chance = pertinence.deItem(card.item, { titre: itemLabel(dashboardItems.get(card.item)) });
  if (chance) footer.append(chance);
  // Les modalités cliquées restent visibles, corrigées, sous le titre.
  const answered = answeredGrid
      ? el('specialAnswer').firstChild?.cloneNode(true)
      : null;
  answered?.classList.add('answered');
  detail.className = 'reveal-late';
  detail.style.setProperty('--delay', reveal.delay + 'ms');
  // Ta réponse, quand elle diffère de l’attendu, ou la faute de frappe tolérée.
  const notes = [];
  if (round.coreGiven && round.coreFraction < 1)
    notes.push(dashboardNode('p', 'Ta réponse · ' + round.coreGiven, 'given-answer'));
  else if (round.coreTypo)
    notes.push(dashboardNode('p', 'Faute de frappe tolérée · tu as écrit « ' + round.coreGiven + ' »', 'given-answer typo'));
  // La mauvaise réponse choisie, remise à sa place.
  if (missed?.pair) notes.push(dashboardNode('p', 'À ne pas confondre · ' + missed.pair, 'contrast'));
  // Si elle fait l’objet de la question suivante, ne pas en donner la réponse.
  else if (followUp) notes.push(dashboardNode('p', 'Question suivante · liée à ton erreur', 'contrast'));
  else if (confused) {
    const other = contrastFor(confused, card);
    if (other)
      notes.push(dashboardNode('p', '« ' + confused + ' » répond à une autre question · ' + fillTemplate(other.opening.context, false), 'contrast'));
  }
  // Question liée à l’erreur précédente : les deux notions côte à côte.
  if (round.followed)
    notes.push(dashboardNode('p', 'À distinguer de « ' + round.followed.answer + ' » · ' + round.followed.question, 'contrast'));
  if (whatIf) notes.push(dashboardNode('p', (whatIf.step.same ? 'La réponse ne change pas. ' : 'La réponse change. ') + whatIf.step.why, 'contrast'));
  const confusion = confusionNote(card.confusion, attempt);
  if (confusion) notes.push(dashboardNode('p', confusion, 'contrast'));
  // Bonnes réponses de la carte que ce tirage n’affichait pas.
  if (card.restAnswers)
    notes.push(dashboardNode('p', (card.restLabel ?? 'À savoir aussi') + ' · ' + card.restAnswers.join(card.form === 'rang' ? ' → ' : ' ; '), 'rest-answers'));
  // Troisième erreur sur la même idée : le cours qui l’explique (cours.js).
  const lesson = courseNote(attempt);
  if (lesson) notes.push(lesson);
  // Répétition espacée : quand la carte reviendra.
  const memory = memoryStates().get(card.id);
  if (aided)
    notes.push(dashboardNode('p', 'Mémoire · à retenir · elle reviendra bientôt, ' + (round.help === 1 ? 'avec moins d’aide' : 'sans aide'), 'memory-note'));
  else if (memory && outcome !== 'ungraded')
    notes.push(dashboardNode('p', !memory.lastOk
      ? 'Mémoire · notion en rouge · elle reviendra dans quelques questions'
      : 'Mémoire · acquise · ' + memory.ok + ' rappel' + (memory.ok > 1 ? 's' : '') +
        ' réussi' + (memory.ok > 1 ? 's' : '') + ' · demi-vie ' + formatDelay(memory.half) +
        ' · prochaine révision dans ' + formatDelay(memory.due - Date.now()),
    'memory-note' + (memory.lastOk ? '' : ' box-0')));
  el('feedback').replaceChildren(title, reveal.node, ...(answered ? [answered] : []), ...notes, detail, footer);
  if (answered) round.response.decorate?.(answered);
  // Première rencontre : autant de temps pour lire l’explication qu’après une erreur.
  if ((fraction < 1 || aided === 1 || whatIf) && !demoAttempts) {
    nextSpan = lessonDuration(
      [...el('feedback').querySelectorAll('p:not(.memory-note), .tf-rest')].reduce((sum, node) => sum + node.textContent.length, 0),
    );
    nextAt = gameTime() + nextSpan;
  }
  if (fraction > 0 && fraction < 1) sfx('partial');
  if (outcome === 'incorrect' && round.response.mode === 'text') {
    const review = document.createElement('button');
    review.textContent = 'Formulation à vérifier';
    review.onclick = () => {
      attempt.outcome = 'ungraded';
      attemptEdited();
      title.textContent = 'Réponse non notée · ' + card.answers[0];
      review.remove();
      nextAt = gameTime() + correctionDuration(comboSuccess);
      render();
      if (!demoAttempts) store([attempt]);
    };
    footer.append(review);
  }
  if (comboSuccess)
    celebrate('combo', 'Combo ×' + combo.path.length + (level > previousLevel ? ' · Niv. ' + level : ''), finale);
  else if (level > previousLevel) celebrate('level', 'Niveau ' + level);
  // Une baisse de niveau se dit aussi : sinon le ralentissement semble sans cause.
  if (level < previousLevel) title.textContent += ' · Vitesse réduite : niveau ' + level;
  else if (pendingLink) celebrate('step', 'Relais ' + combo.done + ' / ' + combo.path.length);
  if (sound && audio?.state === 'running')
    music.result(
      verdict === 'skipped' ? 'incorrect' : verdict,
      comboSuccess
        ? 'combo'
        : level > previousLevel
          ? 'level'
          : pendingLink
            ? 'step'
            : fast
              ? 'fast'
              : '',
      finale || (pendingLink ? combo.done : 0),
    );

  if (secretEvent) announceSecret(secretEvent);
  if (attempt.outcome !== 'ungraded') watchRank(card.subject);
  const rankBefore = hudRank;
  render();
  // Le gain s’exprime en progression vers la division suivante du grade.
  const gain = rankBefore && hudRank?.step === rankBefore.step ? hudRank.toNext - rankBefore.toNext : 0;
  if (hudRank?.next && gain >= 0.001) {
    const text = ' · +' + (gain * 100).toLocaleString('fr-FR', { maximumFractionDigits: 1 }) + ' % vers ' + hudRank.next.label;
    title.textContent += text;
    if (!el('reward').hidden && el('reward').textContent) el('reward').textContent += text;
    el('gradeMetric').classList.remove('grade-gain');
    void el('gradeMetric').offsetWidth;
    el('gradeMetric').classList.add('grade-gain');
  }
  if (!demoAttempts) store([attempt]);
  if (!demoAttempts) el('next').focus({ preventScroll: true });
}
function playDemoAnswer() {
  const progress = Math.min(
    1,
    (round.distance - round.demoThinkUntil) / (round.demoSubmitAt - round.demoThinkUntil),
  );
  const response = round.response;
  response.fill(progress);
  if (progress < 1 || response.live) return;
  if (response.mode === 'text') response.submitText(round.current.answers[0]);
  else el('response').requestSubmit();
}
function updatePauseControls() {
  const paused = pausedAt !== null;
  const button = el('pause');
  const label = paused ? 'Reprendre la partie' : 'Mettre en pause';
  button.setAttribute('aria-label', label);
  button.title = label + ' (Espace)';
  el('arena').toggleAttribute('data-paused', paused);
  el('response').inert = paused;
  for (const id of ['brake', 'skip', 'validate']) el(id).disabled = paused || !round?.active;
  el('next').disabled = paused || !round || round.active;
  showPause(paused);
  renderReport();
}
// Écran de pause commun à tous les jeux (src/pause.js), posé sur la piste.
// Quitter ramène à l'écran de départ ; la question en cours n'est pas comptée.
const showPause = createPauseScreen(el('course'), {
  resume: togglePause,
  quit: quitGame,
});
function quitGame() {
  if (demoAttempts) return el('demo').onclick();
  resetTrack();
  el('play').focus({ preventScroll: true });
}
// « EDN Sprint » ramène à l’écran de départ, comme « Quitter la partie » (choix de l’auteur, 29 décembre 2026).
el('marque').onclick = (event) => {
  if (event.ctrlKey || event.metaKey || event.shiftKey) return;
  event.preventDefault();
  if (running) quitGame();
  scrollTo({ top: 0 });
};
createCourseLinks(el('course').querySelector('.pause-screen'), true);
// Hauteur que le panneau de réponse peut garder sur la piste pendant la pause : elle
// laisse voir au moins une ligne de cours proposé, s’il y en a.
function fitPause() {
  const screen = courseTally().length ? 236 : 200;
  el('arena').style.setProperty('--pause-room', Math.max(0, el('course').clientHeight - screen) + 'px');
}

// Traînée du réacteur et ciel des phases secrètes, à la taille actuelle de la piste.
function drawTrackEffects(delta, thrust = false) {
  const pace = Math.max(0, Math.min(1, (velocity - speeds[1]) / (speeds[maxLevel] - speeds[1])));
  drawWake(
    delta,
    courseSize.width,
    courseSize.height,
    pace,
    activeSecret?.def.hue ?? themes[round?.card.theme]?.hue ?? 190,
    thrust,
  );
  const kickGlow = sound && audio?.state === 'running' ? Math.max(0, 1 - (audio.currentTime - lastKick) * 5) : 0;
  drawSecret(delta, courseSize.width, courseSize.height, pace, kickGlow);
}

// En pause, la boucle d’animation est arrêtée : un changement de taille
// (plein écran, fenêtre) redessine une fois la piste figée à sa nouvelle taille.
new ResizeObserver(() => {
  if (!running || pausedAt === null) return;
  requestAnimationFrame(() => {
    if (!running || pausedAt === null) return;
    fitPause();
    showCourse(gameTime());
    drawTrackEffects(0);
  });
}).observe(el('course'));

function togglePause() {
  if (!running) return;
  if (pausedAt === null) {
    pausedAt = performance.now();
    fitPause();
    cancelAnimationFrame(frame);
    clearTimeout(beatTimer);
    visualBeats.length = 0;
    nextBeatTime = null;
    music?.reactorPace(0, false);
    music?.releasePad();
  } else {
    pausedDuration += performance.now() - pausedAt;
    pausedAt = null;
    previousTime = gameTime();
    frame = requestAnimationFrame(tick);
    beat();
  }
  if (sound)
    music.bus.gain.setTargetAtTime(pausedAt === null ? 0.62 : 0, audio.currentTime, 0.02);
  updatePauseControls();
  // Le bouton « reprendre » vient de disparaître : le focus revient à la question.
  if (pausedAt === null && !demoAttempts) (round?.active ? round.response.focus : el('next')).focus({ preventScroll: true });
}

function resetTrack() {
  music?.releasePad();
  running = false;
  if (pausedAt !== null && sound)
    music.bus.gain.setTargetAtTime(0.62, audio.currentTime, 0.02);
  pausedAt = null;
  pausedDuration = 0;
  resetBeatVisuals();
  cancelAnimationFrame(frame);
  clearTimeout(beatTimer);
  pendingLink = null;
  combo = null;
  renderCombo();
  clearReward();
  chain = [];
  heldLayer = null;
  rotateSubject = false;
  lastCard = queuedCard = queuedCombo = null;
  trackSequenceTimers.forEach(clearTimeout);
  clearSpotlight();
  lastVariants.clear();
  setFocus(null);
  if (activeSecret) endSecret();
  secretCooldown = 0;
  round = null;
  velocity = 0;
  lastDriveTarget = null;
  offset = 0;
  nextAt = Infinity;
  braking = false;
  el('brake').textContent = 'Ralentir';
  el('brake').setAttribute('aria-pressed', 'false');
  el('clues').replaceChildren();
  resetObstacle();
  clearWake();
  el('signature').replaceChildren();
  el('clueAnnouncement').textContent = '';
  el('response').hidden = true;
  el('pause').disabled = true;
  updatePauseControls();
  el('launch').hidden = false;
  el('timer').value = 0;
  el('feedback').textContent = 'La correction et sa source s’afficheront ici.';
  el('nextHint').textContent = 'Démarre une partie ou lance la démo.';
  el('clock').textContent = '—';
  el('type').textContent = 'Suis les bulles et trouve la réponse';
  showCourse();
}
el('demo').onclick = () => {
  const entering = !demoAttempts;
  resetTrack();
  resetRankBaseline();
  demoAttempts = entering ? [] : null;
  el('demo').setAttribute('aria-pressed', String(entering));
  el('stopDemo').disabled = !entering;
  el('export').disabled = el('importButton').disabled = entering;
  el('status').textContent = entering
    ? 'Démo en cours · progression séparée.'
    : 'Ta progression est de nouveau affichée.';
  render();
  if (entering) start();
  else el('play').focus({ preventScroll: true });
};
el('play').onclick = start;
el('stopDemo').onclick = el('demo').onclick;
el('next').onclick = start;
el('pause').onclick = togglePause;
el('skip').onclick = () => finish('skipped');
// La recherche attend une courte pause de la frappe.
let searchTimer;
el('progressSearch').oninput = () => {
  clearTimeout(searchTimer);
  searchTimer = setTimeout(render, 180);
};
el('progressSearch').onfocus = () => warmUp(prepareSearch);
el('onlyGaps').onchange = render;
function submit(value) {
  if (!round?.active || round.nextStepAt != null) return;
  round.response.submitText?.(value);
}
el('answer').oninput = updateSuggestions;
el('answer').onkeydown = navigateSuggestions;
el('response').onsubmit = (event) => {
  event.preventDefault();
  if (pausedAt !== null || !round?.active) return;
  if (round.nextStepAt != null) return;
  if (round.response.check) {
    const fraction = round.response.check();
    if (fraction !== null) round.response.finish(fraction);
    return;
  }
  submit(currentAnswer());
};
el('brake').onclick = () => {
  braking = !braking;
  el('brake').setAttribute('aria-pressed', String(braking));
  el('brake').textContent = braking ? 'Reprendre la vitesse' : 'Ralentir';
  if (round?.active) round.response.focus.focus({ preventScroll: true });
};
// Drapeau « question bizarre » (signalements.js). Pendant la correction, un appui signale
// la question et annule l’erreur ; un second défait tout. Le reste du temps, il ouvre la
// fiche de retour (retours.js) : souvent, l’appui vise la question qui vient de partir.
const canReport = () => Boolean(round) && !demoAttempts;
function renderReport() {
  const on = canReport() && isReported(round.card.id);
  const label = !canReport() || pausedAt !== null || round.active
    ? 'Donner un retour'
    : on ? 'Annuler le signalement' : 'Question bizarre : la signaler';
  el('report').setAttribute('aria-pressed', String(on));
  el('report').setAttribute('aria-label', label);
  el('report').title = label + ' (R)';
  el('reportWhy').hidden = !on || pausedAt !== null || round.active;
}
function toggleReport() {
  if (!canReport() || pausedAt !== null || round.active) return openFeedback();
  const { card } = round;
  if (isReported(card.id)) {
    removeReport(card.id);
    if (round.unreported) correctAttempt(round.unreported);
    el('nextHint').textContent = 'Signalement annulé.';
  } else {
    reportRound(round);
    el('nextHint').textContent = 'Signalée · elle ne reviendra pas avant d’être corrigée. Appuie encore pour annuler.';
  }
  renderReport();
  render();
}
// « played » : la question en cours, ou la précédente, déjà corrigée.
function reportRound(played) {
  if (played.active) finish('ungraded');
  addReport(played.card, played.coreGiven ?? played.attempt.faux, Math.round(played.attempt.elapsed / 100) / 10, played.phase === 'precision' ? played.precisions[played.stepIndex] : undefined);
  played.unreported = played.attempt.outcome;
  if (played.attempt.outcome !== 'correct') correctAttempt('ungraded', played);
}
function correctAttempt(outcome, { attempt } = round) {
  if (attempt.outcome === outcome) return;
  attempt.outcome = outcome;
  attemptEdited();
  store([attempt]);
}
// La fiche garde le motif avec la question, ou un retour sur tout le jeu.
const openFeedback = createFeedback({
  name: 'Jeu principal',
  pause: (on) => running && on === (pausedAt === null) && togglePause(),
  card: () => canReport() && {
    label: fillTemplate(round.card.clues?.[0]?.text ?? round.card.opening.context, false),
    key: round,
    answered: !round.active,
  },
  reportCard: (reasons, note, played) => {
    if (!isReported(played.card.id)) {
      // Un compliment ou une idée ne retire pas la question du tirage.
      if (reasons.length && reasons.every((reason) => ['Idée', 'J’aime'].includes(reason))) return played.card.id;
      // En pause, la question ne peut pas s’arrêter : on reprend le temps de la clore.
      const held = played.active && pausedAt !== null;
      if (held) togglePause();
      reportRound(played);
      if (held) togglePause();
      renderReport();
      render();
    }
    if (reasons.length || note) explainReport(played.card.id, reasons, note);
  },
  copy: { count: () => openReports().length + newFeedback().length, run: copyReportText },
});
el('report').onclick = toggleReport;
el('reportWhy').onclick = openFeedback;
renderReport();
for (const bank of musicBanks) {
  const option = document.createElement('option');
  option.value = bank.id;
  option.textContent = bank.label + ' · ' + bank.style;
  el('musicBank').append(option);
}
selectMusicBank();
el('musicBank').onchange = (event) => {
  selectMusicBank(event.target.value);
  // Sans ce retrait du focus, la liste gardait la main : F, Espace et les
  // choix au clavier restaient muets jusqu’au prochain clic ailleurs.
  event.target.blur();
};
// Un bouton du pupitre cliqué à la souris garde le focus : Entrée le
// rejouait (plein écran, son, LCA…) au lieu de passer à la question suivante.
document.addEventListener('click', (event) => {
  const button = event.target.closest?.('#sound, #lcaToggle, #fullscreen, #pause, #skip, #brake, #report');
  if (button && event.detail > 0 && document.activeElement === button) button.blur();
});
// Le choix du son est mémorisé. Le navigateur n’autorise l’audio qu’après un
// geste du joueur : un son mémorisé « activé » démarre donc au premier clic
// ou à la première touche, et le bouton l’affiche déjà comme activé.
const soundKey = 'edn-sprint-son';
let soundPending = false;
function renderSound() {
  const on = sound || soundPending;
  el('sound').title = (on ? 'Couper le son' : 'Activer le son') + ' (S)';
  el('sound').setAttribute('aria-pressed', String(on));
}
async function setSound(on) {
  soundPending = false;
  if (!on) {
    if (sound) {
      sound = false;
      music.reactorPace(0, false);
      music.releasePad();
      music.bus.gain.setTargetAtTime(0, audio.currentTime, 0.018);
      clearTimeout(beatTimer);
      resetBeatVisuals();
    }
  } else if (!sound) {
    try {
      const Audio = window.AudioContext || window.webkitAudioContext;
      audio ??= new Audio();
      music ??= new SprintMusic(audio);
      await audio.resume();
      sound = audio.state === 'running';
      music.bus.gain.setTargetAtTime(pausedAt === null ? 0.62 : 0, audio.currentTime, 0.025);
      if (running) beat();
    } catch {
      el('sound').title = 'Son indisponible';
      return;
    }
  }
  renderSound();
}
el('sound').onclick = () => {
  const on = !(sound || soundPending);
  saveItem(soundKey, on ? 'on' : 'off');
  setSound(on);
};
if (savedItem(soundKey) === 'on') {
  soundPending = true;
  renderSound();
  const wake = (event) => {
    if (!soundPending || event.target.closest?.('#sound')) return;
    for (const type of ['pointerdown', 'keydown']) removeEventListener(type, wake, true);
    setSound(true);
  };
  for (const type of ['pointerdown', 'keydown']) addEventListener(type, wake, true);
}
el('export').onclick = exportSave;
el('saveAlertExport').onclick = exportSave;
el('importButton').onclick = () => el('importFile').click();
el('importFile').onchange = (event) => {
  const file = event.target.files[0];
  event.target.value = '';
  if (file) saveReady.then(() => importSave(file));
};
el('export').disabled = el('importButton').disabled = true;
const saveReady = loadSave().then(() => {
  el('export').disabled = el('importButton').disabled = Boolean(demoAttempts);
  resetRankBaseline();
  render();
  refreshLaunchCourses();
  drawPatience = 10;
  for (const work of [fillCatalog, findTwins, countKinWords, listKnownAnswers, listAnswerHomes]) warmUp(work);
  variantsReady.then(() => warmUp(listCaseHomes));
});
drawScenery(offset);

// Entraînement ciblé lancé depuis le tableau de bord (case, item, matière, erreurs).
function startFocus(plan) {
  if (demoAttempts) el('demo').onclick();
  setFocus(plan);
  if (!focusPlan) return;
  if (!round?.active && !pendingLink) queuedCard = queuedCombo = null;
  el('arena').scrollIntoView({ behavior: 'smooth', block: 'start' });
  if (!running) start();
  else if (!round?.active && pausedAt === null) nextAt = Math.min(nextAt, gameTime() + 600);
}
el('focusExit').onclick = () => {
  setFocus(null);
  if (!round?.active && !pendingLink) queuedCard = queuedCombo = null;
};

// La correction survolée (ou parcourue au clavier) retient la question suivante.
const answerDock = document.querySelector('.answer-dock');
answerDock.addEventListener('pointerenter', (event) => {
  if (event.pointerType === 'mouse') readingHold = true;
});
// Au doigt, il n’y a pas de survol : toucher la correction la garde affichée, la
// toucher encore la libère. Un sigle touché (sigles.js) la garde toujours.
answerDock.addEventListener('pointerup', (event) => {
  if (event.pointerType === 'mouse' || round?.active || event.target.closest('a, button')) return;
  touchHold = event.sigle || !touchHold;
});
answerDock.addEventListener('pointerleave', () => (readingHold = false));
answerDock.addEventListener('focusin', () => (readingHold = !round?.active));
answerDock.addEventListener('focusout', () => (readingHold = false));

// Raccourcis clavier : 1-9 pour les choix et l’ordre, ← / → (ou V / N) pour la rafale,
// Entrée pour valider une grille complète (ordre, appariement, tri), Espace ou Échap
// pour la pause (Espace : src/pause.js), F pour le plein écran, Entrée pour la
// question suivante. Inactifs pendant une saisie. F est rendu au plein écran
// (choix de Neperion, 2026-12-09) : « Faux » passe sur → ou N.
document.addEventListener('keydown', (event) => {
  // defaultPrevented : la touche est déjà traitée (Entrée sur un curseur valide
  // la réponse ; sans ce garde, elle sautait aussi toute la correction).
  if (event.defaultPrevented || event.ctrlKey || event.metaKey || event.altKey || event.isComposing) return;
  const target = event.target;
  const typing =
    target instanceof HTMLInputElement && target.type !== 'range'
      ? true
      : target instanceof HTMLSelectElement || target instanceof HTMLTextAreaElement;
  const key = event.key.toLowerCase();
  // Échap met en pause, comme dans les mini-jeux, même pendant une saisie.
  const pauseKey = key === 'escape' && running && !event.repeat;
  if (typing && !(pauseKey && target === el('answer'))) return;
  if (key === 'f') {
    event.preventDefault();
    toggleFullscreen();
    return;
  }
  // Échap quitte aussi le mode immersif quand le navigateur n’a pas ouvert
  // de vrai plein écran (sinon il le quitte lui-même).
  if (key === 'escape' && document.body.classList.contains('immersive') && !document.fullscreenElement) {
    toggleFullscreen();
    return;
  }
  if (pauseKey) {
    event.preventDefault();
    togglePause();
    return;
  }
  if (key === 'r') {
    event.preventDefault();
    toggleReport();
    return;
  }
  if (!running || pausedAt !== null) return;
  if (round?.active) {
    const host = el('specialAnswer');
    // Rangée du haut : la position de la touche (Digit1 à Digit9) compte autant
    // que son caractère. En AZERTY, elle donne & é " ' sans Maj, pas 1 2 3 4.
    const digit = /^[1-9]$/.test(key) ? key : /^Digit([1-9])$/.exec(event.code)?.[1];
    if (digit) {
      const choices = host.querySelectorAll('.choice-card');
      const choice = choices[Number(digit) - 1];
      if (choice && !choice.disabled) {
        event.preventDefault();
        choice.click();
      }
    } else if (['v', 'n', 'arrowleft', 'arrowright'].includes(key)) {
      // Vrai : ← ou V ; Faux : → ou N (F est réservé au plein écran).
      const button = host.querySelector(key === 'v' || key === 'arrowleft' ? '.tf-true' : '.tf-false');
      if (button && !button.disabled) {
        event.preventDefault();
        button.click();
      }
    } else if (key === 'enter' && round.response.check && !round.response.live) {
      // Entrée valide (grille complète ou curseurs) et ne rejoue jamais le
      // bouton sous le focus, qui retirait une étape ou défaisait un lien.
      // Espace active un bouton atteint avec Tab (src/pause.js).
      event.preventDefault();
      if (round.response.check() !== null) el('response').requestSubmit();
    }
    return;
  }
  if (key === 'enter' && !el('next').disabled && !(target instanceof HTMLButtonElement || target instanceof HTMLAnchorElement)) {
    event.preventDefault();
    el('next').click();
  }
});

// Montée ou descente de grade. Une matière s’annonce en petit, avec son
// pictogramme et sa couleur ; le grade global occupe tout l’écran, avec jingle.
let rankupTimer;
let subjectRankTimer;
function announceRank(event) {
  const up = event.up;
  const global = !subjectTheme.has(event.scope);
  if (!global) {
    const theme = themes[subjectTheme.get(event.scope)];
    const toast = el('subjectRank');
    toast.dataset.dir = up ? 'up' : 'down';
    toast.style.setProperty('--theme-hue', theme.hue);
    toast.style.setProperty('--tier', event.step.tier.color);
    const icon = dashboardNode('span', undefined, 'subject-rank-icon');
    icon.append(glyph(theme.emblem));
    const text = dashboardNode('span', undefined, 'subject-rank-text');
    text.append(
      dashboardNode('small', event.scope + ' · ' + (up ? 'montée' : 'descente')),
      dashboardNode('strong', event.step.label),
    );
    toast.replaceChildren(icon, text, rankEmblem(event.step, 24));
    toast.hidden = false;
    toast.classList.remove('subject-rank-play');
    void toast.offsetWidth;
    toast.classList.add('subject-rank-play');
    clearTimeout(subjectRankTimer);
    subjectRankTimer = setTimeout(() => (toast.hidden = true), 2600);
    sfx(up ? 'subject-up' : 'demote', event.step.tierIndex, rankTiers.length);
    return;
  }
  const box = el('rankup');
  box.dataset.dir = up ? 'up' : 'down';
  box.style.setProperty('--tier', event.step.tier.color);
  const headline = event.headline ?? (up ? 'Promotion' : 'Rétrogradation');
  const rays = dashboardNode('span', undefined, 'rankup-rays');
  box.replaceChildren(
    rays,
    rankEmblem(event.step, 132),
    dashboardNode('small', headline + ' · ' + event.scope),
    dashboardNode('strong', event.step.label),
    dashboardNode('span', decimalPercent(event.value) + ' de maîtrise · ' + grade(event.value) + ' / 20'),
  );
  box.hidden = false;
  box.classList.remove('rankup-play');
  void box.offsetWidth;
  box.classList.add('rankup-play');
  const arena = el('arena');
  arena.classList.remove('rank-flash');
  void arena.offsetWidth;
  if (up) arena.classList.add('rank-flash');
  clearTimeout(rankupTimer);
  rankupTimer = setTimeout(() => (box.hidden = true), up ? 4200 : 2600);
  if (up) celebrate('combo', '', 8 + event.step.tierIndex);
  if (sound && audio?.state === 'running') music.jingle(up ? 'promote' : 'demote', event.step.tierIndex);
  // Une montée retient la question suivante, le temps de la savourer.
  if (up && !demoAttempts && running && !round?.active) nextAt = Math.max(nextAt, gameTime() + 3800);
}

// Option LCA : retire la lecture critique du tirage et des statistiques.
// Téléphone, dans les deux sens : la piste est trop basse pour montrer à la
// fois l'énoncé, les indices et le panneau de réponse.
function compactScreen() {
  return innerWidth < 700 || innerHeight < 500;
}
// Panneau de réponse extensible : la place supplémentaire demandée par le
// contenu est prise sur la piste (variable --answer-extra, voir style.css).
const answerFit = (() => {
  const arena = el('arena');
  const content = document.querySelector('.answer-content');
  const dock = document.querySelector('.answer-dock');
  const slot = document.querySelector('.answer-slot');
  let current = 0;
  function fit() {
    const immersive = document.body.classList.contains('immersive');
    // Mêmes formules que style.css (--slot-height et hauteur de piste).
    const base = Math.min(immersive ? 140 : 124, Math.max(104, innerHeight * (immersive ? 0.14 : 0.13)));
    // Hauteur naturelle du contenu (scrollHeight ne descend jamais sous la zone visible).
    const measure = () => {
      const top = content.getBoundingClientRect().top - content.scrollTop;
      let natural = 0;
      for (const child of content.children) {
        if (!child.getClientRects().length) continue;
        natural = Math.max(natural, child.getBoundingClientRect().bottom + parseFloat(getComputedStyle(child).marginBottom) - top);
      }
      return natural + dock.offsetHeight - content.clientHeight;
    };
    // Le panneau monte par-dessus la piste sans la décaler. Pendant la saisie,
    // il laisse 200 px visibles en haut (HUD, indices, vaisseau) ; pendant la
    // correction (piste à l'arrêt), 140 px (rien sur téléphone). Sur téléphone,
    // il reste sous le HUD deux rangées d'indices.
    const narrow = innerWidth < 700;
    const compact = compactScreen();
    const metrics = document.querySelector('.course .metrics');
    const hud = metrics.offsetTop + metrics.offsetHeight;
    const floor = round?.active ? (compact ? hud + 84 : 200) : (narrow ? 0 : 140);
    arena.style.setProperty('--course-floor', floor + 'px');
    arena.style.setProperty('--hud-bottom', hud + 'px');
    if (arena.dataset.compact !== String(compact)) {
      arena.dataset.compact = String(compact);
      // Écran tourné en pleine question : l'énoncé rejoint le panneau.
      if (compact && round?.active && round.phase === 'core') {
        round.recall = true;
        el('questionRecall').hidden = false;
      }
    }
    const course = immersive || compact
      ? el('course').offsetHeight
      : Math.min(640, Math.max(355, innerHeight * 0.55));
    const cap = Math.max(0, course - floor);
    // Si le contenu ne tient toujours pas, il rétrécit un peu (jusqu'à 72 %)
    // plutôt que de défiler.
    let scale = 1;
    const zoom = (value) => {
      for (const child of content.children) child.style.zoom = value === 1 ? '' : String(value);
    };
    zoom(1);
    let needed = measure();
    while (needed - base > cap && scale > (narrow ? 0.6 : 0.73)) {
      scale -= 0.04;
      zoom(scale);
      needed = measure();
    }
    const extra = Math.round(Math.max(0, Math.min(cap, needed - base)));
    // Sur ordinateur, l'énoncé et les indices de la rangée du bas se placent
    // d'emblée au-dessus du panneau, sans passer sous le HUD (voir style.css).
    // Ils ne remontent ensuite que si le panneau grandit pendant la question.
    if (round?.active) {
      const opening = el('clues').firstElementChild?.offsetHeight ?? 0;
      arena.style.setProperty('--lift-time', round.lift === undefined ? '0s' : '0.34s');
      round.lift = Math.max(round.lift ?? 0, extra + 12);
      arena.style.setProperty('--clue-lift', round.lift + 'px');
      arena.style.setProperty('--clue-ceiling', Math.max(0, course - hud - opening - 4) + 'px');
    }
    if (Math.abs(extra - current) < 4) return;
    current = extra;
    arena.style.setProperty('--answer-extra', extra + 'px');
    arena.dataset.answerRaised = String(extra > 0);
  }
  const observer = new ResizeObserver(() => requestAnimationFrame(fit));
  for (const node of [el('feedback'), el('response'), el('specialAnswer')]) observer.observe(node);
  new MutationObserver(() => requestAnimationFrame(fit)).observe(content, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden'] });
  addEventListener('resize', () => requestAnimationFrame(fit));
  return fit;
})();
function renderLcaToggle() {
  el('lcaToggle').setAttribute('aria-pressed', String(lcaEnabled));
  el('lcaToggle').title = lcaEnabled
    ? 'LCA incluse · cliquer pour la retirer du tirage et des statistiques'
    : 'LCA retirée · cliquer pour la remettre dans le tirage et les statistiques';
}
el('lcaToggle').onclick = () => {
  lcaEnabled = !lcaEnabled;
  try {
    localStorage.setItem('edn-sprint-lca', lcaEnabled ? 'on' : 'off');
  } catch {}
  renderLcaToggle();
  if (!round?.active && !pendingLink) queuedCard = queuedCombo = null;
  el('status').textContent = lcaEnabled ? 'LCA incluse dans le tirage.' : 'LCA retirée du tirage et des statistiques.';
  render();
};
renderLcaToggle();

// Plein écran : la partie occupe tout l’écran, sans défilement ni tableau de bord.
function setImmersive(on) {
  document.body.classList.toggle('immersive', on);
  el('fullscreen').setAttribute('aria-pressed', String(on));
  const label = on ? 'Quitter le plein écran' : 'Plein écran';
  el('fullscreen').setAttribute('aria-label', label);
  el('fullscreen').title = label + (on ? ' (F ou Échap)' : ' (F)');
}
async function toggleFullscreen() {
  const on = !document.body.classList.contains('immersive');
  setImmersive(on);
  try {
    if (on && !document.fullscreenElement) await document.documentElement.requestFullscreen?.({ navigationUI: 'hide' });
    else if (!on && document.fullscreenElement) await document.exitFullscreen();
  } catch {}
  if (round?.active) round.response.focus.focus({ preventScroll: true });
}
el('fullscreen').onclick = toggleFullscreen;
document.addEventListener('fullscreenchange', () => {
  if (!document.fullscreenElement && document.body.classList.contains('immersive')) setImmersive(false);
});

// Phase secrète : grande annonce à l’entrée, petite à la sortie.
let secretTimer;
function announceSecret(event) {
  const { def } = event;
  if (event.kind === 'failed') {
    celebrate('step', 'Phase secrète interrompue · ' + def.name);
    sfx('miss');
    return;
  }
  const box = el('secretBanner');
  box.style.setProperty('--secret-hue', def.hue);
  box.dataset.kind = event.kind;
  const lines =
    event.kind === 'start'
      ? [
          dashboardNode('small', event.first ? 'Secret découvert · ' + discoveredCount() + ' / ' + secretDefs.length : 'Phase secrète'),
          dashboardNode('strong', def.name),
          dashboardNode('span', def.rule + ' · tiens ' + def.length + ' questions sans erreur'),
        ]
      : [
          dashboardNode('small', 'Phase secrète réussie'),
          dashboardNode('strong', def.name),
          dashboardNode('span', 'Réussie ×' + secretCollection[def.id].cleared),
        ];
  box.replaceChildren(...lines);
  box.hidden = false;
  box.classList.remove('secret-play');
  void box.offsetWidth;
  box.classList.add('secret-play');
  clearTimeout(secretTimer);
  secretTimer = setTimeout(() => (box.hidden = true), 3400);
  celebrate('combo', '', event.kind === 'start' ? 10 : 7);
  if (sound && audio?.state === 'running') music.jingle(event.kind === 'start' ? 'secret' : 'promote', 2);
  if (!demoAttempts && running && !round?.active) nextAt = Math.max(nextAt, gameTime() + 3200);
}

