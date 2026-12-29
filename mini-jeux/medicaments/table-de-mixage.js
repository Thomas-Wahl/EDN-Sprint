'use strict';

{
  const $ = (id) => document.getElementById(id);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Contenu : une famille de médicaments (dossier contenu/) ----------
  // Couleur, pictogramme et motifs d’arpège viennent de la matière du jeu principal (data/themes.js).
  // « cibles » d’un niveau : des mesures (curseurs qui montent ou baissent) ou des zones du corps à toucher.
  const { matiere, titre, cardiaque, classes, niveaux, courants, morceaux } = choisirFamille(),
    theme = themes[matiere],
    auCorps = (n) => Array.isArray(Object.values(n.cibles)[0]),
    corps = niveaux.find(auCorps),
    zones = corps.cibles,
    mesures = niveaux.find((n) => n !== corps)?.cibles ?? {};
  for (const k in zones) {
    const [nom, x, y, cote, ligne] = zones[k];
    zones[k] = { nom, x, y, cote, ligne, trace: organes[k] };
  }
  for (const n of niveaux)
    n.cartes = n.cartes.map(([classe, effets, retenir, options = {}]) => {
      const [nom, est, ...noms] = classes[classe],
        rares = { ...(n === corps ? courants : {}), ...options.rares };
      return { classe, nom, est, noms, effets, retenir, ...options, rares };
    });

  // ---------- Progression par niveau : « su » vaut 1 quand tout est réglé du premier coup, sans aide ----------
  const lire = (n) => {
    const vide = { su: {}, aide: true, tempo: 0, record: 0, tour: {} };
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
      nomDuBilan('table-de-mixage'),
      niveaux.map((n) => [n.nom, sues(n, lire(n)), n.cartes.length]),
    );
  }

  // ---------- Musique ----------
  // Chaque curseur commande une piste du morceau : d’abord étouffée, elle s’ouvre quand le réglage est bon,
  // claire si la mesure monte, sourde si elle baisse. Au drop, tout s’ouvre.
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
    // Un filtre et un niveau par piste, entre la voie du moteur et sa sortie.
    for (const voie of ['drums', 'bass', 'pad', 'lead']) {
      const canal = musique.channels[voie],
        filtre = audio.createBiquadFilter(),
        porte = audio.createGain(),
        vu = audio.createAnalyser();
      vu.fftSize = 256;
      canal.disconnect();
      canal
        .connect(filtre)
        .connect(porte)
        .connect(voie === 'drums' ? musique.bus : musique.pump);
      porte.connect(vu);
      voies[voie] = { filtre, porte, vu, onde: new Float32Array(256), niveau: 0 };
    }
    for (const voie in voies) filtrer(voie, 'etouffe', 0);
  }
  // Coupure du filtre, en hertz, puis niveau, pour chaque état d’une piste.
  const reglages = {
    etouffe: { drums: [150, 0.55], bass: [170, 0.5], pad: [420, 0.5], lead: [480, 0.4] },
    baisse: { drums: [1100, 1], bass: [420, 1.1], pad: [900, 1.1], lead: [1300, 1.1] },
    monte: { drums: [18000, 1], bass: [6000, 1], pad: [9000, 1.15], lead: [18000, 1] },
  };
  function filtrer(voie, etat, t) {
    const [coupure, niveau] = reglages[etat][voie],
      { filtre, porte } = voies[voie];
    filtre.frequency.setTargetAtTime(coupure, t, 0.05);
    porte.gain.setTargetAtTime(niveau, t, 0.05);
    // L’écho de la mélodie ne passe pas par sa piste : il se ferme avec elle.
    if (voie === 'lead')
      musique.echoSend.gain.setTargetAtTime(etat === 'etouffe' ? 0 : 0.2, t, 0.05);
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
  // Chaque bon réglage monte d’une note dans l’accord, sur la prochaine double croche.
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
    voileSon.frequency.exponentialRampToValueAtTime(18000, t + 120 / partie.bpm);
  }

  // ---------- Partie ----------
  const mesuresAvantDrop = 8; // une quinzaine de secondes par médicament
  let partie = null,
    enPause = false,
    finA = 0;
  const temps = () => 60 / partie.bpm;
  // Ordre au hasard, sans deux cartes de suite aux mêmes réglages tant que c’est possible.
  function melanger(cartes) {
    const profil = (x) => JSON.stringify(x?.effets),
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
      choc: -9,
      finie: false,
    };
    musique.resetArrangement();
    for (const voie in voies) filtrer(voie, 'etouffe', audio.currentTime);
    tracer({});
    vider();
    $('accueil').hidden = $('bilan').hidden = true;
    $('pause').disabled = false;
    dire(
      sauve.aide
        ? 'Si tu hésites, la bonne réponse s’allume.'
        : 'Un voyant par réponse à trouver, avant le drop.',
    );
    mesurer();
  }
  // Appelée au moment de programmer chaque mesure : change de carte, ou lance le drop.
  function mesure(n, quand) {
    const a = partie.carte;
    if (n === partie.change) suivante(n, quand);
    else if (a && n === a.drop) {
      a.sonne = quand;
      // Ce qui manque manque aussi dans la musique, pendant une mesure.
      for (const k in a.effets)
        if (a.etats[k] !== 'juste' && niveau !== corps) a.muettes.push(mesures[k].voie);
      for (const voie in voies) if (!a.muettes.includes(voie)) filtrer(voie, 'monte', quand);
    } else if (a?.sonne && n === a.drop + 1) for (const v of a.muettes) filtrer(v, 'monte', quand);
  }
  function suivante(n, quand) {
    const x = partie.file.shift();
    musique.buildBar = musique.dropBar = null;
    if (!x) {
      finir();
      return;
    }
    const noms = x.noms,
      tour = sauve.tour[x.classe] ?? 0;
    sauve.tour[x.classe] = (tour + 1) % noms.length;
    partie.carte = {
      x,
      effets: x.effets,
      nom: noms[tour % noms.length],
      etats: {}, // par piste ou par zone : juste, faux, montre
      corrections: [],
      muettes: [],
      fautes: 0,
      debut: quand,
      libre: quand + 0.15, // un appui parti pour la carte précédente ne compte pas
      drop: n + mesuresAvantDrop,
      sonne: 0,
      revele: false,
      // Première rencontre : la réponse s’allume si elle tarde.
      essai:
        !partie.vues.has(x.classe) &&
        (sauve.aide === 'toutes' || (sauve.aide && !sauve.su[x.classe])),
      perdue: perdue(sauve, x.classe), // l’aide revient, plus tôt
      aidee: false,
      guide: null,
      secours: quand + temps() * (perdue(sauve, x.classe) ? 2 : 4),
    };
    partie.vues.add(x.classe);
    partie.change = Infinity;
    musique.buildBar = n + mesuresAvantDrop - 1;
    musique.dropBar = n + mesuresAvantDrop;
    for (const voie in voies) filtrer(voie, 'etouffe', quand);
    tracer({});
    vider();
    emballer(partie.carte.nom);
    $('mention').textContent = x.mention ?? '';
    dire(`${titreDe(partie.carte.nom, x)} : ${niveau.question}`);
  }
  // « Prednisone, 6 mois » : la durée compte autant que le nom.
  const titreDe = (nom, x) => (x.mention ? `${nom}, ${x.mention}` : nom);
  const aTrouver = (a) => Object.keys(a.effets);
  const element = (k) => $(niveau === corps ? 'corps' : 'pistes').querySelector(`[data-k="${k}"]`);

  // Chaque réglage à trouver a sa réponse : un appui de plus ne compte pas.
  const complet = (a) => aTrouver(a).every((k) => a.etats[k]);
  // « il monte », « elle baisse », « ils baissent » : le pronom vient de la mesure. Avec « mots », « elles sont larges ».
  const verbe = (k, sens) => {
    const { pronom = 'il', mots } = niveau.cibles[k];
    if (mots) return `${pronom} sont ${mots[sens > 0 ? 0 : 1]}`;
    return `${pronom} ${sens > 0 ? 'monte' : 'baisse'}${pronom.endsWith('s') ? 'nt' : ''}`;
  };

  // Une réponse : un curseur et son sens, ou une zone du corps.
  function repondre(cle, sens) {
    const a = partie?.carte;
    if (!a || enPause || a.sonne || partie.finie) return;
    const t = audio.currentTime,
      k = a.x.aussi?.[cle] ?? cle;
    if (t < a.libre || a.etats[k] || a.etats[cle] || complet(a)) return;
    const voulu = a.effets[k],
      rare = a.x.rares[k],
      nom = niveau.cibles[k].nom;
    if (niveau === corps ? voulu : voulu === sens) {
      etat(k, 'juste');
      noteDe(aTrouver(a).filter((q) => a.etats[q] === 'juste').length);
      ouvrirPiste(k, sens);
      dire(niveau === corps ? `✓ ${voulu}` : `✓ ${nom} : ${verbe(k, sens)}.`, 'oui');
      if (a.guide) {
        a.guide = null;
        eteindre();
      }
      a.secours = t + temps() * 2;
      verifier();
    } else if (niveau === corps ? rare : rare?.[0] === sens || rare?.[0] === 0) {
      hesiter(k);
      dire(
        `${nom} : ${niveau === corps ? rare : rare[1]}`.replace(
          / : (\p{Lu})/u,
          (m, l) => ` : ${l.toLowerCase()}`,
        ),
        'doute',
      );
    } else {
      a.fautes++;
      partie.serie = 0;
      partie.choc = t;
      etat(k, 'faux', sens);
      if (niveau !== corps) a.corrections.push({ k, quand: t + 0.8 });
      sonFaux();
      dire(
        niveau === corps
          ? `✗ ${nom} : ce n’est pas un effet à retenir ici.`
          : voulu
            ? `✗ ${nom} : c’est l’inverse, ${verbe(k, voulu)}.`
            : `✗ ${nom} : pas d’effet à retenir ici.`,
        'non',
      );
      mesurer();
    }
  }
  // Tout est réglé : le drop part dès la mesure suivante.
  function verifier() {
    const a = partie.carte;
    if (a.sonne || a.corrections.length || !complet(a)) return;
    const n = Math.ceil(partie.pas / 16);
    if (n >= a.drop) return;
    a.drop = musique.dropBar = n;
    musique.buildBar = null;
    const reste = partie.debut + n * 16 * (15 / partie.bpm) - audio.currentTime;
    if (reste > 0.5) musique.riser(audio.currentTime, reste);
  }
  // Au drop : ce qui manque se règle tout seul, en jaune, avec la phrase à retenir.
  function reveler() {
    const a = partie.carte,
      oublis = aTrouver(a).filter((k) => !a.etats[k] || a.etats[k] === 'faux');
    a.revele = true;
    a.corrections = [];
    eteindre();
    for (const k in a.etats) if (a.etats[k] === 'faux' && niveau !== corps) etat(k, 'montre');
    for (const k of oublis) etat(k, 'montre');
    const rate = a.fautes || oublis.length;
    $('table').classList.add('fini');
    tracer(a.effets);
    if (!calme) {
      $('table').classList.remove('drop');
      void $('table').offsetWidth;
      $('table').classList.add('drop');
    }
    // Trois mesures pour lire une correction, deux quand tout est bon.
    partie.change = a.drop + (rate || a.essai ? 3 : 2);
    const { classe } = a.x;
    if (!rate) {
      partie.serie++;
      partie.points +=
        (a.aidee ? 50 : 100) * aTrouver(a).length +
        Math.round(Math.max(0, mesuresAvantDrop - (a.sonne - a.debut) / (temps() * 4))) * 25 +
        Math.min(10, partie.serie) * 10;
      if (partie.serie % 5 === 0) feliciter(`Série de ${partie.serie}`);
    } else partie.serie = 0;
    // Réglée avec l’aide ou ratée, la classe revient bientôt, avec un autre médicament.
    if (rate || a.aidee) partie.file.splice(Math.min(partie.file.length, 3), 0, a.x);
    else partie.sues.add(classe);
    if (rate && !a.essai) {
      partie.ratees.add(classe);
      sauve.su[classe] = 0;
    } else if (!rate && !a.aidee && !partie.ratees.has(classe)) sauve.su[classe] = 1;
    compterErreur(sauve, classe, !rate, a.aidee);
    garder();
    // Sur le corps, les noms des effets oubliés passent avant la phrase à retenir.
    const liste = niveau === corps ? oublis.map((k) => a.effets[k].toLowerCase()).join(', ') : '';
    dire(
      liste
        ? `✗ Oublié : ${liste}. ${a.nom}${liste.length > 50 ? '' : `, ${a.x.est}`}.`
        : `${rate ? '✗' : '✓'} ${presenter(a.nom, a.x)}`,
      rate ? 'non' : 'oui',
    );
    mesurer();
  }
  // « Surdité, goutte »
  const effetsDe = (x) =>
    Object.values(x.effets)
      .map((e, i) => (i ? e.toLowerCase() : e))
      .join(', ');
  // « Ramipril, un IEC. Moins d’aldostérone, donc plus de potassium. »
  const presenter = (nom, x) => `${nom}, ${x.est}. ${x.retenir}`;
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
      suite = `${ratees.length > 1 ? 'Celles-ci ne sont pas encore sues : règle-les' : 'Celle-ci n’est pas encore sue : règle-la'} du premier coup au prochain passage.${ralentir(sauve, niveau.tempos, ratees.length, n)}`;
    else if (sauve.tempo < niveau.tempos.length - 1) {
      sauve.tempo++;
      suite = `Le tempo passe de ${partie.bpm} à ${niveau.tempos[sauve.tempo]}.`;
    } else suite = 'C’est le tempo maximal : ce niveau est terminé.';
    garder();
    musique.releasePad();
    if (!ratees.length) musique.jingle('promote', sauve.tempo);
    $('titre').textContent = ratees.length
      ? `${n - ratees.length} classes sur ${n} du premier coup`
      : 'Mixage parfait';
    $('texte').textContent =
      `${partie.points.toLocaleString('fr-FR')} points${record ? ', ton record' : ''}. ${suite}`;
    $('revoir').innerHTML = ratees
      .map(
        (x) =>
          `<li><b>✗ ${x.nom}</b> : ${niveau === corps ? `${effetsDe(x)}. ` : ''}${x.retenir}</li>`,
      )
      .join('');
    const signe = (x) =>
      partie.ratees.has(x.classe)
        ? `<span class="rate">✗ ${x.nom}</span>`
        : `<span class="su">✓ ${x.nom}</span>`;
    $('carnet').className = niveau === corps ? '' : 'mesures';
    $('carnet').innerHTML =
      niveau === corps
        ? cartes.map((x) => `<tr><th>${signe(x)}</th><td>${effetsDe(x)}</td></tr>`).join('')
        : `<thead><tr><th></th>${Object.values(mesures)
            .map((m) => `<th aria-label="${m.nom}">${m.symbole}</th>`)
            .join('')}</tr></thead>` +
          cartes
            .map(
              (x) =>
                `<tr><th>${signe(x)}</th>${Object.keys(mesures)
                  .map((k) => `<td>${{ 1: '↑', '-1': '↓' }[x.effets[k]] ?? ''}</td>`)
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
    const a = partie.carte;
    if (!a) return;
    if (a.sonne) {
      if (!a.revele && t >= a.sonne) reveler();
    } else {
      // Le curseur poussé à tort revient seul à sa vraie place.
      while (a.corrections[0]?.quand <= t) {
        etat(a.corrections.shift().k, 'montre');
        verifier();
      }
      if ((a.essai || a.perdue) && !a.guide && t >= a.secours) {
        a.guide = aTrouver(a).find((k) => !a.etats[k]);
        if (a.guide) {
          a.aidee = true;
          allumer(a.guide, a.effets[a.guide]);
        }
      }
    }
    const fin = partie.debut + a.drop * 16 * pas;
    $('distance').value = a.sonne ? 0 : Math.max(0, Math.min(1, (fin - t) / (fin - a.debut)));
  }
  setInterval(horloge, 25);

  // ---------- Table ----------
  $('pistes').innerHTML = Object.entries(mesures)
    .map(
      ([k, { nom, symbole, mots = ['monte', 'baisse'] }], i) =>
        `<div class="piste" data-k="${k}" role="group" aria-label="${nom}"><span class="symbole" aria-hidden="true">${symbole}</span><div class="rail"><i class="niveau"></i><i class="fente"></i><i class="plein"></i><button class="cote haut" type="button" data-sens="1" aria-label="${nom} : ${mots[0]}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 15 7-7 7 7"/></svg></button><button class="cote bas" type="button" data-sens="-1" aria-label="${nom} : ${mots[1]}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 9 7 7 7-7"/></svg></button><i class="poignee"></i></div><b${nom.length > 10 ? ` class="long${nom.length > 12 ? ' tres' : ''}"` : ''}>${nom}</b><small class="etat"></small><kbd>${i + 1}</kbd></div>`,
    )
    .join('');
  // Corps : des traits épais, tracés une fois en couleur puis une fois en sombre, un peu plus fins.
  const membres = [
    ['M150 186v66', 92],
    ['M112 176 74 214 54 268', 34],
    ['M188 176 226 214 246 268', 34],
    ['M126 268 120 366 108 384', 42],
    ['M174 268 180 366 192 384', 42],
  ];
  const traits = (classe, plus) =>
    membres
      .map(([d, large]) => `<path class="${classe}" d="${d}" stroke-width="${large + plus}"/>`)
      .join('') +
    `<path class="${classe}" d="M150 82h.01" stroke-width="${136 + plus}"/><path class="${classe}" d="M80 88h.01M220 88h.01" stroke-width="${24 + plus}"/>`;
  $('corps').innerHTML =
    `<g aria-hidden="true">${traits('bord', 5)}${traits('chair', 0)}<path class="visage" d="M122 78v8m46-8v8"/></g><g id="legendes" aria-hidden="true"></g>` +
    Object.entries(zones)
      .map(
        ([k, { nom, x, y, trace }]) =>
          `<g class="zone" data-k="${k}" role="button" tabindex="0" aria-label="${nom}" transform="translate(${x} ${y})"><circle class="rond" r="17.5"/><path d="${trace}" transform="translate(-12 -12)"/><text y="7.5"></text></g>`,
      )
      .join('');
  function vider() {
    $('table').classList.remove('fini', 'drop');
    for (const e of $('table').querySelectorAll('[data-k]')) {
      e.classList.remove('juste', 'faux', 'montre', 'prise');
      e.style.removeProperty('--p');
      if (e.matches('.piste')) e.querySelector('.etat').textContent = '';
    }
    $('legendes').innerHTML = '';
    eteindre();
    voyants();
  }
  function eteindre() {
    for (const e of $('table').querySelectorAll('.guide')) e.classList.remove('guide');
  }
  function allumer(k, sens) {
    (niveau === corps
      ? element(k)
      : element(k).querySelector(`[data-sens="${sens}"]`)
    ).classList.add('guide');
  }
  // Pose l’état d’une piste ou d’une zone : juste en vert ✓, faux en rouge ✗, montré par le jeu en jaune.
  function etat(k, genre, sens) {
    const a = partie.carte,
      e = element(k),
      voulu = a.effets[k];
    a.etats[k] = genre;
    e.classList.remove('juste', 'faux', 'montre', 'prise');
    e.classList.add(genre);
    const signe = { juste: '✓', faux: '✗', montre: '' }[genre];
    if (niveau === corps) {
      e.querySelector('text').textContent = signe || '•';
      if (genre !== 'faux') legender(k, genre, voulu);
    } else {
      const s = genre === 'faux' ? sens : (voulu ?? 0),
        { mots = ['monte', 'baisse'] } = mesures[k];
      e.style.setProperty('--p', s);
      e.querySelector('.etat').textContent =
        `${signe} ${s > 0 ? mots[0] : s < 0 ? mots[1] : 'stable'}`.trim();
    }
    if (genre !== 'faux')
      tracer(
        Object.fromEntries(
          aTrouver(a)
            .filter((q) => a.etats[q] && a.etats[q] !== 'faux')
            .map((q) => [q, a.effets[q]]),
        ),
      );
    voyants();
  }
  function voyants() {
    const a = partie?.carte,
      liste = a ? aTrouver(a).map((k) => (a.etats[k] === 'faux' ? '' : (a.etats[k] ?? ''))) : [];
    // Les voyants s’allument de gauche à droite, sans dire quel réglage manque.
    liste.sort((x, y) => (y > '') - (x > ''));
    $('voyants').innerHTML = liste.map((g) => `<i class="${g}"></i>`).join('');
    $('voyants').setAttribute(
      'aria-label',
      `${liste.filter(Boolean).length} trouvé sur ${liste.length}`,
    );
  }
  // Effet possible mais pas à trouver : le curseur ou la zone revient, sans couleur.
  function hesiter(k) {
    const e = element(k);
    e.classList.remove('prise');
    e.style.removeProperty('--p');
    if (!calme)
      e.animate([{ opacity: 1 }, { opacity: 0.35 }, { opacity: 1 }], {
        duration: 320,
        iterations: 1,
      });
  }
  function ouvrirPiste(k, sens) {
    const t = audio.currentTime;
    if (niveau !== corps) return filtrer(mesures[k].voie, sens > 0 ? 'monte' : 'baisse', t);
    // Sur le corps, chaque effet trouvé ouvre les pistes suivantes, dans le même ordre.
    const a = partie.carte,
      trouves = aTrouver(a).filter((q) => a.etats[q] === 'juste').length;
    ['drums', 'bass', 'pad', 'lead']
      .slice(0, Math.ceil((4 * trouves) / aTrouver(a).length))
      .forEach((voie) => filtrer(voie, 'monte', t));
  }
  function legender(k, genre, texte) {
    const { x, y, cote, ligne } = zones[k],
      bout = 150 + cote * 142;
    $('legendes').insertAdjacentHTML(
      'beforeend',
      `<g class="legende ${genre}"><path d="M${x + cote * 18} ${y}L${bout} ${ligne}h${cote * 8}"/><text x="${bout + cote * 14}" y="${ligne + 6}" text-anchor="${cote > 0 ? 'start' : 'end'}">${texte}</text></g>`,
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

  // ---------- Dessin : la scène, puis un moniteur dont le tracé suit les réglages ----------
  const toile = $('toile'),
    c = toile.getContext('2d'),
    f = $('formule').getContext('2d');
  const teinte = theme.hue,
    accent = `hsl(${teinte} 83% 77%)`,
    blanc = '#f2f5fb';
  let L = 0,
    H = 0,
    fond = null,
    moniteur = null,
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
    fond = peindreDecor(L, H, d, teinte, enceintes);
    // Le tracé passe entre l’emblème et les compteurs.
    const table = $('table').getBoundingClientRect(),
      emblem = $('scene').querySelector('.badge').getBoundingClientRect(),
      m = $('mesures').getBoundingClientRect(),
      x0 = emblem.width ? emblem.right - r.left + 12 : 10,
      x1 = m.width ? m.left - r.left - 12 : L - 10,
      n = Math.max(0, Math.floor((x1 - x0) / 1.5));
    moniteur = {
      x: x0,
      l: x1 - x0,
      h: table.top - r.top,
      points: new Float32Array(n),
      tete: 0,
      t: 0,
    };
    // Noms des effets autour du corps quand la place le permet.
    const e = $('corps').getBoundingClientRect(),
      large = e.width > 380 && e.width > e.height * 1.1,
      echelle = Math.min(e.width / 640, e.height / 420);
    $('corps').setAttribute('viewBox', large ? '-170 0 640 420' : '0 0 300 420');
    $('corps').style.setProperty('--lettres', `${Math.max(18, 13 / echelle)}px`);
    $('legendes').style.display = large ? '' : 'none';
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
  // Un mur d’enceintes, plus haut sur les bords.
  function enceintes(p, u, rail) {
    const l = 34 * u;
    p.fillStyle = `hsl(${teinte} 37% 14%)`;
    p.strokeStyle = `hsl(${teinte} 46% 32%)`;
    for (let x = 3 * u, i = 0; x < L; x += l + 4 * u, i++) {
      const bord = Math.abs(x + l / 2 - L / 2) / (L / 2),
        etages = 1 + Math.round(bord * 2);
      for (let k = 0; k < etages; k++) {
        const y = rail - (k + 1) * 42 * u;
        p.beginPath();
        p.roundRect(x, y, l, 40 * u, 3 * u);
        p.fill();
        p.stroke();
        for (const [cy, rayon] of [
          [12, 5],
          [27, 9],
        ]) {
          p.beginPath();
          p.arc(x + l / 2, y + cy * u, rayon * u, 0, 7);
          p.stroke();
        }
      }
    }
  }
  // Ce que le tracé montre. En cardiologie : pouls lent ou rapide ; onde T ample si le potassium monte, plate s’il baisse ;
  // QT court si le calcium monte, long s’il baisse ; torsades de pointes avec le sotalol.
  const trace = {
    rythme: 1,
    t: 0.26,
    large: 0.05,
    qt: 0.72,
    torsade: 0,
    calme: 0,
    sucre: 0,
    sommeil: 0,
  };
  function tracer(effets) {
    const { k = 0, ca = 0, pouls = 0, gly = 0, vig = 0, coeur } = effets,
      a = partie?.carte;
    Object.assign(trace, {
      // Seul le niveau du corps apaise le tracé ; au bilan, il suit les mesures.
      calme: a && niveau === corps ? Object.keys(effets).length / aTrouver(a).length : 0,
      rythme: [0.5, 1, 2][pouls + 1],
      t: [0.05, 0.26, 0.8][k + 1],
      large: k > 0 ? 0.032 : 0.05,
      qt: [0.82, 0.72, 0.64][ca + 1],
      torsade: coeur ? 1 : 0,
      sucre: gly,
      sommeil: vig < 0,
    });
  }
  function onde(battue) {
    if (trace.torsade) {
      const q = battue / 2;
      return Math.sin(q * 21) * (0.2 + 0.75 * Math.abs(Math.sin(q * 2.1)));
    }
    const p = ((battue / 2) * trace.rythme + 0.5) % 1,
      // Les ondes gardent leur largeur en secondes quand le cœur ralentit.
      e = Math.max(0.5, Math.min(1, trace.rythme)),
      bosse = (centre, large, haut) =>
        haut * Math.exp(-(((p - 0.5 - (centre - 0.5) * e) / (large * e)) ** 2));
    return (
      bosse(0.3, 0.035, 0.16) +
      bosse(0.462, 0.012, -0.16) +
      bosse(0.5, 0.016, 1) +
      bosse(0.54, 0.014, -0.3) +
      bosse(trace.qt, trace.large, trace.t)
    );
  }
  // En rhumatologie : l’influx de la douleur, des salves qui s’apaisent à chaque effet trouvé.
  function influx(battue) {
    const p = battue % 1;
    let y = 0;
    for (let i = 0; i < 5; i++) {
      const d = (p - 0.12 - i * 0.11) / 0.018;
      y += Math.exp(-(d * d)) - 0.32 * Math.exp(-((d - 1.9) ** 2));
    }
    return 0.12 + y * (0.88 - 0.72 * trace.calme);
  }
  // En endocrinologie : la glycémie et ses pics après les repas, plus haute ou plus basse selon le médicament.
  function glycemie(battue) {
    const p = (battue / 6) % 1,
      bosse = (centre, large) => Math.exp(-(((p - centre) / large) ** 2)),
      repas = bosse(0.2, 0.07) + 0.75 * bosse(0.36, 0.1) + 0.9 * bosse(0.74, 0.08);
    return (
      0.12 + 0.24 * trace.sucre + repas * (0.42 + 0.16 * trace.sucre) * (1 - 0.6 * trace.calme)
    );
  }
  // En psychiatrie et neurologie : l’électro-encéphalogramme. Serré quand la vigilance est bonne, lent et ample
  // quand elle baisse ; au niveau du corps, des pointes-ondes qui s’apaisent à chaque effet trouvé.
  function encephalogramme(battue) {
    const vague = (f, d = 0) => Math.sin(battue * f + d),
      eveil = (0.11 * vague(23) + 0.07 * vague(37, 1)) * (0.75 + 0.25 * vague(1.3)),
      sommeil = 0.32 * vague(2.9) + 0.1 * vague(5.3, 2) + 0.04 * vague(29);
    if (niveau !== corps) return 0.45 + (trace.sommeil ? sommeil : eveil);
    const p = (battue * 1.5) % 1,
      bosse = (centre, large) => Math.exp(-(((p - centre) / large) ** 2)),
      crise = 0.85 * bosse(0.22, 0.045) - 0.3 * bosse(0.34, 0.05) + 0.4 * bosse(0.65, 0.13);
    return 0.35 + eveil * trace.calme + crise * (partie?.carte ? 1 - trace.calme : 0.4);
  }
  const signalDe = { rhumato: influx, endo: glycemie, psy: encephalogramme }[matiere] ?? onde,
    // « cardiaque » : au bilan, le tracé suit le pouls, quelle que soit la matière.
    signal = (battue) => (cardiaque && niveau !== corps ? onde : signalDe)(battue);
  function ecg(t) {
    const { x, l, h, points } = moniteur,
      n = points.length;
    if (n < 30) return;
    const vitesse = 150 / 1.5; // points par seconde
    if (calme || !partie) {
      // Sans mouvement : un tracé entier, refait à chaque réglage.
      for (let i = 0; i < n; i++) points[i] = signal(((i / vitesse) * 120) / 60);
      moniteur.tete = n;
    } else {
      if (!moniteur.t || t - moniteur.t > 0.5 || t < moniteur.t) moniteur.t = t;
      const nouveaux = Math.floor((t - moniteur.t) * vitesse);
      for (let i = 1; i <= nouveaux; i++) {
        moniteur.tete = (moniteur.tete + 1) % n;
        points[moniteur.tete] = signal(
          Math.max(0, moniteur.t + i / vitesse - partie.debut) / temps(),
        );
      }
      moniteur.t += nouveaux / vitesse;
    }
    const milieu = h * 0.66,
      haut = h * 0.46;
    c.beginPath();
    let leve = true;
    for (let i = 0; i < n; i++) {
      // Un blanc devant la tête du tracé, comme sur un vrai moniteur.
      if (i > moniteur.tete && i < moniteur.tete + 14) {
        leve = true;
        continue;
      }
      const px = x + (i / n) * l,
        py = milieu - haut * points[i];
      if (leve) c.moveTo(px, py);
      else c.lineTo(px, py);
      leve = false;
    }
    c.lineJoin = 'round';
    c.strokeStyle = `hsl(${teinte} 83% 77% / .2)`;
    c.lineWidth = 6;
    c.stroke();
    c.strokeStyle = accent;
    c.lineWidth = 1.8;
    c.stroke();
    if (!calme && partie && moniteur.tete < n) {
      c.beginPath();
      c.arc(x + (moniteur.tete / n) * l, milieu - haut * points[moniteur.tete], 3, 0, 7);
      c.fillStyle = '#fff';
      c.fill();
    }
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
      // Faisceaux de lumière depuis l’horizon.
      c.save();
      c.globalCompositeOperation = 'lighter';
      c.fillStyle = `hsl(${teinte} 83% 70% / ${0.17 * drop})`;
      for (let i = 0; i < 7; i++) {
        const pied = (L * (i + 0.5)) / 7,
          ecart = Math.sin(i * 2.1 + (t - dernier) * 2.4) * L * 0.12;
        c.beginPath();
        c.moveTo(pied - 5, H * 0.8);
        c.lineTo(pied + ecart - L * 0.05, 0);
        c.lineTo(pied + ecart + L * 0.05, 0);
        c.lineTo(pied + 5, H * 0.8);
        c.fill();
      }
      c.restore();
    }
    ecg(t);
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
    if (niveau !== corps)
      for (const k in mesures) {
        // Niveau de la piste : monte d’un coup, redescend doucement.
        const v = voies[mesures[k].voie];
        v.vu.getFloatTimeDomainData(v.onde);
        const crete = v.onde.reduce((m, y) => Math.max(m, Math.abs(y)), 0);
        v.niveau = Math.max(Math.min(1, crete * 3.2), v.niveau * 0.9);
        element(k).style.setProperty('--v', v.niveau.toFixed(2));
      }
  }
  new ResizeObserver(taille).observe($('scene'));
  // L’image n’est redessinée en continu que pendant la partie.
  (function image() {
    requestAnimationFrame(image);
    if (partie && !partie.finie && !enPause) dessiner();
  })();

  // ---------- Commandes ----------
  // Un curseur se pousse au doigt, ou d’un appui au-dessus ou au-dessous de la poignée.
  let prise = null;
  $('pistes').addEventListener('pointerdown', (e) => {
    const rail = e.target.closest('.rail');
    if (!rail) return;
    e.preventDefault();
    const piste = rail.closest('.piste'),
      r = rail.getBoundingClientRect(),
      ecart = r.top + r.height / 2 - e.clientY;
    choisirPiste(null);
    if (Math.abs(ecart) > 20) return repondre(piste.dataset.k, Math.sign(ecart));
    if (!partie?.carte || partie.carte.etats[piste.dataset.k] || partie.carte.sonne) return;
    prise = { piste, y: e.clientY, h: r.height * 0.36 };
    piste.classList.add('prise');
    rail.setPointerCapture(e.pointerId);
  });
  $('pistes').addEventListener('pointermove', (e) => {
    if (!prise) return;
    const p = Math.max(-1, Math.min(1, (prise.y - e.clientY) / prise.h));
    prise.piste.style.setProperty('--p', p);
    if (Math.abs(p) < 0.45) return;
    const { k } = prise.piste.dataset;
    lacher();
    repondre(k, Math.sign(p));
  });
  function lacher() {
    if (!prise) return;
    prise.piste.classList.remove('prise');
    if (!partie?.carte?.etats[prise.piste.dataset.k]) prise.piste.style.removeProperty('--p');
    prise = null;
  }
  for (const nom of ['pointerup', 'pointercancel']) $('pistes').addEventListener(nom, lacher);
  $('pistes').addEventListener('click', (e) => {
    const b = e.target.closest('.cote');
    if (b && e.detail === 0) repondre(b.closest('.piste').dataset.k, +b.dataset.sens);
  });
  $('corps').addEventListener('pointerdown', (e) => {
    // La zone la plus proche du doigt, même s’il tombe un peu à côté.
    const [d, z] = [...$('corps').querySelectorAll('.zone')]
      .map((z) => {
        const r = z.querySelector('.rond').getBoundingClientRect();
        return [Math.hypot(r.x + r.width / 2 - e.clientX, r.y + r.height / 2 - e.clientY), z];
      })
      .sort((a, b) => a[0] - b[0])[0];
    if (d > 28) return;
    e.preventDefault();
    repondre(z.dataset.k);
  });
  $('corps').addEventListener('keydown', (e) => {
    const z = e.target.closest('.zone');
    if (!z || e.repeat || (e.key !== 'Enter' && e.key !== ' ')) return;
    e.preventDefault();
    repondre(z.dataset.k);
  });
  // Au clavier : 1 à 4 choisissent la piste, puis ↑ ou ↓ la règle.
  let choisie = null;
  function choisirPiste(k) {
    choisie = k;
    for (const e of $('pistes').children) e.classList.toggle('choisie', e.dataset.k === k);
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
    lacher();
    montrerPause(oui);
    holdClock(audio, oui);
  }
  $('pause').onclick = () => pauser(!enPause);
  // Le drapeau et sa fiche sont communs à tous les jeux (src/retours.js).
  createFeedback({
    place: document.querySelector('.controls'),
    pause: pauser,
    card: () => partie?.carte && titreDe(partie.carte.nom, partie.carte.x),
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
    if (enPause || niveau === corps) return;
    const cles = Object.keys(mesures),
      // La position de la touche compte autant que son caractère (AZERTY sans Maj).
      n = /^[1-4]$/.test(e.key) ? e.key : /^(?:Digit|Numpad)([1-4])$/.exec(e.code)?.[1],
      sens = { ArrowUp: 1, ArrowDown: -1 }[e.key],
      cran = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
    if (!n && !sens && !cran) return;
    e.preventDefault();
    if (n) choisirPiste(cles[n - 1]);
    else if (cran) choisirPiste(cles[(cles.indexOf(choisie) + cran + 4) % 4] ?? cles[0]);
    else if (choisie) repondre(choisie, sens);
  });
  function choisir(n) {
    niveau = n;
    sauve = lire(n);
    $('pistes').toggleAttribute('hidden', n === corps);
    $('corps').toggleAttribute('hidden', n !== corps);
    $('scene').classList.toggle('au-corps', n === corps);
    $('type').textContent = n.quoi;
  }
  function accueillir() {
    const n = sues(niveau, sauve),
      total = niveau.cartes.length;
    $('distance').value = 1;
    choisirPiste(null);
    $('dci').textContent = 'La table de mixage';
    $('noms').innerHTML = $('mention').textContent = '';
    tracer({});
    vider();
    ajusterBoite($('dci'), $('noms'));
    dire(
      niveau === corps
        ? `${['Dix', 'Onze', 'Douze', 'Treize', 'Quatorze', 'Quinze'][Object.keys(zones).length - 10]} zones, toujours les mêmes.`
        : 'Quatre curseurs, toujours les mêmes.',
    );
    mesurer();
    $('famille').textContent = titre ?? theme.label;
    $('nomNiveau').textContent = `La table de mixage · ${niveau.nom}`;
    $('niveaux').innerHTML = niveaux
      .map(
        (v, i) =>
          `<button type="button" data-n="${i}" aria-pressed="${v === niveau}">${v.nom}<small>${sues(v, lire(v))} / ${v.cartes.length} sues</small></button>`,
      )
      .join('');
    $('niveaux').hidden = niveaux.length < 2;
    $('reprise').textContent = sauve.aide
      ? niveau.depart
      : n === total
        ? `Tout est su sans aide. Tempo actuel : ${niveau.tempos[sauve.tempo]} bpm.`
        : `Tu règles déjà ${n} classe${n > 1 ? 's' : ''} sur ${total} du premier coup.`;
    $('sans').hidden = !sauve.aide;
    taille();
  }
  choisir(niveaux[0]);
  accueillir();
}
