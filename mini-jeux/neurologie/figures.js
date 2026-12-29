'use strict';

// Les dessins de La lésion, en SVG : trois patients (le corps entier, un bras, une jambe) et six cartes où
// l’on coupe. Un patient se dessine à partir de son examen (lesion.js) : FIGURES.patient(genre, côté, examen,
// vu) ne montre que les signes déjà cherchés.
//
// Couleurs : force en orange, piqûre et chaud en bleu, vibration en rose, réflexes en jaune. Le vert et le
// rouge restent réservés à juste et faux.
//
// Un bras et une jambe se dessinent pour le côté gauche ; le droit est le même dessin retourné.
const FIGURES = (() => {
  const COTES = LESION.COTES,
    signe = (s) => (s === 'G' ? 1 : -1); // la gauche du patient est à droite de l’image
  const L = (p) => `M${p.map(([x, y]) => `${x.toFixed(1)} ${y.toFixed(1)}`).join('L')}`;
  const trait = (p, w, classe, plus = '') =>
    `<path class="${classe}" d="${L(p)}" stroke-width="${w}" ${plus}/>`;
  function courbe(p, w, classe) {
    let d = `M${p[0].map((v) => v.toFixed(1))}`;
    for (let i = 1; i < p.length; i++) {
      const [a, b] = [p[i - 1], p[i]],
        m = i < p.length - 1 ? [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2] : b;
      d += `Q${a.map((v) => v.toFixed(1))} ${m.map((v) => v.toFixed(1))}`;
    }
    return `<path class="${classe}" d="${d}" stroke-width="${w}"/>`;
  }
  // Une étiquette reste lisible dans un dessin retourné.
  const mot = (x, y, texte, classe = '', retourne = false) =>
    `<text class="${classe}" x="${retourne ? -x : x}" y="${y}"${retourne ? ' transform="scale(-1 1)"' : ''}>${texte}</text>`;
  const groupe = (nom, x, y, dedans) =>
    `<g class="joint" data-joint="${nom}" style="transform-origin:${x}px ${y}px">${dedans}</g>`;

  // ---------- Petites marques ----------
  // Un réflexe se note comme au lit du malade : 0, +, +++.
  function reflexe(x, y, v, retourne) {
    const t = v < 0 ? '0' : v > 0 ? '+++' : '+',
      l = v > 0 ? 15 : 9;
    return `<g class="reflexe ${v ? 'signe' : ''}"><rect x="${x - l / 2}" y="${y - 4}" width="${l}" height="8" rx="4"/>${mot(x, y + 2.6, t, '', retourne)}</g>`;
  }
  // Une flèche dans une pastille : le mouvement demandé. Pleine quand le muscle ne répond pas.
  function fleche(x, y, angle, v, mal) {
    return `<g class="geste ${v ? 'signe' : ''} ${mal ? 'fatigue' : ''}" transform="translate(${x} ${y})"><circle r="6.4"/><path transform="rotate(${angle})" d="M-3.4 0H3M.4-2.8 3.4 0 .4 2.8"/>${v ? '<path class="non" d="M-4.6 4.6 4.6-4.6"/>' : ''}</g>`;
  }
  const point = (x, y) => `<circle class="normal" cx="${x}" cy="${y}" r="1.5"/>`;

  // ---------- Le corps entier (110 × 200, grosse tête, grandes mains : là où sont les signes) ----------
  const DOIGTS = [
    [47.6, 108.5, 'pouce'],
    [46.2, 119.5, 'majeur'],
    [42.6, 122, 'majeur'],
    [39.2, 121.2, 'petit'],
    [36.2, 118.2, 'petit'],
  ];
  const ORTEILS = [
    [9.6, 191, 2.7],
    [13.6, 191.6, 2],
    [16.8, 190.9, 1.8],
    [19.5, 189.4, 1.6],
    [21.6, 187.2, 1.5],
  ];
  const TRONC = 'M41 60Q60 51 79 60Q75.6 84 75.6 104Q74 112 60 112Q46 112 44.4 104Q44.4 84 41 60Z';
  const HAUT_BANDE = 62.5,
    BANDE = 3.9; // une bande de peau par segment, de T2 à T12
  const BANDES = LESION.SEG.filter((x) => /^T([2-9]|1\d)$/.test(x)).map((x) => x.toLowerCase());

  function corps(_, e, vu, o = {}) {
    const f = (m, s) => (vu(`force.${m}.${s}`) && e[`force.${m}.${s}`]) || 0,
      a = (k) => (vu(k) && e[k]) || 0,
      mince = (l, s) => (o.mince !== false && l.some((m) => f(m, s) === 'fonte') ? 0.66 : 1);
    let peau = '',
      dessus = '';
    // Une partie du corps : sa forme, ce qui ne bouge plus, ce qui ne sent plus.
    const X = (s, dx) => 60 + signe(s) * dx,
      P = (s, l) => l.map(([x, y]) => [X(s, x), y]);
    function segment(s, l, w, muscles, zones) {
      const k = mince(muscles, s),
        p = P(s, l);
      let r = trait(p, w * k + 1.4, 'bord') + trait(p, w * k, 'peau');
      const v = muscles.map((m) => f(m, s)).find(Boolean);
      if (v) r += trait(p, w * k - 1.6, `force ${v}`);
      for (const [z, q, large] of zones)
        r += zone(z, s, trait(P(s, q ?? l), (large ?? w) * k, '%'));
      return r;
    }
    function zone(z, s, forme) {
      return (
        (a(`chaud.${z}.${s}`) ? forme.replace('%', 'piqure') : '') +
        (a(`position.${z}.${s}`) ? forme.replace('%', 'vibration') : '')
      );
    }
    const bras = (s) => {
      const main = () => {
        const faible = ['serrer', 'ecarter', 'pouce'].map((m) => f(m, s)).find(Boolean),
          k = mince(['serrer', 'ecarter', 'pouce'], s),
          paume = P(s, [
            [39.6, 108],
            [40.8, 112],
          ]);
        let bord = trait(paume, 10 * k + 1.4, 'bord'),
          chair = trait(paume, 10 * k, 'peau'),
          plus = faible ? trait(paume, 8 * k, `force ${faible}`) : '';
        for (const [x, y, z] of DOIGTS) {
          const d = P(s, [
            [40.8, 111],
            [x, y],
          ]);
          bord += trait(d, 3.4 * k + 1.4, 'bord');
          chair += trait(d, 3.4 * k, 'peau');
          if (faible) plus += trait(d, 2.4 * k, `force ${faible}`);
          const nom = { pouce: 'poucePaume', majeur: 'majeurPaume', petit: 'petitDoigt' }[z];
          plus += zone(nom, s, trait(d, 3.4 * k, '%'));
        }
        plus += zone('majeurPaume', s, trait(paume, 8 * k, '%'));
        if (a(`adresse.${s}`))
          plus += `<path class="tremble signe" d="M${X(s, s === 'D' ? 51 : 33)} 131l3-4 3 5 3-5 3 5 3-5 3 4"/>`;
        return bord + chair + plus;
      };
      const avant = [
          [31.6, 87],
          [37.6, 103],
        ],
        haut = [
          [22.6, 64],
          [30.4, 83.5],
        ];
      return groupe(
        `bras.${s}`,
        X(s, 21),
        62,
        segment(
          s,
          haut,
          9.4,
          ['coude', 'triceps'],
          [
            [
              'epaule',
              [
                [24.4, 62.6],
                [30.6, 78],
              ],
              5,
            ],
            [
              't2',
              [
                [20.6, 67],
                [28, 84.5],
              ],
              4.4,
            ],
          ],
        ) +
          segment(
            s,
            [
              [20.6, 61.4],
              [23.8, 67.4],
            ],
            10.4,
            ['epaule'],
            [
              [
                'epaule',
                [
                  [22.8, 60.6],
                  [26.2, 67],
                ],
                7,
              ],
            ],
          ) +
          groupe(
            `coude.${s}`,
            X(s, 31),
            85.5,
            segment(
              s,
              avant,
              7.8,
              ['poignet', 'doigtsLeve'],
              [
                [
                  'avantBrasDehors',
                  [
                    [33.4, 86.2],
                    [39.4, 102.2],
                  ],
                  4,
                ],
                [
                  'avantBrasDedans',
                  [
                    [29.8, 87.8],
                    [35.8, 103.8],
                  ],
                  4,
                ],
              ],
            ) + groupe(`main.${s}`, X(s, 38), 105, main()),
          ),
      );
    };
    const jambe = (s) => {
      const pied = () => {
        const v = ['pointe'].map((m) => f(m, s)).find(Boolean),
          l = P(s, [
            [10.6, 178],
            [14.4, 186],
          ]),
          leve = a(`babinski.${s}`);
        let bord = trait(l, 11.4, 'bord'),
          chair = trait(l, 10, 'peau'),
          plus = v ? trait(l, 8, `force ${v}`) : '';
        ORTEILS.forEach(([x, y, r], i) => {
          const haut = leve && !i ? 4.6 : 0;
          bord += `<circle class="bordRond" cx="${X(s, x)}" cy="${y - haut}" r="${r + 0.7}"/>`;
          chair += `<circle class="rond ${haut ? 'orteil' : ''}" cx="${X(s, x)}" cy="${y - haut}" r="${r}"/>`;
          plus += zone(
            i > 2 ? 'bordPied' : 'dosPied',
            s,
            `<circle class="% rempli" cx="${X(s, x)}" cy="${y - haut}" r="${r}"/>`,
          );
        });
        plus += zone(
          'dosPied',
          s,
          trait(
            P(s, [
              [9.6, 177],
              [12.6, 186.4],
            ]),
            6.4,
            '%',
          ),
        );
        plus += zone(
          'bordPied',
          s,
          trait(
            P(s, [
              [14.4, 178.4],
              [18.6, 185],
            ]),
            4.4,
            '%',
          ),
        );
        return bord + chair + plus;
      };
      const mollet = ['releve', 'dehors', 'dedans'];
      return groupe(
        `jambe.${s}`,
        X(s, 8),
        108,
        segment(
          s,
          [
            [8, 111],
            [9.6, 139],
          ],
          13.6,
          ['hanche', 'genou'],
          [
            [
              'aine',
              [
                [8, 108],
                [8.2, 112],
              ],
              12,
            ],
            [
              'cuisseDehors',
              [
                [12.4, 116],
                [13.2, 138],
              ],
              5.6,
            ],
            [
              'cuisseDevant',
              [
                [6.2, 116],
                [7, 139],
              ],
              8,
            ],
          ],
        ) +
          groupe(
            `mollet.${s}`,
            X(s, 9.8),
            142,
            segment(
              s,
              [
                [9.9, 145],
                [10.4, 172],
              ],
              10.4,
              mollet,
              [
                [
                  'jambeDedans',
                  [
                    [7.6, 144],
                    [8.2, 172],
                  ],
                  5,
                ],
                [
                  'jambeDehors',
                  [
                    [12.6, 144],
                    [13, 172],
                  ],
                  5,
                ],
              ],
            ) + groupe(`pied.${s}`, X(s, 10.6), 175, pied()),
          ),
      );
    };
    for (const s of COTES) peau += jambe(s);
    // Le tronc, bande par bande, et la selle.
    let bandes = '';
    for (const s of COTES) {
      const x = s === 'G' ? 60 : 38;
      BANDES.forEach((z, i) => {
        bandes += zone(
          z,
          s,
          `<rect class="% rempli" x="${x}" y="${HAUT_BANDE + i * BANDE - (i ? 0 : 3)}" width="22" height="${BANDE + (i ? 0 : 3)}"/>`,
        );
      });
      bandes += zone('cou', s, `<rect class="% rempli" x="${x}" y="50" width="22" height="9.5"/>`);
      bandes += zone(
        'aine',
        s,
        `<rect class="% rempli" x="${x}" y="105.4" width="22" height="7"/>`,
      );
      bandes += zone(
        'selle',
        s,
        `<path class="% rempli" d="M60 105h${signe(s) * 6.4}q-1 9${signe(s) > 0 ? '-' : ' '}6.4 13z"/>`,
      );
    }
    peau += `<path class="cou bord" d="M60 46V60" stroke-width="12.4"/><path class="troncBord" d="${TRONC}"/><path class="cou peau" d="M60 46V60" stroke-width="11"/><g clip-path="url(#dansTronc)">${bandes}</g>`;
    peau += `<g class="reperes"><circle cx="51" cy="${HAUT_BANDE + 2.5 * BANDE}" r="1.3"/><circle cx="69" cy="${HAUT_BANDE + 2.5 * BANDE}" r="1.3"/><path d="M60 ${HAUT_BANDE + 8.1 * BANDE}v1.8"/></g>`;
    for (const s of COTES) peau += bras(s);
    peau += tete(e, a, vu);
    // Les réflexes, par-dessus.
    for (const s of COTES) {
      const marque = (r, dx, y) => {
        if (vu(`reflexe.${r}.${s}`)) dessus += reflexe(X(s, dx), y, e[`reflexe.${r}.${s}`]);
      };
      marque('bicipital', 23, 78);
      marque('tricipital', 40, 85);
      marque('rotulien', 10, 141.5);
      marque('achilleen', 14, 174.5);
      if (vu(`babinski.${s}`) && !e[`babinski.${s}`]) dessus += point(X(s, 9.6), 195.6);
    }
    return peau + dessus;
  }

  // Le visage : mêmes yeux et même bouche pour tous, seuls les signes changent.
  function tete(e, a, vu) {
    let r =
      '<circle class="peauRond" cx="38.4" cy="29" r="4"/><circle class="peauRond" cx="81.6" cy="29" r="4"/><ellipse class="peauRond" cx="60" cy="27" rx="21.4" ry="22.6"/>';
    for (const s of COTES) {
      const x = (dx) => 60 + signe(s) * dx,
        c = signe(s);
      const demi = (d, classe) => `<path class="${classe} rempli" d="${d}"/>`;
      if (a(`visage.front.${s}`)) r += demi(`M60 5.4Q${x(17)} 6.4 ${x(20)} 22H60Z`, 'force fonte');
      if (a(`visage.bouche.${s}`)) r += demi(`M60 31H${x(21)}Q${x(18)} 48 60 49Z`, 'force');
      if (a(`visage.peau.${s}`))
        r += demi(`M60 4.6Q${x(21)} 6 ${x(21.2)} 27Q${x(20)} 48.6 60 49.4Z`, 'piqure');
      // L’œil : la paupière, la pupille, le regard.
      const trois = a(`oeil.III.${s}`),
        horner = a(`oeil.Horner.${s}`),
        lasse = a(`oeil.fatigue.${s}`),
        baisse = trois ? 6.4 : lasse ? 4.4 : horner ? 3 : 0,
        pupille = trois ? 2.7 : horner ? 0.9 : 1.7,
        regard = trois ? 1.9 * c : 0;
      r += `<g class="oeil"><ellipse class="blanc" cx="${x(8.6)}" cy="26" rx="4.8" ry="4.6"/><circle class="iris" cx="${x(8.6) + regard}" cy="26" r="3"/><circle class="pupille" cx="${x(8.6) + regard}" cy="26" r="${pupille}"/>`;
      if (baisse)
        r += `<path class="paupiere signe" d="M${x(8.6) - 5.2} 26A5.2 5 0 0 1 ${x(8.6) + 5.2} 26Q${x(8.6)} ${17 + baisse * 2} ${x(8.6) - 5.2} 26Z"/>`;
      r += `<path class="sourcil" d="M${x(4.4)} ${a(`visage.front.${s}`) ? 19.4 : 17.4}q${4 * c} -2.6 ${8.4 * c} 0"/></g>`;
      if (vu(`visage.front.${s}`) && !e[`visage.front.${s}`])
        r += `<path class="rides" d="M${x(2.4)} 12.4q${5 * c} -2.6 ${11 * c} 0M${x(2.4)} 9.2q${4 * c} -2 ${8 * c} 0"/>`;
      if (vu(`champ.${s}`))
        r += e[`champ.${s}`]
          ? `<g class="champ signe"><path d="M${x(25)} 2A26 26 0 0 ${c > 0 ? 1 : 0} ${x(25)} 46Z"/><path class="croix" d="M${x(31) - 3} 21l6 6m0-6-6 6"/></g>`
          : `<path class="doigtVu" d="M${x(31)} 30v-9"/>`;
    }
    const g = a('visage.bouche.G'),
      d = a('visage.bouche.D');
    r += `<path class="bouche" d="M${d ? 53 : 51.6} ${d ? 41.4 : 37.6}Q${60 + (d ? 1.6 : 0) - (g ? 1.6 : 0)} ${g || d ? 40 : 43.6} ${g ? 67 : 68.4} ${g ? 41.4 : 37.6}"/>`;
    // Ce qu’il répond quand on lui parle.
    if (vu('parole') || vu('voix')) {
      const texte = a('parole') ? '« Bon… »' : a('voix') ? '« Bonvour »' : '« Bonjour ! »',
        mal = a('parole') || a('voix');
      r += `<g class="bulle ${mal ? 'signe' : ''}"><path d="M84 50l-5-6 10 3z"/><rect x="77" y="46.6" width="37" height="9.4" rx="4.7"/>${mot(95.5, 53.4, texte)}</g>`;
    }
    return r;
  }

  // ---------- Un bras gauche, la moelle du cou à côté (190 × 190) ----------
  // La moelle et les racines sont écartées exprès : on doit pouvoir y poser un doigt.
  function bras(cote, e, vu) {
    const s = cote,
      r = cote === 'D',
      f = (m) => (vu(`force.${m}.${s}`) && e[`force.${m}.${s}`]) || 0,
      zone = (z, forme) =>
        vu(`chaud.${z}.${s}`) && e[`chaud.${z}.${s}`] ? forme.replaceAll('%', 'piqure') : '',
      chair = (l, w, k = 1) => trait(l, w * k + 1.6, 'bord') + trait(l, w * k, 'peau'),
      fondu = (...m) => (m.some(f) ? 0.72 : 1),
      muscle = (m, l, w) => (f(m) ? trait(l, w, 'force') : '');
    const doigts = {
      pouce: [
        [143, 146],
        [158, 158],
      ],
      index: [
        [143, 157],
        [153, 178],
      ],
      majeur: [
        [137, 160],
        [143, 184],
      ],
      annulaire: [
        [130, 160],
        [131, 184],
      ],
      petit: [
        [124, 157],
        [119, 177],
      ],
    };
    const paume = [
      [131, 144],
      [134, 152],
    ];
    // La paume.
    let main = trait(paume, 27.6, 'bord');
    for (const d of Object.values(doigts)) main += trait(d, 8.6, 'bord');
    main += trait(paume, 26, 'peau');
    for (const d of Object.values(doigts)) main += trait(d, 7, 'peau');
    main += muscle(
      'pouce',
      [
        [142, 143],
        [149, 151],
      ],
      9,
    );
    if (f('ecarter'))
      main += ['index', 'majeur', 'annulaire', 'petit']
        .map((d) => trait(doigts[d], 3, 'force'))
        .join('');
    if (f('serrer'))
      main += trait(
        [
          [127, 146],
          [133, 153],
        ],
        13,
        'force',
      );
    main += zone(
      'poucePaume',
      trait(doigts.pouce, 7, '%') +
        trait(
          [
            [141, 143],
            [144, 151],
          ],
          7,
          '%',
        ),
    );
    main += zone(
      'majeurPaume',
      trait(doigts.index, 7, '%') +
        trait(doigts.majeur, 7, '%') +
        trait(
          [
            [131.7, 160],
            [132.7, 184],
          ],
          3.4,
          '%',
        ) +
        trait(
          [
            [136, 147],
            [138, 154],
          ],
          11,
          '%',
        ),
    );
    main += zone(
      'petitDoigt',
      trait(doigts.petit, 7, '%') +
        trait(
          [
            [128.3, 160],
            [129.3, 184],
          ],
          3.4,
          '%',
        ) +
        trait(
          [
            [123, 143],
            [125.4, 154],
          ],
          8,
          '%',
        ),
    );
    // L’avant-bras, le bras, l’épaule.
    let d =
      '<path class="troncBord" d="M-3 -3H34C34 14 42 20 62 23Q84 25 93 34L80 88Q70 98 70 112V193H-3Z"/>';
    d +=
      chair(
        [
          [88, 46],
          [108, 90],
        ],
        25,
        fondu('coude', 'triceps'),
      ) +
      muscle(
        'coude',
        [
          [85, 58],
          [101, 91],
        ],
        9,
      ) +
      muscle(
        'triceps',
        [
          [96.5, 54],
          [111, 86],
        ],
        9,
      );
    d +=
      chair(
        [
          [89, 39],
          [97, 53],
        ],
        24,
        fondu('epaule'),
      ) +
      muscle(
        'epaule',
        [
          [90, 40],
          [97, 52],
        ],
        19,
      );
    d += zone(
      'epaule',
      trait(
        [
          [96, 40],
          [102, 54],
        ],
        11,
        '%',
      ),
    );
    let avant = chair(
      [
        [110, 97],
        [127, 134],
      ],
      19,
    );
    avant += zone(
      'avantBrasDehors',
      trait(
        [
          [114.6, 95],
          [131.4, 131.6],
        ],
        9,
        '%',
      ),
    );
    avant += zone(
      'avantBrasDedans',
      trait(
        [
          [105.6, 99],
          [122.4, 136],
        ],
        9,
        '%',
      ),
    );
    d += groupe('coude', 109, 93, avant + groupe('main', 128, 136, main));
    d = groupe('bras', 86, 40, d);
    // Le dos de la même main, dans un rond.
    const dos = [
      [
        [39, 141],
        [26, 151],
      ],
      [
        [41, 153],
        [36, 173],
      ],
      [
        [47, 155],
        [46, 178],
      ],
      [
        [53, 154],
        [57, 174],
      ],
      [
        [58, 150],
        [66, 166],
      ],
    ];
    let envers =
      '<circle class="loupe" cx="47" cy="148" r="38"/>' +
      trait(
        [
          [48, 116],
          [48, 130],
        ],
        15.6,
        'bord',
      ) +
      trait(
        [
          [47.4, 139],
          [48.6, 146],
        ],
        25.6,
        'bord',
      ) +
      dos.map((x) => trait(x, 7.6, 'bord')).join('') +
      trait(
        [
          [48, 116],
          [48, 130],
        ],
        14,
        'peau',
      ) +
      trait(
        [
          [47.4, 139],
          [48.6, 146],
        ],
        24,
        'peau',
      ) +
      dos.map((x) => trait(x, 6, 'peau')).join('');
    if (f('poignet'))
      envers += trait(
        [
          [48, 118],
          [48, 132],
        ],
        11,
        'force',
      );
    if (f('doigtsLeve'))
      envers += dos
        .slice(1)
        .map((x) => trait(x, 3.4, 'force'))
        .join('');
    envers += zone(
      'pouceDos',
      trait(dos[0], 6, '%') +
        trait(
          [
            [40, 136],
            [40, 146],
          ],
          8,
          '%',
        ),
    );
    envers += zone(
      'majeurDos',
      trait(
        [
          [41, 153],
          [38.6, 163],
        ],
        6,
        '%',
      ) +
        trait(
          [
            [47, 155],
            [46.5, 166],
          ],
          6,
          '%',
        ) +
        trait(
          [
            [47, 138],
            [47, 150],
          ],
          7,
          '%',
        ),
    );
    envers += zone(
      'dosMainDedans',
      trait(dos[4], 6, '%') +
        trait(
          [
            [53.6, 154],
            [57.4, 173],
          ],
          4,
          '%',
        ) +
        trait(
          [
            [56, 138],
            [56.6, 148],
          ],
          8,
          '%',
        ),
    );
    d += groupe('dos', 48, 120, `<g clip-path="url(#dansRond)">${envers}</g>`);
    d += `<circle class="cerne" cx="47" cy="148" r="38"/>${mot(47, 107, 'dos de la main', 'petit', r)}`;
    // Ce que chaque geste a montré.
    const g = (m, x, y, angle) => (vu(`force.${m}.${s}`) ? fleche(x, y, angle, f(m)) : '');
    d +=
      g('epaule', 101, 30, -35) +
      g('coude', 82, 70, -120) +
      g('triceps', 117, 74, 65) +
      g('serrer', 126, 146, 200) +
      g('ecarter', 137, 176, 0) +
      g('pouce', 153, 150, 160) +
      g('poignet', 48, 126, -90) +
      g('doigtsLeve', 46, 164, -90);
    const m = (x, k, y) =>
      vu(`reflexe.${x}.${s}`) ? reflexe(k, y, e[`reflexe.${x}.${s}`], r) : '';
    d +=
      m('bicipital', 92, 84) +
      m('tricipital', 119, 90) +
      m('styloradial', 139, 126) +
      m('ulnopronateur', 111, 130);
    return d;
  }

  // ---------- Une jambe gauche, le bas de la colonne à côté (190 × 190) ----------
  function jambe(cote, e, vu) {
    const s = cote,
      r = cote === 'D',
      f = (m) => (vu(`force.${m}.${s}`) && e[`force.${m}.${s}`]) || 0,
      zone = (z, forme) =>
        vu(`chaud.${z}.${s}`) && e[`chaud.${z}.${s}`] ? forme.replaceAll('%', 'piqure') : '',
      chair = (l, w, k = 1) => trait(l, w * k + 1.6, 'bord') + trait(l, w * k, 'peau'),
      muscle = (m, l, w) => (f(m) ? trait(l, w, 'force') : ''),
      fondu = (...m) => (m.some(f) ? 0.8 : 1);
    const orteils = [
      [76, 184, 5],
      [84, 186.4, 3.8],
      [90.4, 185.4, 3.4],
      [95.6, 183, 3.1],
      [100, 179.6, 2.8],
    ];
    const rond = ([x, y, t], classe, plus = 0) =>
      `<circle class="${classe}" cx="${x}" cy="${y}" r="${t + plus}"/>`;
    const lePied = [
      [82, 160],
      [86, 173],
    ];
    let pied =
      trait(lePied, 25.6, 'bord') +
      orteils.map((o) => rond(o, 'bordRond', 0.8)).join('') +
      trait(lePied, 24, 'peau') +
      orteils.map((o) => rond(o, 'rond')).join('');
    if (f('releve'))
      pied += trait(
        [
          [80, 156],
          [82, 168],
        ],
        12,
        'force',
      );
    pied += zone(
      'dosPied',
      trait(
        [
          [79.4, 158],
          [82.4, 176],
        ],
        17,
        '%',
      ) +
        orteils
          .slice(0, 3)
          .map((o) => rond(o, '% rempli'))
          .join(''),
    );
    pied += zone(
      'bordPied',
      trait(
        [
          [92.4, 160],
          [96, 174],
        ],
        6.4,
        '%',
      ) +
        orteils
          .slice(3)
          .map((o) => rond(o, '% rempli'))
          .join(''),
    );
    let mollet = chair(
      [
        [79.4, 116],
        [81, 150],
      ],
      24,
      fondu('releve', 'dehors'),
    );
    if (f('releve') || f('dehors'))
      mollet += trait(
        [
          [85.6, 116],
          [86.6, 148],
        ],
        9,
        'force',
      );
    mollet += zone(
      'jambeDedans',
      trait(
        [
          [73.4, 112],
          [75, 150],
        ],
        11,
        '%',
      ),
    );
    mollet += zone(
      'jambeDehors',
      trait(
        [
          [85.4, 112],
          [87.2, 150],
        ],
        11,
        '%',
      ),
    );
    let d =
      '<path class="troncBord" d="M-3 -3H70Q72 20 84 36Q94 48 94.6 62L60 82Q50 80 44 92V193H-3Z"/>' +
      chair(
        [
          [77, 62],
          [79, 104],
        ],
        34,
        fondu('genou'),
      ) +
      muscle(
        'genou',
        [
          [76, 72],
          [78, 104],
        ],
        20,
      ) +
      zone(
        'cuisseDehors',
        trait(
          [
            [88.4, 62],
            [89.6, 100],
          ],
          11,
          '%',
        ),
      ) +
      zone(
        'cuisseDevant',
        trait(
          [
            [71, 66],
            [73.6, 103],
          ],
          19,
          '%',
        ),
      ) +
      groupe('mollet', 79, 110, mollet + groupe('pied', 81, 153, pied));
    d = groupe('jambe', 77, 60, d);
    // La plante du même pied.
    let plante =
      '<path class="bordSemelle" d="M137 24Q149 12 161 24Q166 34 163 46Q172 60 168 74Q148 86 130 76Q126 62 134 46Q132 34 137 24Z"/>';
    const dessous = [
      [165, 81, 5.4],
      [156, 85.4, 4],
      [148.6, 86, 3.6],
      [141.8, 84.6, 3.3],
      [135.6, 81.4, 3],
    ];
    plante =
      dessous.map((o) => rond(o, 'bordRond', 0.8)).join('') +
      plante +
      dessous.map((o) => rond(o, 'rond')).join('');
    if (f('pointe'))
      plante += trait(
        [
          [138, 68],
          [160, 68],
        ],
        13,
        'force',
      );
    plante += zone(
      'plante',
      '<path class="% rempli" d="M137 24Q149 12 161 24Q166 34 163 46Q172 60 168 74Q148 86 130 76Q126 62 134 46Q132 34 137 24Z"/>',
    );
    d += `<circle class="loupe" cx="149" cy="50" r="42"/>${groupe('plante', 149, 20, plante)}<circle class="cerne" cx="149" cy="50" r="42"/>${mot(149, 100.6, 'plante du pied', 'petit', r)}`;
    // Le bassin vu de dos : la fesse le tient droit quand on lève l’autre jambe.
    const bas = f('bassin') ? 14 : 0;
    d += `<circle class="loupe" cx="150" cy="144" r="33"/><g class="bassin ${bas ? 'signe' : ''}"><path d="M163 150V174M163 174h6"/><g transform="rotate(${-bas} 163 146)"><path class="os" d="M129 134Q140 124 150 136Q160 124 171 134Q172 146 163 148Q156 142 150 150Q144 142 137 148Q128 146 129 134Z"/><path d="M137 148Q133 158 138 165L147 168M150 130V114"/></g></g><circle class="cerne" cx="150" cy="144" r="33"/>${mot(150, 186, 'bassin, de dos', 'petit', r)}`;
    const g = (m, x, y, angle) => (vu(`force.${m}.${s}`) ? fleche(x, y, angle, f(m)) : '');
    d +=
      g('genou', 78, 90, 90) +
      g('releve', 81, 158, -90) +
      g('dehors', 107, 166, 0) +
      g('dedans', 62, 170, 180) +
      g('pointe', 149, 68, 90);
    if (vu(`force.bassin.${s}`) && !bas) d += point(150, 122);
    const m = (x, k, y) =>
      vu(`reflexe.${x}.${s}`) ? reflexe(k, y, e[`reflexe.${x}.${s}`], r) : '';
    d += m('rotulien', 79, 111) + m('achilleen', 149, 24);
    return d;
  }

  // ---------- Les fils, par transparence ----------
  function filsCorps() {
    let r = `<g class="cerveau">${COTES.map((s) => {
      const c = signe(s),
        x = (dx) => 60 + c * dx;
      return `<path d="M${x(0.8)} 6.4Q${x(11)} 3 ${x(18)} 12Q${x(22.4)} 24 ${x(15)} 31Q${x(6)} 36 ${x(0.8)} 32Z"/><path class="pli" d="M${x(4)} 13q${5 * c} -3 ${7 * c} 2M${x(9)} 20q${5 * c} -2 ${8 * c} 2M${x(3)} 24q${5 * c} 0 ${7 * c} 5"/>`;
    }).join('')}</g>`;
    r += '<path class="fil gros" d="M60 32V92"/>';
    for (const s of COTES) {
      const X = (dx) => 60 + signe(s) * dx;
      for (const [y, a] of [
        [50, 58],
        [53, 59.4],
        [56, 60.6],
        [59, 62],
      ])
        r += courbe(
          [
            [60, y],
            [X(8), y + 1.4],
            [X(17), a],
          ],
          0.8,
          'fil',
        );
      r += courbe(
        [
          [X(17), 60],
          [X(23), 68],
          [X(29), 84],
          [X(37), 103],
          [X(41), 110],
          [X(47), 109],
        ],
        1,
        'fil',
      );
      r += courbe(
        [
          [X(17), 60],
          [X(26), 70],
          [X(33), 84],
          [X(39), 102],
          [X(43), 120],
        ],
        1,
        'fil',
      );
      r += courbe(
        [
          [X(17), 60],
          [X(21), 70],
          [X(28), 86],
          [X(35), 104],
          [X(36), 117],
        ],
        1,
        'fil',
      );
      for (const y of [92, 94, 96, 98])
        r += courbe(
          [
            [60, 90],
            [X(1.4), y + 2],
            [X(5 + (y - 92) / 3), y + 10],
          ],
          0.8,
          'fil',
        );
      r += courbe(
        [
          [X(5), 101],
          [X(9.4), 114],
          [X(10), 140],
          [X(8), 172],
        ],
        1,
        'fil',
      );
      r += courbe(
        [
          [X(6), 104],
          [X(6.4), 120],
          [X(8.6), 143],
          [X(13), 150],
          [X(12.6), 174],
          [X(17), 187],
        ],
        1.3,
        'fil',
      );
      r += courbe(
        [
          [X(8.6), 143],
          [X(9), 160],
          [X(10), 184],
        ],
        1,
        'fil',
      );
    }
    return r;
  }
  const RACINES_BRAS = { C4: 6, C5: 24, C6: 41, C7: 58, C8: 75, T1: 90 };
  function filsBras(cote) {
    const r = cote === 'D',
      c = (p, w = 1.3) => courbe(p, w, 'fil');
    let d = '<path class="fil moelle" d="M16 -3V108"/>';
    for (const [n, y] of Object.entries(RACINES_BRAS)) d += mot(6, y + 2, n, 'nom', r);
    d += c([
      [19, 6],
      [28, 8],
      [40, 6],
    ]);
    d +=
      c(
        [
          [19, 22],
          [40, 26],
          [64, 35],
        ],
        1.8,
      ) +
      c(
        [
          [19, 39],
          [40, 41],
          [64, 39],
        ],
        1.8,
      ) +
      c(
        [
          [19, 56],
          [40, 56],
          [64, 43],
        ],
        1.8,
      );
    d +=
      c(
        [
          [19, 73],
          [40, 71],
          [64, 47],
        ],
        1.8,
      ) +
      c(
        [
          [19, 88],
          [40, 84],
          [64, 50],
        ],
        1.8,
      );
    d +=
      c([
        [64, 37],
        [84, 32],
        [101, 44],
      ]) +
      c([
        [64, 39],
        [80, 46],
        [92, 62],
        [104, 86],
        [120, 108],
      ]);
    d += c([
      [64, 41],
      [88, 42],
      [108, 62],
      [114, 80],
      [116, 94],
      [133, 124],
      [143, 144],
    ]);
    d +=
      c(
        [
          [64, 45],
          [84, 56],
          [98, 84],
          [110, 100],
          [129, 134],
          [136, 148],
          [142, 176],
        ],
        1.6,
      ) +
      c([
        [134, 144],
        [144, 147],
        [156, 156],
      ]);
    d += c(
      [
        [64, 49],
        [80, 66],
        [96, 92],
        [100, 99],
        [116, 134],
        [122, 150],
        [120, 172],
      ],
      1.6,
    );
    return d;
  }
  const RACINES_JAMBE = { L2: 18, L3: 35, L4: 52, L5: 69, S1: 86 };
  function filsJambe(cote) {
    const r = cote === 'D',
      c = (p, w = 1.3) => courbe(p, w, 'fil');
    let d = '<path class="fil moelle" d="M16 -3V6L16 12"/>';
    for (const [n, y] of Object.entries(RACINES_JAMBE)) {
      d += mot(6, y + 2, n, 'nom', r);
      d += c(
        [
          [16, 8],
          [16.4, y - 6],
          [24, y],
        ],
        0.9,
      );
    }
    d +=
      c(
        [
          [24, 18],
          [44, 24],
          [64, 50],
        ],
        1.6,
      ) +
      c(
        [
          [24, 35],
          [44, 38],
          [64, 52],
        ],
        1.8,
      ) +
      c(
        [
          [24, 52],
          [46, 52],
          [64, 54],
        ],
        1.8,
      );
    d +=
      c(
        [
          [24, 52],
          [44, 64],
          [58, 88],
        ],
        1.4,
      ) +
      c(
        [
          [24, 69],
          [42, 76],
          [58, 90],
        ],
        1.8,
      ) +
      c(
        [
          [24, 86],
          [42, 88],
          [58, 92],
        ],
        1.8,
      );
    d += c(
      [
        [64, 52],
        [74, 70],
        [76, 100],
        [72, 118],
        [73, 150],
      ],
      1.8,
    );
    d += c([
      [36, 28],
      [72, 36],
      [88, 52],
      [91, 72],
      [92, 98],
    ]);
    d += c(
      [
        [58, 90],
        [68, 96],
        [76, 110],
      ],
      2.6,
    );
    d += c(
      [
        [76, 110],
        [84, 111],
        [92, 118],
        [90, 138],
        [86, 156],
        [90, 178],
      ],
      1.6,
    );
    d += c(
      [
        [76, 110],
        [78, 124],
        [75, 142],
        [70, 154],
        [72, 166],
      ],
      1.6,
    );
    return d;
  }

  // ---------- Les cartes où l’on coupe ----------
  // La moelle entière, étirée, avec les étages que l’on repère à l’examen.
  function rachis() {
    let r = '<g class="vertebres">';
    for (let i = 0; i < 12; i++)
      r += `<rect x="58" y="${4 + i * 16.2}" width="20" height="12.6" rx="3"/><rect x="122" y="${4 + i * 16.2}" width="20" height="12.6" rx="3"/>`;
    r +=
      '</g><path class="substance" d="M88 -4C84 20 84 30 88 48 90 80 90 104 87 122 86 138 94 150 100 158 106 150 114 138 113 122 110 104 110 80 112 48 116 30 116 20 112 -4Z"/><path class="canal" d="M100 -4V146"/>';
    for (let i = 0; i < 9; i++) {
      const x = (i - 4) * 4.6;
      r += courbe(
        [
          [100 + x * 0.35, 146],
          [100 + x * 0.7, 166],
          [100 + x * 1.3, 204],
        ],
        1.3,
        'fil',
      );
    }
    return r;
  }
  // Une tranche de moelle, l’avant en haut comme à l’IRM.
  const cote = 'M100 34C62 30 30 62 30 102S62 172 100 168';
  const CELLULES = {
    corne: 'M99 96C90 96 84 92 78 80 72 66 60 66 58 78 57 90 68 100 78 106 88 110 94 104 99 104Z',
    arriere: 'M99 110C92 112 88 116 84 126L74 152C80 160 92 166 99 166Z',
    cote: 'M74 110C62 106 50 108 32 106 34 126 46 146 64 156L76 126Z',
    avantCote:
      'M32 100C32 70 52 44 84 36L82 62C70 54 50 62 50 80 51 92 58 98 68 104 54 104 42 104 32 100Z',
  };
  function tranche() {
    const demi = (s) =>
      Object.entries(CELLULES)
        .map(
          ([n, d]) =>
            `<path class="cellule ${n === 'corne' ? 'grise' : ''}" data-cellule="${n}.${s}" d="${d}"${s === 'G' ? ' transform="translate(200 0) scale(-1 1)"' : ''}/>`,
        )
        .join('');
    return `<path class="blanche" d="${cote}C138 172 170 142 170 102S138 30 100 34Z"/><path class="grisePost" d="M84 108L70 152M116 108L130 152"/>${demi('D')}${demi('G')}<ellipse class="cellule grise" data-cellule="centre" cx="100" cy="100" rx="15" ry="9.4"/><path class="fente" d="M100 34V84M100 168V152"/>${mot(100, 22, 'avant', 'nom')}${mot(100, 188, 'arrière', 'nom')}${mot(14, 104, 'droite', 'petit')}${mot(186, 104, 'gauche', 'petit')}`;
  }
  // Un seul fil, de la cellule de la moelle jusqu’au muscle.
  function chaine() {
    let r =
      '<g transform="translate(-2 -6) scale(.62)"><path class="blanche" d="' +
      cote +
      'C138 172 170 142 170 102S138 30 100 34Z"/><path class="cellule grise" d="' +
      CELLULES.corne +
      '"/><path class="cellule grise" transform="translate(200 0) scale(-1 1)" d="' +
      CELLULES.corne +
      '"/><path class="grisePost" d="M84 108L70 152M116 108L130 152"/></g>';
    r +=
      courbe(
        [
          [76, 42],
          [98, 26],
          [124, 38],
          [142, 58],
        ],
        5,
        'gaine',
      ) +
      courbe(
        [
          [78, 84],
          [96, 92],
          [122, 82],
          [142, 58],
        ],
        5,
        'gaine',
      );
    r += courbe(
      [
        [142, 58],
        [166, 74],
        [172, 108],
        [160, 136],
        [138, 152],
      ],
      6,
      'gaine',
    );
    r +=
      courbe(
        [
          [142, 58],
          [166, 74],
          [172, 108],
          [160, 136],
          [138, 152],
        ],
        1.6,
        'fil',
      ) +
      courbe(
        [
          [76, 42],
          [98, 26],
          [124, 38],
          [142, 58],
        ],
        1.4,
        'fil',
      ) +
      courbe(
        [
          [78, 84],
          [96, 92],
          [122, 82],
          [142, 58],
        ],
        1.4,
        'fil',
      );
    r +=
      courbe(
        [
          [138, 152],
          [120, 160],
          [98, 160],
        ],
        1.6,
        'fil',
      ) +
      courbe(
        [
          [138, 152],
          [142, 170],
          [134, 186],
        ],
        1.2,
        'fil',
      );
    r +=
      '<path class="chairMuscle" d="M8 162Q34 138 84 152Q92 160 84 168Q34 182 8 162Z"/><path class="stries" d="M24 154v16M36 150v24M48 148v28M60 149v25M72 151v19"/>';
    r +=
      '<path class="bouton" d="M98 160q-6-9-11-7M98 160q-7 0-12 0M98 160q-6 9-11 7"/><path class="peauBout" d="M120 190q12-9 30-2"/>';
    r +=
      '<circle class="corpsCellulaire" cx="70" cy="44" r="5.6"/><circle class="corpsCellulaire" cx="104" cy="90" r="6.6"/>';
    return r;
  }
  // Le cerveau en coupe, comme au scanner : la gauche du patient est à droite de l’image.
  const TERRITOIRES = {
    anterieure: 'M101.5 8Q120 8 132 20Q124 34 120 48L114 98Q108 104 101.5 104Z',
    sylvien:
      'M134 21Q162 40 163 78Q163 104 150 126L134 108Q146 84 140 58Q134 44 123 49Q126 34 134 21Z',
    posterieure: 'M101.5 107Q109 106 115 100L133 110L149 128Q132 150 101.5 151Z',
    capsule: 'M121 53L129 50Q138 66 137 80L124 104L118 100L127 78Z',
    thalamus: 'M104 74Q118 70 123 79Q122 94 113 99Q104 100 104 92Z',
    cervelet: 'M101.5 163Q130 158 137 174Q138 190 118 195Q106 196 101.5 190Z',
  };
  function cerveau() {
    const demi = (s) =>
      Object.entries(TERRITOIRES)
        .map(
          ([n, d]) =>
            `<path class="territoire ${n}" data-lieu="${n}.${s}" d="${d}"${s === 'D' ? ' transform="translate(200 0) scale(-1 1)"' : ''}/>`,
        )
        .join('');
    const plis =
      'M112 12q-3 10 3 16M126 18q-8 6-6 14M152 42q-10 2-12 10M162 70q-10-2-14 4M160 98q-9-4-14 2M142 134q-4-8-12-8M122 146q0-9-8-11';
    return `<ellipse class="crane" cx="100" cy="79.5" rx="68" ry="77"/><path class="crane" d="M58 178Q62 158 100 158T142 178Q138 199 100 199T58 178Z"/>${demi('G')}${demi('D')}<g class="plis"><path d="${plis}"/><path d="${plis}" transform="translate(200 0) scale(-1 1)"/><path d="M100 6V50M100 104V152"/></g><path class="ventricule" d="M100 58Q108 44 114 46Q112 60 101 68V78H99V68Q88 60 86 46Q92 44 100 58Z"/><g class="plis"><path d="M110 168q12 0 20 6M108 176q14 0 22 6M90 168q-12 0-20 6M92 176q-14 0-22 6"/></g>${mot(18, 160, 'droite', 'petit')}${mot(182, 160, 'gauche', 'petit')}`;
  }
  // Le tronc cérébral vu de face, avec les nerfs qui en sortent.
  function tronc(noms) {
    let r = '';
    for (const s of COTES) {
      const x = (dx) => 100 + signe(s) * dx,
        c = signe(s);
      r += `<path class="lobe" d="M${x(34)} 108Q${x(60)} 88 ${x(86)} 104Q${x(96)} 124 ${x(76)} 142Q${x(50)} 154 ${x(34)} 134Z"/><path class="pli" d="M${x(48)} 112q${20 * c} -8 ${34 * c} 0M${x(46)} 122q${22 * c} -6 ${40 * c} 0M${x(46)} 132q${18 * c} -2 ${32 * c} 0"/>`;
      r += `<path class="substance" d="M${x(3)} 74L${x(8)} 50Q${x(18)} 34 ${x(26)} 12L${x(48)} 16Q${x(44)} 42 ${x(32)} 58L${x(28)} 76Z"/>`;
      r += courbe(
        [
          [x(7), 66],
          [x(8), 76],
          [x(26), 84],
          [x(52), 76],
        ],
        2.2,
        'fil',
      );
      r += courbe(
        [
          [x(26), 124],
          [x(38), 130],
          [x(54), 124],
          [x(72), 160],
        ],
        2.2,
        'fil',
      );
      r += courbe(
        [
          [x(33), 147],
          [x(42), 154],
          [x(47), 172],
        ],
        1.8,
        'fil',
      );
      if (noms)
        r +=
          mot(x(60), 75, 'III', 'nom') +
          mot(x(77), 168, 'VII', 'nom') +
          mot(x(50), 180, 'IX, X', 'nom');
    }
    r +=
      '<path class="substance" d="M61 136C62 158 74 172 80 200H120C126 172 138 158 139 136Z"/><path class="pont" d="M60 100Q58 76 100 74T140 100Q142 126 100 130T60 100Z"/><path class="pli" d="M68 90Q100 82 132 90M65 100Q100 92 135 100M66 110Q100 104 134 110M100 76V128"/><path class="pyramides" d="M96 136Q88 160 92 196M104 136Q112 160 108 196M100 134V200"/>';
    if (noms) r += mot(100, 10, 'vers le cerveau', 'petit');
    return r;
  }

  // Les endroits de chaque carte : [x, y]. Pour le bras et la jambe, dessin du côté gauche.
  const deux = (l) =>
    Object.fromEntries(
      Object.entries(l).flatMap(([n, [dx, y]]) =>
        COTES.map((s) => [`${n}.${s}`, [100 + signe(s) * dx, y]]),
      ),
    );
  const LIEUX = {
    corps: {
      ...Object.fromEntries(
        COTES.flatMap((s) => [
          [`cortexBras.${s}`, [60 + signe(s) * 15.4, 21]],
          [`cortexJambe.${s}`, [60 + signe(s) * 6.4, 9.4]],
          [`plexusBras.${s}`, [60 + signe(s) * 17, 60]],
          [`plexusJambe.${s}`, [60 + signe(s) * 8.4, 110]],
        ]),
      ),
      'section.C4': [60, 51],
      'section.T6': [60, 74],
      racinesBas: [60, 97],
    },
    bras: {
      'racine.C4': [30, 7.6],
      'racine.C5': [36, 25.6],
      'racine.C6': [36, 40.8],
      'racine.C7': [36, 55.4],
      'racine.C8T1': [37, 78.4],
      'nerf.axillaire': [84, 33.6],
      'nerf.musculocutane': [90, 59],
      'nerf.radialBras': [111.4, 72],
      'nerf.medianPoignet': [130.6, 137],
      'nerf.ulnaireCoude': [97.6, 94.6],
      'nerf.ulnairePoignet': [116.4, 135],
    },
    jambe: {
      'racine.L2': [36, 22],
      'racine.L3': [38, 36.6],
      'racine.L4': [38, 53],
      'racine.L5': [36, 72],
      'racine.S1': [38, 87.6],
      'nerf.femoral': [67, 58],
      'nerf.cutaneLateral': [86, 49],
      'nerf.sciatique': [67, 96],
      'nerf.fibulaire': [90.6, 116],
      'nerf.tarse': [71.4, 151],
    },
    rachis: {
      'section.C5': [100, 18],
      'section.C7': [100, 42],
      'section.T4': [100, 74],
      'section.T10': [100, 106],
      cone: [100, 138],
      queue: [100, 174],
    },
    chaine: {
      'diffus.motoneurone': [70, 44],
      'diffus.racines': [128, 41],
      'diffus.ganglion': [104, 90],
      'diffus.longueur': [138, 153],
      'diffus.jonction': [93, 160],
      'diffus.muscle': [44, 162],
    },
    cerveau: deux({
      anterieure: [11, 38],
      sylvien: [52, 82],
      posterieure: [18, 128],
      capsule: [30.6, 70],
      thalamus: [13.6, 85],
      cervelet: [20, 178],
    }),
    tronc: deux({
      capsule: [36, 20],
      pedoncule: [19, 55],
      'nerf.III': [47, 78],
      pontMedian: [17, 101],
      'nerf.VII': [63, 142],
      cervelet: [80, 110],
      bulbeMedian: [9, 170],
      bulbeLateral: [28, 147],
    }),
  };
  const ETIQUETTES = {
    rachis: [
      [40, 18, 'C5', 'section.C5'],
      [40, 42, 'C7', 'section.C7'],
      [40, 74, 'T4', 'section.T4'],
      [40, 106, 'T10', 'section.T10'],
      [38, 138, 'cône', 'cone'],
      [36, 171, 'queue de', 'queue'],
      [36, 180, 'cheval', 'queue'],
    ],
    chaine: [
      [36, 104, 'cellule motrice', 'diffus.motoneurone'],
      [150, 22, 'racines', 'diffus.racines'],
      [104, 109, 'ganglion', 'diffus.ganglion'],
      [172, 168, 'bout du nerf', 'diffus.longueur'],
      [100, 144, 'jonction', 'diffus.jonction'],
      [44, 192, 'muscle', 'diffus.muscle'],
    ],
  };
  const TAILLES = {
    corps: [5, -2, 110, 202],
    bras: [0, 0, 176, 190],
    jambe: [0, 0, 192, 192],
    carte: [0, 0, 200, 200],
  };
  const PATIENTS = { corps, bras, jambe };
  const CARTES = { rachis, tranche, chaine, cerveau, tronc };
  const LARGEUR = { bras: 176, jambe: 192 };
  // Un bras droit est un bras gauche retourné.
  const cadrer = (genre, cote, dedans) =>
    cote === 'D' && LARGEUR[genre]
      ? `<g transform="translate(${LARGEUR[genre]} 0) scale(-1 1)">${dedans}</g>`
      : dedans;

  function patient(genre, cote, e, vu, o = {}) {
    const fils = { corps: filsCorps, bras: filsBras, jambe: filsJambe }[genre];
    return cadrer(
      genre,
      cote,
      `<g class="chair">${PATIENTS[genre](cote, e, vu, o)}</g>${o.fils ? `<g class="fils">${fils(cote)}</g>` : ''}`,
    );
  }
  function carte(genre, noms) {
    const mots = (ETIQUETTES[genre] ?? []).map(([x, y, t]) => mot(x, y + 2, t, 'nom')).join('');
    return CARTES[genre](noms) + mots;
  }
  // La position d’un endroit, dans le repère de l’image affichée.
  function lieu(genre, cote, id) {
    const cle = LARGEUR[genre] ? id.replace(/\.[GD]$/, '') : id,
      p = LIEUX[genre][cle];
    return cote === 'D' && LARGEUR[genre] ? [LARGEUR[genre] - p[0], p[1]] : p;
  }

  // ---------- Où toucher le patient ----------
  // outil, position, ce que ce geste cherche. « * » : les deux côtés du corps entier, écrits pour la gauche.
  const mus = (l) => l.split(' ').map((m) => `force.${m}`),
    sent = (l, k = 'chaud') => l.split(' ').map((z) => `${k}.${z}`);
  const BRAS = 'epaule coude triceps poignet doigtsLeve serrer ecarter pouce',
    JAMBE = 'hanche genou releve dehors dedans pointe',
    MAIN = 'poucePaume majeurPaume petitDoigt',
    PIED = 'dosPied bordPied plante';
  const POINTS = {
    corps: {
      brasEntier: ['bouger', 28, 78, [...mus(BRAS), 'adresse'], 'bras'],
      jambeEntiere: ['bouger', 9, 126, mus(JAMBE), 'jambe'],
      epaule: ['bouger', 23, 63, mus('epaule'), 'bras'],
      plier: ['bouger', 25, 76, mus('coude'), 'coude'],
      tendre: ['bouger', 35, 88, mus('triceps'), 'coude'],
      main: ['bouger', 41, 111, mus('poignet doigtsLeve serrer ecarter pouce'), 'main'],
      hanche: ['bouger', 8, 116, mus('hanche'), 'jambe'],
      genou: ['bouger', 9.6, 141, mus('genou'), 'mollet'],
      cheville: ['bouger', 10.4, 165, mus('releve dehors dedans'), 'pied'],
      pointe: ['bouger', 14, 186, mus('pointe'), 'pied'],
      visage: ['bouger', 0, 41, ['visage.bouche.*', 'visage.front.*'], ''],
      yeux: ['bouger', 0, 25, ['oeil.III.*', 'oeil.Horner.*', 'oeil.fatigue.*'], ''],
      pJoue: ['piquer', 14, 34, ['visage.peau'], ''],
      pEpaule: ['piquer', 25, 65, sent('epaule cou'), ''],
      pAvantBras: ['piquer', 34, 93, sent('avantBrasDehors avantBrasDedans t2'), ''],
      pPouce: ['piquer', 47, 108, sent('poucePaume'), ''],
      pMajeur: ['piquer', 44, 119, sent('majeurPaume'), ''],
      pPetit: ['piquer', 35, 115, sent('petitDoigt'), ''],
      pMain: ['piquer', 41, 112, sent(`${MAIN} avantBrasDehors avantBrasDedans epaule t2 cou`), ''],
      ...Object.fromEntries(
        BANDES.map((z, i) => [
          `p-${z}`,
          ['piquer', 8, HAUT_BANDE + (i + 0.5) * BANDE, sent(z === 't12' ? 't12 aine' : z), ''],
        ]),
      ),
      pTronc: ['piquer', 8, 84, sent([...BANDES, 'aine'].join(' ')), ''],
      pJambeTout: [
        'piquer',
        10,
        150,
        sent(`cuisseDevant cuisseDehors jambeDedans jambeDehors ${PIED}`),
        '',
      ],
      pCuisse: ['piquer', 9, 126, sent('cuisseDevant cuisseDehors'), ''],
      pJambe: ['piquer', 10, 158, sent('jambeDedans jambeDehors'), ''],
      pPied: ['piquer', 13, 183, sent(PIED), ''],
      pSelle: ['piquer', 0, 111, ['chaud.selle.*'], ''],
      vMain: ['diapason', 40, 109, sent(`${MAIN} avantBrasDehors avantBrasDedans`, 'position'), ''],
      vPied: [
        'diapason',
        11,
        178,
        sent(`${PIED} jambeDedans jambeDehors cuisseDevant cuisseDehors`, 'position'),
        '',
      ],
      rBiceps: ['marteau', 25, 78, ['reflexe.bicipital'], 'coude'],
      rTriceps: ['marteau', 36, 87, ['reflexe.tricipital'], 'coude'],
      rGenou: ['marteau', 10, 141, ['reflexe.rotulien'], 'mollet'],
      rCheville: ['marteau', 13, 172, ['reflexe.achilleen'], 'pied'],
      rPlante: ['marteau', 13, 190, ['babinski'], ''],
      dBouche: ['parler', 0, 40, ['parole', 'voix'], ''],
      dDoigt: ['parler', 31, 25, ['champ'], ''],
    },
    bras: {
      epaule: ['bouger', 101, 30, mus('epaule'), 'bras'],
      plier: ['bouger', 82, 70, mus('coude'), 'coude'],
      tendre: ['bouger', 117, 74, mus('triceps'), 'coude'],
      serrer: ['bouger', 126, 146, mus('serrer'), 'main'],
      ecarter: ['bouger', 137, 176, mus('ecarter'), 'main'],
      pouce: ['bouger', 153, 150, mus('pouce'), 'main'],
      poignet: ['bouger', 48, 126, mus('poignet'), 'dos'],
      doigts: ['bouger', 46, 164, mus('doigtsLeve'), 'dos'],
      pEpaule: ['piquer', 99, 47, sent('epaule'), ''],
      pDehors: ['piquer', 125, 114, sent('avantBrasDehors'), ''],
      pDedans: ['piquer', 112, 117, sent('avantBrasDedans'), ''],
      pPouce: ['piquer', 153, 153, sent('poucePaume'), ''],
      pMajeur: ['piquer', 146, 174, sent('majeurPaume'), ''],
      pPetit: ['piquer', 121, 168, sent('petitDoigt'), ''],
      pDosPouce: ['piquer', 32, 144, sent('pouceDos'), ''],
      pDosMain: ['piquer', 45, 159, sent('majeurDos'), ''],
      pDosPetit: ['piquer', 61, 156, sent('dosMainDedans'), ''],
      rBiceps: ['marteau', 92, 84, ['reflexe.bicipital'], 'coude'],
      rTriceps: ['marteau', 119, 90, ['reflexe.tricipital'], 'coude'],
      rRadial: ['marteau', 139, 126, ['reflexe.styloradial'], 'main'],
      rUlnaire: ['marteau', 111, 130, ['reflexe.ulnopronateur'], 'main'],
    },
    jambe: {
      genou: ['bouger', 78, 90, mus('genou'), 'mollet'],
      releve: ['bouger', 81, 158, mus('releve'), 'pied'],
      dehors: ['bouger', 107, 166, mus('dehors'), 'pied'],
      dedans: ['bouger', 62, 170, mus('dedans'), 'pied'],
      pointe: ['bouger', 149, 68, mus('pointe'), 'plante'],
      bassin: ['bouger', 150, 140, mus('bassin'), ''],
      pDehors: ['piquer', 90, 82, sent('cuisseDehors'), ''],
      pDevant: ['piquer', 71, 86, sent('cuisseDevant'), ''],
      pJambeDedans: ['piquer', 74, 132, sent('jambeDedans'), ''],
      pJambeDehors: ['piquer', 87, 132, sent('jambeDehors'), ''],
      pDos: ['piquer', 80, 168, sent('dosPied'), ''],
      pBord: ['piquer', 97, 172, sent('bordPied'), ''],
      pPlante: ['piquer', 149, 52, sent('plante'), ''],
      rGenou: ['marteau', 79, 111, ['reflexe.rotulien'], 'mollet'],
      rTalon: ['marteau', 149, 24, ['reflexe.achilleen'], 'plante'],
    },
  };
  // Les points d’un patient, posés dans l’image et chacun avec les signes qu’il cherche.
  function points(genre, cote, noms) {
    const l = [];
    for (const n of noms) {
      const [outil, x, y, cles, joint] = POINTS[genre][n];
      if (genre !== 'corps') {
        l.push({
          id: n,
          base: n,
          outil,
          x: cote === 'D' ? LARGEUR[genre] - x : x,
          y,
          cles: cles.map((k) => `${k}.${cote}`),
          joint,
        });
        continue;
      }
      if (cles.some((k) => k.endsWith('*')) || cles.includes('parole')) {
        const tous = cles.flatMap((k) =>
          k.endsWith('*') ? COTES.map((s) => k.replace('*', s)) : [k],
        );
        l.push({ id: n, base: n, outil, x: 60, y, cles: tous, joint });
        continue;
      }
      for (const s of COTES)
        l.push({
          id: `${n}.${s}`,
          base: n,
          cote: s,
          outil,
          x: 60 + signe(s) * x,
          y,
          cles: [
            ...cles.map((k) => `${k}.${s}`),
            ...(n === 'dDoigt' && s === 'G' ? ['neglige'] : []),
          ],
          joint: joint && `${joint}.${s}`,
        });
    }
    return l;
  }

  // Motifs et découpes, communs à tous les dessins de la page.
  const DEFS = `<svg class="defs" aria-hidden="true"><defs>
    <pattern id="hachures" width="2.6" height="2.6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="1.45" height="2.6"/></pattern>
    <pattern id="grains" width="3" height="3" patternUnits="userSpaceOnUse"><circle cx=".8" cy=".8" r=".72"/><circle cx="2.3" cy="2.3" r=".72"/></pattern>
    <clipPath id="dansTronc"><path d="${TRONC}"/><path d="M53.4 48H66.6V62H53.4Z"/><path d="M53 104H67V120H53Z"/></clipPath>
    <clipPath id="dansRond"><circle cx="47" cy="148" r="38"/></clipPath>
  </defs></svg>`;

  return { patient, carte, lieu, points, LIEUX, TAILLES, POINTS, CELLULES, DEFS };
})();
