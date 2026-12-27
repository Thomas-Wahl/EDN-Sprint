'use strict';

{
  // Ce que la synapse malade fait au son : haché quand le neurone s’emballe, martelé quand le vaisseau bat.
  // Quand le message s’éteint (« panne »), le moteur coupe une piste par mesure.
  function gener({ genre, pas, t, p, d, creuser }) {
    if (genre === 'orage' && p > 0.12) {
      const n = p > 0.65 ? 2 : 1;
      for (let i = 0; i < n; i++) creuser(t + (i * d) / n, 1 - 0.8 * p, (0.6 * d) / n);
    } else if (genre === 'battement' && pas % 4 === 0) creuser(t, 1 - 0.85 * p, d * 2.6);
  }

  // Le dessin : les terminaisons, ce qui traverse la fente, et la cellule qui reçoit.
  function decor({ c, teinte, accent, voile, hasard }) {
    let L, H, zone, formes; // terminaisons et cibles du niveau, en pixels
    const enX = (x) => zone.x + (zone.l * x) / 100,
      enY = (y) => zone.y + (zone.h * y) / 100;
    // Convertit la scène du niveau (en %) en contours prêts à peindre.
    function mouler({ terminaux, cibles, sang }, cadre) {
      ({ L, H, zone } = cadre);
      formes = {
        sang: sang && { haut: enY(sang.haut), bas: enY(sang.bas) },
        terminaux: terminaux.map(({ x, l, haut, bas, excite }) => {
          const cx = enX(x),
            w = (zone.l * l) / 200,
            a = Math.max(8, w * 0.2), // demi-largeur de l’axone
            y0 = haut ? enY(haut) : zone.y - 60,
            y1 = enY(bas),
            h = y1 - enY(haut ?? 0),
            col = y1 - h * 0.8, // où l’axone s’évase
            ventre = y1 - h * 0.32,
            contour = new Path2D();
          contour.moveTo(cx - a, y0);
          contour.lineTo(cx - a, col);
          contour.bezierCurveTo(cx - a, col + h * 0.2, cx - w, ventre - h * 0.22, cx - w, ventre);
          contour.bezierCurveTo(cx - w, y1 - h * 0.04, cx - w * 0.7, y1, cx - w * 0.45, y1);
          contour.lineTo(cx + w * 0.45, y1);
          contour.bezierCurveTo(cx + w * 0.7, y1, cx + w, y1 - h * 0.04, cx + w, ventre);
          contour.bezierCurveTo(cx + w, ventre - h * 0.22, cx + a, col + h * 0.2, cx + a, col);
          contour.lineTo(cx + a, y0);
          return { x: cx, w, a, y0, y1, h, col, ventre, excite, contour };
        }),
        cibles: cibles.map(({ x, l, haut, genre }) => ({
          x: enX(x) - (zone.l * l) / 200,
          l: (zone.l * l) / 100,
          y: enY(haut),
          genre,
        })),
      };
      // Chaque terminaison parle à la cellule placée dessous.
      for (const t of formes.terminaux)
        t.cible = formes.cibles.find((q) => t.x >= q.x && t.x <= q.x + q.l) ?? formes.cibles[0];
    }
    // Une vésicule et ses grains de messager.
    function vesicule(p, x, y, r) {
      p.beginPath();
      p.arc(x, y, r, 0, 7);
      p.fillStyle = `hsl(${teinte} 50% 26%)`;
      p.fill();
      p.stroke();
      p.fillStyle = accent;
      p.beginPath();
      for (let i = 0; i < 3; i++) {
        const q = (i / 3) * 6.28 + x;
        p.moveTo(x + Math.cos(q) * r * 0.45 + r * 0.18, y + Math.sin(q) * r * 0.45);
        p.arc(x + Math.cos(q) * r * 0.45, y + Math.sin(q) * r * 0.45, r * 0.18, 0, 7);
      }
      p.fill();
    }
    // Les récepteurs, plantés dans la membrane : deux battants et un passage.
    function recepteurs(p, x, l, y) {
      const pas = 34,
        n = Math.floor((l - 30) / pas);
      p.beginPath();
      for (let i = 0; i < n; i++) {
        const cx = x + l / 2 + (i - (n - 1) / 2) * pas;
        p.roundRect(cx - 7, y - 9, 5, 20, 2.5);
        p.roundRect(cx + 2, y - 9, 5, 20, 2.5);
      }
      p.fillStyle = `hsl(${teinte} 60% 62%)`;
      p.fill();
    }
    const corps = (p, { x, l, y }, bas = H + 30) => {
      const r = Math.min(26, l * 0.12);
      p.beginPath();
      p.moveTo(x, bas);
      p.lineTo(x, y + r);
      p.quadraticCurveTo(x, y, x + r, y);
      p.lineTo(x + l - r, y);
      p.quadraticCurveTo(x + l, y, x + l, y + r);
      p.lineTo(x + l, bas);
    };
    function peindre(p) {
      p.lineJoin = p.lineCap = 'round';
      for (const t of formes.terminaux) {
        p.fillStyle = `hsl(${teinte} 50% 17%)`;
        p.fill(t.contour);
        p.lineWidth = 1.4;
        p.strokeStyle = voile(0.8);
        const r = Math.max(5, Math.min(11, t.w * 0.11)),
          n = Math.floor((t.w * 1.5) / (r * 2.6));
        // Deux rangs de vésicules, contre la membrane.
        for (let i = 0; i < n * 2 - 1; i++) {
          const rang = i < n ? 0 : 1,
            k = rang ? i - n + 0.5 : i;
          vesicule(
            p,
            t.x + (k - (n - 1) / 2) * r * 2.6,
            t.y1 - r * 1.9 - rang * r * 2.6 + (hasard(i, 2) - 0.5) * r * 0.7,
            r,
          );
        }
        p.lineWidth = 3;
        p.strokeStyle = accent;
        p.stroke(t.contour);
      }
      for (const q of formes.cibles) {
        if (q.genre !== 'neurone') continue; // le muscle et le vaisseau bougent
        corps(p, q);
        p.fillStyle = `hsl(${teinte} 50% 17%)`;
        p.fill();
        p.lineWidth = 3;
        p.strokeStyle = accent;
        p.stroke();
        recepteurs(p, q.x, q.l, q.y);
      }
    }

    // L’influx descend l’axone, les vésicules s’ouvrent, le messager traverse la fente.
    function dessinerInflux(s, k, force) {
      const { x, w, a, y0, y1, cible } = s,
        descend = Math.min(1, k / 0.4),
        y = Math.max(y0, zone.y - 30) + descend * (y1 - Math.max(y0, zone.y - 30) - w * 0.25);
      if (k < 0.4) {
        c.lineCap = 'round';
        c.strokeStyle = voile(0.35 * force, 85);
        c.lineWidth = a * 1.7;
        c.beginPath();
        c.moveTo(x, y - 16);
        c.lineTo(x, y + 6);
        c.stroke();
        c.strokeStyle = `hsl(${teinte} 100% 94% / ${force})`;
        c.lineWidth = a * 0.7;
        c.stroke();
        return;
      }
      const part = (k - 0.4) / 0.6,
        n = Math.round(16 * force);
      c.fillStyle = `hsl(${teinte} 95% 86% / ${1 - part * 0.6})`;
      c.beginPath();
      for (let i = 0; i < n; i++) {
        const px = x + (hasard(i, 1) - 0.5) * w * 1.5 * (1 + part * 0.25),
          py = y1 + 2 + (cible.y - y1 - 6) * Math.min(1, part * (0.75 + hasard(i, 3) * 0.6));
        c.moveTo(px + 3.6, py);
        c.arc(px, py, 3.6, 0, 7);
      }
      c.fill();
    }
    // Le tracé de la cellule qui reçoit : des pointes serrées dans la crise, plates quand rien n’arrive.
    function dessinerTrace({ x, l, y }, battue, ampleur, serre) {
      const base = Math.min(H - 10, y + (zone.y + zone.h - y) * 0.86),
        h = Math.min(30, zone.h * 0.075) * ampleur;
      c.strokeStyle = `hsl(${teinte} 90% 88%)`;
      c.lineWidth = 2;
      c.lineJoin = 'round';
      c.beginPath();
      const large = 90 / serre;
      for (let px = 0; px <= l - 16; px += 3) {
        const k = (((px / large - battue * serre) % 1) + 1) % 1,
          rang = Math.floor(px / large - battue * serre),
          haut = 0.7 + 0.3 * hasard(rang, 1);
        const v =
          k < 0.12
            ? k / 0.12
            : k < 0.24
              ? 1 - ((k - 0.12) / 0.12) * 1.5
              : k < 0.36
                ? -0.5 + (k - 0.24) / 0.24
                : 0;
        c.lineTo(x + 8 + px, base - v * h * haut);
      }
      c.stroke();
    }
    // La fibre du muscle : ses stries se resserrent quand l’ordre passe.
    function dessinerMuscle(q, serre) {
      const { x, l } = q,
        y = q.y + serre * 7;
      corps(c, { x, l, y });
      c.fillStyle = `hsl(${teinte} 48% 22%)`;
      c.fill();
      c.save();
      c.clip();
      c.strokeStyle = voile(0.42);
      c.lineWidth = 3;
      c.beginPath();
      const pas = 17 - serre * 6;
      for (let px = x + l / 2 - Math.ceil(l / 2 / pas) * pas; px < x + l; px += pas) {
        c.moveTo(px, y);
        c.lineTo(px, H);
      }
      c.stroke();
      c.restore();
      corps(c, { x, l, y });
      c.strokeStyle = accent;
      c.lineWidth = 3;
      c.stroke();
      recepteurs(c, x, l, y);
    }
    // Un vaisseau couché : il gonfle à chaque battement, de plus en plus fort pendant la crise.
    // Il traverse toute la scène, derrière la boîte.
    function dessinerVaisseau(y, bas, courant, gonfle, r) {
      const x = -10,
        l = L + 20;
      c.fillStyle = `hsl(${teinte} 52% 18%)`;
      c.fillRect(x, y - gonfle, l, bas - y + 2 * gonfle);
      c.save();
      c.beginPath();
      c.rect(x, y - gonfle, l, bas - y + 2 * gonfle);
      c.clip();
      const pas = r * 3.4,
        n = Math.ceil(l / pas) + 2;
      c.strokeStyle = voile(0.7);
      c.fillStyle = `hsl(${teinte} 45% 34%)`;
      c.lineWidth = 1.3;
      for (let i = 0; i < n; i++) {
        const rang = i - Math.floor(courant);
        c.beginPath();
        c.ellipse(
          x + (i - 1 + (courant % 1) + hasard(rang, 1) * 0.5) * pas,
          y + (bas - y) * (0.22 + 0.56 * hasard(rang, 3)),
          r,
          r * 0.62,
          hasard(rang, 4) * 3,
          0,
          7,
        );
        c.fill();
        c.stroke();
      }
      c.restore();
      c.strokeStyle = accent;
      c.lineWidth = 3;
      c.beginPath();
      c.moveTo(x, y - gonfle);
      c.lineTo(x + l, y - gonfle);
      c.moveTo(x, bas + gonfle);
      c.lineTo(x + l, bas + gonfle);
      c.stroke();
    }
    function dessiner({ genre, bat, battue: b, p, drop }) {
      // L’onde du drop part de la fente.
      if (drop) {
        c.strokeStyle = voile(0.5 * drop);
        c.lineWidth = 10 * drop;
        c.beginPath();
        c.arc(zone.x + zone.l / 2, zone.y + zone.h * 0.62, (1 - drop) * L * 0.6, 0, 7);
        c.stroke();
      }
      const force = genre === 'panne' ? 1 - 0.95 * p : 1; // ce qui passe encore
      if (formes.sang) {
        // La lévodopa quitte le sang pour le neurone.
        const { haut, bas } = formes.sang;
        dessinerVaisseau(haut, bas, b * 0.4, 0, Math.max(4, (bas - haut) * 0.13));
        const s = formes.terminaux[0];
        c.fillStyle = `hsl(${teinte} 95% 86% / ${0.35 + 0.65 * force})`;
        for (let i = 0; i < Math.round(5 * force); i++) {
          const k = (b * 0.5 + i / 5) % 1;
          c.beginPath();
          c.arc(s.x + (hasard(i, 6) - 0.5) * s.a, bas + 4 + k * s.h * 0.3, 3.4, 0, 7);
          c.fill();
        }
      }
      for (const q of formes.cibles) {
        if (q.genre === 'muscle') dessinerMuscle(q, bat * force);
        else if (q.genre === 'vaisseau')
          dessinerVaisseau(
            q.y,
            zone.y + zone.h - 6,
            b * 0.35,
            bat * (1.5 + 11 * p),
            Math.max(5, zone.h * 0.022),
          );
        else {
          // La cellule s’éclaire à chaque message reçu.
          const eclat =
            genre === 'orage' ? 0.08 + bat * 0.12 + p * (0.12 + 0.2 * bat) : 0.22 * force;
          corps(c, q);
          c.fillStyle = voile(eclat, 80);
          c.fill();
          dessinerTrace(
            q,
            b,
            genre === 'orage' ? 0.35 + p * 1.1 : force * 0.8,
            genre === 'orage' ? 1 + Math.round(p * 3) : 1,
          );
        }
      }
      for (const s of formes.terminaux) {
        // Le neurone qui s’emballe tire deux, puis quatre fois par temps ; son frein garde le pas.
        const vite = s.excite ? (p > 0.65 ? 4 : p > 0.3 ? 2 : 1) : 1;
        for (let i = 0; i < 2; i++) {
          // L’influx d’avant finit sa course dans la fente.
          const k = ((b * vite) % 1) * 0.5 + i * 0.5;
          dessinerInflux(s, k, s.excite || genre !== 'orage' ? force : 0.6);
        }
      }
    }
    return { mouler, peindre, dessiner };
  }

  jeuDePoints({
    id: 'la-synapse',
    nom: 'La synapse',
    legende: 'Un verrou : il bloque. Un plus : il stimule.',
    maitrise: 'Synapse maîtrisée',
    gener,
    decor,
  });
}
