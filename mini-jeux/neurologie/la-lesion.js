'use strict';

// La lésion : on examine un patient (bouger, piquer, frapper, parler), puis on coupe le fil là où l’on croit
// qu’il l’est. Le jeu calcule le patient que cette coupure donnerait (lesion.js) : si c’est le même, c’est
// juste ; sinon, il montre les deux côte à côte et dit le signe qui les sépare.
//
// Un patient passe par des vues : « examen » (sans aide seulement), « couper », « jumeaux » après une
// première erreur, « garde » pour les quatre patients du dernier niveau.
{
  const $ = (id) => document.getElementById(id);
  const auHasard = (l) => l[Math.floor(Math.random() * l.length)];
  function melanger(l) {
    for (let i = l.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [l[i], l[j]] = [l[j], l[i]];
    }
    return l;
  }
  document.body.insertAdjacentHTML('afterbegin', FIGURES.DEFS);
  const vues = $('vues'),
    patient = $('patient'),
    plan = $('plan'),
    jumeau = $('jumeau'),
    gardeVue = $('gardeVue');
  const OUTILS = {
    bouger: 'Bouger',
    piquer: 'Piquer',
    marteau: 'Marteau',
    diapason: 'Diapason',
    parler: 'Parler',
  };
  const NOM_ETAGE = { T6: 'dans le dos, en T6', cou: 'dans le cou' };
  // Les parties de la tranche, telles que le moteur les nomme.
  const FAISCEAU = {
    arriere: 'cordon',
    cote: 'pyramidal',
    avantCote: 'spinothal',
    corne: 'corne',
  };
  const faisceau = (cellule) => {
    const [nom, s] = cellule.split('.');
    return s ? `${FAISCEAU[nom]}.${s}` : nom;
  };

  let jeu,
    carte = null, // le patient
    vue = '',
    outil = '',
    vise = '', // l’endroit sous les ciseaux
    peint = new Set(), // les parties de la tranche
    pose = null, // un geste fini, qui « prend » si on ne le reprend pas
    attente = 0;
  const niveau = () => jeu.niveau;
  const surface = () => (niveau().carte ? plan : patient);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Le patient ----------
  function poser(c) {
    clearTimeout(attente);
    carte = c;
    pose = null;
    vise = '';
    peint = new Set();
    $('lu').className = '';
    jeu.dire('');
    jeu.boutons([]);
    const n = c.notion,
      v = niveau();
    // Rappelé pour le même patient quand l’aide change pendant la pause : seule l’aide change.
    const nouveau = !c.s;
    c.s ??= n.cote ?? auHasard(LESION.COTES);
    if (v.garde) {
      poserGarde();
      return;
    }
    if (nouveau) tirer(c, n, v);
    // Sans aide, on ne voit que ce que l’on a cherché. Sinon, tout est déjà examiné.
    c.vus = new Set(c.cran < 2 || c.reprise ? c.cles : []);
    for (const p of c.points) p.vu = Boolean(c.reprise);
    $('lu').textContent = jeu.lier(c.plainte);
    if (c.cran < 2 || c.reprise) couper();
    else examiner();
  }
  function tirer(c, n, v) {
    c.cadre = n.cadre ?? Object.keys(v.cadres)[0];
    const cadre = v.cadres[c.cadre];
    c.points = FIGURES.points(c.cadre, c.s, cadre.points);
    c.cles = [...new Set(c.points.flatMap((p) => p.cles))];
    if (n.parties) {
      c.parties = n
        .parties()
        .flatMap((p) => (p === 'centre' ? [p] : n.demi ? [`${p}.${c.s}`] : [`${p}.G`, `${p}.D`]));
      // À l’étage même de la lésion, une bande de peau ne tranche pas : on ne la compare jamais.
      c.cles = c.cles.filter((k) => !/\.t[67]\./.test(k));
      c.complet = LESION.examen(LESION.peinte(n.etage, c.parties.map(faisceau)));
    } else {
      c.lieu = n.lieu(c.s);
      c.lieux = cadre.lieux.map((x) => (c.cadre === 'corps' ? x : `${x}.${c.s}`));
      c.complet = LESION.examen(LESION.coupes(c.lieu));
    }
    c.examen = alleger(c);
    c.plainte = auHasard(n.plaintes(cotesMots[c.s]));
  }
  // Un même patient, avec moins de signes : jamais au point qu’un autre endroit devienne aussi probable.
  function alleger(c) {
    if (!c.franc || c.parties) return { ...c.complet };
    const autres = c.lieux
      .filter((x) => x !== c.lieu)
      .map((x) => LESION.examen(LESION.coupes(x)))
      .filter((e) => c.cles.some((k) => e[k] !== c.complet[k]));
    const ecart = (a, b) => c.points.filter((p) => p.cles.some((k) => a[k] !== b[k])).length;
    const peutManquer = (p) =>
      c.cadre !== 'corps' ||
      ['marteau', 'parler'].includes(p.outil) ||
      ['yeux', 'visage', 'pJoue'].includes(p.base);
    const bases = melanger([
      ...new Set(
        c.points
          .filter((p) => peutManquer(p) && p.cles.some((k) => c.complet[k]))
          .map((p) => p.base),
      ),
    ]);
    let e = { ...c.complet },
      reste = c.franc;
    for (const b of bases) {
      if (!reste) break;
      const f = { ...e };
      for (const p of c.points) if (p.base === b) for (const k of p.cles) f[k] = 0;
      const signes = c.points.filter((p) => p.cles.some((k) => f[k])).length;
      if (signes < 2 || autres.some((a) => ecart(f, a) - ecart(f, c.complet) < 2)) continue;
      e = f;
      reste--;
    }
    return e;
  }
  const memePatient = (e) => carte.cles.every((k) => e[k] === carte.complet[k]);

  function cesser() {
    clearTimeout(attente);
    pose = null;
    carte = null;
    vue = '';
  }

  // ---------- Les dessins ----------
  function montrer(nom) {
    vue = nom;
    vues.dataset.vue = nom;
    vues.dataset.plan = niveau().carte ?? '';
    $('scene').dataset.vue = nom;
  }
  const cadrer = (svg, boite) =>
    svg.setAttribute('viewBox', boite.map((v) => +v.toFixed(1)).join(' '));
  function dessinerPatient(fils = false, e = carte.examen) {
    const { cadre, s, vus } = carte;
    cadrer(patient, FIGURES.TAILLES[cadre]);
    patient.classList.toggle('transparent', fils);
    patient.innerHTML =
      FIGURES.patient(cadre, s, e, (k) => vus.has(k), {
        fils,
        mince: carte.lieu !== 'diffus.racines',
      }) +
      `<g class="aToucher">${
        vue === 'examen'
          ? carte.points
              .filter((p) => p.outil === outil && !p.vu)
              .map(
                (p) => `<circle cx="${p.x}" cy="${p.y}" r="${carte.cadre === 'corps' ? 2.6 : 4}"/>`,
              )
              .join('')
          : ''
      }</g>`;
  }
  // Les endroits où l’on peut couper, sur le patient ou sur la carte.
  function dessinerLieux(classes = {}) {
    const c = carte,
      genre = niveau().carte ?? c.cadre;
    c.places = c.lieux.map((id) => {
      const [x, y] = FIGURES.lieu(genre, c.s, id);
      return { id, x, y };
    });
    const r = niveau().carte ? 6 : c.cadre === 'corps' ? 3.4 : 5;
    const ronds = c.places
      .map(
        ({ id, x, y }) =>
          `<circle class="place ${classes[id] ?? ''}" data-lieu="${id}" cx="${x}" cy="${y}" r="${r}"/>${
            classes[id] === 'juste' || classes[id] === 'faux'
              ? `<path class="marque ${classes[id]}" transform="translate(${x} ${y}) scale(${r / 6})" d="${classes[id] === 'juste' ? 'M-3 .2-.8 2.6 3.4-2.6' : 'M-2.6-2.6 2.6 2.6M2.6-2.6-2.6 2.6'}"/>`
              : ''
          }`,
      )
      .join('');
    return `<g class="places">${ronds}</g>`;
  }
  const CISEAUX =
    '<g id="ciseaux" class="cache"><circle class="cible" r="8"/><circle class="prend" r="8" pathLength="100"/><path class="lame" d="M-4.6 5.2 3.4-6M4.6 5.2-3.4-6"/><circle class="anse" cx="-6" cy="7.6" r="2.7"/><circle class="anse" cx="6" cy="7.6" r="2.7"/></g>';
  function dessinerCoupe(classes = {}, avecCiseaux = true) {
    const v = niveau();
    dessinerPatient(!v.carte);
    if (v.carte === 'tranche') {
      cadrer(plan, FIGURES.TAILLES.carte);
      plan.innerHTML =
        FIGURES.carte('tranche') +
        '<circle class="prend" id="prendTranche" cx="100" cy="101" r="88" pathLength="100"/>';
      colorierTranche(classes);
      return;
    }
    const svg = surface();
    if (v.carte) {
      cadrer(plan, FIGURES.TAILLES.carte);
      plan.innerHTML = FIGURES.carte(v.carte, carte.cran < 2);
    }
    svg.insertAdjacentHTML('beforeend', dessinerLieux(classes) + (avecCiseaux ? CISEAUX : ''));
    if (v.carte === 'cerveau')
      for (const [id, classe] of Object.entries(classes))
        plan.querySelector(`[data-lieu="${id}"].territoire`)?.classList.add(classe);
    svg.querySelector('.places').classList.toggle('finie', !avecCiseaux);
  }
  function colorierTranche(classes = {}) {
    for (const x of plan.querySelectorAll('[data-cellule]')) {
      const id = x.dataset.cellule;
      x.classList.toggle('peinte', peint.has(id));
      x.classList.toggle('guide', !!classes.guide?.includes(id) && !peint.has(id));
      x.classList.toggle('juste', !!classes.juste?.includes(id));
    }
  }

  // ---------- Examiner ----------
  const boutonsExamen = () => {
    jeu.boutons(
      [
        ...niveau().outils.map((id) => ({ id, nom: OUTILS[id] })),
        { id: 'couper', nom: niveau().carte === 'tranche' ? 'Peindre' : 'Couper', genre: 'geste' },
      ],
      (id) => (id === 'couper' ? couper() : prendre(id)),
    );
    prendre(outil && niveau().outils.includes(outil) ? outil : niveau().outils[0]);
  };
  function examiner() {
    montrer('examen');
    jeu.demander('Examine ton patient');
    boutonsExamen();
  }
  function prendre(id) {
    outil = id;
    for (const b of $('reponses').children)
      b.setAttribute('aria-pressed', String(b.dataset.id === id));
    $('scene').dataset.outil = id;
    dessinerPatient();
  }
  function tester(p) {
    const e = carte.examen;
    p.vu = true;
    for (const k of p.cles) carte.vus.add(k);
    dessinerPatient();
    $('lu').textContent = jeu.lier(direSigne(p, e, carte.cadre !== 'corps'));
    animer(p, e);
    const mal = p.cles.some((k) => e[k]),
      t = jeu.audio.currentTime + 0.01,
      degre = { bouger: 0, piquer: 4, marteau: 2, diapason: 7, parler: 5 }[p.outil];
    // Un signe : une note basse et mate. Normal : la note claire. On l’entend sans que ce soit une faute.
    jeu.musique.synth(
      mal ? 'sub' : 'bell',
      scaleNote(banque(), degre) + (mal ? 0 : 24),
      t,
      0.22,
      mal ? 0.16 : 0.06,
      'fx',
      5000,
      false,
    );
  }
  function animer(p, e) {
    const anneau = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
    anneau.setAttribute('class', `touche ${p.outil}`);
    anneau.setAttribute('cx', p.x);
    anneau.setAttribute('cy', p.y);
    anneau.setAttribute('r', carte.cadre === 'corps' ? 5 : 8);
    patient.append(anneau);
    if (calme || !p.joint) return;
    const g = patient.querySelector(`[data-joint="${p.joint}"]`);
    if (!g) return;
    const v = p.cles.map((k) => e[k]).find(Boolean) || 0,
      c = p.joint.endsWith('.D') ? 1 : -1; // sur un bras droit, le dessin est déjà retourné
    const base = p.joint.split('.')[0];
    let angle, duree;
    if (p.outil === 'marteau') {
      angle = (v < 0 ? 0 : v > 0 ? 26 : 9) * c;
      duree = v > 0 ? 380 : 260;
    } else {
      const ample = { bras: 26, jambe: 14, coude: 22, mollet: 16, main: 18, pied: 18 }[base] ?? 10;
      angle = (v === 'fatigue' ? ample * 0.6 : v ? 2.4 : ample) * c;
      duree = v && v !== 'fatigue' ? 420 : 560;
    }
    if (!angle) return;
    const r = (a) => ({ transform: `rotate(${a}deg)` });
    g.animate(
      Math.abs(angle) < 3
        ? [r(0), r(angle), r(-angle / 2), r(angle), r(0)]
        : [r(0), r(angle), r(angle * 0.9), r(0)],
      { duration: duree, easing: 'ease-out' },
    );
  }

  // ---------- Couper ----------
  function couper() {
    const v = niveau(),
      c = carte;
    pose = null;
    vise = '';
    montrer('couper');
    if (v.carte === 'tranche') jeu.demander(`Peins la lésion, ${NOM_ETAGE[c.notion.etage]}`);
    else
      jeu.demander(
        v.carte === 'cerveau' || v.carte === 'tronc' ? 'Où est la lésion ?' : 'Où ça coupe ?',
      );
    const guide = c.cran === 0;
    dessinerCoupe(
      !guide
        ? {}
        : c.parties
          ? { guide: c.parties.filter((p) => p !== 'corne.G' && p !== 'corne.D') }
          : { [c.lieu]: 'guide' },
    );
    $('lu').textContent = jeu.lier(c.plainte);
    if (c.cran === 0 && jeu.partie.rang < 3 && !c.reprise)
      jeu.dire(
        v.carte === 'tranche'
          ? 'Passe le doigt sur les parties abîmées, puis lève-le.'
          : 'Glisse les ciseaux sur un rond, puis lâche.',
      );
    jeu.boutons(
      c.cran < 2 ? [] : [{ id: 'examiner', nom: 'Examiner encore', genre: 'geste' }],
      examiner,
    );
  }
  function viser(id) {
    if (!id || (id === vise && !pose)) return;
    vise = id;
    pose = null;
    const p = carte.places.find((x) => x.id === id),
      s = surface().querySelector('#ciseaux'),
      k = niveau().carte ? 1 : carte.cadre === 'corps' ? 0.62 : 0.9;
    s.setAttribute('transform', `translate(${p.x} ${p.y}) scale(${k})`);
    s.classList.remove('cache');
    s.querySelector('.prend').style.strokeDasharray = '0 100';
    $('lu').textContent = jeu.lier(majuscule(nomLieu(id)));
  }
  function juger() {
    const c = carte;
    let e, meme;
    if (c.parties) {
      e = LESION.examen(LESION.peinte(c.notion.etage, [...peint].map(faisceau)));
      meme = memePatient(e);
    } else {
      e = LESION.examen(LESION.coupes(vise));
      meme = vise === c.lieu || memePatient(e);
    }
    if (meme) gagner();
    else rater(e);
  }
  function gagner() {
    const c = carte;
    for (const k of c.cles) c.vus.add(k);
    c.examen = c.complet;
    jeu.boutons([]);
    montrer('couper');
    if (c.parties) dessinerCoupe({ juste: [...peint] }, false);
    else dessinerCoupe({ [vise]: 'juste' }, false);
    $('lu').textContent = jeu.lier(c.notion.nom);
    $('lu').className = 'oui';
    jeu.juste(c.notion.phrase(cotesMots[c.s]));
  }
  function rater(e) {
    const c = carte,
      manque = c.cles
        .filter((k) => c.examen[k] === c.complet[k] && e[k] !== c.examen[k])
        .sort((a, b) => poidsDe(b) - poidsDe(a)),
      cle = manque[0] ?? c.cles.find((k) => e[k] !== c.complet[k]);
    const point = c.points.find((p) => p.cles.includes(cle));
    for (const k of point.cles) c.vus.add(k);
    point.vu = true;
    const phrase = `${c.parties ? 'Avec cette lésion' : `Si c’était ${nomLieu(vise)}`}, ${direEcart(cle, c.examen[cle], e[cle], c.cadre !== 'corps', point.base)}${conseil()}`;
    if (jeu.reprise(`✗ ${phrase}`)) {
      comparer(e, point, cle);
      jeu.boutons([{ id: 'reessayer', nom: 'Réessayer' }], () => {
        // Au second essai, tout est examiné : il ne reste qu’à raisonner.
        for (const k of c.cles) c.vus.add(k);
        for (const p of c.points) p.vu = true;
        jeu.dire('');
        peint = new Set();
        couper();
      });
      return;
    }
    for (const k of c.cles) c.vus.add(k);
    c.examen = c.complet;
    jeu.boutons([]);
    montrer('couper');
    if (c.parties) {
      peint = new Set(c.parties);
      dessinerCoupe({ juste: c.parties }, false);
    } else dessinerCoupe({ [c.lieu]: 'juste', [vise]: 'faux' }, false);
    $('lu').textContent = jeu.lier(c.notion.nom);
    $('lu').className = 'non';
    jeu.faux(c.notion.phrase(cotesMots[c.s]));
  }
  // Le mauvais côté : la règle du croisement vaut mieux que le détail du signe.
  function conseil() {
    const c = carte;
    if (c.parties || !/\.[GD]$/.test(c.lieu) || c.cadre !== 'corps') return '';
    const oppose = c.lieu.replace(/.$/, (s) => LESION.autre(s));
    if (vise !== oppose) return '';
    return /^(cortex|anterieure|sylvien|posterieure|capsule|thalamus)/.test(vise)
      ? ' Le cerveau commande l’autre côté.'
      : ' Ici, c’est le même côté.';
  }

  // ---------- Les deux patients côte à côte ----------
  function comparer(e, signe, cle) {
    const c = carte,
      // Le tremblement se voit au bout de la main, pas au bras qui se lève.
      point = cle.startsWith('adresse') ? { x: cle.endsWith('D') ? 18 : 102, y: 124 } : signe;
    montrer('jumeaux');
    const vu = (k) => c.vus.has(k),
      [x0, y0, w, h] = FIGURES.TAILLES[c.cadre],
      large = c.cadre === 'corps' ? 92 : 124,
      haut = c.cadre === 'corps' ? 100 : 124,
      borne = (v, a, b) => Math.max(a, Math.min(b, v)),
      boite = [
        borne(point.x - large / 2, x0 - 4, x0 + w - large + 4),
        borne(point.y - haut / 2, y0 - 4, y0 + h - haut + 4),
        large,
        haut,
      ],
      r = c.cadre === 'corps' ? 11 : 14;
    const rond = `<circle class="difference" cx="${point.x}" cy="${point.y}" r="${r}"/>`;
    const dessin = (examen, mince) => FIGURES.patient(c.cadre, c.s, examen, vu, { mince }) + rond;
    for (const svg of [patient, jumeau]) {
      cadrer(svg, boite);
      svg.classList.remove('transparent');
    }
    patient.innerHTML = dessin(c.examen, c.lieu !== 'diffus.racines');
    jumeau.innerHTML = dessin(e, vise !== 'diffus.racines');
    $('lu').textContent = '';
  }

  // ---------- La garde ----------
  function poserGarde() {
    const c = carte,
      n = c.notion,
      calmes = melanger([...niveau().calmes]).slice(0, 3);
    const cas = (lieu, plus) => {
      const s = auHasard(LESION.COTES),
        id = /^(nerf|racine)\./.test(lieu) ? `${lieu}.${s}` : lieu;
      return { id, e: LESION.examen(LESION.coupes(id)), ...plus };
    };
    c.lieu ??= n.lieu(c.s);
    c.tuiles ??= melanger([
      { ...cas(c.lieu), urgent: true },
      ...calmes.map(([lieu, texte]) => cas(lieu, { texte })),
    ]);
    c.vus = new Set();
    c.cles = [];
    $('lu').textContent = '';
    jeu.demander('Lequel passe en premier ?');
    montrer('garde');
    gardeVue.innerHTML = c.tuiles
      .map(
        (t, i) =>
          `<button type="button" class="tuile ${t.urgent && c.cran === 0 ? 'guide' : ''}" data-i="${i}" aria-label="Patient ${i + 1}"><svg class="dessin" viewBox="${FIGURES.TAILLES.corps.join(' ')}">${FIGURES.patient('corps', 'G', t.e, (k) => !!t.e[k], { mince: t.id !== 'diffus.racines' })}</svg><b>${i + 1}</b></button>`,
      )
      .join('');
  }
  function choisirTuile(i) {
    const c = carte,
      t = c.tuiles[i],
      b = gardeVue.children[i];
    if (!t || b.classList.contains('faux')) return;
    if (!t.urgent) {
      b.classList.add('faux');
      const phrase = `${majuscule(t.texte)} : ce patient peut attendre.`;
      if (jeu.reprise(`✗ ${phrase}`)) return;
    }
    const bon = c.tuiles.findIndex((x) => x.urgent);
    gardeVue.children[bon].classList.add('juste');
    for (const x of gardeVue.children) x.classList.remove('guide');
    $('lu').textContent = jeu.lier(c.notion.nom);
    $('lu').className = t.urgent ? 'oui' : 'non';
    if (t.urgent) jeu.juste(c.notion.phrase());
    else jeu.faux(c.notion.phrase());
  }

  // ---------- Le doigt ----------
  const dansSVG = (svg, e) => {
    const m = svg.getScreenCTM()?.inverse();
    return m ? new DOMPoint(e.clientX, e.clientY).matrixTransform(m) : { x: 0, y: 0 };
  };
  const proche = (l, q, max) => {
    let mieux = null,
      d = max;
    for (const p of l) {
      const x = Math.hypot(p.x - q.x, p.y - q.y);
      if (x < d) [mieux, d] = [p, x];
    }
    return mieux;
  };
  let prise = null; // le doigt est posé
  // Au doigt, les ciseaux se tiennent un peu au-dessus, pour rester visibles.
  function sousLeDoigt(e) {
    const svg = surface(),
      q = dansSVG(svg, e);
    if (e.pointerType === 'touch') q.y -= 26 / (svg.getScreenCTM()?.a || 1);
    return q;
  }
  function toucherPatient(e, neuf) {
    const q = dansSVG(patient, e),
      p = proche(
        carte.points.filter((x) => x.outil === outil),
        q,
        carte.cadre === 'corps' ? 11 : 15,
      );
    if (!p || (!neuf && p === prise.dernier)) return;
    prise.dernier = p;
    if (neuf || !p.vu) tester(p);
  }
  function toucherTranche(e, neuf) {
    const x = document.elementFromPoint(e.clientX, e.clientY)?.closest?.('[data-cellule]');
    if (!x) return;
    const id = x.dataset.cellule;
    // Toucher une partie peinte l’efface, au lever du doigt ; glisser peint toujours.
    if (neuf && peint.has(id)) prise.efface = id;
    if (prise.efface === id) return;
    prise.efface = null;
    if (peint.has(id)) return;
    peint.add(id);
    colorierTranche(guideTranche());
  }
  const guideTranche = () =>
    carte.cran === 0 ? { guide: carte.parties.filter((p) => !p.startsWith('corne')) } : {};
  vues.addEventListener('pointerdown', (e) => {
    if (!jeu.libre() || (e.pointerType === 'mouse' && e.button)) return;
    if (vue === 'garde') {
      const b = e.target.closest('.tuile');
      if (b) choisirTuile(+b.dataset.i);
      return;
    }
    if (vue === 'jumeaux') return;
    const svg = vue === 'examen' ? patient : surface();
    if (!svg.contains(e.target) && e.target !== svg) {
      // Le patient reste à portée pendant qu’on cherche sur la carte : le toucher y ramène.
      if (vue === 'couper' && carte.cran === 2 && patient.contains(e.target)) examiner();
      return;
    }
    e.preventDefault();
    svg.setPointerCapture?.(e.pointerId);
    prise = { vue };
    pose = null;
    if (vue === 'examen') toucherPatient(e, true);
    else if (carte.parties) toucherTranche(e, true);
    else viser(proche(carte.places, sousLeDoigt(e), 60)?.id);
  });
  vues.addEventListener('pointermove', (e) => {
    if (!jeu.libre()) return;
    if (!prise) {
      // À la souris, les ciseaux suivent avant même le clic.
      if (vue === 'couper' && !carte.parties && !pose && e.pointerType === 'mouse')
        if (surface().contains(e.target)) viser(proche(carte.places, sousLeDoigt(e), 30)?.id);
      return;
    }
    if (prise.vue !== vue) return;
    if (vue === 'examen') toucherPatient(e, false);
    else if (vue !== 'couper') return;
    else if (carte.parties) toucherTranche(e, false);
    else viser(proche(carte.places, sousLeDoigt(e), 60)?.id);
  });
  function lacher(e) {
    const a = prise;
    prise = null;
    if (!a || a.vue !== vue || vue !== 'couper' || !jeu.libre() || e.type === 'pointercancel')
      return;
    if (a.efface && peint.delete(a.efface)) colorierTranche(guideTranche());
    armer();
  }
  vues.addEventListener('pointerup', lacher);
  vues.addEventListener('pointercancel', lacher);
  // L’anneau se referme : tant qu’il tourne, on peut encore changer d’avis.
  function armer() {
    if (carte.parties ? !peint.size : !vise) return;
    pose = { t: performance.now(), duree: carte.parties ? 1500 : 650 };
    requestAnimationFrame(fermer);
  }
  function fermer() {
    if (!pose) return dessinerAnneau(0);
    if (jeu.enPause) {
      pose.t = performance.now() - (pose.fait ?? 0) * pose.duree;
      requestAnimationFrame(fermer);
      return;
    }
    if (!jeu.libre() || vue !== 'couper') {
      pose = null;
      return;
    }
    pose.fait = Math.min(1, (performance.now() - pose.t) / pose.duree);
    dessinerAnneau(pose.fait);
    if (pose.fait < 1) requestAnimationFrame(fermer);
    else {
      pose = null;
      juger();
    }
  }
  function dessinerAnneau(part) {
    const x = plan.querySelector('#prendTranche') ?? surface().querySelector('#ciseaux .prend');
    if (x) x.style.strokeDasharray = `${(part * 100).toFixed(1)} 100`;
  }
  gardeVue.addEventListener('click', (e) => {
    const b = e.target.closest('.tuile');
    if (e.detail === 0 && b && jeu.libre()) choisirTuile(+b.dataset.i);
  });

  // ---------- Musique ----------
  // Chaque membre joue sa partie ; celui dont le fil est coupé se tait, dès qu’on l’a découvert.
  const banque = () => morceauxLesion[niveau().morceau ?? 0];
  const VOIX = ['tete', 'brasG', 'brasD', 'jambeG', 'jambeD'];
  const DE_LA_TETE = /^(visage|oeil|champ|voix|parole|neglige)/;
  const DU_BRAS = new Set([
    ...['epaule', 'coude', 'triceps', 'poignet', 'doigtsLeve', 'serrer', 'ecarter', 'pouce'],
    ...['bicipital', 'tricipital', 'styloradial', 'ulnopronateur', 'avantBrasDehors'],
    ...['avantBrasDedans', 'poucePaume', 'pouceDos', 'majeurPaume', 'majeurDos'],
    ...['petitDoigt', 'dosMainDedans'],
  ]);
  function voixDe(cle) {
    if (DE_LA_TETE.test(cle)) return 'tete';
    const [genre, nom, s] = cle.split('.');
    if (genre === 'adresse') return `bras${nom}`;
    if (genre === 'babinski') return `jambe${nom}`;
    if (/^(t\d|cou|selle)/.test(nom)) return '';
    return `${DU_BRAS.has(nom) ? 'bras' : 'jambe'}${s}`;
  }
  let pas = 0,
    prochain = 0,
    partieEnCours = null;
  function muettes() {
    const l = new Set();
    if (!carte || carte.etat === 'juste' || carte.tuiles) return l;
    for (const k of carte.vus) if (carte.examen[k]) l.add(voixDe(k));
    return l;
  }
  function horlogePropre(t) {
    const b = banque(),
      duree = 15 / b.bpm;
    if (partieEnCours !== jeu.partie || prochain < t - 0.5) {
      if (partieEnCours !== jeu.partie) pas = 0;
      partieEnCours = jeu.partie;
      pas = Math.ceil(pas / 16) * 16;
      prochain = t + 0.1;
    }
    while (prochain < t + 0.12) {
      jouerPas(b, pas++, Math.max(t, prochain), duree);
      prochain += duree;
    }
  }
  function jouerPas(b, n, t, duree) {
    const m = jeu.musique,
      i = n % 16,
      mesure = Math.floor(n / 16),
      degre = b.accords[mesure % b.accords.length],
      tues = muettes(),
      joue = (v) => !tues.has(v),
      plein = carte?.etat === 'juste' || jeu.partie?.serie >= 4,
      note = (c, plus = 0) => scaleNote(b, degre + stepDegree(c)) + plus;
    if (i === 0) {
      const accord = [0, 2, 4].map((d) => 55 + ((scaleNote(b, degre + d) - 55 + 48) % 12));
      m.setPad(accord, 0.04, t);
    }
    if (joue('jambeD') && b.jambeD[i] === 'x') m.kick(t, 0.46);
    if (joue('jambeG') && isNote(b.jambeG.motif[i]))
      m.synth(b.jambeG.son, note(b.jambeG.motif[i], -12), t, duree * 2.4, 0.17, 'bass', 1500);
    if (joue('brasD')) {
      if (b.brasD.claque[i] === 'x') m.snare(t, 0.12);
      if (b.brasD.charley[i] === 'x' || (plein && i % 2 === 0)) m.hit(t, 6800, 0.05, 0.035);
    }
    if (joue('brasG') && isNote(b.brasG.motif[i]))
      m.synth(b.brasG.son, note(b.brasG.motif[i], 12), t, duree * 1.6, 0.055, 'lead', 3800, true);
    if (joue('tete')) {
      const chant = b.tete.motifs[mesure % b.tete.motifs.length];
      if (isNote(chant[i]) && (plein || mesure % 8 < 6))
        m.synth(
          b.tete.son,
          note(chant[i], plein ? 24 : 12),
          t,
          duree * 3.4,
          0.06,
          'lead',
          5000,
          true,
        );
    }
  }

  // ---------- Départ ----------
  jeu = creerJeu({
    cle: 'la-lesion',
    nom: 'La lésion',
    unite: 'Lésions',
    niveaux: NIVEAUX,
    morceaux: morceauxLesion,
    matiere: () => 'neuro',
    poser,
    cesser,
    horlogePropre,
    ranger: () => {
      // Sur l’écran de départ, un patient en bonne santé, ses fils visibles.
      vues.dataset.vue = 'accueil';
      $('scene').dataset.vue = 'accueil';
      $('lu').textContent = '';
      plan.innerHTML = jumeau.innerHTML = gardeVue.innerHTML = '';
      cadrer(patient, FIGURES.TAILLES.corps);
      patient.classList.add('transparent');
      patient.innerHTML = FIGURES.patient('corps', 'G', LESION.examen([]), () => false, {
        fils: true,
      });
    },
    carteDite: (c) =>
      `${c.notion.nom}, ${c.lieu ?? `${c.notion.etage} ${c.parties}`}${c.plainte ? `, « ${c.plainte} »` : ''}`,
    mots: {
      franc: 'Les prochains patients auront tous leurs signes.',
      fin: 'Les prochains patients auront moins de signes.',
      monte: 'Les patients ont de moins en moins de signes.',
      su: 'sue',
      sus: 'sues',
    },
  });

  // Au clavier : les flèches passent d’un endroit à l’autre, Entrée examine ou coupe.
  jeu.auClavier((e) => {
    const sens = {
        ArrowLeft: [-1, 0],
        ArrowRight: [1, 0],
        ArrowUp: [0, -1],
        ArrowDown: [0, 1],
      }[e.key],
      entree = e.key === 'Enter' && document.activeElement?.tagName !== 'BUTTON';
    if (!jeu.libre()) return false;
    if (vue === 'jumeaux') {
      if (entree && !e.repeat) jeu.repondre($('reponses').firstElementChild);
      return entree;
    }
    if (vue === 'garde') {
      if (/^[1-4]$/.test(e.key)) choisirTuile(e.key - 1);
      if (!sens) return /^[1-4]$/.test(e.key);
      const l = [...gardeVue.children],
        i = l.indexOf(document.activeElement);
      l[i < 0 ? 0 : (i + (sens[0] || 2 * sens[1]) + 4) % 4].focus();
      return true;
    }
    if (!sens && !entree) return false;
    if (sens) document.activeElement?.blur?.();
    const cellules = carte.parties && vue === 'couper',
      l =
        vue === 'examen'
          ? carte.points.filter((p) => p.outil === outil)
          : cellules
            ? [...plan.querySelectorAll('[data-cellule]')].map((x) => {
                const r = x.getBBox(),
                  s = /\.G$/.test(x.dataset.cellule) ? 200 - r.x - r.width / 2 : r.x + r.width / 2;
                return { id: x.dataset.cellule, x: s, y: r.y + r.height / 2 };
              })
            : carte.places;
    let ici = l.find((p) => p.id === carte.curseur) ?? null;
    if (sens) {
      // Le plus proche dans la direction demandée.
      const suite = !ici
        ? l[0]
        : l
            .filter((p) => p !== ici && (p.x - ici.x) * sens[0] + (p.y - ici.y) * sens[1] > 0.5)
            .map((p) => {
              const a = (p.x - ici.x) * sens[0] + (p.y - ici.y) * sens[1],
                b = Math.abs((p.x - ici.x) * sens[1] - (p.y - ici.y) * sens[0]);
              return [a + 2.2 * b, p];
            })
            .sort((a, b) => a[0] - b[0])[0]?.[1];
      if (!suite) return true;
      ici = suite;
      carte.curseur = ici.id;
      if (vue === 'couper' && !cellules) viser(ici.id);
      else {
        const svg = vue === 'examen' ? patient : plan;
        svg.querySelector('.curseur')?.remove();
        svg.insertAdjacentHTML(
          'beforeend',
          `<circle class="curseur" cx="${ici.x}" cy="${ici.y}" r="${carte.cadre === 'corps' && !cellules ? 6 : 9}"/>`,
        );
      }
      return true;
    }
    if (!ici) return true;
    if (vue === 'examen') tester(ici);
    else if (cellules) {
      if (peint.has(ici.id)) peint.delete(ici.id);
      else peint.add(ici.id);
      colorierTranche(guideTranche());
      armer();
    } else armer();
    return true;
  });

  jeu.accueillir();
  // Pour les contrôles automatiques.
  globalThis.laLesion = {
    jeu,
    carte: () => carte,
    vue: () => vue,
    outil: () => outil,
    surface,
    peint: () => peint,
  };
}
