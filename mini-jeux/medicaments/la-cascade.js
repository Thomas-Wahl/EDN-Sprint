'use strict';

{
  const $ = (id) => document.getElementById(id);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Contenu : famille « Sang » (objectifs 330-06 à 330-08) ----------
  // Couleur, pictogramme et motifs d’arpège viennent de la matière du jeu principal (data/themes.js).
  const matiere = 'hemato',
    theme = themes[matiere];

  // Trois jeux de réponses fixes. « faux » termine le message quand le choix est mauvais.
  // Niveau 1 : les points de la cascade, dans l’ordre du courant. « voie » : la piste coupée par le verrou.
  const points = {
    cox: { nom: 'COX‑1', faux: 'c’est la cible de l’aspirine', voie: 'lead' },
    p2y12: { nom: 'P2Y12', faux: 'c’est la cible du clopidogrel', voie: 'drums' },
    k: { nom: 'Vitamine K', faux: 'c’est la cible des AVK', voie: 'pad', suivant: 'xa' },
    xa: { nom: 'Xa', faux: 'c’est la cible de l’apixaban', voie: 'bass', suivant: 'iia' },
    iia: {
      nom: 'IIa',
      note: 'thrombine',
      faux: 'c’est la cible du dabigatran',
      voie: 'drums',
      suivant: 'fibrine',
    },
    fibrine: { nom: 'Fibrine', faux: 'c’est la cible de l’altéplase', voie: 'lead' },
  };
  // Niveau 2 : la prise de sang, puis l’antidote. Plaquettes et clairance se demandent au départ pour tous :
  // elles ne sont donc jamais fausses.
  const tube = 'M8 3h8M9 3v14a3 3 0 0 0 6 0V3',
    flacon =
      'M8.500 3h7v3.500h-7ZM9 6.500v2L6.500 11v8.500a1.500 1.500 0 0 0 1.500 1.500h8a1.500 1.500 0 0 0 1.500-1.500V11L15 8.500v-2';
  const analyses = {
    inr: { nom: 'INR', faux: 'il ne suit que les AVK', trait: `${tube}M9 11h6` },
    antixa: {
      nom: 'Anti‑Xa',
      faux: 'il règle la dose de l’héparine non fractionnée',
      trait: `${tube}M10.500 11l3 4m0-4-3 4`,
    },
    plaquettes: {
      nom: 'Plaquettes',
      faux: '',
      trait:
        'M4 9a3.500 3.500 0 1 0 7 0 3.500 3.500 0 1 0-7 0M13 7a3 3 0 1 0 6 0 3 3 0 1 0-6 0M9.500 17a3.500 3.500 0 1 0 7 0 3.500 3.500 0 1 0-7 0',
    },
    clairance: {
      nom: 'Clairance',
      faux: '',
      trait:
        'M14 4C7 1 3 5 5 13c2 8 10 8 10 2 0-3-4-4-3-7 .5-1.500 2-1.500 3-3ZM11.500 11.500c5-1 7 2 7 8.500',
    },
  };
  const antidotes = {
    vitk: {
      nom: 'Vitamine K',
      faux: 'elle ne répare que l’effet des AVK',
      trait: `${flacon}M10 13v5m4-5-4 2.500 4 2.500`,
    },
    ccp: {
      nom: 'CCP',
      faux: 'ici, un antidote précis existe',
      trait: 'M7 4h10v11a3 3 0 0 1-3 3h-4a3 3 0 0 1-3-3ZM12 18v4M12 2v2M7 9h10',
    },
    protamine: {
      nom: 'Protamine',
      faux: 'elle ne neutralise que les héparines',
      trait: `${flacon}M9.500 15.500h5`,
    },
    idarucizumab: {
      nom: 'Idarucizumab',
      faux: 'il ne capte que le dabigatran',
      trait: 'M12 21v-9L6.500 5M12 12l5.500-7M10 21v-8M3.800 7.200l5 6M20.200 7.200l-5 6',
    },
  };

  // Une carte par classe : à chaque passage, un autre médicament de la classe est sur la boîte.
  const classes = {
    cox: ['Aspirine', 'un antiagrégant', 'Aspirine'],
    p2y12: ['Anti‑P2Y12', 'un antiagrégant', 'Clopidogrel', 'Ticagrélor', 'Prasugrel'],
    hnf: ['HNF', 'une héparine non fractionnée', 'Héparine sodique', 'Héparine calcique'],
    hbpm: ['HBPM', 'une HBPM', 'Énoxaparine', 'Tinzaparine', 'Daltéparine'],
    pentasaccharide: ['Fondaparinux', 'un pentasaccharide', 'Fondaparinux'],
    heparinoide: ['Danaparoïde', 'un héparinoïde', 'Danaparoïde'],
    thrombine: ['Argatroban', 'un anticoagulant injectable', 'Argatroban'],
    avk: ['AVK', 'un AVK', 'Warfarine', 'Fluindione', 'Acénocoumarol'],
    antiXa: ['AOD anti‑Xa', 'un AOD', 'Apixaban', 'Rivaroxaban'],
    antiIIa: ['Dabigatran', 'un AOD', 'Dabigatran'],
    lyse: ['Fibrinolytique', 'un fibrinolytique', 'Altéplase', 'Ténectéplase'],
  };
  // Une étape : les réponses à trouver, la phrase à retenir, puis les « rares » : ce qui n’est ni juste ni faux.
  const unPeu = { iia: 'un peu bloqué lui aussi. Cherche le facteur le plus touché.' },
    plusHaut = 'il en manque aussi. Cherche plus haut, là où le foie se bloque.',
    auDepart = {
      clairance: 'mesurée au départ pour tous. Cherche le suivi propre à ce médicament.',
      plaquettes: 'comptées au départ pour tous. Cherche ce qui est propre à ce médicament.',
    },
    pasEnRoutine = { ...auDepart, antixa: 'dosage possible en cas de doute, mais pas de routine.' };
  const niveaux = [
    {
      cle: 'edn-sprint-mini-cascade-sang',
      nom: 'Les verrous',
      quoi: 'Pose le verrou là où ce médicament agit',
      depart:
        'Un caillot grossit en rythme. Pose le verrou là où le médicament agit, avant que le vaisseau se ferme.',
      accueil: 'Six points, toujours les mêmes.',
      tempos: [122, 128, 134, 140],
      etapes: [{ cibles: points, question: 'où poser le verrou\u00a0?', mesures: 5, bouche: true }],
      cartes: [
        [
          'cox',
          [['cox'], 'La plaquette ne fabrique plus de thromboxane A2, et cela pour toute sa vie.'],
        ],
        ['p2y12', [['p2y12'], 'Il bloque le récepteur de l’ADP : les plaquettes s’activent mal.']],
        ['hnf', [['xa', 'iia'], 'Par l’antithrombine, elle bloque autant le Xa que le IIa.']],
        ['hbpm', [['xa'], 'Par l’antithrombine, elle bloque surtout le Xa.', unPeu]],
        ['pentasaccharide', [['xa'], 'Par l’antithrombine, il bloque le Xa seul.']],
        ['heparinoide', [['xa'], 'Par l’antithrombine, il bloque surtout le Xa.', unPeu]],
        ['thrombine', [['iia'], 'Il bloque le IIa (thrombine) directement, sans antithrombine.']],
        [
          'avk',
          [
            ['k'],
            'Sans vitamine K, le foie ne termine plus les facteurs II, VII, IX et X.',
            { xa: plusHaut, iia: plusHaut },
          ],
        ],
        ['antiXa', [['xa'], 'Il bloque le Xa directement, sans antithrombine.']],
        ['antiIIa', [['iia'], 'Il bloque le IIa (thrombine) directement.']],
        ['lyse', [['fibrine'], 'Il active le plasminogène en plasmine, qui découpe la fibrine.']],
      ],
    },
    {
      cle: 'edn-sprint-mini-cascade-sang-2',
      nom: 'Les antidotes',
      quoi: 'Demande la bonne prise de sang, puis donne l’antidote',
      depart:
        'Pour chaque médicament : l’analyse à demander, puis l’antidote en cas d’hémorragie grave. Un voyant sur la boîte par réponse à trouver.',
      accueil: 'Quatre analyses, puis quatre antidotes, toujours les mêmes.',
      tempos: [108, 114, 120, 126],
      etapes: [
        { cibles: analyses, question: 'quelle analyse demander\u00a0?', mesures: 5 },
        {
          cibles: antidotes,
          question: 'hémorragie grave, quel antidote\u00a0?',
          mesures: 5,
          bouche: true,
        },
      ],
      // Le premier élément : les verrous que ce médicament a posés sur la cascade.
      cartes: [
        [
          'avk',
          [['inr'], 'L’INR dit si la dose est bonne : entre 2 et 3 le plus souvent.', auDepart],
          [
            ['vitk', 'ccp'],
            'Le CCP rend les facteurs tout de suite, la vitamine K prend le relais.',
          ],
          ['k'],
        ],
        [
          'hnf',
          [
            ['antixa', 'plaquettes'],
            'L’anti‑Xa (ou le TCA) règle la dose, les plaquettes dépistent la TIH.',
            auDepart,
          ],
          [['protamine'], 'Elle neutralise l’héparine aussitôt.'],
          ['xa', 'iia'],
        ],
        [
          'hbpm',
          [
            ['clairance'],
            'Éliminée par le rein : la clairance avant de commencer, puis aucun dosage.',
            {
              ...pasEnRoutine,
              plaquettes: 'à suivre seulement après une chirurgie ou une héparine récente.',
            },
          ],
          [['protamine'], 'Elle ne neutralise une HBPM qu’en partie.'],
          ['xa'],
        ],
        [
          'pentasaccharide',
          [['clairance'], 'Éliminé par le rein : à éviter sous 30 mL/min.', pasEnRoutine],
          [['ccp'], 'Pas d’antidote : la protamine ne fait rien, un CCP en dernier recours.'],
          ['xa'],
        ],
        [
          'antiXa',
          [
            ['clairance'],
            'Aucun dosage de routine : la clairance, au moins une fois par an.',
            pasEnRoutine,
          ],
          [['ccp'], 'Aucun antidote spécifique disponible en France : CCP à forte dose.'],
          ['xa'],
        ],
        [
          'antiIIa',
          [['clairance'], 'Éliminé surtout par le rein : contre-indiqué sous 30 mL/min.', auDepart],
          [
            ['idarucizumab'],
            'Cet anticorps capte le dabigatran en quelques minutes.',
            { ccp: 'seulement si l’antidote précis manque. Cherche mieux.' },
          ],
          ['iia'],
        ],
      ],
    },
  ];
  const antidote = niveaux[1];
  for (const n of niveaux)
    n.cartes = n.cartes.map(([classe, ...reste]) => {
      const [nom, est, ...noms] = classes[classe],
        verrous = n === antidote ? reste.pop() : [];
      return {
        classe,
        nom,
        est,
        noms,
        verrous,
        etapes: reste.map(([effets, retenir, rares = {}], i) => ({
          ...n.etapes[i],
          effets,
          retenir,
          rares,
        })),
      };
    });
  // « vitamine K et CCP » : pas de majuscule au milieu d’une phrase, sauf pour les sigles.
  const bas = (nom) => (/^.[a-zà-ÿ].{2}/.test(nom) ? nom[0].toLowerCase() + nom.slice(1) : nom),
    haut = (texte) => texte[0].toUpperCase() + texte.slice(1),
    liste = (cles, cibles) => cles.map((k) => bas(cibles[k].nom)).join(' et ');

  // ---------- Progression par niveau : « su » vaut 1 quand tout est trouvé du premier coup, sans aide ----------
  const lire = (n) => {
    const vide = { su: {}, aide: true, tempo: 0, record: 0, tour: {} };
    try {
      return { ...vide, ...JSON.parse(localStorage.getItem(n.cle)) };
    } catch {
      return vide;
    }
  };
  let niveau, sauve;
  const sues = (n, s) => n.cartes.filter((x) => s.su[x.classe]).length;
  function garder() {
    try {
      localStorage.setItem(niveau.cle, JSON.stringify(sauve));
    } catch {}
    noterBilan(
      'la-cascade',
      niveaux.map((n) => [n.nom, sues(n, lire(n)), n.cartes.length]),
    );
  }

  // ---------- Musique ----------
  // Deux morceaux propres à ce jeu. Le son se bouche avec le vaisseau ; un verrou bien posé coupe sa piste,
  // puis tout repart au drop, quand le sang passe à nouveau.
  const morceaux = [
    // Une cascade : l’arpège et la mélodie tombent marche après marche sur une techno roulante.
    {
      id: 'cascade-chute',
      key: 43,
      scale: [0, 2, 3, 5, 7, 8, 10],
      chords: [
        [0, 6, 5, 4],
        [3, 2, 6, 0],
      ],
      kick: 'x... x... x... x..x',
      snare: '.... x... .... x...',
      hat: '..x. ..xx ..x. .xx.',
      bass: { synth: 'square', pattern: '.0.0 .00. .0.4 .20.' },
      arp: 'bell',
      lead: 'pluck',
      bright: 6000,
      stabs: true,
      melodies: [
        '9-7- 6-4- 2--- 0... 7-6- 4-2- 0--- ....',
        '7--6 --4- 6--4 --2- 4--2 --0- 2--- 0---',
        '9.7. 6.7. 4.6. 2.4. 7.6. 4.2. 0--- ....',
      ],
    },
    // Breakbeat en sirène : deux notes qui s’appellent, jusqu’à ce que l’antidote ouvre la serrure.
    {
      id: 'cascade-cle',
      key: 46,
      scale: [0, 1, 3, 5, 7, 8, 11],
      chords: [
        [0, 5, 3, 4],
        [5, 1, 4, 0],
      ],
      kick: 'x..x .... ..x. ..x.',
      snare: '.... x..x .... x...',
      hat: 'x.x. x.xx x.x. x.x.',
      bass: { synth: 'pluck', pattern: '0.0. ..0. 4.0. ..2.' },
      arp: 'pluck',
      lead: 'square',
      bright: 5400,
      swing: 0.12,
      melodies: [
        '4--- 2--- 4--- 2--- 5--- 4--- 2-4- 0---',
        '7--4 --7- 8--7 --4- 5--4 --2- 4--- ....',
        '0.2. 4... 4.5. 4... 7.5. 4.2. 0--- ....',
      ],
    },
  ];
  niveaux.forEach((n, i) => (n.morceau = morceaux[i]));

  const volume = 0.5,
    ouvert = 18000,
    ferme = 620, // coupure du filtre quand le vaisseau est bouché, en hertz
    voies = {};
  let audio,
    musique,
    voileSon,
    bouchon,
    muet = sonCoupe();
  function ouvrirSon() {
    if (audio) return;
    audio = new (window.AudioContext || window.webkitAudioContext)();
    musique = new SprintMusic(audio);
    musique.bus.gain.value = muet ? 0 : volume;
    // Un filtre refermé un instant après une erreur, puis celui qui suit le caillot.
    voileSon = audio.createBiquadFilter();
    bouchon = audio.createBiquadFilter();
    voileSon.frequency.value = bouchon.frequency.value = ouvert;
    musique.pump.disconnect();
    musique.pump.connect(voileSon).connect(bouchon).connect(musique.bus);
    // Une vanne par piste.
    for (const voie of ['drums', 'bass', 'pad', 'lead']) {
      const canal = musique.channels[voie],
        porte = audio.createGain();
      canal.disconnect();
      canal.connect(porte).connect(voie === 'drums' ? bouchon : musique.pump);
      voies[voie] = porte.gain;
    }
  }
  function couper(voie, t) {
    voies[voie].setTargetAtTime(0, t, 0.03);
    // L’écho de la mélodie ne passe pas par sa piste : il se coupe avec elle.
    if (voie === 'lead') musique.echoSend.gain.setTargetAtTime(0, t, 0.03);
  }
  // Le filtre se ferme de « de » à « a », puis reste où il en est quand on le fige.
  let fermeture = null;
  function boucher(de, a) {
    fermeture = { de, a };
    bouchon.frequency.cancelScheduledValues(de);
    bouchon.frequency.setValueAtTime(ouvert, de);
    bouchon.frequency.exponentialRampToValueAtTime(ferme, a);
  }
  function figer(t) {
    if (!fermeture) return;
    const part = Math.max(0, Math.min(1, (t - fermeture.de) / (fermeture.a - fermeture.de)));
    bouchon.frequency.cancelScheduledValues(t);
    bouchon.frequency.setValueAtTime(ouvert * (ferme / ouvert) ** part, t);
    fermeture = null;
  }
  function deboucher(t) {
    fermeture = null;
    bouchon.frequency.cancelScheduledValues(t);
    bouchon.frequency.setValueAtTime(ouvert, t);
    for (const voie in voies) voies[voie].setTargetAtTime(1, t, 0.01);
    musique.echoSend.gain.setTargetAtTime(0.2, t, 0.01);
  }
  function jouerPas(pas, t) {
    const a = partie.carte,
      e = musique.pulse(
        pas,
        15 / partie.bpm,
        !a ? 1 : a.e.bouche ? 3 : 2,
        theme,
        niveau.morceau,
        1,
        t,
      );
    if (e.drop) partie.drops.push(t);
  }
  // Chaque bonne réponse monte d’une note dans l’accord, sur la prochaine double croche.
  function noteDe(rang) {
    const pas = 15 / partie.bpm,
      t = audio.currentTime + 0.01,
      quand = partie.debut + Math.ceil((t - partie.debut) / pas) * pas,
      midi = scaleNote(niveau.morceau, rang * 2) + 24;
    musique.synth('bell', midi, quand, pas * 3, 0.13, 'fx', 5000, false);
    musique.synth('triangle', midi - 12, quand, pas * 2, 0.1, 'fx');
  }
  function sonFaux() {
    const t = audio.currentTime;
    musique.sfx('wrong');
    voileSon.frequency.cancelScheduledValues(t);
    voileSon.frequency.setValueAtTime(400, t);
    voileSon.frequency.exponentialRampToValueAtTime(ouvert, t + 120 / partie.bpm);
  }

  // ---------- Partie ----------
  let partie = null,
    enPause = false,
    finA = 0;
  const temps = () => 60 / partie.bpm,
    dateDe = (mesure) => partie.debut + mesure * 4 * temps();
  // Ordre au hasard, sans deux cartes de suite aux mêmes réponses tant que c’est possible.
  function melanger(cartes) {
    const profil = (x) => JSON.stringify(x?.etapes.map((e) => e.effets)),
      reste = cartes
        .map((x) => [Math.random(), x])
        .sort((a, b) => a[0] - b[0])
        .map((x) => x[1]),
      file = [];
    while (reste.length) {
      const avant = profil(file.at(-1)),
        i = Math.max(
          0,
          reste.findIndex((x) => profil(x) !== avant),
        );
      file.push(...reste.splice(i, 1));
    }
    return file;
  }
  async function lancer() {
    ouvrirSon();
    await holdClock(audio, false);
    partie = {
      bpm: niveau.tempos[sauve.tempo],
      debut: audio.currentTime + 0.12,
      pas: 0, // prochaine double croche à programmer
      file: melanger(niveau.cartes),
      carte: null,
      change: 1, // mesure où arrive la carte suivante
      sues: new Set(),
      vues: new Set(),
      ratees: new Set(),
      drops: [],
      serie: 0,
      points: 0,
      finie: false,
    };
    musique.resetArrangement();
    deboucher(audio.currentTime);
    vider();
    $('accueil').hidden = $('bilan').hidden = true;
    $('pause').disabled = false;
    dire(
      sauve.aide
        ? 'Si tu hésites, la réponse s’allume en jaune.'
        : 'Un voyant sur la boîte par réponse à trouver.',
    );
    mesurer();
  }
  // Appelée au moment de programmer chaque mesure : carte ou étape suivante, révélation, retour du sang.
  function mesure(n, quand) {
    const a = partie.carte;
    if (n === partie.change) suivante(n, quand);
    else if (!a) return;
    else if (n === a.limite) {
      a.sonne = quand;
      if (!a.e.bouche) return;
      if (complet(a)) liberer(quand);
      else {
        // Le vaisseau s’est fermé : le drop attend une mesure, le temps de voir la réponse.
        musique.buildBar = null;
        musique.dropBar = n + 1;
      }
    } else if (a.sonne && n === a.reprise) etapeSuivante(n, quand);
    else if (a.sonne && a.e.bouche && !a.libere && n === a.limite + 1) liberer(quand);
  }
  function liberer(quand) {
    partie.carte.libere = quand;
    deboucher(quand);
  }
  function suivante(n, quand) {
    const x = partie.file.shift();
    if (!x) {
      finir();
      return;
    }
    const tour = sauve.tour[x.classe] ?? 0;
    sauve.tour[x.classe] = (tour + 1) % x.noms.length;
    partie.carte = {
      x,
      nom: x.noms[tour % x.noms.length],
      rang: -1, // étape en cours
      debut: quand,
      rate: false,
      aidee: false,
      // Première rencontre : la réponse s’allume si elle tarde.
      essai:
        !partie.vues.has(x.classe) &&
        (sauve.aide === 'toutes' || (sauve.aide && !sauve.su[x.classe])),
      perdue: perdue(sauve, x.classe), // l’aide revient, plus tôt
    };
    partie.vues.add(x.classe);
    partie.change = Infinity;
    emballer(partie.carte.nom);
    etapeSuivante(n, quand);
  }
  function etapeSuivante(n, quand) {
    const a = partie.carte,
      e = a.x.etapes[++a.rang];
    Object.assign(a, {
      e,
      etats: {}, // par réponse : juste, faux, montre
      fautes: 0,
      libre: quand + 0.15, // un appui parti pour la carte précédente ne compte pas
      ouverte: quand,
      limite: n + e.mesures,
      prevue: dateDe(n + e.mesures),
      reprise: null,
      sonne: 0,
      libere: 0,
      plein: null, // taille du caillot quand la dernière réponse est tombée
      revele: false,
      guide: null,
      secours: quand + temps() * (a.perdue ? 2 : 4),
    });
    musique.buildBar = musique.dropBar = null;
    deboucher(quand);
    if (e.bouche) {
      musique.buildBar = a.limite - 1;
      musique.dropBar = a.limite;
      boucher(quand, a.prevue);
    }
    vider();
    dire(`${a.nom} : ${e.question}`);
  }
  const complet = (a) => a.e.effets.every((k) => a.etats[k]);

  // Une réponse : un point de la cascade, une analyse ou un antidote.
  function repondre(k) {
    const a = partie?.carte;
    if (!a || enPause || a.sonne || partie.finie) return;
    const t = audio.currentTime;
    if (t < a.libre || !a.e.cibles[k] || a.etats[k] || complet(a)) return;
    const { nom, faux, voie } = a.e.cibles[k];
    if (a.e.effets.includes(k)) {
      etat(k, 'juste');
      noteDe(a.e.effets.filter((q) => a.etats[q] === 'juste').length);
      if (voie) couper(voie, t);
      dire(`✓ ${nom}`, 'oui');
      if (a.guide) {
        a.guide = null;
        eteindre();
      }
      a.secours = t + temps() * 2;
      if (complet(a)) conclure(t);
    } else if (a.e.rares[k]) {
      hesiter(k);
      dire(`${nom} : ${a.e.rares[k]}`, 'doute');
    } else {
      a.fautes++;
      partie.serie = 0;
      etat(k, 'faux');
      sonFaux();
      dire(`✗ ${nom} : ${faux}.`, 'non');
      mesurer();
    }
  }
  // Tout est trouvé : la suite part dès la mesure suivante.
  function conclure(t) {
    const a = partie.carte,
      n = Math.ceil(partie.pas / 16);
    a.plein = bouchage(a, t);
    if (a.e.bouche) figer(t);
    if (n >= a.limite) return;
    a.limite = n;
    if (!a.e.bouche) return;
    musique.dropBar = n;
    musique.buildBar = null;
    const reste = dateDe(n) - audio.currentTime;
    if (reste > 0.5) musique.riser(audio.currentTime, reste);
  }
  // Ce qui manque s’affiche tout seul, en jaune, avec la phrase à retenir.
  function reveler() {
    const a = partie.carte,
      { x, e } = a,
      oublis = e.effets.filter((k) => !a.etats[k]),
      rate = a.fautes > 0 || oublis.length > 0,
      derniere = a.rang === x.etapes.length - 1;
    a.revele = true;
    a.rate ||= rate;
    eteindre();
    for (const k of oublis) etat(k, 'montre');
    $('scene').classList.add('fini');
    if (!oublis.length && e.bouche) secouer();
    const phrase = niveau === antidote ? e.retenir : `${a.nom}, ${x.est}. ${e.retenir}`,
      il = oublis.length && niveau === antidote ? `Il fallait : ${liste(oublis, e.cibles)}. ` : '';
    dire(`${rate ? '✗' : '✓'} ${il}${phrase}`, rate ? 'non' : 'oui');
    // Trois mesures pour lire une correction, deux quand tout est bon.
    const suite = a.limite + (rate || a.essai ? 3 : 2);
    if (derniere) {
      partie.change = suite;
      noter(a);
    } else a.reprise = suite;
    if (rate) partie.serie = 0;
    mesurer();
  }
  function noter(a) {
    const { classe, etapes } = a.x;
    if (!a.rate) {
      partie.serie++;
      partie.points +=
        (a.aidee ? 50 : 100) * etapes.reduce((n, e) => n + e.effets.length, 0) +
        Math.round(Math.max(0, a.prevue - a.sonne) / (temps() * 4)) * 25 +
        Math.min(10, partie.serie) * 10;
      if (partie.serie % 5 === 0) feliciter(`Série de ${partie.serie}`);
    }
    // Trouvée avec l’aide ou ratée, la classe revient bientôt, avec un autre médicament.
    if (a.rate || a.aidee) partie.file.splice(Math.min(partie.file.length, 3), 0, a.x);
    else partie.sues.add(classe);
    if (a.rate && !a.essai) {
      partie.ratees.add(classe);
      sauve.su[classe] = 0;
    } else if (!a.rate && !a.aidee && !partie.ratees.has(classe)) sauve.su[classe] = 1;
    compterErreur(sauve, classe, !a.rate, a.aidee);
    garder();
  }
  // « Xa et IIa », ou « INR ; antidote : vitamine K et CCP »
  const reponsesDe = (x) =>
    x.etapes
      .map((e, i) =>
        i ? `antidote : ${liste(e.effets, e.cibles)}` : haut(liste(e.effets, e.cibles)),
      )
      .join(' ; ');
  function finir() {
    partie.finie = true;
    partie.carte = null;
    sauve.aide = false;
    const { cartes } = niveau,
      n = cartes.length,
      ratees = cartes.filter((x) => partie.ratees.has(x.classe)),
      record = partie.points > sauve.record;
    sauve.record = Math.max(sauve.record, partie.points);
    let suite;
    if (ratees.length)
      suite = `${ratees.length > 1 ? 'Celles-ci ne sont pas encore sues : trouve-les' : 'Celle-ci n’est pas encore sue : trouve-la'} du premier coup au prochain passage.${ralentir(sauve, niveau.tempos, ratees.length, n)}`;
    else if (sauve.tempo < niveau.tempos.length - 1) {
      sauve.tempo++;
      suite = `Le tempo passe de ${partie.bpm} à ${niveau.tempos[sauve.tempo]}.`;
    } else suite = 'C’est le tempo maximal : ce niveau est terminé.';
    garder();
    musique.releasePad();
    if (!ratees.length) musique.jingle('promote', sauve.tempo);
    $('titre').textContent = ratees.length
      ? `${n - ratees.length} classes sur ${n} du premier coup`
      : 'Cascade maîtrisée';
    $('texte').textContent =
      `${partie.points.toLocaleString('fr-FR')} points${record ? ', ton record' : ''}. ${suite}`;
    $('revoir').innerHTML = ratees
      .map((x) => `<li><b>✗ ${x.nom}</b> : ${x.etapes.map((e) => e.retenir).join(' ')}</li>`)
      .join('');
    $('carnet').innerHTML = cartes
      .map(
        (x) =>
          `<tr><th>${
            partie.ratees.has(x.classe)
              ? `<span class="rate">✗ ${x.nom}</span>`
              : `<span class="su">✓ ${x.nom}</span>`
          }</th><td>${reponsesDe(x)}</td></tr>`,
      )
      .join('');
    $('pause').disabled = true;
    $('suivant').hidden = !niveaux[niveaux.indexOf(niveau) + 1];
    $('bilan').hidden = false;
    finA = performance.now();
    $('bilan').scrollTop = 0;
    $('encore').focus({ preventScroll: true });
  }
  function horloge() {
    if (!partie || partie.finie || enPause) return;
    const t = audio.currentTime,
      pas = 15 / partie.bpm;
    while (!partie.finie && partie.debut + partie.pas * pas < t + 0.12) {
      const quand = partie.debut + partie.pas * pas;
      if (partie.pas % 16 === 0) mesure(partie.pas / 16, Math.max(t, quand));
      if (partie.finie) return;
      if (quand > t - 0.05) jouerPas(partie.pas, Math.max(t, quand));
      partie.pas++;
    }
    const a = partie.carte;
    if (!a) return;
    if (a.sonne) {
      if (!a.revele && t >= a.sonne) reveler();
    } else if ((a.essai || a.perdue) && !a.guide && t >= a.secours) {
      a.guide = a.e.effets.find((k) => !a.etats[k]);
      if (a.guide) {
        a.aidee = true;
        element(a.guide).classList.add('guide');
      }
    }
    const fin = dateDe(a.limite);
    $('distance').value = a.sonne ? 0 : Math.max(0, Math.min(1, (fin - t) / (fin - a.ouverte)));
  }
  setInterval(horloge, 25);

  // ---------- Plateau ----------
  $('cascade').insertAdjacentHTML(
    'beforeend',
    Object.entries(points)
      .map(
        ([k, { nom, note }], i) =>
          `<button class="point" type="button" data-k="${k}">${nom}${note ? `<small>${note}</small>` : ''}<svg class="verrou" viewBox="0 0 24 24" aria-hidden="true"><path class="anse" d="M7.500 11V8a4.500 4.500 0 0 1 9 0v3"/><rect x="4" y="11" width="16" height="11" rx="2.500"/></svg><kbd>${i + 1}</kbd></button>`,
      )
      .join(''),
  );
  const surPoints = () => niveau !== antidote,
    element = (k) => $(surPoints() ? 'cascade' : 'tampons').querySelector(`[data-k="${k}"]`),
    pointsDe = () => $('cascade').querySelectorAll('.point');
  function poserTampons(cibles) {
    $('tampons').innerHTML = Object.entries(cibles)
      .map(
        ([k, { nom, trait }], i) =>
          `<button type="button" data-k="${k}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="${trait}"/></svg>${nom}<kbd>${i + 1}</kbd></button>`,
      )
      .join('');
  }
  // Remet le plateau à neuf pour l’étape en cours. Au niveau 2, les verrous du médicament sont déjà posés.
  function vider() {
    const a = partie?.carte;
    $('scene').classList.remove('fini', 'drop');
    for (const e of pointsDe()) {
      e.className = 'point';
      e.disabled = !surPoints();
      if (a?.x.verrous.includes(e.dataset.k)) e.classList.add('pose');
    }
    if (!surPoints()) poserTampons((a?.e ?? niveau.etapes[0]).cibles);
    voyants();
  }
  function eteindre() {
    for (const e of $('jeu').querySelectorAll('.guide')) e.classList.remove('guide');
  }
  // Pose l’état d’une réponse : juste en vert ✓, faux en rouge ✗, montré par le jeu en jaune.
  function etat(k, genre) {
    partie.carte.etats[k] = genre;
    element(k).classList.remove('guide');
    element(k).classList.add(genre);
    voyants();
  }
  function voyants() {
    const a = partie?.carte,
      genres = a?.e ? a.e.effets.map((k) => a.etats[k] ?? '') : [];
    // Les voyants s’allument de gauche à droite, sans dire quelle réponse manque.
    genres.sort((x, y) => (y > '') - (x > ''));
    $('voyants').innerHTML = genres.map((g) => `<i class="${g}"></i>`).join('');
    $('voyants').setAttribute(
      'aria-label',
      `${genres.filter(Boolean).length} trouvé sur ${genres.length}`,
    );
  }
  // Réponse ni juste ni fausse : elle clignote, sans couleur.
  function hesiter(k) {
    if (!calme)
      element(k).animate([{ opacity: 1 }, { opacity: 0.35 }, { opacity: 1 }], { duration: 320 });
  }
  function secouer() {
    if (niveau === antidote)
      for (const e of pointsDe()) if (e.classList.contains('pose')) e.classList.add('ouvert');
    if (calme) return;
    $('scene').classList.remove('drop');
    void $('scene').offsetWidth;
    $('scene').classList.add('drop');
  }
  // La boîte : formule, nom, puis noms commerciaux à la taille de leur fréquence.
  function emballer(nom) {
    const b = $('boite');
    ecrireBoite($('dci'), $('noms'), nom);
    $('formule').setAttribute('aria-label', `Formule développée : ${nom}`);
    traceFormule = -1;
    b.classList.remove('entre');
    void b.offsetWidth;
    b.classList.add('entre');
  }
  function feliciter(texte) {
    const b = $('bravo');
    b.textContent = texte;
    b.className = '';
    void b.offsetWidth;
    b.className = 'vu';
  }
  function mesurer() {
    $('mSues').textContent = `${partie?.sues.size ?? 0} / ${niveau.cartes.length}`;
    $('mSerie').textContent = partie?.serie ?? 0;
    $('mTempo').textContent = partie?.bpm ?? niveau.tempos[sauve.tempo];
  }
  const dire = (texte, genre = '') => {
    $('dit').textContent = lier(texte);
    $('dit').className = genre;
  };

  // ---------- Dessin : le vaisseau, son caillot, et les conduites entre les points ----------
  const toile = $('toile'),
    c = toile.getContext('2d'),
    f = $('formule').getContext('2d');
  const teinte = theme.hue,
    accent = `hsl(${teinte} 83% 77%)`,
    blanc = '#f2f5fb';
  let L = 0,
    H = 0,
    fond = null,
    vaisseau = null,
    conduites = [],
    grains = [],
    traceFormule = 1,
    cadreFormule = null;
  // Hasard toujours identique, pour des globules qui gardent leur place d’une image à l’autre.
  const hasard = (n, k) => Math.abs(Math.sin(n * 12.99 + k * 78.23) * 43758.55) % 1;
  function taille() {
    const r = $('scene').getBoundingClientRect(),
      d = Math.min(2, devicePixelRatio || 1),
      place = (e) => {
        const b = e.getBoundingClientRect();
        return { x: b.left - r.left, y: b.top - r.top, l: b.width, h: b.height };
      };
    L = r.width;
    H = r.height;
    if (!L || !H) return;
    toile.width = Math.round(L * d);
    toile.height = Math.round(H * d);
    c.setTransform(d, 0, 0, d, 0, 0);
    fond = peindreDecor(L, H, d, teinte, portoirs);
    vaisseau = place($('vaisseau'));
    raccorder(place);
    empiler();
    const face = $('formule').parentElement.getBoundingClientRect();
    cadreFormule = {
      x: face.width / 2,
      y: face.height / 2,
      l: face.width - 12,
      h: face.height - 12,
    };
    // La formule laisse leur place aux voyants : une ligne en haut, ou une colonne sur une boîte en bandeau.
    if (face.height > 150) {
      cadreFormule.y += 9;
      cadreFormule.h -= 22;
    } else {
      cadreFormule.x -= 8;
      cadreFormule.l -= 18;
    }
    $('formule').width = Math.round(face.width * d);
    $('formule').height = Math.round(face.height * d);
    f.setTransform(d, 0, 0, d, 0, 0);
    if (partie?.carte) {
      ajusterBoite($('dci'), $('noms'));
      traceFormule = -1;
    }
    dessiner();
  }
  // Des portoirs de tubes, alignés sur l’horizon.
  function portoirs(p, u, rail) {
    p.strokeStyle = `hsl(${teinte} 46% 34%)`;
    for (let x = 10 * u; x < L; x += 92 * u) {
      for (let i = 0; i < 5; i++) {
        const cx = x + (9 + i * 14) * u,
          plein = 10 + 12 * hasard(i, x / u);
        p.fillStyle = `hsl(${teinte} 52% 25%)`;
        p.fillRect(cx - 3.5 * u, rail - (4 + plein) * u, 7 * u, plein * u);
        p.fillStyle = `hsl(${teinte} 37% 14%)`;
        p.beginPath();
        p.roundRect(cx - 4 * u, rail - 33 * u, 8 * u, 31 * u, [0, 0, 4 * u, 4 * u]);
        p.stroke();
        p.beginPath();
        p.roundRect(cx - 5 * u, rail - 39 * u, 10 * u, 7 * u, 2 * u);
        p.fill();
        p.stroke();
      }
      p.fillStyle = `hsl(${teinte} 37% 14%)`;
      p.beginPath();
      p.roundRect(x, rail - 15 * u, 74 * u, 15 * u, 2 * u);
      p.fill();
      p.stroke();
    }
  }
  // Les conduites : d’un point au suivant, ou d’un point jusqu’au vaisseau.
  function raccorder(place) {
    const ou = Object.fromEntries([...pointsDe()].map((e) => [e.dataset.k, place(e)]));
    conduites = Object.entries(points).map(([k, { suivant }]) => {
      const a = ou[k],
        b = ou[suivant];
      return b
        ? { k, trait: [a.x + a.l, a.y + a.h / 2, b.x, b.y + b.h / 2] }
        : { k, trait: [a.x + a.l / 2, a.y, a.x + a.l / 2, vaisseau.y + vaisseau.h] };
    });
  }
  // Les grains du caillot, rangés dans l’ordre où ils s’empilent : de la paroi vers le milieu du vaisseau.
  function empiler() {
    const { x, y, l, h } = vaisseau,
      rangs = 6,
      pas = h / rangs,
      base = Math.min(l * 0.46, h * 3);
    grains = [];
    for (let j = 0; j < rangs; j++) {
      const n = Math.max(2, Math.round((base * (1 - 0.1 * j)) / (pas * 1.05)));
      for (let i = 0; i < n; i++) {
        const u = (i + 0.5 + (hasard(i, j) - 0.5) * 0.5) / n - 0.5,
          largeur = base * (1 - 0.1 * j);
        grains.push({
          x: x + l * 0.5 + u * largeur,
          y: y + h - (j + 0.5 + (hasard(j, i + 9) - 0.5) * 0.3) * pas,
          r: pas * (0.55 + hasard(i + 3, j) * 0.18),
          angle: hasard(i, j + 5) * 3,
          plaquette: hasard(i + 7, j + 2) < 0.4,
          ordre: j + Math.abs(u) * 3.4 + hasard(i, j + 1) * 0.6,
        });
      }
    }
    grains.sort((a, b) => a.ordre - b.ordre);
  }
  // Part du vaisseau déjà bouchée, de 0 à 1.
  const bouchage = (a, t) =>
    a.plein ?? Math.max(0, Math.min(1, (t - a.ouverte) / (a.prevue - a.ouverte)));

  // Un point est fermé si lui ou un point en amont porte un verrou.
  function fermes(a) {
    const poses = a
        ? surPoints()
          ? a.e.effets.filter((k) => a.etats[k])
          : a.libere
            ? []
            : a.x.verrous
        : [],
      liste = new Set(poses);
    for (const k in points) if (liste.has(k) && points[k].suivant) liste.add(points[k].suivant);
    return liste;
  }
  let courant = 0, // chemin parcouru par le sang, en temps
    dernierT = 0;
  function dessinerConduites(a, battue, bat) {
    const arret = fermes(a);
    c.lineCap = 'round';
    for (const { k, trait } of conduites) {
      c.beginPath();
      c.moveTo(trait[0], trait[1]);
      c.lineTo(trait[2], trait[3]);
      c.strokeStyle = `hsl(${teinte} 60% 45% / .55)`;
      c.lineWidth = 9;
      c.stroke();
      if (arret.has(k)) continue;
      c.setLineDash([1, 13]);
      c.lineDashOffset = -(Math.floor(battue) + (battue % 1) ** 0.5) * 28;
      c.strokeStyle = accent;
      c.lineWidth = 4 + bat * 2;
      c.stroke();
      c.setLineDash([]);
    }
  }
  function globule(x, y, r, angle, plat, opacite = 1) {
    c.save();
    c.translate(x, y);
    c.rotate(angle);
    c.globalAlpha = opacite;
    c.beginPath();
    c.ellipse(0, 0, r, r * plat, 0, 0, 7);
    c.fillStyle = `hsl(${teinte} 62% 42%)`;
    c.fill();
    c.strokeStyle = accent;
    c.lineWidth = 1.4;
    c.stroke();
    c.beginPath();
    c.ellipse(0, 0, r * 0.45, r * plat * 0.45, 0, 0, 7);
    c.stroke();
    c.restore();
  }
  function plaquette(x, y, r, angle, opacite = 1) {
    c.save();
    c.translate(x, y);
    c.rotate(angle);
    c.globalAlpha = opacite;
    c.beginPath();
    for (let i = 0; i < 12; i++) {
      const q = (i / 12) * Math.PI * 2,
        l = i % 2 ? r * 0.62 : r;
      c.lineTo(Math.cos(q) * l, Math.sin(q) * l);
    }
    c.closePath();
    c.fillStyle = '#f0d7b8';
    c.fill();
    c.strokeStyle = '#8a4a3a';
    c.lineWidth = 1;
    c.stroke();
    c.restore();
  }
  function dessinerVaisseau(a, t, battue, bat) {
    const { x, y, l, h } = vaisseau,
      bout = L + 6, // le vaisseau sort de la scène à droite, et passe derrière la boîte à gauche
      saigne = a && niveau === antidote && a.e.bouche,
      depuis = a?.libere ? t - a.libere : -1, // secondes depuis que le sang repasse
      part = a && surPoints() ? bouchage(a, t) : 0,
      passe = depuis >= 0 ? 1 + 5 * Math.max(0, 1 - depuis / 0.8) : 1 - 0.95 * part;
    // Le sang avance par à-coups, au rythme des temps.
    if (partie && !calme) {
      const dt = Math.max(0, Math.min(0.1, t - dernierT));
      courant += (dt / temps()) * passe * (1 + 0.8 * Math.cos(battue * 2 * Math.PI));
      dernierT = t;
    }
    const gonfle = bat * 2;
    c.save();
    c.beginPath();
    c.rect(x - 40, y - gonfle, bout - x + 40, h + 2 * gonfle);
    c.fillStyle = `hsl(${teinte} 55% 17%)`;
    c.fill();
    c.clip();
    const pas = Math.max(26, h * 0.46),
      n = Math.ceil((bout - x) / pas) + 3,
      avance = courant * 0.55;
    for (let i = 0; i < n; i++) {
      const rang = i - Math.floor(avance);
      globule(
        x + (i - 1.5 + (avance % 1) + hasard(rang, 1) * 0.5) * pas,
        y + h * (0.18 + 0.64 * hasard(rang, 3)),
        h * (0.13 + hasard(rang, 2) * 0.05),
        hasard(rang, 4) * 3 + courant * 0.2,
        0.5 + hasard(rang, 5) * 0.4,
        0.75,
      );
    }
    if (surPoints() && a) dessinerCaillot(part, depuis);
    c.restore();
    // Parois ; au niveau 2, une brèche laisse fuir le sang jusqu’à l’antidote.
    const breche = saigne ? (depuis >= 0 ? Math.max(0, 1 - depuis / 0.25) : 1) : 0,
      bx = x + l * 0.64,
      trou = Math.min(l * 0.055, h * 0.4) * breche;
    c.strokeStyle = accent;
    c.lineWidth = 3;
    c.lineCap = 'round';
    c.beginPath();
    c.moveTo(x - 40, y - gonfle);
    c.lineTo(bout, y - gonfle);
    const bas = y + h + gonfle;
    c.moveTo(x - 40, bas);
    if (breche) {
      c.lineTo(bx - trou, bas);
      c.lineTo(bx - trou - 3, bas + 7);
      c.moveTo(bx + trou + 3, bas + 7);
      c.lineTo(bx + trou, bas);
    }
    c.lineTo(bout, bas);
    c.stroke();
    if (breche) fuir(bx, bas, trou, breche, battue);
  }
  function dessinerCaillot(part, depuis) {
    const vus = part * grains.length;
    grains.forEach((g, i) => {
      if (i > vus) return;
      let { x, y } = g,
        opacite = 1;
      if (depuis >= 0) {
        // Le sang repasse : les grains sont emportés.
        const s = Math.max(0, depuis - hasard(i, 8) * 0.18);
        x += s * s * vaisseau.l * 3;
        y += Math.sin(s * 9 + i) * 3;
        opacite = Math.max(0, 1 - depuis / 0.9);
      }
      const r = g.r * Math.min(1, 0.3 + (vus - i) * 0.35);
      if (g.plaquette) plaquette(x, y, r, g.angle, opacite);
      else globule(x, y, r, g.angle, 0.72, opacite);
    });
    if (depuis >= 0 && depuis > 0.4) return;
    // Les fils de fibrine, à mesure que le caillot prend.
    const { x, y, l, h } = vaisseau,
      base = Math.min(l * 0.46, h * 3);
    c.strokeStyle = `rgb(255 255 255 / ${0.75 * Math.min(1, part * 1.6) * (depuis >= 0 ? 1 - depuis / 0.4 : 1)})`;
    c.lineWidth = 1.6;
    c.beginPath();
    for (let i = 0; i < 7; i++) {
      const u = (q) => x + l * 0.5 + (q - 0.5) * base,
        v = (q) => y + h - q * h * part;
      c.moveTo(u(hasard(i, 1)), v(0));
      c.quadraticCurveTo(
        u(hasard(i, 2)),
        v(0.4 + hasard(i, 3) * 0.7),
        u(hasard(i, 4)),
        v(0.35 + hasard(i, 5) * 0.65),
      );
    }
    c.stroke();
  }
  function fuir(bx, bas, trou, force, battue) {
    const chute = Math.max(20, H - bas) * 0.55;
    for (let i = 0; i < 14; i++) {
      const p = calme ? (i + 0.5) / 14 : (battue * 0.7 + i / 14) % 1,
        x = bx + (hasard(i, 1) - 0.5) * trou * (1.4 + 6 * p),
        y = bas + 4 + p * p * chute,
        r = 2.5 + hasard(i, 2) * 2.5;
      c.globalAlpha = force * (1 - p);
      c.fillStyle = `hsl(${teinte} 75% 52%)`;
      c.beginPath();
      c.moveTo(x, y - r * 2);
      c.quadraticCurveTo(x + r * 1.5, y + r, x, y + r);
      c.quadraticCurveTo(x - r * 1.5, y + r, x, y - r * 2);
      c.fill();
    }
    c.globalAlpha = 1;
  }
  function dessiner() {
    if (!L || !H || !fond) return;
    const enJeu = partie && !partie.finie,
      t = enJeu ? audio.currentTime : 0,
      a = enJeu ? partie.carte : null,
      battue = enJeu ? Math.max(0, (t - partie.debut) / temps()) : 0,
      bat = enJeu && !calme ? Math.max(0, 1 - (battue % 1) * 2.2) : 0;
    c.drawImage(fond, 0, 0, L, H);
    const dernier = enJeu ? partie.drops.findLast((d) => d <= t) : undefined,
      drop = dernier === undefined || calme ? 0 : Math.max(0, 1 - (t - dernier) / 0.9);
    if (drop) {
      // L’onde du drop part du caillot.
      c.strokeStyle = `hsl(${teinte} 83% 77% / ${0.5 * drop})`;
      c.lineWidth = 10 * drop;
      c.beginPath();
      c.arc(vaisseau.x + vaisseau.l / 2, vaisseau.y + vaisseau.h / 2, (1 - drop) * L * 0.6, 0, 7);
      c.stroke();
    }
    dessinerConduites(a, battue, bat);
    dessinerVaisseau(a, t, battue, bat);
    if (!enJeu) {
      f.clearRect(0, 0, 2000, 2000);
      return;
    }
    // La formule se construit en quatre temps.
    if (a && traceFormule < 1 && cadreFormule) {
      const part = calme ? 1 : Math.max(0.01, Math.min(1, (t - a.debut) / (temps() * 4)));
      if (part !== traceFormule) {
        f.clearRect(0, 0, 2000, 2000);
        dessinerFormule(f, a.nom, cadreFormule, { part, trait: accent, atomes: blanc });
        traceFormule = part;
      }
    }
  }
  new ResizeObserver(taille).observe($('scene'));
  // L’image n’est redessinée en continu que pendant la partie.
  (function image() {
    requestAnimationFrame(image);
    if (partie && !partie.finie && !enPause) dessiner();
  })();

  // ---------- Commandes ----------
  for (const zone of [$('cascade'), $('tampons')]) {
    zone.addEventListener('pointerdown', (e) => {
      const b = e.target.closest('button');
      if (!b) return;
      e.preventDefault();
      repondre(b.dataset.k);
    });
    // Au clavier, « Entrée » sur un bouton : un clic sans pointeur.
    zone.addEventListener('click', (e) => {
      const b = e.target.closest('button');
      if (b && e.detail === 0) repondre(b.dataset.k);
    });
  }
  $('niveaux').onclick = (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    choisir(niveaux[b.dataset.n]);
    accueillir();
    $('niveaux').children[b.dataset.n].focus();
  };
  $('suivant').onclick = () => {
    partie = null;
    choisir(niveaux[niveaux.indexOf(niveau) + 1]);
    $('bilan').hidden = true;
    $('accueil').hidden = false;
    accueillir();
    $('aide').focus();
  };
  $('aide').onclick = lancer;
  // Un appui parti pour la dernière carte ne doit pas relancer la partie.
  $('encore').onclick = () => performance.now() - finA > 600 && lancer();
  $('sans').onclick = () => {
    sauve.aide = false;
    lancer();
  };
  $('raz').onclick = () => {
    sauve.aide = 'toutes';
    lancer();
  };
  // L’écran de pause est commun à tous les jeux (src/pause.js).
  const montrerPause = createPauseScreen($('scene'), {
    resume: () => pauser(false),
    quit: quitter,
    button: $('pause'),
  });
  function pauser(oui) {
    if (!partie || partie.finie || oui === enPause) return;
    enPause = oui;
    montrerPause(oui);
    holdClock(audio, oui);
  }
  $('pause').onclick = () => pauser(!enPause);
  // Le drapeau et sa fiche sont communs à tous les jeux (src/retours.js).
  createFeedback({
    place: document.querySelector('.controls'),
    pause: pauser,
    card: () => partie?.carte?.nom,
    says: '#dit',
  });
  function quitter() {
    partie = null;
    enPause = false;
    montrerPause(false);
    musique.releasePad();
    $('pause').disabled = true;
    accueillir();
    $('accueil').hidden = false;
  }
  $('son').onclick = () => {
    muet = !muet;
    retenirSon(!muet);
    $('son').setAttribute('aria-pressed', String(!muet));
    if (audio) musique.bus.gain.setTargetAtTime(muet ? 0 : volume, audio.currentTime, 0.02);
  };
  $('plein').hidden = !document.fullscreenEnabled;
  const pleinEcran = () => {
    if (!document.fullscreenEnabled) return;
    (document.fullscreenElement
      ? document.exitFullscreen()
      : document.documentElement.requestFullscreen()
    ).catch(() => {});
  };
  $('plein').onclick = pleinEcran;
  document.addEventListener('visibilitychange', () => document.hidden && pauser(true));
  document.addEventListener('keydown', (e) => {
    if (e.ctrlKey || e.metaKey || e.altKey || e.repeat) return;
    if (e.key.toLowerCase() === 'f') {
      e.preventDefault();
      pleinEcran();
      return;
    }
    if (!partie || partie.finie) return;
    if (e.key === 'Escape' || e.key.toLowerCase() === 'p') {
      e.preventDefault();
      pauser(!enPause);
      return;
    }
    // La position de la touche compte autant que son caractère (AZERTY sans Maj).
    const n = /^[1-6]$/.test(e.key) ? e.key : /^(?:Digit|Numpad)([1-6])$/.exec(e.code)?.[1];
    if (enPause || !n || !partie.carte) return;
    e.preventDefault();
    repondre(Object.keys(partie.carte.e.cibles)[n - 1]);
  });
  function choisir(n) {
    niveau = n;
    sauve = lire(n);
    $('tampons').hidden = surPoints();
    $('scene').classList.toggle('aux-antidotes', !surPoints());
    $('type').textContent = n.quoi;
  }
  function accueillir() {
    const n = sues(niveau, sauve),
      total = niveau.cartes.length;
    $('distance').value = 1;
    $('dci').textContent = 'La cascade';
    $('noms').innerHTML = '';
    vider();
    ajusterBoite($('dci'), $('noms'));
    dire(niveau.accueil);
    mesurer();
    $('famille').textContent = theme.label;
    $('nomNiveau').textContent = `La cascade · ${niveau.nom}`;
    $('niveaux').innerHTML = niveaux
      .map(
        (v, i) =>
          `<button type="button" data-n="${i}" aria-pressed="${v === niveau}">${v.nom}<small>${sues(v, lire(v))} / ${v.cartes.length} sues</small></button>`,
      )
      .join('');
    $('reprise').textContent = sauve.aide
      ? niveau.depart
      : n === total
        ? `Tout est su sans aide. Tempo actuel : ${niveau.tempos[sauve.tempo]} bpm.`
        : `Tu trouves déjà ${n} classe${n > 1 ? 's' : ''} sur ${total} du premier coup.`;
    $('sans').hidden = !sauve.aide;
    taille();
  }
  choisir(niveaux[0]);
  accueillir();
}
