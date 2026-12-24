'use strict';

// Petite grille du « Calendrier effacé » : teinte de chaque ligne et cases remplies.
document.getElementById('cases').innerHTML = [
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
}
addEventListener('pageshow', montrerBilans);
