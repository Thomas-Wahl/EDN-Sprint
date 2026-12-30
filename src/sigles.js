'use strict';

// Sens des sigles au passage du curseur, dans tout le site (demande de l’auteur, 2026-12-30).
// Rien à faire dans un jeu : les sigles de data/sens-sigles.js sont repérés dans la page et
// soulignés en pointillés, sans toucher au DOM (surlignage CSS), puis leur sens s’affiche au
// survol. Au doigt : toucher un sigle du texte, appuyer longuement s’il est sur un bouton.
//
// Répondre juste doit venir du cours, jamais d’un indice : tant que la question est ouverte, un
// sens qui a un mot en commun avec l’autre côté (l’énoncé pour un choix, les choix pour
// l’énoncé) reste masqué jusqu’à la réponse. Quand un choix est concerné, tous le sont : le
// masque ne désigne donc aucune réponse. Voir PASSATION.md, « Sigles ».

const sigles = (() => {
  // ---------------------------------------------------------------- dictionnaire
  const bare = (text) =>
    text.normalize('NFD').replace(/\p{M}/gu, '').replace(/œ/g, 'oe').replace(/’/g, "'").toLowerCase();
  // Même longueur que le texte : les positions trouvées valent pour lui.
  const plain = (text) =>
    text.replace(/[₀-₉]/g, (digit) => digit.charCodeAt(0) - 0x2080).replace(/[‑–]/g, '-').replace(/[\u00a0\u202f]/g, ' ');

  const senses = new Map();
  for (const line of ednSensSigles.trim().split('\n')) {
    const [, key, sense, motif] = line.match(/^(.+?) = (.+?)(?: ~ (.+))?$/);
    if (!senses.has(key)) senses.set(key, []);
    senses.get(key).push({ sense, motif: motif && new RegExp(motif) });
  }
  // Un préfixe en toutes lettres peut prendre ou perdre sa majuscule : « Anti-CCP », « bili-IRM ».
  const keyOf = (found) =>
    senses.has(found) ? found : [found[0].toLowerCase(), found[0].toUpperCase()].map((c) => c + found.slice(1)).find((key) => senses.has(key));
  const pattern = new RegExp(
    '(?<![\\p{L}\\p{N}])(?:' +
      [...senses.keys()]
        .sort((a, b) => b.length - a.length)
        .map((key) => {
          const safe = key.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
          return /^\p{L}\p{Ll}{2}/u.test(key) ? '[' + key[0].toLowerCase() + key[0].toUpperCase() + ']' + safe.slice(1) : safe;
        })
        .join('|') +
      ')(?![\\p{L}\\p{N}])',
    'gu',
  );
  const find = (text) =>
    /\p{Lu}/u.test(text) ? [...plain(text).matchAll(pattern)].map((m) => ({ key: keyOf(m[0]), start: m.index, end: m.index + m[0].length })) : [];

  // Sens d’un sigle : d’après les mots tout proches, puis ceux de la question, puis le sens
  // courant. Sans aucun repère, tous ses sens ; un sens unique qui ne convient pas : rien (T4).
  function senseOf(key, near, wide = '') {
    const list = senses.get(key);
    for (const text of [bare(near), bare(wide)]) {
      const fit = list.find(({ motif }) => motif?.test(text));
      if (fit) return fit.sense;
    }
    const usual = list.find(({ motif }) => !motif);
    if (usual) return usual.sense;
    return list.length > 1 ? list.map(({ sense }) => sense).join(', ou ') : null;
  }

  // ---------------------------------------------------------------- ce que le sens donnerait
  // Mots trop communs pour désigner une réponse.
  const common = new Set(
    (
      'syndrome maladie maladies trouble troubles test score scores aigue aigues chronique chroniques risque risques facteur facteurs ' +
      'sante examen service centre national nationale type sans avec pour dans chez plus moins entre apres avant quel quelle quels quelles ' +
      'traitement patient patients personne personnes soins temps taux index indice groupe forme signe signes dose doses ligne cause causes ' +
      'evaluation prise charge questions sont imagerie image etude valeur international internationale organisation precoce semaine semaines cette leurs the and for with from age ages adulte enfant enfants'
    ).split(' '),
  );
  const stems = (text) =>
    new Set(
      bare(text)
        .split(/[^a-z0-9]+/)
        .filter((word) => (word.length > 3 || /^(sein|foie|rein|peau|col|os|vih)$/.test(word)) && !common.has(word))
        .map((word) => word.replace(/[sx]$/, '').slice(0, 6)),
    );
  // Mots présents dans beaucoup de sens : un seul ne désigne rien, il en faut deux.
  const weak = new Set(
    ('immuno humain artere arteri pressi protei hormon cellul antige antico inhibi recept sangui medica social profes ' +
      'pulmon cardia renale cerebr tumeur primai infect acide veineu pathol diagno mesure niveau travai').split(' '),
  );
  const shares = (sense, other, own = '') => {
    const known = stems(own);
    const there = stems(other);
    const both = [...stems(sense)].filter((stem) => there.has(stem) && !known.has(stem));
    return both.length > 1 || both.some((stem) => !weak.has(stem));
  };
  const cites = (text, key) => find(text).some((mark) => mark.key === key);
  // Nom d’un score, d’une échelle ou d’un moyen mnémotechnique anglais : ses mots disent à quoi
  // il sert, souvent dans une autre langue que la question, donc sans mot commun à repérer.
  const tool = (sense) =>
    /\b(scores?|scale|scoring|index|assessment|questionnaire|interview|inventory|examination|test|tool|criteria|estimation|equation|reporting|method|échelle|inventaire|batterie|mesure d)\b/i.test(sense) ||
    /\b(age|blood|breathing|consolability|bleeding|snoring|guilty|nystagmus|perception|evaluation|endpoint|outcome|hemolysis)\b/i.test(sense) ||
    /^(visage,|calcium, rein|confusion,|situation, ant|essoufflement|risque, urgence|polype,|calcinose|poumon, prostate|douleur neuropathique en|évaluation enfant)/.test(sense);
  // La question porte sur le sigle lui-même.
  const asksMeaning = (stem) =>
    /signifi|veut dire|veulent dire|\bsigle|acronyme|initiales|\blettre|abreviation|que designe|developper|qu.est.ce que|que mesure|mesure.t|evalue|a quoi ser|que cote|explore.t|\bitems?\b|que regroupe|que fait/.test(bare(stem));

  // question : { stem, choices: [textes], answers: [textes], mode }. Dit si le sens reste masqué.
  // choice : place du choix qui porte le sigle, ou -1 dans l’énoncé.
  function hides(question, key, sense, choice, own) {
    const { stem, choices = [], answers = [], mode } = question;
    if (choice < 0) {
      if (asksMeaning(stem)) return true;
      return shares(sense, [...choices, ...answers].join(' '), stem);
    }
    if (mode === 'truefalse') return tool(sense) || shares(sense, own);
    const asked = asksMeaning(stem);
    // Un seul choix concerné masque tous les sigles proposés.
    return choices.some((text, place) =>
      find(text).some((mark) => {
        // Le sigle est aussi dans l’énoncé : son sens ne distingue plus ce choix des autres.
        if (cites(stem, mark.key)) return asked;
        const meaning = senseOf(mark.key, text, stem) ?? '';
        const others = mode === 'match' || mode === 'sort' ? choices.filter((_, i) => i !== place).join(' ') : '';
        return tool(meaning) || shares(meaning, stem + ' ' + others, mode === 'match' || mode === 'sort' ? '' : text);
      }),
    );
  }

  return { find, senseOf, hides, senses, tool };
})();
// ------------------------------------------------------------------ dans la page
if (typeof document !== 'undefined') {
  const marks = new Map(); // nœud de texte → { list, ranges, through }
  const highlight = typeof Highlight === 'undefined' || !CSS.highlights ? null : new Highlight();
  if (highlight) CSS.highlights.set('sigle', highlight);
  const ignored = 'script, style, textarea, select, .marque, .sigle-bulle';

  // ---------- repérage : seulement ce qui vient de changer, hors de la boucle d’animation
  function forget(node) {
    const mark = marks.get(node);
    if (!mark) return;
    for (const range of mark.ranges) highlight?.delete(range);
    marks.delete(node);
  }
  function inspect(node) {
    forget(node);
    const host = node.parentElement;
    if (!host || host.closest(ignored)) return;
    const near = host.textContent.slice(0, 600);
    // Un sigle qui n’a pas son sens habituel ici (T4 d’une tumeur) n’est pas souligné.
    const list = sigles.find(node.data).filter(({ key }) => sigles.senseOf(key, near, context()));
    if (!list.length) return;
    const ranges = highlight
      ? list.map(({ start, end }) => new StaticRange({ startContainer: node, startOffset: start, endContainer: node, endOffset: end }))
      : [];
    for (const range of ranges) highlight.add(range);
    marks.set(node, { list, ranges, through: getComputedStyle(host).pointerEvents === 'none' });
  }
  const queue = new Set();
  let waiting = 0;
  function scan() {
    waiting = 0;
    for (const node of marks.keys()) if (!node.isConnected) forget(node);
    for (const root of queue) {
      if (!root.isConnected) continue;
      if (root.nodeType === Node.TEXT_NODE) inspect(root);
      else if (root.nodeType === Node.ELEMENT_NODE) {
        const walk = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
        while (walk.nextNode()) inspect(walk.currentNode);
      }
    }
    queue.clear();
  }
  const later = (root) => {
    queue.add(root);
    waiting ||= setTimeout(scan, 90);
  };
  new MutationObserver((records) => {
    for (const { type, target, addedNodes } of records) {
      if (type === 'characterData') later(target);
      else for (const node of addedNodes) if (node !== bubble && !bubble.contains(node)) later(node);
    }
  }).observe(document.body, { childList: true, characterData: true, subtree: true });

  // ---------- question en cours
  const seenText = (node) => (node.checkVisibility?.() ?? node.offsetParent) && node.textContent.trim();
  const mainRound = () => (typeof round === 'undefined' || typeof demoAttempts === 'undefined' || demoAttempts ? null : round);
  const cluesOf = (main) => main.card.clues.map((clue) => (clue.label ?? '') + ' ' + clue.text).join(' ');
  function context() {
    const main = mainRound();
    if (main) return cluesOf(main) + ' ' + document.getElementById('specialAnswer').textContent;
    if (typeof round !== 'undefined') return '';
    return document.title + ' ' + ['famille', 'nomNiveau', 'dit'].map((id) => document.getElementById(id)?.textContent ?? '').join(' ');
  }
  // null : rien à cacher, la question est corrigée ou il n’y en a pas.
  function openQuestion() {
    if (typeof round !== 'undefined') {
      const main = mainRound();
      if (!main?.active) return null;
      const mode = main.response?.mode;
      const picks =
        '#specialAnswer .choice-card, #specialAnswer .linker-node, #specialAnswer .sorter-bin strong, #specialAnswer .sorter-name, #specialAnswer .truefalse > p, #suggestions button';
      const nodes = [...document.querySelectorAll(picks)];
      const stem = cluesOf(main) + (main.phase === 'precision' ? ' ' + document.getElementById('answerPrompt').textContent : '');
      return { stem, mode, nodes, choices: nodes.map((node) => node.textContent), answers: (main.current ?? main.card).answers, scope: '#arena' };
    }
    if (!cardOpen()) return null;
    const game = document.getElementById('jeu') ?? document.querySelector('main');
    const outside = '.barre, .launch-overlay, .metrics, #bilan';
    const nodes = [...game.querySelectorAll('button, svg text')].filter((node) => !node.closest(outside) && seenText(node));
    const stem = [...document.querySelectorAll('#scene, #dit, #famille, .dock .tete')]
      .flatMap((part) => {
        const words = [];
        const walk = document.createTreeWalker(part, NodeFilter.SHOW_TEXT);
        while (walk.nextNode()) {
          const host = walk.currentNode.parentElement;
          if (!host.closest(outside + ', button, svg, .sigle-bulle') && seenText(host)) words.push(walk.currentNode.data);
        }
        return words;
      })
      .join(' ');
    return { stem, mode: 'single', nodes, choices: nodes.map((node) => node.textContent), scope: '#jeu' };
  }
  function explain(node, key) {
    const host = node.parentElement;
    const sense = sigles.senseOf(key, host.textContent.slice(0, 600), context());
    if (!sense) return null;
    const question = openQuestion();
    if (!question || !host.closest(question.scope)) return { key, sense };
    const choice = question.nodes.findIndex((pick) => pick.contains(node));
    return { key, sense, hidden: sigles.hides(question, key, sense, choice, choice < 0 ? '' : question.choices[choice]) };
  }

  // ---------- bulle
  const bubble = document.createElement('div');
  bubble.className = 'sigle-bulle';
  bubble.setAttribute('role', 'tooltip');
  bubble.popover = 'manual'; // au-dessus de tout, fiche de retour et plein écran compris
  document.body.append(bubble);
  let shown = null;
  function hide() {
    if (!shown) return;
    shown = null;
    bubble.hidePopover?.();
    bubble.classList.remove('on');
  }
  function show({ node, mark, rect }) {
    const told = explain(node, mark.key);
    if (!told) return hide();
    const text = told.hidden ? 'sens affiché après ta réponse' : told.sense;
    if (shown?.node !== node || shown.mark !== mark || shown.text !== text) {
      const name = document.createElement('strong');
      name.textContent = node.data.slice(mark.start, mark.end);
      bubble.replaceChildren(name, ' ' + text);
      bubble.dataset.hidden = String(Boolean(told.hidden));
      if (!shown) {
        bubble.showPopover?.();
        bubble.classList.add('on');
      }
      shown = { node, mark, text, width: bubble.offsetWidth, height: bubble.offsetHeight };
    }
    const { width, height } = shown;
    const left = Math.max(8, Math.min(innerWidth - width - 8, rect.left + rect.width / 2 - width / 2));
    const top = rect.top - height - 8 < 4 ? rect.bottom + 8 : rect.top - height - 8;
    bubble.style.transform = 'translate(' + Math.round(left) + 'px,' + Math.round(top) + 'px)';
  }
  function under(x, y, slack = 2) {
    const top = document.elementFromPoint(x, y);
    if (!top) return null;
    const covered = top.closest('.launch-overlay, dialog');
    for (const [node, { list, through }] of marks) {
      if (!top.contains(node) && !(through && !covered)) continue;
      const host = node.parentElement;
      if (!host || !(host.checkVisibility?.({ opacityProperty: true, visibilityProperty: true }) ?? true)) continue;
      for (const mark of list) {
        const range = document.createRange();
        range.setStart(node, Math.min(mark.start, node.length));
        range.setEnd(node, Math.min(mark.end, node.length));
        for (const rect of range.getClientRects())
          if (x >= rect.left - slack && x <= rect.right + slack && y >= rect.top - slack && y <= rect.bottom + slack)
            return { node, mark, rect };
      }
    }
    return null;
  }

  // ---------- souris : les bulles d’indices défilent sous un curseur immobile, d’où la minuterie
  let mouse = null;
  let checked = 0;
  function look() {
    checked = performance.now();
    if (!mouse) return;
    const hit = under(mouse.x, mouse.y);
    if (hit) show(hit);
    else hide();
  }
  let planned = 0;
  addEventListener(
    'pointermove',
    (event) => {
      if (event.pointerType !== 'mouse' || event.buttons) return;
      mouse = { x: event.clientX, y: event.clientY };
      planned ||= setTimeout(() => ((planned = 0), look()), Math.max(0, 50 - (performance.now() - checked)));
    },
    { passive: true },
  );
  document.documentElement.addEventListener('pointerleave', (event) => event.pointerType === 'mouse' && ((mouse = null), hide()));
  setInterval(() => {
    if (mouse && !document.hidden && marks.size && (shown || document.querySelector('#clues li:not([hidden])'))) look();
  }, 160);

  // ---------- doigt : un toucher bref dans le texte, un appui long sur un bouton
  const pressable = 'button, a, label, input, [role="button"], [role="option"]';
  let press = null;
  let swallow = false;
  addEventListener(
    'pointerdown',
    (event) => {
      swallow = false;
      hide();
      clearTimeout(press?.timer);
      press = null;
      if (event.pointerType === 'mouse') return;
      mouse = null;
      const { clientX: x, clientY: y } = event;
      const hit = under(x, y, 8);
      if (!hit) return;
      press = { x, y, hit, button: Boolean(event.target.closest?.(pressable)), svg: Boolean(event.target.closest?.('svg')) };
      press.timer = setTimeout(() => {
        press.long = true;
        swallow = true;
        const now = under(x, y, 8);
        if (now) show(now);
      }, 420);
    },
    true,
  );
  addEventListener(
    'pointermove',
    (event) => {
      if (press && Math.hypot(event.clientX - press.x, event.clientY - press.y) > 12) {
        clearTimeout(press.timer);
        press = null;
      }
    },
    { passive: true, capture: true },
  );
  addEventListener(
    'pointerup',
    (event) => {
      if (!press) return;
      clearTimeout(press.timer);
      const { long, button, svg, hit } = press;
      press = null;
      if (button) return;
      event.sigle = true; // la correction reste affichée (game.js)
      if (long) return;
      if (svg && explain(hit.node, hit.mark.key)?.hidden) return;
      show(hit);
    },
    true,
  );
  addEventListener('pointercancel', () => (clearTimeout(press?.timer), (press = null)), true);
  // L’appui long a montré le sens : il ne doit pas aussi répondre.
  addEventListener(
    'click',
    (event) => {
      if (!swallow || !event.isTrusted) return;
      swallow = false;
      event.preventDefault();
      event.stopImmediatePropagation();
    },
    true,
  );
  addEventListener('contextmenu', (event) => (press || swallow) && event.preventDefault(), true);
  addEventListener('scroll', hide, { passive: true, capture: true });

  later(document.body);
}

if (typeof module !== 'undefined') module.exports = sigles;
