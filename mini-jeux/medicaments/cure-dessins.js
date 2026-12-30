'use strict';

// Les dessins de « La cure » : le corps et ses organes, les examens, la potence, la roue des 21 jours, le téléphone.
// Chaque fonction rend du SVG ; aucune ne décide d’une réponse (cure.js).
const CURE_DESSIN = (() => {
  const { chemin, rond, cadre, texte } = SOUFFLE;
  const trait = (d, l = 3, c = '#fff', plus = '') =>
    chemin(d, 'none', c, l, `stroke-linecap="round" stroke-linejoin="round" ${plus}`);
  const place = (x, y, k, d) => `<g transform="translate(${x} ${y}) scale(${k})">${d}</g>`;
  const PALE = '#dcefc6',
    GRIS = '#a9bd96',
    VIF = '#c3ec8b',
    VERT = '#5fdc9a',
    ROUGE = '#ff7d8c',
    GUIDE = '#8fd0ff',
    ENCRE = '#0d150c';

  // ---------- Le corps, dans un cadre de 220 sur 300 ----------
  const ORGANES = {
    oreilles: {
      nom: 'Oreilles',
      points: [
        [-31, -132],
        [31, -132],
      ],
      d: (c, t) => rond(-31, -132, 8, c, t, 2) + rond(31, -132, 8, c, t, 2),
    },
    poumons: {
      nom: 'Poumons',
      points: [
        [-25, -52],
        [27, -56],
      ],
      d: (c, t) =>
        chemin('M-7-74Q-36-80-41-18-24-8-7-22Z', c, t, 2) +
        chemin('M10-74Q36-80 42-18 28-8 21-14 25-34 10-44Z', c, t, 2),
    },
    coeur: {
      nom: 'Cœur',
      points: [[6, -26]],
      d: (c, t) => chemin('M6-8C-15-24-9-46 4-37 17-47 27-28 6-8Z', c, t, 2),
    },
    foie: {
      nom: 'Foie',
      points: [[-16, 7]],
      d: (c, t) => chemin('M-41-7Q0-13 22 3-4 26-38 23-43 9-41-7Z', c, t, 2),
    },
    reins: {
      nom: 'Reins',
      points: [
        [-24, 46],
        [24, 46],
      ],
      d: (c, t) =>
        chemin('M-22 30q-16 2-14 18t14 16q9-2 5-15 3-15-5-19Z', c, t, 2) +
        chemin('M22 30q16 2 14 18T22 64q-9-2-5-15-3-15 5-19Z', c, t, 2),
    },
    vessie: { nom: 'Vessie', points: [[0, 90]], d: (c, t) => rond(0, 90, 13, c, t, 2) },
    nerfs: {
      nom: 'Nerfs',
      points: [
        [-62, 30],
        [62, 30],
        [-62, 70],
        [62, 70],
      ],
      d: (c, t) =>
        trait('M-57-46Q-62 16-62 74M57-46Q62 16 62 74', 9, t === 'none' ? c : t) +
        trait('M-57-46Q-62 16-62 74M57-46Q62 16 62 74', 5, c) +
        trait('M-62 74l-7 14M-62 74v17M-62 74l6 15M62 74l7 14M62 74v17M62 74l-6 15', 3.5, c),
    },
  };
  const ORIGINE = [110, 172];
  // « etats » : { organe: 'guide' | 'peutetre' | 'vu' | 'juste' | 'faux' } ; « nomme » : celui dont on montre le nom.
  function corps({ etats = {}, nomme } = {}) {
    const peau = '#33452a',
      bord = '#8fb56a';
    let r =
      chemin(
        'M-54-72Q-30-90-14-94V-110H14V-94Q30-90 54-72 68-56 70 0L76 94H50L47-20 45 40Q50 80 50 122H7L0 104-7 122H-50Q-50 80-45 40L-47-20-50 94H-76L-70 0Q-68-56-54-72Z',
        peau,
        bord,
        3,
      ) + rond(0, -132, 29, peau, bord, 3);
    const teintes = {
      guide: [GUIDE, '#fff'],
      peutetre: ['#5b7547', GUIDE],
      vu: [VIF, '#fff'],
      juste: [VERT, '#fff'],
      faux: [ROUGE, '#fff'],
    };
    for (const [k, o] of Object.entries(ORGANES)) {
      const [fond, contour] = teintes[etats[k]] ?? ['#5b7547', 'none'];
      r += `<g data-etat="${etats[k] ?? ''}">${o.d(fond, contour)}</g>`;
    }
    const e = etats[nomme],
      o = ORGANES[nomme];
    if (o) {
      const y = Math.max(-104, o.points[0][1] - 24),
        l = o.nom.length * 11 + 26;
      r +=
        cadre(-l / 2, y - 24, l, 30, 15, { juste: VERT, faux: ROUGE }[e] ?? '#f2f9e8') +
        texte(0, y - 3, o.nom, 19, ENCRE, 'middle', 800);
    }
    return place(ORIGINE[0], ORIGINE[1], 1, r);
  }
  // L’organe le plus proche du doigt : même tout petit sur un téléphone, on ne tombe jamais à côté.
  function lireOrgane(x, y) {
    let mieux = [Infinity];
    for (const [k, o] of Object.entries(ORGANES))
      for (const [a, b] of o.points) {
        const d = Math.hypot(ORIGINE[0] + a - x, ORIGINE[1] + b - y);
        if (d < mieux[0]) mieux = [d, k];
      }
    return mieux[1];
  }

  // ---------- La formule du médicament ----------
  function formule(nom, x, y, l, h, couleur = ENCRE) {
    const f = formules[nom];
    if (!f) return '';
    const s = Math.min(26, l / (f.l + 1.9), h / (f.h + 1.6)),
      n = (v) => (v * s).toFixed(1);
    return place(
      x,
      y,
      1,
      trait(
        f.t.map(([a, b, c, d]) => `M${n(a)} ${n(b)}L${n(c)} ${n(d)}`).join(''),
        Math.max(1.3, s * 0.08),
        couleur,
      ) +
        f.a
          .map(([a, b, symbole, hydrogenes, cote]) => {
            const t = (dx, dy, m, ancre) =>
              `<text x="${(a * s + dx).toFixed(1)}" y="${(b * s + dy + s * 0.18).toFixed(1)}" font-size="${(s * 0.5).toFixed(1)}" text-anchor="${ancre}" font-weight="700" fill="${couleur}">${m}</text>`;
            const bord = symbole.length * s * 0.18;
            return (
              t(0, 0, symbole, 'middle') +
              (hydrogenes
                ? t(
                    [bord, -bord, 0, 0][cote],
                    [0, 0, -0.44, 0.44][cote] * s,
                    hydrogenes,
                    ['start', 'end', 'middle', 'middle'][cote],
                  )
                : '')
            );
          })
          .join(''),
    );
  }

  // Une poche, pendue en x,y ; « plein » de 0 à 1.
  const poche = (x, y, couleur, dedans, { l = 116, h = 150, plein = 0.82 } = {}) =>
    trait(`M${x} ${y - 22}V${y}`, 5, '#dfe7d5') +
    cadre(x - l / 2, y, l, h, 18, '#eef6e2', 'none', 0, 'opacity=".18"') +
    cadre(
      x - l / 2 + 5,
      y + 5 + (h - 10) * (1 - plein),
      l - 10,
      (h - 10) * plein,
      13,
      couleur,
      'none',
      0,
      'opacity=".92"',
    ) +
    cadre(x - l / 2, y, l, h, 18, 'none', '#dfe7d5', 3) +
    dedans;
  // Avant l’examen : le médicament seul, avec sa formule.
  const sac = (nom) =>
    poche(200, 26, VIF, formule(nom, 200, 132, 270, 150), { l: 300, h: 196, plein: 0.9 });

  // ---------- Les examens, dans un cadre de 400 sur 240 ----------
  const nombre = (v) => String(v).replace('.', ',');
  const grand = (x, y, t, c = '#fff', taille = 54) => texte(x, y, t, taille, c, 'middle', 800);
  const petit = (x, y, t, taille = 25) => texte(x, y, t, taille, GRIS, 'middle', 600);
  function audiogramme(x, y, sourd) {
    // De gauche à droite, du grave à l’aigu ; vers le bas, ce qu’on n’entend plus.
    let r = cadre(x, y, 160, 128, 10, '#070d06', '#5a7d38', 2);
    for (let i = 1; i < 4; i++)
      r += trait(`M${x + i * 40} ${y + 8}v112M${x + 8} ${y + i * 32}h144`, 1.2, '#2f4423');
    return (
      r +
      trait(
        sourd
          ? `M${x + 14} ${y + 28}L${x + 50} ${y + 30} ${x + 84} ${y + 42} ${x + 116} ${y + 84} ${x + 146} ${y + 108}`
          : `M${x + 14} ${y + 28}L${x + 50} ${y + 26} ${x + 84} ${y + 30} ${x + 116} ${y + 28} ${x + 146} ${y + 32}`,
        5,
        sourd ? '#ffb454' : VIF,
      ) +
      texte(x + 12, y + 154, 'grave', 21, GRIS, 'start', 600) +
      texte(x + 150, y + 154, 'aigu', 21, GRIS, 'end', 600)
    );
  }
  function alveoles(raide) {
    let r = rond(118, 104, 92, '#070d06', '#5a7d38', 2);
    for (let i = 0; i < 8; i++)
      for (let j = 0; j < 8; j++) {
        const x = 42 + i * 22 + (j % 2) * 11,
          y = 28 + j * 22;
        if ((x - 118) ** 2 + (y - 104) ** 2 < 6500)
          r += rond(x, y, 9.5, 'none', '#d9b0a5', raide && y > 90 ? 7 : 1.8);
      }
    return r;
  }
  const MAIN = (peau) =>
    chemin(
      'M58 150V118L30 86Q20 72 34 68T56 76L66 90V28Q66 14 78 14T90 28V74 14Q90 2 102 2T114 14V74 20Q114 8 126 8T138 20V78 38Q138 28 149 28T160 38V108Q160 132 144 150Z',
      peau,
      '#8d5a3c',
      4,
      'stroke-linejoin="round"',
    );
  const REIN = 'M38 0Q-12 14-14 72T34 142Q66 142 62 104 46 74 62 44 66 2 38 0Z';
  const EXAMENS = {
    coeur({ fevg, recu }) {
      const faible = fevg < 50,
        g = faible ? 1.32 : 1;
      return (
        chemin(
          'M130 8L36 172Q130 206 224 172Z',
          '#14210f',
          '#4c6b33',
          2,
          'stroke-linejoin="round"',
        ) +
        place(
          128,
          100,
          g * 0.92,
          chemin(
            'M-14-50Q-46-4-24 48 2 72 26 46 48-6 18-50 0-64-14-50Z',
            '#070d06',
            '#a9c98b',
            faible ? 5 : 9,
          ) + trait('M2-56Q6-2-2 58', 6, '#a9c98b'),
        ) +
        petit(312, 56, 'FEVG') +
        grand(312, 108, `${fevg} %`, '#fff', 52) +
        petit(200, 230, `Déjà reçu : ${recu} mg/m²`, 26)
      );
    },
    reins({ clairance, sourd, med }) {
      const deux = med === 'cisplatine';
      return (
        place(deux ? 26 : 74, 24, 1, chemin(REIN, '#8a4a3a', '#d98a70', 5)) +
        grand(deux ? 150 : 268, 96, clairance) +
        petit(deux ? 150 : 268, 130, 'mL/min') +
        (deux ? audiogramme(222, 24, sourd) : '') +
        petit(deux ? 86 : 200, 214, 'Clairance', 26)
      );
    },
    poumons({ dlco }) {
      return (
        place(0, 0, 1, alveoles(dlco < 60)) +
        petit(308, 60, 'Diffusion') +
        petit(308, 88, 'du CO') +
        grand(308, 146, `${dlco} %`, '#fff', 50)
      );
    },
    foie(x) {
      if (x.med === 'irinotecan')
        return (
          place(
            48,
            26,
            1,
            chemin(
              'M0 34Q30-12 118-4 168 2 164 34 156 72 104 82 78 116 34 112 0 94 0 34Z',
              '#8a4a3a',
              '#d98a70',
              5,
            ),
          ) +
          petit(300, 66, 'Enzyme') +
          grand(300, 104, 'UGT1A1', '#fff', 34) +
          petit(200, 208, x.gilbert ? 'lente : maladie de Gilbert' : 'normale', 27)
        );
      const attente = x.uracile === null;
      return (
        trait('M62 26H122', 9, '#dfe7d5') +
        chemin('M70 28V168a22 22 0 0 0 44 0V28', '#eef6e233', '#dfe7d5', 5) +
        chemin('M74 92V168a18 18 0 0 0 36 0V92Z', '#b8344a') +
        petit(262, 60, 'Uracilémie', 28) +
        (attente
          ? place(
              262,
              122,
              1,
              trait('M-26-40H26M-26 40H26', 7, '#ffd166') +
                chemin(
                  'M-20-38V-26L-4 0-20 26V38H20V26L4 0 20-26V-38Z',
                  'none',
                  '#ffd166',
                  4,
                  'stroke-linejoin="round"',
                ) +
                chemin('M-14-22H14L0-2ZM-16 34L0 16 16 34Z', '#ffd166'),
            ) + petit(262, 206, 'pas encore reçue', 27)
          : grand(262, 124, x.uracile, '#fff', 60) + petit(262, 160, 'ng/mL', 26))
      );
    },
    nerfs({ nerfs }, sansMot) {
      let r = place(112, 22, 1.16, MAIN('#e2ab86'));
      if (nerfs)
        for (const [x, y] of [
          [188, 26],
          [218, 10],
          [252, 14],
          [282, 40],
          [126, 100],
        ].slice(0, nerfs === 2 ? 5 : 3))
          r += trait(`M${x + 22} ${y - 2}l-9 11 13 3-9 12`, 5, '#ffd166');
      if (sansMot) return r;
      return (
        r +
        petit(
          200,
          230,
          ['aucun fourmillement', 'fourmille encore, sans gêne', 'ne boutonne plus sa chemise'][
            nerfs ?? 0
          ],
          27,
        )
      );
    },
    vessie({ sang }) {
      return (
        chemin('M150 28H250V166Q250 188 228 188H172Q150 188 150 166Z', '#eef6e222', '#dfe7d5', 5) +
        chemin(
          'M155 84Q178 76 200 84T245 84V164Q245 183 226 183H174Q155 183 155 164Z',
          sang ? '#c2313f' : '#f2d878',
        ) +
        trait('M138 28H262', 9, '#dfe7d5') +
        trait('M150 112h18M150 140h18', 3, '#dfe7d5') +
        petit(200, 228, sang ? 'du sang dans les urines' : 'urines claires', 27)
      );
    },
  };
  const examen = (x) =>
    (EXAMENS[CURE.MEDICAMENTS[x.med].organes[0]] ?? (() => sac(CURE.MEDICAMENTS[x.med].nom)))(x);

  // ---------- Un visage, dans un cadre de 120 centré sur 0,0 ----------
  function visage(qui, { rouge, sueur, mal, bien, froid } = {}) {
    const p = qui.peau ?? '#e2ab86';
    let r =
      (qui.long
        ? chemin('M-49 0Q-56-62 0-62 56-62 49 0L55 52Q34 60 0 58-34 60-55 52Z', qui.cheveux)
        : '') +
      rond(0, 0, 46, p) +
      (rouge ? rond(0, 0, 46, '#ff4f5e', 'none', 0, 'opacity=".38"') : '') +
      chemin(
        qui.long
          ? 'M-46-4Q-50-58 0-58 50-58 46-4 34-30 0-30-34-30-46-4Z'
          : 'M-46-2Q-50-54 0-54 50-54 46-2 34-28 0-28-34-28-46-2Z',
        qui.cheveux ?? '#3b2a24',
      ) +
      rond(-15, -1, 4.6, '#1b2033') +
      rond(15, -1, 4.6, '#1b2033');
    r += bien
      ? trait('M-13 20Q0 32 13 20', 4.4, '#8d4a3a')
      : trait(mal ? 'M-13 28Q0 17 13 28' : 'M-12 23H12', 4.4, '#8d4a3a');
    if (sueur)
      for (const [x, y] of [
        [-42, -24],
        [44, -18],
        [-30, 12],
        [30, 14],
        [-38, 34],
      ])
        r += chemin(`M${x} ${y}q9 11 0 15-9-4 0-15Z`, '#8fd6ff', '#1c4a66', 1);
    if (froid)
      r += place(
        74,
        8,
        1,
        chemin('M-16-26H18L12 30H-10Z', '#bfe3f588', '#dff4ff', 3) +
          cadre(-8, -8, 12, 12, 2, '#fff', '#8fd6ff', 1.5) +
          cadre(2, 6, 11, 11, 2, '#fff', '#8fd6ff', 1.5),
      );
    return r;
  }

  // ---------- La potence, dans un cadre de 640 sur 440 ----------
  const FLACONS = {
    eau: ['#9fd8ff', 'Eau salée'],
    vomi: ['#ffcf8a', 'Nausées'],
    mesna: ['#e3c4ff', 'Mesna'],
    cortih1: ['#ffb3a0', 'Corticoïde'],
  };
  const DEUXIEME = {
    eau: '2 à 3 litres',
    vomi: 'sétron et co',
    mesna: 'vessie',
    cortih1: 'et anti‑H1',
  };
  // « avec » : ce qui est déjà pendu ; « places » : combien de crochets en tout.
  function potence(x, { avec = [], places = 0, lieu, arrete, visage: v = {}, brule, remede } = {}) {
    const m = CURE.MEDICAMENTS[x.med],
      n = places + 1,
      xs = Array.from({ length: n }, (_, i) => 320 + (i - (n - 1) / 2) * (n > 3 ? 150 : 180)),
      milieu = Math.floor((n - 1) / 2),
      autres = xs.filter((_, i) => i !== milieu),
      cx = xs[milieu],
      sang = arrete ? '#6b7a5c' : VIF;
    let r = trait('M24 18H616', 9, '#8a9a78');
    // Les tuyaux d’abord : ils se rejoignent au-dessus du patient.
    autres.forEach((a, i) => {
      if (avec[i])
        r += trait(
          `M${a} 190V214Q${a} 246 ${a + (cx - a) * 0.4} 252L${cx} 268`,
          5,
          FLACONS[avec[i]][0],
        );
    });
    if (!lieu || lieu === 'attente')
      r +=
        trait(`M${cx} 190V${lieu ? 250 : 300}`, 7, '#dfe7d5') +
        trait(`M${cx} 190V${lieu ? 250 : 300}`, 3.5, sang);
    r += poche(
      cx,
      40,
      VIF,
      formule(m.nom, cx, 122, 104, 100) +
        (n < 4 && !formules[m.nom] ? texte(cx, 126, m.nom, 16, ENCRE) : ''),
      { l: 128, plein: 0.9 },
    );
    autres.forEach((a, i) => {
      const k = avec[i];
      r += k
        ? poche(
            a,
            40,
            FLACONS[k][0],
            texte(a, 116, FLACONS[k][1], 19, ENCRE, 'middle', 800) +
              texte(a, 140, DEUXIEME[k], 16, ENCRE, 'middle', 600),
          )
        : trait(`M${a} 18V38q0 12 11 12t11-11`, 5, '#dfe7d5') +
          cadre(a - 54, 62, 108, 124, 16, 'none', '#dfe7d555', 2.5, 'stroke-dasharray="8 9"');
    });
    if (arrete) r += rond(cx, 262, 19, '#ff7d8c', '#fff', 3) + cadre(cx - 9, 258, 18, 8, 2, '#fff');
    else if (!lieu || lieu === 'attente')
      r += rond(cx, 262, 15, '#1c2a14', VIF, 4) + rond(cx, 262, 5, VIF);
    if (brule) {
      // L’avant-bras : l’anthracycline est passée à côté de la veine.
      r +=
        trait('M90 372H420', 74, '#e2ab86') +
        trait('M420 372l52-22M420 372l62-4M420 372l56 18M402 390l26 30', 19, '#e2ab86') +
        trait('M100 366Q210 356 380 370', 4, '#6b8fc9') +
        (brule === 'gueri'
          ? trait('M296 372q24-14 48 0', 4, '#c98a72')
          : `<ellipse cx="322" cy="372" rx="70" ry="33" fill="#e23b4e" opacity=".72"/><ellipse cx="322" cy="370" rx="40" ry="19" fill="#8d1b32" opacity=".7"/>`) +
        trait(`M${cx} 300V350L${cx + 16} 366`, 5, '#dfe7d5');
      return r + (remede ? etiquette(cx, 298, remede, 28) : '');
    }
    if (lieu) return r + silhouette(x, lieu, cx);
    r += place(cx, 370, 1.05, visage(x.qui, v));
    return r + (remede ? etiquette(cx, 258, remede, 24) : '');
  }
  // À droite du tuyau, le remède ajouté : « decale » pixels après lui.
  const etiquette = (x, y, t, decale) => {
    const l = t.length * 10.6 + 28,
      c = x + decale + l / 2;
    return (
      cadre(c - l / 2, y - 21, l, 42, 21, '#143524', VERT, 3) +
      texte(c, y + 7, t, 19, '#c9f7dc', 'middle', 800)
    );
  };
  // Le patient assis de profil, et le tuyau jusqu’à l’endroit choisi.
  function silhouette(x, lieu, cx) {
    const p = '#33452a',
      b = '#8fb56a',
      but = { veine: [cx - 86, 402], dos: [cx + 44, 372], vessie: [cx - 14, 414] }[lieu];
    let r =
      rond(cx, 312, 25, p, b, 3) +
      chemin(
        `M${cx - 26} 430Q${cx - 34} 344 ${cx} 338 ${cx + 38} 340 ${cx + 38} 430Z`,
        p,
        b,
        3,
        'stroke-linejoin="round"',
      ) +
      trait(`M${cx - 12} 362Q${cx - 44} 392 ${cx - 92} 404`, 19, b) +
      trait(`M${cx - 12} 362Q${cx - 44} 392 ${cx - 92} 404`, 14, p) +
      trait(`M${cx + 30} 344Q${cx + 40} 380 ${cx + 26} 428`, 4, GRIS, 'stroke-dasharray="7 6"') +
      rond(cx - 14, 414, 11, '#5b7547');
    if (but)
      r +=
        trait(
          lieu === 'dos'
            ? `M${cx} 190V214Q${cx + 160} 240 ${cx + 130} 340L${but[0]} ${but[1]}`
            : lieu === 'vessie'
              ? `M${cx} 190V214Q${cx - 170} 250 ${cx - 150} 436H${cx - 60}L${but[0]} ${but[1]}`
              : `M${cx} 190V214Q${cx - 130} 250 ${but[0]} ${but[1]}`,
          6,
          VIF,
        ) + rond(but[0], but[1], 9, VIF, '#fff', 3);
    return r;
  }

  // ---------- La roue des 21 jours, dans un cadre de 480 ----------
  const angle = (j) => ((-90 + ((j - 1) * 360) / 21) * Math.PI) / 180,
    point = (j, r) => [240 + Math.cos(angle(j)) * r, 240 + Math.sin(angle(j)) * r],
    rayon = (v) => 46 + Math.min(v, 4) * 28;
  // « courbe » : montrer les neutrophiles ; « jour » : le jour de l’appel.
  function roue({ etats = {}, courbe, jour, creux = 0.2, lente, valeur }) {
    let r =
      rond(240, 240, 178, ENCRE, '#5a7d38', 1.5) +
      rond(240, 240, rayon(0.5), '#4a1f2b', ROUGE, 2.5, 'stroke-dasharray="7 7"');
    if (courbe) {
      let d = '';
      for (let j = 1; j <= 22; j += 0.25) {
        const [x, y] = point(j, rayon(CURE.neutrophiles(j, creux, lente)));
        d += `${j === 1 ? 'M' : 'L'}${x.toFixed(1)} ${y.toFixed(1)}`;
      }
      r += chemin(d + 'Z', '#c3ec8b22', VIF, 5);
    }
    for (const j of CURE.JOURS) {
      const [x, y] = point(j, 207),
        e = etats[j] ?? '',
        ici = j === jour;
      r +=
        `<g class="cran ${e} ${ici ? 'plein' : ''} ${j === 1 ? 'cure' : ''}"><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${ici ? 29 : 26}"/>` +
        texte(x.toFixed(1), (y + 8).toFixed(1), j, 22) +
        '</g>';
    }
    // Le jour de la perfusion.
    const [x, y] = point(1, 160);
    r += place(x, y, 1.3, chemin('M0-14Q12 2 0 10-12 2 0-14Z', VIF));
    if (valeur !== undefined)
      r +=
        texte(240, 250, nombre(valeur), 46, valeur < 0.5 ? ROUGE : '#fff', 'middle', 800) +
        texte(240, 276, 'G/L', 22, PALE, 'middle', 600);
    else if (courbe)
      r +=
        texte(240, 226, 'moins de', 19, '#ffc9cd', 'middle', 600) +
        texte(240, 258, '0,5', 32, ROUGE, 'middle', 800);
    return r;
  }
  const lireJour = (x, y) =>
    CURE.JOURS.reduce((a, j) => {
      const d = (q) => Math.hypot(point(q, 207)[0] - x, point(q, 207)[1] - y);
      return d(j) < d(a) ? j : a;
    });

  // ---------- Le téléphone, dans un cadre de 240 sur 210 ----------
  const telephone = (x, v = {}) =>
    cadre(46, 4, 148, 202, 24, '#0b1009', '#dfe7d5', 4.5) +
    cadre(98, 15, 44, 7, 3.5, '#3a4a2c') +
    texte(120, 54, `Jour ${x.jour}`, 26, '#ffd166', 'middle', 800) +
    place(120, 130, 1.06, visage(x.qui, v));

  // ---------- Ce qui arrive plus tard, dans un cadre de 400 sur 240 ----------
  const QUI = { cheveux: '#6b4a34', haut: '#4b7f57' };
  const tete = (o, plus = '') => place(200, 126, 1.72, visage(QUI, o) + plus);
  const fleches = (x, y, c, bas) =>
    trait(
      bas
        ? `M${x} ${y - 24}V${y + 24}m-14-14 14 14 14-14`
        : `M${x} ${y + 24}V${y - 24}m-14 14 14-14 14 14`,
      7,
      c,
    );
  // Une goutte de sang étalée : des globules rouges, et quelques blancs.
  function lame(blancs) {
    let r = cadre(30, 12, 340, 216, 16, '#f4e3d6', '#dfe7d5', 4);
    for (let i = 0; i < 9; i++)
      for (let j = 0; j < 6; j++) {
        const x = 56 + i * 36 + (j % 2) * 16,
          y = 36 + j * 34 + ((i * 7) % 5);
        if (x < 352 && !blancs.some(([a, b, q]) => Math.hypot(a - x, b - y) < q + 13))
          r += rond(x, y, 12, '#e08a86') + rond(x, y, 5, '#eeb0ab');
      }
    return r;
  }
  const blaste = ([x, y, q]) =>
    rond(x, y, q, '#c9b6e8', '#8d74b8', 2) +
    rond(x + 2, y, q * 0.8, '#6b4fa0') +
    rond(x - q * 0.2, y - q * 0.2, q * 0.17, '#c9b6e8');
  const SUITES = {
    allergie: () =>
      tete(
        { rouge: true, mal: true },
        [
          [-28, 12],
          [26, 16],
          [-20, -20],
          [22, -18],
          [0, 40],
        ]
          .map(([x, y]) => rond(x, y, 6, '#e23b4e', 'none', 0, 'opacity=".8"'))
          .join(''),
      ) +
      trait('M52 92q26-16 52 0t52 0M44 132q22-14 44 0t44 0', 6, '#8fd6ff', 'opacity=".55"') +
      fleches(340, 120, ROUGE, true),
    cholinergique: () => tete({ sueur: true, mal: true }),
    gorge: () =>
      tete({ froid: true, mal: true }, trait('M-14 56q14 9 28 0M-14 64q14 9 28 0', 4, ROUGE)),
    vomitTot: () => bassine(),
    vomitTard: () =>
      bassine() +
      place(338, 56, 2.1, chemin('M5-12A13 13 0 1 0 12 7 10 10 0 1 1 5-12Z', '#ffe08a')),
    lyse: () =>
      [
        [92, 74, 0],
        [70, 160, 1],
        [160, 128, 2],
      ]
        .map(([x, y, k]) =>
          place(
            x,
            y,
            1 + k * 0.12,
            chemin(
              'M-34-6L-20-30-6-20 8-38 18-18 36-16 26 2 36 22 12 20 0 38-10 20-34 22-24 6Z',
              '#c9b6e8',
              '#8d74b8',
              3,
            ) + rond(0, 0, 12, '#6b4fa0'),
          ),
        )
        .join('') +
      texte(268, 90, 'K⁺', 44, '#fff', 'middle', 800) +
      fleches(326, 74, ROUGE) +
      texte(268, 184, 'Ca²⁺', 44, '#fff', 'middle', 800) +
      fleches(336, 168, '#8fd6ff', true),
    rein: () =>
      place(60, 42, 1.1, chemin(REIN, '#8a4a3a', '#d98a70', 5)) +
      trait('M176 36V196H368', 5, '#dfe7d5') +
      trait('M188 180Q258 176 288 130T352 48', 8, ROUGE) +
      petit(276, 226, 'créatinine', 25),
    mucite: () =>
      chemin(
        'M60 116Q120 34 176 62 200 74 224 62 280 34 340 116 280 210 200 210T60 116Z',
        '#d8606c',
        '#f0a0a6',
        5,
      ) +
      chemin('M96 116Q200 70 304 116 262 176 200 176T96 116Z', '#5a1420') +
      chemin('M128 146Q200 104 272 146 240 176 200 176T128 146Z', '#e88a92') +
      [
        [160, 146, 11],
        [204, 134, 9],
        [240, 148, 12],
        [118, 88, 10],
        [270, 80, 11],
        [206, 194, 10],
      ]
        .map(([x, y, q]) => rond(x, y, q, '#fff3c9', '#e23b4e', 5))
        .join(''),
    neutro: () =>
      lame([]) + trait('M150 120a50 50 0 1 0 100 0 50 50 0 1 0-100 0M166 156L234 84', 9, ROUGE),
    diarrhee: () =>
      chemin('M110 22H188V96H110Z', '#dfe7f5', '#8fa3c0', 4) +
      chemin('M96 96H292Q292 166 232 182V216H146V178Q100 160 96 96Z', '#f3f6fc', '#8fa3c0', 5) +
      cadre(86, 86, 216, 20, 10, '#c4d0e4') +
      [
        [332, 60],
        [356, 104],
        [326, 142],
      ]
        .map(([x, y]) => place(x, y, 2, chemin('M0-10q9 11 0 15-9-4 0-15Z', '#b98a4e')))
        .join(''),
    cheveux: () =>
      place(
        150,
        126,
        1.6,
        rond(0, 0, 46, '#e2ab86') +
          chemin('M-46-6Q-46-40-24-46-30-26-46-6ZM46-6Q46-34 30-42 34-22 46-6Z', QUI.cheveux) +
          trait('M-8-46l-3-10M6-46l2-9M-16-42l-6-8', 2.6, QUI.cheveux) +
          rond(-15, -1, 4.6, '#1b2033') +
          rond(15, -1, 4.6, '#1b2033') +
          trait('M-12 23H12', 4.4, '#8d4a3a'),
      ) +
      trait(
        'M268 60q18 26 0 52t6 50M300 44q22 30 4 60t8 56M332 66q16 24 2 48t6 44M282 190q36 12 74-4',
        6,
        '#a87b56',
      ),
    mains: () =>
      place(
        44,
        22,
        1.2,
        MAIN('#e2ab86') +
          chemin(
            'M60 112Q60 82 100 84T146 104Q146 140 112 144T60 112Z',
            '#e23b4e',
            'none',
            0,
            'opacity=".72"',
          ),
      ) +
      place(
        262,
        18,
        1,
        chemin(
          'M20 60Q14 10 50 8T86 64Q86 100 78 124T84 176Q76 204 52 204T24 176Q34 140 26 112T20 60Z',
          '#e2ab86',
          '#8d5a3c',
          4,
        ) +
          rond(51, 48, 25, '#e23b4e', 'none', 0, 'opacity=".72"') +
          rond(54, 172, 21, '#e23b4e', 'none', 0, 'opacity=".72"'),
      ),
    nerfs: () => EXAMENS.nerfs({ nerfs: 2 }, true),
    poumon: () => place(82, 14, 1.02, alveoles(true)),
    coeur: () =>
      place(
        170,
        128,
        2.5,
        chemin(
          'M0 44C-58 10-52-34-22-34-8-34 0-22 0-16 2-24 10-34 24-34 54-34 56 10 0 44Z',
          '#8d2f3d',
          '#ff8d98',
          2.4,
        ) +
          chemin(
            'M0 24C-30 4-28-18-12-18-4-18 0-12 0-9 1-13 5-18 13-18 29-18 30 4 0 24Z',
            'none',
            '#ffd9d4',
            1.8,
            'stroke-dasharray="4 4"',
          ),
      ) + trait('M312 128h22l6-12 8 26 8-22 5 8h20', 5, '#ffd166'),
    leucemie: () => {
      const l = [
        [96, 72, 25],
        [176, 60, 23],
        [252, 84, 26],
        [318, 60, 22],
        [120, 158, 26],
        [204, 150, 25],
        [290, 166, 26],
      ];
      return lame(l) + l.map(blaste).join('');
    },
  };
  function bassine() {
    return (
      place(
        200,
        84,
        1.45,
        visage(QUI, { mal: true }) +
          rond(0, 0, 46, '#7fae4a', 'none', 0, 'opacity=".3"') +
          chemin('M-8 22H8Q14 44 10 68H-12Q-14 44-8 22Z', '#b9cf6a'),
      ) + chemin('M118 176H282L262 226H138Z', '#8fb0d8', '#dfe7f5', 5, 'stroke-linejoin="round"')
    );
  }
  const suite = (k) => SUITES[k]();

  // ---------- Les signes, dans un carré de 28 ----------
  const S = (d, l = 2.4, c = '#fff') => trait(d, l, c);
  const SIGNES = {
    age: rond(14, 8, 5, 'none', '#fff', 2.4) + S('M5 25q0-10 9-10t9 10'),
    neutro:
      rond(14, 14, 11, '#e8def8') +
      rond(9.5, 11, 3.6, '#6b4fa0') +
      rond(16, 9, 3.6, '#6b4fa0') +
      rond(17, 17, 3.6, '#6b4fa0'),
    plaquettes:
      rond(7, 9, 3, '#ffd166') +
      rond(17, 6, 2.6, '#ffd166') +
      rond(22, 14, 3, '#ffd166') +
      rond(12, 17, 3.2, '#ffd166') +
      rond(20, 23, 2.6, '#ffd166') +
      rond(6, 23, 2.4, '#ffd166'),
    temp: S('M11 5a3 3 0 0 1 6 0v11a5.500 5.500 0 1 1-6 0Z') + rond(14, 20, 3, '#ff6b75'),
    tension: S('M4 20a11 11 0 1 1 20 0M14 18l5-7', 2.6),
    oxygene: chemin('M14 3Q23 14 21 19a7.500 7.500 0 0 1-14 0Q5 14 14 3Z', '#7fd6ff'),
    perfusion: S('M9 3h10v11H9ZM14 14v5M14 19q0 5 8 5'),
    ruban: S('M9 25L18 9q2-6-4-6t-4 6l9 16', 3, '#ffb3dd'),
    comprime: `<g transform="rotate(-38 14 14)">${cadre(3, 9, 22, 10, 5, '#fff')}${cadre(14, 9, 11, 10, 5, '#ff7d8c')}</g>`,
    oeufs:
      rond(10, 14, 6.5, 'none', '#ffb3dd', 2.4) +
      rond(10, 14, 2, '#ffb3dd') +
      S('M17 17q3-5 5 0t4-2', 2),
    alerte: S('M14 4L25 24H3ZM14 11v6M14 20.500v.2', 2.6, '#ffd166'),
    coeur: chemin('M14 24Q3 16 4 9 6 3 11 5 13 6 14 9 15 6 17 5 22 3 24 9 25 16 14 24Z', '#ff6b75'),
    souffle: S('M3 9h13q5 0 5-3.500T17 3M3 14h18q5 0 5 4t-4 4M3 19h9'),
    oreille: S('M8 12a7 7 0 0 1 14 0q0 5-4 7t-3 5-6 1M12 12a3 3 0 0 1 6 0'),
    rein: chemin('M15 3Q5 6 5 14t9 11q7 0 6-6-3-5 0-9 1-7-5-7Z', '#d98a70'),
    main: S('M9 25v-6l-5-6q1-3 5 0V6q2-3 4 0V4q2-3 4 0v2q2-2 4 1v10q0 5-3 8'),
    goutte: chemin('M14 3Q23 14 21 19a7.500 7.500 0 0 1-14 0Q5 14 14 3Z', '#ff6b75'),
    bouche: chemin('M3 13Q9 6 14 9 19 6 25 13 19 22 14 22T3 13Z', '#d8606c') + S('M6 13H22', 2),
    maison: S('M4 14L14 5l10 9M7 12v12h14V12M12 24v-7h4v7'),
    sang: S('M10 3h8M11 3v18a3 3 0 0 0 6 0V3') + cadre(12, 12, 4, 10, 2, '#ff6b75'),
    ventre: S('M8 3Q4 14 8 25M20 3Q24 14 20 25M10 12l3 3-3 3M18 12l-3 3 3 3', 2.3),
    cheveux: S('M7 20Q4 4 14 4t7 16M11 9v7M14 8v9M17 9v7'),
    oui: S('M5 15l6 6L23 7', 3.6, VERT),
    peau:
      rond(8, 9, 4, '#ff6b75') +
      rond(19, 8, 3.2, '#ff6b75') +
      rond(14, 18, 4.6, '#ff6b75') +
      rond(23, 20, 2.6, '#ff6b75'),
    froid: S(
      'M14 3v22M4.500 8.500l19 11M23.500 8.500l-19 11M11 5l3 3 3-3M11 23l3-3 3 3',
      2,
      '#8fd6ff',
    ),
    risque: S('M4 24V4M4 24h20') + S('M8 20v-5M14 20V11M20 20V6', 3.4, '#ffd166'),
  };
  const signe = (k) => `<svg viewBox="0 0 28 28" aria-hidden="true">${SIGNES[k]}</svg>`;

  return {
    corps,
    lireOrgane,
    ORGANES,
    sac,
    examen,
    visage,
    potence,
    roue,
    lireJour,
    telephone,
    suite,
    signe,
  };
})();
