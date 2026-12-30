'use strict';

// Navigation commune à toutes les pages de cours et de mini-jeux (choix de l’auteur, 29 décembre 2026) :
// où mène « ‹ » en haut à gauche, les deux sorties de la pause, le bouton coloré du bilan, le son retenu
// d’une page à l’autre, l’interrupteur de l’aide. À charger après bilans.js et avant le jeu.

// Le choix du son est celui du jeu principal (src/game.js). Jamais choisi : le son est allumé ici.
const cleSon = 'edn-sprint-son';
function sonCoupe() {
  try {
    return localStorage.getItem(cleSon) === 'off';
  } catch {
    return false;
  }
}
function retenirSon(allume) {
  try {
    localStorage.setItem(cleSon, allume ? 'on' : 'off');
  } catch {}
}

// L’aide : allumée par défaut, coupée par le même interrupteur au départ, en pause et au bilan de tous les
// cours et mini-jeux (choix de l’auteur, 29 décembre 2026). Chaque niveau, ou chaque cours, garde le sien.
// Le jeu appelle reglerAide quand il change de niveau, puis lit « aideActive » au moment d’aider : coupée,
// rien ne s’allume, sauf sur ce qui vient d’être raté deux fois de suite.
const cleAide = 'edn-sprint-sans-aide';
let aideActive = true,
  lieuAide = '',
  suivreAide;
const interrupteurs = [];
function lireSansAide() {
  try {
    const liste = JSON.parse(localStorage.getItem(cleAide));
    return Array.isArray(liste) ? liste : [];
  } catch {
    return [];
  }
}
function montrerAide() {
  for (const b of interrupteurs) {
    b.setAttribute('aria-checked', String(aideActive));
    b.querySelector('small').textContent = aideActive
      ? 'Elle guide tes premiers essais, puis s’efface.'
      : 'Elle ne revient qu’après deux erreurs de suite.';
  }
}
// « lieu » : la clé du niveau ou du cours ; « suivre » : ce que le jeu refait quand le joueur change d’avis.
function reglerAide(lieu, suivre) {
  lieuAide = lieu;
  suivreAide = suivre;
  aideActive = !lireSansAide().includes(lieu);
  montrerAide();
}
function creerInterrupteur() {
  const b = document.createElement('button');
  b.type = 'button';
  b.className = 'interrupteur';
  b.setAttribute('role', 'switch');
  b.innerHTML = '<span><b>Aide</b><small></small></span><i aria-hidden="true"></i>';
  b.onclick = (e) => {
    aideActive = !aideActive;
    const autres = lireSansAide().filter((x) => x !== lieuAide);
    try {
      localStorage.setItem(cleAide, JSON.stringify(aideActive ? autres : [...autres, lieuAide]));
    } catch {}
    montrerAide();
    suivreAide?.();
    // Au doigt ou à la souris, Entrée reste au bouton pour jouer.
    if (e.detail)
      b.closest('.launch-overlay, .suite')
        .querySelector('.play-disc, .primary')
        ?.focus({ preventScroll: true });
  };
  interrupteurs.push(b);
  montrerAide();
  return b;
}

// Cours et mini-jeux proposés d’après les erreurs : la liste est écrite par le jeu principal (src/cours.js).
const cleProposes = 'edn-sprint-proposes';
function lireProposes() {
  try {
    const liste = JSON.parse(localStorage.getItem(cleProposes));
    return Array.isArray(liste) ? liste : [];
  } catch {
    return [];
  }
}

// Les deux sorties de l’écran de pause, lues par createPauseScreen (src/pause.js). Vide hors d’un jeu.
const sortiesPause = {};

{
  // La matière d’un mini-jeu, pour y revenir : sa famille de médicaments, sinon son fichier, sinon son dossier.
  // Mêmes noms que les sections de index.html. Un nouveau dossier ou une nouvelle famille s’ajoute ici.
  const matieres = {
    ecg: 'cardio',
    auscultation: 'cardio',
    neurologie: 'neuro',
    vaccins: 'prevention',
    tension: 'cardio',
    sang: 'hemato',
    'la-cascade': 'hemato',
    douleur: 'rhumato',
    'la-balance': 'rhumato',
    immuno: 'rhumato',
    os: 'rhumato',
    metabolisme: 'endo',
    'les-courbes': 'endo',
    psy: 'psy',
    addictions: 'psy',
    neuro: 'neuro',
    antibiotiques: 'infectio',
    virus: 'infectio',
    gyneco: 'gyn',
    oeil: 'ophtalmo',
    'l-oeil-sous-pression': 'ophtalmo',
    souffle: 'pneumo',
    'l-escalier': 'pneumo',
    'la-crise': 'pneumo',
    chimio: 'prevention',
    'la-cure': 'prevention',
  };
  const $ = (id) => document.getElementById(id),
    [dossier, fichier] = location.pathname.split('/').slice(-2),
    jeu = fichier.replace('.html', ''),
    famille =
      new URLSearchParams(location.search).get('famille') ??
      document.documentElement.dataset.famille,
    retour = $('versMenu'),
    pause = $('pause');

  if (retour && pause) {
    const cours = dossier === 'cours',
      matiere = matieres[famille] ?? matieres[jeu] ?? matieres[dossier] ?? 'cardio',
      nom = cours ? 'Cours' : themes[matiere].label.split('-')[0]; // « Gynécologie » suffit
    retour.href = cours ? '../cours.html' : '../index.html#' + matiere;
    retour.textContent = '‹ ' + nom;
    const sortie = $('sortie');
    sortie.href = retour.href;
    sortie.textContent = nom;

    // En pleine partie, « ‹ » et « EDN Sprint » mettent d’abord en pause ; un second appui quitte.
    for (const lien of [retour, document.querySelector('.marque')])
      lien?.addEventListener('click', (e) => {
        if (pause.disabled || document.querySelector('.pause-screen:not([hidden])')) return;
        e.preventDefault();
        pause.click();
      });
    Object.assign(sortiesPause, {
      debut: cours ? 'Recommencer' : 'Changer de niveau',
      apres: cours ? () => $('commencer').click() : undefined,
      quitter: cours ? 'Quitter vers les cours' : 'Quitter vers ' + nom,
      href: retour.href,
      aide: creerInterrupteur,
    });
    const choix = document.querySelector('#accueil .choix'), // d’autres réglages, sur une même ligne
      niveaux = $('niveaux');
    if (choix) choix.prepend(creerInterrupteur());
    else if (niveaux) niveaux.before(creerInterrupteur());
    else $('accueil').append(creerInterrupteur());
    sortie.before(creerInterrupteur());
    $('son').setAttribute('aria-pressed', String(!sonCoupe()));

    // Bilan : la suite est en couleur quand ce niveau (ou ce cours) est acquis, sinon c’est « Rejouer ».
    const suite = $('suivant') ?? $('apres'),
      acquis = () => {
        if (cours) {
          try {
            const { reussi } = JSON.parse(localStorage.getItem('edn-sprint-cours-' + document.documentElement.dataset.cours)) ?? {};
            return Date.now() - reussi < 5000;
          } catch {
            return false;
          }
        }
        const bilans = lireBilans(),
          niveaux = bilans[`${jeu}-${famille}`] ?? bilans[jeu],
          rang = document.querySelector('#niveaux [aria-pressed="true"]')?.dataset.n;
        const [, su, total] = niveaux?.[rang] ?? [];
        return total > 0 && su >= total;
      };
    let vuA = 0;
    new MutationObserver(() => {
      if ($('bilan').hidden) return;
      vuA = performance.now();
      const avance = Boolean(suite && !suite.hidden && acquis());
      if (suite) {
        suite.classList.toggle('primary', avance);
        $('encore').classList.toggle('primary', !avance);
      }
      // Joué : la proposition disparaît, le jeu principal en refera au besoin.
      const page = `${dossier}/${fichier}${location.search}`;
      try {
        localStorage.setItem(
          cleProposes,
          JSON.stringify(lireProposes().filter((x) => x.page !== page)),
        );
      } catch {}
    }).observe($('bilan'), { attributes: true, attributeFilter: ['hidden'] });
    // Un appui parti pour la dernière réponse ne doit pas sauter le bilan.
    document.querySelector('.suite').addEventListener(
      'click',
      (e) => {
        if (performance.now() - vuA > 600) return;
        e.preventDefault();
        e.stopPropagation();
      },
      true,
    );
  }
}
