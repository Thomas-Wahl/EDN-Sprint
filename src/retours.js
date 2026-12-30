'use strict';

// Retours du joueur, communs au jeu, aux cours et à tous les mini-jeux : un drapeau
// ouvre une fiche (de quoi il s’agit, pourquoi, un mot si l’on veut). Le jeu note
// lui-même où l’on en est. Rien n’est envoyé : les retours se copient depuis la
// fiche, ou depuis l’onglet « À corriger » du jeu principal.
//
// Un jeu appelle createFeedback une fois, après son écran de pause. Voir PASSATION.md.
const feedbackKey = 'edn-sprint-retours';
const feedbackReasons = ['Erreur médicale', 'Pas clair', 'Trop facile', 'Trop dur', 'Bug', 'Idée', 'J’aime'];

// Relu à chaque fois : un cours ou un mini-jeu s’ouvre souvent dans un autre onglet.
let feedbackMemory = [];
function readFeedback() {
  try {
    const kept = JSON.parse(localStorage.getItem(feedbackKey) ?? '[]');
    if (Array.isArray(kept)) return kept.filter((entry) => typeof entry?.jeu === 'string');
  } catch {}
  return feedbackMemory;
}
function writeFeedback(list) {
  feedbackMemory = list;
  try {
    localStorage.setItem(feedbackKey, JSON.stringify(list));
    return true;
  } catch {
    return false;
  }
}
const newFeedback = () => readFeedback().filter((entry) => !entry.copie);
const removeFeedback = (id) => writeFeedback(readFeedback().filter((entry) => entry.id !== id));
// Copié : gardé à part, au cas où la copie se perdrait, mais plus remis dans la liste.
const markFeedback = (ids, copie) =>
  writeFeedback(readFeedback().map((entry) => (ids.includes(entry.id) ? { ...entry, copie } : entry)));

const oneLine = (text) => String(text ?? '').replace(/\u00ad/g, '').replace(/\s+/g, ' ').trim();
const feedbackWhere = (entry) => [entry.jeu, entry.famille, entry.niveau].filter(Boolean).join(' · ');
function feedbackLine(entry) {
  return [
    '- ' + feedbackWhere(entry) + (entry.motifs?.length ? ' [' + entry.motifs.join(', ') + ']' : ''),
    entry.numero,
    entry.carte ? '« ' + entry.carte + ' »' : 'tout le jeu',
    entry.phrase && 'à l’écran : ' + entry.phrase,
    entry.note && 'commentaire : ' + entry.note,
    entry.page + ', ' + new Date(entry.date).toLocaleString('fr-FR', { dateStyle: 'short', timeStyle: 'short' }),
  ].filter(Boolean).map(oneLine).join(' :: ');
}
const feedbackText = (list) =>
  ['EDN Sprint · retours sur les jeux · ' + new Date().toLocaleDateString('fr-FR'), '', ...list.map(feedbackLine)].join('\n');

// Vrai si le texte est dans le presse-papiers ; sinon (page ouverte par double-clic),
// il devient un fichier.
async function copyOrSave(text, filename) {
  try {
    await navigator.clipboard.writeText(text);
    return true;
  } catch {
    const url = URL.createObjectURL(new Blob([text], { type: 'text/plain' }));
    const link = document.createElement('a');
    link.href = url;
    link.download = filename;
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 3000);
    return false;
  }
}

const flagIcon =
  '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 21V4h12l-3 4.5L18 13H6" /></svg>';

// place : où poser le drapeau (rien : le jeu a déjà le sien, il appelle la fonction rendue).
// pause(oui) : arrête ou relance la partie. card() : ce qui est à l’écran, en quelques mots,
// ou { label, key, answered, detail } : key distingue deux cartes de même nom, answered dit
// que la correction est affichée, detail remplace label dans le retour copié. says : où le jeu écrit ses phrases. reportCard(motifs, note, key) :
// le jeu garde lui-même un retour sur une carte, ou rend son numéro pour le laisser à la
// fiche. copy : { count, run } remplace la copie des seuls retours.
const justShown = 4000;
// Vrai tant qu’une carte attend sa réponse (sigles.js masque alors les sens qui la donneraient).
let cardOpen = () => false;
function createFeedback({ place, name, pause, card, says, reportCard, copy }) {
  const make = (tag, className, text) => {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text) node.textContent = text;
    if (tag === 'button') node.type = 'button';
    return node;
  };
  const wording = (selector) => oneLine(document.querySelector(selector)?.textContent);
  const game = name ?? document.title.split(' · ')[0];

  // Les deux dernières cartes : on remarque souvent une erreur quand la suivante est
  // déjà là. La phrase est celle que le jeu a dite pendant la carte, correction comprise.
  let seen = [];
  let stale = '';
  function look() {
    const now = card?.() || '';
    const label = oneLine(now.label ?? now);
    const key = now.key ?? label;
    const phrase = says ? wording(says) : '';
    if (label && key !== seen[0]?.key) {
      stale = seen[0]?.phrase ?? '';
      seen = [{ label, key, phrase: '', since: Date.now() }, ...seen].slice(0, 2);
    }
    if (seen[0] && label && phrase && phrase !== stale) seen[0].phrase = phrase;
    if (seen[0] && label) Object.assign(seen[0], { label, detail: now.detail });
    if (seen[0] && label) seen[0].answered = now.answered ?? /^([✓✗]|Trop tard)/.test(seen[0].phrase);
    return label;
  }
  if (card) setInterval(look, 250);
  if (card) cardOpen = () => Boolean(look()) && !seen[0].answered;

  const sheet = make('dialog', 'retour-fiche');
  sheet.setAttribute('aria-label', 'Donner un retour');
  const form = make('form');
  form.method = 'dialog';
  sheet.append(form);
  document.body.append(sheet);
  let paused = false;

  const copyButton = () => {
    const list = newFeedback();
    const count = copy ? copy.count() : list.length;
    if (!count) return [];
    const button = make('button', 'retour-copier', count > 1 ? 'Copier mes ' + count + ' retours' : 'Copier mon retour');
    button.onclick = async () => {
      button.disabled = true;
      const copied = copy ? await copy.run() : await copyOrSave(feedbackText(list), 'edn-sprint-retours.txt');
      if (!copy) markFeedback(list.map((entry) => entry.id), Date.now());
      button.textContent = copied ? 'Copié · à coller dans ton projet Claude' : 'Enregistré dans un fichier';
    };
    return [button];
  };

  function choices(labels, multiple, onchange, first = 0) {
    const group = make('div', 'retour-choix');
    group.setAttribute('role', 'group');
    group.append(
      ...labels.map((label, index) => {
        const button = make('button', '', label);
        button.setAttribute('aria-pressed', String(!multiple && index === first));
        button.onclick = () => {
          const on = multiple ? button.getAttribute('aria-pressed') !== 'true' : true;
          if (!multiple) for (const other of group.children) other.setAttribute('aria-pressed', 'false');
          button.setAttribute('aria-pressed', String(on));
          onchange?.();
        };
        return button;
      }),
    );
    return { group, picked: () => [...group.children].flatMap((button, i) => (button.getAttribute('aria-pressed') === 'true' ? [i] : [])) };
  }

  function ask() {
    const current = look();
    const cards = [...seen];
    // Entre deux parties, le retour porte d’abord sur le jeu.
    const targets = current ? [...cards, null] : [null, ...cards];
    // Appui juste après un changement de carte : il visait sans doute la précédente.
    const late = current && seen[1] && !seen[0].answered && Date.now() - seen[0].since < justShown;
    const target = choices(targets.map((entry) => entry?.label ?? 'Tout le jeu'), false, () => (save.disabled = empty()), late ? 1 : 0);
    targets.forEach((entry, i) => {
      if (entry) target.group.children[i].prepend(make('small', '', current && entry === seen[0] ? 'En cours' : 'Précédente'));
    });
    target.group.classList.add('retour-cible');
    target.group.setAttribute('aria-label', 'Sur quoi porte le retour');
    const why = choices(feedbackReasons, true, () => (save.disabled = empty()));
    why.group.setAttribute('aria-label', 'Pourquoi');
    const note = make('textarea');
    note.rows = 2;
    note.maxLength = 1000;
    note.placeholder = 'Un mot de plus, si tu veux';
    note.setAttribute('aria-label', 'Commentaire');
    // Une carte peut se signaler sans dire pourquoi ; tout le jeu, non.
    const empty = () => !targets[target.picked()[0]] && !why.picked().length && !note.value.trim();
    note.oninput = () => (save.disabled = empty());
    const save = make('button', 'primary', 'Noter');
    save.type = 'submit';
    save.disabled = empty();
    const close = make('button', 'retour-fermer', '×');
    close.setAttribute('aria-label', 'Fermer sans rien noter');
    close.onclick = () => sheet.close();
    const row = make('div', 'retour-bas');
    row.append(save, ...copyButton());
    form.onsubmit = (event) => {
      event.preventDefault();
      if (empty()) return;
      const chosen = targets[target.picked()[0]];
      const motifs = why.picked().map((i) => feedbackReasons[i]);
      const comment = note.value.trim();
      let kept = true;
      const ref = chosen && reportCard?.(motifs, comment, chosen.key);
      if (!chosen || !reportCard || ref)
        kept = writeFeedback([
          ...readFeedback(),
          {
            id: Date.now().toString(36) + Math.random().toString(36).slice(2, 6),
            date: Date.now(),
            jeu: game,
            famille: wording('#famille') || undefined,
            niveau: wording('#nomNiveau').replace(game + ' · ', '') || undefined,
            carte: chosen?.detail ?? chosen?.label,
            numero: ref || undefined,
            phrase: chosen?.phrase || undefined,
            motifs,
            note: comment || undefined,
            page: location.pathname.split('/').slice(-2).join('/') + location.search,
          },
        ]);
      thank(kept);
    };
    form.replaceChildren(close, make('h2', '', 'Un retour ?'), target.group, why.group, note, row);
  }
  function thank(kept) {
    const done = make('button', 'primary', paused ? 'Reprendre' : 'Fermer');
    done.onclick = () => sheet.close();
    const row = make('div', 'retour-bas');
    row.append(done, ...copyButton());
    const status = make('h2', '', '✓ C’est noté');
    status.setAttribute('role', 'status');
    form.replaceChildren(
      status,
      make('p', '', kept
        ? 'Continue à jouer : tu copieras tout d’un coup, ici ou dans l’onglet « À corriger » du jeu principal.'
        : 'Ton navigateur n’a rien pu enregistrer : copie ce retour avant de fermer la page.'),
      row,
    );
    done.focus();
  }

  const pauseShown = () => Boolean(document.querySelector('.pause-screen:not([hidden])'));
  function open() {
    if (sheet.open) return;
    // La carte est lue avant la pause, qui peut changer l’écran.
    ask();
    const already = pauseShown();
    pause?.(true);
    paused = !already && pauseShown();
    // La couleur de la matière en cours, posée sur le jeu et non sur la page.
    const arena = document.querySelector('.arena');
    if (arena) sheet.style.setProperty('--accent', getComputedStyle(arena).getPropertyValue('--accent'));
    sheet.showModal();
    form.querySelector('.primary:enabled')?.focus();
  }
  sheet.addEventListener('close', () => {
    if (document.activeElement === flag) flag?.blur();
    if (paused) pause(false);
    paused = false;
  });
  // Un appui à côté ferme la fiche tant que rien n’y est écrit.
  sheet.addEventListener('pointerdown', (event) => {
    if (event.target === sheet && !form.querySelector('textarea')?.value && !form.querySelector('.retour-choix:not(.retour-cible) [aria-pressed="true"]')) {
      event.preventDefault();
      sheet.close();
    }
  });
  // Fiche ouverte, les raccourcis du jeu se taisent.
  addEventListener('keydown', (event) => sheet.open && event.stopPropagation(), true);

  let flag;
  if (place) {
    flag = make('button', 'icon-control retour-drapeau');
    flag.innerHTML = flagIcon;
    flag.setAttribute('aria-label', 'Donner un retour');
    flag.title = 'Donner un retour (R)';
    flag.onclick = open;
    place.append(flag);
    document.addEventListener('keydown', (event) => {
      if (event.key.toLowerCase() !== 'r' || event.ctrlKey || event.metaKey || event.altKey || event.repeat) return;
      event.preventDefault();
      open();
    });
  }
  return open;
}
