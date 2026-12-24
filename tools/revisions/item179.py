"""Item 179 · Risques sanitaires liés à l’eau et à l’alimentation. Toxi-infections alimentaires."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

PILLY = ("CMIT · ECN Pilly, item 179 Risques sanitaires liés à l’eau et à l’alimentation", "https://www.infectiologie.com")
SPF = ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr")

LOT = Lot(items=[179], theme={179: "prevention"}, icone={179: "microbe"}, etiquette={179: "Risques liés à l’eau et à l’alimentation"})
C = LOT.cartes.append

C(Carte("eaux-parasites-eau", "179-01", "germes", "Parasitoses transmises par l’eau", "multi", 2,
    "Parasitoses transmises par la consommation d’eau ?",
    ["Cryptosporidiose"],
    ["Kystes", "Chlore"],
    "Résistent au chlore",
    "Parasitoses transmises par l’eau de boisson : cryptosporidiose (oocystes résistants au chlore, épidémies hydriques, diarrhée grave chez l’immunodéprimé), giardiose, amœbose (Entamoeba histolytica, en zone tropicale), cyclosporose. La distomatose (Fasciola) se contracte par le cresson sauvage et la bilharziose par contact cutané avec l’eau douce, non par ingestion.",
    PILLY, saisie=multiple("+Cryptosporidiose", "+Giardiose", "+Amœbose", "Toxoplasmose", "Bilharziose par ingestion")))
C(Carte("eaux-parasites-aliments", "179-02", "germes", "Parasitoses transmises par les aliments", "match", 2,
    "Associez chaque parasitose à l’aliment en cause.",
    ["Trichinellose → viande de cheval ou sanglier"],
    ["Cuisson", "Viande"],
    "Aliments",
    "Parasitoses alimentaires : toxoplasmose (viande peu cuite, crudités mal lavées), tæniasis (T. saginata par le bœuf, T. solium par le porc), trichinellose (viande de cheval, de sanglier ou de porc peu cuite), anisakidose (poisson cru), distomatose (cresson sauvage), échinococcose alvéolaire (baies et végétaux souillés par les déjections de renard). Prévention : cuisson à cœur, congélation, lavage des végétaux.",
    PILLY, saisie=appariement(("Trichinellose", "Viande de sanglier"), ("Anisakidose", "Poisson cru"), ("Distomatose", "Cresson sauvage"), ("Tæniasis à T. saginata", "Bœuf peu cuit"))))
C(Carte("eaux-risques-eau", "179-03", "sante-publique", "Risques liés à la consommation d’eau", "sort", 2,
    "Risque infectieux ou chimique lié à l’eau ?",
    ["Saturnisme : chimique"],
    ["Microbiologique", "Plomb"],
    "Deux familles",
    "Risques liés à l’eau : infectieux (bactéries entériques, E. coli, salmonelles, Campylobacter, choléra en zone d’endémie, virus entériques, norovirus, hépatite A et E, parasites ; légionellose par inhalation d’aérosols d’eau chaude) et chimiques (plomb des canalisations anciennes, saturnisme ; nitrates chez le nourrisson, méthémoglobinémie ; pesticides ; arsenic ; fluor en excès, fluorose ; sous-produits de chloration).",
    PILLY, saisie=tri("Infectieux", "Chimique", a=["Norovirus", "Hépatite A", "Cryptosporidium"], b=["Plomb", "Nitrates", "Arsenic"])))
C(Carte("eaux-pollution", "179-04", "sante-publique", "Sources de pollution de l’eau", "multi", 3,
    "Sources de pollution de l’eau destinée à la consommation ?",
    ["Activités agricoles"],
    ["Ponctuelle", "Diffuse"],
    "Nitrates",
    "Sources de pollution : diffuses (activités agricoles, engrais, nitrates, pesticides, effluents d’élevage) ou ponctuelles (rejets urbains et eaux usées, rejets industriels, décharges), naturelles (arsenic, fluor des sols), accidentelles (inondation, rupture de canalisation), et pollution dans les réseaux intérieurs (canalisations en plomb, stagnation et légionelles dans les réseaux d’eau chaude).",
    PILLY, saisie=multiple("+Engrais agricoles", "+Rejets d’eaux usées", "+Canalisations en plomb", "+Rejets industriels", "Rayonnement cosmique", "Ozone stratosphérique")))
C(Carte("eaux-prevention-eau", "179-05", "prises-en-charge", "Prévention des risques liés à l’eau", "truefalse", 2,
    "Vrai ou faux sur la prévention des risques liés à l’eau ?",
    ["Contrôle sanitaire par l’ARS"],
    ["Périmètre de protection", "Chloration"],
    "ARS",
    "Prévention : protection des captages (périmètres de protection), traitement de l’eau (filtration, désinfection par chlore, ozone ou ultraviolets), contrôle sanitaire réglementaire organisé par l’ARS (paramètres microbiologiques et chimiques, limites de qualité), autosurveillance par l’exploitant, entretien des réseaux (remplacement des canalisations en plomb, maintien de l’eau chaude au-dessus de 50 à 55 °C contre les légionelles). En voyage : eau en bouteille capsulée, ébullition ou désinfection.",
    PILLY, saisie=vrai_faux("V Le contrôle sanitaire de l’eau relève de l’ARS | Le contrôle sanitaire de l’eau relève de l’ANSM", "V Le maintien de l’eau chaude à haute température prévient les légionelles | L’eau chaude maintenue à basse température prévient les légionelles", "F Le chlore détruit sûrement les oocystes de Cryptosporidium | Le chlore détruit mal les oocystes de Cryptosporidium", "F Le contrôle de l’eau du robinet est facultatif | Le contrôle de l’eau du robinet est obligatoire")))
C(Carte("eaux-risques-alimentation", "179-06", "sante-publique", "Risques liés à l’alimentation", "multi", 2,
    "Risques sanitaires liés à l’alimentation ?",
    ["Toxi-infections alimentaires"],
    ["Toxines", "Contaminants"],
    "Plusieurs risques",
    "Risques liés à l’alimentation : infectieux (bactéries, toxines, virus, parasites, prions), chimiques (résidus de pesticides, métaux lourds comme le mercure des grands poissons ou le plomb, dioxines, mycotoxines, contaminants néoformés à la cuisson), allergiques (allergènes à déclaration obligatoire sur l’étiquetage) et nutritionnels (excès de sel, de sucres, de graisses saturées). Populations à risque : femmes enceintes (listériose, toxoplasmose), immunodéprimés, sujets âgés, nourrissons (botulisme infantile et miel avant 1 an).",
    PILLY, saisie=multiple("+Toxi-infections alimentaires", "+Mercure des grands poissons", "+Allergènes alimentaires", "+Listériose de la femme enceinte", "Radon domestique", "Bruit des transports")))
C(Carte("eaux-tiac-definition", "179-07", "maladies", "Définition d’une TIAC", "single", 1,
    "Définition d’une toxi-infection alimentaire collective ?",
    ["Au moins 2 cas, même aliment"],
    ["2 cas", "Même origine"],
    "Deux cas",
    "TIAC : survenue d’au moins deux cas groupés d’une symptomatologie similaire, en général digestive, dont on peut rapporter la cause à une même origine alimentaire. Tableaux : diarrhée et vomissements à incubation courte (toxines préformées : staphylocoque doré, 1 à 6 h, vomissements au premier plan, sans fièvre ; Bacillus cereus), diarrhée fébrile ou cholériforme à incubation plus longue (salmonelles, Campylobacter, Clostridium perfringens, norovirus), signes neurologiques (botulisme, scombroïde avec flush par histamine, ciguatera).",
    SPF, saisie=unique("+Au moins 2 cas, même aliment", "Au moins 10 cas dans une collectivité", "Un cas d’infection confirmée par coproculture", "Une diarrhée fébrile hospitalisée")))
C(Carte("eaux-tiac-agents", "179-08", "germes", "Agents de TIAC", "match", 1,
    "Associez chaque agent de TIAC à son tableau ou aliment typique.",
    ["Staphylocoque doré → vomissements en 2 à 4 h"],
    ["Délai des symptômes", "Toxine"],
    "Incubation",
    "Salmonelles non typhiques (première cause de TIAC confirmées en France) : œufs, produits à base d’œufs crus, volailles, incubation 12 à 48 h, diarrhée fébrile. Staphylocoque doré : toxine préformée, plats manipulés (pâtisseries, plats cuisinés), incubation 2 à 4 h, vomissements sans fièvre. Clostridium perfringens : plats préparés à l’avance en grande quantité (restauration collective), incubation 8 à 24 h. Bacillus cereus : riz. Norovirus : coquillages, aliments manipulés. Clostridium botulinum : conserves artisanales, jambon, paralysies descendantes.",
    SPF, saisie=appariement(("Staphylocoque doré", "Vomissements en 2 à 4 heures"), ("Salmonelle", "Œufs crus et diarrhée fébrile"), ("Clostridium botulinum", "Conserves artisanales et paralysie"), ("Bacillus cereus", "Riz réchauffé"))))
C(Carte("eaux-tiac-signalement", "179-09", "sante-publique", "Signalement d’une TIAC", "truefalse", 1,
    "Vrai ou faux sur le signalement d’une suspicion de TIAC ?",
    ["Déclaration obligatoire à l’ARS sans délai"],
    ["MDO", "DDPP"],
    "Signalement",
    "La TIAC est une maladie à déclaration obligatoire : tout médecin (ou responsable d’établissement, de restauration collective) qui suspecte une TIAC doit la signaler sans délai à l’ARS (ou à la DDPP, direction départementale de la protection des populations), par tout moyen, sans attendre la confirmation microbiologique. Le médecin fait réaliser des prélèvements chez les malades (coprocultures, vomissements), et l’établissement conserve les plats témoins.",
    SPF, saisie=vrai_faux("V La TIAC est une maladie à déclaration obligatoire | La TIAC n’est pas à déclaration obligatoire", "V Le signalement n’attend pas la confirmation microbiologique | Le signalement attend la confirmation microbiologique", "F Seul le laboratoire peut la signaler | Tout médecin peut la signaler", "F Le signalement se fait par courrier dans le mois | Le signalement se fait sans délai")))
C(Carte("eaux-tiac-investigation", "179-10", "methodologie", "Investigation d’une TIAC", "order", 3,
    "Ordonnez les étapes de l’investigation d’une TIAC.",
    ["Confirmer l’épidémie et le diagnostic"],
    ["Enquête", "Aliment suspect"],
    "Étapes",
    "Investigation (ARS, Santé publique France, services vétérinaires) : confirmer l’existence de la TIAC et le diagnostic ; définir les cas et les recenser ; décrire l’épisode en temps, lieu et personnes (courbe épidémique, incubation) ; formuler des hypothèses sur l’aliment et l’agent ; les tester par une enquête épidémiologique analytique (cohorte rétrospective ou cas-témoins, taux d’attaque par aliment), microbiologique (malades, plats témoins) et vétérinaire (traçabilité, hygiène de la chaîne) ; mesures correctives et de prévention.",
    SPF, saisie=ordre("Confirmer la TIAC", "Recenser et décrire les cas", "Formuler des hypothèses", "Enquête analytique et microbiologique", "Mesures correctives")))
C(Carte("eaux-tiac-prevention", "179-11", "prises-en-charge", "Prévention des TIAC", "multi", 1,
    "Mesures de prévention des TIAC ?",
    ["Respect de la chaîne du froid"],
    ["Traçabilité", "Personnel de cuisine"],
    "Température des aliments",
    "Prévention : hygiène des mains et du personnel (éviction des personnels malades ou porteurs de lésions cutanées infectées), respect de la chaîne du froid et du chaud, cuisson suffisante, séparation des aliments crus et cuits, délai court entre préparation et consommation, refroidissement rapide, conservation de plats témoins pendant 5 jours en restauration collective, méthode HACCP, contrôle vétérinaire et traçabilité, éducation des consommateurs (œufs crus, conserves maison).",
    SPF, saisie=multiple("+Respect de la chaîne du froid", "+Hygiène des mains", "+Plats témoins en restauration collective", "+Cuisson à cœur", "Réchauffage lent à température ambiante", "Décongélation sur le plan de travail")))

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 16) ---
C(Carte("eaux-r-ris1", "179-06", "sante-publique", "Risques alimentaires", "match", 5,
    "Associer risque alimentaire et exemple",
    ["Associer"],
    ["Étiquetage", "Cuisson"],
    "Risques",
    "Microbiologiques (TIAC) ; chimiques : résidus de pesticides, contaminants néoformés à la cuisson (acrylamide), métaux ; nutritionnels : excès de sel, de sucres, de graisses saturées ; allergiques : allergènes à déclaration obligatoire sur l’étiquetage. Populations à risque : femmes enceintes, jeunes enfants, sujets âgés, immunodéprimés.",
    SPF, saisie=appariement(("Acrylamide", "Contaminant néoformé"), ("Arachide", "Allergène étiqueté"), ("Graisses saturées", "Nutritionnel"), ("Résidus de pesticides", "Chimique"))))
C(Carte("eaux-r-ger1", "179-08", "germes", "TIAC : première cause", "single", 4,
    "Première cause de TIAC confirmées en France ?",
    ["Salmonella"],
    ["Œufs", "Confirmées"],
    "Agents",
    "Salmonella : première cause de TIAC confirmées (produits à base d’œufs crus, incubation 12 à 48 h) ; S. aureus : toxine préformée ; Clostridium perfringens : plats préparés à l’avance en grande quantité, incubation 8 à 24 h ; Bacillus cereus.",
    SPF, saisie=unique("+Salmonella", "Clostridium botulinum", "Listeria", "Campylobacter")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("eaux-t-tiac1", "179-07", "sante-publique", "Définition de la TIAC", "single", 3,
    "TIAC : nombre minimal de cas groupés ?",
    ["Deux"],
    ["Même origine", "Symptômes similaires"],
    "Définition",
    "TIAC : survenue d’au moins deux cas groupés d’une symptomatologie similaire, en général digestive, dont on peut rapporter la cause à une même origine alimentaire ; déclaration obligatoire.",
    SPF, saisie=unique("+Deux", "Cinq", "Dix", "Vingt")))
C(Carte("eaux-t-tiac2", "179-07", "germes", "Présentations des TIAC", "match", 4,
    "TIAC : présentation ?",
    ["Appariement"],
    ["Incubation", "Toxine"],
    "Formes cliniques",
    "Vomissements à incubation courte (1-6 h), vomissements au premier plan : toxine préformée (S. aureus, B. cereus). Cholériforme à incubation plus longue (8-24 h) : C. perfringens. Invasive fébrile : Salmonella, Campylobacter. Scombroïde avec flush par histamine (thon). Neurologique : botulisme.",
    PILLY, saisie=appariement(("Vomissements après 2 h", "Staphylococcus aureus"), ("Flush après du thon", "Histamine"), ("Diarrhée fébrile", "Salmonella"), ("Diplopie, mydriase", "Botulisme"))))
C(Carte("eaux-t-eau1", "179-03", "etiologies", "Risques liés à l’eau", "match", 4,
    "Risque lié à l’eau : voie ?",
    ["Appariement"],
    ["Hydrique", "Exposition"],
    "Risques",
    "Risques liés à l’eau : bactéries entériques et virus entériques (ingestion), choléra en zone d’endémie, légionellose par inhalation d’aérosols d’eau chaude, leptospirose (contact cutané), saturnisme par le plomb des canalisations anciennes, nitrates.",
    PILLY, saisie=appariement(("Légionellose", "Aérosols d’eau chaude"), ("Saturnisme", "Canalisations anciennes"), ("Leptospirose", "Contact cutané"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("eaux-i-pre1", "179-05", "sante-publique", "Eau : prévention", "match", 4,
    "Risque hydrique et mesure : appariez.",
    ["Appariement"],
    ["Distribution", "Captage"],
    "Eau",
    "Légionelles : maintien de l’eau chaude au-dessus de 50 à 55 °C. Plomb : remplacement des canalisations en plomb. Contamination de la ressource : protection des captages (périmètres de protection). Qualité : contrôle sanitaire des paramètres microbiologiques et chimiques (limites de qualité).",
    SPF, saisie=appariement(("Légionelles", "Eau chaude au-dessus de 55 °C"), ("Saturnisme", "Canalisations remplacées"), ("Pollution de la ressource", "Périmètres de protection"), ("Germes fécaux", "Contrôle microbiologique"))))
C(Carte("eaux-i-pre2", "179-05", "sante-publique", "Légionelles : prévention", "unique", 4,
    "Réseau d’eau chaude : température contre les légionelles ?",
    ["Au-dessus de 50 à 55 °C"],
    ["Ballon", "Bouclage"],
    "Température",
    "Les légionelles prolifèrent entre 25 et 45 °C : maintenir l’eau chaude au-dessus de 50 à 55 °C dans le réseau (et 60 °C en production), éviter les bras morts, détartrer.",
    SPF, saisie=unique("+Au-dessus de 50 à 55 °C", "Entre 30 et 40 °C", "Au-dessous de 25 °C", "Autour de 45 °C")))
C(Carte("eaux-i-tia1", "179-09", "sante-publique", "TIAC : signalement", "multiple", 4,
    "Suspicion de TIAC en cantine : actions ?",
    ["Signalement à l’ARS", "Coprocultures chez les malades", "Conservation des plats témoins", "Information de la DDPP"],
    ["Restauration collective", "Médecin"],
    "TIAC",
    "TIAC : au moins 2 cas groupés avec symptomatologie similaire rapportée à une même origine alimentaire. Déclaration obligatoire à l’ARS (ou à la DDPP, direction départementale de la protection des populations) par le médecin ou le responsable d’établissement de restauration collective. Le médecin fait réaliser des prélèvements (coprocultures) chez les malades et l’établissement conserve les plats témoins.",
    SPF, saisie=multiple("+Signalement à l’ARS", "+Coprocultures chez les malades", "+Conservation des plats témoins", "+Information de la DDPP", "Destruction immédiate des restes", "Antibiothérapie des convives asymptomatiques")))
C(Carte("eaux-i-tia2", "179-09", "sante-publique", "TIAC : qui déclare", "vrai_faux", 4,
    "Déclaration d’une TIAC : vrai ou faux ?",
    ["Vrai/Faux"],
    ["ARS", "Cantine"],
    "Déclaration",
    "La déclaration peut être faite par le médecin ou par le responsable de l’établissement de restauration collective, à l’ARS ou à la DDPP ; les plats témoins sont conservés par l’établissement.",
    SPF, saisie=vrai_faux("V Responsable d’établissement déclarant possible | Médecin déclarant exclusif", "V Plats témoins conservés | Plats témoins détruits", "V DDPP destinataire possible | Préfecture destinataire exclusive")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("eaux-l-par1", "179-01", "germes", "Parasitoses liées à l’eau", "match", 3,
    "Parasitose et mode de contamination : appariez.",
    ["Appariement"],
    ["Boisson", "Contamination"],
    "Contamination",
    "Eau de boisson : giardiose, amœbose, cryptosporidiose (oocystes résistants au chlore, épidémies hydriques, diarrhée grave chez l’immunodéprimé). Bilharziose : par contact cutané avec l’eau douce. Distomatose (fasciolose) : se contracte par le cresson sauvage.",
    PILLY, saisie=appariement(("Bilharziose", "Baignade en eau douce"), ("Fasciolose", "Cresson sauvage"), ("Cryptosporidiose", "Oocystes résistants au chlore"))))
C(Carte("eaux-l-par2", "179-01", "germes", "Cryptosporidiose", "truefalse", 3,
    "Cryptosporidiose : vrai ou faux ?",
    ["Évaluer"],
    ["Boisson", "Épidémies"],
    "Caractéristiques",
    "Cryptosporidium : oocystes résistants au chlore, responsables d’épidémies hydriques ; diarrhée spontanément résolutive chez l’immunocompétent, grave et prolongée chez l’immunodéprimé (VIH avec CD4 bas).",
    SPF, saisie=vrai_faux("V Oocystes résistants au chlore | Oocystes détruits par la chloration", "V Grave chez l’immunodéprimé | Bénigne chez l’immunodéprimé", "V Épidémies hydriques | Transmission par piqûre d’insecte")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("eaux-a-pol1", "179-04", "sante-publique", "Sources de pollution de l’eau", "match", 3,
    "Pollution de l’eau et origine : appariez.",
    ["Appariement"],
    ["Contamination", "Réseau"],
    "Sources",
    "Pollution ponctuelle : rejets industriels, stations d’épuration. Pollution diffuse : nitrates et pesticides agricoles, effluents d’élevage. Origine naturelle : arsenic, fluor des sols. Pollution dans les réseaux intérieurs : plomb des canalisations anciennes, légionelles dans les réseaux d’eau chaude.",
    SPF, saisie=appariement(("Nitrates agricoles", "Pollution diffuse"), ("Plomb", "Canalisations anciennes"), ("Légionelles", "Réseaux d’eau chaude"), ("Fluor", "Origine naturelle"))))
C(Carte("eaux-a-pol2", "179-04", "sante-publique", "Pollution domestique de l’eau", "unique", 3,
    "Eau du robinet : contaminant lié aux canalisations anciennes ?",
    ["Plomb"],
    ["Réseau", "Saturnisme"],
    "Réseaux",
    "Les canalisations anciennes en plomb contaminent l’eau du robinet (saturnisme) ; les légionelles prolifèrent dans les réseaux d’eau chaude mal entretenus.",
    SPF, saisie=unique("+Plomb", "Nitrates", "Fluor", "Arsenic")))
C(Carte("eaux-a-pal1", "179-02", "germes", "Parasitoses alimentaires", "match", 3,
    "Aliment et parasite : appariez.",
    ["Appariement"],
    ["Cuisson", "Contamination"],
    "Parasitoses",
    "Bœuf peu cuit : Taenia saginata. Porc peu cuit : Taenia solium (cysticercose), trichinellose (viande de porc ou de cheval). Végétaux souillés par les déjections de renard (baies sauvages) : échinococcose alvéolaire. Crudités mal lavées : toxoplasmose, amoebose. Cresson sauvage : fasciolose.",
    PILLY, saisie=appariement(("Bœuf peu cuit", "Taenia saginata"), ("Baies sauvages souillées", "Échinococcose alvéolaire"), ("Cresson sauvage", "Fasciolose"), ("Porc peu cuit", "Taenia solium"))))
C(Carte("eaux-a-pal2", "179-02", "germes", "Échinococcose alvéolaire", "unique", 3,
    "Échinococcose alvéolaire : source de contamination ?",
    ["Végétaux souillés par le renard"],
    ["Foie", "Est"],
    "Parasitoses",
    "L’échinococcose alvéolaire (Echinococcus multilocularis) se contracte en consommant des végétaux souillés par les déjections de renard (baies, pissenlits) ou au contact de chiens.",
    PILLY, saisie=unique("+Végétaux souillés par le renard", "Poisson cru", "Bœuf saignant", "Eau minérale")))
C(Carte("eaux-a-tia2", "179-10", "sante-publique", "TIAC : acteurs", "multiple", 3,
    "TIAC : acteurs de l’investigation ?",
    ["ARS", "Services vétérinaires", "Santé publique France"],
    ["Enquête", "Aliment"],
    "Acteurs",
    "L’ARS reçoit le signalement et coordonne ; les services vétérinaires (DDPP) enquêtent sur les aliments et les plats témoins ; Santé publique France appuie l’investigation épidémiologique.",
    SPF, saisie=multiple("+ARS", "+Services vétérinaires", "+Santé publique France", "Ordre des médecins", "Préfecture de police")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("eaux-w2-tia1", "179-07", "germes", "Symptomatologies de TIAC", "match", 3,
    "Associer chaque tableau de TIAC à son agent probable.",
    ["Appariement"],
    ["Repas", "Incubation"],
    "Orientation",
    "TIAC : vomissements au premier plan, à incubation courte (1-6 h), sans fièvre : toxine staphylococcique ou Bacillus cereus. Diarrhée cholériforme à incubation plus longue (8-24 h) : Clostridium perfringens. Diarrhée fébrile à 12-48 h : Salmonella, Campylobacter. Signes neurologiques (diplopie) : botulisme.",
    PILLY, saisie=appariement(("Vomissements en 1-6 h", "Staphylocoque doré"), ("Diarrhée fébrile en 24-48 h", "Salmonelle"), ("Diplopie et sécheresse buccale", "Botulisme"), ("Diarrhée hydrique en 8-24 h", "Clostridium perfringens"))))
C(Carte("eaux-w2-pre1", "179-11", "sante-publique", "Prévention des TIAC", "multiple", 2,
    "Mesures de prévention des TIAC en restauration collective ?",
    ["Respect de la chaîne du froid", "Séparation des aliments crus et cuits", "Éviction des personnels malades ou porteurs de plaies infectées", "Méthode HACCP"],
    ["Cuisine", "Hygiène"],
    "Prévention",
    "Prévention : chaîne du froid, cuisson suffisante, refroidissement rapide, délai court entre préparation et consommation, séparation des aliments crus et cuits, hygiène des mains, éviction des personnels malades et porteurs de lésions cutanées infectées, plats témoins, méthode HACCP.",
    PILLY, saisie=multiple("+Respect de la chaîne du froid", "+Séparation des aliments crus et cuits", "+Éviction des personnels malades ou porteurs de plaies infectées", "+Méthode HACCP", "Préparation des repas la veille à température ambiante", "Personnels malades maintenus en cuisine")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("eaux-x2-tia1", "179-08", "germes", "Agents des TIAC", "match", 3,
    "Associer chaque agent de TIAC à son contexte.",
    ["Appariement"],
    ["Aliment", "Collectivité"],
    "Incubation",
    "Salmonella (première cause de TIAC confirmées en France) : produits à base d’œufs crus, incubation 12 à 48 h, fièvre. Staphylococcus aureus : toxine préformée, incubation 1 à 6 h, vomissements sans fièvre. Clostridium perfringens : plats préparés à l’avance en grande quantité, incubation 8 à 24 h. Bacillus cereus : riz réchauffé.",
    SPF, saisie=appariement(("Salmonella", "Œufs crus, fièvre"), ("Staphylococcus aureus", "Toxine préformée, 1 à 6 h"), ("Clostridium perfringens", "Plats préparés en grande quantité"), ("Bacillus cereus", "Riz réchauffé"))))
C(Carte("eaux-x2-ali1", "179-06", "sante-publique", "Risques alimentaires", "multiple", 2,
    "Risques alimentaires et populations à risque ?",
    ["Pas de miel avant 1 an", "Viande hachée bien cuite chez l’enfant", "Fromages au lait cru évités pendant la grossesse"],
    ["Aliment", "Prévention"],
    "Populations",
    "Populations à risque : femmes enceintes (listériose, toxoplasmose), jeunes enfants (botulisme infantile : pas de miel avant 1 an ; SHU : viande hachée bien cuite, pas de lait cru), sujets âgés et immunodéprimés.",
    SPF, saisie=multiple("+Pas de miel avant 1 an", "+Viande hachée bien cuite chez l’enfant", "+Fromages au lait cru évités pendant la grossesse", "Poisson cru recommandé pendant la grossesse", "Miel possible dès 6 mois")))
C(Carte("eaux-x2-eau1", "179-03", "sante-publique", "Risques liés à l’eau", "multiple", 2,
    "Risques liés à la consommation d’eau ?",
    ["Virus de l’hépatite A", "Nitrates", "Plomb"],
    ["Eau", "Santé publique"],
    "Hydrique",
    "Risques infectieux : bactéries entériques (E. coli, salmonelles, choléra en zone d’endémie), virus entériques (hépatite A et E, norovirus), parasites (Giardia, Cryptosporidium). Risques chimiques : nitrates, plomb, arsenic, fluor en excès, pesticides, sous-produits de chloration.",
    SPF, saisie=multiple("+Virus de l’hépatite A", "+Nitrates", "+Plomb", "Paludisme", "Radon")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("eaux-d3-pop1", "179-06", "sante-publique", "Alimentation : populations à risque", "match", 2,
    "Population à risque et aliment à éviter : appariez.",
    ["Appariement"],
    ["Aliments", "Prévention"],
    "Prévention",
    "Principaux risques liés à l’alimentation : infectieux (toxi-infections alimentaires, listériose, botulisme, toxoplasmose), chimiques (métaux lourds, pesticides, mycotoxines), allergiques ; populations à risque : femme enceinte (fromages au lait cru et charcuteries pour la listériose, viande peu cuite pour la toxoplasmose), nourrisson (pas de miel avant 1 an : botulisme), immunodéprimé.",
    PILLY, saisie=appariement(("Nourrisson de moins d’1 an", "Miel"), ("Femme enceinte non immunisée", "Viande peu cuite"), ("Femme enceinte", "Fromage au lait cru"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("eaux-e3-prev1", "179-11", "sante-publique", "TIAC : prévention à domicile", "multiple", 1,
    "Prévention des TIAC à domicile ?",
    ["Cuisson à cœur de la viande hachée", "Réfrigérateur à 4 °C ou moins", "Séparation cru et cuit"],
    ["Cuisine", "Hygiène"],
    "Prévention",
    "Prévention des TIAC : hygiène des mains, séparation des aliments crus et cuits, cuisson suffisante (viande hachée à cœur, volaille), respect de la chaîne du froid (réfrigérateur ≤ 4 °C), consommation rapide des restes, éviction des cuisiniers malades ; en collectivité : méthode HACCP, plats témoins.",
    SPF, saisie=multiple("+Cuisson à cœur de la viande hachée", "+Réfrigérateur à 4 °C ou moins", "+Séparation cru et cuit", "Décongélation à température ambiante", "Restes gardés trois jours sur la table")))
C(Carte("eaux-e3-inv1", "179-10", "sante-publique", "TIAC : enquête", "unique", 2,
    "Investigation de TIAC : type d’enquête épidémiologique ?",
    ["Cohorte rétrospective en population fermée"],
    ["Épidémie", "Aliment"],
    "Enquête",
    "Investigation d’une TIAC : déclaration obligatoire à l’ARS ; confirmation de l’épidémie, définition des cas, recensement, courbe épidémique, enquête analytique (cohorte rétrospective si population fermée, cas-témoins sinon) pour identifier l’aliment, enquête vétérinaire (DDPP) et microbiologique (plats témoins), mesures correctrices.",
    PILLY, saisie=unique("+Cohorte rétrospective en population fermée", "Essai randomisé", "Étude écologique", "Série de cas descriptive sans groupe de comparaison")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("eaux-k3-tiac1", "179-10", "sante-publique", "TIAC : investigation", "order", 2,
    "Investigation d’une TIAC : remettre les étapes dans l’ordre",
    ["Ordre"],
    ["Repas", "Enquête"],
    "Étapes",
    "Investigation : déclaration obligatoire à l’ARS (l’ARS reçoit le signalement), confirmer l’épisode, décrire l’épisode en temps, lieu et personnes (courbe épidémique), formuler des hypothèses puis les tester par une enquête épidémiologique analytique (taux d’attaque par aliment), prélèvements (plats témoins, malades), enquête sur l’hygiène de la chaîne alimentaire, mesures correctives ; Santé publique France appuie l’investigation épidémiologique.",
    SPF, saisie=ordre("Signalement à l’ARS", "Description en temps, lieu, personnes", "Enquête analytique par aliment", "Mesures correctives")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-179-01", "179-03", "complications", "Risques liés à l’eau", "unique", 7,
    "Biberons et eau de puits trop nitratée : quelle maladie du nourrisson ?",
    ["Méthémoglobinémie"],
    ["Bébé bleu", "Limite 50 mg/L"],
    "Complication",
    "Bleu de méthylène.",
    ("CMIT · ECN Pilly, item 179 Risques sanitaires liés à l’eau et à l’alimentation", "https://www.infectiologie.com"), saisie=unique("+Méthémoglobinémie", "Saturnisme", "Fluorose", "Thalassémie")))
C(Carte("v70-179-02", "179-05", "sante-publique", "Risques liés à l’eau", "unique", 7,
    "Eau du robinet : quel indicateur signe une contamination fécale ?",
    ["Escherichia coli"],
    ["Entérocoques aussi", "0 pour 100 mL"],
    "Santé publique",
    "ARS.",
    ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr"), saisie=unique("+Escherichia coli", "Légionelle", "Pseudomonas", "Calcium")))
C(Carte("v70-179-03", "179-06", "complications", "Risques alimentaires", "unique", 7,
    "Quel cancer est associé à la viande transformée ?",
    ["Colorectal"],
    ["Charcuterie", "CIRC groupe 1"],
    "Complication",
    "Moins de 150 g par semaine.",
    ("CMIT · ECN Pilly, item 179 Risques sanitaires liés à l’eau et à l’alimentation", "https://www.infectiologie.com"), saisie=unique("+Colorectal", "Osseux", "Cutané", "Thyroïdien")))
C(Carte("v70-179-04", "179-07", "germes", "TIAC", "unique", 7,
    "Collectivité, hiver, vomissements en jet en 24 à 48 heures : quel agent ?",
    ["Norovirus"],
    ["Très contagieux", "Huîtres"],
    "Microbiologie",
    "Guérison en 2-3 jours.",
    ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr"), saisie=unique("+Norovirus", "Botulisme", "Salmonella", "Staphylocoque doré")))
C(Carte("v70-179-05", "179-09", "sante-publique", "TIAC", "unique", 7,
    "TIAC : qui doit la déclarer ?",
    ["Tout médecin ou responsable d’établissement"],
    ["ARS sans délai", "DDPP"],
    "Acteur",
    "Même sans germe identifié.",
    ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr"), saisie=unique("+Tout médecin ou responsable d’établissement", "Le laboratoire d’analyses", "Le malade lui-même", "Le maire de la commune")))
C(Carte("v70-179-06", "179-11", "sante-publique", "TIAC", "unique", 7,
    "Restauration collective : combien de temps garder les plats témoins ?",
    ["5 jours"],
    ["Froid positif", "Échantillons de 80 à 100 g"],
    "Durée",
    "À disposition des services officiels.",
    ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr"), saisie=unique("+5 jours", "12 heures", "1 mois", "6 mois")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-179-07", "179-04", "sante-publique", "Qualité de l’eau", "unique", 7,
    "Eau potable : quelle limite de nitrates ?",
    ["50 mg/L"],
    ["Méthémoglobinémie du nourrisson", "Engrais"],
    "Seuil",
    "Biberon : eau faiblement minéralisée.",
    ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr"), saisie=unique("+50 mg/L", "5 mg/L", "500 mg/L", "1 g/L")))
C(Carte("v71-179-01", "179-09", "sante-publique", "Deux cas suffisent", "unique", 2,
    "Deux convives malades après un même plat : à qui incombe la déclaration ?",
    ["Tout médecin ou responsable d’établissement"],
    ["ARS ou DDPP", "Sans attendre la bactérie"],
    "Déclarant",
    "On garde les repas témoins pour l’analyse.",
    ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr"), saisie=unique("+Tout médecin ou responsable d’établissement", "Le plus jeune des malades", "Le cuisinier seul", "Le pharmacien d’officine")))
C(Carte("v71-179-02", "179-06", "etiologies", "La charcuterie en cause", "unique", 1,
    "Jambon, saucisson, bacon classés cancérogènes par le CIRC : pour quel organe ?",
    ["Colorectal"],
    ["Nitrites", "Plus de 150 g par semaine"],
    "Cancer",
    "On conseille moins de 150 g par semaine.",
    ("CMIT · ECN Pilly, item 179 Risques sanitaires liés à l’eau et à l’alimentation", "https://www.infectiologie.com"), saisie=unique("+Colorectal", "Pulmonaire", "Cérébral", "Thyroïdien")))
C(Carte("v71-179-03", "179-05", "seuils", "Un ballon trop tiède", "unique", 2,
    "Prolifération entre 25 et 45 °C : quelle consigne pour le réseau ?",
    ["Au-dessus de 50 à 55 °C"],
    ["Prolifération entre 25 et 45 °C", "Risque de brûlure au robinet"],
    "Température",
    "Elles prolifèrent entre 25 et 45 °C.",
    ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr"), saisie=unique("+Au-dessus de 50 à 55 °C", "Autour de 25 °C", "En dessous de 40 °C", "Autour de 42 °C")))
C(Carte("v71-179-04", "179-05", "biologie", "Une bactérie sentinelle", "unique", 1,
    "Puits de campagne analysé : quelle bactérie prouve un mélange avec des matières fécales ?",
    ["Escherichia coli"],
    ["Zéro pour 100 mL exigé", "Entérocoques également"],
    "Indicateur",
    "La norme est de zéro pour 100 mL.",
    ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr"), saisie=unique("+Escherichia coli", "Staphylococcus epidermidis", "Legionella pneumophila", "Pseudomonas")))
C(Carte("v71-179-05", "179-10", "methodologie", "Qui a mangé quoi", "unique", 2,
    "Mariage, quarante malades sur cent convives connus : quel type d’enquête mener ?",
    ["Cohorte rétrospective en population fermée"],
    ["Taux d’attaque par aliment", "Liste complète des convives"],
    "Enquête",
    "On compare les taux d’attaque par aliment.",
    ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr"), saisie=unique("+Cohorte rétrospective en population fermée", "Essai randomisé", "Série de cas sans comparaison", "Étude écologique")))
C(Carte("v71-179-06", "179-03", "complications", "Un bébé bleu-gris", "unique", 2,
    "Biberon préparé avec l’eau d’un puits agricole, cyanose sans détresse : quelle maladie ?",
    ["Méthémoglobinémie"],
    ["Nitrates réduits en nitrites", "Sang couleur chocolat"],
    "Maladie",
    "Les nitrates sont réduits en nitrites.",
    ("CMIT · ECN Pilly, item 179 Risques sanitaires liés à l’eau et à l’alimentation", "https://www.infectiologie.com"), saisie=unique("+Méthémoglobinémie", "Bronchiolite", "Cardiopathie cyanogène", "Mucoviscidose")))
C(Carte("v71-179-07", "179-11", "seuils", "Un échantillon au froid", "unique", 7,
    "Repas témoin d’une cantine : combien de temps le conserver au froid ?",
    ["5 jours"],
    ["Entre 0 et 3 °C", "80 à 100 g"],
    "Durée",
    "Il sert à l’enquête en cas de toxi-infection.",
    ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr"), saisie=unique("+5 jours", "12 heures", "24 heures", "30 jours")))
C(Carte("v71-179-08", "179-07", "germes", "Une épidémie d’hiver", "unique", 7,
    "Épidémie digestive hivernale en maison de retraite : quel virus ?",
    ["Norovirus"],
    ["Incubation d’un jour", "Très contagieux"],
    "Virus",
    "L’eau et le savon valent mieux que le gel hydroalcoolique.",
    ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr"), saisie=unique("+Norovirus", "Hantavirus", "Parvovirus B19", "Virus West Nile")))
C(Carte("v71-179-09", "179-08", "germes", "Une mayonnaise maison", "unique", 4,
    "Œufs crus et repas collectif : quelle bactérie redouter ?",
    ["Salmonella"],
    ["Fièvre", "Douze à trente-six heures"],
    "Bactérie",
    "La déclaration à l’ARS est obligatoire dès deux cas groupés.",
    ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr"), saisie=unique("+Salmonella", "Clostridium botulinum", "Vibrio vulnificus", "Legionella")))
