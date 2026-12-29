'use strict';

// Le déchiffrage : douze dérivations, un diagnostic. On touche d’abord l’onde qui le prouve, puis on le nomme,
// du général au particulier. Un tracé sur cinq est normal : il faut savoir le dire.
// Toucher une onde normale est une erreur ; toucher une vraie anomalie qui n’est pas la cause ne coûte rien.
{
  const $ = (id) => document.getElementById(id);
  const ORANGE = '#ffb45c',
    VERT = '#5fdc9a',
    ROUGE = '#ff7d8c',
    BLEU = '#8fd0ff';
  const toile = $('toile'),
    papier = ECG.papier(toile);
  const fr = (x, n = 0) => x.toLocaleString('fr-FR', { maximumFractionDigits: n });
  const auHasard = (l) => l[Math.floor(Math.random() * l.length)];
  const nomComplet = (noms) => noms.map((n) => ECG.cas[n].nom).join(' et ');
  // Le nom complet commence par une majuscule ; après « et », elle tombe.
  const enPhrase = (noms) =>
    noms
      .map((n) => ECG.cas[n].nom)
      .map((t, i) => (i ? t[0].toLowerCase() + t.slice(1) : t))
      .join(' et ')
      .replace(/ECG/i, 'ECG');

  // ---------- Notions et niveaux ----------
  // Un « + » réunit deux diagnostics sur le même tracé. « cas » : les façons de montrer la notion.
  const notion = (id, plus = {}) => {
    const noms = id.split('+');
    return {
      id,
      nom: enPhrase(noms),
      retenir: noms.map((n) => diagnostics[n][1]).join(' '),
      cas: [noms],
      ...plus,
    };
  };
  const NORMAL = notion('normal', { souvent: true, reels: ['normal'] });
  // Les diagnostics qui ont un fichier dans vrais/, relus à l’œil un par un.
  const reels = [
    'bradycardieSinusale',
    'tachycardieSinusale',
    'fibrillation',
    'flutter',
    'extrasystoleVentriculaire',
    'bav1',
    'blocDroit',
    'blocGauche',
    'blocDroitIncomplet',
    'hemiblocAnterieur',
    'bifasciculaireAnterieur',
    'necroseInferieure',
    'necroseAnterieure',
    'qtLong',
    'atriumGauche',
    'ventriculeGauche',
  ];
  const N = (id) => notion(id, reels.includes(id) ? { reels: [id] } : {});
  // Ce qui sépare un tracé franc d’un tracé limite, quand le générateur donne une large plage.
  const franchise = {
    bradycardieSinusale: (l) => -l.frequence,
    tachycardieSinusale: (l) => l.frequence,
    bav1: (l) => l.pr,
    blocDroit: (l) => l.qrs,
    blocGauche: (l) => l.qrs,
    blocDroitIncomplet: (l) => l.d.V1.r2,
    hemiblocAnterieur: (l) => -l.axe,
    hemiblocPosterieur: (l) => l.axe,
    bifasciculaireAnterieur: (l) => -l.axe,
    bifasciculairePosterieur: (l) => l.axe,
    ventriculeGauche: (l) => l.d.V5.r - l.d.V1.s,
    ventriculeDroit: (l) => l.d.V1.r,
    atriumGauche: (l) => l.p.duree,
    atriumDroit: (l) => l.p.D2.max,
    qtLong: (l) => l.qtc,
    hypocalcemie: (l) => l.qtc,
    hypercalcemie: (l) => -l.qtc,
    hyperkaliemie: (l) => l.d.V3.t,
    preexcitation: (l) => l.qrs,
    sousDecalage: (l) => -l.d.V5.j,
    tNegatives: (l) => -l.d.V3.tFin,
    digitaliques: (l) => -l.d.V5.j60,
    susAnteroseptal: (l) => l.d.V2.j,
    susAnterieur: (l) => l.d.V2.j,
    susAnterieurEtendu: (l) => l.d.V5.j,
    susInferieur: (l) => l.d.D3.j,
    susInferieurDroit: (l) => l.d.D3.j,
    susLateral: (l) => l.d.aVL.j,
    susBasal: (l) => -l.d.V2.j,
    pericardite: (l) => l.d.D2.j,
    brugada: (l) => l.d.V2.j,
    epanchement: (l) => -(l.d.V3.r - l.d.V3.s),
  };

  const niveaux = [
    {
      id: 'sinus',
      nom: 'Sinus et fibrillation',
      depart: 'Une onde P devant chaque QRS ? Des QRS réguliers ? À quelle fréquence ?',
      notions: [NORMAL, N('bradycardieSinusale'), N('tachycardieSinusale'), N('fibrillation')],
    },
    {
      id: 'rapide',
      nom: 'Rapide, à QRS fins',
      depart:
        'Régulier ou non ? Et que fait la ligne entre deux QRS ? Une manœuvre vagale freine le nœud et la dévoile.',
      vagale: true,
      notions: [N('flutter'), N('flutterVariable'), N('jonctionnelle')],
      rappels: [N('tachycardieSinusale'), N('fibrillation')],
    },
    {
      id: 'avance',
      nom: 'Un battement en avance',
      depart:
        'Trouve le battement en avance. Une onde P le précède-t-elle ? Son QRS est-il large ?',
      notions: [
        N('extrasystoleAtriale'),
        N('extrasystoleBloquee'),
        N('blocFonctionnel'),
        N('extrasystoleVentriculaire'),
      ],
    },
    {
      id: 'arret',
      nom: 'Arrêt cardiaque',
      depart:
        'Tachycardie ventriculaire sans pouls et fibrillation ventriculaire se choquent. L’asystolie, jamais.',
      notions: [
        N('tachycardieVentriculaire'),
        N('fibrillationVentriculaire'),
        N('torsades'),
        N('asystolie'),
      ],
    },
    {
      id: 'noeud',
      nom: 'Blocs du nœud',
      depart: 'Suis les ondes P, puis les QRS. Toutes les P passent-elles ? Le PR change-t-il ?',
      notions: [
        N('bav1'),
        N('wenckebach'),
        N('mobitz2'),
        N('bav21'),
        N('bavHautDegre'),
        N('bavCompletFin'),
        N('bavCompletLarge'),
        N('fibrillationBloquee'),
      ],
      rappels: [N('fibrillation'), N('bradycardieSinusale')],
    },
    {
      id: 'branches',
      nom: 'Blocs des branches',
      depart: 'QRS larges : regarde V1 et V6. QRS fins : regarde l’axe, en D1 et aVF.',
      notions: [
        N('blocDroit'),
        N('blocGauche'),
        N('blocDroitIncomplet'),
        N('hemiblocAnterieur'),
        N('hemiblocPosterieur'),
        N('bifasciculaireAnterieur'),
        N('bifasciculairePosterieur'),
      ],
    },
    {
      id: 'bouchee',
      nom: 'Une artère bouchée',
      depart: 'Où monte ST ? Le miroir confirme. Et on enregistre toujours V7 à V9, V3R et V4R.',
      loin: true,
      notions: [
        N('susAnteroseptal'),
        N('susAnterieur'),
        N('susAnterieurEtendu'),
        N('susInferieur'),
        N('susInferieurDroit'),
        N('susLateral'),
        N('susBasal'),
      ],
    },
    {
      id: 'souffre',
      nom: 'Une artère qui souffre',
      depart: 'Un territoire et son miroir : coronaire. Partout et sans miroir : péricarde.',
      notions: [
        N('sousDecalage'),
        N('tNegatives'),
        N('necroseInferieure'),
        N('necroseAnterieure'),
        N('pericardite'),
      ],
      rappels: [N('susInferieur'), N('susAnterieur')],
    },
    {
      id: 'ions',
      nom: 'Ions et médicaments',
      depart: 'Le potassium change la forme de T. Le calcium change la longueur de ST.',
      notions: [
        N('hyperkaliemie'),
        N('hyperkaliemieGrave'),
        N('hypokaliemie'),
        N('hypocalcemie'),
        N('hypercalcemie'),
        N('qtLong'),
        N('digitaliques'),
      ],
    },
    {
      id: 'cavites',
      nom: 'Cavités et péricarde',
      depart: 'Les atriums se lisent dans P. Les ventricules, dans la taille des QRS.',
      notions: [
        N('atriumGauche'),
        N('atriumDroit'),
        N('ventriculeGauche'),
        N('ventriculeDroit'),
        N('emboliePulmonaire'),
        N('epanchement'),
      ],
    },
    {
      id: 'pieges',
      nom: 'Pièges',
      depart:
        'Un PR trop court, une pause, un spicule, un dôme en V1 : des détails qui changent tout.',
      notions: [
        N('preexcitation'),
        N('fibrillationPreexcitee'),
        N('brugada'),
        N('arretSinusal'),
        N('blocSinoAtrial'),
        N('bradycardieTachycardie'),
        N('stimulationAtriale'),
        N('stimulationVentriculaire'),
        N('stimulationDouble'),
      ],
      rappels: [N('susAnteroseptal'), N('blocGauche'), N('blocDroit')],
    },
    {
      id: 'garde',
      nom: 'La garde',
      depart:
        'Quatre patients arrivent ensemble. Touche d’abord celui dont la vie est menacée, puis lis chaque ECG jusqu’au bout.',
      loin: true,
      plusieurs: true, // jusqu’à deux diagnostics par tracé
      taille: 12,
      notions: [
        N('fibrillationVentriculaire'),
        N('tachycardieVentriculaire'),
        notion('torsades', { cas: [['torsades'], ['torsades', 'hypokaliemie']] }),
        N('asystolie'),
        N('bavCompletLarge'),
        N('hyperkaliemieGrave'),
        notion('susInferieur', {
          cas: [['susInferieur'], ['bavCompletFin', 'susInferieur'], ['bav1', 'susInferieur']],
        }),
        notion('susAnterieurEtendu', {
          cas: [['susAnterieurEtendu'], ['susAnterieurEtendu', 'tachycardieSinusale']],
        }),
      ],
      choisir: garde,
    },
  ];
  niveaux.forEach((n, i) => {
    n.morceau = Math.floor(i / 3);
    n.arbres = arbresEcg[n.id];
    if (i && !n.choisir) n.rappels = [...(n.rappels ?? []), NORMAL];
  });
  // Ceux qui peuvent attendre, seuls ou à deux diagnostics.
  const calmes = [
    'normal',
    'blocDroit',
    'hemiblocAnterieur',
    'extrasystoleAtriale',
    'extrasystoleVentriculaire',
    'necroseInferieure',
    'stimulationVentriculaire',
    'stimulationDouble',
    'preexcitation',
    'wenckebach',
    'ventriculeGauche',
    'atriumDroit+ventriculeDroit',
    'atriumGauche+ventriculeGauche',
    'fibrillation+ventriculeGauche',
    'fibrillation+blocGauche',
    'fibrillation+digitaliques',
    'bav1+blocDroit',
    'bav1+blocGauche',
    'bav1+hemiblocAnterieur',
    'bav1+bifasciculaireAnterieur',
    'extrasystoleVentriculaire+necroseAnterieure',
  ].map((id) =>
    notion(id, {
      avec: (e) => (id.startsWith('fibrillation') ? { fc: e(68, 92) } : {}),
      // Deux diagnostics déjà sus chacun de leur côté : pas besoin de tout rallumer.
      depart: (etat) => Math.min(...id.split('+').map((n) => etat({ id: n }).cran[n] ?? 0)),
    }),
  );
  // Un groupe de quatre patients : un seul est en danger. On lit le sien d’abord.
  function garde(partie, etat) {
    const rang = partie.rang % 4;
    if (!rang) {
      const besoin = (n) => {
          const e = etat(n);
          return (e.su[n.id] ? 0 : 1) + (e.erreurs[n.id] ?? 0) + Math.random() - 9 * +vus.has(n.id);
        },
        vus = new Set(partie.dernieres),
        premiers = (l, n) =>
          l
            .map((x) => [besoin(x), x])
            .sort((a, b) => b[0] - a[0])
            .slice(0, n)
            .map(([, x]) => x),
        seuls = calmes.filter((n) => !n.id.includes('+')),
        doubles = calmes.filter((n) => n.id.includes('+')),
        double = premiers(doubles, 1 + Math.round(Math.random())),
        urgent = premiers(this.notions, 1)[0],
        suite = [urgent, ...premiers(seuls, 3 - double.length), ...double];
      this.groupe = suite.map((notion) => ({ notion, x: patient(notion, partie.franc ?? 1) }));
      this.groupe[0].trier = [...this.groupe].sort(() => Math.random() - 0.5);
    }
    return this.groupe[rang];
  }

  // ---------- Patients ----------
  const bruits = [0.006, 0.011, 0.018],
    derives = [0, 0.015, 0.03];
  function patient(n, franc, niveau = null) {
    let noms = auHasard(n.cas);
    // Tracés difficiles : un sur trois porte en plus un diagnostic déjà vu, sans piège sur la réponse.
    if (niveau && franc === 2 && noms.length === 1 && Math.random() < 1 / 3) {
      const rang = niveaux.indexOf(niveau),
        vu = (nom) => niveaux.slice(0, rang + 1).some((v) => v.notions.some((x) => x.id === nom)),
        paires = ECG.associations.filter(
          (l) => l.includes(noms[0]) && vu(l.find((x) => x !== noms[0])),
        );
      if (paires.length) noms = auHasard(paires);
    }
    const note = noms.length === 1 && franchise[noms[0]],
      tirages = [];
    for (let k = 0; k < 40 && tirages.length < (note && franc !== 1 ? 4 : 1); k++) {
      const x = ECG.tirer(noms, Math.floor(Math.random() * 2 ** 31), {
        avec: (e) => n.avec?.(e) ?? {},
        essais: 60,
      });
      if (x) tirages.push(x);
    }
    if (!tirages.length) throw new Error(`aucun patient pour ${n.id}`);
    if (note) tirages.sort((a, b) => (note(b.lecture) - note(a.lecture)) * (franc === 2 ? -1 : 1));
    const [x] = tirages;
    x.bruites = { ...x.reglages, bruit: bruits[franc], derive: derives[franc] };
    x.trace = ECG.echantillonner(ECG.creer('sinusal', x.bruites, x.graine), { loin: true });
    return x;
  }
  // La manœuvre vagale freine le nœud atrioventriculaire : un vrai geste, sur le même cœur.
  function freiner(x) {
    const coeur = ECG.creer('sinusal', x.bruites, x.graine).etendre(1.1),
      [nom] = x.noms;
    if (nom.startsWith('flutter')) coeur.regler({ rapport: 5 });
    else if (nom === 'jonctionnelle')
      coeur.regler({ foyer: null, oreillettes: 'sinus', fc: 78, attente: 1.2 });
    else coeur.regler({ fc: x.lecture.frequence * 0.72 });
    return { coeur, trace: ECG.echantillonner(coeur, { loin: true }) };
  }

  // ---------- Les ondes que l’on peut toucher ----------
  const etiquettes = {
    P: 'P',
    PR: 'PR',
    QRS: 'QRS',
    ST: 'ST',
    T: 'T',
    RR: 'Entre deux QRS',
    spicule: 'Spicule',
    partout: 'Tout le tracé',
    torsade: 'Ce passage',
  };
  function ondes({ coeur }, x) {
    const l = [],
      noms = x.noms,
      ajouter = (quoi, de, a, plus) => a - de > 0.008 && l.push({ quoi, de, a, ...plus });
    if (noms.some((n) => ECG.cas[n].preuves.partout !== undefined))
      return [{ quoi: 'partout', de: 0, a: 10 }];
    const torsade = x.reglages.torsade,
      dehors = (t) => !torsade || t < torsade.debut - 0.05 || t > torsade.fin,
      P = coeur.ondes.filter((o) => o.genre === 'P' && dehors(o.debut)),
      battements = coeur.battements.filter((b) => dehors(b.t));
    if (torsade) ajouter('torsade', torsade.debut, Math.min(10, torsade.fin));
    for (const o of coeur.ondes)
      if (o.genre === 'spicule') ajouter('spicule', o.debut - 0.02, o.fin + 0.02);
    for (const o of P) {
      const suit = coeur.battements.find((b) => b.pr && Math.abs(b.t - b.pr - o.debut) < 0.02);
      ajouter('P', o.debut, o.fin, { onde: o, suit });
      if (suit) ajouter('PR', o.fin, suit.t, { suit });
    }
    battements.forEach((b, i) => {
      const j = b.t + b.qrs,
        t = b.t + b.qt + (x.reglages.u ? 0.16 : 0),
        milieu = j + 0.42 * (b.qt - b.qrs),
        suivant = coeur.battements[coeur.battements.indexOf(b) + 1],
        borne = suivant ? suivant.t : Infinity;
      ajouter('QRS', b.t, j, { b });
      ajouter('ST', j, Math.min(milieu, borne), { b });
      ajouter('T', milieu, Math.min(t, borne), { b });
      // Le repos : de la fin de T au QRS suivant, sans l’onde P ni le PR.
      let de = t;
      const fin = suivant ? suivant.t : 10;
      for (const o of [...P, null]) {
        if (o && (o.fin < de || o.debut > fin)) continue;
        ajouter('RR', de, o ? Math.min(o.debut, fin) : fin, { b, suivant });
        if (!o) break;
        const suit = coeur.battements.find((v) => v.pr && Math.abs(v.t - v.pr - o.debut) < 0.02);
        de = suit ? suit.t : o.fin;
        if (de >= fin) break;
      }
      if (!i && b.t > 0.25) {
        const avant = P.filter((o) => o.debut < b.t);
        ajouter('RR', 0, avant.length ? avant[0].debut : b.t, { suivant: b });
      }
    });
    return l.filter((o) => o.a > 0 && o.de < 10);
  }
  // L’onde sous le doigt : la plus petite qui le contient, ou la plus proche à neuf pixels près.
  function sous(px, py) {
    const ici = papier.ou(px, py);
    if (!ici) return null;
    const pres = 9 / (25 * papier.millimetre),
      prime = { spicule: -0.5, QRS: 0, P: 0, PR: 0.15, ST: 0.25, T: 0.25, RR: 0.45 };
    let mieux = null;
    for (const o of k().ondes) {
      const loin = Math.max(0, o.de - ici.t, ici.t - o.a) / pres,
        // Un grand espace cède la place à la petite onde voisine ; un espace étroit se défend.
        note = loin + (prime[o.quoi] ?? 0) * Math.min(1, (o.a - o.de) / (2 * pres));
      if ((loin <= 1 || !mieux) && note < (mieux?.note ?? Infinity)) mieux = { ...o, note };
    }
    return mieux && { ...mieux, derivation: ici.derivation, rang: ici.rang, t: ici.t };
  }

  // ---------- Juger l’onde touchée ----------
  // Pour chaque preuve attendue, les ondes qui la montrent.
  const montre = {
    RR: ['RR', 'P', 'PR'],
    pause: ['RR'],
    ligne: ['RR', 'P', 'PR'],
    P: ['P'],
    PR: ['P', 'PR'],
    Pbloquee: ['P'],
    Pprecoce: ['P', 'PR', 'QRS'],
    QRS: ['QRS'],
    ventricule: ['QRS'],
    spicule: ['spicule'],
    ST: ['ST'],
    T: ['T'],
    QT: ['ST', 'T'],
    torsade: ['torsade'],
    partout: ['partout'],
  };
  const feuilles = (arbre) =>
    arbre.flatMap((n) => (typeof n === 'string' ? [n] : feuilles(n.slice(1))));
  const arbrePour = (quoi, nom) =>
    jeu.niveau.arbres.find(
      ([ondes, , arbre]) => ondes.includes(quoi) && feuilles(arbre).includes(nom),
    );
  // La preuve que cette onde apporte pour ce diagnostic, ou null.
  function prouve(o, nom) {
    const { vue, x } = k(),
      preuves = ECG.cas[nom].preuves,
      rapide = x.lecture.frequence > 100;
    for (const z of ECG.zones({ coeur: vue.coeur, reglages: x.reglages }, nom)) {
      let bons = montre[z.quoi];
      if (z.quoi === 'RR' && rapide) bons = [...bons, 'T'];
      if (z.quoi === 'ST' && nom.startsWith('sus')) bons = [...bons, 'T'];
      if (nom.startsWith('flutter')) bons = [...bons, 'ST', 'T'];
      if (!bons.includes(o.quoi) || !arbrePour(z.quoi, nom)) continue;
      const commun = Math.min(o.a, z.a) - Math.max(o.de, z.de);
      if (commun < 0.5 * Math.min(o.a - o.de, z.a - z.de)) continue;
      // Un QRS large ou une onde P l’est partout : la dérivation ne compte que pour le reste.
      const partout =
        !preuves[z.quoi] ||
        o.quoi === 'P' ||
        o.quoi === 'PR' ||
        o.quoi === 'RR' ||
        z.quoi === 'ligne' ||
        (o.quoi === 'QRS' && x.signes.qrsLarge);
      if (partout || z.derivation === o.derivation) return z.quoi;
    }
    return null;
  }
  // Ce que montre une onde, en une phrase, et si elle est normale.
  function constat(o) {
    const { x, vue } = k(),
      { lecture: l, signes: s } = x,
      d = l.d?.[o.derivation],
      en = `en ${o.derivation}`,
      non = (...noms) => noms.every((n) => !s[n] && s[n] !== null),
      ventriculaire = (b) => b.origine === 'droit' || b.origine === 'gauche';
    if (
      (o.quoi === 'ST' || o.quoi === 'T') &&
      ventriculaire(o.b) &&
      !ventriculaire(l.principal ?? o.b)
    )
      return ['Ce battement ne ressemble pas aux autres', false];
    if (o.quoi === 'RR')
      return [
        `${fr(l.frequence)}/min, ${l.regulier ? 'régulier' : 'irrégulier'}`,
        non('tachycardie', 'bradycardie', 'irregulier') && !vue.freine,
      ];
    if (o.quoi === 'P') {
      if (!o.suit) return ['Cette onde P n’est suivie d’aucun QRS', false];
      if (o.onde.origine !== 'sinus') return ['Cette onde P est en avance', false];
      return [
        `P de ${fr(Math.round((l.p.duree ?? 0.1) * 100) * 10)} ms, suivie d’un QRS`,
        non('sansP', 'pLarge', 'pHaute', 'prLong', 'prCourt'),
      ];
    }
    if (o.quoi === 'PR')
      return [
        `PR de ${fr(Math.round((o.suit.pr * 1000) / 10) * 10)} ms`,
        non('prLong', 'prCourt') && Math.abs(o.suit.pr * 1000 - l.pr) < 25,
      ];
    if (o.quoi === 'QRS') {
      const seul = ventriculaire(o.b) || o.b.qrs > (l.qrs + 25) / 1000;
      return [
        `QRS de ${fr(Math.round(o.b.qrs * 100) * 10)} ms ${en}`,
        !seul &&
          non(
            'qrsLarge',
            'qrsInter',
            'sokolow',
            'cornell',
            'grandRV1',
            'aspectDroit',
            'axeGauche',
            'axeDroit',
            'axeExtreme',
            'microvoltage',
          ) &&
          (s.q?.[o.derivation] ?? false) === false,
      ];
    }
    if (o.quoi === 'ST') {
      const { signaux, cadence } = vue.trace,
        y = signaux[o.derivation],
        lire = (t) => {
          const i = Math.round(t * cadence);
          return (y[i - 1] + y[i] + y[i + 1]) / 3 || 0;
        },
        v = d ? d.j : lire(o.b.t + o.b.qrs) - lire(o.b.t - 0.01),
        // Un millimètre vers le haut est normal en V2 et V3, nulle part ailleurs.
        permis = ['V2', 'V3'].includes(o.derivation) && v > 0,
        bouge =
          (d && (s.sus[o.derivation] !== false || s.sous[o.derivation] !== false)) ||
          (Math.abs(v) >= 0.045 && !permis);
      if (Math.abs(v) < 0.045) return [`ST plat ${en}`, !bouge];
      return [
        `ST ${v > 0 ? 'monte' : 'descend'} de ${fr(Math.max(0.5, Math.round(Math.abs(v) * 20) / 2), 1)} mm ${en}`,
        !bouge,
      ];
    }
    if (o.quoi === 'T') {
      if (!d) return [`T ${en}`, false];
      const libre = ['V1', 'D3', 'aVR'].includes(o.derivation),
        monte = d.tFin > 0,
        normale =
          (monte ? d.tFin > 0.05 : libre) && non('tPlates', 'tPointues', 'qtLong', 'qtCourt');
      return [
        `T ${monte ? 'positive' : 'négative'} ${en}${!monte && normale ? ', comme souvent' : ''}`,
        normale,
      ];
    }
    return [etiquettes[o.quoi], false];
  }

  // ---------- La carte ----------
  let carte = null;
  const k = () => carte;
  const extra = () => jeu.niveau.loin && !carte.vrai;

  function poser(nouvelle) {
    carte = nouvelle;
    const { notion: n } = carte;
    carte.x ??= carte.vrai ?? patient(n, carte.franc, jeu.niveau);
    const { x } = carte;
    carte.vue = { coeur: x.coeur, trace: x.trace, loin: false, freine: false };
    carte.ondes = ondes(carte.vue, x);
    // À la garde, tout se cherche ; ailleurs, la notion du niveau, et le reste est un décor.
    carte.reste = jeu.niveau.plusieurs
      ? x.noms.filter((nom) => nom !== 'normal')
      : n.cas[0].slice();
    if (n.id === 'normal') carte.reste = [];
    carte.trouves = [];
    carte.vise = null;
    carte.rouge = null;
    $('tri').hidden = true;
    $('lu').textContent = '';
    montrer();
    if (carte.trier) trier();
    else chercher();
  }
  function montrer() {
    const { vue } = carte;
    if (vue.loin)
      papier.montrer(vue.trace, {
        derivations: ECG.lointaines,
        colonnes: toile.clientWidth < 620 ? 1 : 2,
        duree: toile.clientWidth < 620 ? 5 : 10,
      });
    else papier.montrer(vue.trace);
    marquer();
  }
  // Les zones allumées : l’aide en bleu, ce qu’on vise en orange, l’erreur en rouge, la preuve en vert.
  function marquer() {
    const { x, vue, cran, etat, reste, trouves, vise, rouge, phase } = carte,
      zones = (noms, couleur) =>
        noms.flatMap((nom) =>
          ECG.zones({ coeur: vue.coeur, reglages: x.reglages }, nom)
            .filter((z) => jeu.niveau.arbres.some(([o]) => o.includes(z.quoi)))
            // Le rythme et la conduction se lisent sur la dérivation longue.
            .filter(
              (z) => ECG.cas[nom].preuves[z.quoi] || z.quoi === 'QRS' || z.derivation === 'D2',
            )
            .map((z) => ({
              ...serrer(z),
              couleur,
              rang: ECG.cas[nom].preuves[z.quoi] || z.quoi === 'QRS' ? undefined : 'longue',
            })),
        );
    papier.marquer([
      ...(etat ? zones([...trouves, ...reste], VERT) : zones(trouves, VERT)),
      ...(!etat && phase === 'toucher' && cran < 2 ? zones(reste, BLEU) : []),
      ...(rouge ? [{ ...rouge, couleur: ROUGE }] : []),
      ...(vise && !etat && phase === 'toucher'
        ? [
            {
              derivation: vise.derivation,
              rang: vise.rang,
              de: vise.de,
              a: vise.a,
              couleur: ORANGE,
            },
          ]
        : []),
    ]);
  }
  // Entre deux QRS, on allume l’espace, pas les QRS eux-mêmes.
  function serrer(z) {
    if (z.quoi !== 'RR' && z.quoi !== 'pause') return z;
    const b = carte.vue.coeur.battements.find((b) => Math.abs(b.t - z.de) < 0.001);
    return b ? { ...z, de: z.de + b.qrs + 0.03, a: z.a - 0.02 } : z;
  }

  // ---------- D’abord qui ? ----------
  function trier() {
    carte.phase = 'trier';
    jeu.demander('Qui d’abord ?');
    jeu.dire('Touche le patient dont la vie est menacée.');
    jeu.boutons([]);
    const tri = $('tri');
    tri.innerHTML = carte.trier
      .map(
        (p, i) =>
          `<button type="button" data-n="${i}" class="${carte.cran === 0 && p.x === carte.x ? 'guide' : ''}" aria-label="Patient ${i + 1}"><canvas></canvas><b>${i + 1}</b></button>`,
      )
      .join('');
    tri.hidden = false;
    carte.trier.forEach((p, i) =>
      ECG.papier(tri.children[i].firstChild).montrer(p.x.trace, {
        derivations: ['D2', 'V2'],
        colonnes: 1,
        duree: tri.clientWidth < 620 ? 3 : 5,
        longue: null,
      }),
    );
  }
  $('tri').addEventListener('pointerdown', (e) => {
    const b = e.target.closest('button');
    if (b) (e.preventDefault(), choisirPatient(+b.dataset.n));
  });
  $('tri').addEventListener('click', (e) => {
    const b = e.detail === 0 && e.target.closest('button');
    if (b) choisirPatient(+b.dataset.n);
  });
  function choisirPatient(n) {
    if (!jeu.libre() || carte.phase !== 'trier') return;
    const p = carte.trier[n],
      b = $('tri').children[n];
    if (p.x !== carte.x) {
      b.classList.add('faux');
      if (jeu.reprise('Celui-ci peut attendre. Un autre risque l’arrêt cardiaque.')) return;
      $('tri').hidden = true;
      finir(false);
      return;
    }
    $('tri').hidden = true;
    chercher();
    jeu.dire('Oui, lui d’abord. Touche ce qui menace sa vie.', 'oui');
  }

  // ---------- Toucher la preuve ----------
  function chercher() {
    const suite = carte.trouves.length > 0;
    carte.phase = 'toucher';
    carte.vise = null;
    $('lu').textContent = suite ? carte.trouves.map((n) => ECG.cas[n].nom).join(' + ') : '';
    jeu.demander(suite ? 'Et quoi d’autre ?' : 'Touche ce qui est anormal');
    if (!suite) jeu.dire(carte.cran < 2 && carte.reste.length ? 'La preuve est éclairée.' : '');
    else jeu.dire('Un autre diagnostic, ou rien ?');
    proposerNormal();
    marquer();
  }
  function proposerNormal() {
    const { vue, cran, reste, trouves } = carte;
    jeu.boutons(
      [
        {
          id: 'rien',
          nom: trouves.length ? 'Rien d’autre' : 'ECG normal',
          guide: cran === 0 && !reste.length,
        },
        jeu.niveau.vagale &&
          !carte.vrai &&
          !vue.freine && { id: 'vagale', nom: 'Manœuvre vagale', genre: 'geste' },
        extra() && {
          id: 'loin',
          nom: vue.loin ? 'Les 12 dérivations' : 'V7 à V9, V3R et V4R',
          genre: 'geste',
        },
      ].filter(Boolean),
      repondre,
    );
  }
  function repondre(id) {
    if (id === 'vagale') {
      Object.assign(carte.vue, freiner(carte.x), { freine: true });
      carte.ondes = ondes(carte.vue, carte.x);
      montrer();
      proposerNormal();
      jeu.dire('Le nœud est freiné : regarde la ligne entre les QRS.');
    } else if (id === 'loin') {
      carte.vue.loin = !carte.vue.loin;
      carte.vise = null;
      montrer();
      proposerNormal();
    } else if (carte.reste.length) finir(false, 'rien');
    else finir(true, 'rien');
  }
  function toucher(o) {
    if (!o || !jeu.libre() || carte.phase !== 'toucher') return;
    carte.vise = null;
    for (const nom of carte.reste) {
      const quoi = prouve(o, nom);
      if (!quoi) continue;
      carte.cible = nom;
      nommer(arbrePour(quoi, nom));
      return;
    }
    const deja = carte.trouves.find((nom) => prouve(o, nom)),
      sain = carte.x.noms[0] === 'normal',
      [texte, normal] = constat(o),
      decor = carte.x.noms.find(
        (nom) =>
          nom !== 'normal' &&
          !carte.reste.includes(nom) &&
          !carte.trouves.includes(nom) &&
          signe(o, nom),
      );
    if (deja) jeu.dire('Celui-là, tu l’as déjà nommé.');
    else if (decor) jeu.dire(`Oui, il y a aussi : ${enPhrase([decor])}. Cherche l’autre.`, 'oui');
    else if (!normal && !sain) jeu.dire(`${texte} : c’est vrai, mais cherche la cause.`);
    else {
      carte.rouge = { derivation: o.derivation, rang: o.rang, de: o.de, a: o.a };
      marquer();
      // Un détail discutable sur un vrai cœur sain : on ne le décrit pas comme une anomalie.
      if (jeu.reprise(normal ? `${texte} : normal.` : 'Rien d’anormal ici.')) {
        const c = carte;
        setTimeout(() => {
          if (carte !== c || c.etat) return;
          c.rouge = null;
          marquer();
        }, 1500);
      } else finir(false);
      return;
    }
    marquer();
  }
  // Une onde qui montre un diagnostic du décor, même si ce niveau ne le demande pas.
  const signe = (o, nom) =>
    ECG.zones({ coeur: carte.vue.coeur, reglages: carte.x.reglages }, nom).some(
      (z) => montre[z.quoi].includes(o.quoi) && o.t >= z.de && o.t <= z.a,
    );

  // ---------- Nommer ----------
  const contient = (n, nom) => (typeof n === 'string' ? n === nom : feuilles([n]).includes(nom));
  function nommer([, titre, arbre]) {
    carte.phase = 'nommer';
    carte.chemin = [];
    jeu.demander(titre);
    jeu.dire('');
    ouvrir(arbre);
  }
  function ouvrir(branches) {
    carte.branches = branches;
    $('lu').textContent = carte.chemin.join(' › ');
    jeu.boutons(
      branches.map((n, i) => ({
        id: String(i),
        nom: typeof n === 'string' ? diagnostics[n][0] : n[0],
        guide: carte.cran === 0 && contient(n, carte.cible),
      })),
      choisirNom,
    );
    marquer();
  }
  function choisirNom(i) {
    if (!jeu.libre()) return;
    const n = carte.branches[+i],
      // Deux diagnostics partagent parfois la même onde : nommer l’autre est juste aussi.
      autre = carte.reste.find((nom) => contient(n, nom));
    if (!contient(n, carte.cible) && autre) carte.cible = autre;
    if (!contient(n, carte.cible)) {
      const bon = carte.branches.findIndex((b) => contient(b, carte.cible));
      finir(false, i, String(bon));
      return;
    }
    if (typeof n !== 'string') {
      carte.chemin.push(n[0]);
      ouvrir(n.slice(1));
      return;
    }
    carte.reste = carte.reste.filter((nom) => nom !== n);
    carte.trouves.push(n);
    if (jeu.niveau.plusieurs) chercher();
    else finir(true, null, i);
  }

  // ---------- La réponse ----------
  function finir(juste, choix = null, bon = null) {
    const { x, vue, notion: n } = carte,
      cherches = jeu.niveau.plusieurs ? x.noms : n.cas[0],
      dits = [...carte.trouves, ...carte.reste],
      noms = dits.length ? dits : ['normal'];
    // Après une erreur, on montre d’abord ce qui a manqué.
    const vedette = juste ? noms : carte.reste.length ? [...carte.reste].slice(0, 1) : noms,
      phrase = vedette
        .slice(-1)
        .map((nom) => diagnostics[nom][1])
        .join(' ');
    if (carte.phase === 'toucher' || carte.phase === 'trier') {
      if (choix === 'rien') jeu.corriger(juste ? 'rien' : null, juste ? null : 'rien');
      else jeu.corriger(carte.reste.length || carte.trouves.length ? null : 'rien');
    } else jeu.corriger(bon, juste ? null : choix);
    // Le tracé d’origine revient, avec ses douze dérivations, sauf si la preuve est ailleurs.
    const droit = noms.some((nom) => nom === 'susInferieurDroit' || nom === 'susBasal');
    if (vue.loin !== droit && !carte.vrai) {
      vue.loin = droit;
      montrer();
    }
    $('lu').textContent = jeu.lier(
      enPhrase(noms) + (carte.vrai ? ` (PTB-XL nº ${carte.vrai.vrai})` : ''),
    );
    const entendu = {
      coeur: vue.coeur,
      ligne: cherches.includes('asystolie')
        ? 'plate'
        : cherches.includes('fibrillationVentriculaire')
          ? 'desordre'
          : null,
    };
    if (juste) jeu.juste(phrase, entendu);
    else jeu.faux(phrase, entendu);
    $('lu').className = juste ? 'oui' : 'non';
    $('lu').classList.toggle('long', $('lu').textContent.length > 66);
    marquer();
  }

  // ---------- Gestes ----------
  const place = (e) => {
    const r = toile.getBoundingClientRect();
    return [e.clientX - r.left, e.clientY - r.top];
  };
  const cherche = () => jeu.libre() && carte?.phase === 'toucher';
  const texteDe = (o) =>
    o.quoi === 'partout' || o.quoi === 'torsade'
      ? etiquettes[o.quoi]
      : `${etiquettes[o.quoi]} · ${o.derivation}`;
  function viser(e) {
    const [px, py] = place(e),
      o = sous(px, py);
    carte.vise = o;
    marquer();
    // Au doigt, une loupe montre ce que le doigt cache.
    papier.loupe(
      o && e.pointerType !== 'mouse' && e.buttons ? { x: px, y: py, texte: texteDe(o) } : null,
    );
    if (!carte.trouves.length) $('lu').textContent = o ? texteDe(o) : '';
  }
  let appuye = false;
  toile.addEventListener('pointerdown', (e) => {
    if (!cherche()) return;
    e.preventDefault();
    appuye = true;
    toile.setPointerCapture(e.pointerId);
    viser(e);
  });
  toile.addEventListener('pointermove', (e) => cherche() && viser(e));
  toile.addEventListener('pointerup', (e) => {
    if (!appuye) return;
    appuye = false;
    if (!cherche()) return;
    viser(e);
    papier.loupe();
    const o = carte.vise;
    if (!carte.trouves.length) $('lu').textContent = '';
    toucher(o);
  });
  for (const fin of ['pointercancel', 'pointerleave'])
    toile.addEventListener(fin, () => {
      appuye = false;
      papier.loupe();
      if (!cherche()) return;
      carte.vise = null;
      if (!carte.trouves.length) $('lu').textContent = '';
      marquer();
    });

  // ---------- Partie ----------
  const jeu = creerJeu({
    cle: 'le-dechiffrage',
    nom: 'Le déchiffrage',
    unite: 'Diagnostics',
    niveaux,
    morceaux: morceauxDechiffrage,
    poser: (c) => {
      $('lu').className = '';
      poser(c);
    },
    ranger() {
      carte = null;
      $('tri').hidden = true;
      $('lu').textContent = '';
      $('lu').className = '';
      decor();
    },
    carteDite: (c) =>
      `${c.notion.nom}, ${c.vrai ? `vrai ECG ${c.vrai.vrai}` : `tracé ${c.x?.noms.map((n) => Object.keys(ECG.cas).indexOf(n)).join('+')}.${c.x?.graine}`}`,
  });
  // Au clavier : les flèches passent d’une onde ou d’une dérivation à l’autre, Entrée la touche.
  jeu.auClavier((e) => {
    if (!cherche()) return false;
    const sens = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[
      e.key
    ];
    if (e.key === 'Enter' && carte.vise && document.activeElement?.tagName !== 'BUTTON') {
      toucher(carte.vise);
      return true;
    }
    if (!sens) return false;
    document.activeElement?.blur?.();
    const { cases } = papier;
    let rang = carte.vise?.rang ?? 0,
      t = carte.vise?.t ?? cases[0].de;
    if (sens[1]) {
      const avant = cases[rang];
      rang = (rang + sens[1] + cases.length) % cases.length;
      t += cases[rang].longue || avant.longue ? 0 : cases[rang].de - avant.de;
    }
    const c = cases[rang],
      ici = carte.ondes.filter((o) => o.a > c.de && o.de < c.a).sort((a, b) => a.de - b.de);
    let i = ici.findIndex((o) => t >= o.de && t <= o.a);
    if (i < 0) i = 0;
    else if (sens[0]) i = (i + sens[0] + ici.length) % ici.length;
    const o = ici[i];
    if (!o) return true;
    carte.vise = { ...o, derivation: c.derivation, rang, t: (o.de + o.a) / 2 };
    if (!carte.trouves.length) $('lu').textContent = texteDe(carte.vise);
    marquer();
    return true;
  });
  jeu.peindre((t) => papier.curseur(t));
  // Derrière l’écran de départ : un cœur normal, toujours le même.
  function decor() {
    decor.trace ??= ECG.echantillonner(ECG.creer('sinusal', { bruit: 0.006 }, 7), {});
    papier.montrer(decor.trace);
  }
  jeu.accueillir();
  // Pour les contrôles automatiques.
  globalThis.leDechiffrage = {
    jeu,
    poser,
    niveaux,
    calmes,
    patient,
    papier,
    ondes,
    prouve,
    constat,
    toucher,
    feuilles,
    carte: () => carte,
  };
}
