'use strict';

// Les règles de « La cure » : une chimiothérapie, du feu vert à ce qu’elle laisse des années plus tard.
// Rien n’est écrit d’avance : le patient a des chiffres, et la bonne réponse en est déduite ici.
// Sources, désaccords et oublis volontaires : contenu-cure-chimio.md.
const CURE = (() => {
  // « organes » : ce qu’on regarde avant ; « aussi » : vrai, mais ce n’est pas ce qui peut l’interdire.
  // « total » : la dose cumulée d’une vie, en mg/m².
  const MEDICAMENTS = {
    doxorubicine: { nom: 'Doxorubicine', organes: ['coeur'], aussi: ['foie'], total: 550 },
    epirubicine: { nom: 'Épirubicine', organes: ['coeur'], aussi: ['foie'], total: 900 },
    cisplatine: { nom: 'Cisplatine', organes: ['reins', 'oreilles'], aussi: ['nerfs'] },
    carboplatine: { nom: 'Carboplatine', organes: ['reins'], aussi: ['oreilles'] },
    bleomycine: { nom: 'Bléomycine', organes: ['poumons'], aussi: ['reins'] },
    fluorouracile: { nom: 'Fluorouracile', court: '5‑FU', organes: ['foie'], aussi: ['coeur'] },
    capecitabine: { nom: 'Capécitabine', organes: ['foie'], aussi: ['coeur', 'reins'] },
    irinotecan: { nom: 'Irinotécan', organes: ['foie'], aussi: [] },
    oxaliplatine: { nom: 'Oxaliplatine', organes: ['nerfs'], aussi: ['reins'] },
    cyclophosphamide: { nom: 'Cyclophosphamide', organes: ['vessie'], aussi: ['reins', 'coeur'] },
    ifosfamide: { nom: 'Ifosfamide', organes: ['vessie'], aussi: ['reins'] },
    methotrexate: {
      nom: 'Méthotrexate',
      precision: 'à forte dose',
      sansMarque: true,
      organes: ['reins'],
      aussi: ['foie', 'poumons'],
    },
    paclitaxel: { nom: 'Paclitaxel', organes: ['nerfs'], aussi: ['foie'] },
    docetaxel: { nom: 'Docétaxel', organes: ['nerfs'], aussi: ['foie'] },
    vincristine: { nom: 'Vincristine', organes: ['nerfs'], aussi: ['foie'] },
    cytarabine: { nom: 'Cytarabine', organes: [], aussi: [] },
    mitomycine: { nom: 'Mitomycine C', organes: [], aussi: [] },
    gemcitabine: { nom: 'Gemcitabine', organes: [], aussi: [] },
  };
  const ORGANES = ['oreilles', 'poumons', 'coeur', 'foie', 'reins', 'vessie', 'nerfs'];

  // ---------- 1. Feu vert ----------
  // Rend [ce qu’on fait, pourquoi]. D’abord ce qui interdit, puis ce qui fait attendre, puis ce qui fait baisser.
  function decider(x) {
    const { total } = MEDICAMENTS[x.med];
    if (x.fevg < 50) return ['changer', 'fevg'];
    if (total && x.recu + x.dose > total) return ['changer', 'cumul'];
    if (x.med === 'cisplatine' && x.clairance < 60) return ['changer', 'rein'];
    if (x.med === 'cisplatine' && x.sourd) return ['changer', 'oreille'];
    if (x.dlco < 60) return ['changer', 'poumon'];
    if (x.uracile >= 150) return ['changer', 'dpdNulle'];
    if (x.nerfs === 2) return ['changer', 'nerfsGene'];
    if (x.uracile === null) return ['reporter', 'dpdInconnue'];
    if (x.temp >= 38.3) return ['reporter', 'fievre'];
    if (x.pnn < 1) return ['reporter', 'neutro'];
    if (x.plaquettes < 50) return ['reporter', 'plaquettes'];
    if (x.sang) return ['reporter', 'vessie'];
    if (x.avec) return ['reporter', 'interaction'];
    if (x.conserve === false) return ['reporter', 'fertilite'];
    if (x.uracile >= 16) return ['baisser', 'dpdFaible'];
    if (x.med === 'carboplatine' && x.clairance < 60) return ['baisser', 'reinCarbo'];
    if (x.gilbert) return ['baisser', 'gilbert'];
    if (x.nerfs === 1) return ['baisser', 'nerfsLegers'];
    return ['donner', 'ok'];
  }

  // ---------- 3. Les 21 jours ----------
  // Les neutrophiles pendant une cure de 21 jours, en G/L : au plus bas vers le dixième jour. « lente » : une moelle
  // qui ne remonte pas.
  const PLUS_BAS = 10;
  function neutrophiles(jour, creux = 0.2, lente = false) {
    const d = jour - PLUS_BAS,
      haut = 4 - creux;
    return creux + haut * (1 - Math.exp(-((d / (d < 0 ? 3.9 : lente ? 27 : 5.2)) ** 2)));
  }
  const JOURS = Array.from({ length: 21 }, (_, i) => i + 1);
  const NADIR = { justes: [7, 8, 9, 10, 11, 12, 13, 14], proches: [5, 6, 15] };
  // Que faire au téléphone : l’urgence d’abord, puis la cure suivante, et sinon rassurer.
  function repondre(x) {
    if (x.lyse) return ['hopital', 'lyse'];
    if (x.saigne) return ['hopital', 'saigne'];
    if (x.selles >= 7) return ['hopital', 'diarrhee'];
    if (x.temp >= 38.3) {
      if (x.grave) return ['hopital', 'choc'];
      if (x.longue) return ['hopital', 'longue'];
      if (x.pnn === undefined) return ['hopital', 'inconnu'];
      if (x.mascc >= 21) return ['maison', 'basRisque'];
      return ['hopital', 'hautRisque'];
    }
    if (x.jour === 21) {
      if (x.pnn < 1) return ['decaler', 'neutro'];
      if (x.plaquettes < 50) return ['decaler', 'plaquettes'];
      return ['rassurer', 'prete'];
    }
    return ['rassurer', x.cheveux ? 'cheveux' : 'silence'];
  }

  // ---------- 4. Des minutes aux années ----------
  // « justes » : les sources les plus courantes ; « proches » : défendable, jamais compté faux.
  const TEMPS = ['minutes', 'heures', 'jours', 'semaines', 'mois', 'annees'];
  const DELAIS = {
    allergie: { justes: ['minutes'], proches: ['heures'] },
    cholinergique: { justes: ['minutes', 'heures'], proches: [] },
    gorge: { justes: ['minutes', 'heures'], proches: ['jours'] },
    vomitTot: { justes: ['heures'], proches: ['minutes'] },
    vomitTard: { justes: ['jours'], proches: [] },
    lyse: { justes: ['heures', 'jours'], proches: [] },
    rein: { justes: ['jours'], proches: ['semaines'] },
    mucite: { justes: ['jours', 'semaines'], proches: [] },
    neutro: { justes: ['jours', 'semaines'], proches: [] },
    diarrhee: { justes: ['jours'], proches: ['semaines'] },
    cheveux: { justes: ['semaines'], proches: [] },
    mains: { justes: ['semaines'], proches: ['jours', 'mois'] },
    nerfs: { justes: ['mois'], proches: ['semaines'] },
    poumon: { justes: ['mois'], proches: ['semaines'] },
    coeur: { justes: ['mois', 'annees'], proches: [] },
    leucemie: { justes: ['annees'], proches: ['mois'] },
  };

  return {
    MEDICAMENTS,
    ORGANES,
    decider,
    neutrophiles,
    PLUS_BAS,
    JOURS,
    NADIR,
    repondre,
    TEMPS,
    DELAIS,
  };
})();
