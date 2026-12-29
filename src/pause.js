'use strict';

// Écran de pause commun au jeu et à tous les mini-jeux : le voile, le gros
// bouton pour reprendre, « Quitter la partie ». Chaque jeu le pose sur sa scène
// et dit comment reprendre et comment quitter. Dans les cours et les mini-jeux,
// sortiesPause (mini-jeux/navigation.js) remplace ce bouton par deux sorties :
// revenir au début du jeu, ou aller droit à sa matière ; et ajoute l'interrupteur
// de l'aide. L'aspect est celui de l'écran de
// départ (.launch-overlay et .play-disc dans pause.css). Le bouton du pupitre,
// s'il est donné, devient « Reprendre » pendant la pause.
function createPauseScreen(scene, { resume, quit, button }) {
  const screen = document.createElement('div');
  screen.className = 'launch-overlay pause-screen';
  screen.hidden = true;
  screen.innerHTML =
    '<button class="play-disc" type="button" aria-label="Reprendre la partie">' +
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 4v16l13-8z" /></svg></button>' +
    '<strong>Pause</strong><button type="button">Quitter la partie</button>';
  const [resumeButton, quitButton] = screen.querySelectorAll('button');
  resumeButton.onclick = resume;
  quitButton.onclick = quit;
  const exits = typeof sortiesPause === 'undefined' ? {} : sortiesPause;
  if (exits.href) {
    quitButton.textContent = exits.debut;
    quitButton.onclick = () => {
      quit();
      exits.apres?.();
    };
    const leave = document.createElement('a');
    leave.className = 'bouton';
    leave.href = exits.href;
    leave.textContent = exits.quitter;
    quitButton.after(leave);
    quitButton.before(exits.aide());
  }
  scene.append(screen);
  return (open) => {
    if (open !== screen.hidden) return;
    screen.hidden = !open;
    if (button) {
      const label = open ? 'Reprendre la partie' : 'Mettre en pause';
      button.setAttribute('aria-label', label);
      button.title = label + ' (Espace)';
      button.querySelector('path').setAttribute('d', open ? 'M8 5v14l11-7z' : 'M8 5v14m8-14v14');
    }
    if (open) resumeButton.focus({ preventScroll: true });
  };
}

// Espace met en pause et reprend, dans toutes les pages qui ont un bouton #pause (choix de
// l'auteur, 29 décembre 2026 ; Échap fait de même, dans chaque jeu). Un bouton cliqué ou choisi par le
// jeu garde le focus : Espace ne doit pas le rejouer, ni à l'appui ni au relâchement (Firefox). Deux
// exceptions : la saisie d'un texte, où c'est un espace, et un bouton atteint avec Tab, qu'Espace active.
// S coupe ou remet le son, de la même façon, avec le bouton #son ou #sound.
{
  const typed = 'textarea, select, input:not([type="range"]), [contenteditable]';
  let tabbing = false,
    tabbed = null, // l'élément atteint avec Tab, tant qu'il garde le focus
    held = false; // l'appui en cours a servi à la pause
  addEventListener('keydown', (event) => {
    if (event.key !== 'Tab' || event.defaultPrevented) return;
    tabbing = true;
    setTimeout(() => (tabbing = false));
  });
  addEventListener('focusin', (event) => (tabbed = tabbing ? event.target : null));
  addEventListener('pointerdown', () => (tabbed = null), true);
  addEventListener(
    'keydown',
    (event) => {
      const sound = event.key.toLowerCase() === 's';
      if ((event.key !== ' ' && !sound) || event.ctrlKey || event.metaKey || event.altKey || event.isComposing) return;
      if (event.repeat) {
        if (held && !sound) event.preventDefault();
        return;
      }
      if (!sound) held = false;
      const button = sound ? document.querySelector('#son, #sound') : document.getElementById('pause'),
        target = event.target;
      if (!button || button.disabled || document.querySelector('dialog[open]') || target.closest?.(typed)) return;
      if (sound) {
        button.click();
        return;
      }
      if (tabbed === target && !target.matches('a, input')) return;
      held = true;
      event.preventDefault();
      button.click();
    },
    true,
  );
  addEventListener(
    'keyup',
    (event) => {
      if (event.key !== ' ' || !held) return;
      held = false;
      event.preventDefault();
    },
    true,
  );
}

// Arrête ou relance l'horloge du son, un ordre après l'autre : lancés presque
// ensemble (reprise puis changement d'onglet), Chrome la laisse figée. Un ordre
// qui ne répond pas ne bloque pas les suivants.
let clockOrders = Promise.resolve();
function holdClock(audio, held) {
  clockOrders = clockOrders.then(() =>
    Promise.race([
      (held ? audio.suspend() : audio.resume()).catch(() => {}),
      new Promise((done) => setTimeout(done, 400)),
    ]),
  );
  return clockOrders;
}
