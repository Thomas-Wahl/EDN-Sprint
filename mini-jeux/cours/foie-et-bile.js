'use strict';

// Scène du cours « Le foie et la bile » : le sang à gauche, le foie au milieu, l’intestin à droite.
// En haut, la bilirubine traverse ; en bas, l’usine renvoie ses facteurs dans le sang, et la vitamine K
// lui arrive de l’intestin. Le déroulé du cours est dans moteur.js.
{
  const gestes = [
    {
      nom: 'Le foie vide la bilirubine',
      coup: 'Elle vient du sang et finit dans l’intestin.',
      consigne: 'Bouche le canal de sortie.',
      curseur: 'Bouchon sur le cholédoque',
      bouts: ['Ouvert', 'Bouché'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const p = x / 100;
        poser({ panne: { canal: 1 - p } });
        regler('conjuguee', p);
        regler('pal', p);
        regler('tp', -p);
        regler('facteurV', 0);
        for (const k of ['libre', 'alat']) eteindre(k);
      },
      retenir:
        'La bile reflue dans le sang. L’intestin n’en a plus, la vitamine K n’entre plus : le TP baisse, pas le facteur V.',
    },
    {
      nom: 'Le foie fabrique les facteurs',
      coup: 'Ses cellules sont une usine.',
      consigne: 'Détruis les cellules.',
      curseur: 'Destruction des cellules du foie',
      bouts: ['Intactes', 'Détruites'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const p = x / 100;
        poser({ panne: { cellules: 1 - 0.9 * p, casse: p } });
        regler('alat', p);
        regler('tp', -p);
        regler('facteurV', -p);
        for (const k of ['libre', 'conjuguee', 'pal']) eteindre(k);
      },
      retenir:
        'Les cellules cassées libèrent l’ALAT. Sans usine, le TP et le facteur V baissent ensemble.',
    },
    {
      nom: 'Et avant le foie ?',
      coup: 'La bilirubine vient des globules rouges.',
      consigne: 'Fais éclater des globules rouges.',
      curseur: 'Destruction des globules rouges',
      bouts: ['Normal', 'Hémolyse'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, { regler, eteindre, poser }) {
        const p = x / 100;
        poser({ panne: { entree: 1 + 2 * p } });
        regler('libre', p);
        regler('conjuguee', 0);
        regler('pal', 0);
        for (const k of ['alat', 'tp', 'facteurV']) eteindre(k);
      },
      retenir:
        'Trop de bilirubine arrive au foie. Celle qui attend est libre : elle ne passe pas dans l’urine.',
    },
  ];

  // Une machine qui marche. « entree » : bilirubine qui arrive ; « porte » : vitesse de conjugaison ;
  // « cellules » : part vivante ; « casse » : cellules qui éclatent ; « fins » : petits canaux du foie ;
  // « canal » : cholédoque ; « avk » : la vitamine K ne sert plus ; « piqure » : elle vient des veines.
  const sain = {
    entree: 1,
    porte: 1,
    cellules: 1,
    casse: 0,
    fins: 1,
    canal: 1,
    avk: false,
    piqure: false,
  };

  function creerScene({ c, etat, cles, accent, calme, stopper }) {
    const genres = {
      libre: { couleur: '#ffb45c' },
      conjuguee: { couleur: '#a4e06c' },
      facteurVII: { couleur: '#cfe0ff', nom: 'VII' },
      facteurV: { couleur: '#cfe0ff', nom: 'V' },
      vitamine: { couleur: '#8ff0e0', nom: 'K' },
      alat: { couleur: '#ff9b91' },
    };
    let tube = null,
      panne = { ...sain },
      figee = false,
      grains = [],
      temps = 0,
      urine = 0, // bilirubine conjuguée dans l’urine
      selles = 1; // bile dans l’intestin
    const dus = { bile: 0, vii: 0, v: 0, k: 0, alat: 0 };
    const r = Math.random,
      entre = (a, b) => a + (b - a) * r();
    // Repères : bords du sang, du foie et de l’intestin, hauteurs des trois voies.
    function repere() {
      const { x, y, l, h } = tube;
      return {
        sang: [x, x + l * 0.25],
        foie: [x + l * 0.36, x + l * 0.66],
        intestin: [x + l * 0.79, x + l],
        haut: y + h * 0.26,
        milieu: y + h * 0.5,
        bas: y + h * 0.76,
        fond: y + h,
        y,
        h,
      };
    }
    const naitre = (genre, chemin, mue) =>
      grains.push({ genre, chemin, d: 0, mue, phase: r() * 7 });
    const du = (cle, combien) => {
      dus[cle] += combien;
      if (dus[cle] < 1) return false;
      dus[cle]--;
      return true;
    };
    function semer(dt) {
      const q = repere(),
        dansSang = () => entre(q.sang[0] + 14, q.sang[1] - 14),
        voie = (y) => y + entre(-0.07, 0.07) * q.h,
        dehors = q.fond + 12,
        sortie = Math.min(panne.canal, panne.fins >= 0.5 ? 1 : panne.fins);
      if (du('bile', dt * 1.7 * panne.entree)) {
        const x = dansSang(),
          y = voie(q.haut),
          coeur = entre(q.foie[0] + 20, q.foie[1] - 24),
          // Ce que le foie peut conjuguer par seconde ne grandit pas avec ce qui arrive.
          prise = Math.min(1, (1.25 * panne.porte) / panne.entree);
        if (r() > prise) {
          naitre('libre', [
            [x, q.y - 12],
            [x, dehors],
          ]);
          return;
        }
        const aller = [
          [x, q.y - 12],
          [x, y],
          [coeur, y],
        ];
        const mue = [y - q.y + 12 + coeur - x, 'conjuguee'];
        if (r() < sortie)
          naitre(
            'libre',
            [
              ...aller,
              [q.intestin[0] + 16, y],
              [entre(q.intestin[0] + 14, q.intestin[1] - 14), dehors],
            ],
            mue,
          );
        else {
          const retour = dansSang(),
            m = voie(q.milieu);
          naitre('libre', [...aller, [coeur, m], [retour, m], [retour, dehors]], mue);
        }
      }
    }
    function fabriquer(dt) {
      const q = repere(),
        dansSang = () => entre(q.sang[0] + 14, q.sang[1] - 14),
        voie = (y) => y + entre(-0.08, 0.08) * q.h,
        dehors = q.fond + 12,
        bile = Math.min(panne.canal, panne.fins >= 0.5 ? 1 : panne.fins),
        vitamine = panne.piqure ? 1 : bile,
        usine = panne.cellules > 0.5 ? 1 : panne.cellules * 0.5,
        partir = (genre) => {
          const y = voie(q.bas),
            x = dansSang();
          naitre(genre, [
            [entre(q.foie[0] + 14, q.foie[1] - 30), y],
            [x, y],
            [x, dehors],
          ]);
        };
      if (du('v', dt * 0.75 * usine)) partir('facteurV');
      if (du('vii', dt * 0.95 * usine * (panne.avk ? 0 : vitamine))) partir('facteurVII');
      if (du('k', dt * 0.8 * vitamine)) {
        const y = voie(q.bas);
        naitre(
          'vitamine',
          panne.piqure
            ? [
                [q.sang[0] - 12, q.milieu + q.h * 0.1],
                [q.foie[0] + 26, q.milieu + q.h * 0.1],
              ]
            : [
                [q.intestin[1] + 10, y],
                [q.foie[1] - (panne.avk ? 4 : 30), y],
              ],
        );
      }
      if (du('alat', dt * 3.2 * panne.casse)) {
        const y = voie(q.milieu),
          x = dansSang();
        naitre('alat', [
          [entre(q.foie[0] + 14, q.foie[1] - 14), y],
          [x, y],
          [x, dehors],
        ]);
      }
    }
    function lieu(g) {
      let reste = g.d;
      for (let i = 1; i < g.chemin.length; i++) {
        const [ax, ay] = g.chemin[i - 1],
          [bx, by] = g.chemin[i],
          long = Math.hypot(bx - ax, by - ay);
        if (reste <= long)
          return [ax + ((bx - ax) * reste) / long, ay + ((by - ay) * reste) / long];
        reste -= long;
      }
      return null;
    }
    function couler(dt) {
      temps += dt;
      // Pendant que le joueur règle les jauges, rien ne coule : la machine attend sa réponse.
      if (!figee) {
        semer(dt);
        fabriquer(dt);
      }
      for (const g of grains) {
        g.d += Math.max(60, tube.l / 4.6) * dt;
        if (g.mue && g.d >= g.mue[0]) {
          g.genre = g.mue[1];
          g.mue = null;
        }
      }
      grains = grains.filter(lieu);
      const colle = 1 - Math.exp(-dt * 1.6),
        ouvert = Math.min(panne.canal, panne.fins >= 0.5 ? 1 : panne.fins);
      urine += ((figee ? 0 : 1 - ouvert) - urine) * colle;
      selles += ((figee ? 1 : ouvert) - selles) * colle;
    }
    const boite = (x0, x1, y, h, fond, bord) => {
      c.beginPath();
      c.roundRect(x0, y, x1 - x0, h, 10);
      c.fillStyle = fond;
      c.fill();
      c.strokeStyle = bord;
      c.lineWidth = 2;
      c.stroke();
    };
    function hexagone(x, y, rayon) {
      c.beginPath();
      for (let i = 0; i < 6; i++)
        c.lineTo(x + rayon * Math.cos((i * Math.PI) / 3), y + rayon * Math.sin((i * Math.PI) / 3));
      c.closePath();
    }
    function dessiner() {
      if (!tube) return;
      const q = repere(),
        { l, h } = tube,
        petit = l < 420,
        police = petit ? 12 : 16,
        voie = h * 0.1;
      boite(...q.sang, q.y, h, 'hsl(350 60% 50% / .16)', 'hsl(350 60% 62% / .75)');
      boite(...q.foie, q.y, h, 'hsl(16 45% 22% / .85)', accent);
      boite(
        ...q.intestin,
        q.y,
        h,
        `hsl(32 ${12 + 38 * selles}% ${46 - 22 * selles}% / .75)`,
        'hsl(32 45% 60% / .8)',
      );
      // Les passages : l’entrée et la sortie de la bile, le retour des facteurs, la vitamine K.
      const passage = (x0, x1, y, demi, couleur) => {
        c.fillStyle = '#050914';
        c.fillRect(x0 - 1, y - demi, x1 - x0 + 2, demi * 2);
        c.strokeStyle = couleur;
        c.lineWidth = 2;
        c.beginPath();
        for (const s of [-1, 1]) (c.moveTo(x0, y + s * demi), c.lineTo(x1, y + s * demi));
        c.stroke();
      };
      // Bouché en aval, le canal gonfle avant le bouchon : c’est ce que voit l’échographie.
      const gonfle = panne.canal < 0.15 ? 1.5 : 1;
      passage(q.sang[1], q.foie[0], q.haut, voie, accent);
      passage(q.foie[1], q.intestin[0], q.haut, voie * gonfle, '#a4e06c');
      passage(q.sang[1], q.foie[0], q.bas, voie, accent);
      passage(q.foie[1], q.intestin[0], q.bas, voie * 0.8, '#8ff0e0');
      if (panne.casse || panne.canal < 0.9 || panne.fins < 0.5 || panne.piqure)
        passage(q.sang[1], q.foie[0], q.milieu, voie * 0.7, '#8292af');

      // Les cellules : six par rangée de trois, vivantes, qui éclatent, ou mortes.
      const lx = (q.foie[1] - q.foie[0]) / 3,
        rayon = Math.min(lx * 0.44, h * 0.14),
        vivantes = Math.max(panne.cellules < 0.95 ? 1 : 0, Math.round(9 * panne.cellules));
      for (let i = 0; i < 9; i++) {
        const x = q.foie[0] + lx * ((i % 3) + 0.5),
          y = q.y + h * (0.24 + 0.27 * Math.floor(i / 3)),
          rang = (i * 4) % 9, // les mortes ne sont pas toutes au même endroit
          vive = rang < vivantes,
          eclate = !vive && panne.casse > 0.1;
        hexagone(x, y, rayon * (eclate && !calme ? 1 + 0.06 * Math.sin(temps * 9 + i) : 1));
        c.fillStyle = vive ? 'hsl(16 55% 36%)' : eclate ? '#5a141c' : 'hsl(16 8% 20%)';
        c.fill();
        c.strokeStyle = vive ? 'hsl(20 70% 62%)' : eclate ? '#ff9b91' : '#62718f';
        c.lineWidth = 1.5;
        c.setLineDash(vive ? [] : [4, 4]);
        c.stroke();
        c.setLineDash([]);
        // Petits canaux entre les cellules : verts quand ils sont ouverts.
        if (i % 3 < 2) {
          const ouvert = ((i * 5) % 9) / 9 < panne.fins;
          c.strokeStyle = ouvert ? '#a4e06c' : '#62718f';
          c.lineWidth = ouvert ? 2.5 : 1.5;
          c.setLineDash(ouvert ? [] : [2, 4]);
          c.beginPath();
          c.moveTo(x + lx / 2, y - rayon * 0.7);
          c.lineTo(x + lx / 2, y + rayon * 0.7);
          c.stroke();
          c.setLineDash([]);
        }
      }

      for (const g of grains) {
        const p = lieu(g);
        if (!p || p[0] < tube.x + 5 || p[0] > tube.x + l - 5) continue;
        if (p[1] < q.y + 6 || p[1] > q.y + h - 6) continue;
        const { couleur, nom } = genres[g.genre],
          taille = g.genre === 'alat' ? 4 : nom ? (petit ? 9 : 14) : petit ? 6 : 10,
          y = p[1] + (calme ? 0 : Math.sin(g.phase + g.d / 26) * 2);
        c.beginPath();
        c.arc(p[0], y, taille, 0, 7);
        c.fillStyle = nom ? '#0b1020' : couleur;
        c.fill();
        c.strokeStyle = nom ? couleur : '#0b1020';
        c.lineWidth = nom ? 2 : 1.5;
        c.stroke();
        if (!nom) continue;
        c.fillStyle = couleur;
        c.font = `700 ${petit ? 9 : 12}px system-ui`;
        c.textAlign = 'center';
        c.textBaseline = 'middle';
        c.fillText(nom, p[0], y + 0.5);
      }

      // Où est la panne.
      const sceau = petit ? 9 : 13;
      if (panne.canal < 0.15) stopper((q.foie[1] + q.intestin[0]) / 2 + l * 0.02, q.haut, sceau);
      if (panne.avk) stopper(q.foie[1], q.bas, sceau);
      if (panne.porte < 0.9) {
        // La porte de la conjugaison, à demi fermée.
        c.fillStyle = accent;
        c.fillRect(q.foie[0] - 3, q.haut - voie, 6, voie * 1.25);
      }

      // Les noms, et la goutte d’urine qui fonce quand la bilirubine conjuguée passe dans le sang.
      c.font = `700 ${police}px system-ui`;
      c.textBaseline = 'middle';
      c.textAlign = 'center';
      c.lineWidth = 5;
      c.strokeStyle = '#0b1020';
      c.fillStyle = '#dfe6f5';
      for (const [nom, [a, b]] of [
        ['Sang', q.sang],
        ['Foie', q.foie],
        ['Intestin', q.intestin],
      ]) {
        c.strokeText(nom, (a + b) / 2, q.y + police * 0.95);
        c.fillText(nom, (a + b) / 2, q.y + police * 0.95);
      }
      const gx = (q.sang[1] + q.foie[0]) / 2,
        gy = q.y + h - (petit ? 9 : 14),
        gr = petit ? 6 : 10;
      if (!petit) {
        c.font = '700 13px system-ui';
        c.fillText('Urine', gx, gy - gr * 1.7 - 10);
      }
      c.beginPath();
      c.moveTo(gx, gy - gr * 1.7);
      c.bezierCurveTo(gx + gr * 1.5, gy, gx + gr, gy + gr, gx, gy + gr);
      c.bezierCurveTo(gx - gr, gy + gr, gx - gr * 1.5, gy, gx, gy - gr * 1.7);
      c.fillStyle = `hsl(${46 - 24 * urine} ${88 - 28 * urine}% ${66 - 42 * urine}%)`;
      c.fill();
      c.strokeStyle = '#f2f5fb';
      c.lineWidth = 1.5;
      c.stroke();
    }
    return {
      dessiner,
      placer(t) {
        const h = Math.min(t.h, 400);
        tube = { ...t, y: t.y + (t.h - h) / 2, h };
        grains = [];
        for (let i = 0; i < 110; i++) couler(0.05);
      },
      poser(cas) {
        panne = { ...sain, ...cas?.panne };
        // Ce qui coulait dans le cas précédent ne doit pas tromper sur le nouveau.
        if (cas?.id) grains = [];
      },
      avancer(dt, options) {
        figee = options.figee;
        const colle = 1 - Math.exp(-dt * 5);
        for (const k of cles) etat[k].v += (etat[k].but - etat[k].v) * colle;
        if (tube) couler(dt);
      },
    };
  }

  lancerCours({ cle: 'foie', cours, questions: questionsDuCours, gestes, creerScene });
}
