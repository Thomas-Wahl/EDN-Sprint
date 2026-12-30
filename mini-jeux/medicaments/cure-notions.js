'use strict';

// Les quatre niveaux de « La cure » : les patients et ce qu’il faut retenir.
// Le nombre après « franc » : 0, un cas typique ; 2, un chiffre tout près du seuil, ou un piège.
// La bonne réponse est calculée par cure.js. signes : [petit dessin, texte, décisif ?].
// Sources et oublis volontaires : contenu-cure-chimio.md.
{
  const auHasard = (l) => l[Math.floor(Math.random() * l.length)];
  const entre = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
  const dixieme = (a, b) => entre(a * 10, b * 10) / 10;
  const virgule = (v) => String(v).replace('.', ',');
  const rang = (n) => (n === 1 ? '1ʳᵉ cure' : `${n}ᵉ cure`);
  // Le cas qui va bien revient assez souvent pour qu’on ne puisse pas répondre « non » les yeux fermés.
  const vaBien = () => Math.random() < 0.36;

  // ---------- 1. Feu vert ----------
  const NORMAL = {
    doxorubicine: () => ({ fevg: entre(58, 66), dose: 60 }),
    epirubicine: () => ({ fevg: entre(58, 66), dose: 100 }),
    cisplatine: () => ({ clairance: entre(84, 112) }),
    carboplatine: () => ({ clairance: entre(86, 112) }),
    bleomycine: () => ({ dlco: entre(82, 96) }),
    fluorouracile: () => ({ uracile: entre(6, 13) }),
    capecitabine: () => ({ uracile: entre(6, 13) }),
    irinotecan: () => ({ gilbert: false }),
    oxaliplatine: () => ({ nerfs: 0 }),
    paclitaxel: () => ({ nerfs: 0 }),
    cyclophosphamide: () => ({ sang: false }),
    ifosfamide: () => ({ sang: false }),
    methotrexate: () => ({ clairance: entre(86, 112) }),
  };
  const patient = (med, o = {}) => {
    const x = {
      med,
      age: entre(44, 71),
      cure: entre(2, 5),
      pnn: dixieme(2.3, 5.4),
      plaquettes: entre(17, 31) * 10,
      temp: dixieme(36.6, 37.1),
      ...NORMAL[med](),
      ...o,
    };
    if (x.dose) x.recu ??= (x.cure - 1) * x.dose;
    x.signes = [
      ['age', `${x.age} ans, ${rang(x.cure)}`, x.conserve === false],
      ['neutro', `Neutrophiles ${virgule(x.pnn)} G/L`, x.pnn < 1],
      ['temp', `${virgule(x.temp)} °C`, x.temp >= 38.3],
      ['plaquettes', `Plaquettes ${x.plaquettes} G/L`, x.plaquettes < 50],
      ...(x.plus ? [x.plus] : []),
    ];
    return x;
  };
  const SAINS = [
    'doxorubicine',
    'cisplatine',
    'carboplatine',
    'oxaliplatine',
    'paclitaxel',
    'bleomycine',
    'irinotecan',
  ];
  const FEU = [
    {
      id: 'coeur',
      nom: 'Anthracycline et cœur',
      retenir: 'Anthracycline : FEVG avant et pendant. Sous 50 %, on change.',
      etapes: ['organe', 'cure'],
      tirer: (franc) =>
        patient(auHasard(['doxorubicine', 'epirubicine']), {
          fevg: vaBien()
            ? [entre(60, 66), entre(56, 62), entre(53, 57)][franc]
            : [entre(28, 36), entre(36, 43), entre(43, 47)][franc],
        }),
    },
    {
      id: 'cumul',
      nom: 'Anthracycline, dose d’une vie',
      retenir: 'Dose cumulée : 550 mg/m² pour la doxorubicine, 900 pour l’épirubicine.',
      etapes: ['organe', 'cure'],
      tirer: (franc) => {
        const [med, recu] = auHasard(
          [
            [
              ['doxorubicine', 540],
              ['epirubicine', 900],
              ['doxorubicine', 180],
            ],
            [
              ['doxorubicine', 540],
              ['epirubicine', 850],
              ['epirubicine', 500],
            ],
            [
              ['doxorubicine', 510],
              ['doxorubicine', 540],
              ['epirubicine', 850],
              ['epirubicine', 600],
            ],
          ][franc],
        );
        return patient(med, {
          recu,
          cure: 1,
          focus: 'cumul',
          plus: ['perfusion', 'Déjà {traité|traitée} pour un lymphome'],
        });
      },
    },
    {
      id: 'cisplatine',
      nom: 'Cisplatine, rein et oreille',
      retenir: 'Cisplatine : interdit sous 60 mL/min ou si l’audition est abîmée.',
      etapes: ['organe', 'cure'],
      tirer: (franc) => {
        const cas = vaBien() ? 'ok' : auHasard(['rein', 'rein', 'oreille']);
        return patient('cisplatine', {
          clairance:
            cas === 'rein'
              ? [entre(28, 40), entre(40, 50), entre(50, 56)][franc]
              : [entre(88, 112), entre(78, 95), entre(66, 76)][franc],
          sourd: cas === 'oreille',
        });
      },
    },
    {
      id: 'carboplatine',
      nom: 'Carboplatine et rein',
      retenir: 'Carboplatine : la dose se calcule sur la clairance, elle baisse avec elle.',
      etapes: ['organe', 'cure'],
      tirer: (franc) =>
        patient('carboplatine', {
          clairance: vaBien()
            ? entre(90, 112)
            : [entre(34, 40), entre(40, 48), entre(46, 54)][franc],
        }),
    },
    {
      id: 'poumons',
      nom: 'Bléomycine et poumon',
      retenir: 'Bléomycine : diffusion du CO avant et pendant. Si elle chute, arrêt.',
      etapes: ['organe', 'cure'],
      tirer: (franc) =>
        patient('bleomycine', {
          dlco: vaBien()
            ? [entre(86, 98), entre(80, 92), entre(76, 84)][franc]
            : [entre(32, 42), entre(40, 50), entre(48, 56)][franc],
        }),
    },
    {
      id: 'dpd',
      nom: 'Fluorouracile et uracilémie',
      retenir:
        'Uracilémie : moins de 16, dose pleine ; de 16 à 150, dose baissée ; au‑delà, interdit.',
      etapes: ['organe', 'cure'],
      tirer: (franc) =>
        patient(auHasard(['fluorouracile', 'capecitabine']), {
          cure: 1,
          uracile: auHasard([
            [entre(5, 9), entre(8, 12), entre(11, 14)][franc],
            [entre(50, 80), entre(28, 90), entre(20, 34)][franc],
            [entre(200, 320), entre(170, 260), entre(152, 180)][franc],
          ]),
        }),
    },
    {
      id: 'attente',
      nom: 'Uracilémie pas encore reçue',
      retenir: 'Pas de fluorouracile ni de capécitabine sans uracilémie : le résultat d’abord.',
      etapes: ['organe', 'cure'],
      tirer: () => patient(auHasard(['fluorouracile', 'capecitabine']), { cure: 1, uracile: null }),
    },
    {
      id: 'gilbert',
      nom: 'Irinotécan et UGT1A1',
      retenir: 'Irinotécan : l’UGT1A1 l’élimine. Maladie de Gilbert, on baisse la dose.',
      etapes: ['organe', 'cure'],
      tirer: () =>
        patient('irinotecan', {
          cure: 1,
          gilbert: !vaBien(),
          plus: ['perfusion', 'Forte dose prévue'],
        }),
    },
    {
      id: 'nerfs',
      nom: 'Oxaliplatine et nerfs',
      retenir: 'Fourmille encore à la cure suivante : dose baissée. Gêne les gestes : arrêt.',
      etapes: ['organe', 'cure'],
      tirer: () =>
        patient('oxaliplatine', { cure: entre(6, 10), nerfs: auHasard([0, 1, 1, 2, 2]) }),
    },
    {
      id: 'vessie',
      nom: 'Ifosfamide et vessie',
      retenir: 'Ifosfamide, cyclophosphamide : du sang dans les urines, on attend.',
      etapes: ['organe', 'cure'],
      tirer: () => patient(auHasard(['ifosfamide', 'cyclophosphamide']), { sang: !vaBien() }),
    },
    {
      id: 'interaction',
      nom: 'Méthotrexate et ses ennemis',
      retenir: 'Méthotrexate à forte dose : ni cotrimoxazole, ni AINS.',
      etapes: ['organe', 'cure'],
      tirer: () => {
        const avec = vaBien() ? '' : auHasard(['cotrimoxazole', 'ibuprofène', 'kétoprofène']);
        return patient('methotrexate', {
          avec,
          plus: [
            'comprime',
            `Prend ${avec === 'ibuprofène' ? 'de l’' : 'du '}${avec || auHasard(['paracétamol', 'bisoprolol'])}`,
            !!avec,
          ],
        });
      },
    },
    {
      id: 'neutro',
      nom: 'Neutrophiles avant la cure',
      retenir: 'Sous 1 G/L de neutrophiles, on reporte. Au‑dessus de 1,5, on donne.',
      etapes: ['cure'],
      tirer: (franc) =>
        patient(auHasard(SAINS), {
          focus: 'neutro',
          pnn: vaBien()
            ? [dixieme(2, 2.6), dixieme(1.7, 2.1), dixieme(1.6, 1.8)][franc]
            : [dixieme(0.2, 0.5), dixieme(0.4, 0.8), dixieme(0.7, 0.9)][franc],
        }),
    },
    {
      id: 'plaquettes',
      nom: 'Plaquettes avant la cure',
      retenir: 'Plaquettes effondrées : on reporte, le temps que la moelle récupère.',
      etapes: ['cure'],
      tirer: (franc) =>
        patient(auHasard(SAINS), {
          focus: 'plaquettes',
          plaquettes: vaBien()
            ? [entre(150, 190), entre(125, 155), entre(108, 125)][franc]
            : [entre(12, 25), entre(22, 36), entre(32, 44)][franc],
        }),
    },
    {
      id: 'fievre',
      nom: 'Fièvre le jour de la cure',
      retenir: 'Une infection en cours : on la soigne d’abord, la cure attend.',
      etapes: ['cure'],
      tirer: () => {
        const malade = !vaBien();
        return patient(auHasard(SAINS), {
          focus: 'fievre',
          temp: malade ? dixieme(38.5, 39.4) : dixieme(37.1, 37.4),
          plus: [
            'souffle',
            malade ? 'Tousse, crachats verts' : 'Ne tousse plus depuis un mois',
            malade,
          ],
        });
      },
    },
    {
      id: 'fertilite',
      nom: 'Avoir des enfants plus tard',
      retenir: 'Avant un alkylant, sperme, ovocytes ou tissu : on conserve d’abord.',
      etapes: ['cure'],
      tirer: () => {
        const conserve = vaBien();
        return patient(auHasard(['cyclophosphamide', 'ifosfamide']), {
          focus: 'fertilite',
          age: entre(17, 32),
          cure: 1,
          conserve,
          plus: [
            'oeufs',
            conserve ? '{Sperme congelé|Ovocytes congelés}' : 'Fertilité : rien de conservé',
            !conserve,
          ],
        });
      },
    },
  ].map((n) => ({ ...n, id: `feu-${n.id}` }));

  // Où se trouve ce qui décide : l’examen, ou l’un des signes.
  const EXAMEN = 'examen';
  const nomDe = (x) => CURE.MEDICAMENTS[x.med].nom.toLowerCase();
  const ORGANE_DIT = {
    doxorubicine: 'Le cœur : chaque dose d’anthracycline l’abîme un peu.',
    epirubicine: 'Le cœur : chaque dose d’anthracycline l’abîme un peu.',
    cisplatine: 'Le rein et l’oreille : le cisplatine abîme les deux.',
    carboplatine: 'Le rein : c’est lui qui l’élimine, il fixe la dose.',
    bleomycine: 'Le poumon : la bléomycine le fibrose.',
    fluorouracile: 'Le foie : sa DPD détruit le fluorouracile. L’uracilémie la mesure.',
    capecitabine: 'Le foie : la capécitabine devient du fluorouracile, que sa DPD détruit.',
    irinotecan: 'Le foie : son enzyme UGT1A1 élimine l’irinotécan.',
    oxaliplatine: 'Les nerfs : l’oxaliplatine les abîme de cure en cure.',
    cyclophosphamide: 'La vessie : son déchet, l’acroléine, la brûle.',
    ifosfamide: 'La vessie : son déchet, l’acroléine, la brûle.',
    methotrexate: 'Le rein : il l’élimine, et le méthotrexate peut y cristalliser.',
  };
  // Pour chaque raison : où regarder, l’indice après une première erreur, la phrase de fin, la suite si l’on a
  // quand même donné la cure, et la suite quand on a bien fait.
  const RAISONS = {
    fevg: {
      ou: EXAMEN,
      indice: 'Regarde ce que ce cœur éjecte encore.',
      dit: (x) => `FEVG à ${x.fevg} % : sous 50 %, une anthracycline peut l’achever.`,
      mal: ['coeur', 'Un mois après : œdème pulmonaire'],
      bien: ['coeur', 'Cardiologue, traitement sans anthracycline'],
    },
    cumul: {
      ou: EXAMEN,
      indice: 'Son cœur va bien. Compte ce qu’il a déjà reçu dans sa vie.',
      dit: (x) =>
        `${x.recu} mg/m² déjà reçus : ${CURE.MEDICAMENTS[x.med].total} est le maximum d’une vie pour ${article(x)}.`,
      mal: ['coeur', 'Un an après : le cœur lâche'],
      bien: ['coeur', 'Traitement sans anthracycline'],
    },
    rein: {
      ou: EXAMEN,
      indice: 'Regarde ses reins : le cisplatine leur est toxique, même à petite dose.',
      dit: (x) => `Clairance à ${x.clairance} : sous 60 mL/min, le cisplatine est interdit.`,
      mal: ['rein', 'Dix jours après : dialyse'],
      bien: ['perfusion', 'Carboplatine à la place'],
    },
    oreille: {
      ou: EXAMEN,
      indice: 'Regarde son audiogramme : il a déjà perdu les aigus.',
      dit: () =>
        'Les sons aigus sont déjà perdus : le cisplatine emporterait le reste, pour toujours.',
      mal: ['oreille', 'Un mois après : appareillé des deux côtés'],
      bien: ['perfusion', 'Carboplatine à la place'],
    },
    poumon: {
      ou: EXAMEN,
      indice: 'Regarde sa diffusion du CO : ses alvéoles s’épaississent.',
      dit: (x) =>
        `Diffusion du CO à ${x.dlco} % : le poumon se raidit déjà, la bléomycine s’arrête là.`,
      mal: ['souffle', 'Deux mois après : fibrose, sous oxygène'],
      bien: ['souffle', 'La suite sans bléomycine'],
    },
    dpdNulle: {
      ou: EXAMEN,
      indice: 'Au‑dessus de 150, il n’a plus de DPD du tout : même une petite dose est trop.',
      dit: (x) => `Uracilémie à ${x.uracile} : la DPD manque, le fluorouracile serait mortel.`,
      mal: ['alerte', 'Dix jours après : en réanimation'],
      bien: ['perfusion', 'Un autre médicament'],
    },
    dpdInconnue: {
      ou: EXAMEN,
      indice: 'Il manque un chiffre, et c’est le plus important.',
      dit: () =>
        'Pas de résultat, pas de cure : cette mesure est obligatoire avant la première dose.',
      mal: ['alerte', 'Dix jours après : bouche à vif, aplasie'],
      bien: ['oui', 'Trois jours après : 8 ng/mL, la cure part'],
    },
    dpdFaible: {
      ou: EXAMEN,
      indice: 'Entre 16 et 150, sa DPD est lente, pas absente.',
      dit: (x) =>
        `Uracilémie à ${x.uracile}, entre 16 et 150 : la DPD est lente, on baisse la dose.`,
      mal: ['alerte', 'Dix jours après : bouche à vif, aplasie'],
      bien: ['oui', 'Dose baissée, bien supportée'],
    },
    gilbert: {
      ou: EXAMEN,
      indice: 'Son enzyme est lente, pas absente : que devient une dose entière ?',
      dit: () => 'Maladie de Gilbert : l’UGT1A1 l’élimine lentement, la première dose est baissée.',
      mal: ['ventre', 'Six jours après : diarrhée grave'],
      bien: ['oui', 'Dose baissée, bien supportée'],
    },
    reinCarbo: {
      ou: EXAMEN,
      indice: 'Le carboplatine n’abîme guère le rein, mais il sort par là.',
      dit: (x) => `Clairance à ${x.clairance} : la dose se calcule dessus, elle baisse avec elle.`,
      mal: ['plaquettes', 'Deux semaines après : 9 G/L de plaquettes'],
      bien: ['oui', 'Dose calculée sur la clairance'],
    },
    nerfsLegers: {
      ou: EXAMEN,
      indice: 'Ses doigts fourmillent encore trois semaines après, mais sa main lui obéit.',
      dit: () => 'Fourmille encore à la cure suivante, sans gêne : on baisse la dose.',
      mal: ['main', 'Deux cures après : ne tient plus un stylo'],
      bien: ['oui', 'Dose baissée, il continue'],
    },
    nerfsGene: {
      ou: EXAMEN,
      indice: 'Sa main ne lui obéit plus : une dose de plus, même faible, l’aggraverait.',
      dit: () => 'Les nerfs gênent ses gestes : l’oxaliplatine s’arrête, le reste continue.',
      mal: ['main', 'Un an après : ne tient plus un stylo'],
      bien: ['main', 'La suite sans oxaliplatine'],
    },
    vessie: {
      ou: EXAMEN,
      indice: 'Regarde ses urines : la vessie saigne déjà.',
      dit: () => 'Du sang dans les urines : la vessie cicatrise d’abord, la cure attend.',
      mal: ['goutte', 'Le lendemain : urines pleines de caillots'],
      bien: ['oui', 'Dix jours après : urines claires, la cure part'],
    },
    interaction: {
      ou: 'plus',
      indice: 'Le rein est bon, mais lis ce qu’il prend à côté.',
      dit: (x) =>
        x.avec === 'cotrimoxazole'
          ? 'Avec le cotrimoxazole, la moelle s’arrête : on le remplace, puis on donne la cure.'
          : `Un AINS bloque sa sortie par le rein : on arrête ${x.avec === 'ibuprofène' ? 'l’' : 'le '}${x.avec}, puis on donne la cure.`,
      mal: ['neutro', 'Une semaine après : aplasie'],
      bien: ['oui', 'Arrêté, la cure part ensuite'],
    },
    neutro: {
      ou: 'neutro',
      indice: 'Regarde ses neutrophiles : la moelle n’est pas remontée.',
      dit: (x) =>
        `Neutrophiles à ${virgule(x.pnn)} : sous 1 G/L, la cure attend que la moelle remonte.`,
      mal: ['temp', 'Une semaine après : choc septique'],
      bien: ['oui', 'Une semaine après : 2,3 G/L, la cure part'],
    },
    plaquettes: {
      ou: 'plaquettes',
      indice: 'Regarde ses plaquettes : la moelle n’est pas remontée.',
      dit: (x) =>
        `Plaquettes à ${x.plaquettes} : la cure les ferait tomber encore, elle attend une semaine.`,
      mal: ['goutte', 'Une semaine après : saigne sans arrêt'],
      bien: ['oui', 'Une semaine après : 160 G/L, la cure part'],
    },
    fievre: {
      ou: 'temp',
      indice: 'Prends sa température : on ne vide pas la moelle de quelqu’un qui se bat.',
      dit: () => 'Une infection en cours : on la soigne d’abord, la cure attend.',
      mal: ['temp', 'Une semaine après : choc septique'],
      bien: ['oui', 'Une semaine après : guéri, la cure part'],
    },
    fertilite: {
      ou: 'plus',
      indice: 'À cet âge, pense à ce qu’un alkylant détruit pour toujours.',
      dit: () =>
        'Un alkylant peut rendre stérile : quelques jours pour conserver {son sperme|ses ovocytes}, puis la cure.',
      mal: ['oeufs', 'Dix ans après : ne peut pas avoir d’enfant'],
      bien: ['oui', 'Conservé au CECOS, la cure part'],
    },
    ok: {
      indice: 'Rien ici ne s’y oppose. Relis chaque chiffre.',
      dit: (x) =>
        ({
          cumul: `${x.recu} mg/m² reçus, sous les ${CURE.MEDICAMENTS[x.med].total} d’une vie : la cure peut partir.`,
          neutro: `Neutrophiles à ${virgule(x.pnn)}, au‑dessus de 1,5 : la cure peut partir.`,
          plaquettes: `Plaquettes à ${x.plaquettes}, plus de 100 : la cure peut partir.`,
          fievre: 'Ni fièvre, ni infection : la cure peut partir.',
          fertilite: '{Son sperme est conservé|Ses ovocytes sont conservés} : la cure peut partir.',
        })[x.focus] ??
        {
          coeur: `FEVG à ${x.fevg} % : le cœur est bon, la cure peut partir.`,
          reins:
            x.med === 'cisplatine'
              ? `Clairance à ${x.clairance}, plus de 60, et de bonnes oreilles : la cure peut partir.`
              : `Clairance à ${x.clairance} : le rein est bon, la cure peut partir.`,
          poumons: `Diffusion du CO à ${x.dlco} % : le poumon est souple, la cure peut partir.`,
          foie:
            x.med === 'irinotecan'
              ? 'L’UGT1A1 travaille normalement : dose entière.'
              : `Uracilémie à ${x.uracile}, sous 16 : la DPD travaille, dose entière.`,
          nerfs: 'Aucun fourmillement ne reste : la cure peut partir.',
          vessie: 'Les urines sont claires : la cure peut partir, avec de l’eau.',
        }[CURE.MEDICAMENTS[x.med].organes[0]],
      bien: ['perfusion', 'La cure coule'],
    },
  };

  // ---------- 2. La perfusion ----------
  const PERFUSION = [
    {
      id: 'cisplatine',
      nom: 'Autour du cisplatine',
      retenir: 'Cisplatine : de l’eau avant et après, et trois antiémétiques.',
      phrase: 'De l’eau pour le rein, et trois antiémétiques : sétron, aprépitant, corticoïde.',
      etapes: ['protege'],
      tirer: () => ({
        med: 'cisplatine',
        avec: ['eau', 'vomi'],
        signes: [
          ['ruban', auHasard(['Cancer de la gorge', 'Cancer de la vessie', 'Cancer du poumon'])],
          ['rein', `Clairance ${entre(84, 108)} mL/min`],
          ['alerte', 'Sans protection, presque tous vomissent', true],
        ],
      }),
    },
    {
      id: 'ac',
      nom: 'Anthracycline et cyclophosphamide',
      retenir:
        'Anthracycline + cyclophosphamide : très émétisant, trois classes dès le premier jour.',
      phrase: 'Ensemble, ils font vomir autant que le cisplatine : sétron, aprépitant, corticoïde.',
      etapes: ['protege'],
      tirer: () => ({
        med: auHasard(['doxorubicine', 'epirubicine']),
        titre: 'et cyclophosphamide',
        femme: true,
        avec: ['vomi'],
        signes: [
          ['ruban', 'Cancer du sein'],
          ['coeur', `FEVG ${entre(60, 66)} %`],
          ['perfusion', 'Doses habituelles', true],
        ],
      }),
    },
    {
      id: 'vessie',
      nom: 'Une vessie à protéger',
      retenir: 'Ifosfamide, cyclophosphamide à forte dose : eau et mesna, plus les antiémétiques.',
      phrase:
        'L’acroléine brûle la vessie : l’eau la dilue, le mesna la neutralise. Et il fait vomir.',
      etapes: ['protege'],
      tirer: () => {
        const med = auHasard(['ifosfamide', 'ifosfamide', 'cyclophosphamide']);
        return {
          med,
          titre: med === 'cyclophosphamide' ? 'à très forte dose' : '',
          avec: ['eau', 'mesna', 'vomi'],
          signes: [
            ['ruban', med === 'ifosfamide' ? 'Sarcome' : 'Avant une greffe de moelle'],
            ['perfusion', 'Son déchet : l’acroléine', true],
            ['goutte', 'Urines claires ce matin'],
          ],
        };
      },
    },
    {
      id: 'paclitaxel',
      nom: 'Avant le paclitaxel',
      retenir:
        'Paclitaxel : corticoïde et anti‑H1 avant, contre la réaction des premières minutes.',
      phrase: 'Son solvant déclenche une réaction dès les premières minutes : on la prévient.',
      etapes: ['protege'],
      tirer: () => ({
        med: 'paclitaxel',
        avec: ['cortih1'],
        femme: true,
        signes: [
          ['ruban', auHasard(['Cancer du sein', 'Cancer de l’ovaire'])],
          ['perfusion', 'Dissous dans de l’huile de ricin', true],
          ['alerte', 'Premières minutes à surveiller', true],
        ],
      }),
    },
    {
      id: 'methotrexate',
      nom: 'Méthotrexate à forte dose',
      retenir: 'Méthotrexate à forte dose : eau alcaline, puis acide folinique à la 24ᵉ heure.',
      phrase: 'Dès la 24ᵉ heure, l’acide folinique sauve les cellules saines du méthotrexate.',
      etapes: ['protege', 'suite'],
      tirer: () => ({
        med: 'methotrexate',
        avec: ['eau'],
        bon: 'folinique',
        signes: [
          ['ruban', auHasard(['Ostéosarcome', 'Lymphome du cerveau'])],
          ['rein', 'Il cristallise dans l’urine acide', true],
          ['risque', 'Bloque l’acide folique', true],
        ],
      }),
    },
    {
      id: 'vincristine',
      nom: 'La voie de la vincristine',
      attendu: 'veine',
      retenir: 'Vincristine : dans une veine, jamais dans le dos. L’erreur est mortelle.',
      phrase: 'Dans une veine, et nulle part ailleurs : dans le dos, la vincristine tue.',
      etapes: ['voie'],
      tirer: () => ({
        med: 'vincristine',
        bon: 'veine',
        signes: [
          ['ruban', auHasard(['Leucémie aiguë lymphoblastique', 'Lymphome'])],
          ['alerte', 'Une ponction lombaire est prévue aussi', true],
        ],
      }),
    },
    {
      id: 'meninges',
      nom: 'Protéger les méninges',
      attendu: 'dos',
      retenir: 'Méthotrexate et cytarabine passent dans le dos, pour protéger les méninges.',
      phrase: 'Dans le dos : le sang n’amène presque rien aux méninges, où la leucémie se cache.',
      etapes: ['voie'],
      tirer: () => ({
        med: auHasard(['methotrexate', 'cytarabine']),
        titre: 'à petite dose',
        bon: 'dos',
        signes: [
          ['ruban', 'Leucémie aiguë lymphoblastique'],
          ['alerte', 'Protéger les méninges', true],
        ],
      }),
    },
    {
      id: 'instillation',
      nom: 'Petite tumeur de vessie',
      attendu: 'vessie',
      retenir: 'Petite tumeur de vessie retirée : mitomycine C, une fois, dans la vessie.',
      phrase: 'Dans la vessie, une seule fois, juste après l’opération.',
      etapes: ['voie'],
      tirer: () => ({
        med: 'mitomycine',
        bon: 'vessie',
        signes: [
          ['ruban', 'Petite tumeur de vessie, superficielle'],
          ['oui', 'Retirée ce matin par les voies naturelles', true],
        ],
      }),
    },
    {
      id: 'allergie',
      nom: 'Réaction immédiate',
      attendu: 'adrenaline',
      retenir: 'Taxane ou platine, tension qui s’effondre : on arrête, puis adrénaline.',
      phrase: 'Perfusion arrêtée, adrénaline dans la cuisse : c’est une anaphylaxie.',
      etapes: ['geste'],
      tirer: (franc) => {
        const med = franc ? auHasard(['paclitaxel', 'carboplatine', 'oxaliplatine']) : 'paclitaxel';
        return {
          med,
          bon: 'adrenaline',
          rouge: true,
          mal: true,
          signes: [
            ['perfusion', med === 'paclitaxel' ? 'Cinq minutes après le début' : 'Au 8ᵉ passage'],
            ['peau', 'Visage rouge, plaques', true],
            ['souffle', 'Siffle'],
            ['tension', `Tension ${entre(66, 78)}/40`, true],
          ],
        };
      },
    },
    {
      id: 'cholinergique',
      nom: 'Sueurs et larmes',
      attendu: 'atropine',
      retenir: 'Irinotécan, sueurs, larmes et diarrhée dans les 24 heures : atropine.',
      phrase: 'L’irinotécan imite l’acétylcholine : l’atropine la bloque en quelques minutes.',
      etapes: ['geste'],
      tirer: () => ({
        med: 'irinotecan',
        bon: 'atropine',
        sueur: true,
        mal: true,
        signes: [
          ['perfusion', 'Vers la fin de la perfusion'],
          ['goutte', 'Transpire, pleure, salive', true],
          ['ventre', 'Crampes et diarrhée', true],
          ['tension', `Tension ${entre(112, 124)}/72`],
        ],
      }),
    },
    {
      id: 'extravasation',
      nom: 'À côté de la veine',
      attendu: 'dexrazoxane',
      retenir:
        'Anthracycline à côté de la veine : arrêter, aspirer par l’aiguille en place, dexrazoxane avant 6 heures.',
      phrase:
        'On aspire par l’aiguille laissée en place, puis dexrazoxane dans les 6 heures, à l’autre bras.',
      etapes: ['geste'],
      tirer: () => ({
        med: auHasard(['doxorubicine', 'epirubicine']),
        bon: 'dexrazoxane',
        brule: true,
        signes: [
          ['alerte', 'Ça brûle autour de l’aiguille', true],
          ['peau', 'La peau gonfle et rougit', true],
          ['tension', `Tension ${entre(118, 132)}/76`],
        ],
      }),
    },
    {
      id: 'froid',
      nom: 'Gorge serrée au froid',
      attendu: 'rechauffer',
      retenir:
        'Oxaliplatine et froid : gorge serrée sans danger. Réchauffer, perfuser en 6 heures.',
      phrase: 'Ce sont ses nerfs, pas une allergie. La prochaine perfusion durera six heures.',
      etapes: ['geste'],
      tirer: () => ({
        med: 'oxaliplatine',
        bon: 'rechauffer',
        froid: true,
        mal: true,
        signes: [
          ['froid', auHasard(['A bu un verre d’eau glacée', 'A mangé une glace']), true],
          ['bouche', 'Gorge serrée, croit étouffer'],
          ['oxygene', 'SpO₂ 99 %, ne siffle pas', true],
          ['tension', `Tension ${entre(122, 136)}/78`],
        ],
      }),
    },
    {
      id: 'retardes',
      nom: 'Vomissements des jours suivants',
      attendu: 'aprepitant',
      retenir:
        'Cisplatine : l’aprépitant continue les jours suivants, contre les vomissements retardés.',
      phrase: 'Après 24 heures, c’est la substance P qui fait vomir, et l’aprépitant la bloque.',
      etapes: ['suite'],
      tirer: () => ({
        med: 'cisplatine',
        bon: 'aprepitant',
        signes: [
          ['oui', 'Première nuit sans vomir'],
          ['alerte', 'Vomissait dès le 2ᵉ jour la fois d’avant', true],
          ['risque', 'Risque de neutropénie fébrile : 8 %'],
        ],
      }),
    },
    {
      id: 'gcsf',
      nom: 'Une cure très aplasiante',
      attendu: 'gcsf',
      retenir: 'Risque de neutropénie fébrile à 20 % ou plus : G‑CSF dès la première cure.',
      phrase: 'À partir de 20 % de risque, le G‑CSF se donne d’emblée, au moins 24 heures après.',
      etapes: ['suite'],
      tirer: (franc) => ({
        med: 'docetaxel',
        titre: 'et doxorubicine, cyclophosphamide',
        femme: true,
        bon: 'gcsf',
        signes: [
          ['ruban', 'Cancer du sein, 1ʳᵉ cure'],
          [
            'risque',
            `Risque de neutropénie fébrile : ${franc ? entre(21, 24) : entre(28, 35)} %`,
            true,
          ],
          ['oui', 'Ne vomit pas'],
        ],
      }),
    },
    {
      id: 'burkitt',
      nom: 'Un lymphome qui va fondre',
      attendu: 'rasburicase',
      retenir:
        'Grosse masse très sensible : eau et rasburicase, avant et pendant les premiers jours.',
      phrase: 'Des milliards de cellules vont éclater : la rasburicase détruit leur acide urique.',
      etapes: ['suite'],
      tirer: () => ({
        med: 'cyclophosphamide',
        bon: 'rasburicase',
        burkitt: true,
        signes: [
          ['ruban', 'Lymphome de Burkitt, énorme masse', true],
          ['sang', 'LDH six fois la normale', true],
          ['rein', 'Acide urique déjà haut', true],
        ],
      }),
    },
  ].map((n) => ({ ...n, id: `perf-${n.id}` }));

  // ---------- 3. Les 21 jours ----------
  const appel = (o) => ({ creux: 0.2, ...o });
  const PLUS_BAS = [
    ['age', 'Va bien'],
    ['perfusion', 'Cure au jour 1'],
  ];
  const TROIS_SEMAINES = [
    {
      id: 'nadir',
      nom: 'Le jour le plus bas',
      retenir: 'Neutrophiles au plus bas entre le 7ᵉ et le 14ᵉ jour.',
      etapes: ['jour'],
      tirer: () => appel({ jour: 1, bien: true, signes: PLUS_BAS }),
    },
    {
      id: 'choc',
      nom: 'Fièvre et tension basse',
      retenir:
        'Neutropénie fébrile avec un signe de gravité : antibiotiques dans la veine dans l’heure.',
      etapes: ['appel'],
      tirer: () => {
        const jour = entre(8, 12);
        return appel({
          jour,
          temp: dixieme(38.4, 39.6),
          grave: true,
          signes: [
            ['temp', null, true],
            [
              'alerte',
              auHasard(['Grands frissons, {confus|confuse}', 'Frissons, tient à peine debout']),
              true,
            ],
            ['tension', `Tension ${entre(78, 88)}/45`, true],
          ],
        });
      },
    },
    {
      id: 'longue',
      nom: 'Fièvre d’une longue aplasie',
      retenir: 'Aplasie prévue de plus de 7 jours, comme en leucémie : toujours à l’hôpital.',
      etapes: ['appel'],
      tirer: () =>
        appel({
          jour: entre(9, 13),
          temp: dixieme(38.4, 39),
          longue: true,
          creux: 0.05,
          signes: [
            ['ruban', 'Leucémie aiguë', true],
            ['temp', null, true],
            ['neutro', 'Aplasie prévue : encore dix jours', true],
            ['tension', `Tension ${entre(118, 128)}/74`],
          ],
        }),
    },
    {
      id: 'inconnu',
      nom: 'Fièvre, sans prise de sang',
      retenir: 'Fièvre entre J7 et J14 : une neutropénie jusqu’à preuve du contraire.',
      etapes: ['appel'],
      tirer: () =>
        appel({
          jour: entre(8, 13),
          temp: dixieme(38.4, 38.9),
          signes: [
            ['temp', null, true],
            ['sang', 'Pas de prise de sang depuis la cure', true],
            ['age', 'Se sent plutôt bien'],
          ],
        }),
    },
    {
      id: 'mascc',
      nom: 'Vu aux urgences, bien entouré',
      retenir:
        'MASCC à 21 ou plus, aplasie courte, entouré : antibiotiques par la bouche à la maison.',
      etapes: ['appel'],
      tirer: (franc) => {
        const bas = Math.random() < 0.62,
          mascc = bas
            ? [entre(24, 26), entre(22, 25), entre(21, 22)][franc]
            : [entre(10, 14), entre(14, 18), entre(18, 20)][franc];
        return appel({
          jour: entre(8, 12),
          temp: dixieme(38.4, 38.8),
          pnn: dixieme(0.2, 0.4),
          mascc,
          signes: [
            ['temp', null],
            ['neutro', null],
            ['risque', `Score MASCC : ${mascc}`, true],
            [
              'maison',
              bas ? 'Boit, mange, sa fille est là' : 'Vit {seul|seule}, à une heure de route',
              true,
            ],
          ],
        });
      },
    },
    {
      id: 'silence',
      nom: 'Neutrophiles bas, sans fièvre',
      retenir:
        'Neutropénie sans fièvre : ni antibiotique, ni hôpital. On surveille la température.',
      etapes: ['appel'],
      tirer: () =>
        appel({
          jour: entre(9, 12),
          temp: dixieme(36.6, 37.2),
          pnn: dixieme(0.3, 0.6),
          bien: true,
          signes: [
            ['neutro', null],
            ['temp', null, true],
            ['oui', 'Se sent bien', true],
          ],
        }),
    },
    {
      id: 'decaler',
      nom: 'La veille de la cure suivante',
      retenir: 'Veille de cure, neutrophiles sous 1 G/L ou plaquettes effondrées : on décale.',
      etapes: ['appel'],
      tirer: (franc) => {
        const parPlaquettes = Math.random() < 0.4;
        return appel({
          jour: 21,
          temp: 36.8,
          lente: true,
          pnn: parPlaquettes ? dixieme(2, 2.8) : [0.4, dixieme(0.5, 0.8), 0.9][franc],
          plaquettes: parPlaquettes ? entre(22, 44) : entre(17, 24) * 10,
          signes: [
            ['neutro', null, !parPlaquettes],
            ['plaquettes', null, parPlaquettes],
            ['temp', null],
          ],
        });
      },
    },
    {
      id: 'prete',
      nom: 'Bilan bon, la veille',
      retenir: 'Neutrophiles au‑dessus de 1,5 et plaquettes remontées : la cure part à l’heure.',
      etapes: ['appel'],
      tirer: (franc) =>
        appel({
          jour: 21,
          temp: 36.9,
          bien: true,
          pnn: [dixieme(2.4, 4), dixieme(1.9, 2.4), dixieme(1.6, 1.8)][franc],
          plaquettes: [entre(18, 26) * 10, entre(140, 180), entre(112, 130)][franc],
          signes: [
            ['neutro', null, true],
            ['plaquettes', null, true],
            ['temp', null],
          ],
        }),
    },
    {
      id: 'saigne',
      nom: 'Plaquettes effondrées',
      retenir: 'Plaquettes sous 10 G/L, ou qui saigne : transfusion de plaquettes à l’hôpital.',
      etapes: ['appel'],
      tirer: () =>
        appel({
          jour: entre(10, 14),
          temp: 36.9,
          saigne: true,
          mal: true,
          plaquettes: entre(4, 9),
          signes: [
            ['plaquettes', null, true],
            ['peau', 'Points rouges aux jambes', true],
            ['bouche', 'Gencives qui saignent', true],
          ],
        }),
    },
    {
      id: 'diarrhee',
      nom: 'Diarrhée sous irinotécan',
      retenir: 'Irinotécan : diarrhée qui dure ou qui déshydrate, c’est l’hôpital.',
      etapes: ['appel'],
      tirer: () =>
        appel({
          jour: entre(5, 9),
          temp: 37.4,
          mal: true,
          selles: entre(9, 14),
          signes: [
            ['perfusion', 'Irinotécan'],
            ['ventre', null, true],
            ['alerte', 'Lopéramide sans effet, vertiges', true],
          ],
        }),
    },
    {
      id: 'lyse',
      nom: 'Syndrome de lyse tumorale',
      retenir: 'Lyse : potassium, phosphate et acide urique montent, le calcium baisse.',
      etapes: ['lyse', 'appel'],
      tirer: () =>
        appel({
          jour: entre(2, 3),
          lyse: true,
          mal: true,
          signes: [
            ['ruban', 'Lymphome de Burkitt, 1ʳᵉ cure', true],
            ['coeur', 'Palpitations', true],
            ['bouche', 'Crampes, lèvres qui fourmillent', true],
            ['goutte', 'N’urine presque plus', true],
          ],
        }),
    },
    {
      id: 'cheveux',
      nom: 'Les cheveux tombent',
      retenir: 'Les cheveux tombent deux à trois semaines après, et repoussent après la fin.',
      etapes: ['appel'],
      tirer: () =>
        appel({
          jour: entre(15, 19),
          temp: 36.8,
          cheveux: true,
          signes: [
            ['cheveux', 'Ses cheveux tombent par poignées', true],
            ['temp', null, true],
            ['oui', 'Mange et dort bien'],
          ],
        }),
    },
  ].map((n) => ({
    ...n,
    id: `jour-${n.id}`,
    // Les chiffres du patient, dans ses signes.
    tirer: (franc) => {
      const x = n.tirer(franc);
      const mots = {
        temp: `${virgule(x.temp)} °C`,
        neutro: `Neutrophiles ${virgule(x.pnn)} G/L`,
        plaquettes: `Plaquettes ${x.plaquettes} G/L`,
        ventre: `${x.selles} selles par jour, depuis deux jours`,
      };
      x.signes = x.signes.map(([d, t, oui]) => [d, t ?? mots[d], oui]);
      return x;
    },
  }));

  const APPELS = {
    lyse: {
      indice: 'Son cœur s’emballe et ses reins s’arrêtent.',
      dit: 'La lyse peut arrêter son cœur dans l’heure : eau, rasburicase, ECG, dialyse au besoin.',
    },
    saigne: {
      indice: 'Regarde ses plaquettes : {il|elle} saigne sans rien toucher.',
      dit: 'Sous 10 G/L ou quand ça saigne, on transfuse des plaquettes sans attendre.',
    },
    diarrhee: {
      indice: 'Des vertiges : {il|elle} se vide, et sa moelle va baisser aussi.',
      dit: 'Diarrhée grave de l’irinotécan : perfusion, et la neutropénie arrive en même temps.',
    },
    choc: {
      indice: 'Regarde sa tension : ses neutrophiles sont au plus bas.',
      dit: 'Neutropénie fébrile et tension basse : antibiotiques dans la veine dans l’heure.',
    },
    longue: {
      indice: 'Son aplasie va durer encore longtemps.',
      dit: 'Une aplasie de plus de 7 jours se soigne à l’hôpital, même quand tout semble aller.',
    },
    inconnu: {
      indice: 'Regarde le jour : où en sont ses neutrophiles ?',
      dit: 'Fièvre à ce moment : neutropénie jusqu’à preuve du contraire, antibiotiques dans l’heure.',
    },
    basRisque: {
      indice:
        '{Examiné|Examinée}, {bien entouré|bien entourée}, bon score : {il|elle} n’a pas besoin d’un lit.',
      dit: 'Bas risque : amoxicilline‑acide clavulanique et ciprofloxacine à la maison.',
    },
    hautRisque: {
      indice: 'Lis son score, et qui veille sur {lui|elle}.',
      dit: 'MASCC sous 21 : haut risque, antibiotiques dans la veine à l’hôpital.',
    },
    neutro: {
      indice: 'La cure est demain : ses neutrophiles sont‑ils remontés ?',
      dit: 'Sous 1 G/L la veille : on décale d’une semaine et on recompte.',
    },
    plaquettes: {
      indice: 'La cure est demain : ses plaquettes sont‑elles remontées ?',
      dit: 'Plaquettes trop basses la veille : on décale d’une semaine et on recompte.',
    },
    prete: {
      indice: 'Rien ne s’y oppose : sa moelle est remontée.',
      dit: 'La moelle a récupéré : la cure part demain, comme prévu.',
    },
    silence: {
      indice: 'Pas de fièvre : c’est le creux attendu.',
      dit: 'C’est le creux attendu : on surveille la température, tout remonte seul.',
    },
    cheveux: {
      indice: 'Pas de fièvre, rien de grave : c’est le bon moment pour cela.',
      dit: 'Ils tombent deux à trois semaines après la cure, et repousseront à la fin.',
    },
  };

  // ---------- 4. Des minutes aux années ----------
  const delai = (id, nom, med, signe, retenir, phrase, indice, plus = {}) => ({
    id,
    nom,
    retenir,
    phrase,
    indice,
    etapes: ['delai'],
    tirer: () => ({
      quoi: id,
      med: Array.isArray(med) ? auHasard(med) : med,
      signe,
      signes: [],
      ...plus,
    }),
  });
  const DELAIS = [
    delai(
      'allergie',
      'Réaction au paclitaxel',
      'paclitaxel',
      'Rougeur, sifflements, tension qui chute',
      'Réaction au paclitaxel : dès les premières minutes.',
      'Dès les premières minutes : on reste à côté du patient au début de la perfusion.',
      'C’est le solvant, dès qu’il touche le sang.',
    ),
    delai(
      'cholinergique',
      'Sueurs de l’irinotécan',
      'irinotecan',
      'Sueurs, larmes, crampes',
      'Irinotécan, effet cholinergique : pendant la perfusion ou dans les 24 heures.',
      'Pendant la perfusion ou dans les 24 heures : c’est l’acétylcholine, pas l’intestin.',
      'Il imite l’acétylcholine tant qu’il est dans le sang.',
    ),
    delai(
      'gorge',
      'Gorge serrée par l’oxaliplatine',
      'oxaliplatine',
      'Gorge serrée en buvant frais',
      'Oxaliplatine : gorge serrée au froid pendant la perfusion ou dans les heures qui suivent.',
      'Pendant la perfusion ou dans les heures qui suivent : aucune boisson fraîche ce jour‑là.',
      'Les nerfs sont excités tant que la perfusion est fraîche.',
    ),
    delai(
      'vomitTot',
      'Premiers vomissements du cisplatine',
      'cisplatine',
      'Les tout premiers vomissements',
      'Vomissements aigus : dans les 24 premières heures.',
      'Dans les 24 premières heures : c’est la sérotonine, et les sétrons la bloquent.',
      'L’intestin libère sa sérotonine le jour même.',
    ),
    delai(
      'vomitTard',
      'Vomissements qui reviennent',
      'cisplatine',
      'Calme hier soir, il vomit de nouveau',
      'Vomissements retardés : après 24 heures, pendant quelques jours.',
      'Après 24 heures et pendant quelques jours : c’est la substance P, d’où l’aprépitant.',
      'Une nuit est passée, et la substance P prend le relais.',
    ),
    delai(
      'lyse',
      'Lyse tumorale',
      'cyclophosphamide',
      'Potassium qui monte, calcium qui chute',
      'Lyse tumorale : dès les premières heures et dans les tout premiers jours.',
      'Dès les premières heures et pendant quelques jours : les cellules éclatent toutes ensemble.',
      'Un lymphome de Burkitt fond dès que la cure commence.',
      { titre: 'pour un lymphome de Burkitt' },
    ),
    delai(
      'rein',
      'Rein du cisplatine',
      'cisplatine',
      'Créatinine qui monte',
      'Rein du cisplatine : la créatinine monte dans les jours qui suivent.',
      'En quelques jours : on la contrôle avant chaque cure.',
      'Le tubule meurt vite, la créatinine suit.',
    ),
    delai(
      'mucite',
      'Bouche à vif',
      ['fluorouracile', 'doxorubicine'],
      'Bouche à vif, aphtes',
      'Mucite : une à deux semaines après, en même temps que les neutrophiles bas.',
      'Une à deux semaines : le temps que la muqueuse s’use sans se renouveler.',
      'La muqueuse se renouvelle en une semaine environ.',
    ),
    delai(
      'neutro',
      'Chute des neutrophiles',
      ['docetaxel', 'doxorubicine', 'cyclophosphamide'],
      'Neutrophiles au plus bas',
      'Neutrophiles au plus bas du 7ᵉ au 14ᵉ jour.',
      'Du 7ᵉ au 14ᵉ jour : ceux du sang meurent, et la moelle n’en fabrique plus.',
      'Il reste des réserves dans la moelle pour quelques jours.',
    ),
    delai(
      'diarrhee',
      'Diarrhée tardive de l’irinotécan',
      'irinotecan',
      'Diarrhée liquide, qui ne cède pas',
      'Diarrhée tardive de l’irinotécan : plus de 24 heures après, vers le cinquième jour.',
      'Vers le cinquième jour : son déchet abîme l’intestin. Lopéramide dès la première selle.',
      'Le foie le rejette dans la bile, et l’intestin met un moment à souffrir.',
    ),
    delai(
      'cheveux',
      'Chute des cheveux',
      ['doxorubicine', 'paclitaxel', 'docetaxel'],
      'Cheveux qui tombent par poignées',
      'Les cheveux tombent deux à trois semaines après la première cure.',
      'Deux à trois semaines après la première cure, et ils repoussent après la dernière.',
      'La racine est touchée d’abord, le cheveu tombe après.',
    ),
    delai(
      'mains',
      'Syndrome mains‑pieds',
      'capecitabine',
      'Paumes et plantes rouges, qui pèlent',
      'Syndrome mains‑pieds de la capécitabine : après quelques semaines de comprimés.',
      'Après quelques semaines de comprimés : on arrête, puis on reprend à dose plus faible.',
      'Il faut plusieurs semaines de comprimés pour user la peau.',
    ),
    delai(
      'nerfs',
      'Neuropathie de l’oxaliplatine',
      'oxaliplatine',
      'Fourmillements qui ne partent plus',
      'Neuropathie de l’oxaliplatine : après des mois de cures, selon la dose totale.',
      'Après des mois de cures : elle dépend de la dose totale reçue.',
      'Au début, tout s’efface entre deux cures. Puis cela s’additionne.',
    ),
    delai(
      'poumon',
      'Fibrose de la bléomycine',
      'bleomycine',
      'Essoufflé, crépitants aux deux bases',
      'Bléomycine : fibrose du poumon en quelques mois.',
      'En quelques mois, pendant ou après les cures : la fibrose, elle, reste.',
      'Une cicatrice met du temps à raidir un poumon.',
    ),
    delai(
      'coeur',
      'Cœur des anthracyclines',
      ['doxorubicine', 'epirubicine'],
      'Insuffisance cardiaque',
      'Cœur des anthracyclines : des mois ou des années après, surveillance à vie.',
      'Des mois, parfois des années après la fin : le cœur se surveille toute la vie.',
      'Les cellules du cœur perdues ne se remplacent pas, et les autres s’épuisent.',
    ),
    delai(
      'leucemie',
      'Leucémie secondaire',
      ['doxorubicine', 'cyclophosphamide'],
      'Guéri de son cancer, il a une leucémie',
      'Leucémie secondaire : des années après, un à trois ans avec les anthracyclines.',
      'Des années après : la chimiothérapie avait blessé l’ADN d’une cellule de la moelle.',
      'Une cellule blessée doit encore se multiplier longtemps.',
    ),
  ].map((n) => ({ ...n, id: `delai-${n.id}` }));

  // ---------- Ce qu’on demande à chaque étape ----------
  // genre : la scène. touche : ce qu’on touche (organe, jour, temps) ; sinon « choix », des boutons.
  // justes(x) : les bonnes réponses ; « tous » : il faut toutes les trouver. doux : vrai, mais pas ce qu’on cherche.
  const cause = (x) => RAISONS[CURE.decider(x)[1]];
  const PLURIEL = { oreilles: 1, poumons: 1, reins: 1, nerfs: 1 };
  const LE = {
    oreilles: 'Les oreilles',
    poumons: 'Les poumons',
    coeur: 'Le cœur',
    foie: 'Le foie',
    reins: 'Les reins',
    vessie: 'La vessie',
    nerfs: 'Les nerfs',
  };
  const TEMPS_DITS = CURE.TEMPS;
  const plusTard = (x, v) =>
    TEMPS_DITS.indexOf(v) < TEMPS_DITS.indexOf(CURE.DELAIS[x.quoi].justes[0]);
  globalThis.ETAPES_CURE = {
    organe: {
      genre: 'feu',
      question: 'Quel organe regardes‑tu avant ?',
      touche: 'organe',
      valeurs: CURE.ORGANES,
      justes: (x) => CURE.MEDICAMENTS[x.med].organes,
      doux: (x, v) =>
        CURE.MEDICAMENTS[x.med].aussi.includes(v)
          ? `${LE[v]}, on y pense aussi. Mais lequel décide de cette cure ?`
          : '',
      raison: (x, v) =>
        `${LE[v]} ne ${PLURIEL[v] ? 'décident' : 'décide'} pas ici : ce n’est pas là que ${article(x)} frappe.`,
      bilan: (x) => ORGANE_DIT[x.med],
    },
    cure: {
      genre: 'feu',
      question: 'Que fais‑tu de cette cure ?',
      choix: {
        donner: 'Donner',
        baisser: 'Baisser la dose',
        reporter: 'Reporter',
        changer: 'Changer de médicament',
      },
      justes: (x) => [CURE.decider(x)[0]],
      ou: (x) => cause(x).ou,
      raison: (x) => cause(x).indice,
      bilan: (x) => cause(x).dit(x),
      suites: (x, choix, juste) =>
        juste || choix !== 'donner' ? cause(x).bien : (cause(x).mal ?? cause(x).bien),
    },
    protege: {
      genre: 'perfusion',
      question: 'Que prépares‑tu avec ?',
      choix: {
        eau: 'Eau en grande quantité',
        vomi: 'Antiémétiques',
        mesna: 'Mesna',
        cortih1: 'Corticoïde et anti‑H1',
      },
      tous: true,
      justes: (x) => x.avec,
      doux: (x, v) =>
        v === 'vomi'
          ? 'Contre les nausées, oui, au besoin. Mais ce n’est pas le danger ici.'
          : v === 'eau' && !x.avec.includes('eau') && x.titre === 'et cyclophosphamide'
            ? 'Bien boire suffit à ces doses. Qu’est‑ce qui les attend dès ce soir ?'
            : '',
      raison: (x, v) =>
        ({
          eau: 'L’eau rince le rein et la vessie. Lui ne les menace pas.',
          mesna: 'Le mesna neutralise l’acroléine, et ce médicament n’en fabrique pas assez.',
          cortih1: x.avec.includes('vomi')
            ? 'Le corticoïde est déjà dans les antiémétiques. L’anti‑H1 n’a rien à prévenir ici.'
            : 'Ce couple prévient une réaction immédiate. Le danger est ailleurs.',
        })[v],
      bilan: (x) =>
        x.med === 'methotrexate'
          ? 'De l’eau alcaline : sans elle, le méthotrexate cristallise dans le rein.'
          : '',
    },
    voie: {
      genre: 'perfusion',
      question: 'Par où passe‑t‑il ?',
      choix: {
        veine: 'Dans une veine',
        dos: 'Dans le dos',
        vessie: 'Dans la vessie',
      },
      justes: (x) => [x.bon],
      raison: (x, v) =>
        ({
          veine:
            x.bon === 'dos'
              ? 'Par le sang, presque rien n’arrive aux méninges.'
              : 'La tumeur est superficielle : le sang n’y amène presque rien.',
          dos:
            x.bon === 'veine'
              ? 'Mortel : elle détruirait la moelle épinière.'
              : 'Le cerveau et la moelle ne sont pas en cause.',
          vessie: 'La vessie n’est pas en cause.',
        })[v],
    },
    geste: {
      genre: 'perfusion',
      question: 'Perfusion arrêtée. Et maintenant ?',
      choix: {
        adrenaline: 'Adrénaline',
        atropine: 'Atropine',
        dexrazoxane: 'Dexrazoxane',
        rechauffer: 'Réchauffer et rassurer',
      },
      justes: (x) => [x.bon],
      raison: (x) =>
        ({
          adrenaline: 'Sa tension s’effondre : une seule chose la remonte.',
          atropine: 'Tout coule à la fois, et sa tension est bonne : pense à l’acétylcholine.',
          dexrazoxane: 'Le danger est sous la peau : elle va mourir en quelques jours.',
          rechauffer: 'Sa tension et son oxygène sont bons : ce n’est pas une allergie.',
        })[x.bon],
    },
    suite: {
      genre: 'perfusion',
      question: 'Qu’ajoutes‑tu les jours suivants ?',
      choix: {
        folinique: 'Acide folinique',
        gcsf: 'G‑CSF',
        aprepitant: 'Aprépitant',
        rasburicase: 'Rasburicase',
      },
      justes: (x) => [x.bon],
      doux: (x, v) =>
        v === 'aprepitant' && ['folinique', 'rasburicase'].includes(x.bon)
          ? 'Contre les nausées, oui. Mais un autre danger peut le tuer.'
          : v === 'gcsf' && x.bon === 'rasburicase'
            ? 'Plus tard, oui. Mais que se passe‑t‑il dès les premières heures ?'
            : '',
      raison: (x) =>
        ({
          folinique: 'Les cellules saines manquent d’acide folique, elles aussi.',
          gcsf: 'Lis son risque : quelle cellule va manquer ?',
          aprepitant: 'Lis ce qui lui est arrivé la dernière fois.',
          rasburicase: 'Une énorme masse va fondre d’un coup : que vont lâcher ses cellules ?',
        })[x.bon],
    },
    jour: {
      genre: 'roue',
      question: 'Neutrophiles : quel jour au plus bas ?',
      touche: 'jour',
      valeurs: CURE.JOURS,
      justes: () => CURE.NADIR.justes,
      doux: (x, v) =>
        CURE.NADIR.proches.includes(v)
          ? v < 7
            ? 'Presque : ils descendent encore.'
            : 'Presque : ils remontent déjà.'
          : '',
      raison: (x, v) =>
        v < 7
          ? 'Trop tôt : la moelle a encore des réserves pour quelques jours.'
          : 'Trop tard : à ce moment, la moelle s’est remise au travail.',
      bilan: () =>
        'Au plus bas entre le 7ᵉ et le 14ᵉ jour. Une fièvre à ce moment est une urgence.',
    },
    lyse: {
      genre: 'roue',
      question: 'Cellules éclatées : lequel baisse ?',
      choix: {
        potassium: 'Potassium',
        phosphate: 'Phosphate',
        urate: 'Acide urique',
        calcium: 'Calcium',
      },
      justes: () => ['calcium'],
      raison: (x, v) =>
        ({
          potassium: 'Les cellules en sont pleines : il se déverse dans le sang.',
          phosphate: 'Les cellules en sont pleines : il se déverse dans le sang.',
          urate: 'Il vient de leur ADN détruit : il monte.',
        })[v],
      bilan: () => 'Le phosphate libéré piège le calcium : d’où les crampes et les fourmillements.',
    },
    appel: {
      genre: 'roue',
      question: 'Au téléphone : que décides‑tu ?',
      choix: {
        rassurer: 'Rassurer',
        decaler: 'Décaler la cure',
        maison: 'Antibiotiques à la maison',
        hopital: 'Hôpital maintenant',
      },
      justes: (x) => [CURE.repondre(x)[0]],
      raison: (x) => APPELS[CURE.repondre(x)[1]].indice,
      bilan: (x) => APPELS[CURE.repondre(x)[1]].dit,
    },
    delai: {
      genre: 'temps',
      question: 'Combien de temps après la perfusion ?',
      touche: 'temps',
      valeurs: CURE.TEMPS,
      justes: (x) => CURE.DELAIS[x.quoi].justes,
      doux: (x, v) =>
        CURE.DELAIS[x.quoi].proches.includes(v)
          ? `Cela arrive. Mais le plus souvent, c’est un peu plus ${plusTard(x, v) ? 'tard' : 'tôt'}.`
          : '',
      raison: (x, v, n) => `${plusTard(x, v) ? 'Trop tôt' : 'Trop tard'}. ${n.indice}`,
    },
  };
  function article(x) {
    const n = nomDe(x);
    return /^[aeéiou]/.test(n)
      ? `l’${n}`
      : `${/(ine|ide)$/.test(n) && !/^(cisp|carbop)/.test(n) ? 'la' : 'le'} ${n}`;
  }

  globalThis.NIVEAUX_CURE = [
    {
      id: 'feu',
      nom: 'Feu vert',
      depart: 'Regarde l’organe que le médicament menace, puis décide de la cure.',
      morceau: 0,
      notions: FEU,
      taille: 14,
    },
    {
      id: 'perfusion',
      nom: 'La perfusion',
      depart: 'Prépare ce qui protège, choisis la voie, et réagis si ça tourne mal.',
      morceau: 1,
      notions: PERFUSION,
      taille: 14,
    },
    {
      id: 'jours',
      nom: 'Les 21 jours',
      depart: 'Il est rentré chez lui, et il appelle. Regarde le jour avant de répondre.',
      morceau: 2,
      notions: TROIS_SEMAINES,
      taille: 14,
    },
    {
      id: 'delais',
      nom: 'Des minutes aux années',
      depart: 'Chaque danger vient à son heure. Place‑le sur la ligne du temps.',
      morceau: 3,
      notions: DELAIS,
      taille: 14,
    },
  ];
  NIVEAUX_CURE.forEach((n, i) => {
    if (i) n.rappels = NIVEAUX_CURE[i - 1].notions;
  });
}

// ---------- Les morceaux ----------
// Une mesure fait 21 pas, sept fois trois, comme les 21 jours d’une cure : la basse s’efface avec les neutrophiles
// au milieu du tour et revient à la fin (la-cure.js). « . » : silence ; « - » : la note tient ; sinon un degré.
const MORCEAUX_CURE = [
  // Le feu vert : on avance, on s’arrête, on regarde.
  {
    id: 'cure-feu',
    bpm: 104,
    key: 43,
    scale: [0, 2, 4, 5, 7, 9, 10],
    kick: 'x.. ... x.. ... x.. x.. ...',
    snare: '... x.. ... x.. ... ... x..',
    hat: 'x.x x.x x.x x.x x.x x.x xxx',
    bass: { synth: 'saw', pattern: '0-- 0.4 0-- 6.. 0-- 4-- 6-7' },
    nappe: 'pluck',
    lead: 'triangle',
    bright: 5200,
    accords: [0, 3, 6, 4],
    melodies: [
      '4-- 7.. 9-7 ... 6-- 4.. ...',
      '2-- 4.. 6-4 ... 7-- 9.. b--',
      '9-- 7.. 6-- ... 4.2 4.. ---',
    ],
  },
  // La perfusion : une goutte tombe à chaque temps.
  {
    id: 'cure-goutte',
    bpm: 88,
    key: 40,
    scale: [0, 2, 3, 5, 7, 9, 10],
    kick: 'x.. ... ... x.. ... ... ...',
    snare: '... ... x.. ... ... x.. ...',
    hat: 'x.. x.. x.. x.. x.. x.. x..',
    bass: { synth: 'sub', pattern: '0-- --- 4-- 3-- --- 6-- ---' },
    nappe: 'bell',
    lead: 'piano',
    bright: 4600,
    accords: [0, 5, 3, 6],
    melodies: [
      '7-- --. 4-- 2-- --. 4.. ...',
      '9-- --. 7-- 6-- --. 4-- ...',
      '2-- 4-- 6-- 7-- --- --. ...',
    ],
  },
  // Les 21 jours : tout descend, le silence au milieu, puis tout remonte.
  {
    id: 'cure-roue',
    bpm: 96,
    key: 45,
    scale: [0, 2, 3, 5, 7, 8, 10],
    kick: 'x.. x.. ... ... ... x.. x..',
    snare: '... x.. ... ... ... x.. x.x',
    hat: 'xxx x.x x.. ... x.. x.x xxx',
    bass: { synth: 'reese', pattern: '7-- 5-- 3-- 0-- 2-- 4-- 5-6' },
    nappe: 'pluck',
    lead: 'square',
    bright: 4900,
    accords: [0, 5, 2, 6],
    melodies: [
      '9.7 6.. 4-- 2-- 3.4 6.. 7--',
      '7.6 4.. 2-- 0-- 2.3 4.. 6--',
      'b-- 9-- 7-- 4-- 6-- 7-- 9--',
    ],
  },
  // Des minutes aux années : un pas de plus en plus large.
  {
    id: 'cure-horizon',
    bpm: 80,
    key: 41,
    scale: [0, 2, 4, 6, 7, 9, 11],
    kick: 'x.x .x. ..x ... x.. ... ...',
    snare: '... ... ... x.. ... ... x..',
    hat: 'xxx xx. x.x ..x ... x.. ...',
    bass: { synth: 'triangle', pattern: '0-- 0-- 4-- --- 1-- --- ---' },
    nappe: 'bell',
    lead: 'pluck',
    bright: 5000,
    accords: [0, 1, 5, 4],
    melodies: [
      '0.2 4.6 7-- ... 9-- --- ...',
      '2.4 6.7 9-- ... b-- --- ...',
      '9.7 6.4 2-- ... 4-- --- ...',
    ],
  },
];
