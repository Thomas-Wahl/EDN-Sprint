'use strict';

// Le moteur de « La crise » : la dose, la cible, la gravité et le premier geste se calculent d’après le patient.
// Sources : SFMU 2016 (anaphylaxie) et 2018 (asthme), GINA, Vidal (crise de l’enfant), SPLF et HAS (BPCO),
// HAS 2026 (angio‑œdème à bradykinine) ; détail dans contenu-crise-souffle.md.
const CRISE = (() => {
  // Adrénaline dans le muscle : 0,01 mg par kilo, 0,5 mg au plus. Une seringue de 1 mg dans 1 mL.
  const adrenaline = (poids) => Math.min(0.5, poids / 100);
  const GRADUATIONS = Array.from({ length: 10 }, (_, i) => (i + 1) / 10);
  // Les graduations justes : celles qui tombent à un demi‑trait de la dose.
  const dosesJustes = (poids) =>
    GRADUATIONS.filter((v) => v <= 0.5 && Math.abs(v - adrenaline(poids)) < 0.0501);
  // Salbutamol en spray, chez l’enfant : une bouffée pour 2 kilos, dix au plus ; à une près.
  const bouffees = (poids) => Math.min(10, poids / 2);
  const bouffeesJustes = (poids) =>
    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].filter((v) => Math.abs(v - bouffees(poids)) <= 1);
  // Les stylos d’adrénaline, en µg.
  const styloJuste = (poids) => (poids <= 25 ? ['150'] : poids <= 60 ? ['300'] : ['300', '500']);

  // ---------- L’oxygène ----------
  // La saturation monte avec le débit, de moins en moins vite. « raide » : litres pour combler les deux tiers.
  const saturation = ({ base, raide }, debit) => 100 - (100 - base) * Math.exp(-debit / raide);
  const DEBITS = [0, 1, 2, 3, 4, 6, 9, 12, 15];
  const CIBLES = { bpco: [88, 92], asthme: [94, 98] };
  const dansCible = (genre, s) => {
    const [a, b] = CIBLES[genre],
      v = Math.round(s);
    return v >= a && v <= b;
  };
  // Trop d’oxygène dans la BPCO : le CO₂ monte.
  const co2 = (genre, s) => (genre === 'bpco' ? 48 + Math.max(0, s - 92) * 4 : 40);

  // ---------- L’asthme : quelle gravité ? ----------
  const gravite = ({ somnole, silence, fr = 0, fc = 0, sat = 100, dep = 100, mots }) =>
    somnole || silence
      ? 'vitale'
      : mots || fr > 30 || fc > 120 || sat < 90 || dep < 50
        ? 'grave'
        : 'moderee';
  // ---------- La poussée de BPCO : que lui faut‑il en plus ? ----------
  const complement = ({ coma, ph, paco2, verts }) =>
    coma ? 'tube' : ph < 7.35 && paco2 > 45 ? 'vni' : verts ? 'atb' : 'corti';

  // ---------- Le premier geste ----------
  // Anaphylaxie : la peau et un autre organe, ou une tension qui s’effondre après un allergène.
  const premier = ({ plaques, gorge, siffle, ventre, tas, allergene, gonfle, iec, famille }) => {
    if (allergene && tas < 90) return 'adrenaline';
    if (plaques && (gorge || siffle || ventre || tas < 90)) return 'adrenaline';
    if (!plaques && (gonfle || ventre) && (iec || famille)) return 'icatibant';
    return plaques ? 'antih1' : siffle ? 'salbutamol' : '';
  };

  // ---------- L’installation ----------
  const position = ({ inconscient, enceinte, tas, etouffe }) =>
    inconscient ? 'cote' : enceinte ? 'gauche' : tas < 90 && !etouffe ? 'jambes' : 'assis';
  // ---------- Cinq minutes après la première injection ----------
  const suite = ({ tas, injections, beta }) =>
    tas >= 100 ? 'surveiller' : injections < 2 ? 'encore' : beta ? 'glucagon' : 'continu';

  return {
    adrenaline,
    GRADUATIONS,
    dosesJustes,
    bouffees,
    bouffeesJustes,
    styloJuste,
    saturation,
    DEBITS,
    CIBLES,
    dansCible,
    co2,
    gravite,
    complement,
    premier,
    position,
    suite,
  };
})();
