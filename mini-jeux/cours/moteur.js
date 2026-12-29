'use strict';

// Pour les scènes : le point à la distance d le long d’une ligne brisée, ou rien passé le bout.
function surChemin(chemin, d) {
  for (let i = 1; i < chemin.length; i++) {
    const [ax, ay] = chemin[i - 1],
      [bx, by] = chemin[i],
      long = Math.hypot(bx - ax, by - ay);
    if (d <= long) {
      const part = long && d / long;
      return [ax + (bx - ax) * part, ay + (by - ay) * part];
    }
    d -= long;
  }
  return null;
}

// Moteur commun aux cours : manipuler, prédire (quatre paliers), vérifier. Chaque cours apporte son
// contenu (contenu/<cours>.js) et sa scène : ce qu’elle dessine et ce que le curseur y change.
//
// Difficulté (Thomas, 2026-12-28) : elle suit le joueur, situation par situation.
//   1 : un maillon à la fois ;
//   2 : toute la chaîne à régler, puis à valider ;
//   3 : à l’envers, trouver la cause d’après les jauges, ou en choisissant les examens un par un
//       quand le cours a un « arbre » (arbre.js) ;
//   4 : deux causes ensemble ; 5 : tout est trouvé, le palier est tiré au sort.
// Réussie seul, une situation monte d’un palier. Ratée, elle revient dans la partie avec l’aide ;
// ratée deux fois de suite, elle redescend d’un palier. Rien n’est acquis pour toujours, et le
// joueur n’est jamais dans une impasse. « Sue » veut dire palier 2 réussi : au palier 1, répondre
// au hasard suffit parfois.
//
// L’aide avance pas à pas quand il hésite, comme dans le jeu de base (Thomas, 2026-12-29) : les
// pièges s’éteignent un à un. La réponse ne s’allume qu’au dernier pas, et seulement au palier 1 ou
// sur une situation perdue ; ailleurs, il reste toujours deux propositions à départager.
function lancerCours({ cle: nomCours, cours, questions, gestes, creerScene }) {
  const $ = (id) => document.getElementById(id);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const theme = themes[cours.matiere],
    { grandeurs, situations, duos, morceau } = cours,
    cles = Object.keys(grandeurs);
  const racine = document.documentElement;
  racine.dataset.matiere = cours.matiere;
  racine.dataset.cours = nomCours; // lu par navigation.js au bilan
  racine.style.setProperty('--subject-hue', theme.hue);
  if (cours.colonnes) racine.style.setProperty('--colonnes', cours.colonnes);
  if (cours.colonnesBas) racine.style.setProperty('--colonnes-bas', cours.colonnesBas);
  if (cours.ecart) racine.style.setProperty('--ecart', cours.ecart);
  $('embleme').setAttribute('d', marks[theme.emblem]);

  // ---------- Progression ----------
  const cle = `edn-sprint-cours-${nomCours}`;
  const vide = {
    palier: {},
    fautes: {},
    alertes: {},
    quand: {},
    perdues: {},
    posees: {},
    justes: {},
    finis: 0,
  };
  let sauve = structuredClone(vide);
  try {
    const { su, ...ancien } = JSON.parse(localStorage.getItem(cle)) ?? {};
    sauve = { ...sauve, ...ancien };
    // Première version du cours : « su » voulait dire un maillon à la fois, soit le palier 1.
    for (const id in su) {
      sauve.palier[id] ??= su[id] ? 2 : 1;
      sauve.quand[id] ??= Date.now();
    }
  } catch {}
  const sue = (cas) => sauve.palier[cas.id] >= 3,
    compterSues = () => situations.filter(sue).length;
  function garder() {
    try {
      localStorage.setItem(cle, JSON.stringify(sauve));
    } catch {}
    noterBilan(`cours-${nomCours}`, [['Situations', compterSues(), situations.length]]);
  }
  function descendre(id, palier) {
    sauve.palier[id] = Math.max(1, palier - 1);
    sauve.fautes[id] = 1; // l’aide reste là
    sauve.alertes[id] = 0;
    sauve.quand[id] = Date.now();
  }
  // Deux erreurs sur la même idée depuis la dernière réussite, ici ou dans le jeu principal, la font
  // aussi redescendre.
  let erreurs = [];
  function regresser() {
    for (const { id } of situations) {
      if (!sauve.palier[id]) continue;
      const { posees, proches } = questions[id],
        liees = new Set([...posees.map((q) => q.id), ...proches]),
        depuis = sauve.quand[id] ?? 0,
        n = erreurs.filter((a) => liees.has(a.card) && a.date > depuis).length;
      if (n + (sauve.alertes[id] ?? 0) >= 2) {
        descendre(id, sauve.palier[id]);
        sauve.perdues[id] = true;
      }
    }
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
        erreurs = lecture.result.filter((a) => ['incorrect', 'timeout'].includes(a.outcome));
        for (const a of erreurs) ratees.set(a.card, (ratees.get(a.card) ?? 0) + 1);
        base.close();
        regresser();
        if (!partie) accueillir();
      };
    };
  } catch {}

  // ---------- Musique ----------
  const volume = 0.5,
    bpm = 92,
    pasMusique = 15 / bpm;
  let audio,
    musique,
    muet = sonCoupe(),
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
  // Au-delà de 1, une jauge à plus de trois valeurs (« signes ») : le rang de son mot.
  const signe = (v) => (v > 1.5 ? Math.round(v) : v > 0.25 ? 1 : v < -0.25 ? -1 : 0),
    mots = { 1: '↑ monte', 0: '= stable', '-1': '↓ baisse' };
  // Un cours peut avoir ses propres mots, chacun avec un petit dessin (« signes ») : « PR long » au
  // lieu de « PR ↑ monte ».
  const signes = cours.signes,
    long = (k) => cours.longs?.[k] ?? grandeurs[k],
    mot = (k, v) => signes?.[k][v + 1][0] ?? mots[v],
    bref = (k, v) => signes?.[k][v + 1][0] ?? mots[v][0],
    // « Ferritine basse », mais « Signes cliniques : hématomes » (« separees »).
    relier = (k) => (cours.separees?.includes(k) ? ' : ' : ' '),
    // « plein » : la partie du dessin à faire ressortir, en trait épais.
    dessin = (trait = '', plein = '') =>
      `<svg class="signe" viewBox="0 0 48 20" aria-hidden="true"><path d="${trait}" /><path class="plein" d="${plein}" /></svg>`;
  const etat = Object.fromEntries(cles.map((k) => [k, { but: 0, v: 0, connu: true }]));
  // Valeur au repos : 0, sauf si le cours en donne une autre (« repos ») ; null, la jauge reste éteinte.
  const repos = (k) => (cours.repos?.[k] === undefined ? 0 : cours.repos[k]);
  // « figee » : la machine n’avance pas tant que le joueur n’a pas validé, sinon elle répondrait à sa place.
  let figee = false,
    enquete = false; // l’arbre des examens prend la place de la machine
  // Légende sans texte : la couleur des grains dessinés qui correspondent à la grandeur.
  const puce = (k) =>
    cours.puces?.[k] ? `<i class="puce" style="background:${cours.puces[k]}"></i>` : '';
  for (const k of cles)
    $(cles.indexOf(k) < cours.gauche ? 'chaine' : 'jauges').insertAdjacentHTML(
      'beforeend',
      `<div class="noeud" id="n-${k}" data-k="${k}"><b>${puce(k)}${grandeurs[k]}</b><em></em>${
        signes ? dessin() : '<span class="niveau" aria-hidden="true"><i></i></span>'
      }</div>`,
    );
  const noeud = (k) => $(`n-${k}`);
  function habiller(k, classe = '', texte) {
    const e = etat[k];
    noeud(k).className = `noeud ${e.connu ? '' : 'muet'} ${classe}`;
    noeud(k).querySelector('em').textContent = texte ?? (e.connu ? mot(k, signe(e.but)) : '');
    if (!signes) return;
    const [, trait = '', plein = ''] =
      e.connu && texte !== '?' && e.but !== null ? signes[k][signe(e.but) + 1] : [];
    const traits = noeud(k).querySelectorAll('path');
    traits[0].setAttribute('d', trait);
    traits[1].setAttribute('d', plein);
  }
  // Un cours peut avoir plusieurs « axes » (la thyroïde, la surrénale…) : seules les jauges du cas se
  // montrent, et la scène se remet en place autour d’elles.
  let vues = '';
  function cadrer({ axe } = {}) {
    if (!cours.axes) return;
    const liste = Array.isArray(axe) ? axe : (cours.axes[axe] ?? Object.values(cours.axes)[0]);
    if (vues === liste.join()) return;
    vues = liste.join();
    for (const k of cles) noeud(k).hidden = !liste.includes(k);
    const n = liste.filter((k) => cles.indexOf(k) < cours.gauche).length;
    racine.style.setProperty('--colonnes', `repeat(${n}, 1fr)`);
    racine.style.setProperty('--colonnes-bas', `repeat(${liste.length - n}, 1fr)`);
    taille();
  }
  function regler(k, but, classe, texte) {
    etat[k].but = but;
    etat[k].connu = true;
    habiller(k, classe, texte);
  }
  function eteindre(k) {
    etat[k].connu = false;
    habiller(k);
  }
  const machine = { regler, eteindre, poser: (cas) => scene.poser(cas) };
  // Machine au repos. « muette » : rien n’est encore connu du cas.
  function reposer(muette) {
    figee = enquete = false;
    scene.poser(null);
    for (const k of cles) {
      etat[k].but = repos(k) ?? 0;
      etat[k].connu = !muette && repos(k) !== null;
      habiller(k, '', muette ? '' : cours.repos ? undefined : 'normal');
    }
  }
  function installer(cas) {
    cadrer(cas);
    reposer(true);
    scene.poser(cas);
    for (const [k, v] of Object.entries(cas.donne)) regler(k, v, 'frappe');
  }
  function achever(cas) {
    figee = false;
    for (const k of cles) if (cas.etat[k] !== undefined && !etat[k].connu) regler(k, cas.etat[k]);
  }

  // ---------- Partie ----------
  let partie = null,
    enPause = false,
    finA = 0;
  const melanger = (liste) =>
    liste
      .map((x) => [Math.random(), x])
      .sort((a, b) => a[0] - b[0])
      .map((x) => x[1]);
  const espacer = (texte) =>
    texte
      .replace(/ ([:;?!»])/g, '\u00a0$1')
      .replace(/« /g, '«\u00a0')
      .replace(/(\d) (mmol|g|%)/g, '$1\u00a0$2');
  const dire = (texte, genre = '') => {
    $('dit').textContent = espacer(texte);
    $('dit').className = genre;
  };
  // « Facteur V » perd sa majuscule dans une phrase, pas « ALAT » ni « TP ».
  const minuscule = (nom) =>
    /^\p{Lu}\p{Ll}/u.test(nom) ? nom[0].toLowerCase() + nom.slice(1) : nom;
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
    $('nomCas').textContent = espacer(nom);
    $('coup').textContent = espacer(coup);
    $('cause').classList.toggle('question', question);
    pointer(0);
  }
  // Quatre points sous le nom : les paliers déjà réussis pour cette situation.
  const points = (n) =>
    [1, 2, 3, 4].map((p) => `<i class="${p <= n ? 'plein' : ''}"></i>`).join('');
  function pointer(palier, gagne) {
    $('paliers').innerHTML = palier ? points(palier - 1) : '';
    if (gagne) $('paliers').children[palier - 2]?.classList.add('gagne');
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
      mode: '',
      serie: 0,
      attend: null,
      libre: 0,
      demande: null,
      reussies: {},
      manquees: {},
      confusions: {}, // le piège choisi à tort, qui s’éteindra en dernier
      vus: new Set(),
      elan: false,
    };
    $('accueil').hidden = $('bilan').hidden = true;
    $('pause').disabled = false;
    if (sauve.finis) predire();
    else manipuler(0);
  }

  // ---------- 1. Manipuler ----------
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
    cadrer(g);
    if (!g.suite) reposer(false);
    annoncer(g.nom, g.coup);
    $('moins').textContent = g.bouts[0];
    $('plus').textContent = g.bouts[1];
    $('curseur').value = g.depart;
    $('curseur').setAttribute('aria-label', g.curseur);
    $('curseur').disabled = false;
    g.regler(+$('curseur').value, machine);
    montrer('glissiere');
    dire(g.consigne);
    partie.suivant = () => (n + 1 < gestes.length ? manipuler(n + 1) : predire());
  }
  $('curseur').oninput = () => {
    if (partie?.phase !== 'manipuler' || partie.gesteFini || enPause) return;
    partie.secours = Infinity;
    $('glissiere').classList.remove('guide');
    const x = +$('curseur').value;
    partie.geste.regler(x, machine);
    if (Math.floor(x / 10) !== partie.cran) {
      partie.cran = Math.floor(x / 10);
      musique.sfx('select', partie.cran);
    }
    if (!partie.geste.but(x)) return;
    partie.gesteFini = true;
    $('curseur').disabled = true;
    musique.sfx('right', 2, 3);
    dire(partie.geste.retenir, 'oui');
    // La réaction en chaîne a le temps de se voir.
    attendre(partie.suivant);
  };

  // ---------- 2. Prédire ----------
  const noms = [
    '',
    'un maillon à la fois',
    'toute la chaîne',
    cours.arbre ? 'l’enquête' : 'à l’envers',
    'deux causes',
  ];
  function predire() {
    partie.phase = 'predire';
    // La première fois, du plus simple au plus fin ; ensuite, au hasard. Un cours long n’en prend
    // qu’une part (« parPartie ») : les moins sues, donc les nouvelles d’abord.
    const rang = (cas) => sauve.palier[cas.id] ?? 0,
      retenues = (
        sauve.finis ? melanger(situations).sort((a, b) => rang(a) - rang(b)) : situations
      ).slice(0, cours.parPartie);
    partie.file = (sauve.finis ? melanger(retenues) : retenues).map((cas) => ({ cas }));
    partie.total = partie.file.length;
    partie.faites = 0;
    situer();
  }
  function situer() {
    const tour = partie.file.shift();
    if (!tour) return verifier();
    const { cas } = tour,
      { id } = cas;
    tour.passage ??= 1;
    // Une situation jamais vue commence au palier 1, ou au palier 2 si le joueur trouve tout seul.
    tour.neuve ??= !sauve.palier[id];
    tour.palier ??= sauve.palier[id] ?? (partie.elan ? 2 : 1);
    if (tour.palier > 4) tour.palier = 2 + Math.floor(Math.random() * 3);
    tour.aide ??= tour.palier === 1 || sauve.fautes[id] > 0;
    tour.pour = [cas];
    tour.sujet = cas;
    if (tour.palier === 4) {
      const possibles = melanger(duos.filter((d) => d.pour.includes(id)));
      tour.sujet = tour.duo ??= possibles.find((d) => !partie.vus.has(d.id)) ?? possibles[0];
      partie.vus.add(tour.sujet.id);
      // Un duo compte pour ses deux situations, si elles en sont toutes les deux là.
      const autres = partie.file.filter(
        (t) => t.cas !== cas && tour.sujet.pour.includes(t.cas.id) && sauve.palier[t.cas.id] === 4,
      );
      partie.file = partie.file.filter((t) => !autres.includes(t));
      tour.pour.push(...autres.map((t) => t.cas));
    }
    Object.assign(partie, { tour, rang: 0, propre: true, juste: true, guidee: false });
    $('etape').textContent = `2 · Prédire : ${noms[tour.palier]}`;
    avancer(partie.faites, partie.total, 0.12, 0.72);
    if (tour.palier === 3) return cours.arbre ? explorer() : renverser();
    installer(tour.sujet);
    annoncer(tour.sujet.nom, tour.sujet.coup);
    pointer(tour.palier);
    if (tour.palier === 1) demander();
    else enchainer();
  }
  // Aide coupée (interrupteur commun, navigation.js) : seulement sur une situation ratée deux fois de suite.
  const perdue = () => sauve.perdues[partie.tour?.cas.id],
    aider = () =>
      partie.phase === 'manipuler' ? aideActive : partie.tour?.aide && (aideActive || perdue());
  // En secondes : avant le premier pas de l’aide, puis entre deux pas. Une situation perdue
  // n’attend que la moitié.
  const rythme = { maillon: [4.5, 3], chaine: [6, 3], envers: [9, 4], examen: [9, 4] };
  function secourir(premier = true) {
    const [avant, entre] = rythme[partie.mode];
    // Une jauge à deux valeurs n’a pas de piège à éteindre : l’attente est la même qu’ailleurs.
    const attente = !premier ? entre : pieges().length > 1 ? avant : avant + entre;
    partie.secours = audio.currentTime + attente * (perdue() ? 0.5 : 1);
  }
  const boutonBon = () =>
      partie.demande
        ? boutonDe(partie.demande[1])
        : $('choix').children[partie.offre.indexOf(partie.attendu)],
    pieges = () =>
      [...$(partie.demande ? 'sens' : 'choix').children].filter(
        (b) => b !== boutonBon() && !b.hidden && !b.disabled,
      );
  // La même question, d’un passage à l’autre : la jauge, l’examen ou la cause demandés.
  const enJeu = () =>
    `${partie.tour.cas.id} ${partie.demande?.[0] ?? (partie.mode === 'examen' ? partie.attendu : '')}`;
  function confondre(valeur, question = enJeu()) {
    partie.confusions[question] = valeur;
  }
  // Un pas de plus : un piège s’éteint, ou la réponse s’allume.
  function eclairer() {
    const reste = pieges(),
      { demande, tour, tentants } = partie,
      confondue = partie.confusions[enJeu()];
    partie.secours = Infinity;
    if (reste.length > 1) {
      const valeur = (b) =>
        demande ? partie.valeurs[[...$('sens').children].indexOf(b)] : partie.offre[b.dataset.r];
      // Les plus tentants restent : la valeur déjà posée, le piège confondu, la cause ressemblante.
      const tentation = (b) =>
        (b.classList.contains('choisi') ? 8 : 0) +
        (valeur(b) === confondue ? 4 : 0) +
        (tentants ? 1 - tentants.indexOf(valeur(b)) / 10 : 0) +
        Math.random() / 20;
      const [b] = reste.sort((x, y) => tentation(x) - tentation(y));
      if (demande) ((tour.eteints ??= {})[demande[0]] ??= []).push(valeur(b));
      eteindreBouton(b);
    } else if (tour.palier === 1 || perdue()) {
      for (const b of reste) eteindreBouton(b);
      boutonBon().classList.add('guide');
    } else return;
    partie.guidee = true;
    musique.sfx('select', 3 - reste.length);
    if (reste.length > 1) secourir(false);
  }
  function eteindreBouton(b, oui = true) {
    b.disabled = oui;
    b.classList.toggle('eteint', oui);
  }
  // Une jauge à plus de trois valeurs n’en propose que trois : la bonne et deux autres, tirées une
  // fois par passage. « rares » : les valeurs qui ne servent qu’à deux causes ensemble. « sauf » :
  // celles qu’on pourrait défendre aussi dans ce cas.
  function tirerValeurs([k, juste, , sauf = []]) {
    const toutes = signes ? signes[k].map((_, i) => i - 1) : [-1, 0, 1];
    if (toutes.length < 4) return toutes;
    const { tour } = partie,
      autres = toutes.filter(
        (v) => v !== juste && !sauf.includes(v) && (tour.duo || !cours.rares?.[k]?.includes(v)),
      );
    tour.valeurs ??= {};
    return (tour.valeurs[k] ??= [juste, ...melanger(autres).slice(0, 2)].sort((a, b) => a - b));
  }
  const boutonDe = (v) => $('sens').children[partie.valeurs.indexOf(v)];
  function ouvrirSens(demande) {
    const [k] = demande;
    partie.valeurs = tirerValeurs(demande);
    [...$('sens').children].forEach((b, i) => {
      b.className = '';
      // Un piège éteint le reste quand le joueur revient sur la jauge.
      eteindreBouton(b, Boolean(partie.tour.eteints?.[k]?.includes(partie.valeurs[i])));
      if (!signes) return;
      // Une jauge peut n’avoir que deux valeurs ; celle qui se défendrait aussi ici n’est pas proposée.
      const v = partie.valeurs[i],
        valeur = signes[k][v + 1];
      b.hidden = !valeur || Boolean(demande[3]?.includes(v));
      if (b.hidden) return;
      const [nom, trait, plein] = valeur;
      b.innerHTML = `${dessin(trait, plein)}${nom}<kbd>${i + 1}</kbd>`;
    });
    montrer('sens');
  }

  // Palier 1 : un maillon à la fois.
  function demander() {
    const demande = partie.tour.sujet.demandes[partie.rang];
    if (!demande) return conclure();
    partie.mode = 'maillon';
    partie.demande = demande;
    partie.libre = performance.now() + 200;
    ouvrirSens(demande);
    secourir();
    habiller(demande[0], 'demande', '?');
    dire(`${long(demande[0])} ${signes ? '?' : ': que se passe-t-il ?'}`);
  }
  function repondre(rang) {
    if (!partie?.demande || enPause || performance.now() < partie.libre) return;
    const bouton = $('sens').children[rang],
      v = partie.valeurs[rang];
    if (bouton.hidden || bouton.disabled) return;
    if (partie.mode === 'chaine') return poserJauge(v);
    const [k, juste, pourquoi] = partie.demande;
    if (v !== juste) confondre(v);
    partie.demande = null;
    partie.secours = Infinity;
    for (const b of $('sens').children) b.classList.remove('guide');
    if (partie.guidee) partie.propre = false;
    partie.rang++;
    if (v === juste) {
      bouton.classList.add('juste');
      if (!partie.guidee) partie.serie++;
      musique.sfx('right', partie.rang - 1, partie.tour.sujet.demandes.length);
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
      partie.propre = partie.juste = false;
      partie.serie = 0;
      bouton.classList.add('faux');
      musique.sfx('wrong');
      regler(k, juste, 'montre');
      dire(`✗ ${long(k)}${relier(k)}${bref(k, juste)}. ${pourquoi}`, 'non');
      attendre(demander);
    }
  }

  // Paliers 2 et 4 : toute la chaîne, dans l’ordre où elle réagit. Rien n’est corrigé avant « Valider ».
  function enchainer() {
    const { demandes, aussi = [] } = partie.tour.sujet;
    partie.chaine = [...demandes, ...aussi].sort((a, b) => cles.indexOf(a[0]) - cles.indexOf(b[0]));
    partie.poses = {};
    partie.mode = 'chaine';
    figee = true;
    for (const [k] of partie.chaine) habiller(k, 'reglable', '?');
    cibler(partie.chaine[0]);
    dire(`Règle les ${partie.chaine.length} jauges, puis valide.`);
  }
  function cibler(demande) {
    for (const [k] of partie.chaine)
      if (k !== demande[0])
        habiller(k, 'reglable', partie.poses[k] === undefined ? '?' : undefined);
    partie.attend = null;
    partie.demande = demande;
    partie.libre = performance.now() + 120;
    ouvrirSens(demande);
    secourir();
    const pose = partie.poses[demande[0]];
    habiller(demande[0], 'reglable demande', pose === undefined ? '?' : undefined);
    if (pose !== undefined) boutonDe(pose).classList.add('choisi');
    dire(`${long(demande[0])} ?`);
  }
  function poserJauge(v) {
    const [k] = partie.demande;
    if (partie.guidee) partie.propre = partie.guidee = false;
    partie.poses[k] = v;
    musique.sfx('select', v + 2);
    regler(k, v, 'reglable');
    const reste = partie.chaine.find(([autre]) => partie.poses[autre] === undefined);
    if (reste) return cibler(reste);
    partie.demande = null;
    partie.secours = Infinity;
    dire('Touche une jauge pour la changer.');
    attendre(valider, 'Valider');
  }
  // Toucher une jauge la remet en jeu ; les flèches passent de l’une à l’autre.
  function reprendre(k) {
    if (partie?.mode !== 'chaine' || enPause) return;
    const demande = partie.chaine.find(([autre]) => autre === k);
    if (demande) cibler(demande);
  }
  function parcourir(sens) {
    const { chaine, demande } = partie,
      n = demande ? chaine.indexOf(demande) : sens > 0 ? -1 : chaine.length;
    cibler(chaine[(n + sens + chaine.length) % chaine.length]);
  }
  function valider() {
    const { chaine, poses, tour } = partie,
      fausses = chaine.filter(([k, juste]) => poses[k] !== juste);
    partie.mode = '';
    figee = false;
    for (const [k, juste] of chaine) {
      const bon = poses[k] === juste;
      if (!bon) confondre(poses[k], `${tour.cas.id} ${k}`);
      regler(k, juste, bon ? 'juste' : 'faux');
      if (bon) continue;
      const faute = `✗ ${mot(k, poses[k]).replace(/^[↑=↓] /, '')}`,
        dit = noeud(k).querySelector('em');
      // Sans tube pour montrer le bon niveau, le bon mot s'écrit sous le mauvais.
      if (signes) dit.innerHTML = `<s>${faute}</s>${mot(k, juste)}`;
      else dit.textContent = faute;
    }
    if (!fausses.length) {
      partie.serie += partie.propre ? chaine.length : 0;
      musique.sfx('right', 2, 3);
      return conclure();
    }
    partie.propre = partie.juste = false;
    partie.serie = 0;
    musique.sfx('wrong');
    minuter(1.1, () => {
      if (partie.tour !== tour) return;
      for (const [k] of fausses) habiller(k, 'montre');
    });
    // La première erreur entraîne souvent les suivantes : deux explications suffisent.
    const expliquer = (n) => {
      if (n >= Math.min(2, fausses.length)) return conclure();
      const [k, juste, pourquoi] = fausses[n];
      dire(`✗ ${long(k)}${relier(k)}${bref(k, juste)}. ${pourquoi}`, 'non');
      attendre(() => expliquer(n + 1));
    };
    expliquer(0);
  }

  // Palier 3 : trois jauges, tirées au sort, et il faut trouver la cause. Chaque piège contredit au
  // moins une jauge affichée. Tirer les jauges évite d’apprendre l’image au lieu du raisonnement.
  const contraire = (piege, cas, vues = cles) =>
    vues.find((k) => cas.etat[k] !== undefined && (piege.etat[k] ?? cas.etat[k]) !== cas.etat[k]);
  function cacher(cas) {
    const dites = Object.keys(cas.etat),
      trios = dites.flatMap((a, i) =>
        dites.slice(i + 1).flatMap((b, j) => dites.slice(i + j + 2).map((d) => [a, b, d])),
      );
    // Trois jauges stables n’apprennent rien, sauf quand rien ne bouge.
    const parlants = trios.filter((vues) => vues.some((k) => cas.etat[k] !== repos(k)));
    for (const vues of melanger(parlants.length ? parlants : trios)) {
      const pieges = situations.filter((s) => s !== cas && contraire(s, cas, vues));
      if (pieges.length < 3) continue;
      // Les pièges les plus ressemblants d’abord.
      const pareil = (s) => vues.filter((k) => s.etat[k] === cas.etat[k]).length + Math.random();
      return {
        vues,
        pieges: pieges
          .map((s) => [pareil(s), s])
          .sort((a, b) => b[0] - a[0])
          .slice(0, 3)
          .map((x) => x[1]),
      };
    }
  }
  function renverser() {
    const { cas } = partie.tour,
      { vues, pieges } = cacher(cas);
    partie.mode = 'envers';
    partie.vues = vues;
    partie.tentants = pieges;
    partie.offre = melanger([cas, ...pieges]);
    partie.attendu = cas;
    cadrer(cas);
    reposer(true);
    figee = true;
    for (const k of vues) regler(k, cas.etat[k]);
    annoncer('Quelle est la cause ?', 'Lis les jauges.');
    pointer(3);
    dire('Une seule de ces causes explique les trois jauges.');
    proposer(partie.offre.map((s) => s.nom));
    secourir();
  }
  function proposer(noms) {
    $('choix').innerHTML = noms
      .map(
        (r, i) => `<button type="button" data-r="${i}">${espacer(r)}<kbd>${i + 1}</kbd></button>`,
      )
      .join('');
    partie.libre = performance.now() + 300;
    montrer('choix');
  }
  // Une proposition touchée : null si elle ne compte pas, sinon juste ou faux.
  function trancher(i) {
    const { offre, attendu } = partie,
      bouton = $('choix').children[i];
    if (enPause || performance.now() < partie.libre || !bouton || bouton.disabled) return null;
    const question = enJeu();
    partie.mode = '';
    partie.secours = Infinity;
    if (partie.guidee) partie.propre = false;
    partie.guidee = false;
    const bon = offre[i] === attendu;
    bouton.classList.add(bon ? 'juste' : 'faux');
    if (bon) return true;
    confondre(offre[i], question);
    partie.propre = partie.juste = false;
    partie.serie = 0;
    musique.sfx('wrong');
    $('choix').children[offre.indexOf(attendu)].classList.add('montre');
    return false;
  }
  function accuser(i) {
    const { tour, offre, vues } = partie,
      { cas } = tour,
      bon = trancher(i);
    if (bon === null) return;
    figee = enquete = false;
    scene.poser(cas);
    achever(cas);
    annoncer(cas.nom, cas.coup);
    pointer(3);
    if (bon) {
      if (partie.propre) partie.serie += 3;
      musique.sfx('right', 2, 3);
      return minuter(0.7, () => partie.tour === tour && conclure());
    }
    if (cours.arbre) dire(`✗ ${offre[i].nom} : ${dementir(offre[i], partie.vu)}`, 'non');
    else {
      const k = contraire(offre[i], cas, vues),
        dit = mot(k, offre[i].etat[k]),
        ferait = `${minuscule(long(k))} ${relier(k) === ' ' ? dit : `« ${dit} »`}`;
      habiller(k, 'montre');
      dire(`✗ ${offre[i].nom} : ${ferait}. Ici, ${mot(k, cas.etat[k])}.`, 'non');
    }
    minuter(1.1, () => partie.tour === tour && attendre(conclure));
  }

  // Palier 3 d’un cours à « arbre » : la numération est connue, le joueur demande les examens un par
  // un, et la bille descend vers le résultat. Quand il n’en faut plus, il nomme la cause.
  const arbre = cours.arbre,
    issues = (k) => arbre.examens[k]?.issues ?? signes[k].map(([nom]) => nom),
    // Une jauge vaut -1, 0 ou 1 ; les autres examens donnent le rang de leur résultat.
    resultat = (k, v) => issues(k)[arbre.examens[k]?.issues ? v : v + 1],
    // Ce qu’un examen peut donner dans une situation : une ou plusieurs valeurs, ou rien de connu.
    possibles = (cas, k) => [cas.enquete?.[k] ?? cas.etat[k] ?? []].flat(),
    // Un résultat connu que cette cause n’explique pas.
    dedit = (cas, vu) =>
      Object.keys(vu).find((k) => possibles(cas, k).length && !possibles(cas, k).includes(vu[k]));
  function dementir(cas, vu) {
    const k = dedit(cas, vu),
      attendus = possibles(cas, k)
        .map((v) => resultat(k, v))
        .join(' ou '),
      nom = minuscule(arbre.examens[k]?.nom ?? grandeurs[k]);
    return grandeurs[k]
      ? `${nom} ${attendus}. Ici, ${resultat(k, vu[k])}.`
      : `${nom}, « ${attendus} ». Ici, « ${resultat(k, vu[k])} ».`;
  }
  function relever(k, classe) {
    const { cas } = partie.tour,
      v = melanger(possibles(cas, k))[0];
    partie.vu[k] = v;
    if (grandeurs[k]) regler(k, v, classe);
    return v;
  }
  function explorer() {
    partie.vu = {};
    partie.etapes = [];
    reposer(true);
    figee = enquete = true;
    for (const k of arbre.depart) relever(k, 'frappe');
    const [k] = arbre.depart;
    descendreArbre(k, 'depart');
    annoncer('Mène l’enquête', 'La numération est faite.');
    pointer(3);
    prescrire();
  }
  function descendreArbre(k, genre) {
    partie.etapes.push({
      nom: grandeurs[k] ?? arbre.examens[k].nom,
      issues: signes[k] ?? issues(k).map((nom) => [nom]),
      choisie: arbre.examens[k]?.issues ? partie.vu[k] : partie.vu[k] + 1,
      genre,
    });
    vueArbre.montrer(partie.etapes);
  }
  function prescrire() {
    const { vu } = partie,
      k = arbre.suivant(vu);
    if (!k) return deduire();
    const { sauf = [] } = arbre.examens[k],
      autres = Object.keys(arbre.examens).filter(
        (e) => e !== k && vu[e] === undefined && !sauf.includes(e),
      );
    partie.mode = 'examen';
    partie.attendu = k;
    partie.offre = melanger([k, ...melanger(autres).slice(0, 3)]);
    dire('Quel examen demandes-tu ?');
    partie.tentants = null;
    proposer(partie.offre.map((e) => arbre.examens[e].nom));
    secourir();
  }
  function demanderExamen(i) {
    const { tour, attendu: k, etapes } = partie,
      bon = trancher(i);
    if (bon === null) return;
    const { nom, pourquoi } = arbre.examens[k];
    relever(k, bon ? 'juste' : 'montre');
    descendreArbre(k, bon ? 'juste' : 'montre');
    dire(
      bon ? `✓ ${pourquoi}` : `✗ Il fallait : ${minuscule(nom)}. ${pourquoi}`,
      bon ? 'oui' : 'non',
    );
    if (!bon) return minuter(1.1, () => partie.tour === tour && attendre(prescrire));
    musique.sfx('right', etapes.length - 2, 4);
    // Le temps de lire, et de voir la bille arriver au résultat.
    minuter(Math.max(2, pourquoi.length * 0.036), () => partie.tour === tour && prescrire());
  }
  function deduire() {
    const { cas } = partie.tour,
      { vu } = partie,
      pareil = (s) =>
        Object.keys(vu).filter((k) => possibles(s, k).includes(vu[k])).length + Math.random();
    partie.mode = 'envers';
    partie.attendu = cas;
    partie.tentants = situations
      .filter((s) => s !== cas && dedit(s, vu))
      .map((s) => [pareil(s), s])
      .sort((a, b) => b[0] - a[0])
      .slice(0, 3)
      .map((x) => x[1]);
    partie.offre = melanger([cas, ...partie.tentants]);
    annoncer('Quelle est la cause ?', 'Les examens suffisent.');
    pointer(3);
    dire('Relis le chemin de la bille.');
    proposer(partie.offre.map((s) => s.nom));
    secourir();
  }

  // Fin d’une situation : elle monte, revient avec ou sans aide, ou redescend.
  function conclure() {
    const { tour, propre, juste } = partie,
      { palier, passage } = tour;
    achever(tour.sujet);
    dire(`${propre ? '✓ ' : ''}${tour.sujet.retenir}`, juste ? 'oui' : '');
    let suivant = null;
    for (const { id } of tour.pour) {
      const atteint = sauve.palier[id] ?? palier;
      if (propre) {
        sauve.palier[id] = atteint > 4 ? 5 : palier + 1;
        sauve.fautes[id] = sauve.alertes[id] = 0;
        delete sauve.perdues[id];
        sauve.quand[id] = Date.now();
        partie.reussies[id] = true;
      } else if (juste) {
        // Trouvée avec l’aide : elle revient sans.
        sauve.palier[id] = atteint;
        sauve.fautes[id] = 0;
        if (id === tour.cas.id) suivant = { palier, aide: false };
      } else {
        partie.manquees[id] = true;
        partie.reussies[id] = false;
        sauve.palier[id] = atteint;
        sauve.fautes[id] = (sauve.fautes[id] ?? 0) + 1;
        if (sauve.fautes[id] > 1) sauve.perdues[id] = true;
        const chute = sauve.fautes[id] > 1 || (tour.neuve && palier > 1 && passage === 1);
        if (chute) descendre(id, palier);
        if (id === tour.cas.id)
          suivant = { palier: chute ? Math.max(1, palier - 1) : palier, aide: true };
      }
    }
    if (propre) {
      if (tour.neuve && passage === 1) partie.elan = true;
      pointer(palier + 1, true);
      musique.sfx('bonus', Math.min(4, partie.faites));
    } else if (!juste) partie.elan = false;
    // Trois passages au plus dans la même partie.
    if (suivant && passage < 3) {
      const [cas, ...autres] = tour.pour;
      partie.file.push({
        cas,
        neuve: tour.neuve,
        passage: passage + 1,
        ...suivant,
        ...(suivant.palier === 4 && { duo: tour.duo }),
      });
      partie.faites += autres.length;
    } else partie.faites += tour.pour.length;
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
      const { posees, proches } = questions[cas.id],
        fautes = [...posees.map((q) => q.id), ...proches].reduce(
          (n, id) => n + (ratees.get(id) ?? 0),
          0,
        ),
        vues = posees.reduce((n, q) => n + (sauve.posees[q.id] ?? 0), 0);
      return fautes * 10 + (partie.manquees[cas.id] ? 3 : 0) - vues * 2 + Math.random();
    };
    const choisies = [];
    for (const [, cas] of situations
      .filter((cas) => sauve.palier[cas.id])
      .map((cas) => [poids(cas), cas])
      .sort((a, b) => b[0] - a[0])
      .slice(0, nombre)) {
      const deja = (q) => choisies.some((x) => x.q.reponses[0] === q.reponses[0]);
      const [q] = melanger(questions[cas.id].posees).sort(
        (a, b) =>
          deja(a) - deja(b) ||
          (sauve.posees[a.id] ?? 0) - (sauve.posees[b.id] ?? 0) ||
          (ratees.get(b.id) ?? 0) - (ratees.get(a.id) ?? 0),
      );
      choisies.push({ cas, q });
    }
    partie.questions = equilibrer(choisies);
    partie.bonnes = 0;
    partie.fautives = [];
    reposer(true);
    annoncer('Cinq vraies questions', 'La même idée, sans la machine.');
    dire(cours.rappel);
    avancer(0, nombre, 0.72, 1);
    attendre(() => interroger(0), 'C’est parti');
  }
  // Réponses opposées (Hypo…, Hyper…) : jamais l’une sans l’autre, sinon il suffit de retenir celle
  // qui revient. La question la moins utile, en fin de liste, laisse sa place.
  function equilibrer(liste) {
    const reponse = (x) => x.q.reponses[0];
    for (const paire of cours.opposees ?? []) {
      const la = paire.filter((mot) => liste.some((x) => reponse(x).startsWith(mot)));
      if (la.length !== 1) continue;
      const manque = paire.find((mot) => mot !== la[0]),
        autre = melanger(
          situations.flatMap((cas) => questions[cas.id].posees.map((q) => ({ cas, q }))),
        ).find((x) => reponse(x).startsWith(manque)),
        libre = liste.findLastIndex((x) => !reponse(x).startsWith(la[0]));
      if (autre) liste[libre < 0 ? liste.length - 1 : libre] = autre;
    }
    // La première reste en tête : c’est l’idée la plus ratée.
    return [liste[0], ...melanger(liste.slice(1))];
  }
  function interroger(n) {
    const x = partie.questions[n];
    if (!x) return finir();
    partie.question = n;
    cadrer(x.cas);
    reposer(true);
    annoncer(x.q.question, '', true);
    dire(`Question ${n + 1} sur ${nombre}`);
    x.ordre = melanger(x.q.reponses);
    proposer(x.ordre);
    partie.mode = 'question';
  }
  function choisir(i) {
    if (partie?.mode === 'envers') return accuser(i);
    if (partie?.mode === 'examen') return demanderExamen(i);
    const x = partie?.questions?.[partie.question];
    if (partie?.mode !== 'question' || enPause || performance.now() < partie.libre || !x.ordre[i])
      return;
    partie.mode = '';
    const juste = x.ordre.indexOf(x.q.reponses[0]),
      boutons = $('choix').children,
      bon = i === juste;
    sauve.posees[x.q.id] = (sauve.posees[x.q.id] ?? 0) + 1;
    sauve.justes[x.q.id] = bon ? 1 : 0;
    boutons[i].classList.add(bon ? 'juste' : 'faux');
    if (bon) {
      partie.bonnes++;
      partie.serie++;
      musique.sfx('right', partie.question, nombre);
    } else {
      partie.serie = 0;
      sauve.alertes[x.cas.id] = (sauve.alertes[x.cas.id] ?? 0) + 1;
      regresser();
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
    // Cours réussi : le jeu principal oublie les erreurs d’avant (src/cours.js).
    if (partie.bonnes >= nombre - 1) sauve.reussi = Date.now();
    garder();
    musique.releasePad();
    if (partie.bonnes === nombre) musique.jingle('promote', 2);
    $('titre').textContent = `${partie.bonnes} sur ${nombre} aux vraies questions`;
    $('texte').textContent = espacer(cours.idee);
    $('revoir').innerHTML = partie.fautives
      .map((x) => `<li><b>✗ ${x.q.question}</b> ${x.q.reponses[0]}</li>`)
      .join('');
    $('carnet').innerHTML = situations
      .filter((cas) => sauve.palier[cas.id])
      .map((cas) => {
        const ok = partie.reussies[cas.id] ?? sue(cas),
          fleches = Object.keys(cours.carnet)
            .filter((k) => cas.etat[k] !== undefined)
            .map((k) => `<span>${cours.carnet[k]} ${bref(k, cas.etat[k])}</span>`)
            .join(' '),
          reussis = sauve.palier[cas.id] - 1;
        return `<tr><th><span class="${ok ? 'su' : 'rate'}">${ok ? '✓' : '✗'} ${cas.nom}</span></th><td class="paliers" title="${reussis} palier${reussis > 1 ? 's' : ''} sur 4">${points(reussis)}</td><td>${fleches}</td></tr>`;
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
    if (!partie || t < partie.secours || !aider()) return;
    // Il hésite : un pas de plus, et le cas reviendra sans aide.
    if (partie.phase !== 'manipuler') return eclairer();
    partie.secours = Infinity;
    $('glissiere').classList.add('guide');
  }, 25);

  // ---------- Dessin ----------
  const toile = $('toile'),
    c = toile.getContext('2d'),
    teinte = theme.hue,
    accent = `hsl(${teinte} 83% 77%)`;
  let L = 0,
    H = 0,
    avant = 0;
  function fleche(points, couleur, epaisseur, tirets) {
    c.strokeStyle = c.fillStyle = couleur;
    c.lineWidth = epaisseur;
    c.setLineDash(tirets ?? []);
    c.beginPath();
    points.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y)));
    c.stroke();
    c.setLineDash([]);
    const [a, b] = points.slice(-2);
    c.save();
    c.translate(b[0], b[1]);
    c.rotate(Math.atan2(b[1] - a[1], b[0] - a[0]));
    c.beginPath();
    c.moveTo(2, 0);
    c.lineTo(-8, -6);
    c.lineTo(-8, 6);
    c.fill();
    c.restore();
  }
  // Panneau « stop » : quelque chose coupe le passage à cet endroit.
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
  const scene = creerScene({ c, etat, cles, teinte, accent, calme, fleche, stopper }),
    vueArbre = arbre && creerArbre({ c, accent, calme });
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
    scene.placer(place($('tube')), Object.fromEntries(cles.map((k) => [k, place(noeud(k))])));
    vueArbre?.placer(place($('tube')));
    dessiner();
  }
  function dessiner() {
    if (!L || !H) return;
    const ciel = c.createLinearGradient(0, 0, 0, H);
    ciel.addColorStop(0, `hsl(${teinte} 53% 17%)`);
    ciel.addColorStop(1, `hsl(${teinte} 40% 6%)`);
    c.fillStyle = ciel;
    c.fillRect(0, 0, L, H);
    (enquete ? vueArbre : scene).dessiner();
    // Ce que chaque grandeur vaut, dans les petits tubes.
    if (!signes)
      for (const k of cles)
        noeud(k).querySelector('.niveau i').style.transform = `scaleY(${0.5 + 0.42 * etat[k].v})`;
  }
  new ResizeObserver(taille).observe($('scene'));
  (function image(t) {
    requestAnimationFrame(image);
    const dt = Math.min(0.05, (t - avant) / 1000 || 0);
    avant = t;
    if (enPause || partie?.phase === 'fin' || document.hidden) return;
    if (enquete) vueArbre.avancer(dt);
    else scene.avancer(dt, { figee, geste: partie?.phase === 'manipuler' ? partie.geste : null });
    dessiner();
  })(0);

  // ---------- Commandes ----------
  function auDoigt(zone, cible, action) {
    zone.addEventListener('pointerdown', (e) => {
      const b = e.target.closest(cible);
      if (!b) return;
      e.preventDefault();
      action(b);
    });
    // Au clavier, « Entrée » sur un bouton : un clic sans pointeur.
    zone.addEventListener('click', (e) => {
      const b = e.target.closest(cible);
      if (b && e.detail === 0) action(b);
    });
  }
  auDoigt($('sens'), 'button', (b) => repondre([...$('sens').children].indexOf(b)));
  auDoigt($('choix'), 'button', (b) => choisir(+b.dataset.r));
  auDoigt($('scene'), '.reglable', (n) => reprendre(n.dataset.k));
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
  // Le drapeau et sa fiche sont communs à tous les jeux (src/retours.js).
  createFeedback({
    place: document.querySelector('.controls'),
    pause: pauser,
    card: () => partie && partie.phase !== 'fin' && $('nomCas').textContent,
    says: '#dit',
  });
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
    if (!partie || partie.phase === 'fin') return;
    if (e.key === 'Escape') {
      e.preventDefault();
      pauser(!enPause);
      return;
    }
    if (enPause) return;
    // La position de la touche compte autant que son caractère (AZERTY sans Maj).
    const n = /^[1-9]$/.test(e.key) ? e.key : /^(?:Digit|Numpad)([1-9])$/.exec(e.code)?.[1];
    const cote = { ArrowLeft: -1, ArrowRight: 1 }[e.key];
    if (cote && partie.mode === 'chaine') {
      e.preventDefault();
      parcourir(cote);
    } else if (partie.demande) {
      const haut = $('sens').children[2].hidden ? 1 : 2, // une jauge peut n’avoir que deux valeurs
        rang = { ArrowDown: 0, ArrowUp: haut }[e.key] ?? (n && n <= 3 ? n - 1 : null);
      if (rang === null) return;
      e.preventDefault();
      repondre(rang);
    } else if (n) choisir(n - 1);
  });
  function accueillir() {
    $('accueil').hidden = false;
    $('avancement').value = 0;
    $('etape').textContent = '';
    annoncer('');
    cadrer();
    reposer(false);
    montrer('sens');
    dire('Une seule idée, beaucoup de questions.');
    const n = compterSues();
    $('reprise').textContent = sauve.finis
      ? `Tu trouves seul toute la chaîne de ${n} situation${n > 1 ? 's' : ''} sur ${situations.length}.`
      : cours.accroche;
    reglerAide(`cours-${nomCours}`);
  }
  accueillir();
  taille();
}
