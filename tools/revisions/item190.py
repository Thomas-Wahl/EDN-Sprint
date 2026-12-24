"""Item 190 · Fièvre prolongée."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

PILLY = ("CMIT · ECN Pilly, item 190 Fièvre prolongée", "https://www.infectiologie.com")
SNFMI = ("Collège des enseignants de médecine interne · Référentiel, item 190 Fièvre prolongée", "https://www.snfmi.org")

LOT = Lot(items=[190], theme={190: "infectio"}, icone={190: "fever"}, etiquette={190: "Fièvre prolongée"})
C = LOT.cartes.append

C(Carte("fpro-definition", "190-01", "seuils", "Définition de la fièvre prolongée", "slider", 1,
    "Durée minimale d’une fièvre pour la dire prolongée (en semaines) ?",
    ["3 semaines"],
    ["Inexpliquée", "38 °C"],
    "Définition de Petersdorf",
    "Fièvre prolongée classique : température supérieure à 38 °C évoluant depuis plus de 3 semaines (20 jours), sans diagnostic malgré un bilan initial (définition de Petersdorf modifiée, autrefois avec 1 semaine d’hospitalisation). Rechercher d’abord une fausse fièvre (fièvre factice, erreur de mesure) et une hyperthermie physiologique (exercice, ovulation).",
    PILLY, saisie=curseur("Durée", 3, 1, 8, 1, "semaines")))
C(Carte("fpro-categories", "190-02", "etiologies", "Grandes catégories de causes", "multi", 1,
    "Trois grandes catégories de causes de fièvre prolongée ?",
    ["Infections, cancers, maladies inflammatoires"],
    ["Néoplasie", "Systémique"],
    "Trois catégories",
    "Trois grandes catégories de causes : infections (environ 20 à 30 %), cancers et hémopathies (10 à 20 %), maladies inflammatoires et systémiques (20 à 30 %). S’y ajoutent les causes diverses (fièvre médicamenteuse, maladie thromboembolique, thyroïdite, fièvre factice). Une part importante reste sans diagnostic (jusqu’à 30 à 50 % dans les séries récentes), le plus souvent de bon pronostic.",
    SNFMI, saisie=multiple("+Infections", "+Cancers et hémopathies", "+Maladies inflammatoires", "Maladies psychiatriques", "Carences vitaminiques")))
C(Carte("fpro-clinique", "190-03", "signes", "Enquête clinique", "multi", 2,
    "Éléments à rechercher à l’interrogatoire d’une fièvre prolongée ?",
    ["Voyages et expositions animales"],
    ["Médicaments", "Entourage"],
    "Interrogatoire",
    "Interrogatoire : terrain (immunodépression, valve, prothèse), voyages, contact animal, profession, contage tuberculeux, comportements à risque (sexuels, drogues), médicaments récents, courbe thermique, signes associés (sueurs, amaigrissement, arthralgies, céphalées). Examen complet et répété : souffle cardiaque, adénopathies, splénomégalie, éruption, foyers dentaires et ORL, artères temporales, toucher rectal, examen des seins et des testicules, palpation thyroïdienne.",
    PILLY, saisie=multiple("+Voyages", "+Contact animal", "+Prise médicamenteuse récente", "+Contage tuberculeux", "Groupe sanguin", "Pointure de chaussures")))
C(Carte("fpro-infections", "190-04", "germes", "Infections responsables de fièvre prolongée", "multi", 1,
    "Infections classiques de fièvre prolongée ?",
    ["Tuberculose"],
    ["Hémocultures répétées", "Foyer collecté"],
    "Infections chroniques",
    "Principales infections : tuberculose (surtout extrapulmonaire), endocardite infectieuse (y compris à hémocultures négatives : Coxiella, Bartonella), abcès profonds (hépatique, rénal, pelvien, dentaire), infections de matériel, infections virales (VIH, EBV, CMV, hépatites), infections ostéo-articulaires (spondylodiscite), parasitoses (paludisme, leishmaniose viscérale, amœbose hépatique), zoonoses (brucellose, fièvre Q, bartonellose), infections urinaires hautes et prostatite.",
    PILLY, saisie=multiple("+Tuberculose", "+Endocardite infectieuse", "+Abcès profond", "+Primo-infection VIH", "Cystite simple", "Rhinopharyngite")))
C(Carte("fpro-non-infectieuses", "190-05", "etiologies", "Causes non infectieuses de fièvre prolongée", "match", 2,
    "Associez chaque catégorie à son exemple de fièvre prolongée.",
    ["Hémopathie → lymphome"],
    ["Vascularite", "Médicament"],
    "Non infectieuses",
    "Causes non infectieuses : néoplasiques (lymphomes hodgkiniens et non hodgkiniens, leucémies, cancer du rein, métastases hépatiques, cancer du côlon), inflammatoires (maladie de Horton et pseudo-polyarthrite rhizomélique chez le sujet âgé, maladie de Still de l’adulte, lupus, vascularites, sarcoïdose, maladies inflammatoires de l’intestin), maladie thromboembolique, fièvre médicamenteuse, thyroïdite de De Quervain, maladies auto-inflammatoires (fièvre méditerranéenne familiale), fièvre factice.",
    SNFMI, saisie=appariement(("Hémopathie", "Lymphome"), ("Tumeur solide", "Cancer du rein"), ("Vascularite", "Maladie de Horton"), ("Médicament", "Fièvre médicamenteuse"))))
C(Carte("fpro-imagerie", "190-06", "imagerie", "Imagerie de la fièvre prolongée", "order", 2,
    "Ordonnez l’imagerie devant une fièvre prolongée inexpliquée.",
    ["Radiographie thoracique et échographie d’abord"],
    ["TEP-FDG", "Scanner"],
    "Hiérarchiser",
    "Première ligne : radiographie thoracique et échographie abdominale (ou d’emblée scanner thoraco-abdomino-pelvien injecté). Échocardiographie si suspicion d’endocardite (transthoracique puis transœsophagienne). En cas d’échec du bilan de première ligne : TEP-scanner au 18FDG, examen clé qui oriente vers un foyer infectieux, néoplasique ou inflammatoire (aortite, vascularite des gros vaisseaux) et guide une biopsie. Imagerie orientée : IRM rachidienne (spondylodiscite), panoramique dentaire.",
    PILLY, saisie=ordre("Radiographie thoracique", "Scanner thoraco-abdomino-pelvien", "Échocardiographie selon le contexte", "TEP-scanner au FDG")))
C(Carte("fpro-demarche", "190-07", "methodologie", "Hiérarchisation des examens", "truefalse", 2,
    "Vrai ou faux sur la démarche devant une fièvre prolongée ?",
    ["Pas d’antibiothérapie d’épreuve à l’aveugle"],
    ["Hémocultures", "Biopsie"],
    "Pas d’épreuve",
    "Démarche : bilan de première intention (hémogramme et frottis, CRP, électrophorèse des protéines, bilan hépatique, LDH, CPK, TSH, bandelette et ECBU, hémocultures répétées avant tout antibiotique, sérologies VIH, VHB, VHC, EBV, CMV, IGRA ou intradermoréaction, radiographie thoracique). Seconde intention orientée : TEP-FDG, biopsie d’artère temporale (après 50 ans), biopsie ostéomédullaire, biopsie hépatique. Pas de traitement d’épreuve à l’aveugle (antibiotiques, corticoïdes) chez un patient stable : il décapite le diagnostic.",
    SNFMI, saisie=vrai_faux("V Les hémocultures sont prélevées avant tout antibiotique | Les hémocultures sont prélevées après l’antibiotique", "V La biopsie d’artère temporale se discute après 50 ans | La biopsie d’artère temporale se discute avant 30 ans", "F Une corticothérapie d’épreuve précède le bilan | Le bilan précède toute corticothérapie", "F Une antibiothérapie d’épreuve est recommandée si le patient est stable | Une antibiothérapie d’épreuve est à éviter si le patient est stable")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "fpro-clinique": "edn-190-03-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("fpro-w-cat", "190-02", "etiologies", "Catégories de causes", "single", 6,
    "Maladie de Still, artérite à cellules géantes : catégorie de cause de fièvre prolongée ?",
    ["Maladies inflammatoires"],
    ["Systémique", "Sans germe", "Corticosensible"],
    "Catégorie",
    "Fièvre prolongée (> 3 semaines) : infections, cancers et hémopathies, maladies inflammatoires (vascularites, connectivites, Still) ; plus rarement thrombose, médicaments, fièvre factice.",
    PILLY, saisie=unique("+Maladies inflammatoires", "Infections", "Cancers", "Causes factices et médicamenteuses")))
C(Carte("fpro-w-clin", "190-03", "signes", "Enquête clinique", "single", 6,
    "Fièvre prolongée : signe d’examen à rechercher de façon répétée ?",
    ["Souffle cardiaque nouveau"],
    ["Endocardite", "Auscultation", "Valve"],
    "Foyer à rechercher",
    "Enquête clinique : interrogatoire (voyages, animaux, médicaments, prothèses), examen répété : souffle cardiaque, adénopathies, splénomégalie, artères temporales, peau, articulations, aires ganglionnaires.",
    SNFMI, saisie=unique("+Souffle cardiaque nouveau", "Réflexe rotulien", "Acuité visuelle", "Mesure de la pression intraoculaire au tonomètre")))
C(Carte("fpro-w-inf", "190-04", "germes", "Infections de fièvre prolongée", "single", 6,
    "Fièvre prolongée, sueurs nocturnes, toux, migrant récent : infection à évoquer ?",
    ["Tuberculose"],
    ["Mycobactérie", "Crachats", "Radiographie thoracique"],
    "Infection pulmonaire chronique",
    "Infections de fièvre prolongée : tuberculose, endocardite, abcès profonds, VIH, infections osseuses, brucellose, fièvre Q, leishmaniose viscérale (voyageur), infections de prothèse.",
    PILLY, saisie=unique("+Tuberculose", "Grippe", "Pneumocoque", "Rhinopharyngite virale à rhinovirus")))
C(Carte("fpro-w-noninf", "190-05", "etiologies", "Causes non infectieuses", "single", 6,
    "Fièvre prolongée, prurit, adénopathies, sujet jeune : hémopathie à évoquer ?",
    ["Lymphome de Hodgkin"],
    ["Sueurs", "Médiastin", "Biopsie ganglionnaire"],
    "Hémopathie lymphoïde",
    "Causes non infectieuses : lymphomes (Hodgkin : fièvre, sueurs, prurit), cancer du rein, maladie de Still, artérite à cellules géantes, lupus, maladie thromboembolique, fièvre médicamenteuse.",
    SNFMI, saisie=unique("+Lymphome de Hodgkin", "Myélome", "Thalassémie", "Leucémie lymphoïde chronique du sujet âgé")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("fpro-f-cli1", "190-03", "methodologie", "Fièvre prolongée : courbe", "single", 5,
    "Fièvre prolongée : outil simple pour caractériser le profil fébrile ?",
    ["Courbe thermique"],
    ["Relevés", "Profil"],
    "Enquête",
    "Fièvre prolongée : interrogatoire (voyages, animaux, comportements à risque, médicaments, antécédents), courbe thermique (ondulante, intermittente, en plateau), examen complet et répété (souffle, adénopathies, peau, fond d’œil, articulations).",
    PILLY, saisie=unique("+Courbe thermique", "Thermomètre frontal", "CRP quotidienne", "Hémocultures répétées")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("fpro-d-inf1", "190-04", "etiologies", "Fièvre prolongée infectieuse", "multi", 4,
    "Fièvre prolongée : causes infectieuses classiques ?",
    ["Tuberculose, endocardite, abcès profonds"],
    ["Hémocultures", "Foyer caché"],
    "Infections",
    "Causes infectieuses de fièvre prolongée : tuberculose (surtout extrapulmonaire), endocardite (y compris à hémocultures négatives), abcès profonds, infections ostéo-articulaires, infections urinaires hautes et prostatite, infections sur matériel, VIH, CMV/EBV, brucellose, fièvre Q, leishmaniose viscérale, amœbose hépatique, paludisme.",
    PILLY, saisie=multiple("+Tuberculose extrapulmonaire", "+Endocardite", "+Abcès profond", "Rhinopharyngite", "Varicelle")))
C(Carte("fpro-d-inf2", "190-04", "etiologies", "Fièvre au retour", "single", 5,
    "Fièvre prolongée, splénomégalie, pancytopénie après séjour méditerranéen : cause ?",
    ["Leishmaniose viscérale"],
    ["Phlébotome", "Moelle"],
    "Parasite",
    "Leishmaniose viscérale : fièvre, splénomégalie, pancytopénie, hypergammaglobulinémie ; pourtour méditerranéen.",
    PILLY, saisie=unique("+Leishmaniose viscérale", "Amœbose hépatique", "Bilharziose", "Trichinose")))
C(Carte("fpro-d-ni1", "190-05", "etiologies", "Fièvre prolongée non infectieuse", "multi", 4,
    "Fièvre prolongée : causes inflammatoires ?",
    ["Maladie de Still, artérite à cellules géantes, MICI"],
    ["Systémique", "Auto-inflammatoire"],
    "Inflammation",
    "Causes non infectieuses : néoplasies (lymphomes, cancer du rein), maladies inflammatoires (maladie de Still de l’adulte, artérite à cellules géantes, pseudo-polyarthrite rhizomélique chez le sujet âgé, lupus, vascularites, sarcoïdose, maladies inflammatoires de l’intestin), maladies auto-inflammatoires (fièvre méditerranéenne familiale), médicaments, maladie thromboembolique.",
    SNFMI, saisie=multiple("+Maladie de Still de l’adulte", "+Artérite à cellules géantes", "+Maladie de Crohn", "Arthrose digitale", "Ostéoporose")))
C(Carte("fpro-d-ni2", "190-05", "etiologies", "Fièvre périodique", "single", 5,
    "Accès fébriles de 1 à 3 jours avec douleurs abdominales, origine méditerranéenne : diagnostic ?",
    ["Fièvre méditerranéenne familiale"],
    ["MEFV", "Colchicine"],
    "Auto-inflammation",
    "FMF : maladie auto-inflammatoire (MEFV), accès brefs de fièvre et de sérite ; colchicine prévient l’amylose AA.",
    SNFMI, saisie=unique("+Fièvre méditerranéenne familiale", "Maladie de Still de l’adulte", "Lupus systémique", "Maladie de Horton")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("fpro-b-cat2", "190-02", "etiologies", "Fièvre prolongée inexpliquée", "single", 5,
    "Fièvre prolongée : part restant sans diagnostic ?",
    ["30 à 50 %"],
    ["Séries récentes", "Pronostic"],
    "Proportion",
    "Dans les séries récentes, 30 à 50 % des fièvres prolongées restent sans diagnostic, avec en général un bon pronostic.",
    SNFMI, saisie=unique("+30 à 50 %", "Moins de 5 %", "Plus de 80 %", "10 %")))
C(Carte("fpro-b-cat3", "190-02", "etiologies", "Causes diverses", "single", 5,
    "Fièvre prolongée de cause diverse classique ?",
    ["Fièvre médicamenteuse"],
    ["Arrêt", "Iatrogénie"],
    "Diverses",
    "Causes diverses : fièvre médicamenteuse (régressant à l’arrêt), maladie thromboembolique, thyroïdite subaiguë, fièvre factice.",
    PILLY, saisie=unique("+Fièvre médicamenteuse", "Endocardite", "Lymphome", "Artérite à cellules géantes")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("fpro-m-def1", "190-01", "seuils", "Fièvre prolongée classique", "single", 4,
    "Fièvre prolongée classique : durée ?",
    ["> 3 semaines"],
    ["Petersdorf", "Bilan"],
    "Durée",
    "Fièvre prolongée classique (définition de Petersdorf modifiée) : température supérieure à 38 °C évoluant depuis plus de 3 semaines, sans diagnostic malgré un bilan initial (autrefois avec 1 semaine d’hospitalisation). Rechercher d’abord une fausse fièvre (pathomimie, erreur de mesure).",
    SNFMI, saisie=unique("+> 3 semaines", "> 3 jours", "> 6 mois", "> 1 semaine")))
C(Carte("fpro-m-def2", "190-01", "prises-en-charge", "Fausse fièvre", "single", 5,
    "Fièvre prolongée : première étape ?",
    ["Éliminer une fausse fièvre"],
    ["Mesure", "Pathomimie"],
    "Étape",
    "Avant tout bilan, éliminer une fausse fièvre : thermomètre, technique de mesure, pathomimie (fièvre provoquée), hyperthermie physiologique.",
    SNFMI, saisie=unique("+Éliminer une fausse fièvre", "Traitement antibiotique d’épreuve", "TEP-scanner", "Biopsie hépatique")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("fpro-o-img1", "190-06", "imagerie", "Fièvre prolongée : TEP-scanner", "multiple", 4,
    "Fièvre prolongée : apports du TEP-scanner ?",
    ["Oriente vers un foyer infectieux", "Vascularite des gros vaisseaux", "Guide une biopsie"],
    ["FDG", "Deuxième ligne"],
    "TEP",
    "En cas d’échec du bilan de première ligne, le TEP-scanner au FDG est l’examen clé : il oriente vers un foyer infectieux, une néoplasie ou une vascularite des gros vaisseaux, et guide une biopsie. Échocardiographie (transthoracique puis transœsophagienne) si suspicion d’endocardite.",
    SNFMI, saisie=multiple("+Oriente vers un foyer infectieux", "+Vascularite des gros vaisseaux", "+Guide une biopsie", "Remplace les hémocultures", "Examen de première ligne")))
C(Carte("fpro-o-img2", "190-06", "imagerie", "Fièvre prolongée et souffle", "unique", 3,
    "Fièvre prolongée avec souffle cardiaque nouveau : imagerie ?",
    ["Échocardiographie transœsophagienne"],
    ["Endocardite", "Valve"],
    "Endocardite",
    "Suspicion d’endocardite : hémocultures répétées et échocardiographie transthoracique puis transœsophagienne (plus sensible pour les végétations et abcès) ; TEP-scanner utile sur prothèse.",
    PILLY, saisie=unique("+Échocardiographie transœsophagienne", "Radiographie thoracique", "IRM cardiaque avec gadolinium d’emblée", "Scintigraphie osseuse")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("fpro-q2-ex1", "190-03", "signes", "Fièvre prolongée : examen", "multiple", 2,
    "Fièvre prolongée inexpliquée : éléments d’examen à ne pas oublier ?",
    ["Palpation des artères temporales", "Foyers dentaires", "Toucher rectal", "Examen des seins"],
    ["Fièvre", "Examen"],
    "Examen",
    "Interrogatoire (voyages, animaux, comportements à risque, médicaments) et examen complet répété : peau, aires ganglionnaires, foyers dentaires et ORL, souffle cardiaque, artères temporales, seins, organes génitaux, toucher rectal, fond d’œil.",
    PILLY, saisie=multiple("+Palpation des artères temporales", "+Foyers dentaires", "+Toucher rectal", "+Examen des seins", "Mesure de l’acuité auditive", "Test de Romberg")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("fpro-u2-inf1", "190-04", "etiologies", "Infections de fièvre prolongée", "multiple", 2,
    "Infections responsables de fièvre prolongée ?",
    ["Endocardite infectieuse", "Tuberculose", "Fièvre Q (Coxiella)", "Abcès profond", "Grippe saisonnière"],
    ["Fièvre", "Semaines"],
    "Causes infectieuses",
    "Infections de fièvre prolongée : endocardite (y compris à hémocultures négatives : Coxiella, Bartonella), tuberculose, abcès profonds (amœbose hépatique), infections ostéo-articulaires, infections urinaires hautes, VIH, CMV, EBV, leishmaniose viscérale et brucellose (pourtour méditerranéen), fièvre Q.",
    PILLY, saisie=multiple("+Endocardite infectieuse", "+Tuberculose", "+Fièvre Q (Coxiella)", "+Abcès profond", "Grippe saisonnière", "Verrue plantaire")))
C(Carte("fpro-u2-def1", "190-01", "seuils", "Définition de la fièvre prolongée", "unique", 2,
    "Fièvre prolongée : durée minimale d’évolution ?",
    ["3 semaines"],
    ["Température", "Bilan"],
    "Petersdorf",
    "Fièvre prolongée (définition de Petersdorf modifiée) : température supérieure à 38 °C évoluant depuis plus de 3 semaines, sans diagnostic malgré un bilan initial (autrefois avec 1 semaine d’hospitalisation). Éliminer une erreur de mesure, une fièvre factice et une hyperthermie physiologique.",
    PILLY, saisie=unique("+3 semaines", "1 semaine", "10 jours", "6 semaines")))

# --- couverture 2026-12 (vague 29) ---

# --- couverture 2026-12 (vague 32) ---
C(Carte("fpro-z2-exm1", "190-03", "signes", "Examen clinique d’une fièvre prolongée", "multiple", 2,
    "Fièvre prolongée : zones d’examen souvent oubliées ?",
    ["Organes génitaux", "Artères temporales", "État dentaire"],
    ["Fièvre", "Examen"],
    "Examen",
    "Enquête clinique : interrogatoire (voyages, animaux, comportements à risque, médicaments), courbe thermique, examen complet répété : souffle cardiaque, aires ganglionnaires, artères temporales, organes génitaux (testicules, prostate), peau, fond d’œil, cavité buccale et dents.",
    PILLY, saisie=multiple("+Organes génitaux", "+Artères temporales", "+État dentaire", "Réflexes ostéotendineux", "Acuité visuelle")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("fpro-c3-faus1", "190-01", "signes", "Fièvre prolongée : erreur de mesure", "multiple", 2,
    "Fièvre prolongée : situations à éliminer d’abord ?",
    ["Erreur de mesure", "Fièvre factice", "Hyperthermie physiologique"],
    ["Fièvre", "Thermomètre"],
    "Éliminer",
    "Fièvre prolongée classique : température supérieure à 38 °C évoluant depuis plus de 3 semaines, sans diagnostic malgré un bilan initial (définition de Petersdorf modifiée ; autrefois avec 1 semaine d’hospitalisation) ; éliminer une erreur de mesure, une fièvre factice et une hyperthermie physiologique (ovulation, digestion, effort).",
    PILLY, saisie=multiple("+Erreur de mesure", "+Fièvre factice", "+Hyperthermie physiologique", "Infection urinaire", "Pneumonie")))
C(Carte("fpro-c3-pet1", "190-01", "signes", "Fièvre prolongée : critères", "vrai_faux", 2,
    "Définition de la fièvre prolongée classique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fièvre", "Définition"],
    "Critères",
    "Fièvre prolongée classique : température > 38 °C, depuis plus de 3 semaines, sans diagnostic malgré un bilan initial bien conduit ; définition de Petersdorf, modifiée (l’ancienne exigeait 1 semaine d’hospitalisation).",
    PILLY, saisie=vrai_faux("V Plus de 3 semaines | Plus de 3 jours", "V Température supérieure à 38 °C | Température supérieure à 40 °C", "F Une hospitalisation de 1 semaine exigée | Bilan initial non contributif")))
C(Carte("fpro-c3-div1", "190-02", "etiologies", "Fièvre prolongée : causes diverses", "multiple", 2,
    "Fièvre prolongée : causes diverses hors infection, cancer, inflammation ?",
    ["Fièvre médicamenteuse", "Maladie thromboembolique", "Hyperthyroïdie"],
    ["Fièvre", "Étiologie"],
    "Diverses",
    "Causes de fièvre prolongée : infections, cancers (lymphomes, rein), maladies inflammatoires (Still, ACG) ; s’y ajoutent les causes diverses : fièvre médicamenteuse, maladie thromboembolique, plus rarement thrombose, hyperthyroïdie, fièvres factices ; une part importante reste sans diagnostic (30-50 %).",
    SNFMI, saisie=multiple("+Fièvre médicamenteuse", "+Maladie thromboembolique", "+Hyperthyroïdie", "Endocardite", "Tuberculose")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("fpro-e3-img1", "190-06", "imagerie", "Fièvre prolongée : TEP", "truefalse", 2,
    "TEP-scanner dans la fièvre prolongée inexpliquée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fièvre", "Imagerie"],
    "TEP",
    "Fièvre prolongée inexpliquée : imagerie orientée d’abord (radiographie thoracique, échographie abdominale, scanner thoraco-abdomino-pelvien), échocardiographie si suspicion d’endocardite ; TEP-scanner au 18F-FDG en 2e ligne : oriente vers un foyer infectieux, inflammatoire (aortite, artérite à cellules géantes) ou néoplasique et guide les biopsies.",
    PILLY, saisie=vrai_faux("V Examen de deuxième ligne | Examen de première ligne", "V Peut révéler une aortite | Ne détecte pas les aortites", "F Remplace la biopsie | Guide la biopsie")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("fpro-f3-exam1", "190-03", "signes", "Fièvre prolongée : examen cutané", "multiple", 2,
    "Fièvre prolongée : signes cutanés orientant l’enquête ?",
    ["Faux panaris d’Osler", "Purpura vasculaire", "Érythème noueux"],
    ["Fièvre", "Peau"],
    "Peau",
    "Fièvre prolongée : interrogatoire (voyages, animaux, médicaments, antécédents, contage), courbe thermique, examen répété : souffle cardiaque nouveau, artères temporales, aires ganglionnaires, thyroïde, organes génitaux, touchers pelviens ; signes cutanés : purpura vasculaire, faux panaris d’Osler et érythème de Janeway (endocardite), érythème noueux, éruption fugace de la maladie de Still.",
    SNFMI, saisie=multiple("+Faux panaris d’Osler", "+Purpura vasculaire", "+Érythème noueux", "Vergetures", "Vitiligo")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("fpro-m3-cli1", "190-03", "signes", "Fièvre prolongée : examen", "match", 2,
    "Associer chaque signe d’une fièvre prolongée à l’orientation",
    ["Appariement"],
    ["Fièvre", "Examen"],
    "Enquête clinique",
    "Fièvre prolongée : interrogatoire (voyages, animaux, comportements à risque, médicaments) et examen complet répété : souffle cardiaque nouveau et faux panaris d’Osler : endocardite ; éruption fugace saumonée vespérale : maladie de Still ; adénopathies (aires ganglionnaires) : lymphome, tuberculose ; artères temporales indurées : artérite à cellules géantes.",
    PILLY, saisie=appariement(("Faux panaris d’Osler", "Endocardite"), ("Éruption fugace saumonée", "Maladie de Still"), ("Artère temporale indurée", "Artérite à cellules géantes"), ("Adénopathies diffuses", "Lymphome"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("fpro-o3-cli1", "190-03", "signes", "Fièvre prolongée : examen clinique", "match", 2,
    "Associer chaque signe clinique à l’étiologie de fièvre prolongée évoquée",
    ["Appariement"],
    ["Fièvre", "Examen"],
    "Enquête clinique",
    "Fièvre prolongée : interrogatoire minutieux (voyages, animaux, comportements à risque, médicaments) et examen complet répété : cavité buccale et dents, aires ganglionnaires, souffle cardiaque (endocardite), artères temporales (Horton), peau (éruption fugace saumonée vespérale de la maladie de Still), rate, articulations, seins et testicules, touchers pelviens.",
    SNFMI, saisie=appariement(("Souffle cardiaque nouveau", "Endocardite"), ("Éruption saumonée fugace vespérale", "Maladie de Still"), ("Artère temporale indurée", "Maladie de Horton"), ("Adénopathies et sueurs nocturnes", "Lymphome"))))

# --- couverture 2026-12 (vague 53) ---
C(Carte("fpro-u3-ini1", "190-07", "biologie", "Fièvre prolongée : bilan initial", "multiple", 2,
    "Fièvre prolongée inexpliquée : examens de première ligne ?",
    ["Hémocultures", "NFS et CRP", "Radiographie thoracique"],
    ["Fièvre", "Bilan"],
    "Examens",
    "Démarche devant une fièvre prolongée : examen clinique répété ; première ligne : NFS, CRP, ionogramme, bilan hépatique, hémocultures avant toute antibiothérapie, ECBU, radiographie thoracique, sérologies orientées ; puis TDM, TEP selon l’orientation ; éviter les traitements d’épreuve (antibiotiques, corticoïdes) avant diagnostic.",
    PILLY, saisie=multiple("+Hémocultures", "+NFS et CRP", "+Radiographie thoracique", "TEP-scanner d’emblée", "Corticothérapie d’épreuve")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("fpro-ov1-tep", "190-06", "imagerie", "Fièvre prolongée : imagerie de deuxième ligne", "unique", 3,
    "Fièvre prolongée, scanner thoraco-abdomino-pelvien normal : imagerie de deuxième ligne ?",
    ["TEP-scanner"],
    ["FDG", "Hypermétabolisme"],
    "Fièvre inexpliquée",
    "Fièvre prolongée inexpliquée : après l’enquête clinique, la biologie de première ligne et le scanner thoraco-abdomino-pelvien, la TEP au FDG couplée au scanner est l’imagerie de deuxième ligne la plus rentable (foyer infectieux profond, lymphome, vascularite des gros vaisseaux) ; elle oriente une biopsie.",
    SNFMI, saisie=unique("+TEP-scanner", "Radiographie thoracique", "Échographie abdominale", "Scintigraphie osseuse")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-190-01", "190-05", "maladies", "Fièvre prolongée", "unique", 7,
    "Fièvre prolongée au-dessus de 40 °C, bien tolérée, pouls normal : que penser ?",
    ["Thermopathomimie"],
    ["CRP normale", "Température des urines fraîches"],
    "Diagnostic",
    "Prise sous surveillance.",
    ("Collège des enseignants de médecine interne · Référentiel, item 190 Fièvre prolongée", "https://www.snfmi.org"), saisie=unique("+Thermopathomimie", "Endocardite", "Tuberculose", "Hodgkin")))
C(Carte("v70-190-02", "190-07", "signes", "Fièvre prolongée", "unique", 7,
    "Fièvre prolongée classique : combien de jours la définissent ?",
    ["Plus de 20 jours"],
    ["≥ 38,3 °C à plusieurs reprises", "Bilan initial négatif"],
    "Durée",
    "Enfant : dès 5-7 jours.",
    ("Collège des enseignants de médecine interne · Référentiel, item 190 Fièvre prolongée", "https://www.snfmi.org"), saisie=unique("+Plus de 20 jours", "Plus de 90 jours", "Plus de 7 jours", "Plus de 10 jours")))
C(Carte("v71-190-01", "190-05", "biologie", "Maladie de Still", "unique", 7,
    "Maladie de Still de l’adulte : quel dosage sanguin est très évocateur ?",
    ["Ferritine glyquée"],
    ["Fièvre vespérale et éruption saumon", "Valeur inférieure à 20 %"],
    "Dosage",
    "Hyperferritinémie majeure avec fraction glyquée effondrée, hyperleucocytose à neutrophiles, éruption et arthralgies : diagnostic d’élimination.",
    ("Collège des enseignants de médecine interne · Référentiel, item 190 Fièvre prolongée", "https://www.snfmi.org"), saisie=unique("+Ferritine glyquée", "Procalcitonine", "Haptoglobine", "Lysozyme")))
C(Carte("v71-190-02", "190-05", "medicaments", "Fièvre méditerranéenne familiale", "unique", 6,
    "Fièvre méditerranéenne familiale : quel traitement de fond prévient les crises et l’amylose ?",
    ["Colchicine"],
    ["Gène MEFV", "Accès de un à trois jours"],
    "Traitement",
    "Prise quotidienne à vie : elle espace les crises et prévient l’amylose AA. Les anti-IL-1 sont réservés aux échecs.",
    ("Collège des enseignants de médecine interne · Référentiel, item 190 Fièvre prolongée", "https://www.snfmi.org"), saisie=unique("+Colchicine", "Allopurinol", "Ibuprofène", "Azithromycine")))
C(Carte("v71-190-03", "190-05", "medicaments", "Maladie de Still", "unique", 7,
    "Maladie de Still : à quoi ressemble l’éruption ?",
    ["Macules saumonées fugaces"],
    ["Pendant les pics fébriles", "Tronc et racines"],
    "Aspect",
    "L’éruption rose saumon apparaît avec la fièvre, le soir, puis s’efface. Arthrites et mal de gorge complètent le tableau.",
    ("Collège des enseignants de médecine interne · Référentiel, item 190 Fièvre prolongée", "https://www.snfmi.org"), saisie=unique("+Macules saumonées fugaces", "Vésicules en bouquet", "Plaques squameuses fixes", "Purpura infiltré")))
C(Carte("v71-190-04", "190-04", "germes", "Fièvre Q", "unique", 7,
    "Fièvre prolongée chez un éleveur de chèvres : quelle bactérie rechercher ?",
    ["Coxiella burnetii"],
    ["Mise bas", "Contamination par aérosol"],
    "Bactérie",
    "La fièvre Q se transmet par inhalation, surtout lors des mises bas. Elle peut se compliquer d’endocardite.",
    ("CMIT · ECN Pilly, item 190 Fièvre prolongée", "https://www.infectiologie.com"), saisie=unique("+Coxiella burnetii", "Borrelia burgdorferi", "Francisella tularensis", "Leptospira")))
C(Carte("v71-190-05", "190-04", "germes", "Brucellose", "unique", 7,
    "Fièvre ondulante après du fromage de chèvre artisanal rapporté de Méditerranée : quelle infection ?",
    ["Brucellose"],
    ["Sueurs", "Sacro-iliite"],
    "Infection",
    "La brucellose se contracte par le lait cru et donne une fièvre sudoro-algique. Doxycycline et rifampicine, six semaines.",
    ("CMIT · ECN Pilly, item 190 Fièvre prolongée", "https://www.infectiologie.com"), saisie=unique("+Brucellose", "Toxoplasmose", "Listériose", "Typhoïde")))
C(Carte("v71-190-06", "190-06", "imagerie", "Fièvre et sujet âgé", "unique", 6,
    "Fièvre prolongée après 60 ans, CRP élevée : quelle artère biopsier ?",
    ["Artère temporale"],
    ["Maladie de Horton", "Même sans céphalée"],
    "Vaisseau",
    "L’artérite à cellules géantes peut se limiter à une fièvre. L’échographie-Doppler peut remplacer la biopsie si elle est typique.",
    ("CMIT · ECN Pilly, item 190 Fièvre prolongée", "https://www.infectiologie.com"), saisie=unique("+Artère temporale", "Artère radiale", "Artère faciale", "Artère fémorale")))
C(Carte("v71-190-07", "190-04", "germes", "Bactérie des chèvres", "unique", 6,
    "Quelle bactérie donne la fièvre Q ?",
    ["Coxiella burnetii"],
    ["Chevreaux, mise bas", "Endocardite"],
    "Bactérie",
    "Doxycycline ; surveiller valvulaires et femmes enceintes.",
    ("CMIT · ECN Pilly, item 190 Fièvre prolongée", "https://www.infectiologie.com"), saisie=unique("+Coxiella burnetii", "Brucella melitensis", "Bartonella henselae", "Leptospira")))
C(Carte("v71-190-08", "190-04", "germes", "Fromage du voyage", "unique", 5,
    "Quelle infection donne un fromage de chèvre cru rapporté du Maghreb ?",
    ["Brucellose"],
    ["Fièvre ondulante", "Hémocultures prolongées"],
    "Infection",
    "Sueurs, arthrites et orchite l’accompagnent.",
    ("CMIT · ECN Pilly, item 190 Fièvre prolongée", "https://www.infectiologie.com"), saisie=unique("+Brucellose", "Fièvre typhoïde", "Toxoplasmose", "Amœbose")))
C(Carte("v71-190-09", "190-04", "germes", "Grosse rate du Sud", "unique", 7,
    "Quelle parasitose méditerranéenne donne fièvre et grosse rate ?",
    ["Leishmaniose viscérale"],
    ["Phlébotome", "Pancytopénie"],
    "Parasitose",
    "L’amphotéricine B liposomale la guérit.",
    ("CMIT · ECN Pilly, item 190 Fièvre prolongée", "https://www.infectiologie.com"), saisie=unique("+Leishmaniose viscérale", "Paludisme à P. ovale", "Toxoplasmose", "Hydatidose")))
C(Carte("v71-190-10", "190-03", "signes", "Oreille sur le cœur", "unique", 3,
    "Fièvre depuis trois semaines : que réécouter à chaque visite ?",
    ["Souffle cardiaque nouveau"],
    ["Endocardite", "Hémocultures avant antibiotique"],
    "Signe",
    "L’examen se répète, car les signes changent.",
    ("CMIT · ECN Pilly, item 190 Fièvre prolongée", "https://www.infectiologie.com"), saisie=unique("+Souffle cardiaque nouveau", "Râles crépitants fixes", "Bruits intestinaux", "Souffle fémoral")))
C(Carte("v71-190-11", "190-03", "signes", "Trois mesures par jour", "unique", 1,
    "Fièvre tierce, ondulante ou en plateau : quel relevé la distingue ?",
    ["Courbe thermique"],
    ["Mesures pluriquotidiennes", "Sans antipyrétique"],
    "Relevé",
    "Elle vérifie aussi que la fièvre est réelle.",
    ("CMIT · ECN Pilly, item 190 Fièvre prolongée", "https://www.infectiologie.com"), saisie=unique("+Courbe thermique", "Hémogramme répété", "Procalcitonine quotidienne", "Tension artérielle ambulatoire")))
C(Carte("v71-190-12", "190-04", "germes", "Des nuits trempées", "unique", 1,
    "Fièvre vespérale prolongée et toux chronique : quelle infection contagieuse chercher ?",
    ["Tuberculose"],
    ["Amaigrissement", "Isolement respiratoire"],
    "Infection",
    "Trois prélèvements de crachats se demandent sous isolement.",
    ("CMIT · ECN Pilly, item 190 Fièvre prolongée", "https://www.infectiologie.com"), saisie=unique("+Tuberculose", "Fièvre Q", "Brucellose", "Endocardite subaiguë")))
C(Carte("v71-190-13", "190-05", "etiologies", "La sueur et le grattage", "unique", 1,
    "Fièvre au long cours, démangeaisons, gros médiastin à 25 ans : quelle maladie ?",
    ["Lymphome de Hodgkin"],
    ["Sueurs nocturnes", "Cellules de Reed-Sternberg"],
    "Maladie",
    "Une douleur ganglionnaire à la prise d’alcool est rare mais évocatrice.",
    ("Collège des enseignants de médecine interne · Référentiel, item 190 Fièvre prolongée", "https://www.snfmi.org"), saisie=unique("+Lymphome de Hodgkin", "Leucémie lymphoïde chronique", "Myélome multiple", "Maladie de Vaquez")))
C(Carte("v71-190-14", "190-05", "biologie", "Une protéine sans ses sucres", "unique", 3,
    "Fièvre, arthrites, éruption saumonée : quel dosage soutient une maladie de Still ?",
    ["Ferritine glyquée"],
    ["Fraction ≤ 20 %", "Taux total très haut"],
    "Dosage",
    "Un syndrome d’activation macrophagique abaisse aussi cette fraction.",
    ("Collège des enseignants de médecine interne · Référentiel, item 190 Fièvre prolongée", "https://www.snfmi.org"), saisie=unique("+Ferritine glyquée", "Transferrine carboxylée", "Hémoglobine glyquée", "Haptoglobine")))
C(Carte("v71-190-15", "190-05", "medicaments", "Un vieux médicament de la goutte", "unique", 2,
    "Fièvre méditerranéenne familiale : que prendre chaque jour à vie ?",
    ["Colchicine"],
    ["Prévient l’amylose", "Diarrhée si surdosage"],
    "Médicament",
    "L’anakinra est une option en cas d’échec ou d’intolérance.",
    ("Collège des enseignants de médecine interne · Référentiel, item 190 Fièvre prolongée", "https://www.snfmi.org"), saisie=unique("+Colchicine", "Prednisone", "Allopurinol", "Quinine")))
C(Carte("v71-190-16", "190-05", "maladies", "Ventre en feu, puis plus rien", "unique", 2,
    "Crises de 39 °C et péritonite de deux jours, cousins atteints : quel diagnostic ?",
    ["Fièvre méditerranéenne familiale"],
    ["Gène MEFV", "Amylose AA à long terme"],
    "Diagnostic",
    "Le patient est tout à fait bien entre les accès.",
    ("Collège des enseignants de médecine interne · Référentiel, item 190 Fièvre prolongée", "https://www.snfmi.org"), saisie=unique("+Fièvre méditerranéenne familiale", "Maladie de Crohn", "Porphyrie aiguë", "Paludisme")))
C(Carte("v71-190-17", "190-05", "maladies", "Un chiffre trop beau", "unique", 2,
    "Température à 41 °C, front frais, pouls à 70 : quelle hypothèse ?",
    ["Thermopathomimie"],
    ["Mesure en présence d’un soignant", "Urines fraîchement émises à 37 °C"],
    "Hypothèse",
    "L’approche se fait sans accusation, avec un psychiatre.",
    ("Collège des enseignants de médecine interne · Référentiel, item 190 Fièvre prolongée", "https://www.snfmi.org"), saisie=unique("+Thermopathomimie", "Choc septique", "Paludisme grave", "Coup de chaleur")))
C(Carte("v71-190-18", "190-05", "signes", "Elle suit la fièvre", "unique", 2,
    "Éruption de la maladie de Still : quel aspect au pic fébrile du soir ?",
    ["Macules saumonées fugaces"],
    ["Racines des membres", "Disparition le matin"],
    "Aspect",
    "Il faut venir voir le patient le soir pour ne pas la manquer.",
    ("Collège des enseignants de médecine interne · Référentiel, item 190 Fièvre prolongée", "https://www.snfmi.org"), saisie=unique("+Macules saumonées fugaces", "Vésicules en bouquet", "Nodules douloureux des jambes", "Purpura infiltré")))
C(Carte("v71-190-19", "190-01", "etiologies", "Le thermomètre de l’ovulation", "unique", 2,
    "Fièvre prolongée : quelle élévation bénigne éliminer d’abord ?",
    ["Une hyperthermie physiologique"],
    ["Effort", "Deuxième partie du cycle"],
    "Situation",
    "On vérifie aussi l’erreur de mesure et la fièvre factice.",
    ("CMIT · ECN Pilly, item 190 Fièvre prolongée", "https://www.infectiologie.com"), saisie=unique("+Une hyperthermie physiologique", "Une septicémie", "Un paludisme", "Une tuberculose")))
C(Carte("v71-190-20", "190-07", "seuils", "Une fièvre qui s’éternise", "unique", 7,
    "Fièvre prolongée inexpliquée de l’adulte : quelle durée la définit ?",
    ["Plus de 20 jours"],
    ["Température au-dessus de 38,3 °C", "Bilan initial négatif"],
    "Durée",
    "Chez le nourrisson, on parle de fièvre prolongée dès 5 jours.",
    ("Collège des enseignants de médecine interne · Référentiel, item 190 Fièvre prolongée", "https://www.snfmi.org"), saisie=unique("+Plus de 20 jours", "Plus de 3 jours", "Plus de 7 jours", "Plus de 60 jours")))
C(Carte("v71-190-21", "190-02", "seuils", "Souvent sans étiquette", "unique", 5,
    "Fièvre prolongée bien explorée : quelle part guérit sans cause retrouvée ?",
    ["30 à 50 %"],
    ["Évolution souvent favorable", "Surveillance"],
    "Part",
    "L’absence de diagnostic est plutôt de bon pronostic.",
    ("Collège des enseignants de médecine interne · Référentiel, item 190 Fièvre prolongée", "https://www.snfmi.org"), saisie=unique("+30 à 50 %", "1 à 2 %", "5 à 10 %", "80 à 90 %")))
