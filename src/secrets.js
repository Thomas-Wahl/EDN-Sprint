'use strict';

// Phases secrètes : rares, surtout en haute difficulté, chacune avec son décor
// (dessiné sur un canevas), sa musique (secretBanks) et sa règle. Une phase dure
// quelques questions ; une erreur l’interrompt, la tenir jusqu’au bout la valide.
// La collection (découvertes et réussites) est gardée dans ce navigateur.
const secretDefs = [
  {
    id: 'retro', name: '8 bits', hue: 300, bank: 'retro', length: 6, speed: 1.1,
    hint: 'Une série de 3 dès la difficulté 4', rule: 'Vitesse +10 %',
    chance: (c) => (c.level >= 4 && c.streak >= 3 ? 0.02 + 0.008 * (c.level - 4) : 0),
  },
  {
    id: 'hyper', name: 'Hyperespace', hue: 205, bank: 'hyper', length: 6, speed: 1.22,
    hint: 'Une série de 5 dès la difficulté 5', rule: 'Vitesse +22 %',
    chance: (c) => (c.level >= 5 && c.streak >= 5 ? 0.025 + 0.01 * (c.level - 5) : 0),
  },
  {
    id: 'abysses', name: 'Abysses', hue: 215, bank: 'abysses', length: 6, speed: 0.9, levelBoost: 1,
    hint: 'Plonger au-delà de la difficulté 6', rule: 'Plus lent, mais questions plus dures',
    chance: (c) => (c.level >= 6 && c.streak >= 2 ? 0.02 + 0.008 * (c.level - 6) : 0),
  },
  {
    id: 'aurore', name: 'Aurore boréale', hue: 150, bank: 'aurore', length: 6, speed: 1,
    hint: 'Boucler un combo de 4 ou plus', rule: 'Combos plus fréquents',
    chance: (c) => (c.level >= 3 && c.comboLength >= 4 ? 0.35 : 0),
  },
  {
    id: 'cristal', name: 'Caverne de cristal', hue: 275, bank: 'cristal', length: 6, speed: 1.05,
    hint: 'Réussir deux précisions bonus d’affilée', rule: 'Précisions bonus garanties',
    chance: (c) => (c.level >= 5 && c.precisions >= 2 ? 0.3 : 0),
  },
  {
    id: 'minuit', name: 'Garde de nuit', hue: 230, bank: 'minuit', length: 6, speed: 0.95,
    hint: 'Réviser au cœur de la nuit', rule: 'Ambiance feutrée, allure réduite',
    chance: (c) => (c.level >= 3 && c.hour < 5 ? 0.06 : 0),
  },
  {
    id: 'encre', name: 'Négatif', hue: 0, bank: 'encre', length: 7, speed: 1.15,
    hint: 'Une série de 4 au-delà de la difficulté 7', rule: 'Toutes les matières en noir et blanc, vitesse +15 %',
    chance: (c) => (c.level >= 7 && c.streak >= 4 ? 0.03 + 0.01 * (c.level - 7) : 0),
  },
  {
    id: 'supernova', name: 'Supernova', hue: 18, bank: 'supernova', length: 7, speed: 1.3, levelBoost: 1,
    hint: 'Une série de 6 dès la difficulté 9', rule: 'Vitesse +30 %, questions plus dures',
    chance: (c) => (c.level >= 9 && c.streak >= 6 ? 0.04 + 0.015 * (c.level - 9) : 0),
  },
  {
    id: 'eclipse', name: 'Éclipse', hue: 350, bank: 'eclipse', length: 8, speed: 1.35, levelBoost: 1,
    hint: 'Une série de 10 au sommet de la difficulté', rule: 'L’épreuve ultime',
    chance: (c) => (c.level >= 12 && c.streak >= 10 ? 0.12 : 0),
  },
];
const secretKey = 'edn-sprint-secrets';
let secretCollection = {};
try {
  secretCollection = JSON.parse(localStorage.getItem(secretKey) ?? '{}') ?? {};
} catch {}
let activeSecret = null;
let secretCooldown = 0;

function storeSecrets() {
  if (demoAttempts) return;
  try {
    localStorage.setItem(secretKey, JSON.stringify(secretCollection));
  } catch {}
}
// Fusionne la collection d’un fichier importé, sans jamais rien retirer.
function mergeSecrets(imported) {
  if (!imported || typeof imported !== 'object') return;
  const number = (value) => (Number.isFinite(value) && value > 0 ? value : 0);
  for (const def of secretDefs) {
    const other = imported[def.id];
    if (!other || typeof other !== 'object') continue;
    const mine = secretCollection[def.id];
    secretCollection[def.id] = {
      found: Math.min(mine?.found ?? Infinity, number(other.found) || Date.now()),
      runs: Math.max(mine?.runs ?? 0, number(other.runs)),
      cleared: Math.max(mine?.cleared ?? 0, number(other.cleared)),
    };
  }
  storeSecrets();
}
const secretBankFor = () => (activeSecret ? secretBanks.find((bank) => bank.id === activeSecret.def.bank) : null);
const secretSpeed = () => activeSecret?.def.speed ?? 1;
const secretLevelBoost = () => activeSecret?.def.levelBoost ?? 0;

// Appelé après chaque réponse notée. Retourne l’événement à annoncer, s’il y en a un.
function secretAfterRound(context) {
  if (activeSecret) {
    if (context.outcome !== 'correct') {
      const def = activeSecret.def;
      endSecret();
      return { kind: 'failed', def };
    }
    activeSecret.done++;
    if (activeSecret.done >= activeSecret.def.length) {
      const def = activeSecret.def;
      const record = (secretCollection[def.id] ??= { found: Date.now(), runs: 0, cleared: 0 });
      record.cleared++;
      storeSecrets();
      endSecret();
      return { kind: 'cleared', def };
    }
    renderSecretBadge();
    return null;
  }
  if (secretCooldown > 0) {
    secretCooldown--;
    return null;
  }
  // Très rare en début de partie : rien avant 12 réponses.
  if (context.outcome !== 'correct' || context.answers < 12 || focusPlan) return null;
  for (const def of shuffled(secretDefs)) {
    if (Math.random() >= Math.min(0.3, def.chance(context) * 0.6)) continue;
    const first = !secretCollection[def.id];
    const record = (secretCollection[def.id] ??= { found: Date.now(), runs: 0, cleared: 0 });
    record.runs++;
    storeSecrets();
    activeSecret = { def, done: 0 };
    document.getElementById('course').dataset.secret = def.id;
    renderSecretBadge();
    return { kind: 'start', def, first };
  }
  return null;
}
function endSecret() {
  activeSecret = null;
  secretCooldown = 30;
  delete document.getElementById('course').dataset.secret;
  renderSecretBadge();
}
function renderSecretBadge() {
  const badge = document.getElementById('secretBadge');
  badge.hidden = !activeSecret;
  if (!activeSecret) return;
  badge.style.setProperty('--secret-hue', activeSecret.def.hue);
  badge.replaceChildren(
    dashboardNode('small', 'Phase secrète'),
    dashboardNode('strong', activeSecret.def.name),
    dashboardNode('span', activeSecret.done + ' / ' + activeSecret.def.length),
  );
}
const discoveredCount = () => secretDefs.filter((def) => secretCollection[def.id]).length;

// Collection affichée sous la maîtrise : les secrets non trouvés gardent un indice.
function renderSecretCollection() {
  const host = document.getElementById('secrets');
  const tiles = secretDefs.map((def) => {
    const record = secretCollection[def.id];
    const tile = dashboardNode('div', undefined, 'secret-tile' + (record ? ' found' : '') + (record?.cleared ? ' cleared' : ''));
    tile.style.setProperty('--secret-hue', def.hue);
    tile.append(
      dashboardNode('strong', record ? def.name : '???'),
      dashboardNode('small', record ? def.rule + (record.cleared ? ' · réussie ×' + record.cleared : ' · à réussir') : def.hint),
    );
    return tile;
  });
  host.replaceChildren(dashboardNode('h3', 'Secrets · ' + discoveredCount() + ' / ' + secretDefs.length + ' découverts', 'secret-title'), ...tiles);
}

// Décors des phases secrètes, dessinés au-dessus du ciel. L’horizon est à 80 % de la hauteur.
const secretParticles = [];
let secretClock = 0;
let secretCanvasSize = '';
let secretDrawn = false;
const seeded = (i) => {
  const x = Math.sin(i * 127.1 + 311.7) * 43758.5453;
  return x - Math.floor(x);
};
function drawSecret(delta, width, height, pace, beat) {
  const canvas = document.getElementById('secretSky');
  const context = canvas.getContext('2d');
  if (!context || !width || !height) return;
  if (!activeSecret) {
    if (secretDrawn) {
      context.clearRect(0, 0, canvas.width, canvas.height);
      secretParticles.length = 0;
      secretDrawn = false;
    }
    return;
  }
  const ratio = Math.min(2, window.devicePixelRatio || 1);
  const size = width + ':' + height + ':' + ratio;
  if (size !== secretCanvasSize) {
    canvas.width = width * ratio;
    canvas.height = height * ratio;
    secretCanvasSize = size;
  }
  context.setTransform(ratio, 0, 0, ratio, 0, 0);
  context.clearRect(0, 0, width, height);
  secretDrawn = true;
  const still = reducedTrackMotion.matches;
  secretClock += still ? 0 : delta;
  const horizon = height * 0.805;
  const painter = secretPainters[activeSecret.def.id];
  context.save();
  context.beginPath();
  context.rect(0, 0, width, horizon);
  context.clip();
  painter(context, width, horizon, secretClock, pace, beat, still ? 0 : delta);
  context.restore();
}
function skyGradient(context, width, height, stops) {
  const gradient = context.createLinearGradient(0, 0, 0, height);
  stops.forEach((color, i) => gradient.addColorStop(i / (stops.length - 1), color));
  context.fillStyle = gradient;
  context.fillRect(0, 0, width, height);
}
function stars(context, width, height, count, time, color = '#fff') {
  context.fillStyle = color;
  for (let i = 0; i < count; i++) {
    const twinkle = 0.4 + 0.6 * Math.abs(Math.sin(time * (0.6 + seeded(i + 9)) + i));
    context.globalAlpha = twinkle * 0.8;
    context.fillRect(seeded(i) * width, seeded(i + 99) * height * 0.9, 1.6, 1.6);
  }
  context.globalAlpha = 1;
}
const secretPainters = {
  // Noir et blanc : lignes blanches, pics et carrés qui défilent au rythme.
  encre(context, width, height, time, pace, beat) {
    context.fillStyle = '#000';
    context.fillRect(0, 0, width, height);
    context.strokeStyle = '#fff';
    context.lineWidth = 1.5;
    const speed = time * (60 + 160 * pace);
    // Grille de fond qui pulse sur la grosse caisse.
    context.globalAlpha = 0.12 + 0.2 * beat;
    for (let x = -(speed * 0.3) % 48; x < width; x += 48) {
      context.beginPath();
      context.moveTo(x, 0);
      context.lineTo(x, height);
      context.stroke();
    }
    for (let y = 0; y < height; y += 48) {
      context.beginPath();
      context.moveTo(0, y);
      context.lineTo(width, y);
      context.stroke();
    }
    context.globalAlpha = 1;
    // Silhouettes géométriques : pics, blocs et portiques.
    const span = 110;
    const offset = speed % span;
    for (let i = -1; i < width / span + 2; i++) {
      const seed = Math.floor(i + speed / span);
      const x = i * span - offset;
      const kind = Math.floor(seeded(seed) * 4);
      const h = height * (0.12 + 0.25 * seeded(seed + 1));
      context.lineWidth = 2;
      context.beginPath();
      if (kind === 0) {
        context.moveTo(x, height);
        context.lineTo(x + 25, height - h);
        context.lineTo(x + 50, height);
      } else if (kind === 1) context.rect(x, height - h, 54, h);
      else if (kind === 2) {
        context.moveTo(x, height);
        context.lineTo(x, height - h);
        context.lineTo(x + 70, height - h);
        context.lineTo(x + 70, height);
      } else {
        context.rect(x + 10, height * 0.25 + 30 * Math.sin(time * 2 + seed), 26, 26);
      }
      context.stroke();
    }
    context.fillStyle = `rgba(255,255,255,${0.05 + 0.12 * beat})`;
    context.fillRect(0, 0, width, height);
  },
  // Étoiles étirées qui jaillissent du point de fuite.
  hyper(context, width, height, time, pace, beat, delta) {
    skyGradient(context, width, height, ['#020617', '#0b1f4a', '#1b4fa0']);
    const cx = width / 2,
      cy = height * 0.62;
    while (secretParticles.length < 220) secretParticles.push({ a: Math.random() * Math.PI * 2, d: Math.random() * 40, v: 0.6 + Math.random() });
    context.lineCap = 'round';
    for (const p of secretParticles) {
      p.d += delta * p.v * (180 + 520 * pace) * (0.3 + p.d / 200);
      if (p.d > Math.max(width, height)) Object.assign(p, { a: Math.random() * Math.PI * 2, d: Math.random() * 20 });
      const tail = Math.min(80, 6 + p.d * 0.18 * (0.5 + pace));
      const x = cx + Math.cos(p.a) * p.d,
        y = cy + Math.sin(p.a) * p.d * 0.6;
      context.strokeStyle = `hsla(${200 + p.v * 30},100%,${75 + 20 * beat}%,${Math.min(1, p.d / 120)})`;
      context.lineWidth = 1 + p.d / 260;
      context.beginPath();
      context.moveTo(x, y);
      context.lineTo(x - Math.cos(p.a) * tail, y - Math.sin(p.a) * tail * 0.6);
      context.stroke();
    }
    const glow = context.createRadialGradient(cx, cy, 0, cx, cy, height * (0.5 + 0.15 * beat));
    glow.addColorStop(0, 'rgba(200,230,255,0.55)');
    glow.addColorStop(1, 'rgba(60,120,255,0)');
    context.fillStyle = glow;
    context.fillRect(0, 0, width, height);
  },
  // Rayons de lumière qui ondulent et bulles qui montent.
  abysses(context, width, height, time, pace, beat, delta) {
    skyGradient(context, width, height, ['#02203a', '#011326', '#000814']);
    context.globalCompositeOperation = 'lighter';
    for (let i = 0; i < 6; i++) {
      const x = width * (0.1 + i * 0.17) + Math.sin(time * 0.4 + i) * 40;
      const gradient = context.createLinearGradient(x, 0, x + 120, height);
      gradient.addColorStop(0, 'rgba(90,200,255,0.16)');
      gradient.addColorStop(1, 'rgba(90,200,255,0)');
      context.fillStyle = gradient;
      context.beginPath();
      context.moveTo(x - 20, 0);
      context.lineTo(x + 40, 0);
      context.lineTo(x + 180, height);
      context.lineTo(x + 60, height);
      context.fill();
    }
    context.globalCompositeOperation = 'source-over';
    while (secretParticles.length < 70) secretParticles.push({ x: Math.random() * width, y: height + Math.random() * height, r: 1 + Math.random() * 4, v: 15 + Math.random() * 30 });
    context.strokeStyle = 'rgba(160,230,255,0.55)';
    for (const p of secretParticles) {
      p.y -= p.v * delta;
      p.x += Math.sin(time * 2 + p.r) * 0.3 - delta * 40 * pace;
      if (p.y < -10 || p.x < -10) Object.assign(p, { x: Math.random() * width, y: height + 10 });
      context.beginPath();
      context.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      context.stroke();
    }
    // Méduse lumineuse qui pulse avec la grosse caisse.
    const jx = width * 0.72 + Math.sin(time * 0.3) * 60,
      jy = height * 0.35 + Math.cos(time * 0.5) * 20;
    context.fillStyle = `rgba(180,120,255,${0.35 + 0.3 * beat})`;
    context.beginPath();
    context.ellipse(jx, jy, 26 + 4 * beat, 18, 0, Math.PI, 0);
    context.fill();
    context.strokeStyle = 'rgba(200,150,255,0.5)';
    for (let i = -2; i <= 2; i++) {
      context.beginPath();
      context.moveTo(jx + i * 9, jy);
      context.quadraticCurveTo(jx + i * 9 + Math.sin(time * 3 + i) * 8, jy + 25, jx + i * 7, jy + 48);
      context.stroke();
    }
  },
  // Pixels, soleil rayé et montagnes en escalier.
  retro(context, width, height, time, pace, beat) {
    skyGradient(context, width, height, ['#14002b', '#4a0a6b', '#ff3d8a']);
    const px = 8;
    stars(context, width, height * 0.5, 40, time * 3, '#ffe9ff');
    const r = height * 0.32;
    const cx = width * 0.5,
      cy = height * 0.78;
    for (let y = -r; y < 0; y += px) {
      const half = Math.sqrt(r * r - y * y);
      const band = Math.floor((y + r) / (px * 2));
      if (y > -r * 0.5 && band % 2) continue;
      context.fillStyle = y < -r * 0.5 ? '#ffd23f' : '#ff7a3d';
      context.fillRect(Math.round((cx - half) / px) * px, cy + y, Math.round((2 * half) / px) * px, px);
    }
    const shift = (time * 40 * (0.5 + pace)) % (px * 20);
    context.fillStyle = '#21004a';
    for (let x = -px * 20; x < width + px * 20; x += px) {
      const h = Math.round((Math.abs(Math.sin((x + shift) * 0.012)) * 0.25 + 0.08) * height / px) * px;
      context.fillRect(x - shift + px * 20, height - h, px, h);
    }
    context.fillStyle = `rgba(0,0,0,${0.18 + 0.1 * beat})`;
    for (let y = 0; y < height; y += 4) context.fillRect(0, y, width, 1);
  },
  // Rubans d’aurore et neige.
  aurore(context, width, height, time, pace, beat, delta) {
    skyGradient(context, width, height, ['#01040f', '#06142b', '#0c2a3a']);
    stars(context, width, height, 90, time);
    context.globalCompositeOperation = 'lighter';
    for (let band = 0; band < 3; band++) {
      const hue = [140, 170, 290][band];
      for (let x = 0; x < width; x += 6) {
        const wave = Math.sin(x * 0.006 + time * (0.5 + band * 0.2) + band) * 0.5 + Math.sin(x * 0.017 - time * 0.7) * 0.25;
        const top = height * (0.12 + band * 0.1 + wave * 0.12);
        const gradient = context.createLinearGradient(0, top, 0, top + height * 0.35);
        gradient.addColorStop(0, `hsla(${hue},90%,60%,0)`);
        gradient.addColorStop(0.3, `hsla(${hue},90%,60%,${0.14 + 0.08 * beat})`);
        gradient.addColorStop(1, `hsla(${hue},90%,60%,0)`);
        context.fillStyle = gradient;
        context.fillRect(x, top, 6, height * 0.35);
      }
    }
    context.globalCompositeOperation = 'source-over';
    while (secretParticles.length < 80) secretParticles.push({ x: Math.random() * width, y: Math.random() * height, v: 12 + Math.random() * 20 });
    context.fillStyle = 'rgba(255,255,255,0.75)';
    for (const p of secretParticles) {
      p.y += p.v * delta;
      p.x -= delta * (10 + 60 * pace);
      if (p.y > height || p.x < 0) Object.assign(p, { x: Math.random() * width * 1.2, y: -4 });
      context.fillRect(p.x, p.y, 2, 2);
    }
  },
  // Étoile qui explose : anneaux sur chaque temps, braises.
  supernova(context, width, height, time, pace, beat, delta) {
    skyGradient(context, width, height, ['#1a0200', '#5a0e00', '#c2410c']);
    const cx = width * 0.5,
      cy = height * 0.45;
    const core = context.createRadialGradient(cx, cy, 0, cx, cy, height * (0.35 + 0.2 * beat));
    core.addColorStop(0, 'rgba(255,255,230,1)');
    core.addColorStop(0.15, 'rgba(255,210,120,0.9)');
    core.addColorStop(0.5, 'rgba(255,90,30,0.35)');
    core.addColorStop(1, 'rgba(255,40,0,0)');
    context.fillStyle = core;
    context.fillRect(0, 0, width, height);
    context.strokeStyle = `rgba(255,220,160,${0.5 * beat})`;
    context.lineWidth = 3;
    context.beginPath();
    context.ellipse(cx, cy, height * (0.2 + 0.6 * (1 - beat)), height * (0.08 + 0.25 * (1 - beat)), 0, 0, Math.PI * 2);
    context.stroke();
    while (secretParticles.length < 140) secretParticles.push({ x: cx, y: cy, vx: (Math.random() - 0.5) * 400, vy: (Math.random() - 0.5) * 260, life: Math.random() });
    for (const p of secretParticles) {
      p.life += delta * 0.5;
      p.x += (p.vx - 120 * pace) * delta;
      p.y += p.vy * delta;
      if (p.life > 1) Object.assign(p, { x: cx, y: cy, life: 0, vx: (Math.random() - 0.5) * 400, vy: (Math.random() - 0.5) * 260 });
      context.fillStyle = `rgba(255,${160 + 80 * (1 - p.life)},80,${1 - p.life})`;
      context.fillRect(p.x, p.y, 2.5, 2.5);
    }
  },
  // Cristaux qui scintillent en rythme.
  cristal(context, width, height, time, pace, beat) {
    skyGradient(context, width, height, ['#0b0221', '#2a0f5c', '#3a1d7a']);
    stars(context, width, height, 50, time * 2, '#e9d8ff');
    const offset = (time * 50 * (0.4 + pace)) % 140;
    for (let i = -1; i < width / 140 + 2; i++) {
      const x = i * 140 - offset;
      const seed = Math.floor(i + time * 50 * (0.4 + pace) / 140);
      const h = height * (0.25 + 0.35 * seeded(seed));
      const hue = 260 + 60 * seeded(seed + 7);
      const gradient = context.createLinearGradient(x, height - h, x + 40, height);
      gradient.addColorStop(0, `hsla(${hue},100%,${80 + 15 * beat}%,0.9)`);
      gradient.addColorStop(1, `hsla(${hue},80%,30%,0.4)`);
      context.fillStyle = gradient;
      context.beginPath();
      context.moveTo(x, height);
      context.lineTo(x + 18, height - h);
      context.lineTo(x + 46, height - h * 0.72);
      context.lineTo(x + 60, height);
      context.fill();
      context.strokeStyle = `hsla(${hue},100%,90%,0.6)`;
      context.stroke();
      // Stalactites en miroir.
      context.globalAlpha = 0.55;
      context.beginPath();
      context.moveTo(x + 70, 0);
      context.lineTo(x + 90, h * 0.45);
      context.lineTo(x + 110, 0);
      context.fill();
      context.globalAlpha = 1;
    }
  },
  // Hôpital de nuit : fenêtres qui s’allument, lune, croix lumineuse.
  minuit(context, width, height, time, pace, beat) {
    skyGradient(context, width, height, ['#02030b', '#0a1030', '#1d2350']);
    stars(context, width, height * 0.6, 60, time);
    context.fillStyle = '#f2f0d8';
    context.beginPath();
    context.arc(width * 0.8, height * 0.22, height * 0.09, 0, Math.PI * 2);
    context.fill();
    context.fillStyle = '#0a1030';
    context.beginPath();
    context.arc(width * 0.8 + height * 0.035, height * 0.2, height * 0.085, 0, Math.PI * 2);
    context.fill();
    const span = 180;
    const offset = (time * 30 * (0.4 + pace)) % span;
    for (let i = -1; i < width / span + 2; i++) {
      const seed = Math.floor(i + (time * 30 * (0.4 + pace)) / span);
      const x = i * span - offset;
      const w = 90 + 60 * seeded(seed);
      const h = height * (0.35 + 0.4 * seeded(seed + 3));
      context.fillStyle = '#060818';
      context.fillRect(x, height - h, w, h);
      for (let wy = height - h + 10; wy < height - 8; wy += 14)
        for (let wx = x + 8; wx < x + w - 8; wx += 14) {
          const on = seeded(Math.floor(wx * 3 + wy * 7 + seed * 13 + Math.floor(time / 3))) > 0.62;
          context.fillStyle = on ? 'rgba(255,214,120,0.85)' : 'rgba(80,90,140,0.25)';
          context.fillRect(wx, wy, 6, 8);
        }
      if (seeded(seed + 5) > 0.6) {
        context.fillStyle = `rgba(255,60,80,${0.6 + 0.4 * beat})`;
        const cx = x + w / 2,
          cy = height - h - 16;
        context.fillRect(cx - 3, cy - 9, 6, 18);
        context.fillRect(cx - 9, cy - 3, 18, 6);
      }
    }
  },
  // Soleil noir, couronne vacillante, cendres.
  eclipse(context, width, height, time, pace, beat, delta) {
    skyGradient(context, width, height, ['#000000', '#1a0006', '#4a0010']);
    const cx = width * 0.5,
      cy = height * 0.45,
      r = height * 0.18;
    context.globalCompositeOperation = 'lighter';
    for (let i = 0; i < 48; i++) {
      const a = (i / 48) * Math.PI * 2 + time * 0.1;
      const len = r * (1.3 + 0.5 * seeded(i) + 0.4 * beat + 0.2 * Math.sin(time * 3 + i));
      context.strokeStyle = `rgba(255,${120 + 100 * seeded(i + 1)},140,0.35)`;
      context.lineWidth = 2;
      context.beginPath();
      context.moveTo(cx + Math.cos(a) * r, cy + Math.sin(a) * r);
      context.lineTo(cx + Math.cos(a) * len, cy + Math.sin(a) * len);
      context.stroke();
    }
    context.globalCompositeOperation = 'source-over';
    context.fillStyle = '#000';
    context.beginPath();
    context.arc(cx, cy, r, 0, Math.PI * 2);
    context.fill();
    context.strokeStyle = `rgba(255,230,230,${0.7 + 0.3 * beat})`;
    context.lineWidth = 2;
    context.stroke();
    while (secretParticles.length < 90) secretParticles.push({ x: Math.random() * width, y: Math.random() * height, v: 8 + Math.random() * 18 });
    context.fillStyle = 'rgba(200,180,190,0.5)';
    for (const p of secretParticles) {
      p.y += p.v * delta;
      p.x -= delta * (20 + 90 * pace);
      if (p.y > height || p.x < 0) Object.assign(p, { x: Math.random() * width * 1.3, y: -3 });
      context.fillRect(p.x, p.y, 2, 2);
    }
  },
};
