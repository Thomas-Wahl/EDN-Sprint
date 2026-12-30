'use strict';

// Écrans « Cours » (cours.html) et « Mini-jeux » (index.html). Les cours tiennent sur un écran ; les mini-jeux
// sont rangés par matière : une tuile par matière, puis ses jeux (index.html#cardio).

// Petite grille du « Calendrier effacé » : teinte de chaque ligne et cases remplies.
const cases = document.getElementById('cases');
if (cases)
  cases.innerHTML = [
    [190, [0, 2, 5]],
    [330, [0, 2]],
    [268, [1, 3, 6]],
    [225, [4]],
    [52, [6, 7]],
  ]
    .flatMap(([teinte, pleines], ligne) =>
      Array.from({ length: 8 }, (_, colonne) => {
        const couleur = pleines.includes(colonne) ? ` style="fill:hsl(${teinte} 83% 74%)"` : '';
        return `<rect x="${18 + colonne * 26}" y="${14 + ligne * 19}" width="22" height="15" rx="4"${couleur} />`;
      }),
    )
    .join('');

const embleme = (matiere) =>
  `<svg viewBox="0 0 32 32" aria-hidden="true"><path d="${marks[themes[matiere].emblem]}" /></svg>`;
// « data-nom » : une matière qui porte ici un nom plus large que dans le jeu principal (« Prévention et cancer »).
const nomDe = (section) => section.dataset.nom ?? themes[section.id].label;
const sections = [...document.querySelectorAll('.matiere')].sort((a, b) =>
  nomDe(a).localeCompare(nomDe(b), 'fr'),
);
const tuiles = document.getElementById('tuiles');
const pluriel = (n) => `${n} mini-jeu${n > 1 ? 'x' : ''}`;
for (const section of sections) section.style.setProperty('--subject-hue', themes[section.id].hue);
if (tuiles)
  tuiles.innerHTML = sections
    .map((section) => {
      const { hue } = themes[section.id];
      return (
        `<a class="tuile" style="--subject-hue:${hue}" href="#${section.id}">${embleme(section.id)}` +
        `<span><strong>${nomDe(section)}</strong>${section.dataset.sous ? `<small>${section.dataset.sous}</small>` : ''}` +
        `<small>${pluriel(section.querySelectorAll('.carte').length)}</small></span>` +
        `<progress max="1" value="0" aria-label="Su"></progress></a>`
      );
    })
    .join('');

// Relu aussi au retour arrière : le navigateur ressort alors la page telle quelle.
function montrerBilans() {
  const bilans = lireBilans();
  for (const carte of document.querySelectorAll('.carte')) {
    const niveaux = bilans[carte.dataset.jeu];
    carte.querySelector('.bilan').innerHTML = niveaux
      ? niveaux
          .map(
            ([nom, su, total]) =>
              `<small>${nom}</small><progress max="${total}" value="${su}"></progress><small>${su} / ${total}</small>`,
          )
          .join('')
      : '<small>Pas encore joué</small>';
  }
  // La barre d’une matière : la part sue, tous ses jeux comptant autant.
  sections.forEach((section, i) => {
    const parts = [...section.querySelectorAll('.carte')].map((carte) => {
      const niveaux = bilans[carte.dataset.jeu] ?? [],
        somme = (k) => niveaux.reduce((s, n) => s + n[k], 0);
      return somme(2) ? somme(1) / somme(2) : 0;
    });
    tuiles.children[i].querySelector('progress').value =
      parts.reduce((s, x) => s + x, 0) / parts.length;
  });
  // Proposés d’après les erreurs du jeu principal : seulement ce que cet écran contient.
  const proposes = document.getElementById('proposes'),
    ici = [...document.querySelectorAll('.carte')].map((carte) => carte.getAttribute('href')),
    liste = lireProposes()
      .filter((x) => ici.includes(x.page) && themes[x.theme])
      .slice(0, 2);
  proposes.innerHTML = liste.length
    ? '<small>D’après tes erreurs récentes</small>' +
      liste
        .map(
          (x) =>
            `<a style="--subject-hue:${themes[x.theme].hue}" href="${x.page}">${embleme(x.theme)}<span><strong></strong><small></small></span></a>`,
        )
        .join('')
    : '';
  liste.forEach((x, i) => {
    const lien = proposes.querySelectorAll('a')[i];
    lien.querySelector('strong').textContent = x.nom;
    lien.querySelector('small').textContent = x.famille ?? themes[x.theme].label;
    const chance = pertinence.dePage(x.page, { court: true });
    if (chance) lien.append(chance);
  });
  proposes.dataset.nombre = liste.length;
  montrerMatiere();
}

// L’adresse dit la matière ouverte : le bouton « précédent » du navigateur marche aussi.
const versMenu = document.getElementById('versMenu'),
  titre = document.querySelector('h1'),
  sousTitre = document.getElementById('sousTitre'),
  depart = [titre.textContent, sousTitre.textContent];
function montrerMatiere() {
  const ouverte = sections.find((section) => '#' + section.id === location.hash);
  for (const section of sections) section.hidden = section !== ouverte;
  if (tuiles) tuiles.hidden = Boolean(ouverte);
  const proposes = document.getElementById('proposes');
  proposes.hidden = Boolean(ouverte) || proposes.dataset.nombre === '0';
  versMenu.textContent = ouverte ? '‹ Mini-jeux' : '‹ Accueil';
  versMenu.href = ouverte ? '#' : '../index.html';
  [titre.textContent, sousTitre.textContent] = ouverte
    ? [nomDe(ouverte), pluriel(ouverte.querySelectorAll('.carte').length)]
    : depart;
  document.documentElement.style.setProperty(
    '--subject-hue',
    ouverte ? themes[ouverte.id].hue : 190,
  );
  document.querySelector('.arena').scrollTop = 0;
}
addEventListener('hashchange', montrerMatiere);
addEventListener('pageshow', montrerBilans);
montrerBilans();

// Échap remonte d’un écran, comme « ‹ ».
addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && !e.repeat && !document.querySelector('dialog[open]')) versMenu.click();
});

// Un retour sur l’écran entier ; chaque jeu a aussi son drapeau.
createFeedback({
  place: document.querySelector('.controls'),
  name: tuiles ? 'Écran des mini-jeux' : 'Écran des cours',
});
