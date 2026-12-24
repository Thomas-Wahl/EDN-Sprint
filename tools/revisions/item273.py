"""Item 273 · Dysphagie."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CDU = ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org")
ORL = ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, dysphagie oropharyngée et corps étrangers", "https://www.orlfrance.org")

LOT = Lot(items=[273], theme={273: "gastro"}, icone={273: "stomach"}, etiquette={273: "Dysphagie"})
C = LOT.cartes.append

C(Carte("dysph-def", "273-01", "signes", "Définition de la dysphagie", "single", 1,
    "Comment définit-on la dysphagie ?",
    ["Gêne au passage des aliments"],
    ["Déglutition", "Sensation"],
    "Définition",
    "La dysphagie est une sensation de gêne ou d’obstacle à la progression du bol alimentaire, survenant pendant la déglutition, entre la bouche et l’estomac. Elle se distingue de l’odynophagie (douleur à la déglutition), du globus ou « boule » pharyngée (sensation permanente, entre les repas, soulagée par la déglutition), de l’aphagie (impossibilité totale) et de la sitiophobie (refus de manger).",
    CDU, saisie=unique("+Sensation de gêne à la progression du bol alimentaire", "Douleur lors de la déglutition", "Sensation permanente de boule dans la gorge entre les repas", "Refus de s’alimenter")))
C(Carte("dysph-types", "273-02", "signes", "Les deux types de dysphagie", "sort", 1,
    "Classez chaque signe : dysphagie oropharyngée ou œsophagienne ?",
    ["Fausses routes → oropharyngée"],
    ["Haute", "Rétrosternale"],
    "Deux types",
    "Dysphagie oropharyngée (haute) : difficulté à initier la déglutition, survenant dans la seconde, avec fausses routes, toux pendant les repas, régurgitation nasale, voix mouillée, pneumopathies d’inhalation ; causes souvent neurologiques ou ORL. Dysphagie œsophagienne (basse) : sensation de blocage rétrosternal quelques secondes après la déglutition ; causes lésionnelles (cancer, sténose peptique) ou motrices (achalasie).",
    CDU, saisie=tri("Oropharyngée", "Œsophagienne",
        a=["Fausses routes avec toux", "Régurgitation nasale", "Difficulté à initier la déglutition"],
        b=["Blocage rétrosternal", "Survient quelques secondes après la déglutition"])))
C(Carte("dysph-lesionnelle", "273-03", "signes", "Dysphagie lésionnelle ou fonctionnelle", "sort", 2,
    "Classez chaque élément : oriente vers une dysphagie lésionnelle ou motrice ?",
    ["Dysphagie paradoxale → motrice"],
    ["Progressive", "Solides"],
    "Orientation à l’interrogatoire",
    "Dysphagie lésionnelle (organique : cancer, sténose) : d’installation progressive et d’aggravation constante, d’abord aux solides puis aux liquides, avec amaigrissement, terrain alcoolotabagique ou reflux ancien. Dysphagie motrice (non lésionnelle : achalasie, troubles moteurs) : capricieuse, intermittente, parfois paradoxale (plus marquée pour les liquides), avec régurgitations d’aliments non digérés, douleurs thoraciques, évolution longue sans altération de l’état général au début. Toute dysphagie impose une endoscopie.",
    CDU, saisie=tri("Lésionnelle", "Motrice",
        a=["Aggravation progressive des solides vers les liquides", "Amaigrissement rapide", "Terrain alcoolotabagique"],
        b=["Dysphagie paradoxale aux liquides", "Évolution capricieuse et intermittente", "Régurgitations d’aliments non digérés"])))
C(Carte("dysph-fogd", "273-04", "imagerie", "Examen de première intention", "single", 1,
    "Dysphagie œsophagienne : quel examen en première intention ?",
    ["Endoscopie œso-gastro-duodénale avec biopsies"],
    ["Examen direct", "Histologie"],
    "Examen de première intention",
    "Toute dysphagie œsophagienne impose une endoscopie œso-gastro-duodénale (EOGD) en première intention, avec biopsies de toute lésion et biopsies œsophagiennes étagées même si la muqueuse paraît normale (œsophagite à éosinophiles). Elle recherche un cancer, une sténose peptique, une œsophagite, un anneau. Une endoscopie normale oriente vers un trouble moteur (manométrie). En cas de dysphagie haute, l’examen ORL (nasofibroscopie) est le premier temps.",
    CDU, saisie=unique("+Endoscopie œso-gastro-duodénale avec biopsies", "Transit baryté œsophagien", "Manométrie œsophagienne haute résolution", "Scanner thoraco-abdominal")))
C(Carte("dysph-2e-intention", "273-05", "imagerie", "Examens de deuxième intention", "match", 2,
    "Associez chaque examen de seconde intention à son indication.",
    ["Manométrie → endoscopie normale, trouble moteur"],
    ["Manométrie", "Scanner"],
    "Examens de deuxième intention",
    "Manométrie œsophagienne haute résolution : endoscopie normale, suspicion de trouble moteur (achalasie : défaut de relaxation du sphincter inférieur et apéristaltisme). Scanner thoraco-abdominal (TAP) : bilan d’extension d’un cancer de l’œsophage, compression extrinsèque. Écho-endoscopie : bilan locorégional d’une tumeur, compression extrinsèque, pseudo-achalasie. Transit baryté (TOGD) : diverticule de Zenker, sténose complexe, morphologie de l’achalasie. Vidéofluoroscopie de la déglutition : dysphagie oropharyngée.",
    CDU, saisie=appariement(("Manométrie haute résolution", "Endoscopie normale, trouble moteur suspecté"), ("Scanner thoraco-abdomino-pelvien", "Extension d’un cancer de l’œsophage"), ("Transit baryté", "Diverticule de Zenker"), ("Vidéofluoroscopie", "Dysphagie oropharyngée"))))
C(Carte("dysph-etiologies", "273-06", "etiologies", "Étiologies de la dysphagie", "sort", 2,
    "Classez chaque cause : dysphagie lésionnelle ou non lésionnelle ?",
    ["Achalasie → non lésionnelle"],
    ["Cancer", "Motricité"],
    "Étiologies",
    "Lésionnelles tumorales : cancer de l’œsophage (épidermoïde : alcool-tabac ; adénocarcinome : endobrachyœsophage), cancer du cardia, compression extrinsèque (cancer bronchique, adénopathies). Lésionnelles non tumorales : sténose peptique (reflux), œsophagite à éosinophiles (adulte jeune, atopie, impaction alimentaire), œsophagite infectieuse (candida, herpès, CMV chez l’immunodéprimé), caustique, radique, anneau de Schatzki, diverticule de Zenker. Non lésionnelles : achalasie, spasmes et autres troubles moteurs, sclérodermie.",
    CDU, saisie=tri("Lésionnelle", "Non lésionnelle",
        a=["Cancer épidermoïde de l’œsophage", "Sténose peptique", "Œsophagite à éosinophiles"],
        b=["Achalasie", "Spasme œsophagien distal", "Atteinte motrice de la sclérodermie"])))
C(Carte("dysph-orl", "273-07", "etiologies", "Dysphagie oropharyngée : causes et gravité", "multi", 2,
    "Quelles causes de dysphagie oropharyngée faut-il évoquer ?",
    ["AVC, Parkinson, SLA, myasthénie, cancer ORL"],
    ["Neurologique", "Fausses routes"],
    "Causes pharyngolaryngées",
    "Causes : neurologiques (AVC, surtout du tronc cérébral, maladie de Parkinson, sclérose latérale amyotrophique, sclérose en plaques, myasthénie, myopathies), tumorales (cancer de l’oropharynx, de l’hypopharynx, du larynx : rechercher otalgie réflexe, dysphonie, adénopathie cervicale chez un alcoolo-tabagique), diverticule de Zenker (sujet âgé, régurgitations, halitose), presbyphagie, iatrogénie (radiothérapie, neuroleptiques). Gravité : pneumopathies d’inhalation, dénutrition, déshydratation, asphyxie. Évaluation par nasofibroscopie et essais alimentaires, adaptation des textures.",
    ORL, saisie=multiple("+AVC du tronc cérébral", "+Sclérose latérale amyotrophique", "+Cancer de l’hypopharynx", "+Diverticule de Zenker", "Achalasie", "Sténose peptique du bas œsophage")))
C(Carte("dysph-corps-etranger", "273-08", "imagerie", "Corps étranger pharyngo-œsophagien", "multi", 2,
    "Pièce de monnaie radio-opaque bloquée dans l’œsophage d’un enfant : que retenir ?",
    ["Radiographie face et profil, extraction endoscopique"],
    ["Objet à risque de brûlure", "Siège habituel"],
    "Corps étranger",
    "Un corps étranger œsophagien se bloque surtout au niveau des rétrécissements physiologiques, en particulier la bouche de l’œsophage (C6). Une pièce de monnaie radio-opaque apparaît de face sous forme d’un disque arrondi en regard de l’œsophage cervical, et de profil sous forme d’une ligne. Une pile bouton se distingue par un double contour (halo) de face : extraction endoscopique en extrême urgence (brûlure caustique en quelques heures). Ne pas faire vomir, ne pas donner à boire, endoscopie rapide ; les corps étrangers radiotransparents (arête, os) nécessitent parfois un scanner.",
    ORL, saisie=multiple("+Siège fréquent à la bouche de l’œsophage", "+Radiographie de face et de profil", "+Pile bouton : double contour, extraction en urgence", "+Extraction endoscopique", "Faire vomir l’enfant", "Donner du vinaigre")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "dysph-def": "edn-273-01-v58",
    "dysph-etiologies": "edn-273-06-v58",
    "dysph-types": "lot-273-02",
    "dysph-lesionnelle": "lot-273-03",
    "dysph-fogd": "lot-273-04",
    "dysph-2e-intention": "lot-273-05",
    "dysph-orl": "lot-273-07"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("dysph-v-lesion", "273-03", "signes", "Dysphagie lésionnelle", "single", 6,
    "Dysphagie progressive des solides vers les liquides, amaigrissement. Orientation ?",
    ["Lésionnelle"],
    ["Sténose", "Progression", "Organique"],
    "Des solides aux liquides",
    "Dysphagie lésionnelle (organique) : progressive, d’abord aux solides puis aux liquides, amaigrissement, terrain alcoolo-tabagique : cancer de l’œsophage, sténose peptique. Dysphagie non lésionnelle (motrice) : capricieuse, paradoxale (liquides plus que solides), ancienne : achalasie, troubles moteurs.",
    CDU, saisie=unique("+Lésionnelle", "Motrice", "Fonctionnelle", "Psychogène")))
C(Carte("dysph-v-fogd", "273-04", "imagerie", "Examen de première intention d’une dysphagie", "truefalse", 6,
    "Exploration d’une dysphagie œsophagienne : vrai ou faux ?",
    ["Endoscopie avec biopsies"],
    ["Fibroscope", "Prélèvements", "Éosinophiles"],
    "Première intention",
    "L’endoscopie œso-gastro-duodénale avec biopsies est l’examen de première intention devant une dysphagie œsophagienne, même si la muqueuse paraît normale (œsophagite à éosinophiles). Manométrie haute résolution si endoscopie normale ; transit baryté en complément.",
    CDU, saisie=vrai_faux("V L’endoscopie est l’examen de première intention | La manométrie est l’examen de première intention",
                          "V On biopsie même une muqueuse d’aspect normal | On biopsie seulement les lésions visibles",
                          "F Le transit baryté remplace l’endoscopie | L’endoscopie précède le transit baryté")))
C(Carte("dysph-v-acha", "273-06", "maladies", "Dysphagie non lésionnelle", "single", 6,
    "Dysphagie paradoxale, régurgitations, défaut de relaxation du sphincter inférieur ?",
    ["Achalasie"],
    ["Cardia", "Péristaltisme", "Dilatation"],
    "Non lésionnelle",
    "Causes lésionnelles : cancer de l’œsophage ou du cardia, sténose peptique, œsophagite (peptique, à éosinophiles, infectieuse), compression extrinsèque, anneau. Causes non lésionnelles : achalasie (défaut de relaxation du sphincter inférieur et apéristaltisme), autres troubles moteurs, sclérodermie.",
    CDU, saisie=unique("+Achalasie", "Cancer de l’œsophage", "Œsophagite peptique", "Anneau de Schatzki")))
C(Carte("dysph-v-odyno", "273-01", "signes", "Définition de la dysphagie", "single", 6,
    "Douleur à la déglutition, sans gêne au passage des aliments ?",
    ["Odynophagie"],
    ["Œsophagite", "Candida", "Brûlure"],
    "Diagnostic différentiel",
    "Dysphagie : sensation de gêne ou d’obstacle au passage des aliments lors de la déglutition. À distinguer de l’odynophagie (douleur à la déglutition), du globus (sensation de boule permanente, indépendante des repas) et de l’anorexie.",
    CDU, saisie=unique("+Odynophagie", "Dysphagie haute", "Aphagie complète", "Globus pharyngé")))
C(Carte("dysph-v-oropha", "273-02", "signes", "Deux types de dysphagie", "single", 6,
    "Toux et fausses routes dès la déglutition, reflux nasal ?",
    ["Dysphagie oropharyngée"],
    ["Neurologique", "Déclenchement", "Gorge"],
    "Haute",
    "Dysphagie oropharyngée : trouble du déclenchement de la déglutition, fausses routes, toux, reflux nasal, souvent neurologique (AVC, Parkinson, SLA, myasthénie) : bilan ORL et neurologique. Dysphagie œsophagienne : blocage rétrosternal quelques secondes après la déglutition : endoscopie.",
    ORL, saisie=unique("+Dysphagie oropharyngée", "Dysphagie œsophagienne", "Reflux gastro-œsophagien", "Globus pharyngé")))
C(Carte("dysph-w-interro", "273-03", "signes", "Interrogatoire de la dysphagie", "single", 6,
    "Dysphagie paradoxale, plus marquée pour les liquides : orientation ?",
    ["Trouble moteur"],
    ["Achalasie", "Liquides", "Fonctionnel"],
    "Origine non lésionnelle",
    "Une dysphagie d’emblée pour solides et liquides ou paradoxale (liquides) évoque un trouble moteur (achalasie) ; une dysphagie progressive des solides vers les liquides évoque une sténose organique (cancer).",
    CDU, saisie=unique("+Trouble moteur", "Cancer de l’œsophage", "Sténose peptique", "Compression extrinsèque médiastinale")))
C(Carte("dysph-w-exam", "273-04", "imagerie", "Examen de la dysphagie", "single", 6,
    "Dysphagie de l’adulte : examen de première intention ?",
    ["Endoscopie œsogastroduodénale"],
    ["Biopsies", "Muqueuse", "Visualisation"],
    "Exploration directe",
    "Devant toute dysphagie, l’endoscopie œsogastroduodénale avec biopsies est l’examen de première intention ; si normale, manométrie œsophagienne haute résolution.",
    CDU, saisie=unique("+Endoscopie œsogastroduodénale", "TOGD", "Scanner", "IRM thoracique avec séquences dynamiques")))
C(Carte("dysph-w-etio-eo", "273-06", "etiologies", "Causes de dysphagie", "single", 6,
    "Homme jeune atopique, blocages alimentaires répétés, œsophage annelé : diagnostic ?",
    ["Œsophagite à éosinophiles"],
    ["Allergie", "Biopsies", "Atopie"],
    "Cause inflammatoire",
    "L’œsophagite à éosinophiles (sujet jeune, terrain atopique, impactions alimentaires) est diagnostiquée par biopsies étagées (≥ 15 éosinophiles par champ) ; IPP, corticoïdes topiques, régime.",
    CDU, saisie=unique("+Œsophagite à éosinophiles", "Achalasie", "Cancer épidermoïde", "Diverticule de Zenker du sujet âgé")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("dysph-q-def1", "273-01", "signes", "Globus", "single", 4,
    "Sensation de boule permanente dans la gorge, sans gêne à la déglutition : terme ?",
    ["Globus pharyngé"],
    ["Fonctionnel", "Boule", "Gorge"],
    "Définition",
    "La dysphagie est une gêne au passage des aliments survenant pendant la déglutition ; à distinguer de l’odynophagie (douleur à la déglutition), du globus (sensation de boule permanente, sans gêne alimentaire) et de l’anorexie.",
    ORL, saisie=unique("+Globus pharyngé", "Dysphagie lésionnelle", "Odynophagie", "Régurgitation")))
C(Carte("dysph-q-def2", "273-01", "signes", "Haute ou basse", "single", 5,
    "Dysphagie avec fausses routes et toux à la déglutition : niveau ?",
    ["Oropharyngée"],
    ["Haute", "Fausses routes", "Transfert"],
    "Topographie",
    "La dysphagie oropharyngée (haute) touche le temps de transfert : fausses routes, toux, reflux nasal ; la dysphagie œsophagienne (basse) donne une sensation de blocage rétrosternal.",
    CDU, saisie=unique("+Oropharyngée", "Œsophagienne basse", "Gastrique", "Duodénale")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("dysph-j-int1", "273-03", "signes", "Dysphagie : interrogatoire", "truefalse", 5,
    "Dysphagie et interrogatoire : vrai ou faux ?",
    ["Évolution longue évoque un trouble moteur"],
    ["Solides", "Amaigrissement"],
    "Orientation",
    "Lésionnelle : dysphagie progressive des solides vers les liquides, récente, avec amaigrissement, terrain alcoolo-tabagique. Motrice : dysphagie paradoxale ou capricieuse, évolution longue sans altération de l’état général au début. Une endoscopie reste indiquée dans les deux cas.",
    CDU, saisie=vrai_faux("V Une évolution sur des années sans amaigrissement oriente vers un trouble moteur | Une évolution sur des années sans amaigrissement oriente vers un cancer",
                          "V Un terrain alcoolo-tabagique oriente vers une cause lésionnelle | Un terrain alcoolo-tabagique oriente vers une achalasie",
                          "F Une dysphagie motrice dispense d’endoscopie | Une dysphagie d’allure motrice justifie aussi une endoscopie")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("dysph-h-eo1", "273-06", "biologie", "Œsophagite à éosinophiles : diagnostic", "single", 5,
    "Œsophagite à éosinophiles : examen diagnostique ?",
    ["Biopsies œsophagiennes étagées"],
    ["Atopie", "Blocages"],
    "Diagnostic",
    "Dysphagie lésionnelle : cancer, sténose peptique ou caustique, œsophagite à éosinophiles (homme jeune atopique, blocages alimentaires, diagnostiquée par biopsies étagées). Non lésionnelle : achalasie (défaut de relaxation du sphincter inférieur), troubles moteurs, causes neurologiques.",
    CDU, saisie=unique("+Biopsies œsophagiennes étagées", "Manométrie œsophagienne", "pH-métrie de 24 heures", "Transit baryté œsogastroduodénal")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("dysph-g-ty1", "273-02", "signes", "Dysphagie œsophagienne", "single", 5,
    "Sensation de blocage rétrosternal quelques secondes après la déglutition : type ?",
    ["Dysphagie œsophagienne"],
    ["Retardé", "Thorax"],
    "Type",
    "Dysphagie oropharyngée : trouble du déclenchement de la déglutition (fausses routes, toux au repas, reflux nasal, causes neurologiques) ; œsophagienne : blocage rétrosternal après la déglutition (obstacle ou trouble moteur) ; toute dysphagie impose une endoscopie selon le contexte.",
    CDU, saisie=unique("+Dysphagie œsophagienne", "Dysphagie oropharyngée", "Odynophagie isolée", "Globus pharyngé")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("dysph-f-fog1", "273-04", "maladies", "Dysphagie : éosinophiles", "single", 6,
    "Jeune homme atopique, blocages alimentaires répétés : diagnostic à rechercher par biopsies ?",
    ["Œsophagite à éosinophiles"],
    ["Allergie", "Impaction"],
    "Biopsies",
    "Dysphagie : endoscopie œso-gastro-duodénale avec biopsies en première intention (cancer, sténose peptique, œsophagite à éosinophiles : biopsies étagées même si muqueuse normale) ; endoscopie normale : rechercher un trouble moteur (manométrie haute résolution).",
    CDU, saisie=unique("+Œsophagite à éosinophiles", "Achalasie", "Œsophage de Barrett", "Candidose œsophagienne")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("dysph-b-phx1", "273-07", "signes", "Dysphagie et cancer ORL", "single", 4,
    "Dysphagie haute, otalgie et adénopathie chez un alcoolo-tabagique : à évoquer ?",
    ["Cancer du pharynx"],
    ["Réflexe", "Nasofibroscopie"],
    "Diagnostic",
    "Dysphagie pharyngolaryngée : cancer du pharynx ou du larynx (alcoolo-tabagique, otalgie réflexe, adénopathie cervicale, dysphonie), causes neurologiques (AVC, Parkinson, SLA, myasthénie), diverticule de Zenker. Gravité : pneumopathies d’inhalation, dénutrition. Évaluation par nasofibroscopie et essais alimentaires, adaptation des textures.",
    ORL, saisie=unique("+Cancer du pharynx", "Reflux gastro-œsophagien", "Achalasie", "Angine")))
C(Carte("dysph-b-phx2", "273-07", "complications", "Gravité de la dysphagie oropharyngée", "multiple", 4,
    "Dysphagie oropharyngée : complications à rechercher ?",
    ["Pneumopathie d’inhalation", "Dénutrition", "Déshydratation"],
    ["Fausses routes", "Poids"],
    "Gravité",
    "La gravité tient aux fausses routes (pneumopathies d’inhalation), à la dénutrition et à la déshydratation ; évaluation par nasofibroscopie et essais alimentaires, adaptation des textures.",
    CDU, saisie=multiple("+Pneumopathie d’inhalation", "+Dénutrition", "+Déshydratation", "Hypercalcémie", "Ulcère gastrique")))
C(Carte("dysph-b-phx3", "273-07", "prises-en-charge", "Évaluation de la déglutition", "single", 5,
    "Dysphagie post-AVC : évaluation de la déglutition ?",
    ["Nasofibroscopie et essais alimentaires"],
    ["Orthophonie", "Textures"],
    "Examen",
    "L’évaluation repose sur la nasofibroscopie de déglutition et les essais alimentaires (orthophoniste), puis adaptation des textures (eau gélifiée, mixé).",
    ORL, saisie=unique("+Nasofibroscopie et essais alimentaires", "Manométrie", "pH-métrie", "TOGD")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("dysph-t-ce1", "273-08", "imagerie", "Corps étranger œsophagien", "truefalse", 4,
    "Corps étranger œsophagien : vrai ou faux ?",
    ["Évaluer"],
    ["Pile bouton", "Radiographie"],
    "Image",
    "Un corps étranger œsophagien se bloque surtout au niveau des rétrécissements physiologiques (bouche œsophagienne, crosse aortique, cardia). Radiographie : objets radio-opaques ; les corps étrangers radiotransparents nécessitent parfois un scanner. Une pile bouton donne une brûlure caustique en quelques heures : endoscopie en urgence ; ne pas donner à boire ni faire vomir.",
    CDU, saisie=vrai_faux("V Blocage aux rétrécissements physiologiques | Blocage surtout au milieu de l’œsophage libre", "V Pile bouton : endoscopie urgente | Pile bouton : surveillance des selles", "V Ne pas donner à boire | Faire boire pour pousser l’objet")))
C(Carte("dysph-t-ce2", "273-08", "signes", "Pile bouton : signe radiologique", "single", 4,
    "Pile bouton à la radiographie : aspect ?",
    ["Double contour"],
    ["Pièce", "Caustique"],
    "Image",
    "Pile bouton : image ronde radio-opaque avec double contour (halo) de face et marche d’escalier de profil, à distinguer d’une pièce de monnaie.",
    CDU, saisie=unique("+Double contour", "Image en grelot", "Croissant gazeux", "Niveau hydroaérique")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("dysph-o-2i1", "273-05", "imagerie", "Dysphagie : examens de deuxième intention", "match", 4,
    "Examen de deuxième intention et apport : appariez.",
    ["Appariement"],
    ["Endoscopie normale", "Motricité"],
    "Deuxième intention",
    "Après une endoscopie : manométrie haute résolution (défaut de relaxation du sphincter inférieur : achalasie), TOGD (morphologie de l’achalasie, sténose complexe, diverticule), scanner thoracique (bilan locorégional d’une tumeur, compression extrinsèque, pseudo-achalasie), écho-endoscopie.",
    CDU, saisie=appariement(("Manométrie haute résolution", "Défaut de relaxation du sphincter"), ("Transit œsogastroduodénal", "Morphologie de l’achalasie"), ("Scanner thoracique", "Compression extrinsèque"), ("Écho-endoscopie", "Extension pariétale"))))
C(Carte("dysph-o-2i2", "273-05", "maladies", "Pseudo-achalasie", "unique", 4,
    "Achalasie d’apparition rapide après 60 ans avec amaigrissement : craindre ?",
    ["Pseudo-achalasie tumorale"],
    ["Cardia", "Scanner"],
    "Piège",
    "Un tableau d’achalasie récent chez un sujet âgé avec amaigrissement rapide doit faire craindre une pseudo-achalasie (cancer du cardia, compression) : scanner thoracique et écho-endoscopie.",
    CDU, saisie=unique("+Pseudo-achalasie tumorale", "Œsophagite à éosinophiles", "Spasme diffus", "Reflux gastro-œsophagien")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("dysph-c-eti1", "273-06", "etiologies", "Causes de dysphagie", "match", 3,
    "Terrain et cause de dysphagie : appariez.",
    ["Appariement"],
    ["Œsophage", "Déglutition"],
    "Étiologies",
    "Homme alcoolo-tabagique : carcinome épidermoïde. Homme jeune atopique avec blocages alimentaires : œsophagite à éosinophiles (≥ 15 éosinophiles par champ). Adulte jeune, dysphagie paradoxale : achalasie (défaut de relaxation du sphincter inférieur). Compression extrinsèque : médiastin.",
    CDU, saisie=appariement(("Alcool-tabac", "Carcinome épidermoïde"), ("Homme jeune atopique", "Œsophagite à éosinophiles"), ("Dysphagie paradoxale", "Achalasie"))))
C(Carte("dysph-c-eti2", "273-06", "biologie", "Œsophagite à éosinophiles", "unique", 3,
    "Œsophagite à éosinophiles : seuil histologique ?",
    ["≥ 15 éosinophiles par champ"],
    ["Biopsies", "Atopie"],
    "Critère",
    "Diagnostic : symptômes œsophagiens et ≥ 15 éosinophiles par champ à fort grossissement sur les biopsies œsophagiennes.",
    CDU, saisie=unique("+≥ 15 éosinophiles par champ", "≥ 1 éosinophile par champ", "≥ 100 éosinophiles par champ", "≥ 5 éosinophiles par champ")))
C(Carte("dysph-c-eti3", "273-06", "mecanismes", "Achalasie", "truefalse", 3,
    "Achalasie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Manométrie", "Sphincter"],
    "Mécanisme",
    "Défaut de relaxation du sphincter inférieur de l’œsophage et apéristaltisme ; diagnostic par manométrie haute résolution ; éliminer une pseudo-achalasie tumorale.",
    CDU, saisie=vrai_faux("V Défaut de relaxation du sphincter inférieur | Hypotonie du sphincter inférieur", "V Manométrie diagnostique | Manométrie inutile", "V Pseudo-achalasie tumorale à éliminer | Pseudo-achalasie inexistante")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("dysph-p-def1", "273-01", "signes", "Dysphagie ou faux semblants", "match", 3,
    "Symptôme et définition : appariez.",
    ["Appariement"],
    ["Déglutition", "Définition"],
    "Définitions",
    "Dysphagie : gêne au passage des aliments survenant pendant la déglutition, sensation de blocage rétrosternal. Odynophagie : douleur à la déglutition. Globus : sensation de boule permanente, soulagée par la déglutition, sans gêne au passage des aliments.",
    CDU, saisie=appariement(("Blocage du bol pendant la déglutition", "Dysphagie"), ("Douleur à la déglutition", "Odynophagie"), ("Boule permanente soulagée en avalant", "Globus"))))
C(Carte("dysph-p-typ1", "273-02", "signes", "Dysphagie oropharyngée", "multiple", 3,
    "Dysphagie oropharyngée : signes évocateurs ?",
    ["Toux pendant les repas", "Voix mouillée", "Pneumopathies d’inhalation"],
    ["Déglutition", "Neurologie"],
    "Typologie",
    "Dysphagie oropharyngée (haute) : trouble du déclenchement de la déglutition, toux pendant les repas, voix mouillée, reflux nasal, pneumopathies d’inhalation ; causes souvent neurologiques (AVC, Parkinson, SLA). Dysphagie œsophagienne : blocage rétrosternal ; toute dysphagie impose une endoscopie selon le contexte.",
    ORL, saisie=multiple("+Toux pendant les repas", "+Voix mouillée", "+Pneumopathies d’inhalation", "Blocage rétrosternal retardé", "Pyrosis postprandial")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("dysph-w2-pha1", "273-07", "etiologies", "Dysphagie oropharyngée", "match", 3,
    "Associer chaque dysphagie haute à sa cause évoquée.",
    ["Appariement"],
    ["Déglutition", "Gorge"],
    "Orientation",
    "Dysphagie oropharyngée : cancer du pharynx ou du larynx (otalgie réflexe, adénopathie cervicale chez un alcoolo-tabagique), causes neurologiques (AVC, Parkinson, SLA, myasthénie), myopathies, diverticule de Zenker (régurgitations d’aliments non digérés). La gravité tient aux fausses routes (pneumopathies) et à la dénutrition : bilan de déglutition puis adaptation des textures.",
    ORL, saisie=appariement(("Otalgie réflexe chez un fumeur", "Cancer du pharynx"), ("Régurgitations d’aliments non digérés", "Diverticule de Zenker"), ("Dysphagie fluctuante et ptosis", "Myasthénie"))))

# --- couverture 2026-12 (vague 32) ---
C(Carte("dysph-z2-typ1", "273-02", "etiologies", "Causes selon le type de dysphagie", "match", 2,
    "Associer chaque cause à son type de dysphagie.",
    ["Appariement"],
    ["Déglutition", "Œsophage"],
    "Type",
    "Dysphagie oropharyngée : trouble du déclenchement de la déglutition (fausses routes, reflux nasal), causes souvent neurologiques (AVC, Parkinson, SLA, myasthénie). Dysphagie œsophagienne : blocage rétrosternal, causes lésionnelles (cancer, sténose peptique, œsophagite à éosinophiles) ou motrices (achalasie). Toute dysphagie impose une endoscopie selon le contexte.",
    CDU, saisie=appariement(("Sclérose latérale amyotrophique", "Oropharyngée"), ("Sténose peptique", "Œsophagienne"), ("Achalasie", "Œsophagienne motrice"))))

# --- couverture 2026-12 (vague 34) ---
C(Carte("dysph-b3-def1", "273-01", "signes", "Dysphagie : formes", "match", 2,
    "Type de dysphagie et caractéristique : appariez.",
    ["Appariement"],
    ["Déglutition", "Œsophage"],
    "Formes",
    "Dysphagie : gêne au passage des aliments ; oropharyngée (temps de transfert : fausses routes, toux à la déglutition) ou œsophagienne (sensation de blocage rétrosternal) ; aphagie : impossibilité totale ; odynophagie : douleur à la déglutition ; globus : sensation de boule indépendante des repas ; à distinguer de l’anorexie (refus de manger).",
    CDU, saisie=appariement(("Oropharyngée", "Fausses routes"), ("Œsophagienne", "Blocage rétrosternal"), ("Aphagie", "Impossibilité totale"), ("Globus", "Indépendante des repas"))))
C(Carte("dysph-b3-endo1", "273-04", "imagerie", "Dysphagie : endoscopie normale", "unique", 2,
    "Dysphagie, endoscopie et biopsies normales : examen suivant ?",
    ["Manométrie œsophagienne"],
    ["Œsophage", "Motricité"],
    "Suite",
    "Dysphagie œsophagienne : endoscopie avec biopsies en premier temps (elle recherche un cancer, une sténose peptique, une œsophagite à éosinophiles) ; une endoscopie normale oriente vers un trouble moteur : manométrie œsophagienne haute résolution. En cas de dysphagie haute : examen ORL et vidéofluoroscopie.",
    CDU, saisie=unique("+Manométrie œsophagienne", "Coloscopie", "Scintigraphie thyroïdienne", "pH-métrie de 24 heures")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("dysph-g3-tog1", "273-04", "imagerie", "Dysphagie : TOGD", "unique", 3,
    "Dysphagie après endoscopie normale, suspicion d’achalasie : examen de référence ?",
    ["Manométrie haute résolution"],
    ["Œsophage", "Motricité"],
    "Examen",
    "Dysphagie œsophagienne : endoscopie œsogastroduodénale avec biopsies en première intention ; si normale : manométrie œsophagienne haute résolution (achalasie, troubles moteurs) ; transit œsogastroduodénal parfois utile (diverticule de Zenker, sténose complexe) ; scanner pour bilan d’extension d’un cancer.",
    CDU, saisie=unique("+Manométrie haute résolution", "Coloscopie", "Scintigraphie thyroïdienne", "Échographie abdominale par voie sus-ombilicale")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("dysph-h3-type1", "273-02", "signes", "Dysphagie : deux types", "match", 2,
    "Associer chaque dysphagie à ses caractéristiques",
    ["Appariement"],
    ["Œsophage", "Repas"],
    "Types",
    "Dysphagie oropharyngée : trouble du déclenchement de la déglutition (fausses routes, toux), causes souvent neurologiques ; dysphagie œsophagienne : blocage rétrosternal, causes lésionnelles (cancer, sténose) ou motrices (achalasie) ; toute dysphagie œsophagienne impose une endoscopie.",
    CDU, saisie=appariement(("Oropharyngée", "Trouble du déclenchement de la déglutition"), ("Œsophagienne lésionnelle", "Blocage rétrosternal progressif"), ("Achalasie", "Dysphagie paradoxale aux liquides"))))
C(Carte("dysph-h3-type2", "273-02", "signes", "Dysphagie oropharyngée : signes", "multiple", 2,
    "Trouble du déclenchement de la déglutition : signes associés ?",
    ["Difficulté à initier la déglutition", "Reflux nasal", "Toux aux repas"],
    ["Bouchée", "Gorge"],
    "Oropharyngée",
    "Dysphagie oropharyngée : difficulté à initier la déglutition, fausses routes avec toux, reflux nasal ; causes souvent neurologiques ; dysphagie œsophagienne : sensation de blocage rétrosternal quelques secondes après la déglutition.",
    CDU, saisie=multiple("+Difficulté à initier la déglutition", "+Reflux nasal", "+Toux aux repas", "Blocage rétrosternal retardé", "Dysphagie paradoxale aux liquides isolée")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("dysph-i3-def1", "273-01", "signes", "Dysphagie : définition", "truefalse", 1,
    "Dysphagie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Déglutition", "Œsophage"],
    "Définition",
    "La dysphagie est une gêne au passage des aliments survenant pendant la déglutition (temps de transfert oropharyngé ou œsophagien), avec parfois reflux nasal ; à distinguer de l’anorexie (perte d’appétit), de la sitiophobie (refus de manger par peur) et de l’odynophagie (douleur).",
    CDU, saisie=vrai_faux("V Gêne pendant la déglutition | Gêne à distance des repas", "V À distinguer de l’anorexie | Synonyme d’anorexie", "F Sitiophobie : dysphagie organique | Sitiophobie : refus de manger")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("dysph-t3-tdm1", "273-04", "imagerie", "Cancer de l’œsophage : extension", "unique", 2,
    "Cancer de l’œsophage confirmé : examen du bilan d’extension ?",
    ["Scanner thoraco-abdominal"],
    ["Œsophage", "Extension"],
    "Extension",
    "Dysphagie : endoscopie œsogastroduodénale avec biopsies en première intention, elle recherche un cancer ; une endoscopie normale oriente vers un trouble moteur (manométrie haute résolution) ; scanner thoraco-abdominal pour bilan d’extension d’un cancer.",
    CDU, saisie=unique("+Scanner thoraco-abdominal", "Manométrie œsophagienne", "pH-métrie", "Transit œsophagien baryté")))

# --- questions nouvelles v69 ---
C(Carte("v69-273-01", "273-03", "etiologies", "Pyrosis ancien qui cesse", "unique", 7,
    "Vieux pyrosis qui s’atténue quand une dysphagie s’installe : quelle cause bénigne ?",
    ["Sténose peptique"],
    ["Reflux ancien", "Endoscopie et biopsies"],
    "Cicatrice qui rétrécit",
    "La sténose freine le reflux et fait céder les brûlures ; on élimine d’abord un adénocarcinome par biopsies, puis on dilate sous IPP.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Sténose peptique", "Achalasie", "Maladie des spasmes", "Diverticule de Zenker")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-273-01", "273-03", "signes", "Dysphagie", "unique", 4,
    "Dysphagie : quel signe général associé fait craindre un cancer ?",
    ["Amaigrissement"],
    ["Tabac, alcool", "Endoscopie sans délai"],
    "Sémiologie",
    "Dysphagie progressive avec perte de poids : cancer de l’œsophage jusqu’à preuve du contraire.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Amaigrissement", "Hoquet passager", "Appétit augmenté", "Sueurs palmaires")))
C(Carte("v70-273-02", "273-03", "signes", "Dysphagie", "unique", 5,
    "Fausses routes et toux dès le début de la déglutition : quel type de dysphagie ?",
    ["Oropharyngée"],
    ["Cause neurologique", "Reflux nasal"],
    "Sémiologie",
    "Le blocage haut avec fausses routes oriente vers une cause neurologique ou ORL.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Oropharyngée", "Œsophagienne basse", "Médiastinale", "Gastrique")))
C(Carte("v70-273-03", "273-03", "signes", "Dysphagie", "unique", 5,
    "Régurgitation d’aliments non digérés plusieurs heures après le repas : quelle cause ?",
    ["Diverticule de Zenker"],
    ["Haleine fétide", "Sujet âgé"],
    "Diagnostic",
    "Diverticule pharyngo-œsophagien : régurgitations, halitose, gargouillement cervical.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Diverticule de Zenker", "Ulcère du duodénum", "Gastroparésie du diabète", "Hernie hiatale par glissement")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-273-04", "273-04", "signes", "Achalasie", "unique", 6,
    "Achalasie : que montre la manométrie du sphincter inférieur ?",
    ["Absence de relaxation"],
    ["Apéristaltisme", "Dysphagie aux liquides"],
    "Sémiologie",
    "Traitement : dilatation, myotomie de Heller ou POEM.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Absence de relaxation", "Hypotonie permanente", "Relaxations trop fréquentes", "Pression nulle")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-273-05", "273-03", "signes", "Dysphagie", "unique", 6,
    "Bolus bloqué net sur une viande, sujet jeune allergique : quel organe examiner ?",
    ["Œsophage"],
    ["Impaction alimentaire", "Éosinophiles"],
    "Anatomie",
    "Biopsies étagées à la recherche d’une œsophagite à éosinophiles.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Œsophage", "Duodénum", "Trachée", "Estomac")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-273-06", "273-03", "etiologies", "Dysphagie", "unique", 7,
    "Déglutition douloureuse trois jours après de la doxycycline : quelle cause ?",
    ["Ulcère médicamenteux"],
    ["Comprimé avalé sans eau, au coucher", "Tiers moyen"],
    "Étiologie",
    "Boire un grand verre et rester debout 30 minutes.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Ulcère médicamenteux", "Mégaœsophage", "Diverticule", "Anneau de Schatzki")))
C(Carte("v70-273-07", "273-04", "imagerie", "Dysphagie", "unique", 7,
    "Achalasie : quelle image au transit baryté ?",
    ["Bec d’oiseau"],
    ["Œsophage dilaté", "Fin effilée"],
    "Imagerie",
    "La manométrie haute résolution confirme.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Bec d’oiseau", "Pile d’assiettes", "Trognon de pomme", "Aspect pavimenteux")))
C(Carte("v70-273-08", "273-06", "maladies", "Dysphagie", "unique", 8,
    "Artère sous-clavière aberrante comprimant l’œsophage : quel nom ?",
    ["Dysphagia lusoria"],
    ["Trajet rétro-œsophagien", "Angioscanner"],
    "Diagnostic",
    "Souvent asymptomatique et découverte par hasard.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Dysphagia lusoria", "Anneau de Schatzki", "Diverticule de Zenker", "Syndrome de Plummer-Vinson")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-273-09", "273-05", "imagerie", "Dysphagie", "unique", 7,
    "Dysphagie à endoscopie normale, sujet atopique : que doit-on faire pendant l’examen ?",
    ["Biopsies étagées"],
    ["Œsophagite à éosinophiles", "Plus de 15 par champ"],
    "Exploration",
    "Au moins 6 biopsies, en haut et en bas.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Biopsies étagées", "Dilatation d’emblée", "Ligature élastique", "Injection de toxine")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-273-10", "273-05", "imagerie", "Dysphagie", "unique", 7,
    "Radiologie barytée : œsophage en « bec d’oiseau », quelle maladie ?",
    ["Achalasie"],
    ["Sphincter non relâché", "Dilatation d’amont"],
    "Imagerie",
    "Manométrie de confirmation.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Achalasie", "Œsophagite à éosinophiles", "Cancer", "Zenker")))
C(Carte("v70-273-11", "273-05", "imagerie", "Dysphagie", "unique", 7,
    "Manométrie œsophagienne : quel aspect dans la sclérodermie ?",
    ["Apéristaltisme, sphincter hypotonique"],
    ["Reflux sévère", "Raynaud"],
    "Imagerie",
    "Achalasie : pas de relaxation.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Apéristaltisme, sphincter hypotonique", "Sphincter hypertonique", "Contractions géantes", "Aspect normal")))
C(Carte("v71-273-01", "273-06", "imagerie", "Des prélèvements même sans lésion", "unique", 2,
    "Jeune atopique, aliments bloqués : quel geste endoscopique confirme l’éosinophilie ?",
    ["Biopsies œsophagiennes étagées"],
    ["Plus de 15 éosinophiles par champ", "Muqueuse parfois saine"],
    "Examen",
    "Elles se font même si la muqueuse paraît saine.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Biopsies œsophagiennes étagées", "Manométrie seule", "pH-métrie", "Biopsies duodénales et coliques")))
C(Carte("v71-273-02", "273-06", "maladies", "Un vaisseau mal placé", "unique", 3,
    "Anomalie des troncs aortiques et gêne à avaler : quel nom latin ?",
    ["Dysphagia lusoria"],
    ["Compression extrinsèque", "Angioscanner"],
    "Nom",
    "L’angioscanner montre l’artère derrière l’œsophage.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Dysphagia lusoria", "Globus hystericus", "Pyrosis", "Odynophagie")))
C(Carte("v71-273-03", "273-02", "maladies", "Avaler de travers", "unique", 1,
    "Liquide qui ressort par le nez et toux immédiate en buvant : quel type de dysphagie ?",
    ["Dysphagie oropharyngée"],
    ["AVC ou SLA", "Pneumopathies à répétition"],
    "Type",
    "La nasofibroscopie de déglutition précise le mécanisme.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Dysphagie oropharyngée", "Dysphagie œsophagienne", "Odynophagie", "Globus hystérique")))
C(Carte("v71-273-04", "273-03", "mecanismes", "D’abord la viande, puis la soupe", "unique", 1,
    "Gêne aux morceaux puis aux purées en trois mois, fumeur : quelle grande famille de causes ?",
    ["Lésionnelle"],
    ["Endoscopie avec biopsies en premier", "Rétrécissement mécanique"],
    "Famille",
    "L’endoscopie avec biopsies est faite en premier.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Lésionnelle", "Fonctionnelle", "Motrice", "Psychogène")))
C(Carte("v71-273-05", "273-03", "mecanismes", "L’eau passe moins bien que le pain", "unique", 2,
    "Blocage capricieux, surtout avec les boissons froides, endoscopie normale : quel mécanisme ?",
    ["Trouble moteur"],
    ["Manométrie haute résolution", "Achalasie par exemple"],
    "Mécanisme",
    "La manométrie haute résolution le précise.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Trouble moteur", "Cancer débutant", "Sténose serrée", "Compression par le goitre")))
C(Carte("v71-273-06", "273-03", "signes", "La balance avant l’endoscope", "unique", 1,
    "Gêne à avaler depuis deux mois : quelle donnée de la pesée oriente vers une tumeur ?",
    ["Amaigrissement"],
    ["Anorexie associée", "Endoscopie rapide"],
    "Signe général",
    "Une endoscopie rapide est alors demandée.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Amaigrissement", "Prise de poids", "Poids stable", "Variation d’un jour à l’autre")))
C(Carte("v71-273-07", "273-03", "signes", "Ça passe par le nez", "unique", 2,
    "Aliments qui refluent par le nez, toux au premier temps, après un AVC : quel étage ?",
    ["Oropharyngée"],
    ["Voix mouillée", "Bilan orthophonique"],
    "Type de dysphagie",
    "Un bilan orthophonique est utile.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Oropharyngée", "Gastrique", "Colique", "Cardiale")))
C(Carte("v71-273-08", "273-03", "maladies", "Le petit pois d’hier", "unique", 2,
    "Mauvaise haleine, gargouillis du cou, toux nocturne à 78 ans : quelle poche ?",
    ["Diverticule de Zenker"],
    ["Transit baryté avant l’endoscopie", "Risque de perforation"],
    "Diagnostic",
    "L’endoscope peut le perforer, d’où le transit baryté d’abord.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Diverticule de Zenker", "Hernie hiatale", "Laryngocèle", "Kyste du tractus thyréoglosse")))
C(Carte("v71-273-09", "273-03", "imagerie", "Le steak de trop", "unique", 2,
    "Impaction alimentaire à répétition chez un asthmatique de 24 ans : où biopsier ?",
    ["Œsophage"],
    ["Éosinophiles dans la muqueuse", "Anneaux et sillons"],
    "Organe",
    "On compte les éosinophiles dans la muqueuse.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Œsophage", "Duodénum", "Larynx", "Côlon")))
C(Carte("v71-273-10", "273-03", "etiologies", "Un comprimé avalé sans eau", "unique", 1,
    "Odynophagie brutale, acné traitée par cycline prise au coucher : quelle lésion ?",
    ["Ulcère médicamenteux"],
    ["Verre d’eau et position debout", "Guérison en quelques jours"],
    "Lésion",
    "On la prévient par un grand verre d’eau, debout.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Ulcère médicamenteux", "Candidose", "Cancer", "Varices")))
C(Carte("v71-273-11", "273-03", "etiologies", "Le feu s’éteint, la porte se ferme", "unique", 2,
    "Brûlures de dix ans qui disparaissent, solides qui accrochent, poids stable : quelle cause ?",
    ["Sténose peptique"],
    ["Biopsies pour exclure un cancer", "Dilatation et IPP"],
    "Cause",
    "On traite par dilatation et IPP, après biopsies.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Sténose peptique", "Achalasie", "Diverticule", "Candidose")))
C(Carte("v71-273-12", "273-04", "imagerie", "Toujours les prélèvements", "unique", 1,
    "Gêne à avaler apparue après 50 ans : quel examen d’abord ?",
    ["Endoscopie œsogastroduodénale avec biopsies"],
    ["Cancer à éliminer", "À jeun depuis six heures"],
    "Examen",
    "On élimine d’abord une tumeur.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Endoscopie œsogastroduodénale avec biopsies", "Transit baryté seul", "Manométrie œsophagienne", "Scanner cervical")))
C(Carte("v71-273-13", "273-04", "maladies", "Quinze polynucléaires par champ", "unique", 2,
    "Impaction alimentaire chez un jeune asthmatique : quelle maladie chercher ?",
    ["Œsophagite à éosinophiles"],
    ["Anneaux et sillons longitudinaux", "Terrain atopique"],
    "Maladie",
    "Le seuil est de 15 par champ à fort grossissement.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Œsophagite à éosinophiles", "Achalasie de l’œsophage", "Anneau de Schatzki", "Œsophagite à Candida")))
C(Carte("v71-273-14", "273-04", "imagerie", "Ganglions, foie, poumons", "unique", 2,
    "Tumeur de l’œsophage prouvée par biopsie : quel examen lancer pour les métastases ?",
    ["Scanner thoraco-abdominal"],
    ["Foie, poumons, ganglions", "Avant la RCP"],
    "Extension",
    "Le TEP-scanner et l’écho-endoscopie viennent ensuite.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Scanner thoraco-abdominal", "Radiographie du thorax", "Transit œsogastroduodénal", "Échographie des reins")))
C(Carte("v71-273-15", "273-04", "mecanismes", "La porte ne s’ouvre plus", "unique", 2,
    "Achalasie : que fait le sphincter inférieur de l’œsophage à la déglutition ?",
    ["Absence de relaxation"],
    ["Plexus d’Auerbach détruit", "Péristaltisme aboli"],
    "Mécanisme",
    "Les neurones inhibiteurs ont disparu.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Absence de relaxation", "Contraction renforcée puis ouverture", "Ouverture permanente", "Reflux acide répété")))
C(Carte("v71-273-16", "273-04", "imagerie", "Effilé vers le bas", "unique", 1,
    "Œsophage dilaté au-dessus d’un cardia effilé : comment nomme-t-on cette image barytée ?",
    ["Bec d’oiseau"],
    ["Stase alimentaire", "Mégaœsophage"],
    "Image",
    "La baryte s’effile au niveau du cardia fermé.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Bec d’oiseau", "Trognon de pomme", "Grain de café", "Pile d’assiettes")))
C(Carte("v71-273-17", "273-07", "prises-en-charge", "Avant la première compote", "unique", 2,
    "Fausses routes après un AVC : quel bilan avant de reprendre les repas ?",
    ["Nasofibroscopie et essais alimentaires"],
    ["Textures adaptées", "Orthophoniste"],
    "Bilan",
    "Les textures sont ensuite adaptées.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, dysphagie oropharyngée et corps étrangers", "https://www.orlfrance.org"), saisie=unique("+Nasofibroscopie et essais alimentaires", "Manométrie et pH-métrie", "Endoscopie digestive et biopsies", "Scanner et ponction lombaire")))
C(Carte("v71-273-18", "273-07", "maladies", "Un verre, un paquet, un ganglion", "unique", 1,
    "Gêne haute à la déglutition, dysphonie, tabac et alcool : quelle maladie évoquer d’abord ?",
    ["Cancer du pharynx"],
    ["Panendoscopie", "Otalgie du même côté"],
    "Maladie",
    "Une deuxième tumeur est cherchée au même moment.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel, dysphagie oropharyngée et corps étrangers", "https://www.orlfrance.org"), saisie=unique("+Cancer du pharynx", "Angine virale", "Goitre simple", "Reflux isolé")))
C(Carte("v71-273-19", "273-05", "imagerie", "Prélever même si tout est beau", "unique", 2,
    "Jeune allergique avec impactions alimentaires, muqueuse d’aspect normal : que réclamer à l’endoscopiste ?",
    ["Biopsies étagées"],
    ["Plus de 15 éosinophiles par champ", "Tout l’œsophage"],
    "Demande",
    "Le diagnostic est histologique.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Biopsies étagées", "Dilatation d’emblée", "Coloration vitale seule", "Clip repère")))
C(Carte("v71-273-20", "273-05", "signes", "Un tuyau sans muscle", "unique", 3,
    "Syndrome de CREST avec dysphagie et brûlures : que montre la manométrie ?",
    ["Apéristaltisme, sphincter hypotonique"],
    ["Reflux sévère", "Raynaud et anti-centromère"],
    "Tracé",
    "L’achalasie a, au contraire, un sphincter qui ne se relâche pas.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Apéristaltisme, sphincter hypotonique", "Ondes amples, sphincter hypertonique", "Contractions en marteau-piqueur", "Relaxation absente, sphincter spastique")))
C(Carte("v71-273-21", "273-01", "signes", "Ça descend mal", "unique", 1,
    "Dysphagie, odynophagie, globus : que recouvre exactement le premier terme ?",
    ["Gêne à la progression des aliments"],
    ["Solides puis liquides", "Bouchée qui accroche"],
    "Définition",
    "La douleur à la déglutition porte un autre nom.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Gêne à la progression des aliments", "Douleur au passage des aliments", "Boule permanente hors des repas", "Refus volontaire de manger")))
C(Carte("v71-273-22", "273-01", "signes", "Avaler fait mal", "unique", 1,
    "Candidose œsophagienne : comment nomme-t-on la douleur ressentie en avalant ?",
    ["Odynophagie"],
    ["Brûlure au passage", "Œsophagite infectieuse fréquente"],
    "Terme",
    "Elle oriente vers une ulcération de la muqueuse.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Odynophagie", "Dysphagie", "Pyrosis", "Globus pharyngé")))
C(Carte("v71-273-23", "273-01", "signes", "La boule qui part à table", "unique", 1,
    "Quelle gêne de gorge s’efface pendant le repas ?",
    ["Globus pharyngé"],
    ["Entre les repas", "Examen ORL normal"],
    "Trouble",
    "L’anxiété et le reflux le favorisent.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Globus pharyngé", "Dysphagie oropharyngée", "Odynophagie", "Diverticule de Zenker")))
C(Carte("v71-273-24", "273-01", "signes", "Le départ raté", "unique", 2,
    "Bouchée difficile à initier, toux immédiate : quel type de dysphagie ?",
    ["Oropharyngée"],
    ["Cause souvent neurologique", "Régurgitation nasale"],
    "Type",
    "Un AVC ou une SLA en est souvent responsable.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Oropharyngée", "Œsophagienne", "Psychogène", "Médiastinale")))
C(Carte("v71-273-25", "273-04", "imagerie", "Rien à voir, et pourtant", "unique", 6,
    "Dysphagie du jeune atopique, endoscopie sans lésion : quel geste ajouter ?",
    ["Biopsies d’une muqueuse d’aspect normal"],
    ["Éosinophiles", "Six prélèvements au moins"],
    "Geste",
    "L’œsophagite à éosinophiles peut être invisible à l’œil nu.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Biopsies d’une muqueuse d’aspect normal", "Dilatation d’emblée au ballonnet", "Sclérothérapie des plis œsophagiens", "Lavage au bleu de méthylène")))
C(Carte("v71-273-26", "273-08", "prises-en-charge", "Deux heures pour agir", "unique", 4,
    "Pile bouton bloquée dans l’œsophage : quelle prise en charge ?",
    ["Endoscopie urgente"],
    ["Brûlure en deux heures", "Double contour radiologique"],
    "Conduite",
    "Fistule et perforation peuvent survenir plus tard.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Endoscopie urgente", "Surveillance des selles", "Sirop vomitif", "Contrôle à 24 heures")))
C(Carte("v71-273-27", "273-08", "signes", "Trois passages étroits", "unique", 4,
    "Corps étranger œsophagien : où se bloque-t-il le plus souvent ?",
    ["Aux rétrécissements physiologiques"],
    ["Bouche de Killian", "Empreinte aortique"],
    "Siège",
    "Chez l’enfant, c’est souvent juste sous le cricoïde.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Aux rétrécissements physiologiques", "Au milieu du corps gastrique", "Au fond des sinus piriformes", "Dans un diverticule de Meckel")))
C(Carte("v71-273-28", "273-04", "imagerie", "Voir d’abord", "unique", 6,
    "Dysphagie : pourquoi le transit baryté ne remplace-t-il pas l’endoscopie ?",
    ["Il ne permet aucune biopsie"],
    ["Cancer, œsophagite", "Image en creux"],
    "Limite",
    "L’endoscopie reste donc le premier examen.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Il ne permet aucune biopsie", "Il irradie trop le cœur", "Il exige une anesthésie", "Il dure une journée entière")))
C(Carte("v71-273-29", "273-02", "etiologies", "Solides d’abord", "unique", 5,
    "Dysphagie aux solides puis aux liquides : quel type de lésion évoquer ?",
    ["Une sténose œsophagienne"],
    ["Progression en quelques semaines", "Endoscopie"],
    "Type",
    "Un trouble moteur bloque d’emblée solides et liquides.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Une sténose œsophagienne", "Une achalasie", "Une atteinte bulbaire", "Un reflux simple")))
C(Carte("v71-273-30", "273-02", "etiologies", "Avaler de travers", "unique", 5,
    "Sclérose latérale amyotrophique : quel type de dysphagie provoque-t-elle ?",
    ["Une dysphagie oropharyngée"],
    ["Toux au repas", "Atteinte bulbaire"],
    "Type",
    "Un AVC du tronc donne la même gêne.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+Une dysphagie oropharyngée", "Œsophagienne mécanique", "Œsophagienne motrice", "Œsophagienne inflammatoire")))
C(Carte("v71-273-31", "273-04", "imagerie", "Voir ne suffit pas", "unique", 6,
    "Sténose de l’œsophage vue au transit baryté : quel examen reste indispensable ?",
    ["L’endoscopie avec biopsies"],
    ["Nature histologique", "Cancer à écarter"],
    "Examen",
    "Le transit montre la forme, pas la nature.",
    ("Collégiale des universitaires en hépato-gastro-entérologie (CDU-HGE) · Référentiel, item 273 Dysphagie", "https://www.snfge.org"), saisie=unique("+L’endoscopie avec biopsies", "La manométrie", "La pH-métrie", "Le scanner cérébral")))
