'use strict';

// Les dessins de « La crise » : le patient, ses signes, et les outils que l’on règle du doigt.
const CRISE_DESSIN = (() => {
  const { chemin, rond, cadre, texte } = SOUFFLE;
  const trait = (d, l = 2.6, c = '#fff') =>
    chemin(d, 'none', c, l, 'stroke-linecap="round" stroke-linejoin="round"');

  // ---------- Le patient, dans un cadre de 240 sur 330 ----------
  const LUNETTES =
    trait('M-22-127Q0-112 22-127M-5-119v-4M5-119v-4', 3, '#dff4ff') +
    trait('M22-127Q40-96 30-60T46-4', 3, '#dff4ff');
  const MASQUE =
    chemin('M-15-126Q0-134 15-126L12-107Q0-100-12-107Z', '#bfe3f5', '#fff', 2, 'opacity=".9"') +
    trait('M-15-122L-22-128M15-122L22-128', 2, '#dff4ff') +
    trait('M0-104Q34-90 30-50T46-4', 3, '#dff4ff');
  const CHAMBRE =
    cadre(12, -126, 52, 20, 9, '#bfe3f5', '#fff', 2, 'opacity=".5"') +
    `<g transform="translate(74 -114) scale(.8)">${SOUFFLE.spray()}</g>`;
  function patient(x, { position, appareil, gueri } = {}) {
    const taille = 1.12 + 0.72 * Math.min(1, (x.poids ?? 70) / 62),
      dehors = gueri
        ? { ...x, plaques: false, levres: 0, mal: false, dort: false }
        : { ...x, levres: x.gonfle },
      corps =
        SOUFFLE.personne({ ...x.qui, ...dehors, enceinte: x.enceinte }) +
        ({ lunettes: LUNETTES, masque: MASQUE, chambre: CHAMBRE }[appareil] ?? ''),
      sol = '<path d="M8 320H232" stroke="#5fbfae" stroke-width="3" stroke-linecap="round"/>',
      lit = (d) => chemin(d, '#24425a', '#7fb9d8', 2.5);
    if (position === 'jambes')
      return (
        sol +
        lit('M10 316V300L232 262V316Z') +
        `<g transform="translate(222 254) rotate(-100) scale(1.2)">${corps}</g>`
      );
    if (position === 'assis')
      return (
        sol +
        lit('M20 316L232 316V300H150L52 168Z') +
        `<g transform="translate(168 306) rotate(-37) scale(1.42)">${corps}</g>`
      );
    if (position)
      return (
        sol +
        lit('M10 316V284H232V316Z') +
        `<g transform="translate(222 270) rotate(-90) scale(1.2)">${corps}</g>` +
        texte(120, 200, position === 'gauche' ? 'sur le côté gauche' : 'sur le côté', 20)
      );
    return (
      sol +
      `<g transform="translate(${appareil === 'chambre' ? 88 : 120} 318) scale(${taille})">${corps}</g>`
    );
  }

  // ---------- Les signes ----------
  const SIGNES = {
    poids: cadre(3, 8, 22, 17, 4, 'none', '#fff', 2.4) + trait('M8 14a8 8 0 0 1 12 0M14 14l3-3', 2),
    age: rond(14, 8, 5, 'none', '#fff', 2.4) + trait('M5 25q0-10 9-10t9 10', 2.4),
    cause: rond(14, 14, 10.5, 'none', '#fff', 2.4) + trait('M14 8v6l4 3', 2.4),
    tension: trait('M4 20a11 11 0 1 1 20 0M14 18l5-7', 2.6),
    pouls: chemin('M14 24Q3 16 4 9 6 3 11 5 13 6 14 9 15 6 17 5 22 3 24 9 25 16 14 24Z', '#ff6b75'),
    oxygene: chemin('M14 3Q23 14 21 19a7.500 7.500 0 0 1-14 0Q5 14 14 3Z', '#7fd6ff'),
    peau:
      rond(8, 9, 4, '#ff6b75') +
      rond(19, 8, 3.2, '#ff6b75') +
      rond(14, 18, 4.6, '#ff6b75') +
      rond(23, 20, 2.6, '#ff6b75') +
      rond(5, 21, 2.4, '#ff6b75'),
    parole: trait('M4 5h20v13H13l-6 6v-6H4z', 2.4),
    souffle: trait('M3 9h13q5 0 5-3.500T17 3M3 14h18q5 0 5 4t-4 4M3 19h9', 2.4),
    ventre: rond(12, 5, 3.2, '#fff') + trait('M11 10v14m0-13q9 2 7 8t-7 3', 2.4),
    ventreMal: trait('M8 3Q4 14 8 25M20 3Q24 14 20 25M10 12l3 3-3 3M18 12l-3 3 3 3', 2.3),
    piqure: trait('M4 24l5-5M8 14l6 6L23 11l-6-6zM17 5l3-3M23 11l3-3', 2.3),
    autre: `<g transform="rotate(-38 14 14)">${cadre(3, 9, 22, 10, 5, '#fff')}${cadre(14, 9, 11, 10, 5, '#ff7d8c')}</g>`,
    ordonnance: cadre(5, 3, 18, 22, 2, 'none', '#fff', 2.4) + trait('M9 9h10M9 14h10M9 19h6', 2),
    spray: `<g transform="translate(17 14) scale(.58)">${SOUFFLE.spray()}</g>`,
    fumee:
      cadre(3, 15, 17, 5, 1.5, '#fff') +
      cadre(20, 15, 5, 5, 1.5, '#ff9d57') +
      trait('M22 11q-3-3 0-5t0-4', 2),
    sang: trait('M10 3h8M11 3v18a3 3 0 0 0 6 0V3', 2.4) + cadre(12, 12, 4, 10, 2, '#ff6b75'),
    crachat: chemin('M5 18q0-7 7-6 3-6 8-1 5 1 4 7-4 6-11 5-8 0-8-5Z', '#b9cf6a'),
    famille:
      rond(8, 7, 3.4, '#fff') +
      rond(20, 7, 3.4, '#fff') +
      rond(14, 21, 3.4, '#ffd166') +
      trait('M8 12v2h12v-2M14 14v3', 2),
    ecoute:
      trait('M6 3v7a5 5 0 0 0 10 0V3M11 15v4a5 5 0 0 0 10 0v-3', 2.4) + rond(21, 13, 3, '#fff'),
    debitPointe: trait('M4 4v20h21') + trait('M5 23q4-17 10-10t9 9', 2.4),
  };
  const signe = (k) => `<svg viewBox="0 0 28 28" aria-hidden="true">${SIGNES[k]}</svg>`;

  // ---------- Les outils, dans un cadre de 600 sur 340 ----------
  // Un outil gradué : placer(v) donne son abscisse ; « lire » retrouve la valeur sous le doigt.
  // etats : { valeur: 'guide' | 'juste' | 'faux' } ; vu : la valeur montrée.
  const couleur = (etat, base = '#7fd6ff') => ({ juste: '#5fdc9a', faux: '#ff7d8c' })[etat] ?? base;
  const bulle = (x, y, t, etat) => {
    const l = 26 + t.length * 13;
    x = Math.max(l / 2 + 4, Math.min(596 - l / 2, x));
    return (
      cadre(x - l / 2, y - 40, l, 42, 10, couleur(etat, '#dff4ff')) +
      texte(x, y - 12, t, 25, '#06251a', 'middle', 800)
    );
  };
  const proche = (l, de, x) =>
    l.reduce((a, v) => (Math.abs(de(v) - x) < Math.abs(de(a) - x) ? v : a));

  const xSeringue = (v) => 76 + v * 440;
  function seringue({ valeurs, vu = 0, etats = {}, ecrire }) {
    const x0 = xSeringue(0),
      x1 = xSeringue(1),
      x = xSeringue(vu),
      etat = etats[vu] ?? '';
    let r = trait(`M8 200H${x0 - 22}`, 4, '#dfe7f5') + cadre(x0 - 24, 188, 26, 24, 4, '#dfe7f5');
    r += cadre(x0, 160, x1 - x0 + 14, 80, 9, '#0d2b2b', '#dfe7f5', 4);
    if (vu) r += cadre(x0 + 4, 164, Math.max(0, x - x0 - 4), 72, 6, couleur(etat, '#8fd6ff'));
    r +=
      cadre(x - 2, 160, 14, 80, 3, '#fff') +
      trait(`M${x + 12} 200H${Math.min(560, x + 120)}`, 9, '#dfe7f5') +
      trait(`M${Math.min(560, x + 120)} 172V228`, 9, '#dfe7f5');
    for (const v of valeurs) {
      const e = etats[v] ?? '',
        long = Math.round(v * 10) % 5 === 0;
      r += trait(`M${xSeringue(v)} 160v${long ? 26 : 16}`, 2.5, vu >= v ? '#0d2b2b' : '#dfe7f5');
      r += `<g class="cran ${e}"><circle cx="${xSeringue(v)}" cy="282" r="21"/>${texte(xSeringue(v), 289, ecrire(v).replace(' mg', ''), 19)}</g>`;
    }
    r += texte(x1 + 40, 289, 'mg', 19, '#a9d8ce', 'middle', 600);
    r +=
      texte(x0, 40, 'Adrénaline', 24, '#fff', 'start', 800) +
      texte(x0 + 136, 40, '1 mg dans 1 mL', 19, '#a9d8ce', 'start', 600);
    return r + (vu ? bulle(x, 146, ecrire(vu), etat) : '');
  }

  // Des ronds en ligne : bouffées, minutes, jours. « rempli » : tout s’allume jusqu’à la valeur choisie.
  const xRang = (l, v) => 40 + (l.indexOf(v) * 520) / (l.length - 1);
  function rangee({ valeurs, vu, etats = {}, ecrire, rempli, haut }) {
    let r = haut;
    for (const v of valeurs) {
      const e = etats[v] ?? '',
        plein = vu !== undefined && (rempli ? v <= vu : v === vu);
      r += `<g class="cran ${e} ${plein ? 'plein' : ''}"><circle cx="${xRang(valeurs, v)}" cy="282" r="25"/>${texte(xRang(valeurs, v), 290, v, 22)}</g>`;
    }
    return r + (vu === undefined ? '' : bulle(xRang(valeurs, vu), 240, ecrire(vu), etats[vu]));
  }
  const bouffees = (o) =>
    rangee({
      ...o,
      rempli: true,
      haut:
        `<g transform="translate(470 104) scale(.94)">${SOUFFLE.bronche(o.bronche)}</g>` +
        cadre(26, 74, 190, 62, 28, '#bfe3f5', '#fff', 3, 'opacity=".38"') +
        Array.from({ length: Math.min(24, (o.vu ?? 0) * 3) }, (_, i) =>
          rond(46 + ((i * 47) % 152), 90 + ((i * 29) % 34), 4, '#e8f7ff'),
        ).join('') +
        `<g transform="translate(252 104) scale(2.2)">${SOUFFLE.spray()}</g>` +
        texte(30, 40, 'Salbutamol', 24, '#fff', 'start', 800) +
        texte(178, 40, 'VENTOLINE®', 17, '#cfe4ff', 'start', 700),
    });
  const minutes = (o) => {
    const v = o.vu ?? 0,
      a = ((v % 60) / 60) * Math.PI * 2 - Math.PI / 2;
    return rangee({
      ...o,
      haut:
        rond(300, 108, 86, '#0d2b2b', '#dfe7f5', 5) +
        Array.from({ length: 12 }, (_, i) => {
          const t = (i / 12) * Math.PI * 2;
          return trait(
            `M${300 + Math.cos(t) * 74} ${108 + Math.sin(t) * 74}L${300 + Math.cos(t) * 66} ${108 + Math.sin(t) * 66}`,
            4,
            '#a9d8ce',
          );
        }).join('') +
        trait(`M300 108L${300 + Math.cos(a) * 58} ${108 + Math.sin(a) * 58}`, 7, '#ffd166') +
        rond(300, 108, 7, '#ffd166') +
        texte(30, 40, 'minutes', 22, '#a9d8ce', 'start', 600),
    });
  };
  const jours = (o) => {
    let r =
      cadre(130, 20, 340, 176, 14, '#0d2b2b', '#dfe7f5', 4) +
      cadre(130, 20, 340, 34, 14, '#8ff0dc');
    for (let i = 0; i < 10; i++) {
      const x = 168 + (i % 5) * 66,
        y = 92 + Math.floor(i / 5) * 62,
        pris = i < (o.vu ?? 0);
      r += cadre(x - 27, y - 25, 54, 52, 7, pris ? '#3a2a14' : '#10302f', '#3f7d74', 2);
      if (pris)
        r += `<g transform="translate(${x} ${y}) rotate(-35)">${cadre(-17, -8, 34, 16, 8, '#ffb87d')}${trait('M0-7V7', 2, '#4a2a14')}</g>`;
    }
    return rangee({ ...o, rempli: true, haut: r });
  };

  // Le cadran de saturation, de 82 à 102 pour que 100 ne soit pas au bord.
  const CX = 300,
    CY = 218,
    angle = (q) => Math.PI * (1 - (Math.max(78, Math.min(101, q)) - 82) / 20),
    point = (q, r) => [
      (CX + Math.cos(angle(q)) * r).toFixed(1),
      (CY - Math.sin(angle(q)) * r).toFixed(1),
    ];
  function arc(a, b, c, l) {
    return chemin(
      `M${point(a, 142)}A142 142 0 0 1 ${point(b, 142)}`,
      'none',
      c,
      l,
      'stroke-linecap="round"',
    );
  }
  // Une cible connue (« zone ») se peint en vert ; sinon l’arc reste gris.
  function aiguille(q, zone, trop) {
    const dedans = zone && q >= zone[0] && q <= zone[1];
    return (
      arc(83, 101, '#2b4a4a', 26) +
      (zone ? arc(zone[0], zone[1], '#5fdc9a', 26) : '') +
      (q === undefined
        ? ''
        : trait(
            `M${CX} ${CY}L${point(q, 118)}`,
            8,
            dedans ? '#5fdc9a' : trop ? '#ff7d8c' : '#ffb27d',
          ) + rond(CX, CY, 13, dedans ? '#5fdc9a' : trop ? '#ff7d8c' : '#ffb27d'))
    );
  }
  function cadran({ valeurs, vu, etats = {}, zone }) {
    let r = aiguille(vu, zone);
    for (const v of valeurs) {
      const [x, y] = point(v, 188);
      r += `<g class="cran ${etats[v] ?? ''} ${v === vu ? 'plein' : ''}"><circle cx="${x}" cy="${y}" r="25"/>${texte(x, +y + 7, v, 21)}</g>`;
    }
    return (
      r +
      texte(
        CX,
        280,
        vu === undefined ? 'SpO₂ visée' : `${vu} %`,
        vu === undefined ? 23 : 38,
        '#fff',
        'middle',
        800,
      )
    );
  }
  const xDebit = (l, v) => 62 + (l.indexOf(v) * 476) / (l.length - 1);
  function debit({ valeurs, vu = 0, etats = {}, zone, sat, co2, ecrire }) {
    const etat = etats[vu] ?? '',
      x = xDebit(valeurs, vu);
    let r = `<g transform="translate(42 -14) scale(.86)">${aiguille(sat, zone, co2 > 50)}${texte(CX, 268, `${Math.round(sat)} %`, 40, zone && sat >= zone[0] - 0.5 && sat <= zone[1] + 0.5 ? '#5fdc9a' : '#ffd0ad', 'middle', 800)}</g>`;
    if (co2)
      r +=
        texte(30, 40, 'CO₂', 21, '#a9d8ce', 'start', 600) +
        texte(30, 74, Math.round(co2), 32, co2 > 50 ? '#ff7d8c' : '#fff', 'start', 800);
    r +=
      texte(570, 40, 'Débit', 21, '#a9d8ce', 'end', 600) +
      texte(570, 74, ecrire(vu), 30, '#fff', 'end', 800);
    r +=
      trait(`M62 256H538`, 12, '#2b4a4a') +
      (vu ? trait(`M62 256H${x}`, 12, couleur(etat, '#8fd6ff')) : '');
    for (const v of valeurs)
      r += `<g class="cran ${etats[v] ?? ''}"><circle cx="${xDebit(valeurs, v)}" cy="306" r="23"/>${texte(xDebit(valeurs, v), 313, v, 20)}</g>`;
    return r + rond(x, 256, 18, '#fff', couleur(etat, '#8fd6ff'), 5);
  }

  // Le corps : quatre endroits, chacun relié à son étiquette.
  const LIEUX = {
    bras: ['Bras', 96, 118, 254, 150],
    ventre: ['Ventre', 504, 166, 306, 206],
    veine: ['Veine', 504, 238, 356, 214],
    cuisse: ['Cuisse', 96, 246, 284, 270],
  };
  function corps({ x, etats = {}, gueri }) {
    let r = `<g transform="translate(300 330) scale(1.98)">${SOUFFLE.personne({ ...x.qui, plaques: x.plaques && !gueri, mal: !gueri })}</g>`;
    for (const [id, [nom, a, b, c, d]] of Object.entries(LIEUX)) {
      const e = etats[id] ?? '';
      r +=
        `<g class="cran lieu ${e}" data-valeur="${id}">` +
        trait(`M${a + (a < 300 ? 66 : -66)} ${b}L${c} ${d}`, 3, '#dfe7f5') +
        `<rect x="${a - 70}" y="${b - 27}" width="140" height="54" rx="27"/>${texte(a, b + 9, nom, 25)}` +
        `<circle cx="${c}" cy="${d}" r="13"/></g>`;
    }
    return r;
  }

  const OUTILS = { seringue, bouffees, minutes, jours, cadran, debit, corps };
  // La valeur sous le doigt.
  const lire = (outil, valeurs, x, y) =>
    outil === 'seringue'
      ? proche(valeurs, xSeringue, x)
      : outil === 'cadran'
        ? valeurs.reduce((a, v) => {
            const d = (q) => Math.hypot(point(q, 160)[0] - x, point(q, 160)[1] - y);
            return d(v) < d(a) ? v : a;
          })
        : proche(valeurs, (v) => (outil === 'debit' ? xDebit : xRang)(valeurs, v), x);
  return { patient, signe, OUTILS, lire };
})();
