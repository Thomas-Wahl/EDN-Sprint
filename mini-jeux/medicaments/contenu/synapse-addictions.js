'use strict';

// La synapse, « Drogues et addictions » (items 75 à 78). Même format que synapse-neuro.js. « ± » : agoniste partiel.
// Le produit d’abord, puis son traitement, souvent sur le même point.
formules.Crack = formules.Cocaïne;
formules.Tabac = formules.Nicotine;
contenus.addictions = {
  matiere: 'psy',
  titre: 'Drogues et addictions',
  objet: 'ce produit',
  niveaux: [
    {
      cle: 'edn-sprint-mini-synapse-addictions-a',
      nom: 'Ce qui excite',
      depart:
        'Un produit arrive. Touche chaque endroit où il agit, avant que le neurone s’emballe.',
      accueil: 'Six points, entre dopamine et sérotonine.',
      trouble: 'orage',
      tempos: [122, 128, 134, 140],
      scene: {
        terminaux: [
          { x: 26, l: 48, bas: 58, excite: true },
          { x: 76, l: 46, bas: 58 },
        ],
        cibles: [{ x: 51, l: 98, haut: 73, genre: 'neurone' }],
        noms: [
          ['Dopamine', 26, 65],
          ['Sérotonine', 76, 65],
        ],
      },
      points: {
        nic: {
          nom: 'Nicotinique',
          note: 'acétylcholine',
          dit: 'Récepteur nicotinique',
          x: 26,
          y: 12,
          faux: 'c’est la cible du tabac',
        },
        vesDa: {
          nom: 'Libération',
          note: 'de la dopamine',
          dit: 'Libération de la dopamine',
          x: 26,
          y: 33,
          faux: 'c’est là qu’agissent les amphétamines',
        },
        recDa: {
          nom: 'Recapture',
          note: 'de la dopamine',
          dit: 'Recapture de la dopamine',
          x: 26,
          y: 53,
          faux: 'c’est la cible de la cocaïne',
        },
        vesSero: {
          nom: 'Libération',
          note: 'de la sérotonine',
          dit: 'Libération de la sérotonine',
          x: 76,
          y: 33,
          faux: 'c’est là qu’agit la MDMA',
        },
        nmda: {
          nom: 'NMDA',
          note: 'glutamate',
          dit: 'Récepteur NMDA',
          x: 26,
          y: 81,
          faux: 'c’est la cible de la kétamine',
        },
        ht2a: {
          nom: '5‑HT2A',
          note: 'sérotonine',
          dit: 'Récepteur 5‑HT2A',
          x: 76,
          y: 81,
          faux: 'c’est la cible du LSD',
        },
      },
      cartes: [
        [
          ['Cocaïne', 'Crack'],
          { recDa: '-' },
          'la dopamine reste dans la fente. La noradrénaline aussi : gare au cœur.',
        ],
        [
          ['Amphétamine', 'Métamphétamine'],
          { vesDa: '+' },
          'fait sortir la dopamine du neurone. À forte dose, idées de persécution.',
          { recDa: 'elle entre par là, c’est vrai. Cherche ce qu’elle fait sortir.' },
        ],
        [
          ['MDMA'],
          { vesSero: '+' },
          'fait sortir surtout la sérotonine : euphorie, puis fièvre et sodium bas.',
          { vesDa: 'un peu, c’est vrai. Cherche ce qu’elle fait surtout sortir.' },
        ],
        [
          ['Méphédrone', '3‑MMC'],
          { vesDa: '+', vesSero: '+' },
          'une cathinone : elle fait sortir la dopamine et la sérotonine.',
          { recDa: 'freinée elle aussi. Cherche ce qu’elle fait sortir.' },
        ],
        [
          ['Tabac'],
          { nic: '+' },
          'la nicotine imite l’acétylcholine : le neurone libère sa dopamine.',
          { vesDa: 'c’est la suite. Cherche le récepteur où tout commence.' },
        ],
        [
          ['Varénicline'],
          { nic: '±' },
          'agoniste partiel : moins de manque, et la cigarette fait moins plaisir.',
        ],
        [
          ['Bupropion'],
          { recDa: '-' },
          'freine la recapture de la dopamine et de la noradrénaline. Risque de convulsions.',
        ],
        [
          ['LSD', 'Psilocybine', 'Mescaline', 'Diméthyltryptamine'],
          { ht2a: '+' },
          'imite la sérotonine : les sens se mélangent, surtout la vue.',
        ],
        [
          ['Kétamine', 'Phencyclidine', 'Protoxyde d’azote'],
          { nmda: '-' },
          'bloque le glutamate : on se sent hors de son corps.',
        ],
      ],
      // La montée : une basse qui grimpe d’une marche à chaque mesure, une mélodie qui n’arrive jamais en haut.
      morceau: {
        id: 'synapse-montee',
        key: 45,
        scale: [0, 2, 3, 5, 7, 8, 11],
        chords: [
          [0, 1, 2, 4],
          [3, 4, 5, 4],
        ],
        kick: 'x... x..x x... x.x.',
        snare: '.... x... .... x...',
        hat: 'x.xx x.x. x.xx x.xx',
        bass: { synth: 'saw', pattern: '0.0. 1.1. 2.2. 4.4.' },
        arp: 'supersaw',
        lead: 'pluck',
        bright: 6000,
        melodies: [
          '0.1. 2.4. 1.2. 4.5. 2.4. 5.7. 6--- ....',
          '4.5. 7... 5.7. 8... 7.8. 9... 6--- ....',
          '0..2 ..4. 1..3 ..5. 2..4 ..6. 7.6. 4---',
        ],
      },
    },
    {
      cle: 'edn-sprint-mini-synapse-addictions-b',
      nom: 'Ce qui freine',
      depart:
        'Un produit arrive. Touche chaque endroit où il agit, avant que le message s’éteigne.',
      accueil: 'Cinq points, deux pour le GABA.',
      trouble: 'panne',
      tempos: [92, 98, 104, 110],
      scene: {
        terminaux: [
          { x: 26, l: 48, bas: 53 },
          { x: 76, l: 46, bas: 53 },
        ],
        cibles: [{ x: 51, l: 98, haut: 66, genre: 'neurone' }],
        noms: [
          ['Glutamate : excite', 26, 60],
          ['GABA : freine', 76, 60],
        ],
      },
      points: {
        cb1: {
          nom: 'CB1',
          note: 'cannabinoïdes',
          dit: 'Récepteur CB1',
          x: 26,
          y: 32,
          faux: 'c’est la cible du cannabis',
        },
        gabaB: {
          nom: 'GABA‑B',
          note: 'GABA',
          dit: 'Récepteur GABA‑B',
          x: 76,
          y: 32,
          faux: 'c’est la cible du GHB et du baclofène',
        },
        nmda: {
          nom: 'NMDA',
          note: 'glutamate',
          dit: 'Récepteur NMDA',
          x: 26,
          y: 74,
          faux: 'c’est une cible de l’alcool',
        },
        gabaA: {
          nom: 'GABA‑A',
          note: 'GABA',
          dit: 'Récepteur GABA‑A',
          x: 76,
          y: 74,
          faux: 'c’est la cible des benzodiazépines',
        },
        mu: {
          nom: 'Récepteur µ',
          note: 'opioïdes',
          x: 51,
          y: 92,
          faux: 'c’est la cible des opioïdes',
        },
      },
      cartes: [
        [
          ['Héroïne', 'Morphine', 'Fentanyl'],
          { mu: '+' },
          'active à fond le récepteur : la douleur s’éteint, le souffle aussi.',
        ],
        [
          ['Méthadone'],
          { mu: '+' },
          'le même récepteur, mais sur 24 heures : ni pic, ni manque.',
          { nmda: 'un peu lui aussi. Cherche sa cible principale.' },
        ],
        [
          ['Buprénorphine'],
          { mu: '±' },
          'agoniste partiel : son effet plafonne, donc moins de surdoses.',
        ],
        [
          ['Naloxone'],
          { mu: '-' },
          'l’antidote : elle chasse l’opioïde, mais dure moins longtemps que lui.',
        ],
        [
          ['Naltrexone', 'Nalméfène'],
          { mu: '-' },
          'boire procure moins de plaisir. Jamais avec un opioïde.',
        ],
        [
          ['Alcool'],
          { gabaA: '+', nmda: '-' },
          'renforce le frein et coupe l’excitation. À l’arrêt, tout s’inverse : convulsions.',
        ],
        [
          ['Diazépam', 'Oxazépam'],
          { gabaA: '+' },
          'remplace l’alcool sur son récepteur, le temps du sevrage.',
        ],
        [
          ['Flumazénil'],
          { gabaA: '-' },
          'l’antidote des benzodiazépines. Convulsions possibles en cas de dépendance.',
        ],
        [
          ['GHB', 'GBL'],
          { gabaB: '+' },
          'coma soudain, réveil brutal. Le corps change la GBL en GHB.',
        ],
        [
          ['Baclofène'],
          { gabaB: '+' },
          'le même récepteur que le GHB. Aide à boire moins ; jamais d’arrêt brutal.',
        ],
        [
          ['Cannabis'],
          { cb1: '±' },
          'son THC est un agoniste partiel : le neurone libère moins de messagers.',
        ],
        [
          ['Cannabinoïde de synthèse'],
          { cb1: '+' },
          'active à fond le même récepteur : convulsions, et des décès.',
        ],
        [
          ['Acamprosate'],
          { nmda: '-' },
          'calme le glutamate resté trop fort après l’alcool : aide à tenir.',
          { gabaA: 'son rôle y est discuté. Cherche du côté de l’excitation.' },
        ],
      ],
      // La descente : tout glisse vers le grave, à demi‑vitesse, avec une cloche qui s’éloigne.
      morceau: {
        id: 'synapse-descente',
        key: 39,
        scale: [0, 2, 3, 5, 7, 9, 10],
        chords: [
          [4, 3, 2, 0],
          [5, 3, 1, 0],
        ],
        kick: 'x... ...x ..x. ....',
        snare: '.... .... x... ...x',
        hat: 'x..x ..x. x..x ....',
        bass: { synth: 'sub', pattern: '4--- 3--- 2--- 0---' },
        arp: 'triangle',
        lead: 'bell',
        bright: 3900,
        swing: 0.16,
        halftime: true,
        melodies: [
          '9--- 7--- 5--- 4--- 7--- 5--- 4--- 2---',
          '7-5- 4--- 5-4- 2--- 4-2- 0--- ---- ....',
          '..9. 7... ..7. 5... ..4. 2... 0--- ....',
        ],
      },
    },
  ],
};
