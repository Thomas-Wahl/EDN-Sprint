'use strict';

{
  const $ = (id) => document.getElementById(id);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Contenu : les insulines (objectif 330-15, items 245 et 247) ----------
  // Couleur, pictogramme et motifs d’arpège viennent de la matière du jeu principal (data/themes.js).
  const matiere = 'endo',
    theme = themes[matiere];
  document.documentElement.style.setProperty('--subject-hue', theme.hue);
  document.documentElement.dataset.matiere = matiere;
  document.querySelector('.badge path').setAttribute('d', marks[theme.emblem]);

  // Niveau 1 : l’axe du temps, toujours le même. Un repère : [nombre, unité, heures après l’injection].
  const reperes = [
    ['15', 'min', 0.25],
    ['30', 'min', 0.5],
    ['1', 'h', 1],
    ['2', 'h', 2],
    ['4', 'h', 4],
    ['8', 'h', 8],
    ['12', 'h', 12],
    ['24', 'h', 24],
    ['42', 'h', 42],
  ];
  const dureeDe = ([nombre, unite]) => `${nombre} ${unite}`,
    rangDe = (duree) => reperes.findIndex((r) => dureeDe(r) === duree) + 1; // 0 : l’injection
  const PLAT = 0; // réponse « pas de pic »
  // Une étape : [clé, réponses acceptées]. La première est celle que le jeu montre ; les autres couvrent
  // l’écart entre les sources.
  const profils = [
    {
      classe: 'analogueRapide',
      nom: 'Analogue rapide',
      variantes: [
        ['Insuline asparte', ['NOVORAPID']],
        ['Insuline lispro', ['HUMALOG']],
        ['Insuline glulisine', ['APIDRA']],
      ],
      haut: 1,
      etapes: [
        ['debut', '15 min'],
        ['pic', '1 h', '2 h'],
        ['fin', '4 h'],
      ],
      retenir:
        'Un départ en 15 minutes, un pic à 1 ou 2 heures, 4 heures en tout : elle couvre un repas.',
    },
    {
      classe: 'humaineRapide',
      nom: 'Rapide humaine',
      variantes: [['Insuline rapide humaine']],
      haut: 0.82,
      etapes: [
        ['debut', '30 min'],
        ['pic', '2 h', '4 h'],
        ['fin', '8 h'],
      ],
      retenir: 'Tout est plus lent qu’avec un analogue : on l’injecte 30 minutes avant de manger.',
    },
    {
      classe: 'intermediaire',
      nom: 'NPH',
      variantes: [['Insuline NPH']],
      haut: 0.66,
      etapes: [
        ['debut', '1 h', '2 h'],
        ['pic', '4 h', '8 h'],
        ['fin', '12 h', '24 h'],
      ],
      retenir: 'Un pic, puis une demi-journée environ : c’est souvent deux injections par jour.',
    },
    {
      classe: 'glargine',
      nom: 'Glargine',
      variantes: [['Insuline glargine', ['LANTUS', 'ABASAGLAR']]],
      haut: 0.42,
      etapes: [
        ['pic', null],
        ['fin', '24 h'],
      ],
      retenir:
        'Plate, une journée entière : une injection par jour. Toujeo, plus concentrée, dure un peu plus.',
    },
    {
      classe: 'degludec',
      nom: 'Dégludec',
      variantes: [['Insuline dégludec']],
      haut: 0.42,
      etapes: [
        ['pic', null],
        ['fin', '42 h'],
      ],
      retenir:
        'Plate et la plus longue, 42 heures : une injection par jour, à une heure qui peut varier.',
    },
  ];
  const mots = {
    debut: ['quand commence-t-elle à agir ?', 'Début'],
    pic: ['à quand son pic ?', 'Pic'],
    fin: ['quand s’arrête-t-elle ?', 'Fin'],
  };

  // Niveau 2 : une journée de glycémie. Un moment : [nom, place sur l’axe].
  const moments = [
    ['Réveil', 0],
    ['Midi', 0.2],
    ['Dîner', 0.45],
    ['Coucher', 0.66],
    ['Nuit', 0.84],
    ['Réveil', 1],
  ];
  // Les quatre injections : [bouton, dans une phrase, moment de l’injection, début et fin d’action, dessin].
  const injections = {
    matin: [
      'Rapide du matin',
      'de rapide le matin',
      0,
      0,
      0.2,
      'M4 24h24M9 24a7 7 0 0 1 14 0M16 7v5M6 14l3 3M26 14l-3 3',
    ],
    midi: [
      'Rapide du midi',
      'de rapide à midi',
      0.2,
      0.2,
      0.45,
      'M10 16a6 6 0 1 0 12 0 6 6 0 1 0-12 0M16 3v3M16 26v3M3 16h3M26 16h3M7 7l2 2M23 23l2 2M25 7l-2 2M9 23l-2 2',
    ],
    soir: [
      'Rapide du soir',
      'de rapide le soir',
      0.45,
      0.45,
      0.66,
      'M25 19A11 11 0 1 1 13 7a9 9 0 0 0 12 12Z',
    ],
    lente: ['Lente', 'de lente', 0.66, 0, 1, 'M3 21q3-7 8-7h10q5 0 8 7M3 25h26'],
  };
  const sensDe = {
    plus: ['Plus', 'M16 27V6M7 15l9-9 9 9'],
    moins: ['Moins', 'M16 5v21M7 17l9 9 9-9'],
  };
  // La journée normale, glycémies en g/L ; chaque situation en change quelques points.
  const normale = [
    [0, 1],
    [0.075, 1.5],
    [0.2, 1.05],
    [0.28, 1.55],
    [0.45, 1.1],
    [0.53, 1.5],
    [0.66, 1.15],
    [0.84, 1],
    [1, 1],
  ];
  // [clé, ce qu’on voit, injection, sens, points changés, phrase à retenir].
  const situations = [
    [
      'midiHaut',
      'Trop haut à midi',
      'matin',
      'plus',
      { 0.075: 2.6, 0.2: 2.3, 0.28: 1.7 },
      'La rapide du matin agit jusqu’à midi.',
    ],
    [
      'midiBas',
      'Trop bas à midi',
      'matin',
      'moins',
      { 0.075: 1.3, 0.2: 0.5 },
      'La rapide du matin agit jusqu’à midi.',
    ],
    [
      'dinerHaut',
      'Trop haut avant le dîner',
      'midi',
      'plus',
      { 0.28: 2.6, 0.45: 2.3, 0.53: 1.7 },
      'La rapide du midi agit l’après-midi, jusqu’au dîner.',
    ],
    [
      'dinerBas',
      'Trop bas avant le dîner',
      'midi',
      'moins',
      { 0.28: 1.3, 0.45: 0.5 },
      'La rapide du midi agit l’après-midi, jusqu’au dîner.',
    ],
    [
      'coucherHaut',
      'Trop haut au coucher',
      'soir',
      'plus',
      { 0.53: 2.6, 0.66: 2.3, 0.84: 1.5, 1: 1.2 },
      'La rapide du soir agit jusqu’au coucher.',
    ],
    [
      'coucherBas',
      'Trop bas au coucher',
      'soir',
      'moins',
      { 0.53: 1.2, 0.66: 0.5 },
      'La rapide du soir agit jusqu’au coucher.',
    ],
    [
      'reveilHaut',
      'Trop haut au réveil',
      'lente',
      'plus',
      { 0.84: 1.7, 1: 2.3 },
      'La nuit, la lente agit seule.',
    ],
    [
      'nuitBasse',
      'Trop bas dans la nuit',
      'lente',
      'moins',
      { 0.84: 0.5, 1: 0.9 },
      'La nuit, la lente agit seule.',
    ],
    [
      'nuitHaute',
      'Trop haut dès le coucher, puis toute la nuit',
      'soir',
      'plus',
      { 0.53: 2.6, 0.66: 2.3, 0.84: 2.3, 1: 2.3 },
      'La lente a tenu la glycémie du coucher : elle est bien dosée.',
    ],
    [
      'rebond',
      'Trop bas la nuit, trop haut au réveil',
      'lente',
      'moins',
      { 0.84: 0.5, 1: 2.2 },
      'L’hypoglycémie d’abord : le réveil haut peut en être la suite.',
    ],
  ];

  const niveaux = [
    {
      cle: 'edn-sprint-mini-courbes',
      nom: 'Les insulines',
      quoi: 'Trace l’action de chaque insuline',
      accueil: 'À gauche, l’injection. La courbe monte, puis redescend.',
      geste: 'Touche la courbe au bon moment.',
      depart:
        'Quand chaque insuline commence, culmine et s’arrête : touche la courbe au bon moment.',
      besoin: 2, // passages sans faute ni aide pour qu’une insuline soit sue
      mesures: 8, // avant le drop
      tempos: [100, 104, 108, 112],
      cartes: profils.map((p) => ({
        ...p,
        etapes: p.etapes.map(([cle, ...justes]) => ({
          cle,
          justes: justes.map((d) => (d ? rangDe(d) : PLAT)),
        })),
      })),
      parfait: 'Toutes les courbes sont justes',
      reste: [
        'Celle-ci n’est pas encore sue : trace-la',
        'Celles-ci ne sont pas encore sues : trace-les',
      ],
      conseil:
        'Ces durées sont des repères : elles changent un peu avec la dose, la personne et l’endroit de l’injection.',
    },
    {
      cle: 'edn-sprint-mini-courbes-2',
      nom: 'La journée',
      quoi: 'Trouve l’injection à ajuster',
      accueil: 'Une rapide à chaque repas, une lente le soir.',
      geste: 'Touche le bon bouton.',
      depart: 'La glycémie sort de la zone : quelle injection changer, et dans quel sens ?',
      besoin: 1,
      mesures: 6,
      tempos: [112, 116, 120, 124],
      cartes: situations.map(([classe, nom, qui, sens, points, retenir]) => ({
        classe,
        nom,
        qui,
        sens,
        points,
        retenir,
        etapes: [
          { cle: 'qui', justes: [qui] },
          { cle: 'sens', justes: [sens] },
        ],
      })),
      parfait: 'Une journée dans la zone',
      reste: ['Celle-ci est à revoir : règle-la', 'Celles-ci sont à revoir : règle-les'],
      conseil:
        'Trop bas : on baisse dès le lendemain. Trop haut : on attend deux ou trois jours pareils avant d’augmenter.',
    },
  ];
  const tracer = () => niveau === niveaux[0]; // premier niveau : on trace ; second : on ajuste

  // ---------- Progression par niveau : « su » vaut 1 quand la carte est réussie sans aide ni faute ----------
  const lire = (n) => {
    const vide = { su: {}, aide: true, tempo: 0, record: 0 };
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
      'les-courbes',
      niveaux.map((n) => [n.nom, sues(n, lire(n)), n.cartes.length]),
    );
  }

  // ---------- Musique ----------
  // Deux morceaux propres à ce jeu. Au drop, la courbe trouvée se joue : plus elle est haute, plus la note est aiguë.
  const morceaux = [
    // Le bolus : une électro-pop claire, une basse en vagues qui monte et retombe toutes les mesures.
    {
      id: 'courbes-bolus',
      key: 41,
      scale: [0, 2, 4, 5, 7, 9, 11],
      swing: 0.06,
      kick: 'x... .x.. x... ..x.',
      snare: '.... x... .... x..x',
      hat: '..x. ..x. ..x. .xx.',
      bass: { synth: 'triangle', pattern: '0.2. 4.5. 4.2. 0...' },
      arp: 'bell',
      lead: 'pluck',
      bright: 5600,
      chords: [
        [0, 3, 5, 4],
        [5, 4, 3, 0],
      ],
      melodies: [
        '0.2. 4... 6.5. 4--- 2.4. 5... 4.2. 0---',
        '..4. ..5. 7--- 6.5. ..4. ..2. 3--- ....',
        '7.6. 5.4. 2... 4... 5.4. 3.2. 0--- ....',
      ],
    },
    // La basale : une techno souple, une basse tenue sans creux et un motif qui revient comme les jours.
    {
      id: 'courbes-basale',
      key: 42,
      scale: [0, 2, 3, 5, 7, 8, 10],
      kick: 'x... x... x... x...',
      snare: '.... x... .... x...',
      hat: '..x. x.x. ..x. x.xx',
      bass: { synth: 'saw', pattern: '0--- --0. 0--- 4-0.' },
      arp: 'pluck',
      lead: 'saw',
      bright: 4900,
      gate: true,
      chords: [
        [0, 5, 2, 6],
        [3, 5, 0, 4],
      ],
      melodies: [
        '0..0 ..2. 4..4 ..2. 5..5 ..4. 2--- 0...',
        '4--- ..5. 7--- ..5. 4--- ..2. 0--- ....',
        '7..7 5... 4..4 2... 5..4 2... 0--- ....',
      ],
    },
  ];
  niveaux.forEach((n, i) => (n.morceau = morceaux[i]));

  const volume = 0.5,
    sourd = 1500, // coupure du filtre tant que la courbe n’est pas finie, en hertz
    ouvert = 18000;
  let audio,
    musique,
    voile,
    muet = sonCoupe();
  function ouvrirSon() {
    if (audio) return;
    audio = new (window.AudioContext || window.webkitAudioContext)();
    musique = new SprintMusic(audio);
    musique.bus.gain.value = muet ? 0 : volume;
    voile = audio.createBiquadFilter();
    voile.frequency.value = ouvert;
    musique.pump.disconnect();
    musique.pump.connect(voile).connect(musique.bus);
  }
  function filtrer(hz, t) {
    voile.frequency.cancelScheduledValues(t);
    voile.frequency.setTargetAtTime(hz, t, 0.06);
  }
  const chant = 32; // doubles croches que dure la courbe jouée en musique, après le drop
  function jouerPas(pas, t) {
    const a = partie.carte,
      e = musique.pulse(pas, 15 / partie.bpm, a ? 3 : 1, theme, niveau.morceau, 1, t);
    if (e.drop) partie.drops.push(t);
    if (!a?.sonne) return;
    const i = pas - a.drop * 16;
    if (i < 0 || i >= chant) return;
    // La courbe se joue de gauche à droite : une journée en deux mesures.
    const h = hauteur(i / chant);
    if (h > 0.04)
      musique.synth('bell', note(h * 11), t, 15 / partie.bpm, 0.035 + 0.06 * h, 'fx', 5200, false);
  }
  const note = (degre) => scaleNote(niveau.morceau, Math.round(degre)) + 24;
  const sonnerNote = (degre, fort = 1) =>
    musique.synth(
      'bell',
      note(degre),
      audio.currentTime + 0.01,
      0.22,
      0.09 * fort,
      'fx',
      5000,
      false,
    );
  function accordJuste() {
    const pas = 15 / partie.bpm,
      t = audio.currentTime + 0.01,
      quand = partie.debut + Math.ceil((t - partie.debut) / pas) * pas;
    [0, 2, 4].forEach((degre, i) => {
      musique.synth('bell', note(degre), quand + i * pas, pas * 4, 0.12, 'fx', 5000, false);
      musique.synth('triangle', note(degre) - 12, quand + i * pas, pas * 3, 0.08, 'fx');
    });
  }

  // ---------- Partie ----------
  let partie = null,
    enPause = false,
    finA = 0;
  const temps = () => 60 / partie.bpm;
  const auHasard = (liste) =>
    liste
      .map((x) => [Math.random(), x])
      .sort((a, b) => a[0] - b[0])
      .map((x) => x[1]);
  // Chaque carte revient autant de fois qu’il le faut, jamais deux fois de suite.
  function melanger({ cartes, besoin }) {
    const reste = auHasard(cartes.flatMap((x) => Array(besoin).fill(x))),
      file = [];
    while (reste.length) {
      const i = Math.max(
        0,
        reste.findIndex((x) => x !== file.at(-1)),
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
      file: melanger(niveau),
      carte: null,
      change: 1, // mesure où arrive la carte suivante
      trouvees: {}, // passages réussis sans aide, par carte
      vues: new Set(),
      variantes: {}, // médicaments déjà montrés, par carte
      ratees: new Set(),
      drops: [],
      serie: 0,
      points: 0,
      finie: false,
    };
    musique.resetArrangement();
    filtrer(sourd, audio.currentTime);
    $('accueil').hidden = $('bilan').hidden = true;
    $('pause').disabled = false;
    taille();
    boutons();
    dire(sauve.aide ? `${niveau.geste} Si tu hésites, il s’allume.` : niveau.accueil);
    mesurer();
  }
  // Appelée au moment de programmer chaque mesure : change de carte, ou lance le drop.
  function mesure(n, quand) {
    const a = partie.carte;
    if (n === partie.change) suivante(n, quand);
    else if (a && n === a.drop) {
      a.sonne = quand;
      filtrer(ouvert, quand);
    }
  }
  function suivante(n, quand) {
    const x = partie.file.shift();
    musique.buildBar = musique.dropBar = null;
    lacher();
    if (!x) {
      finir();
      return;
    }
    let medicament, marquesVues;
    if (x.variantes) {
      // Les trois analogues rapides passent à tour de rôle.
      const file = (partie.variantes[x.classe] ??= auHasard(x.variantes));
      [medicament, marquesVues] = file[0];
      file.push(file.shift());
    }
    partie.carte = {
      x,
      medicament,
      marques: marquesVues,
      points: x.points && journee(x.points),
      rang: 0, // étape en cours
      etats: x.etapes.map(() => ''), // juste, faux ou montre
      mis: x.etapes.map(() => null), // réponse posée à chaque étape
      fautes: 0,
      debut: quand,
      libre: quand + 0.15, // un appui parti pour la carte précédente ne compte pas
      drop: n + niveau.mesures,
      sonne: 0,
      revele: false,
      corrige: 0, // heure où la bonne réponse remplace la fausse
      passe: 0, // heure où commence l’étape suivante
      // Première rencontre : la réponse s’allume si elle tarde.
      essai:
        !partie.vues.has(x.classe) &&
        (sauve.aide === 'toutes' || (sauve.aide && !sauve.su[x.classe])),
      perdue: perdue(sauve, x.classe), // l’aide revient, plus tôt
      aidee: false,
      secours: quand + temps() * (perdue(sauve, x.classe) ? 2.5 : 5),
    };
    partie.vues.add(x.classe);
    partie.change = Infinity;
    musique.buildBar = n + niveau.mesures - 1;
    musique.dropBar = n + niveau.mesures;
    filtrer(sourd, quand);
    $('scene').classList.remove('drop');
    emballer(partie.carte);
    boutons();
    vise = 0;
    dire(question());
  }
  const enCours = () => {
    const a = partie?.carte;
    return a && a.rang < a.x.etapes.length ? a.x.etapes[a.rang] : null;
  };
  // La question de l’étape, seule ou à la suite d’une réponse.
  function question(suite) {
    const a = partie.carte,
      { cle } = enCours();
    if (cle === 'qui') return `${a.x.nom} : quelle injection changer ?`;
    if (cle === 'sens') return 'Plus ou moins ?';
    const q = mots[cle][0];
    return suite ? q[0].toUpperCase() + q.slice(1) : `${a.medicament} : ${q}`;
  }
  const texteDe = (cle, valeur) =>
    cle === 'qui'
      ? injections[valeur][0]
      : cle === 'sens'
        ? sensDe[valeur][0]
        : valeur === PLAT
          ? 'pas de pic'
          : `${mots[cle][1].toLowerCase()} à ${dureeDe(reperes[valeur - 1])}`;
  const majuscule = (s) => s[0].toUpperCase() + s.slice(1);
  // La phrase de fin : au second niveau, l’action d’abord, puis sa raison.
  const conclusion = ({ x }) =>
    x.qui ? `${sensDe[x.sens][0]} ${injections[x.qui][1]}. ${x.retenir}` : x.retenir;

  function repondre(valeur) {
    const a = partie?.carte,
      etape = enCours();
    if (!etape || enPause || a.sonne || a.etats[a.rang] || partie.finie) return;
    const t = audio.currentTime;
    if (t < a.libre) return;
    const { cle, justes } = etape,
      dernier = a.rang === a.x.etapes.length - 1,
      bon = justes.includes(valeur);
    placer(a.rang, valeur, bon ? 'juste' : 'faux');
    if (bon) {
      if (dernier) {
        accordJuste();
        conclure();
        sonner();
      } else {
        sonnerNote(a.rang * 2 + 2, 1.2);
        a.passe = t + 0.35;
        dire(`✓ ${majuscule(texteDe(cle, valeur))}.`, 'oui');
      }
    } else {
      a.fautes++;
      partie.serie = 0;
      musique.sfx('wrong');
      a.corrige = t + 1.2;
      dire(
        `✗ ${majuscule(texteDe(cle, valeur))} ? Non : ${texteDe(cle, justes[0]).toLowerCase()}.`,
        'non',
      );
      mesurer();
    }
  }
  // Pose une réponse et son état sur la courbe, les repères et les boutons.
  function placer(rang, valeur, etat) {
    const a = partie.carte;
    a.mis[rang] = valeur;
    a.etats[rang] = etat;
    vise = 0;
    eteindre();
    marquer();
  }
  // Toutes les étapes sont posées : la phrase à retenir.
  function conclure() {
    const a = partie.carte,
      bon = !a.fautes && a.etats.every((e) => e === 'juste');
    dire(`${bon ? '✓' : '✗'} ${conclusion(a)}`, bon ? 'oui' : 'non');
  }
  function avancer() {
    const a = partie.carte,
      ton = $('dit').className,
      dit = $('dit').textContent;
    a.passe = 0;
    a.rang++;
    a.libre = audio.currentTime + 0.05;
    a.secours = audio.currentTime + temps() * (a.perdue ? 2.5 : 5);
    boutons();
    dire(`${dit} ${question(true)}`, ton);
  }
  // La courbe est finie : le drop part dès la mesure suivante.
  function sonner() {
    const a = partie.carte,
      n = Math.ceil(partie.pas / 16);
    if (a.sonne || n >= a.drop) return;
    a.drop = musique.dropBar = n;
    musique.buildBar = null;
    const reste = partie.debut + n * 16 * (15 / partie.bpm) - audio.currentTime;
    if (reste > 0.5) musique.riser(audio.currentTime, reste);
  }
  // Au drop : la carte est notée ; ce qui manque est posé par le jeu.
  function reveler() {
    const a = partie.carte,
      { classe, etapes } = a.x;
    a.revele = true;
    a.corrige = a.passe = 0;
    lacher();
    const manque = a.etats.some((e) => e !== 'juste');
    etapes.forEach((e, i) => {
      if (a.etats[i] !== 'juste') placer(i, e.justes[0], 'montre');
    });
    a.rang = etapes.length;
    if (manque) {
      boutons();
      conclure();
    }
    const bon = !manque && !a.fautes;
    if (!calme) {
      $('scene').classList.remove('drop');
      void $('scene').offsetWidth;
      $('scene').classList.add('drop');
    }
    // Trois mesures pour lire une correction, deux quand tout est bon : le temps que la courbe se joue.
    partie.change = a.drop + (bon && !a.essai ? 2 : 3);
    if (bon) {
      partie.serie++;
      partie.points +=
        (a.aidee ? 50 : 100) +
        Math.round(Math.max(0, niveau.mesures - (a.sonne - a.debut) / (temps() * 4))) * 25 +
        Math.min(10, partie.serie) * 10;
      if (partie.serie % 5 === 0) feliciter(`Série de ${partie.serie}`);
      if (!a.aidee) partie.trouvees[classe] = (partie.trouvees[classe] ?? 0) + 1;
    } else {
      partie.serie = 0;
      if (!a.essai) {
        partie.ratees.add(classe);
        sauve.su[classe] = 0;
      }
    }
    compterErreur(sauve, classe, bon, a.aidee);
    // Il manque un passage réussi sans aide : la carte revient un peu plus tard.
    const trouvees = partie.trouvees[classe] ?? 0,
      prevues = partie.file.filter((x) => x === a.x).length;
    if (trouvees + prevues < niveau.besoin) {
      let place = Math.min(partie.file.length, 3);
      while (partie.file[place - 1] === a.x || partie.file[place] === a.x) place++;
      partie.file.splice(place, 0, a.x);
    }
    if (trouvees >= niveau.besoin && !partie.ratees.has(classe)) sauve.su[classe] = 1;
    garder();
    mesurer();
  }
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
      suite = `${niveau.reste[ratees.length > 1 ? 1 : 0]} du premier coup au prochain passage.${ralentir(sauve, niveau.tempos, ratees.length, n)}`;
    else if (sauve.tempo < niveau.tempos.length - 1) {
      sauve.tempo++;
      suite = `Le tempo passe de ${partie.bpm} à ${niveau.tempos[sauve.tempo]}.`;
    } else suite = 'C’est le tempo maximal : ce niveau est terminé.';
    garder();
    filtrer(ouvert, audio.currentTime);
    musique.releasePad();
    if (!ratees.length) musique.jingle('promote', sauve.tempo);
    $('titre').textContent = ratees.length
      ? `${n - ratees.length} sur ${n} du premier coup`
      : niveau.parfait;
    $('texte').textContent =
      `${partie.points.toLocaleString('fr-FR')} points${record ? ', ton record' : ''}. ${suite}`;
    $('revoir').innerHTML = ratees
      .map((x) => `<li><b>✗ ${x.nom}</b> : ${conclusion({ x })}</li>`)
      .join('');
    $('carnet').innerHTML = cartes
      .map(
        (x) =>
          `<tr><th><span class="${partie.ratees.has(x.classe) ? 'rate">✗' : 'su">✓'} ${x.nom}</span></th><td>${resumer(x)}</td></tr>`,
      )
      .join('');
    $('conseil').textContent = niveau.conseil;
    $('pause').disabled = true;
    $('suivant').hidden = !niveaux[niveaux.indexOf(niveau) + 1];
    $('bilan').hidden = false;
    finA = performance.now();
    $('bilan').scrollTop = 0;
    $('encore').focus({ preventScroll: true });
  }
  // Une ligne du bilan : « Début à 15 min, pic à 1 h, fin à 4 h » ou « Plus de rapide le matin ».
  const resumer = (x) =>
    x.qui
      ? `${sensDe[x.sens][0]} ${injections[x.qui][1]}`
      : majuscule(x.etapes.map((e) => texteDe(e.cle, e.justes[0])).join(', '));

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
    } else if (a.corrige && t >= a.corrige) {
      // La réponse fausse laisse la place à la bonne.
      a.corrige = 0;
      placer(a.rang, enCours().justes[0], 'montre');
      if (a.rang === a.x.etapes.length - 1) {
        conclure();
        sonner();
      } else a.passe = t + 0.7;
    } else if (a.passe && t >= a.passe) avancer();
    else if ((a.essai || a.perdue) && enCours() && !a.etats[a.rang] && t >= a.secours) allumer();
    const fin = partie.debut + a.drop * 16 * pas;
    $('distance').value = a.sonne ? 0 : Math.max(0, Math.min(1, (fin - t) / (fin - a.debut)));
  }
  setInterval(horloge, 25);

  // ---------- Repères, boutons, boîte ----------
  function graduer() {
    $('reperes').innerHTML = tracer()
      ? reperes.map(([n, u]) => `<span><b>${n}</b>${u}</span>`).join('')
      : moments.map(([nom]) => `<span>${nom}</span>`).join('');
    const g = $('graphe');
    if (tracer()) {
      g.tabIndex = 0;
      g.setAttribute('role', 'slider');
      g.setAttribute('aria-label', 'Temps après l’injection');
      g.setAttribute('aria-valuemin', 1);
      g.setAttribute('aria-valuemax', reperes.length);
    } else {
      g.removeAttribute('tabindex');
      g.setAttribute('role', 'img');
      g.setAttribute('aria-label', 'La glycémie sur une journée');
    }
  }
  const icone = (d) => `<svg viewBox="0 0 32 32" aria-hidden="true"><path d="${d}"/></svg>`;
  // Boutons de l’étape : « Pas de pic » au premier niveau, les quatre injections puis le sens au second.
  function boutons() {
    const cle = tracer() ? 'pic' : (enCours()?.cle ?? (partie?.carte ? 'sens' : 'qui')),
      choix =
        cle === 'pic'
          ? [[PLAT, 'Pas de pic', 'M3 23q2-8 7-8h12q5 0 7 8', '0']]
          : Object.entries(cle === 'qui' ? injections : sensDe).map(([v, x], i) => [
              v,
              x[0],
              x.at(-1),
              i + 1,
            ]);
    $('tampons').innerHTML = choix
      .map(
        ([v, nom, dessin, touche]) =>
          `<button type="button" data-v="${v}" data-touche="${touche}">${icone(dessin)}<span>${nom}</span><kbd>${touche}</kbd></button>`,
      )
      .join('');
    $('tampons').dataset.cle = cle;
    marquer();
  }
  const boutonDe = (valeur) => $('tampons').querySelector(`[data-v="${valeur}"]`);
  // Reporte les états des étapes sur les voyants, les repères du temps et les boutons.
  function marquer() {
    const a = partie?.carte,
      etats = ['juste', 'faux', 'montre'];
    $('voyants').innerHTML = (a?.etats ?? []).map((e) => `<i class="${e}"></i>`).join('');
    for (const e of [...$('reperes').children, ...$('tampons').children])
      e.classList.remove(...etats);
    const cle = $('tampons').dataset.cle;
    for (const b of $('tampons').children)
      b.disabled = !a || enCours()?.cle !== cle || !!a.etats[a.rang] || !!a.sonne;
    a?.x.etapes.forEach((e, i) => {
      if (!a.etats[i]) return;
      const v = a.mis[i];
      if (tracer() && v !== PLAT) $('reperes').children[v - 1].classList.add(a.etats[i]);
      else if (e.cle === cle) boutonDe(v)?.classList.add(a.etats[i]);
    });
  }
  function allumer() {
    const a = partie.carte,
      juste = enCours().justes[0];
    a.aidee = true;
    a.secours = Infinity;
    (tracer() && juste !== PLAT ? $('reperes').children[juste - 1] : boutonDe(juste)).classList.add(
      'guide',
    );
  }
  function eteindre() {
    for (const e of [...$('reperes').children, ...$('tampons').children])
      e.classList.remove('guide');
  }
  function emballer(a) {
    const b = $('boite');
    if (!a.medicament) return;
    ecrireBoite($('dci'), $('noms'), a.medicament);
    if (a.marques) {
      for (const e of [...$('noms').children])
        if (!a.marques.includes(e.firstChild.data)) e.remove();
      ajusterBoite($('dci'), $('noms'));
    }
    $('formule').setAttribute('aria-label', `Schéma : ${a.medicament}`);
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
    const n = Object.values(partie?.trouvees ?? {}).filter((v) => v >= niveau.besoin).length;
    $('mSues').textContent = `${n} / ${niveau.cartes.length}`;
    $('mSerie').textContent = partie?.serie ?? 0;
    $('mTempo').textContent = partie?.bpm ?? niveau.tempos[sauve.tempo];
  }
  const dire = (texte, genre = '') => {
    $('dit').textContent = lier(texte);
    $('dit').className = genre;
  };

  // ---------- Les courbes, en nombres ----------
  const doux = (x) => {
    const p = Math.max(0, Math.min(1, x));
    return p * p * (3 - 2 * p);
  };
  // Niveau 1 : le rang « u » va de 0 (l’injection) au dernier repère ; les heures suivent, repère par repère.
  const heures = [0, ...reperes.map((r) => r[2])];
  function heureA(u) {
    const i = Math.min(heures.length - 2, Math.floor(u));
    return heures[i] + (u - i) * (heures[i + 1] - heures[i]);
  }
  // Ce qui est tracé de la courbe : les étapes posées, plus celle que le doigt vise.
  function trace(a) {
    const r = {};
    a.x.etapes.forEach((e, i) => {
      const v = a.mis[i] ?? (i === a.rang && vise ? vise : null);
      if (v !== null) r[e.cle] = v;
    });
    if (r.pic === PLAT) return { plat: true, fin: r.fin };
    // Une étape posée avant la précédente ne fait pas reculer la courbe.
    if (r.pic) r.pic = Math.max(r.pic, (r.debut ?? 0) + 0.4);
    if (r.fin) r.fin = Math.max(r.fin, (r.pic ?? r.debut ?? 0) + 0.4);
    return r;
  }
  // Hauteur de l’action, de 0 à 1, au rang « u » ou, avec « ech », à l’heure « u ».
  function action({ plat, debut = 0, pic, fin }, haut, u, ech = (rang) => rang) {
    const de = (a, b) => doux((u - ech(a)) / (ech(b) - ech(a)));
    if (plat) return haut * de(1.6, 4) * (fin ? 1 - de(fin - 0.3, fin) : 1);
    if (!pic) return 0;
    if (u <= ech(pic)) return haut * de(debut, pic);
    return fin ? haut * (1 - de(pic, fin)) : haut;
  }
  // Niveau 2 : la glycémie de la journée, un point changé de peu à chaque passage.
  function journee(change) {
    return normale.map(([x, v]) => [
      x,
      change[x] ? Math.round((change[x] + (Math.random() - 0.5) * 0.2) * 10) / 10 : v,
    ]);
  }
  function glycemie(points, x) {
    const i = Math.max(
        1,
        points.findIndex((p) => p[0] >= x),
      ),
      [[x0, v0], [x1, v1]] = [points[i - 1], points[i]];
    return v0 + (v1 - v0) * doux((x - x0) / (x1 - x0));
  }
  // Au drop, la glycémie rentre dans la zone.
  const rentrer = (points, part) => points.map(([x, v], i) => [x, v + (normale[i][1] - v) * part]);
  // La courbe jouée en musique, de 0 à 1, à la fraction « x » d’une journée.
  function hauteur(x) {
    const a = partie.carte;
    if (tracer()) return action(trace(a), a.x.haut, x * 24, heureA);
    return (glycemie(normale, x) - 0.6) / 1.2;
  }

  // ---------- Dessin ----------
  const toile = $('toile'),
    c = toile.getContext('2d'),
    f = $('formule').getContext('2d');
  const teinte = theme.hue,
    accent = `hsl(${teinte} 83% 77%)`,
    blanc = '#f2f5fb',
    vert = '#8ff0b2',
    rouge = '#ff9b91',
    jaune = getComputedStyle(document.documentElement).getPropertyValue('--montre').trim(),
    couleurs = { juste: vert, faux: rouge, montre: jaune };
  let L = 0,
    H = 0,
    fond = null,
    g = null, // cadre de la courbe
    vise = 0, // repère sous le doigt ou choisi au clavier
    traceFormule = 1;
  function taille() {
    const r = $('scene').getBoundingClientRect(),
      d = Math.min(2, devicePixelRatio || 1);
    L = r.width;
    H = r.height;
    if (!L || !H) return;
    toile.width = Math.round(L * d);
    toile.height = Math.round(H * d);
    c.setTransform(d, 0, 0, d, 0, 0);
    fond = peindreDecor(L, H, d, teinte, (p, u, rail) => flacons(p, u, rail, L, teinte));
    $('scene').classList.toggle('journee', !tracer());
    const q = $('graphe').getBoundingClientRect(),
      marge = Math.min(34, L * 0.075);
    g = {
      x: q.left - r.left + marge,
      l: q.width - marge * 2,
      haut: q.top - r.top + 16,
      bas: q.bottom - r.top - $('reperes').offsetHeight,
      cadre: [q.left - r.left, q.top - r.top, q.width, q.height],
      marge,
    };
    g.pas = g.l / reperes.length;
    const face = $('formule').getBoundingClientRect();
    $('formule').width = Math.round(face.width * d);
    $('formule').height = Math.round(face.height * d);
    f.setTransform(d, 0, 0, d, 0, 0);
    traceFormule = -1;
    if (partie?.carte?.medicament) ajusterBoite($('dci'), $('noms'));
    dessiner();
  }
  // Place d’un rang sur l’axe : repères également espacés, ou vraie durée sur 24 heures après le drop.
  const abscisse = (u, etale) => g.x + g.pas * u * (1 - etale) + (heureA(u) / 24) * g.l * etale;
  function placerReperes(etale) {
    if (g.etale === etale && g.niveau === niveau) return;
    g.etale = etale;
    g.niveau = niveau;
    const spans = [...$('reperes').children];
    let suivant = Infinity;
    for (let i = spans.length - 1; i >= 0; i--) {
      const x = tracer() ? abscisse(i + 1, etale) : g.x + g.l * moments[i][1];
      spans[i].style.left = `${(x - g.cadre[0]).toFixed(1)}px`;
      // Une journée entière à l’échelle : les premiers repères se touchent, seuls les lisibles restent.
      const cache = etale > 0.02 && (suivant - x < 34 || x > g.x + g.l + 3 || x < g.x + 26);
      spans[i].classList.toggle('cache', cache);
      if (!cache) suivant = x;
    }
  }
  function rond(x, y, r, remplir, trait) {
    c.beginPath();
    c.arc(x, y, r, 0, 7);
    c.fillStyle = remplir;
    c.fill();
    if (!trait) return;
    c.strokeStyle = trait;
    c.lineWidth = 2.5;
    c.stroke();
  }
  // Une seringue, l’aiguille vers le bas.
  function seringue(x, y, couleur, s = 1) {
    c.save();
    c.translate(x, y);
    c.scale(s, s);
    c.strokeStyle = couleur;
    c.lineWidth = 1.8;
    c.stroke(new Path2D('M0 0v-7M-4-7h8v-14h-8ZM-6-21h12M0-21v-6M-4-27h8M-4-12h4M-4-16h4'));
    c.restore();
  }
  function cadre() {
    const [x, y, l, h] = g.cadre;
    c.fillStyle = 'rgb(9 14 28 / .9)';
    c.strokeStyle = `hsl(${teinte} 40% 50% / .45)`;
    c.lineWidth = 1;
    c.beginPath();
    c.roundRect(x + 0.5, y + 0.5, l - 1, h - 1, 9);
    c.fill();
    c.stroke();
  }
  // Trait de la courbe, avec un fond dégradé jusqu’à la ligne de base.
  function peindreCourbe(points, couleur, base) {
    c.beginPath();
    for (const [x, y] of points) c.lineTo(x, y);
    c.lineJoin = 'round';
    c.strokeStyle = couleur;
    c.lineWidth = 3.5;
    c.stroke();
    if (base === undefined) return;
    c.lineTo(points.at(-1)[0], base);
    c.lineTo(points[0][0], base);
    c.closePath();
    const d = c.createLinearGradient(0, g.haut, 0, base);
    d.addColorStop(0, `hsl(${teinte} 83% 70% / .34)`);
    d.addColorStop(1, `hsl(${teinte} 83% 70% / .04)`);
    c.fillStyle = d;
    c.fill();
  }
  // La tête de lecture suit la courbe pendant qu’elle se joue.
  function lecture(a, t, y) {
    if (!a.revele || calme) return;
    const p = (t - a.sonne) / (chant * (15 / partie.bpm));
    if (p < 0 || p > 1) return;
    const x = g.x + g.l * p;
    c.fillStyle = 'rgb(255 255 255 / .25)';
    c.fillRect(x - 1, g.haut - 8, 2, g.bas - g.haut + 8);
    rond(x, y(p), 6, '#fff');
  }
  function dessinerAction(a, t) {
    const { haut } = a.x,
      etale = a.revele && !calme ? doux((t - a.sonne) / 0.6) : 0,
      s = trace(a),
      bon = a.revele && !a.fautes && a.etats.every((e) => e === 'juste'),
      h = g.bas - g.haut - 6,
      y = (v) => g.bas - 2 - v * h,
      // De l’axe des repères à l’axe des heures, la courbe glisse sans se casser.
      niveauDe = (u) =>
        action(s, haut, u) * (1 - etale) + action(s, haut, heureA(u), heureA) * etale,
      [cx, , cl] = g.cadre;
    placerReperes(etale);
    c.save();
    c.beginPath();
    c.rect(cx, 0, cl, H);
    c.clip();
    // Une ligne par repère, la ligne de base et l’injection.
    c.lineWidth = 1;
    c.strokeStyle = `hsl(${teinte} 40% 60% / .22)`;
    c.beginPath();
    reperes.forEach((_, i) => {
      if ($('reperes').children[i].classList.contains('cache')) return;
      const x = abscisse(i + 1, etale);
      c.moveTo(x, g.haut - 6);
      c.lineTo(x, g.bas);
    });
    c.stroke();
    c.strokeStyle = `hsl(${teinte} 50% 70% / .7)`;
    c.lineWidth = 1.5;
    c.beginPath();
    c.moveTo(cx, g.bas);
    c.lineTo(cx + cl, g.bas);
    c.stroke();
    // La courbe s’arrête là où l’on en est.
    const bout = s.fin ?? (s.plat ? reperes.length : (s.pic ?? s.debut ?? 0)),
      points = [];
    for (let u = 0; u <= bout + 1e-6; u += 0.05) points.push([abscisse(u, etale), y(niveauDe(u))]);
    if (points.length > 1) {
      if (s.plat && !s.fin) c.setLineDash([10, 8]);
      peindreCourbe(points, bon ? vert : blanc, g.bas);
      c.setLineDash([]);
    }
    // La réponse en cours, sous le doigt.
    if (vise && !a.etats[a.rang]) {
      const x = abscisse(vise, etale);
      c.strokeStyle = blanc;
      c.lineWidth = 2;
      c.beginPath();
      c.moveTo(x, g.haut - 6);
      c.lineTo(x, g.bas);
      c.stroke();
    }
    a.x.etapes.forEach((e, i) => {
      if (!a.etats[i] || a.mis[i] === PLAT) return;
      const u = s[e.cle];
      rond(abscisse(u, etale), y(niveauDe(u)), 6.5, couleurs[a.etats[i]], '#0b1020');
    });
    // Plus d’une journée : la courbe sort du cadre.
    if (etale > 0.9 && s.fin && heureA(s.fin) > 24) {
      c.fillStyle = blanc;
      c.textAlign = 'right';
      c.textBaseline = 'alphabetic';
      police(c, 15);
      c.fillText(`${heureA(s.fin)} h ›`, cx + cl - 8, y(haut) - 12);
    }
    c.restore();
    seringue(g.x, g.bas - 1, accent, Math.min(1.35, h / 60));
    lecture(a, t, (p) => y(action(s, haut, p * 24, heureA)));
  }
  const etatDe = (a, cle) => a.etats[a.x.etapes.findIndex((e) => e.cle === cle)];
  function dessinerJournee(a, t) {
    placerReperes(0);
    const h = g.bas - g.haut,
      base = g.bas - 2,
      place = (x) => g.x + g.l * x,
      sol = base - Math.max(34, h * 0.24), // les seringues et leur action, sous la glycémie
      y = (v) => sol - 4 - ((v - 0.4) / 2.4) * (sol - g.haut - 10),
      part = a.revele ? (calme ? 1 : doux((t - a.sonne) / 0.9)) : 0,
      points = rentrer(a.points, part),
      [cx, , cl] = g.cadre;
    // La zone à viser : 0,70 à 1,80 g/L.
    c.fillStyle = `hsl(${teinte} 60% 45% / .17)`;
    c.fillRect(cx, y(1.8), cl, y(0.7) - y(1.8));
    c.strokeStyle = `hsl(${teinte} 83% 77% / .5)`;
    c.lineWidth = 1.3;
    c.setLineDash([7, 7]);
    c.beginPath();
    for (const v of [0.7, 1.8]) {
      c.moveTo(cx, y(v));
      c.lineTo(cx + cl, y(v));
    }
    c.stroke();
    c.setLineDash([]);
    c.fillStyle = `hsl(${teinte} 60% 80%)`;
    c.textAlign = 'left';
    c.textBaseline = 'alphabetic';
    police(c, 12, 650);
    c.fillText('1,8', cx + 5, y(1.8) - 5);
    c.fillText('0,7', cx + 5, y(0.7) + 14);
    c.strokeStyle = `hsl(${teinte} 40% 60% / .3)`;
    c.beginPath();
    for (const [, x] of moments) {
      c.moveTo(place(x), g.haut - 6);
      c.lineTo(place(x), base);
    }
    c.moveTo(cx, base);
    c.lineTo(cx + cl, base);
    c.stroke();
    // L’action de chaque insuline : montrée à la première rencontre, puis pour l’injection choisie.
    const choix = a.mis[0],
      etat = a.etats[0];
    for (const [cle, [, , quand, de, a1]] of Object.entries(injections)) {
      const choisie = cle === choix,
        couleur = choisie ? couleurs[etat] : `hsl(${teinte} 50% 72%)`;
      if (choisie || (a.essai && !a.revele)) {
        const long = cle === 'lente',
          haut = (base - sol) * (long ? 0.4 : 0.86);
        c.beginPath();
        for (let i = 0; i <= 40; i++) {
          const x = de + ((a1 - de) * i) / 40,
            v = long ? 1 : doux(Math.min(1, i / 14)) * (1 - doux((i - 14) / 26));
          c.lineTo(place(x), base - haut * v);
        }
        c.globalAlpha = choisie ? 0.42 : 0.17;
        c.fillStyle = couleur;
        c.lineTo(place(a1), base);
        c.lineTo(place(de), base);
        c.fill();
        c.globalAlpha = 1;
      }
      seringue(place(quand), base - 1, couleur, Math.min(1.05, (base - sol) / 32));
      // Le sens choisi, à côté de la seringue.
      if (choisie && a.mis[1]) {
        const s = a.mis[1] === 'plus' ? -1 : 1,
          px = place(quand) + (quand > 0.9 ? -18 : 18),
          py = base - (base - sol) * 0.52;
        c.strokeStyle = couleurs[etatDe(a, 'sens')];
        c.lineWidth = 3.5;
        c.beginPath();
        c.moveTo(px, py - s * 9);
        c.lineTo(px, py + s * 9);
        c.moveTo(px - 6, py + s * 3);
        c.lineTo(px, py + s * 9);
        c.lineTo(px + 6, py + s * 3);
        c.stroke();
      }
    }
    // La glycémie, puis ses six mesures ; celles qui sortent de la zone sont en grand.
    const suite = [];
    for (let i = 0; i <= 160; i++) suite.push([place(i / 160), y(glycemie(points, i / 160))]);
    peindreCourbe(
      suite,
      a.revele && part > 0.9 ? (a.fautes || a.etats.includes('montre') ? blanc : vert) : blanc,
    );
    c.textAlign = 'center';
    c.textBaseline = 'alphabetic';
    for (const [, x] of moments) {
      const v = glycemie(points, x),
        hors = v < 0.7 || v > 1.8,
        px = Math.max(cx + 18, Math.min(cx + cl - 18, place(x)));
      rond(place(x), y(v), hors ? 7 : 4.5, hors ? '#0b1020' : blanc, blanc);
      c.fillStyle = blanc;
      police(c, hors ? 19 : 14, hors ? 800 : 650);
      c.fillText(v.toFixed(1).replace('.', ','), px, y(v) + (hors ? (v < 1 ? 25 : -13) : 21));
    }
    lecture(a, t, (p) => y(glycemie(points, p)));
  }
  function dessiner() {
    if (!L || !H || !fond) return;
    const enJeu = partie && !partie.finie,
      t = enJeu ? audio.currentTime : 0,
      a = enJeu ? partie.carte : null;
    c.drawImage(fond, 0, 0, L, H);
    const dernier = enJeu ? partie.drops.findLast((d) => d <= t) : undefined,
      drop = dernier === undefined || calme ? 0 : Math.max(0, 1 - (t - dernier) / 1.1);
    if (drop) {
      const d = c.createRadialGradient(L / 2, H / 2, 10, L / 2, H / 2, L * 0.6);
      d.addColorStop(0, `hsl(${teinte} 83% 70% / ${0.5 * drop})`);
      d.addColorStop(1, `hsl(${teinte} 83% 70% / 0)`);
      c.fillStyle = d;
      c.fillRect(0, 0, L, H);
    }
    c.lineCap = 'round';
    cadre();
    if (!a) {
      placerReperes(0);
      f.clearRect(0, 0, 2000, 2000);
      return;
    }
    if (tracer()) dessinerAction(a, t);
    else dessinerJournee(a, t);
    // Le schéma de l’insuline se construit en quatre temps.
    if (a.medicament && traceFormule < 1) {
      const part = calme ? 1 : Math.max(0.01, Math.min(1, (t - a.debut) / (temps() * 4)));
      if (part !== traceFormule) {
        const { clientWidth: l, clientHeight: h } = $('formule');
        f.clearRect(0, 0, 2000, 2000);
        dessinerFormule(
          f,
          a.medicament,
          { x: l / 2, y: h / 2, l: l - 14, h: h - 8 },
          { part, trait: accent, atomes: blanc },
        );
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
  // Sur la courbe, le doigt se pose, glisse si besoin, et la réponse part quand il se lève.
  let prise = null; // carte et étape pour lesquelles le doigt est posé
  const libre = () => {
    const a = partie?.carte;
    return a && enCours() && !enPause && !a.etats[a.rang] && !a.sonne;
  };
  const repereSous = (e) =>
    Math.max(
      1,
      Math.min(
        reperes.length,
        Math.round((e.clientX - $('scene').getBoundingClientRect().left - g.x) / g.pas),
      ),
    );
  function viser(rang) {
    vise = rang;
    $('graphe').setAttribute('aria-valuenow', rang || 1);
    $('graphe').setAttribute('aria-valuetext', rang ? dureeDe(reperes[rang - 1]) : '');
    [...$('reperes').children].forEach((e, i) => e.classList.toggle('vise', i === rang - 1));
  }
  const graphe = $('graphe');
  graphe.addEventListener('pointerdown', (e) => {
    if (!tracer() || !libre() || audio.currentTime < partie.carte.libre) return;
    e.preventDefault();
    graphe.focus({ preventScroll: true });
    prise = [partie.carte, partie.carte.rang];
    try {
      graphe.setPointerCapture(e.pointerId);
    } catch {}
    viser(repereSous(e));
    sonnerNote(vise);
  });
  graphe.addEventListener('pointermove', (e) => {
    if (!prise || !libre()) return;
    const rang = repereSous(e);
    if (rang === vise) return;
    viser(rang);
    sonnerNote(rang, 0.7);
  });
  graphe.addEventListener('pointerup', () => {
    const pour = prise,
      rang = vise;
    lacher();
    if (pour && rang && pour[0] === partie?.carte && pour[1] === partie.carte.rang) repondre(rang);
  });
  graphe.addEventListener('pointercancel', lacher);
  function lacher() {
    prise = null;
    viser(0);
  }
  $('tampons').addEventListener('pointerdown', (e) => {
    const b = e.target.closest('button');
    if (!b || b.disabled || e.button) return;
    appuyer(b);
  });
  // Un clic sans pointeur : clavier ou lecteur d’écran.
  $('tampons').addEventListener('click', (e) => {
    const b = e.target.closest('button');
    if (b && !b.disabled && !e.detail) appuyer(b);
  });
  const appuyer = (b) => repondre(b.dataset.v === String(PLAT) ? PLAT : b.dataset.v);

  $('niveaux').onclick = (e) => {
    const cible = e.target.closest('button');
    if (!cible) return;
    choisir(niveaux[cible.dataset.n]);
    accueillir();
    $('niveaux').children[cible.dataset.n].focus();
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
    lacher();
    enPause = oui;
    montrerPause(oui);
    holdClock(audio, oui);
  }
  $('pause').onclick = () => pauser(!enPause);
  // Le drapeau et sa fiche sont communs à tous les jeux (src/retours.js).
  createFeedback({
    place: document.querySelector('.controls'),
    pause: pauser,
    card: () => partie?.carte && (partie.carte.medicament ?? partie.carte.x.nom),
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
  // Au clavier : les flèches choisissent le moment, Entrée le pose ; les chiffres sont les boutons.
  document.addEventListener('keydown', (e) => {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    const cran = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[e.key];
    if (cran && tracer()) {
      if (!libre()) return;
      e.preventDefault();
      viser(Math.max(1, Math.min(reperes.length, vise + cran)));
      sonnerNote(vise, 0.7);
      return;
    }
    if (e.repeat) return;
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
    if (enPause) return;
    const b = [...$('tampons').children].find((x) => x.dataset.touche === e.key);
    if (b) {
      if (!b.disabled) appuyer(b);
      return;
    }
    if ((e.key === 'Enter' || e.key === ' ') && !e.target.closest('button') && libre() && vise) {
      e.preventDefault();
      const rang = vise;
      lacher();
      repondre(rang);
    }
  });
  function choisir(n) {
    niveau = n;
    sauve = lire(n);
    graduer();
    boutons();
    $('type').textContent = n.quoi;
  }
  function accueillir() {
    const n = sues(niveau, sauve),
      total = niveau.cartes.length;
    $('distance').value = 1;
    $('dci').textContent = 'Les courbes';
    $('noms').innerHTML = '';
    $('scene').classList.remove('drop');
    boutons();
    ajusterBoite($('dci'), $('noms'));
    dire(niveau.accueil);
    mesurer();
    $('famille').textContent = theme.label;
    $('nomNiveau').textContent = `Les courbes · ${niveau.nom}`;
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
        : `Déjà ${n} sur ${total} du premier coup.`;
    $('sans').hidden = !sauve.aide;
    taille();
  }
  choisir(niveaux[0]);
  accueillir();
}
