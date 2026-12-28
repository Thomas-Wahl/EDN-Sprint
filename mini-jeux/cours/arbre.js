'use strict';

// L’arbre des examens (palier 3 des cours qui ont un « arbre ») : chaque examen demandé ouvre ses
// branches, et la bille descend dans celle du résultat. La vue suit la bille.
// Une étape : { nom, issues: [[mot, dessin]], choisie: rang, genre: 'depart' | 'juste' | 'montre' }.
function creerArbre({ c, accent, calme }) {
  const montre = getComputedStyle(document.documentElement).getPropertyValue('--montre').trim(),
    couleurs = { depart: '#dfe6f5', juste: '#8ff0b2', montre };
  let zone = null,
    etapes = [],
    bille = 0, // chemin parcouru
    vue = 0; // haut de la vue
  const traits = new Map(),
    trace = (d) => traits.get(d) ?? traits.set(d, new Path2D(d)).get(d);

  // Hauteurs d’un étage : l’examen, ses résultats, puis l’examen suivant.
  const etage = () => Math.max(104, Math.min(170, zone.h * 0.52)),
    haut = (i) => 20 + etage() * i,
    milieu = (i) => haut(i) + etage() * 0.55,
    ecart = (i) => zone.l / etapes[i].issues.length,
    issueX = (i, j) => zone.x + ecart(i) * (j + 0.5);
  // Un examen se place sous le résultat qui y mène, sans coller au bord.
  function centre(i) {
    if (!i) return zone.x + zone.l / 2;
    const x = issueX(i - 1, etapes[i - 1].choisie),
      marge = Math.min(zone.l / 2, 120);
    return Math.max(zone.x + marge, Math.min(zone.x + zone.l - marge, x));
  }
  const chemin = () =>
    etapes
      .flatMap((e, i) => [
        [centre(i), haut(i)],
        [issueX(i, e.choisie), milieu(i)],
      ])
      .concat([[centre(etapes.length), haut(etapes.length)]]);
  const longueur = (points) =>
    points.reduce(
      (n, [x, y], i) => (i ? n + Math.hypot(x - points[i - 1][0], y - points[i - 1][1]) : 0),
      0,
    );
  const viser = () => {
    const total = haut(etapes.length) + 34;
    return Math.max(0, total - zone.h);
  };

  function boite(x, y, l, h, bord, fond) {
    c.beginPath();
    c.roundRect(x - l / 2, y - h / 2, l, h, 10);
    c.fillStyle = fond;
    c.fill();
    c.strokeStyle = bord;
    c.lineWidth = 2;
    c.stroke();
  }
  // Un ou deux lignes, coupées à l’espace le plus proche du milieu.
  function couper(texte, large) {
    if (c.measureText(texte).width <= large) return [texte];
    const espaces = [...texte.matchAll(/ /g)].map((m) => m.index),
      ou = espaces.sort(
        (a, b) => Math.abs(a - texte.length / 2) - Math.abs(b - texte.length / 2),
      )[0];
    return ou === undefined ? [texte] : [texte.slice(0, ou), texte.slice(ou + 1)];
  }
  function ecrire(texte, x, y, large, taille) {
    const lignes = couper(texte, large);
    lignes.forEach((ligne, i) => c.fillText(ligne, x, y + (i - (lignes.length - 1) / 2) * taille));
  }
  function tuyau([ax, ay], [bx, by], couleur, epaisseur) {
    c.strokeStyle = couleur;
    c.lineWidth = epaisseur;
    c.lineCap = 'round';
    c.beginPath();
    c.moveTo(ax, ay);
    c.lineTo(bx, by);
    c.stroke();
    c.lineCap = 'butt';
  }
  function dessiner() {
    if (!zone || !etapes.length) return;
    const petit = zone.l < 420,
      police = petit ? 13 : 16,
      hBoite = petit ? 27 : 32;
    c.save();
    c.beginPath();
    c.rect(zone.x - 12, zone.y - 4, zone.l + 24, zone.h + 8);
    c.clip();
    c.translate(0, zone.y - vue);
    c.textAlign = 'center';
    c.textBaseline = 'middle';
    // Les branches d’abord, les boîtes par-dessus.
    etapes.forEach((e, i) => {
      const de = [centre(i), haut(i)];
      e.issues.forEach((_, j) => {
        if (j !== e.choisie) tuyau(de, [issueX(i, j), milieu(i)], '#62718f', 2);
      });
      const la = [issueX(i, e.choisie), milieu(i)];
      tuyau(de, la, couleurs[e.genre], petit ? 4 : 6);
      tuyau(la, [centre(i + 1), haut(i + 1)], couleurs[e.genre], petit ? 4 : 6);
    });
    etapes.forEach((e, i) => {
      e.issues.forEach(([mot, trait], j) => {
        const prise = j === e.choisie,
          x = issueX(i, j),
          y = milieu(i),
          l = Math.min(ecart(i) - 8, petit ? 118 : 150),
          h = trait ? (petit ? 42 : 48) : petit ? 34 : 40;
        boite(x, y, l, h, prise ? couleurs[e.genre] : '#4a5670', prise ? '#121b33' : '#150d16');
        c.fillStyle = c.strokeStyle = prise ? '#f2f5fb' : '#8b95ab';
        c.font = `${prise ? 700 : 400} ${police - 1}px system-ui`;
        if (trait) {
          c.save();
          c.translate(x - 24, y - h / 2 + 3);
          c.lineWidth = 1.6;
          c.stroke(trace(trait));
          c.restore();
          c.fillText(mot, x, y + h / 2 - police * 0.75);
        } else ecrire(mot, x, y, l - 10, police + 1);
      });
      c.font = `700 ${police}px system-ui`;
      const l = Math.min(c.measureText(e.nom).width + 26, zone.l);
      boite(centre(i), haut(i), l, hBoite, couleurs[e.genre], '#121b33');
      c.fillStyle = '#f2f5fb';
      c.fillText(e.nom, centre(i), haut(i));
    });
    // Ce qui reste à trouver.
    const n = etapes.length;
    boite(centre(n), haut(n), 44, hBoite, accent, '#0b1020');
    c.font = `800 ${police + 3}px system-ui`;
    c.fillStyle = accent;
    c.fillText('?', centre(n), haut(n));
    const points = chemin(),
      arrivee = longueur(points) - hBoite,
      d = Math.min(bille, arrivee),
      p = surChemin(points, d) ?? points.at(-1);
    c.beginPath();
    c.arc(p[0], p[1] - (d >= arrivee ? 3 : 0), petit ? 8 : 11, 0, 7);
    c.fillStyle = '#ff6f6f';
    c.fill();
    c.strokeStyle = '#f2f5fb';
    c.lineWidth = 2;
    c.stroke();
    c.restore();
  }
  return {
    dessiner,
    placer(z) {
      zone = z;
      if (etapes.length) vue = viser();
    },
    montrer(liste) {
      const depart = liste.length === 1;
      etapes = [...liste];
      if (depart) bille = vue = 0;
    },
    avancer(dt) {
      if (!zone || !etapes.length) return;
      const but = longueur(chemin());
      bille = calme ? but : Math.min(but, bille + etage() * 1.5 * dt);
      vue += (viser() - vue) * (calme ? 1 : 1 - Math.exp(-dt * 4));
    },
  };
}
