"""Item 205 · Hémoptysie."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEP = ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr")
SPLF = ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr")

LOT = Lot(items=[205], theme={205: "pneumo"}, icone={205: "lungs"}, etiquette={205: "Hémoptysie"})
C = LOT.cartes.append

C(Carte("hemo-def", "205-01", "signes", "Définition de l’hémoptysie", "single", 1,
    "Définition de l’hémoptysie ?",
    ["Sang extériorisé par la bouche, venant des voies aériennes sous-glottiques, au cours d’un effort de toux"],
    ["Origine respiratoire", "Mode d’extériorisation"],
    "Définition",
    "L’hémoptysie est le rejet par la bouche, au cours d’un effort de toux, de sang provenant des voies aériennes sous-glottiques (trachée, bronches, parenchyme pulmonaire). Le sang est rouge, aéré, spumeux, mêlé à des crachats. Elle est suivie classiquement d’une queue de l’hémoptysie (crachats noirâtres de sang plus ancien).",
    CEP, saisie=unique("+Sang sous-glottique rejeté par la toux", "Vomissement de sang rouge", "Saignement nasal postérieur dégluti", "Saignement gingival")))
C(Carte("hemo-differentiel", "205-02", "signes", "Hémoptysie ou hématémèse", "sort", 1,
    "Range chaque argument : hémoptysie ou hématémèse ?",
    ["Hémoptysie : toux, sang rouge aéré ; hématémèse : vomissement, sang noir avec aliments"],
    ["Effort de vomissement", "Méléna"],
    "Différentiel",
    "Hémoptysie : émission lors d’un effort de toux, sang rouge vif, aéré, spumeux, précédé de chatouillement laryngé, chaleur rétrosternale, goût métallique ; queue d’hémoptysie. Hématémèse : effort de vomissement, sang plus foncé, mêlé à des débris alimentaires, antécédent digestif, méléna dans les suites. Éliminer aussi un saignement ORL (épistaxis postérieure déglutie puis recrachée) ou buccal : examen ORL au moindre doute.",
    CEP, saisie=tri("Hémoptysie", "Hématémèse", a=["Effort de toux", "Sang rouge aéré et spumeux", "Queue d’hémoptysie"], b=["Effort de vomissement", "Débris alimentaires", "Méléna dans les suites"])))
C(Carte("hemo-differentiel-orl", "205-02", "signes", "Diagnostic positif et différentiels ORL", "truefalse", 2,
    "Diagnostic d’une hémoptysie : vrai ou faux ?",
    ["Diagnostic clinique ; éliminer un saignement ORL ou digestif par l’examen"],
    ["Nasofibroscopie", "Endoscopie digestive"],
    "Diagnostic",
    "Le diagnostic d’hémoptysie est clinique, sur l’interrogatoire et si possible la visualisation du saignement. En cas de doute : examen ORL (rhinoscopie, nasofibroscopie) pour éliminer une épistaxis postérieure ou un saignement pharyngolaryngé ; endoscopie digestive haute si suspicion d’hématémèse. L’endoscopie bronchique localise ensuite le saignement.",
    CEP, saisie=vrai_faux("V Le diagnostic est clinique | Le diagnostic repose sur le scanner", "V Une épistaxis postérieure peut simuler une hémoptysie | Une épistaxis postérieure ne simule pas une hémoptysie", "F Une hémoptysie se reconnaît à des débris alimentaires | Des débris alimentaires orientent vers une hématémèse", "F La radiographie suffit à éliminer une hémoptysie | La radiographie ne permet pas d’éliminer une hémoptysie")))
C(Carte("hemo-gravite", "205-03", "signes", "Signes de gravité d’une hémoptysie", "multi", 1,
    "Facteurs de gravité d’une hémoptysie ?",
    ["Abondance, terrain respiratoire, détresse respiratoire, hypotension"],
    ["Asphyxie", "Mortalité"],
    "Gravité",
    "La gravité tient au risque d’asphyxie (inondation alvéolaire) bien plus qu’à l’anémie. Elle est appréciée sur : l’abondance (> 200 mL en une fois ou en 24 heures pour une hémoptysie grave, seuil abaissé chez l’insuffisant respiratoire), le terrain (insuffisance respiratoire chronique, cardiopathie), le retentissement respiratoire (polypnée, désaturation, signes de détresse) et hémodynamique (rare), la persistance du saignement, le mécanisme artériel systémique, les anticoagulants.",
    CEP, saisie=multiple("Volume inférieur à 20 mL", "+Insuffisance respiratoire chronique sévère", "+Désaturation à 85 %", "+Saignement persistant", "Sang rouge aéré", "Toux sèche isolée")))
C(Carte("hemo-gravite-volume", "205-03", "seuils", "Abondance de l’hémoptysie", "slider", 2,
    "Volume définissant une hémoptysie de grande abondance chez un sujet sain, en mL ?",
    ["200 mL"],
    ["En une fois ou en 24 h", "Terrain"],
    "Abondance",
    "Hémoptysie de faible abondance : crachats striés ou moins de 50 mL ; moyenne : 50 à 200 mL ; grande abondance (grave) : plus de 200 mL en une fois ou en 24 heures chez un sujet sain. Chez l’insuffisant respiratoire, un volume beaucoup plus faible peut être grave : le retentissement respiratoire prime sur le volume.",
    CEP, saisie=curseur("Volume", 200, 50, 1000, 50, "mL")))
C(Carte("hemo-urgence", "205-04", "prises-en-charge", "Traitement symptomatique en urgence", "multi", 1,
    "Mesures immédiates devant une hémoptysie de grande abondance ?",
    ["Oxygène, décubitus latéral côté saignant, voie veineuse, terlipressine, réanimation"],
    ["Protéger le poumon sain", "Embolisation"],
    "Urgence",
    "Hémoptysie grave : hospitalisation en réanimation ou soins intensifs, oxygénothérapie, position en décubitus latéral du côté qui saigne (pour protéger le poumon sain), voie veineuse, arrêt des anticoagulants et antiagrégants avec correction si besoin, bilan sanguin et groupe, vasoconstricteur intraveineux (terlipressine) en l’absence de contre-indication (coronaropathie, AOMI, HTA sévère), intubation si détresse (sonde de gros calibre ou sélective), puis artériographie bronchique avec embolisation ou bronchoscopie interventionnelle.",
    SPLF, saisie=multiple("+Oxygénothérapie", "Décubitus dorsal strict", "+Terlipressine intraveineuse", "+Arrêt des anticoagulants", "Décubitus latéral du côté sain", "Antitussif opioïde fort")))
C(Carte("hemo-terlipressine", "205-04", "medicaments", "Terlipressine dans l’hémoptysie", "truefalse", 3,
    "Terlipressine dans l’hémoptysie : vrai ou faux ?",
    ["Vasoconstricteur systémique, contre-indiqué en cas de coronaropathie"],
    ["Artériographie", "ECG"],
    "Terlipressine",
    "La terlipressine, analogue de la vasopressine, réduit le débit des artères bronchiques. Elle est utilisée par voie intraveineuse dans les hémoptysies de moyenne ou grande abondance, en l’absence de contre-indication (cardiopathie ischémique, AOMI, HTA non contrôlée). Elle peut gêner l’artériographie en réduisant le calibre des artères bronchiques : à discuter avec le radiologue interventionnel.",
    SPLF, saisie=vrai_faux("V C’est un vasoconstricteur | C’est un vasodilatateur", "V La coronaropathie est une contre-indication | La coronaropathie n’est pas une contre-indication", "F Elle se donne par voie inhalée | Elle se donne par voie intraveineuse", "V Elle peut gêner l’artériographie bronchique | Elle facilite l’artériographie bronchique")))
C(Carte("hemo-bilan", "205-05", "imagerie", "Bilan initial d’une hémoptysie", "order", 2,
    "Classe le bilan d’une hémoptysie de moyenne abondance, patient stable.",
    ["Biologie, angioscanner thoracique, puis fibroscopie bronchique"],
    ["Angioscanner d’abord", "Localiser"],
    "Bilan",
    "Bilan initial : biologie (hémogramme, hémostase, groupe et RAI, ionogramme, créatinine, gaz du sang si besoin) ; angioscanner thoracique injecté en première intention chez le patient stable (localise le saignement, cause, cartographie des artères bronchiques pour l’embolisation) ; puis fibroscopie bronchique (localisation, visualisation d’une tumeur endobronchique, prélèvements, gestes hémostatiques locaux). Radiographie thoracique seulement si le scanner n’est pas disponible rapidement.",
    CEP, saisie=ordre("Bilan biologique et groupe sanguin", "Angioscanner thoracique injecté", "Fibroscopie bronchique")))
C(Carte("hemo-imagerie", "205-06", "imagerie", "Sémiologie scanographique", "multi", 2,
    "Signes scanographiques utiles dans une hémoptysie ?",
    ["Verre dépoli ou condensation hémorragique localisante, cause, artères bronchiques hypertrophiées"],
    ["Côté du saignement", "Embolisation"],
    "Scanner",
    "L’angioscanner montre : des opacités en verre dépoli ou des condensations alvéolaires liées à l’inondation hémorragique, qui localisent le côté et le lobe du saignement ; la cause (tumeur, excavation tuberculeuse, aspergillome en grelot, bronchectasies, embolie pulmonaire, malformation artérioveineuse) ; des artères bronchiques hypertrophiées et tortueuses, cible de l’embolisation.",
    CEP, saisie=multiple("+Verre dépoli localisé", "+Artères bronchiques hypertrophiées", "+Masse tumorale", "Épanchement péricardique", "Pneumopéritoine", "Calcifications pancréatiques")))
C(Carte("hemo-etiologies", "205-07", "etiologies", "Causes d’hémoptysie", "match", 2,
    "Associe chaque tableau à la cause d’hémoptysie évoquée.",
    ["Fumeur de 60 ans : cancer ; migrant fébrile : tuberculose ; bronchorrhée : DDB ; postopératoire : embolie"],
    ["Aspergillome", "Cryptogénique"],
    "Étiologies",
    "Principales causes : cancer bronchopulmonaire (fumeur de plus de 40 ans), tuberculose active ou séquelles (aspergillome dans une cavité séquellaire), dilatations des bronches (bronchorrhée chronique), infections (pneumonie nécrosante, abcès), embolie pulmonaire avec infarctus, œdème pulmonaire (expectoration rosée mousseuse), rétrécissement mitral, hémorragie intra-alvéolaire (vascularites, Goodpasture), malformation artérioveineuse, traumatisme, anticoagulants (révélant souvent une lésion). Hémoptysie cryptogénique dans 10 à 20 % des cas, souvent chez le fumeur.",
    CEP, saisie=appariement(("Fumeur de 62 ans amaigri", "Cancer bronchopulmonaire"), ("Migrant fébrile avec sueurs nocturnes", "Tuberculose"), ("Bronchorrhée purulente chronique", "Dilatations des bronches"), ("Douleur thoracique après une chirurgie de hanche", "Embolie pulmonaire"))))
C(Carte("hemo-strategie", "205-08", "prises-en-charge", "Hiérarchiser selon la gravité", "match", 3,
    "Associe chaque situation d’hémoptysie à la prise en charge adaptée.",
    ["Faible : ambulatoire possible ; moyenne : hospitalisation ; grave : réanimation et embolisation"],
    ["Artériographie", "Chirurgie"],
    "Stratégie",
    "Hémoptysie de faible abondance chez un patient stable : bilan rapide (scanner, fibroscopie) et traitement de la cause, parfois en ambulatoire. Moyenne abondance : hospitalisation, surveillance, terlipressine, scanner puis fibroscopie. Grande abondance ou retentissement : réanimation, protection des voies aériennes, artériographie bronchique avec embolisation (traitement de référence du saignement d’origine systémique) ; chirurgie d’exérèse en dernier recours ou pour une lésion localisée ; traitement étiologique dans tous les cas.",
    SPLF, saisie=appariement(("Crachats striés de sang, patient stable", "Bilan rapide et traitement de la cause"), ("Hémoptysie de 100 mL", "Hospitalisation et surveillance"), ("Hémoptysie de 400 mL avec détresse", "Réanimation et embolisation bronchique"), ("Échec de l’embolisation, lésion localisée", "Chirurgie d’exérèse"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "hemo-def": "edn-205-definition",
    "hemo-differentiel": "edn-205-digestive",
    "hemo-gravite": "edn-205-gravite",
    "hemo-urgence": "edn-205-position",
    "hemo-bilan": "edn-205-angioscanner",
    "hemo-imagerie": "edn-205-depoli",
    "hemo-etiologies": "edn-205-bronchectasies",
    "hemo-strategie": "edn-205-embolisation"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("hemo-v-terrain", "205-03", "complications", "Gravité d’une hémoptysie", "single", 6,
    "Hémoptysie de 50 mL chez un insuffisant respiratoire chronique : gravité ?",
    ["Grave"],
    ["Asphyxie", "Réserve", "Terrain"],
    "Volume et terrain",
    "Gravité d’une hémoptysie : abondance (≥ 200 mL chez le sujet sain, moindre si insuffisance respiratoire), terrain respiratoire, détresse respiratoire, hypotension, récidive. Le risque principal est l’asphyxie, plus que l’anémie.",
    SPLF, saisie=unique("+Grave", "Bénigne", "Négligeable", "Modérée")))
C(Carte("hemo-v-decub", "205-04", "prises-en-charge", "Traitement en urgence de l’hémoptysie", "truefalse", 6,
    "Hémoptysie de grande abondance : vrai ou faux ?",
    ["Côté saignant, oxygène, embolisation"],
    ["Position", "Artère", "Vasoconstricteur"],
    "Protéger le poumon sain",
    "Mesures immédiates : oxygène, décubitus latéral du côté qui saigne, voie veineuse, bilan, terlipressine IV (contre-indiquée en cas de coronaropathie), acide tranexamique, intubation sélective si asphyxie ; artériographie bronchique avec embolisation ; chirurgie rarement.",
    SPLF, saisie=vrai_faux("V On couche le patient sur le côté qui saigne | On couche le patient sur le côté sain",
                           "V L’artériographie bronchique permet l’embolisation | L’artériographie bronchique ne permet pas de traiter",
                           "F La terlipressine est sans risque chez le coronarien | La terlipressine est contre-indiquée chez le coronarien")))
C(Carte("hemo-v-def", "205-01", "signes", "Définition de l’hémoptysie", "single", 6,
    "Sang rouge vif et aéré, rejeté lors d’un effort de toux ?",
    ["Hémoptysie"],
    ["Sous-glottique", "Toux", "Mousseux"],
    "Voies aériennes",
    "Hémoptysie : rejet par la bouche de sang provenant des voies aériennes sous-glottiques, au cours d’un effort de toux, rouge vif, aéré. Diagnostics différentiels : hématémèse (vomissement, sang noir), saignement ORL (épistaxis postérieure), gingivorragie.",
    CEP, saisie=unique("+Hémoptysie", "Hématémèse", "Épistaxis postérieure", "Gingivorragie")))
C(Carte("hemo-w-grav1", "205-03", "signes", "Gravité de l’hémoptysie", "single", 6,
    "Hémoptysie : facteur de gravité lié au terrain ?",
    ["Insuffisance respiratoire chronique"],
    ["Réserve", "Asphyxie", "Comorbidité"],
    "Terrain fragile",
    "Gravité d’une hémoptysie : abondance (> 200 mL sur sujet sain, moins si terrain fragile), retentissement respiratoire (asphyxie) et hémodynamique, terrain (insuffisance respiratoire chronique, troubles de l’hémostase), mécanisme artériel pulmonaire.",
    SPLF, saisie=unique("+Insuffisance respiratoire chronique", "Âge jeune", "Tabagisme sevré", "Asthme léger")))
C(Carte("hemo-w-grav2", "205-03", "seuils", "Gravité de l’hémoptysie", "single", 6,
    "Hémoptysie : risque vital principal ?",
    ["Asphyxie"],
    ["Inondation alvéolaire", "Voies aériennes", "Volume"],
    "Mécanisme du décès",
    "Le danger immédiat d’une hémoptysie grave est l’asphyxie par inondation des voies aériennes, bien avant le choc hémorragique : de faibles volumes peuvent tuer un patient à faible réserve respiratoire.",
    CEP, saisie=unique("+Asphyxie", "Choc hémorragique", "Anémie chronique", "Embolie gazeuse")))
C(Carte("hemo-w-urg", "205-04", "prises-en-charge", "Traitement en urgence", "single", 6,
    "Hémoptysie abondante, côté du saignement connu : position ?",
    ["Décubitus latéral côté saignant"],
    ["Poumon sain", "Protéger", "Gravité"],
    "Protéger le poumon sain",
    "Hémoptysie grave : position en décubitus latéral du côté qui saigne (protège le poumon sain), oxygène, voie veineuse, vasoconstricteur (terlipressine IV) en l’absence de contre-indication, intubation si asphyxie, puis artériographie bronchique pour embolisation.",
    SPLF, saisie=unique("+Décubitus latéral côté saignant", "Décubitus latéral côté sain", "Décubitus dorsal strict", "Trendelenburg")))
C(Carte("hemo-w-def", "205-01", "maladies", "Définition", "single", 6,
    "Hémoptysie : définition ?",
    ["Sang venant des voies sous-glottiques"],
    ["Toux", "Effort", "Aéré"],
    "Origine anatomique",
    "Hémoptysie : rejet de sang par la bouche, au cours d’un effort de toux, provenant des voies aériennes sous-glottiques. Sang rouge vif, aéré, spumeux. Différentiels : épistaxis postérieure, hématémèse, saignement buccal.",
    CEP, saisie=unique("+Sang venant des voies sous-glottiques", "Saignement d’origine nasale", "Vomissement de sang", "Gingivorragie")))
C(Carte("hemo-w-diag1", "205-02", "signes", "Diagnostic positif et différentiel", "single", 6,
    "Argument pour une hématémèse plutôt qu’une hémoptysie ?",
    ["Sang noir avec débris alimentaires"],
    ["Vomissement", "Digestif", "Acide"],
    "Différentiel",
    "Hémoptysie : effort de toux, sang rouge vif aéré, prodromes (chaleur rétrosternale, picotement laryngé), queue de l’hémoptysie. Hématémèse : effort de vomissement, sang noirâtre, débris alimentaires, méléna associé.",
    CEP, saisie=unique("+Sang noir avec débris alimentaires", "Sang aéré spumeux", "Effort de toux", "Picotements laryngés")))
C(Carte("hemo-w-diag2", "205-02", "signes", "Diagnostic positif et différentiel", "single", 6,
    "Crachats striés de sang décroissants après un épisode : nom ?",
    ["Queue de l’hémoptysie"],
    ["Fin", "Expectorations", "Sang noir"],
    "Évolution",
    "La queue de l’hémoptysie correspond aux crachats noirâtres ou striés de sang qui suivent l’épisode, témoignant de l’évacuation du sang résiduel des bronches ; elle confirme l’origine respiratoire.",
    CEP, saisie=unique("+Queue de l’hémoptysie", "Récidive précoce", "Épistaxis postérieure", "Hématémèse retardée")))
C(Carte("hemo-w-hier", "205-08", "prises-en-charge", "Hiérarchisation", "single", 6,
    "Hémoptysie grave d’origine bronchique : traitement hémostatique de référence ?",
    ["Embolisation artérielle bronchique"],
    ["Radiologie interventionnelle", "Artériographie", "Systémique"],
    "Traitement endovasculaire",
    "Hémoptysie grave : prise en charge en réanimation, angioscanner thoracique pour localiser et identifier le mécanisme, embolisation des artères bronchiques (90 % des cas d’origine systémique) ; chirurgie en dernier recours.",
    SPLF, saisie=unique("+Embolisation artérielle bronchique", "Lobectomie d’emblée", "Anticoagulation", "Laser bronchique répété")))
C(Carte("hemo-w-bilan", "205-05", "biologie", "Bilan initial", "single", 6,
    "Hémoptysie : bilan biologique initial ?",
    ["NFS, hémostase, groupe-rhésus"],
    ["Anémie", "Coagulation", "Transfusion"],
    "Bilan de base",
    "Bilan initial : NFS, TP, TCA, plaquettes, groupe-rhésus-RAI, ionogramme, créatinine (avant injection), gaz du sang si gravité. Puis angioscanner thoracique et fibroscopie bronchique selon le contexte.",
    CEP, saisie=unique("+NFS, hémostase, groupe-rhésus", "Lipase, troponine, BNP", "TSH, cortisol, glycémie", "Sérologie VIH")))
C(Carte("hemo-w-img", "205-06", "imagerie", "Imagerie", "single", 6,
    "Hémoptysie : examen d’imagerie de première intention si possible ?",
    ["Angioscanner thoracique"],
    ["Injection", "Localisation", "Artères bronchiques"],
    "Imagerie clé",
    "Angioscanner thoracique : localise le saignement (verre dépoli, condensation), précise la cause (cancer, bronchectasies, aspergillome, tuberculose) et cartographie les artères bronchiques avant embolisation.",
    SPLF, saisie=unique("+Angioscanner thoracique", "Radiographie thoracique de face isolée", "IRM thoracique", "Scintigraphie de ventilation-perfusion")))
C(Carte("hemo-w-etio", "205-07", "etiologies", "Diagnostic étiologique", "single", 6,
    "Fumeur, hémoptysie : cause à éliminer en priorité ?",
    ["Cancer bronchopulmonaire"],
    ["Tabac", "Fibroscopie", "Âge"],
    "Cause principale",
    "Étiologies : cancer bronchopulmonaire (fumeur > 40 ans), bronchectasies, tuberculose (active ou séquelles), aspergillome, infection, embolie pulmonaire, œdème pulmonaire, vascularites. 10-20 % restent cryptogénétiques.",
    CEP, saisie=unique("+Cancer bronchopulmonaire", "Bronchite aiguë", "Asthme", "Cause cryptogénétique")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("hemo-z-gr1", "205-03", "complications", "Risque vital", "truefalse", 5,
    "Hémoptysie grave : vrai ou faux ?",
    ["Vrai"],
    ["Voies aériennes", "Réserve", "Artère"],
    "Gravité",
    "Le danger immédiat d’une hémoptysie grave est l’asphyxie par inondation des voies aériennes, bien avant le choc hémorragique ; de faibles volumes peuvent tuer un patient à faible réserve respiratoire ; le mécanisme est le plus souvent artériel systémique (artères bronchiques).",
    CEP, saisie=vrai_faux("V Le risque immédiat est l’asphyxie | Le risque immédiat est le choc hémorragique",
                          "V Un faible volume peut être grave sur insuffisance respiratoire | Un faible volume est sans danger quel que soit le terrain",
                          "V Le saignement vient surtout des artères bronchiques | Le saignement vient surtout des veines pulmonaires")))
C(Carte("hemo-z-gr2", "205-03", "signes", "Gravité de l’hémoptysie", "single", 5,
    "Hémoptysie : critère de gravité indépendant du volume ?",
    ["Retentissement respiratoire"],
    ["Terrain", "Comorbidité", "Échanges gazeux"],
    "Tolérance",
    "Chez un sujet sain, une hémoptysie de plus de 200 mL en 24 heures est de grande abondance ; chez un insuffisant respiratoire, un volume beaucoup plus faible peut être grave.",
    SPLF, saisie=unique("+Retentissement respiratoire", "Couleur rouge vif du sang", "Toux associée au saignement", "Goût métallique")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("hemo-q-def1", "205-01", "signes", "Queue de l’hémoptysie", "single", 5,
    "Crachats noirâtres dans les jours suivant une hémoptysie : nom ?",
    ["Queue de l’hémoptysie"],
    ["Ancien", "Évolution", "Résidu"],
    "Sémiologie",
    "L’hémoptysie est un rejet par la bouche de sang provenant des voies aériennes sous-glottiques ou du parenchyme pulmonaire, au cours d’un effort de toux ; sang rouge vif, aéré ; elle est suivie classiquement d’une queue de l’hémoptysie (crachats noirâtres de sang plus ancien).",
    CEP, saisie=unique("+Queue de l’hémoptysie", "Récidive d’hémoptysie", "Épistaxis postérieure", "Mélæna")))
C(Carte("hemo-q-def2", "205-01", "signes", "Hémoptysie vs hématémèse", "single", 4,
    "Sang rouge, aéré, émis lors d’un effort de toux : argument pour ?",
    ["Origine sous-glottique"],
    ["Bronches", "Mousseux", "Toux"],
    "Origine",
    "Un sang rouge vif, aéré, émis lors d’un effort de toux plaide pour une origine respiratoire sous-glottique ; un sang noir mêlé d’aliments, rejeté lors de vomissements, pour une hématémèse.",
    SPLF, saisie=unique("+Origine sous-glottique", "Origine digestive haute", "Origine nasale postérieure", "Origine gingivale")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("hemo-g-urg1", "205-04", "medicaments", "Hémoptysie : terlipressine", "single", 6,
    "Hémoptysie massive en attente d’embolisation : vasoconstricteur utilisable ?",
    ["Terlipressine"],
    ["Bronchique", "Vasopressine"],
    "Vasoconstricteur",
    "Hémoptysie grave : oxygène, décubitus latéral côté saignant, terlipressine IV (contre-indiquée si coronaropathie), puis artériographie bronchique avec embolisation ; intubation sélective si asphyxie.",
    CEP, saisie=unique("+Terlipressine", "Noradrénaline", "Dobutamine", "Acide tranexamique")))
C(Carte("hemo-g-dia1", "205-02", "imagerie", "Hémoptysie : examen clé", "single", 5,
    "Hémoptysie, patient stable : examen d’imagerie de première intention ?",
    ["Angioscanner thoracique"],
    ["Localisation", "Cause"],
    "Imagerie",
    "Hémoptysie : angioscanner thoracique en première intention (localise, oriente l’étiologie, cartographie les artères bronchiques), puis fibroscopie bronchique selon le contexte.",
    CEP, saisie=unique("+Angioscanner thoracique", "Radiographie", "IRM thoracique", "Échographie pleurale")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("hemo-b-bil1", "205-05", "imagerie", "Angioscanner et hémoptysie", "single", 4,
    "Hémoptysie : examen d’imagerie de première intention ?",
    ["Angioscanner thoracique"],
    ["Artères bronchiques", "Embolisation"],
    "Imagerie",
    "Angioscanner thoracique : localise le saignement, cherche la cause et cartographie les artères bronchiques pour l’embolisation. Radiographie seulement si le scanner n’est pas disponible rapidement. Fibroscopie : localisation, tumeur endobronchique, gestes hémostatiques locaux. Biologie : NFS, hémostase, groupe, gaz du sang si besoin.",
    SPLF, saisie=unique("+Angioscanner thoracique", "Radiographie thoracique", "Échographie thoracique", "TEP-scanner")))
C(Carte("hemo-b-bil2", "205-05", "imagerie", "Fibroscopie et hémoptysie", "multiple", 5,
    "Hémoptysie : apports de la fibroscopie bronchique ?",
    ["Localiser le saignement", "Voir une tumeur endobronchique", "Gestes hémostatiques locaux"],
    ["Sérum adrénaliné", "Endoscopie"],
    "Apports",
    "La fibroscopie bronchique localise le saignement, visualise une tumeur endobronchique, permet des prélèvements et des gestes hémostatiques locaux (sérum froid, adrénaline, sonde de blocage).",
    CEP, saisie=multiple("+Localiser le saignement", "+Voir une tumeur endobronchique", "+Gestes hémostatiques locaux", "Mesurer la PaO2", "Emboliser les artères bronchiques")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("hemo-n-img1", "205-06", "imagerie", "Hémoptysie au scanner", "match", 5,
    "Hémoptysie : associer image et cause",
    ["Associer"],
    ["Angioscanner", "Lobe"],
    "Imagerie",
    "Le scanner montre des condensations alvéolaires liées à l’inondation hémorragique et localise le lobe du saignement ; causes : cancer, excavation tuberculeuse, aspergillome en grelot (truffe aspergillaire), dilatation des bronches, embolie pulmonaire, malformation artérioveineuse.",
    CEP, saisie=appariement(("Image en grelot", "Aspergillome"), ("Caverne apicale", "Tuberculose"), ("Bronches dilatées", "DDB"), ("Vaisseau nourricier", "Malformation artérioveineuse"))))
C(Carte("hemo-n-img2", "205-06", "imagerie", "Inondation alvéolaire", "single", 5,
    "Hémoptysie : origine des condensations alvéolaires au scanner ?",
    ["Hématies inhalées"],
    ["Inondation", "Localisation"],
    "Mécanisme",
    "Les condensations ou le verre dépoli traduisent l’inondation hémorragique et aident à localiser le lobe du saignement.",
    CEP, saisie=unique("+Hématies inhalées", "Pneumonie bactérienne associée", "Œdème pulmonaire cardiogénique", "Atélectasie par bouchon muqueux")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("hemo-m-pec1", "205-08", "prises-en-charge", "Hémoptysie de grande abondance", "order", 5,
    "Hémoptysie grave : ordre de la prise en charge",
    ["Ordre"],
    ["Bronchique", "Embolisation"],
    "Hiérarchie",
    "Grande abondance : protection des voies aériennes (décubitus latéral côté du saignement, intubation sélective si besoin), oxygène, angioscanner thoracique pour localiser et identifier le mécanisme, puis embolisation artérielle bronchique, traitement de référence du saignement d’origine systémique (90 % des cas d’origine systémique), chirurgie en dernier recours.",
    SPLF, saisie=ordre("Protéger les voies aériennes", "Angioscanner thoracique", "Embolisation bronchique", "Chirurgie si échec")))
C(Carte("hemo-m-pec2", "205-08", "mecanismes", "Origine des hémoptysies", "single", 5,
    "Hémoptysie : origine vasculaire la plus fréquente ?",
    ["Artères bronchiques"],
    ["Systémique", "Haute pression"],
    "Origine",
    "Environ 90 % des hémoptysies sont d’origine systémique (artères bronchiques), d’où l’embolisation artérielle bronchique ; 10 % d’origine pulmonaire.",
    CEP, saisie=unique("+Artères bronchiques", "Artères pulmonaires", "Veines pulmonaires", "Capillaires alvéolaires")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("hemo-r-eti1", "205-07", "etiologies", "Hémoptysie : causes", "match", 5,
    "Associer présentation et cause d’hémoptysie",
    ["Associer"],
    ["Cavité", "Mousseuse"],
    "Étiologies",
    "Principales causes : cancer bronchique, tuberculose, dilatations des bronches, aspergillome dans une cavité séquellaire, embolie pulmonaire, pneumonie nécrosante, OAP (expectoration rosée mousseuse), hémorragie intra-alvéolaire (vascularite) ; hémoptysie cryptogénique dans 10 à 20 % des cas.",
    CEP, saisie=appariement(("Balle fongique dans une cavité", "Aspergillome"), ("Expectoration rosée mousseuse", "OAP"), ("Anémie et infiltrat bilatéral", "Hémorragie intra-alvéolaire"), ("Bronchorrhée chronique", "Dilatations des bronches"))))

# --- couverture 2026-12 (vague 23) ---
C(Carte("hemo-p-def1", "205-01", "signes", "Hémoptysie ou faux semblants", "match", 3,
    "Saignement extériorisé par la bouche et origine : appariez.",
    ["Appariement"],
    ["Sang", "Bouche"],
    "Diagnostic différentiel",
    "Sang rouge aéré, mêlé à des crachats, lors d’un effort de toux : hémoptysie (voies aériennes sous-glottiques, parenchyme pulmonaire). Sang noir mêlé d’aliments lors d’un effort de vomissement : hématémèse. Sang déglutin s’écoulant dans le pharynx : épistaxis postérieure. Crachats noirâtres de sang plus ancien : queue de l’hémoptysie.",
    CEP, saisie=appariement(("Sang aéré lors d’une toux", "Hémoptysie"), ("Sang noir mêlé d’aliments", "Hématémèse"), ("Écoulement dans le pharynx", "Épistaxis postérieure"))))
C(Carte("hemo-p-def2", "205-01", "signes", "Définition de l’hémoptysie", "unique", 3,
    "Hémoptysie : origine du sang ?",
    ["Voies aériennes sous-glottiques"],
    ["Sang", "Toux"],
    "Définition",
    "L’hémoptysie est un rejet de sang provenant des voies aériennes sous-glottiques ou du parenchyme pulmonaire, lors d’un effort de toux ; suivie de crachats noirâtres (queue de l’hémoptysie).",
    CEP, saisie=unique("+Voies aériennes sous-glottiques", "Fosses nasales", "Œsophage", "Cavité buccale")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("hemo-w2-pec1", "205-08", "prises-en-charge", "Hémoptysie grave", "truefalse", 3,
    "Traiter une hémoptysie abondante : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Saignement", "Bronches"],
    "Hiérarchie",
    "Grande abondance : réanimation, décubitus latéral côté du saignement, oxygène, intubation sélective si besoin, vasoconstricteurs (terlipressine). Environ 90 % des hémoptysies sont d’origine systémique (artères bronchiques), 10 % d’origine pulmonaire. L’embolisation artérielle bronchique est le traitement de référence du saignement d’origine systémique ; chirurgie en dernier recours.",
    CEP, saisie=vrai_faux("V Décubitus du côté qui saigne | Décubitus du côté sain", "V Origine bronchique systémique le plus souvent | Origine artérielle pulmonaire le plus souvent", "V Embolisation des artères bronchiques | Fibrinolyse des artères bronchiques")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("hemo-x2-tdm1", "205-06", "imagerie", "Scanner d’une hémoptysie", "truefalse", 2,
    "Hémoptysie, angioscanner : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poumon", "Saignement"],
    "Imagerie",
    "Angioscanner thoracique : condensations alvéolaires ou verre dépoli liés à l’inondation hémorragique, qui aident à localiser le lobe du saignement ; cause (cancer, bronchectasies, tuberculose, aspergillome, embolie pulmonaire) ; artères bronchiques hypertrophiées, cible de l’embolisation.",
    CEP, saisie=vrai_faux("V Localise le lobe du saignement | Sans aide à la localisation", "V Artères bronchiques : cible de l’embolisation | Artères bronchiques : sans rôle", "V Embolie pulmonaire recherchée | Embolie pulmonaire hors sujet")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("hemo-a3-int1", "205-04", "prises-en-charge", "Hémoptysie asphyxiante : intubation", "unique", 3,
    "Hémoptysie massive asphyxiante : geste de protection du poumon sain ?",
    ["Intubation sélective"],
    ["Saignement", "Bronches"],
    "Geste",
    "Hémoptysie grave : oxygène, décubitus latéral côté saignant pour protéger le poumon sain, terlipressine (réduit le débit des artères bronchiques, contre-indiquée si coronaropathie), arrêt des anticoagulants et antiagrégants avec correction si besoin ; intubation sélective (sonde de gros calibre) si asphyxie ; embolisation artérielle bronchique à discuter avec le radiologue interventionnel.",
    CEP, saisie=unique("+Intubation sélective", "Décubitus côté sain", "Aérosol de salbutamol", "Kinésithérapie de drainage")))
C(Carte("hemo-a3-diag1", "205-02", "signes", "Hémoptysie : prodromes", "unique", 2,
    "Hémoptysie : sensation précédant classiquement le saignement ?",
    ["Chatouillement laryngé"],
    ["Toux", "Sang"],
    "Prodrome",
    "Hémoptysie : rejet de sang lors d’un effort de toux, précédé de chatouillement laryngé, sang rouge aéré ; queue de l’hémoptysie : crachats striés de sang qui suivent l’épisode, témoignant de l’évacuation du sang résiduel. Endoscopie digestive haute si suspicion d’hématémèse ; angioscanner thoracique puis fibroscopie bronchique selon le contexte.",
    CEP, saisie=unique("+Chatouillement laryngé", "Nausées et épigastralgies", "Douleur thoracique constrictive", "Céphalée pulsatile")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("hemo-c3-diff1", "205-01", "signes", "Hémoptysie : différentiels", "multiple", 2,
    "Hémoptysie : diagnostics différentiels ?",
    ["Hématémèse", "Épistaxis postérieure", "Saignement gingival"],
    ["Sang", "Bouche"],
    "Différentiels",
    "Hémoptysie : sang extériorisé par la bouche lors d’un effort de toux, venant des voies aériennes sous-glottiques ou du parenchyme pulmonaire, rouge, aéré, suivie de crachats noirâtres (queue de l’hémoptysie) ; diagnostics différentiels : hématémèse, épistaxis postérieure déglutie, saignement buccal ou gingival.",
    CEP, saisie=multiple("+Hématémèse", "+Épistaxis postérieure", "+Saignement gingival", "Hématurie", "Méléna")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("hemo-d3-cau1", "205-07", "etiologies", "Hémoptysie : causes", "multiple", 1,
    "Hémoptysie : causes principales ?",
    ["Cancer bronchopulmonaire", "Dilatation des bronches", "Tuberculose"],
    ["Poumon", "Sang"],
    "Causes",
    "Principales causes d’hémoptysie : cancer bronchopulmonaire (fumeur de plus de 40 ans), tuberculose (évolutive ou séquellaire, aspergillome), dilatations des bronches, embolie pulmonaire, infections (pneumonie), œdème pulmonaire (rétrécissement mitral), vascularites ; cryptogénique dans 10 à 20 % des cas.",
    CEP, saisie=multiple("+Cancer bronchopulmonaire", "+Dilatation des bronches", "+Tuberculose", "Pneumothorax", "Asthme")))
C(Carte("hemo-d3-fib1", "205-05", "imagerie", "Hémoptysie : angioscanner", "multiple", 2,
    "Hémoptysie : apports de l’angioscanner thoracique ?",
    ["Localiser le saignement", "Orienter vers la cause", "Cartographier les artères bronchiques"],
    ["Poumon", "Sang"],
    "Apports",
    "Bilan initial d’une hémoptysie (patient stable) : NFS, hémostase, groupe-rhésus-RAI, créatinine ; angioscanner thoracique en première intention : localise le saignement, oriente vers la cause, cartographie les artères bronchiques avant embolisation ; fibroscopie bronchique ensuite (localisation, cause endobronchique, prélèvements).",
    CEP, saisie=multiple("+Localiser le saignement", "+Orienter vers la cause", "+Cartographier les artères bronchiques", "Arrêter le saignement", "Mesurer la fonction respiratoire")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("hemo-j3-cau1", "205-07", "etiologies", "Hémoptysie : causes", "match", 3,
    "Associer chaque contexte à la cause d’hémoptysie",
    ["Appariement"],
    ["Poumon", "Sang"],
    "Étiologies",
    "Principales causes : cancer bronchique, bronchectasies, tuberculose, aspergillome dans une cavité séquellaire, pneumonie nécrosante, embolie pulmonaire avec infarctus, rétrécissement mitral, malformation artérioveineuse ; cryptogénique dans 10 à 20 % des cas (tabac, révélant souvent une lésion plus tard).",
    CEP, saisie=appariement(("Cavité séquellaire de tuberculose", "Aspergillome"), ("Douleur pleurale et dyspnée brutales", "Embolie pulmonaire avec infarctus"), ("Dyspnée et souffle diastolique", "Rétrécissement mitral"), ("Épistaxis et télangiectasies", "Malformation artérioveineuse"))))

# --- couverture 2026-12 (vague 50) ---
C(Carte("hemo-r3-emb1", "205-04", "prises-en-charge", "Hémoptysie grave : traitement", "unique", 2,
    "Hémoptysie grave : traitement de référence pour tarir le saignement ?",
    ["Embolisation des artères bronchiques"],
    ["Bronches", "Saignement"],
    "Hémostase",
    "Hémoptysie grave : décubitus latéral du côté qui saigne pour protéger le poumon sain, oxygène, intubation avec sonde de gros calibre si asphyxie, terlipressine qui réduit le débit des artères bronchiques, arrêt des anticoagulants et antiagrégants avec correction si besoin ; embolisation des artères bronchiques en urgence (traitement de référence) ; chirurgie en dernier recours.",
    CEP, saisie=unique("+Embolisation des artères bronchiques", "Lobectomie chirurgicale en urgence d’emblée", "Fibrinolyse", "Héparine")))
C(Carte("hemo-r3-fib1", "205-02", "imagerie", "Hémoptysie : fibroscopie", "unique", 2,
    "Hémoptysie : intérêt principal de la fibroscopie bronchique ?",
    ["Localiser le saignement"],
    ["Bronches", "Endoscopie"],
    "Fibroscopie",
    "Diagnostic d’hémoptysie : rejet de sang rouge aéré lors d’un effort de toux, précédé de chatouillement laryngé, suivi d’une queue de l’hémoptysie (crachats striés de sang qui suivent l’épisode, témoignant de l’évacuation du sang résiduel des bronches) ; angioscanner thoracique en première intention ; l’endoscopie bronchique localise ensuite le saignement et permet des prélèvements ; endoscopie digestive haute si suspicion d’hématémèse.",
    CEP, saisie=unique("+Localiser le saignement", "Dépister un reflux gastro-œsophagien", "Mesurer la pression pulmonaire", "Évaluer la fonction rénale")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-205-01", "205-02", "signes", "Hémoptysie", "unique", 5,
    "Sang rouge vif, aéré, mousseux émis en toussant : origine ?",
    ["Voies respiratoires"],
    ["pH alcalin", "Chatouillement laryngé"],
    "Sémiologie",
    "Hémoptysie : toux, sang aéré ; hématémèse : vomissement, sang noir, débris alimentaires.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Voies respiratoires", "Estomac", "Pharynx postérieur", "Dents")))
C(Carte("v70-205-02", "205-02", "imagerie", "Hémoptysie", "unique", 5,
    "Hémoptysie, scanner normal, fumeur : quel examen ensuite ?",
    ["Endoscopie bronchique"],
    ["Cancer proximal", "Biopsies"],
    "Exploration",
    "Fibroscopie si facteur de risque de cancer ou récidive, même avec scanner normal.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Endoscopie bronchique", "IRM", "Scintigraphie osseuse", "Échographie")))
C(Carte("v70-205-03", "205-02", "maladies", "Hémoptysie", "unique", 5,
    "Sang craché au réveil, nez bouché : diagnostic différentiel ?",
    ["Épistaxis postérieure"],
    ["Examen ORL", "Écoulement pharyngé"],
    "Repère",
    "Regarder pharynx et fosses nasales avant de conclure à une hémoptysie.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Épistaxis postérieure", "Varices œsophagiennes", "Embolie", "Cancer du poumon")))
C(Carte("v70-205-04", "205-02", "biologie", "Hémoptysie", "unique", 5,
    "Hémoptysie et insuffisance rénale aiguë : quels anticorps doser ?",
    ["ANCA et anti-MBG"],
    ["Hémorragie alvéolaire", "Urgence"],
    "Biologie",
    "Syndrome pneumo-rénal : ANCA, anti-membrane basale glomérulaire, AAN.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+ANCA et anti-MBG", "Anti-CCP", "Anti-TPO", "Anti-SSA")))
C(Carte("v70-205-05", "205-03", "signes", "Hémoptysie", "unique", 5,
    "Quantifier une hémoptysie : unités pratiques ?",
    ["Crachats, cuillère, verre"],
    ["5 mL, 10 mL, 100-200 mL", "Échelle visuelle"],
    "Sémiologie",
    "Cuillère à soupe 10-15 mL, verre 150-200 mL : estimer le volume cumulé.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Crachats, cuillère, verre", "Litres et pintes", "Poids du mouchoir", "Toux, crachats, sifflements")))
C(Carte("v70-205-06", "205-03", "complications", "Hémoptysie", "unique", 5,
    "Hémoptysie abondante : pourquoi si peu de choc hémorragique ?",
    ["L’asphyxie tue avant"],
    ["150 mL d’espace mort", "Inondation"],
    "Complication",
    "L’espace mort fait 150 mL : l’inondation bronchique tue avant la spoliation.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+L’asphyxie tue avant", "Sang peu coloré", "Coagulation rapide", "Vaisseaux absents")))
C(Carte("v70-205-07", "205-03", "signes", "Hémoptysie", "unique", 5,
    "Hémoptysie minime annonçant une rupture dans un cancer : terme ?",
    ["Sentinelle"],
    ["Faux anévrisme", "Embolisation"],
    "Sémiologie",
    "Une petite hémoptysie peut précéder une rupture d’artère pulmonaire dans un cancer excavé.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Sentinelle", "Terminale", "Résiduelle", "Factice")))
C(Carte("v70-205-08", "205-03", "sante-publique", "Hémoptysie", "unique", 5,
    "Hémoptysie minime chez un patient stable : où l’explorer ?",
    ["En externe, rapidement"],
    ["Pas de gravité", "Scanner"],
    "Santé publique",
    "Volume minime, pas de terrain : scanner et avis rapides sans hospitalisation d’urgence.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+En externe, rapidement", "En réanimation, aussitôt", "Aucun bilan", "Bloc opératoire")))
C(Carte("v70-205-09", "205-04", "medicaments", "Hémoptysie", "unique", 5,
    "Hémoptysie menaçante : traitement inhalé en attente ?",
    ["Acide tranexamique"],
    ["Nébulisation", "Antifibrinolytique"],
    "Repère",
    "L’acide tranexamique nébulisé réduit le saignement des hémoptysies non massives.",
    ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr"), saisie=unique("+Acide tranexamique", "Salbutamol", "Corticoïde", "Héparine nébulisée")))
C(Carte("v70-205-10", "205-04", "prises-en-charge", "Hémoptysie", "unique", 5,
    "Hémoptysie grave d’origine artérielle pulmonaire : geste ?",
    ["Vaso-occlusion endovasculaire"],
    ["Faux anévrisme", "Tuberculose, cancer"],
    "Prise en charge",
    "Origine bronchique (90 %) : embolisation systémique ; pulmonaire : occlusion de l’artère pulmonaire.",
    ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr"), saisie=unique("+Vaso-occlusion endovasculaire", "Embolisation bronchique", "Transfusion seule", "Cobaltothérapie")))
C(Carte("v70-205-11", "205-04", "complications", "Hémoptysie", "unique", 5,
    "Embolisation bronchique : complication neurologique redoutée ?",
    ["Paraplégie"],
    ["Artère d’Adamkiewicz", "Moelle"],
    "Repère",
    "Une artère spinale antérieure peut naître du tronc bronchique : repérage indispensable.",
    ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr"), saisie=unique("+Paraplégie", "Cécité", "Surdité", "Paralysie faciale")))
C(Carte("v70-205-12", "205-04", "prises-en-charge", "Hémoptysie", "unique", 5,
    "Hémoptysie grave : premier geste au lit du patient ?",
    ["Oxygène et libération des voies"],
    ["Scope, voie veineuse", "Position"],
    "Prise en charge",
    "Oxygéner, aspirer, deux voies veineuses, décubitus côté saignant, appeler la réanimation.",
    ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr"), saisie=unique("+Oxygène et libération des voies", "Allonger côté sain", "Antitussif opiacé", "Fibroscopie bronchique immédiate")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-205-13", "205-03", "signes", "Hémoptysie", "unique", 4,
    "Hémoptysie : à partir de quel volume en 24 h est-elle grave ?",
    ["200 mL"],
    ["Un verre", "Moins si insuffisant respiratoire"],
    "Seuil",
    "> 200 mL en 24 h, ou 50 mL chez l’insuffisant respiratoire.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+200 mL", "5 mL", "20 mL", "2 000 mL")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-205-14", "205-04", "mecanismes", "Hémoptysie", "unique", 6,
    "Hémoptysie : quelle circulation saigne le plus souvent ?",
    ["Artères bronchiques"],
    ["Pression systémique", "90 % des cas"],
    "Mécanisme",
    "D’où l’embolisation bronchique ; l’artère pulmonaire ne compte que pour 5 %.",
    ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr"), saisie=unique("+Artères bronchiques", "Artères pulmonaires", "Veines pulmonaires", "Artères œsophagiennes")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-205-15", "205-01", "etiologies", "Hémoptysie", "unique", 6,
    "France : quelle première cause d’hémoptysie chez le fumeur ?",
    ["Cancer bronchique"],
    ["Scanner et endoscopie", "Même minime"],
    "Étiologie",
    "Bronchectasies et tuberculose viennent ensuite.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Cancer bronchique", "Tuberculose", "Paludisme", "Mucoviscidose")))
C(Carte("v70-205-16", "205-02", "etiologies", "Hémoptysie", "unique", 7,
    "Hémoptysie, dyspnée d’effort, roulement diastolique : quelle cause cardiaque ?",
    ["Rétrécissement mitral"],
    ["Fibrillation atriale", "Rhumatisme articulaire ancien"],
    "Étiologie",
    "L’hypertension veineuse pulmonaire rompt de petites veines.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Rétrécissement mitral", "Insuffisance aortique", "Péricardite", "Sténose pulmonaire")))
C(Carte("v70-205-17", "205-02", "etiologies", "Hémoptysie", "unique", 7,
    "Cavité ancienne de tuberculose avec « grelot » : quelle cause d’hémoptysie ?",
    ["Aspergillome"],
    ["Croissant gazeux", "Sérologie fongique"],
    "Étiologie",
    "Chirurgie ou embolisation si saignement grave.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Aspergillome", "Carcinoïde", "Sarcoïdose", "Kyste hydatique")))
C(Carte("v70-205-18", "205-03", "biologie", "Hémoptysie", "unique", 6,
    "Hémoptysie grave : quel examen biologique avant une transfusion ?",
    ["Groupage et RAI"],
    ["Hémostase et NFS avec", "Deux déterminations"],
    "Exploration",
    "L’hémoglobine initiale peut être rassurante à tort.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Groupage et RAI", "Ferritine", "TSH", "Uricémie")))
C(Carte("v70-205-19", "205-04", "prises-en-charge", "Hémoptysie", "unique", 7,
    "Embolisation bronchique échouée, saignement localisé : quel recours ?",
    ["Chirurgie d’exérèse"],
    ["Lobectomie", "Après contrôle si possible"],
    "Prise en charge",
    "À froid, la mortalité est bien moindre.",
    ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr"), saisie=unique("+Chirurgie d’exérèse", "Radiothérapie", "Corticoïde", "Chimiothérapie")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-205-20", "205-03", "etiologies", "Hémoptysie", "unique", 7,
    "Hémoptysie : quelle prise médicamenteuse chercher en urgence ?",
    ["Anticoagulant ou antiagrégant"],
    ["Antagonisation à discuter", "Interrogatoire"],
    "Étiologie",
    "Réversion selon la gravité.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Anticoagulant ou antiagrégant", "Antihistaminique ou antitussif", "Bronchodilatateur ou corticoïde", "Statine ou fibrate")))
C(Carte("v70-205-21", "205-03", "signes", "Hémoptysie", "unique", 7,
    "Hémoptysie : quelle maladie vasculaire du sommet fait craindre une rupture cataclysmique ?",
    ["Anévrisme de Rasmussen"],
    ["Paroi d’une caverne", "Tuberculose"],
    "Sémiologie",
    "Faux anévrisme d’une branche pulmonaire.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Anévrisme de Rasmussen", "Malformation d’Ebstein", "Angiome de Sturge", "Varice de Mallory")))
C(Carte("v70-205-22", "205-04", "sante-publique", "Hémoptysie", "unique", 6,
    "Hémoptysie grave : dans quelle unité admettre le patient ?",
    ["Réanimation ou soins intensifs"],
    ["Voie veineuse large", "Équipe d’embolisation sur place"],
    "Santé publique",
    "Transport médicalisé.",
    ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr"), saisie=unique("+Réanimation ou soins intensifs", "Médecine polyvalente", "Service de soins palliatifs", "Chirurgie ambulatoire")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-205-23", "205-01", "signes", "Hémoptysie", "unique", 7,
    "Sang rejeté : quel pH oriente vers une origine bronchique ?",
    ["Alcalin"],
    ["Sang mousseux", "Pas de débris alimentaires"],
    "Sémiologie",
    "Hématémèse : acide.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Alcalin", "Acide", "Neutre strict", "Variable")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-205-24", "205-06", "imagerie", "Hémoptysie", "unique", 7,
    "Image en grelot dans une caverne : que voit-on bouger ?",
    ["Truffe aspergillaire"],
    ["Croissant clair", "Ancienne tuberculose"],
    "Imagerie",
    "Hémoptysies parfois massives.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Truffe aspergillaire", "Calcul", "Caillot artériel", "Hydatide vivante")))
C(Carte("v70-205-25", "205-07", "maladies", "Hémoptysie", "unique", 7,
    "Hémoptysie, anémie et infiltrats bilatéraux : quel diagnostic ?",
    ["Hémorragie intra-alvéolaire"],
    ["Lavage rosé, sidérophages", "Vascularite"],
    "Repère",
    "DLCO augmentée.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Hémorragie intra-alvéolaire", "Bronchite", "Abcès", "Pleurésie")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-205-26", "205-02", "signes", "Hémoptysie", "unique", 7,
    "Crachat rosé et mousseux, dyspnée couchée : de quoi s’agit-il ?",
    ["OAP"],
    ["Transsudat hémorragique", "Diurétique efficace"],
    "Sémiologie",
    "Ce n’est pas une hémoptysie vraie.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+OAP", "Tuberculose", "Aspergillome", "Bronchectasies")))
C(Carte("v71-205-01", "205-04", "prises-en-charge", "Position du malade qui saigne", "unique", 4,
    "Hémoptysie abondante d’un côté connu : comment coucher le patient ?",
    ["Sur le côté qui saigne"],
    ["Protéger l’autre poumon", "Voies aériennes"],
    "Position",
    "Le sang resterait sinon dans le bon poumon et l’asphyxierait.",
    ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr"), saisie=unique("+Sur le côté qui saigne", "Sur le côté sain", "Sur le ventre", "Assis penché en arrière")))
C(Carte("v71-205-02", "205-04", "prises-en-charge", "Un seul poumon", "unique", 8,
    "Hémoptysie qui asphyxie : comment isoler le poumon sain ?",
    ["Intubation sélective"],
    ["Sonde à double lumière", "Bloqueur bronchique"],
    "Geste",
    "On gagne du temps avant l’embolisation ou la chirurgie.",
    ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr"), saisie=unique("+Intubation sélective", "Trachéotomie", "Drain thoracique", "Masque laryngé")))
C(Carte("v71-205-03", "205-04", "medicaments", "Aérosol qui coagule", "unique", 7,
    "Quel antifibrinolytique nébulise-t-on dans une hémoptysie ?",
    ["Acide tranexamique"],
    ["En attendant l’embolisation", "Voie IV aussi"],
    "Médicament",
    "La terlipressine est une autre option, hors coronaropathie.",
    ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr"), saisie=unique("+Acide tranexamique", "Vitamine K", "Protamine", "Desmopressine")))
C(Carte("v71-205-04", "205-04", "complications", "Moelle et embolisation", "unique", 8,
    "Pourquoi repérer l’artère d’Adamkiewicz avant d’emboliser une bronche ?",
    ["Risque de paraplégie"],
    ["Artère de la moelle", "Moins de 1 %"],
    "Raison",
    "L’artériographie la cherche avant toute embolisation bronchique.",
    ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr"), saisie=unique("+Risque de paraplégie", "Risque d’aphasie", "Risque de cécité", "Risque d’épilepsie")))
C(Carte("v71-205-05", "205-04", "prises-en-charge", "Premier geste", "unique", 3,
    "Que fait-on dès l’arrivée auprès d’un patient qui crache beaucoup de sang ?",
    ["Oxygène, voies aériennes libres"],
    ["Asphyxie avant l’anémie", "Voie veineuse"],
    "Geste",
    "On meurt noyé plus que saigné.",
    ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr"), saisie=unique("+Oxygène, voies aériennes libres", "Fibroscopie gastrique", "Gaz du sang puis attente", "Antitussif opiacé")))
C(Carte("v71-205-06", "205-04", "prises-en-charge", "Lieu de soins", "unique", 3,
    "Où hospitaliser une hémoptysie grave ?",
    ["Réanimation"],
    ["Asphyxie à tout moment", "Près de la radiologie interventionnelle"],
    "Lieu",
    "Volume, terrain respiratoire et oxygène requis jugent la gravité.",
    ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr"), saisie=unique("+Réanimation", "Hôpital de jour", "Médecine générale", "Soins de suite")))
C(Carte("v71-205-07", "205-01", "biologie", "pH du sang rejeté", "unique", 6,
    "Quel pH a le sang venu des bronches ?",
    ["Alcalin"],
    ["Rouge vif, mousseux", "Estomac acide"],
    "pH",
    "Le sang de l’estomac est noirâtre, acide et mêlé d’aliments.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Alcalin", "Acide", "Neutre à la seconde", "Très acide")))
C(Carte("v71-205-08", "205-01", "maladies", "Crachat à ne pas banaliser", "unique", 4,
    "Hémoptysie minime du fumeur : quelle maladie éliminer par scanner et fibroscopie ?",
    ["Cancer bronchique"],
    ["Après 40 ans", "Même un seul épisode"],
    "Maladie",
    "Un saignement discret peut être le premier signe d’une tumeur.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Cancer bronchique", "Asthme", "Pneumothorax", "Pleurésie")))
C(Carte("v71-205-09", "205-04", "prises-en-charge", "Grelot qui saigne", "unique", 7,
    "Aspergillome responsable d’hémoptysies : quel traitement définitif ?",
    ["Chirurgie d’exérèse"],
    ["Fonction respiratoire suffisante", "Embolisation en attente"],
    "Traitement",
    "La lobectomie supprime la cavité et le champignon.",
    ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr"), saisie=unique("+Chirurgie d’exérèse", "Radiothérapie", "Corticothérapie", "Antibiothérapie")))
C(Carte("v71-205-10", "205-06", "imagerie", "Trouver le saignement", "unique", 3,
    "Crachats sanglants d’un patient stable : quel scanner localise la source ?",
    ["Angioscanner thoracique"],
    ["Artères bronchiques visibles", "Avant l’embolisation"],
    "Examen",
    "Il guide le radiologue interventionnel.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Angioscanner thoracique", "Scanner sans injection", "TEP-scanner corps entier", "Scanner haute résolution expiratoire")))
C(Carte("v71-205-11", "205-06", "imagerie", "Des plages denses trompeuses", "unique", 5,
    "Hémoptysie : que contiennent les alvéoles opaques loin du saignement ?",
    ["Sang inhalé"],
    ["Localisation trompeuse", "Régression en quelques jours"],
    "Contenu",
    "Elles ne désignent pas forcément le côté qui saigne.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Sang inhalé", "Pus épais", "Liquide de transsudat", "Cellules tumorales")))
C(Carte("v71-205-12", "205-06", "imagerie", "Une boule dans une cavité", "unique", 4,
    "Ancienne caverne tuberculeuse et hémoptysie : quelle masse mobile y loge ?",
    ["Truffe aspergillaire"],
    ["Croissant gazeux", "Change avec la position"],
    "Masse",
    "L’embolisation est souvent un traitement d’attente.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Truffe aspergillaire", "Kyste hydatique", "Caillot calcifié", "Métastase nécrosée")))
C(Carte("v71-205-13", "205-03", "complications", "Peu de sang, mauvais poumon", "unique", 2,
    "Hémoptysie minime avec hypoxémie profonde : comment la classer ?",
    ["Grave"],
    ["Le terrain compte autant que le volume", "Réanimation possible"],
    "Classement",
    "Le retentissement respiratoire prime sur le volume.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Grave", "Bénigne", "Négligeable", "Physiologique")))
C(Carte("v71-205-14", "205-03", "signes", "Mesurer sans éprouvette", "unique", 3,
    "Volume de sang émis en toussant : quels repères pratiques proposer ?",
    ["Crachats, cuillère, verre"],
    ["Le patient surestime souvent", "Sur 24 heures"],
    "Repères",
    "Un verre plein fait environ 200 mL.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Crachats, cuillère, verre", "Litres, pintes, gallons", "Gouttes, taches, traces", "Seau, bassine, bouteille")))
C(Carte("v71-205-15", "205-03", "complications", "Le petit saignement d’avant", "unique", 3,
    "Fistule trachéo-artérielle : quel adjectif pour le petit saignement précurseur ?",
    ["Sentinelle"],
    ["Quelques heures avant", "Trachéotomisé"],
    "Adjectif",
    "Une hémorragie massive peut suivre en quelques heures.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Sentinelle", "Résiduelle", "Fonctionnelle", "Occulte et chronique")))
C(Carte("v71-205-16", "205-03", "biologie", "Avant l’embolisation", "unique", 2,
    "Embolisation bronchique urgente : quel bilan de sang réserver aux culots ?",
    ["Groupage et RAI"],
    ["Deux déterminations", "Sang iso-groupe"],
    "Bilan",
    "Coagulation et numération complètent ce bilan.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Groupage et RAI", "Ferritine et transferrine", "Bilan hépatique complet", "D-dimères et fibrinogène")))
C(Carte("v71-205-17", "205-03", "medicaments", "Sur l’ordonnance du cardiologue", "unique", 2,
    "Hémoptysie : quel traitement en cours majore le saignement ?",
    ["Anticoagulant ou antiagrégant"],
    ["Antagonisation parfois nécessaire", "Ordonnance à lire"],
    "Traitement",
    "Il aggrave un saignement mais n’en est pas la cause unique.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Anticoagulant ou antiagrégant", "Bêta-2 mimétique ou corticoïde inhalé", "Statine ou fibrate", "Diurétique ou laxatif")))
C(Carte("v71-205-18", "205-03", "maladies", "Dans la paroi d’une caverne", "unique", 3,
    "Caverne tuberculeuse : quelle lésion artérielle peut se rompre ?",
    ["Anévrisme de Rasmussen"],
    ["Artère pulmonaire érodée", "Hémoptysie massive"],
    "Lésion",
    "Il siège sur une branche de l’artère pulmonaire.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Anévrisme de Rasmussen", "Fistule de Blalock", "Angiome de Kaposi", "Anévrisme de Charcot-Bouchard")))
C(Carte("v71-205-19", "205-03", "prises-en-charge", "Pas de lit nécessaire", "unique", 2,
    "Crachat strié de sang, état stable : quelle organisation du bilan ?",
    ["En externe, rapidement"],
    ["Scanner et fibroscopie", "Quelques jours"],
    "Organisation",
    "Le scanner et la fibroscopie se font en quelques jours.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+En externe, rapidement", "En réanimation, immédiatement", "En externe, dans six mois", "Au bloc, le soir même")))
C(Carte("v71-205-20", "205-07", "maladies", "Du sang plein les alvéoles", "unique", 2,
    "Opacités diffuses, hémoglobine tombée à 7, crachats rouges : quel tableau ?",
    ["Hémorragie intra-alvéolaire"],
    ["LBA rosé, sidérophages", "Anti-MBG et ANCA"],
    "Diagnostic",
    "Le lavage alvéolaire montre des sidérophages.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Hémorragie intra-alvéolaire", "Œdème aigu lésionnel", "Pneumopathie à éosinophiles", "Embolie graisseuse")))
C(Carte("v71-205-21", "205-02", "imagerie", "Voir les artères bronchiques", "unique", 1,
    "Saignement bronchique modéré : quelle imagerie montre lésion et artère responsable ?",
    ["Angioscanner thoracique"],
    ["Temps artériel", "Prépare l’embolisation"],
    "Imagerie",
    "Il guide aussi le radiologue interventionnel.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Angioscanner thoracique", "Radiographie de profil", "Échographie cardiaque", "IRM du médiastin")))
C(Carte("v71-205-22", "205-02", "signes", "Ça gratte juste avant", "unique", 1,
    "Prodrome typique d’un saignement bronchique, au contraire d’une hématémèse : lequel ?",
    ["Chatouillement laryngé"],
    ["Chaleur rétrosternale", "Goût métallique"],
    "Prodrome",
    "Une nausée oriente plutôt vers l’estomac.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Chatouillement laryngé", "Nausée", "Crampe épigastrique", "Vertige")))
C(Carte("v71-205-23", "205-02", "imagerie", "Trouver de quel côté ça vient", "unique", 2,
    "Fibroscopie pendant une hémoptysie : quelle information est attendue avant tout ?",
    ["Localiser le saignement"],
    ["Avant embolisation", "Adrénaline locale possible"],
    "Information",
    "Elle permet aussi des gestes hémostatiques locaux.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Localiser le saignement", "Mesurer la capacité pulmonaire", "Doser les gaz du sang", "Dater la lésion")))
C(Carte("v71-205-24", "205-02", "signes", "Rouge vif et plein de bulles", "unique", 1,
    "Sang mêlé d’air rejeté par la toux : de quel appareil provient-il ?",
    ["Voies respiratoires"],
    ["Rouge et spumeux", "pH alcalin"],
    "Origine",
    "Le sang digestif est noirâtre et mêlé d’aliments.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Voies respiratoires", "Estomac", "Fosses nasales", "Œsophage")))
C(Carte("v71-205-25", "205-02", "signes", "Du rouge vers le brun", "unique", 2,
    "Saignement bronchique arrêté : comment nomme-t-on les crachats foncés des jours suivants ?",
    ["Queue de l’hémoptysie"],
    ["De moins en moins abondants", "Argument contre une hématémèse"],
    "Nom",
    "Elle dure quelques jours et aide au diagnostic.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Queue de l’hémoptysie", "Vomique", "Récidive précoce", "Expectoration rouillée")))
C(Carte("v71-205-26", "205-02", "imagerie", "Voir la muqueuse de l’intérieur", "unique", 2,
    "Angioscanner muet chez un fumeur qui saigne : quel examen voit la muqueuse ?",
    ["Endoscopie bronchique"],
    ["Anesthésie locale", "Prélèvements possibles"],
    "Examen",
    "Une petite tumeur proximale peut échapper au scanner.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Endoscopie bronchique", "Tomographie par émission de positons", "Bronchographie", "Spirométrie")))
C(Carte("v71-205-27", "205-02", "signes", "Le faux ami du nez", "unique", 2,
    "Quel saignement ORL peut se faire passer pour une hémoptysie ?",
    ["Épistaxis postérieure"],
    ["Écoulement le long du pharynx", "Rhinoscopie utile"],
    "Saignement",
    "Le sang coule dans la gorge puis il est recraché.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Épistaxis postérieure", "Otorragie", "Hémotympan", "Hématome du pavillon auriculaire")))
C(Carte("v71-205-28", "205-02", "biologie", "Poumon et rein qui saignent", "unique", 3,
    "Syndrome pneumo-rénal : quelles sérologies auto-immunes demander le jour même ?",
    ["ANCA et anti-MBG"],
    ["Vascularite ou Goodpasture", "Résultat urgent"],
    "Sérologies",
    "Le résultat décide des échanges plasmatiques.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+ANCA et anti-MBG", "Facteur rhumatoïde et anti-CCP", "Anti-TPO et anti-TG", "Anti-transglutaminase et anti-gliadine")))
C(Carte("v71-205-29", "205-02", "etiologies", "L’oreillette gauche pousse en amont", "unique", 2,
    "Quelle valvulopathie fait cracher du sang par hyperpression veineuse pulmonaire ?",
    ["Rétrécissement mitral"],
    ["Fibrillation atriale fréquente", "Séquelle de rhumatisme articulaire"],
    "Valvulopathie",
    "Les veines bronchiques dilatées se rompent.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Rétrécissement mitral", "Rétrécissement aortique", "Insuffisance tricuspidienne", "Sténose pulmonaire congénitale")))
C(Carte("v71-205-30", "205-02", "etiologies", "Une boule dans la caverne", "unique", 2,
    "Quelle boule fongique colonise une ancienne caverne tuberculeuse ?",
    ["Aspergillome"],
    ["Croissant gazeux", "Mobile au changement de position"],
    "Lésion",
    "Le saignement vient des artères bronchiques de la paroi.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Aspergillome", "Cryptococcome", "Histoplasmome", "Mucormycose rhinocérébrale")))
C(Carte("v71-205-31", "205-01", "signes", "Ni le poumon ni l’estomac", "unique", 2,
    "Sang dans le crachoir au réveil, sans toux : quelle origine buccale ?",
    ["Un saignement gingival"],
    ["Brossage", "Salive teintée"],
    "Origine",
    "Il fait partie des diagnostics différentiels de l’hémoptysie.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Un saignement gingival", "Un saignement œsophagien", "Un saignement alvéolaire", "Un saignement pleural")))
C(Carte("v71-205-32", "205-01", "signes", "Mousseux et rouge vif", "unique", 1,
    "Quel aspect du sang oriente vers une hémoptysie ?",
    ["Un sang aéré lors d’une toux"],
    ["Rouge vif", "Spumeux"],
    "Aspect",
    "Le sang digestif est plus foncé et suit une nausée.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+Un sang aéré lors d’une toux", "Un sang noir mêlé d’aliments", "Un sang coagulé dans les selles", "Un sang qui coule du nez")))
C(Carte("v71-205-33", "205-04", "medicaments", "Boucher par l’intérieur", "unique", 2,
    "Hémoptysie de grande abondance : quel geste permet l’artériographie bronchique ?",
    ["Une embolisation"],
    ["Radiologue", "Microparticules"],
    "Geste",
    "La terlipressine peut gêner ce geste.",
    ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr"), saisie=unique("+Une embolisation", "Une thrombolyse", "Une angioplastie coronaire", "Une biopsie")))
C(Carte("v71-205-34", "205-04", "medicaments", "Deux stents en 2022", "unique", 2,
    "Terlipressine dans l’hémoptysie : quelle maladie est une contre-indication ?",
    ["Une coronaropathie"],
    ["Vasoconstricteur", "IDM ancien"],
    "Contre-indication",
    "Elle se donne par voie intraveineuse.",
    ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr"), saisie=unique("+Une coronaropathie", "Un asthme léger", "Une arthrose", "Un diabète équilibré")))
C(Carte("v71-205-35", "205-05", "biologie", "Avant l’endoscopie", "unique", 6,
    "Crachats hémoptoïques : que prélever avant l’endoscopie et l’embolisation ?",
    ["NFS, hémostase, groupe-rhésus"],
    ["Transfusion possible", "Geste invasif"],
    "Bilan",
    "Les gaz du sang complètent en cas de gêne respiratoire.",
    ("Collège des enseignants de pneumologie (CEP) · Référentiel, item 205, hémoptysie", "https://cep.splf.fr"), saisie=unique("+NFS, hémostase, groupe-rhésus", "Lipase, CRP, calcémie", "TSH, ferritine, B12", "Cortisol, ACTH, prolactine")))
C(Carte("v71-205-36", "205-08", "prises-en-charge", "Du sang dans les bronches", "unique", 5,
    "Hémoptysie massive : quelle priorité avant toute imagerie ?",
    ["Protéger les voies aériennes"],
    ["Décubitus sur le côté qui saigne", "Terlipressine"],
    "Priorité",
    "L’asphyxie tue avant la spoliation sanguine.",
    ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr"), saisie=unique("+Protéger les voies aériennes", "Transfuser deux culots", "Opérer le lobe", "Obtenir un crachat")))
C(Carte("v71-205-37", "205-04", "prises-en-charge", "Protéger le bon poumon", "unique", 6,
    "Hémoptysie massive venue du poumon droit : comment installer le malade ?",
    ["Décubitus latéral côté saignant"],
    ["Oxygène", "Éviter l’inondation controlatérale"],
    "Position",
    "Le sang reste ainsi du côté malade.",
    ("SPLF · Prise en charge des hémoptysies, recommandations et revue Rev Mal Respir", "https://splf.fr"), saisie=unique("+Décubitus latéral côté saignant", "Décubitus dorsal strict", "Tête en bas", "Décubitus ventral")))
