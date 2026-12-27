'use strict';

// La table de mixage, famille « Immunité » (objectifs 189-05, 201-08, 202-04 à 202-07). Même format que table-psy.js.
{
  const mesures = {
    pn: { nom: 'Neutrophiles', symbole: 'PN', voie: 'drums', pronom: 'ils' },
    creat: { nom: 'Créatinine', symbole: 'Cr', voie: 'bass', pronom: 'elle' },
    alat: { nom: 'Transaminases', symbole: 'ALAT', voie: 'pad', pronom: 'elles' },
    ldl: { nom: 'Cholestérol', symbole: 'LDL', voie: 'lead' },
  };
  const zones = {
    tete: ['Tête', 150, 33, -1, 22],
    oeil: ['Œil', 177, 76, 1, 66],
    bouche: ['Bouche', 148, 116, -1, 108],
    bronches: ['Poumons', 116, 184, -1, 158],
    coeur: ['Cœur et tension', 184, 188, 1, 160],
    foie: ['Foie', 126, 228, -1, 208],
    pancreas: ['Pancréas', 174, 238, 1, 206],
    main: ['Mains', 52, 272, -1, 258],
    peau: ['Peau', 238, 236, 1, 250],
    ventre: ['Intestin', 176, 276, 1, 294],
    foetus: ['Grossesse', 140, 290, -1, 308],
    vessie: ['Reins et vessie', 114, 328, -1, 356],
    genital: ['Fertilité', 162, 334, 1, 338],
    cheville: ['Veines des jambes', 182, 380, 1, 382],
  };
  const MONTE = 1,
    BAISSE = -1,
    possible = 'Possible aussi, mais ce n’est pas l’effet à trouver ici.',
    peu = 'Possible aussi, mais cherche l’effet principal.',
    bilan = 'C’est dans Le bilan. Cherche une autre zone.',
    vrai = (texte) => `${texte}, vrai aussi. Cherche une autre zone.`,
    infection = vrai('Infections'),
    interdit = 'À éviter aussi pendant la grossesse. Cherche une autre zone.',
    biomedicament = { bronches: infection, peau: possible, foie: possible, coeur: possible };

  contenus.immuno = {
    matiere: 'rhumato',
    titre: 'Immunité',
    classes: {
      methotrexate: ['Méthotrexate', 'un antifolique', 'Méthotrexate'],
      azathioprine: ['Azathioprine', 'un antimétabolite', 'Azathioprine'],
      mycophenolate: ['Mycophénolate', 'un antimétabolite', 'Mycophénolate'],
      leflunomide: ['Léflunomide', 'un antimétabolite', 'Léflunomide'],
      cyclophosphamide: ['Cyclophosphamide', 'un alkylant', 'Cyclophosphamide'],
      ciclosporine: ['Ciclosporine', 'un anticalcineurine', 'Ciclosporine'],
      tacrolimus: ['Tacrolimus', 'un anticalcineurine', 'Tacrolimus'],
      mtor: ['Inhibiteur de mTOR', 'un inhibiteur de mTOR', 'Sirolimus', 'Évérolimus'],
      jak: [
        'Inhibiteur de JAK',
        'un inhibiteur de JAK',
        'Tofacitinib',
        'Baricitinib',
        'Upadacitinib',
      ],
      hydroxychloroquine: [
        'Hydroxychloroquine',
        'un antipaludéen de synthèse',
        'Hydroxychloroquine',
      ],
      sulfasalazine: ['Sulfasalazine', 'un aminosalicylé', 'Sulfasalazine'],
      apremilast: ['Aprémilast', 'un inhibiteur de la PDE4', 'Aprémilast'],
      tnf: ['Anti‑TNF alpha', 'un anti‑TNF alpha', 'Infliximab', 'Adalimumab', 'Étanercept'],
      il6: ['Anti‑IL‑6', 'un anti‑IL‑6', 'Tocilizumab', 'Sarilumab'],
      il17: ['Anti‑IL‑17', 'un anti‑IL‑17', 'Sécukinumab', 'Ixékizumab', 'Bimékizumab'],
      dupilumab: ['Dupilumab', 'un anti‑IL‑4 et IL‑13', 'Dupilumab'],
      rituximab: ['Rituximab', 'un anti‑CD20', 'Rituximab'],
      abatacept: ['Abatacept', 'un bloqueur de la costimulation', 'Abatacept'],
      c5: ['Anti‑C5', 'un anti‑C5 du complément', 'Éculizumab', 'Ravulizumab'],
    },
    niveaux: [
      {
        cle: 'edn-sprint-mini-table-immuno',
        nom: 'Le bilan',
        quoi: 'Règle ce que chaque médicament fait monter ou baisser',
        question: 'qu’est-ce qui monte, qu’est-ce qui baisse ?',
        depart:
          'Pousse un curseur si le médicament fait monter, tire-le s’il fait baisser. Un voyant sur la boîte par réglage à trouver, avant le drop.',
        tempos: [112, 116, 120, 124],
        cibles: mesures,
        cartes: [
          [
            'methotrexate',
            { pn: BAISSE, alat: MONTE },
            'Si le rein faiblit, il s’accumule : créatinine aussi à chaque bilan.',
            { rares: { creat: [MONTE, peu] } },
          ],
          [
            'azathioprine',
            { pn: BAISSE },
            'NFS chaque semaine au début. TPMT basse : la moelle s’arrête.',
            { rares: { alat: [MONTE, peu] } },
          ],
          [
            'mycophenolate',
            { pn: BAISSE },
            'Il bloque les lymphocytes, et parfois toute la moelle.',
            { rares: { alat: [MONTE, peu], creat: [MONTE, peu], ldl: [MONTE, peu] } },
          ],
          [
            'leflunomide',
            { alat: MONTE, pn: BAISSE },
            'Les deux se surveillent toutes les 2 semaines pendant 6 mois.',
            { rares: { ldl: [MONTE, peu] } },
          ],
          [
            'cyclophosphamide',
            { pn: BAISSE },
            'Le creux arrive 8 à 14 jours après la perfusion.',
            { rares: { alat: [MONTE, peu], creat: [MONTE, peu] } },
          ],
          [
            'ciclosporine',
            { creat: MONTE, ldl: MONTE },
            'Toxique pour le rein : on dose son taux avant la prise.',
            { rares: { alat: [MONTE, peu] } },
          ],
          [
            'tacrolimus',
            { creat: MONTE },
            'Toxique pour le rein, comme la ciclosporine. La glycémie monte aussi.',
            { rares: { alat: [MONTE, peu], ldl: [MONTE, peu], pn: [BAISSE, peu] } },
          ],
          [
            'mtor',
            { ldl: MONTE },
            'Les triglycérides montent aussi. Il ménage le rein.',
            { rares: { pn: [BAISSE, peu], alat: [MONTE, peu], creat: [MONTE, peu] } },
          ],
          [
            'sulfasalazine',
            { pn: BAISSE, alat: MONTE },
            'Fièvre et mal de gorge : numération le jour même.',
            { rares: { creat: [MONTE, peu] } },
          ],
          [
            'jak',
            { ldl: MONTE, pn: BAISSE },
            'Bilan lipidique 8 à 12 semaines après le début.',
            { rares: { alat: [MONTE, peu], creat: [MONTE, peu] } },
          ],
          [
            'il6',
            { ldl: MONTE, pn: BAISSE, alat: MONTE },
            'Et la CRP tombe à presque rien, même pendant une infection.',
          ],
        ],
      },
      {
        cle: 'edn-sprint-mini-table-immuno-2',
        nom: 'Le corps',
        quoi: 'Touche le corps là où chaque médicament peut se faire sentir',
        question: 'où peut-il se faire sentir ?',
        depart:
          'Touche la zone de chaque effet indésirable à connaître. Un voyant sur la boîte par effet à trouver, avant le drop.',
        tempos: [122, 126, 130, 134],
        cibles: zones,
        cartes: [
          [
            'methotrexate',
            { bronches: 'Pneumopathie', bouche: 'Aphtes', foetus: 'Malformations' },
            'Une prise par semaine, jamais plus. Toux et fièvre : on arrête.',
            { rares: { foie: bilan, ventre: vrai('Nausées'), peau: possible, vessie: bilan } },
          ],
          [
            'leflunomide',
            { ventre: 'Diarrhée', coeur: 'Tension en hausse', foetus: 'Malformations' },
            'Il reste des mois dans le corps : colestyramine pour l’éliminer.',
            {
              rares: {
                foie: bilan,
                bronches: vrai('Pneumopathie'),
                main: vrai('Fourmis dans les mains et les pieds'),
                cheville: vrai('Fourmis dans les mains et les pieds'),
                peau: possible,
                bouche: possible,
              },
            },
          ],
          [
            'azathioprine',
            { pancreas: 'Pancréatite', peau: 'Cancers de la peau' },
            'Crème solaire. Elle reste possible pendant la grossesse.',
            { rares: { foie: bilan, ventre: vrai('Nausées'), bronches: infection } },
          ],
          [
            'mycophenolate',
            { ventre: 'Diarrhée', foetus: 'Malformations' },
            'Contraception, et test de grossesse avant de commencer.',
            { rares: { bronches: infection, peau: possible, bouche: possible, foie: possible } },
          ],
          [
            'cyclophosphamide',
            { vessie: 'Urines rouges', genital: 'Stérilité', foetus: 'Malformations' },
            'Bien boire, et du mesna. Congeler ovocytes ou sperme avant.',
            {
              rares: {
                tete: vrai('Les cheveux tombent'),
                peau: possible,
                ventre: vrai('Nausées'),
                bouche: vrai('Aphtes'),
                coeur: possible,
                bronches: infection,
              },
            },
          ],
          [
            'ciclosporine',
            { bouche: 'Gencives gonflées', peau: 'Poils', coeur: 'Tension en hausse' },
            'Et le rein, dans Le bilan. Pas de pamplemousse.',
            {
              rares: {
                vessie: bilan,
                main: vrai('Tremblement'),
                pancreas: possible,
                ventre: possible,
                tete: possible,
                foie: possible,
                bronches: infection,
              },
            },
          ],
          [
            'tacrolimus',
            { main: 'Tremblement', pancreas: 'Diabète' },
            'Glycémie à surveiller, et son taux dans le sang.',
            {
              rares: {
                vessie: bilan,
                coeur: vrai('Tension en hausse'),
                ventre: vrai('Diarrhée'),
                tete: vrai('Les cheveux tombent'),
                peau: possible,
                foie: possible,
                bronches: infection,
              },
            },
          ],
          [
            'mtor',
            { bouche: 'Aphtes', bronches: 'Pneumopathie', peau: 'Cicatrise mal' },
            'On l’arrête avant une opération.',
            {
              rares: {
                cheville: vrai('Œdèmes'),
                ventre: possible,
                pancreas: possible,
                genital: possible,
                vessie: possible,
                coeur: possible,
                foetus: interdit,
              },
            },
          ],
          [
            'jak',
            { cheville: 'Phlébite', peau: 'Zona', coeur: 'Infarctus' },
            'Après 65 ans ou chez le fumeur : seulement s’il n’y a rien d’autre.',
            {
              rares: {
                bronches: vrai('Embolie, tuberculose'),
                foetus: interdit,
                foie: possible,
                ventre: possible,
              },
            },
          ],
          [
            'hydroxychloroquine',
            { oeil: 'Rétine', coeur: 'QT long' },
            'OCT et champ visuel chaque année, après 5 ans.',
            {
              rares: {
                peau: vrai('Taches'),
                ventre: possible,
                tete: possible,
                foie: possible,
                foetus: 'Dans le lupus, on la garde enceinte. Cherche une autre zone.',
              },
            },
          ],
          [
            'sulfasalazine',
            { genital: 'Sperme appauvri', peau: 'Éruption grave' },
            'Interdite si allergie aux sulfamides. La fertilité revient à l’arrêt.',
            {
              rares: {
                ventre: vrai('Nausées'),
                foie: bilan,
                bronches: possible,
                vessie: vrai('Urines orange'),
                tete: possible,
              },
            },
          ],
          [
            'apremilast',
            { ventre: 'Diarrhée', tete: 'Dépression' },
            'Peser à chaque visite : on maigrit.',
            { rares: { foetus: interdit, bronches: possible, peau: possible } },
          ],
          [
            'tnf',
            {
              bronches: 'Tuberculose',
              coeur: 'Insuffisance cardiaque',
              tete: 'Plaques, comme une SEP',
            },
            'Test IGRA et radio des poumons avant de commencer.',
            {
              rares: {
                peau: vrai('Psoriasis, lupus'),
                foie: vrai('Réveil de l’hépatite B'),
                oeil: possible,
              },
            },
          ],
          [
            'il6',
            { ventre: 'Côlon percé' },
            'Diverticules : on évite. La CRP, muette, ne prévient plus.',
            { rares: { ...biomedicament, foie: bilan, bouche: possible } },
          ],
          [
            'il17',
            { bouche: 'Candidose', ventre: 'Maladie de Crohn' },
            'Pas si le patient a une maladie de l’intestin.',
            { rares: biomedicament },
          ],
          [
            'dupilumab',
            { oeil: 'Conjonctivite' },
            'Larmes artificielles, et avis de l’ophtalmologiste si ça dure.',
            { rares: { peau: possible, bouche: possible } },
          ],
          [
            'rituximab',
            { foie: 'Réveil de l’hépatite B', tete: 'Leucoencéphalopathie' },
            'La LEMP vient du virus JC. Doser les IgG, vacciner avant.',
            { rares: { bronches: infection, peau: possible, coeur: possible } },
          ],
          [
            'abatacept',
            { bronches: 'BPCO aggravée' },
            'Prudence chez le fumeur essoufflé.',
            { rares: { peau: possible, tete: possible, coeur: possible, foie: possible } },
          ],
          [
            'c5',
            { tete: 'Méningite' },
            'Vaccin contre le méningocoque 2 semaines avant. Toute fièvre est une urgence.',
            { rares: { bronches: infection, peau: possible } },
          ],
        ],
      },
    ],
    morceaux: [
      // Le greffon : une soul posée, le cœur bat doucement contre une basse qui veille.
      {
        id: 'table-greffon',
        key: 39,
        scale: [0, 2, 4, 5, 7, 9, 10],
        kick: 'x... ...x x... ....',
        snare: '.... x... .... x...',
        hat: 'x.x. x.xx x.x. x.x.',
        bass: { synth: 'piano', pattern: '0... 0.4. 5... 3.2.' },
        arp: 'triangle',
        lead: 'bell',
        bright: 4700,
        swing: 0.14,
        chords: [
          [0, 5, 3, 4],
          [3, 4, 5, 0],
        ],
        melodies: [
          '4... 5.4. 2--- .... 3... 4.2. 0--- ....',
          '7--- 5.4. 5... 7... 9... 7.5. 4--- ....',
          '0.2. 4... 5... 4.2. 3... 2.1. 0--- ----',
        ],
      },
      // Le veilleur : une électro de nuit, des impulsions régulières et un signal qui se perd.
      {
        id: 'table-veilleur',
        key: 36,
        scale: [0, 2, 3, 5, 7, 8, 10],
        kick: 'x... x... x... x..x',
        snare: '.... x... .... x...',
        hat: '.xx. .x.x .xx. .xxx',
        bass: { synth: 'pluck', pattern: '0.00 .0.3 5.55 .4.2' },
        arp: 'square',
        lead: 'pluck',
        bright: 5300,
        chords: [
          [0, 6, 5, 3],
          [3, 5, 4, 0],
        ],
        melodies: [
          '0... 5... 4.3. 2... 3--- 5... 7--- ....',
          '9.7. 5... 7... 3... 5.4. 3.2. 0--- ....',
          '7... 7.8. 7... 5... 3... 3.5. 2--- 0---',
        ],
      },
    ],
  };
}
