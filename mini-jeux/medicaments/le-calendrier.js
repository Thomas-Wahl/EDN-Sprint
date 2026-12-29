'use strict';

{
  const $ = (id) => document.getElementById(id);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Contenu : une famille par fichier (contenu/calendrier-….js) ----------
  const { niveaux, matiere, titre, durees: communes, questions, morceaux } = choisirFamille(),
    theme = themes[matiere];
  for (const [i, n] of niveaux.entries()) {
    n.morceau = morceaux[i];
    n.durees ??= communes; // les six durées de la famille, ou celles du niveau
    n.cartes = n.cartes.map(([id, noms, cas, question, justes, retenir]) => ({
      id,
      noms,
      cas,
      question,
      justes, // rangs dans « durees » ; deux quand la règle donne une fourchette
      retenir,
    }));
    // Les questions du niveau, toujours au même endroit.
    n.questions = Object.keys(questions).filter((q) => n.cartes.some((x) => x.question === q));
  }

  // ---------- Progression par niveau : « su » vaut 1 quand la durée est trouvée du premier coup, sans aide ----------
  const lire = (n) => {
    const vide = { su: {}, aide: true, tempo: 0, record: 0, tour: {} };
    try {
      return { ...vide, ...JSON.parse(localStorage.getItem(n.cle)) };
    } catch {
      return vide;
    }
  };
  let niveau, sauve, durees;
  const sues = (n, s) => n.cartes.filter((x) => s.su[x.id]).length;
  function garder() {
    try {
      localStorage.setItem(niveau.cle, JSON.stringify(sauve));
    } catch {}
    noterBilan(
      nomDuBilan('le-calendrier'),
      niveaux.map((n) => [n.nom, sues(n, lire(n)), n.cartes.length]),
    );
  }

  // ---------- Musique ----------
  // Un morceau par niveau. Tant que la durée n’est pas trouvée, la même mesure tourne en rond, de plus en
  // plus étouffée ; la bonne réponse libère la bande, et le morceau repart au drop.
  const volume = 0.5,
    ouvert = 18000,
    sourd = 700;
  let audio,
    musique,
    voileSon,
    muet = sonCoupe();
  function ouvrirSon() {
    if (audio) return;
    audio = new (window.AudioContext || window.webkitAudioContext)();
    musique = new SprintMusic(audio);
    musique.bus.gain.value = muet ? 0 : volume;
    voileSon = audio.createBiquadFilter();
    voileSon.frequency.value = ouvert;
    musique.pump.disconnect();
    musique.pump.connect(voileSon).connect(musique.bus);
  }
  function ouvrirVoile(t, vite = 0.03) {
    voileSon.frequency.cancelScheduledValues(t);
    voileSon.frequency.setTargetAtTime(ouvert, t, vite);
  }
  function jouerPas(pas, t) {
    const a = partie.carte,
      temps = pas % 16;
    // La mesure du morceau n’avance pas pendant la question.
    if (!temps && !(a && !a.sonne && a.tourne)) partie.air++;
    if (!temps && a && !a.sonne) a.tourne = true;
    if (!temps && a?.sonne && !a.lance) {
      a.lance = true;
      musique.dropBar = partie.air;
    }
    const e = musique.pulse(
      partie.air * 16 + temps,
      15 / partie.bpm,
      a ? 3 : 1,
      theme,
      niveau.morceau,
      1,
      t,
    );
    if (e.drop) partie.drops.push(t);
  }
  // Chaque durée est une note : plus elle est longue, plus elle est grave.
  function noteDe(rang, t = audio.currentTime + 0.01) {
    const midi = scaleNote(niveau.morceau, (durees.length - rang) * 2) + 24;
    musique.synth('bell', midi, t, 0.4, 0.12, 'fx', 5000, false);
  }
  function accordJuste(rang) {
    const pas = 15 / partie.bpm,
      t = audio.currentTime + 0.01,
      quand = partie.debut + Math.ceil((t - partie.debut) / pas) * pas;
    noteDe(rang, quand);
    [2, 4].forEach((degre, i) =>
      musique.synth(
        'triangle',
        scaleNote(niveau.morceau, (durees.length - rang) * 2 + degre) + 12,
        quand + (i + 1) * pas,
        pas * 3,
        0.09,
        'fx',
      ),
    );
  }

  // ---------- Partie ----------
  const mesures = 5; // temps laissé pour répondre
  let partie = null,
    enPause = false,
    finA = 0;
  const temps = () => 60 / partie.bpm,
    dateDe = (mesure) => partie.debut + mesure * 4 * temps();
  // Ordre au hasard, sans deux cartes de suite à la même réponse ou au même médicament si possible.
  function melanger(cartes) {
    const proches = (x, y) => y && (x.justes[0] === y.justes[0] || x.noms[0] === y.noms[0]),
      reste = cartes
        .map((x) => [Math.random(), x])
        .sort((a, b) => a[0] - b[0])
        .map((x) => x[1]),
      file = [];
    while (reste.length) {
      const i = Math.max(
        0,
        reste.findIndex((x) => !proches(x, file.at(-1))),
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
      air: -1, // mesure du morceau, arrêtée pendant les questions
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
    ouvrirVoile(audio.currentTime);
    vider();
    $('accueil').hidden = $('bilan').hidden = true;
    $('pause').disabled = false;
    dire(
      sauve.aide
        ? 'Si tu hésites, la bonne durée s’allume.'
        : 'Une boucle tourne : trouve la durée pour la libérer.',
    );
    mesurer();
  }
  // Appelée au moment de programmer chaque mesure : carte suivante, ou fin de la boucle.
  function mesure(n, quand) {
    const a = partie.carte;
    if (n === partie.change) suivante(n, quand);
    else if (a && n === a.limite) {
      a.sonne = quand;
      ouvrirVoile(quand);
    }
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
      etat: '', // juste, faux ou montre
      choix: null, // rang touché
      fautes: 0,
      corrige: 0, // quand la bonne durée remplace l’erreur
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
      tourne: false, // la boucle est lancée
      lance: false, // le morceau est reparti
      fini: 0, // date de la réponse
      revele: false,
      guide: null,
      secours: quand + temps() * (perdue(sauve, x.id) ? 2 : 4),
    };
    partie.vues.add(x.id);
    partie.change = Infinity;
    musique.buildBar = musique.dropBar = null;
    voileSon.frequency.cancelScheduledValues(quand);
    voileSon.frequency.setValueAtTime(5000, quand);
    voileSon.frequency.exponentialRampToValueAtTime(sourd, dateDe(limite));
    vider();
    emballer(partie.carte.nom);
    demander(x);
    dire(`${partie.carte.nom}, ${bas(x.cas)} : ${questions[x.question].phrase}`);
  }
  function repondre(rang) {
    const a = partie?.carte;
    if (!a || enPause || a.sonne || a.etat || partie.finie || !durees[rang]) return;
    const t = audio.currentTime;
    if (t < a.libre) return;
    a.choix = rang;
    a.fini = t;
    a.guide = null;
    eteindre();
    if (a.x.justes.includes(rang)) {
      a.etat = 'juste';
      // Une fourchette : ses deux bouts sont justes.
      for (const k of a.x.justes) element(k).classList.add('juste');
      derouler('juste');
      accordJuste(rang);
      dire(`✓ ${a.nom} : ${a.x.retenir}`, 'oui');
      conclure(t);
    } else {
      a.etat = 'faux';
      a.fautes++;
      partie.serie = 0;
      element(rang).classList.add('faux');
      musique.sfx('wrong');
      dire(`✗ ${a.nom} : ${a.x.retenir}`, 'non');
      a.corrige = t + 1.1;
      mesurer();
    }
  }
  // La bande est libérée : le drop part dès la mesure suivante.
  function conclure(t) {
    const a = partie.carte,
      n = Math.ceil(partie.pas / 16);
    ouvrirVoile(t, 0.25);
    if (n >= a.limite) return;
    a.limite = n;
    const reste = dateDe(n) - audio.currentTime;
    if (reste > 0.5) musique.riser(audio.currentTime, reste);
  }
  // La bonne durée s’affiche toute seule.
  function montrer() {
    const a = partie.carte;
    a.corrige = 0;
    eteindre();
    for (const k of a.x.justes) element(k).classList.add('montre');
    derouler('montre');
  }
  function reveler() {
    const a = partie.carte,
      { x } = a,
      rate = a.etat !== 'juste';
    a.revele = true;
    a.rate = rate;
    if (rate && (a.corrige || !a.etat)) montrer();
    if (!a.etat) a.etat = 'montre';
    $('scene').classList.add('fini');
    if (!rate) secouer();
    dire(`${rate ? '✗' : '✓'} ${a.nom} : ${x.retenir}`, rate ? 'non' : 'oui');
    // Trois mesures pour lire une correction, deux quand tout est bon.
    partie.change = a.limite + (rate || a.essai ? 3 : 2);
    noter(a);
    mesurer();
  }
  function noter(a) {
    const { id } = a.x;
    if (a.rate) partie.serie = 0;
    else {
      partie.serie++;
      partie.points +=
        (a.aidee ? 50 : 100) +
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
    titreDe = (x) => `${x.noms.join(', ')} · ${bas(x.cas)}`;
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
      : 'Calendrier tenu';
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
          }</th><td><b>${questions[x.question].nom}</b> : ${x.retenir}</td></tr>`,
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
    } else if (a.corrige && t >= a.corrige) {
      // L’erreur laisse la place à la bonne durée, et la boucle s’arrête.
      montrer();
      conclure(t);
    } else if ((a.essai || a.perdue) && !a.etat && a.guide === null && t >= a.secours) {
      a.guide = a.x.justes[0];
      a.aidee = true;
      element(a.guide).classList.add('guide');
    }
    const fin = dateDe(a.limite);
    $('distance').value = a.sonne ? 0 : Math.max(0, Math.min(1, (fin - t) / (fin - a.ouverte)));
  }
  setInterval(horloge, 25);

  // ---------- Plateau ----------
  const element = (k) => $('durees').children[k];
  // Un petit calendrier : 28 jours (42 pour les durées de plus de quatre semaines), ou 12 mois.
  const jours = ({ jours, sombre = 0 }) => {
      const rangs = jours > 28 ? 6 : 4,
        pas = 52 / rangs;
      return Array.from(
        { length: rangs * 7 },
        (_, i) =>
          `<rect class="${i < jours ? 'plein' : ''}${i < jours && i >= jours - sombre ? ' clair' : ''}" x="${(i % 7) * 13}" y="${(Math.floor(i / 7) * pas).toFixed(1)}" width="10" height="${(pas - (rangs > 4 ? 2 : 3)).toFixed(1)}" rx="2"/>`,
      ).join('');
    },
    mois = ({ mois, suite }) =>
      Array.from(
        { length: 12 },
        (_, i) =>
          `<rect class="${i < mois ? 'plein' : ''}" x="${(i % 6) * 15.5}" y="${Math.floor(i / 6) * 19 + (suite ? 0 : 7)}" width="12.500" height="15" rx="2.500"/>`,
      ).join('') + (suite ? '<path d="M20 44h50m-6-4 6 4-6 4"/>' : '');
  // Les durées et les questions du niveau, côte à côte : la question de la carte s’allume.
  function installer() {
    durees = niveau.durees;
    $('durees').innerHTML = durees
      .map(
        (d, i) =>
          `<button class="duree" type="button" data-k="${i}"><svg viewBox="-1 -1 91 51" aria-hidden="true">${d.jours ? jours(d) : mois(d)}</svg><span>${d.nom}${d.note ? ` <small>${d.note}</small>` : ''}</span><kbd>${i + 1}</kbd></button>`,
      )
      .join('');
    $('questions').innerHTML = niveau.questions
      .map((q) => `<em data-q="${q}">${questions[q].nom}</em>`)
      .join('');
  }
  function demander(x) {
    for (const e of $('questions').children)
      e.classList.toggle('active', e.dataset.q === x?.question);
    $('cas').textContent = x?.cas ?? '';
  }
  // Remet le plateau à neuf pour la carte en cours.
  function vider() {
    $('scene').classList.remove('fini', 'drop');
    for (const e of $('durees').children) e.className = 'duree';
    $('bande').className = 'bande';
    $('reperes').innerHTML = '';
    $('ruban').style.inset = '';
    demander(null);
  }
  function eteindre() {
    for (const e of $('durees').querySelectorAll('.guide')) e.classList.remove('guide');
  }
  // Ce que la durée veut dire, sur la bande : le début, la fin, ou un repère à chaque contrôle.
  function derouler(genre) {
    const { question, justes } = partie.carte.x,
      place = (k) => 10 + k * 16.5, // en % de la bande
      bouts = justes.map(place),
      repere = (x, texte = '') =>
        `<i${x > 70 ? ' class="fin"' : ''} style="left:${x}%">${texte && `<b>${texte}</b>`}</i>`;
    $('bande').className = `bande ${genre} ${question}`;
    if (question === 'agit') {
      $('ruban').style.inset = `0 0 0 ${bouts[0]}%`;
      $('reperes').innerHTML = repere(bouts[0], 'Il agit');
    } else if (question === 'controle') {
      // Plus le contrôle est fréquent, plus les repères sont serrés.
      const pas = [7, 13, 20, 28, 42, 80][justes[0]];
      let marques = '';
      for (let x = pas; x < 99; x += pas) marques += repere(x);
      $('reperes').innerHTML = marques;
    } else {
      $('ruban').style.inset = `0 ${100 - bouts.at(-1)}% 0 0`;
      $('reperes').innerHTML = repere(bouts.at(-1), question === 'arret' ? 'Stop' : 'Fin');
    }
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

  // ---------- Dessin : le décor, l’onde du drop, la formule et la bande qui tourne ----------
  const toile = $('toile'),
    c = toile.getContext('2d'),
    f = $('formule').getContext('2d');
  const teinte = theme.hue,
    accent = `hsl(${teinte} 83% 77%)`,
    blanc = '#f2f5fb';
  let L = 0,
    H = 0,
    fond = null,
    centre = null, // milieu de la bande, d’où part l’onde du drop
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
    fond = peindreDecor(L, H, d, teinte, (p, u, rail) => flacons(p, u, rail, L, teinte));
    const b = $('bande').getBoundingClientRect();
    centre = { x: b.left - r.left + b.width / 2, y: b.top - r.top + b.height / 2 };
    const face = $('formule').parentElement.getBoundingClientRect();
    cadreFormule = {
      x: face.width / 2,
      y: face.height / 2,
      l: face.width - 12,
      h: face.height - 12,
    };
    $('formule').width = Math.round(face.width * d);
    $('formule').height = Math.round(face.height * d);
    f.setTransform(d, 0, 0, d, 0, 0);
    if (partie?.carte) {
      ajusterBoite($('dci'), $('noms'));
      traceFormule = -1;
    }
    dessiner();
  }
  function dessiner() {
    if (!L || !H || !fond) return;
    const enJeu = partie && !partie.finie,
      t = enJeu ? audio.currentTime : 0,
      a = enJeu ? partie.carte : null,
      battue = enJeu ? Math.max(0, (t - partie.debut) / temps()) : 0;
    c.drawImage(fond, 0, 0, L, H);
    const dernier = enJeu ? partie.drops.findLast((d) => d <= t) : undefined,
      drop = dernier === undefined || calme ? 0 : Math.max(0, 1 - (t - dernier) / 0.9);
    if (drop) {
      c.strokeStyle = `hsl(${teinte} 83% 77% / ${0.5 * drop})`;
      c.lineWidth = 10 * drop;
      c.beginPath();
      c.arc(centre.x, centre.y, (1 - drop) * L * 0.6, 0, 7);
      c.stroke();
    }
    if (!enJeu) {
      f.clearRect(0, 0, 2000, 2000);
      return;
    }
    // La bande défile, puis revient d’un coup au début de la mesure tant que la boucle tourne.
    if (!calme) {
      const mesures = battue / 4,
        x = a && !a.sonne && !a.fini ? (mesures % 1) * 70 : mesures * 56;
      $('ruban').style.backgroundPositionX = `${x.toFixed(1)}px`;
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
  $('durees').addEventListener('pointerdown', (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    e.preventDefault();
    repondre(+b.dataset.k);
  });
  // Au clavier, « Entrée » sur un bouton : un clic sans pointeur.
  $('durees').addEventListener('click', (e) => {
    const b = e.target.closest('button');
    if (b && e.detail === 0) repondre(+b.dataset.k);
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
    card: () => partie?.carte && `${partie.carte.nom}, ${partie.carte.x.cas}`,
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
      rang = n - 1;
    if (enPause || !durees[rang] || !partie.carte) return;
    e.preventDefault();
    repondre(rang);
  });
  function choisir(n) {
    niveau = n;
    sauve = lire(n);
    installer();
    $('type').textContent = n.quoi;
  }
  function accueillir() {
    const n = sues(niveau, sauve),
      total = niveau.cartes.length;
    $('distance').value = 1;
    $('dci').textContent = 'Le calendrier';
    $('noms').innerHTML = '';
    vider();
    ajusterBoite($('dci'), $('noms'));
    dire('Six durées, toujours à la même place.');
    mesurer();
    $('famille').textContent = titre ?? theme.label;
    $('nomNiveau').textContent = `Le calendrier · ${niveau.nom}`;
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
