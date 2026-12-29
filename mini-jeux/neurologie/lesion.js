'use strict';

// Le système nerveux comme un ensemble de fils. Chaque fonction (un muscle, un coin de peau, un réflexe, un
// œil…) suit un chemin d’étapes, du cerveau jusqu’au bout du corps. Une lésion coupe des étapes ; l’examen du
// patient s’en déduit. Aucun tableau clinique n’est écrit : c’est ce qui permet de montrer le patient que
// n’importe quelle coupure donnerait.
//
// LESION.coupes('racine.C7.G') : les étapes coupées ; LESION.examen(étapes) : tous les signes.
// Côtés : G et D, ceux du patient. Limites voulues : une racine principale par muscle, un patient vu à
// distance (jamais le choc médullaire des premiers jours).
const LESION = (() => {
  const COTES = ['G', 'D'],
    autre = (s) => (s === 'G' ? 'D' : 'G');
  // Les segments de la moelle, de haut en bas.
  const SEG =
    'C2 C3 C4 C5 C6 C7 C8 T1 T2 T3 T4 T5 T6 T7 T8 T9 T10 T11 T12 L1 L2 L3 L4 L5 S1 S2 S3'.split(
      ' ',
    );
  const rang = (x) => SEG.indexOf(x);

  // muscle : [segment, nerfs traversés de haut en bas, membre]
  const MUSCLES = {
    epaule: ['C5', ['axillaire'], 'bras'],
    coude: ['C6', ['musculocutane'], 'bras'],
    triceps: ['C7', ['radialHaut'], 'bras'],
    poignet: ['C7', ['radialHaut', 'radialBras'], 'bras'],
    doigtsLeve: ['C7', ['radialHaut', 'radialBras'], 'bras'],
    serrer: ['C8', ['avantBras'], 'bras'],
    ecarter: ['C8', ['ulnaireCoude', 'ulnairePoignet'], 'bras'],
    pouce: ['C8', ['medianPoignet'], 'bras'],
    hanche: ['L2', ['femoral'], 'jambe'],
    genou: ['L4', ['femoral'], 'jambe'],
    releve: ['L5', ['sciatique', 'fibulaire'], 'jambe'],
    dehors: ['L5', ['sciatique', 'fibulaire'], 'jambe'],
    dedans: ['L5', ['sciatique', 'tibial'], 'jambe'],
    bassin: ['L5', ['glutealSup'], 'jambe'],
    pointe: ['S1', ['sciatique', 'tibial'], 'jambe'],
  };
  const PEAU = {
    cou: ['C4', []],
    epaule: ['C5', ['axillaire']],
    avantBrasDehors: ['C6', ['musculocutane']],
    poucePaume: ['C6', ['medianPoignet']],
    pouceDos: ['C6', ['radialHaut', 'radialBras']],
    majeurPaume: ['C7', ['medianPoignet']],
    majeurDos: ['C7', ['radialHaut', 'radialBras']],
    petitDoigt: ['C8', ['ulnaireCoude', 'ulnairePoignet']],
    dosMainDedans: ['C8', ['ulnaireCoude']],
    avantBrasDedans: ['T1', []],
    ...Object.fromEntries(
      SEG.filter((x) => /^T([2-9]|1\d)$/.test(x)).map((x) => [x.toLowerCase(), [x, []]]),
    ),
    aine: ['L1', []],
    cuisseDehors: ['L2', ['cutaneLateral']],
    cuisseDevant: ['L3', ['femoral']],
    jambeDedans: ['L4', ['femoral']],
    jambeDehors: ['L5', ['sciatique', 'fibulaire']],
    dosPied: ['L5', ['sciatique', 'fibulaire']],
    bordPied: ['S1', ['sciatique', 'sural']],
    plante: ['S1', ['sciatique', 'tibial', 'tarse']],
    selle: ['S3', []],
  };
  const REFLEXES = {
    bicipital: ['C5', ['musculocutane']],
    styloradial: ['C6', ['radialHaut', 'radialBras']],
    tricipital: ['C7', ['radialHaut']],
    ulnopronateur: ['C8', ['avantBras']],
    rotulien: ['L4', ['femoral']],
    achilleen: ['S1', ['sciatique', 'tibial']],
  };
  // Une racine voisine aide : L3 commande aussi le quadriceps, L4 aussi le releveur du pied.
  const AUSSI = { genou: ['L3'], rotulien: ['L3'], releve: ['L4'] };
  const LOIN = ['releve', 'dehors', 'dedans', 'pointe', 'dosPied', 'bordPied', 'plante'];
  const PRES = ['epaule', 'coude', 'hanche', 'bassin'];

  // La commande d’un muscle, au-dessus de la moelle : elle vient de l’autre moitié du cerveau.
  const enHaut = (membre, s) => {
    const h = autre(s);
    return [
      `cortex.${membre}.${h}`,
      `capsule.${h}`,
      `pedoncule.${h}`,
      `pontMedian.${h}`,
      `pyramide.${h}`,
    ];
  };
  // Un faisceau de la moelle, de C2 jusqu’au segment donné, sans lui.
  const faisceau = (nom, s, jusqua) =>
    SEG.slice(0, rang(jusqua)).map((k) => `moelle.${k}.${nom}.${s}`);

  function examen(etapes) {
    const C = new Set(etapes),
      coupe = (l) => l.some((x) => C.has(x)),
      diffus = (x) => C.has(`diffus.${x}`),
      arrivee = (seg, nerfs, nom, s) => [
        ...[seg, ...(AUSSI[nom] ?? [])].map((x) => `racine.${x}.${s}`),
        ...nerfs.map((n) => `nerf.${n}.${s}`),
      ],
      e = {};
    for (const s of COTES) {
      const c = autre(s);
      for (const [m, [seg, nerfs, membre]] of Object.entries(MUSCLES)) {
        const haut = coupe([...enHaut(membre, s), ...faisceau('pyramidal', s, seg)]),
          bas =
            coupe([`moelle.${seg}.corne.${s}`, ...arrivee(seg, nerfs, m, s)]) ||
            diffus('racines') ||
            diffus('motoneurone') ||
            (diffus('longueur') && LOIN.includes(m)) ||
            (diffus('muscle') && PRES.includes(m));
        e[`force.${m}.${s}`] = bas ? 'fonte' : haut ? 'raide' : diffus('jonction') ? 'fatigue' : 0;
      }
      for (const [z, [seg, nerfs]] of Object.entries(PEAU)) {
        const loin = LOIN.includes(z),
          perdu =
            coupe(arrivee(seg, nerfs, z, s)) || diffus('ganglion') || (diffus('longueur') && loin),
          // Le bord du cerveau sent le bras, le milieu la jambe, le thalamus tout à la fois.
          fin = [
            `thalamus.${c}`,
            ...(rang(seg) < rang('T2') ? [`cortex.sensBras.${c}`] : []),
            ...(rang(seg) > rang('T12') ? [`cortex.sensJambe.${c}`] : []),
          ];
        // Le chaud et la piqûre croisent dans la moelle, à l’étage, par le centre.
        e[`chaud.${z}.${s}`] = +(
          perdu ||
          coupe([
            `moelle.${seg}.centre`,
            ...faisceau('spinothal', c, seg),
            `bulbeLateral.${c}`,
            ...fin,
          ])
        );
        // La position et la vibration montent du même côté et croisent dans le bulbe.
        e[`position.${z}.${s}`] = +(
          perdu ||
          (diffus('racines') && loin) ||
          coupe([
            ...faisceau('cordon', s, seg),
            `moelle.${seg}.cordon.${s}`,
            `pyramide.${c}`,
            ...fin,
          ])
        );
      }
      for (const [r, [seg, nerfs]] of Object.entries(REFLEXES)) {
        const arc =
            coupe([`moelle.${seg}.corne.${s}`, ...arrivee(seg, nerfs, r, s)]) ||
            diffus('racines') ||
            diffus('ganglion') ||
            (diffus('longueur') && r === 'achilleen'),
          libre =
            coupe([
              ...enHaut(rang(seg) < rang('T2') ? 'bras' : 'jambe', s),
              ...faisceau('pyramidal', s, seg),
            ]) || diffus('motoneurone');
        e[`reflexe.${r}.${s}`] = arc ? -1 : libre ? 1 : 0;
      }
      e[`babinski.${s}`] = +(
        (coupe([...enHaut('jambe', s), ...faisceau('pyramidal', s, 'S2')]) &&
          !coupe([`racine.S1.${s}`, `racine.L5.${s}`])) ||
        diffus('motoneurone')
      );
      // Le visage : le front reçoit les deux moitiés du cerveau, la bouche une seule, l’opposée.
      const septieme = coupe([`nerf.VII.${s}`, `pontMedian.${s}`]);
      e[`visage.bouche.${s}`] = +(
        septieme || coupe([`cortex.bras.${c}`, `capsule.${c}`, `pedoncule.${c}`])
      );
      e[`visage.front.${s}`] = +septieme;
      e[`visage.peau.${s}`] = +coupe([
        `bulbeLateral.${s}`,
        `cortex.sensBras.${c}`,
        `thalamus.${c}`,
      ]);
      e[`oeil.III.${s}`] = +coupe([`nerf.III.${s}`, `pedoncule.${s}`]);
      e[`oeil.Horner.${s}`] = +coupe([
        `bulbeLateral.${s}`,
        ...SEG.slice(0, 7).map((k) => `moelle.${k}.lateral.${s}`),
        `racine.T1.${s}`,
      ]);
      e[`oeil.fatigue.${s}`] = +diffus('jonction');
      e[`adresse.${s}`] = +coupe([`cervelet.${s}`, `bulbeLateral.${s}`]);
      e[`champ.${s}`] = +coupe([`optique.${c}`]);
    }
    e.voix = +(coupe(COTES.map((s) => `bulbeLateral.${s}`)) || diffus('jonction'));
    e.parole = +coupe(['langage']);
    e.neglige = +coupe(['attention']);
    return e;
  }

  // ---------- Les endroits où couper ----------
  const deux = (f) => COTES.flatMap(f);
  const TRANCHE = ['pyramidal', 'cordon', 'spinothal', 'corne'];
  // Une tranche de moelle : quelles parties, de quels côtés.
  const tranche = (k, parties, cotes = COTES) =>
    parties.flatMap((f) =>
      f === 'centre' ? [`moelle.${k}.centre`] : cotes.map((s) => `moelle.${k}.${f}.${s}`),
    );
  const section = (k) => [
    ...tranche(k, [...TRANCHE, 'centre']),
    ...(rang(k) < 7 ? tranche(k, ['lateral']) : []),
  ];
  const racines = (l, cotes = COTES) =>
    cotes.flatMap((s) => l.split(' ').map((r) => `racine.${r}.${s}`));
  const CAVITE = ['C5', 'C6', 'C7', 'C8', 'T1'];

  function coupes(id) {
    const [genre, a, b] = id.split('.');
    switch (genre) {
      case 'cortexBras':
        return [`cortex.bras.${a}`];
      case 'cortexJambe':
        return [`cortex.jambe.${a}`];
      case 'section':
        return section(a);
      case 'cone':
        return deux((s) => ['S1', 'S2', 'S3'].flatMap((k) => tranche(k, TRANCHE, [s]))).concat(
          tranche('S1', ['centre']),
          tranche('S2', ['centre']),
          tranche('S3', ['centre']),
        );
      case 'queue':
        return racines('L5 S1 S2 S3');
      case 'racinesBas':
        return racines('L2 L3 L4 L5 S1 S2 S3');
      case 'plexusBras':
        return racines('C5 C6 C7 C8 T1', [a]);
      case 'plexusJambe':
        return racines('L2 L3 L4 L5 S1 S2', [a]);
      case 'racine':
        return a === 'C8T1' ? racines('C8 T1', [b]) : [`racine.${a}.${b}`];
      case 'sylvien':
        return [
          `cortex.bras.${a}`,
          `cortex.sensBras.${a}`,
          `optique.${a}`,
          a === 'G' ? 'langage' : 'attention',
        ];
      case 'anterieure':
        return [`cortex.jambe.${a}`, `cortex.sensJambe.${a}`];
      case 'posterieure':
        return [`optique.${a}`];
      case 'bulbeMedian':
        return [`pyramide.${a}`];
      default: // nerf.fibulaire.G, capsule.D, thalamus.G, pontMedian.D, diffus.muscle…
        return [id];
    }
  }
  // La lésion peinte sur une tranche : « k » est la hauteur, « cou » une cavité étirée de C5 à T1.
  const peinte = (k, parties) =>
    (k === 'cou' ? CAVITE : [k]).flatMap((x) =>
      parties.map((p) => (p === 'centre' ? `moelle.${x}.centre` : `moelle.${x}.${p}`)),
    );

  return { examen, coupes, peinte, SEG, MUSCLES, PEAU, REFLEXES, COTES, autre };
})();
if (typeof module !== 'undefined') module.exports = LESION;
