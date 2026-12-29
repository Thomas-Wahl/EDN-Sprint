'use strict';

// Cours « Le caillot » : un vaisseau percé se bouche en deux temps. Les plaquettes font un bouchon,
// tout de suite ; les facteurs tissent un filet qui le solidifie. Sans bouchon, la peau et les
// muqueuses saignent aussitôt ; sans filet, le bouchon cède plus tard, en profondeur. Et quand rien
// ne freine, le caillot se forme dans un vaisseau intact.
//
// Les mots de chaque jauge sont dans « signes », le repos dans « repos » (null : éteinte au repos) ;
// « separees » : jauges dont le mot suit un deux-points, au lieu de s’accorder avec le nom.
// « effondrées » : moins de 20 G/L, le seuil du saignement spontané ; « basses » : de 20 à 150 G/L.
// Deux jauges en disent plus que le chiffre : le TP avec le facteur V, qui vient du foie mais se
// passe de vitamine K ; le TCA après mélange avec un plasma normal, corrigé si un facteur manque.
// Une grandeur absente de « etat » reste éteinte : elle varie selon le cas.
// « panne » : ce qui change dans le vaisseau dessiné (caillot.js, dans le dossier des cours).
//
// Laissés de côté exprès : les doses et les antidotes des anticoagulants (mini-jeux « Caillot »),
// les seuils de transfusion, et le cancer ou la grossesse comme causes de phlébite.
//
// Sources :
// - Deux types de saignement, TCA isolé, test de mélange, Willebrand, vitamine K contre foie (facteur V,
//   fibrinogène, facteur VIII), CIVD : La Revue du praticien, Syndrome hémorragique d’origine
//   hématologique ; Manuel MSD, Revue générale des troubles de la coagulation ; CIVD.
// - Seuils, purpura vasculaire ou thrombopénique, fausse thrombopénie, myélogramme, vascularite à IgA,
//   purpura fulminans : La Revue du praticien, Purpuras chez l’adulte et l’enfant.
// - Thrombopénie induite par l’héparine : propositions GIHP-GFHT, 2019 (rarement sous 20 G/L, jamais
//   d’AVK seul, pas avant 150 G/L de plaquettes).
// - PTT : HAS, protocole national, synthèse 2022 (moins de 30 G/L, schizocytes, échanges plasmatiques) ;
//   Manuel MSD (coagulation normale, caillots de plaquettes sans filet).
// - Anticorps contre le facteur VIII chez l’hémophile, après un accouchement ou après 65 ans,
//   antiphospholipides : Manuel MSD, Anticoagulants circulants.
// - Cirrhose : un TP bas ne protège pas des caillots, protéine C et antithrombine basses :
//   Hemostasis, bleeding and thrombosis in liver disease, 2018 (PMC6136435).
// - HELLP : TP et TCA normaux tant qu’il n’y a pas de CIVD, qui le complique une fois sur cinq :
//   CNGOF, Tsatsaris et Audibert, 1999. En fin de grossesse, Willebrand haut : Manuel MSD, Maladie de
//   von Willebrand ; fibrinogène de 3,5 à 6 g/L : Haemostatic monitoring during postpartum haemorrhage,
//   Br J Anaesth, 2012 (PMC3498756).
const cours = (() => {
  // Petits dessins des jauges, dans un cadre de 48 × 20.
  const rond = (x, y, r) => `M${x - r} ${y}a${r} ${r} 0 1 0 ${2 * r} 0a${r} ${r} 0 1 0 ${-2 * r} 0`,
    ronds = (r, ...points) => points.map(([x, y]) => rond(x, y, r)).join(''),
    brins = (...hauteurs) => hauteurs.map((y) => `M4 ${y}q10-4 20 0t20 0`).join(''),
    croix = (x) => `M${x - 5} 5l10 10M${x + 5} 5l-10 10`,
    duree = (y, x) => `M4 ${y - 3}v6M4 ${y}h${x - 4}M${x} ${y - 3}v6`,
    percee = 'M2 15h14M32 15h14';
  return {
    titre: 'Le caillot',
    matiere: 'hemato',
    accroche:
      'Perce un vaisseau, retire les plaquettes, ferme les entrées de la coagulation. Puis trouve la panne et réponds à cinq questions du jeu. Si tu hésites, la bonne réponse s’allume.',
    idee: 'Une seule idée : les plaquettes font le bouchon, les facteurs tissent le filet qui le tient. Cherche ce qui manque, ou ce qui ne s’arrête plus.',
    rappel: 'Le bouchon, le filet, ou un caillot de trop ?',
    gauche: 3,
    colonnes: '1.12fr 1fr 1.05fr',
    colonnesBas: '1.02fr 1.01fr 0.97fr',
    ecart: '8px',
    parPartie: 8,
    puces: { plaquettes: '#fff3cf', fibrinogene: '#ffd166', clinique: '#ff6f6f' },
    carnet: { tp: 'TP', tca: 'TCA' },
    grandeurs: {
      plaquettes: 'Plaquettes',
      occlusion: 'Occlusion',
      fibrinogene: 'Fibrinogène',
      tp: 'TP',
      tca: 'TCA',
      clinique: 'Signes',
    },
    // Le nom entier, dans les questions et les corrections.
    longs: { occlusion: 'Temps d’occlusion plaquettaire', clinique: 'Signes cliniques' },
    separees: ['clinique'],
    repos: { plaquettes: 1, occlusion: -1, tp: -1, tca: -1, clinique: null },
    signes: {
      plaquettes: [
        ['effondrées', ronds(1.6, [24, 10])],
        ['basses', ronds(1.6, [10, 13], [24, 6], [38, 12])],
        [
          'normales',
          ronds(
            1.6,
            [5, 5],
            [12, 14],
            [16, 6],
            [22, 11],
            [27, 4],
            [30, 15],
            [35, 9],
            [41, 4],
            [43, 14],
          ),
        ],
      ],
      occlusion: [
        ['normal', percee + ronds(2.2, [19.5, 15], [24, 15], [28.5, 15], [22, 10.5], [26.5, 10.5])],
        ['long', `${percee}M24 4v13M20.5 13.5l3.5 4 3.5-4`],
        null,
      ],
      fibrinogene: [
        ['bas', 'M4 10q5-2 10-1'],
        ['normal', brins(5, 10, 15)],
        ['haut', brins(2, 6, 10, 14, 18)],
      ],
      // À gauche le facteur VII, à droite le facteur V.
      tp: [
        ['normal', ronds(6, [14, 10], [34, 10])],
        ['bas, V normal', croix(14) + rond(34, 10, 6)],
        ['bas, V bas', croix(14) + croix(34)],
      ],
      // En haut le patient, en bas après mélange avec un plasma normal.
      tca: [
        ['normal', duree(10, 18)],
        ['long, corrigé', duree(5, 44) + duree(15, 18)],
        ['non corrigé', duree(5, 44) + duree(15, 44)],
      ],
      clinique: [
        [
          'muqueuses',
          `M2 17h44${ronds(1.4, [8, 11], [15, 5], [20, 12], [28, 7], [33, 13], [41, 9])}`,
        ],
        ['hématomes', `M2 7h13M2 13h13M33 7h13M33 13h13${rond(24, 10, 9)}`],
        ['thrombose', 'M2 3h44M2 17h44M17 3v14M31 3v14M17 3l14 14M31 3l-14 14'],
      ],
    },

    situations: [
      {
        id: 'pti',
        nom: 'Purpura immunologique (PTI)',
        coup: 'Des anticorps détruisent les plaquettes.',
        donne: {},
        panne: { plaquettes: 0.08, anticorps: 'plaquettes' },
        demandes: [
          ['plaquettes', -1, 'Elles sont détruites plus vite que la moelle n’en fabrique.'],
          ['occlusion', 0, 'Plus assez de plaquettes pour faire le bouchon.'],
          ['clinique', -1, 'Sans bouchon, ça suinte tout de suite : pétéchies, gencives, nez.'],
        ],
        aussi: [
          ['tp', -1, 'Tous les facteurs sont là.'],
          ['tca', -1, 'Le laboratoire retire les plaquettes avant de le mesurer.'],
        ],
        etat: { plaquettes: -1, occlusion: 0, fibrinogene: 0, tp: -1, tca: -1, clinique: -1 },
        retenir:
          'Myélogramme si une autre lignée est touchée ou après 60 ans. Bulles dans la bouche : urgence.',
      },
      {
        id: 'hemophilie',
        nom: 'Hémophilie A',
        coup: 'Le facteur VIII manque depuis la naissance.',
        donne: {},
        panne: { manque: ['VIII'] },
        demandes: [
          ['tca', 0, 'Le VIII est sur l’entrée du TCA. Le plasma normal en apporte.'],
          ['tp', -1, 'L’entrée du TP n’utilise pas le VIII.'],
          ['clinique', 0, 'Le bouchon se fait, mais le filet est lâche : il cède en profondeur.'],
        ],
        aussi: [
          ['plaquettes', 1, 'Personne ne les détruit.'],
          ['occlusion', -1, 'Le bouchon, lui, se forme à temps.'],
        ],
        etat: { plaquettes: 1, occlusion: -1, fibrinogene: 0, tp: -1, tca: 0, clinique: 0 },
        retenir:
          'Hémarthroses chez un garçon. Mêmes jauges si le IX manque : c’est l’hémophilie B.',
      },
      {
        id: 'willebrand',
        nom: 'Maladie de Willebrand',
        coup: 'La colle des plaquettes manque. Elle protège aussi le VIII.',
        donne: {},
        panne: { colle: 0.15, manque: ['VIII'], willebrand: 0 },
        demandes: [
          ['occlusion', 0, 'Les plaquettes ne collent plus au bord de la brèche.'],
          ['tca', 0, 'Sans sa protection, le VIII disparaît : l’entrée du TCA ralentit.'],
          ['clinique', -1, 'C’est surtout le bouchon qui manque : nez, gencives, règles.'],
        ],
        aussi: [
          ['plaquettes', 1, 'Elles sont assez nombreuses, mais elles glissent.'],
          ['tp', -1, 'Le VIII ne sert pas à l’entrée du TP.'],
        ],
        etat: { plaquettes: 1, occlusion: 0, fibrinogene: 0, tp: -1, tca: 0, clinique: -1 },
        retenir:
          'La plus fréquente des maladies hémorragiques héréditaires. TCA parfois normal : doser le Willebrand.',
      },
      {
        id: 'vitaminek',
        nom: 'Manque de vitamine K',
        coup: 'Un calcul bloque la bile : la vitamine K ne s’absorbe plus.',
        donne: {},
        panne: { manque: ['II', 'VII', 'IX', 'X'] },
        demandes: [
          ['tp', 0, 'Il faut de la vitamine K pour II, VII, IX et X. Pas pour le V.'],
          ['tca', 0, 'IX, X et II servent aussi à cette entrée. Le plasma normal en apporte.'],
          ['clinique', 0, 'Le bouchon se fait, le filet non : hématomes, sans pétéchies.'],
        ],
        aussi: [
          ['plaquettes', 1, 'Elles se passent de vitamine K.'],
          ['fibrinogene', 0, 'Le foie le fabrique toujours.'],
        ],
        etat: { plaquettes: 1, fibrinogene: 0, tp: 0, tca: 0, clinique: 0 },
        retenir:
          'Même effet avec un AVK. Le VII disparaît le premier : le TP baisse avant que le TCA s’allonge.',
      },
      {
        id: 'foie',
        nom: 'Insuffisance hépatique',
        coup: 'Le foie cirrhotique ne fabrique presque plus de facteurs.',
        donne: {},
        panne: {
          manque: ['XI', 'IX', 'VII', 'X', 'V', 'II'],
          fibrinogene: 0.35,
          plaquettes: 0.45,
        },
        demandes: [
          ['tp', 1, 'Le V vient aussi du foie : il baisse avec les autres.'],
          ['tca', 0, 'Des facteurs manquent aux deux entrées. Le plasma normal en apporte.'],
          ['plaquettes', 0, 'La grosse rate en retient une partie.'],
        ],
        aussi: [['fibrinogene', -1, 'Lui aussi est fabriqué par le foie.']],
        etat: { plaquettes: 0, fibrinogene: -1, tp: 1, tca: 0 },
        retenir:
          'La vitamine K n’y change rien. Mêmes jauges dans une CIVD, mais avec des D‑dimères très hauts.',
      },
      {
        id: 'civd',
        nom: 'CIVD',
        coup: 'Une infection grave lance des caillots partout à la fois.',
        donne: {},
        panne: {
          manque: ['VIII', 'V', 'II', 'X'],
          fibrinogene: 0.15,
          plaquettes: 0.35,
          micro: 'filets',
          debris: 1,
        },
        demandes: [
          ['plaquettes', 0, 'Elles sont prises dans tous ces petits caillots.'],
          ['fibrinogene', -1, 'Tissé partout en filets, il s’épuise.'],
          ['tp', 1, 'Les facteurs sont consommés, le V compris.'],
        ],
        aussi: [['tca', 0, 'Les facteurs manquent aux deux entrées. Le plasma normal en apporte.']],
        etat: { plaquettes: 0, fibrinogene: -1, tp: 1, tca: 0 },
        retenir:
          'Des caillots, puis des saignements partout. D‑dimères très hauts. Traiter d’abord la cause.',
      },
      {
        id: 'lupique',
        nom: 'Anticoagulant lupique',
        coup: 'Un anticorps se colle aux phospholipides.',
        donne: {},
        panne: { breche: 0, caillot: 0.92, anticorps: 'paroi', debris: 0.5 },
        demandes: [
          ['tca', 1, 'Il bloque le test dans le tube, et aussi le plasma normal qu’on ajoute.'],
          ['clinique', 1, 'Dans le corps, c’est l’inverse : il fait des caillots.'],
          ['tp', -1, 'Ce test contient trop de phospholipides pour être gêné.'],
        ],
        aussi: [['fibrinogene', 0, 'Un seul caillot ne l’épuise pas.']],
        etat: { fibrinogene: 0, tp: -1, tca: 1, clinique: 1 },
        retenir:
          'TCA long, et pourtant des phlébites et des fausses couches. À confirmer 12 semaines plus tard.',
      },
      {
        id: 'tih',
        nom: 'Thrombopénie de l’héparine',
        coup: 'TIH, jour 8 : des anticorps activent les plaquettes.',
        donne: {},
        panne: { breche: 0, plaquettes: 0.35, caillot: 0.9, blanc: true, anticorps: 'plaquettes' },
        demandes: [
          ['plaquettes', 0, 'Elles partent dans les caillots. Rarement sous 20 G/L.'],
          ['clinique', 1, 'Elles ne sont pas détruites, elles travaillent trop.'],
          ['tp', -1, 'Les facteurs ne sont pas en cause.'],
        ],
        aussi: [['fibrinogene', 0, 'Les anticorps ne visent que les plaquettes.']],
        etat: { plaquettes: 0, fibrinogene: 0, tp: -1, clinique: 1 },
        retenir:
          'De J5 à J10. Arrêter toute héparine, ne pas transfuser de plaquettes : danaparoïde ou argatroban.',
      },
      {
        id: 'edta',
        nom: 'Fausse thrombopénie',
        coup: 'Aucun bleu, mais des amas dans le tube.',
        donne: {},
        panne: { tube: true },
        demandes: [
          ['plaquettes', 0, 'L’EDTA du tube les colle entre elles : la machine en rate beaucoup.'],
          ['occlusion', -1, 'Dans le sang du patient, elles sont toutes là.'],
          ['tp', -1, 'Rien d’autre n’est touché.'],
        ],
        aussi: [['tca', -1, 'Les facteurs vont bien.']],
        etat: { plaquettes: 0, occlusion: -1, fibrinogene: 0, tp: -1, tca: -1 },
        retenir:
          'Frottis, et nouveau comptage sur tube citraté. Ne rien traiter, et le noter dans le dossier.',
      },
      {
        id: 'aspirine',
        nom: 'Aspirine chaque jour',
        coup: 'Les plaquettes ne s’appellent plus entre elles.',
        donne: {},
        panne: { colle: 0.3, muettes: true },
        demandes: [
          ['plaquettes', 1, 'L’aspirine ne les détruit pas, elle les fait taire.'],
          ['occlusion', 0, 'Le bouchon met plus longtemps à se former.'],
          ['clinique', -1, 'C’est le bouchon qui manque : bleus faciles, nez, gencives.'],
        ],
        aussi: [
          ['tp', -1, 'Les facteurs ne sont pas touchés.'],
          ['tca', -1, 'Les facteurs ne sont pas touchés.'],
        ],
        etat: { plaquettes: 1, occlusion: 0, fibrinogene: 0, tp: -1, tca: -1, clinique: -1 },
        retenir:
          'Muqueuses qui saignent, plaquettes normales : thrombopathie. L’insuffisance rénale en donne aussi.',
      },
      {
        id: 'ptt',
        nom: 'Purpura thrombotique (PTT)',
        coup: 'Les plaquettes s’agglutinent dans les petits vaisseaux.',
        donne: {},
        panne: { breche: 0, plaquettes: 0.1, micro: 'plaquettes' },
        demandes: [
          ['plaquettes', -1, 'Presque toutes sont prises dans les petits caillots.'],
          ['fibrinogene', 0, 'Ces caillots sont faits de plaquettes, sans filet.'],
          ['tp', -1, 'Les facteurs ne sont pas consommés : ce n’est pas une CIVD.'],
        ],
        aussi: [['tca', -1, 'Pour la même raison, il reste normal.']],
        etat: { plaquettes: -1, fibrinogene: 0, tp: -1, tca: -1 },
        retenir:
          'Schizocytes, confusion, fièvre : échanges plasmatiques. Des plaquettes nourriraient les caillots.',
      },
      {
        id: 'phlebite',
        nom: 'Phlébite après une opération',
        coup: 'Le sang stagne dans la jambe.',
        donne: {},
        panne: { breche: 0, caillot: 0.95, vitesse: 0.35, debris: 0.8 },
        demandes: [
          [
            'clinique',
            1,
            'Sans courant, les facteurs activés restent sur place : le filet s’étend.',
          ],
          ['tp', -1, 'Il cherche un manque, pas un excès.'],
          ['tca', -1, 'Lui aussi : ici, rien ne manque.'],
        ],
        aussi: [['plaquettes', 1, 'Un caillot dans une jambe ne les épuise pas.']],
        etat: { plaquettes: 1, tp: -1, tca: -1, clinique: 1 },
        retenir:
          'D‑dimères : les débris du filet. Bas, ils l’écartent si la probabilité n’est pas forte ; hauts, ils ne prouvent rien.',
      },
      {
        id: 'vascularite',
        nom: 'Vascularite à IgA',
        coup: 'Purpura en relief : c’est la paroi qui est malade.',
        donne: {},
        panne: { breche: 0, paroi: 1 },
        demandes: [
          ['plaquettes', 1, 'Personne ne les détruit : le trou est dans la paroi.'],
          ['occlusion', -1, 'Elles collent bien.'],
          ['tp', -1, 'Les facteurs aussi sont tous là.'],
        ],
        aussi: [['tca', -1, 'Les facteurs aussi sont tous là.']],
        etat: { plaquettes: 1, occlusion: -1, tp: -1, tca: -1 },
        retenir:
          'Purpura palpable, plaquettes normales : vasculaire. Bandelette urinaire pendant 6 mois.',
      },
    ],

    // Deux causes ensemble. « pour » : les situations que le duo fait progresser.
    duos: [
      {
        id: 'hemophilie-anticorps',
        pour: ['hemophilie'],
        nom: 'Hémophilie A très perfusée',
        coup: 'Un anticorps s’est formé contre le VIII perfusé.',
        donne: {},
        panne: { manque: ['VIII'], anticorps: 'VIII' },
        demandes: [
          ['tca', 1, 'L’anticorps bloque aussi le VIII du plasma normal.'],
          ['tp', -1, 'L’entrée du TP n’utilise pas le VIII.'],
          ['clinique', 0, 'Toujours pas de VIII : le filet reste lâche.'],
          ['occlusion', -1, 'Le bouchon se forme à temps.'],
        ],
        etat: { occlusion: -1, tp: -1, tca: 1, clinique: 0 },
        retenir:
          'Le même anticorps peut naître sans hémophilie, chez le sujet âgé ou après un accouchement.',
      },
      {
        id: 'lupus-thrombopenie',
        pour: ['lupique', 'pti'],
        nom: 'Lupus, 90 G/L de plaquettes',
        coup: 'Un anticorps vise les plaquettes, un autre les phospholipides.',
        donne: { plaquettes: 0 },
        panne: { breche: 0, plaquettes: 0.45, caillot: 0.92, anticorps: 'paroi', debris: 0.5 },
        demandes: [
          ['tca', 1, 'Le second anticorps bloque aussi le plasma normal qu’on ajoute.'],
          ['tp', -1, 'Ce test contient trop de phospholipides pour être gêné.'],
          ['clinique', 1, '90 G/L ne font pas saigner. Le danger, ici, c’est la thrombose.'],
        ],
        etat: { plaquettes: 0, tp: -1, tca: 1, clinique: 1 },
        retenir:
          'Peu de plaquettes et un TCA long ne protègent pas : cela reste un AVK au long cours.',
      },
      {
        id: 'avk-aspirine',
        pour: ['vitaminek', 'aspirine'],
        nom: 'AVK et aspirine ensemble',
        coup: 'Deux médicaments, deux étapes gênées.',
        donne: {},
        panne: { manque: ['II', 'VII', 'IX', 'X'], colle: 0.3, muettes: true },
        demandes: [
          ['plaquettes', 1, 'Leur nombre ne change pas.'],
          ['occlusion', 0, 'L’aspirine gêne le bouchon.'],
          ['tp', 0, 'L’AVK vide II, VII, IX et X, mais pas le V.'],
          ['tca', 0, 'IX, X et II manquent aussi à cette entrée.'],
        ],
        etat: { plaquettes: 1, occlusion: 0, tp: 0, tca: 0 },
        retenir: 'Ni bouchon, ni filet : toujours se demander si l’aspirine est encore utile.',
      },
      {
        id: 'tih-avk',
        pour: ['tih', 'vitaminek'],
        nom: 'TIH traitée par AVK seul',
        coup: 'L’AVK vide aussi la protéine C, un frein des caillots.',
        donne: {},
        panne: {
          breche: 0,
          plaquettes: 0.35,
          caillot: 1,
          blanc: true,
          anticorps: 'plaquettes',
          manque: ['II', 'VII', 'IX', 'X'],
        },
        demandes: [
          ['plaquettes', 0, 'L’AVK n’arrête pas les anticorps.'],
          ['tp', 0, 'Le VII a disparu, pas le V.'],
          ['clinique', 1, 'Le frein disparaît avant le II et le X : les caillots s’étendent.'],
        ],
        etat: { plaquettes: 0, tp: 0, clinique: 1 },
        retenir: 'Risque de gangrène. Jamais d’AVK seul, et pas avant 150 G/L de plaquettes.',
      },
      {
        id: 'hellp-civd',
        pour: ['ptt', 'civd'],
        nom: 'HELLP compliqué d’une CIVD',
        coup: 'Caillots de plaquettes dans le foie, puis filets partout.',
        donne: {},
        panne: {
          manque: ['VIII', 'V', 'II', 'X'],
          fibrinogene: 0.15,
          plaquettes: 0.3,
          micro: 'filets',
          debris: 1,
        },
        demandes: [
          ['fibrinogene', -1, 'Le HELLP seul n’y touche pas : c’est la CIVD qui le consomme.'],
          ['tp', 1, 'Même chose : un TP bas annonce la CIVD.'],
          ['tca', 0, 'Les facteurs manquent, le plasma normal en apporte.'],
        ],
        etat: { fibrinogene: -1, tp: 1, tca: 0 },
        retenir: 'Une fois sur cinq. Le traitement, c’est l’accouchement.',
      },
      {
        id: 'civd-grossesse',
        pour: ['civd'],
        nom: 'Placenta décollé, 8e mois',
        coup: 'CIVD. Son fibrinogène était à 5 g/L, comme attendu.',
        donne: {},
        panne: {
          manque: ['VIII', 'V', 'II', 'X'],
          fibrinogene: 0.6,
          plaquettes: 0.4,
          micro: 'filets',
          debris: 1,
        },
        demandes: [
          ['fibrinogene', 0, 'À 2,5 g/L, il paraît normal : la moitié est déjà partie.'],
          ['plaquettes', 0, 'Elles sont prises dans les caillots.'],
          ['tp', 1, 'Les facteurs sont consommés, le V compris.'],
        ],
        aussi: [['tca', 0, 'Les facteurs manquent, le plasma normal en apporte.']],
        etat: { plaquettes: 0, fibrinogene: 0, tp: 1, tca: 0 },
        retenir: 'Un chiffre normal peut être une chute : comparer au précédent, et redoser vite.',
      },
      {
        id: 'edta-aspirine',
        pour: ['edta', 'aspirine'],
        nom: 'Aspirine, amas au frottis',
        coup: 'Il a des bleus, et ses plaquettes font des amas dans le tube.',
        donne: {},
        panne: { tube: true, colle: 0.3, muettes: true },
        demandes: [
          ['plaquettes', 0, 'L’EDTA les colle entre elles : le chiffre est faux.'],
          ['occlusion', 0, 'L’aspirine, elle, gêne vraiment le bouchon.'],
          ['tp', -1, 'Aucun facteur ne manque.'],
          ['clinique', -1, 'C’est le bouchon qui manque.'],
        ],
        etat: { plaquettes: 0, occlusion: 0, tp: -1, clinique: -1 },
        retenir: 'Sur tube citraté, le chiffre est normal : les bleus ont une autre cause.',
      },
      {
        id: 'edta-hemophilie',
        pour: ['edta', 'hemophilie'],
        nom: 'Hémophilie, amas au frottis',
        coup: 'Le laboratoire annonce 60 G/L de plaquettes.',
        donne: { plaquettes: 0 },
        panne: { tube: true, manque: ['VIII'] },
        demandes: [
          ['occlusion', -1, 'Les plaquettes sont là : seul le chiffre est faux.'],
          ['tca', 0, 'Le VIII manque, le plasma normal en apporte.'],
          ['clinique', 0, 'Un manque de plaquettes ferait des pétéchies, pas une hémarthrose.'],
        ],
        etat: { plaquettes: 0, occlusion: -1, tca: 0, clinique: 0 },
        retenir: 'Le type de saignement dit où chercher, avant même le bilan.',
      },
      {
        id: 'leiden',
        pour: ['phlebite'],
        nom: 'Phlébite à 25 ans, sans cause',
        coup: 'Son facteur V, muté, résiste à la protéine C.',
        donne: {},
        panne: { breche: 0, caillot: 0.95, debris: 0.8 },
        demandes: [
          ['clinique', 1, 'Le frein ne prend plus : le filet continue de se tisser.'],
          ['tp', -1, 'Le V muté travaille bien, et même trop longtemps.'],
          ['tca', -1, 'Aucun facteur ne manque.'],
          ['plaquettes', 1, 'Elles n’y sont pour rien.'],
        ],
        etat: { plaquettes: 1, tp: -1, tca: -1, clinique: 1 },
        retenir:
          'Facteur V Leiden. Le bilan courant est normal : chercher une résistance à la protéine C activée.',
      },
      {
        id: 'vascularite-ains',
        pour: ['vascularite', 'aspirine'],
        nom: 'Vascularite et ibuprofène',
        coup: 'Il en prend contre ses douleurs aux chevilles.',
        donne: {},
        panne: { breche: 0, paroi: 1, colle: 0.4, muettes: true },
        demandes: [
          ['plaquettes', 1, 'Rien ne les détruit.'],
          ['occlusion', 0, 'Comme l’aspirine, il gêne les plaquettes.'],
          ['tp', -1, 'Les facteurs sont tous là.'],
          ['tca', -1, 'Les facteurs sont tous là.'],
        ],
        etat: { plaquettes: 1, occlusion: 0, tp: -1, tca: -1 },
        retenir: 'À éviter ici : le rein et l’intestin sont déjà exposés.',
      },
      {
        id: 'willebrand-grossesse',
        pour: ['willebrand'],
        nom: 'Willebrand et grossesse',
        coup: 'Enceinte, elle a plus de Willebrand, de VIII, de fibrinogène.',
        donne: {},
        panne: { fibrinogene: 1.6 },
        demandes: [
          ['occlusion', -1, 'Assez de colle, pour quelques semaines.'],
          ['fibrinogene', 1, 'C’est normal en fin de grossesse.'],
          ['tca', -1, 'Le VIII est remonté avec le Willebrand.'],
          ['plaquettes', 1, 'La maladie ne touche pas leur nombre.'],
        ],
        etat: { plaquettes: 1, occlusion: -1, fibrinogene: 1, tca: -1 },
        retenir:
          'Dans les formes légères. Tout rebaisse après l’accouchement : c’est là qu’elle peut saigner.',
      },
      {
        id: 'cirrhose-porte',
        pour: ['foie', 'phlebite'],
        nom: 'Cirrhose et thrombose porte',
        coup: 'Le foie ne fabrique plus les facteurs, ni leurs freins.',
        donne: {},
        panne: {
          breche: 0,
          manque: ['XI', 'IX', 'VII', 'X', 'V', 'II'],
          fibrinogene: 0.35,
          plaquettes: 0.45,
          caillot: 0.9,
          vitesse: 0.4,
          debris: 0.5,
        },
        demandes: [
          ['plaquettes', 0, 'La grosse rate en retient une partie.'],
          ['tp', 1, 'Le V vient aussi du foie.'],
          ['tca', 0, 'Des facteurs manquent, le plasma normal en apporte.'],
          ['clinique', 1, 'Protéine C, antithrombine : les freins manquent aussi.'],
        ],
        etat: { plaquettes: 0, tp: 1, tca: 0, clinique: 1 },
        retenir: 'Un TP bas ne protège pas des caillots : il mesure les facteurs, pas les freins.',
      },
      {
        id: 'fulminans',
        pour: ['civd', 'vascularite'],
        nom: 'Purpura fulminans',
        coup: 'Un méningocoque attaque la paroi et lance une CIVD.',
        donne: {},
        panne: {
          manque: ['VIII', 'V', 'II', 'X'],
          fibrinogene: 0.3,
          plaquettes: 0.35,
          micro: 'filets',
          paroi: 1,
          debris: 1,
        },
        demandes: [
          ['plaquettes', 0, 'Elles sont prises dans les caillots.'],
          ['tp', 1, 'Les facteurs sont consommés, le V compris.'],
          ['tca', 0, 'Les facteurs manquent, le plasma normal en apporte.'],
        ],
        etat: { plaquettes: 0, tp: 1, tca: 0 },
        retenir:
          'Fièvre et tache noire de 3 mm ou plus : ceftriaxone, puis le 15. Le bilan attendra.',
      },
    ],
    // Des gouttes qui tombent, un fil qui se tisse : pizzicati, basse ronde, contretemps légers.
    morceau: {
      id: 'cours-caillot',
      key: 42,
      scale: [0, 2, 3, 5, 7, 8, 11],
      swing: 0.05,
      kick: 'x... ..x. x... ....',
      snare: '.... x... ..x. x...',
      hat: 'x..x .x.. x..x .xx.',
      bass: { synth: 'triangle', pattern: '0--0 ..3. 5--4 ..2.' },
      arp: 'piano',
      lead: 'bell',
      bright: 3900,
      chords: [
        [0, 3, 5, 4],
        [0, 5, 3, 4],
      ],
      melodies: [
        '4.3. 2..0 ..2. 4--- 5.4. 3..2 ..1. 0---',
        '..7. 5... 4.5. 7--- ..8. 7... 5.4. 2---',
        '0..2 ..4. 7... 5--- 4..5 ..4. 2... 0---',
      ],
    },
  };
})();
