'use strict';

// Cours « Le filtre du rein » : un filtre, puis un tubule qui récupère, puis un tuyau. Ce qu’on
// trouve dans l’urine dit où est la panne.
//
// Valeurs : -1 baisse, 0 ne bouge pas, 1 monte. Une grandeur absente de « etat » reste éteinte :
// elle varie selon le cas, ou le cours n’en dit rien. Une protéinurie de moins de 1 g/g, faite de
// peu d’albumine, compte comme « stable » : le filtre n’y est pour rien.
// « demandes » : ce qui est demandé un par un (palier 1). « aussi » : ce qui s’y ajoute quand
// toute la chaîne est à régler d’un coup (palier 2). « duos » : deux causes ensemble (palier 4).
// « panne » : ce que la scène dessine (voir filtre-du-rein.js).
//
// Sources :
// - HTA, protéinurie, hématurie et leucocyturie selon le compartiment malade, natriurèse basse
//   aussi dans les glomérulonéphrites, FE de l’urée sous diurétiques, rein unique : La Revue du
//   praticien, Démarche diagnostique devant une insuffisance rénale aiguë ; Insuffisance rénale
//   aiguë, anurie ; référentiel du Collège des enseignants de néphrologie.
// - Nécrose tubulaire : sodium urinaire au-dessus de 40 mmol/L, pas d’effet rapide du remplissage,
//   suite d’une hypoperfusion négligée : Manuel MSD.
// - Néphrite interstitielle : leucocyturie sans germe, ni HTA ni œdèmes : La Revue du praticien,
//   Insuffisance rénale aiguë d’origine interstitielle. Forme due aux AINS avec syndrome
//   néphrotique : Manuel MSD.
// - Syndrome néphrotique pur, lésions glomérulaires minimes : La Revue du praticien ; Manuel MSD.
// - Glomérulonéphrite post-infectieuse, délais de guérison, C3 : Manuel MSD.
// - Néphropathie diabétique, hématurie à explorer : La Revue du praticien.
// - Caillots, hématies déformées, tumeur de la vessie : La Revue du praticien, Hématurie ;
//   Association française d’urologie, Hématurie.
const cours = {
  titre: 'Le filtre du rein',
  matiere: 'nephro',
  accroche:
    'Perce le filtre, casse le tubule, bouche la sortie, et regarde l’urine. Puis réponds à cinq questions du jeu. Si tu hésites, la bonne réponse s’allume.',
  idee: 'Une seule idée : ce qu’on trouve dans l’urine dit où est la panne, avant le filtre, dans le filtre, dans le tubule ou après.',
  rappel: 'Où est la panne : avant, filtre, tubule ou après ?',
  gauche: 3,
  // Sur téléphone, « Leucocyturie » demande le plus de largeur.
  colonnesBas: '1.03fr 1fr 1.16fr',
  ecart: '9px',
  // La couleur de chaque grain dans le dessin.
  puces: {
    creatinine: '#ffb45c',
    natriurese: '#9cd0ff',
    proteinurie: '#fff3cf',
    hematurie: '#ff6f6f',
    leucocyturie: '#cfa6ff',
  },
  carnet: { natriurese: 'Natriurèse', proteinurie: 'Protéinurie', hematurie: 'Hématurie' },
  grandeurs: {
    tension: 'Tension',
    creatinine: 'Créatinine',
    natriurese: 'Natriurèse',
    proteinurie: 'Protéinurie',
    hematurie: 'Hématurie',
    leucocyturie: 'Leucocyturie',
  },
  situations: [
    {
      id: 'deshydratation',
      nom: 'Gastro-entérite et déshydratation',
      coup: 'La tension baisse.',
      donne: { tension: -1 },
      panne: { pression: 0.35, garde: 0.96 },
      demandes: [
        ['creatinine', 1, 'Le sang pousse moins fort : le filtre filtre moins.'],
        ['natriurese', -1, 'Le tubule va bien : il garde tout le sel qu’il peut.'],
        ['proteinurie', 0, 'Le filtre est intact : l’albumine reste dans le sang.'],
      ],
      aussi: [['leucocyturie', 0, 'Rien n’est enflammé.']],
      etat: {
        tension: -1,
        creatinine: 1,
        natriurese: -1,
        proteinurie: 0,
        hematurie: 0,
        leucocyturie: 0,
      },
      retenir:
        'Panne avant le rein : natriurèse sous 20 mmol/L, tout rentre dans l’ordre en 72 heures après remplissage.',
    },
    {
      id: 'necrose',
      nom: 'Nécrose tubulaire après un choc',
      coup: 'Tension remontée, tubule mort.',
      donne: { tension: 0 },
      panne: { tubule: 0.1 },
      demandes: [
        ['creatinine', 1, 'Les cellules mortes bouchent le tubule : la filtration chute.'],
        ['natriurese', 1, 'Un tubule mort ne récupère plus le sel.'],
        ['proteinurie', 0, 'Le filtre est intact : moins de 1 g par jour.'],
      ],
      aussi: [
        ['hematurie', 0, 'Le filtre ne laisse pas passer les globules.'],
        ['leucocyturie', 0, 'Les cellules sont mortes, pas enflammées.'],
      ],
      etat: {
        tension: 0,
        creatinine: 1,
        natriurese: 1,
        proteinurie: 0,
        hematurie: 0,
        leucocyturie: 0,
      },
      retenir:
        'Panne du tubule : natriurèse au-dessus de 40 mmol/L, et remplir ne suffit plus. Guérison en 1 à 3 semaines.',
    },
    {
      id: 'nephrotique',
      nom: 'Syndrome néphrotique de l’enfant',
      coup: 'Le filtre a de petits trous.',
      donne: {},
      panne: { trous: 1, garde: 0.92 },
      demandes: [
        ['proteinurie', 1, 'L’albumine fuit : les urines moussent.'],
        ['hematurie', 0, 'Un globule est bien plus gros que ces trous.'],
        ['natriurese', -1, 'Le tubule va bien et garde le sel : d’où les œdèmes.'],
      ],
      aussi: [
        ['tension', 0, 'L’eau est dans les œdèmes, pas dans les vaisseaux.'],
        ['creatinine', 0, 'Le filtre fuit, mais il filtre toujours.'],
      ],
      etat: { tension: 0, creatinine: 0, natriurese: -1, proteinurie: 1, hematurie: 0 },
      retenir:
        'Albuminémie sous 30 g/L, ni HTA ni hématurie : lésions glomérulaires minimes, neuf fois sur dix sensibles aux corticoïdes.',
    },
    {
      id: 'gna',
      nom: 'Glomérulonéphrite après une angine',
      coup: 'Filtre enflammé, bouché, déchiré.',
      donne: {},
      panne: { filtre: 0.4, trous: 0.8, dechire: 1, garde: 0.94 },
      demandes: [
        ['creatinine', 1, 'Un filtre bouché filtre moins.'],
        ['proteinurie', 1, 'L’albumine passe par les déchirures.'],
        ['hematurie', 1, 'Les globules passent aussi, et sortent déformés.'],
      ],
      aussi: [
        ['tension', 1, 'Le sel gardé remplit les vaisseaux : HTA et œdèmes.'],
        ['natriurese', -1, 'Le tubule va bien : il garde le sel.'],
      ],
      etat: { tension: 1, creatinine: 1, natriurese: -1, proteinurie: 1, hematurie: 1 },
      retenir:
        'Syndrome néphritique : HTA, œdèmes, urines rouges sans caillots, C3 bas. La panne est dans le filtre.',
    },
    {
      id: 'interstitielle',
      nom: 'Néphrite interstitielle allergique',
      coup: 'Globules blancs autour du tubule.',
      donne: {},
      panne: { blancs: 1 },
      demandes: [
        ['creatinine', 1, 'Le tubule enflammé gonfle : la filtration baisse.'],
        ['leucocyturie', 1, 'Les globules blancs tombent dans l’urine, sans microbe.'],
        ['proteinurie', 0, 'Le filtre est intact : moins de 1 g par jour.'],
      ],
      aussi: [['tension', 0, 'Le tubule malade ne garde pas trop de sel : ni HTA ni œdèmes.']],
      etat: { tension: 0, creatinine: 1, proteinurie: 0, leucocyturie: 1 },
      retenir:
        'Leucocyturie sans germe, fièvre, éruption : arrêter le médicament (antibiotique, AINS, IPP).',
    },
    {
      id: 'obstacle',
      nom: 'Globe vésical sur grosse prostate',
      coup: 'L’urine ne sort plus.',
      donne: {},
      panne: { sortie: 0 },
      demandes: [
        ['creatinine', 1, 'L’urine remonte et pousse contre le filtre : il ne filtre plus.'],
        ['proteinurie', 0, 'Le filtre n’est pas abîmé.'],
        ['leucocyturie', 0, 'Rien n’est enflammé ni infecté.'],
      ],
      aussi: [['hematurie', 0, 'Rien ne saigne.']],
      etat: { creatinine: 1, proteinurie: 0, hematurie: 0, leucocyturie: 0 },
      retenir:
        'Panne après le rein : cavités dilatées à l’échographie. Sonde urinaire tout de suite, puis gare à la polyurie.',
    },
    {
      id: 'vessie',
      nom: 'Tumeur de la vessie',
      coup: 'Elle pousse bien après le filtre.',
      donne: {},
      panne: { tumeur: 1 },
      demandes: [
        ['hematurie', 1, 'Le sang tombe dans l’urine, souvent avec des caillots.'],
        ['proteinurie', 0, 'Le filtre marche : pas de fuite d’albumine.'],
        ['creatinine', 0, 'Le rein filtre, et l’urine s’écoule.'],
      ],
      aussi: [['tension', 0, 'Le rein élimine le sel normalement.']],
      etat: { tension: 0, creatinine: 0, proteinurie: 0, hematurie: 1 },
      retenir:
        'Des caillots, pas de protéinurie : le sang vient d’après le filtre. Chez un fumeur, chercher une tumeur de la vessie.',
    },
    {
      id: 'diabete',
      nom: 'Néphropathie diabétique débutante',
      coup: 'Le sucre use le filtre.',
      donne: {},
      panne: { trous: 0.45 },
      demandes: [
        ['proteinurie', 1, 'Premier signe : un peu d’albumine passe.'],
        ['creatinine', 0, 'À ce stade, le filtre filtre encore bien.'],
        ['hematurie', 0, 'Pas de déchirure : les globules ne passent pas.'],
      ],
      aussi: [['leucocyturie', 0, 'Le tubule n’est pas enflammé.']],
      etat: { creatinine: 0, proteinurie: 1, hematurie: 0, leucocyturie: 0 },
      retenir:
        'L’albumine (30 à 300 mg/g) fuit des années avant que la créatinine monte : la doser chaque année.',
    },
  ],
  duos: [
    {
      id: 'deshydratation-necrose',
      pour: ['deshydratation', 'necrose'],
      nom: 'Déshydratation négligée plusieurs jours',
      coup: 'Faute de sang, le tubule est mort.',
      donne: { tension: -1 },
      panne: { pression: 0.35, tubule: 0.1 },
      demandes: [
        ['creatinine', 1, 'Pas assez de pression, et un tubule bouché.'],
        ['natriurese', 1, 'Mort, il ne garde plus le sel, même si la tension est basse.'],
        ['proteinurie', 0, 'Le filtre, lui, tient toujours.'],
        ['hematurie', 0, 'Le filtre, lui, tient toujours.'],
      ],
      etat: {
        tension: -1,
        creatinine: 1,
        natriurese: 1,
        proteinurie: 0,
        hematurie: 0,
        leucocyturie: 0,
      },
      retenir: 'Une panne d’avant le rein, négligée, devient une panne du tubule.',
    },
    {
      id: 'deshydratation-diuretique',
      pour: ['deshydratation'],
      nom: 'Déshydratation sous furosémide',
      coup: 'Le diurétique empêche le tubule de garder le sel.',
      donne: { tension: -1 },
      panne: { pression: 0.35, garde: 0.15, diuretique: true },
      demandes: [
        ['creatinine', 1, 'Le sang pousse moins fort : le filtre filtre moins.'],
        ['natriurese', 1, 'C’est le médicament qui fait sortir le sel, pas une lésion.'],
        ['proteinurie', 0, 'Le filtre est intact.'],
        ['leucocyturie', 0, 'Rien n’est enflammé.'],
      ],
      etat: { tension: -1, creatinine: 1, natriurese: 1, proteinurie: 0, leucocyturie: 0 },
      retenir:
        'Sous diurétique, la natriurèse trompe : une fraction d’excrétion de l’urée sous 35 % dit que la panne est avant le rein.',
    },
    {
      id: 'ains',
      pour: ['nephrotique', 'interstitielle'],
      nom: 'Des mois d’anti-inflammatoires',
      coup: 'Le filtre fuit, et des globules blancs entourent le tubule.',
      donne: {},
      panne: { trous: 1, blancs: 1 },
      demandes: [
        ['creatinine', 1, 'Le tubule enflammé fait baisser la filtration.'],
        ['proteinurie', 1, 'Ici le filtre est touché aussi : l’albumine fuit.'],
        ['leucocyturie', 1, 'Les globules blancs tombent dans l’urine.'],
      ],
      etat: { creatinine: 1, proteinurie: 1, leucocyturie: 1 },
      retenir:
        'Les AINS peuvent abîmer le tubule et le filtre à la fois : la protéinurie devient alors néphrotique.',
    },
    {
      id: 'nephrotique-corticoides',
      pour: ['nephrotique'],
      nom: 'Syndrome néphrotique sous corticoïdes',
      coup: 'Un mois après, le filtre s’est refermé.',
      donne: {},
      panne: {},
      demandes: [
        ['proteinurie', 0, 'Plus de trous : l’albumine reste dans le sang.'],
        ['natriurese', 0, 'Les œdèmes ont fondu : il n’y a plus de sel à garder.'],
        ['hematurie', 0, 'Le filtre n’a jamais été déchiré.'],
        ['creatinine', 0, 'Le filtre filtre normalement.'],
      ],
      etat: { creatinine: 0, natriurese: 0, proteinurie: 0, hematurie: 0 },
      retenir: 'Corticosensible : pas de biopsie chez l’enfant. Mais les rechutes sont fréquentes.',
    },
    {
      id: 'gna-guerie',
      pour: ['gna'],
      nom: 'Glomérulonéphrite, trois mois après',
      coup: 'Le filtre cicatrise encore un peu.',
      donne: {},
      panne: { dechire: 0.3 },
      demandes: [
        ['tension', 0, 'Le sel gardé est reparti, et l’HTA avec lui.'],
        ['creatinine', 0, 'Débouché, le filtre filtre de nouveau.'],
        ['natriurese', 0, 'Le tubule laisse repartir le sel mangé.'],
        ['hematurie', 1, 'Quelques globules passent encore, parfois des mois.'],
      ],
      etat: { tension: 0, creatinine: 0, natriurese: 0, hematurie: 1 },
      retenir:
        'L’hématurie microscopique part en dernier. Le C3, lui, remonte en 6 à 8 semaines : sinon, revoir le diagnostic.',
    },
    {
      id: 'vessie-obstacle',
      pour: ['vessie', 'obstacle'],
      nom: 'Tumeur de la vessie sur les deux uretères',
      coup: 'L’urine ne descend plus dans la vessie.',
      donne: {},
      panne: { tumeur: 1, sortie: 0 },
      demandes: [
        ['creatinine', 1, 'Les deux reins sont bouchés : ils ne filtrent plus.'],
        ['proteinurie', 0, 'Le filtre n’est pas abîmé.'],
        ['hematurie', 1, 'La tumeur saigne dans l’urine.'],
      ],
      etat: { creatinine: 1, proteinurie: 0, hematurie: 1 },
      retenir: 'Deux reins dilatés sur une tumeur de la vessie : elle a envahi le trigone.',
    },
    {
      id: 'diabete-vessie',
      pour: ['diabete', 'vessie'],
      nom: 'Diabète et tumeur de la vessie',
      coup: 'Deux maladies, deux endroits.',
      donne: {},
      panne: { trous: 0.45, tumeur: 1 },
      demandes: [
        ['creatinine', 0, 'Le filtre filtre encore, et l’urine s’écoule.'],
        ['proteinurie', 1, 'Elle vient du filtre, usé par le diabète.'],
        ['hematurie', 1, 'Avec des caillots, elle vient d’après le filtre.'],
      ],
      etat: { creatinine: 0, proteinurie: 1, hematurie: 1 },
      retenir: 'Le diabète ne fait pas saigner le rein : une hématurie doit être explorée.',
    },
    {
      id: 'diabete-avance',
      pour: ['diabete'],
      nom: 'Néphropathie diabétique, vingt ans après',
      coup: 'Les filtres se ferment un à un.',
      donne: {},
      panne: { filtre: 0.35, trous: 1 },
      demandes: [
        ['tension', 1, 'Il reste trop peu de filtres pour éliminer le sel.'],
        ['creatinine', 1, 'Moins de filtres : la créatinine s’accumule.'],
        ['proteinurie', 1, 'Ceux qui restent fuient beaucoup.'],
        ['hematurie', 0, 'Ils fuient, mais ne se déchirent pas.'],
      ],
      etat: { tension: 1, creatinine: 1, proteinurie: 1, hematurie: 0 },
      retenir:
        'IEC ou ARA2, puis inhibiteur de SGLT2 : moins de pression dans le filtre, donc moins de fuite.',
    },
  ],
  // Goutte après goutte : piano clair, basse ronde, un peu de vide entre les notes.
  morceau: {
    id: 'cours-filtre',
    key: 43,
    scale: [0, 2, 4, 6, 7, 9, 11],
    swing: 0.06,
    kick: 'x... .... x.x. ....',
    snare: '.... x... .... x...',
    hat: '..x. x.x. ..x. x..x',
    bass: { synth: 'triangle', pattern: '0..4 --0. 5..2 --4.' },
    arp: 'piano',
    lead: 'bell',
    bright: 4300,
    chords: [
      [0, 1, 4, 5],
      [0, 4, 5, 3],
    ],
    melodies: [
      '..4. 6.8. 7--- ..6. ..4. 3.4. 1--- ....',
      '0... 4.3. ..4. 8--- 7.6. ..4. 5--- ....',
      '9--- 8.7. ..8. 4... 6--- 4.3. ..1. 0---',
    ],
  },
};
