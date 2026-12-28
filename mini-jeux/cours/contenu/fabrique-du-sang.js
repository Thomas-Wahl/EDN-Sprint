'use strict';

// Cours « La fabrique du sang » : dans la moelle, une cellule se divise, se remplit d’hémoglobine et
// sort ; dans le sang, elle vit 120 jours. Les réticulocytes disent si la fabrique répond, la taille
// des globules dit ce qui lui manque, la ferritine dit ce qu’il reste en réserve.
//
// Valeurs : -1, 0, 1, avec les mots et les dessins de « signes ». Pour les réticulocytes, il n’y a pas
// de « normal » : dans une anémie, un chiffre normal est insuffisant. « presque nuls » : moins de
// 20 G/L ; « insuffisants » : moins de 120 à 150 G/L ; « nombreux » : au-dessus.
// Une grandeur absente de « etat » reste éteinte : elle varie selon le cas.
// « demandes » : ce qui est demandé un par un (palier 1). « aussi » : ce qui s’y ajoute quand tout est
// à régler d’un coup (palier 2). « duos » : deux causes ensemble (palier 4).
// « panne » : ce qui change dans la fabrique dessinée (fabrique-du-sang.js).
// « arbre » et « enquete » : au palier 3, le joueur choisit l’examen suivant, et la bille descend.
// Plusieurs valeurs dans « enquete » : l’une ou l’autre, tirée au sort.
//
// Laissés de côté exprès, parce que ce sont d’autres idées : seuils de transfusion et tolérance,
// surcharge en fer, réactions transfusionnelles, traitement des hémopathies.
//
// Sources :
// - Ordre des examens (VGM, puis ferritine et CRP, ou réticulocytes), seuils, inflammation (ferritine
//   normale ou haute, saturation basse), carence en B12 et en folates, hémolyse, insuffisance rénale :
//   La Revue du praticien, Anémies, démarche diagnostique actualisée ; Anémie chez l’adulte et chez
//   l’enfant ; Anémie (réticulocytes sous 20 G/L dans l’érythroblastopénie).
// - Taille des globules selon le nombre de divisions : Encyclopædia Universalis, Anémies.
// - Signes d’hémolyse, Coombs et frottis, réticulocytes bas malgré une hémolyse : Vidal, Hémolyse chez
//   l’adulte, 2026.
// - Hepcidine, mort des cellules trop grandes dans la moelle, crise des réticulocytes : cours d’hématologie
//   de l’université Paris-Saclay. Plaquettes basses des carences profondes, folates jamais seuls :
//   Manuel MSD, Anémies mégaloblastiques.
// - HbA2 et globules nombreux de la thalassémie mineure : Manuel MSD, Thalassémies. Aplasie,
//   érythroblastopénie et parvovirus B19 : Manuel MSD ; protocole national « Aplasies médullaires », 2023.
const cours = (() => {
  // Petits dessins des jauges, dans un cadre de 48 × 20.
  const rond = (x, y, r) => `M${x - r} ${y}a${r} ${r} 0 1 0 ${2 * r} 0a${r} ${r} 0 1 0 ${-2 * r} 0`,
    ronds = (r, ...points) => points.map(([x, y]) => rond(x, y, r)).join(''),
    pinces = (...points) => points.map(([x, y]) => `M${x + 3} ${y - 3}a4 4 0 1 0 0 6`).join(''),
    vaisseau = 'M2 2h44M2 18h44',
    cuve = 'M13 1v17h22V1';
  return {
    titre: 'La fabrique du sang',
    matiere: 'hemato',
    accroche:
      'Fais tourner la moelle, vide ses réserves, ouvre une fuite. Puis trouve la panne et réponds à cinq questions du jeu. Si tu hésites, la bonne réponse s’allume.',
    idee: 'Une seule idée : les réticulocytes disent si la moelle répond, et la taille des globules dit ce qui lui manque.',
    rappel: 'La moelle répond-elle ? Que lui manque‑t‑il ?',
    gauche: 3,
    // Sur téléphone, « Réticulocytes » demande le plus de largeur.
    colonnesBas: '1.1fr 1.06fr 0.84fr',
    ecart: '8px',
    parPartie: 8,
    puces: {
      ferritine: '#ffb45c',
      saturation: '#ffb45c',
      vgm: '#ff6f6f',
      reticulocytes: '#b9a3ff',
      haptoglobine: '#7fdfe6',
      plaquettes: '#fff3cf',
    },
    carnet: { vgm: 'VGM', reticulocytes: 'réticulocytes' },
    grandeurs: {
      ferritine: 'Ferritine',
      saturation: 'Saturation',
      vgm: 'VGM',
      reticulocytes: 'Réticulocytes',
      haptoglobine: 'Haptoglobine',
      plaquettes: 'Plaquettes',
    },
    // Le nom entier, dans les questions et les corrections.
    longs: { saturation: 'Saturation de la transferrine' },
    signes: {
      ferritine: [
        ['basse', `${cuve}M13 15h22`],
        ['normale', `${cuve}M13 9h22M13 13h22`],
        ['haute', `${cuve}M13 3h22M13 7h22M13 11h22M13 15h22`],
      ],
      saturation: [
        ['basse', ronds(5.5, [9, 10], [24, 10], [39, 10])],
        ['normale', ronds(5.5, [9, 10], [24, 10], [39, 10]) + ronds(2, [9, 10])],
        ['haute', ronds(5.5, [9, 10], [24, 10], [39, 10]) + ronds(2, [9, 10], [24, 10], [39, 10])],
      ],
      vgm: [
        ['petit', ronds(3, [10, 10], [20, 10], [30, 10], [40, 10])],
        ['normal', ronds(5.5, [9, 10], [24, 10], [39, 10])],
        ['grand', ronds(8.5, [13, 10], [35, 10])],
      ],
      reticulocytes: [
        ['presque nuls', vaisseau],
        ['insuffisants', vaisseau + rond(24, 10, 4)],
        ['nombreux', vaisseau + ronds(4, [7, 10], [18.5, 10], [30, 10], [41, 10])],
      ],
      haptoglobine: [
        ['effondrée', `${vaisseau}M20 13l8-6`],
        ['normale', pinces([10, 10], [25, 10], [40, 10])],
        ['haute', pinces([7, 5], [20, 5], [33, 5], [13, 15], [26, 15], [39, 15])],
      ],
      plaquettes: [
        ['basses', ronds(1.6, [15, 12])],
        ['normales', ronds(1.6, [8, 6], [18, 13], [26, 6], [34, 14], [42, 7])],
        [
          'hautes',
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
    },

    // Palier 3 : l’arbre. La numération donne le VGM et les plaquettes ; le reste se demande.
    // « issues » : les branches d’un examen qui n’a pas de jauge ; « sauf » : les examens qu’on pourrait
    // aussi défendre à ce moment-là, donc jamais proposés comme pièges.
    arbre: {
      depart: ['vgm', 'plaquettes'],
      examens: {
        ferritine: {
          nom: 'Ferritine',
          pourquoi: 'Petits globules : l’hémoglobine manque. On regarde d’abord la réserve de fer.',
        },
        reticulocytes: {
          nom: 'Réticulocytes',
          sauf: ['bilan'],
          pourquoi: 'VGM normal ou grand : on demande d’abord si la moelle répond.',
        },
        haptoglobine: {
          nom: 'Haptoglobine',
          sauf: ['frottis'],
          pourquoi: 'La moelle répond : les globules sont-ils perdus, ou cassés ?',
        },
        coombs: {
          nom: 'Test de Coombs direct',
          issues: ['négatif', 'positif'],
          sauf: ['frottis', 'electrophorese'],
          pourquoi: 'Globules cassés : on cherche des anticorps collés dessus.',
        },
        frottis: {
          nom: 'Schizocytes au frottis',
          issues: ['aucun', 'présents'],
          sauf: ['coombs'],
          pourquoi: 'Globules cassés et plaquettes basses : chercher des schizocytes, en urgence.',
        },
        vitamines: {
          nom: 'B12 et folates',
          issues: ['bas', 'normaux'],
          sauf: ['haptoglobine', 'bilan'],
          pourquoi: 'Grands globules, moelle qui ne suit pas : la copie de l’ADN est en cause.',
        },
        bilan: {
          nom: 'Créatinine, CRP, TSH',
          issues: ['créatinine haute', 'CRP haute', 'TSH haute'],
          sauf: ['ferritine', 'vitamines'],
          pourquoi: 'Taille normale, moelle au ralenti : rein, inflammation ou thyroïde.',
        },
        electrophorese: {
          nom: 'Électrophorèse de l’hémoglobine',
          issues: ['normale', 'HbA2 haute'],
          sauf: ['bilan'],
          pourquoi: 'Petits globules sans manque de fer : c’est l’hémoglobine qui est en cause.',
        },
        myelogramme: {
          nom: 'Myélogramme',
          issues: ['moelle vide', 'lignée rouge absente', 'cellules mal formées'],
          sauf: ['bilan'],
          pourquoi:
            'Rien d’autre n’explique que la moelle ne produise pas : il faut aller la voir.',
        },
      },
      // L’examen suivant, d’après ce qui est déjà connu ; rien quand la cause se déduit.
      suivant(vu) {
        if (vu.vgm < 0) {
          if (vu.ferritine === undefined) return 'ferritine';
          return vu.ferritine === 0 && vu.electrophorese === undefined ? 'electrophorese' : null;
        }
        if (vu.reticulocytes === undefined) return 'reticulocytes';
        if (vu.reticulocytes > 0) {
          if (vu.haptoglobine === undefined) return 'haptoglobine';
          if (vu.haptoglobine >= 0) return null;
          const preuve = vu.plaquettes < 0 ? 'frottis' : 'coombs';
          return vu[preuve] === undefined ? preuve : null;
        }
        if (vu.myelogramme !== undefined) return null;
        if (vu.reticulocytes < 0) return 'myelogramme';
        if (vu.vgm > 0) {
          if (vu.vitamines === undefined) return 'vitamines';
          return vu.vitamines === 1 ? 'myelogramme' : null;
        }
        return vu.bilan === undefined ? 'bilan' : null;
      },
    },

    situations: [
      {
        id: 'fer',
        nom: 'Manque de fer',
        coup: 'Des règles abondantes ont vidé la réserve.',
        donne: { ferritine: -1 },
        panne: { reserve: 0.06, camions: 0.05, fer: 0.35, taille: -1, cadence: 0.5, hb: 8 },
        demandes: [
          ['saturation', -1, 'Le foie fabrique plus de transferrine, mais elle roule à vide.'],
          ['vgm', -1, 'Sans fer, pas d’hémoglobine : la cellule se divise une fois de plus.'],
          ['reticulocytes', 0, 'La moelle n’a pas de quoi répondre.'],
        ],
        aussi: [['haptoglobine', 0, 'Personne ne casse les globules.']],
        etat: { ferritine: -1, saturation: -1, vgm: -1, reticulocytes: 0, haptoglobine: 0 },
        enquete: { plaquettes: [0, 1] },
        retenir:
          'Chercher la fuite : gynécologique chez une femme réglée ; sinon, endoscopies digestives.',
      },
      {
        id: 'inflammation',
        nom: 'Inflammation chronique',
        coup: 'Une polyarthrite enferme le fer dans la réserve.',
        donne: {},
        panne: {
          reserve: 1,
          verrou: true,
          camions: 0.12,
          fer: 0.7,
          cadence: 0.5,
          hapto: 1.7,
          hb: 9.5,
        },
        demandes: [
          ['ferritine', 1, 'Le fer est là, mais les macrophages ne le rendent plus.'],
          ['saturation', -1, 'Rien ne sort de la réserve : la transferrine roule à vide.'],
          ['reticulocytes', 0, 'La moelle manque de fer à côté d’une réserve pleine.'],
        ],
        aussi: [['haptoglobine', 1, 'Comme la CRP, elle monte avec l’inflammation.']],
        etat: { ferritine: 1, saturation: -1, reticulocytes: 0, haptoglobine: 1 },
        enquete: { vgm: [-1, 0], plaquettes: [0, 1], bilan: 1 },
        retenir: 'C’est l’hepcidine qui bloque le fer. VGM normal au début, petit ensuite.',
      },
      {
        id: 'b12',
        nom: 'Manque profond de B12',
        coup: 'L’ADN ne se copie plus.',
        donne: {},
        panne: {
          adn: 0.2,
          taille: 1,
          meurt: 0.55,
          cadence: 0.8,
          hapto: 0.05,
          plaquettes: 0.3,
          hb: 7,
        },
        demandes: [
          [
            'vgm',
            1,
            'Moins de divisions, et l’hémoglobine se fabrique encore : la cellule reste grande.',
          ],
          ['reticulocytes', 0, 'Beaucoup de cellules meurent dans la moelle avant de sortir.'],
          ['plaquettes', -1, 'Elles aussi viennent de cellules qui copient leur ADN.'],
        ],
        aussi: [
          ['haptoglobine', -1, 'Les cellules mortes libèrent leur hémoglobine dans la moelle.'],
        ],
        etat: { vgm: 1, reticulocytes: 0, plaquettes: -1, haptoglobine: -1 },
        enquete: { plaquettes: [-1, 0], vitamines: 0 },
        retenir:
          'Réserves : des années de B12, 3 à 4 mois de folates. Des folates seuls aggraveraient les nerfs.',
      },
      {
        id: 'rein',
        nom: 'Insuffisance rénale chronique',
        coup: 'Presque plus d’érythropoïétine.',
        donne: {},
        panne: { epo: 0.12, cadence: 0.4, hb: 9 },
        demandes: [
          ['reticulocytes', 0, 'Personne ne commande : la fabrique tourne au ralenti.'],
          ['vgm', 0, 'Rien ne manque pour fabriquer : chaque globule est normal.'],
          ['ferritine', 0, 'La réserve de fer n’est pas touchée.'],
        ],
        aussi: [
          ['saturation', 0, 'La réserve est pleine et ouverte.'],
          ['haptoglobine', 0, 'Personne ne casse les globules.'],
          ['plaquettes', 0, 'L’érythropoïétine ne commande que les globules rouges.'],
        ],
        etat: {
          reticulocytes: 0,
          vgm: 0,
          ferritine: 0,
          saturation: 0,
          haptoglobine: 0,
          plaquettes: 0,
        },
        enquete: { bilan: 0 },
        retenir:
          'Anémie normocytaire arégénérative. Vérifier le fer avant de donner de l’érythropoïétine.',
      },
      {
        id: 'hemorragie',
        nom: 'Hémorragie, jour 7',
        coup: 'La fuite est refermée. La moelle est intacte.',
        donne: {},
        panne: { epo: 1.8, cadence: 2, pansement: true, hb: 9 },
        demandes: [
          ['reticulocytes', 1, 'Le rein commande, la moelle accélère : il lui faut 3 à 5 jours.'],
          ['haptoglobine', 0, 'Les globules sont partis entiers : aucun n’a cassé.'],
          ['vgm', 0, 'Ils sont bien fabriqués.'],
        ],
        etat: { reticulocytes: 1, haptoglobine: 0, vgm: 0 },
        enquete: { plaquettes: [0, 1] },
        retenir:
          'Le premier jour, l’hémoglobine est normale : plasma et globules sont partis ensemble.',
      },
      {
        id: 'hemolyse',
        nom: 'Hémolyse auto-immune',
        coup: 'Des anticorps se collent aux globules rouges.',
        donne: {},
        panne: { epo: 1.8, cadence: 2, casse: 'anticorps', hapto: 0, bilirubine: 1, hb: 7.5 },
        demandes: [
          ['reticulocytes', 1, 'La moelle va bien : elle compense.'],
          ['haptoglobine', -1, 'Elle ramasse l’hémoglobine des globules cassés, et s’épuise.'],
          ['plaquettes', 0, 'Ces anticorps ne visent que les globules rouges.'],
        ],
        etat: { reticulocytes: 1, haptoglobine: -1, plaquettes: 0 },
        enquete: { vgm: [0, 1], coombs: 1 },
        retenir:
          'LDH et bilirubine libre hautes, test de Coombs direct positif. Corticoïdes si IgG chaudes.',
      },
      {
        id: 'microangiopathie',
        nom: 'Microangiopathie thrombotique',
        coup: 'De petits caillots coupent les globules.',
        donne: {},
        panne: {
          epo: 1.8,
          cadence: 2,
          casse: 'caillots',
          hapto: 0,
          bilirubine: 0.8,
          plaquettes: 0.12,
          hb: 7.5,
        },
        demandes: [
          ['plaquettes', -1, 'Elles sont prises dans les caillots.'],
          ['haptoglobine', -1, 'Les globules cassent : elle s’épuise à ramasser l’hémoglobine.'],
          ['reticulocytes', 1, 'La moelle va bien : elle compense.'],
        ],
        etat: { plaquettes: -1, haptoglobine: -1, reticulocytes: 1 },
        enquete: { vgm: 0, frottis: 1 },
        retenir: 'Schizocytes, Coombs négatif. Urgence : si c’est un PTT, échanges plasmatiques.',
      },
      {
        id: 'thalassemie',
        nom: 'Thalassémie mineure',
        coup: 'Un gène de la globine manque, pas le fer.',
        donne: {},
        panne: { globine: 0.45, taille: -1, hb: 11.5 },
        demandes: [
          ['vgm', -1, 'Peu d’hémoglobine par cellule : elle se divise une fois de plus.'],
          ['ferritine', 0, 'Le fer attend dans la réserve.'],
          ['saturation', 0, 'Et il circule normalement.'],
        ],
        aussi: [['plaquettes', 0, 'La globine ne sert qu’aux globules rouges.']],
        etat: { vgm: -1, ferritine: 0, saturation: 0, plaquettes: 0 },
        enquete: { electrophorese: 1 },
        retenir: 'Globules petits mais nombreux. Électrophorèse de l’hémoglobine : HbA2 haute.',
      },
      {
        id: 'erythroblastopenie',
        nom: 'Érythroblastopénie',
        coup: 'Le parvovirus B19 tue les futurs globules rouges.',
        donne: {},
        panne: { virus: true, cadence: 0.9, hb: 6 },
        demandes: [
          ['reticulocytes', -1, 'Toutes les cellules meurent en route : plus rien ne sort.'],
          ['plaquettes', 0, 'Les autres lignées continuent.'],
          ['vgm', 0, 'Les globules encore là ont été bien fabriqués.'],
        ],
        aussi: [['haptoglobine', 0, 'Ils vieillissent, mais personne ne les casse.']],
        etat: { reticulocytes: -1, plaquettes: 0, vgm: 0, haptoglobine: 0 },
        enquete: { myelogramme: 1 },
        retenir:
          'Redoutable chez le drépanocytaire : ses globules vivent peu, l’hémoglobine s’effondre vite.',
      },
      {
        id: 'aplasie',
        nom: 'Aplasie médullaire',
        coup: 'La moelle est vide.',
        donne: {},
        panne: { souches: 0, cadence: 0, plaquettes: 0.12, hb: 6.5 },
        demandes: [
          ['reticulocytes', -1, 'Plus de cellules souches : rien ne sort.'],
          ['plaquettes', -1, 'Elles naissent dans la même moelle.'],
          ['haptoglobine', 0, 'Personne ne casse les globules.'],
        ],
        etat: { reticulocytes: -1, plaquettes: -1, haptoglobine: 0 },
        enquete: { vgm: 0, myelogramme: 0 },
        retenir: 'Les globules blancs baissent aussi. Myélogramme, puis biopsie de la moelle.',
      },
      {
        id: 'myelodysplasie',
        nom: 'Myélodysplasie',
        coup: 'Des cellules souches abîmées touchent plusieurs lignées.',
        donne: {},
        panne: { taille: 1, meurt: 0.5, cadence: 0.9, difforme: 1, plaquettes: 0.25, hb: 8.5 },
        demandes: [
          ['vgm', 1, 'Elles se divisent mal : les globules sortent grands.'],
          ['reticulocytes', 0, 'La moelle est riche, mais beaucoup de cellules y meurent.'],
          ['plaquettes', -1, 'Elles viennent des mêmes cellules souches.'],
        ],
        etat: { vgm: 1, reticulocytes: 0, plaquettes: -1 },
        enquete: { vitamines: 1, myelogramme: 2 },
        retenir: 'Après 70 ans, B12 et folates normaux : myélogramme avec caryotype.',
      },
    ],

    // Deux causes ensemble. « pour » : les situations que le duo fait progresser.
    duos: [
      {
        id: 'fer-inflammation',
        pour: ['fer', 'inflammation'],
        nom: 'Polyarthrite et règles abondantes',
        coup: 'Peu de fer, et il est enfermé.',
        donne: {},
        panne: {
          reserve: 0.45,
          verrou: true,
          camions: 0.05,
          fer: 0.35,
          taille: -1,
          cadence: 0.4,
          hb: 8,
        },
        demandes: [
          ['ferritine', 0, 'Le manque la baisse, l’inflammation la remonte : elle paraît normale.'],
          ['saturation', -1, 'Dans les deux cas, la transferrine roule à vide.'],
          ['vgm', -1, 'La moelle manque de fer depuis longtemps.'],
          ['reticulocytes', 0, 'Elle n’a pas de quoi répondre.'],
        ],
        etat: { ferritine: 0, saturation: -1, vgm: -1, reticulocytes: 0 },
        retenir: 'La ferritine ne suffit plus : une saturation sous 20 % montre le manque de fer.',
      },
      {
        id: 'fer-b12',
        pour: ['fer', 'b12'],
        nom: 'Estomac retiré il y a dix ans',
        coup: 'Le fer et la B12 passent mal.',
        donne: {},
        panne: {
          reserve: 0.06,
          camions: 0.05,
          fer: 0.35,
          melange: true,
          meurt: 0.4,
          cadence: 0.6,
          hb: 8,
        },
        demandes: [
          ['ferritine', -1, 'Sans acide, le fer s’absorbe mal : la réserve s’est vidée.'],
          ['vgm', 0, 'Des petits globules et des grands : la moyenne paraît normale.'],
          ['reticulocytes', 0, 'Il manque deux matières premières.'],
        ],
        etat: { ferritine: -1, vgm: 0, reticulocytes: 0 },
        retenir: 'Un VGM normal peut cacher deux manques. L’IDR haut trahit des tailles mélangées.',
      },
      {
        id: 'hemolyse-folates',
        pour: ['hemolyse', 'b12'],
        nom: 'Hémolyse chronique sans folates',
        coup: 'La moelle a épuisé ses folates.',
        donne: {},
        panne: {
          epo: 1.8,
          adn: 0.2,
          taille: 1,
          meurt: 0.5,
          cadence: 0.8,
          casse: 'rate',
          hapto: 0,
          bilirubine: 1,
          hb: 6.5,
        },
        demandes: [
          ['haptoglobine', -1, 'Les globules cassent toujours.'],
          ['reticulocytes', 0, 'La moelle voudrait accélérer, mais l’ADN ne se copie plus.'],
          ['vgm', 1, 'Moins de divisions : les globules sortent grands.'],
        ],
        etat: { haptoglobine: -1, reticulocytes: 0, vgm: 1 },
        retenir: 'Drépanocytose, sphérocytose : donner des folates en continu.',
      },
      {
        id: 'hemolyse-parvovirus',
        pour: ['hemolyse', 'erythroblastopenie'],
        nom: 'Drépanocytose et parvovirus B19',
        coup: 'La relève est tuée.',
        donne: {},
        panne: { epo: 1.8, virus: true, casse: 'rate', hapto: 0, bilirubine: 1, hb: 4.5 },
        demandes: [
          ['haptoglobine', -1, 'Les globules drépanocytaires cassent toujours.'],
          ['reticulocytes', -1, 'Ils devraient être nombreux : le virus a tout arrêté.'],
          ['plaquettes', 0, 'Le virus ne touche que la lignée rouge.'],
        ],
        etat: { haptoglobine: -1, reticulocytes: -1, plaquettes: 0 },
        retenir:
          'Hémolyse connue et réticulocytes effondrés : la moelle s’est arrêtée. Transfuser.',
      },
      {
        id: 'evans',
        pour: ['hemolyse'],
        nom: 'Syndrome d’Evans',
        coup: 'Des anticorps visent les globules rouges et les plaquettes.',
        donne: {},
        panne: {
          epo: 1.8,
          cadence: 2,
          casse: 'anticorps',
          hapto: 0,
          bilirubine: 1,
          plaquettes: 0.12,
          hb: 7.5,
        },
        demandes: [
          ['reticulocytes', 1, 'La moelle va bien : elle compense.'],
          ['haptoglobine', -1, 'Les globules rouges cassent.'],
          ['plaquettes', -1, 'Elles aussi sont détruites.'],
        ],
        etat: { reticulocytes: 1, haptoglobine: -1, plaquettes: -1 },
        retenir:
          'Mêmes jauges que la microangiopathie. Mais Coombs positif, et pas de schizocytes.',
      },
      {
        id: 'microangiopathie-fer',
        pour: ['microangiopathie', 'fer'],
        nom: 'Microangiopathie sans fer',
        coup: 'Globules coupés, réserve de fer vide.',
        donne: {},
        panne: {
          epo: 1.8,
          reserve: 0.06,
          camions: 0.05,
          fer: 0.35,
          taille: -1,
          cadence: 0.5,
          casse: 'caillots',
          hapto: 0,
          bilirubine: 0.8,
          plaquettes: 0.12,
          hb: 6.5,
        },
        demandes: [
          ['haptoglobine', -1, 'Les globules cassent.'],
          ['plaquettes', -1, 'Elles sont prises dans les caillots.'],
          ['reticulocytes', 0, 'La moelle voudrait accélérer, mais le fer manque.'],
        ],
        aussi: [['vgm', -1, 'Faute d’hémoglobine, une division de plus.']],
        etat: { haptoglobine: -1, plaquettes: -1, reticulocytes: 0, vgm: -1 },
        retenir: 'Des réticulocytes bas n’excluent pas une hémolyse : l’haptoglobine la montre.',
      },
      {
        id: 'hemorragie-fer',
        pour: ['hemorragie', 'fer'],
        nom: 'Hémorragie d’un vieil ulcère, jour 7',
        coup: 'Il saignait un peu depuis des mois.',
        donne: {},
        panne: {
          epo: 1.8,
          reserve: 0.06,
          camions: 0.05,
          fer: 0.35,
          taille: -1,
          cadence: 0.5,
          pansement: true,
          hb: 6,
        },
        demandes: [
          ['ferritine', -1, 'Chaque goutte perdue emportait du fer.'],
          ['vgm', -1, 'La moelle fabriquait déjà des petits globules.'],
          ['reticulocytes', 0, 'Elle voudrait accélérer, mais le fer manque.'],
          ['haptoglobine', 0, 'Les globules partent entiers.'],
        ],
        etat: { ferritine: -1, vgm: -1, reticulocytes: 0, haptoglobine: 0 },
        retenir: 'Un VGM déjà petit dit que le saignement est ancien. Fer, en plus du geste.',
      },
      {
        id: 'aplasie-hemorragie',
        pour: ['aplasie', 'hemorragie'],
        nom: 'Aplasie et saignement de nez',
        coup: 'Moelle vide, et une fuite.',
        donne: {},
        panne: { epo: 1.8, souches: 0, cadence: 0, fuite: 1, plaquettes: 0.1, hb: 5.5 },
        demandes: [
          ['reticulocytes', -1, 'Le rein commande, mais il n’y a plus personne.'],
          ['plaquettes', -1, 'Voilà pourquoi il saigne.'],
          ['haptoglobine', 0, 'Les globules partent entiers.'],
        ],
        etat: { reticulocytes: -1, plaquettes: -1, haptoglobine: 0 },
        retenir: 'La moelle ne compensera pas : transfuser globules rouges et plaquettes.',
      },
      {
        id: 'thalassemie-fer',
        pour: ['thalassemie', 'fer'],
        nom: 'Thalassémie mineure et règles abondantes',
        coup: 'La globine manque, et le fer aussi.',
        donne: {},
        panne: {
          globine: 0.45,
          reserve: 0.06,
          camions: 0.05,
          fer: 0.35,
          taille: -1,
          cadence: 0.5,
          hb: 8.5,
        },
        demandes: [
          ['ferritine', -1, 'La thalassémie n’y touche pas : ce sont les règles.'],
          ['saturation', -1, 'La réserve est vide.'],
          ['vgm', -1, 'Deux raisons de manquer d’hémoglobine.'],
        ],
        etat: { ferritine: -1, saturation: -1, vgm: -1 },
        retenir: 'Corriger le fer. Si le VGM reste petit : électrophorèse de l’hémoglobine.',
      },
      {
        id: 'rein-hemorragie',
        pour: ['rein', 'hemorragie'],
        nom: 'Insuffisant rénal qui a saigné',
        coup: 'Une perte, et personne pour commander la relève.',
        donne: {},
        panne: { epo: 0.12, cadence: 0.4, pansement: true, hb: 6.5 },
        demandes: [
          ['reticulocytes', 0, 'La moelle est intacte, mais aucun ordre n’arrive.'],
          ['haptoglobine', 0, 'Les globules sont partis entiers.'],
          ['vgm', 0, 'Ils sont bien fabriqués.'],
        ],
        etat: { reticulocytes: 0, haptoglobine: 0, vgm: 0 },
        retenir: 'Sans érythropoïétine, une moelle saine n’accélère pas.',
      },
      {
        id: 'transfusee',
        pour: ['myelodysplasie'],
        nom: 'Myélodysplasie très transfusée',
        coup: 'Chaque poche apporte du fer.',
        donne: {},
        panne: {
          reserve: 1,
          camions: 1,
          taille: 1,
          meurt: 0.5,
          cadence: 0.9,
          difforme: 1,
          plaquettes: 0.25,
          hb: 8,
        },
        demandes: [
          ['ferritine', 1, 'Ce fer ne ressort pas : la réserve déborde.'],
          ['saturation', 1, 'La transferrine est pleine : c’est une vraie surcharge.'],
          ['reticulocytes', 0, 'Le fer ne répare pas les cellules souches.'],
        ],
        aussi: [['plaquettes', -1, 'Elles viennent des mêmes cellules souches.']],
        etat: { ferritine: 1, saturation: 1, reticulocytes: 0, plaquettes: -1 },
        retenir: 'Après 20 poches, ou 1 000 µg/L de ferritine : discuter un chélateur du fer.',
      },
      {
        id: 'fer-traite',
        pour: ['fer'],
        nom: 'Dixième jour de fer',
        coup: 'Le fer avalé arrive enfin à la moelle.',
        donne: {},
        panne: {
          epo: 1.6,
          reserve: 0.12,
          camions: 0.6,
          fer: 0.35,
          taille: -1,
          neufs: true,
          cadence: 1.9,
          hb: 9,
        },
        demandes: [
          ['reticulocytes', 1, 'La première chose qui monte.'],
          ['vgm', -1, 'Les anciens globules, petits, circulent encore.'],
          ['ferritine', -1, 'La réserve se remplit en dernier.'],
        ],
        etat: { reticulocytes: 1, vgm: -1, ferritine: -1 },
        retenir: 'Continuer jusqu’à une ferritine normale : 3 à 6 mois.',
      },
    ],
    // Un pas de marche régulier, comme une chaîne d’usine : marteau, basse courte, cloche claire.
    morceau: {
      id: 'cours-fabrique',
      key: 37,
      scale: [0, 2, 3, 5, 7, 9, 10],
      swing: 0.04,
      kick: 'x... x... x... x.x.',
      snare: '.... x..x .... x...',
      hat: 'x.xx ..x. x.xx .x..',
      bass: { synth: 'square', pattern: '0.0. 3.-. 4.4. 6-5.' },
      arp: 'bell',
      lead: 'triangle',
      bright: 3600,
      chords: [
        [0, 3, 4, 3],
        [0, 6, 3, 4],
      ],
      melodies: [
        '0..2 4... 3..2 0--- 0..2 4... 6..4 3---',
        '7--- 6.4. 3... 4--- 7--- 6.4. 2... 0---',
        '..4. 4.6. 7..6 4--- ..3. 3.4. 6..4 2---',
      ],
    },
  };
})();
