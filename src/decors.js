'use strict';

// Défilement des plans, projection de la grille et transitions des décors.
const landscapes = [...document.querySelectorAll('.scenery .landscape')].map((layer) => ({
  layer,
  pattern: document.querySelector(layer.getAttribute('fill').slice(4, -1)),
}));
const orbitScenery = document.getElementById('orbitScenery');
const orbitPattern = document.getElementById('orbit');
const starsPattern = document.getElementById('grid');
const sceneryCourse = document.getElementById('course');

// Le décor garde ses proportions : la hauteur de la piste fixe l’échelle
// (220 unités) et la largeur visible varie autour du centre (x = 450).
// Le pilote et les lignes de vol grandissent dans le même rapport, à partir
// de la piste fenêtrée de référence (440 px de haut).
const sceneryHeight = 220;
const sceneryCenter = 450;
const trackReferenceHeight = 440;
const scenery = document.getElementById('scenery');
const sceneryView = { left: 0, width: 900, unit: 1 };
// Grossissement commun du pilote et des lignes de vol (1 en fenêtre).
let trackGrowth = 1;
function fitScenery(width, height) {
  if (width <= 0 || height <= 0) return;
  const unit = height / sceneryHeight;
  sceneryView.unit = unit;
  sceneryView.width = width / unit;
  sceneryView.left = sceneryCenter - sceneryView.width / 2;
  scenery.setAttribute('viewBox', [sceneryView.left, 0, sceneryView.width, sceneryHeight].map((v) => +v.toFixed(2)).join(' '));
  trackGrowth = Math.max(1, Math.min(height / trackReferenceHeight, width / 880));
  sceneryCourse.style.setProperty('--track-grow', trackGrowth.toFixed(3));
}
new ResizeObserver(([{ contentRect }]) => fitScenery(contentRect.width, contentRect.height)).observe(sceneryCourse);

const horizon = document.getElementById('horizonRays');
const horizonRays = Array.from({ length: 10 }, () => {
  const ray = document.createElementNS(horizon.namespaceURI, 'line');
  ray.setAttribute('x1', 450);
  ray.setAttribute('y1', 112);
  ray.setAttribute('y2', 177);
  horizon.append(ray);
  return ray;
});
const landscapeLength = 13600;
const landscapeFade = 680;

function drawScenery(distance, atTopSpeed = false) {
  const motion = !reducedTrackMotion.matches;
  const travel = motion ? distance : 0;
  sceneryCourse.classList.toggle('in-orbit', atTopSpeed);
  orbitPattern.setAttribute('patternTransform', 'translate(' + ((-travel * 0.12) % 720) + ' 0)');
  starsPattern.setAttribute('patternTransform', 'translate(' + ((-travel * 0.06) % 64) + ' 0)');

  drawHorizon(travel);

  const index = Math.floor(distance / landscapeLength) % landscapes.length;
  const progress = (distance % landscapeLength - landscapeLength + landscapeFade) / landscapeFade;
  // Le fondu occupe la fin de chaque segment. La distance fixe le décor,
  // même si une phase orbitale le masque temporairement.
  const fade = motion ? smoothStep(Math.max(0, progress)) : 0;
  const next = (index + 1) % landscapes.length;
  const landscapeShift = (-travel * 0.24) % 420;
  for (const [i, { layer, pattern }] of landscapes.entries()) {
    const opacity = i === index ? 1 - fade : i === next ? fade : 0;
    layer.setAttribute('opacity', opacity.toFixed(3));
    if (opacity > 0) pattern.setAttribute('patternTransform', 'translate(' + landscapeShift + ' 0)');
  }
}

// Rayons de la grille au sol : la translation latérale vaut zéro au point de
// fuite et augmente linéairement jusqu'au bord de la piste.
function drawHorizon(travel) {
  const spacing = 125;
  const shift = (travel * 0.55) % spacing;
  for (const [i, ray] of horizonRays.entries()) {
    const nearX = 450 + (i - 4) * spacing - shift;
    const edgeFade = Math.max(0, Math.min(1, (500 - Math.abs(nearX - 450)) / spacing));
    ray.setAttribute('x2', nearX.toFixed(2));
    ray.setAttribute('opacity', edgeFade.toFixed(3));
  }
}

// Taille du vaisseau, relevée quand elle change et non à chaque image.
const riderElement = document.getElementById('rider');
const riderSize = { width: riderElement.offsetWidth, height: riderElement.offsetHeight };
new ResizeObserver(() => {
  riderSize.width = riderElement.offsetWidth;
  riderSize.height = riderElement.offsetHeight;
}).observe(riderElement);

// Une ombre plus large et plus légère lorsque le vaisseau prend de l’altitude.
// Ses dimensions suivent le vaisseau, converties dans le repère du décor.
function placeRiderShadow(height) {
  const altitude = Math.min(1, Math.max(0, height / 130));
  const shadow = document.getElementById('riderShadow');
  const size = riderSize.width / 78 / sceneryView.unit;
  shadow.setAttribute('cx', (sceneryView.left + sceneryView.width * 0.15).toFixed(2));
  shadow.setAttribute('rx', ((20 + altitude * 14) * size).toFixed(2));
  shadow.setAttribute('ry', (10 * size).toFixed(2));
  shadow.setAttribute('opacity', 0.68 - altitude * 0.39);
}

// Ce script est chargé juste après la piste, avant le premier affichage :
// le décor apparaît directement à ses proportions et dans son état de départ,
// sans attendre le reste du jeu (dont les 22 Mo de cartes).
fitScenery(sceneryCourse.clientWidth, sceneryCourse.clientHeight);
drawHorizon(0);
document.getElementById('rider').style.setProperty('--rider-height', 24 * trackGrowth + 'px');
placeRiderShadow(24);
