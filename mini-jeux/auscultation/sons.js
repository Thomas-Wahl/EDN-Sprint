'use strict';

// Générateur de sons d’auscultation : aucun enregistrement, tout est calculé.
// Un cas = des réglages ; SONS.tirer(cas, graine) rend des « couches » (B1, B2, souffle, crépitants…),
// chacune avec l’endroit du corps où elle s’entend. Déplacer le stéthoscope ne change que leurs volumes.
// Spectres de B1, B2 et des souffles : mesurés sur CirCor DigiScope (PhysioNet, ODC-By 1.0).
const SONS = (() => {
  const FS = 8000,
    N = 1 << 17,
    DUREE = N / FS; // une boucle de 16,4 s, sans couture
  const alea = (g) => () => {
    g = (g + 0x6d2b79f5) | 0;
    let t = Math.imul(g ^ (g >>> 15), 1 | g);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  const gauss = (r) => Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(6.28318530718 * r());
  const db = (x) => 10 ** (x / 20);

  // --- Transformée de Fourier (base 2), pour colorer un bruit ---
  function fft(re, im, inverse) {
    const n = re.length;
    for (let i = 1, j = 0; i < n; i++) {
      let b = n >> 1;
      for (; j & b; b >>= 1) j ^= b;
      j ^= b;
      if (i < j) {
        let t = re[i];
        re[i] = re[j];
        re[j] = t;
        t = im[i];
        im[i] = im[j];
        im[j] = t;
      }
    }
    for (let l = 2; l <= n; l <<= 1) {
      const h = l >> 1,
        a = ((inverse ? 2 : -2) * Math.PI) / l,
        wr = Math.cos(a),
        wi = Math.sin(a);
      const cr = new Float64Array(h),
        ci = new Float64Array(h);
      cr[0] = 1;
      for (let k = 1; k < h; k++) {
        cr[k] = cr[k - 1] * wr - ci[k - 1] * wi;
        ci[k] = cr[k - 1] * wi + ci[k - 1] * wr;
      }
      for (let i = 0; i < n; i += l)
        for (let k = 0; k < h; k++) {
          const p = i + k,
            q = p + h,
            x = re[q] * cr[k] - im[q] * ci[k],
            y = re[q] * ci[k] + im[q] * cr[k];
          re[q] = re[p] - x;
          im[q] = im[p] - y;
          re[p] += x;
          im[p] += y;
        }
    }
  }

  // Un spectre : des points [fréquence, dB], reliés en échelle logarithmique
  const niveau = (pts, f) => {
    if (f <= pts[0][0]) return pts[0][1] - 24 * Math.log2(pts[0][0] / Math.max(f, 1));
    for (let i = 1; i < pts.length; i++)
      if (f <= pts[i][0]) {
        const [a, x] = pts[i - 1],
          [b, y] = pts[i];
        return x + ((y - x) * Math.log(f / a)) / Math.log(b / a);
      }
    const [b, y] = pts.at(-1);
    return y - 30 * Math.log2(f / b);
  };

  // Bruit de spectre donné, d’écart type 1, qui boucle parfaitement
  function bruit(pts, r, t = 1) {
    const re = new Float64Array(N),
      im = new Float64Array(N);
    for (let k = 4; k < N / 2; k++) {
      const f = (k * FS) / N,
        d = niveau(pts, f / t);
      if (d < -75) continue;
      const a = db(d),
        x = gauss(r) * a,
        y = gauss(r) * a;
      re[k] = x;
      im[k] = y;
      re[N - k] = x;
      im[N - k] = -y;
    }
    fft(re, im, true);
    let s = 0;
    for (let i = 0; i < N; i++) s += re[i] * re[i];
    s = Math.sqrt(s / N) || 1;
    const o = new Float32Array(N);
    for (let i = 0; i < N; i++) o[i] = re[i] / s;
    return o;
  }

  // --- Spectres mesurés (dB) ---
  const S = {
    b1: [
      [37, -4],
      [75, -5],
      [125, -11],
      [175, -17],
      [250, -22],
      [350, -27],
      [500, -30],
      [750, -34],
    ],
    b2: [
      [37, -8],
      [75, -5.5],
      [125, -9],
      [175, -12],
      [250, -17],
      [350, -21],
      [500, -26],
      [750, -31],
    ],
    rape: [
      [37, -17],
      [75, -9],
      [125, -7],
      [175, -8],
      [250, -10],
      [350, -13],
      [500, -19],
      [750, -25],
    ],
    vapeur: [
      [37, -28],
      [75, -20],
      [125, -13],
      [175, -10],
      [250, -11],
      [350, -13.5],
      [500, -17],
      [750, -26],
    ],
    doux: [
      [75, -32],
      [125, -22],
      [175, -16],
      [250, -12],
      [350, -11],
      [500, -13],
      [750, -21],
      [1000, -30],
    ],
    roulement: [
      [30, -10],
      [50, -4],
      [75, -3],
      [110, -8],
      [150, -16],
      [250, -28],
      [350, -38],
    ],
    vibre: [
      [75, -22],
      [125, -16],
      [175, -18],
      [250, -24],
      [350, -30],
    ],
    fond: [
      [30, -6],
      [75, -12],
      [150, -20],
      [300, -28],
      [600, -36],
      [1200, -44],
    ],
    // respiration : murmure doux, sans aigus ; souffle tubaire : large, creux, comme sur la trachée
    vesiculaire: [
      [75, -8],
      [125, -3],
      [200, -4],
      [300, -9],
      [450, -18],
      [650, -28],
      [900, -40],
    ],
    tubaire: [
      [100, -16],
      [200, -8],
      [350, -4],
      [500, -4],
      [700, -6],
      [1000, -10],
      [1400, -18],
      [2000, -32],
    ],
    voile: [
      [100, -20],
      [200, -10],
      [300, -6],
      [420, -7],
      [600, -16],
      [900, -30],
    ],
  };

  // --- Bruits brefs ---
  // Un claquement : une dizaine d’oscillations amorties, les plus aiguës s’éteignant les premières
  function claquement(pts, longueur, r, t = 1, brillance = 0) {
    const l = Math.round(longueur * FS * 1.6),
      o = new Float32Array(l);
    for (let f = 32; f < 900; f *= 1.19) {
      const a = db(niveau(pts, f) + brillance * Math.log2(f / 75)) * (0.8 + 0.4 * r()),
        d = longueur * 0.34 * (60 / f) ** 0.38,
        p = 6.283 * r(),
        t0 = 0.004 + 0.012 * r() * (60 / f) ** 0.5,
        w = 6.28318 * f * t;
      for (let i = 0; i < l; i++) {
        const x = i / FS - t0;
        if (x > 0) o[i] += a * Math.min(1, x / 0.004) * Math.exp(-x / d) * Math.sin(w * x + p);
      }
    }
    let m = 0;
    for (const v of o) m = Math.max(m, Math.abs(v));
    for (let i = 0; i < l; i++) o[i] *= (1 / m) * Math.min(1, (l - i) / (0.02 * FS));
    return o;
  }
  // Un clic : bref et aigu
  function clic(f, d, r, t = 1) {
    const l = Math.round(d * 8 * FS),
      o = new Float32Array(l),
      p = r() * 6;
    for (let i = 0; i < l; i++) {
      const x = i / FS;
      o[i] =
        Math.min(1, x / 0.0008) *
        Math.exp(-x / d) *
        (Math.sin(6.283 * f * t * x + p) + 0.6 * Math.sin(6.283 * f * 1.73 * t * x));
    }
    return o;
  }
  // Un crépitement (Murphy) : une onde de deux cycles qui s’élargit ; cd2 = durée des deux cycles, en secondes
  function crepitement(cd2, t = 1) {
    const l = Math.round(cd2 * 2.4 * FS),
      o = new Float32Array(l);
    for (let i = 0; i < l; i++) {
      const x = i / FS / cd2,
        u = x ** 0.62;
      o[i] = Math.sin(6.283 * 2 * t * u) * Math.exp(-2.6 * x) * Math.min(1, x / 0.03);
    }
    return o;
  }
  const poser = (o, s, temps, a) => {
    let p = Math.round(temps * FS);
    for (let i = 0; i < s.length; i++) o[(((p + i) % N) + N) % N] += a * s[i];
  };
  const vide = () => new Float32Array(N);

  // --- Formes de souffle : x de 0 à 1 entre le début et la fin, rend 0 à 1 ---
  const FORMES = {
    losange: (x) => Math.sin(Math.PI * x ** 0.92) ** 1.3,
    losangeTardif: (x) => Math.sin(Math.PI * x ** 1.5) ** 1.3,
    plateau: (x) => Math.min(1, x / 0.06, (1 - x) / 0.05),
    decroissant: (x) => Math.min(1, x / 0.04) * (1 - x) ** 1.25,
    croissant: (x) => x ** 1.4 * Math.min(1, (1 - x) / 0.05),
    continu: (x) =>
      Math.min(1, x / 0.05, (1 - x) / 0.05) * (0.3 + 0.7 * Math.exp(-(((x - 0.4) / 0.22) ** 2))),
    cuvette: (x) =>
      Math.min(1, x / 0.08) *
      (0.75 * (1 - x) ** 1.5 + (x > 0.7 ? ((x - 0.7) / 0.3) ** 1.5 : 0)) *
      Math.min(1, (1 - x) / 0.03),
  };
  const lisse = (x) => (x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x));

  // --- La respiration : 0 à 1 dans chaque temps ---
  function souffles(freq, r, freine = 0) {
    const n = Math.max(3, Math.round((freq * DUREE) / 60)),
      l = DUREE / n,
      o = [];
    for (let i = 0; i < n; i++) {
      const d = i * l + 0.1 * l,
        insp = l * (0.38 - 0.1 * freine),
        exp = l * (0.46 + 0.12 * freine);
      o.push({ debut: d, insp, pause: 0.03 * l, exp, fin: d + insp + 0.03 * l + exp });
    }
    return o;
  }
  // rend [temps respiratoire : 1 inspiration, -1 expiration, 0 pause ; avancement 0 à 1]
  function phase(resp, t) {
    t = ((t % DUREE) + DUREE) % DUREE;
    for (const c of resp) {
      const x = t - c.debut;
      if (x < 0) continue;
      if (x < c.insp) return [1, x / c.insp];
      if (x >= c.insp + c.pause && x < c.insp + c.pause + c.exp)
        return [-1, (x - c.insp - c.pause) / c.exp];
    }
    return [0, 0];
  }

  // --- Le cœur : les instants de chaque battement ---
  function rythme(c, r) {
    const n = Math.max(6, Math.round((c.fc * DUREE) / 60)),
      rr = [];
    let s = 0;
    for (let i = 0; i < n; i++) {
      const v = c.irregulier ? 0.55 + 0.95 * r() : 1 + 0.025 * gauss(r);
      rr.push(v);
      s += v;
    }
    const o = [];
    let t = 0.05;
    for (const v of rr) {
      const cycle = (v * DUREE) / s,
        fc = 60 / cycle;
      // Weissler : l’éjection se raccourcit quand le cœur accélère
      const sys = Math.max(
        0.16,
        Math.min((440 - 1.7 * Math.min(fc, 170)) / 1000 + (c.ejection ?? 0), 0.62 * cycle),
      );
      o.push({ b1: t, b2: t + sys, fin: t + cycle, sys, dia: cycle - sys, cycle });
      t += cycle;
    }
    return o;
  }

  // Sans casque, les graves disparaissent : on monte tout, mais les graves davantage. Le rythme ne change pas.
  const HP = {
    bruit: 3.6,
    galop: 5,
    roulement: 4,
    vibre: 2.6,
    souffle: 2.1,
    poumon: 1.35,
    grave: 2,
  };
  function coeur(c, r, hp) {
    const t = hp ? HP.bruit : 1,
      ts = (x) => (hp ? (HP[x] ?? HP.souffle) : 1),
      tp = hp ? HP.poumon : 1;
    const bat = rythme(c, r),
      resp = souffles(c.fr ?? 15, r),
      couches = [];
    const ajoute = (nom, signal, gain, ou, plus = {}) =>
      couches.push({ nom, signal, gain, ou, ...plus });
    const vol = (t0) => {
      const [p, x] = phase(resp, t0);
      return p === 1 ? lisse(x) : p === -1 ? 1 - lisse(x) : 0;
    }; // volume pulmonaire
    // B1 et B2 : la forme est propre au patient, l’intensité varie un peu
    const f1 = claquement(S.b1, 0.12, r, t, c.b1?.eclat ? 2.5 : 0),
      fa = claquement(S.b2, 0.1, r, t, c.b2?.eclat ? 2.5 : 0),
      fp = claquement(S.b2, 0.085, r, t);
    const b1 = vide(),
      a2 = vide(),
      p2 = vide();
    bat.forEach((b, i) => {
      const avant = bat[(i + bat.length - 1) % bat.length].dia;
      poser(
        b1,
        f1,
        b.b1,
        (c.irregulier ? Math.max(0.45, Math.min(1.5, 1.9 - 1.5 * avant)) : 1) *
          (1 + 0.05 * gauss(r)),
      );
      poser(a2, fa, b.b2, 1 + 0.04 * gauss(r));
      const d =
        c.b2?.dedouble === 'fixe'
          ? 0.055
          : c.b2?.dedouble === 'inspire'
            ? 0.012 + 0.035 * vol(b.b2)
            : 0.008;
      poser(p2, fp, b.b2 + d, 1 + 0.04 * gauss(r));
    });
    ajoute('B1', b1, 0.8 * (c.b1?.force ?? 1), 'b1');
    ajoute('B2 aortique', a2, 0.75 * (c.b2?.force ?? 1), 'a2');
    ajoute('B2 pulmonaire', p2, 0.4 * (c.b2?.forceP ?? 1), 'p2', { anormal: c.b2?.eclat });
    for (const s of c.souffles ?? []) {
      const tt = ts(s.timbre),
        br = bruit(S[s.timbre], r, tt),
        o = vide(),
        forme = FORMES[s.forme];
      // rugosité : le souffle « gratte » plus ou moins vite
      const lent = bruit(
          s.timbre === 'roulement'
            ? [
                [8, 0],
                [22, 0],
                [30, -20],
              ]
            : [
                [10, 0],
                [45, 0],
                [60, -20],
              ],
          r,
        ),
        rug = { rape: 0.32, roulement: 0.5, vapeur: 0.08, doux: 0.06, vibre: 0.1 }[s.timbre];
      const f0 = s.note ?? 0;
      bat.forEach((b, i) => {
        const [de, a] = s.quand(b),
          l = a - de,
          g = (1 + 0.05 * gauss(r)) * (s.inspire ? 0.62 + 0.75 * vol(de) : 1);
        for (let k = 0, m = Math.round(l * FS), p = Math.round(de * FS); k < m; k++) {
          const q = (((p + k) % N) + N) % N,
            x = k / m;
          let v = br[q] * (1 + rug * lent[q]);
          if (f0) {
            const y = ((6.28318 * f0 * tt * k) / FS) * (1 - 0.06 * x);
            v =
              0.35 * v +
              1.05 * (Math.sin(y) + 0.45 * Math.sin(2 * y + 1) + 0.18 * Math.sin(3 * y + 2));
          }
          o[q] += g * forme(x) * v;
        }
      });
      ajoute(s.nom ?? 'souffle', o, 0.15 * s.force, s.ou, {
        souffle: true,
        anormal: true,
        manoeuvres: s.manoeuvres,
      });
    }
    for (const s of c.brefs ?? []) {
      const o = vide(),
        son =
          s.type === 'galop'
            ? claquement(
                [
                  [30, 0],
                  [45, -2],
                  [70, -10],
                  [110, -24],
                  [200, -44],
                ],
                0.09,
                r,
                hp ? HP.galop : 1,
              )
            : clic(s.f ?? 420, s.d ?? 0.006, r, hp ? Math.min(2, 1800 / (s.f ?? 420)) : 1);
      for (const b of bat) poser(o, son, s.quand(b), 1 + 0.07 * gauss(r));
      ajoute(s.nom, o, s.force, s.ou, { anormal: true, manoeuvres: s.manoeuvres });
    }
    if (c.frottement) {
      // Cuir neuf : des grincements, à la systole, au début et à la fin de la diastole
      const o = vide(),
        br = bruit(
          [
            [80, -14],
            [180, -5],
            [300, -2],
            [450, -4],
            [700, -12],
            [1000, -22],
          ],
          r,
          hp ? 1.6 : 1,
        );
      for (const b of bat)
        for (const [de, l, a] of [
          [b.b1 + 0.07, 0.16, 1],
          [b.b2 + 0.09, 0.12, 0.75],
          [b.fin - 0.13, 0.09, 0.6],
        ]) {
          const pas = 0.011 + 0.006 * r();
          for (let u = 0; u < l; u += pas * (0.6 + 0.9 * r())) {
            const p = Math.round((de + u) * FS),
              g = a * (0.35 + 1.3 * r()) * Math.sin((Math.PI * u) / l) ** 0.6,
              m = Math.round(0.012 * FS);
            for (let k = 0; k < m; k++)
              o[(p + k) % N] += g * br[(p + k) % N] * Math.exp(-k / (0.0035 * FS)) * 1.8;
          }
        }
      ajoute('frottement', o, 0.2, 'frottement', { anormal: true });
    }
    // la respiration, au loin : elle s’arrête en apnée
    const rv = respirer(resp, S.vesiculaire, r, tp, 1, 0.45);
    ajoute('respiration', rv, 0.03, 'partout', { respire: true });
    return {
      type: 'coeur',
      battements: bat,
      respiration: resp,
      couches,
      fc: (60 * bat.length) / DUREE,
    };
  }

  // Le passage de l’air : bruit coloré × débit
  function respirer(resp, spectre, r, t, insp, exp, filtre = (x) => x) {
    const br = bruit(spectre, r, t),
      o = vide();
    for (let i = 0; i < N; i++) {
      const [p, x] = phase(resp, i / FS);
      if (!p) continue;
      const d = Math.sin(Math.PI * (p === 1 ? x ** 0.85 : x ** 0.7)) ** 1.1;
      o[i] = br[i] * d * (p === 1 ? insp : exp) * filtre(1);
    }
    return o;
  }
  // Un sifflement : une note et ses harmoniques, qui glisse un peu
  function siffler(
    resp,
    r,
    t,
    {
      f,
      temps,
      de = 0.05,
      a = 0.9,
      glisse = -0.12,
      courbe = 0.06,
      voix = 1,
      harmoniques = [1, 0.25, 0.08],
      rauque = 0,
      air = 0.5,
    },
  ) {
    const o = vide(),
      ondule = bruit(
        [
          [2, 0],
          [6, 0],
          [12, -20],
        ],
        r,
      ),
      vent = bruit(
        [
          [f * 0.5, -10],
          [f, 0],
          [f * 1.8, -4],
          [f * 3, -20],
        ],
        r,
        t,
      ),
      sale = rauque
        ? bruit(
            [
              [60, 0],
              [160, 0],
              [220, -20],
            ],
            r,
          )
        : null;
    for (const c of resp)
      for (const te of temps) {
        const t0 = te === 1 ? c.debut : c.debut + c.insp + c.pause,
          l = te === 1 ? c.insp : c.exp;
        for (let v = 0; v < voix; v++) {
          const f0 = f * (voix > 1 ? [1, 1.31, 0.78, 1.62, 1.12][v] : 1) * (1 + 0.04 * gauss(r)),
            d = t0 + l * (de + (voix > 1 ? 0.25 * r() : 0)),
            e = t0 + l * (a - (voix > 1 ? 0.2 * r() : 0)),
            m = Math.round((e - d) * FS);
          const gl = glisse * (0.6 + 0.8 * r()),
            co = courbe * gauss(r);
          let ph = r() * 6;
          for (let k = 0, p = Math.round(d * FS); k < m; k++) {
            const x = k / m,
              q = (((p + k) % N) + N) % N;
            ph +=
              (6.28318 *
                f0 *
                t *
                (1 + gl * x + co * Math.sin(3.1416 * x) + 0.01 * ondule[(q + 9000 * v) % N]) *
                (sale ? 1 + rauque * 0.05 * sale[q] : 1)) /
              FS;
            let s = 0;
            for (let h = 0; h < harmoniques.length; h++)
              s += harmoniques[h] * Math.sin((h + 1) * ph + h);
            o[q] +=
              ((s + air * vent[q]) *
                Math.min(1, x / 0.14, (1 - x) / 0.18) *
                Math.max(0.15, 1 + 0.3 * ondule[(q + 5000 * v) % N]) *
                (sale ? 1 + rauque * 0.5 * sale[q] : 1)) /
              Math.sqrt(voix);
          }
        }
      }
    return o;
  }
  // Des crépitants : quand (0 à 1 dans le temps respiratoire), combien, durée des deux cycles
  function crepiter(resp, r, t, { temps, de, a, n, cd2, monte = false }) {
    const o = vide(),
      places = Array.from({ length: 24 }, () => r());
    for (const c of resp)
      for (const te of temps) {
        const t0 = te === 1 ? c.debut : c.debut + c.insp + c.pause,
          l = te === 1 ? c.insp : c.exp,
          m = Math.round(n * (0.85 + 0.3 * r()));
        for (let i = 0; i < m; i++) {
          let x = (places[i % 24] + 0.13 * gauss(r) + i / m) % 1;
          x = Math.abs(x);
          if (monte) x = x ** 0.55;
          const s = crepitement((cd2 * (0.8 + 0.45 * r())) / t);
          poser(o, s, t0 + l * (de + (a - de) * x), (0.35 + 0.9 * r() ** 2) * (r() < 0.5 ? -1 : 1));
        }
      }
    return o;
  }

  function poumon(c, r, hp) {
    const t = hp ? HP.poumon : 1,
      tg = hp ? HP.grave : 1;
    const resp = souffles(c.fr ?? 16, r, c.freine),
      couches = [];
    const ajoute = (nom, signal, gain, ou, plus = {}) =>
      couches.push({ nom, signal, gain, ou, ...plus });
    const m = c.murmure ?? {};
    ajoute(
      'murmure',
      respirer(resp, S.vesiculaire, r, t, 1, m.expiration ?? 0.42),
      0.14,
      'murmure',
      { respire: true },
    );
    for (const b of c.bruits ?? []) {
      const plus = { respire: true, toux: b.toux, anormal: true };
      if (b.type === 'crepitants')
        ajoute(
          'crépitants',
          crepiter(resp, r, t, {
            temps: [1],
            de: b.de ?? 0.5,
            a: b.a ?? 1.0,
            n: b.n ?? 16,
            cd2: b.cd2 ?? 0.0055,
            monte: true,
          }),
          0.42 * (b.force ?? 1),
          b.ou,
          plus,
        );
      if (b.type === 'gros')
        ajoute(
          'crépitants gros',
          crepiter(resp, r, t, { temps: [1, -1], de: 0.02, a: 0.6, n: b.n ?? 8, cd2: 0.0115 }),
          0.5 * (b.force ?? 1),
          b.ou,
          plus,
        );
      if (b.type === 'sibilants')
        ajoute(
          'sibilants',
          siffler(resp, r, t, {
            f: b.f ?? 420,
            temps: b.temps ?? [-1],
            voix: b.voix ?? 3,
            a: 0.95,
            glisse: -0.28,
            courbe: 0.1,
          }),
          0.13 * (b.force ?? 1),
          b.ou,
          plus,
        );
      if (b.type === 'ronchi')
        ajoute(
          'ronchi',
          siffler(resp, r, tg, {
            f: b.f ?? 125,
            temps: b.temps ?? [1, -1],
            glisse: 0.1,
            harmoniques: [0.7, 1, 0.8, 0.6, 0.4, 0.25, 0.15],
            rauque: 0.9,
            de: 0.1,
            a: 0.8,
          }),
          0.085 * (b.force ?? 1),
          b.ou,
          plus,
        );
      if (b.type === 'stridor')
        ajoute(
          'stridor',
          siffler(resp, r, t, {
            f: b.f ?? 540,
            temps: [1],
            glisse: 0.05,
            courbe: 0.16,
            air: 0.7,
            harmoniques: [1, 0.5, 0.22, 0.1],
            rauque: 0.4,
            de: 0.04,
            a: 0.97,
          }),
          0.13 * (b.force ?? 1),
          b.ou,
          plus,
        );
      if (b.type === 'cornage')
        ajoute(
          'cornage',
          siffler(resp, r, tg, {
            f: b.f ?? 190,
            temps: b.temps ?? [1],
            glisse: 0.08,
            harmoniques: [0.8, 1, 0.8, 0.55, 0.4, 0.25, 0.15],
            rauque: 1.1,
            de: 0.03,
            a: 0.97,
          }),
          0.1 * (b.force ?? 1),
          b.ou,
          plus,
        );
      if (b.type === 'tubaire')
        ajoute(
          'souffle tubaire',
          respirer(resp, S.tubaire, r, t, 1, 0.85),
          0.13 * (b.force ?? 1),
          b.ou,
          plus,
        );
      if (b.type === 'pleuretique')
        ajoute(
          'souffle pleurétique',
          respirer(resp, S.voile, r, t, 0.12, 0.8),
          0.13 * (b.force ?? 1),
          b.ou,
          plus,
        );
      if (b.type === 'frottement') {
        // Il gratte aux mêmes endroits à l’aller et au retour
        const o = vide(),
          br = bruit(
            [
              [80, -10],
              [160, -2],
              [280, 0],
              [420, -4],
              [700, -14],
            ],
            r,
            t,
          ),
          pl = Array.from({ length: 11 }, () => 0.25 + 0.6 * r()).sort((a, b) => a - b);
        for (const y of resp)
          for (const te of [1, -1])
            for (const x of pl) {
              const t0 =
                  te === 1 ? y.debut + y.insp * x : y.debut + y.insp + y.pause + y.exp * (1 - x),
                p = Math.round((t0 + 0.006 * gauss(r)) * FS),
                g = 0.5 + 0.9 * r(),
                h = Math.round(0.05 * FS);
              for (let k = 0; k < h; k++)
                o[(p + k) % N] +=
                  g *
                  br[(p + k) % N] *
                  Math.min(1, k / 20) *
                  Math.exp(-k / (0.013 * FS)) *
                  (0.6 + 0.4 * Math.sin((k / FS) * 520));
            }
        ajoute('frottement pleural', o, 0.55 * (b.force ?? 1), b.ou, plus);
      }
    }
    // le cœur, au loin
    const q = coeur({ fc: c.fc ?? 85 }, r, hp);
    {
      const s = vide();
      for (const k of q.couches)
        if (k.nom[0] === 'B') for (let i = 0; i < N; i++) s[i] += k.signal[i] * k.gain;
      ajoute('cœur au loin', s, 0.045, 'coeurAuLoin');
    }
    return { type: 'poumon', respiration: resp, battements: q.battements, couches };
  }

  // --- Le corps entier, vu de face : le cœur dans la poitrine, et des bulles qui remontent dans le ventre ---
  function entier(c, r, hp) {
    const o = vide(),
      t = hp ? 1.7 : 1;
    for (let q = 0; q < (c.gargouillis ?? 0); q++) {
      let x = r() * DUREE;
      const n = 3 + Math.floor(9 * r()),
        f = 130 + 260 * r();
      for (let i = 0; i < n; i++) {
        const l = Math.round((0.03 + 0.07 * r()) * FS),
          ff = f * (0.8 + 0.5 * r()) * t,
          m = 0.25 + 0.5 * r(),
          a = 0.4 + r(),
          s = new Float32Array(l);
        let ph = 0;
        for (let k = 0; k < l; k++) {
          const u = k / l;
          ph += (6.28318 * ff * (1 + m * u)) / FS;
          s[k] = Math.sin(ph) * Math.sin(3.1416 * u) ** 1.2;
        }
        poser(o, s, x, a);
        x += 0.04 + 0.16 * r();
      }
    }
    const q = coeur(c, r, hp);
    q.couches.push({ nom: 'gargouillis', signal: o, gain: 0.35, ou: 'ventre' });
    return q;
  }

  // --- Percussion : sonore (air et tissu), mate (liquide ou condensation), tympanique (air seul) ---
  function percuter(type, graine = 1, hp = false) {
    const t = hp ? 2.4 : 1,
      r = alea(graine),
      [f, d, h, b] = {
        sonore: [125, 0.045, [1, 0.5, 0.25], 0.35],
        mate: [165, 0.013, [1, 0.35, 0.1], 0.6],
        tympanique: [230, 0.11, [1, 0.28, 0.35, 0.12], 0.15],
      }[type];
    const o = new Float32Array(FS * 0.5);
    for (let i = 0; i < o.length; i++) {
      const x = i / FS;
      let s = 0;
      h.forEach(
        (a, k) =>
          (s +=
            a *
            Math.exp((-x * (1 + 0.6 * k)) / d) *
            Math.sin(6.28318 * f * (k + 1) * (1 + 0.013 * k) * t * x)),
      );
      o[i] = 0.55 * Math.min(1, x / 0.0015) * s + b * Math.exp(-x / 0.004) * (r() * 2 - 1) * 0.5;
    }
    return o;
  }

  // Le bruit de fond du stéthoscope : la peau, la main
  let frottis;
  const fond = (r) => ({
    nom: 'fond',
    signal: (frottis ??= bruit(S.fond, r)),
    gain: 0.006,
    ou: 'partout',
  });

  function tirer(cas, graine = 1, { hautParleur = false } = {}) {
    const r = alea(graine),
      c = typeof cas.tirer === 'function' ? cas.tirer((a, b) => a + (b - a) * r(), r) : cas;
    const o = ({ poumon, entier }[c.type] ?? coeur)(c, r, hautParleur);
    o.couches.push(fond(r));
    o.reglages = c;
    return o;
  }
  // Mélange entendu en un point : gains(couche) rend le volume de chaque couche
  function melanger(o, gains = () => 1) {
    const s = new Float32Array(N);
    for (const c of o.couches) {
      const g = c.gain * gains(c);
      if (g > 0.0005) for (let i = 0; i < N; i++) s[i] += g * c.signal[i];
    }
    return s;
  }
  return { FS, N, DUREE, tirer, melanger, percuter, S, bruit, alea, phase };
})();
if (typeof module !== 'undefined') module.exports = SONS;
