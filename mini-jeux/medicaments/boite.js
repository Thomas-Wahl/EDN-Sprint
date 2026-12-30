'use strict';

// Dessins partagés par les jeux de médicaments : la formule développée et les noms commerciaux.
// « c » est le contexte 2D du jeu. À charger après formules.js et marques.js.

// Contenu d’un jeu, une entrée par famille de médicaments (dossier contenu/). L’adresse choisit la famille,
// par exemple « le-tri.html?famille=sang » ; sans rien, c’est « Tension et cœur ».
const contenus = {};
const famille = () => {
  const f =
    new URLSearchParams(location.search).get('famille') ?? document.documentElement.dataset.famille;
  return contenus[f] ? f : 'tension';
};
// Rend le contenu de la famille et met la page à la couleur et à l’emblème de sa matière.
function choisirFamille() {
  const contenu = contenus[famille()],
    { hue, emblem } = themes[contenu.matiere];
  document.documentElement.style.setProperty('--subject-hue', hue);
  document.documentElement.dataset.matiere = contenu.matiere;
  document.querySelector('.badge path').setAttribute('d', marks[emblem]);
  Object.assign(marques, marquesDeFamille[famille()]);
  // Le décor animé de la matière ; à défaut, le pouls.
  return { ...contenu, animer: fonds[contenu.matiere] ?? tracerPouls };
}
// Clé de la progression sur l’écran « Mini-jeux » : « le-tri », « le-tri-sang »…
const nomDuBilan = (jeu) => (famille() === 'tension' ? jeu : `${jeu}-${famille()}`);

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
// la taille de chacun suit sa part des boîtes délivrées (marques.js). « ecstasy » : un nom de rue, entre guillemets,
// n’est ni en capitales ni suivi de ®.
const marquesDe = (nom, base, mini) =>
  Object.entries(marques[nom] ?? {})
    .sort((a, b) => b[1] - a[1])
    .map(([marque, part], i, toutes) => [
      marque[0] === '«' ? marque : marque.toUpperCase(),
      // Un nom sans chiffre est le plus petit, ou de taille moyenne s’il est seul.
      Math.max(mini, base * (toutes[0][1] ? Math.sqrt(part / toutes[0][1]) : 0.65)),
      marque[0] === '«' ? '' : '®',
    ]);

// Ce que c’est, à côté des marques, quand le même nom existe en comprimé et en gouttes : « collyre », « perfusion ».
const ecrireForme = (forme, px) =>
  forme ? `<span class="forme" data-px="${px}">${forme}</span>` : '';

// Écrit le nom et les marques sur le bandeau d’une boîte (éléments « dci » et « noms »).
function ecrireBoite(dci, noms, nom, forme) {
  dci.textContent = nom;
  noms.innerHTML =
    ecrireForme(forme, 14) +
    marquesDe(nom, 19, 12)
      .map(([marque, px, r]) => `<span data-px="${px}">${marque}<sup>${r}</sup></span>`)
      .join('');
  ajusterBoite(dci, noms);
}
// Resserre le nom, puis les marques, pour tenir sur le bandeau ; les tailles relatives restent les mêmes.
function ajusterBoite(dci, noms) {
  dci.style.fontSize = dci.style.whiteSpace = '';
  if (dci.scrollWidth > dci.clientWidth) {
    const px = parseFloat(getComputedStyle(dci).fontSize) * (dci.clientWidth / dci.scrollWidth);
    dci.style.fontSize = `${Math.floor(px * 10) / 10}px`;
    // Trois molécules dans la même boîte : deux lignes plutôt que des lettres minuscules.
    if (px < 10) {
      dci.style.fontSize = '11.5px';
      dci.style.whiteSpace = 'normal';
    }
  }
  const marques = [...noms.children],
    deborde = () =>
      noms.scrollWidth > noms.clientWidth ||
      noms.scrollHeight > Math.min(48, noms.clientHeight + 1);
  for (const x of marques) x.hidden = false;
  for (let echelle = 1; ;) {
    for (const x of marques) x.style.fontSize = `${x.dataset.px * echelle}px`;
    if (echelle < 0.56 || !deborde()) break;
    echelle -= 0.05;
    // Sur une très petite boîte, le nom le moins courant s’efface plutôt que de devenir illisible.
    if (marques.length > 1 && marques.at(-1).dataset.px * echelle < 8.5) {
      marques.pop().hidden = true;
      echelle = 1;
    }
  }
}

// Décor commun : le ciel et les rails de la piste du jeu principal, à la teinte de la matière. « objets »
// dessine ce qui est posé sur l’horizon. Rend une image, peinte une fois par taille d’écran.
function peindreDecor(L, H, d, teinte, objets) {
  const fond = document.createElement('canvas');
  fond.width = Math.ceil(L * d);
  fond.height = Math.ceil(H * d);
  const p = fond.getContext('2d'),
    u = H / 220,
    rail = 177 * u,
    voile = (a) => `hsl(${teinte} 83% 77% / ${a})`;
  p.scale(d, d);
  const ciel = p.createLinearGradient(0, 0, 0, H);
  ciel.addColorStop(0, `hsl(${teinte} 53% 19%)`);
  ciel.addColorStop(1, `hsl(${teinte} 40% 7%)`);
  p.fillStyle = ciel;
  p.fillRect(0, 0, L, H);
  const terre = p.createLinearGradient(0, rail, 0, H);
  terre.addColorStop(0, `hsl(${teinte} 52% 21%)`);
  terre.addColorStop(1, '#080d1a');
  p.fillStyle = terre;
  p.fillRect(0, rail, L, H - rail);
  p.lineJoin = 'round';
  p.lineWidth = 1.2;
  p.strokeStyle = voile(0.18);
  p.beginPath();
  for (let x = -40 * u; x < L + 40 * u; x += 40 * u) {
    p.moveTo(x, H);
    p.lineTo(x + 41 * u, rail);
  }
  p.stroke();
  objets(p, u, rail);
  p.strokeStyle = voile(0.7);
  p.lineWidth = 1.8;
  p.beginPath();
  p.moveTo(0, rail);
  p.lineTo(L, rail);
  p.moveTo(0, 212 * u);
  p.lineTo(L, 212 * u);
  p.stroke();
  return fond;
}
// Flacons de l’officine, alignés sur l’horizon.
function flacons(p, u, rail, L, teinte) {
  const formes = [
    [34, 46, 'M4 46V16q0-6 6-6V4h14v6q6 0 6 6v30ZM4 24h26M4 38h26M8 0h18v5H8Z'], // bocal
    [24, 60, 'M3 60V26q0-7 6-9V6h6v11q6 2 6 9v34ZM3 34h18M3 50h18M7 0h10v7H7Z'], // flacon
    [42, 34, 'M3 6h36q-1 28-14 28h-8Q4 34 3 6ZM0 0h42v7H0ZM30-14 22 14'], // mortier
    [30, 40, 'M0 40V6h30v34ZM0 14h30M11 27h8m-4-4v8'], // boîte
    [30, 38, 'M10 0h10v14l10 20q1 4-4 4H4q-5 0-4-4l10-20ZM6 26h18'], // fiole
  ];
  let x = 14 * u;
  for (let i = 0; x < L; i++) {
    const [l, h, dessin] = formes[(i * 3) % formes.length],
      chemin = new Path2D(dessin);
    p.save();
    p.translate(x, rail - h * u);
    p.scale(u, u);
    p.fillStyle = `hsl(${teinte} 37% 16%)`;
    p.fill(chemin);
    p.strokeStyle = `hsl(${teinte} 46% 36%)`;
    p.stroke(chemin);
    p.restore();
    x += (l + 18) * u;
  }
}
// Le tracé d’ECG traverse la scène : un QRS par temps fort passe au point « centre ».
function tracerPouls(c, { L, H, teinte, centre }, battue, bat) {
  const y = H * 0.4,
    haut = H * 0.2,
    periode = Math.max(190, H * 0.8),
    bosse = (p, milieu, large, h) => h * Math.exp(-(((p - milieu) / large) ** 2));
  c.beginPath();
  for (let x = 0; x <= L; x += 2) {
    const p = ((((x - centre) / periode + battue / 2 + 0.5) % 1) + 1) % 1,
      onde =
        bosse(p, 0.3, 0.035, 0.16) +
        bosse(p, 0.462, 0.012, -0.16) +
        bosse(p, 0.5, 0.016, 1) +
        bosse(p, 0.54, 0.014, -0.3) +
        bosse(p, 0.72, 0.05, 0.26);
    c.lineTo(x, y - haut * onde);
  }
  c.lineJoin = 'round';
  c.strokeStyle = `hsl(${teinte} 83% 77% / ${0.14 + bat * 0.14})`;
  c.lineWidth = 7;
  c.stroke();
  c.strokeStyle = `hsl(${teinte} 83% 77% / .6)`;
  c.lineWidth = 1.8;
  c.stroke();
}
// Des globules rouges passent dans un vaisseau, un cran par temps.
function tracerSang(c, { L, H, teinte }, battue, bat) {
  const y = H * 0.4,
    rayon = H * 0.17,
    pas = Math.max(64, H * 0.2),
    // L’avancée suit le pouls : un élan sur le temps, puis presque rien.
    avance = Math.floor(battue) + 1 - (1 - (battue % 1)) ** 3;
  c.strokeStyle = `hsl(${teinte} 83% 77% / ${0.35 + bat * 0.25})`;
  c.lineWidth = 2;
  c.beginPath();
  for (const cote of [-1, 1]) {
    c.moveTo(0, y + cote * (rayon + bat * 3));
    c.lineTo(L, y + cote * (rayon + bat * 3));
  }
  c.stroke();
  const n = Math.ceil(L / pas) + 2;
  for (let i = 0; i < n; i++) {
    // Chaque globule garde sa place dans le courant : son rang ne change pas quand il avance.
    const rang = i - Math.floor(avance * 0.5),
      hasard = (k) => Math.abs(Math.sin(rang * 12.99 + k * 78.23) * 43758.55) % 1,
      x = (i - 1 + ((avance * 0.5) % 1) + hasard(1) * 0.5) * pas,
      r = rayon * (0.24 + hasard(2) * 0.1);
    c.save();
    c.translate(x, y + (hasard(3) - 0.5) * rayon * 1.2);
    c.rotate(hasard(4) * 3 + battue * 0.12);
    c.beginPath();
    c.ellipse(0, 0, r, r * (0.55 + hasard(5) * 0.4), 0, 0, 7);
    c.fillStyle = `hsl(${teinte} 60% 42% / .55)`;
    c.fill();
    c.stroke();
    c.beginPath();
    c.ellipse(0, 0, r * 0.45, r * 0.25, 0, 0, 7);
    c.stroke();
    c.restore();
  }
}
// Une colonne vertébrale ondule d’un bord à l’autre, une demi-vague par temps fort.
function tracerColonne(c, { L, H, teinte }, battue, bat) {
  const pas = Math.max(46, H * 0.15),
    haut = H * 0.13,
    avance = Math.floor(battue) + 1 - (1 - (battue % 1)) ** 3,
    vague = (x) => H * 0.4 + H * 0.11 * Math.sin((x / H) * 2.2 - avance * 0.8);
  c.lineJoin = 'round';
  for (let x = -pas / 2; x < L + pas; x += pas) {
    const y = vague(x),
      l = pas * 0.7;
    c.save();
    c.translate(x, y);
    c.rotate(Math.atan2(vague(x + 4) - vague(x - 4), 8));
    // Corps de la vertèbre, taille fine, puis l’épine en dessous et le disque à droite.
    c.beginPath();
    c.moveTo(-l / 2, -haut / 2);
    c.quadraticCurveTo(0, -haut * 0.36, l / 2, -haut / 2);
    c.lineTo(l / 2, haut / 2);
    c.quadraticCurveTo(0, haut * 0.36, -l / 2, haut / 2);
    c.closePath();
    c.fillStyle = `hsl(${teinte} 40% 30% / .4)`;
    c.fill();
    c.strokeStyle = `hsl(${teinte} 83% 77% / ${0.3 + bat * 0.25})`;
    c.lineWidth = 2;
    c.moveTo(-l * 0.2, haut * 0.62);
    c.lineTo(-l * 0.05, haut * (1.02 + bat * 0.05));
    c.lineTo(l * 0.22, haut * 0.98);
    c.lineTo(l * 0.24, haut * 0.62);
    c.stroke();
    c.beginPath();
    c.ellipse(pas / 2, 0, pas * 0.07, haut * (0.36 + bat * 0.05), 0, 0, 7);
    c.stroke();
    c.restore();
  }
}
// Un capteur de glucose : un point par temps, entre les deux bornes de la zone à viser, une bosse par repas.
function tracerGlycemie(c, { L, H, teinte }, battue, bat) {
  const pas = Math.max(15, H * 0.045),
    haut = H * 0.26,
    bas = H * 0.54,
    avance = battue * 2,
    // Une courbe de plusieurs bosses, qui ne se répète pas à l’identique ; elle sort parfois de la zone.
    y = (k) =>
      H * 0.42 -
      H * 0.12 * (Math.sin(k * 0.26) + 0.45 * Math.sin(k * 0.11 + 1) + 0.2 * Math.sin(k * 0.7));
  c.fillStyle = `hsl(${teinte} 60% 45% / .13)`;
  c.fillRect(0, haut, L, bas - haut);
  c.strokeStyle = `hsl(${teinte} 83% 77% / ${0.3 + bat * 0.2})`;
  c.lineWidth = 1.6;
  c.setLineDash([9, 8]);
  c.beginPath();
  for (const b of [haut, bas]) {
    c.moveTo(0, b);
    c.lineTo(L, b);
  }
  c.stroke();
  c.setLineDash([]);
  const n = Math.ceil(L / pas) + 1,
    debut = Math.floor(avance);
  c.fillStyle = `hsl(${teinte} 83% 77% / .75)`;
  c.beginPath();
  for (let i = 0; i < n; i++) {
    const x = L - (i + (avance % 1)) * pas,
      r = i === 0 ? 3 + bat * 4 : 2.6;
    c.moveTo(x + r, y(debut - i));
    c.arc(x, y(debut - i), r, 0, 7);
  }
  c.fill();
}
// Un réseau de neurones glisse lentement ; à chaque temps, un signal part d’une cellule et court vers la suivante.
function tracerNeurones(c, { L, H, teinte }, battue, bat) {
  const pas = Math.max(74, H * 0.2),
    avance = battue * 0.12,
    // Une place par cellule, tirée de son rang : toujours la même, sans hasard à retenir.
    tirage = (k, n) => {
      const v = Math.sin(k * 127.1 + n * 311.7) * 43758.5453;
      return v - Math.floor(v);
    },
    cellule = (k) => [(k - avance + tirage(k, 1) * 0.5) * pas, H * (0.14 + 0.46 * tirage(k, 2))],
    premier = Math.floor(avance) - 2,
    dernier = Math.ceil(avance + L / pas) + 2;
  c.lineCap = 'round';
  c.lineWidth = 1.6;
  // L’axone : une courbe qui rejoint la cellule d’après, et celle d’après encore.
  const axone = (a, b, sens) => {
      const [x1, y1] = cellule(a),
        [x2, y2] = cellule(b),
        creux = H * 0.09 * sens;
      return [x1, y1, (x1 + x2) / 2, (y1 + y2) / 2 + creux, x2, y2, a];
    },
    liens = [];
  for (let k = premier; k <= dernier; k++) {
    liens.push(axone(k, k + 1, k % 2 ? 1 : -1));
    if (k % 3 === 0) liens.push(axone(k, k + 2, -1.6));
  }
  c.strokeStyle = `hsl(${teinte} 83% 77% / .24)`;
  c.beginPath();
  for (const [x1, y1, mx, my, x2, y2] of liens) {
    c.moveTo(x1, y1);
    c.quadraticCurveTo(mx, my, x2, y2);
  }
  c.stroke();
  // Les corps cellulaires et leurs dendrites.
  c.beginPath();
  for (let k = premier; k <= dernier; k++) {
    const [x, y] = cellule(k),
      r = pas * (0.07 + 0.03 * tirage(k, 3));
    for (let i = 0; i < 6; i++) {
      const a = (i + tirage(k, 4 + i) * 0.6) * (Math.PI / 3),
        l = r * (1.9 + tirage(k, 10 + i));
      c.moveTo(x + Math.cos(a) * r, y + Math.sin(a) * r);
      c.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l);
    }
    c.moveTo(x + r, y);
    c.arc(x, y, r, 0, 7);
  }
  c.fillStyle = `hsl(${teinte} 40% 30% / .4)`;
  c.fill();
  c.strokeStyle = `hsl(${teinte} 83% 77% / ${0.3 + bat * 0.25})`;
  c.stroke();
  // Les signaux : un temps pour passer d’une cellule à l’autre.
  const t = 1 - (1 - (battue % 1)) ** 2;
  c.fillStyle = `hsl(${teinte} 90% 88% / ${0.95 - t * 0.5})`;
  c.beginPath();
  liens.forEach(([x1, y1, mx, my, x2, y2, k]) => {
    if ((k + Math.floor(battue)) % 3) return;
    const x = (1 - t) ** 2 * x1 + 2 * t * (1 - t) * mx + t * t * x2,
      y = (1 - t) ** 2 * y1 + 2 * t * (1 - t) * my + t * t * y2;
    c.moveTo(x + 4, y);
    c.arc(x, y, 4, 0, 7);
  });
  c.fill();
}
// Une culture de bacilles dérive lentement ; chacun s’allonge pendant quatre temps, s’étrangle, puis se divise.
function tracerCulture(c, { L, H, teinte }, battue, bat) {
  const pas = Math.max(88, H * 0.24),
    avance = battue * 0.1,
    tirage = (k, n) => {
      const v = Math.sin(k * 127.1 + n * 311.7) * 43758.5453;
      return v - Math.floor(v);
    },
    ep = H * 0.034;
  c.lineWidth = 1.8;
  c.lineJoin = 'round';
  c.strokeStyle = `hsl(${teinte} 83% 77% / ${0.3 + bat * 0.2})`;
  c.fillStyle = `hsl(${teinte} 46% 34% / .4)`;
  for (let k = Math.floor(avance) - 2; k <= Math.ceil(avance + L / pas) + 1; k++)
    for (let rang = 0; rang < 2; rang++) {
      const n = k * 2 + rang,
        // Chacun à son tour : le quart d’entre eux se divise à chaque temps.
        phase = (((battue + (n % 4) + 4) % 4) + 4) % 4,
        part = 1 - (1 - (phase % 1)) ** 3,
        long = ep * (1.7 + 0.55 * (Math.floor(phase) + part)),
        taille = phase > 3 ? ep * 0.62 * part : 0, // l’étranglement
        r = ep;
      c.save();
      c.translate(
        (k - avance + rang * 0.5 + tirage(n, 1) * 0.35) * pas,
        H * (0.12 + 0.24 * rang + 0.2 * tirage(n, 2)),
      );
      c.rotate((tirage(n, 3) - 0.5) * 2.2 + Math.sin(battue * 0.25 + n) * 0.06);
      c.beginPath();
      c.arc(-long / 2, 0, r, Math.PI / 2, (Math.PI * 3) / 2);
      c.quadraticCurveTo(-long * 0.12, -r, 0, -r + taille);
      c.quadraticCurveTo(long * 0.12, -r, long / 2, -r);
      c.arc(long / 2, 0, r, -Math.PI / 2, Math.PI / 2);
      c.quadraticCurveTo(long * 0.12, r, 0, r - taille);
      c.quadraticCurveTo(-long * 0.12, r, -long / 2, r);
      c.closePath();
      c.fill();
      c.stroke();
      // Le chromosome, un noyau diffus par moitié.
      c.beginPath();
      for (const x of phase > 2 ? [-long * 0.32, long * 0.32] : [0]) {
        c.moveTo(x + r * 0.55, 0);
        c.ellipse(x, 0, r * 0.55, r * 0.3, 0, 0, 7);
      }
      c.stroke();
      c.restore();
    }
}
// Un grand œil suit lentement un point qui va et vient ; à chaque temps, la pupille se serre puis se relâche.
function tracerRegard(c, { L, H, teinte }, battue, bat) {
  const x = L / 2,
    y = H * 0.4,
    l = Math.min(L * 0.46, H * 0.62),
    h = H * 0.27,
    iris = H * 0.17,
    vers = Math.sin(battue * 0.39) * (l - iris) * 0.42,
    haut = Math.sin(battue * 0.17) * h * 0.12,
    pupille = iris * (0.5 - bat * 0.16);
  c.lineCap = 'round';
  c.strokeStyle = `hsl(${teinte} 83% 77% / ${0.28 + bat * 0.14})`;
  c.fillStyle = `hsl(${teinte} 50% 34% / .3)`;
  c.lineWidth = 2;
  const paupieres = new Path2D();
  paupieres.moveTo(x - l, y);
  paupieres.quadraticCurveTo(x, y - h * 2, x + l, y);
  paupieres.quadraticCurveTo(x, y + h * 2, x - l, y);
  c.stroke(paupieres);
  c.save();
  c.clip(paupieres);
  c.beginPath();
  c.arc(x + vers, y + haut, iris, 0, 7);
  c.fill();
  c.stroke();
  // Les fibres de l’iris s’allongent quand la pupille se serre.
  c.lineWidth = 1.2;
  c.beginPath();
  for (let i = 0; i < 36; i++) {
    const a = (i / 36) * Math.PI * 2,
      long = 0.93 - 0.1 * ((i * 7) % 3);
    c.moveTo(x + vers + Math.cos(a) * pupille * 1.12, y + haut + Math.sin(a) * pupille * 1.12);
    c.lineTo(x + vers + Math.cos(a) * iris * long, y + haut + Math.sin(a) * iris * long);
  }
  c.stroke();
  c.beginPath();
  c.arc(x + vers, y + haut, pupille, 0, 7);
  c.fillStyle = `hsl(${teinte} 45% 8% / .8)`;
  c.fill();
  c.lineWidth = 2;
  c.stroke();
  c.restore();
}
// Deux poumons qui respirent, une inspiration et une expiration en huit temps ; l’air suit les bronches.
function tracerSouffle(c, { L, H, teinte }, battue, bat) {
  const x = L / 2,
    y = H * 0.42,
    souffle = 0.5 - 0.5 * Math.cos((battue / 4) * Math.PI),
    k = (H / 100) * (0.86 + 0.12 * souffle);
  c.save();
  c.translate(x, y);
  c.scale(k, k);
  c.lineCap = c.lineJoin = 'round';
  const poumon = new Path2D(
      'M7-20c5-9 15-6 21 5 6 12 9 26 6 34-2 6-8 5-13 2-6-3-13-3-14-9-1-9-3-20 0-32Z',
    ),
    bronches = new Path2D('M0-14 8-7 15-4M8-7l3 9 7 5M11 2l0 10M15-4l8-3M15-4l6 5');
  for (const cote of [1, -1]) {
    c.save();
    c.scale(cote, 1);
    c.fillStyle = `hsl(${teinte} 50% 34% / ${0.18 + souffle * 0.16})`;
    c.strokeStyle = `hsl(${teinte} 70% 72% / ${0.26 + bat * 0.12})`;
    c.lineWidth = 0.55;
    c.fill(poumon);
    c.stroke(poumon);
    c.strokeStyle = `hsl(${teinte} 70% 72% / .3)`;
    c.lineWidth = 0.9;
    c.stroke(bronches);
    c.restore();
  }
  c.strokeStyle = `hsl(${teinte} 70% 72% / .34)`;
  c.lineWidth = 1.2;
  c.beginPath();
  c.moveTo(0, -36);
  c.lineTo(0, -14);
  c.stroke();
  // Les grains d’air descendent quand la poitrine se gonfle et remontent quand elle se vide.
  c.fillStyle = `hsl(${teinte} 85% 82% / .7)`;
  for (let i = 0; i < 10; i++) {
    const t = (((souffle * 0.62 + i * 0.1) % 1) + 1) % 1,
      cote = i % 2 ? 1 : -1,
      haut = t < 0.42;
    c.beginPath();
    c.arc(
      haut ? 0 : cote * ((t - 0.42) / 0.58) * 17,
      haut ? -38 + (t / 0.42) * 24 : -14 + ((t - 0.42) / 0.58) * (i % 3 ? 11 : 20),
      0.75,
      0,
      7,
    );
    c.fill();
  }
  c.restore();
}
// Une cellule se divise en huit temps : les chromosomes s’alignent, le fuseau les tire, la taille se pince.
function tracerDivision(c, { L, H, teinte }, battue, bat) {
  const x = L / 2,
    y = H * 0.42,
    k = H / 100,
    t = (((battue / 8) % 1) + 1) % 1,
    // De 0 (une seule cellule) à 1 (deux cellules), puis un fondu vers la cellule suivante.
    e = Math.min(1, Math.max(0, (t - 0.25) / 0.5)),
    ecart = e * e * (3 - 2 * e),
    voile = t > 0.88 ? (1 - t) / 0.12 : Math.min(1, t / 0.1);
  c.save();
  c.translate(x, y);
  c.scale(k, k);
  c.globalAlpha *= voile;
  c.lineCap = c.lineJoin = 'round';
  c.fillStyle = `hsl(${teinte} 46% 32% / .24)`;
  c.strokeStyle = `hsl(${teinte} 62% 70% / ${0.28 + bat * 0.12})`;
  c.lineWidth = 0.6;
  // Le contour : deux cercles qui s’écartent, réunis par une taille de plus en plus fine.
  const r = 25 - 6.5 * ecart,
    d = ecart * (r + 1.5),
    taille = r * Math.sqrt(1 - Math.min(1, ecart * 1.02)),
    pli = Math.min(d, r * 0.7),
    haut = Math.sqrt(r * r - pli * pli),
    a = Math.acos(pli / r);
  c.beginPath();
  c.arc(-d, 0, r, a, 2 * Math.PI - a);
  c.quadraticCurveTo(0, -taille - (haut - taille) * 0.12, d - pli, -haut);
  c.arc(d, 0, r, Math.PI + a, Math.PI - a);
  c.quadraticCurveTo(0, taille + (haut - taille) * 0.12, -d + pli, haut);
  c.closePath();
  c.fill();
  c.stroke();
  // Le fuseau, d’un pôle à l’autre.
  const pole = d + r * 0.72;
  c.strokeStyle = `hsl(${teinte} 70% 74% / ${0.24 * (1 - ecart * 0.8)})`;
  c.lineWidth = 0.4;
  c.beginPath();
  for (const h of [-15, -7.5, 0, 7.5, 15]) {
    c.moveTo(-pole, 0);
    c.quadraticCurveTo(0, h * 1.5, pole, 0);
  }
  c.stroke();
  // Les chromosomes, en deux lots.
  c.strokeStyle = `hsl(${teinte} 85% 80% / .62)`;
  c.lineWidth = 1.5;
  c.beginPath();
  for (const cote of [-1, 1])
    for (let i = 0; i < 4; i++) {
      const cx = cote * (1.4 + ecart * (d + 5)),
        cy = (i - 1.5) * (7.4 - ecart * 2.6);
      c.moveTo(cx - cote * ecart * 2.6, cy - 2.6);
      c.quadraticCurveTo(cx + cote * 1.4, cy, cx - cote * ecart * 2.6, cy + 2.6);
    }
  c.stroke();
  c.restore();
}
// Une ligne ne commence jamais par « : », « ? » ou « % », ni par une unité.
const lier = (texte) => texte.replace(/ (?=[:;?!%»]|ms\b|°C)|(?<=«) /g, '\u00a0');
// Tracé d’un dessin (schemas.js) : un chemin, ou plusieurs avec leur décalage et leur échelle.
const morceauxDe = (trait) => (typeof trait === 'string' ? [[trait]] : trait);
const fonds = {
  hemato: tracerSang,
  rhumato: tracerColonne,
  endo: tracerGlycemie,
  psy: tracerNeurones,
  neuro: tracerNeurones,
  infectio: tracerCulture,
  ophtalmo: tracerRegard,
  pneumo: tracerSouffle,
  prevention: tracerDivision,
};

// ---------- Rien n’est acquis pour toujours ----------
// Deux erreurs de suite sur une carte, d’une partie à l’autre : l’aide revient pour elle seule, et plus tôt.
// Réussie avec l’aide, la carte se retente de mémoire ; réussie seule, elle est de nouveau acquise.
const perdue = (sauve, id) => sauve.erreurs?.[id] > 1;
// Une carte est nouvelle tant qu’elle n’a été ni trouvée ni ratée de mémoire : sa réponse s’allume si elle tarde,
// à sa première rencontre de la partie, quand l’aide est active (interrupteur commun, navigation.js).
const nouvelle = (sauve, carte) => sauve.su[carte.id ?? carte.cle ?? carte.classe] === undefined;
const aider = (sauve, cartes) => aideActive && cartes.some((x) => nouvelle(sauve, x));
function compterErreur(sauve, id, juste, aidee) {
  const erreurs = (sauve.erreurs ??= {});
  if (!juste) erreurs[id] = Math.min(2, (erreurs[id] ?? 0) + 1);
  else if (!aidee) delete erreurs[id];
  else if (erreurs[id]) erreurs[id] = 1;
}
// Plus d’un tiers des cartes ratées : le tempo redescend d’un cran. Rend la phrase du bilan.
function ralentir(sauve, tempos, ratees, total) {
  if (ratees * 3 <= total || !sauve.tempo) return '';
  sauve.tempo--;
  return ` Le tempo redescend à ${tempos[sauve.tempo]}.`;
}
