'use strict';

// La synapse, « Neurologie » (objectifs 330-12, 105, 106, 108, et les traitements des items 98 et 100).
// Un niveau : un dessin (scene), des points fixes posés dessus (x et y en % du dessin), des cartes.
// Une carte : les médicaments qui se relaient, les points à toucher (« - » : il bloque, « + » : il stimule),
// la phrase à retenir, puis ce qui n’est ni juste ni faux. Lieux d’action : MSD, RCP, et pour les
// antiépileptiques https://pmc.ncbi.nlm.nih.gov/articles/PMC11477610/
contenus.neuro = {
  matiere: 'neuro',
  niveaux: [
    {
      cle: 'edn-sprint-mini-synapse-neuro-a',
      nom: 'Épilepsie',
      depart: 'Un neurone s’emballe. Touche l’endroit où le médicament agit, avant la crise.',
      accueil: 'Cinq points, toujours les mêmes.',
      trouble: 'orage',
      tempos: [124, 130, 136, 142],
      scene: {
        terminaux: [
          { x: 27, l: 48, bas: 56, excite: true },
          { x: 75, l: 46, bas: 56 },
        ],
        cibles: [{ x: 51, l: 98, haut: 71, genre: 'neurone' }],
        noms: [
          ['Glutamate : excite', 27, 63],
          ['GABA : freine', 75, 63],
        ],
      },
      points: {
        sodium: {
          nom: 'Canal sodique',
          x: 27,
          y: 11,
          faux: 'c’est la cible de la carbamazépine',
        },
        calcium: {
          nom: 'Canal calcique',
          x: 27,
          y: 29,
          faux: 'c’est la cible de l’éthosuximide',
        },
        sv2a: {
          nom: 'SV2A',
          note: 'vésicules',
          x: 27,
          y: 47,
          faux: 'c’est la cible du lévétiracétam',
        },
        gabaT: {
          nom: 'GABA‑transaminase',
          x: 75,
          y: 38,
          faux: 'c’est la cible du vigabatrin',
        },
        gabaA: {
          nom: 'Récepteur GABA‑A',
          x: 75,
          y: 78,
          faux: 'c’est la cible des benzodiazépines',
        },
      },
      cartes: [
        [
          ['Carbamazépine', 'Oxcarbazépine'],
          { sodium: '-' },
          'bloque le canal sodique. À éviter si absences ou myoclonies.',
        ],
        [
          ['Lamotrigine'],
          { sodium: '-' },
          'bloque le canal sodique. Possible pendant la grossesse.',
        ],
        [
          ['Phénytoïne'],
          { sodium: '-' },
          'bloque le canal sodique. En perfusion, contre l’état de mal.',
        ],
        [
          ['Lacosamide'],
          { sodium: '-' },
          'bloque le canal sodique. Il allonge aussi le PR : ECG avant.',
        ],
        [
          ['Éthosuximide'],
          { calcium: '-' },
          'bloque le canal calcique du thalamus, d’où partent les absences.',
        ],
        [
          ['Gabapentine', 'Prégabaline'],
          { calcium: '-' },
          'freine le canal calcique. Malgré son nom, elle ne touche pas le GABA.',
        ],
        [
          ['Lévétiracétam', 'Brivaracétam'],
          { sv2a: '-' },
          'se fixe sur SV2A, une protéine des vésicules : moins de messager libéré.',
        ],
        [
          ['Vigabatrin'],
          { gabaT: '-' },
          'bloque l’enzyme qui détruit le GABA. Le GABA s’accumule et freine.',
        ],
        [
          ['Clobazam', 'Clonazépam', 'Diazépam'],
          { gabaA: '+' },
          'aide le GABA à ouvrir plus souvent le canal chlore de son récepteur.',
        ],
        [
          ['Phénobarbital'],
          { gabaA: '+' },
          'garde ouvert plus longtemps le canal chlore du récepteur GABA‑A.',
          { calcium: 'un peu, à forte dose. Cherche sa cible principale.' },
        ],
        [
          ['Valproate'],
          { sodium: '-', gabaT: '-' },
          'bloque le canal sodique et fait monter le GABA : un large spectre.',
          {
            calcium: 'un peu lui aussi. Cherche ses deux cibles principales.',
            gabaA: 'il reçoit plus de GABA. Cherche ce qui le fait monter.',
          },
        ],
        [
          ['Topiramate'],
          { sodium: '-', gabaA: '+' },
          'bloque le canal sodique et renforce le GABA : un large spectre.',
          { calcium: 'un peu lui aussi. Cherche ses deux cibles principales.' },
        ],
      ],
      // Un neurone qui s’emballe : une basse carrée haletante et un arpège qui bute sur la même note.
      morceau: {
        id: 'synapse-orage',
        key: 41,
        scale: [0, 1, 3, 5, 7, 8, 10],
        chords: [
          [0, 1, 0, 6],
          [3, 1, 5, 6],
        ],
        kick: 'x... x... x.x. x...',
        snare: '.... x... .... x..x',
        hat: 'x.xx x.x. x.xx x.xx',
        bass: { synth: 'square', pattern: '00.0 .0.0 00.0 .1.0' },
        arp: 'chip',
        lead: 'saw',
        bright: 6200,
        stabs: true,
        melodies: [
          '7.77 .7.8 7.5. 4... 7.77 .7.8 a.8. 7...',
          '4-4- 5-4- 3--- 1--- 4-4- 5-7- 8--- 7---',
          '0.4. 0.5. 0.4. 1... 0.4. 0.7. 8.7. 5...',
        ],
      },
    },
    {
      cle: 'edn-sprint-mini-synapse-neuro-b',
      nom: 'Parkinson',
      depart:
        'La dopamine s’épuise. Touche chaque endroit où le médicament agit, avant le blocage.',
      accueil: 'Sept points, du sang jusqu’au neurone d’en face.',
      trouble: 'panne',
      tempos: [108, 114, 120, 126],
      scene: {
        sang: { haut: 3, bas: 19 },
        terminaux: [{ x: 50, l: 58, haut: 21, bas: 62 }],
        cibles: [{ x: 50, l: 98, haut: 77, genre: 'neurone' }],
        noms: [['Sang', 55, 11]],
      },
      points: {
        ddc: {
          nom: 'Décarboxylase',
          note: 'de la dopa',
          dit: 'Décarboxylase de la dopa',
          x: 24,
          l: 40,
          y: 11,
          faux: 'c’est la cible du bensérazide et de la carbidopa',
        },
        comt: { nom: 'COMT', x: 80, y: 11, faux: 'c’est la cible de l’entacapone' },
        dopamine: {
          nom: 'Dopamine',
          note: 'réserves',
          x: 50,
          y: 43,
          faux: 'c’est la lévodopa qui la refait',
        },
        maob: { nom: 'MAO‑B', x: 84, y: 58, faux: 'c’est la cible de la rasagiline' },
        d2: {
          nom: 'D2',
          note: 'dopamine',
          dit: 'Récepteur D2',
          x: 18,
          y: 84,
          faux: 'c’est la cible du ropinirole',
        },
        m: {
          nom: 'Muscarinique',
          note: 'acétylcholine',
          dit: 'Récepteur muscarinique',
          x: 50,
          y: 84,
          faux: 'c’est la cible du trihexyphénidyle',
        },
        nmda: {
          nom: 'NMDA',
          note: 'glutamate',
          dit: 'Récepteur NMDA',
          x: 82,
          y: 84,
          faux: 'c’est la cible de l’amantadine',
        },
      },
      cartes: [
        [
          ['Lévodopa + bensérazide', 'Lévodopa + carbidopa'],
          { dopamine: '+', ddc: '-' },
          'la lévodopa devient dopamine dans le cerveau, l’autre la protège dans le sang.',
        ],
        [
          ['Lévodopa + carbidopa + entacapone'],
          { dopamine: '+', ddc: '-', comt: '-' },
          'deux enzymes bloquées dans le sang, plus de lévodopa au cerveau.',
        ],
        [
          ['Entacapone'],
          { comt: '-' },
          'bloque la COMT dans le sang. Prolonge la lévodopa, jamais seule.',
        ],
        [
          ['Rasagiline', 'Sélégiline'],
          { maob: '-' },
          'bloque l’enzyme qui détruit la dopamine dans le cerveau.',
        ],
        [
          ['Pramipexole', 'Ropinirole', 'Rotigotine'],
          { d2: '+' },
          'imite la dopamine sur ses récepteurs. Prévenir : jeu, achats, sexe.',
        ],
        [
          ['Apomorphine'],
          { d2: '+' },
          'imite la dopamine. Sous la peau, elle débloque en quelques minutes.',
        ],
        [
          ['Trihexyphénidyle', 'Tropatépine'],
          { m: '-' },
          'bloque l’acétylcholine, trop forte quand la dopamine manque.',
        ],
        [
          ['Amantadine'],
          { nmda: '-' },
          'bloque le récepteur NMDA. Contre les mouvements en trop dus à la lévodopa.',
          {
            dopamine: 'elle en libère un peu. Cherche sa cible principale.',
            m: 'un peu elle aussi. Cherche sa cible principale.',
          },
        ],
        [
          ['Métoclopramide'],
          { d2: '-' },
          'bloque la dopamine : interdit dans la maladie de Parkinson.',
        ],
      ],
      // La marche qui hésite, puis repart : une basse pincée à petits pas, des silences au milieu des phrases.
      morceau: {
        id: 'synapse-dopa',
        key: 45,
        scale: [0, 2, 3, 5, 7, 9, 10],
        chords: [
          [0, 3, 6, 4],
          [2, 5, 3, 4],
        ],
        kick: 'x..x ..x. x..x ....',
        snare: '.... x... .... x...',
        hat: 'x.x. xx.. x.x. x.xx',
        bass: { synth: 'pluck', pattern: '0..0 ..2. 0..0 .4.2' },
        arp: 'piano',
        lead: 'square',
        bright: 4800,
        swing: 0.16,
        melodies: [
          '0.0. 2.4. 7--- .... 6.6. 4.2. 4--- ....',
          '4..4 ..5. 7--- 5--- 4..4 ..2. 0--- ....',
          '7-6- 4--- 5-4- 2--- 4-2- 0--- 2-4- 7---',
        ],
      },
    },
    {
      cle: 'edn-sprint-mini-synapse-neuro-c',
      nom: 'Mémoire et muscle',
      depart:
        'Le message ne passe plus, au cerveau ou au muscle. Touche l’endroit où le médicament agit.',
      accueil: 'Cinq points, entre le cerveau et le muscle.',
      trouble: 'panne',
      tempos: [116, 122, 128, 134],
      scene: {
        terminaux: [
          { x: 25, l: 44, bas: 53 },
          { x: 75, l: 46, bas: 53 },
        ],
        cibles: [
          { x: 24, l: 46, haut: 74, genre: 'neurone' },
          { x: 76, l: 46, haut: 74, genre: 'muscle' },
        ],
        noms: [
          ['Dans le cerveau', 25, 26],
          ['Vers le muscle', 75, 26],
        ],
      },
      points: {
        gabaB: {
          nom: 'GABA‑B',
          note: 'moelle',
          dit: 'Récepteur GABA‑B',
          x: 75,
          y: 10,
          faux: 'c’est la cible du baclofène',
        },
        vesicules: {
          nom: 'Vésicules',
          note: 'acétylcholine',
          x: 75,
          y: 42,
          faux: 'c’est la cible de la toxine botulique',
        },
        ache: {
          nom: 'Cholinestérase',
          x: 50,
          y: 63,
          faux: 'c’est la cible du donépézil et de la pyridostigmine',
        },
        nmda: {
          nom: 'NMDA',
          note: 'glutamate',
          dit: 'Récepteur NMDA',
          x: 24,
          y: 83,
          faux: 'c’est la cible de la mémantine',
        },
        calcium: {
          nom: 'Calcium',
          note: 'du muscle',
          dit: 'Calcium du muscle',
          x: 76,
          y: 83,
          faux: 'c’est la cible du dantrolène',
        },
      },
      cartes: [
        [
          ['Donépézil', 'Rivastigmine', 'Galantamine'],
          { ache: '-' },
          'protège l’acétylcholine du cerveau. Pouls lent et nausées possibles.',
        ],
        [['Mémantine'], { nmda: '-' }, 'bloque le récepteur NMDA, que le glutamate stimule trop.'],
        [
          ['Pyridostigmine', 'Néostigmine', 'Ambénonium'],
          { ache: '-' },
          'protège l’acétylcholine du muscle : la force revient dans la myasthénie.',
        ],
        [
          ['Toxine botulique'],
          { vesicules: '-' },
          'empêche les vésicules de libérer l’acétylcholine, environ 3 mois.',
        ],
        [
          ['Baclofène'],
          { gabaB: '+' },
          'imite le GABA et calme le motoneurone. Jamais d’arrêt brutal.',
        ],
        [
          ['Dantrolène'],
          { calcium: '-' },
          'retient le calcium dans le muscle. Traite aussi l’hyperthermie maligne.',
        ],
      ],
      // Question du nerf, réponse du muscle : deux notes hautes, deux coups de basse.
      morceau: {
        id: 'synapse-jonction',
        key: 40,
        scale: [0, 2, 4, 5, 7, 9, 10],
        chords: [
          [0, 6, 3, 0],
          [4, 3, 6, 0],
        ],
        kick: 'x... ..x. x... ..x.',
        snare: '.... x... .... x.x.',
        hat: '..x. ..x. ..x. ..xx',
        bass: { synth: 'saw', pattern: '..00 ..0. ..00 ..4.' },
        arp: 'triangle',
        lead: 'pluck',
        bright: 5600,
        stabs: true,
        melodies: [
          '77.. ..5. 44.. .... 99.. ..7. 55.. ....',
          '4--- 77.. 5--- 44.. 2--- 55.. 4--- ....',
          '0.2. 4.5. 7--- .... 9.7. 5.4. 2--- ....',
        ],
      },
    },
    {
      cle: 'edn-sprint-mini-synapse-neuro-d',
      nom: 'Migraine',
      depart:
        'Un vaisseau des méninges bat de plus en plus fort. Touche l’endroit où le médicament agit.',
      accueil: 'Quatre points, du nerf au vaisseau.',
      trouble: 'battement',
      tempos: [104, 110, 116, 122],
      scene: {
        terminaux: [{ x: 50, l: 56, bas: 44 }],
        cibles: [{ x: 50, l: 98, haut: 74, genre: 'vaisseau' }],
        noms: [
          ['Nerf trijumeau', 78, 10],
          ['Vaisseau des méninges', 50, 94],
        ],
      },
      points: {
        triptan: {
          nom: '5‑HT1B/1D',
          note: 'sérotonine',
          dit: 'Récepteur 5‑HT1B/1D',
          x: 50,
          y: 31,
          faux: 'c’est la cible des triptans',
        },
        cgrp: {
          nom: 'CGRP',
          note: 'messager',
          x: 50,
          y: 56,
          faux: 'c’est la cible du galcanézumab',
        },
        rcgrp: {
          nom: 'Récepteur',
          note: 'du CGRP',
          dit: 'Récepteur du CGRP',
          x: 24,
          y: 78,
          faux: 'c’est la cible des gépants et de l’érénumab',
        },
        cox: {
          nom: 'COX',
          note: 'prostaglandines',
          x: 76,
          y: 78,
          faux: 'c’est la cible des AINS',
        },
      },
      cartes: [
        [
          ['Sumatriptan', 'Zolmitriptan', 'Élétriptan'],
          { triptan: '+' },
          'imite la sérotonine : le vaisseau se resserre. Jamais après un infarctus.',
          { cgrp: 'il en libère moins, c’est vrai. Cherche d’où vient ce freinage.' },
        ],
        [
          ['Ibuprofène', 'Kétoprofène'],
          { cox: '-' },
          'bloque la COX : moins de prostaglandines, donc moins d’inflammation.',
        ],
        [
          ['Érénumab'],
          { rcgrp: '-' },
          'anticorps contre le récepteur du CGRP. En fond, une injection par mois.',
        ],
        [
          ['Galcanézumab'],
          { cgrp: '-' },
          'anticorps contre le CGRP lui‑même. En fond, une injection par mois.',
        ],
        [
          ['Rimégépant'],
          { rcgrp: '-' },
          'bloque le récepteur du CGRP. En comprimé, contre la crise ou en fond.',
        ],
      ],
      // Une pulsation lourde, à mi‑tempo, sous une mélodie qui monte par vagues.
      morceau: {
        id: 'synapse-pouls',
        key: 38,
        scale: [0, 2, 3, 5, 7, 8, 11],
        chords: [
          [0, 5, 3, 4],
          [5, 3, 0, 4],
        ],
        kick: 'x..x .... x..x ....',
        snare: '.... .... x... ....',
        hat: 'x.x. x.x. x.x. x.xx',
        bass: { synth: 'reese', pattern: '0--- ---- 0-4- 2---' },
        arp: 'bell',
        lead: 'triangle',
        bright: 5000,
        swing: 0.08,
        melodies: [
          '0--- 2--- 4--- 7--- 6--- 4--- 7--- ----',
          '7--5 --4- 2--- .... 5--4 --2- 0--- ....',
          '4.4. 5.4. 7--- 5--- 4.4. 2.1. 0--- ....',
        ],
      },
    },
  ],
};
