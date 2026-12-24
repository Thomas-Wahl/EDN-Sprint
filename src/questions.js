'use strict';

// Prépare les index des cartes et assemble les indices, avec un indice discriminant obligatoire par variante.

// Calcul long découpé en petites étapes (chaque « yield » en termine une). Il
// avance pendant les temps libres (warmUp, game.js) ; appelé sans échéance, il
// va au bout tout de suite. Retourne true quand il est fini.
function inSteps(work) {
  const steps = work();
  let done = false;
  return (deadline = Infinity) => {
    while (!done && (deadline === Infinity || performance.now() < deadline)) done = steps.next().done;
    return done;
  };
}
const pick = (options) => options[Math.floor(Math.random() * options.length)];
// Gabarits d’énoncé des mini-cas : « {a|b} » tire une formulation, « {55-75} »
// un entier, « {7,05-7,20} » un décimal au même nombre de décimales. Les
// accolades s’emboîtent : « {Jeune femme|Femme de {19-34} ans} sous pilule ».
// Les détails qui ne décident pas de la réponse changent à chaque affichage :
// le joueur retient le raisonnement, pas la carte (tools/gabarits.py).
// draw = false : première formulation et plages « a–b » (listes du tableau de bord).
const templateGroup = /\{([^{}]*)\}/;
const templateRange = /^(\d+(?:,\d+)?)-(\d+(?:,\d+)?)$/;
function fillTemplate(text, draw = true) {
  if (!text?.includes('{')) return text;
  let out = text;
  for (let guard = 0; guard < 64 && templateGroup.test(out); guard++) {
    out = out.replace(templateGroup, (_, body) => {
      const range = body.match(templateRange);
      if (!range) return draw ? pick(body.split('|')) : body.split('|')[0];
      const digits = Math.max(...range.slice(1).map((v) => (v.split(',')[1] ?? '').length));
      const [low, high] = range.slice(1).map((v) => Math.round(parseFloat(v.replace(',', '.')) * 10 ** digits));
      const show = (n) => (n / 10 ** digits).toFixed(digits).replace('.', ',');
      return draw ? show(low + Math.floor(Math.random() * (high - low + 1))) : show(low) + '–' + show(high);
    });
  }
  return out;
}
const answerKinds = {
  recall: 'Question',
  action: 'Prise en charge',
  exam: 'Examen',
  imaging: 'Imagerie',
  time: 'Délai',
  diagnosis: 'Diagnostic',
  methodology: 'Méthodologie',
  treatment: 'Traitement',
  procedure: 'Geste',
  pressure: 'Pression artérielle',
  technique: 'Technique de mesure',
  count: 'Quantité',
  order: 'Ordre des gestes',
  signs: 'Signes à reconnaître',
  value: 'Valeur chiffrée',
  prevention: 'Prévention',
  match: 'Associations',
  sort: 'Classement',
  truefalse: 'Vrai ou faux',
  interval: 'Plage de valeurs',
};

const itemByObjective = new Map(ednProgramme.objectives.map(([id, item]) => [id, item]));
const cards = ednGraph.concepts.map((node) => ({
  ...node,
  idNode: node.id,
  id: node.history,
  item: itemByObjective.get(node.objective),
  subject: themes[node.theme].label,
}));
// L’étiquette de la piste annonce ce que l’on cherche : la case de la notion
// attendue (médicament, germe, score…), précisée par la modalité de réponse.
const kindLabels = {
  maladies: 'Diagnostic',
  etiologies: 'Cause ou facteur de risque',
  complications: 'Complication',
  signes: 'Signe clinique',
  scores: 'Score ou critère',
  biologie: 'Examen biologique',
  imagerie: 'Imagerie ou exploration',
  medicaments: 'Médicament',
  'prises-en-charge': 'Prise en charge',
  germes: 'Germe ou toxique',
  seuils: 'Valeur',
  mecanismes: 'Mécanisme ou anatomie',
  'sante-publique': 'Santé publique et droit',
  methodologie: 'Méthodologie',
};
// Clé de comparaison sans accents ni ponctuation (reponses.js n’est pas encore chargé).
const labelKey = (text) =>
  text.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
const kindByCard = new Map();
const kindByLabel = new Map();
for (const notion of ednProgramme.notions) {
  for (const id of notion.cards) kindByCard.set(id, notion.kind);
  kindByLabel.set(labelKey(notion.label), notion.kind);
}
function answerTypeLabel(kind, input, answers = []) {
  const unit = input?.fields?.[0]?.unit ?? input?.field?.unit;
  if (input?.mode === 'range' || input?.mode === 'interval') {
    // Une « unité » qui compte des objets (critères, points…) annonce un nombre, pas une mesure.
    if (/^(crit|point|paire|sympt|signe|stade|item|dose|prise|facteur|classe|grade|niveau|organe|enfant|cycle|vaccin|injection)/i.test(unit ?? ''))
      return /^(stade|grade|niveau|classe)/i.test(unit) ? unit[0].toUpperCase() + unit.slice(1) : 'Nombre de ' + unit;
    return unit ? 'Valeur · ' + unit : 'Valeur';
  }
  // La forme de la réponse attendue prime quand elle est sans ambiguïté.
  const first = answers[0] ?? '';
  const shape =
    /^(tous les|toutes les|chaque|[àa] \d|\d+ ?(h|heures?|jours?|j|semaines?|mois|ans?)\b|dans les \d)/i.test(first)
      ? 'Délai ou fréquence'
      : /^(irm|scanner|tdm|tep|[ée]chographie|[ée]cho-?doppler|radiographie|mammographie|angio-?(irm|scanner|tdm|graphie)|art[ée]riographie|coronarographie|fibroscopie|coloscopie|endoscopie|eeg|emg|scintigraphie)/i.test(first)
        ? kindLabels.imagerie
        : null;
  const base = shape ?? kindLabels[kind] ?? answerKinds[input?.mode] ?? 'Notion de cours';
  if (input?.mode === 'single') return base + ' · 1 réponse';
  if (input?.mode === 'multi') {
    const count = input.options.filter((option) => option.correct).length;
    return base + ' · ' + count + ' réponses';
  }
  if (input?.mode === 'match') return base + ' · associations';
  if (input?.mode === 'sort') return base + ' · classement';
  if (input?.mode === 'order') return base + ' · ordre';
  if (input?.mode === 'truefalse') return base + ' · vrai ou faux';
  return base;
}
for (const card of cards) card.type = answerTypeLabel(kindByCard.get(card.id), card.input, card.answers);
// Précision bonus : la case est déduite de la réponse quand elle correspond à une notion connue.
// Sinon, l’intitulé de la précision dit ce qu’elle demande ; à défaut, la case de la carte mère.
const promptKinds = [
  [/mol[ée]cule|traitement|antibio|m[ée]dicament|antidote|vaccin|posologie|dose|anticoag|th[ée]rapeutique/i, 'medicaments'],
  [/germe|bact[ée]rie|virus|agent|parasite|champignon|toxique/i, 'germes'],
  [/score|crit[èe]re|classification|stade|grade|[ée]chelle/i, 'scores'],
  [/imagerie|scanner|irm|[ée]chographie|radio|tdm|ecg|eeg|endoscopie|fibroscopie|examen de r[ée]f[ée]rence/i, 'imagerie'],
  [/dosage|biolog|marqueur|anticorps|s[ée]rologie|bilan|ponction|analyse/i, 'biologie'],
  [/seuil|valeur|d[ée]lai|dur[ée]e|taux|combien|nombre|[âa]ge/i, 'seuils'],
  [/complication|risque de/i, 'complications'],
  [/signe|sympt[ôo]me|clinique/i, 'signes'],
  [/cause|[ée]tiologie|facteur|m[ée]canisme d[’']acquisition/i, 'etiologies'],
  [/m[ée]canisme|physiopath|anatom|cible|enzyme|r[ée]cepteur|g[èe]ne|transmission/i, 'mecanismes'],
  [/diagnostic|maladie|syndrome|pathologie/i, 'maladies'],
  [/prise en charge|geste|mesure|conduite|chirurgie|intervention|orientation/i, 'prises-en-charge'],
];
function precisionTypeLabel(step, card) {
  const kind =
    (step.answers ?? []).map((answer) => kindByLabel.get(labelKey(answer))).find(Boolean) ??
    promptKinds.find(([pattern]) => pattern.test(step.prompt ?? ''))?.[1] ??
    kindByCard.get(card?.id);
  return 'Précision · ' + answerTypeLabel(kind, step.input, step.answers);
}
const cardsById = new Map(cards.map((card) => [card.id, card]));
// Ces identifiants restent importables pour préserver les scores historiques.
const retiredCardIds = new Set([
  ...ednProgramme.objectives.filter(([, item]) => item !== 'lca').map(([id]) => 'prog-' + id),
  'lca-rd', 'lca-rr', 'lca-rrr', 'lca-nnt', 'lca-or', 'edn-lca-synonymes-or', 'edn-045-fmr1-test',
  // Cartes supprimées lors des révisions de la banque (data/retirees.json).
  ...ednProgramme.retired,
]);

const cuesById = new Map(ednGraph.cues.map((cue) => [cue.id, cue]));
const incoming = new Map();
for (const edge of ednGraph.clueEdges) {
  if (!incoming.has(edge.target)) incoming.set(edge.target, []);
  incoming.get(edge.target).push({ ...edge, cue: cuesById.get(edge.source) });
}
const answerCatalog = Object.fromEntries(
  Object.entries(ednGraph.lexicon).map(([kind, words]) => [
    kind,
    [
      ...new Set([
        ...words,
        ...cards
          .filter((card) => card.category === kind && !card.input)
          .flatMap((card) => card.answers),
      ]),
    ],
  ]),
);

// La balise initiale fixe le contexte. Tous les indices de la carte défilent,
// dans un ordre et des formulations tirés au sort ; l’indice discriminant vient
// en dernier. La distance de la manche s’allonge avec leur nombre.
const shuffled = (list) => {
  const copy = [...list];
  for (let i = copy.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
};
function makeVariant(card, previous) {
  const edges = incoming.get(card.idNode);
  const anchor = edges.find((edge) => edge.relation === 'discriminant').cue;
  const pool = edges.filter((edge) => edge.relation === 'signe').map((edge) => edge.cue);
  const opening = {
    id: 'opening',
    label: card.opening.label,
    text: card.opening.context,
    icon: themes[card.theme].emblem,
  };
  let variant;
  for (let attempt = 0; attempt < 8; attempt++) {
    const clues = [
      { ...opening, text: fillTemplate(opening.text) },
      ...shuffled(pool).map((cue) => ({ id: cue.id, text: pick(cue.forms), icon: cue.icon })),
      { id: anchor.id, text: pick(anchor.forms), icon: anchor.icon },
    ];
    // La clé ignore le tirage du gabarit : elle compare l’ordre et les formulations des indices.
    variant = { clues, key: JSON.stringify([opening, ...clues.slice(1)]) };
    if (!previous.includes(variant.key)) break;
  }
  return { ...card, ...variant };
}
