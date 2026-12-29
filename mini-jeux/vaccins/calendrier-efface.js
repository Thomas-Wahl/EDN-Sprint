'use strict';

{
  const $ = (id) => document.getElementById(id);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Les deux grilles ----------
  // Sources : calendrier des vaccinations 2026 et fiches relues de la banque du jeu. Mêmes âges et mêmes couleurs qu’« Une vie ».
  // col : [titre, unité, « pas … » pour une erreur, nom dit dans les messages, titre très court, titre court]. Les huit premières colonnes se jouent, les deux dernières sont des caractères.
  // bons : numéros des colonnes justes ; tolere : réponses ni justes ni fausses, avec leur explication.
  const mois = (n) => [n, 'mois', `pas à ${n} mois`, `${n} mois`],
    ans = (n) => [n, 'ans', `pas à ${n} ans`, `${n} ans`];
  const oublie = 'seulement si le vaccin de 65 ans a été oublié',
    enfant = 'possible de 2 à 17 ans, sans être recommandé à tous';
  const grilles = [
    {
      nom: 'Nourrisson',
      titre: 'Le nourrisson',
      dit: 'La gomme efface le calendrier. Remets chaque dose à son âge, puis dis si le vaccin est vivant et s’il est obligatoire.',
      bpm: 104,
      cols: [
        mois('2'),
        mois('3'),
        mois('4'),
        mois('5'),
        mois('6'),
        mois('11'),
        mois('12'),
        mois('16-18'),
        ['Vivant', '', 'pas un vaccin vivant', 'vivant', 'Viv.'],
        ['Obligatoire', '', 'recommandé, pas obligatoire', 'obligatoire', 'Obl.'],
      ],
      lignes: [
        {
          id: 'hexa',
          nom: 'Hexavalent',
          h: 190,
          bons: [0, 2, 5, 9],
          dit: 'À 2, 4 et 11 mois. Diphtérie, tétanos, polio, coqueluche, Haemophilus b et hépatite B.',
        },
        {
          id: 'pneumo',
          nom: 'Pneumocoque',
          h: 330,
          bons: [0, 2, 5, 9],
          dit: 'À 2, 4 et 11 mois, comme l’hexavalent. Une dose de plus à 3 mois chez le prématuré.',
        },
        {
          id: 'rota',
          nom: 'Rotavirus',
          h: 28,
          bons: [0, 1, 8],
          tolere: { 2: 'à 4 mois, seulement avec le vaccin en trois doses' },
          dit: 'À 2 et 3 mois, par la bouche. Vivant, recommandé.',
        },
        {
          id: 'menb',
          nom: 'Méningo B',
          h: 268,
          bons: [1, 3, 6, 9],
          dit: 'À 3, 5 et 12 mois. Obligatoire depuis 2025.',
        },
        {
          id: 'acwy',
          nom: 'Méningo ACWY',
          h: 225,
          bons: [4, 6, 9],
          dit: 'À 6 et 12 mois. Obligatoire depuis 2025.',
        },
        {
          id: 'ror',
          nom: 'ROR',
          h: 52,
          bons: [6, 7, 8, 9],
          dit: 'À 12 mois, puis entre 16 et 18 mois. Vivant.',
        },
      ],
      morceau: {
        id: 'calendrier',
        label: 'Le calendrier',
        style: 'Boîte à musique',
        key: 50,
        scale: [0, 2, 4, 5, 7, 9, 11],
        chords: [
          [0, 5, 3, 4],
          [0, 2, 3, 4],
        ],
        kick: 'x... .... x... ..x.',
        snare: '.... x... .... x...',
        hat: '..x. ..x. ..x. ..x.',
        bass: { synth: 'triangle', pattern: '0--- ..0. 4--- ....' },
        arp: 'bell',
        lead: 'triangle',
        stabs: false,
        melodies: [
          '4-..2-4. 7---6-4. 2-..4-2. 0-------',
          '7-..6-4. 2-..4-6. 7-6-4-2. 4-------',
          '0-2-4-.. 7-..4-.. 6-4-2-.. 0-------',
        ],
        bright: 4600,
      },
    },
    {
      nom: '6 ans et plus',
      titre: 'De 6 ans au grand âge',
      dit: 'La gomme efface le calendrier. Remets chaque dose à son âge, puis dis s’il revient chaque automne et s’il faut deux doses.',
      bpm: 110,
      // Personne sans facteur de risque, à jour de ses vaccins.
      cols: [
        ans('6'),
        ans('11-14'),
        ans('25'),
        ['Grossesse', '', 'pas pendant la grossesse', 'pendant la grossesse', 'Gr.'],
        ans('45'),
        ans('65'),
        ans('75'),
        ans('85'),
        ['Chaque automne', '', 'pas chaque automne', 'chaque automne', 'Aut.', 'Automne'],
        ['Deux doses', '', 'une seule dose à la fois', 'deux doses', '× 2', '2 doses'],
      ],
      lignes: [
        {
          id: 'dtcap',
          nom: 'dTcaP',
          h: 190,
          bons: [0, 1, 2, 3, 4, 5, 6, 7],
          dit: 'À 6 ans, 11 à 13 ans, 25, 45 et 65 ans, puis tous les 10 ans. À chaque grossesse, entre 20 et 36 SA.',
        },
        {
          id: 'hpv',
          nom: 'HPV',
          h: 300,
          bons: [1, 9],
          tolere: { 2: 'à 25 ans, seulement en rattrapage, jusqu’à 26 ans' },
          dit: 'Deux doses entre 11 et 14 ans. Rattrapage en trois doses de 15 à 26 ans.',
        },
        {
          id: 'acwy',
          nom: 'Méningo ACWY',
          h: 225,
          bons: [1],
          dit: 'Une dose entre 11 et 14 ans. Rattrapage jusqu’à 24 ans.',
        },
        {
          id: 'pneumo',
          nom: 'Pneumocoque',
          h: 330,
          bons: [5],
          tolere: { 6: oublie, 7: oublie },
          dit: 'Une seule dose, dès 65 ans.',
        },
        {
          id: 'zona',
          nom: 'Zona',
          h: 268,
          bons: [5, 9],
          tolere: { 6: oublie, 7: oublie },
          dit: 'Deux doses, une seule fois, dès 65 ans.',
        },
        {
          id: 'grippe',
          nom: 'Grippe',
          h: 35,
          bons: [3, 5, 6, 7, 8],
          tolere: { 0: enfant, 1: enfant },
          dit: 'Chaque automne dès 65 ans, et pendant la grossesse.',
        },
        {
          id: 'covid',
          nom: 'Covid-19',
          h: 160,
          bons: [3, 5, 6, 7, 8],
          tolere: { 9: 'une dose à l’automne, et une autre au printemps seulement dès 80 ans' },
          dit: 'Chaque automne dès 65 ans, et pendant la grossesse. Aussi au printemps dès 80 ans.',
        },
        {
          id: 'vrs',
          nom: 'VRS',
          h: 52,
          bons: [3, 6],
          tolere: {
            5: 'à 65 ans, seulement en cas de maladie cardiaque ou respiratoire',
            7: 'seulement si la dose de 75 ans a été oubliée',
          },
          dit: 'Une seule dose dès 75 ans, ou pendant la grossesse entre 32 et 36 SA.',
        },
      ],
      morceau: {
        id: 'calendrier-2',
        label: 'Le grand calendrier',
        style: 'House douce',
        key: 45,
        scale: [0, 2, 3, 5, 7, 8, 10],
        chords: [
          [0, 5, 2, 6],
          [3, 5, 0, 4],
        ],
        kick: 'x... x... x... x...',
        snare: '.... x... .... x...',
        hat: '..x. ..x. ..x. ..xx',
        bass: { synth: 'sub', pattern: '..0. ..0. ..0. .04.' },
        arp: 'pluck',
        lead: 'piano',
        stabs: false,
        melodies: [
          '4-..2-4. 7---6-4. 2-..4-2. 0-------',
          '7-6-4-.. 6-4-2-.. 4-2-0-.. 2-------',
          '0-..4-7. 6-..4-2. 4-..6-4. 2-0-----',
        ],
        bright: 5200,
      },
    },
  ];
  for (const g of grilles) for (const l of g.lignes) l.c = `hsl(${l.h} 83% 74%)`;
  // L’instrument de chaque ligne : [timbre, notes de l’accord, motif dans le temps, octave, volume].
  const instruments = [
    ['pluck', [0, 2], 'x..x', 12, 0.13],
    ['bell', [2], 'x...', 24, 0.09],
    ['square', [1, 2], '..xx', 12, 0.05],
    ['chip', [0, 1, 2, 3], 'xxxx', 24, 0.035],
    ['piano', [1, 2, 3], '..x.', 12, 0.1],
    ['supersaw', [3], 'x.x.', 12, 0.07],
    ['triangle', [2, 0], '.x.x', 24, 0.08],
    ['bell', [3, 1], '..x.', 24, 0.07],
  ];

  // ---------- Progression par grille ----------
  // etape 0 : quelques cases effacées ; etape 1 : tout effacé, puis seulement les lignes qui ne sont pas encore sues.
  // Aide coupée (interrupteur commun, navigation.js) : on commence à l’étape 1.
  const debute = () => aideActive && !sauve.etape[rang];
  const cle = 'edn-sprint-mini-vaccins-calendrier';
  let sauve = { etape: [0, 0], su: [{}, {}], erreurs: [{}, {}] };
  try {
    sauve = { ...sauve, ...JSON.parse(localStorage.getItem(cle)) };
  } catch {}
  function garder() {
    try {
      localStorage.setItem(cle, JSON.stringify(sauve));
    } catch {}
    noterBilan(
      'calendrier-efface',
      grilles.map((g, i) => [g.nom, sues(i), g.lignes.length]),
    );
  }
  let rang = 0,
    grille = grilles[0];
  const sues = (i) => grilles[i].lignes.filter((l) => sauve.su[i][l.id]).length;
  const terminee = (i) => sues(i) === grilles[i].lignes.length;
  const pluriel = (n, mot) => `${n} ${mot}${n > 1 ? 's' : ''}`;
  // Ce qui attend le joueur, dit sur l’accueil et sur le bouton du bilan.
  function suite() {
    const reste = grille.lignes.length - sues(rang);
    return debute()
      ? 'quelques cases effacées'
      : !reste || reste === grille.lignes.length
        ? 'tout effacer'
        : `refaire ${pluriel(reste, 'ligne')}`;
  }
  const majuscule = (t) => t[0].toUpperCase() + t.slice(1);

  // ---------- Musique : moteur du jeu principal ----------
  const theme = { motif: [0, 2, 1, 3, 0, 2, 3, 1], drive: [0, 2, 1, 3, 2, 3, 1, 2] };
  let audio,
    musique,
    voileSon,
    muet = sonCoupe();
  function ouvrirSon() {
    if (audio) return;
    audio = new (window.AudioContext || window.webkitAudioContext)();
    musique = new SprintMusic(audio);
    musique.bus.gain.value = muet ? 0 : 0.62;
    // Le passage de la gomme étouffe la musique, puis elle se rouvre.
    voileSon = audio.createBiquadFilter();
    voileSon.frequency.value = 18000;
    musique.pump.disconnect();
    musique.pump.connect(voileSon).connect(musique.bus);
  }
  function filtrer(ferme) {
    const f = voileSon.frequency,
      t = audio.currentTime;
    f.cancelScheduledValues(t);
    f.setTargetAtTime(ferme ? 380 : 18000, t, ferme ? 0.12 : 0.3);
  }
  // La grille est une boîte à rythmes : huit colonnes, huit temps, un instrument par ligne.
  const TEMPS = 4,
    TOUR = 8 * TEMPS;
  const energie = () => {
    if (partie.phase === 'gomme') return 0;
    if (partie.phase === 'lecture') return 2;
    if (partie.phase === 'finale') return 3;
    return 1 + Math.floor((partie.lignes.filter((l) => l.finie).length / partie.lignes.length) * 2);
  };
  function jouerPas(pas, t) {
    const duree = 15 / partie.bpm,
      colonne = Math.floor((pas % TOUR) / TEMPS),
      dans = pas % TEMPS;
    const e = musique.pulse(
      pas,
      duree,
      energie(),
      theme,
      grille.morceau,
      partie.phase === 'finale' ? 4 : 1,
      t,
    );
    if (e.drop) partie.drops.push(t);
    if (!dans) partie.tours.push({ t, colonne });
    if (partie.phase === 'gomme' || !musique.harmony) return;
    const [a, b, d] = musique.harmony,
      accord = [a, b, d, a + 12];
    partie.lignes.forEach((l, i) => {
      const [timbre, notes, motif, octave, volume] = instruments[i];
      if (!l.pleines.has(colonne) || motif[dans] !== 'x') return;
      const n = accord[notes[dans % notes.length]] + octave;
      musique.synth(timbre, n, t, duree * 1.5, volume, 'lead', grille.morceau.bright, true);
      // Les deux dernières colonnes changent le timbre de la ligne : une octave qui scintille, une basse qui la porte.
      if (l.pleines.has(8))
        musique.synth('bell', n + 12, t + duree / 2, 0.25, volume * 0.35, 'lead', 6000, true);
      if (l.pleines.has(9) && !dans) musique.synth('sub', a - 12, t, duree * 2, 0.05, 'bass');
    });
  }

  // ---------- Partie ----------
  let partie = null,
    finA = 0;
  const melange = (l) =>
    l
      .map((v) => [Math.random(), v])
      .sort((a, b) => a[0] - b[0])
      .map((x) => x[1]);
  const perdue = (id) => sauve.erreurs[rang]?.[id] > 1;
  const moitie = (v) => new Set(melange(v.bons).slice(0, Math.ceil(v.bons.length / 2)));
  // L’aide change pendant la partie : les lignes pas encore touchées gagnent ou perdent la moitié de leurs cases.
  function changerAide() {
    partie.premiere = debute();
    for (const l of partie.lignes) {
      const aidee = debute() || perdue(l.v.id);
      if (!l.jouee || l.finie || l.mis.size || l.faux.size || aidee === l.aidee) continue;
      l.aidee = aidee;
      l.efface = aidee ? moitie(l.v) : new Set(l.v.bons);
      l.pleines = new Set(l.v.bons.filter((x) => partie.phase !== 'jeu' || !l.efface.has(x)));
    }
    montrer();
  }
  // Les cases à effacer : la moitié de chaque ligne au premier passage, puis des lignes entières.
  function preparer() {
    const { lignes } = grille,
      su = sauve.su[rang],
      tout = terminee(rang);
    return lignes.map((v) => {
      // Deux erreurs de suite sur une ligne : la gomme n’en efface plus que la moitié, le temps de la retrouver.
      const aidee = debute() || perdue(v.id);
      const efface = aidee ? moitie(v) : new Set(!tout && su[v.id] ? [] : v.bons);
      return {
        v,
        aidee,
        efface,
        pleines: new Set(v.bons),
        mis: new Set(),
        faux: new Set(),
        neutres: new Set(),
        oublis: new Set(),
        finie: !efface.size,
        jouee: efface.size > 0,
      };
    });
  }
  async function lancer() {
    ouvrirSon();
    await holdClock(audio, false);
    const debut = audio.currentTime + 0.12;
    partie = {
      phase: 'lecture',
      premiere: debute(),
      bpm: grille.bpm,
      debut,
      pas: 0,
      lignes: preparer(),
      actif: -1,
      suite: 0,
      points: 0,
      tours: [],
      drops: [],
      finA: 0,
      verrou: 0,
    };
    musique.resetArrangement();
    filtrer(false);
    for (const e of ['accueil', 'bilan']) $(e).hidden = true;
    $('pause').disabled = false;
    dire('');
    montrer();
    if (!partie.premiere) gommer();
  }
  // ---------- La gomme ----------
  // Elle passe sur chaque ligne à effacer, une fois vers la droite, une fois vers la gauche.
  function gommer() {
    const lignes = partie.lignes.map((l, i) => i).filter((i) => partie.lignes[i].jouee);
    partie.phase = 'gomme';
    partie.gomme = {
      t0: audio.currentTime + 0.35,
      lignes,
      duree: Math.min(0.42, 2.4 / lignes.length),
    };
    filtrer(true);
    dire('');
    montrer();
  }
  function avancerGomme(t) {
    const { t0, lignes, duree } = partie.gomme,
      q = (t - t0) / duree,
      k = Math.floor(q);
    if (q < 0) return placer(0, lignes[0], 0);
    // Une case s’efface quand la gomme l’a dépassée.
    lignes.forEach((i, n) => {
      if (n > k) return;
      const l = partie.lignes[i],
        x = n < k ? 1 : q - k;
      for (const col of l.efface)
        if (l.pleines.has(col) && (n % 2 ? 1 - x <= (col + 0.5) / 10 : x >= (col + 0.5) / 10)) {
          l.pleines.delete(col);
          peindre(i, col);
          poussiere(caseDe(i, col), l.v.c);
          musique.hit(audio.currentTime + 0.005, 3200, 0.12, 0.1, 0.01, 900, 'fx');
        }
    });
    if (k < lignes.length) return placer(q - k, lignes[k], k);
    montrerGomme(false);
    partie.phase = 'jeu';
    filtrer(false);
    activer(partie.lignes.findIndex((l) => !l.finie));
    dire('Touche toutes ses cases, puis termine la ligne.', 'aide');
  }
  const petit = matchMedia('(max-width:700px) and (min-height:561px)');
  const montrerGomme = (oui) => $('gomme').toggleAttribute('hidden', !oui);
  function placer(x, ligne, k) {
    const r = $('grille').getBoundingClientRect(),
      a = caseDe(ligne, 0).getBoundingClientRect(),
      b = caseDe(ligne, 9).getBoundingClientRect();
    const y = a.top + a.height / 2 - r.top + (calme ? 0 : Math.sin(x * 26) * 3),
      s = k % 2 ? 1 - x : x;
    montrerGomme(true);
    $('gomme').style.transform =
      `translate(${a.left - r.left + s * (b.right - a.left) - (petit.matches ? 20 : 32)}px, ${y - (petit.matches ? 11 : 19)}px) rotate(-12deg)`;
  }

  // ---------- Réponses ----------
  const jouable = () => partie?.phase === 'jeu' && !enPause;
  function activer(i) {
    partie.actif = i;
    montrer();
  }
  const nomme = (col) => grille.cols[col][3];
  function poser(i, col) {
    if (!jouable()) return;
    const l = partie.lignes[i];
    if (l.finie) return;
    if (partie.actif !== i) activer(i);
    if (l.pleines.has(col) || l.faux.has(col) || l.neutres.has(col)) return;
    const { nom, c, tolere } = l.v;
    if (l.efface.has(col)) {
      l.pleines.add(col);
      l.mis.add(col);
      partie.points += 100 + 10 * partie.suite++;
      musique.sfx('right', l.mis.size - 1, l.efface.size + 1);
      const [timbre, notes, , octave, volume] = instruments[i],
        accord = musique.harmony;
      if (accord)
        musique.synth(
          timbre,
          accord[notes[0] % 3] + octave,
          audio.currentTime + 0.01,
          0.35,
          volume * 1.4,
          'fx',
          6000,
          true,
        );
      poussiere(caseDe(i, col), c);
      dire(`✓ ${nom} : ${nomme(col)}.`, 'oui');
    } else if (tolere?.[col]) {
      l.neutres.add(col);
      musique.sfx('select', 2);
      dire(`${nom} : ${tolere[col]}. Ne compte pas.`, 'neutre');
    } else {
      l.faux.add(col);
      partie.suite = 0;
      musique.sfx('wrong');
      dire(`✗ ${nom} : ${grille.cols[col][2]}.`, 'non');
    }
    peindre(i, col);
    mesurer();
  }
  function finirLigne() {
    if (!jouable() || audio.currentTime < partie.verrou) return;
    const i = partie.actif,
      l = partie.lignes[i],
      { nom, dit } = l.v;
    // Un appui de trop ne rend pas une ligne vide : il faut le confirmer.
    if (!l.mis.size && !l.faux.size && !l.neutres.size && !l.averti) {
      l.averti = true;
      dire('Aucune case touchée. Termine encore pour voir la réponse.', 'aide');
      return;
    }
    l.oublis = new Set([...l.efface].filter((col) => !l.pleines.has(col)));
    for (const col of l.oublis) l.pleines.add(col);
    l.finie = true;
    partie.verrou = audio.currentTime + 0.4;
    const juste = !l.oublis.size && !l.faux.size;
    if (juste) {
      partie.points += 200;
      musique.result('correct', 'step', partie.lignes.filter((x) => x.finie && x.jouee).length);
      dire(`✓ ${nom} complet. ${dit}`, 'oui', `✓ ${nom} complet.`);
    } else {
      partie.suite = 0;
      musique.sfx(l.oublis.size ? 'demote' : 'reveal');
      const quoi = `✗ ${nom} : ${l.oublis.size > 3 ? `${l.oublis.size} oublis` : l.oublis.size ? `oublié ${enListe([...l.oublis].sort((a, b) => a - b).map(nomme))}` : pluriel(l.faux.size, 'erreur')}.`;
      dire(`${quoi} ${dit}`, 'non', quoi);
    }
    for (let col = 0; col < 10; col++) peindre(i, col);
    if (juste && !calme)
      for (const col of l.pleines)
        caseDe(i, col).animate(
          [
            { transform: 'scale(1.14)', filter: 'brightness(1.6)' },
            { transform: 'none', filter: 'none' },
          ],
          { duration: 420, delay: col * 35, easing: 'ease-out' },
        );
    // La ligne suivante à remplir, en descendant puis en revenant en haut.
    const n = partie.lignes.length,
      suivante = Array.from({ length: n }, (_, k) => (i + 1 + k) % n).find(
        (k) => !partie.lignes[k].finie,
      );
    if (suivante !== undefined) activer(suivante);
    else {
      partie.phase = 'finale';
      partie.finA = audio.currentTime + (60 / partie.bpm) * 16;
      activer(-1);
    }
    mesurer();
  }
  const enListe = (l) => (l.length > 1 ? `${l.slice(0, -1).join(', ')} et ${l.at(-1)}` : l[0]);
  const propre = (l) => !l.oublis.size && !l.faux.size;

  // ---------- Affichage de la grille ----------
  const caseDe = (i, col) => $('grille').children[i + 1].children[col + 1];
  function etatDe(l, col) {
    if (!l) return ['', '', ''];
    if (l.oublis.has(col)) return ['oubli', 'oubli', 'oubliée'];
    if (l.mis.has(col)) return ['bon', '✓', 'juste'];
    if (l.faux.has(col)) return ['faux', '✗', 'fausse'];
    if (l.neutres.has(col)) return ['neutre', '~', 'ne compte pas'];
    if (l.pleines.has(col)) return ['donne', '', 'remplie'];
    return [l.finie ? '' : 'libre', '', 'vide'];
  }
  function habiller(b, l, i, col) {
    const [classe, signe, mot] = etatDe(l, col);
    b.className = `case ${classe}`;
    b.firstElementChild.textContent = signe;
    b.setAttribute('aria-label', `${grille.lignes[i].nom}, ${nomme(col)}${mot ? ` : ${mot}` : ''}`);
  }
  function peindre(i, col) {
    const l = partie?.lignes[i] ?? apercu(i);
    habiller(caseDe(i, col), l, i, col);
    if (partie?.actif === i) habiller($('pave').children[col], l, i, col);
  }
  // Sur l’accueil : le calendrier entier la première fois, ensuite seulement les lignes sues.
  function apercu(i) {
    const v = grille.lignes[i],
      rien = new Set();
    return {
      v,
      pleines: new Set(debute() || sauve.su[rang][v.id] ? v.bons : []),
      mis: rien,
      faux: rien,
      neutres: rien,
      oublis: rien,
      finie: true,
    };
  }
  function dresser() {
    const titre = ([t, u, , , court = t, moyen = t], col) =>
      `<span class="${col > 7 ? 'trait' : u ? '' : 'mot'}"><b data-court="${court}" data-moyen="${moyen}">${t.replace(' ', '<br>')}</b>${u ? `<small>${u}</small>` : ''}<kbd>${(col + 1) % 10}</kbd></span>`;
    $('grille').style.setProperty('--n', grille.lignes.length);
    $('grille').innerHTML =
      `<div class="rang entete"><span class="coin">${grille.cols[0][1]}</span>${grille.cols.map(titre).join('')}</div>` +
      grille.lignes
        .map(
          (v, i) =>
            `<div class="rang" data-i="${i}" style="--c:${v.c}"><button class="nom" type="button">${v.nom}</button>${grille.cols.map((_, col) => `<button class="case" type="button" data-col="${col}" tabindex="-1"><i></i></button>`).join('')}</div>`,
        )
        .join('');
    $('pave').innerHTML = grille.cols
      .map(
        ([t, u], col) =>
          `<button class="case" type="button" data-col="${col}"><i></i><span>${t}${u ? ` ${u}` : ''}</span></button>`,
      )
      .join('');
    montrer();
    taille();
  }
  // Tout découle de l’état de la partie : lignes, cases, pavé du téléphone, nom en cours et bouton.
  function montrer() {
    const phase = partie?.phase,
      a = partie?.actif ?? -1;
    grille.lignes.forEach((v, i) => {
      const r = $('grille').children[i + 1],
        l = partie?.lignes[i];
      r.classList.toggle('actif', a === i);
      r.classList.toggle('finie', Boolean(l?.finie));
      r.firstElementChild.disabled = phase !== 'jeu' || Boolean(l?.finie);
      r.firstElementChild.dataset.signe = l?.jouee && l.finie ? (propre(l) ? '✓' : '✗') : '';
      r.firstElementChild.classList.toggle('rate', Boolean(l?.jouee && l.finie && !propre(l)));
      for (let col = 0; col < 10; col++) {
        peindre(i, col);
        caseDe(i, col).disabled = phase !== 'jeu' || Boolean(l?.finie);
      }
    });
    $('grille').className = `grille ${phase ?? ''}`;
    $('pave').style.setProperty('--c', a >= 0 ? grille.lignes[a].c : '#8292af');
    for (const [col, b] of [...$('pave').children].entries()) {
      b.disabled = a < 0;
      if (a < 0) habiller(b, null, 0, col);
    }
    const sans = partie?.lignes.every((l) => !l.jouee || propre(l));
    $('nom').textContent =
      a >= 0
        ? grille.lignes[a].nom
        : phase === 'lecture'
          ? 'Le calendrier complet'
          : phase === 'finale'
            ? sans
              ? 'Calendrier complet, sans faute'
              : 'Le calendrier est reconstitué'
            : phase === 'gomme'
              ? 'La gomme passe…'
              : grille.titre;
    $('nom').style.color = a >= 0 ? grille.lignes[a].c : '';
    if (phase === 'lecture')
      dire('Regarde-le et écoute-le aussi longtemps que tu veux, puis efface.', 'aide');
    $('finir').innerHTML =
      `${phase === 'lecture' ? 'Effacer' : phase === 'finale' ? 'Voir le bilan' : 'Ligne finie'}<kbd>Entrée</kbd>`;
    $('finir').disabled = !phase || phase === 'gomme';
    mesurer();
  }
  function mesurer() {
    const l = partie?.lignes.filter((x) => x.jouee) ?? [],
      n = partie ? l.length : grille.lignes.length,
      faites = l.filter((x) => x.finie).length;
    $('mLignes').textContent = `${faites} / ${n}`;
    $('mSerie').textContent = partie?.suite ?? 0;
    $('mPoints').textContent = (partie?.points ?? 0).toLocaleString('fr-FR');
    $('avance').value = n ? faites / n : 0;
  }
  // Un texte trop long pour l’écran laisse la place à sa version courte : le bilan redit tout.
  function dire(texte, genre = '', court) {
    const r = $('retour');
    r.textContent = texte;
    r.className = genre;
    if (court && r.scrollHeight > r.clientHeight + 1) r.textContent = court;
  }

  // ---------- Horloge et dessin ----------
  function horloge() {
    if (!partie || partie.phase === 'bilan' || !audio) return;
    const t = audio.currentTime,
      pas = 15 / partie.bpm;
    while (partie.debut + partie.pas * pas < t + 0.12) {
      const quand = partie.debut + partie.pas * pas;
      if (quand > t - 0.05) jouerPas(partie.pas, Math.max(t, quand));
      partie.pas++;
    }
    if (partie.phase === 'gomme') avancerGomme(t);
    if (partie.phase === 'finale' && t > partie.finA) finir();
  }
  setInterval(horloge, 25);
  const toile = $('toile'),
    c = toile.getContext('2d');
  let L = 0,
    H = 0,
    colonnes = [],
    grains = [],
    eclat = 0;
  function taille() {
    const r = $('scene').getBoundingClientRect(),
      d = Math.min(2, devicePixelRatio || 1);
    L = r.width;
    H = r.height;
    if (!L || !H) return;
    toile.width = Math.round(L * d);
    toile.height = Math.round(H * d);
    c.setTransform(d, 0, 0, d, 0, 0);
    colonnes = Array.from({ length: 8 }, (_, col) => {
      const b = $('grille').children[0].children[col + 1].getBoundingClientRect();
      return [b.left - r.left, b.right - r.left];
    });
    dessiner();
  }
  function poussiere(b, couleur) {
    if (calme) return;
    const r = $('scene').getBoundingClientRect(),
      q = b.getBoundingClientRect();
    if (!q.width) return;
    for (let i = 0; i < 9; i++)
      grains.push({
        x: q.left - r.left + Math.random() * q.width,
        y: q.top - r.top + Math.random() * q.height,
        vx: (Math.random() - 0.5) * 90,
        vy: -30 - Math.random() * 70,
        t: performance.now(),
        c: couleur,
      });
  }
  const accent = (a) => `hsl(87 83% 77% / ${a})`;
  function dessiner() {
    c.clearRect(0, 0, L, H);
    // Le mur, le sol en perspective et le halo des temps forts, dans les tons du jeu.
    const g = c.createLinearGradient(0, 0, 0, H);
    g.addColorStop(0, 'hsl(87 53% 16%)');
    g.addColorStop(0.82, 'hsl(87 45% 8%)');
    g.addColorStop(1, 'hsl(87 50% 13%)');
    c.fillStyle = g;
    c.fillRect(0, 0, L, H);
    const sol = H * 0.86;
    c.strokeStyle = accent(0.2);
    c.lineWidth = 1;
    c.beginPath();
    for (let i = -9; i <= 9; i++) {
      c.moveTo(L / 2 + i * L * 0.055, sol);
      c.lineTo(L / 2 + i * L * 0.13, H);
    }
    for (const q of [0, 0.2, 0.52]) {
      c.moveTo(0, sol + (H - sol) * q);
      c.lineTo(L, sol + (H - sol) * q);
    }
    c.stroke();
    if (eclat > 0.01) {
      c.fillStyle = accent(0.16 * eclat);
      c.fillRect(0, 0, L, H);
    }
    const t = audio?.currentTime ?? 0;
    if (
      partie &&
      partie.phase !== 'bilan' &&
      partie.phase !== 'gomme' &&
      colonnes.length &&
      t >= partie.debut
    ) {
      // La tête de lecture : elle glisse d’une colonne à l’autre, dans le rythme.
      const q = ((t - partie.debut) / (15 / partie.bpm) / TEMPS) % 8,
        k = Math.floor(q),
        [x0, x1] = colonnes[k],
        x = x0 + (x1 - x0) * (q - k);
      const v = c.createLinearGradient(x - 90, 0, x, 0);
      v.addColorStop(0, accent(0));
      v.addColorStop(1, accent(0.24));
      const haut = $('grille').offsetTop,
        bas = haut + $('grille').offsetHeight;
      c.fillStyle = v;
      c.fillRect(
        Math.max(colonnes[0][0], x - 90),
        haut,
        x - Math.max(colonnes[0][0], x - 90),
        bas - haut,
      );
      c.fillStyle = accent(0.95);
      c.fillRect(x - 1.5, haut, 3, bas - haut);
    }
    const now = performance.now();
    grains = grains.filter((p) => now - p.t < 650);
    for (const p of grains) {
      const s = (now - p.t) / 1000;
      c.globalAlpha = 1 - s / 0.65;
      c.fillStyle = p.c;
      c.fillRect(p.x + p.vx * s, p.y + p.vy * s + 160 * s * s, 4, 4);
    }
    c.globalAlpha = 1;
  }
  function image() {
    requestAnimationFrame(image);
    if (!partie || partie.phase === 'bilan' || enPause) return;
    const t = audio.currentTime;
    while (partie.tours[0]?.t <= t) {
      const { colonne } = partie.tours.shift();
      if (!calme && partie.phase !== 'gomme')
        partie.lignes.forEach(
          (l, i) =>
            l.pleines.has(colonne) &&
            caseDe(i, colonne).firstElementChild.animate([{ opacity: 1 }, { opacity: 0 }], {
              duration: 380,
              pseudoElement: '::after',
              easing: 'ease-out',
            }),
        );
    }
    while (partie.drops[0] <= t) {
      partie.drops.shift();
      eclat = 1;
      if (partie.phase === 'finale')
        feliciter(
          partie.lignes.every((l) => !l.jouee || propre(l)) ? 'Sans faute' : 'Tout est en place',
        );
    }
    eclat *= 0.94;
    dessiner();
  }
  requestAnimationFrame(image);
  function feliciter(texte) {
    const b = $('bravo');
    b.textContent = texte;
    b.className = '';
    void b.offsetWidth;
    b.className = 'vu';
  }

  // ---------- Bilan ----------
  function finir() {
    partie.phase = 'bilan';
    partie.actif = -1;
    const jouees = partie.lignes.filter((l) => l.jouee),
      justes = jouees.filter(propre).length,
      n = grille.lignes.length,
      avant = terminee(rang),
      premier = partie.premiere;
    sauve.etape[rang] = 1;
    if (!premier)
      for (const l of jouees) {
        const { id } = l.v,
          erreurs = (sauve.erreurs[rang] ??= {});
        sauve.su[rang][id] = propre(l) && !l.aidee;
        // Réussie à moitié effacée, la ligne se retente en entier ; réussie en entier, elle est acquise.
        erreurs[id] = !propre(l) ? Math.min(2, (erreurs[id] ?? 0) + 1) : l.aidee ? 1 : 0;
      }
    garder();
    musique.releasePad();
    const fini = terminee(rang),
      parfait = justes === jouees.length;
    if (parfait) musique.jingle('promote', fini ? 2 : 0);
    $('titre').textContent =
      fini && !avant
        ? 'Grille terminée'
        : parfait
          ? 'Sans faute'
          : `${pluriel(justes, 'ligne')} sur ${jouees.length} sans faute`;
    $('texte').textContent =
      `${partie.points.toLocaleString('fr-FR')} points. ` +
      (premier
        ? 'La prochaine fois, la gomme efface tout.'
        : fini
          ? `Les ${n} vaccins sont sus.`
          : `${pluriel(sues(rang), 'vaccin')} sur ${n} ${sues(rang) > 1 ? 'sont sus' : 'su'}. La gomme n’efface plus que les autres.`);
    $('carnet').innerHTML = [...jouees]
      .sort((a, b) => propre(a) - propre(b))
      .map((l) => {
        const de = (s) => enListe([...s].sort((a, b) => a - b).map(nomme));
        return (
          `<li class="${propre(l) ? 'ok' : 'non'}"><b>${propre(l) ? '✓' : '✗'} ${l.v.nom}</b>` +
          (l.oublis.size ? `<span class="faute">Oublié : ${de(l.oublis)}.</span>` : '') +
          (l.faux.size ? `<span class="faute">En trop : ${de(l.faux)}.</span>` : '') +
          `<span>${l.v.dit}</span></li>`
        );
      })
      .join('');
    $('encore').textContent = majuscule(suite());
    $('autre').textContent = `Grille « ${grilles[1 - rang].nom} »`;
    // Grille terminée : l’autre passe devant, tant qu’elle n’est pas terminée elle aussi.
    const [un, deux] = fini && !terminee(1 - rang) ? ['autre', 'encore'] : ['encore', 'autre'];
    $(un).className = 'primary';
    $(deux).className = '';
    $(un).after($(deux));
    $('pause').disabled = true;
    $('bilan').hidden = false;
    $('bilan').scrollTop = 0;
    finA = performance.now();
    $(un).focus({ preventScroll: true });
  }

  // ---------- Commandes ----------
  const appui = (el, f) => {
    el.addEventListener('pointerdown', (e) => {
      if (e.button === 0) {
        e.preventDefault();
        f(e);
      }
    });
    el.addEventListener('click', (e) => {
      if (e.detail === 0) f(e);
    });
  };
  appui($('grille'), (e) => {
    const r = e.target.closest('.rang[data-i]'),
      b = e.target.closest('.case');
    if (!r || !jouable()) return;
    const i = Number(r.dataset.i);
    if (partie.lignes[i].finie) return;
    // Au doigt, toucher une autre ligne la choisit sans répondre : on ne se trompe pas de ligne par accident.
    if (!b || petit.matches || (e.pointerType && e.pointerType !== 'mouse' && partie.actif !== i)) {
      if (partie.actif !== i) activer(i);
      return;
    }
    poser(i, Number(b.dataset.col));
  });
  appui($('pave'), (e) => {
    const b = e.target.closest('.case');
    if (b && jouable()) poser(partie.actif, Number(b.dataset.col));
  });
  function valider() {
    if (!partie || enPause) return;
    if (partie.phase === 'lecture' && audio.currentTime > partie.debut + 0.4) gommer();
    else if (partie.phase === 'jeu') finirLigne();
    else if (partie.phase === 'finale' && audio.currentTime > partie.verrou + 0.3) finir();
  }
  appui($('finir'), valider);
  $('niveaux').onclick = (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    choisir(Number(b.dataset.n));
    $('niveaux').children[rang].focus();
  };
  function choisir(i) {
    rang = i;
    grille = grilles[i];
    partie = null;
    dresser();
    accueillir();
  }
  $('jouer').onclick = lancer;
  $('encore').onclick = () => performance.now() - finA > 600 && lancer();
  $('autre').onclick = () => {
    if (performance.now() - finA < 600) return;
    choisir(1 - rang);
    lancer();
  };
  // L’écran de pause est commun à tous les jeux (src/pause.js).
  let enPause = false;
  const montrerPause = createPauseScreen($('scene'), {
    resume: () => pauser(false),
    quit: quitter,
    button: $('pause'),
  });
  function pauser(oui) {
    if (!partie || partie.phase === 'bilan' || oui === enPause) return;
    enPause = oui;
    montrerPause(oui);
    holdClock(audio, oui);
  }
  $('pause').onclick = () => pauser(!enPause);
  // Le drapeau et sa fiche sont communs à tous les jeux (src/retours.js).
  createFeedback({
    place: document.querySelector('.controls'),
    pause: pauser,
    card: () => partie?.lignes[partie.actif]?.v.nom,
    says: '#dit',
  });
  function quitter() {
    partie = null;
    enPause = false;
    montrerPause(false);
    musique.releasePad();
    $('pause').disabled = true;
    montrerGomme(false);
    $('accueil').hidden = false;
    dire('');
    montrer();
    accueillir();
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
    const touche = e.key.toLowerCase();
    if (touche === 'f') {
      e.preventDefault();
      pleinEcran();
      return;
    }
    if (!partie || partie.phase === 'bilan') return;
    if (touche === 'escape') {
      e.preventDefault();
      pauser(!enPause);
      return;
    }
    if (enPause) return;
    if (touche === 'enter') {
      e.preventDefault();
      valider();
      return;
    }
    if (partie.phase !== 'jeu') return;
    // 1 à 9 puis 0 : les dix colonnes de la ligne en cours. La position compte autant que le caractère (AZERTY).
    const n = /^\d$/.test(e.key) ? e.key : /^(?:Digit|Numpad)(\d)$/.exec(e.code)?.[1];
    if (n) {
      e.preventDefault();
      poser(partie.actif, (Number(n) + 9) % 10);
      return;
    }
    const pas = { arrowdown: 1, arrowup: -1 }[touche],
      total = partie.lignes.length;
    if (!pas) return;
    e.preventDefault();
    for (let k = 1, i = partie.actif; k <= total; k++) {
      i = (i + pas + total) % total;
      if (!partie.lignes[i].finie) {
        activer(i);
        break;
      }
    }
  });
  function accueillir() {
    // Avec ou sans aide, ce n’est pas le même départ : le calendrier derrière l’écran le montre.
    reglerAide(`${cle}-${rang}`, () => {
      if (!partie) choisir(rang);
      else if (partie.phase === 'bilan') $('encore').textContent = majuscule(suite());
      else changerAide();
    });
    $('nomNiveau').textContent = `${grille.titre} : ${suite()}`;
    $('niveaux').innerHTML = grilles
      .map(
        (v, i) =>
          `<button type="button" data-n="${i}" aria-pressed="${i === rang}">${v.nom}<small>${sues(i)} / ${v.lignes.length} vaccins sus</small></button>`,
      )
      .join('');
    $('reprise').textContent = grille.dit;
  }
  new ResizeObserver(taille).observe($('scene'));
  dresser();
  accueillir();
}
