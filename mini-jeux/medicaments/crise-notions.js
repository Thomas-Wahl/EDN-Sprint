'use strict';

// Les quatre niveaux de « La crise » : les patients et ce qu’il faut retenir.
// Le nombre après « franc » : 0, un patient typique ; 2, un patient qui en dit moins ou proche d’un seuil.
// La bonne réponse est calculée par crise.js ; « attendu » ne sert qu’aux contrôles.
// signes : [petit dessin, texte, décisif ?] ; « decisif » s’allume tant que l’aide est là.
// Sources et oublis volontaires : contenu-crise-souffle.md.
{
  const auHasard = (l) => l[Math.floor(Math.random() * l.length)];
  const entre = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
  const tension = (tas) => `Tension ${tas}/${Math.round(tas * 0.55)}`;
  const ans = (n) => `${n} an${n > 1 ? 's' : ''}`;
  const agePour = (poids) => (poids < 11 ? 1 : Math.max(2, Math.round((poids - 8) / 2)));
  const CAUSES = [
    'Cacahuète, il y a 10 minutes',
    'Piqûre de guêpe, il y a 5 minutes',
    'Amoxicilline, il y a 15 minutes',
  ];

  // ---------- 1. L’adrénaline ----------
  const choc = (poids, franc) => {
    const tas = franc ? entre(74, 86) : entre(62, 76);
    return {
      poids,
      tas,
      pouls: entre(128, 156),
      plaques: true,
      mal: true,
      signes: [
        ['poids', `${poids} kg${poids < 45 ? `, ${ans(agePour(poids))}` : ''}`, true],
        ['cause', auHasard(CAUSES)],
        ['tension', tension(tas)],
        ['peau', 'Plaques, lèvres gonflées'],
      ],
    };
  };
  const ADRENALINE = [
    {
      id: 'enfant',
      nom: 'La dose d’un enfant',
      retenir: 'Dans la cuisse, 0,01 mg par kilo. À refaire après 5 à 10 minutes si besoin.',
      etapes: ['dose', 'lieu'],
      tirer: (franc) => ({
        enfant: true,
        ...choc(
          auHasard(
            [
              [10, 20, 30],
              [12, 18, 28, 32],
              [14, 23, 36, 41],
            ][franc],
          ),
          franc,
        ),
      }),
    },
    {
      id: 'adulte',
      nom: 'La dose d’un adulte',
      retenir: 'Dans la cuisse, 0,5 mg au plus, quel que soit le poids.',
      etapes: ['dose', 'lieu'],
      tirer: (franc) =>
        choc(
          auHasard(
            [
              [60, 70, 80],
              [55, 65, 88],
              [52, 97, 110],
            ][franc],
          ),
          franc,
        ),
    },
    {
      id: 'stylo',
      nom: 'Le stylo',
      retenir: 'Stylo de 150 µg jusqu’à 25 kg, de 300 µg au‑dessus. Deux stylos sur soi, toujours.',
      etapes: ['stylo'],
      tirer: (franc) => {
        const poids = auHasard(
          [
            [16, 20, 40, 45],
            [18, 22, 34, 48],
            [24, 25, 27, 30],
          ][franc],
        );
        return {
          poids,
          enfant: poids < 45,
          signes: [
            ['poids', `${poids} kg, ${ans(agePour(poids))}`, true],
            ['cause', 'Réaction grave à la cacahuète, il y a un mois'],
            ['ordonnance', 'Rentre chez lui avec deux stylos'],
          ],
        };
      },
    },
    {
      id: 'jambes',
      nom: 'Tension basse',
      attendu: 'jambes',
      retenir: 'Tension basse : couché, jambes levées. Ne jamais le remettre debout.',
      phrase: 'le sang revient au cœur. Debout, il le quitterait.',
      etapes: ['position'],
      tirer: (franc) => {
        const tas = franc ? entre(76, 86) : entre(60, 74);
        return {
          tas,
          pouls: entre(130, 150),
          plaques: true,
          mal: true,
          signes: [
            ['tension', tension(tas), true],
            ['pouls', `Pouls ${entre(130, 150)}`],
            ['parole', 'Se sent partir, respire bien'],
          ],
        };
      },
    },
    {
      id: 'assis',
      nom: 'Gêne pour respirer',
      attendu: 'assis',
      retenir: 'Gêne pour respirer, tension correcte : demi‑assis.',
      phrase: 'l’air passe mieux ainsi. À plat, ce serait pire.',
      etapes: ['position'],
      tirer: (franc) => ({
        tas: entre(112, 128),
        pouls: 118,
        etouffe: true,
        plaques: true,
        mal: true,
        signes: [
          ['souffle', franc > 1 ? 'Voix rauque, gorge serrée' : 'Étouffe, voix rauque', true],
          ['tension', tension(entre(112, 128))],
          ['oxygene', `SpO₂ ${entre(88, 91)} %`],
        ],
      }),
    },
    {
      id: 'gauche',
      nom: 'Enceinte',
      attendu: 'gauche',
      retenir: 'Enceinte : couchée sur le côté gauche, pour libérer la veine cave.',
      phrase: 'l’utérus n’appuie plus sur la veine cave, et la tension remonte.',
      etapes: ['position'],
      tirer: (franc) => {
        const tas = entre(70, 84);
        return {
          tas,
          enceinte: true,
          pouls: 132,
          plaques: true,
          mal: true,
          signes: [
            ['ventre', `Enceinte de ${franc > 1 ? 'six' : 'huit'} mois`, true],
            ['tension', tension(tas)],
            ['parole', 'Consciente, respire bien'],
          ],
        };
      },
    },
    {
      id: 'cote',
      nom: 'Inconscient, il respire',
      attendu: 'cote',
      retenir: 'Inconscient et respire : position latérale de sécurité.',
      phrase: 's’{il|elle} vomit, rien n’ira dans ses poumons.',
      etapes: ['position'],
      tirer: () => {
        const tas = entre(78, 88);
        return {
          tas,
          inconscient: true,
          pouls: 120,
          plaques: true,
          dort: true,
          signes: [
            ['parole', 'Ne répond plus, respire', true],
            ['tension', tension(tas)],
            ['peau', 'Plaques sur tout le corps'],
          ],
        };
      },
    },
    {
      id: 'encore',
      nom: 'Pas mieux après cinq minutes',
      attendu: 'encore',
      retenir: 'Pas mieux après 5 à 10 minutes : la même dose, encore dans la cuisse.',
      phrase: 'on recommence après 5 à 10 minutes, avec 20 mL de sérum salé par kilo.',
      etapes: ['suite'],
      tirer: () => {
        const tas = entre(68, 82);
        return {
          tas,
          injections: 1,
          pouls: 136,
          plaques: true,
          mal: true,
          signes: [
            ['piqure', 'Une injection, il y a 7 minutes', true],
            ['tension', tension(tas), true],
            ['poids', `${entre(56, 84)} kg`],
          ],
        };
      },
    },
    {
      id: 'glucagon',
      nom: 'Sous bêtabloquant',
      attendu: 'glucagon',
      retenir:
        'Un bêtabloquant empêche l’adrénaline d’agir : le glucagon réveille le cœur par un autre chemin.',
      phrase: 'son bêtabloquant ferme la porte à l’adrénaline, le glucagon en prend une autre.',
      etapes: ['suite'],
      tirer: () => {
        const tas = entre(66, 80);
        return {
          tas,
          injections: 2,
          beta: true,
          pouls: 62,
          plaques: true,
          mal: true,
          signes: [
            ['piqure', 'Deux injections, sérum passé'],
            ['tension', tension(tas)],
            ['pouls', `Pouls ${entre(56, 66)}`, true],
            ['autre', auHasard(['Prend du bisoprolol', 'Prend du propranolol']), true],
          ],
        };
      },
    },
    {
      id: 'continu',
      nom: 'Toujours en choc après deux doses',
      attendu: 'continu',
      retenir:
        'Injections répétées et remplissage sans effet : adrénaline en continu dans la veine, en réanimation.',
      phrase: 'les injections ne suffisent plus, c’est l’affaire de la réanimation.',
      etapes: ['suite'],
      tirer: () => {
        const tas = entre(58, 72);
        return {
          tas,
          injections: 3,
          pouls: 150,
          plaques: true,
          mal: true,
          signes: [
            ['piqure', 'Trois injections, sérum passé', true],
            ['tension', tension(tas), true],
            ['autre', 'Aucun autre médicament'],
          ],
        };
      },
    },
    {
      id: 'surveiller',
      nom: 'Tout va mieux',
      attendu: 'surveiller',
      retenir: 'Guéri, il reste au moins 6 heures à l’hôpital : la réaction peut revenir.',
      phrase: 'au moins, car la réaction peut revenir. Plus longtemps si le choc était grave.',
      etapes: ['suite'],
      tirer: () => {
        const tas = entre(112, 126);
        return {
          tas,
          injections: 1,
          pouls: 92,
          signes: [
            ['piqure', 'Une injection, il y a une heure'],
            ['tension', tension(tas), true],
            ['peau', 'Plus une plaque', true],
          ],
        };
      },
    },
  ].map((n) => ({ ...n, id: `adre-${n.id}` }));

  // ---------- 2. Le spray ----------
  const crise = (o) => {
    const x = {
      fr: entre(22, 28),
      fc: entre(100, 116),
      sat: entre(92, 95),
      mal: true,
      siffle: true,
      ...o,
    };
    return x;
  };
  const SPRAY = [
    {
      id: 'bouffees',
      nom: 'Combien de bouffées ?',
      retenir: 'Enfant en crise : une bouffée de salbutamol pour 2 kilos, dix au plus.',
      etapes: ['bouffees'],
      tirer: (franc) => {
        const poids = auHasard(
          [
            [10, 12, 16],
            [14, 18, 24],
            [13, 17, 26, 30],
          ][franc],
        );
        return crise({
          poids,
          enfant: true,
          signes: [
            ['poids', `${poids} kg, ${ans(agePour(poids))}`, true],
            ['souffle', 'Siffle depuis ce matin'],
            ['parole', 'Parle par phrases'],
          ],
        });
      },
    },
    {
      id: 'minutes',
      nom: 'Quand recommencer ?',
      retenir: 'Toujours gêné : on recommence toutes les 20 minutes pendant la première heure.',
      etapes: ['minutes'],
      tirer: () =>
        crise({
          signes: [
            ['spray', 'Salbutamol : 6 bouffées, à l’instant'],
            ['souffle', 'Un peu mieux, siffle encore', true],
            ['parole', 'Parle par phrases'],
          ],
        }),
    },
    {
      id: 'masque',
      nom: 'Un tout‑petit',
      attendu: 'masque',
      retenir: 'Avant 4 ans : chambre d’inhalation avec un masque.',
      phrase: 'avant 4 ans, on ne sait pas serrer un embout entre ses dents.',
      etapes: ['avec'],
      tirer: (franc) => {
        const age = franc ? auHasard([2, 3]) : 1;
        return crise({
          age,
          poids: 9 + age * 2,
          enfant: true,
          signes: [
            ['age', age > 1 ? `${age} ans` : '14 mois', true],
            ['oxygene', `SpO₂ ${entre(94, 96)} %`],
            ['souffle', 'Siffle, joue encore'],
          ],
        });
      },
    },
    {
      id: 'chambre',
      nom: 'Un grand qui parle encore',
      attendu: 'chambre',
      retenir: 'Crise sans gravité : le spray dans une chambre vaut la nébulisation.',
      phrase: 'sans gravité, le spray y fait aussi bien qu’une nébulisation.',
      etapes: ['avec'],
      tirer: (franc) => {
        const age = franc ? auHasard([7, 9, 24]) : auHasard([10, 28]);
        return crise({
          age,
          poids: age < 12 ? 8 + age * 2 : 66,
          enfant: age < 12,
          signes: [
            ['age', `${age} ans`, true],
            ['oxygene', `SpO₂ ${entre(94, 96)} %`, true],
            ['parole', 'Parle par phrases'],
          ],
        });
      },
    },
    {
      id: 'nebul',
      nom: 'Une crise grave',
      attendu: 'nebul',
      retenir: 'Crise grave : nébulisation, poussée par l’oxygène.',
      phrase: 'trop {essoufflé|essoufflée} pour inspirer fort, il lui faut les deux à la fois.',
      etapes: ['avec'],
      tirer: (franc) => {
        const age = auHasard([19, 34, 46]);
        return crise({
          age,
          poids: 68,
          sat: entre(84, 88),
          signes: [
            ['age', `${age} ans`],
            ['oxygene', `SpO₂ ${franc ? entre(87, 89) : entre(82, 86)} %`, true],
            ['parole', 'Ne dit que des mots', true],
          ],
        });
      },
    },
    {
      id: 'moderee',
      nom: 'Il finit ses phrases',
      attendu: 'moderee',
      retenir: 'Crise modérée : salbutamol, et un corticoïde par la bouche dès la première heure.',
      phrase:
        '{il|elle} finit ses phrases, la crise est modérée. Le corticoïde se donne dès la première heure.',
      etapes: ['gravite'],
      tirer: (franc) =>
        crise({
          fr: franc ? entre(26, 29) : entre(20, 24),
          fc: franc ? entre(108, 118) : entre(92, 104),
          sat: franc ? entre(91, 93) : entre(94, 96),
          dep: franc ? entre(55, 62) : entre(65, 75),
        }),
    },
    {
      id: 'grave',
      nom: 'Il ne dit que des mots',
      attendu: 'grave',
      retenir:
        'Des mots, plus de 30 respirations, un pouls au‑dessus de 120 ou un débit sous 50 % : crise grave.',
      phrase: 'un seul signe au‑delà de la limite, et la crise est grave.',
      etapes: ['gravite'],
      tirer: (franc) =>
        franc < 2
          ? crise({
              mots: true,
              fr: entre(32, 38),
              fc: entre(124, 140),
              sat: entre(84, 88),
              dep: entre(32, 44),
            })
          : crise(
              auHasard([
                { fr: entre(32, 36), fc: entre(112, 118), sat: 92, dep: 54 },
                { fr: 28, fc: entre(124, 134), sat: 92, dep: 55 },
                { fr: 28, fc: 116, sat: 91, dep: entre(36, 46) },
              ]),
            ),
    },
    {
      id: 'vitale',
      nom: 'Il ne siffle plus, il s’endort',
      attendu: 'vitale',
      retenir: 'Somnolence ou silence à l’auscultation : l’arrêt est proche, réanimation.',
      phrase:
        'l’air ne passe presque plus, l’arrêt est proche. Un silence n’est pas une bonne nouvelle.',
      etapes: ['gravite'],
      tirer: (franc) =>
        crise({
          ...(franc
            ? auHasard([{ silence: true }, { somnole: true }])
            : { silence: true, somnole: true }),
          siffle: false,
          fr: entre(10, 16),
          fc: entre(54, 66),
          sat: entre(76, 84),
          dep: 0,
        }),
    },
    {
      id: 'joursAdulte',
      nom: 'Corticoïde, chez l’adulte',
      retenir: 'Adulte : prednisolone 5 à 7 jours, arrêt sans palier.',
      etapes: ['jours'],
      tirer: () => {
        const age = entre(24, 52);
        return crise({
          bons: [5, 6, 7],
          signes: [
            ['age', `${age} ans`, true],
            ['souffle', 'Ne siffle plus, rentre chez lui'],
            ['ordonnance', 'Prednisolone, 40 mg le matin'],
          ],
          mal: false,
          siffle: false,
        });
      },
    },
    {
      id: 'joursEnfant',
      nom: 'Corticoïde, chez l’enfant',
      retenir: 'Enfant : prednisolone 3 à 5 jours, 1 à 2 mg par kilo.',
      etapes: ['jours'],
      tirer: () => {
        const poids = auHasard([16, 20, 24]);
        return crise({
          bons: [3, 4, 5],
          enfant: true,
          poids,
          signes: [
            ['age', `${ans(agePour(poids))}, ${poids} kg`, true],
            ['souffle', 'Ne siffle plus, rentre à la maison'],
            ['ordonnance', `Prednisolone, ${poids * 1.5} mg le matin`],
          ],
          mal: false,
          siffle: false,
        });
      },
    },
  ].map((n) => ({ ...n, id: `spray-${n.id}` }));

  // ---------- 3. L’oxygène ----------
  const poussee = (o) => ({
    age: entre(62, 78),
    vieux: true,
    mal: true,
    genre: 'bpco',
    ph: 7.4,
    paco2: 44,
    ...o,
  });
  const gaz = (x) => ['sang', `pH ${String(x.ph).replace('.', ',')}, PaCO₂ ${x.paco2}`];
  const OXYGENE = [
    {
      id: 'bpco',
      nom: 'Une poussée de BPCO',
      retenir: 'BPCO : viser 88 à 92 %. Au‑delà, le CO₂ monte et il s’endort.',
      etapes: ['cible', 'debit'],
      tirer: (franc) => {
        const base = entre(79, 83);
        return poussee({
          base,
          raide: 2.6,
          signes: [
            [
              'fumee',
              franc > 1 ? 'Fumeur, tousse chaque matin depuis des années' : 'BPCO, en poussée',
              true,
            ],
            ['oxygene', `SpO₂ ${base} %`],
            ['souffle', 'Très {essoufflé|essoufflée}'],
          ],
        });
      },
    },
    {
      id: 'asthme',
      nom: 'Une crise d’asthme grave',
      retenir: 'Asthme : viser 94 à 98 % (93 à 95 % chez l’adulte pour GINA).',
      etapes: ['cible', 'debit'],
      tirer: () => {
        const base = entre(85, 88);
        return {
          genre: 'asthme',
          mal: true,
          base,
          raide: 6,
          signes: [
            ['age', `Asthme, ${entre(19, 38)} ans`, true],
            ['oxygene', `SpO₂ ${base} %`],
            ['parole', 'Ne dit que des mots'],
          ],
        };
      },
    },
    {
      id: 'choc',
      nom: 'Un choc anaphylactique',
      retenir:
        'Choc anaphylactique : oxygène à fort débit, tout de suite, en plus de l’adrénaline.',
      etapes: ['debit'],
      tirer: () => ({
        genre: 'choc',
        plaques: true,
        mal: true,
        tas: 70,
        base: 86,
        raide: 7,
        bons: [9, 12, 15],
        signes: [
          ['peau', 'Choc après une piqûre de guêpe', true],
          ['tension', 'Tension 70/38'],
          ['oxygene', 'SpO₂ 86 %'],
        ],
      }),
    },
    {
      id: 'trop',
      nom: 'BPCO qui s’endort sous oxygène',
      retenir:
        'BPCO somnolent, saturation à 99 % : baisser le débit jusqu’à 88 à 92 %, puis gaz du sang.',
      etapes: ['debit'],
      tirer: () =>
        poussee({
          base: entre(80, 83),
          raide: 2.6,
          debit: 12,
          dort: true,
          ph: 7.31,
          paco2: 66,
          signes: [
            ['fumee', 'BPCO, s’endort', true],
            ['oxygene', 'SpO₂ 99 % sous 12 L', true],
            gaz({ ph: 7.31, paco2: 66 }),
          ],
        }),
    },
    {
      id: 'verts',
      nom: 'Crachats verts',
      attendu: 'atb',
      retenir: 'Crachats devenus verts : un antibiotique, amoxicilline le plus souvent.',
      phrase: 'ses crachats sont franchement verts. L’amoxicilline, le plus souvent.',
      etapes: ['plus'],
      tirer: () => {
        const x = poussee({ verts: true, ph: 7.39, paco2: 43 });
        return {
          ...x,
          signes: [
            ['crachat', 'Crachats devenus verts', true],
            ['souffle', 'Plus {essoufflé|essoufflée} depuis trois jours'],
            gaz(x),
          ],
        };
      },
    },
    {
      id: 'corti',
      nom: 'Pas mieux sous bronchodilatateurs',
      attendu: 'corti',
      retenir: 'Pas mieux sous bronchodilatateurs : un corticoïde par la bouche, 5 jours.',
      phrase: '5 jours, car ouvrir les bronches ne suffit pas.',
      etapes: ['plus'],
      tirer: () => {
        const x = poussee({ ph: 7.41, paco2: 42 });
        return {
          ...x,
          signes: [
            ['spray', 'Pas mieux après deux jours de nébulisations', true],
            ['crachat', 'Crachats blancs'],
            gaz(x),
          ],
        };
      },
    },
    {
      id: 'vni',
      nom: 'Le sang devient acide',
      attendu: 'vni',
      retenir: 'pH sous 7,35 et CO₂ haut : ventilation au masque.',
      phrase: 'le CO₂ monte, le sang devient acide. Elle respire avec lui.',
      etapes: ['plus'],
      tirer: (franc) => {
        const x = poussee({ ph: franc > 1 ? 7.32 : 7.28, paco2: franc > 1 ? 54 : 64 });
        return {
          ...x,
          signes: [
            [...gaz(x), true],
            ['parole', 'S’épuise, mais répond bien'],
            ['crachat', 'Crachats blancs'],
          ],
        };
      },
    },
    {
      id: 'tube',
      nom: 'Il ne répond plus',
      attendu: 'tube',
      retenir: 'Coma ou pauses respiratoires : le masque ne suffit plus, on intube.',
      phrase: '{il|elle} ne protège plus ses poumons, un masque ne suffit pas.',
      etapes: ['plus'],
      tirer: () => {
        const x = poussee({ coma: true, dort: true, ph: 7.16, paco2: 96 });
        return {
          ...x,
          signes: [
            ['parole', 'Ne répond plus, fait des pauses', true],
            gaz(x),
            ['oxygene', 'SpO₂ 78 %'],
          ],
        };
      },
    },
  ].map((n) => ({ ...n, id: `oxy-${n.id}` }));

  // ---------- 4. Qui arrive ? ----------
  const ARRIVEES = [
    {
      id: 'cacahuete',
      nom: 'Plaques et gorge serrée',
      attendu: 'adrenaline',
      retenir: 'La peau et la gorge : c’est une anaphylaxie, adrénaline tout de suite.',
      phrase: 'la peau et la gorge ensemble, c’est une anaphylaxie.',
      tirer: () => ({
        plaques: true,
        gorge: true,
        gonfle: 1,
        tas: 108,
        allergene: true,
        mal: true,
        signes: [
          ['cause', auHasard(['Noisettes, il y a 10 minutes', 'Crevettes, il y a 15 minutes'])],
          ['peau', 'Plaques qui grattent', true],
          ['souffle', 'Gorge serrée, voix rauque', true],
          ['tension', 'Tension 108/64'],
        ],
      }),
    },
    {
      id: 'guepe',
      nom: 'Tension effondrée, sans plaque',
      attendu: 'adrenaline',
      retenir: 'Tension effondrée après un allergène : anaphylaxie, même sans plaque.',
      phrase: 'une tension qui s’effondre après un allergène suffit, même sans plaque.',
      tirer: () => {
        const tas = entre(58, 72);
        return {
          tas,
          allergene: true,
          dort: true,
          signes: [
            [
              'cause',
              auHasard([
                'Piqûre de guêpe, il y a 5 minutes',
                'Amoxicilline dans la veine, à l’instant',
              ]),
            ],
            ['tension', tension(tas), true],
            ['peau', 'Aucune plaque'],
            ['parole', 'Perd connaissance'],
          ],
        };
      },
    },
    {
      id: 'ventre',
      nom: 'Plaques et vomissements',
      attendu: 'adrenaline',
      retenir: 'La peau et le ventre qui se tord : c’est aussi une anaphylaxie.',
      phrase: 'la peau et le ventre, c’est aussi une anaphylaxie.',
      tirer: () => ({
        plaques: true,
        ventre: true,
        tas: 104,
        allergene: true,
        mal: true,
        enfant: true,
        poids: 24,
        signes: [
          ['cause', 'Œuf, il y a 20 minutes'],
          ['peau', 'Plaques sur tout le corps', true],
          ['ventreMal', 'Mal au ventre, vomit sans arrêt', true],
          ['tension', 'Tension 98/56'],
        ],
      }),
    },
    {
      id: 'siffle',
      nom: 'Asthmatique, plaques et sifflements',
      attendu: 'adrenaline',
      retenir: 'Il siffle et il a des plaques : adrénaline d’abord, salbutamol ensuite.',
      phrase: 'plaques et sifflements, elle passe d’abord. Le salbutamol vient ensuite.',
      tirer: () => ({
        plaques: true,
        siffle: true,
        tas: 112,
        allergene: true,
        mal: true,
        signes: [
          ['spray', 'Asthme connu'],
          ['cause', 'Au restaurant, il y a 10 minutes'],
          ['souffle', 'Siffle, très gêné', true],
          ['peau', 'Plaques sur le cou et les bras', true],
        ],
      }),
    },
    {
      id: 'asthme',
      nom: 'Sifflements seuls',
      attendu: 'salbutamol',
      retenir: 'Il siffle, sans plaque ni malaise : salbutamol.',
      phrase: 'ni plaque ni malaise, seules ses bronches se sont serrées.',
      tirer: () => ({
        siffle: true,
        tas: 126,
        mal: true,
        signes: [
          [
            'cause',
            auHasard(['Rhume depuis trois jours', 'A joué avec un chat', 'A couru dans le froid']),
          ],
          ['souffle', 'Siffle, gêné pour souffler', true],
          ['peau', 'Aucune plaque'],
          ['tension', 'Tension 126/74'],
        ],
      }),
    },
    {
      id: 'bpco',
      nom: 'Fumeur qui siffle',
      attendu: 'salbutamol',
      retenir: 'Poussée de BPCO : d’abord un bronchodilatateur de courte durée.',
      phrase: 'c’est une poussée de BPCO, on ouvre d’abord ses bronches.',
      tirer: () => ({
        siffle: true,
        tas: 138,
        mal: true,
        vieux: true,
        signes: [
          ['fumee', `Fume depuis ${entre(35, 45)} ans, tousse tous les matins`, true],
          ['souffle', 'Siffle, plus gêné depuis deux jours', true],
          ['peau', 'Aucune plaque'],
          ['tension', 'Tension 138/80'],
        ],
      }),
    },
    {
      id: 'iec',
      nom: 'Langue gonflée sous IEC',
      attendu: 'icatibant',
      retenir:
        'Gonfle sans plaque ni démangeaison, sous IEC : c’est la bradykinine. Icatibant, et plus jamais d’IEC.',
      phrase: 'son IEC laisse la bradykinine s’accumuler. L’adrénaline n’y ferait rien.',
      tirer: () => ({
        gonfle: 1.4,
        iec: true,
        tas: 142,
        mal: true,
        vieux: true,
        signes: [
          ['autre', auHasard(['Ramipril depuis un an', 'Périndopril depuis six mois']), true],
          ['souffle', 'Langue et lèvres gonflées depuis 5 heures'],
          ['peau', 'Aucune plaque, rien ne gratte', true],
          ['tension', 'Tension 142/84'],
        ],
      }),
    },
    {
      id: 'famille',
      nom: 'Les mêmes crises que son père',
      attendu: 'icatibant',
      retenir:
        'Angio‑œdème héréditaire : icatibant sous la peau. Corticoïde, antihistaminique et adrénaline n’y font rien.',
      phrase: 'c’est un angio‑œdème héréditaire : la bradykinine, pas l’histamine.',
      tirer: () => ({
        gonfle: 1.4,
        famille: true,
        tas: 122,
        mal: true,
        signes: [
          ['famille', 'Son père a les mêmes crises', true],
          ['souffle', 'Lèvre gonflée depuis six heures'],
          ['peau', 'Aucune plaque, rien ne gratte', true],
          ['tension', 'Tension 122/76'],
        ],
      }),
    },
    {
      id: 'ventreFamille',
      nom: 'Crises de ventre en famille',
      attendu: 'icatibant',
      retenir:
        'L’angio‑œdème héréditaire peut gonfler l’intestin : crises de ventre sans plaque ni fièvre.',
      phrase: 'c’est son intestin qui gonfle, pas une appendicite.',
      tirer: () => ({
        ventre: true,
        famille: true,
        tas: 118,
        mal: true,
        signes: [
          ['ventreMal', 'Ventre atroce, comme chaque mois', true],
          ['famille', 'Sa mère et sa sœur aussi', true],
          ['peau', 'Aucune plaque, pas de fièvre'],
          ['tension', 'Tension 118/72'],
        ],
      }),
    },
    {
      id: 'urticaire',
      nom: 'Des plaques, et rien d’autre',
      attendu: 'antih1',
      retenir:
        'Urticaire seule : un antihistaminique, et revenir si la gorge ou le souffle s’en mêlent.',
      phrase: 'la peau seule est touchée, il suffit.',
      tirer: () => ({
        plaques: true,
        tas: 124,
        signes: [
          ['peau', 'Plaques qui grattent depuis hier', true],
          ['souffle', 'Respire et parle normalement', true],
          ['ventreMal', 'Ni vomissement, ni malaise'],
          ['tension', 'Tension 124/76'],
        ],
      }),
    },
  ].map((n) => ({ ...n, etapes: ['geste'], id: `arrive-${n.id}` }));

  // ---------- Ce qu’on demande à chaque étape ----------
  // Outils gradués : « valeurs » et « justes(cas) ». Boutons : « choix » et « juste(cas) ».
  const virgule = (v) => String(v).replace('.', ',');
  globalThis.ETAPES_CRISE = {
    dose: {
      question: 'Quelle dose d’adrénaline ?',
      outil: 'seringue',
      valeurs: CRISE.GRADUATIONS,
      ecrire: (v) => `${virgule(v)} mg`,
      justes: (x) => CRISE.dosesJustes(x.poids),
      raison: (x, v) =>
        v < CRISE.adrenaline(x.poids)
          ? `Trop peu pour ${x.poids} kg.`
          : x.poids > 50
            ? 'Trop : il y a une dose à ne pas dépasser, même à ce poids.'
            : `Trop pour ${x.poids} kg.`,
      bilan: (x) =>
        x.poids > 50
          ? `Adulte : 0,5 mg au plus, dans la cuisse.`
          : `0,01 mg par kilo, soit ${virgule(CRISE.adrenaline(x.poids))} mg à ${x.poids} kg, dans la cuisse.`,
    },
    lieu: {
      question: 'Où piquer ?',
      outil: 'corps',
      valeurs: ['bras', 'ventre', 'veine', 'cuisse'],
      justes: () => ['cuisse'],
      raison: (x, v) =>
        ({
          bras: 'Le muscle du bras est petit : l’adrénaline y passe trop lentement.',
          ventre: 'Sous la peau, elle serre les vaisseaux et reste sur place.',
          veine: 'D’un coup dans la veine, elle peut faire fibriller le cœur.',
        })[v],
      bilan: (x) => ETAPES_CRISE.dose.bilan(x),
    },
    stylo: {
      question: 'Quel stylo d’adrénaline ?',
      choix: { 150: '150 µg', 300: '300 µg', 500: '500 µg' },
      justes: (x) => CRISE.styloJuste(x.poids),
      raison: (x, v) =>
        +v > 0.01 * x.poids * 1000
          ? `Trop fort pour ${x.poids} kg.`
          : `Trop faible pour ${x.poids} kg.`,
      bilan: (x) =>
        x.poids <= 25
          ? 'Jusqu’à 25 kg, 150 µg. Et toujours deux stylos sur soi.'
          : 'Au‑dessus de 25 kg, 300 µg. Et toujours deux stylos sur soi.',
    },
    position: {
      question: 'Comment l’installer ?',
      choix: {
        jambes: 'À plat, jambes levées',
        assis: 'Position demi‑assise',
        gauche: 'Sur le côté gauche',
        cote: 'Sur le côté, en sécurité',
      },
      justes: (x) => [CRISE.position(x)],
      // Enceinte et inconsciente se ressemblent : la position de sécurité est aussi sur le côté.
      doux: (x, v) =>
        x.enceinte && v === 'cote'
          ? 'Sur le côté, oui. Mais lequel, et pourquoi ?'
          : x.inconscient && v === 'gauche'
            ? 'Sur le côté, oui. Mais que craint‑on s’{il|elle} vomit ?'
            : '',
      raison: (x, v) =>
        x.inconscient
          ? '{Il|Elle} ne répond plus : à plat ou assis, {il|elle} s’étoufferait en vomissant.'
          : x.enceinte
            ? v === 'assis'
              ? 'Sa tension est basse : assise, son cerveau manquerait de sang.'
              : 'Couchée ainsi, son utérus écrase la grosse veine du ventre.'
            : x.etouffe
              ? '{Il|Elle} étouffe : à plat, ce serait pire.'
              : v === 'assis'
                ? 'Sa tension est basse : en position assise, le cerveau manquerait de sang.'
                : '{Il|Elle} répond, et sa tension est basse : il faut ramener le sang au cœur.',
    },
    suite: {
      question: 'Et maintenant ?',
      choix: {
        encore: 'La même dose, dans la cuisse',
        glucagon: 'Glucagon',
        continu: 'Adrénaline en continu, dans la veine',
        surveiller: 'Surveiller 6 heures',
      },
      justes: (x) => [CRISE.suite(x)],
      doux: (x, v) =>
        x.beta && v === 'continu'
          ? 'Ce serait la suite. Mais un de ses médicaments empêche l’adrénaline d’agir.'
          : '',
      raison: (x, v) => {
        const bon = CRISE.suite(x);
        if (bon === 'surveiller') return 'Sa tension est remontée et ses plaques ont disparu.';
        if (v === 'surveiller') return 'Sa tension est encore basse : on ne peut pas attendre.';
        if (bon === 'encore') return 'Une seule injection, c’est trop tôt pour changer de moyen.';
        if (v === 'glucagon')
          return 'Le glucagon sert quand un bêtabloquant bloque l’adrénaline. {Il|Elle} n’en prend pas.';
        return `Déjà ${x.injections} injections sans effet : une de plus ne changera rien.`;
      },
    },
    bouffees: {
      question: 'Combien de bouffées de salbutamol ?',
      outil: 'bouffees',
      valeurs: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
      ecrire: (v) => `${v} bouffée${v > 1 ? 's' : ''}`,
      justes: (x) => CRISE.bouffeesJustes(x.poids),
      raison: (x, v) =>
        v < CRISE.bouffees(x.poids)
          ? `Trop peu pour ${x.poids} kg en pleine crise.`
          : `Trop pour ${x.poids} kg.`,
      bilan: (x) =>
        x.poids > 20
          ? `${x.poids} kg : dix bouffées, c’est le maximum.`
          : `${x.poids} kg : ${virgule(x.poids / 2)} bouffées, soit une pour 2 kilos, dix au plus.`,
    },
    minutes: {
      question: 'Dans combien de minutes recommencer ?',
      outil: 'minutes',
      valeurs: [5, 10, 15, 20, 30, 40, 60, 90, 120],
      ecrire: (v) => `${v} minutes`,
      justes: () => [15, 20],
      raison: (x, v) =>
        v < 15
          ? 'Laisse‑lui le temps d’agir.'
          : 'Trop long : pendant la première heure, on y revient souvent.',
      bilan: () => 'Toutes les 20 minutes pendant la première heure, tant que ça siffle.',
    },
    avec: {
      question: 'Avec quoi donner le salbutamol ?',
      choix: {
        masque: 'Chambre avec masque',
        chambre: 'Chambre sans masque',
        nebul: 'Nébulisation à l’oxygène',
      },
      justes: (x) => [x.sat < 90 ? 'nebul' : x.age < 4 ? 'masque' : 'chambre'],
      raison: (x, v) =>
        x.sat < 90
          ? 'Trop {essoufflé|essoufflée} pour inspirer dans une chambre.'
          : v === 'nebul'
            ? 'Rien de grave ici : plus simple marche aussi bien.'
            : x.age < 4
              ? 'Trop petit pour serrer l’embout entre ses dents.'
              : 'À cet âge, on sait tenir l’embout dans la bouche.',
    },
    gravite: {
      question: 'Que lui faut‑il ?',
      choix: {
        moderee: 'Salbutamol et corticoïde',
        grave: 'Les mêmes, ipratropium et oxygène',
        vitale: 'La réanimation',
      },
      justes: (x) => [CRISE.gravite(x)],
      raison: (x, v) => {
        const g = CRISE.gravite(x);
        if (g === 'vitale') return 'Le silence, ou le sommeil, annonce l’arrêt.';
        if (v === 'vitale') return '{Il|Elle} répond encore, et l’air passe encore.';
        return g === 'grave'
          ? 'Relis ses chiffres : au moins un dépasse la limite.'
          : '{Il|Elle} finit ses phrases, et aucun chiffre ne dépasse la limite.';
      },
    },
    jours: {
      question: 'Combien de jours de corticoïde ?',
      outil: 'jours',
      valeurs: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
      ecrire: (v) => `${v} jour${v > 1 ? 's' : ''}`,
      justes: (x) => x.bons,
      raison: (x, v) =>
        v < x.bons[0]
          ? 'Trop court : la crise peut reprendre.'
          : 'Trop long : inutile, et plus d’effets indésirables.',
      bilan: (x) =>
        x.enfant
          ? 'Enfant : 3 à 5 jours, puis on arrête d’un coup.'
          : 'Adulte : 5 à 7 jours, puis on arrête d’un coup.',
    },
    cible: {
      question: 'Quelle saturation viser ?',
      outil: 'cadran',
      valeurs: [84, 86, 88, 90, 92, 94, 96, 98, 100],
      ecrire: (v) => `${v} %`,
      justes: (x) =>
        [84, 86, 88, 90, 92, 94, 96, 98, 100].filter((v) => CRISE.dansCible(x.genre, v)),
      raison: (x, v) =>
        v < CRISE.CIBLES[x.genre][0]
          ? 'Trop bas : ses organes manqueraient d’oxygène.'
          : x.genre === 'bpco'
            ? 'Trop haut ici : son CO₂ monterait, et {il|elle} s’endormirait.'
            : 'Inutile de viser si haut.',
      bilan: (x) =>
        x.genre === 'bpco'
          ? 'BPCO : 88 à 92 %. Au‑dessus, son CO₂ monte et {il|elle} s’endort.'
          : 'Asthme : 94 à 98 %.',
    },
    debit: {
      question: 'Règle le débit d’oxygène',
      outil: 'debit',
      valeurs: CRISE.DEBITS,
      ecrire: (v) => `${v} L/min`,
      justes: (x) =>
        x.bons ?? CRISE.DEBITS.filter((v) => CRISE.dansCible(x.genre, CRISE.saturation(x, v))),
      // Trop peu n’est pas une faute : on remonte.
      doux: (x, v) => {
        const s = Math.round(CRISE.saturation(x, v));
        if (x.genre === 'choc') return '';
        return s < CRISE.CIBLES[x.genre][0] ? `${s} % : encore trop bas, monte un peu.` : '';
      },
      raison: (x, v) => {
        const s = Math.round(CRISE.saturation(x, v));
        if (x.genre === 'choc') return 'En plein choc, on ne compte pas : bien plus que ça.';
        return x.genre === 'bpco'
          ? `${s} %, c’est trop ici : son CO₂ monte et {il|elle} s’endort.`
          : `${s} %, plus que nécessaire.`;
      },
      bilan: (x) =>
        x.genre === 'choc'
          ? 'Choc : oxygène à fort débit, au masque, en plus de l’adrénaline.'
          : x.debit
            ? 'On baisse jusqu’à 88 à 92 %, puis on refait les gaz du sang.'
            : x.genre === 'bpco'
              ? 'BPCO : 88 à 92 %. Quelques litres suffisent.'
              : 'Asthme : 94 à 98 %.',
    },
    plus: {
      question: 'Que lui faut‑il en plus ?',
      choix: {
        atb: 'Un antibiotique',
        corti: 'Un corticoïde par la bouche',
        vni: 'La ventilation au masque',
        tube: 'L’intubation',
      },
      justes: (x) => [CRISE.complement(x)],
      doux: (x, v) =>
        v === 'corti' && CRISE.complement(x) === 'vni'
          ? 'Peut‑être, mais lis d’abord ses gaz du sang : il y a plus pressé.'
          : '',
      raison: (x, v) => {
        const g = CRISE.complement(x);
        if (g === 'tube')
          return '{Il|Elle} ne répond plus : {il|elle} ne peut ni avaler, ni protéger ses poumons.';
        if (g === 'vni')
          return `pH à ${virgule(x.ph)} : {il|elle} s’épuise, et cela ne l’aidera pas à respirer.`;
        if (v === 'vni' || v === 'tube')
          return 'Son pH est normal : {il|elle} respire encore assez par {lui|elle}‑même.';
        return g === 'atb'
          ? 'Regarde la couleur de ses crachats.'
          : 'Ses crachats sont blancs : pas de bactérie à viser.';
      },
    },
    geste: {
      question: 'Quel premier geste ?',
      choix: {
        adrenaline: 'Adrénaline',
        salbutamol: 'Salbutamol',
        icatibant: 'Icatibant',
        antih1: 'Antihistaminique',
      },
      justes: (x) => [CRISE.premier(x)],
      raison: (x, v) => {
        const g = CRISE.premier(x);
        if (g === 'adrenaline')
          return x.tas < 90
            ? 'Sa tension s’effondre : ce geste ne la remontera pas.'
            : x.siffle && v === 'salbutamol'
              ? 'Ses bronches ne sont pas seules en cause : regarde sa peau.'
              : 'Deux organes à la fois : c’est trop peu, {il|elle} peut s’arrêter en quelques minutes.';
        if (g === 'icatibant')
          return v === 'salbutamol'
            ? '{Il|Elle} ne siffle pas : ses bronches ne sont pas en cause.'
            : 'Aucune plaque, rien ne gratte : ce n’est pas l’histamine, ce geste n’y fera rien.';
        if (g === 'salbutamol')
          return v === 'icatibant'
            ? 'Rien ne gonfle : ce n’est pas la bradykinine.'
            : 'Ni plaque, ni malaise : ce n’est pas une allergie de tout le corps.';
        return v === 'adrenaline'
          ? '{Il|Elle} respire, sa tension est bonne : la peau est seule touchée.'
          : v === 'icatibant'
            ? 'Des plaques qui grattent : c’est l’histamine, pas la bradykinine.'
            : '{Il|Elle} ne siffle pas.';
      },
    },
  };

  globalThis.NIVEAUX_CRISE = [
    {
      id: 'adrenaline',
      nom: 'L’adrénaline',
      depart: 'Il fait un choc. Règle la seringue, trouve l’endroit, puis décide de la suite.',
      morceau: 0,
      notions: ADRENALINE,
      taille: 15,
    },
    {
      id: 'spray',
      nom: 'Le spray',
      depart: 'Crise d’asthme : combien, avec quoi, et est‑ce grave ?',
      morceau: 1,
      notions: SPRAY,
      taille: 14,
    },
    {
      id: 'oxygene',
      nom: 'L’oxygène',
      depart: 'Choisis la cible, puis ouvre le débit sans l’endormir.',
      morceau: 2,
      notions: OXYGENE,
      taille: 12,
    },
    {
      id: 'arrivee',
      nom: 'Qui arrive ?',
      depart: 'Il gonfle, il siffle ou il s’effondre. Un seul geste d’abord.',
      morceau: 3,
      notions: ARRIVEES,
      taille: 14,
    },
  ];
  NIVEAUX_CRISE.forEach((n, i) => {
    if (i) n.rappels = NIVEAUX_CRISE[i - 1].notions;
  });
}

// ---------- Les morceaux ----------
// Le pouls du patient donne le tempo : la musique ralentit quand il va mieux (la-crise.js).
const MORCEAUX_CRISE = [
  // L’alarme : deux notes qui se cherchent, une basse qui court.
  {
    id: 'crise-alarme',
    bpm: 112,
    key: 42,
    scale: [0, 1, 3, 5, 7, 8, 11],
    kick: 'x.x. x... x.x. x...',
    snare: '.... x... .... x.x.',
    hat: 'x.xx x.xx x.xx x.xx',
    bass: { synth: 'saw', pattern: '0.0. 0.4. 0.0. 1.0.' },
    arp: 'chip',
    lead: 'square',
    bright: 5000,
    chords: [
      [0, 5, 0, 4],
      [3, 1, 4, 0],
    ],
    melodies: [
      '7.4. 7.4. 8... 7... 5.4. 3.1. 0--- ....',
      '4... 7... 8.7. 5... 4... 3.4. 1--- ....',
      'b... 9.8. 7... 4... 5.7. 8.5. 7--- ----',
    ],
  },
  // Le souffle dans la chambre : des bouffées courtes, l’air qui revient.
  {
    id: 'crise-bouffees',
    bpm: 100,
    key: 45,
    scale: [0, 2, 3, 5, 7, 9, 10],
    kick: 'x... ..x. x... ..x.',
    snare: '.... x... .... x...',
    hat: '.x.x .x.x .x.x .xxx',
    bass: { synth: 'pluck', pattern: '0..0 .... 3..3 ..4.' },
    arp: 'pluck',
    lead: 'triangle',
    bright: 5400,
    swing: 0.1,
    chords: [
      [0, 3, 6, 2],
      [5, 3, 4, 0],
    ],
    melodies: [
      '2.2. 2... 4.4. 4... 5.4. 2... 0--- ....',
      '4.4. 4... 7.7. 7... 5... 4.2. 3--- ....',
      '9... 7... 9.7. 5... 4.5. 7... 4--- ----',
    ],
  },
  // Le débitmètre : une bille qui monte et redescend, presque sans batterie.
  {
    id: 'crise-bille',
    bpm: 90,
    key: 40,
    scale: [0, 2, 4, 5, 7, 9, 10],
    kick: 'x... .... x... ....',
    snare: '.... ..x. .... x...',
    hat: 'x... x.x. x... x.x.',
    bass: { synth: 'sub', pattern: '0--- 4--- 6--- 4---' },
    arp: 'bell',
    lead: 'piano',
    bright: 4700,
    chords: [
      [0, 6, 3, 0],
      [4, 3, 6, 0],
    ],
    melodies: [
      '0.2. 4.6. 7--- .... 6.4. 2.1. 0--- ....',
      '4.6. 7.9. b--- .... 9.7. 6.4. 5--- ....',
      '7... 6... 4... 2... 3.4. 6.4. 2--- ----',
    ],
  },
  // Les urgences : quelqu’un pousse la porte à chaque phrase.
  {
    id: 'crise-porte',
    bpm: 120,
    key: 44,
    scale: [0, 2, 3, 5, 7, 8, 10],
    kick: 'x..x ..x. x..x ..x.',
    snare: '.... x... .... x..x',
    hat: 'x.x. xxx. x.x. xxx.',
    bass: { synth: 'square', pattern: '0.0. ..3. 0.0. ..6.' },
    arp: 'triangle',
    lead: 'chip',
    bright: 5200,
    chords: [
      [0, 6, 5, 4],
      [3, 5, 6, 0],
    ],
    melodies: [
      '0.3. 7... 0.3. 8... 7.5. 3... 4--- ....',
      '0.3. 7... 0.3. 9... 8.7. 5.3. 2--- ....',
      'a... 9.7. 8... 5... 7.5. 3.2. 0--- ----',
    ],
  },
];
