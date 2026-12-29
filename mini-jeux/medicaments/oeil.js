'use strict';

// Le moteur de « L’œil sous pression » : l’eau de l’œil, ce que chaque médicament y change, et les patients.
// Aucun chiffre du jeu n’est écrit à l’avance : la pression se calcule, la bonne goutte s’en déduit.
//
// Équation de Goldmann : pression = (eau fabriquée − eau de la petite sortie) × résistance + pression des veines.
//   fabriquee : eau faite par le corps ciliaire, 2,5 µL par minute
//   petite    : eau qui sort par la voie uvéosclérale, 0,6 µL par minute, soit un quart
//   veines    : 9 mmHg, le plancher
// La résistance du trabéculum se déduit de la pression mesurée. Un médicament change un ou deux de ces termes ; les
// baisses obtenues sont celles des essais (prostaglandine 28 à 33 %, bêtabloquant 24 à 28 %, alpha‑2 18 à 23 %,
// inhibiteur de l’anhydrase carbonique 16 à 20 %) : contrôle dans controles/oeil/moteur.cjs.
const OEIL = (() => {
  const FABRIQUEE = 2.5,
    PETITE = 0.6,
    VEINES = 9;

  // Les classes : ce qu’elles changent, et où. « ancre » : la molécule la plus connue, montrée en premier.
  const CLASSES = {
    beta: {
      nom: 'Bêtabloquant',
      un: 'un bêtabloquant',
      molecules: ['Timolol', 'Cartéolol', 'Bétaxolol'],
      lieux: ['ciliaire'],
      fabriquee: 0.7,
    },
    anhydrase: {
      nom: 'Inhibiteur de l’anhydrase carbonique',
      un: 'un inhibiteur de l’anhydrase carbonique',
      molecules: ['Dorzolamide', 'Brinzolamide', 'Acétazolamide'],
      lieux: ['ciliaire'],
      fabriquee: 0.8,
    },
    alpha2: {
      nom: 'Agoniste alpha‑2',
      un: 'un agoniste alpha‑2',
      molecules: ['Brimonidine', 'Apraclonidine'],
      lieux: ['ciliaire', 'uveo'],
      fabriquee: 0.82,
      petite: 0.12,
    },
    prosta: {
      nom: 'Analogue des prostaglandines',
      un: 'un analogue des prostaglandines',
      molecules: ['Latanoprost', 'Bimatoprost', 'Travoprost'],
      lieux: ['uveo'],
      petite: 0.85,
    },
    pilo: {
      nom: 'Parasympathomimétique',
      un: 'un parasympathomimétique',
      molecules: ['Pilocarpine'],
      lieux: ['trabeculum'],
      resistance: 0.7,
    },
    osmotique: {
      nom: 'Osmotique',
      un: 'un osmotique',
      molecules: ['Mannitol'],
      lieux: ['vitre'],
      vitre: 0.6,
    },
    cortico: {
      nom: 'Corticoïde',
      un: 'un corticoïde',
      molecules: ['Dexaméthasone', 'Fluorométholone'],
      lieux: ['trabeculum'],
      resistance: 2.1,
    },
    mydria: {
      nom: 'Mydriatique',
      un: 'un mydriatique',
      molecules: ['Atropine', 'Tropicamide', 'Cyclopentolate'],
      lieux: ['trabeculum'],
      resistance: 5.2,
    },
  };

  // Un œil : sa pression sans traitement, et les médicaments reçus. Rend les débits et la pression.
  function eau(depart, recus = []) {
    const r0 = (depart - VEINES) / (FABRIQUEE - PETITE);
    let fabriquee = FABRIQUEE,
      petite = PETITE,
      resistance = r0,
      reste = 1;
    for (const k of recus) {
      const c = CLASSES[k],
        f = FABRIQUEE * (c.fabriquee ?? 1),
        u = PETITE + (c.petite ?? 0),
        r = r0 * (c.resistance ?? 1);
      // Seul : l’équation. À plusieurs : chacun agit sur ce que les autres ont laissé, comme dans les essais.
      reste *= (((f - u) * r + VEINES) / depart) * (c.vitre ?? 1);
      fabriquee *= c.fabriquee ?? 1;
      petite += c.petite ?? 0;
      resistance *= c.resistance ?? 1;
    }
    const pression = depart * reste;
    return { fabriquee, petite, grande: Math.max(0, fabriquee - petite), resistance, pression };
  }
  const pression = (depart, recus) => Math.round(eau(depart, recus).pression);
  const baisse = (depart, k) => Math.round((1 - eau(depart, [k]).pression / depart) * 100);

  // ---------- Le patient à soigner ----------
  const QUATRE = ['prosta', 'beta', 'anhydrase', 'alpha2'];
  // « permises » : ni interdite chez lui, ni déjà donnée. « bonnes » : celles qui atteignent la cible seules ;
  // si aucune n’y arrive, celles qui y mènent à deux.
  const permises = (p) => QUATRE.filter((k) => !p.interdit.includes(k) && !p.recus.includes(k));
  const atteint = (p, plus = []) => pression(p.depart, [...p.recus, ...plus]) <= p.cible;
  function bonnes(p) {
    const l = permises(p),
      seules = l.filter((k) => atteint(p, [k]));
    return seules.length ? seules : l.filter((k) => l.some((j) => j !== k && atteint(p, [k, j])));
  }

  return { CLASSES, QUATRE, eau, pression, baisse, permises, bonnes, atteint };
})();
