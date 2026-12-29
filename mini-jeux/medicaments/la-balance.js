'use strict';

{
  const $ = (id) => document.getElementById(id);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Contenu : famille « Douleur et inflammation » (objectifs 330-01, 330-16 et 330-17) ----------
  // Couleur, pictogramme et motifs d’arpège viennent de la matière du jeu principal (data/themes.js).
  const matiere = 'rhumato',
    theme = themes[matiere],
    crans = 12; // graduations de la règle, les mêmes aux deux niveaux

  // Cartes : [clé, médicament, voie écrite sur la boîte, doses, phrase à retenir, marques à montrer].
  // Une dose : [texte, équivalent en mg] ; un second nombre quand les tables donnent deux valeurs.
  const niveaux = [
    {
      cle: 'edn-sprint-mini-balance',
      nom: 'Opioïdes',
      quoi: 'Équilibre avec de la morphine par la bouche',
      accueil: 'Un comprimé vaut 10 mg de morphine.',
      depart:
        'Combien de morphine par la bouche pour le même effet ? Pose le doigt sur la règle, relâche : c’est pesé.',
      pas: 10,
      unite: 'de morphine<br>par la bouche, par jour',
      reference: 'de morphine par la bouche',
      tempos: [96, 100, 104, 108],
      cartes: [
        [
          'morphineSC',
          'Morphine',
          'sous la peau, par jour',
          [
            ['10 mg', 20],
            ['20 mg', 40],
            ['30 mg', 60],
            ['50 mg', 100],
          ],
          'Sous la peau, la morphine est deux fois plus forte que par la bouche.',
          [],
          'Morphine sous la peau',
        ],
        [
          'morphineIV',
          'Morphine',
          'dans la veine, par jour',
          [
            ['10 mg', 30],
            ['20 mg', 60],
            ['30 mg', 90],
            ['40 mg', 120],
          ],
          'Dans la veine, la morphine est trois fois plus forte que par la bouche.',
          [],
          'Morphine dans la veine',
        ],
        [
          'oxycodone',
          'Oxycodone',
          'par la bouche, par jour',
          [
            ['10 mg', 20],
            ['20 mg', 40],
            ['30 mg', 60],
            ['40 mg', 80],
            ['60 mg', 120],
          ],
          'L’oxycodone est deux fois plus forte que la morphine.',
        ],
        [
          'hydromorphone',
          'Hydromorphone',
          'par la bouche, par jour',
          [
            ['4 mg', 30],
            ['8 mg', 60],
            ['16 mg', 120],
          ],
          'L’hydromorphone est 7,5 fois plus forte que la morphine : 4 mg pour 30 mg.',
        ],
        [
          'fentanyl',
          'Fentanyl',
          'en patch de 72 heures',
          [
            ['12 µg/h', 30],
            ['25 µg/h', 60],
            ['50 µg/h', 120],
          ],
          'Le repère : un patch de 25 µg/h pour 60 mg de morphine par jour.',
          ['DUROGESIC'],
        ],
      ],
      conseil:
        'Ce sont des repères : pour changer d’opioïde, on se sert d’une table de conversion et on commence plus bas.',
    },
    {
      cle: 'edn-sprint-mini-balance-2',
      nom: 'Corticoïdes',
      quoi: 'Équilibre avec de la prednisone',
      accueil: 'Un comprimé vaut 5 mg de prednisone.',
      depart:
        'Combien de prednisone pour la même action sur l’inflammation ? Pose le doigt sur la règle, relâche : c’est pesé.',
      pas: 5,
      unite: 'de prednisone<br>par jour',
      reference: 'de prednisone',
      tempos: [104, 108, 112, 116],
      cartes: [
        [
          'hydrocortisone',
          'Hydrocortisone',
          'par jour',
          [
            ['20 mg', 5],
            ['40 mg', 10],
            ['100 mg', 25],
            ['200 mg', 50],
          ],
          'L’hydrocortisone est quatre fois moins forte que la prednisone : 20 mg pour 5 mg.',
        ],
        [
          'prednisolone',
          'Prednisolone',
          'par jour',
          [
            ['10 mg', 10],
            ['20 mg', 20],
            ['40 mg', 40],
            ['60 mg', 60],
          ],
          'Un pour un : la prednisolone est la forme active de la prednisone.',
        ],
        [
          'methylprednisolone',
          'Méthylprednisolone',
          'par jour',
          [
            ['4 mg', 5],
            ['16 mg', 20],
            ['32 mg', 40],
            ['48 mg', 60],
          ],
          'La méthylprednisolone est un peu plus forte : 4 mg pour 5 mg.',
        ],
        [
          'betamethasone',
          'Bétaméthasone',
          'par jour',
          [
            ['1,5 mg', 10],
            ['3 mg', 20],
            ['6 mg', 40],
          ],
          'La bétaméthasone est près de sept fois plus forte : 0,75 mg pour 5 mg.',
        ],
        [
          'dexamethasone',
          'Dexaméthasone',
          'par jour',
          [
            ['1,5 mg', 10, 15],
            ['3 mg', 20, 25],
            ['6 mg', 40, 50],
          ],
          'La dexaméthasone est sept à huit fois plus forte : 0,75 mg ou un peu moins pour 5 mg.',
        ],
      ],
      conseil: 'Dexaméthasone et bétaméthasone ne retiennent presque pas le sel.',
    },
  ];
  for (const n of niveaux)
    n.cartes = n.cartes.map(([classe, medicament, voie, doses, retenir, marques, nom]) => ({
      classe,
      medicament,
      voie,
      doses,
      retenir,
      marques,
      nom: nom ?? medicament,
    }));

  // ---------- Progression par niveau : « su » vaut 1 quand deux doses sont trouvées sans aide ni faute ----------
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
      'la-balance',
      niveaux.map((n) => [n.nom, sues(n, lire(n)), n.cartes.length]),
    );
  }

  // ---------- Musique ----------
  // Deux morceaux propres à ce jeu. Tant que la balance penche, la musique penche aussi, d’un côté du casque ;
  // elle revient au centre quand les plateaux s’équilibrent, et tout s’ouvre au drop.
  const morceaux = [
    // Trip-hop : un balancier lent, basse d’un pied sur l’autre.
    {
      id: 'balance-fleau',
      key: 40,
      scale: [0, 2, 3, 5, 7, 8, 10],
      swing: 0.18,
      kick: 'x... ..x. ..x. ....',
      snare: '.... x... .... x..x',
      hat: 'x.x. x.xx x.x. x.x.',
      bass: { synth: 'sub', pattern: '0--- ..4. 0--- 2.4.' },
      arp: 'pluck',
      lead: 'piano',
      bright: 4300,
      pianoChords: true,
      chords: [
        [0, 5, 3, 4],
        [0, 2, 5, 4],
      ],
      melodies: [
        '4--- 2.0. 4--- 2.0. 5--- 4.2. 3--- ....',
        '0.2. 4... 7.6. 4... 0.2. 5... 4.3. 2---',
        '7--- ..5. 4--- ..2. 3--- ..4. 0--- ....',
      ],
    },
    // Swing électronique : une charleston sautillante, une basse qui marche d’un plateau à l’autre.
    {
      id: 'balance-contrepoids',
      key: 45,
      scale: [0, 2, 3, 5, 7, 9, 10],
      swing: 0.28,
      kick: 'x... x... x... x...',
      snare: '.... x... .... x...',
      hat: 'x..x x..x x..x x.xx',
      bass: { synth: 'pluck', pattern: '0... 4... 2... 4.3.' },
      arp: 'bell',
      lead: 'square',
      bright: 5000,
      stabs: true,
      chords: [
        [0, 3, 1, 4],
        [5, 3, 1, 4],
      ],
      melodies: [
        '4.24 ..0. 4.24 ..6. 5.35 ..1. 4--- ....',
        '..7. 6.4. ..5. 4.2. ..4. 2.1. 0--- ..0.',
        '0.24 7... 0.24 6... 0.13 5... 4.2. 0---',
      ],
    },
  ];
  niveaux.forEach((n, i) => (n.morceau = morceaux[i]));

  const volume = 0.5,
    sourd = 1500, // coupure du filtre tant que rien n’est pesé, en hertz
    ouvert = 18000;
  let audio,
    musique,
    voile,
    cote,
    muet = sonCoupe();
  function ouvrirSon() {
    if (audio) return;
    audio = new (window.AudioContext || window.webkitAudioContext)();
    musique = new SprintMusic(audio);
    musique.bus.gain.value = muet ? 0 : volume;
    voile = audio.createBiquadFilter();
    voile.frequency.value = ouvert;
    cote = audio.createStereoPanner();
    musique.pump.disconnect();
    musique.pump.connect(voile).connect(cote).connect(musique.bus);
  }
  const pencherSon = (p, t) => cote.pan.setTargetAtTime(p, t, 0.12);
  function filtrer(hz, t) {
    voile.frequency.cancelScheduledValues(t);
    voile.frequency.setTargetAtTime(hz, t, 0.06);
  }
  function jouerPas(pas, t) {
    const e = musique.pulse(
      pas,
      15 / partie.bpm,
      partie.carte ? 3 : 1,
      theme,
      niveau.morceau,
      1,
      t,
    );
    if (e.drop) partie.drops.push(t);
  }
  // Chaque graduation est une note : plus la charge est lourde, plus elle est grave.
  function noteDe(cran, fort = 1) {
    const t = audio.currentTime + 0.01,
      midi = scaleNote(niveau.morceau, crans - cran) + 24;
    musique.synth('bell', midi, t, 0.22, 0.09 * fort, 'fx', 5000, false);
  }
  function accordJuste() {
    const pas = 15 / partie.bpm,
      t = audio.currentTime + 0.01,
      quand = partie.debut + Math.ceil((t - partie.debut) / pas) * pas;
    [0, 2, 4].forEach((degre, i) => {
      const midi = scaleNote(niveau.morceau, degre) + 24;
      musique.synth('bell', midi, quand + i * pas, pas * 4, 0.12, 'fx', 5000, false);
      musique.synth('triangle', midi - 12, quand + i * pas, pas * 3, 0.08, 'fx');
    });
  }

  // ---------- Partie ----------
  const mesuresAvantDrop = 6, // une quinzaine de secondes pour peser
    besoin = 2; // doses à trouver sans aide pour qu’un médicament soit su
  let partie = null,
    enPause = false,
    finA = 0;
  const temps = () => 60 / partie.bpm;
  const auHasard = (liste) =>
    liste
      .map((x) => [Math.random(), x])
      .sort((a, b) => a[0] - b[0])
      .map((x) => x[1]);
  // Deux doses différentes par médicament, jamais deux fois de suite le même.
  function melanger(cartes) {
    const reste = auHasard(
        cartes.flatMap((x) =>
          auHasard(x.doses)
            .slice(0, besoin)
            .map((dose) => ({ x, dose })),
        ),
      ),
      file = [];
    while (reste.length) {
      const i = Math.max(
        0,
        reste.findIndex((c) => c.x !== file.at(-1)?.x),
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
      trouvees: {}, // doses trouvées sans aide, par médicament
      vues: new Set(),
      ratees: new Set(),
      drops: [],
      serie: 0,
      points: 0,
      finie: false,
    };
    musique.resetArrangement();
    filtrer(sourd, audio.currentTime);
    pencherSon(0, audio.currentTime);
    vider();
    $('accueil').hidden = $('bilan').hidden = true;
    $('pause').disabled = false;
    dire(sauve.aide ? 'Si tu hésites, la bonne graduation s’allume.' : niveau.accueil);
    mesurer();
  }
  // Appelée au moment de programmer chaque mesure : change de carte, ou lance le drop.
  function mesure(n, quand) {
    const a = partie.carte;
    if (n === partie.change) suivante(n, quand);
    else if (a && n === a.drop) {
      a.sonne = quand;
      filtrer(ouvert, quand);
      pencherSon(0, quand);
    }
  }
  function suivante(n, quand) {
    const c = partie.file.shift();
    musique.buildBar = musique.dropBar = null;
    lacher();
    if (!c) {
      finir();
      return;
    }
    const { x, dose } = c,
      [texte, ...justes] = dose;
    partie.carte = {
      x,
      dose,
      texte,
      justes, // en mg ; le premier est celui que le jeu montre
      etat: '', // juste, faux ou montre
      reponse: 0, // en mg, ce qui a été posé
      fautes: 0,
      debut: quand,
      libre: quand + 0.15, // un appui parti pour la carte précédente ne compte pas
      drop: n + mesuresAvantDrop,
      sonne: 0,
      revele: false,
      corrige: 0,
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
    musique.buildBar = n + mesuresAvantDrop - 1;
    musique.dropBar = n + mesuresAvantDrop;
    filtrer(sourd, quand);
    pencherSon(-0.75, quand);
    vider();
    emballer(partie.carte);
    dire(`${x.medicament}, ${texte} ${x.voie} : ça pèse combien ?`);
  }
  // Une réponse : la charge posée sur le plateau de droite, en graduations.
  function repondre(cran) {
    const a = partie?.carte;
    if (!a || enPause || a.sonne || a.etat || partie.finie || cran < 1) return;
    const t = audio.currentTime;
    if (t < a.libre) return;
    const mg = cran * niveau.pas;
    a.reponse = mg;
    eteindre();
    if (a.justes.includes(mg)) {
      poser(mg, 'juste');
      accordJuste();
      pencherSon(0, t);
      dire(`✓ ${mg} mg ${niveau.reference}. ${a.x.retenir}`, 'oui');
      sonner();
    } else {
      a.fautes++;
      partie.serie = 0;
      poser(mg, 'faux');
      musique.sfx('wrong');
      const lourd = mg > a.justes.at(-1);
      pencherSon(lourd ? 0.75 : -0.75, t);
      a.corrige = t + 1.6;
      dire(`✗ Trop ${lourd ? 'lourd' : 'léger'}, il faut ${a.justes[0]} mg. ${a.x.retenir}`, 'non');
      mesurer();
    }
  }
  // C’est pesé : le drop part dès la mesure suivante.
  function sonner() {
    const a = partie.carte,
      n = Math.ceil(partie.pas / 16);
    if (a.sonne || n >= a.drop) return;
    a.drop = musique.dropBar = n;
    musique.buildBar = null;
    const reste = partie.debut + n * 16 * (15 / partie.bpm) - audio.currentTime;
    if (reste > 0.5) musique.riser(audio.currentTime, reste);
  }
  // Au drop : la carte est notée ; sans réponse, le jeu pose lui-même la bonne charge.
  function reveler() {
    const a = partie.carte,
      { classe } = a.x,
      bon = a.etat === 'juste';
    a.revele = true;
    lacher();
    eteindre();
    if (!bon) {
      if (!a.etat) dire(`✗ Il fallait ${a.justes[0]} mg. ${a.x.retenir}`, 'non');
      a.corrige = 0;
      poser(a.justes[0], 'montre');
    }
    if (!calme) {
      $('scene').classList.remove('drop');
      void $('scene').offsetWidth;
      $('scene').classList.add('drop');
    }
    // Trois mesures pour lire une correction, deux quand tout est bon.
    partie.change = a.drop + (bon && !a.essai ? 2 : 3);
    if (bon) {
      partie.serie++;
      partie.points +=
        (a.aidee ? 50 : 100) +
        Math.round(Math.max(0, mesuresAvantDrop - (a.sonne - a.debut) / (temps() * 4))) * 25 +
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
    // Il manque une dose trouvée sans aide : le médicament revient, avec une autre dose si possible.
    const trouvees = partie.trouvees[classe] ?? 0,
      prevues = partie.file.filter((c) => c.x === a.x);
    if (trouvees + prevues.length < besoin) {
      const autres = a.x.doses.filter((d) => d !== a.dose && !prevues.some((c) => c.dose === d)),
        dose = auHasard(autres.length ? autres : a.x.doses)[0];
      let place = Math.min(partie.file.length, 3);
      while (partie.file[place - 1]?.x === a.x || partie.file[place]?.x === a.x) place++;
      partie.file.splice(place, 0, { x: a.x, dose });
    }
    if (trouvees >= besoin && !partie.ratees.has(classe)) sauve.su[classe] = 1;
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
      suite = `${ratees.length > 1 ? 'Ceux-ci ne sont pas encore sus : pèse-les' : 'Celui-ci n’est pas encore su : pèse-le'} du premier coup au prochain passage.${ralentir(sauve, niveau.tempos, ratees.length, n)}`;
    else if (sauve.tempo < niveau.tempos.length - 1) {
      sauve.tempo++;
      suite = `Le tempo passe de ${partie.bpm} à ${niveau.tempos[sauve.tempo]}.`;
    } else suite = 'C’est le tempo maximal : ce niveau est terminé.';
    garder();
    filtrer(ouvert, audio.currentTime);
    musique.releasePad();
    if (!ratees.length) musique.jingle('promote', sauve.tempo);
    $('titre').textContent = ratees.length
      ? `${n - ratees.length} pesées sur ${n} du premier coup`
      : 'Équilibre parfait';
    $('texte').textContent =
      `${partie.points.toLocaleString('fr-FR')} points${record ? ', ton record' : ''}. ${suite}`;
    $('revoir').innerHTML = ratees.map((x) => `<li><b>✗ ${x.nom}</b> : ${x.retenir}</li>`).join('');
    $('carnet').innerHTML = cartes
      .map((x) => {
        const [texte, mg] = x.doses[1],
          rate = partie.ratees.has(x.classe);
        return `<tr><th><span class="${rate ? 'rate">✗' : 'su">✓'} ${x.nom}</span></th><td>${texte} = ${mg} mg ${niveau.reference}</td></tr>`;
      })
      .join('');
    $('conseil').textContent = niveau.conseil;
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
    } else if (a.corrige && t >= a.corrige) {
      // La charge fausse laisse la place à la bonne.
      a.corrige = 0;
      poser(a.justes[0], 'montre');
      pencherSon(0, t);
      sonner();
    } else if ((a.essai || a.perdue) && !a.etat && !a.aidee && t >= a.secours) {
      a.aidee = true;
      $('crans').children[a.justes[0] / niveau.pas].classList.add('guide');
    }
    const fin = partie.debut + a.drop * 16 * pas;
    $('distance').value = a.sonne ? 0 : Math.max(0, Math.min(1, (fin - t) / (fin - a.debut)));
  }
  setInterval(horloge, 25);

  // ---------- Règle et charges ----------
  function graduer() {
    $('crans').innerHTML = Array.from(
      { length: crans + 1 },
      (_, i) => `<span style="--i: ${i}">${i * niveau.pas}</span>`,
    ).join('');
    $('regle').setAttribute('aria-valuemax', crans * niveau.pas);
    $('unite').innerHTML = niveau.unite;
  }
  let vise = 0; // graduation sous le doigt ou choisie au clavier
  function viser(cran) {
    vise = cran;
    const mg = cran * niveau.pas;
    $('regle').style.setProperty('--v', cran);
    $('regle').setAttribute('aria-valuenow', mg);
    $('regle').setAttribute('aria-valuetext', `${mg} mg ${niveau.reference}`);
    charger(mg);
  }
  // Pose les comprimés sur le plateau de droite, le nombre au-dessus.
  function charger(mg) {
    $('poids').textContent = mg ? `${mg} mg` : '?';
    const n = mg / niveau.pas,
      pile = $('pile');
    while (pile.children.length > n) pile.lastChild.remove();
    while (pile.children.length < n) pile.append(document.createElement('i'));
    // Les piles montent d’en bas : la rangée 1 est posée sur le plateau.
    [...pile.children].forEach((e, i) => {
      e.style.gridRow = `${-2 - Math.floor(i / 3)}`;
      e.style.gridColumn = `${(i % 3) + 1}`;
    });
  }
  // Pose l’état de la pesée : juste en vert ✓, faux en rouge ✗, montré par le jeu en bleu.
  function poser(mg, genre) {
    partie.carte.etat = genre;
    viser(mg / niveau.pas);
    for (const e of [$('regle'), $('contrepoids')]) {
      e.classList.remove('juste', 'faux', 'montre');
      e.classList.add(genre);
    }
    $('poids').textContent = `${{ juste: '✓ ', faux: '✗ ', montre: '' }[genre]}${mg} mg`;
  }
  function vider() {
    for (const e of [$('regle'), $('contrepoids')]) e.classList.remove('juste', 'faux', 'montre');
    $('scene').classList.remove('drop');
    eteindre();
    viser(0);
  }
  function eteindre() {
    for (const e of $('crans').children) e.classList.remove('guide');
  }
  // La boîte : formule, dose et voie, nom, puis noms commerciaux à la taille de leur fréquence.
  function emballer({ x, texte }) {
    const b = $('boite');
    $('dose').textContent = texte;
    $('voie').textContent = x.voie;
    ecrireBoite($('dci'), $('noms'), x.medicament);
    if (x.marques) {
      for (const e of [...$('noms').children])
        if (!x.marques.includes(e.firstChild.data)) e.remove();
      ajusterBoite($('dci'), $('noms'));
    }
    $('formule').setAttribute('aria-label', `Formule développée : ${x.medicament}`);
    cadrer();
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
    const n = Object.values(partie?.trouvees ?? {}).filter((v) => v >= besoin).length;
    $('mSues').textContent = `${n} / ${niveau.cartes.length}`;
    $('mSerie').textContent = partie?.serie ?? 0;
    $('mTempo').textContent = partie?.bpm ?? niveau.tempos[sauve.tempo];
  }
  const dire = (texte, genre = '') => {
    $('dit').textContent = lier(texte);
    $('dit').className = genre;
  };

  // ---------- Dessin : la scène, puis la balance ----------
  const toile = $('toile'),
    c = toile.getContext('2d'),
    f = $('formule').getContext('2d');
  const teinte = theme.hue,
    accent = `hsl(${teinte} 83% 77%)`,
    blanc = '#f2f5fb';
  let L = 0,
    H = 0,
    fond = null,
    b = null, // mesures de la balance
    traceFormule = 1,
    cadreFormule = null,
    incline = 0.16; // plus grande inclinaison du fléau, en radians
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
    // Écran bas : la balance prend toute la hauteur, avec un fléau qui penche moins.
    const bas = H < 320 && L > H * 1.5;
    incline = bas ? 0.08 : 0.16;
    $('scene').classList.toggle('bas', bas);
    const bras = Math.min(L * 0.27, 260),
      large = Math.min(bras * 2 - 26, L / 2 - 22, bas ? 236 : 250),
      creux = bras * Math.sin(incline),
      haut = (bas ? 14 : 70) + creux,
      chaine = Math.min(H - haut - creux - (bas ? 22 : 26), 330);
    b = { x: L / 2, y: haut, bras, large, chaine };
    const charge = Math.min(chaine - (bas ? 12 : 20), 290);
    for (const e of [$('boite'), $('contrepoids')]) {
      e.style.setProperty('--large', `${large}px`);
      e.style.setProperty('--haut', `${charge}px`);
    }
    $('scene').style.setProperty('--charge', `${charge}px`);
    b.charge = charge;
    cadrer();
    const face = $('formule').getBoundingClientRect();
    $('formule').width = Math.round(face.width * d);
    $('formule').height = Math.round(face.height * d);
    f.setTransform(d, 0, 0, d, 0, 0);
    if (partie?.carte) ajusterBoite($('dci'), $('noms'));
    dessiner();
  }
  // La formule tient au-dessus de la dose.
  function cadrer() {
    const { clientWidth: l, clientHeight: h } = $('formule').parentElement,
      reste = h - $('dose').parentElement.offsetHeight;
    cadreFormule = { x: l / 2, y: reste / 2 + 3, l: l - 14, h: reste - 8 };
    traceFormule = -1;
  }
  // Inclinaison du fléau : positive quand la droite descend. Elle rejoint sa place en se balançant.
  let angle = 0,
    elan = 0,
    avant = 0;
  function viserAngle() {
    const a = partie?.carte;
    if (!a) return 0;
    if (!a.etat) return -incline; // rien n’est encore pesé
    const mg = vise * niveau.pas,
      [mini, maxi] = [a.justes[0], a.justes.at(-1)];
    if (mg >= mini && mg <= maxi) return 0;
    const ecart = mg > maxi ? mg / maxi - 1 : mg / mini - 1;
    return Math.sign(ecart) * incline * Math.min(1, 0.45 + Math.abs(ecart));
  }
  function balancer(t) {
    const but = viserAngle(),
      dt = Math.max(0, Math.min(0.05, t - avant));
    avant = t;
    if (calme || !partie) {
      angle = but;
      elan = 0;
      return;
    }
    // Un ressort amorti, en petits pas.
    for (let i = 0; i < 4; i++) {
      elan += ((but - angle) * 60 - elan * 5) * (dt / 4);
      angle += elan * (dt / 4);
    }
  }
  function dessinerBalance() {
    const { x, y, bras, large, chaine, charge } = b,
      couleur = { juste: '#8ff0b2', faux: '#ff9b91' }[partie?.carte?.etat] ?? accent,
      bouts = [-1, 1].map((s) => [
        x + s * bras * Math.cos(angle),
        y + s * bras * Math.sin(angle),
        s,
      ]),
      pied = H - 9;
    c.lineCap = c.lineJoin = 'round';
    // Le pied et la colonne.
    c.fillStyle = `hsl(${teinte} 37% 16%)`;
    c.strokeStyle = accent;
    c.lineWidth = 2;
    c.beginPath();
    c.moveTo(x - 5, y);
    c.lineTo(x - 7, pied - 12);
    c.quadraticCurveTo(x - 10, pied - 3, x - 34, pied);
    c.lineTo(x + 34, pied);
    c.quadraticCurveTo(x + 10, pied - 3, x + 7, pied - 12);
    c.lineTo(x + 5, y);
    c.closePath();
    c.fill();
    c.stroke();
    // Les chaînes et les plateaux.
    for (const [px, py] of bouts) {
      const base = py + chaine,
        demi = large / 2 + 9;
      c.strokeStyle = `hsl(${teinte} 50% 60% / .75)`;
      c.lineWidth = 1.5;
      c.beginPath();
      c.moveTo(px - demi, base);
      c.lineTo(px, py);
      c.lineTo(px + demi, base);
      c.stroke();
      c.strokeStyle = accent;
      c.lineWidth = 2;
      c.fillStyle = `hsl(${teinte} 45% 26%)`;
      c.beginPath();
      c.moveTo(px - demi, base);
      c.lineTo(px + demi, base);
      c.quadraticCurveTo(px + demi * 0.8, base + 10, px, base + 10);
      c.quadraticCurveTo(px - demi * 0.8, base + 10, px - demi, base);
      c.closePath();
      c.fill();
      c.stroke();
    }
    // Le fléau, puis son axe et l’aiguille.
    c.strokeStyle = couleur;
    c.lineWidth = 5;
    c.beginPath();
    c.moveTo(bouts[0][0], bouts[0][1]);
    c.lineTo(bouts[1][0], bouts[1][1]);
    c.stroke();
    c.lineWidth = 2.5;
    c.beginPath();
    c.moveTo(x, y);
    c.lineTo(x + Math.sin(angle * 1.6) * 24, y - Math.cos(angle * 1.6) * 20);
    c.stroke();
    c.fillStyle = '#0b1020';
    for (const [px, py] of [[x, y], ...bouts]) {
      c.beginPath();
      c.arc(px, py, px === x ? 8 : 5, 0, 7);
      c.fill();
      c.stroke();
    }
    // Les charges suivent leur plateau.
    [$('boite'), $('contrepoids')].forEach((e, i) => {
      const [px, py] = bouts[i];
      e.style.transform = `translate(${(px - large / 2).toFixed(1)}px, ${(py + chaine - charge).toFixed(1)}px)`;
    });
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
      // Un halo monte derrière la colonne.
      const g = c.createRadialGradient(b.x, b.y, 10, b.x, b.y, L * 0.5);
      g.addColorStop(0, `hsl(${teinte} 83% 70% / ${0.45 * drop})`);
      g.addColorStop(1, `hsl(${teinte} 83% 70% / 0)`);
      c.fillStyle = g;
      c.fillRect(0, 0, L, H);
    }
    balancer(t);
    dessinerBalance();
    if (!enJeu) {
      f.clearRect(0, 0, 2000, 2000);
      return;
    }
    // La formule se construit en quatre temps.
    if (a && traceFormule < 1 && cadreFormule) {
      const part = calme ? 1 : Math.max(0.01, Math.min(1, (t - a.debut) / (temps() * 4)));
      if (part !== traceFormule) {
        f.clearRect(0, 0, 2000, 2000);
        if (cadreFormule.h > 24)
          dessinerFormule(f, a.x.medicament, cadreFormule, { part, trait: accent, atomes: blanc });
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
  // Le doigt se pose, glisse si besoin, et la pesée part quand il se lève.
  let prise = null; // carte pour laquelle le doigt est posé
  const libre = () => partie?.carte && !enPause && !partie.carte.etat && !partie.carte.sonne;
  const cranSous = (e) => {
    const r = $('crans').getBoundingClientRect();
    return Math.max(1, Math.min(crans, Math.round(((e.clientX - r.left) / r.width) * crans)));
  };
  $('regle').addEventListener('pointerdown', (e) => {
    if (!libre() || audio.currentTime < partie.carte.libre) return;
    e.preventDefault();
    $('regle').focus({ preventScroll: true });
    prise = partie.carte;
    $('regle').classList.add('prise');
    try {
      $('regle').setPointerCapture(e.pointerId);
    } catch {}
    viser(cranSous(e));
    noteDe(vise);
  });
  $('regle').addEventListener('pointermove', (e) => {
    if (!prise || !libre()) return;
    const cran = cranSous(e);
    if (cran === vise) return;
    viser(cran);
    noteDe(cran, 0.7);
  });
  $('regle').addEventListener('pointerup', () => {
    const pour = prise;
    lacher();
    if (pour && pour === partie?.carte) repondre(vise);
  });
  $('regle').addEventListener('pointercancel', () => {
    if (prise && libre()) viser(0);
    lacher();
  });
  function lacher() {
    prise = null;
    $('regle').classList.remove('prise');
  }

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
    if (oui && prise && libre()) viser(0);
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
    card: () => partie?.carte && `${partie.carte.x.medicament}, ${partie.carte.texte} ${partie.carte.x.voie}`,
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
  // Au clavier : les flèches choisissent la graduation, Entrée pèse.
  document.addEventListener('keydown', (e) => {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    const cran = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[e.key];
    if (cran) {
      if (!libre()) return;
      e.preventDefault();
      viser(Math.max(1, Math.min(crans, vise + cran)));
      noteDe(vise, 0.7);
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
    if ((e.key === 'Enter' || e.key === ' ') && !e.target.closest('button') && libre()) {
      e.preventDefault();
      repondre(vise);
    }
  });
  function choisir(n) {
    niveau = n;
    sauve = lire(n);
    graduer();
    $('type').textContent = n.quoi;
  }
  function accueillir() {
    const n = sues(niveau, sauve),
      total = niveau.cartes.length;
    $('distance').value = 1;
    $('dci').textContent = 'La balance';
    $('noms').innerHTML = $('dose').textContent = $('voie').textContent = '';
    vider();
    ajusterBoite($('dci'), $('noms'));
    dire(niveau.accueil);
    mesurer();
    $('famille').textContent = theme.label;
    $('nomNiveau').textContent = `La balance · ${niveau.nom}`;
    $('niveaux').innerHTML = niveaux
      .map(
        (v, i) =>
          `<button type="button" data-n="${i}" aria-pressed="${v === niveau}">${v.nom}<small>${sues(v, lire(v))} / ${v.cartes.length} sus</small></button>`,
      )
      .join('');
    $('reprise').textContent = sauve.aide
      ? niveau.depart
      : n === total
        ? `Tout est su sans aide. Tempo actuel : ${niveau.tempos[sauve.tempo]} bpm.`
        : `Tu pèses déjà ${n} médicament${n > 1 ? 's' : ''} sur ${total} du premier coup.`;
    $('sans').hidden = !sauve.aide;
    taille();
  }
  choisir(niveaux[0]);
  accueillir();
}
