'use strict';

// La cure : le feu vert, la perfusion, les 21 jours, puis des minutes aux années. On touche un organe, un jour ou un
// moment, ou l’on choisit une conduite. Rien n’est chronométré. Les bonnes réponses viennent de cure.js, les patients
// et les questions de cure-notions.js. Une mesure de la musique fait 21 pas : la basse s’efface avec les neutrophiles.
{
  const $ = (id) => document.getElementById(id);
  const auHasard = (l) => l[Math.floor(Math.random() * l.length)];

  let jeu,
    carte = null,
    glisse = null; // le doigt posé sur le corps ou sur la roue

  // ---------- La musique ----------
  const TOUR = 21;
  const sansBlanc = new Map();
  const suite = (motif) => {
    if (!sansBlanc.has(motif)) sansBlanc.set(motif, motif.replaceAll(' ', ''));
    return sansBlanc.get(motif);
  };
  const degre = (c) => (c && c !== '.' && c !== '-' ? parseInt(c, 36) : null);
  function tenue(motif, i) {
    let n = 1;
    while (motif[i + n] === '-') n++;
    return n;
  }
  function battre(pas, duree, couche, t) {
    const m = MORCEAUX_CURE[jeu.niveau.morceau],
      { musique } = jeu,
      i = pas % TOUR,
      tour = Math.floor(pas / TOUR),
      racine = m.accords[Math.floor(tour / 2) % m.accords.length],
      // De 1 (jour 1) à presque rien vers le dixième pas, comme les neutrophiles.
      plein = Math.min(1, CURE.neutrophiles(i + 1) / 3.9),
      accord = [0, 2, 4].map((d) => scaleNote(m, racine + d));
    if (i === 0)
      musique.setPad(
        accord.map((p) => 55 + ((p - 55 + 24) % 12)),
        couche >= 3 ? 0.045 : 0.033,
        t,
      );
    if (suite(m.kick)[i] === 'x') {
      musique.kick(t, 0.42);
      if (couche >= 2) musique.sidechain(t, 0.3, duree);
    }
    if (couche >= 2 && suite(m.snare)[i] === 'x') musique.snare(t, 0.11);
    if (suite(m.hat)[i] === 'x') musique.hit(t, m.bright * 1.3, 0.045, i % 3 ? 0.026 : 0.042);
    const basse = suite(m.bass.pattern),
      b = degre(basse[i]);
    if (b !== null)
      musique.synth(
        m.bass.synth,
        scaleNote(m, racine + b) - 12,
        t,
        tenue(basse, i) * duree * 0.92,
        0.03 + 0.17 * plein,
        'bass',
        420 + 1000 * plein,
      );
    if (couche >= 2 && i % 3 === 0) {
      const p = accord[[0, 1, 2, 1, 2, 0, 1][i / 3]] + 24;
      musique.synth(m.nappe, p, t, duree * 2, 0.034, 'lead', m.bright, true);
    }
    if (couche >= 3) {
      const air = suite(m.melodies[Math.floor(tour / 2) % m.melodies.length]),
        a = degre(air[i]);
      if (a !== null)
        musique.synth(
          m.lead,
          scaleNote(m, racine + a) + 12,
          t,
          tenue(air, i) * duree * 0.94,
          0.07,
          'lead',
          m.bright,
          true,
        );
    }
  }
  let pas = 0,
    prochain = 0,
    partieEnCours = null;
  function horlogePropre(t) {
    const duree = 20 / MORCEAUX_CURE[jeu.niveau.morceau].bpm;
    if (partieEnCours !== jeu.partie || prochain < t - 0.5) {
      pas = partieEnCours === jeu.partie ? Math.ceil(pas / TOUR) * TOUR : 0;
      partieEnCours = jeu.partie;
      prochain = t + 0.1;
    }
    while (prochain < t + 0.12) {
      const etat = carte?.etat;
      battre(
        pas++,
        duree,
        etat === 'faux' ? 1 : 2 + (etat === 'juste' || jeu.partie?.serie >= 4),
        Math.max(t, prochain),
      );
      prochain += duree;
    }
  }
  function note(d, i = 0) {
    if (!jeu?.audio) return;
    jeu.musique.synth(
      'bell',
      scaleNote(MORCEAUX_CURE[jeu.niveau.morceau], d) + 24,
      jeu.audio.currentTime + 0.01 + i * 0.07,
      0.22,
      0.055,
      'fx',
      4600,
      false,
    );
  }

  // ---------- L’écran ----------
  const accorde = (texte) => SOUFFLE.accorder(texte, carte.cas.x.qui);
  const lister = (lignes) => {
    $('etat').innerHTML = lignes
      .map(
        ([dessin, texte, genre = '']) =>
          `<li class="${genre}">${CURE_DESSIN.signe(dessin)}<span>${jeu.lier(accorde(texte))}</span></li>`,
      )
      .join('');
  };
  function ajuster() {
    for (const b of [...$('reponses').children, ...$('frise').children, $('medic')]) {
      b.style.fontSize = '';
      for (
        let px = parseFloat(getComputedStyle(b).fontSize);
        px > 9 && (b.scrollWidth > b.clientWidth + 1 || b.scrollHeight > b.clientHeight + 1);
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
  // Le médicament : son nom, ses noms commerciaux, et ce qui précise la cure.
  function nommer(x) {
    const m = CURE.MEDICAMENTS[x.med];
    $('medic').hidden = !m;
    if (!m) return;
    const precision = x.titre ?? m.precision;
    const marques = m.sansMarque || x.titre === 'à petite dose' ? [] : marquesDe(m.nom, 16, 11);
    $('medic').innerHTML =
      `<b>${m.nom}</b>${m.court ? `<i>${m.court}</i>` : ''}${precision ? `<i>${precision}</i>` : ''}` +
      marques
        .map(([nom, px, r]) => `<span style="font-size:${px / 16}em">${nom}<sup>${r}</sup></span>`)
        .join('');
  }

  // ---------- Une carte ----------
  const etape = () => ETAPES_CURE[carte.cas.etapes[carte.cas.i]];
  // Combien de crochets à remplir, ou déjà remplis, à côté du médicament.
  const pendus = () =>
    etape().tous || carte.cas.trouves.length ? (carte.cas.x.avec?.length ?? 0) : 0;
  const CADRES = {
    feu: ['24 6 172 292', '0 0 400 240'],
    perfusion: ['0 0 640 440', '0 0 1 1'],
    roue: ['0 0 480 480', '0 0 240 210'],
    temps: ['0 0 400 240', '0 0 400 240'],
  };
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
    const x = n.tirer(franc),
      vieux = x.age > 60,
      gens = SOUFFLE.GENS.filter((g) => !x.femme || g.long);
    x.qui ??= auHasard(vieux ? SOUFFLE.AGES : gens);
    return {
      x,
      etapes: n.etapes,
      i: 0,
      rates: {},
      trouves: [],
      // Pas d’organe à chercher : l’examen est déjà fait.
      vu: n.etapes[0] === 'cure',
      vise: undefined,
    };
  }
  // Au deuxième cran, l’aide ne montre plus la réponse mais resserre la recherche.
  function alentours(e, x) {
    const { valeurs } = e,
      justes = e.justes(x),
      { cas } = carte;
    if (e.touche === 'organe') {
      cas.pres ??= [
        ...justes,
        ...valeurs
          .filter((v) => !justes.includes(v))
          .sort(() => Math.random() - 0.5)
          .slice(0, 3 - justes.length + 1),
      ];
      return cas.pres;
    }
    const a = valeurs.indexOf(justes[0]),
      b = valeurs.indexOf(justes.at(-1)),
      marge = e.touche === 'jour' ? 3 : 1;
    return valeurs.slice(Math.max(0, a - marge), b + marge + 1);
  }
  function etatsDe(e) {
    const { cas, cran } = carte,
      r = {};
    if (!e.touche) return r;
    if (cran === 1 && !carte.etat) for (const v of alentours(e, cas.x)) r[v] = 'peutetre';
    if (!cran && !carte.etat) for (const v of e.justes(cas.x)) r[v] = 'guide';
    return { ...r, ...cas.rates, ...cas.fin };
  }
  function montrer() {
    const { cas, cran } = carte,
      { x } = cas,
      e = etape();
    $('scene').dataset.genre = e.genre;
    $('scene').dataset.touche = e.touche ?? '';
    $('scene').dataset.sacs = pendus() ? 'plusieurs' : 'un';
    jeu.demander(e.question);
    nommer(x);
    lister(x.signes.map(([d, t, oui]) => [d, t, cran < 2 && oui && !e.touche ? 'utile' : '']));
    dessiner();
    if (e.touche) {
      jeu.boutons([], null);
      $('reponses').hidden = true;
      ajuster();
      return;
    }
    const justes = e.justes(x);
    $('reponses').hidden = false;
    jeu.boutons(
      Object.entries(e.choix).map(([id, nom]) => ({
        id,
        nom,
        guide: !cran && justes.includes(id),
      })),
      valider,
    );
    for (const k in cas.rates) barrer(k);
    for (const k of cas.trouves) trouver(k);
    ajuster();
  }
  function dessiner() {
    const { cas, cran } = carte,
      { x } = cas,
      e = etape(),
      fini = !!cas.fin,
      etats = etatsDe(e),
      [a, b] = CADRES[e.genre];
    $('corps').setAttribute('viewBox', a);
    $('outil').setAttribute('viewBox', b);
    $('outil').classList.remove('utile');
    $('frise').hidden = e.genre !== 'temps';
    if (e.genre === 'feu') {
      if (cas.vu && !fini)
        for (const o of CURE.MEDICAMENTS[x.med].organes) etats[o] = cas.i ? 'juste' : 'vu';
      if (cas.vu && fini) for (const o of CURE.MEDICAMENTS[x.med].organes) etats[o] ??= 'vu';
      if (cas.mal) for (const o of CURE.MEDICAMENTS[x.med].organes) etats[o] = 'faux';
      $('corps').innerHTML = CURE_DESSIN.corps({
        etats,
        nomme: cas.vise ?? (cas.vu ? CURE.MEDICAMENTS[x.med].organes[0] : undefined),
      });
      $('outil').innerHTML = cas.vu
        ? CURE_DESSIN.examen(x)
        : CURE_DESSIN.sac(CURE.MEDICAMENTS[x.med].nom);
      $('outil').classList.toggle('utile', !e.touche && cran < 2 && e.ou(x) === 'examen');
    } else if (e.genre === 'perfusion') {
      const geste = e === ETAPES_CURE.geste,
        gueri = fini;
      // Un seul sac : le cadre se resserre autour de lui.
      if (!pendus()) $('corps').setAttribute('viewBox', '112 0 420 440');
      $('corps').innerHTML = CURE_DESSIN.potence(x, {
        places: pendus(),
        avec: cas.trouves,
        lieu: e === ETAPES_CURE.voie ? (fini ? x.bon : 'attente') : '',
        arrete: geste,
        brule: x.brule && (gueri ? 'gueri' : 'oui'),
        remede: gueri && (geste || e === ETAPES_CURE.suite) ? e.choix[x.bon].split(' et ')[0] : '',
        visage: gueri
          ? { bien: true }
          : { rouge: x.rouge, sueur: x.sueur, mal: x.mal, froid: x.froid },
      });
    } else if (e.genre === 'roue') {
      const jour = e.touche ? (cas.vise ?? undefined) : x.jour;
      $('corps').innerHTML = CURE_DESSIN.roue({
        etats,
        jour,
        courbe: fini || !cran || (cran === 1 && !e.touche),
        creux: x.creux,
        lente: x.lente && x.pnn < 1,
        valeur: x.pnn,
      });
      $('outil').innerHTML = CURE_DESSIN.telephone(x, {
        rouge: x.temp >= 38.3,
        mal: x.mal || x.temp >= 38.3,
        bien: x.bien,
      });
    } else {
      $('corps').innerHTML = CURE_DESSIN.sac(CURE.MEDICAMENTS[x.med].nom);
      $('outil').innerHTML = CURE_DESSIN.suite(x.quoi);
      lister([['alerte', x.signe]]);
      $('frise').innerHTML = CURE.TEMPS.map(
        (t) =>
          `<button type="button" data-v="${t}" class="${etats[t] ?? ''}"${carte.etat || cas.rates[t] ? ' disabled' : ''}><i></i>${t === 'annees' ? 'années' : t}</button>`,
      ).join('');
    }
  }
  const trouver = (id) => {
    const b = jeu.bouton(id);
    b?.classList.remove('guide');
    b?.classList.add('juste');
    if (b) b.disabled = true;
  };

  // ---------- Répondre ----------
  function valider(choix) {
    if (!jeu.libre()) return;
    const { cas, notion } = carte,
      { x } = cas,
      e = etape(),
      v = e.valeurs?.find((y) => String(y) === String(choix)) ?? choix,
      justes = e.justes(x);
    if (cas.rates[v] || cas.trouves.includes(v)) return;
    if (e.touche) cas.vise = v;
    if (justes.includes(v)) {
      if (e.tous) {
        cas.trouves.push(v);
        trouver(v);
        [0, 4].forEach((d, i) => note(d + cas.trouves.length, i));
        const reste = justes.length - cas.trouves.length;
        if (reste) {
          dessiner();
          jeu.dire(`✓ ${e.choix[v]}. ${reste > 1 ? 'Deux crochets' : 'Un crochet'} encore.`, 'oui');
          return;
        }
      }
      if (cas.i + 1 < cas.etapes.length) {
        [0, 2, 4].forEach((d, i) => note(d, i));
        const dit = e.bilan?.(x);
        cas.i++;
        cas.rates = {};
        cas.vu = true;
        cas.vise = undefined;
        jeu.dire(dit ? `✓ ${accorde(dit)}` : '', 'oui');
        montrer();
        return;
      }
      conclure(v);
      jeu.juste(accorde(phrase()));
      return;
    }
    const doux = e.doux?.(x, v);
    if (doux) {
      if (e.touche) dessiner();
      jeu.dire(accorde(doux));
      return;
    }
    if (jeu.reprise(`✗ ${accorde(e.raison(x, v, notion))}`)) {
      cas.rates[v] = 'faux';
      if (e.touche) dessiner();
      else barrer(v);
      return;
    }
    cas.rates[v] = 'faux';
    conclure(v, true);
    jeu.faux(accorde(phrase()));
  }
  const phrase = () => etape().bilan?.(carte.cas.x) || carte.notion.phrase;
  // La fin de la carte : les bonnes réponses en vert, l’erreur en rouge, et ce que devient le patient.
  function conclure(v, rate) {
    const { cas } = carte,
      { x } = cas,
      e = etape(),
      justes = e.justes(x);
    cas.fin = Object.fromEntries(
      (e.touche && !rate && e.touche !== 'temps' ? [v] : justes).map((k) => [k, 'juste']),
    );
    if (e.touche === 'jour') for (const k of justes) cas.fin[k] = 'juste';
    if (e.tous) cas.trouves = [...justes];
    if (e.touche === 'organe') cas.vu = true;
    cas.mal = rate && e === ETAPES_CURE.cure && v === 'donner';
    carte.etat = 'montre'; // le temps de dessiner ; juste() ou faux() pose le vrai résultat
    if (e.touche === 'organe') cas.vise = justes[0];
    dessiner();
    if (!e.touche) {
      jeu.corriger(null, rate && v);
      for (const id of justes) jeu.bouton(id)?.classList.add('juste');
    }
    const apres = e.suites?.(x, v, !rate);
    if (apres)
      lister([
        ...x.signes.map(([d, t, oui]) => [d, t, oui ? 'utile' : '']),
        [...apres, cas.mal ? 'pire' : 'mieux'],
      ]);
    [7, 4, 2, 0].forEach((d, i) => note(d, i));
    carte.etat = '';
    ajuster();
  }

  // ---------- Toucher le corps, la roue ou la ligne du temps ----------
  const svg = $('corps');
  function sous(ev) {
    const p = new DOMPoint(ev.clientX, ev.clientY).matrixTransform(svg.getScreenCTM().inverse());
    return etape().touche === 'jour'
      ? CURE_DESSIN.lireJour(p.x, p.y)
      : CURE_DESSIN.lireOrgane(p.x, p.y);
  }
  const touchable = () => jeu.libre() && ['organe', 'jour'].includes(etape().touche);
  function viser(v) {
    if (carte.cas.vise === v) return;
    carte.cas.vise = v;
    dessiner();
  }
  svg.addEventListener('pointerdown', (ev) => {
    if (!touchable()) return;
    ev.preventDefault();
    glisse = ev.pointerId;
    try {
      svg.setPointerCapture(ev.pointerId);
    } catch {}
    viser(sous(ev));
  });
  svg.addEventListener('pointermove', (ev) => {
    if (touchable() && (glisse === ev.pointerId || ev.pointerType === 'mouse')) viser(sous(ev));
  });
  svg.addEventListener('pointerup', (ev) => {
    if (glisse !== ev.pointerId) return;
    glisse = null;
    if (carte && touchable()) valider(carte.cas.vise);
  });
  svg.addEventListener('pointercancel', () => (glisse = null));
  $('frise').addEventListener('pointerdown', (ev) => {
    const b = ev.target.closest('button');
    if (!b) return;
    ev.preventDefault();
    if (!b.disabled) valider(b.dataset.v);
  });
  $('frise').addEventListener('click', (ev) => {
    const b = ev.target.closest('button');
    if (ev.detail === 0 && b && !b.disabled) valider(b.dataset.v);
  });

  // ---------- Départ ----------
  jeu = creerJeu({
    cle: 'la-cure',
    nom: 'La cure',
    unite: 'Notions',
    niveaux: NIVEAUX_CURE,
    morceaux: MORCEAUX_CURE,
    matiere: () => 'prevention',
    voile: () => 2600,
    horlogePropre,
    poser,
    cesser,
    ranger: () => {
      $('scene').dataset.genre = 'accueil';
      for (const id of ['etat', 'corps', 'outil', 'frise', 'medic']) $(id).innerHTML = '';
      $('frise').hidden = $('medic').hidden = true;
    },
    carteDite: ({ notion: n, cas }) =>
      [
        n.nom,
        CURE.MEDICAMENTS[cas.x.med]?.nom,
        etape()?.question,
        ...cas.x.signes.map((s) => accorde(s[1])),
        cas.x.signe,
      ]
        .filter(Boolean)
        .join(', '),
    mots: {
      franc: 'Les prochains cas seront plus typiques.',
      fin: 'Les prochains chiffres seront plus près des seuils.',
      monte: 'Les chiffres se rapprochent des seuils.',
      su: 'sue',
      sus: 'sues',
    },
  });
  // Flèches et Entrée sur le corps et la roue ; 1 à 6 sur la ligne du temps.
  jeu.auClavier((ev) => {
    if (!jeu.libre() || !etape().touche) return false;
    const { touche, valeurs } = etape(),
      { cas } = carte;
    if (touche === 'temps') {
      if (ev.repeat || !/^[1-6]$/.test(ev.key)) return false;
      valider(valeurs[ev.key - 1]);
      return true;
    }
    if (ev.key === 'Enter' && !ev.repeat && cas.vise !== undefined) {
      valider(cas.vise);
      return true;
    }
    const sens = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[ev.key];
    if (!sens) return false;
    const n = valeurs.length,
      i = valeurs.indexOf(cas.vise);
    viser(valeurs[i < 0 ? (sens > 0 ? 0 : n - 1) : (i + sens + n) % n]);
    return true;
  });
  addEventListener('resize', ajuster);

  jeu.accueillir();
  // Pour les contrôles automatiques.
  globalThis.cure = { jeu, carte: () => carte, etape, valider };
}
