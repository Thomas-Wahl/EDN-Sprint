'use strict';

{
  const $ = (id) => document.getElementById(id);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const theme = themes.nephro,
    { grandeurs, situations, morceau } = cours,
    cles = Object.keys(grandeurs);
  document.documentElement.style.setProperty('--subject-hue', theme.hue);
  $('embleme').setAttribute('d', marks[theme.emblem]);

  // ---------- Progression : « su » vaut 1 quand la situation est trouvée en entier, sans aide ----------
  const cle = 'edn-sprint-cours-robinet';
  const vide = { su: {}, posees: {}, justes: {}, finis: 0 };
  let sauve = vide;
  try {
    sauve = { ...vide, ...JSON.parse(localStorage.getItem(cle)) };
  } catch {}
  function garder() {
    try {
      localStorage.setItem(cle, JSON.stringify(sauve));
    } catch {}
    noterBilan('cours-robinet', [
      ['Situations', situations.filter((s) => sauve.su[s.id]).length, situations.length],
    ]);
  }
  // Les questions déjà ratées dans le jeu principal. Sa sauvegarde est lue, jamais modifiée ; si elle
  // n’existe pas encore, l’ouverture est annulée pour ne pas en créer une vide.
  const ratees = new Map();
  try {
    const demande = indexedDB.open('edn-sprint');
    demande.onupgradeneeded = () => demande.transaction.abort();
    demande.onsuccess = () => {
      const base = demande.result;
      if (!base.objectStoreNames.contains('reponses')) return base.close();
      const lecture = base.transaction('reponses').objectStore('reponses').getAll();
      lecture.onsuccess = () => {
        for (const a of lecture.result)
          if (a.outcome === 'incorrect' || a.outcome === 'timeout')
            ratees.set(a.card, (ratees.get(a.card) ?? 0) + 1);
        base.close();
      };
    };
  } catch {}

  // ---------- Musique ----------
  const volume = 0.5,
    bpm = 92,
    pasMusique = 15 / bpm;
  let audio,
    musique,
    muet = false,
    prochain = 0,
    pas = 0;
  function ouvrirSon() {
    if (audio) return;
    audio = new (window.AudioContext || window.webkitAudioContext)();
    musique = new SprintMusic(audio);
    musique.bus.gain.value = muet ? 0 : volume;
  }
  // Plus le joueur enchaîne, plus le morceau se remplit ; pendant une lecture, il s’allège.
  function couche() {
    if (partie.phase === 'manipuler') return 1;
    return Math.min(4, 2 + Math.floor(partie.serie / 4)) - (partie.attend ? 1 : 0);
  }
  function jouer() {
    const t = audio.currentTime;
    if (prochain < t - 0.2) prochain = t + 0.05;
    while (prochain < t + 0.12) {
      musique.pulse(pas++, pasMusique, couche(), theme, morceau, 1, prochain);
      prochain += pasMusique;
    }
  }

  // ---------- Machine : ce que chaque grandeur vaut, et ce qu’elle affiche ----------
  const signe = (v) => (v > 0.25 ? 1 : v < -0.25 ? -1 : 0),
    mots = { 1: '↑ monte', 0: '= stable', '-1': '↓ baisse' };
  const etat = Object.fromEntries(cles.map((k) => [k, { but: 0, v: 0, connu: true }]));
  let robinet = 0, // -1 fermé, 1 grand ouvert
    robinetBut = null, // sinon il suit l’aldostérone
    flot = 1, // quantité de sel qui arrive
    barrage = null;
  for (const k of cles)
    $(cles.indexOf(k) < 3 ? 'chaine' : 'jauges').insertAdjacentHTML(
      'beforeend',
      `<div class="noeud" id="n-${k}"><b>${grandeurs[k]}</b><em></em><span class="niveau" aria-hidden="true"><i></i></span></div>`,
    );
  const noeud = (k) => $(`n-${k}`);
  function habiller(k, classe = '', texte) {
    const e = etat[k];
    noeud(k).className = `noeud ${e.connu ? '' : 'muet'} ${classe}`;
    noeud(k).querySelector('em').textContent = texte ?? (e.connu ? mots[signe(e.but)] : '');
  }
  function regler(k, but, classe) {
    etat[k].but = but;
    etat[k].connu = true;
    habiller(k, classe);
  }
  // Machine au repos. « muette » : rien n’est encore connu du cas.
  function reposer(muette) {
    robinetBut = null;
    flot = 1;
    barrage = null;
    for (const k of cles) {
      etat[k].but = 0;
      etat[k].connu = !muette;
      habiller(k, '', muette ? '' : 'normal');
    }
  }
  function installer(cas) {
    reposer(true);
    barrage = cas.barrage ?? null;
    flot = cas.flot ?? 1;
    if (cas.robinet !== undefined) robinetBut = cas.robinet;
    for (const [k, v] of Object.entries(cas.donne)) regler(k, v, 'frappe');
  }
  function achever(cas) {
    for (const k of cles) if (cas.etat[k] !== undefined && !etat[k].connu) regler(k, cas.etat[k]);
  }

  // ---------- Partie ----------
  let partie = null,
    enPause = false,
    finA = 0;
  const dire = (texte, genre = '') => {
    $('dit').textContent = texte
      .replace(/ ([:;?!»])/g, '\u00a0$1')
      .replace(/(\d) (mmol)/g, '$1\u00a0$2');
    $('dit').className = genre;
  };
  function montrer(lequel) {
    for (const id of ['glissiere', 'sens', 'choix', 'continuer']) $(id).hidden = id !== lequel;
  }
  // « Suite » : le joueur lit à son rythme.
  function attendre(ensuite, texte = 'Suite') {
    partie.attend = ensuite;
    partie.libre = performance.now() + 500; // un double appui ne passe pas la lecture
    $('suite').textContent = texte;
    setTimeout(() => {
      if (partie?.attend !== ensuite) return;
      montrer('continuer');
      if (!enPause) $('suite').focus({ preventScroll: true });
    }, 450);
  }
  function poursuivre() {
    if (!partie?.attend || enPause || performance.now() < partie.libre) return;
    const ensuite = partie.attend;
    partie.attend = null;
    ensuite();
  }
  function annoncer(nom, coup = '', question = false) {
    $('nomCas').textContent = nom;
    $('coup').textContent = coup;
    $('cause').classList.toggle('question', question);
  }
  function avancer(fait, total, partDebut, partFin) {
    $('avancement').value = partDebut + (partFin - partDebut) * Math.min(1, fait / total);
  }
  async function lancer() {
    ouvrirSon();
    await holdClock(audio, false);
    prochain = 0;
    pas = 0;
    musique.resetArrangement();
    partie = {
      phase: '',
      serie: 0,
      attend: null,
      libre: 0,
      demande: null,
      trouvees: {},
      manquees: {},
    };
    $('accueil').hidden = $('bilan').hidden = true;
    $('pause').disabled = false;
    if (sauve.finis) predire();
    else manipuler(0);
  }

  // ---------- 1. Manipuler ----------
  const gestes = [
    {
      nom: 'Voici le robinet',
      coup: 'L’aldostérone l’ouvre et le ferme.',
      consigne: 'Ouvre-le en grand.',
      bouts: ['Fermé', 'Ouvert'],
      depart: 50,
      but: (x) => x >= 96,
      robinet: (x) => x / 50 - 1,
      retenir: 'Ouvert : le sel rentre dans le sang, le potassium et l’acide partent dans l’urine.',
    },
    {
      nom: 'Voici le robinet',
      coup: 'L’aldostérone l’ouvre et le ferme.',
      consigne: 'Maintenant, ferme-le.',
      bouts: ['Fermé', 'Ouvert'],
      depart: 100,
      but: (x) => x <= 4,
      robinet: (x) => x / 50 - 1,
      retenir: 'Fermé : le sel fuit, le potassium et l’acide restent.',
    },
    {
      nom: 'Qui commande l’aldostérone ?',
      coup: 'Le rein surveille le volume de sang.',
      consigne: 'Fais baisser le volume de sang.',
      bouts: ['Bas', 'Normal'],
      depart: 100,
      but: (x) => x <= 4,
      retenir:
        'Volume bas, rénine, aldostérone, robinet ouvert : le rein garde le sel pour remonter le volume.',
    },
  ];
  function manipuler(n) {
    const g = gestes[n];
    Object.assign(partie, {
      phase: 'manipuler',
      geste: g,
      gesteFini: false,
      secours: audio.currentTime + 5,
    });
    $('etape').textContent = '1 · Manipuler';
    avancer(n, gestes.length, 0, 0.12);
    if (n !== 1) reposer(false);
    annoncer(g.nom, g.coup);
    $('moins').textContent = g.bouts[0];
    $('plus').textContent = g.bouts[1];
    $('curseur').value = g.depart;
    $('curseur').setAttribute('aria-label', n < 2 ? 'Ouverture du robinet' : 'Volume de sang');
    $('curseur').disabled = false;
    tourner();
    montrer('glissiere');
    dire(g.consigne);
    partie.suivant = () => (n + 1 < gestes.length ? manipuler(n + 1) : predire());
  }
  function tourner() {
    const g = partie.geste,
      x = +$('curseur').value;
    if (g.robinet) {
      const r = g.robinet(x);
      for (const [k, v] of [
        ['aldosterone', r],
        ['sel', -r],
        ['potassium', -r],
        ['acide', -r],
      ])
        regler(k, v);
      for (const k of ['volume', 'renine']) ((etat[k].connu = false), habiller(k));
    } else {
      const manque = 1 - x / 100;
      regler('volume', -manque);
      regler('renine', manque);
      regler('aldosterone', manque);
      regler('sel', -manque);
      for (const k of ['potassium', 'acide']) ((etat[k].connu = false), habiller(k));
    }
  }
  $('curseur').oninput = () => {
    if (partie?.phase !== 'manipuler' || partie.gesteFini || enPause) return;
    partie.secours = Infinity;
    $('glissiere').classList.remove('guide');
    tourner();
    const x = +$('curseur').value;
    if (Math.floor(x / 10) !== partie.cran) {
      partie.cran = Math.floor(x / 10);
      musique.sfx('select', partie.cran);
    }
    if (!partie.geste.but(x)) return;
    partie.gesteFini = true;
    $('curseur').disabled = true;
    musique.sfx('right', 2, 3);
    dire(partie.geste.retenir, 'oui');
    const suivant = partie.suivant;
    // La réaction en chaîne a le temps de se voir.
    attendre(suivant);
  };

  // ---------- 2. Prédire ----------
  const melanger = (liste) =>
    liste
      .map((x) => [Math.random(), x])
      .sort((a, b) => a[0] - b[0])
      .map((x) => x[1]);
  function predire() {
    partie.phase = 'predire';
    // La première fois, du plus simple au plus fin ; ensuite, au hasard.
    partie.file = (sauve.finis ? melanger(situations) : [...situations]).map((cas) => ({
      cas,
      aide: !sauve.su[cas.id],
    }));
    partie.total = partie.file.length;
    partie.faites = 0;
    $('etape').textContent = '2 · Prédire';
    situer();
  }
  function situer() {
    const tour = partie.file.shift();
    if (!tour) return verifier();
    Object.assign(partie, { tour, rang: 0, propre: true });
    avancer(partie.faites, partie.total, 0.12, 0.72);
    installer(tour.cas);
    annoncer(tour.cas.nom, tour.cas.coup);
    demander();
  }
  function demander() {
    const { tour, rang } = partie,
      demande = tour.cas.demandes[rang];
    if (!demande) return conclure();
    partie.demande = demande;
    partie.libre = performance.now() + 200;
    partie.secours = tour.aide ? audio.currentTime + 4.5 : Infinity;
    for (const b of $('sens').children) b.className = '';
    montrer('sens');
    habiller(demande[0], 'demande', '?');
    dire(`${grandeurs[demande[0]]} : que se passe-t-il ?`);
  }
  function repondre(v) {
    if (!partie?.demande || enPause || performance.now() < partie.libre) return;
    const [k, juste, pourquoi] = partie.demande,
      bouton = $('sens').children[v + 1],
      { cas } = partie.tour;
    partie.demande = null;
    partie.secours = Infinity;
    for (const b of $('sens').children) b.classList.remove('guide');
    if (partie.guidee) partie.propre = false;
    partie.rang++;
    if (v === juste) {
      bouton.classList.add('juste');
      if (!partie.guidee) partie.serie++;
      musique.sfx('right', partie.rang - 1, cas.demandes.length);
      regler(k, juste, 'juste');
      dire(`✓ ${pourquoi}`, 'oui');
      const { tour, rang } = partie;
      partie.guidee = false;
      // Assez pour voir la machine réagir ; la phrase complète vient à la fin du cas.
      minuter(
        Math.max(1.4, pourquoi.length * 0.032),
        () => partie.tour === tour && partie.rang === rang && demander(),
      );
    } else {
      partie.guidee = false;
      partie.propre = false;
      partie.serie = 0;
      bouton.classList.add('faux');
      musique.sfx('wrong');
      regler(k, juste, 'montre');
      dire(`✗ ${grandeurs[k]} ${mots[juste][0]}. ${pourquoi}`, 'non');
      attendre(demander);
    }
  }
  function conclure() {
    const { tour, propre } = partie,
      { cas } = tour;
    achever(cas);
    dire(cas.retenir, 'oui');
    if (!propre) {
      partie.manquees[cas.id] = true;
      sauve.su[cas.id] = 0;
      // Trouvé avec l’aide ou raté : le cas revient une fois, sans aide.
      if (!tour.retour) partie.file.push({ cas, aide: false, retour: true });
      else partie.faites++;
    } else {
      sauve.su[cas.id] = 1;
      partie.trouvees[cas.id] = true;
      partie.faites++;
      musique.sfx('bonus', Math.min(4, partie.faites));
    }
    garder();
    attendre(situer);
  }

  // ---------- 3. Vérifier : cinq questions de la banque ----------
  const nombre = 5;
  function verifier() {
    partie.phase = 'verifier';
    $('etape').textContent = '3 · Vérifier';
    // D’abord ce qui a été raté dans le jeu principal, puis dans ce cours, puis le moins posé.
    const poids = (cas) => {
      const { posees, proches } = questionsDuCours[cas.id],
        fautes = [...posees.map((q) => q.id), ...proches].reduce(
          (n, id) => n + (ratees.get(id) ?? 0),
          0,
        ),
        vues = posees.reduce((n, q) => n + (sauve.posees[q.id] ?? 0), 0);
      return fautes * 10 + (partie.manquees[cas.id] ? 3 : 0) - vues * 2 + Math.random();
    };
    partie.questions = situations
      .map((cas) => [poids(cas), cas])
      .sort((a, b) => b[0] - a[0])
      .slice(0, nombre)
      .map(([, cas]) => ({
        cas,
        q: melanger(questionsDuCours[cas.id].posees).sort(
          (a, b) =>
            (sauve.posees[a.id] ?? 0) - (sauve.posees[b.id] ?? 0) ||
            (ratees.get(b.id) ?? 0) - (ratees.get(a.id) ?? 0),
        )[0],
      }));
    partie.reussies = 0;
    partie.fautives = [];
    reposer(true);
    annoncer('Cinq vraies questions', 'La même idée, sans la machine.');
    dire('Pense au robinet : ouvert ou fermé ?');
    avancer(0, nombre, 0.72, 1);
    attendre(() => interroger(0), 'C’est parti');
  }
  function interroger(n) {
    const x = partie.questions[n];
    if (!x) return finir();
    partie.question = n;
    partie.libre = performance.now() + 300;
    reposer(true);
    annoncer(x.q.question, '', true);
    dire(`Question ${n + 1} sur ${nombre}`);
    x.ordre = melanger(x.q.reponses);
    $('choix').innerHTML = x.ordre
      .map((r, i) => `<button type="button" data-r="${i}">${r}<kbd>${i + 1}</kbd></button>`)
      .join('');
    montrer('choix');
    x.ouverte = true;
  }
  function choisir(i) {
    const x = partie?.questions?.[partie.question];
    if (!x?.ouverte || enPause || performance.now() < partie.libre || !x.ordre[i]) return;
    x.ouverte = false;
    const juste = x.ordre.indexOf(x.q.reponses[0]),
      boutons = $('choix').children,
      bon = i === juste;
    sauve.posees[x.q.id] = (sauve.posees[x.q.id] ?? 0) + 1;
    sauve.justes[x.q.id] = bon ? 1 : 0;
    boutons[i].classList.add(bon ? 'juste' : 'faux');
    if (bon) {
      partie.reussies++;
      partie.serie++;
      musique.sfx('right', partie.question, nombre);
    } else {
      partie.serie = 0;
      partie.fautives.push(x);
      boutons[juste].classList.add('montre');
      musique.sfx('wrong');
    }
    garder();
    // La machine rejoue le mécanisme derrière la question.
    installer(x.cas);
    achever(x.cas);
    dire(`${bon ? '✓' : '✗'} ${x.cas.retenir}`, bon ? 'oui' : 'non');
    avancer(partie.question + 1, nombre, 0.72, 1);
    const n = partie.question + 1,
      cette = partie;
    minuter(1.4, () => partie === cette && attendre(() => interroger(n)));
  }
  function finir() {
    partie.phase = 'fin';
    sauve.finis++;
    garder();
    musique.releasePad();
    if (partie.reussies === nombre) musique.jingle('promote', 2);
    $('titre').textContent = `${partie.reussies} sur ${nombre} aux vraies questions`;
    $('texte').textContent =
      'Une seule idée : l’aldostérone ouvre le robinet qui garde le sel et jette le potassium.';
    $('revoir').innerHTML = partie.fautives
      .map((x) => `<li><b>✗ ${x.q.question}</b> ${x.q.reponses[0]}</li>`)
      .join('');
    $('carnet').innerHTML = situations
      .map((cas) => {
        const su = sauve.su[cas.id],
          fleches = ['renine', 'aldosterone', 'potassium']
            .filter((k) => cas.etat[k] !== undefined)
            .map(
              (k) =>
                `<span>${k === 'potassium' ? 'Potassium' : grandeurs[k]} ${mots[cas.etat[k]][0]}</span>`,
            )
            .join(' ');
        return `<tr><th><span class="${su ? 'su' : 'rate'}">${su ? '✓' : '✗'} ${cas.nom}</span></th><td>${fleches}</td></tr>`;
      })
      .join('');
    $('pause').disabled = true;
    $('bilan').hidden = false;
    $('bilan').scrollTop = 0;
    finA = performance.now();
    $('encore').focus({ preventScroll: true });
  }

  // ---------- Horloge : celle du son, qui s’arrête avec la pause ----------
  let rendezVous = [];
  const minuter = (duree, action) => rendezVous.push([audio.currentTime + duree, action]);
  setInterval(() => {
    if (!partie || partie.phase === 'fin' || enPause) return;
    jouer();
    const t = audio.currentTime,
      prets = rendezVous.filter(([quand]) => quand <= t);
    rendezVous = rendezVous.filter(([quand]) => quand > t);
    for (const [, action] of prets) action();
    if (t < partie.secours) return;
    // Il hésite : la bonne réponse s’allume, et le cas reviendra sans aide.
    partie.secours = Infinity;
    if (partie.phase === 'manipuler') $('glissiere').classList.add('guide');
    else if (partie.demande) {
      partie.guidee = true;
      $('sens').children[partie.demande[1] + 1].classList.add('guide');
    }
  }, 25);

  // ---------- Dessin ----------
  const toile = $('toile'),
    c = toile.getContext('2d'),
    teinte = theme.hue,
    accent = `hsl(${teinte} 83% 77%)`,
    ions = {
      sel: { nom: 'Na⁺', couleur: accent },
      potassium: { nom: 'K⁺', couleur: '#cfa6ff' },
      acide: { nom: 'H⁺', couleur: '#f2f5fb' },
    };
  let L = 0,
    H = 0,
    tube = null,
    boites = {},
    grains = [],
    naissances = { sel: 0, potassium: 0, acide: 0 },
    angle = 0,
    avant = 0;
  function taille() {
    const s = $('scene').getBoundingClientRect(),
      d = Math.min(2, devicePixelRatio || 1);
    L = s.width;
    H = s.height;
    if (!L || !H) return;
    toile.width = Math.round(L * d);
    toile.height = Math.round(H * d);
    c.setTransform(d, 0, 0, d, 0, 0);
    const place = (e) => {
      const r = e.getBoundingClientRect();
      return { x: r.left - s.left, y: r.top - s.top, l: r.width, h: r.height };
    };
    const t = place($('tube')),
      h = Math.min(t.h, 380);
    tube = { ...t, y: t.y + (t.h - h) / 2, h };
    boites = Object.fromEntries(cles.map((k) => [k, place(noeud(k))]));
    // Le tube est déjà plein quand il apparaît.
    grains = [];
    for (let i = 0; i < 90; i++) couler(0.05);
    dessiner();
  }
  const doux = (v) => v * v * (3 - 2 * v);
  // Un ion suit une ligne brisée de points, à vitesse constante.
  function naitre(genre, chemin) {
    grains.push({ genre, chemin, d: 0, phase: Math.random() * 7 });
  }
  function semer(dt) {
    const { x, y, l, h } = tube,
      ouvert = (robinet + 1) / 2,
      urine = (n) => y + h * (0.1 + 0.16 * n),
      sang = (n) => y + h * (0.76 + 0.16 * n),
      na = x + l * 0.36,
      k = x + l * 0.7,
      r = Math.random;
    naissances.sel += dt * 2.6 * flot;
    while (naissances.sel >= 1) {
      naissances.sel--;
      const u = urine(r()),
        b = sang(r());
      // Plus le robinet est ouvert, plus le sel quitte l’urine.
      if (r() < 0.08 + 0.86 * ouvert)
        naitre('sel', [
          [x - 10, u],
          [na, u],
          [na, b],
          [x + l + 10, b],
        ]);
      else
        naitre('sel', [
          [x - 10, u],
          [x + l + 10, u],
        ]);
    }
    for (const [genre, rythme] of [
      ['potassium', 1.9],
      ['acide', 1.1],
    ]) {
      naissances[genre] += dt * rythme;
      while (naissances[genre] >= 1) {
        naissances[genre]--;
        const b = sang(r()),
          u = urine(r()),
          sortie = k + (genre === 'potassium' ? -1 : 1) * l * 0.055 * ouvert;
        if (r() < 0.05 + 0.85 * ouvert)
          naitre(genre, [
            [x - 10, b],
            [sortie, b],
            [sortie, u],
            [x + l + 10, u],
          ]);
        else
          naitre(genre, [
            [x - 10, b],
            [x + l + 10, b],
          ]);
      }
    }
  }
  function fleche(points, couleur, epaisseur, tirets) {
    c.strokeStyle = c.fillStyle = couleur;
    c.lineWidth = epaisseur;
    c.setLineDash(tirets ?? []);
    c.beginPath();
    points.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y)));
    c.stroke();
    c.setLineDash([]);
    const [a, b] = points.slice(-2),
      o = Math.atan2(b[1] - a[1], b[0] - a[0]);
    c.save();
    c.translate(b[0], b[1]);
    c.rotate(o);
    c.beginPath();
    c.moveTo(2, 0);
    c.lineTo(-8, -6);
    c.lineTo(-8, 6);
    c.fill();
    c.restore();
  }
  // Panneau « stop » : un médicament coupe l’ordre à cet endroit.
  function stopper(x, y, r) {
    c.beginPath();
    for (let i = 0; i < 8; i++)
      c.lineTo(
        x + r * Math.cos((i + 0.5) * (Math.PI / 4)),
        y + r * Math.sin((i + 0.5) * (Math.PI / 4)),
      );
    c.closePath();
    c.fillStyle = '#0b1020';
    c.fill();
    c.strokeStyle = '#f2f5fb';
    c.lineWidth = 2.5;
    c.stroke();
    c.beginPath();
    c.moveTo(x - r * 0.5, y);
    c.lineTo(x + r * 0.5, y);
    c.lineWidth = 4;
    c.stroke();
  }
  function dessiner() {
    if (!L || !H || !tube) return;
    const { x, y, l, h } = tube,
      ouvert = (robinet + 1) / 2,
      petit = l < 420,
      police = petit ? 13 : 16,
      haut = y + h * 0.33,
      bas = y + h * 0.7,
      milieu = (haut + bas) / 2;
    const ciel = c.createLinearGradient(0, 0, 0, H);
    ciel.addColorStop(0, `hsl(${teinte} 53% 17%)`);
    ciel.addColorStop(1, `hsl(${teinte} 40% 6%)`);
    c.fillStyle = ciel;
    c.fillRect(0, 0, L, H);

    // Urine en haut, sang en bas, la paroi entre les deux.
    c.fillStyle = `hsl(${teinte} 60% 60% / .13)`;
    c.fillRect(x, y, l, haut - y);
    c.fillStyle = 'hsl(350 60% 50% / .16)';
    c.fillRect(x, bas, l, y + h - bas);
    c.fillStyle = `hsl(${teinte} 40% 13%)`;
    c.fillRect(x, haut, l, bas - haut);
    c.strokeStyle = `hsl(${teinte} 60% 60% / .75)`;
    c.lineWidth = 2;
    c.beginPath();
    for (const v of [y, haut, bas, y + h]) (c.moveTo(x, v), c.lineTo(x + l, v));
    c.stroke();
    // Les deux passages, d’autant plus larges que le robinet est ouvert.
    const na = x + l * 0.36,
      k = x + l * 0.7;
    for (const [px, base] of [
      [na, l * 0.05],
      [k, l * 0.11],
    ]) {
      const demi = base * (0.25 + 0.95 * ouvert);
      c.fillStyle = '#050914';
      c.fillRect(px - demi, haut - 1, demi * 2, bas - haut + 2);
      c.strokeStyle = accent;
      c.lineWidth = 2;
      c.beginPath();
      for (const cote of [-1, 1])
        (c.moveTo(px + cote * demi, haut), c.lineTo(px + cote * demi, bas));
      c.stroke();
    }

    // Les ordres : volume, rénine, aldostérone, puis la cellule.
    const v = boites.volume,
      r = boites.renine,
      a = boites.aldosterone,
      cote = r.y > v.y + v.h / 2, // chaîne en colonne
      lien = (de, vers) =>
        cote
          ? [
              [de.x + de.l / 2, de.y + de.h + 3],
              [de.x + de.l / 2, vers.y - 4],
            ]
          : [
              [de.x + de.l + 2, de.y + de.h / 2],
              [vers.x - 3, de.y + de.h / 2],
            ],
      actif = (cle) => (Math.abs(etat[cle].v) > 0.25 && etat[cle].connu ? accent : '#62718f'),
      roue = {
        x: (na + k) / 2 - l * 0.02,
        y: milieu,
        r: Math.min(petit ? 24 : 34, (bas - haut) * 0.36),
      };
    fleche(lien(v, r), actif('volume'), 3);
    fleche(lien(r, a), barrage === 'angiotensine' ? '#62718f' : actif('renine'), 3);
    const depart = cote ? [a.x + a.l + 3, a.y + a.h / 2] : [a.x + a.l / 2, a.y + a.h + 3],
      coude = cote
        ? [
            [x - (x - a.x - a.l) / 2, depart[1]],
            [x - (x - a.x - a.l) / 2, milieu],
            [x - 3, milieu],
          ]
        : [[depart[0], y - 5]];
    fleche([depart, ...coude], barrage === 'cellule' ? '#62718f' : actif('aldosterone'), 3, [7, 6]);
    if (cote || petit) {
      // Dans la paroi, l’ordre rejoint la roue.
      c.setLineDash([4, 7]);
      c.strokeStyle = `hsl(${teinte} 60% 60% / .5)`;
      c.beginPath();
      if (cote) (c.moveTo(x, milieu), c.lineTo(na - l * 0.07, milieu));
      c.stroke();
      c.setLineDash([]);
    }
    if (barrage === 'angiotensine') {
      const [[ax, ay], [bx, by]] = lien(r, a);
      stopper((ax + bx) / 2, (ay + by) / 2, Math.min(13, Math.hypot(bx - ax, by - ay) / 2 + 2));
    } else if (barrage === 'cellule')
      cote ? stopper(coude[1][0], milieu, 14) : stopper(depart[0], (depart[1] + y) / 2, 9);

    // Les ions.
    for (const g of grains) {
      const p = lieu(g);
      if (!p || p[0] < x + 6 || p[0] > x + l - 6) continue;
      const { nom, couleur } = ions[g.genre],
        rayon = petit ? 10 : 13;
      c.beginPath();
      c.arc(p[0], p[1] + (calme ? 0 : Math.sin(g.phase + g.d / 26) * 2), rayon, 0, 7);
      c.fillStyle = '#0b1020';
      c.fill();
      c.strokeStyle = couleur;
      c.lineWidth = 2;
      c.stroke();
      c.fillStyle = couleur;
      c.font = `700 ${petit ? 10 : 12}px system-ui`;
      c.textAlign = 'center';
      c.fillText(nom, p[0], p[1] + (calme ? 1 : Math.sin(g.phase + g.d / 26) * 2 + 1));
    }

    // Les noms restent lisibles par-dessus les ions.
    c.font = `700 ${police}px system-ui`;
    c.textBaseline = 'middle';
    c.textAlign = 'left';
    c.fillStyle = '#dfe6f5';
    c.strokeStyle = '#0b1020';
    c.lineWidth = 5;
    c.strokeText('Urine', x + 8, y + police * 0.9);
    c.strokeText('Sang', x + 8, y + h - police * 0.9);
    c.fillText('Urine', x + 8, y + police * 0.9);
    c.fillText('Sang', x + 8, y + h - police * 0.9);

    // La roue du robinet.
    c.save();
    c.translate(roue.x, roue.y);
    c.rotate(angle);
    c.strokeStyle = accent;
    c.shadowColor = accent;
    c.shadowBlur = 14 * ouvert;
    c.lineWidth = petit ? 4 : 5;
    c.fillStyle = '#0b1020';
    c.beginPath();
    c.arc(0, 0, roue.r, 0, 7);
    c.fill();
    c.stroke();
    c.beginPath();
    for (let i = 0; i < 4; i++) {
      const o = (i * Math.PI) / 2;
      c.moveTo(0, 0);
      c.lineTo(Math.cos(o) * roue.r, Math.sin(o) * roue.r);
    }
    c.stroke();
    c.fillStyle = accent;
    c.beginPath();
    c.arc(0, 0, roue.r * 0.24, 0, 7);
    c.fill();
    c.restore();

    // Ce que chaque grandeur vaut, dans les petits tubes.
    for (const cle of cles)
      noeud(cle).querySelector('i').style.transform = `scaleY(${0.5 + 0.42 * etat[cle].v})`;
  }
  function lieu(g) {
    let reste = g.d;
    for (let i = 1; i < g.chemin.length; i++) {
      const [ax, ay] = g.chemin[i - 1],
        [bx, by] = g.chemin[i],
        long = Math.hypot(bx - ax, by - ay);
      if (reste <= long) return [ax + ((bx - ax) * reste) / long, ay + ((by - ay) * reste) / long];
      reste -= long;
    }
    return null;
  }
  function avancerDessin(dt) {
    // La réaction se propage : chaque grandeur attend un peu la précédente.
    const colle = 1 - Math.exp(-dt * 5);
    let precedent = 1;
    for (const k of cles) {
      const e = etat[k];
      if (partie?.phase === 'manipuler' && !partie.geste.robinet && k !== 'volume')
        e.v += (e.but * doux(Math.min(1, Math.abs(precedent) + 0.05)) - e.v) * colle * 0.7;
      else e.v += (e.but - e.v) * colle;
      precedent = e.v;
    }
    const but = robinetBut ?? etat.aldosterone.v;
    robinet += (but - robinet) * colle;
    angle = robinet * Math.PI * 1.2;
    if (tube) couler(dt);
  }
  function couler(dt) {
    semer(dt);
    for (const g of grains) g.d += (tube.l / 4.2) * dt;
    grains = grains.filter(lieu);
  }
  new ResizeObserver(taille).observe($('scene'));
  (function image(t) {
    requestAnimationFrame(image);
    const dt = Math.min(0.05, (t - avant) / 1000 || 0);
    avant = t;
    if (enPause || partie?.phase === 'fin' || document.hidden) return;
    avancerDessin(dt);
    dessiner();
  })(0);

  // ---------- Commandes ----------
  function auDoigt(zone, action) {
    zone.addEventListener('pointerdown', (e) => {
      const b = e.target.closest('button');
      if (!b) return;
      e.preventDefault();
      action(b);
    });
    // Au clavier, « Entrée » sur un bouton : un clic sans pointeur.
    zone.addEventListener('click', (e) => {
      const b = e.target.closest('button');
      if (b && e.detail === 0) action(b);
    });
  }
  auDoigt($('sens'), (b) => repondre(+b.dataset.v));
  auDoigt($('choix'), (b) => choisir(+b.dataset.r));
  $('suite').onclick = poursuivre;
  $('commencer').onclick = lancer;
  $('encore').onclick = () => performance.now() - finA > 600 && lancer();
  // L’écran de pause est commun à tous les jeux (src/pause.js).
  const montrerPause = createPauseScreen($('scene'), {
    resume: () => pauser(false),
    quit: quitter,
    button: $('pause'),
  });
  function pauser(oui) {
    if (!partie || partie.phase === 'fin' || oui === enPause) return;
    enPause = oui;
    montrerPause(oui);
    holdClock(audio, oui);
  }
  $('pause').onclick = () => pauser(!enPause);
  function quitter() {
    partie = null;
    enPause = false;
    rendezVous = [];
    montrerPause(false);
    musique.releasePad();
    $('pause').disabled = true;
    accueillir();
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
    if (!partie || partie.phase === 'fin') return;
    if (e.key === 'Escape' || e.key.toLowerCase() === 'p') {
      e.preventDefault();
      pauser(!enPause);
      return;
    }
    if (enPause) return;
    // La position de la touche compte autant que son caractère (AZERTY sans Maj).
    const n = /^[1-9]$/.test(e.key) ? e.key : /^(?:Digit|Numpad)([1-9])$/.exec(e.code)?.[1];
    if (partie.demande) {
      const v = { ArrowDown: -1, ArrowUp: 1 }[e.key] ?? (n && n <= 3 ? n - 2 : null);
      if (v === null) return;
      e.preventDefault();
      repondre(v);
    } else if (n && partie.phase === 'verifier') choisir(n - 1);
  });
  function accueillir() {
    $('accueil').hidden = false;
    $('avancement').value = 0;
    $('etape').textContent = '';
    annoncer('');
    reposer(false);
    montrer('sens');
    dire('Une seule idée, beaucoup de questions.');
    const n = situations.filter((s) => sauve.su[s.id]).length;
    $('reprise').textContent = sauve.finis
      ? `Tu trouves seul ${n} situation${n > 1 ? 's' : ''} sur ${situations.length}.`
      : 'Tourne le robinet, prédis ce qui suit, puis réponds à cinq questions du jeu. Si tu hésites, la bonne réponse s’allume.';
  }
  accueillir();
  taille();
}
