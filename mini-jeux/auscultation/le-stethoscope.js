'use strict';

// Le stéthoscope : on promène le pavillon sur le patient, on peint le bruit sur la boucle du battement, puis
// on nomme. Chaque patient est calculé (sons.js, cas.js) ; les tout derniers de quelques niveaux sont de vrais
// enfants (vrais.js). Rien n’est écrit d’avance : c’est l’oreille qui répond.
//
// Un patient passe par des « gestes », dans l’ordre donné par le niveau : ou, quand, qui, grave, renforce,
// garde. Une première erreur de geste ne coûte rien. Une deuxième compte, mais on continue à partir de la
// bonne réponse.
{
  const $ = (id) => document.getElementById(id);
  const auHasard = (l) => l[Math.floor(Math.random() * l.length)];
  const scene = $('scene'),
    corps = $('corps'),
    boucle = $('boucle'),
    organe = $('organe'),
    toile = $('toile');
  // Un vrai mélange : trier au hasard laisse souvent le dernier à la même place.
  function melanger(l) {
    for (let i = l.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [l[i], l[j]] = [l[j], l[i]];
    }
    return l;
  }
  const minuscule = (t) => (/^(B\d|L’|Shunt)/.test(t) ? t : t[0].toLowerCase() + t.slice(1));

  let jeu,
    carte = null, // le patient, tel que la partie le connaît
    voix = null, // ce qu’on entend
    geste = '', // le geste attendu ; vide quand rien n’est attendu
    vue = 'face',
    attente = 0,
    pose = null, // le pavillon ou la peinture, qui « prend » si on ne la touche plus
    rythme = null,
    tuiles = null; // les quatre patients de La garde

  // ---------- Sans casque ----------
  const cleCasque = 'edn-sprint-mini-le-stethoscope-casque';
  let hautParleur = false;
  try {
    hautParleur = localStorage.getItem(cleCasque) === '0';
  } catch {}
  function direCasque() {
    $('casque').setAttribute('aria-pressed', String(!hautParleur));
    $('casque').querySelector('span').textContent = hautParleur
      ? 'Sans casque : graves remontés'
      : 'Au casque';
  }
  $('casque').onclick = () => {
    hautParleur = !hautParleur;
    try {
      localStorage.setItem(cleCasque, hautParleur ? '0' : '1');
    } catch {}
    direCasque();
  };
  direCasque();

  // ---------- Le patient ----------
  const notion = () => carte.notion;
  const niveau = () => jeu.niveau;
  function gestesDe({ notion: n, vrai }) {
    const v = niveau(),
      l = (vrai && (n.seulementVrai ? n.gestes : v.gestesVrais)) || n.gestes || v.gestes;
    if (n.rien && v.rien) return l.slice(0, 1);
    return l.filter((g) => (g !== 'renforce' || n.renforce) && (g !== 'quand' || n.quand || vrai));
  }
  function poser(c) {
    clearTimeout(attente);
    carte = c;
    geste = '';
    c.rang = -1;
    c.rate = false;
    c.constats = [];
    c.gestes = gestesDe(c);
    vue = niveau().vue ?? 'face';
    $('lu').textContent = '';
    $('lu').className = '';
    jeu.demander('');
    jeu.dire('');
    jeu.boutons([]);
    $('outilsPatient').hidden = true;
    $('gardeVue').hidden = true;
    organe.innerHTML = '';
    corps.querySelector('#doigt').style.opacity = 0;
    habillerCorps();
    placer(50, 62);
    pavillon.classList.remove('juste', 'loin');
    montrer('corps');
    // Le son se fabrique en un dixième de seconde, trois sur un téléphone : la scène s’affiche avant.
    attente = setTimeout(() => {
      if (carte !== c) return;
      ECOUTE.brancher(jeu.audio);
      ECOUTE.couper(jeu.muet);
      if (c.gestes[0] === 'garde') preparerGarde();
      else {
        c.p = c.vrai ?? fabriquer(c.notion);
        voix = ECOUTE.voix(c.p);
        const m = c.gestes[0] === 'ou' ? { x: 50, y: 62 } : meilleur();
        placer(m.x, m.y);
        voix.jouer();
      }
      avancer();
    }, 30);
  }
  function fabriquer(n) {
    let nom = auHasard([n.cas].flat());
    if (niveau().id === 'enfant' && n.rien) nom = 'coeur.enfant';
    const [groupe, cle] = nom.split('.');
    carte.graine = Math.floor(Math.random() * 1e9);
    const p = ECOUTE.calculer(CAS[groupe][cle], carte.graine, { franc: carte.franc, hautParleur });
    // Au premier niveau, c’est le bruit dont on parle qui se colore.
    if (n.id === 'b1') p.couches[0].anormal = true;
    if (n.id === 'b2') p.couches[1].anormal = p.couches[2].anormal = true;
    return p;
  }
  function cesser() {
    clearTimeout(attente);
    pose = rythme = null;
    voix?.arreter();
    tuiles?.forEach((t) => t.voix.arreter());
    tuiles = voix = carte = null;
    geste = '';
  }

  // ---------- D’un geste au suivant ----------
  function avancer() {
    const c = carte;
    pose = null;
    c.rang++;
    geste = '';
    // Ce qu’on sait déjà du patient reste écrit : c’est de là que vient le nom.
    $('lu').textContent = c.constats.join(' · ');
    const g = c.gestes[c.rang];
    if (!g) {
      conclure();
      return;
    }
    gestes[g]();
    geste = g;
  }
  const plusTard = (ms) => {
    const c = carte;
    geste = '';
    clearTimeout(attente);
    attente = setTimeout(() => carte === c && !c.etat && reprendreApresPause(avancer), ms);
  };
  // En pause, le temps s’arrête aussi.
  function reprendreApresPause(f) {
    if (!jeu.enPause) f();
    else attente = setTimeout(() => reprendreApresPause(f), 120);
  }
  function trouve(constat) {
    if (constat) carte.constats.push(constat);
    if (carte.rang < carte.gestes.length - 1) {
      jeu.musique.sfx('reveal', carte.rang + 1);
      jeu.dire('');
    }
    plusTard(520);
  }
  // Rend vrai si l’erreur était la première, donc sans conséquence.
  function rater(phrase, correction) {
    if (jeu.reprise(phrase)) return true;
    carte.rate = true;
    jeu.musique.sfx('miss');
    jeu.dire(`✗ ${correction ?? phrase}`, 'non');
    return false;
  }
  function conclure() {
    const n = notion(),
      juste = !carte.rate;
    $('outilsPatient').hidden = true;
    $('lu').textContent = carte.constats.join(' · ');
    jeu.demander(n.nom);
    voix.effet('apnee', false);
    voix.effet('toux', false);
    if (n.seulementVrai) {
      montrer('boucle');
      dessinerBoucle(true);
    } else {
      const f = CORPS.dessins[n.dessin ?? (n.id.startsWith('garde') ? sansGarde(n.id) : n.id)];
      // De dos, le dessin se retourne aussi : la droite du patient reste du même côté.
      const poumons = carte.p.type === 'poumon';
      organe.innerHTML = `<g class="${poumons && vue === 'dos' ? 'miroir' : ''}">${f(carte.p.reglages)}</g>`;
      if (poumons)
        organe.innerHTML += ['droite', 'gauche']
          .map(
            (c, i) =>
              `<text class="cote" x="${(i === 1) === (vue === 'dos') ? 12 : 188}" y="52" text-anchor="middle">${c}</text>`,
          )
          .join('');
      montrer('organe');
    }
    if (juste) {
      jeu.juste(n.dit);
      accompagner();
    } else jeu.faux(n.dit);
  }
  const sansGarde = (id) => id.slice(5).replace(/^./, (x) => x.toLowerCase());

  // ---------- Où ? ----------
  // Les endroits justes : { x, y, r }, dans le corps tel qu’on le voit.
  function cibles() {
    const n = notion(),
      { p } = carte,
      r = p.reglages;
    if (p.site) return [{ ...foyer(p.site), r: 13 }];
    if (n.ici) return n.ici.map(([x, y, r]) => ({ x, y, r }));
    if (n.zone) return [{ ...foyer(r.souffles[0].ou), r: 9 }];
    if (n.gorge) return [{ x: 50, y: 22, r: 14 }];
    if (n.dos) return [{ x: 50, y: 58, r: 12 }];
    if (n.cote) {
      const l = {
        gauche: ['sommetG', 'milieuG', 'baseG'],
        droite: ['sommetD', 'milieuD', 'baseD'],
      };
      return (l[r.atteint] ?? [r.atteint]).map((z) => {
        const [[x, y]] = CAS.zones[z];
        return { x: vue === 'face' ? 100 - x : x, y, r: 11 };
      });
    }
    return (n.ou ?? []).map((f) => ({ ...foyer(f), r: f === 'mitral' ? 11 : 10 }));
  }
  const foyer = (f) => CAS.foyers[f];
  // L’endroit où écouter pour la suite.
  function meilleur() {
    const n = notion(),
      { p } = carte;
    if (['pneumonie', 'epanchement', 'pneumothorax'].includes(n.id) || p.site || n.ou || n.ici)
      return cibles()[0];
    if (n.zone || n.gorge || n.dos || n.cote) return cibles().at(n.cote ? -1 : 0);
    if (p.type === 'poumon') {
      const z = { tout: 'milieuG', bases: 'baseG' }[p.reglages.atteint] ?? p.reglages.atteint,
        [[x, y]] = CAS.zones[z] ?? CAS.zones.milieuG;
      return { x: vue === 'face' ? 100 - x : x, y };
    }
    return { x: 60, y: 66 };
  }
  const loin = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
  function bienPose(q) {
    const n = notion();
    if (n.rien || (!n.cote && !cibles().length)) return false;
    if (!!n.dos !== (vue === 'dos') && niveau().retourner) return false;
    if (n.cote) {
      const x = vue === 'face' ? 100 - q.x : q.x;
      return CAS.champ(x, q.y) > 0.3 && CAS.atteint(carte.p.reglages, x, q.y) > 0.4;
    }
    return cibles().some((c) => loin(c, q) <= c.r);
  }
  // Le constat, une fois le bon endroit trouvé.
  function nomDuLieu(q) {
    const n = notion();
    if (n.dos) return 'Dans le dos';
    if (n.gorge) return 'Au cou';
    if (n.cote) return `À ${q.x < 50 === (vue === 'dos') ? 'gauche' : 'droite'}`;
    if (n.id === 'goitre') return 'Sur la thyroïde';
    if (n.zone) return 'Sur une carotide';
    if (n.id === 'renale') return 'Près de l’ombilic';
    if (n.id === 'ileus') return 'Dans le ventre';
    if (carte.p.site) return foyer(carte.p.site).nom;
    const proche = n.ou.map(foyer).sort((a, b) => loin(a, q) - loin(b, q))[0];
    return proche.nom;
  }
  const gestes = {};
  gestes.ou = () => {
    const n = notion(),
      v = niveau();
    montrer('corps');
    jeu.demander(n.question ?? v.questionOu ?? 'Où l’entends-tu le plus fort ?');
    if (carte.cran === 0)
      dessinerCibles(
        // La cible éclairée est de l’autre côté : c’est le bouton « Retourner » qui s’allume.
        !!n.dos !== (vue === 'dos') && v.retourner ? [] : cibles(),
      );
    else if (carte.cran === 1 && !v.vue && v.id !== 'corps') dessinerFoyers();
    else dessinerCibles([]);
    const b = [];
    if (v.deuxCotes) b.push({ id: 'deux', nom: 'Des deux côtés', guide: diffus() });
    if (v.rien) b.push({ id: 'rien', nom: v.rien, guide: !!n.rien });
    for (const x of b) x.guide = x.guide && carte.cran === 0;
    jeu.boutons(b, (id) => geste === 'ou' && bilateral(id));
    outils(v.retourner ? ['retourner'] : []);
    if (carte.cran === 0 && carte.constats.length === 0) $('lu').textContent = conseil('ou');
  };
  const diffus = () => niveau().deuxCotes && !notion().rien && !notion().cote && !notion().gorge;
  const souris = matchMedia('(hover: hover) and (pointer: fine)').matches;
  const conseil = (g) =>
    ({
      ou: souris
        ? 'Promène le pavillon, clique là où il faut.'
        : 'Fais glisser le pavillon, lâche là où il faut.',
      quand:
        niveau().id === 'bruits'
          ? 'Trace d’un bout à l’autre du silence.'
          : 'Trace du début à la fin du bruit.',
      quandPoint: 'Touche l’instant, ou trace toute la durée.',
      garde: souris ? 'Survole-les, clique le plus grave.' : 'Écoute-les, lâche sur le plus grave.',
      percuter: 'Touche le dos pour percuter.',
    })[g];
  // « Des deux côtés » ou « rien d’anormal ».
  function bilateral(id) {
    const n = notion(),
      bon = id === 'rien' ? !!n.rien : diffus();
    pose = null;
    if (bon) {
      jeu.corriger(id);
      trouve(id === 'rien' ? '' : 'Des deux côtés');
      return;
    }
    const ici =
      id === 'rien' ? 'Il y a une anomalie : écoute partout.' : 'Compare encore les deux côtés.';
    if (rater(ici, solutionOu())) return;
    jeu.corriger(null, id);
    corrigerOu();
  }
  function solutionOu() {
    const n = notion();
    if (n.rien) return 'Rien d’anormal ici.';
    if (diffus()) return 'C’était des deux côtés.';
    const c = cibles()[0];
    return `C’était ici : ${minuscule(nomDuLieu(c))}.`;
  }
  function jugerOu() {
    if (geste !== 'ou') return;
    const q = { x: voix.lieu.x, y: voix.lieu.y },
      n = notion();
    pose = null;
    if (bienPose(q)) {
      pavillon.classList.add('juste');
      dessinerCibles([]);
      jeu.corriger();
      trouve(nomDuLieu(q));
      return;
    }
    if (rater(pourquoiPas(q), solutionOu())) return;
    corrigerOu();
  }
  function pourquoiPas(q) {
    const n = notion();
    if (n.rien) return 'Ici, tout est normal. Écoute encore.';
    if (n.id === 'coarctation' && vue === 'face') return 'Plus fort ailleurs : retourne l’enfant.';
    if (niveau().vue || niveau().id === 'corps') return 'Ici, tout est normal. Continue.';
    const m = (n.irradie ?? []).map(foyer).find((f) => loin(f, q) < 12);
    if (m) return `${m.nom} : il monte jusqu’ici, mais il est plus fort ailleurs.`;
    const f = Object.values(CAS.foyers).find((f) => loin(f, q) < 11);
    return `${f ? f.nom : 'Ici'} : c’est plus fort ailleurs.`;
  }
  function corrigerOu() {
    const n = notion();
    if (n.rien) jeu.corriger('rien');
    else if (diffus()) jeu.corriger('deux');
    else {
      jeu.corriger();
      if (niveau().retourner && !!n.dos !== (vue === 'dos')) retourner();
      const m = meilleur();
      placer(m.x, m.y, true);
      dessinerCibles(cibles(), 'juste');
    }
    carte.constats.push(n.rien ? '' : diffus() ? 'Des deux côtés' : nomDuLieu(meilleur()));
    carte.constats = carte.constats.filter(Boolean);
    plusTard(1500);
  }

  // ---------- Quand ? ----------
  // Sur la boucle, u vaut 0 à B1, 1 à B2, 2 au B1 suivant ; pour l’air, 0 à 1 l’inspiration, 1 à 2 l’expiration.
  // de, a : là où le bruit est vraiment ; debut, fin : ce qu’on accepte. « point » : un bruit bref.
  const MOMENTS = {
    systole: { de: 0, a: 1, debut: [-0.2, 0.2], fin: [0.8, 1.2], dit: 'de B1 à B2' },
    diastole: { de: 1, a: 2, debut: [0.8, 1.2], fin: [1.8, 2.2], dit: 'de B2 au B1 suivant' },
    meso: {
      de: 0.17,
      a: 0.92,
      debut: [-0.1, 0.5],
      fin: [0.6, 1.06],
      nom: 'Mésosystolique',
      dit: 'au milieu de la systole',
      court: true,
    },
    holo: {
      de: 0,
      a: 1,
      debut: [-0.2, 0.17],
      fin: [0.83, 1.2],
      nom: 'Holosystolique',
      dit: 'toute la systole, de B1 à B2',
    },
    proto: {
      de: 0.15,
      a: 0.68,
      debut: [-0.1, 0.42],
      fin: [0.3, 0.86],
      nom: 'Protosystolique',
      dit: 'le début de la systole',
    },
    tele: {
      de: 0.5,
      a: 1,
      debut: [0.24, 0.78],
      fin: [0.83, 1.2],
      nom: 'Télésystolique',
      dit: 'la fin de la systole, jusqu’à B2',
    },
    tardif: {
      de: 0.3,
      a: 1.1,
      debut: [-0.2, 0.55],
      fin: [0.75, 1.45],
      nom: 'Systolique',
      dit: 'la systole',
    },
    decroit: {
      de: 1,
      a: 1.8,
      debut: [0.85, 1.2],
      fin: [1.25, 2.1],
      nom: 'Diastolique',
      dit: 'la diastole, dès B2',
    },
    roulement: {
      de: 1.12,
      a: 2,
      debut: [0.93, 1.55],
      fin: [1.7, 2.2],
      nom: 'Diastolique',
      dit: 'la diastole, jusqu’à B1',
    },
    continu: { de: 0, a: 2, long: 1.45, nom: 'Continu', dit: 'tout le cycle' },
    deux: {
      de: 0,
      a: 2,
      partout: true,
      nom: 'Systolique et diastolique',
      dit: 'la systole et la diastole',
    },
    // Un vrai souffle : l’expert qui l’a écouté donne son nom, mais toute la systole est acceptée.
    reelHolo: { de: 0, a: 1, systole: true, nom: 'Holosystolique', dit: 'la systole, de B1 à B2' },
    reelMeso: { de: 0.1, a: 0.95, systole: true, nom: 'Mésosystolique', dit: 'la systole' },
    reelProto: { de: 0, a: 0.75, systole: true, nom: 'Protosystolique', dit: 'la systole' },
    // Un galop tombe à une distance fixe d’un bruit : sa place sur la boucle dépend de la vitesse du cœur.
    b3: { apres: 0.13, nom: 'Juste après B2', dit: 'juste après B2' },
    b4: { avant: 0.125, nom: 'Juste avant B1', dit: 'juste avant B1' },
    b2: { de: 0.93, a: 1.07, point: [0.84, 1.16], nom: 'Sur B2', dit: 'sur B2' },
    inspiration: {
      de: 0.08,
      a: 1,
      debut: [-0.25, 0.85],
      fin: [0.3, 1.3],
      nom: 'Inspiratoire',
      dit: 'l’inspiration',
    },
    expiration: {
      de: 1,
      a: 2,
      debut: [0.75, 1.8],
      fin: [1.25, 2.35],
      nom: 'Expiratoire',
      dit: 'l’expiration',
    },
    air: {
      de: 0,
      a: 2,
      partout: true,
      nom: 'Aux deux temps',
      dit: 'l’inspiration et l’expiration',
    },
  };
  function momentDe() {
    const m = MOMENTS[carte.p.quand ?? notion().quand];
    if (!m?.apres && !m?.avant) return m;
    const dia = moyenne(carte.p.battements, (b) => b.fin - b.b2),
      u = m.apres ? 1 + m.apres / dia : 2 - m.avant / dia,
      l = 0.05 / dia;
    return {
      ...m,
      de: u - 0.3 * l,
      a: u + l,
      point: m.apres ? [1.04, Math.min(1.82, u + 0.32)] : [Math.max(1.3, u - 0.24), 1.99],
    };
  }
  let part = 0.35, // la place de la systole (ou de l’inspiration) dans un tour
    finAir = 1, // là où l’expiration finit
    tourne = 0, // où commence la boucle : en haut, sauf au premier niveau
    peint = null; // [de, a] en tours
  const air = () => carte.p.type === 'poumon';
  const cycle = () => (air() ? 3 : 2);
  function tourDe(u) {
    const n = Math.floor(u / cycle());
    u -= n * cycle();
    const t =
      u <= 1
        ? u * part
        : u <= 2
          ? part + (u - 1) * (finAir - part)
          : finAir + (u - 2) * (1 - finAir);
    return n + t + tourne;
  }
  function uDe(t) {
    t -= tourne;
    const n = Math.floor(t);
    t -= n;
    const u =
      t <= part
        ? t / part
        : t <= finAir
          ? 1 + (t - part) / (finAir - part)
          : 2 + (t - finAir) / (1 - finAir || 1);
    return n * cycle() + u;
  }
  const moyenne = (l, f) => l.reduce((s, x) => s + f(x), 0) / l.length;
  // Le bruit anormal, moyenné sur tous les cycles.
  function forces(garder = () => true, n = 96) {
    const { p } = carte,
      somme = new Float32Array(n),
      nombre = new Float32Array(n),
      v = p.couches.map((c) => c.gain * p.force(c, voix.lieu.x, voix.lieu.y, vue)),
      dt = 1 / ECOUTE.COL;
    for (let i = 0; i < p.duree / dt; i++) {
      const u = air() ? ECOUTE.phaseAir(p, i * dt) : ECOUTE.phaseCoeur(p, i * dt);
      if (u === null) continue;
      let m = 0;
      p.couches.forEach(
        (c, k) =>
          (c.anormal || p.site) && garder(c) && (m = Math.max(m, v[k] * c.env[i % c.env.length])),
      );
      const j = Math.floor((((tourDe(u) % 1) + 1) % 1) * n) % n;
      somme[j] += m;
      nombre[j]++;
    }
    const l = Array.from(somme, (s, i) => (nombre[i] ? s / nombre[i] : 0)),
      haut = Math.max(...l, 1e-6);
    return l.map((x) => (x > 0.08 * haut ? (x / haut) ** 0.75 : 0));
  }
  function dessinerBoucle(corrige = false, m = corrige ? null : momentDe()) {
    const { p, cran } = carte,
      premier = niveau().id === 'bruits',
      noms = !premier || cran < 2 || corrige;
    if (air()) {
      const l = p.respiration,
        t = p.duree / l.length;
      part = moyenne(l, (c) => c.insp) / t;
      finAir = moyenne(l, (c) => c.fin - c.debut) / t;
      tourne = 0;
    } else {
      part = moyenne(p.battements, (b) => (b.b2 - b.b1) / (b.fin - b.b1));
      finAir = 1;
      if (!corrige) tourne = premier && cran ? Math.random() : 0;
    }
    const texte = (t, r, mot, plus = '') => {
        const [x, y] = CORPS.point(t, r);
        return `<text ${plus} x="${x}" y="${y}" text-anchor="middle" dominant-baseline="central">${mot}</text>`;
      },
      milieu = (a, b, mot) => texte(tourDe((a + b) / 2), 24, mot, 'class="nomTemps"');
    let h = `<path class="piste" d="${CORPS.secteur(0, 1)}"/><path class="temps" d="${CORPS.secteur(tourDe(0), tourDe(1))}"/>`;
    if (air()) {
      h += `<path class="temps" style="opacity:.55" d="${CORPS.secteur(tourDe(1), tourDe(1.999))}"/>`;
      h += milieu(0, 1, 'inspiration') + milieu(1, 2, 'expiration');
    }
    if (m && cran === 0)
      h += `<path class="guide" d="${CORPS.secteur(tourDe(m.de), tourDe(m.a))}"/>`;
    if (!air()) {
      const absent = corrige && notion().grave === 'b2';
      h += `<g class="marque"><path d="${CORPS.trait(tourDe(0), 47, 89)}"/>${noms ? texte(tourDe(0), 97, 'B1') : ''}</g>`;
      h += `<g class="marque ${absent ? 'absent' : ''}"><path d="${CORPS.trait(tourDe(1), 47, 89)}"/>${noms ? texte(tourDe(1), 97, 'B2') : ''}</g>`;
      const silence = (a, b, mot) => {
        const [x, y] = CORPS.point(tourDe((a + b) / 2), 30);
        return `<text class="nomTemps" x="${x}" y="${y}" text-anchor="middle">${mot}<tspan x="${x}" dy="10">silence</tspan></text>`;
      };
      if (cran === 0 || corrige) h += silence(0, 1, 'petit') + silence(1, 2, 'grand');
    }
    h += '<g id="peinture"><path class="trace"/><circle class="pose" r="0"/></g>';
    h += `<path class="peigne" d=""/>`;
    if (cran < 2 || corrige) h += '<circle id="aiguille" r="4.5" opacity="0"/>';
    boucle.innerHTML = h;
    if (corrige) dents();
    else peint = null;
  }
  const dents = (garder) =>
    boucle.querySelector('.peigne').setAttribute('d', CORPS.peigne(forces(garder)));
  function etalerPeinture() {
    const d = peint
      ? CORPS.secteur(Math.min(...peint), Math.max(Math.max(...peint), Math.min(...peint) + 0.012))
      : '';
    boucle.querySelector('.trace').setAttribute('d', d);
  }
  const bref = () => ['trop', 'severe'].includes(niveau().id);
  gestes.quand = () => {
    const n = notion(),
      v = niveau(),
      m = meilleur();
    placer(m.x, m.y, true);
    dessinerCibles([]);
    outils((!carte.vrai && v.outils) || []);
    montrer('boucle');
    dessinerBoucle();
    jeu.demander(
      n.question ?? (air() ? 'À quel temps ? Peins-le' : 'Quand ? Peins le bruit anormal'),
    );
    const rien = v.rien && carte.rang === 0;
    jeu.boutons(
      rien ? [{ id: 'rien', nom: v.rien, guide: !!n.rien && carte.cran === 0 }] : [],
      (id) => {
        if (geste !== 'quand') return;
        pose = null;
        if (n.rien) {
          jeu.corriger(id);
          trouve('');
          return;
        }
        if (rater('Il y a un bruit en trop : écoute encore.', `C’était ${momentDe().dit}.`)) return;
        jeu.corriger(null, id);
        corrigerQuand();
      },
    );
    if (carte.cran === 0 && !carte.constats.length)
      $('lu').textContent = conseil(bref() ? 'quandPoint' : 'quand');
  };
  // Les bouts qui tombent près d’un repère s’y collent.
  function aimanter([de, a]) {
    const colle = (t) => {
      const u = uDe(t),
        r = Math.round(u);
      return Math.abs(u - r) < 0.13 ? tourDe(r) : t;
    };
    return [colle(de), colle(a)];
  }
  function accepte(m, de, a) {
    const c = cycle(),
      l = a - de;
    if (m.long) return l >= m.long;
    const commun = (x, y) =>
      [-c, 0, c].reduce((s, k) => s + Math.max(0, Math.min(a, y + k) - Math.max(de, x + k)), 0);
    if (m.partout) return commun(0, 1) > 0.3 && commun(1, 2) > 0.22;
    if (m.systole) return commun(0, 1) > 0.4 && commun(1, 2) < 0.35;
    return [-c, 0, c].some((k) => {
      const d = de + k,
        f = a + k;
      if (m.point) return l < 0.75 && (d + f) / 2 >= m.point[0] && (d + f) / 2 <= m.point[1];
      if (m.court && d <= 0.02 && f >= 0.98) return false; // d’un bruit à l’autre : ce serait holosystolique
      return d >= m.debut[0] && d <= m.debut[1] && f >= m.fin[0] && f <= m.fin[1];
    });
  }
  function jugerQuand() {
    if (geste !== 'quand' || !peint) return;
    const m = momentDe(),
      [t0, t1] = [Math.min(...peint), Math.max(...peint)];
    pose = null;
    if (!m) {
      // Un cœur normal : il n’y avait rien à peindre.
      if (rater('Ici, rien d’anormal ne s’entend. Réécoute.', 'Il n’y avait rien d’anormal.'))
        return effacer();
      jeu.corriger('rien');
      plusTard(1300);
      return;
    }
    const [de, a] = t1 - t0 > 0.03 ? aimanter([t0, t1]) : [t0, t1],
      u0 = uDe(de),
      u1 = uDe(a);
    if (accepte(m, u0, u1)) {
      peint = [de, a];
      etalerPeinture();
      boucle.querySelector('#peinture').classList.add('juste');
      boucle.querySelector('.guide')?.remove();
      dents();
      jeu.corriger();
      trouve(m.nom ?? '');
      return;
    }
    boucle.querySelector('#peinture').classList.add('faux');
    if (rater(indiceQuand(m, u0, u1), `C’était ${m.dit}.`)) return effacer();
    corrigerQuand();
  }
  function effacer() {
    const c = carte;
    geste = '';
    attente = setTimeout(() => {
      if (carte !== c || c.etat) return;
      peint = null;
      boucle.querySelector('#peinture').classList.remove('faux');
      etalerPeinture();
      geste = 'quand';
    }, 700);
  }
  function indiceQuand(m, u0, u1) {
    const c = cycle(),
      mi = ((((u0 + u1) / 2) % c) + c) % c,
      ici = mi < 1 ? 0 : 1,
      la = m.point
        ? m.point[0] >= 1
          ? 1
          : 0
        : m.a - m.de > 1.5
          ? 2
          : (m.de + m.a) / 2 < 1
            ? 0
            : 1;
    if (la === 2)
      return air()
        ? 'Écoute aussi l’autre temps de la respiration.'
        : 'Écoute aussi l’autre silence : il n’y est pas seul.';
    if (air())
      return ici === la
        ? 'Presque : couvre tout ce temps.'
        : 'C’est à l’autre temps de la respiration.';
    if (m.point && u1 - u0 >= 0.75) return 'Trop long : c’est un bruit bref.';
    if (ici !== la && !m.point) return 'C’est dans l’autre silence. Situe-le par rapport à B2.';
    if (m.court && u1 - u0 > 0.95)
      return 'Il ne va pas d’un bruit à l’autre : il laisse un court silence.';
    return m.point
      ? 'Pas à cet instant. Compte : B1, B2, et l’autre ?'
      : 'Presque : où commence-t-il, où finit-il ?';
  }
  function corrigerQuand() {
    const m = momentDe();
    jeu.corriger();
    dents();
    peint = [tourDe(m.de), tourDe(m.a)];
    boucle.querySelector('#peinture').classList.remove('faux');
    boucle.querySelector('#peinture').classList.add('juste');
    etalerPeinture();
    if (m.nom) carte.constats.push(m.nom);
    plusTard(1700);
  }

  // ---------- Est-ce grave ? ----------
  gestes.grave = () => {
    montrer('boucle');
    const g = notion().grave,
      dia = moyenne(carte.p.battements, (b) => b.fin - b.b2);
    dessinerBoucle(
      false,
      g === 'b2' ? { de: 0.93, a: 1.07 } : g && { de: 1 + 0.1 / dia, a: 1 + 0.18 / dia },
    );
    // Le souffle est déjà trouvé : on le montre. Le signe de gravité, non.
    dents((c) => c.souffle);
    jeu.demander('Un signe de gravité ? Touche-le');
    jeu.boutons(
      [{ id: 'aucun', nom: 'Aucun signe de gravité', guide: !g && carte.cran === 0 }],
      (id) => geste === 'grave' && jugerGrave(null, id),
    );
  };
  function jugerGrave(u, bouton) {
    const { grave: g } = notion(),
      ici = u === null ? null : u > 0.82 && u <= 1.14 ? 'b2' : u > 1.14 && u < 1.8 ? 'b3' : 'autre';
    const bon = bouton ? !g : g === ici;
    if (bon) {
      jeu.corriger(bouton);
      trouve({ b2: 'B2 aboli', b3: 'B3' }[g] ?? 'Aucun signe de gravité');
      return;
    }
    const dit =
      { b2: 'B2 est bien là.', b3: 'Il n’y a pas de B3.', autre: 'Rien de particulier ici.' }[
        ici
      ] ?? 'Écoute B2, puis juste après.';
    if (
      rater(
        dit,
        g === 'b2'
          ? 'B2 a disparu.'
          : g === 'b3'
            ? 'Un B3 suit B2.'
            : 'Il n’y avait aucun signe de gravité.',
      )
    ) {
      peint = null;
      etalerPeinture();
      return;
    }
    jeu.corriger(g ? null : 'aucun', bouton);
    if (g) peint = g === 'b2' ? [tourDe(0.93), tourDe(1.07)] : [tourDe(1.25), tourDe(1.5)];
    boucle.querySelector('#peinture').classList.add('juste');
    etalerPeinture();
    plusTard(1600);
  }

  // ---------- Qui ? ----------
  gestes.qui = () => {
    const n = notion(),
      v = niveau(),
      percute = v.nomsCote && n.cote;
    outils((!carte.vrai && v.outils) || []);
    jeu.demander(percute ? 'Percute, puis nomme' : 'Qu’est-ce que c’est ?');
    if (percute) {
      montrer('corps');
      dessinerCibles([]);
      pavillon.classList.add('loin');
      voix.baisser(0.35);
      if (carte.cran < 2) $('lu').textContent = conseil('percuter');
    } else if (carte.gestes.length === 1 || v.id === 'garde') montrer('corps');
    if (v.portes) ouvrir(v.portes, n.famille ?? n.id);
    else nommer(percute ? v.nomsCote : v.noms, n.court ?? n.id);
  };
  const guide = (oui) => oui && carte.cran === 0;
  // Du général au particulier : une première porte, puis les noms qu’elle ouvre.
  function ouvrir(portes, bonne) {
    jeu.boutons(
      portes.map((q) => ({ id: q.id, nom: q.nom, guide: guide(q.id === bonne) })),
      (id) => {
        if (geste !== 'qui') return;
        const q = portes.find((x) => x.id === bonne);
        if (id !== bonne) {
          rate(bonne, id, q.nom);
          return;
        }
        jeu.corriger(id);
        if (!q.noms) {
          trouve('');
          return;
        }
        jeu.musique.sfx('reveal', carte.rang + 1);
        geste = '';
        const c = carte;
        attente = setTimeout(() => {
          if (carte !== c) return;
          nommer(q.noms, notion().id);
          geste = 'qui';
        }, 380);
      },
    );
  }
  function nommer(noms, bon) {
    jeu.boutons(
      noms.map((id) => ({ id, nom: NOTIONS[id].nom, guide: guide(id === bon) })),
      (id) => {
        if (geste !== 'qui') return;
        if (id !== bon) {
          rate(bon, id, NOTIONS[bon].nom);
          return;
        }
        jeu.corriger(id);
        trouve('');
      },
    );
  }
  function rate(bon, mauvais, nom) {
    carte.rate = true;
    jeu.corriger(bon, mauvais);
    jeu.musique.sfx('miss');
    jeu.dire(`✗ C’était ${minuscule(nom)}.`, 'non');
    plusTard(1300);
  }

  // ---------- Quel geste le renforce ? ----------
  const MANOEUVRES = {
    penche: 'Se pencher en avant',
    lateral: 'Se coucher à gauche',
    inspire: 'Inspirer à fond',
    valsalva: 'Valsalva',
  };
  gestes.renforce = () => {
    const bon = notion().renforce;
    jeu.demander('Quel geste le renforce ?');
    jeu.boutons(
      Object.entries(MANOEUVRES).map(([id, nom]) => ({ id, nom, guide: guide(id === bon) })),
      (id) => {
        if (geste !== 'renforce') return;
        // Juste ou non, on l’entend : c’est la bonne manœuvre qui est jouée.
        voix.effet('manoeuvre', bon);
        voix.effet('renforce', !voix.p.couches.some((c) => c.manoeuvres?.[bon]));
        if (id === bon) {
          jeu.corriger(id);
          trouve('');
        } else rate(bon, id, MANOEUVRES[bon]);
      },
    );
  };

  // ---------- La garde ----------
  function preparerGarde() {
    const n = notion(),
      urgent = fabriquer(n),
      autres = melanger([...ATTENDENT]).slice(0, 3);
    // Une température élevée ne désigne personne : un autre patient, au moins, est fiévreux aussi.
    let chauds = 0;
    const l = autres
      .sort((a, b) => b[1] - a[1])
      .map(([cas, possible, dit], i) => {
        const [g, k] = cas.split('.'),
          chaud = possible && (chauds === 0 || Math.random() < 0.4);
        chauds += chaud;
        return {
          p: ECOUTE.calculer(CAS[g][k], Math.floor(Math.random() * 1e9), {
            franc: carte.franc,
            hautParleur,
          }),
          chaud,
          dit,
        };
      });
    l.push({ p: urgent, chaud: !!n.fievre, urgent: true });
    tuiles = melanger(l);
    $('gardeVue').innerHTML = tuiles
      .map((t, i) => {
        t.degres = (t.chaud ? 38.6 + Math.random() * 0.9 : 36.7 + Math.random() * 0.6)
          .toFixed(1)
          .replace('.', ',');
        return `<div class="tuile" data-i="${i}"><svg viewBox="0 0 100 130" aria-label="Patient ${i + 1}, ${t.degres} degrés">${CORPS.vues.face}<g class="pav" transform="translate(50 60)"><circle class="pose" r="9"/><circle r="6"/></g></svg><b class="${t.chaud ? 'chaud' : ''}">${t.degres} °C</b></div>`;
      })
      .join('');
    tuiles.forEach((t, i) => {
      t.boite = $('gardeVue').children[i];
      t.voix = ECOUTE.voix(t.p);
      t.voix.placer(50, 60, 'face');
      t.voix.jouer(0);
    });
    carte.p = urgent;
    voix = null;
  }
  gestes.garde = () => {
    montrer('garde');
    $('gardeVue').hidden = false;
    jeu.demander('Lequel est en danger ?');
    if (carte.cran === 0) tuiles.find((t) => t.urgent).boite.classList.add('guide');
    if (carte.cran === 0) $('lu').textContent = conseil('garde');
  };
  let active = null;
  function ecouterTuile(t, x, y) {
    if (active !== t) {
      active?.voix?.baisser(0);
      active?.boite.classList.remove('ici');
      active = t;
      t?.voix.baisser(1);
      t?.boite.classList.add('ici');
    }
    if (!t) return;
    t.voix.placer(Math.max(4, Math.min(96, x)), Math.max(6, Math.min(122, y)));
    t.boite
      .querySelector('.pav')
      .setAttribute('transform', `translate(${t.voix.lieu.x} ${t.voix.lieu.y})`);
  }
  function jugerGarde(t) {
    if (geste !== 'garde') return;
    pose = null;
    const bonne = tuiles.find((x) => x.urgent);
    if (!t.urgent && rater(t.dit, 'C’était celui-ci.')) return;
    if (!t.urgent) t.boite.classList.add('faux');
    bonne.boite.classList.remove('guide');
    bonne.boite.classList.add('juste');
    const { lieu } = bonne.voix;
    ecouterTuile(bonne, lieu.x, lieu.y);
    const c = carte;
    geste = '';
    if (t.urgent) jeu.musique.sfx('reveal', 1);
    attente = setTimeout(
      () => {
        if (carte !== c) return;
        // Le patient choisi prend toute la place, sans que son cœur s’arrête.
        tuiles.forEach((x) => x !== bonne && x.voix.arreter());
        tuiles = active = null;
        voix = bonne.voix;
        $('gardeVue').hidden = true;
        habillerCorps();
        placer(lieu.x, lieu.y);
        dessinerCibles([]);
        c.constats = [`${bonne.degres} °C`];
        promener = true;
        avancer();
      },
      t.urgent ? 650 : 1500,
    );
  }
  let promener = false; // le pavillon bouge encore, même quand on nomme

  // ---------- Le corps et le pavillon ----------
  const pavillon = $('pavillon');
  function habillerCorps() {
    $('dessin').innerHTML = CORPS.vues[vue];
    corps.setAttribute('aria-label', `Patient vu de ${vue}`);
    dessinerCibles([]);
  }
  function placer(x, y, glisse) {
    x = Math.max(2, Math.min(98, x));
    y = Math.max(4, Math.min(124, y));
    pavillon.classList.toggle('glisse', !!glisse);
    pavillon.style.transform = `translate(${x}px, ${y}px)`;
    if (voix) voix.placer(x, y, vue);
  }
  function dessinerCibles(l, genre = '') {
    $('cibles').innerHTML = l
      .map(({ x, y, r }) => `<circle class="${genre}" cx="${x}" cy="${y}" r="${r}"/>`)
      .join('');
  }
  const dessinerFoyers = () => {
    dessinerCibles(
      vue === 'face'
        ? ['aortique', 'pulmonaire', 'erb', 'tricuspide', 'mitral'].map((f) => ({
            ...foyer(f),
            r: 4,
          }))
        : [],
      'foyer',
    );
  };
  function retourner() {
    vue = vue === 'face' ? 'dos' : 'face';
    habillerCorps();
    placer(voix.lieu.x, voix.lieu.y);
    if (geste !== 'ou') return;
    if (carte.cran === 0 && !!notion().dos === (vue === 'dos')) dessinerCibles(cibles());
    else if (carte.cran === 1) dessinerFoyers();
    outils(['retourner']);
  }
  // Les gestes utiles ici, dans un coin de la scène.
  function outils(l) {
    const noms = {
      toux: 'Faire tousser',
      apnee: 'Apnée',
      retourner: vue === 'face' ? 'Voir le dos' : 'Voir de face',
    };
    $('outilsPatient').hidden = !l.length;
    $('outilsPatient').innerHTML = l
      .map((o) => {
        const g =
          o === 'retourner' &&
          carte.cran === 0 &&
          !!notion().dos !== (vue === 'dos') &&
          geste !== 'quand';
        return `<button type="button" data-o="${o}" class="${g ? 'guide' : ''}" ${o === 'apnee' ? `aria-pressed="${!!voix?.effets.apnee}"` : ''}>${noms[o]}</button>`;
      })
      .join('');
  }
  $('outilsPatient').onclick = (e) => {
    const b = e.target.closest('button');
    if (!b || !voix || carte?.etat || jeu.enPause) return;
    if (b.dataset.o === 'retourner') retourner();
    else if (b.dataset.o === 'apnee') {
      voix.effet('apnee', !voix.effets.apnee);
      b.setAttribute('aria-pressed', voix.effets.apnee);
    } else tousser();
  };
  let bruitDeToux;
  function tousser() {
    const v = voix;
    if (!bruitDeToux) {
      const r = SONS.alea(3),
        s = new Float32Array(Math.round(SONS.FS * 0.9)),
        b = SONS.bruit(
          [
            [150, -10],
            [400, 0],
            [900, -3],
            [2000, -18],
          ],
          r,
        );
      for (const d of [0, 0.38])
        for (let i = 0; i < 0.3 * SONS.FS; i++)
          s[Math.round(d * SONS.FS) + i] +=
            0.3 * b[i] * Math.min(1, i / 60) * Math.exp(-i / (0.07 * SONS.FS));
      bruitDeToux = s;
    }
    ECOUTE.jouerUn(bruitDeToux);
    setTimeout(() => v.effet('toux', true), 400);
    setTimeout(() => v.effet('toux', false), 7000);
  }
  function percuter(q) {
    const { cas, reglages } = carte.p,
      type = CAS.percute(cas, reglages, q.x, q.y);
    ECOUTE.jouerUn(SONS.percuter(type, 1 + Math.floor(Math.random() * 99), hautParleur));
    const d = $('doigt');
    d.setAttribute('cx', q.x);
    d.setAttribute('cy', q.y);
    d.getAnimations?.().forEach((a) => a.cancel());
    d.animate?.(
      [
        { opacity: 1, r: '3px' },
        { opacity: 0, r: '12px' },
      ],
      { duration: 420 },
    );
    // L’aide nomme le son ; ensuite, c’est à l’oreille.
    if (carte.cran < 2)
      $('lu').textContent = { sonore: 'Son normal', mate: 'Mat', tympanique: 'Tympanisme' }[type];
  }

  const dansSVG = (svg, e) => {
    const m = svg.getScreenCTM()?.inverse();
    return m ? new DOMPoint(e.clientX, e.clientY).matrixTransform(m) : { x: 0, y: 0 };
  };
  const HAUT = 13; // au doigt, le pavillon se tient au-dessus, pour rester visible
  let prise = null;
  const libre = () => geste && jeu.libre();
  const enPromenade = () => geste === 'ou' || (geste === 'qui' && promener);
  corps.addEventListener('pointerdown', (e) => {
    if (!libre()) return;
    const q = dansSVG(corps, e);
    if (geste === 'qui' && niveau().nomsCote && notion().cote) {
      percuter(q);
      return;
    }
    if (!enPromenade()) return;
    e.preventDefault();
    corps.setPointerCapture(e.pointerId);
    pose = null;
    const doigt = e.pointerType === 'touch',
      surPavillon = loin(q, voix.lieu) < 9;
    prise = { doigt, surPavillon, x: q.x, y: q.y, t: performance.now(), loin: 0, geste };
    if (!surPavillon || !doigt) placer(q.x, doigt ? q.y - HAUT : q.y);
    prise.dx = voix.lieu.x - q.x;
    prise.dy = voix.lieu.y - q.y;
  });
  corps.addEventListener('pointermove', (e) => {
    if (!libre() || !enPromenade()) return;
    const q = dansSVG(corps, e);
    if (!prise) {
      if (e.pointerType !== 'touch') placer(q.x, q.y);
      return;
    }
    prise.loin = Math.max(prise.loin, loin(q, prise));
    placer(q.x + prise.dx, q.y + prise.dy);
  });
  function lacher(e) {
    const a = prise;
    prise = null;
    if (!a || !libre() || a.geste !== geste || geste !== 'ou' || e.type === 'pointercancel') return;
    if (!a.doigt) {
      jugerOu();
      return;
    }
    // Un simple appui ailleurs déplace le pavillon, sans répondre ; un appui sur lui, ou un glissé, répond.
    if (a.loin < 5 && !a.surPavillon && performance.now() - a.t < 450) {
      placer(a.x, a.y, true);
      return;
    }
    prendre(jugerOu, 1000);
  }
  corps.addEventListener('pointerup', lacher);
  corps.addEventListener('pointercancel', lacher);
  // La réponse prend au bout d’un instant : retoucher l’annule.
  function prendre(f, duree) {
    pose = { f, duree, debut: performance.now(), carte, geste };
  }

  // ---------- La boucle sous le doigt ----------
  const tourDuDoigt = (e) => {
    const q = dansSVG(boucle, e);
    return Math.atan2(q.x - 100, 100 - q.y) / (2 * Math.PI);
  };
  let trace = null;
  boucle.addEventListener('pointerdown', (e) => {
    if (!libre() || !['quand', 'grave'].includes(geste)) return;
    const q = dansSVG(boucle, e),
      r = Math.hypot(q.x - 100, q.y - 100);
    if (r < 26 || r > 112) return;
    e.preventDefault();
    boucle.setPointerCapture(e.pointerId);
    pose = null;
    const t = tourDuDoigt(e);
    trace = { dernier: t, geste };
    peint = [t, t];
    boucle.querySelector('#peinture').classList.remove('faux');
    etalerPeinture();
  });
  boucle.addEventListener('pointermove', (e) => {
    if (!trace || !libre()) return;
    const t = tourDuDoigt(e);
    let d = t - trace.dernier;
    d -= Math.round(d);
    trace.dernier = t;
    if (geste === 'grave') {
      peint = [t, t];
    } else {
      // Tirer vers l’arrière raccourcit, puis repart de l’autre côté ; jamais plus d’un tour.
      peint[1] = Math.max(peint[0] - 1, Math.min(peint[0] + 1, peint[1] + d));
    }
    etalerPeinture();
  });
  function leverPinceau(e) {
    const a = trace;
    trace = null;
    if (!a || !libre() || a.geste !== geste || !peint || e.type === 'pointercancel') return;
    const l = Math.abs(peint[1] - peint[0]);
    if (geste === 'grave') {
      const u = ((uDe(peint[0]) % 2) + 2) % 2;
      jugerGrave(u);
      return;
    }
    if (l < 0.03 && !bref()) {
      peint = null;
      etalerPeinture();
      $('lu').textContent = conseil('quand');
      return;
    }
    if (l < 0.03) peint = [peint[0] - 0.012, peint[0] + 0.012];
    etalerPeinture();
    prendre(jugerQuand, 650);
  }
  boucle.addEventListener('pointerup', leverPinceau);
  boucle.addEventListener('pointercancel', leverPinceau);

  // ---------- La garde sous le doigt ----------
  const garde = $('gardeVue');
  let survol = null;
  function tuileSous(e) {
    const el = document.elementFromPoint(e.clientX, e.clientY)?.closest?.('.tuile');
    if (!el || !tuiles) return null;
    const t = tuiles[el.dataset.i],
      q = dansSVG(el.querySelector('svg'), e);
    return { t, x: q.x, y: q.y - (e.pointerType === 'touch' ? HAUT : 0) };
  }
  garde.addEventListener('pointerdown', (e) => {
    if (!libre() || geste !== 'garde') return;
    const s = tuileSous(e);
    if (!s) return;
    e.preventDefault();
    pose = null;
    garde.setPointerCapture(e.pointerId);
    survol = {
      doigt: e.pointerType === 'touch',
      t0: performance.now(),
      loin: 0,
      x: e.clientX,
      y: e.clientY,
      avant: active,
    };
    ecouterTuile(s.t, s.x, s.y);
  });
  garde.addEventListener('pointermove', (e) => {
    if (!libre() || geste !== 'garde' || (!survol && e.pointerType === 'touch')) return;
    if (survol)
      survol.loin = Math.max(survol.loin, Math.hypot(e.clientX - survol.x, e.clientY - survol.y));
    const s = tuileSous(e);
    if (s) ecouterTuile(s.t, s.x, s.y);
  });
  function quitterTuile(e) {
    const a = survol;
    survol = null;
    if (!a || !libre() || geste !== 'garde' || !active || e.type === 'pointercancel') return;
    if (!a.doigt) {
      jugerGarde(active);
      return;
    }
    if (a.loin < 16 && active !== a.avant && performance.now() - a.t0 < 450) return;
    const t = active;
    prendre(() => jugerGarde(t), 1200);
  }
  garde.addEventListener('pointerup', quitterTuile);
  garde.addEventListener('pointercancel', quitterTuile);

  // ---------- Après la réponse : le cœur du patient bat la mesure du morceau ----------
  let pas = 0;
  function accompagner() {
    const t = jeu.audio.currentTime,
      b = carte.p.battements;
    if (!b?.length) return;
    const ici = voix.instant(true) + 0.4;
    let i = b.findIndex((x) => x.b1 >= ici);
    const tour = i < 0 ? carte.p.duree : 0;
    if (i < 0) i = 0;
    pas = Math.ceil(pas / 16) * 16;
    rythme = { i, t: t + b[i].b1 + tour - voix.instant(true), k: 0, fin: t + 9, b };
    voix.baisser(0.6);
  }
  function horlogePropre(t) {
    if (!rythme) return;
    const r = rythme;
    for (;;) {
      const x = r.b[r.i],
        l = x.fin - x.b1,
        n = l > 0.8 ? 8 : l < 0.4 ? 2 : 4, // des doubles croches de vitesse raisonnable
        quand = r.t + (r.k * l) / n;
      if (quand > t + 0.12) return;
      if (quand > r.fin && pas % 16 === 0) {
        rythme = null;
        jeu.musique.releasePad();
        voix?.baisser(1);
        return;
      }
      if (quand > t - 0.05)
        jeu.pulser(pas, l / n, Math.min(3, 2 + (jeu.partie?.serie >= 4)), Math.max(t, quand));
      pas++;
      if (++r.k === n) {
        r.k = 0;
        r.t += l;
        r.i = (r.i + 1) % r.b.length;
      }
    }
  }

  // ---------- Image ----------
  function montrer(quoi) {
    scene.dataset.montre = quoi;
    for (const s of [corps, boucle, organe]) s.classList.toggle('la', s.id === quoi);
  }
  const g2 = toile.getContext('2d');
  let peindreVide = true;
  function image() {
    requestAnimationFrame(image);
    if (jeu?.enPause) return;
    minuterie();
    const l = toile.clientWidth,
      h = toile.clientHeight,
      d = devicePixelRatio || 1;
    if (toile.width !== Math.round(l * d) || toile.height !== Math.round(h * d)) {
      toile.width = Math.round(l * d);
      toile.height = Math.round(h * d);
    }
    const montre = carte && voix && (carte.etat || carte.cran < 2);
    if (!montre && peindreVide) return;
    g2.setTransform(d, 0, 0, d, 0, 0);
    g2.clearRect(0, 0, l, h);
    peindreVide = !montre;
    if (!montre) {
      $('onde').setAttribute('r', 5);
      return;
    }
    const { p } = carte,
      t = voix.instant(),
      sec = p.type === 'poumon' ? 9 : 3.6,
      grossir = p.type === 'poumon' ? 1.5 : 1.15,
      couleur = carte.etat || carte.cran === 0,
      n = voix.trait.length;
    let ici = 0;
    for (let x = 0; x < l; x += 2) {
      const i = (((Math.floor((t - sec + (x / l) * sec) * ECOUTE.COL) % n) + n) % n) | 0,
        a = Math.min(0.96, voix.trait[i] * grossir) * (h / 2 - 3) + 0.7;
      g2.fillStyle = couleur && voix.rouge[i] ? '#ff5d7d' : '#8ea3d8';
      g2.fillRect(x, h / 2 - a, 1.4, 2 * a);
      ici = a / (h / 2);
    }
    if (carte.cran < 2) $('onde').setAttribute('r', (5 + 7 * ici).toFixed(1));
    const u = p.battements && p.type !== 'poumon' ? ECOUTE.phaseCoeur(p, t) : null,
      w = p.respiration ? ECOUTE.phaseAir(p, t) : null,
      aiguille = $('aiguille');
    if (aiguille && scene.dataset.montre === 'boucle') {
      const v = air() ? w : u;
      if (v !== null) {
        const [x, y] = CORPS.point(tourDe(v), 68);
        aiguille.setAttribute('cx', x);
        aiguille.setAttribute('cy', y);
        aiguille.setAttribute('opacity', 1);
      }
    }
    if (scene.dataset.montre === 'organe') {
      organe.dataset.temps =
        p.type !== 'poumon'
          ? u < 1
            ? 'sys'
            : 'dia'
          : w === null
            ? 'tout' // un vrai enfant : on ne sait pas où il en est de sa respiration
            : ['insp', 'exp', ''][Math.floor(w)];
      if (w !== null) organe.style.setProperty('--air', w < 1 ? w : w < 2 ? 2 - w : 0);
    }
  }
  // Le cercle qui se ferme autour du pavillon, ou au centre de la boucle.
  const TOUR = 2 * Math.PI;
  function minuterie() {
    const ronds = document.querySelectorAll('#vues .pose, #gardeVue .pose');
    if (!pose || pose.carte !== carte || pose.geste !== geste) {
      pose = null;
      if (minuterie.vu) ronds.forEach((r) => (r.style.strokeDasharray = '0 999'));
      minuterie.vu = false;
      return;
    }
    const x = Math.min(1, (performance.now() - pose.debut) / pose.duree);
    minuterie.vu = true;
    for (const r of ronds) {
      const oui =
        geste === 'garde'
          ? r.closest('.tuile') === active?.boite
          : r.closest('svg')?.classList.contains('la');
      if (geste === 'quand') {
        r.setAttribute('cx', 100);
        r.setAttribute('cy', 100);
        r.setAttribute('r', 14);
      }
      const c = TOUR * r.getAttribute('r');
      r.style.strokeDasharray = oui ? `${x * c} 999` : '0 999';
    }
    if (x < 1) return;
    const { f } = pose;
    pose = null;
    f();
  }

  // ---------- Partie ----------
  jeu = creerJeu({
    cle: 'le-stethoscope',
    unite: 'Bruits',
    niveaux: NIVEAUX,
    morceaux: morceauxStethoscope,
    matiere: (v) => v.matiere ?? 'cardio',
    charger: (nom) => VRAIS.charger(nom),
    cesser,
    horlogePropre,
    surSon: (muet) => ECOUTE.couper(muet),
    poser,
    ranger() {
      vue = 'face';
      promener = false;
      $('gardeVue').hidden = $('outilsPatient').hidden = true;
      $('lu').textContent = '';
      organe.innerHTML = boucle.innerHTML = '';
      pavillon.classList.remove('juste', 'loin');
      habillerCorps();
      placer(60, 60);
      montrer('corps');
    },
    carteDite: (c) =>
      `${c.notion.nom}, ${c.vrai ? `vrai patient ${c.vrai.vrai}` : `son ${c.graine}`}${hautParleur ? ', sans casque' : ''}`,
    mots: {
      franc: 'Les prochains souffles seront plus nets.',
      fin: 'Les prochains souffles seront plus discrets.',
      monte: 'Les souffles deviennent plus discrets.',
      su: 'su',
      sus: 'sus',
    },
  });
  // Au clavier : les flèches déplacent le pavillon ou le pinceau, Entrée répond.
  jeu.auClavier((e) => {
    const sens = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[
        e.key
      ],
      entree = e.key === 'Enter' && document.activeElement?.tagName !== 'BUTTON';
    if ((!sens && !entree) || !libre()) return false;
    if (sens) document.activeElement?.blur?.();
    if (enPromenade()) {
      pose = null;
      if (sens) placer(voix.lieu.x + 4 * sens[0], voix.lieu.y + 4 * sens[1]);
      else if (geste === 'ou') jugerOu();
      return true;
    }
    if (geste === 'garde') {
      if (sens) {
        const i = active ? tuiles.indexOf(active) : -1,
          j = i < 0 ? 0 : (i + (sens[0] || 2 * sens[1]) + 4) % 4;
        ecouterTuile(tuiles[j], 50, 60);
      } else if (active) jugerGarde(active);
      return true;
    }
    if (geste === 'quand' || geste === 'grave') {
      // Flèches : on allonge ou raccourcit ; haut et bas : on déplace le tout.
      pose = null;
      if (sens) {
        peint ??= [tourDe(0), tourDe(0)];
        const d = 0.02 * (sens[0] || -sens[1]);
        if (sens[0] && geste === 'quand')
          peint[1] = Math.max(peint[0], Math.min(peint[0] + 1, peint[1] + d));
        else peint = peint.map((x) => x + d);
        etalerPeinture();
      } else if (peint)
        geste === 'quand' ? jugerQuand() : jugerGrave(((uDe(peint[0]) % 2) + 2) % 2);
      return true;
    }
    return false;
  });
  image();
  jeu.accueillir();
  // Pour les contrôles automatiques.
  globalThis.leStethoscope = {
    jeu,
    cibles,
    meilleur,
    momentDe,
    tourDe,
    diffus,
    accepte,
    MOMENTS,
    carte: () => carte,
    voix: () => voix,
    geste: () => geste,
    vue: () => vue,
    tuiles: () => tuiles,
  };
}
