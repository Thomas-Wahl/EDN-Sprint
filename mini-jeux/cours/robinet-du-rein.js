'use strict';

// Scène du cours « Le robinet du rein » : un tube, l’urine en haut, le sang en bas, et entre les
// deux un robinet que l’aldostérone ouvre et ferme. Le déroulé du cours est dans moteur.js.
{
  const leRobinet = {
    nom: 'Voici le robinet',
    coup: 'L’aldostérone l’ouvre et le ferme.',
    curseur: 'Ouverture du robinet',
    bouts: ['Fermé', 'Ouvert'],
    regler(x, { regler, eteindre }) {
      const r = x / 50 - 1;
      regler('aldosterone', r);
      for (const k of ['sel', 'potassium', 'acide']) regler(k, -r);
      for (const k of ['volume', 'renine']) eteindre(k);
    },
  };
  const gestes = [
    {
      ...leRobinet,
      consigne: 'Ouvre-le en grand.',
      depart: 50,
      but: (x) => x >= 96,
      retenir: 'Ouvert : le sel rentre dans le sang, le potassium et l’acide partent dans l’urine.',
    },
    {
      ...leRobinet,
      suite: true,
      consigne: 'Maintenant, ferme-le.',
      depart: 100,
      but: (x) => x <= 4,
      retenir: 'Fermé : le sel fuit, le potassium et l’acide restent.',
    },
    {
      nom: 'Qui commande l’aldostérone ?',
      coup: 'Le rein surveille le volume de sang.',
      consigne: 'Fais baisser le volume de sang.',
      curseur: 'Volume de sang',
      bouts: ['Bas', 'Normal'],
      depart: 100,
      but: (x) => x <= 4,
      enChaine: true,
      regler(x, { regler, eteindre }) {
        const manque = 1 - x / 100;
        regler('volume', -manque);
        regler('renine', manque);
        regler('aldosterone', manque);
        regler('sel', -manque);
        for (const k of ['potassium', 'acide']) eteindre(k);
      },
      retenir:
        'Volume bas, rénine, aldostérone, robinet ouvert : le rein garde le sel pour remonter le volume.',
    },
  ];

  function creerScene({ c, etat, cles, teinte, accent, calme, fleche, stopper }) {
    const ions = {
      sel: { nom: 'Na⁺', couleur: accent },
      potassium: { nom: 'K⁺', couleur: '#cfa6ff' },
      acide: { nom: 'H⁺', couleur: '#f2f5fb' },
    };
    let tube = null,
      boites = {},
      grains = [],
      naissances = { sel: 0, potassium: 0, acide: 0 },
      angle = 0,
      robinet = 0, // -1 fermé, 1 grand ouvert
      robinetBut = null, // sinon il suit l’aldostérone
      flot = 1, // quantité de sel qui arrive
      debit = 1,
      barrages = [];
    const doux = (v) => v * v * (3 - 2 * v);
    // Un ion suit une ligne brisée de points, à vitesse constante.
    function naitre(genre, chemin) {
      grains.push({ genre, chemin, d: 0, phase: Math.random() * 7 });
    }
    function semer(dt) {
      const { x, y, l, h } = tube,
        ouvert = (robinet + 1) / 2,
        urine = (n) => y + h * (0.1 + 0.16 * n),
        sang = (n) => y + h * (0.76 + 0.16 * n),
        na = x + l * 0.36,
        k = x + l * 0.7,
        r = Math.random;
      naissances.sel += dt * 2.6 * debit;
      while (naissances.sel >= 1) {
        naissances.sel--;
        const u = urine(r()),
          b = sang(r());
        // Plus le robinet est ouvert, plus le sel quitte l’urine.
        if (r() < 0.08 + 0.86 * ouvert)
          naitre('sel', [
            [x - 10, u],
            [na, u],
            [na, b],
            [x + l + 10, b],
          ]);
        else
          naitre('sel', [
            [x - 10, u],
            [x + l + 10, u],
          ]);
      }
      for (const [genre, rythme] of [
        ['potassium', 1.9],
        ['acide', 1.1],
      ]) {
        naissances[genre] += dt * rythme;
        while (naissances[genre] >= 1) {
          naissances[genre]--;
          const b = sang(r()),
            u = urine(r()),
            sortie = k + (genre === 'potassium' ? -1 : 1) * l * 0.055 * ouvert;
          if (r() < 0.05 + 0.85 * ouvert)
            naitre(genre, [
              [x - 10, b],
              [sortie, b],
              [sortie, u],
              [x + l + 10, u],
            ]);
          else
            naitre(genre, [
              [x - 10, b],
              [x + l + 10, b],
            ]);
        }
      }
    }

    function dessiner() {
      if (!tube) return;
      const { x, y, l, h } = tube,
        ouvert = (robinet + 1) / 2,
        petit = l < 420,
        police = petit ? 13 : 16,
        haut = y + h * 0.33,
        bas = y + h * 0.7,
        milieu = (haut + bas) / 2;
      // Urine en haut, sang en bas, la paroi entre les deux.
      c.fillStyle = `hsl(${teinte} 60% 60% / .13)`;
      c.fillRect(x, y, l, haut - y);
      c.fillStyle = 'hsl(350 60% 50% / .16)';
      c.fillRect(x, bas, l, y + h - bas);
      c.fillStyle = `hsl(${teinte} 40% 13%)`;
      c.fillRect(x, haut, l, bas - haut);
      c.strokeStyle = `hsl(${teinte} 60% 60% / .75)`;
      c.lineWidth = 2;
      c.beginPath();
      for (const v of [y, haut, bas, y + h]) (c.moveTo(x, v), c.lineTo(x + l, v));
      c.stroke();
      // Les deux passages, d’autant plus larges que le robinet est ouvert.
      const na = x + l * 0.36,
        k = x + l * 0.7;
      for (const [px, base] of [
        [na, l * 0.05],
        [k, l * 0.11],
      ]) {
        const demi = base * (0.25 + 0.95 * ouvert);
        c.fillStyle = '#050914';
        c.fillRect(px - demi, haut - 1, demi * 2, bas - haut + 2);
        c.strokeStyle = accent;
        c.lineWidth = 2;
        c.beginPath();
        for (const cote of [-1, 1])
          (c.moveTo(px + cote * demi, haut), c.lineTo(px + cote * demi, bas));
        c.stroke();
      }

      // Les ordres : volume, rénine, aldostérone, puis la cellule.
      const v = boites.volume,
        r = boites.renine,
        a = boites.aldosterone,
        cote = r.y > v.y + v.h / 2, // chaîne en colonne
        lien = (de, vers) =>
          cote
            ? [
                [de.x + de.l / 2, de.y + de.h + 3],
                [de.x + de.l / 2, vers.y - 4],
              ]
            : [
                [de.x + de.l + 2, de.y + de.h / 2],
                [vers.x - 3, de.y + de.h / 2],
              ],
        actif = (cle) => (Math.abs(etat[cle].v) > 0.25 && etat[cle].connu ? accent : '#62718f'),
        roue = {
          x: (na + k) / 2 - l * 0.02,
          y: milieu,
          r: Math.min(petit ? 24 : 34, (bas - haut) * 0.36),
        };
      fleche(lien(v, r), actif('volume'), 3);
      fleche(lien(r, a), barrages.includes('angiotensine') ? '#62718f' : actif('renine'), 3);
      const depart = cote ? [a.x + a.l + 3, a.y + a.h / 2] : [a.x + a.l / 2, a.y + a.h + 3],
        coude = cote
          ? [
              [x - (x - a.x - a.l) / 2, depart[1]],
              [x - (x - a.x - a.l) / 2, milieu],
              [x - 3, milieu],
            ]
          : [[depart[0], y - 5]];
      fleche(
        [depart, ...coude],
        barrages.includes('cellule') ? '#62718f' : actif('aldosterone'),
        3,
        [7, 6],
      );
      if (cote || petit) {
        // Dans la paroi, l’ordre rejoint la roue.
        c.setLineDash([4, 7]);
        c.strokeStyle = `hsl(${teinte} 60% 60% / .5)`;
        c.beginPath();
        if (cote) (c.moveTo(x, milieu), c.lineTo(na - l * 0.07, milieu));
        c.stroke();
        c.setLineDash([]);
      }
      if (barrages.includes('angiotensine')) {
        const [[ax, ay], [bx, by]] = lien(r, a);
        stopper((ax + bx) / 2, (ay + by) / 2, Math.min(13, Math.hypot(bx - ax, by - ay) / 2 + 2));
      }
      if (barrages.includes('cellule'))
        cote ? stopper(coude[1][0], milieu, 14) : stopper(depart[0], (depart[1] + y) / 2, 9);

      // Les ions.
      for (const g of grains) {
        const p = lieu(g);
        if (!p || p[0] < x + 6 || p[0] > x + l - 6) continue;
        const { nom, couleur } = ions[g.genre],
          rayon = petit ? 10 : 13;
        c.beginPath();
        c.arc(p[0], p[1] + (calme ? 0 : Math.sin(g.phase + g.d / 26) * 2), rayon, 0, 7);
        c.fillStyle = '#0b1020';
        c.fill();
        c.strokeStyle = couleur;
        c.lineWidth = 2;
        c.stroke();
        c.fillStyle = couleur;
        c.font = `700 ${petit ? 10 : 12}px system-ui`;
        c.textAlign = 'center';
        c.fillText(nom, p[0], p[1] + (calme ? 1 : Math.sin(g.phase + g.d / 26) * 2 + 1));
      }

      // Les noms restent lisibles par-dessus les ions.
      c.font = `700 ${police}px system-ui`;
      c.textBaseline = 'middle';
      c.textAlign = 'left';
      c.fillStyle = '#dfe6f5';
      c.strokeStyle = '#0b1020';
      c.lineWidth = 5;
      c.strokeText('Urine', x + 8, y + police * 0.9);
      c.strokeText('Sang', x + 8, y + h - police * 0.9);
      c.fillText('Urine', x + 8, y + police * 0.9);
      c.fillText('Sang', x + 8, y + h - police * 0.9);

      // La roue du robinet.
      c.save();
      c.translate(roue.x, roue.y);
      c.rotate(angle);
      c.strokeStyle = accent;
      c.shadowColor = accent;
      c.shadowBlur = 14 * ouvert;
      c.lineWidth = petit ? 4 : 5;
      c.fillStyle = '#0b1020';
      c.beginPath();
      c.arc(0, 0, roue.r, 0, 7);
      c.fill();
      c.stroke();
      c.beginPath();
      for (let i = 0; i < 4; i++) {
        const o = (i * Math.PI) / 2;
        c.moveTo(0, 0);
        c.lineTo(Math.cos(o) * roue.r, Math.sin(o) * roue.r);
      }
      c.stroke();
      c.fillStyle = accent;
      c.beginPath();
      c.arc(0, 0, roue.r * 0.24, 0, 7);
      c.fill();
      c.restore();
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
      semer(dt);
      for (const g of grains) g.d += (tube.l / 4.2) * dt;
      grains = grains.filter(lieu);
    }
    return {
      dessiner,
      placer(t, b) {
        const h = Math.min(t.h, 380);
        tube = { ...t, y: t.y + (t.h - h) / 2, h };
        boites = b;
        // Le tube est déjà plein quand il apparaît.
        grains = [];
        for (let i = 0; i < 90; i++) couler(0.05);
      },
      poser(cas) {
        robinetBut = cas?.robinet ?? null;
        flot = cas?.flot ?? 1;
        barrages = [cas?.barrage ?? []].flat();
      },
      avancer(dt, { figee, geste }) {
        // La réaction se propage : chaque grandeur attend un peu la précédente.
        const colle = 1 - Math.exp(-dt * 5);
        let precedent = 1;
        for (const k of cles) {
          const e = etat[k];
          if (geste?.enChaine && k !== 'volume')
            e.v += (e.but * doux(Math.min(1, Math.abs(precedent) + 0.05)) - e.v) * colle * 0.7;
          else e.v += (e.but - e.v) * colle;
          precedent = e.v;
        }
        robinet += ((figee ? 0 : (robinetBut ?? etat.aldosterone.v)) - robinet) * colle;
        angle = robinet * Math.PI * 1.2;
        debit = figee ? 1 : flot;
        if (tube) couler(dt);
      },
    };
  }

  lancerCours({ cle: 'robinet', cours, questions: questionsDuCours, gestes, creerScene });
}
