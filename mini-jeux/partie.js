'use strict';

// Ce que les jeux à patients (ECG, auscultation) ont en commun : le choix du prochain patient, l’aide qui
// s’efface et qui revient, la difficulté, la musique, l’écran de départ et le bilan. Un jeu ne garde que son
// geste.
//
// Rien ici ne dépend du temps : pas de chrono, on examine un patient à son rythme.
//
//   const jeu = creerJeu({ cle, nom, unite, niveaux, morceaux, poser });
//   niveaux : [{ id, nom, depart, morceau, notions: [{ id, nom, retenir, reels }], rappels, choisir }]
//   poser(carte)  : montrer le patient ; carte = { notion, cran, franc, vrai, … }
//   jeu.juste(phrase, x), jeu.faux(phrase, x), jeu.reprise(phrase)
//
// Pour un jeu où l’on écoute : « horlogePropre(t) » remplace le morceau et
// est appelée quarante fois par seconde.
//
// Trois crans d’aide par notion : 0, la zone et la réponse sont allumées ; 1, la zone seule ; 2, rien.
// Aide coupée (interrupteur commun, navigation.js) : cran 2 partout, sauf sur une notion ratée deux fois de suite.
// « Sue » veut dire trouvée du premier coup au cran 2, sur un patient jamais vu.
function creerJeu({
  cle,
  nom: nomDuJeu,
  unite,
  niveaux,
  morceaux,
  poser,
  ranger = () => {},
  carteDite,
  // Ce qui n’est pas propre aux ECG, et qu’un autre jeu change :
  matiere = () => 'cardio', // la matière d’un niveau : couleur et musique
  charger = (fichier) => ECG.vrais(fichier), // les vrais patients d’une notion
  cesser = () => {}, // le patient s’en va
  horlogePropre = null,
  voile = () => 2400, // le morceau pendant qu’on cherche : plus la fréquence est basse, plus il est étouffé
  surSon = () => {}, // le bouton du son vient de changer : vrai quand tout est coupé
  mots = {
    franc: 'Les prochains tracés seront plus francs.',
    fin: 'Les prochains tracés seront moins typiques.',
    monte: 'Les tracés deviennent moins typiques.',
    su: 'sue',
    sus: 'sues',
  },
}) {
  const $ = (id) => document.getElementById(id),
    cleSauve = `edn-sprint-mini-${cle}`;
  let theme;
  function habiller() {
    theme = themes[matiere(niveau)];
    document.documentElement.style.setProperty('--subject-hue', theme.hue);
  }

  // ---------- Progression ----------
  const lire = () => {
    try {
      return JSON.parse(localStorage.getItem(cleSauve)) ?? {};
    } catch {
      return {};
    }
  };
  const sauve = { niveau: 0, n: {}, ...lire() };
  for (const { id } of niveaux)
    sauve.n[id] = { cran: {}, erreurs: {}, su: {}, perdue: {}, franc: 0, ...sauve.n[id] };
  const etatDe = (niveau) => sauve.n[niveau.id];
  // Une notion d’un autre niveau garde l’état qu’elle y a : elle progresse et régresse partout.
  function etatPour(notion) {
    if (niveau.notions.includes(notion)) return etatDe(niveau);
    const chez = niveaux.find((v) => v.notions.some((x) => x.id === notion.id));
    return etatDe(chez ?? niveau);
  }
  function cranDe({ id }, e) {
    return aideActive || e.perdue[id] ? e.cran[id] : 2;
  }
  const sues = (niveau) => niveau.notions.filter((x) => etatDe(niveau).su[x.id]).length;
  function garder() {
    try {
      localStorage.setItem(cleSauve, JSON.stringify(sauve));
    } catch {}
    const total = niveaux.reduce((n, x) => n + x.notions.length, 0);
    noterBilan(cle, [[unite, niveaux.reduce((n, x) => n + sues(x), 0), total]]);
  }

  // ---------- Partie ----------
  let niveau = niveaux[Math.min(sauve.niveau, niveaux.length - 1)],
    partie = null,
    enPause = false,
    finA = 0;

  const enCours = () => partie && !partie.finie;
  function lancer() {
    ouvrirSon();
    holdClock(audio, false);
    const e = etatDe(niveau),
      toutes = [...niveau.notions, ...(niveau.rappels ?? [])];
    partie = {
      total: niveau.taille ?? Math.max(9, Math.min(12, niveau.notions.length * 2 + 4)),
      rang: 0,
      toutes,
      dernieres: [], // notions des derniers patients
      glisse: [], // derniers résultats : 1 trouvé, 0 raté
      justes: new Set(),
      ratees: new Map(), // notion ratée, et ce qu’il fallait retenir
      premiers: 0, // patients trouvés du premier coup
      serie: 0,
      finie: false,
      carte: null,
      change: 0, // le niveau de netteté a bougé pendant la partie
      debut: audio.currentTime + 0.1,
      pas: 0,
    };
    // Les vrais patients du niveau arrivent pendant qu’on joue ; sans eux, le jeu continue avec les siens.
    partie.vrais = Object.fromEntries(toutes.filter((x) => x.reels).map((x) => [x.id, null]));
    const p = partie;
    for (const x of toutes)
      for (const fichier of x.reels ?? [])
        charger(fichier).then((l) => (p.vrais[x.id] = [...(p.vrais[x.id] ?? []), ...l]));
    musique.resetArrangement();
    voiler(true);
    $('accueil').hidden = $('bilan').hidden = true;
    $('pause').disabled = false;
    e.vu = 1;
    suivante();
  }

  // La notion qui a le plus besoin d’être revue, sans répéter la précédente.
  function choisir() {
    const p = partie,
      connue = (x) => etatPour(x).cran[x.id] !== undefined,
      enCours = niveau.notions.filter((x) => connue(x) && !etatPour(x).su[x.id]).length,
      vraiment = p.rang >= p.total - 2; // les deux derniers patients sont de vrais patients
    const besoin = (x) => {
      const rappel = !niveau.notions.includes(x),
        e = etatPour(x),
        cran = e.cran[x.id] ?? 0,
        depuis = p.dernieres.lastIndexOf(x.id),
        ecart = depuis < 0 ? 9 : p.dernieres.length - depuis;
      let n = Math.random() * 1.2;
      if (rappel) n += connue(x) ? 0.2 : 1.4;
      else if (!connue(x)) n += enCours < 4 ? 2.2 : 0.4;
      else n += e.su[x.id] ? 0.3 : 2.6 - 0.5 * cran;
      n += (e.erreurs[x.id] ?? 0) * 1.2;
      if (x.souvent) n += ecart > 4 ? 2 : -0.6;
      if (p.justes.has(x.id)) n -= 1;
      if (ecart === 1) n -= 20;
      else if (ecart === 2) n -= 2.5;
      const reel = vraiment && p.vrais[x.id]?.some(convient(x));
      if (reel) n += 6;
      else if (x.seulementVrai) n -= 99;
      return n;
    };
    return p.toutes.map((x) => [besoin(x), x]).sort((a, b) => b[0] - a[0])[0][1];
  }
  const convient = (notion) => (reel) => !notion.accepte || notion.accepte(reel);
  function suivante() {
    taire();
    cesser();
    if (partie.rang >= partie.total) {
      finir();
      return;
    }
    const choix = niveau.choisir ? niveau.choisir(partie, etatPour) : choisir(),
      { notion, ...enPlus } = choix.notion ? choix : { notion: choix },
      e = etatPour(notion),
      vrais = (partie.vrais[notion.id] ?? []).filter(convient(notion)),
      vrai =
        partie.rang >= partie.total - 2 && vrais.length
          ? vrais.splice(Math.floor(Math.random() * vrais.length), 1)[0]
          : null;
    if (vrai) partie.vrais[notion.id] = partie.vrais[notion.id].filter((x) => x !== vrai);
    // Deux notions déjà sues dans ce niveau : les autres commencent sans la réponse allumée.
    e.cran[notion.id] ??= notion.depart?.(etatPour) ?? (sues(niveau) >= 2 ? 1 : 0);
    partie.carte = {
      notion,
      cran: cranDe(notion, e),
      franc: etatDe(niveau).franc, // 0 : tracés francs ; 1 : moins typiques ; 2 : bruités, à la limite du critère
      vrai,
      etat: '', // juste, faux
      reprise: false, // une première erreur, sans conséquence
      ...enPlus,
    };
    partie.dernieres.push(notion.id);
    partie.rang++;
    $('scene').classList.remove('fini', 'drop');
    $('continuer').hidden = true;
    $('vrai').hidden = !vrai;
    voiler(true);
    poser(partie.carte);
    mesurer();
  }
  // Une première erreur ne coûte rien : on dit pourquoi, et le patient reste là. Rend faux quand elle est déjà prise.
  function reprise(phrase) {
    const c = partie.carte;
    if (c.reprise) return false;
    c.reprise = true;
    musique.sfx('miss');
    dire(phrase, 'non');
    return true;
  }
  function juste(phrase, x) {
    const c = partie.carte,
      e = etatPour(c.notion),
      { id } = c.notion;
    c.etat = 'juste';
    if (!c.reprise) {
      partie.premiers++;
      partie.serie++;
      partie.glisse.push(1);
      partie.justes.add(id);
      delete e.perdue[id];
      e.cran[id] = Math.min(2, c.cran + 1);
      if (c.cran === 2) {
        e.su[id] = 1;
        delete e.erreurs[id];
      }
      if (partie.serie % 5 === 0) feliciter(`Série de ${partie.serie}`);
    } else partie.serie = 0;
    accordJuste();
    voiler(false);
    if (!calme) secouer();
    conclure(`✓ ${phrase}`, 'oui', x);
  }
  function faux(phrase, x) {
    const c = partie.carte,
      e = etatPour(c.notion),
      { id } = c.notion;
    c.etat = 'faux';
    partie.serie = 0;
    partie.glisse.push(0);
    partie.ratees.set(id, c.notion);
    e.erreurs[id] = (e.erreurs[id] ?? 0) + 1;
    delete e.su[id];
    // Rien n’est acquis pour toujours : deux erreurs de suite, et l’aide revient tout entière.
    if (e.erreurs[id] > 1) {
      e.cran[id] = 0;
      e.erreurs[id] = 0;
      e.perdue[id] = 1;
    }
    musique.sfx('wrong');
    conclure(`✗ ${phrase}`, 'non', x);
  }
  function conclure(phrase, genre, x) {
    const c = partie.carte,
      e = etatDe(niveau),
      g = partie.glisse;
    // Trois ratés sur les six derniers : les tracés redeviennent plus francs, sans attendre la fin.
    if (g.length >= 3 && g.slice(-6).filter((v) => !v).length >= 3 && e.franc) {
      e.franc--;
      partie.change = -1;
      partie.glisse = [];
    } else if (g.length >= 6 && g.slice(-6).every(Boolean) && c.cran === 2 && e.franc < 2) {
      e.franc++;
      partie.change = 1;
      partie.glisse = [];
    }
    garder();
    $('scene').classList.add('fini');
    dire(phrase, genre);
    mesurer();
    $('continuer').hidden = false;
    $('continuer').focus({ preventScroll: true });
    c.reponduA = performance.now();
    if (x) ecouter(x);
  }
  function continuer() {
    // Un appui parti pour la réponse ne doit pas passer la correction.
    if (!enCours() || enPause || !partie.carte?.etat) return;
    if (performance.now() - partie.carte.reponduA < 350) return;
    suivante();
  }
  function finir() {
    const p = partie,
      e = etatDe(niveau),
      n = p.dernieres.length,
      rates = p.glisse.length ? n - p.premiers : 0,
      ratees = [...p.ratees.values()];
    p.finie = true;
    p.carte = null;
    let suite = '';
    if (p.change >= 0 && rates * 3 > n && e.franc) {
      e.franc--;
      suite = mots.franc;
    } else if (p.change < 0) suite = mots.franc;
    else if (!p.change && rates <= 1 && sues(niveau) === niveau.notions.length && e.franc < 2) {
      e.franc++;
      suite = mots.fin;
    } else if (p.change > 0) suite = mots.monte;
    garder();
    musique.releasePad();
    voiler(false);
    const total = niveau.notions.length,
      su = sues(niveau);
    if (!ratees.length) musique.jingle('promote', e.franc);
    $('titre').textContent = `${p.premiers} sur ${n} du premier coup`;
    $('texte').textContent = [
      su === total
        ? 'Tout le niveau est su sans aide.'
        : `${su} sur ${total} ${unite.toLowerCase()} ${su > 1 ? mots.sus : mots.su} sans aide.`,
      suite,
    ]
      .filter(Boolean)
      .join(' ');
    $('carnet').innerHTML = [...new Set([...niveau.notions, ...ratees])]
      .filter((x) => p.ratees.has(x.id) || e.cran[x.id] !== undefined)
      .map(
        (x) =>
          `<tr><th><span class="${p.ratees.has(x.id) ? 'rate' : e.su[x.id] ? 'su' : 'encours'}">${p.ratees.has(x.id) ? '✗' : e.su[x.id] ? '✓' : '○'} ${lier(x.nom)}</span></th><td>${lier(x.retenir)}</td></tr>`,
      )
      .join('');
    $('pause').disabled = true;
    $('suivant').hidden = !niveaux[niveaux.indexOf(niveau) + 1];
    $('bilan').hidden = false;
    $('bilan').scrollTop = 0;
    finA = performance.now();
    $('encore').focus({ preventScroll: true });
  }

  // ---------- Musique ----------
  // Le morceau est voilé pendant qu’on cherche. Après la réponse, il se tait et le cœur du patient prend sa
  // place : un souffle pour P, un coup pour chaque QRS. Avant, il donnerait la réponse à l’oreille.
  const volume = 0.5;
  let audio,
    musique,
    voileSon,
    coeur = null,
    muet = sonCoupe();
  function ouvrirSon() {
    if (audio) return;
    audio = new (window.AudioContext || window.webkitAudioContext)();
    musique = new SprintMusic(audio);
    musique.bus.gain.value = muet ? 0 : volume;
    voileSon = audio.createBiquadFilter();
    voileSon.frequency.value = 2400;
    musique.pump.disconnect();
    musique.pump.connect(voileSon).connect(musique.bus);
  }
  function voiler(oui) {
    if (!audio) return;
    voileSon.frequency.cancelScheduledValues(audio.currentTime);
    voileSon.frequency.setTargetAtTime(oui ? voile() : 18000, audio.currentTime, 0.18);
  }
  const morceau = () => morceaux[niveau.morceau ?? 0];
  function accordJuste() {
    const t = audio.currentTime + 0.01;
    [0, 2, 4, 7].forEach((degre, i) =>
      musique.synth(
        'bell',
        scaleNote(morceau(), degre) + 24,
        t + i * 0.07,
        0.4,
        0.09,
        'fx',
        5000,
        false,
      ),
    );
  }
  // Le rythme du patient, au vrai tempo, pendant six secondes au plus.
  function ecouter(x, de = 0) {
    const debut = audio.currentTime + 0.55,
      fin = Math.min(10, de + 6.5),
      { battements, ondes } = x.coeur,
      dedans = (t) => t >= de && t < fin,
      file = [
        ...battements
          .filter((b) => dedans(b.t))
          .map((b, i) => ({ t: b.t, genre: 'QRS', large: b.qrs >= 0.12, i, autre: b.origine })),
        ...ondes
          .filter((o) => 'PF'.includes(o.genre) && dedans(o.debut))
          .map((o) => ({ t: o.debut, genre: o.genre })),
        ...ondes
          .filter((o) => o.genre === 'spicule' && dedans(o.debut))
          .map((o) => ({ t: o.debut, genre: 'spicule' })),
      ].sort((a, b) => a.t - b.t);
    if (x.ligne) file.push({ t: de + 0.1, genre: x.ligne }); // aucun battement : ligne plate ou désordre
    coeur = { file, debut, de, fin: debut + fin - de };
    boucle();
  }
  function jouerOnde({ genre, large, i }, t) {
    if (genre === 'QRS') {
      musique.kick(t, 0.5);
      const degre = [0, 2, 4, 2][i % 4];
      musique.synth(
        large ? 'square' : 'bell',
        scaleNote(morceau(), degre) + (large ? 12 : 24),
        t,
        large ? 0.24 : 0.16,
        large ? 0.07 : 0.09,
        'fx',
        large ? 1400 : 5000,
        false,
      );
    } else if (genre === 'P') musique.hit(t, 5200, 0.07, 0.07);
    else if (genre === 'F') musique.hit(t, 3600, 0.04, 0.035);
    else if (genre === 'spicule') musique.hit(t, 9000, 0.015, 0.12, 0.001);
    else if (genre === 'plate')
      musique.tone({
        midi: 81,
        t,
        duration: 3.2,
        volume: 0.05,
        waves: ['sine'],
        sustain: 0.9,
        channel: 'fx',
      });
    else
      for (let k = 0; k < 30; k++)
        musique.hit(
          t + k * 0.19 + Math.random() * 0.09,
          900 + Math.random() * 1500,
          0.09,
          0.04 + Math.random() * 0.05,
        );
  }
  function taire() {
    if (!coeur) return;
    coeur = null;
    reprendreMorceau();
  }
  // Le morceau repart au début d’une mesure.
  function reprendreMorceau() {
    partie.pas = Math.ceil(partie.pas / 16) * 16;
    partie.debut = audio.currentTime + 0.12 - (partie.pas * 15) / morceau().bpm;
  }
  function horloge() {
    if (!enCours() || enPause) return;
    const t = audio.currentTime;
    if (horlogePropre) {
      horlogePropre(t);
      return;
    }
    if (coeur) {
      while (coeur.file.length && coeur.debut + coeur.file[0].t - coeur.de < t + 0.12) {
        const o = coeur.file.shift();
        jouerOnde(o, Math.max(t, coeur.debut + o.t - coeur.de));
      }
      if (t > coeur.fin + 0.4) taire();
      return;
    }
    const pas = 15 / morceau().bpm;
    while (partie.debut + partie.pas * pas < t + 0.12) {
      const quand = partie.debut + partie.pas * pas,
        couche = partie.carte?.etat ? 1 : Math.min(3, 2 + +(partie.serie >= 4));
      if (quand > t - 0.05)
        musique.pulse(partie.pas, pas, couche, theme, morceau(), 1, Math.max(t, quand));
      partie.pas++;
    }
  }
  setInterval(horloge, 25);
  // L’instant du tracé que l’on entend, pour y promener un curseur ; null quand le cœur se tait.
  const lecture = () => {
    if (!coeur || enPause) return null;
    const t = audio.currentTime - coeur.debut + coeur.de;
    return t >= coeur.de && audio.currentTime < coeur.fin ? t : null;
  };

  // ---------- Écran ----------
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function secouer() {
    $('scene').classList.remove('drop');
    void $('scene').offsetWidth;
    $('scene').classList.add('drop');
  }
  function feliciter(texte) {
    const b = $('bravo');
    b.textContent = texte;
    b.className = '';
    void b.offsetWidth;
    b.className = 'vu';
  }
  // Pas de ligne qui commence par « : », une unité ou un signe de calcul.
  const lier = (texte) => texte.replace(/ (?=[:;?!%»=×÷]|m[smV]\b|s\b)|(?<=[«÷×]) /g, '\u00a0');
  function dire(texte, genre = '') {
    $('dit').textContent = lier(texte);
    $('dit').className = genre;
  }
  function demander(texte) {
    $('question').textContent = lier(texte);
  }
  function mesurer() {
    $('distance').value = partie ? (partie.rang - (partie.carte?.etat ? 0 : 1)) / partie.total : 0;
    $('mSues').textContent = `${sues(niveau)} / ${niveau.notions.length}`;
    $('mSerie').textContent = partie?.serie ?? 0;
  }
  // Les réponses, de une à quatre : [{ id, nom, guide, large }]. « choix » reçoit l’identifiant.
  let auChoix = null;
  function boutons(liste, choix) {
    auChoix = choix;
    $('reponses').innerHTML = liste
      .map(
        (b, i) =>
          `<button type="button" data-id="${b.id}" class="${b.guide ? 'guide' : ''} ${b.genre ?? ''} ${b.nom.length > 26 ? 'long' : ''}">${lier(b.nom)}<kbd>${i + 1}</kbd></button>`,
      )
      .join('');
    $('reponses').dataset.n = liste.length;
    $('reponses').hidden = !liste.length;
  }
  const bouton = (id) => $('reponses').querySelector(`[data-id="${CSS.escape(id)}"]`);
  // Le bon en vert ✓, le mauvais en rouge ✗, et plus aucun ne répond.
  function corriger(bon, mauvais) {
    for (const b of $('reponses').children) {
      b.classList.remove('guide');
      b.disabled = true;
    }
    if (bon) bouton(bon)?.classList.add('juste');
    if (mauvais) bouton(mauvais)?.classList.add('faux');
  }
  function repondre(b) {
    if (!b || b.disabled || !enCours() || enPause || partie.carte?.etat) return;
    auChoix?.(b.dataset.id);
  }
  $('reponses').addEventListener('pointerdown', (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    e.preventDefault();
    repondre(b);
  });
  $('reponses').addEventListener(
    'click',
    (e) => e.detail === 0 && repondre(e.target.closest('button')),
  );
  $('continuer').onclick = continuer;

  // ---------- Commandes ----------
  const montrerPause = createPauseScreen($('scene'), {
    resume: () => pauser(false),
    quit: quitter,
    button: $('pause'),
  });
  function pauser(oui) {
    if (!enCours() || oui === enPause) return;
    enPause = oui;
    montrerPause(oui);
    holdClock(audio, oui);
    if (oui) return;
    // L’aide a changé pendant la pause : le même patient revient, avec ou sans elle.
    const c = partie.carte;
    if (c && !c.etat) {
      const cran = cranDe(c.notion, etatPour(c.notion));
      if (cran !== c.cran) {
        c.cran = cran;
        cesser();
        poser(c);
      }
    }
    boucle();
  }
  function quitter() {
    cesser();
    partie = null;
    coeur = null;
    enPause = false;
    montrerPause(false);
    holdClock(audio, false);
    musique.releasePad();
    $('pause').disabled = true;
    accueillir();
  }
  $('pause').onclick = () => pauser(!enPause);
  createFeedback({
    place: document.querySelector('.controls'),
    pause: pauser,
    card: () => {
      const c = enCours() && partie.carte;
      if (!c) return '';
      const detail = carteDite(c);
      // Le nom est la réponse : la fiche ne le montre qu’une fois la carte corrigée.
      return {
        label: c.etat
          ? detail.replace(/, (?:vrai|tracé|son) .*/, '')
          : $('question').textContent || 'Cette carte',
        detail,
        key: c,
        answered: Boolean(c.etat),
      };
    },
    says: '#dit',
  });
  $('son').onclick = () => {
    muet = !muet;
    retenirSon(!muet);
    $('son').setAttribute('aria-pressed', String(!muet));
    if (audio) musique.bus.gain.setTargetAtTime(muet ? 0 : volume, audio.currentTime, 0.02);
    surSon(muet);
  };
  const pleinEcran = () => {
    if (!document.fullscreenEnabled) return;
    (document.fullscreenElement
      ? document.exitFullscreen()
      : document.documentElement.requestFullscreen()
    ).catch(() => {});
  };
  $('plein').hidden = !document.fullscreenEnabled;
  $('plein').onclick = pleinEcran;
  document.addEventListener('visibilitychange', () => document.hidden && pauser(true));
  let auClavier = () => false;
  document.addEventListener('keydown', (e) => {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.target.closest?.('textarea, input, dialog')) return;
    const k = e.key.toLowerCase();
    if (k === 'f' && !e.repeat) {
      e.preventDefault();
      pleinEcran();
    } else if (!enCours()) return;
    else if (e.key === 'Escape' && !e.repeat) {
      e.preventDefault();
      pauser(!enPause);
    } else if (enPause) return;
    else if (e.key === 'Enter' && partie.carte?.etat && !e.target.closest?.('.barre')) {
      // « Continuer » ; une touche gardée enfoncée depuis la réponse ne passe pas la correction.
      e.preventDefault();
      if (!e.repeat) continuer();
    } else if (/^[1-4]$/.test(k) && !e.repeat && $('reponses').children.length)
      repondre($('reponses').children[k - 1]);
    else if (auClavier(e)) e.preventDefault();
  });

  // ---------- Écran de départ ----------
  function accueillir() {
    habiller();
    ranger();
    boutons([]);
    demander('');
    dire('');
    $('continuer').hidden = $('vrai').hidden = true;
    $('scene').classList.remove('fini', 'drop');
    $('type').textContent = `Niveau ${niveaux.indexOf(niveau) + 1} · ${niveau.nom}`;
    $('nomNiveau').textContent = niveau.nom;
    $('reprise').textContent = lier(niveau.depart);
    $('niveaux').innerHTML = niveaux
      .map((v, i) => {
        const n = sues(v);
        return `<button type="button" data-n="${i}" aria-pressed="${v === niveau}"><b>${i + 1}</b><span>${v.nom}<small>${n === v.notions.length ? '✓ ' : ''}${n} / ${v.notions.length}</small></span></button>`;
      })
      .join('');
    reglerAide(`${cle}-${niveau.id}`);
    mesurer();
    $('distance').value = 0;
    $('accueil').hidden = false;
  }
  function aller(n) {
    niveau = n;
    sauve.niveau = niveaux.indexOf(n);
    accueillir();
  }
  $('niveaux').onclick = (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    aller(niveaux[b.dataset.n]);
    $('niveaux').children[b.dataset.n].focus();
  };
  $('aide').onclick = lancer;
  // Un appui parti pour le dernier patient ne doit pas relancer la partie.
  $('encore').onclick = () => performance.now() - finA > 600 && lancer();
  $('suivant').onclick = () => {
    partie = null;
    $('bilan').hidden = true;
    aller(niveaux[niveaux.indexOf(niveau) + 1]);
    $('aide').focus();
  };

  // ---------- Image ----------
  // Rien ne bouge pendant qu’on cherche : l’image n’est redessinée en continu que pour suivre le cœur.
  let peindre = () => {},
    tourne = false;
  function boucle() {
    if (tourne) return;
    tourne = true;
    let avant = null;
    (function image() {
      const t = lecture();
      if (t !== avant) peindre(t);
      avant = t;
      if (coeur && !enPause) requestAnimationFrame(image);
      else tourne = false;
    })();
  }
  garder();
  // Un pas du morceau (une double croche), pour le jeu qui bat la mesure lui-même.
  const pulser = (pas, duree, couche, quand) =>
    musique.pulse(pas, duree, couche, theme, morceau(), 1, quand);
  return {
    pulser,
    ouvrirSon,
    voiler,
    suivante,
    juste,
    faux,
    reprise,
    dire,
    demander,
    boutons,
    bouton,
    corriger,
    lecture,
    lier,
    accueillir,
    etatPour,
    get audio() {
      return audio;
    },
    get musique() {
      return musique;
    },
    get enPause() {
      return enPause;
    },
    get muet() {
      return muet;
    },
    get carte() {
      return partie?.carte;
    },
    get niveau() {
      return niveau;
    },
    get partie() {
      return partie;
    },
    libre: () => enCours() && !enPause && partie.carte && !partie.carte.etat,
    repondre,
    auClavier: (f) => (auClavier = f),
    peindre: (f) => (peindre = f),
  };
}
