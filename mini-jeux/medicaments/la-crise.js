'use strict';

// La crise : l’adrénaline, le salbutamol et l’oxygène, à la bonne dose et au bon moment. On règle un outil du doigt
// (il répond quand on le lâche) ou l’on choisit un geste. Rien n’est chronométré : « cinq minutes plus tard » est une
// image, pas une horloge. Les bonnes réponses viennent de crise.js, les patients et les questions de crise-notions.js.
// La musique bat au rythme du cœur : elle ralentit quand le patient va mieux.
{
  const $ = (id) => document.getElementById(id);
  const auHasard = (l) => l[Math.floor(Math.random() * l.length)];
  const { OUTILS } = CRISE_DESSIN;

  let jeu,
    carte = null,
    glisse = null; // le doigt posé sur un outil

  // ---------- La musique ----------
  const morceau = () => MORCEAUX_CRISE[jeu.niveau.morceau];
  // De 70 à 150 battements par minute, le morceau va de 86 à 114 % de son tempo.
  function tempo() {
    const x = carte?.cas?.x,
      pouls = !x || carte.etat === 'juste' ? 80 : (x.pouls ?? x.fc ?? 112);
    return morceau().bpm * (0.86 + (0.28 * Math.max(0, Math.min(80, pouls - 70))) / 80);
  }
  let pas = 0,
    prochain = 0,
    allure = 0,
    partieEnCours = null;
  function horlogePropre(t) {
    if (partieEnCours !== jeu.partie || prochain < t - 0.5) {
      pas = partieEnCours === jeu.partie ? Math.ceil(pas / 16) * 16 : 0;
      partieEnCours = jeu.partie;
      prochain = t + 0.1;
      allure = tempo();
    }
    while (prochain < t + 0.12) {
      allure += (tempo() - allure) * 0.06;
      const duree = 15 / allure,
        etat = carte?.etat;
      jeu.pulser(
        pas++,
        duree,
        etat === 'faux' ? 1 : 2 + (etat === 'juste' || jeu.partie?.serie >= 4),
        Math.max(t, prochain),
      );
      prochain += duree;
    }
  }
  function note(degre, i = 0) {
    if (!jeu?.audio) return;
    jeu.musique.synth(
      'bell',
      scaleNote(morceau(), degre) + 24,
      jeu.audio.currentTime + 0.01 + i * 0.07,
      0.22,
      0.06,
      'fx',
      4600,
      false,
    );
  }

  // ---------- L’écran ----------
  const accorde = (texte) => SOUFFLE.accorder(texte, carte.cas.x.qui);
  function lister(lignes) {
    $('etat').innerHTML = lignes
      .map(
        ([dessin, texte, genre = '']) =>
          `<li class="${genre}">${CRISE_DESSIN.signe(dessin)}<span>${jeu.lier(accorde(texte))}</span></li>`,
      )
      .join('');
  }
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
  function barrer(id) {
    const b = jeu.bouton(id);
    if (!b) return;
    b.classList.remove('guide');
    b.classList.add('faux');
    b.disabled = true;
  }

  // ---------- Une carte ----------
  const etape = () => ETAPES_CRISE[carte.cas.etapes[carte.cas.i]];
  function poser(c) {
    carte = c;
    c.cas ??= tirer(c);
    jeu.dire('');
    montrer();
  }
  function cesser() {
    carte = null;
    glisse = null;
  }
  function tirer({ notion: n, franc }) {
    const x = n.tirer(franc);
    x.qui = x.enceinte
      ? auHasard(SOUFFLE.GENS.filter((g) => g.long))
      : auHasard(x.vieux ? SOUFFLE.AGES : SOUFFLE.GENS);
    x.dort ??= x.somnole;
    x.signes ??= signesCrise(x);
    return { x, etapes: n.etapes, i: 0, rates: {}, vu: undefined };
  }
  // Une crise d’asthme chiffrée : chaque signe au‑delà de sa limite est décisif.
  const signesCrise = (x) => [
    [
      'parole',
      x.somnole
        ? 'S’endort, ne parle plus'
        : x.silence
          ? 'À bout, ne parle plus'
          : x.mots
            ? 'Ne dit que des mots'
            : 'Finit ses phrases',
      x.somnole || x.mots || x.fr < 30,
    ],
    [
      'ecoute',
      x.silence
        ? 'On n’entend plus rien au stéthoscope'
        : x.siffle
          ? 'Siffle des deux côtés'
          : 'Quelques sifflements',
      x.silence,
    ],
    ['souffle', `${x.fr} respirations par minute`, x.fr > 30],
    ['pouls', `Pouls ${x.fc}`, x.fc > 120],
    ['oxygene', `SpO₂ ${x.sat} %`, x.sat < 90],
    [
      'debitPointe',
      x.dep ? `Débit de pointe : ${x.dep} %` : 'Débit de pointe : impossible',
      x.dep && x.dep < 50,
    ],
  ];
  const appareilDe = (v) => (v ? (v < 6 ? 'lunettes' : 'masque') : '');
  function dessinerPatient() {
    const { x, position, appareil } = carte.cas,
      fini = carte.etat || carte.cas.gueri;
    $('figure').innerHTML = CRISE_DESSIN.patient(x, {
      position,
      appareil,
      gueri: fini && !x.coma && !x.silence && !x.somnole,
    });
  }
  function montrer() {
    const { cas, cran } = carte,
      e = etape();
    $('scene').dataset.genre = e.outil ? 'outil' : 'choix';
    jeu.demander(e.question);
    if (e.outil === 'debit' && !carte.etat) {
      cas.vu = cas.x.debit ?? 0;
      cas.appareil = appareilDe(cas.vu);
    }
    lister(cas.x.signes.map(([d, t, oui]) => [d, t, cran < 2 && oui ? 'utile' : '']));
    dessinerPatient();
    if (e.outil) {
      jeu.boutons([], null);
      $('reponses').hidden = true;
      dessinerOutil();
      return;
    }
    const justes = e.justes(cas.x);
    $('reponses').hidden = false;
    jeu.boutons(
      Object.entries(e.choix).map(([id, nom]) => ({
        id,
        nom,
        guide: !cran && justes.includes(id),
      })),
      valider,
    );
    ajusterBoutons();
    for (const k in cas.rates) barrer(k);
  }
  function dessinerOutil() {
    const { cas, cran } = carte,
      e = etape(),
      { x, vu, rates } = cas,
      etats = {
        ...(cran || carte.etat ? {} : Object.fromEntries(e.justes(x).map((v) => [v, 'guide']))),
        ...rates,
        ...cas.fin,
      },
      sat = e.outil === 'debit' ? CRISE.saturation(x, vu) : 0;
    $('outil').innerHTML = OUTILS[e.outil]({
      valeurs: e.valeurs,
      ecrire: e.ecrire,
      vu,
      etats,
      x,
      gueri: cas.gueri,
      sat,
      co2: x.genre === 'bpco' ? CRISE.co2(x.genre, sat) : 0,
      zone: (cas.zone || carte.etat) && x.genre !== 'choc' ? CRISE.CIBLES[x.genre] : null,
      bronche: carte.etat
        ? { muscle: 0.1, gonfle: 0.14 }
        : { muscle: 0.9 - 0.06 * Math.min(8, vu ?? 0), gonfle: 0.5 },
    });
  }

  // ---------- Répondre ----------
  function valider(choix) {
    if (!jeu.libre()) return;
    const { cas, notion } = carte,
      { x } = cas,
      e = etape(),
      v = e.valeurs?.find((y) => String(y) === String(choix)) ?? choix;
    if (cas.rates[v]) return;
    cas.vu = v;
    if (e.justes(x).includes(v)) {
      if (cas.i + 1 < cas.etapes.length) {
        // L’étape suivante, sur le même patient.
        if (e === ETAPES_CRISE.cible) cas.zone = true;
        [0, 2, 4].forEach((d, i) => note(d, i));
        cas.dit = e === ETAPES_CRISE.cible ? e.bilan(x) : e.ecrire?.(v);
        cas.i++;
        cas.rates = {};
        cas.vu = undefined;
        jeu.dire(cas.dit ? `✓ ${accorde(cas.dit)}` : '', 'oui');
        montrer();
        return;
      }
      conclure(v);
      jeu.juste(accorde(phrase()));
      return;
    }
    const doux = e.doux?.(x, v);
    if (doux) {
      if (e.outil) dessinerOutil();
      jeu.dire(accorde(doux));
      return;
    }
    if (jeu.reprise(`✗ ${accorde(e.raison(x, v))}`)) {
      cas.rates[v] = 'faux';
      if (e.outil) dessinerOutil();
      else barrer(v);
      return;
    }
    cas.rates[v] = 'faux';
    conclure(e.justes(x).at(e.outil === 'debit' ? 0 : -1), v);
    jeu.faux(accorde(phrase()));
  }
  // La phrase de fin : la règle, avec les chiffres de ce patient.
  function phrase() {
    const { cas, notion } = carte,
      e = etape();
    return notion.phrase ? `${e.choix[e.justes(cas.x)[0]]} : ${notion.phrase}` : e.bilan(cas.x);
  }
  // Le patient après le bon geste ; « rate » : ce qui vient d’être choisi à tort.
  function conclure(bon, rate) {
    const { cas } = carte,
      { x } = cas,
      e = etape(),
      quoi = cas.etapes[cas.i];
    cas.gueri = true;
    cas.vu = bon;
    cas.fin = Object.fromEntries(e.justes(x).map((v) => [v, 'juste']));
    if (quoi === 'position') cas.position = bon;
    if (quoi === 'avec') cas.appareil = bon === 'nebul' ? 'masque' : 'chambre';
    if (quoi === 'debit') cas.appareil = appareilDe(bon);
    if (bon === 'vni') cas.appareil = 'masque';
    carte.etat = 'montre'; // le temps de dessiner ; juste() ou faux() pose le vrai résultat
    if (e.outil) dessinerOutil();
    else {
      jeu.corriger(null, rate);
      for (const id of e.justes(x)) jeu.bouton(id)?.classList.add('juste');
    }
    dessinerPatient();
    const apres = suites(x, quoi, bon);
    lister([
      ...x.signes.map(([d, t, oui]) => [d, t, oui ? 'utile' : '']),
      ...apres.map(([d, t]) => [d, t, 'mieux']),
    ]);
    [7, 4, 2, 0].forEach((d, i) => note(d, i));
    carte.etat = '';
  }
  function suites(x, quoi, bon) {
    if (quoi === 'debit')
      return [['oxygene', `SpO₂ : ${Math.round(CRISE.saturation(x, bon))} % sous ${bon} L`]];
    if (['stylo', 'jours'].includes(quoi) || x.tas >= 112) return [];
    if (x.tas < 100 && quoi !== 'suite')
      return [['tension', `Cinq minutes après : tension ${x.tas + 34}`]];
    if (['bouffees', 'minutes', 'avec'].includes(quoi))
      return [['souffle', 'Vingt minutes après : siffle moins']];
    return [];
  }

  // ---------- Régler un outil du doigt ----------
  const svg = $('outil');
  function sous(e) {
    const p = new DOMPoint(e.clientX, e.clientY).matrixTransform(svg.getScreenCTM().inverse()),
      { outil, valeurs } = etape();
    return CRISE_DESSIN.lire(outil, valeurs, p.x, p.y);
  }
  function montrerValeur(v) {
    const { cas } = carte;
    if (cas.vu === v) return;
    cas.vu = v;
    note(etape().valeurs.indexOf(v));
    dessinerOutil();
    if (etape().outil === 'debit') {
      cas.appareil = appareilDe(v);
      dessinerPatient();
    }
  }
  svg.addEventListener('pointerdown', (e) => {
    if (!jeu.libre() || !etape().outil) return;
    e.preventDefault();
    if (etape().outil === 'corps') {
      const lieu = e.target.closest('[data-valeur]')?.dataset.valeur;
      if (lieu) valider(lieu);
      return;
    }
    glisse = e.pointerId;
    try {
      svg.setPointerCapture(e.pointerId);
    } catch {}
    montrerValeur(sous(e));
  });
  svg.addEventListener('pointermove', (e) => {
    if (glisse === e.pointerId && jeu.libre()) montrerValeur(sous(e));
  });
  svg.addEventListener('pointerup', (e) => {
    if (glisse !== e.pointerId) return;
    glisse = null;
    if (carte && jeu.libre()) valider(carte.cas.vu);
  });
  svg.addEventListener('pointercancel', () => (glisse = null));

  // ---------- Départ ----------
  jeu = creerJeu({
    cle: 'la-crise',
    nom: 'La crise',
    unite: 'Notions',
    niveaux: NIVEAUX_CRISE,
    morceaux: MORCEAUX_CRISE,
    matiere: () => 'pneumo',
    voile: () => 2600,
    horlogePropre,
    poser,
    cesser,
    ranger: () => {
      $('scene').dataset.genre = 'accueil';
      $('etat').innerHTML = $('figure').innerHTML = $('outil').innerHTML = '';
    },
    carteDite: ({ notion: n, cas }) =>
      [n.nom, etape()?.question, ...cas.x.signes.map((s) => s[1])].filter(Boolean).join(', '),
    mots: {
      franc: 'Les prochains patients seront plus typiques.',
      fin: 'Les prochains patients en diront moins.',
      monte: 'Les patients en disent de moins en moins.',
      su: 'sue',
      sus: 'sues',
    },
  });
  // Flèches et Entrée règlent l’outil ; 1 à 4 touchent le corps.
  jeu.auClavier((e) => {
    if (!jeu.libre() || !etape().outil) return false;
    const { outil, valeurs } = etape(),
      { cas } = carte;
    if (outil === 'corps') {
      if (e.repeat || !/^[1-4]$/.test(e.key)) return false;
      valider(valeurs[e.key - 1]);
      return true;
    }
    if (e.key === 'Enter' && !e.repeat && cas.vu !== undefined) {
      valider(cas.vu);
      return true;
    }
    const sens = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[e.key];
    if (!sens) return false;
    const i = valeurs.indexOf(cas.vu) + sens;
    montrerValeur(valeurs[Math.max(0, Math.min(valeurs.length - 1, i))]);
    return true;
  });
  addEventListener('resize', ajusterBoutons);

  jeu.accueillir();
  // Pour les contrôles automatiques.
  globalThis.crise = { jeu, carte: () => carte, etape, valider, tempo };
}
