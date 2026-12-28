'use strict';

// Sauvegarde de la progression, prévue pour le jeu en ligne (github.io) comme
// pour l’ouverture directe de index.html.
//
// - Chaque réponse est une fiche dans IndexedDB : pas de limite à 5 Mo, et on
//   n’écrit que la nouvelle réponse au lieu de tout l’historique.
// - localStorage[storageKey] ne contient que ce qui n’a pas pu entrer dans
//   IndexedDB : l’ancienne sauvegarde à migrer, ou les réponses d’une session où
//   IndexedDB était indisponible. Il est repris au démarrage suivant.
// - Une réponse dont la carte est inconnue (carte retirée, ou banque pas encore
//   à jour) est mise de côté dans « dormant » : jamais perdue, toujours exportée,
//   et de nouveau comptée si la carte revient.
// - Deux onglets ouverts se transmettent leurs réponses.

const storageKey = 'edn-sprint-pilot-v1';
const unreadableKey = 'edn-sprint-illisible';
const exportKey = 'edn-sprint-export';
const saveDatabase = 'edn-sprint';
const saveStore = 'reponses';
const validOutcomes = ['correct', 'incorrect', 'timeout', 'skipped', 'ungraded'];
let attempts = [];
let dormant = [];
let saveBase = null;
let saveLoaded = false;
// Réponses pas encore confirmées par IndexedDB.
const unsaved = new Map();

const savedItem = (key) => {
  try {
    return localStorage.getItem(key);
  } catch {
    return null;
  }
};
const saveItem = (key, value) => {
  try {
    localStorage.setItem(key, value);
    return true;
  } catch {
    return false;
  }
};

// Vérifie une réponse et ne garde que les champs utilisés. null : illisible.
function cleanAttempt(a) {
  if (
    !a ||
    typeof a.id !== 'string' ||
    typeof a.card !== 'string' ||
    !validOutcomes.includes(a.outcome) ||
    !Number.isFinite(a.date) ||
    a.date <= 0 ||
    !Number.isFinite(a.points) ||
    a.points < 0 ||
    a.points > 3000
  )
    return null;
  return {
    id: a.id,
    card: a.card,
    outcome: a.outcome,
    date: a.date,
    points: a.points,
    timed: a.timed !== false,
    curve: a.curve,
    fast: a.fast ?? a.points > 0,
    elapsed: a.elapsed,
    clues: a.clues,
    variant: typeof a.variant === 'string' ? a.variant : null,
    comboCompleted: typeof a.comboCompleted === 'boolean' ? a.comboCompleted : undefined,
    fraction: Number.isFinite(a.fraction) ? a.fraction : undefined,
    precisions: Number.isFinite(a.precisions) ? a.precisions : undefined,
    standIn: typeof a.standIn === 'string' ? a.standIn : undefined,
    form: typeof a.form === 'string' ? a.form : undefined,
    relais: typeof a.relais === 'string' ? a.relais : undefined,
    enonce: Number.isInteger(a.enonce) ? a.enonce : undefined,
    vu: typeof a.vu === 'string' ? a.vu : undefined,
    rate: typeof a.rate === 'string' ? a.rate : undefined,
    aide: a.aide === 1 || a.aide === 2 ? a.aide : undefined,
    faux: typeof a.faux === 'string' ? a.faux : undefined,
    piege: typeof a.piege === 'string' ? a.piege : undefined,
    pieges: typeof a.pieges === 'string' ? a.pieges : undefined,
    eclair: typeof a.eclair === 'string' ? a.eclair : undefined,
    etsi: typeof a.etsi === 'boolean' ? a.etsi : undefined,
  };
}
// Lit un fichier exporté ou l’ancienne sauvegarde. Une réponse illisible est
// comptée dans « rejected » sans faire perdre les autres.
function parseSave(raw) {
  const data = JSON.parse(raw);
  if (data?.version !== 1 || !Array.isArray(data.attempts)) throw Error('Format');
  const list = [];
  const rejected = [];
  for (const a of data.attempts) {
    const clean = cleanAttempt(a);
    if (clean) list.push(clean);
    else rejected.push(a);
  }
  return { list, rejected, secrets: data.secrets };
}
// Ajoute des réponses à la progression ; retourne celles qui changent quelque
// chose. « Non notée » l’emporte : c’est une correction faite par le joueur.
function mergeAttempts(list) {
  const known = new Map([...attempts, ...dormant].map((a) => [a.id, a]));
  const changed = [];
  for (const a of list) {
    const current = known.get(a.id);
    if (current && (current.outcome === 'ungraded' || a.outcome !== 'ungraded')) continue;
    known.set(a.id, a);
    changed.push(a);
  }
  if (!changed.length) return changed;
  const playable = (a) => cardsById.has(a.card) || retiredCardIds.has(a.card);
  const all = [...known.values()].sort((a, b) => a.date - b.date);
  attempts = all.filter(playable);
  dormant = all.filter((a) => !playable(a));
  return changed;
}
// Une seule réponse par ligne : fichier lisible, trois fois moins lourd.
function saveText() {
  const lines = [...attempts, ...dormant].map((a) => JSON.stringify(a));
  return (
    '{"version":1,"secrets":' + JSON.stringify(secretCollection) + ',"attempts":[\n' + lines.join(',\n') + '\n]}'
  );
}

function openSave() {
  return new Promise((resolve, reject) => {
    // Un navigateur bloqué ne doit pas empêcher de jouer.
    const timer = setTimeout(() => reject(Error('Délai')), 4000);
    const request = indexedDB.open(saveDatabase, 1);
    request.onupgradeneeded = () => request.result.createObjectStore(saveStore, { keyPath: 'id' });
    request.onerror = () => {
      clearTimeout(timer);
      reject(request.error);
    };
    request.onsuccess = () => {
      clearTimeout(timer);
      const base = request.result;
      base.onversionchange = () => {
        base.close();
        if (saveBase === base) saveBase = null;
      };
      base.onclose = () => {
        if (saveBase === base) saveBase = null;
      };
      resolve(base);
    };
  });
}
const readSave = (base) =>
  new Promise((resolve, reject) => {
    const request = base.transaction(saveStore).objectStore(saveStore).getAll();
    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error);
  });
const writeSave = (base, list) =>
  new Promise((resolve, reject) => {
    const transaction = base.transaction(saveStore, 'readwrite');
    transaction.oncomplete = resolve;
    transaction.onabort = transaction.onerror = () => reject(transaction.error);
    for (const a of list) transaction.objectStore(saveStore).put(a);
  });

// Enregistre des réponses. L’écriture part tout de suite, sans attendre.
async function store(list) {
  for (const a of list) unsaved.set(a.id, a);
  // Copie : une réponse corrigée pendant l’écriture sera réécrite par son propre appel.
  const batch = list.map((a) => ({ ...a }));
  try {
    try {
      if (!saveBase) throw Error('Fermée');
      await writeSave(saveBase, batch);
    } catch {
      // Safari coupe parfois la connexion en arrière-plan : on la rouvre une fois.
      saveBase = await openSave();
      await writeSave(saveBase, [...unsaved.values()]);
    }
    for (const a of batch) if (unsaved.get(a.id)?.outcome === a.outcome) unsaved.delete(a.id);
    if (!unsaved.size) {
      try {
        localStorage.removeItem(storageKey);
      } catch {}
    }
    saveChannel?.postMessage(batch);
    showSaveAlert(false);
    showSaveStatus();
  } catch {
    const kept = saveItem(storageKey, JSON.stringify({ version: 1, attempts: [...unsaved.values()] }));
    showSaveAlert(!kept);
    if (kept) el('status').textContent = 'Progression gardée en secours dans ce navigateur. Exporte une copie par prudence.';
  }
}

let saveChannel = null;
try {
  saveChannel = new BroadcastChannel('edn-sprint');
  saveChannel.onmessage = (event) => {
    if (!saveLoaded || !Array.isArray(event.data)) return;
    if (!mergeAttempts(event.data.map(cleanAttempt).filter(Boolean)).length || demoAttempts || round?.active) return;
    resetRankBaseline();
    render();
    showSaveStatus();
  };
} catch {}

// Garde à part ce qui n’a pas pu être lu, sans écraser une copie précédente.
function setAside(text) {
  const kept = savedItem(unreadableKey);
  if (kept === text) return true;
  return saveItem(kept === null ? unreadableKey : unreadableKey + '-' + Date.now(), text);
}
async function loadSave() {
  let readable = true;
  try {
    saveBase = await openSave();
    mergeAttempts((await readSave(saveBase)).map(cleanAttempt).filter(Boolean));
  } catch {
    readable = false;
  }
  const old = savedItem(storageKey);
  let pending = [];
  if (old) {
    try {
      const save = parseSave(old);
      if (save.rejected.length) setAside(JSON.stringify(save.rejected));
      mergeAttempts(save.list);
      const current = new Map([...attempts, ...dormant].map((a) => [a.id, a]));
      pending = save.list.map((a) => current.get(a.id));
    } catch {
      // Texte abîmé : déplacé tel quel, ou laissé en place si le navigateur refuse.
      try {
        localStorage.removeItem(storageKey);
      } catch {}
      if (!setAside(old)) saveItem(storageKey, old);
    }
  }
  saveLoaded = true;
  if (pending.length) await store(pending);
  else if (!readable)
    el('status').textContent =
      'Progression enregistrée inaccessible pour le moment : recharge la page. Rien n’est effacé.';
  else showSaveStatus();
}

// Demande au navigateur de ne pas effacer la progression quand il manque de
// place. Chrome décide seul, Firefox pose la question au joueur.
let protectionAsked = false;
async function protectSave() {
  if (protectionAsked) return;
  protectionAsked = true;
  try {
    if (!(await navigator.storage.persisted())) await navigator.storage.persist();
  } catch {}
}

function showSaveStatus() {
  if (demoAttempts) return;
  const count = attempts.length;
  if (!count) {
    el('status').textContent = 'La progression est sauvegardée dans ce navigateur, à chaque réponse.';
    return;
  }
  const last = Number(savedItem(exportKey)) || 0;
  const days = Math.floor((Date.now() - last) / 864e5);
  const copy = !last
    ? 'aucune copie exportée'
    : 'dernière copie exportée ' + (days < 1 ? 'aujourd’hui' : 'il y a ' + days + ' jour' + (days > 1 ? 's' : ''));
  el('status').textContent =
    count.toLocaleString('fr-FR') + ' réponse' + (count > 1 ? 's' : '') + ' sauvegardée' + (count > 1 ? 's' : '') +
    ' dans ce navigateur · ' + copy + '.';
}
function showSaveAlert(on) {
  el('saveAlert').hidden = !on;
}

function exportSave() {
  const url = URL.createObjectURL(new Blob([saveText()], { type: 'application/json' }));
  const link = document.createElement('a');
  link.href = url;
  link.download = 'edn-sprint-progression-' + new Date().toLocaleDateString('sv-SE') + '.json';
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 3000);
  saveItem(exportKey, String(Date.now()));
  showSaveStatus();
}
async function importSave(file) {
  let save;
  try {
    save = parseSave(await file.text());
    if (!save.list.length && save.rejected.length) throw Error('Vide');
  } catch {
    el('status').textContent = 'Fichier incompatible. Progression conservée.';
    return;
  }
  const changed = mergeAttempts(save.list);
  mergeSecrets(save.secrets);
  if (changed.length) await store(changed);
  resetRankBaseline();
  render();
  el('status').textContent =
    changed.length.toLocaleString('fr-FR') + ' réponse' + (changed.length > 1 ? 's' : '') + ' importée' + (changed.length > 1 ? 's' : '') +
    (save.list.length > changed.length ? ', les autres étaient déjà là' : '') +
    (save.rejected.length ? ' · ' + save.rejected.length + ' illisible' + (save.rejected.length > 1 ? 's' : '') : '') + '.';
}
