'use strict';

// Ce que Le déchiffrage demande : les noms, le critère à retenir de chacun, et l’arbre des réponses.
// Un arbre va du général au particulier, quatre branches au plus. Il dépend de l’onde touchée, jamais du
// patient : les mêmes noms sont proposés à chaque fois.
// Critères : collège de cardiologie (items 231, 236, 339), AHA/ACCF/HRS 2009, 4e définition universelle de
// l’infarctus (2018). Un arbre s’écrit ['Nom du groupe', feuille ou groupe, …] ; une feuille est un cas de cas.js.

// Le nom court d’un bouton, lu sous le nom de son groupe, et ce qu’il faut retenir.
const diagnostics = {
  normal: [
    'ECG normal',
    'P devant chaque QRS, 50 à 100/min, PR de 120 à 200 ms, QRS fins, ST plat.',
  ],
  bradycardieSinusale: ['Bradycardie sinusale', 'Une onde P devant chaque QRS, à moins de 50/min.'],
  tachycardieSinusale: ['Tachycardie sinusale', 'Une onde P devant chaque QRS, à plus de 100/min.'],
  arretSinusal: ['Arrêt sinusal', 'Une pause sans onde P, sans rapport avec le cycle de base.'],
  blocSinoAtrial: ['Bloc sino-atrial', 'Une pause sans onde P, qui dure juste deux cycles.'],
  bradycardieTachycardie: [
    'Syndrome bradycardie-tachycardie',
    'La fibrillation s’arrête, et le sinus tarde à repartir.',
  ],
  bav1: ['1er degré', 'PR fixe de plus de 200 ms, et chaque P est suivie d’un QRS.'],
  wenckebach: [
    '2e degré, Mobitz 1',
    'Le PR s’allonge de battement en battement, puis une P est bloquée.',
  ],
  mobitz2: ['2e degré, Mobitz 2', 'Une P est bloquée sans que le PR se soit allongé avant.'],
  bav21: ['2e degré, 2/1', 'Une onde P sur deux est bloquée.'],
  bavHautDegre: ['Haut degré', 'Plusieurs P bloquées de suite, mais quelques-unes passent encore.'],
  bavCompletFin: [
    'Échappement à QRS fins',
    'P et QRS battent chacun à leur rythme. QRS fins : l’échappement naît dans la jonction.',
  ],
  bavCompletLarge: [
    'Échappement à QRS larges',
    'P et QRS battent chacun à leur rythme. QRS larges et lents : échappement ventriculaire, l’asystolie menace.',
  ],
  fibrillation: ['Fibrillation atriale', 'QRS irréguliers, aucune onde P, une ligne qui tremble.'],
  fibrillationBloquee: [
    'Fibrillation et bloc complet',
    'Aucune onde P, une ligne qui tremble, mais des QRS lents et réguliers.',
  ],
  flutter: [
    'Conduction 2/1',
    'Ondes F en toit d’usine à 300/min, une sur deux passe : 150/min, régulier.',
  ],
  flutterVariable: [
    'Conduction variable',
    'Ondes F en toit d’usine à 300/min, conduites tantôt une sur deux, tantôt moins.',
  ],
  jonctionnelle: [
    'Tachycardie jonctionnelle',
    'QRS fins et réguliers, vers 180/min, sans onde P devant. La manœuvre vagale peut l’arrêter.',
  ],
  extrasystoleAtriale: ['Conduite', 'Une onde P en avance, de forme différente, puis un QRS fin.'],
  extrasystoleBloquee: [
    'Bloquée',
    'Une onde P en avance, cachée dans T, que rien ne suit : une fausse pause.',
  ],
  blocFonctionnel: [
    'Avec bloc de branche fonctionnel',
    'Une onde P en avance, puis un QRS large : la branche droite se reposait encore.',
  ],
  extrasystoleVentriculaire: [
    'Extrasystole ventriculaire',
    'Un QRS large, en avance, sans onde P devant.',
  ],
  tachycardieVentriculaire: [
    'Tachycardie ventriculaire',
    'QRS larges et rapides. Les P, quand on les voit, battent à part.',
  ],
  fibrillationVentriculaire: [
    'Fibrillation ventriculaire',
    'Plus aucun QRS, un tracé anarchique : arrêt cardiaque, choc immédiat.',
  ],
  torsades: [
    'Torsade de pointes',
    'Après un QT long, des QRS larges dont l’axe tourne autour de la ligne de base.',
  ],
  asystolie: ['Asystolie', 'Une ligne plate, ni P ni QRS : arrêt cardiaque, pas de choc.'],
  blocDroit: ['Complet', 'QRS de 120 ms ou plus, rSR’ en V1, S large en D1 et V6.'],
  blocDroitIncomplet: ['Incomplet', 'rSR’ en V1, mais des QRS de moins de 120 ms.'],
  blocGauche: [
    'Branche gauche',
    'QRS de 120 ms ou plus, rS ou QS en V1, R large et sans q en D1 et V6.',
  ],
  hemiblocAnterieur: [
    'Hémibloc antérieur gauche',
    'Axe très gauche, petite q en D1 et aVL, S profonde en D3.',
  ],
  hemiblocPosterieur: [
    'Hémibloc postérieur gauche',
    'Axe droit, S en D1 et aVL, petite q et grande R en D3.',
  ],
  bifasciculaireAnterieur: [
    'Branche droite et hémibloc antérieur',
    'rSR’ en V1 avec un axe très gauche : seule l’hémibranche postérieure conduit encore.',
  ],
  bifasciculairePosterieur: [
    'Branche droite et hémibloc postérieur',
    'rSR’ en V1 avec un axe droit : seule l’hémibranche antérieure conduit encore.',
  ],
  susAnteroseptal: ['Antéroseptal', 'ST monte de V1 à V3 : artère interventriculaire antérieure.'],
  susAnterieur: [
    'Antéro-septo-apical',
    'ST monte de V1 à V4 : artère interventriculaire antérieure.',
  ],
  susAnterieurEtendu: [
    'Antérieur étendu',
    'ST monte de V1 à V6, en D1 et aVL : artère interventriculaire antérieure, près de son origine.',
  ],
  susInferieur: [
    'Inférieur seul',
    'ST monte en D2, D3 et aVF, et descend en aVL. V3R et V4R restent plats.',
  ],
  susInferieurDroit: [
    'Inférieur et ventricule droit',
    'ST monte en D2, D3 et aVF, et aussi en V3R et V4R : pas de dérivé nitré.',
  ],
  susLateral: ['Latéral', 'ST monte en D1, aVL, V5 et V6.'],
  susBasal: ['Basal', 'ST descend de V1 à V3 : c’est le miroir. Il monte en V7, V8 et V9.'],
  sousDecalage: [
    'Sous-décalage de ST',
    'ST descend dans plusieurs dérivations, sans sus-décalage ailleurs.',
  ],
  tNegatives: ['Ondes T négatives', 'T négatives, profondes et symétriques, de V2 à V5.'],
  necroseInferieure: [
    'Séquelle inférieure',
    'Ondes Q larges et profondes en D2, D3 et aVF, ST plat.',
  ],
  necroseAnterieure: ['Séquelle antérieure', 'Ondes Q ou QS en V1, V2, V3 et V4, ST plat.'],
  pericardite: [
    'Péricardite aiguë',
    'ST monte presque partout, concave et sans miroir ; PQ descend.',
  ],
  hyperkaliemie: ['Hyperkaliémie', 'T amples, pointues et étroites.'],
  hyperkaliemieGrave: [
    'Hyperkaliémie menaçante',
    'P effacées, QRS très larges qui rejoignent des T pointues : l’arrêt cardiaque menace.',
  ],
  hypokaliemie: ['Hypokaliémie', 'T aplaties, ST qui descend, puis une onde U.'],
  hypocalcemie: ['Hypocalcémie', 'QT long parce que ST s’étire ; T garde sa largeur.'],
  hypercalcemie: ['Hypercalcémie', 'QT court : le segment ST a presque disparu.'],
  qtLong: [
    'QT long',
    'QTc long, et T s’étale. Médicaments ou anomalie génétique : la torsade menace.',
  ],
  digitaliques: ['Imprégnation digitalique', 'ST descend en cupule, avec un QT court.'],
  atriumGauche: [
    'Hypertrophie atriale gauche',
    'P de plus de 120 ms, à double bosse en D2, négative à la fin en V1.',
  ],
  atriumDroit: ['Hypertrophie atriale droite', 'P pointue de plus de 2,5 mm en D2, D3 et aVF.'],
  ventriculeGauche: [
    'Hypertrophie ventriculaire gauche',
    'S de V1 + R de V5 ou V6 : plus de 35 mm.',
  ],
  ventriculeDroit: [
    'Hypertrophie ventriculaire droite',
    'Axe droit, grande R en V1, S profonde en V6.',
  ],
  emboliePulmonaire: [
    'Embolie pulmonaire',
    'Tachycardie, S en D1, Q en D3, T négatives de V1 à V3 : le cœur droit souffre.',
  ],
  epanchement: [
    'Épanchement péricardique',
    'QRS minuscules, dont la taille alterne d’un battement à l’autre : la tamponnade menace.',
  ],
  preexcitation: [
    'Préexcitation',
    'PR de moins de 120 ms, et une onde delta empâte le début du QRS.',
  ],
  fibrillationPreexcitee: [
    'Fibrillation préexcitée',
    'QRS irréguliers, larges et changeants, très rapides : la fibrillation passe par le faisceau accessoire.',
  ],
  brugada: [
    'Syndrome de Brugada',
    'En V1 et V2, ST monte en dôme puis descend vers une T négative.',
  ],
  stimulationAtriale: ['Atrial', 'Un spicule devant chaque P, puis un QRS fin.'],
  stimulationVentriculaire: ['Ventriculaire', 'Un spicule devant chaque QRS, qui est large.'],
  stimulationDouble: [
    'Atrial puis ventriculaire',
    'Deux spicules : un devant P, un devant un QRS large.',
  ],
};

const arbresEcg = (() => {
  const P = ['P', 'PR', 'Pbloquee', 'Pprecoce'],
    QRS = ['QRS', 'ventricule'],
    REPOS = ['ST', 'T', 'QT'],
    RYTHME = ['RR', 'ligne', 'pause', 'partout', 'torsade'],
    tout = [...P, ...QRS, ...REPOS, ...RYTHME, 'spicule'];
  const flutter = ['Flutter atrial', 'flutter', 'flutterVariable'],
    esa = ['Extrasystole atriale', 'extrasystoleAtriale', 'extrasystoleBloquee', 'blocFonctionnel'],
    bavs = [
      'bav1',
      ['2e degré', 'wenckebach', 'mobitz2', 'bav21'],
      'bavHautDegre',
      ['Complet', 'bavCompletFin', 'bavCompletLarge'],
    ],
    branches = [
      ['Branche droite', 'blocDroit', 'blocDroitIncomplet'],
      'blocGauche',
      ['Hémibloc gauche', 'hemiblocAnterieur', 'hemiblocPosterieur'],
      ['Bloc bifasciculaire', 'bifasciculaireAnterieur', 'bifasciculairePosterieur'],
    ],
    territoires = [
      ['Antérieur', 'susAnteroseptal', 'susAnterieur', 'susAnterieurEtendu'],
      ['Inférieur', 'susInferieur', 'susInferieurDroit'],
      'susLateral',
      'susBasal',
    ],
    sansSus = ['Sans sus-décalage', 'sousDecalage', 'tNegatives'],
    ions = [
      ['Potassium', 'hyperkaliemie', 'hyperkaliemieGrave', 'hypokaliemie'],
      ['Calcium', 'hypocalcemie', 'hypercalcemie'],
      'qtLong',
      'digitaliques',
    ],
    sequelles = ['necroseInferieure', 'necroseAnterieure'],
    atriums = ['atriumGauche', 'atriumDroit'],
    volumes = ['ventriculeGauche', 'ventriculeDroit', 'emboliePulmonaire', 'epanchement'],
    stimulateurs = ['stimulationAtriale', 'stimulationVentriculaire', 'stimulationDouble'],
    pauses = ['arretSinusal', 'blocSinoAtrial', 'bradycardieTachycardie'];
  // Par niveau : les ondes touchées, la question, les réponses.
  return {
    sinus: [
      [tout, 'Quel rythme ?', ['bradycardieSinusale', 'tachycardieSinusale', 'fibrillation']],
    ],
    rapide: [
      [
        tout,
        'Quelle tachycardie ?',
        ['tachycardieSinusale', 'fibrillation', flutter, 'jonctionnelle'],
      ],
    ],
    avance: [[tout, 'Quel battement en avance ?', [esa, 'extrasystoleVentriculaire']]],
    arret: [
      [
        tout,
        'Quel rythme ?',
        ['tachycardieVentriculaire', 'fibrillationVentriculaire', 'torsades', 'asystolie'],
      ],
    ],
    noeud: [
      [[...P, ...QRS, ...REPOS], 'Quel bloc atrioventriculaire ?', bavs],
      [RYTHME, 'Quel rythme ?', ['bradycardieSinusale', 'fibrillation', 'fibrillationBloquee']],
    ],
    branches: [[tout, 'Quel bloc ?', branches]],
    bouchee: [[tout, 'Quel territoire ?', territoires]],
    souffre: [
      [QRS, 'Quelle séquelle d’infarctus ?', sequelles],
      [
        [...REPOS, ...P, ...RYTHME],
        'Quel diagnostic ?',
        [
          ['Syndrome coronarien aigu avec sus-décalage', 'susAnterieur', 'susInferieur'],
          ['Syndrome coronarien aigu sans sus-décalage', 'sousDecalage', 'tNegatives'],
          'pericardite',
        ],
      ],
    ],
    ions: [[tout, 'Quelle cause ?', ions]],
    cavites: [
      [P, 'Quel atrium ?', atriums],
      [[...QRS, ...REPOS, ...RYTHME], 'Quel diagnostic ?', volumes],
    ],
    pieges: [
      [
        [...P, ...QRS, 'RR'],
        'Quel diagnostic ?',
        ['preexcitation', 'fibrillationPreexcitee', 'blocGauche', 'blocDroit'],
      ],
      [REPOS, 'Quel diagnostic ?', ['brugada', 'susAnteroseptal']],
      [['pause', 'ligne', 'partout', 'torsade'], 'Quelle pause ?', pauses],
      [['spicule'], 'Quel stimulateur ?', stimulateurs],
    ],
    garde: [
      [
        P,
        'Que montre P ?',
        [
          ['Bloc atrioventriculaire', ...bavs],
          ['Extrasystole', ...esa.slice(1)],
          ['Hypertrophie atriale', ...atriums],
          'preexcitation',
        ],
      ],
      [
        QRS,
        'Que montre le QRS ?',
        [
          ['Bloc dans une branche', ...branches],
          ['Cavités, péricarde, poumon', ...volumes],
          ['Séquelle d’infarctus', ...sequelles],
          [
            'Départ dans le ventricule',
            'extrasystoleVentriculaire',
            'tachycardieVentriculaire',
            ['Faisceau accessoire', 'preexcitation', 'fibrillationPreexcitee'],
          ],
        ],
      ],
      [
        REPOS,
        'Que montrent ST et T ?',
        [
          ['Syndrome coronarien aigu', ['Avec sus-décalage', ...territoires], sansSus],
          ['Ions et médicaments', ...ions],
          'pericardite',
          'brugada',
        ],
      ],
      [
        RYTHME,
        'Quel rythme ?',
        [
          ['Sinusal', 'bradycardieSinusale', 'tachycardieSinusale'],
          [
            'Supraventriculaire',
            [
              'Fibrillation atriale',
              'fibrillation',
              'fibrillationBloquee',
              'fibrillationPreexcitee',
            ],
            flutter,
            'jonctionnelle',
          ],
          ['Ventriculaire', 'tachycardieVentriculaire', 'fibrillationVentriculaire', 'torsades'],
          ['Pause ou arrêt', ...pauses, 'asystolie'],
        ],
      ],
      [['spicule'], 'Quel stimulateur ?', stimulateurs],
    ],
  };
})();
