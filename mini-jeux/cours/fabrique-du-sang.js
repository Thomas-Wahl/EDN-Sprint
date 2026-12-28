'use strict';

// Scène du cours « La fabrique du sang » : en haut, la moelle, où chaque lot se divise puis se remplit
// d’hémoglobine ; à gauche, le rein qui commande et la réserve de fer ; en bas, le vaisseau. Les vieux
// globules y rendent leur fer à la réserve. Le déroulé du cours est dans moteur.js.
{
  const ordinaires = ({ regler }, ...cles) => {
    for (const k of cles) regler(k, 0, '', k === 'vgm' ? 'normal' : undefined);
  };
  // Hors anémie, un chiffre de réticulocytes ordinaire n’a rien d’insuffisant.
  const reticulocytes = ({ regler }, v, malade = true) =>
    regler('reticulocytes', v, '', v > -0.25 && v <= 0.25 && !malade ? 'normaux' : undefined);
  const gestes = [
    {
      nom: 'La commande',
      coup: 'Le rein commande les globules rouges avec l’érythropoïétine.',
      consigne: 'Fais taire le rein.',
      curseur: 'Baisse de l’érythropoïétine',
      bouts: ['Commande', 'Se tait'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, machine) {
        const p = x / 100;
        machine.poser({ panne: { epo: 1 - 0.92 * p, cadence: 1 - 0.65 * p, hb: 14 - 5 * p } });
        reticulocytes(machine, 0, p > 0.5);
        ordinaires(machine, 'vgm', 'ferritine');
        for (const k of ['saturation', 'haptoglobine', 'plaquettes']) machine.eteindre(k);
      },
      retenir: 'Peu de globules sortent, mais chacun est normal. La réserve de fer n’a pas bougé.',
    },
    {
      nom: 'Le fer',
      coup: 'Il remplit les globules d’hémoglobine.',
      consigne: 'Vide la réserve.',
      curseur: 'Réserve de fer vidée',
      bouts: ['Pleine', 'Vide'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, machine) {
        const part = (de, a) => Math.max(0, Math.min(1, (x - de) / (a - de))),
          rempli = 1 - part(55, 95);
        machine.poser({
          panne: {
            reserve: 0.55 - 0.49 * part(0, 40),
            camions: 0.35 - 0.3 * part(30, 65),
            fer: 0.35 + 0.65 * rempli,
            taille: rempli > 0.5 ? 0 : -1,
            cadence: 1 - 0.5 * part(55, 95),
            hb: 14 - 6 * part(60, 100),
          },
        });
        machine.regler('ferritine', -part(0, 40));
        machine.regler('saturation', -part(30, 65));
        machine.regler('vgm', -part(55, 95));
        reticulocytes(machine, 0, x > 75);
        for (const k of ['haptoglobine', 'plaquettes']) machine.eteindre(k);
      },
      retenir:
        'La réserve se vide d’abord : la ferritine baisse, puis la saturation. Le VGM et l’hémoglobine viennent en dernier.',
    },
    {
      nom: 'L’ADN',
      coup: 'La B12 et les folates servent à le copier avant chaque division.',
      consigne: 'Retire-les.',
      curseur: 'Manque de B12 et de folates',
      bouts: ['Assez', 'Plus rien'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, machine) {
        const p = x / 100;
        machine.poser({
          panne: {
            adn: 1 - 0.8 * p,
            taille: p > 0.5 ? 1 : 0,
            meurt: 0.55 * p,
            plaquettes: 1 - 0.7 * p,
            hb: 14 - 7 * p,
          },
        });
        machine.regler('vgm', p);
        reticulocytes(machine, 0, p > 0.5);
        machine.regler('plaquettes', -Math.max(0, p * 2 - 1));
        for (const k of ['ferritine', 'saturation', 'haptoglobine']) machine.eteindre(k);
      },
      retenir:
        'Moins de divisions : les globules sortent grands. Et beaucoup meurent dans la moelle.',
    },
    {
      nom: 'Une hémorragie',
      coup: 'Un litre et demi perdu d’un coup.',
      consigne: 'Fais passer les jours.',
      curseur: 'Jours après l’hémorragie',
      bouts: ['Jour 0', 'Jour 7'],
      depart: 0,
      but: (x) => x >= 96,
      regler(x, machine) {
        const jour = (x / 100) * 7,
          dilue = Math.min(1, jour / 1.5),
          reponse = Math.max(0, Math.min(1, (jour - 2.5) / 2));
        machine.poser({
          panne: {
            hb: 14 - 4 * dilue + 0.6 * reponse,
            epo: 1 + 0.8 * dilue,
            cadence: 1 + reponse,
            pansement: true,
            jour: Math.round(jour),
          },
        });
        reticulocytes(machine, reponse, jour > 1);
        ordinaires(machine, 'vgm', 'haptoglobine');
        for (const k of ['ferritine', 'saturation', 'plaquettes']) machine.eteindre(k);
      },
      retenir:
        'L’hémoglobine ne baisse qu’une fois le sang dilué. Les réticulocytes montent après 3 à 5 jours.',
    },
  ];

  // Une fabrique qui marche. « epo » : l’ordre du rein ; « cadence » : lots lancés ; « souches » :
  // cellules de départ ; « adn » : part copiée ; « taille » : -1 une division de plus, 1 une de moins ;
  // « melange » : les deux à la fois ; « fer » : part d’hémoglobine par globule ; « globine » : idem,
  // si c’est elle qui manque ; « reserve » et « camions » : fer stocké, fer transporté ; « verrou » :
  // l’hepcidine ferme la réserve ; « meurt » : part qui meurt dans la moelle ; « neufs » : les globules
  // qui sortent sont normaux, les anciens non ; « casse » : ce qui détruit les globules du sang.
  const sain = {
    epo: 1,
    cadence: 1,
    souches: 1,
    adn: 1,
    taille: 0,
    melange: false,
    fer: 1,
    globine: 1,
    reserve: 0.55,
    camions: 0.35,
    verrou: false,
    meurt: 0,
    virus: false,
    difforme: 0,
    neufs: false,
    casse: null,
    hapto: 1,
    bilirubine: 0,
    plaquettes: 1,
    fuite: 0,
    pansement: false,
    hb: 14,
    jour: null,
  };

  function creerScene({ c, etat, cles, accent, calme, fleche, stopper }) {
    const violet = [150, 130, 232],
      rouge = [255, 111, 111],
      pale = [255, 214, 204];
    const melanger = (a, b, t) => a.map((x, i) => x + (b[i] - x) * t),
      css = (couleur) => `rgb(${couleur.map(Math.round).join(' ')})`;
    let tube = null,
      panne = { ...sain },
      figee = false,
      lots = [], // dans la moelle
      grains = [], // dans le sang
      camions = [],
      temps = 0,
      montees = [], // le fer déchargé
      lances = 0,
      niveau = sain.reserve;
    const dus = {};
    const r = Math.random,
      entre = (a, b) => a + (b - a) * r();
    const X = (u) => tube.x + tube.l * u,
      Y = (v) => tube.y + tube.h * v;
    const du = (cle, combien) => {
      dus[cle] = (dus[cle] ?? 0) + combien;
      if (dus[cle] < 1) return false;
      dus[cle]--;
      return true;
    };
    const petit = () => tube.l < 420,
      r0 = () => Math.max(11, Math.min(20, tube.h * 0.05)),
      // Une division de plus ou de moins : la même cellule finit petite ou grande.
      rayonFinal = (taille) => r0() * [0.5, 0.64, 0.86][taille + 1];
    const tapis = 0.27, // hauteur du tapis de la moelle
      sang = [0.695, 0.915],
      porte = 0.93;

    // ---------- Moelle ----------
    const places = {
      1: [[0, 0]],
      2: [-0.6, 0.6].map((y) => [0, y]),
      4: [-0.6, 0.6].flatMap((y) => [-0.5, 0.5].map((x) => [x, y])),
      8: [-0.6, 0.6].flatMap((y) => [-0.5, 0.5].flatMap((x) => [-0.3, 0.3].map((e) => [x, y + e]))),
    };
    const seuils = [0.18, 0.36, 0.52], // où ont lieu les divisions
      // Quand deux tailles se mélangent, seuls les petits manquent d’hémoglobine.
      remplissage = (taille) => (panne.melange && taille > 0 ? 1 : panne.fer * panne.globine);
    function lancerLot() {
      const taille = panne.melange ? (r() < 0.5 ? -1 : 1) : panne.neufs ? 0 : panne.taille,
        divisions = 2 - taille;
      lots.push({
        d: 0,
        // Trois files, pour que les lots d’une moelle pressée ne se cachent pas.
        file: [0, -0.12, 0.12][lances++ % 3],
        taille,
        divisions,
        plein: panne.neufs ? 1 : remplissage(taille),
        // Dans une moelle qui avorte, il en sort toujours quelques-unes.
        morts: Array.from({ length: 2 ** divisions }, () => panne.virus || r() < panne.meurt),
        phase: r() * 7,
      });
    }
    // Où en est une cellule d’un lot : place, rayon, couleur.
    function cellule(lot, i) {
      const faites = seuils.slice(0, lot.divisions).filter((s) => lot.d > s).length,
        n = 2 ** faites,
        dernier = seuils[faites - 1],
        t = faites ? Math.min(1, (lot.d - dernier) / 0.07) : 1,
        [x1, y1] = places[n][i],
        [x0, y0] = faites ? places[n / 2][i >> 1] : [x1, y1],
        rayons = [1, 0.8, 0.64, 0.5].map((x) => x * r0()),
        large = lot.taille > 0 ? rayonFinal(1) : rayons[faites];
      const rayon =
        rayons[Math.max(0, faites - 1)] +
        ((faites === lot.divisions ? large : rayons[faites]) - rayons[Math.max(0, faites - 1)]) * t;
      const rempli = Math.max(0, Math.min(1, (lot.d - 0.55) / 0.3));
      return {
        n,
        x: X(0.25 + 0.68 * lot.d) + (x0 + (x1 - x0) * t) * r0() * 2.1,
        y: Y(tapis + lot.file * Math.min(1, lot.d / 0.15)) + (y0 + (y1 - y0) * t) * r0() * 2.1,
        rayon,
        couleur: melanger(violet, melanger(pale, rouge, lot.plein), rempli),
        rempli,
      };
    }
    const mortEn = () => (panne.virus ? 0.4 : 0.62);
    function produire(dt) {
      if (panne.souches && du('lot', (dt * panne.cadence) / 2.6)) lancerLot();
      for (const lot of lots) lot.d += dt / 6;
      lots = lots.filter((lot) => {
        if (lot.d < 1) return true;
        lot.morts.forEach((mort, i) => {
          if (mort) return;
          const { x, y, rayon } = cellule({ ...lot, d: 0.999 }, i);
          grains.push({
            genre: 'rouge',
            jeune: true,
            x,
            y,
            v: entre(sang[0] + 0.045, sang[1] - 0.045),
            rayon,
            plein: lot.plein,
            phase: r() * 7,
            attente: i * 0.3, // l’une après l’autre
          });
        });
        return false;
      });
      // Le fer part de la réserve vers le tapis.
      if (du('camion', dt * 0.55)) {
        const place = panne.camions * 2;
        camions.push({ d: 0, charge: Math.floor(place) + (r() < place % 1 ? 1 : 0) });
      }
      for (const k of camions) k.d += (dt * tube.l) / 7;
      camions = camions.filter((k) => {
        if (surChemin(route(), k.d)) return true;
        for (let i = 0; i < k.charge; i++) montees.push({ t: -0.25 * i, u: 0.72 + 0.04 * i });
        return false;
      });
      for (const m of montees) m.t += dt / 0.9;
      montees = montees.filter((m) => m.t < 1);
    }
    const route = () => [
      [X(0.15), Y(0.5)],
      [X(0.72), Y(0.5)],
    ];

    // ---------- Sang ----------
    function circuler(dt) {
      const naitre = (genre, options) =>
        grains.push({
          genre,
          x: X(1) + 12,
          v: entre(sang[0] + 0.045, sang[1] - 0.045),
          phase: r() * 7,
          ...options,
        });
      if (du('rouge', (dt * 3.6 * panne.hb) / 14)) {
        const taille = panne.melange ? (r() < 0.5 ? -1 : 1) : panne.taille;
        naitre('rouge', { rayon: rayonFinal(taille), plein: remplissage(taille) });
      }
      if (du('plaquette', dt * 1.7 * panne.plaquettes)) naitre('plaquette');
      if (du('hapto', dt * 0.55 * panne.hapto)) naitre('hapto');
      const pas = (tube.l / 8.5) * dt,
        casser = (g) => {
          g.mort = true;
          for (let i = 0; i < 4; i++)
            grains.push({
              genre: 'miette',
              x: g.x + entre(-5, 5),
              v: g.v + entre(-0.03, 0.03),
              phase: r() * 7,
              vie: entre(1, 2.2),
            });
        };
      for (const g of [...grains]) {
        const but = Y(g.v);
        if (g.attente > 0) {
          g.attente -= dt;
          continue;
        }
        if (g.tombe) {
          g.y += dt * tube.h * 0.35;
          continue;
        }
        g.y ??= but;
        g.y += (but - g.y) * (1 - Math.exp(-dt * 3.2));
        if (g.y < Y(sang[0]) && g.x > X(0.5)) {
          // Il descend de la moelle par la porte.
          g.x += (X(porte) - g.x) * (1 - Math.exp(-dt * 6));
          continue;
        }
        const u = (g.x - tube.x) / tube.l,
          avant = u + pas / tube.l;
        if (g.genre === 'rouge' && u < 0.085) {
          // Au bout de sa vie : la réserve récupère son fer.
          g.v -= dt * 0.35;
          continue;
        }
        g.x -= pas;
        if (g.vie !== undefined) g.vie -= dt;
        if (g.genre !== 'rouge') continue;
        const passe = (ou) => avant > ou && u <= ou;
        if (panne.fuite && passe(0.42) && r() < 0.5) g.tombe = true;
        if (panne.casse === 'anticorps' && passe((g.ou ??= entre(0.25, 0.62))) && r() < 0.5)
          casser(g);
        if (panne.casse === 'rate' && passe(0.17) && r() < 0.65) casser(g);
        if (panne.casse === 'caillots' && passe(0.47)) {
          g.coupe = true;
          if (r() < 0.45) casser(g);
        }
      }
      grains = grains.filter(
        (g) =>
          !g.mort && !(g.vie < 0) && g.x > X(0) - 12 && g.v > 0.62 && !(g.tombe && g.y > Y(1.03)),
      );
    }
    function tourner(dt) {
      temps += dt;
      niveau += (panne.reserve - niveau) * (1 - Math.exp(-dt * 4));
      if (figee) return;
      produire(dt);
      circuler(dt);
    }

    // ---------- Dessin ----------
    function rond(x, y, rayon, fond, bord = '#0b1020') {
      c.beginPath();
      c.arc(x, y, rayon, 0, 7);
      c.fillStyle = fond;
      c.fill();
      c.strokeStyle = bord;
      c.lineWidth = 1.5;
      c.stroke();
    }
    // Contour bosselé d’une cellule mal formée.
    function difforme(x, y, rayon, phase, fond) {
      c.beginPath();
      for (let i = 0; i < 16; i++) {
        const a = (i * Math.PI) / 8,
          t = rayon * (1 + 0.24 * Math.sin(3 * a + phase) + 0.1 * Math.sin(2 * a - phase));
        c.lineTo(x + t * Math.cos(a), y + t * Math.sin(a));
      }
      c.closePath();
      c.fillStyle = fond;
      c.fill();
      c.strokeStyle = '#0b1020';
      c.lineWidth = 1.5;
      c.stroke();
    }
    function dessinerMoelle(p) {
      c.beginPath();
      c.roundRect(X(0.19), Y(0), X(1) - X(0.19), Y(0.6) - Y(0), 16);
      c.fillStyle = 'hsl(28 30% 60% / .13)';
      c.fill();
      c.strokeStyle = 'hsl(34 45% 74% / .8)';
      c.lineWidth = petit() ? 3 : 5;
      c.stroke();
      // La porte vers le sang.
      const demi = petit() ? 0.038 : 0.028;
      c.fillStyle = '#1a0d12';
      c.fillRect(
        X(porte - demi),
        Y(0.6) - 5,
        X(porte + demi) - X(porte - demi),
        Y(0.7) - Y(0.6) + 7,
      );
      c.lineWidth = 2;
      c.beginPath();
      for (const u of [porte - demi, porte + demi]) {
        c.moveTo(X(u), Y(0.6) - 3);
        c.lineTo(X(u), Y(sang[0]));
      }
      c.stroke();
      if (!p.souches) {
        // Une moelle vide ne contient plus que de la graisse.
        [
          [0.3, 0.2],
          [0.39, 0.38],
          [0.47, 0.17],
          [0.56, 0.36],
          [0.64, 0.18],
          [0.73, 0.35],
          [0.81, 0.17],
          [0.89, 0.36],
        ].forEach(([u, v], i) =>
          rond(X(u), Y(v), tube.h * (0.05 + 0.012 * (i % 3)), 'hsl(40 45% 82% / .28)', '#d9cfae66'),
        );
        return;
      }
      // La cellule souche, qui lance les lots.
      rond(X(0.25), Y(tapis), r0(), css(violet), '#f2f5fb');
      rond(X(0.25), Y(tapis), r0() * 0.5, '#4a3a92');
    }
    function dessinerLots() {
      for (const lot of lots) {
        const faites = seuils.slice(0, lot.divisions).filter((s) => lot.d > s).length;
        for (let i = 0; i < 2 ** faites; i++) {
          const q = cellule(lot, i),
            // La mort se décide à la fin des divisions ; avant, elle ne se voit pas.
            mort = lot.d > mortEn() && lot.morts[i],
            fini = mort ? Math.min(1, (lot.d - mortEn()) / 0.16) : 0;
          if (fini >= 1) continue;
          c.globalAlpha = 1 - fini * 0.8;
          const y = q.y + fini * tube.h * 0.1,
            fond = mort ? '#7b7f8f' : css(q.couleur);
          if (panne.difforme) difforme(q.x, y, q.rayon, lot.phase + i, fond);
          else rond(q.x, y, q.rayon * (1 - 0.3 * fini), fond);
          // Le noyau, qu’elle perd avant de sortir.
          if (lot.d < 0.9)
            rond(
              q.x,
              y,
              q.rayon * 0.52 * (1 - 0.4 * q.rempli) * (1 - Math.max(0, lot.d - 0.82) / 0.08),
              mort ? '#4c4f5c' : '#4a3a92',
              'transparent',
            );
          c.globalAlpha = 1;
        }
      }
      if (panne.virus)
        for (let i = 0; i < 6; i++) {
          const x = X(0.42 + 0.035 * i) + (calme ? 0 : Math.sin(temps * 1.7 + i * 2) * 4),
            y = Y(tapis + (i % 2 ? 0.14 : -0.15)) + (calme ? 0 : Math.cos(temps * 1.3 + i) * 4),
            t = petit() ? 4 : 6;
          c.strokeStyle = '#f7b0ff';
          c.lineWidth = 1.5;
          c.beginPath();
          for (let a = 0; a < 6; a++) {
            c.moveTo(x, y);
            c.lineTo(x + Math.cos(a * 1.05) * t * 1.7, y + Math.sin(a * 1.05) * t * 1.7);
          }
          c.stroke();
          rond(x, y, t, '#f7b0ff');
        }
    }
    function dessinerFer(p, roule) {
      // Les vieux globules rendent leur fer ici : la réserve est juste au-dessus du sang.
      const g = X(0.015),
        l = X(0.15) - g,
        h = Y(0.35),
        b = Y(0.62);
      c.fillStyle = 'hsl(33 60% 50% / .12)';
      c.beginPath();
      c.roundRect(g, h, l, b - h, 10);
      c.fill();
      c.save();
      c.clip();
      const surface = b - (b - h) * Math.min(1, (roule ? niveau : p.reserve) * 0.92);
      c.fillStyle = 'hsl(33 90% 60% / .55)';
      c.fillRect(g, surface, l, b - surface);
      c.fillStyle = '#ffb45c';
      const pas = petit() ? 9 : 14;
      for (let y = b - pas / 2, i = 0; y > surface + 2; y -= pas, i++)
        for (let x = g + (i % 2 ? pas : pas / 2); x < g + l; x += pas) {
          c.beginPath();
          c.arc(x, y, petit() ? 2 : 3, 0, 7);
          c.fill();
        }
      c.restore();
      c.strokeStyle = '#ffcf94';
      c.lineWidth = 2;
      c.beginPath();
      c.roundRect(g, h, l, b - h, 10);
      c.stroke();
      c.strokeStyle = '#ffcf9488';
      c.beginPath();
      for (const u of [0.05, 0.115]) {
        c.moveTo(X(u), b);
        c.lineTo(X(u), Y(sang[0]));
      }
      c.stroke();
      // La route du fer, dans la moelle.
      c.setLineDash([3, 6]);
      c.beginPath();
      for (const [i, [x, y]] of route().entries()) i ? c.lineTo(x, y + 6) : c.moveTo(x, y + 6);
      c.stroke();
      c.setLineDash([]);
      for (const { d, charge } of roule ? camions : []) {
        const point = surChemin(route(), d);
        if (!point) continue;
        const [x, y] = point,
          t = petit() ? 1.2 : 1.9;
        c.fillStyle = '#dfe6f5';
        c.beginPath();
        c.roundRect(x - 8 * t, y - 1 * t, 16 * t, 4.5 * t, 1.5);
        c.fill();
        for (const s of [-4.5, 4.5]) rond(x + s * t, y + 5 * t, 2 * t, '#8292af');
        for (let i = 0; i < charge; i++)
          rond(x + (i ? 4 : -4) * t, y - 4 * t, 3 * t, '#ffb45c', '#0b1020');
      }
      for (const { t, u } of roule ? montees : [])
        if (t > 0)
          rond(X(u), Y(0.48 + (tapis - 0.48) * t), petit() ? 3 : 5, `rgb(255 180 92 / ${1.2 - t})`);
      if (p.verrou) stopper(X(0.165), Y(0.5), petit() ? 9 : 13);
    }
    function dessinerRein(p) {
      const x = X(0.075),
        y = Y(0.14),
        t = Math.min(tube.h * 0.075, tube.l * 0.05);
      c.beginPath();
      c.moveTo(x + t * 0.5, y - t * 0.35);
      c.bezierCurveTo(x + t * 1.1, y - t * 1.5, x - t * 1.3, y - t * 1.6, x - t * 1.1, y);
      c.bezierCurveTo(
        x - t * 1.3,
        y + t * 1.6,
        x + t * 1.1,
        y + t * 1.5,
        x + t * 0.5,
        y + t * 0.35,
      );
      c.quadraticCurveTo(x + t * 0.1, y, x + t * 0.5, y - t * 0.35);
      c.fillStyle = p.epo < 0.5 ? '#4b4f60' : '#a3485a';
      c.fill();
      c.strokeStyle = p.epo < 0.5 ? '#9aa3b8' : '#ff9f9f';
      c.lineWidth = 2;
      c.stroke();
      if (p.epo > 0.2)
        fleche(
          [
            [X(0.125), y],
            [X(0.19 + 0.012 * p.epo), y],
          ],
          accent,
          (petit() ? 3 : 4) * p.epo,
        );
    }
    function dessinerVaisseau(p) {
      const h = Y(sang[0]),
        b = Y(sang[1]);
      c.fillStyle = `hsl(${350 + 55 * p.bilirubine} ${60 + 15 * p.bilirubine}% 50% / ${0.16 + 0.12 * p.bilirubine})`;
      c.fillRect(X(0), h, tube.l, b - h);
      c.strokeStyle = 'hsl(350 60% 62% / .8)';
      c.lineWidth = 2;
      const trou = p.fuite ? [0.39, 0.45] : null,
        demi = petit() ? 0.038 : 0.028;
      c.beginPath();
      for (const [de, a, y] of [
        [0, 0.05, h],
        [0.115, porte - demi, h],
        [porte + demi, 1, h],
        ...(trou
          ? [
              [0, trou[0], b],
              [trou[1], 1, b],
            ]
          : [[0, 1, b]]),
      ]) {
        c.moveTo(X(de), y);
        c.lineTo(X(a), y);
      }
      c.stroke();
      if (p.pansement) {
        // La fuite est refermée.
        c.save();
        c.translate(X(0.42), b);
        c.fillStyle = '#f0d9c0';
        c.strokeStyle = '#0b1020';
        c.lineWidth = 1.5;
        for (const a of [0.45, -0.45]) {
          c.save();
          c.rotate(a);
          c.beginPath();
          c.roundRect(-tube.l * 0.035, -tube.h * 0.016, tube.l * 0.07, tube.h * 0.032, 4);
          c.fill();
          c.stroke();
          c.restore();
        }
        c.restore();
      }
      if (p.casse === 'caillots') {
        // Des filaments tendus en travers du vaisseau, où les plaquettes s’accrochent.
        c.strokeStyle = '#e8dcc0';
        c.lineWidth = petit() ? 1.5 : 2.2;
        c.beginPath();
        for (let i = 0; i < 7; i++) {
          c.moveTo(X(0.44 + 0.011 * i), h);
          c.quadraticCurveTo(X(0.5 - 0.01 * i), (h + b) / 2, X(0.445 + 0.013 * ((i * 3) % 7)), b);
        }
        c.stroke();
        for (let i = 0; i < 12; i++)
          rond(
            X(0.45 + 0.0065 * ((i * 5) % 12)),
            h + ((b - h) * (i + 0.5)) / 12,
            petit() ? 2.6 : 3.8,
            '#fff3cf',
          );
      }
    }
    function dessinerGrain(g) {
      const { x } = g,
        y = g.y + (calme ? 0 : Math.sin(g.phase + temps * 2) * 1.5);
      if (g.genre === 'plaquette') return rond(x, y, petit() ? 2.4 : 3.6, '#fff3cf');
      if (g.genre === 'miette') return rond(x, y, petit() ? 1.8 : 2.6, '#ff4d5a', 'transparent');
      if (g.genre === 'hapto') {
        c.beginPath();
        c.arc(x, y, petit() ? 4 : 6, 0.8, 5.5);
        c.strokeStyle = '#7fdfe6';
        c.lineWidth = petit() ? 2 : 3;
        c.stroke();
        return;
      }
      const fond = css(melanger(pale, rouge, g.plein)),
        { rayon } = g;
      if (g.coupe) {
        // Schizocyte : un globule tranché.
        c.beginPath();
        c.arc(x, y, rayon, g.phase, g.phase + Math.PI);
        c.lineTo(
          x + Math.cos(g.phase + 0.5) * rayon * 0.35,
          y + Math.sin(g.phase + 0.5) * rayon * 0.35,
        );
        c.closePath();
        c.fillStyle = fond;
        c.fill();
        c.strokeStyle = '#0b1020';
        c.lineWidth = 1.5;
        c.stroke();
        return;
      }
      if (panne.difforme) difforme(x, y, rayon, g.phase, fond);
      else rond(x, y, rayon, fond);
      if (g.jeune && x > X(0.5)) {
        // Réticulocyte : un reste de filet bleu.
        c.strokeStyle = '#3d2fb0';
        c.lineWidth = petit() ? 1.4 : 2;
        c.beginPath();
        for (const e of [-0.4, 0.1, 0.55]) {
          c.moveTo(x - rayon * 0.6, y + rayon * e);
          c.lineTo(x - rayon * 0.1, y + rayon * (e - 0.3));
          c.lineTo(x + rayon * 0.55, y + rayon * (e + 0.05));
        }
        c.stroke();
      } else {
        // Moins il est rempli, plus son centre est pâle.
        c.beginPath();
        c.arc(x, y, rayon * (0.38 + 0.25 * (1 - g.plein)), 0, 7);
        c.fillStyle = g.plein > 0.75 ? '#c94a50' : '#fff0ec';
        c.fill();
      }
      if (panne.casse !== 'anticorps') return;
      c.strokeStyle = '#f2f5fb';
      c.lineWidth = 1.5;
      c.beginPath();
      for (let i = 0; i < 3; i++) {
        const a = g.phase + i * 2.1,
          t = petit() ? 4 : 6,
          [dx, dy] = [Math.cos(a), Math.sin(a)],
          [px, py] = [x + dx * (rayon + t * 0.6), y + dy * (rayon + t * 0.6)];
        c.moveTo(x + dx * (rayon + t), y + dy * (rayon + t));
        c.lineTo(px, py);
        c.lineTo(px - dx * t * 0.6 - dy * t * 0.5, py - dy * t * 0.6 + dx * t * 0.5);
        c.moveTo(px, py);
        c.lineTo(px - dx * t * 0.6 + dy * t * 0.5, py - dy * t * 0.6 - dx * t * 0.5);
      }
      c.stroke();
    }
    function dessiner() {
      if (!tube) return;
      // À l’arrêt, la machine ne montre rien du cas : la réserve suit la jauge que règle le joueur.
      const { ferritine } = etat,
        p = !figee
          ? panne
          : ferritine.connu
            ? { ...sain, reserve: [0.06, 0.55, 1][ferritine.but + 1] }
            : sain,
        police = petit() ? 12 : 16;
      c.save();
      c.beginPath();
      c.rect(X(0) - 2, Y(0) - 6, tube.l + 4, tube.h + 12);
      c.clip();
      dessinerMoelle(p);
      dessinerFer(p, !figee);
      dessinerRein(p);
      dessinerVaisseau(p);
      if (!figee) {
        dessinerLots();
        for (const g of grains) dessinerGrain(g);
      }
      c.restore();
      c.font = `700 ${police}px system-ui`;
      c.textBaseline = 'middle';
      c.lineWidth = 5;
      c.lineJoin = 'round';
      c.strokeStyle = '#0b1020';
      c.fillStyle = '#dfe6f5';
      const ecrire = (texte, u, v, cote = 'center') => {
        c.textAlign = cote;
        c.strokeText(texte, X(u), Y(v));
        c.fillText(texte, X(u), Y(v));
      };
      ecrire('Moelle', 0.215, petit() ? 0.07 : 0.055, 'left');
      ecrire('Rein', 0.075, petit() ? 0.275 : 0.26);
      ecrire('Fer', 0.083, 0.485);
      ecrire('Sang', 0.01, 0.965, 'left');
      if (figee) return;
      ecrire(
        `Hb ${panne.hb.toLocaleString('fr-FR', { maximumFractionDigits: 1 })} g/dL`,
        0.99,
        0.965,
        'right',
      );
      if (panne.jour !== null) ecrire(`Jour ${panne.jour}`, 0.5, 0.65);
    }
    return {
      dessiner,
      placer(t) {
        const h = Math.min(t.h, 400);
        tube = { ...t, y: t.y + (t.h - h) / 2, h };
        lots = [];
        grains = [];
        camions = [];
        montees = [];
        for (let i = 0; i < 170; i++) tourner(0.05);
      },
      poser(cas) {
        panne = { ...sain, ...cas?.panne };
        // La taille et les plaquettes tirées au sort pendant l’enquête restent celles du patient.
        if (cas?.id && !figee) {
          if (etat.vgm.connu && cas.panne.taille === undefined)
            panne.taille = Math.sign(etat.vgm.but);
          if (etat.plaquettes.connu && !cas.panne.fuite)
            panne.plaquettes = [Math.min(0.3, panne.plaquettes), 1, 1.8][etat.plaquettes.but + 1];
        }
        if (!cas || cas.id) this.remplir();
      },
      // Ce qui tournait dans le cas précédent ne doit pas tromper sur le nouveau.
      remplir() {
        lots = [];
        grains = [];
        camions = [];
        montees = [];
        niveau = panne.reserve;
        if (tube) for (let i = 0; i < 170; i++) tourner(0.05);
      },
      avancer(dt, options) {
        const reprise = figee && !options.figee;
        figee = options.figee;
        // Dès que la réponse est validée, la fabrique tourne à plein régime, sans attendre.
        if (reprise) this.remplir();
        const colle = 1 - Math.exp(-dt * 5);
        for (const k of cles) etat[k].v += (etat[k].but - etat[k].v) * colle;
        if (tube) tourner(dt);
      },
    };
  }

  lancerCours({ cle: 'fabrique', cours, questions: questionsDuCours, gestes, creerScene });
}
