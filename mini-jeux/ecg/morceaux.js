'use strict';

// Les morceaux des jeux d’ECG, joués par src/musique.js : dans le style de la cardiologie (une grosse caisse
// qui bat comme un cœur, la mineur et ses voisines), mais propres à ces jeux.
const morceauxCompas = [
  // Une horloge : tout tombe sur la grille, comme les grands carreaux.
  {
    id: 'compas-grands-carreaux',
    bpm: 96,
    key: 45,
    scale: [0, 2, 3, 5, 7, 8, 10],
    kick: 'x... ..x. x... ....',
    snare: '.... x... .... x...',
    hat: 'x.x. x.x. x.x. x.x.',
    bass: { synth: 'sub', pattern: '0--- ..0. 4--- ....' },
    arp: 'pluck',
    lead: 'triangle',
    bright: 4600,
    chords: [
      [0, 5, 2, 6],
      [0, 3, 5, 4],
    ],
    melodies: [
      '0... 4... 2... 4... 5... 4... 2--- ....',
      '7... 5... 4... 2... 4... 5... 4--- ....',
      '9... 7... 5... 4... 2... 1... 0--- ----',
    ],
  },
  // Deux coups et un silence : systole, diastole. La basse mesure l’intervalle.
  {
    id: 'compas-intervalle',
    bpm: 104,
    key: 43,
    scale: [0, 2, 3, 5, 7, 9, 10],
    kick: 'x..x .... x..x ....',
    snare: '.... .... x... ....',
    hat: '..x. ..x. ..x. .xx.',
    bass: { synth: 'pluck', pattern: '0..0 .... 2..4 ....' },
    arp: 'bell',
    lead: 'pluck',
    bright: 5200,
    chords: [
      [0, 3, 6, 4],
      [5, 3, 0, 4],
    ],
    melodies: [
      '0..4 .... 5..4 .... 2..0 .... 4--- ....',
      '4..7 .... 9..7 .... 5..4 .... 2--- ....',
      '7..5 .... 4..2 .... 1..2 .... 0--- ----',
    ],
  },
  // Le temps se resserre et se relâche : une phrase longue, puis deux courtes, comme un QT qui se corrige.
  {
    id: 'compas-racine',
    bpm: 88,
    key: 41,
    scale: [0, 2, 4, 5, 7, 9, 10],
    kick: 'x... .... x.x. ....',
    snare: '.... x... .... x..x',
    hat: 'x... x.x. x... x.x.',
    bass: { synth: 'triangle', pattern: '0--- --.. 3-4- ....' },
    arp: 'triangle',
    lead: 'bell',
    bright: 5000,
    swing: 0.1,
    chords: [
      [0, 6, 3, 4],
      [3, 4, 0, 5],
    ],
    melodies: [
      '4--- ---- 5... 7... 4--- 2--- 0--- ....',
      '7--- ---- 6... 5... 4--- 5--- 2--- ....',
      '2--- 4--- 5--- 7--- 9--- ---- 7--- ----',
    ],
  },
  // Les douze dérivations défilent : une ligne qui monte par paliers et retombe sur la première.
  {
    id: 'compas-douze-voies',
    bpm: 108,
    key: 47,
    scale: [0, 2, 3, 5, 7, 8, 10],
    kick: 'x..x ..x. x..x ....',
    snare: '.... x... .... x...',
    hat: 'x.xx x.x. x.xx x.x.',
    bass: { synth: 'reese', pattern: '0--0 --2- 4--- 2-..' },
    arp: 'chip',
    lead: 'supersaw',
    bright: 5200,
    chords: [
      [0, 2, 5, 4],
      [0, 6, 5, 6],
    ],
    melodies: [
      '0.2. 4... 2.4. 5... 4.5. 7... 5--- 4---',
      '7.5. 4... 5.4. 2... 4.2. 1... 0--- ....',
      '4.5. 7... 9.7. 5... 7.9. b... 9--- 7---',
    ],
  },
];
