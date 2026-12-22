'use strict';

// Chaque particule garde sa propre vitesse et sa durée de vie. La traînée
// conserve ainsi la trajectoire du vaisseau quand il saute ou change d’allure.
const wakeParticles = [];
const flameHistory = [];
const boostRings = [];
let wakeBudget = 0;
let wakeBoost = 0;
let wakeSize = '';

function clearWake() {
  wakeParticles.length = flameHistory.length = boostRings.length = 0;
  music?.reactorPace(0, false);
  wakeBudget = wakeBoost = 0;
  const canvas = el('wake');
  canvas.getContext('2d')?.clearRect(0, 0, canvas.width, canvas.height);
}

function drawWake(delta, width, height, pace, theme, thrust = false) {
  const canvas = el('wake');
  const context = canvas.getContext('2d');
  if (!context || !width || !height) return;
  const ratio = Math.min(2, window.devicePixelRatio || 1);
  const size = width + ':' + height + ':' + ratio;
  if (size !== wakeSize) {
    canvas.width = width * ratio;
    canvas.height = height * ratio;
    wakeSize = size;
    flameHistory.length = 0;
  }
  context.setTransform(ratio, 0, 0, ratio, 0, 0);
  context.clearRect(0, 0, width, height);
  // En grand écran, la flamme et les particules grossissent avec le vaisseau.
  const growth = trackGrowth;
  context.scale(growth, growth);
  const rider = el('rider');
  if (sound) music.reactorPace(pace, true);
  if (thrust) {
    wakeBoost = 0.24 + 0.35 * pace;
  } else {
    wakeBoost = Math.max(0, wakeBoost - 1.95 * delta);
  }
  const power = pace ** 1.45;
  if (reducedTrackMotion.matches) {
    wakeParticles.length = flameHistory.length = boostRings.length = 0;
    return;
  }

  const angle = (riderRotation * Math.PI) / 180;
  const nozzleX = -rider.offsetWidth * (25 / 82);
  const nozzleY = rider.offsetHeight / 48;
  const x = (width * 0.15 + nozzleX * Math.cos(angle) - nozzleY * Math.sin(angle)) / growth;
  const y = (height * 0.92 - riderHeight * growth + nozzleX * Math.sin(angle) + nozzleY * Math.cos(angle)) / growth;
  if (thrust) {
    // Chaque anneau conserve l’axe de la tuyère au moment de l’émission.
    boostRings.push({ x, y, angle, pace, age: 0 });
    if (boostRings.length > 4) boostRings.shift();
  }
  paintFlame(context, delta, x, y, angle, power, theme);
  for (let i = boostRings.length - 1; i >= 0; i--) {
    const ring = boostRings[i];
    const life = 0.38 + 0.16 * ring.pace;
    ring.age += delta;
    if (ring.age >= life) {
      boostRings.splice(i, 1);
      continue;
    }
    const progress = ring.age / life;
    const radius = 2 + (8 + 5 * ring.pace) * progress;
    const travel = 4 + (74 + 24 * ring.pace) * ring.age;
    const cos = Math.cos(ring.angle);
    const sin = Math.sin(ring.angle);
    context.fillStyle =
      'hsla(' + theme + ',100%,76%,' + (1 - progress) * (0.42 + 0.21 * ring.pace) + ')';
    for (let dot = 0; dot < 15; dot++) {
      const phase = (dot * 2 * Math.PI) / 15;
      const along = radius * 0.3 * Math.cos(phase) - travel;
      const across = radius * Math.sin(phase);
      context.beginPath();
      context.arc(
        ring.x + along * cos - across * sin,
        ring.y + along * sin + across * cos,
        0.8 + ring.pace * 0.45,
        0,
        2 * Math.PI,
      );
      context.fill();
    }
  }
  wakeBudget += delta * (2 + power * 113 + wakeBoost * 65);
  while (wakeBudget >= 1 && wakeParticles.length < 180) {
    wakeBudget--;
    const life = 0.19 + power * (0.32 + Math.random() * 0.27);
    wakeParticles.push({
      x,
      y,
      life,
      age: 0,
      hue: theme + (Math.random() - 0.5) * (16 + power * 42),
      vx: -(55 + power * 149 + Math.random() * 48) * Math.cos(angle),
      vy: -(28 + power * 65) * Math.sin(angle) + (Math.random() - 0.5) * (10 + power * 34),
      size: 0.8 + Math.random() * (1 + power * 3.3),
    });
  }
  wakeBudget %= 1;

  // Dessin du noyau lumineux et du halo à partir de la même simulation.
  context.globalCompositeOperation = 'lighter';
  for (let index = wakeParticles.length - 1; index >= 0; index--) {
    const particle = wakeParticles[index];
    particle.age += delta;
    if (particle.age >= particle.life || particle.x < -30) {
      wakeParticles.splice(index, 1);
      continue;
    }
    particle.x += particle.vx * delta;
    particle.y += particle.vy * delta;
    const remaining = 1 - particle.age / particle.life;
    const radius = particle.size * (0.65 + remaining * 0.7);
    context.fillStyle =
      'hsla(' + particle.hue + ', 95%, 65%, ' + remaining * (0.2 + power * 0.4) + ')';
    context.fillRect(particle.x, particle.y, radius * (1 + power * 3), radius);
    if (power > 0.7) {
      context.fillStyle = 'rgba(225,250,255,' + remaining * 0.36 + ')';
      context.fillRect(particle.x, particle.y, radius * 1.5, 1);
    }
  }
}

// Chaque portion du jet conserve l'orientation de sa naissance. La rotation
// courante ne déplace que la base, ce qui laisse le looping dans son sillage.
function paintFlame(context, delta, x, y, angle, power, theme) {
  const life = 0.065 + 0.13 * power + 0.19 * wakeBoost;
  for (const point of flameHistory) {
    point.age += delta;
    point.x += point.vx * delta;
    point.y += point.vy * delta;
  }
  while (flameHistory.length && (flameHistory.at(-1).age > life || flameHistory.length > 28))
    flameHistory.pop();
  const thrust = 77 + 94 * power + 85 * wakeBoost;
  flameHistory.unshift({
    x,
    y,
    age: 0,
    vx: -Math.cos(angle) * thrust,
    vy: -Math.sin(angle) * thrust,
  });
  context.globalCompositeOperation = 'lighter';
  context.lineCap = 'round';
  for (let i = flameHistory.length - 1; i >= 1; i--) {
    const older = flameHistory[i];
    const newer = flameHistory[i - 1];
    const taper = 1 - older.age / life;
    context.beginPath();
    context.moveTo(older.x, older.y);
    context.lineTo(newer.x, newer.y);
    context.lineWidth = (3 + 5 * power + 9 * wakeBoost) * taper;

    context.strokeStyle = 'hsla(' + theme + ',100%,60%,' + taper * 0.6 + ')';
    context.stroke();
    context.lineWidth *= 0.34;
    context.strokeStyle = 'rgba(232,255,255,' + taper * 0.87 + ')';
    context.stroke();
  }
}
