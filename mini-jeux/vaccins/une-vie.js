'use strict';

{
  const $ = (id) => document.getElementById(id);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Les niveaux ----------
  // Calendrier des vaccinations 2026. « x » place la porte sur la règle des âges ; « tolere » : ni juste ni faux.
  const niveaux = [
    {
      cle: 'edn-sprint-mini-vaccins-une-vie',
      nom: 'Nourrisson',
      titre: 'Le nourrisson',
      unite: 'Doses',
      compte: 'doses',
      entete: 'Mois',
      debut: 0,
      fin: 19.5,
      graduation: 1,
      energies: [0, 1, 1, 2, 3, 3, 4],
      drop: 5,
      // Enfant né depuis 2023. Rotavirus : schéma en deux doses.
      vaccins: {
        hexa: { nom: 'Hexavalent', h: 190, mal: 'la coqueluche', dit: '2, 4 et 11 mois' },
        pneumo: { nom: 'Pneumocoque', h: 330, mal: 'le pneumocoque', dit: '2, 4 et 11 mois' },
        rota: { nom: 'Rotavirus', h: 28, mal: 'la gastro-entérite', dit: '2 et 3 mois' },
        menb: { nom: 'Méningo B', h: 268, mal: 'la méningite B', dit: '3, 5 et 12 mois' },
        acwy: { nom: 'Méningo ACWY', h: 225, mal: 'la méningite ACWY', dit: '6 et 12 mois' },
        ror: { nom: 'ROR', h: 52, mal: 'la rougeole', dit: '12 mois, puis 16 à 18 mois' },
        hpv: { nom: 'HPV', h: 300, leurre: true, dit: 'entre 11 et 14 ans' },
        varicelle: {
          nom: 'Varicelle',
          h: 160,
          leurre: true,
          dit: 'pas de vaccination systématique du nourrisson',
        },
      },
      portes: [
        { x: 2, age: '2 mois', bons: ['hexa', 'pneumo', 'rota'] },
        { x: 3, age: '3 mois', bons: ['menb', 'rota'] },
        {
          x: 4,
          age: '4 mois',
          bons: ['hexa', 'pneumo'],
          tolere: { rota: 'Rotavirus à 4 mois : seulement avec le vaccin en trois doses' },
        },
        { x: 5, age: '5 mois', bons: ['menb'] },
        { x: 6, age: '6 mois', bons: ['acwy'] },
        { x: 11, age: '11 mois', bons: ['hexa', 'pneumo'] },
        { x: 12, age: '12 mois', bons: ['ror', 'menb', 'acwy'] },
        { x: 17, age: '16-18 mois', bons: ['ror'] },
      ],
    },
    {
      cle: 'edn-sprint-mini-vaccins-une-vie-2',
      nom: '6 ans et plus',
      titre: 'De 6 ans au grand âge',
      unite: 'Vaccins',
      compte: 'vaccins',
      entete: 'Ans',
      debut: 4,
      fin: 90,
      graduation: 5,
      energies: [0, 1, 2, 3, 3, 3, 3, 4, 4],
      drop: 6,
      // Personne sans facteur de risque, à jour de ses vaccins.
      vaccins: {
        dtcap: {
          nom: 'dTcaP',
          h: 190,
          mal: 'le tétanos',
          dit: '6 ans, 11 à 13 ans, 25, 45 et 65 ans, puis tous les 10 ans',
        },
        hpv: {
          nom: 'HPV',
          h: 300,
          mal: 'le papillomavirus',
          dit: '11 à 14 ans, rattrapage jusqu’à 26 ans',
        },
        acwy: {
          nom: 'Méningo ACWY',
          h: 225,
          mal: 'la méningite ACWY',
          dit: '11 à 14 ans, rattrapage jusqu’à 24 ans',
        },
        pneumo: {
          nom: 'Pneumocoque',
          h: 330,
          mal: 'le pneumocoque',
          dit: 'une seule dose, à partir de 65 ans',
        },
        zona: {
          nom: 'Zona',
          h: 268,
          mal: 'le zona',
          dit: 'deux doses, une seule fois, à partir de 65 ans',
        },
        grippe: {
          nom: 'Grippe',
          h: 35,
          mal: 'la grippe',
          dit: 'chaque automne à partir de 65 ans',
        },
        covid: {
          nom: 'Covid-19',
          h: 160,
          mal: 'le Covid-19',
          dit: 'chaque automne dès 65 ans, et au printemps dès 80 ans',
        },
        vrs: {
          nom: 'VRS',
          h: 52,
          mal: 'la bronchite à VRS',
          dit: 'une dose dès 75 ans, ou dès 65 ans si maladie cardiaque ou respiratoire',
        },
        hepb: {
          nom: 'Hépatite B',
          h: 120,
          leurre: true,
          dit: 'nourrisson, rattrapage jusqu’à 15 ans',
        },
      },
      portes: [
        {
          x: 6,
          age: '6 ans',
          bons: ['dtcap'],
          tolere: {
            grippe: 'Grippe : peut être proposée de 2 à 17 ans',
            hepb: 'Hépatite B : seulement en rattrapage, jusqu’à 15 ans',
          },
        },
        {
          x: 12.5,
          age: '11-14 ans',
          bons: ['dtcap', 'hpv', 'acwy'],
          tolere: {
            grippe: 'Grippe : peut être proposée de 2 à 17 ans',
            hepb: 'Hépatite B : seulement en rattrapage, jusqu’à 15 ans',
          },
        },
        {
          x: 25,
          age: '25 ans',
          bons: ['dtcap'],
          tolere: { hpv: 'HPV à 25 ans : seulement en rattrapage, jusqu’à 26 ans' },
        },
        { x: 35, age: '35 ans', bons: [] },
        { x: 45, age: '45 ans', bons: ['dtcap'] },
        {
          x: 65,
          age: '65 ans',
          saison: 'automne',
          bons: ['dtcap', 'pneumo', 'zona', 'grippe', 'covid'],
        },
        { x: 75, age: '75 ans', saison: 'automne', bons: ['dtcap', 'vrs', 'grippe', 'covid'] },
        { x: 80, age: '80 ans', saison: 'printemps', bons: ['covid'] },
        { x: 85, age: '85 ans', saison: 'automne', bons: ['dtcap', 'grippe', 'covid'] },
      ],
    },
  ];
  for (const n of niveaux)
    for (const v of Object.values(n.vaccins)) {
      v.c = `hsl(${v.h} 83% 74%)`;
      v.fond = `hsl(${v.h} 37% 17%)`;
    }
  const tempos = [128, 142, 156, 172];
  const nomPorte = (p) => (p.saison ? `${p.age}, ${p.saison}` : p.age);
  const mesuresPour = (p) => (p && p.bons.length > 3 ? 4 : 3);

  // ---------- Progression par niveau : une aide par porte (0 : vaccins montrés, 1 : nombre montré, 2 : rien) ----------
  const lire = (n) => {
    const zeros = () => n.portes.map(() => 0),
      vide = { aide: zeros(), passe: zeros(), rates: zeros(), tempo: 0, record: 0, parfait: 0 };
    try {
      const lu = JSON.parse(localStorage.getItem(n.cle));
      if (lu?.aide?.length === n.portes.length) return { ...vide, ...lu };
    } catch {}
    return vide;
  };
  let niveau, vaccins, portes, calendrier, doses, total, sauve;
  function choisir(n) {
    niveau = n;
    ({ vaccins, portes } = n);
    calendrier = Object.keys(vaccins).filter((v) => !vaccins[v].leurre);
    doses = Object.fromEntries(
      calendrier.map((v) => [v, portes.filter((p) => p.bons.includes(v)).length]),
    );
    total = Object.values(doses).reduce((a, b) => a + b);
    sauve = lire(n);
  }
  choisir(niveaux[0]);
  function garder() {
    try {
      localStorage.setItem(niveau.cle, JSON.stringify(sauve));
    } catch {}
    noterBilan(
      'une-vie',
      niveaux.map((n) => [n.nom, sues(lire(n)), n.portes.length]),
    );
  }
  // Aide coupée (interrupteur commun, navigation.js) : rien, sauf aux portes ratées deux fois de suite.
  const cranDe = (i) => (aideActive || sauve.rates[i] > 1 ? sauve.aide[i] : 2);
  const sus = () => portes.filter((_, i) => cranDe(i) === 2).length;
  // Une porte est sue quand elle a été passée juste et que l’aide a disparu.
  const sues = (s) => s.aide.filter((a, i) => a === 2 && s.passe[i]).length;

  // ---------- Musique : le moteur du jeu principal (musique.js) avec un morceau écrit pour ce mini-jeu ----------
  // La berceuse est d’abord jouée seule aux cloches ; chaque vaccin commencé ajoute une couche,
  // et la même mélodie revient au synthé quand quatre vaccins protègent l’enfant.
  const berceuse = {
    id: 'une-vie',
    label: 'Une vie',
    style: 'Berceuse électro',
    key: 46,
    scale: [0, 2, 4, 5, 7, 9, 11],
    chords: [
      [0, 4, 3, 3],
      [5, 4, 3, 4],
    ],
    kick: 'x... x... x... x...',
    snare: '.... x... .... x...',
    hat: 'x.x. x.xx x.x. x.xx',
    bass: { synth: 'pluck', pattern: '0..0 ..0. 0..0 ..4.' },
    arp: 'bell',
    lead: 'supersaw',
    stabs: true,
    melodies: [
      '4-..2-.. 4-..7-.. 6-4-2-.. 4-------',
      '7-..6-.. 4-..2-.. 0-2-4-.. 2-------',
      '4-4-7-.. 9-7-6-.. 4-6-7-.. 4-------',
    ],
    bright: 6200,
  };
  // Deuxième niveau : le même thème a grandi, plus grave, en synthwave.
  niveaux[0].morceau = berceuse;
  niveaux[1].morceau = {
    ...berceuse,
    id: 'une-vie-2',
    style: 'Synthwave',
    key: 41,
    chords: [
      [5, 3, 0, 4],
      [3, 4, 5, 0],
    ],
    hat: '..x. ..x. ..x. ..xx',
    bass: { synth: 'saw', pattern: '0.00 0.00 0.00 0.40' },
    arp: 'pluck',
    lead: 'supersaw',
    stabs: false,
    melodies: [
      '4-..2-.. 4-..7-.. 6-4-2-.. 4-------',
      '7---9-7- 6---4--- 2-4-6-7- 4-------',
      '7-..6-.. 4-..2-.. 0-2-4-.. 2-------',
    ],
    bright: 5800,
  };
  // Motifs d’arpège du thème « Prévention ».
  const theme = { motif: [2, 3, 1, 2, 0, 1, 2, 3], drive: [2, 3, 2, 1, 0, 3, 1, 2] };
  let audio,
    musique,
    voileSon,
    muet = sonCoupe();
  function ouvrirSon() {
    if (audio) return;
    audio = new (window.AudioContext || window.webkitAudioContext)();
    musique = new SprintMusic(audio);
    musique.bus.gain.value = muet ? 0 : 0.62;
    // Filtre refermé un instant quand une protection manque.
    voileSon = audio.createBiquadFilter();
    voileSon.frequency.value = 18000;
    musique.pump.disconnect();
    musique.pump.connect(voileSon).connect(musique.bus);
  }
  function jouerPas(pas, t) {
    const pasDuree = 15 / partie.bpm,
      energie = t < partie.coupee ? 0 : niveau.energies[partie.couche];
    // Assez de vaccins actifs : une mesure de montée, puis le drop.
    const e = musique.pulse(
      pas,
      pasDuree,
      energie,
      theme,
      niveau.morceau,
      partie.couche >= niveau.drop ? 4 : 1,
      t,
    );
    if (e.drop) partie.drops.push(t);
    if (e.phase === 'intro' || e.phase === 'groove') {
      const chant = prepareBank(niveau.morceau).melodies,
        mesure = Math.floor(pas / 16),
        p = pas % 16;
      const motif = chant[Math.floor(mesure / 4) % chant.length][0],
        i = (mesure % 2) * 16 + p;
      if (isNote(motif[i])) {
        const degre =
          niveau.morceau.chords[Math.floor(mesure / 8) % 2][mesure % 4] + stepDegree(motif[i]);
        musique.synth(
          'bell',
          scaleNote(niveau.morceau, degre) + 24,
          t,
          pasDuree * 4,
          0.05,
          'lead',
          5000,
          true,
        );
      }
    }
  }
  function sonBreche() {
    const t = audio.currentTime;
    musique.sfx('wrong');
    musique.dropBar = musique.buildBar = null;
    musique.tier = 0;
    voileSon.frequency.cancelScheduledValues(t);
    voileSon.frequency.setValueAtTime(450, t);
    voileSon.frequency.exponentialRampToValueAtTime(18000, t + 480 / partie.bpm);
  }

  // ---------- Partie ----------
  let partie = null,
    finA = 0;
  const mesureDe = () => 240 / partie.bpm;
  const melange = (l) =>
    l
      .map((v) => [Math.random(), v])
      .sort((a, b) => a[0] - b[0])
      .map((x) => x[1]);
  async function lancer() {
    ouvrirSon();
    await holdClock(audio, false);
    const su = sus() === portes.length;
    const bpm = tempos[sauve.tempo];
    // Sans aide, l’ordre des flacons change et deux intrus s’ajoutent : la place ne donne plus la réponse.
    const main = su ? melange(Object.keys(vaccins)) : calendrier;
    partie = {
      bpm,
      main,
      su,
      debut: audio.currentTime + 0.12,
      pas: 0,
      porte: 0,
      cible: 0,
      fermeture: -9,
      couche: 0,
      coupee: 0,
      recues: Object.fromEntries(calendrier.map((v) => [v, 0])),
      breches: {},
      drops: [],
      journal: portes.map(() => ({ mis: [], trop: [], neutre: [], manque: [], juge: false })),
      vols: [],
      germes: [],
      eclats: [],
      choc: -9,
      points: 0,
      serie: 0,
      finie: false,
    };
    partie.segment = { t0: partie.debut, p0: 0, fin: partie.debut + mesureDe() * 4 };
    musique.resetArrangement();
    for (const e of ['accueil', 'bilan']) $(e).hidden = true;
    $('pause').disabled = false;
    poserFlacons(main);
    taille();
    annoncer(`La première porte arrive : ${nomPorte(portes[0])}.`);
    preparerPorte();
  }
  const fiole =
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path class="plein" d="M6.5 14h11v7h-11z"/><path d="M8 3h8v3.5H8zM9 6.5v2L6 12v9.5h12V12l-3-3.5v-2"/></svg>';
  function poserFlacons(liste) {
    $('main').className = 'choix-grille' + (liste.length > 6 ? ' huit' : '');
    $('main').style.setProperty('--m', liste.length > 6 ? Math.ceil(liste.length / 2) : 3);
    $('main').style.setProperty('--n', liste.length);
    $('main').innerHTML = liste
      .map(
        (v, i) =>
          `<button class="flacon" type="button" data-v="${v}" style="--c:${vaccins[v].c}">${fiole}<span>${vaccins[v].nom.replace(/^(Pneumo|Hexa)/, '$1&shy;')}</span><kbd>${i + 1}</kbd></button>`,
      )
      .join('');
  }
  function feliciter(texte) {
    const b = $('bravo');
    b.textContent = texte;
    b.className = '';
    void b.offsetWidth;
    b.className = 'vu';
  }
  function mesurer() {
    $('mPorte').textContent =
      `${Math.min(portes.length, (partie?.cible ?? 0) + 1)} / ${portes.length}`;
    $('mDoses').textContent =
      `${partie ? partie.journal.reduce((n, j) => n + j.mis.length, 0) : 0} / ${total}`;
    $('mSerie').textContent = partie?.serie ?? 0;
    $('uDoses').textContent = niveau.unite;
    $('mTempo').textContent = partie?.bpm ?? tempos[sauve.tempo];
  }
  const annoncer = (texte, genre = '') => {
    $('dit').textContent = texte;
    $('dit').className = genre;
  };
  // Les bons vaccins de la porte, allumés tant qu’ils sont à trouver avec l’aide.
  function eclairer() {
    const { cible } = partie;
    for (const b of $('main').children)
      b.classList.toggle(
        'aide',
        Boolean(portes[cible]?.bons.includes(b.dataset.v)) &&
          cranDe(cible) === 0 &&
          !b.classList.contains('parti'),
      );
  }
  function preparerPorte() {
    const porte = portes[partie.cible];
    mesurer();
    for (const b of $('main').children) {
      b.classList.remove('parti', 'rate', 'neutre');
      b.disabled = !porte;
    }
    eclairer();
    $('passer').disabled = !porte || partie.cible !== partie.porte;
  }
  function progres(t) {
    const s = partie.segment;
    return Math.min(1, s.p0 + ((1 - s.p0) * Math.max(0, t - s.t0)) / Math.max(0.01, s.fin - s.t0));
  }
  const marge = 0.35; // secondes de tolérance autour d’une porte qui se ferme seule
  function lancerFlacon(v) {
    if (!partie || partie.finie || enPause) return;
    const t = audio.currentTime;
    // Juste avant la fermeture, un vaccin de la porte suivante est compté pour elle.
    if (
      partie.cible === partie.porte &&
      partie.segment.fin - t < marge &&
      !portes[partie.cible]?.bons.includes(v) &&
      portes[partie.cible + 1]?.bons.includes(v)
    )
      juger();
    const i = partie.cible,
      porte = portes[i],
      j = partie.journal[i];
    const bouton = $('main').querySelector(`[data-v="${v}"]`);
    if (!porte || !bouton || j.mis.includes(v) || j.neutre.includes(v) || j.trop.includes(v))
      return;
    if (porte.bons.includes(v)) {
      bouton.classList.add('parti');
      bouton.classList.remove('aide');
      const r = bouton.getBoundingClientRect(),
        s = $('scene').getBoundingClientRect();
      partie.vols.push({
        v,
        porte: i,
        rang: j.mis.length,
        t,
        x: r.left + r.width / 2 - s.left,
        y: s.height,
      });
      j.mis.push(v);
      partie.choc = -9; // une bonne réponse ne doit pas coïncider avec la grimace de la porte d’avant
      const temps = 60 / partie.bpm,
        ecart = Math.abs((((((t - partie.debut) / temps + 0.5) % 1) + 1) % 1) - 0.5) * temps;
      const enRythme = ecart < 0.09;
      partie.points += 100 + (enRythme ? 50 : 0) + partie.serie * 10;
      musique.sfx('right', j.mis.length - 1, porte.bons.length);
      mesurer();
      annoncer(`✓ ${vaccins[v].nom}` + (enRythme ? ' · en rythme !' : ''));
    } else if (porte.tolere?.[v]) {
      bouton.classList.add('neutre');
      j.neutre.push(v);
      musique.sfx('select', j.neutre.length);
      annoncer(`${porte.tolere[v]}. Ne compte pas.`, 'moyen');
    } else if (t - partie.fermeture < marge && partie.journal[i - 1].manque.includes(v)) {
      // Parti une fraction de seconde trop tard : pas une erreur sur cette porte.
      annoncer(`${vaccins[v].nom} : trop tard pour ${nomPorte(portes[i - 1])}.`, 'moyen');
    } else {
      j.trop.push(v);
      bouton.classList.remove('rate');
      void bouton.offsetWidth;
      bouton.classList.add('rate');
      musique.sfx('wrong');
      annoncer(`✗ Pas à ${nomPorte(porte)}. ${vaccins[v].nom} : ${vaccins[v].dit}.`, 'non');
    }
  }
  const liste = (l) =>
    l
      .map((v) => vaccins[v].nom)
      .join(', ')
      .replace(/, ([^,]*)$/, ' et $1');
  // Le jugement tombe dès que la porte est passée ; les réponses suivantes vont à la porte d’après.
  function juger() {
    const i = partie.cible,
      porte = portes[i],
      j = partie.journal[i],
      suite = portes[i + 1];
    j.juge = true;
    j.manque = porte.bons.filter((v) => !j.mis.includes(v));
    const juste = !j.manque.length && !j.trop.length;
    // L’aide recule d’un cran après une réussite, revient d’un cran après une erreur.
    sauve.aide[i] = juste ? Math.min(2, cranDe(i) + 1) : Math.max(0, sauve.aide[i] - 1);
    sauve.rates[i] = juste ? 0 : sauve.rates[i] + 1;
    sauve.passe[i] = juste ? 1 : 0;
    garder();
    partie.cible++;
    preparerPorte();
    if (j.manque.length) annoncer(`${nomPorte(porte)} : il manquait ${liste(j.manque)}.`, 'non');
    else if (j.trop.length)
      annoncer(`${nomPorte(porte)} : complet, mais ${liste(j.trop)} en trop.`, 'non');
    else
      annoncer(
        (porte.bons.length ? '' : `Aucun vaccin prévu à ${porte.age}. `) +
          (suite ? `Porte suivante : ${nomPorte(suite)}.` : 'Dernière porte passée.'),
      );
  }
  // La porte se referme sur le prochain premier temps, pour rester dans la musique.
  function passer() {
    if (
      !partie ||
      partie.finie ||
      !portes[partie.cible] ||
      enPause ||
      partie.cible !== partie.porte
    )
      return;
    const t = audio.currentTime,
      temps = 60 / partie.bpm;
    const but = partie.debut + Math.ceil((t - partie.debut + 0.3) / (temps * 2)) * temps * 2;
    juger();
    if (but < partie.segment.fin) partie.segment = { t0: t, p0: progres(t), fin: but };
    $('passer').disabled = true;
  }
  function franchir(t) {
    if (partie.cible === partie.porte) {
      juger();
      partie.fermeture = t;
    }
    const i = partie.porte,
      porte = portes[i],
      j = partie.journal[i];
    for (const v of j.mis) {
      partie.recues[v]++;
      partie.breches[v] = false;
    }
    if (j.manque.length) {
      partie.serie = 0;
      partie.coupee = t + mesureDe() * 2;
      partie.choc = t + 0.3;
      j.manque.forEach((v, k) => {
        partie.breches[v] = true;
        partie.germes.push({ v, k, t: t + k * 0.12 });
      });
      sonBreche();
    } else if (j.trop.length) {
      partie.serie = 0;
      musique.sfx('partial');
    } else {
      partie.serie++;
      musique.result('correct', 'step', partie.serie);
      partie.eclats.push({ t });
      feliciter(
        partie.serie > 1
          ? `${porte.age} · série de ${partie.serie}`
          : `${porte.age} · ${porte.bons.length ? 'complet' : 'rien à faire'}`,
      );
    }
    partie.porte++;
    const temps = 60 / partie.bpm;
    partie.segment = {
      t0: t,
      p0: 0,
      fin:
        partie.porte < portes.length
          ? t + mesureDe() * mesuresPour(portes[partie.porte])
          : t + temps * 8,
    };
    $('passer').disabled = !portes[partie.cible];
    mesurer();
  }
  function finir() {
    partie.finie = true;
    const erreurs = partie.journal.reduce((n, j) => n + j.manque.length + j.trop.length, 0);
    const sansFaute = !erreurs,
      record = partie.points > sauve.record;
    sauve.record = Math.max(sauve.record, partie.points);
    let suite;
    if (sansFaute && partie.su) {
      sauve.parfait = Math.max(sauve.parfait, partie.bpm);
      if (sauve.tempo < tempos.length - 1) {
        sauve.tempo++;
        suite = `Le tempo passe de ${partie.bpm} à ${tempos[sauve.tempo]}.`;
      } else suite = 'C’est le tempo maximal : ce niveau est terminé.';
    } else if (partie.su && !aideActive) suite = 'Refais les portes ratées de mémoire.';
    else if (sus() === portes.length)
      suite =
        'La prochaine fois, plus aucune aide : l’ordre des flacons change et deux intrus s’ajoutent.';
    else {
      const n = sus(),
        m = portes.filter((_, i) => cranDe(i) === 1).length,
        dit = [];
      if (n) dit.push(`${n} porte${n > 1 ? 's' : ''} sans aucune aide`);
      if (m)
        dit.push(
          `${m} porte${m > 1 ? 's' : ''} qui n’indique${m > 1 ? 'nt' : ''} plus que le nombre de vaccins`,
        );
      suite = dit.length
        ? `Prochain passage : ${dit.join(', ')}.`
        : 'L’aide reste en place pour le prochain passage.';
    }
    // Plus d’un tiers des portes ratées : le tempo redescend d’un cran.
    const manquees = partie.journal.filter((j) => j.manque.length || j.trop.length).length;
    if (manquees * 3 > portes.length && sauve.tempo)
      suite += ` Le tempo redescend à ${tempos[--sauve.tempo]}.`;
    garder();
    musique.releasePad();
    if (sansFaute) musique.jingle('promote', sauve.tempo);
    const justes = partie.journal.reduce((n, j) => n + j.mis.length, 0);
    const enTrop = partie.journal.reduce((n, j) => n + j.trop.length, 0);
    $('titre').textContent = sansFaute
      ? partie.su
        ? 'Su par cœur'
        : 'Sans faute'
      : `${justes} ${niveau.compte} sur ${total}` + (enTrop ? `, ${enTrop} en trop` : '');
    $('texte').textContent =
      `${partie.points.toLocaleString('fr-FR')} points${record ? ', ton record' : ''}. ${suite}`;
    const tampon = (v, classe, signe) =>
      `<span class="t ${classe}" style="--c:${vaccins[v].c}">${signe}</span>`;
    const rangs = calendrier.concat(
      Object.keys(vaccins).filter(
        (v) =>
          vaccins[v].leurre &&
          partie.journal.some((j) => j.trop.includes(v) || j.neutre.includes(v)),
      ),
    );
    $('carnet').innerHTML =
      `<thead><tr><th>${niveau.entete}</th>` +
      portes.map((p) => `<th>${p.age.replace(/ (mois|ans)/, '')}</th>`).join('') +
      '</tr></thead><tbody>' +
      rangs
        .map(
          (v) =>
            `<tr><th>${vaccins[v].nom}</th>` +
            partie.journal
              .map(
                (j) =>
                  '<td>' +
                  (j.mis.includes(v)
                    ? tampon(v, '', '✓')
                    : j.manque.includes(v)
                      ? tampon(v, 'manque', '?')
                      : j.trop.includes(v)
                        ? tampon(v, 'trop', '×')
                        : j.neutre.includes(v)
                          ? tampon(v, 'neutre', '~')
                          : '') +
                  '</td>',
              )
              .join('') +
            '</tr>',
        )
        .join('') +
      '</tbody>';
    const signe = (classe, s, texte) =>
      `<span><span class="t ${classe}">${s}</span> ${texte}</span>`;
    $('cle').innerHTML = [
      ['manque', '?', 'oublié'],
      ['trop', '×', 'lancé au mauvais âge'],
      ['neutre', '~', 'possible, ne compte pas'],
    ]
      .filter(([k]) => partie.journal.some((j) => j[k].length))
      .map((x) => signe(...x))
      .join('');
    $('pause').disabled = $('passer').disabled = true;
    $('suivant').hidden = !niveaux[niveaux.indexOf(niveau) + 1];
    $('bilan').hidden = false;
    taille();
    finA = performance.now();
    $('bilan').scrollTop = 0;
    $('encore').focus({ preventScroll: true });
  }
  function horloge() {
    if (!partie || partie.finie || !audio) return;
    const t = audio.currentTime,
      pas = 15 / partie.bpm;
    const proteges = calendrier.filter((v) => partie.recues[v] && !partie.breches[v]).length;
    partie.couche = proteges;
    while (partie.debut + partie.pas * pas < t + 0.12) {
      const quand = partie.debut + partie.pas * pas;
      if (quand > t - 0.05) jouerPas(partie.pas, Math.max(t, quand));
      partie.pas++;
    }
    $('distance').value = 1 - progres(t);
    if (t >= partie.segment.fin) partie.porte < portes.length ? franchir(t) : finir();
  }
  setInterval(horloge, 25);

  // ---------- Dessin : mêmes couleurs, traits et sol que la piste du jeu principal ----------
  const toile = $('toile'),
    c = toile.getContext('2d');
  const teinte = 87;
  const accent = `hsl(${teinte} 83% 77%)`,
    or = '#ffe1a1',
    erreur = '#ff9b91',
    texteClair = '#f2f5fb',
    nuit = '#11182f';
  const voileAccent = (a) => `hsl(${teinte} 83% 77% / ${a})`;
  let L = 0,
    H = 0,
    sol = 0,
    hautPortes = 0,
    fond = null,
    frise = null;
  const police = (px, gras = 600) => (c.font = `${gras} ${px}px system-ui, sans-serif`);
  const contour = (p, x, ...n) => {
    p.beginPath();
    p.roundRect(x, ...n);
  };
  function trait(points, ep, couleur) {
    c.strokeStyle = couleur;
    c.lineWidth = ep;
    c.lineCap = c.lineJoin = 'round';
    c.beginPath();
    points.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y)));
    c.stroke();
  }

  // Paysage propre à ce mini-jeu : des jouets d’éveil en silhouettes, sur 720 unités de large et 220 de haut.
  const longueurFrise = 720;
  const jouets = {
    pleins:
      'M24 177V141H60V105H96V141H132V177ZM60 105 78 78 96 105Z' +
      'M196 177V164H284V177ZM204 164V151H276V164ZM212 151V138H268V151ZM220 138V125H260V138ZM232 125A8 8 0 1 1 248 125Z' +
      'M340 177V127H452V177H424A28 28 0 0 0 368 177ZM352 127 396 92 440 127Z' +
      'M520 177V137H560V177ZM560 177V97H600V177ZM600 177V117H640V177Z',
    details:
      'M60 141H96M60 141V177M96 141V177M34 151h16v16h-16ZM106 151h16v16h-16ZM78 114l9 18h-18Z' +
      'M228 131h24M222 144h36M214 157h52M206 170h68' +
      'M396 102v14M386 112h20M352 139h12M428 139h12' +
      'M560 137H600M530 157a10 10 0 1 0 20 0 10 10 0 1 0-20 0M570 117h20M580 107v20M570 157l10-10 10 10-10 10ZM610 137h20v20h-20Z',
    lointains:
      'M0 177H8V128H50V92L78 60 106 92V128H146V177H182V152H190V126H206V112L240 92 274 112V126H290V152H326V114L396 70 466 114V177H506V124H546V84H614V104H654V177H720',
    etoiles: 'M150 56h10m-5-5v10M306 40h8m-4-4v8M486 62h10m-5-5v10M672 44h8m-4-4v8M30 34h8m-4-4v8',
  };
  const chemins = Object.fromEntries(Object.entries(jouets).map(([k, d]) => [k, new Path2D(d)]));
  const microbe = new Path2D(
    'M16 7a9 9 0 1 0 0 18 9 9 0 1 0 0-18Zm0 0V3m-2 0h4m-2 22v4m-2 0h4m7-13h4m0-2v4M7 16H3m0-2v4M9.6 9.6 6.5 6.5m-1 1 2-2m14.9 4.1 3.1-3.1m-1-1 2 2M9.6 22.4l-3.1 3.1m-1-1 2 2m14.9-4.1 3.1 3.1m-1 1 2-2M12 13h.2m7 0h.2m-5 7h.2m4-2h.2',
  );
  const calque = (l, h, d) => {
    const k = document.createElement('canvas');
    k.width = Math.ceil(l * d);
    k.height = Math.ceil(h * d);
    const p = k.getContext('2d');
    p.scale(d, d);
    return [k, p];
  };
  // Le ciel, le sol et le paysage sont peints une fois par taille d’écran, puis seulement recopiés.
  function taille() {
    const r = $('scene').getBoundingClientRect(),
      d = Math.min(2, devicePixelRatio || 1);
    L = r.width;
    H = r.height;
    if (!L || !H) return;
    toile.width = Math.round(L * d);
    toile.height = Math.round(H * d);
    c.setTransform(d, 0, 0, d, 0, 0);
    const u = H / 220,
      rail = 177 * u;
    sol = 199 * u;
    hautPortes = $('mesures').getBoundingClientRect().bottom - r.top + 10;
    let p;
    [fond, p] = calque(L, H, d);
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
    [frise, p] = calque(longueurFrise * u, rail, d);
    p.scale(u, u);
    p.lineJoin = 'round';
    p.strokeStyle = voileAccent(0.27);
    p.lineWidth = 1.1;
    p.stroke(chemins.lointains);
    p.stroke(chemins.etoiles);
    p.fillStyle = `hsl(${teinte} 37% 16%)`;
    p.fill(chemins.pleins);
    p.strokeStyle = `hsl(${teinte} 46% 36%)`;
    p.lineWidth = 1.4;
    p.stroke(chemins.pleins);
    p.strokeStyle = voileAccent(0.3);
    p.lineWidth = 1.1;
    p.stroke(chemins.details);
    if (!partie || partie.finie) dessiner();
  }
  new ResizeObserver(taille).observe($('scene'));

  const reperes = () => [niveau.debut, ...portes.map((p) => p.x), niveau.fin];
  const ageA = (u) => {
    // âge de l’enfant à la position u (en portes)
    const ages = reperes(),
      i = Math.max(0, Math.min(ages.length - 2, Math.floor(u)));
    return ages[i] + (ages[i + 1] - ages[i]) * Math.min(1.2, u - i);
  };
  const place = (m) => {
    // position (en portes) d’un âge donné
    const ages = reperes();
    let i = 0;
    while (i < ages.length - 2 && m > ages[i + 1]) i++;
    return i + (m - ages[i]) / (ages[i + 1] - ages[i]);
  };
  function decor(chemin, bat, drop) {
    const u = H / 220,
      rail = 177 * u,
      large = longueurFrise * u;
    c.drawImage(fond, 0, 0, L, H);
    for (let x = -((chemin * 0.24) % large); x < L; x += large)
      c.drawImage(frise, x, 0, large, rail);
    // Rayons de la grille : fixes au point de fuite, de plus en plus rapides vers le bord.
    const pas = Math.max(90, L / 8),
      glisse = (chemin * 0.55) % pas;
    c.lineWidth = 1;
    for (let k = -5; k <= 6; k++) {
      const x = L / 2 + k * pas - glisse;
      c.strokeStyle = voileAccent(0.16);
      c.beginPath();
      c.moveTo(L / 2 + (x - L / 2) * 0.12, 112 * u);
      c.lineTo(x, rail);
      c.stroke();
    }
    // Hachures du sol, puis les deux rails.
    c.save();
    c.beginPath();
    c.rect(0, rail, L, H - rail);
    c.clip();
    c.strokeStyle = voileAccent(0.18);
    c.lineWidth = 1.1;
    c.beginPath();
    for (let x = -(chemin % (40 * u)) - 40 * u; x < L + 40 * u; x += 40 * u) {
      c.moveTo(x, H);
      c.lineTo(x + 41 * u, rail);
    }
    c.stroke();
    c.restore();
    c.strokeStyle = voileAccent(0.7);
    c.lineWidth = 1.8;
    c.beginPath();
    c.moveTo(0, rail);
    c.lineTo(L, rail);
    c.moveTo(0, 215 * u);
    c.lineTo(L, 215 * u);
    c.stroke();
    // Lueur du temps, plus forte au drop.
    const force = bat * 0.1 + drop * 0.3;
    if (force > 0.01) {
      const g = c.createLinearGradient(0, H, 0, H * 0.45);
      g.addColorStop(0, voileAccent(force));
      g.addColorStop(1, voileAccent(0));
      c.fillStyle = g;
      c.fillRect(0, H * 0.45, L, H * 0.55);
    }
  }
  function toise(u, D, X) {
    // l’âge en mois, gravé sur le sol
    c.textAlign = 'center';
    c.textBaseline = 'middle';
    const y = (H * 215) / 220;
    for (let m = niveau.debut; m <= niveau.fin; m += niveau.graduation) {
      const x = X + (place(m) - u) * D;
      if (x < -20 || x > L + 20) continue;
      trait(
        [
          [x, y - 5],
          [x, y + 3],
        ],
        2,
        accent,
      );
    }
  }
  const hauteurPorte = () => Math.min(sol - hautPortes - 20, 330);
  function cadre(x, y, l, h, coin) {
    c.beginPath();
    c.moveTo(x, y + h);
    c.lineTo(x, y + coin);
    c.lineTo(x + coin, y);
    c.lineTo(x + l - coin, y);
    c.lineTo(x + l, y + coin);
    c.lineTo(x + l, y + h);
  }
  function porteArriere(i, x, l, bat) {
    const h = hauteurPorte(),
      j = partie?.journal[i],
      fini = Boolean(j?.juge),
      active = i === (partie?.cible ?? 0);
    const couleur = fini ? (j.manque.length ? erreur : j.trop.length ? '#c6d3ed' : or) : accent;
    c.globalAlpha = fini || active ? 1 : 0.55;
    cadre(x - l / 2, sol - h, l, h, 16);
    c.fillStyle = 'rgba(9,15,34,.62)';
    c.fill();
    c.strokeStyle = couleur;
    c.lineJoin = 'round';
    if (active) {
      c.globalAlpha = 0.14 + bat * 0.2;
      c.lineWidth = 9;
      c.stroke();
      c.globalAlpha = 1;
    }
    c.lineWidth = 2.3;
    c.stroke();
    cadre(x - l / 2 + 7, sol - h + 7, l - 14, h - 7, 12);
    c.lineWidth = 1;
    c.globalAlpha *= 0.35;
    c.stroke();
    c.globalAlpha = fini || active ? 1 : 0.7;
    contour(c, x - l / 2 - 6, sol - h - 19, l + 12, 38, 9);
    c.fillStyle = '#0b1225';
    c.fill();
    c.lineWidth = 1.4;
    c.stroke();
    c.fillStyle = couleur;
    c.textAlign = 'center';
    c.textBaseline = 'middle';
    const { age, saison } = portes[i];
    police(age.length > 7 ? 17 : saison ? 18 : 20, 750);
    c.fillText(age, x, sol - h + (saison ? -6 : 1));
    if (saison) {
      police(12, 600);
      c.fillText(saison, x, sol - h + 10);
    }
    c.globalAlpha = 1;
  }
  function petiteFiole(x, y, a, couleur) {
    c.save();
    c.translate(x, y);
    c.rotate(a);
    c.strokeStyle = couleur;
    c.lineWidth = 2;
    c.lineJoin = 'round';
    c.fillStyle = nuit;
    c.beginPath();
    c.moveTo(-5, -15);
    c.lineTo(5, -15);
    c.lineTo(5, -9);
    c.lineTo(9, -3);
    c.lineTo(9, 15);
    c.lineTo(-9, 15);
    c.lineTo(-9, -3);
    c.lineTo(-5, -9);
    c.closePath();
    c.fill();
    c.stroke();
    c.fillStyle = couleur;
    c.globalAlpha *= 0.6;
    c.fillRect(-7, 3, 14, 10);
    c.restore();
  }
  function etiquettes(i, x, l, t) {
    if (!partie) return;
    const j = partie.journal[i],
      h = hauteurPorte(),
      y0 = sol - h + 28,
      e = Math.min(34, (h - 34) / Math.max(3, portes[i].bons.length)),
      eh = e - Math.min(6, e * 0.2),
      large = l - 26;
    const poses = j.mis.map((v, k) => ({
      v,
      vol: partie.vols.find((f) => f.porte === i && f.v === v),
      k,
    }));
    const boite = (v, k, plein) => {
      const y = y0 + k * e;
      contour(c, x - large / 2, y, large, eh, 7);
      if (plein) {
        c.fillStyle = '#173a2a';
        c.fill();
        c.lineWidth = 1.4;
        c.strokeStyle = '#8ff0b2';
        c.stroke();
        c.fillStyle = vaccins[v].c;
        contour(c, x - large / 2 + 4, y + 4, 5, eh - 8, 2.5);
        c.fill();
      } else {
        c.setLineDash([5, 4]);
        c.lineWidth = 1.6;
        c.strokeStyle = erreur;
        c.stroke();
        c.setLineDash([]);
      }
      police(Math.min(large < 100 ? 12.5 : 14.5, eh * 0.72));
      c.textAlign = 'center';
      c.textBaseline = 'middle';
      c.fillStyle = plein ? texteClair : erreur;
      c.fillText(
        (plein ? '✓ ' : '') + vaccins[v].nom,
        x + (plein ? 4 : 0),
        y + eh / 2 + 1,
        large - (plein ? 20 : 8),
      );
    };
    // Emplacements vides : montrés tant que l’aide n’a pas disparu.
    if (i === partie.cible && cranDe(i) < 2) {
      c.setLineDash([5, 5]);
      c.lineWidth = 1.4;
      c.strokeStyle = voileAccent(0.6);
      for (let k = j.mis.length; k < portes[i].bons.length; k++) {
        contour(c, x - large / 2, y0 + k * e, large, eh, 7);
        c.stroke();
      }
      c.setLineDash([]);
    }
    for (const { v, vol, k } of poses) {
      const q = vol ? Math.min(1, (t - vol.t) / 0.2) : 1;
      if (q >= 1) {
        boite(v, k, true);
        continue;
      }
      const but = y0 + k * e + eh / 2,
        a = (f) => [vol.x + (x - vol.x) * f, vol.y + (but - vol.y) * f];
      c.globalAlpha = 0.5;
      trait([a(Math.max(0, q - 0.35)), a(q)], 5, vaccins[v].c);
      c.globalAlpha = 1;
      petiteFiole(...a(q), q * 6.28, vaccins[v].c);
    }
    if (j.juge) j.manque.forEach((v, k) => boite(v, j.mis.length + k, false));
  }
  function bouclier(x, y, r, bat) {
    // un segment par dose du calendrier
    const ecartGroupe = 0.16,
      ecart = 0.05,
      arc =
        (Math.PI * 2 - ecartGroupe * calendrier.length - ecart * (total - calendrier.length)) /
        total;
    let a = -Math.PI / 2;
    c.lineCap = 'butt';
    for (const v of calendrier) {
      for (let d = 0; d < doses[v]; d++) {
        const plein = d < (partie?.recues[v] ?? 0),
          breche = partie?.breches[v];
        c.beginPath();
        c.arc(x, y, r, a, a + arc);
        if (plein) {
          c.strokeStyle = vaccins[v].c;
          c.globalAlpha = 0.18 + bat * 0.16;
          c.lineWidth = 13;
          c.stroke();
          c.globalAlpha = 1;
          c.lineWidth = 4.5;
          c.stroke();
        } else {
          c.strokeStyle = breche ? 'rgba(255,155,145,.7)' : 'rgba(198,211,237,.4)';
          c.lineWidth = 2;
          c.stroke();
        }
        a += arc + ecart;
      }
      a += ecartGroupe - ecart;
    }
  }
  // L’enfant est dessiné comme le vaisseau : corps sombre, contour lumineux, détails pleins.
  function bebe(x, e, age, cadence, mal) {
    const couleur = mal ? erreur : accent,
      s = Math.sin(cadence),
      saut = Math.abs(s) * 2.5;
    c.save();
    c.translate(x, sol);
    c.scale(e, e);
    const ombre = c.createRadialGradient(4, 0, 0, 4, 0, 44);
    ombre.addColorStop(0, 'rgba(2,4,16,.9)');
    ombre.addColorStop(1, 'rgba(2,4,16,0)');
    c.save();
    c.translate(0, 3);
    c.scale(1, 0.16);
    c.fillStyle = ombre;
    c.fillRect(-44, -44, 96, 88);
    c.restore();
    // Un groupe de membres : la passe lumineuse déborde de la passe sombre, ce qui laisse un contour continu.
    const groupe = (traits, ovales, alpha = 1) => {
      for (const passe of [0, 1]) {
        const plus = passe ? 0 : 4.4,
          teint = passe ? nuit : couleur;
        c.globalAlpha = passe ? 1 : alpha;
        for (const [points, ep] of traits) trait(points, ep + plus, teint);
        for (const [ox, oy, rx, ry, rot] of ovales) {
          c.fillStyle = teint;
          c.beginPath();
          c.ellipse(ox, oy, rx + plus / 2, ry + plus / 2, rot, 0, 7);
          c.fill();
        }
      }
      c.globalAlpha = 1;
    };
    const visage = (hx, hy) => {
      c.lineCap = 'round';
      c.strokeStyle = couleur;
      c.fillStyle = couleur;
      c.lineWidth = 2.3;
      c.beginPath();
      c.moveTo(hx + 1, hy - 20);
      c.quadraticCurveTo(hx - 9, hy - 29, hx - 1, hy - 31);
      c.quadraticCurveTo(hx + 6, hy - 30, hx + 2, hy - 26);
      c.stroke();
      c.lineWidth = 1.8;
      c.beginPath();
      c.arc(hx - 9, hy + 3, 4, 1, 5.2);
      c.stroke();
      c.save();
      c.translate(hx, hy + 1);
      c.scale(1.16, 1.16);
      regard(couleur, mal);
      c.restore();
    };
    c.shadowColor = couleur;
    c.shadowBlur = 0;
    if (age < 11.5) {
      // à quatre pattes
      groupe(
        [
          [
            [
              [-15, -20],
              [-20 - s * 7, -5],
              [-29 - s * 7, -4],
            ],
            7,
          ],
          [
            [
              [15, -22],
              [18 - s * 8, -4],
            ],
            7,
          ],
        ],
        [],
        0.55,
      );
      groupe(
        [
          [
            [
              [-12, -18],
              [-15 + s * 7, -5],
              [-24 + s * 7, -4],
            ],
            8,
          ],
          [
            [
              [17, -24],
              [20 + s * 8, -4],
            ],
            8,
          ],
        ],
        [
          [-2, -26 - saut * 0.6, 27, 15, -0.1],
          [30, -45 - saut, 18, 18, 0],
        ],
      );
      c.fillStyle = couleur;
      c.globalAlpha = 0.85;
      c.beginPath();
      c.moveTo(-28, -28 - saut * 0.6);
      c.quadraticCurveTo(-18, -34 - saut * 0.6, -8, -40 - saut * 0.6);
      c.quadraticCurveTo(-3, -26, -8, -13);
      c.quadraticCurveTo(-24, -13, -28, -28 - saut * 0.6);
      c.fill();
      c.globalAlpha = 1;
      visage(30, -45 - saut);
    } else {
      // debout
      groupe(
        [
          [
            [
              [-5, -24],
              [-6 - s * 11, -4],
              [0 - s * 11, -3],
            ],
            8,
          ],
          [
            [
              [-9, -48 - saut],
              [-20, -60 + s * 7],
            ],
            6,
          ],
        ],
        [],
        0.55,
      );
      groupe(
        [
          [
            [
              [5, -24],
              [5 + s * 11, -4],
              [11 + s * 11, -3],
            ],
            8,
          ],
          [
            [
              [9, -48 - saut],
              [22, -60 - s * 7],
            ],
            6,
          ],
        ],
        [
          [0, -40 - saut, 15, 19, 0],
          [3, -76 - saut, 18, 18, 0],
        ],
      );
      c.fillStyle = couleur;
      c.globalAlpha = 0.85;
      c.beginPath();
      c.moveTo(-14, -34 - saut);
      c.quadraticCurveTo(0, -29 - saut, 14, -34 - saut);
      c.quadraticCurveTo(10, -21 - saut, 0, -21 - saut);
      c.quadraticCurveTo(-10, -21 - saut, -14, -34 - saut);
      c.fill();
      c.globalAlpha = 1;
      visage(3, -76 - saut);
    }
    c.restore();
  }
  // Après la petite enfance : même trait et même visage ; la taille, l’allure, les cheveux puis la canne suivent l’âge.
  const interpole = (points, x) => {
    let i = 0;
    while (i < points.length - 2 && x > points[i + 1][0]) i++;
    const [[a, va], [b, vb]] = [points[i], points[i + 1]];
    return va + (vb - va) * Math.max(0, Math.min(1, (x - a) / (b - a)));
  };
  const tailleA = (ans) =>
    interpole(
      [
        [4, 66],
        [6, 72],
        [13, 96],
        [25, 116],
        [65, 114],
        [85, 106],
        [90, 104],
      ],
      ans,
    );
  // Quatre têtes seulement : même rond, même œil, même bouche ; les cheveux changent, puis les lunettes arrivent.
  const visages = [
    {
      jusque: 25,
      plein: 1,
      cheveux:
        'M-15.5 4C-20 -8 -14 -19 0 -19C13 -19 18 -10 15 -5C8 -5 3 -8 0 -11C-2 -6 -6 -4 -9 -3C-11 -1 -12 2 -15.5 4Z',
    }, // enfant
    {
      jusque: 65,
      plein: 1,
      cheveux:
        'M-13 8C-20 0 -19 -14 -9 -18.5C0 -22 12 -19 13 -12C7 -13 1 -12 -3 -9C-7 -6 -8 -1 -8 4C-9 7 -11 8 -13 8Z',
    }, // adulte
    {
      jusque: 80,
      plein: 0.2,
      lunettes: true,
      cheveux:
        'M-13 8C-20 0 -19 -14 -9 -18C-3 -20 4 -19 6 -16C1 -14 -4 -11 -6 -7C-8 -3 -8 1 -8 4C-9 7 -11 8 -13 8Z',
    }, // cheveux blancs
    {
      jusque: 200,
      plein: 0.2,
      lunettes: true,
      meche: true,
      cheveux: 'M-12 9C-19 5 -20 -4 -14.5 -9C-10 -9 -8 -4 -8 1C-8 5 -9 9 -12 9Z',
    }, // crâne dégagé, avec la mèche du bébé
  ];
  for (const v of visages) v.cheveux = new Path2D(v.cheveux);
  // Le même œil et la même bouche à tous les âges, bébé compris.
  function regard(couleur, mal, lunettes) {
    c.lineCap = c.lineJoin = 'round';
    c.strokeStyle = c.fillStyle = couleur;
    c.lineWidth = 2;
    c.beginPath();
    if (mal) {
      c.moveTo(5.8, -5.4);
      c.lineTo(10, -2.8);
      c.lineTo(5.8, -0.2);
      c.stroke();
      c.beginPath();
      c.arc(8, 10.4, 4, Math.PI * 1.2, Math.PI * 1.8);
    } else {
      c.arc(8, -2.8, 2.4, 0, 7);
      c.fill();
      c.beginPath();
      c.arc(8, 4, 4, Math.PI * 0.12, Math.PI * 0.88);
    }
    c.stroke();
    if (lunettes) {
      c.lineWidth = 1.6;
      c.beginPath();
      c.arc(8, -2.8, 5.1, 0, 7);
      c.moveTo(2.9, -2.8);
      c.lineTo(-6, -1.6);
      c.stroke();
    }
  }
  function visage(hx, hy, k, ans, couleur, mal) {
    const v = visages.find((w) => ans < w.jusque);
    c.save();
    c.translate(hx, hy);
    c.scale(k, k);
    c.lineCap = c.lineJoin = 'round';
    c.strokeStyle = couleur;
    c.fillStyle = nuit;
    c.lineWidth = 2.3;
    c.beginPath();
    c.arc(0, 0, 15.5, 0, 7);
    c.fill();
    c.stroke();
    if (v.meche) {
      c.beginPath();
      c.moveTo(1, -16);
      c.quadraticCurveTo(-8, -23, -1, -26);
      c.quadraticCurveTo(6, -25, 2, -21);
      c.stroke();
    }
    c.fill(v.cheveux);
    c.fillStyle = couleur;
    c.globalAlpha *= v.plein;
    c.fill(v.cheveux);
    c.globalAlpha /= v.plein;
    c.lineWidth = 1.8;
    c.stroke(v.cheveux);
    regard(couleur, mal, v.lunettes);
    c.restore();
  }
  function marcheur(x, e, ans, cadence, mal) {
    const couleur = mal ? erreur : accent,
      s = Math.sin(cadence),
      t = tailleA(ans);
    const tete = interpole(
        [
          [4, 16],
          [13, 15],
          [25, 14.5],
          [90, 14.5],
        ],
        ans,
      ),
      dos = interpole(
        [
          [60, 0],
          [90, 13],
        ],
        ans,
      );
    const pas = interpole(
        [
          [4, 11],
          [25, 17],
          [65, 15],
          [90, 8],
        ],
        ans,
      ),
      saut = Math.abs(s) * 2;
    const hanche = t * 0.42,
      epaule = t - tete * 2 - 7 - saut,
      large = interpole(
        [
          [4, 8],
          [25, 12],
          [90, 12],
        ],
        ans,
      );
    c.save();
    c.translate(x, sol);
    c.scale(e, e);
    const ombre = c.createRadialGradient(0, 0, 0, 0, 0, 40);
    ombre.addColorStop(0, 'rgba(2,4,16,.9)');
    ombre.addColorStop(1, 'rgba(2,4,16,0)');
    c.save();
    c.translate(0, 2);
    c.scale(1, 0.16);
    c.fillStyle = ombre;
    c.fillRect(-40, -40, 80, 80);
    c.restore();
    const groupe = (traits, ovales, alpha = 1) => {
      for (const passe of [0, 1]) {
        const plus = passe ? 0 : 4.4,
          teint = passe ? nuit : couleur;
        c.globalAlpha = passe ? 1 : alpha;
        for (const [points, ep] of traits) trait(points, ep + plus, teint);
        for (const [ox, oy, rx, ry] of ovales) {
          c.fillStyle = teint;
          c.beginPath();
          c.ellipse(ox, oy, rx + plus / 2, ry + plus / 2, 0, 0, 7);
          c.fill();
        }
      }
      c.globalAlpha = 1;
    };
    const jambe = (k) => [
      [
        [0, -hanche],
        [k * pas * 0.45 + 3, -hanche * 0.5],
        [k * pas, -4],
        [k * pas + 6, -3],
      ],
      7.5,
    ];
    const bras = (k) => [
      [
        [dos, -epaule + 5],
        [dos - k * pas * 0.4 - 2, -epaule + t * 0.17],
        [dos - k * pas * 0.8 + 5, -epaule + t * 0.3],
      ],
      6,
    ];
    const hx = dos + 3,
      hy = -epaule - tete - 4;
    groupe([jambe(-s), bras(-s)], [], 0.55);
    if (ans >= 78) {
      // canne
      const cx = dos + 21 + s * 3;
      trait(
        [
          [cx - 7, -hanche - 6],
          [cx - 2, -hanche - 9],
          [cx + 1, -hanche - 5],
          [cx + 3, -2],
        ],
        2.6,
        couleur,
      );
    }
    groupe(
      [
        jambe(s),
        [
          [
            [0, -hanche],
            [dos, -epaule + 7],
          ],
          large * 1.75,
        ],
      ],
      [],
    );
    // Haut de couleur pleine, comme la verrière du vaisseau.
    trait(
      [
        [dos * 0.35, -hanche - (epaule - hanche) * 0.32],
        [dos, -epaule + 7],
      ],
      large * 1.45,
      couleur,
    );
    groupe(
      [
        ans >= 78
          ? [
              [
                [dos, -epaule + 5],
                [dos + 6, -epaule + t * 0.16],
                [dos + 15 + s * 3, -hanche - 6],
              ],
              6,
            ]
          : bras(s),
      ],
      [],
    );
    visage(hx, hy, tete / 15, ans, couleur, mal);
    c.restore();
  }
  function germe(x, y, e, a) {
    c.save();
    c.translate(x, y);
    c.rotate(a);
    c.scale(e, e);
    c.translate(-16, -16);
    c.fillStyle = '#3a1a1f';
    c.beginPath();
    c.arc(16, 16, 9, 0, 7);
    c.fill();
    c.strokeStyle = erreur;
    c.lineWidth = 1.65;
    c.lineCap = c.lineJoin = 'round';
    c.stroke(microbe);
    c.restore();
  }
  function dessiner() {
    if (!L || !H || !fond) return;
    const enJeu = partie && !partie.finie,
      t = enJeu ? audio.currentTime : 0;
    const battue = enJeu ? (Math.max(0, t - partie.debut) * partie.bpm) / 60 : 0.3;
    const bat = calme || !enJeu ? 0 : Math.max(0, 1 - (battue % 1) * 2.6);
    const dernier = enJeu ? partie.drops.findLast((d) => d <= t) : undefined,
      drop = dernier === undefined || calme ? 0 : Math.max(0, 1 - (t - dernier) / 1.2);
    const u = enJeu ? partie.porte + progres(t) : 0.42;
    const X = Math.max(84, L * 0.23),
      D = Math.max(L * 0.52, 200),
      l = Math.min(172, Math.max(112, D * 0.42));
    c.save();
    if (enJeu && !calme && t > partie.choc && t < partie.choc + 0.3)
      c.translate(Math.sin(t * 90) * 6, 0);
    decor(u * D, bat, drop);
    toise(u, D, X);
    const vues = portes
      .map((_, i) => [i, X + (i + 1 - u) * D])
      .filter(([, x]) => x > -l && x < L + l);
    for (const [i, x] of vues) porteArriere(i, x, l, bat);
    const age = ageA(u),
      petit = niveau.debut === 0,
      mal = enJeu && t > partie.choc && t < partie.choc + 0.9;
    const e = petit ? Math.min(1.2, H / 400) * (1 + age * 0.012) : Math.min(1.5, H / 300, L / 330),
      haut = petit ? 0 : tailleA(age);
    const yC = sol - (petit ? (age < 11.5 ? 30 : 48) : haut * 0.5) * e,
      r = (petit ? 60 : haut * 0.5 + 12) * e + (petit && age >= 11.5 ? 6 : 0);
    const franchie = ([i]) => i < (partie?.porte ?? 0);
    for (const [i, x] of vues.filter(franchie)) etiquettes(i, x, l, t);
    bouclier(X + (petit ? 5 : 2) * e, yC, r, bat);
    if (petit) bebe(X, e, age, (battue * Math.PI) / 2, mal);
    else marcheur(X, e, age, (battue * Math.PI) / 2, mal);
    for (const [i, x] of vues.filter((v) => !franchie(v))) etiquettes(i, x, l, t);
    if (enJeu) {
      for (const g of partie.germes) {
        const q = (t - g.t) / 0.42;
        if (q < 0 || q > 4) continue;
        const k = Math.min(1, q),
          rang = partie.germes.filter((a) => Math.abs(a.t - g.t) < 1).length - 1 - g.k,
          etale = Math.max(0, Math.min(1, (q - 1) * 3));
        const x =
            L +
            30 +
            (X + r * 0.75 - L - 30) * k * k +
            (q > 1 ? (q - 1) * 30 + g.k * 14 * etale : 0),
          y = yC - 30 - (q > 1 ? (q - 1) * 24 + rang * 34 * etale : 0);
        c.globalAlpha = q > 2.5 ? Math.max(0, (4 - q) / 1.5) : 1;
        germe(x, y, 1.45, t * 4);
        if (q > 1) {
          police(16, 700);
          c.textAlign = 'left';
          c.textBaseline = 'middle';
          const m = vaccins[g.v].mal,
            w = c.measureText(m).width + 20,
            g0 = Math.min(x + 26, L - w - 8);
          contour(c, g0, y - 14, w, 28, 8);
          c.fillStyle = '#3a1a1f';
          c.fill();
          c.strokeStyle = erreur;
          c.lineWidth = 1.4;
          c.stroke();
          c.fillStyle = '#ffe3df';
          c.fillText(m, g0 + 10, y + 1);
        }
        c.globalAlpha = 1;
      }
      // Éclats dorés, comme les récompenses de la piste.
      if (!calme)
        for (const [t0, n, portee] of [
          ...partie.eclats.map((s) => [s.t, 14, 70]),
          ...partie.drops.map((d) => [d, 26, 190]),
        ]) {
          const q = (t - t0) / 0.72;
          if (q < 0 || q > 1) continue;
          c.globalAlpha = 0.95 * (1 - q);
          for (let k = 0; k < n; k++) {
            const a = (k * Math.PI * 2) / n + 0.2,
              d = r + 10 + q * portee,
              f = 8 + 9 * q;
            trait(
              [
                [X + Math.cos(a) * d, yC + Math.sin(a) * d],
                [X + Math.cos(a) * (d + f), yC + Math.sin(a) * (d + f)],
              ],
              3.4,
              n > 14 ? accent : '#ffdf95',
            );
          }
          c.globalAlpha = 1;
        }
    }
    c.restore();
  }
  // L’image n’est redessinée en continu que pendant la partie.
  (function image() {
    requestAnimationFrame(image);
    if (partie && !partie.finie && !enPause) dessiner();
  })();

  // ---------- Commandes ----------
  $('main').addEventListener('pointerdown', (e) => {
    const b = e.target.closest('.flacon');
    if (b) {
      e.preventDefault();
      lancerFlacon(b.dataset.v);
    }
  });
  $('main').addEventListener('click', (e) => {
    const b = e.target.closest('.flacon');
    if (b && e.detail === 0) lancerFlacon(b.dataset.v);
  });
  $('passer').onclick = passer;
  $('niveaux').onclick = (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    choisir(niveaux[b.dataset.n]);
    accueillir();
    $('niveaux').children[b.dataset.n].focus();
    dessiner();
  };
  $('suivant').onclick = () => {
    partie = null;
    choisir(niveaux[niveaux.indexOf(niveau) + 1]);
    $('bilan').hidden = true;
    $('accueil').hidden = false;
    accueillir();
    dessiner();
    $('aide').focus();
  };
  $('aide').onclick = lancer;
  // Un appui parti pour la dernière porte ne doit pas relancer la partie.
  $('encore').onclick = () => performance.now() - finA > 600 && lancer();
  // L’écran de pause est commun à tous les jeux (src/pause.js).
  let enPause = false;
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
    card: () => partie && !partie.finie && portes[partie.cible] && nomPorte(portes[partie.cible]),
    says: '#dit',
  });
  function quitter() {
    partie = null;
    enPause = false;
    montrerPause(false);
    musique.releasePad();
    $('pause').disabled = $('passer').disabled = true;
    $('distance').value = 1;
    accueillir();
    $('accueil').hidden = false;
    dessiner();
  }
  $('son').onclick = () => {
    muet = !muet;
    retenirSon(!muet);
    $('son').setAttribute('aria-pressed', String(!muet));
    if (audio) musique.bus.gain.setTargetAtTime(muet ? 0 : 0.62, audio.currentTime, 0.02);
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
    if (e.key === 'Escape') {
      e.preventDefault();
      pauser(!enPause);
      return;
    }
    if (enPause) return;
    // La position de la touche compte autant que son caractère (AZERTY sans Maj).
    const n = /^[1-9]$/.test(e.key) ? e.key : /^(?:Digit|Numpad)([1-9])$/.exec(e.code)?.[1];
    if (n && partie.main[n - 1]) {
      e.preventDefault();
      lancerFlacon(partie.main[n - 1]);
    } else if (e.key === 'Enter') {
      e.preventDefault();
      passer();
    }
  });
  function accueillir() {
    const n = sues(sauve);
    poserFlacons(calendrier);
    for (const b of $('main').children) b.disabled = true;
    annoncer('Chaque porte est un âge.');
    mesurer();
    $('nomNiveau').textContent = `Une vie · ${niveau.titre}`;
    $('niveaux').innerHTML = niveaux
      .map(
        (v, i) =>
          `<button type="button" data-n="${i}" aria-pressed="${v === niveau}">${v.nom}<small>${sues(lire(v))} / ${v.portes.length} sues</small></button>`,
      )
      .join('');
    reglerAide(niveau.cle, () => partie && !partie.finie && eclairer());
    $('reprise').textContent = !sauve.record
      ? ''
      : n === portes.length
        ? `Toutes les portes sont sues sans aide. Tempo actuel : ${tempos[sauve.tempo]} bpm.`
        : `Tu connais déjà ${n} porte${n > 1 ? 's' : ''} sur ${portes.length} sans aide.`;
  }
  accueillir();
}
