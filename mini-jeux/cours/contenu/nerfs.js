'use strict';

// Cours « Les nerfs » : un fil va du cerveau au muscle, un autre remonte de la peau. Coupé au-dessus de
// la moelle basse, il libère la boucle du réflexe : réflexes vifs, Babinski. Coupé plus bas, il rompt
// cette boucle : réflexe aboli, muscle qui fond. La carte de la faiblesse et de la sensibilité dit le
// reste : un côté, sous un niveau, une bande, les pieds.
//
// Les mots de chaque jauge sont dans « signes », le repos dans « repos ». « Faiblesse » et
// « Sensibilité » ont plus de trois valeurs : le jeu en propose trois. « rares » : les valeurs qui ne
// servent qu’à deux causes ensemble. Une grandeur absente de « etat » reste éteinte : elle varie selon
// le cas. « panne » : ce qui est coupé et ce que le corps montre (nerfs.js, dans le dossier des cours).
//
// Laissés de côté exprès : les traitements au long cours, les causes des polyneuropathies, la
// myasthénie en détail, l’électromyogramme et le vertige, qui sont d’autres idées.
//
// Sources :
// - Voie du haut ou du bas, boucle du réflexe, jonction et muscle : Manuel MSD, Faiblesse musculaire ;
//   Université de Genève, Neuf, syndrome pyramidal (phase flasque, Babinski dès la phase aiguë).
// - Carte de la sensibilité (hémicorps, croisée, niveau, selle, dermatome, chaussettes) : Manuel MSD,
//   Comment évaluer la sensibilité.
// - Choc spinal, Brown-Séquard, artère spinale antérieure, cône terminal, queue de cheval : Manuel MSD,
//   Revue générale des affections de la moelle épinière ; Syndrome de la queue de cheval.
// - Cavité centrale : Manuel MSD, Syringomyélie (hyporéflexie des bras, jambes spastiques).
// - Manque de B12 : Manuel MSD, Dégénérescence subaiguë combinée (achilléens abolis, Babinski).
// - Polyneuropathie (achilléens d’abord), racine, Guillain-Barré : La Revue du praticien, Déficit moteur
//   et/ou sensitif des membres ; Manuel MSD, Syndrome de Guillain-Barré (Miller-Fisher, PIDC).
// - SLA, myasthénie, Lambert-Eaton, myosite : Manuel MSD, articles du même nom.
// - Visage : Manuel MSD, Paralysie du nerf facial (front épargné si la lésion est centrale).
// - Pied tombant, L5 ou nerf fibulaire (inversion) : Florida International University, Foot drop.
// - Lyme : La Revue du praticien, Neurolyme, comment faire le diagnostic, 2019 (réflexes inconstants,
//   donc non demandés).
const cours = (() => {
  // Petits dessins des jauges, dans un cadre de 48 × 20 : un corps couché, la partie touchée en épais.
  const corps =
      'M2 10a3 3 0 1 0 6 0 3 3 0 1 0-6 0M11 7h13v6H11zM12 5l10-3M12 15l10 3M26 8l20-2M26 12l20 2',
    bras = ['M12 5l10-3', 'M12 15l10 3'],
    jambes = ['M26 8l20-2', 'M26 12l20 2'],
    bande = 'M32 12.6l10 1',
    pieds = 'M40 6.6l6-.6M40 13.4l6 .6',
    rond = 'M14.5 10a9.5 9.5 0 1 0 19 0 9.5 9.5 0 1 0-19 0',
    oeil = (x) => `M${x} 9h1.6`,
    fuseau = (r) => `M4 10q20-${r} 40 0q-20 ${r}-40 0`,
    pied = 'M8 2v9q0 5 5 5h21';
  return {
    titre: 'Les nerfs',
    matiere: 'neuro',
    accroche:
      'Coupe un fil entre le cerveau et le muscle, et regarde ce qui s’éteint. Puis trouve où ça coupe et réponds à cinq questions du jeu. Si tu hésites, la bonne réponse s’allume.',
    idee: 'Une seule idée : au-dessus, le réflexe perd son frein ; au-dessous, il perd son fil. Puis la carte de la faiblesse dit à quel étage.',
    rappel: 'Au-dessus ou au-dessous ? Et sur quelle partie du corps ?',
    gauche: 3,
    colonnes: '1fr 1.06fr 1fr',
    colonnesBas: '1fr 1fr 1fr',
    ecart: '8px',
    parPartie: 8,
    puces: { force: '#ff6f6f', sens: '#6fb7ff' },
    carnet: { reflexes: 'Réflexes', force: 'Faiblesse' },
    grandeurs: {
      force: 'Faiblesse',
      sens: 'Sensibilité',
      visage: 'Visage',
      reflexes: 'Réflexes',
      babinski: 'Babinski',
      muscle: 'Muscle',
    },
    // Le nom entier, dans les questions et les corrections.
    longs: { muscle: 'Volume du muscle' },
    separees: ['force', 'sens', 'visage', 'muscle'],
    repos: { force: -1, sens: -1, visage: -1, reflexes: 0, babinski: -1, muscle: -1 },
    rares: { sens: [6], reflexes: [2] },
    signes: {
      force: [
        ['aucune', corps],
        ['un côté', corps, bras[0] + jambes[0]],
        ['2 jambes', corps, jambes.join('')],
        ['4 membres', corps, bras.concat(jambes).join('')],
        ['un territoire', corps, bande],
        ['les pieds', corps, pieds],
        ['les ceintures', corps, 'M12 5l4-1.2M12 15l4 1.2M26 8l6-.6M26 12l6 .6'],
        ['variable', 'M3 10q4-10 8 0t8 0 8 0 8 0 8 0'],
      ],
      sens: [
        ['normale', corps],
        ['un côté', corps, bras[0] + jambes[0] + 'M11 8.5h13'],
        ['un niveau', corps, `${jambes.join('')}M19 7v6M23 7v6`],
        ['en selle', corps, 'M25 7v6M27 8l3-.3M27 12l3 .3'],
        ['un territoire', corps, bande],
        ['chaussettes', corps, `${pieds}M35 7l5-.5M35 13l5 .5`],
        ['croisée', corps, 'M26 12l20 2M13 8l8 4M21 8l-8 4'],
        ['en pèlerine', corps, `${bras.join('')}M12 7v6M15 7v6`],
      ],
      visage: [
        ['épargné', `${rond}M18.5 5.5h4M25.5 5.5h4${oeil(20)}${oeil(26.4)}M20 14q4 2.5 8 0`],
        ['le bas', `${rond}M18.5 5.5h4M25.5 5.5h4${oeil(20)}${oeil(26.4)}`, 'M20 13q4 .5 8 3'],
        ['tout un côté', `${rond}M18.5 5.5h4${oeil(20)}`, 'M20 13q4 .5 8 3M26 8.6h2.4M26 5h3'],
      ],
      reflexes: [
        ['abolis', 'M4 14h40'],
        ['normaux', 'M4 15h14q6-10 12 0h14'],
        ['vifs', 'M4 16h3l5-13 5 13 5-13 5 13 5-10 5 10h7'],
        ['abolis / vifs', 'M4 16h16l4-13 4 13 4-13 4 13h8M20 2v3M20 8v3'],
      ],
      babinski: [['absent', `${pied}q5 0 8 2`], ['présent', `${pied}q4-2 6-12`], null],
      muscle: [
        ['intact', fuseau(17)],
        ['fond', fuseau(6)],
        ['tressaille', `${fuseau(7)}M12 2l2 3M24 1v3M36 2l-2 3M12 18l2-3M24 19v-3M36 18l-2-3`],
      ],
    },
    situations: [
      {
        id: 'moelle',
        nom: 'Métastase en T8',
        coup: 'Elle comprime la moelle, au milieu du dos.',
        donne: {},
        panne: {
          coupes: ['t8'],
          reflexe: 1,
          orteil: 1,
          faible: ['cuisse', 'jambe', 'pied'],
          sourd: { niveau: 0.42 },
        },
        demandes: [
          ['force', 1, 'Les fils des bras sont déjà sortis, plus haut.'],
          ['reflexes', 1, 'La boucle du réflexe marche encore, mais le cerveau ne la freine plus.'],
          ['sens', 1, 'Tout ce qui remonte d’en dessous s’arrête là.'],
        ],
        aussi: [
          ['babinski', 0, 'La voie qui retient l’orteil est coupée.'],
          ['muscle', -1, 'Son neurone, sous la lésion, le nourrit toujours.'],
          ['visage', -1, 'Ses fils ne passent pas par la moelle.'],
        ],
        etat: { force: 1, sens: 1, visage: -1, reflexes: 1, babinski: 0, muscle: -1 },
        retenir:
          'Niveau sensitif, jambes raides, vessie bloquée : IRM de tout le rachis, en urgence.',
      },
      {
        id: 'queue',
        nom: 'Énorme hernie L4-L5',
        coup: 'Elle écrase les racines, sous la fin de la moelle.',
        donne: {},
        panne: {
          coupes: ['queue'],
          reflexe: -1,
          faible: ['jambe', 'pied'],
          sourd: { selle: true },
        },
        demandes: [
          ['reflexes', -1, 'La boucle passe par ces racines : elle est coupée.'],
          ['babinski', -1, 'La moelle finit vers L1 : elle n’est pas touchée.'],
          ['sens', 2, 'Les racines sacrées viennent du périnée.'],
        ],
        aussi: [
          ['force', 1, 'Plusieurs racines, des deux côtés.'],
          ['visage', -1, 'La panne est bien plus bas.'],
        ],
        etat: { force: 1, sens: 2, visage: -1, reflexes: -1, babinski: -1 },
        retenir: 'Queue de cheval : toucher rectal, IRM lombaire et chirurgien, en urgence.',
      },
      {
        id: 'avc',
        nom: 'AVC sylvien, à un mois',
        coup: 'Le cortex gauche ne commande plus.',
        donne: {},
        panne: {
          coupes: ['cortex'],
          reflexe: 1,
          orteil: 1,
          cote: 'D',
          faible: ['epaule', 'bras', 'avant', 'main', 'cuisse', 'jambe', 'pied'],
          sourd: { cote: 'D' },
          visage: 'bas',
        },
        demandes: [
          [
            'force',
            0,
            'Les fils se croisent au bas du tronc cérébral : tout le côté droit faiblit.',
          ],
          ['visage', 0, 'Le front, lui, reçoit des ordres des deux moitiés du cerveau.'],
          ['reflexes', 1, 'Plus de frein. Les premiers jours, ils peuvent manquer.'],
        ],
        aussi: [
          ['babinski', 0, 'La voie qui retient l’orteil est coupée.'],
          ['sens', 0, 'Le cortex qui sent est juste à côté de celui qui commande.'],
          ['muscle', -1, 'Son neurone, dans la moelle, est intact.'],
        ],
        etat: { force: 0, sens: 0, visage: 0, reflexes: 1, babinski: 0, muscle: -1 },
        retenir: 'Aphasie, négligence ou hémianopsie : c’est un hémisphère. Début brutal : le 15.',
      },
      {
        id: 'facial',
        nom: 'Paralysie faciale a frigore',
        coup: 'Le nerf facial gonfle dans son canal osseux.',
        donne: {},
        panne: { coupes: ['facial'], cote: 'G', visage: 'tout' },
        demandes: [
          ['visage', 1, 'Tout le nerf est pris : front lisse, œil qui ne ferme plus.'],
          ['force', -1, 'Les fils des membres passent ailleurs.'],
          ['reflexes', 0, 'La moelle et le cerveau sont intacts.'],
        ],
        aussi: [
          ['babinski', -1, 'Rien n’est coupé au-dessus de la moelle.'],
          ['sens', -1, 'La sensibilité du visage passe par un autre nerf, le V.'],
        ],
        etat: { force: -1, sens: -1, visage: 1, reflexes: 0, babinski: -1 },
        retenir: 'Front lisse : c’est le nerf. Protéger l’œil, corticoïdes dans les 72 heures.',
      },
      {
        id: 'racine',
        nom: 'Hernie L5-S1',
        coup: 'Elle pince une seule racine, S1.',
        donne: {},
        panne: {
          coupes: ['racine'],
          reflexe: -1,
          cote: 'G',
          faible: ['jambe'],
          sourd: { bande: true, cote: 'G' },
        },
        demandes: [
          ['force', 3, 'Une seule racine : la pointe du pied faiblit, d’un seul côté.'],
          ['reflexes', -1, 'L’achilléen passe par S1. Les autres restent normaux.'],
          ['sens', 3, 'Une bande : l’arrière de la jambe, jusqu’au bord externe du pied.'],
        ],
        aussi: [
          ['babinski', -1, 'La moelle est intacte.'],
          ['visage', -1, 'La panne est bien plus bas.'],
        ],
        etat: { force: 3, sens: 3, visage: -1, reflexes: -1, babinski: -1 },
        retenir: 'Vessie bloquée, force sous 3/5 ou morphine inefficace : avis chirurgical urgent.',
      },
      {
        id: 'polyneuro',
        nom: 'Diabète ancien',
        coup: 'Les fibres les plus longues s’abîment les premières.',
        donne: {},
        panne: {
          coupes: ['bout'],
          reflexe: -1,
          fonte: 0.5,
          faible: ['pied'],
          sourd: { chaussettes: true },
        },
        demandes: [
          [
            'sens',
            4,
            'Les plus longues vont aux pieds. Les mains suivent quand ça atteint les genoux.',
          ],
          ['reflexes', -1, 'L’achilléen a la boucle la plus longue : il part le premier.'],
          ['force', 4, 'Plus tard, et par le bout aussi.'],
        ],
        aussi: [
          ['babinski', -1, 'La moelle est intacte.'],
          ['muscle', 0, 'Un muscle qui perd son nerf fond en quelques semaines.'],
          ['visage', -1, 'Ses nerfs sont courts.'],
        ],
        etat: { force: 4, sens: 4, visage: -1, reflexes: -1, babinski: -1, muscle: 0 },
        retenir: 'Polyneuropathie : symétrique, par le bout. Forme typique : pas besoin d’ENMG.',
      },
      {
        id: 'myasthenie',
        nom: 'Myasthénie',
        coup: 'Le nerf va bien, mais le muscle reçoit mal son message.',
        donne: {},
        panne: {
          coupes: ['jonction'],
          fatigue: true,
          faible: ['epaule', 'bras', 'cuisse'],
          visage: 'paupieres',
        },
        demandes: [
          ['force', 6, 'L’effort épuise la jonction, le repos la recharge.'],
          ['reflexes', 0, 'Un seul message passe encore.'],
          ['sens', -1, 'Cette jonction ne transmet que des ordres.'],
        ],
        aussi: [
          ['babinski', -1, 'La moelle est intacte.'],
          ['muscle', -1, 'Son nerf le nourrit toujours.'],
        ],
        etat: { force: 6, sens: -1, reflexes: 0, babinski: -1, muscle: -1 },
        retenir: 'Paupières et vision double, pires le soir. Fausses routes : réanimation.',
      },
      {
        id: 'sla',
        nom: 'SLA (maladie de Charcot)',
        coup: 'Les deux neurones de la commande meurent.',
        donne: {},
        panne: {
          coupes: ['corne', 'voie'],
          reflexe: 1,
          orteil: 1,
          fonte: 0.7,
          tressaille: true,
          faible: ['mainG', 'avantG', 'mainD', 'piedG'],
        },
        demandes: [
          ['muscle', 1, 'Avant de mourir, le second neurone décharge ; puis le muscle fond.'],
          ['reflexes', 1, 'Le premier neurone, qui freinait, meurt aussi.'],
          ['sens', -1, 'Les fils de la sensibilité sont épargnés.'],
        ],
        etat: { sens: -1, reflexes: 1, muscle: 1 },
        retenir:
          'Muscles qui fondent et réflexes vifs, sans fourmillements : les deux étages, donc SLA.',
      },
      {
        id: 'cervicale',
        nom: 'Moelle comprimée en C5',
        coup: 'L’arthrose du cou l’écrase peu à peu.',
        donne: {},
        panne: {
          coupes: ['c5'],
          reflexe: 1,
          orteil: 1,
          faible: ['bras', 'avant', 'main', 'cuisse', 'jambe', 'pied'],
          sourd: { niveau: 0.04, bras: true },
        },
        demandes: [
          ['force', 2, 'Les fils des bras et ceux des jambes passent par là.'],
          ['visage', -1, 'Ses fils sortent plus haut, du tronc cérébral.'],
          ['reflexes', 1, 'Sous la lésion, plus rien ne les freine.'],
        ],
        aussi: [
          ['babinski', 0, 'La voie qui retient l’orteil est coupée.'],
          ['sens', 1, 'Tout ce qui remonte d’en dessous s’arrête là.'],
        ],
        etat: { force: 2, sens: 1, visage: -1, reflexes: 1, babinski: 0 },
        retenir:
          'Quatre membres, visage indemne : le cou. Au-dessus de C4, le diaphragme s’arrête.',
      },
      {
        id: 'gbs',
        nom: 'Guillain-Barré, jour 5',
        coup: 'Après une diarrhée, la gaine des nerfs est attaquée.',
        donne: {},
        panne: {
          coupes: [],
          gaine: 1,
          reflexe: -1,
          faible: ['bras', 'avant', 'main', 'cuisse', 'jambe', 'pied'],
        },
        demandes: [
          ['force', 2, 'Racines et nerfs partout : ça monte des jambes aux bras.'],
          ['reflexes', -1, 'Sans gaine, le message se perd dans la boucle.'],
          ['babinski', -1, 'Le cerveau et la moelle sont intacts.'],
        ],
        aussi: [['muscle', -1, 'Il lui faut des semaines pour fondre.']],
        etat: { force: 2, reflexes: -1, babinski: -1, muscle: -1 },
        retenir:
          'Protéines hautes, peu de cellules dans le LCR. Au lit, mesurer la capacité vitale.',
      },
      {
        id: 'fibulaire',
        nom: 'Nerf fibulaire écrasé',
        coup: 'Au genou, après des heures jambes croisées.',
        donne: {},
        panne: {
          coupes: ['fibulaire'],
          cote: 'G',
          faible: ['pied'],
          sourd: { dos: true, cote: 'G' },
          pied: 'tombe',
        },
        demandes: [
          ['force', 3, 'Le pied tombe, mais il tourne encore en dedans.'],
          ['reflexes', 0, 'Ni le rotulien ni l’achilléen ne passent par ce nerf.'],
          ['sens', 3, 'Le côté de la jambe et le dos du pied, rien d’autre.'],
        ],
        aussi: [
          ['babinski', -1, 'La moelle est intacte.'],
          ['visage', -1, 'La panne est bien plus bas.'],
        ],
        etat: { force: 3, sens: 3, visage: -1, reflexes: 0, babinski: -1 },
        retenir: 'Si le pied ne tourne plus en dedans, la panne est plus haut : racine L5.',
      },
      {
        id: 'myosite',
        nom: 'Dermatomyosite',
        coup: 'Le muscle lui-même est enflammé.',
        donne: {},
        panne: { coupes: ['muscle'], faible: ['epaule', 'bras', 'cuisse'] },
        demandes: [
          ['force', 5, 'Se lever d’une chaise, lever les bras : les gros muscles d’abord.'],
          ['sens', -1, 'Aucun nerf n’est touché.'],
          ['reflexes', 0, 'La boucle est entière.'],
        ],
        aussi: [
          ['babinski', -1, 'La moelle est intacte.'],
          ['visage', -1, 'Ses muscles sont épargnés.'],
        ],
        etat: { force: 5, sens: -1, visage: -1, reflexes: 0, babinski: -1 },
        retenir: 'CPK hautes. Paupières violettes : dermatomyosite, chercher un cancer.',
      },
      {
        id: 'protuberance',
        nom: 'Infarctus de la protubérance',
        coup: 'À un mois. À droite, là où naît le nerf facial.',
        donne: {},
        panne: {
          coupes: ['pont'],
          reflexe: 1,
          orteil: 1,
          cote: 'G',
          faible: ['epaule', 'bras', 'avant', 'main', 'cuisse', 'jambe', 'pied'],
          visage: 'tout',
          visageCote: 'D',
        },
        demandes: [
          ['visage', 1, 'Le nerf est touché à sa naissance, à droite : front compris.'],
          ['force', 0, 'Les fils du corps croisent plus bas : c’est le côté gauche qui faiblit.'],
          ['reflexes', 1, 'Du côté faible, plus de frein.'],
        ],
        aussi: [
          ['babinski', 0, 'La voie qui retient l’orteil est coupée.'],
          ['muscle', -1, 'Celui des membres garde son neurone, dans la moelle.'],
        ],
        etat: { force: 0, visage: 1, reflexes: 1, babinski: 0, muscle: -1 },
        retenir: 'Visage d’un côté, corps de l’autre : syndrome alterne, donc tronc cérébral.',
      },
      {
        id: 'hemimoelle',
        nom: 'Plaie de la moelle, à un mois',
        coup: 'Seule la moitié droite est coupée, dans le dos.',
        donne: {},
        panne: {
          coupes: ['hemi'],
          reflexe: 1,
          orteil: 1,
          cote: 'D',
          faible: ['cuisse', 'jambe', 'pied'],
          sourd: { niveau: 0.42, cote: 'G' },
        },
        demandes: [
          ['force', 0, 'Les fils de la commande ont déjà croisé : même côté que la plaie.'],
          ['sens', 5, 'Chaud et douleur croisent en entrant dans la moelle : côté opposé.'],
          ['reflexes', 1, 'Du côté de la plaie, plus de frein.'],
        ],
        aussi: [
          ['babinski', 0, 'La voie qui retient l’orteil est coupée.'],
          ['visage', -1, 'Ses fils ne passent pas par la moelle.'],
          ['muscle', -1, 'Son neurone, sous la plaie, est intact.'],
        ],
        etat: { force: 0, sens: 5, visage: -1, reflexes: 1, babinski: 0, muscle: -1 },
        retenir: 'Brown-Séquard : force et vibration du même côté, chaud et douleur de l’autre.',
      },
      {
        id: 'carpien',
        nom: 'Canal carpien ancien',
        coup: 'Le nerf médian est serré au poignet.',
        donne: {},
        panne: {
          coupes: ['poignet'],
          cote: 'G',
          faible: ['main'],
          sourd: { main: true, cote: 'G' },
          fonteMain: true,
        },
        demandes: [
          ['sens', 3, 'Pouce, index, majeur : les doigts du médian, la nuit d’abord.'],
          ['muscle', 0, 'Le relief du pouce se creuse : c’est le stade de la chirurgie.'],
          ['reflexes', 0, 'Aucun réflexe testé ne passe par le poignet.'],
        ],
        aussi: [
          ['force', 3, 'Le pouce n’atteint plus l’auriculaire.'],
          ['babinski', -1, 'La moelle est intacte.'],
          ['visage', -1, 'La panne est bien plus bas.'],
        ],
        etat: { force: 3, sens: 3, visage: -1, reflexes: 0, babinski: -1, muscle: 0 },
        retenir:
          'L’auriculaire est épargné. S’il fourmille, c’est le nerf ulnaire, souvent au coude.',
      },
    ],
    duos: [
      {
        id: 'cone',
        pour: ['moelle', 'queue'],
        nom: 'Fracture de L1',
        coup: 'Elle touche le bout de la moelle et les premières racines.',
        donne: {},
        panne: {
          coupes: ['cone', 'queue'],
          reflexe: -1,
          orteil: 1,
          faible: ['jambe', 'pied'],
          sourd: { selle: true },
        },
        demandes: [
          ['reflexes', -1, 'Les achilléens passent par les racines écrasées.'],
          ['babinski', 0, 'Le bout de la moelle est pris aussi.'],
          ['sens', 2, 'C’est de là que partent les racines du périnée.'],
          ['force', 1, 'Les fils des bras sont sortis bien plus haut.'],
        ],
        etat: { force: 1, sens: 2, reflexes: -1, babinski: 0 },
        retenir:
          'Un Babinski avec des réflexes abolis : cône terminal, pas seulement queue de cheval.',
      },
      {
        id: 'choc',
        pour: ['moelle'],
        nom: 'Accident, il y a une heure',
        coup: 'Moelle coupée en T8. Les jambes sont molles.',
        donne: { reflexes: -1 },
        panne: {
          coupes: ['t8'],
          reflexe: -1,
          faible: ['cuisse', 'jambe', 'pied'],
          sourd: { niveau: 0.42 },
        },
        demandes: [
          ['sens', 1, 'Un niveau net sur le tronc : c’est la moelle, même si tout est mou.'],
          ['force', 1, 'Les fils des bras sont sortis plus haut.'],
          ['muscle', -1, 'Son neurone est intact.'],
          ['visage', -1, 'Ses fils ne passent pas par la moelle.'],
        ],
        etat: { force: 1, sens: 1, visage: -1, reflexes: -1, muscle: -1 },
        retenir: 'Choc spinal : la moelle sidérée se tait, puis les réflexes deviennent vifs.',
      },
      {
        id: 'avc-heure',
        pour: ['avc'],
        nom: 'Hémiplégie, première heure',
        coup: 'Le bras et la jambe droits sont tout mous.',
        donne: { reflexes: -1 },
        panne: {
          coupes: ['cortex'],
          reflexe: -1,
          orteil: 1,
          cote: 'D',
          faible: ['epaule', 'bras', 'avant', 'main', 'cuisse', 'jambe', 'pied'],
          visage: 'bas',
        },
        demandes: [
          ['visage', 0, 'Front épargné : la panne est dans le cerveau.'],
          ['babinski', 0, 'Il peut être là avant que les réflexes deviennent vifs.'],
          ['force', 0, 'Tout un côté, visage compris.'],
          ['muscle', -1, 'Il est mou, mais son neurone est intact.'],
        ],
        etat: { force: 0, visage: 0, reflexes: -1, babinski: 0, muscle: -1 },
        retenir: 'Mou au début, raide ensuite. Glycémie au doigt, puis IRM sans attendre.',
      },
      {
        id: 'c7',
        pour: ['cervicale', 'racine'],
        nom: 'Arthrose du cou, en C7',
        coup: 'Elle pince la racine C7, et la moelle au même étage.',
        donne: {},
        panne: {
          coupes: ['c7', 'racineBras'],
          reflexe: 1,
          orteil: 1,
          faible: ['avant', 'main', 'cuisse', 'jambe', 'pied'],
        },
        demandes: [
          ['reflexes', 2, 'Triceps aboli par la racine. Jambes vives, sous la lésion.'],
          ['babinski', 0, 'La moelle est touchée.'],
          ['force', 2, 'La racine pour les bras, la moelle pour les jambes.'],
          ['visage', -1, 'Ses fils sortent plus haut.'],
        ],
        etat: { force: 2, visage: -1, reflexes: 2, babinski: 0 },
        retenir: 'Le réflexe aboli donne l’étage. Les réflexes vifs commencent juste au-dessous.',
      },
      {
        id: 'b12',
        pour: ['polyneuro', 'moelle'],
        nom: 'Manque de vitamine B12',
        coup: 'Les nerfs longs et la moelle souffrent ensemble.',
        donne: {},
        panne: { coupes: ['bout', 't8'], reflexe: -1, orteil: 1, sourd: { chaussettes: true } },
        demandes: [
          ['babinski', 0, 'La moelle est touchée.'],
          ['reflexes', 2, 'Achilléens abolis par les nerfs, rotuliens vifs par la moelle.'],
          ['sens', 4, 'La vibration et la position des pieds se perdent les premières.'],
          ['visage', -1, 'Ses nerfs sont courts.'],
        ],
        etat: { sens: 4, visage: -1, reflexes: 2, babinski: 0 },
        retenir: 'Sclérose combinée : un Babinski sans réflexe achilléen. Gros globules rouges.',
      },
      {
        id: 'l5',
        pour: ['racine', 'fibulaire'],
        nom: 'Hernie L4-L5, racine L5',
        coup: 'Le pied tombe et ne tourne plus en dedans.',
        donne: {},
        panne: {
          coupes: ['l5'],
          cote: 'G',
          faible: ['pied'],
          sourd: { dos: true, cote: 'G' },
          pied: 'tombe',
        },
        demandes: [
          ['reflexes', 0, 'Le rotulien passe par L4, l’achilléen par S1.'],
          ['sens', 3, 'Une bande : du côté de la jambe jusqu’au gros orteil.'],
          ['force', 3, 'Une seule racine : les releveurs, et le muscle qui tourne le pied.'],
          ['babinski', -1, 'La moelle est intacte.'],
        ],
        etat: { force: 3, sens: 3, reflexes: 0, babinski: -1 },
        retenir:
          'Pied tombant : teste-le vers l’intérieur. Faible, racine L5 ; fort, nerf fibulaire.',
      },
      {
        id: 'main-sla',
        pour: ['sla', 'carpien'],
        nom: 'Canal carpien opéré pour rien',
        coup: 'La main continue de fondre, et l’autre commence.',
        donne: {},
        panne: {
          coupes: ['corne', 'voie'],
          reflexe: 1,
          orteil: 1,
          fonte: 0.7,
          tressaille: true,
          faible: ['mainG', 'avantG', 'mainD'],
        },
        demandes: [
          ['sens', -1, 'Un nerf coincé aurait donné des fourmillements.'],
          ['reflexes', 1, 'Le premier neurone, qui freinait, est pris aussi.'],
          ['muscle', 1, 'Le second neurone décharge avant de mourir.'],
        ],
        etat: { sens: -1, reflexes: 1, muscle: 1 },
        retenir: 'Une main qui fond sans trouble sensitif, avec des réflexes vifs : SLA débutante.',
      },
      {
        id: 'lyme',
        pour: ['facial', 'racine'],
        nom: 'Après une piqûre de tique',
        coup: 'La bactérie enflamme une racine et le nerf facial.',
        donne: {},
        panne: {
          coupes: ['facial', 'racine'],
          cote: 'G',
          faible: ['jambe'],
          sourd: { bande: true, cote: 'G' },
          visage: 'tout',
        },
        demandes: [
          ['visage', 1, 'C’est le nerf lui-même : front compris.'],
          ['sens', 3, 'Une bande douloureuse, pire la nuit : une racine.'],
          ['force', 3, 'Les muscles de cette racine, pas davantage.'],
          ['babinski', -1, 'Le cerveau et la moelle sont intacts.'],
        ],
        etat: { force: 3, sens: 3, visage: 1, babinski: -1 },
        retenir: 'Méningoradiculite de Lyme : la paralysie faciale peut être des deux côtés.',
      },
      {
        id: 'sep',
        pour: ['protuberance', 'moelle'],
        nom: 'Sclérose en plaques',
        coup: 'Une plaque dans la protubérance, une autre dans le dos.',
        donne: {},
        panne: {
          coupes: ['noyau', 't8'],
          reflexe: 1,
          orteil: 1,
          faible: ['cuisse', 'jambe', 'pied'],
          sourd: { niveau: 0.42 },
          visage: 'tout',
          visageCote: 'D',
        },
        demandes: [
          ['visage', 1, 'La plaque du haut touche le nerf facial à sa naissance.'],
          ['sens', 1, 'La plaque du dos arrête tout ce qui remonte.'],
          ['reflexes', 1, 'Au-dessous, plus rien ne les freine.'],
          ['babinski', 0, 'La voie qui retient l’orteil est abîmée.'],
        ],
        etat: { sens: 1, visage: 1, reflexes: 1, babinski: 0 },
        retenir:
          'Deux étages à la fois : une seule lésion ne suffit pas. IRM du cerveau et de la moelle.',
      },
      {
        id: 'syringo',
        pour: ['hemimoelle', 'cervicale'],
        nom: 'Cavité au centre de la moelle',
        coup: 'Dans le cou, elle s’élargit peu à peu.',
        donne: {},
        panne: {
          coupes: ['cavite'],
          reflexe: 1,
          orteil: 1,
          faible: ['main', 'avant'],
          sourd: { pelerine: true },
        },
        demandes: [
          [
            'sens',
            6,
            'Chaud et douleur croisent au centre, à cet étage : épaules et bras seulement.',
          ],
          ['reflexes', 2, 'Abolis aux bras, à l’étage de la cavité. Vifs aux jambes.'],
          ['visage', -1, 'Ses fils sortent plus haut.'],
        ],
        etat: { sens: 6, visage: -1, reflexes: 2 },
        retenir:
          'Syringomyélie : il se brûle les mains sans rien sentir, mais le toucher est gardé.',
      },
      {
        id: 'spinale',
        pour: ['hemimoelle', 'moelle'],
        nom: 'Aorte opérée, il y a un mois',
        coup: 'L’artère du devant de la moelle s’est bouchée.',
        donne: {},
        panne: {
          coupes: ['t8'],
          reflexe: 1,
          orteil: 1,
          faible: ['cuisse', 'jambe', 'pied'],
          sourd: { niveau: 0.42 },
        },
        demandes: [
          ['sens', 1, 'Chaud et douleur seulement : l’arrière de la moelle garde la vibration.'],
          ['force', 1, 'Les fils des bras sont sortis plus haut.'],
          ['reflexes', 1, 'Au début, ils étaient absents. Puis le frein a manqué.'],
          ['babinski', 0, 'La voie qui retient l’orteil est coupée.'],
        ],
        etat: { force: 1, sens: 1, reflexes: 1, babinski: 0 },
        retenir: 'Infarctus de la moelle : paraplégie brutale, sens de la vibration épargné.',
      },
      {
        id: 'fisher',
        pour: ['gbs', 'myasthenie'],
        nom: 'Yeux figés, marche ivre',
        coup: 'En trois jours, après une diarrhée.',
        donne: {},
        panne: { coupes: [], gaine: 0.6, reflexe: -1, visage: 'paupieres' },
        demandes: [
          ['reflexes', -1, 'Ce sont les nerfs, pas la jonction : la boucle ne répond plus.'],
          ['force', -1, 'Les bras et les jambes gardent leur force.'],
          ['babinski', -1, 'Le cerveau et la moelle sont intacts.'],
        ],
        etat: { force: -1, reflexes: -1, babinski: -1 },
        retenir:
          'Miller-Fisher, cousin du Guillain-Barré. Dans la myasthénie, les réflexes restent.',
      },
      {
        id: 'pidc',
        pour: ['gbs', 'polyneuro'],
        nom: 'Trois mois d’aggravation',
        coup: 'Cela ressemble à un Guillain-Barré qui ne s’arrête pas.',
        donne: {},
        panne: {
          coupes: [],
          gaine: 1,
          reflexe: -1,
          faible: ['epaule', 'bras', 'avant', 'main', 'cuisse', 'jambe', 'pied'],
        },
        demandes: [
          ['force', 2, 'Au-dessus des genoux aussi : ce ne sont pas que les fibres longues.'],
          ['reflexes', -1, 'Sans gaine, le message se perd dans la boucle.'],
          ['babinski', -1, 'Le cerveau et la moelle sont intacts.'],
        ],
        etat: { force: 2, reflexes: -1, babinski: -1 },
        retenir:
          'Au-delà de 8 semaines : PIDC. Elle répond aux corticoïdes, pas le Guillain-Barré.',
      },
      {
        id: 'lambert',
        pour: ['myasthenie', 'myosite'],
        nom: 'Fumeur qui peine à se lever',
        coup: 'Après quelques efforts, la force revient un peu.',
        donne: {},
        panne: {
          coupes: ['jonction'],
          reflexe: -1,
          faible: ['epaule', 'bras', 'cuisse'],
        },
        demandes: [
          ['force', 5, 'Les cuisses d’abord, comme dans une maladie du muscle.'],
          ['reflexes', -1, 'Le nerf libère trop peu de messager. L’effort en remet.'],
          ['sens', -1, 'Cette jonction ne transmet que des ordres.'],
        ],
        etat: { force: 5, sens: -1, reflexes: -1 },
        retenir:
          'Lambert-Eaton : scanner du thorax, à la recherche d’un cancer à petites cellules.',
      },
    ],
    // Un message qui court le long d’un fil : arpège régulier, basse en écho, un peu de suspens.
    morceau: {
      id: 'cours-nerfs',
      key: 44,
      scale: [0, 2, 3, 5, 7, 9, 10],
      swing: 0.02,
      kick: 'x... .... x..x ....',
      snare: '.... x... .... x..x',
      hat: 'x.x. xx.x x.x. x.xx',
      bass: { synth: 'sine', pattern: '0-.0 ..0. 4-.4 ..3.' },
      arp: 'bell',
      lead: 'piano',
      bright: 3600,
      chords: [
        [0, 3, 6, 4],
        [0, 6, 3, 3],
      ],
      melodies: [
        '0.2. 4.6. 7--. 6.4. 5.3. 2.4. 0--- ....',
        '7.6. 4... 5.4. 2--- 4.2. 0... 2.3. 4---',
        '..4. 5.7. 9--- 7.5. ..4. 2.0. 3--- 2...',
      ],
    },
  };
})();
