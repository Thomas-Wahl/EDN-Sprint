'use strict';

// L’ordonnance, famille « Tension et cœur » (objectifs 330-02 à 330-05).
//
// Classes : [ce que c’est, groupe, médicaments]. Deux lignes à garder ne viennent jamais du même groupe.
// Patients : « barrer » : [lignes à rayer, pourquoi] ; « garder » : lignes sans danger pour lui ;
// « max » : nombre de lignes à rayer, au plus.
// Retours : [tampon, médicaments possibles, moment, constat, précision, dessin, phrase].
// Dessins, comme dans schemas.js : « trait » à la couleur de la matière, « cible » en blanc, « mots »
// [x, y, texte, corps]. Un nom absent d’ici reprend un dessin du tri.
{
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
  const coeur = 'M16 27 5 17C-1 9 9 3 16 11 23 3 33 9 27 17Z',
    pied =
      'M9 3v8c0 3.5-4.5 4-4.5 7 0 1.5 1 2 2.5 2h10c2 0 3-1.5 2-3-1.5-2-3.5-2.5-3.5-6V3M8 15.5q3 1.5 4.5-1',
    ion = 'M6 16a10 10 0 1 0 20 0 10 10 0 1 0-20 0';
  const renine = ['Ramipril', 'Valsartan', 'Périndopril', 'Candésartan'];

  contenus.tension = {
    matiere: 'cardio',
    classes,
    dessins: {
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
    },
    patients: [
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
        retenir:
          'Grossesse : ni IEC ni ARA II. Labétalol, nicardipine et nifédipine sont possibles.',
      },
      {
        id: 'stenose',
        qui: 'Sténose des deux artères rénales',
        image: 'stenose',
        barrer: [
          [
            [...medicaments('iec'), ...medicaments('ara')],
            'il ferait chuter la filtration du rein',
          ],
        ],
        garder: ['Amlodipine', 'Bisoprolol', 'Lercanidipine', 'Nicardipine', 'Nébivolol'],
        retenir:
          'Sténose des deux artères rénales : ni IEC ni ARA II, la filtration s’effondrerait.',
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
          [
            ['Indapamide', 'Hydrochlorothiazide', 'Furosémide'],
            'il fait encore perdre du potassium',
          ],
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
        garder: [
          'Bisoprolol',
          'Carvédilol',
          'Ramipril',
          'Valsartan',
          'Spironolactone',
          'Furosémide',
        ],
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
    ],
    retours: [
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
    ],
    niveaux: [
      {
        cle: 'edn-sprint-mini-ordonnance-tension',
        nom: 'À barrer',
        quoi: 'Barre les lignes dangereuses pour ce patient',
        unite: 'Patients',
        depart:
          'Un patient, quatre lignes. Barre celles qui sont dangereuses pour lui, puis délivre l’ordonnance.',
        tempos: [104, 110, 116, 122],
        paliers: [1, 3, 6], // séries qui ajoutent une couche à la musique ; la dernière lance le drop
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
      },
    ],
    morceaux: [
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
    ],
  };
}
