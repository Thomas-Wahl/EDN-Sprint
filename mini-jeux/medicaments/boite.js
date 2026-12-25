'use strict';

// Dessins partagés par les jeux de médicaments : la formule développée et les noms commerciaux.
// « c » est le contexte 2D du jeu. À charger après formules.js et marques.js.

const police = (c, px, gras = 700) => (c.font = `${gras} ${px}px system-ui, sans-serif`);

// Formule développée (formules.js), centrée dans un cadre ; « part » : fraction déjà tracée.
function dessinerFormule(c, nom, { x, y, l, h }, { part = 1, trait, atomes = trait, alpha = 1 }) {
  const f = formules[nom];
  if (!f || alpha <= 0) return;
  const s = Math.min(34, l / (f.l + 1.9), h / (f.h + 1.6)), // une marge pour les atomes du bord
    n = Math.ceil(f.t.length * part);
  c.save();
  c.translate(x, y);
  c.globalAlpha = alpha;
  c.strokeStyle = trait;
  c.fillStyle = atomes;
  c.lineWidth = Math.max(1.3, s * 0.075);
  c.lineCap = 'round';
  c.beginPath();
  for (const [a, b, d, e] of f.t.slice(0, n)) {
    c.moveTo(a * s, b * s);
    c.lineTo(d * s, e * s);
  }
  c.stroke();
  police(c, s * 0.5, 600);
  c.textBaseline = 'middle';
  for (const [a, b, symbole, hydrogenes, cote, rang] of f.a) {
    if (rang >= n) continue;
    c.textAlign = 'center';
    c.fillText(symbole, a * s, b * s);
    if (!hydrogenes) continue;
    const bord = (c.measureText(symbole).width / 2) * [1, -1, 0, 0][cote];
    c.textAlign = ['left', 'right', 'center', 'center'][cote];
    c.fillText(hydrogenes, a * s + bord, b * s + [0, 0, -0.44, 0.44][cote] * s);
  }
  c.restore();
}

// Noms commerciaux d’un médicament, du plus délivré au moins délivré, avec leur corps en pixels :
// la taille de chacun suit sa part des boîtes délivrées (marques.js).
const marquesDe = (nom, base, mini) =>
  Object.entries(marques[nom] ?? {})
    .sort((a, b) => b[1] - a[1])
    .map(([marque, part], i, toutes) => [
      marque.toUpperCase(),
      Math.max(mini, base * (part ? Math.sqrt(part / toutes[0][1]) : 0.65)),
    ]);
