'use strict';

{
  const $ = (id) => document.getElementById(id);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Contenu : une famille de médicaments (dossier contenu/) ----------
  const { matiere, titre, bacteries, niveaux, morceaux } = choisirFamille(),
    theme = themes[matiere],
    groupes = Object.keys(bacteries);
  for (const n of niveaux)
    n.cartes = n.cartes.map(([noms, est, tue, variables, raisons, retenir]) => ({
      cle: noms[0],
      noms,
      est,
      tue: tue.split(' '),
      variables,
      raisons,
      retenir,
    }));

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
  const sues = (n, s) => n.cartes.filter((x) => s.su[x.cle]).length;
  function garder() {
    try {
      localStorage.setItem(niveau.cle, JSON.stringify(sauve));
    } catch {}
    noterBilan(
      nomDuBilan('le-spectre'),
      niveaux.map((n) => [n.nom, sues(n, lire(n)), n.cartes.length]),
    );
  }

  // ---------- Musique ----------
  // Les huit colonnes sont les huit croches de la mesure : une bactérie tuée fait sonner sa note à son tour. Le
  // spectre d’un antibiotique devient ainsi une mélodie, toujours la même. Le morceau s’ouvre à mesure qu’on trouve.
  niveaux.forEach((n, i) => (n.morceau = morceaux[i]));
  const volume = 0.5,
    voies = {};
  let audio,
    musique,
    voileSon,
    muet = sonCoupe();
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
    for (const voie of ['bass', 'pad', 'lead']) {
      const filtre = audio.createBiquadFilter();
      musique.channels[voie].disconnect();
      musique.channels[voie].connect(filtre).connect(musique.pump);
      voies[voie] = filtre;
    }
    ouvrirVoies(0, 0);
  }
  // Part du spectre déjà trouvée, de 0 à 1 : la basse s’éclaircit d’abord, puis les accords, puis la mélodie.
  const fermees = { bass: 260, pad: 420, lead: 380 };
  function ouvrirVoies(part, t) {
    Object.entries(voies).forEach(([voie, filtre], i) => {
      const ouverte = Math.max(0, Math.min(1, part * 3 - i));
      filtre.frequency.setTargetAtTime(fermees[voie] * (18000 / fermees[voie]) ** ouverte, t, 0.06);
    });
  }
  const degres = [0, 2, 4, 5, 7, 9, 11, 12];
  function noteDe(k, quand, fort) {
    const midi = scaleNote(niveau.morceau, degres[groupes.indexOf(k)]) + 24;
    musique.synth('bell', midi, quand, 30 / partie.bpm, fort ? 0.13 : 0.09, 'fx', 5200, false);
    if (fort) musique.synth('triangle', midi - 12, quand, 24 / partie.bpm, 0.1, 'fx');
  }
  function jouerPas(pas, t) {
    const a = partie.carte,
      e = musique.pulse(pas, 15 / partie.bpm, a ? 3 : 1, theme, niveau.morceau, 1, t);
    if (e.drop) partie.drops.push(t);
    if (pas % 2) return;
    const k = groupes[(pas / 2) % 8];
    partie.lecture.push({ k, t });
    if (a?.etats[k] === 'juste' || (a?.revele && a.x.tue.includes(k))) noteDe(k, t, a.revele);
  }
  function sonFaux() {
    const t = audio.currentTime;
    musique.sfx('wrong');
    voileSon.frequency.cancelScheduledValues(t);
    voileSon.frequency.setValueAtTime(400, t);
    voileSon.frequency.exponentialRampToValueAtTime(18000, t + 120 / partie.bpm);
  }

  // ---------- Partie ----------
  const mesuresAvantDrop = 8; // une quinzaine de secondes par antibiotique
  let partie = null,
    enPause = false,
    finA = 0;
  const temps = () => 60 / partie.bpm;
  // Ordre au hasard, sans deux spectres identiques de suite tant que c’est possible.
  function melanger(cartes) {
    const profil = (x) => x?.tue.join(' '),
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
      lecture: [],
      serie: 0,
      points: 0,
      finie: false,
    };
    musique.resetArrangement();
    ouvrirVoies(0, audio.currentTime);
    vider();
    $('accueil').hidden = $('bilan').hidden = true;
    $('pause').disabled = false;
    dire(
      sauve.aide
        ? 'Si tu hésites, la bonne colonne s’allume.'
        : 'Un voyant par bactérie à trouver, avant le drop.',
    );
    mesurer();
  }
  // Appelée au moment de programmer chaque mesure : change de carte, ou lance le drop.
  function mesure(n, quand) {
    const a = partie.carte;
    if (n === partie.change) suivante(n, quand);
    else if (a && n === a.drop) {
      a.sonne = quand;
      ouvrirVoies(1, quand);
    }
  }
  function suivante(n, quand) {
    const x = partie.file.shift();
    musique.buildBar = musique.dropBar = null;
    if (!x) {
      finir();
      return;
    }
    const tour = sauve.tour[x.cle] ?? 0;
    sauve.tour[x.cle] = (tour + 1) % x.noms.length;
    partie.carte = {
      x,
      nom: x.noms[tour % x.noms.length],
      etats: {}, // par bactérie : juste, faux, montre, variable
      quand: {}, // heure de chaque réponse, pour l’animation
      fautes: 0,
      debut: quand,
      libre: quand + 0.15, // un appui parti pour la carte précédente ne compte pas
      drop: n + mesuresAvantDrop,
      sonne: 0,
      revele: false,
      // Première rencontre : la réponse s’allume si elle tarde.
      essai:
        !partie.vues.has(x.cle) && (sauve.aide === 'toutes' || (sauve.aide && !sauve.su[x.cle])),
      perdue: perdue(sauve, x.cle), // l’aide revient, plus tôt
      aidee: false,
      guide: null,
      secours: quand + temps() * (perdue(sauve, x.cle) ? 2 : 4),
    };
    partie.vues.add(x.cle);
    partie.change = Infinity;
    musique.buildBar = n + mesuresAvantDrop - 1;
    musique.dropBar = n + mesuresAvantDrop;
    ouvrirVoies(0, quand);
    vider();
    emballer(partie.carte.nom);
    dire(`${partie.carte.nom} : quelles bactéries y sont sensibles ?`);
  }
  const colonne = (k) => $('spectre').querySelector(`[data-k="${k}"]`);
  const complet = (a) => a.x.tue.every((k) => a.etats[k]);

  function repondre(k) {
    const a = partie?.carte;
    if (!a || enPause || a.sonne || partie.finie) return;
    const t = audio.currentTime;
    if (t < a.libre || a.etats[k] || complet(a)) return;
    const { dit } = bacteries[k],
      { tue, variables, raisons } = a.x;
    if (tue.includes(k)) {
      etat(k, 'juste');
      noteDe(k, t + 0.01, true);
      const trouves = tue.filter((q) => a.etats[q] === 'juste').length;
      ouvrirVoies((0.85 * trouves) / tue.length, t);
      dire(`✓ ${dit}.`, 'oui');
      if (a.guide) {
        a.guide = null;
        eteindre();
      }
      a.secours = t + temps() * 2;
      if (complet(a)) conclure();
    } else if (variables[k]) {
      etat(k, 'variable');
      dire(`${dit} : ${variables[k]}`, 'doute');
    } else {
      a.fautes++;
      partie.serie = 0;
      etat(k, 'faux');
      sonFaux();
      dire(`✗ ${dit} : ${raisons[k] ?? 'hors du spectre.'}`, 'non');
      mesurer();
    }
  }
  // Tout est trouvé : le drop part dès la mesure suivante.
  function conclure() {
    const a = partie.carte,
      n = Math.ceil(partie.pas / 16);
    if (a.sonne || n >= a.drop) return;
    a.drop = musique.dropBar = n;
    musique.buildBar = null;
    const reste = partie.debut + n * 16 * (15 / partie.bpm) - audio.currentTime;
    if (reste > 0.5) musique.riser(audio.currentTime, reste);
  }
  // Au drop : ce qui manque s’allume tout seul, avec la phrase à retenir.
  function reveler() {
    const a = partie.carte,
      { x } = a,
      oublis = x.tue.filter((k) => !a.etats[k]);
    a.revele = true;
    eteindre();
    for (const k of oublis) etat(k, 'montre');
    for (const k in x.variables) if (!a.etats[k]) etat(k, 'variable');
    const rate = a.fautes || oublis.length;
    $('table').classList.add('fini');
    if (!calme) {
      $('table').classList.remove('drop');
      void $('table').offsetWidth;
      $('table').classList.add('drop');
    }
    // Trois mesures pour lire une correction, deux quand tout est bon.
    partie.change = a.drop + (rate || a.essai ? 3 : 2);
    if (!rate) {
      partie.serie++;
      partie.points +=
        (a.aidee ? 50 : 100) * x.tue.length +
        Math.round(Math.max(0, mesuresAvantDrop - (a.sonne - a.debut) / (temps() * 4))) * 25 +
        Math.min(10, partie.serie) * 10;
      if (partie.serie % 5 === 0) feliciter(`Série de ${partie.serie}`);
    } else partie.serie = 0;
    // Trouvé avec l’aide ou raté, l’antibiotique revient bientôt.
    if (rate || a.aidee) partie.file.splice(Math.min(partie.file.length, 3), 0, x);
    else partie.sues.add(x.cle);
    if (rate && !a.essai) {
      partie.ratees.add(x.cle);
      sauve.su[x.cle] = 0;
    } else if (!rate && !a.aidee && !partie.ratees.has(x.cle)) sauve.su[x.cle] = 1;
    compterErreur(sauve, x.cle, !rate, a.aidee);
    garder();
    dire(
      `${rate ? '✗' : '✓'} ${oublis.length ? `Oublié : ${lister(oublis)}. ` : `${a.nom}, ${x.est}. `}${x.retenir}`,
      rate ? 'non' : 'oui',
    );
    mesurer();
  }
  // « streptocoques, SARM » : le nom court, sans la majuscule d’un nom commun.
  const lister = (liste) =>
    liste
      .map((k) => bacteries[k].nom.replace('\u00ad', ''))
      .map((nom) => (nom === 'SARM' || nom === 'Pseudomonas' ? nom : nom.toLowerCase()))
      .join(', ');
  function finir() {
    partie.finie = true;
    partie.carte = null;
    sauve.aide = false;
    const { cartes } = niveau,
      n = cartes.length,
      ratees = cartes.filter((x) => partie.ratees.has(x.cle)),
      record = partie.points > sauve.record;
    sauve.record = Math.max(sauve.record, partie.points);
    let suite;
    if (ratees.length)
      suite = `${ratees.length > 1 ? 'Ceux-ci ne sont pas encore sus : trouve-les' : 'Celui-ci n’est pas encore su : trouve-le'} du premier coup au prochain passage.${ralentir(sauve, niveau.tempos, ratees.length, n)}`;
    else if (sauve.tempo < niveau.tempos.length - 1) {
      sauve.tempo++;
      suite = `Le tempo passe de ${partie.bpm} à ${niveau.tempos[sauve.tempo]}.`;
    } else suite = 'C’est le tempo maximal : ce niveau est terminé.';
    garder();
    musique.releasePad();
    if (!ratees.length) musique.jingle('promote', sauve.tempo);
    $('titre').textContent = ratees.length
      ? `${n - ratees.length} spectres sur ${n} du premier coup`
      : 'Spectre complet';
    $('texte').textContent =
      `${partie.points.toLocaleString('fr-FR')} points${record ? ', ton record' : ''}. ${suite}`;
    const nomDe = (x) => x.noms.join(', ');
    $('revoir').innerHTML = ratees
      .map((x) => `<li><b>✗ ${nomDe(x)}</b> : ${lister(x.tue)}. ${lier(x.retenir)}</li>`)
      .join('');
    $('carnet').innerHTML =
      '<caption><b>●</b> sensible, <i></i> variable, · résistant</caption>' +
      `<thead><tr><th></th>${groupes.map((k) => `<th><span>${bacteries[k].nom}</span></th>`).join('')}</tr></thead>` +
      cartes
        .map(
          (x) =>
            `<tr><th><span class="${partie.ratees.has(x.cle) ? 'rate">✗' : 'su">✓'} ${nomDe(x)}</span></th>${groupes
              .map((k) =>
                x.tue.includes(k)
                  ? '<td class="tue" aria-label="sensible">●</td>'
                  : x.variables[k]
                    ? '<td aria-label="variable"><i></i></td>'
                    : '<td aria-label="résistant">·</td>',
              )
              .join('')}</tr>`,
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
    // La tête de lecture avance d’une colonne par croche.
    let k;
    while (partie.lecture[0]?.t <= t) ({ k } = partie.lecture.shift());
    if (k && !calme) for (const e of colonnes) e.classList.toggle('passe', e.dataset.k === k);
    const a = partie.carte;
    if (!a) return;
    if (a.sonne) {
      if (!a.revele && t >= a.sonne) reveler();
    } else if ((a.essai || a.perdue) && !a.guide && t >= a.secours) {
      a.guide = a.x.tue.find((q) => !a.etats[q]);
      if (a.guide) {
        a.aidee = true;
        colonne(a.guide).classList.add('guide');
      }
    }
    const fin = partie.debut + a.drop * 16 * pas;
    $('distance').value = a.sonne ? 0 : Math.max(0, Math.min(1, (fin - t) / (fin - a.debut)));
  }
  setInterval(horloge, 25);

  // ---------- Colonnes ----------
  $('spectre').innerHTML =
    '<span class="gram positif">Gram +</span><span class="gram negatif">Gram −</span>' +
    groupes
      .map(
        (k, i) =>
          `<button class="colonne" type="button" data-k="${k}" aria-label="${bacteries[k].dit}"><kbd>${i + 1}</kbd><span class="culture"><span class="etat"></span></span><b>${bacteries[k].nom}</b></button>`,
      )
      .join('') +
    '<canvas id="colonies" aria-hidden="true"></canvas>';
  const colonnes = [...$('spectre').querySelectorAll('.colonne')];
  function vider() {
    $('table').classList.remove('fini', 'drop');
    for (const e of colonnes) {
      e.classList.remove('juste', 'faux', 'montre', 'variable', 'refuse');
      e.querySelector('.etat').textContent = '';
    }
    eteindre();
    voyants();
  }
  function eteindre() {
    for (const e of colonnes) e.classList.remove('guide');
  }
  // Pose l’état d’une colonne : juste en vert ✓, faux en rouge ✗, montré par le jeu en bleu, variable en hachuré.
  function etat(k, genre) {
    const a = partie.carte,
      e = colonne(k);
    a.etats[k] = genre;
    a.quand[k] = audio.currentTime;
    e.classList.add(genre);
    if (genre === 'faux') e.classList.add('refuse');
    e.querySelector('.etat').innerHTML = {
      juste: '✓',
      faux: '✗',
      montre: '',
      variable: '<small>variable</small>',
    }[genre];
    voyants();
  }
  function voyants() {
    const a = partie?.carte,
      liste = a ? a.x.tue.map((k) => a.etats[k] ?? '') : [];
    // Les voyants s’allument de gauche à droite, sans dire quelle bactérie manque.
    liste.sort((x, y) => (y > '') - (x > ''));
    $('voyants').innerHTML = liste.map((g) => `<i class="${g}"></i>`).join('');
    $('voyants').setAttribute(
      'aria-label',
      `${liste.filter(Boolean).length} trouvé sur ${liste.length}`,
    );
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

  // ---------- Dessin : le laboratoire, puis les bactéries qui poussent dans chaque colonne ----------
  const toile = $('toile'),
    c = toile.getContext('2d'),
    f = $('formule').getContext('2d'),
    g = $('colonies').getContext('2d');
  const teinte = theme.hue,
    accent = `hsl(${teinte} 83% 77%)`,
    blanc = '#f2f5fb',
    couleurs = { '+': '#c3a6ff', '-': '#ff9ad5', '': '#d9e1f2' };
  for (const b of Object.values(bacteries))
    b.chemins = ['forme', 'cils', 'armure'].map((q) => b[q] && new Path2D(b[q]));
  let L = 0,
    H = 0,
    fond = null,
    cadres = [],
    traceFormule = 1,
    cadreFormule = null;
  function taille() {
    const r = $('scene').getBoundingClientRect(),
      d = Math.min(2, devicePixelRatio || 1);
    L = r.width;
    H = r.height;
    if (!L || !H) return;
    toile.width = Math.round(L * d);
    toile.height = Math.round(H * d);
    c.setTransform(d, 0, 0, d, 0, 0);
    fond = peindreDecor(L, H, d, teinte, paillasse);
    const s = $('spectre').getBoundingClientRect();
    $('colonies').width = Math.round(s.width * d);
    $('colonies').height = Math.round(s.height * d);
    g.setTransform(d, 0, 0, d, 0, 0);
    // La place de chaque culture, et l’image de sa bactérie, dessinée une fois par taille.
    cadres = colonnes.map((e) => {
      const q = e.querySelector('.culture').getBoundingClientRect(),
        l = Math.min(62, q.width - 6),
        b = bacteries[e.dataset.k],
        image = document.createElement('canvas');
      image.width = Math.ceil(l * d);
      image.height = Math.ceil((l / 2 + 2) * d);
      const p = image.getContext('2d');
      p.scale((l * d) / 48, (l * d) / 48);
      p.translate(0, 0.5);
      p.lineCap = p.lineJoin = 'round';
      p.strokeStyle = couleurs[b.gram];
      p.fillStyle = `color-mix(in srgb, ${couleurs[b.gram]} 34%, #0b1020)`;
      const [forme, cils, armure] = b.chemins;
      if (armure) {
        p.save();
        p.lineWidth = 1.5;
        p.setLineDash([]);
        p.stroke(armure);
        p.restore();
      }
      p.lineWidth = 1.5;
      if (cils && b.gram) p.stroke(cils);
      p.fill(forme);
      p.stroke(forme);
      if (cils && !b.gram) p.stroke(cils);
      return {
        k: e.dataset.k,
        x: q.left - s.left + (q.width - l) / 2,
        y: q.top - s.top,
        h: q.height,
        l,
        image,
      };
    });
    const face = $('formule').parentElement.getBoundingClientRect();
    cadreFormule = {
      x: face.width / 2,
      y: face.height / 2,
      l: face.width - 12,
      h: face.height - 12,
    };
    if (face.height > 150) {
      // Sur une grande boîte, la formule laisse leur ligne aux voyants.
      cadreFormule.y += 9;
      cadreFormule.h -= 22;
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
  // La paillasse du laboratoire : microscopes, boîtes de Petri et tubes de culture.
  function paillasse(p, u, rail) {
    const formes = [
      [
        40,
        60,
        'M6 60h30v-6H6ZM12 54q22-2 20-22-1-10-10-13M10 40h16v-4H10ZM15 32V10h9v22ZM17 10V3h5v7M24 14l5-3',
      ],
      [54, 40, 'M0 40h54v-8H0ZM2 32v-7h50v7M3 22h48v-8H3ZM5 14V7h44v7'],
      [
        44,
        46,
        'M0 46h44v-6H0ZM0 26h44v-5H0ZM5 21V4h7v17M5 26v9q3.5 6 7 0v-9M18.5 21V4h7v17M18.5 26v9q3.5 6 7 0v-9M32 21V4h7v17M32 26v9q3.5 6 7 0v-9',
      ],
      [34, 50, 'M12 0h10v16l12 28q1 6-5 6H5q-6 0-5-6l12-28ZM5 34h24'],
    ];
    let x = 12 * u;
    for (let i = 0; x < L; i++) {
      const [l, h, dessin] = formes[(i * 3) % formes.length],
        chemin = new Path2D(dessin);
      p.save();
      p.translate(x, rail - h * u);
      p.scale(u, u);
      p.fillStyle = `hsl(${teinte} 34% 15%)`;
      p.fill(chemin);
      p.strokeStyle = `hsl(${teinte} 44% 33%)`;
      p.stroke(chemin);
      p.restore();
      x += (l + 20) * u;
    }
  }
  // Les bactéries poussent d’un rang par mesure ; une colonne tuée éclate, une colonne résistante frémit.
  function cultiver(t) {
    g.clearRect(0, 0, 4000, 4000);
    const a = partie?.carte,
      battue = partie ? Math.max(0, t - partie.debut) / temps() : 0,
      bat = calme || !partie ? 0 : (1 - (battue % 1)) ** 2;
    for (const { k, x, y, h, l, image } of cadres) {
      const pas = l / 2 + 3,
        places = Math.max(2, Math.floor((h + 3) / pas)),
        genre = a?.etats[k],
        age = genre ? t - a.quand[k] : 0,
        // Il reste toujours au moins deux rangs, et la colonne est pleine au drop.
        poussee = a ? Math.min(1, (t - a.debut) / (temps() * 4 * mesuresAvantDrop)) : 0.35,
        rangs = Math.min(places, 2 + Math.floor(poussee * (places - 1))),
        mort = genre === 'juste' || genre === 'montre';
      if (mort && (calme || age > 0.45)) continue;
      for (let i = 0; i < rangs; i++) {
        const cote = i % 2 ? 1 : -1,
          saut = bat * 2.5 * (genre === 'faux' ? 2 : 1);
        g.globalAlpha = mort ? 1 - age / 0.45 : genre ? 0.3 : a?.revele ? 0.55 : 0.95;
        const eclat = mort ? age * 90 : 0;
        g.drawImage(
          image,
          x + cote * (1.5 + eclat * (1 + i * 0.3)),
          y + h - (i + 1) * pas + 3 - saut * (i + 1) * 0.4 - eclat * 0.5,
          l,
          l / 2 + 2,
        );
      }
    }
    g.globalAlpha = 1;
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
      // La lumière du spectre, une bande par bactérie.
      c.save();
      c.globalCompositeOperation = 'lighter';
      for (let i = 0; i < 8; i++) {
        c.fillStyle = `hsl(${i * 40} 80% 62% / ${0.16 * drop})`;
        c.fillRect((L * i) / 8, 0, L / 8 + 1, H);
      }
      c.restore();
    }
    cultiver(t);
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
  $('spectre').addEventListener('pointerdown', (e) => {
    const b = e.target.closest('.colonne');
    if (!b) return;
    e.preventDefault();
    repondre(b.dataset.k);
  });
  // Au clavier, Entrée ou Espace sur une colonne ; le pointeur a déjà répondu.
  $('spectre').addEventListener('click', (e) => {
    const b = e.target.closest('.colonne');
    if (b && e.detail === 0) repondre(b.dataset.k);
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
    const n = /^[1-8]$/.test(e.key) ? e.key : /^(?:Digit|Numpad)([1-8])$/.exec(e.code)?.[1];
    if (!n || enPause) return;
    e.preventDefault();
    repondre(groupes[n - 1]);
  });
  function choisir(n) {
    niveau = n;
    sauve = lire(n);
    $('type').textContent = n.quoi;
  }
  function accueillir() {
    const n = sues(niveau, sauve),
      total = niveau.cartes.length;
    $('distance').value = 1;
    $('dci').textContent = 'Le spectre';
    $('noms').innerHTML = '';
    for (const e of colonnes) e.classList.remove('passe');
    vider();
    ajusterBoite($('dci'), $('noms'));
    dire('Huit groupes de bactéries, toujours à la même place.');
    mesurer();
    $('famille').textContent = titre ?? theme.label;
    $('nomNiveau').textContent = `Le spectre · ${niveau.nom}`;
    $('niveaux').innerHTML = niveaux
      .map(
        (v, i) =>
          `<button type="button" data-n="${i}" aria-pressed="${v === niveau}">${v.nom}<small>${sues(v, lire(v))} / ${v.cartes.length} sus</small></button>`,
      )
      .join('');
    $('niveaux').hidden = niveaux.length < 2;
    $('reprise').textContent = sauve.aide
      ? niveau.depart
      : n === total
        ? `Tout est su sans aide. Tempo actuel : ${niveau.tempos[sauve.tempo]} bpm.`
        : `Tu connais déjà ${n} spectre${n > 1 ? 's' : ''} sur ${total} du premier coup.`;
    $('sans').hidden = !sauve.aide;
    taille();
  }
  choisir(niveaux[0]);
  accueillir();
}
