'use strict';

// Le moteur commun à La synapse et à L’invasion : une boîte arrive, on touche le ou les points du dessin où
// le médicament agit, et la musique repart quand tout est trouvé. Chaque jeu apporte son dessin (« decor »)
// et ce que la maladie fait au son (« gener »).
//   legende  : ce que veulent dire les signes, dit à l’accueil
//   maitrise : le titre du bilan quand tout est su
//   elan     : temps minimal, en battements, entre la dernière bonne réponse et le drop
function jeuDePoints({ id, nom: nomDuJeu, legende, maitrise, elan = 0, gener, decor }) {
  const $ = (id) => document.getElementById(id);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Contenu : une famille par fichier (contenu/<jeu>-….js) ----------
  const { niveaux, matiere, titre, objet = 'ce médicament' } = choisirFamille(),
    theme = themes[matiere];
  for (const n of niveaux) {
    // Les noms employés dans les phrases : « Récepteur D2 » plutôt que « D2 ».
    for (const k in n.points) n.points[k].dit ??= n.points[k].nom;
    n.cartes = n.cartes.map(([noms, cibles, retenir, rares = {}, plus]) => ({
      id: noms[0],
      noms,
      cibles, // point : « - » s’il bloque, « + » s’il stimule, « ± » s’il règle
      effets: Object.keys(cibles),
      retenir,
      rares, // ni juste ni faux
      ...plus, // ce qui n’appartient qu’au dessin du jeu
    }));
  }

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
  const sues = (n, s) => n.cartes.filter((x) => s.su[x.id]).length;
  function garder() {
    try {
      localStorage.setItem(niveau.cle, JSON.stringify(sauve));
    } catch {}
    noterBilan(
      nomDuBilan(id),
      niveaux.map((n) => [n.nom, sues(n, lire(n)), n.cartes.length]),
    );
  }

  // ---------- Musique ----------
  // Un morceau par niveau, que la maladie abîme de plus en plus. Tout revient au drop.
  const volume = 0.5,
    ouvert = 18000,
    voies = {};
  let audio,
    musique,
    voileSon,
    hachoir,
    muet = sonCoupe();
  function ouvrirSon() {
    if (audio) return;
    audio = new (window.AudioContext || window.webkitAudioContext)();
    musique = new SprintMusic(audio);
    musique.bus.gain.value = muet ? 0 : volume;
    // Un filtre refermé un instant après une erreur, puis le volume que la maladie fait trembler.
    voileSon = audio.createBiquadFilter();
    voileSon.frequency.value = ouvert;
    hachoir = audio.createGain();
    musique.pump.disconnect();
    musique.pump.connect(voileSon).connect(hachoir).connect(musique.bus);
    // Une vanne par piste.
    for (const voie of ['drums', 'bass', 'pad', 'lead']) {
      const canal = musique.channels[voie],
        porte = audio.createGain();
      canal.disconnect();
      canal.connect(porte).connect(voie === 'drums' ? voileSon : musique.pump);
      voies[voie] = porte.gain;
    }
  }
  function couper(voie, t) {
    voies[voie].setTargetAtTime(0, t, 0.05);
    // L’écho de la mélodie ne passe pas par sa piste : il se coupe avec elle.
    if (voie === 'lead') musique.echoSend.gain.setTargetAtTime(0, t, 0.05);
  }
  function retablir(t) {
    hachoir.gain.cancelScheduledValues(t);
    hachoir.gain.setTargetAtTime(1, t, 0.01);
    for (const voie in voies) voies[voie].setTargetAtTime(1, t, 0.01);
    musique.echoSend.gain.setTargetAtTime(0.2, t, 0.01);
  }
  // Un creux de volume, sans claquement.
  function creuser(t, fond, duree) {
    hachoir.gain.setValueAtTime(1, t);
    hachoir.gain.linearRampToValueAtTime(fond, t + 0.006);
    hachoir.gain.linearRampToValueAtTime(1, t + duree);
  }
  // Ce que la maladie fait au son, à chaque double croche.
  function troubler(pas, t) {
    const a = partie.carte;
    if (!a || a.sonne || a.fini) return;
    const p = trouble(a, t),
      d = 15 / partie.bpm;
    gener({ genre: niveau.trouble, pas, t, p, d, creuser });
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
    troubler(pas, t);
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
  const mesures = 5; // temps laissé pour répondre
  let partie = null,
    enPause = false,
    finA = 0;
  const temps = () => 60 / partie.bpm,
    dateDe = (mesure) => partie.debut + mesure * 4 * temps();
  // Ordre au hasard, sans deux cartes de suite aux mêmes réponses tant que c’est possible.
  function melanger(cartes) {
    const profil = (x) => x?.effets.join(),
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
    retablir(audio.currentTime);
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
  // Appelée au moment de programmer chaque mesure : carte suivante, réponse montrée, retour au calme.
  function mesure(n, quand) {
    const a = partie.carte;
    if (n === partie.change) suivante(n, quand);
    else if (!a) return;
    else if (n === a.limite) {
      a.sonne = quand;
      if (complet(a)) liberer(quand);
      else {
        // Trop tard : le drop attend une mesure, le temps de voir la réponse.
        musique.buildBar = null;
        musique.dropBar = n + 1;
      }
    } else if (a.sonne && !a.libere && n === a.limite + 1) liberer(quand);
    else if (niveau.trouble === 'panne' && !a.sonne && !a.fini) {
      // Le message s’éteint : une piste de moins par mesure.
      const voie = ['lead', 'pad', 'bass'][n - a.depart - 1];
      if (voie) couper(voie, quand);
    }
  }
  function liberer(quand) {
    partie.carte.libere = quand;
    retablir(quand);
  }
  function suivante(n, quand) {
    const x = partie.file.shift();
    if (!x) {
      finir();
      return;
    }
    const tour = sauve.tour[x.id] ?? 0;
    sauve.tour[x.id] = (tour + 1) % x.noms.length;
    const limite = n + mesures;
    partie.carte = {
      x,
      nom: x.noms[tour % x.noms.length],
      etats: {}, // par point : juste, faux, montre
      fautes: 0,
      aidee: false,
      // Première rencontre : la réponse s’allume si elle tarde.
      essai: !partie.vues.has(x.id) && (sauve.aide === 'toutes' || (sauve.aide && !sauve.su[x.id])),
      perdue: perdue(sauve, x.id), // l’aide revient, plus tôt
      depart: n,
      ouverte: quand,
      libre: quand + 0.15, // un appui parti pour la carte précédente ne compte pas
      limite,
      prevue: dateDe(limite),
      sonne: 0,
      libere: 0,
      fini: 0, // date de la dernière bonne réponse
      revele: false,
      guide: null,
      secours: quand + temps() * (perdue(sauve, x.id) ? 2 : 4),
    };
    partie.vues.add(x.id);
    partie.change = Infinity;
    retablir(quand);
    musique.buildBar = limite - 1;
    musique.dropBar = limite;
    vider();
    emballer(partie.carte.nom);
    dire(`${partie.carte.nom} : où agit ${objet}\u00a0?`);
  }
  const complet = (a) => a.x.effets.every((k) => a.etats[k]);

  function repondre(k) {
    const a = partie?.carte;
    if (!a || enPause || a.sonne || partie.finie) return;
    const t = audio.currentTime,
      point = niveau.points[k];
    if (t < a.libre || !point || a.etats[k] || complet(a)) return;
    if (a.x.cibles[k]) {
      etat(k, 'juste');
      noteDe(a.x.effets.filter((q) => a.etats[q] === 'juste').length);
      dire(`✓ ${point.dit}`, 'oui');
      if (a.guide) {
        a.guide = null;
        eteindre();
      }
      a.secours = t + temps() * 2;
      if (complet(a)) conclure(t);
    } else if (a.x.rares[k]) {
      hesiter(k);
      dire(`${point.dit} : ${a.x.rares[k]}`, 'doute');
    } else {
      a.fautes++;
      partie.serie = 0;
      etat(k, 'faux');
      sonFaux();
      dire(`✗ ${point.dit} : ${point.faux}.`, 'non');
      mesurer();
    }
  }
  // Tout est trouvé : le son se calme, et le drop part dès la mesure suivante.
  function conclure(t) {
    const a = partie.carte;
    let n = Math.ceil(partie.pas / 16);
    if (dateDe(n) - t < elan * temps()) n++;
    a.fini = t;
    hachoir.gain.cancelScheduledValues(t);
    hachoir.gain.setTargetAtTime(1, t, 0.02);
    if (n >= a.limite) return;
    a.limite = n;
    musique.dropBar = n;
    musique.buildBar = null;
    const reste = dateDe(n) - audio.currentTime;
    if (reste > 0.5) musique.riser(audio.currentTime, reste);
  }
  // Ce qui manque s’affiche tout seul, en jaune, avec la phrase à retenir.
  function reveler() {
    const a = partie.carte,
      { x } = a,
      oublis = x.effets.filter((k) => !a.etats[k]),
      rate = a.fautes > 0 || oublis.length > 0;
    a.revele = true;
    a.rate = rate;
    eteindre();
    for (const k of oublis) etat(k, 'montre');
    $('scene').classList.add('fini');
    if (!oublis.length) secouer();
    dire(`${rate ? '✗' : '✓'} ${a.nom} : ${x.retenir}`, rate ? 'non' : 'oui');
    // Trois mesures pour lire une correction, deux quand tout est bon.
    partie.change = a.limite + (rate || a.essai ? 3 : 2);
    noter(a);
    mesurer();
  }
  function noter(a) {
    const { id, effets } = a.x;
    if (a.rate) partie.serie = 0;
    else {
      partie.serie++;
      partie.points +=
        (a.aidee ? 50 : 100) * effets.length +
        Math.round(Math.max(0, a.prevue - a.sonne) / (temps() * 4)) * 25 +
        Math.min(10, partie.serie) * 10;
      if (partie.serie % 5 === 0) feliciter(`Série de ${partie.serie}`);
    }
    // Trouvée avec l’aide ou ratée, la carte revient bientôt, avec un autre médicament s’il y en a.
    if (a.rate || a.aidee) partie.file.splice(Math.min(partie.file.length, 3), 0, a.x);
    else partie.sues.add(id);
    if (a.rate && !a.essai) {
      partie.ratees.add(id);
      sauve.su[id] = 0;
    } else if (!a.rate && !a.aidee && !partie.ratees.has(id)) sauve.su[id] = 1;
    compterErreur(sauve, id, !a.rate, a.aidee);
    garder();
  }
  // Pas de majuscule au milieu d’une phrase, sauf pour les sigles.
  const bas = (nom) => (/^.[a-zà-ÿ]{2}/.test(nom) ? nom[0].toLowerCase() + nom.slice(1) : nom),
    titreDe = (x) => x.noms.join(', '),
    // « Bloque : canal sodique. Stimule : récepteur GABA‑A. »
    reponsesDe = (x) =>
      [
        ['-', niveau.verbe ?? 'Bloque'],
        ['+', 'Stimule'],
        ['±', 'Règle'],
      ]
        .map(([signe, verbe]) => [
          verbe,
          x.effets.filter((k) => x.cibles[k] === signe).map((k) => bas(niveau.points[k].dit)),
        ])
        .filter(([, dits]) => dits.length)
        .map(([verbe, dits]) => `${verbe} : ${dits.join(', ')}`)
        .join('<br>');
  function finir() {
    partie.finie = true;
    partie.carte = null;
    sauve.aide = false;
    const { cartes } = niveau,
      n = cartes.length,
      ratees = cartes.filter((x) => partie.ratees.has(x.id)),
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
      ? `${n - ratees.length} sur ${n} du premier coup`
      : maitrise;
    $('texte').textContent =
      `${partie.points.toLocaleString('fr-FR')} points${record ? ', ton record' : ''}. ${suite}`;
    $('revoir').innerHTML = ratees
      .map((x) => `<li><b>✗ ${titreDe(x)}</b> : ${x.retenir}</li>`)
      .join('');
    $('carnet').innerHTML = cartes
      .map(
        (x) =>
          `<tr><th>${
            partie.ratees.has(x.id)
              ? `<span class="rate">✗ ${titreDe(x)}</span>`
              : `<span class="su">✓ ${titreDe(x)}</span>`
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
      a.guide = a.x.effets.find((k) => !a.etats[k]);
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
  const element = (k) => $('dessin').querySelector(`[data-k="${k}"]`),
    pointsDe = () => $('dessin').querySelectorAll('.point');
  // Pose les points et les noms du niveau sur le dessin.
  function installer() {
    const { points, scene } = niveau;
    // Trois points de front : ils se serrent.
    const rangs = Object.values(points).map((p) => p.y);
    $('dessin').classList.toggle(
      'serre',
      rangs.some((y) => rangs.filter((z) => z === y).length > 2),
    );
    $('dessin').innerHTML =
      Object.entries(points)
        .map(
          ([k, { nom, note, x, y, l }], i) =>
            `<button class="point" type="button" data-k="${k}" style="left:${x}%;top:${y}%${l ? `;width:min(${l}%,180px)` : ''}">${nom}${note ? `<small>${note}</small>` : ''}<svg class="verrou" viewBox="0 0 24 24" aria-hidden="true"><path class="anse" d="M7.500 11V8a4.500 4.500 0 0 1 9 0v3"/><rect x="4" y="11" width="16" height="11" rx="2.500"/></svg><svg class="elan" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11"/><path class="stimule" d="M12 6v12M6 12h12"/><path class="module" d="M12 4.500v8M8 8.500h8M8 17h8"/></svg><kbd>${i + 1}</kbd></button>`,
        )
        .join('') +
      scene.noms
        .map(([nom, x, y]) => `<span class="nom" style="left:${x}%;top:${y}%">${nom}</span>`)
        .join('');
  }
  // Remet le plateau à neuf pour la carte en cours.
  function vider() {
    $('scene').classList.remove('fini', 'drop');
    for (const e of pointsDe()) e.className = 'point';
    voyants();
  }
  function eteindre() {
    for (const e of $('dessin').querySelectorAll('.guide')) e.classList.remove('guide');
  }
  // Pose l’état d’un point : juste en vert ✓, faux en rouge ✗, montré par le jeu en jaune.
  function etat(k, genre) {
    const a = partie.carte;
    a.etats[k] = genre;
    element(k).classList.remove('guide');
    element(k).classList.add(genre);
    element(k).classList.toggle('plus', a.x.cibles[k] !== '-');
    element(k).classList.toggle('regle', a.x.cibles[k] === '±');
    voyants();
  }
  function voyants() {
    const a = partie?.carte,
      genres = a ? a.x.effets.map((k) => a.etats[k] ?? '') : [];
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

  // ---------- Dessin ----------
  const toile = $('toile'),
    c = toile.getContext('2d'),
    f = $('formule').getContext('2d');
  const teinte = theme.hue,
    accent = `hsl(${teinte} 83% 77%)`,
    blanc = '#f2f5fb',
    voile = (a, clair = 77) => `hsl(${teinte} 83% ${clair}% / ${a})`;
  let L = 0,
    H = 0,
    fond = null, // décor et parties immobiles du dessin
    zone = null, // la place des points, en pixels
    traceFormule = 1,
    cadreFormule = null;
  // Hasard toujours identique : chaque détail garde sa place d’une image à l’autre.
  const hasard = (n, k) => Math.abs(Math.sin(n * 12.99 + k * 78.23) * 43758.55) % 1,
    borner = (x) => Math.max(0, Math.min(1, x));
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
    const b = $('dessin').getBoundingClientRect();
    zone = { x: b.left - r.left, y: b.top - r.top, l: b.width, h: b.height };
    $('dessin').classList.toggle(
      'rapproche',
      !$('dessin').classList.contains('serre') && (zone.h < 430 || zone.l < 400),
    );
    peintre.mouler(niveau.scene, { L, H, zone }, niveau.points);
    peintre.peindre(fond.getContext('2d'));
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
  // Le trouble, de 0 à 1 : il monte jusqu’à la limite, et retombe dès que tout est trouvé.
  function trouble(a, t) {
    const monte = (t) => borner((t - a.ouverte) / (a.prevue - a.ouverte));
    return a.fini ? Math.max(0, monte(a.fini) - (t - a.fini) * 2) : monte(t);
  }
  const peintre = decor({ c, teinte, accent, voile, hasard, borner, calme });
  function dessiner() {
    if (!L || !H || !fond) return;
    const enJeu = partie && !partie.finie,
      t = enJeu ? audio.currentTime : 0,
      a = enJeu ? partie.carte : null,
      battue = enJeu ? Math.max(0, (t - partie.debut) / temps()) : 0.75,
      dernier = enJeu ? partie.drops.findLast((d) => d <= t) : undefined;
    c.drawImage(fond, 0, 0, L, H);
    peintre.dessiner({
      genre: niveau.trouble,
      t,
      carte: a,
      battue: calme ? 0.75 : battue,
      bat: enJeu && !calme ? Math.max(0, 1 - (battue % 1) * 2.2) : 0,
      p: a && !a.libere ? trouble(a, t) : 0,
      // L’onde du drop, de 1 à 0.
      drop: dernier === undefined || calme ? 0 : Math.max(0, 1 - (t - dernier) / 0.9),
      fin: a ? dateDe(a.limite) : 0,
      temps: enJeu ? temps() : 0.5,
    });
    if (!enJeu) {
      f.clearRect(0, 0, 2000, 2000);
      return;
    }
    // La formule se construit en quatre temps.
    if (a && traceFormule < 1 && cadreFormule) {
      const part = calme ? 1 : Math.max(0.01, Math.min(1, (t - a.ouverte) / (temps() * 4)));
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
  $('dessin').addEventListener('pointerdown', (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    e.preventDefault();
    repondre(b.dataset.k);
  });
  // Au clavier, « Entrée » sur un bouton : un clic sans pointeur.
  $('dessin').addEventListener('click', (e) => {
    const b = e.target.closest('button');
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
    const n = /^[1-9]$/.test(e.key) ? e.key : /^(?:Digit|Numpad)([1-9])$/.exec(e.code)?.[1],
      k = Object.keys(niveau.points)[n - 1];
    if (enPause || !k || !partie.carte) return;
    e.preventDefault();
    repondre(k);
  });
  function choisir(n) {
    niveau = n;
    sauve = lire(n);
    installer();
    $('type').textContent = `Touche l’endroit où ${objet} agit`;
  }
  function accueillir() {
    const n = sues(niveau, sauve),
      total = niveau.cartes.length;
    $('distance').value = 1;
    $('dci').textContent = nomDuJeu;
    $('noms').innerHTML = '';
    vider();
    ajusterBoite($('dci'), $('noms'));
    dire(`${niveau.accueil} ${legende}`);
    mesurer();
    $('famille').textContent = titre ?? theme.label;
    $('nomNiveau').textContent = `${nomDuJeu} · ${niveau.nom}`;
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
        : `Tu trouves déjà ${n} carte${n > 1 ? 's' : ''} sur ${total} du premier coup.`;
    $('sans').hidden = !sauve.aide;
    taille();
  }
  choisir(niveaux[0]);
  accueillir();
}
