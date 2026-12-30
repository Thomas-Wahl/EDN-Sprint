'use strict';

// Construit le tableau de couverture à partir du référentiel et de l’historique. Les détails sont affichés à la demande.

// Le référentiel fournit le dénominateur. L’index des notions associe explicitement les cartes aux connaissances évaluées.
const dashboardItems = new Map(
  Object.entries(ednProgramme.items).map(([id, [name, section]]) => [
    id === 'lca' ? id : Number(id),
    { id: id === 'lca' ? id : Number(id), name, section, objectives: [], cards: [] },
  ]),
);
for (const [id, item, rank, title] of ednProgramme.objectives)
  dashboardItems.get(item).objectives.push({ id, rank, title });
for (const card of cards) dashboardItems.get(card.item).cards.push(card);
// Items comptés dans les statistiques (sans la LCA quand l’option est coupée).
const scopedItems = () => [...dashboardItems.values()].filter((item) => inScope(item.id));
const dashboardSubjects = new Map();
for (const card of cards) {
  if (!dashboardSubjects.has(card.subject)) dashboardSubjects.set(card.subject, new Set());
  dashboardSubjects.get(card.subject).add(card.item);
}
// Les 14 cases du menu de progression sont définies dans tools/build_content.py.
const conceptGroups = ednProgramme.kinds;
const dashboardOpen = new Set();
let dashboardTab = 'fiches';
let dashboardTabChosen = false;
// La session commence à l’ouverture de la page.
const sessionSince = Date.now();
let dashboardKind = null;
// Pictogramme de chaque case du menu de progression.
const kindIcons = {
  maladies: 'care',
  etiologies: 'growth',
  complications: 'urgent',
  signes: 'senses',
  scores: 'clock',
  biologie: 'droplet',
  imagerie: 'scan',
  medicaments: 'drug',
  'prises-en-charge': 'iv',
  germes: 'microbe',
  seuils: 'metabolism',
  mecanismes: 'immune',
  'sante-publique': 'ethics',
  methodologie: 'study',
};
const dashboardEntryOpen = new Set();
const dashboardScroll = new Map();
let dashboardFilter = null;
const normalizeSearch = (str) =>
  str.normalize('NFD').replace(/\p{M}/gu, '').toLocaleLowerCase('fr').trim();

// Une liste de cartes couvre toujours les mêmes objectifs : le compte est gardé.
const coveredObjectives = kept((linkedCards) => new Set(linkedCards.map((card) => card.objective)).size);
function totalCoverage(goals, linkedCards, history) {
  const mastered = new Set();
  for (const card of linkedCards) if (history.get(card.id)?.correct > 0) mastered.add(card.objective);
  return {
    total: goals.length,
    covered: coveredObjectives(linkedCards),
    mastered: mastered.size,
  };
}
// Les fiches du tableau ne changent pas pendant la partie, seuls leurs chiffres
// changent : chacune est construite à son premier affichage, puis gardée.
function kept(build) {
  const cache = new Map();
  return (source) => {
    if (!cache.has(source)) cache.set(source, build(source));
    return cache.get(source);
  };
}

function dashboardNode(tag, text, className) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
}
function progressBar(value, max, label, kind) {
  const el = dashboardNode('progress', undefined, 'dashboard-bar ' + kind);
  el.max = Math.max(1, max);
  el.value = value;
  el.setAttribute('aria-label', label);
  return el;
}
// Maîtrise : la mémoire estimée de chaque carte (vert = rappel, rouge = erreur
// récente, vide = jamais testée ou oubliée) est moyennée par objectif, puis les
// objectifs sont pondérés par leur probabilité aux EDN. 100 % = toutes les
// questions possibles du programme rappelées aujourd’hui.
let mastery = { objectives: new Map(), memory: new Map() };
function computeMastery(now = Date.now()) {
  const memory = memoryStates();
  const objectives = new Map();
  // Une carte jamais vue ne compte que dans le nombre de cartes de son objectif.
  for (const [id, state] of memory) {
    const { objective } = cardsById.get(id);
    const value = cardMemory(state, now);
    const entry = objectives.get(objective) ?? { green: 0, red: 0, n: cardsPerObjective.get(objective), tested: 0 };
    entry.green += value.green;
    entry.red += value.red;
    entry.tested++;
    objectives.set(objective, entry);
  }
  for (const entry of objectives.values()) {
    entry.green /= entry.n;
    entry.red /= entry.n;
  }
  mastery = { objectives, memory, now };
  return mastery;
}
const objectiveWeight = (id) => ednProgramme.objectiveP[id] ?? 1e-5;
// Agrège une liste d’objectifs ([id, …] ou {id}) : parts verte et rouge pondérées.
function objectivesMemory(list) {
  let weight = 0, green = 0, red = 0, tested = 0, acquired = 0;
  for (const objective of list) {
    const id = objective.id ?? objective[0];
    const w = objectiveWeight(id);
    const entry = mastery.objectives.get(id);
    weight += w;
    if (!entry) continue;
    green += w * entry.green;
    red += w * entry.red;
    tested += Number(entry.tested > 0);
    acquired += Number(entry.green >= reviewThreshold);
  }
  return { green: weight ? green / weight : 0, red: weight ? red / weight : 0, tested, acquired, total: list.length };
}
// Mémoire de quelques cartes, sans pondération (fiches, questions en contexte).
function cardsMemory(ids) {
  let green = 0, red = 0, tested = 0;
  for (const id of ids) {
    const state = mastery.memory.get(id);
    const value = cardMemory(state, mastery.now);
    green += value.green;
    red += value.red;
    tested += Number(Boolean(state));
  }
  const n = Math.max(1, ids.length);
  return { green: green / n, red: red / n, tested, total: ids.length };
}
const percent = (value) => Math.round(value * 100) + ' %';
function memoryBar(memory, label = '') {
  const bar = dashboardNode('div', undefined, 'mbar');
  bar.setAttribute('role', 'img');
  bar.setAttribute('aria-label', label + 'acquis ' + percent(memory.green) + ', erreurs ' + percent(memory.red));
  const green = dashboardNode('span', undefined, 'mbar-green');
  green.style.width = memory.green * 100 + '%';
  const red = dashboardNode('span', undefined, 'mbar-red');
  red.style.width = memory.red * 100 + '%';
  bar.append(green, red);
  return bar;
}
function memoryCaption(memory, unit = 'objectifs') {
  if (memory.total === 1)
    return memory.red >= 0.005 ? 'Erreur à corriger' : memory.tested ? percent(memory.green) + ' acquis' : 'Pas encore testée';
  return percent(memory.green) + ' acquis' + (memory.red >= 0.005 ? ' · ' + percent(memory.red) + ' en erreur' : '') +
    ' · ' + memory.tested + ' / ' + memory.total + ' ' + unit + (unit === 'questions' ? ' testées' : ' testés');
}

function lineMeters(label, stats) {
  const row = dashboardNode('div', undefined, 'dashboard-row');
  const title = dashboardNode('strong', label);
  const numbers = dashboardNode('span', stats.caption, 'dashboard-numbers');
  if (stats.memory) {
    if (stats.rank) {
      const badge = dashboardNode('span', undefined, 'rank-badge');
      badge.style.setProperty('--tier', stats.rank.tier.color);
      badge.append(rankEmblem(stats.rank, 16), document.createTextNode(stats.rank.label));
      title.prepend(badge);
    }
    row.append(title, numbers, memoryBar(stats.memory, label + ' : '));
    return row;
  }
  row.append(
    title,
    numbers,
    progressBar(
      stats.covered,
      stats.total,
      'Couverture : ' + stats.covered + ' sur ' + stats.total,
      'coverage-bar',
    ),
    progressBar(
      stats.mastered,
      stats.masteryTotal ?? stats.total,
      'Réussites : ' + stats.mastered + ' sur ' + (stats.masteryTotal ?? stats.total),
      'mastery-bar',
    ),
  );
  return row;
}

// Bouton « S’entraîner » : lance un tirage limité à ces cartes (voir selection.js).
function focusButton(text, plan) {
  const button = dashboardNode('button', text, 'focus-start');
  button.type = 'button';
  button.onclick = (event) => {
    event.stopPropagation();
    startFocus(plan);
  };
  return button;
}
const percentFormat = new Intl.NumberFormat('fr-FR', { maximumSignificantDigits: 2 });
const itemShare = (id) => ednProgramme.itemP[id];
const itemChance = (id) => ednPertinence.items[id]?.[0] ?? 0;

// Un item cité dans une liste, avec sa chance de tomber.
function itemRow(item, before = '') {
  const row = dashboardNode('li', before + itemLabel(item) + ' ');
  const chip = pertinence.deItem(item.id);
  if (chip) row.append(chip);
  return row;
}
function itemLabel(item) {
  const name = item.name.replace(/\.\s*$/, '').replace(/\.\s*\(voir/, ' (voir');
  return item.id === 'lca' ? name : 'Item ' + item.id + ' · ' + name;
}

const itemEntry = kept((item) => {
  const label = itemLabel(item);
  return {
    label,
    chance: item.id,
    search: [label, ...item.objectives.map((objective) => objective.title)].join(' '),
    stats(history) {
      const totals = totalCoverage(item.objectives, item.cards, history);
      const share = itemShare(item.id);
      const memory = objectivesMemory(item.objectives);
      return {
        ...totals,
        memory,
        caption:
          memoryCaption(memory) + (totals.covered < totals.total ? ' · ' + (totals.total - totals.covered) + ' sans carte' : '') +
          (share ? ' · ≈ ' + percentFormat.format(share * 100) + ' % de l’épreuve' : ''),
      };
    },
    expand(history) {
      const linked = new Map();
      for (const card of item.cards) {
        if (!linked.has(card.objective)) linked.set(card.objective, []);
        linked.get(card.objective).push(card);
      }
      const rows = item.objectives.map((objective) => {
        const options = linked.get(objective.id) ?? [];
        const memory = mastery.objectives.get(objective.id);
        const state = !options.length ? 'none' : !memory?.tested ? 'untested'
          : memory.red > memory.green ? 'error' : memory.green >= reviewThreshold ? 'acquired' : 'fading';
        const status = {
          none: 'Sans carte',
          untested: 'Pas encore testé',
          error: 'Erreur à corriger',
          acquired: 'Acquis · ' + percent(memory?.green ?? 0),
          fading: 'Partiel ou en train de pâlir · ' + percent(memory?.green ?? 0),
        }[state];
        const line = dashboardNode('li', undefined, 'objective-row');
        line.dataset.memory = state;
        line.append(
          dashboardNode('span', objective.rank ? 'Rang ' + objective.rank + ' · ' + objective.title : objective.title),
          dashboardNode('small', status, 'objective-status'),
        );
        return line;
      });
      if (item.cards.length > 1) {
        const row = dashboardNode('li', undefined, 'focus-row');
        row.append(focusButton('S’entraîner sur cet item · ' + item.cards.length + ' questions', {
          label: itemLabel(item),
          mode: 'theme',
          ids: new Set(item.cards.map((card) => card.id)),
        }));
        rows.unshift(row);
      }
      return rows;
    },
  };
});
// Une UE regroupe tous ses items, y compris ceux qui n’ont pas encore de carte.
function sectionEntry(code, name) {
  const items = [...dashboardItems.values()].filter((item) => item.section === code);
  const objectives = items.flatMap((item) => item.objectives);
  const linked = items.flatMap((item) => item.cards);
  return {
    label: 'UE ' + code + ' · ' + name,
    search: 'UE ' + code + ' ' + name,
    stats(history) {
      const totals = totalCoverage(objectives, linked, history);
      const memory = objectivesMemory(objectives);
      return { ...totals, memory, rank: rankFor(memory.green), caption: memoryCaption(memory) + ' · ' + totals.covered + ' / ' + totals.total + ' dans la banque' };
    },
    expand: () => {
      const rows = items.map((item) => itemRow(item));
      if (linked.length > 1) {
        const row = dashboardNode('li', undefined, 'focus-row');
        row.append(focusButton('S’entraîner sur l’UE ' + code + ' · ' + linked.length + ' questions', {
          label: 'UE ' + code, mode: 'theme', ids: new Set(linked.map((card) => card.id)),
        }));
        rows.unshift(row);
      }
      return rows;
    },
  };
}
function subjectEntry(name, ids) {
  if (ids.has('lca')) {
    const entry = itemEntry(dashboardItems.get('lca'));
    return { ...entry, search: entry.search + ' LCA' };
  }
  const items = [...ids].map((id) => dashboardItems.get(id));
  const objectives = items.flatMap((item) => item.objectives);
  // Un item peut relever de plusieurs matières. Ce calcul retient les cartes de la matière affichée.
  const linked = cards.filter((card) => card.subject === name);
  return {
    label: name,
    search: name + ' ' + items.map((i) => i.name).join(' '),
    stats(history) {
      const totals = totalCoverage(objectives, linked, history);
      const memory = objectivesMemory(objectives);
      return { ...totals, memory, rank: rankFor(memory.green), caption: memoryCaption(memory) };
    },
    expand: () => {
      const row = dashboardNode('li', undefined, 'focus-row');
      row.append(focusButton('S’entraîner sur ' + name + ' · ' + linked.length + ' questions', {
        label: name,
        mode: 'theme',
        ids: new Set(linked.map((card) => card.id)),
      }));
      return [row, ...items.map((item) => itemRow(item))];
    },
  };
}
const abbreviationPattern = new RegExp(
  '(?<![\\p{L}\\p{N}])(?:' +
    Object.keys(ednProgramme.abbreviations)
      .sort((a, b) => b.length - a.length)
      .map((term) => term.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'))
      .join('|') +
    ')(?![\\p{L}\\p{N}])',
  'gu',
);

function relatedAbbreviations(labels) {
  const terms = new Set();
  for (const label of labels) {
    for (const match of label.replace(/\btype IV\b/gi, '').matchAll(abbreviationPattern))
      terms.add(match[0]);
  }
  return [...terms].map((term) => term + ' = ' + ednProgramme.abbreviations[term]);
}

function revisionDetail(detail, source) {
  const row = dashboardNode('li', undefined, 'revision-detail');
  row.append(dashboardNode('p', detail ?? ''));
  if (source) {
    const link = dashboardNode('a', source[0]);
    link.href = source[1];
    link.target = '_blank';
    link.rel = 'noopener noreferrer';
    row.append(link);
  }
  return row;
}

const notionEntry = kept((notion) => {
  const related = notion.cards.map((id) => cardsById.get(id));
  const meanings = () => relatedAbbreviations([notion.label, ...related.flatMap((card) => card.answers)]);
  return {
    label: notion.label,
    get search() {
      return [notion.label, ...notion.items, ...meanings()].join(' ');
    },
    stats(history) {
      const count = notion.cards.length;
      const won = notion.cards.filter((id) => history.get(id)?.correct > 0).length;
      return {
        covered: Number(count > 0),
        total: 1,
        mastered: won,
        masteryTotal: count,
        memory: count ? cardsMemory(notion.cards) : null,
        caption: count ? memoryCaption(cardsMemory(notion.cards), 'questions') : 'Sans carte',
      };
    },
    expand() {
      const details = new Map();
      for (const card of related) details.set(detailOf(card), card.source);
      if (notion.note) details.set(notion.note.detail, notion.note.source);
      return [
        ...meanings().map((meaning) => dashboardNode('li', meaning, 'revision-abbreviation')),
        ...[...details].map(([detail, source]) => revisionDetail(detail, source)),
        ...notion.items.map((id) => itemRow(dashboardItems.get(id))),
      ];
    },
  };
});

for (const notion of ednProgramme.notions) notion.cards = notion.cards.filter((id) => cardsById.has(id));
const cataloguedCardIds = new Set(ednProgramme.notions.flatMap((notion) => notion.cards));

const contextualEntry = kept((card) => {
  return {
    id: card.id,
    label: fillTemplate(card.opening.context, false),
    kicker: card.opening.label,
    hue: themes[card.theme]?.hue,
    get search() {
      return [
        card.subject,
        itemLabel(dashboardItems.get(card.item)),
        card.opening.label,
        card.opening.context.replace(/[{}|]/g, ' '),
        ...card.answers,
      ].join(' ');
    },
    stats(history) {
      const mastered = Number(history.get(card.id)?.correct > 0);
      const memory = cardsMemory([card.id]);
      const caption = !memory.tested ? 'Pas encore testée' : memory.red ? 'Erreur à corriger'
        : 'Rappel estimé ' + percent(memory.green);
      return { total: 1, covered: 1, mastered, memory, caption };
    },
    expand() {
      return [
        itemRow(dashboardItems.get(card.item), card.subject + ' · '),
        ...card.k.slice(1).map((forms) => dashboardNode('li', forms[0])),
        dashboardNode('li', 'Réponse attendue · ' + solutionParts(card).join(' ; ')),
        ...relatedAbbreviations(card.answers).map((meaning) =>
          dashboardNode('li', meaning, 'revision-abbreviation'),
        ),
        revisionDetail(detailOf(card), card.source),
      ];
    },
  };
});

// Rubriques du tableau, construites à leur premier affichage.
const programmeGroups = kept(() => ({
  sections: Object.entries(ednProgramme.sections).map(([code, name]) => sectionEntry(code, name)),
  subjects: new Map([...dashboardSubjects].map(([name, ids]) => [name, subjectEntry(name, ids)])),
}));
const contextualCards = kept(() => cards.filter((card) => !cataloguedCardIds.has(card.id)));
const kindNotions = kept((kind) => {
  const notions = ednProgramme.notions.filter((notion) => notion.kind === kind && notion.cards.length);
  return { notions, cards: notions.flatMap((notion) => notion.cards) };
});
// Textes de recherche : longs à préparer pour toute la banque. Le calcul avance
// dès que le champ de recherche est choisi (warmUp, game.js).
const searchText = kept((entry) => normalizeSearch(entry.search));
const prepareSearch = inSteps(function* () {
  for (const [index, notion] of ednProgramme.notions.entries()) {
    if (index % 10 === 9) yield;
    if (notion.cards.length) searchText(notionEntry(notion));
  }
  for (const [index, card] of contextualCards().entries()) {
    if (index % 20 === 19) yield;
    searchText(contextualEntry(card));
  }
});

// Le détail du tableau est sous la piste. Tant qu’il est hors de l’écran, il
// n’est pas reconstruit à chaque réponse : il l’est quand le joueur y descend.
let resultsVisible = false;
let resultsStale = false;
new IntersectionObserver(
  (entries) => {
    resultsVisible = entries.at(-1).isIntersecting;
    if (resultsVisible && resultsStale) renderResults(historyIndex());
  },
  { rootMargin: '200px' },
).observe(document.getElementById('results'));

function renderDashboard(history) {
  computeMastery();
  renderMasteryHeader();
  const won = new Set();
  for (const [id, record] of history) {
    const card = cardsById.get(id);
    if (record.correct > 0 && inScope(card.item)) won.add(card.objective);
  }
  let covered = 0;
  let total = 0;
  for (const item of scopedItems()) {
    total += item.objectives.length;
    covered += coveredObjectives(item.cards);
  }
  el('coverage').textContent =
    covered + ' / ' + total + ' objectifs couverts · ' + won.size + ' réussis au moins une fois';
  if (resultsVisible || !el('results').childElementCount) renderResults(history);
  else resultsStale = true;
}
// Fiches ajoutées à la fois dans une longue liste ; la suite arrive au défilement.
const rowsPerPage = 60;
function renderResults(history) {
  resultsStale = false;
  const query = normalizeSearch(el('progressSearch').value ?? '');
  const gaps = el('onlyGaps').checked;
  const filter = JSON.stringify([query, gaps]);
  if (filter !== dashboardFilter) dashboardScroll.clear();
  dashboardFilter = filter;
  const programme = () => {
    const { sections, subjects } = programmeGroups();
    return [
      // Les 367 items, du plus au moins probable : la recherche les retrouve par numéro.
      ['priorites', 'Par item · du plus au moins probable aux EDN',
        scopedItems()
          .filter((item) => item.cards.length)
          .sort((a, b) => itemChance(b.id) - itemChance(a.id) || itemShare(b.id) - itemShare(a.id))
          .map(itemEntry)],
      ['ue', 'Par UE · tout le programme', sections],
      ['matieres', 'Par matière',
        [...dashboardSubjects].filter(([, ids]) => [...ids].some(inScope)).map(([name]) => subjects.get(name))],
    ];
  };
  const panels = [];
  function renderGroup([key, label, entries], forceOpen = false) {
    const filtered = entries
      .filter((entry) => !query || searchText(entry).includes(query))
      .filter((entry) => {
        if (!gaps) return true;
        const tally = entry.stats(history);
        return key === 'questions' ? tally.mastered === 0 : tally.covered < tally.total;
      });
    const details = dashboardNode('details', undefined, 'dashboard-group');
    details.open = forceOpen || (query ? filtered.length > 0 : dashboardOpen.has(key));
    const summary = dashboardNode('summary', label + ' · ' + filtered.length);
    const body = dashboardNode('div', undefined, 'dashboard-body');
    if (filtered.length > 8) {
      body.classList.add('dashboard-scroll');
      body.tabIndex = 0;
      body.setAttribute('role', 'region');
      body.setAttribute('aria-label', label);
      body.onscroll = () => {
        if (!body.isConnected || !details.open) return;
        dashboardScroll.set(key, body.scrollTop);
        fillRows(body.scrollTop);
      };
    }
    details.append(summary, body);
    let shown = 0;
    function addRows() {
      const rows = filtered.slice(shown, shown + rowsPerPage).map((entry) => {
        const tally = entry.stats(history);
        const nested = dashboardNode('details', undefined, 'dashboard-entry');
        const header = dashboardNode('summary');
        const line = lineMeters(entry.label, tally);
        // Une carte seule : pastille d’état au lieu d’une barre pleine, et le
        // thème de la carte devant un énoncé parfois générique (« Associe… »).
        if (tally.total === 1) line.classList.add('single');
        if (entry.kicker) {
          const kicker = dashboardNode('small', entry.kicker, 'entry-kicker');
          if (entry.hue !== undefined) kicker.style.setProperty('--entry-hue', entry.hue);
          line.querySelector('strong').prepend(kicker);
        }
        const chip = entry.chance && pertinence.deItem(entry.chance);
        if (chip) line.querySelector('strong').append(' ', chip);
        if (tally.memory) line.dataset.state = tally.memory.red ? 'red' : tally.memory.tested ? 'green' : 'empty';
        header.append(line);
        const list = dashboardNode('ul');
        nested.append(header, list);
        const identity = key + '|' + (entry.id ?? entry.label);
        const openEntry = () => {
          if (list.children.length) return;
          list.append(...entry.expand(history));
          if (typeof ednDetails === 'undefined') detailsReady.then(() => list.replaceChildren(...entry.expand(history)));
        };
        nested.open = dashboardEntryOpen.has(identity);
        if (nested.open) openEntry();
        nested.ontoggle = () => {
          if (!nested.isConnected) return;
          if (nested.open) {
            dashboardEntryOpen.add(identity);
            openEntry();
          } else dashboardEntryOpen.delete(identity);
        };
        return nested;
      });
      shown += rows.length;
      if (!filtered.length) rows.push(dashboardNode('p', 'Aucun résultat.'));
      body.append(...rows);
    }
    // Garde toujours un écran d’avance sous la position de lecture.
    function fillRows(position) {
      while (shown < filtered.length && body.scrollHeight < position + 2 * body.clientHeight + 200) addRows();
    }
    details.ontoggle = () => {
      if (!details.isConnected) return;
      if (details.open) {
        if (!query) dashboardOpen.add(key);
        if (!body.children.length) addRows();
        const position = dashboardScroll.get(key) ?? 0;
        if (position) {
          fillRows(position);
          body.scrollTop = position;
        }
      } else if (!query) dashboardOpen.delete(key);
    };
    if (details.open) addRows();
    panels.push(details);
    return details;
  }
  const fiches = conceptGroups.map(([kind, label]) => [
    kind,
    label,
    kindNotions(kind).notions.map(notionEntry),
  ]);
  // À revoir : notions dont une question a été manquée lors du dernier essai.
  const missed = (id) => {
    const record = history.get(id);
    return record && record.last.outcome !== 'correct' && !wasAided(record.last);
  };
  const review = () => [
    'revoir',
    'Questions manquées au dernier essai',
    [
      ...ednProgramme.notions.filter((notion) => notion.cards.some(missed)).map(notionEntry),
      ...contextualCards().filter((card) => missed(card.id)).map(contextualEntry),
    ],
  ];
  const session = sessionAttempts().filter((attempt) => attempt.date >= sessionSince && cardsById.has(attempt.card));
  const memory = memoryStates();
  const now = Date.now();
  const dueIds = [...memory].filter(([, state]) => state.due <= now).map(([id]) => id);
  if (session.length && !dashboardTabChosen) dashboardTab = 'session';
  const tabs = [
    ['session', 'Session · ' + session.length],
    ['fiches', 'Fiches de révision'],
    ['programme', 'Programme'],
    ['revoir', 'Mémoire · ' + dueIds.length + ' à réviser'],
    ['corriger', 'À corriger · ' + (openReports().length + newFeedback().length)],
  ];
  const nav = dashboardNode('div', undefined, 'dashboard-tabs');
  nav.setAttribute('role', 'tablist');
  for (const [key, label] of tabs) {
    const tab = dashboardNode('button', label, 'dashboard-tab');
    tab.type = 'button';
    tab.setAttribute('role', 'tab');
    tab.setAttribute('aria-selected', String(dashboardTab === key && !query));
    tab.onclick = () => {
      dashboardTab = key;
      dashboardTabChosen = true;
      el('progressSearch').value = '';
      renderResults(history);
    };
    nav.append(tab);
  }
  const content = [];
  if (query) {
    // Une recherche parcourt toutes les rubriques et n’affiche que celles qui répondent.
    const groups = [
      ...programme(),
      ...fiches,
      ['questions', 'Questions en contexte', contextualCards().map(contextualEntry)],
    ].map((group) => renderGroup(group));
    content.push(...groups.filter((group) => group.open));
    if (!content.length) content.push(dashboardNode('p', 'Aucun résultat.'));
  } else if (dashboardTab === 'programme') {
    content.push(...programme().map((group) => renderGroup(group)));
  } else if (dashboardTab === 'revoir') {
    content.push(...memorySummary(memory, now));
    if (dueIds.length)
      content.push(focusButton((dueIds.length > 1 ? 'Réviser les ' + dueIds.length + ' questions dues' : 'Réviser la question due') + ' maintenant', {
        label: 'Révision espacée · questions dues', mode: 'due', ids: new Set(dueIds),
      }));
    const ids = cards.filter((card) => missed(card.id)).map((card) => card.id);
    if (ids.length)
      content.push(focusButton((ids.length > 1 ? 'Rejouer les ' + ids.length + ' questions manquées' : 'Rejouer la question manquée') + ' jusqu’à la réussite', {
        label: 'Questions manquées', mode: 'errors', ids: new Set(ids),
      }));
    content.push(...confusionList(), renderGroup(review(), true));
  } else if (dashboardTab === 'corriger') {
    content.push(...reportPanel(() => renderResults(history)));
  } else if (dashboardTab === 'session') {
    content.push(...sessionSummary(session, history));
    const wrong = new Map();
    for (const attempt of session)
      if (attempt.outcome !== 'ungraded') wrong.set(attempt.card, attempt.outcome !== 'correct');
    const ids = [...wrong].filter(([, failed]) => failed).map(([id]) => id);
    if (ids.length) {
      content.push(focusButton(ids.length > 1 ? 'Rejouer les ' + ids.length + ' erreurs de la session' : 'Rejouer l’erreur de la session', {
        label: 'Erreurs de la session', mode: 'errors', ids: new Set(ids),
      }));
      content.push(renderGroup(['session-erreurs', 'Erreurs de la session · dernier essai manqué',
        ids.map((id) => contextualEntry(cardsById.get(id)))], true));
    }
  } else {
    const grid = dashboardNode('div', undefined, 'notion-grid');
    fiches.forEach(([kind, label, entries], index) => {
      const memory = cardsMemory(kindNotions(kind).cards);
      const tile = dashboardNode('button', undefined, 'notion-tile');
      tile.type = 'button';
      tile.style.setProperty('--tile-hue', String((index * 360) / fiches.length));
      tile.style.setProperty('--mastery', String(memory.green));
      tile.style.setProperty('--errors', String(memory.red));
      tile.setAttribute('aria-pressed', String(dashboardKind === kind));
      tile.disabled = !entries.length;
      const ring = dashboardNode('span', undefined, 'notion-ring');
      ring.append(glyph(kindIcons[kind] ?? 'study'));
      tile.append(
        ring,
        dashboardNode('strong', label),
        dashboardNode('small', entries.length + ' notions · ' + percent(memory.green) + ' acquis' +
          (memory.red >= 0.005 ? ' · ' + percent(memory.red) + ' en erreur' : '')),
      );
      tile.onclick = () => {
        dashboardKind = dashboardKind === kind ? null : kind;
        renderResults(history);
      };
      grid.append(tile);
    });
    content.push(grid);
    const chosen = fiches.find(([kind]) => kind === dashboardKind);
    if (chosen) {
      const ids = new Set(kindNotions(dashboardKind).cards);
      if (ids.size > 1)
        content.push(focusButton('S’entraîner sur « ' + chosen[1] + ' » · ' + ids.size + ' questions', {
          label: chosen[1], mode: 'theme', ids,
        }));
      content.push(renderGroup(chosen, true));
    }
    else content.push(dashboardNode('p', 'Choisis une case pour ouvrir ses fiches.', 'dashboard-hint'));
  }
  el('results').replaceChildren(nav, ...content);
  for (const panel of panels) {
    if (panel.open) panel.ontoggle();
  }
}

// Bilan de la session : chiffres clés, réussite par matière et régularité sur 14 jours.
function sessionSummary(session, history) {
  const nodes = [];
  const graded = session.filter((attempt) => attempt.outcome !== 'ungraded');
  const aided = session.filter(wasAided).length;
  if (!graded.length)
    nodes.push(dashboardNode('p', aided
      ? aided + ' question' + (aided > 1 ? 's trouvées' : ' trouvée') + ' avec l’aide depuis l’ouverture de la page.'
      : 'Aucune question jouée depuis l’ouverture de la page.', 'dashboard-hint'));
  else {
    const correct = graded.filter((attempt) => attempt.outcome === 'correct').length;
    let best = 0;
    let run = 0;
    for (const attempt of graded) {
      run = attempt.outcome === 'correct' ? run + 1 : 0;
      best = Math.max(best, run);
    }
    const answered = graded.filter((attempt) => attempt.outcome === 'correct' || attempt.outcome === 'incorrect');
    const seconds = answered.length
      ? answered.reduce((sum, attempt) => sum + (attempt.elapsed ?? 0), 0) / answered.length / 1000
      : 0;
    const tiles = [
      [graded.length, 'questions'],
      ...(aided ? [[aided, 'avec l’aide']] : []),
      [Math.round((100 * correct) / graded.length) + ' %', 'réussies'],
      [new Set(graded.map((attempt) => attempt.card)).size, 'notions vues'],
      [best, 'meilleure série'],
      [session.filter((attempt) => attempt.comboCompleted === true).length, 'combos réussis'],
      [session.reduce((sum, attempt) => sum + (attempt.precisions ?? 0), 0), 'précisions bonus'],
      [seconds ? seconds.toLocaleString('fr-FR', { maximumFractionDigits: 1 }) + ' s' : '—', 'par réponse'],
    ];
    const grid = dashboardNode('div', undefined, 'session-stats');
    for (const [value, caption] of tiles) {
      const tile = dashboardNode('div', undefined, 'session-stat');
      tile.append(dashboardNode('b', String(value)), dashboardNode('small', caption));
      grid.append(tile);
    }
    nodes.push(grid);
    // Réussite par matière, de la plus faible à la plus forte.
    const subjects = new Map();
    for (const attempt of graded) {
      const subject = cardsById.get(attempt.card).subject;
      const tally = subjects.get(subject) ?? { n: 0, ok: 0 };
      tally.n++;
      tally.ok += Number(attempt.outcome === 'correct');
      subjects.set(subject, tally);
    }
    const list = dashboardNode('div', undefined, 'session-subjects');
    for (const [subject, { n, ok }] of [...subjects].sort((a, b) => a[1].ok / a[1].n - b[1].ok / b[1].n)) {
      const row = dashboardNode('div', undefined, 'session-subject');
      row.append(
        dashboardNode('span', subject),
        dashboardNode('small', ok + ' / ' + n),
        progressBar(ok, n, subject + ' : ' + ok + ' réussies sur ' + n, 'mastery-bar'),
      );
      list.append(row);
    }
    nodes.push(dashboardNode('h3', 'Par matière', 'session-title'), list);
  }
  nodes.push(dashboardNode('h3', 'Régularité · 14 derniers jours', 'session-title'), activityStrip());
  return nodes;
}
function activityStrip() {
  const days = [];
  const today = new Date();
  today.setHours(0, 0, 0, 0);
  for (let i = 13; i >= 0; i--) {
    const day = new Date(today);
    day.setDate(day.getDate() - i);
    days.push({ start: day.getTime(), n: 0, ok: 0, label: day.toLocaleDateString('fr-FR', { weekday: 'short', day: 'numeric' }) });
  }
  const end = today.getTime() + 864e5;
  for (const attempt of sessionAttempts()) {
    if (attempt.date < days[0].start || attempt.date >= end || attempt.outcome === 'ungraded') continue;
    const day = days.findLast((d) => attempt.date >= d.start);
    day.n++;
    day.ok += Number(attempt.outcome === 'correct');
  }
  const top = Math.max(10, ...days.map((day) => day.n));
  const strip = dashboardNode('ol', undefined, 'activity');
  for (const day of days) {
    const bar = dashboardNode('li');
    const text = day.label + ' · ' + day.n + ' question' + (day.n > 1 ? 's' : '') +
      (day.n ? ' · ' + Math.round((100 * day.ok) / day.n) + ' % réussies' : '');
    bar.title = text;
    bar.setAttribute('aria-label', text);
    bar.style.setProperty('--h', String(day.n / top));
    bar.style.setProperty('--ok', String(day.n ? day.ok / day.n : 0));
    bar.append(dashboardNode('span'), dashboardNode('small', day.label.split(' ')[1] ?? ''));
    strip.append(bar);
  }
  return strip;
}

// Mémoire : où en est chaque carte dans la répétition espacée, et ce qui arrive.
function memorySummary(memory, now) {
  const counts = { due: 0, errors: 0, fading: 0, acquired: 0, aided: 0, fresh: 0 };
  for (const card of cards) {
    const state = memory.get(card.id);
    if (!state) {
      counts.fresh++;
      continue;
    }
    if (state.due <= now) counts.due++;
    const value = cardMemory(state, now);
    if (state.aided) counts.aided++;
    else if (!state.lastOk) counts.errors++;
    else if (value.green >= reviewThreshold) counts.acquired++;
    else counts.fading++;
  }
  const grid = dashboardNode('div', undefined, 'session-stats');
  for (const [value, caption, tone] of [
    [counts.due, 'à réviser maintenant', 'due'],
    [counts.acquired, 'acquises (≥ 85 % consolidées)', 'mastered'],
    [counts.fading, 'en cours de consolidation', 'learned'],
    [counts.errors, 'en erreur', 'learning'],
    ...(counts.aided ? [[counts.aided, 'vues avec l’aide', 'fresh']] : []),
    [counts.fresh, 'jamais vues', 'fresh'],
  ]) {
    const tile = dashboardNode('div', undefined, 'session-stat memory-' + tone);
    tile.append(dashboardNode('b', String(value)), dashboardNode('small', caption));
    grid.append(tile);
  }
  // Prévision : questions qui arriveront à échéance chaque jour de la semaine.
  const today = new Date(now);
  today.setHours(0, 0, 0, 0);
  const days = [...Array(7).keys()].map((i) => {
    const day = new Date(today);
    day.setDate(day.getDate() + i);
    return { start: day.getTime(), n: 0, label: i ? day.toLocaleDateString('fr-FR', { weekday: 'short' }) : 'auj.' };
  });
  for (const state of memory.values()) {
    const day = state.due <= now ? days[0] : days.findLast((d) => state.due >= d.start);
    if (day && state.due < days[6].start + 864e5) day.n++;
  }
  const top = Math.max(10, ...days.map((day) => day.n));
  const strip = dashboardNode('ol', undefined, 'activity forecast');
  for (const day of days) {
    const bar = dashboardNode('li');
    bar.title = day.label + ' · ' + day.n + ' à réviser';
    bar.setAttribute('aria-label', bar.title);
    bar.style.setProperty('--h', String(day.n / top));
    bar.append(dashboardNode('span'), dashboardNode('small', day.label));
    strip.append(bar);
  }
  return [
    dashboardNode('p', 'Chaque question pâlit avec le temps et revient quand son rappel estimé passe sous 85 %. Une erreur la colore en rouge et ramène la notion trois ou quatre questions plus tard, d’abord sous une autre forme (variante du même objectif), puis telle quelle. Une seule réussite compte peu : trois ou quatre rappels espacés rendent une notion « acquise ».', 'dashboard-hint'),
    grid,
    dashboardNode('h3', 'À réviser · 7 prochains jours', 'session-title'),
    strip,
    ...transferSummary(),
  ];
}

// Transfert : sait-on la notion, ou seulement la carte ? Réussite à la première
// rencontre d’une question sur un objectif déjà réussi ailleurs, comparée aux
// questions déjà réussies qui reviennent telles quelles ou sous une autre forme.
function transferSummary() {
  const stats = transferStats();
  const gap = transferGap(stats);
  const shown = ({ n, ok }) => (n ? percent(ok / n) : '—');
  const grid = dashboardNode('div', undefined, 'session-stats');
  for (const [tally, caption, tone] of [
    [stats.fresh, 'questions nouvelles sur des objectifs déjà réussis', 'fresh'],
    [stats.same, 'questions déjà réussies, même forme', 'mastered'],
    [stats.other, 'questions déjà réussies, autre forme', 'learned'],
  ]) {
    const tile = dashboardNode('div', undefined, 'session-stat memory-' + tone);
    tile.append(dashboardNode('b', shown(tally)), dashboardNode('small', caption + ' · ' + tally.n + ' réponse' + (tally.n > 1 ? 's' : '')));
    grid.append(tile);
  }
  const share = Math.round(formShare() * 10);
  const verdict =
    gap === null
      ? 'Écart pas encore mesurable : il faut 20 réponses dans les deux premiers groupes.'
      : gap > 0.1
        ? 'Écart de ' + Math.round(gap * 100) + ' points : tu reconnais les cartes mieux que tu ne sais les notions. Le jeu pose plus de révisions sous une autre forme.'
        : 'Écart de ' + Math.round(gap * 100) + ' points : ce que tu apprends se transfère bien aux questions nouvelles.';
  return [
    dashboardNode('h3', 'Transfert · questions nouvelles contre questions déjà vues', 'session-title'),
    dashboardNode('p', 'Un réseau de neurones trop entraîné sur ses exemples réussit moins bien les questions nouvelles. Les examinateurs posent des questions que tu n’as jamais vues : une notion bien apprise se réussit aussi sous une autre forme (réponse à écrire, propositions jugées une à une, paire dans l’autre sens). Aujourd’hui, ' + share + ' révisions sur 10 de QRU, QRM, appariements et tris sont posées sous une autre forme.', 'dashboard-hint'),
    grid,
    dashboardNode('p', verdict, 'dashboard-hint'),
  ];
}

// Rangs façon parties classées : sept grades, divisés en III, II, I. Les seuils
// portent sur la maîtrise pondérée (0-100 %), serrés au début pour que la
// progression se sente dès les premières parties. On peut aussi redescendre.
const rankTiers = [
  { name: 'Externe', color: '#d39a6a', steps: [0, 1, 2.5] },
  { name: 'Interne', color: '#c9d4e6', steps: [5, 8, 12] },
  { name: 'Chef de clinique', color: '#f5d27a', steps: [16, 21, 27] },
  { name: 'Praticien hospitalier', color: '#58e2a9', steps: [33, 40, 47] },
  { name: 'Professeur', color: '#7cc7ff', steps: [55, 62, 70] },
  { name: 'Doyen', color: '#c79bff', steps: [78, 85] },
  { name: 'Major des EDN', color: '#ff8fd0', steps: [92] },
];
const roman = ['I', 'II', 'III'];
const rankSteps = rankTiers.flatMap((tier, tierIndex) =>
  tier.steps.map((threshold, i) => ({
    threshold: threshold / 100,
    tier,
    tierIndex,
    chevrons: i + 1,
    label: tier.steps.length > 1 ? tier.name + ' ' + roman[tier.steps.length - 1 - i] : tier.name,
  })),
).map((step, index, all) => ({ ...step, index, next: all[index + 1] }));
const rankFor = (value) => rankSteps.findLast((step) => value >= step.threshold - 1e-9);
// Écusson : bouclier à la couleur du grade, un chevron par division franchie.
function rankEmblem(step, size = 40) {
  const ns = 'http://www.w3.org/2000/svg';
  const svg = document.createElementNS(ns, 'svg');
  svg.setAttribute('viewBox', '0 0 40 46');
  svg.setAttribute('width', size);
  svg.setAttribute('height', Math.round(size * 1.15));
  svg.setAttribute('aria-hidden', 'true');
  svg.classList.add('rank-emblem');
  svg.style.setProperty('--tier', step.tier.color);
  const shield = document.createElementNS(ns, 'path');
  shield.setAttribute('d', 'M20 2 37 8v14c0 11-7.5 18.5-17 22C10.5 40.5 3 33 3 22V8z');
  shield.setAttribute('class', 'rank-shield');
  svg.append(shield);
  for (let i = 0; i < step.chevrons; i++) {
    const chevron = document.createElementNS(ns, 'path');
    const y = 30 - i * 7;
    chevron.setAttribute('d', 'M11 ' + y + 'l9-6 9 6');
    chevron.setAttribute('class', 'rank-chevron');
    svg.append(chevron);
  }
  if (step.tierIndex >= 5) {
    const star = document.createElementNS(ns, 'path');
    star.setAttribute('d', 'M20 7l1.8 3.6 4 .6-2.9 2.8.7 4-3.6-1.9-3.6 1.9.7-4-2.9-2.8 4-.6z');
    star.setAttribute('class', 'rank-star');
    svg.append(star);
  }
  return svg;
}
// Notes et classement estimés. La note sur 20 suit la maîtrise pondérée :
// une question tombe sur un objectif selon sa probabilité, et on y répond juste
// avec la probabilité de rappel estimée.
// Le CNG ne publie ni moyenne ni distribution des notes. Seul repère public :
// en 2023, 87,5 % des présents (7 140 / 8 161) ont atteint 14/20 au rang A
// (CNG, repris par la CNCEM, AG du 4 novembre 2024). On suppose des notes
// normales d’écart-type 1,4/20 et on cale la moyenne sur ce taux de réussite.
const validationThreshold = 0.7; // 14/20 au rang A pour valider les EDN
const cohortSd = 0.07;
const cohorts = {
  2023: { label: 'EDN 2023', candidates: 8161, passRankA: 0.875, note: '8 161 présents, 87,5 % au-dessus de 14/20 au rang A (CNG)' },
  2024: { label: 'EDN 2024', candidates: 9525, passRankA: 0.875, note: '≈ 9 525 candidats (chiffre non officiel), taux de réussite 2023 reporté' },
};
let cohortYear = '2023';
try {
  if (cohorts[localStorage.getItem('edn-sprint-cohorte')]) cohortYear = localStorage.getItem('edn-sprint-cohorte');
} catch {}
const cohort = () => {
  const data = cohorts[cohortYear];
  // P(note ≥ 0,7) = passRankA ⇒ moyenne = 0,7 + z · σ, avec z tel que Φ(−z) = 1 − passRankA.
  let low = 0, high = 4;
  for (let i = 0; i < 40; i++) {
    const mid = (low + high) / 2;
    if (1 - normalCdf(-mid) < data.passRankA) low = mid;
    else high = mid;
  }
  return { ...data, mean: validationThreshold + low * cohortSd, sd: cohortSd };
};
function normalCdf(z) {
  const t = 1 / (1 + 0.2316419 * Math.abs(z));
  const d = 0.3989423 * Math.exp((-z * z) / 2);
  const tail = d * t * (0.3193815 + t * (-0.3565638 + t * (1.781478 + t * (-1.821256 + t * 1.330274))));
  return z > 0 ? 1 - tail : tail;
}
// Part des candidats qui font mieux : « top X % » (indépendant de l’effectif).
const topShare = (value) => 1 - normalCdf((value - cohort().mean) / cohort().sd);
const estimatedRank = (value) => Math.max(1, Math.round(cohort().candidates * topShare(value)));
const formatTop = (share) =>
  'Top ' + (share < 0.01 ? '< 1' : share > 0.995 ? '100' : Math.round(share * 100)) + ' %';
const grade = (value) => (value * 20).toLocaleString('fr-FR', { minimumFractionDigits: 1, maximumFractionDigits: 1 });
const decimalPercent = (value) =>
  (value * 100).toLocaleString('fr-FR', { minimumFractionDigits: 1, maximumFractionDigits: 1 }) + ' %';

// Montées et descentes : comparées à l’état d’avant la réponse, jamais à l’ouverture.
let rankBaseline = null;
let hudRank = null;
// Matière → thème (pictogramme et couleur) pour les annonces de grade.
const subjectTheme = new Map(cards.map((card) => [card.subject, card.theme]));
let rankWatch = null;
function resetRankBaseline() {
  rankBaseline = null;
}
function watchRank(subject) {
  rankWatch = subject;
}
function subjectObjectives(name) {
  const ids = dashboardSubjects.get(name);
  if (!ids) return [];
  return [...ids].flatMap((id) => dashboardItems.get(id).objectives);
}

function renderMasteryHeader() {
  const all = scopedItems().flatMap((item) => item.objectives);
  const total = objectivesMemory(all);
  const rankA = objectivesMemory(all.filter((objective) => objective.rank === 'A'));
  const rankB = objectivesMemory(all.filter((objective) => objective.rank === 'B'));
  const step = rankFor(total.green);
  const next = step.next;
  const head = dashboardNode('div', undefined, 'mastery-head');
  head.style.setProperty('--tier', step.tier.color);
  const title = dashboardNode('div', undefined, 'mastery-title');
  const name = dashboardNode('div', undefined, 'mastery-name');
  name.append(dashboardNode('small', 'Grade · maîtrise des EDN'), dashboardNode('strong', step.label));
  title.append(rankEmblem(step, 46), name, dashboardNode('b', decimalPercent(total.green)));
  const big = memoryBar(total, 'Maîtrise totale : ');
  big.classList.add('mbar-big');
  // Repères des divisions sur la grande barre.
  for (const mark of rankSteps.slice(1)) {
    const tick = dashboardNode('i', undefined, 'mbar-tick');
    tick.style.left = mark.threshold * 100 + '%';
    tick.title = mark.label;
    big.append(tick);
  }
  head.append(title, big);
  const toNext = next ? (total.green - step.threshold) / (next.threshold - step.threshold) : 1;
  const progress = dashboardNode('div', undefined, 'rank-progress');
  const nextBar = dashboardNode('span');
  nextBar.style.width = Math.max(0, Math.min(1, toNext)) * 100 + '%';
  progress.append(nextBar);
  head.append(
    dashboardNode('small', next
      ? 'Vers ' + next.label + ' (' + percent(next.threshold) + ') · ' + percent(Math.max(0, toNext)) + ' du chemin'
      : 'Grade maximal atteint', 'mastery-sub'),
    progress,
  );
  // Notes estimées et classement.
  const scores = dashboardNode('div', undefined, 'mastery-scores');
  const validated = rankA.green >= validationThreshold;
  for (const [value, caption, extra] of [
    [grade(total.green) + ' / 20', 'note estimée'],
    [grade(rankA.green) + ' / 20', 'rang A · ' + (validated ? 'validé' : 'validation à 14 / 20'), validated ? 'ok' : 'gate'],
    [grade(rankB.green) + ' / 20', 'rang B'],
    [formatTop(topShare(total.green)), '≈ rang ' + estimatedRank(total.green).toLocaleString('fr-FR') + ' / ' + cohort().candidates.toLocaleString('fr-FR'), 'cohort'],
  ]) {
    const tile = dashboardNode('div', undefined, 'mastery-score' + (extra ? ' ' + extra : ''));
    tile.append(dashboardNode('b', value), dashboardNode('small', caption));
    scores.append(tile);
  }
  // Choix de la promotion de référence pour le classement.
  const cohortTile = scores.querySelector('.cohort');
  const select = document.createElement('select');
  select.className = 'cohort-select';
  select.setAttribute('aria-label', 'Promotion de référence');
  for (const [year, data] of Object.entries(cohorts)) select.append(new Option(data.label, year, false, year === cohortYear));
  select.onchange = () => {
    cohortYear = select.value;
    try {
      localStorage.setItem('edn-sprint-cohorte', cohortYear);
    } catch {}
    renderMasteryHeader();
  };
  cohortTile.append(select);
  head.append(scores);
  const ranks = dashboardNode('div', undefined, 'mastery-ranks');
  for (const [label, memory, gate] of [['Rang A', rankA, true], ['Rang B', rankB, false]]) {
    const row = dashboardNode('div', undefined, 'mastery-rank');
    const bar = memoryBar(memory, label + ' : ');
    if (gate) {
      const line = dashboardNode('i', undefined, 'mbar-gate');
      line.style.left = validationThreshold * 100 + '%';
      line.title = 'Seuil de validation : 70 % du rang A (14 / 20)';
      bar.append(line);
    }
    row.append(dashboardNode('strong', label + ' · ' + rankFor(memory.green).label), dashboardNode('small', memoryCaption(memory)), bar);
    ranks.append(row);
  }
  head.append(ranks);
  head.append(dashboardNode('small', 'Note : maîtrise pondérée par la probabilité aux EDN, × 20. Classement : le CNG ne publie pas la distribution des notes ; « top X % » suppose des notes normales (écart-type 1,4/20) calées sur le seul repère public, ' + cohort().note + ', soit une moyenne d’environ ' + grade(cohort().mean) + ' / 20. La mémoire pâlit avec le temps : on peut redescendre.', 'mastery-sub fine'));
  el('mastery').replaceChildren(head);

  // Badge permanent en haut de page.
  const badge = el('playerBadge');
  badge.style.setProperty('--tier', step.tier.color);
  badge.replaceChildren(rankEmblem(step, 22), dashboardNode('span', step.label), dashboardNode('small', decimalPercent(total.green)));
  badge.title = 'Note estimée ' + grade(total.green) + ' / 20 · rang A ' + grade(rankA.green) + ' / 20';
  // Grade dans l’affichage de jeu : la barre avance vers la division suivante.
  hudRank = { step, next, toNext: Math.max(0, Math.min(1, toNext)), green: total.green };
  const hud = el('gradeMetric');
  hud.style.setProperty('--tier', step.tier.color);
  el('grade').replaceChildren(rankEmblem(step, 18), dashboardNode('span', step.label));
  el('gradeNext').replaceChildren('Grade', dashboardNode('span', next ? ' · ' + percent(hudRank.toNext) + ' vers ' + next.label : ' maximal', 'grade-to'));
  el('gradeBar').style.width = hudRank.toNext * 100 + '%';
  hud.title = 'Maîtrise des EDN ' + decimalPercent(total.green) + (next ? ' · prochaine division à ' + percent(next.threshold) : '');

  // Montée ou descente depuis la dernière réponse.
  const current = { total: step, gate: validated, subjects: new Map() };
  if (rankWatch) current.subjects.set(rankWatch, rankFor(objectivesMemory(subjectObjectives(rankWatch)).green));
  if (rankBaseline && rankWatch) {
    const before = rankBaseline;
    let event = null;
    if (step.index !== before.total.index)
      event = { up: step.index > before.total.index, step, scope: 'Grade global', value: total.green };
    else if (validated !== before.gate)
      event = { up: validated, step: rankFor(rankA.green), scope: 'Rang A', value: rankA.green,
        headline: validated ? 'Rang A validé' : 'Rang A sous 14 / 20' };
    else {
      const was = before.subjects.get(rankWatch);
      const now = current.subjects.get(rankWatch);
      // Par matière, seuls les changements de grade (pas de division) sont annoncés.
      if (was && now && was.tierIndex !== now.tierIndex)
        event = { up: now.tierIndex > was.tierIndex, step: now, scope: rankWatch, value: objectivesMemory(subjectObjectives(rankWatch)).green };
    }
    if (event) announceRank(event);
  }
  // Mémorise le grade de chaque matière pour la prochaine comparaison.
  const subjectsAll = new Map();
  for (const name of dashboardSubjects.keys()) subjectsAll.set(name, rankFor(objectivesMemory(subjectObjectives(name)).green));
  rankBaseline = { total: step, gate: validated, subjects: subjectsAll };
  rankWatch = null;
}
