'use strict';

{
  const $ = (id) => document.getElementById(id);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Contenu : une famille par fichier (contenu/plaquette-….js) ----------
  const { niveaux, matiere, titre, questions, gestes, morceaux } = choisirFamille(),
    theme = themes[matiere];
  for (const [i, n] of niveaux.entries()) {
    n.morceau = morceaux[i];
    n.oublis = n.forme === 'comprimes';
    // Autant de mesures que de rangées : la lecture parcourt la plaquette une fois, une rangée par mesure.
    n.rangees = n.forme === 'semaines' ? 6 : 5;
    if (n.oublis) continue;
    n.cartes = n.cartes.map(([id, noms, evenement, question, quoi, justes, retenir]) => ({
      id,
      noms,
      evenement, // ce qui s’est passé au jour 0
      question,
      quoi, // ce qu’il faut dater
      justes, // cases justes ; plusieurs quand la règle donne une fourchette
      titre: `${noms.join(', ')} · ${evenement ? `${bas(evenement)} : ` : ''}${bas(quoi)}`,
      retenir,
    }));
  }
  // Pas de majuscule au milieu d’une phrase, sauf pour les sigles.
  function bas(nom) {
    return /^.[a-zà-ÿ]/.test(nom) ? nom[0].toLowerCase() + nom.slice(1) : nom;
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
      nomDuBilan('la-plaquette'),
      niveaux.map((n) => [n.nom, sues(n, lire(n)), n.cartes.length]),
    );
  }

  // ---------- Musique ----------
  // Un morceau par niveau, et par-dessus, la plaquette elle-même : une rangée par mesure, une case par croche.
  // Un comprimé pris donne une note, un comprimé oublié ou une pause donne un silence.
  const volume = 0.5,
    ouvert = 18000,
    sourd = 2600;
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
      mesure = Math.floor(pas / 16),
      temps = pas % 16;
    if (!temps && a?.sonne && !a.lance) {
      a.lance = true;
      musique.dropBar = mesure;
    }
    const e = musique.pulse(
      pas,
      15 / partie.bpm,
      a && !a.sonne ? 2 : 3,
      theme,
      niveau.morceau,
      1,
      t,
    );
    if (e.drop) partie.drops.push(t);
    if (a && !a.sonne && temps % 2 === 0 && temps < 14)
      lireCase(a, mesure - a.depart, temps / 2, t);
  }
  // La lecture passe sur une case.
  const air = [0, 2, 4, 5, 4, 2, 1];
  function lireCase(a, rangee, colonne, t) {
    const e = caseEn(rangee, colonne);
    a.lue = { e, t };
    if (!e || (niveau.oublis && !e.classList.contains('pris'))) return;
    const midi = scaleNote(niveau.morceau, air[colonne] + rangee) + 24;
    musique.synth('pluck', midi, t, 0.16, niveau.oublis ? 0.1 : 0.045, 'fx', 4200, false);
  }
  function accordJuste(rang) {
    const pas = 15 / partie.bpm,
      t = audio.currentTime + 0.01,
      quand = partie.debut + Math.ceil((t - partie.debut) / pas) * pas;
    [0, 2, 4].forEach((degre, i) =>
      musique.synth(
        'bell',
        scaleNote(niveau.morceau, rang * 2 + degre) + 24,
        quand + i * pas,
        pas * 3,
        0.1,
        'fx',
        5000,
        false,
      ),
    );
  }

  // ---------- Partie ----------
  let partie = null,
    enPause = false,
    finA = 0;
  const temps = () => 60 / partie.bpm,
    dateDe = (mesure) => partie.debut + mesure * 4 * temps();
  // Ordre au hasard, sans deux cartes de suite sur le même médicament si possible.
  function melanger(cartes) {
    const proches = (x, y) => y && x.noms[0] === y.noms[0],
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
        ? 'Si tu hésites, la bonne case s’allume.'
        : 'La lecture parcourt la plaquette : réponds avant la dernière rangée.',
    );
    mesurer();
  }
  // Appelée au moment de programmer chaque mesure : carte suivante, ou fin de la plaquette.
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
    const limite = n + niveau.rangees,
      cas = niveau.oublis ? oubli.tirer(x.tirage) : null;
    partie.carte = {
      x,
      cas,
      nom: x.noms[tour % x.noms.length],
      aFaire: aFaireDans(x, cas),
      etat: '', // juste, faux ou montre
      faute: '', // ce qui n’allait pas dans le geste raté
      corrige: 0, // quand la bonne réponse remplace l’erreur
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
      lance: false, // le morceau est reparti
      lue: null, // case où passe la lecture
      fini: 0, // date de la réponse
      revele: false,
      guide: null,
      secours: quand + temps() * (perdue(sauve, x.id) ? 2 : 4),
    };
    partie.vues.add(x.id);
    partie.change = Infinity;
    musique.buildBar = musique.dropBar = null;
    voileSon.frequency.cancelScheduledValues(quand);
    voileSon.frequency.setValueAtTime(ouvert, quand);
    voileSon.frequency.exponentialRampToValueAtTime(sourd, dateDe(limite));
    vider();
    emballer(partie.carte.nom);
    garnir(partie.carte);
    dire(
      cas
        ? `${partie.carte.nom} : ${cas.retard} heures de retard. Que fait-elle ?`
        : `${partie.carte.nom}. ${x.evenement ? `${x.evenement}. ` : ''}${questions[x.question]} : ${bas(x.quoi)} ?`,
    );
  }
  // Ce qui est attendu : un geste, et les cases qui le valident. « montre » : celles que la correction allume.
  function aFaireDans(x, cas) {
    if (!cas) return [{ geste: 'jour', cases: x.justes, montre: x.justes }];
    const { urgence, enchainer, preservatif } = oubli.conduite(cas),
      liste = [];
    if (urgence.length) liste.push({ geste: 'urgence', cases: urgence, montre: urgence });
    if (enchainer) liste.push({ geste: 'enchainer' });
    if (preservatif.length)
      liste.push({ geste: 'preservatif', cases: preservatif, montre: [cas.jour + 7] });
    return [...liste, { geste: 'continuer' }];
  }
  const boutonDe = (geste, i) =>
    geste === 'continuer' ? $('continuer') : geste === 'enchainer' ? $('sauter') : element(i);
  // Un geste de la joueuse ou du joueur ; « i » est la case touchée.
  function repondre(geste, i) {
    const a = partie?.carte;
    if (!a || enPause || a.sonne || a.etat || partie.finie) return;
    const t = audio.currentTime,
      e = boutonDe(geste, i);
    if (t < a.libre || !e || e.classList.contains('juste')) return;
    if (a.cas && i === a.cas.jour) {
      // Le comprimé oublié est toujours pris tout de suite : ce geste ne compte pas.
      e.classList.add('pris');
      return;
    }
    const attendu = a.aFaire.find((x) => x.geste === geste);
    // Un geste déjà fait : un second appui à côté ne compte pas.
    if (attendu?.fait) return;
    eteindre();
    a.guide = null;
    const reste = a.aFaire.filter((x) => !x.fait),
      juste =
        attendu &&
        (geste === 'continuer' ? reste.length === 1 : !attendu.cases || attendu.cases.includes(i));
    if (!juste) {
      a.etat = 'faux';
      a.fini = t;
      a.faute = reproche(a, geste, i);
      partie.serie = 0;
      e.classList.add('faux');
      musique.sfx('wrong');
      dire(`✗ ${phrase(a)}`, 'non');
      a.corrige = t + 1.1;
      mesurer();
      return;
    }
    attendu.fait = true;
    e.classList.add('juste');
    accomplir(a, attendu, i, 'juste');
    accordJuste(a.aFaire.filter((x) => x.fait).length);
    if (reste.length > 1) {
      a.secours = t + temps() * 4;
      return;
    }
    a.etat = 'juste';
    a.fini = t;
    dire(`✓ ${phrase(a)}`, 'oui');
    conclure(t);
  }
  // Ce que le geste change sur la plaquette.
  function accomplir(a, { geste, montre }, i, genre) {
    if (geste === 'enchainer') {
      $('plaquette').classList.add('enchainee');
      $('sauter').textContent = 'Suite';
      for (let j = 21; j < 28; j++) element(j).querySelector('b').textContent = j - 20;
    } else if (geste === 'preservatif') {
      for (let j = a.cas.jour + 1; j <= (i ?? montre[0]); j++) element(j)?.classList.add('protege');
    } else if (geste === 'jour') {
      // Une fourchette : toutes ses cases sont justes.
      for (const j of montre) element(j).classList.add(genre);
      const bord = a.x.question === 'des' ? montre[0] : montre.at(-1);
      for (const e of $('plaquette').querySelectorAll('.alveole')) {
        const j = +e.dataset.i;
        if (a.x.question === 'des' ? j > bord : j < montre[0]) e.classList.add('passe');
      }
    }
    if (a.cas)
      for (const e of $('questions').children) if (e.dataset.q === geste) e.classList.add('active');
  }
  function reproche({ x, cas, aFaire }, geste, i) {
    if (!cas) return '';
    const attendu = aFaire.find((y) => y.geste === geste);
    if (geste === 'continuer') return 'Pas encore. ';
    if (aFaire.length === 1)
      return x.tirage.inactif && cas.jour >= cas.actifs ? '' : 'Retard permis. ';
    if (geste === 'urgence') return 'Ce rapport est trop ancien. ';
    if (geste === 'enchainer') return 'La pause est encore loin. ';
    return i < attendu.cases[0] ? 'Trop tôt. ' : 'Trop tard. ';
  }
  // La phrase à lire : d’abord ce qui n’allait pas, puis la règle.
  function phrase({ x, nom, cas, aFaire, faute }) {
    if (!cas) return `${nom} : ${x.retenir}`;
    const fait = (geste) => aFaire.some((y) => y.geste === geste);
    if (cas.jour >= cas.actifs) return `${faute}${x.famille} : l’oublier ne change rien.`;
    if (!fait('preservatif'))
      return `${faute}${x.famille}, ${cas.retard} heures pour ${cas.tolerance} permises : elle le prend, rien de plus.`;
    const suite = [
      fait('urgence') && 'contraception d’urgence',
      fait('enchainer') && 'pas de pause',
      `préservatif 7 jours${fait('urgence') ? ' au moins' : ''}`,
    ].filter(Boolean);
    return `${faute}${x.famille}, ${cas.retard} heures pour ${cas.tolerance} permises : ${suite.join(', ')}.`;
  }
  // Tout est trouvé : le drop part dès la mesure suivante.
  function conclure(t) {
    const a = partie.carte,
      n = Math.ceil(partie.pas / 16);
    ouvrirVoile(t, 0.25);
    if (n >= a.limite) return;
    a.limite = n;
    const reste = dateDe(n) - audio.currentTime;
    if (reste > 0.5) musique.riser(audio.currentTime, reste);
  }
  // La bonne réponse s’affiche toute seule.
  function montrer() {
    const a = partie.carte;
    a.corrige = 0;
    eteindre();
    for (const x of a.aFaire) {
      if (x.fait) continue;
      for (const i of x.montre ?? [undefined]) boutonDe(x.geste, i).classList.add('montre');
      accomplir(a, x, undefined, 'montre');
    }
  }
  function reveler() {
    const a = partie.carte,
      rate = a.etat !== 'juste';
    a.revele = true;
    a.rate = rate;
    if (rate && (a.corrige || !a.etat)) montrer();
    if (!a.etat) a.etat = 'montre';
    $('scene').classList.add('fini');
    if (!rate) secouer();
    dire(`${rate ? '✗' : '✓'} ${phrase(a)}`, rate ? 'non' : 'oui');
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
      : 'Plaquette finie';
    $('texte').textContent =
      `${partie.points.toLocaleString('fr-FR')} points${record ? ', ton record' : ''}. ${suite}`;
    $('revoir').innerHTML = ratees
      .map((x) => `<li><b>✗ ${x.titre}</b> : ${x.retenir}</li>`)
      .join('');
    $('carnet').innerHTML = cartes
      .map(
        (x) =>
          `<tr><th>${
            partie.ratees.has(x.id)
              ? `<span class="rate">✗ ${x.titre}</span>`
              : `<span class="su">✓ ${x.titre}</span>`
          }</th><td>${niveau.oublis ? '' : `<b>${questions[x.question]}</b> : `}${x.retenir}</td></tr>`,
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
      // L’erreur laisse la place à la bonne réponse.
      montrer();
      conclure(t);
    } else if ((a.essai || a.perdue) && !a.etat && a.guide === null && t >= a.secours) {
      const { geste, montre } = a.aFaire.find((x) => !x.fait);
      a.guide = geste;
      a.aidee = true;
      boutonDe(geste, montre?.[0]).classList.add('guide');
    }
    const fin = dateDe(a.limite);
    $('distance').value = a.sonne ? 0 : Math.max(0, Math.min(1, (fin - t) / (fin - a.ouverte)));
  }
  setInterval(horloge, 25);

  // ---------- Plateau ----------
  const element = (i) => $('plaquette').querySelector(`[data-i="${i}"]`),
    // Au jour 0, la première rangée est l’évènement : la lecture y passe sans case.
    caseEn = (rangee, colonne) =>
      niveau.forme === 'jours'
        ? element((rangee - 1) * 7 + colonne + 1)
        : element(rangee * 7 + colonne + (niveau.oublis ? -7 : 1));
  const coeur =
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.500 4 12.500a5 5 0 0 1 8-6 5 5 0 0 1 8 6Z"/></svg>';
  // Les cases du niveau : 35 jours autour d’une plaquette, 28 jours après un évènement, ou 41 semaines.
  function installer() {
    const { forme } = niveau,
      alveole = (i, texte) =>
        `<button class="alveole" type="button" data-i="${i}"><b>${texte}</b></button>`,
      rang = (texte) => `<span class="rang">${texte}</span>`;
    let html = '';
    for (let r = 0; r < niveau.rangees; r++) {
      if (forme === 'jours' && !r) {
        html += rang('J0') + '<span class="evenement" id="evenement"></span>';
        continue;
      }
      if (forme === 'comprimes')
        html +=
          r === 4 ? '<button class="rang" id="sauter" type="button"></button>' : rang(r || 'Avant');
      if (forme === 'jours') html += rang(`S${r}`);
      for (let k = 0; k < 7; k++) {
        const i = r * 7 + k + (forme === 'comprimes' ? -7 : forme === 'jours' ? -6 : 1);
        html += alveole(i, forme === 'comprimes' ? '' : i);
      }
    }
    $('plaquette').innerHTML = html;
    $('plaquette').className = `plaquette ${forme}`;
    $('continuer').hidden = !niveau.oublis;
    $('questions').innerHTML = Object.entries(niveau.oublis ? gestes : questions)
      .map(([q, nom]) => `<em data-q="${q}">${nom}</em>`)
      .join('');
  }
  // Remet le plateau à neuf : la plaquette est vide.
  function vider() {
    $('scene').classList.remove('fini', 'drop');
    $('plaquette').classList.remove('enchainee');
    for (const e of $('plaquette').querySelectorAll('.alveole')) {
      e.className = 'alveole';
      e.disabled = false;
      e.querySelector('svg')?.remove();
    }
    for (const e of $('questions').children) e.classList.remove('active');
    $('continuer').className = '';
    $('cas').textContent = '';
    if (niveau.oublis) {
      $('sauter').className = 'rang';
      $('sauter').textContent = 4;
      $('sauter').disabled = true;
      numeroter({ actifs: 21, pause: true, jour: -8, rapports: [] });
    }
    if ($('evenement')) $('evenement').textContent = '';
  }
  // Chaque case de la plaquette : comprimé pris, oublié, à venir, sans hormone, ou jour de pause.
  function numeroter({ actifs, pause, inactif, jour, rapports }) {
    for (const e of $('plaquette').querySelectorAll('.alveole')) {
      const i = +e.dataset.i,
        n = i < 0 ? i + 28 : i, // rang dans sa propre plaquette
        creux = n >= actifs;
      e.querySelector('b').textContent = creux && pause ? '' : n + 1;
      e.classList.toggle('vide', creux && pause);
      e.classList.toggle('inerte', creux && !!inactif);
      e.classList.toggle('pris', i < jour && !(creux && pause));
      e.classList.toggle('oubli', i === jour);
      e.disabled = i < jour && !rapports.includes(i);
      e.setAttribute(
        'aria-label',
        `${creux ? (pause ? 'Pause' : 'Comprimé sans hormone') : 'Comprimé'} ${n + 1}${i === jour ? ', oublié' : ''}${rapports.includes(i) ? ', rapport' : ''}`,
      );
      if (rapports.includes(i)) e.insertAdjacentHTML('beforeend', coeur);
    }
  }
  function garnir({ x, cas }) {
    if (!cas) {
      if ($('evenement')) $('evenement').textContent = x.evenement;
      $('cas').textContent = x.quoi;
      for (const e of $('questions').children)
        e.classList.toggle('active', e.dataset.q === x.question);
      return;
    }
    numeroter(cas);
    $('cas').textContent = `${cas.retard} heures de retard`;
    $('sauter').textContent = cas.pause ? 'Pause' : 4;
    $('sauter').disabled = !cas.pause;
  }
  function eteindre() {
    for (const e of document.querySelectorAll('.guide')) e.classList.remove('guide');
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

  // ---------- Dessin : le décor, l’onde du drop, la formule et la lecture ----------
  const toile = $('toile'),
    c = toile.getContext('2d'),
    f = $('formule').getContext('2d');
  const teinte = theme.hue,
    accent = `hsl(${teinte} 83% 77%)`,
    blanc = '#f2f5fb';
  let L = 0,
    H = 0,
    fond = null,
    centre = null, // milieu de la plaquette, d’où part l’onde du drop
    traceFormule = 1,
    derniereLue = null,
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
    const b = $('plaquette').getBoundingClientRect();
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
      a = enJeu ? partie.carte : null;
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
    // Après la réponse, elle reprend sa plaquette : un comprimé par croche.
    if (a?.revele && a.cas) {
      const fin = Math.min(27, a.cas.jour + Math.floor((t - a.sonne) / (temps() / 2)));
      for (let i = a.repris ?? a.cas.jour; i <= fin; i++) {
        a.repris = i + 1;
        if (i < a.cas.actifs || a.aFaire.some((x) => x.geste === 'enchainer'))
          element(i).classList.add('pris');
      }
    }
    // La case lue s’éclaire le temps d’une croche.
    const lue = a && !a.sonne && a.lue && t >= a.lue.t ? a.lue.e : null;
    if (lue !== derniereLue) {
      derniereLue?.classList.remove('lue');
      lue?.classList.add('lue');
      derniereLue = lue;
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
  // Le geste d’un bouton : une case, la pause, ou « Continuer ».
  function toucher(b) {
    if (!b || b.disabled) return;
    if (b.id === 'continuer') repondre('continuer');
    else if (b.id === 'sauter') repondre('enchainer');
    else {
      const i = +b.dataset.i,
        cas = partie?.carte?.cas;
      repondre(!cas ? 'jour' : i < cas.jour ? 'urgence' : 'preservatif', i);
    }
  }
  for (const zone of [$('plaquette'), $('continuer')]) {
    zone.addEventListener('pointerdown', (e) => {
      const b = e.target.closest('button');
      if (!b) return;
      e.preventDefault();
      toucher(b);
    });
    // Au clavier, « Entrée » sur un bouton : un clic sans pointeur.
    zone.addEventListener('click', (e) => e.detail === 0 && toucher(e.target.closest('button')));
  }
  // Au clavier, les flèches passent d’une case à l’autre, dans la direction demandée.
  function deplacer(dx, dy) {
    const boutons = [...document.querySelectorAll('#plaquette button, #continuer')].filter(
        (b) => !b.disabled && b.offsetParent,
      ),
      milieu = (b) => {
        const r = b.getBoundingClientRect();
        return [r.left + r.width / 2, r.top + r.height / 2];
      },
      ici = boutons.includes(document.activeElement) ? document.activeElement : null;
    if (!ici) {
      (element(partie.carte?.cas?.jour) ?? boutons[0])?.focus();
      return;
    }
    const [x, y] = milieu(ici);
    let mieux = null,
      moins = Infinity;
    for (const b of boutons) {
      const [u, v] = milieu(b),
        avant = (u - x) * dx + (v - y) * dy,
        cote = Math.abs((u - x) * dy) + Math.abs((v - y) * dx);
      if (b === ici || avant < 4) continue;
      // Une case de la même ligne d’abord.
      const ecart = avant + cote * 3;
      if (ecart < moins) {
        moins = ecart;
        mieux = b;
      }
    }
    mieux?.focus();
  }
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
    card: () => {
      const a = partie?.carte;
      return (
        a &&
        (a.cas
          ? `${a.nom}, comprimé ${a.cas.jour + 1}, ${a.cas.retard} heures de retard, rapport ${a.cas.rapports.map((r) => `${a.cas.jour - r} jours avant`).join(' et ') || 'aucun'}`
          : `${a.nom}, ${a.x.evenement ? `${bas(a.x.evenement)}, ` : ''}${bas(a.x.quoi)}`)
      );
    },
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
    if (e.key === 'Escape') {
      e.preventDefault();
      pauser(!enPause);
      return;
    }
    if (enPause) return;
    const fleche = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[
      e.key
    ];
    if (fleche) {
      e.preventDefault();
      deplacer(...fleche);
    } else if (e.key === 'Enter' && niveau.oublis && !document.activeElement?.closest('button, a')) {
      e.preventDefault();
      repondre('continuer');
    }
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
    $('dci').textContent = 'La plaquette';
    $('noms').innerHTML = '';
    vider();
    ajusterBoite($('dci'), $('noms'));
    dire('Une plaquette, une réponse à toucher.');
    mesurer();
    $('famille').textContent = titre ?? theme.label;
    $('nomNiveau').textContent = `La plaquette · ${niveau.nom}`;
    $('niveaux').innerHTML = niveaux
      .map(
        (v, i) =>
          `<button type="button" data-n="${i}" aria-pressed="${v === niveau}">${v.nom}<small>${sues(v, lire(v))} / ${v.cartes.length} ${v.unite}</small></button>`,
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
