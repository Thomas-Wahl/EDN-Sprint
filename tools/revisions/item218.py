"""Item 218 · Éosinophilie."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

COL = ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net")
PAR = ("ANOFEL · Parasitologie et mycologie médicales, éosinophilies parasitaires", "https://anofel.net")
SHE = ("Valent P et al. Eosinophil disorders and hypereosinophilic syndromes, ICOG-EO consensus. J Allergy Clin Immunol 2012;130:607-12", "https://doi.org/10.1016/j.jaci.2012.02.019")

LOT = Lot(items=[218], theme={218: "hemato"}, icone={218: "droplet"}, etiquette={218: "Éosinophilie"})
C = LOT.cartes.append

C(Carte("eos-seuil", "218-01", "seuils", "Définition de l’éosinophilie", "slider", 1,
    "Seuil définissant une éosinophilie sanguine (G/L) ?",
    ["0.5"],
    ["Valeur absolue", "Sang"],
    "Seuil",
    "Éosinophilie = polynucléaires éosinophiles > 0,5 G/L (500/mm³) sur au moins deux hémogrammes, toujours en valeur absolue (jamais en pourcentage). Hyperéosinophilie (HE) > 1,5 G/L ; éosinophilie massive au-delà de 5 G/L. Une corticothérapie ou un sepsis aigu peuvent masquer une éosinophilie (éosinopénie).",
    COL, saisie=curseur("Éosinophiles", 0.5, 0, 3, 0.1, "G/L")))
C(Carte("eos-toxicite", "218-02", "mecanismes", "Toxicité des éosinophiles", "truefalse", 2,
    "Rôle délétère de l’excès d’éosinophiles : vrai ou faux ?",
    ["Libération de protéines cationiques cytotoxiques"],
    ["Granules", "Thrombose"],
    "Mécanisme",
    "Les granules des éosinophiles contiennent des protéines cationiques (MBP, ECP, EPO, EDN) toxiques pour les helminthes mais aussi pour les tissus de l’hôte : lésions endothéliales et myocardiques, fibrose, thromboses. La toxicité dépend de l’intensité et surtout de la durée de l’éosinophilie, et n’est pas toujours corrélée au chiffre.",
    COL, saisie=vrai_faux("V Les protéines granulaires lèsent les tissus | Les protéines granulaires sont sans toxicité tissulaire", "V Une éosinophilie prolongée favorise la fibrose | Une éosinophilie prolongée protège de la fibrose", "V Elle expose aux thromboses | Elle protège des thromboses", "F La toxicité est strictement proportionnelle au chiffre | La toxicité n’est pas strictement proportionnelle au chiffre", "F Les éosinophiles n’ont pas de rôle antiparasitaire | Les éosinophiles ont un rôle antiparasitaire")))
C(Carte("eos-helminthes", "218-03", "germes", "Éosinophilie et parasitoses", "single", 1,
    "Quels parasites donnent essentiellement une éosinophilie ?",
    ["Les helminthes"],
    ["Vers", "Migration tissulaire"],
    "Parasites",
    "Ce sont les helminthes (vers), surtout pendant leur phase de migration tissulaire (invasion), qui donnent une éosinophilie, souvent selon la courbe de Lavier (pic à 3-4 semaines puis décroissance). Les protozoaires (paludisme, amibiase, giardiose, toxoplasmose…) ne donnent pas d’éosinophilie, sauf rares exceptions (Cystoisospora belli, Sarcocystis). Une éosinophilie au retour de voyage oriente donc vers une helminthose, pas un paludisme.",
    PAR, saisie=unique("+Les helminthes", "Les protozoaires", "Le Plasmodium", "Les amibes", "Les levures")))
C(Carte("eos-causes", "218-04", "etiologies", "Causes classiques d’éosinophilie", "multi", 1,
    "Causes classiques d’éosinophilie ?",
    ["Atopie, parasitose, médicament, cancer"],
    ["Fréquence", "Interrogatoire"],
    "Étiologies",
    "Quatre grandes causes à chercher d’abord : allergie et atopie (asthme, rhinite, dermatite atopique ; éosinophilie modérée, < 1,5 G/L en général), helminthoses (voyages, alimentation, animaux), médicaments (toute molécule introduite dans les 6 semaines à quelques mois : antibiotiques, anticonvulsivants, allopurinol, AINS…) et cancers (lymphome de Hodgkin, lymphomes T, cancers solides). L’interrogatoire est l’étape clé.",
    COL, saisie=multiple("+Dermatite atopique", "+Helminthose", "Paracétamol", "+Lymphome de Hodgkin", "Paludisme", "Corticothérapie au long cours")))
C(Carte("eos-clonale", "218-05", "maladies", "Éosinophilie clonale", "multi", 3,
    "Arguments pour une éosinophilie clonale ?",
    ["Splénomégalie, anomalies des autres lignées"],
    ["Hémogramme", "Rate"],
    "Clonalité",
    "Évoquer une hémopathie myéloïde (néoplasie myéloïde avec réarrangement de FIP1L1-PDGFRA, PDGFRB, FGFR1, leucémie chronique à éosinophiles, mastocytose systémique, LMC) devant : hyperéosinophilie persistante inexpliquée, splénomégalie, anomalies des autres lignées (myélémie, cytopénies, polyglobulie, thrombocytose), tryptase et vitamine B12 élevées, sexe masculin. Bilan : frottis, myélogramme avec caryotype, recherche du transcrit FIP1L1-PDGFRA (sensible à l’imatinib).",
    SHE, saisie=multiple("+Splénomégalie", "+Myélémie", "Tryptase sérique basse", "+Vitamine B12 élevée", "Rhinite allergique", "Éosinophilie transitoire de 3 semaines")))
C(Carte("eos-asthme", "218-06", "maladies", "Éosinophilie et asthme", "multi", 2,
    "Asthme et éosinophilie : quelles pathologies évoquer ?",
    ["EGPA, ABPA"],
    ["Vascularite", "Aspergillus"],
    "Asthme",
    "Devant un asthme avec éosinophilie marquée (> 1 à 1,5 G/L) : granulomatose éosinophilique avec polyangéite (EGPA, Churg-Strauss : asthme tardif, sinusite, mononévrite multiple, ANCA anti-MPO dans 30-40 %), aspergillose bronchopulmonaire allergique (ABPA : IgE totales très élevées, IgE anti-Aspergillus, bronchectasies proximales), pneumopathie chronique à éosinophiles (Carrington), syndrome de Löffler parasitaire. Penser à l’asthme cortico-dépendant sévère éosinophilique et à l’effet des anti-leucotriènes qui démasquent une EGPA.",
    COL, saisie=multiple("+Granulomatose éosinophilique avec polyangéite", "+Aspergillose bronchopulmonaire allergique", "+Pneumopathie chronique à éosinophiles", "Maladie de Horton", "Tuberculose pulmonaire")))
C(Carte("eos-she", "218-07", "maladies", "Syndrome hyperéosinophilique", "truefalse", 3,
    "Syndrome hyperéosinophilique : vrai ou faux ?",
    ["HE > 1,5 G/L avec atteinte d’organe"],
    ["Seuil", "Organe"],
    "Définition SHE",
    "Syndrome hyperéosinophilique (SHE) : hyperéosinophilie > 1,5 G/L sur deux examens à au moins un mois d’intervalle (ou hyperéosinophilie tissulaire) ET atteinte d’organe imputable aux éosinophiles, après exclusion des autres causes. Formes : myéloproliférative (clonale), lymphoïde (clone T sécrétant de l’IL-5), idiopathique. L’ancienne définition (Chusid 1975) exigeait 6 mois d’évolution ; le consensus ICOG-EO 2012 a ramené la durée à 1 mois.",
    SHE, saisie=vrai_faux("V Seuil de 1,5 G/L | Seuil de 0,5 G/L", "V Il faut une atteinte d’organe | Une atteinte d’organe n’est pas nécessaire", "V Une forme lymphoïde existe | Il n’existe pas de forme lymphoïde", "F Il faut 6 mois d’évolution | Deux numérations à un mois d’intervalle suffisent", "F Une cause parasitaire identifiée est compatible | Une cause parasitaire identifiée exclut le diagnostic")))
C(Carte("eos-viscere", "218-08", "complications", "Retentissement viscéral", "multi", 2,
    "Retentissements viscéraux d’une éosinophilie chronique ?",
    ["Cœur, poumon, peau, nerf, thrombose"],
    ["Cœur", "Toxicité des granules"],
    "Organes cibles",
    "L’atteinte cardiaque fait le pronostic : myocardite puis endocardite fibroblastique de Löffler (fibrose endomyocardique, cardiomyopathie restrictive, thrombus intraventriculaires, insuffisance mitrale/tricuspide) ; dosage de troponine, ECG, échocardiographie et IRM cardiaque. Autres : poumon (infiltrats, fibrose), peau (urticaire, angio-œdème, prurit), neuropathie périphérique et encéphalopathie, thromboses artérielles et veineuses, atteinte digestive.",
    COL, saisie=multiple("+Fibrose endomyocardique", "+Thromboses", "+Neuropathie périphérique", "Infiltrats hépatiques", "Glomérulonéphrite extramembraneuse", "Cirrhose biliaire primitive")))
C(Carte("eos-urgence", "218-09", "prises-en-charge", "Urgences d’une éosinophilie", "multi", 1,
    "Éosinophilie : quelles situations sont des urgences ?",
    ["Atteinte cardiaque, DRESS, anguillulose maligne"],
    ["Atteinte myocardique", "Anguillulose maligne"],
    "Urgence",
    "Urgences : hyperéosinophilie majeure (> 10 G/L) ou avec atteinte d’organe menaçante (myocardite : troponine, ECG, échographie ; thrombose ; atteinte neurologique ou respiratoire), DRESS, et risque d’anguillulose maligne avant toute corticothérapie chez un patient ayant séjourné en zone d’endémie (ivermectine préalable, même sans preuve). Hospitalisation, avis spécialisé, corticothérapie après prélèvements utiles.",
    COL, saisie=multiple("+Élévation de la troponine", "+Éruption fébrile sous allopurinol", "+Corticothérapie prévue après séjour tropical", "Éosinophilie à 0,6 G/L chez un atopique", "Rhinite allergique saisonnière isolée")))
C(Carte("eos-dress", "218-10", "complications", "DRESS", "multi", 1,
    "Éléments évocateurs d’un DRESS ?",
    ["Éruption, fièvre, éosinophilie, atteinte viscérale"],
    ["Délai", "Médicament"],
    "DRESS",
    "DRESS (Drug Reaction with Eosinophilia and Systemic Symptoms) : délai long d’introduction du médicament (2 à 8 semaines), éruption étendue avec œdème du visage, fièvre, adénopathies, éosinophilie, lymphocytes atypiques (hyperlymphocytose), atteinte viscérale (hépatite surtout, néphrite, pneumopathie, myocardite), réactivation virale (HHV-6). Médicaments : allopurinol, anticonvulsivants aromatiques (carbamazépine, phénytoïne, lamotrigine), sulfamides, minocycline, vancomycine. Arrêt immédiat et définitif, hospitalisation, score RegiSCAR ; mortalité ≈ 5-10 %.",
    COL, saisie=multiple("+Œdème du visage", "Pâleur du visage", "+Délai de 2 à 8 semaines", "+Carbamazépine", "Délai de quelques minutes", "Absence de fièvre")))
C(Carte("eos-metro", "218-11", "germes", "Helminthoses autochtones", "multi", 3,
    "Helminthoses autochtones donnant une éosinophilie en France ?",
    ["Toxocarose, distomatose, trichinellose"],
    ["Chien", "Cresson"],
    "Sans voyage",
    "Sans voyage hors France métropolitaine : toxocarose (la plus fréquente, contact avec chiens et chats, géophagie ; sérologie), distomatose à Fasciola hepatica (cresson sauvage ; fièvre, hépatalgie), trichinellose (viande de cheval, sanglier ou porc mal cuite ; myalgies, œdème de la face, fièvre, CPK élevées), anisakiase (poisson cru). L’oxyurose et l’ascaridiose sont aussi possibles. Le taeniasis donne une éosinophilie modeste et inconstante.",
    PAR, saisie=multiple("+Toxocarose", "+Distomatose hépatique", "+Trichinellose", "Schistosomose urinaire", "Paludisme", "Leishmaniose viscérale")))
C(Carte("eos-tropique", "218-12", "germes", "Helminthoses tropicales", "sort", 3,
    "Helminthose : contractée en France ou en zone tropicale ?",
    ["Anguillulose : zone tropicale"],
    ["Séjour à l’étranger", "Endémie"],
    "Voyage",
    "Après séjour tropical : anguillulose (Strongyloides stercoralis, persiste des décennies par auto-infestation, risque d’anguillulose maligne sous corticoïdes ou HTLV-1), ankylostomose (anémie ferriprive), schistosomoses (baignade en eau douce : fièvre des safaris puis hématurie ou atteinte hépatique), filarioses (loase, onchocercose, filariose lymphatique), et aussi ascaridiose, larva migrans cutanée. En France métropolitaine : toxocarose, distomatose, trichinellose. La bilharziose urogénitale a eu un foyer autochtone en Corse (2013).",
    PAR, saisie=tri("France métropolitaine", "Zone tropicale", a=["Toxocarose", "Distomatose à Fasciola hepatica", "Trichinellose"], b=["Anguillulose", "Ankylostomose", "Schistosomose", "Loase"])))
C(Carte("eos-non-parasit", "218-13", "etiologies", "Causes non parasitaires", "multi", 2,
    "Causes non parasitaires d’éosinophilie ?",
    ["Allergie, médicaments, cancers, maladies systémiques"],
    ["Hors parasites", "Endocrinopathie"],
    "Autres causes",
    "Causes non parasitaires : atopie et allergie, médicaments (dont DRESS), cancers et hémopathies (Hodgkin, lymphomes T, néoplasies myéloïdes, mastocytose), vascularites (EGPA) et maladies systémiques, maladies inflammatoires chroniques de l’intestin, dermatoses (pemphigoïde bulleuse, eczéma), insuffisance surrénale (perte de l’effet éosinopéniant du cortisol), déficits immunitaires (syndrome hyper-IgE), aspergillose bronchopulmonaire allergique.",
    COL, saisie=multiple("Insuffisance thyroïdienne", "+Pemphigoïde bulleuse", "+Mastocytose systémique", "+Lymphome T", "Syndrome de Cushing", "Sepsis bactérien aigu")))
C(Carte("eos-autres-metro", "218-14", "germes", "Autres helminthoses autochtones", "match", 3,
    "Associez chaque helminthose autochtone à sa contamination.",
    ["Anisakiase → poisson cru"],
    ["Aliment", "Hôte"],
    "Contamination",
    "Autres helminthoses possibles sans voyage : anisakiase (poisson cru ou peu cuit : sushis, harengs ; douleurs abdominales aiguës), échinococcose alvéolaire (Est de la France, renard, baies sauvages ; atteinte hépatique pseudo-tumorale), échinococcose kystique (chien, régions d’élevage ovin), ascaridiose (crudités souillées ; syndrome de Löffler), oxyurose (enfants, prurit anal, éosinophilie faible), taeniasis (bœuf ou porc mal cuit).",
    PAR, saisie=appariement(("Anisakiase", "Poisson cru"), ("Échinococcose alvéolaire", "Baies sauvages et renard"), ("Ascaridiose", "Crudités souillées"), ("Taeniasis", "Viande de bœuf mal cuite"))))
C(Carte("eos-bilan", "218-15", "biologie", "Bilan de première intention", "multi", 2,
    "Bilan de première intention d’une éosinophilie ?",
    ["Hémogramme, frottis, EPS, sérologies orientées"],
    ["Parasitologie", "Retentissement"],
    "Bilan",
    "Première intention : hémogramme avec frottis (confirmer, autres lignées), examen parasitologique des selles répété 3 fois à quelques jours d’intervalle (avec technique de Baermann si séjour tropical), sérologies orientées par l’exposition (toxocarose, anguillulose, schistosomose, distomatose, trichinellose), IgE totales, bilan hépatique, créatinine, CRP, radiographie de thorax, et recherche de retentissement (troponine, ECG) si HE > 1,5 G/L. Un traitement d’épreuve par albendazole ou ivermectine peut se discuter. La biopsie médullaire n’est pas de première intention.",
    COL, saisie=multiple("+Examen parasitologique des selles répété", "Sérologies au hasard", "+Frottis sanguin", "+Troponine si hyperéosinophilie", "Myélogramme d’emblée", "TEP-scanner")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "eos-seuil": "edn-218-01-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("eos-w-urg", "218-09", "complications", "Urgences devant une éosinophilie", "single", 6,
    "Hyperéosinophilie et dyspnée, troponine élevée : complication urgente ?",
    ["Myocardite à éosinophiles"],
    ["Cœur", "Corticoïdes", "IRM"],
    "Atteinte cardiaque",
    "Urgences : atteinte cardiaque (myocardite, thrombus intracavitaire), thromboses, atteinte neurologique, DRESS, anguillulose maligne sous corticoïdes. Toujours traiter l’anguillule avant les corticoïdes si exposition.",
    SHE, saisie=unique("+Myocardite à éosinophiles", "Pneumopathie à éosinophiles", "Angor stable", "Embolie pulmonaire sur contraception orale")))
C(Carte("eos-w-dress", "218-10", "complications", "DRESS", "single", 6,
    "Éruption, fièvre, éosinophilie 4 semaines après allopurinol : diagnostic ?",
    ["DRESS"],
    ["Délai", "Atteinte hépatique", "Syndrome d’hypersensibilité"],
    "Réaction médicamenteuse",
    "DRESS : éruption étendue, fièvre, œdème du visage, adénopathies, hyperéosinophilie, lymphocytes atypiques, atteinte viscérale (foie, rein), 2-6 semaines après le médicament (allopurinol, antiépileptiques).",
    COL, saisie=unique("+DRESS", "Urticaire aiguë", "Eczéma de contact", "Érythème polymorphe post-herpétique")))
C(Carte("eos-w-helm", "218-03", "germes", "Parasitoses et éosinophilie", "single", 6,
    "Parasites responsables d’éosinophilie : groupe principal ?",
    ["Helminthes"],
    ["Vers", "Migration tissulaire", "Phase d’invasion"],
    "Métazoaires",
    "Ce sont surtout les helminthes (vers) qui donnent une éosinophilie, maximale en phase d’invasion tissulaire. Les protozoaires (paludisme, amibe, giardia) n’en donnent pas, sauf exceptions.",
    PAR, saisie=unique("+Helminthes", "Protozoaires", "Champignons", "Ectoparasites comme les poux et la gale")))
C(Carte("eos-w-caus", "218-04", "etiologies", "Causes classiques d’éosinophilie", "single", 6,
    "Cause la plus fréquente d’éosinophilie modérée dans les pays industrialisés ?",
    ["Atopie"],
    ["Asthme", "Rhinite", "Allergie"],
    "Terrain allergique",
    "Causes classiques : atopie (première cause dans les pays industrialisés), parasitoses (helminthes, première cause dans le monde), médicaments, cancers et hémopathies, maladies systémiques.",
    COL, saisie=unique("+Atopie", "Leucémie", "Tuberculose", "Syndrome hyperéosinophilique clonal")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("eos-q-urg1", "218-09", "medicaments", "Anguillulose : ivermectine", "single", 5,
    "Hyperéosinophilie avant corticothérapie, séjour tropical : traitement préalable ?",
    ["Ivermectine"],
    ["Anguillulose", "Strongyloïdes", "Prévention"],
    "Traitement",
    "Urgences devant une éosinophilie : atteinte cardiaque (myocardite à éosinophiles), DRESS, anguillulose maligne sous corticoïdes ; traitement par ivermectine préalable à toute corticothérapie chez un sujet exposé, même sans preuve parasitologique.",
    PAR, saisie=unique("+Ivermectine", "Albendazole après les corticoïdes", "Praziquantel", "Métronidazole")))
C(Carte("eos-q-urg2", "218-09", "seuils", "Hyperéosinophilie : seuil", "single", 5,
    "Hyperéosinophilie : seuil faisant parler d’urgence potentielle ?",
    ["> 1,5 G/L"],
    ["Atteinte d’organe", "Polynucléaires", "Menace"],
    "Seuil",
    "Une éosinophilie > 1,5 G/L, ou avec atteinte d’organe menaçante (cœur, poumon, neurologique), impose une prise en charge rapide.",
    COL, saisie=unique("+> 1,5 G/L", "> 0,1 G/L", "> 0,5 G/L", "> 20 G/L")))
C(Carte("eos-q-dress1", "218-10", "medicaments", "DRESS : médicaments", "multi", 4,
    "Médicaments fréquemment responsables de DRESS ?",
    ["Allopurinol", "Carbamazépine", "Sulfamides"],
    ["Toxidermie", "Anticonvulsivant", "Goutte"],
    "Causes",
    "DRESS (Drug Reaction with Eosinophilia and Systemic Symptoms) : éruption, fièvre, éosinophilie, atteinte viscérale (foie, rein), 2 à 6 semaines après l’introduction du médicament (allopurinol, anticonvulsivants aromatiques, sulfamides, minocycline).",
    COL, saisie=multiple("+Allopurinol", "+Carbamazépine", "+Sulfamides", "Paracétamol", "Oméprazole")))
C(Carte("eos-q-dress2", "218-10", "signes", "DRESS : délai", "single", 5,
    "DRESS : délai habituel après introduction du médicament ?",
    ["2 à 6 semaines"],
    ["Délai long", "Latence", "Introduction"],
    "Chronologie",
    "Le DRESS se caractérise par un délai long d’introduction du médicament (2 à 6 semaines), contrairement à l’urticaire ou à l’anaphylaxie (minutes à heures).",
    COL, saisie=unique("+2 à 6 semaines", "Quelques minutes", "24 à 48 heures", "6 à 12 mois")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("eos-h-cau1", "218-04", "etiologies", "Éosinophilie médicamenteuse", "truefalse", 5,
    "Éosinophilie d’origine médicamenteuse : vrai ou faux ?",
    ["Délai jusqu’à quelques mois"],
    ["DRESS", "Imputabilité"],
    "Iatrogénie",
    "Quatre grandes causes : atopie, parasitose (helminthes), médicaments, cancers (hémopathies, tumeurs solides). Toute molécule introduite dans les 6 semaines à quelques mois précédents est suspecte (DRESS si atteinte cutanée et viscérale).",
    COL, saisie=vrai_faux("V Un médicament introduit 6 semaines avant est suspect | Un médicament introduit 6 semaines avant est hors de cause",
                          "V Le DRESS associe éosinophilie et atteinte viscérale | Le DRESS épargne les viscères",
                          "F Les protozoaires sont la cause parasitaire habituelle | Les helminthes sont la cause parasitaire habituelle")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("eos-f-hel1", "218-03", "germes", "Éosinophilie : phase", "single", 6,
    "Helminthose : phase pendant laquelle l’éosinophilie est maximale ?",
    ["Invasion tissulaire"],
    ["Migration larvaire", "Cinétique"],
    "Cinétique",
    "Parmi les parasitoses, ce sont essentiellement les helminthoses qui donnent une éosinophilie, maximale pendant la phase d’invasion et de migration tissulaire (courbe de Lavier) ; une éosinophilie au retour de voyage oriente donc vers une helminthose (bilharziose, anguillulose, toxocarose).",
    PAR, saisie=unique("+Invasion tissulaire", "Phase d’état intestinale", "Guérison", "Enkystement tardif")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("eos-n-def1", "218-01", "seuils", "Définition de l’éosinophilie", "single", 4,
    "Éosinophilie : seuil de définition ?",
    ["> 500/mm³"],
    ["Valeur absolue", "Hémogrammes"],
    "Seuil",
    "Éosinophilie > 500/mm³ (0,5 G/L), exprimée en valeur absolue (pas en pourcentage), sur au moins deux hémogrammes. Une corticothérapie ou un sepsis aigu peuvent masquer une éosinophilie.",
    COL, saisie=unique("+> 500/mm³", "> 50/mm³", "> 5 000/mm³", "> 5 %")))
C(Carte("eos-n-def2", "218-01", "biologie", "Éosinophilie masquée", "multiple", 5,
    "Situations pouvant masquer une éosinophilie ?",
    ["Corticothérapie", "Sepsis aigu"],
    ["Baisse", "Stress"],
    "Pièges",
    "Une corticothérapie ou un sepsis aigu (stress, cortisol endogène) peuvent masquer une éosinophilie.",
    COL, saisie=multiple("+Corticothérapie", "+Sepsis aigu", "Parasitose tissulaire", "Allergie médicamenteuse", "Asthme")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("eos-t-clo1", "218-05", "maladies", "Éosinophilie clonale", "multiple", 5,
    "Hyperéosinophilie persistante inexpliquée : hémopathies à évoquer ?",
    ["Néoplasie myéloïde FIP1L1-PDGFRA", "Leucémie chronique à éosinophiles", "Mastocytose systémique"],
    ["Transcrit", "Tryptase"],
    "Diagnostic",
    "Évoquer une hémopathie myéloïde devant une hyperéosinophilie persistante inexpliquée, une splénomégalie, une tryptase élevée, des anomalies de l’hémogramme : néoplasie myéloïde avec réarrangement de FIP1L1-PDGFRA (recherche du transcrit, sensible à l’imatinib), leucémie chronique à éosinophiles, mastocytose systémique.",
    SHE, saisie=multiple("+Néoplasie myéloïde FIP1L1-PDGFRA", "+Leucémie chronique à éosinophiles", "+Mastocytose systémique", "Anémie ferriprive", "Thalassémie mineure")))
C(Carte("eos-t-ast1", "218-06", "maladies", "Éosinophilie et asthme", "multiple", 5,
    "Asthme avec éosinophilie : évoquer ?",
    ["EGPA", "Aspergillose bronchopulmonaire allergique", "Syndrome de Löffler parasitaire", "Asthme sévère éosinophilique"],
    ["Anti-leucotriènes", "IgE"],
    "Diagnostic",
    "Asthme et éosinophilie > 1 à 1,5 G/L : EGPA (ANCA anti-MPO dans 30-40 % ; attention à l’effet des anti-leucotriènes qui démasquent une EGPA lors de la décroissance des corticoïdes), aspergillose bronchopulmonaire allergique (IgE totales très élevées), syndrome de Löffler parasitaire ; penser à l’asthme cortico-dépendant sévère éosinophilique.",
    COL, saisie=multiple("+EGPA", "+Aspergillose bronchopulmonaire allergique", "+Syndrome de Löffler parasitaire", "+Asthme sévère éosinophilique", "Mucoviscidose isolée", "Sarcoïdose")))
C(Carte("eos-t-coe1", "218-08", "complications", "Cœur et éosinophilie", "truefalse", 5,
    "Éosinophilie chronique : vrai ou faux ?",
    ["Évaluer"],
    ["Pronostic", "Löffler"],
    "Retentissement",
    "L’atteinte cardiaque fait le pronostic : endocardite fibroblastique de Löffler, thrombus intracavitaires, cardiomyopathie restrictive, insuffisance mitrale/tricuspide ; dépistage par ECG, dosage de troponine, échocardiographie, IRM cardiaque.",
    COL, saisie=vrai_faux("V Atteinte cardiaque pronostique | Atteinte cutanée pronostique", "V Cardiomyopathie restrictive | Cardiomyopathie hypertrophique obstructive", "V Troponine dosée | Troponine sans intérêt")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("eos-o-par1", "218-11", "germes", "Éosinophilie parasitaire autochtone", "match", 4,
    "Exposition en France et parasitose : appariez.",
    ["Appariement"],
    ["Métropole", "Helminthes"],
    "Expositions",
    "Sans voyage hors France métropolitaine : toxocarose (contact avec chiens, géophagie), distomatose (cresson sauvage), trichinellose (viande de cheval, sanglier ou porc mal cuite), oxyurose ; le taeniasis donne une éosinophilie modeste ; échinococcose alvéolaire (baies sauvages, renard).",
    PAR, saisie=appariement(("Contact avec chiens", "Toxocarose"), ("Cresson sauvage", "Distomatose"), ("Viande de cheval mal cuite", "Trichinellose"), ("Baies sauvages", "Échinococcose alvéolaire"))))
C(Carte("eos-o-np2", "218-13", "mecanismes", "Éosinophilie et cortisol", "unique", 4,
    "Éosinophilie chez un patient en choc : évoquer ?",
    ["Insuffisance surrénale aiguë"],
    ["Cortisol", "Éosinopénie"],
    "Indice",
    "Le cortisol est éosinopéniant : une éosinophilie (ou l’absence d’éosinopénie) au cours d’un stress aigu ou d’un choc doit faire évoquer une insuffisance surrénale.",
    COL, saisie=unique("+Insuffisance surrénale aiguë", "Crise de phéochromocytome", "Hyperthyroïdie", "Choc septique simple à bacille Gram négatif")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("eos-i-tro1", "218-12", "germes", "Éosinophilie au retour des tropiques", "multiple", 4,
    "Éosinophilie après séjour tropical : helminthoses à évoquer ?",
    ["Anguillulose", "Bilharziose", "Ankylostomose", "Filarioses"],
    ["Corse", "Larva migrans"],
    "Tropiques",
    "Après séjour tropical : anguillulose (Strongyloides stercoralis, persiste des décennies par auto-infestation, risque d’anguillulose maligne sous corticoïdes), bilharzioses (la bilharziose urogénitale a eu un foyer autochtone en Corse), ankylostomose, filarioses, toxocarose, larva migrans cutanée, distomatoses.",
    PAR, saisie=multiple("+Anguillulose", "+Bilharziose", "+Ankylostomose", "+Filarioses", "Paludisme", "Giardiose")))
C(Carte("eos-i-tro2", "218-12", "complications", "Anguillulose et corticoïdes", "unique", 5,
    "Anguillulose méconnue mise sous corticoïdes : risque ?",
    ["Dissémination larvaire massive"],
    ["Auto-infestation", "Décennies"],
    "Strongyloides",
    "Strongyloides stercoralis persiste des décennies par auto-infestation ; sous corticoïdes ou HTLV-1, risque d’anguillulose maligne (dissémination, sepsis à Gram négatif) : ivermectine préventive.",
    PAR, saisie=unique("+Dissémination larvaire massive", "Guérison spontanée", "Cysticercose", "Syndrome de Löffler isolé")))
C(Carte("eos-i-met1", "218-14", "germes", "Éosinophilie sans voyage", "match", 5,
    "Helminthose autochtone et indice : appariez.",
    ["Appariement"],
    ["France", "Éosinophiles"],
    "Autochtone",
    "Sans voyage : toxocarose (chiens, chats), distomatose à Fasciola hepatica (cresson, atteinte hépatique pseudo-tumorale), trichinellose (viande de sanglier ou de cheval, myalgies, œdème du visage), anisakidose (poisson cru, douleurs abdominales aiguës), échinococcose (régions d’élevage ovin), oxyurose (prurit anal), ascaridiose (syndrome de Löffler).",
    PAR, saisie=appariement(("Fasciolose", "Cresson sauvage"), ("Trichinellose", "Viande de sanglier"), ("Anisakidose", "Poisson cru"), ("Ascaridiose", "Syndrome de Löffler"), ("Oxyurose", "Prurit anal"))))
C(Carte("eos-i-met2", "218-14", "germes", "Syndrome de Löffler", "unique", 4,
    "Infiltrats pulmonaires labiles avec éosinophilie : parasite classique ?",
    ["Ascaris"],
    ["Migration larvaire", "Poumon"],
    "Löffler",
    "Le syndrome de Löffler (infiltrats pulmonaires labiles, toux, éosinophilie) correspond à la migration larvaire, classiquement d’Ascaris lumbricoides (aussi ankylostomes, anguillules).",
    PAR, saisie=unique("+Ascaris", "Taenia saginata", "Giardia", "Trichomonas")))
C(Carte("eos-i-she1", "218-07", "maladies", "Syndrome hyperéosinophilique", "multiple", 5,
    "Syndrome hyperéosinophilique : définition ?",
    ["Éosinophiles ≥ 1,5 G/L", "Persistance d’au moins 1 mois", "Atteinte d’organe", "Exclusion des autres causes"],
    ["ICOG-EO", "IL-5"],
    "SHE",
    "SHE : hyperéosinophilie ≥ 1,5 G/L à 2 reprises sur au moins 1 mois (le consensus ICOG-EO 2012 a ramené la durée de 6 mois à 1 mois) ou hyperéosinophilie tissulaire, avec atteinte d’organe imputable, après exclusion des autres causes. Variants : myéloprolifératif (FIP1L1-PDGFRA), lymphoïde (clone T sécrétant de l’IL-5), idiopathique.",
    SHE, saisie=multiple("+Éosinophiles ≥ 1,5 G/L", "+Persistance d’au moins 1 mois", "+Atteinte d’organe", "+Exclusion des autres causes", "Persistance d’au moins 6 mois", "Éosinophiles ≥ 0,5 G/L")))
C(Carte("eos-i-she2", "218-07", "maladies", "SHE : variants", "match", 5,
    "Variant de SHE et mécanisme : appariez.",
    ["Appariement"],
    ["Hémopathie", "Variant"],
    "Mécanismes",
    "Variant myéloprolifératif : transcrit FIP1L1-PDGFRA, sensible à l’imatinib. Variant lymphoïde : clone T sécrétant de l’IL-5. Idiopathique : sans cause retrouvée.",
    SHE, saisie=appariement(("Variant myéloprolifératif", "FIP1L1-PDGFRA"), ("Variant lymphoïde", "Clone T producteur d’IL-5"), ("Forme idiopathique", "Sans cause identifiée"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("eos-a-tox1", "218-02", "complications", "Toxicité des éosinophiles", "multiple", 3,
    "Hyperéosinophilie prolongée : organes menacés ?",
    ["Cœur", "Endothélium vasculaire", "Système nerveux"],
    ["Granules", "Fibrose"],
    "Toxicité",
    "Les protéines des granules éosinophiles sont toxiques pour les helminthes mais aussi pour les tissus de l’hôte : lésions myocardiques (fibrose endomyocardique), endothéliales (thromboses), neurologiques, cutanées, pulmonaires. La toxicité dépend de l’intensité et de la durée de l’hyperéosinophilie.",
    COL, saisie=multiple("+Cœur", "+Endothélium vasculaire", "+Système nerveux", "Cristallin", "Émail dentaire")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("eos-p-dre1", "218-10", "complications", "DRESS", "multiple", 3,
    "DRESS : éléments caractéristiques ?",
    ["Délai long après introduction", "Hyperéosinophilie", "Lymphocytes atypiques", "Réactivation virale"],
    ["Médicament", "Peau"],
    "Diagnostic",
    "DRESS (Drug Reaction with Eosinophilia and Systemic Symptoms) : délai long d’introduction (2 à 6 semaines), éruption étendue, œdème du visage, fièvre, adénopathies, hyperéosinophilie, lymphocytes atypiques, atteinte viscérale (foie, rein), réactivation virale (HHV-6) ; anticonvulsivants aromatiques, allopurinol ; mortalité ≈ 5-10 %.",
    COL, saisie=multiple("+Délai long après introduction", "+Hyperéosinophilie", "+Lymphocytes atypiques", "+Réactivation virale", "Apparition en moins d’une heure", "Bulles muqueuses exclusives")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("eos-n2-urg1", "218-09", "prises-en-charge", "Éosinophilie urgente", "truefalse", 4,
    "Hyperéosinophilie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Polynucléaires", "Organe"],
    "Gravité",
    "Urgence si éosinophiles > 10 G/L ou atteinte d’organe menaçante (myocardite, thrombus intracavitaire, atteinte neurologique, pulmonaire) : avis spécialisé, corticothérapie rapide, avec traitement présomptif de l’anguillulose (ivermectine) même sans preuve parasitologique.",
    SHE, saisie=vrai_faux("V Ivermectine avant corticoïdes | Corticoïdes après preuve parasitologique", "V Myocardite : urgence | Myocardite : surveillance simple", "V Thrombus intracavitaire possible | Thrombus : exclu par l’éosinophilie")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("eos-q2-hel1", "218-03", "germes", "Éosinophilie parasitaire", "truefalse", 3,
    "Éosinophilie et parasitoses : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Parasites", "Voyage"],
    "Helminthes",
    "Parmi les parasitoses, ce sont essentiellement les helminthoses (vers) qui donnent une éosinophilie, souvent selon la courbe de Lavier (pic à 3-4 semaines de la contamination, en phase d’invasion). Les protozoaires n’en donnent pas, sauf rares exceptions (Cystoisospora belli). Une éosinophilie au retour de voyage oriente donc vers une helminthose.",
    PAR, saisie=vrai_faux("V Helminthes surtout | Protozoaires surtout", "V Pic vers 3-4 semaines | Pic à 6 mois", "V Paludisme : pas d’éosinophilie | Paludisme : éosinophilie marquée")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("eos-w2-def1", "218-01", "seuils", "Définition de l’éosinophilie", "truefalse", 2,
    "Éosinophilie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Polynucléaires", "Hémogramme"],
    "Définition",
    "Éosinophilie : polynucléaires éosinophiles > 0,5 G/L, exprimée en valeur absolue, jamais en pourcentage, sur au moins deux hémogrammes. Hyperéosinophilie > 1,5 G/L. Une éosinopénie s’observe en cas d’infection bactérienne aiguë ou d’excès de cortisol endogène.",
    COL, saisie=vrai_faux("V Exprimée en valeur absolue | Exprimée en pourcentage", "V Seuil > 0,5 G/L | Seuil > 5 G/L", "V Confirmée sur deux hémogrammes | Retenue sur un hémogramme isolé")))

# --- couverture 2026-12 (vague 30) ---

# --- couverture 2026-12 (vague 31) ---
C(Carte("eos-y2-cnp1", "218-13", "etiologies", "Causes non parasitaires d’éosinophilie", "multiple", 2,
    "Éosinophilie non parasitaire : causes médicamenteuses, tumorales ou endocrines ?",
    ["DRESS", "Lymphome de Hodgkin", "Insuffisance surrénale"],
    ["Polynucléaire", "Hémogramme"],
    "Causes",
    "Causes non parasitaires : allergie et médicaments (DRESS), aspergillose bronchopulmonaire allergique, maladies inflammatoires (MICI), vascularites (EGPA), néoplasies (lymphome de Hodgkin, néoplasies myéloïdes), insuffisance surrénale (perte de l’effet éosinopéniant du cortisol). Le stress aigu, à l’inverse, s’accompagne d’une éosinopénie.",
    COL, saisie=multiple("+DRESS", "+Lymphome de Hodgkin", "+Insuffisance surrénale", "Sepsis aigu", "Corticothérapie")))
C(Carte("eos-y2-clo1", "218-05", "biologie", "Éosinophilie clonale", "truefalse", 3,
    "Éosinophilie clonale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Polynucléaire", "Moelle"],
    "Clone",
    "Évoquer une éosinophilie clonale : homme, éosinophilie persistante élevée, splénomégalie, tryptase élevée, B12 élevée, myélémie. Myélogramme avec caryotype, recherche du transcrit FIP1L1-PDGFRA (sensible à l’imatinib).",
    SHE, saisie=vrai_faux("V Plus fréquente chez l’homme | Plus fréquente chez la femme", "V FIP1L1-PDGFRA : imatinib | FIP1L1-PDGFRA : corticorésistance", "V Myélogramme avec caryotype | Myélogramme sans intérêt")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("eos-z2-dr1", "218-10", "prises-en-charge", "DRESS : gravité et conduite", "truefalse", 2,
    "DRESS : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Médicament", "Éruption"],
    "Gravité",
    "DRESS (Drug Reaction with Eosinophilia and Systemic Symptoms) : éruption étendue avec œdème du visage, fièvre, adénopathies, éosinophilie, atteinte viscérale (foie, rein) ; délai long (2-6 semaines), contrairement à l’urticaire ; allopurinol, anticonvulsivants aromatiques, sulfamides ; score RegiSCAR ; mortalité ≈ 5-10 % ; arrêt immédiat du médicament.",
    SHE, saisie=vrai_faux("V Mortalité ≈ 5-10 % | Mortalité nulle", "V Anticonvulsivants aromatiques | Paracétamol en cause habituelle", "V Score RegiSCAR | Score de Glasgow")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("eos-b3-lav1", "218-03", "biologie", "Courbe de Lavier", "unique", 2,
    "Courbe de Lavier : évolution de l’éosinophilie dans une helminthose ?",
    ["Pic à l’invasion puis décroissance"],
    ["Helminthe", "Éosinophiles"],
    "Cinétique",
    "Parmi les parasitoses, ce sont essentiellement les helminthoses qui donnent une éosinophilie (sauf rares exceptions comme Cystoisospora belli) ; elle est maximale pendant la phase d’invasion tissulaire puis décroissance (courbe de Lavier) ; une éosinophilie au retour de voyage oriente donc vers une helminthose.",
    PAR, saisie=unique("+Pic à l’invasion puis décroissance", "Plateau stable pendant des années", "Hausse progressive à la phase d’état", "Absence d’éosinophilie au début")))
C(Carte("eos-b3-prot1", "218-03", "germes", "Éosinophilie : protozoaire", "unique", 3,
    "Protozoaire faisant exception en donnant une éosinophilie ?",
    ["Cystoisospora belli"],
    ["Parasite", "Éosinophiles"],
    "Exception",
    "Les protozooses (paludisme, amibiase, giardiose) ne donnent habituellement pas d’éosinophilie ; exceptions rares : Cystoisospora belli (immunodéprimé), Sarcocystis ; l’éosinophilie oriente vers une helminthose.",
    COL, saisie=unique("+Cystoisospora belli", "Plasmodium falciparum", "Giardia intestinalis", "Entamoeba histolytica")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("eos-d3-med1", "218-04", "etiologies", "Éosinophilie : médicaments", "multiple", 2,
    "Éosinophilie médicamenteuse : médicaments en cause ?",
    ["Allopurinol", "Carbamazépine", "Sulfaméthoxazole"],
    ["Éosinophiles", "Iatrogénie"],
    "Médicaments",
    "Causes classiques d’éosinophilie : atopie (la plus fréquente, modérée), parasitoses (helminthes en phase d’invasion tissulaire), médicaments (allopurinol, anticonvulsivants, sulfamides, bêtalactamines, AINS ; délai jusqu’à quelques mois ; risque de DRESS), cancers (lymphome de Hodgkin), syndromes hyperéosinophiliques.",
    COL, saisie=multiple("+Allopurinol", "+Carbamazépine", "+Sulfaméthoxazole", "Paracétamol", "Amoxicilline")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("eos-e3-bil1", "218-15", "biologie", "Éosinophilie : seuil", "unique", 2,
    "Hyperéosinophilie : seuil sanguin ?",
    ["Supérieure à 1,5 G/L"],
    ["Sang", "Éosinophile"],
    "Seuil",
    "Éosinophilie : > 0,5 G/L ; hyperéosinophilie : > 1,5 G/L (risque de retentissement viscéral : cœur, poumon, peau, nerf) ; bilan initial : hémogramme avec frottis, électrophorèse des protéines, IgE totales, créatinine, transaminases, troponine si hyperéosinophilie, examen parasitologique des selles et sérologies orientées par l’exposition.",
    SHE, saisie=unique("+Supérieure à 1,5 G/L", "Supérieure à 0,1 G/L", "Supérieure à 0,05 G/L", "Supérieure à 15 G/L au minimum")))
C(Carte("eos-e3-ext1", "218-13", "etiologies", "Éosinophilie : causes cutanées et respiratoires", "multiple", 2,
    "Éosinophilie non parasitaire : causes allergiques ou systémiques ?",
    ["Granulomatose éosinophilique avec polyangéite", "Lymphome de Hodgkin", "Asthme"],
    ["Sang", "Éosinophile"],
    "Causes",
    "Causes non parasitaires d’éosinophilie : allergiques (asthme, dermatite atopique, rhinite), médicamenteuses (DRESS), néoplasiques (lymphome de Hodgkin, lymphomes T, syndromes myéloprolifératifs), systémiques (granulomatose éosinophilique avec polyangéite, maladie de Churg-Strauss), endocriniennes (insuffisance surrénale), syndrome hyperéosinophilique.",
    SHE, saisie=multiple("+Granulomatose éosinophilique avec polyangéite", "+Lymphome de Hodgkin", "+Asthme", "Infection bactérienne aiguë", "Corticothérapie au long cours")))
C(Carte("eos-e3-par1", "218-12", "germes", "Éosinophilie tropicale : bilharziose", "unique", 2,
    "Baignade en eau douce africaine, éosinophilie : parasitose ?",
    ["Bilharziose"],
    ["Voyage", "Eau douce"],
    "Parasitose",
    "Éosinophilie au retour de zone tropicale : helminthoses : bilharziose (baignade en eau douce), anguillulose (marche pieds nus ; risque d’anguillulose maligne sous corticoïdes : ivermectine préalable), ankylostomose, filarioses, toxocarose ; distomatose (cresson) ; diagnostic par sérologies et examens parasitologiques.",
    PAR, saisie=unique("+Bilharziose", "Toxoplasmose", "Giardiase", "Paludisme à P. falciparum")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("eos-g3-dress1", "218-10", "prises-en-charge", "DRESS : conduite", "multiple", 2,
    "DRESS : conduite à tenir ?",
    ["Arrêt du médicament suspect", "Recherche d’atteinte viscérale", "Déclaration de pharmacovigilance"],
    ["Toxidermie", "Urgence"],
    "Conduite",
    "DRESS : arrêt immédiat du médicament suspect (et contre-indication définitive), hospitalisation, bilan d’atteinte viscérale (transaminases, créatinine, NFS, troponine), dermocorticoïdes forts, corticothérapie générale si atteinte viscérale sévère, déclaration de pharmacovigilance, carte d’allergie.",
    PAR, saisie=multiple("+Arrêt du médicament suspect", "+Recherche d’atteinte viscérale", "+Déclaration de pharmacovigilance", "Réintroduction test à distance", "Poursuite du médicament sous corticoïdes")))
C(Carte("eos-g3-hel1", "218-03", "germes", "Helminthoses et éosinophilie", "match", 3,
    "Helminthose et mode de contamination : appariez.",
    ["Appariement"],
    ["Parasite", "Éosinophilie"],
    "Contamination",
    "Helminthoses à éosinophilie : anguillulose (pénétration cutanée, sols humides tropicaux ; risque d’anguillulose maligne sous corticoïdes), bilharziose (baignade en eau douce, Afrique), toxocarose (géophagie, chiens), trichinellose (viande de sanglier, cheval peu cuite), ascaridiose (aliments souillés).",
    COL, saisie=appariement(("Bilharziose", "Baignade en eau douce"), ("Trichinellose", "Viande de sanglier"), ("Anguillulose", "Marche pieds nus"), ("Toxocarose", "Contact avec les chiens"))))

# --- couverture 2026-12 (vague 42) ---
C(Carte("eos-j3-bil1", "218-15", "biologie", "Éosinophilie : première intention", "truefalse", 2,
    "Éosinophilie : examens de première intention, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sang", "Parasite"],
    "Bilan",
    "Première intention : examen parasitologique des selles répété 3 fois à quelques jours d’intervalle (avec technique de Baermann si séjour tropical, anguillulose), sérologies orientées par l’exposition, bilan hépatique, créatinine, radiographie de thorax, recherche de retentissement viscéral (troponine, ECG) ; un traitement d’épreuve par albendazole ou ivermectine se discute ; la biopsie médullaire n’est pas de première intention.",
    PAR, saisie=vrai_faux("V Selles répétées 3 fois | Selles une fois suffisent", "V Technique de Baermann après séjour tropical | Technique de Baermann sans intérêt", "F Biopsie médullaire de première intention | Biopsie médullaire de seconde intention")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("eos-k3-trop1", "218-12", "germes", "Éosinophilie au retour des tropiques", "match", 3,
    "Associer chaque parasite à son élément clé",
    ["Appariement"],
    ["Voyage", "Parasite"],
    "Tropical",
    "Éosinophilie au retour de zone tropicale : anguillulose (Strongyloides stercoralis persiste des décennies par auto-infestation, risque d’anguillulose maligne sous corticoïdes ou HTLV-1, sepsis à Gram négatif), bilharzioses (la bilharziose urogénitale a eu un foyer autochtone en Corse), filarioses, ankylostomose, larva migrans cutanée, toxocarose.",
    PAR, saisie=appariement(("Anguillule", "Forme maligne sous corticoïdes"), ("Bilharziose urogénitale", "Hématurie après baignade en eau douce"), ("Larva migrans cutanée", "Sillon serpigineux du pied"))))

# --- couverture 2026-12 (vague 44) ---
C(Carte("eos-l3-dre1", "218-10", "maladies", "DRESS", "truefalse", 2,
    "Délai, signes et conduite dans le DRESS : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Médicament", "Éosinophiles"],
    "DRESS",
    "DRESS (Drug Reaction with Eosinophilia and Systemic Symptoms) : délai long d’introduction du médicament (2 à 6 semaines, contrairement à l’urticaire : minutes à heures), éruption étendue, œdème du visage, fièvre, adénopathies, hyperéosinophilie, lymphocytes atypiques, atteintes viscérales (hépatite, néphrite, myocardite) ; arrêt du médicament et contre-indication définitive ; dermocorticoïdes forts, corticothérapie générale si atteinte viscérale sévère.",
    PAR, saisie=vrai_faux("V Délai de 2 à 6 semaines | Délai de quelques minutes", "V Œdème du visage | Œdème des chevilles isolé", "F Réintroduction prudente possible | Contre-indication définitive")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("eos-m3-hel1", "218-03", "etiologies", "Éosinophilie parasitaire", "truefalse", 2,
    "Hyperéosinophilie au retour de voyage, quels parasites : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Parasite", "Voyage"],
    "Helminthoses",
    "Parmi les parasitoses, ce sont essentiellement les helminthoses (vers) qui donnent une éosinophilie, maximale pendant la phase d’invasion tissulaire (souvent selon la courbe de Lavier) ; les protozooses ne donnent habituellement pas d’éosinophilie, sauf rares exceptions comme Cystoisospora belli ; une éosinophilie au retour de voyage oriente donc vers une helminthose ; anguillulose (sols humides tropicaux) : risque d’anguillulose maligne sous corticoïdes, ivermectine préalable.",
    PAR, saisie=vrai_faux("V Helminthoses : éosinophilie | Protozooses : éosinophilie habituelle", "V Maximale en phase d’invasion tissulaire | Maximale à la phase adulte intestinale tardive", "F Anguillulose sans risque sous corticoïdes | Anguillulose maligne sous corticoïdes")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("eos-o3-dress1", "218-10", "signes", "DRESS", "truefalse", 2,
    "Syndrome DRESS : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Médicament", "Éosinophiles"],
    "DRESS",
    "Le DRESS (Drug Reaction with Eosinophilia and Systemic Symptoms) se caractérise par un délai long d’introduction du médicament (2 à 6 semaines : anticonvulsivants, allopurinol, sulfamides) : éruption étendue, œdème du visage, fièvre, adénopathies, hyperéosinophilie, lymphocytes atypiques, atteinte viscérale (hépatite, néphrite, myocardite) ; arrêt immédiat du médicament suspect, dermocorticoïdes forts, corticothérapie générale si atteinte viscérale sévère ; carte d’allergie.",
    PAR, saisie=vrai_faux("V Délai de 2 à 6 semaines | Délai de quelques minutes", "V Œdème du visage | Respect du visage", "F Atteinte viscérale exceptionnelle | Atteinte viscérale fréquente")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("eos-q3-tt1", "218-10", "prises-en-charge", "DRESS : traitement", "unique", 2,
    "DRESS sans atteinte viscérale sévère : traitement ?",
    ["Dermocorticoïdes forts"],
    ["Peau", "Médicament"],
    "Traitement",
    "DRESS (Drug Reaction with Eosinophilia and Systemic Symptoms) : éruption étendue avec œdème du visage, fièvre, adénopathies, hyperéosinophilie, lymphocytes atypiques, atteinte viscérale (hépatique, rénale), 2 à 8 semaines après l’introduction du médicament (allopurinol, anticonvulsivants, sulfamides) ; arrêt du médicament, dermocorticoïdes forts, corticothérapie générale si atteinte viscérale sévère ; contrairement à l’urticaire, c’est une toxidermie grave.",
    COL, saisie=unique("+Dermocorticoïdes forts", "Corticothérapie générale d’emblée", "Antihistaminiques oraux", "Immunoglobulines IV")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("eos-s3-del1", "218-10", "signes", "DRESS : délai", "unique", 2,
    "DRESS : délai d’apparition après le début du médicament ?",
    ["2 à 8 semaines"],
    ["Médicament", "Peau"],
    "Délai",
    "DRESS (Drug Reaction with Eosinophilia and Systemic Symptoms) : éruption étendue avec œdème du visage, fièvre, adénopathies, hyperéosinophilie, atteinte viscérale (foie, rein), survenant 2 à 8 semaines après le début du médicament (contrairement à l’urticaire, immédiate) ; arrêt du médicament, corticothérapie générale si atteinte viscérale sévère, carte d’allergie.",
    COL, saisie=unique("+2 à 8 semaines", "Quelques minutes", "24 heures", "1 an")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-218-01", "218-04", "etiologies", "Éosinophilie", "unique", 6,
    "Éosinophiles et pneumopathie chronique « en photo négative d’œdème » : quelle maladie ?",
    ["Maladie de Carrington"],
    ["Opacités périphériques", "Corticosensible"],
    "Étiologie",
    "Femme asthmatique, fièvre prolongée, réponse en 48 heures aux corticoïdes.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Maladie de Carrington", "Sarcoïdose", "Fibrose idiopathique", "Protéinose alvéolaire")))
C(Carte("v70-218-02", "218-04", "complications", "Éosinophilie", "unique", 6,
    "Hyperéosinophilie persistante majeure : quel organe surveiller en priorité ?",
    ["Cœur"],
    ["Fibrose endomyocardique", "> 1,5 G/L"],
    "Anatomie",
    "Troponine, ECG et échographie cardiaque font partie du bilan.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Cœur", "Thyroïde", "Prostate", "Os")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-218-03", "218-09", "complications", "Hyperéosinophilie", "unique", 8,
    "Hyperéosinophilie et infarctus cérébraux multiples : quelle source ?",
    ["Thrombus cardiaque"],
    ["Endocarde lésé", "Micro-emboles jonctionnels"],
    "Complication",
    "Échographie cardiaque et anticoagulation.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Thrombus cardiaque", "Plaque carotidienne", "Dissection vertébrale", "Phlébite du mollet")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-218-04", "218-09", "signes", "Éosinophilie", "unique", 7,
    "Hyperéosinophilie, asthme et purpura avec pied tombant : quelle urgence ?",
    ["Vascularite EGPA"],
    ["Multinévrite", "Troponine et ECG"],
    "Sémiologie",
    "Corticothérapie rapide.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Vascularite EGPA", "Ascaridiose", "Allergie au pollen", "Gale")))
C(Carte("v70-218-05", "218-09", "etiologies", "Éosinophilie", "unique", 7,
    "Éosinophilie, œdème des paupières et myalgies après du sanglier cru : quelle parasitose ?",
    ["Trichinellose"],
    ["CPK élevées", "Barbecue de chasse"],
    "Étiologie",
    "Albendazole et corticoïdes.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Trichinellose", "Oxyurose", "Giardiose", "Ténia")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-218-06", "218-01", "biologie", "Éosinophilie", "unique", 7,
    "Éosinophilie : quelle variation physiologique dans la journée ?",
    ["Plus basse le matin"],
    ["Inverse du cortisol", "Hémogramme à refaire"],
    "Biologie",
    "Corticoïdes : éosinopénie.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Plus basse le matin", "Plus basse la nuit", "Triplée à jeun", "Doublée après repas")))
C(Carte("v70-218-07", "218-04", "etiologies", "Éosinophilie", "unique", 7,
    "Éosinophilie au retour des tropiques : quel traitement d’épreuve si bilan négatif ?",
    ["Ivermectine et albendazole"],
    ["Anguillulose redoutée", "Avant corticoïdes"],
    "Exploration",
    "Helminthes en cause.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Ivermectine et albendazole", "Chloroquine", "Métronidazole seul", "Amoxicilline")))
C(Carte("v70-218-08", "218-06", "etiologies", "Éosinophilie", "unique", 7,
    "Toux nocturne en Inde, filaires dans le sang : quel syndrome pulmonaire ?",
    ["Poumon éosinophile tropical"],
    ["IgE très élevées", "Diéthylcarbamazine"],
    "Étiologie",
    "Filariose lymphatique.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Poumon éosinophile tropical", "Löffler", "Katayama", "Aspergillose")))
C(Carte("v70-218-09", "218-08", "complications", "Éosinophilie", "unique", 7,
    "Hyperéosinophilie chronique : quel examen cardiaque répéter ?",
    ["Échocardiographie"],
    ["Tous les 6 mois environ", "Fibrose endomyocardique"],
    "Exploration",
    "Avec troponine.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Échocardiographie", "Coronarographie", "Scintigraphie osseuse", "Test d’effort")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-218-10", "218-12", "germes", "Éosinophilie", "unique", 7,
    "Retour d’Afrique, œdème migrateur, ver sous la conjonctive : quel parasite ?",
    ["Loa loa"],
    ["Taon", "Œdème de Calabar"],
    "Microbiologie",
    "Microfilarémie diurne.",
    ("ANOFEL · Parasitologie et mycologie médicales, éosinophilies parasitaires", "https://anofel.net"), saisie=unique("+Loa loa", "Wuchereria", "Ascaris", "Toxocara")))
C(Carte("v71-218-01", "218-03", "germes", "Giardia et éosinophiles", "unique", 6,
    "Giardiose : que montre habituellement la numération des éosinophiles ?",
    ["Un taux normal"],
    ["Protozoaire digestif", "Diarrhée du voyageur"],
    "Numération",
    "Un protozoaire digestif ne donne pas d’éosinophilie. Une éosinophilie fait chercher un ver.",
    ("ANOFEL · Parasitologie et mycologie médicales, éosinophilies parasitaires", "https://anofel.net"), saisie=unique("+Un taux normal", "Une hyperéosinophilie majeure", "Une éosinopénie profonde", "Une courbe de Lavier")))
C(Carte("v71-218-02", "218-11", "medicaments", "Toxocarose", "unique", 7,
    "Toxocarose symptomatique : quel antiparasitaire prescrire ?",
    ["Albendazole"],
    ["Larva migrans viscérale", "Ascaris du chien"],
    "Molécule",
    "L’albendazole traite la larva migrans viscérale. On vermifuge aussi les animaux et on protège les bacs à sable.",
    ("ANOFEL · Parasitologie et mycologie médicales, éosinophilies parasitaires", "https://anofel.net"), saisie=unique("+Albendazole", "Praziquantel", "Métronidazole", "Atovaquone")))
C(Carte("v71-218-03", "218-12", "medicaments", "Bilharziose", "unique", 5,
    "Bilharziose chronique : quel médicament en prise unique ?",
    ["Praziquantel"],
    ["40 mg/kg", "Actif sur les vers adultes"],
    "Molécule",
    "Le praziquantel tue les vers adultes, pas les formes jeunes : on traite à distance du bain contaminant.",
    ("ANOFEL · Parasitologie et mycologie médicales, éosinophilies parasitaires", "https://anofel.net"), saisie=unique("+Praziquantel", "Albendazole", "Ivermectine", "Mébendazole")))
C(Carte("v71-218-04", "218-05", "medicaments", "Éosinophilie clonale", "unique", 7,
    "Néoplasie avec réarrangement FIP1L1-PDGFRA : quel médicament est très efficace ?",
    ["Imatinib"],
    ["Inhibiteur de tyrosine kinase", "Faible dose"],
    "Molécule",
    "L’imatinib à faible dose donne des rémissions rapides. Des corticoïdes couvrent le début si le cœur est atteint.",
    ("Valent P et al. Eosinophil disorders and hypereosinophilic syndromes, ICOG-EO consensus. J Allergy Clin Immunol 2012;130:607-12", "https://doi.org/10.1016/j.jaci.2012.02.019"), saisie=unique("+Imatinib", "Mépolizumab", "Rituximab", "Azacitidine")))
C(Carte("v71-218-05", "218-14", "germes", "Ver qui passe au poumon", "unique", 7,
    "Quel ver traverse le poumon et donne des infiltrats fugaces ?",
    ["Ascaris"],
    ["Syndrome de Löffler", "Éosinophilie"],
    "Parasite",
    "L’examen des selles est négatif à ce stade : les œufs viennent deux mois après.",
    ("ANOFEL · Parasitologie et mycologie médicales, éosinophilies parasitaires", "https://anofel.net"), saisie=unique("+Ascaris", "Oxyure", "Trichine", "Ténia")))
C(Carte("v71-218-06", "218-09", "medicaments", "Larves avant cortisone", "unique", 5,
    "Séjour tropical ancien, corticoïdes prévus : que donner d’abord ?",
    ["Ivermectine"],
    ["Anguillules", "Dose unique"],
    "Molécule",
    "L’anguillule survit trente ans dans l’intestin.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Ivermectine", "Praziquantel", "Albendazole seul", "Métronidazole")))
C(Carte("v71-218-07", "218-09", "maladies", "Asthme, purpura, pied tombant", "unique", 6,
    "Quelle vascularite associe asthme tardif et éosinophiles élevés ?",
    ["Vascularite EGPA"],
    ["Anciennement Churg-Strauss", "ANCA anti-MPO"],
    "Vascularite",
    "L’atteinte cardiaque fait le pronostic.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Vascularite EGPA", "Artérite de Takayasu", "Maladie de Wegener", "Vascularite à IgA")))
C(Carte("v71-218-08", "218-09", "complications", "Cœur menacé", "unique", 6,
    "Hyperéosinophilie et troponine haute : quelle atteinte craindre ?",
    ["Myocardite à éosinophiles"],
    ["IRM cardiaque", "Corticoïdes en urgence"],
    "Atteinte",
    "Une fibrose endomyocardique peut suivre.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Myocardite à éosinophiles", "Infarctus par athérome", "Péricardite virale", "Endocardite bactérienne")))
C(Carte("v71-218-09", "218-10", "maladies", "HHV-6 se réveille", "unique", 2,
    "Éosinophilie et réactivation de HHV-6 : quelle toxidermie ?",
    ["DRESS"],
    ["Atteinte du foie fréquente", "Deux à huit semaines"],
    "Toxidermie",
    "Le foie est l’organe le plus touché.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+DRESS", "Urticaire", "Érythème pigmenté fixe", "Photosensibilité")))
C(Carte("v71-218-10", "218-10", "medicaments", "Pas d’organe touché", "unique", 3,
    "DRESS modéré, foie et rein intacts : quel traitement local ?",
    ["Dermocorticoïdes forts"],
    ["Après arrêt du médicament", "Surveillance prolongée"],
    "Traitement",
    "La cortisone générale est pour les formes viscérales.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Dermocorticoïdes forts", "Antifongique local", "Antibiotique local", "Rétinoïde topique")))
C(Carte("v71-218-11", "218-04", "etiologies", "Rhinite, asthme, eczéma", "unique", 1,
    "Éosinophiles à 0,9 G/L chez un asthmatique : quelle explication d’abord ?",
    ["Atopie"],
    ["IgE totales augmentées", "Terrain familial"],
    "Cause",
    "Hors des pays tropicaux, c’est la première explication.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Atopie", "Leucémie à éosinophiles", "Maladie de Hodgkin", "Ankylostomose")))
C(Carte("v71-218-12", "218-04", "maladies", "Le négatif de l’œdème", "unique", 3,
    "Opacités périphériques migratrices, éosinophiles au lavage : quelle maladie ?",
    ["Maladie de Carrington"],
    ["Femme asthmatique", "Corticosensible"],
    "Maladie",
    "La réponse aux corticoïdes est spectaculaire.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Maladie de Carrington", "Aspergillose invasive", "Pneumopathie d’hypersensibilité", "Sarcoïdose")))
C(Carte("v71-218-13", "218-04", "medicaments", "Traiter sans avoir trouvé", "unique", 3,
    "Quelle association antihelminthique large propose-t-on à l’aveugle ?",
    ["Ivermectine et albendazole"],
    ["Anguillulose, helminthes", "Contrôle à trois mois"],
    "Traitement",
    "L’anguillulose doit être couverte avant tout corticoïde.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Ivermectine et albendazole", "Métronidazole et paromomycine", "Praziquantel seul", "Quinine")))
C(Carte("v71-218-14", "218-09", "seuils", "Un taux qui persiste", "unique", 2,
    "Syndrome hyperéosinophilique : quel taux doit persister ?",
    ["> 1,5 G/L"],
    ["Deux numérations", "Atteinte d’organe"],
    "Taux",
    "On cherche alors une atteinte cardiaque, pulmonaire ou neurologique.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+> 1,5 G/L", "> 0,3 G/L", "> 0,8 G/L", "> 10 G/L")))
C(Carte("v71-218-15", "218-09", "complications", "Un cœur tapissé de caillots", "unique", 3,
    "Endocardite de Löffler : d’où viennent les embolies cérébrales ?",
    ["Thrombus cardiaque"],
    ["Endocarde lésé", "IRM myocardique"],
    "Source",
    "Les éosinophiles abîment l’endocarde, où se forment des caillots.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Thrombus cardiaque", "Plaque carotidienne", "Phlébite surale", "Embolie graisseuse")))
C(Carte("v71-218-16", "218-09", "germes", "Du gibier mal cuit", "unique", 1,
    "Quelle parasitose contracte-t-on en mangeant du sanglier mal cuit ?",
    ["Trichinellose"],
    ["CPK élevées", "Œdème palpébral"],
    "Parasitose",
    "Les larves s’enkystent dans les muscles et élèvent les CPK.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Trichinellose", "Toxocarose", "Anguillulose", "Distomatose")))
C(Carte("v71-218-17", "218-08", "imagerie", "Le cœur en danger silencieux", "unique", 2,
    "Éosinophiles à 6 G/L depuis un an : quel examen refaire régulièrement même sans symptôme ?",
    ["Échocardiographie"],
    ["Fibrose endomyocardique", "Thrombus intraventriculaire"],
    "Examen",
    "Elle cherche fibrose et thrombus intraventriculaire.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Échocardiographie", "Coloscopie", "Audiogramme", "Ostéodensitométrie")))
C(Carte("v71-218-18", "218-14", "etiologies", "Promenons-nous dans les bois", "unique", 2,
    "Échinococcose alvéolaire autochtone : quelle contamination ?",
    ["Baies sauvages et renard"],
    ["Est de la France", "Foie"],
    "Contamination",
    "Congeler ne suffit pas toujours : il faut cuire.",
    ("ANOFEL · Parasitologie et mycologie médicales, éosinophilies parasitaires", "https://anofel.net"), saisie=unique("+Baies sauvages et renard", "Poisson cru et hareng", "Viande de porc fumée", "Eau de piscine")))
C(Carte("v71-218-19", "218-01", "biologie", "L’ombre du cortisol", "unique", 6,
    "Numération à 8 h ou à 20 h : comment est l’éosinophilie au lever ?",
    ["Plus basse"],
    ["Cortisol", "Cycle nycthéméral"],
    "Variation",
    "On compare donc des prélèvements faits à la même heure.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Plus basse", "Plus élevée", "Identique", "Nulle")))
C(Carte("v71-218-20", "218-06", "maladies", "Des sifflements à deux heures du matin", "unique", 7,
    "Wuchereria et crises d’asthme nocturnes : quel syndrome ?",
    ["Poumon éosinophile tropical"],
    ["IgE très élevées", "Diéthylcarbamazine"],
    "Syndrome",
    "Les microfilaires sont piégées dans les capillaires pulmonaires.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 218 Éosinophilie", "https://www.sfh.hematologie.net"), saisie=unique("+Poumon éosinophile tropical", "Poumon de fermier", "Syndrome de Churg et Strauss", "Aspergillose allergique")))
C(Carte("v71-218-21", "218-11", "medicaments", "Un bac à sable", "unique", 7,
    "Larva migrans viscérale avec forte éosinophilie : quel traitement cinq jours ?",
    ["Albendazole"],
    ["Chiens et chats", "Hépatomégalie"],
    "Traitement",
    "Les formes sans symptôme ne se traitent pas toujours.",
    ("ANOFEL · Parasitologie et mycologie médicales, éosinophilies parasitaires", "https://anofel.net"), saisie=unique("+Albendazole", "Praziquantel", "Métronidazole", "Atovaquone")))
