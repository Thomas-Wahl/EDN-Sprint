'use strict';

{
  // L’intrus ronge le son par vagues de trois doubles croches, de plus en plus creuses.
  function gener({ pas, t, p, d, creuser }) {
    if (p > 0.1 && pas % 3 === 0) creuser(t, 1 - 0.65 * p, d * 1.9);
  }

  // Le dessin : un terrain (cellule, champignon ou corps), et des intrus qui cherchent la porte. Quand la
  // réponse est trouvée, ils foncent d’étape en étape et s’écrasent, au drop, sur celle que le médicament
  // ferme. Sans réponse, ils vont jusqu’au bout et se multiplient.
  function decor({ c, teinte, accent, voile, hasard, borner, calme }) {
    const nombre = 7,
      encre = '#0b1020',
      intruse = (a = 1, clair = 78) => `hsl(288 85% ${clair}% / ${a})`;
    let L, H, zone, scene, points, rayon, trajets;
    const enX = (x) => zone.x + (zone.l * x) / 100,
      enY = (y) => zone.y + (zone.h * y) / 100;

    function mouler(laScene, cadre, lesPoints) {
      scene = laScene;
      points = lesPoints;
      ({ L, H, zone } = cadre);
      rayon = Math.max(6.5, Math.min(12, zone.h * 0.028));
      trajets = new Map();
    }

    // Le chemin des intrus : ils longent le haut du terrain jusqu’à la porte, puis passent par les étapes.
    function trajet(carte) {
      const deja = trajets.get(carte);
      if (deja) return deja;
      const route = carte?.route ?? scene.route,
        haut = zone.y + Math.max(rayon * 1.2, zone.h * 0.035),
        porte = [enX(points[route[0]].x), haut],
        etapes = route.map((k) => [enX(points[k].x), enY(points[k].y)]);
      let P = [[Math.min(L - 10, zone.x + zone.l * 1.05), haut], porte, ...etapes];
      // Trois passes qui arrondissent les angles.
      for (let n = 0; n < 3; n++)
        P = [
          P[0],
          ...P.slice(1).flatMap(([x, y], i) => {
            const [a, b] = P[i];
            return [
              [a * 0.75 + x * 0.25, b * 0.75 + y * 0.25],
              [a * 0.25 + x * 0.75, b * 0.25 + y * 0.75],
            ];
          }),
          P.at(-1),
        ];
      let s = 0;
      const suite = P.map(([x, y], i) => {
          if (i) s += Math.hypot(x - P[i - 1][0], y - P[i - 1][1]);
          return { x, y, s };
        }),
        // L’endroit du chemin le plus proche d’un point, après le précédent.
        proche = ([x, y], apres) =>
          suite.reduce(
            (m, q) =>
              q.s >= apres && Math.hypot(q.x - x, q.y - y) < Math.hypot(m.x - x, m.y - y) ? q : m,
            suite.at(-1),
          ).s,
        t = { suite, bout: s, porte: proche(porte, 0), arrets: {} };
      let avant = t.porte;
      route.forEach((k, i) => (avant = t.arrets[k] = proche(etapes[i], avant)));
      trajets.set(carte, t);
      return t;
    }
    function lieu({ suite }, s) {
      const i = Math.max(
          1,
          suite.findIndex((q) => q.s >= s),
        ),
        a = suite[i - 1],
        b = suite[i],
        k = borner((s - a.s) / (b.s - a.s || 1));
      return { x: a.x + (b.x - a.x) * k, y: a.y + (b.y - a.y) * k };
    }
    // Trace le chemin entre deux distances.
    function tracer(p, { suite }, de, a) {
      p.beginPath();
      for (const q of suite) if (q.s >= de && q.s <= a) p.lineTo(q.x, q.y);
      p.stroke();
    }

    // ---------- Les intrus ----------
    // Une couronne de piquants : longueur, largeur, et boule au bout.
    function piquants(p, n, r, long, boule) {
      p.beginPath();
      for (let i = 0; i < n; i++) {
        const q = (i / n) * 6.283;
        p.moveTo(Math.cos(q) * r, Math.sin(q) * r);
        p.lineTo(Math.cos(q) * (r + long), Math.sin(q) * (r + long));
      }
      p.stroke();
      if (!boule) return;
      p.beginPath();
      for (let i = 0; i < n; i++) {
        const q = (i / n) * 6.283;
        p.moveTo(Math.cos(q) * (r + long) + boule, Math.sin(q) * (r + long));
        p.arc(Math.cos(q) * (r + long), Math.sin(q) * (r + long), boule, 0, 7);
      }
      const plein = p.fillStyle;
      p.fillStyle = p.strokeStyle;
      p.fill();
      p.fillStyle = plein;
    }
    const rond = (p, r, ry = r) => {
      p.beginPath();
      p.ellipse(0, 0, r, ry, 0, 0, 7);
      p.fill();
      p.stroke();
    };
    const formes = {
      vih(p, r) {
        piquants(p, 9, r * 0.8, r * 0.3, r * 0.13);
        rond(p, r * 0.8);
        // Sa capside, en cône.
        p.beginPath();
        p.moveTo(-r * 0.42, -r * 0.3);
        p.quadraticCurveTo(r * 0.2, -r * 0.5, r * 0.45, 0);
        p.quadraticCurveTo(r * 0.2, r * 0.5, -r * 0.42, r * 0.3);
        p.closePath();
        p.stroke();
      },
      herpes(p, r) {
        piquants(p, 16, r * 0.92, r * 0.16);
        rond(p, r * 0.92);
        p.beginPath();
        for (let i = 0; i < 6; i++)
          p.lineTo(Math.cos(i * 1.047) * r * 0.5, Math.sin(i * 1.047) * r * 0.5);
        p.closePath();
        p.stroke();
      },
      grippe(p, r) {
        piquants(p, 14, r * 0.75, r * 0.32);
        rond(p, r * 0.75);
        p.beginPath();
        for (const y of [-0.28, 0, 0.28]) {
          p.moveTo(-r * 0.36, y * r);
          p.lineTo(r * 0.36, y * r);
        }
        p.stroke();
      },
      covid(p, r) {
        piquants(p, 8, r * 0.66, r * 0.36, r * 0.2);
        rond(p, r * 0.7);
      },
      hepatite(p, r) {
        rond(p, r * 0.92);
        p.beginPath();
        p.arc(0, 0, r * 0.5, 0, 7);
        p.stroke();
      },
      // Le parasite du paludisme, en croissant.
      plasmodium(p, r) {
        p.beginPath();
        p.moveTo(-r * 1.15, r * 0.35);
        p.quadraticCurveTo(0, -r * 1.35, r * 1.15, r * 0.35);
        p.quadraticCurveTo(0, -r * 0.25, -r * 1.15, r * 0.35);
        p.fill();
        p.stroke();
      },
      amibe(p, r) {
        p.beginPath();
        for (let i = 0; i <= 24; i++) {
          const q = (i / 24) * 6.283,
            d = r * (0.9 + 0.2 * Math.sin(q * 3 + 1) + 0.12 * Math.sin(q * 5));
          p.lineTo(Math.cos(q) * d, Math.sin(q) * d);
        }
        p.fill();
        p.stroke();
        p.beginPath();
        p.arc(r * 0.15, 0, r * 0.32, 0, 7);
        p.stroke();
      },
      ver(p, r) {
        const l = p.lineWidth;
        for (const [couleur, large] of [
          [p.strokeStyle, r * 0.55],
          [p.fillStyle, r * 0.55 - l * 1.6],
        ]) {
          p.beginPath();
          for (let x = -1.5; x <= 1.5; x += 0.1) p.lineTo(x * r, Math.sin(x * 2.6) * r * 0.4);
          p.lineWidth = Math.max(1, large);
          p.strokeStyle = couleur;
          p.stroke();
        }
        p.lineWidth = l;
      },
      // Une douve, en feuille.
      douve(p, r) {
        p.beginPath();
        p.moveTo(-r * 1.3, 0);
        p.quadraticCurveTo(-r * 0.2, -r, r * 1.2, 0);
        p.quadraticCurveTo(-r * 0.2, r, -r * 1.3, 0);
        p.fill();
        p.stroke();
        p.beginPath();
        p.moveTo(-r * 0.7, 0);
        p.lineTo(r * 0.7, 0);
        p.stroke();
      },
      sarcopte(p, r) {
        p.beginPath();
        for (const s of [-1, 1])
          for (const x of [-0.55, -0.2, 0.25, 0.6]) {
            p.moveTo(x * r, s * r * 0.5);
            p.lineTo(x * r * 1.5, s * r * 1.05);
          }
        p.stroke();
        rond(p, r * 0.9, r * 0.68);
      },
    };
    function intrus(genre, x, y, r, tourne, alpha = 1) {
      c.save();
      c.translate(x, y);
      c.rotate(tourne);
      c.globalAlpha = alpha;
      c.lineWidth = Math.max(1.3, r * 0.15);
      c.lineCap = c.lineJoin = 'round';
      c.strokeStyle = intruse();
      c.fillStyle = 'hsl(288 48% 24%)';
      formes[genre](c, r);
      c.restore();
    }

    // ---------- Les terrains ----------
    const boite = (p, x, y, l, h, r) => {
      p.beginPath();
      p.roundRect(x, y, l, h, r);
    };
    // Une double hélice couchée.
    function helice(p, x, y, l, h) {
      for (const s of [-1, 1]) {
        p.beginPath();
        for (let k = 0; k <= 1.001; k += 0.03)
          p.lineTo(x + (k - 0.5) * l, y + s * Math.sin(k * 15.7) * h);
        p.stroke();
      }
    }
    // Des globules rouges dans un vaisseau couché.
    function vaisseau(p, y, bas) {
      const r = Math.max(6, (bas - y) * 0.2);
      p.fillStyle = `hsl(${teinte} 52% 18%)`;
      p.fillRect(-10, y, L + 20, bas - y);
      p.fillStyle = `hsl(${teinte} 45% 32%)`;
      p.strokeStyle = voile(0.55);
      p.lineWidth = 1.3;
      for (let i = 0; i * r * 3 < L; i++) {
        p.beginPath();
        p.ellipse(
          (i + hasard(i, 1) * 0.6) * r * 3,
          y + (bas - y) * (0.25 + 0.5 * hasard(i, 3)),
          r,
          r * 0.62,
          hasard(i, 4) * 3,
          0,
          7,
        );
        p.fill();
        p.stroke();
      }
      p.strokeStyle = accent;
      p.lineWidth = 3;
      p.beginPath();
      p.moveTo(-10, y);
      p.lineTo(L + 10, y);
      p.moveTo(-10, bas);
      p.lineTo(L + 10, bas);
      p.stroke();
    }
    const terrains = {
      cellule(p) {
        const haut = enY(20),
          bas = enY(scene.bas ?? 92);
        boite(p, zone.x + 2, haut, zone.l - 4, bas - haut, Math.min(46, zone.l * 0.1));
        p.fillStyle = `hsl(${teinte} 50% 16%)`;
        p.fill();
        p.lineWidth = 6;
        p.strokeStyle = voile(0.28);
        p.stroke();
        p.lineWidth = 2.4;
        p.strokeStyle = accent;
        p.stroke();
        // Les récepteurs de la membrane, sur le dessus.
        p.beginPath();
        for (let x = zone.x + 50; x < zone.x + zone.l - 44; x += 26) {
          p.roundRect(x - 5, haut - 8, 4, 14, 2);
          p.roundRect(x + 1, haut - 8, 4, 14, 2);
        }
        p.fillStyle = `hsl(${teinte} 60% 62%)`;
        p.fill();
        const { noyau } = scene;
        if (!noyau) return;
        const [x, y, l, h] = noyau;
        p.beginPath();
        p.ellipse(enX(x), enY(y), (zone.l * l) / 200, (zone.h * h) / 200, 0, 0, 7);
        p.fillStyle = `hsl(${teinte} 48% 23%)`;
        p.fill();
        p.lineWidth = 2;
        p.setLineDash([12, 6]);
        p.stroke();
        p.setLineDash([]);
        p.strokeStyle = voile(0.45);
        p.lineWidth = 1.8;
        const dy = (zone.h * h) / 200 - 9;
        helice(p, enX(x), enY(y) - dy + 4, zone.l * l * 0.005, 4);
        helice(p, enX(x), enY(y) + dy - 4, zone.l * l * 0.005, 4);
      },
      champignon(p) {
        const haut = enY(20),
          e = Math.max(9, zone.h * 0.04), // demi-épaisseur de la paroi
          membrane = enY(44),
          x = zone.x + 3,
          l = zone.l - 6;
        // La paroi : un treillis serré, tout autour.
        boite(p, x, haut - e, l, H - haut + 80, 40);
        p.fillStyle = `hsl(${teinte} 45% 20%)`;
        p.fill();
        p.save();
        p.clip();
        p.strokeStyle = voile(0.3);
        p.lineWidth = 1.4;
        p.beginPath();
        for (let i = -H; i < l + H; i += 11) {
          p.moveTo(x + i, haut - e);
          p.lineTo(x + i + H, haut - e + H);
          p.moveTo(x + i, haut - e);
          p.lineTo(x + i - H, haut - e + H);
        }
        p.stroke();
        p.restore();
        p.strokeStyle = accent;
        p.lineWidth = 2.4;
        boite(p, x, haut - e, l, H - haut + 80, 40);
        p.stroke();
        // L’intérieur, sous la membrane.
        boite(p, x + e * 1.6, membrane, l - e * 3.2, H, 26);
        p.fillStyle = `hsl(${teinte} 50% 14%)`;
        p.fill();
        p.lineWidth = 6;
        p.strokeStyle = voile(0.28);
        p.stroke();
        p.lineWidth = 2;
        p.strokeStyle = accent;
        p.stroke();
        // La chaîne de fabrication de l’ergostérol, qui monte jusqu’à la membrane.
        const y = enY(68),
          bout = enX(94);
        p.strokeStyle = voile(0.75);
        p.lineWidth = 2.4;
        p.lineCap = p.lineJoin = 'round';
        p.beginPath();
        p.moveTo(enX(8), y);
        p.lineTo(bout - 14, y);
        p.quadraticCurveTo(bout, y, bout, y - 14);
        p.lineTo(bout, membrane + 8);
        p.moveTo(bout - 6, membrane + 16);
        p.lineTo(bout, membrane + 7);
        p.lineTo(bout + 6, membrane + 16);
        p.stroke();
        p.strokeStyle = voile(0.45);
        p.lineWidth = 1.8;
        helice(p, enX(25), enY(92), zone.l * 0.42, 9);
      },
      corps(p) {
        // La peau : ses deux couches et ses poils. Dessous, l’intérieur du corps.
        const peau = enY(20),
          e = Math.max(12, zone.h * 0.055);
        p.fillStyle = `hsl(${teinte} 48% 11%)`;
        p.fillRect(zone.x, peau, zone.l, enY(84) - peau);
        p.fillStyle = `hsl(${teinte} 45% 20%)`;
        p.fillRect(zone.x, peau - e, zone.l, e * 2);
        p.strokeStyle = accent;
        p.lineWidth = 2.4;
        p.beginPath();
        p.moveTo(zone.x, peau - e);
        p.lineTo(zone.x + zone.l, peau - e);
        for (let x = 12; x < zone.l; x += 37) {
          p.moveTo(zone.x + x, peau - e);
          p.quadraticCurveTo(zone.x + x + 2, peau - e - 9, zone.x + x + 9, peau - e - 12);
        }
        p.stroke();
        p.strokeStyle = voile(0.5);
        p.beginPath();
        for (let x = 0; x <= zone.l; x += 6)
          p.lineTo(zone.x + x, peau + e + Math.sin(x * 0.16) * 3);
        p.stroke();
        // L’intestin, en lacets.
        const g = enX(4),
          d = enX(46),
          y = enY(44),
          h = zone.h * 0.085;
        const tube = () => {
          p.beginPath();
          p.moveTo(d, y - h);
          p.lineTo(g + h, y - h);
          p.arc(g + h, y, h, -1.5708, 1.5708, true);
          p.lineTo(d - h, y + h);
        };
        p.lineCap = 'round';
        tube();
        p.lineWidth = h * 1.5;
        p.strokeStyle = accent;
        p.stroke();
        p.lineWidth = h * 1.5 - 4;
        p.strokeStyle = `hsl(${teinte} 48% 19%)`;
        p.stroke();
        p.lineCap = 'butt';
        // Le foie.
        const X = (k) => enX(53 + 45 * k),
          Y = (k) => enY(33 + 45 * k);
        p.beginPath();
        p.moveTo(X(0.04), Y(0.2));
        p.bezierCurveTo(X(0.2), Y(-0.06), X(0.8), Y(-0.06), X(1), Y(0.16));
        p.bezierCurveTo(X(1.02), Y(0.5), X(0.6), Y(0.6), X(0.5), Y(0.92));
        p.bezierCurveTo(X(0.3), Y(1.08), X(0.02), Y(1), X(0), Y(0.7));
        p.closePath();
        p.fillStyle = `hsl(${teinte} 46% 22%)`;
        p.fill();
        p.lineWidth = 2.4;
        p.strokeStyle = accent;
        p.stroke();
        vaisseau(p, enY(84), Math.min(H - 3, enY(100)));
      },
    };
    function peindre(p) {
      p.lineJoin = p.lineCap = 'round';
      terrains[scene.genre](p);
    }

    // ---------- Les filaments du champignon ----------
    // Ils partent de la paroi et des bords, se ramifient, et portent une spore au bout.
    function filaments(pousse, casse) {
      const n = Math.max(6, Math.round(L / 110));
      c.lineCap = c.lineJoin = 'round';
      c.strokeStyle = intruse(0.85 * (1 - casse));
      c.fillStyle = intruse(1 - casse, 84);
      for (let i = 0; i < n; i++) {
        const cote = i % 3, // du haut du terrain, de la droite, de la gauche
          pas = Math.max(9, H * 0.028),
          brins = 22,
          vu = pousse * brins * (0.7 + 0.3 * hasard(i, 1));
        let x = cote === 0 ? enX(12 + 76 * hasard(i, 2)) : cote === 1 ? L : 0,
          y = cote === 0 ? enY(20) - Math.max(9, zone.h * 0.04) : H * (0.15 + 0.8 * hasard(i, 3)),
          q = cote === 0 ? -1.57 + (hasard(i, 4) - 0.5) * 1.6 : cote === 1 ? 3.14 : 0;
        c.lineWidth = 3.2;
        for (let k = 0; k < vu; k++) {
          q += (hasard(i * 31 + k, 5) - 0.5) * 0.9;
          // Arrêté, il se brise : chaque brin tombe de son côté.
          const part = Math.min(1, vu - k),
            dx = casse * (hasard(k, i) - 0.5) * 60,
            dy = casse * casse * (40 + 60 * hasard(i, k)),
            nx = x + Math.cos(q) * pas * part,
            ny = y + Math.sin(q) * pas * part;
          c.beginPath();
          c.moveTo(x + dx, y + dy);
          c.lineTo(nx + dx, ny + dy);
          if (k % 3 === 2) {
            const r = q + (k % 2 ? 0.9 : -0.9);
            c.lineTo(
              nx + dx + Math.cos(r) * pas * 1.5 * part,
              ny + dy + Math.sin(r) * pas * 1.5 * part,
            );
          }
          c.stroke();
          x = nx;
          y = ny;
        }
        if (vu > 0.5 && !casse) {
          c.beginPath();
          c.arc(x, y, 5.5, 0, 7);
          c.fill();
        }
      }
    }

    // ---------- Une image ----------
    function dessiner({ t, carte: a, battue: b, bat, p, drop, fin, temps }) {
      const trouve = a?.fini && a.sonne !== undefined,
        champignon = scene.genre === 'champignon';
      // Le nom de l’intrus, du côté où il y a le plus de place à côté de l’essaim.
      const nommer = (texte, x, y, large) => {
        const gauche = x - large - 8,
          droite = L - x - large - 8,
          place = Math.max(gauche, droite),
          px = Math.max(13, Math.min(17, zone.h * 0.04));
        police(c, px, 750);
        const l = c.measureText(texte).width;
        if (l > place) police(c, (px * place) / l, 750);
        c.textAlign = gauche > droite ? 'right' : 'left';
        c.textBaseline = 'middle';
        c.lineWidth = 5;
        c.strokeStyle = encre;
        const bord = gauche > droite ? x - large : x + large;
        c.strokeText(texte, bord, y);
        c.fillStyle = intruse(1, 88);
        c.fillText(texte, bord, y);
      };
      if (champignon) {
        if (!a) return filaments(0.35, 0);
        const p0 = borner((a.fini - a.ouverte) / (a.prevue - a.ouverte)),
          k = trouve ? (calme ? 1 : borner((t - fin) / 0.9)) : 0,
          rate = !trouve && a.sonne ? borner((t - a.sonne) / (temps * 4)) : 0;
        if (trouve && k >= 1) return;
        filaments(trouve ? 0.15 + 0.5 * p0 : 0.15 + 0.5 * p + 0.35 * rate, k);
        return;
      }
      const chemin = trajet(a?.x),
        genre = a?.x.intrus ?? scene.intrus,
        nom = a?.x.nom ?? scene.nom,
        // Chacun garde sa place dans l’essaim.
        ecart = Math.min(rayon * 2.1, zone.l * 0.05),
        place = (i) => [
          ((i % 2 ? 1 : -1) * Math.ceil(i / 2) + (hasard(i, 11) - 0.5) * 0.5) * ecart,
          (hasard(i, 13) - 0.5) * rayon * 1.4,
        ],
        poser = (i, s, serre = 1, alpha = 1) => {
          const { x, y } = lieu(chemin, s),
            [dx, dy] = place(i),
            saut = calme ? 0 : Math.sin(b * 3.14 + i * 1.9) * rayon * 0.35;
          intrus(genre, x + dx * serre, y + dy * serre + saut, rayon, b * 0.2 + i * 1.3, alpha);
        };
      if (!a) {
        for (let i = 0; i < 4; i++) poser(i, chemin.porte * 0.45);
        return;
      }
      if (trouve) {
        // Les arrêts, dans l’ordre du chemin. S’il y en a deux, un intrus passe le premier et bute sur le second.
        const arrets = a.x.effets.map((k) => chemin.arrets[k]).sort((x, y) => x - y),
          arretDe = (i) => arrets[i % 4 === 3 ? 1 + (i > 3 ? 1 : 0) : 0] ?? arrets.at(-1),
          p0 = borner((a.fini - a.ouverte) / (a.prevue - a.ouverte)),
          depart = chemin.porte * p0,
          k = calme ? (t >= fin ? 1 : 0) : borner((t - a.fini) / Math.max(0.1, fin - a.fini)),
          elan = k ** 1.8;
        // Le chemin parcouru reste marqué, pour lire l’ordre des étapes.
        c.lineWidth = 3;
        c.lineCap = 'round';
        c.setLineDash([1, 8]);
        c.strokeStyle = intruse(0.8);
        tracer(c, chemin, chemin.porte, depart + (arrets.at(-1) - depart) * elan);
        c.setLineDash([]);
        if (k < 1) {
          for (let i = 0; i < nombre; i++)
            poser(i, depart + (arretDe(i) - depart) * elan, 1 - 0.7 * k);
          return;
        }
        // Le choc, au drop.
        const u = calme ? 1 : (t - fin) / 0.75;
        if (u >= 1) return;
        for (let i = 0; i < nombre; i++) {
          const { x, y } = lieu(chemin, arretDe(i));
          c.strokeStyle = intruse(1 - u);
          c.lineWidth = 3 * (1 - u) + 1;
          c.beginPath();
          for (let j = 0; j < 5; j++) {
            const q = hasard(i * 7 + j, 3) * 6.283,
              d = rayon * (2 + 9 * hasard(j, i)) * (1 - (1 - u) ** 2);
            c.moveTo(x + Math.cos(q) * d, y + Math.sin(q) * d);
            c.lineTo(x + Math.cos(q) * (d + rayon * 0.8), y + Math.sin(q) * (d + rayon * 0.8));
          }
          c.stroke();
        }
        if (drop) {
          c.strokeStyle = voile(0.8 * drop, 85);
          c.lineWidth = 8 * drop;
          for (const s of arrets) {
            const { x, y } = lieu(chemin, s);
            c.beginPath();
            c.arc(x, y, 20 + (1 - drop) * zone.l * 0.42, 0, 7);
            c.stroke();
          }
        }
        return;
      }
      if (a.sonne) {
        // Personne ne les arrête : tout le chemin, puis ils se multiplient.
        const k = calme ? 1 : (t - a.sonne) / (temps * 4);
        c.lineWidth = 3;
        c.setLineDash([1, 8]);
        c.strokeStyle = intruse(0.8);
        tracer(c, chemin, chemin.porte, chemin.porte + (chemin.bout - chemin.porte) * borner(k));
        c.setLineDash([]);
        if (k < 1) {
          for (let i = 0; i < nombre; i++)
            poser(
              i,
              chemin.porte + (chemin.bout - chemin.porte) * borner(k * 1.15 - i * 0.02),
              0.8,
            );
          return;
        }
        const n = Math.round(zone.l / 22);
        for (let i = 0; i < n; i++) {
          const nait = calme ? 1 : borner((k - 1) * 5 - hasard(i, 21));
          if (!nait) continue;
          intrus(
            genre,
            enX(5 + 90 * hasard(i, 22)),
            enY(26 + 64 * hasard(i, 23)),
            rayon * nait * (1 + bat * 0.15),
            i + b * 0.2,
          );
        }
        return;
      }
      // Ils longent le terrain, de plus en plus nombreux, vers la porte.
      const s = chemin.porte * (calme ? Math.floor(p * 5) / 5 : p),
        n = 2 + Math.floor(p * (nombre - 1.01));
      for (let i = 0; i < n; i++) poser(i, s);
      if (nom) {
        const { x, y } = lieu(chemin, s);
        nommer(nom, x, y, ecart * n * 0.55 + rayon);
      }
    }
    return { mouler, peindre, dessiner };
  }

  jeuDePoints({
    id: 'l-invasion',
    nom: 'L’invasion',
    legende: 'Trouve l’étape à fermer, et l’intrus s’y écrase.',
    maitrise: 'Invasion stoppée',
    elan: 2.2,
    gener,
    decor,
  });
}
