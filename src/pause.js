'use strict';

// Écran de pause commun au jeu et à tous les mini-jeux : le voile, le gros
// bouton pour reprendre, « Quitter la partie ». Chaque jeu le pose sur sa scène
// et dit comment reprendre et comment quitter. Dans les cours et les mini-jeux,
// sortiesPause (mini-jeux/navigation.js) remplace ce bouton par deux sorties :
// revenir au début du jeu, ou aller droit à sa matière. L'aspect est celui de l'écran de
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
  }
  scene.append(screen);
  return (open) => {
    if (open !== screen.hidden) return;
    screen.hidden = !open;
    if (button) {
      const label = open ? 'Reprendre la partie' : 'Mettre en pause';
      button.setAttribute('aria-label', label);
      button.title = label + ' (P)';
      button.querySelector('path').setAttribute('d', open ? 'M8 5v14l11-7z' : 'M8 5v14m8-14v14');
    }
    if (open) resumeButton.focus({ preventScroll: true });
  };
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
