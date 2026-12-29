'use strict';

{
  const $ = (id) => document.getElementById(id);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Contenu : une famille de médicaments par fichier (contenu/tri-….js) ----------
  // Couleur, pictogramme et motifs d’arpège viennent de la matière du jeu principal (data/themes.js).
  const contenu = choisirFamille(),
    { classes, niveaux } = contenu,
    theme = themes[contenu.matiere];
  const enfants = (k) => Object.keys(classes).filter((x) => classes[x].parent === k);
  const chemin = (k) => (k ? [...chemin(classes[k].parent), k] : []);
  // Chaque classe est une note : le clic suivant monte dans l’accord.
  for (const k in classes) {
    const { parent } = classes[k];
    if (parent) classes[k].degre = classes[parent].degre + 2 * (enfants(parent).indexOf(k) + 1);
  }

  for (const n of niveaux)
    n.gelules = n.gelules.map(([reponses, texte, retenir, aide, dessin, court]) => {
      const [debut, fin = ''] = (court || texte).split('|'),
        [classe, ...aussi] = reponses.split('|');
      return {
        id: texte.replace('|', ''),
        nom: debut + fin,
        classe,
        // « a|b » : deux classes justes. On corrige avec la première.
        voies: [classe, ...aussi].map(chemin),
        debut,
        fin,
        retenir,
        aide: Boolean(aide),
        dessin: schemas[dessin],
        phrase: Boolean(dessin), // sinon, un nom de médicament
      };
    });

  // ---------- Progression par niveau : « su » vaut 1 quand la gélule a été rangée du premier coup, sans aide ----------
  const lire = (n) => {
    const vide = { su: {}, aide: true, tempo: 0, record: 0 };
    const range = (cle) => JSON.parse(localStorage.getItem(cle));
    try {
      // Un niveau tiré d’un ancien garde ce qui y était su.
      return { ...vide, ...(range(n.cle) ?? { su: range(n.reprend)?.su ?? {} }) };
    } catch {
      return vide;
    }
  };
  let niveau, sauve;
  function choisir(n) {
    niveau = n;
    sauve = lire(n);
  }
  choisir(niveaux[0]);
  const sues = (n, s) => n.gelules.filter((g) => s.su[g.id]).length;
  function garder() {
    try {
      localStorage.setItem(niveau.cle, JSON.stringify(sauve));
    } catch {}
    noterBilan(
      nomDuBilan('le-tri'),
      niveaux.map((n) => [n.nom, sues(n, lire(n)), n.gelules.length]),
    );
  }

  // ---------- Musique ----------
  niveaux.forEach((n, i) => (n.morceau = contenu.morceaux[i]));

  const volume = 0.5;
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
  }
  function energie(t) {
    if (t < partie.coupee) return 0;
    // La série ajoute les couches.
    return [2, 5, 9].filter((s) => partie.serie >= s).length + 1;
  }
  function jouerPas(pas, t) {
    const e = musique.pulse(
      pas,
      15 / partie.bpm,
      energie(t),
      theme,
      niveau.morceau,
      partie.serie >= 9 ? 4 : 1,
      t,
    );
    if (e.drop) partie.drops.push(t);
  }
  // La note de la classe part sur la prochaine double croche.
  function noteDe(k) {
    const pas = 15 / partie.bpm,
      t = audio.currentTime + 0.01,
      quand = partie.debut + Math.ceil((t - partie.debut) / pas) * pas,
      midi = scaleNote(niveau.morceau, classes[k].degre) + 24;
    musique.synth('bell', midi, quand, pas * 3, 0.13, 'fx', 5000, true);
    musique.synth('triangle', midi - 12, quand, pas * 2, 0.1, 'fx');
  }
  function sonFaux() {
    const t = audio.currentTime;
    musique.sfx('wrong');
    musique.dropBar = musique.buildBar = null;
    musique.tier = 0;
    voileSon.frequency.cancelScheduledValues(t);
    voileSon.frequency.setValueAtTime(500, t);
    voileSon.frequency.exponentialRampToValueAtTime(18000, t + 240 / partie.bpm);
  }

  // ---------- Partie ----------
  let partie = null,
    enPause = false,
    finA = 0;
  const temps = () => 60 / partie.bpm;
  // Ordre au hasard, sans deux gélules de suite de la même classe tant que c’est possible.
  function melanger(gelules) {
    const reste = gelules
      .map((g) => [Math.random(), g])
      .sort((a, b) => a[0] - b[0])
      .map((x) => x[1]);
    const file = [];
    while (reste.length) {
      const avant = file.at(-1)?.classe,
        n = (k) => reste.filter((g) => g.classe === k).length,
        libres = reste.filter((g) => g.classe !== avant),
        // Une classe trop nombreuse passe en premier, sinon elle finirait en série.
        presse = libres.find((g) => n(g.classe) * 2 > reste.length);
      const g = presse ?? libres[0] ?? reste[0];
      reste.splice(reste.indexOf(g), 1);
      file.push(g);
    }
    // Une gélule sans aide se devine à sa terminaison : une autre de sa classe passe avant elle.
    if (sauve.aide)
      file.forEach((g, i) => {
        if (g.aide || file.slice(0, i).some((x) => x.classe === g.classe)) return;
        const j = file.findIndex((x) => x.classe === g.classe && x.aide);
        [file[i], file[j]] = [file[j], g];
      });
    return file;
  }
  // Prochain temps de la musique, au moins « delai » secondes plus tard.
  const surLeTemps = (delai) => {
    const t = audio.currentTime + delai;
    return partie.debut + Math.ceil((t - partie.debut) / temps()) * temps();
  };
  async function lancer() {
    ouvrirSon();
    await holdClock(audio, false);
    partie = {
      bpm: niveau.tempos[sauve.tempo],
      chute: niveau.chutes[sauve.tempo],
      debut: audio.currentTime + 0.12,
      pas: 0,
      file: melanger(niveau.gelules),
      rangees: [], // de mémoire, sans aide
      vues: new Set(),
      ratees: new Set(),
      correction: null,
      envols: [],
      drops: [],
      coupee: 0,
      choc: -9,
      serie: 0,
      points: 0,
      finie: false,
      active: { attend: true },
      retour: Infinity, // moment où les familles reviennent, après une bonne réponse
    };
    musique.resetArrangement();
    $('accueil').hidden = $('bilan').hidden = true;
    $('pause').disabled = false;
    partie.reprise = surLeTemps(1.6);
    garnir();
    taille();
    annoncer(
      sauve.aide
        ? 'Si tu hésites, le bon bouton s’allume.'
        : 'La famille, puis la classe, de mémoire.',
    );
    mesurer();
  }
  // La gélule suivante apparaît tout de suite, puis elle tombe sur le temps.
  function suivante(attente = 0.18) {
    partie.correction = null;
    const g = partie.file.shift();
    if (!g) {
      partie.active = null;
      finir();
      return;
    }
    const t = audio.currentTime,
      // Première rencontre : le bon bouton s’allume si la réponse tarde.
      essai =
        g.aide &&
        !partie.vues.has(g.id) &&
        (sauve.aide === 'toutes' || (sauve.aide && !sauve.su[g.id])),
      // Deux erreurs de suite : l’aide revient, plus tôt.
      aRevoir = perdue(sauve, g.id);
    partie.vues.add(g.id);
    partie.active = {
      g,
      chemin: chemin(g.classe),
      etage: 0,
      essai,
      perdue: aRevoir,
      aidee: false,
      allume: false,
      secours: aRevoir ? 1 : 3, // cran où le bouton s’allume
      appel: t,
      libre: t + attente,
      t0: surLeTemps(0.22),
    };
  }
  // Garnit l’armoire avec les classes de l’étage : nom, puis une pastille par gélule à savoir. Une classe sans
  // gélule dans ce niveau n’est pas proposée : elle serait toujours fausse.
  let offertes = [];
  function garnir(parent) {
    const armoire = $('armoire'),
      clavier = armoire.contains(document.activeElement),
      faites = partie?.rangees ?? [],
      ouvertes = chemin(parent);
    offertes = enfants(parent).filter((k) =>
      niveau.gelules.some((g) => g.voies.some((voie) => voie.includes(k))),
    );
    if (partie) partie.retour = Infinity;
    armoire.dataset.n = offertes.length;
    // Un mot de plus de 14 lettres ne tient pas dans un quart de largeur : la feuille de style le réduit.
    armoire.classList.toggle(
      'long',
      offertes.some((k) => /[^\s­‑-]{15,}/.test(classes[k].nom)),
    );
    armoire.innerHTML = offertes
      .map((k, i) => {
        const { nom, trace } = classes[k],
          pastilles = niveau.gelules
            .filter((g) => g.voies.some((v) => v.includes(k)))
            .map((g) => faites.includes(g))
            .sort((a, b) => b - a)
            .map((f) => (f ? '<i class="plein"></i>' : '<i></i>'));
        return `<button class="tiroir" type="button" data-k="${k}">${trace ? `<svg viewBox="0 0 32 32" aria-hidden="true"><path d="${trace}"/></svg>` : ''}<span><b>${nom}</b><small class="pastilles">${pastilles.join('')}</small></span><kbd>${i + 1}</kbd></button>`;
      })
      .join('');
    $('fil').innerHTML =
      ouvertes.map((k) => `<span>✓ ${classes[k].dit ?? classes[k].nom}</span>`).join('') +
      `<b>${['Famille', 'Classe', 'Sous-classe'][ouvertes.length]}</b>`;
    if (clavier) armoire.firstElementChild.focus({ preventScroll: true });
  }
  const bouton = (k) => $('armoire').querySelector(`[data-k="${k}"]`);
  function eclairer(k, classe) {
    const b = bouton(k);
    b.classList.remove('guide');
    b.classList.add(classe);
  }
  function feliciter(texte) {
    const b = $('bravo');
    b.textContent = texte;
    b.style.left = `${tube.x}px`;
    b.className = '';
    void b.offsetWidth;
    b.className = 'vu';
  }
  function mesurer() {
    $('mRangees').textContent = `${partie?.rangees.length ?? 0} / ${niveau.gelules.length}`;
    $('mSerie').textContent = partie?.serie ?? 0;
    $('mTempo').textContent = partie?.bpm ?? niveau.tempos[sauve.tempo];
  }
  const annoncer = (texte, genre = '') => {
    $('dit').textContent = lier(texte);
    $('dit').className = genre;
  };
  // « Ramipril : IEC. La terminaison ‑pril suffit. »
  const entier = (k) => classes[k].dit ?? classes[k].titre.join(' ');
  const fiche = (g) => {
    const nom = entier(g.classe);
    // Un sigle garde ses majuscules.
    return `${/^[A-Z][A-Z\d]/.test(nom) ? nom : nom[0].toLowerCase() + nom.slice(1)}. ${g.retenir}.`;
  };
  const place = () => (audio.currentTime - partie.active.t0) / (temps() * niveau.cran); // crans parcourus
  // Un clic par étage : la famille, puis la classe, parfois la sous-classe.
  function ranger(k) {
    if (!partie || partie.finie || enPause || partie.correction || !partie.active?.g) return;
    const a = partie.active,
      { g } = a,
      t = audio.currentTime;
    // Un double appui ne répond ni à l’étage suivant, ni à la gélule suivante.
    if (t < a.libre) return;
    const voie = g.voies.find(
      (v) => v[a.etage] === k && a.chemin.slice(0, a.etage).every((x, i) => x === v[i]),
    );
    if (!voie) return corriger(g, k);
    if (voie !== a.chemin) {
      a.chemin = voie;
      g.classe = voie.at(-1);
    }
    noteDe(k);
    if (++a.etage < a.chemin.length) {
      a.libre = t + 0.2;
      a.secours = Math.max(0, place()) + (a.allume ? 1 : 2);
      a.allume = false;
      garnir(k);
      return;
    }
    const r = bouton(k).getBoundingClientRect(),
      s = $('scene').getBoundingClientRect(),
      ecart = Math.abs((((((t - partie.debut) / temps() + 0.5) % 1) + 1) % 1) - 0.5) * temps(),
      enRythme = ecart < 0.08;
    partie.envols.push({ g, t, y: hauteur(), x: r.left + r.width / 2 - s.left });
    partie.serie++;
    compterErreur(sauve, g.id, true, a.aidee);
    if (a.aidee) {
      // Rangée grâce à l’aide : elle revient bientôt, de mémoire.
      partie.points += 50;
      partie.file.splice(Math.min(partie.file.length, 5), 0, g);
    } else {
      partie.rangees.push(g);
      partie.points += 100 + (enRythme ? 50 : 0) + Math.min(20, partie.serie) * 10;
      if (!partie.ratees.has(g.id)) sauve.su[g.id] = 1;
      // Une gélule qui a deux classes justes a sa pastille dans les deux tiroirs.
      for (const x of offertes)
        if (g.voies.some((v) => v.includes(x)))
          bouton(x).querySelector('i:not(.plein)')?.classList.add('plein');
    }
    garder();
    eclairer(k, 'juste');
    annoncer(`✓ ${g.id} : ${fiche(g)}`, 'oui');
    if (partie.serie % 10 === 0) feliciter(`Série de ${partie.serie}`);
    mesurer();
    // Le bouton juste reste vert un instant, puis les familles reviennent.
    suivante(0.36);
    partie.retour = t + 0.32;
  }
  // Mauvaise classe, ou gélule au fond : on montre la bonne, puis la gélule revient un peu plus tard.
  function corriger(g, k) {
    const t = audio.currentTime,
      { chemin: voie, etage, essai } = partie.active;
    partie.correction = { g, k, y: hauteur(), fin: surLeTemps(2.4) };
    partie.serie = 0;
    partie.coupee = t + temps() * 4;
    partie.choc = t;
    partie.active = null;
    partie.file.splice(Math.min(partie.file.length, 4), 0, g);
    // La première rencontre ne compte pas comme une erreur.
    if (!essai) {
      partie.ratees.add(g.id);
      sauve.su[g.id] = 0;
    }
    compterErreur(sauve, g.id, false);
    garder();
    if (k) eclairer(k, 'faux');
    const justes = g.voies.filter((v) => voie.slice(0, etage).every((x, i) => x === v[i]));
    new Set(justes.map((v) => v[etage])).forEach((x) => eclairer(x, 'juste'));
    sonFaux();
    annoncer(`${k ? '✗' : 'Trop tard.'} ${g.id} : ${fiche(g)}`, 'non');
    mesurer();
  }
  function finir() {
    partie.finie = true;
    sauve.aide = false;
    const n = niveau.gelules.length,
      ratees = niveau.gelules.filter((g) => partie.ratees.has(g.id)),
      record = partie.points > sauve.record;
    sauve.record = Math.max(sauve.record, partie.points);
    let suite;
    if (ratees.length)
      suite = `${ratees.length > 1 ? 'Celles-ci ne sont pas encore sues' : 'Celle-ci n’est pas encore sue'} : range-${ratees.length > 1 ? 'les' : 'la'} du premier coup au prochain passage.${ralentir(sauve, niveau.tempos, ratees.length, n)}`;
    else if (sauve.tempo < niveau.tempos.length - 1) {
      sauve.tempo++;
      suite = `Le tempo passe de ${partie.bpm} à ${niveau.tempos[sauve.tempo]}.`;
    } else suite = 'C’est le tempo maximal : ce niveau est terminé.';
    garder();
    musique.releasePad();
    if (!ratees.length) musique.jingle('promote', sauve.tempo);
    $('titre').textContent = ratees.length
      ? `${n - ratees.length} ${niveau.quoi[1]} sur ${n} du premier coup`
      : 'Su par cœur';
    $('texte').textContent =
      `${partie.points.toLocaleString('fr-FR')} points${record ? ', ton record' : ''}. ${suite}`;
    $('revoir').innerHTML = ratees.map((g) => `<li><b>✗ ${g.id}</b> : ${fiche(g)}</li>`).join('');
    $('carnet').innerHTML = Object.keys(classes)
      .filter((k) => niveau.gelules.some((g) => g.classe === k))
      .map(
        (k) =>
          `<tr><th>${entier(k)}</th><td>` +
          niveau.gelules
            .filter((g) => g.classe === k)
            .map((g) =>
              partie.ratees.has(g.id)
                ? `<span class="rate">✗ ${g.id}</span>`
                : `<span class="su">✓ ${g.id}</span>`,
            )
            .join('') +
          '</td></tr>',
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
    while (partie.debut + partie.pas * pas < t + 0.12) {
      const quand = partie.debut + partie.pas * pas;
      if (quand > t - 0.05) jouerPas(partie.pas, Math.max(t, quand));
      partie.pas++;
    }
    if (partie.correction) {
      if (t >= partie.correction.fin) {
        garnir();
        suivante();
      }
    } else if (partie.active?.attend) {
      if (t >= partie.reprise) suivante();
    } else if (place() >= partie.chute) corriger(partie.active.g);
    else {
      const a = partie.active;
      if (t >= partie.retour) garnir();
      if ((a.essai || a.perdue) && !a.allume && place() >= a.secours) {
        a.allume = a.aidee = true;
        bouton(a.chemin[a.etage]).classList.add('guide');
      }
    }
    $('distance').value =
      partie.active?.g && !partie.finie ? 1 - Math.max(0, place()) / partie.chute : 1;
  }
  setInterval(horloge, 25);

  // ---------- Dessin : une éprouvette graduée où la formule se construit, sur le sol et le ciel de la piste ----------
  const toile = $('toile'),
    c = toile.getContext('2d');
  const teinte = theme.hue;
  const accent = `hsl(${teinte} 83% 77%)`,
    vert = '#8ff0b2',
    rouge = '#ff9b91',
    blanc = '#f2f5fb',
    montre = getComputedStyle(document.documentElement).getPropertyValue('--montre').trim();
  const voile = (a) => `hsl(${teinte} 83% 77% / ${a})`;
  let L = 0,
    H = 0,
    fond = null,
    tube = null;
  const boite = (x, y, l, h, r) => {
    c.beginPath();
    c.roundRect(x - l / 2, y - h / 2, l, h, r);
  };
  // Coupe un texte en lignes qui tiennent dans « large », puis resserre pour les équilibrer.
  function lignes(texte, large) {
    const couper = (l) =>
      texte.split(' ').reduce((sortie, mot) => {
        const essai = sortie.length ? `${sortie.at(-1)} ${mot}` : mot;
        return sortie.length && c.measureText(essai).width <= l
          ? [...sortie.slice(0, -1), essai]
          : [...sortie, mot];
      }, []);
    const n = couper(large).length;
    let l = large;
    while (l > 60 && couper(l - 6).length === n) l -= 6;
    return couper(l);
  }
  function taille() {
    const r = $('scene').getBoundingClientRect(),
      d = Math.min(2, devicePixelRatio || 1);
    L = r.width;
    H = r.height;
    if (!L || !H) return;
    toile.width = Math.round(L * d);
    toile.height = Math.round(H * d);
    c.setTransform(d, 0, 0, d, 0, 0);
    mesurerTube(r);
    fond = peindreDecor(L, H, d, teinte, (p, u, rail) => flacons(p, u, rail, L, teinte));
    if (!partie || partie.finie) dessiner();
  }
  // Chaque gélule du niveau est mesurée une fois : l’éprouvette garde la même largeur toute la partie.
  function mesurerTube(r) {
    const m = $('mesures').getBoundingClientRect(),
      haut = Math.max(8, m.bottom - r.top + 8), // les compteurs sont masqués sur les plus petits écrans
      gauche = m.left - r.left - 10,
      large = L >= 560,
      px = large ? Math.min(30, Math.max(20, H / 11)) : 21,
      noms = niveau.gelules.every((g) => !g.phrase),
      corps = noms ? px : large ? Math.min(20, px) : 17,
      // Entre la pastille du thème et les compteurs quand l’écran est bas et large.
      place = Math.min(L - 40, large ? gauche - 84 : 340, 380);
    police(c, corps);
    let l = 0,
      h = 0;
    tube = { corps, formes: new Map() };
    for (const g of niveau.gelules) {
      const textes = noms ? [g.nom] : lignes(g.nom, place - 52);
      l = Math.max(l, ...textes.map((t) => c.measureText(t).width + (noms ? corps * 2.2 : 52)));
      h = Math.max(h, textes.length * corps * 1.2 + corps * 0.9);
      tube.formes.set(g, textes);
    }
    l = Math.min(place, l);
    const x = large ? Math.min(L / 2, gauche - l / 2 - 14) : L / 2;
    // Sur un écran étroit, la molécule suivante attend au-dessus de l’éprouvette ; sinon, à sa gauche.
    const y0 = large ? 14 : haut + (noms ? 20 : 0);
    Object.assign(tube, {
      l,
      h,
      x,
      large,
      noms,
      haut: y0,
      bas: H - 14,
      attente: large ? x - l / 2 - 30 : 0,
    });
    // Sur un grand écran, la formule a son propre écran à droite ; sinon elle se construit dans l’éprouvette.
    const g = x + l / 2 + 34,
      bas = H * (noms ? 0.88 : 0.8), // la boîte est posée sur le comptoir
      e = { x: (g + L - 14) / 2, y: (haut + bas) / 2, l: L - 14 - g, h: bas - haut };
    tube.ecran = large && e.l >= 190 && e.h >= 120 ? e : null;
    tube.etiquettes = new Map(
      niveau.gelules
        .filter((g) => marques[g.id])
        .map((g) => [
          g,
          tube.ecran
            ? etiquette(g, e.l - 28, Math.min(26, e.l / 9, e.h / 7), 12)
            : etiquette(g, l - 24, 16, 11),
        ]),
    );
  }
  // Noms commerciaux, ligne par ligne.
  function etiquette(g, large, base, mini) {
    const rangs = [[]];
    let reste = large;
    for (let [nom, px, r] of marquesDe(g.id, base, mini)) {
      const largeur = () => {
        police(c, px, 800);
        return c.measureText(nom).width + (r ? px * 0.6 : 0); // place du ®
      };
      // Un nom plus long que la boîte se resserre.
      if (largeur() > large) px *= large / largeur();
      const l = largeur();
      if (l > reste && rangs.at(-1).length) {
        rangs.push([]);
        reste = large;
      }
      rangs.at(-1).push({ nom, px, l, r });
      reste -= l + 10;
    }
    return {
      rangs,
      l: Math.max(...rangs.map((r) => r.reduce((somme, m) => somme + m.l + 10, -10))),
      h: rangs.reduce((somme, r) => somme + r[0].px * 1.2, base * 0.7),
    };
  }
  function ecrireMarques({ rangs, h }, x, y, centre) {
    c.fillStyle = blanc;
    c.textAlign = 'left';
    c.textBaseline = 'alphabetic';
    let bas = y - h / 2 + (h - rangs.reduce((somme, r) => somme + r[0].px * 1.2, 0)) / 2;
    for (const r of rangs) {
      let gauche = centre ? x - r.reduce((somme, m) => somme + m.l + 10, -10) / 2 : x;
      bas += r[0].px * 1.2;
      for (const { nom, px, l, r: signe } of r) {
        police(c, px, 800);
        c.fillText(nom, gauche, bas - r[0].px * 0.24);
        const fin = gauche + c.measureText(nom).width + 1;
        police(c, px * 0.5, 700);
        c.fillText(signe, fin, bas - r[0].px * 0.24 - px * 0.36);
        gauche += l + 10;
      }
    }
  }
  // Boîte du médicament : la formule sur la face, les noms commerciaux sur le bandeau.
  function boiteDe(g) {
    const { x, y, l, h } = tube.ecran,
      gauche = x - l / 2,
      haut = y - h / 2,
      e = tube.etiquettes.get(g);
    c.fillStyle = `hsl(${teinte} 45% 24%)`;
    c.beginPath();
    c.moveTo(gauche + 4, haut);
    c.lineTo(gauche + 13, haut - 8);
    c.lineTo(gauche + l + 9, haut - 8);
    c.lineTo(gauche + l + 9, haut + h - 10);
    c.lineTo(gauche + l, haut + h - 2);
    c.fill();
    c.save();
    boite(x, y, l, h, 7);
    c.fillStyle = '#0b1020';
    c.fill();
    c.clip();
    c.fillStyle = accent;
    c.fillRect(gauche, haut, l, 10);
    c.fillStyle = `hsl(${teinte} 52% 34%)`;
    c.fillRect(gauche, haut + h - e.h, l, e.h);
    c.restore();
    boite(x, y, l, h, 7);
    c.strokeStyle = accent;
    c.lineWidth = 2;
    c.stroke();
    ecrireMarques(e, gauche + 14, haut + h - e.h / 2);
  }
  // Sans écran à droite, les noms commerciaux sont sur une étiquette, en bas de l’éprouvette.
  function etiquetteDe(g) {
    const e = tube.etiquettes.get(g),
      y = tube.bas - e.h / 2 - 8;
    boite(tube.x, y, e.l + 20, e.h, 5);
    c.fillStyle = `hsl(${teinte} 52% 34%)`;
    c.fill();
    c.strokeStyle = accent;
    c.lineWidth = 1.4;
    c.stroke();
    ecrireMarques(e, tube.x, y, true);
  }
  const hauteurA = (b) => {
    const { haut, bas, h } = tube,
      n = partie?.chute ?? 10,
      f = Math.max(0, Math.min(n, b)),
      // Un cran par temps, avec un petit élan : la chute bat la mesure.
      q = Math.floor(f) + (1 - (1 - Math.min(1, (f % 1) * 1.9)) ** 3);
    return haut + h / 2 + 6 + ((bas - haut - h - 12) * Math.min(n, f >= n ? n : q)) / n;
  };
  const hauteur = () => (partie.active?.g ? hauteurA(place()) : tube.haut);
  // Où se dessine la formule ou le schéma : son écran à droite, ou le fond de l’éprouvette, au-dessus des marques.
  function cadre(g) {
    const { x, y, l, h } = tube.ecran ?? {
        x: tube.x,
        y: (tube.haut + tube.bas) / 2,
        l: tube.l,
        h: tube.bas - tube.haut,
      },
      bande = tube.etiquettes.get(g)?.h ?? 0,
      dessus = bande && tube.ecran ? 10 : 0;
    return { x, y: y + (dessus - bande) / 2, l, h: h - bande - dessus };
  }
  // Schéma d’un mécanisme ou pictogramme d’une indication (schemas.js) ; « part » : la cible arrive en second.
  function schema(g, part, { couleur = accent, alpha = 1 } = {}) {
    if (alpha <= 0) return;
    const {
        cadre: [x0, y0, lx, hy],
        trait,
        cible,
        bloque = [],
        mots = [],
        gros,
      } = g.dessin,
      { x, y, l, h } = cadre(g),
      s = Math.min((l - 32) / lx, (h - 32) / hy, 190 / Math.min(lx, hy)),
      vif = couleur === accent ? montre : couleur,
      net = Math.max(2.2, Math.min(3.4, l / 80));
    c.save();
    c.translate(x - (x0 + lx / 2) * s, y - (y0 + hy / 2) * s);
    c.scale(s, s);
    c.lineCap = c.lineJoin = 'round';
    c.strokeStyle = couleur;
    c.lineWidth = net / s;
    c.globalAlpha = alpha * Math.min(1, part * 2);
    const trace = new Path2D();
    for (const [chemin, dx = 0, dy = 0, e = 1] of morceauxDe(trait))
      trace.addPath(new Path2D(chemin), new DOMMatrix([e, 0, 0, e, dx, dy]));
    c.stroke(trace);
    c.globalAlpha = alpha * Math.max(0, part * 2 - 1);
    c.strokeStyle = c.fillStyle = vif;
    if (cible) {
      c.lineWidth = (net * (gros ? 2.6 : bloque.length ? 1.5 : 1)) / s;
      c.stroke(new Path2D(cible));
    }
    // Le quatrième terme d’un mot : son côté, ou son corps dans un petit dessin.
    for (const [a, b, mot, cote = 'center'] of mots) {
      const corps = cote > 0 ? cote : 22 * Math.max(1, 0.75 / s);
      police(c, corps, 750);
      c.textAlign = cote > 0 ? 'center' : cote;
      c.fillText(mot, a, b);
    }
    for (const [a, b, e = 1] of bloque) {
      // Signe d’arrêt : la cible est bloquée. Pas de ✗, réservé aux erreurs.
      c.beginPath();
      c.arc(a, b, 14 * e, 0, 7);
      c.fillStyle = '#131b30';
      c.fill();
      c.lineWidth = 4 * e;
      c.moveTo(a - 9.5 * e, b - 9.5 * e);
      c.lineTo(a + 9.5 * e, b + 9.5 * e);
      c.stroke();
    }
    c.restore();
  }
  // Formule développée ou schéma ; « part » : fraction déjà tracée.
  function formule(g, part, { couleur = accent, alpha = 1 } = {}) {
    if (g.dessin) return schema(g, part, { couleur, alpha });
    const atomes = couleur === accent ? blanc : couleur;
    dessinerFormule(c, g.id, cadre(g), { part, trait: couleur, atomes, alpha });
  }
  function eprouvette(bat, drop) {
    const { x, l, haut, bas, h } = tube,
      g = x - l / 2 - 10,
      d = x + l / 2 + 10,
      n = partie?.chute ?? 10;
    c.fillStyle = 'rgba(9,13,28,.86)';
    c.beginPath();
    c.roundRect(g, haut - 4, d - g, bas - haut + 4, [6, 6, 18, 18]);
    c.fill();
    c.strokeStyle = accent;
    c.lineWidth = 2;
    c.stroke();
    if (bat || drop) {
      c.globalAlpha = 0.12 + bat * 0.16 + drop * 0.4;
      c.lineWidth = 9;
      c.stroke();
      c.globalAlpha = 1;
    }
    // Rebord évasé et socle.
    c.lineWidth = 2;
    c.beginPath();
    c.moveTo(g - 9, haut - 9);
    c.quadraticCurveTo(g, haut - 6, g, haut + 8);
    c.moveTo(d + 9, haut - 9);
    c.quadraticCurveTo(d, haut - 6, d, haut + 8);
    c.moveTo(g + 22, bas + 7);
    c.lineTo(d - 22, bas + 7);
    c.stroke();
    // Un cran par temps ; ceux déjà passés s’éteignent.
    const passes = partie?.active?.g ? place() : 0;
    for (let k = 1; k <= n; k++) {
      const y = haut + h + 6 + ((bas - haut - h - 12) * k) / n;
      c.strokeStyle = voile(k > passes ? 0.75 : 0.22);
      c.lineWidth = k % 4 ? 1.2 : 2;
      c.beginPath();
      c.moveTo(d, y);
      c.lineTo(d - (k % 4 ? 8 : 15), y);
      c.stroke();
    }
  }
  function gelule(g, x, y, { etat = '', e = 1, alpha = 1, terminaison = false } = {}) {
    const textes = tube.formes.get(g),
      { corps } = tube,
      nom = !g.phrase;
    police(c, corps);
    const signe = etat === 'juste' ? '✓ ' : etat === 'faux' ? '✗ ' : '',
      l = nom ? c.measureText(signe + g.nom).width + corps * 1.7 : tube.l - 6,
      h = nom ? corps * 2.1 : textes.length * corps * 1.2 + corps * 0.9,
      couleur = etat === 'juste' ? vert : etat === 'faux' ? rouge : accent;
    if (nom) e *= Math.min(1, tube.l / l); // un nom très long reste dans l’éprouvette
    c.save();
    c.translate(x, y);
    c.scale(e, e);
    c.globalAlpha = alpha;
    const r = Math.min(h / 2, 28);
    boite(0, 0, l, h, r);
    c.fillStyle = etat === 'juste' ? '#173a2a' : etat === 'faux' ? '#5a141c' : '#131b30';
    c.fill();
    if (!etat) {
      // La moitié gauche est plus claire, comme une gélule à deux couleurs.
      c.save();
      c.clip();
      c.fillStyle = `hsl(${teinte} 52% 38%)`;
      c.fillRect(-l / 2, -h / 2, l / 2, h);
      c.restore();
    }
    c.strokeStyle = couleur;
    c.lineWidth = 2.2;
    c.stroke();
    c.textBaseline = 'middle';
    c.fillStyle = etat ? couleur : blanc;
    if (nom) {
      c.textAlign = 'left';
      let gauche = -c.measureText(signe + g.nom).width / 2;
      c.fillText(signe + g.debut, gauche, 1);
      gauche += c.measureText(signe + g.debut).width;
      if (g.fin) {
        if (terminaison) c.fillStyle = '#ffe1a1';
        c.fillText(g.fin, gauche, 1);
      }
      if (terminaison) {
        // Terminaison soulignée ; le nom entier quand il n’y en a pas.
        const a = g.fin ? gauche : -c.measureText(g.nom).width / 2;
        c.fillStyle = '#ffe1a1';
        c.fillRect(a, corps * 0.62, c.measureText(g.fin || g.nom).width, 2);
      }
    } else {
      c.textAlign = 'center';
      textes.forEach((t, i) =>
        c.fillText((i ? '' : signe) + t, 0, (i - (textes.length - 1) / 2) * corps * 1.2 + 1),
      );
    }
    c.restore();
  }
  function enAttente(g) {
    if (!g) return;
    const { large, attente, x, haut } = tube;
    if (large) {
      // À gauche de l’éprouvette, si la place le permet.
      police(c, tube.corps);
      const l = g.phrase ? tube.l : c.measureText(g.nom).width + tube.corps * 1.7,
        e = Math.min(0.62, (attente - 16) / l);
      if (e < 0.42) return;
      gelule(g, attente - (l * e) / 2 - 6, H * 0.6, { e, alpha: 0.6 });
    } else if (tube.noms) gelule(g, x, haut - 15, { e: 0.58, alpha: 0.6 });
  }
  function dessiner() {
    if (!L || !H || !fond) return;
    const enJeu = partie && !partie.finie,
      t = enJeu ? audio.currentTime : 0,
      battue = enJeu ? Math.max(0, t - partie.debut) / temps() : 0,
      bat = calme || !enJeu ? 0 : Math.max(0, 1 - (battue % 1) * 2.6),
      dernier = enJeu ? partie.drops.findLast((d) => d <= t) : undefined,
      drop = dernier === undefined || calme ? 0 : Math.max(0, 1 - (t - dernier) / 1.2);
    c.drawImage(fond, 0, 0, L, H);
    c.save();
    if (enJeu && !calme && t < partie.choc + 0.3) c.translate(Math.sin(t * 90) * 5, 0);
    contenu.animer(c, { L, H, teinte, centre: tube.x }, calme ? 0 : battue, bat);
    eprouvette(bat, drop);
    const montree = partie?.active?.g ?? partie?.correction?.g,
      marquee = tube.etiquettes.has(montree);
    if (marquee && enJeu) (tube.ecran ? boiteDe : etiquetteDe)(montree);
    else if (tube.ecran) {
      const { x, y, l, h } = tube.ecran;
      boite(x, y, l, h, 12);
      c.fillStyle = 'rgba(9,13,28,.86)';
      c.fill();
      c.strokeStyle = voile(0.45);
      c.lineWidth = 1.4;
      c.stroke();
    }
    if (!enJeu) {
      c.restore();
      return;
    }
    const montre = partie.active?.aidee && !partie.active.g.phrase;
    if (!partie.correction || tube.large) enAttente(partie.file[0]);
    const a = partie.active;
    // La formule de la gélule rangée s’efface en vert ; la suivante se construit en quatre temps.
    const rangee = partie.envols.at(-1);
    if (rangee) formule(rangee.g, 1, { couleur: vert, alpha: 1 - (t - rangee.t) / 0.3 });
    if (a?.g) {
      const q = calme ? 1 : Math.min(1, (t - a.appel) / (temps() * 4));
      formule(a.g, q, { alpha: 0.9 });
    } else if (partie.correction)
      formule(partie.correction.g, 1, { alpha: tube.ecran ? 0.9 : 0.3 });
    if (a?.g) {
      // Arrivée en haut de l’éprouvette, puis un cran par temps.
      const q = Math.min(1, (t - a.appel) / 0.16);
      gelule(a.g, tube.x, hauteurA(place()) - (1 - q) * 18, { alpha: q, terminaison: montre });
    }
    if (partie.correction) {
      const { g } = partie.correction,
        lignes = classes[g.classe].titre.map((l, i) => (i ? l : `✓ ${l}`)),
        px = Math.min(18, tube.corps);
      police(c, px, 750);
      const large = Math.max(...lignes.map((l) => c.measureText(l).width)),
        e = Math.min(1, (tube.l - 34) / large),
        hl = px * e * 1.22,
        hb = lignes.length * hl + px * 0.7,
        y = Math.max(
          tube.haut + tube.h / 2 + 4,
          Math.min(partie.correction.y, tube.bas - tube.h / 2 - hb - 10),
        ),
        yn = y + tube.h / 2 + 7 + hb / 2;
      gelule(g, tube.x, y, { etat: 'faux', terminaison: false });
      police(c, px * e, 750);
      boite(tube.x, yn, large * e + 26, hb, 9);
      c.fillStyle = '#173a2a';
      c.fill();
      c.strokeStyle = vert;
      c.lineWidth = 1.6;
      c.stroke();
      c.fillStyle = vert;
      c.textAlign = 'center';
      c.textBaseline = 'middle';
      lignes.forEach((l, i) => c.fillText(l, tube.x, yn + (i - (lignes.length - 1) / 2) * hl + 1));
    }
    c.restore();
    // Bien rangée : elle file vers son tiroir, avec quelques éclats.
    for (const v of partie.envols) {
      const q = (t - v.t) / 0.34;
      if (q > 1.6) continue;
      const k = Math.min(1, q) ** 2,
        x = tube.x + (v.x - tube.x) * k,
        y = v.y + (H + 40 - v.y) * k;
      if (q <= 1) gelule(v.g, x, y, { etat: 'juste', e: 1 - 0.45 * k });
      if (calme) continue;
      c.strokeStyle = '#ffdf95';
      c.lineWidth = 3;
      c.lineCap = 'round';
      c.globalAlpha = Math.max(0, 0.9 * (1 - q / 1.6));
      c.beginPath();
      for (let i = 0; i < 10; i++) {
        const angle = (i * Math.PI) / 5 + 0.2,
          d = 34 + q * 46;
        c.moveTo(tube.x + Math.cos(angle) * d * 1.7, v.y + Math.sin(angle) * d);
        c.lineTo(tube.x + Math.cos(angle) * (d + 9) * 1.7, v.y + Math.sin(angle) * (d + 9));
      }
      c.stroke();
      c.globalAlpha = 1;
    }
    partie.envols = partie.envols.filter((v) => t - v.t < 0.6);
  }
  new ResizeObserver(taille).observe($('scene'));
  // L’image n’est redessinée en continu que pendant la partie.
  (function image() {
    requestAnimationFrame(image);
    if (partie && !partie.finie && !enPause) dessiner();
  })();

  // ---------- Commandes ----------
  $('armoire').addEventListener('pointerdown', (e) => {
    const b = e.target.closest('.tiroir');
    if (!b) return;
    e.preventDefault();
    ranger(b.dataset.k);
  });
  $('armoire').addEventListener('click', (e) => {
    const b = e.target.closest('.tiroir');
    if (b && e.detail === 0) ranger(b.dataset.k);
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
  // Un appui parti pour la dernière gélule ne doit pas relancer la partie.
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
    card: () => (partie?.active?.g ?? partie?.correction?.g)?.nom,
    says: '#dit',
  });
  function quitter() {
    partie = null;
    enPause = false;
    montrerPause(false);
    musique.releasePad();
    $('pause').disabled = true;
    $('distance').value = 1;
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
    if (enPause) return;
    // La position de la touche compte autant que son caractère (AZERTY sans Maj).
    const n = /^[1-4]$/.test(e.key) ? e.key : /^(?:Digit|Numpad)([1-4])$/.exec(e.code)?.[1];
    if (n) {
      e.preventDefault();
      if (offertes[n - 1]) ranger(offertes[n - 1]);
    }
  });
  function accueillir() {
    const n = sues(niveau, sauve),
      total = niveau.gelules.length;
    garnir();
    annoncer('Chaque gélule va dans sa classe.');
    mesurer();
    $('famille').textContent = contenu.titre ?? theme.label;
    $('nomNiveau').textContent = `Le tri · ${niveau.titre}`;
    $('niveaux').innerHTML = niveaux
      .map(
        (v, i) =>
          `<button type="button" data-n="${i}" aria-pressed="${v === niveau}">${v.nom}<small>${sues(v, lire(v))} / ${v.gelules.length} sues</small></button>`,
      )
      .join('');
    $('reprise').textContent = sauve.aide
      ? niveau.depart
      : n === total
        ? `Tout est su sans aide. Tempo actuel : ${niveau.tempos[sauve.tempo]} bpm.`
        : `Tu ranges déjà ${n} ${niveau.quoi[n > 1 ? 1 : 0]} sur ${total} du premier coup.`;
    $('sans').hidden = !sauve.aide;
    taille();
  }
  accueillir();
}
