'use strict';

// Noms commerciaux et part de chacun, en %, parmi les boîtes de marque délivrées en pharmacie de ville de
// 2023 à 2025 (Open Medic, Assurance Maladie). Un nom sous 5 % n’est pas montré. Les déclinaisons d’un même
// nom sont réunies : Mono-Tildiem et Bi-Tildiem comptent avec Tildiem. La part règle la taille du nom.
// 0 : nom absent des données mais employé (ancien, sans ordonnance, ou réservé à l’hôpital), montré en petit.
// Calcul : /mnt/project-files/mini-jeux/medicaments/marques/marques.py
const marques = {
  Furosémide: { Lasilix: 100 },
  Bumétanide: { Burinex: 100 },
  Hydrochlorothiazide: { Esidrex: 100 },
  Indapamide: { Fludex: 100 },
  Spironolactone: { Aldactone: 100 },
  Éplérénone: { Inspra: 100 },
  Finérénone: { Kerendia: 100 }, // absente des données, nom unique
  Amiloride: { Modamide: 100 },
  Bisoprolol: { Cardensiel: 67, Bisoce: 24, Detensiel: 9 },
  Métoprolol: { Lopressor: 48, Seloken: 46, Selozok: 6 },
  Nébivolol: { Temerit: 78, Nebilox: 22 },
  Propranolol: { Avlocardyl: 0 }, // Hemangiol, seul délivré, est réservé aux hémangiomes du nourrisson
  Carvédilol: { Kredex: 100 },
  Labétalol: { Trandate: 100 },
  Sotalol: { Sotalex: 100 },
  Ramipril: { Triatec: 100 },
  Périndopril: { Coversyl: 100 },
  Énalapril: { Renitec: 100 },
  Valsartan: { Tareg: 100 },
  Candésartan: { Atacand: 57, Kenzen: 43 },
  Losartan: { Cozaar: 100 },
  Amlodipine: { Amlor: 100 },
  Nifédipine: { Adalate: 0 },
  Nicardipine: { Loxen: 100 },
  Lercanidipine: { Lercan: 80, Zanidip: 20 },
  Vérapamil: { Isoptine: 100 },
  Diltiazem: { Tildiem: 100 },
  // Sang. Les médicaments réservés à l’hôpital ne sont pas dans les données : un seul nom chacun.
  Aspirine: { Kardégic: 81, Resitune: 13, Aspégic: 6 },
  Clopidogrel: { Plavix: 100 },
  Prasugrel: { Efient: 100 },
  Ticagrélor: { Brilique: 100 },
  Tirofiban: { Agrastat: 100 },
  'Héparine sodique': { Choay: 100 },
  'Héparine calcique': { Calciparine: 100 },
  Énoxaparine: { Lovenox: 89, Inhixa: 11 },
  Tinzaparine: { Innohep: 100 },
  Daltéparine: { Fragmine: 100 },
  Fondaparinux: { Arixtra: 100 },
  Danaparoïde: { Orgaran: 100 },
  Argatroban: { Arganova: 100 },
  Warfarine: { Coumadine: 100 },
  Fluindione: { Previscan: 100 },
  Acénocoumarol: { Sintrom: 100 },
  Apixaban: { Eliquis: 100 },
  Rivaroxaban: { Xarelto: 100 },
  Dabigatran: { Pradaxa: 100 },
  Altéplase: { Actilyse: 100 },
  Ténectéplase: { Metalyse: 100 },
  // Douleur et inflammation. Advil compte Advilmed, Zamudol compte Orozamudol, Skenan et Actiskenan restent
  // deux noms : l’un agit longtemps, l’autre tout de suite.
  Ibuprofène: { Spifen: 81, Advil: 17, Nurofen: 0 },
  Kétoprofène: { Kétum: 47, Profénid: 30, Profémigr: 17, Toprec: 6 },
  Flurbiprofène: { Antadys: 100 },
  Naproxène: { Antalnox: 59, Apranax: 20, Naprosyne: 19 },
  Diclofénac: { Voltarène: 65, Flector: 35 },
  Célécoxib: { Celebrex: 100 },
  Étoricoxib: { Arcoxia: 100 },
  Hydrocortisone: { Roussel: 100 }, // vendue sous son propre nom, suivi du laboratoire
  Prednisone: { Cortancyl: 100 },
  Prednisolone: { Solupred: 65, Hydrocortancyl: 35 },
  Méthylprednisolone: { Solumédrol: 57, Médrol: 43 },
  Dexaméthasone: { Dectancyl: 100 },
  Bétaméthasone: { Diprostène: 89, Célestène: 10 },
  Paracétamol: { Doliprane: 76, Dafalgan: 18, Efferalgan: 6 },
  Néfopam: { Acupan: 100 },
  Codéine: { 'Dafalgan codéine': 59, Codoliprane: 21, Klipal: 18 }, // toujours avec du paracétamol
  Tramadol: { Ixprim: 29, Zamudol: 23, Monocrixo: 17, Topalgic: 15, Takadol: 6 },
  'Poudre d’opium': { Lamaline: 51, Izalgi: 49 },
  Morphine: { Actiskenan: 53, Skenan: 43 },
  Oxycodone: { Oxynorm: 94, Oxycontin: 5 },
  Hydromorphone: { Sophidone: 100 },
  Fentanyl: { Durogesic: 50, Actiq: 28, Pecfent: 12 },
  Méthadone: { Zoryon: 0 }, // délivrée presque toujours sous son propre nom
  Buprénorphine: { Subutex: 94, Orobupré: 5 },
  Naloxone: { Nyxoid: 63, Prenoxad: 37, Narcan: 0 },
};
