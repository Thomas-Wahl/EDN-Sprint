'use strict';

const flightLineHeight = 120;
const fuseDuration = 820;
const svgNamespace = 'http://www.w3.org/2000/svg';
const reducedTrackMotion = matchMedia('(prefers-reduced-motion: reduce)');
const trackObstacles = [];
let courseIndex = 0;
let currentTerrain = null;
let advertisedTerrain = null;
let riderTrick = null;
let riderHeight = 0;
let riderRotation = 0;

// Pixels par unité de piste, à l’horizontale (trackGrowth : voir decors.js).
function trackScale(width) {
  return Math.min(1, Math.max(0.44, width / 880)) * trackGrowth;
}

function smoothStep(p) {
  return p * p * (3 - 2 * p);
}

function lineHeight(line, distance) {
  const { height, amplitude, period, harmonic } = line.profile;
  if (!amplitude) return height;
  const phase = ((distance - line.start) * 2 * Math.PI) / period;
  return height + amplitude * (Math.sin(phase) + harmonic * Math.sin(phase * 2));
}

function lineAngle(line, distance, scale) {
  // Les hauteurs sont en unités verticales (× trackGrowth px).
  const slope = ((lineHeight(line, distance + 1) - lineHeight(line, distance - 1)) * trackGrowth) / (2 * scale);
  return (-Math.atan(slope) * 180) / Math.PI;
}

function svgNode(name, className) {
  const node = document.createElementNS(svgNamespace, name);
  node.setAttribute('class', className);
  return node;
}

function placeLine(card, start, linked, streak) {
  const index = courseIndex++;
  const curvedCombo = linked && streak > 0;
  const profile = curvedCombo
    ? comboLineProfiles[index % comboLineProfiles.length]
    : {
        height: soloLineHeights[index % soloLineHeights.length],
        amplitude: streak > 0 ? Math.min(12, 5 + streak * 0.55) : 0,
        period: 980 + (index % 3) * 180,
        harmonic: 0,
      };
  const artwork = svgNode('svg', curvedCombo ? 'flight-line flight-line-combo' : 'flight-line');
  artwork.setAttribute('preserveAspectRatio', 'none');
  const halo = svgNode('path', 'flight-line-halo');
  const edge = svgNode('path', 'flight-line-edge');
  const spark = svgNode('circle', 'flight-line-ember');
  const sparks = svgNode('path', 'flight-line-sparks');
  artwork.append(halo, edge, sparks, spark);
  el('obstacleLayer').append(artwork);
  const line = {
    cardId: card.id,
    start,
    profile,
    artwork,
    halo,
    edge,
    spark,
    sparks,
    burn: null,
    arrival: null,
  };
  trackObstacles.push(line);
  return line;
}

function prepareObstacle(card, distance, linked, streak) {
  if (advertisedTerrain?.cardId === card.id) {
    currentTerrain = advertisedTerrain;
  } else {
    // Au départ, le vaisseau est déjà posé sur la ligne de vol.
    currentTerrain = placeLine(card, distance - 340, linked, streak);
    riderHeight = lineHeight(currentTerrain, distance);
  }
  advertisedTerrain = null;
  el('obstacleLabel').textContent = cardType(card);
  el('obstacleLabel').hidden = false;
  el('trackAnswer').hidden = true;
}

function drawLine(line, left, right, scale, now) {
  const burn = line.burn;
  const age = burn ? Math.max(0, Math.min(1, (now - burn.now) / fuseDuration)) : 0;
  const tip = burn ? burn.from + (burn.to - burn.from) * age : line.start;
  const start = Math.max(tip, left);
  const end = Math.min(burn ? burn.to : Infinity, right);
  line.artwork.hidden = end <= start;
  if (end <= start) return;

  // Le front de combustion avance dans le monde. La ligne est redessinée
  // à partir de cette abscisse, tandis que les étincelles marquent la coupe.
  const width = (right - left) * scale;
  line.artwork.style.width = width + 'px';
  line.artwork.setAttribute('viewBox', [left, 0, right - left, flightLineHeight].join(' '));
  const ridge = [];
  for (let x = start; x < end; x += 7)
    ridge.push(x.toFixed(1) + ' ' + (flightLineHeight - lineHeight(line, x)).toFixed(1));
  ridge.push(end.toFixed(1) + ' ' + (flightLineHeight - lineHeight(line, end)).toFixed(1));
  const path = 'M ' + ridge.join(' L ');
  line.halo.setAttribute('d', path);
  line.edge.setAttribute('d', path);

  const visibleEmber = burn && tip >= left && tip <= right && !reducedTrackMotion.matches;
  line.spark.style.display = visibleEmber ? '' : 'none';
  const y = flightLineHeight - lineHeight(line, tip);
  if (visibleEmber) {
    line.spark.setAttribute('cx', tip);
    line.spark.setAttribute('cy', y);
    line.spark.setAttribute('r', 3.2 + Math.sin(now * 0.05) * 1.1);
  }
  line.sparks.setAttribute(
    'd',
    visibleEmber
      ? [0, 1, 2, 3, 4]
          .map((i) => {
            const dx = 7 + 5 * i;
            const dy = Math.sin(now * 0.017 + i * 2) * dx * 0.63;
            return 'M ' + (tip - dx) + ' ' + (y + dy) + ' l -4 ' + dy * 0.19;
          })
          .join(' ')
      : '',
  );
  if (line.arrival !== null) {
    const progress = Math.min(1, Math.max(0, (now - line.arrival) / 480));
    line.artwork.style.opacity = String(smoothStep(progress));
    if (progress === 1) line.arrival = null;
  }
}

function drawObstacleTrack(distance, now, width) {
  const scale = trackScale(width);
  const left = distance - (width * 0.15) / scale;
  for (let i = trackObstacles.length - 1; i >= 0; i--) {
    const line = trackObstacles[i];
    if (line.burn && now - line.burn.now >= fuseDuration) {
      line.artwork.remove();
      trackObstacles.splice(i, 1);
    } else {
      drawLine(line, left, left + width / scale, scale, now);
    }
  }

  const line = currentTerrain;
  let height = line ? lineHeight(line, distance) : 24;
  let rotation = line ? lineAngle(line, distance, scale) : 0;
  if (riderTrick) {
    const jump = riderTrick;
    const progress = Math.max(0, Math.min(1, (now - jump.start) / jump.duration));
    const target = jump.to || jump.from;
    const blend = smoothStep(progress);
    const arc = reducedTrackMotion.matches ? 0 : jump.arc * Math.sin(Math.PI * progress) ** 2;
    height = jump.height * (1 - blend) + lineHeight(target, distance) * blend + arc;
    rotation = jump.angle * (1 - blend) + lineAngle(target, distance, scale) * blend;
    if (!reducedTrackMotion.matches)
      rotation += jump.turns * 360 * blend - jump.arc * 0.34 * Math.sin(2 * Math.PI * progress);
    // Le relais reste à destination pendant l’affichage de la correction.
    if (progress === 1 && currentTerrain === target) riderTrick = null;
  }
  riderHeight = height;
  riderRotation = rotation;
  const rider = el('rider');
  rider.style.setProperty('--rider-height', height * trackGrowth + 'px');
  placeRiderShadow(height);
  rider.style.setProperty('--rider-rotation', rotation + 'deg');
}

// Paliers de figure : ×2 = 0, ×3-4 = 1, ×5-6 = 2, ×7-8 = 3.
const comboTier = (length) => (length >= 7 ? 3 : length >= 5 ? 2 : length >= 3 ? 1 : 0);

function showObstacleResult(
  outcome,
  card,
  link,
  nextCard,
  step,
  finale,
  distance,
  now,
  nextLinked,
  streak,
) {
  const success = outcome === 'correct';
  const move = finale ? 'finale' : link ? 'relay' : success ? 'trick' : 'land';
  const width = el('course').clientWidth;
  const scale = trackScale(width);
  currentTerrain.burn = {
    now,
    from: Math.max(currentTerrain.start, distance - (width * 0.15) / scale),
    to: distance + (width * 0.85) / scale,
  };
  if (nextCard) {
    advertisedTerrain = placeLine(nextCard, distance - (width * 0.15) / scale, nextLinked, streak);
    advertisedTerrain.arrival = now;
  }
  riderTrick = {
    from: currentTerrain,
    to: advertisedTerrain,
    start: now,
    height: riderHeight,
    angle: ((riderRotation + 540) % 360) - 180,
    // Les figures de fin de combo gagnent en hauteur, en durée et en vrilles
    // avec la longueur du combo (jusqu’à 8 étapes).
    duration: finale ? 820 + 110 * (finale - 2) : 570,
    arc: finale ? 31 + 4 * (finale - 2) : link ? 18 + Math.min(step, 6) * 4 : 13,
    turns: finale ? comboTier(finale) + 1 : link && step > 1 ? 1 : 0,
  };
  el('rider').dataset.move = move;
  el('rider').dataset.tier = finale ? comboTier(finale) : 0;
  const reveal = el('trackAnswer');
  reveal.dataset.move = move;
  el('trackOutcome').textContent = finale
    ? 'Combo ×' + finale
    : success
      ? 'Bien joué'
      : 'Réponse attendue';
  showSolution(solutionParts(card)[0]);
  reveal.hidden = false;
}

// Un texte long s’écrit plus petit, pour rester au-dessus du panneau de réponse.
function showSolution(text) {
  const solution = el('trackSolution');
  solution.textContent = text;
  solution.classList.toggle('long', text.length > 28);
  return solution;
}

function resetObstacle() {
  trackObstacles.length = 0;
  currentTerrain = advertisedTerrain = riderTrick = null;
  courseIndex = 0;
  el('obstacleLayer').replaceChildren();
  el('subjectBadge').hidden = true;
  el('obstacleLabel').hidden = true;
  el('trackAnswer').hidden = true;
  el('rider').dataset.move = 'idle';
  el('rider').dataset.tier = 0;
}
