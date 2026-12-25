'use strict';

// Dessins du niveau « Mécanismes et indications » du tri. Chacun a son cadre [x, y, largeur, hauteur], un
// tracé à la couleur de la matière, et en jaune ce qu’il faut regarder (« cible »). « bloque » : où poser le
// signe d’arrêt, un [x, y, taille] par cible. « mots » : [x, y, texte], centrés sur x, ou à partir de x avec 'left'. Les mécanismes sont à
// l’échelle d’un cadre de 240 environ, les indications sur la grille de 32 de data/pictogrammes.js.
const schemas = (() => {
  const nephron =
      'M17 44a17 17 0 1 0 34 0 17 17 0 1 0-34 0M26 40c4-8 8 8 12 0s5 8 6 6M27 50c4-6 8 6 13 0' +
      'M51 42c12-22 16 22 26 0s14 6 14 22v96c0 22 34 22 34 0V82c0-34 14-14 20-28s14-6 18 4 12 12 24 8' +
      'M187 20v36M187 76v130M221 20v186',
    coeur = 'M120 204 32 118C-8 66 62 4 120 62 178 4 248 66 208 118Z',
    rein = marks.kidney,
    main =
      'M10 29v-6l-4.5-6.5q-1-2 .8-2.7t3 1l1.7 2.7V7q0-1.7 1.6-1.7T14.2 7v7V4.7q0-1.7 1.6-1.7t1.6 1.7V14V6q0-1.7 1.6-1.7T20.6 6v9V9.5q0-1.6 1.5-1.6t1.5 1.6V20q0 3.5-2.6 5.5V29';
  const picto = (trait, cible, cadre = [0, 0, 32, 32]) => ({ cadre, trait, cible });
  // Plusieurs tracés dans un même cadre : [tracé, décalage x, décalage y, échelle].
  const poser = (...morceaux) => {
    const tout = new Path2D();
    for (const [d, x = 0, y = 0, e = 1] of morceaux)
      tout.addPath(new Path2D(d), new DOMMatrix([e, 0, 0, e, x, y]));
    return tout;
  };
  const rond = (x, y, r) => `M${x - r} ${y}a${r} ${r} 0 1 0 ${2 * r} 0 ${r} ${r} 0 1 0-${2 * r} 0`,
    // Une chaîne d’héparine, un hexagone par sucre.
    sucres = (n) =>
      Array.from(
        { length: n },
        (_, i) =>
          `M${14 + i * 21} 130l7.8-4.5 7.8 4.5v9l-7.8 4.5-7.8-4.5z${i ? 'm0 4.5h-5.4' : ''}`,
      ).join(''),
    // L’antithrombine, aidée par la chaîne, bloque le Xa et parfois la thrombine (IIa).
    antithrombine = (n, bloque) => ({
      cadre: [4, 40, 246, 108],
      trait: rond(38, 84, 28) + rond(130, 84, 26) + rond(212, 84, 26),
      cible: sucres(n),
      bloque,
      mots: [
        [38, 92, 'AT'],
        [130, 92, 'Xa'],
        [212, 92, 'IIa'],
      ],
    }),
    comprime =
      'M22 112a21 21 0 0 1 0-30l30-30a21 21 0 0 1 30 30l-30 30a21 21 0 0 1-30 0ZM37 67l30 30',
    // À gauche la voie (gélule ou perfusion), à droite le facteur bloqué.
    direct = (voie, facteur) => ({
      cadre: [6, 34, 206, 100],
      trait: voie + rond(168, 84, 34),
      cible: 'M100 84h22m-9-8 9 8-9 8',
      bloque: [[196, 58]],
      mots: [[168, 92, facteur]],
    }),
    jambe = 'M9 2q-1.5 7 .5 13t.5 11q0 3.5 3 3.5h9q.5-3-3.5-4-2-1-2-4 2.5-7 2-11.5t.5-8',
    caillot = 'M12.8 10a1.7 2.8 0 1 0 3.4 0 1.7 2.8 0 1 0-3.4 0',
    foie = 'M3 11c0-6 8-8 14-7 6 0 12 0 12 3 0 5-6 7-10 8-4 2-6 6-10 6-5 0-6-5-6-10Z',
    foetus =
      'M16 4a12 12 0 1 0 0 24 12 12 0 1 0 0-24M16.5 11a3.2 3.2 0 1 0 6.4 0 3.2 3.2 0 1 0-6.4 0M16.5 13c-6 1.5-7 9-1.5 11 5 1.5 8-2 6-5l-4-1.5 1.5-2.5',
    // Les plaquettes chutent.
    chute =
      rond(35, 6, 2) + rond(41, 10, 2) + rond(35, 14, 1.6) + 'M39 17v12m-3.5-3.5L39 29l3.5-3.5',
    embole = 'M22.5 17a1.9 2.5 0 1 0 3.8 0 1.9 2.5 0 1 0-3.8 0';
  return {
    // ---------- Mécanismes ----------
    nkcc2: {
      cadre: [12, 14, 214, 196],
      trait: nephron,
      cible: 'M125 158V86',
      bloque: [[125, 122]],
    },
    nacl: {
      cadre: [12, 14, 214, 196],
      trait: nephron,
      cible: 'M125 82c0-34 14-14 20-28s14-6 18 4 12 12 24 8',
      bloque: [[146, 52]],
    },
    // L’hormone vient du sang, à droite du tube collecteur.
    aldosterone: {
      cadre: [12, 14, 272, 196],
      trait: nephron,
      cible: 'M221 92v76M262 116l12 7v14l-12 7-12-7v-14Z',
      bloque: [[221, 130]],
    },
    enac: {
      cadre: [12, 14, 272, 196],
      trait: nephron,
      cible: 'M187 92v76M148 130h24',
      bloque: [[187, 130]],
      mots: [[238, 137, 'Na⁺', 'left']],
    },
    beta1: {
      cadre: [6, 30, 228, 180],
      trait: coeur,
      bloque: [[104, 116]],
      mots: [[126, 124, 'β1', 'left']],
    },
    conversion: {
      cadre: [6, 50, 258, 120],
      trait: 'M16 110a28 28 0 1 0 56 0 28 28 0 1 0-56 0M198 110a28 28 0 1 0 56 0 28 28 0 1 0-56 0',
      cible: 'M82 110h102m-13-10 13 10-13 10',
      bloque: [[130, 110]],
      mots: [
        [44, 118, 'I'],
        [226, 118, 'II'],
      ],
    },
    bradykinine: {
      cadre: [6, 40, 248, 150],
      trait: 'M10 70h170M10 170h170',
      cible:
        'M224 160V66m-15 17 15-17 15 17M28 122h.1M62 100h.1M66 142h.1M98 92h.1M102 120h.1M96 148h.1M128 96h.1M132 122h.1M126 148h.1M156 90h.1M160 110h.1M156 130h.1M160 150h.1',
      gros: 'points',
    },
    at1: {
      cadre: [6, 16, 258, 194],
      trait:
        'M107 44a28 28 0 1 0 56 0 28 28 0 1 0-56 0M10 158h100M160 158h100M10 180h100M160 180h100M96 116q2 32 39 34 37-2 39-34M126 150v54M144 150v54',
      bloque: [[135, 112]],
      mots: [[135, 52, 'II']],
    },
    arterioles: {
      cadre: [6, 26, 258, 168],
      trait: 'M10 90c50 0 62-52 125-52s75 52 125 52M10 130c50 0 62 52 125 52s75-52 125-52',
      cible: 'M135 98V58m-13 14 13-14 13 14M135 122v40m-13-14 13 14 13-14',
    },
    noeud: {
      cadre: [6, 30, 228, 180],
      trait: `${coeur}M84 66a6 6 0 1 0 .1 0M90 76c8 5 14 11 19 18M120 118v20m0 0c-6 18-22 26-34 22m34-22c6 18 22 26 34 22`,
      bloque: [[120, 104]],
      mots: [[142, 111, 'Ca²⁺', 'left']],
    },
    // ---------- Indications ----------
    oedeme: picto(
      marks.lungs,
      'M5.5 21q1.3-1.5 2.6 0t2.6 0M21.3 21q1.3-1.5 2.6 0t2.6 0M7 17.5q1-1.2 2 0t2 0M21 17.5q1-1.2 2 0t2 0',
    ),
    filtration: picto(rein, 'M28 4v13m-3.5-3.5L28 17l3.5-3.5', [4, 2, 29, 28]),
    calculs: picto(
      rein,
      'M8.5 11l2.5-1 1 2.5-2.5 1ZM9.5 18l2.5-1 1 2.5-2.5 1ZM25 22.5l2-.6.7 2-2 .7Z',
    ),
    tension: picto(
      'M14 3a10 10 0 1 0 0 20 10 10 0 1 0 0-20M7 13h1.5m11 0H21M14 6v1.5M9 8l1 1M14 23v2q0 4 4 4h3M21 27.5q0-3 4-3t4.5 3-4.5 3-4-3Z',
      'M14 13l4.5-5.5',
    ),
    surrenales: picto(
      'M12 13c-6-3-9.5 3-8.5 9 1 6 8 7 8.5 1 .2-2-2-3-1.5-5s2-3 1.5-5ZM20 13c6-3 9.5 3 8.5 9-1 6-8 7-8.5 1-.2-2 2-3 1.5-5s-2-3-1.5-5ZM12 18q3 1 3 5v6M20 18q-3 1-3 5v6',
      'M3.5 11Q4 4 8 4t5 6.5Q8 8 3.5 11ZM28.5 11Q28 4 24 4t-5 6.5Q24 8 28.5 11Z',
    ),
    ascite: picto(
      'M3 11c0-6 8-8 14-7 6 0 12 0 12 3 0 5-6 7-10 8-4 2-6 6-10 6-5 0-6-5-6-10ZM17 4q-1 4 1 7',
      'M4 25q2.5-2.5 5 0t5 0 5 0 5 0 5 0M7 29q2.3-2 4.5 0t4.5 0 4.5 0 4.5 0',
    ),
    bronches: picto(marks.lungs, 'M16 3v11m0 0-5-5m5 5 5-5'),
    tremblement: picto(
      main,
      'M3 6q-2.5 2.5 0 5M-.5 4.5q-4 4 0 8M27.5 6q2.5 2.5 0 5M31 4.5q4 4 0 8',
      [-4, 1, 40, 30],
    ),
    varices: picto(
      marks.stomach,
      'M8 2.5q-1.8 1.8 0 3.6t0 3.6M9.3 12q.4 1.6 1.8 2.6',
      [1, 0, 30, 30],
    ),
    thyroide: picto(marks.thyroid, 'M3 26h6l2-4 3 8 2.5-6 1.5 2h11', [2, 5, 28, 26]),
    crise: picto(rein, 'M28.5 2l-4.5 7.5h5.5L25 17', [4, 1, 28, 29]),
    toux: picto(marks.mind, 'M-1 20h-5M-.5 23.5l-4.5 2M-.5 16.5l-4.5-2', [-7, 3, 37, 27]),
    association: picto(marks.drug, 'M7 3v8M3 7h8', [1, 1, 30, 30]),
    doigts: picto(
      main,
      'M11 10.5V7q0-1.7 1.6-1.7T14.2 7v3.5M14.2 8.5V4.7q0-1.7 1.6-1.7t1.6 1.7v3.8M17.4 9.5V6q0-1.7 1.6-1.7T20.6 6v3.5M20.6 13V9.5q0-1.6 1.5-1.6t1.5 1.6V13',
    ),
    meninges: picto(marks.brain, 'M27 22q-3 4-3 6a3 3 0 0 0 6 0q0-2-3-6Z', [3, 1, 28, 31]),
    grossesse: picto(
      'M16 4a12 12 0 1 0 0 24 12 12 0 1 0 0-24M16.5 11a3.2 3.2 0 1 0 6.4 0 3.2 3.2 0 1 0-6.4 0M16.5 13c-6 1.5-7 9-1.5 11 5 1.5 8-2 6-5l-4-1.5 1.5-2.5',
      'M1.5 11q-2 5 0 10M30.5 11q2 5 0 10',
    ),
    face: picto(
      'M16 3a13 13 0 1 0 0 26 13 13 0 1 0 0-26M9.5 13.5a1 1 0 1 0 2 0 1 1 0 1 0-2 0M11 23q5-3.5 10 0',
      'M21 13.5h.1M21 9V7M24.2 10.3l1.5-1.5M25.5 13.5h2M24.2 16.7l1.5 1.5M17.8 10.3l-1.5-1.5M17.8 16.7l-1.5 1.5',
    ),
    fibrillation: picto(
      'M16 27 5 17C-1 9 9 3 16 11 23 3 33 9 27 17Z',
      'M2 17h5l1.5-4 2 8 1.5-4h1.5l1.5-5 2 8 1-3h5l1.5-4 2 8 1-4H30',
    ),
    // ---------- Sang : mécanismes ----------
    cox1: {
      cadre: [6, 60, 258, 100],
      trait: rond(44, 110, 32) + rond(222, 110, 36),
      cible: 'M84 110h94m-13-10 13 10-13 10',
      bloque: [[128, 110]],
      mots: [
        [44, 118, 'AA'],
        [222, 118, 'TXA₂'],
      ],
    },
    adp: {
      cadre: [6, 12, 258, 196],
      trait:
        rond(135, 42, 28) +
        'M96 108q2 34 39 36 37-2 39-36M126 144v14M144 144v14M10 204l24-18-16-10 36-6q36-14 72-12m18 0q36-2 72 12l36 6-16 10 24 18',
      bloque: [[135, 104]],
      mots: [[135, 50, 'ADP']],
    },
    fibrinogene: {
      cadre: [0, 60, 270, 100],
      trait:
        rond(42, 110, 34) +
        rond(228, 110, 34) +
        'M76 98h12v24H76M194 98h-12v24h12M8 92-2 82M8 128l-10 10M262 92l10-10M262 128l10 10',
      cible: `M100 110h70${rond(100, 110, 5)}${rond(170, 110, 5)}`,
      bloque: [[135, 110]],
    },
    longue: antithrombine(11, [
      [154, 62],
      [236, 62],
    ]),
    courte: antithrombine(7, [
      [154, 62],
      [236, 62, 0.62],
    ]),
    cinq: antithrombine(5, [[154, 62]]),
    xaOral: direct(comprime, 'Xa'),
    iiaOral: direct(comprime, 'IIa'),
    iiaVeine: direct(
      'M26 40h44v38q0 12-14 12H40q-14 0-14-12ZM26 58h44M48 90v18q0 14 14 14h18',
      'IIa',
    ),
    vitamineK: {
      cadre: [14, 22, 226, 152],
      trait:
        'M24 88c0-48 64-64 112-56 48 0 96 0 96 24 0 40-48 56-80 64-32 16-48 48-80 48-40 0-48-40-48-80Z',
      bloque: [[190, 70]],
      mots: [
        [98, 88, 'II  VII'],
        [88, 122, 'IX  X'],
      ],
    },
    plasmine: {
      cadre: [6, 50, 256, 120],
      trait: `${rond(42, 110, 30)}M206 96a30 30 0 1 0 0 28l-26-14Z`,
      cible:
        'M86 110h44m-12-10 12 10-12 10M222 54q8 14 0 26t0 22M222 166q8-14 0-26t0-22M246 54q-8 14 0 26t-3 20M246 166q-8-14 0-26t-3-20',
    },
    antidote: {
      cadre: [6, 24, 210, 130],
      trait: comprime,
      cible: 'M212 84h-52m0 0-38-34m38 34-38 34M172 76l-40-36M172 92l-40 36',
    },
    // ---------- Sang : indications ----------
    preeclampsie: picto(foetus, 'M32 25V7m-3.5 3.5L32 7l3.5 3.5', [3, 3, 33, 26]),
    stent: picto(
      'M1 9h30M1 23h30',
      'M5 10l5.5 12L16 10l5.5 12L27 10M5 22l5.5-12L16 22l5.5-12L27 22',
      [0, 5, 32, 22],
    ),
    angioplastie: picto(
      'M1 9h30M1 23h30M1 16h6q0-4 4-4h4q4 0 4 4t-4 4h-4q-4 0-4-4',
      'M24 12q4-1.5 5 1.5t0 4.5-4 2-2-3.5 1-4.5Z',
      [0, 5, 32, 22],
    ),
    phlebiteRein: picto(
      poser([jambe], [rein, 17, 0]),
      `${caillot}M14.5 2v5M14.5 13v7`,
      [7, 1, 40, 30],
    ),
    phlebiteGrossesse: picto(
      poser([jambe], [foetus, 22, 0]),
      `${caillot}M14.5 2v5M14.5 13v7`,
      [7, 1, 44, 30],
    ),
    superficielle: picto(
      jambe,
      `M23 3q3 3 0 6.5t0 6.5 1 6${rond(23.5, 12.5, 1.7)}`,
      [6, 0, 22, 31],
    ),
    tihRein: picto(poser([rein, -2]), chute, [2, 1, 42, 30]),
    tihFoie: picto(poser([foie, 0, 3]), chute, [1, 2, 43, 29]),
    valve: picto(
      `${rond(16, 16, 13)}${rond(16, 16, 10)}`,
      'M12.5 7v18M19.5 7v18M12.5 16H9M19.5 16H23',
    ),
    antiphospholipides: picto(
      [3, 9.5, 16, 22.5, 29]
        .map((x) => `${rond(x, 21, 2)}M${x - 0.8} 23v6M${x + 0.8} 23v6`)
        .join(''),
      'M16 17v-6m0 0-5-6m5 6 5-6M13.5 11l-5-6M18.5 11l5-6',
      [0, 3, 32, 27],
    ),
    mitral: picto(
      'M16 27 5 17C-1 9 9 3 16 11 23 3 33 9 27 17ZM1 34h4l1.5-3 2 6 1.5-3h3l1.5-4 2 7 1-3h2l1.5-3 2 6 1.5-3h7',
      'M8 13q7 0 7 7M24 13q-7 0-7 7',
      [0, 4, 32, 35],
    ),
    embolieSimple: picto(
      poser(
        [marks.lungs],
        ['M7 26a7 7 0 0 1 0-10l9-9a7 7 0 0 1 10 10l-9 9a7 7 0 0 1-10 0Zm5-15 9 9', 31, 8, 0.5],
      ),
      embole,
      [1, 2, 46, 28],
    ),
    embolieChoc: picto(marks.lungs, `${embole}M37 5v20m-3.5-3.5L37 25l3.5-3.5`, [1, 2, 41, 28]),
    infarctus: picto(
      'M16 27 5 17C-1 9 9 3 16 11 23 3 33 9 27 17Z',
      'M1 20h6l1.5-2.5L10 20h1.5l1-11q4-1.5 6.5 1.5T22 20h9',
    ),
    avc: picto(poser([marks.brain, -1]), `${rond(29, 25, 5.5)}M29 21.8V25l2.3 1.5`, [2, 2, 34, 30]),
  };
})();
