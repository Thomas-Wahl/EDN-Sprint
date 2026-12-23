"""Item 176 · Diarrhées infectieuses de l’adulte et de l’enfant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

PILLY = ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com")
IDSA = ("IDSA 2017 · Infectious diarrhea", "https://doi.org/10.1093/cid/cix669")
ESPGHAN = ("ESPGHAN/ESPID 2014 · Gastro-entérite aiguë de l’enfant", "https://doi.org/10.1097/MPG.0000000000000375")
SPF = ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr")
ESCMID = ("ESCMID 2021 · Infection à Clostridioides difficile", "https://doi.org/10.1016/j.cmi.2021.09.038")

LOT = Lot(items=[176], theme={176: "infectio"}, icone={176: "microbe"}, etiquette={176: "Diarrhée infectieuse"})
C = LOT.cartes.append

C(Carte("dia-def", "176-01", "seuils", "Définition de la diarrhée", "range", 1,
    "Nombre minimal de selles molles ou liquides par jour définissant une diarrhée ?",
    ["3"],
    ["Définition OMS", "Aiguë si moins de 14 jours"],
    "Trois selles",
    "Diarrhée : au moins 3 selles molles ou liquides par 24 h (OMS). Aiguë : moins de 14 jours ; persistante : 14 à 30 jours ; chronique : plus d’un mois.",
    PILLY, saisie=curseur("Selles par jour", 3, 1, 8, 1, "selles"), precisions=[P("Durée maximale d’une diarrhée aiguë ?", ["14 jours", "2 semaines"])]))
C(Carte("dia-meca", "176-02", "mecanismes", "Mécanismes des diarrhées infectieuses", "sort", 2,
    "Range chaque agent : mécanisme toxinique ou invasif ?",
    ["Toxinique : choléra ; invasif : Shigella"],
    ["Cholériforme ou dysentérique", "Transmission féco-orale"],
    "Mécanisme",
    "Mécanisme toxinique (sécrétoire, cholériforme) : Vibrio cholerae, E. coli entérotoxinogène, toxines préformées de S. aureus et B. cereus, virus. Mécanisme invasif (dysentérique) : Shigella, Salmonella, Campylobacter, E. coli entérohémorragique, amibe, C. difficile. Transmission féco-orale, alimentaire, hydrique ou interhumaine.",
    PILLY, saisie=tri("Toxinique", "Invasif", a=["Vibrio cholerae", "E. coli entérotoxinogène", "Staphylococcus aureus (toxine)"],
                      b=["Shigella", "Campylobacter jejuni", "Entamoeba histolytica"])))
C(Carte("dia-urg", "176-03", "signes", "Diarrhée grave", "multi", 1,
    "Signes de gravité d’une diarrhée aiguë ?",
    ["Déshydratation, sepsis, terrain fragile, syndrome dysentérique sévère"],
    ["Nourrisson et sujet âgé", "Hospitalisation"],
    "Déshydratation",
    "Gravité : déshydratation (perte de poids, hypotension, oligurie, troubles de conscience), sepsis ou choc, syndrome dysentérique sévère, terrain fragile (nourrisson, sujet âgé, immunodépression, comorbidité), signes de SHU.",
    PILLY, saisie=multiple("+Perte de poids de 10 %", "+Hypotension", "+Oligurie", "+Immunodépression", "Selles molles depuis 2 jours sans fièvre", "Une seule selle liquide")))
C(Carte("dia-shu", "176-03", "complications", "Syndrome hémolytique et urémique", "multi", 3,
    "Triade du syndrome hémolytique et urémique post-diarrhéique ?",
    ["Anémie hémolytique, thrombopénie, insuffisance rénale"],
    ["E. coli producteur de shigatoxine", "Enfant de moins de 3 ans"],
    "Shigatoxine",
    "Le SHU complique une diarrhée souvent sanglante à E. coli producteur de shigatoxine (STEC, O157:H7) : anémie hémolytique mécanique (schizocytes), thrombopénie, insuffisance rénale aiguë. Antibiotiques et antidiarrhéiques déconseillés.",
    PILLY, saisie=multiple("+Anémie hémolytique avec schizocytes", "+Thrombopénie", "+Insuffisance rénale aiguë", "Hyperleucocytose à éosinophiles", "Hépatite cytolytique")))
C(Carte("dia-orient", "176-04", "etiologies", "Orientation étiologique", "match", 2,
    "Associe chaque contexte à l’agent le plus probable",
    ["Antibiotique récent : C. difficile"],
    ["Interrogatoire", "Incubation, aliments, voyage"],
    "Contexte",
    "Antibiothérapie ou hospitalisation récente : Clostridioides difficile. Incubation de 2 à 4 h après un repas : toxine de S. aureus. Volaille peu cuite : Campylobacter. Œufs, mayonnaise : Salmonella. Retour des tropiques : E. coli entérotoxinogène (turista), amibe.",
    PILLY, saisie=appariement(("Amoxicilline-acide clavulanique récente", "Clostridioides difficile"), ("Vomissements 3 h après un repas", "Toxine de S. aureus"),
                              ("Volaille peu cuite", "Campylobacter"), ("Mayonnaise maison", "Salmonella"))))
C(Carte("dia-synd", "176-05", "signes", "Syndromes diarrhéiques", "match", 1,
    "Associe chaque syndrome à sa présentation",
    ["Dysentérique : selles glairo-sanglantes"],
    ["Orientation physiopathologique", "Fièvre et douleurs"],
    "Trois syndromes",
    "Cholériforme : selles aqueuses très abondantes, sans fièvre, risque de déshydratation. Dysentérique : selles glairo-sanglantes, épreintes, ténesme, fièvre. Gastro-entéritique : diarrhée, vomissements, fièvre modérée, souvent virale.",
    PILLY, saisie=appariement(("Selles aqueuses profuses sans fièvre", "Cholériforme"), ("Glaires, sang, ténesme", "Dysentérique"), ("Vomissements et selles liquides fébriles", "Gastro-entéritique"))))
C(Carte("dia-viral", "176-05", "germes", "Gastro-entérites virales", "match", 2,
    "Associe chaque virus à son contexte typique",
    ["Norovirus : épidémies en collectivité"],
    ["Première cause de diarrhée aiguë", "Évolution spontanée"],
    "Virus",
    "Norovirus : épidémies hivernales en collectivité (EHPAD, bateaux), tous âges. Rotavirus : nourrissons, cause principale de déshydratation, vaccin oral. Adénovirus entériques : jeune enfant.",
    ESPGHAN, saisie=appariement(("Épidémie en EHPAD", "Norovirus"), ("Nourrisson déshydraté en hiver", "Rotavirus"), ("Jeune enfant, diarrhée prolongée", "Adénovirus entérique"))))
C(Carte("dia-parasit", "176-06", "germes", "Diarrhées parasitaires", "match", 3,
    "Associe chaque parasite à son contexte",
    ["Giardia : diarrhée prolongée, crèche"],
    ["Examen parasitologique des selles", "Voyage ou immunodépression"],
    "Parasites",
    "Giardia intestinalis : diarrhée prolongée, malabsorption, enfant en collectivité. Entamoeba histolytica : dysenterie au retour de zone tropicale, abcès hépatique. Cryptosporidium : diarrhée sévère de l’immunodéprimé. Cyclospora : voyageur.",
    PILLY, saisie=appariement(("Diarrhée prolongée en crèche", "Giardia intestinalis"), ("Dysenterie au retour du Mexique", "Entamoeba histolytica"),
                              ("Patient VIH à CD4 bas", "Cryptosporidium"))))
C(Carte("dia-copro", "176-07", "biologie", "Indications de la coproculture", "multi", 2,
    "Indications d’une coproculture ou d’une PCR multiplex des selles ?",
    ["Syndrome dysentérique, fièvre, immunodépression, TIAC"],
    ["Pas pour une diarrhée bénigne", "Hémocultures si fièvre"],
    "Examens étiologiques",
    "Coproculture ou PCR multiplex : syndrome dysentérique, fièvre élevée, signes de gravité, immunodépression, TIAC, persistance au-delà de 3 jours, retour de voyage. Recherche de toxines de C. difficile si antibiotiques récents ou hospitalisation. Hémocultures si fièvre.",
    IDSA, saisie=multiple("+Selles sanglantes fébriles", "+Immunodépression", "+TIAC", "+Diarrhée qui persiste au-delà de 3 jours", "Diarrhée aqueuse de 24 h sans fièvre", "Diarrhée du voyageur banale de 24 heures")))
C(Carte("dia-cdiff", "176-07", "germes", "Clostridioides difficile", "multi", 2,
    "Infection à Clostridioides difficile : éléments justes ?",
    ["Antibiotiques récents, toxines, vancomycine ou fidaxomicine orale"],
    ["Colite pseudomembraneuse", "Spores résistantes aux SHA"],
    "Post-antibiotique",
    "C. difficile : diarrhée après antibiothérapie ou hospitalisation. Diagnostic : toxines ou gène de toxine dans les selles. Traitement : fidaxomicine ou vancomycine orale, arrêt de l’antibiotique inducteur. Hygiène des mains : lavage à l’eau et au savon (élimine les spores) puis friction hydro-alcoolique ; isolement contact.",
    ESCMID, saisie=multiple("+Recherche de toxines dans les selles", "+Vancomycine par voie orale", "+Lavage des mains à l’eau et au savon", "Friction hydro-alcoolique suffisante", "Métronidazole IV en première intention")))
C(Carte("dia-eps", "176-08", "biologie", "Examen parasitologique des selles", "multi", 3,
    "Indications de l’examen parasitologique des selles ?",
    ["Retour de voyage, diarrhée persistante, immunodépression"],
    ["Trois examens à quelques jours d’intervalle", "Pas en première intention"],
    "Parasitologie",
    "Examen parasitologique des selles : diarrhée persistante (> 7 jours), retour de zone tropicale, immunodépression, éosinophilie, cas groupés de giardiose. Répéter à 3 reprises.",
    PILLY, saisie=multiple("+Diarrhée persistante", "+Retour de zone tropicale", "+Immunodépression", "Diarrhée aiguë virale en hiver", "Toxi-infection staphylococcique")))
C(Carte("dia-retentiss", "176-09", "biologie", "Bilan de retentissement", "multi", 2,
    "Examens évaluant le retentissement d’une diarrhée grave ?",
    ["Ionogramme sanguin, créatinine, NFS"],
    ["Déshydratation", "Insuffisance rénale fonctionnelle"],
    "Retentissement",
    "Retentissement : ionogramme (hypokaliémie, natrémie), créatinine et urée (insuffisance rénale fonctionnelle), bicarbonates (acidose), NFS, lactates si sepsis.",
    PILLY, saisie=multiple("+Ionogramme sanguin", "+Créatininémie", "+NFS", "+Bicarbonates", "Scanner abdominal", "Coloscopie")))
C(Carte("dia-endo", "176-10", "imagerie", "Endoscopie dans les diarrhées infectieuses", "multi", 4,
    "Indications d’une rectosigmoïdoscopie dans une diarrhée infectieuse ?",
    ["Dysenterie persistante, immunodépression, doute diagnostique"],
    ["Histologie", "Lésions muqueuses à prouver"],
    "Biopsies",
    "Endoscopie : syndrome dysentérique persistant malgré le traitement, immunodépression (CMV), suspicion de colite pseudomembraneuse sans toxine, doute avec une MICI ou une colite ischémique.",
    IDSA, saisie=multiple("+Dysenterie persistante malgré traitement", "+Patient greffé", "+Suspicion de MICI", "Gastro-entérite virale de l’enfant", "Turista simple")))
C(Carte("dia-sro", "176-11", "prises-en-charge", "Réhydratation", "single", 1,
    "Traitement de première intention d’une gastro-entérite du nourrisson ?",
    ["Solution de réhydratation orale"],
    ["Petites quantités fréquentes", "Perfusion si échec"],
    "SRO",
    "La solution de réhydratation orale (SRO), en petites quantités répétées, est le traitement de base ; poursuite de l’alimentation. Réhydratation IV (ou entérale par sonde) si déshydratation sévère, choc, troubles de conscience, vomissements incoercibles ou échec.",
    ESPGHAN, saisie=unique("+Soluté de réhydratation", "Eau du robinet en grande quantité", "Soda dégazéifié dilué", "Lopéramide"),
    precisions=[P("Voie si déshydratation sévère avec choc ?", ["Intraveineuse", "IV", "Perfusion"])]))
C(Carte("dia-sympt", "176-12", "medicaments", "Traitements symptomatiques", "truefalse", 2,
    "Vrai ou faux sur les traitements symptomatiques de la diarrhée",
    ["Lopéramide contre-indiqué si dysenterie"],
    ["Racécadotril", "Ralentisseurs du transit"],
    "Lopéramide",
    "Le racécadotril (antisécrétoire) est utilisable. Le lopéramide (ralentisseur) est contre-indiqué en cas de fièvre, syndrome dysentérique, suspicion de C. difficile et chez l’enfant de moins de 2 ans.",
    PILLY, saisie=vrai_faux("V Le lopéramide est contre-indiqué en cas de selles sanglantes | Le lopéramide est recommandé en cas de selles sanglantes", "V Le racécadotril est un antisécrétoire | Le racécadotril est un ralentisseur du transit opioïde",
                            "F Le lopéramide est recommandé chez le nourrisson | Le lopéramide est contre-indiqué chez le nourrisson", "V L’alimentation est poursuivie | L’alimentation est suspendue 48 h")))
C(Carte("dia-atb", "176-13", "medicaments", "Antibiothérapie des diarrhées", "multi", 3,
    "Indications d’une antibiothérapie dans une diarrhée aiguë ?",
    ["Syndrome dysentérique sévère, terrain fragile, typhoïde"],
    ["Réservé à certaines situations", "Azithromycine ou fluoroquinolone"],
    "Non systématique",
    "Antibiothérapie si syndrome dysentérique fébrile, sepsis, terrain à risque (immunodépression, prothèse vasculaire, drépanocytose), forme sévère ou persistante, fièvre typhoïde, choléra. Probabiliste : azithromycine ou fluoroquinolone ; C3G IV si grave. Éviter en cas de STEC.",
    PILLY, saisie=multiple("+Syndrome dysentérique fébrile", "+Immunodépression", "+Fièvre typhoïde", "Gastro-entérite virale", "Diarrhée à E. coli producteur de shigatoxine")))
C(Carte("dia-prev", "176-14", "prises-en-charge", "Prévention des diarrhées infectieuses", "multi", 1,
    "Mesures de prévention des diarrhées infectieuses ?",
    ["Hygiène des mains, eau potable, cuisson, vaccin rotavirus"],
    ["Transmission féco-orale", "Isolement contact à l’hôpital"],
    "Hygiène",
    "Prévention : lavage des mains, eau potable, cuisson suffisante (viande hachée à cœur, volaille), chaîne du froid, éviction des collectivités en phase aiguë, isolement contact à l’hôpital, vaccination rotavirus des nourrissons, vaccins typhoïde et choléra du voyageur selon le cas.",
    SPF, saisie=multiple("+Lavage des mains", "+Cuisson à cœur des steaks hachés pour l’enfant", "+Vaccination rotavirus du nourrisson", "Antibioprophylaxie du voyageur", "Antibiotique préventif")))
C(Carte("dia-tiac", "176-15", "sante-publique", "Toxi-infection alimentaire collective", "truefalse", 1,
    "Vrai ou faux sur la toxi-infection alimentaire collective",
    ["Au moins 2 cas, même source alimentaire"],
    ["Déclaration obligatoire", "ARS"],
    "Deux cas",
    "TIAC : au moins 2 cas groupés d’une symptomatologie similaire, en général digestive, rapportée à une même origine alimentaire. Déclaration obligatoire à l’ARS ; enquête épidémiologique et conservation des aliments.",
    SPF, saisie=vrai_faux("V Deux cas suffisent | Dix cas sont nécessaires", "V La déclaration à l’ARS est obligatoire | La déclaration à l’ARS est facultative", "F Une confirmation microbiologique est requise avant déclaration | La déclaration n’attend pas la confirmation microbiologique",
                          "V Les restes alimentaires sont conservés pour analyse | Les restes alimentaires sont jetés")))
C(Carte("dia-urg-enf", "176-16", "signes", "Déshydratation du nourrisson", "match", 2,
    "Associe la perte de poids au degré de déshydratation de l’enfant",
    ["Plus de 10 % : sévère"],
    ["Pesée", "Temps de recoloration cutanée"],
    "Perte de poids",
    "Déshydratation de l’enfant : légère < 5 %, modérée 5 à 10 %, sévère > 10 % (pli cutané, yeux creux, temps de recoloration allongé, troubles de conscience, choc).",
    ESPGHAN, saisie=appariement(("Moins de 5 %", "Légère"), ("5 à 10 %", "Modérée"), ("Plus de 10 %", "Sévère"))))
C(Carte("dia-iv", "176-17", "prises-en-charge", "Réhydratation intraveineuse", "order", 3,
    "Ordonne la prise en charge d’une diarrhée avec choc hypovolémique",
    ["Remplissage, ionogramme, correction, étiologie"],
    ["Cristalloïdes", "Kaliémie"],
    "Choc",
    "Choc : remplissage par cristalloïdes (sérum salé isotonique, 20 mL/kg chez l’enfant), bilan biologique, puis réhydratation d’entretien avec correction de la kaliémie, et prélèvements étiologiques avant antibiotique si indiqué.",
    PILLY, saisie=ordre("Remplissage par cristalloïdes", "Ionogramme et créatinine", "Correction de la kaliémie", "Prélèvements avant antibiotique")))

LOT.combos += [
    ("Orientation", ["dia-synd", "dia-meca", "dia-orient", "dia-copro"]),
    ("Traitement", ["dia-sro", "dia-sympt", "dia-atb", "dia-cdiff"]),
]

# --- variantes 2026-12 ---
C(Carte("dia-v-urg-signes", "176-16", "signes", "Diarrhée aiguë : urgence", "multi", 5,
    "Signes imposant une prise en charge urgente d’une diarrhée aiguë ?",
    ["Déshydratation sévère, choc, sepsis, terrain fragile"],
    ["Perte de poids", "Fièvre", "Nourrisson"],
    "Gravité",
    "Situations urgentes : déshydratation sévère (perte de poids > 10 % chez l’enfant, troubles hémodynamiques, troubles de conscience), sepsis, syndrome dysentérique sévère, terrain fragile (nourrisson, sujet âgé, immunodéprimé), vomissements empêchant la réhydratation orale, retour de zone tropicale avec fièvre (paludisme).",
    ESPGHAN, saisie=multiple("+Temps de recoloration allongé", "+Somnolence", "+Vomissements incoercibles", "Selles molles sans fièvre", "Bon état général")))
C(Carte("dia-v-sro", "176-17", "medicaments", "Prescription de la réhydratation", "truefalse", 5,
    "Réhydratation dans une diarrhée aiguë : vrai ou faux ?",
    ["SRO en petites quantités fréquentes"],
    ["Soluté", "Cuillère", "Voie veineuse"],
    "Volume",
    "Réhydratation orale par solution de réhydratation orale (SRO) à volonté, en petites quantités fréquentes (cuillère, biberon) ; l’eau pure, les sodas et jus de fruits ne conviennent pas. Voie IV (soluté isotonique, remplissage si choc) en cas de déshydratation sévère, d’échec ou d’impossibilité de la voie orale. Reprise précoce de l’alimentation.",
    ESPGHAN, saisie=vrai_faux("V L’alimentation est reprise précocement | Le jeûne est prolongé",
                              "V La voie IV est utilisée si la voie orale échoue | La voie IV est utilisée d’emblée",
                              "F Les sodas sont une bonne réhydratation | Les sodas ne conviennent pas pour réhydrater")))
C(Carte("dia-v-sro-princ", "176-11", "mecanismes", "Principe de la SRO", "single", 6,
    "Diarrhée aiguë : pourquoi la SRO contient-elle glucose et sodium ?",
    ["Cotransport sodium-glucose"],
    ["Entérocyte", "Absorption", "Eau"],
    "Transporteur",
    "La SRO repose sur le cotransport sodium-glucose (SGLT1) de l’entérocyte, préservé dans la plupart des diarrhées : le glucose entraîne l’absorption du sodium et donc de l’eau. Une SRO hypo-osmolaire réduit le volume des selles. Le zinc est recommandé chez l’enfant dans les pays à ressources limitées.",
    ESPGHAN, saisie=unique("+Cotransport sodium-glucose", "Apport calorique principal", "Ralentissement du transit", "Effet antibactérien direct")))
C(Carte("dia-v-sympt", "176-12", "medicaments", "Traitements symptomatiques", "match", 5,
    "Associe chaque traitement symptomatique de la diarrhée à son usage.",
    ["Racécadotril : antisécrétoire ; lopéramide : ralentisseur"],
    ["Motricité", "Enképhalinase", "Dysenterie"],
    "Mécanismes",
    "Racécadotril : antisécrétoire, utilisable chez l’enfant. Lopéramide : ralentisseur du transit, contre-indiqué en cas de syndrome dysentérique ou de colite à C. difficile (risque de mégacôlon) et chez le jeune enfant. Diosmectite : adsorbant, intérêt modeste. Pas d’antiémétique systématique (ondansétron possible chez l’enfant à l’hôpital).",
    PILLY, saisie=appariement(("Racécadotril", "Antisécrétoire"), ("Lopéramide", "Ralentisseur du transit"), ("Diosmectite", "Adsorbant"))))
C(Carte("dia-v-atb", "176-13", "medicaments", "Antibiothérapie d’une diarrhée", "truefalse", 6,
    "Antibiothérapie d’une diarrhée aiguë : vrai ou faux ?",
    ["Rarement utile, réservée aux formes sévères"],
    ["Dysenterie", "Terrain", "Azithromycine"],
    "Indications ciblées",
    "La plupart des diarrhées aiguës guérissent spontanément sans antibiotique. Indications : syndrome dysentérique fébrile ou sévère, terrain fragile (immunodépression, prothèse vasculaire, âges extrêmes), fièvre typhoïde, choléra, C. difficile (fidaxomicine ou vancomycine). Probabiliste : azithromycine ou fluoroquinolone. Éviter les antibiotiques si suspicion d’E. coli entérohémorragique (SHU).",
    PILLY, saisie=vrai_faux("V La suspicion d’E. coli entérohémorragique fait éviter les antibiotiques | La suspicion d’E. coli entérohémorragique impose une fluoroquinolone",
                            "V Une prothèse vasculaire justifie un antibiotique | Une prothèse vasculaire est sans incidence",
                            "F Une diarrhée fébrile banale relève d’un antibiotique | Une diarrhée fébrile banale guérit souvent sans antibiotique")))
C(Carte("dia-v-prev", "176-14", "sante-publique", "Prévenir les diarrhées infectieuses", "truefalse", 5,
    "Prévention des diarrhées infectieuses : vrai ou faux ?",
    ["Mains, eau, cuisson, vaccin rotavirus"],
    ["Savon", "Collectivité", "Nourrisson"],
    "Hygiène",
    "Prévention : hygiène des mains (eau et savon, les solutions hydroalcooliques étant inefficaces sur C. difficile et norovirus), eau potable, cuisson des viandes (steak haché bien cuit chez l’enfant), chaîne du froid, éviction de collectivité en phase aiguë, vaccin contre le rotavirus recommandé chez tous les nourrissons depuis 2022. Déclaration des toxi-infections alimentaires collectives.",
    SPF, saisie=vrai_faux("V Le steak haché doit être bien cuit chez l’enfant | Le steak haché saignant est conseillé chez l’enfant",
                          "V Le vaccin rotavirus est recommandé chez le nourrisson | Le vaccin rotavirus est contre-indiqué chez le nourrisson",
                          "F La solution hydroalcoolique suffit contre C. difficile | Le lavage au savon est nécessaire contre C. difficile")))
C(Carte("dia-v-orient", "176-04", "germes", "Orientation selon l’incubation", "single", 6,
    "Plusieurs convives, vomissements 3 heures après un repas, sans fièvre. Agent probable ?",
    ["Staphylococcus aureus"],
    ["Incubation courte", "Préformée", "Pâtisserie"],
    "Délai",
    "Une incubation très courte (1-6 h) avec vomissements au premier plan, sans fièvre, oriente vers une toxine préformée (Staphylococcus aureus, Bacillus cereus). Une incubation de 12-72 h avec fièvre oriente vers une bactérie invasive (Salmonella, Campylobacter, Shigella). Les cas groupés sont une TIAC à déclarer.",
    SPF, saisie=unique("+Staphylococcus aureus", "Shigella", "Rotavirus", "Clostridioides difficile")))
C(Carte("dia-v-retentiss", "176-09", "biologie", "Retentissement biologique", "truefalse", 5,
    "Retentissement d’une diarrhée grave : vrai ou faux ?",
    ["Ionogramme, créatinine, NFS"],
    ["Insuffisance rénale", "Kaliémie", "Hémoconcentration"],
    "Biologie",
    "Examens du retentissement d’une diarrhée grave : ionogramme sanguin (hypokaliémie, natrémie variable), créatinine (insuffisance rénale fonctionnelle), bicarbonates (acidose métabolique par perte digestive), NFS (hémoconcentration, schizocytes si SHU), lactates si sepsis.",
    PILLY, saisie=vrai_faux("V Une acidose métabolique est possible | Une alcalose métabolique est typique",
                            "V Une insuffisance rénale fonctionnelle est possible | La fonction rénale est épargnée",
                            "F L’hyperkaliémie est l’anomalie typique | L’hypokaliémie est l’anomalie typique")))
C(Carte("dia-w-urg-age", "176-16", "signes", "Diarrhée aiguë : urgence", "single", 6,
    "Nourrisson de {1-2} mois, diarrhée, perte de poids de 8 % : orientation ?",
    ["Évaluation hospitalière rapide"],
    ["Âge", "Poids", "Fragilité"],
    "Terrain à risque",
    "Le nourrisson de moins de 3 mois, une perte de poids ≥ 8-10 %, des vomissements incoercibles, des troubles de conscience ou l’échec de la SRO imposent une évaluation hospitalière rapide.",
    ESPGHAN, saisie=unique("+Évaluation hospitalière rapide", "Diète hydrique de 48 heures", "Lopéramide et surveillance", "Consultation de contrôle chez le pédiatre dans une semaine")))
C(Carte("dia-w-iv-indic", "176-17", "prises-en-charge", "Réhydratation intraveineuse", "single", 6,
    "Gastro-entérite de l’enfant : indication de la réhydratation intraveineuse ?",
    ["Déshydratation sévère ou échec de la SRO"],
    ["Perfusion", "Choc", "Vomissements"],
    "Voie veineuse",
    "La réhydratation IV est indiquée en cas de déshydratation sévère (> 10 %), de choc, de troubles de conscience ou d’échec de la réhydratation orale ou entérale (vomissements incoercibles).",
    ESPGHAN, saisie=unique("+Déshydratation sévère ou échec de la SRO", "Diarrhée de plus de 3 selles par jour", "Fièvre à 38 °C isolée", "Refus de boire l’eau plate proposée au biberon")))
C(Carte("dia-w-sro-fractionnee", "176-11", "prises-en-charge", "Réhydratation orale", "truefalse", 5,
    "Réhydratation orale d’un nourrisson : vrai ou faux ?",
    ["Petites quantités fréquentes, à volonté"],
    ["Cuillère", "Fractionner", "Allaitement"],
    "Malgré les vomissements",
    "La SRO est donnée en petites quantités fréquentes, à volonté, même en cas de vomissements. L’allaitement maternel est poursuivi ; l’alimentation est reprise précocement. Les sodas et l’eau seule sont inadaptés.",
    ESPGHAN, saisie=vrai_faux("V L’allaitement est poursuivi | L’allaitement est interrompu",
                              "V Les sodas sont inadaptés | Les sodas remplacent la SRO",
                              "V L’alimentation est reprise précocement | L’alimentation est reprise après 72 heures")))
C(Carte("dia-w-sympt-raceca", "176-12", "medicaments", "Traitement symptomatique de la diarrhée", "single", 6,
    "Diarrhée aiguë fébrile glairo-sanglante : antidiarrhéique contre-indiqué ?",
    ["Lopéramide"],
    ["Ralentisseur", "Transit", "Dysenterie"],
    "Risque de colectasie",
    "Le lopéramide (ralentisseur du transit) est contre-indiqué en cas de syndrome dysentérique, de fièvre ou de colite à C. difficile (risque de colectasie). Le racécadotril, antisécrétoire, reste possible.",
    PILLY, saisie=unique("+Lopéramide", "Racécadotril", "Solution de réhydratation orale", "Paracétamol")))
C(Carte("dia-w-atb-campylo", "176-13", "medicaments", "Antibiothérapie des diarrhées", "single", 6,
    "Diarrhée à Campylobacter sévère : antibiotique de choix ?",
    ["Azithromycine"],
    ["Macrolide", "Résistance", "Fluoroquinolone"],
    "Résistance aux quinolones",
    "Campylobacter est fréquemment résistant aux fluoroquinolones : l’azithromycine est l’antibiotique de choix si un traitement est indiqué (forme sévère, terrain fragile).",
    PILLY, saisie=unique("+Azithromycine", "Amoxicilline", "Ciprofloxacine", "Métronidazole")))
C(Carte("dia-w-prev-rota", "176-14", "prises-en-charge", "Prévention des diarrhées", "single", 6,
    "Vaccin rotavirus : voie d’administration ?",
    ["Orale"],
    ["Nourrisson", "Gouttes", "Calendrier"],
    "Vaccin vivant",
    "Le vaccin contre le rotavirus est oral (vivant atténué), recommandé chez tous les nourrissons dès 6 semaines, avec un schéma à terminer avant 24 ou 32 semaines selon le vaccin (risque d’invagination).",
    PILLY, saisie=unique("+Orale", "Intramusculaire", "Sous-cutanée", "Intradermique")))
C(Carte("dia-w-orient-cdiff", "176-04", "germes", "Orientation étiologique", "single", 6,
    "Diarrhée apparue 5 jours après une antibiothérapie par amoxicilline-acide clavulanique : agent à rechercher ?",
    ["Clostridioides difficile"],
    ["Toxines", "Antibiotique", "Colite"],
    "Diarrhée post-antibiotique",
    "Une diarrhée sous ou après antibiotiques (jusqu’à 8 semaines), ou à l’hôpital, impose la recherche de Clostridioides difficile (GDH et toxines, ou PCR). Traitement : fidaxomicine ou vancomycine orale.",
    ESCMID, saisie=unique("+Clostridioides difficile", "Vibrio cholerae", "Giardia intestinalis", "Norovirus de transmission interhumaine")))
C(Carte("dia-w-retent-iono", "176-09", "biologie", "Retentissement d’une diarrhée", "single", 6,
    "Diarrhée profuse chez un sujet âgé : trouble ionique fréquent ?",
    ["Hypokaliémie"],
    ["Potassium", "Pertes digestives", "ECG"],
    "Pertes basses",
    "Les diarrhées abondantes entraînent une hypokaliémie et une acidose métabolique (perte de bicarbonates), une déshydratation extracellulaire et une insuffisance rénale fonctionnelle.",
    PILLY, saisie=unique("+Hypokaliémie", "Hyperkaliémie", "Alcalose métabolique", "Hypercalcémie")))
C(Carte("dia-w-def-aigue", "176-01", "maladies", "Définition de la diarrhée", "truefalse", 5,
    "Définition de la diarrhée : vrai ou faux ?",
    ["Aiguë : moins de 2 semaines"],
    ["Durée", "Selles", "Consistance"],
    "Seuils",
    "Diarrhée : au moins 3 selles molles ou liquides par jour. Aiguë : évolution de moins de 14 jours ; persistante : 14 à 30 jours ; chronique : plus de 4 semaines.",
    PILLY, saisie=vrai_faux("V Une diarrhée aiguë dure moins de 14 jours | Une diarrhée aiguë dure jusqu’à 3 mois",
                            "V La chronicité est retenue après 4 semaines | La chronicité est retenue après 3 jours",
                            "V La consistance compte autant que la fréquence | La fréquence est le critère exclusif")))
C(Carte("dia-w-tiac-decl", "176-15", "sante-publique", "Toxi-infection alimentaire collective", "single", 6,
    "TIAC suspectée dans une cantine : démarche obligatoire du médecin ?",
    ["Déclaration à l’ARS"],
    ["Signalement", "Enquête", "Collectivité"],
    "Démarche réglementaire",
    "La TIAC (au moins 2 cas groupés, symptomatologie similaire, même source alimentaire) est une maladie à déclaration obligatoire : signalement à l’ARS, qui mène l’enquête avec les services vétérinaires.",
    SPF, saisie=unique("+Déclaration à l’ARS", "Signalement au procureur", "Fermeture administrative par le médecin", "Courrier au maire de la commune voisine")))
C(Carte("dia-w-shu", "176-03", "complications", "Diarrhée grave", "single", 6,
    "Enfant, diarrhée sanglante puis pâleur, oligurie et thrombopénie : complication ?",
    ["Syndrome hémolytique et urémique"],
    ["E. coli", "Shiga-toxine", "Rein"],
    "Microangiopathie",
    "Le SHU post-diarrhéique (E. coli producteur de Shiga-toxine, EHEC) associe anémie hémolytique mécanique (schizocytes), thrombopénie et insuffisance rénale aiguë. Les antibiotiques et le lopéramide sont évités.",
    IDSA, saisie=unique("+Syndrome hémolytique et urémique", "Purpura rhumatoïde", "Invagination intestinale aiguë", "Appendicite perforée avec péritonite généralisée")))
C(Carte("dia-w-synd-chol", "176-05", "maladies", "Syndromes diarrhéiques", "single", 6,
    "Diarrhée aqueuse profuse en « eau de riz », sans fièvre, déshydratation rapide : syndrome ?",
    ["Cholériforme"],
    ["Toxine", "Sécrétion", "Hydrique"],
    "Mécanisme toxinique",
    "Le syndrome cholériforme (diarrhée hydrique abondante, sans fièvre, risque de déshydratation) traduit un mécanisme toxinique sécrétoire (choléra, E. coli entérotoxinogène). Le syndrome dysentérique (glaires, sang, fièvre) traduit un mécanisme invasif.",
    PILLY, saisie=unique("+Cholériforme", "Dysentérique", "Gastro-entéritique", "Malabsorptif")))
C(Carte("dia-w-meca", "176-02", "mecanismes", "Mécanismes des diarrhées", "truefalse", 6,
    "Mécanismes des diarrhées infectieuses : vrai ou faux ?",
    ["Shigella : invasif ; choléra : toxinique"],
    ["Muqueuse", "Toxine", "Côlon"],
    "Deux grands mécanismes",
    "Mécanisme toxinique (choléra, ETEC, S. aureus) : diarrhée hydrique sans fièvre. Mécanisme invasif (Shigella, Salmonella, Campylobacter) : fièvre, syndrome dysentérique. Transmission oro-fécale (eau, aliments, mains).",
    PILLY, saisie=vrai_faux("V Shigella est un agent invasif | Shigella est un agent toxinique pur",
                            "V La transmission est oro-fécale | La transmission est respiratoire",
                            "V Le choléra donne une diarrhée hydrique | Le choléra donne des selles sanglantes")))
C(Carte("dia-w-copro-indic", "176-07", "biologie", "Examens à visée étiologique", "single", 6,
    "Diarrhée aiguë de l’adulte : indication d’une coproculture ?",
    ["Syndrome dysentérique ou fièvre"],
    ["Selles", "Culture", "Sang"],
    "Pas chez chaque patient",
    "La coproculture (ou PCR multiplex) est indiquée en cas de syndrome dysentérique, de fièvre, de diarrhée prolongée, d’immunodépression, de TIAC ou de retour de voyage. Elle n’est pas utile dans une gastro-entérite banale.",
    IDSA, saisie=unique("+Syndrome dysentérique ou fièvre", "Gastro-entérite virale de l’enfant", "Diarrhée de moins de 24 heures", "Vomissements isolés")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("dia-y-ur1", "176-03", "germes", "Agent du SHU", "single", 5,
    "Syndrome hémolytique et urémique post-diarrhéique de l’enfant : germe en cause ?",
    ["E. coli entérohémorragique"],
    ["Shiga-toxine", "O157:H7", "Viande hachée"],
    "Agent",
    "Le SHU typique complique une diarrhée souvent sanglante à E. coli producteur de Shiga-toxine (STEC, sérotype O157:H7 notamment), contracté par viande hachée mal cuite ou lait cru.",
    SPF, saisie=unique("+E. coli entérohémorragique", "Campylobacter jejuni", "Rotavirus du nourrisson", "Clostridioides difficile toxinogène")))
C(Carte("dia-y-ur2", "176-03", "prises-en-charge", "Médicaments à éviter", "truefalse", 5,
    "Diarrhée sanglante fébrile de l’enfant : vrai ou faux ?",
    ["Vrai"],
    ["Transit", "Toxine", "Ralentisseur"],
    "Prudence",
    "Devant une diarrhée sanglante ou fébrile (dysentérie), les ralentisseurs du transit comme le lopéramide sont évités : ils favorisent la rétention des germes invasifs et, pour les STEC, la survenue d’un SHU.",
    ESPGHAN, saisie=vrai_faux("V Le lopéramide est évité | Le lopéramide est recommandé",
                              "V Une surveillance de la diurèse est utile | La diurèse est sans intérêt",
                              "V Une NFS avec plaquettes est contrôlée si pâleur | La pâleur est à ignorer")))
C(Carte("dia-y-ur3", "176-03", "signes", "Terrain à risque", "multi", 4,
    "Diarrhée aiguë : terrains imposant une évaluation urgente ?",
    ["Nourrisson", "Sujet âgé dépendant", "Patient immunodéprimé"],
    ["Âge", "Défenses", "Fragilité"],
    "Terrain",
    "Le terrain (nourrisson, sujet âgé, immunodépression, comorbidité lourde) aggrave la tolérance d’une diarrhée et justifie une évaluation rapide, comme les troubles de conscience, la déshydratation sévère ou le sepsis.",
    PILLY, saisie=multiple("+Nourrisson", "+Sujet âgé dépendant", "+Patient immunodéprimé", "Adulte jeune sans antécédent", "Diarrhée de moins de 24 heures sans fièvre")))
C(Carte("dia-y-ur4", "176-03", "signes", "Déshydratation sévère", "single", 4,
    "Diarrhée aiguë : signe de gravité neurologique ?",
    ["Troubles de conscience"],
    ["Cerveau", "Vigilance", "Déshydratation"],
    "Gravité",
    "Les troubles de conscience traduisent une déshydratation sévère, un trouble ionique ou un sepsis et imposent une hospitalisation urgente.",
    PILLY, saisie=unique("+Troubles de conscience", "Céphalées modérées sans signe de focalisation", "Asthénie après trois jours de diarrhée", "Crampes abdominales isolées")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("dia-u-incub", "176-04", "germes", "Incubation et orientation", "single", 5,
    "Diarrhée fébrile 24 à 48 h après un repas : mécanisme probable ?",
    ["Bactérie invasive"],
    ["Délai", "Fièvre", "Muqueuse"],
    "Incubation",
    "Une incubation courte (2 à 4 h) avec vomissements au premier plan oriente vers une toxine préformée (staphylocoque, B. cereus) ; une incubation de 12 à 72 h avec fièvre oriente vers une bactérie invasive (salmonelle, Campylobacter, shigelle). Les cas groupés sont une TIAC à déclarer.",
    PILLY, saisie=unique("+Bactérie invasive", "Toxine préformée staphylococcique", "Intolérance au lactose", "Prise de laxatifs")))
C(Carte("dia-u-urg", "176-16", "prises-en-charge", "Diarrhée et retour de voyage", "single", 5,
    "Diarrhée aiguë au retour d’Afrique avec fièvre : diagnostic à éliminer en urgence ?",
    ["Paludisme"],
    ["Frottis", "Goutte épaisse", "Zone tropicale"],
    "Retour de voyage",
    "Au retour de zone tropicale, une fièvre avec diarrhée impose d’éliminer en urgence un paludisme (frottis et goutte épaisse) ; autres situations urgentes : vomissements empêchant la réhydratation orale, syndrome dysentérique sévère, nourrisson de moins de 3 mois.",
    PILLY, saisie=unique("+Paludisme", "Giardiose chronique", "Syndrome de l’intestin irritable", "Intolérance au gluten")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("dia-f-iv1", "176-17", "seuils", "Diarrhée : remplissage enfant", "single", 6,
    "Enfant déshydraté en choc : volume du bolus de sérum salé isotonique ?",
    ["20 mL/kg"],
    ["Bolus", "Pédiatrie"],
    "Posologie",
    "Déshydratation sévère ou choc : remplissage par sérum salé isotonique (20 mL/kg chez l’enfant, à renouveler), bilan biologique (ionogramme, créatinine), puis réhydratation IV ou SRO ; formes modérées : SRO en petites quantités fréquentes.",
    ESPGHAN, saisie=unique("+20 mL/kg", "5 mL/kg", "50 mL/kg", "100 mL/kg")))
C(Carte("dia-f-syn1", "176-05", "mecanismes", "Syndrome cholériforme : mécanisme", "single", 5,
    "Syndrome cholériforme : mécanisme de la diarrhée ?",
    ["Toxinique sécrétoire"],
    ["Entérotoxine", "Sans invasion"],
    "Physiopathologie",
    "Syndrome cholériforme : diarrhée hydrique abondante, sans fièvre, mécanisme toxinique sécrétoire, cause principale de déshydratation ; dysentérique : invasif (selles glairo-sanglantes, fièvre) ; gastro-entéritique : viral, vomissements et diarrhée.",
    PILLY, saisie=unique("+Toxinique sécrétoire", "Invasif entéro-colique", "Osmotique alimentaire", "Inflammatoire chronique")))
C(Carte("dia-f-atb1", "176-13", "medicaments", "Diarrhée grave : antibiotique IV", "single", 6,
    "Salmonellose avec sepsis grave : antibiothérapie probabiliste ?",
    ["C3G intraveineuse"],
    ["Bactériémie", "Grave"],
    "Probabiliste",
    "La plupart des diarrhées aiguës guérissent sans antibiotique ; si indiqué (dysentérie sévère, terrain fragile, typhoïde) : azithromycine ou fluoroquinolone selon le germe (Campylobacter souvent résistant aux fluoroquinolones), C3G IV si grave.",
    PILLY, saisie=unique("+C3G intraveineuse", "Amoxicilline orale", "Métronidazole oral", "Vancomycine orale")))
C(Carte("dia-f-cd1", "176-07", "methodologie", "C. difficile : hygiène", "single", 6,
    "Infection à Clostridioides difficile : hygiène des mains adaptée ?",
    ["Lavage au savon puis friction"],
    ["Spores", "Hydro-alcoolique"],
    "Hygiène",
    "C. difficile : spores résistantes aux solutions hydro-alcooliques → lavage des mains au savon puis friction hydro-alcoolique, précautions contact ; arrêt de l’antibiotique inducteur, vancomycine ou fidaxomicine orale ; la coproculture n’est pas utile dans une gastro-entérite banale.",
    ESCMID, saisie=unique("+Lavage au savon puis friction", "Friction hydro-alcoolique sans lavage", "Gants stériles", "Antiseptique iodé")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("dia-d-tiac1", "176-15", "maladies", "TIAC : définition", "single", 4,
    "TIAC : nombre minimal de cas ?",
    ["2"],
    ["Groupés", "Repas commun"],
    "Seuil",
    "Toxi-infection alimentaire collective : au moins 2 cas groupés d’une symptomatologie similaire, en général digestive, rapportables à une même origine alimentaire. Déclaration obligatoire : signalement à l’ARS, qui mène l’enquête épidémiologique avec les services vétérinaires.",
    PILLY, saisie=unique("+2", "5", "10", "20")))
C(Carte("dia-d-tiac2", "176-15", "sante-publique", "TIAC : signalement", "single", 5,
    "TIAC : organisme destinataire du signalement ?",
    ["ARS"],
    ["Déclaration", "Enquête"],
    "Destinataire",
    "Signalement à l’ARS, qui conduit l’enquête avec la DDPP (services vétérinaires).",
    PILLY, saisie=unique("+ARS", "Conseil de l’Ordre", "Assurance maladie", "Mairie")))
C(Carte("dia-d-reh1", "176-11", "prises-en-charge", "SRO", "single", 4,
    "Diarrhée aiguë de l’enfant : traitement de base ?",
    ["Soluté de réhydratation orale"],
    ["Hypo-osmolaire", "Déshydratation"],
    "Base",
    "La réhydratation par SRO est le traitement de base ; une SRO hypo-osmolaire réduit le volume des selles. Voie IV ou entérale par sonde si déshydratation sévère ou échec. L’allaitement est poursuivi, l’appétit est préservé dans la plupart des diarrhées. Le zinc est recommandé chez l’enfant dans les pays à ressources limitées.",
    ESPGHAN, saisie=unique("+Soluté de réhydratation orale", "Eau du robinet", "Boissons sucrées gazeuses", "Lait dilué de moitié")))
C(Carte("dia-d-reh2", "176-11", "prises-en-charge", "Réhydratation IV", "single", 5,
    "Diarrhée aiguë : indication de la réhydratation IV ?",
    ["Déshydratation sévère"],
    ["Choc", "Échec oral"],
    "Gravité",
    "Voie IV (ou entérale par sonde) en cas de déshydratation sévère, de choc, de vomissements incoercibles ou d’échec de la voie orale.",
    ESPGHAN, saisie=unique("+Déshydratation sévère", "Fièvre isolée à 38 °C", "Selles liquides depuis 24 heures", "Perte de poids de 2 %")))
C(Carte("dia-d-sym1", "176-12", "prises-en-charge", "Lopéramide", "single", 4,
    "Lopéramide : population chez qui il est contre-indiqué ?",
    ["Enfant de moins de 2 ans"],
    ["Iléus", "Ralentisseur"],
    "Âge",
    "Diarrhée : lopéramide contre-indiqué chez l’enfant de moins de 2 ans et en cas de diarrhée glairosanglante ou fébrile (risque de mégacôlon toxique) ; racécadotril utilisable chez l’enfant ; ondansétron possible chez l’enfant à l’hôpital ; probiotiques d’intérêt modeste.",
    ESPGHAN, saisie=unique("+Enfant de moins de 2 ans", "Adulte de 40 ans", "Adolescent de 15 ans", "Voyageur adulte")))
C(Carte("dia-d-sym2", "176-12", "prises-en-charge", "Antisécrétoire de l’enfant", "single", 5,
    "Diarrhée de l’enfant : antidiarrhéique utilisable ?",
    ["Racécadotril"],
    ["Antisécrétoire", "Enképhalinase"],
    "Molécule",
    "Le racécadotril (inhibiteur de l’enképhalinase) est utilisable chez l’enfant ; le lopéramide ne l’est pas avant 2 ans.",
    ESPGHAN, saisie=unique("+Racécadotril", "Lopéramide", "Codéine", "Diphénoxylate")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("dia-b-prv1", "176-14", "sante-publique", "TIAC", "single", 4,
    "Toxi-infection alimentaire collective : démarche ?",
    ["Déclaration obligatoire"],
    ["ARS", "Au moins 2 cas"],
    "Santé publique",
    "Prévention des diarrhées infectieuses : hygiène des mains, éviction des collectivités en phase aiguë, isolement contact à l’hôpital, cuisson de la viande hachée à cœur, déclaration des TIAC, vaccin rotavirus (schéma à terminer avant 24 ou 32 semaines selon le vaccin).",
    SPF, saisie=unique("+Déclaration obligatoire", "Simple surveillance", "Antibiotiques aux convives", "Fermeture définitive")))
C(Carte("dia-b-prv2", "176-14", "sante-publique", "Vaccin rotavirus", "single", 5,
    "Vaccin rotavirus : âge limite de fin du schéma ?",
    ["24 ou 32 semaines"],
    ["Invagination", "Oral"],
    "Âge",
    "Le vaccin rotavirus (oral, recommandé en France depuis 2022) se commence dès 6 semaines ; schéma à terminer avant 24 ou 32 semaines selon le vaccin (risque d’invagination).",
    PILLY, saisie=unique("+24 ou 32 semaines", "12 mois", "6 ans", "Avant l’âge de 6 semaines")))
C(Carte("dia-b-prv3", "176-14", "prises-en-charge", "SHU et viande hachée", "single", 4,
    "Prévention du SHU de l’enfant ?",
    ["Viande hachée cuite à cœur"],
    ["E. coli", "Lait cru"],
    "Prévention",
    "Prévention des E. coli entérohémorragiques : viande hachée cuite à cœur, éviter le lait cru et les fromages au lait cru chez le jeune enfant.",
    SPF, saisie=unique("+Viande hachée cuite à cœur", "Vaccination", "Antibioprophylaxie", "Eau du robinet bouillie")))
C(Carte("dia-b-ret2", "176-09", "biologie", "Schizocytes", "single", 5,
    "Diarrhée sanglante puis anurie : examen sanguin clé ?",
    ["Recherche de schizocytes"],
    ["Hémolyse", "Thrombopénie"],
    "Examen",
    "SHU : anémie hémolytique mécanique (schizocytes), thrombopénie, insuffisance rénale aiguë, après une diarrhée à E. coli entérohémorragique.",
    ESPGHAN, saisie=unique("+Recherche de schizocytes", "Test de Coombs", "Électrophorèse de l’hémoglobine", "Ferritine")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("dia-n-def3", "176-01", "seuils", "Définition de la diarrhée", "single", 4,
    "Diarrhée : combien de selles liquides par 24 h ?",
    ["Au moins 3"],
    ["Molles", "Durée"],
    "Seuil",
    "Diarrhée : au moins 3 selles molles ou liquides par 24 h ; aiguë < 2 semaines, persistante 2 à 4 semaines, chronique > 4 semaines.",
    PILLY, saisie=unique("+Au moins 3", "Au moins 6", "Au moins 1", "Plus de 10")))
C(Carte("dia-n-def4", "176-01", "seuils", "Diarrhée persistante", "single", 5,
    "Diarrhée persistante : durée ?",
    ["2 à 4 semaines"],
    ["Aiguë", "Chronique"],
    "Durée",
    "Aiguë < 14 jours ; persistante 14 à 30 jours ; chronique > 4 semaines.",
    IDSA, saisie=unique("+2 à 4 semaines", "Moins de 7 jours", "Plus de 3 mois", "Entre 7 et 10 jours")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("dia-m-eps1", "176-08", "biologie", "Examen parasitologique des selles", "multiple", 5,
    "Diarrhée : indications de l’EPS ?",
    ["Diarrhée > 7 jours", "Retour de voyage", "Immunodépression", "Éosinophilie"],
    ["Giardia", "Trois reprises"],
    "Indications",
    "Examen parasitologique des selles : diarrhée persistante (> 7 jours), retour de zone tropicale, immunodépression, éosinophilie, cas groupés de giardiose ; répéter à 3 reprises (émission intermittente).",
    PILLY, saisie=multiple("+Diarrhée > 7 jours", "+Retour de voyage", "+Immunodépression", "+Éosinophilie", "Diarrhée de 24 h", "Gastro-entérite virale")))
C(Carte("dia-m-eps2", "176-08", "biologie", "Répétition de l’EPS", "single", 5,
    "Examen parasitologique des selles : combien de fois ?",
    ["3 fois"],
    ["Intermittent", "Sensibilité"],
    "Nombre",
    "L’excrétion des parasites étant intermittente, l’EPS se répète à 3 reprises sur plusieurs jours.",
    PILLY, saisie=unique("+3 fois", "1 fois", "10 fois", "Chaque jour pendant 1 mois")))
C(Carte("dia-m-end1", "176-10", "imagerie", "Endoscopie et diarrhée aiguë", "multiple", 5,
    "Diarrhée aiguë : indications d’une endoscopie ?",
    ["Colite pseudomembraneuse sans toxine", "Suspicion de colite ischémique", "Immunodéprimé"],
    ["Rectosigmoïdoscopie", "Biopsies"],
    "Indications",
    "Endoscopie (rectosigmoïdoscopie avec biopsies) : suspicion de colite pseudomembraneuse sans toxine retrouvée, suspicion de colite ischémique, immunodéprimé (CMV), diarrhée persistante, doute avec une MICI.",
    ESCMID, saisie=multiple("+Colite pseudomembraneuse sans toxine", "+Suspicion de colite ischémique", "+Immunodéprimé", "Gastro-entérite virale", "Turista de 2 jours")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("dia-r-par1", "176-06", "germes", "Diarrhées parasitaires", "match", 5,
    "Associer parasite et contexte",
    ["Associer"],
    ["Voyage", "Collectivité"],
    "Étiologies",
    "Giardia : malabsorption, enfant en collectivité ; Entamoeba histolytica : dysenterie, abcès hépatique ; Cryptosporidium : diarrhée sévère de l’immunodéprimé ; Cyclospora : voyageur.",
    PILLY, saisie=appariement(("Giardia", "Malabsorption"), ("Entamoeba histolytica", "Abcès hépatique"), ("Cryptosporidium", "Immunodéprimé"), ("Cyclospora", "Voyageur"))))

# --- couverture 2026-12 (vague 22) ---
C(Carte("dia-c-shu1", "176-03", "complications", "SHU après diarrhée", "multiple", 3,
    "Syndrome hémolytique et urémique typique : caractéristiques ?",
    ["E. coli producteur de Shiga-toxine", "Diarrhée sanglante préalable", "Viande hachée mal cuite"],
    ["Enfant", "Rein"],
    "SHU",
    "Le SHU typique complique une diarrhée souvent sanglante à E. coli producteur de Shiga-toxine, contracté par viande hachée mal cuite ou lait cru : anémie hémolytique, thrombopénie, insuffisance rénale aiguë.",
    PILLY, saisie=multiple("+E. coli producteur de Shiga-toxine", "+Diarrhée sanglante préalable", "+Viande hachée mal cuite", "Salmonelle typhique", "Rotavirus")))
C(Carte("dia-c-shu2", "176-03", "medicaments", "Lopéramide et diarrhée invasive", "unique", 3,
    "Diarrhée fébrile glairo-sanglante : médicament à éviter ?",
    ["Lopéramide"],
    ["Transit", "Invasif"],
    "Contre-indication",
    "Les ralentisseurs du transit comme le lopéramide sont évités : ils favorisent la rétention des germes invasifs et le risque de SHU.",
    PILLY, saisie=unique("+Lopéramide", "Soluté de réhydratation orale", "Paracétamol", "Racécadotril")))
C(Carte("dia-c-urg1", "176-16", "signes", "Diarrhée aiguë : signes d’urgence", "multiple", 3,
    "Diarrhée aiguë : situations à prendre en charge en urgence ?",
    ["Nourrisson de moins de 3 mois", "Vomissements empêchant la réhydratation", "Retour de zone tropicale avec fièvre"],
    ["Gravité", "Déshydratation"],
    "Urgence",
    "Nourrisson de moins de 3 mois, déshydratation (yeux creux, troubles de conscience), vomissements empêchant la réhydratation orale, syndrome dysentérique sévère, retour de zone tropicale avec fièvre (paludisme), terrain fragile.",
    ESPGHAN, saisie=multiple("+Nourrisson de moins de 3 mois", "+Vomissements empêchant la réhydratation", "+Retour de zone tropicale avec fièvre", "Selles molles depuis 12 h", "Appétit conservé")))
C(Carte("dia-c-urg2", "176-16", "signes", "Déshydratation du nourrisson", "multiple", 3,
    "Nourrisson diarrhéique : signes de déshydratation sévère ?",
    ["Yeux creux", "Troubles de conscience", "Temps de recoloration allongé"],
    ["Perte de poids", "Gravité"],
    "Évaluation",
    "Yeux creux, pli cutané persistant, troubles de conscience, temps de recoloration allongé, tachycardie, perte de poids > 10 %.",
    ESPGHAN, saisie=multiple("+Yeux creux", "+Troubles de conscience", "+Temps de recoloration allongé", "Fontanelle bombante", "Hypertension artérielle")))
C(Carte("dia-c-ori1", "176-04", "germes", "Incubation et orientation", "match", 3,
    "Délai entre repas et symptômes : appariez.",
    ["Appariement"],
    ["Collectif", "Délai"],
    "Orientation",
    "Incubation de 2 à 4 h après un repas, vomissements au premier plan, sans fièvre : toxine préformée (Staphylococcus aureus, Bacillus cereus). Incubation de 12-72 h avec fièvre : bactérie invasive (salmonelle, Campylobacter). Les cas groupés sont une TIAC à déclarer.",
    SPF, saisie=appariement(("2 à 4 heures", "Toxine préformée"), ("12 à 72 heures avec fièvre", "Bactérie invasive"), ("Cas groupés", "Déclaration de TIAC"))))
C(Carte("dia-c-ori2", "176-04", "germes", "Toxine préformée", "unique", 3,
    "Vomissements 3 h après un repas, sans fièvre : germe probable ?",
    ["Staphylococcus aureus"],
    ["TIAC", "Toxine"],
    "Orientation",
    "Une incubation très courte (2 à 4 h) avec vomissements au premier plan oriente vers une toxine préformée (Staphylococcus aureus, Bacillus cereus).",
    SPF, saisie=unique("+Staphylococcus aureus", "Salmonella", "Campylobacter jejuni invasif", "Shigella")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("dia-q2-cd1", "176-07", "prises-en-charge", "Clostridioides difficile : mesures", "multiple", 3,
    "Diarrhée à Clostridioides difficile : mesures adaptées ?",
    ["Lavage des mains au savon", "Isolement contact", "Arrêt de l’antibiotique inducteur", "Désinfection à l’eau de Javel"],
    ["Côlon", "Spores"],
    "Hygiène",
    "Spores résistantes aux solutions hydro-alcooliques → lavage des mains au savon (élimine les spores), isolement contact, désinfection sporicide (eau de Javel), arrêt de l’antibiotique inducteur, fidaxomicine ou vancomycine orale. La coproculture n’est pas utile dans une gastro-entérite banale ; elle l’est au retour de voyage, si sang ou gravité.",
    IDSA, saisie=multiple("+Lavage des mains au savon", "+Isolement contact", "+Arrêt de l’antibiotique inducteur", "+Désinfection à l’eau de Javel", "Solution hydro-alcoolique suffisante", "Lopéramide d’emblée")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("dia-u2-sym1", "176-12", "medicaments", "Traitement symptomatique de la diarrhée", "truefalse", 3,
    "Traitement symptomatique d’une diarrhée aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Selles", "Réhydratation"],
    "Symptomatique",
    "Réhydratation (SRO) en priorité. Racécadotril possible. Lopéramide contre-indiqué dans le syndrome dysentérique (risque de colectasie et de mégacôlon toxique) et chez le jeune enfant. Pas d’antiémétique systématique ; ondansétron possible chez l’enfant à l’hôpital. Probiotiques d’intérêt modeste. L’alimentation reste possible.",
    PILLY, saisie=vrai_faux("V Lopéramide contre-indiqué si dysenterie | Lopéramide indiqué dans la dysenterie", "V Ondansétron possible chez l’enfant à l’hôpital | Métopimazine recommandée chez le nourrisson", "V Alimentation poursuivie | Jeûne de 48 heures recommandé")))
C(Carte("dia-u2-syn1", "176-05", "signes", "Syndromes diarrhéiques", "match", 2,
    "Associer chaque syndrome diarrhéique à sa description.",
    ["Appariement"],
    ["Intestin", "Infection"],
    "Mécanismes",
    "Syndrome cholériforme : diarrhée hydrique abondante, mécanisme toxinique, cause principale de déshydratation (Vibrio cholerae, E. coli entérotoxinogène ; vaccin oral contre le choléra). Syndrome dysentérique : selles glairo-sanglantes, épreintes, ténesme, traduit un mécanisme invasif (Shigella, Campylobacter). Gastroentérite : diarrhée, vomissements, souvent virale.",
    PILLY, saisie=appariement(("Cholériforme", "Selles aqueuses profuses"), ("Dysentérique", "Glaires et sang"), ("Gastroentérite", "Vomissements et diarrhée virale"))))

# --- couverture 2026-12 (vague 29) ---

# --- couverture 2026-12 (vague 30) ---
C(Carte("dia-x2-eps1", "176-08", "biologie", "Examen parasitologique des selles", "truefalse", 2,
    "Examen parasitologique des selles : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Selles", "Parasite"],
    "Répétition",
    "EPS : diarrhée prolongée, retour de zone tropicale, immunodépression, cas groupés de giardiose, éosinophilie. L’excrétion des parasites étant intermittente, l’EPS se répète à 3 reprises sur plusieurs jours.",
    PILLY, saisie=vrai_faux("V Répété 3 fois | Un examen unique conclut", "V Émission intermittente | Émission continue", "V Cas groupés de giardiose : indication | Cas groupés de giardiose : sans indication")))
C(Carte("dia-x2-end1", "176-10", "imagerie", "Endoscopie dans la diarrhée aiguë", "unique", 2,
    "Diarrhée aiguë : endoscopie indiquée quand ?",
    ["Immunodépression ou diarrhée persistante"],
    ["Selles", "Côlon"],
    "Indication",
    "Endoscopie (rectosigmoïdoscopie avec biopsies) rarement utile dans la diarrhée aiguë : immunodéprimé (CMV), suspicion de colite ischémique, de MICI inaugurale ou de colite à Clostridioides difficile avec tests non contributifs, diarrhée persistante.",
    PILLY, saisie=unique("+Immunodépression ou diarrhée persistante", "Diarrhée fébrile de 48 heures chez l’adulte sain", "Diarrhée du voyageur simple", "Gastroentérite virale familiale")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("dia-z2-lop1", "176-03", "medicaments", "Lopéramide et diarrhée invasive", "unique", 2,
    "Diarrhée fébrile glairo-sanglante : pourquoi éviter le lopéramide ?",
    ["Rétention des germes invasifs"],
    ["Diarrhée", "Transit"],
    "Risque",
    "Dans les diarrhées invasives (fébriles, glairo-sanglantes), les ralentisseurs du transit comme le lopéramide sont évités : ils favorisent la rétention des germes invasifs et de leurs toxines (colectasie, syndrome hémolytique et urémique). Le racécadotril (antisécrétoire) reste possible.",
    PILLY, saisie=unique("+Rétention des germes invasifs", "Allergie croisée aux opiacés naturels et dérivés", "Hypokaliémie", "Troubles du rythme")))
C(Carte("dia-z2-inc1", "176-04", "germes", "Incubation des toxi-infections", "match", 2,
    "Associer chaque toxi-infection à son incubation.",
    ["Appariement"],
    ["Diarrhée", "Repas"],
    "Incubation",
    "Incubation très courte (1-6 h) avec vomissements au premier plan : toxine préformée (Staphylococcus aureus, Bacillus cereus) ; 8-16 h : Clostridium perfringens ; 24-48 h avec fièvre : bactérie invasive (Salmonella, Campylobacter) ; retour des tropiques : E. coli entérotoxinogène (turista).",
    PILLY, saisie=appariement(("Bacillus cereus", "1 à 6 heures"), ("Clostridium perfringens", "8 à 16 heures"), ("Salmonelle non typhique", "24 à 48 heures"))))

# --- couverture 2026-12 (vague 34) ---
C(Carte("dia-b3-tiac1", "176-15", "sante-publique", "TIAC : définition", "unique", 1,
    "Toxi-infection alimentaire collective : définition ?",
    ["Au moins 2 cas, même aliment"],
    ["Alimentation", "Épidémie"],
    "Définition",
    "TIAC : au moins 2 cas groupés d’une symptomatologie similaire, en général digestive, dont on peut rapporter la cause à une même origine alimentaire ; déclaration obligatoire (signalement à l’ARS), qui mène l’enquête épidémiologique avec les services vétérinaires (DDPP).",
    SPF, saisie=unique("+Au moins 2 cas, même aliment", "Au moins 10 cas dans une ville", "Un cas avec coproculture positive", "Au moins 5 cas d’un même foyer")))
C(Carte("dia-b3-tiac2", "176-15", "sante-publique", "TIAC : enquête", "unique", 2,
    "TIAC : services menant l’enquête avec l’ARS ?",
    ["Services vétérinaires (DDPP)"],
    ["Alimentation", "Signalement"],
    "Enquête",
    "TIAC : signalement à l’ARS, qui conduit l’enquête épidémiologique avec la DDPP (services vétérinaires) ; conservation des repas témoins en restauration collective ; enquête alimentaire et prélèvements chez les malades.",
    SPF, saisie=unique("+Services vétérinaires (DDPP)", "Inspection du travail", "Préfecture de police", "Caisse primaire d’assurance maladie")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("dia-c3-shu1", "176-09", "biologie", "SHU : bilan", "multiple", 2,
    "Diarrhée sanglante puis oligurie chez l’enfant : examens ?",
    ["Recherche de schizocytes", "Haptoglobine", "Créatinine"],
    ["Enfant", "Rein"],
    "Examens",
    "Syndrome hémolytique et urémique après une diarrhée à E. coli entérohémorragique : anémie hémolytique mécanique (schizocytes, LDH élevées, haptoglobine effondrée), thrombopénie, insuffisance rénale aiguë ; bilan : NFS, frottis, LDH, haptoglobine, créatinine ; coproculture avec recherche de shigatoxine.",
    SPF, saisie=multiple("+Recherche de schizocytes", "+Haptoglobine", "+Créatinine", "Électromyogramme", "Coloscopie")))
C(Carte("dia-c3-dec1", "176-09", "biologie", "Déshydratation extracellulaire : biologie", "unique", 2,
    "Déshydratation extracellulaire pure : signe biologique ?",
    ["Hémoconcentration"],
    ["Diarrhée", "Biologie"],
    "Signe",
    "Retentissement d’une diarrhée grave : déshydratation extracellulaire (hémoconcentration : protides et hématocrite élevés), natrémie variable (déshydratation intracellulaire si hypernatrémie), hypokaliémie, acidose métabolique (pertes de bicarbonates), insuffisance rénale fonctionnelle, lactates si sepsis.",
    PILLY, saisie=unique("+Hémoconcentration", "Hyponatrémie de dilution", "Hypoprotidémie", "Alcalose respiratoire")))
C(Carte("dia-c3-chr1", "176-01", "signes", "Diarrhée chronique : durée", "match", 1,
    "Durée de diarrhée et qualification : appariez.",
    ["Appariement"],
    ["Diarrhée", "Durée"],
    "Durée",
    "Diarrhée : émission d’au moins 3 selles molles ou liquides par 24 h ; aiguë : moins de 14 jours ; persistante : 14 à 30 jours ; chronique : plus de 4 semaines ; à distinguer de la fausse diarrhée du fécalome et de l’incontinence.",
    PILLY, saisie=appariement(("Moins de 14 jours", "Aiguë"), ("14 à 30 jours", "Persistante"), ("Plus de 4 semaines", "Chronique"))))

# --- couverture 2026-12 (vague 36) ---
C(Carte("dia-d3-cd1", "176-07", "prises-en-charge", "C. difficile : mesures", "multiple", 2,
    "Infection à Clostridioides difficile : mesures d’hygiène ?",
    ["Lavage des mains au savon", "Chambre individuelle", "Désinfection à l’eau de Javel"],
    ["Diarrhée", "Hôpital"],
    "Hygiène",
    "Infection à Clostridioides difficile : après antibiotiques récents, diagnostic par recherche de toxines dans les selles ; traitement par fidaxomicine ou vancomycine orale ; précautions complémentaires contact, chambre individuelle, lavage des mains au savon puis friction hydroalcoolique (spores résistantes aux SHA), désinfection sporicide (eau de Javel) de l’environnement.",
    PILLY, saisie=multiple("+Lavage des mains au savon", "+Chambre individuelle", "+Désinfection à l’eau de Javel", "Friction hydroalcoolique exclusive", "Antibioprophylaxie des voisins")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("dia-e3-endo1", "176-10", "imagerie", "Diarrhée : coloscopie", "unique", 3,
    "Diarrhée sous antibiotique, toxine négative, persistance : examen ?",
    ["Rectosigmoïdoscopie avec biopsies"],
    ["Côlon", "Selles"],
    "Examen",
    "Indications d’une endoscopie (rectosigmoïdoscopie) dans une diarrhée infectieuse : dysenterie persistante, immunodépression (CMV), suspicion de colite pseudomembraneuse sans toxine retrouvée, doute avec une MICI ou une colite ischémique ; biopsies pour histologie et microbiologie.",
    ESPGHAN, saisie=unique("+Rectosigmoïdoscopie avec biopsies", "Échographie abdominale isolée sans biopsie", "Transit baryté", "Scintigraphie")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("dia-f3-urg1", "176-03", "prises-en-charge", "Diarrhée : déshydratation du nourrisson", "unique", 2,
    "Nourrisson déshydraté à 5 % sans signe de choc : traitement ?",
    ["Soluté de réhydratation orale fractionné"],
    ["Nourrisson", "Selles"],
    "Conduite",
    "Diarrhée aiguë : signes de gravité : déshydratation (perte de poids ≥ 10 % chez le nourrisson : hospitalisation, réhydratation IV si choc ou échec), sepsis, syndrome dysentérique sévère, terrain (nourrisson, sujet âgé, immunodéprimé), SHU (E. coli producteur de Shiga-toxine : anémie hémolytique, thrombopénie, insuffisance rénale) ; déshydratation légère à modérée : soluté de réhydratation orale par petites quantités fréquentes, réalimentation précoce.",
    ESPGHAN, saisie=unique("+Soluté de réhydratation orale fractionné", "Perfusion IV d’emblée", "Lopéramide", "Eau pure à volonté sans autre apport sodé")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("dia-g3-shu1", "176-09", "complications", "SHU post-diarrhéique", "multiple", 3,
    "Syndrome hémolytique et urémique : triade biologique ?",
    ["Anémie hémolytique à schizocytes", "Thrombopénie", "Insuffisance rénale aiguë"],
    ["Enfant", "Rein"],
    "Triade",
    "Syndrome hémolytique et urémique typique (E. coli entérohémorragique producteur de shigatoxine, enfant, diarrhée sanglante) : anémie hémolytique mécanique (schizocytes, haptoglobine effondrée, LDH élevées), thrombopénie, insuffisance rénale aiguë ; antibiotiques et ralentisseurs du transit déconseillés.",
    ESPGHAN, saisie=multiple("+Anémie hémolytique à schizocytes", "+Thrombopénie", "+Insuffisance rénale aiguë", "Hyperéosinophilie", "Polyglobulie")))
C(Carte("dia-g3-cd1", "176-04", "germes", "Diarrhée après antibiotique", "unique", 2,
    "Diarrhée sous antibiotique : germe à rechercher en priorité ?",
    ["Clostridioides difficile"],
    ["Diarrhée", "Antibiotique"],
    "Germe",
    "Diarrhée associée aux antibiotiques : Clostridioides difficile (recherche de toxines ou PCR dans les selles), surtout après amoxicilline-clavulanate, céphalosporines, clindamycine, fluoroquinolones ; colite pseudomembraneuse ; traitement : fidaxomicine ou vancomycine orale ; précautions contact.",
    ESCMID, saisie=unique("+Clostridioides difficile", "Campylobacter jejuni", "Giardia intestinalis", "Salmonella enterica Enteritidis")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("dia-h3-def1", "176-01", "signes", "Diarrhée : définition", "truefalse", 1,
    "Définition de la diarrhée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Intestin", "Selles"],
    "Définition",
    "Diarrhée : au moins 3 selles molles à liquides par 24 h ; aiguë < 14 jours, persistante 14 à 30 jours, chronique > 1 mois ; à distinguer de la fausse diarrhée du fécalome et de l’incontinence.",
    PILLY, saisie=vrai_faux("V Au moins 3 selles molles à liquides par 24 h | Au moins 6 selles molles à liquides par 24 h", "V Persistante entre 14 et 30 jours | Persistante entre 3 et 7 jours", "F Fécalome exclu des diagnostics différentiels | Fausse diarrhée du fécalome à distinguer")))
C(Carte("dia-h3-tiac1", "176-15", "sante-publique", "TIAC : définition", "truefalse", 2,
    "Toxi-infection alimentaire collective : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Repas", "Groupe"],
    "TIAC",
    "TIAC : au moins 2 cas groupés d’une symptomatologie similaire, en général digestive, dont on peut rapporter la cause à une même origine alimentaire ; signalement à l’ARS, qui mène l’enquête épidémiologique avec les services vétérinaires (DDPP) ; prélèvements chez les malades ; conservation des repas témoins en restauration collective.",
    SPF, saisie=vrai_faux("V Au moins 2 cas groupés | Au moins 10 cas groupés", "V Signalement à l’ARS | Signalement au procureur", "F Repas témoins détruits après service | Repas témoins conservés en restauration collective")))
C(Carte("dia-h3-urg1", "176-16", "signes", "Diarrhée aiguë : urgence", "multiple", 2,
    "Diarrhée aiguë : situations à prendre en charge en urgence ?",
    ["Pli cutané persistant", "Fièvre au retour de zone d’endémie", "Patient immunodéprimé"],
    ["Intestin", "Déshydratation"],
    "Urgence",
    "Diarrhée aiguë urgente : déshydratation sévère (pli cutané persistant, tachycardie, perte de poids > 10 % chez l’enfant), syndrome dysentérique sévère, fièvre au retour de zone d’endémie (goutte épaisse), terrain fragile (immunodéprimé, sujet âgé) ; vomissements ou échec de la SRO imposent une évaluation hospitalière rapide.",
    PILLY, saisie=multiple("+Pli cutané persistant", "+Fièvre au retour de zone d’endémie", "+Patient immunodéprimé", "Selles molles depuis 24 h sans fièvre", "Diarrhée banale sans fièvre")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("dia-l3-urg1", "176-03", "prises-en-charge", "Diarrhée aiguë : urgence", "truefalse", 2,
    "Diarrhée aiguë et situations urgentes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Selles", "Eau"],
    "Urgence",
    "Signes de déshydratation sévère (troubles de conscience, collapsus) et syndrome dysentérique fébrile, terrain fragile (âges extrêmes, immunodépression) imposent une hospitalisation urgente ; un syndrome hémolytique et urémique (E. coli O157:H7) justifie une évaluation rapide ; déshydratation légère à modérée : soluté de réhydratation orale par petites quantités fréquentes ; les ralentisseurs du transit comme le lopéramide sont évités en cas de diarrhée glairo-sanglante fébrile.",
    PILLY, saisie=vrai_faux("V Lopéramide évité si diarrhée sanglante fébrile | Lopéramide indiqué si diarrhée sanglante fébrile", "V Troubles de conscience : déshydratation sévère | Troubles de conscience : déshydratation légère", "F Soluté de réhydratation en grands volumes rapides | Soluté de réhydratation par petites quantités fréquentes")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("dia-m3-inc1", "176-04", "etiologies", "Diarrhée aiguë : orientation", "match", 2,
    "Associer chaque tableau de diarrhée aiguë à son orientation",
    ["Appariement"],
    ["Selles", "Germe"],
    "Orientation",
    "Incubation très courte (2 à 4 h après un repas) avec vomissements au premier plan : toxine préformée (Staphylococcus aureus, Bacillus cereus) ; incubation de 12-72 h avec fièvre : bactérie invasive (Salmonella, Campylobacter, Shigella) ; retour des tropiques : E. coli entérotoxinogène (turista) ; après antibiotiques : Clostridioides difficile, colite pseudomembraneuse (vancomycine orale ou fidaxomicine).",
    PILLY, saisie=appariement(("Vomissements 3 h après un repas", "Toxine préformée"), ("Fièvre après 48 h d’incubation", "Bactérie invasive"), ("Retour des tropiques", "E. coli entérotoxinogène"), ("Après antibiotiques", "Clostridioides difficile"))))

# --- couverture 2026-12 (vague 51) ---
C(Carte("dia-s3-iv1", "176-17", "prises-en-charge", "Diarrhée aiguë : voie IV", "multiple", 2,
    "Diarrhée aiguë de l’adulte : indications d’une réhydratation intraveineuse ?",
    ["Vomissements incoercibles", "Troubles de conscience", "Choc hypovolémique"],
    ["Selles", "Perfusion"],
    "Indications",
    "Réhydratation : soluté de réhydratation orale en première intention ; voie intraveineuse si vomissements incoercibles, troubles de conscience, déshydratation sévère ou choc (remplissage par sérum salé isotonique, soluté isotonique), avec bilan biologique ; antibiotique seulement pour certaines diarrhées invasives.",
    PILLY, saisie=multiple("+Vomissements incoercibles", "+Troubles de conscience", "+Choc hypovolémique", "Fièvre isolée à 38,5 °C", "Selles liquides depuis 24 h")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("dia-t3-urg1", "176-16", "prises-en-charge", "Diarrhée aiguë : urgences", "truefalse", 2,
    "Diarrhée aiguë : situations de prise en charge urgente, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Selles", "Urgence"],
    "Situations",
    "Diarrhée aiguë urgente : déshydratation sévère (nourrisson surtout), choc, syndrome dysentérique sévère, terrain fragile, fièvre au retour d’une zone d’endémie (frottis-goutte épaisse pour éliminer un paludisme).",
    PILLY, saisie=vrai_faux("V Syndrome dysentérique sévère urgent | Syndrome dysentérique sévère traité à domicile", "V Goutte épaisse si fièvre au retour de zone d’endémie | Goutte épaisse inutile au retour d’Afrique", "V Nourrisson déshydraté : urgence | Nourrisson déshydraté : simple surveillance")))
C(Carte("dia-t3-ali1", "176-11", "prises-en-charge", "Gastro-entérite : réalimentation", "unique", 2,
    "Gastro-entérite de l’enfant : moment de la réalimentation ?",
    ["Précoce, dès la réhydratation faite"],
    ["Enfant", "Alimentation"],
    "Réalimentation",
    "Réhydratation orale : SRO hypo-osmolaire (elle réduit le volume des selles), par petites quantités fréquentes ; réalimentation précoce, dès la réhydratation faite, sans diète prolongée (l’appétit est préservé dans la plupart des diarrhées), lait habituel ; voie IV en cas d’échec de la voie orale ; zinc recommandé chez l’enfant dans les pays à ressources limitées.",
    ESPGHAN, saisie=unique("+Précoce, dès la réhydratation faite", "Après 48 heures de diète hydrique stricte", "Après normalisation des selles", "Après une semaine de lait sans lactose")))
C(Carte("dia-t3-pro1", "176-12", "medicaments", "Diarrhée : probiotiques", "unique", 2,
    "Diarrhée aiguë : intérêt des probiotiques ?",
    ["Modeste"],
    ["Selles", "Flore"],
    "Intérêt",
    "Traitement symptomatique de la diarrhée : réhydratation avant tout ; lopéramide contre-indiqué en cas de diarrhée invasive (fièvre, sang) et chez le jeune enfant (risque de mégacôlon toxique, de colectasie) ; racécadotril possible ; probiotiques d’intérêt modeste ; pas d’antiémétique systématique.",
    ESPGHAN, saisie=unique("+Modeste", "Majeur, ils remplacent la SRO", "Contre-indiqués chez l’adulte", "Équivalent à un antibiotique")))
C(Carte("dia-t3-ter1", "176-13", "medicaments", "Salmonellose : terrains à traiter", "multiple", 2,
    "Salmonellose non sévère : terrains justifiant une antibiothérapie ?",
    ["Âges extrêmes", "Drépanocytose", "Immunodépression"],
    ["Selles", "Terrain"],
    "Terrains",
    "La plupart des diarrhées aiguës guérissent spontanément sans antibiotique ; antibiothérapie si syndrome dysentérique sévère, sepsis, ou terrain à risque (âges extrêmes, immunodépression, drépanocytose, prothèse vasculaire) ; Campylobacter est fréquemment résistant aux fluoroquinolones : azithromycine.",
    PILLY, saisie=multiple("+Âges extrêmes", "+Drépanocytose", "+Immunodépression", "Adulte de 30 ans sans antécédent", "Diarrhée depuis 24 heures")))
C(Carte("dia-t3-rota1", "176-14", "sante-publique", "Vaccin rotavirus : statut", "unique", 2,
    "Vaccin contre le rotavirus en France : statut actuel ?",
    ["Recommandé depuis 2022"],
    ["Vaccin", "Nourrisson"],
    "Statut",
    "Prévention des diarrhées infectieuses : hygiène des mains, éviction des collectivités en phase aiguë, isolement contact à l’hôpital ; vaccin contre le rotavirus (oral) recommandé en France depuis 2022 chez tous les nourrissons ; éviter la viande hachée mal cuite et les fromages au lait cru chez le jeune enfant (SHU).",
    SPF, saisie=unique("+Recommandé depuis 2022", "Obligatoire depuis 2018", "Non recommandé", "Réservé aux voyageurs")))
C(Carte("dia-t3-stx1", "176-09", "biologie", "Diarrhée sanglante et anurie : selles", "unique", 2,
    "Diarrhée sanglante de l’enfant puis anurie : recherche microbiologique dans les selles ?",
    ["Shigatoxine"],
    ["Selles", "Rein"],
    "Recherche",
    "Examens du retentissement d’une diarrhée grave : ionogramme, créatinine, NFS ; syndrome hémolytique et urémique après une diarrhée à E. coli entérohémorragique producteur de shigatoxine : anémie hémolytique avec schizocytes, thrombopénie, insuffisance rénale ; coproculture avec recherche de shigatoxine.",
    SPF, saisie=unique("+Shigatoxine", "Examen parasitologique des selles", "Toxine de Clostridioides difficile", "Rotavirus")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("dia-ov4-cd1", "176-13", "medicaments", "C. difficile : vancomycine orale", "unique", 8,
    "Diarrhée sous {amoxicilline-acide clavulanique|clindamycine|ceftriaxone}, toxines de C. difficile positives : traitement ?",
    ["Vancomycine orale"],
    ["Voie digestive", "Forme non sévère"],
    "Reste dans le côlon",
    "Infection à Clostridioides difficile non sévère : arrêt de l’antibiotique inducteur si possible et vancomycine per os 10 jours (125 mg × 4/j) ou fidaxomicine. La vancomycine IV ne diffuse pas dans la lumière colique ; le lopéramide est contre-indiqué ; les probiotiques ne traitent pas l’infection. Précautions contact et lavage des mains au savon.",
    ESCMID, saisie=unique("+Vancomycine orale", "Vancomycine IV", "Saccharomyces boulardii", "Ciprofloxacine")))
C(Carte("dia-ov4-shu1", "176-03", "complications", "SHU post-diarrhéique de l’enfant", "unique", 5,
    "Enfant, diarrhée sanglante il y a {5-8} jours, pâleur, œdèmes, oligurie : diagnostic ?",
    ["SHU typique"],
    ["Anémie, thrombopénie, rein", "Escherichia coli"],
    "Après diarrhée sanglante",
    "Syndrome hémolytique et urémique typique : 5 à 10 jours après une diarrhée souvent sanglante à E. coli producteur de Shiga-toxine (viande hachée mal cuite, lait cru), anémie hémolytique à schizocytes, thrombopénie et insuffisance rénale aiguë (oligurie, œdèmes, HTA). Première cause d’insuffisance rénale aiguë du jeune enfant ; hospitalisation, ni antibiotique ni ralentisseur du transit.",
    PILLY, saisie=unique("+SHU typique", "Déshydratation sévère", "Invagination intestinale aiguë", "Purpura rhumatoïde")))
C(Carte("dia-ov4-camp1", "176-04", "germes", "Campylobacter : volaille, incubation de quelques jours", "unique", 5,
    "Diarrhée fébrile {3-5} jours après {du poulet mal cuit|une volaille mal cuite} : germe ?",
    ["Campylobacter jejuni"],
    ["Incubation de 2 à 5 jours", "Volailles"],
    "Incubation de plusieurs jours",
    "Campylobacter jejuni : première cause bactérienne de diarrhée en France, transmis surtout par la volaille mal cuite ; incubation de 2 à 5 jours, diarrhée fébrile parfois sanglante, douleurs abdominales. Complication post-infectieuse : syndrome de Guillain-Barré. Antibiotique si forme sévère ou terrain fragile : azithromycine. Les toxi-infections à S. aureus ou C. perfringens surviennent en quelques heures, sans fièvre.",
    PILLY, saisie=unique("+Campylobacter jejuni", "Staphylococcus aureus", "Clostridium perfringens", "Bacillus cereus")))
C(Carte("dia-ov4-sro1", "176-17", "prises-en-charge", "Déshydratation légère du nourrisson : SRO", "unique", 7,
    "Nourrisson, gastro-entérite, perte de {3-5} % du poids : traitement ?",
    ["Soluté de réhydratation"],
    ["Déshydratation légère", "Voie orale"],
    "Perte de poids < 5 %",
    "Déshydratation légère (perte de poids < 5 %) : soluté de réhydratation orale à volonté, en petites quantités répétées, puis réalimentation précoce sans arrêter l’allaitement. Réhydratation IV ou par sonde si perte > 10 %, troubles de conscience, vomissements incoercibles ou échec de la voie orale. Sodas et eau pure ne compensent pas les pertes en sodium ; lopéramide contre-indiqué avant 2 ans.",
    ESPGHAN, saisie=unique("+Soluté de réhydratation", "Réhydratation intraveineuse", "Soda dégazé", "Lopéramide")))
C(Carte("dia-ov4-giar1", "176-06", "germes", "Giardiose : diarrhée prolongée au retour", "unique", 6,
    "Retour {du Népal|d’Inde|du Pérou}, diarrhée depuis {3-6} semaines, ballonnements, apyrexie : parasite ?",
    ["Giardia intestinalis"],
    ["Malabsorption", "Sans sang ni fièvre"],
    "Flagellé du grêle",
    "Giardia intestinalis : protozoaire flagellé transmis par l’eau ou les mains souillées, cause de diarrhée prolongée sans fièvre, avec ballonnements et parfois malabsorption, au retour de voyage ou chez l’enfant en collectivité. Diagnostic : examen parasitologique des selles répété ou PCR ; traitement : métronidazole. L’amibiase colique donne plutôt une dysenterie.",
    PILLY, saisie=unique("+Giardia intestinalis", "Entamoeba histolytica", "Taenia saginata", "Ascaris lumbricoides")))
C(Carte("dia-ov4-cuis1", "176-14", "sante-publique", "Prévention du SHU : viande hachée", "unique", 6,
    "Prévention du SHU chez le jeune enfant : préparation de la viande hachée ?",
    ["Bien cuite à cœur"],
    ["70 °C", "E. coli entérohémorragique"],
    "Sans partie rosée",
    "Prévention des infections à E. coli producteurs de Shiga-toxine chez le jeune enfant : steak haché bien cuit à cœur (plus de 70 °C, sans partie rosée), pas de lait cru ni de fromage au lait cru avant 5 ans, lavage des mains et des crudités, séparation des aliments crus et cuits. La congélation ne détruit pas la bactérie.",
    SPF, saisie=unique("+Bien cuite à cœur", "Cuisson rosée", "Congélation préalable", "Rinçage de la viande")))
C(Carte("dia-ov4-endo1", "176-10", "imagerie", "Greffé, diarrhée persistante : endoscopie", "unique", 6,
    "Greffe rénale, diarrhée {2-4} semaines, coproculture et EPS négatifs : examen ?",
    ["Coloscopie avec biopsies"],
    ["CMV", "Immunodépression"],
    "Histologie",
    "Diarrhée persistante chez un immunodéprimé (greffé, VIH) avec coproculture et examens parasitologiques négatifs : endoscopie (coloscopie ou rectosigmoïdoscopie) avec biopsies, à la recherche d’une colite à CMV, de parasites intracellulaires ou d’une cause non infectieuse. Autres indications : dysenterie persistante malgré le traitement, doute avec une MICI, suspicion de colite ischémique.",
    PILLY, saisie=unique("+Coloscopie avec biopsies", "Calprotectine fécale", "Scanner abdomino-pelvien", "Nouvelle coproculture")))
C(Carte("dia-ov4-cer1", "176-04", "germes", "Bacillus cereus : riz, vomissements précoces", "unique", 5,
    "Vomissements {1-5} h après un riz {réchauffé|cantonais}, apyrexie : germe ?",
    ["Bacillus cereus"],
    ["Toxine préformée", "Riz"],
    "Riz conservé à température ambiante",
    "Bacillus cereus, forme émétique : toxine préformée thermostable dans le riz cuit conservé à température ambiante puis réchauffé ; vomissements 1 à 6 h après le repas, sans fièvre. Staphylococcus aureus donne le même tableau après des aliments manipulés (pâtisseries à la crème, plats préparés) ; Clostridium perfringens : diarrhée 8 à 24 h après des plats en sauce préparés à l’avance.",
    PILLY, saisie=unique("+Bacillus cereus", "Staphylococcus aureus", "Clostridium perfringens", "Campylobacter jejuni")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-176-01", "176-02", "mecanismes", "Diarrhées infectieuses", "unique", 5,
    "Shigella : pourquoi si peu de germes suffisent à contaminer ?",
    ["Résistance à l’acidité gastrique"],
    ["10 à 100 bactéries", "Manuportage"],
    "Microbiologie",
    "Une dose infectante de 10 à 100 bactéries explique la contagion directe.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Résistance à l’acidité gastrique", "Vecteur moustique", "Toxine cutanée", "Multiplication dans la salive")))
C(Carte("v70-176-02", "176-02", "germes", "Diarrhées infectieuses", "unique", 5,
    "Diarrhée 3 h après un repas, vomissements dominants, sans fièvre : germe ?",
    ["Staphylocoque doré"],
    ["Toxine préformée", "Incubation courte"],
    "Microbiologie",
    "La toxine staphylococcique agit en 2-4 h : vomissements, apyrexie.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Staphylocoque doré", "Salmonelle", "Campylobacter", "Clostridium perfringens")))
C(Carte("v70-176-03", "176-05", "signes", "Diarrhées infectieuses", "unique", 5,
    "Dysentérie : quelle douleur précède la selle ?",
    ["Épreintes"],
    ["Ténesme", "Selles glairo-sanglantes"],
    "Sémiologie",
    "Épreintes : douleurs coliques avant la selle ; ténesme : tension rectale douloureuse.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Épreintes", "Pyrosis", "Borborygmes", "Douleur de l’hypochondre")))
C(Carte("v70-176-04", "176-05", "signes", "Diarrhées infectieuses", "unique", 5,
    "Syndrome cholériforme : la fièvre est-elle attendue ?",
    ["Non, absente"],
    ["Toxine", "Pas d’invasion"],
    "Principe",
    "Le mécanisme toxinique n’altère pas la muqueuse : ni fièvre ni sang.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Non, absente", "Non, sauf la nuit", "Oui, élevée", "Oui, ondulante")))
C(Carte("v70-176-05", "176-07", "biologie", "Diarrhées infectieuses", "unique", 5,
    "Diarrhée au retour d’un voyage, plus de 14 jours : examen ?",
    ["Parasitologie des selles"],
    ["Trois prélèvements", "Giardia"],
    "Exploration",
    "Diarrhée prolongée au retour : examen parasitologique répété 3 fois, coproculture.",
    ("IDSA 2017 · Infectious diarrhea", "https://doi.org/10.1093/cid/cix669"), saisie=unique("+Parasitologie des selles", "Coloscopie d’emblée", "Test respiratoire à l’urée", "Dosage des graisses")))
C(Carte("v70-176-06", "176-11", "medicaments", "Diarrhées infectieuses", "unique", 5,
    "Lopéramide : à éviter dans quelle diarrhée ?",
    ["Fébrile ou sanglante"],
    ["Colectasie", "Invasion"],
    "Traitement",
    "Les ralentisseurs sont contre-indiqués en cas de diarrhée invasive ou de colite à C. difficile.",
    ("ESPGHAN/ESPID 2014 · Gastro-entérite aiguë de l’enfant", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Fébrile ou sanglante", "Du voyageur sans fièvre", "Motrice", "Après stress")))
C(Carte("v70-176-07", "176-13", "medicaments", "Diarrhées infectieuses", "unique", 5,
    "Suspicion d’E. coli entérohémorragique : pourquoi éviter l’antibiotique ?",
    ["Risque de SHU"],
    ["Libération de toxine", "Enfant"],
    "Antibiothérapie",
    "Certains antibiotiques augmenteraient la libération de shigatoxine.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Risque de SHU", "Résistance constante", "Inutile car viral", "Perforation")))
C(Carte("v70-176-08", "176-17", "prises-en-charge", "Réhydratation", "unique", 5,
    "Nourrisson qui vomit : comment donner la SRO ?",
    ["Petites quantités répétées"],
    ["5 mL toutes les 5 minutes", "Froide"],
    "Prise en charge",
    "Petites gorgées fraîches, fréquentes, à volonté ; un vomissement n’est pas un échec.",
    ("ESPGHAN/ESPID 2014 · Gastro-entérite aiguë de l’enfant", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Petites quantités répétées", "Biberon entier d’un coup", "Toutes les 4 heures", "Tiède et sucrée")))
C(Carte("v70-176-09", "176-17", "signes", "Réhydratation", "unique", 5,
    "Meilleur critère de déshydratation du nourrisson ?",
    ["Perte de poids"],
    ["Dernier relevé connu", "En %"],
    "Sémiologie",
    "< 5 % légère, 5-10 % modérée, > 10 % sévère.",
    ("ESPGHAN/ESPID 2014 · Gastro-entérite aiguë de l’enfant", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Perte de poids", "Soif", "Couleur des selles", "Pouls")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-176-10", "176-11", "medicaments", "Réhydratation", "unique", 3,
    "Un sachet de soluté de réhydratation orale : dans quel volume d’eau ?",
    ["200 mL"],
    ["Eau peu minéralisée", "Petites gorgées"],
    "Seuil",
    "Une fois préparé, il se garde 24 heures au réfrigérateur.",
    ("ESPGHAN/ESPID 2014 · Gastro-entérite aiguë de l’enfant", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+200 mL", "50 mL", "500 mL", "1 000 mL")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-176-11", "176-07", "biologie", "Diarrhée aiguë", "unique", 7,
    "Diarrhée post-antibiotique : quelle toxine rechercher dans les selles ?",
    ["Toxine de C. difficile"],
    ["GDH et toxines A/B", "Selles liquides seulement"],
    "Microbiologie",
    "Jamais de contrôle après guérison.",
    ("IDSA 2017 · Infectious diarrhea", "https://doi.org/10.1093/cid/cix669"), saisie=unique("+Toxine de C. difficile", "Toxine de choc toxique", "Toxine botulique", "Toxine tétanique")))
C(Carte("v70-176-12", "176-11", "mecanismes", "Réhydratation", "unique", 7,
    "Diarrhée sécrétoire : pourquoi le glucose de la SRO marche-t-il encore ?",
    ["Son transport reste intact"],
    ["SGLT1", "L’eau suit le sodium"],
    "Mécanisme",
    "Le débit des selles, lui, ne diminue pas.",
    ("ESPGHAN/ESPID 2014 · Gastro-entérite aiguë de l’enfant", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Son transport reste intact", "Il freine le péristaltisme", "Il épaissit les selles", "Il bloque la toxine")))
C(Carte("v70-176-13", "176-12", "prises-en-charge", "Diarrhée aiguë", "unique", 5,
    "Diarrhée aiguë de l’adulte : quel conseil alimentaire ?",
    ["Continuer à manger"],
    ["Riz, banane, carottes", "Boire salé et sucré"],
    "Nutrition",
    "Le jeûne ne raccourcit pas l’épisode.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Continuer à manger", "Jeûne de trois jours", "Fibres crues abondantes", "Lait à volonté")))
C(Carte("v70-176-14", "176-13", "medicaments", "Diarrhée bactérienne", "unique", 7,
    "Shigellose : pourquoi traiter même une forme peu sévère ?",
    ["Réduire la contagion"],
    ["Dix bactéries suffisent", "Azithromycine"],
    "Traitement",
    "La ciprofloxacine est une alternative selon l’antibiogramme.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Réduire la contagion", "Éviter la constipation", "Calmer la douleur", "Prévenir l’ulcère")))
C(Carte("v70-176-15", "176-13", "germes", "Diarrhée bactérienne", "unique", 7,
    "Fièvre en plateau, tuphos, pouls lent, selles « jus de melon » : quel germe ?",
    ["Salmonella Typhi"],
    ["Hémocultures", "Retour d’Asie du Sud"],
    "Microbiologie",
    "La première semaine, l’hémoculture est le meilleur examen.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Salmonella Typhi", "Shigella", "Campylobacter", "Yersinia")))
C(Carte("v70-176-16", "176-14", "germes", "Toxi-infection alimentaire", "unique", 6,
    "TIAC : vomissements deux heures après une pâtisserie, quel germe ?",
    ["Staphylocoque doré"],
    ["Toxine préformée", "Pas de fièvre"],
    "Microbiologie",
    "Incubation de 1 à 6 heures.",
    ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr"), saisie=unique("+Staphylocoque doré", "Salmonelle", "Campylobacter", "Norovirus")))
C(Carte("v70-176-17", "176-17", "prises-en-charge", "Réhydratation", "unique", 6,
    "Enfant déshydraté qui refuse de boire, sans choc : quelle voie avant la perfusion ?",
    ["Sonde nasogastrique"],
    ["Débit continu", "Soluté oral"],
    "Prise en charge",
    "Elle évite une perfusion dans bien des cas.",
    ("ESPGHAN/ESPID 2014 · Gastro-entérite aiguë de l’enfant", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Sonde nasogastrique", "Lavement", "Voie sous-cutanée", "Intraosseuse")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-176-18", "176-05", "signes", "Diarrhée infectieuse", "unique", 6,
    "Envie permanente d’aller à la selle sans émission : quel mot ?",
    ["Ténesme"],
    ["Tension rectale", "Atteinte du rectum"],
    "Sémiologie",
    "L’épreinte est une colique qui précède la selle.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Ténesme", "Épreinte", "Encoprésie", "Constipation")))
C(Carte("v70-176-19", "176-05", "germes", "Diarrhée infectieuse", "unique", 6,
    "Gastro-entérite de l’adulte en hiver : quel virus domine ?",
    ["Norovirus"],
    ["Vomissements soudains", "Croisières, collectivités"],
    "Microbiologie",
    "Très contagieux, dose infectante très faible.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Norovirus", "Virus Coxsackie", "Rhinovirus", "Virus Ebola")))
C(Carte("v70-176-20", "176-12", "prises-en-charge", "Diarrhée", "unique", 6,
    "Enfant diarrhéique : quelle boisson déconseiller ?",
    ["Cola"],
    ["Trop sucré", "Peu de sodium"],
    "Prise en charge",
    "L’osmolarité élevée aggrave la perte d’eau.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Cola", "Soluté de réhydratation", "Lait maternel", "Eau avec sachet")))
C(Carte("v70-176-21", "176-16", "prises-en-charge", "Diarrhée", "unique", 7,
    "Sujet âgé sous ramipril, diarrhée profuse : que faire du ramipril ?",
    ["Le suspendre"],
    ["Risque d’insuffisance rénale", "Diurétiques aussi"],
    "Prise en charge",
    "Le reprendre après normalisation de la créatinine.",
    ("ESPGHAN/ESPID 2014 · Gastro-entérite aiguë de l’enfant", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Le suspendre", "L’augmenter", "Le garder tel quel", "Le prendre à jeun")))
C(Carte("v70-176-22", "176-16", "signes", "Diarrhée", "unique", 7,
    "Diarrhée puis bouche sèche, vision double, paralysie descendante : quelle urgence ?",
    ["Botulisme"],
    ["Conserves familiales", "Pas de fièvre"],
    "Sémiologie",
    "Antitoxine et réanimation, déclaration obligatoire.",
    ("ESPGHAN/ESPID 2014 · Gastro-entérite aiguë de l’enfant", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Botulisme", "Choléra", "Listériose", "Shigellose")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-176-23", "176-01", "seuils", "Diarrhée", "unique", 6,
    "Diarrhée : quel poids de selles par jour la définit ?",
    ["300 g"],
    ["Régime occidental", "Mesure rarement utile"],
    "Seuil",
    "Critère pratique : au moins 3 selles molles ou liquides.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+300 g", "50 g", "100 g", "1 500 g")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-176-24", "176-02", "mecanismes", "Diarrhées aiguës", "unique", 7,
    "Rotavirus : quelle cellule intestinale détruit-il ?",
    ["Entérocyte"],
    ["Diarrhée aqueuse", "Malabsorption transitoire"],
    "Mécanisme",
    "Atteinte du sommet des villosités.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Entérocyte", "Plasmocyte", "Cellule de Paneth", "Hépatocyte")))
C(Carte("v70-176-25", "176-07", "biologie", "Diarrhées aiguës", "unique", 7,
    "Diarrhée sanglante : quel gène rechercher par PCR dans les selles ?",
    ["stx"],
    ["Shigatoxine", "E. coli entérohémorragique"],
    "Génétique",
    "Avant l’apparition d’un SHU.",
    ("IDSA 2017 · Infectious diarrhea", "https://doi.org/10.1093/cid/cix669"), saisie=unique("+stx", "HLA", "BRCA", "CFTR")))
C(Carte("v70-176-26", "176-12", "medicaments", "Diarrhées aiguës", "unique", 7,
    "Lopéramide : quel est son mécanisme d’action ?",
    ["Agoniste opioïde périphérique"],
    ["Ne passe pas la barrière hémato-encéphalique", "Transit ralenti"],
    "Traitement",
    "Mégacôlon toxique en cas de dysenterie.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Agoniste opioïde périphérique", "Inhibiteur de l’enképhalinase", "Adsorbant", "Antiseptique")))
C(Carte("v70-176-27", "176-13", "medicaments", "Diarrhées aiguës", "unique", 7,
    "Diarrhée du voyageur grave en Asie : quel antibiotique probabiliste ?",
    ["Azithromycine"],
    ["Dose unique de 1 g", "Résistance aux fluoroquinolones"],
    "Antibiothérapie",
    "Campylobacter résistant.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Azithromycine", "Amoxicilline", "Vancomycine IV", "Pénicilline G")))
C(Carte("v70-176-28", "176-14", "sante-publique", "Diarrhées aiguës", "unique", 7,
    "Prévention de la diarrhée du voyageur : quelle eau boire ?",
    ["Capsulée ou bouillie"],
    ["Fruits à peler soi-même", "Lavage des mains"],
    "Santé publique",
    "Glaçons interdits.",
    ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr"), saisie=unique("+Capsulée ou bouillie", "Du robinet fraîche", "Celle de la fontaine", "De la rivière")))
C(Carte("v70-176-29", "176-17", "sante-publique", "Réhydratation", "unique", 7,
    "Diarrhée du nourrisson allaité : que faire du sein ?",
    ["Poursuivre"],
    ["Entre les prises de soluté", "Bénéfice immunitaire"],
    "Santé publique",
    "Jamais d’eau pure.",
    ("ESPGHAN/ESPID 2014 · Gastro-entérite aiguë de l’enfant", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Poursuivre", "Arrêter 48 heures", "Remplacer par de l’eau", "Diluer")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-176-30", "176-02", "mecanismes", "Diarrhées infectieuses", "unique", 7,
    "Choléra : comment la toxine fait-elle sécréter l’eau ?",
    ["Hausse d’AMP cyclique"],
    ["Canal CFTR ouvert", "Muqueuse intacte"],
    "Mécanisme",
    "Riz : solutés oraux efficaces.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Hausse d’AMP cyclique", "Destruction des villosités", "Invasion du côlon", "Blocage de la lactase")))
C(Carte("v70-176-31", "176-06", "medicaments", "Parasitoses", "unique", 7,
    "Cryptosporidiose du patient VIH : quel traitement compte le plus ?",
    ["Restaurer l’immunité"],
    ["CD4 < 100", "Diarrhée hydrique"],
    "Repère",
    "Nitazoxanide : peu efficace.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Restaurer l’immunité", "Métronidazole", "Ivermectine", "Albendazole")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-176-32", "176-09", "biologie", "Diarrhée aiguë", "unique", 7,
    "Diarrhée profuse : quel trouble acide-base par perte de bicarbonates ?",
    ["Acidose à trou anionique normal"],
    ["Chlore élevé", "Potassium bas"],
    "Biologie",
    "Les vomissements font l’inverse.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Acidose à trou anionique normal", "Alcalose métabolique", "Acidose lactique", "Acidose respiratoire")))
C(Carte("v70-176-33", "176-11", "medicaments", "Diarrhée aiguë", "unique", 7,
    "Racécadotril : quel mode d’action ?",
    ["Antisécrétoire intestinal"],
    ["Bloque l’enképhalinase", "Sans constipation de rebond"],
    "Traitement",
    "Complément facultatif de la réhydratation.",
    ("ESPGHAN/ESPID 2014 · Gastro-entérite aiguë de l’enfant", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Antisécrétoire intestinal", "Ralentisseur du transit", "Antibiotique", "Pansement gastrique")))
C(Carte("v71-176-01", "176-16", "maladies", "Fièvre du voyageur", "unique", 4,
    "Diarrhée fébrile dix jours après un séjour au Togo : quelle urgence éliminer ?",
    ["Paludisme"],
    ["Frottis et goutte épaisse", "Résultat en 2 heures"],
    "Urgence",
    "La diarrhée fait partie des signes trompeurs de l’accès palustre, surtout chez l’enfant.",
    ("ESPGHAN/ESPID 2014 · Gastro-entérite aiguë de l’enfant", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Paludisme", "Choléra", "Hépatite A", "Amoebose")))
C(Carte("v71-176-02", "176-16", "medicaments", "Médicaments à arrêter", "unique", 5,
    "Diarrhée profuse, traitement par IEC : quelle consigne donner ?",
    ["Le suspendre"],
    ["Insuffisance rénale aiguë", "Reprise après réhydratation"],
    "Consigne",
    "Diurétiques, metformine, ARA2 et gliflozines suivent la même règle en cas de déshydratation.",
    ("ESPGHAN/ESPID 2014 · Gastro-entérite aiguë de l’enfant", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Le suspendre", "Le doubler", "Le prendre le soir", "Le remplacer par un AINS")))
C(Carte("v71-176-03", "176-16", "maladies", "Intoxication alimentaire", "unique", 7,
    "Conserve maison, vomissements puis ptosis et mydriase : quelle maladie ?",
    ["Botulisme"],
    ["Paralysie descendante", "Pas de fièvre"],
    "Maladie",
    "L’antitoxine et la surveillance respiratoire sont urgentes. La déclaration est obligatoire.",
    ("ESPGHAN/ESPID 2014 · Gastro-entérite aiguë de l’enfant", "https://doi.org/10.1097/MPG.0000000000000375"), saisie=unique("+Botulisme", "Listériose", "Salmonellose", "Scombrotoxisme")))
C(Carte("v71-176-04", "176-05", "mecanismes", "Eau de riz", "unique", 5,
    "Choléra : par quel mécanisme l’intestin perd-il autant d’eau ?",
    ["Sécrétion toxinique"],
    ["Toxine sans lésion", "Eau et sel"],
    "Mécanisme",
    "La muqueuse reste intacte : pas de fièvre, pas de sang.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Sécrétion toxinique", "Invasion de la muqueuse", "Malabsorption", "Accélération motrice")))
C(Carte("v71-176-05", "176-05", "signes", "Douleur avant la selle", "unique", 4,
    "Quel terme désigne la colique qui annonce une selle dysentérique ?",
    ["Épreintes"],
    ["Côlon gauche", "Soulagée par la selle"],
    "Terme",
    "Le ténesme, lui, est une tension du rectum avec envie permanente.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Épreintes", "Ténesme", "Pyrosis", "Rectorragie")))
C(Carte("v71-176-06", "176-05", "signes", "Température du choléra", "unique", 4,
    "Diarrhée par toxine : quelle température attendre ?",
    ["Normale, pas de fièvre"],
    ["Muqueuse intacte", "Déshydratation"],
    "Température",
    "Une fièvre élevée fait penser à un germe invasif ou au paludisme.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Normale, pas de fièvre", "Fièvre à 40 °C", "Fébricule du soir", "Fièvre tierce")))
C(Carte("v71-176-07", "176-05", "etiologies", "Virus de l’hiver", "unique", 3,
    "Quel virus cause la plupart des gastro-entérites hivernales de l’adulte ?",
    ["Norovirus"],
    ["Vomissements", "Collectivités"],
    "Virus",
    "Il résiste à la solution hydroalcoolique : on se lave les mains au savon.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Norovirus", "Rotavirus", "Adénovirus", "Entérovirus")))
C(Carte("v71-176-08", "176-05", "signes", "Envie sans selle", "unique", 4,
    "Tension douloureuse du rectum avec envie constante : quel nom ?",
    ["Ténesme"],
    ["Syndrome rectal", "Tumeur du rectum"],
    "Nom",
    "Persistant, il fait faire un toucher rectal et une rectoscopie.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Ténesme", "Épreintes", "Encoprésie", "Proctalgie fugace")))
C(Carte("v71-176-09", "176-15", "sante-publique", "Deux malades au repas", "unique", 2,
    "Combien de cas groupés suffisent pour parler de TIAC ?",
    ["2"],
    ["Même aliment", "Symptômes semblables"],
    "Nombre",
    "Un seul cas suffit pour le botulisme.",
    ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr"), saisie=unique("+2", "1", "5", "10")))
C(Carte("v71-176-10", "176-15", "sante-publique", "Qui prévenir", "unique", 3,
    "À quelle agence déclare-t-on une TIAC ?",
    ["ARS"],
    ["Sans délai", "Maladie à déclaration obligatoire"],
    "Agence",
    "On garde les restes du repas au froid pour l’enquête.",
    ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr"), saisie=unique("+ARS", "HAS", "ANSM", "Agence de l’eau")))
C(Carte("v71-176-11", "176-15", "sante-publique", "Enquête en cuisine", "unique", 6,
    "Quel service inspecte la cuisine lors d’une TIAC ?",
    ["DDPP"],
    ["Vétérinaires", "Prélève les plats témoins"],
    "Service",
    "La cantine garde ses plats témoins cinq jours.",
    ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr"), saisie=unique("+DDPP", "DREAL", "CPAM", "Inspection du travail")))
C(Carte("v71-176-12", "176-01", "seuils", "Selles pesées", "unique", 5,
    "À partir de quel poids quotidien de selles parle-t-on de diarrhée ?",
    ["300 g"],
    ["Trois selles molles par jour", "Alimentation occidentale"],
    "Poids",
    "En pratique, on compte les selles plutôt que de les peser.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+300 g", "50 g", "100 g", "2 kg")))
C(Carte("v71-176-13", "176-15", "sante-publique", "Légionelle confirmée", "unique", 3,
    "Légionellose confirmée : quelle démarche administrative ?",
    ["Déclaration à l’ARS"],
    ["Sans délai", "Enquête sur l’eau"],
    "Démarche",
    "La toxi-infection alimentaire collective suit la même règle.",
    ("Santé publique France · Toxi-infections alimentaires collectives", "https://www.santepubliquefrance.fr"), saisie=unique("+Déclaration à l’ARS", "Lettre au maire", "Dossier à la CPAM", "Plainte au procureur")))
C(Carte("v71-176-14", "176-07", "biologie", "Après l’antibiotique", "unique", 3,
    "Amoxicilline il y a dix jours, dix selles liquides : que chercher ?",
    ["Toxine de C. difficile"],
    ["Hospitalisation récente", "Vancomycine ou fidaxomicine"],
    "Recherche",
    "Isolement et savon : l’alcool ne tue pas les spores.",
    ("IDSA 2017 · Infectious diarrhea", "https://doi.org/10.1093/cid/cix669"), saisie=unique("+Toxine de C. difficile", "Toxine botulique", "Sang occulte", "Graisses fécales")))
C(Carte("v71-176-15", "176-07", "biologie", "Trois semaines après l’Inde", "unique", 3,
    "Quel examen cherche une giardiose ?",
    ["Parasitologie des selles"],
    ["Giardia", "Trois prélèvements"],
    "Examen",
    "Les bactéries donnent plutôt des diarrhées courtes.",
    ("IDSA 2017 · Infectious diarrhea", "https://doi.org/10.1093/cid/cix669"), saisie=unique("+Parasitologie des selles", "Coloscopie", "Test à la sueur", "Calprotectine")))
