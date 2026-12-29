'use strict';

// Cours « Le choc » : tension = débit × résistances. Le débit vient d’une pompe qui ne pompe que ce
// qui lui revient. La pompe, le volume, un obstacle ou les tuyaux : quand l’un lâche, les autres
// compensent, et l’examen au lit le montre. Peau froide : tuyaux serrés, donc débit bas ; les
// jugulaires et les poumons disent pourquoi. Peau chaude : ce sont les tuyaux qui ont lâché.
//
// Les jauges de gauche sont le calcul (débit, résistances, tension), celles de droite l’examen.
// « aussi » et « etat » ne citent que ce qui se défend : par exemple rien sur le débit d’une
// anaphylaxie, tantôt haut, tantôt bas, ni sur les poumons d’un pneumothorax.
// « panne » : ce que la scène montre (choc.js, dans le dossier des cours).
//
// Laissés de côté exprès : les doses des amines, le choix des solutés et des dérivés du sang,
// l’antibiothérapie du sepsis, les définitions chiffrées (Sepsis-3, SCAI), l’échographie et le
// cathétérisme, qui s’apprennent dans le jeu principal ; le lactate, cité dans les phrases.
//
// Sources :
// - Mécanismes, signes, remplissage selon le type de choc : La Revue du praticien, État de choc ;
//   UNF3S, Réanimation, États de choc ; Manuel MSD, Choc (tous les hypotendus ne sont pas en choc).
// - Pression pulsée pincée, diastolique basse, jugulaires, bloc complet et médicaments qui
//   ralentissent, ventilation et obstacle : SFMU, États de choc, algorithme et tableaux.
// - Infarctus du ventricule droit, ruptures de pilier ou de septum : Manuel MSD, Complications des
//   syndromes coronariens aigus.
// - Tamponnade : Revue médicale de Liège, 2018. Embolie grave, remplissage limité à 500 mL,
//   ventricule droit dilaté : UNF3S, Réanimation, Embolie pulmonaire.
// - Hémorragie, vasopresseur après le début du remplissage : SFAR, Réanimation du choc hémorragique,
//   2015. Tension longtemps gardée chez l’enfant et l’adulte jeune : MSF, Guide clinique, État de choc.
// - Brûlure (plasma, débit bas, résistances hautes) : Burn care and wound healing, PMC5627559.
// - Anaphylaxie, effets de l’adrénaline, bêtabloquant et glucagon : SFMU, Anaphylaxie, 2016.
// - Choc neurogénique (au-dessus de T4, pouls lent, peau chaude ; chercher d’abord une hémorragie) :
//   StatPearls NBK459361. Enfant (arrêter de remplir devant des crépitants ou un gros foie) :
//   Resuscitation Council UK et NHS Scotland, 2021.
// - Insuffisance surrénale (perte de sel, vaisseaux sourds aux amines) : SFMU, Urgences 2015.
// - Vérapamil et bêtabloquants : Tox Info Suisse. OAP sur poussée de tension, dérivés nitrés : Vidal,
//   Insuffisance cardiaque aiguë ; Revue médicale de Liège, 2024.
// - Debout, pouls qui accélère ou non : questions de l’item 342 et de l’item 131.
const cours = (() => {
  // Petits dessins des jauges, dans un cadre de 48 × 20.
  const bas = 'M24 3v13m-6-6 6 6 6-6',
    egal = 'M15 7h18M15 13h18',
    haut = 'M24 17V4m-6 6 6-6 6 6',
    main = 'M14 18v-6l-4-4 2-2 5 4V4h3v5-7h3v7-6h3v6-4h3v9l-2 4z',
    cadran = 'M11 17a13 13 0 0 1 26 0',
    cou = 'M16 2q3 8-5 16M32 2q-3 8 5 16',
    poumon =
      'M24 2v6M22 6q-1 11-9 11-3 0-2-5 2-7 7-7 4 0 4 5M26 6q1 11 9 11 3 0 2-5-2-7-7-7-4 0-4 5';
  return {
    titre: 'Le choc',
    matiere: 'cardio',
    accroche:
      'Vide le circuit, fatigue la pompe, ouvre les tuyaux, et regarde ce que le corps répond. Puis trouve ce qui a lâché et réponds à cinq questions du jeu.',
    idee: 'Une seule idée : tension = débit × résistances. La pompe, le volume ou les tuyaux : quand l’un lâche, les autres compensent, et la peau te dit lequel.',
    rappel:
      'Peau chaude : les tuyaux ont lâché. Peau froide : lis les jugulaires, puis les poumons.',
    gauche: 3,
    colonnesBas: '1.16fr 1.16fr 0.86fr 0.86fr',
    ecart: '6px',
    parPartie: 8,
    puces: { debit: '#ff6f6f' },
    carnet: { jugulaires: 'Jugulaires', poumons: 'Poumons', peau: 'Peau', pouls: 'Pouls' },
    grandeurs: {
      debit: 'Débit',
      resistances: 'Résistances',
      tension: 'Tension',
      jugulaires: 'Jugulaires',
      poumons: 'Poumons',
      peau: 'Peau',
      pouls: 'Pouls',
    },
    // Le nom entier, dans les questions et les corrections.
    longs: {
      debit: 'Débit du cœur',
      resistances: 'Résistances des artères',
      jugulaires: 'Veines jugulaires',
    },
    separees: ['jugulaires', 'poumons', 'peau', 'pouls'],
    signes: {
      debit: [
        ['bas', bas],
        ['normal', egal],
        ['haut', haut],
      ],
      // Le calibre des petites artères : large, moyen, serré.
      resistances: [
        ['basses', 'M8 3h32M8 17h32'],
        ['normales', 'M8 6h32M8 14h32'],
        ['hautes', 'M8 6h6q3 0 5 3h10q2-3 5-3h6M8 14h6q3 0 5-3h10q2 3 5 3h6'],
      ],
      tension: [
        ['basse', cadran, 'M24 17 14 11'],
        ['normale', cadran, 'M24 17V6'],
        ['haute', cadran, 'M24 17l10-6'],
      ],
      jugulaires: [
        ['plates', cou, 'M24 5v10'],
        ['normales', cou, 'M24 5v10M26 5v10'],
        ['pleines', cou, 'M21 4q-3 6 0 12h6q3-6 0-12z'],
      ],
      poumons: [
        null,
        ['clairs', poumon],
        ['crépitants', poumon, 'M14 14h.1M17 11h.1M18 15h.1M31 11h.1M34 14h.1M30 15h.1'],
      ],
      peau: [
        ['froide', main, 'M36 5v10M32 7.5l8 5M40 7.5l-8 5'],
        ['normale', main],
        ['chaude', main, 'M34 5q2 2.5 0 5t0 5M39 5q2 2.5 0 5t0 5'],
      ],
      pouls: [
        ['lent', 'M4 12h14l2-8 4 13 2-5h18'],
        ['normal', 'M4 12h6l2-8 4 13 2-5h12l2-8 4 13 2-5h6'],
        ['rapide', 'M3 12h2l2-8 3 13 2-5h2l2-8 3 13 2-5h2l2-8 3 13 2-5h2l2-8 3 13 2-5h3'],
      ],
    },
    situations: [
      // L’ordre des premières rencontres : dès la première partie, les quatre pannes se croisent.
      {
        id: 'hemorragie',
        nom: 'Rate rompue',
        coup: 'Chute de scooter : deux litres de sang dans le ventre.',
        donne: {},
        panne: { fuite: 'sang' },
        demandes: [
          ['debit', -1, 'La pompe va bien, mais il ne lui revient presque plus rien.'],
          ['resistances', 1, 'L’adrénaline du corps serre les tuyaux pour garder de la tension.'],
          ['peau', -1, 'Le sang est gardé pour le cœur et le cerveau : la peau paie.'],
        ],
        aussi: [
          ['tension', -1, 'Au-delà d’un tiers du sang perdu, serrer ne suffit plus.'],
          ['jugulaires', -1, 'Plus assez de sang pour remplir les veines du cou.'],
          ['pouls', 1, 'Moins de sang par battement, donc plus de battements.'],
        ],
        etat: {
          debit: -1,
          resistances: 1,
          tension: -1,
          jugulaires: -1,
          poumons: 0,
          peau: -1,
          pouls: 1,
        },
        retenir:
          'Le volume a lâché : peau froide, jugulaires plates. L’hémoglobine est encore normale au début.',
      },
      {
        id: 'septique',
        nom: 'Choc septique',
        coup: 'Pyélonéphrite, 39,8 °C, déjà rempli.',
        donne: {},
        panne: { toxine: 'germes' },
        demandes: [
          ['resistances', -1, 'L’infection ouvre tous les tuyaux en même temps.'],
          ['peau', 1, 'Tuyaux ouverts : le sang inonde la peau.', [0]],
          ['debit', 1, 'Une fois rempli, le cœur pompe à fond contre des tuyaux ouverts.', [0]],
        ],
        aussi: [
          [
            'tension',
            -1,
            'Beaucoup de débit, presque aucune résistance. La diastolique s’effondre.',
          ],
          ['pouls', 1, 'Rapide et bondissant.'],
        ],
        etat: { debit: 1, resistances: -1, tension: -1, poumons: 0, peau: 1, pouls: 1 },
        retenir: 'Mains chaudes et diastolique basse : les tuyaux ont lâché. Noradrénaline.',
      },
      {
        id: 'infarctus',
        nom: 'Infarctus antérieur étendu',
        coup: 'Le ventricule gauche ne se contracte presque plus.',
        donne: {},
        panne: { coeur: 'gauche' },
        demandes: [
          ['debit', -1, 'Le circuit est plein, mais la pompe ne pousse plus.'],
          [
            'poumons',
            1,
            'Le sang attend derrière le cœur gauche, et l’eau passe dans les alvéoles.',
          ],
          ['resistances', 1, 'Le corps serre les tuyaux : la pompe peine encore plus.'],
        ],
        aussi: [
          ['jugulaires', 1, 'Tout s’accumule en amont de la pompe.'],
          ['tension', -1, 'Trop peu de débit, même avec des tuyaux serrés.'],
          ['peau', -1, 'Froide et marbrée : la peau n’est plus servie.'],
        ],
        etat: {
          debit: -1,
          resistances: 1,
          tension: -1,
          jugulaires: 1,
          poumons: 1,
          peau: -1,
          pouls: 1,
        },
        retenir:
          'La pompe a lâché : froid devant, plein derrière. Remplir le noierait. Il faut rouvrir la coronaire.',
      },
      {
        id: 'embolie',
        nom: 'Embolie pulmonaire grave',
        coup: 'Dixième jour d’une prothèse de hanche, malaise et étouffement.',
        donne: {},
        panne: { obstacle: 'caillot' },
        demandes: [
          ['jugulaires', 1, 'Le cœur droit pousse contre un bouchon : tout reflue vers le cou.'],
          ['poumons', 0, 'Le bouchon est avant les alvéoles : pas d’eau dedans.'],
          ['debit', -1, 'Ce qui ne traverse pas les poumons n’arrive jamais au cœur gauche.'],
        ],
        aussi: [
          ['resistances', 1, 'Débit bas : les tuyaux se serrent.'],
          ['tension', -1, 'Le débit s’effondre.'],
          ['pouls', 1, 'Le cœur accélère pour compenser.'],
        ],
        etat: {
          debit: -1,
          resistances: 1,
          tension: -1,
          jugulaires: 1,
          poumons: 0,
          peau: -1,
          pouls: 1,
        },
        retenir:
          'Il étouffe avec des poumons clairs et des jugulaires pleines : un obstacle. Thrombolyse.',
      },
      {
        id: 'debutante',
        nom: 'Grossesse extra-utérine',
        coup: 'Vingt-six ans, pâle, un litre de sang dans le ventre.',
        donne: {},
        panne: { fuite: 'sang' },
        demandes: [
          ['tension', 0, 'Pouls rapide et tuyaux serrés la tiennent encore. Pas pour longtemps.'],
          ['pouls', 1, 'C’est la première défense, bien avant que la tension tombe.'],
          ['resistances', 1, 'Moins de débit, tuyaux plus serrés : le produit reste le même.'],
        ],
        aussi: [
          ['debit', -1, 'Il manque déjà un litre à pomper.'],
          ['peau', -1, 'Pâle et froide : elle parle avant la tension.'],
        ],
        etat: {
          debit: -1,
          resistances: 1,
          tension: 0,
          jugulaires: -1,
          poumons: 0,
          peau: -1,
          pouls: 1,
        },
        retenir: 'Une tension normale n’élimine pas un choc. La peau et le pouls bougent d’abord.',
      },
      {
        id: 'moelle',
        nom: 'Moelle coupée en C6',
        coup: 'Plongeon en eau peu profonde, quatre membres paralysés.',
        donne: {},
        panne: { nerf: 'coupe' },
        demandes: [
          ['resistances', -1, 'Plus aucun nerf ne serre les tuyaux : ils s’ouvrent.'],
          ['pouls', -1, 'L’accélérateur du cœur passait par la moelle. Le frein, lui, reste.'],
          ['peau', 1, 'Tuyaux ouverts : elle est chaude et sèche.', [0]],
        ],
        aussi: [['tension', -1, 'Ni tuyaux serrés, ni cœur qui accélère : rien ne compense.']],
        etat: { resistances: -1, tension: -1, poumons: 0, peau: 1, pouls: -1 },
        retenir: 'Tension basse, pouls lent, peau chaude : seule la moelle coupée fait les trois.',
      },
      {
        id: 'ventriculeDroit',
        nom: 'Infarctus du ventricule droit',
        coup: 'Infarctus inférieur, sus-décalage en V3R et V4R.',
        donne: {},
        panne: { coeur: 'droite' },
        demandes: [
          ['jugulaires', 1, 'Le sang attend devant le cœur droit : les veines du cou gonflent.'],
          ['poumons', 0, 'Le cœur droit n’envoie presque rien aux poumons : ils restent secs.'],
          ['debit', -1, 'Le cœur gauche va bien, mais il ne reçoit plus rien.'],
        ],
        aussi: [
          ['tension', -1, 'Pas de débit, pas de tension.'],
          ['peau', -1, 'Débit bas : la peau est sacrifiée.'],
        ],
        etat: { debit: -1, resistances: 1, tension: -1, jugulaires: 1, poumons: 0, peau: -1 },
        retenir:
          'Tension basse, jugulaires pleines, poumons clairs : ici on remplit. Ni trinitrine, ni diurétique.',
      },
      {
        id: 'anaphylaxie',
        nom: 'Piqûre de guêpe',
        coup: 'Dix minutes après : urticaire, puis malaise.',
        donne: {},
        panne: { toxine: 'histamine', fuite: 'plasma' },
        demandes: [
          ['resistances', -1, 'L’histamine ouvre les tuyaux d’un coup.'],
          [
            'jugulaires',
            -1,
            'Tuyaux ouverts et plasma qui fuit : il ne revient presque plus rien.',
          ],
          ['pouls', 1, 'Le cœur s’emballe pour compenser.'],
        ],
        aussi: [
          ['tension', -1, 'Elle s’effondre en quelques minutes.'],
          ['peau', 1, 'Rouge, chaude, couverte de plaques.', [0]],
        ],
        etat: { resistances: -1, tension: -1, jugulaires: -1, peau: 1, pouls: 1 },
        retenir:
          'Adrénaline dans la cuisse, 0,5 mg, puis on remplit. Elle serre les tuyaux et pousse le cœur.',
      },
      {
        id: 'gastro',
        nom: 'Diarrhée depuis trois jours',
        coup: 'Pli cutané, yeux creux, plus d’urine depuis hier.',
        donne: {},
        panne: { fuite: 'eau' },
        demandes: [
          ['jugulaires', -1, 'Le circuit est vide : rien ne gonfle les veines du cou.'],
          ['debit', -1, 'La pompe ne pompe que ce qui lui revient.'],
          ['tension', -1, 'Le débit tombe plus vite que les tuyaux ne se serrent.'],
        ],
        aussi: [
          ['peau', -1, 'Tuyaux serrés : le sang quitte la peau.'],
          ['pouls', 1, 'Le cœur accélère pour compenser.'],
        ],
        etat: {
          debit: -1,
          resistances: 1,
          tension: -1,
          jugulaires: -1,
          poumons: 0,
          peau: -1,
          pouls: 1,
        },
        retenir: 'Perdre de l’eau ou perdre du sang : même choc. On remplit d’abord.',
      },
      {
        id: 'tamponnade',
        nom: 'Tamponnade',
        coup: 'Du liquide sous pression autour du cœur.',
        donne: {},
        panne: { obstacle: 'poche' },
        demandes: [
          ['jugulaires', 1, 'Le cœur est comprimé : le sang attend à la porte, dans le cou.'],
          ['debit', -1, 'Une pompe qui ne peut pas s’ouvrir n’a rien à envoyer.'],
          ['pouls', 1, 'Petits battements, donc battements plus nombreux.'],
        ],
        aussi: [
          ['poumons', 0, 'C’est le cœur droit, plus mou, qui s’écrase d’abord : poumons secs.'],
          ['tension', -1, 'Basse et pincée, et le pouls faiblit à l’inspiration.'],
          ['peau', -1, 'Débit bas : tuyaux serrés, peau froide.'],
        ],
        etat: {
          debit: -1,
          resistances: 1,
          tension: -1,
          jugulaires: 1,
          poumons: 0,
          peau: -1,
          pouls: 1,
        },
        retenir:
          'Pouls paradoxal, bruits sourds, jugulaires pleines : on draine. Jamais de diurétique.',
      },
      {
        id: 'tachycardie',
        nom: 'Tachycardie ventriculaire',
        coup: 'Deux cents battements par minute, il devient confus.',
        donne: { pouls: 1 },
        panne: { coeur: 'fou' },
        demandes: [
          ['debit', -1, 'Trop vite : le ventricule n’a plus le temps de se remplir.'],
          ['tension', -1, 'Beaucoup de battements, mais presque vides.'],
          ['peau', -1, 'Débit bas : la peau est sacrifiée.'],
        ],
        aussi: [['resistances', 1, 'Les tuyaux se serrent pour compenser.']],
        etat: { debit: -1, resistances: 1, tension: -1, peau: -1, pouls: 1 },
        retenir: 'Le rythme est la cause, pas la réponse : choc électrique tout de suite.',
      },
      {
        id: 'medicaments',
        nom: 'Tension trop traitée',
        coup: '92/55, mais il parle, urine, et son lactate est normal.',
        donne: { tension: -1 },
        panne: { apport: ['Antihypertenseurs', 'tuyaux'] },
        demandes: [
          ['resistances', -1, 'Les médicaments ouvrent les tuyaux : c’est leur travail.'],
          ['debit', 0, 'La pompe et le volume vont bien.'],
          ['peau', 0, 'Ses organes reçoivent assez de sang. La peau aussi.', [1]],
        ],
        etat: { debit: 0, resistances: -1, tension: -1, jugulaires: 0, poumons: 0, peau: 0 },
        retenir:
          'Une tension basse n’est pas un choc tant que les organes sont servis : lactate sous 2 mmol/L.',
      },
      {
        id: 'pneumothorax',
        nom: 'Pneumothorax compressif',
        coup: 'Accident de moto, un côté qui ne respire plus et sonne creux.',
        donne: {},
        panne: { obstacle: 'air' },
        demandes: [
          [
            'jugulaires',
            1,
            'L’air écrase les grosses veines : le sang ne rentre plus dans le thorax.',
          ],
          ['debit', -1, 'Presque rien ne revient au cœur.'],
          ['tension', -1, 'Sans débit, elle s’effondre en quelques minutes.'],
        ],
        aussi: [['pouls', 1, 'Le cœur accélère pour compenser.']],
        etat: { debit: -1, resistances: 1, tension: -1, jugulaires: 1, peau: -1, pouls: 1 },
        retenir:
          'Un côté muet et des jugulaires pleines : aiguille tout de suite, radiographie après.',
      },
      {
        id: 'nourrisson',
        nom: 'Nourrisson fébrile et marbré',
        coup: 'Le doigt pressé met cinq secondes à se recolorer.',
        donne: {},
        panne: { toxine: 'germes' },
        demandes: [
          ['tension', 0, 'Chez l’enfant, elle ne tombe qu’à la toute fin.'],
          ['resistances', 1, 'Ses tuyaux se serrent très fort : c’est ce qui tient la tension.'],
          ['pouls', 1, 'Un petit cœur compense d’abord en accélérant.'],
        ],
        aussi: [['peau', -1, 'Marbrée et lente à se recolorer : le choc est déjà là.']],
        etat: { resistances: 1, tension: 0, peau: -1, pouls: 1 },
        retenir:
          'Recoloration de plus de 3 secondes : c’est déjà un choc, même avec une bonne tension.',
      },
      {
        id: 'bloc',
        nom: 'Bloc complet à 28 par minute',
        coup: 'Les oreillettes et les ventricules battent chacun pour soi.',
        donne: { pouls: -1 },
        panne: { coeur: 'bloc' },
        demandes: [
          ['debit', -1, 'Débit = volume d’un battement × fréquence. Il manque des battements.'],
          ['resistances', 1, 'Les nerfs marchent : les tuyaux se serrent.'],
          ['peau', -1, 'Tuyaux serrés, peau froide. C’est ce qui l’oppose à la moelle coupée.'],
        ],
        aussi: [['tension', -1, 'Le débit est trop bas pour être compensé.']],
        etat: { debit: -1, resistances: 1, tension: -1, peau: -1, pouls: -1 },
        retenir: 'Pouls lent et peau froide : le rythme est la cause. Il faut l’accélérer.',
      },
      {
        id: 'oap',
        nom: 'Poussée de tension',
        coup: '215/115, il étouffe, assis au bord du lit.',
        donne: { tension: 1 },
        panne: { coeur: 'contre' },
        demandes: [
          ['resistances', 1, 'Ce sont elles qui montent : le cœur pousse contre un mur.'],
          ['poumons', 1, 'Le cœur n’arrive plus à se vider : l’eau passe dans les alvéoles.'],
          ['pouls', 1, 'Le manque d’air et l’adrénaline l’accélèrent.'],
        ],
        etat: { resistances: 1, tension: 1, poumons: 1, pouls: 1 },
        retenir:
          'Ce n’est pas un choc : les tuyaux sont trop serrés. Les dérivés nitrés les ouvrent.',
      },
      {
        id: 'brulure',
        nom: 'Brûlure sur la moitié du corps',
        coup: 'Six heures après l’incendie, il gonfle de partout.',
        donne: {},
        panne: { fuite: 'plasma' },
        demandes: [
          [
            'debit',
            -1,
            'Au-delà de 20 % de peau brûlée, le plasma fuit partout : il manque au retour vers le cœur.',
          ],
          ['jugulaires', -1, 'Il est gonflé d’eau, mais ses vaisseaux sont vides.'],
          ['resistances', 1, 'Comme dans toute perte de volume, les tuyaux se serrent.'],
        ],
        aussi: [['pouls', 1, 'Le cœur accélère pour compenser.']],
        etat: { debit: -1, resistances: 1, tension: -1, jugulaires: -1, poumons: 0, pouls: 1 },
        retenir:
          'Des œdèmes et un circuit vide : 4 mL/kg par % brûlé le premier jour, dont la moitié en 8 h.',
      },
      {
        id: 'betabloquant',
        nom: 'Bêtabloquant avalé en masse',
        coup: 'Deux plaquettes, il y a trois heures.',
        donne: {},
        panne: { coeur: 'poison' },
        demandes: [
          ['pouls', -1, 'L’accélérateur du cœur est bloqué.'],
          ['debit', -1, 'Moins de battements, et des battements plus faibles.'],
          ['peau', -1, 'Le débit baisse, mais les tuyaux peuvent encore se serrer.'],
        ],
        aussi: [['tension', -1, 'La pompe ne suit plus.']],
        etat: { debit: -1, resistances: 1, tension: -1, peau: -1, pouls: -1 },
        retenir:
          'Une pompe lente et faible. Le glucagon la relance sans passer par le récepteur bloqué.',
      },
      {
        id: 'toxique',
        nom: 'Choc toxique',
        coup: 'Fièvre et peau écarlate pendant les règles.',
        donne: {},
        panne: { toxine: 'germes' },
        demandes: [
          [
            'resistances',
            -1,
            'La toxine réveille toutes les défenses à la fois : les tuyaux s’ouvrent.',
          ],
          ['tension', -1, 'Tuyaux grands ouverts : la tension tombe.'],
          ['peau', 1, 'Rouge et chaude, le sang est parti dans la peau.', [0]],
        ],
        aussi: [['pouls', 1, 'Le cœur accélère pour remplir ces tuyaux.']],
        etat: { resistances: -1, tension: -1, peau: 1, pouls: 1 },
        retenir: 'Retirer le tampon. La clindamycine arrête la fabrication de la toxine.',
      },
      {
        id: 'vagal',
        nom: 'Malaise à la prise de sang',
        coup: 'Une minute plus tard, il va mieux tout seul.',
        donne: {},
        panne: { nerf: 'vague' },
        demandes: [
          ['pouls', -1, 'Le nerf vague freine le cœur.'],
          ['resistances', -1, 'Au même moment, les tuyaux se relâchent.'],
          ['tension', -1, 'Les deux facteurs baissent ensemble : elle chute d’un coup.'],
        ],
        etat: { resistances: -1, tension: -1, poumons: 0, pouls: -1 },
        retenir: 'Réflexe, bref, sans danger : on l’allonge, jambes levées.',
      },
      {
        id: 'pilier',
        nom: 'Rupture d’un pilier',
        coup: 'Troisième jour d’un infarctus, souffle nouveau.',
        donne: {},
        panne: { coeur: 'valve' },
        demandes: [
          ['poumons', 1, 'La valve mitrale lâche : le sang repart en arrière, vers les poumons.'],
          ['debit', -1, 'Une grande part de chaque battement part dans le mauvais sens.'],
          ['peau', -1, 'Débit bas : tuyaux serrés, peau froide.'],
        ],
        aussi: [
          ['tension', -1, 'Le débit utile s’effondre.'],
          ['pouls', 1, 'Le cœur accélère pour compenser.'],
        ],
        etat: { debit: -1, resistances: 1, tension: -1, poumons: 1, peau: -1, pouls: 1 },
        retenir: 'Choc et souffle nouveau après un infarctus : échographie, puis chirurgie.',
      },
      {
        id: 'debout',
        nom: 'Debout, après une gastro',
        coup: 'Bien couché, il voit noir dès qu’il se lève.',
        donne: {},
        panne: { fuite: 'eau', posture: 'debout' },
        demandes: [
          ['tension', -1, 'Le sang descend dans les jambes, et il en manque déjà.'],
          ['pouls', 1, 'Ses nerfs marchent : le cœur accélère aussitôt.'],
          ['resistances', 1, 'Les artères se serrent aussi, mais le volume manque.'],
        ],
        aussi: [['debit', -1, 'Moins de sang revient au cœur quand on se lève.']],
        etat: { debit: -1, resistances: 1, tension: -1, jugulaires: -1, poumons: 0, pouls: 1 },
        retenir:
          'La tension chute debout et le pouls accélère : il manque du volume. Couché, tout s’arrange.',
      },
    ],
    // Deux pannes ensemble, ou une panne et le traitement qui la corrige ou l’aggrave.
    duos: [
      {
        id: 'septiqueVide',
        pour: ['septique', 'toxique', 'gastro'],
        nom: 'Choc septique, non rempli',
        coup: 'Péritonite. Aucune perfusion pour l’instant.',
        donne: {},
        panne: { toxine: 'germes', fuite: 'plasma' },
        demandes: [
          ['resistances', -1, 'L’infection ouvre les tuyaux.'],
          [
            'jugulaires',
            -1,
            'Le plasma fuit et le ventre en retient : le circuit manque de volume.',
          ],
          ['tension', -1, 'Tuyaux ouverts et pompe mal remplie : deux raisons de baisser.'],
        ],
        etat: { resistances: -1, jugulaires: -1, tension: -1 },
        retenir:
          'Tuyaux et volume à la fois : 30 mL/kg d’abord, noradrénaline si la moyenne reste sous 65.',
      },
      {
        id: 'septiqueNoradrenaline',
        pour: ['septique', 'toxique'],
        nom: 'Choc septique sous noradrénaline',
        coup: 'Bien rempli, la dose est réglée.',
        donne: {},
        panne: { toxine: 'germes', apport: ['Noradrénaline', 'tuyaux'] },
        demandes: [
          ['resistances', 0, 'La noradrénaline resserre les tuyaux.', [1]],
          ['tension', 0, 'Même débit, résistances revenues : la tension remonte.', [1]],
        ],
        etat: { resistances: 0, tension: 0 },
        retenir: 'Les tuyaux ont lâché, on resserre les tuyaux. Objectif : 65 de moyenne.',
      },
      {
        id: 'septiqueCoeur',
        pour: ['septique', 'infarctus'],
        nom: 'Choc septique, cœur sidéré',
        coup: 'Rempli, sous noradrénaline. À l’échographie, il se contracte mal.',
        donne: {},
        panne: { toxine: 'germes', coeur: 'gauche' },
        demandes: [
          ['debit', -1, 'L’infection endort aussi le muscle du cœur.'],
          ['peau', -1, 'Le débit ne suit plus : les mains chaudes deviennent froides.'],
          ['pouls', 1, 'Il accélère, mais chaque battement est faible.'],
        ],
        etat: { debit: -1, peau: -1, pouls: 1 },
        retenir:
          'Un choc chaud qui refroidit : la pompe lâche à son tour. On ajoute la dobutamine.',
      },
      {
        id: 'infarctusRempli',
        pour: ['infarctus', 'pilier'],
        nom: 'Infarctus étendu, rempli',
        coup: 'Deux litres de sérum, comme pour une hémorragie.',
        donne: {},
        panne: { coeur: 'gauche', apport: ['Sérum salé', 'veine'] },
        demandes: [
          ['poumons', 1, 'La pompe ne fait pas suivre : tout le volume en plus finit là.'],
          ['jugulaires', 1, 'Encore plus pleines qu’avant.'],
          ['debit', -1, 'Elle recevait déjà trop : lui en donner plus ne change rien.'],
        ],
        etat: { poumons: 1, jugulaires: 1, debit: -1 },
        retenir: 'Crépitants et jugulaires pleines : pas de remplissage massif.',
      },
      {
        id: 'infarctusDobutamine',
        pour: ['infarctus', 'pilier'],
        nom: 'Infarctus étendu sous dobutamine',
        coup: 'En attendant l’angioplastie.',
        donne: {},
        panne: { coeur: 'gauche', apport: ['Dobutamine', 'coeur'] },
        demandes: [
          ['debit', 0, 'Elle fait pousser plus fort le muscle qui reste.', [1]],
          ['peau', 0, 'Le débit revient : les mains se réchauffent.', [1]],
          ['pouls', 1, 'Elle appuie aussi sur l’accélérateur.'],
        ],
        etat: { debit: 0, peau: 0, pouls: 1 },
        retenir:
          'La pompe a lâché, on aide la pompe. Mais seule la coronaire rouverte sauve le muscle.',
      },
      {
        id: 'droitRempli',
        pour: ['ventriculeDroit'],
        nom: 'Cœur droit, rempli',
        coup: 'Infarctus du ventricule droit, 500 mL de sérum salé.',
        donne: {},
        panne: { coeur: 'droite', apport: ['Sérum salé', 'veine'] },
        demandes: [
          ['tension', 0, 'Le cœur gauche reçoit de nouveau du sang : elle remonte.', [1]],
          ['poumons', 0, 'Le cœur gauche marche : il évacue tout ce qui arrive.'],
          [
            'jugulaires',
            1,
            'Elles restent pleines : c’est leur pression qui fait avancer le sang.',
          ],
        ],
        etat: { tension: 0, poumons: 0, jugulaires: 1 },
        retenir:
          'Le cœur droit n’est plus qu’un tuyau : le sang le traverse si l’on pousse derrière.',
      },
      {
        id: 'droitTrinitrine',
        pour: ['ventriculeDroit', 'medicaments'],
        nom: 'Cœur droit et trinitrine',
        coup: 'Infarctus du ventricule droit, un spray pour la douleur.',
        donne: {},
        panne: { coeur: 'droite', apport: ['Trinitrine', 'veine'] },
        demandes: [
          ['debit', -1, 'Elle ouvre les veines : il revient encore moins de sang.'],
          ['tension', -1, 'Elle s’effondre en quelques minutes.'],
          ['poumons', 0, 'Presque rien ne les traverse : ils restent secs.'],
        ],
        etat: { debit: -1, tension: -1, poumons: 0 },
        retenir: 'Infarctus inférieur : V3R et V4R avant toute trinitrine.',
      },
      {
        id: 'tamponnadeDiuretique',
        pour: ['tamponnade'],
        nom: 'Tamponnade et furosémide',
        coup: 'Les jugulaires pleines ont fait croire à un trop-plein.',
        donne: {},
        panne: { obstacle: 'poche', apport: ['Furosémide', 'veine'] },
        demandes: [
          ['debit', -1, 'Seule la pression des veines remplissait encore ce cœur comprimé.'],
          ['tension', -1, 'Moins de volume, moins de débit : elle s’effondre.'],
          ['peau', -1, 'Encore plus froide.'],
        ],
        etat: { debit: -1, tension: -1, peau: -1 },
        retenir:
          'Jugulaires pleines ne veut pas dire trop d’eau. En attendant le drain, on remplit.',
      },
      {
        id: 'obstacleLeve',
        pour: ['tamponnade'],
        nom: 'Tamponnade, drainée',
        coup: 'Quelques dizaines de millilitres ont suffi.',
        donne: {},
        panne: {},
        demandes: [
          ['debit', 0, 'Le cœur peut de nouveau s’ouvrir et se remplir.'],
          ['jugulaires', 0, 'Le sang n’attend plus à la porte.'],
          ['tension', 0, 'Le débit revient, la tension aussi.'],
        ],
        etat: { debit: 0, jugulaires: 0, tension: 0 },
        retenir: 'La pompe allait bien. Lever l’obstacle suffit, et l’effet est immédiat.',
      },
      {
        id: 'ventile',
        pour: ['pneumothorax', 'tamponnade'],
        nom: 'Pneumothorax, intubé',
        coup: 'Il était compressif. L’air n’a pas été vidé.',
        donne: {},
        panne: { obstacle: 'air', apport: ['Ventilation', 'poumon'] },
        demandes: [
          ['jugulaires', 1, 'La machine pousse encore de l’air dans la poche.'],
          ['debit', -1, 'La pression du thorax monte : plus rien ne revient au cœur.'],
          ['tension', -1, 'L’arrêt cardiaque est proche.'],
        ],
        etat: { jugulaires: 1, debit: -1, tension: -1 },
        retenir: 'Vider l’air ou le liquide avant d’intuber : la ventilation aggrave l’obstacle.',
      },
      {
        id: 'embolieRemplie',
        pour: ['embolie', 'ventriculeDroit'],
        nom: 'Embolie grave, remplie',
        coup: 'La tension était basse : deux litres de sérum.',
        donne: {},
        panne: { obstacle: 'caillot', apport: ['Sérum salé', 'veine'] },
        demandes: [
          ['jugulaires', 1, 'Le bouchon est toujours là : le volume s’entasse devant.'],
          ['debit', -1, 'Le ventricule droit, trop gonflé, écrase le gauche.'],
          ['poumons', 0, 'Rien ne traverse : pas d’eau dans les alvéoles.'],
        ],
        etat: { jugulaires: 1, debit: -1, poumons: 0 },
        retenir: 'Devant un caillot, 500 mL au plus. C’est le bouchon qu’il faut dissoudre.',
      },
      {
        id: 'embolieThrombolyse',
        pour: ['embolie'],
        nom: 'Embolie grave, thrombolysée',
        coup: 'Deux heures après l’altéplase.',
        donne: {},
        panne: { apport: ['Altéplase', 'poumon'] },
        demandes: [
          ['jugulaires', 0, 'Le passage est rouvert : plus rien ne reflue.'],
          ['debit', 0, 'Le sang traverse de nouveau les poumons.'],
          ['tension', 0, 'Le débit revient, la tension aussi.'],
        ],
        etat: { jugulaires: 0, debit: 0, tension: 0 },
        retenir: 'Embolie et choc : haut risque, on thrombolyse sans attendre.',
      },
      {
        id: 'propranolol',
        pour: ['hemorragie', 'debutante', 'betabloquant'],
        nom: 'Hémorragie et propranolol',
        coup: 'Cirrhose, un litre et demi de sang vomi.',
        donne: {},
        panne: { fuite: 'sang', apport: ['Propranolol', 'coeur'] },
        demandes: [
          ['pouls', 0, 'L’accélérateur est bloqué : le cœur ne peut pas répondre.', [-1]],
          ['jugulaires', -1, 'Le circuit est bien vide.'],
          ['peau', -1, 'Les tuyaux, eux, se serrent : la peau dit la vérité.'],
        ],
        etat: { pouls: 0, jugulaires: -1, peau: -1 },
        retenir: 'Un pouls à 70 ne rassure pas sous bêtabloquant. Regarde les genoux.',
      },
      {
        id: 'amineSansVolume',
        pour: ['hemorragie', 'gastro', 'brulure'],
        nom: 'Hémorragie, jamais remplie',
        coup: 'Aucune perfusion, seulement la noradrénaline.',
        donne: {},
        panne: { fuite: 'sang', apport: ['Noradrénaline', 'tuyaux'] },
        demandes: [
          ['resistances', 1, 'Ils étaient déjà serrés : elle les serre encore.'],
          ['debit', -1, 'On ne pompe pas ce qui n’est plus là.'],
          ['peau', -1, 'Plus froide encore : les organes manquent toujours de sang.'],
        ],
        etat: { resistances: 1, debit: -1, peau: -1 },
        retenir:
          'Une hémorragie : arrêter la fuite et remplir. La noradrénaline vient en plus, après.',
      },
      {
        id: 'transfuse',
        pour: ['hemorragie', 'debutante', 'brulure'],
        nom: 'Rate retirée, sang transfusé',
        coup: 'Au réveil, trois heures plus tard.',
        donne: {},
        panne: { apport: ['Culots, plasma', 'veine'] },
        demandes: [
          ['debit', 0, 'La pompe a de nouveau de quoi pomper.'],
          ['resistances', 0, 'Plus besoin de serrer les tuyaux.'],
          ['peau', 0, 'Le sang revient dans la peau.'],
        ],
        etat: { debit: 0, resistances: 0, peau: 0 },
        retenir: 'Le volume avait lâché : une fois rendu, tout se relâche.',
      },
      {
        id: 'guepeAdrenaline',
        pour: ['anaphylaxie'],
        nom: 'Guêpe, adrénaline faite',
        coup: 'Cinq minutes après la piqûre dans la cuisse.',
        donne: {},
        panne: { apport: ['Adrénaline', 'tuyaux'] },
        demandes: [
          ['resistances', 0, 'Elle resserre les tuyaux que l’histamine avait ouverts.', [1]],
          ['tension', 0, 'Tuyaux resserrés, cœur poussé : elle remonte.', [1]],
          ['pouls', 1, 'Elle accélère aussi le cœur.'],
        ],
        etat: { resistances: 0, tension: 0, pouls: 1 },
        retenir: 'Pas de mieux en 5 à 10 minutes : on refait la même dose.',
      },
      {
        id: 'guepeBetabloquant',
        pour: ['anaphylaxie', 'betabloquant'],
        nom: 'Guêpe et bêtabloquant',
        coup: 'Deux doses d’adrénaline, et toujours pas de tension.',
        donne: { tension: -1 },
        panne: { toxine: 'histamine', fuite: 'plasma', apport: ['Bêtabloquant', 'coeur'] },
        demandes: [
          ['pouls', 0, 'Le récepteur de l’adrénaline est occupé : le cœur n’accélère pas.', [-1]],
          ['jugulaires', -1, 'Le plasma fuit toujours.'],
        ],
        etat: { pouls: 0, tension: -1, jugulaires: -1 },
        retenir:
          'Adrénaline sans effet sous bêtabloquant : glucagon, qui passe par une autre porte.',
      },
      {
        id: 'verapamil',
        pour: ['betabloquant', 'bloc', 'medicaments'],
        nom: 'Vérapamil avalé en masse',
        coup: 'Une boîte entière, il y a quatre heures.',
        donne: {},
        panne: { coeur: 'poison', apport: ['Vérapamil', 'tuyaux'] },
        demandes: [
          ['pouls', -1, 'Le calcium manque au nœud : le cœur ralentit.'],
          ['resistances', -1, 'Il manque aussi aux artères : elles s’ouvrent.'],
          ['debit', -1, 'Et au muscle du cœur : il pousse moins fort.'],
        ],
        etat: { pouls: -1, resistances: -1, debit: -1 },
        retenir: 'Pompe, rythme et tuyaux à la fois. Catécholamines et insuline à forte dose.',
      },
      {
        id: 'moelleRate',
        pour: ['moelle', 'hemorragie'],
        nom: 'Moelle coupée, rate rompue',
        coup: 'Accident de moto, paralysie des quatre membres.',
        donne: {},
        panne: { nerf: 'coupe', fuite: 'sang' },
        demandes: [
          ['pouls', -1, 'Même en saignant, le cœur ne reçoit plus l’ordre d’accélérer.'],
          ['resistances', -1, 'Et les tuyaux ne reçoivent plus l’ordre de se serrer.'],
          ['jugulaires', -1, 'Le circuit se vide pour de bon.'],
        ],
        etat: { pouls: -1, resistances: -1, jugulaires: -1 },
        retenir: 'La moelle coupée cache l’hémorragie. On la cherche avant d’accuser la moelle.',
      },
      {
        id: 'moelleNoradrenaline',
        pour: ['moelle'],
        nom: 'Moelle et noradrénaline',
        coup: 'Moelle coupée, pas d’hémorragie. Rempli, sans succès.',
        donne: {},
        panne: { nerf: 'coupe', apport: ['Noradrénaline', 'tuyaux'] },
        demandes: [
          ['resistances', 0, 'Elle remplace l’ordre que les nerfs n’envoient plus.', [1]],
          ['tension', 0, 'Les tuyaux se resserrent : elle remonte.', [1]],
        ],
        etat: { resistances: 0, tension: 0 },
        retenir: 'Des tuyaux sans nerfs répondent toujours à la noradrénaline.',
      },
      {
        id: 'surrenale',
        pour: ['gastro', 'septique'],
        nom: 'Surrénales à l’arrêt',
        coup: 'Peau brune, vomissements, sodium bas et potassium haut.',
        donne: {},
        panne: { fuite: 'eau', apport: ['Cortisol absent', 'tuyaux'] },
        demandes: [
          ['jugulaires', -1, 'Sans aldostérone, le sel et l’eau partent dans les urines.'],
          ['resistances', -1, 'Sans cortisol, les tuyaux n’entendent plus l’adrénaline.'],
          ['pouls', 1, 'Le cœur accélère, seul contre tous.'],
        ],
        etat: { jugulaires: -1, resistances: -1, pouls: 1 },
        retenir:
          'Volume et tuyaux : sérum salé et hydrocortisone tout de suite, avant les résultats.',
      },
      {
        id: 'oapNitre',
        pour: ['oap'],
        nom: 'Poussée de tension, traitée',
        coup: 'Vingt minutes de dérivés nitrés, et de l’air sous pression.',
        donne: {},
        panne: { apport: ['Dérivés nitrés', 'tuyaux'] },
        demandes: [
          ['resistances', 0, 'Les tuyaux se rouvrent : le mur devant le cœur disparaît.', [-1]],
          ['tension', 0, 'Moins de résistances, moins de tension.', [-1]],
          ['poumons', 0, 'Le cœur se vide de nouveau : l’eau quitte les alvéoles.'],
        ],
        etat: { resistances: 0, tension: 0, poumons: 0 },
        retenir: 'Une pompe qui bute contre des tuyaux serrés : ouvrir les tuyaux suffit souvent.',
      },
      {
        id: 'debutNeuropathie',
        pour: ['debout', 'moelle'],
        nom: 'Debout, nerfs abîmés',
        coup: 'Diabète ancien. Voile noir à chaque lever, sans rien perdre.',
        donne: {},
        panne: { nerf: 'coupe', posture: 'debout' },
        demandes: [
          ['tension', -1, 'Le sang descend dans les jambes, et rien ne se serre.'],
          ['pouls', 0, 'Les nerfs du cœur sont malades : aucune accélération.', [-1]],
        ],
        etat: { tension: -1, pouls: 0 },
        retenir: 'La tension chute debout sans que le pouls bouge : les nerfs, pas le volume.',
      },
      {
        id: 'jambesLevees',
        pour: ['debout', 'vagal', 'medicaments'],
        nom: 'Malaise vagal, jambes levées',
        coup: 'Allongé par terre, il reprend ses couleurs.',
        donne: {},
        panne: { posture: 'jambes' },
        demandes: [
          ['debit', 0, 'Le sang des jambes revient au cœur : un remplissage sans aiguille.'],
          ['tension', 0, 'Le débit revient, la tension aussi.'],
          ['pouls', 0, 'Le réflexe s’éteint, le cœur repart.'],
        ],
        etat: { debit: 0, tension: 0, pouls: 0 },
        retenir: 'Lever les jambes rend 300 mL. Au lit, c’est le test qui dit si remplir servira.',
      },
      {
        id: 'choque',
        pour: ['tachycardie', 'bloc'],
        nom: 'Après le choc électrique',
        coup: 'Tachycardie ventriculaire : le rythme normal revient aussitôt.',
        donne: { pouls: 0 },
        panne: { apport: ['Choc électrique', 'coeur'] },
        demandes: [
          ['debit', 0, 'Le ventricule a de nouveau le temps de se remplir.'],
          ['tension', 0, 'Elle remonte dans la minute.'],
          ['peau', 0, 'Les tuyaux se relâchent, la peau se réchauffe.'],
        ],
        etat: { pouls: 0, debit: 0, tension: 0, peau: 0 },
        retenir: 'Quand le rythme est la cause, le corriger corrige tout.',
      },
      {
        id: 'nourrissonRempli',
        pour: ['nourrisson'],
        nom: 'Nourrisson déjà rempli',
        coup: 'Trois fois. Son foie grossit et il respire plus mal.',
        donne: {},
        panne: { toxine: 'germes', coeur: 'gauche', apport: ['Sérum salé', 'veine'] },
        demandes: [
          ['poumons', 1, 'Le cœur ne fait plus suivre : l’eau passe dans les alvéoles.'],
          ['debit', -1, 'Le volume est rendu, mais la pompe est sidérée.'],
          ['peau', -1, 'Toujours marbrée : remplir ne sert plus.'],
        ],
        etat: { poumons: 1, debit: -1, peau: -1 },
        retenir: 'Gros foie ou crépitants : on arrête de remplir et on passe à l’adrénaline.',
      },
    ],
    // Un cœur qui insiste : la basse bat deux fois, comme un pouls, sous une mélodie tendue.
    morceau: {
      id: 'cours-choc',
      key: 36,
      scale: [0, 2, 3, 5, 7, 8, 10],
      swing: 0,
      kick: 'x.x. .... x.x. ....',
      snare: '.... x... .... x..x',
      hat: '.x.x .xx. .x.x .xxx',
      bass: { synth: 'saw', pattern: '0.0. ..4. 0.0. 3.2.' },
      arp: 'bell',
      lead: 'piano',
      bright: 3000,
      chords: [
        [0, 5, 2, 4],
        [0, 3, 5, 4],
      ],
      melodies: [
        '0... 2.4. 5--. 4.2. 0... 4.5. 7--. ....',
        '7.5. 4... 5.4. 2--- ..0. 2.4. 2... 0---',
        '4--. 5.7. 9.7. 5--- 4.2. .... 2.1. 0---',
      ],
    },
  };
})();
