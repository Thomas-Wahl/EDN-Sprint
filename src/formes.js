'use strict';

// Formes de révision (2026-12-09). Le joueur est vu comme un réseau qu’on
// entraîne : s’il revoit une notion toujours sous la forme exacte de sa carte
// (mêmes options, même mise en page, même sens), il apprend la carte plus que
// la notion et réussit moins bien les questions nouvelles des examinateurs
// (surapprentissage). Une carte déjà réussie revient donc souvent sous une
// autre forme, construite à partir de ses propres données :
//  - QRU dont la réponse est une notion de cours (syndrome, score, signe, germe,
//    médicament…) → rappel : la réponse s’écrit, avec pour suggestions d’autres
//    notions de la même famille (data/notions.js) ;
//  - QRU dont l’énoncé décrit un cas → question à l’envers : le nom est donné, il
//    faut retrouver sa description parmi quatre (envers.js) ;
//  - QRU chiffré → curseur (chiffres.js) ;
//  - QRM → vrai/faux : chaque proposition est jugée seule ;
//  - appariement → QRU sur une paire, dans un sens ou dans l’autre ;
//  - tri → vrai/faux sur la colonne de chaque élément, ou choix de tous les
//    éléments d’une colonne ;
//  - QRM → l’intrus : trois bonnes réponses et une fausse, à désigner ;
//  - appariement → vrai/faux sur des associations justes ou échangées ;
//  - ordre → quelle étape vient en premier (ou en dernier) parmi quelques-unes ;
//  - curseur → choix entre la bonne valeur et trois valeurs voisines.
// Règles de l’auteur (2026-12-28) : la forme doit convenir à la réponse. Jamais de
// vrai/faux à partir d’un choix unique (la vraie trouvée, tout le reste est faux) ;
// jamais de chiffre ni de réponse trop précise au clavier.
// La tentative reste notée sur la carte (répétition espacée inchangée), avec
// le champ « form » ; le tableau de bord en tire la mesure « Transfert », qui
// règle à son tour la part des révisions posées sous une autre forme.

// Déclinaisons (2026-12-22). Avant même de changer de forme, une carte ne se
// présente presque jamais deux fois à l’identique :
//  - énoncé : la formulation la moins vue parmi celle de la carte et ses
//    reformulations (tools/variantes/*.txt → data/offline-variantes.js) ;
//  - contenu : pièges, affirmations, paires, étapes et bornes de curseur tirés au
//    sort dans un vivier (celui de la carte, complété par ses variantes).
// La première rencontre montre toutes les bonnes réponses de la carte ; les
// suivantes n’en tirent qu’une partie, et la correction rappelle les autres.
// Le fichier des reformulations arrive après l’ouverture de la page (loadLater,
// game.js) : d’ici là, une carte garde son énoncé et ses pièges d’origine.
const variantsOf = (card) => (typeof ednVariantes === 'undefined' ? undefined : ednVariantes[card.id]);
const randomInt = (low, high) => low + Math.floor(Math.random() * (high - low + 1));
const sample = (list, size) => shuffled(list).slice(0, Math.max(0, size));
// Comme sample, en gardant d’abord l’élément qui a trompé le joueur la dernière
// fois (champ « rate » de la réponse) : l’erreur elle-même est revérifiée.
const textPrint = (text) => {
  let hash = 5381;
  for (const char of text) hash = (Math.imul(hash, 33) ^ char.codePointAt(0)) >>> 0;
  return hash.toString(36);
};
function sampleMissed(list, size, print, textOf) {
  const missed = print && size > 0 ? list.find((entry) => textPrint(textOf(entry)) === print) : undefined;
  return missed === undefined ? sample(list, size) : [missed, ...sample(list.filter((entry) => entry !== missed), size - 1)];
}

// Énoncé qui annonce un nombre ou réclame la liste entière : ses bonnes réponses
// restent toutes affichées. Énoncé négatif : pas de forme qui l’inverserait.
const fixedCount =
  /\b(deux|trois|quatre|cinq|six|sept|huit|triade|tetrade|pentade|duo|trio|tous|toutes|liste|complet|complete|intrus|\d+ (criteres|signes|elements|causes|facteurs|piliers|types|grands?|principa\w+|etapes|stades|temps|familles|conditions|examens|mesures|objectifs|composantes|dimensions|axes))\b/;
const keepsCount = (card) => fixedCount.test(labelKey(card.opening?.context ?? ''));

// Formulation la moins souvent lue, puis la plus ancienne ; départage au hasard.
function pickWording(card, record) {
  const wordings = [card.opening.context, ...(variantsOf(card)?.e ?? [])];
  if (wordings.length === 1) return 0;
  const seen = record?.enonces ?? [];
  if (!seen.length) return randomInt(0, wordings.length - 1);
  const ranks = wordings.map((_, i) => [seen.filter((n) => n === i).length, seen.lastIndexOf(i), Math.random(), i]);
  ranks.sort((a, b) => a[0] - b[0] || a[1] - b[1] || a[2] - b[2]);
  return ranks[0][3];
}
// Carte complétée : énoncé choisi et vivier entier (pièges, affirmations, paires de rechange).
function enrichCard(card) {
  const record = historyIndex().get(card.id);
  const extra = variantsOf(card) ?? {};
  const enonce = pickWording(card, record);
  const next = { ...card, enonce, seenBefore: Boolean(record), missedPrint: record?.last.rate };
  if (enonce) next.opening = { ...card.opening, context: extra.e[enonce - 1] };
  const input = card.input;
  if (input?.options && extra.d)
    next.input = { ...input, options: [...input.options, ...extra.d.map((label) => ({ label, correct: false }))] };
  if (input?.statements && extra.a) next.input = { ...input, statements: [...input.statements, ...extra.a] };
  if (input?.pairs && extra.p) next.input = { ...input, pairs: [...input.pairs, ...extra.p] };
  return next;
}
// Tirage du contenu affiché dans le vivier d’une carte complétée.
function drawContent(card, original) {
  const input = card.input;
  if (!input) return { ...card, ...writtenAnswer(card, card.answers) };
  const again = card.seenBefore;
  const whole = keepsCount(original) || keepsCount(card);
  const next = { ...card };
  if (input.mode === 'single') {
    const right = input.options.filter((option) => option.correct);
    const wrong = input.options.filter((option) => !option.correct);
    const traps = sampleMissed(wrong, original.input.options.length - 1, card.missedPrint, (option) => option.label);
    // Une notion que le joueur a confondue avec la réponse revient comme piège (confusions.js).
    const confusion = quantityOf(original) ? null : confusionIn(right[0].label, wrong);
    if (confusion) {
      if (!traps.includes(confusion.option)) traps[traps.length - 1] = confusion.option;
      next.confusion = { ...confusion.entry, trap: confusion.option.label };
    }
    next.input = { ...input, options: [...right, ...traps] };
  } else if (input.mode === 'multi') {
    const right = input.options.filter((option) => option.correct);
    const wrong = input.options.filter((option) => !option.correct);
    const wrongBase = original.input.options.filter((option) => !option.correct).length;
    const shown = again && !whole ? sample(right, randomInt(2, right.length)) : right;
    const size = again ? Math.max(wrongBase > 1 ? 2 : 1, randomInt(5, 6) - shown.length) : wrongBase;
    next.input = { ...input, options: [...shown, ...sampleMissed(wrong, Math.min(size, wrong.length), card.missedPrint, (option) => option.label)] };
    const rest = right.filter((option) => !shown.includes(option)).map((option) => option.label);
    if (rest.length) next.restAnswers = rest;
    next.type = answerTypeLabel(kindByCard.get(card.id), next.input, card.answers);
  } else if (input.mode === 'truefalse') {
    if (again) next.input = { ...input, statements: sampleMissed(input.statements, Math.min(randomInt(3, 4), input.statements.length), card.missedPrint, ([text]) => text) };
    else next.input = original.input;
  } else if (input.mode === 'match') {
    const base = original.input.pairs.length;
    if (whole || !again) next.input = original.input;
    else next.input = { ...input, pairs: sample(input.pairs, Math.min(input.pairs.length, randomInt(3, Math.max(3, Math.min(5, base))))) };
  } else if (input.mode === 'sort') {
    if (again && !whole && input.items.length >= 5) {
      const sides = [0, 1].map((side) => shuffled(input.items.filter(([, column]) => column === side)));
      const rest = shuffled([...sides[0].slice(1), ...sides[1].slice(1)]);
      next.input = { ...input, items: [sides[0][0], sides[1][0], ...rest.slice(0, randomInt(2, Math.min(4, rest.length)))] };
    }
  } else if (input.mode === 'order') {
    // Retirer des étapes ne change pas l’ordre des autres.
    if (again && !whole && input.steps.length >= 4) {
      const kept = new Set(sample(input.steps, randomInt(3, input.steps.length)));
      next.input = { ...input, steps: input.steps.filter((step) => kept.has(step)) };
    }
  } else if (input.mode === 'range') {
    next.input = { ...input, fields: input.fields.map((field) => trimScale(field, field.value, field.value)) };
  } else if (input.mode === 'interval') {
    next.input = { ...input, field: trimScale(input.field, input.field.low, input.field.high) };
  }
  return next;
}
// Curseur : l’échelle est raccourcie au hasard de chaque côté, pour que la bonne
// valeur ne soit pas toujours à la même place. Au moins dix crans restent.
function trimScale(field, low, high) {
  const cell = (value) => Math.round((value - field.min) / field.step);
  const total = cell(field.max);
  let spare = total - 10;
  const cutLow = Math.max(0, Math.min(spare, randomInt(0, Math.floor(cell(low) * 0.6))));
  spare -= cutLow;
  const cutHigh = Math.max(0, Math.min(spare, randomInt(0, Math.floor((total - cell(high)) * 0.6))));
  const at = (n) => Number((field.min + n * field.step).toFixed(6));
  return { ...field, min: at(cutLow), max: at(total - cutHigh) };
}
// Empreinte de ce que la question montre (énoncé, modalité, contenu sans ordre).
// Elle est gardée avec la réponse, pour que presentCard évite les affichages déjà vus.
function displayPrint(card) {
  const input = card.input ?? {};
  const content =
    input.options?.map((option) => option.label) ??
    input.statements?.map(([text]) => text) ??
    input.pairs?.map((pair) => pair.join('>')) ??
    input.items?.map(([label]) => label) ??
    input.steps ??
    [];
  return textPrint([card.opening.context, input.mode ?? 'text', ...[...content].sort()].join('|'));
}
// Point d’entrée du jeu. Un maillon de combo garde sa modalité ; hors combo, une
// carte déjà vue peut en plus changer de forme (reviewForm). Dix tirages au plus
// cherchent un affichage jamais montré ; à défaut, le plus ancien revient.
function presentCard(card, linked = false) {
  const shown = historyIndex().get(card.id)?.vus ?? [];
  let oldest = null;
  for (let attempt = 0; attempt < 10; attempt++) {
    const enriched = enrichCard(card);
    const shaped = linked ? enriched : reviewForm(enriched);
    const next = shaped.form ? shaped : drawContent(enriched, card);
    next.vu = displayPrint(next);
    const last = shown.lastIndexOf(next.vu);
    if (last < 0) return next;
    if (!oldest || last < oldest.last) oldest = { next, last };
  }
  return oldest.next;
}

const formHints = {
  rappel: 'Autre forme · écris la réponse, sans liste de choix (suggestions en tapant)',
  curseur: 'Règle le curseur sur la bonne valeur (flèches ou −/+) puis valide',
  zone: 'Règle le curseur sur une valeur juste (plusieurs crans acceptés) puis valide',
  envers: 'Autre forme · le nom est donné, retrouve sa description · clique ou tape son numéro',
  vf: 'Autre forme · juge chaque proposition seule pour cette question (← Vrai, → Faux)',
  paire: 'Une seule réponse · clique ou tape son numéro',
  tri: 'Autre forme · chaque élément est-il dans la bonne colonne ? (← Vrai, → Faux)',
  intrus: 'Autre forme · une seule proposition est fausse · clique ou tape son numéro',
  liens: 'Autre forme · chaque association est-elle juste ? (← Vrai, → Faux)',
  colonne: 'Autre forme · trouve tout ce qui va dans cette catégorie · une erreur arrête la question',
  rang: 'Autre forme · un seul élément à trouver, le premier ou le dernier selon l’énoncé · clique ou tape son numéro',
  valeur: 'Autre forme · une seule valeur est juste · clique ou tape son numéro',
};

// Racines des mots pleins (5 lettres ou plus), pour repérer un indice qui
// trahirait la réponse d’une forme construite à la volée.
const formStem = (word) => word.replace(/(ques|que|es|e|s|x)$/, '');
const fullWords = (text) =>
  labelKey(String(text))
    .split(' ')
    .filter((word) => word.length >= 5)
    .map(formStem);

// Notions qui se répondent au clavier (data/notions.js), par nom ; chaque ligne
// donne le nom affiché puis les autres noms acceptés.
const bareName = (label) => label.replace(/^(?:les? |la |l[’'])(?=\S)/i, '');
const notionBook = new Map();
for (const [family, lines] of Object.entries(ednNotions))
  for (const line of lines.trim().split('\n')) {
    const names = line.split(' = ');
    for (const name of names) notionBook.set(labelKey(name), { names, family });
  }
const notionOf = (label) => notionBook.get(labelKey(bareName(label ?? '')));
const otherNames = (label) => notionOf(label)?.names.filter((name) => name !== label) ?? [];

// Une réponse s’écrit de mémoire si c’est une notion connue et si la question en
// demande le nom ; « que faire », « pourquoi » ou « quelle conduite » laissent trop
// de réponses possibles.
const negativeStem = /\b(sauf|faux|fausse|exception|n est pas|ne sont pas|pas un|pas une|inexact|ne doit pas)\b/;
const looseQuestion =
  /\b(pourquoi|a quoi|en quoi|conduite|attitude|precaution|consequence|interet|avantage|inconvenient|conseil|conseiller|element|situation|contexte|terrain|explication|raison|objectif|role|particularite|caracteristique|interpretation|signification|orientation|outre|en plus)\b/;
const openVerb = /\b(que|qu|comment)\b/;
const namingVerb = /\b(suspecter|suspectes?|evoquer|evoques?|craindre|redouter|diagnostiquer|signifie|designe|nomme|nommer|appelle|appeler|s agit il)\b/;
function recallEligible(card) {
  const context = labelKey(card.opening?.context ?? '');
  return (
    Boolean(notionOf(card.input.options.find((option) => option.correct)?.label)) &&
    !negativeStem.test(context) &&
    !looseQuestion.test(context) &&
    (!openVerb.test(context) || namingVerb.test(context))
  );
}

// Suggestions pendant la frappe : les notions de la même famille que la réponse.
function* recallPools() {
  for (const [family, lines] of Object.entries(ednNotions))
    answerCatalog['forme:' + family] = lines.trim().split('\n').map((line) => line.split(' = ')[0]);
  yield;
}
// Carte à écrire : toutes les façons de nommer la réponse sont acceptées.
function writtenAnswer(card, answers) {
  const notion = notionOf(answers[0]);
  if (!notion) return { answers };
  return { answers: [...new Set([...answers, bareName(answers[0]), ...notion.names])], category: 'forme:' + notion.family };
}

// Formes possibles d’une carte, avec leur poids. Un choix unique n’a que la forme
// qui lui convient ; sinon il revient avec un autre énoncé et d’autres pièges.
function formsFor(card, record) {
  const mode = card.input?.mode;
  if (mode === 'single') {
    if (quantityOf(card)) return [['curseur', 1]];
    const forms = record && recallEligible(card) ? [['rappel', 1]] : [];
    // Peu de cartes ont une question à l’envers : elle passe un peu devant.
    if (reverseChoices(card)) forms.push(['envers', 1.5]);
    return forms;
  }
  const context = labelKey(card.opening?.context ?? '');
  if (mode === 'multi') {
    const right = card.input.options.filter((option) => option.correct).length;
    const forms = right >= 3 && !negativeStem.test(context) ? [['intrus', 1]] : [];
    // Énoncé qui annonce le nombre de réponses : le compte ferait deviner la fin de la rafale.
    if (right >= 2 && right < card.input.options.length && !keepsCount(card)) forms.push(['vf', 1]);
    return forms;
  }
  if (mode === 'match' && card.input.pairs.length >= 3) return [['paire', 1], ['liens', 1]];
  if (mode === 'sort' && card.input.items.length >= 3) return [['tri', 1], ['colonne', 1]];
  if (mode === 'order' && card.input.steps.length >= 3) return [['rang', 1]];
  if (mode === 'range' && card.input.fields.length === 1 && nearbyValues(card.input.fields[0]).length >= 3) return [['valeur', 1]];
  return [];
}

// Valeurs voisines d’un curseur, sur ses crans et dans ses bornes.
function nearbyValues(field) {
  const values = new Set();
  for (const factor of [0.25, 0.5, 0.67, 0.75, 1.25, 1.33, 1.5, 2, 3]) {
    const value = Number((field.min + Math.round((field.value * factor - field.min) / field.step) * field.step).toFixed(6));
    if (value !== field.value && value >= field.min && value <= field.max && value > 0) values.add(value);
  }
  return [...values];
}

function formCard(card, form, fields) {
  const kind = kindByCard.get(card.id);
  const next = { ...card, ...fields, form };
  next.type = 'Autre forme · ' + answerTypeLabel(kind, next.input, next.answers) + (form === 'rappel' ? ' · à écrire' : '');
  next.formHint = formHints[form];
  return next;
}
function buildForm(card, form) {
  const input = card.input;
  if (form === 'rappel') {
    const correct = input.options.find((option) => option.correct).label;
    const answers = [correct, ...card.answers.filter((answer) => labelKey(answer) !== labelKey(correct))];
    // Écrire prend plus de temps que cliquer : charge de réponse 1,8 (QRU ≈ 1,1).
    return formCard(card, form, { input: undefined, ...writtenAnswer(card, answers), formLoad: 1.8 });
  }
  if (form === 'envers') return reverseForm(card);
  if (form === 'curseur') {
    const field = quantityField(card);
    if (!field) return null;
    const next = formCard(card, form, { input: { mode: 'range', fields: [field] }, answers: [field.answer], formParts: [field.answer] });
    if (field.high > field.low) next.formHint = formHints.zone;
    return next;
  }
  if (form === 'vf') {
    // Trois à cinq propositions tirées des bonnes réponses et des pièges d’un QRM :
    // au moins deux vraies et une fausse, sans nombre fixe, si bien qu’aucune réponse
    // trouvée n’en fait deviner une autre.
    const right = sample(input.options.filter((option) => option.correct), 4);
    const wrong = sample(input.options.filter((option) => !option.correct), 3);
    const shownRight = randomInt(2, Math.min(4, right.length));
    const shownWrong = randomInt(1, Math.min(wrong.length, 5 - shownRight));
    const picked = shuffledCopy([...right.slice(0, shownRight), ...wrong.slice(0, shownWrong)]);
    const parts = input.options.filter((option) => option.correct).map((option) => option.label);
    return formCard(card, form, {
      opening: { ...card.opening, context: askingStem(card) },
      input: { mode: 'truefalse', statements: picked.map((option) => [option.label, option.correct]) },
      answers: [parts.join(' ; ')],
      formParts: parts,
    });
  }
  if (form === 'paire') {
    const pairs = input.pairs;
    const [left, right] = pairs[Math.floor(Math.random() * pairs.length)];
    const reverse = Math.random() < 0.5;
    const target = reverse ? left : right;
    // « Relie chaque… » demanderait un autre geste : la paire a sa propre question.
    const asked = pairNouns(card)[reverse ? 'left' : 'right'] ?? 'que lui associer';
    const context = (reverse ? right : left) + ' : ' + asked + ' ?';
    return formCard(card, form, {
      opening: { ...card.opening, context },
      input: {
        mode: 'single',
        // « pair » : l’association juste d’une mauvaise réponse, montrée à la correction.
        options: [...new Set(pairs.filter(([l, r]) => !reverse || l === left || r !== right).map(([l, r]) => (reverse ? l : r)))].map((label) => ({
          label,
          correct: label === target,
          pair: pairs.find((pair) => pair[reverse ? 0 : 1] === label).join(' → '),
        })),
      },
      answers: [target],
      formParts: [target],
      formLeak: [target],
    });
  }
  if (form === 'intrus') {
    const right = input.options.filter((option) => option.correct);
    const [odd] = sample(input.options.filter((option) => !option.correct), 1);
    return formCard(card, form, {
      opening: { ...card.opening, context: 'Cherche l’intrus · ' + askingStem(card) },
      input: {
        mode: 'single',
        options: [{ label: odd.label, correct: true }, ...sample(right, 3).map(({ label }) => ({ label, correct: false }))],
      },
      answers: [odd.label],
      formParts: [odd.label],
      formLeak: [odd.label],
      restAnswers: right.map((option) => option.label),
      restLabel: 'Bonnes réponses de la question',
    });
  }
  if (form === 'liens') {
    const picked = sample(input.pairs, Math.min(4, input.pairs.length));
    // Une partie des associations échangent leur vis-à-vis. Chaque vis-à-vis n’est
    // montré qu’une fois : le revoir ailleurs dirait que l’une des deux est fausse.
    const swapped = sample([...picked.keys()], [0, 2, 2, 3][randomInt(0, 3)]);
    const shown = picked.map(([, right], i) => {
      const at = swapped.indexOf(i);
      return at < 0 ? right : picked[swapped[(at + 1) % swapped.length]][1];
    });
    const statements = picked.map(([left, right], i) =>
      shown[i] === right ? [left + ' → ' + right, true] : [left + ' → ' + shown[i], false, undefined, left + ' → ' + right],
    );
    const parts = picked.map(([left, right]) => left + ' → ' + right);
    return formCard(card, form, {
      opening: { ...card.opening, context: linkStem(card) },
      input: { mode: 'truefalse', statements },
      answers: [parts.join(' ; ')],
      formParts: parts,
      formLeak: picked.flat(),
    });
  }
  if (form === 'colonne') {
    const counts = [0, 1].map((side) => input.items.filter(([, column]) => column === side).length);
    const sides = [0, 1].filter((side) => counts[side] >= 2);
    const side = sides.length ? sides[randomInt(0, sides.length - 1)] : 0;
    if (counts[side] < 2) return null;
    const right = input.items.filter(([, column]) => column === side).map(([label]) => label);
    return formCard(card, form, {
      opening: { ...card.opening, context: neutralStem(card) + ' · Trouve tout ce qui va dans « ' + input.columns[side] + ' »' },
      input: { mode: 'multi', options: input.items.map(([label, column]) => ({ label, correct: column === side })) },
      answers: [right.join(' ; ')],
      formParts: right,
      formLeak: right,
    });
  }
  if (form === 'rang') {
    const kept = new Set(sample(input.steps, Math.min(4, input.steps.length)));
    const steps = input.steps.filter((step) => kept.has(step));
    const last = Math.random() < 0.5;
    const target = last ? steps.at(-1) : steps[0];
    return formCard(card, form, {
      opening: { ...card.opening, context: rankStem(card, last) },
      input: { mode: 'single', options: steps.map((label) => ({ label, correct: label === target })) },
      answers: [target],
      formParts: [target],
      formLeak: [target],
      restAnswers: input.steps,
      restLabel: 'Ordre complet',
    });
  }
  if (form === 'valeur') {
    const [field] = input.fields;
    const right = formatQuantity(field.value, field);
    return formCard(card, form, {
      opening: { ...card.opening, context: askingStem(card) },
      input: {
        mode: 'single',
        options: [
          { label: right, correct: true },
          ...sample(nearbyValues(field), 3).map((value) => ({ label: formatQuantity(value, field), correct: false })),
        ],
      },
      answers: [right],
      formParts: [right],
    });
  }
  if (form === 'tri') {
    const picked = shuffledCopy(input.items).slice(0, Math.min(4, input.items.length));
    const statements = picked.map(([label, column]) => {
      const shown = Math.random() < 0.5 ? column : 1 - column;
      return [label + ' → ' + input.columns[shown], shown === column, undefined, label + ' → ' + input.columns[column]];
    });
    const parts = picked.map(([label, column]) => label + ' → ' + input.columns[column]);
    return formCard(card, form, {
      opening: { ...card.opening, context: neutralStem(card) },
      input: { mode: 'truefalse', statements },
      answers: [parts.join(' ; ')],
      formParts: parts,
      formLeak: picked.map(([label]) => label),
    });
  }
  return null;
}

// Un énoncé qui dicte le geste d’origine (« Relie chaque… », « Trie ces… »,
// « Place le seuil… ») ne va pas à une autre forme (2026-12-30, signalé par
// l’auteur) : une autre formulation de la carte, qui pose une question, le remplace.
const gestureStem =
  /(?:^|: |, |\. |\? |! |· )(?:trie|classe|range|sépare|réparti|attribue|associe|relie|rattache|place|mets|remet|ordonne|enchaîne|reconstitue|déroule|coche|complète|distingue|appari|oppose|départage)(?:[rsz]|tre|ssez|t)?(?!\p{L})/iu;
const wordingsOf = (card) => {
  const home = cardsById.get(card.id);
  return [card.opening.context, ...shuffledCopy([home.opening.context, ...(variantsOf(home)?.e ?? [])])];
};
const askingStem = (card, fits = () => true) =>
  wordingsOf(card).find((stem) => !gestureStem.test(stem) && fits(stem)) ?? card.opening.context;

// Énoncé d’un tri qui nomme les deux colonnes. Une reformulation tournée vers une
// seule (« quel signe trahit une embolie ? ») contredirait la forme qui demande
// l’autre ; à défaut, les deux colonnes font la question.
function neutralStem(card) {
  const stem = askingStem(card, (text) => / ou /.test(text));
  if (/ ou /.test(stem) && !gestureStem.test(stem)) return stem;
  const small = (text) => (/^\p{Lu}\p{Ll}/u.test(text) ? text[0].toLowerCase() + text.slice(1) : text);
  return card.opening.label + ' : ' + card.input.columns.map(small).join(' ou ') + ' ?';
}
// Rafale d’associations : chaque affirmation relie un élément à un autre.
function linkStem(card) {
  const { left, right } = pairNouns(card);
  const [from, to] = [left, right].map((asked) => /^quel(?:le)?s? (.+)$/u.exec(asked ?? '')?.[1]);
  if (!from || !to || / ou quel/.test(from + to)) return card.opening.label + ' : cette association est-elle juste ?';
  return from[0].toUpperCase() + from.slice(1) + ' → ' + to + ' : est-ce juste ?';
}

// Énoncé d’un ordre dont on ne demande que le premier ou le dernier élément.
// Le sujet (avant les deux-points) suffit : la suite de l’énoncé demande
// l’ordre entier (« que faire d’abord, puis ensuite ? »).
function rankStem(card, last) {
  if (typeof ednRanks !== 'undefined' && ednRanks.has(card.id)) return ednRanks.get(card.id)[last ? 1 : 0];
  const subjects = wordingsOf(card).map((stem) => stem.slice(0, Math.max(0, stem.indexOf(' : '))));
  const subject = subjects.find((text) => text && !/premier|dernier|début|fin\b|\?/i.test(text) && !gestureStem.test(text)) ?? card.opening.label;
  return subject + ' : dans cette liste, qu’est-ce qui vient en ' + (last ? 'dernier' : 'premier') + ' ?';
}

// Indices d’une forme : ceux de la carte d’origine, sauf ceux qui citeraient
// un mot plein de la nouvelle réponse (absent de l’énoncé et des pièges).
function formClues(variant) {
  if (!variant.formLeak) return variant.clues;
  const opening = variant.clues[0];
  const visible = new Set(fullWords(opening.text));
  const decoys = new Set(
    (variant.input?.options ?? []).filter((option) => !option.correct).flatMap((option) => fullWords(option.label)),
  );
  const leaks = new Set(
    variant.formLeak.flatMap(fullWords).filter((word) => !visible.has(word) && !decoys.has(word)),
  );
  if (!leaks.size) return variant.clues;
  return [opening, ...variant.clues.slice(1).filter((clue) => !fullWords(clue.text).some((word) => leaks.has(word)))];
}

// Mesure « Transfert » : réussite à la première rencontre d’une carte dont
// l’objectif a déjà été réussi sur une autre carte, comparée à la réussite
// d’une carte déjà réussie qui revient telle quelle, et sous une autre forme.
// Un écart important = le joueur reconnaît les cartes plus qu’il ne sait.
let transferCache = { size: -1, stats: null };
function transferStats() {
  const attempts = sessionAttempts();
  if (transferCache.size === attempts.length) return transferCache.stats;
  const tally = () => ({ n: 0, ok: 0 });
  const stats = { fresh: tally(), same: tally(), other: tally(), forms: {} };
  const lastOutcome = new Map();
  const worked = new Set();
  for (const attempt of attempts) {
    const card = cardsById.get(attempt.card);
    if (!card || attempt.outcome === 'ungraded') continue;
    const ok = attempt.outcome === 'correct';
    const before = lastOutcome.get(attempt.card);
    let bucket = null;
    if (attempt.form) {
      // Autre forme après une erreur : hors mesure, comme la carte telle quelle.
      if (before === 'correct') bucket = stats.other;
      stats.forms[attempt.form] ??= tally();
      stats.forms[attempt.form].n++;
      stats.forms[attempt.form].ok += Number(ok);
    } else if (before === undefined) {
      // Variante posée après une erreur : rencontre biaisée, laissée de côté.
      if (worked.has(card.objective) && !attempt.standIn) bucket = stats.fresh;
    } else if (before === 'correct') bucket = stats.same;
    if (bucket) {
      bucket.n++;
      bucket.ok += Number(ok);
    }
    lastOutcome.set(attempt.card, attempt.outcome);
    if (ok) worked.add(card.objective);
  }
  transferCache = { size: attempts.length, stats };
  return stats;
}
const transferRate = ({ n, ok }) => (n ? ok / n : null);
// Écart de transfert (points de réussite perdus sur les questions nouvelles),
// connu dès 20 réponses dans chaque groupe.
function transferGap(stats = transferStats()) {
  if (stats.fresh.n < 20 || stats.same.n < 20) return null;
  return transferRate(stats.same) - transferRate(stats.fresh);
}
// Part des révisions posées sous une autre forme : la moitié par défaut,
// davantage quand le joueur réussit nettement mieux les cartes déjà vues que
// les nouvelles (régularisation plus forte), jamais plus de 70 %.
const FORM_SHARE = 0.5;
function formShare() {
  const gap = transferGap();
  return gap === null ? FORM_SHARE : Math.max(0.4, Math.min(0.7, 0.4 + 2 * gap));
}

// Appelé au début de chaque manche hors combo : la carte déjà réussie revient
// souvent sous une autre forme. Après une erreur, le changement est plus rare et
// jamais par écrit : la notion n’est pas encore acquise, mais relire la même
// question une minute plus tard apprendrait surtout à la reconnaître.
const MISSED_FORM_SHARE = 0.35;
const SLIDER_SHARE = 0.7;
// Seule la question à l’envers peut servir de première rencontre.
const FIRST_REVERSE_SHARE = 0.5;
function reviewForm(card) {
  if (focusPlan && focusPlan.mode === 'errors') return card;
  const record = historyIndex().get(card.id);
  const missed = record && record.last.outcome !== 'correct';
  const forms = formsFor(card, record).filter(([form]) => form === 'curseur' || (record ? !(missed && form === 'rappel') : form === 'envers'));
  if (!forms.length) return card;
  // Un chiffre se règle au curseur le plus souvent, dès la première rencontre.
  const share = forms[0][0] === 'curseur' ? SLIDER_SHARE : !record ? FIRST_REVERSE_SHARE : missed ? MISSED_FORM_SHARE : formShare();
  if (Math.random() >= share) return card;
  const [form] = weightedPick(forms, ([, weight]) => weight);
  return buildForm(card, form) ?? card;
}
