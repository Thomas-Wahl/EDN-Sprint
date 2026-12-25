'use strict';

{
  const $ = (id) => document.getElementById(id);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Contenu : famille « Tension et cœur » (objectifs 330-02 à 330-05) ----------
  // Couleur, pictogramme et motifs d’arpège viennent de la matière du jeu principal (data/themes.js).
  const matiere = 'cardio',
    theme = themes[matiere];
  // Une clé par tiroir ; l’ordre des tiroirs ne change jamais.
  const tiroirs = {
    anse: { nom: 'Diurétique de l’anse' },
    thiazidique: { nom: 'Thiazidique' },
    epargneur: { nom: 'Épargneur de potassium' },
    beta: { nom: 'Bêtabloquant' },
    iec: { nom: 'IEC' },
    sartan: { nom: 'Sartan (ARA2)' },
    dihydro: { nom: 'Dihydropyridine' },
    frein: { nom: 'Calcique bradycardisant' },
  };
  const ordre = Object.keys(tiroirs);
  ordre.forEach((k, i) => (tiroirs[k].degre = [0, 2, 3, 4, 6, 7, 9, 10][i]));

  // Gélules : [tiroir, texte, ce qu’il faut en retenir, montrée avec les indices].
  // Dans un nom, « | » sépare la terminaison commune à la classe ; sans « | », le nom est à savoir tel quel.
  const niveaux = [
    {
      cle: 'edn-sprint-mini-medicaments-tri-tension',
      nom: 'Molécules',
      titre: 'Molécules',
      quoi: ['molécule', 'molécules'],
      tempos: [112, 120, 128, 138],
      cran: 1, // temps de musique par cran de l’éprouvette
      chutes: [11, 11, 9, 9], // crans avant le fond, à chaque tempo
      depart: 'Chaque molécule dans sa classe, avec des indices puis de mémoire.',
      indices: {
        anse: 'furosémide, bumétanide',
        thiazidique: '‑thiazide, indapamide',
        epargneur: 'spironolactone, ‑rénone, amiloride',
        beta: '‑olol, ‑alol, ‑dilol',
        iec: '‑pril',
        sartan: '‑sartan',
        dihydro: '‑dipine',
        frein: 'vérapamil, diltiazem',
      },
      gelules: [
        ['anse', 'Furosémide', 'Par voie veineuse, agit en quelques minutes', 1],
        ['anse', 'Bumétanide', 'Même action que le furosémide', 1],
        ['thiazidique', 'Hydrochloro|thiazide', 'Protéger la peau du soleil', 1],
        ['thiazidique', 'Indapamide', 'Apparenté aux thiazidiques, à retenir tel quel', 1],
        ['epargneur', 'Spironolactone', 'Peut donner une gynécomastie', 1],
        ['epargneur', 'Éplé|rénone', 'Remplace la spironolactone si gynécomastie', 1],
        ['epargneur', 'Finé|rénone', 'Diabète de type 2 avec albuminurie'],
        ['epargneur', 'Amiloride', 'Bloque le canal sodique, pas l’aldostérone', 1],
        ['beta', 'Bisopr|olol', 'Cardiosélectif', 1],
        ['beta', 'Métopr|olol', 'Cardiosélectif'],
        ['beta', 'Nébiv|olol', 'Cardiosélectif, et dilate les vaisseaux'],
        ['beta', 'Propran|olol', 'Non cardiosélectif'],
        ['beta', 'Carvé|dilol', 'Bloque aussi les récepteurs alpha', 1],
        ['beta', 'Labét|alol', 'Bloque aussi les alpha, possible pendant la grossesse', 1],
        ['beta', 'Sot|alol', 'Antiarythmique, risque de torsades de pointes'],
        ['iec', 'Rami|pril', 'La terminaison ‑pril suffit', 1],
        ['iec', 'Périndo|pril', 'La terminaison ‑pril suffit'],
        ['iec', 'Énala|pril', 'La terminaison ‑pril suffit'],
        ['sartan', 'Val|sartan', 'Associé au sacubitril dans l’insuffisance cardiaque', 1],
        ['sartan', 'Candé|sartan', 'La terminaison ‑sartan suffit'],
        ['sartan', 'Lo|sartan', 'La terminaison ‑sartan suffit'],
        ['dihydro', 'Amlo|dipine', 'Peut faire gonfler les chevilles', 1],
        ['dihydro', 'Nifé|dipine', 'Aussi dans la menace d’accouchement prématuré'],
        ['dihydro', 'Nicar|dipine', 'En perfusion dans l’urgence hypertensive'],
        ['dihydro', 'Lercani|dipine', 'La terminaison ‑dipine suffit'],
        ['frein', 'Vérapamil', 'Finit en ‑mil, pas en ‑pril', 1],
        ['frein', 'Diltiazem', 'Ralentit le cœur, comme le vérapamil', 1],
      ],
    },
    {
      cle: 'edn-sprint-mini-medicaments-tri-tension-2',
      nom: 'Mécanismes et indications',
      titre: 'Mécanismes et indications',
      quoi: ['carte', 'cartes'],
      tempos: [152, 160, 172, 184],
      cran: 2,
      chutes: [10, 10, 9, 9],
      depart: 'À quelle classe penser en premier ? Avec des indices, puis de mémoire.',
      indices: {
        anse: 'NKCC2, œdème aigu, rein abîmé',
        thiazidique: 'NaCl distal, calculs, HTA simple',
        epargneur: 'aldostérone, ENaC, ascite',
        beta: 'adrénaline, tremblement, varices',
        iec: 'enzyme, bradykinine, sclérodermie',
        sartan: 'récepteur AT1, toux, sacubitril',
        dihydro: 'artérioles, Raynaud, vasospasme',
        frein: 'nœud AV, algie, asthme',
      },
      gelules: [
        ['anse', 'Bloque le cotransporteur NKCC2', 'Dans la branche large ascendante de Henle', 1],
        ['anse', 'Œdème aigu du poumon', 'Furosémide par voie veineuse', 1],
        [
          'anse',
          'Diurétique efficace quand le DFG est très bas',
          'Les thiazidiques ne le sont plus',
          1,
        ],
        [
          'thiazidique',
          'Bloque le cotransporteur NaCl du tube distal',
          'Plus loin que l’anse de Henle',
          1,
        ],
        [
          'thiazidique',
          'Calculs calciques avec hypercalciurie',
          'Fait baisser le calcium des urines',
          1,
        ],
        [
          'thiazidique',
          'Diurétique de l’hypertension simple',
          'Hydrochlorothiazide ou indapamide',
          1,
        ],
        ['epargneur', 'Bloque le récepteur de l’aldostérone', 'Spironolactone, éplérénone', 1],
        ['epargneur', 'Bloque le canal sodique ENaC', 'Amiloride', 1],
        ['epargneur', 'Hyperaldostéronisme primaire bilatéral', 'Spironolactone', 1],
        [
          'epargneur',
          'Ascite du cirrhotique, premier diurétique',
          'Spironolactone, avec ou sans furosémide',
          1,
        ],
        ['beta', 'Bloque l’effet de l’adrénaline sur le cœur', 'Récepteurs bêta-1', 1],
        ['beta', 'Tremblement essentiel', 'Propranolol', 1],
        ['beta', 'Varices œsophagiennes, prévention du saignement', 'Carvédilol ou propranolol', 1],
        ['beta', 'Palpitations de l’hyperthyroïdie', 'Propranolol', 1],
        ['iec', 'Empêche de fabriquer l’angiotensine II', 'Bloque l’enzyme de conversion', 1],
        ['iec', 'Laisse la bradykinine s’accumuler', 'D’où la toux sèche et l’angio-œdème', 1],
        ['iec', 'Crise rénale sclérodermique', 'À débuter en urgence', 1],
        ['sartan', 'Bloque le récepteur AT1', 'C’est celui de l’angiotensine II', 1],
        ['sartan', 'Relais quand l’IEC fait tousser', 'Pas d’effet sur la bradykinine', 1],
        ['sartan', 'S’associe au sacubitril', 'Valsartan, dans l’insuffisance cardiaque', 1],
        [
          'dihydro',
          'Dilate les artérioles sans freiner le cœur',
          'D’où les œdèmes des chevilles',
          1,
        ],
        ['dihydro', 'Phénomène de Raynaud gênant', 'Nifédipine', 1],
        ['dihydro', 'Prévention du vasospasme après hémorragie méningée', 'Nimodipine', 1],
        ['dihydro', 'Menace d’accouchement prématuré', 'Nifédipine, pendant 48 heures', 1],
        [
          'frein',
          'Bloque le calcium dans le nœud auriculoventriculaire',
          'Freine la conduction',
          1,
        ],
        ['frein', 'Algie vasculaire de la face, traitement de fond', 'Vérapamil, avec un ECG', 1],
        ['frein', 'Ralentir une FA chez un asthmatique, FEVG normale', 'Vérapamil ou diltiazem', 1],
      ],
    },
  ];
  for (const n of niveaux)
    n.gelules = n.gelules.map(([tiroir, texte, retenir, montree]) => {
      const [debut, fin = ''] = texte.split('|');
      return { id: debut + fin, tiroir, debut, fin, retenir, montree: Boolean(montree) };
    });

  // ---------- Progression par niveau : « su » vaut 1 quand la gélule a été rangée du premier coup, sans indice ----------
  const lire = (n) => {
    const vide = { su: {}, indices: true, tempo: 0, record: 0 };
    try {
      return { ...vide, ...JSON.parse(localStorage.getItem(n.cle)) };
    } catch {
      return vide;
    }
  };
  let niveau, sauve;
  function choisir(n) {
    niveau = n;
    sauve = lire(n);
  }
  choisir(niveaux[0]);
  const sues = (n, s) => n.gelules.filter((g) => s.su[g.id]).length;
  function garder() {
    try {
      localStorage.setItem(niveau.cle, JSON.stringify(sauve));
    } catch {}
    noterBilan(
      'le-tri',
      niveaux.map((n) => [n.nom, sues(n, lire(n)), n.gelules.length]),
    );
  }

  // ---------- Musique ----------
  // Les airs (accords et mélodies) sont ceux du tri et ne servent nulle part ailleurs. L’habillage (tonalité,
  // batterie, basse, timbres) suit la matière ; l’arpège joue son motif, comme dans le jeu principal.
  const airs = [
    {
      chords: [
        [0, 5, 3, 4],
        [0, 2, 5, 6],
      ],
      melodies: [
        '0..0.4-. 2..2.4-. 4..4.7-. 6-4-2-..',
        '7..7.6-. 4..4.2-. 0..0.2-. 4-6-4-..',
        '4..4.2-. 0..0.4-. 7..7.6-. 4-------',
      ],
    },
    {
      chords: [
        [0, 3, 5, 4],
        [5, 6, 0, 2],
      ],
      melodies: [
        '0--4--2- ..4--7-- 6--4--2- 4-------',
        '7--6--4- ..2--4-- 0--2--4- 6-4-2---',
        '4--2--0- ..2--4-- 7--6--4- 2-------',
      ],
    },
  ];
  const mineur = [0, 2, 3, 5, 7, 8, 10];
  const habillages = {
    cardio: [
      // Big room dont la grosse caisse bat comme un cœur : deux coups rapprochés, puis un silence.
      {
        id: 'tri-diastole',
        key: 46,
        scale: mineur,
        kick: 'x..x .... x..x ....',
        snare: '.... x... .... x...',
        hat: '..x. ..x. ..x. ..xx',
        bass: { synth: 'sub', pattern: '0..0 ..2. 0..0 ..z.' },
        arp: 'pluck',
        lead: 'supersaw',
        bright: 6000,
      },
      // Drum & bass avec une extrasystole : un coup de grosse caisse en avance sur le temps.
      {
        id: 'tri-extrasystole',
        key: 43,
        scale: mineur,
        kick: 'x... ...x ..x. ....',
        snare: '.... x... .... x...',
        hat: 'x.xx x.x. x.xx x.x.',
        bass: { synth: 'reese', pattern: '0--- --.0 --4- 2---' },
        arp: 'bell',
        lead: 'supersaw',
        bright: 5800,
      },
    ],
  };
  niveaux.forEach((n, i) => (n.morceau = { ...habillages[matiere][i], ...airs[i] }));

  // Chaque tiroir est une note de leur gamme : bien ranger joue une mélodie. La série ajoute les couches.
  const volume = 0.55;
  let audio,
    musique,
    voileSon,
    muet = false;
  function ouvrirSon() {
    if (audio) return;
    audio = new (window.AudioContext || window.webkitAudioContext)();
    musique = new SprintMusic(audio);
    musique.bus.gain.value = muet ? 0 : volume;
    // Filtre refermé un instant après une erreur.
    voileSon = audio.createBiquadFilter();
    voileSon.frequency.value = 18000;
    musique.pump.disconnect();
    musique.pump.connect(voileSon).connect(musique.bus);
  }
  function energie(t) {
    if (t < partie.coupee) return 0;
    if (partie.passe === 0) return partie.serie >= 5 ? 2 : 1;
    return [2, 5, 9].filter((s) => partie.serie >= s).length + 1;
  }
  function jouerPas(pas, t) {
    const e = musique.pulse(
      pas,
      15 / partie.bpm,
      energie(t),
      theme,
      niveau.morceau,
      partie.passe && partie.serie >= 9 ? 4 : 1,
      t,
    );
    if (e.drop) partie.drops.push(t);
  }
  // La note du tiroir part sur la prochaine double croche.
  function noteDuTiroir(k) {
    const pas = 15 / partie.bpm,
      t = audio.currentTime + 0.01,
      quand = partie.debut + Math.ceil((t - partie.debut) / pas) * pas,
      midi = scaleNote(niveau.morceau, tiroirs[k].degre) + 24;
    musique.synth('bell', midi, quand, pas * 3, 0.13, 'fx', 5000, true);
    musique.synth('triangle', midi - 12, quand, pas * 2, 0.1, 'fx');
  }
  function sonFaux() {
    const t = audio.currentTime;
    musique.sfx('wrong');
    musique.dropBar = musique.buildBar = null;
    musique.tier = 0;
    voileSon.frequency.cancelScheduledValues(t);
    voileSon.frequency.setValueAtTime(500, t);
    voileSon.frequency.exponentialRampToValueAtTime(18000, t + 240 / partie.bpm);
  }

  // ---------- Partie ----------
  let partie = null,
    enPause = false,
    finA = 0;
  const temps = () => 60 / partie.bpm;
  // Ordre au hasard, sans deux gélules de suite du même tiroir tant que c’est possible.
  function melanger(gelules) {
    const reste = gelules
      .map((g) => [Math.random(), g])
      .sort((a, b) => a[0] - b[0])
      .map((x) => x[1]);
    const file = [];
    while (reste.length) {
      const avant = file.at(-1)?.tiroir,
        n = (k) => reste.filter((g) => g.tiroir === k).length,
        libres = reste.filter((g) => g.tiroir !== avant),
        // Un tiroir trop plein passe en premier, sinon il finirait en série.
        presse = libres.find((g) => n(g.tiroir) * 2 > reste.length);
      const g = presse ?? libres[0] ?? reste[0];
      reste.splice(reste.indexOf(g), 1);
      file.push(g);
    }
    return file;
  }
  // Prochain temps de la musique, au moins « delai » secondes plus tard.
  const surLeTemps = (delai) => {
    const t = audio.currentTime + delai;
    return partie.debut + Math.ceil((t - partie.debut) / temps()) * temps();
  };
  async function lancer() {
    ouvrirSon();
    await holdClock(audio, false);
    partie = {
      bpm: niveau.tempos[sauve.tempo],
      chute: niveau.chutes[sauve.tempo],
      debut: audio.currentTime + 0.12,
      pas: 0,
      passe: sauve.indices ? 0 : 1, // 0 : indices sur les tiroirs ; 1 : de mémoire
      file: [],
      rangees: [],
      ratees: new Set(),
      active: null,
      correction: null,
      envols: [],
      drops: [],
      coupee: 0,
      choc: -9,
      serie: 0,
      points: 0,
      finie: false,
    };
    musique.resetArrangement();
    $('accueil').hidden = $('bilan').hidden = true;
    $('pause').disabled = false;
    commencerPasse();
  }
  function commencerPasse() {
    const montrees = partie.passe === 0;
    partie.file = melanger(niveau.gelules.filter((g) => !montrees || g.montree));
    partie.total = partie.file.length;
    partie.rangees = [];
    garnir(montrees);
    taille();
    annoncer(
      montrees
        ? 'Les indices sont écrits sur les tiroirs.'
        : 'Plus d’indices : range chaque gélule de mémoire.',
    );
    partie.active = { attend: true };
    partie.reprise = surLeTemps(1.6);
    mesurer();
  }
  // La gélule suivante est cliquable tout de suite, puis elle tombe sur le temps.
  function suivante(delai = 0.22) {
    partie.correction = null;
    for (const b of $('armoire').children) b.classList.remove('faux');
    const g = partie.file.shift();
    if (!g) {
      partie.active = null;
      partie.passe === 0 ? passerDeMemoire() : finir();
      return;
    }
    const t = audio.currentTime;
    partie.active = { g, appel: t, libre: t + 0.18, t0: surLeTemps(delai) };
  }
  function passerDeMemoire() {
    sauve.indices = false;
    garder();
    partie.passe = 1;
    partie.serie = 0;
    feliciter('Sans les indices');
    commencerPasse();
  }
  // Garnit l’armoire : nom, puis indice (première passe) ou une pastille par gélule à ranger.
  function garnir(indices) {
    $('armoire').innerHTML = ordre
      .map((k, i) => {
        const bas = indices
          ? `<small>${niveau.indices[k]}</small>`
          : `<small class="pastilles">${'<i></i>'.repeat(niveau.gelules.filter((g) => g.tiroir === k).length)}</small>`;
        // Sur un téléphone, « potassium » devient K⁺ pour tenir sur une ligne.
        const nom = tiroirs[k].nom.replace(
          'potassium',
          '<span class="long">$&</span><span class="court">K⁺</span>',
        );
        return `<button class="tiroir" type="button" data-k="${k}"><b>${nom}</b>${bas}<kbd>${i + 1}</kbd></button>`;
      })
      .join('');
  }
  const bouton = (k) => $('armoire').querySelector(`[data-k="${k}"]`);
  function eclairer(k, classe, duree) {
    const b = bouton(k);
    b.classList.remove('juste', 'faux');
    void b.offsetWidth;
    b.classList.add(classe);
    if (duree) b.addEventListener('animationend', () => b.classList.remove(classe), { once: true });
  }
  function feliciter(texte) {
    const b = $('bravo');
    b.textContent = texte;
    b.style.left = `${tube.x}px`;
    b.className = '';
    void b.offsetWidth;
    b.className = 'vu';
  }
  function mesurer() {
    $('mRangees').textContent = partie
      ? `${partie.rangees.length} / ${partie.total}`
      : `0 / ${niveau.gelules.length}`;
    $('mSerie').textContent = partie?.serie ?? 0;
    $('mTempo').textContent = partie?.bpm ?? niveau.tempos[sauve.tempo];
  }
  const annoncer = (texte, genre = '') => {
    $('dit').textContent = texte;
    $('dit').className = genre;
  };
  // « Ramipril : IEC. La terminaison ‑pril suffit. »
  const fiche = (g) => {
    const { nom } = tiroirs[g.tiroir];
    return `${nom === 'IEC' ? nom : nom[0].toLowerCase() + nom.slice(1)}. ${g.retenir}.`;
  };
  const place = () => (audio.currentTime - partie.active.t0) / (temps() * niveau.cran); // crans parcourus
  function ranger(k) {
    if (!partie || partie.finie || enPause || partie.correction || !partie.active?.g) return;
    const { g, libre } = partie.active,
      t = audio.currentTime;
    // Un double appui sur la gélule d’avant ne range pas celle-ci.
    if (t < libre) return;
    if (k !== g.tiroir) return corriger(g, k);
    const r = bouton(k).getBoundingClientRect(),
      s = $('scene').getBoundingClientRect(),
      ecart = Math.abs((((((t - partie.debut) / temps() + 0.5) % 1) + 1) % 1) - 0.5) * temps(),
      enRythme = ecart < 0.08;
    partie.envols.push({ g, t, y: hauteur(), x: r.left + r.width / 2 - s.left });
    partie.rangees.push(g);
    partie.serie++;
    partie.points += 100 + (enRythme ? 50 : 0) + Math.min(20, partie.serie) * 10;
    if (partie.passe) {
      if (!partie.ratees.has(g.id)) {
        sauve.su[g.id] = 1;
        garder();
      }
      bouton(k).querySelector('i:not(.plein)')?.classList.add('plein');
    }
    noteDuTiroir(k);
    eclairer(k, 'juste', true);
    annoncer(`✓ ${g.id} : ${fiche(g)}`, 'oui');
    if (partie.passe && partie.serie % 10 === 0) feliciter(`Série de ${partie.serie}`);
    mesurer();
    suivante();
  }
  // Mauvais tiroir, ou gélule au fond : on montre le bon tiroir, puis elle revient un peu plus tard.
  function corriger(g, k) {
    const t = audio.currentTime;
    partie.correction = { g, k, y: hauteur(), fin: surLeTemps(2.4) };
    partie.serie = 0;
    partie.coupee = t + temps() * 4;
    partie.choc = t;
    partie.active = null;
    partie.file.splice(Math.min(partie.file.length, 4), 0, g);
    if (partie.passe) {
      partie.ratees.add(g.id);
      sauve.su[g.id] = 0;
      garder();
    }
    if (k) eclairer(k, 'faux');
    eclairer(g.tiroir, 'juste');
    sonFaux();
    annoncer(`${k ? '✗' : 'Trop tard.'} ${g.id} : ${fiche(g)}`, 'non');
    mesurer();
  }
  function finir() {
    partie.finie = true;
    const n = niveau.gelules.length,
      ratees = niveau.gelules.filter((g) => partie.ratees.has(g.id)),
      record = partie.points > sauve.record;
    sauve.record = Math.max(sauve.record, partie.points);
    let suite;
    if (ratees.length)
      suite = `${ratees.length > 1 ? 'Celles-ci ne sont pas encore sues' : 'Celle-ci n’est pas encore sue'} : range-${ratees.length > 1 ? 'les' : 'la'} du premier coup au prochain passage.`;
    else if (sauve.tempo < niveau.tempos.length - 1) {
      sauve.tempo++;
      suite = `Le tempo passe de ${partie.bpm} à ${niveau.tempos[sauve.tempo]}.`;
    } else suite = 'C’est le tempo maximal : ce niveau est terminé.';
    garder();
    musique.releasePad();
    if (!ratees.length) musique.jingle('promote', sauve.tempo);
    $('titre').textContent = ratees.length
      ? `${n - ratees.length} ${niveau.quoi[1]} sur ${n} du premier coup`
      : 'Su par cœur';
    $('texte').textContent =
      `${partie.points.toLocaleString('fr-FR')} points${record ? ', ton record' : ''}. ${suite}`;
    $('revoir').innerHTML = ratees.map((g) => `<li><b>✗ ${g.id}</b> : ${fiche(g)}</li>`).join('');
    $('carnet').innerHTML = ordre
      .map(
        (k) =>
          `<tr><th>${tiroirs[k].nom}</th><td>` +
          niveau.gelules
            .filter((g) => g.tiroir === k)
            .map((g) =>
              partie.ratees.has(g.id)
                ? `<span class="rate">✗ ${g.id}</span>`
                : `<span class="su">✓ ${g.id}</span>`,
            )
            .join('') +
          '</td></tr>',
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
    while (partie.debut + partie.pas * pas < t + 0.12) {
      const quand = partie.debut + partie.pas * pas;
      if (quand > t - 0.05) jouerPas(partie.pas, Math.max(t, quand));
      partie.pas++;
    }
    if (partie.correction) {
      if (t >= partie.correction.fin) {
        bouton(partie.correction.g.tiroir).classList.remove('juste');
        suivante();
      }
    } else if (partie.active?.attend) {
      if (t >= partie.reprise) suivante();
    } else if (place() >= partie.chute) corriger(partie.active.g);
    $('distance').value =
      partie.active?.g && !partie.finie ? 1 - Math.max(0, place()) / partie.chute : 1;
  }
  setInterval(horloge, 25);

  // ---------- Dessin : une éprouvette graduée où la formule se construit, sur le sol et le ciel de la piste ----------
  const toile = $('toile'),
    c = toile.getContext('2d');
  const teinte = theme.hue;
  const accent = `hsl(${teinte} 83% 77%)`,
    vert = '#8ff0b2',
    rouge = '#ff9b91',
    blanc = '#f2f5fb';
  const voile = (a) => `hsl(${teinte} 83% 77% / ${a})`;
  let L = 0,
    H = 0,
    fond = null,
    tube = null;
  const police = (px, gras = 700) => (c.font = `${gras} ${px}px system-ui, sans-serif`);
  const boite = (x, y, l, h, r) => {
    c.beginPath();
    c.roundRect(x - l / 2, y - h / 2, l, h, r);
  };
  // Coupe un texte en lignes qui tiennent dans « large », puis resserre pour les équilibrer.
  function lignes(texte, large) {
    const couper = (l) =>
      texte.split(' ').reduce((sortie, mot) => {
        const essai = sortie.length ? `${sortie.at(-1)} ${mot}` : mot;
        return sortie.length && c.measureText(essai).width <= l
          ? [...sortie.slice(0, -1), essai]
          : [...sortie, mot];
      }, []);
    const n = couper(large).length;
    let l = large;
    while (l > 60 && couper(l - 6).length === n) l -= 6;
    return couper(l);
  }
  function taille() {
    const r = $('scene').getBoundingClientRect(),
      d = Math.min(2, devicePixelRatio || 1);
    L = r.width;
    H = r.height;
    if (!L || !H) return;
    toile.width = Math.round(L * d);
    toile.height = Math.round(H * d);
    c.setTransform(d, 0, 0, d, 0, 0);
    mesurerTube(r);
    peindreFond(d);
    if (!partie || partie.finie) dessiner();
  }
  // Chaque gélule du niveau est mesurée une fois : l’éprouvette garde la même largeur toute la partie.
  function mesurerTube(r) {
    const m = $('mesures').getBoundingClientRect(),
      haut = Math.max(8, m.bottom - r.top + 8), // les compteurs sont masqués sur les plus petits écrans
      gauche = m.left - r.left - 10,
      large = L >= 560,
      px = large ? Math.min(30, Math.max(20, H / 11)) : 21,
      noms = niveau.gelules.every((g) => !g.id.includes(' ')),
      corps = noms ? px : large ? Math.min(20, px) : 17,
      // Entre la pastille du thème et les compteurs quand l’écran est bas et large.
      place = Math.min(L - 40, large ? gauche - 84 : 340, 380);
    police(corps);
    let l = 0,
      h = 0;
    tube = { corps, formes: new Map() };
    for (const g of niveau.gelules) {
      const textes = noms ? [g.id] : lignes(g.id, place - 52);
      l = Math.max(l, ...textes.map((t) => c.measureText(t).width + (noms ? corps * 2.2 : 52)));
      h = Math.max(h, textes.length * corps * 1.2 + corps * 0.9);
      tube.formes.set(g, textes);
    }
    l = Math.min(place, l);
    const x = large ? Math.min(L / 2, gauche - l / 2 - 14) : L / 2;
    // Sur un écran étroit, la molécule suivante attend au-dessus de l’éprouvette ; sinon, à sa gauche.
    const y0 = large ? 14 : haut + (noms ? 20 : 0);
    Object.assign(tube, {
      l,
      h,
      x,
      large,
      noms,
      haut: y0,
      bas: H - 14,
      attente: large ? x - l / 2 - 30 : 0,
    });
    // Sur un grand écran, la formule a son propre écran à droite ; sinon elle se construit dans l’éprouvette.
    const g = x + l / 2 + 34,
      e = { x: (g + L - 14) / 2, y: (haut + H * 0.8) / 2, l: L - 14 - g, h: H * 0.8 - haut };
    tube.ecran = noms && large && e.l >= 190 && e.h >= 180 ? e : null;
  }
  const hauteurA = (b) => {
    const { haut, bas, h } = tube,
      n = partie?.chute ?? 10,
      f = Math.max(0, Math.min(n, b)),
      // Un cran par temps, avec un petit élan : la chute bat la mesure.
      q = Math.floor(f) + (1 - (1 - Math.min(1, (f % 1) * 1.9)) ** 3);
    return haut + h / 2 + 6 + ((bas - haut - h - 12) * Math.min(n, f >= n ? n : q)) / n;
  };
  const hauteur = () => (partie.active?.g ? hauteurA(place()) : tube.haut);
  // Décor : ciel, horizon et rails de la piste, avec les flacons de l’officine. Peint une fois par taille d’écran.
  function peindreFond(d) {
    fond = document.createElement('canvas');
    fond.width = Math.ceil(L * d);
    fond.height = Math.ceil(H * d);
    const p = fond.getContext('2d'),
      u = H / 220,
      rail = 177 * u;
    p.scale(d, d);
    const ciel = p.createLinearGradient(0, 0, 0, H);
    ciel.addColorStop(0, `hsl(${teinte} 53% 19%)`);
    ciel.addColorStop(1, `hsl(${teinte} 40% 7%)`);
    p.fillStyle = ciel;
    p.fillRect(0, 0, L, H);
    const terre = p.createLinearGradient(0, rail, 0, H);
    terre.addColorStop(0, `hsl(${teinte} 52% 21%)`);
    terre.addColorStop(1, '#080d1a');
    p.fillStyle = terre;
    p.fillRect(0, rail, L, H - rail);
    p.lineJoin = 'round';
    p.lineWidth = 1.2;
    p.strokeStyle = voile(0.18);
    p.beginPath();
    for (let x = -40 * u; x < L + 40 * u; x += 40 * u) {
      p.moveTo(x, H);
      p.lineTo(x + 41 * u, rail);
    }
    p.stroke();
    const formes = [
      [34, 46, 'M4 46V16q0-6 6-6V4h14v6q6 0 6 6v30ZM4 24h26M4 38h26M8 0h18v5H8Z'], // bocal
      [24, 60, 'M3 60V26q0-7 6-9V6h6v11q6 2 6 9v34ZM3 34h18M3 50h18M7 0h10v7H7Z'], // flacon
      [42, 34, 'M3 6h36q-1 28-14 28h-8Q4 34 3 6ZM0 0h42v7H0ZM30-14 22 14'], // mortier
      [30, 40, 'M0 40V6h30v34ZM0 14h30M11 27h8m-4-4v8'], // boîte
      [30, 38, 'M10 0h10v14l10 20q1 4-4 4H4q-5 0-4-4l10-20ZM6 26h18'], // fiole
    ];
    let x = 14 * u;
    for (let i = 0; x < L; i++) {
      const [l, h, dessin] = formes[(i * 3) % formes.length],
        chemin = new Path2D(dessin);
      p.save();
      p.translate(x, rail - h * u);
      p.scale(u, u);
      p.fillStyle = `hsl(${teinte} 37% 16%)`;
      p.fill(chemin);
      p.strokeStyle = `hsl(${teinte} 46% 36%)`;
      p.stroke(chemin);
      p.restore();
      x += (l + 18) * u;
    }
    p.strokeStyle = voile(0.7);
    p.lineWidth = 1.8;
    p.beginPath();
    p.moveTo(0, rail);
    p.lineTo(L, rail);
    p.moveTo(0, 212 * u);
    p.lineTo(L, 212 * u);
    p.stroke();
  }
  // Le tracé d’ECG traverse la scène : un QRS par temps fort passe derrière l’éprouvette.
  const onde = (p) => {
    const bosse = (centre, large, haut) => haut * Math.exp(-(((p - centre) / large) ** 2));
    return (
      bosse(0.3, 0.035, 0.16) +
      bosse(0.462, 0.012, -0.16) +
      bosse(0.5, 0.016, 1) +
      bosse(0.54, 0.014, -0.3) +
      bosse(0.72, 0.05, 0.26)
    );
  };
  function ecg(battue, bat) {
    const y = H * 0.4,
      haut = H * 0.2,
      periode = Math.max(190, H * 0.8);
    c.beginPath();
    for (let x = 0; x <= L; x += 2) {
      const p = (((x - tube.x) / periode + battue / 2 + 0.5) % 1) + 1;
      c.lineTo(x, y - haut * onde(p % 1));
    }
    c.lineJoin = 'round';
    c.strokeStyle = voile(0.14 + bat * 0.14);
    c.lineWidth = 7;
    c.stroke();
    c.strokeStyle = voile(0.6);
    c.lineWidth = 1.8;
    c.stroke();
  }
  // Formule développée (formules.js), au fond de l’éprouvette ; « part » : fraction déjà tracée.
  function formule(g, part, { couleur = accent, alpha = 1 } = {}) {
    const f = formules[g.id];
    if (!f || alpha <= 0) return;
    const { x, y, l, h } = tube.ecran ?? {
        x: tube.x,
        y: (tube.haut + tube.bas) / 2,
        l: tube.l,
        h: tube.bas - tube.haut,
      },
      s = Math.min(34, l / (f.l + 1.9), h / (f.h + 1.6)), // une marge pour les atomes du bord
      n = Math.ceil(f.t.length * part);
    c.save();
    c.translate(x, y);
    c.globalAlpha = alpha;
    c.strokeStyle = c.fillStyle = couleur;
    c.lineWidth = Math.max(1.3, s * 0.075);
    c.lineCap = 'round';
    c.beginPath();
    for (const [a, b, d, e] of f.t.slice(0, n)) {
      c.moveTo(a * s, b * s);
      c.lineTo(d * s, e * s);
    }
    c.stroke();
    if (couleur === accent) c.fillStyle = blanc;
    police(s * 0.5, 600);
    c.textBaseline = 'middle';
    for (const [a, b, symbole, hydrogenes, cote, rang] of f.a) {
      if (rang >= n) continue;
      c.textAlign = 'center';
      c.fillText(symbole, a * s, b * s);
      if (!hydrogenes) continue;
      const bord = (c.measureText(symbole).width / 2) * [1, -1, 0, 0][cote];
      c.textAlign = ['left', 'right', 'center', 'center'][cote];
      c.fillText(hydrogenes, a * s + bord, b * s + [0, 0, -0.44, 0.44][cote] * s);
    }
    c.restore();
  }
  function eprouvette(bat, drop) {
    const { x, l, haut, bas, h } = tube,
      g = x - l / 2 - 10,
      d = x + l / 2 + 10,
      n = partie?.chute ?? 10;
    c.fillStyle = 'rgba(9,13,28,.86)';
    c.beginPath();
    c.roundRect(g, haut - 4, d - g, bas - haut + 4, [6, 6, 18, 18]);
    c.fill();
    c.strokeStyle = accent;
    c.lineWidth = 2;
    c.stroke();
    if (bat || drop) {
      c.globalAlpha = 0.12 + bat * 0.16 + drop * 0.4;
      c.lineWidth = 9;
      c.stroke();
      c.globalAlpha = 1;
    }
    // Rebord évasé et socle.
    c.lineWidth = 2;
    c.beginPath();
    c.moveTo(g - 9, haut - 9);
    c.quadraticCurveTo(g, haut - 6, g, haut + 8);
    c.moveTo(d + 9, haut - 9);
    c.quadraticCurveTo(d, haut - 6, d, haut + 8);
    c.moveTo(g + 22, bas + 7);
    c.lineTo(d - 22, bas + 7);
    c.stroke();
    // Un cran par temps ; ceux déjà passés s’éteignent.
    const passes = partie?.active?.g ? place() : 0;
    for (let k = 1; k <= n; k++) {
      const y = haut + h + 6 + ((bas - haut - h - 12) * k) / n;
      c.strokeStyle = voile(k > passes ? 0.75 : 0.22);
      c.lineWidth = k % 4 ? 1.2 : 2;
      c.beginPath();
      c.moveTo(d, y);
      c.lineTo(d - (k % 4 ? 8 : 15), y);
      c.stroke();
    }
  }
  function gelule(g, x, y, { etat = '', e = 1, alpha = 1, terminaison = false } = {}) {
    const textes = tube.formes.get(g),
      { corps } = tube,
      nom = textes.length === 1 && !g.id.includes(' ');
    police(corps);
    const signe = etat === 'juste' ? '✓ ' : etat === 'faux' ? '✗ ' : '',
      l = nom ? c.measureText(signe + g.id).width + corps * 1.7 : tube.l - 6,
      h = nom ? corps * 2.1 : textes.length * corps * 1.2 + corps * 0.9,
      couleur = etat === 'juste' ? vert : etat === 'faux' ? rouge : accent;
    c.save();
    c.translate(x, y);
    c.scale(e, e);
    c.globalAlpha = alpha;
    const r = Math.min(h / 2, 28);
    boite(0, 0, l, h, r);
    c.fillStyle = etat === 'juste' ? '#173a2a' : etat === 'faux' ? '#5a141c' : '#131b30';
    c.fill();
    if (!etat) {
      // La moitié gauche est plus claire, comme une gélule à deux couleurs.
      c.save();
      c.clip();
      c.fillStyle = `hsl(${teinte} 52% 38%)`;
      c.fillRect(-l / 2, -h / 2, l / 2, h);
      c.restore();
    }
    c.strokeStyle = couleur;
    c.lineWidth = 2.2;
    c.stroke();
    c.textBaseline = 'middle';
    c.fillStyle = etat ? couleur : blanc;
    if (nom) {
      c.textAlign = 'left';
      let gauche = -c.measureText(signe + g.id).width / 2;
      c.fillText(signe + g.debut, gauche, 1);
      gauche += c.measureText(signe + g.debut).width;
      if (g.fin) {
        if (terminaison) c.fillStyle = '#ffe1a1';
        c.fillText(g.fin, gauche, 1);
      }
      if (terminaison) {
        // Terminaison soulignée ; le nom entier quand il n’y en a pas.
        const a = g.fin ? gauche : -c.measureText(g.id).width / 2;
        c.fillStyle = '#ffe1a1';
        c.fillRect(a, corps * 0.62, c.measureText(g.fin || g.id).width, 2);
      }
    } else {
      c.textAlign = 'center';
      textes.forEach((t, i) =>
        c.fillText((i ? '' : signe) + t, 0, (i - (textes.length - 1) / 2) * corps * 1.2 + 1),
      );
    }
    c.restore();
  }
  function enAttente(g) {
    if (!g) return;
    const { large, attente, x, haut } = tube;
    if (large) {
      // À gauche de l’éprouvette, si la place le permet.
      police(tube.corps);
      const l = g.id.includes(' ') ? tube.l : c.measureText(g.id).width + tube.corps * 1.7,
        e = Math.min(0.62, (attente - 16) / l);
      if (e < 0.42) return;
      gelule(g, attente - (l * e) / 2 - 6, H * 0.6, { e, alpha: 0.6 });
    } else if (tube.noms) gelule(g, x, haut - 15, { e: 0.58, alpha: 0.6 });
  }
  function dessiner() {
    if (!L || !H || !fond) return;
    const enJeu = partie && !partie.finie,
      t = enJeu ? audio.currentTime : 0,
      battue = enJeu ? Math.max(0, t - partie.debut) / temps() : 0,
      bat = calme || !enJeu ? 0 : Math.max(0, 1 - (battue % 1) * 2.6),
      dernier = enJeu ? partie.drops.findLast((d) => d <= t) : undefined,
      drop = dernier === undefined || calme ? 0 : Math.max(0, 1 - (t - dernier) / 1.2);
    c.drawImage(fond, 0, 0, L, H);
    c.save();
    if (enJeu && !calme && t < partie.choc + 0.3) c.translate(Math.sin(t * 90) * 5, 0);
    ecg(calme ? 0 : battue, bat);
    eprouvette(bat, drop);
    if (tube.ecran) {
      const { x, y, l, h } = tube.ecran;
      boite(x, y, l, h, 12);
      c.fillStyle = 'rgba(9,13,28,.86)';
      c.fill();
      c.strokeStyle = voile(0.45);
      c.lineWidth = 1.4;
      c.stroke();
    }
    if (!enJeu) {
      c.restore();
      return;
    }
    const montre = partie.passe === 0 && niveau === niveaux[0];
    if (!partie.correction || tube.large) enAttente(partie.file[0]);
    const a = partie.active;
    // La formule de la gélule rangée s’efface en vert ; la suivante se construit en quatre temps.
    const rangee = partie.envols.at(-1);
    if (rangee) formule(rangee.g, 1, { couleur: vert, alpha: 1 - (t - rangee.t) / 0.3 });
    if (a?.g) {
      const q = calme ? 1 : Math.min(1, (t - a.appel) / (temps() * 4));
      formule(a.g, q, { alpha: 0.9 });
    } else if (partie.correction)
      formule(partie.correction.g, 1, { alpha: tube.ecran ? 0.9 : 0.3 });
    if (a?.g) {
      // Arrivée en haut de l’éprouvette, puis un cran par temps.
      const q = Math.min(1, (t - a.appel) / 0.16);
      gelule(a.g, tube.x, hauteurA(place()) - (1 - q) * 18, { alpha: q, terminaison: montre });
    }
    if (partie.correction) {
      const { g } = partie.correction,
        nom = tiroirs[g.tiroir].nom,
        px = Math.min(18, tube.corps),
        y = Math.min(partie.correction.y, tube.bas - tube.h / 2 - px * 2.6);
      gelule(g, tube.x, Math.max(y, tube.haut + tube.h / 2 + 4), {
        etat: 'faux',
        terminaison: false,
      });
      police(px, 750);
      const l = c.measureText(`✓ ${nom}`).width + 26,
        yn = Math.max(y, tube.haut + tube.h / 2 + 4) + tube.h / 2 + px * 1.35;
      boite(tube.x, yn, l, px * 1.9, 9);
      c.fillStyle = '#173a2a';
      c.fill();
      c.strokeStyle = vert;
      c.lineWidth = 1.6;
      c.stroke();
      c.fillStyle = vert;
      c.textAlign = 'center';
      c.textBaseline = 'middle';
      c.fillText(`✓ ${nom}`, tube.x, yn + 1);
    }
    c.restore();
    // Bien rangée : elle file vers son tiroir, avec quelques éclats.
    for (const v of partie.envols) {
      const q = (t - v.t) / 0.34;
      if (q > 1.6) continue;
      const k = Math.min(1, q) ** 2,
        x = tube.x + (v.x - tube.x) * k,
        y = v.y + (H + 40 - v.y) * k;
      if (q <= 1) gelule(v.g, x, y, { etat: 'juste', e: 1 - 0.45 * k });
      if (calme) continue;
      c.strokeStyle = '#ffdf95';
      c.lineWidth = 3;
      c.lineCap = 'round';
      c.globalAlpha = Math.max(0, 0.9 * (1 - q / 1.6));
      c.beginPath();
      for (let i = 0; i < 10; i++) {
        const angle = (i * Math.PI) / 5 + 0.2,
          d = 34 + q * 46;
        c.moveTo(tube.x + Math.cos(angle) * d * 1.7, v.y + Math.sin(angle) * d);
        c.lineTo(tube.x + Math.cos(angle) * (d + 9) * 1.7, v.y + Math.sin(angle) * (d + 9));
      }
      c.stroke();
      c.globalAlpha = 1;
    }
    partie.envols = partie.envols.filter((v) => t - v.t < 0.6);
  }
  new ResizeObserver(taille).observe($('scene'));
  // L’image n’est redessinée en continu que pendant la partie.
  (function image() {
    requestAnimationFrame(image);
    if (partie && !partie.finie && !enPause) dessiner();
  })();

  // ---------- Commandes ----------
  $('armoire').addEventListener('pointerdown', (e) => {
    const b = e.target.closest('.tiroir');
    if (!b) return;
    e.preventDefault();
    ranger(b.dataset.k);
  });
  $('armoire').addEventListener('click', (e) => {
    const b = e.target.closest('.tiroir');
    if (b && e.detail === 0) ranger(b.dataset.k);
  });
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
  // Un appui parti pour la dernière gélule ne doit pas relancer la partie.
  $('encore').onclick = () => performance.now() - finA > 600 && lancer();
  $('sans').onclick = () => {
    sauve.indices = false;
    lancer();
  };
  $('raz').onclick = () => {
    sauve.indices = true;
    lancer();
  };
  // L’écran de pause est commun à tous les jeux (src/pause.js).
  const montrerPause = createPauseScreen($('scene'), {
    resume: () => pauser(false),
    quit: quitter,
  });
  function pauser(oui) {
    if (!partie || partie.finie || oui === enPause) return;
    enPause = oui;
    montrerPause(oui);
    holdClock(audio, oui);
  }
  $('pause').onclick = () => pauser(true);
  function quitter() {
    partie = null;
    enPause = false;
    montrerPause(false);
    musique.releasePad();
    $('pause').disabled = true;
    $('distance').value = 1;
    accueillir();
    $('accueil').hidden = false;
  }
  $('son').onclick = () => {
    muet = !muet;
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
    if (enPause) return;
    // La position de la touche compte autant que son caractère (AZERTY sans Maj).
    const n = /^[1-8]$/.test(e.key) ? e.key : /^(?:Digit|Numpad)([1-8])$/.exec(e.code)?.[1];
    if (n) {
      e.preventDefault();
      ranger(ordre[n - 1]);
    }
  });
  function accueillir() {
    const n = sues(niveau, sauve),
      total = niveau.gelules.length;
    garnir(true);
    annoncer('Un tiroir par classe.');
    mesurer();
    $('famille').textContent = theme.label;
    $('nomNiveau').textContent = `Le tri · ${niveau.titre}`;
    $('niveaux').innerHTML = niveaux
      .map(
        (v, i) =>
          `<button type="button" data-n="${i}" aria-pressed="${v === niveau}">${v.nom}<small>${sues(v, lire(v))} / ${v.gelules.length} sues</small></button>`,
      )
      .join('');
    $('reprise').textContent = sauve.indices
      ? niveau.depart
      : n === total
        ? `Tout est su sans indice. Tempo actuel : ${niveau.tempos[sauve.tempo]} bpm.`
        : `Tu ranges déjà ${n} ${niveau.quoi[n > 1 ? 1 : 0]} sur ${total} du premier coup.`;
    $('sans').hidden = !sauve.indices;
    taille();
  }
  accueillir();
}
