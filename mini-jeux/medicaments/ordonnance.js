'use strict';

{
  const $ = (id) => document.getElementById(id);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Contenu : une famille de médicaments par fichier (contenu/ordonnance-….js) ----------
  // Couleur, pictogramme et motifs d’arpège viennent de la matière du jeu principal (data/themes.js).
  const contenu = choisirFamille(),
    { classes, patients, niveaux } = contenu,
    theme = themes[contenu.matiere],
    dessins = { ...schemas, ...contenu.dessins };
  const medicaments = (k) => classes[k].slice(2);
  const classeDe = (nom) => Object.keys(classes).find((k) => medicaments(k).includes(nom));
  // « Propranolol, un bêtabloquant »
  const presenter = (nom) => `${nom}, ${classes[classeDe(nom)][0]}`;

  // Tampons du niveau 2 ; une famille n’a que ceux qui servent à ses retours.
  const gestes = {
    continuer: { nom: 'Continuer', fait: 'On continue', trait: 'M4 12.5 9.5 18 20 6.5' },
    remplacer: {
      nom: 'Remplacer',
      fait: 'On remplace',
      trait: 'M4 9h14m-4.5-4.500L18 9l-4.5 4.500M20 16H6m4.5-4L6 16l4.5 4',
    },
    arreter: { nom: 'Arrêter', fait: 'On arrête', trait: 'M8 3h8l5 5v8l-5 5H8l-5-5V8ZM8 12h8' },
    antidote: {
      nom: 'Antidote',
      attendu: 'un antidote',
      fait: 'On neutralise',
      trait: 'M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6ZM12 8v8M8 12h8',
    },
  };
  const retours = contenu.retours.map(
    ([geste, noms, moment, constat, precision, image, retenir]) => ({
      id: `${geste}-${noms[0]}-${image}`,
      geste,
      noms,
      moment,
      constat,
      precision,
      image,
      retenir,
    }),
  );
  for (const k in gestes) if (!retours.some((x) => x.geste === k)) delete gestes[k];
  [patients, retours].forEach((cartes, i) =>
    Object.assign(niveaux[i], { cartes, morceau: contenu.morceaux[i] }),
  );
  const retour = niveaux[1];

  // ---------- Progression par niveau : « su » vaut 1 quand tout est bon du premier coup, sans aide ----------
  const lire = (n) => {
    const vide = { su: {}, tempo: 0, record: 0, tour: {} };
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
      nomDuBilan('ordonnance'),
      niveaux.map((n) => [n.nom, sues(n, lire(n)), n.cartes.length]),
    );
  }

  // ---------- Musique ----------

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
    return niveau.paliers.filter((s) => partie.serie >= s).length + 1;
  }
  function jouerPas(pas, t) {
    const e = musique.pulse(
      pas,
      15 / partie.bpm,
      energie(t),
      theme,
      niveau.morceau,
      partie.serie >= niveau.paliers[2] ? 4 : 1,
      t,
    );
    if (e.drop) partie.drops.push(t);
    imprimer(t);
  }
  // Le bruit de l’imprimante : deux coups d’aiguilles par double croche, tant qu’une ligne sort.
  function imprimer(t) {
    const a = partie.carte,
      pas = 15 / partie.bpm,
      n = a?.lignes?.findIndex((l) => t > l.quand - 0.01 && t < l.quand + 8 * pas - 0.01) ?? -1;
    if (n < 0) return;
    musique.hit(t, 3400, 0.022, 0.075, 0.001, 3400, 'fx');
    musique.hit(t + pas / 2, 5200, 0.018, 0.05, 0.001, 5200, 'fx');
    // Retour du chariot : une note par ligne, qui monte dans l’accord.
    if (t < a.lignes[n].quand + pas * 0.9)
      musique.synth('chip', scaleNote(niveau.morceau, n * 2) + 24, t, pas * 0.8, 0.05, 'fx');
  }
  // Chaque bonne réponse monte d’une note dans l’accord, sur la prochaine double croche.
  function noteDe(rang) {
    const pas = 15 / partie.bpm,
      t = audio.currentTime + 0.01,
      quand = partie.debut + Math.ceil((t - partie.debut) / pas) * pas,
      midi = scaleNote(niveau.morceau, rang * 2) + 24;
    musique.synth('bell', midi, quand, pas * 3, 0.13, 'fx', 5000, false);
    musique.synth('triangle', midi - 12, quand, pas * 2, 0.1, 'fx');
  }
  function sonTampon() {
    const t = audio.currentTime;
    musique.kick(t, 0.5, true);
    musique.hit(t, 260, 0.13, 0.22, 0.002, 90, 'fx');
  }
  function sonFaux() {
    const t = audio.currentTime;
    musique.sfx('wrong');
    musique.dropBar = musique.buildBar = null;
    musique.tier = 0;
    partie.coupee = t + temps() * 2;
    voileSon.frequency.cancelScheduledValues(t);
    voileSon.frequency.setValueAtTime(500, t);
    voileSon.frequency.exponentialRampToValueAtTime(18000, t + 240 / partie.bpm);
  }

  // ---------- Partie ----------
  let partie = null,
    enPause = false,
    finA = 0;
  const temps = () => 60 / partie.bpm;
  const auHasard = (liste) =>
    liste
      .map((x) => [Math.random(), x])
      .sort((a, b) => a[0] - b[0])
      .map((x) => x[1]);
  // Ordre au hasard, sans deux gestes identiques de suite tant que c’est possible.
  function melanger(cartes) {
    const reste = auHasard(cartes),
      file = [];
    while (reste.length) {
      const avant = file.at(-1)?.geste,
        i = Math.max(
          0,
          reste.findIndex((x) => !avant || x.geste !== avant),
        );
      file.push(...reste.splice(i, 1));
    }
    return file;
  }
  // Une ordonnance pour ce patient. À barrer : d’abord ce qu’il a vu le moins souvent, de classes différentes
  // si possible. À garder : un médicament par groupe, sans associer bêtabloquant et non-dihydropyridine.
  function prescrire(x) {
    const vus = (sauve.tour[x.id] ??= {}),
      dangers = auHasard(
        x.barrer.flatMap(([noms, raison]) => noms.map((nom) => ({ nom, raison }))),
      ),
      sures = auHasard(x.garder),
      max = Math.min(x.max ?? 3, partie.aide ? 2 : 3, x.barrer.length + 1, dangers.length),
      // « rien » : la part des tirages où ce patient n’a aucune ligne dangereuse.
      voulu = Math.random() < (x.rien ?? 0) ? 0 : 1 + Math.floor(Math.random() * max),
      lignes = [],
      groupe = (nom) => classes[classeDe(nom)][1];
    while (lignes.length < voulu) {
      const deja = (l) => lignes.some((m) => classeDe(m.nom) === classeDe(l.nom));
      dangers.sort((a, b) => deja(a) - deja(b) || (vus[a.nom] ?? 0) - (vus[b.nom] ?? 0));
      const l = dangers.shift();
      vus[l.nom] = (vus[l.nom] ?? 0) + 1;
      lignes.push(l);
    }
    const gardees = [];
    for (const nom of sures) {
      const pris = gardees.map(groupe),
        g = groupe(nom),
        frein = classeDe(nom) === 'nondihydro',
        conflit =
          pris.includes(g) ||
          (frein && pris.includes('beta')) ||
          (g === 'beta' && gardees.some((m) => classeDe(m) === 'nondihydro'));
      if (!conflit && lignes.length + gardees.length < 4) gardees.push(nom);
    }
    // Peu de lignes sans danger pour ce patient : une de plus à barrer.
    while (
      voulu &&
      lignes.length + gardees.length < 4 &&
      dangers.length &&
      lignes.length < Math.max(2, 4 - x.garder.length)
    )
      lignes.push(dangers.shift());
    return auHasard([...lignes, ...gardees.map((nom) => ({ nom, raison: null }))]);
  }
  async function lancer() {
    ouvrirSon();
    await holdClock(audio, false);
    partie = {
      bpm: niveau.tempos[sauve.tempo],
      debut: audio.currentTime + 0.12,
      pas: 0, // prochaine double croche à programmer
      file: melanger(niveau.cartes),
      aide: aider(sauve, niveau.cartes),
      carte: null,
      change: 1, // mesure où arrive la carte suivante
      sues: new Set(),
      vues: new Set(),
      ratees: new Set(),
      drops: [],
      serie: 0,
      points: 0,
      coupee: 0,
      finie: false,
    };
    musique.resetArrangement();
    vider();
    $('accueil').hidden = $('bilan').hidden = true;
    $('pause').disabled = false;
    dire(
      aider(sauve, niveau.cartes)
        ? 'Si tu hésites, la bonne réponse s’allume.'
        : 'Réponds avant la fin de la barre.',
    );
    mesurer();
  }
  function suivante(quand) {
    const x = partie.file.shift();
    if (!x) {
      finir();
      return;
    }
    const mesureDe = temps() * 4,
      // Première rencontre : la réponse s’allume si elle tarde.
      neuve = !partie.vues.has(x.id) && nouvelle(sauve, x),
      // Deux erreurs de suite : l’aide revient, plus tôt.
      aRevoir = perdue(sauve, x.id),
      a = {
        x,
        get essai() {
          return neuve && aideActive;
        },
        perdue: aRevoir,
        debut: quand,
        libre: quand + 0.15, // un appui parti pour la carte précédente ne compte pas
        fin: quand + mesureDe * ((neuve && aideActive) || aRevoir ? 7 : niveau === retour ? 4 : 5),
        sonne: 0, // moment où l’ordonnance est délivrée, ou le tampon donné
        revele: false,
        fautes: 0,
        aidee: false,
        guide: null,
        secours: quand + (mesureDe * (niveau === retour ? 1.5 : 2.5)) / (aRevoir ? 2 : 1),
      };
    partie.vues.add(x.id);
    partie.change = Infinity;
    partie.carte = a;
    if (niveau === retour) {
      const tour = sauve.tour[x.id] ?? 0;
      sauve.tour[x.id] = (tour + 1) % x.noms.length;
      a.nom = x.noms[tour % x.noms.length];
      a.choix = a.corrige = null;
    } else
      a.lignes = prescrire(x).map((l, i) => ({
        ...l,
        etat: '', // juste, faux, montre, livre
        quand: quand + temps() * 2 * i,
      }));
    vider();
    poser(a);
    dire(niveau === retour ? `${a.nom} : que fais-tu ?` : `${x.qui} : quelles lignes barrer ?`);
  }

  const aBarrer = (a) => a.lignes.filter((l) => l.raison);
  // Niveau 1 : un trait sur une ligne. Il est définitif.
  function barrer(i) {
    const a = partie?.carte,
      l = a?.lignes?.[i];
    if (!l || enPause || a.sonne || partie.finie) return;
    const t = audio.currentTime;
    if (t < a.libre || t < l.quand || l.etat) return;
    if (l.raison) {
      l.etat = 'juste';
      noteDe(aBarrer(a).filter((m) => m.etat === 'juste').length);
      dire(`✓ ${presenter(l.nom)} : ${l.raison}.`, 'oui');
      a.secours = t + temps() * 3;
      guider(null);
    } else {
      l.etat = 'faux';
      a.fautes++;
      partie.serie = 0;
      sonFaux();
      dire(`✗ ${presenter(l.nom)} : rien ne s’y oppose chez ce patient.`, 'non');
      mesurer();
    }
    marquer(i);
  }
  // « Asthme sévère : aucun bêtabloquant… » devient « Aucun bêtabloquant… » quand le patient est déjà nommé.
  const regle = (x) =>
    x.geste ? x.retenir : x.retenir.replace(/^[^:.]* : (\p{L})/u, (m, l) => l.toUpperCase());
  const imprimee = (a, t) => a.lignes.every((l) => t >= l.quand);
  // Le tampon tombe sur le temps suivant.
  function delivrer() {
    const a = partie?.carte;
    if (!a?.lignes || enPause || a.sonne || partie.finie) return;
    const t = audio.currentTime;
    if (t < a.libre || !imprimee(a, t)) return;
    const n = Math.ceil((t + 0.02 - a.debut) / temps());
    a.sonne = Math.min(a.fin, a.debut + n * temps());
    guider(null);
    $('tampons').children[0].classList.add('presse');
  }
  // Niveau 2 : un des trois tampons.
  function tamponner(geste) {
    const a = partie?.carte;
    if (!a?.nom || enPause || a.sonne || partie.finie || audio.currentTime < a.libre) return;
    a.choix = geste;
    a.sonne = audio.currentTime;
    reveler();
  }
  // La carte est jouée : correction, compteurs, puis la suivante au début d’une mesure.
  function reveler() {
    const a = partie.carte,
      { x } = a,
      t = audio.currentTime;
    a.revele = true;
    guider(null);
    let rate, texte;
    if (niveau === retour) {
      rate = a.choix !== x.geste;
      if (rate) a.fautes = 1;
      if (a.choix) {
        etatTampon(a.choix, rate ? 'faux' : 'juste');
        cacheter(gestes[a.choix].fait, rate ? 'faux' : 'juste');
      }
      if (rate) a.corrige = a.choix ? t + 0.8 : t;
      const { nom, attendu = nom.toLowerCase() } = gestes[x.geste];
      texte = `${rate ? `✗ Il fallait ${attendu}` : `✓ ${nom}`}. ${x.retenir}`;
      if (!rate) noteDe(Math.min(7, partie.serie));
    } else {
      const oublis = aBarrer(a).filter((l) => !l.etat);
      rate = a.fautes || oublis.length;
      for (const l of a.lignes) l.etat ||= l.raison ? 'montre' : 'livre';
      a.lignes.forEach((l, i) => marquer(i));
      cacheter(rate ? 'À revoir' : 'Délivrée', rate ? 'faux' : 'juste');
      texte = oublis.length
        ? `✗ Oublié : ${oublis.map((l) => l.nom).join(' et ')}. ${regle(x)}`
        : `${rate ? '✗' : '✓'} ${x.retenir}`;
      $('tampons').children[0].disabled = true;
    }
    sonTampon();
    if (rate && !(niveau !== retour && a.fautes)) sonFaux();
    if (!rate) {
      const avance = Math.max(0, (a.fin - a.sonne) / (temps() * 4));
      partie.serie++;
      partie.points +=
        (a.aidee ? 50 : 100) * (a.lignes ? aBarrer(a).length : 1) +
        Math.round(avance) * 25 +
        Math.min(10, partie.serie) * 10;
      if (partie.serie % 5 === 0) feliciter(`Série de ${partie.serie}`);
    } else partie.serie = 0;
    // Répondue avec l’aide ou ratée, la carte revient bientôt.
    if (rate || a.aidee) partie.file.splice(Math.min(partie.file.length, 3), 0, x);
    else partie.sues.add(x.id);
    if (rate && !a.essai) {
      partie.ratees.add(x.id);
      sauve.su[x.id] = 0;
    } else if (!rate && !a.aidee && !partie.ratees.has(x.id)) sauve.su[x.id] = 1;
    compterErreur(sauve, x.id, !rate, a.aidee);
    garder();
    dire(texte, rate ? 'non' : 'oui');
    mesurer();
    // Le temps de lire : plus long après une erreur ou à la première rencontre.
    const pause = rate || a.essai ? 3 : 1.5,
      mesureDe = temps() * 4;
    partie.change = Math.max(
      Math.ceil(partie.pas / 16),
      Math.ceil((a.sonne - partie.debut) / mesureDe + pause - 0.02),
    );
  }
  function finir() {
    partie.finie = true;
    partie.carte = null;
    const { cartes } = niveau,
      n = cartes.length,
      ratees = cartes.filter((x) => partie.ratees.has(x.id)),
      record = partie.points > sauve.record,
      titre = (x) => (niveau === retour ? x.constat : x.qui);
    sauve.record = Math.max(sauve.record, partie.points);
    let suite;
    if (ratees.length)
      suite = `${ratees.length > 1 ? 'Ceux-ci ne sont pas encore sus : réussis-les' : 'Celui-ci n’est pas encore su : réussis-le'} du premier coup au prochain passage.${ralentir(sauve, niveau.tempos, ratees.length, n)}`;
    else if (sauve.tempo < niveau.tempos.length - 1) {
      sauve.tempo++;
      suite = `Le tempo passe de ${partie.bpm} à ${niveau.tempos[sauve.tempo]}.`;
    } else suite = 'C’est le tempo maximal : ce niveau est terminé.';
    garder();
    musique.releasePad();
    if (!ratees.length) musique.jingle('promote', sauve.tempo);
    $('titre').textContent = ratees.length
      ? `${n - ratees.length} ${niveau.unite.toLowerCase()} sur ${n} du premier coup`
      : niveau === retour
        ? 'Suivi parfait'
        : 'Officine sans faute';
    $('texte').textContent =
      `${partie.points.toLocaleString('fr-FR')} points${record ? ', ton record' : ''}. ${suite}`;
    $('revoir').innerHTML = ratees
      .map(
        (x) =>
          `<li><b>✗ ${niveau === retour ? `${x.constat} : ${gestes[x.geste].nom.toLowerCase()}` : x.qui}</b>. ${regle(x)}</li>`,
      )
      .join('');
    const signe = (x) =>
      partie.ratees.has(x.id)
        ? `<span class="rate">✗ ${titre(x)}</span>`
        : `<span class="su">✓ ${titre(x)}</span>`;
    $('carnet').innerHTML = cartes
      .map(
        (x) =>
          `<tr><th>${signe(x)}</th><td>${niveau === retour ? `<b>${gestes[x.geste].nom}</b>. ${x.retenir}` : regle(x)}</td></tr>`,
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
      if (partie.pas === partie.change * 16) suivante(Math.max(t, quand));
      if (partie.finie) return;
      if (quand > t - 0.05) jouerPas(partie.pas, Math.max(t, quand));
      partie.pas++;
    }
    const a = partie.carte;
    if (!a) return;
    a.lignes?.forEach((l, i) => {
      if (l.sortie || t < l.quand) return;
      l.sortie = true;
      $('papier').querySelectorAll('.ligne')[i].classList.add('imprimee');
      if (i === a.lignes.length - 1) $('tampons').children[0].disabled = false;
    });
    if (!a.sonne && t >= a.fin) a.sonne = a.fin;
    if (a.sonne && !a.revele && t >= a.sonne) reveler();
    if (a.corrige && t >= a.corrige) {
      a.corrige = null;
      etatTampon(a.x.geste, 'montre');
      cacheter(gestes[a.x.geste].fait, 'montre');
    }
    if ((a.essai || a.perdue) && !a.sonne && !a.guide && t >= a.secours) {
      a.aidee = true;
      // La ligne à barrer s’allume ; quand il n’y en a plus, c’est « Délivrer ».
      if (a.lignes) {
        const i = a.lignes.findIndex((l) => l.raison && !l.etat && t >= l.quand);
        guider(i < 0 ? 'delivrer' : i);
      } else guider(a.x.geste);
    }
    $('distance').value = a.sonne ? 0 : Math.max(0, Math.min(1, (a.fin - t) / (a.fin - a.debut)));
  }
  setInterval(horloge, 25);

  // ---------- Comptoir ----------
  function dessin({ cadre, trait, cible, mots = [] }) {
    const [, , l, h] = cadre;
    return `<svg viewBox="${cadre.join(' ')}" style="--trait:${(Math.max(l, h * 1.2) / 21).toFixed(2)}" aria-hidden="true">${morceauxDe(
      trait,
    )
      .map(
        ([chemin, x = 0, y = 0, e = 1]) =>
          `<path d="${chemin}" transform="translate(${x} ${y}) scale(${e})"/>`,
      )
      .join('')}<path class="cible" d="${cible}"/>${mots
      .map(([x, y, mot, corps]) => `<text x="${x}" y="${y}" font-size="${corps}">${mot}</text>`)
      .join('')}</svg>`;
  }
  const relancer = (e, classe) => {
    e.classList.remove(classe);
    void e.offsetWidth;
    e.classList.add(classe);
  };
  function vider() {
    $('cachet').className = 'cachet';
    $('papier').innerHTML = '';
    $('patient').hidden = $('boite').hidden = $('feuille').hidden = true;
    $('tampons').innerHTML =
      niveau === retour
        ? Object.entries(gestes)
            .map(
              ([k, { nom, trait }], i) =>
                `<button type="button" data-k="${k}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="${trait}"/></svg>${nom}<kbd>${i + 1}</kbd></button>`,
            )
            .join('')
        : `<button type="button" data-k="delivrer" disabled><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 3h8v5l-2 4v2h-4v-2L8 8ZM4 14h16v4H4ZM4 21h16"/></svg>Délivrer<kbd>Entrée</kbd></button>`;
  }
  // Pose la carte : le patient et sa feuille, ou la boîte et le compte rendu.
  function poser(a) {
    const { x } = a;
    $('feuille').hidden = false;
    if (niveau === retour) {
      $('boite').hidden = false;
      ecrireBoite($('dci'), $('noms'), a.nom, contenu.formes?.[a.nom]);
      $('formule').setAttribute('aria-label', `Formule développée : ${a.nom}`);
      relancer($('boite'), 'entre');
      $('papier').innerHTML =
        `<div class="entete">${x.moment}</div><div class="retour-patient"><div class="image">${dessin(dessins[x.image])}</div><strong>${lier(x.constat)}</strong><span>${x.precision}</span></div>`;
      cadrer();
    } else {
      $('patient').hidden = false;
      $('image').innerHTML = dessin(dessins[x.image]);
      $('qui').textContent = x.qui;
      relancer($('patient'), 'entre');
      $('papier').style.setProperty('--duree', `${temps() * 2}s`);
      $('papier').innerHTML =
        `<div class="entete titre">Ordonnance</div><ol class="lignes">${a.lignes
          .map(
            ({ nom }, i) =>
              `<li><button class="ligne" type="button" data-i="${i}" aria-label="Barrer ${nom}"><span class="mots"><b></b><small></small></span><span class="signe" aria-hidden="true"></span></button></li>`,
          )
          .join('')}</ol>`;
      ecrireLignes(a);
    }
    relancer($('papier'), 'entre');
  }
  function ecrireLignes(a) {
    $('papier')
      .querySelectorAll('.ligne')
      .forEach((e, i) => {
        const [b, noms] = e.firstChild.children,
          { nom } = a.lignes[i];
        b.textContent = nom;
        noms.innerHTML =
          ecrireForme(contenu.formes?.[nom], 13) +
          marquesDe(nom, 15, 10)
            .map(([marque, px, r]) => `<span data-px="${px}">${marque}<sup>${r}</sup></span>`)
            .join('');
        // Des marques trop longues pour la feuille se resserrent.
        const place = e.clientWidth - e.lastChild.offsetWidth - 16;
        let k = 1;
        do {
          for (const m of noms.children) m.style.fontSize = `${Math.max(9, m.dataset.px * k)}px`;
          k -= 0.05;
        } while (k > 0.6 && noms.scrollWidth > place);
        // Plutôt que des noms illisibles, les moins délivrés s’effacent.
        while (noms.children.length > 1 && noms.scrollWidth > place) noms.lastChild.remove();
        // Le nom ensuite : sa largeur se mesure une fois les marques à leur place.
        b.style.fontSize = '';
        b.style.fontSize = `${parseFloat(getComputedStyle(b).fontSize) * Math.min(1, place / b.scrollWidth)}px`;
      });
  }
  const signes = { juste: '✓', faux: '✗', montre: '', livre: '✓' };
  function marquer(i) {
    const { etat, nom } = partie.carte.lignes[i],
      e = $('papier').querySelectorAll('.ligne')[i];
    e.classList.add(etat);
    e.querySelector('.signe').textContent = signes[etat];
    e.setAttribute(
      'aria-label',
      `${nom} : ${{ juste: 'barré, juste', faux: 'barré à tort', montre: 'à barrer, oublié', livre: 'délivré' }[etat]}`,
    );
  }
  const etatTampon = (k, etat) => $('tampons').querySelector(`[data-k="${k}"]`).classList.add(etat);
  function cacheter(texte, etat) {
    const e = $('cachet');
    e.textContent = texte;
    e.className = 'cachet';
    void e.offsetWidth;
    e.classList.add(etat);
  }
  // Aide de la première rencontre : une ligne ou un tampon s’allume ; null éteint tout.
  function guider(cible) {
    partie.carte.guide = cible === null ? null : { cible };
    for (const e of document.querySelectorAll('.guide')) e.classList.remove('guide');
    if (cible === null) return;
    (typeof cible === 'number'
      ? $('papier').querySelectorAll('.ligne')[cible]
      : $('tampons').querySelector(`[data-k="${cible}"]`)
    ).classList.add('guide');
  }
  function feliciter(texte) {
    const b = $('bravo');
    b.textContent = texte;
    b.className = '';
    void b.offsetWidth;
    b.className = 'vu';
  }
  function mesurer() {
    $('quoi').textContent = niveau.unite;
    $('mSues').textContent = `${partie?.sues.size ?? 0} / ${niveau.cartes.length}`;
    $('mSerie').textContent = partie?.serie ?? 0;
    $('mTempo').textContent = partie?.bpm ?? niveau.tempos[sauve.tempo];
  }
  // Pas de deux-points seuls en début de ligne.
  const dire = (texte, genre = '') => {
    $('dit').textContent = lier(texte);
    $('dit').toggleAttribute('data-long', texte.length > 105);
    $('dit').className = genre;
  };

  // ---------- Dessin : l’officine et le pouls, puis la formule sur la boîte ----------
  const toile = $('toile'),
    c = toile.getContext('2d'),
    f = $('formule').getContext('2d'),
    teinte = theme.hue,
    accent = `hsl(${teinte} 83% 77%)`;
  let L = 0,
    H = 0,
    fond = null,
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
    if (partie?.carte?.nom) {
      ajusterBoite($('dci'), $('noms'));
      cadrer();
    } else if (partie?.carte) ecrireLignes(partie.carte);
    dessiner();
  }
  // La formule tient dans la face de la boîte, dont la taille suit l’écran.
  function cadrer() {
    const face = $('formule').parentElement.getBoundingClientRect(),
      d = Math.min(2, devicePixelRatio || 1);
    cadreFormule = {
      x: face.width / 2,
      y: face.height / 2,
      l: face.width - 12,
      h: face.height - 12,
    };
    $('formule').width = Math.round(face.width * d);
    $('formule').height = Math.round(face.height * d);
    f.setTransform(d, 0, 0, d, 0, 0);
    traceFormule = -1;
  }
  function dessiner() {
    if (!L || !H || !fond) return;
    const enJeu = partie && !partie.finie,
      t = enJeu ? audio.currentTime : 0,
      a = enJeu ? partie.carte : null,
      battue = enJeu && !calme ? Math.max(0, (t - partie.debut) / temps()) : 0;
    c.drawImage(fond, 0, 0, L, H);
    const dernier = enJeu ? partie.drops.findLast((d) => d <= t) : undefined,
      drop = dernier === undefined || calme ? 0 : Math.max(0, 1 - (t - dernier) / 1.1);
    if (drop) {
      c.fillStyle = `hsl(${teinte} 83% 70% / ${0.2 * drop})`;
      c.fillRect(0, 0, L, H);
    }
    contenu.animer(c, { L, H, teinte, centre: L / 2 }, battue, enJeu ? 1 - (battue % 1) : 0);
    // La formule se construit en quatre temps.
    if (a?.nom && traceFormule < 1 && cadreFormule) {
      const part = calme ? 1 : Math.max(0.01, Math.min(1, (t - a.debut) / (temps() * 4)));
      if (part !== traceFormule) {
        f.clearRect(0, 0, 2000, 2000);
        dessinerFormule(f, a.nom, cadreFormule, { part, trait: accent, atomes: '#f2f5fb' });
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
  const agir = (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    if (b.dataset.i) barrer(+b.dataset.i);
    else if (b.dataset.k === 'delivrer') delivrer();
    else tamponner(b.dataset.k);
  };
  for (const zone of [$('papier'), $('tampons')]) {
    // À l’appui, pour rester dans le rythme ; « click » sans pointeur vient du clavier.
    zone.addEventListener('pointerdown', (e) => {
      if (e.button) return;
      e.preventDefault();
      agir(e);
    });
    zone.addEventListener('click', (e) => e.detail === 0 && agir(e));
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
      return a && (a.nom ?? `${a.x.qui} : ${a.lignes.map((l) => l.nom).join(', ')}`);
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
    // La position de la touche compte autant que son caractère (AZERTY sans Maj).
    const n = /^[1-4]$/.test(e.key) ? e.key : /^(?:Digit|Numpad)([1-4])$/.exec(e.code)?.[1];
    if (n) {
      e.preventDefault();
      if (niveau === retour) tamponner(Object.keys(gestes)[n - 1]);
      else barrer(n - 1);
    } else if (
      e.key === 'Enter' &&
      niveau !== retour &&
      // Sur un bouton atteint avec Tab, la touche appuie sur ce bouton.
      !document.activeElement.closest('button')
    ) {
      e.preventDefault();
      delivrer();
    }
  });
  function choisir(n) {
    niveau = n;
    sauve = lire(n);
    $('type').textContent = n.quoi;
  }
  function accueillir() {
    const n = sues(niveau, sauve),
      total = niveau.cartes.length;
    $('distance').value = 1;
    vider();
    dire(niveau === retour ? 'Les tampons sont toujours les mêmes.' : 'Un seul geste : barrer.');
    mesurer();
    $('famille').textContent = contenu.titre ?? theme.label;
    $('nomNiveau').textContent = `L’ordonnance · ${niveau.nom}`;
    $('niveaux').innerHTML = niveaux
      .map(
        (v, i) =>
          `<button type="button" data-n="${i}" aria-pressed="${v === niveau}">${v.nom}<small>${sues(v, lire(v))} / ${v.cartes.length} sus</small></button>`,
      )
      .join('');
    $('reprise').textContent = !sauve.record
      ? lier(niveau.depart)
      : n === total
        ? `Tout est su sans aide. Tempo actuel : ${niveau.tempos[sauve.tempo]} bpm.`
        : `Tu réussis déjà ${n} ${niveau.unite.toLowerCase().slice(0, n > 1 ? undefined : -1)} sur ${total} du premier coup.`;
    reglerAide(niveau.cle);
    taille();
  }
  choisir(niveaux[0]);
  accueillir();
}
