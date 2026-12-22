'use strict';

// Les sections seules changent d’altitude. Les amplitudes des relais
// sont en pixels, les périodes en unités de distance parcourue.
const soloLineHeights = [24, 46, 33, 57, 39];
const comboLineProfiles = [
  { height: 54, amplitude: 25, period: 330, harmonic: 0 },
  { height: 68, amplitude: 32, period: 400, harmonic: 0.22 },
  { height: 47, amplitude: 26, period: 275, harmonic: -0.28 },
];
