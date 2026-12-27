'use strict';

// Cours « Le robinet du rein » : l’aldostérone est un robinet. Ouvert, il garde le sel et jette
// le potassium et l’acide ; fermé, c’est l’inverse.
//
// Valeurs : -1 baisse, 0 ne bouge pas, 1 monte. Une grandeur absente de « etat » reste éteinte :
// elle varie selon le cas, ou le cours n’en dit rien.
// « demandes » : ce qui est demandé un par un (palier 1). « aussi » : ce qui s’y ajoute quand
// toute la chaîne est à régler d’un coup (palier 2). « duos » : deux causes ensemble (palier 4).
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
// - Déshydratation sous IEC (arrêt transitoire) : La Revue du praticien, Conditions de prescription
//   des inhibiteurs du système rénine-angiotensine.
// - Insuffisance surrénale : natriurèse inadaptée en crise, rénine et kaliémie pour régler la
//   fludrocortisone : La Revue du praticien, Insuffisance surrénalienne périphérique.
// - Spironolactone avec un IEC, ou avec un diurétique qui fait perdre le potassium : Vidal,
//   Spironolactone. Dans l’hyperaldostéronisme primaire, rénine à faire remonter : Endocrine
//   Society, Primary Aldosteronism, 2025.
const cours = {
  titre: 'Le robinet du rein',
  matiere: 'nephro',
  accroche:
    'Tourne le robinet, prédis ce qui suit, puis réponds à cinq questions du jeu. Si tu hésites, la bonne réponse s’allume.',
  idee: 'Une seule idée : l’aldostérone ouvre le robinet qui garde le sel et jette le potassium.',
  rappel: 'Pense au robinet : ouvert ou fermé ?',
  // Réponses à faire tomber par paires dans les questions finales : il faut trancher.
  opposees: [['Hypokaliémie', 'Hyperkaliémie']],
  // Colonne de gauche, puis colonne de droite.
  gauche: 3,
  colonnes: '0.95fr 0.95fr 1.25fr', // sur téléphone, « Aldostérone » est le mot le plus long
  carnet: { renine: 'Rénine', aldosterone: 'Aldostérone', potassium: 'Potassium' },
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
      aussi: [['acide', -1, 'L’acide part avec le potassium : c’est l’alcalose.']],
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
      aussi: [
        ['volume', -1, 'Le sel perdu emporte l’eau : le volume baisse.'],
        ['acide', 1, 'Robinet fermé : l’acide reste dans le sang, avec le potassium.'],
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
      aussi: [
        ['renine', 0, 'Le rein n’a pas besoin de l’ACTH pour régler sa rénine.'],
        ['sel', 0, 'Le robinet marche : le rein garde son sel normalement.'],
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
      aussi: [['renine', 1, 'L’angiotensine II ne freine plus la rénine : elle monte.']],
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
      aussi: [
        ['volume', -1, 'Le sel perdu emporte l’eau : le volume baisse.'],
        ['renine', 1, 'Le volume baisse : le rein libère de la rénine.'],
        ['aldosterone', 1, 'La rénine monte, l’aldostérone suit. Mais la cellule ne l’entend pas.'],
      ],
      etat: { volume: -1, renine: 1, aldosterone: 1, sel: 1, potassium: 1 },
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
      aussi: [
        ['aldosterone', 1, 'La rénine monte, l’aldostérone suit.'],
        ['sel', 1, 'C’est un diurétique : il fait partir plus de sel que le robinet n’en reprend.'],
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
      aussi: [['renine', 1, 'Le volume baisse : le rein libère de la rénine.']],
      etat: { volume: -1, renine: 1, aldosterone: 1, potassium: -1, acide: -1 },
      retenir:
        'Le potassium part surtout dans l’urine, peu dans les vomissements : hypokaliémie et alcalose.',
    },
  ],
  duos: [
    {
      id: 'iec-deshydrate',
      pour: ['hemorragie'],
      nom: 'Déshydratation sous ramipril',
      coup: 'Le volume baisse, et l’angiotensine II manque.',
      donne: { volume: -1 },
      barrage: 'angiotensine',
      demandes: [
        ['renine', 1, 'Le volume baisse et plus rien ne freine la rénine : elle monte.'],
        ['aldosterone', -1, 'Sans angiotensine II, l’ordre n’arrive pas à la surrénale.'],
        ['potassium', 1, 'Le robinet ne peut pas s’ouvrir : le potassium reste dans le sang.'],
      ],
      etat: { volume: -1, renine: 1, aldosterone: -1, potassium: 1 },
      retenir:
        'Insuffisance rénale aiguë et hyperkaliémie : l’IEC s’arrête le temps de la déshydratation.',
    },
    {
      id: 'iec-spironolactone',
      pour: ['iec', 'spironolactone'],
      nom: 'Ramipril et spironolactone',
      coup: 'L’ordre est coupé deux fois.',
      donne: {},
      barrage: ['angiotensine', 'cellule'],
      robinet: -1,
      demandes: [
        ['volume', -1, 'Le sel perdu emporte l’eau : le volume baisse.'],
        ['renine', 1, 'Le volume baisse et plus rien ne freine la rénine : elle monte.'],
        ['sel', 1, 'Robinet fermé : le sel part dans l’urine.'],
        ['potassium', 1, 'Robinet fermé deux fois : le potassium s’accumule.'],
      ],
      etat: { volume: -1, renine: 1, sel: 1, potassium: 1 },
      retenir: 'Les deux effets s’ajoutent : contrôler la kaliémie et la fonction rénale.',
    },
    {
      id: 'addison-deshydrate',
      pour: ['addison'],
      nom: 'Insuffisance surrénale primaire et déshydratation',
      coup: 'Volume bas et surrénale détruite.',
      donne: { volume: -1 },
      demandes: [
        ['renine', 1, 'Le volume baisse : le rein appelle à l’aide.'],
        ['aldosterone', -1, 'La surrénale détruite ne peut pas répondre.'],
        ['sel', 1, 'Robinet fermé : le sel fuit encore, alors qu’il faudrait le garder.'],
        ['potassium', 1, 'Robinet fermé : le potassium reste dans le sang.'],
      ],
      etat: { volume: -1, renine: 1, aldosterone: -1, sel: 1, potassium: 1, acide: 1 },
      retenir:
        'C’est la crise surrénale : du sel fuit dans l’urine malgré la déshydratation, avec une kaliémie haute.',
    },
    {
      id: 'addison-traite',
      pour: ['addison'],
      nom: 'Insuffisance surrénale primaire bien traitée',
      coup: 'Le comprimé remplace l’aldostérone.',
      donne: { volume: 0 },
      robinet: 0,
      demandes: [
        ['renine', 0, 'Le volume est revenu à la normale : le rein n’appelle plus.'],
        ['aldosterone', -1, 'La surrénale reste détruite : c’est le comprimé qui travaille.'],
        ['sel', 0, 'Le comprimé règle le robinet : le sel ne fuit plus.'],
        ['potassium', 0, 'Le robinet marche de nouveau : le potassium revient à la normale.'],
      ],
      etat: { volume: 0, renine: 0, aldosterone: -1, sel: 0, potassium: 0, acide: 0 },
      retenir: 'La kaliémie et la rénine servent à régler la dose de fludrocortisone.',
    },
    {
      id: 'primaire-traite',
      pour: ['primaire'],
      nom: 'Hyperaldostéronisme primaire sous spironolactone',
      coup: 'La dose est bien réglée.',
      donne: { volume: 0 },
      barrage: 'cellule',
      robinet: 0,
      demandes: [
        ['renine', 0, 'Le volume est revenu à la normale : la rénine n’est plus écrasée.'],
        [
          'aldosterone',
          1,
          'La surrénale en fabrique toujours trop, mais la cellule l’entend moins.',
        ],
        ['potassium', 0, 'Le robinet n’est plus grand ouvert : le potassium revient à la normale.'],
      ],
      etat: { volume: 0, renine: 0, aldosterone: 1, potassium: 0, acide: 0 },
      retenir: 'La spironolactone agit après l’aldostérone : elle ne la fait pas baisser.',
    },
    {
      id: 'furosemide-spironolactone',
      pour: ['furosemide'],
      nom: 'Furosémide et spironolactone',
      coup: 'Le sel fuit avant le robinet, et le robinet se ferme.',
      donne: {},
      barrage: 'cellule',
      robinet: -1,
      flot: 2,
      demandes: [
        ['volume', -1, 'Deux diurétiques : le sel perdu emporte l’eau.'],
        ['renine', 1, 'Le volume baisse : le rein libère de la rénine.'],
        ['aldosterone', 1, 'La rénine monte, l’aldostérone suit. Mais la cellule ne l’entend pas.'],
        ['sel', 1, 'Le sel fuit aux deux endroits.'],
      ],
      etat: { volume: -1, renine: 1, aldosterone: 1, sel: 1 },
      retenir:
        'Sur le potassium, l’un fait perdre et l’autre garde : la kaliémie peut aller dans les deux sens.',
    },
    {
      id: 'corticotrope-vomissements',
      pour: ['corticotrope', 'vomissements'],
      nom: 'Insuffisance corticotrope et vomissements',
      coup: 'L’ACTH manque, et l’acide part.',
      donne: { volume: -1, acide: -1 },
      demandes: [
        ['renine', 1, 'Le volume baisse : le rein libère de la rénine.'],
        ['aldosterone', 1, 'Elle obéit à la rénine : l’ACTH qui manque n’y change rien.'],
        ['potassium', -1, 'Robinet ouvert : le potassium part dans l’urine.'],
      ],
      etat: { volume: -1, renine: 1, aldosterone: 1, potassium: -1, acide: -1 },
      retenir:
        'Le robinet s’ouvre encore. Dans une insuffisance surrénale primaire, il resterait fermé.',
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
