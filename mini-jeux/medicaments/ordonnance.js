'use strict';

{
  const $ = (id) => document.getElementById(id);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Contenu : famille « Tension et cœur » (objectifs 330-02 à 330-05) ----------
  // Couleur, pictogramme et motifs d’arpège viennent de la matière du jeu principal (data/themes.js).
  const matiere = 'cardio',
    theme = themes[matiere];

  // Classes : [ce que c’est, groupe, médicaments]. Deux lignes à garder ne viennent jamais du même groupe.
  const classes = {
    anse: ['un diurétique de l’anse', 'anse', 'Furosémide', 'Bumétanide'],
    thiazidique: [
      'un thiazidique ou apparenté',
      'thiazidique',
      'Hydrochlorothiazide',
      'Indapamide',
    ],
    aldosterone: [
      'un antagoniste minéralocorticoïde',
      'epargneur',
      'Spironolactone',
      'Éplérénone',
      'Finérénone',
    ],
    enac: ['un inhibiteur du canal ENaC', 'epargneur', 'Amiloride'],
    beta: [
      'un bêtabloquant',
      'beta',
      'Bisoprolol',
      'Métoprolol',
      'Nébivolol',
      'Propranolol',
      'Carvédilol',
      'Labétalol',
      'Sotalol',
    ],
    iec: ['un IEC', 'renine', 'Ramipril', 'Périndopril', 'Énalapril'],
    ara: ['un ARA II', 'renine', 'Valsartan', 'Candésartan', 'Losartan'],
    dihydro: [
      'une dihydropyridine',
      'calcique',
      'Amlodipine',
      'Nifédipine',
      'Nicardipine',
      'Lercanidipine',
    ],
    nondihydro: ['une non-dihydropyridine', 'calcique', 'Vérapamil', 'Diltiazem'],
  };
  const medicaments = (k) => classes[k].slice(2);
  const classeDe = (nom) => Object.keys(classes).find((k) => medicaments(k).includes(nom));
  // « Propranolol, un bêtabloquant »
  const presenter = (nom) => `${nom}, ${classes[classeDe(nom)][0]}`;

  // Dessins des patients et des retours, comme dans schemas.js : « trait » à la couleur de la matière, « cible »
  // en blanc, « mots » [x, y, texte, corps]. Un nom seul reprend un dessin du tri.
  const coeur = 'M16 27 5 17C-1 9 9 3 16 11 23 3 33 9 27 17Z',
    pied =
      'M9 3v8c0 3.5-4.5 4-4.5 7 0 1.5 1 2 2.5 2h10c2 0 3-1.5 2-3-1.5-2-3.5-2.5-3.5-6V3M8 15.5q3 1.5 4.5-1',
    ion = 'M6 16a10 10 0 1 0 20 0 10 10 0 1 0-20 0';
  const dessins = {
    ...schemas,
    // Deux reins et leurs artères, serrées sur l’aorte.
    stenose: {
      cadre: [0, 2, 40, 28],
      trait:
        'M12 8C5 4 1 11 2 18c1 6 9 6 9.5 0 .3-2-2-2-1.5-4s3-3 2-6ZM28 8c7-4 11 3 10 10-1 6-9 6-9.5 0-.3-2 2-2 1.5-4s-3-3-2-6ZM17.5 4v24M22.5 4v24',
      cible:
        'M11 12.500h1.500q1.5 1 2 1t2-1M11 15.500h1.500q1.5-1 2-1t2 1M29 12.500h-1.500q-1.5 1-2 1t-2-1M29 15.500h-1.500q-1.5-1-2-1t-2 1',
    },
    levres: {
      cadre: [2, 5, 28, 23],
      trait: 'M4 16h24',
      cible: 'M4 16C7 9 12 6 16 9.5 20 6 25 9 28 16 25 28 7 28 4 16ZM10 21q6 3 12 0',
    },
    potassiumHaut: {
      cadre: [2, 4, 36, 24],
      trait: ion,
      cible: 'M32 25V8m-4.5 5L32 8l4.5 5',
      mots: [[15.6, 20, 'K⁺', 11]],
    },
    potassiumBas: {
      cadre: [2, 4, 36, 24],
      trait: ion,
      cible: 'M32 7v17m-4.5-5 4.5 5 4.5-5',
      mots: [[15.6, 20, 'K⁺', 11]],
    },
    sodiumBas: {
      cadre: [2, 4, 36, 24],
      trait: ion,
      cible: 'M32 7v17m-4.5-5 4.5 5 4.5-5',
      mots: [[15.6, 19.5, 'Na⁺', 9]],
    },
    orteil: {
      cadre: [1, 0, 22, 22],
      trait: 'M7.5 21V9.500a4.5 4.5 0 0 1 9 0V21M9.7 10V8.800a2.3 2.3 0 0 1 4.6 0V10Z',
      cible: 'M4.5 7 2.5 5.500M12 3V1.200M19.5 7l2-1.5',
    },
    // Un cœur dilaté, qui n’éjecte qu’un filet.
    dilate: { cadre: [0, 2, 32, 28], trait: coeur, cible: 'M10 14q-1 7 6 9 7-2 6-9' },
    // Les ondes P (blanches) et les QRS ne se suivent plus.
    bloc: {
      cadre: [0, 5, 40, 22],
      trait: 'M1 22h9l1.5-14 2 17 1.5-3h13l1.5-14 2 17 1.5-3h6',
      cible: 'M3 22q1.5-5 3 0M17 22q1.5-5 3 0M22.5 22q1.5-5 3 0M35 22q1.5-5 3 0',
    },
    // La même coronaire, ouverte puis serrée par le spasme.
    spasme: {
      cadre: [0, 3, 36, 26],
      trait: 'M2 9c8 0 9 4.5 16 4.500S26 9 34 9M2 23c8 0 9-4.5 16-4.500S26 23 34 23',
      cible: 'M18 4.500V10m-2.5-2.500L18 10l2.5-2.500M18 27.500V22m-2.5 2.500L18 22l2.5 2.5',
    },
    rein: { cadre: [3, 1, 26, 30], trait: marks.kidney, cible: '' },
    gelule: { cadre: [2, 3, 28, 28], trait: marks.drug, cible: '' },
    pouls: {
      cadre: [0, 3, 32, 26],
      trait: coeur,
      cible: 'M2 17h6l1.5-3 2.5 7 3-11 2.5 9 1.5-2H30',
    },
    // QT long, puis début de torsade.
    torsade: {
      cadre: [0, 4, 44, 24],
      trait: 'M1 18h3l1.5-11 2 14 1.5-3h3q4.5-9 9 0',
      cible: 'M21 18l1.5-4 2 7 2-11 2.5 15 2.5-18 2.5 18 2.5-15 2 10 1.5-5 1 3h2',
    },
    sein: {
      cadre: [3, 2, 18, 20],
      trait: 'M8.5 20 15.5 9.500C17 6.5 15 4 12 4S7 6.5 8.5 9.500L15.5 20',
      cible: '',
    },
    cheville: {
      cadre: [-1, 1, 26, 21],
      trait: pied,
      cible: 'M4.5 6q-3 3-1 6.500M19.5 6q3 3 1 6.5',
    },
    ventre: { cadre: [1, 0, 29, 31], trait: marks.stomach, cible: '' },
  };

  // Patients du niveau 1. « barrer » : [lignes à rayer, pourquoi]. « garder » : lignes sans danger pour lui.
  // « max » : nombre de lignes à rayer, au plus.
  const patients = [
    {
      id: 'asthme',
      qui: 'Asthme sévère',
      image: 'bronches',
      barrer: [
        [
          ['Propranolol', 'Sotalol', 'Bisoprolol', 'Carvédilol', 'Labétalol', 'Métoprolol'],
          'il serre les bronches',
        ],
      ],
      garder: ['Amlodipine', 'Ramipril', 'Valsartan', 'Indapamide', 'Vérapamil', 'Furosémide'],
      retenir: 'Asthme sévère : aucun bêtabloquant, même cardiosélectif.',
    },
    {
      id: 'grossesse',
      qui: 'Enceinte de 5 mois',
      image: 'grossesse',
      barrer: [[[...medicaments('iec'), ...medicaments('ara')], 'il abîme les reins du fœtus']],
      garder: ['Labétalol', 'Nicardipine', 'Nifédipine'],
      retenir: 'Grossesse : ni IEC ni ARA II. Labétalol, nicardipine et nifédipine sont possibles.',
    },
    {
      id: 'stenose',
      qui: 'Sténose des deux artères rénales',
      image: 'stenose',
      barrer: [
        [[...medicaments('iec'), ...medicaments('ara')], 'il ferait chuter la filtration du rein'],
      ],
      garder: ['Amlodipine', 'Bisoprolol', 'Lercanidipine', 'Nicardipine', 'Nébivolol'],
      retenir: 'Sténose des deux artères rénales : ni IEC ni ARA II, la filtration s’effondrerait.',
    },
    {
      id: 'angioedeme',
      qui: 'A déjà fait un angio-œdème',
      image: 'levres',
      barrer: [[medicaments('iec'), 'il peut déclencher un nouvel angio-œdème']],
      garder: ['Amlodipine', 'Lercanidipine', 'Bisoprolol', 'Indapamide', 'Furosémide'],
      max: 1,
      retenir: 'Antécédent d’angio-œdème : aucun IEC, quel qu’il soit.',
    },
    {
      id: 'hyperkaliemie',
      qui: 'Potassium à 6',
      image: 'potassiumHaut',
      barrer: [
        [
          [...medicaments('aldosterone'), 'Amiloride'],
          'il empêche le rein d’éliminer le potassium',
        ],
        [
          [...medicaments('iec'), ...medicaments('ara')],
          'moins d’aldostérone, donc plus de potassium',
        ],
      ],
      garder: ['Furosémide', 'Bumétanide', 'Hydrochlorothiazide', 'Amlodipine', 'Lercanidipine'],
      retenir:
        'Potassium à 6 : ni antagoniste minéralocorticoïde, ni amiloride, ni IEC, ni ARA II.',
    },
    {
      id: 'hypokaliemie',
      qui: 'Potassium à 2,8',
      image: 'potassiumBas',
      barrer: [
        [['Indapamide', 'Hydrochlorothiazide', 'Furosémide'], 'il fait encore perdre du potassium'],
        [['Sotalol'], 'sur un potassium bas, il expose aux torsades de pointes'],
      ],
      garder: ['Spironolactone', 'Amiloride', 'Ramipril', 'Valsartan', 'Amlodipine'],
      retenir: 'Potassium à 2,8 : ni diurétique de l’anse, ni thiazidique, ni sotalol.',
    },
    {
      id: 'goutte',
      qui: 'Crises de goutte',
      image: 'orteil',
      barrer: [
        [['Hydrochlorothiazide', 'Indapamide', 'Furosémide'], 'il fait monter l’acide urique'],
      ],
      garder: ['Losartan', 'Amlodipine', 'Lercanidipine', 'Nicardipine'],
      retenir:
        'Goutte : ni thiazidique ni diurétique de l’anse. Le losartan baisse l’acide urique.',
    },
    {
      id: 'feve',
      qui: 'Fraction d’éjection à 25 %',
      image: 'dilate',
      barrer: [[medicaments('nondihydro'), 'il affaiblit encore la contraction']],
      garder: ['Bisoprolol', 'Carvédilol', 'Ramipril', 'Valsartan', 'Spironolactone', 'Furosémide'],
      retenir: 'Fraction d’éjection basse : ni vérapamil ni diltiazem.',
    },
    {
      id: 'bav',
      qui: 'Bloc auriculo-ventriculaire complet',
      image: 'bloc',
      barrer: [
        [
          ['Bisoprolol', 'Métoprolol', 'Propranolol', 'Carvédilol', 'Sotalol'],
          'il freine encore le nœud auriculo-ventriculaire',
        ],
        [medicaments('nondihydro'), 'il freine encore le nœud auriculo-ventriculaire'],
      ],
      garder: ['Amlodipine', 'Ramipril', 'Indapamide', 'Furosémide'],
      retenir: 'Bloc auriculo-ventriculaire : ni bêtabloquant, ni vérapamil, ni diltiazem.',
    },
    {
      id: 'dfg',
      qui: 'DFG à 20',
      image: 'rein',
      barrer: [
        [['Spironolactone', 'Éplérénone'], 'le rein n’élimine plus assez le potassium'],
        [['Indapamide', 'Hydrochlorothiazide'], 'il est contre-indiqué sous 30'],
      ],
      garder: ['Furosémide', 'Bumétanide', 'Amlodipine', 'Nicardipine', 'Labétalol'],
      retenir: 'DFG sous 30 : ni thiazidique ni spironolactone. Le furosémide agit encore.',
    },
    {
      id: 'raynaud',
      qui: 'Syndrome de Raynaud sévère',
      image: 'doigts',
      barrer: [
        [
          ['Propranolol', 'Bisoprolol', 'Métoprolol', 'Sotalol'],
          'il resserre les petites artères des doigts',
        ],
      ],
      garder: ['Nifédipine', 'Amlodipine', 'Losartan', 'Ramipril', 'Indapamide'],
      retenir: 'Raynaud sévère : pas de bêtabloquant. La nifédipine, elle, est un traitement.',
    },
    {
      id: 'prinzmetal',
      qui: 'Angor de Prinzmetal',
      image: 'spasme',
      barrer: [[['Propranolol', 'Métoprolol'], 'il favorise le spasme coronaire']],
      garder: ['Amlodipine', 'Diltiazem', 'Vérapamil', 'Nifédipine', 'Ramipril', 'Indapamide'],
      retenir: 'Angor de Prinzmetal : pas de bêtabloquant, mais un inhibiteur calcique.',
    },
    {
      id: 'verapamil',
      qui: 'Prend déjà du vérapamil',
      image: 'gelule',
      barrer: [
        [
          ['Bisoprolol', 'Propranolol', 'Métoprolol', 'Carvédilol', 'Sotalol'],
          'avec le vérapamil, il ralentit trop le cœur',
        ],
      ],
      garder: ['Ramipril', 'Valsartan', 'Indapamide', 'Furosémide'],
      retenir: 'Vérapamil ou diltiazem : pas de bêtabloquant en plus.',
    },
    {
      id: 'ramipril',
      qui: 'Prend déjà du ramipril',
      image: 'gelule',
      barrer: [[medicaments('ara'), 'deux freins du même système, donc trop de potassium']],
      garder: ['Amlodipine', 'Indapamide', 'Bisoprolol', 'Furosémide'],
      max: 1,
      retenir: 'Avec un IEC : pas d’ARA II en plus, potassium et créatinine monteraient.',
    },
  ];

  // Retours du niveau 2 : [geste, médicaments possibles, moment, constat, précision, dessin, phrase].
  const gestes = {
    continuer: { nom: 'Continuer', fait: 'On continue', trait: 'M4 12.5 9.5 18 20 6.5' },
    remplacer: {
      nom: 'Remplacer',
      fait: 'On remplace',
      trait: 'M4 9h14m-4.5-4.500L18 9l-4.5 4.500M20 16H6m4.5-4L6 16l4.5 4',
    },
    arreter: { nom: 'Arrêter', fait: 'On arrête', trait: 'M8 3h8l5 5v8l-5 5H8l-5-5V8ZM8 12h8' },
  };
  const renine = ['Ramipril', 'Valsartan', 'Périndopril', 'Candésartan'],
    retours = [
      [
        'continuer',
        renine,
        'Après 10 jours',
        'Créatinine : + 20 %',
        'Potassium normal',
        'rein',
        'Hausse attendue au début. Au-delà de 30 %, on arrête et on cherche une sténose.',
      ],
      [
        'continuer',
        ['Candésartan', 'Énalapril', 'Losartan', 'Ramipril'],
        'Après 10 jours',
        'Potassium : 5,2',
        'Créatinine stable',
        'potassiumHaut',
        'Petite hausse attendue : on contrôle à nouveau. On arrête au-delà de 6.',
      ],
      [
        'continuer',
        ['Bisoprolol', 'Métoprolol', 'Nébivolol'],
        'Après 1 mois',
        'Pouls à 55',
        'Aucun malaise',
        'pouls',
        'Un pouls lent et bien supporté est l’effet attendu d’un bêtabloquant.',
      ],
      [
        'continuer',
        ['Carvédilol', 'Bisoprolol', 'Ramipril'],
        'Insuffisance cardiaque',
        'Tension : 100/60',
        'Aucun malaise',
        'tension',
        'Dans l’insuffisance cardiaque, une tension basse bien supportée ne fait rien changer.',
      ],
      [
        'remplacer',
        medicaments('iec'),
        'Après 3 semaines',
        'Toux sèche',
        'Poumons normaux',
        'toux',
        'La bradykinine s’accumule sous IEC. Un ARA II ne fait pas tousser.',
      ],
      [
        'remplacer',
        ['Spironolactone'],
        'Un homme, après 3 mois',
        'Seins gonflés et sensibles',
        'Potassium normal',
        'sein',
        'L’éplérénone, plus sélective, remplace la spironolactone.',
      ],
      [
        'remplacer',
        ['Amlodipine', 'Nifédipine', 'Lercanidipine'],
        'Après 1 mois',
        'Chevilles gonflées',
        'Cœur et reins normaux',
        'cheville',
        'La dihydropyridine dilate les artérioles : un diurétique n’y change rien.',
      ],
      [
        'remplacer',
        renine,
        'Une femme de 30 ans',
        'Projet de grossesse',
        'Tension bien réglée',
        'grossesse',
        'IEC et ARA II sont interdits pendant la grossesse : on change avant.',
      ],
      [
        'remplacer',
        ['Hydrochlorothiazide', 'Indapamide'],
        'Après 6 mois',
        'Crise de goutte',
        'Potassium normal',
        'orteil',
        'Les thiazidiques font monter l’acide urique. Le losartan le fait baisser.',
      ],
      [
        'arreter',
        renine,
        'Après 10 jours',
        'Créatinine doublée',
        'Potassium normal',
        'rein',
        'Plus de 30 % de hausse : on arrête et on cherche une sténose des artères rénales.',
      ],
      [
        'arreter',
        medicaments('iec'),
        'Ce matin',
        'Lèvres et langue gonflées',
        'Pas d’urticaire',
        'levres',
        'Angio-œdème à bradykinine : arrêt immédiat, et plus jamais d’IEC.',
      ],
      [
        'arreter',
        ['Spironolactone', 'Éplérénone'],
        'Après 1 mois',
        'Potassium : 6,2',
        'Créatinine en hausse',
        'potassiumHaut',
        'À partir de 6, on arrête et on fait un ECG tout de suite.',
      ],
      [
        'arreter',
        ['Vérapamil', 'Diltiazem'],
        'Ce matin',
        'Pouls à 35 et malaise',
        'Bloc auriculo-ventriculaire',
        'bloc',
        'Le nœud auriculo-ventriculaire est trop freiné : on arrête, sous surveillance de l’ECG.',
      ],
      [
        'arreter',
        ['Hydrochlorothiazide', 'Indapamide'],
        'À 85 ans, après 2 semaines',
        'Sodium à 122, confusion',
        '',
        'sodiumBas',
        'Hyponatrémie sous thiazidique : on arrête. Le risque est plus grand chez la personne âgée.',
      ],
      [
        'arreter',
        ['Sotalol'],
        'Après 1 semaine',
        'Syncope, QT à 520 ms',
        '',
        'torsade',
        'Risque de torsades de pointes : on arrête et on corrige le potassium.',
      ],
      [
        'arreter',
        ['Furosémide', 'Ramipril', 'Indapamide', 'Valsartan'],
        'Depuis 2 jours',
        'Vomissements et diarrhée',
        'Bouche sèche, malaise debout',
        'ventre',
        'Déshydratation : on arrête le temps de l’épisode, pour protéger le rein.',
      ],
    ].map(([geste, noms, moment, constat, precision, image, retenir]) => ({
      id: `${geste}-${image}`,
      geste,
      noms,
      moment,
      constat,
      precision,
      image,
      retenir,
    }));

  const niveaux = [
    {
      cle: 'edn-sprint-mini-ordonnance-tension',
      nom: 'À barrer',
      quoi: 'Barre les lignes dangereuses pour ce patient',
      unite: 'Patients',
      depart:
        'Un patient, quatre lignes. Barre celles qui sont dangereuses pour lui, puis délivre l’ordonnance.',
      tempos: [104, 110, 116, 122],
      paliers: [1, 3, 6], // séries qui ajoutent une couche à la musique ; la dernière lance le drop
      cartes: patients,
    },
    {
      cle: 'edn-sprint-mini-ordonnance-tension-2',
      nom: 'Le retour',
      quoi: 'Le patient revient : continuer, remplacer ou arrêter ?',
      unite: 'Retours',
      depart:
        'Le patient revient avec son traitement. Tout va bien : continuer. C’est gênant : remplacer. C’est dangereux : arrêter.',
      tempos: [92, 98, 104, 110],
      paliers: [2, 4, 7],
      cartes: retours,
    },
  ];
  const retour = niveaux[1];

  // ---------- Progression par niveau : « su » vaut 1 quand tout est bon du premier coup, sans aide ----------
  const lire = (n) => {
    const vide = { su: {}, aide: true, tempo: 0, record: 0, tour: {} };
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
      'ordonnance',
      niveaux.map((n) => [n.nom, sues(n, lire(n)), n.cartes.length]),
    );
  }

  // ---------- Musique ----------
  // Deux morceaux propres à ce jeu. La série de bonnes réponses ajoute les couches.
  const morceaux = [
    // Electro : l’imprimante du comptoir fait partie de la batterie.
    {
      id: 'ordonnance-listing',
      key: 48,
      scale: [0, 2, 3, 5, 7, 8, 10],
      chords: [
        [0, 0, 5, 6],
        [3, 5, 0, 4],
      ],
      kick: 'x... ..x. ..x. ....',
      snare: '.... x... .... x...',
      hat: 'x.x. x.xx x.x. x.x.',
      bass: { synth: 'square', pattern: '0.0. ..4. ..0. 7.4.' },
      arp: 'chip',
      lead: 'chip',
      bright: 5400,
      melodies: [
        '0.0. 4.0. 2.0. 6-4- 0.0. 4.0. 7-6- 4---',
        '7--- 4.2. 0.2. 4--- 7--- 6.4. 2.4. 0---',
        '4.4. ..2. 4.6. ..4. 2.2. ..0. 2.4. 0---',
      ],
    },
    // Dembow lent : le coup de tampon tombe sur la grosse caisse.
    {
      id: 'ordonnance-tampon',
      key: 43,
      scale: [0, 2, 3, 5, 7, 8, 10],
      chords: [
        [0, 5, 2, 4],
        [5, 6, 0, 0],
      ],
      kick: 'x... x... x... x...',
      snare: '...x ..x. ...x ..x.',
      hat: '..x. ..x. ..x. ..x.',
      bass: { synth: 'sub', pattern: '0--0 ..4. 0--0 ..2.' },
      arp: 'pluck',
      lead: 'triangle',
      bright: 5000,
      pianoChords: true,
      melodies: [
        '4--2 ..4. 7--- 6.4. 4--2 ..0. 2--- ....',
        '0--2 ..4. 4--- 2.4. 7--6 ..4. 2--- 0---',
        '7--- ..6. 4--2 ..4. 6--- ..4. 2--0 ....',
      ],
    },
  ];
  niveaux.forEach((n, i) => (n.morceau = morceaux[i]));

  const volume = 0.5;
  let audio,
    musique,
    voileSon,
    muet = false;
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
      max = Math.min(x.max ?? 3, partie.aide ? 2 : 3, x.barrer.length + 1),
      voulu = 1 + Math.floor(Math.random() * max),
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
    while (lignes.length + gardees.length < 4 && dangers.length && lignes.length < 2)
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
      aide: sauve.aide,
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
      sauve.aide
        ? 'Si tu hésites, la réponse s’allume en jaune.'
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
      essai =
        !partie.vues.has(x.id) && (sauve.aide === 'toutes' || (sauve.aide && !sauve.su[x.id])),
      a = {
        x,
        essai,
        debut: quand,
        libre: quand + 0.15, // un appui parti pour la carte précédente ne compte pas
        fin: quand + mesureDe * (essai ? 7 : niveau === retour ? 4 : 5),
        sonne: 0, // moment où l’ordonnance est délivrée, ou le tampon donné
        revele: false,
        fautes: 0,
        aidee: false,
        guide: null,
        secours: quand + mesureDe * (niveau === retour ? 1.5 : 2.5),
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
      const { nom } = gestes[x.geste];
      texte = `${rate ? `✗ Il fallait ${nom.toLowerCase()}` : `✓ ${nom}`}. ${x.retenir}`;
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
    sauve.aide = false;
    const { cartes } = niveau,
      n = cartes.length,
      ratees = cartes.filter((x) => partie.ratees.has(x.id)),
      record = partie.points > sauve.record,
      titre = (x) => (niveau === retour ? x.constat : x.qui);
    sauve.record = Math.max(sauve.record, partie.points);
    let suite;
    if (ratees.length)
      suite = `${ratees.length > 1 ? 'Ceux-ci ne sont pas encore sus : réussis-les' : 'Celui-ci n’est pas encore su : réussis-le'} du premier coup au prochain passage.`;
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
    if (a.essai && !a.sonne && !a.guide && t >= a.secours) {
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
    return `<svg viewBox="${cadre.join(' ')}" style="--trait:${(Math.max(l, h * 1.2) / 21).toFixed(2)}" aria-hidden="true"><path d="${trait}"/><path class="cible" d="${cible}"/>${mots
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
        : `<button type="button" data-k="delivrer" disabled><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 3h8v5l-2 4v2h-4v-2L8 8ZM4 14h16v4H4ZM4 21h16"/></svg>Délivrer<kbd>Espace</kbd></button>`;
  }
  // Pose la carte : le patient et sa feuille, ou la boîte et le compte rendu.
  function poser(a) {
    const { x } = a;
    $('feuille').hidden = false;
    if (niveau === retour) {
      $('boite').hidden = false;
      ecrireBoite($('dci'), $('noms'), a.nom);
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
        noms.innerHTML = marquesDe(nom, 15, 10)
          .map(([marque, px]) => `<span data-px="${px}">${marque}<sup>®</sup></span>`)
          .join('');
        // Un nom trop long pour la feuille se resserre ; ses marques aussi, de leur côté.
        const place = e.clientWidth - e.lastChild.offsetWidth - 16;
        b.style.fontSize = '';
        b.style.fontSize = `${parseFloat(getComputedStyle(b).fontSize) * Math.min(1, place / b.scrollWidth)}px`;
        let k = 1;
        do {
          for (const m of noms.children) m.style.fontSize = `${Math.max(8, m.dataset.px * k)}px`;
          k -= 0.05;
        } while (k > 0.4 && noms.scrollWidth > place);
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
  const lier = (texte) => texte.replace(/ (?=[:?%]|ms\b)/g, '\u00a0');
  const dire = (texte, genre = '') => {
    $('dit').textContent = lier(texte);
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
    tracerPouls(c, { L, H, teinte, centre: L / 2 }, battue, enJeu ? 1 - (battue % 1) : 0);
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
      if (niveau === retour) tamponner(Object.keys(gestes)[n - 1]);
      else barrer(n - 1);
    } else if (
      (e.key === ' ' || e.key === 'Enter') &&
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
    dire(niveau === retour ? 'Trois tampons, toujours les mêmes.' : 'Un seul geste : barrer.');
    mesurer();
    $('famille').textContent = theme.label;
    $('nomNiveau').textContent = `L’ordonnance · ${niveau.nom}`;
    $('niveaux').innerHTML = niveaux
      .map(
        (v, i) =>
          `<button type="button" data-n="${i}" aria-pressed="${v === niveau}">${v.nom}<small>${sues(v, lire(v))} / ${v.cartes.length} sus</small></button>`,
      )
      .join('');
    $('reprise').textContent = sauve.aide
      ? lier(niveau.depart)
      : n === total
        ? `Tout est su sans aide. Tempo actuel : ${niveau.tempos[sauve.tempo]} bpm.`
        : `Tu réussis déjà ${n} ${niveau.unite.toLowerCase().slice(0, n > 1 ? undefined : -1)} sur ${total} du premier coup.`;
    $('sans').hidden = !sauve.aide;
    taille();
  }
  choisir(niveaux[0]);
  accueillir();
}
