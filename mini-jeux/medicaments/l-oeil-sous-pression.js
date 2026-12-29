'use strict';

// L’œil sous pression : l’eau de l’œil se fabrique, circule et sort. Quatre façons de le savoir : toucher l’endroit où
// un médicament agit, retrouver la goutte d’après l’œil, choisir celle qui atteint la cible, sortir d’une crise.
// La pression vient toujours de oeil.js ; quand on se trompe, l’aiguille et le patient montrent ce qui serait arrivé.
{
  const $ = (id) => document.getElementById(id);
  const { CLASSES, QUATRE } = OEIL;
  const auHasard = (l) => l[Math.floor(Math.random() * l.length)];
  const entre = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
  const melanger = (l) =>
    l
      .map((x) => [Math.random(), x])
      .sort((a, b) => a[0] - b[0])
      .map((x) => x[1]);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
  // Les noms des collyres remplacent ceux des comprimés.
  Object.assign(marques, marquesDeFamille.oeil);

  const oeil = $('oeil'),
    figure = $('figure');
  oeil.setAttribute('viewBox', REGARD.fenetre);

  let jeu,
    carte = null,
    mesure = 16, // la pression affichée, en mmHg
    glisse = 0; // l’aiguille en mouvement

  // ---------- L’œil et son manomètre ----------
  // vueOeil : tout ce qui est dessiné à gauche. Chaque changement passe par dessiner().
  let vueOeil = {};
  const plusDe = (k, texte) => (texte ? `<g class="${k}">${texte}</g>` : '');
  function dessiner(nouveau = {}) {
    vueOeil = { ...vueOeil, ...nouveau };
    const { etat = {}, debits, lieux, noms, mano = {} } = vueOeil;
    oeil.innerHTML =
      `<defs><linearGradient id="fondu"><stop offset="0" stop-color="#0a1226"/><stop offset=".62" stop-color="#0a1226" stop-opacity=".9"/><stop offset="1" stop-color="#0a1226" stop-opacity="0"/></linearGradient></defs>` +
      REGARD.coupe(etat) +
      REGARD.flux({ ...etat, ...debits }) +
      `<rect class="fondu" x="0" y="60" width="300" height="470" fill="url(#fondu)"/>` +
      plusDe('debits', debits && vueOeil.chiffres ? ecrireDebits(debits, etat) : '') +
      plusDe('lieux', lieux ? REGARD.ronds(lieux, noms) : '') +
      `<g id="mano">${REGARD.manometre(mesure, mano)}</g>`;
  }
  // Ce que chaque trajet laisse passer, en % de ce qu’il était avant ; « changes » : seulement ceux qui ont changé.
  function ecrireDebits({ fabrique, grande, petite }, etat) {
    return Object.entries({ fabrique, grande: etat.ferme ? 0 : grande, petite })
      .map(([id, v]) => {
        const pareil = Math.abs(v - 1) < 0.02;
        if (pareil && vueOeil.chiffres === 'changes') return '';
        return REGARD.debit(id, v, pareil ? 'pareil' : vueOeil.eclaire ? 'change' : '');
      })
      .join('');
  }
  const debitsDe = (recus) => {
    const base = OEIL.eau(20),
      x = OEIL.eau(20, recus);
    return {
      fabrique: x.fabriquee / base.fabriquee,
      grande: base.resistance / x.resistance,
      petite: x.petite / base.petite,
    };
  };
  function poserMesure(v, mano = {}) {
    cancelAnimationFrame(glisse);
    mesure = v;
    dessiner({ mano });
    etouffer();
  }
  // L’aiguille glisse jusqu’à « v » ; une note par mmHg, qui descend ou qui monte avec elle.
  function glisserVers(v, mano = vueOeil.mano) {
    const de = mesure,
      fin = () => {
        mesure = v;
        dessiner({ mano });
        etouffer();
      };
    cancelAnimationFrame(glisse);
    vueOeil.mano = mano;
    gamme(de, v);
    if (calme) {
      fin();
      return;
    }
    const debut = performance.now(),
      duree = 420 + Math.min(900, Math.abs(v - de) * 55);
    (function image(t) {
      const p = Math.min(1, Math.max(0, (t - debut) / duree));
      mesure = de + (v - de) * (1 - (1 - p) ** 3);
      const g = $('mano');
      if (g) g.innerHTML = REGARD.manometre(mesure, mano);
      if (p < 1) glisse = requestAnimationFrame(image);
      else fin();
    })(debut);
  }

  // ---------- La musique suit la pression ----------
  const voile = () => 5200 * 0.955 ** Math.max(0, mesure - 14);
  const etouffer = () => jeu?.audio && (!carte?.etat || mesure > 24) && jeu.voiler(true);
  const banque = () => MORCEAUX_OEIL[jeu.niveau.morceau];
  function gamme(de, a) {
    if (!jeu?.audio || jeu.muet) return;
    const n = Math.min(12, Math.max(2, Math.round(Math.abs(a - de)))),
      t = jeu.audio.currentTime + 0.02,
      sens = a < de ? -1 : 1;
    for (let i = 0; i < n; i++)
      jeu.musique.synth(
        'bell',
        scaleNote(banque(), sens < 0 ? 11 - i : i) + 24,
        t + i * 0.06,
        0.2,
        0.045,
        'fx',
        4200,
        false,
      );
  }
  // Une goutte qui tombe.
  function ploc() {
    if (!jeu?.audio) return;
    jeu.musique.tone({
      midi: 88,
      slide: 72,
      t: jeu.audio.currentTime + 0.01,
      duration: 0.16,
      volume: 0.12,
      waves: ['sine'],
      channel: 'fx',
    });
  }

  // ---------- La fiche, à droite ----------
  const formule = $('formule');
  function montrerFiche(genre) {
    $('voletFiche').dataset.genre = genre;
    $('boite').hidden = genre !== 'boite';
    figure.style.display = genre === 'boite' ? 'none' : '';
  }
  function dessinerFormuleDe(nom) {
    const face = formule.parentElement.getBoundingClientRect(),
      d = Math.min(2, devicePixelRatio || 1);
    if (!face.width) return;
    formule.width = Math.round(face.width * d);
    formule.height = Math.round(face.height * d);
    const c = formule.getContext('2d');
    c.setTransform(d, 0, 0, d, 0, 0);
    c.clearRect(0, 0, face.width, face.height);
    dessinerFormule(
      c,
      nom,
      { x: face.width / 2, y: face.height / 2, l: face.width * 0.92, h: face.height * 0.92 },
      {
        trait: getComputedStyle(document.documentElement).getPropertyValue('--accent') || '#8fb2ff',
        atomes: '#e6edff',
      },
    );
  }
  function montrerBoite(nom) {
    montrerFiche('boite');
    ecrireBoite($('dci'), $('noms'), nom);
    formule.setAttribute('aria-label', `Formule développée : ${nom}`);
    dessinerFormuleDe(nom);
  }
  // Les lignes sous la figure : [texte, genre] ; « utile » en jaune, « neutre » en gris.
  function lister(lignes) {
    $('etat').innerHTML = lignes
      .map(([texte, genre = '']) => `<li class="${genre}">${lier(texte)}</li>`)
      .join('');
  }
  function montrerFigure(boite, contenu, nom) {
    montrerFiche('figure');
    figure.setAttribute('viewBox', boite);
    figure.setAttribute('aria-label', nom);
    figure.innerHTML = contenu;
  }
  // Un nom de classe trop long pour son bouton se resserre plutôt que de déborder.
  function ajusterBoutons() {
    for (const b of $('reponses').children) {
      b.style.fontSize = '';
      for (
        let px = parseFloat(getComputedStyle(b).fontSize);
        px > 10 && (b.scrollWidth > b.clientWidth || b.scrollHeight > b.clientHeight);
      )
        b.style.fontSize = `${(px -= 0.5)}px`;
    }
  }
  function boutons(liste, choix) {
    jeu.boutons(liste, choix);
    ajusterBoutons();
  }
  const lu = (texte = '', genre = '') => {
    $('lu').textContent = lier(texte);
    $('lu').className = genre;
  };

  // ---------- Une carte ----------
  // Rappelée pour le même patient quand l’aide change pendant la pause : seule l’aide change.
  function poser(c) {
    carte = c;
    c.cas ??= TIRER[c.notion.genre](c);
    jeu.dire('');
    lu();
    $('scene').dataset.genre = c.notion.genre;
    MONTRER[c.notion.genre](c);
  }
  function cesser() {
    cancelAnimationFrame(glisse);
    carte = null;
  }
  // La première molécule est la plus connue ; les autres viennent quand le joueur progresse.
  const molecule = (l, franc) => (franc ? auHasard(l) : l[0]);
  const TIRER = {
    lieu: ({ notion: { classe }, franc, cran }) => ({
      k: classe,
      nom: molecule(CLASSES[classe].molecules, franc || cran === 2),
      depart: { cortico: 18, mydria: 16 }[classe] ?? entre(25, 32),
      rates: {},
    }),
    signe: ({ notion: n, franc }) => {
      const depart = { cortico: 18, mydria: 16 }[n.classe] ?? entre(25, 32),
        // Moins de signes quand le joueur progresse : la plainte s’efface d’abord, puis un des deux signes de l’œil.
        yeux = { ...n.yeux };
      if (franc > 1 && n.classe === 'prosta') delete yeux[auHasard(['cils', 'fonce'])];
      return {
        k: n.classe,
        nom: molecule(n.molecules, franc),
        depart,
        iris:
          n.classe === 'prosta'
            ? auHasard(['noisette', 'vert'])
            : auHasard(['bleu', 'noisette', 'vert', 'brun']),
        yeux,
        pouls: n.pouls ? entre(...n.pouls) : entre(64, 80),
        potassium: n.potassium ? auHasard(n.potassium) : auHasard(['3,9', '4,1', '4,3']),
        plainte: franc && !n.essentielle ? 'Aucune plainte' : auHasard(n.plaintes),
        etape: 'groupe',
        rates: {},
      };
    },
    patient: ({ notion: n, franc }) => {
      const recus = [...n.recus],
        avec = n.avec ? PATIENTS_OEIL.find((x) => x.id === `patient-${auHasard(n.avec)}`) : null,
        maladies = [
          { texte: auHasard(franc > 1 ? n.caches : n.dits), utile: true },
          ...(n.plus ?? []).map((texte) => ({ texte, utile: true })),
          ...(avec ? [{ texte: auHasard(franc > 1 ? avec.caches : avec.dits), utile: true }] : []),
        ];
      if (!n.seul && !n.bebe)
        // Jamais plus de trois maladies à lire.
        for (const texte of melanger(SANS_EFFET).slice(
          0,
          avec ? Math.min(franc, recus.length ? 0 : 1) : franc,
        ))
          maladies.push({ texte });
      const depart = recus.length ? entre(31, 36) : entre(24, 30),
        cible = recus.length
          ? OEIL.pression(depart, [...recus, 'anhydrase'])
          : Math.round(depart * 0.75);
      return {
        depart,
        cible,
        recus,
        dejaPris: [...recus],
        interdit: [...n.interdit, ...(avec?.interdit ?? [])],
        torts: { ...avec?.torts, ...n.torts },
        maladies: n.seul ? maladies : melanger(maladies),
        noms: Object.fromEntries(
          QUATRE.map((k) => [k, molecule(CLASSES[k].molecules.slice(0, 2), franc)]),
        ),
        rates: {},
      };
    },
    crise: ({ notion: n, franc }) => {
      const depart = entre(52, 62),
        maladies = [{ texte: auHasard(franc > 1 ? n.caches : n.dits), utile: true }];
      if (!n.seul)
        for (const texte of melanger(SANS_EFFET).slice(0, franc)) maladies.push({ texte });
      return {
        depart,
        pression: { debut: depart, oeil: depart, laser: entre(20, 24) }[n.temps],
        iris: auHasard(['bleu', 'noisette', 'vert', 'brun']),
        maladies: melanger(maladies),
        etape: n.temps === 'oeil' ? 'cote' : 'geste',
        rates: {},
      };
    },
  };

  // ---------- 1. Où agit‑il ? ----------
  // L’avant de l’œil sous un médicament : l’iris qui bouche la sortie, le trabéculum encrassé ou ouvert, la pupille.
  const etatSous = (k) => ({
    ferme: k === 'mydria',
    encrasse: k === 'cortico',
    ouvert: k === 'pilo',
    pupille: { pilo: 0, mydria: 2 }[k] ?? 1,
  });
  function classesLieux({ cas, cran }) {
    const l = { ...cas.rates };
    if (!cran && !carte.etat) for (const x of CLASSES[cas.k].lieux.slice(0, 1)) l[x] = 'guide';
    return l;
  }
  const MONTRER = {
    lieu(c) {
      const { cas, notion, cran } = c;
      jeu.demander('Où agit‑il ?');
      montrerBoite(cas.nom);
      lister([
        ...(notion.contexte ? [[notion.contexte, 'utile']] : []),
        ...(cran < 2 ? [[CLASSES[cas.k].nom, 'neutre']] : []),
      ]);
      boutons([]);
      vueOeil = {
        etat: {},
        debits: { fabrique: 1, grande: 1, petite: 1 },
        lieux: classesLieux(c),
        noms: cran < 2,
      };
      poserMesure(cas.depart);
    },
    signe(c) {
      const { cas, cran } = c;
      vueOeil = {
        etat: { ...etatSous(cas.k), voile: cas.yeux.opaque },
        debits: debitsDe([cas.k]),
        chiffres: true,
        eclaire: cran < 2,
      };
      poserMesure(OEIL.pression(cas.depart, [cas.k]), { avant: cas.depart });
      const { opaque, somnole, ...yeux } = cas.yeux,
        maintenant = { iris: cas.iris, ...yeux, somnole, opaque };
      montrerFigure(
        '0 0 520 200',
        `<g class="visages">${REGARD.oeil(130, 88, 0.98, { iris: cas.iris })}${REGARD.oeil(390, 88, 0.98, maintenant)}</g><text x="130" y="186">avant</text><text x="390" y="186">maintenant</text>`,
        'Le même œil, avant et maintenant',
      );
      const jaune = (oui) => (cran < 2 && oui ? 'utile' : '');
      lister([
        [`Pouls ${cas.pouls}`, jaune(cas.pouls < 55)],
        [`Potassium ${cas.potassium}`, jaune(cas.potassium < '3,5')],
        [cas.plainte, jaune(cas.plainte !== 'Aucune plainte')],
      ]);
      demanderSigne(c);
    },
    patient(c) {
      const { cas, cran } = c,
        avant = OEIL.pression(cas.depart, cas.recus);
      vueOeil = { etat: {}, debits: debitsDe(cas.recus) };
      poserMesure(avant, { cible: cas.cible });
      dessinerPatient();
      lister([
        ...cas.maladies.map(({ texte, utile }) => [texte, cran < 2 && utile ? 'utile' : '']),
        ...cas.dejaPris.map((k) => [`Déjà sous ${cas.noms[k].toLowerCase()}`, 'neutre']),
      ]);
      jeu.demander(cas.dejaPris.length ? 'Quelle goutte ajouter ?' : 'Quelle goutte ?');
      lu(`Pression ${avant}, cible ${cas.cible}`);
      boutons(
        QUATRE.map((k) => ({
          id: k,
          nom: CLASSES[k].nom,
          guide: !cran && OEIL.bonnes(patientDe(cas)).includes(k),
        })),
        choisirGoutte,
      );
      marquerDonnees();
      for (const k in cas.rates) barrer(k);
      if (cran < 2)
        for (const k of QUATRE)
          if (!cas.recus.includes(k))
            jeu
              .bouton(k)
              .insertAdjacentHTML(
                'beforeend',
                `<small>−${OEIL.baisse(cas.depart, k)}\u00a0%</small>`,
              );
      ajusterBoutons();
    },
    crise(c) {
      const { cas, notion } = c,
        apres = notion.temps === 'laser';
      vueOeil = { etat: { ferme: true, trouble: !apres, pupille: 2 }, debits: { petite: 0.4 } };
      poserMesure(cas.pression);
      dessinerCrise();
      demanderCrise();
    },
  };
  function toucherLieu(id) {
    if (!jeu.libre() || carte.notion.genre !== 'lieu' || carte.cas.rates[id]) return;
    const { cas, notion } = carte,
      classe = CLASSES[cas.k];
    if (classe.lieux.includes(id)) {
      cas.rates[id] = 'juste';
      ploc();
      montrerEffet();
      jeu.juste(`${cas.nom}, ${classe.un} : ${notion.phrase}`);
      return;
    }
    // Le muscle ciliaire est bien celui que la pilocarpine contracte : on précise, sans compter d’erreur.
    if (cas.k === 'pilo' && id === 'ciliaire') {
      jeu.dire('C’est bien ce muscle qu’elle contracte. Quelle sortie s’ouvre alors ?');
      return;
    }
    cas.rates[id] = 'faux';
    const phrase = `${ICI[id]} ${cas.nom} agit ailleurs.`;
    if (jeu.reprise(`✗ ${phrase}`)) {
      dessiner({ lieux: classesLieux(carte), noms: true });
      return;
    }
    cas.rates[classe.lieux[0]] = 'juste';
    montrerEffet();
    jeu.faux(`${cas.nom}, ${classe.un} : ${notion.phrase}`);
  }
  // Ce que le médicament change dans l’œil : les débits qui bougent, puis l’aiguille.
  function montrerEffet() {
    const { cas } = carte;
    dessiner({
      lieux: { ...cas.rates },
      noms: false,
      chiffres: 'changes',
      eclaire: true,
      debits: debitsDe([cas.k]),
      etat: etatSous(cas.k),
    });
    glisserVers(OEIL.pression(cas.depart, [cas.k]), { avant: cas.depart });
  }

  // ---------- 2. Quelle goutte a fait ça ? ----------
  function demanderSigne(c) {
    const { cas, cran } = c,
      groupe = Object.keys(GROUPES_OEIL).find((g) => GROUPES_OEIL[g].classes.includes(cas.k));
    if (cas.etape === 'groupe') {
      jeu.demander('Qu’est‑ce qui a changé pour l’eau ?');
      boutons(
        Object.entries(GROUPES_OEIL).map(([id, g]) => ({
          id,
          nom: g.nom,
          guide: !cran && id === groupe,
        })),
        (id) => {
          if (id === groupe) {
            cas.etape = 'classe';
            cas.rates = {};
            ploc();
            jeu.dire('');
            demanderSigne(carte);
            return;
          }
          const { fabrique, grande } = debitsDe([cas.k]),
            vu =
              groupe === 'moins'
                ? `L’œil ne fabrique plus que ${Math.round(fabrique * 100)} % de son eau.`
                : groupe === 'mal'
                  ? `Le trabéculum ne laisse plus passer que ${cas.k === 'mydria' ? 0 : Math.round(grande * 100)} % de l’eau.`
                  : 'L’œil fabrique autant d’eau qu’avant, et la pression a baissé.';
          rater(id, vu, groupe);
        },
      );
      for (const k in cas.rates) barrer(k);
      return;
    }
    jeu.demander('Quelle goutte a fait ça ?');
    boutons(
      GROUPES_OEIL[groupe].classes.map((k) => ({
        id: k,
        nom: CLASSES[k].nom,
        guide: !cran && k === cas.k,
      })),
      (id) => {
        if (id !== cas.k) {
          rater(id, `${SIGNES_OEIL.find((x) => x.classe === id).trace}.`, cas.k);
          return;
        }
        jeu.corriger(id);
        jeu.juste(`${cas.nom}, ${CLASSES[cas.k].un} : ${carte.notion.phrase}`);
      },
    );
    for (const k in cas.rates) barrer(k);
  }
  // Une erreur : la première laisse choisir encore, la seconde montre la réponse.
  function rater(id, phrase, bon) {
    const { cas, notion } = carte;
    if (jeu.reprise(`✗ ${phrase}`)) {
      cas.rates[id] = 'faux';
      barrer(id);
      return;
    }
    jeu.corriger(bon, id);
    jeu.faux(
      cas.etape === 'groupe' || notion.genre === 'signe'
        ? `${cas.nom}, ${CLASSES[cas.k].un} : ${notion.phrase}`
        : phrase,
    );
  }
  function barrer(id) {
    const b = jeu.bouton(id);
    if (!b) return;
    b.classList.remove('guide');
    b.classList.add('faux');
    b.disabled = true;
  }

  // ---------- 3. Atteins la cible ----------
  const patientDe = (cas) => ({ ...cas });
  function dessinerPatient(mal) {
    const { notion } = carte;
    montrerFigure(
      notion.bebe ? '-130 -110 260 275' : '-150 -112 300 314',
      REGARD.patient({ mal, bebe: notion.bebe, enceinte: notion.enceinte }),
      'Le patient',
    );
  }
  function marquerDonnees() {
    const { cas } = carte;
    for (const k of cas.recus) {
      const b = jeu.bouton(k);
      b.classList.remove('guide');
      b.classList.add('donnee');
      b.disabled = true;
      if (!b.querySelector('small')) b.insertAdjacentHTML('beforeend', '<small>déjà</small>');
    }
    ajusterBoutons();
  }
  function choisirGoutte(k) {
    const { cas, notion } = carte,
      p = patientDe(cas),
      bonnes = OEIL.bonnes(p),
      nom = cas.noms[k],
      avant = OEIL.pression(cas.depart, cas.recus),
      apres = OEIL.pression(cas.depart, [...cas.recus, k]);
    ploc();
    if (bonnes.includes(k)) {
      cas.recus.push(k);
      dessiner({ debits: debitsDe(cas.recus) });
      glisserVers(apres, { cible: cas.cible, avant });
      if (OEIL.atteint(cas)) {
        for (const b of $('reponses').children) b.querySelector('small')?.remove();
        jeu.corriger(k);
        dessinerPatient();
        const seconde = cas.recus.length > cas.dejaPris.length + 1;
        jeu.juste(
          `${nom} : ${apres}, la cible est atteinte${seconde ? ' à deux' : ''}. ${notion.retenir}`,
        );
        return;
      }
      marquerDonnees();
      for (const b of $('reponses').children)
        b.classList.toggle(
          'guide',
          !carte.cran && OEIL.bonnes(patientDe(cas)).includes(b.dataset.id),
        );
      dessinerPatient();
      jeu.dire(`${nom} : ${apres}, pas encore la cible. Aucune ne suffit seule : ajoute l’autre.`);
      lu(`Pression ${apres}, cible ${cas.cible}`);
      return;
    }
    // Ce que la goutte lui aurait fait : l’organe qui souffre, ou une aiguille qui s’arrête trop haut.
    const tort = cas.torts[k];
    let phrase;
    if (cas.interdit.includes(k)) {
      dessinerPatient(tort?.[0]);
      phrase = tort?.[1] ?? 'Cette goutte est dangereuse chez lui.';
    } else {
      dessinerPatient();
      glisserVers(apres, { cible: cas.cible, avant });
      phrase = `${nom} : −${OEIL.baisse(cas.depart, k)} % seulement, soit ${apres} au lieu de ${cas.cible}.`;
    }
    if (jeu.reprise(`✗ ${phrase}`)) {
      cas.rates[k] = 'faux';
      barrer(k);
      return;
    }
    jeu.corriger(null, k);
    for (const x of OEIL.bonnes(patientDe(cas))) jeu.bouton(x).classList.add('juste');
    // Ce que cette goutte lui fait suffit ; pour une autre faute, on rappelle aussi la règle du patient.
    jeu.faux(
      notion.interdit.includes(k) && notion.id !== 'patient-deux'
        ? phrase
        : `${phrase} ${notion.retenir}`,
    );
  }

  // ---------- 4. La crise ----------
  function dessinerCrise(gueri = {}) {
    const { cas, notion } = carte,
      calmee = notion.temps === 'laser';
    montrerFigure(
      '0 0 520 200',
      `<g class="visages">${REGARD.oeil(130, 88, 0.98, { iris: cas.iris, pupille: gueri.malade ? 10 : 36, ovale: !gueri.malade, rouge: !calmee || undefined, voile: !calmee })}${REGARD.oeil(390, 88, 0.98, { iris: cas.iris, pupille: gueri.sain ? 9 : 22 })}</g>${
        gueri.laser ? '<path class="trouLaser" d="M96 58h.1M356 58h.1"/>' : ''
      }<text x="130" y="186">en crise</text><text x="390" y="186">l’autre œil</text>`,
      'Les deux yeux du patient',
    );
    lister(cas.maladies.map(({ texte, utile }) => [texte, carte.cran < 2 && utile ? 'utile' : '']));
  }
  // Les gestes justes : tout ce qui fait tomber la pression sans danger, puis le laser.
  const gestesJustes = ({ notion: n }) =>
    n.temps === 'laser'
      ? ['laser']
      : ['acetazolamide', 'mannitol'].filter((g) => !n.interdit.includes(g));
  function demanderCrise() {
    const c = carte,
      { cas, notion, cran } = c;
    if (cas.etape === 'geste') {
      jeu.demander(
        notion.temps === 'laser' ? 'Quel geste évite la prochaine crise ?' : 'Par quoi commencer ?',
      );
      if (notion.temps === 'debut') lu('Douleur brutale, vomissements, œil dur', '');
      boutons(
        Object.entries(GESTES_OEIL).map(([id, nom]) => ({
          id,
          nom,
          guide: !cran && gestesJustes(c).includes(id),
        })),
        choisirGeste,
      );
    } else {
      jeu.demander(
        notion.temps === 'laser' ? 'Le laser, dans quel œil ?' : 'Pilocarpine : dans quel œil ?',
      );
      boutons(
        Object.entries(COTES_OEIL).map(([id, nom]) => ({
          id,
          nom,
          guide: !cran && (id === 'deux' || (id === 'sain' && notion.temps === 'oeil')),
        })),
        choisirCote,
      );
    }
    for (const k in cas.rates) barrer(k);
  }
  function choisirGeste(id) {
    const { cas, notion } = carte,
      nom = GESTES_OEIL[id];
    if (gestesJustes(carte).includes(id)) {
      if (id === 'laser') {
        cas.etape = 'cote';
        cas.rates = {};
        jeu.dire('');
        demanderCrise();
        return;
      }
      jeu.corriger(id);
      const apres = Math.round(cas.depart * 0.62);
      jeu.juste(`${nom} dans la veine : ${apres} en moins d’une heure. ${notion.retenir}`);
      glisserVers(apres, { avant: cas.depart });
      return;
    }
    // Les sources divergent sur l’heure de la pilocarpine dans l’œil malade : jamais une erreur.
    if (id === 'pilocarpine') {
      jeu.dire(
        notion.temps === 'laser'
          ? 'Oui, elle dégage l’angle en attendant. Mais quel geste règle le problème ?'
          : 'À cette pression, l’iris ne répond pas encore. Fais d’abord descendre la pression.',
      );
      return;
    }
    const phrase =
      notion.tort?.[0] === id
        ? notion.tort[1]
        : id === 'laser'
          ? 'Cornée trouble : le laser ne passe pas encore.'
          : 'La pression est déjà redescendue.';
    if (jeu.reprise(`✗ ${phrase}`)) {
      cas.rates[id] = 'faux';
      barrer(id);
      return;
    }
    jeu.corriger(null, id);
    for (const x of gestesJustes(carte)) jeu.bouton(x).classList.add('juste');
    jeu.faux(`${phrase} ${notion.retenir}`);
  }
  function choisirCote(id) {
    const { cas, notion } = carte,
      laser = notion.temps === 'laser';
    if (id === 'deux' || (id === 'sain' && !laser)) {
      jeu.corriger(id);
      dessinerCrise({ sain: !laser, laser });
      if (laser) {
        dessiner({
          etat: { ferme: false, laser: true, pupille: 1 },
          debits: { fabrique: 1, grande: 1, petite: 1 },
        });
        jeu.juste('Un trou dans l’iris, de chaque côté : l’eau passe, l’angle ne se fermera plus.');
        glisserVers(15, { avant: cas.pression });
      } else
        jeu.juste(
          id === 'deux'
            ? 'L’œil sain est protégé tout de suite ; l’autre répondra quand la pression aura baissé.'
            : 'Son angle est aussi étroit : la pupille serrée le protège jusqu’au laser.',
        );
      return;
    }
    const phrase =
      id === 'malade'
        ? 'L’autre œil a le même angle étroit : la prochaine crise serait pour lui.'
        : 'L’œil en crise peut se refermer : il lui faut un passage, à lui aussi.';
    if (jeu.reprise(`✗ ${phrase}`)) {
      cas.rates[id] = 'faux';
      barrer(id);
      return;
    }
    jeu.corriger('deux', id);
    if (!laser) jeu.bouton('sain').classList.add('juste');
    jeu.faux(`${phrase} ${notion.retenir}`);
  }

  // ---------- Toucher l’œil ----------
  const lieuDe = (e) => e.target.closest?.('[data-lieu]')?.dataset.lieu;
  oeil.addEventListener('pointerdown', (e) => {
    const id = lieuDe(e);
    if (!id) return;
    e.preventDefault();
    toucherLieu(id);
  });

  // ---------- Départ ----------
  jeu = creerJeu({
    cle: 'l-oeil-sous-pression',
    nom: 'L’œil sous pression',
    unite: 'Notions',
    niveaux: NIVEAUX_OEIL,
    morceaux: MORCEAUX_OEIL,
    matiere: () => 'ophtalmo',
    voile,
    poser,
    cesser,
    ranger: () => {
      // Sur l’écran de départ, un œil sain : l’eau circule.
      $('scene').dataset.genre = 'accueil';
      montrerFiche('figure');
      figure.innerHTML = $('etat').innerHTML = '';
      lu();
      vueOeil = { etat: {}, debits: { fabrique: 1, grande: 1, petite: 1 } };
      poserMesure(16);
    },
    carteDite: ({ notion: n, cas: x }) =>
      [
        n.nom,
        x.nom,
        x.depart && `pression ${x.depart}`,
        x.cible && `cible ${x.cible}`,
        ...(x.maladies ?? []).map((m) => m.texte),
        x.plainte,
      ]
        .filter(Boolean)
        .join(', '),
    mots: {
      franc: 'Les prochains patients seront plus simples.',
      fin: 'Les prochains patients en diront moins.',
      monte: 'Les patients en disent de moins en moins.',
      su: 'sue',
      sus: 'sues',
    },
  });
  // Les endroits de l’œil portent leur numéro : 1 à 4 les touchent aussi.
  jeu.auClavier((e) => {
    if (e.repeat || carte?.notion.genre !== 'lieu' || !/^[1-4]$/.test(e.key)) return false;
    toucherLieu(Object.keys(REGARD.LIEUX)[e.key - 1]);
    return true;
  });
  addEventListener('resize', () => {
    ajusterBoutons();
    if (carte?.notion.genre !== 'lieu') return;
    ajusterBoite($('dci'), $('noms'));
    dessinerFormuleDe(carte.cas.nom);
  });

  jeu.accueillir();
  // Pour les contrôles automatiques.
  globalThis.oeilSousPression = { jeu, carte: () => carte, mesure: () => mesure };
}
