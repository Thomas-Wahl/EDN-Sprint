'use strict';

// Écran de pause commun au jeu et à tous les mini-jeux : le voile, le gros
// bouton pour reprendre, « Quitter la partie ». Chaque jeu le pose sur sa scène
// et dit comment reprendre et comment quitter. L'aspect est celui de l'écran de
// départ (.launch-overlay et .play-disc dans style.css).
function createPauseScreen(scene, { resume, quit }) {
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
  scene.append(screen);
  return (open) => {
    if (open !== screen.hidden) return;
    screen.hidden = !open;
    if (open) resumeButton.focus({ preventScroll: true });
  };
}
