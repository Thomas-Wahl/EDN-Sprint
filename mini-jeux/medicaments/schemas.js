'use strict';

// Dessins du niveau « Mécanismes et indications » du tri. Chacun a son cadre [x, y, largeur, hauteur], un
// tracé à la couleur de la matière, et en jaune ce qu’il faut regarder (« cible »). Le tracé est un chemin, ou
// une liste de [chemin, décalage x, décalage y, échelle]. « bloque » : où poser le signe d’arrêt, un
// [x, y, taille] par cible. « mots » : [x, y, texte], centrés sur x, ou à partir de x avec 'left'. Les mécanismes
// sont à l’échelle d’un cadre de 240 environ, les indications sur la grille de 32 de data/pictogrammes.js.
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
    embole = 'M22.5 17a1.9 2.5 0 1 0 3.8 0 1.9 2.5 0 1 0-3.8 0',
    flamme =
      'M16 3c2 6 9 9 9 17a9 9 0 0 1-18 0c0-4 2-6 3.5-9.5 2 1.2 2.7 2.7 3 5 2-3.5 3-7.5 2.5-12.5Z',
    // La COX‑1 protège l’estomac, la COX‑2 nourrit l’inflammation.
    cyclooxygenases = (cible, bloque) => ({
      cadre: [6, 4, 262, 212],
      trait: [
        [rond(52, 58, 44) + rond(52, 162, 44)],
        ['M106 58h62m-13-10 13 10-13 10'],
        ['M106 162h62m-13-10 13 10-13 10'],
        [marks.stomach, 178, 12, 2.8],
        [flamme, 178, 116, 2.8],
      ],
      cible,
      bloque,
      mots: [
        [52, 66, 'COX‑1'],
        [52, 170, 'COX‑2'],
      ],
    }),
    // Deux neurones : la sérotonine et la noradrénaline remontent dans celui qui les a libérées.
    synapse = 'M112 8v24C62 40 42 62 42 98h186c0-36-20-58-70-66V8',
    recapture = `M84 166V108m-13 14 13-14 13 14${rond(116, 150, 5)}${rond(136, 126, 5)}${rond(150, 158, 5)}`,
    // Le récepteur µ dans la membrane ; à droite, une jauge : ce que la cellule reçoit.
    mu = (cible, extra = '') => ({
      cadre: [6, 24, 256, 172],
      trait: `M10 150h72M128 150h72M10 172h72M128 172h72M66 98q2 32 39 34 37-2 39-34M96 132v56M114 132v56M222 34h30v154h-30Z${extra}`,
      cible,
      mots: [[34, 122, 'µ']],
    }),
    jauge = (n) => Array.from({ length: n }, (_, i) => `M229 ${178 - i * 17}h16`).join(''),
    opioide = rond(105, 82, 26),
    // Un sucre : l’hexagone du glucose.
    glucose = (x, y, r = 12) =>
      `M${x - r} ${y}l${r / 2} ${-r * 0.87}h${r}l${r / 2} ${r * 0.87} ${-r / 2} ${r * 0.87}h${-r}Z`,
    pilule = (x, y, k) =>
      `M${x - 30 * k} ${y + 30 * k}a${21 * k} ${21 * k} 0 0 1 0 ${-30 * k}l${30 * k} ${-30 * k}a${21 * k} ${21 * k} 0 0 1 ${30 * k} ${30 * k}l${-30 * k} ${30 * k}a${21 * k} ${21 * k} 0 0 1 ${-30 * k} 0ZM${x - 15 * k} ${y - 15 * k}l${30 * k} ${30 * k}`,
    pancreas =
      'M20 116c0-30 30-44 52-34 20 8 40 2 66-8 34-14 76-20 96 0 8 10-4 22-22 24-34 4-58 14-82 26-26 14-36 42-66 42-26 0-44-22-44-50ZM42 128c42-4 92-22 168-42',
    // Une assiette entre ses couverts ; la part colorée compte les minutes avant le repas.
    repas = (cible, mot) => ({
      cadre: [26, 6, 216, 184],
      trait: `${rond(134, 124, 60)}M40 70v30q0 10 10 10t10-10V70M50 70v110M222 70q-14 10-14 50h14V70v110`,
      cible,
      mots: mot && [[134, 34, mot]],
    }),
    // Un canal dans la membrane, ouvert en son milieu.
    canal = (x) =>
      `M${x - 36} 62q-14 4-14 14v44q0 12 14 16 14-4 14-16V76q0-10-14-14ZM${x + 36} 62q14 4 14 14v44q0 12-14 16-14-4-14-16V76q0-10 14-14Z`,
    // Le canal chlore du GABA ; dessous, ses ouvertures au fil du temps.
    canalChlore = (ouvertures) => ({
      cadre: [4, 4, 252, 204],
      trait: `M10 86h70M180 86h70M10 108h70M180 108h70${canal(130)}M130 40v104m-12-12 12 12 12-12`,
      cible: ouvertures,
      mots: [[130, 30, 'Cl⁻']],
    }),
    // Plusieurs cibles bloquées sur une même membrane : un récepteur, ou une recapture (flèche qui remonte).
    bloquees = (...cibles) => {
      const x = (i) => 130 + (i - (cibles.length - 1) / 2) * 88;
      return {
        cadre: [130 - cibles.length * 48, 34, cibles.length * 96, 158],
        trait: `M${134 - cibles.length * 48} 100h${cibles.length * 96 - 8}M${134 - cibles.length * 48} 122h${cibles.length * 96 - 8}`,
        cible: cibles
          .map(([, recapture], i) =>
            recapture
              ? `M${x(i)} 156V48m-14 15 14-15 14 15`
              : `M${x(i) - 30} 52q0 40 23 45v57M${x(i) + 30} 52q0 40-23 45v57`,
          )
          .join(''),
        bloque: cibles.map(([, recapture], i) => [x(i), recapture ? 111 : 66]),
        mots: cibles.map(([mot], i) => [x(i), 186, mot]),
      };
    },
    eclair = 'M28.5 2l-4.5 7.5h5.5L25 17',
    // Antibiotiques : un bacille, une boîte d’antibiogramme, une gorge, un calendrier, un panneau d’allergie.
    bacille = (x, y, l, h) =>
      `M${x + h / 2} ${y}h${l - h}a${h / 2} ${h / 2} 0 0 1 0 ${h}h${h - l}a${h / 2} ${h / 2} 0 0 1 0 ${-h}Z`,
    petri = (disques) => rond(16, 16, 13.5) + disques.map(([x, y]) => rond(x, y, 1.6)).join(''),
    gorge = 'M3 14q13-14 26 0-1 14-13 14T3 14ZM12 9.500q0 5 2 5t2 3 2-3 2-5',
    calendrier = 'M3 6h26v23H3ZM3 12h26M9 3v5M23 3v5',
    panneau = (x) => `M${x} 6l10 18h-20ZM${x} 12.500v5M${x} 20.800h.1`,
    piedsNus = 'M9 2v13l-3 12h6M21 2v13l3 12h-6M9 2h12',
    fourmis =
      'M2 13h.1M4 18h.1M1 22h.1M13.500 18h.1M16.500 21h.1M15 25h.1M27 13h.1M28.500 18h.1M30 23h.1M12 11h.1M18 12h.1',
    plaque = 'M9.500 12q6-3 12 1l-1.500 9q-5 2-9.500 0ZM12 15.500l6 4M11.500 18.500l4 2.500',
    plaquette =
      'M4 5h26v22H4Z' +
      [9, 14.3, 19.7, 25].map((x) => rond(x, 11, 1.8) + rond(x, 20.5, 1.8)).join(''),
    nuage =
      'M22 12q-4 0-4-3.5 0-3 3-3.5 1-3.5 4.5-3.5 3.5 0 4.5 3 3.5.5 3.5 3.7 0 3.3-3.5 3.300ZM22 15.500l-1.5 3M26 15.500l-1.5 3M30 15.500l-1.5 3',
    oeil = 'M2 16C7 8 25 8 30 16 25 24 7 24 2 16Z',
    verre = 'M6 4h18l-2.500 23h-13Z',
    // Une cigarette, posée à partir de x, y.
    cigarette = (x, y) => `M${x} ${y}h21v5.500h-21ZM${x + 15} ${y}v5.500`,
    fumee = (x, y) => `M${x} ${y}q-3-2.500 0-5t0-5`,
    lit = 'M20 84v112M20 172h216v24M20 140h34q2-26 28-26h70q50 2 84 34v24M62 112a17 17 0 1 0 .1 0',
    bouteille = 'M8 3h5v7q4 3 4 8v11H4V18q0-5 4-8Z',
    // Une enzyme ouvre la bouche sur ce qu’elle détruit ; le médicament la lui ferme.
    gobeur = (enzyme, proie, lieu) => ({
      cadre: [6, 10, 246, 188],
      trait: [['M84 104l48-34a60 60 0 1 0 0 68Z'], ...(lieu ? [lieu] : [])],
      cible: `${rond(166, 104, 7)}${rond(196, 74, 7)}${rond(200, 134, 7)}${rond(232, 104, 7)}`,
      bloque: [[120, 104]],
      mots: [
        [82, 192, enzyme],
        [198, 40, proie],
      ],
    }),
    // Un médicament prend la place du messager sur son récepteur, et l’active.
    imite = (recepteur) => ({
      cadre: [46, 26, 168, 168],
      trait: 'M50 104h50M160 104h50M50 126h50M160 126h50M100 56q0 40 23 45v57M160 56q0 40-23 45v57',
      cible: `${rond(130, 62, 23)}M172 44l14-8M176 66h16M88 44l-14-8M84 66H68`,
      mots: [[130, 188, recepteur]],
    }),
    muscle = 'M1 16h5c4-8 16-8 20 0h5M6 16c4 8 16 8 20 0M11 16h10M12.500 13h7M12.500 19h7',
    zigzag = 'M14 5.500l-4 6h5l-4 6',
    // Immunité : un anticorps, une rougeur en ailes de papillon, une bouche, un nez, un pot, un nombre de jours.
    ig = (x, y, k = 1) =>
      `M${x - 1.2 * k} ${y + 11 * k}V${y}l${-6 * k} ${-8 * k}M${x + 1.2 * k} ${y + 11 * k}V${y}l${6 * k} ${-8 * k}M${x - 4.4 * k} ${y}l${-4.6 * k} ${-6.2 * k}M${x + 4.4 * k} ${y}l${4.6 * k} ${-6.2 * k}`,
    ailes =
      'M6.500 13.800l2.500 4.500M10.800 13l2.500 4.500M25.500 13.800l-2.500 4.500M21.200 13l-2.500 4.500M14.500 12.500q1.500-1 3 0',
    yeux = 'M11.500 9h.1M20.500 9h.1',
    levres = 'M2 14c4-6 8-7 13-4 5-3 9-2 13 4-6 9-20 9-26 0Zm0 0q13 3 26 0',
    nez = 'M13 3c0 8-7 11-7 17 0 4 4 5 7 3 1.500 2 3 2 4 0 3 2 7 1 7-3 0-6-7-9-7-17',
    pot = 'M5 4h18v24H5Z',
    coeurPetit = 'M16 27 5 17C-1 9 9 3 16 11 23 3 33 9 27 17Z',
    jours = Array.from({ length: 7 }, (_, i) => `M${6.7 + i * 3.1} 20.500h.1`),
    // Virus, champignons et parasites : un virus à piquants, un filament, une levure, un moustique, une goutte.
    virion = (x, y, r = 5) =>
      rond(x, y, r) +
      Array.from({ length: 8 }, (_, i) => {
        const q = i * 0.785,
          au = (d) => `${(x + Math.cos(q) * d).toFixed(1)} ${(y + Math.sin(q) * d).toFixed(1)}`;
        return `M${au(r)} ${au(r + 2.2)}`;
      }).join(''),
    filament = (x, y) =>
      `M${x} ${y}v-6l-4-4v-4M${x} ${y - 6}l4-4v-4M${x + 4} ${y - 10}l4-1M${x - 4} ${y - 10}l-4-1`,
    levure = (x, y) => rond(x, y, 3) + rond(x + 4, y - 3.4, 1.9),
    moustique = (x, y) =>
      `M${x} ${y}v9M${x} ${y + 3}q-8-8-10-4t10 5q8-9 10-5t-10 5M${x} ${y + 6}l-6 7M${x} ${y + 6}l6 7M${x} ${y}v-6${rond(x, y - 1.5, 1.6)}`,
    goutteDe = (x, y) =>
      `M${x} ${y}q-4.500 5.500-4.500 8.500a4.500 4.500 0 0 0 9 0q0-3-4.500-8.500Z`,
    monte = (x, y) => `M${x} ${y}v-14m-4 4.500 4-4.500 4 4.500`,
    baisse = (x, y) => `M${x} ${y}v14m-4-4.500 4 4.500 4-4.500`,
    doigt = 'M5 30V14q0-11 10-11t10 11v16',
    ongleEntier = 'M9 22v-8q0-7 6-7t6 7v8q-6 3-12 0Z',
    poche = 'M4 3h13v15H4ZM10.500 18v4q0 6 7 6M4 8h13',
    crane = `${rond(16, 17, 12)}M11 15h.1M21 15h.1M13 22.500q3 1.500 6 0`,
    intestin = 'M29 5H11a5 5 0 0 0 0 10h11a5 5 0 0 1 0 10H4',
    main5 =
      'M8 29v-7l-3.500-6q-.5-2 1-2t3 2.500V6.500q0-1.500 1.500-1.500T11.500 6.500V13V4.500q0-1.500 1.700-1.500t1.700 1.500V13V6q0-1.500 1.600-1.500T18 6v8V9.500Q18 8 19.500 8T21 9.500V20q0 3-2.500 5v4',
    tete = `${rond(16, 16, 12.5)}M12 23q4-2.500 8 0`,
    // Os et goutte : un os, trois vertèbres, une seringue, un pied, un bonhomme debout, une horloge, un tube.
    osLong =
      'M12 8a3.500 3.500 0 1 1 4-5 3.500 3.500 0 1 1 4 5v16a3.500 3.500 0 1 1-4 5 3.500 3.500 0 1 1-4-5Z',
    vertebre = (y) => `M5 ${y}h15v6H5ZM20 ${y + 1.5}l6 2.500`,
    vertebreTassee = (y) => `M5 ${y + 4}l15-3.500V${y + 6}H5ZM20 ${y + 2}l6 2`,
    pied = 'M8 2v13q0 4-3 7-3 5 2 6h20q5-1 2.500-5Q22 20 18 15V2',
    debout = `${rond(8, 5, 3.2)}M8 8.200V19M2.500 12.500h11M8 19l-4 10M8 19l4 10`,
    horloge = (x, y, r = 7) => `${rond(x, y, r)}M${x} ${y - r * 0.6}V${y}l${r * 0.45} ${r * 0.3}`,
    tubeSang = 'M9 3h9M10.500 3v22a3 3 0 0 0 6 0V3',
    fleche = (x, y, l = 9) => `M${x} ${y}h${l}m-3.500-3.500 3.500 3.500-3.500 3.500`,
    assiette = `${rond(16, 16, 11)}${rond(16, 16, 6.5)}`,
    // Contraception et grossesse : une plaquette, un biberon, des contractions, un bras, un ruban, un stérilet.
    blister = (pleines = 12) =>
      'M3 5h27v23H3Z' +
      Array.from({ length: 12 }, (_, i) =>
        rond(8 + (i % 4) * 5.7, 10.5 + Math.floor(i / 4) * 6, i < pleines ? 2 : 0.4),
      ).join(''),
    contractions = 'M2 25h3q3 0 4.500-9t3-9 3 9 4.500 9h3q3 0 4.500-9t3-9 3 9 4.500 9h3',
    biberon = 'M8 11h13v15q0 3-3 3h-7q-3 0-3-3ZM10 11q0-4 3-5 0-4 1.500-4t1.500 4q3 1 3 5',
    lune = (x, y) => `M${x} ${y}a8 8 0 1 0 9 11 7 7 0 0 1-9-11Z`,
    sterilet = 'M7 9h18M16 9v16M16 25l-1.500 5M16 25l1.500 5',
    // Œil : l’œil et son iris, une pupille, une ordonnance, un livre, une fleur, un cadran de pression.
    iris = rond(16, 16, 5.8),
    oeilA = (x = 0, y = 0, p = 2.4) =>
      `M${x + 2} ${y + 16}c5-8 23-8 28 0-5 8-23 8-28 0Z${rond(x + 16, y + 16, 5.8)}${rond(x + 16, y + 16, p)}`,
    feuille = (x = 0) =>
      `M${x + 5} 3h15l5 5v21H${x + 5}ZM${x + 9} 10h9M${x + 9} 15h12M${x + 9} 20h12`,
    livre = (x = 0, y = 0) =>
      `M${x + 2} ${y + 8}q7-3.500 14 0 7-3.500 14 0v17q-7-3.500-14 0-7-3.500-14 0ZM${x + 16} ${y + 8}v17`,
    fleur = (x, y) =>
      `${rond(x, y, 2)}${[0, 72, 144, 216, 288]
        .map((a) =>
          rond(
            x + 4.6 * Math.sin((a * Math.PI) / 180),
            y - 4.6 * Math.cos((a * Math.PI) / 180),
            2.4,
          ),
        )
        .join('')}M${x} ${y + 7}V${y + 16}`,
    cadran = (x, y, a, r = 9) =>
      `M${x - r} ${y}a${r} ${r} 0 1 1 ${2 * r} 0M${x} ${y}L${x + (r - 2.5) * Math.sin((a * Math.PI) / 180)} ${y - (r - 2.5) * Math.cos((a * Math.PI) / 180)}`,
    dendrite = (x, y) =>
      `M${x} ${y}l3-3 3 1 3-4M${x + 3} ${y - 3}l-1-3M${x + 6} ${y - 2}l2 2.500M${x + 9} ${y - 6}l3-.500M${x + 9} ${y - 6}l-1-2.500`,
    // Souffle et allergie : un inhalateur et sa bouffée, un flacon pour le nez, un stylo, une guêpe, un masque, une cellule.
    spray = (x = 0, y = 0) =>
      `M${x + 3} ${y + 9}V${y + 1}h9v8M${x + 1} ${y + 9}h13v11h9v8H${x + 1}Z`,
    bouffee = (x, y) => `M${x} ${y}l5-2.500M${x} ${y + 3.5}h6M${x} ${y + 7}l5 2.500`,
    flaconNez = (x, y) =>
      `M${x} ${y + 12}h12v15h-12ZM${x + 3} ${y + 12}v-5h6v5M${x + 4.5} ${y + 7}v-6h3v6`,
    stylo = (x, y) =>
      `M${x} ${y + 4}h8v20h-8ZM${x + 1.5} ${y + 4}v-3h5v3M${x + 4} ${y + 24}v5M${x + 2} ${y + 9}h4v8h-4Z`,
    guepe = (x, y) =>
      `${rond(x, y, 2.2)}M${x} ${y + 3}q-6 6 0 13 6-7 0-13ZM${x - 2.6} ${y + 8}h5.200M${x - 2.2} ${y + 11.5}h4.400M${x} ${y + 16}v4M${x - 1} ${y + 3.5}q-10-7-10-1 1 5 9 3M${x + 1} ${y + 3.5}q10-7 10-1-1 5-9 3`,
    masque = `${rond(16, 14, 11.5)}M8 14q8-5 16 0v5q-2 6-8 6t-8-6ZM16 25v6`,
    eosino = (x, y) =>
      `${rond(x, y, 10)}${rond(x - 3.6, y - 2, 3.4)}${rond(x + 3.6, y - 2, 3.4)}M${x - 4} ${y + 5}h.1M${x} ${y + 4}h.1M${x + 4} ${y + 5}h.1M${x - 2} ${y + 7}h.1M${x + 2} ${y + 7}h.1`,
    brique = (x, y, l = 13) => `M${x} ${y}h${l}v8h${-l}Z`,
    // Anticancéreux : un flocon, un rayon, une croix, un sac de perfusion et sa goutte, un testicule, une cellule en deux.
    flocon = (x, y, r = 5) =>
      [0, 60, 120]
        .map((a) => {
          const u = r * Math.cos((a * Math.PI) / 180),
            v = r * Math.sin((a * Math.PI) / 180);
          return `M${(x - u).toFixed(1)} ${(y - v).toFixed(1)}L${(x + u).toFixed(1)} ${(y + v).toFixed(1)}`;
        })
        .join(''),
    croix = (x, y, c = 12) => `M${x} ${y}l${c} ${c}M${x + c} ${y}l${-c} ${c}`,
    rayons = (x, y) => `M${x} ${y}l-9 5M${x + 2} ${y + 6}l-10 2M${x} ${y + 12}l-9-1`,
    perfusion = (x = 0, y = 0) =>
      `M${x + 4} ${y + 2}h14v15q0 2-2 2h-10q-2 0-2-2ZM${x + 4} ${y + 8}h14M${x + 11} ${y + 19}v3${goutteDe(
        x + 11,
        y + 22,
      )
        .replace(/4\.500/g, '2.500')
        .replace(/5\.500/g, '3')
        .replace(/8\.500/g, '4.500')}`,
    boule = (x, y, r = 3) => rond(x, y, r),
    // Une main qui tremble, et l’âge du patient.
    mainTremble = (age) => ({
      cadre: [0, 6, 226, 196],
      trait: [[main, 20, 36, 5]],
      cible: 'M26 62q-14 14 0 28M8 54q-22 22 0 44M168 62q14 14 0 28M186 54q22 22 0 44',
      mots: [[100, 34, age]],
    });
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
    phlebiteRein: picto([[jambe], [rein, 17, 0]], `${caillot}M14.5 2v5M14.5 13v7`, [7, 1, 40, 30]),
    phlebiteGrossesse: picto(
      [[jambe], [foetus, 22, 0]],
      `${caillot}M14.5 2v5M14.5 13v7`,
      [7, 1, 44, 30],
    ),
    superficielle: picto(
      jambe,
      `M23 3q3 3 0 6.5t0 6.5 1 6${rond(23.5, 12.5, 1.7)}`,
      [6, 0, 22, 31],
    ),
    tihRein: picto([[rein, -2]], chute, [2, 1, 42, 30]),
    tihFoie: picto([[foie, 0, 3]], chute, [1, 2, 43, 29]),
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
      [
        [marks.lungs],
        ['M7 26a7 7 0 0 1 0-10l9-9a7 7 0 0 1 10 10l-9 9a7 7 0 0 1-10 0Zm5-15 9 9', 31, 8, 0.5],
      ],
      embole,
      [1, 2, 46, 28],
    ),
    embolieChoc: picto(marks.lungs, `${embole}M37 5v20m-3.5-3.5L37 25l3.5-3.5`, [1, 2, 41, 28]),
    infarctus: picto(
      'M16 27 5 17C-1 9 9 3 16 11 23 3 33 9 27 17Z',
      'M1 20h6l1.5-2.5L10 20h1.5l1-11q4-1.5 6.5 1.5T22 20h9',
    ),
    avc: picto([[marks.brain, -1]], `${rond(29, 25, 5.5)}M29 21.8V25l2.3 1.5`, [2, 2, 34, 30]),
    // ---------- Douleur et inflammation : mécanismes ----------
    prostaglandines: {
      cadre: [6, 60, 258, 100],
      trait: rond(44, 110, 32) + rond(222, 110, 36),
      cible: 'M84 110h94m-13-10 13 10-13 10',
      bloque: [[128, 110]],
      mots: [
        [44, 118, 'AA'],
        [222, 118, 'PG'],
      ],
    },
    deuxCox: cyclooxygenases('M106 58h62m-13-10 13 10-13 10M106 162h62m-13-10 13 10-13 10', [
      [130, 58],
      [130, 162],
    ]),
    coxSeule: cyclooxygenases('M106 162h62m-13-10 13 10-13 10', [[130, 162]]),
    plaquettesLibres: {
      cadre: [0, 60, 270, 100],
      trait:
        rond(42, 110, 34) +
        rond(228, 110, 34) +
        'M76 98h12v24H76M194 98h-12v24h12M8 92-2 82M8 128l-10 10M262 92l10-10M262 128l10 10',
      cible: `M100 110h70${rond(100, 110, 5)}${rond(170, 110, 5)}`,
    },
    noyau: {
      cadre: [6, 22, 256, 176],
      trait: `M10 110a124 84 0 1 0 248 0 124 84 0 1 0-248 0${rond(172, 110, 54)}`,
      cible:
        'M36 98l12-7 12 7v14l-12 7-12-7ZM68 105h52m-13-10 13 10-13 10M136 98c12-18 24-18 36 0s24 18 36 0M136 122c12 18 24 18 36 0s24-18 36 0M154 93v34M172 98v24M190 93v34',
    },
    glutathion: {
      cadre: [30, 24, 226, 150],
      trait: [[foie, 20, 16, 6]],
      cible: 'M232 44v112m-14-14 14 14 14-14',
      mots: [[102, 96, 'GSH']],
    },
    recapture: {
      cadre: [16, 4, 238, 204],
      trait: `${synapse}M20 186h230M20 204h230`,
      cible: recapture,
      bloque: [[84, 140]],
    },
    double: {
      cadre: [16, 4, 238, 218],
      trait: `${synapse}M20 200h146M234 200h16M20 218h146M234 218h16M164 162q2 28 36 30 34-2 36-30M192 192v26M208 192v26`,
      cible: `${recapture}${rond(200, 150, 21)}`,
      bloque: [[84, 140]],
      mots: [[200, 158, 'µ']],
    },
    changeMorphine: {
      cadre: [30, 18, 206, 196],
      trait: [[foie, 38, 6, 5.6]],
      cible: 'M132 138v40m-14-14 14 14 14-14',
      mots: [[132, 208, 'Morphine']],
    },
    muPlein: mu(`${opioide}${jauge(9)}`),
    muPartiel: mu(`${opioide}${jauge(3)}M212 118h50`),
    muVide: {
      ...mu(opioide, `${rond(176, 48, 20)}M156 60l-20 11`),
      bloque: [[146, 66, 0.7]],
    },
    // ---------- Douleur et inflammation : indications ----------
    colique: picto(rein, 'M9 24.5l2.5-1 1 2.5-2.5 1ZM28.5 2l-4.5 7.5h5.5L25 17', [4, 1, 28, 29]),
    regles: picto(marks.uterus, 'M29 2l-4.5 7.5h5.5L25.5 17M16 18v5', [2, 1, 30, 28]),
    spondyloarthrite: picto(
      [[marks.spine, -4]],
      'M26 8c1 3 4.5 4.5 4.5 8.5a4.5 4.5 0 0 1-9 0c0-2 1-3 1.7-4.7 1 .6 1.4 1.3 1.5 2.5 1-1.7 1.5-3.7 1.3-6.3Z',
      [4, 1, 29, 30],
    ),
    infiltration: picto(
      marks.joint,
      'M30 1l-3 3m-2-3.5 5.5 5.5M24.5 3.5l4 4-5.5 5.5-4-4ZM20.5 11.5l-3 3',
      [2, 0, 30, 29],
    ),
    surrenaleLente: picto(
      'M12 13c-6-3-9.5 3-8.5 9 1 6 8 7 8.5 1 .2-2-2-3-1.5-5s2-3 1.5-5ZM20 13c6-3 9.5 3 8.5 9-1 6-8 7-8.5 1-.2-2 2-3 1.5-5s-2-3-1.5-5ZM12 18q3 1 3 5v6M20 18q-3 1-3 5v6',
      'M3.5 11Q4 4 8 4t5 6.5Q8 8 3.5 11ZM28.5 11Q28 4 24 4t-5 6.5Q24 8 28.5 11ZM16 1v8m-2-2 2 2 2-2',
      [2, 0, 28, 30],
    ),
    surrenaleAigue: picto(
      'M12 13c-6-3-9.5 3-8.5 9 1 6 8 7 8.5 1 .2-2-2-3-1.5-5s2-3 1.5-5ZM20 13c6-3 9.5 3 8.5 9-1 6-8 7-8.5 1-.2-2 2-3 1.5-5s-2-3-1.5-5ZM12 18q3 1 3 5v6M20 18q-3 1-3 5v6M3.5 11Q4 4 8 4t5 6.5Q8 8 3.5 11ZM28.5 11Q28 4 24 4t-5 6.5Q24 8 28.5 11Z',
      'M37 4l-5 9h6l-5 9M32 27h10',
      [2, 2, 41, 28],
    ),
    horton: picto(
      marks.mind,
      'M22 21q1.5-4-.5-7.5t1.5-6.5M21.7 14.5q3 .5 5-1.5M22 10.5q-2.5-.5-3-3',
    ),
    sclerose: {
      cadre: [2, 62, 262, 96],
      trait: `${rond(34, 110, 20)}M20 96 6 80M20 124 6 140M54 110h210M76 90h48q8 0 8 8v24q0 8-8 8H76q-8 0-8-8V98q0-8 8-8ZM210 90h42q8 0 8 8v24q0 8-8 8h-42q-8 0-8-8V98q0-8 8-8Z`,
      cible:
        'M148 90h10m10 0h6m10 0h4M146 130h6m10 0h12m8 0h6M140 98v6m0 12v8M194 96v8m0 10v10M176 66l-10 17h12l-10 17',
    },
    maturation: picto(
      [[foetus], [marks.lungs, 29, 0]],
      [
        [35.5, 19],
        [38.8, 22.5],
        [35.2, 24],
        [54.5, 19],
        [51.2, 22.5],
        [54.8, 24],
      ]
        .map(([x, y]) => rond(x, y, 1.1))
        .join(''),
      [3, 1, 58, 28],
    ),
    meningite: picto(
      [[marks.brain, -1]],
      [
        [29, 8],
        [32.5, 10.5],
        [30, 23],
        [33.5, 20.5],
      ]
        .map(([x, y]) => rond(x, y, 2))
        .join(''),
      [2, 2, 35, 30],
    ),
    fievreGrossesse: picto([[foetus], [marks.fever, 23]], 'M40 10v13', [3, 1, 46, 29]),
    palier: picto('M2 28v-7h9v-7h9v-7h10v21Z', 'M11 28V14h9v14Z', [0, 5, 32, 25]),
    titration: picto([[marks.needle, -3]], 'M27 29h4v-4h4v-4h4v-4h4', [1, 2, 44, 29]),
    patch: {
      cadre: [30, 26, 212, 168],
      trait:
        'M52 34h168q14 0 14 14v104l-36 34H52q-14 0-14-14V48q0-14 14-14ZM234 152h-24q-12 0-12 12v22',
      mots: [[134, 118, '72 h']],
      cible: 'M70 62h128M70 150h100',
    },
    sirop: picto(
      'M9 13q0-3 3-3h8q3 0 3 3v14q0 2-2 2H11q-2 0-2-2ZM12 10V5h8v5M11.5 5h9',
      'M12 17h8M12 21h8M12 25h8',
      [6, 3, 20, 28],
    ),
    langue: picto(
      'M2 14q7-9 11-6l3 1.5L19 8q4-3 11 6-5 13-14 13T2 14ZM6 14q10-3 20 0M9 14.5q0 8 7 8t7-8M12 19q4-4 8 0',
      rond(16, 20.5, 1.7),
      [0, 4, 32, 26],
    ),
    surdose: picto(
      'M2 13q14-18 28 0Q16 31 2 13ZM16 6.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 1 0 0-13',
      `${rond(16, 13, 1)}M2 28h9q2-4 4 0h15`,
      [0, 2, 32, 29],
    ),
    // ---------- Métabolisme : mécanismes ----------
    hmgcoa: {
      cadre: [30, 10, 206, 206],
      trait: [[foie, 22, -14, 7.2]],
      cible: 'M132 132v50m-13-13 13 13 13-13',
      bloque: [[132, 152]],
      mots: [
        [116, 82, 'HMG‑CoA'],
        [132, 208, 'Cholestérol'],
      ],
    },
    absorption: {
      cadre: [4, 0, 232, 206],
      trait:
        'M10 142V96q0-26 20-26t20 26v30q0 10 10 10t10-10V96q0-26 20-26t20 26v30q0 10 10 10t10-10V96q0-26 20-26t20 26v30q0 10 10 10t10-10V96q0-26 20-26t20 26v46M10 176h220M10 202h220',
      cible: `M120 44v116m-13-13 13 13 13-13${rond(62, 48, 6)}${rond(178, 48, 6)}`,
      bloque: [[120, 104]],
      mots: [[120, 22, 'Cholestérol']],
    },
    ppar: {
      cadre: [6, 36, 256, 150],
      trait: 'M62 46c-14 28-46 54-46 82a46 46 0 0 0 92 0c0-28-32-54-46-82Z',
      cible:
        'M126 128h52m-13-12 13 12-13 12M224 100c-5 10-16 19-16 29a16 16 0 0 0 32 0c0-10-11-19-16-29Z',
      mots: [
        [62, 138, 'TG'],
        [156, 92, 'PPARα'],
      ],
    },
    pcsk9: {
      cadre: [6, 2, 262, 216],
      trait: `${rond(84, 92, 32)}M45 118q2 32 39 34 37-2 39-34M75 152v56M93 152v56M10 172h52M106 172h152M10 194h52M106 194h152${rond(204, 116, 42)}`,
      cible: 'M204 6v28l-24 32M204 34l24 32',
      mots: [
        [84, 100, 'LDL'],
        [204, 120, 'PCSK9'],
      ],
    },
    neoglucogenese: {
      cadre: [16, 30, 250, 166],
      trait: [[foie, 4, 14, 6]],
      cible: `M124 88h76m-13-12 13 12-13 12${glucose(236, 62)}${glucose(246, 96)}${glucose(230, 130)}`,
      bloque: [[152, 88]],
      mots: [[214, 178, 'Glucose']],
    },
    canalK: {
      cadre: [18, 2, 276, 204],
      trait: `M98 32a86 86 0 1 0 24 0M98 14v38M122 14v38${rond(84, 132, 26)}`,
      cible: `M110 88V8m-11 11 11-11 11 11${rond(150, 138, 6)}${rond(176, 118, 6)}${rond(214, 134, 6)}${rond(238, 112, 6)}${rond(256, 138, 6)}`,
      bloque: [[110, 44]],
      mots: [
        [136, 26, 'K⁺', 'left'],
        [84, 140, 'β'],
        [246, 176, 'Insuline'],
      ],
    },
    touteLaJournee: {
      cadre: [4, 32, 260, 156],
      trait: [
        ['M10 160h248M38 160v-10M86 160v-10M182 160v-10M230 160v-10'],
        [
          'M22 112a21 21 0 0 1 0-30l30-30a21 21 0 0 1 30 30l-30 30a21 21 0 0 1-30 0ZM37 67l30 30',
          87,
          48,
          0.9,
        ],
      ],
      cible: Array.from({ length: 9 }, (_, i) => {
        const a = Math.PI * (1 - (i + 0.5) / 9);
        return rond(134 + 96 * Math.cos(a), 156 - 108 * Math.sin(a), 5);
      }).join(''),
      mots: [[134, 184, '24 h']],
    },
    incretines: {
      cadre: [16, 8, 246, 196],
      trait:
        'M24 14v154h230M24 128c40 0 44-84 84-84s40 84 84 84h60M24 100h10m9 0h10m90 0h10m9 0h10m9 0h10m9 0h10m9 0h10',
      cible: `${rond(84, 118, 5.5)}${rond(108, 106, 5.5)}${rond(132, 118, 5.5)}${rond(96, 140, 5.5)}${rond(120, 140, 5.5)}`,
      mots: [
        [108, 198, 'Insuline'],
        [198, 40, 'Glycémie'],
      ],
    },
    dpp4: {
      cadre: [6, 28, 246, 164],
      trait:
        Array.from({ length: 8 }, (_, i) => rond(26 + i * 29, 88, 12)).join('') +
        Array.from({ length: 7 }, (_, i) => `M${38 + i * 29} 88h5`).join(''),
      cible: `M56 168 88 104M80 168 48 104${rond(50, 179, 11)}${rond(86, 179, 11)}`,
      bloque: [[68, 136]],
      mots: [
        [128, 52, 'GLP‑1'],
        [128, 162, 'DPP‑4', 'left'],
      ],
    },
    glp1: {
      cadre: [6, 20, 258, 182],
      trait: [
        [
          'M38 100q2 32 47 34 45-2 47-34M76 134v62M94 134v62M10 154h52M108 154h148M10 176h52M108 176h148',
        ],
        [marks.stomach, 170, 28, 2.9],
      ],
      cible: rond(85, 70, 38),
      mots: [[85, 78, 'GLP‑1']],
    },
    sglt2: {
      cadre: [12, 14, 214, 196],
      trait: nephron,
      cible: `M51 42c12-22 16 22 26 0s14 6 14 22${glucose(204, 112, 10)}${glucose(204, 142, 10)}${glucose(204, 172, 10)}`,
      bloque: [[72, 36]],
    },
    glut4: {
      cadre: [6, 4, 256, 204],
      trait:
        'M10 118h48M102 118h58M212 118h46M10 140h48M102 140h58M212 140h46M48 66q2 28 32 30 30-2 32-30M72 96v58M88 96v58M168 104v50M204 104v50',
      cible: `${rond(80, 60, 20)}M186 84v78m-13-13 13 13 13-13${glucose(168, 58)}${glucose(206, 48)}${glucose(150, 186)}${glucose(222, 188)}`,
      mots: [[80, 26, 'Insuline']],
    },
    // ---------- Métabolisme : indications ----------
    ldlSousStatine: {
      cadre: [10, 6, 240, 200],
      trait: pilule(66, 116, 1),
      cible: `M118 116h28M132 102v28${pilule(200, 116, 1)}M170 40V14m-9 9 9-9 9 9`,
      mots: [
        [128, 38, 'LDL'],
        [66, 200, 'Statine'],
      ],
    },
    triglycerides: {
      cadre: [12, 18, 236, 190],
      trait: pancreas,
      cible: 'M206 126l-22 34h28l-22 38',
      mots: [[128, 42, 'TG : 5 g/L ou plus']],
    },
    familiale: picto(
      `M4 3h7v7H4ZM11 6.5h10${rond(24.5, 6.5, 3.5)}M16 6.5v8M5.5 19.5v-5h21v5M16 14.5v5M2 19.5h7v7H2ZM23 19.5h7v7h-7Z${rond(16, 23, 3.5)}`,
      'M4 10l7-7M4 6.5 7.5 3M7.5 10 11 6.5M2 26.5l7-7M2 23l3.5-3.5M5.5 26.5 9 23M13.5 25.5l5-5M12.7 23l3.3-3.4M16 26.4l3.4-3.4',
      [0, 1, 32, 28],
    ),
    premier: {
      cadre: [6, 20, 238, 184],
      trait: 'M10 198v-50h72v-44h86v58h72v36Z',
      cible: glucose(125, 66, 30),
      mots: [[125, 158, '1']],
    },
    insuffisanceCardiaque: picto(
      'M16 27 5 17C-1 9 9 3 16 11 23 3 33 9 27 17Z',
      'M8 15.5q1.6-2 3.2 0t3.2 0 3.2 0 3.2 0 3.2 0M11.2 20q1.6-2 3.2 0t3.2 0 3.2 0',
    ),
    poidsSemaine: {
      cadre: [2, 52, 264, 152],
      trait:
        'M20 58h120q14 0 14 14v112q0 14-14 14H20q-14 0-14-14V72q0-14 14-14ZM42 116a38 38 0 0 1 76 0ZM180 78h82v92h-82ZM180 102h82M200 66v20M242 66v20',
      cible: 'M80 112l18-24',
      mots: [[221, 146, '7 j']],
    },
    type1: {
      cadre: [12, 14, 236, 196],
      trait: pancreas,
      cible: 'M190 172c-12-18-36-18-36 0s24 18 36 0 36-18 36 0-24 18-36 0',
      mots: [[128, 38, 'Type 1']],
    },
    sucreGrossesse: picto([[foetus]], glucose(37, 16, 5.5), [3, 3, 41, 26]),
    acidocetose: {
      cadre: [30, 10, 200, 176],
      trait: 'M40 16h70v66q0 18-20 18H60q-20 0-20-18ZM40 50h70M75 100v34q0 22 22 22h34',
      cible: 'M192 102v66m-14-14 14 14 14-14',
      mots: [[192, 88, 'pH']],
    },
    pompe: {
      cadre: [4, 50, 222, 164],
      trait: `M20 56h112q12 0 12 12v74q0 12-12 12H20q-12 0-12-12V68q0-12 12-12ZM22 74h76v44H22Z${rond(121, 82, 7)}${rond(121, 108, 7)}M144 114h26q24 0 24 24v24${rond(194, 186, 24)}`,
      cible: 'M28 108h14V94h14v8h14V86h14v16h8M194 176v20M184 186h20',
    },
    avantRepas10: repas('M134 124V64a60 60 0 0 1 52 30Z', '10 min'),
    avantRepas30: repas('M134 124V64a60 60 0 0 1 0 120Z', '30 min'),
    chaqueRepas: repas(pilule(134, 124, 0.62)),
    laiteuse: {
      cadre: [30, 30, 192, 170],
      trait: 'M96 36h60v22H96ZM102 58v16q-18 6-18 24v80q0 14 14 14h56q14 0 14-14V98q0-18-18-24V58',
      cible: `M58 92q-18 34 0 68m-14-9 14 9 7-15M194 160q18-34 0-68m14 9-14-9-7 15${[
        [104, 112],
        [126, 100],
        [148, 114],
        [112, 138],
        [138, 142],
        [120, 166],
        [148, 170],
        [100, 162],
      ]
        .map(([x, y]) => rond(x, y, 3))
        .join('')}`,
    },
    sansPic: {
      cadre: [14, 22, 240, 190],
      trait: 'M24 28v146h224M80 168v12M136 168v12M192 168v12M248 168v12',
      cible: 'M24 172c10-60 20-74 44-74h180',
      mots: [[136, 208, '24 h']],
    },
    // ---------- Psychiatrie et neurologie : mécanismes ----------
    chlorePlusSouvent: canalChlore(
      `M12 200${Array.from({ length: 9 }, () => 'h13v-30h11v30').join('')}h16`,
    ),
    chlorePlusLongtemps: canalChlore('M12 200h20v-30h84v30h24v-30h84v30h20'),
    placePrise: {
      ...mu(opioide, `${rond(176, 48, 20)}M156 60l-20 11`),
      bloque: [[146, 66, 0.7]],
      mots: [[38, 122, 'BZD']],
    },
    dormirZ: {
      cadre: [12, 4, 232, 198],
      trait: lit,
      cible: 'M128 34h48l-48 52h48M194 20h34l-34 36h34',
    },
    serotonine: {
      cadre: [16, 4, 238, 204],
      trait: `${synapse}M20 186h230M20 204h230`,
      cible: recapture,
      bloque: [[84, 140]],
      mots: [[202, 162, '5‑HT']],
    },
    deuxRecaptures: bloquees(['5‑HT', 1], ['NA', 1]),
    deuxRecapturesEtPlus: bloquees(['5‑HT', 1], ['NA', 1], ['ACh']),
    d2: bloquees(['D2']),
    d2Et5ht2a: bloquees(['D2'], ['5‑HT2A']),
    recaptureDopamine: bloquees(['DA', 1], ['NA', 1]),
    histamine: bloquees(['H1']),
    recaptureEtRecepteurs: {
      cadre: [16, 4, 238, 204],
      trait: `${synapse}M20 204h84M156 204h84M104 178q0 26 26 26t26-26`,
      cible: `${recapture}M130 196v-22m-8 8 8-8 8 8`,
      bloque: [[84, 140]],
      mots: [[202, 162, '5‑HT']],
    },
    // La lune prend place sur un récepteur, l’autre récepteur est bloqué.
    imiteMelatonine: {
      cadre: [22, 6, 216, 186],
      trait:
        'M28 122h22M112 122h36M210 122h22M28 144h22M112 144h36M210 144h22M50 92q0 34 31 34 31 0 31-34M66 122v38M96 122v38M148 92q0 34 31 34 31 0 31-34M164 122v38M194 122v38',
      cible: 'M92 34a30 30 0 1 0 18 52 34 34 0 0 1-18-52Z',
      bloque: [[179, 84]],
      mots: [
        [81, 188, 'MT'],
        [179, 188, '5‑HT2C'],
      ],
    },
    canalCalciqueNeurone: {
      cadre: [4, 4, 252, 178],
      trait: `M10 86h70M180 86h70M10 108h70M180 108h70${canal(130)}`,
      cible: 'M130 40v128m-12-12 12 12 12-12',
      bloque: [[130, 98]],
      mots: [[130, 30, 'Ca²⁺']],
    },
    // Le récepteur alpha‑2 est sur le neurone qui libère : il freine, on le bloque.
    freinAlpha2: {
      cadre: [16, 4, 238, 204],
      trait: `${synapse}M20 186h230M20 204h230`,
      cible: `M62 98v18a22 22 0 0 0 44 0V98${[
        [150, 122],
        [172, 140],
        [196, 124],
        [150, 158],
        [208, 156],
        [178, 170],
      ]
        .map(([x, y]) => rond(x, y, 5))
        .join('')}`,
      bloque: [[84, 114]],
      mots: [[52, 168, 'α2']],
    },
    // L’enzyme ouvre la bouche sur la sérotonine.
    monoamineOxydase: {
      cadre: [6, 10, 246, 188],
      trait: 'M84 104l48-34a60 60 0 1 0 0 68Z',
      cible: `${rond(166, 104, 7)}${rond(196, 74, 7)}${rond(200, 134, 7)}${rond(232, 104, 7)}`,
      bloque: [[120, 104]],
      mots: [
        [58, 112, 'MAO'],
        [204, 40, '5‑HT, NA'],
      ],
    },
    canalSodique: {
      cadre: [4, 4, 252, 178],
      trait: `M10 86h70M180 86h70M10 108h70M180 108h70${canal(130)}`,
      cible: 'M130 40v128m-12-12 12 12 12-12',
      bloque: [[130, 98]],
      mots: [[130, 30, 'Na⁺']],
    },
    sv2a: {
      cadre: [18, 2, 228, 212],
      trait: `M112 4v28C54 50 30 82 30 128q0 24 24 24h152q24 0 24-24c0-46-24-78-82-96V4M24 194h216M24 212h216${rond(76, 116, 19)}${rond(184, 116, 19)}${rond(130, 170, 4)}${rond(96, 174, 4)}${rond(164, 174, 4)}`,
      cible: `${rond(130, 92, 27)}${rond(120, 86, 3)}${rond(136, 82, 3)}${rond(140, 98, 3)}${rond(124, 102, 3)}M108 76l-10-9M130 65V52M152 76l10-9`,
    },
    plusieursCibles: {
      cadre: [-4, 4, 268, 178],
      trait: [
        ['M2 86h22M100 86h60M236 86h22M2 108h22M100 108h60M236 108h22'],
        [canal(130), -42, 0, 0.8],
        [canal(130), 94, 0, 0.8],
      ],
      cible: 'M62 40v128m-12-12 12 12 12-12M198 40v128m-12-12 12 12 12-12',
      bloque: [[62, 92]],
      mots: [
        [62, 30, 'Na⁺'],
        [198, 30, 'GABA'],
      ],
    },
    // ---------- Neurologie : mécanismes ----------
    gabaTransaminase: gobeur('GABA‑T', 'GABA'),
    maoB: gobeur('MAO‑B', 'Dopamine'),
    comt: gobeur('COMT', 'Lévodopa'),
    achCerveau: gobeur('AChE', 'ACh', [marks.brain, 190, 146, 1.6]),
    achMuscle: gobeur('AChE', 'ACh', [muscle, 178, 134, 2]),
    imiteDopamine: imite('D2'),
    cgrp: bloquees(['CGRP']),
    nmda: bloquees(['NMDA']),
    // La lévodopa passe du sang au cerveau, protégée par son inhibiteur.
    dopaCerveau: {
      cadre: [14, 14, 238, 180],
      trait: [['M128 20v56M128 128v60M144 20v56M144 128v60'], [marks.brain, 172, 66, 2.3]],
      cible: `${rond(56, 102, 17)}M56 56l36 12v32q0 28-36 42-36-14-36-42V68ZM98 102h66m-12-10 12 10-12 10`,
      mots: [[56, 109, 'L']],
    },
    // Sans dopamine, la balance penche du côté de l’acétylcholine.
    balanceAch: {
      cadre: [14, 30, 226, 160],
      trait: 'M130 44v128M96 172h68M56 92l148-38M204 54l-26 44h52ZM178 98q26 22 52 0',
      cible: 'M56 92l-28 46h56ZM28 138q28 24 56 0',
      bloque: [[56, 122]],
      mots: [
        [56, 184, 'ACh'],
        [204, 140, 'DA'],
      ],
    },
    resserreVaisseau: {
      cadre: [6, 26, 258, 178],
      trait: 'M10 56c50 0 62 40 125 40s75-40 125-40M10 174c50 0 62-40 125-40s75 40 125 40',
      cible: 'M135 34v42m-13-14 13 14 13-14M135 196v-42m-13 14 13-14 13 14',
    },
    lymphocyteB: {
      cadre: [26, 10, 212, 176],
      trait: rond(130, 132, 44),
      cible: 'M130 88V52L106 22M130 52l24-30M72 104l-18-12M68 148l-20 6M188 104l18-12M192 148l20 6',
      mots: [
        [130, 141, 'B'],
        [152, 66, 'CD20', 'left'],
      ],
    },
    // Des lymphocytes dans un vaisseau, le cerveau de l’autre côté de la paroi.
    barriere: {
      cadre: [14, 14, 232, 196],
      trait: [
        ['M18 20h224M18 108h84M158 108h84M18 124h84M158 124h84'],
        [`${rond(60, 62, 19)}${rond(200, 66, 19)}`],
        [marks.brain, 96, 146, 2.1],
      ],
      cible: `${rond(130, 58, 19)}M130 84v56m-11-11 11 11 11-11`,
      bloque: [[130, 112]],
    },
    ganglion: {
      cadre: [44, 26, 204, 170],
      trait:
        'M60 112c0-60 60-88 112-62 42 22 46 78 20 104M174 172c-28 14-42-10-66 2-32 14-48-22-48-62M192 154q24 12 46 2M174 172q26 20 58 10',
      cible: `${rond(98, 96, 14)}${rond(140, 80, 14)}${rond(168, 116, 14)}${rond(122, 136, 14)}`,
      bloque: [[196, 172]],
    },
    dhodh: {
      cadre: [10, 26, 226, 156],
      trait: `${rond(50, 104, 34)}${rond(196, 64, 30)}${rond(196, 144, 30)}`,
      cible: 'M94 104h58m-12-10 12 10-12 10',
      bloque: [[120, 104]],
    },
    // L’anticorps devrait être recyclé : la boucle est coupée.
    fcrn: {
      cadre: [52, 26, 172, 158],
      trait: 'M86 64a62 62 0 1 1-14 60m-14 14 14-16 16 14',
      cible: 'M130 142v-34l-24-28M130 108l24-28',
      bloque: [[192, 104]],
    },
    complementC5: {
      cadre: [6, 22, 248, 176],
      trait: 'M10 128h80M170 128h80M10 150h80M170 150h80',
      cible: 'M94 88h72v100H94ZM118 88v100M142 88v100',
      bloque: [[130, 50]],
      mots: [[164, 58, 'C5', 'left']],
    },
    moelleGaba: {
      ...imite('GABA‑B'),
      cadre: [-34, 26, 248, 168],
      trait: [
        ['M50 104h50M160 104h50M50 126h50M160 126h50M100 56q0 40 23 45v57M160 56q0 40-23 45v57'],
        [marks.spine, -54, 40, 4],
      ],
    },
    // Le réservoir de la fibre musculaire et sa porte ; dessous, les filaments.
    calciumFibre: {
      cadre: [24, 26, 212, 178],
      trait: 'M112 100H30V34h200v66h-82M30 176h84M146 176h84M66 196h128',
      cible: `M130 74v84m-12-12 12 12 12-12${rond(62, 66, 6)}${rond(92, 82, 6)}${rond(90, 52, 6)}`,
      bloque: [[130, 104]],
      mots: [[190, 76, 'Ca²⁺']],
    },
    nerfMuet: {
      cadre: [16, 4, 238, 204],
      trait: `${synapse}M20 170q115 24 230 0M20 190q115 24 230 0`,
      cible: `${rond(96, 70, 9)}${rond(134, 56, 9)}${rond(172, 70, 9)}${rond(116, 82, 9)}${rond(154, 82, 9)}`,
      bloque: [[135, 112]],
      mots: [[204, 144, 'ACh']],
    },
    motoneurone: {
      cadre: [20, 14, 226, 158],
      trait: `${rond(100, 122, 28)}M128 122h100M228 122l14-14M228 122l14 14M80 142l-22 18M72 118H44M112 148l8 18`,
      cible: `${rond(34, 40, 6)}${rond(58, 28, 6)}${rond(38, 66, 6)}${rond(66, 52, 6)}`,
      bloque: [[86, 80]],
      mots: [[84, 40, 'Glutamate', 'left']],
    },
    // ---------- Neurologie : indications ----------
    absences: picto(
      marks.child,
      `${rond(25, 5, 0.8)}${rond(29, 3.5, 0.8)}${rond(33.5, 2.5, 0.8)}`,
      [3, 1, 33, 30],
    ),
    west: picto(
      'M16 4a11 11 0 1 0 0 22 11 11 0 1 0 0-22m-5.5 10.5h2m7 0h2M13.5 20.5h5M16 4q-4 4 1 6',
      'M29 1l-2.500 4.500h3.500L27.500 10M35 4l-2.500 4.500h3.500L33.500 13M33 14l-2.500 4.500h3.500L31.500 23',
      [3, 0, 34, 28],
    ),
    parkinsonAge: mainTremble('78 ans'),
    parkinsonJeune: mainTremble('50 ans'),
    apomorphineRelais: picto(
      [[pilule(10, 16, 0.22)], [marks.needle, 20, 0]],
      'M1 27 19 5',
      [0, 1, 50, 30],
    ),
    raideurNeuroleptique: picto(
      [[marks.motor], [pilule(43, 16, 0.2)]],
      'M3 10v12M29 10v12M1 8h4M27 8h4M1 24h4M27 24h4',
      [0, 1, 51, 30],
    ),
    dyskinesies: picto(
      marks.motor,
      'M2 10q-3 3 0 5t0 5M-2 9q-3 3.500 0 6t0 6M30 10q3 3 0 5t0 5M34 9q3 3.500 0 6t0 6',
      [-5, 1, 42, 29],
    ),
    jambesSansRepos: {
      cadre: [12, 4, 232, 198],
      trait: lit,
      cible:
        'M168 92q9-12 18 0t18 0 18 0M176 70q9-12 18 0t18 0 18 0M92 24a26 26 0 1 0 26 37 23 23 0 0 1-26-37Z',
    },
    migraineDebut: picto([[marks.mind], [marks.clock, 30, 1, 0.62]], zigzag, [2, 1, 48, 30]),
    migraineEchec: picto(
      [[marks.mind], [pilule(40, 18, 0.2)]],
      `${zigzag}M33 26 48 10`,
      [2, 1, 47, 30],
    ),
    algieVasculaire: picto(
      marks.mind,
      'M1 6l-4 4.500h5.500L-1.500 15.500M4 19q-1.700 2.400-1.700 3.500a1.700 1.700 0 0 0 3.400 0q0-1.100-1.700-3.500Z',
      [-5, 1, 35, 30],
    ),
    calendrierMigraine: picto(
      'M3 6h26v23H3ZM3 12h26M9 3v5M23 3v5',
      [8, 13.4, 18.7, 24].map((x) => rond(x, 17.5, 1.5) + rond(x, 23.7, 1.5)).join(''),
    ),
    deuxEchecs: picto(
      [[pilule(10, 16, 0.24)], [pilule(32, 16, 0.24)]],
      'M1 27 19 5M23 27 41 5',
      [0, 3, 42, 26],
    ),
    nevriteOptique: picto(
      [[marks.eye], [marks.eye, 32, 0]],
      'M37 10l6 12M43 8.500l7 15M50 9l5.500 11',
      [1, 4, 62, 24],
    ),
    vertige: picto(
      tete,
      'M11.500 13.500q0-1 1-1 1.600 0 1.600 1.600 0 2.600-2.600 2.600-3 0-3-3.200 0-3.600 3.800-3.600M20.500 13.500q0-1 1-1 1.600 0 1.600 1.600 0 2.600-2.600 2.600-3 0-3-3.200 0-3.600 3.800-3.600M0 8q-4 8 0 16M32 8q4 8 0 16',
      [-3, 2, 38, 28],
    ),
    ptosis: picto(tete, 'M8.500 13h6M17.500 13h6M9.500 13q2 4 4 0M18.500 13q2 4 4 0'),
    syndromeGrippal: picto(
      [[marks.needle], [marks.fever, 28, 1]],
      'M27 6l3 3M27 13h4M27 20l3-3',
      [1, 1, 56, 31],
    ),
    fauteuil: picto(
      `${rond(12, 5, 2.5)}${rond(13, 22, 7)}M12 8v8h9l4 9h3M12 11.500h7`,
      'M31 12l-4 3h4l-4 3M30 25l3 3M26 28.500v3',
      [4, 1, 30, 31],
    ),
    hyperthermie: {
      cadre: [30, 14, 220, 180],
      trait: [[marks.fever, 24, 24, 5]],
      cible: 'M186 116l-16 26h22l-16 26',
      mots: [[212, 76, '41 °C']],
    },
    unMuscle: picto(muscle, 'M11 3v5M16 1.500v5M21 3v5M11 29v-5M16 30.500v-5M21 29v-5'),
    etatDeMal: picto(
      [[marks.brain], [marks.needle, 33, 0, 0.5], [marks.needle, 33, 15, 0.5]],
      eclair,
      [1, 0, 48, 31],
    ),
    sevrageAlcool: picto(
      `${bouteille}M4 20h13`,
      'M22 9q3-3 6 0t6 0M22 16q3-3 6 0t6 0M22 23q3-3 6 0t6 0',
      [2, 1, 34, 30],
    ),
    alcoolCirrhose: picto(
      [[`${bouteille}M4 20h13`], [foie, 19, 4, 0.8]],
      `${rond(25, 12, 1)}${rond(30, 10.5, 1)}${rond(27, 16.5, 1)}${rond(34, 13.5, 1)}`,
      [2, 1, 43, 30],
    ),
    angoisseAgee: picto(marks.cane, 'M20 4q2-3 4 0t4 0M21 9q2-3 4 0t4 0', [3, 1, 28, 29]),
    quatreSemaines: {
      cadre: [12, 4, 232, 198],
      trait: lit,
      cible: 'M192 14a34 34 0 1 0 34 48 30 30 0 0 1-34-48Z',
      mots: [[92, 60, '4 sem.']],
    },
    tropDeSomniferes: picto(
      'M16 2a11 11 0 1 0 0 22 11 11 0 1 0 0-22M9.5 12q1.8 1.8 3.6 0m5.8 0q1.8 1.8 3.6 0M14 18.5h4',
      pilule(8, 28, 0.09) + pilule(16, 28, 0.09) + pilule(24, 28, 0.09),
      [2, 0, 29, 33],
    ),
    toc: picto(
      'M16 10c-2 3-4.5 5.5-4.5 8a4.5 4.5 0 0 0 9 0c0-2.5-2.5-5-4.5-8Z',
      'M4 16A12 12 0 0 1 25 8.500m1-5.500v6.500h-6.500M28 16A12 12 0 0 1 7 23.500m-1 5.500v-6.500h6.5',
      [2, 1, 28, 30],
    ),
    adolescent: picto(
      'M14 8a10.5 10.5 0 1 0 0 21 10.5 10.5 0 1 0 0-21m-4.5 9h1m7 0h1m-8.5 7q4-4 8 0',
      nuage,
      [2, 0, 34, 31],
    ),
    depression: picto([[marks.mind, -6, 4]], nuage, [-6, 0, 42, 34]),
    gouttesLeSoir: picto(
      'M9 13q0-3 3-3h3q3 0 3 3v13q0 2-2 2H11q-2 0-2-2ZM11.5 10V6h4v4M12 6q-1-4 1.5-4T15 6M9 17h9',
      'M27 4a5.5 5.5 0 1 0 5 7.800A5 5 0 0 1 27 4ZM25 19q-1.8 2.6-1.8 3.800a1.8 1.8 0 0 0 3.6 0q0-1.2-1.8-3.800Z',
      [7, 0, 27, 30],
    ),
    voix: picto(marks.mind, 'M31 9q3 4 0 8M34.5 6q5 7 0 14', [2, 2, 38, 28]),
    voixResistantes: picto(
      [[marks.mind], [pilule(46, 10, 0.14)], [pilule(46, 23, 0.14)]],
      'M31 9q3 4 0 8M34.5 6q5 7 0 14M41 5l10 10M41 18l10 10',
      [2, 2, 50, 28],
    ),
    manie: picto(
      marks.mind,
      'M31 6l5-3M33 12h6M31 18l5 3M24 0l2-4M14 0l-1-5M4 4 0 0',
      [-1, -6, 41, 36],
    ),
    trijumeau: picto(
      marks.mind,
      'M4 15l-4 3.500h5L1 23M8 20.500l-3.5 3.500h4.500L6 28',
      [-2, 3, 32, 27],
    ),
    bipolaire: {
      cadre: [6, 10, 252, 196],
      trait:
        'M12 16v182M12 107h244M12 107c20 0 22-70 46-70s26 70 46 70M150 107c20 0 22-70 46-70s26 70 46 70',
      cible: 'M104 107c12 0 12 62 23 62s11-62 23-62M127 200v-22',
      bloque: [[127, 150]],
    },
    sansInteraction: {
      cadre: [6, 22, 252, 170],
      trait: `${pilule(62, 64, 0.8)}${pilule(208, 64, 0.8)}${pilule(208, 150, 0.8)}${pilule(62, 150, 0.8)}`,
      cible: pilule(134, 108, 1.05),
    },
    // Drogues : les signes.
    myosis: picto(
      oeil + rond(16, 16, 6.5),
      'M15.200 16a.8.8 0 1 0 1.6 0 .8.8 0 1 0-1.6 0',
      [0, 4, 32, 24],
    ),
    manqueOpioide: picto(
      `${rond(16, 16, 12.5)}M12 24q4-2.500 8 0${rond(11.5, 13, 2.6)}${rond(20.5, 13, 2.6)}`,
      'M9 18.500q-1.500 2.300-1.500 3.300a1.500 1.500 0 0 0 3 0q0-1-1.500-3.300ZM23 18.500q-1.500 2.300-1.500 3.300a1.500 1.500 0 0 0 3 0q0-1-1.500-3.300Z',
    ),
    betes: picto(
      `${tete}M10 13.500h3.500M18.500 13.500H22`,
      `${rond(40, 9, 2.6)}M37.500 8l-4-2M37.500 10l-4 2M42.500 8l4-2M42.500 10l4 2${rond(37, 23, 2)}M35 22l-3-1.500M35 24l-3 1.500M39 22l3-1.500M39 24l3 1.500`,
      [2, 2, 46, 28],
    ),
    comaSoudain: picto(
      `${rond(16, 16, 12.5)}M9.500 14q2 2.500 4 0M18.500 14q2 2.500 4 0M13 22h6`,
      'M34 7h7l-7 8h7M46 14l-5 7h6l-5 7',
      [2, 2, 48, 28],
    ),
    verreDrogue: {
      ...picto(verre + 'M7 12h16', `${pilule(38, 9, 0.17)}M36 18q-4 5-9 5`, [3, 2, 44, 27]),
    },
    nezPerce: picto(
      'M13 3c0 8-7 11-7 17 0 4 4.500 5 7.500 3.500 1.500 1.700 3.500 1.700 5 0 3 1.500 7.500.5 7.500-3.500 0-6-7-9-7-17',
      `${rond(16, 17, 3)}M16 9v2M16 23.500v2M9.500 14l2 1M22.500 14l-2 1`,
    ),
    infarctusJeune: {
      ...picto(
        'M16 28 5.6 16.6C1 9.3 11 3 16 10.6 21 3 31 9.3 26.4 16.6Z',
        'M18 10.500l-4 5.500h5l-4 6.500',
        [2, 2, 62, 28],
      ),
      mots: [[47, 20, '28 ans', 9]],
    },
    fievreDanse: {
      ...picto([[marks.fever]], '', [3, 1, 62, 31]),
      mots: [
        [45, 13, '41 °C', 9],
        [45, 26, 'Na⁺ bas', 9],
      ],
    },
    dents: picto(
      'M8 5c3-2 5 0 8 0s5-2 8 0c4 3 2 9 0 12-1 3-1 10-4 10-2 0-2-7-4-7s-2 7-4 7c-3 0-3-7-4-10-2-3-4-9 0-12Z',
      'M17 5l-2.500 4 3 3-2 4',
    ),
    cigaretteReveil: picto([[marks.clock], [cigarette(34, 20)]], fumee(52, 16), [2, 1, 55, 30]),
    manqueTabac: picto(
      `${tete}M10.500 14.500h.1M21.500 14.500h.1`,
      `M8 9.500l5 2.500M24 9.500l-5 2.500${fumee(38, 17)}M33 20h14`,
      [2, 2, 48, 28],
    ),
    yeuxRouges: picto(
      `${rond(16, 16, 13)}M10 20q6 7 12 0ZM7.500 13q3-3.500 6 0M18.500 13q3-3.500 6 0`,
      'M8.500 15.500h4M19.500 15.500h4M36 6v18M33 6v5a3 3 0 0 0 6 0V6M44 6v18q-3.500-3-3.500-9T44 6',
      [1, 2, 46, 28],
    ),
    doucheChaude: picto(
      `${rond(12, 9, 5)}M12 14v9m0 0-4 7m4-7 4 7M36 30V6a4.500 4.500 0 0 0-9 0v2M22.500 8h9`,
      'M24 12l-1 3M27 12v3M30 12l1 3M22.500 18l-1 3M27 18v3M31.500 18l1 3',
      [4, 0, 36, 32],
    ),
    notesEnChute: picto('M4 4v24h25', 'M8 9l6 5 4-2 8 11M26 16.500V23h-6.500'),
    synesthesie: picto(
      marks.ear,
      'M33 8q3.500-5 7 0t7 0M33 16q3.500-5 7 0t7 0M33 24q3.500-5 7 0t7 0',
      [4, 2, 45, 28],
    ),
    flashback: picto(
      [[marks.eye]],
      'M37 9a8.500 8.500 0 1 1-1.500 10M36.500 3.500V9h5.500M42 11.500V16l3.500 2',
      [1, 2, 52, 26],
    ),
    horsDuCorps: picto(
      `${rond(11, 25, 3.5)}M14.500 26h13m0 0 6-3m-6 3 6 3M18 26l3-4M18 26l3 4`,
      `${rond(30, 5, 3)}M30 8v7m0 0-3 6m3-6 3 6M25 11.500h10M20 17l2.500-3M17 21l1-1.500`,
      [6, 1, 32, 30],
    ),
    jambesFourmis: picto(
      'M9 2v13l-3 12h6M21 2v13l3 12h-6M9 2h12',
      'M2 13h.1M4 18h.1M1 22h.1M13.500 18h.1M16.500 21h.1M15 25h.1M27 13h.1M28.500 18h.1M30 23h.1M12 11h.1M18 12h.1',
    ),
    vessieSang: picto(
      marks.bladder,
      'M36 7q-2.500 4-2.500 6a2.500 2.500 0 0 0 5 0q0-2-2.500-6ZM42 17q-2.500 4-2.500 6a2.500 2.500 0 0 0 5 0q0-2-2.500-6Z',
      [2, 1, 44, 30],
    ),
    levresBleues: {
      ...picto(
        `${rond(16, 16, 13)}M10.500 12.500h.1M21.500 12.500h.1`,
        'M10 21q3-3.500 6-1.500 3-2 6 1.500-6 5-12 0ZM10 21h12',
        [1, 1, 56, 30],
      ),
      mots: [
        [44, 13, 'SpO₂', 8],
        [44, 25, '85 %', 9],
      ],
    },
    deuxVasodilatateurs: picto(
      [[pilule(10, 16, 0.22)], ['M22 13h8v15h-8ZM23.500 9h5v4']],
      'M39 5v21m-5-5.500 5 5.500 5-5.500',
      [2, 3, 44, 26],
    ),
    // Drogues : les traitements.
    premiereSubstitution: {
      ...picto([[pilule(16, 16, 0.4)]], '', [1, 1, 48, 30]),
      mots: [[40, 21, '1re', 12]],
    },
    souffleLent: picto(marks.lungs, 'M37 7v18m-4.500-5 4.500 5 4.500-5', [2, 2, 42, 28]),
    seRendort: picto(marks.clock, 'M35 7h7l-7 8h7M44 17h5.500l-5.500 7H49.500', [2, 1, 50, 30]),
    enceinteTabac: picto([[foetus], [cigarette(32, 19)]], fumee(50, 15), [2, 2, 54, 28]),
    premierTabac: {
      ...picto(cigarette(4, 19), fumee(22, 15), [2, 2, 46, 26]),
      mots: [[38, 19, '1er', 12]],
    },
    recepteurMoitie: {
      cadre: [46, 26, 212, 172],
      trait: `${imite('').trait}M221 192V30h32v162Z`,
      cible: `${rond(130, 62, 23)}${jauge(5)}`,
    },
    recaptureEtCrise: picto(
      [[marks.brain], [cigarette(34, 21)]],
      'M40 2l-4.500 7.500h5.500L36.500 17',
      [1, 1, 56, 30],
    ),
    wernicke: picto([[marks.eye], [marks.eye, 31, 0]], 'M9 25l5 4M53 25l-5 4', [1, 4, 61, 27]),
    tenir: picto('M3 6h26v23H3ZM3 12h26M9 3v5M23 3v5', 'M10 21l4 4 8-9'),
    antabuse: picto(
      [[verre], [`${rond(41, 16, 11)}M36.500 21.500q4.500-3 9 0M37 13h.1M45 13h.1`]],
      'M32.500 4l-3 3M50 4l3 3M41 1v2.500M34.500 17h2.500M45 17h2.500',
      [4, 0, 51, 30],
    ),
    boireMoins: picto(verre, 'M9 19h12M34 7v18m-4.500-5 4.500 5 4.500-5', [4, 2, 37, 27]),
    gabaBMax: {
      ...picto(verre, 'M8.500 20h13', [4, 2, 52, 27]),
      mots: [[41, 19, '80 mg', 9]],
    },
    naloxoneChezSoi: picto(
      'M4 15 17 4l13 11M8 12v16h18V12',
      'M14 28v-9h6v9M17 14v-3M15.500 12.500h3',
    ),
    nouveauNe: picto(
      'M16 4a11 11 0 1 0 0 22 11 11 0 1 0 0-22m-5.5 10.5h2m7 0h2M13.5 20.5h5M16 4q-4 4 1 6',
      eclair,
      [3, 0, 28, 28],
    ),
    generalisee: picto(
      marks.brain,
      'M4 1l-3 5h4L2 11M28 1l3 5h-4l3 5M4 31l-3-5h4l-3-5M28 31l3-5h-4l3-5',
      [0, 0, 32, 32],
    ),
    // Antibiotiques : emplois des bêtalactamines.
    angineTest: picto(gorge + 'M36 5h10v23H36Z', 'M38.500 12h5M38.500 17h5', [1, 2, 47, 28]),
    pneumonie: picto(marks.lungs, `${rond(23.5, 19, 3.6)}M22 17.500h.1M25 19h.1M23 21h.1`),
    otite: {
      ...picto(marks.ear, 'M29 8l3.500-2.500M30 14h4M29 20l3.500 2.500', [6, 1, 62, 30]),
      mots: [[52, 20, '18 mois', 9]],
    },
    erysipele: picto([[jambe], [marks.fever, 22]], plaque, [5, 1, 44, 30]),
    listeria: {
      ...picto(marks.brain, bacille(9, 11, 8, 3.2) + bacille(16, 17, 8, 3.2), [0, 1, 32, 42]),
      mots: [[16, 40, 'Listeria', 8]],
    },
    mononucleose: picto(
      `${rond(16, 14, 11.5)}M11 11.500h.1M21 11.500h.1M12 19q4 2 8 0`,
      `M8 15h.1M10.500 17.500h.1M24 15h.1M21.500 17.500h.1M13 7h.1M18 6h.1M16 14.500h.1${rond(8, 27, 2.4)}${rond(24, 27, 2.4)}`,
    ),
    syphilis: picto(
      rond(15, 16, 12.5),
      `${rond(15, 16, 5)}M36 3q5 3.200 0 6.400t0 6.400 0 6.400 0 6.400`,
      [1, 2, 41, 28],
    ),
    endocardite: picto(
      'M16 28 5.6 16.600C1 9.300 11 3 16 10.600 21 3 31 9.300 26.400 16.600Z',
      [
        [14, 15],
        [18, 15],
        [12, 18.5],
        [16, 18.5],
        [20, 18.5],
        [16, 22],
      ]
        .map(([x, y]) => rond(x, y, 1.7))
        .join(''),
    ),
    morsure: picto(
      'M6 4l5 5h10l5-5v14q0 9-10 10-10-1-10-10ZM11 15h.1M21 15h.1M16 19v2q-2.500 3-5 1M16 21q2.500 3 5 1',
      'M35 8l2 6 2-6M42 8l2 6 2-6M35 25l2-6 2 6M42 25l2-6 2 6',
      [4, 2, 45, 28],
    ),
    sinusite: picto(
      `${rond(16, 16, 13)}M10.500 17h.1M21.500 17h.1M16 17v4M12 24.500h8`,
      'M9.500 8.500q3-3 5.500-.5v4q-3 1.500-5.500 0ZM22.500 8.500q-3-3-5.500-.5v4q3 1.500 5.500 0ZM12.200 10h.1M19.800 10h.1',
    ),
    jaunisseTardive: {
      ...picto(foie, 'M9 14h.1M13 11h.1M18 9.500h.1M22 9h.1M10 18h.1M15 15h.1', [1, 1, 64, 27]),
      mots: [[48, 18, '3 sem.', 9]],
    },
    cystite: {
      ...picto(marks.bladder, 'M37 2l-4.500 7.500h5.500L33.500 17', [5, 1, 54, 30]),
      mots: [[49, 26, '2e', 11]],
    },
    avantBloc: picto(
      [[marks.needle], ['M34 16h9m-3.500-3.500 3.500 3.500-3.500 3.500']],
      `${rond(57, 8, 5)}M57 13v3.500l-5.500 4V30h5v-7l5-4.500V13`,
      [3, 1, 62, 30],
    ),
    angineAllergie: picto(gorge, panneau(43), [1, 2, 54, 28]),
    purpura: picto(
      [[jambe], [marks.fever, 22]],
      'M11 6l3 1-1 3-3-1ZM18 9l3-1v4l-3 1ZM11 14l4 1v4l-4-1ZM17 18l3-1 1 4-3 1ZM12.500 23l3-1 1 3-3 1Z',
      [5, 1, 44, 30],
    ),
    reinEnceinte: picto([[foetus], [rein, 27]], 'M58 2l-4.500 7.500H59L54.500 17', [3, 1, 58, 30]),
    gonocoque: picto(
      `${rond(16, 16, 13.5)}M16 4.500q6 3 4 7t2 6`,
      'M8.500 12q-3.500 3 0 6 2.500-1 2.500-3t-2.500-3ZM14.500 12q3.500 3 0 6-2.500-1-2.500-3t2.500-3ZM15.500 20q-3.500 3 0 6 2.500-1 2.500-3t-2.500-3ZM21.500 20q3.500 3 0 6-2.500-1-2.500-3t2.500-3Z',
    ),
    calciumBebe: {
      ...picto(
        marks.child,
        'M38 19l4.500 4.500-4.500 4.500-4.500-4.500ZM47 15l3 3-3 3-3-3Z',
        [4, 0, 50, 30],
      ),
      mots: [[43, 11, 'Ca²⁺', 9]],
    },
    blse: {
      ...picto(
        `${bacille(3, 10, 28, 12)}M9 10q-1-3-3-4M17 10V5.500M25 10q1-3 3-4M9 22q-1 3-3 4M17 22v4.500M25 22q1 3 3 4`,
        'M8 16l4-3.500 4 3.500-4 3.500ZM19 16l4-3.500 4 3.500-4 3.500Z',
        [1, 3, 66, 26],
      ),
      mots: [[51, 20, 'BLSE', 11]],
    },
    convulseRein: picto(
      [[marks.brain], [rein, 32]],
      'M4 1l-3 5h4L2 11M4 31l-3-5h4l-3-5M62 5l-5 7.500h5L57 20',
      [-1, 0, 66, 32],
    ),
    allergieGrave: picto(
      `${rond(16, 16, 13)}M10 14q2.500-3 5 0M17 14q2.500-3 5 0`,
      `M9.500 21q3.500-4.500 6.500-2 3-2.500 6.500 2-6.500 6-13 0ZM9.500 21h13${bacille(35, 12, 15, 7)}M38 12l-1-3M43 12V9M47 12l1-3M38 19l-1 3M43 19v3M47 19l1 3`,
      [1, 2, 51, 28],
    ),
    // Antibiotiques : signes et emplois des autres classes.
    tendon: picto(
      'M9 1q-2 9 1.500 15v6q0 4-4 6.500h19q-4-2.500-4-6.500v-6Q25 10 23 1',
      'M16 6v7l-2 1.500 2 1M16 26v-5l2-1.500-2-1M28 14l3.500-2M28.500 18h4M4 14.500 1 12.500M3.500 18H0',
      [-1, 0, 35, 30],
    ),
    anevrisme: picto(
      'M12 1v6M20 1v6M12 25v6M20 25v6',
      'M12 7Q3 11 3 16t9 9M20 7q9 4 9 9t-9 9M8 16h16M8 16l3-2.500M8 16l3 2.500M24 16l-3-2.500M24 16l-3 2.500',
    ),
    sourd: picto(
      marks.ear,
      'M4 28 29 4M44 16a1.500 1.500 0 1 1 3-.5 4 4 0 1 1-7.500 1.500 7 7 0 1 1 13-3.500',
      [2, 2, 53, 28],
    ),
    uneDoseParJour: picto(
      'M3 6h39v23H3ZM3 12h39M16 12v17M29 12v17M10 3v5M35 3v5',
      rond(9.5, 20.5, 3) + rond(22.5, 20.5, 3) + rond(35.5, 20.5, 3),
      [1, 1, 43, 30],
    ),
    reinTaux: picto(rein, 'M31 27l7-7 4 3 10-14m-6 0h6v6', [3, 3, 52, 27]),
    couRouge: picto(
      `${rond(16, 10, 7.5)}M12.500 16.500v4L3 25v5M19.500 16.500v4L29 25v5M37 2h9v12h-9ZM41.500 14v5q0 6-8 7`,
      'M13.500 19h5M12.500 21.500h7M9 24h14M7 27h18M11.500 12.500h2.500M18 12.500h2.500',
      [1, 1, 47, 30],
    ),
    coliteDifficile: picto(
      'M4 29V11q0-8 8-8h9q8 0 8 8v11q0 4-4 4h-5v4M11 29V13q0-3 3-3h5q3 0 3 3v5q0 1-1.500 1H14v11',
      `${bacille(36, 7, 16, 6)}${rond(49, 10, 1)}${bacille(36, 19, 16, 6)}${rond(39, 22, 1)}`,
      [2, 1, 52, 30],
    ),
    muscleCpk: {
      ...picto(muscle, eclair, [0, 1, 66, 28]),
      mots: [[49, 20, 'CPK', 11]],
    },
    dernierRecours: picto(
      petri([
        [11, 9],
        [21, 9],
        [9, 18],
        [20, 20],
      ]),
      `${rond(20, 20, 5.5)}M20 20h.1`,
    ),
    sachet: {
      ...picto(`${verre}M34 4h15v24H34ZM34 9h15`, 'M9 13h12', [4, 2, 47, 28]),
      mots: [[41.5, 23, '1', 12]],
    },
    dentsJaunes: picto(
      'M8 5c3-2 5 0 8 0s5-2 8 0c4 3 2 9 0 12-1 3-1 10-4 10-2 0-2-7-4-7s-2 7-4 7c-3 0-3-7-4-10-2-3-4-9 0-12Z',
      'M7 9h18M7 12.500h18M8.500 16h15',
    ),
    soleil: picto(
      'M2 29q4.500-5 9.300 0t9.300 0 9.400 0',
      `${rond(16, 12, 5.5)}M16 1.500v2.500M7 4l2 2M25 4l-2 2M4.500 12H7M25 12h2.500M8 19.500l1.500-1.500M24 19.500l-1.500-1.500M13 23h.1M19 22h.1M8 24h.1M24 24h.1`,
    ),
    chlamydia: picto(
      `${rond(16, 16, 13.5)}${rond(11.5, 11.5, 4)}`,
      `${rond(19.5, 19, 6)}M17 17h.1M20 16.500h.1M22.500 18.500h.1M18 20.500h.1M21 21.500h.1`,
    ),
    tique: picto(
      'M18 15q6 0 6 6.500T18 28t-6-6.500 6-6.500ZM16 15q0-3 2-3t2 3M12.500 18.500 8 16M12 21.500H7M12.500 24.500 8 27M23.500 18.500 28 16M24 21.500h5M23.500 24.500 28 27',
      `${rond(18, 20, 14.5)}`,
      [1, 4, 34, 33],
    ),
    climatisation: picto(
      'M3 4h38v13H3ZM7 13h30M34 8h3',
      'M11 21q-3 3 0 5t0 4M22 21q-3 3 0 5t0 4M33 21q-3 3 0 5t0 4',
      [1, 2, 42, 30],
    ),
    avecStatine: {
      ...picto([[pilule(13, 16, 0.34)]], pilule(51, 16, 0.34), [0, 2, 64, 28]),
      bloque: [[32, 16, 0.42]],
    },
    toxines: {
      ...picto(
        [5, 12.5, 20, 27.5].map((x, i) => rond(x, i % 2 ? 7 : 9, 4)).join(''),
        'M6 19l2 3.500H4ZM16 17l2 3.500h-4ZM27 18l2 3.500h-4ZM11 25l2 3.500H9ZM22 25l2 3.500h-4Z',
        [0, 1, 44, 30],
      ),
      bloque: [[38, 22, 0.36]],
    },
    erysipeleAllergie: picto([[jambe], [panneau(38)]], plaque, [5, 1, 45, 30]),
    plaquettesPieds: picto(
      piedsNus,
      `${fourmis}${rond(39, 6, 2.2)}${rond(45, 10, 2.2)}${rond(39, 14, 1.8)}M42 18v11m-3.500-3.500 3.500 3.500 3.500-3.500`,
      [0, 1, 49, 30],
    ),
    fievreTremble: {
      ...picto(marks.fever, 'M31 24l3-4 3 4 3-4 3 4 3-4 3 4', [3, 1, 50, 30]),
      mots: [[40, 13, '5‑HT', 10]],
    },
    trichomonas: picto(
      `M16 8q9 2 9 10t-9 11-9-11 9-10M16 14v18${rond(16, 14, 2.6)}`,
      'M14 8q-3-6-8-5M15.500 7.500q-1-5-3-7M17 7.500q2-5 5-6M18.500 8q4-5 9-3M24.500 14q5 2 2.500 6t2 6',
      [3, 0, 28, 33],
    ),
    poumonFibreux: picto(
      marks.lungs,
      'M4.500 18l6 5M5 22.500l4 3M5.500 14l5.500 4.500M27.500 18l-6 5M27 22.500l-4 3M26.500 14l-5.500 4.500',
    ),
    urinesOrange: {
      ...picto('M5 4h18v24H5Z', 'M5 13h18M9 17.500h10M9 22h10', [3, 2, 58, 28]),
      trait: [['M5 4h18v24H5Z'], [plaquette, 29]],
      bloque: [[56, 8, 0.36]],
    },
    pneumocystose: picto(
      marks.lungs,
      `${rond(8, 18, 2.3)}${rond(10, 23, 1.8)}${rond(24, 17, 2.3)}${rond(22, 22.5, 1.8)}${rond(26, 22, 1.5)}`,
    ),
    potassiumGlobules: {
      ...picto(
        `${rond(45, 9, 4)}${rond(52, 16, 4)}${rond(44, 23, 4)}`,
        'M28 24V8m-4.500 5L28 8l4.500 5M63 8v16m-4.500-5 4.500 5 4.500-5',
        [1, 2, 68, 28],
      ),
      mots: [[12, 21, 'K⁺', 14]],
    },
    // Tuberculose.
    cireParoi: {
      ...picto(bacille(11, 12, 28, 9), bacille(5, 6, 40, 21), [2, 2, 50, 29]),
      bloque: [[45, 9, 0.36]],
    },
    piedsB6: { ...picto(piedsNus, fourmis, [0, 1, 50, 30]), mots: [[41, 20, 'B6', 12]] },
    acetyleurs: picto(foie, 'M35 9h7m-2.500-3 3 3-3 3M35 20h20m-3.500-4 4 4-4 4', [1, 1, 57, 27]),
    arnBloque: {
      ...picto(
        'M2 9q6-9 12 0t12 0 12 0M2 9q6 9 12 0t12 0 12 0M8 6v6M20 6v6M32 6v6',
        'M20 17q5 3 0 6t0 6',
        [0, 1, 40, 31],
      ),
      bloque: [[31, 24, 0.36]],
    },
    larmesOrange: picto(
      marks.eye,
      'M9 24q-2.500 4-2.500 5.500a2.500 2.500 0 0 0 5 0q0-1.500-2.500-5.500ZM21 24q-2.500 4-2.500 5.500a2.500 2.500 0 0 0 5 0q0-1.500-2.500-5.500Z',
      [0, 5, 32, 29],
    ),
    pilulePerdue: picto([[foetus, 32]], plaquette, [2, 2, 60, 28]),
    inrChute: {
      ...picto('', 'M30 7l7 5 4-1 10 14m0-7v7h-7', [0, 3, 54, 26]),
      mots: [[14, 21, 'INR', 12]],
    },
    entourage: picto([[marks.shield, 33]], marks.family, [1, 1, 62, 30]),
    macrophage: picto(
      `M6 15Q2 4 15 3q14-2 14 11 3 15-12 15Q3 30 6 15Z${rond(12, 10, 3.5)}`,
      `${bacille(14, 14, 11, 4)}${bacille(10, 21, 11, 4)}M34 6h7l-7 8h7M43 16h5l-5 6h5`,
      [3, 1, 47, 30],
    ),
    goutte: picto(
      'M8 2v13q0 4-3 7-3 5 2 6h20q5-1 2.500-5Q22 20 18 15V2',
      `${rond(26, 24.5, 3)}M31.500 20l3-2M33 25h3.500M27 17.500l1.500-3.500`,
      [1, 1, 37, 29],
    ),
    deuxMois: {
      ...picto(calendrier, 'M34 8l11 16M45 8 34 24', [1, 1, 47, 30]),
      mots: [[16, 26, '2', 12]],
    },
    espacer: picto(
      [[rein], ['M31 16h32']],
      rond(34, 16, 3) + rond(47, 16, 3) + rond(60, 16, 3),
      [3, 1, 62, 30],
    ),
    rougeVert: picto(
      marks.eye,
      `${rond(42, 16, 6)}${rond(62, 16, 6)}M50.500 14.500h3M50.500 17.500h3`,
      [1, 6, 69, 20],
    ),
    examenYeux: {
      ...picto(`${marks.eye}M38 2h20v28H38Z`, '', [1, 1, 59, 30]),
      mots: [
        [48, 13, 'E', 11],
        [48, 24, 'F P', 8],
      ],
    },
    souche: picto(petri([[16, 16]]), `${rond(16, 16, 7)}M35 17l5 5 10-12`, [1, 1, 52, 30]),
    foieEpargne: picto(foie, 'M9 13l4 4 8-9'),
    sixMois: {
      ...picto(calendrier, 'M35 17l5 5 10-12', [1, 1, 52, 30]),
      mots: [[16, 26, '6', 12]],
    },
    latente: picto(
      marks.lungs,
      `${bacille(20, 17, 7, 3)}M35 5h7l-7 8h7M45 15h5.500l-5.500 7h5.500`,
      [2, 2, 51, 28],
    ),
    // ---------- Virus : signes et emplois ----------
    encephalite: picto(
      marks.brain,
      `${virion(16, 15, 3.6)}M27 1l-3.500 5.500H29L25.500 13`,
      [2, 0, 30, 31],
    ),
    zonaOeil: picto(
      oeil,
      `${rond(16, 16, 4)}M7 4h.1M11 2.500h.1M15.500 3.500h.1M20 2h.1M24 4.500h.1M9 7h.1M18 6h.1`,
      [1, 0, 30, 26],
    ),
    cristauxUrines: picto(
      [[poche], [rein, 24]],
      'M35 11l3-1.500 1.500 3-3 1.500ZM36.500 19l3-1.500 1.500 3-3 1.500ZM48 22l2.500-1 1 2.500-2.500 1Z',
      [2, 1, 54, 30],
    ),
    cmvNeutrophiles: {
      ...picto(`${rond(38, 12, 8)}M34 10q2-3 4 0t4 0M36 16h4`, baisse(54, 8), [0, 1, 61, 28]),
      mots: [[14, 20, 'CMV', 11]],
    },
    ulcereCalcium: {
      ...picto(
        [[rond(11, 15, 9)], [rein, 28]],
        `${rond(11, 15, 3.5)}M80 8v14m-4-4.500 4 4.500 4-4.500`,
        [1, 1, 85, 29],
      ),
      mots: [[65, 20, 'Ca²⁺', 10]],
    },
    moelleGreffee: {
      ...picto(
        [
          ['M4 4a4 4 0 0 1 7-1 4 4 0 0 1 3 6l6 12a4 4 0 0 1 1 7 4 4 0 0 1-7 0L8 13A4 4 0 0 1 4 4Z'],
          [marks.shield, 24],
        ],
        `${rond(9.5, 11, 1)}${rond(12.5, 16, 1)}${rond(15, 21, 1)}`,
        [1, 0, 78, 32],
      ),
      mots: [[66, 20, 'CMV', 10]],
    },
    cmvResiste: {
      ...picto(marks.shield, virion(16, 14, 4.5), [2, 0, 66, 32]),
      mots: [[50, 20, 'CMV', 12]],
    },
    virusB: {
      ...picto([[foie], [calendrier, 34]], '', [1, 1, 64, 29]),
      cible: 'M42 17v8M50 17v8M58 17v8',
      mots: [[14, 19, 'B', 11]],
    },
    anemiePere: picto(
      [[foetus], [`${rond(41, 9, 5)}M33 28q0-10 8-10t8 10`]],
      `${rond(58, 7, 3)}${rond(64, 13, 3)}${baisse(61, 17)}`,
      [2, 1, 68, 31],
    ),
    virusC: {
      ...picto(foie, 'M35 19l5 5 11-14', [1, 1, 52, 28]),
      mots: [[14, 19, 'C', 11]],
    },
    poulsAmiodarone: {
      ...picto(
        'M16 27 5 17C-1 9 9 3 16 11 23 3 33 9 27 17Z',
        'M2 17h9l1.500-4 2 8 1.500-4h14',
        [0, 2, 62, 28],
      ),
      mots: [[47, 22, '35', 14]],
    },
    reveilB: {
      ...picto(foie, `${rond(43, 17, 9)}M43 11v6h5M36 7l-3 3M50 7l3 3`, [1, 1, 55, 28]),
      mots: [[14, 19, 'B', 11]],
    },
    piqureTriste: picto(
      [[marks.needle], [crane, 28], [marks.thyroid, 58]],
      'M40 26q4-4 8 0',
      [3, 1, 86, 30],
    ),
    virusD: {
      ...picto(foie, virion(40, 14, 5), [1, 1, 49, 28]),
      mots: [[14, 19, 'D', 11]],
    },
    grippe80: {
      ...picto([[marks.fever], [marks.cane, 22]], virion(66, 9, 4), [3, 0, 80, 32]),
      mots: [[66, 27, '80 ans', 8]],
    },
    grippeUneFois: {
      ...picto(marks.lungs, `${virion(37, 9, 4)}`, [1, 1, 60, 30]),
      mots: [[50, 27, '× 1', 12]],
    },
    covidFragile: {
      ...picto([[marks.coronavirus], [marks.iv, 32]], '', [1, 1, 62, 30]),
      cible: 'M42 13h8',
    },
    geneInterdit: {
      ...picto(
        'M9 2c0 8 12 9 12 14s-12 6-12 14M21 2c0 8-12 9-12 14s12 6 12 14M11 6h8M13 11h4M13 21h4M11 26h8',
        '',
        [6, 0, 56, 32],
      ),
      cible: 'M9 16h12',
      mots: [[43, 20, 'B*57:01', 8.5]],
    },
    tubuleOs: picto(
      [
        [rein],
        [
          'M36 5a3.500 3.500 0 0 1 6-1 3.500 3.500 0 0 1 3 5.500l6 12a3.500 3.500 0 0 1 1 6.500 3.500 3.500 0 0 1-6.500 0l-6-13A3.500 3.500 0 0 1 36 5Z',
        ],
      ],
      'M41 17l3-1.500 1 3 3.500-2M27 11h4M27 16h4',
      [4, 1, 52, 30],
    ),
    foieFlambe: {
      ...picto(
        [[foie], [pilule(50, 15, 0.3)]],
        'M10 24q-2-4 1-7 1 2 2.500 1-1-4 2.500-7 0 4 3 6t1 7Z',
        [1, 1, 62, 29],
      ),
      bloque: [[50, 15, 0.4]],
    },
    prep: {
      ...picto([[marks.shield], [pilule(46, 11, 0.24)]], '', [2, 1, 58, 30]),
      cible: 'M11 12q5-6 10 0M16 12v8',
      mots: [[46, 28, 'PrEP', 8.5]],
    },
    cauchemars: picto(
      'M20 4a12 12 0 1 0 8 20A11 11 0 0 1 20 4Z',
      'M34 6h8l-8 9h8M46 14h6l-6 7h6M36 24q3-4 6 0t6 0',
      [5, 2, 49, 28],
    ),
    repasSansIpp: {
      ...picto(
        `${rond(17, 17, 10)}${rond(17, 17, 5.5)}M3 6v7M6 6v7M4.500 13v15M31 6q-3 3-3 10h3v12`,
        '',
        [1, 3, 76, 28],
      ),
      cible: 'M14 17h6',
      mots: [[46, 20, 'IPP', 10]],
      bloque: [[65, 16, 0.42]],
    },
    loinDuFer: {
      ...picto(
        pilule(12, 16, 0.3),
        'M26 16h12m-3.500-3.500L38 16l-3.500 3.500M29.500 12.500 26 16l3.500 3.500',
        [1, 3, 66, 26],
      ),
      mots: [
        [53, 13, 'Fe', 10],
        [53, 26, 'Ca²⁺', 10],
      ],
    },
    yeuxJaunes: {
      ...picto([[marks.eye], [foie, 34]], 'M7 17q3-4 5 0M20 17q3-4 5 0', [1, 1, 64, 29]),
      mots: [[48, 18, 'OK', 7]],
    },
    tropisme: {
      ...picto(`${rond(17, 25, 9)}M8 12v7M26 12v7`, virion(17, 8, 4), [5, 0, 62, 34]),
      mots: [[49, 21, 'CCR5 ?', 9]],
    },
    piqureSixMois: {
      ...picto([[marks.needle], [calendrier, 32]], '', [3, 1, 60, 30]),
      cible: 'M4 28l3-3',
      mots: [[48, 26, '6', 13]],
    },
    perfAccouchement: picto(
      [[poche], [foetus, 22]],
      'M17 28h4m-2.500-2.500L21 28l-2.500 2.500',
      [3, 1, 50, 32],
    ),
    eruptionFoie: picto(
      [[crane], [foie, 34]],
      'M8 13h.1M23 12h.1M10 20h.1M22 20h.1M16 9h.1M13 11h.1M20 8.500h.1M44 14h.1M50 12h.1',
      [2, 2, 65, 30],
    ),
    doubleRifampicine: {
      ...picto([[pilule(12, 16, 0.3)], [pilule(32, 16, 0.3)]], '', [1, 2, 76, 29]),
      mots: [[58, 21, 'rifam.', 9]],
    },
    lipidesHaut: {
      ...picto(`${goutteDe(12, 6)}${goutteDe(23, 12)}`, monte(62, 23), [4, 3, 68, 28]),
      mots: [[43, 21, 'TG', 12]],
    },
    bossesPiqures: {
      ...picto(marks.needle, 'M28 25q3 0 4-3t4 3 5 0 4-4 4 4h4', [1, 1, 57, 31]),
      mots: [[43, 14, '× 2', 11]],
    },
    // ---------- Champignons : signes et emplois ----------
    catheterCandida: picto(
      poche,
      `${rond(33, 14, 11)}${levure(30, 16)}${levure(36, 12)}`,
      [2, 1, 44, 30],
    ),
    oesophageCandida: picto(
      'M9 2v8q0 4 3 6v14M23 2v8q0 4-3 6v14M9 6q7 5 14 0',
      'M13.500 14h.1M17 17h.1M14.500 20h.1M18 22.500h.1M14.500 26h.1M18 13h.1M35 8l-4 6.500h6L33 21',
      [6, 1, 33, 30],
    ),
    muguet: picto(
      `${rond(16, 16, 13.5)}M9.500 12q2-2 4 0M18.500 12q2-2 4 0M9 18q7-3 14 0-1 8-7 8t-7-8Z`,
      'M12.500 21h.1M16 20h.1M19.500 21h.1M14 23.500h.1M18 23.500h.1',
    ),
    ovule: picto(marks.uterus, `M42 8q6 0 6 9t-6 9-6-9 6-9M36 17h12`, [1, 1, 50, 30]),
    aspergillose: picto(marks.lungs, filament(9, 25) + filament(24, 25), [1, 1, 30, 30]),
    cryptocoque: picto(marks.brain, `${rond(16, 15, 6)}${rond(16, 15, 3)}`, [2, 1, 28, 30]),
    teigne: picto(
      `${rond(16, 18, 12)}M11 18h.1M21 18h.1M13 24q3 2 6 0M6 11q2-7 7-8M26 11q-2-6-5-7.500`,
      `${rond(17, 8, 4.5)}M15 8h.1M18.500 7h.1M17.500 10h.1`,
      [2, 1, 29, 30],
    ),
    teigneChat: picto(
      [
        [`${rond(14, 18, 11)}M10 18h.1M18 18h.1`],
        [
          'M34 8l4 5h8l4-5v13q0 7-8 7.500-8-.5-8-7.500ZM39 18h.1M45 18h.1M42 21.500v1.500M31 21h4M49 21h4',
        ],
      ],
      `${rond(15, 8, 4.2)}M14 8h.1M16.500 7h.1`,
      [2, 2, 52, 28],
    ),
    ongleBase: picto(doigt, `${ongleEntier}M12 12v8M15 10v11M18 12v8`, [3, 1, 24, 30]),
    ongleBout: picto(
      doigt + ongleEntier,
      'M9.500 12q1-5 5.500-5t5.500 5ZM12 9h.1M15 8.500h.1M18 9h.1',
      [3, 1, 24, 30],
    ),
    visionSoleil: picto(
      marks.eye,
      `${rond(44, 15, 5)}M44 5v2.500M44 22.500V25M34 15h2.500M51.500 15H54M37 8l2 2M51 8l-2 2M37 22l2-2M51 22l-2-2`,
      [1, 3, 54, 25],
    ),
    reinPotassium: {
      ...picto(rein, `${baisse(56, 9)}`, [3, 1, 60, 30]),
      mots: [[42, 21, 'K⁺', 13]],
    },
    blancsTaux: picto(
      `${rond(10, 10, 6)}${rond(20, 20, 6)}M8 9q2-2 4 1M18 19q2-2 4 1M37 4h9v21q0 4-4.500 4T37 25ZM35 4h13`,
      `M37 16h9${baisse(29, 3)}`,
      [2, 1, 48, 30],
    ),
    inrEnvole: {
      ...picto('M8 9h12l2 18H6ZM11 9V4h6v5', monte(56, 24), [4, 2, 60, 27]),
      mots: [[37, 21, 'INR', 11]],
    },
    sansGout: {
      ...picto(
        'M3 9q13-6 26 0-3 9-13 9T3 9Z',
        'M10 14.500v8q0 7 6 7t6-7v-8M16 16v9',
        [2, 4, 46, 28],
      ),
      bloque: [[38, 17, 0.42]],
    },
    croutesGrasses: picto(
      crane,
      'M8.500 11.500l2.500-1.500 2.500 1.500M18.500 11.500l2.500-1.500 2.500 1.500M10 6l2 2 2-2.500 2 2.500 2-2.500 2 2.500 2-2M13.500 18l2.500 2 2.500-2',
    ),
    tacrolimusHaut: { ...picto(rein, monte(66, 25), [3, 2, 70, 28]), mots: [[45, 21, 'tacro', 9]] },
    // ---------- Parasites : signes et maladies ----------
    comaAfrique: picto(
      'M4 27V10M4 22h30v5M4 17h7q1-5 6-5h12q5 1 5 10',
      moustique(48, 10),
      [2, 1, 60, 29],
    ),
    accesSimple: picto([[marks.fever]], moustique(38, 13), [3, 1, 47, 30]),
    hemolyseRetard: {
      ...picto(
        [[calendrier]],
        `${rond(41, 9, 4)}${rond(50, 15, 4)}M37 20l8 7M45 20l-8 7`,
        [1, 1, 56, 29],
      ),
      mots: [[16, 26, 'J14', 10]],
    },
    siffleSucre: {
      ...picto(
        marks.ear,
        `M29 8q3 3 0 6M32 5q6 6 0 12M70 9v14m-4-4.500 4 4.500 4-4.500`,
        [6, 1, 75, 30],
      ),
      mots: [[52, 20, 'sucre', 9]],
    },
    voyageCauchemar: picto(
      'M3 20l5 1 7 7h4l-3-8 8-1q3 0 5-2.500-3-1.500-6-1.500l-9 1-6-8H6l3 9-4 .5-2-3Z',
      'M34 5h7l-7 8h7M44 15h6l-6 7h6',
      [1, 3, 51, 27],
    ),
    rechutesVivax: picto(foie, 'M35 22h5l3-14 3 14h7l3-14 3 14h5', [1, 1, 65, 28]),
    retourSept: {
      ...picto(
        [['M3 20l5 1 7 7h4l-3-8 8-1q3 0 5-2.500-3-1.500-6-1.500l-9 1-6-8H6l3 9-4 .5-2-3Z']],
        'M35 8v18',
        [1, 3, 58, 27],
      ),
      mots: [[46, 22, '7 j', 12]],
    },
    retourQuatre: {
      ...picto(
        [['M3 20l5 1 7 7h4l-3-8 8-1q3 0 5-2.500-3-1.500-6-1.500l-9 1-6-8H6l3 9-4 .5-2-3Z']],
        `${rond(72, 14, 4)}M72 5.500v2M72 20.500v2M63.500 14h2M78.500 14h2M66 8l1.500 1.500M78 8l-1.500 1.500M66 20l1.500-1.500M78 20l-1.500-1.500`,
        [1, 3, 81, 27],
      ),
      mots: [[46, 22, '4 sem.', 9]],
    },
    toxoCerveau: picto(
      marks.brain,
      `${rond(11, 13, 3)}${rond(21, 18, 3)}${rond(20, 9, 2)}`,
      [2, 1, 28, 30],
    ),
    toxoEnceinte: {
      ...picto(
        [[foetus], ['M38 7l4 5h8l4-5v13q0 5-8 5.500-8-.5-8-5.500ZM43 16h.1M49 16h.1']],
        '',
        [2, 1, 86, 31],
      ),
      mots: [[72, 20, '2 mois', 8]],
    },
    giardia: picto(
      intestin,
      'M44 5q7 3 5 11-1 5-5 9-4-4-5-9-2-8 5-11M41.500 12h.1M46.500 12h.1M42 25l-3 4M46 25l3 4M39 9l-4-3M49 9l4-3',
      [2, 3, 53, 28],
    ),
    abcesAmibes: picto(foie, 'M15 14q-1-5 4-4t5 4-4 4-5-4M18.500 13.500h.1', [1, 1, 31, 27]),
    amibesRestantes: picto(
      intestin,
      'M12 8.500q2-1.500 4 0t1 3-4 .5-1-3.500M20 18.500q2-1.500 4 0t1 3-4 .5-1-3.500M8 22.500q2-1.500 3.500 0t.5 2.500-3.500 0 0-2.500',
      [2, 2, 30, 28],
    ),
    oxyures: picto(
      'M20 4a12 12 0 1 0 8 20A11 11 0 0 1 20 4Z',
      'M36 9q3-4 6 0t6 0M34 18q3-4 6 0t6 0M39 27q3-4 6 0t6 0',
      [5, 3, 48, 28],
    ),
    tenia: picto(
      'M4 4h7v5H4ZM11 6h6v5h-6ZM17 8h6v6h-6ZM23 11h7v6h-7Z',
      'M8 21h7v5H8ZM19 23h7v5h-7ZM31 21h7v5h-7Z',
      [2, 2, 38, 28],
    ),
    bilharziose: picto(
      'M2 14q4-5 8 0t8 0 8 0M2 21q4-5 8 0t8 0 8 0M14 11V4',
      `${goutteDe(37, 6)}${goutteDe(46, 13)}`,
      [1, 2, 52, 28],
    ),
    kysteChien: picto(
      [
        [foie],
        ['M37 14q0-6 6-6h8q5 0 5 5v4q0 4-4 4H43q-6 0-6-7ZM42 21v6M51 21v6M37 12l-4 1v4l4 1'],
      ],
      `${rond(13, 14, 4.5)}${rond(13, 14, 2)}`,
      [1, 1, 57, 28],
    ),
    cresson: picto(
      [[foie]],
      'M44 28V14M44 20q-7 0-8-6 7-1 8 6M44 17q6-1 7-7-7 0-7 7M44 14q-4-3-2-8 4 3 2 8',
      [1, 1, 52, 29],
    ),
    antillesCortisone: {
      ...picto(
        'M12 28q1-12-1-18M11 10q-6-5-9 1M11 10q-1-6-7-7M11 10q3-7 9-4M11 10q7-2 9 5M3 28h18',
        'M50 28q3-4 6 0t6 0',
        [0, 1, 66, 30],
      ),
      mots: [[44, 17, 'Cortisone', 8]],
    },
    loaLoa: picto(
      `M9 28V18${rond(9, 11, 7)}M25 28V20${rond(25, 14, 6)}M3 28h28`,
      'M38 10q3-4 6 0t6 0 6 0M38 19q3-4 6 0t6 0 6 0',
      [1, 2, 57, 29],
    ),
    gale: picto(
      main5,
      'M10.500 16l2 1.500-1.500 1.500 2 1.500M15 15.500l2 1.500-1.500 1.500M27 9l3-2.500M28 14h4M27 19l3 2.500',
      [2, 1, 31, 30],
    ),
    poux: picto(
      `${rond(16, 20, 11)}M6 14q-1-11 10-11t10 11M10 9v5M14 6.500v6M18 6.500v6M22 9v5`,
      'M38 12a4 5.500 0 1 0 8 0 4 5.500 0 1 0-8 0M38 9l-4-3M46 9l4-3M38 13h-5M46 13h5M38.500 16l-4 4M45.500 16l4 4M42 6.500V3',
      [4, 1, 48, 31],
    ),
    // ---------- Immunité : traitements synthétiques ----------
    uneParSemaine: picto(calendrier + jours.join(''), rond(12.9, 20.5, 3.2)),
    surdosageBouche: picto(
      [[calendrier], [levres, 36, 1]],
      `${jours.join('')}M45 11h.1M51 11.500h.1M57 11h.1M48 17h.1M54 17h.1`,
      [2, 2, 64, 28],
    ),
    lavageGrossesse: picto(
      [[verre], [foetus, 34]],
      'M8 13h16M10 18h.1M14 20h.1M19 17h.1M13 24h.1M18 23h.1M27 16h8m-3-3 3 3-3 3',
      [5, 2, 58, 28],
    ),
    avecAllopurinol: {
      ...picto(
        [[pilule(13, 16, 0.34)], ['M8 2v13q0 4-3 7-3 5 2 6h20q5-1 2.500-5Q22 20 18 15V2', 40]],
        rond(66, 24.5, 3),
        [0, 1, 74, 29],
      ),
      bloque: [[34, 16, 0.42]],
    },
    tpmt: {
      ...picto(
        'M9 3h9M10.500 3v22a3 3 0 0 0 6 0V3',
        'M10.500 14h6M10.500 18h6M10.500 22h6',
        [6, 1, 58, 30],
      ),
      mots: [[42, 21, 'TPMT', 12]],
    },
    pancreatite: picto([[pancreas, -2, 0, 0.2]], 'M22 1l-4.500 7h6l-4.500 6.500', [0, 0, 52, 32]),
    ovules: picto(
      `${rond(12, 16, 8)}${rond(12, 16, 3)}M30 9a2.600 3.600 0 1 0 5 0 2.600 3.600 0 1 0-5 0M32.500 13q-3 4 0 7t0 7`,
      'M50 7v18M42.200 11.500l15.600 9M57.800 11.500l-15.600 9',
      [2, 3, 58, 26],
    ),
    greffonTension: {
      ...picto(rein, `${monte(36, 24)}${monte(66, 24)}`, [3, 2, 69, 28]),
      mots: [[51, 21, 'PA', 12]],
    },
    gencives: picto(
      'M5 15v8q0 3 3.500 3t3.500-3v-8M12.500 15v8q0 3 3.500 3t3.500-3v-8M20 15v8q0 3 3.500 3t3.500-3v-8M34 27h20',
      'M4 5v11q4 6 8 1 4 5 8 0 4 5 8-1V5ZM37 27q2-8-1-15M42 27q2-8-1-17M47 27q2-8-1-16M52 27q2-8-1-14',
      [2, 3, 54, 27],
    ),
    trembleSucre: picto(
      [[main5, 3], [glucose(48, 17, 9)]],
      `M2 9q-2.500 4 0 8M30 6q2.500 4 0 8${monte(64, 24)}`,
      [0, 1, 70, 30],
    ),
    plaieOuverte: {
      ...picto(
        `M2 13h34v15H2ZM9 24h.1M17 26h.1M28 24h.1`,
        `M8 13q11-7 22 0-11 8-22 0ZM13 8v3M19 7v3M25 8v3${monte(66, 25)}`,
        [1, 2, 71, 28],
      ),
      mots: [[50, 21, 'LDL', 10]],
    },
    phlebiteComprime: picto(
      [[jambe], [pilule(38, 15, 0.32)]],
      `${caillot}M14.500 2v5M14.500 13v7`,
      [7, 1, 45, 30],
    ),
    soixanteCinq: {
      ...picto(
        [[marks.cane], [cigarette(30, 22)]],
        'M48 20q-2.500-2 0-3.500t0-3.500',
        [3, 0, 50, 32],
      ),
      mots: [[39, 11, '65 ans', 8]],
    },
    lupusEnceinte: picto([[tete + yeux], [foetus, 30]], ailes, [2, 2, 57, 28]),
    panneauSulfamide: {
      ...picto('M27 2l13 21H14Z', 'M27 9v7M27 19.500h.1', [3, 0, 48, 34]),
      mots: [[27, 32.5, 'sulfamides', 8]],
    },
    urinesVives: {
      ...picto(pot, 'M5 13h18M9 17.500h10M9 22h10', [3, 2, 50, 28]),
      mots: [[41, 20, 'OK', 11]],
    },
    psoriasisKilos: picto(
      'M26 7h20v20H26ZM31 14a5 5 0 0 1 10 0ZM36 14l2-3',
      `M3 12l4-4 6 1 5 5-1 7-6 4-6-3ZM7 12l3 2M11 17l3-1M7 18l3 1${baisse(54, 9)}`,
      [1, 4, 59, 26],
    ),
    // ---------- Immunité : cytokines ----------
    tuberculoseReveil: picto(
      marks.lungs,
      `${bacille(9, 17, 6, 3)}${bacille(36, 7, 10, 4)}${bacille(41, 16, 10, 4)}${bacille(34, 24, 9, 4)}`,
      [2, 1, 51, 30],
    ),
    coeurFaible: picto(coeurPetit, `M9 13l3 3M20 20l3-3${baisse(40, 9)}`, [0, 3, 46, 27]),
    papillon: {
      ...picto(tete + yeux, ailes, [2, 2, 64, 28]),
      mots: [
        [48, 14, 'anti‑', 9],
        [48, 25, 'ADN', 10],
      ],
    },
    fistule: picto(
      intestin,
      'M17 25v6M14 25v4M20 25v4M10 9.500h.1M15 9.500h.1M22 19.500h.1M14 19.500h.1',
      [2, 2, 30, 30],
    ),
    placentaFerme: picto(
      [[ig(10, 13)], [foetus, 28]],
      'M25.500 3v26M25.500 3q-3 13 0 26',
      [0, 2, 57, 28],
    ),
    crpZero: {
      ...picto(marks.lungs, `${rond(8.5, 20, 2.6)}M7 16l3-1`, [2, 2, 64, 28]),
      mots: [[50, 20, 'CRP 2', 10]],
    },
    colonPerce: picto(
      'M8 29V11q0-8 8-8h9q8 0 8 8v11q0 4-4 4h-5v4M15 29V13q0-3 3-3h5q3 0 3 3v5q0 1-1.500 1H18v11',
      `${rond(6, 13, 2)}${rond(6, 19, 2)}M3 24h.1M1 27h.1M5 27.500h.1M45 3l-6 10h7l-5 10`,
      [0, 1, 48, 30],
    ),
    carT: {
      ...picto(
        `${rond(16, 16, 10)}M6 16H2M26 16h4M16 6V2M16 26v4`,
        `M41 3l-6 10h7l-5 11${baisse(52, 9)}`,
        [0, 0, 58, 32],
      ),
      mots: [[16, 20, 'T', 12]],
    },
    goutteSansChoix: {
      ...picto(
        [['M8 2v13q0 4-3 7-3 5 2 6h20q5-1 2.500-5Q22 20 18 15V2'], [pilule(52, 15, 0.34)]],
        `${rond(26, 24.5, 3)}M31.500 20l3-2M33 25h3`,
        [1, 1, 66, 29],
      ),
      bloque: [[52, 15, 0.44]],
    },
    fievreMediterranee: picto(
      [[marks.fever], ['M26 27q3.500-4 7 0t7 0 7 0M26 22q3.500-4 7 0t7 0 7 0']],
      `${rond(37, 9, 4)}M37 1.500v1.500M30 9h1.500M42.500 9H44M32 4l1 1M42 4l-1 1`,
      [3, 0, 46, 31],
    ),
    still: picto(
      marks.fever,
      `M38 3a9 9 0 1 0 8 14A8.500 8.500 0 0 1 38 3ZM31 25h.1M36 27h.1M41 25h.1M45 28h.1`,
      [3, 1, 45, 30],
    ),
    boucheBlanche: picto(
      [
        [`${rond(16, 16, 13.5)}M9.500 12q2-2 4 0M18.500 12q2-2 4 0M9 18q7-3 14 0-1 8-7 8t-7-8Z`],
        [marks.needle, 31],
      ],
      'M12.500 21h.1M16 20h.1M19.500 21h.1M14 23.500h.1M18 23.500h.1',
      [1, 1, 60, 30],
    ),
    crohnNon: {
      ...picto(
        [[marks.needle], [intestin, 32]],
        'M42 9.500h.1M47 9.500h.1M54 19.500h.1M46 19.500h.1M50 9.500h.1',
        [2, 2, 62, 28],
      ),
      bloque: [[16, 15, 0.5]],
    },
    psoriasisEspace: {
      ...picto([[marks.needle], [calendrier, 32]], 'M4 28l3-3', [3, 1, 60, 30]),
      mots: [[48, 25, '2 à 3', 9]],
    },
    yeuxRouges2: picto(
      [[oeil], [rond(16, 16, 4.5)]],
      'M5 14.500l4 1M5 18l4-1M27 14.500l-4 1M27 18l-4-1M13 25q-3 3-1 5M20 25q3 3 1 5',
      [1, 7, 30, 25],
    ),
    troisAtopies: picto(
      [[marks.lungs], [nez, 31]],
      `${rond(43, 21, 1.8)}${rond(48, 21, 1.8)}M62 10h.1M68 8h.1M74 11h.1M64 16h.1M71 15h.1M77 17h.1M61 22h.1M67 21h.1M74 22h.1M69 26h.1`,
      [2, 1, 78, 30],
    ),
    // ---------- Immunité : lymphocytes, complément ----------
    anticorpsBas: picto(
      [[ig(12, 13)], [ig(32, 16, 0.7)], [ig(46, 19, 0.45)]],
      baisse(58, 9),
      [0, 2, 64, 28],
    ),
    ancaOvaires: {
      ...picto(marks.uterus, `${rond(5, 12, 2.2)}${rond(27, 12, 2.2)}`, [1, 2, 62, 28]),
      mots: [[47, 21, 'ANCA', 10]],
    },
    bulles: picto(
      'M2 25h48M8 29h.1M20 30h.1M33 29h.1M44 30h.1',
      'M6 25q-1-9 6-9t6 9M22 25q-1-14 9-14t9 14M43 25q0-6 3.500-6t3.500 6',
      [1, 6, 51, 26],
    ),
    lupusActif: picto(
      [[tete + yeux], [marks.joint, 30]],
      `${ailes}M48 2l-4 7h5l-4 7`,
      [2, 1, 62, 30],
    ),
    zonaThorax: picto(
      'M12 2v4q0 3-8 5v18M22 2v4q0 3 8 5v18M17 9v20',
      `${rond(20, 16, 1.3)}${rond(24, 15, 1.3)}${rond(27.5, 17, 1.3)}${rond(22, 20, 1.3)}${rond(26, 21, 1.3)}`,
      [2, 1, 30, 29],
    ),
    bpco: picto(
      [[marks.lungs], [cigarette(35, 22)]],
      `${fumee(53, 20)}${fumee(47, 20)}`,
      [2, 1, 56, 30],
    ),
    ebvNegatif: { ...picto(rein, 'M32 25h32', [3, 1, 64, 30]), mots: [[48, 20, 'EBV –', 10]] },
    perfusionMois: {
      ...picto([[poche], [calendrier, 26], [rein, 58]], 'M4 13h13', [3, 1, 88, 30]),
      mots: [[42, 26, '1', 13]],
    },
    jourGreffe: {
      ...picto([[rein], [calendrier, 30]], '', [3, 1, 58, 31]),
      mots: [[46, 25, 'J0', 11]],
    },
    rejet: picto(
      rein,
      `${rond(38, 8, 3)}${rond(44, 16, 3)}${rond(38, 24, 3)}M34 9.500 28 12m2.500-3L28 12l3.500 1M40.500 16H33m3-2.500-3 2.500 3 2.500M34 22.500 29 21m3-1.500L29 21l2 2.500`,
      [3, 2, 45, 28],
    ),
    serique: {
      ...picto(
        `M10 14Q5 2 9 2t4 11M20 14q5-12 1-12t-4 11${rond(15, 21, 8)}M12 19.500h.1M18 19.500h.1M15 22.500v1.500`,
        'M34 26h.1M39 28h.1M44 26h.1M49 28h.1',
        [5, 0, 50, 32],
      ),
      mots: [[42, 18, 'J10', 11]],
    },
    intestinSeul: picto(intestin, 'M16.500 .500a14.500 14.500 0 1 0 .1 0', [0, -1, 33, 32]),
    vaccinMeningo: {
      ...picto([[marks.vaccine], [calendrier, 32]], 'M4 28l3-3', [2, 1, 61, 30]),
      mots: [[48, 25, '2 sem.', 7.5]],
    },
    urinesNoires: picto(
      pot,
      `M5 11h18M5 14h18M5 17h18M5 20h18M5 23h18M5 26h18${rond(40, 15, 5)}M40 5v2M40 23v2M30 15h2M48 15h2M33 8l1.500 1.500M47 8l-1.500 1.500`,
      [3, 2, 49, 28],
    ),
    shu: picto(rein, `${chute}M50 6l5 2-3 4ZM55 16l4-1-1 5ZM49 21l5 3-5 2Z`, [3, 1, 58, 30]),
    kawasaki: {
      ...picto(
        [[marks.fever], [marks.child, 26]],
        'M38 22v3q0 4 4 4t4-4v-3M41 25h.1M43.500 26h.1',
        [3, 1, 78, 31],
      ),
      mots: [[70, 20, 'J5', 12]],
    },
    plaquettesGencives: {
      ...picto([[levres]], `${goutteDe(12, 20)}${chute}`, [1, 2, 72, 29]),
      mots: [[60, 20, '5 G/L', 9]],
    },
    sansAnticorps: {
      ...picto([[marks.child], [ig(46, 14)]], '', [2, 2, 58, 28]),
      bloque: [[46, 13, 0.5]],
    },
    // ---------- Os et goutte : la prise ----------
    deboutVerre: picto([[debout], [verre, 18]], `M22 13h16${horloge(56, 16, 8)}`, [1, 1, 64, 30]),
    perfusionAn: {
      ...picto([[poche], [rein, 46]], '', [3, 2, 74, 29]),
      mots: [[34, 22, '1 an', 11]],
    },
    osReserve: picto(
      osLong,
      `${rond(16, 12, 1.4)}${rond(15, 17, 1.4)}${rond(17.5, 21, 1.4)}${rond(13, 5, 1.2)}${rond(19, 27, 1.2)}`,
      [6, 0, 20, 32],
    ),
    arretVertebres: {
      ...picto(
        [[calendrier], [vertebre(2), 34], [vertebreTassee(11), 34], [vertebreTassee(20), 34]],
        'M66 6v18m-4-4.500 4 4.500 4-4.500',
        [2, 1, 70, 29],
      ),
      mots: [[16, 25, 'fin', 11]],
    },
    piqureJour: {
      ...picto([[marks.needle]], '', [3, 1, 66, 30]),
      mots: [
        [49, 14, 'chaque jour', 7],
        [49, 25, '18 mois', 8],
      ],
    },
    deuxPiqures: {
      ...picto([[marks.needle], [marks.needle, 14]], '', [3, 1, 79, 30]),
      mots: [
        [64, 14, 'par mois', 7],
        [64, 25, '1 an', 8],
      ],
    },
    calciumQuatreHeures: {
      ...picto([[marks.needle], [horloge(43, 16, 8)]], monte(82, 24), [3, 1, 85, 30]),
      mots: [[64, 19, 'Ca²⁺', 9]],
    },
    bebeGouttes: picto(marks.child, `${goutteDe(37, 4)}${goutteDe(37, 19)}`, [4, 1, 40, 30]),
    ampouleTroisMois: {
      ...picto(
        [['M12 2h6v6q4 2 4 7v13H8V15q0-5 4-7Z'], [calendrier, 28]],
        'M8 18h14',
        [5, 1, 54, 30],
      ),
      mots: [[44, 25, '3 mois', 7]],
    },
    foieFait: {
      ...picto(
        [['M3 11c0-6 8-8 14-7 6 0 12 0 12 3 0 5-6 7-10 8-4 2-6 6-10 6-5 0-6-5-6-10Z', 0, 4]],
        fleche(33, 15),
        [2, 4, 70, 24],
      ),
      mots: [[58, 18.5, 'OH', 9]],
    },
    reinAbime: {
      ...picto([[rein]], `M17 3l-3 6 5 4-4 6 4 5${fleche(33, 15)}`, [4, 1, 72, 30]),
      mots: [[60, 18.5, 'OH', 9]],
    },
    repasPhosphore: {
      ...picto(
        [[assiette, 4], ['M3 4v9M1 4v6q2 3 4 0V4M3 13v15M37 4v24M37 4q4 3 4 12h-4']],
        pilule(20, 16, 0.11),
        [0, 3, 72, 27],
      ),
      mots: [[58, 20, 'PO₄', 11]],
    },
    deuxHeures: {
      ...picto(
        [[pilule(12, 16, 0.3)], [pilule(62, 16, 0.3)]],
        'M25 16h24m-20-3.500L25 16l4 3.500M45 12.500l4 3.500-4 3.500',
        [1, 1, 72, 30],
      ),
      mots: [[37, 10, '2 h', 9]],
    },
    // ---------- Os et goutte : dangers et emplois de l’os ----------
    oesophageBrule: picto(
      [['M9 2v8q0 4 3 6v14M23 2v8q0 4-3 6v14']],
      `${pilule(16, 11, 0.13)}M35 6l-4 6.500h6L33 19M13.500 19q2.500 2 5 0M13.500 23q2.500 2 5 0`,
      [6, 1, 33, 30],
    ),
    perfusionFievre: {
      ...picto([[poche], [marks.fever, 40, 1]], 'M66 14h4M66 20l3-3', [3, 1, 70, 31]),
      mots: [[34, 21, 'J1', 11]],
    },
    osPaget: picto(
      [[debout], ['M34 3q12 13 0 26M44 3q14 13 0 26M34 3q5-4 10 0M34 29q5 3.500 10 0']],
      'M41 8q6 8 0 16M46 9q4 7 0 14',
      [1, 0, 54, 33],
    ),
    calciumCancer: {
      ...picto(
        [[osLong]],
        `${rond(16, 12, 2.6)}${rond(15.5, 20, 2)}${rond(19, 27, 1.5)}${monte(68, 24)}`,
        [6, 0, 68, 32],
      ),
      mots: [[45, 20, 'Ca²⁺', 12]],
    },
    machoireNue: picto(
      'M2 13h9M27 13h9M4 13V5q3 3 6 0v8M28 13V5q3 3 6 0v8M2 28h34',
      'M11 13q8 9 16 0M15 17.500v4M19 18.500v4M23 17.500v4M20 1l-3 4.500h4.500L18.500 10',
      [1, 0, 36, 30],
    ),
    femurCuisse: picto(osLong, 'M10 15h12M10 18h12M28 9l-3 5h5l-3 5', [6, 0, 26, 32]),
    dialyseCalcium: {
      ...picto([[rein]], `${rond(37, 10, 5)}M32 10h-4M37 15v6h-9${baisse(76, 9)}`, [4, 1, 78, 30]),
      mots: [[58, 20, 'Ca²⁺', 9]],
    },
    vertebresSein: picto(
      [[osLong, 62], ['M34 4q0 8 5 11 1 6-4 8M54 4q0 8-5 11-1 6 4 8M34 23q0 4 1 6M54 23q0 4-1 6']],
      `${vertebre(2)}${vertebre(11)}${vertebre(20)}${rond(39.5, 17, 4)}${rond(48.5, 17, 4)}`,
      [3, 0, 84, 32],
    ),
    bouffeeRouge: picto(
      [[tete + yeux]],
      'M8 15h3M21 15h3M34 6q3 3 0 6t0 6 0 6M40 8q3 3 0 6t0 6 0 4',
      [2, 2, 42, 28],
    ),
    osRayons: picto(
      [[osLong, 26]],
      `${rond(9, 16, 1.5)}M9 12.500 6.500 8a9 9 0 0 1 5 0ZM12 17.800l5 .2a9 9 0 0 1-2.500 4.300ZM6 17.800l-5 .2a9 9 0 0 0 2.500 4.300ZM21 10l9 3M21 16h9M21 22l9-3`,
      [0, 0, 52, 32],
    ),
    coeurCerveau: picto(
      [[coeurPetit], [marks.brain, 34]],
      'M1 20h6l1.500-2.500L10 20h1.500l1-11q4-1.500 6.500 1.500T22 20h9M53 20a6 6 0 1 0 .1 0M53 22.500V26l2.500 1.500',
      [1, 2, 66, 32],
    ),
    sansParathyroides: {
      ...picto(
        [[marks.thyroid, 0, 5]],
        `${monte(66, 25)}M9.500 11.500h.1M9 19h.1M22.500 11.500h.1M23 19h.1`,
        [3, 4, 68, 24],
      ),
      mots: [[47, 21, 'Ca²⁺', 10]],
    },
    tetanie: picto(
      [[main5]],
      'M2 11q-2 3.500 0 7M24 10q2 3.500 0 7M31 24h4l1.500-14 2 17 1.500-3h6q5-7 10 0h4',
      [0, 1, 61, 30],
    ),
    jambesArquees: {
      ...picto(
        'M6 2h16M8 2q-8 12 1 27h-6M20 2q8 12-1 27h6M14 2v5',
        `${baisse(58, 9)}`,
        [1, 0, 64, 31],
      ),
      mots: [[42, 20, 'PO₄', 10]],
    },
    vertebresTassees: picto(
      [[vertebre(2)], [debout, 40]],
      `${vertebreTassee(11)}${vertebreTassee(20)}${baisse(33, 9)}`,
      [3, 1, 54, 30],
    ),
    osMou: picto(
      [
        [
          'M12 8a3.500 3.500 0 1 1 4-5 3.500 3.500 0 1 1 4 5q-5 8 0 16a3.500 3.500 0 1 1-4 5 3.500 3.500 0 1 1-4-5q-5-8 0-16Z',
        ],
        [nuage, 14, 5],
      ],
      'M9.500 16l4-1M17.500 18l-3-1',
      [6, 0, 46, 32],
    ),
    // ---------- Goutte ----------
    diarrheeGoutte: picto(
      [[intestin], [pilule(48, 15, 0.3)]],
      'M5 28.500v3M10 28.500v3M15 28.500v3M20 28.500v3',
      [2, 2, 58, 31],
    ),
    avecMacrolide: {
      ...picto([[pilule(13, 16, 0.3)], ['M36 8h34v16H36Z']], 'M27 16h6M30 13v6', [2, 4, 70, 24]),
      mots: [[53, 19, '‑mycine', 8]],
    },
    unPuisDemi: {
      ...picto(
        [[`${rond(9, 16, 7)}M4 16h10`], [horloge(30, 16, 7)], ['M44 16a7 7 0 0 0 14 0Z']],
        '',
        [-1, 1, 66, 30],
      ),
      mots: [
        [9, 6, '1 mg', 6],
        [51, 11, '0,5 mg', 6],
      ],
    },
    sixMoisGoutte: {
      ...picto(
        [[calendrier], [pied, 32]],
        `${rond(58, 24.5, 3)}M63.500 20l3-2M65 25h3.500`,
        [2, 1, 68, 29],
      ),
      mots: [[16, 26, '6', 13]],
    },
    pericarde: picto(
      'M16 25 7 16.500C1 9.500 10 4.500 16 11.500 22 4.500 31 9.500 25 16.500Z',
      'M16 31 3 18.500C-6 7 7-3 16 4.500 25-3 38 7 29 18.500ZM36 6l-3 5h5l-3 5',
      [-3, 0, 43, 32],
    ),
    reinEstomac: {
      ...picto(
        [[rein], [marks.stomach, 28]],
        `M64 16q-3 4-3 6a3 3 0 0 0 6 0q0-2-3-6Z`,
        [4, 1, 66, 30],
      ),
      mots: [],
    },
    criseRein: {
      ...picto(
        [[pied], [rein, 38]],
        `${rond(26, 24.5, 3)}M31.500 20l3-2M55 3l-3 6 5 4-4 6 4 5`,
        [1, 1, 70, 30],
      ),
    },
    visageGonfle: {
      ...picto(
        [
          ['M16 4c10 0 15 5 14 13-1 7-7 11-14 11S3 24 2 17C1 9 6 4 16 4ZM12 21q4-1.500 8 0'],
          [marks.fever, 34, 1],
        ],
        'M8.500 11.500q3 2 5 0M18.500 11.500q3 2 5 0M7 17h.1M10 19h.1M23 18h.1M25.500 15.500h.1M16 7.500h.1',
        [0, 1, 66, 31],
      ),
    },
    doseEscalier: {
      ...picto('M3 28h10v-6h10v-6h10v-6h10v18', 'M9 13l14-9m-5.500 0H23l-2 5', [2, 2, 72, 28]),
      mots: [[56, 21, '360', 9]],
    },
    criseAuDebut: {
      ...picto(
        [[calendrier], [pied, 32]],
        `${rond(58, 24.5, 3)}M63.500 20l3-2M65 25h3.500`,
        [2, 1, 68, 29],
      ),
      mots: [[16, 25, '1er mois', 6]],
    },
    reinTrente: {
      ...picto([[rein]], '', [4, 1, 68, 30]),
      mots: [[52, 20, 'DFG 25', 10]],
    },
    uriqueSort: picto(
      [[rein]],
      'M12 9l2.500-1.500 1.500 2.500-2.500 1.500ZM13 17l2.500-1.500 1.500 2.500-2.500 1.500ZM36 10l2.500-1.500 1.500 2.500-2.500 1.500ZM34 18l2.500-1.500 1.500 2.500-2.500 1.500ZM30 24v5m-3-3 3 3 3-3',
      [4, 1, 38, 31],
    ),
    quatreHeuresZero: {
      ...picto([[tubeSang], [horloge(34, 16, 8)]], '', [8, 1, 54, 30]),
      mots: [[53, 21, '0', 15]],
    },
    globuleEclate: {
      ...picto(
        [
          [
            'M16 5q3 2 6-1 2 3 5 2-1 4 2 6-3 3-1 6-4 0-5 3-3-2-6 1-1-4-5-3 1-4-3-5 3-2 1-6 5 0 6-3Z',
            -2,
            2,
          ],
        ],
        `${rond(14, 15.5, 3)}M3 6l2 2M2 25l3-2M29 27l-2-2`,
        [1, 3, 72, 26],
      ),
      mots: [[53, 20, 'G6PD', 11]],
    },
    tubeGlace: picto(
      [[tubeSang, 6]],
      'M4 17l5 2v6l-5 2-5-2v-6ZM-1 19l5 2 5-2M4 21v6M31 13l5 2v6l-5 2-5-2v-6ZM26 15l5 2 5-2M31 17v6',
      [-2, 1, 40, 30],
    ),
    celluleEclate: {
      ...picto(
        [[`${rond(13, 16, 5)}M4 10q2-6 9-6M22 10q-2-6-9-6M3 20q2 8 10 8M23 20q-2 8-10 8`]],
        'M30 8l3-1.500 1.500 3-3 1.500ZM29 16l3-1.500 1.500 3-3 1.500ZM30 24l3-1.500 1.500 3-3 1.500ZM24 12l3-1M25 18h2M24 23l3 1',
        [2, 2, 34, 28],
      ),
    },
    // ---------- Contraception et grossesse : pilules, implant, stérilets, urgence ----------
    auraSeule: picto(marks.mind, zigzag, [2, 1, 28, 30]),
    jambeCaillot: picto(jambe, `M14.500 2v26${caillot}`, [4, 1, 24, 31]),
    tensionGrossesse: {
      ...picto(foetus, '', [2, 2, 62, 28]),
      mots: [[47, 20, '15/10', 10]],
    },
    accoucheeTension: {
      ...picto([[marks.uterus]], `${goutteDe(35, 4)}${goutteDe(41, 15)}`, [2, 1, 76, 30]),
      mots: [[63, 21, '17/11', 10]],
    },
    allaiteSeul: picto([[marks.child], [biberon, 30]], '', [3, 1, 50, 30]),
    extraUterine: picto(
      marks.uterus,
      'M23.500 6.500a3.200 3.200 0 1 0 6.400 0 3.200 3.200 0 1 0-6.400 0',
      [2, 1, 30, 30],
    ),
    migraineAura: picto([[marks.mind], [blister(), 40]], zigzag, [2, 1, 70, 30]),
    fumeuse38: {
      ...picto([[cigarette(4, 19)]], fumee(22, 15), [2, 2, 66, 26]),
      mots: [[50, 20, '38 ans', 9]],
    },
    sixSemainesBebe: {
      ...picto([[marks.child]], '', [3, 1, 62, 30]),
      mots: [[48, 20, '6 sem.', 9]],
    },
    lamotrigineBaisse: picto(
      [[marks.brain], [blister(), 34]],
      `${eclair}${baisse(74, 9)}`,
      [2, 1, 78, 30],
    ),
    premierePilule: { ...picto([[blister()]], '', [2, 3, 56, 27]), mots: [[46, 21, '1ʳᵉ', 13]] },
    phlebitesDouble: {
      ...picto([[jambe]], `M14.500 2v26${caillot}`, [4, 1, 52, 31]),
      mots: [[41, 21, '× 2', 15]],
    },
    pauseSept: {
      ...picto([[blister(8)]], goutteDe(40, 8), [2, 3, 64, 27]),
      mots: [[56, 20, '7 j', 11]],
    },
    sansPause: picto(
      [[blister()], [blister(), 38]],
      'M30.500 16.500h7m-3-3 3 3-3 3',
      [2, 3, 68, 27],
    ),
    brasTroisAns: {
      ...picto([['M3 6h26q4 0 4 4M3 17h24q3 0 5 4']], 'M9 11.500h13', [1, 3, 64, 22]),
      mots: [[51, 16, '3 ans', 10]],
    },
    tachesCalendrier: picto(
      calendrier,
      [
        [8, 16],
        [12, 16.5],
        [22, 19],
        [10, 24],
        [19, 25],
        [25, 24.5],
      ]
        .map(([x, y], i) => rond(x, y, 1 + (i % 3) * 0.6))
        .join(''),
    ),
    reglesMoins: picto([[marks.uterus]], `${goutteDe(38, 8)}${baisse(49, 9)}`, [2, 1, 53, 30]),
    reglesPlus: picto(
      [[marks.uterus]],
      `${goutteDe(36, 3)}${goutteDe(44, 14)}${goutteDe(35, 17)}M57 3l-5 8h6l-4 8`,
      [2, 1, 58, 31],
    ),
    piqureDouze: {
      ...picto([[marks.needle], [calendrier, 32]], '', [3, 1, 60, 30]),
      mots: [[48, 24, '12', 11]],
    },
    osPoids: picto(
      [[osLong], ['M34 26h26v-4q-13-5-26 0ZM47 19.500v-3']],
      `M10 15h12M11 18l4-2 3 3 3-2${monte(70, 23)}`,
      [6, 0, 70, 32],
    ),
    urgenceCinq: { ...picto([[marks.urgent]], '', [6, 1, 48, 31]), mots: [[41, 22, '5 jours', 8]] },
    seinRuban: picto(
      [['M6 3q0 9 6 14-3 5 1 12M30 3q0 9-6 14 3 5-1 12']],
      `${rond(18, 20, 5)}M18 20h.1M43 4q6 3 3 10l-7 14M43 4q-6 3-3 10l7 14`,
      [4, 1, 48, 30],
    ),
    malgreInducteur: picto([[marks.brain], [marks.shield, 34]], eclair, [2, 1, 62, 30]),
    urgenceBouche5: {
      ...picto([[levres], [pilule(48, 14, 0.2)]], '', [1, 3, 84, 24]),
      mots: [[70, 18, '5 j', 11]],
    },
    urgenceBouche3: {
      ...picto([[levres], [pilule(48, 14, 0.2)]], '', [1, 3, 84, 24]),
      mots: [[70, 18, '3 j', 11]],
    },
    laitJete: {
      ...picto(
        [['M24 5l9 10-11 10q-2 2-4 0l-6-7q-2-2 0-4ZM24 5q3-3 5 0 3-2 4 0t0 4q3 2 0 6']],
        `${goutteDe(10, 20)}${goutteDe(4, 12)}`,
        [-1, 1, 58, 30],
      ),
      mots: [[47, 20, '7 j', 11]],
    },
    colOuvert: picto(
      [[marks.uterus], [pilule(44, 16, 0.24)]],
      'M11 27H5m3-3-3 3 3 3M21 27h6m-3-3 3 3-3 3',
      [1, 1, 53, 31],
    ),
    allaite21: {
      ...picto([[marks.child], [biberon, 28]], '', [3, 1, 74, 30]),
      mots: [[65, 20, 'J21', 10]],
    },
    potassiumCousine: {
      ...picto([[rein]], monte(66, 23), [4, 1, 68, 30]),
      mots: [[47, 21, 'K⁺', 14]],
    },
    asthmeCortisone: picto([[marks.lungs], [pilule(47, 16, 0.24)]], eclair, [2, 1, 56, 30]),
    // ---------- Grossesse et accouchement ----------
    sortieEpaule: picto(
      [['M4 28q2-9 9-10 2 5 8 5 7 1 8 5']],
      `${rond(14, 10, 6)}${goutteDe(38, 5)}${goutteDe(46, 15)}`,
      [2, 2, 52, 28],
    ),
    septContractions: {
      ...picto(contractions, '', [1, 1, 78, 29]),
      mots: [
        [59, 14, '7', 13],
        [59, 26, '10 min', 8],
      ],
    },
    eauSodium: {
      ...picto([[goutteDe(11, 3)], [goutteDe(20, 13)]], baisse(66, 9), [4, 1, 68, 29]),
      mots: [[45, 21, 'Na⁺', 13]],
    },
    uterusMou: {
      ...picto(
        [['M4 8q-2 9 5 10 1 9 8 9t8-9q7-1 5-10M9 18q8-4 16 0']],
        `${goutteDe(38, 5)}${goutteDe(38, 18)}`,
        [1, 4, 74, 28],
      ),
      mots: [[60, 20, '30 min', 8]],
    },
    puisPilule: {
      ...picto(
        [[pilule(9, 18, 0.22)], [pilule(62, 18, 0.22)]],
        'M21 21h28m-4-3.500 4 3.500-4 3.500',
        [0, 4, 72, 24],
      ),
      mots: [[35, 14, '1 à 2 j', 8]],
    },
    cicatriceUterus: picto(
      marks.uterus,
      'M10 17h12M12 14.500v5M16 14.500v5M20 14.500v5',
      [2, 1, 28, 30],
    ),
    colFerme: picto(
      [[marks.uterus], [marks.clock, 32, 6, 0.7]],
      'M12.500 24h7M12.500 27h7',
      [2, 1, 54, 30],
    ),
    vaisseauxSerres: picto(
      [['M2 4q15 0 16 9 1-9 16-9M2 28q15 0 16-9 1 9 16 9']],
      `M18 1v7m-3-3 3 3 3-3M18 31v-7m-3 3 3-3 3 3${monte(44, 23)}`,
      [1, 0, 49, 32],
    ),
    contractions48: {
      ...picto([[contractions]], '', [1, 1, 76, 28]),
      mots: [[60, 21, '48 h', 11]],
    },
    contractionsTete: picto(
      [[contractions], [tete + yeux, 42]],
      `M75 2l-4 7h5l-4 6${baisse(83, 14)}`,
      [1, 1, 86, 30],
    ),
    contractionsCoeur: picto([[contractions], [marks.heart, 42]], '', [1, 2, 74, 28]),
    asthmeTension: picto(
      [[marks.lungs], [foetus, 34]],
      `${eclair}${monte(72, 23)}`,
      [2, 1, 76, 30],
    ),
    foieGlobules: picto(
      [[foie, 0, 4]],
      `${rond(38, 10, 4)}${rond(47, 17, 4)}M35 23l4-3 1 4M43 27l5-2`,
      [2, 3, 51, 26],
    ),
    tensionPerfusion: {
      ...picto([[foetus], [poche, 30]], '', [2, 2, 84, 28]),
      mots: [[66, 20, '17/11', 11]],
    },
    reflexesPartis: picto(
      [['M3 6h14q5 0 6 5l3 14M3 16h10q3 0 4 3l3 9']],
      'M36 4l10 5-3 5-10-5ZM38.500 11.500 31 26M50 24h12M50 28h12',
      [1, 2, 63, 28],
    ),
    convulsionsGrossesse: {
      ...picto([[foetus], [marks.brain, 30]], 'M65 2l-5 8h6l-4 8', [2, 1, 66, 30]),
    },
    cerveauPrema: {
      ...picto([[foetus], [marks.brain, 34]], '', [2, 1, 90, 30]),
      mots: [[80, 20, '32 SA', 8]],
    },
    rhesus28: {
      ...picto([[foetus], [marks.needle, 28]], '', [2, 1, 84, 30]),
      mots: [
        [72, 14, 'A −', 11],
        [72, 26, '28 SA', 8],
      ],
    },
    saignement72: {
      ...picto([[foetus]], goutteDe(36, 8), [2, 1, 70, 30]),
      mots: [[57, 20, '72 h', 11]],
    },
    soirPreeclampsie: picto([[foetus], [pilule(66, 19, 0.17)]], lune(44, 7), [2, 1, 73, 30]),
    avantConception: {
      ...picto([[calendrier], [foetus, 48]], 'M32 17h12m-4-3.500 4 3.500-4 3.500', [2, 1, 76, 30]),
      mots: [[16, 24, '−1 mois', 5.6]],
    },
    spinaBifida: {
      ...picto([[marks.spine]], 'M12 21q-5 3 0 6', [6, 1, 56, 30]),
      mots: [[45, 20, '5 mg', 11]],
    },
    // ---------- Ménopause, règles et fertilité ----------
    patchPhlebite: picto(
      [[jambe, 34], ['M4 9h20q3 0 3 3v8q0 3-3 3H4q-3 0-3-3v-8q0-3 3-3Z']],
      'M8 13h.1M14 13h.1M20 13h.1M8 19h.1M14 19h.1M20 19h.1',
      [0, 1, 58, 31],
    ),
    chaleurOs: picto(
      [[tete + yeux], [osLong, 44]],
      'M34 6q3 3 0 6t0 6 0 6M40 8q3 3 0 6t0 6 0 4',
      [2, 0, 70, 33],
    ),
    cremeVagin: picto(
      [['M4 8h20l5 4v8l-5 4H4ZM29 13h4v6h-4']],
      `${goutteDe(42, 10)}`,
      [2, 3, 48, 26],
    ),
    endometrePousse: picto(
      [[marks.uterus]],
      `M13 13q3-2 6 0M13 16q3-2 6 0M14 19h4${monte(38, 23)}`,
      [2, 1, 42, 30],
    ),
    uterusPlus: { ...picto([[marks.uterus]], 'M43 9v14M36 16h14', [2, 1, 52, 30]) },
    coucherPilule: picto([[pilule(13, 16, 0.26)]], `${lune(38, 5)}M52 6h5l-5 6h5`, [0, 1, 60, 30]),
    irmMeningiome: picto(
      crane,
      `${rond(23, 10, 3.2)}M36 16h8m-3-3 3 3-3 3M50 5h18v22H50ZM59 10a5 6 0 1 0 0 12 5 6 0 1 0 0-12`,
      [3, 3, 67, 28],
    ),
    endometriose: picto(
      marks.uterus,
      `${rond(5, 22, 1.5)}${rond(27, 21, 1.8)}${rond(25, 26, 1.2)}${rond(8, 27, 1.2)}${rond(28, 14.5, 1.2)}`,
      [2, 1, 29, 30],
    ),
    poilsAcne: picto(
      [[tete + yeux]],
      'M10 18l-1.500 2M13 18.500l-1 2M19 18.500l1 2M22 18l1.500 2M9 13h.1M23 13.500h.1M7.500 15.500h.1',
      [2, 2, 29, 28],
    ),
    pousseePuisRien: picto('M3 3v26h40', 'M4 20h5q3-15 7-13 3 2 5 12 2 7 6 7h14', [1, 1, 43, 30]),
    puberteTot: {
      ...picto([[marks.child], [calendrier, 32]], '', [3, 1, 60, 30]),
      mots: [[48, 24.5, '7 ans', 7]],
    },
    eteintDeSuite: picto('M3 3v26h40', 'M4 14h6q2 0 3 6t4 6h24', [1, 1, 43, 30]),
    fivBlocage: picto(
      [[rond(12, 16, 10) + rond(12, 16, 3)], [marks.clock, 30, 4, 0.75]],
      'M25 5v22',
      [1, 3, 54, 26],
    ),
    fibromeSaigne: picto(marks.uterus, `${rond(21, 12.5, 3.2)}${goutteDe(38, 10)}`, [2, 1, 42, 30]),
    chaleurNuit: picto(
      [[tete + yeux]],
      `M34 6q3 3 0 6t0 6 0 6M40 8q3 3 0 6t0 6 0 4${lune(56, 7)}`,
      [2, 2, 66, 28],
    ),
    foieTroisMois: {
      ...picto(
        [
          [foie, 0, 4],
          [calendrier, 34],
        ],
        '',
        [2, 1, 62, 30],
      ),
      mots: [[50, 24.5, '3 mois', 6.5]],
    },
    cinqJoursCycle: picto(
      calendrier,
      [7, 11.5, 16, 20.5, 25].map((x) => rond(x, 17, 1.6)).join('') +
        'M7 24h.1M11.500 24h.1M16 24h.1M20.500 24h.1M25 24h.1',
    ),
    visionFloueComprime: picto(
      [[marks.eye], [pilule(46, 16, 0.22)]],
      'M5 5q3 3 6 0t6 0 6 0 6 0M5 27q3-3 6 0t6 0 6 0 6 0',
      [1, 1, 55, 30],
    ),
    ovairesEnormes: picto(
      [['M4 6q-2 7 6 8h3m15-8q2 7-6 8h-3M11 11q5-3 10 0 2 7-2 10v8h-6v-8q-4-3-2-10Z', 14]],
      `${rond(11, 14, 9)}${rond(8, 11, 2.5)}${rond(14, 17, 2.5)}${rond(49, 14, 9)}${rond(46, 11, 2.5)}${rond(52, 17, 2.5)}`,
      [1, 2, 58, 29],
    ),
    ovulation36: {
      ...picto(
        [[marks.needle], [rond(42, 16, 8)]],
        `${rond(54, 9, 2)}M49 11l3-1.300`,
        [3, 1, 84, 30],
      ),
      mots: [[72, 20, '36 h', 11]],
    },
    hypophyseMuette: picto(
      [[marks.brain], [rond(52, 16, 9)]],
      `${rond(16, 28, 2)}M34 16h2M38 16h2`,
      [2, 1, 61, 31],
    ),
    // ---------- Œil : la pression ----------
    cilsLongs: picto(
      oeilA(0, 3),
      'M6.500 11.500 3 6M11 9.500 9.500 3.500M16 9V2.500M21 9.500l1.500-6M25.500 11.500 29 6',
      [0, 1, 32, 27],
    ),
    irisFonce: picto(
      [[oeilA(0, 0, 1.6)], [oeilA(33, 0)]],
      `${rond(16, 16, 4.6)}${rond(16, 16, 3.4)}${rond(16, 16, 2.4)}`,
      [0, 6, 66, 20],
    ),
    goutteSoir: picto([[oeilA(0, 6)]], `${goutteDe(16, 0)}${lune(38, 5)}`, [0, -1, 54, 30]),
    asthmeGoutte: picto(
      [[marks.lungs]],
      `${goutteDe(39, 5)}M34 24l10 0M39 20.500v.1`,
      [2, 1, 45, 29],
    ),
    poulsGoutte: {
      ...picto([[coeurPetit]], '', [1, 3, 66, 26]),
      mots: [[50, 21, '45', 16]],
    },
    blocCoeur: picto(
      'M2 24h4q2.500-5 5 0h4l2 2 3-20 3 22 1.500-4H29q2.500-5 5 0h9q2.500-5 5 0h4l2 2 3-20 3 22 1.500-4H64',
      'M39 5v13M39 22.500v.1',
      [0, 2, 66, 28],
    ),
    reinPotassium: {
      ...picto([[rein]], baisse(64, 9), [4, 1, 68, 30]),
      mots: [[50, 20, 'K⁺', 13]],
    },
    criseVeine: picto(
      [[poche], [oeilA(22, 4)]],
      'M27 12l-3-3M34 8.500V4M42 8.500 43 4.500M49 12l3-3',
      [2, 1, 54, 28],
    ),
    bebeDort: {
      ...picto([[marks.child]], 'M30 6h5l-5 6h5M38 2h4l-4 5h4', [4, 1, 66, 28]),
      mots: [[53, 23, '< 2 ans', 9]],
    },
    goutteImao: {
      ...picto([[goutteDe(9, 7)]], panneau(28), [2, 3, 78, 24]),
      mots: [[62, 20, 'IMAO', 11]],
    },
    boucheSecheDort: picto([[levres, 0, 6]], 'M31 12h6l-6 7h6M41 5h5l-5 6h5', [1, 3, 47, 26]),
    laserOeil: picto(
      oeilA(0, 3),
      'M31 1 20.500 13M31 7v.1M25 1v.1M12 7.500 10 4M8 10 5 7',
      [0, 0, 33, 28],
    ),
    pupilleSerree: picto(
      'M2 16c5-8 23-8 28 0-5 8-23 8-28 0Z' + rond(16, 16, 5.8),
      `${rond(16, 16, 0.9)}M4 16h5m-2-2 2 2-2 2M28 16h-5m2-2-2 2 2 2`,
      [0, 7, 32, 18],
    ),
    oeilSain: {
      ...picto([[oeilA(0, 0, 3.6)], [oeilA(35, 0)]], goutteDe(51, -5), [0, -6, 68, 35]),
      mots: [
        [16, 28, 'crise', 6.5],
        [51, 28, 'sain', 6.5],
      ],
    },
    crampeFront: picto(crane, 'M9 1.500 11.500 7M16 0v6M23 1.500 20.500 7', [2, -1, 28, 32]),
    eauVersSang: picto(
      [['M2 16c5-8 23-8 28 0-5 8-23 8-28 0Z'], ['M46 3q-4 13 0 26M58 3q-4 13 0 26']],
      `${goutteDe(16, 9)}${fleche(29, 16, 12)}`,
      [0, 2, 62, 28],
    ),
    coeurPlein: picto(
      [[coeurPetit]],
      'M6.500 16.500q2.500-2 5 0t5 0 5 0 4 0M9.500 20.500q2-1.500 4 0t4 0 4 0M13.500 24.500q1.500-1 3 0t3 0',
      [2, 4, 28, 25],
    ),
    // ---------- Œil : l’examen et la rétine ----------
    pupilleRepos: picto(
      `M2 16c5-8 23-8 28 0-5 8-23 8-28 0Z${rond(16, 16, 5.8)}M11 18.500h10`,
      'M34 9h6l-6 7h6M43 4h4l-4 5h4',
      [0, 3, 49, 24],
    ),
    lunettesEnfant: picto(
      [[marks.child]],
      `${rond(11.5, 15, 3.6)}${rond(20.5, 15, 3.6)}M15.100 15h1.800`,
      [4, 1, 24, 27],
    ),
    presFlou: picto(
      livre(),
      'M5 12q1.500-1.500 3 0t3 0 2 0M5 16.500q1.500-1.500 3 0t3 0 2 0M19 12q1.500-1.500 3 0t3 0 2 0M19 16.500q1.500-1.500 3 0t3 0 2 0',
      [1, 4, 30, 23],
    ),
    enfantRouge: picto(
      [[marks.child]],
      `${rond(8.5, 18, 1.7)}${rond(23.5, 18, 1.7)}M33 26V8q0-3 2.500-3T38 8v18M35.500 14v12`,
      [4, 1, 36, 28],
    ),
    tensionGoutte: {
      ...picto([[goutteDe(8, 6)]], monte(22, 24), [1, 2, 66, 28]),
      mots: [[47, 21, '19/11', 13]],
    },
    pupilleLivre: picto(
      [[oeilA(0, 0, 4.4)], [livre(34, 0)]],
      'M39 12h6M39 16h6M39 20h6M53 12h6M53 16h6M53 20h6',
      [0, 3, 66, 24],
    ),
    angleEtroit: picto(
      'M2 25C6 4 26 4 30 25M12 13.500q-5 1.500-7.500 6M20 13.500q5 1.500 7.500 6M8 26q8-9 16 0-8 5-16 0Z',
      'M6 14.500 1.500 11M26 14.500l4.500-3.500',
      [0, 7, 32, 23],
    ),
    ordonnanceBarree: picto(
      [[feuille()], [goutteDe(37, 9)]],
      'M30 6l14 18M44 6 30 24',
      [3, 1, 43, 30],
    ),
    trenteSecondes: {
      ...picto([[oeilA(0, 5)]], 'M9 6 6.500 2M16 5V0M23 6l2.500-4', [0, -1, 68, 31]),
      mots: [[51, 25, '30 s', 13]],
    },
    tonometre: picto(oeilA(0, 9), 'M12.500 1h7l-1.500 12h-4ZM12.500 4.500h7', [0, 0, 32, 34]),
    plaieVerte: picto(
      oeilA(0, 2, 2),
      'M18 15q4-2 5 1t-3 5q-3 0-3-2.500T18 15ZM30 2 23 10M26 1l-5 7',
      [0, 0, 33, 27],
    ),
    peauJaune: picto(
      [[debout], ['M27 4h10M28.500 4v6l-3 4v13h13V14l-3-4V4', 0, 0]],
      'M25.500 19h13M25.500 23h13',
      [1, 1, 40, 30],
    ),
    oeilPerce: picto(
      oeilA(0, 0),
      'M19 14q2.500 4 1 8t1 8M22 14.500q2.500 3.500 1 7.500t1 8M17 13l1.500 2.500',
      [0, 7, 32, 25],
    ),
    piqureOeil3: {
      ...picto([[oeilA(0, 5)], [marks.needle, 21, -5, 0.9]], '', [0, -3, 78, 31]),
      mots: [[64, 24, '3 mois', 9]],
    },
    lignesTordues: picto(
      'M3 3h26v26H3ZM3 9.500h26M9.500 3v26M22.500 3v26M3 22.500h26',
      'M3 16q6 0 9-3.500t8 1 9 2.500M16 3q0 6 3.500 9t-1 8-2.500 9',
      [1, 1, 30, 30],
    ),
    maculaSucre: picto(
      [[oeilA(0, 0)]],
      `${glucose(43, 16, 8)}M35 16h-3M51 16h3M47 9l1.500-2.500`,
      [0, 5, 56, 22],
    ),
    oeilApresPiqure: picto(
      [[oeilA(0, 5)], [marks.needle, 24, -3, 0.8]],
      'M5 13 2 10M11 9.500 9.500 6M18 9l.5-3.500M46 12l-3.500 6h4.500l-3 7',
      [0, -2, 52, 32],
    ),
    avcMois: {
      ...picto([[marks.brain]], 'M22 11l3 2.500-3 2.500 3 2.500', [4, 3, 74, 25]),
      mots: [[55, 20, '3 mois', 10]],
    },
    // ---------- Œil : œil rouge, œil sec ----------
    cilsDedans: picto(
      oeilA(0, 0),
      'M8 11.500q2 1 3 3.500M12 9.800q1 1.500 1.500 3.500M20 9.800q-1 1.500-1.500 3.500M24 11.500q-2 1-3 3.500M8 20.500q2-1 3-3M24 20.500q-2-1-3-3',
      [0, 7, 32, 18],
    ),
    lentilleTachee: picto(
      'M3 21q13-24 26 0-13 6-26 0Z',
      'M9 17.500q3-2 5 0t4.500 1T24 17M12 12.500q2 1.500 4 0t4 .500',
      [1, 6, 30, 20],
    ),
    pusOeil: picto(
      oeilA(0, -2),
      `${goutteDe(8, 20)}${goutteDe(18, 22)}M4 9 2 6M28 9l2-3`,
      [0, 3, 32, 34],
    ),
    abcesHoraire: {
      ...picto([[oeilA(0, 0)]], `${rond(20, 13.5, 2)}${horloge(43, 16, 8)}`, [0, 5, 78, 22]),
      mots: [[65, 19.5, '1 h', 10]],
    },
    fougere: picto(rond(16, 16, 13), dendrite(8, 21), [1, 1, 30, 30]),
    lavageOeil: picto(
      [[oeilA(0, 6)], ['M20 1h12v5H20ZM20 3.500h-3l-2 3']],
      'M14 9.500q-1 5 1 9t-1 9M10.500 11q-1 4 .500 8t-1 8',
      [0, 0, 34, 32],
    ),
    avantInjection: picto(
      [[oeilA(0, 5)], [marks.needle, 34, -1, 0.85]],
      `${goutteDe(16, -2)}M6 8 3.500 5.500M26 8l2.500-2.500`,
      [0, -4, 62, 32],
    ),
    gratte: {
      ...picto(
        [[oeilA(0, 0)]],
        'M4 8l2-3 2 3 2-3 2 3 2-3 2 3 2-3 2 3 2-3 2 3 2-3 2 3',
        [0, 3, 68, 22],
      ),
      mots: [[51, 20, '5 min', 11]],
    },
    avantPollen: picto(
      [[calendrier]],
      `${fleur(45, 12)}M36 24l-3 0m1.500-1.500L33 24l1.500 1.500`,
      [1, 2, 54, 28],
    ),
    grainsFermes: picto(
      [[rond(16, 16, 12)]],
      `${[
        [11, 12],
        [17, 10],
        [21, 15],
        [12, 18],
        [17, 21],
        [16, 15.5],
      ]
        .map(([x, y]) => rond(x, y, 1.6))
        .join('')}`,
      [2, 2, 28, 28],
    ),
    corneePercee: picto(
      'M2 24Q6 7 14 5.500M20 5.700Q27 8 30 24',
      `${dendrite(10, 21)}M17 9V1m-3 3 3-3 3 3`,
      [0, -1, 32, 27],
    ),
    pressionSemaines: {
      ...picto([[cadran(14, 21, 62, 11)], [calendrier, 34]], '', [1, 3, 64, 27]),
      mots: [[50, 25, '3 sem', 7.5]],
    },
    cristallinTrouble: picto(
      'M2 16Q16 4 30 16 16 28 2 16Z',
      'M8 16h16M11 12.500h10M11 19.500h10M13.500 9.800h5M13.500 22.200h5',
      [0, 6, 32, 20],
    ),
    cercleRouge: picto(
      oeilA(0, 0, 1.6),
      'M16 8.700v-2M20 9.500l1-2M12 9.500l-1-2M8.700 13l-2-1M23.300 13l2-1M8.700 19l-2 1M23.300 19l2 1M12 22.500l-1 2M20 22.500l1 2M16 23.300v2',
      [0, 5, 32, 22],
    ),
    apresCataracte: {
      ...picto(
        [[oeilA(0, 0, 3.6)]],
        'M13.500 16h5M8 9.500q-3-3-5-1M24 22.500q3 3 5 1',
        [0, 5, 84, 22],
      ),
      mots: [[60, 20, 'opérée', 10]],
    },
    pupilleOuverte: picto(
      `M2 16c5-8 23-8 28 0-5 8-23 8-28 0Z${rond(16, 16, 5.8)}`,
      `${rond(16, 16, 4.6)}M29 3 19 14M29 3l2.500-2`,
      [0, 0, 34, 25],
    ),
    goutteSixMois: {
      ...picto([[foetus]], goutteDe(38, 9), [3, 3, 78, 26]),
      mots: [[63, 20, '6 mois', 9]],
    },
    secMalgreLarmes: picto(
      [[oeilA(0, 0)]],
      `M5 12l3 1.500M24 13.500l3-1.500M6 20.500l3-1.500M23 19l3 1.500${goutteDe(42, 8)}M35 6l14 18`,
      [0, 4, 51, 22],
    ),
    enfantFleur: picto([[marks.child]], fleur(40, 9), [4, 1, 44, 28]),
    sableSoir: picto(
      [[oeilA(0, 0)]],
      `M7 14h.1M10.500 20.500h.1M22 11.500h.1M25 17h.1M13 11h.1M20 21.500h.1${lune(41, 6)}`,
      [0, 5, 58, 22],
    ),
    paupiereOuverte: picto(
      rond(16, 16, 12.5),
      `${rond(21, 14, 3)}M21 14h.1M8 14q2.500 2 5 0M10 23q5-3 11 1.500`,
      [2, 2, 28, 28],
    ),
    boucheOeilSecs: picto(
      [[oeilA(0, 0)], [levres, 34, 1]],
      'M6 12l3 1.500M23 13.500l3-1.500M42 17v4M48 16v5M54 17v4',
      [0, 5, 64, 22],
    ),
    // ---------- Œil : l’ordonnance ----------
    tacheRouge: picto(
      oeilA(0, 0),
      'M4.500 15.500q2-4 5.500-3.500 1 3.500-.500 6.500-3 0-5-3ZM6.500 15h1.500M6 16.800h2',
      [0, 7, 32, 18],
    ),
    paupieresGonflees: picto(
      oeilA(0, 3),
      'M3 13q13-13 26 0M5 9.500q11-10 22 0M4 26q12 9 24 0',
      [0, 1, 32, 31],
    ),
    corneeLisse: picto(
      [[rond(16, 16, 12.5)]],
      'M9 12q2.500-4.500 7-5M8.500 15.500h.1M12 21l3 3 6-7',
      [2, 2, 28, 28],
    ),
    bebeOeil: picto([[marks.child]], goutteDe(36, 9), [4, 1, 40, 28]),
    bebeMou: picto([[marks.child]], 'M30 6h5l-5 6h5M38 2h4l-4 5h4', [4, 1, 42, 28]),
    prendImao: {
      ...picto(
        [['M3 16a6 6 0 0 1 6-6h12a6 6 0 0 1 0 12H9a6 6 0 0 1-6-6ZM15 10v12']],
        '',
        [1, 5, 70, 22],
      ),
      mots: [[51, 20, 'IMAO', 11]],
    },
    oeilPotassium: {
      ...picto([[oeilA(0, 0)]], '', [0, 5, 74, 22]),
      mots: [[54, 20, 'K⁺ 2,9', 11]],
    },
    enceinteOeil: picto([[foetus], [oeilA(33, 0)]], '', [3, 3, 64, 27]),
    dixParJour: {
      ...picto([[oeilA(0, 5)]], `${goutteDe(16, 0)}`, [0, 0, 74, 31]),
      mots: [[54, 22, '10/jour', 10]],
    },
    ...Object.fromEntries(
      [17, 26, 34].map((v) => [
        `pression${v}`,
        {
          ...picto(
            [['M3 24a14 14 0 1 1 28 0']],
            `M17 24L${(17 + 10.5 * Math.sin((v - 25) / 14)).toFixed(1)} ${(24 - 10.5 * Math.cos((v - 25) / 14)).toFixed(1)}`,
            [1, 7, 58, 20],
          ),
          mots: [[46, 23, `${v}`, 15]],
        },
      ]),
    ),
    // ---------- Chimiothérapie : l’ADN et ses briques ----------
    vessieSaigne: picto([[marks.bladder]], `${goutteDe(37, 3)}${goutteDe(45, 13)}`, [1, 1, 50, 31]),
    glioRayons: picto([[marks.brain], [marks.drug, 44, 2, 0.9]], rayons(42, 7), [1, 1, 74, 31]),
    vessieJour: {
      ...picto(
        [[marks.bladder]],
        `${rond(16, 19, 1.6)}M34 16h10m-3.500-3.500 3.500 3.500-3.500 3.500`,
        [1, 1, 70, 31],
      ),
      mots: [[57, 21, 'J1', 13]],
    },
    reinPerfusion: picto(
      [[perfusion()], [marks.kidney, 24, 0]],
      'M52 9q8-4 16 0M52 19q8-4 16 0M56 7.500l-1.500-4M64 7.500l1.500-4',
      [2, 0, 69, 32],
    ),
    oreilleSiffle: picto(
      [[marks.ear]],
      'M31 9q3-3 6 0t6 0 6 0M31 16q3-3 6 0t6 0 6 0M31 23q3-3 6 0t6 0 6 0',
      [3, 1, 48, 30],
    ),
    reinMagnesium: {
      ...picto([[marks.kidney]], baisse(66, 9), [1, 0, 72, 32]),
      mots: [[47, 21, 'Mg²⁺', 11]],
    },
    froidFourmis: picto(
      [[main5]],
      `${flocon(35, 10, 6)}M8 1.500h.1M12 1h.1M16 .500h.1M20 2h.1M3 12h.1M10 9h.1M14 8h.1M18 9h.1`,
      [0, -1, 44, 31],
    ),
    vomitJours: {
      ...picto([[marks.stomach]], 'M13 1V-5m-3 3L13-5l3 3', [1, -6, 70, 37]),
      mots: [[50, 19, 'J1, J2', 11]],
    },
    doigtsBlancs: picto(
      [[main5]],
      `${flocon(35, 20, 6)}M8.500 11h3M12 9h3M15.200 10h3M18.600 13h2`,
      [1, 1, 42, 30],
    ),
    poumonRaide: picto(
      [[marks.lungs]],
      'M36 26V6M36 6h12M36 26h12M42 9v3l-3 1.500 6 2.500-6 2.500 3 1.500v3',
      [3, 1, 48, 30],
    ),
    sansCotrim: picto([[marks.drug], [marks.microbe, 32, 0]], croix(26, 9, 13), [2, 1, 62, 30]),
    unJour: picto([[calendrier]], `${rond(13, 20.5, 3.5)}`, [1, 1, 30, 30]),
    vitaminesB: {
      ...picto([[rond(12, 16, 10)], [rond(36, 16, 10)]], '', [1, 5, 46, 22]),
      mots: [
        [12, 20, 'B9', 11],
        [36, 20, 'B12', 10],
      ],
    },
    mainsPieds: picto(
      [[main5], [pied, 28, 0]],
      'M8 20q4 3 9 0M8.500 24q4 2.500 8 0M37 23q6 2.500 14 0',
      [2, 1, 56, 30],
    ),
    tubeUracile: {
      ...picto([[tubeSang]], 'M9 14h9', [7, 2, 50, 28]),
      mots: [[39, 20, 'uracile', 9]],
    },
    coeurSpasme: picto([[perfusion()], [coeurPetit, 24, 2]], 'M41 4l-4 8h6l-4 8', [2, 0, 54, 32]),
    moelleMalade: picto(
      [[osLong]],
      `${rond(34, 8, 3)}${rond(41, 14, 2)}${rond(34, 20, 2.5)}${croix(29, 5, 20).replace(/^M/, 'M')}`,
      [7, 1, 46, 30],
    ),
    schizocytes: picto(
      [[marks.kidney, 34, 0]],
      'M3 11a6 6 0 0 1 12 0ZM17 20a5 5 0 0 1 9-3l-3 6ZM4 25l9-5 1 7ZM20 9l8-3-1 7Z',
      [2, 1, 65, 30],
    ),
    sangIrradie: picto(
      [[perfusion()]],
      `${rayons(37, 3)}${rayons(37, 3).replace('M', 'M')}`,
      [2, 0, 40, 32],
    ),
    tropCellules: picto(
      [[tubeSang]],
      `M11 8h.1M14 7h.1M12 11h.1M15 11h.1M11 14h.1M14 15h.1M12 18h.1M15 19h.1M12 22h.1M14 24h.1${monte(28, 23)}`,
      [7, 2, 27, 28],
    ),
    drepano: picto(
      [['M4 8q14-4 22 14-13-2-22-14ZM3 20q8 0 13 9-10 0-13-9Z']],
      `${rond(42, 15, 9.5)}${rond(42, 15, 3.5)}`,
      [1, 3, 52, 28],
    ),
    ulcereCheville: picto([[jambe]], rond(14, 24, 2.6), [6, 1, 22, 30]),
    // ---------- Chimiothérapie : la division ----------
    diarrheeTard: {
      ...picto([[intestin]], `${goutteDe(8, 27)}`, [1, 3, 70, 37]),
      mots: [[51, 21, 'J5', 14]],
    },
    gilbert: picto(
      [[foie, 0, 3], [oeilA(33, 0)]],
      'M38 14l3 .500M57 17l4-1M38 18.500l3-.500',
      [1, 3, 64, 27],
    ),
    sueursLarmes: picto(
      [[tete]],
      `M8 12q3-3 5 0M19 12q3-3 5 0M9.500 16v3M22.500 16v3${goutteDe(37, 1)}${goutteDe(44, 15)}`,
      [2, 1, 48, 29],
    ),
    colonPerfusion: picto([[perfusion()], [intestin, 24, 1]], rond(50, 11, 2.6), [2, 0, 54, 32]),
    petitesCellules: picto(
      [[marks.lungs]],
      [
        [37, 9],
        [41, 6],
        [41, 11],
        [45, 9],
        [37, 14],
        [45, 14],
        [41, 16],
        [49, 12],
        [49, 7],
      ]
        .map(([x, y]) => rond(x, y, 1.9))
        .join(''),
      [3, 1, 50, 29],
    ),
    testicule: {
      ...picto(
        [
          [
            'M10 3q-1 6-4 10-4 6 0 11 5 4 9-1 3-5 1-11Q14 8 14 3M22 3q0 5-2 9-2 6 1 11 4 5 9 1 4-5 0-11-3-4-4-10',
          ],
        ],
        rond(9.5, 19, 2.4),
        [2, 1, 74, 29],
      ),
      mots: [[55, 20, 'B E P', 12]],
    },
    leucemieTard: {
      ...picto(
        [[osLong]],
        `${rond(34, 8, 3.2)}${rond(41, 13, 3.2)}${rond(34, 18, 3.2)}${rond(42, 21, 3.2)}`,
        [7, 1, 74, 30],
      ),
      mots: [[63, 20, '2 ans', 11]],
    },
    coeurAnnees: {
      ...picto([[coeurPetit]], 'M4 14l24 7', [1, 5, 72, 24]),
      mots: [[52, 21, '10 ans', 11]],
    },
    fractionEjection: picto(
      [[coeurPetit]],
      'M36 26l12-20 12 20q-12 5-24 0ZM43 21q5-6 10 0-5 4-10 0Z',
      [1, 3, 62, 28],
    ),
    urinesRubis: {
      ...picto([[verre]], 'M7.500 13h15.500M9 17h13M9.500 21h11.500', [4, 2, 48, 27]),
      mots: [[40, 21, 'J1', 13]],
    },
    sousLaPeau: picto(
      [[marks.skin], [perfusion(34, 0)]],
      'M10 6q6-7 12 0ZM30 8q-6-3-10-1',
      [1, -1, 54, 33],
    ),
    doseVie: picto(
      [['M6 3v25h18V3M6 23h4M6 18h4M6 13h4']],
      'M2 8h26M13 26V12m-3.500 3.500L13 12l3.500 3.500',
      [0, 1, 30, 29],
    ),
    allergieMinutes: picto(
      [[tete], [horloge(46, 16, 10)]],
      'M8 12h.1M11 9h.1M9 17h.1M22 10h.1M24 14h.1M20 19h.1M12 14h.1M23 18h.1',
      [2, 2, 56, 28],
    ),
    premedication: picto(
      [[marks.drug, 0, 2, 0.9], [perfusion(46, 0)]],
      fleche(31, 16, 11),
      [1, 0, 66, 32],
    ),
    onglesJambes: picto(
      [[ongleEntier], [jambe, 28, 0]],
      'M8 9q7-9 14 0M51 14q3 4 0 8M36 14q-3 4 0 8',
      [6, 1, 48, 29],
    ),
    gantsChaussettes: picto(
      [[main5], [piedsNus, 28, 1]],
      'M4 24h18M4 27h18M36 18h7M49 18h7M36 22h7M49 22h7',
      [2, 1, 58, 30],
    ),
    intestinArrete: picto(
      [[intestin]],
      'M12 6.500v7M22 16.500v7M10 21l-6 8M4 21l6 8',
      [2, 3, 30, 28],
    ),
    dosInterdit: picto([[marks.spine], [marks.needle, 32, 0]], croix(38, 6, 20), [3, 1, 61, 30]),
    // ---------- Chimiothérapie : protéger ----------
    constipeTete: picto(
      [[marks.mind], [intestin, 32, 1]],
      'M14 0l-3 5h5l-3 5M64 11v10',
      [2, -1, 66, 33],
    ),
    enfantVomit: picto(
      [[marks.child], [marks.stomach, 32, 2]],
      'M45 2v-6m-3 3 3-3 3 3',
      [4, -5, 60, 38],
    ),
    troisClasses: {
      ...picto(
        [[rond(8, 16, 6)], [rond(27, 16, 6)]],
        `${rond(46, 16, 6)}M17.500 13v6M14.500 16h6M36.500 13v6M33.500 16h6`,
        [1, 8, 80, 16],
      ),
      mots: [[67, 21, 'J1', 12]],
    },
    vomitRetard: {
      ...picto([[marks.stomach]], 'M13 1V-5m-3 3L13-5l3 3', [1, -6, 74, 37]),
      mots: [[53, 19, '> 24 h', 11]],
    },
    risqueVingt: {
      ...picto([[marks.fever]], '', [3, 1, 76, 30]),
      mots: [[55, 21, '≥ 20 %', 12]],
    },
    osDouleur: picto([[osLong]], 'M35 3l-5 9h7l-5 9M44 9l-3 6h5l-3 6', [7, 0, 40, 32]),
    cellulesSouches: picto(
      [[osLong]],
      `${rond(38, 8, 3.5)}${rond(45, 16, 3.5)}${rond(38, 24, 3.5)}M23 16h8m-3.500-3.500 3.500 3.500-3.500 3.500`,
      [7, 1, 43, 30],
    ),
    burkitt: picto(
      [
        [
          [
            [8, 9],
            [16, 7],
            [12, 16],
            [20, 14],
            [8, 23],
            [17, 23],
            [24, 21],
          ]
            .map(([x, y]) => rond(x, y, 3.8))
            .join(''),
        ],
      ],
      'M36 25l4-15 4 15ZM43 25l7-11 1 11ZM33 25h20',
      [3, 2, 52, 27],
    ),
    sansG6pd: {
      ...picto([[rond(12, 16, 10)], [rond(12, 16, 3.5)]], croix(5, 9, 14), [1, 4, 66, 24]),
      mots: [[45, 21, 'G6PD', 12]],
    },
    vessieBouclier: picto(
      [[marks.bladder], [marks.shield, 38, 0]],
      'M39 16h-8m3.500-3.500L31 16l3.500 3.500',
      [1, 1, 66, 31],
    ),
    peauSixHeures: {
      ...picto([[marks.skin]], 'M10 6q6-7 12 0Z', [1, -1, 66, 29]),
      mots: [[49, 20, '< 6 h', 12]],
    },
    coeurBouclier: picto(
      [[coeurPetit], [marks.shield, 38, 0]],
      'M39 16h-8m3.500-3.500L31 16l3.500 3.500',
      [1, 1, 66, 30],
    ),
    apresMtx: {
      ...picto([[perfusion()]], fleche(24, 15, 10), [2, 0, 74, 32]),
      mots: [[56, 20, '24 h', 13]],
    },
    folfox: picto([[intestin]], `${rond(20, 10, 2.6)}${monte(40, 23)}`, [2, 3, 44, 24]),
    // ---------- Souffle et allergie : les bronches ----------
    dixBouffees: {
      ...picto([[spray()]], bouffee(26, 21), [0, 0, 82, 30]),
      mots: [[59, 22, '4 à 10', 13]],
    },
    flaconMois: {
      ...picto([[calendrier, 0, 0], [spray(35, 0)]], '', [2, 0, 80, 30]),
      mots: [
        [16, 24, '30 j', 8],
        [69, 19, '!', 18],
      ],
    },
    nebulPotassium: {
      ...picto([[masque]], baisse(66, 9), [3, 1, 70, 32]),
      mots: [[50, 20, 'K⁺', 13]],
    },
    tremblePouls: picto(
      [[main5], [coeurPetit, 32, 0]],
      'M1 7q-3 3 0 6M23 7q3 3 0 6M33 2l-2-2M64 2l2-2M48 5V1',
      [-2, 0, 70, 31],
    ),
    jamaisSeul: picto([[spray()], [marks.lungs, 27, 0]], 'M31 4l24 24M55 4 31 28', [0, 0, 60, 30]),
    renfortSpray: {
      ...picto([[brique(2, 18, 34)], [brique(2, 8, 34)]], 'M44 23V9m-4 4 4-4 4 4', [0, 6, 52, 22]),
      mots: [
        [19, 24.5, 'corticoïde', 6],
        [19, 14.5, '+ ?', 7],
      ],
    },
    fondSecours: picto(
      [[spray()], [calendrier, 28, 0]],
      'M69 2 61 16h7l-1 12 9-15h-7Z',
      [0, 0, 80, 30],
    ),
    nebulDeux: picto(
      [[masque]],
      `M33 12q3-3 6 0t6 0M33 18q3-3 6 0t6 0${fleche(50, 15, 9)}`,
      [3, 1, 58, 31],
    ),
    bpcoPoussees: picto(
      [[marks.lungs], [cigarette(30, 24)]],
      'M34 6l3 6 3-9 3 14 3-11',
      [3, 1, 50, 30],
    ),
    bpcoFond: picto(
      [[marks.lungs], [cigarette(30, 24)]],
      `${fumee(50, 21)}${fumee(46, 21)}M32 6h12v11H32ZM32 9.500h12`,
      [3, 1, 50, 30],
    ),
    boucheVessie: picto(
      [
        [levres, 0, 5],
        [marks.bladder, 32, 0],
      ],
      'M7 17v3M15 19v4M23 17v3M44 29h8M44 32h8',
      [1, 2, 60, 31],
    ),
    angleSpray: picto([[spray(0, 1)], [oeilA(30, 0, 4)]], 'M33 8 30 4M59 8l3-4', [0, 0, 64, 31]),
    rincerBouche: picto(
      [
        [levres, 0, 4],
        [verre, 34, 1],
      ],
      'M37 12q3-2 5.500 0t5.500 0 5.500 0M8 20q2 2 4 0t4 0 4 0',
      [1, 3, 58, 28],
    ),
    fondAsthme: picto(
      [[calendrier], [marks.lungs, 30, 0]],
      `${jours.join('')}M7 25h.1M10 25h.1M13 25h.1M16 25h.1M19 25h.1M22 25h.1`,
      [2, 1, 60, 30],
    ),
    pneumonieSpray: picto(
      [[marks.lungs]],
      `${rond(9.5, 19, 1.7)}${rond(12, 23, 1.4)}${rond(7, 23, 1.4)}M33 26V8q0-3 2.500-3T38 8v18M35.500 13v13`,
      [3, 1, 37, 29],
    ),
    comprimeSoir: picto(
      [['M3 16a6 6 0 0 1 6-6h12a6 6 0 0 1 0 12H9a6 6 0 0 1-6-6ZM15 10v12']],
      lune(38, 5),
      [1, 3, 48, 22],
    ),
    margeEtroite: picto(
      [[tubeSang], ['M30 5v22M52 5v22']],
      'M39 5v22M43 5v22M41 9v14',
      [7, 1, 48, 29],
    ),
    vomitConvulse: picto(
      [[marks.stomach], [marks.brain, 32, 0]],
      'M13 1V-4m-2.500 2.500L13-4l2.500 2.500M46 0l-3 6h5l-3 6',
      [1, -5, 62, 35],
    ),
    tauxMacrolide: {
      ...picto([[tubeSang]], monte(28, 24), [7, 2, 68, 28]),
      mots: [[55, 21, 'macrolide', 9]],
    },
    // ---------- Souffle et allergie : les patients de L’ordonnance ----------
    asthmeMigraine: picto(
      [[marks.lungs], [marks.mind, 34, 0]],
      'M58 3l-4 6h5l-4 6',
      [3, 1, 62, 30],
    ),
    nezInfarctus: picto([[nez], [coeurPetit, 32, 4]], 'M34 18h7l2-5 4 9 2-4h9', [4, 1, 60, 30]),
    foinProstate: picto(
      [[marks.bladder, 32, 0]],
      `${fleur(14, 12)}M44 29h8M44 32h8`,
      [2, 1, 58, 32],
    ),
    asthmeLune: picto([[marks.lungs]], lune(38, 5), [3, 1, 50, 29]),
    enfantRhume: {
      ...picto([[marks.child], [nez, 32, 0]], goutteDe(43, 25), [4, 1, 84, 32]),
      mots: [[74, 20, '8 ans', 11]],
    },
    plaquesSemaines: picto(
      [[marks.skin], [calendrier, 34, 0]],
      `${rond(8, 5.5, 2.5)}${rond(16, 5, 3)}${rond(24, 5.5, 2.5)}${jours.map((j) => j.replace(/^M([\d.]+)/, (_, x) => `M${+x + 34}`)).join('')}`,
      [2, 1, 62, 28],
    ),
    visageTension: picto(
      [[tete], [coeurPetit, 32, 2]],
      'M7 24q9 9 18 0-9-7-18 0ZM9 12q3-3 5 0M18 12q3-3 5 0M62 26V8m-4 4 4-4 4 4',
      [2, 2, 66, 30],
    ),
    enceinteAsthme: picto([[foetus], [marks.lungs, 34, 0]], '', [2, 1, 64, 29]),
    volantFleur: picto(
      [[`${rond(16, 16, 12.5)}${rond(16, 16, 3)}M4 14l9 1M28 14l-9 1M16 19v9.5`]],
      fleur(44, 9),
      [2, 2, 54, 28],
    ),
    asthmePolypes: picto(
      [[marks.lungs], [nez, 32, 0]],
      `${rond(43.5, 20, 2.2)}${rond(52.5, 20, 2.2)}${rond(44.5, 15.5, 1.5)}`,
      [3, 1, 58, 29],
    ),
    enfantTrois: {
      ...picto([[marks.child], [spray(32, 0)]], '', [4, 1, 78, 29]),
      mots: [[70, 20, '3 ans', 10]],
    },
    cortiCinq: picto(
      [[calendrier], [marks.lungs, 30, 0]],
      `${jours.slice(0, 5).join('')}M7 25h18`,
      [2, 1, 60, 30],
    ),
    // ---------- Souffle et allergie : l’allergie et le nez ----------
    volantDort: picto(
      [[`${rond(16, 16, 12.5)}${rond(16, 16, 3)}M4 14l9 1M28 14l-9 1M16 19v9.500`]],
      'M32 14h7l-7 9h7M41 5h5l-5 6h5',
      [2, 2, 46, 28],
    ),
    vessieAge: {
      ...picto([[marks.cane], [marks.bladder, 32, 0]], 'M44 29h8M44 32h8', [2, 2, 60, 31]),
      mots: [],
    },
    bebePause: {
      ...picto([[marks.child]], 'M32 10h7M42 10h3M48 10h1', [4, 1, 66, 28]),
      mots: [[51, 25, '< 2 ans', 9]],
    },
    quatreFois: {
      ...picto([[marks.skin]], `${rond(11, 6, 2.5)}${rond(20, 5, 3)}`, [2, 1, 72, 26]),
      mots: [[54, 22, 'x 4', 17]],
    },
    rhiniteLegere: picto([[nez], [marks.drug, 32, 0]], `${goutteDe(12, 24)}`, [4, 1, 58, 36]),
    testPeau: picto(
      [['M2 10q14-5 28 0 6 3 14 1v13q-8 2-14-1-14-5-28 0Z']],
      `${rond(10, 15, 1)}${rond(18, 14.5, 1)}${rond(26, 15.5, 1)}M10 6V1M18 5V0M26 6V1`,
      [1, -1, 45, 27],
    ),
    guepeTension: picto(
      [[guepe(13, 5)], ['M36 4h26v24H36Z']],
      'M40 10l6 3 5 5 7 6M58 19v5h-5',
      [1, 1, 63, 29],
    ),
    cuissePiqure: picto(
      [['M3 2q-3 16 5 30M29 2q2 16-5 30M8 25q8 3 16 0']],
      'M50 12H33M50 7v10M50 9h12v6H50M62 12h4M33 12l3-2M33 12l3 2',
      [0, 1, 68, 32],
    ),
    deuxStylos: picto(
      [[stylo(4, 0)], [stylo(17, 0)]],
      'M31 28V14q0-4 4-4h12q4 0 4 4v14ZM37 10V7h8v3M31 18h20',
      [2, 0, 52, 30],
    ),
    freinBeta: {
      ...picto([[stylo(2, 1)], [coeurPetit, 28, 1]], 'M15 15h9M24 11v8', [0, 0, 62, 32]),
      mots: [[44, 20, 'bêta', 7]],
    },
    nezRebond: picto(
      [[nez], [flaconNez(38, 1)]],
      'M10 20.500h5M18 20.500h5M33 8q-7-1-7 6m-2.500-2.500L26 14l2.500-2.500',
      [4, 0, 48, 30],
    ),
    rhumeAvc: picto([[nez], [marks.brain, 30, 0]], 'M49 3l-4 8h5l-3 8', [4, 1, 58, 28]),
    quinzeAns: {
      ...picto([[flaconNez(3, 1)]], 'M22 7l14 17M36 7 22 24', [1, 0, 76, 30]),
      mots: [[57, 21, '< 15 ans', 9]],
    },
    nezCalendrier: picto(
      [[nez], [calendrier, 32, 0]],
      jours.map((j) => j.replace(/^M([\d.]+)/, (_, x) => `M${+x + 32}`)).join('') +
        'M10 20.500h5M18 20.500h5',
      [4, 1, 60, 28],
    ),
    polypes: picto(
      [[nez]],
      `${rond(11.5, 20, 2.2)}${rond(20.5, 20, 2.2)}${rond(12.5, 15.5, 1.5)}M30 9q5 4 5 9m-2.500-2.500L35 18l2.500-2.500`,
      [4, 1, 36, 26],
    ),
    aileNez: picto([[nez]], 'M34 6 22 18M22 18h5M22 18v-5M16 9v12', [4, 1, 32, 26]),
    asthmeNonControle: picto(
      [[marks.lungs]],
      'M33 8q3-3 6 0t6 0M33 14q3-3 6 0t6 0M33 20q3-3 6 0t6 0M9 13l14 14M23 13 9 27',
      [3, 1, 44, 29],
    ),
    troisAns: {
      ...picto([[calendrier]], fleche(34, 17, 8), [1, 1, 80, 28]),
      mots: [[62, 22, '3 ans', 12]],
    },
    premierePrise: {
      ...picto([[levres, 0, 6]], 'M10 14h11v3H10Z', [1, 3, 82, 26]),
      mots: [[58, 23, '30 min', 11]],
    },
    guepeProtege: picto([[marks.shield, 30, 0]], guepe(13, 5), [1, 1, 58, 29]),
    // ---------- Souffle et allergie : les cibles précises ----------
    poidsIge: {
      ...picto([['M4 28h24l-3-15H7ZM11 13a5 5 0 1 1 10 0'], [ig(48, 13, 1.3)]], '', [2, 1, 64, 29]),
      mots: [[16, 24, 'kg', 9]],
    },
    urticaireResiste: {
      ...picto(
        [[marks.skin]],
        `${rond(8, 5.5, 2.5)}${rond(16, 5, 3)}${rond(24, 5.5, 2.5)}M38 8l14 17M52 8 38 25`,
        [2, 1, 80, 27],
      ),
      mots: [[68, 21, 'H1', 13]],
    },
    eosinoSang: picto([[eosino(13, 16)], [tubeSang, 26, 0]], monte(54, 24), [2, 2, 58, 27]),
    eosinoMort: {
      ...picto([[eosino(13, 16)]], 'M4 7l18 18M22 7 4 25', [2, 3, 66, 26]),
      mots: [[48, 22, '1 jour', 11]],
    },
    vascularite: picto(
      [['M2 12q14-7 30 0M2 22q14-7 30 0'], [marks.lungs, 34, 0]],
      `${rond(9, 14.5, 1.3)}${rond(17, 13.5, 1.3)}${rond(25, 14.5, 1.3)}M12 8 10 4M20 8l2-4`,
      [0, 2, 65, 28],
    ),
    sansEosino: {
      ...picto([[marks.lungs], [eosino(46, 16)]], 'M35 27 57 5', [3, 1, 56, 29]),
    },
    eczemaAsthme: picto(
      [[marks.lungs]],
      'M36 9q3-3 6 0t6 0 6 0M36 15h.1M40 14h.1M45 16h.1M50 14h.1M54 16h.1M36 21q3-3 6 0t6 0 6 0M38 26h.1M44 25h.1M50 26h.1',
      [3, 1, 54, 29],
    ),
    yeuxBiotherapie: picto(
      [[oeilA()], [oeilA(33)]],
      'M5 15l3 .500M24 17l4-1M38 15l3 .500M57 17l4-1M8 6l2 3M16 4v3M24 6l-2 3M41 6l2 3M49 4v3M57 6l-2 3',
      [0, 2, 66, 24],
    ),
    visageIec: {
      ...picto([[tete]], 'M7 24q9 9 18 0-9-7-18 0ZM9 12q3-3 5 0M18 12q3-3 5 0', [2, 2, 58, 29]),
      mots: [[46, 21, 'IEC', 12]],
    },
    piqureSixHeures: {
      ...picto(
        [
          [marks.needle, 0, 0, 0.9],
          [marks.needle, 48, 0, 0.9],
        ],
        'M29 17h16m-3.500-3.500L45 17l-3.500 3.500',
        [2, 1, 72, 28],
      ),
      mots: [[36, 11, '6 h', 9]],
    },
    enceinteGonfle: picto(
      [[foetus], [levres, 34, 2]],
      'M37 8q12-9 24 0M37 26q12 8 24 0',
      [3, 2, 62, 28],
    ),
    previentCrises: picto(
      [[calendrier], [marks.shield, 30, 0]],
      `${jours.join('')}`,
      [2, 1, 58, 29],
    ),
    sueurSalee: {
      ...picto([[marks.child]], `${goutteDe(34, 3)}${goutteDe(42, 11)}`, [4, 1, 72, 28]),
      mots: [[61, 20, 'NaCl', 10]],
    },
    mutation: {
      ...picto(
        'M4 3q0 6 6 13t6 13M16 3q0 6-6 13T4 29M5.500 7h9M5.500 25h9M7 11h6M7 21h6',
        'M10 14.500h.1',
        [2, 1, 72, 30],
      ),
      mots: [[48, 21, 'F508del', 11]],
    },
    foieTrois: picto(
      [
        [foie, 0, 4],
        [calendrier, 34, 0],
      ],
      'M41 19l4 4 8-7',
      [1, 2, 64, 28],
    ),
    // ---------- Souffle et allergie : la toux et le mucus ----------
    douzeAns: {
      ...picto([[marks.child]], 'M32 10h7M42 10h3M48 10h1', [4, 1, 72, 28]),
      mots: [[55, 25, '< 12 ans', 9]],
    },
    serotonineToux: {
      ...picto([[marks.fever, -8, 0]], '', [2, 1, 72, 28]),
      mots: [
        [48, 13, 'anti‑', 9],
        [48, 23, 'dépresseur', 9],
      ],
    },
    constipe: picto(
      [[intestin]],
      `${rond(12, 10, 1.8)}${rond(18, 10, 1.8)}${rond(24, 10, 1.8)}M45 11h-4a5 5 0 0 0 0 10h4M43 16h9M50 11h4a5 5 0 0 1 0 10h-4`,
      [2, 2, 58, 26],
    ),
    secheEnfant: {
      ...picto([[marks.child], [levres, 32, 0]], 'M40 14v4M47 15v5M54 14v4', [4, 1, 60, 36]),
      mots: [[47, 33, '< 2 ans', 9]],
    },
    touxGrasse: picto([[marks.mind]], `${goutteDe(-6, 14)}${goutteDe(-14, 19)}`, [-19, 3, 48, 31]),
    nourrissonMucus: picto(
      [[marks.lungs]],
      'M5 21q3-2.500 5 0t4 0M18 21q2-2.500 4 0t5 0M34 26v-7q0-3 3-3t3 3v7ZM35.500 16v-3h3v3',
      [3, 1, 40, 29],
    ),
    ulcereMucus: picto(
      [[marks.stomach]],
      'M14 21q2.500-4 5 0-2.500 4-5 0ZM16.500 14v3M22 16l-2 3M11 17l2 2',
      [1, 1, 30, 29],
    ),
    foieParacetamol: picto(
      [
        [foie, 0, 4],
        [poche, 32, 0],
      ],
      `${goutteDe(26, 4)}`,
      [1, 1, 54, 28],
    ),
    nebulMuco: picto(
      [[masque], [calendrier, 34, 0]],
      jours.map((j) => j.replace(/^M([\d.]+)/, (_, x) => `M${+x + 34}`)).join(''),
      [3, 1, 62, 31],
    ),
  };
})();
