'use strict';

// La synapse, « Psychiatrie » (objectifs 330-09 à 330-11). Même format que synapse-neuro.js. « ± » : il règle le
// récepteur sans l’éteindre ni le pousser à fond (agoniste partiel). Le lithium et le modafinil n’y sont pas :
// leur lieu d’action exact n’est pas établi.
contenus.psy = {
  matiere: 'psy',
  niveaux: [
    {
      cle: 'edn-sprint-mini-synapse-psy-a',
      nom: 'Dépression',
      depart: 'Le message passe mal. Touche chaque endroit où l’antidépresseur agit.',
      accueil: 'Six points, entre sérotonine et noradrénaline.',
      trouble: 'panne',
      tempos: [112, 118, 124, 130],
      scene: {
        terminaux: [
          { x: 26, l: 48, bas: 58 },
          { x: 76, l: 46, bas: 58 },
        ],
        cibles: [{ x: 51, l: 98, haut: 73, genre: 'neurone' }],
        noms: [
          ['Sérotonine', 26, 65],
          ['Noradrénaline', 76, 65],
        ],
      },
      points: {
        alpha2: {
          nom: 'Alpha‑2',
          note: 'frein du neurone',
          dit: 'Récepteur alpha‑2',
          x: 76,
          y: 13,
          faux: 'c’est la cible de la mirtazapine',
        },
        mao: { nom: 'MAO', note: 'enzyme', x: 51, y: 32, l: 26, faux: 'c’est la cible des IMAO' },
        recSero: {
          nom: 'Recapture',
          note: 'de la sérotonine',
          dit: 'Recapture de la sérotonine',
          x: 26,
          y: 52,
          faux: 'c’est la cible des ISRS',
        },
        recNa: {
          nom: 'Recapture',
          note: 'de la noradrénaline',
          dit: 'Recapture de la noradrénaline',
          x: 76,
          y: 52,
          faux: 'c’est une cible des IRSNA',
        },
        mt: {
          nom: 'MT1 et MT2',
          note: 'mélatonine',
          dit: 'Récepteurs MT1 et MT2',
          x: 26,
          y: 81,
          faux: 'c’est une cible de l’agomélatine',
        },
        ht: {
          nom: 'Récepteurs 5‑HT',
          note: 'sérotonine',
          x: 76,
          y: 81,
          faux: 'c’est une cible de la vortioxétine et de l’agomélatine',
        },
      },
      cartes: [
        [
          ['Escitalopram', 'Sertraline', 'Paroxétine', 'Fluoxétine'],
          { recSero: '-' },
          'un ISRS : la sérotonine reste dans la fente. Effet en 2 à 4 semaines.',
        ],
        [
          ['Venlafaxine', 'Duloxétine'],
          { recSero: '-', recNa: '-' },
          'un IRSNA : il bloque les deux recaptures. Tension à surveiller.',
        ],
        [
          ['Clomipramine', 'Amitriptyline'],
          { recSero: '-', recNa: '-' },
          'un imipraminique : il bloque les deux recaptures. Danger pour le cœur en surdosage.',
        ],
        [
          ['Iproniazide', 'Moclobémide'],
          { mao: '-' },
          'un IMAO : il bloque l’enzyme qui détruit les messagers. Jamais avec un ISRS.',
        ],
        [
          ['Mirtazapine', 'Miansérine'],
          { alpha2: '-' },
          'lève le frein alpha‑2 : plus de messagers. Fait dormir et grossir.',
          { ht: 'bloqués en partie, c’est vrai. Cherche le frein qu’elle lève.' },
        ],
        [
          ['Agomélatine'],
          { mt: '+', ht: '-' },
          'imite la mélatonine et bloque le récepteur 5‑HT2C. Foie à surveiller.',
        ],
        [
          ['Vortioxétine'],
          { recSero: '-', ht: '±' },
          'bloque la recapture et règle plusieurs récepteurs de la sérotonine.',
        ],
      ],
      // Un accord qui s’éclaircit marche après marche : la mélodie part du bas et finit ouverte.
      morceau: {
        id: 'synapse-serotonine',
        key: 48,
        scale: [0, 2, 4, 6, 7, 9, 11],
        chords: [
          [0, 1, 4, 0],
          [5, 1, 3, 4],
        ],
        kick: 'x... .x.. x... .x..',
        snare: '.... x... .... x...',
        hat: '..x. x.x. ..x. x.xx',
        bass: { synth: 'triangle', pattern: '0.0- ..2. 4.4- ..2.' },
        arp: 'bell',
        lead: 'piano',
        bright: 5200,
        swing: 0.1,
        melodies: [
          '0-2- 4--- 2-4- 6--- 4-6- 7--- 9--- ----',
          '4... 6.4. 2--- .... 7... 9.7. 6--- ....',
          '7-6- 4-2- 4--- .... 2-4- 6-7- 9--- 7---',
        ],
      },
    },
    {
      cle: 'edn-sprint-mini-synapse-psy-b',
      nom: 'Psychoses et éveil',
      depart:
        'Trop de dopamine : le neurone s’emballe. Touche chaque endroit où le médicament agit.',
      accueil: 'Cinq points, une recapture et quatre récepteurs.',
      trouble: 'orage',
      tempos: [118, 124, 130, 136],
      scene: {
        terminaux: [{ x: 51, l: 58, bas: 53, excite: true }],
        cibles: [{ x: 51, l: 98, haut: 66, genre: 'neurone' }],
        noms: [['Dopamine', 51, 60]],
      },
      points: {
        recDa: {
          nom: 'Recapture',
          note: 'de la dopamine',
          dit: 'Recapture de la dopamine',
          x: 51,
          y: 40,
          faux: 'c’est la cible du méthylphénidate',
        },
        d2: {
          nom: 'D2',
          note: 'dopamine',
          dit: 'Récepteur D2',
          x: 26,
          y: 74,
          faux: 'c’est la cible des antipsychotiques',
        },
        ht2a: {
          nom: '5‑HT2A',
          note: 'sérotonine',
          dit: 'Récepteur 5‑HT2A',
          x: 76,
          y: 74,
          faux: 'c’est une cible des antipsychotiques de deuxième génération',
        },
        h1: {
          nom: 'H1',
          note: 'histamine',
          dit: 'Récepteur H1',
          x: 26,
          y: 92,
          faux: 'c’est une cible des phénothiazines qui endorment',
        },
        m: {
          nom: 'Muscarinique',
          note: 'acétylcholine',
          dit: 'Récepteur muscarinique',
          x: 76,
          y: 92,
          faux: 'c’est la cible des correcteurs, comme la tropatépine',
        },
      },
      cartes: [
        [
          ['Halopéridol'],
          { d2: '-' },
          'première génération : il bloque fort le D2. Raideur et prolactine.',
        ],
        [
          ['Cyamémazine', 'Lévomépromazine'],
          { d2: '-', h1: '-' },
          'une phénothiazine : elle bloque le D2, et le H1 qui tient éveillé.',
          {
            ht2a: 'bloqué lui aussi. Cherche ce qui calme et ce qui endort.',
            m: 'bloqué lui aussi. Cherche ce qui calme et ce qui endort.',
          },
        ],
        [
          ['Rispéridone', 'Olanzapine', 'Quétiapine', 'Clozapine'],
          { d2: '-', ht2a: '-' },
          'deuxième génération : moins de raideur, mais du poids et du sucre.',
          {
            h1: 'souvent bloqué lui aussi. Cherche les deux cibles de cette génération.',
            m: 'parfois bloqué lui aussi. Cherche les deux cibles de cette génération.',
          },
        ],
        [
          ['Amisulpride'],
          { d2: '-' },
          'deuxième génération, mais elle ne bloque que la dopamine. Prolactine élevée.',
        ],
        [
          ['Aripiprazole'],
          { d2: '±', ht2a: '-' },
          'agoniste partiel du D2 : il règle la dopamine. Peu de poids, besoin de bouger.',
        ],
        [
          ['Méthylphénidate'],
          { recDa: '-' },
          'garde la dopamine dans la fente. Dans le TDAH, l’attention remonte.',
        ],
        [
          ['Tropatépine', 'Trihexyphénidyle'],
          { m: '-' },
          'un correcteur : il efface la raideur et le tremblement des neuroleptiques.',
        ],
      ],
      // Deux voix qui se coupent la parole, l’une grave et tordue, l’autre aiguë.
      morceau: {
        id: 'synapse-voix',
        key: 42,
        scale: [0, 1, 4, 5, 7, 8, 10],
        chords: [
          [0, 1, 0, 5],
          [1, 0, 6, 5],
        ],
        kick: 'x..x ..x. x..x ..x.',
        snare: '.... x... .... x.x.',
        hat: 'x.x. .x.x x.x. .x.x',
        bass: { synth: 'reese', pattern: '0--0 --1- 0--0 --5-' },
        arp: 'pluck',
        lead: 'chip',
        bright: 5800,
        melodies: [
          '0.0. ...7 .8.7 .... 1.1. ...8 .7.5 ....',
          '7-8- 7--- 0-1- 0--- 7-8- a--- 1-0- ....',
          '4..5 ..4. 1..0 .... a..8 ..7. 5..4 ....',
        ],
      },
    },
    {
      cle: 'edn-sprint-mini-synapse-psy-c',
      nom: 'Anxiété et sommeil',
      depart: 'Le neurone ne se calme pas. Touche l’endroit où le médicament agit.',
      accueil: 'Cinq points, un canal et quatre récepteurs.',
      trouble: 'orage',
      tempos: [100, 106, 112, 118],
      scene: {
        terminaux: [
          { x: 26, l: 48, bas: 53, excite: true },
          { x: 76, l: 46, bas: 53 },
        ],
        cibles: [{ x: 51, l: 98, haut: 66, genre: 'neurone' }],
        noms: [
          ['Glutamate : excite', 26, 60],
          ['GABA : freine', 76, 60],
        ],
      },
      points: {
        calcium: {
          nom: 'Canal calcique',
          x: 26,
          y: 36,
          faux: 'c’est la cible de la prégabaline',
        },
        gabaA: {
          nom: 'GABA‑A',
          note: 'GABA',
          dit: 'Récepteur GABA‑A',
          x: 76,
          y: 74,
          faux: 'c’est la cible des benzodiazépines',
        },
        ht1a: {
          nom: '5‑HT1A',
          note: 'sérotonine',
          dit: 'Récepteur 5‑HT1A',
          x: 26,
          y: 74,
          faux: 'c’est la cible de la buspirone',
        },
        h1: {
          nom: 'H1',
          note: 'histamine',
          dit: 'Récepteur H1',
          x: 26,
          y: 92,
          faux: 'c’est la cible des antihistaminiques, comme l’hydroxyzine',
        },
        mt: {
          nom: 'MT1 et MT2',
          note: 'mélatonine',
          dit: 'Récepteurs MT1 et MT2',
          x: 76,
          y: 92,
          faux: 'c’est la cible de la mélatonine',
        },
      },
      cartes: [
        [
          ['Oxazépam', 'Alprazolam', 'Bromazépam', 'Lorazépam'],
          { gabaA: '+' },
          'une benzodiazépine : le GABA freine mieux. 12 semaines au plus.',
        ],
        [
          ['Zolpidem', 'Zopiclone'],
          { gabaA: '+' },
          'apparenté aux benzodiazépines, sur le même récepteur. 4 semaines au plus.',
        ],
        [
          ['Étifoxine'],
          { gabaA: '+' },
          'renforce le GABA, sur un autre site que les benzodiazépines.',
        ],
        [
          ['Flumazénil'],
          { gabaA: '-' },
          'l’antidote : il prend la place des benzodiazépines sur leur récepteur.',
        ],
        [
          ['Prégabaline'],
          { calcium: '-' },
          'freine le canal calcique. Malgré son nom, elle ne touche pas le GABA.',
        ],
        [
          ['Hydroxyzine'],
          { h1: '-' },
          'un antihistaminique : il calme sans dépendance. ECG si risque de QT long.',
        ],
        [
          ['Doxylamine', 'Alimémazine'],
          { h1: '-' },
          'un antihistaminique qui endort. Quelques jours, et pas chez le sujet âgé.',
        ],
        [
          ['Buspirone'],
          { ht1a: '+' },
          'imite la sérotonine. Ni somnolence ni dépendance, effet en 2 à 3 semaines.',
        ],
        [
          ['Mélatonine'],
          { mt: '+' },
          'imite l’hormone de la nuit. Après 55 ans, 13 semaines au plus.',
        ],
      ],
      // Une berceuse à contretemps, qui descend toujours vers la même note.
      morceau: {
        id: 'synapse-berceuse',
        key: 44,
        scale: [0, 2, 3, 5, 7, 8, 10],
        chords: [
          [0, 2, 5, 6],
          [3, 5, 2, 0],
        ],
        kick: 'x... .... ..x. ....',
        snare: '.... .... x... ....',
        hat: '..x. ..x. ..x. ..x.',
        bass: { synth: 'sub', pattern: '0--- --4- 2--- ----' },
        arp: 'bell',
        lead: 'triangle',
        bright: 4200,
        swing: 0.2,
        melodies: [
          '7--- 4--- 2--- 0--- 5--- 4--- 2--- ----',
          '9-7- 5--- 7-5- 4--- 5-4- 2--- 0--- ....',
          '4--5 --4- 2--4 --2- 0--2 --0- 0--- ....',
        ],
      },
    },
  ],
};
