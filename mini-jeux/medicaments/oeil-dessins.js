'use strict';

// Les dessins de « L’œil sous pression » : l’avant de l’œil en coupe, l’eau qui y circule, le manomètre, l’œil vu de
// face et le patient. Des chaînes SVG, sans rien savoir du jeu ; les couleurs sont dans l-oeil-sous-pression.css.
const REGARD = (() => {
  const C = 300; // l’axe de l’œil : tout se dessine en miroir de part et d’autre
  // La fenêtre sur la coupe : le côté droit en entier, le gauche s’efface sous le manomètre.
  const FENETRE = [66, 88, 552, 424];
  const trait = (classe, d, plus = '') => `<path class="${classe}" d="${d}" ${plus}/>`;
  // f(x) : x compté depuis l’axe, dessiné des deux côtés.
  const miroir = (f) => [1, -1].map((s) => f((x) => C + s * x)).join('');

  // Les endroits à toucher, à droite de l’axe, et leur nom.
  const LIEUX = {
    ciliaire: { x: 487, y: 330, nom: ['Corps ciliaire'], tx: 470, ty: 382, ancre: 'end' },
    trabeculum: { x: 482, y: 254, nom: ['Trabéculum'], tx: 505, ty: 214, ancre: 'start' },
    uveo: { x: 538, y: 408, nom: ['Voie uvéosclérale'], tx: 508, ty: 440, ancre: 'end' },
    vitre: { x: 372, y: 462, nom: ['Corps vitré'], tx: 346, ty: 469, ancre: 'end' },
  };

  // ---------- La coupe ----------
  // etat : { ferme (l’iris bouche la sortie), encrasse (le trabéculum), pupille (0 serrée, 1 normale, 2 large),
  // trouble (cornée), voile (cristallin), laser (un trou dans l’iris) }
  function coupe({ ferme, encrasse, pupille = 1, trouble, voile, laser, ouvert } = {}) {
    const bord = [20, 48, 92][pupille]; // où s’arrête l’iris, compté depuis l’axe
    return [
      trait(
        'orbite',
        `M${C - 250} 520V430C${C - 262} 330 ${C - 228} 268 ${C - 196} 238H${C + 196}C${C + 228} 268 ${C + 262} 330 ${C + 250} 430V520Z`,
      ),
      trait(
        'chambre',
        `M${C - 168} 236C${C - 120} 96 ${C + 120} 96 ${C + 168} 236L${C + 176} 300V352H${C - 176}V300Z`,
      ),
      trait(
        'vitre',
        `M${C - 206} 520C${C - 214} 420 ${C - 190} 372 ${C - 150} 352H${C + 150}C${C + 190} 372 ${C + 214} 420 ${C + 206} 520Z`,
      ),
      miroir((x) =>
        trait(
          'blanc',
          `M${x(198)} 226C${x(238)} 262 ${x(268)} 340 ${x(262)} 520H${x(222)}C${x(230)} 372 ${x(206)} 300 ${x(172)} 258Z`,
        ),
      ),
      trait(
        `cornee ${trouble ? 'trouble' : ''}`,
        `M${C - 198} 226C${C - 138} 62 ${C + 138} 62 ${C + 198} 226L${C + 172} 258C${C + 116} 104 ${C - 116} 104 ${C - 172} 258Z`,
      ),
      miroir((x) =>
        trait(
          'ciliaire',
          `M${x(178)} 272C${x(212)} 312 ${x(226)} 372 ${x(222)} 420C${x(204)} 392 ${x(196)} 376 ${x(168)} 372C${x(150)} 368 ${x(146)} 352 ${x(158)} 342C${x(142)} 336 ${x(142)} 320 ${x(156)} 314C${x(142)} 306 ${x(146)} 288 ${x(178)} 272Z`,
        ),
      ),
      miroir((x) =>
        trait(
          'fils',
          `M${x(150)} 326L${x(122)} 356M${x(152)} 348L${x(124)} 366M${x(151)} 337L${x(126)} 361`,
        ),
      ),
      `<ellipse class="cristallin ${voile ? 'voile' : ''}" cx="${C}" cy="366" rx="126" ry="${ferme ? 60 : 54}"/>`,
      miroir((x) =>
        trait(
          'iris',
          ferme
            ? `M${x(181)} 262C${x(150)} 236 ${x(118)} 242 ${x(bord + 26)} 296C${x(bord + 18)} 308 ${x(bord + 26)} 316 ${x(bord + 40)} 312C${x(bord + 66)} 298 ${x(146)} 282 ${x(178)} 284Z`
            : `M${x(176)} 276C${x(150)} 280 ${x(bord + 40)} 288 ${x(bord)} 296C${x(bord - 12)} 300 ${x(bord - 10)} 312 ${x(bord + 2)} 314C${x(bord + 46)} 310 ${x(150)} 304 ${x(178)} 296Z`,
        ),
      ),
      laser ? miroir((x) => trait('trou', `M${x(136)} 276L${x(142)} 300`)) : '',
      miroir(
        (x) =>
          trait(
            `trabeculum ${ferme ? 'bouche' : encrasse ? 'encrasse' : ouvert ? 'ouvert' : ''}`,
            `M${x(166)} 246L${x(184)} 268`,
          ) + `<ellipse class="canal" cx="${x(193)}" cy="247" rx="7" ry="10"/>`,
      ),
    ].join('');
  }

  // ---------- L’eau ----------
  // Trois trajets en pointillé : la fabrication jusqu’à la sortie, la grande sortie, la petite. La grosseur et la
  // vitesse des gouttes suivent le débit (1 : la normale).
  function gouttes(classe, d, debit) {
    if (debit < 0.05) return '';
    const gros = Math.min(16, 5 + 4.5 * debit ** 1.4),
      duree = Math.max(0.5, 1.6 / debit);
    return trait(
      `eau ${classe}`,
      d,
      `style="stroke-width:${gros.toFixed(1)}px;animation-duration:${duree.toFixed(2)}s"`,
    );
  }
  function flux({ fabrique = 1, grande = 1, petite = 1, ferme, laser, pupille = 1 }) {
    const bord = [20, 48, 92][pupille];
    return miroir((x) => {
      const arriere = `M${x(142)} 322C${x(110)} 318 ${x(80)} 322 ${x(bord - 6)} 318`;
      if (ferme && !laser)
        // L’eau s’accumule derrière l’iris bombé : elle ne bouge plus.
        return `<g class="stagne">${[
          [140, 316],
          [126, 300],
          [110, 318],
          [94, 326],
          [130, 332],
          [150, 298],
          [112, 334],
          [116, 284],
        ]
          .map(([a, y]) => `<circle cx="${x(a)}" cy="${y}" r="7"/>`)
          .join('')}</g>`;
      return (
        gouttes(
          'fabrique',
          laser
            ? `M${x(146)} 320C${x(142)} 306 ${x(138)} 290 ${x(130)} 262C${x(134)} 250 ${x(150)} 246 ${x(166)} 252`
            : `${arriere}C${x(bord - 26)} 312 ${x(bord - 26)} 280 ${x(bord - 4)} 262C${x(bord + 26)} 236 ${x(130)} 234 ${x(166)} 252`,
          fabrique,
        ) +
        gouttes('grande', `M${x(196)} 244L${x(240)} 206`, grande) +
        gouttes('petite', `M${x(184)} 286C${x(212)} 318 ${x(236)} 364 ${x(240)} 446`, petite)
      );
    });
  }

  // Un débit écrit à côté de son trajet, en pourcentage de ce qu’il était.
  const debit = (id, valeur, classe = '') => {
    const [x, y] = { fabrique: [404, 338], grande: [574, 164], petite: [560, 470] }[id];
    return `<g class="debit ${classe}" transform="translate(${x} ${y})"><rect x="-38" y="-16" width="76" height="32" rx="16"/><text y="7">${Math.round(valeur * 100)} %</text></g>`;
  };

  // Les ronds à toucher ; « classes » par lieu : guide, juste, faux ; « noms » : écrire ce que c’est.
  function ronds(classes = {}, noms = false) {
    return Object.entries(LIEUX)
      .map(([id, l], i) => {
        const k = classes[id] ?? '';
        return `<g class="lieu ${k}" data-lieu="${id}"><circle class="touche" cx="${l.x}" cy="${l.y}" r="34"/><circle class="rond" cx="${l.x}" cy="${l.y}" r="17"/>${
          k === 'juste' || k === 'faux'
            ? trait(
                'marque',
                `M${l.x - 7} ${l.y}${k === 'juste' ? 'l5 6 10-12' : 'm0-7l14 14m0-14l-14 14'}`,
              )
            : `<text class="numero" x="${l.x}" y="${l.y + 6}">${i + 1}</text>`
        }${
          noms || k === 'juste'
            ? `<text class="nom" x="${l.tx}" y="${l.ty}" text-anchor="${l.ancre}">${l.nom[0]}</text>`
            : ''
        }</g>`;
      })
      .join('');
  }

  // ---------- Le manomètre ----------
  // De 5 à 65 mmHg ; zone normale de 10 à 21. « avant » : l’aiguille d’avant ; « cible » : un repère à atteindre.
  function manometre(v, { avant, cible, x = 166, y = 398 } = {}) {
    const R = 68,
      angle = (q) => ((-210 + (240 * (Math.min(65, Math.max(5, q)) - 5)) / 60) * Math.PI) / 180,
      point = (q, k = 1) =>
        `${(x + Math.cos(angle(q)) * R * k).toFixed(1)} ${(y + Math.sin(angle(q)) * R * k).toFixed(1)}`,
      arc = (a, b) =>
        `M${point(a)}A${R} ${R} 0 ${angle(b) - angle(a) > Math.PI ? 1 : 0} 1 ${point(b)}`,
      genre = v > 40 ? 'rouge' : v > (cible ?? 21) ? 'haut' : 'bien';
    return `<g class="mano ${genre}"><circle class="fond" cx="${x}" cy="${y}" r="92"/>${trait('arc', arc(5, 65))}${trait('normal', arc(10, 21))}${
      avant ? trait('avant', `M${x} ${y}L${point(avant, 0.74)}`) : ''
    }${cible ? trait('cible', `M${point(cible, 0.8)}L${point(cible, 1.24)}`) : ''}${trait('aiguille', `M${x} ${y}L${point(v, 0.76)}`)}<circle class="axe" cx="${x}" cy="${y}" r="8"/><text class="valeur" x="${x}" y="${y + 56}">${Math.round(v)}</text><text class="unite" x="${x}" y="${y + 77}">mmHg</text></g>`;
  }

  // ---------- L’œil vu de face ----------
  const IRIS = {
    bleu: ['#5f95ea', '#2d58a8', '#8fb7f7'],
    noisette: ['#8a8f55', '#4d5530', '#b9b878'],
    vert: ['#5f9a78', '#2f5c45', '#94c7a8'],
    brun: ['#6b4a2c', '#3c2817', '#93683f'],
  };
  let numero = 0;
  // o : { iris, pupille (rayon), cils (longueur), rouge, voile, ovale, somnole, fonce, opaque }
  function face({
    iris = 'noisette',
    pupille = 24,
    cils = 30,
    rouge,
    voile,
    ovale,
    somnole,
    fonce = 0,
    opaque,
  }) {
    const [plein, bord, rayons] = IRIS[fonce ? 'brun' : iris],
      bas = somnole ? 14 : -52,
      contour = `M-118 0C-70 ${bas - 18} 70 ${bas - 18} 118 0C70 60 -70 60 -118 0Z`,
      id = `oeil${++numero}`,
      tours = (n, f) => Array.from({ length: n }, (_, i) => f((i / n) * Math.PI * 2)).join(''),
      rayon = (a, r1, r2, b = a) =>
        `M${(Math.cos(a) * r1).toFixed(1)} ${(Math.sin(a) * r1).toFixed(1)}L${(Math.cos(b) * r2).toFixed(1)} ${(Math.sin(b) * r2).toFixed(1)}`,
      lashes = Array.from({ length: 13 }, (_, i) => {
        const t = i / 12,
          x = -104 + 208 * t,
          y = -4 + (bas + 3) * 0.94 * Math.sin(Math.PI * t) ** 0.8,
          dx = (t - 0.5) * cils * 1.1;
        return `M${x.toFixed(1)} ${y.toFixed(1)}q${(dx * 0.3).toFixed(1)} ${(-cils * 0.7).toFixed(1)} ${dx.toFixed(1)} ${-cils}`;
      }).join('');
    return `<clipPath id="${id}"><path d="${contour}"/></clipPath><path class="globe ${rouge ? 'rouge' : ''}" d="${contour}"/><g clip-path="url(#${id})">${
      rouge
        ? trait(
            'veines',
            tours(26, (a) => rayon(a, 62, 98, a + 0.08)),
          )
        : ''
    }<circle r="56" fill="${plein}" stroke="${bord}" stroke-width="5"/>${trait(
      'fibres',
      tours(24, (a) => rayon(a, pupille + 4, 50)),
      `stroke="${rayons}"`,
    )}<ellipse class="pupille ${opaque ? 'opaque' : ''}" rx="${pupille}" ry="${ovale ? pupille * 1.14 : pupille}"/>${
      voile ? `<circle class="buee" r="60"/>` : ''
    }<circle class="reflet" cx="17" cy="-19" r="7"/></g>${trait('paupiere', contour)}${trait('cils', lashes, `style="stroke-width:${cils > 40 ? 5.5 : 3.6}px"`)}`;
  }
  const oeil = (x, y, k, o) => `<g transform="translate(${x} ${y}) scale(${k})">${face(o)}</g>`;

  // ---------- Le patient ----------
  // o : { mal (l’organe qui souffre : poumons, coeur, ventre, peau, tension, sommeil), bebe, enceinte }
  function patient({ mal, bebe, enceinte } = {}) {
    const alerte = (k) => (mal === k ? 'alerte' : '');
    if (bebe)
      return `<g class="corps bebe ${alerte('sommeil')}"><path class="tronc" d="M-62 150C-70 96 -46 66 0 66C46 66 70 96 62 150C40 168 -40 168 -62 150Z"/><path class="tronc" d="M-58 96C-92 98 -100 124 -92 136M58 96C92 98 100 124 92 136"/><circle class="tronc" cy="-4" r="76"/><path class="traits" d="M0 -80q-14 12 2 22"/>${
        mal === 'sommeil'
          ? `<path class="traits" d="M-42 0q12 9 24 0M18 0q12 9 24 0M-10 34q10 6 20 0"/><path class="mal" d="M84 -58h24l-24 26h24M118 -92h18l-18 20h18"/>`
          : `<circle class="oeilPlein" cx="-28" cy="0" r="8"/><circle class="oeilPlein" cx="28" cy="0" r="8"/><path class="traits" d="M-15 30q15 11 30 0"/>`
      }</g>`;
    const souffre = Boolean(mal);
    return `<g class="corps"><path class="tronc" d="M-120 200C-124 96 -92 62 -44 50V20H44V50C92 62 124 96 120 200Z"/>${
      enceinte
        ? `<path class="ventre ${alerte('ventre')}" d="M-58 200C-84 150 -58 108 0 108C58 108 84 150 58 200Z"/>`
        : ''
    }<circle class="tronc" cy="-40" r="66"/>${
      mal === 'peau'
        ? `<path class="taches" d="${[
            [-40, -70],
            [30, -82],
            [-20, -16],
            [44, -30],
            [-70, 110],
            [-20, 90],
            [40, 120],
            [80, 160],
            [-90, 170],
            [10, 170],
          ]
            .map(([x, y]) => `M${x} ${y}h.1`)
            .join('')}"/>`
        : ''
    }<path class="traits" d="M-32 -62q9 -7 18 0M14 -62q9 -7 18 0"/><circle class="oeilPlein" cx="-23" cy="-42" r="6"/><circle class="oeilPlein" cx="23" cy="-42" r="6"/><path class="traits" d="${souffre ? 'M-17 -6q17 -13 34 0' : 'M-17 -12q17 12 34 0'}"/>${
      enceinte
        ? ''
        : `<path class="bronches ${alerte('poumons')}" d="M0 66V${mal === 'poumons' ? 104 : 110}M0 110C-16 118 -26 124 -34 140M0 110C16 118 26 124 34 140"/><path class="poumons ${alerte('poumons')}" d="M-20 102C-66 94 -84 148 -80 188C-52 192 -26 184 -20 164ZM20 102C66 94 84 148 80 188C52 192 26 184 20 164Z"/>`
    }${
      mal === 'coeur'
        ? `<path class="coeur" transform="translate(-4 112) scale(1.5)" d="M16 27 5 17C-1 9 9 3 16 11 23 3 33 9 27 17Z"/>`
        : ''
    }${mal === 'tension' ? `<path class="mal" d="M104 -20V-96m-18 20 18-20 18 20M-104 -20V-96m-18 20 18-20 18 20"/>` : ''}</g>`;
  }

  const fenetre = FENETRE.join(' ');
  return { LIEUX, fenetre, coupe, flux, debit, ronds, manometre, oeil, patient };
})();
