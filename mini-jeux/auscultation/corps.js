'use strict';

// Les dessins : le corps du patient, la boucle du battement ou de la respiration, et l’organe qui explique.
// Tout est en SVG. Dans l’organe, « sys » ne se voit qu’en systole, « dia » qu’en diastole, « insp » et
// « exp » suivent la respiration : c’est le son du patient qui les allume.
const CORPS = (() => {
  // ---------- Le corps, 100 × 130 ----------
  const cotes = (f) => [40, 48, 56, 64, 72].map(f).join('');
  const peau =
    '<path class="peau" d="M40 1C41 12 41 19 38 24 32 29 17 30 10 36 3 42 1 56 0 74M60 1c-1 11-1 18 2 23 6 5 21 6 28 12 7 6 9 20 10 38M16 60c1 14 6 24 7 36 1 12-2 22-4 33M84 60c-1 14-6 24-7 36-1 12 2 22 4 33"/>';
  const vues = {
    face:
      peau +
      `<path class="os" d="M48 31C40 28 30 29 18 33M52 31c8-3 18-2 30 2M50 32v40M50 74C44 80 34 87 25 95M50 74c6 6 16 13 25 21M50 104a1 1 0 1 0 .1 0${cotes((y) => `M48 ${y}C38 ${y - 3} 27 ${y} 20 ${y + 9}M52 ${y}c10-3 21 0 28 9`)}"/>` +
      '<text x="-3" y="86">droite</text><text x="103" y="86" text-anchor="end">gauche</text>',
    dos:
      peau +
      `<path class="os" d="M50 24v80M26 36c6-2 12 1 15 6 1 8-1 17-6 24-6-6-10-18-9-30M74 36c-6-2-12 1-15 6-1 8 1 17 6 24 6-6 10-18 9-30${cotes((y) => `M48 ${y + 12}c-10-1-20 2-27 9M52 ${y + 12}c10-1 20 2 27 9`)}"/>` +
      '<text x="-3" y="86">gauche</text><text x="103" y="86" text-anchor="end">droite</text><text x="50" y="126" text-anchor="middle">de dos</text>',
  };

  // ---------- La boucle : un tour, un cycle ----------
  const TAU = 2 * Math.PI;
  // Un angle en tours, 0 en haut, dans le sens des aiguilles d’une montre.
  const point = (tour, r) => [100 + r * Math.sin(TAU * tour), 100 - r * Math.cos(TAU * tour)];
  const n2 = (x) => x.toFixed(2);
  function secteur(de, a, r1 = 52, r2 = 84) {
    if (a - de >= 0.9999) a = de + 0.9999;
    const grand = a - de > 0.5 ? 1 : 0,
      [x1, y1] = point(de, r2),
      [x2, y2] = point(a, r2),
      [x3, y3] = point(a, r1),
      [x4, y4] = point(de, r1);
    return `M${n2(x1)} ${n2(y1)}A${r2} ${r2} 0 ${grand} 1 ${n2(x2)} ${n2(y2)}L${n2(x3)} ${n2(y3)}A${r1} ${r1} 0 ${grand} 0 ${n2(x4)} ${n2(y4)}Z`;
  }
  const trait = (tour, r1, r2) => {
    const [a, b] = point(tour, r1),
      [c, d] = point(tour, r2);
    return `M${n2(a)} ${n2(b)}L${n2(c)} ${n2(d)}`;
  };
  // Le bruit anormal, en peigne : une dent par direction, aussi longue que le bruit est fort.
  const peigne = (forces) =>
    forces
      .map((f, i) =>
        f > 0.06
          ? trait(i / forces.length, 68 - 15 * Math.min(1, f), 68 + 15 * Math.min(1, f))
          : '',
      )
      .join('');

  // ---------- Le cœur, 200 × 190 : la droite du patient à gauche ----------
  const tuyau = (d, genre, l = 13) =>
    `<path class="bord" style="stroke-width:${l + 4}" d="${d}"/><path class="${genre}" style="stroke-width:${l}" d="${d}"/>`;
  const AORTE = 'M112 114Q109 88 95 66 86 50 92 34 102 12 134 12 186 12 188 52V178',
    PULMONAIRE = 'M82 114Q84 84 104 62 115 52 113 45L142 36';
  // Une valve entre x0 et x1, à la hauteur y : fermée dans un temps, ouverte dans l’autre (sens = 1 vers le bas).
  function valve(x0, x1, y, ouvre, sens, etat = '') {
    const m = (x0 + x1) / 2,
      p = 9 * sens,
      malade = etat ? ' malade' : '',
      fermee =
        {
          fuit: `M${x0} ${y}L${m - 3.5} ${y - p * 0.35}M${x1} ${y}L${m + 3.5} ${y - p * 0.35}`,
          bascule: `M${x0} ${y}Q${m - 5} ${y - p * 1.7} ${m - 1} ${y - p * 0.6}M${x1} ${y}Q${m + 5} ${y - p * 1.7} ${m + 2} ${y - p * 0.6}`,
        }[etat] ?? `M${x0} ${y}L${m} ${y - p * 0.35} ${x1} ${y}`,
      ouverte = /serree|figee/.test(etat)
        ? `M${x0} ${y}L${m - 2} ${y + p * 0.8}M${x1} ${y}L${m + 2} ${y + p * 0.8}`
        : `M${x0} ${y}L${x0 + 1.5} ${y + p}M${x1} ${y}L${x1 - 1.5} ${y + p}`,
      autre = ouvre === 'sys' ? 'dia' : 'sys';
    if (etat === 'figee') return `<path class="valve malade" d="${ouverte}"/>`;
    return `<path class="valve ${ouvre}${malade}" d="${ouverte}"/><path class="valve ${autre}${malade}" d="${fermee}"/>`;
  }
  const JETS = {
    ao: ['sys', 'M108 142Q113 120 108 96L98 72M99 84l-1-12 9 8M106 92l-6-6M113 92l-2-9'],
    aoRecul: ['dia', 'M101 78Q110 98 112 118L122 150M113 146l9 4 2-10M112 118l-4 20M113 118l22 16'],
    mi: ['sys', 'M140 140 143 108 146 74M138 82l8-8 6 9M143 108l-12-20M143 108l17-16'],
    miGros: [
      'sys',
      'M138 146 143 108 147 68M137 78l10-10 8 11M143 108l-16-26M143 108l21-20M143 108l-8-32',
    ],
    miEntre: ['dia', 'M144 82V112L138 152M133 142l5 10 8-7'],
    tr: ['sys', 'M60 140 55 108 52 74M44 83l8-9 7 8M55 108l-14-18M55 108l12-18'],
    pu: ['sys', 'M84 144Q80 122 84 98L98 72M87 78l11-6 0 12M82 104l-8-10M85 96l4-14'],
    puForte: ['sys', 'M82 144Q80 120 84 96L100 68M88 76l12-8 1 14'],
    trouV: ['sys', 'M132 140H74M84 132l-10 8 10 8M100 140l-14-14M100 140l-14 14'],
    trouA: ['toujours', 'M134 86H62M72 78l-10 8 10 8'],
    canal: ['toujours', 'M136 17 124 44 112 62M110 51l2 11 10-5'],
    coa: ['sys', 'M188 40V96M181 86l7 10 7-10M188 64l-6 14M188 64l6 14'],
    normal: [
      'sys',
      'M112 146Q113 120 108 96L98 72M96 83l2-11 10 6M78 144Q80 120 84 96L100 68M88 76l12-8 1 13',
    ],
    entree: ['dia', 'M144 84V112L138 150M133 140l5 10 8-7M54 84V112L60 148M53 141l7 7 6-9'],
  };
  const jet = (nom, sain) => {
    const [quand, d] = JETS[nom];
    return `<path class="${sain ? 'flux' : 'jet'} ${quand}" d="${d}"/>`;
  };
  function coeur({
    valves = {},
    jets = [],
    flux = [],
    plus = '',
    dessous = '',
    efface = '',
    legende = '',
  }) {
    const { ao, mi, tr, pu } = valves;
    return `<g class="coeur">
<path class="muscle" d="M18 88Q16 52 50 48H152Q186 52 184 90 180 152 128 188 110 192 96 182 38 176 24 128Z"/>${dessous}
<path class="veine" d="M97 62V112H40Q24 104 26 84 28 62 52 58 80 52 97 62Z"/>
<path class="artere" d="M101 62V112H160Q176 104 174 84 172 62 148 58 120 52 101 62Z"/>
<path class="veine" d="M94 116 104 170Q70 172 48 148 36 134 36 116Z"/>
<path class="artere" d="M106 116 112 174Q116 182 128 176 160 158 164 116Z"/>
<g class="${efface}">${tuyau(AORTE, 'artereT')}${tuyau(PULMONAIRE, 'veineT')}</g>
<path class="passage" d="M44 114h20M134 114h20"/>
${valve(44, 64, 114, 'dia', 1, tr)}${valve(134, 154, 114, 'dia', 1, mi)}${valve(75, 89, 113, 'sys', -1, pu)}${valve(105, 119, 113, 'sys', -1, ao)}
${plus}${flux.map((n) => jet(n, true)).join('')}${jets.map((n) => jet(n)).join('')}</g>${legender(legende)}`;
  }
  const legender = (t) =>
    t ? `<text class="legende" x="100" y="207" text-anchor="middle">${t}</text>` : '';
  const arcs = (x, y, quand, ...r) =>
    `<path class="onde ${quand}" d="${r.map((v) => `M${x - v} ${y - v * 0.2}Q${x} ${y + v * 0.9} ${x + v} ${y - v * 0.2}`).join('')}"/>`;
  const rape = 'M16 92l7-6-5-9 8-5-3-10 10-3M184 96l-7 7 4 9-8 6 1 10-10 4 0 11-10 2-2 10-10 1';

  // ---------- Les poumons, 200 × 190, vus de face ----------
  const DROIT = 'M88 48Q58 34 42 74 24 118 26 164 56 152 86 164 94 110 88 48Z',
    GAUCHE =
      'M112 48Q142 34 158 74 176 118 174 164 146 152 120 164 118 146 128 132 108 116 112 48Z',
    BRONCHES = 'M100 62 74 84M100 62l26 22',
    PETITES =
      'M74 84 54 74M74 84l-24 20M74 84l-6 28-18 20M68 112l6 26M126 84l20-10M126 84l24 20M126 84l8 28 18 20M134 112l-4 26';
  const cache = (id, d) => `<clipPath id="${id}"><path d="${d}"/></clipPath>`;
  const zones = { sommet: [36, 50], milieu: [84, 44], base: [122, 50] };
  // « D » et « G » : la droite et la gauche du patient, comme dans cas.js.
  const cotesDe = (a) =>
    ({ tout: ['D', 'G'], bases: ['D', 'G'], droite: ['D'], gauche: ['G'] })[a] ?? [a.at(-1)];
  function zoneDe(a) {
    if (a === 'tout' || a === 'droite' || a === 'gauche') return [30, 150];
    return zones[a === 'bases' ? 'base' : a.slice(0, -1)];
  }
  const grain = (r, x0, x1, y0, h, n, f) =>
    Array.from({ length: n }, () => f(x0 + (x1 - x0) * r(), y0 + h * r(), r())).join('');
  function poumons({
    atteint = '',
    lesion = '',
    bronches = '',
    petites = '',
    plus = '',
    retracte,
    calme,
    legende = '',
  }) {
    const r = SONS.alea(4),
      [y0, h] = atteint ? zoneDe(atteint) : [0, 0];
    let dans = '';
    for (const c of atteint ? cotesDe(atteint) : []) {
      const [x0, x1] = c === 'D' ? [24, 92] : [108, 176];
      const motif = {
        plein: `<rect class="plein" x="${x0}" y="${y0}" width="${x1 - x0}" height="${h}"/>${grain(r, x0, x1, y0, h, 26, (x, y) => `<circle class="pus" cx="${n2(x)}" cy="${n2(y)}" r="3"/>`)}`,
        eau: grain(
          r,
          x0,
          x1,
          y0 - 8,
          h + 8,
          34,
          (x, y, v) => `<circle class="eau" cx="${n2(x)}" cy="${n2(y)}" r="${n2(1.6 + 2.4 * v)}"/>`,
        ),
        filet: `<path class="filet" d="${grain(r, x0, x1, y0, h, 34, (x, y, v) => `M${n2(x)} ${n2(y)}l${n2(10 * v - 5)} 8 9-3`)}"/>`,
        bulles: grain(
          r,
          x0,
          x1,
          y0,
          h,
          20,
          (x, y) => `<circle class="bulle insp" cx="${n2(x)}" cy="${n2(y)}" r="2.6"/>`,
        ),
      }[lesion];
      if (motif) dans += `<g clip-path="url(#p${c})">${motif}</g>`;
    }
    const seul = retracte && cotesDe(atteint)[0];
    const lobe = (c, d) =>
      seul === c
        ? `<path class="plevre" d="${d}"/><path class="poumon malade" transform="translate(${c === 'D' ? 48 : 58} 52) scale(.46)" d="${d}"/>`
        : `<path class="poumon" d="${d}"/>`;
    return `<defs>${cache('pD', DROIT)}${cache('pG', GAUCHE)}</defs>
<g class="${calme ? '' : 'air'}">${lobe('D', DROIT)}${lobe('G', GAUCHE)}${dans}
<path class="petites ${petites}" d="${PETITES}"/></g>
<path class="bronche" d="M100 6V62M${BRONCHES.slice(1)}"/><path class="lumiere ${bronches}" d="M100 6V62M${BRONCHES.slice(1)}"/>${plus}${legender(legende)}`;
  }
  const liquide = (c) =>
    `<path class="liquide" d="${c === 'D' ? 'M29 128Q50 150 91 140 92 154 86 168 56 156 24 170 25 146 29 128Z' : 'M171 128Q150 150 118 140 116 154 118 168 146 156 176 170 175 146 171 128Z'}"/>`;
  const pince = (x, y) =>
    `<path class="pince" d="M${x - 9} ${y - 9}Q${x - 1} ${y} ${x - 9} ${y + 9}M${x + 9} ${y - 9}Q${x + 1} ${y} ${x + 9} ${y + 9}"/>`;
  const ondesAir = (x, y, quand) =>
    `<path class="onde ${quand}" d="M${x} ${y - 7}q5 7 0 14M${x + 7} ${y - 11}q8 11 0 22M${x + 14} ${y - 15}q11 15 0 30"/>`;
  const bouchons = (l) =>
    l.map(([x, y, r = 5]) => `<circle class="mucus" cx="${x}" cy="${y}" r="${r}"/>`).join('');

  // ---------- Le cou et le ventre ----------
  const cou = (dedans, legende) =>
    `<path class="contourCou" d="M50 6Q54 70 44 112 30 134 4 142M150 6Q146 70 156 112 170 134 196 142"/>${dedans}${legender(legende)}`;
  const TRACHEE = '<path class="bronche" d="M100 40V186"/><path class="lumiere" d="M100 40V186"/>';
  const ANSES =
    'M40 40H150Q166 40 166 56T150 72H56Q40 72 40 88T56 104H150Q166 104 166 120T150 136H56Q40 136 40 152T56 168H150';

  // ---------- Un dessin par notion ----------
  const FLUX = ['normal', 'entree'];
  const dessins = {
    systole: () => coeur({ valves: {}, flux: ['normal'], legende: 'Systole : le cœur se vide' }),
    diastole: () => coeur({ flux: ['entree'], legende: 'Diastole : le cœur se remplit' }),
    b1: () =>
      coeur({
        plus: '<path class="claque sys" d="M42 114h24M132 114h24"/>',
        legende: 'Mitrale et tricuspide',
      }),
    b2: () =>
      coeur({
        plus: '<path class="claque dia" d="M73 114h18M103 114h18"/>',
        legende: 'Aortique et pulmonaire',
      }),
    coeurNormal: () => coeur({ flux: FLUX }),
    fa: () =>
      coeur({
        flux: ['normal'],
        plus: `<path class="onde toujours" d="M36 76l7 8 7-9 8 9 7-10 8 9 7-8M116 76l7 8 7-9 8 9 7-10 8 9 7-8M40 94l7-7 8 9 7-9 8 8 7-8M120 94l7-7 8 9 7-9 8 8 7-8"/>`,
        legende: 'Les oreillettes frémissent',
      }),
    ra: () => coeur({ valves: { ao: 'serree' }, jets: ['ao'], legende: 'Valve aortique serrée' }),
    raSerre: () =>
      coeur({ valves: { ao: 'figee' }, jets: ['ao'], legende: 'Valve aortique figée' }),
    im: () => coeur({ valves: { mi: 'fuit' }, jets: ['mi'], legende: 'Valve mitrale qui fuit' }),
    imSevere: () =>
      coeur({
        valves: { mi: 'fuit' },
        jets: ['miGros'],
        plus: arcs(132, 150, 'dia', 8, 15, 22),
        legende: 'Grosse fuite mitrale',
      }),
    ia: () =>
      coeur({ valves: { ao: 'fuit' }, jets: ['aoRecul'], legende: 'Valve aortique qui fuit' }),
    rm: () =>
      coeur({ valves: { mi: 'serree' }, jets: ['miEntre'], legende: 'Valve mitrale serrée' }),
    prolapsus: () =>
      coeur({ valves: { mi: 'bascule' }, jets: ['mi'], legende: 'Valve mitrale qui bascule' }),
    it: () => coeur({ valves: { tr: 'fuit' }, jets: ['tr'], legende: 'Valve tricuspide qui fuit' }),
    cmo: () =>
      coeur({
        jets: ['ao'],
        plus: '<path class="epais" d="M100 117 111 172Q120 168 119 146 118 126 107 117Z"/>',
        legende: 'Septum trop épais',
      }),
    b3: () =>
      coeur({
        flux: ['entree'],
        plus: arcs(134, 146, 'dia', 8, 15, 22),
        legende: 'Ventricule trop plein',
      }),
    b4: () =>
      coeur({
        dessous: '<path class="epais" d="M99 113 106 176Q114 190 130 184 170 162 172 113Z"/>',
        flux: ['entree'],
        plus: '<path class="claque dia" d="M112 70Q136 58 164 70"/>',
        legende: 'Ventricule raide',
      }),
    htp: () =>
      coeur({
        valves: { pu: 'claque' },
        plus: '<path class="claque dia" d="M73 114h18"/><path class="jet toujours" d="M90 84l-8-6M100 70l-8-8M111 58l-10-4"/>',
        legende: 'Pression pulmonaire haute',
      }),
    prothese: () =>
      coeur({
        plus: '<path class="metal" d="M103 113h18"/><path class="metalMobile sys" d="M108 113l3-10M116 113l-3-10"/><path class="metalMobile dia" d="M106 111h12"/>',
        legende: 'Prothèse aortique',
      }),
    frottement: () =>
      coeur({
        flux: FLUX,
        plus: `<path class="rape toujours" d="${rape}"/>`,
        legende: 'Péricarde enflammé',
      }),
    innocent: () => coeur({ flux: FLUX, legende: 'Cœur normal' }),
    civ: () =>
      coeur({
        plus: '<path class="passage" d="M93 140h18"/>',
        jets: ['trouV'],
        legende: 'Trou entre les ventricules',
      }),
    cia: () =>
      coeur({
        efface: 'efface',
        plus: '<path class="passage" d="M90 86h18"/>',
        jets: ['trouA'],
        legende: 'Trou entre les oreillettes',
      }),
    canal: () =>
      coeur({
        plus: tuyau('M134 17 122 42', 'artereT malade', 7),
        jets: ['canal'],
        legende: 'Canal resté ouvert',
      }),
    rp: () => coeur({ valves: { pu: 'serree' }, jets: ['pu'], legende: 'Valve pulmonaire serrée' }),
    coarctation: () => coeur({ plus: pince(188, 58), jets: ['coa'], legende: 'Aorte pincée' }),
    endocardite: () =>
      coeur({
        valves: { ao: 'fuit' },
        jets: ['aoRecul'],
        plus: '<circle class="mucus" cx="108" cy="111" r="4"/><circle class="mucus" cx="116" cy="112" r="3"/>',
        legende: 'Végétations sur la valve',
      }),

    murmure: () => poumons({ plus: ondesAir(108, 34, 'insp') }),
    crepitants: (c) =>
      poumons({ atteint: c.atteint, lesion: 'bulles', legende: 'Alvéoles qui se rouvrent' }),
    ronchi: () =>
      poumons({
        plus: bouchons([
          [100, 40],
          [96, 56],
          [84, 76],
          [116, 76],
          [74, 86, 4],
        ]),
        legende: 'Sécrétions dans les grosses bronches',
      }),
    sibilants: () =>
      poumons({
        petites: 'serrees',
        plus: ondesAir(36, 104, 'exp') + ondesAir(150, 104, 'exp'),
        legende: 'Bronches serrées',
      }),
    frottementPleural: (c) =>
      poumons({
        plus: `<path class="rape toujours" d="${c.atteint === 'baseD' ? 'M30 122l6 5-7 6 6 6-8 6 6 6-7 7M34 158l7-6 6 7 7-7 7 6 7-6' : 'M170 122l-6 5 7 6-6 6 8 6-6 6 7 7M166 158l-7-6-6 7-7-7-7 6-7-6'}"/>`,
        legende: 'Plèvres enflammées',
      }),
    pneumonie: (c) => poumons({ atteint: c.atteint, lesion: 'plein', legende: 'Alvéoles pleines' }),
    epanchement: (c) =>
      poumons({ plus: liquide(c.atteint.at(-1)), legende: 'Liquide dans la plèvre' }),
    pneumothorax: (c) =>
      poumons({ atteint: c.atteint, retracte: true, legende: 'Air dans la plèvre' }),
    oap: () => poumons({ atteint: 'bases', lesion: 'eau', legende: 'Alvéoles inondées' }),
    fibrose: () => poumons({ atteint: 'bases', lesion: 'filet', legende: 'Alvéoles raidies' }),
    asthme: () => dessins.sibilants(),
    silence: () =>
      poumons({ petites: 'serrees bouchees', calme: true, legende: 'L’air ne passe presque plus' }),
    stridor: () =>
      poumons({ plus: pince(100, 18) + ondesAir(112, 18, 'insp'), legende: 'Larynx rétréci' }),
    cornage: () =>
      poumons({
        plus: pince(100, 32) + ondesAir(112, 32, 'insp'),
        legende: 'Larynx ou trachée rétrécis',
      }),
    corpsEtranger: (c) => {
      const d = c.atteint === 'droite';
      return poumons({
        plus:
          `<ellipse class="objet" cx="${d ? 82 : 118}" cy="77" rx="7" ry="5" transform="rotate(${d ? -40 : 40} ${d ? 82 : 118} 77)"/>` +
          ondesAir(d ? 36 : 146, 96, 'exp'),
        legende: 'Objet dans une bronche',
      });
    },
    bronchiolite: () =>
      poumons({
        petites: 'serrees',
        plus: bouchons([
          [54, 74, 3],
          [50, 104, 3],
          [50, 132, 3],
          [74, 138, 3],
          [146, 74, 3],
          [150, 104, 3],
          [152, 132, 3],
          [130, 138, 3],
        ]),
        legende: 'Petites bronches encombrées',
      }),

    carotide: (c) => {
      const g = c.souffles[0].ou === 'carotideG',
        v = tuyau('M72 188V118Q70 96 58 40M72 122Q82 96 86 40', 'artereT', 9),
        p = tuyau('M128 188V118Q130 96 142 40M128 122Q118 96 114 40', 'artereT', 9),
        x = g ? 128 : 72;
      return cou(
        `${v}${p}${pince(x, 120)}<path class="jet sys" d="M${x} 164V104M${x - 7} 114l7-10 7 10"/>`,
        'Carotide rétrécie',
      );
    },
    goitre: () =>
      cou(
        `${TRACHEE}<path class="thyroide" d="M94 116Q92 72 70 64 46 78 58 118 66 140 86 136 94 128 94 118H106Q106 128 114 136 134 140 142 118 154 78 130 64 108 72 106 116Z"/><path class="jet sys" d="M62 164 70 132M62 140l8-8 5 9M138 164l-8-32M125 141l5-9 8 8"/>`,
        'Thyroïde gorgée de sang',
      ),
    renale: () =>
      `${tuyau('M118 6V186', 'artereT', 14)}${tuyau('M112 84Q92 86 76 92', 'artereT', 8)}<path class="rein" d="M72 92Q74 78 62 66 40 54 26 82 18 112 34 132 54 146 68 124 72 112 66 102 66 96 72 92Z"/>${pince(94, 87)}<path class="jet sys" d="M110 84 78 92M88 82l-10 10 13 4"/>${legender('Artère du rein rétrécie')}`,
    ileus: () =>
      `<path class="bord" style="stroke-width:26" d="${ANSES}"/><path class="anse" d="${ANSES}"/>${legender('Intestin immobile')}`,
    corpsNormal: () =>
      `<path class="bord" style="stroke-width:20" d="${ANSES}"/><path class="anse vive" d="${ANSES}"/>`,
  };
  dessins.rythmeNormal = dessins.bradycardie = dessins.tachycardie = dessins.coeurNormal;
  return { vues, secteur, trait, peigne, point, dessins };
})();
if (typeof module !== 'undefined') module.exports = CORPS;
