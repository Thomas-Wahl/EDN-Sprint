// Simule un joueur avec le vrai code du jeu et mesure la répétition des questions.
//
//   node tools/simuler.js [réussite] [questions par jour] [jours] [graine]
//   node tools/simuler.js 0.7 100 10 1
//
// Sans argument : cinq profils (10, 30, 50, 70 et 90 % de réussite), 100 questions
// par jour pendant 10 jours. À lancer après toute modification de src/selection.js,
// src/progression.js, src/formes.js ou après un gros ajout de questions.
//
// Colonnes : « affichage identique » = même énoncé et mêmes propositions déjà vus ;
// « même énoncé » = énoncé déjà vu, propositions différentes ou non ; « même carte » =
// question déjà rencontrée, sous n'importe quelle forme. Un seul tirage par profil :
// un petit écart entre deux profils voisins n'est pas significatif.
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const racine = path.resolve(__dirname, '..');
const FICHIERS_AVANT = [
  'data/offline-data.js',
  'data/offline-data-2.js',
  'data/offline-data-3.js',
  'data/offline-programme.js',
  'data/offline-variantes.js',
  'data/themes.js',
  'data/notions.js',
  'src/questions.js',
];
const FICHIERS_APRES = ['src/sauvegarde.js', 'src/progression.js', 'src/selection.js', 'src/chiffres.js', 'data/paires.js', 'src/paires.js', 'src/formes.js', 'src/signalements.js', 'src/confusions.js', 'src/envers.js', 'data/etsi.js', 'src/etsi.js'];
const lire = (nom) => fs.readFileSync(path.join(racine, nom), 'utf8');

function simuler(reussite, parJour, jours, graine) {
  // Générateur pseudo-aléatoire à graine (mulberry32) : un tirage est reproductible.
  let etat = graine * 7919 + 13;
  const alea = () => {
    etat = (etat + 0x6d2b79f5) | 0;
    let t = Math.imul(etat ^ (etat >>> 15), 1 | etat);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  let maintenant = Date.UTC(2026, 11, 1, 8);

  // Faux navigateur : le moteur de tirage n'a besoin ni de page ni de stockage.
  const vide = () =>
    new Proxy(function () {}, {
      get: (_, cle) => (cle === Symbol.toPrimitive ? () => '' : vide()),
      set: () => true,
      apply: () => vide(),
    });
  const MathSimule = Object.create(Math, { random: { value: alea } });
  const DateSimulee = class extends Date {
    static now() {
      return maintenant;
    }
  };
  const contexte = {
    console,
    Math: MathSimule,
    Date: DateSimulee,
    document: vide(),
    navigator: vide(),
    addEventListener() {},
    localStorage: { getItem: () => null, setItem() {}, removeItem() {} },
    el: () => vide(),
    renderDashboard() {},
    renderSecretCollection() {},
    secretLevelBoost: () => 0,
    activeSecret: null,
  };
  contexte.window = contexte;
  vm.createContext(contexte);
  const code =
    FICHIERS_AVANT.map(lire).join('\n') +
    // Constantes et fonctions définies dans src/game.js et src/reponses.js.
    "\nconst maxLevel=12,curveVersion=7;let lastCard=null;const formatQuantity=(v,f)=>v+' '+f.unit;" +
    'function shuffledCopy(l){return shuffled(l)}\n' +
    FICHIERS_APRES.map(lire).join('\n') +
    ';listCaseHomes();globalThis.API={selectCard,presentCard,makeVariant,standInFor,relayedBy,' +
    'ajouter:a=>attempts.push(a),derniere:id=>lastCard=id};';
  vm.runInContext(code.replace(/'use strict';/g, ''), contexte);
  const jeu = contexte.API;

  const empreintes = (carte, enonce) => {
    const saisie = carte.input || { mode: 'text' };
    let vu = '';
    if (saisie.options) vu = saisie.options.map((o) => o.label);
    if (saisie.statements) vu = saisie.statements.map(([t, , inverse]) => (inverse && alea() < 0.5 ? inverse : t));
    if (saisie.pairs) vu = saisie.pairs.map((p) => p.join('>'));
    if (saisie.items) vu = saisie.items.map((p) => p[0]);
    if (saisie.steps) vu = [...saisie.steps];
    return [saisie.mode + '|' + enonce + '|' + (vu ? vu.sort().join('|') : ''), enonce];
  };

  const affichages = new Set();
  const enonces = new Set();
  const cartes = new Set();
  const compte = { identique: 0, enonce: 0, carte: 0 };
  const aisance = new Map(); // niveau du joueur par objectif
  const appris = new Map(); // expositions par objectif et par carte
  let n = 0;
  for (let jour = 0; jour < jours; jour++) {
    maintenant = Date.UTC(2026, 11, 1 + jour, 8);
    for (let q = 0; q < parJour; q++) {
      n++;
      const carte = jeu.presentCard(jeu.selectCard());
      const variante = jeu.makeVariant(carte, []);
      jeu.derniere(carte.id);
      const [affichage, enonce] = empreintes(carte, variante.clues[0].text);
      if (affichages.has(affichage)) compte.identique++;
      if (enonces.has(enonce)) compte.enonce++;
      if (cartes.has(carte.id)) compte.carte++;
      affichages.add(affichage);
      enonces.add(enonce);
      cartes.add(carte.id);
      if (!aisance.has(carte.objective))
        aisance.set(
          carte.objective,
          Math.log(reussite / (1 - reussite)) + 1.6 * (alea() + alea() + alea() - 1.5),
        );
      const vuObjectif = appris.get(carte.objective) || 0;
      const vuCarte = appris.get(carte.id) || 0;
      const chance =
        1 /
        (1 +
          Math.exp(
            -(
              aisance.get(carte.objective) +
              0.35 * vuObjectif +
              0.7 * vuCarte -
              ((carte.difficulty || 3) - 3) * 0.12
            ),
          ));
      const juste = alea() < chance;
      appris.set(carte.objective, Math.min(6, vuObjectif + 1));
      appris.set(carte.id, Math.min(5, vuCarte + 1));
      jeu.ajouter({
        id: 'a' + n,
        card: carte.id,
        outcome: juste ? 'correct' : 'incorrect',
        date: maintenant,
        points: juste ? 100 : 0,
        timed: true,
        curve: 7,
        fast: alea() < 0.7,
        standIn: jeu.standInFor.get(carte.id),
        form: carte.form,
        enonce: carte.enonce,
        vu: carte.vu,
        relais: jeu.relayedBy.get(carte.id),
      });
      jeu.standInFor.delete(carte.id);
      jeu.relayedBy.delete(carte.id);
      maintenant += 20000 + alea() * 10000;
    }
  }
  const part = (valeur) => ((100 * valeur) / n).toFixed(1).padStart(5) + ' %';
  console.log(
    `réussite ${String(Math.round(reussite * 100)).padStart(2)} % | affichage identique ${part(compte.identique)}` +
      ` | même énoncé ${part(compte.enonce)} | même carte ${part(compte.carte)}` +
      ` | ${cartes.size} questions différentes sur ${n}`,
  );
}

const [reussite, parJour = 100, jours = 10, graine = 1] = process.argv.slice(2).map(Number);
for (const profil of reussite ? [reussite] : [0.1, 0.3, 0.5, 0.7, 0.9]) simuler(profil, parJour, jours, graine);
