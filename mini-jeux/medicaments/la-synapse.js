'use strict';

{
  const $ = (id) => document.getElementById(id);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Contenu : une famille par fichier (contenu/synapse-….js) ----------
  const { niveaux, matiere, titre, objet = 'ce médicament' } = choisirFamille(),
    theme = themes[matiere];
  for (const n of niveaux) {
    // Les noms employés dans les phrases : « Récepteur D2 » plutôt que « D2 ».
    for (const k in n.points) n.points[k].dit ??= n.points[k].nom;
    n.cartes = n.cartes.map(([noms, cibles, retenir, rares = {}]) => ({
      id: noms[0],
      noms,
      cibles, // point : « - » s’il bloque, « + » s’il stimule, « ± » s’il règle
      effets: Object.keys(cibles),
      retenir,
      rares, // ni juste ni faux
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
      nomDuBilan('la-synapse'),
      niveaux.map((n) => [n.nom, sues(n, lire(n)), n.cartes.length]),
    );
  }

  // ---------- Musique ----------
  // Un morceau par niveau. Le son suit la synapse : haché quand le neurone s’emballe, vidé piste après
  // piste quand le message s’éteint, martelé quand le vaisseau bat. Tout revient au drop.
  const volume = 0.5,
    ouvert = 18000,
    voies = {};
  let audio,
    musique,
    voileSon,
    hachoir,
    muet = false;
  function ouvrirSon() {
    if (audio) return;
    audio = new (window.AudioContext || window.webkitAudioContext)();
    musique = new SprintMusic(audio);
    musique.bus.gain.value = muet ? 0 : volume;
    // Un filtre refermé un instant après une erreur, puis le volume que la synapse fait trembler.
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
  // Ce que la synapse malade fait au son, à chaque double croche.
  function troubler(pas, t) {
    const a = partie.carte;
    if (!a || a.sonne || a.fini) return;
    const p = trouble(a, t),
      d = 15 / partie.bpm;
    if (niveau.trouble === 'orage' && p > 0.12) {
      const n = p > 0.65 ? 2 : 1;
      for (let i = 0; i < n; i++) creuser(t + (i * d) / n, 1 - 0.8 * p, (0.6 * d) / n);
    } else if (niveau.trouble === 'battement' && pas % 4 === 0) creuser(t, 1 - 0.85 * p, d * 2.6);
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
      secours: quand + temps() * 4,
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
  // Tout est trouvé : la synapse se calme, et le drop part dès la mesure suivante.
  function conclure(t) {
    const a = partie.carte,
      n = Math.ceil(partie.pas / 16);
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
    garder();
  }
  // Pas de majuscule au milieu d’une phrase, sauf pour les sigles.
  const bas = (nom) => (/^.[a-zà-ÿ]{2}/.test(nom) ? nom[0].toLowerCase() + nom.slice(1) : nom),
    titreDe = (x) => x.noms.join(', '),
    // « Bloque : canal sodique. Stimule : récepteur GABA‑A. »
    reponsesDe = (x) =>
      [
        ['-', 'Bloque'],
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
      suite = `${ratees.length > 1 ? 'Ceux-ci ne sont pas encore sus : trouve-les' : 'Celui-ci n’est pas encore su : trouve-le'} du premier coup au prochain passage.`;
    else if (sauve.tempo < niveau.tempos.length - 1) {
      sauve.tempo++;
      suite = `Le tempo passe de ${partie.bpm} à ${niveau.tempos[sauve.tempo]}.`;
    } else suite = 'C’est le tempo maximal : ce niveau est terminé.';
    garder();
    musique.releasePad();
    if (!ratees.length) musique.jingle('promote', sauve.tempo);
    $('titre').textContent = ratees.length
      ? `${n - ratees.length} sur ${n} du premier coup`
      : 'Synapse maîtrisée';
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
    } else if (a.essai && !a.guide && t >= a.secours) {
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
  const element = (k) => $('synapse').querySelector(`[data-k="${k}"]`),
    pointsDe = () => $('synapse').querySelectorAll('.point');
  // Pose les points et les noms du niveau sur le dessin.
  function installer() {
    const { points, scene } = niveau;
    // Trois points de front : ils se serrent.
    const rangs = Object.values(points).map((p) => p.y);
    $('synapse').classList.toggle(
      'serre',
      rangs.some((y) => rangs.filter((z) => z === y).length > 2),
    );
    $('synapse').innerHTML =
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
    for (const e of $('synapse').querySelectorAll('.guide')) e.classList.remove('guide');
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

  // ---------- Dessin : les terminaisons, ce qui traverse la fente, et la cellule qui reçoit ----------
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
    zone = null,
    formes = null, // terminaisons et cibles du niveau, en pixels
    traceFormule = 1,
    cadreFormule = null;
  // Hasard toujours identique, pour des vésicules qui gardent leur place d’une image à l’autre.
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
    const b = $('synapse').getBoundingClientRect();
    zone = { x: b.left - r.left, y: b.top - r.top, l: b.width, h: b.height };
    $('synapse').classList.toggle(
      'rapproche',
      !$('synapse').classList.contains('serre') && (zone.h < 430 || zone.l < 400),
    );
    mouler();
    peindreCellules(fond.getContext('2d'));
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
  const enX = (x) => zone.x + (zone.l * x) / 100,
    enY = (y) => zone.y + (zone.h * y) / 100;
  // Convertit la scène du niveau (en %) en contours prêts à peindre.
  function mouler() {
    const { terminaux, cibles, sang } = niveau.scene;
    formes = {
      sang: sang && { haut: enY(sang.haut), bas: enY(sang.bas) },
      terminaux: terminaux.map(({ x, l, haut, bas, excite }) => {
        const cx = enX(x),
          w = (zone.l * l) / 200,
          a = Math.max(8, w * 0.2), // demi-largeur de l’axone
          y0 = haut ? enY(haut) : zone.y - 60,
          y1 = enY(bas),
          h = y1 - enY(haut ?? 0),
          col = y1 - h * 0.8, // où l’axone s’évase
          ventre = y1 - h * 0.32,
          contour = new Path2D();
        contour.moveTo(cx - a, y0);
        contour.lineTo(cx - a, col);
        contour.bezierCurveTo(cx - a, col + h * 0.2, cx - w, ventre - h * 0.22, cx - w, ventre);
        contour.bezierCurveTo(cx - w, y1 - h * 0.04, cx - w * 0.7, y1, cx - w * 0.45, y1);
        contour.lineTo(cx + w * 0.45, y1);
        contour.bezierCurveTo(cx + w * 0.7, y1, cx + w, y1 - h * 0.04, cx + w, ventre);
        contour.bezierCurveTo(cx + w, ventre - h * 0.22, cx + a, col + h * 0.2, cx + a, col);
        contour.lineTo(cx + a, y0);
        return { x: cx, w, a, y0, y1, h, col, ventre, excite, contour };
      }),
      cibles: cibles.map(({ x, l, haut, genre }) => ({
        x: enX(x) - (zone.l * l) / 200,
        l: (zone.l * l) / 100,
        y: enY(haut),
        genre,
      })),
    };
    // Chaque terminaison parle à la cellule placée dessous.
    for (const t of formes.terminaux)
      t.cible = formes.cibles.find((q) => t.x >= q.x && t.x <= q.x + q.l) ?? formes.cibles[0];
  }
  // Une vésicule et ses grains de messager.
  function vesicule(p, x, y, r) {
    p.beginPath();
    p.arc(x, y, r, 0, 7);
    p.fillStyle = `hsl(${teinte} 50% 26%)`;
    p.fill();
    p.stroke();
    p.fillStyle = accent;
    p.beginPath();
    for (let i = 0; i < 3; i++) {
      const q = (i / 3) * 6.28 + x;
      p.moveTo(x + Math.cos(q) * r * 0.45 + r * 0.18, y + Math.sin(q) * r * 0.45);
      p.arc(x + Math.cos(q) * r * 0.45, y + Math.sin(q) * r * 0.45, r * 0.18, 0, 7);
    }
    p.fill();
  }
  // Les récepteurs, plantés dans la membrane : deux battants et un passage.
  function recepteurs(p, x, l, y) {
    const pas = 34,
      n = Math.floor((l - 30) / pas);
    p.beginPath();
    for (let i = 0; i < n; i++) {
      const cx = x + l / 2 + (i - (n - 1) / 2) * pas;
      p.roundRect(cx - 7, y - 9, 5, 20, 2.5);
      p.roundRect(cx + 2, y - 9, 5, 20, 2.5);
    }
    p.fillStyle = `hsl(${teinte} 60% 62%)`;
    p.fill();
  }
  const corps = (p, { x, l, y }, bas = H + 30) => {
    const r = Math.min(26, l * 0.12);
    p.beginPath();
    p.moveTo(x, bas);
    p.lineTo(x, y + r);
    p.quadraticCurveTo(x, y, x + r, y);
    p.lineTo(x + l - r, y);
    p.quadraticCurveTo(x + l, y, x + l, y + r);
    p.lineTo(x + l, bas);
  };
  function peindreCellules(p) {
    p.lineJoin = p.lineCap = 'round';
    for (const t of formes.terminaux) {
      p.fillStyle = `hsl(${teinte} 50% 17%)`;
      p.fill(t.contour);
      p.lineWidth = 1.4;
      p.strokeStyle = voile(0.8);
      const r = Math.max(5, Math.min(11, t.w * 0.11)),
        n = Math.floor((t.w * 1.5) / (r * 2.6));
      // Deux rangs de vésicules, contre la membrane.
      for (let i = 0; i < n * 2 - 1; i++) {
        const rang = i < n ? 0 : 1,
          k = rang ? i - n + 0.5 : i;
        vesicule(
          p,
          t.x + (k - (n - 1) / 2) * r * 2.6,
          t.y1 - r * 1.9 - rang * r * 2.6 + (hasard(i, 2) - 0.5) * r * 0.7,
          r,
        );
      }
      p.lineWidth = 3;
      p.strokeStyle = accent;
      p.stroke(t.contour);
    }
    for (const q of formes.cibles) {
      if (q.genre !== 'neurone') continue; // le muscle et le vaisseau bougent
      corps(p, q);
      p.fillStyle = `hsl(${teinte} 50% 17%)`;
      p.fill();
      p.lineWidth = 3;
      p.strokeStyle = accent;
      p.stroke();
      recepteurs(p, q.x, q.l, q.y);
    }
  }

  // Le trouble, de 0 à 1 : il monte jusqu’à la limite, et retombe dès que tout est trouvé.
  function trouble(a, t) {
    const monte = (t) => borner((t - a.ouverte) / (a.prevue - a.ouverte));
    return a.fini ? Math.max(0, monte(a.fini) - (t - a.fini) * 2) : monte(t);
  }
  // L’influx descend l’axone, les vésicules s’ouvrent, le messager traverse la fente.
  function dessinerInflux(s, k, force) {
    const { x, w, a, y0, y1, cible } = s,
      descend = Math.min(1, k / 0.4),
      y = Math.max(y0, zone.y - 30) + descend * (y1 - Math.max(y0, zone.y - 30) - w * 0.25);
    if (k < 0.4) {
      c.lineCap = 'round';
      c.strokeStyle = voile(0.35 * force, 85);
      c.lineWidth = a * 1.7;
      c.beginPath();
      c.moveTo(x, y - 16);
      c.lineTo(x, y + 6);
      c.stroke();
      c.strokeStyle = `hsl(${teinte} 100% 94% / ${force})`;
      c.lineWidth = a * 0.7;
      c.stroke();
      return;
    }
    const part = (k - 0.4) / 0.6,
      n = Math.round(16 * force);
    c.fillStyle = `hsl(${teinte} 95% 86% / ${1 - part * 0.6})`;
    c.beginPath();
    for (let i = 0; i < n; i++) {
      const px = x + (hasard(i, 1) - 0.5) * w * 1.5 * (1 + part * 0.25),
        py = y1 + 2 + (cible.y - y1 - 6) * Math.min(1, part * (0.75 + hasard(i, 3) * 0.6));
      c.moveTo(px + 3.6, py);
      c.arc(px, py, 3.6, 0, 7);
    }
    c.fill();
  }
  // Le tracé de la cellule qui reçoit : des pointes serrées dans la crise, plates quand rien n’arrive.
  function dessinerTrace({ x, l, y }, battue, ampleur, serre) {
    const base = Math.min(H - 10, y + (zone.y + zone.h - y) * 0.86),
      h = Math.min(30, zone.h * 0.075) * ampleur;
    c.strokeStyle = `hsl(${teinte} 90% 88%)`;
    c.lineWidth = 2;
    c.lineJoin = 'round';
    c.beginPath();
    const large = 90 / serre;
    for (let px = 0; px <= l - 16; px += 3) {
      const k = (((px / large - battue * serre) % 1) + 1) % 1,
        rang = Math.floor(px / large - battue * serre),
        haut = 0.7 + 0.3 * hasard(rang, 1);
      const v =
        k < 0.12
          ? k / 0.12
          : k < 0.24
            ? 1 - ((k - 0.12) / 0.12) * 1.5
            : k < 0.36
              ? -0.5 + (k - 0.24) / 0.24
              : 0;
      c.lineTo(x + 8 + px, base - v * h * haut);
    }
    c.stroke();
  }
  // La fibre du muscle : ses stries se resserrent quand l’ordre passe.
  function dessinerMuscle(q, serre) {
    const { x, l } = q,
      y = q.y + serre * 7;
    corps(c, { x, l, y });
    c.fillStyle = `hsl(${teinte} 48% 22%)`;
    c.fill();
    c.save();
    c.clip();
    c.strokeStyle = voile(0.42);
    c.lineWidth = 3;
    c.beginPath();
    const pas = 17 - serre * 6;
    for (let px = x + l / 2 - Math.ceil(l / 2 / pas) * pas; px < x + l; px += pas) {
      c.moveTo(px, y);
      c.lineTo(px, H);
    }
    c.stroke();
    c.restore();
    corps(c, { x, l, y });
    c.strokeStyle = accent;
    c.lineWidth = 3;
    c.stroke();
    recepteurs(c, x, l, y);
  }
  // Un vaisseau couché : il gonfle à chaque battement, de plus en plus fort pendant la crise.
  // Il traverse toute la scène, derrière la boîte.
  function dessinerVaisseau(y, bas, courant, gonfle, r) {
    const x = -10,
      l = L + 20;
    c.fillStyle = `hsl(${teinte} 52% 18%)`;
    c.fillRect(x, y - gonfle, l, bas - y + 2 * gonfle);
    c.save();
    c.beginPath();
    c.rect(x, y - gonfle, l, bas - y + 2 * gonfle);
    c.clip();
    const pas = r * 3.4,
      n = Math.ceil(l / pas) + 2;
    c.strokeStyle = voile(0.7);
    c.fillStyle = `hsl(${teinte} 45% 34%)`;
    c.lineWidth = 1.3;
    for (let i = 0; i < n; i++) {
      const rang = i - Math.floor(courant);
      c.beginPath();
      c.ellipse(
        x + (i - 1 + (courant % 1) + hasard(rang, 1) * 0.5) * pas,
        y + (bas - y) * (0.22 + 0.56 * hasard(rang, 3)),
        r,
        r * 0.62,
        hasard(rang, 4) * 3,
        0,
        7,
      );
      c.fill();
      c.stroke();
    }
    c.restore();
    c.strokeStyle = accent;
    c.lineWidth = 3;
    c.beginPath();
    c.moveTo(x, y - gonfle);
    c.lineTo(x + l, y - gonfle);
    c.moveTo(x, bas + gonfle);
    c.lineTo(x + l, bas + gonfle);
    c.stroke();
  }
  function dessiner() {
    if (!L || !H || !fond) return;
    const enJeu = partie && !partie.finie,
      t = enJeu ? audio.currentTime : 0,
      a = enJeu ? partie.carte : null,
      battue = enJeu ? Math.max(0, (t - partie.debut) / temps()) : 0.75,
      b = calme ? 0.75 : battue,
      bat = enJeu && !calme ? Math.max(0, 1 - (battue % 1) * 2.2) : 0,
      p = a && !a.libere ? trouble(a, t) : 0,
      genre = niveau.trouble;
    c.drawImage(fond, 0, 0, L, H);
    // L’onde du drop part de la fente.
    const dernier = enJeu ? partie.drops.findLast((d) => d <= t) : undefined,
      drop = dernier === undefined || calme ? 0 : Math.max(0, 1 - (t - dernier) / 0.9);
    if (drop) {
      c.strokeStyle = voile(0.5 * drop);
      c.lineWidth = 10 * drop;
      c.beginPath();
      c.arc(zone.x + zone.l / 2, zone.y + zone.h * 0.62, (1 - drop) * L * 0.6, 0, 7);
      c.stroke();
    }
    const force = genre === 'panne' ? 1 - 0.95 * p : 1; // ce qui passe encore
    if (formes.sang) {
      // La lévodopa quitte le sang pour le neurone.
      const { haut, bas } = formes.sang;
      dessinerVaisseau(haut, bas, b * 0.4, 0, Math.max(4, (bas - haut) * 0.13));
      const s = formes.terminaux[0];
      c.fillStyle = `hsl(${teinte} 95% 86% / ${0.35 + 0.65 * force})`;
      for (let i = 0; i < Math.round(5 * force); i++) {
        const k = (b * 0.5 + i / 5) % 1;
        c.beginPath();
        c.arc(s.x + (hasard(i, 6) - 0.5) * s.a, bas + 4 + k * s.h * 0.3, 3.4, 0, 7);
        c.fill();
      }
    }
    for (const q of formes.cibles) {
      if (q.genre === 'muscle') dessinerMuscle(q, bat * force);
      else if (q.genre === 'vaisseau')
        dessinerVaisseau(
          q.y,
          zone.y + zone.h - 6,
          b * 0.35,
          bat * (1.5 + 11 * p),
          Math.max(5, zone.h * 0.022),
        );
      else {
        // La cellule s’éclaire à chaque message reçu.
        const eclat = genre === 'orage' ? 0.08 + bat * 0.12 + p * (0.12 + 0.2 * bat) : 0.22 * force;
        corps(c, q);
        c.fillStyle = voile(eclat, 80);
        c.fill();
        dessinerTrace(
          q,
          b,
          genre === 'orage' ? 0.35 + p * 1.1 : force * 0.8,
          genre === 'orage' ? 1 + Math.round(p * 3) : 1,
        );
      }
    }
    for (const s of formes.terminaux) {
      // Le neurone qui s’emballe tire deux, puis quatre fois par temps ; son frein garde le pas.
      const vite = s.excite ? (p > 0.65 ? 4 : p > 0.3 ? 2 : 1) : 1;
      for (let i = 0; i < 2; i++) {
        // L’influx d’avant finit sa course dans la fente.
        const k = ((b * vite) % 1) * 0.5 + i * 0.5;
        dessinerInflux(s, k, s.excite || genre !== 'orage' ? force : 0.6);
      }
    }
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
  $('synapse').addEventListener('pointerdown', (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    e.preventDefault();
    repondre(b.dataset.k);
  });
  // Au clavier, « Entrée » sur un bouton : un clic sans pointeur.
  $('synapse').addEventListener('click', (e) => {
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
    $('dci').textContent = 'La synapse';
    $('noms').innerHTML = '';
    vider();
    ajusterBoite($('dci'), $('noms'));
    dire(`${niveau.accueil} Un verrou : il bloque. Un plus : il stimule.`);
    mesurer();
    $('famille').textContent = titre ?? theme.label;
    $('nomNiveau').textContent = `La synapse · ${niveau.nom}`;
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
