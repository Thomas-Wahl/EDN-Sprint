'use strict';

// Le papier de l’électrocardiogramme : 25 millimètres par seconde, 10 millimètres par millivolt.
// Il ne fait que dessiner des signaux et dire quelle dérivation et quel instant sont sous le doigt.
//
//   const papier = ECG.papier(canvas);
//   papier.montrer(trace);            // ce que rend ECG.tracer
//   papier.montrer(trace, { derivations: ['D2', 'V2'], colonnes: 1, duree: 5, longue: null });
//   papier.ou(x, y);                  // { derivation, t, rang } ou null ; « rang » : la case touchée
//   papier.marquer([{ derivation, de, a, couleur, rang }]); // « rang » : dans cette case seulement
//   papier.curseur(t);                // l’instant que l’on entend, sur la dérivation longue
//   papier.loupe({ x, y, texte });    // au-dessus du doigt ; sans argument, elle disparaît
ECG.papier = (toile, { teinte = 350, fond = '#070b16', encre = '#e8edf8' } = {}) => {
  const c = toile.getContext('2d');
  let trace = null,
    marques = [],
    disposition = {},
    lu = null,
    loupe = null,
    cases = [], // { derivation, x, y, l, h, de, a } : une dérivation, de l’instant « de » à « a »
    mm = 4, // pixels par millimètre
    largeur = 0,
    hauteur = 0;

  // Quatre colonnes de 2,5 secondes et D2 en longueur, comme sur le papier ; deux colonnes debout.
  function ranger() {
    const debout = largeur < 620 || largeur < hauteur * 0.9,
      {
        derivations = ECG.derivations,
        colonnes = debout ? 2 : 4,
        duree = debout ? 5 : trace.duree,
        longue = 'D2',
      } = disposition,
      lignes = Math.ceil(derivations.length / colonnes),
      part = duree / colonnes;
    mm = largeur / (duree * 25);
    const h = hauteur / (lignes + +!!longue);
    // Les colonnes se suivent dans le temps, comme sur un vrai enregistrement.
    cases = derivations.map((derivation, i) => {
      const colonne = Math.floor(i / lignes),
        de = colonne * part;
      return {
        derivation,
        x: colonne * part * 25 * mm,
        y: (i % lignes) * h,
        l: part * 25 * mm,
        h,
        de,
        a: de + part,
      };
    });
    if (longue)
      cases.push({
        derivation: longue,
        longue: true,
        x: 0,
        y: lignes * h,
        l: largeur,
        h,
        de: 0,
        a: duree,
      });
    cases.forEach((k, i) => (k.rang = i));
  }
  const milieu = (k) => k.y + k.h * 0.58;
  const ici = (k, t) => k.x + (t - k.de) * 25 * mm;

  function quadrille() {
    c.fillStyle = fond;
    c.fillRect(0, 0, largeur, hauteur);
    for (const [pas, alpha] of [
      [mm, 0.16],
      [5 * mm, 0.42],
    ]) {
      if (pas < 2.4) continue;
      c.strokeStyle = `hsl(${teinte} 60% 42% / ${alpha})`;
      c.lineWidth = 1;
      c.beginPath();
      for (let x = 0.5; x < largeur; x += pas) (c.moveTo(x, 0), c.lineTo(x, hauteur));
      for (let y = 0.5; y < hauteur; y += pas) (c.moveTo(0, y), c.lineTo(largeur, y));
      c.stroke();
    }
  }
  function dessiner() {
    if (!trace || !largeur) return;
    peindre();
    if (!loupe) return;
    // Au-dessus du doigt, ou au-dessous quand il touche le haut du papier.
    const r = Math.min(74, largeur * 0.22),
      { x, y, texte } = loupe,
      cx = Math.max(r + 4, Math.min(largeur - r - 4, x)),
      cy = y - r - 40 > r * 0.4 ? Math.max(r + 4, y - r - 40) : y + r + 46;
    c.save();
    c.beginPath();
    c.arc(cx, cy, r, 0, 7);
    c.clip();
    c.translate(cx, cy);
    c.scale(2.3, 2.3);
    c.translate(-x, -y);
    peindre();
    c.restore();
    c.strokeStyle = '#c6d3ed';
    c.lineWidth = 2.5;
    c.beginPath();
    c.arc(cx, cy, r, 0, 7);
    c.stroke();
    if (!texte) return;
    c.font = '750 15px system-ui, sans-serif';
    c.textAlign = 'center';
    c.textBaseline = 'middle';
    c.lineWidth = 5;
    c.strokeStyle = fond;
    c.strokeText(texte, cx, cy + r - 14);
    c.fillStyle = '#ffd9a3';
    c.fillText(texte, cx, cy + r - 14);
    c.textAlign = 'start';
  }
  function peindre() {
    quadrille();
    for (const { derivation, de, a, couleur = '#ffb45c', rang } of marques)
      for (const k of cases) {
        if (k.derivation !== derivation || a <= k.de || de >= k.a) continue;
        if (rang !== undefined && rang !== k.rang && !(rang === 'longue' && k.longue)) continue;
        const g = ici(k, Math.max(de, k.de)),
          d = ici(k, Math.min(a, k.a));
        c.fillStyle = couleur + '38';
        c.beginPath();
        c.roundRect(g - 2, k.y + k.h * 0.06, d - g + 4, k.h * 0.88, 6);
        c.fill();
      }
    c.lineJoin = 'round';
    for (const k of cases) {
      const y = trace.signaux[k.derivation],
        f = trace.cadence,
        fin = Math.min(y.length - 1, Math.floor(k.a * f)),
        base = milieu(k);
      c.save();
      c.beginPath();
      // Une grande onde R peut déborder sur la ligne du dessus, comme sur le papier.
      c.rect(k.x, Math.max(0, k.y - k.h * 0.5), k.l, k.h * 1.9);
      c.clip();
      c.strokeStyle = encre;
      c.lineWidth = Math.max(1.3, mm * 0.32);
      c.beginPath();
      for (let i = Math.ceil(k.de * f); i <= fin; i++)
        c.lineTo(ici(k, i / f), base - y[i] * 10 * mm);
      c.stroke();
      c.restore();
      c.font = `700 ${Math.max(11, Math.min(16, 3.4 * mm))}px system-ui, sans-serif`;
      c.textBaseline = 'top';
      c.lineWidth = 4;
      c.strokeStyle = fond;
      c.strokeText(k.derivation, k.x + 5, k.y + 4);
      c.fillStyle = '#9fb0d0';
      c.fillText(k.derivation, k.x + 5, k.y + 4);
    }
    if (lu !== null)
      for (const k of cases) {
        if (!k.longue || lu < k.de || lu > k.a) continue;
        c.fillStyle = '#ffffff55';
        c.fillRect(ici(k, lu) - 1.5, k.y, 3, k.h);
      }
  }
  function mesurer() {
    const cadre = toile.getBoundingClientRect(),
      dpr = Math.min(3, window.devicePixelRatio || 1);
    if (!cadre.width || !cadre.height) return;
    largeur = cadre.width;
    hauteur = cadre.height;
    toile.width = Math.round(largeur * dpr);
    toile.height = Math.round(hauteur * dpr);
    c.setTransform(dpr, 0, 0, dpr, 0, 0);
    if (trace) ranger();
    dessiner();
  }
  new ResizeObserver(mesurer).observe(toile);

  return {
    montrer(nouveau, nouvelle = {}) {
      trace = nouveau;
      disposition = nouvelle;
      marques = [];
      lu = loupe = null;
      if (largeur) ranger();
      dessiner();
    },
    marquer(liste) {
      marques = liste;
      dessiner();
    },
    ou(x, y) {
      const k = cases.find((k) => x >= k.x && x < k.x + k.l && y >= k.y && y < k.y + k.h);
      return k && { derivation: k.derivation, t: k.de + (x - k.x) / (25 * mm), rang: k.rang };
    },
    curseur(t) {
      lu = t;
      dessiner();
    },
    loupe(nouvelle = null) {
      loupe = nouvelle;
      dessiner();
    },
    get cases() {
      return cases;
    },
    get millimetre() {
      return mm;
    },
  };
};
