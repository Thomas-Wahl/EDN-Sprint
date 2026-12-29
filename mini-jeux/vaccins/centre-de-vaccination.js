'use strict';

{
  const $ = (id) => document.getElementById(id);
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Les patients ----------
  // Sources : calendrier des vaccinations 2026, HAS (rattrapage 2020, rage 2018), HCSP 2013 (tétanos), DGS-Urgent 2025-08 (rougeole),
  // Institut Pasteur (Guyane), INRS (métiers), Vidal Recos (varicelle),
  // et les fiches relues de la banque du jeu.
  // Consultation : v = [vaccin, genre, réponse, raison, doses manquantes]. Réponses : oui (faire), non (pas indiqué), ci (contre-indiqué).
  // Urgences : r = vaccin, ig (immunoglobulines), deux ou rien ; « dits » : variantes [énoncé, âge], tirées au hasard.
  const grossesse = 'Vaccin vivant : interdit pendant la grossesse.';
  const immuno = 'Vaccin vivant : interdit en cas d’immunodépression sévère.';
  // Urgences : les produits en cause, nommés sur les boutons et dans chaque réponse. Contre le méningocoque, les immunoglobulines ne servent à rien : elles restent proposées pour ne pas donner d’indice.
  const tetanos = { vaccin: 'dTcaP', ig: 'antitétaniques' },
    rougeole = { vaccin: 'ROR', ig: 'polyvalentes' },
    varicelle = { vaccin: 'varicelle', ig: 'anti-VZV' };
  const hepatite = { vaccin: 'hépatite B', ig: 'anti-HBs' },
    rage = { vaccin: 'antirabique', ig: 'antirabiques' },
    meningocoque = { vaccin: 'méningocoques ACWY', ig: 'polyvalentes' };
  const cas = {
    // Cas particuliers
    g24: {
      dit: 'Enceinte de 24 SA, en octobre',
      corps: { a: 30, ventre: 1 },
      v: [
        ['dTcaP', 'vaccin', 'oui', 'À chaque grossesse, entre 20 et 36 SA.'],
        ['Grippe injectable', 'vaccin', 'oui', 'En saison, à tout moment de la grossesse.'],
        ['VRS', 'vaccin', 'non', 'Trop tôt : entre 32 et 36 SA.'],
        ['ROR', 'vivant', 'ci', grossesse],
        ['Varicelle', 'vivant', 'ci', grossesse],
      ],
    },
    post: {
      dit: 'A accouché hier, allaite, non immunisée contre la rubéole',
      corps: { a: 30 },
      v: [
        [
          'ROR',
          'vivant',
          'oui',
          'Avant la sortie, même en allaitant. Pas de nouvelle grossesse pendant un mois.',
        ],
        ['VRS', 'vaccin', 'non', 'Pendant la grossesse, entre 32 et 36 SA.'],
        ['BCG', 'vivant', 'non', 'Réservé aux enfants à risque élevé, jusqu’à 15 ans.'],
      ],
    },
    vih350: {
      dit: 'VIH, CD4 à 350, non immunisé contre la rougeole',
      corps: { a: 35 },
      v: [
        ['ROR', 'vivant', 'oui', 'Possible au-dessus de 200 CD4/mm³.'],
        ['Pneumocoque', 'vaccin', 'oui', 'Recommandé quel que soit le taux de CD4.'],
        ['Hépatite B', 'vaccin', 'oui', 'Recommandée quel que soit le taux de CD4.'],
        ['BCG', 'vivant', 'ci', 'Interdit en cas de VIH, quel que soit le taux de CD4.'],
      ],
    },
    vih120: {
      dit: 'VIH, CD4 à 120, en automne',
      corps: { a: 35 },
      v: [
        ['ROR', 'vivant', 'ci', 'Vivant : interdit sous 200 CD4/mm³.'],
        ['Fièvre jaune', 'vivant', 'ci', 'Vivant : interdit sous 200 CD4/mm³.'],
        ['Pneumocoque', 'vaccin', 'oui', 'Recommandé quel que soit le taux de CD4.'],
        ['Grippe injectable', 'vaccin', 'oui', 'Chaque automne, quel que soit le taux de CD4.'],
      ],
    },
    greffe: {
      dit: '40 ans, greffé du rein, en automne',
      corps: { a: 40 },
      v: [
        ['Zona', 'vaccin', 'oui', 'Dès 18 ans en cas d’immunodépression, sinon 65 ans.'],
        ['Pneumocoque', 'vaccin', 'oui', 'Recommandé en cas d’immunodépression.'],
        ['Grippe injectable', 'vaccin', 'oui', 'Chaque automne en cas d’immunodépression.'],
        ['Varicelle', 'vivant', 'ci', immuno],
        ['Fièvre jaune', 'vivant', 'ci', immuno],
      ],
    },
    prema: {
      dit: 'Né à 32 SA, âgé de 2 mois',
      corps: { a: 0.1 },
      v: [
        ['Hexavalent', 'vaccin', 'oui', 'À l’âge réel, pas à l’âge corrigé.'],
        [
          'Pneumocoque',
          'vaccin',
          'oui',
          'À 2, 3, 4 et 11 mois : une dose de plus que l’enfant né à terme.',
        ],
        ['Méningocoque B', 'vaccin', 'non', 'Pas avant 3 mois.'],
        ['ROR', 'vivant', 'non', 'Pas avant 12 mois.'],
      ],
    },
    oeuf: {
      dit: '12 mois, enrhumé, urticaire à l’œuf',
      corps: { a: 1 },
      v: [
        ['ROR', 'vivant', 'oui', 'Ni le rhume ni l’allergie à l’œuf ne le contre-indiquent.'],
        ['Méningocoque B', 'vaccin', 'oui', 'À 3, 5 et 12 mois : un rhume ne reporte rien.'],
        ['Rotavirus', 'vivant', 'non', 'Trop tard : la série se termine avant 6 ou 8 mois.'],
      ],
    },
    rate: {
      dit: 'Ablation de la rate prévue dans 3 semaines',
      corps: { a: 40 },
      v: [
        [
          'Pneumocoque',
          'vaccin',
          'oui',
          'Bactérie encapsulée. Au moins 2 semaines avant l’opération.',
        ],
        [
          'Méningocoques ACWY',
          'vaccin',
          'oui',
          'Bactérie encapsulée. Au moins 2 semaines avant l’opération.',
        ],
        [
          'Haemophilus b',
          'vaccin',
          'oui',
          'Bactérie encapsulée. Au moins 2 semaines avant l’opération.',
        ],
        [
          'Fièvre jaune',
          'vivant',
          'non',
          'Seulement avant un séjour en zone à risque, comme la Guyane.',
        ],
      ],
    },
    coeur: {
      dit: '68 ans, insuffisance cardiaque, en automne',
      corps: { a: 68 },
      v: [
        ['VRS', 'vaccin', 'oui', 'Dès 65 ans si maladie cardiaque ou respiratoire, sinon 75 ans.'],
        ['Zona', 'vaccin', 'oui', 'Deux doses dès 65 ans.'],
        ['Pneumocoque', 'vaccin', 'oui', 'Une dose dès 65 ans.'],
        ['ROR', 'vivant', 'non', 'Rattrapage pour les personnes nées depuis 1980.'],
      ],
    },
    anaph: {
      dit: 'Soignante, choc anaphylactique à la 1re dose d’hépatite B, en automne',
      corps: { a: 28 },
      v: [
        [
          'Hépatite B, 2e dose',
          'vaccin',
          'ci',
          'Anaphylaxie à la dose précédente : avis d’allergologue.',
        ],
        [
          'Grippe injectable',
          'vaccin',
          'oui',
          'Chaque automne chez les soignants. Seul le composant en cause est interdit.',
        ],
        ['BCG', 'vivant', 'non', 'Il n’est plus obligatoire pour les soignants depuis 2019.'],
      ],
    },
    // Métiers, voyages et vaccins ciblés
    eleve: {
      dit: 'Élève infirmier, sérologie varicelle négative, en automne',
      corps: { a: 19 },
      v: [
        [
          'Hépatite B',
          'vaccin',
          'oui',
          'Obligatoire pour les étudiants en santé, contrôlée par les anti-HBs.',
        ],
        [
          'Varicelle',
          'vivant',
          'oui',
          'Soignant sans antécédent, sérologie négative : deux doses.',
        ],
        ['Grippe injectable', 'vaccin', 'oui', 'Chaque automne chez les soignants.'],
        ['BCG', 'vivant', 'non', 'Il n’est plus obligatoire pour les soignants depuis 2019.'],
        ['Zona', 'vaccin', 'non', 'Dès 65 ans, ou 18 ans si immunodéprimé.'],
      ],
    },
    guyane: {
      dit: '30 ans, part deux mois en forêt en Guyane',
      corps: { a: 30 },
      v: [
        [
          'Fièvre jaune',
          'vivant',
          'oui',
          'Obligatoire pour la Guyane, au moins 10 jours avant le départ.',
        ],
        ['Hépatite A', 'vaccin', 'oui', 'Avant tout séjour où l’hygiène est précaire.'],
        [
          'Typhoïde',
          'vaccin',
          'oui',
          'Séjour de plus d’un mois ou hygiène précaire, en zone d’endémie.',
        ],
        ['BCG', 'vivant', 'non', 'Réservé aux enfants à risque élevé, jusqu’à 15 ans.'],
        [
          'Encéphalite à tiques',
          'vaccin',
          'non',
          'Pour les forêts d’Europe et d’Asie, du printemps à l’automne.',
        ],
      ],
    },
    bcg: {
      dit: '2 mois, parents nés dans un pays de forte endémie tuberculeuse',
      corps: { a: 0.1 },
      v: [
        ['BCG', 'vivant', 'oui', 'Enfant à risque élevé : dès 1 mois, jusqu’à 15 ans.'],
        ['Hexavalent', 'vaccin', 'oui', 'À 2, 4 et 11 mois.'],
        ['Rotavirus', 'vivant', 'oui', 'À 2 et 3 mois, par la bouche.'],
        ['Méningocoque B', 'vaccin', 'non', 'Pas avant 3 mois.'],
        ['ROR', 'vivant', 'non', 'Pas avant 12 mois.'],
      ],
    },
    egout: {
      dit: 'Égoutier de 45 ans, dernier rappel à 25 ans',
      corps: { a: 45 },
      v: [
        [
          'Hépatite A',
          'vaccin',
          'oui',
          'Recommandée à ceux qui travaillent dans les égouts et les eaux usées.',
        ],
        ['Hépatite B', 'vaccin', 'oui', 'Recommandée : contact possible avec du sang.'],
        ['dTcaP', 'vaccin', 'oui', 'Rappel des 45 ans.'],
        [
          'Rage',
          'vaccin',
          'non',
          'Pour les vétérinaires et ceux qui manipulent des animaux à risque.',
        ],
        ['Typhoïde', 'vaccin', 'non', 'Pour les voyageurs en zone d’endémie.'],
      ],
    },
    creche: {
      dit: 'Travaille en crèche, 28 ans, sérologie varicelle négative',
      corps: { a: 28 },
      v: [
        ['Hépatite A', 'vaccin', 'oui', 'Au contact d’enfants qui ne sont pas encore propres.'],
        [
          'Varicelle',
          'vivant',
          'oui',
          'Petite enfance, sans antécédent, sérologie négative : deux doses.',
        ],
        ['Pneumocoque', 'vaccin', 'non', 'Dès 65 ans, ou avant en cas de maladie à risque.'],
        ['HPV', 'vaccin', 'non', 'Rattrapage jusqu’à 26 ans.'],
      ],
    },
    muco: {
      dit: '14 ans, mucoviscidose, jamais eu la varicelle, en automne',
      corps: { a: 14 },
      v: [
        [
          'Hépatite A',
          'vaccin',
          'oui',
          'Recommandée en cas de mucoviscidose ou de maladie chronique du foie.',
        ],
        ['Varicelle', 'vivant', 'oui', 'De 12 à 18 ans sans antécédent de varicelle : deux doses.'],
        [
          'Grippe injectable',
          'vaccin',
          'oui',
          'Chaque automne en cas de maladie respiratoire chronique.',
        ],
        ['Zona', 'vaccin', 'non', 'Dès 65 ans, ou 18 ans si immunodéprimé.'],
      ],
    },
    // Doses oubliées : on ne recommence jamais, on complète
    ne1990: {
      dit: 'Né en 1990, une seule dose de ROR',
      corps: { a: 36 },
      retard: true,
      v: [
        ['ROR', 'vivant', 'oui', 'Deux doses au total pour toute personne née depuis 1980.', 1],
        ['HPV', 'vaccin', 'non', 'Rattrapage jusqu’à 26 ans.'],
        ['Zona', 'vaccin', 'non', 'Dès 65 ans, ou 18 ans si immunodéprimé.'],
      ],
    },
    ado13: {
      dit: '13 ans, aucun vaccin depuis ses 6 ans',
      corps: { a: 13 },
      retard: true,
      v: [
        [
          'HPV',
          'vaccin',
          'oui',
          'Commencé avant 15 ans : deux doses. À partir de 15 ans : trois.',
          2,
        ],
        ['dTcaP', 'vaccin', 'oui', 'Rappel des 11 à 13 ans : une dose.', 1],
        ['Haemophilus b', 'vaccin', 'non', 'Rattrapage jusqu’à 5 ans.'],
      ],
    },
    ado17: {
      dit: '17 ans, aucun vaccin depuis ses 6 ans',
      corps: { a: 17 },
      retard: true,
      v: [
        [
          'HPV',
          'vaccin',
          'oui',
          'Commencé avant 15 ans : deux doses. À partir de 15 ans : trois.',
          3,
        ],
        ['Méningocoques ACWY', 'vaccin', 'oui', 'Une seule dose, en rattrapage jusqu’à 24 ans.', 1],
        ['BCG', 'vivant', 'non', 'Réservé aux enfants à risque élevé, jusqu’à 15 ans.'],
      ],
    },
    bebe20: {
      dit: '20 mois, aucun vaccin depuis ses 4 mois',
      corps: { a: 1.6 },
      retard: true,
      v: [
        [
          'Hexavalent',
          'vaccin',
          'oui',
          'Il ne manque que le rappel des 11 mois : on ne recommence pas.',
          1,
        ],
        ['ROR', 'vivant', 'oui', 'Deux doses à un mois d’intervalle.', 2],
        ['Rotavirus', 'vivant', 'non', 'Trop tard : la série se termine avant 6 ou 8 mois.'],
      ],
    },
    enf7: {
      dit: '7 ans, jamais vacciné',
      corps: { a: 7 },
      retard: true,
      v: [
        ['Hépatite B', 'vaccin', 'oui', 'Trois doses, en rattrapage jusqu’à 15 ans.', 3],
        ['ROR', 'vivant', 'oui', 'Deux doses à un mois d’intervalle.', 2],
        ['Haemophilus b', 'vaccin', 'non', 'Rattrapage jusqu’à 5 ans.'],
        ['HPV', 'vaccin', 'non', 'À partir de 11 ans.'],
      ],
    },
    adu28: {
      dit: '28 ans, jamais vacciné',
      corps: { a: 28 },
      retard: true,
      v: [
        ['dTcaP', 'vaccin', 'oui', 'Trois doses, puis les rappels habituels.', 3],
        ['ROR', 'vivant', 'oui', 'Deux doses à un mois d’intervalle.', 2],
        ['HPV', 'vaccin', 'non', 'Rattrapage jusqu’à 26 ans.'],
        ['Méningocoques ACWY', 'vaccin', 'non', 'Rattrapage jusqu’à 24 ans.'],
      ],
    },
    // Urgences
    tjour: {
      dits: [
        ['Plaie souillée de terre, 40 ans, dernier rappel à 25 ans', 40],
        ['Plaie souillée de terre, 35 ans, dernier rappel à 25 ans', 35],
        ['Plaie souillée de terre, 70 ans, dernier rappel à 65 ans', 70],
      ],
      ...tetanos,
      corps: {},
      r: 'rien',
      raison: 'À jour : dernier dTcaP il y a moins de 20 ans, ou moins de 10 ans dès 65 ans.',
    },
    tprop: {
      dits: [
        ['Coupure propre et superficielle, 50 ans, dernier rappel à 25 ans', 50],
        ['Coupure propre et superficielle, 78 ans, dernier rappel à 65 ans', 78],
      ],
      ...tetanos,
      corps: {},
      r: 'vaccin',
      raison: 'Pas à jour, mais plaie propre et superficielle : le rappel suffit.',
    },
    tsale: {
      dits: [
        ['Plaie souillée de terre, 50 ans, dernier rappel à 25 ans', 50],
        ['Plaie souillée de terre, 48 ans, dernier rappel à 25 ans', 48],
        ['Plaie souillée de terre, 40 ans, jamais vacciné', 40],
      ],
      ...tetanos,
      corps: {},
      r: 'deux',
      delai: 'le jour même',
      raison: 'Pas à jour et plaie à risque. Deux sites d’injection.',
    },
    tvieux: {
      dits: [
        ['Plaie souillée de terre, 78 ans, dernier rappel à 65 ans', 78],
        ['Plaie souillée de terre, 77 ans, dernier rappel à 65 ans', 77],
      ],
      ...tetanos,
      corps: {},
      r: 'deux',
      delai: 'le jour même',
      raison: 'Dès 65 ans, un rappel ne vaut que 10 ans. Plaie à risque.',
    },
    roug1: {
      dits: [
        ['9 mois, contact avec une rougeole hier', 0.8],
        ['10 mois, contact avec une rougeole avant-hier', 0.85],
      ],
      ...rougeole,
      corps: {},
      vite: true,
      r: 'vaccin',
      delai: '72 heures',
      raison:
        'Dans les 72 heures, dès 6 mois. Cette dose ne compte pas : deux autres après 12 mois.',
    },
    roug4: {
      dits: [
        ['9 mois, contact avec une rougeole il y a 4 jours', 0.8],
        ['10 mois, contact avec une rougeole il y a 5 jours', 0.85],
      ],
      ...rougeole,
      corps: {},
      vite: true,
      r: 'ig',
      delai: '6 jours',
      raison: 'Trop tard pour le ROR (72 heures), pas pour les immunoglobulines (6 jours).',
    },
    roug8: {
      dits: [
        ['9 mois, contact avec une rougeole il y a 8 jours', 0.8],
        ['10 mois, contact avec une rougeole il y a 9 jours', 0.85],
      ],
      ...rougeole,
      corps: {},
      vite: true,
      r: 'rien',
      raison: 'Trop tard pour le ROR (72 heures) et les immunoglobulines polyvalentes (6 jours).',
    },
    rougg: {
      dits: [
        ['Enceinte, non immunisée, contact avec une rougeole hier', 30],
        ['Enceinte, non immunisée, contact avec une rougeole il y a 3 jours', 30],
      ],
      ...rougeole,
      corps: { ventre: 1 },
      vite: true,
      r: 'ig',
      delai: '6 jours',
      raison: 'En intraveineuse, dans les 6 jours. ROR vivant, donc interdit.',
    },
    vara: {
      dits: [
        ['Adulte en bonne santé, jamais eu la varicelle, contact hier', 30],
        ['Adulte en bonne santé, jamais eu la varicelle, contact avant-hier', 30],
      ],
      ...varicelle,
      corps: {},
      vite: true,
      r: 'vaccin',
      delai: '3 jours',
      raison:
        'Dans les 3 jours. Immunoglobulines réservées à la grossesse et à l’immunodépression.',
    },
    varg: {
      dits: [
        ['Enceinte, sérologie varicelle négative, contact hier', 30],
        ['Enceinte, sérologie varicelle négative, contact avant-hier', 30],
      ],
      ...varicelle,
      corps: { ventre: 1 },
      vite: true,
      r: 'ig',
      delai: '96 heures',
      raison: 'Dans les 96 heures, au plus tard 10 jours. Vaccin vivant interdit.',
    },
    vhb: {
      dits: [['Né il y a 2 heures, mère AgHBs positive', 0]],
      ...hepatite,
      corps: {},
      vite: true,
      r: 'deux',
      delai: '12 heures',
      raison: 'Dans les 12 heures, en deux sites d’injection.',
    },
    aesoui: {
      dits: [
        ['Soignant piqué, patient AgHBs positif, anti-HBs à 150 UI/L', 35],
        ['Soignant piqué, patient AgHBs positif, anti-HBs à 220 UI/L', 35],
      ],
      ...hepatite,
      corps: {},
      vite: true,
      r: 'rien',
      raison: 'Protégé par le vaccin hépatite B. On évalue quand même le VIH et le VHC.',
    },
    aesnon: {
      dits: [['Soignant jamais vacciné, piqué, patient AgHBs positif', 35]],
      ...hepatite,
      corps: {},
      vite: true,
      r: 'deux',
      delai: 'au plus vite',
      raison: 'Aucune protection : au plus vite.',
    },
    rage: {
      dits: [
        ['Jamais vacciné contre la rage, mordu par une chauve-souris', 35],
        ['Jamais vacciné contre la rage, mordu par un chien errant au Maroc', 35],
      ],
      ...rage,
      corps: {},
      vite: true,
      r: 'deux',
      delai: 'au plus vite',
      raison: 'Jamais vacciné, morsure à risque. Laver 15 minutes.',
    },
    ragevac: {
      dits: [
        ['Déjà vacciné contre la rage, mordu par un chien errant au Maroc', 28],
        ['Déjà vacciné contre la rage, mordu par une chauve-souris', 28],
      ],
      ...rage,
      corps: {},
      vite: true,
      r: 'vaccin',
      delai: 'au plus vite',
      raison: 'Déjà vacciné : deux doses de rappel, jamais d’immunoglobulines.',
    },
    menc: {
      dits: [
        ['Vit avec un malade atteint d’une méningite à méningocoque C', 25],
        ['Vit avec un malade atteint d’une méningite à méningocoque W', 25],
      ],
      ...meningocoque,
      corps: {},
      vite: true,
      r: 'vaccin',
      delai: '10 jours',
      raison: 'Dans les 10 jours, en plus de l’antibiotique.',
    },
  };
  const urgences = Object.keys(cas).filter((id) => cas[id].r);
  const consultation = Object.keys(cas).filter((id) => !cas[id].r);

  // Un pictogramme par situation, repris du jeu principal quand il existe.
  const signes = {
    g24: 'uterus',
    rougg: 'uterus',
    varg: 'uterus',
    post: 'child',
    vhb: 'child',
    vih350: 'immune',
    vih120: 'immune',
    greffe: 'kidney',
    prema: 'growth',
    oeuf: 'oeuf',
    rate: 'care',
    coeur: 'heart',
    anaph: 'skin',
    ne1990: 'clock',
    ado13: 'clock',
    ado17: 'clock',
    bebe20: 'clock',
    enf7: 'clock',
    adu28: 'clock',
    roug1: 'coronavirus',
    roug4: 'coronavirus',
    roug8: 'coronavirus',
    vara: 'coronavirus',
    tjour: 'droplet',
    tprop: 'droplet',
    tsale: 'droplet',
    tvieux: 'droplet',
    rage: 'souris',
    ragevac: 'souris',
    aesoui: 'needle',
    aesnon: 'needle',
    menc: 'brain',
  };
  const pictos = {
    brain:
      'M16 6c-4-4-9-1-9 3-5 1-5 8-1 10-1 5 6 8 10 5 4 3 11 0 10-5 4-2 4-9-1-10 0-4-5-7-9-3v18M10 10l3 4-3 3m12-7-3 4 3 3',
    care: 'm3 21 7-4 5 4h6m-18 4 12 4 14-10m-14-8q-7-8-11 0 1 3 11 9 10-6 11-9-4-8-11 0',
    child: 'M16 4a11 11 0 1 0 0 22 11 11 0 1 0 0-22m-5 11h1m8 0h1m-9 5q4 4 8 0M16 4q-4 4 1 6',
    clock: 'M16 3a13 13 0 1 0 0 26 13 13 0 1 0 0-26v13l7 4',
    coronavirus:
      'M16 7a9 9 0 1 0 0 18 9 9 0 1 0 0-18Zm0 0V3m-2 0h4m-2 22v4m-2 0h4m7-13h4m0-2v4M7 16H3m0-2v4M9.6 9.6 6.5 6.5m-1 1 2-2m14.9 4.1 3.1-3.1m-1-1 2 2M9.6 22.4l-3.1 3.1m-1-1 2 2m14.9-4.1 3.1 3.1m-1 1 2-2M12 13h.2m7 0h.2m-5 7h.2m4-2h.2',
    droplet: 'M16 3c-3 6-10 12-10 17a10 10 0 0 0 20 0c0-5-7-11-10-17Zm-5 17a5 5 0 0 0 5 5',
    growth: 'M5 26V6m0 20h23M8 22l7-6 4 2 8-10m-6 0h6v6',
    heart: 'M16 27 5 17C-1 9 9 3 16 11 23 3 33 9 27 17ZM3 17h7l3-4 3 8 3-5h10',
    immune: 'M4 6l7 8v13m7-21-7 8m18-6-5 6v10m-5-16 5 6',
    kidney:
      'M19 5c-9-5-16 6-12 16 4 9 14 7 13 0-1-4-7-5-4-9 1-2 3-1 5-3Z M12 12l5 3-5 5m5-5 5 2q4 1 4 5v7',
    needle: 'm5 27 7-7m-2-4 6 6L27 11l-6-6zM19 4l9 9m-9 1 3 3',
    oeuf: 'M16 3C10 3 5 12 5 19a11 10 0 0 0 22 0C27 12 22 3 16 3ZM11 17q1-6 5-8',
    skin: 'M3 9h26v16H3ZM3 14q5-5 9 0t9 0t8 0M8 20h3m5 0h3m5 0h2',
    souris:
      'M16 12c-3-1-3 2-6 0-3-1-5 0-8 6 4-2 5 0 6 2 3-2 5 0 8 5 3-5 5-7 8-5 1-2 2-4 6-2-3-6-5-7-8-6-3 2-3-1-6 0Zm-2 0-1-3m5 3 1-3',
    uterus: 'M4 6q-2 7 6 8h3m15-8q2 7-6 8h-3M11 11q5-3 10 0 2 7-3 10v7h-4v-7q-5-3-3-10Z',
  };
  const picto = (id) =>
    `<svg viewBox="0 0 32 32" aria-hidden="true"><path d="${pictos[signes[id]]}"/></svg>`;

  // ---------- Les niveaux ----------
  const places = 3;
  const gamme = [0, 2, 3, 5, 7, 9, 10];
  const niveaux = [
    {
      nom: 'Consultation',
      dit: 'Grossesse, immunodépression, métiers, voyages, doses oubliées. Pas indiqué : inutile, trop tôt ou trop tard. Contre-indiqué : dangereux pour ce patient.',
      cas: consultation,
      jour: 8,
      palier: 4,
      tempos: [116, 124, 132, 140],
      // La mélodie d’« Une vie », syncopée, sur une basse funk.
      morceau: {
        id: 'centre',
        label: 'Le centre',
        style: 'Funk électro',
        key: 48,
        scale: gamme,
        swing: 0.12,
        chords: [
          [0, 3, 0, 4],
          [5, 3, 1, 4],
        ],
        kick: 'x... x... x... x..x',
        snare: '.... x... .... x...',
        hat: 'x.x. x.xx x.x. x.x.',
        bass: { synth: 'pluck', pattern: '0..0 ..7. 0..4 .6..' },
        arp: 'piano',
        lead: 'square',
        stabs: true,
        melodies: [
          '4..2..4. 7..6..4. 2..4..2. 0-..z.0.',
          '7.7..6.4 ..6.4.2. 4.4..2.0 ..2-....',
          '4..2..4. 9..7..6. 4.6.7.6. 4-------',
        ],
        bright: 5200,
      },
    },
    {
      nom: 'Urgences',
      dit: 'Plaies, contacts, morsures. Une décision par patient : vaccin, immunoglobulines, les deux ou rien ?',
      cas: urgences,
      jour: 10,
      palier: 2,
      tempos: [126, 134, 142, 150],
      morceau: {
        id: 'centre-urgences',
        label: 'Les urgences',
        style: 'Breakbeat',
        key: 45,
        scale: [0, 2, 3, 5, 7, 8, 10],
        chords: [
          [0, 0, 5, 6],
          [3, 3, 5, 4],
        ],
        kick: 'x... ..x. ..x. ....',
        snare: '.... x..x .... x...',
        hat: 'x.x. x.x. x.xx x.x.',
        bass: { synth: 'saw', pattern: '0..0 .0.. 0..0 .24.' },
        arp: 'square',
        lead: 'supersaw',
        stabs: true,
        melodies: [
          '4.4.2.4. 7-..6.4. 2.2.4.2. 0-------',
          '7-6-4-.. 7-6-9-.. 7-6-4-2- 4-------',
          '0.2.4... 0.2.4.7. 6.4.2... 2.4.0...',
        ],
        bright: 6000,
      },
    },
  ];
  const genres = { vaccin: 'Vaccin non vivant', vivant: 'Vaccin vivant' };
  // Les réponses affichées ne dépendent jamais de la question : une rangée pour la consultation, une pour les doses, une pour les urgences.
  const rangees = {
    avis: [
      ['oui', 'Faire', '←'],
      ['non', 'Pas indiqué', '↓'],
      ['ci', 'Contre-indiqué', '→'],
    ],
    doses: [
      [1, '1 dose', '1'],
      [2, '2 doses', '2'],
      [3, '3 doses', '3'],
    ],
    urgence: [
      ['vaccin', 'Vaccin', '←'],
      ['ig', 'Immunoglobulines', '→'],
      ['deux', 'Les deux', '↑'],
      ['rien', 'Rien à injecter', '↓'],
    ],
  };
  const mots = {
    oui: 'à faire',
    non: 'pas indiqué',
    ci: 'contre-indiqué',
    1: 'il manque 1 dose',
    2: 'il manque 2 doses',
    3: 'il manque 3 doses',
  };
  // Aux urgences, la réponse nomme le vaccin et les immunoglobulines.
  const produits = (c0) =>
    ({
      vaccin: `Vaccin ${c0.vaccin}`,
      ig: `Immunoglobulines ${c0.ig}`,
      deux: `Vaccin ${c0.vaccin} et immunoglobulines ${c0.ig}`,
      rien: 'Rien à injecter',
    })[c0.r];

  // ---------- Progression par situation : 0 à revoir, 1 ou 2 passages de suite sans faute ; « rates » garde les vaccins ratés ----------
  const cle = 'edn-sprint-mini-vaccins-centre-2';
  let sauve = { su: {}, rates: {}, erreurs: {}, tempo: [0, 0], record: [0, 0], jours: [0, 0] };
  try {
    sauve = { ...sauve, ...JSON.parse(localStorage.getItem(cle)) };
  } catch {}
  function garder() {
    try {
      localStorage.setItem(cle, JSON.stringify(sauve));
    } catch {}
    noterBilan(
      'centre-de-vaccination',
      niveaux.map((n) => [n.nom, connus(n), n.cas.length]),
    );
  }
  const su = (id) => sauve.su[id] ?? 0;
  const connus = (n) => n.cas.filter((id) => su(id) > 0).length;
  let rang = 0,
    niveau = niveaux[0];

  // ---------- Musique : moteur du jeu principal ----------
  const theme = { motif: [2, 3, 1, 2, 0, 1, 2, 3], drive: [2, 3, 2, 1, 0, 3, 1, 2] };
  let audio,
    musique,
    voileSon,
    muet = sonCoupe();
  function ouvrirSon() {
    if (audio) return;
    audio = new (window.AudioContext || window.webkitAudioContext)();
    musique = new SprintMusic(audio);
    musique.bus.gain.value = muet ? 0 : 0.62;
    // Filtre refermé pendant une explication : le temps est arrêté, la musique attend.
    voileSon = audio.createBiquadFilter();
    voileSon.frequency.value = 18000;
    musique.pump.disconnect();
    musique.pump.connect(voileSon).connect(musique.bus);
  }
  function filtrer(ferme) {
    const f = voileSon.frequency,
      t = audio.currentTime;
    f.cancelScheduledValues(t);
    f.setTargetAtTime(ferme ? 420 : 18000, t, ferme ? 0.05 : 0.25);
  }
  // Chaque série de bonnes réponses ajoute une couche ; la troisième déclenche le drop.
  const energie = () =>
    partie.gele ? 1 : Math.min(4, 1 + Math.floor(partie.suite / niveau.palier));
  function jouerPas(pas, t) {
    const duree = 15 / partie.bpm;
    const e = musique.pulse(
      pas,
      duree,
      energie(),
      theme,
      niveau.morceau,
      partie.suite >= 3 * niveau.palier ? 4 : 1,
      t,
    );
    if (e.drop) partie.drops.push(t);
    // Deux notes d’alerte par temps quand quelqu’un est sur le point de partir.
    if (
      !partie.gele &&
      pas % 4 === 0 &&
      salle().some((p) => p !== partie.actif && p.reste < p.patience * 0.3)
    ) {
      const haut = musique.harmony[2] + 24;
      musique.synth('bell', haut, t, 0.08, 0.05, 'fx', 5000);
      musique.synth('bell', haut + 12, t + duree, 0.08, 0.04, 'fx', 5000);
    }
  }

  // ---------- Partie ----------
  let partie = null,
    finA = 0;
  const melange = (l) =>
    l
      .map((v) => [Math.random(), v])
      .sort((a, b) => a[0] - b[0])
      .map((x) => x[1]);
  const salle = () => partie.boxes.filter(Boolean);
  // La journée : d’abord les situations ratées, puis les nouvelles, puis les moins souvent réussies.
  // Quand il ne reste que quelques situations à savoir, la journée raccourcit.
  const rangDe = (id) => (id in sauve.su ? sauve.su[id] || -1 : 0);
  const longueur = (n) => {
    const reste = n.cas.length - connus(n);
    return reste ? Math.min(n.jour, Math.max(5, reste)) : n.jour;
  };
  const composer = (n) =>
    melange(
      melange(n.cas)
        .sort((a, b) => rangDe(a) - rangDe(b))
        .slice(0, longueur(n)),
    );
  function questions(c0, rates = []) {
    if (c0.r) return [{ nom: '', rep: c0.r, raison: c0.raison }];
    // Trois vaccins par patient, deux s’il faut compter les doses. Les vaccins ratés la dernière fois reviennent d’abord ;
    // sinon, au moins un vaccin par réponse possible chez ce patient.
    const v = melange(
      c0.v.map(([nom, genre, rep, raison, doses]) => ({ nom, genre, rep, raison, doses })),
    );
    const surs = rates.length
      ? v.filter((q) => rates.includes(q.nom))
      : ['oui', 'ci', 'non'].map((rep) => v.find((q) => q.rep === rep)).filter(Boolean);
    return melange([...surs, ...v.filter((q) => !surs.includes(q))].slice(0, c0.retard ? 2 : 3));
  }
  const teintes = [200, 268, 322, 176, 232, 300];
  async function lancer() {
    ouvrirSon();
    await holdClock(audio, false);
    const bpm = niveau.tempos[sauve.tempo[rang]],
      debut = audio.currentTime + 0.12;
    partie = {
      bpm,
      debut,
      pas: 0,
      vu: debut,
      g: 0,
      entree: -9,
      file: composer(niveau),
      boxes: Array(places).fill(null),
      sorties: [],
      actif: null,
      numero: 0,
      gele: null,
      verrou: 0,
      apres: null,
      suite: 0,
      serie: 0,
      points: 0,
      faits: 0,
      sus: connus(niveau),
      journal: [],
      drops: [],
      eclats: [],
      vols: [],
      finie: false,
    };
    partie.jour = partie.file.length;
    musique.resetArrangement();
    filtrer(false);
    for (const e of ['accueil', 'bilan']) $(e).hidden = true;
    $('pause').disabled = false;
    dire('');
    for (let i = 0; i < places; i++) poserCarte(i);
    mesurer();
    montrer();
    taille();
  }
  // Patience en secondes : plus longue le premier jour, plus courte quand le tempo monte.
  const attente = (vite) =>
    (rang ? (vite ? [24, 20, 17, 15] : [38, 32, 28, 25]) : [58, 50, 43, 37])[sauve.tempo[rang]] *
    (sauve.jours[rang] ? 1 : 1.35) *
    (0.8 + Math.random() * 0.3);
  // La salle se remplit au rythme du joueur : deux patients au début du premier jour, trois ensuite.
  function accueillirPatient() {
    const place = partie.boxes.indexOf(null),
      presents = salle();
    if (!partie.file.length || place < 0 || partie.g < partie.entree + 2) return;
    const attendus =
      partie.numero < 2 && partie.g < 8 ? 1 : sauve.jours[rang] || partie.numero > 3 ? 3 : 2;
    if (presents.length >= attendus) return;
    entrer(place, partie.file.shift());
    if (!partie.actif) montrer();
  }
  function entrer(box, id) {
    const c0 = cas[id],
      patience = attente(c0.vite),
      [dit, a] = c0.dits ? c0.dits[Math.floor(Math.random() * c0.dits.length)] : [c0.dit];
    const p = {
      id,
      c0,
      dit,
      corps: a === undefined ? c0.corps : { ...c0.corps, a },
      box,
      t0: audio.currentTime,
      patience,
      reste: patience,
      props: questions(c0, sauve.rates[id]),
      k: 0,
      etape: '',
      sues: 0,
      fautes: [],
      rep: [],
      // Aide coupée (interrupteur commun, navigation.js) : seulement après deux passages ratés de suite.
      get aide() {
        return su(id) === 0 && (aideActive || sauve.erreurs[id] > 1);
      },
      h: teintes[partie.numero++ % teintes.length],
      choc: -9,
    };
    p.c = `hsl(${p.h} 83% 77%)`;
    partie.boxes[box] = p;
    partie.entree = partie.g;
    poserCarte(box);
    const r = musique.harmony ?? [45, 48, 52];
    musique.synth('bell', r[2] + 24, audio.currentTime + 0.01, 0.3, 0.07, 'fx', 5000);
    musique.synth('bell', r[0] + 24, audio.currentTime + 0.16, 0.4, 0.07, 'fx', 5000);
  }
  function poserCarte(i) {
    const p = partie?.boxes[i],
      b = $('salle').children[i];
    b.disabled = !p;
    b.classList.remove('presse');
    b.style.setProperty('--c', p?.c ?? '#8292af');
    b.innerHTML = p
      ? `<span class="carte"><kbd>${i + 1}</kbd>${picto(p.id)}<span class="cas">${p.dit}</span><span class="jauge"><b></b></span></span>`
      : '';
    b.setAttribute(
      'aria-label',
      p ? `Appeler le patient ${i + 1} : ${p.dit}` : `Box ${i + 1}, libre`,
    );
  }
  function appeler(p) {
    if (!p || partie.gele || partie.actif === p || partie.apres) return;
    partie.actif = p;
    // Un court verrou : une touche encore enfoncée pour le patient d’avant ne répond pas pour celui-ci.
    partie.verrou = audio.currentTime + 0.35;
    musique.sfx('select', p.box);
    dire('');
    montrer();
  }
  function mesurer() {
    $('mPatients').textContent = `${partie?.faits ?? 0} / ${partie?.jour ?? longueur(niveau)}`;
    $('mSerie').textContent = partie?.serie ?? 0;
    $('mPoints').textContent = (partie?.points ?? 0).toLocaleString('fr-FR');
    $('mTempo').textContent = partie?.bpm ?? niveau.tempos[sauve.tempo[rang]];
    $('jour').value = (partie?.faits ?? 0) / (partie?.jour ?? 1);
  }
  const dire = (texte, genre = '') => {
    $('retour').textContent = texte;
    $('retour').className = genre;
  };
  // La rangée de réponses en cours : doses, urgence ou avis. Hors partie, celle du niveau choisi.
  const rangeeDe = (p) =>
    p ? (p.c0.r ? 'urgence' : p.etape || 'avis') : rang ? 'urgence' : 'avis';
  // Aux urgences, les boutons nomment les produits en cause pour le patient appelé.
  function poserRangee(nom, p) {
    const g = $('reponses'),
      c0 = nom === 'urgence' && p ? p.c0 : {},
      cle = `${nom} ${c0.vaccin ?? ''}`;
    if (g.dataset.cle === cle) return;
    g.dataset.cle = cle;
    g.dataset.nom = $('geste').dataset.nom = nom;
    g.innerHTML = rangees[nom]
      .map(
        ([rep, texte, touche]) =>
          `<button type="button" data-rep="${rep}" disabled><span><kbd>${touche}</kbd>${texte.replace('Contre-', 'Contre-<wbr>')}</span>${c0[rep] ? `<small>${c0[rep]}</small>` : ''}</button>`,
      )
      .join('');
  }
  const bonne = (p, q) => (p.etape === 'doses' ? q.doses : q.rep);
  // La bonne réponse en toutes lettres ; après une erreur, avec le nombre de doses.
  const verite = (p, q) =>
    p.c0.r
      ? produits(p.c0)
      : `${q.nom} : ${mots[bonne(p, q)]}` +
        (partie.gele && !p.etape && q.doses ? `, ${mots[q.doses]}` : '');
  // Tout le bas de l’écran découle de l’état de la partie : un état, une couleur.
  function montrer(etat = '') {
    const p = partie?.actif,
      q = p?.props[p.k],
      bas = $('geste');
    bas.className = `geste ${etat}${q ? '' : ' vide'}`;
    for (let i = 0; i < places; i++) {
      const b = $('salle').children[i];
      b.classList.toggle('actif', Boolean(p) && p.box === i);
      b.setAttribute('aria-pressed', String(Boolean(p) && p.box === i));
    }
    const attendent = partie ? salle().length : 0,
      doses = p?.etape === 'doses';
    $('dit').textContent = p
      ? p.dit
      : attendent > 1
        ? 'Qui passe en premier ?'
        : partie
          ? 'Le prochain patient arrive.'
          : `${longueur(niveau)} patients, trois places.`;
    $('dit').style.color = p ? p.c : '';
    if (etat) {
      // La réponse donnée en rouge si elle est fausse, la bonne toujours en vert.
      const vraie = `<b>✓ ${verite(p, q)}</b>`;
      $('nom').innerHTML =
        etat === 'faux'
          ? `<s>✗ ${rangees[rangeeDe(p)].find(([k]) => k === p.dite)[1]}</s> ${vraie}`
          : vraie;
    } else
      $('nom').textContent = !q
        ? attendent > 1
          ? 'Appelle un patient'
          : ''
        : doses
          ? `${q.nom} : il manque…`
          : q.nom || 'Que fais-tu ?';
    // L’aide du premier passage : le type de vaccin, puis la règle du rattrapage.
    $('detail').textContent =
      etat === 'faux'
        ? q.raison
        : etat || !q?.nom || !p.aide
          ? ''
          : doses
            ? 'On complète sans recommencer.'
            : genres[q.genre];
    $('salle').classList.toggle('doses', doses);
    $('pastilles').innerHTML =
      p && p.props.length > 1
        ? p.props
            .map(
              (_, i) =>
                `<i class="${i < p.rep.length ? (p.rep[i] ? 'ok' : 'non') : i === p.k ? 'ici' : ''}">${i < p.rep.length ? (p.rep[i] ? '✓' : '✗') : ''}</i>`,
            )
            .join('')
        : '';
    $('continuer').hidden = etat !== 'faux';
    $('reponses').hidden = etat === 'faux';
    if (!etat) poserRangee(rangeeDe(p), p);
    ouvrir();
  }
  const libre = () =>
    Boolean(partie?.actif) && !partie.gele && !partie.apres && audio.currentTime >= partie.verrou;
  function ouvrir() {
    const ferme = !libre();
    for (const b of $('reponses').children) if (b.disabled !== ferme) b.disabled = ferme;
  }
  function repondre(rep) {
    if (!partie || partie.finie || enPause || !libre()) return;
    const t = audio.currentTime,
      p = partie.actif,
      q = p.props[p.k],
      attendu = bonne(p, q),
      juste = rep === attendu;
    // « Faire » chez un patient en retard ouvre la question des doses ; la pastille attend cette seconde réponse.
    const suite = juste && attendu === 'oui' && q.doses;
    if (!suite) p.rep.push(juste);
    if (juste) {
      partie.points += 100 + partie.suite * 5;
      partie.suite++;
      p.sues++;
      musique.sfx('right', p.sues - 1, suite ? p.sues + 1 : p.sues + p.props.length - p.k - 1);
      if (['non', 'ci', 'rien'].includes(rep)) partie.eclats.push({ p, t, n: 0 });
      else partie.vols.push({ p, t });
      dire(suite ? '' : `✓ ${verite(p, q)}. ${q.raison}`);
      // Aux urgences, le temps de lire le nom du vaccin.
      partie.apres = {
        t: t + (p.c0.r ? 0.9 : 0.42),
        f: () => {
          if (suite) {
            p.etape = 'doses';
            partie.verrou = audio.currentTime + 0.12;
            montrer();
          } else avancer(p);
        },
      };
      montrer('juste');
    } else {
      p.choc = t;
      partie.suite = partie.serie = 0;
      partie.gele = t;
      p.dite = rep;
      p.fautes.push(`${verite(p, q)}. ${q.raison}`);
      musique.sfx('wrong');
      musique.dropBar = musique.buildBar = null;
      musique.tier = 0;
      filtrer(true);
      dire('');
      montrer('faux');
      $('continuer').focus({ preventScroll: true });
    }
    mesurer();
  }
  function continuer() {
    if (!partie?.gele || enPause || audio.currentTime - partie.gele < 0.35) return;
    const p = partie.actif;
    partie.gele = null;
    p.choc = -9;
    filtrer(false);
    avancer(p);
  }
  function avancer(p) {
    p.k++;
    p.etape = '';
    if (p.k < p.props.length) {
      partie.verrou = audio.currentTime + 0.12;
      montrer();
      return;
    }
    const parfait = !p.fautes.length;
    sauve.su[p.id] = parfait ? Math.min(2, su(p.id) + 1) : 0;
    sauve.erreurs[p.id] = parfait ? 0 : (sauve.erreurs[p.id] ?? 0) + 1;
    sauve.rates[p.id] = p.props.filter((_, i) => !p.rep[i]).map((q) => q.nom);
    if (parfait) {
      partie.serie++;
      partie.points += Math.round((200 * p.reste) / p.patience);
      partie.eclats.push({ p, t: audio.currentTime, n: 14 });
      musique.result('correct', 'step', partie.serie);
      feliciter(
        p.c0.delai
          ? `Pris à temps${/\d/.test(p.c0.delai) ? ` · ${p.c0.delai}` : ''}`
          : partie.serie > 1
            ? `Série de ${partie.serie}`
            : 'Bien vu',
      );
    }
    partir(p, parfait ? 'soigne' : 'corrige');
  }
  function partir(p, issue) {
    p.issue = issue;
    p.t1 = audio.currentTime;
    partie.journal.push(p);
    partie.sorties.push(p);
    partie.boxes[p.box] = null;
    partie.faits++;
    if (partie.actif === p) partie.actif = null;
    partie.verrou = p.t1 + 0.3;
    garder();
    poserCarte(p.box);
    mesurer();
    montrer();
  }
  function abandonner(p) {
    sauve.su[p.id] = 0;
    sauve.erreurs[p.id] = (sauve.erreurs[p.id] ?? 0) + 1;
    partie.serie = partie.suite = 0;
    musique.sfx('demote');
    dire(`✗ Parti trop tard : ${p.dit}.`, 'non');
    partir(p, 'perdu');
  }
  function feliciter(texte) {
    const b = $('bravo');
    b.textContent = texte;
    b.className = '';
    void b.offsetWidth;
    b.className = 'vu';
  }
  function horloge() {
    if (!partie || partie.finie || !audio) return;
    const t = audio.currentTime,
      pas = 15 / partie.bpm,
      dt = Math.max(0, t - partie.vu);
    partie.vu = Math.max(partie.vu, t);
    while (partie.debut + partie.pas * pas < t + 0.12) {
      const quand = partie.debut + partie.pas * pas;
      if (quand > t - 0.05) jouerPas(partie.pas, Math.max(t, quand));
      partie.pas++;
    }
    if (partie.apres && t >= partie.apres.t) {
      const { f } = partie.apres;
      partie.apres = null;
      f();
    }
    ouvrir();
    if (partie.gele) return;
    partie.g += dt; // secondes de jeu, arrêtées pendant une explication
    for (const p of salle()) {
      if (p === partie.actif) continue; // au bureau, le patient n’attend plus
      p.reste -= dt;
      if (p.reste <= 0) abandonner(p);
    }
    accueillirPatient();
    // Une seule personne attend : elle est appelée d’office. À deux ou trois, c’est au joueur de choisir.
    if (!partie.actif && !partie.apres && t >= partie.verrou && salle().length === 1)
      appeler(salle()[0]);
    if (!partie.file.length && !salle().length && t > partie.sorties.at(-1).t1 + 1.5) finir();
  }
  setInterval(horloge, 25);

  // Ce qui attend le joueur le lendemain, dit sur le bouton.
  function lendemain() {
    const n = longueur(niveau),
      reste = niveau.cas.filter((id) => !su(id)),
      ratees = Math.min(n, reste.filter((id) => id in sauve.su).length);
    const nouvelles = Math.min(n - ratees, reste.filter((id) => !(id in sauve.su)).length);
    const dits = [
      nouvelles > 0 && `${nouvelles} nouvelle${nouvelles > 1 ? 's' : ''}`,
      ratees && `${ratees} à refaire`,
    ].filter(Boolean);
    return (
      `Jour ${sauve.jours[rang] + 1}` + (dits.length ? ` : ${dits.join(', ')}` : ' : révision')
    );
  }
  function finir() {
    partie.finie = true;
    const parfaits = partie.journal.filter((p) => p.issue === 'soigne').length,
      sansFaute = parfaits === partie.jour;
    const record = partie.points > sauve.record[rang],
      total = niveau.cas.length,
      avant = partie.sus;
    sauve.record[rang] = Math.max(sauve.record[rang], partie.points);
    sauve.jours[rang]++;
    const n = connus(niveau),
      fini = n === total;
    let suite = fini
      ? `Les ${total} situations sont sues. `
      : `${n} situation${n > 1 ? 's' : ''} sur ${total} sue${n > 1 ? 's' : ''}. `;
    if (sansFaute && sauve.tempo[rang] < niveau.tempos.length - 1)
      suite += `Le tempo passe de ${partie.bpm} à ${niveau.tempos[++sauve.tempo[rang]]}. `;
    // Plus d’un tiers des patients ratés : le tempo redescend d’un cran.
    if ((partie.jour - parfaits) * 3 > partie.jour && sauve.tempo[rang])
      suite += `Le tempo redescend à ${niveau.tempos[--sauve.tempo[rang]]}. `;
    if (sauve.jours[rang] === 1)
      suite += 'Demain, jusqu’à trois patients attendent en même temps, et moins longtemps.';
    garder();
    musique.releasePad();
    if (sansFaute || (fini && avant < total)) musique.jingle('promote', sauve.tempo[rang]);
    $('titre').textContent =
      fini && avant < total
        ? 'Niveau terminé'
        : sansFaute
          ? 'Journée sans faute'
          : `${parfaits} patient${parfaits > 1 ? 's' : ''} sur ${partie.jour} sans erreur`;
    $('texte').textContent =
      `${partie.points.toLocaleString('fr-FR')} points${record ? ', ton record' : ''}. ${suite}`;
    const rangs = [...partie.journal].sort(
      (a, b) => (a.issue === 'soigne') - (b.issue === 'soigne'),
    );
    $('carnet').innerHTML = rangs
      .map((p) => {
        const bien = p.issue === 'soigne';
        const noms = (rep) =>
          p.c0.v
            .filter((q) => q[2] === rep)
            .map((q) => q[0] + (q[4] ? ` (${q[4]} dose${q[4] > 1 ? 's' : ''})` : ''))
            .join(', ');
        const lignes = p.c0.r
          ? `<span>${produits(p.c0)}. ${p.c0.raison}</span>`
          : [
              ['oui', 'À faire'],
              ['non', 'Pas indiqué'],
              ['ci', 'Contre-indiqué'],
            ]
              .map(([k, t]) => (noms(k) ? `<span>${t} : ${noms(k)}.</span>` : ''))
              .join('');
        return (
          `<li class="${bien ? 'ok' : 'non'}"><b>${bien ? '✓' : '✗'} ${p.dit}</b>` +
          (p.issue === 'perdu' ? '<span class="faute">Parti trop tard.</span>' : '') +
          (p.c0.r ? '' : p.fautes.map((f) => `<span class="faute">${f}</span>`).join('')) +
          lignes +
          '</li>'
        );
      })
      .join('');
    $('pause').disabled = true;
    $('encore').textContent = lendemain();
    $('autre').textContent = `Niveau « ${niveaux[1 - rang].nom} »`;
    // Niveau terminé : l’autre niveau passe devant, tant qu’il n’est pas terminé lui aussi.
    const versAutre = fini && connus(niveaux[1 - rang]) < niveaux[1 - rang].cas.length,
      [un, deux] = versAutre ? ['autre', 'encore'] : ['encore', 'autre'];
    $(un).className = 'primary';
    $(deux).className = '';
    $(un).after($(deux));
    $('bilan').hidden = false;
    finA = performance.now();
    $('bilan').scrollTop = 0;
    $(un).focus({ preventScroll: true });
  }

  // ---------- Dessin : mêmes couleurs, traits et sol que la piste du jeu principal ----------
  const toile = $('toile'),
    c = toile.getContext('2d');
  const teinte = 87;
  const accent = `hsl(${teinte} 83% 77%)`,
    or = '#ffe1a1',
    erreur = '#ff9b91',
    nuit = '#11182f';
  const voileAccent = (a) => `hsl(${teinte} 83% 77% / ${a})`;
  let L = 0,
    H = 0,
    sol = 0,
    echelle = 1,
    fond = null,
    peau = accent;
  const police = (px, gras = 600) => (c.font = `${gras} ${px}px system-ui, sans-serif`);
  const contour = (p, x, ...n) => {
    p.beginPath();
    p.roundRect(x, ...n);
  };
  function trait(points, ep, couleur) {
    c.strokeStyle = couleur;
    c.lineWidth = ep;
    c.lineCap = c.lineJoin = 'round';
    c.beginPath();
    points.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y)));
    c.stroke();
  }

  const calque = (l, h, d) => {
    const k = document.createElement('canvas');
    k.width = Math.ceil(l * d);
    k.height = Math.ceil(h * d);
    const p = k.getContext('2d');
    p.scale(d, d);
    return [k, p];
  };

  function petiteFiole(x, y, a, couleur) {
    c.save();
    c.translate(x, y);
    c.rotate(a);
    c.strokeStyle = couleur;
    c.lineWidth = 2;
    c.lineJoin = 'round';
    c.fillStyle = nuit;
    c.beginPath();
    c.moveTo(-5, -15);
    c.lineTo(5, -15);
    c.lineTo(5, -9);
    c.lineTo(9, -3);
    c.lineTo(9, 15);
    c.lineTo(-9, 15);
    c.lineTo(-9, -3);
    c.lineTo(-5, -9);
    c.closePath();
    c.fill();
    c.stroke();
    c.fillStyle = couleur;
    c.globalAlpha *= 0.6;
    c.fillRect(-7, 3, 14, 10);
    c.restore();
  }

  // L’enfant est dessiné comme le vaisseau : corps sombre, contour lumineux, détails pleins.
  function bebe(x, e, age, cadence, mal) {
    const couleur = mal ? erreur : peau,
      s = Math.sin(cadence),
      saut = Math.abs(s) * 2.5;
    c.save();
    c.translate(x, sol);
    c.scale(e, e);
    const ombre = c.createRadialGradient(4, 0, 0, 4, 0, 44);
    ombre.addColorStop(0, 'rgba(2,4,16,.9)');
    ombre.addColorStop(1, 'rgba(2,4,16,0)');
    c.save();
    c.translate(0, 3);
    c.scale(1, 0.16);
    c.fillStyle = ombre;
    c.fillRect(-44, -44, 96, 88);
    c.restore();
    // Un groupe de membres : la passe lumineuse déborde de la passe sombre, ce qui laisse un contour continu.
    const groupe = (traits, ovales, alpha = 1) => {
      for (const passe of [0, 1]) {
        const plus = passe ? 0 : 4.4,
          teint = passe ? nuit : couleur;
        c.globalAlpha = passe ? 1 : alpha;
        for (const [points, ep] of traits) trait(points, ep + plus, teint);
        for (const [ox, oy, rx, ry, rot] of ovales) {
          c.fillStyle = teint;
          c.beginPath();
          c.ellipse(ox, oy, rx + plus / 2, ry + plus / 2, rot, 0, 7);
          c.fill();
        }
      }
      c.globalAlpha = 1;
    };
    const visage = (hx, hy) => {
      c.lineCap = 'round';
      c.strokeStyle = couleur;
      c.fillStyle = couleur;
      c.lineWidth = 2.3;
      c.beginPath();
      c.moveTo(hx + 1, hy - 20);
      c.quadraticCurveTo(hx - 9, hy - 29, hx - 1, hy - 31);
      c.quadraticCurveTo(hx + 6, hy - 30, hx + 2, hy - 26);
      c.stroke();
      c.lineWidth = 1.8;
      c.beginPath();
      c.arc(hx - 9, hy + 3, 4, 1, 5.2);
      c.stroke();
      c.save();
      c.translate(hx, hy + 1);
      c.scale(1.16, 1.16);
      regard(couleur, mal);
      c.restore();
    };
    c.shadowColor = couleur;
    c.shadowBlur = 0;
    if (age < 11.5) {
      // à quatre pattes
      groupe(
        [
          [
            [
              [-15, -20],
              [-20 - s * 7, -5],
              [-29 - s * 7, -4],
            ],
            7,
          ],
          [
            [
              [15, -22],
              [18 - s * 8, -4],
            ],
            7,
          ],
        ],
        [],
        0.55,
      );
      groupe(
        [
          [
            [
              [-12, -18],
              [-15 + s * 7, -5],
              [-24 + s * 7, -4],
            ],
            8,
          ],
          [
            [
              [17, -24],
              [20 + s * 8, -4],
            ],
            8,
          ],
        ],
        [
          [-2, -26 - saut * 0.6, 27, 15, -0.1],
          [30, -45 - saut, 18, 18, 0],
        ],
      );
      c.fillStyle = couleur;
      c.globalAlpha = 0.85;
      c.beginPath();
      c.moveTo(-28, -28 - saut * 0.6);
      c.quadraticCurveTo(-18, -34 - saut * 0.6, -8, -40 - saut * 0.6);
      c.quadraticCurveTo(-3, -26, -8, -13);
      c.quadraticCurveTo(-24, -13, -28, -28 - saut * 0.6);
      c.fill();
      c.globalAlpha = 1;
      visage(30, -45 - saut);
    } else {
      // debout
      groupe(
        [
          [
            [
              [-5, -24],
              [-6 - s * 11, -4],
              [0 - s * 11, -3],
            ],
            8,
          ],
          [
            [
              [-9, -48 - saut],
              [-20, -60 + s * 7],
            ],
            6,
          ],
        ],
        [],
        0.55,
      );
      groupe(
        [
          [
            [
              [5, -24],
              [5 + s * 11, -4],
              [11 + s * 11, -3],
            ],
            8,
          ],
          [
            [
              [9, -48 - saut],
              [22, -60 - s * 7],
            ],
            6,
          ],
        ],
        [
          [0, -40 - saut, 15, 19, 0],
          [3, -76 - saut, 18, 18, 0],
        ],
      );
      c.fillStyle = couleur;
      c.globalAlpha = 0.85;
      c.beginPath();
      c.moveTo(-14, -34 - saut);
      c.quadraticCurveTo(0, -29 - saut, 14, -34 - saut);
      c.quadraticCurveTo(10, -21 - saut, 0, -21 - saut);
      c.quadraticCurveTo(-10, -21 - saut, -14, -34 - saut);
      c.fill();
      c.globalAlpha = 1;
      visage(3, -76 - saut);
    }
    c.restore();
  }
  // Après la petite enfance : même trait et même visage ; la taille, l’allure, les cheveux puis la canne suivent l’âge.
  const interpole = (points, x) => {
    let i = 0;
    while (i < points.length - 2 && x > points[i + 1][0]) i++;
    const [[a, va], [b, vb]] = [points[i], points[i + 1]];
    return va + (vb - va) * Math.max(0, Math.min(1, (x - a) / (b - a)));
  };
  const tailleA = (ans) =>
    interpole(
      [
        [4, 66],
        [6, 72],
        [13, 96],
        [25, 116],
        [65, 114],
        [85, 106],
        [90, 104],
      ],
      ans,
    );
  // Quatre têtes seulement : même rond, même œil, même bouche ; les cheveux changent, puis les lunettes arrivent.
  const visages = [
    {
      jusque: 25,
      plein: 1,
      cheveux:
        'M-15.5 4C-20 -8 -14 -19 0 -19C13 -19 18 -10 15 -5C8 -5 3 -8 0 -11C-2 -6 -6 -4 -9 -3C-11 -1 -12 2 -15.5 4Z',
    }, // enfant
    {
      jusque: 65,
      plein: 1,
      cheveux:
        'M-13 8C-20 0 -19 -14 -9 -18.5C0 -22 12 -19 13 -12C7 -13 1 -12 -3 -9C-7 -6 -8 -1 -8 4C-9 7 -11 8 -13 8Z',
    }, // adulte
    {
      jusque: 80,
      plein: 0.2,
      lunettes: true,
      cheveux:
        'M-13 8C-20 0 -19 -14 -9 -18C-3 -20 4 -19 6 -16C1 -14 -4 -11 -6 -7C-8 -3 -8 1 -8 4C-9 7 -11 8 -13 8Z',
    }, // cheveux blancs
    {
      jusque: 200,
      plein: 0.2,
      lunettes: true,
      meche: true,
      cheveux: 'M-12 9C-19 5 -20 -4 -14.5 -9C-10 -9 -8 -4 -8 1C-8 5 -9 9 -12 9Z',
    }, // crâne dégagé, avec la mèche du bébé
  ];
  for (const v of visages) v.cheveux = new Path2D(v.cheveux);
  // Le même œil et la même bouche à tous les âges, bébé compris.
  function regard(couleur, mal, lunettes) {
    c.lineCap = c.lineJoin = 'round';
    c.strokeStyle = c.fillStyle = couleur;
    c.lineWidth = 2;
    c.beginPath();
    if (mal) {
      c.moveTo(5.8, -5.4);
      c.lineTo(10, -2.8);
      c.lineTo(5.8, -0.2);
      c.stroke();
      c.beginPath();
      c.arc(8, 10.4, 4, Math.PI * 1.2, Math.PI * 1.8);
    } else {
      c.arc(8, -2.8, 2.4, 0, 7);
      c.fill();
      c.beginPath();
      c.arc(8, 4, 4, Math.PI * 0.12, Math.PI * 0.88);
    }
    c.stroke();
    if (lunettes) {
      c.lineWidth = 1.6;
      c.beginPath();
      c.arc(8, -2.8, 5.1, 0, 7);
      c.moveTo(2.9, -2.8);
      c.lineTo(-6, -1.6);
      c.stroke();
    }
  }
  function visage(hx, hy, k, ans, couleur, mal) {
    const v = typeof ans === 'object' ? ans : visages.find((w) => ans < w.jusque);
    c.save();
    c.translate(hx, hy);
    c.scale(k, k);
    c.lineCap = c.lineJoin = 'round';
    c.strokeStyle = couleur;
    c.fillStyle = nuit;
    c.lineWidth = 2.3;
    c.beginPath();
    c.arc(0, 0, 15.5, 0, 7);
    c.fill();
    c.stroke();
    if (v.meche) {
      c.beginPath();
      c.moveTo(1, -16);
      c.quadraticCurveTo(-8, -23, -1, -26);
      c.quadraticCurveTo(6, -25, 2, -21);
      c.stroke();
    }
    c.fill(v.cheveux);
    c.fillStyle = couleur;
    c.globalAlpha *= v.plein;
    c.fill(v.cheveux);
    c.globalAlpha /= v.plein;
    c.lineWidth = 1.8;
    c.stroke(v.cheveux);
    regard(couleur, mal, v.lunettes);
    c.restore();
  }
  // Coiffures en plus des têtes par âge : même rond, même œil, même bouche.
  const coiffures = {
    queue: {
      plein: 1,
      cheveux:
        'M-12 -3C-14 2 -29 18 -27 5C-29 -6 -23 -13 -15 -12C-10 -23 13 -22 14.5 -8C9 -7 3 -9 0 -12C-1 -7 -6 -5 -12 -3Z',
    },
    carre: {
      plein: 1,
      cheveux:
        'M-6 14C-22 17 -21 -9 -13 -15C-5 -23 13 -21 14.5 -8C8 -8 2 -10 -1 -13C-3 -6 -3 6 -6 14Z',
    },
  };
  for (const v of Object.values(coiffures)) v.cheveux = new Path2D(v.cheveux);
  const allures = {
    g24: 'queue',
    rougg: 'carre',
    varg: 'queue',
    post: 'carre',
    anaph: 'queue',
    aesnon: 'carre',
    vih120: 'carre',
  };
  function patient(ans, couleur0, s, saut, mal, corps, id) {
    const couleur = mal ? erreur : couleur0;
    const t = tailleA(ans),
      v = coiffures[allures[id]] ?? ans;
    const tete = interpole(
        [
          [4, 16],
          [13, 15],
          [25, 14.5],
          [90, 14.5],
        ],
        ans,
      ),
      dos = interpole(
        [
          [60, 0],
          [90, 13],
        ],
        ans,
      );
    const pas = interpole(
        [
          [4, 11],
          [25, 17],
          [65, 15],
          [90, 8],
        ],
        ans,
      ),
      hanche = t * 0.42,
      epaule = t - tete * 2 - 7 - saut,
      large = interpole(
        [
          [4, 8],
          [25, 12],
          [90, 12],
        ],
        ans,
      );
    const groupe = (traits, ovales, alpha = 1) => {
      for (const passe of [0, 1]) {
        const plus = passe ? 0 : 4.4,
          teint = passe ? nuit : couleur;
        c.globalAlpha *= passe ? 1 / alpha : alpha;
        for (const [points, ep] of traits) trait(points, ep + plus, teint);
        for (const [ox, oy, rx, ry] of ovales) {
          c.fillStyle = teint;
          c.beginPath();
          c.ellipse(ox, oy, rx + plus / 2, ry + plus / 2, 0, 0, 7);
          c.fill();
        }
      }
    };
    // À l’arrêt, les pieds restent un peu écartés.
    const pose = s === 0 ? 0.28 : 0;
    const jambe = (k) => [
      [
        [0, -hanche],
        [k * pas * 0.45 + 3 * (pose ? 0.3 : 1), -hanche * 0.5],
        [k * pas, -4],
        [k * pas + 6, -3],
      ],
      7.5,
    ];
    const bras = (k) => [
      [
        [dos, -epaule + 5],
        [dos - k * pas * 0.4 - 2, -epaule + t * 0.17],
        [dos - k * pas * 0.8 + 5, -epaule + t * 0.3],
      ],
      6,
    ];
    const ventre = corps.ventre ?? 0,
      taille1 = -hanche - (epaule - hanche) * 0.34;
    groupe([jambe(-s - pose), bras(-s - pose)], [], 0.55);
    if (ans >= 78)
      trait(
        [
          [dos + 14 + s * 3, -hanche - 6],
          [dos + 19 + s * 3, -hanche - 9],
          [dos + 22 + s * 3, -hanche - 5],
          [dos + 24 + s * 3, -2],
        ],
        2.6,
        couleur,
      );
    groupe(
      [
        jambe(s + pose),
        [
          [
            [0, -hanche],
            [dos, -epaule + 7],
          ],
          large * 1.75,
        ],
      ],
      ventre ? [[7 + ventre * 2, taille1, 11 * ventre, 12 * ventre]] : [],
    );
    trait(
      [
        [dos * 0.35, -hanche - (epaule - hanche) * 0.32],
        [dos, -epaule + 7],
      ],
      large * 1.45,
      couleur,
    );
    if (ventre) {
      c.fillStyle = couleur;
      c.beginPath();
      c.ellipse(6 + ventre * 2, taille1, 9 * ventre, 10 * ventre, 0, 0, 7);
      c.fill();
    }
    const pansement = /^(t(jour|prop|sale|vieux)|rage|aes)/.test(id);
    const main = ventre
      ? [
          [
            [0, -epaule + 5],
            [-3, -epaule + t * 0.17],
            [12 + ventre * 5, taille1 + 3],
          ],
          6,
        ]
      : pansement
        ? [
            [
              [dos, -epaule + 5],
              [dos + 4, -epaule + t * 0.2],
              [dos + 21, -epaule + t * 0.13],
            ],
            6,
          ]
        : ans >= 78
          ? [
              [
                [dos, -epaule + 5],
                [dos + 6, -epaule + t * 0.16],
                [dos + 15 + s * 3, -hanche - 6],
              ],
              6,
            ]
          : bras(s + pose);
    groupe([main], []);
    if (pansement)
      trait(
        [
          [dos + 11, -epaule + t * 0.17],
          [dos + 16, -epaule + t * 0.148],
        ],
        7,
        '#ffe1a1',
      );
    visage(dos + 3, -epaule - tete - 4, tete / 15, v, couleur, mal);
  }
  // « corps.a » : âge en années. Les moins de six mois sont en berceau, puis à quatre pattes, debout à un an.
  function personnage(corps, id, x, couleur, cadence, saut, mal) {
    const ans = corps.a,
      s = Math.sin(cadence);
    c.save();
    c.translate(x, 0);
    peau = couleur;
    if (ans > 0.5 && ans < 4) {
      c.translate(0, -saut);
      bebe(0, echelle * 0.78, ans * 12, cadence, mal);
      c.restore();
      return;
    }
    c.translate(0, sol);
    c.scale(echelle, echelle);
    const ombre = c.createRadialGradient(0, 0, 0, 0, 0, 40);
    ombre.addColorStop(0, 'rgba(2,4,16,.9)');
    ombre.addColorStop(1, 'rgba(2,4,16,0)');
    c.save();
    c.translate(0, 2);
    c.scale(1, 0.16);
    c.fillStyle = ombre;
    c.fillRect(-40, -40, 80, 80);
    c.restore();
    if (ans <= 0.5) nouveauNe(couleur, saut, mal, id === 'prema' ? 0.8 : 1);
    else patient(ans, couleur, s, saut, mal, corps, id);
    c.restore();
  }
  function nouveauNe(couleur0, saut, mal, k) {
    const couleur = mal ? erreur : couleur0;
    // Chariot, bac transparent, bébé emmailloté.
    trait(
      [
        [-22, -34],
        [-17, -7],
        [17, -7],
        [22, -34],
      ],
      2.4,
      couleur,
    );
    for (const x of [-17, 17]) {
      c.beginPath();
      c.arc(x, -3.5, 3.6, 0, 7);
      c.fillStyle = nuit;
      c.fill();
      c.strokeStyle = couleur;
      c.lineWidth = 2;
      c.stroke();
    }
    c.beginPath();
    c.moveTo(-36, -66);
    c.lineTo(-30, -34);
    c.lineTo(30, -34);
    c.lineTo(36, -66);
    c.fillStyle = 'rgba(17,24,47,.85)';
    c.fill();
    c.save();
    c.translate(0, -44 - saut * 0.5);
    c.scale(k, k);
    c.fillStyle = nuit;
    c.strokeStyle = couleur;
    c.lineWidth = 2.4;
    c.beginPath();
    c.moveTo(6, -14);
    c.bezierCurveTo(-10, -20, -30, -10, -30, 0);
    c.bezierCurveTo(-30, 8, -8, 9, 6, 8);
    c.closePath();
    c.fill();
    c.stroke();
    c.globalAlpha *= 0.85;
    c.fillStyle = couleur;
    c.fill();
    c.globalAlpha /= 0.85;
    c.beginPath();
    c.arc(14, -9, 14.5, 0, 7);
    c.fillStyle = nuit;
    c.fill();
    c.stroke();
    c.lineWidth = 2;
    c.beginPath();
    c.moveTo(12, -23);
    c.quadraticCurveTo(4, -30, 11, -33);
    c.quadraticCurveTo(17, -32, 14, -27);
    c.stroke();
    c.translate(14, -8);
    c.scale(0.94, 0.94);
    regard(couleur, mal);
    c.restore();
    c.beginPath();
    c.moveTo(-36, -66);
    c.lineTo(-30, -34);
    c.lineTo(30, -34);
    c.lineTo(36, -66);
    c.lineJoin = 'round';
    c.strokeStyle = couleur;
    c.lineWidth = 2.2;
    c.stroke();
  }

  // Le centre, en silhouettes : 720 unités de large, 220 de haut, centré sur la scène.
  const lieu = {
    pleins:
      'M300 48H420V116H300Z M282 140H438V177H282Z' + // fenêtre et comptoir
      'M196 74H250V177H196Z M88 96H178V102H88Z M88 126H178V132H88Z' + // réfrigérateur, étagères
      'M478 54H546V122H478Z M566 150H690V158H566Z M574 158H582V177H574Z M674 158H682V177H674Z M566 150L584 126H604L594 150Z' + // calendrier, divan
      'M14 66H62V177H14Z',
    details:
      'M360 48V116M300 96H420M300 116V122H420V116M334 140V177M386 140V177M302 157H316M350 157H370M402 157H416' +
      'M196 108H250M204 84V98M204 118V136M212 146H236M212 158H236' +
      'M96 96V80H108V96M114 96V84H124V96M130 96V78H146V96M154 96V86H164V96M98 126V112H118V126M126 126V108H136V126M144 126V114H168V126' +
      'M478 68H546M488 78h8m8 0h8m8 0h8M488 90h8m8 0h8M520 90h8M488 102h8m8 0h8m8 0h8M488 112h8' +
      'M52 122v8M26 80H50V104H26ZM38 85V99M31 92H45' +
      'M310 140V130H322V140M328 140V126H336V140M342 140V130H350V140M396 140V122H414V140M396 128H414',
    lointains:
      'M306 96V84H316V74H328V96M334 96V80L342 70 350 80V96M366 96V78H378V96M384 96V86H394V72H406V96' +
      'M120 0V18M104 26L112 18H128L136 26ZM360 0V18M344 26L352 18H368L376 26ZM600 0V18M584 26L592 18H608L616 26Z',
  };
  const chemins = Object.fromEntries(Object.entries(lieu).map(([k, d]) => [k, new Path2D(d)]));
  const centre = (box) => (L * (box + 0.5)) / places;
  function taille() {
    const r = $('scene').getBoundingClientRect(),
      d = Math.min(2, devicePixelRatio || 1);
    L = r.width;
    H = r.height;
    if (!L || !H) return;
    toile.width = Math.round(L * d);
    toile.height = Math.round(H * d);
    c.setTransform(d, 0, 0, d, 0, 0);
    const u = H / 220,
      rail = 177 * u;
    sol = 203 * u;
    const haut = $('mesures').getBoundingClientRect().bottom - r.top + 8;
    $('salle').style.top = `${haut}px`;
    echelle = Math.max(
      0.5,
      Math.min(1.55, (sol - haut - (L < 620 ? 128 : H < 280 ? 50 : 92) - 8) / 130, L / places / 92),
    );
    let p;
    [fond, p] = calque(L, H, d);
    const mur = p.createLinearGradient(0, 0, 0, H);
    mur.addColorStop(0, `hsl(${teinte} 53% 19%)`);
    mur.addColorStop(1, `hsl(${teinte} 40% 7%)`);
    p.fillStyle = mur;
    p.fillRect(0, 0, L, H);
    const terre = p.createLinearGradient(0, rail, 0, H);
    terre.addColorStop(0, `hsl(${teinte} 52% 21%)`);
    terre.addColorStop(1, '#080d1a');
    p.fillStyle = terre;
    p.fillRect(0, rail, L, H - rail);
    p.save();
    p.translate(L / 2 - 360 * u, 0);
    p.scale(u, u);
    p.lineJoin = 'round';
    p.strokeStyle = voileAccent(0.27);
    p.lineWidth = 1.1;
    p.stroke(chemins.lointains);
    p.fillStyle = `hsl(${teinte} 37% 16%)`;
    p.fill(chemins.pleins);
    p.strokeStyle = `hsl(${teinte} 46% 36%)`;
    p.lineWidth = 1.4;
    p.stroke(chemins.pleins);
    p.strokeStyle = voileAccent(0.3);
    p.lineWidth = 1.1;
    p.stroke(chemins.details);
    p.stroke(chemins.lointains);
    p.restore();
    // Carrelage en perspective et deux rails, comme sur la piste.
    p.strokeStyle = voileAccent(0.18);
    p.lineWidth = 1.1;
    p.beginPath();
    for (let k = -14; k <= 14; k++) {
      p.moveTo(L / 2 + k * 30 * u, rail);
      p.lineTo(L / 2 + k * 52 * u, H);
    }
    p.moveTo(0, 188 * u);
    p.lineTo(L, 188 * u);
    p.stroke();
    p.strokeStyle = voileAccent(0.7);
    p.lineWidth = 1.8;
    p.beginPath();
    p.moveTo(0, rail);
    p.lineTo(L, rail);
    p.moveTo(0, 215 * u);
    p.lineTo(L, 215 * u);
    p.stroke();
    // Rideaux entre les places.
    for (let i = 1; i < places; i++) {
      const x = (L * i) / places,
        y0 = 30 * u;
      p.strokeStyle = voileAccent(0.4);
      p.lineWidth = 1.6;
      p.beginPath();
      p.moveTo(x, 0);
      p.lineTo(x, y0);
      for (const k of [-6, -2, 2, 6]) {
        p.moveTo(x + k, y0);
        p.bezierCurveTo(
          x + k - 3,
          y0 + (rail - y0) * 0.33,
          x + k + 3,
          y0 + (rail - y0) * 0.66,
          x + k,
          rail + 6 * u,
        );
      }
      p.stroke();
    }
    dessiner();
  }
  new ResizeObserver(taille).observe($('scene'));

  const marche = 1.1; // secondes pour entrer ou sortir
  function dessiner() {
    if (!L || !H || !fond) return;
    const enJeu = partie && !partie.finie,
      t = enJeu ? audio.currentTime : 0;
    const battue = enJeu ? (Math.max(0, t - partie.debut) * partie.bpm) / 60 : 0;
    const bat = calme || !enJeu ? 0 : Math.max(0, 1 - (battue % 1) * 2.6);
    const dernier = enJeu ? partie.drops.findLast((d) => d <= t) : undefined,
      drop = dernier === undefined || calme ? 0 : Math.max(0, 1 - (t - dernier) / 1.2);
    c.drawImage(fond, 0, 0, L, H);
    const force = bat * 0.1 + drop * 0.3;
    if (force > 0.01) {
      const g = c.createLinearGradient(0, H, 0, H * 0.45);
      g.addColorStop(0, voileAccent(force));
      g.addColorStop(1, voileAccent(0));
      c.fillStyle = g;
      c.fillRect(0, H * 0.45, L, H * 0.55);
    }
    // Un socle par place ; celui du patient appelé est éclairé.
    for (let i = 0; i < places; i++) {
      const x = centre(i),
        actif = enJeu && partie.actif?.box === i,
        rx = 46 * echelle;
      if (actif) {
        const g = c.createLinearGradient(0, 0, 0, sol);
        g.addColorStop(0, voileAccent(0.03));
        g.addColorStop(1, voileAccent(0.16));
        c.fillStyle = g;
        c.beginPath();
        c.moveTo(x - 14, 0);
        c.lineTo(x + 14, 0);
        c.lineTo(x + rx, sol + 2);
        c.lineTo(x - rx, sol + 2);
        c.fill();
      }
      c.beginPath();
      c.ellipse(x, sol + 2, rx, 7 * echelle, 0, 0, 7);
      c.fillStyle = 'rgba(9,15,34,.62)';
      c.fill();
      c.strokeStyle = actif ? accent : voileAccent(0.35);
      c.lineWidth = actif ? 2.4 : 1.4;
      c.stroke();
    }
    if (!enJeu) {
      // vitrine de l’écran d’accueil
      [
        ['g24', 30],
        ['roug1', 0.8],
        ['coeur', 68],
      ].forEach(([id, a], i) =>
        personnage(
          { ...cas[id].corps, a },
          id,
          centre(i),
          `hsl(${teintes[i]} 83% 77%)`,
          0,
          0,
          false,
        ),
      );
      return;
    }
    const souffle = calme ? 0 : Math.abs(Math.sin((battue * Math.PI) / 2)) * 1.6;
    for (const p of partie.sorties) {
      const q = (t - p.t1 - (p.issue === 'soigne' ? 0.35 : 0)) / marche;
      if (q > 1) continue;
      const x = centre(p.box) + (L + 60 - centre(p.box)) * Math.max(0, q) ** 1.4;
      c.globalAlpha = Math.min(1, 2 - 2 * q);
      // Bien soigné, le patient saute de joie avant de partir.
      const joie = q < 0 && !calme ? Math.abs(Math.sin((t - p.t1) * 18)) * 12 : 0;
      personnage(
        p.corps,
        p.id,
        x,
        p.issue === 'perdu' ? '#a9b4cc' : p.c,
        q > 0 ? battue * Math.PI : 0,
        joie,
        p.issue === 'perdu',
      );
      c.globalAlpha = 1;
    }
    for (const p of salle()) {
      const q = Math.min(1, (t - p.t0) / marche),
        arrive = 1 - (1 - q) ** 2;
      const x = -60 + (centre(p.box) + 60) * arrive,
        mal = t - p.choc < 0.9 && t >= p.choc;
      const tremble = mal && !calme && t - p.choc < 0.3 ? Math.sin(t * 90) * 4 : 0;
      personnage(
        p.corps,
        p.id,
        x + tremble,
        p.c,
        q < 1 ? battue * Math.PI : 0,
        souffle,
        partie.gele && partie.actif === p,
      );
    }
    const milieu = sol - 62 * echelle;
    for (const f of partie.vols) {
      // le soin part du bas de l’écran vers le patient
      const q = (t - f.t) / 0.24,
        x = centre(f.p.box);
      if (q < 0 || q > 1) continue;
      const y = H + (milieu - H) * q;
      petiteFiole(x, y, q * 6.28, f.p.c);
    }
    if (!calme)
      for (const s of [...partie.eclats, ...partie.drops.map((d) => ({ t: d, n: 26, x: L / 2 }))]) {
        const q = (t - s.t) / (s.n ? 0.72 : 0.4);
        if (q < 0 || q > 1) continue;
        const x = s.x ?? centre(s.p.box),
          r = 52 * echelle;
        c.globalAlpha = 0.95 * (1 - q);
        if (!s.n) {
          c.beginPath();
          c.arc(x, milieu, r * (1.15 - 0.2 * q), 0, 7);
          c.strokeStyle = s.p.c;
          c.lineWidth = 4;
          c.stroke();
        }
        for (let k = 0; k < s.n; k++) {
          const a = (k * Math.PI * 2) / s.n + 0.2,
            d = r + 10 + q * (s.n > 14 ? 190 : 60),
            f = 8 + 9 * q;
          trait(
            [
              [x + Math.cos(a) * d, milieu + Math.sin(a) * d],
              [x + Math.cos(a) * (d + f), milieu + Math.sin(a) * (d + f)],
            ],
            3.4,
            s.n > 14 ? accent : '#ffdf95',
          );
        }
        c.globalAlpha = 1;
      }
    // Jauges d’attente.
    for (const p of salle()) {
      const b = $('salle').children[p.box],
        part = Math.max(0, p.reste / p.patience);
      b.querySelector('.jauge b').style.transform = `scaleX(${part})`;
      b.classList.toggle('presse', p !== partie.actif && part < 0.3);
    }
  }
  (function image() {
    requestAnimationFrame(image);
    if (partie && !partie.finie && !enPause) dessiner();
  })();

  // ---------- Commandes ----------
  const appui = (el, f) => {
    el.addEventListener('pointerdown', (e) => {
      if (e.button === 0) {
        e.preventDefault();
        f(e);
      }
    });
    el.addEventListener('click', (e) => {
      if (e.detail === 0) f(e);
    });
  };
  appui($('reponses'), (e) => {
    const b = e.target.closest('button');
    if (b)
      repondre(rangees[$('reponses').dataset.nom].find(([k]) => String(k) === b.dataset.rep)[0]);
  });
  const jouable = () => partie && !partie.finie && !enPause;
  appui($('salle'), (e) => {
    const b = e.target.closest('.box');
    if (b && jouable()) appeler(partie.boxes[b.dataset.i]);
  });
  $('continuer').onclick = continuer;
  $('niveaux').onclick = (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    choisir(Number(b.dataset.n));
    $('niveaux').children[rang].focus();
  };
  function choisir(i) {
    rang = i;
    niveau = niveaux[i];
    montrer();
    accueillir();
  }
  $('jouer').onclick = lancer;
  $('encore').onclick = () => performance.now() - finA > 600 && lancer();
  $('autre').onclick = () => {
    if (performance.now() - finA < 600) return;
    choisir(1 - rang);
    lancer();
  };
  // L’écran de pause est commun à tous les jeux (src/pause.js).
  let enPause = false;
  const montrerPause = createPauseScreen($('scene'), {
    resume: () => pauser(false),
    quit: quitter,
    button: $('pause'),
  });
  function pauser(oui) {
    if (!partie || partie.finie || oui === enPause) return;
    enPause = oui;
    montrerPause(oui);
    holdClock(audio, oui);
  }
  $('pause').onclick = () => pauser(!enPause);
  // Le drapeau et sa fiche sont communs à tous les jeux (src/retours.js).
  createFeedback({
    place: document.querySelector('.controls'),
    pause: pauser,
    card: () => partie?.actif && [partie.actif.dit, $('nom').textContent].filter(Boolean).join(' : '),
    says: '#retour',
  });
  function quitter() {
    partie = null;
    enPause = false;
    montrerPause(false);
    musique.releasePad();
    $('pause').disabled = true;
    $('accueil').hidden = false;
    for (let i = 0; i < places; i++) poserCarte(i);
    dire('');
    montrer();
    accueillir();
    dessiner();
  }
  $('son').onclick = () => {
    muet = !muet;
    retenirSon(!muet);
    $('son').setAttribute('aria-pressed', String(!muet));
    if (audio) musique.bus.gain.setTargetAtTime(muet ? 0 : 0.62, audio.currentTime, 0.02);
  };
  $('plein').hidden = !document.fullscreenEnabled;
  const pleinEcran = () => {
    if (!document.fullscreenEnabled) return;
    (document.fullscreenElement
      ? document.exitFullscreen()
      : document.documentElement.requestFullscreen()
    ).catch(() => {});
  };
  $('plein').onclick = pleinEcran;
  document.addEventListener('visibilitychange', () => document.hidden && pauser(true));
  document.addEventListener('keydown', (e) => {
    if (e.ctrlKey || e.metaKey || e.altKey || e.repeat) return;
    const touche = e.key.toLowerCase();
    if (touche === 'f') {
      e.preventDefault();
      pleinEcran();
      return;
    }
    if (!partie || partie.finie) return;
    if (touche === 'escape') {
      e.preventDefault();
      pauser(!enPause);
      return;
    }
    if (enPause) return;
    if (partie.gele) {
      if (touche === 'enter') {
        e.preventDefault();
        continuer();
      }
      return;
    }
    // Les chiffres appellent un patient, sauf quand la question porte sur le nombre de doses. La position compte autant que le caractère (AZERTY).
    const n = /^[1-3]$/.test(e.key) ? e.key : /^(?:Digit|Numpad)([1-3])$/.exec(e.code)?.[1];
    const doses = partie.actif?.etape === 'doses';
    if (n) {
      e.preventDefault();
      doses ? repondre(Number(n)) : appeler(partie.boxes[n - 1]);
      return;
    }
    const fleche = { arrowleft: '←', arrowright: '→', arrowup: '↑', arrowdown: '↓' }[touche];
    if (!fleche) return;
    e.preventDefault();
    const rep = !doses && rangees[rangeeDe(partie.actif)].find((x) => x[2] === fleche);
    if (rep) repondre(rep[0]);
  });
  function accueillir() {
    mesurer();
    $('nomNiveau').textContent = sauve.jours[rang]
      ? `${niveau.nom}, ${lendemain().replace('J', 'j')}`
      : niveau.nom;
    $('niveaux').innerHTML = niveaux
      .map(
        (v, i) =>
          `<button type="button" data-n="${i}" aria-pressed="${i === rang}">${v.nom}<small>${connus(v)} / ${v.cas.length} sues</small></button>`,
      )
      .join('');
    $('reprise').textContent = niveau.dit;
    reglerAide(`${cle}-${rang}`, () => partie && !partie.finie && montrer());
  }
  $('salle').innerHTML = Array.from(
    { length: places },
    (_, i) => `<button class="box" type="button" data-i="${i}" disabled></button>`,
  ).join('');
  montrer();
  accueillir();
}
