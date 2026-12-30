'use strict';

// Les dessins communs à « L’escalier » et à « La crise » : la bronche en coupe, la personne, les inhalateurs.
// Chaque fonction rend du SVG ; rien ici ne décide d’une réponse.
const SOUFFLE = (() => {
  const chemin = (d, fond = 'none', trait = 'none', l = 0, plus = '') =>
    `<path d="${d}" fill="${fond}" stroke="${trait}" stroke-width="${l}" ${plus}/>`;
  const rond = (x, y, r, fond, trait = 'none', l = 0, plus = '') =>
    `<circle cx="${x}" cy="${y}" r="${r}" fill="${fond}" stroke="${trait}" stroke-width="${l}" ${plus}/>`;
  const cadre = (x, y, l, h, r, fond, trait = 'none', e = 0, plus = '') =>
    `<rect x="${x}" y="${y}" width="${l}" height="${h}" rx="${r}" fill="${fond}" stroke="${trait}" stroke-width="${e}" ${plus}/>`;
  const texte = (x, y, t, taille = 16, couleur = '#fff', ancre = 'middle', gras = 700) =>
    `<text x="${x}" y="${y}" font-size="${taille}" fill="${couleur}" text-anchor="${ancre}" font-weight="${gras}">${t}</text>`;

  // Une bronche coupée en travers, dans un cadre de 220 : le muscle, la muqueuse, le passage de l’air.
  // muscle : à quel point il serre ; gonfle : à quel point la muqueuse est gonflée (0 à 1).
  function bronche({ muscle, gonfle, mucus = 0 }) {
    const n = 48,
      festons = (r, a) => {
        let d = '';
        for (let i = 0; i <= n; i++) {
          const t = (i / n) * Math.PI * 2,
            q = r + a * Math.cos(t * 8);
          d += `${i ? 'L' : 'M'}${(Math.cos(t) * q).toFixed(1)} ${(Math.sin(t) * q).toFixed(1)}`;
        }
        return d + 'Z';
      },
      dehors = 96 - 8 * muscle,
      epais = 9 + 13 * muscle,
      dedans = dehors - epais,
      air = airDe({ muscle, gonfle, mucus });
    let r =
      rond(0, 0, dehors + 8, '#0b1f22', '#2f7d72', 2) +
      rond(0, 0, dehors, '#c2495c') +
      rond(0, 0, dehors - epais / 2, 'none', '#f08a97', 2.5, 'stroke-dasharray="16 6"') +
      chemin(festons(dedans, 2 + 5 * muscle), gonfle > 0.5 ? '#ff9aa0' : '#f3b9b4') +
      chemin(festons(air, Math.min(air * 0.24, 1 + 5 * muscle)), '#0a1626', '#ffd9d4', 2.5);
    // Les cellules de l’inflammation, dans la muqueuse.
    if (gonfle > 0.35)
      for (let i = 0; i < Math.round(11 * gonfle); i++) {
        const t = i * 0.571 + 0.3,
          q = (dedans + air) / 2;
        r += rond(
          (Math.cos(t) * q).toFixed(1),
          (Math.sin(t) * q).toFixed(1),
          5,
          '#ffb454',
          '#7a3f10',
          1.5,
        );
      }
    if (mucus)
      r += chemin(
        `M${-air * 0.86} ${air * 0.3}Q0 ${-air * 0.05} ${air * 0.86} ${air * 0.3}Q0 ${air * 1.35} ${-air * 0.86} ${air * 0.3}Z`,
        '#e6d67a',
        'none',
        0,
        `opacity="${0.5 + mucus * 0.4}"`,
      );
    return r;
  }
  // Le rayon laissé à l’air : de 60 (libre) à 11 (presque fermé).
  function airDe({ muscle, gonfle }) {
    return Math.max(11, 96 - 8 * muscle - (9 + 13 * muscle) - 10 - 19 * muscle - 34 * gonfle);
  }

  // Une personne debout, les pieds en 0,0 ; 156 de haut.
  const GENS = [
    { long: 1, haut: '#a45c86', cheveux: '#5a3324' },
    { haut: '#4b7f57', cheveux: '#2a2022', peau: '#a8714d' },
    { haut: '#3f7f9c', cheveux: '#3b2a24' },
    { long: 1, haut: '#b0763f', cheveux: '#1f1a1c', peau: '#8d5a3c' },
    { haut: '#7466b0', cheveux: '#8a5a2b', peau: '#eebd9c' },
    { long: 1, haut: '#3e8f83', cheveux: '#c98e4a', peau: '#f0c3a4' },
  ];
  const AGES = [
    { haut: '#5d6b8c', cheveux: '#b9bfcc', peau: '#d9a583' },
    { long: 1, haut: '#86597a', cheveux: '#c9ccd6', peau: '#e8bb9b' },
    { haut: '#6b7d53', cheveux: '#8d9099', peau: '#9a6443' },
  ];
  function personne(o = {}) {
    const p = o.peau ?? '#e2ab86',
      h = o.haut ?? '#3f7f9c';
    let r =
      chemin('M-15 0V-46H-2V0M2 0V-46H15V0', '#26324f') +
      cadre(-21, -4, 19, 8, 4, '#101828') +
      cadre(2, -4, 19, 8, 4, '#101828') +
      chemin('M-24-44V-86Q-24-100-10-102H10Q24-100 24-86V-44Q0-38-24-44Z', h) +
      (o.enceinte ? rond(5, -64, 21, h, '#ffffff55', 2) : '') +
      (o.bras ??
        chemin('M-24-88Q-34-68-30-48M24-88Q34-68 30-48', 'none', h, 11) +
          rond(-30, -45, 6.5, p) +
          rond(30, -45, 6.5, p)) +
      cadre(-6, -112, 12, 14, 4, p) +
      rond(0, -130, 22, p);
    if (o.plaques)
      for (const [x, y, t] of [
        [-12, -124, 5],
        [10, -121, 4],
        [12, -137, 3.5],
        [-10, -78, 5.5],
        [8, -66, 6],
        [12, -90, 4.5],
        [-14, -58, 4],
      ])
        r += rond(x, y, t, '#ff6b75', 'none', 0, 'opacity=".9"');
    r +=
      chemin(
        o.long
          ? 'M-23-126Q-26-156 0-156Q26-156 23-126L25-104Q18-108 18-132Q0-142-18-132Q-18-108-25-104Z'
          : 'M-22-130Q-24-155 0-155Q24-155 22-130Q16-143 0-143Q-16-143-22-130Z',
        o.cheveux ?? '#3b2a24',
      ) +
      (o.dort
        ? chemin('M-12-131q4 3 8 0M4-131q4 3 8 0', 'none', '#1b2033', 2.2)
        : rond(-8, -130, 2.6, '#1b2033') + rond(8, -130, 2.6, '#1b2033'));
    if (o.levres)
      r +=
        `<ellipse cx="0" cy="-117" rx="${8 + 3 * o.levres}" ry="${3 + 3 * o.levres}" fill="#d8606c"/>` +
        chemin('M-9-117H9', 'none', '#8d2f3d', 1.6);
    else r += chemin(o.mal ? 'M-6-116Q0-121 6-116' : 'M-6-119Q0-113 6-119', 'none', '#8d4a3a', 2.4);
    return r;
  }

  // Un inhalateur, dans un carré de 48 centré sur 0,0.
  const spray = (couleur = '#69b7ff') =>
    cadre(-8, -22, 16, 24, 4, '#dfe7f5') + chemin('M-11-4H11V18H-24V7H-11Z', couleur);
  // « {il|elle} » dans une phrase : selon la personne dessinée.
  const accorder = (texte, qui) =>
    texte?.replace(/\{([^|}]*)\|([^}]*)\}/g, (_, lui, elle) => (qui?.long ? elle : lui));
  return { accorder, chemin, rond, cadre, texte, bronche, airDe, personne, spray, GENS, AGES };
})();
