'use strict';

// Cours « Le robinet du rein » : l’aldostérone est un robinet. Ouvert, il garde le sel et jette
// le potassium et l’acide ; fermé, c’est l’inverse.
//
// Valeurs : -1 baisse, 0 ne bouge pas, 1 monte. Une grandeur absente de « etat » reste éteinte :
// elle varie selon le cas, ou le cours n’en dit rien.
//
// Sources :
// - Chaîne rénine, angiotensine, aldostérone et canal collecteur (Na⁺, K⁺) : Vidal, Physiopathologie
//   de l’hyperkaliémie. H⁺ : Manuel MSD, Acidose tubulaire rénale (type 4) et Alcalose métabolique.
// - Insuffisance rénale fonctionnelle (natriurèse < 20 mmol/L) : La Revue du praticien,
//   Insuffisance rénale aiguë.
// - Hyperaldostéronisme primaire (rénine basse) : La Revue du praticien, Hypokaliémie ; Manuel MSD.
// - Insuffisance surrénale primaire et corticotrope : cours du collège d’endocrinologie (UNF3S).
// - IEC, sartans, spironolactone, diurétiques, effet sur rénine et aldostérone : Endocrine Society,
//   Primary Aldosteronism, tableau 6.
// - Vomissements (fuite surtout rénale du potassium) : Manuel MSD, Hypokaliémie.
const cours = {
  grandeurs: {
    volume: 'Volume de sang',
    renine: 'Rénine',
    aldosterone: 'Aldostérone',
    sel: 'Sodium urinaire',
    potassium: 'Potassium du sang',
    acide: 'Acidité du sang',
  },
  situations: [
    {
      id: 'hemorragie',
      nom: 'Hémorragie',
      coup: 'Le volume de sang baisse.',
      donne: { volume: -1 },
      demandes: [
        ['renine', 1, 'Le rein reçoit moins de sang : il libère de la rénine.'],
        ['aldosterone', 1, 'La rénine fait monter l’angiotensine II, puis l’aldostérone.'],
        ['sel', -1, 'Robinet ouvert : le sel rentre dans le sang, il en reste peu dans l’urine.'],
      ],
      etat: { volume: -1, renine: 1, aldosterone: 1, sel: -1 },
      retenir:
        'Le rein garde son sel : natriurèse sous 20 mmol/L. C’est la signature de l’insuffisance rénale fonctionnelle.',
    },
    {
      id: 'primaire',
      nom: 'Hyperaldostéronisme primaire',
      coup: 'La surrénale fabrique trop d’aldostérone.',
      donne: { aldosterone: 1 },
      demandes: [
        ['potassium', -1, 'Robinet ouvert : le potassium part dans l’urine.'],
        ['volume', 1, 'Le sel gardé retient l’eau : le volume et la tension montent.'],
        ['renine', -1, 'Le rein reçoit assez de sang : il coupe la rénine.'],
      ],
      etat: { volume: 1, renine: -1, aldosterone: 1, potassium: -1, acide: -1 },
      retenir: 'Hypertension, potassium bas, rénine basse : la surrénale décide toute seule.',
    },
    {
      id: 'addison',
      nom: 'Insuffisance surrénale primaire',
      coup: 'La surrénale ne fabrique plus d’aldostérone.',
      donne: { aldosterone: -1 },
      demandes: [
        ['potassium', 1, 'Robinet fermé : le potassium reste dans le sang.'],
        ['sel', 1, 'Robinet fermé : le sel fuit dans l’urine.'],
        [
          'renine',
          1,
          'Le sel perdu fait baisser le volume : le rein appelle à l’aide, sans réponse.',
        ],
      ],
      etat: { volume: -1, renine: 1, aldosterone: -1, sel: 1, potassium: 1, acide: 1 },
      retenir: 'Le sel fuit, le potassium reste : tension et natrémie basses, kaliémie haute.',
    },
    {
      id: 'corticotrope',
      nom: 'Insuffisance corticotrope',
      coup: 'L’hypophyse ne fabrique plus d’ACTH.',
      donne: {},
      demandes: [
        ['aldosterone', 0, 'L’aldostérone obéit à la rénine, pas à l’ACTH.'],
        ['potassium', 0, 'Le robinet marche : le potassium ne bouge pas.'],
      ],
      etat: { volume: 0, renine: 0, aldosterone: 0, sel: 0, potassium: 0 },
      retenir:
        'L’ACTH commande le cortisol, la rénine commande l’aldostérone : pas d’hyperkaliémie ici.',
    },
    {
      id: 'iec',
      nom: 'Ramipril (IEC)',
      coup: 'L’angiotensine II n’est plus fabriquée.',
      donne: {},
      barrage: 'angiotensine',
      demandes: [
        ['aldosterone', -1, 'Sans angiotensine II, l’ordre n’arrive plus à la surrénale.'],
        ['potassium', 1, 'Robinet presque fermé : le potassium reste dans le sang.'],
      ],
      etat: { renine: 1, aldosterone: -1, potassium: 1 },
      retenir:
        'IEC ou sartan : contrôler la kaliémie, surtout si le rein est malade ou avec la spironolactone.',
    },
    {
      id: 'spironolactone',
      nom: 'Spironolactone',
      coup: 'La cellule n’entend plus l’aldostérone.',
      donne: {},
      barrage: 'cellule',
      robinet: -1,
      demandes: [
        ['sel', 1, 'Robinet fermé : le sel part dans l’urine, c’est un diurétique.'],
        ['potassium', 1, 'Robinet fermé : le potassium reste dans le sang.'],
      ],
      etat: { renine: 1, aldosterone: 1, sel: 1, potassium: 1 },
      retenir:
        'Un diurétique qui garde le potassium : danger d’hyperkaliémie avec un IEC ou un rein malade.',
    },
    {
      id: 'furosemide',
      nom: 'Furosémide',
      coup: 'Le sel fuit avant le robinet : le volume baisse.',
      donne: { volume: -1 },
      flot: 2,
      demandes: [
        ['renine', 1, 'Le volume baisse : le rein libère de la rénine.'],
        [
          'potassium',
          -1,
          'Beaucoup de sel arrive au robinet ouvert : le potassium part en échange.',
        ],
        ['acide', -1, 'L’acide part avec le potassium : c’est l’alcalose.'],
      ],
      etat: { volume: -1, renine: 1, aldosterone: 1, sel: 1, potassium: -1, acide: -1 },
      retenir: 'Hypokaliémie et alcalose : pareil avec un thiazidique.',
    },
    {
      id: 'vomissements',
      nom: 'Vomissements répétés',
      coup: 'L’eau et l’acide partent par l’estomac.',
      donne: { volume: -1, acide: -1 },
      demandes: [
        ['aldosterone', 1, 'Le volume baisse : la rénine monte, puis l’aldostérone.'],
        ['potassium', -1, 'Robinet ouvert : le potassium part dans l’urine.'],
      ],
      etat: { volume: -1, renine: 1, aldosterone: 1, potassium: -1, acide: -1 },
      retenir:
        'Le potassium part surtout dans l’urine, peu dans les vomissements : hypokaliémie et alcalose.',
    },
  ],
  // La goutte : une electro lente et liquide, basse ronde, cloches en écho.
  morceau: {
    id: 'cours-goutte',
    key: 38,
    scale: [0, 2, 3, 5, 7, 9, 10],
    swing: 0.1,
    kick: 'x... ..x. x... ....',
    snare: '.... x... .... x..x',
    hat: '..x. ..xx ..x. .xx.',
    bass: { synth: 'sub', pattern: '0--- ..4. 7--- 4.2.' },
    arp: 'bell',
    lead: 'pluck',
    bright: 3900,
    chords: [
      [0, 3, 6, 4],
      [0, 5, 3, 4],
    ],
    melodies: [
      '4--- 2.4. 6--- 4... 2--- 0.2. 4--- ....',
      '..7. 6.4. ..6. 4.2. ..4. 2.0. 2--- ....',
      '0.4. 7--- 6.4. 2--- 0.4. 9--- 7.6. 4---',
    ],
  },
};
