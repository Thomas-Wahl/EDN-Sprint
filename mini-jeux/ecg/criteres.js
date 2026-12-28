'use strict';

// Lire un tracé comme un médecin : seulement ce que montrent les courbes et l’enchaînement des ondes,
// jamais les réglages. Chaque signe suit un seuil publié :
//   blocs et hémiblocs : AHA/ACCF/HRS 2009 ; sus-décalage et onde Q : 4e définition universelle de
//   l’infarctus (2018) ; hypertrophies, QT, PR : collège de cardiologie, item 231.
// Entre « oui » et « non » reste une zone grise (null) : un tracé qui y tombe n’est jamais montré.
ECG.lire = (coeur, de = 0, a = 10) => {
  const { derivations: D, projeter } = ECG,
    m = coeur.mesures(de, a),
    battements = coeur.battements.filter((b) => b.t >= de && b.t + b.qt <= a),
    ondes = coeur.ondes.filter((o) => o.debut >= de && o.debut < a),
    ventriculaire = (b) => b.origine === 'droit' || b.origine === 'gauche',
    fond = battements.filter((b) => !ventriculaire(b)),
    lu = fond.length * 2 >= battements.length ? fond : battements,
    principal = lu[lu.length >> 1],
    d = {};
  if (principal) {
    const vecteur = coeur.battementSeul(principal),
      { t, qrs, qt } = principal,
      pas = 0.002,
      n = Math.round(qt / pas),
      j = Math.round(qrs / pas),
      points = Array.from({ length: n + 1 }, (_, i) => vecteur(t + i * pas));
    for (const nom of D) {
      const y = points.map((v) => projeter(nom, v));
      d[nom] = ondesDe(y, j, pas);
    }
  }
  // De la première déflexion à la dernière : Q, R, S, R’.
  function ondesDe(y, j, pas) {
    const o = { q: 0, dureeQ: 0, r: 0, s: 0, r2: 0, r2Duree: 0 },
      pics = [];
    let i = 0;
    while (i <= j) {
      const signe = Math.sign(y[i]);
      let k = i,
        sommet = i;
      while (k <= j && Math.sign(y[k]) === signe) {
        if (Math.abs(y[k]) > Math.abs(y[sommet])) sommet = k;
        k++;
      }
      if (Math.abs(y[sommet]) >= 0.03)
        pics.push({ v: y[sommet], debut: i * pas, duree: (k - i) * pas, a: sommet * pas });
      i = Math.max(k, i + 1);
    }
    const premier = pics.findIndex((p) => p.v > 0);
    if (premier < 0 && pics.length) {
      o.q = Math.min(...pics.map((p) => p.v));
      o.dureeQ = pics.reduce((x, p) => x + p.duree, 0);
      o.qs = true;
    } else if (pics.length) {
      if (premier > 0) {
        o.q = pics[premier - 1].v;
        o.dureeQ = pics[premier - 1].duree;
      }
      o.r = pics[premier].v;
      o.sommetR = pics[premier].a;
      for (const p of pics.slice(premier + 1))
        if (p.v < o.s) {
          o.s = p.v;
          o.dureeS = p.duree;
        } else if (p.v > o.r2) {
          o.r2 = p.v;
          o.r2Duree = p.duree;
        }
    }
    o.pic = pics.length ? Math.max(...pics.map((p) => Math.abs(p.v))) : 0;
    o.aire = y.slice(0, j + 1).reduce((x, v) => x + v, 0) * pas;
    o.j = y[j];
    o.j60 = y[Math.min(y.length - 1, j + Math.round(0.06 / pas))];
    const apres = y.slice(Math.min(y.length - 1, j + Math.round(0.08 / pas)));
    o.tMax = Math.max(0, ...apres);
    o.tMin = Math.min(0, ...apres);
    // La dernière bosse nette donne le sens de l’onde T.
    o.t = o.tMax > -o.tMin ? o.tMax : o.tMin;
    const fin = y.slice(Math.round(y.length * 0.62));
    o.tFin = Math.max(...fin) > -Math.min(...fin) ? Math.max(...fin) : Math.min(...fin);
    // Largeur de T à mi-hauteur
    const h = Math.abs(o.t) / 2;
    o.tLargeur =
      apres.filter((v) => Math.sign(v) === Math.sign(o.t) && Math.abs(v) > h).length * pas;
    return o;
  }
  // L’onde P du sinus, lue seule.
  const ondeP = ondes.filter((o) => o.genre === 'P' && o.origine === 'sinus'),
    p = {};
  if (ondeP.length) {
    const o = ondeP[ondeP.length >> 1],
      v = coeur.ondeSeule(o),
      points = Array.from({ length: 61 }, (_, i) => v(o.debut + ((o.fin - o.debut) * i) / 60));
    for (const nom of D) {
      const y = points.map((x) => projeter(nom, x));
      p[nom] = { max: Math.max(0, ...y), min: Math.min(0, ...y) };
      p[nom].fin = Math.min(...y.slice(25));
      p[nom].dureeNegative = (y.filter((x) => x < -0.02).length * (o.fin - o.debut)) / 60;
    }
    p.duree = o.fin - o.debut;
  }
  return { ...m, d, p, battements, ondes, ondesP: ondeP, principal };
};

// Les signes : vrai, faux, ou null dans la zone grise.
ECG.signes = (l) => {
  const { d, p } = l,
    seuil = (x, non, oui) =>
      x === null || x === undefined ? false : x >= oui ? true : x <= non ? false : null,
    dessous = (x, oui, non) =>
      x === null || x === undefined ? false : x <= oui ? true : x >= non ? false : null,
    // Deux dérivations voisines : la définition de l’infarctus le demande.
    voisines = [
      ['V1', 'V2'],
      ['V2', 'V3'],
      ['V3', 'V4'],
      ['V4', 'V5'],
      ['V5', 'V6'],
      ['aVL', 'D1'],
      ['D2', 'aVF'],
      ['aVF', 'D3'],
      ['D2', 'D3'],
      ['D1', 'V6'],
      ['V5', 'D1'],
    ],
    et = (x, y) => (x === false || y === false ? false : x === null || y === null ? null : true),
    ou = (liste) => (liste.includes(true) ? true : liste.includes(null) ? null : false),
    paires = (lire) => ou(voisines.map(([a, b]) => et(lire(a), lire(b)))),
    s = {};
  // Rythme
  s.tachycardie = seuil(l.frequence, 100, 104);
  s.bradycardie = dessous(l.frequence, 50, 58);
  s.irregulier = !l.regulier;
  s.sansP = l.ondesP.length === 0;
  s.prLong = seuil(l.pr, 200, 215);
  s.prCourt = dessous(l.pr, 115, 122);
  s.qrsLarge = seuil(l.qrs, 119, 124);
  s.qrsInter = l.qrs >= 102 && l.qrs <= 119 ? true : l.qrs <= 100 || l.qrs >= 120 ? false : null;
  // Au-delà de 470 et en deçà de 440, homme et femme ont la même réponse.
  s.qtLong = seuil(l.qtc, 442, 472);
  s.qtCourt = dessous(l.qtc, 345, 360);
  // De -90 à 180 : ni gauche ni droit, l’axe est dit extrême.
  s.axeExtreme = l.axe === null ? false : l.axe < -92 ? true : l.axe >= -86 ? false : null;
  s.axeGauche = dessous(l.axe, -36, -28);
  s.axeTresGauche = dessous(l.axe, -46, -42);
  s.axeDroit = seuil(l.axe, 90, 97);
  if (!l.principal) return s;
  // Oreillettes
  if (!s.sansP) {
    s.pLarge = seuil(p.duree, 0.115, 0.124);
    s.pHaute = seuil(p.D2.max, 0.22, 0.26);
  }
  // Ventricules
  s.sokolow = seuil(-Math.min(d.V1.s, d.V1.q) + Math.max(d.V5.r, d.V6.r), 3.3, 3.7);
  s.cornell = seuil(d.aVL.r - Math.min(d.V3.s, d.V3.q), 1.95, 2.9);
  const rV1 = Math.max(d.V1.r, d.V1.r2),
    sV1 = -Math.min(d.V1.s, d.V1.q);
  s.grandRV1 = seuil(rV1 / Math.max(0.05, sV1), 0.8, 1.1);
  s.aspectDroit = et(
    seuil(d.V1.r2 || (sV1 < 0.1 ? d.V1.r : 0), 0.08, 0.15),
    et(seuil(-d.D1.s, 0.05, 0.12), seuil(-d.V6.s, 0.05, 0.12)),
  );
  s.aspectGauche = et(
    et(seuil(d.D1.r, 0.2, 0.3), seuil(d.V6.r, 0.2, 0.3)),
    et(
      et(dessous(-d.D1.q, 0.03, 0.06), dessous(-d.V6.q, 0.03, 0.06)),
      seuil(sV1 / Math.max(0.05, rV1), 2, 3),
    ),
  );
  // Sans onde q latérale et sans bloc, un cœur normal peut avoir cet aspect : la durée tranche.
  s.blocGauche = et(s.qrsLarge, s.aspectGauche);
  s.microvoltage = dessous(
    Math.max(
      ...['D1', 'D2', 'D3', 'aVL', 'aVF', 'aVR'].map(
        (x) => Math.max(d[x].r, d[x].r2) - Math.min(d[x].s, d[x].q),
      ),
    ),
    0.48,
    0.55,
  );
  // ST : point J
  const sus = (x) =>
    x === 'V2' || x === 'V3' ? seuil(d[x].j, 0.15, 0.26) : seuil(d[x].j, 0.07, 0.105);
  s.sus = Object.fromEntries(Object.keys(d).map((x) => [x, sus(x)]));
  s.susDecalage = paires(sus);
  s.sousDecalage = paires((x) => dessous(Math.max(d[x].j, d[x].j60), -0.055, -0.035));
  s.sous = Object.fromEntries(
    Object.keys(d).map((x) => [x, dessous(Math.max(d[x].j, d[x].j60), -0.055, -0.035)]),
  );
  // T : négative là où elle doit être positive (deux dérivations voisines à grande onde R)
  const negative = (x) =>
    x === 'V1' || x === 'D3' || x === 'aVR' ? false : dessous(d[x].tFin, -0.1, -0.03);
  s.tNegatives = paires(negative);
  s.tPlates = ['D2', 'V4', 'V5', 'V6'].every((x) => Math.abs(d[x].t) < 0.12);
  s.tPointues = et(
    seuil(Math.max(d.V2.t, d.V3.t, d.V4.t), 0.75, 0.9),
    dessous(d.V3.tLargeur, 0.112, 0.125),
  );
  // Q de nécrose : 30 ms et 1 mm, ou QS, dans deux dérivations voisines ; en V2 et V3, 20 ms suffisent.
  const q = (x) =>
    x === 'V1' || x === 'aVR'
      ? false
      : x === 'V2' || x === 'V3'
        ? et(seuil(d[x].dureeQ, 0.004, 0.022), seuil(-d[x].q, 0.03, 0.05))
        : et(seuil(d[x].dureeQ, 0.022, 0.032), seuil(-d[x].q, 0.07, 0.1));
  s.q = Object.fromEntries(Object.keys(d).map((x) => [x, q(x)]));
  s.qNecrose = paires(q);
  return s;
};
