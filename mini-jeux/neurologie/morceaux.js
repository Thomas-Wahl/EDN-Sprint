'use strict';

// Les morceaux de La lésion. Chaque membre est un instrument, la tête chante : un fil coupé, et il se tait.
// L’accord tenu, au fond, est la moelle : il ne s’arrête jamais.
//
// accords : un degré par mesure. Un motif compte seize pas ; « . » se tait, « x » frappe, un chiffre est un
// degré au-dessus de l’accord (en base 36). chant : une ligne par mesure.
const morceauxLesion = [
  // Le grand fil : un courant qui avance, régulier.
  {
    id: 'lesion-courant',
    bpm: 104,
    key: 45,
    scale: [0, 2, 3, 5, 7, 8, 10],
    accords: [0, 5, 2, 6, 0, 5, 3, 4],
    jambeD: 'x..x..x...x.x...',
    jambeG: { son: 'reese', motif: '0..0..0...0.4...' },
    brasD: { claque: '....x.......x...', charley: '..x...x...x...xx' },
    brasG: { son: 'pluck', motif: '0.2.4.7.4.2.4.2.' },
    tete: {
      son: 'triangle',
      motifs: ['4...7...9...7...', '4...2...0.......', '4...5...7...9...', 'b...9...7.......'],
    },
  },
  // Les étages : une basse qui descend les racines une à une.
  {
    id: 'lesion-racines',
    bpm: 118,
    key: 43,
    scale: [0, 2, 3, 5, 7, 9, 10],
    accords: [0, 3, 0, 6, 5, 3, 1, 4],
    jambeD: 'x...x...x...x...',
    jambeG: { son: 'pluck', motif: '0.0.4.0.7.0.4.2.' },
    brasD: { claque: '....x..x....x...', charley: 'x.xxx.xxx.xxx.xx' },
    brasG: { son: 'chip', motif: '7.4.2.4.0.2.4.2.' },
    tete: {
      son: 'bell',
      motifs: ['7.......4...5...', '7...9...b.......', '9...7...5...4...', '2...4...0.......'],
    },
  },
  // Le cerveau : plus lent, plus large, une boîte à musique au-dessus.
  {
    id: 'lesion-cortex',
    bpm: 88,
    key: 48,
    scale: [0, 2, 4, 6, 7, 9, 11],
    accords: [0, 1, 5, 4, 0, 1, 2, 4],
    jambeD: 'x.....x...x.....',
    jambeG: { son: 'sub', motif: '0.....4...0...2.' },
    brasD: { claque: '........x.......', charley: '..x.x...x.x.x...' },
    brasG: { son: 'piano', motif: '0..4..7..4..2...' },
    tete: {
      son: 'bell',
      motifs: ['b...9...7...4...', '6...7...9.......', '4...7...b...d...', 'b.......7.......'],
    },
  },
];
