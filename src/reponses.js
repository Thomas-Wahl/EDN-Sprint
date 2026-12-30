'use strict';

// Chaque modalité expose le même contrat à la boucle de jeu : check pour valider, fill pour la démo et focus pour le clavier.

// Accorde une unité en toutes lettres au singulier : « 1 paire », « 1 semaine ».
const unitFor = (value, unit) =>
  Math.abs(value) < 2 && /^\p{L}+s$/u.test(unit) && !/(mois|fois|pas)$/.test(unit) ? unit.slice(0, -1) : unit;
function formatQuantity(value, field) {
  // Curseur à crans nommés (chiffres.js) : la valeur est le rang du cran.
  if (field.crans) return field.crans[value];
  if (field.display !== 'duration' || value < 60)
    return (
      value.toLocaleString('fr-FR', { maximumFractionDigits: 6 }) +
      (field.unit ? ' ' + unitFor(value, field.unit) : '')
    );
  const hours = Math.floor(value / 60);
  const minutes = value % 60;
  return hours + ' h' + (minutes ? ' ' + String(minutes).padStart(2, '0') : '');
}

// Chaque modalité note la réponse entre 0 et 1 et appelle done(fraction) une
// seule fois. Les modalités « en direct » (choix unique, choix multiples,
// vrai/faux) valident chaque clic immédiatement ; les autres passent par le
// bouton Valider (check renvoie la fraction, ou null si la saisie est incomplète).
// fill(progress) simule un joueur pour la démo, progress allant de 0 à 1.
const modeHints = {
  text: 'Écris la notion attendue',
  single: 'Une seule réponse · clique ou tape son numéro',
  multi: 'Trouve toutes les bonnes réponses · une erreur arrête la question',
  truefalse: 'Vrai ou faux (touches ← et →) · une erreur arrête la rafale',
  range: 'Règle le curseur (flèches ou −/+) puis valide',
  interval: 'Règle la borne basse puis la borne haute',
  order: 'Clique les étapes dans l’ordre · un clic retire une étape',
  match: 'Relie chaque élément à son partenaire · clique ou glisse',
  sort: 'Envoie chaque élément dans sa colonne avec les flèches',
};
// Aide progressive : chaque format a sa fonction help(all), rappelée tant que le joueur
// hésite. Chaque appel en dit un peu plus : un piège de moins, une lettre de plus, une zone
// plus étroite (Thomas, 2026-12-29). « all » vrai (notion nouvelle ou perdue) : le dernier
// pas montre la réponse ; faux (notion en cours) : l’aide s’arrête avant, il reste à choisir.
// Retour : 'hint' (un indice de plus), 'answer' (la réponse est montrée), 'same' (elle
// l’était déjà), null (plus rien à dire).
function clearLights() {
  for (const node of document.querySelectorAll('#arena .guide, #arena .dim')) node.classList.remove('guide', 'dim');
}
function light(...nodes) {
  if (nodes.every((node) => node.classList.contains('guide'))) return 'same';
  for (const lit of document.querySelectorAll('#arena .guide')) lit.classList.remove('guide');
  for (const node of nodes) node.classList.add('guide');
  return 'answer';
}
// Prochain geste : la moitié des mauvais éléments pâlit, puis le bon s’allume. Ils restent
// cliquables, car un élément faux ici sera juste plus loin.
function narrow(all, wrong, ...right) {
  if (wrong.length > 1 && !wrong.some((node) => node.classList.contains('dim'))) {
    for (const node of shuffledCopy(wrong).slice(0, Math.ceil(wrong.length / 2))) node.classList.add('dim');
    return 'hint';
  }
  return all ? light(...right) : null;
}
function showHint(text, kind = 'hint') {
  const hint = el('helpHint');
  if (text && hint.textContent === text) return 'same';
  hint.textContent = text;
  hint.hidden = !text;
  return kind;
}
// Premières lettres d’une réponse écrite, une à une, puis la moitié du nom, puis le nom. Elles
// portent sur le mot utile (« Brown-Séquard », pas « Syndrome de… ») et partent de ce qui est déjà bien écrit.
function letterHelp(card, field) {
  let name = null;
  let shown = 0;
  const useful = (answer) => {
    const plain = bareName(answer);
    const core = answerKeys(plain).at(-1);
    const start = [0, ...[...plain.matchAll(/[\s’'(]+/g)].map((gap) => gap.index + gap[0].length)].find(
      (at) => normalizeAnswer(plain.slice(at)) === core,
    );
    return plain.slice(start ?? 0);
  };
  return (all) => {
    const typed = normalizeAnswer(field.value);
    const begins = (answer) => normalizeAnswer(useful(answer)).startsWith(typed);
    if (!shown) name = (typed && card.answers.find(begins)) || card.answers[0];
    const letters = [...useful(name)];
    const half = Math.ceil(letters.length / 2);
    const known = Math.max(shown, typed && begins(name) ? typed.length : 0);
    const steps = all ? [1, 2, 3, half, letters.length].sort((a, b) => a - b) : [1, 2, 3].filter((n) => n < half);
    shown = steps.find((n) => n > known) ?? (all ? letters.length : 0);
    if (!shown) return ((shown = known), null);
    if (shown >= letters.length) return showHint('Réponse · ' + name, 'answer');
    // Jamais d’arrêt sur une espace ou un tiret.
    while (/[\s’'-]/.test(letters[shown - 1])) shown++;
    letters[0] = letters[0].toLocaleUpperCase('fr');
    return showHint('Début · ' + letters.slice(0, shown).join('') + '…');
  };
}
// Zones de recherche emboîtées sur une échelle : la moitié, puis le quart, puis le huitième
// si elles gardent au moins trois valeurs. Placées au hasard autour de la réponse.
function searchZones(field, low, high) {
  const at = (value) => Math.round((value - field.min) / field.step);
  const count = at(field.max);
  let from = 0;
  let to = count;
  const zones = [];
  for (const part of [2, 4, 8]) {
    const size = Math.max(at(high) - at(low) + 1, Math.round(count / part));
    if (size < 2 || size >= to - from) continue;
    const first = Math.max(from, at(high) - size);
    const last = Math.min(to - size, at(low));
    from = first + Math.floor(Math.random() * (last - first + 1));
    to = from + size;
    zones.push([from, to]);
  }
  const edge = (n) => formatQuantity(Number((field.min + n * field.step).toFixed(6)), field);
  return zones.map(([a, b]) => ({ text: 'entre ' + edge(a) + ' et ' + edge(b), from: a / count, to: b / count }));
}
// Un pas d’aide sur une ou plusieurs échelles : la zone se resserre, puis la réponse.
// Notion en cours : deux zones au plus.
function narrowScale(all, zones, bands, step, answer) {
  const last = Math.max(...zones.map((list) => list.length));
  if (step < (all ? last : Math.min(2, last))) {
    const now = zones.map((list) => list[Math.min(step, list.length - 1)]);
    bands.forEach((band, i) => band(now[i]));
    showHint('Cherche ' + (now.length > 1 ? 'dans les zones allumées' : now[0].text));
    return 'hint';
  }
  return all ? showHint('Réponse · ' + answer(), 'answer') : null;
}
// « 2 étapes sur 4 bien placées », sans dire lesquelles.
const rightCount = (good, total, noun, adjective) =>
  good
    ? good + ' ' + noun + (good > 1 ? 's' : '') + ' sur ' + total + ' ' + adjective + (good > 1 ? 's' : '')
    : 'Aucune ' + noun + ' ' + adjective;
// Bande posée sous le curseur : la zone où chercher.
function zoneBand(row) {
  const band = document.createElement('i');
  band.className = 'zone';
  band.hidden = true;
  row.append(band);
  return (zone) => {
    band.hidden = !zone;
    if (!zone) return;
    band.style.setProperty('--from', zone.from);
    band.style.setProperty('--to', zone.to);
  };
}
function prepareResponse(card, done) {
  const text = el('answer');
  const host = el('specialAnswer');
  const control = card.input;
  const mode = control?.mode ?? 'text';
  let closed = false;
  const finish = (fraction) => {
    if (closed) return;
    closed = true;
    done(Math.max(0, Math.min(1, fraction)));
  };
  text.hidden = mode !== 'text';
  text.value = '';
  host.hidden = mode === 'text';
  host.replaceChildren();
  host.dataset.mode = mode;
  el('answerHint').textContent = modeHints[mode];
  el('answerProgress').textContent = '';
  showHint('');
  const builders = {
    text: () => ({
      live: false,
      focus: text,
      check: null,
      fill: (progress) => {
        const answer = card.answers[0];
        text.value = answer.slice(0, Math.floor(answer.length * progress));
      },
      submitText(value) {
        const answer = normalizeAnswer(value);
        if (!answer) return;
        this.typed = value.trim();
        const exact = card.answers.some((candidate) => answerKeys(candidate).includes(answer));
        this.typo = exact ? null : typoMatch(answer, card);
        finish(exact || this.typo ? 1 : 0);
      },
      given() {
        return this.typed;
      },
      help: letterHelp(card, text),
    }),
    single: () => prepareChoices(host, control.options, true, finish, card.confusion?.trap),
    multi: () => prepareChoices(host, control.options, false, finish),
    truefalse: () => prepareTrueFalse(host, control.statements, finish),
    range: () => prepareRange(host, control.fields),
    interval: () => prepareInterval(host, control.field),
    order: () => prepareOrder(host, control.steps),
    match: () => prepareMatch(host, control.pairs),
    sort: () => prepareSort(host, control.columns, control.items),
  };
  const response = builders[mode]();
  response.mode = mode;
  response.finish = finish;
  el('validate').hidden = response.live;
  el('validate').textContent = mode === 'text' ? 'Valider ↵' : 'Valider';
  return response;
}
const setProgress = (textValue) => (el('answerProgress').textContent = textValue);

// Choix unique ou multiples : chaque clic est validé aussitôt. Une bonne
// réponse se verrouille ; une erreur arrête la question et dévoile la solution.
function prepareChoices(host, options, single, finish, favourite) {
  const grid = document.createElement('div');
  grid.className = 'choice-grid';
  const total = options.filter((option) => option.correct).length;
  const trapCount = options.length - total;
  let found = 0;
  let over = false;
  let missed = null;
  const cards = shuffledCopy(options).map((option) => {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'choice-card';
    button.textContent = option.label;
    if (grid.children.length < 9) button.dataset.key = String(grid.children.length + 1);
    button.onclick = () => pickChoice(button, option);
    grid.append(button);
    return { button, option };
  });
  function reveal() {
    over = true;
    for (const { button, option } of cards) {
      button.disabled = true;
      if (option.correct && button.dataset.state !== 'right') button.dataset.state = 'missed';
      // Question à l’envers : chaque description retrouve son nom.
      if (option.name) button.append(dashboardNode('small', option.name, 'choice-name'));
    }
  }
  function pickChoice(button, option) {
    if (over || button.dataset.state) return;
    if (option.correct) {
      button.dataset.state = 'right';
      button.classList.remove('guide');
      juice(button, 'right', found, total);
      if (!single) spotlight(option.label, found, total);
      found++;
      if (!single) setProgress(found + ' / ' + total);
      if (found === total) {
        reveal();
        finish(1);
      }
    } else {
      button.dataset.state = 'wrong';
      juice(button, 'wrong');
      // Ce qui a trompé le joueur : la correction l’explique (lessonFor, game.js).
      missed = { label: option.label, name: option.name, pair: option.pair, words: option.label };
      reveal();
      finish(single ? 0 : found / total);
    }
  }
  if (!single) setProgress('0 / ' + total);
  host.append(grid);
  return {
    live: true,
    focus: cards[0].button,
    check: null,
    missed: () => missed,
    faults: () => cards.filter(({ button }) => button.dataset.state === 'missed').map(({ option }) => option.label),
    // Temps écoulé ou question passée : les bonnes réponses non trouvées
    // apparaissent en pointillé, comme après une erreur.
    reveal: () => over || reveal(),
    help(all) {
      if (over) return null;
      const open = cards.filter(({ button }) => !button.dataset.state);
      const rights = open.filter(({ option }) => option.correct).map(({ button }) => button);
      // Les pièges s’éteignent un à un. Celui que le joueur confond d’habitude part le dernier.
      const traps = shuffledCopy(open.filter(({ option }) => !option.correct)).sort(
        (a, b) => Number(a.option.label === favourite) - Number(b.option.label === favourite),
      );
      // Notion en cours : la moitié des pièges reste, et toujours au moins un.
      const kept = all ? 0 : Math.max(1, Math.floor(trapCount / 2));
      const out = traps.slice(0, Math.min(Math.ceil(trapCount / 3), traps.length - kept));
      for (const { button } of out) {
        button.disabled = true;
        button.dataset.state = 'off';
      }
      if (all && out.length === traps.length) return light(...rights);
      return out.length ? 'hint' : null;
    },
    fill: (progress) => {
      const right = cards.filter(({ option }) => option.correct);
      const target = Math.ceil(right.length * progress);
      right.slice(0, target).forEach(({ button, option }) => pickChoice(button, option));
    },
  };
}

// Rafale vrai / faux : chaque réponse est corrigée aussitôt ; une erreur arrête la rafale.
// Entre deux affirmations, la carte sort puis la suivante entre : la coupure est nette
// et aucun bouton ne garde l’état de la réponse précédente.
function prepareTrueFalse(host, source, finish) {
  // Une affirmation peut avoir sa version de vérité opposée : chacune est tirée
  // au sort à chaque passage, si bien que le nombre de vrais varie aussi.
  // « fact » est la version juste, montrée à côté de l’erreur : l’affirmation
  // elle-même, sa version opposée, ou celle que fournit une autre forme (formes.js).
  const statements = source.map(([text, truth, inverse, fact]) => {
    const flipped = inverse && Math.random() < 0.5;
    return {
      text: flipped ? inverse : text,
      truth: flipped ? !truth : truth,
      fact: truth ? text : (inverse ?? fact ?? null),
      source: text,
    };
  });
  const box = document.createElement('div');
  box.className = 'truefalse';
  const statement = document.createElement('p');
  const row = document.createElement('div');
  row.className = 'tf-buttons';
  const order = shuffledCopy([...statements.keys()]);
  let index = 0;
  let over = false;
  let turning = false;
  // Premier indice : le nombre d’affirmations vraies dans la rafale.
  let counted = false;
  const truths = statements.filter(({ truth }) => truth).length;
  const truthsText = () => (truths ? truths + ' vraie' + (truths > 1 ? 's' : '') + ' en tout' : 'aucune vraie');
  const buttons = [true, false].map((value) => {
    const button = document.createElement('button');
    button.type = 'button';
    button.textContent = value ? '← Vrai' : 'Faux →';
    button.title = value ? 'Vrai (← ou V)' : 'Faux (→ ou N)';
    button.className = value ? 'tf-true' : 'tf-false';
    button.onclick = () => !turning && answer(value);
    return button;
  });
  row.append(...buttons);
  // Une pastille par affirmation : la rafale se lit d’un coup d’œil.
  const trail = document.createElement('ol');
  trail.className = 'tf-trail';
  const pips = order.map(() => {
    const pip = document.createElement('li');
    trail.append(pip);
    return pip;
  });
  box.tabIndex = -1;
  box.append(trail, statement, row);
  function show() {
    statement.textContent = statements[order[index]].text;
    pips.forEach((pip, i) => (pip.dataset.current = String(i === index)));
    setProgress(index + 1 + ' / ' + order.length + (counted ? ' · ' + truthsText() : ''));
  }
  function settleButtons() {
    for (const button of buttons) {
      button.classList.remove('juice-tf-right', 'juice-wrong', 'guide');
      button.blur();
    }
  }
  // Correction en place : le verdict, la version juste si l’affirmation était
  // fausse, puis ce qu’enseignaient les affirmations pas encore vues.
  let missed = null;
  function correct(state) {
    const current = statements[order[index]];
    buttons.forEach((button) => (button.disabled = true));
    row.hidden = true;
    statement.textContent = (current.truth ? 'Vrai · ' : 'Faux · ') + current.text;
    statement.dataset.state = state;
    statement.dataset.truth = String(current.truth);
    const fact = current.truth ? null : current.fact;
    if (fact) statement.after(dashboardNode('p', fact, 'tf-fact'));
    const rest = order.slice(index + 1).map((i) => statements[i]);
    if (rest.length && rest.every((other) => source.some(([text, , inverse]) => text === other.source && inverse))) {
      const list = dashboardNode('ul', undefined, 'tf-rest');
      list.append(...rest.map((other) => dashboardNode('li', other.fact)));
      box.append(dashboardNode('small', 'À savoir aussi', 'tf-rest-title'), list);
    }
    missed = {
      label: current.truth ? null : current.text,
      fact: current.fact,
      source: current.source,
      words: current.text + ' ' + (current.fact ?? ''),
    };
  }
  function answer(value) {
    if (over) return;
    const { truth } = statements[order[index]];
    const ok = value === truth;
    pips[index].dataset.state = ok ? 'right' : 'wrong';
    pips[index].textContent = truth ? 'V' : 'F';
    juice(ok ? buttons[value ? 0 : 1] : statement, ok ? 'tf-right' : 'wrong', index, order.length);
    if (!ok) {
      over = true;
      correct('wrong');
      finish(index / order.length);
      return;
    }
    index++;
    if (index === order.length) {
      over = true;
      buttons.forEach((button) => (button.disabled = true));
      statement.textContent = 'Rafale complète !';
      pips.forEach((pip) => (pip.dataset.current = 'false'));
      setProgress(order.length + ' / ' + order.length);
      finish(1);
      return;
    }
    // Transition : la carte sort à gauche, la suivante arrive de la droite.
    turning = true;
    statement.classList.remove('tf-in');
    statement.classList.add('tf-out');
    setTimeout(() => {
      settleButtons();
      turning = false;
      if (over) return;
      show();
      statement.classList.remove('tf-out');
      void statement.offsetWidth;
      statement.classList.add('tf-in');
    }, 190);
  }
  show();
  host.append(box);
  return {
    live: true,
    focus: box,
    check: null,
    missed: () => missed,
    faults: () => (missed?.fact ? [missed.fact] : []),
    help(all) {
      if (over || turning) return null;
      const rest = order.slice(index).map((i) => statements[i].truth);
      // Le nombre de vraies ne doit pas suffire à répondre à la place du joueur.
      if (!counted && rest.includes(true) && rest.includes(false)) {
        counted = true;
        show();
        return 'hint';
      }
      return all ? light(buttons[rest[0] ? 0 : 1]) : null;
    },
    // Le temps de lire l’affirmation avant l’indice suivant.
    pace: () => 1400 + 260 * wordsIn([statement.textContent]),
    // Temps écoulé ou rafale passée : l’affirmation en cours est corrigée et
    // les boutons se figent, comme après une erreur.
    reveal() {
      if (over) return;
      over = true;
      const { truth } = statements[order[index]];
      settleButtons();
      statement.classList.remove('tf-out');
      correct('missed');
      pips[index].dataset.state = 'missed';
      pips[index].textContent = truth ? 'V' : 'F';
    },
    fill: (progress) => {
      const target = Math.ceil(order.length * progress);
      while (!over && index < target) answer(statements[order[index]].truth);
    },
  };
}

function prepareRange(host, fields) {
  const bands = [];
  const sliders = fields.map((field, index) => {
    const label = document.createElement('label');
    const caption = document.createElement('span');
    const value = document.createElement('output');
    const slider = document.createElement('input');
    const scale = document.createElement('small');
    slider.type = 'range';
    slider.id = 'quantity-' + index;
    slider.min = field.min;
    slider.max = field.max;
    slider.step = field.step;
    slider.value = field.min;
    caption.textContent = field.label;
    slider.setAttribute('aria-label', field.label);
    value.setAttribute('for', slider.id);
    scale.textContent = formatQuantity(field.min, field) + ' – ' + formatQuantity(field.max, field);
    slider.oninput = () => {
      const formatted = formatQuantity(Number(slider.value), field);
      value.textContent = formatted;
      slider.setAttribute('aria-valuetext', formatted);
    };
    slider.onkeydown = (event) => {
      if (event.key !== 'Enter') return;
      event.preventDefault();
      el('response').requestSubmit();
    };
    slider.oninput();
    label.className = 'quantity';
    // Boutons −/+ : un cran à la fois, pour les curseurs fins (pH, glycémie…).
    const row = document.createElement('span');
    row.className = 'quantity-row';
    const nudge = (sign) => {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'nudge';
      button.textContent = sign > 0 ? '+' : '−';
      button.setAttribute('aria-label', (sign > 0 ? 'Augmenter ' : 'Diminuer ') + field.label);
      button.onclick = () => {
        sign > 0 ? slider.stepUp() : slider.stepDown();
        slider.oninput();
        juice(button, 'select');
      };
      return button;
    };
    row.append(nudge(-1), slider, nudge(1));
    label.append(caption, value, row, scale);
    host.append(label);
    bands.push(zoneBand(row));
    return slider;
  });
  const zones = fields.map((field) => searchZones(field, field.low ?? field.value, field.high ?? field.value));
  let narrowed = 0;
  return {
    live: false,
    given: () => sliders.map((slider, i) => formatQuantity(Number(slider.value), fields[i])).join(' · '),
    focus: sliders[0],
    help: (all) => narrowScale(all, zones, bands, narrowed++, () =>
      fields.map((field) => field.answer ?? formatQuantity(field.value, field)).join(' · ')),
    pace: () => 2800,
    check: () =>
      sliders.filter((slider, i) => {
        // Fourchette ou ordre de grandeur : plusieurs crans sont justes (chiffres.js).
        const { value, step, low = value, high = value } = fields[i];
        return Number(slider.value) > low - step / 1000 && Number(slider.value) < high + step / 1000;
      }).length / sliders.length,
    fill: (progress) =>
      sliders.forEach((slider, i) => {
        const field = fields[i];
        const phase = Math.max(0, Math.min(1, progress * sliders.length - i));
        slider.value =
          field.min +
          field.step * Math.floor(Math.round((field.value - field.min) / field.step) * phase);
        slider.oninput();
      }),
  };
}

// Ordre : chaque clic envoie l’étape dans la prochaine case numérotée de la
// frise ; un clic sur une étape placée la retire. Score : étapes bien placées.
function prepareOrder(host, steps) {
  const box = document.createElement('div');
  box.className = 'order-board';
  const track = document.createElement('div');
  track.className = 'order-track';
  const pool = document.createElement('div');
  pool.className = 'choice-grid order-pool';
  box.append(track, pool);
  const chosen = [];
  const slots = steps.map(() => {
    const slot = document.createElement('span');
    track.append(slot);
    return slot;
  });
  const buttons = shuffledCopy([...steps.keys()]).map((index, i) => {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'choice-card order-step';
    button.textContent = steps[index];
    if (i < 9) button.dataset.key = String(i + 1);
    button.onclick = () => {
      const position = chosen.indexOf(index);
      if (position < 0) chosen.push(index);
      else chosen.splice(position, 1);
      juice(button, 'select', chosen.length);
      refresh();
    };
    pool.append(button);
    return { button, index };
  });
  let counted = false;
  function refresh() {
    clearLights();
    showHint('');
    counted = false;
    for (const { button, index } of buttons) {
      const position = chosen.indexOf(index);
      button.dataset.rank = position < 0 ? '' : String(position + 1);
      button.setAttribute('aria-pressed', String(position >= 0));
    }
    slots.forEach((slot, position) => {
      slot.dataset.filled = String(position < chosen.length);
      slot.title = position < chosen.length ? steps[chosen[position]] : '';
    });
    setProgress(chosen.length + ' / ' + steps.length);
  }
  refresh();
  host.append(box);
  return {
    live: false,
    focus: buttons[0].button,
    help(all) {
      // Combien d’étapes sont bien placées, puis les mauvaises reviennent, puis la suivante se précise.
      const wrong = chosen.findIndex((index, position) => index !== position);
      if (wrong >= 0 && !counted) {
        counted = true;
        const good = chosen.filter((index, position) => index === position).length;
        return showHint(rightCount(good, chosen.length, 'étape', 'bien placée'));
      }
      if (wrong >= 0) {
        chosen.splice(wrong);
        refresh();
        return 'hint';
      }
      if (chosen.length === steps.length) return light(el('validate'));
      const free = buttons.filter(({ index }) => !chosen.includes(index));
      return narrow(
        all,
        free.filter(({ index }) => index !== chosen.length).map(({ button }) => button),
        free.find(({ index }) => index === chosen.length).button,
      );
    },
    check: () =>
      chosen.length === steps.length
        ? chosen.filter((index, position) => index === position).length / steps.length
        : null,
    reveal() {
      // Étape jamais placée : pas de rang « 0 », seulement sa bonne place.
      for (const { button, index } of buttons) {
        const position = chosen.indexOf(index);
        button.disabled = true;
        button.dataset.verdict = position === index ? 'right' : position < 0 ? 'missed' : 'wrong';
        button.dataset.rank =
          position === index ? String(index + 1) : (position < 0 ? '' : position + 1 + ' ') + '→ ' + (index + 1);
      }
    },
    fill: (progress) => {
      chosen.splice(0, chosen.length, ...steps.slice(0, Math.floor(steps.length * progress)).keys());
      refresh();
    },
  };
}

// Appariement : deux colonnes d’étiquettes à relier. Un clic (ou un glisser)
// sur une étiquette puis sur une étiquette de l’autre colonne trace le lien ;
// chaque paire prend sa couleur. Un clic sur une étiquette reliée la libère.
const linkHues = [190, 330, 45, 140, 270, 15, 95, 220];
function prepareMatch(host, pairs) {
  const box = document.createElement('div');
  box.className = 'linker';
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  svg.classList.add('linker-wires');
  svg.setAttribute('aria-hidden', 'true');
  // Étiré sans proportion : la copie de correction, un peu plus petite, reste alignée.
  svg.setAttribute('preserveAspectRatio', 'none');
  const columns = [document.createElement('div'), document.createElement('div')];
  columns.forEach((column, side) => (column.className = 'linker-col ' + (side ? 'right' : 'left')));
  box.append(svg, ...columns);
  const make = (label, side) => {
    const node = document.createElement('button');
    node.type = 'button';
    node.className = 'linker-node';
    node.textContent = label;
    const chip = { node, label, side, link: null };
    node.onpointerdown = (event) => grab(chip, event);
    // Un clic clavier (Entrée, Espace) n’a pas de pointeur : detail vaut 0.
    node.onclick = (event) => {
      if (event.detail === 0) tap(chip);
    };
    columns[side].append(node);
    return chip;
  };
  const lefts = shuffledCopy(pairs).map(([left, right]) => Object.assign(make(left, 0), { right }));
  const rights = shuffledCopy(pairs.map(([, right]) => right)).map((right) => make(right, 1));
  const all = [...lefts, ...rights];
  let selected = null;
  let drag = null;
  let solved = false;
  function connect(a, b) {
    const [left, right] = a.side ? [b, a] : [a, b];
    if (left.link) left.link.link = null;
    if (right.link) right.link.link = null;
    left.link = right;
    right.link = left;
    juice(right.node, 'select', lefts.filter((chip) => chip.link).length);
  }
  function tap(chip) {
    if (solved) return;
    if (selected && selected !== chip && selected.side !== chip.side) {
      connect(selected, chip);
      selected = null;
    } else if (selected === chip) {
      selected = null;
    } else if (chip.link && !selected) {
      chip.link.link = null;
      chip.link = null;
      selected = chip;
      sfx('select');
    } else {
      selected = chip;
      sfx('select');
    }
    refresh();
  }
  function grab(chip, event) {
    if (solved || event.button > 0) return;
    event.preventDefault();
    const start = { x: event.clientX, y: event.clientY };
    drag = { chip, x: event.clientX, y: event.clientY, moved: false };
    const move = (e) => {
      drag.x = e.clientX;
      drag.y = e.clientY;
      if (Math.hypot(e.clientX - start.x, e.clientY - start.y) > 8) drag.moved = true;
      draw();
    };
    const up = (e) => {
      window.removeEventListener('pointermove', move);
      window.removeEventListener('pointerup', up);
      const moved = drag.moved;
      drag = null;
      if (!moved) return tap(chip);
      const target = document.elementFromPoint(e.clientX, e.clientY)?.closest('.linker-node');
      const other = all.find((candidate) => candidate.node === target);
      if (other && other.side !== chip.side) {
        selected = null;
        connect(chip, other);
      }
      refresh();
    };
    window.addEventListener('pointermove', move);
    window.addEventListener('pointerup', up);
  }
  // Le panneau est masqué au moment de la correction : on garde alors les
  // dernières positions mesurées pour tracer les liens corrigés.
  function anchor(chip) {
    const frame = box.getBoundingClientRect();
    if (!frame.width) return chip.anchor ?? { x: 0, y: 0 };
    const rect = chip.node.getBoundingClientRect();
    chip.anchor = { x: (chip.side ? rect.left : rect.right) - frame.left, y: rect.top + rect.height / 2 - frame.top };
    return chip.anchor;
  }
  function wire(a, b, className, hue, target = svg) {
    const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
    const bend = Math.max(24, Math.abs(b.x - a.x) / 2);
    const direction = b.x >= a.x ? 1 : -1;
    path.setAttribute('d', `M${a.x},${a.y} C${a.x + bend * direction},${a.y} ${b.x - bend * direction},${b.y} ${b.x},${b.y}`);
    path.setAttribute('class', className);
    path.setAttribute('vector-effect', 'non-scaling-stroke');
    if (hue !== undefined) path.style.setProperty('--hue', hue);
    target.append(path);
  }
  // Liens posés et, à la correction, liens manquants (étiquette gauche fausse
  // ou jamais reliée → sa bonne partenaire, en pointillé).
  function wires(at, target) {
    for (const chip of lefts) {
      if (chip.link) wire(at(chip), at(chip.link), 'wire' + (chip.state ? ' ' + chip.state : ''), chip.hue, target);
      if (solved && chip.state === 'wrong') {
        const good = rights.find((right) => right.label === chip.right);
        wire(at(chip), at(good), 'wire missed', undefined, target);
      }
    }
  }
  function draw() {
    svg.replaceChildren();
    if (!box.isConnected) return observer.disconnect();
    const frame = box.getBoundingClientRect();
    if (frame.width) svg.setAttribute('viewBox', `0 0 ${frame.width} ${frame.height}`);
    wires(anchor, svg);
    if (drag?.moved) {
      wire(anchor(drag.chip), { x: drag.x - frame.left, y: drag.y - frame.top }, 'wire pending');
    }
  }
  // La copie corrigée n’a pas la même mise en page que le panneau de réponse
  // (colonne plus étroite, étiquettes repliées) : ses liens sont retracés
  // d’après ses propres étiquettes, et suivent ses changements de taille.
  function decorate(copy) {
    const nodes = copy.querySelectorAll('.linker-node');
    const target = copy.querySelector('.linker-wires');
    if (!target || nodes.length !== all.length) return;
    const paint = () => {
      if (!copy.isConnected) return watcher.disconnect();
      const frame = copy.getBoundingClientRect();
      if (!frame.width) return;
      target.replaceChildren();
      target.setAttribute('viewBox', `0 0 ${frame.width} ${frame.height}`);
      wires((chip) => {
        const rect = nodes[all.indexOf(chip)].getBoundingClientRect();
        return { x: (chip.side ? rect.left : rect.right) - frame.left, y: rect.top + rect.height / 2 - frame.top };
      }, target);
    };
    const watcher = new ResizeObserver(paint);
    watcher.observe(copy);
    paint();
  }
  let counted = false;
  function refresh() {
    clearLights();
    showHint('');
    counted = false;
    let hueIndex = 0;
    for (const chip of lefts) {
      chip.hue = chip.link ? linkHues[hueIndex++ % linkHues.length] : undefined;
      if (chip.link) chip.link.hue = chip.hue;
    }
    for (const chip of all) {
      chip.node.dataset.linked = String(Boolean(chip.link));
      chip.node.setAttribute('aria-pressed', String(chip === selected));
      if (chip.link) chip.node.style.setProperty('--hue', chip.hue);
      else chip.node.style.removeProperty('--hue');
      chip.node.setAttribute(
        'aria-label',
        chip.label + (chip.link ? ' · relié à ' + chip.link.label : ''),
      );
    }
    box.dataset.selecting = String(Boolean(selected));
    box.dataset.side = selected ? String(selected.side) : '';
    setProgress(lefts.filter((chip) => chip.link).length + ' / ' + lefts.length);
    draw();
  }
  const observer = new ResizeObserver(() => draw());
  observer.observe(box);
  host.append(box);
  requestAnimationFrame(refresh);
  return {
    live: false,
    focus: lefts[0].node,
    help(all) {
      if (drag) return null;
      // Combien de paires sont justes, puis les liens faux se défont, puis une paire se précise.
      const linked = lefts.filter((chip) => chip.link);
      const wrong = linked.filter((chip) => chip.link.label !== chip.right);
      if (wrong.length && !counted) {
        counted = true;
        return showHint(rightCount(linked.length - wrong.length, linked.length, 'paire', 'juste'));
      }
      if (wrong.length) {
        for (const chip of wrong) {
          chip.link.link = null;
          chip.link = null;
        }
        refresh();
        return 'hint';
      }
      const chip = (selected && !selected.side && !selected.link && selected) || lefts.find(({ link }) => !link);
      if (!chip) return light(el('validate'));
      const free = rights.filter(({ link }) => !link);
      const good = free.find((right) => right.label === chip.right);
      const shown = narrow(
        all,
        free.filter(({ label }) => label !== chip.right).map(({ node }) => node),
        chip.node,
        good.node,
      );
      // L’étiquette de gauche dont on parle.
      if (shown === 'hint') chip.node.classList.add('guide');
      return shown;
    },
    check: () =>
      lefts.every((chip) => chip.link)
        ? lefts.filter((chip) => chip.link.label === chip.right).length / lefts.length
        : null,
    faults: () => lefts.filter((chip) => chip.state === 'wrong').map((chip) => chip.label + ' → ' + chip.right),
    decorate,
    reveal() {
      solved = true;
      selected = null;
      for (const chip of lefts) {
        chip.state = chip.link?.label === chip.right ? 'right' : 'wrong';
        chip.node.dataset.state = chip.state;
        if (chip.link) chip.link.node.dataset.state = chip.state;
      }
      for (const chip of all) chip.node.disabled = true;
      refresh();
    },
    fill: (progress) => {
      lefts.forEach((chip, i) => {
        if (i < Math.round(lefts.length * progress)) {
          const good = rights.find((right) => right.label === chip.right);
          if (chip.link !== good) connect(chip, good);
        } else if (chip.link) {
          chip.link.link = null;
          chip.link = null;
        }
      });
      refresh();
    },
  };
}

// Tri : les éléments attendent au centre ; la flèche gauche ou droite les
// envoie dans la colonne correspondante, un clic les ramène au centre.
function prepareSort(host, columns, items) {
  const box = document.createElement('div');
  box.className = 'sorter';
  const bins = columns.map((title, side) => {
    const bin = document.createElement('div');
    bin.className = 'sorter-bin ' + (side ? 'right' : 'left');
    const head = document.createElement('strong');
    head.textContent = title;
    const list = document.createElement('div');
    list.className = 'sorter-list';
    bin.append(head, list);
    return { bin, list };
  });
  const pool = document.createElement('div');
  pool.className = 'sorter-pool';
  box.append(bins[0].bin, pool, bins[1].bin);
  const rows = shuffledCopy(items).map(([label, column]) => {
    const chip = document.createElement('div');
    chip.className = 'sorter-chip';
    const name = document.createElement('button');
    name.type = 'button';
    name.className = 'sorter-name';
    name.textContent = label;
    const arrows = columns.map((title, side) => {
      const arrow = document.createElement('button');
      arrow.type = 'button';
      arrow.className = 'sorter-arrow ' + (side ? 'right' : 'left');
      arrow.textContent = side ? '▶' : '◀';
      arrow.setAttribute('aria-label', label + ' → ' + title);
      arrow.onclick = () => place(state, side);
      return arrow;
    });
    chip.append(arrows[0], name, arrows[1]);
    const state = { label, column, chosen: null, chip, name, arrows };
    name.onclick = () => {
      if (state.chosen !== null) place(state, null);
    };
    pool.append(chip);
    return state;
  });
  function place(state, side) {
    if (box.dataset.solved) return;
    state.chosen = side;
    (side === null ? pool : bins[side].list).append(state.chip);
    juice(state.chip, 'select', side ?? 0);
    refresh();
  }
  let counted = 0;
  function refresh() {
    clearLights();
    for (const row of rows) row.chip.dataset.side = row.chosen === null ? '' : String(row.chosen);
    box.dataset.empty = String(rows.every((row) => row.chosen !== null));
    setProgress(rows.filter((row) => row.chosen !== null).length + ' / ' + rows.length);
  }
  refresh();
  host.append(box);
  return {
    live: false,
    focus: rows[0].arrows[0],
    help(all) {
      // Combien d’éléments par colonne, puis les mal rangés reviennent, puis la bonne flèche s’allume.
      if (!counted++) {
        const left = rows.filter(({ column }) => column === 0).length;
        return showHint(left + ' à gauche · ' + (rows.length - left) + ' à droite');
      }
      const wrong = rows.filter((row) => row.chosen !== null && row.chosen !== row.column);
      if (wrong.length) {
        for (const row of wrong) place(row, null);
        return 'hint';
      }
      const row = rows.find(({ chosen }) => chosen === null);
      if (!row) return light(el('validate'));
      return all ? light(row.arrows[row.column]) : null;
    },
    check: () =>
      rows.every((row) => row.chosen !== null)
        ? rows.filter((row) => row.chosen === row.column).length / rows.length
        : null,
    faults: () => rows.filter((row) => row.chosen !== row.column).map((row) => row.label + ' → ' + columns[row.column]),
    reveal() {
      box.dataset.solved = 'true';
      // Un élément resté au centre rejoint sa bonne colonne, en pointillé (comme une
      // bonne réponse manquée). Un élément mal rangé reste en rouge, barré, là où il a
      // été mis, et sa bonne place apparaît de même en pointillé dans l’autre colonne.
      for (const row of rows) {
        row.chip.dataset.state = row.chosen === row.column ? 'right' : row.chosen === null ? 'missed' : 'wrong';
        [...row.arrows, row.name].forEach((button) => (button.disabled = true));
        if (row.chosen === null) bins[row.column].list.append(row.chip);
        else if (row.chosen !== row.column) {
          const place = row.chip.cloneNode(true);
          place.dataset.state = 'missed';
          bins[row.column].list.append(place);
        }
      }
      box.dataset.empty = 'true';
    },
    fill: (progress) => {
      rows.forEach((row, i) => {
        const side = i < Math.round(rows.length * progress) ? row.column : null;
        if (row.chosen !== side) {
          row.chosen = side;
          (side === null ? pool : bins[side].list).append(row.chip);
        }
      });
      refresh();
    },
  };
}

// Intervalle : deux curseurs fixent les bornes ; une borne juste vaut la moitié.
function prepareInterval(host, field) {
  const wrapper = document.createElement('div');
  wrapper.className = 'quantity interval';
  const caption = document.createElement('span');
  const value = document.createElement('output');
  caption.textContent = field.label;
  const make = (name, start) => {
    const label = document.createElement('label');
    const title = document.createElement('small');
    title.textContent = name;
    const slider = document.createElement('input');
    slider.type = 'range';
    slider.min = field.min;
    slider.max = field.max;
    slider.step = field.step;
    slider.value = start;
    slider.setAttribute('aria-label', field.label + ' · ' + name);
    slider.oninput = update;
    label.append(title, slider);
    return { label, slider, band: zoneBand(label) };
  };
  const low = make('Borne basse', field.min);
  const high = make('Borne haute', field.max);
  function update() {
    if (Number(low.slider.value) > Number(high.slider.value))
      [low.slider.value, high.slider.value] = [high.slider.value, low.slider.value];
    value.textContent =
      formatQuantity(Number(low.slider.value), field) + ' – ' + formatQuantity(Number(high.slider.value), field);
  }
  wrapper.append(caption, value, low.label, high.label);
  update();
  host.append(wrapper);
  const zones = [field.low, field.high].map((value) => searchZones(field, value, value));
  let narrowed = 0;
  const near = (slider, target) => Math.abs(Number(slider.value) - target) < field.step / 1000;
  return {
    live: false,
    given: () => value.textContent,
    focus: low.slider,
    help: (all) => narrowScale(all, zones, [low.band, high.band], narrowed++,
      () => formatQuantity(field.low, field) + ' – ' + formatQuantity(field.high, field)),
    pace: () => 3400,
    check: () => (Number(near(low.slider, field.low)) + Number(near(high.slider, field.high))) / 2,
    fill: (progress) => {
      const steps = (target, from) => from + Math.round(((target - from) / field.step) * progress) * field.step;
      low.slider.value = steps(field.low, field.min);
      high.slider.value = steps(field.high, field.max);
      update();
    },
  };
}

function shuffledCopy(list) {
  const copy = [...list];
  for (let i = copy.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

// Le mot-clé seul suffit : « Brown-Séquard » valide « Syndrome de Brown-Séquard »,
// « temps immortel » valide « Biais de temps immortel ». La correction garde le terme complet.
const genericHeads =
  /^(syndrome|maladie|intoxication|biais|trouble|signe|nomogramme|demence|faux panaris|score|criteres?|test|formule|echelle|classification|sequence|phenomene|loi)( (de la|de l|des|du|de|d|aux|au|a la|a l|a))? (?=\S)/;
function answerKeys(candidate) {
  const full = normalizeAnswer(candidate);
  const keys = [full];
  const core = full.replace(genericHeads, '');
  if (core !== full && core.length >= 3) keys.push(core);
  return keys;
}

// Tolérance aux fautes de frappe : une lettre d’écart à partir de 6 caractères,
// deux à partir de 14. Jamais sur les chiffres (L1-L2, CHA2DS2), ni entre hypo et
// hyper, ni quand la saisie est elle-même une autre réponse connue de la banque.
function editDistance(a, b, limit) {
  if (Math.abs(a.length - b.length) > limit) return limit + 1;
  let before = null;
  let previous = [...Array(b.length + 1).keys()];
  for (let i = 1; i <= a.length; i++) {
    const current = [i];
    let best = i;
    for (let j = 1; j <= b.length; j++) {
      const cost = a[i - 1] === b[j - 1] ? 0 : 1;
      let value = Math.min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + cost);
      if (before && i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1])
        value = Math.min(value, before[j - 2] + 1);
      current.push(value);
      best = Math.min(best, value);
    }
    if (best > limit) return limit + 1;
    before = previous;
    previous = current;
  }
  return previous[b.length];
}
const opposites = [/hypo/g, /hyper/g, /\bin/g, /\ba/g, /anti/g, /pre/g, /post/g, /intra/g, /extra/g, /sous/g, /sus/g];
const typoGuard = (a, b) =>
  a.replace(/\D/g, '') !== b.replace(/\D/g, '') ||
  opposites.some((pattern) => (a.match(pattern) ?? []).length !== (b.match(pattern) ?? []).length);
// Toutes les réponses de la banque, préparées pendant les temps libres (warmUp, game.js).
const knownAnswerKeys = new Set();
const listKnownAnswers = inSteps(function* () {
  fillCatalog();
  const known = new Set();
  let index = 0;
  for (const labels of [...Object.values(answerCatalog), ...cards.map((card) => card.answers)]) {
    for (const label of labels) {
      if (known.has(label)) continue;
      known.add(label);
      knownAnswerKeys.add(normalizeAnswer(label));
      if (++index % 50 === 0) yield;
    }
  }
});
function typoMatch(answer, card) {
  if (answer.length < 6) return null;
  const candidate = nearAnswer(answer, card);
  if (candidate === null) return null;
  // La saisie est elle-même une autre réponse connue : ce n’est pas une faute de frappe.
  listKnownAnswers();
  return knownAnswerKeys.has(answer) && !card.answers.flatMap(answerKeys).includes(answer) ? null : candidate;
}
function nearAnswer(answer, card) {
  for (const candidate of card.answers)
    for (const key of answerKeys(candidate)) {
      const limit = Math.min(key.length, answer.length) >= 14 ? 2 : 1;
      if (key.length >= 6 && !typoGuard(answer, key) && editDistance(answer, key, limit) <= limit)
        return candidate;
    }
  return null;
}

let selected = -1;
let suggestions = [];

// La recherche et la validation partagent la même normalisation. Les alias
// gèrent les différences cliniques ou lexicales propres à chaque carte.
function normalizeAnswer(answer) {
  return answer
    .toLowerCase()
    .normalize('NFD')
    .replace(/\p{M}/gu, '')
    .replace(/(\d),(\d)/g, '$1.$2')
    .replace(/[’'‐‑–—-]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim()
    .replace(/\.$/, '')
    .replace(/(\d)\s+(?=[a-z\d])/g, '$1')
    .replace(/([a-z])\s+(?=\d)/g, '$1');
}
function closeSuggestions() {
  suggestions = [];
  selected = -1;
  el('suggestions').replaceChildren();
  el('suggestions').hidden = true;
  el('answer').setAttribute('aria-expanded', 'false');
  el('answer').removeAttribute('aria-activedescendant');
}
function highlight() {
  for (const [index, option] of [...el('suggestions').children].entries()) {
    option.setAttribute('aria-selected', String(index === selected));
  }
  if (selected < 0) el('answer').removeAttribute('aria-activedescendant');
  else el('answer').setAttribute('aria-activedescendant', 'option-' + selected);
}
// Propositions d’une catégorie avec leur texte de comparaison, préparées une seule fois.
const suggestionTexts = new Map();
function suggestionsFor(category) {
  if (!suggestionTexts.has(category))
    suggestionTexts.set(
      category,
      answerCatalog[category].map((value) => ({ value, text: [value, ...otherNames(value)].map(normalizeAnswer).join(' | ') })),
    );
  return suggestionTexts.get(category);
}
// Une notion peut avoir plusieurs noms (« SIADH »), séparés par des barres : chacun la fait sortir.
const isName = (option, query) => option.text.split(' | ').includes(query);
function updateSuggestions() {
  closeSuggestions();
  const query = normalizeAnswer(el('answer').value);
  if (!query || !round?.active || round.current.input) return;
  fillCatalog();
  const { category, answers } = round.current;
  suggestions = (answerCatalog[category] ? suggestionsFor(category) : answers.map((value) => ({ value, text: normalizeAnswer(value) })))
    .filter((option) => option.text.includes(query))
    // Saisie exacte d’abord, puis les débuts de mot, puis les plus courtes.
    .sort(
      (a, b) =>
        Number(isName(b, query)) - Number(isName(a, query)) ||
        Number(b.text.startsWith(query)) - Number(a.text.startsWith(query)) ||
        a.value.length - b.value.length,
    )
    .slice(0, innerWidth < 700 ? 3 : 6)
    .map((option) => option.value);
  if (!suggestions.length) return;
  for (const [index, value] of suggestions.entries()) {
    const option = document.createElement('button');
    option.type = 'button';
    option.tabIndex = -1;
    option.id = 'option-' + index;
    option.setAttribute('role', 'option');
    option.textContent = value;
    option.onpointerdown = (event) => event.preventDefault();
    option.onclick = () => submit(value);
    el('suggestions').append(option);
  }
  el('suggestions').hidden = false;
  el('answer').setAttribute('aria-expanded', 'true');
  highlight();
}
function navigateSuggestions(event) {
  if (event.isComposing) return;
  if ((event.key === 'ArrowDown' || event.key === 'ArrowUp') && suggestions.length) {
    event.preventDefault();
    const step = event.key === 'ArrowDown' ? 1 : -1;
    selected =
      selected === -1
        ? step > 0
          ? 0
          : suggestions.length - 1
        : (selected + step + suggestions.length) % suggestions.length;
    highlight();
  } else if (event.key === 'Escape' && !el('suggestions').hidden) {
    // Une première pression ferme la liste, la suivante met en pause (game.js).
    event.preventDefault();
    closeSuggestions();
  }
}

function currentAnswer() {
  return selected < 0 ? el('answer').value : suggestions[selected];
}
