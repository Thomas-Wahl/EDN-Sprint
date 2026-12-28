'use strict';

// Cours « Le courant du cœur » : le courant naît dans l’oreillette, attend au nœud, descend par les
// branches. L’endroit où il naît, et celui où il s’arrête, se lisent sur P, PR et QRS.
//
// Valeurs : -1, 0, 1, avec les mots et les tracés de « signes ». Une grandeur absente de « etat »
// reste éteinte : elle varie selon le cas, ou ne veut rien dire (le PR sans onde P).
// « demandes » : ce qui est demandé un par un (palier 1). « aussi » : ce qui s’y ajoute quand tout est
// à régler d’un coup (palier 2). « duos » : deux causes ensemble (palier 4).
// « panne » : les réglages du cœur simulé (types et réglages de ../ecg/traces.js). « frein » : ce
// qu’il devient quand le nœud est freiné.
//
// Laissés de côté exprès, parce que ce sont d’autres idées : ST et l’infarctus, l’axe, le QT long.
//
// Sources :
// - BAV 1, Mobitz 1 et 2 (siège, PR), échappement selon le siège, atropine, bloc alternant, durée du
//   QRS, maladie de l’oreillette : La Revue du praticien, Troubles de la conduction intracardiaque ;
//   Manuel MSD, Bloc auriculoventriculaire.
// - Effet des manœuvres vagales sur la tachycardie jonctionnelle, la fibrillation, le flutter et la
//   tachycardie ventriculaire, début et fin brusques ou progressifs : Vidal, Palpitations, conduite à
//   tenir ; pour le nœud sinusal (il ralentit peu à peu, puis repart) : recommandations de la Société
//   européenne de cardiologie sur les tachycardies supraventriculaires, 2019.
// - Flutter à 300 par minute conduit en 2/1, dissociation, capture, fusion, règle des QRS larges, onde
//   delta : La Revue du praticien, Électrocardiogramme, indications et interprétations.
// - Réentrée dans le nœud ou par un faisceau, QRS fins sauf bloc de branche, adénosine : Manuel MSD,
//   Tachycardie supraventriculaire par réentrée. Freinateurs du nœud interdits dans la fibrillation
//   pré-excitée : Manuel MSD, Fibrillation auriculaire et syndrome de Wolff-Parkinson-White.
// - Extrasystole ventriculaire, pause, réassurance sur cœur sain : Manuel MSD, Extrasystoles
//   ventriculaires. Ordre des signes de l’hyperkaliémie, calcium : Manuel MSD, Hyperkaliémie.
const cours = {
  titre: 'Le courant du cœur',
  matiere: 'cardio',
  accroche:
    'Pousse le courant, détourne-le, coupe-lui la route, et regarde le tracé. Puis réponds à cinq questions du jeu. Si tu hésites, la bonne réponse s’allume.',
  idee: 'Une seule idée : l’endroit où le courant naît, et celui où il s’arrête, se lisent sur P, PR et QRS.',
  rappel: 'Où naît le courant ? Où s’arrête-t-il ?',
  gauche: 3,
  // Sur téléphone, « Frein du nœud » demande le plus de largeur.
  colonnesBas: '0.74fr 1.1fr 1.18fr',
  ecart: '9px',
  // Douze situations : huit par partie, les moins sues d’abord.
  parPartie: 8,
  // La couleur de chaque étage, dans le cœur et sur le tracé.
  puces: { p: '#8fd0ff', pr: '#cfa6ff', qrs: '#ffb45c' },
  carnet: { p: 'P', pr: 'PR', qrs: 'QRS' },
  grandeurs: {
    frequence: 'Fréquence',
    rr: 'RR',
    p: 'Ondes P',
    pr: 'PR',
    qrs: 'QRS',
    frein: 'Frein du nœud',
  },
  // Pour -1, 0 et 1 : le mot, et un bout de tracé (48 × 20).
  signes: {
    frequence: [
      ['lente', 'M1 14h9l2-11 2 14 1-3h19l2-11 2 14 1-3h8'],
      ['normale', 'M1 14h5l2-11 2 14 1-3h9l2-11 2 14 1-3h9l2-11 2 14 1-3h8'],
      [
        'rapide',
        'M1 14h2l2-11 2 14 1-3h3l2-11 2 14 1-3h3l2-11 2 14 1-3h3l2-11 2 14 1-3h3l2-11 2 14 1-3h5',
      ],
    ],
    rr: [
      ['une pause', 'M1 14h3l2-11 2 14 1-3h5l2-11 2 14 1-3h20l2-11 2 14 1-3h3'],
      ['réguliers', 'M1 14h3l2-11 2 14 1-3h7l2-11 2 14 1-3h7l2-11 2 14 1-3h7l2-11 2 14 1-3h1'],
      ['au hasard', 'M1 14h3l2-11 2 14 1-3h2l2-11 2 14 1-3h12l2-11 2 14 1-3h5l2-11 2 14 1-3h3'],
    ],
    p: [
      ['absentes', 'M1 14q2-3 4 0t4 0 4 0 4 0h3l3-12 3 16 1-4q2-3 4 0t4 0 4 0 4 0'],
      ['une par QRS', 'M1 14h7q4-8 8 0h6l3-12 3 16 1-4h18'],
      ['en trop', 'M1 14h2q4-8 8 0h4l3-12 3 16 1-4h3q4-8 8 0h4q4-8 8 0h3'],
    ],
    pr: [
      ['court', 'M1 14h11q4-8 8 0l5-6 2-6 3 16 1-4h16'],
      ['normal', 'M1 14h7q4-8 8 0h7l3-12 3 16 1-4h17'],
      ['long', 'M1 14h2q4-8 8 0h20l3-12 3 16 1-4h9'],
    ],
    qrs: [
      ['fins et larges', 'M1 14h6l2-12 3 16 1-4h10q4-1 6-8t4-4 5 12 4 4h5'],
      ['fins', 'M1 14h9l2-12 3 16 1-4h15l2-12 3 16 1-4h9'],
      ['larges', 'M1 14h3q4-1 5-8t4-4 4 12 4 4h7q4-1 5-8t4-4 3 12 3 4'],
    ],
    frein: [
      ['ralentit', 'M1 14h2l2-11 2 14 1-3h2l2-11 2 14 1-3h2l2-11 2 14 1-3h10l2-11 2 14 1-3h9'],
      ['sans effet', 'M1 14h3l2-11 2 14 1-3h4l2-11 2 14 1-3h4l2-11 2 14 1-3h4l2-11 2 14 1-3h4'],
      ['arrêt net', 'M1 14h2l2-11 2 14 1-3h2l2-11 2 14 1-3h2l2-11 2 14 1-3h21'],
    ],
  },
  situations: [
    {
      id: 'sinusale',
      nom: 'Tachycardie sinusale',
      coup: 'La fièvre accélère le nœud sinusal.',
      donne: { frequence: 1 },
      panne: {
        types: ['tachycardieSinusale'],
        frein: { types: ['sinusal'], reglages: { fc: 92 } },
      },
      demandes: [
        ['p', 0, 'Le courant part toujours du nœud sinusal : une onde P avant chaque QRS.'],
        ['pr', 0, 'Il attend au nœud comme d’habitude.'],
        ['qrs', 0, 'Il descend par les deux branches : les ventricules s’allument ensemble.'],
      ],
      aussi: [
        ['rr', 0, 'Le nœud sinusal bat la mesure.'],
        [
          'frein',
          -1,
          'Le frein vagal touche aussi le nœud sinusal : il ralentit un peu, puis repart.',
        ],
      ],
      etat: { frequence: 1, rr: 0, p: 0, pr: 0, qrs: 0, frein: -1 },
      retenir:
        'Début et fin progressifs. Chercher la cause : fièvre, anémie, embolie pulmonaire, hyperthyroïdie, caféine.',
    },
    {
      id: 'branche',
      nom: 'Bloc de branche gauche',
      coup: 'Une des deux routes est coupée.',
      donne: {},
      panne: { types: ['blocGauche'], reglages: { axe: 45 } },
      demandes: [
        ['qrs', 1, 'Le ventricule gauche s’allume en retard, de cellule en cellule.'],
        ['p', 0, 'Au-dessus, rien ne change.'],
        ['pr', 0, 'Le nœud n’est pas touché.'],
      ],
      aussi: [
        ['frequence', 0, 'Le nœud sinusal commande toujours.'],
        ['rr', 0, 'Chaque courant finit par arriver, à l’heure.'],
      ],
      etat: { frequence: 0, rr: 0, p: 0, pr: 0, qrs: 1 },
      retenir:
        'Bloc complet à partir de 120 ms. À gauche : R exclusif en V6. À droite : rSR’ en V1.',
    },
    {
      id: 'fa',
      nom: 'Fibrillation atriale',
      coup: 'Des centaines de courants se croisent dans les oreillettes.',
      donne: {},
      panne: { types: ['fibrillation'], frein: { types: ['fibrillation'], reglages: { fc: 62 } } },
      demandes: [
        ['p', -1, 'Rien ne s’allume d’un seul coup : pas d’onde P, la ligne tremble.'],
        ['rr', 1, 'Le nœud est bombardé et laisse passer au hasard.'],
        ['qrs', 0, 'Ce qui passe descend par les branches.'],
      ],
      aussi: [
        ['frequence', 1, 'Sans traitement, beaucoup de courants passent.'],
        ['frein', -1, 'Le nœud freiné en laisse passer moins. Les oreillettes tremblent toujours.'],
      ],
      etat: { frequence: 1, rr: 1, p: -1, qrs: 0, frein: -1 },
      retenir:
        'Pas d’onde P, RR irréguliers, QRS fins : c’est elle. La trémulation se voit le mieux en V1.',
    },
    {
      id: 'flutter',
      nom: 'Flutter atrial',
      coup: 'Le courant tourne dans l’oreillette droite, 300 fois par minute.',
      donne: {},
      panne: { types: ['flutter'], frein: { types: ['flutter'], reglages: { rapport: 5 } } },
      demandes: [
        ['p', 1, 'Une onde F par tour, en dents de scie : plus d’ondes que de QRS.'],
        ['frequence', 1, 'Le nœud laisse passer un tour sur deux : 150 par minute.'],
        ['rr', 0, 'Toujours un tour sur deux : c’est régulier.'],
      ],
      aussi: [
        ['qrs', 0, 'Ce qui passe descend par les branches.'],
        ['frein', -1, 'Moins de tours passent : les ondes F se voient enfin entre les QRS.'],
      ],
      etat: { frequence: 1, rr: 0, p: 1, qrs: 0, frein: -1 },
      retenir:
        'Tachycardie régulière à 150, QRS fins : penser au flutter 2/1, et freiner le nœud pour voir les ondes F.',
    },
    {
      id: 'bouveret',
      nom: 'Maladie de Bouveret',
      coup: 'Le courant tourne en rond dans le nœud.',
      donne: {},
      panne: { types: ['jonctionnelle'], frein: { types: ['sinusal'], reglages: { fc: 78 } } },
      demandes: [
        ['frequence', 1, 'La boucle est minuscule : environ 180 tours par minute.'],
        ['p', -1, 'Oreillettes et ventricules s’allument ensemble : P est cachée dans le QRS.'],
        ['frein', 1, 'Le nœud est dans la boucle : le freiner la coupe.'],
      ],
      aussi: [
        ['rr', 0, 'Chaque tour dure le même temps.'],
        ['qrs', 0, 'En sortant du nœud, il descend par les branches.'],
      ],
      etat: { frequence: 1, rr: 0, p: -1, qrs: 0, frein: 1 },
      retenir:
        'Début et fin brusques. Manœuvre vagale, puis adénosine ; vérapamil si asthme. Choc électrique si mal tolérée.',
    },
    {
      id: 'tv',
      nom: 'Tachycardie ventriculaire',
      coup: 'Le courant naît dans un ventricule, encore et encore.',
      donne: {},
      panne: {
        types: ['tachycardieVentriculaire'],
        frein: { types: ['tachycardieVentriculaire'] },
      },
      demandes: [
        ['qrs', 1, 'Hors des branches, il avance de cellule en cellule : c’est long.'],
        ['frein', 0, 'Le nœud n’y est pour rien.'],
        ['frequence', 1, 'Ce foyer va bien plus vite que le nœud sinusal.'],
      ],
      aussi: [['rr', 0, 'Un seul foyer, toujours le même chemin.']],
      etat: { frequence: 1, rr: 0, qrs: 1, frein: 0 },
      retenir:
        'Tachycardie régulière à QRS larges : TV jusqu’à preuve du contraire. Des ondes P sans lien avec les QRS la signent.',
    },
    {
      id: 'esv',
      nom: 'Extrasystole ventriculaire',
      coup: 'Un ventricule part en avance, une fois.',
      donne: {},
      panne: { types: ['extrasystoleVentriculaire'] },
      demandes: [
        ['qrs', -1, 'Fin quand le courant vient du nœud, large quand il naît dans un ventricule.'],
        ['rr', -1, 'L’onde P suivante trouve la route occupée : un battement saute.'],
        ['frequence', 0, 'Le nœud sinusal n’a pas changé de rythme.'],
      ],
      aussi: [['pr', 0, 'Les battements normaux passent par le nœud comme d’habitude.']],
      etat: { frequence: 0, rr: -1, pr: 0, qrs: -1 },
      retenir:
        'QRS large, en avance, sans onde P, puis une pause. Cœur sain et rien de plus à l’effort : rassurer.',
    },
    {
      id: 'complet',
      nom: 'Bloc complet sous le nœud',
      coup: 'Plus aucun courant ne descend.',
      donne: {},
      panne: { types: ['blocCompletBas'], frein: { types: ['blocCompletBas'] } },
      demandes: [
        ['p', 1, 'Les oreillettes battent à leur rythme, sans être suivies.'],
        [
          'frequence',
          -1,
          'Un foyer de secours prend le relais, très bas : moins de 40 par minute.',
        ],
        ['qrs', 1, 'Ce secours naît dans un ventricule, hors des branches.'],
      ],
      aussi: [
        ['rr', 0, 'Le secours est lent, mais régulier.'],
        ['frein', 0, 'La route est coupée sous le nœud : agir sur lui ne change rien.'],
      ],
      etat: { frequence: -1, rr: 0, p: 1, qrs: 1, frein: 0 },
      retenir:
        'BAV 3 : P et QRS sans lien. L’atropine n’agit que sur le nœud : ici, isoprénaline, puis stimulateur.',
    },
    {
      id: 'mobitz1',
      nom: 'Mobitz 1, dans le nœud',
      coup: 'À chaque passage, le nœud fatigue un peu plus.',
      donne: {},
      panne: {
        types: ['wenckebach'],
        frein: { types: ['wenckebach'], reglages: { rapport: 2, pr: 0.26 } },
      },
      demandes: [
        ['pr', 1, 'Le courant attend plus longtemps à chaque battement.'],
        ['p', 1, 'Puis il ne passe pas : une onde P sans QRS.'],
        ['rr', -1, 'Une onde P bloquée, et c’est la pause.'],
      ],
      aussi: [
        ['qrs', 0, 'Sous le nœud, les branches vont bien.'],
        ['frein', -1, 'Un nœud déjà fatigué bloque encore plus.'],
      ],
      etat: { rr: -1, p: 1, pr: 1, qrs: 0, frein: -1 },
      retenir:
        'Souvent bénin, la nuit ou chez le sportif : un nœud freiné par le nerf vague. L’atropine le fait repartir.',
    },
    {
      id: 'mobitz2',
      nom: 'Mobitz 2, sous le nœud',
      coup: 'De temps en temps, la route lâche d’un coup.',
      donne: {},
      panne: { types: ['mobitz2'], reglages: { branche: 'gauche', axe: 45, rapport: 3 } },
      demandes: [
        ['pr', 0, 'Le nœud va bien : le PR ne s’allonge pas avant la panne.'],
        ['p', 1, 'Une onde P n’est pas suivie, sans prévenir.'],
        ['qrs', 1, 'La panne est dans les branches, déjà malades.'],
      ],
      aussi: [['rr', -1, 'L’onde P bloquée laisse une pause.']],
      etat: { rr: -1, p: 1, pr: 0, qrs: 1 },
      retenir: 'Toujours grave : le bloc complet menace. Stimulateur, même sans symptôme.',
    },
    {
      id: 'wpw',
      nom: 'Wolff-Parkinson-White, hors crise',
      coup: 'Un faisceau contourne le nœud.',
      donne: {},
      panne: { types: ['wolffParkinsonWhite'] },
      demandes: [
        ['pr', -1, 'Aucune attente au nœud : moins de 120 ms.'],
        ['qrs', 1, 'Le ventricule s’allume en avance, hors des branches : c’est l’onde delta.'],
        ['p', 0, 'Le courant part toujours du nœud sinusal.'],
      ],
      aussi: [
        ['frequence', 0, 'Hors crise, le rythme est normal.'],
        ['rr', 0, 'Le nœud sinusal bat la mesure.'],
      ],
      etat: { frequence: 0, rr: 0, p: 0, pr: -1, qrs: 1 },
      retenir:
        'PR court, onde delta, QRS larges. Le danger : une fibrillation atriale qui passe par le faisceau. Traitement : ablation.',
    },
    {
      id: 'potassium',
      nom: 'Hyperkaliémie à 8 mmol/L',
      coup: 'Trop de potassium : le courant traîne partout.',
      donne: {},
      panne: { types: ['hyperkaliemie'] },
      demandes: [
        ['p', -1, 'Les oreillettes s’éteignent les premières.'],
        ['qrs', 1, 'Dans les ventricules, il avance au ralenti.'],
        ['frequence', -1, 'Le rythme s’effondre aussi.'],
      ],
      aussi: [['rr', 0, 'Lent, mais régulier.']],
      etat: { frequence: -1, rr: 0, p: -1, qrs: 1 },
      retenir:
        'Dans l’ordre : T pointues, PR long, P qui disparaît, QRS larges, arrêt. Gluconate de calcium tout de suite.',
    },
  ],
  duos: [
    {
      id: 'fa-complet',
      pour: ['fa', 'complet'],
      nom: 'Fibrillation atriale et bloc complet',
      coup: 'Des oreillettes, plus rien ne descend.',
      donne: {},
      panne: { types: ['blocCompletBas', 'fibrillation'], reglages: { noeud: 'coupe' } },
      demandes: [
        ['p', -1, 'Les oreillettes tremblent toujours.'],
        ['frequence', -1, 'Un foyer de secours commande seul.'],
        ['rr', 0, 'Les ventricules ne dépendent plus du hasard : c’est régulier.'],
        ['qrs', 1, 'Le secours naît dans un ventricule.'],
      ],
      etat: { frequence: -1, rr: 0, p: -1, qrs: 1 },
      retenir:
        'Une fibrillation lente et régulière : bloc complet. Chercher la digoxine ou une hyperkaliémie.',
    },
    {
      id: 'fa-wpw',
      pour: ['fa', 'wpw'],
      nom: 'Fibrillation atriale sur Wolff-Parkinson-White',
      coup: 'Le faisceau laisse tout passer.',
      donne: {},
      panne: { types: ['fibrillation', 'wolffParkinsonWhite'], reglages: { fc: 205 } },
      demandes: [
        ['frequence', 1, 'Le faisceau ne filtre pas : parfois plus de 200 par minute.'],
        ['rr', 1, 'Les courants arrivent toujours au hasard.'],
        ['p', -1, 'Les oreillettes tremblent.'],
        ['qrs', -1, 'Un peu par le nœud, un peu par le faisceau : la largeur change.'],
      ],
      etat: { frequence: 1, rr: 1, p: -1, qrs: -1 },
      retenir:
        'Ne jamais freiner le nœud (vérapamil, digoxine, adénosine) : tout passerait par le faisceau. Choc électrique.',
    },
    {
      id: 'sinusale-branche',
      pour: ['sinusale', 'branche'],
      nom: 'Fièvre et bloc de branche',
      coup: 'Le nœud sinusal accélère, une route est coupée.',
      donne: {},
      panne: { types: ['tachycardieSinusale', 'blocGauche'], reglages: { axe: 45 } },
      demandes: [
        ['frequence', 1, 'Le nœud sinusal accélère.'],
        ['p', 0, 'Une onde P commande chaque QRS.'],
        ['pr', 0, 'Le nœud n’est pas touché.'],
        ['qrs', 1, 'Le ventricule gauche s’allume en retard.'],
      ],
      etat: { frequence: 1, rr: 0, p: 0, pr: 0, qrs: 1 },
      retenir: 'Rapide et large comme une TV, mais une onde P commande chaque QRS.',
    },
    {
      id: 'bouveret-branche',
      pour: ['bouveret', 'branche', 'tv'],
      nom: 'Bouveret avec bloc de branche',
      coup: 'La boucle est dans le nœud, une route est coupée.',
      donne: {},
      panne: {
        types: ['jonctionnelle', 'blocGauche'],
        reglages: { axe: 45, qrs: 0.14 },
        frein: { types: ['blocGauche'], reglages: { axe: 45, fc: 78 } },
      },
      demandes: [
        ['frequence', 1, 'La boucle est minuscule.'],
        ['p', -1, 'P est cachée dans le QRS.'],
        ['qrs', 1, 'Il ne reste qu’une route pour descendre.'],
        ['frein', 1, 'La boucle passe par le nœud : elle s’arrête.'],
      ],
      etat: { frequence: 1, rr: 0, p: -1, qrs: 1, frein: 1 },
      retenir:
        'Une TV ne se serait pas arrêtée. Dans le doute, une tachycardie à QRS larges se traite comme une TV.',
    },
    {
      id: 'flutter-freine',
      pour: ['flutter'],
      nom: 'Flutter sous bêtabloquant',
      coup: 'Le nœud ne laisse plus passer qu’un tour sur quatre.',
      donne: {},
      panne: { types: ['flutter'], reglages: { rapport: 4 } },
      demandes: [
        ['p', 1, 'Dans l’oreillette, il tourne toujours à 300.'],
        ['frequence', 0, '300 divisé par 4 : 75 par minute.'],
        ['rr', 0, 'Toujours un tour sur quatre.'],
        ['qrs', 0, 'Ce qui passe descend par les branches.'],
      ],
      etat: { frequence: 0, rr: 0, p: 1, qrs: 0 },
      retenir:
        'Le médicament ralentit les ventricules, pas le circuit. Pour le couper : ablation de l’isthme cavo-tricuspide.',
    },
    {
      id: 'mobitz1-atropine',
      pour: ['mobitz1'],
      nom: 'Mobitz 1 après atropine',
      coup: 'Le frein vagal est levé.',
      donne: {},
      panne: { types: ['sinusal'], reglages: { fc: 88, pr: 0.17 } },
      demandes: [
        ['p', 0, 'Toutes les ondes P passent.'],
        ['pr', 0, 'Le nœud ne fatigue plus.'],
        ['rr', 0, 'Plus d’onde P bloquée, plus de pause.'],
        ['qrs', 0, 'Les branches n’ont jamais été malades.'],
      ],
      etat: { frequence: 0, rr: 0, p: 0, pr: 0, qrs: 0 },
      retenir:
        'L’atropine corrige un bloc dans le nœud, pas un bloc plus bas : elle aide à savoir où est la panne.',
    },
    {
      id: 'alternant',
      pour: ['branche', 'mobitz2'],
      nom: 'Bloc droit, puis bloc gauche',
      coup: 'Les deux routes sont malades, chacune son tour.',
      donne: {},
      panne: {
        types: ['blocGauche'],
        reglages: { axe: 45, branche: 'alternante' },
        derivation: 'V1',
      },
      demandes: [
        ['frequence', 0, 'Le nœud sinusal commande toujours.'],
        ['rr', 0, 'Chaque courant finit par arriver.'],
        ['p', 0, 'Pour l’instant, aucune n’est bloquée.'],
        ['qrs', 1, 'Toujours une route coupée, jamais la même.'],
      ],
      etat: { frequence: 0, rr: 0, p: 0, qrs: 1 },
      retenir: 'Bloc de branche alternant : à traiter comme un BAV 3, par un stimulateur.',
    },
    {
      id: 'potassium-calcium',
      pour: ['potassium'],
      nom: 'Hyperkaliémie, après le calcium',
      coup: 'Quelques minutes après l’injection.',
      donne: {},
      panne: { types: ['sinusal'], reglages: { fc: 68, pointue: 0.5 } },
      demandes: [
        ['frequence', 0, 'Le rythme repart.'],
        ['p', 0, 'Les oreillettes se rallument.'],
        ['qrs', 0, 'Le courant avance de nouveau vite.'],
      ],
      etat: { frequence: 0, rr: 0, p: 0, qrs: 0 },
      retenir:
        'L’ECG est corrigé, pas la kaliémie : le calcium protège le cœur moins d’une heure, le temps de la faire baisser.',
    },
    {
      id: 'fa-esv',
      pour: ['fa', 'esv'],
      nom: 'Fibrillation atriale et extrasystoles',
      coup: 'Un ventricule s’en mêle.',
      donne: {},
      panne: { types: ['fibrillation', 'extrasystoleVentriculaire'], reglages: { fc: 84, esv: 4 } },
      demandes: [
        ['p', -1, 'Les oreillettes tremblent.'],
        ['rr', 1, 'Le nœud laisse passer au hasard.'],
        ['qrs', -1, 'Fins par les branches, larges quand le ventricule part seul.'],
      ],
      etat: { rr: 1, p: -1, qrs: -1 },
      retenir:
        'Un QRS large isolé dans une fibrillation, après un cycle long puis court : penser aussi au phénomène d’Ashman.',
    },
    {
      id: 'tv-capture',
      pour: ['tv'],
      nom: 'Tachycardie ventriculaire avec capture',
      coup: 'Une onde P trouve la route libre.',
      donne: {},
      panne: { types: ['tachycardieVentriculaire'], reglages: { capture: 1, fc: 88 } },
      demandes: [
        ['frequence', 1, 'Le foyer du ventricule va toujours aussi vite.'],
        ['qrs', -1, 'Larges, sauf celui qui est descendu par les branches.'],
      ],
      etat: { frequence: 1, qrs: -1 },
      retenir:
        'Capture (un QRS fin) et fusion (un QRS entre les deux) prouvent que c’est bien une TV.',
    },
    {
      id: 'wpw-crise',
      pour: ['wpw', 'bouveret'],
      nom: 'Crise sur Wolff-Parkinson-White',
      coup: 'Il descend par le nœud et remonte par le faisceau.',
      donne: {},
      panne: {
        types: ['orthodromique'],
        frein: { types: ['wolffParkinsonWhite'], reglages: { fc: 80 } },
      },
      demandes: [
        ['frequence', 1, 'Il tourne en rond, environ 190 fois par minute.'],
        ['rr', 0, 'Chaque tour dure le même temps.'],
        ['qrs', 0, 'Il descend par les branches : l’onde delta a disparu.'],
        ['frein', 1, 'Le nœud est dans la boucle : le freiner l’arrête.'],
      ],
      etat: { frequence: 1, rr: 0, qrs: 0, frein: 1 },
      retenir:
        'En crise, QRS fins ; hors crise, onde delta. Entre les deux, le courant a changé de sens dans le faisceau.',
    },
    {
      id: 'complet-haut',
      pour: ['complet', 'mobitz1'],
      nom: 'Bloc complet dans le nœud',
      coup: 'Le secours part juste au-dessous.',
      donne: {},
      panne: { types: ['blocCompletHaut'] },
      demandes: [
        ['p', 1, 'Les oreillettes battent sans être suivies.'],
        ['frequence', -1, 'Parti de plus haut, il est moins lent : 40 à 50 par minute.'],
        ['rr', 0, 'Le secours est régulier.'],
        ['qrs', 0, 'Il prend les branches.'],
      ],
      etat: { frequence: -1, rr: 0, p: 1, qrs: 0 },
      retenir: 'Fréquent dans l’infarctus inférieur, souvent passager. Ici, l’atropine peut aider.',
    },
    {
      id: 'oreillette',
      pour: ['sinusale', 'fa'],
      nom: 'Maladie de l’oreillette',
      coup: 'Une fibrillation s’arrête, le nœud sinusal tarde à repartir.',
      donne: {},
      panne: { types: ['pauseSinusale'] },
      demandes: [
        ['rr', -1, 'Pendant plusieurs secondes, rien ne part.'],
        [
          'p',
          0,
          'Dans la pause, l’onde P manque aussi : elle n’est pas bloquée, elle ne naît pas.',
        ],
        ['pr', 0, 'Quand le courant part, il passe.'],
        ['qrs', 0, 'Et il descend par les branches.'],
      ],
      etat: { rr: -1, p: 0, pr: 0, qrs: 0 },
      retenir:
        'Accès de fibrillation rapide et pauses en alternance. Le stimulateur permet ensuite de ralentir la fibrillation.',
    },
  ],
  // Deux coups de grosse caisse rapprochés, comme un cœur ; un lead carré, comme un moniteur.
  morceau: {
    id: 'cours-courant',
    key: 40,
    scale: [0, 2, 3, 5, 7, 8, 10],
    swing: 0,
    kick: 'x.x. .... x.x. ....',
    snare: '.... ..x. .... x...',
    hat: '...x ..x. ...x ..xx',
    bass: { synth: 'reese', pattern: '0.0. ---- 5.5. --3.' },
    arp: 'triangle',
    lead: 'square',
    bright: 3000,
    chords: [
      [0, 5, 2, 6],
      [0, 3, 5, 4],
    ],
    melodies: [
      '0.7. ..4. 2--- .... 0.7. ..9. 8--- ....',
      '4--- 2.4. ..6. 7--- 4--- 2.1. ..0. ----',
      '..7. 7... 9.7. 6--- ..4. 4... 6.4. 2---',
    ],
  },
};
