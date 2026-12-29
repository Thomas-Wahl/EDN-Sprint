'use strict';

// Les patients : ce que le générateur doit produire pour chaque diagnostic, et où cela s’entend.
// Corps vu de face, 100 × 130 : la droite du patient est à gauche de l’image.
const CAS = (() => {
  const foyers = {
    aortique: { x: 42, y: 47, nom: 'Foyer aortique', ou: '2e espace intercostal droit' },
    pulmonaire: { x: 58, y: 47, nom: 'Foyer pulmonaire', ou: '2e espace intercostal gauche' },
    erb: { x: 57, y: 56, nom: 'Bord gauche du sternum', ou: '3e espace intercostal gauche' },
    tricuspide: { x: 54, y: 72, nom: 'Foyer tricuspide', ou: 'appendice xiphoïde' },
    mitral: { x: 70, y: 74, nom: 'Foyer mitral', ou: 'pointe, 5e espace intercostal gauche' },
    aisselle: { x: 87, y: 66, nom: 'Aisselle', ou: 'ligne axillaire gauche' },
    carotideD: { x: 42, y: 17, nom: 'Carotide droite', ou: 'cou' },
    carotideG: { x: 58, y: 17, nom: 'Carotide gauche', ou: 'cou' },
    sousClaviere: { x: 67, y: 41, nom: 'Sous la clavicule gauche', ou: 'sous la clavicule gauche' },
  };
  // Où s’entend chaque couche : [x, y, rayon, force]
  const zones = {
    b1: [
      [70, 74, 26, 1],
      [54, 72, 24, 0.85],
      [50, 47, 26, 0.6],
    ],
    a2: [
      [42, 47, 24, 1],
      [57, 52, 24, 0.95],
      [70, 74, 26, 0.6],
      [50, 17, 12, 0.35],
    ],
    p2: [
      [58, 47, 15, 1],
      [57, 56, 14, 0.7],
    ],
    ra: [
      [42, 47, 17, 1],
      [42, 17, 12, 0.75],
      [58, 17, 12, 0.6],
      [57, 56, 16, 0.65],
      [70, 74, 14, 0.4],
    ],
    im: [
      [70, 74, 16, 1],
      [87, 66, 14, 0.75],
      [57, 66, 14, 0.4],
    ],
    ia: [
      [57, 56, 15, 1],
      [42, 47, 14, 0.75],
      [62, 68, 13, 0.55],
    ],
    rm: [[70, 74, 11, 1]],
    it: [
      [54, 72, 13, 1],
      [44, 72, 10, 0.5],
    ],
    rp: [
      [58, 47, 14, 1],
      [67, 41, 13, 0.6],
    ],
    civ: [
      [58, 64, 22, 1],
      [42, 62, 18, 0.7],
      [70, 74, 18, 0.65],
      [57, 47, 16, 0.55],
    ],
    canal: [
      [66, 41, 15, 1],
      [58, 47, 14, 0.75],
    ],
    still: [
      [60, 68, 15, 1],
      [57, 56, 13, 0.6],
    ],
    cmo: [
      [62, 67, 16, 1],
      [57, 56, 15, 0.7],
    ],
    pointe: [[70, 74, 13, 1]],
    droit: [[54, 72, 12, 1]],
    frottement: [[57, 60, 24, 1]],
    partout: [[50, 60, 200, 1]],
    coa: [[50, 58, 13, 1]], // de dos, entre les omoplates
    coaFace: [[67, 41, 13, 0.3]],
    carotideD: [[41, 17, 8, 1]],
    carotideG: [[59, 17, 8, 1]],
    thyroide: [[50, 21, 9, 1]],
    renale: [
      [42, 103, 12, 1],
      [50, 98, 12, 0.6],
    ],
    ventre: [[50, 108, 26, 1]],
    trachee: [
      [50, 22, 14, 1],
      [50, 45, 16, 0.55],
      [30, 60, 34, 0.35],
      [70, 60, 34, 0.35],
    ],
    coeurAuLoin: [
      [40, 62, 22, 1],
      [50, 60, 60, 0.4],
    ],
    // les poumons vus de dos : la gauche du patient est à gauche
    sommetG: [[35, 42, 13, 1]],
    sommetD: [[65, 42, 13, 1]],
    milieuG: [[33, 64, 13, 1]],
    milieuD: [[67, 64, 13, 1]],
    baseG: [[32, 86, 14, 1]],
    baseD: [[68, 86, 14, 1]],
    limiteG: [[32, 70, 9, 1]],
    limiteD: [[68, 70, 9, 1]],
  };
  const force = (ou, x, y) =>
    Math.max(
      0,
      ...(zones[ou] ?? []).map(
        ([a, b, r, f]) => f * Math.exp(-(((x - a) ** 2 + (y - b) ** 2) / (r * r))),
      ),
    );
  // Le poumon, de dos : 1 au centre, 0 hors du thorax ; plus faible sur la colonne
  const champ = (x, y) => {
    const g = Math.min(
      Math.hypot((x - 33) / 15, (y - 64) / 34),
      Math.hypot((x - 67) / 15, (y - 64) / 34),
    );
    return g < 0.8 ? 1 : Math.max(0.08, 1 - (g - 0.8) * 1.6);
  };
  const cotes = {
    tout: ['sommetG', 'sommetD', 'milieuG', 'milieuD', 'baseG', 'baseD'],
    bases: ['baseG', 'baseD'],
    gauche: ['sommetG', 'milieuG', 'baseG'],
    droite: ['sommetD', 'milieuD', 'baseD'],
  };
  const zonesDe = (a) => cotes[a] ?? [a];
  const atteint = (c, x, y) =>
    c.atteint === 'tout'
      ? 1
      : Math.min(1, 1.25 * Math.max(0, ...zonesDe(c.atteint ?? '').map((z) => force(z, x, y))));
  // Le volume d’une couche en un point (x, y) ; c = réglages du patient ; vue = « face » ou « dos ».
  // Les poumons sont décrits de dos : de face, la gauche et la droite s’échangent.
  function volume(couche, x, y, c, vue = 'face') {
    if (couche.nom === 'fond') return 1;
    if (c.type === 'poumon') {
      if (vue === 'face') x = 100 - x;
      if (couche.ou === 'murmure')
        return champ(x, y) * (1 - (1 - (c.murmure?.force ?? 1)) * atteint(c, x, y));
      if (couche.ou === 'atteint') return champ(x, y) * atteint(c, x, y);
    } else if (couche.ou === 'coa') return force(vue === 'dos' ? 'coa' : 'coaFace', x, y);
    else if (vue === 'dos' && couche.ou !== 'partout') return 0.12; // le cœur, à travers le dos
    return force(couche.ou, x, y);
  }
  // Ce que rend le doigt qui percute, de dos.
  const percute = (cas, c, x, y) =>
    champ(x, y) < 0.3 ? 'mate' : atteint(c, x, y) > 0.45 ? cas.percussion : 'sonore';
  const S = (s) => ({ force: 1, ...s });
  const eject = (b) => [b.b1 + 0.055, b.b2 - 0.03],
    holo = (b) => [b.b1 + 0.01, b.b2 + 0.01];
  const coeur = {
    normal: { fixe: true, tirer: (e) => ({ fc: e(64, 92), b2: { dedouble: 'inspire' } }) },
    // Les deux silences, plus ou moins vite : la systole reste le plus court.
    silences: { fixe: true, tirer: (e) => ({ fc: e(66, 104) }) },
    bradycardie: { fixe: true, tirer: (e) => ({ fc: e(38, 50) }) },
    tachycardie: { fixe: true, tirer: (e) => ({ fc: e(116, 144) }) },
    enfant: { tirer: (e) => ({ fc: e(88, 112), fr: 22, b2: { dedouble: 'inspire' } }) },
    ra: {
      foyer: 'aortique',
      temps: 'systole',
      tirer: (e) => ({
        fc: e(58, 88),
        b2: { force: 0.6 },
        souffles: [
          S({ timbre: 'rape', forme: 'losange', quand: eject, ou: 'ra', force: e(1.0, 1.5) }),
        ],
      }),
    },
    raSerre: {
      foyer: 'aortique',
      temps: 'systole',
      tirer: (e) => ({
        fc: e(58, 84),
        ejection: 0.025,
        b2: { force: 0.06, forceP: 0.25 },
        souffles: [
          S({ timbre: 'rape', forme: 'losangeTardif', quand: eject, ou: 'ra', force: e(1.2, 1.7) }),
        ],
      }),
    },
    im: {
      foyer: 'mitral',
      temps: 'systole',
      tirer: (e) => ({
        fc: e(62, 92),
        b1: { force: 0.75 },
        souffles: [
          S({ timbre: 'vapeur', forme: 'plateau', quand: holo, ou: 'im', force: e(1.0, 1.5) }),
        ],
      }),
    },
    imSevere: {
      foyer: 'mitral',
      temps: 'systole',
      tirer: (e) => ({
        fc: e(70, 92),
        b1: { force: 0.65 },
        souffles: [
          S({ timbre: 'vapeur', forme: 'plateau', quand: holo, ou: 'im', force: e(1.2, 1.6) }),
        ],
        brefs: [b3(0.5)],
      }),
    },
    prolapsus: {
      foyer: 'mitral',
      temps: 'systole',
      tirer: (e) => {
        const q = e(0.42, 0.55);
        return {
          fc: e(60, 82),
          brefs: [
            {
              nom: 'clic',
              f: 620,
              d: 0.005,
              quand: (b) => b.b1 + q * b.sys,
              force: 0.6,
              ou: 'pointe',
            },
          ],
          souffles: [
            S({
              timbre: 'vapeur',
              forme: 'croissant',
              quand: (b) => [b.b1 + q * b.sys + 0.015, b.b2 + 0.01],
              ou: 'im',
              force: e(0.9, 1.3),
            }),
          ],
        };
      },
    },
    ia: {
      foyer: 'erb',
      temps: 'diastole',
      tirer: (e) => ({
        fc: e(62, 86),
        ejection: 0.01,
        souffles: [
          S({
            timbre: 'doux',
            forme: 'decroissant',
            quand: (b) => [b.b2 + 0.015, b.b2 + 0.8 * b.dia],
            ou: 'ia',
            force: e(0.75, 1.1),
            manoeuvres: { penche: 1.7 },
          }),
        ],
      }),
    },
    rm: {
      foyer: 'mitral',
      temps: 'diastole',
      tirer: (e) => {
        const o = e(0.065, 0.1);
        return {
          fc: e(58, 78),
          b1: { force: 1.45, eclat: true },
          brefs: [
            {
              nom: 'claquement d’ouverture',
              f: 260,
              d: 0.008,
              quand: (b) => b.b2 + o,
              force: 0.5,
              ou: 'pointe',
            },
          ],
          souffles: [
            S({
              nom: 'roulement',
              timbre: 'roulement',
              forme: 'cuvette',
              quand: (b) => [b.b2 + o + 0.03, b.fin - 0.005],
              ou: 'rm',
              force: e(1.6, 2.2),
              manoeuvres: { lateral: 1.7 },
            }),
          ],
        };
      },
    },
    it: {
      foyer: 'tricuspide',
      temps: 'systole',
      tirer: (e) => ({
        fc: e(66, 94),
        souffles: [
          S({
            timbre: 'vapeur',
            forme: 'plateau',
            quand: holo,
            ou: 'it',
            force: e(0.9, 1.2),
            inspire: true,
          }),
        ],
      }),
    },
    cmo: {
      foyer: 'erb',
      temps: 'systole',
      tirer: (e) => ({
        fc: e(60, 84),
        souffles: [
          S({
            timbre: 'rape',
            forme: 'losange',
            quand: (b) => [b.b1 + 0.075, b.b2 - 0.02],
            ou: 'cmo',
            force: e(0.8, 1.1),
            manoeuvres: { valsalva: 1.9 },
          }),
        ],
      }),
    },
    b3: {
      foyer: 'mitral',
      temps: 'diastole',
      tirer: (e) => ({ fc: e(82, 100), brefs: [b3(e(0.65, 0.85))] }),
    },
    b4: {
      foyer: 'mitral',
      temps: 'diastole',
      tirer: (e) => ({
        fc: e(72, 92),
        brefs: [
          {
            nom: 'B4',
            type: 'galop',
            quand: (b) => b.fin - 0.125,
            force: e(0.6, 0.8),
            ou: 'pointe',
          },
        ],
      }),
    },
    frottement: {
      foyer: 'erb',
      temps: 'les deux',
      tirer: (e) => ({ fc: e(82, 104), frottement: true }),
    },
    fa: {
      fixe: true,
      foyer: 'mitral',
      temps: null,
      tirer: (e) => ({ fc: e(88, 124), irregulier: true }),
    },
    prothese: {
      foyer: 'aortique',
      temps: null,
      tirer: (e) => ({
        fc: e(62, 86),
        b2: { force: 0.35 },
        brefs: [
          {
            nom: 'clic de fermeture',
            f: 1350,
            d: 0.0045,
            quand: (b) => b.b2,
            force: 0.6,
            ou: 'a2',
          },
        ],
      }),
    },
    coarctation: {
      dos: true,
      x: 50,
      y: 58,
      temps: 'systole',
      tirer: (e) => ({
        fc: e(100, 130),
        fr: 26,
        souffles: [
          S({
            timbre: 'rape',
            forme: 'losange',
            quand: (b) => [b.b1 + 0.08, b.b2 + 0.05],
            ou: 'coa',
            force: e(0.8, 1.1),
          }),
        ],
      }),
    },
    htp: {
      foyer: 'pulmonaire',
      temps: null,
      tirer: (e) => ({ fc: e(74, 98), b2: { forceP: 3.4, eclat: true } }),
    },
    innocent: {
      foyer: 'tricuspide',
      temps: 'systole',
      tirer: (e) => {
        const l = e(0.45, 0.6);
        return {
          fc: e(88, 112),
          fr: 22,
          b2: { dedouble: 'inspire' },
          souffles: [
            S({
              timbre: 'vibre',
              note: e(108, 142),
              forme: 'losange',
              quand: (b) => [b.b1 + 0.05, b.b1 + 0.05 + l * b.sys],
              ou: 'still',
              force: e(0.5, 0.75),
              manoeuvres: { assis: 0.3 },
            }),
          ],
        };
      },
    },
    civ: {
      foyer: 'tricuspide',
      temps: 'systole',
      tirer: (e) => ({
        fc: e(96, 128),
        fr: 26,
        souffles: [
          S({ timbre: 'rape', forme: 'plateau', quand: holo, ou: 'civ', force: e(1.3, 1.8) }),
        ],
      }),
    },
    cia: {
      foyer: 'pulmonaire',
      temps: 'systole',
      tirer: (e) => ({
        fc: e(84, 108),
        fr: 22,
        b2: { dedouble: 'fixe', forceP: 2 },
        souffles: [
          S({ timbre: 'rape', forme: 'losange', quand: eject, ou: 'rp', force: e(0.5, 0.7) }),
        ],
      }),
    },
    canal: {
      foyer: 'sousClaviere',
      temps: 'les deux',
      tirer: (e) => ({
        fc: e(108, 140),
        fr: 30,
        souffles: [
          S({
            timbre: 'rape',
            forme: 'continu',
            quand: (b) => [b.b1 + 0.03, b.fin + 0.01],
            ou: 'canal',
            force: e(1.1, 1.5),
          }),
        ],
      }),
    },
    rp: {
      foyer: 'pulmonaire',
      temps: 'systole',
      tirer: (e) => ({
        fc: e(84, 112),
        fr: 24,
        b2: { forceP: 0.3 },
        souffles: [
          S({ timbre: 'rape', forme: 'losange', quand: eject, ou: 'rp', force: e(1.0, 1.5) }),
        ],
      }),
    },
  };
  function b3(f) {
    return { nom: 'B3', type: 'galop', quand: (b) => b.b2 + 0.13, force: f, ou: 'pointe' };
  }
  const P = (o) => ({
    type: 'poumon',
    ...o,
    bruits: (o.bruits ?? []).map((b) => ({ ou: 'atteint', ...b })),
  });
  const un = (r, ...l) => l[Math.floor(r() * l.length)];
  const poumon = {
    normalPoumon: { percussion: 'sonore', tirer: (e) => P({ fr: e(13, 17) }) },
    pneumonie: {
      percussion: 'mate',
      tirer: (e, r) =>
        P({
          fr: e(20, 26),
          atteint: un(r, 'baseD', 'baseG', 'milieuD', 'sommetD'),
          murmure: { force: 0.35 },
          bruits: [{ type: 'crepitants', de: 0.45, n: 20, cd2: 0.006 }, { type: 'tubaire' }],
        }),
    },
    crepitants: {
      percussion: 'sonore',
      tirer: (e, r) =>
        P({
          fr: e(16, 22),
          atteint: un(r, 'bases', 'baseD', 'baseG'),
          murmure: { force: 0.6 },
          bruits: [{ type: 'crepitants', de: 0.4, n: 24, cd2: e(0.005, 0.007) }],
        }),
    },
    oap: {
      percussion: 'sonore',
      tirer: (e) =>
        P({
          fr: e(24, 30),
          fc: 110,
          atteint: 'bases',
          murmure: { force: 0.7 },
          bruits: [{ type: 'crepitants', de: 0.3, n: 30, cd2: 0.0075 }],
        }),
    },
    fibrose: {
      percussion: 'sonore',
      tirer: (e) =>
        P({
          fr: e(15, 19),
          fc: 74,
          atteint: 'bases',
          murmure: { force: 0.8 },
          bruits: [{ type: 'crepitants', de: 0.5, n: 38, cd2: 0.0045, force: 0.9 }],
        }),
    },
    bronchite: {
      percussion: 'sonore',
      tirer: (e) =>
        P({
          fr: e(15, 19),
          atteint: 'tout',
          bruits: [{ type: 'ronchi', f: e(105, 150), toux: 0.15 }],
        }),
    },
    asthme: {
      percussion: 'sonore',
      tirer: (e) =>
        P({
          fr: e(18, 24),
          freine: 1,
          atteint: 'tout',
          bruits: [{ type: 'sibilants', f: e(360, 520), voix: 4 }],
        }),
    },
    silence: {
      percussion: 'sonore',
      tirer: (e) => P({ fr: e(30, 34), fc: 125, atteint: 'tout', murmure: { force: 0.05 } }),
    },
    corpsEtranger: {
      percussion: 'sonore',
      tirer: (e, r) =>
        P({
          fr: e(24, 30),
          fc: 120,
          atteint: un(r, 'droite', 'droite', 'gauche'),
          murmure: { force: 0.35 },
          bruits: [{ type: 'sibilants', f: e(300, 460), voix: 1, temps: [-1] }],
        }),
    },
    bronchiolite: {
      percussion: 'sonore',
      tirer: (e) =>
        P({
          fr: e(48, 58),
          fc: 150,
          atteint: 'tout',
          bruits: [
            { type: 'sibilants', f: e(260, 420), voix: 2 },
            { type: 'crepitants', de: 0.4, n: 7, cd2: 0.007, force: 0.7 },
          ],
        }),
    },
    epanchement: {
      percussion: 'mate',
      tirer: (e, r) => {
        const d = un(r, 'D', 'G');
        return P({
          fr: e(18, 24),
          atteint: 'base' + d,
          murmure: { force: 0.04 },
          bruits: [{ type: 'pleuretique', ou: 'limite' + d }],
        });
      },
    },
    pneumothorax: {
      percussion: 'tympanique',
      tirer: (e, r) =>
        P({ fr: e(20, 26), atteint: un(r, 'droite', 'gauche'), murmure: { force: 0.04 } }),
    },
    frottementPleural: {
      percussion: 'sonore',
      tirer: (e, r) =>
        P({ fr: e(16, 20), atteint: un(r, 'baseD', 'baseG'), bruits: [{ type: 'frottement' }] }),
    },
    stridor: {
      percussion: 'sonore',
      tirer: (e) =>
        P({ fr: e(20, 26), bruits: [{ type: 'stridor', f: e(480, 620), ou: 'trachee' }] }),
    },
    cornage: {
      percussion: 'sonore',
      tirer: (e) =>
        P({ fr: e(16, 22), bruits: [{ type: 'cornage', f: e(150, 210), ou: 'trachee' }] }),
    },
  };
  // Le corps entier : cou, poitrine et ventre
  const E = (o) => ({ type: 'entier', gargouillis: 6, ...o });
  const entier = {
    corpsNormal: { tirer: (e) => E({ fc: e(60, 88) }) },
    ileus: { tirer: (e) => E({ fc: e(84, 108), gargouillis: 0 }) },
    renale: {
      tirer: (e) =>
        E({
          fc: e(64, 84),
          gargouillis: 4,
          souffles: [
            S({
              timbre: 'rape',
              forme: 'losange',
              quand: (b) => [b.b1 + 0.09, b.b2 + 0.06],
              ou: 'renale',
              force: e(0.8, 1.1),
            }),
          ],
        }),
    },
    carotide: {
      tirer: (e, r) =>
        E({
          fc: e(62, 82),
          souffles: [
            S({
              timbre: 'rape',
              forme: 'losange',
              quand: (b) => [b.b1 + 0.07, b.b2],
              ou: un(r, 'carotideD', 'carotideG'),
              force: e(0.9, 1.3),
            }),
          ],
        }),
    },
    goitre: {
      tirer: (e) =>
        E({
          fc: e(108, 130),
          souffles: [
            S({
              timbre: 'vapeur',
              forme: 'losange',
              quand: (b) => [b.b1 + 0.06, b.b2 + 0.04],
              ou: 'thyroide',
              force: e(0.9, 1.2),
            }),
          ],
        }),
    },
  };
  return { foyers, zones, force, volume, percute, champ, atteint, coeur, poumon, entier };
})();
if (typeof module !== 'undefined') module.exports = CAS;
