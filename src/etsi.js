'use strict';

// « Et si… » (2026-12-28, idée approuvée par l’auteur). Après une bonne réponse, un
// seul détail du cas change : le joueur dit si la réponse change aussi. Les
// questions sont écrites dans data/etsi.js et se posent comme une précision bonus.
const whatIfs = new Map();
for (const line of ednEtSi.trim().split('\n')) {
  const [ids, prompt, answer, traps, why] = line.split(' | ');
  for (const id of ids.split(' ')) {
    if (!whatIfs.has(id)) whatIfs.set(id, []);
    whatIfs.get(id).push({ prompt: prompt.replace(' ?', '\u00a0?'), answer, traps: traps.split(' ; '), why });
  }
}
// Une question ratée revient au passage suivant de la carte, une question réussie
// laisse la place à la suivante. La question à l’envers montre d’autres cas : rien.
function whatIfStep(card) {
  const list = card.form === 'envers' ? null : whatIfs.get(card.id);
  if (!list) return null;
  const { prompt, answer, traps, why } = list[(historyIndex().get(card.id)?.whatIfs ?? 0) % list.length];
  const same = answer === '=';
  const usual = rightLabel(cardsById.get(card.id));
  const options = [{ label: usual, correct: same }, ...traps.map((label) => ({ label, correct: false }))];
  if (!same) options.push({ label: answer, correct: true });
  return { prompt, why, whatIf: true, same, input: { mode: 'single', options } };
}

// Ces questions sont rares dans la banque : une petite part des tirages leur est
// réservée tant qu’il en reste à découvrir, avec les mêmes poids que d’habitude.
const WHAT_IF_SHARE = 0.06;
function whatIfPool(pool, history) {
  if (demoAttempts || Math.random() >= WHAT_IF_SHARE) return pool;
  const waiting = pool.filter((card) => whatIfs.has(card.id) && !history.has(card.id));
  return waiting.length ? waiting : pool;
}
