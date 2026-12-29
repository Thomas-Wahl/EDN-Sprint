'use strict';

// Les morceaux du Stéthoscope, joués par src/musique.js. Ils n’ont pas de tempo à eux : après une bonne
// réponse, chaque battement du patient en donne un temps. Ils sont donc écrits pour rester debout quand la
// mesure s’étire, se presse ou boite. « bpm » ne sert qu’aux effets.
const morceauxStethoscope = [
  // Deux coups, un silence : la grosse caisse dit B1, la basse répond sur B2.
  {
    id: 'stethoscope-deux-bruits',
    bpm: 72,
    key: 43,
    scale: [0, 2, 3, 5, 7, 8, 10],
    kick: 'x... x... x... x...',
    snare: '.x.. .x.. .x.. .x..',
    hat: '..x. ..x. ..x. ..xx',
    bass: { synth: 'sub', pattern: '0... 0... 4... 2...' },
    arp: 'bell',
    lead: 'triangle',
    bright: 4200,
    chords: [
      [0, 5, 3, 4],
      [0, 2, 5, 6],
    ],
    melodies: [
      '4... 2... 0... 2... 4... 5... 4--- ....',
      '7... 5... 4... 5... 7... 9... 7--- ....',
      '4... 4... 5... 7... 5... 2... 0--- ----',
    ],
  },
  // Pour l’enfant et les cas rares : une boîte à musique, une note par battement.
  {
    id: 'stethoscope-boite-a-musique',
    bpm: 96,
    key: 48,
    scale: [0, 2, 4, 5, 7, 9, 11],
    kick: 'x... .... x... ....',
    snare: '.... x... .... x...',
    hat: 'x.x. x.x. x.x. x.x.',
    bass: { synth: 'pluck', pattern: '0... 4... 2... 4...' },
    arp: 'triangle',
    lead: 'bell',
    bright: 5400,
    chords: [
      [0, 3, 1, 4],
      [5, 3, 0, 4],
    ],
    melodies: [
      '4.5. 7... 5.4. 2... 1.2. 4... 0--- ....',
      '7.8. 9... 7.5. 4... 5.7. 5... 4--- ....',
      '9.7. 5... 7.5. 4... 4.2. 1... 0--- ----',
    ],
  },
  // Les poumons : des nappes qui montent et redescendent, presque sans batterie.
  {
    id: 'stethoscope-souffle',
    bpm: 80,
    key: 41,
    scale: [0, 2, 3, 5, 7, 9, 10],
    kick: 'x... .... .... ....',
    snare: '.... .... x... ....',
    hat: '..x. ..x. ..x. ..x.',
    bass: { synth: 'triangle', pattern: '0--- ---- 3--- 4---' },
    arp: 'pluck',
    lead: 'triangle',
    bright: 4800,
    swing: 0.08,
    chords: [
      [0, 3, 6, 4],
      [0, 5, 3, 1],
    ],
    melodies: [
      '0--- 2--- 4--- 7--- 5--- 4--- 2--- ----',
      '4--- 5--- 7--- 9--- 7--- 5--- 4--- ----',
      '7--- 9--- b--- 9--- 7--- 4--- 0--- ----',
    ],
  },
  // La garde : la nuit, un seul cœur dans le couloir.
  {
    id: 'stethoscope-garde',
    bpm: 88,
    key: 40,
    scale: [0, 2, 3, 5, 7, 8, 11],
    kick: 'x..x .... x... ....',
    snare: '.... x... .... x..x',
    hat: 'x... x.x. x... x.x.',
    bass: { synth: 'reese', pattern: '0--0 .... 5--- 4---' },
    arp: 'bell',
    lead: 'pluck',
    bright: 4600,
    chords: [
      [0, 5, 1, 4],
      [0, 3, 5, 4],
    ],
    melodies: [
      '0..2 4... 5..4 2... 4..5 7... 6--- ....',
      '7..5 4... 8..7 5... 4..2 1... 0--- ....',
      '9..8 7... 5..7 4... 2..1 2... 0--- ----',
    ],
  },
];
