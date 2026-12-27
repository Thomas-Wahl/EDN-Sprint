'use strict';

// Cours « Le foie et la bile » : le foie fait deux métiers. Il vide la bilirubine, et il fabrique les
// facteurs de la coagulation. L’endroit de la panne donne la prise de sang.
//
// Valeurs : -1 baisse, 0 ne bouge pas, 1 monte. Une grandeur absente de « etat » reste éteinte :
// elle varie selon le cas, ou le cours n’en dit rien.
// « demandes » : ce qui est demandé un par un (palier 1). « aussi » : ce qui s’y ajoute quand
// toute la chaîne est à régler d’un coup (palier 2). « duos » : deux causes ensemble (palier 4).
// « panne » : ce que la scène dessine (voir foie-et-bile.js).
//
// L’hypertension portale (plaquettes, varices, ascite) est une autre idée : elle n’est pas ici.
//
// Sources :
// - Bilirubine libre et conjuguée, urines, selles, PAL et GGT, cholestase sans ictère, TP bas et
//   facteur V normal corrigés ou non par la vitamine K, voies dilatées ou fines, Gilbert :
//   La Revue du praticien, Ictère ; cours du collège d’hépato-gastro-entérologie (UNF3S), Ictère.
// - Hépatite aiguë grave : TP et facteur V sous 50 %, centre de greffe : même cours (UNF3S).
// - Cholangite biliaire primitive (ictère tardif, signe de gravité) : La Revue du praticien.
// - Paracétamol, N-acétylcystéine surtout efficace dans les 8 heures : Manuel MSD.
// - Calculs pigmentaires des hémolyses chroniques : La Revue du praticien, Ictère ; HAS, PNDS
//   Sphérocytose héréditaire.
const cours = {
  titre: 'Le foie et la bile',
  matiere: 'gastro',
  accroche:
    'Bouche un canal, casse des cellules, et regarde la prise de sang. Puis réponds à cinq questions du jeu. Si tu hésites, la bonne réponse s’allume.',
  idee: 'Une seule idée : le foie vide la bile et fabrique les facteurs. Cherche lequel des deux est en panne.',
  rappel: 'Où est la panne : avant le foie, dans l’usine, ou après ?',
  gauche: 3,
  colonnes: '1fr 1.05fr 0.85fr',
  // La couleur de chaque grain dans le dessin.
  puces: { libre: '#ffb45c', conjuguee: '#a4e06c', alat: '#ff9b91' },
  carnet: { conjuguee: 'Bilirubine conj.', tp: 'TP', facteurV: 'Facteur V' },
  grandeurs: {
    libre: 'Bilirubine libre',
    conjuguee: 'Bilirubine conjuguée',
    alat: 'ALAT',
    pal: 'PAL et GGT',
    tp: 'TP',
    facteurV: 'Facteur V',
  },
  situations: [
    {
      id: 'calcul',
      nom: 'Calcul dans le cholédoque',
      coup: 'Plus rien ne passe depuis une semaine.',
      donne: {},
      panne: { canal: 0 },
      demandes: [
        ['conjuguee', 1, 'La bile reflue dans le sang : les urines foncent.'],
        ['tp', -1, 'Sans bile dans l’intestin, la vitamine K n’entre plus.'],
        ['facteurV', 0, 'Il se fabrique sans vitamine K, et l’usine est intacte.'],
      ],
      aussi: [['pal', 1, 'C’est la signature d’un bouchon sur la bile.']],
      etat: { conjuguee: 1, pal: 1, tp: -1, facteurV: 0 },
      retenir:
        'TP bas, facteur V normal : il manque la vitamine K, pas le foie. Selles décolorées, canaux dilatés.',
    },
    {
      id: 'paracetamol',
      nom: 'Intoxication grave au paracétamol',
      coup: 'Presque toutes les cellules meurent.',
      donne: {},
      panne: { cellules: 0.1, casse: 1 },
      demandes: [
        ['alat', 1, 'Les cellules éclatent et libèrent leurs enzymes.'],
        ['tp', -1, 'Plus d’usine : les facteurs ne sont plus fabriqués.'],
        ['facteurV', -1, 'Il vient aussi du foie : c’est bien l’usine qui est en panne.'],
      ],
      etat: { alat: 1, tp: -1, facteurV: -1 },
      retenir:
        'TP et facteur V sous 50 % : appeler un centre de greffe, même si les ALAT redescendent.',
    },
    {
      id: 'hemolyse',
      nom: 'Hémolyse',
      coup: 'Les globules rouges éclatent.',
      donne: {},
      panne: { entree: 3 },
      demandes: [
        ['libre', 1, 'Chaque globule cassé donne de la bilirubine, trop pour le foie.'],
        ['conjuguee', 0, 'Le foie et ses canaux marchent : rien ne reflue.'],
        ['pal', 0, 'Aucun bouchon sur la bile.'],
      ],
      aussi: [
        ['alat', 0, 'Les cellules du foie sont intactes.'],
        ['tp', 0, 'L’usine fabrique normalement.'],
      ],
      etat: { libre: 1, conjuguee: 0, alat: 0, pal: 0, tp: 0, facteurV: 0 },
      retenir:
        'La panne est avant le foie : bilirubine libre, haptoglobine effondrée, réticulocytes hauts.',
    },
    {
      id: 'gilbert',
      nom: 'Maladie de Gilbert',
      coup: 'Le foie conjugue la bilirubine au ralenti.',
      donne: {},
      panne: { porte: 0.35 },
      demandes: [
        ['libre', 1, 'Elle attend son tour dans le sang.'],
        ['conjuguee', 0, 'Une fois conjuguée, elle s’écoule normalement.'],
      ],
      aussi: [
        ['alat', 0, 'Les cellules du foie sont intactes.'],
        ['tp', 0, 'L’usine fabrique normalement.'],
      ],
      etat: { libre: 1, conjuguee: 0, alat: 0, pal: 0, tp: 0, facteurV: 0 },
      retenir: 'Bilirubine libre, tout le reste normal, pas d’anémie : rien à traiter.',
    },
    {
      id: 'hepatite',
      nom: 'Hépatite A',
      coup: 'Une partie des cellules est détruite.',
      donne: {},
      panne: { cellules: 0.6, casse: 0.8, canal: 0.5 },
      demandes: [
        ['alat', 1, 'Les cellules cassées libèrent leurs enzymes.'],
        ['conjuguee', 1, 'Les cellules malades évacuent mal la bile : elle reflue.'],
        ['tp', 0, 'Il reste assez de cellules pour fabriquer les facteurs.'],
      ],
      aussi: [['facteurV', 0, 'L’usine tourne encore.']],
      etat: { conjuguee: 1, alat: 1, tp: 0, facteurV: 0 },
      retenir: 'Cytolyse : ALAT au-delà de 10 fois la normale. C’est le TP qui dit si c’est grave.',
    },
    {
      id: 'cirrhose',
      nom: 'Cirrhose décompensée',
      coup: 'Il ne reste plus assez de cellules.',
      donne: {},
      panne: { cellules: 0.25, canal: 0.4 },
      demandes: [
        ['conjuguee', 1, 'La bile est mal évacuée : elle reflue dans le sang.'],
        ['tp', -1, 'L’usine est trop petite pour fabriquer les facteurs.'],
        ['facteurV', -1, 'Il baisse aussi : ce n’est donc pas la vitamine K.'],
      ],
      etat: { conjuguee: 1, tp: -1, facteurV: -1 },
      retenir: 'Un TP bas que la vitamine K ne corrige pas : insuffisance hépatocellulaire.',
    },
    {
      id: 'cbp',
      nom: 'Cholangite biliaire primitive',
      coup: 'Les petits canaux du foie se bouchent un à un.',
      donne: {},
      panne: { fins: 0.6 },
      demandes: [
        ['pal', 1, 'Un bouchon sur la bile, même partiel : PAL et GGT montent.'],
        ['conjuguee', 0, 'Au début, assez de canaux restent ouverts : pas d’ictère.'],
        ['tp', 0, 'La bile arrive encore dans l’intestin : la vitamine K entre.'],
      ],
      aussi: [['facteurV', 0, 'Les cellules fabriquent normalement.']],
      etat: { conjuguee: 0, pal: 1, tp: 0, facteurV: 0 },
      retenir:
        'Le bouchon est dans le foie : canaux fins à l’échographie, anticorps anti-mitochondries.',
    },
    {
      id: 'avk',
      nom: 'Surdosage en warfarine (AVK)',
      coup: 'La vitamine K est là, mais ne sert plus.',
      donne: {},
      panne: { avk: true },
      demandes: [
        ['tp', -1, 'Les facteurs II, VII, IX et X ont besoin de la vitamine K.'],
        ['facteurV', 0, 'Il se fabrique sans vitamine K.'],
        ['conjuguee', 0, 'Le foie et ses canaux marchent.'],
      ],
      aussi: [['alat', 0, 'Les cellules du foie sont intactes.']],
      etat: { libre: 0, conjuguee: 0, alat: 0, pal: 0, tp: -1, facteurV: 0 },
      retenir: 'Même TP bas qu’une cholestase : sans vitamine K active, le facteur V reste normal.',
    },
  ],
  duos: [
    {
      id: 'drepanocytose-calcul',
      pour: ['hemolyse', 'calcul'],
      nom: 'Drépanocytose et calcul du cholédoque',
      coup: 'L’hémolyse a fabriqué le calcul.',
      donne: {},
      panne: { entree: 3, canal: 0 },
      demandes: [
        ['libre', 1, 'L’hémolyse continue de donner de la bilirubine.'],
        ['conjuguee', 1, 'Le foie la conjugue, puis le calcul la fait refluer.'],
        ['pal', 1, 'C’est la signature du bouchon.'],
        ['facteurV', 0, 'L’usine est intacte.'],
      ],
      etat: { libre: 1, conjuguee: 1, pal: 1, facteurV: 0 },
      retenir: 'Une hémolyse chronique dont les urines foncent : penser au calcul pigmentaire.',
    },
    {
      id: 'calcul-vitamine',
      pour: ['calcul'],
      nom: 'Calcul du cholédoque et vitamine K injectée',
      coup: 'Le calcul est toujours là.',
      donne: {},
      panne: { canal: 0, piqure: true },
      demandes: [
        ['conjuguee', 1, 'Le calcul bloque encore : la bile reflue.'],
        ['pal', 1, 'La signature du bouchon reste.'],
        ['tp', 0, 'Par les veines, la vitamine K se passe de la bile : le TP remonte.'],
        ['facteurV', 0, 'Il n’avait pas baissé.'],
      ],
      etat: { conjuguee: 1, pal: 1, tp: 0, facteurV: 0 },
      retenir: 'La vitamine K corrige le TP : c’était la cholestase, pas l’usine.',
    },
    {
      id: 'cirrhose-vitamine',
      pour: ['cirrhose'],
      nom: 'Cirrhose décompensée et vitamine K injectée',
      coup: 'Il ne reste plus assez de cellules.',
      donne: {},
      panne: { cellules: 0.25, canal: 0.4, piqure: true },
      demandes: [
        ['conjuguee', 1, 'La bile est toujours mal évacuée.'],
        ['tp', -1, 'La vitamine K est là, mais l’usine manque.'],
        ['facteurV', -1, 'Il ne dépend que de l’usine.'],
      ],
      etat: { conjuguee: 1, tp: -1, facteurV: -1 },
      retenir: 'La vitamine K ne corrige pas le TP : c’est l’usine qui est en panne.',
    },
    {
      id: 'hepatite-cirrhose',
      pour: ['hepatite'],
      nom: 'Hépatite A sur une cirrhose',
      coup: 'Peu de cellules, et le virus en détruit.',
      donne: {},
      panne: { cellules: 0.15, casse: 0.6, canal: 0.4 },
      demandes: [
        ['conjuguee', 1, 'La bile est mal évacuée : elle reflue.'],
        ['alat', 1, 'Les cellules cassées libèrent leurs enzymes.'],
        ['tp', -1, 'Cette fois, il ne reste plus assez de cellules.'],
        ['facteurV', -1, 'C’est l’usine qui lâche, pas la vitamine K.'],
      ],
      etat: { conjuguee: 1, alat: 1, tp: -1, facteurV: -1 },
      retenir: 'D’où le vaccin contre l’hépatite A quand le foie est déjà malade.',
    },
    {
      id: 'paracetamol-antidote',
      pour: ['paracetamol'],
      nom: 'Paracétamol et antidote donné à temps',
      coup: 'N-acétylcystéine dans les huit heures.',
      donne: {},
      panne: {},
      demandes: [
        ['conjuguee', 0, 'Le foie et ses canaux marchent.'],
        ['alat', 0, 'Le toxique est neutralisé avant de casser les cellules.'],
        ['tp', 0, 'L’usine est intacte.'],
        ['facteurV', 0, 'L’usine est intacte.'],
      ],
      etat: { conjuguee: 0, alat: 0, tp: 0, facteurV: 0 },
      retenir: 'L’antidote protège les cellules encore intactes : le donner sans attendre.',
    },
    {
      id: 'cbp-evoluee',
      pour: ['cbp'],
      nom: 'Cholangite biliaire primitive devenue cirrhose',
      coup: 'Plus de canaux, puis plus de cellules.',
      donne: {},
      panne: { fins: 0.1, cellules: 0.25 },
      demandes: [
        ['conjuguee', 1, 'Trop peu de canaux : cette fois la bile reflue.'],
        ['pal', 1, 'Le bouchon est toujours là.'],
        ['tp', -1, 'L’usine est trop petite.'],
        ['facteurV', -1, 'Il baisse aussi : l’usine est touchée.'],
      ],
      etat: { conjuguee: 1, pal: 1, tp: -1, facteurV: -1 },
      retenir: 'Dans cette maladie, l’ictère arrive tard : c’est un signe de gravité.',
    },
    {
      id: 'gilbert-avk',
      pour: ['gilbert', 'avk'],
      nom: 'Maladie de Gilbert sous warfarine',
      coup: 'Conjugaison lente, vitamine K bloquée.',
      donne: {},
      panne: { porte: 0.35, avk: true },
      demandes: [
        ['libre', 1, 'Elle attend son tour dans le sang.'],
        ['conjuguee', 0, 'Une fois conjuguée, elle s’écoule normalement.'],
        ['alat', 0, 'Les cellules du foie sont intactes.'],
        ['tp', -1, 'La vitamine K ne sert plus.'],
        ['facteurV', 0, 'Il se fabrique sans vitamine K.'],
      ],
      etat: { libre: 1, conjuguee: 0, alat: 0, pal: 0, tp: -1, facteurV: 0 },
      retenir: 'Ictère et TP bas, mais ALAT et facteur V normaux : le foie va bien.',
    },
  ],
  // Le trajet : une marche souple, basse qui roule, orgue chaud.
  morceau: {
    id: 'cours-trajet',
    key: 41,
    scale: [0, 2, 4, 5, 7, 9, 10],
    swing: 0.16,
    kick: 'x... x... x... x.x.',
    snare: '.... x..x .... x...',
    hat: 'x.xx ..x. x.xx .xx.',
    bass: { synth: 'sub', pattern: '0..0 --4. 5..5 4.2.' },
    arp: 'pluck',
    lead: 'bell',
    bright: 3300,
    chords: [
      [0, 6, 3, 0],
      [0, 3, 4, 6],
    ],
    melodies: [
      '0.2. 4... 6.4. 2--- 4.2. 0... 2--- ....',
      '4... 7.6. 4--- ..2. 0.2. 4.2. 0--- ....',
      '..4. 6.7. 9--- 7.6. 4... 2.4. 0--- ....',
    ],
  },
};
