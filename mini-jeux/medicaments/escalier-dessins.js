'use strict';

// Les dessins de « L’escalier » : les marches et leurs briques, les signes du patient, la cascade des anticorps.
const MARCHES_DESSIN = (() => {
  const { chemin, rond, cadre, texte } = SOUFFLE;
  const GAUCHE = 104;
  // La hauteur du dessin suit celle de la place : des marches plus hautes sur un écran d’ordinateur.
  let haut = 432,
    SOL = 420;
  function ajuster(largeur, hauteur) {
    haut = Math.round(Math.max(216, Math.min(580, (660 * hauteur) / largeur || 432)));
    SOL = haut - 12;
    return `0 0 660 ${haut}`;
  }
  // La taille de la personne : elle rapetisse un peu quand la place manque en hauteur.
  const taille = (n) => (n > 3 ? 1.04 : 1.18) * Math.max(0.52, Math.min(1, haut / 420));
  // La marche i (de 1 à n) : son bord gauche, sa largeur, sa hauteur.
  const marche = (n, i) => {
    const l = (660 - GAUCHE) / n,
      h = Math.min(n > 3 ? 74 : 92, (SOL - 24 - 162 * taille(n)) / n);
    return { x: GAUCHE + (i - 1) * l, l, y: SOL - 14 - i * h };
  };
  // Où se tiennent les pieds : sur la marche i, ou au pied de l’escalier (0).
  function pieds(n, i) {
    if (!i) return [50, SOL];
    const { x, l, y } = marche(n, i);
    return [x + l / 2, y];
  }
  const COULEURS = {
    cort: ['#4a2a14', '#ff9d57'],
    longue: ['#12304f', '#69b7ff'],
    cholin: ['#33214f', '#c9a2ff'],
    courte: ['#2a3b4d', '#d7ecff'],
  };
  const NOMS = {
    cort: ['Corticoïde', 'Corticoïde ×2'],
    longue: ['Bêta‑2 longue'],
    cholin: ['Anticholin.'],
    courte: ['Bêta‑2 courte'],
  };
  // Les briques d’un traitement, empilées sous les pieds ; une double dose est une brique deux fois plus haute.
  function briques(n, i, t) {
    const { x, l, y } = marche(n, i),
      e = Math.min(116, l - 12),
      gauche = x + (l - e) / 2;
    const petit = haut < 390;
    let bas = y + (petit ? 27 : 34),
      r = '';
    for (const k of ['courte', 'cholin', 'longue', 'cort']) {
      if (!t[k]) continue;
      const h = (t[k] > 1 ? 36 : 25) * (petit ? 0.55 : 1),
        [fond, trait] = COULEURS[k];
      r +=
        `<g class="brique ${k}">` +
        cadre(gauche, bas, e, h, 6, fond, trait, 2.5) +
        texte(x + l / 2, bas + h / 2 + 5.5, NOMS[k][t[k] - 1] ?? NOMS[k][0], n > 3 ? 13.5 : 15) +
        '</g>';
      bas += h + 4;
    }
    return r;
  }
  // n marches ; ici : celle du patient ; etats : { 3: 'guide' | 'juste' | 'faux' } ; t : ce qui est posé.
  function escalier({ n, ici, etats = {}, t, ouvert }) {
    let r = chemin(`M0 ${SOL}H${GAUCHE}`, 'none', '#5fbfae', 2);
    for (let i = 1; i <= n; i++) {
      const { x, l, y } = marche(n, i),
        etat = etats[i] ?? '';
      r +=
        `<g class="marche ${etat} ${i === ici ? 'ici' : ''} ${ouvert ? 'ouverte' : ''}" data-marche="${i}">` +
        `<path class="face" d="M${x} ${SOL + 20}V${y}H${660 + 6}V${SOL + 20}Z"/>` +
        `<path class="bord" d="M${x} ${SOL}V${y}H${x + l}"/>` +
        texte(x + 16, y + 26, i, 21, '#fff') +
        (etat === 'juste' || etat === 'faux'
          ? `<path class="signe" d="${etat === 'juste' ? `M${x + l - 34} ${y + 19}l7 8 13-16` : `M${x + l - 33} ${y + 12}l15 15m0-15l-15 15`}"/>`
          : '') +
        `<rect class="touche" x="${x}" y="0" width="${l}" height="${SOL + 12}"/></g>`;
    }
    return r + (t && ici ? briques(n, ici, t) : '');
  }

  // Les petits dessins des signes, dans un carré de 28.
  const trait = (d, l = 2.6) =>
    chemin(d, 'none', '#fff', l, 'stroke-linecap="round" stroke-linejoin="round"');
  const SIGNES = {
    gene:
      rond(14, 14, 6, '#ffd166') +
      trait(
        'M14 2v3M14 23v3M2 14h3M23 14h3M5.500 5.500l2 2M20.500 20.500l2 2M22.500 5.500l-2 2M7.500 20.500l-2 2',
        2.2,
      ),
    reveils: chemin('M18 3A11 11 0 1 0 25 18 9 9 0 0 1 18 3Z', '#ffe08a'),
    secours: `<g transform="translate(17 14) scale(.58)">${SOUFFLE.spray()}</g>`,
    vems: trait('M4 4v20h21') + trait('M5 23q4-17 10-10t9 9', 2.4),
    plat:
      trait('M3 24h22') + rond(12, 7, 3, '#fff') + trait('M12 11v7l-3 5m3-5l4 5m-4-10l5 3', 2.2),
    cote: trait('M3 24L25 13v11z', 2.2) + rond(12, 5, 3, '#fff') + trait('M12 9v7m0-5l5 2', 2.2),
    poussees: trait('M3 15h5l3-9 5 17 3-8h6'),
    eosino:
      rond(14, 14, 10, '#ffb454', '#7a3f10', 2) +
      rond(10, 11, 3.2, '#7a3f10') +
      rond(18, 16, 3.2, '#7a3f10'),
    hopital: trait('M4 24V6M4 19h21v5M8 14h16v5'),
    pneumonies: trait('M14 3v9M14 9q-3 0-4 4-5 2-5 11 8 1 8-6M14 9q3 0 4 4 5 2 5 11-8 1-8-6', 2.3),
    mois: cadre(4, 6, 20, 18, 3, 'none', '#fff', 2.4) + trait('M4 12h20M9 3v5M19 3v5', 2.4),
    prise: `<g transform="translate(17 14) scale(.58)">${SOUFFLE.spray('#ff9d57')}</g>`,
    geste:
      `<g transform="translate(20 15) scale(.5)">${SOUFFLE.spray('#ff9d57')}</g>` +
      trait('M3 9h5M2 14h5M3 19h5', 2.2),
    tabac:
      cadre(3, 15, 17, 5, 1.5, '#fff') +
      cadre(20, 15, 5, 5, 1.5, '#ff9d57') +
      trait('M22 11q-3-3 0-5t0-4', 2),
    autre: `<g transform="rotate(-38 14 14)">${cadre(3, 9, 22, 10, 5, '#fff')}${cadre(14, 9, 11, 10, 5, '#ff7d8c')}</g>`,
    ventre: rond(12, 6, 3.4, '#fff') + trait('M11 11v13m0-12q8 2 6 7t-6 3', 2.4),
    traitement: `<g transform="translate(17 14) scale(.58)">${SOUFFLE.spray('#c9a2ff')}</g>`,
  };
  const signe = (k) => `<svg viewBox="0 0 28 28" aria-hidden="true">${SIGNES[k]}</svg>`;

  // ---------- La cascade ----------
  // Les cinq endroits où un anticorps agit ; etats : { il5: 'guide' | 'juste' | 'faux' }.
  const LIEUX = {
    tslp: [280, 108, 52, 'TSLP'],
    ril4: [126, 236, 0],
    il5: [386, 216, 46, 'IL‑5'],
    ril5: [430, 270, 0],
    ige: [92, 338, 42, 'IgE'],
  };
  const Y = (x, y, k, couleur, l = 6) =>
    `<g transform="translate(${x} ${y}) scale(${k})">${chemin('M0 20V2L-13-14M0 2L13-14M-20-8l8-12M20-8l-8-12', 'none', couleur, l, 'stroke-linecap="round"')}</g>`;
  function cascade({ etats = {}, pose, eteints = [] }) {
    const eteint = (k) => (eteints.includes(k) ? 'class="eteint"' : ''),
      fleche = (a, b, c, d, k) => {
        const t = Math.atan2(d - b, c - a),
          p = (s) => `${c - 13 * Math.cos(t + s)} ${d - 13 * Math.sin(t + s)}`;
        return `<path ${eteint(k)} d="M${a} ${b}L${c} ${d}M${p(0.5)}L${c} ${d}L${p(-0.5)}" fill="none" stroke="#7fb9ae" stroke-width="3.500"/>`;
      };
    let r = '';
    for (let i = 0; i < 8; i++)
      r +=
        cadre(22 + i * 65, 8, 59, 44, 9, '#c77f86', '#f3c0c0', 2) +
        rond(51 + i * 65, 32, 7, '#7c3f49');
    r += texte(505, 82, 'la bronche', 20, '#e9c3c3', 'end', 600);
    r += fleche(280, 56, 280, 146, 'tslp');
    r += rond(280, 182, 33, '#3f8f83', '#bff5ea', 3) + texte(280, 189, 'Th2', 21);
    r +=
      fleche(247, 190, 172, 222, 'ril4') +
      `<g ${eteint('ril4')}>${texte(222, 192, 'IL‑4', 20, '#bfe9e0', 'end')}</g>`;
    r += fleche(313, 190, 424, 246, 'il5');
    // Le lymphocyte B, l’IgE, le mastocyte.
    r += `<g ${eteint('b')}>${rond(140, 266, 32, '#4a72b8', '#c4d8ff', 3)}${texte(140, 273, 'B', 21)}</g>`;
    r += fleche(118, 294, 70, 372, 'ige');
    r += `<g ${eteint('mast')}>${rond(54, 398, 29, '#8b5aa8', '#e9cdff', 3)}`;
    for (const [a, b] of [
      [-12, -8],
      [2, -14],
      [12, -2],
      [-4, 4],
      [8, 12],
      [-14, 10],
    ])
      r += rond(54 + a, 398 + b, 4.5, '#f3dcff');
    r += `${texte(92, 420, 'mastocyte', 20, '#e9cdff', 'start', 600)}</g>`;
    // L’éosinophile.
    r += `<g ${eteint('eos')}>${rond(462, 316, 50, '#d07a2c', '#ffd9a8', 3.5)}`;
    for (let i = 0; i < 20; i++) {
      const t = i * 2.4,
        q = 9 + i * 1.8;
      r += rond(
        (462 + Math.cos(t) * q).toFixed(1),
        (316 + Math.sin(t) * q).toFixed(1),
        4,
        '#ffb454',
      );
    }
    r += rond(447, 312, 13, '#6b2f58') + rond(477, 320, 13, '#6b2f58');
    r += `${texte(462, 392, 'éosinophile', 20, '#ffd9a8', 'middle', 600)}</g>`;
    for (const [id, [x, y, l, nom]] of Object.entries(LIEUX)) {
      const etat = etats[id] ?? '';
      r += `<g class="lieu ${etat}" data-lieu="${id}" tabindex="-1">`;
      if (nom)
        r += `<rect class="pastille" x="${x - l / 2 - 8}" y="${y - 18}" width="${l + 16}" height="36" rx="18"/>${texte(x, y + 7, nom, 20)}`;
      else {
        // Un récepteur : posé sur la cellule, avec son nom à côté.
        const gauche = id === 'ril4';
        r +=
          `<circle class="pastille" cx="${x}" cy="${y}" r="22"/>` +
          Y(x, y - 1, 0.62, '#ffe08a', 7) +
          texte(
            gauche ? 98 : 458,
            gauche ? 232 : 254,
            'récepteur',
            19,
            '#ffe9b0',
            gauche ? 'end' : 'start',
            700,
          ) +
          texte(
            gauche ? 98 : 548,
            gauche ? 254 : 276,
            gauche ? 'IL‑4' : 'IL‑5',
            19,
            '#ffe9b0',
            'end',
            700,
          );
      }
      if (etat === 'juste' || etat === 'faux') {
        const a = x + (nom ? l / 2 + 8 : 18),
          b = y - 18;
        r +=
          rond(a, b, 12, etat === 'juste' ? '#5fdc9a' : '#ff7d8c') +
          `<path d="${etat === 'juste' ? `M${a - 5} ${b}l4 5 7-9` : `M${a - 4} ${b - 4}l8 8m0-8l-8 8`}" fill="none" stroke="#06140c" stroke-width="3.500"/>`;
      }
      r += `<rect class="touche" x="${x - 42}" y="${y - 32}" width="84" height="64"/></g>`;
    }
    if (pose) {
      const [x, y, l] = LIEUX[pose];
      r += `<g class="anticorps">${l ? Y(x - l / 2 - 26, y - 10, 1.05, '#8ff0dc', 6) : Y(x + (pose === 'ril5' ? 8 : 0), y - 40, 1.05, '#8ff0dc', 6)}</g>`;
    }
    return r;
  }
  return { ajuster, taille, COULEURS, LIEUX, pieds, escalier, signe, cascade };
})();
