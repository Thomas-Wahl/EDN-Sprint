'use strict';

// Le moteur de « L’escalier » : la marche qu’il faut à un patient, ce qu’on y pose, et ce que devient sa bronche.
// La marche se lit sur les signes ; le traitement est complet quand il atteint cette marche. Critères : GINA repris
// par les Hôpitaux de Genève (2026), La Revue du praticien (asthme 2025, BPCO 2024 et 2027), GOLD ; détail dans
// contenu-escalier-souffle.md.
//
// Un traitement : { cort: 0 à 2 (petite dose, dose moyenne), longue, cholin, courte : 0 ou 1 }.
const ESCALIER = (() => {
  const CLASSES = {
    cort: { nom: 'Corticoïde inhalé', court: 'corticoïde' },
    longue: { nom: 'Bêta‑2 longue durée', court: 'bêta‑2 longue durée' },
    cholin: { nom: 'Anticholinergique longue durée', court: 'anticholinergique' },
    courte: { nom: 'Bêta‑2 courte durée', court: 'bêta‑2 courte durée' },
  };
  const RIEN = { cort: 0, longue: 0, cholin: 0, courte: 0 };
  const MARCHES = { asthme: 5, bpco: 3 };

  // ---------- La marche qu’il faut ----------
  // gene : jours sur 7 ; reveils et secours : par semaine ; vems : % de la valeur attendue.
  // plat : s’arrête à plat pour souffler ; poussees : traitées cette année ; hopital : hospitalisé pour une poussée.
  const controle = ({ gene = 0, reveils = 0, secours = 0 }) =>
    gene <= 2 && !reveils && secours <= 2;
  function marches(maladie, s, actuelle = 0) {
    if (maladie === 'asthme') {
      if (actuelle) return [controle(s) ? actuelle : actuelle + 1];
      const bas = s.vems < 80;
      if (bas && (s.gene >= 7 || s.reveils)) return [4];
      if (bas || s.gene >= 5 || s.reveils) return [3];
      return [1, 2]; // le même traitement pour les deux
    }
    if (s.poussees >= 2 || s.hopital) return [s.eosino >= 300 ? 3 : 2];
    return [s.plat ? 2 : 1];
  }

  // ---------- Ce qu’on pose sur cette marche ----------
  function complet(maladie, marche, t) {
    if (maladie === 'asthme')
      return marche <= 2
        ? t.cort > 0 && (t.courte > 0 || t.longue > 0)
        : t.longue > 0 && t.cort >= (marche > 3 ? 2 : 1) && (marche < 5 || t.cholin > 0);
    return t.longue + t.cholin >= Math.min(2, marche) && (marche < 3 || t.cort > 0);
  }
  // Une classe de plus : « bon », elle fait partie de cette marche ; sinon, pourquoi elle n’y est pas.
  // « doubler », « dose » et « forte » se défendent : le jeu précise sans compter d’erreur, et le joueur continue.
  function ajouter(maladie, marche, t, k) {
    if (maladie === 'asthme') {
      if (k === 'longue') return 'bon';
      if (k === 'courte') return marche <= 2 ? 'bon' : 'secours';
      if (k === 'cort')
        return !t.cort || (marche > 3 && t.cort < 2)
          ? 'bon'
          : marche > 3
            ? 'forte'
            : marche === 3
              ? 'doubler'
              : 'trop';
      return marche === 5 ? 'bon' : marche === 4 ? 'dose' : 'tot';
    }
    if (k === 'courte') return 'secours';
    return k !== 'cort' || marche === 3 ? 'bon' : 'pneumonie';
  }
  const avec = (t, k) => ({ ...t, [k]: t[k] + 1 });
  // Le traitement type d’une marche, pour montrer la réponse.
  const TYPES = {
    asthme: [
      { cort: 1, courte: 1 },
      { cort: 1, courte: 1 },
      { cort: 1, longue: 1 },
      { cort: 2, longue: 1 },
      { cort: 2, longue: 1, cholin: 1 },
    ],
    bpco: [{ cholin: 1 }, { cholin: 1, longue: 1 }, { cholin: 1, longue: 1, cort: 1 }],
  };
  const type = (maladie, marche) => ({ ...RIEN, ...TYPES[maladie][marche - 1] });
  // Les briques qui manquent encore, dans l’ordre où l’aide les allume.
  function manque(maladie, marche, t) {
    if (complet(maladie, marche, t)) return [];
    const but = type(maladie, marche);
    if (maladie === 'bpco' && marche === 1) return ['cholin', 'longue'];
    if (maladie === 'asthme' && marche <= 2 && t.cort) return ['courte', 'longue'];
    return Object.keys(CLASSES).filter((k) => t[k] < but[k]);
  }

  // ---------- Trois mois plus tard ----------
  // Monter, rester, descendre, ou régler autre chose d’abord. « ennui » : ce qui empêche le traitement d’agir.
  function suivi({ maladie, marche, s, ennui, mois, enceinte }) {
    if (maladie === 'bpco' && marche === 3 && s.pneumonies && s.eosino < 100) return 'descendre';
    if (!controle(s)) return ennui ? 'regler' : 'monter';
    return enceinte || marche === 1 || mois < 3 ? 'rester' : 'descendre';
  }

  // ---------- La bronche ----------
  // Le muscle répond aux bronchodilatateurs, la muqueuse au corticoïde. Rend muscle et gonflement, de 0 à 1.
  function bronche(maladie, marche, t) {
    const bpco = maladie === 'bpco',
      fait = complet(maladie, marche, t);
    if (fait)
      return bpco
        ? { muscle: 0.28, gonfle: 0.14, mucus: 0.4 }
        : { muscle: 0.08, gonfle: 0.06, mucus: 0 };
    let muscle = Math.min(1, (bpco ? 0.62 : 0.5) + 0.1 * marche),
      gonfle = Math.min(1, (bpco ? 0.16 : 0.42) + 0.1 * marche);
    if (t.longue) muscle *= 0.55;
    if (t.cholin) muscle *= 0.65;
    if (t.courte && !t.longue) muscle *= 0.6;
    gonfle *= [1, 0.55, 0.35][t.cort];
    // Un bronchodilatateur sans corticoïde, dans l’asthme : le muscle s’ouvre, l’inflammation avance.
    if (!bpco && !t.cort && (t.courte || t.longue)) gonfle = Math.min(1, gonfle + 0.25);
    return { muscle, gonfle, mucus: bpco ? 1 : 0 };
  }

  return {
    CLASSES,
    RIEN,
    MARCHES,
    controle,
    marches,
    complet,
    ajouter,
    avec,
    type,
    manque,
    suivi,
    bronche,
  };
})();
