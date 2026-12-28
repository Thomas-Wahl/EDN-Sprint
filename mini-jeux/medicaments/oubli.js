'use strict';

// Oublis de pilule : chaque cas est tiré au sort, et la conduite à tenir est calculée d’après les règles de la HAS
// (« Contraception hormonale orale : dispensation en officine », 2015). Rien n’est écrit à l’avance.
//
// Une plaquette : « actifs » comprimés actifs, puis « pause » si on s’arrête 7 jours, ou « inactifs » comprimés sans hormone.
// Le comprimé 0 est le premier de la plaquette ; les jours d’avant sont négatifs (−1 : la veille).
const oubli = {
  // Règles : au-delà de la tolérance, préservatif pendant les 7 jours suivants ; contraception d’urgence pour un
  // rapport des 5 jours d’avant ; pas de pause si l’oubli touche l’un des 7 derniers comprimés actifs.
  conduite({ actifs, pause, tolerance, jour, retard, rapports }) {
    if (jour >= actifs || retard < tolerance)
      return { urgence: [], enchainer: false, preservatif: [] };
    const urgence = rapports.filter((r) => r <= jour && jour - r <= 5),
      // Un jour de moins si l’on compte le jour même ; après une contraception d’urgence, jusqu’aux règles, 14 jours au plus.
      dernier = jour + (urgence.length ? 14 : 7),
      preservatif = [];
    for (let j = jour + 6; j <= dernier; j++) preservatif.push(j);
    return { urgence, enchainer: pause && jour >= actifs - 7, preservatif };
  },
  // Tire un cas : « semaines » limite le moment de l’oubli ; « recent », la part des cas avec un rapport
  // dans les 5 jours d’avant.
  tirer(
    { actifs = 21, pause = false, tolerance, retards, semaines, recent = 0, inactif },
    hasard = Math.random,
  ) {
    const entre = (a, b) => a + Math.floor(hasard() * (b - a + 1)),
      semaine = semaines[entre(0, semaines.length - 1)],
      jour = semaine * 7 + entre(0, 6),
      rapports = [];
    if (hasard() < recent) rapports.push(jour - entre(1, 4));
    // Un rapport ancien, sept jours au moins avant l’oubli : il ne compte pas.
    if (hasard() < 0.5) rapports.push(entre(Math.max(-7, jour - 12), jour - 7));
    return {
      actifs,
      pause,
      inactif: !!inactif,
      tolerance,
      jour,
      retard: entre(...retards),
      rapports: rapports.sort((a, b) => a - b),
    };
  },
};
