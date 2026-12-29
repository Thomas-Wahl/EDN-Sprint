'use strict';

// De vrais enfants, enregistrés au stéthoscope : cœurs de CirCor DigiScope (Oliveira et al., PhysioNet,
// ODC-By 1.0), poumons de SPRSound (Zhang et al., CC BY 4.0). Un fichier par sorte de bruit dans vrais/, chargé
// seulement quand un niveau en a besoin. Fabriqués par vrais_export.py (dossier des contrôles) : ne pas les
// retoucher à la main.
//
//   const patients = await VRAIS.charger('ronchi'); // [] si le fichier manque
//
// Un vrai patient s’écoute comme un patient calculé (voir ecoute.js).
const VRAIS = (() => {
  const recus = {},
    attente = {},
    version = document.currentScript?.src.match(/\?.*$/)?.[0] ?? '';
  const charger = (nom) =>
    (attente[nom] ??= new Promise((fini) => {
      const s = document.createElement('script');
      s.src = `vrais/${nom}.js${version}`;
      s.onload = () => fini((recus[nom] ?? []).map(ouvrir));
      s.onerror = () => fini([]);
      document.head.append(s);
    }));
  const recevoir = (nom, liste) => (recus[nom] = liste);

  // Un octet par point (loi mu), à 2 000 ou 4 000 points par seconde, ramenés à SONS.FS.
  function deplier(s, fs) {
    const o = atob(s),
      n = o.length,
      k = SONS.FS / fs,
      brut = new Float32Array(n),
      signal = new Float32Array(n * k),
      L = 8;
    for (let i = 0; i < n; i++) {
      const v = o.charCodeAt(i) - 128;
      brut[i] = (Math.sign(v) * (256 ** (Math.abs(v) / 127) - 1)) / 255;
    }
    // Interpolation par un sinus cardinal fenêtré ; le son boucle.
    for (let q = 0; q < k; q++) {
      const f = [];
      for (let j = -L + 1; j <= L; j++) {
        const x = q / k - j;
        f.push(
          (x ? Math.sin(Math.PI * x) / (Math.PI * x) : 1) *
            (0.5 + 0.5 * Math.cos((Math.PI * x) / L)),
        );
      }
      for (let i = 0; i < n; i++) {
        let v = 0;
        for (let j = 0; j < f.length; j++) v += f[j] * brut[(i + j - L + 1 + n) % n];
        signal[i * k + q] = v;
      }
    }
    return signal;
  }
  function ouvrir(r) {
    let pret;
    // Déplié seulement quand on l’écoute.
    return new Proxy(
      { vrai: r.id },
      { get: (o, cle) => (cle === 'vrai' ? r.id : (pret ??= deployer(r))[cle]), has: () => true },
    );
  }
  function deployer(r) {
    if (r.sites) {
      // Un cœur : les quatre foyers ont été enregistrés l’un après l’autre, chacun avec ses battements. On
      // entend le plus proche, et l’horloge du patient est celle de ce foyer.
      const noms = Object.keys(r.sites),
        couches = noms.map((ou) => ({
          nom: ou,
          ou,
          signal: deplier(r.sites[ou].s, r.fs),
          gain: 0.8,
          battements: r.sites[ou].b.map(([b1, b2, fin]) => ({
            b1: b1 / 1000,
            b2: b2 / 1000,
            fin: fin / 1000,
          })),
        }));
      let ici = couches[0];
      const distance = (c, x, y) => Math.hypot(CAS.foyers[c.ou].x - x, CAS.foyers[c.ou].y - y);
      return ECOUTE.preparer({
        type: 'coeur',
        vrai: r.id,
        site: r.site,
        quand: r.quand,
        couches,
        reglages: {},
        gain: 1,
        get battements() {
          return ici.battements;
        },
        get duree() {
          return ici.signal.length / SONS.FS;
        },
        force(c, x, y, vue) {
          ici = couches.reduce((a, b) => (distance(b, x, y) < distance(a, x, y) ? b : a));
          if (c !== ici) return 0;
          return (vue === 'dos' ? 0.12 : 1) * Math.exp(-((distance(c, x, y) / 26) ** 2));
        },
      });
    }
    return ECOUTE.preparer({
      type: 'poumon',
      vrai: r.id,
      couches: [{ nom: 'vrai', ou: 'partout', signal: deplier(r.s, r.fs), gain: 0.8 }],
      reglages: { atteint: 'tout' },
      gain: 1,
      force: () => 1,
    });
  }
  return { charger, recevoir };
})();
