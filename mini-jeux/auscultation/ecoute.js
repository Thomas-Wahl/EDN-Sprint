'use strict';

// Le son d’un patient dans le navigateur : ses couches tournent en boucle, et déplacer le pavillon ne change
// que leurs volumes. Un patient calculé vient de SONS et de CAS ; un vrai, de vrais.js.
const ECOUTE = (() => {
  const COL = 100; // le tracé : cent colonnes par seconde
  let ctx, sortie;

  function brancher(audio) {
    if (ctx) return;
    ctx = audio;
    const bas = new BiquadFilterNode(ctx, { type: 'lowpass', frequency: 2800 }),
      limite = new DynamicsCompressorNode(ctx, {
        threshold: -14,
        ratio: 16,
        knee: 6,
        attack: 0.001,
        release: 0.12,
      });
    sortie = new GainNode(ctx, { gain: 1 });
    sortie.connect(bas).connect(limite).connect(ctx.destination);
  }
  const couper = (oui) => sortie?.gain.setTargetAtTime(oui ? 0 : 1, ctx.currentTime, 0.02);
  function tampon(signal) {
    const b = ctx.createBuffer(1, signal.length, SONS.FS);
    b.copyToChannel(signal, 0);
    return b;
  }
  function jouerUn(signal, gain = 0.9) {
    const src = new AudioBufferSourceNode(ctx, { buffer: tampon(signal) }),
      g = new GainNode(ctx, { gain });
    src.connect(g).connect(sortie);
    src.start();
  }

  // Le contour de chaque couche, pour la dessiner.
  function contours(couches) {
    const pas = SONS.FS / COL;
    for (const c of couches) {
      const n = Math.floor(c.signal.length / pas);
      c.env = new Float32Array(n);
      for (let i = 0; i < n; i++) {
        let m = 0;
        for (let k = i * pas; k < (i + 1) * pas; k++) m = Math.max(m, Math.abs(c.signal[k]));
        c.env[i] = m;
      }
    }
  }

  // Un patient calculé. franc : 0, souffle fort et cœur calme ; 2, souffle discret sous une respiration bruyante.
  function calculer(cas, graine, { franc = 0, hautParleur = false } = {}) {
    const vite = [0.96, 1.04, 1.16][franc],
      fort = [1.25, 0.95, 0.68][franc],
      gene = [1, 1.9, 3][franc];
    const son = SONS.tirer(
      {
        tirer(e, r) {
          const c = cas.tirer(e, r);
          if (c.fc && !cas.fixe) c.fc *= vite;
          return c;
        },
      },
      graine,
      { hautParleur },
    );
    for (const c of son.couches) {
      if (c.anormal) c.gain *= fort;
      if (['respiration', 'fond', 'cœur au loin'].includes(c.nom)) c.gain *= gene;
    }
    const poumon = son.type === 'poumon';
    return preparer({
      ...son,
      graine,
      cas,
      gain: (poumon ? 1.7 : 0.8) * (hautParleur ? 2 : 1),
      force: (c, x, y, vue) => CAS.volume(c, x, y, son.reglages, vue),
    });
  }
  function preparer(p) {
    contours(p.couches);
    p.duree ??= p.couches[0].signal.length / SONS.FS;
    return p;
  }

  // Le patient qu’on écoute. Une voix = ses couches, toutes lancées au même instant.
  function voix(p) {
    let noeuds = null,
      maitre,
      debut = 0,
      fort = 1;
    const effets = {},
      lieu = { x: 50, y: 60, vue: 'face' };
    function volume(c) {
      let v = c.gain * p.force(c, lieu.x, lieu.y, lieu.vue);
      if (c.respire && effets.apnee) v = 0;
      if (c.toux != null && effets.toux) v *= c.toux;
      if (c.manoeuvres?.[effets.manoeuvre]) v *= c.manoeuvres[effets.manoeuvre];
      if (c.souffle && effets.renforce) v *= 1.8;
      return v;
    }
    function regler(vite) {
      noeuds?.forEach((n) =>
        n.g.gain.setTargetAtTime(volume(n.c), ctx.currentTime, vite ? 0.03 : 0.12),
      );
      moi.tracer();
    }
    const moi = {
      p,
      lieu,
      effets,
      trait: [],
      rouge: [],
      jouer(gain = 1) {
        if (noeuds) return;
        fort = gain;
        maitre = new GainNode(ctx, { gain: 0 });
        maitre.connect(sortie);
        debut = ctx.currentTime + 0.05;
        maitre.gain.setTargetAtTime(p.gain * fort, debut, 0.08);
        noeuds = p.couches.map((c) => {
          const src = new AudioBufferSourceNode(ctx, { buffer: tampon(c.signal), loop: true }),
            g = new GainNode(ctx, { gain: volume(c) });
          src.connect(g).connect(maitre);
          src.start(debut);
          return { c, src, g };
        });
        moi.tracer();
      },
      arreter() {
        if (!noeuds) return;
        const t = ctx.currentTime;
        maitre.gain.cancelScheduledValues(t);
        maitre.gain.setTargetAtTime(0, t, 0.03);
        noeuds.forEach((n) => n.src.stop(t + 0.25));
        noeuds = null;
      },
      baisser(v) {
        fort = v;
        maitre?.gain.setTargetAtTime(p.gain * v, ctx.currentTime, 0.1);
      },
      placer(x, y, vue = lieu.vue) {
        Object.assign(lieu, { x, y, vue });
        regler(true);
      },
      effet(nom, valeur) {
        effets[nom] = valeur;
        regler();
      },
      // L’instant entendu, dans la boucle du patient ; brut = sans tenir compte du retard des haut-parleurs.
      instant(brut) {
        if (!noeuds) return 0;
        const t = ctx.currentTime - debut - (brut ? 0 : ctx.outputLatency || ctx.baseLatency || 0);
        return Math.max(0, t) % p.duree;
      },
      // L’heure d’un instant de la boucle, à partir de maintenant.
      heure(t, apres) {
        let h = debut + t;
        h += Math.ceil((apres - h) / p.duree) * p.duree;
        return h;
      },
      // Ce que dessine le tracé ici : la hauteur, et si c’est le bruit anormal qui domine.
      tracer() {
        const n = Math.round(p.duree * COL),
          trait = new Float32Array(n),
          rouge = new Uint8Array(n),
          v = p.couches.map(volume);
        for (let i = 0; i < n; i++) {
          let s = 0,
            a = 0;
          p.couches.forEach((c, k) => {
            const x = v[k] * c.env[i % c.env.length];
            s = Math.max(s, x);
            if (c.anormal) a = Math.max(a, x);
          });
          trait[i] = s * p.gain;
          rouge[i] = a > 0.55 * s && a > 0.015;
        }
        moi.trait = trait;
        moi.rouge = rouge;
      },
    };
    return moi;
  }

  // Où en est-on ? [genre, u] : cœur, u = 0 à B1, 1 à B2, 2 au B1 suivant ; poumons, 0 à 1 inspiration, 1 à 2
  // expiration, 2 à 3 repos.
  function phaseCoeur(p, t) {
    for (const b of p.battements ?? []) {
      if (t < b.b1 || t >= b.fin) continue;
      return t < b.b2 ? (t - b.b1) / (b.b2 - b.b1) : 1 + (t - b.b2) / (b.fin - b.b2);
    }
    return null;
  }
  function phaseAir(p, t) {
    const l = p.respiration;
    for (let i = 0; i < l.length; i++) {
      const c = l[i],
        suite = i + 1 < l.length ? l[i + 1].debut : p.duree + l[0].debut,
        x = (t < l[0].debut ? t + p.duree : t) - c.debut;
      if (x < 0 || x >= suite - c.debut) continue;
      if (x < c.insp) return x / c.insp;
      if (x < c.fin - c.debut) return 1 + (x - c.insp) / (c.fin - c.debut - c.insp);
      return 2 + (x - c.fin + c.debut) / (suite - c.fin);
    }
    return null;
  }
  return { brancher, couper, jouerUn, calculer, preparer, voix, phaseCoeur, phaseAir, COL };
})();
if (typeof module !== 'undefined') module.exports = ECOUTE;
