'use strict';

// Noms commerciaux et part de chacun, en %, parmi les boîtes de marque délivrées en pharmacie de ville de
// 2023 à 2025 (Open Medic, Assurance Maladie). Un nom sous 5 % n’est pas montré. Les déclinaisons d’un même
// nom sont réunies : Mono-Tildiem et Bi-Tildiem comptent avec Tildiem. La part règle la taille du nom.
// 0 : ancien nom, plus délivré mais encore employé, montré en petit.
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
};
