'use strict';

// Où en est chaque mini-jeu : écrit par le jeu à chaque sauvegarde, lu par
// l’écran « Mini-jeux ». Un niveau tient en [nom, nombre su, total].
const cleBilans = 'edn-sprint-mini-bilans';
function lireBilans() {
  try {
    return JSON.parse(localStorage.getItem(cleBilans)) ?? {};
  } catch {
    return {};
  }
}
function noterBilan(jeu, niveaux) {
  try {
    localStorage.setItem(cleBilans, JSON.stringify({ ...lireBilans(), [jeu]: niveaux }));
  } catch {}
}
