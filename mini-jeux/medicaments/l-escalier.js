'use strict';

// L’escalier : choisir la marche d’un traitement de fond d’après les signes, y poser les bonnes classes, puis décider
// trois mois plus tard. Au sommet, toucher la cible de chaque anticorps. La bonne marche et ce que devient la bronche
// viennent d’escalier.js ; les patients, d’escalier-notions.js.
// La musique suit l’escalier : un instrument de plus par marche, et tout est étouffé tant que la bronche est serrée.
{
  const $ = (id) => document.getElementById(id);
  const { CLASSES, MARCHES } = ESCALIER;
  const auHasard = (l) => l[Math.floor(Math.random() * l.length)];
  const entre = (v) =>
    Array.isArray(v) ? v[0] + Math.floor(Math.random() * (v[1] - v[0] + 1)) : v;
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
  for (const [k, noms] of Object.entries(MARQUES_ESCALIER)) marques[`marche-${k}`] = noms;

  let jeu,
    carte = null,
    bronche = { muscle: 0.06, gonfle: 0.05, mucus: 0 },
    glisse = 0; // la bronche en mouvement

  // ---------- La bronche ----------
  function ajusterMarches() {
    const { width, height } = $('marches').getBoundingClientRect();
    $('marches').setAttribute('viewBox', MARCHES_DESSIN.ajuster(width, height));
  }
  const peindreBronche = () => ($('bronche').innerHTML = SOUFFLE.bronche(bronche));
  function poserBronche(b) {
    cancelAnimationFrame(glisse);
    bronche = b;
    peindreBronche();
    etouffer();
  }
  function glisserBronche(b) {
    cancelAnimationFrame(glisse);
    if (calme) {
      poserBronche(b);
      return;
    }
    const de = bronche,
      debut = performance.now();
    (function image(t) {
      const p = Math.min(1, Math.max(0, (t - debut) / 900)),
        q = 1 - (1 - p) ** 3;
      bronche = Object.fromEntries(Object.keys(b).map((k) => [k, de[k] + (b[k] - de[k]) * q]));
      peindreBronche();
      etouffer();
      if (p < 1) glisse = requestAnimationFrame(image);
    })(debut);
  }

  // ---------- La musique ----------
  const voile = () => 700 + 5200 * (SOUFFLE.airDe(bronche) / 62) ** 2;
  const etouffer = () => jeu?.audio && carte && !carte.etat && jeu.voiler(true);
  const morceau = () => MORCEAUX_ESCALIER[jeu.niveau.morceau];
  // Une couche par marche ; la dernière est réservée au haut de l’escalier.
  const couche = () => {
    const x = carte?.cas;
    if (!x?.maladie) return Math.min(4, 2 + (jeu.partie?.serie >= 3) + (jeu.partie?.serie >= 6));
    return Math.min(4, 1 + Math.round((3 * x.ici) / MARCHES[x.maladie]));
  };
  let pas = 0,
    prochain = 0,
    partieEnCours = null;
  function horlogePropre(t) {
    const duree = 15 / morceau().bpm;
    if (partieEnCours !== jeu.partie || prochain < t - 0.5) {
      pas = partieEnCours === jeu.partie ? Math.ceil(pas / 16) * 16 : 0;
      partieEnCours = jeu.partie;
      prochain = t + 0.1;
    }
    while (prochain < t + 0.12) {
      jeu.pulser(pas++, duree, couche(), Math.max(t, prochain));
      prochain += duree;
    }
  }
  function note(degre, i = 0, son = 'bell') {
    if (!jeu?.audio) return;
    jeu.musique.synth(
      son,
      scaleNote(morceau(), degre) + 24,
      jeu.audio.currentTime + 0.01 + i * 0.07,
      0.3,
      0.07,
      'fx',
      4600,
      false,
    );
  }
  // Une brique posée : un coup sourd et la note de sa marche.
  function poserSon(n) {
    if (!jeu?.audio) return;
    jeu.musique.kick(jeu.audio.currentTime + 0.01, 0.5);
    note(n);
  }

  // ---------- L’écran ----------
  const lu = (html = '', genre = '') => {
    $('lu').innerHTML = html;
    $('lu').className = genre;
  };
  // Les signes : [petit dessin, texte, genre] ; « utile » en jaune, « mieux » en vert.
  function lister(lignes) {
    $('etat').innerHTML = lignes
      .map(
        ([dessin, texte, genre = '']) =>
          `<li class="${genre}">${MARCHES_DESSIN.signe(dessin)}<span>${lier(texte)}</span></li>`,
      )
      .join('');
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
  function barrer(id) {
    const b = jeu.bouton(id);
    if (!b) return;
    b.classList.remove('guide');
    b.classList.add('faux');
    b.disabled = true;
  }
  // Les noms commerciaux de ce qui est posé, chacun à la taille de sa part ; ensemble, sur une seule ligne.
  function ecrireMarques(maladie, n) {
    lu(
      marquesDe(`marche-${maladie}-${n}`, 20, 13)
        .map(([m, px, r]) => `<span data-px="${px}">${m}<sup>${r}</sup></span>`)
        .join(''),
      'marques',
    );
    const l = [...$('lu').children],
      cadre = $('lu').getBoundingClientRect();
    for (let k = 1; k > 0.5; k -= 0.05) {
      for (const x of l) x.style.fontSize = `${x.dataset.px * k}px`;
      if (
        l.at(-1).getBoundingClientRect().right <= cadre.right &&
        l[0].getBoundingClientRect().left >= cadre.left
      )
        break;
    }
  }

  // ---------- L’escalier et la personne ----------
  function dessinerMarches(etats = {}, ouvert = false) {
    const { cas } = carte,
      n = MARCHES[cas.maladie];
    cas.vu = [etats, ouvert];
    $('degres').innerHTML = MARCHES_DESSIN.escalier({ n, ici: cas.ici, etats, t: cas.t, ouvert });
  }
  // Les boutons viennent d’apparaître : l’escalier se redessine à la place qui lui reste.
  function reposer() {
    ajusterMarches();
    dessinerMarches(...carte.cas.vu);
    placer(carte.cas);
  }
  function placer({ mal }) {
    const { cas } = carte;
    cas.mal = mal;
    const n = MARCHES[cas.maladie],
      [x, y] = MARCHES_DESSIN.pieds(n, cas.ici);
    $('lui').innerHTML = SOUFFLE.personne({ ...cas.qui, mal, enceinte: cas.enceinte });
    $('lui').style.transform = `translate(${x}px, ${y}px) scale(${MARCHES_DESSIN.taille(n)})`;
  }

  // ---------- Une carte ----------
  // Rappelée pour le même patient quand l’aide change pendant la pause : seule l’aide change.
  function poser(c) {
    carte = c;
    c.cas ??= TIRER[c.notion.genre](c);
    jeu.dire('');
    lu();
    $('scene').dataset.genre = c.notion.genre;
    if (c.notion.genre !== 'cible') ajusterMarches();
    $('boite').hidden = c.notion.genre !== 'cible' || !!c.notion.titre;
    MONTRER[c.notion.genre](c);
  }
  function cesser() {
    cancelAnimationFrame(glisse);
    carte = null;
  }
  const quiEst = ({ maladie, enceinte }) =>
    enceinte
      ? auHasard(SOUFFLE.GENS.filter((x) => x.long))
      : auHasard(maladie === 'bpco' ? SOUFFLE.AGES : SOUFFLE.GENS);
  const TIRER = {
    marche: ({ notion: n, franc }) => {
      const s = Object.fromEntries(Object.entries(n.signes[franc]).map(([k, v]) => [k, entre(v)])),
        actuelle = Array.isArray(n.marche) ? n.marche[franc] : (n.marche ?? 0),
        asthme = n.maladie === 'asthme',
        justes = ESCALIER.marches(n.maladie, s, actuelle),
        t = { ...ESCALIER.RIEN, ...(actuelle ? ESCALIER.type(n.maladie, actuelle) : n.deja) },
        // Un asthmatique déjà traité et toujours gêné monte d’une marche : reste à savoir ce qu’on y ajoute.
        monte = asthme && actuelle;
      // Un seul bronchodilatateur dans la BPCO : l’un ou l’autre.
      // Le spray de secours reste dans la poche : il ne monte pas sur la marche.
      if (monte) t.courte = 0;
      if (!asthme && actuelle === 1 && Math.random() < 0.5) [t.cholin, t.longue] = [0, 1];
      return {
        maladie: n.maladie,
        enceinte: n.enceinte,
        s,
        actuelle,
        justes,
        ici: monte ? justes[0] : actuelle,
        marche: monte ? justes[0] : 0,
        bonnes: {},
        t,
        // Déjà sur la bonne marche, avec tout ce qu’il faut : rien à ajouter.
        reste: actuelle > 0 && ESCALIER.complet(n.maladie, justes[0], t) && justes[0] === actuelle,
        qui: quiEst(n),
        etape: monte ? 'traitement' : 'marche',
        rates: {},
      };
    },
    suivi: ({ notion: n, franc }) => {
      const marche = n.marches[franc],
        bpco = n.maladie === 'bpco',
        s = n.signes
          ? Object.fromEntries(Object.entries(n.signes).map(([k, v]) => [k, entre(v)]))
          : n.va
            ? { gene: franc ? 1 : 0, reveils: 0 }
            : [
                { gene: 6, reveils: 3 },
                { gene: 5, reveils: 1 },
                { gene: 3, reveils: 0 },
              ][franc],
        cas = {
          maladie: n.maladie,
          enceinte: n.enceinte,
          s,
          marche,
          mois: entre(n.mois?.[franc] ?? [3, 4]),
          ennui: n.ennui,
          ici: marche,
          t: ESCALIER.type(n.maladie, marche),
          qui: quiEst(n),
          etape: 'geste',
          rates: {},
        };
      cas.reglages = bpco
        ? {}
        : Object.fromEntries(
            Object.entries(REGLAGES_ESCALIER).map(([k, r]) => [
              k,
              k === n.ennui ? auHasard(n.autres ?? r.mal) : auHasard(r.va),
            ]),
          );
      cas.juste = ESCALIER.suivi(cas);
      return cas;
    },
    cible: () => ({ rates: {} }),
  };

  // ---------- 1 et 2. Lire les signes ----------
  const MALADIES = { asthme: 'Asthme', bpco: 'BPCO' };
  const fois = (n, mot = '') => (n ? `${n} par semaine${mot}` : 'aucun');
  // decisifs : les signes qui choisissent la marche, allumés tant que l’aide est là.
  function signesMarche({ cas, notion, cran }) {
    const { s, maladie } = cas,
      jaune = (oui) => (cran < 2 && oui ? 'utile' : ''),
      l = [];
    if (maladie === 'asthme') {
      l.push([
        'gene',
        `Gêne : ${s.gene} ${s.gene > 1 ? 'jours' : 'jour'} sur 7`,
        jaune(s.gene >= 5 || (cas.actuelle && s.gene > 2)),
      ]);
      l.push(['reveils', `Réveils : ${fois(s.reveils)}`, jaune(s.reveils)]);
      if (s.secours)
        l.push(['secours', `Secours : ${fois(s.secours)}`, jaune(cas.actuelle && s.secours > 2)]);
      if (s.vems) l.push(['vems', `VEMS : ${s.vems} %`, jaune(s.vems < 80)]);
      if (notion.depuis) l.push(['traitement', notion.depuis, jaune(true)]);
      if (cas.enceinte) l.push(['ventre', 'Enceinte de cinq mois', '']);
    } else {
      l.push(
        s.plat
          ? ['plat', 'S’arrête à plat pour souffler', jaune(true)]
          : ['cote', 'Essoufflé dans les côtes', jaune(!s.poussees)],
      );
      l.push(
        s.hopital
          ? ['hopital', 'Hospitalisé pour une poussée', jaune(true)]
          : [
              'poussees',
              s.poussees ? `Poussées : ${s.poussees} cette année` : 'Aucune poussée',
              jaune(s.poussees),
            ],
      );
      l.push(['eosino', `Éosinophiles : ${s.eosino}`, jaune(s.poussees)]);
      l.push(['vems', `VEMS : ${s.vems} %`, '']);
    }
    return l;
  }
  const MONTRER = {
    marche(c) {
      const { cas } = c;
      poserBronche(
        cas.reste
          ? { muscle: 0.62, gonfle: 0.4, mucus: 1 }
          : ESCALIER.bronche(cas.maladie, cas.justes.at(-1), cas.t),
      );
      lister(signesMarche(c));
      placer({ mal: true });
      if (cas.etape === 'marche') {
        jeu.demander(`${MALADIES[cas.maladie]} : quelle marche ?`);
        boutons([], null);
        dessinerMarches(etatsMarches(), true);
        return;
      }
      poserQuestionTraitement();
    },
    suivi(c) {
      const { cas, cran, notion } = c,
        { s } = cas,
        jaune = (oui) => (cran < 2 && oui ? 'utile' : ''),
        bien = ESCALIER.controle(s);
      cas.va = bien;
      poserBronche(
        bien
          ? ESCALIER.bronche(cas.maladie, cas.marche, cas.t)
          : { muscle: 0.62, gonfle: 0.55, mucus: 0 },
      );
      if (cas.maladie === 'bpco')
        lister([
          ['cote', 'Essoufflé dans les côtes, comme avant'],
          ['poussees', 'Aucune poussée'],
          ['pneumonies', `Pneumonies : ${s.pneumonies} cette année`, jaune(true)],
          ['eosino', `Éosinophiles : ${s.eosino}`, jaune(true)],
        ]);
      else
        lister([
          [
            'gene',
            s.gene ? `Gêne : ${s.gene} ${s.gene > 1 ? 'jours' : 'jour'} sur 7` : 'Aucune gêne',
            jaune(!bien && !cas.ennui),
          ],
          ['reveils', `Réveils : ${fois(s.reveils)}`, jaune(s.reveils && !cas.ennui)],
          [
            'mois',
            bien ? `Équilibré depuis ${cas.mois} mois` : `Sur cette marche depuis ${cas.mois} mois`,
            jaune(bien && !cas.enceinte && cas.marche > 1),
          ],
          ...(cas.enceinte ? [['ventre', 'Enceinte de quatre mois', jaune(true)]] : []),
          ...Object.entries(cas.reglages).map(([k, texte]) => [
            k,
            texte,
            jaune(k === notion.ennui),
          ]),
        ]);
      placer({ mal: !bien });
      dessinerMarches();
      demanderSuivi();
    },
    cible(c) {
      const { notion, cran, cas } = c;
      jeu.demander(
        notion.titre ? 'Où agit‑il ?' : `Où agit le ${notion.anticorps.toLowerCase()} ?`,
      );
      if (/^[aeiouéh]/i.test(notion.anticorps) && !notion.titre)
        jeu.demander(`Où agit l’${notion.anticorps.toLowerCase()} ?`);
      if (notion.titre) lister([['traitement', notion.titre, 'grand']]);
      else {
        lister([]);
        montrerBoite(notion.anticorps);
      }
      boutons([], null);
      $('cascade').innerHTML = MARCHES_DESSIN.cascade({
        etats: { ...cas.rates, ...(cran ? {} : { [notion.lieu]: 'guide' }) },
      });
    },
  };
  const etatsMarches = () => {
    const { cas, cran } = carte;
    return {
      ...(cran ? {} : Object.fromEntries(cas.justes.map((i) => [i, 'guide']))),
      ...cas.rates,
    };
  };

  // ---------- 1 et 2. La marche ----------
  // Pourquoi cette marche ne va pas : dit d’après les signes, sans nommer la bonne.
  function raisonMarche({ s, maladie, justes }, i) {
    const bas = i < justes[0];
    if (maladie === 'asthme') {
      if (bas)
        return s.reveils
          ? `Des réveils la nuit${s.vems < 80 ? ', et le souffle est bas' : ''} : il faut commencer plus haut.`
          : 'Une gêne presque tous les jours : il faut commencer plus haut.';
      return s.reveils && s.vems < 80
        ? 'La dernière marche attend l’échec des autres.'
        : justes[0] === 1
          ? 'Gêne rare, nuits calmes, souffle normal : c’est trop.'
          : 'Son souffle est encore bon : c’est trop haut pour commencer.';
    }
    if (bas)
      return justes[0] === 3
        ? `Des poussées et ${s.eosino} éosinophiles : il en faut plus.`
        : s.poussees
          ? 'Des poussées cette année : un seul ne suffira pas.'
          : 'Même à plat, le souffle manque : un seul ne suffira pas.';
    return i === 3
      ? s.poussees
        ? `Seulement ${s.eosino} éosinophiles : cette marche apporterait des pneumonies.`
        : 'Aucune poussée : le corticoïde de cette marche ne servirait à rien.'
      : 'Ni gêne à plat, ni poussée : un seul suffit.';
  }
  function toucherMarche(i) {
    if (!jeu.libre() || carte.notion.genre !== 'marche') return;
    const { cas } = carte;
    if (cas.etape !== 'marche' || cas.rates[i]) return;
    if (cas.justes.includes(i)) {
      cas.etape = 'traitement';
      cas.marche = i;
      cas.ici = i;
      cas.rates = {};
      cas.bonnes = { [i]: 'juste' };
      for (let k = 0; k < i; k++) note(k * 2, k);
      placer({ mal: true });
      jeu.dire('');
      // Il est déjà sur la bonne marche, avec tout ce qu’il lui faut.
      if (ESCALIER.complet(cas.maladie, i, cas.t)) {
        apres();
        jeu.juste(resumer());
      } else poserQuestionTraitement();
      return;
    }
    const phrase = raisonMarche(cas, i);
    if (jeu.reprise(`✗ ${phrase}`)) {
      cas.rates[i] = 'faux';
      dessinerMarches(etatsMarches(), true);
      return;
    }
    // Deuxième erreur : il va sur la bonne marche, avec tout ce qu’elle demande.
    cas.marche = cas.justes.at(-1);
    cas.bonnes = { ...cas.rates, [i]: 'faux', [cas.marche]: 'juste' };
    montrerReponse();
    jeu.faux(resumer());
  }

  // ---------- 1 et 2. Ce qu’on y pose ----------
  function poserQuestionTraitement() {
    const { cas, cran, notion } = carte;
    jeu.demander(
      cas.actuelle && cas.maladie === 'asthme'
        ? `La marche ${cas.actuelle} ne suffit plus : qu’ajoutes‑tu ?`
        : cas.actuelle || notion.deja
          ? `Marche ${cas.marche} : qu’ajoutes‑tu ?`
          : `Marche ${cas.marche} : que poses‑tu ?`,
    );
    dessinerMarches(cas.bonnes);
    boutons(
      Object.entries(CLASSES).map(([id, k]) => ({ id, nom: k.nom, genre: id })),
      choisirClasse,
    );
    marquerPosees();
    if (!cran) guider();
    for (const k in cas.rates) barrer(k);
    reposer();
  }
  // Une classe déjà posée ne se reprend pas, sauf le corticoïde de l’asthme : sa dose peut monter.
  function marquerPosees() {
    const { cas } = carte;
    for (const b of $('reponses').children) {
      const k = b.dataset.id,
        la = cas.t[k] > 0;
      b.classList.toggle('pose', la);
      if (la) b.disabled = k !== 'cort' || cas.maladie === 'bpco';
    }
  }
  function guider() {
    const { cas } = carte,
      il = ESCALIER.manque(cas.maladie, cas.marche, cas.t);
    for (const b of $('reponses').children) b.classList.toggle('guide', il.includes(b.dataset.id));
  }
  const RAISONS = {
    trop: 'Une petite dose suffit ici.',
    tot: 'Trop tôt : l’anticholinergique attend le haut de l’escalier.',
    pneumonie: 'Sur cette marche, un corticoïde n’apporterait que des pneumonies.',
    secours: 'Il soulage quelques heures : dans la poche, oui, mais pas comme traitement de fond.',
  };
  const DOUCEURS = {
    doubler: 'Possible, mais on préfère ajouter une autre classe avant d’augmenter la dose.',
    dose: 'Il viendra après : on augmente d’abord la dose de corticoïde.',
    forte: 'Possible quelque temps, avec le pneumologue. Mais quelle classe ajouter ?',
  };
  function choisirClasse(k) {
    const { cas } = carte,
      { maladie, marche } = cas;
    const verdict = ESCALIER.ajouter(maladie, marche, cas.t, k);
    if (DOUCEURS[verdict]) {
      jeu.dire(DOUCEURS[verdict]);
      return;
    }
    if (verdict === 'bon') {
      cas.t = ESCALIER.avec(cas.t, k);
      poserSon(Object.values(cas.t).reduce((a, b) => a + b) * 2 - 2);
      dessinerMarches(cas.bonnes);
      glisserBronche(ESCALIER.bronche(maladie, marche, cas.t));
      if (ESCALIER.complet(maladie, marche, cas.t)) {
        gagner();
        return;
      }
      marquerPosees();
      if (!carte.cran) guider();
      jeu.dire(encore(k));
      return;
    }
    const phrase = RAISONS[verdict];
    if (jeu.reprise(`✗ ${phrase}`)) {
      cas.rates[k] = 'faux';
      barrer(k);
      return;
    }
    jeu.corriger(null, k);
    cas.t = { ...cas.t };
    for (const x of ESCALIER.manque(maladie, marche, cas.t)) jeu.bouton(x)?.classList.add('juste');
    montrerReponse();
    jeu.faux(resumer());
  }
  // Ce qui reste à faire, dit par la bronche.
  function encore(k) {
    const { cas } = carte;
    if (cas.maladie === 'asthme') {
      if (!cas.t.cort)
        return 'Le muscle se relâche, mais la muqueuse reste gonflée. Que faut‑il encore ?';
      if (!cas.t.longue && !cas.t.courte)
        return 'La muqueuse dégonfle, mais le muscle serre encore.';
      return 'Mieux, mais pas encore assez pour cette marche.';
    }
    return k === 'cort'
      ? 'Seul, il ne suffit pas : le muscle serre toujours.'
      : 'Le muscle se relâche un peu. Que faut‑il encore ?';
  }
  // Le traitement complet, posé d’un coup, après une seconde erreur.
  function montrerReponse() {
    const { cas } = carte;
    cas.ici = cas.marche;
    const choisie = cas.etape === 'marche';
    if (!ESCALIER.complet(cas.maladie, cas.marche, cas.t))
      cas.t = { ...ESCALIER.type(cas.maladie, cas.marche), courte: cas.marche < 3 ? 1 : 0 };
    if (cas.maladie === 'bpco') cas.t.courte = 0;
    if (choisie) {
      boutons(
        Object.entries(CLASSES).map(([id, k]) => ({ id, nom: k.nom, genre: id })),
        null,
      );
      jeu.corriger();
      for (const k in CLASSES) if (cas.t[k]) jeu.bouton(k).classList.add('juste');
      ajusterMarches();
    }
    apres();
  }
  // Trois mois après : la bronche ouverte, les signes d’avant et d’après.
  function apres() {
    const { cas } = carte,
      { s, maladie, marche } = cas;
    dessinerMarches(cas.bonnes);
    ecrireMarques(maladie, marche);
    if (cas.reste) return;
    placer({ mal: false });
    glisserBronche(ESCALIER.bronche(maladie, marche, cas.t));
    const l = [];
    if (maladie === 'asthme') {
      l.push(
        ['mois', 'Trois mois après', 'neutre'],
        ['gene', `Gêne : ${s.gene} → ${s.gene > 3 ? 1 : 0} jour sur 7`, 'mieux'],
      );
      if (s.reveils) l.push(['reveils', `Réveils : ${s.reveils} → 0`, 'mieux']);
      if (s.secours)
        l.push(['secours', `Secours : ${s.secours} → ${s.secours > 4 ? 1 : 0}`, 'mieux']);
    } else {
      l.push(
        ['mois', 'Un an après', 'neutre'],
        [
          'cote',
          s.plat ? 'Marche à plat sans s’arrêter' : 'Monte les côtes sans s’arrêter',
          'mieux',
        ],
      );
      if (s.poussees) l.push(['poussees', `Poussées : ${s.poussees} → ${s.poussees - 1}`, 'mieux']);
    }
    lister(l);
  }
  function resumer() {
    const { cas, notion } = carte,
      { maladie, marche } = cas;
    return `${cas.reste ? 'On reste sur la marche 2' : maladie === 'asthme' && marche < 3 ? 'Marches 1 et 2' : `Marche ${marche}`} : ${notion.phrase}`;
  }
  function gagner() {
    jeu.corriger(null);
    for (const k in CLASSES)
      if (carte.cas.t[k] && !carte.cas.rates[k]) jeu.bouton(k)?.classList.add('juste');
    apres();
    jeu.juste(resumer());
  }

  // ---------- 3. Trois mois plus tard ----------
  const GESTES = {
    monter: '↑ Monter',
    rester: '= Rester',
    descendre: '↓ Descendre',
    regler: 'Régler autre chose',
  };
  function raisonSuivi(cas, id) {
    const { va, ennui, enceinte, marche, mois, maladie } = cas;
    if (maladie === 'bpco')
      return id === 'regler'
        ? 'Rien d’autre à régler : regarde ses pneumonies et ses éosinophiles.'
        : 'Deux pneumonies dans l’année : une des trois classes lui fait plus de mal que de bien.';
    if (va) {
      if (id === 'monter')
        return 'Ni gêne ni réveil : monter n’apporterait que des effets indésirables.';
      if (id === 'regler') return 'Tout est bien pris, et rien ne le gêne.';
      if (id === 'rester')
        return `${mois} mois d’équilibre : le traitement est peut‑être plus fort qu’il ne faut.`;
      return marche === 1
        ? 'Plus bas que la marche 1, il n’y a plus de corticoïde.'
        : enceinte
          ? 'Pas pendant la grossesse : une crise serait pire.'
          : 'Trop tôt : cet équilibre est tout récent.';
    }
    if (id === 'descendre') return 'Encore une gêne : ce n’est pas le moment de descendre.';
    if (id === 'rester') return 'Encore une gêne : on ne peut pas en rester là.';
    if (id === 'regler')
      return 'Boîte, geste, tabac, autres médicaments : tout va bien de ce côté.';
    return 'Avant de monter, cherche ce qui empêche son traitement d’agir.';
  }
  function demanderSuivi() {
    const { cas, cran, notion } = carte;
    if (cas.etape === 'geste') {
      jeu.demander(`${MALADIES[cas.maladie]}, marche ${cas.marche} : que fais‑tu ?`);
      boutons(
        Object.entries(GESTES).map(([id, nom]) => ({ id, nom, guide: !cran && id === cas.juste })),
        (id) => {
          if (id !== cas.juste) {
            rater(id, raisonSuivi(cas, id), cas.juste);
            return;
          }
          if (id === 'regler') {
            cas.etape = 'reglage';
            cas.rates = {};
            note(4);
            jeu.dire('');
            demanderSuivi();
            return;
          }
          jeu.corriger(id);
          agir();
          jeu.juste(direSuivi());
        },
      );
    } else {
      jeu.demander('Quoi donc ?');
      boutons(
        Object.entries(REGLAGES_ESCALIER).map(([id, r]) => ({
          id,
          nom: r.nom,
          guide: !cran && id === notion.ennui,
        })),
        (id) => {
          if (id !== notion.ennui) {
            rater(id, `« ${cas.reglages[id]} » : rien à redire.`, notion.ennui);
            return;
          }
          jeu.corriger(id);
          agir();
          jeu.juste(direSuivi());
        },
      );
    }
    for (const k in cas.rates) barrer(k);
  }
  const direSuivi = () => {
    const { cas, notion } = carte,
      debut = {
        monter: `On monte à la marche ${cas.marche + 1}`,
        rester: `On reste sur la marche ${cas.marche}`,
        descendre: `On descend à la marche ${cas.marche - 1}`,
        regler: 'On ne monte pas',
      }[cas.juste];
    return `${debut} : ${notion.phrase}`;
  };
  // Le patient après la bonne décision.
  function agir() {
    const { cas, notion } = carte;
    cas.ici += { monter: 1, descendre: -1 }[cas.juste] ?? 0;
    cas.t = ESCALIER.type(cas.maladie, cas.ici);
    dessinerMarches({ [cas.ici]: 'juste' });
    placer({ mal: false });
    glisserBronche(ESCALIER.bronche(cas.maladie, cas.ici, cas.t));
    for (let k = 0; k < cas.ici; k++) note(k * 2, k);
    if (notion.ennui) {
      const i = Object.keys(cas.reglages).indexOf(notion.ennui) + 3;
      $('etat').children[i]?.classList.add('utile');
    }
  }
  // Une erreur : la première laisse choisir encore, la seconde montre la réponse.
  function rater(id, phrase, bon) {
    const { cas } = carte;
    if (jeu.reprise(`✗ ${phrase}`)) {
      cas.rates[id] = 'faux';
      barrer(id);
      return;
    }
    jeu.corriger(bon, id);
    agir();
    jeu.faux(direSuivi());
  }

  // ---------- 4. Tout en haut ----------
  // Ce qui s’éteint sous chaque anticorps.
  const SOUS = {
    tslp: ['ril4', 'il5', 'ige', 'b', 'mast', 'eos'],
    ril4: ['b', 'ige', 'mast'],
    il5: ['eos'],
    ril5: ['eos'],
    ige: ['mast'],
  };
  function toucherLieu(id) {
    if (!jeu.libre() || carte.notion.genre !== 'cible' || carte.cas.rates[id]) return;
    const { cas, notion } = carte,
      phrase = `${notion.titre ? '' : `${notion.anticorps} : `}${notion.phrase}`,
      montrer = (etats) =>
        ($('cascade').innerHTML = MARCHES_DESSIN.cascade({
          etats,
          pose: notion.lieu,
          eteints: SOUS[notion.lieu],
        }));
    const fin = (etats) => {
      montrer(etats);
      if (notion.titre) {
        $('boite').hidden = false;
        montrerBoite(notion.anticorps);
      }
    };
    if (id === notion.lieu) {
      [9, 7, 4, 2, 0].forEach((d, i) => note(d, i));
      fin({ ...cas.rates, [id]: 'juste' });
      jeu.juste(phrase[0].toUpperCase() + phrase.slice(1));
      return;
    }
    if (jeu.reprise(`✗ ${LIEUX_ESCALIER[id][1]}`)) {
      cas.rates[id] = 'faux';
      $('cascade').innerHTML = MARCHES_DESSIN.cascade({
        etats: { ...(carte.cran ? {} : { [notion.lieu]: 'guide' }), ...cas.rates },
      });
      return;
    }
    fin({ ...cas.rates, [id]: 'faux', [notion.lieu]: 'juste' });
    jeu.faux(phrase[0].toUpperCase() + phrase.slice(1));
  }
  const formule = $('formule');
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
      { x: face.width / 2, y: face.height / 2, l: face.width * 0.9, h: face.height * 0.88 },
      {
        trait: getComputedStyle(document.documentElement).getPropertyValue('--accent') || '#8ff0dc',
        atomes: '#e6edff',
      },
    );
  }
  function montrerBoite(nom) {
    ecrireBoite($('dci'), $('noms'), nom);
    formule.setAttribute('aria-label', `Formule développée : ${nom}`);
    dessinerFormuleDe(nom);
  }

  // ---------- Toucher la scène ----------
  const touche = (racine, cle, action) =>
    racine.addEventListener('pointerdown', (e) => {
      const x = e.target.closest?.(`[data-${cle}]`)?.dataset[cle];
      if (!x) return;
      e.preventDefault();
      action(x);
    });
  touche($('marches'), 'marche', (i) => toucherMarche(+i));
  touche($('cascade'), 'lieu', toucherLieu);

  // ---------- Départ ----------
  jeu = creerJeu({
    cle: 'l-escalier',
    nom: 'L’escalier',
    unite: 'Notions',
    niveaux: NIVEAUX_ESCALIER,
    morceaux: MORCEAUX_ESCALIER,
    matiere: () => 'pneumo',
    voile,
    horlogePropre,
    poser,
    cesser,
    ranger: () => {
      // Sur l’écran de départ : l’escalier vide, et quelqu’un en bas.
      $('scene').dataset.genre = 'accueil';
      $('boite').hidden = true;
      $('etat').innerHTML = $('lui').innerHTML = '';
      ajusterMarches();
      $('degres').innerHTML = MARCHES_DESSIN.escalier({ n: 5 });
      lu();
      poserBronche({ muscle: 0.06, gonfle: 0.05, mucus: 0 });
    },
    carteDite: ({ notion: n, cas: x }) =>
      [
        n.nom,
        MALADIES[x.maladie],
        x.actuelle && `marche ${x.actuelle}`,
        x.marche && `marche ${x.marche}`,
        ...[...$('etat').children].map((l) => l.textContent.trim()),
      ]
        .filter(Boolean)
        .join(', '),
    mots: {
      franc: 'Les prochains patients seront plus typiques.',
      fin: 'Les prochains patients seront plus proches des seuils.',
      monte: 'Les patients se rapprochent des seuils.',
      su: 'sue',
      sus: 'sues',
    },
  });
  // Les marches et les cibles portent leur rang : 1 à 5 les touchent aussi.
  jeu.auClavier((e) => {
    if (e.repeat || !/^[1-5]$/.test(e.key) || !carte) return false;
    if (carte.notion.genre === 'cible') toucherLieu(Object.keys(MARCHES_DESSIN.LIEUX)[e.key - 1]);
    else if (carte.cas.etape === 'marche') toucherMarche(+e.key);
    else return false;
    return true;
  });
  addEventListener('resize', () => {
    ajusterBoutons();
    ajusterMarches();
    if (!carte) {
      $('degres').innerHTML = MARCHES_DESSIN.escalier({ n: 5 });
      return;
    }
    if (carte.cas.vu) reposer();
    if ($('boite').hidden) return;
    ajusterBoite($('dci'), $('noms'));
    dessinerFormuleDe(carte.notion.anticorps);
  });

  jeu.accueillir();
  // Pour les contrôles automatiques.
  globalThis.escalier = { jeu, carte: () => carte, bronche: () => bronche, couche };
}
