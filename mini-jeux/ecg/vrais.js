'use strict';

// De vrais ECG de la base PTB-XL (Wagner et al., PhysioNet, CC BY 4.0), rangés par diagnostic dans vrais/ :
// un fichier par diagnostic, chargé seulement quand un niveau en a besoin. Ces fichiers sont fabriqués par
// vrais_export.py (dossier des contrôles) : ne pas les retoucher à la main.
//
//   const patients = await ECG.vrais('blocDroit'); // [] si le fichier manque
//
// Un patient s’utilise comme un tirage d’ECG.tirer : trace, coeur (battements, ondes), lecture.
ECG.vrais = (() => {
  const recus = {},
    attente = {};
  // Fichier vrais/<nom>.js : ECG.vrais.recevoir('<nom>', [...])
  const charger = (nom) =>
    (attente[nom] ??= new Promise((fini) => {
      const s = document.createElement('script');
      s.src = `vrais/${nom}.js${version}`;
      s.onload = () => fini((recus[nom] ?? []).map((r) => ouvrir(r, nom)));
      s.onerror = () => fini([]);
      document.head.append(s);
    }));
  const version = document.currentScript?.src.match(/\?.*$/)?.[0] ?? '';

  // Huit dérivations en différences successives : un octet quand elles sont petites, deux sinon.
  function deplier({ s, n }, pas) {
    const octets = Uint8Array.from(atob(s), (c) => c.charCodeAt(0)),
      signaux = {};
    let i = 0;
    for (const d of ECG.propres) {
      const y = (signaux[d] = new Float32Array(n));
      let v = 0;
      for (let k = 0; k < n; k++) {
        let z = octets[i++];
        if (z > 127) z = (z & 127) | (octets[i++] << 7);
        v += z & 1 ? -(z + 1) / 2 : z / 2;
        y[k] = v * pas;
      }
    }
    const { D1, D2 } = signaux,
      deduire = (f) => Float32Array.from(D1, (a, k) => f(a, D2[k]));
    signaux.D3 = deduire((a, b) => b - a);
    signaux.aVR = deduire((a, b) => -(a + b) / 2);
    signaux.aVL = deduire((a, b) => a - b / 2);
    signaux.aVF = deduire((a, b) => b - a / 2);
    return signaux;
  }
  function ouvrir(r, nom) {
    const cadence = 200,
      // [début du QRS, durée, QT, PR ou 0, origine], en millisecondes
      battements = r.b.map(([t, qrs, qt, pr, origine = 'sinus'], i, tous) => ({
        t: t / 1000,
        qrs: qrs / 1000,
        qt: qt / 1000,
        pr: pr / 1000 || undefined,
        origine,
        visible: pr > 0,
        rr: i ? (t - tous[i - 1][0]) / 1000 : undefined,
      })),
      ondes = r.p.map(([debut, fin, origine = 'sinus']) => ({
        genre: 'P',
        origine,
        debut: debut / 1000,
        fin: fin / 1000,
      })),
      [frequence, pr, qrs, qt, qtc, axe, regulier] = r.m;
    let trace;
    return {
      vrai: r.id,
      noms: [nom],
      reglages: {},
      coeur: { battements, ondes },
      lecture: {
        frequence,
        pr,
        qrs,
        qt,
        qtc,
        axe,
        regulier: !!regulier,
        principal: battements.at(-1),
      },
      // Déplié seulement quand on le montre.
      get trace() {
        return (trace ??= { cadence, duree: r.n / cadence, signaux: deplier(r, 0.005) });
      },
    };
  }
  charger.recevoir = (nom, liste) => (recus[nom] = liste);
  return charger;
})();
