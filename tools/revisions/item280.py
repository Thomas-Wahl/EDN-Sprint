"""Item 280 · Ascite."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CDU = ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org")
EASL = ("EASL Clinical Practice Guidelines for the management of patients with decompensated cirrhosis. J Hepatol 2018;69:406-60", "https://doi.org/10.1016/j.jhep.2018.03.024")

LOT = Lot(items=[280], theme={280: "gastro"}, icone={280: "stomach"}, etiquette={280: "Ascite"})
C = LOT.cartes.append

C(Carte("asci-def", "280-01", "maladies", "Définition de l’ascite", "single", 1,
    "Définition de l’ascite ?",
    ["Épanchement liquidien intrapéritonéal non sanglant"],
    ["Matité déclive", "Hémopéritoine"],
    "Définition",
    "L’ascite est un épanchement liquidien dans la cavité péritonéale, en dehors du sang (hémopéritoine) et du pus (péritonite purulente). Elle est détectable cliniquement au-delà d’environ 1,5 litre, par l’échographie dès 100 mL. Grades : 1 (vue seulement à l’échographie), 2 (distension modérée), 3 (ascite tendue).",
    EASL, saisie=unique("+Liquide intrapéritonéal non sanglant", "Épanchement sanguin intrapéritonéal", "Collection purulente", "Air libre dans le péritoine")))
C(Carte("asci-clinique", "280-01", "signes", "Signes cliniques de l’ascite", "multi", 1,
    "Signes cliniques d’une ascite de moyenne abondance ?",
    ["Matité déclive des flancs, concave vers le haut, signe du flot"],
    ["Hernie ombilicale", "Globe vésical"],
    "Examen",
    "Ascite : augmentation du volume abdominal, prise de poids, matité déclive des flancs mobile avec les changements de position, à limite supérieure concave vers le haut, tympanisme périombilical, signe du flot (ascite abondante), déplissement de l’ombilic, hernie ombilicale. Diagnostic différentiel : globe vésical, kyste ovarien géant (matité convexe vers le haut), obésité, météorisme.",
    CDU, saisie=multiple("+Matité déclive des flancs", "+Limite supérieure concave vers le haut", "+Signe du flot", "Matité convexe vers le haut", "Tympanisme des flancs", "Contracture abdominale")))
C(Carte("asci-causes", "280-02", "etiologies", "Deux causes les plus fréquentes", "multi", 1,
    "Deux causes les plus fréquentes d’ascite en France ?",
    ["Cirrhose et carcinose péritonéale"],
    ["Hypertension portale", "Cancer"],
    "Étiologies",
    "En France, la cirrhose est la première cause d’ascite (environ 80 %), suivie de la carcinose péritonéale (cancers digestifs, ovaire, sein). Autres causes : insuffisance cardiaque droite ou péricardite constrictive, syndrome de Budd-Chiari, tuberculose péritonéale, syndrome néphrotique, pancréatite, ascite chyleuse.",
    CDU, saisie=multiple("+Cirrhose", "+Carcinose péritonéale", "Tuberculose péritonéale", "Insuffisance cardiaque", "Syndrome néphrotique", "Pancréatite")))
C(Carte("asci-causes-mecanisme", "280-02", "etiologies", "Ascite et hypertension portale", "sort", 2,
    "Range chaque cause d’ascite selon le mécanisme.",
    ["Hypertension portale : cirrhose, Budd-Chiari, cœur droit ; péritonéale : carcinose, tuberculose"],
    ["Gradient", "Protides"],
    "Mécanismes",
    "Ascites liées à l’hypertension portale (liquide pauvre en protides chez le cirrhotique, gradient albumine sérum-ascite ≥ 11 g/L) : cirrhose, syndrome de Budd-Chiari, insuffisance cardiaque droite, péricardite constrictive. Ascites d’origine péritonéale (exsudat, gradient < 11 g/L) : carcinose, tuberculose péritonéale, ascite pancréatique. Syndrome néphrotique : hypoalbuminémie.",
    CDU, saisie=tri("Hypertension portale", "Atteinte péritonéale", a=["Cirrhose", "Syndrome de Budd-Chiari", "Insuffisance cardiaque droite"], b=["Carcinose péritonéale", "Tuberculose péritonéale", "Mésothéliome péritonéal"])))
C(Carte("asci-liquide", "280-03", "biologie", "Caractéristiques du liquide d’ascite", "match", 2,
    "Associe chaque résultat de ponction d’ascite à l’orientation.",
    ["PNN ≥ 250 : infection ; protides < 25 g/L : cirrhose ; triglycérides élevés : chyleuse"],
    ["Transsudat", "Exsudat"],
    "Liquide",
    "Liquide citrin pauvre en protides (< 25 g/L, transsudat) : cirrhose ; riche en protides (exsudat) : carcinose, tuberculose, cardiaque (paradoxalement riche). PNN ≥ 250/mm³ : infection spontanée du liquide d’ascite. Liquide lactescent riche en triglycérides : ascite chyleuse (lymphome, traumatisme). Liquide hémorragique : carcinose, traumatisme. Lymphocytose, protides élevés : tuberculose (ADA élevée). Cellules tumorales : carcinose.",
    CDU, saisie=appariement(("Polynucléaires neutrophiles ≥ 250/mm³", "Infection du liquide d’ascite"), ("Protides < 25 g/L, liquide citrin", "Ascite de cirrhose"), ("Liquide lactescent riche en triglycérides", "Ascite chyleuse"), ("Cellules malignes", "Carcinose péritonéale"))))
C(Carte("asci-demarche", "280-04", "prises-en-charge", "Démarche diagnostique devant une ascite", "order", 2,
    "Classe les étapes de la démarche devant une ascite récente.",
    ["Examen clinique, échographie, ponction exploratrice, analyses, bilan étiologique orienté"],
    ["Ponction systématique", "Hémoculture"],
    "Démarche",
    "Démarche : examen clinique (signes d’insuffisance hépatocellulaire et d’hypertension portale, signes cardiaques, masse, ganglion de Troisier) ; échographie abdominale pour confirmer et orienter (foie, veines hépatiques et porte) ; ponction exploratrice systématique (aspect, protides, albumine, cellules avec PNN, examen bactériologique avec ensemencement de flacons d’hémoculture, cytologie) ; bilan biologique (bilan hépatique, TP, albuminémie, créatinine) ; puis examens orientés : scanner, endoscopie, laparoscopie avec biopsies si doute (tuberculose, carcinose).",
    CDU, saisie=ordre("Examen clinique", "Échographie abdominale", "Ponction exploratrice", "Analyse du liquide", "Examens étiologiques orientés")))
C(Carte("asci-imagerie", "280-05", "imagerie", "Imagerie de première intention", "single", 1,
    "Examen d’imagerie de première intention devant une ascite ?",
    ["Échographie abdominale avec Doppler"],
    ["Foie dysmorphique", "Veines sus-hépatiques"],
    "Imagerie",
    "L’échographie abdominale avec Doppler est l’examen de première intention : elle confirme l’ascite (même de faible abondance), guide la ponction si besoin, et oriente vers la cause : foie dysmorphique de cirrhose, signes d’hypertension portale, thrombose porte ou des veines hépatiques (Budd-Chiari), carcinome hépatocellulaire, nodules péritonéaux, masse ovarienne. Le scanner vient en deuxième intention (carcinose, tumeur).",
    CDU, saisie=unique("+Échographie abdominale avec Doppler", "IRM pelvienne", "ASP", "TEP-scanner")))
C(Carte("asci-imagerie-suite", "280-05", "imagerie", "Signes échographiques orientant la cause", "match", 2,
    "Associe chaque signe échographique à la cause d’ascite évoquée.",
    ["Foie dysmorphique : cirrhose ; veines hépatiques non vues : Budd-Chiari ; nodules péritonéaux : carcinose"],
    ["Doppler", "Splénomégalie"],
    "Imagerie",
    "À l’échographie-Doppler : foie dysmorphique à contours bosselés, splénomégalie, circulation collatérale : cirrhose avec hypertension portale ; absence de flux dans les veines hépatiques : syndrome de Budd-Chiari ; épaississement ou nodules péritonéaux, masse ovarienne : carcinose ; veine cave inférieure et veines hépatiques dilatées : origine cardiaque.",
    CDU, saisie=appariement(("Foie dysmorphique, splénomégalie", "Cirrhose"), ("Absence de flux des veines hépatiques", "Syndrome de Budd-Chiari"), ("Nodules péritonéaux", "Carcinose péritonéale"), ("Veines hépatiques dilatées", "Insuffisance cardiaque droite"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "asci-def": "edn-280-01-v58",
    "asci-causes": "lot-280-02",
    "asci-liquide": "lot-280-03",
    "asci-demarche": "lot-280-04",
    "asci-imagerie": "lot-280-05"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("asci-v-budd", "280-05", "imagerie", "Échographie d’une ascite", "single", 6,
    "Ascite, échographie-Doppler : veines hépatiques non visibles. Cause ?",
    ["Syndrome de Budd-Chiari"],
    ["Thrombose", "Obstruction", "Flux"],
    "Retour veineux bloqué",
    "Échographie-Doppler en première intention : confirme l’ascite, recherche une dysmorphie hépatique (cirrhose), une hypertension portale, une thrombose porte, une absence de veines hépatiques (Budd-Chiari), un carcinome hépatocellulaire, une carcinose. Scanner en seconde intention.",
    CDU, saisie=unique("+Syndrome de Budd-Chiari", "Cirrhose alcoolique", "Carcinose péritonéale", "Insuffisance cardiaque")))
C(Carte("asci-v-echo", "280-05", "imagerie", "Imagerie de première intention de l’ascite", "truefalse", 6,
    "Imagerie de l’ascite : vrai ou faux ?",
    ["Échographie-Doppler en premier"],
    ["Ultrasons", "Flux", "Ligne"],
    "Première intention",
    "L’échographie abdominale avec Doppler est l’examen de première intention : elle détecte de faibles volumes d’ascite, guide la ponction, étudie le foie et la perméabilité des vaisseaux (porte, veines hépatiques). Le scanner vient en seconde intention.",
    EASL, saisie=vrai_faux("V L’échographie détecte de faibles volumes d’ascite | L’échographie méconnaît les faibles volumes d’ascite",
                           "V Le Doppler étudie la perméabilité portale | Le Doppler étudie la perméabilité biliaire",
                           "F Le scanner est l’examen de première intention | L’échographie est l’examen de première intention")))
C(Carte("asci-v-carcino", "280-02", "etiologies", "Causes d’ascite", "single", 6,
    "Ascite sans cirrhose, gradient d’albumine < 11 g/L, cellules atypiques. Cause ?",
    ["Carcinose péritonéale"],
    ["Ovaire", "Cytologie", "Exsudat"],
    "Péritoine malade",
    "En France, les deux causes les plus fréquentes d’ascite sont la cirrhose (hypertension portale, gradient albumine sérum-ascite ≥ 11 g/L) et la carcinose péritonéale (gradient < 11 g/L, cellules malignes). Autres : insuffisance cardiaque, Budd-Chiari, tuberculose, syndrome néphrotique, pancréatite.",
    CDU, saisie=unique("+Carcinose péritonéale", "Cirrhose hépatique décompensée", "Insuffisance cardiaque droite", "Syndrome néphrotique")))
C(Carte("asci-v-def", "280-01", "maladies", "Définition de l’ascite", "truefalse", 5,
    "Ascite : vrai ou faux ?",
    ["Liquide intrapéritonéal non sanglant"],
    ["Péritoine", "Percussion", "Sang"],
    "Définition",
    "Ascite : épanchement liquidien non sanglant dans la cavité péritonéale. Cliniquement : matité déclive des flancs, concave vers le haut, mobile, signe du flot. Un hémopéritoine n’est pas une ascite.",
    CDU, saisie=vrai_faux("V L’ascite est un épanchement intrapéritonéal | L’ascite est un épanchement rétropéritonéal",
                          "V La matité des flancs est concave vers le haut | La matité des flancs est convexe vers le haut",
                          "F Un hémopéritoine est une ascite | Un hémopéritoine n’est pas une ascite")))
C(Carte("asci-v-ila", "280-03", "biologie", "Liquide d’ascite", "single", 6,
    "Ponction d’ascite : 400 polynucléaires/mm³ chez un cirrhotique. Diagnostic ?",
    ["Infection d’ascite"],
    ["Seuil", "Céfotaxime", "Albumine IV"],
    "Au-delà de 250",
    "Liquide d’ascite : PNN ≥ 250/mm³ = infection (C3G et albumine), protides < 25 g/L évoquent une cirrhose (gradient ≥ 11 g/L), liquide riche en protides et cellules malignes : carcinose, triglycérides élevés : ascite chyleuse, lymphocytes et protides élevés : tuberculose.",
    EASL, saisie=unique("+Infection d’ascite", "Carcinose péritonéale", "Ascite chyleuse", "Tuberculose péritonéale")))
C(Carte("asci-w-img-signes", "280-05", "imagerie", "Imagerie de l’ascite", "single", 6,
    "Échographie devant une ascite : signe orientant vers une cirrhose ?",
    ["Foie dysmorphique à contours bosselés"],
    ["Hypertrophie du lobe caudé", "Surface", "Atrophie"],
    "Morphologie hépatique",
    "L’échographie-Doppler confirme l’ascite et oriente : foie dysmorphique bosselé, splénomégalie, signes d’hypertension portale (cirrhose) ; veines hépatiques non visibles (Budd-Chiari) ; nodules péritonéaux (carcinose).",
    CDU, saisie=unique("+Foie dysmorphique à contours bosselés", "Foie normal", "Vésicule lithiasique", "Kyste rénal")))
C(Carte("asci-w-img-faible", "280-05", "imagerie", "Imagerie de l’ascite", "single", 6,
    "Ascite de faible abondance non détectable cliniquement : examen la mettant en évidence ?",
    ["Échographie abdominale"],
    ["Cul-de-sac", "Morison", "Seuil de détection"],
    "Sensibilité",
    "L’échographie détecte une ascite dès 100 mL environ, alors que l’examen clinique nécessite plusieurs litres ; c’est l’examen de première intention.",
    CDU, saisie=unique("+Échographie abdominale", "Radiographie de l’abdomen", "Examen clinique", "IRM hépatique avec injection de gadolinium")))
C(Carte("asci-w-img-pct", "280-05", "methodologie", "Ponction d’ascite", "single", 6,
    "Ponction d’ascite exploratrice : site habituel ?",
    ["Fosse iliaque gauche"],
    ["Côlon", "Repère", "Épigastrique"],
    "Ligne ombilic-épine",
    "La ponction exploratrice se fait en fosse iliaque gauche (union tiers externe-deux tiers internes de la ligne ombilic-épine iliaque), à distance des cicatrices, sous échoguidage si besoin.",
    EASL, saisie=unique("+Fosse iliaque gauche", "Hypochondre droit", "Région sus-pubienne", "Épigastre")))
C(Carte("asci-w-cause-gasa", "280-02", "biologie", "Causes d’ascite", "single", 6,
    "Gradient d’albumine sérum-ascite ≥ 11 g/L : mécanisme ?",
    ["Hypertension portale"],
    ["Cirrhose", "Gradient", "Albumine"],
    "Pression",
    "Gradient d’albumine sérum-ascite ≥ 11 g/L : hypertension portale (cirrhose, Budd-Chiari, insuffisance cardiaque droite). < 11 g/L : carcinose, tuberculose, pancréatite, syndrome néphrotique.",
    EASL, saisie=unique("+Hypertension portale", "Carcinose péritonéale", "Tuberculose péritonéale", "Pancréatite chronique calcifiante")))
C(Carte("asci-w-cause-cyto", "280-02", "biologie", "Causes d’ascite", "single", 6,
    "Ascite exsudative avec cellules malignes à la cytologie : cause ?",
    ["Carcinose péritonéale"],
    ["Ovaire", "Côlon", "Estomac"],
    "Cause néoplasique",
    "La carcinose péritonéale, deuxième cause d’ascite en France, donne une ascite riche en protides avec gradient d’albumine bas ; la cytologie peut retrouver des cellules malignes (ovaire, côlon, estomac, pancréas).",
    CDU, saisie=unique("+Carcinose péritonéale", "Cirrhose", "Insuffisance cardiaque", "Syndrome néphrotique avec hypoalbuminémie")))
C(Carte("asci-w-cause-cardio", "280-02", "etiologies", "Causes d’ascite", "single", 6,
    "Ascite avec turgescence jugulaire et reflux hépatojugulaire : cause ?",
    ["Insuffisance cardiaque droite"],
    ["Veines jugulaires", "Foie de stase", "Pression"],
    "Origine post-sinusoïdale",
    "L’insuffisance cardiaque droite ou la péricardite constrictive donnent une ascite par hypertension post-sinusoïdale (gradient ≥ 11 g/L, protides souvent > 25 g/L).",
    CDU, saisie=unique("+Insuffisance cardiaque droite", "Cirrhose", "Carcinose", "Tuberculose péritonéale")))
C(Carte("asci-w-def-clin", "280-01", "signes", "Diagnostic clinique de l’ascite", "single", 6,
    "Ascite de moyenne abondance : signe de percussion ?",
    ["Matité déclive des flancs"],
    ["Concavité", "Mobile", "Décubitus"],
    "Percussion",
    "L’ascite donne une matité déclive des flancs, concave vers le haut, mobile avec la position, et un signe du flot ; une ascite de faible abondance est cliniquement indétectable.",
    CDU, saisie=unique("+Matité déclive des flancs", "Tympanisme diffus", "Matité ombilicale", "Matité isolée")))
C(Carte("asci-w-def-hemo", "280-01", "maladies", "Définition de l’ascite", "single", 6,
    "Épanchement péritonéal sanglant après traumatisme : ascite ?",
    ["Non, hémopéritoine"],
    ["Sang", "Traumatisme", "Définition"],
    "Liquide non sanglant",
    "L’ascite est un épanchement liquidien intrapéritonéal non sanglant ; un épanchement sanglant est un hémopéritoine, un épanchement de bile un cholépéritoine.",
    CDU, saisie=unique("+Non, hémopéritoine", "Non, chylothorax", "Oui, ascite chyleuse", "Oui, ascite cirrhotique décompensée")))
C(Carte("asci-w-liq-proti", "280-03", "biologie", "Liquide d’ascite", "single", 6,
    "Ascite du cirrhotique : taux de protides habituel ?",
    ["Moins de 25 g/L"],
    ["Transsudat", "Pauvre", "Risque infectieux"],
    "Transsudat",
    "L’ascite cirrhotique est pauvre en protides (< 25 g/L, transsudat) ; < 15 g/L expose à l’infection spontanée. > 25 g/L : carcinose, tuberculose, cause cardiaque.",
    EASL, saisie=unique("+Moins de 25 g/L", "Plus de 50 g/L", "Plus de 100 g/L", "Comme le sérum")))
C(Carte("asci-w-demarche", "280-04", "methodologie", "Démarche diagnostique", "single", 6,
    "Première ascite : examen à réaliser en première intention avec l’échographie ?",
    ["Ponction exploratrice"],
    ["Liquide", "Analyse", "Cytologie"],
    "Analyse du liquide",
    "Toute première ascite (ou toute décompensation) justifie une ponction exploratrice : aspect, protides, albumine (gradient), PNN, culture en flacons d’hémoculture, cytologie.",
    EASL, saisie=unique("+Ponction exploratrice", "Laparoscopie", "Biopsie hépatique", "Scanner injecté")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("asci-u-def1", "280-01", "seuils", "Ascite cliniquement détectable", "value", 5,
    "Ascite : volume à partir duquel elle devient cliniquement détectable (L) ?",
    ["1,5 L"],
    ["Matité", "Flancs", "Échographie"],
    "Seuil clinique",
    "L’ascite est un épanchement liquidien dans la cavité péritonéale ; elle devient détectable cliniquement au-delà d’environ 1,5 litre (matité déclive des flancs) ; une ascite de faible abondance n’est visible qu’à l’échographie.",
    CDU, saisie=curseur("Volume (L)", 1.5, 0.5, 5, 0.5, "L")))
C(Carte("asci-u-def2", "280-01", "maladies", "Définition de l’ascite", "truefalse", 5,
    "Ascite : vrai ou faux ?",
    ["Liquide péritonéal, hors sang et bile"],
    ["Péritoine", "Épanchement", "Différentiel"],
    "Définition",
    "L’ascite est un épanchement liquidien non sanglant et non biliaire de la cavité péritonéale (un épanchement de sang est un hémopéritoine, de bile un cholépéritoine) ; diagnostics différentiels de l’augmentation du volume abdominal : obésité, globe vésical, kyste ovarien géant.",
    CDU, saisie=vrai_faux("V Un épanchement de bile est un cholépéritoine | Un épanchement de bile est une ascite biliaire banale",
                          "V Une ascite de faible abondance peut être indétectable cliniquement | Une ascite de 300 mL est palpable à l’examen",
                          "V Un kyste ovarien géant peut simuler une ascite | Un kyste ovarien donne une matité déclive mobile")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("asci-s-dem1", "280-04", "biologie", "Culture du liquide d’ascite", "single", 5,
    "Ponction d’ascite : modalité d’ensemencement augmentant la sensibilité ?",
    ["Flacons d’hémoculture au lit"],
    ["Bactériologie", "Inoculation", "Infection"],
    "Démarche",
    "Ponction exploratrice de toute ascite récente : protides, numération (PNN > 250/mm³ = infection), examen bactériologique avec ensemencement de flacons d’hémoculture au lit, cytologie ; échographie ; laparoscopie avec biopsies péritonéales si doute (carcinose, tuberculose).",
    EASL, saisie=unique("+Flacons d’hémoculture au lit", "Tube sec envoyé le lendemain", "Écouvillon sec", "Congélation")))
C(Carte("asci-s-dem2", "280-04", "imagerie", "Laparoscopie", "single", 6,
    "Ascite exsudative lymphocytaire inexpliquée : examen de recours ?",
    ["Laparoscopie avec biopsies"],
    ["Péritoine", "Tuberculose", "Carcinose"],
    "Recours",
    "Devant une ascite exsudative inexpliquée après ponction et imagerie, la laparoscopie avec biopsies péritonéales recherche une carcinose ou une tuberculose péritonéale.",
    EASL, saisie=unique("+Laparoscopie avec biopsies", "Ponction-biopsie hépatique", "Coloscopie", "Échographie de contrôle")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("asci-i-liq1", "280-03", "biologie", "Liquide d’ascite : interprétation", "match", 4,
    "Résultat du liquide d’ascite et cause : appariez.",
    ["Appariement"],
    ["Gradient", "Protides"],
    "Ascite",
    "Gradient albumine sérum-ascite ≥ 11 g/L : hypertension portale (cirrhose, cause cardiaque si protides élevés). Gradient < 11 g/L : carcinose, tuberculose, pancréatique. Protides < 15 g/L : exposent à l’infection spontanée. Liquide chyleux : lymphome, atteinte lymphatique.",
    EASL, saisie=appariement(("Gradient ≥ 11 g/L, protides bas", "Cirrhose"), ("Gradient ≥ 11 g/L, protides élevés", "Cause cardiaque"), ("Gradient < 11 g/L, lymphocytes", "Tuberculose"), ("Liquide chyleux", "Lymphome"))))

# --- couverture 2026-12 (vague 22) ---
C(Carte("asci-c-dem1", "280-04", "prises-en-charge", "Démarche devant une ascite", "order", 3,
    "Ascite : démarche diagnostique ?",
    ["Examen clinique", "Échographie abdominale", "Ponction d’ascite", "Laparoscopie si exsudat inexpliqué"],
    ["Péritoine", "Démarche"],
    "Étapes",
    "Examen clinique (signes d’insuffisance hépatocellulaire, d’hypertension portale, ganglion de Troisier), échographie (Doppler des veines hépatiques et porte), ponction exploratrice systématique ; devant une ascite exsudative inexpliquée après ponction, la laparoscopie avec biopsies péritonéales recherche une carcinose ou une tuberculose.",
    CDU, saisie=ordre("Examen clinique", "Échographie abdominale", "Ponction d’ascite", "Laparoscopie si exsudat inexpliqué")))
C(Carte("asci-c-dem2", "280-04", "signes", "Clinique d’une ascite", "match", 3,
    "Signe clinique et orientation de l’ascite : appariez.",
    ["Appariement"],
    ["Péritoine", "Examen"],
    "Orientation",
    "Angiomes stellaires, ictère : insuffisance hépatocellulaire (cirrhose). Circulation veineuse collatérale, splénomégalie : hypertension portale. Ganglion de Troisier : néoplasie digestive (carcinose). Turgescence jugulaire : cause cardiaque.",
    CDU, saisie=appariement(("Angiomes stellaires", "Insuffisance hépatocellulaire"), ("Splénomégalie", "Hypertension portale"), ("Ganglion de Troisier", "Carcinose"), ("Turgescence jugulaire", "Cause cardiaque"))))
C(Carte("asci-c-dem3", "280-04", "prises-en-charge", "Ascite exsudative inexpliquée", "unique", 4,
    "Ascite exsudative sans cause après ponction : examen ?",
    ["Laparoscopie avec biopsies"],
    ["Péritoine", "Carcinose"],
    "Exploration",
    "Devant une ascite exsudative inexpliquée après ponction, la laparoscopie avec biopsies péritonéales recherche une carcinose ou une tuberculose péritonéale.",
    CDU, saisie=unique("+Laparoscopie avec biopsies", "Paracentèse évacuatrice répétée", "Scintigraphie", "Coloscopie virtuelle")))
C(Carte("asci-c-dem4", "280-04", "imagerie", "Doppler et ascite", "unique", 3,
    "Ascite d’apparition brutale, foie douloureux : diagnostic à chercher au Doppler ?",
    ["Syndrome de Budd-Chiari"],
    ["Veines", "Foie"],
    "Imagerie",
    "Le Doppler des veines hépatiques recherche un syndrome de Budd-Chiari (thrombose des veines hépatiques) devant une ascite avec hépatomégalie douloureuse.",
    EASL, saisie=unique("+Syndrome de Budd-Chiari", "Cholécystite", "Pancréatite", "Appendicite")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("asci-z2-pc1", "280-02", "etiologies", "Ascite cardiaque", "unique", 3,
    "Péricardite constrictive : caractéristique de l’ascite ?",
    ["Gradient élevé, riche en protides"],
    ["Péritoine", "Cœur"],
    "Gradient",
    "L’insuffisance cardiaque droite et la péricardite constrictive donnent une ascite par hypertension post-sinusoïdale : gradient albumine sérum-ascite ≥ 11 g/L mais liquide riche en protides (> 25 g/L), contrairement au liquide pauvre en protides chez le cirrhotique. Carcinose péritonéale (deuxième cause d’ascite en France) : gradient bas, cytologie maligne.",
    EASL, saisie=unique("+Gradient élevé, riche en protides", "Gradient bas et liquide pauvre en protides", "Chyleuse", "Hémorragique")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("asci-a3-pnn1", "280-04", "biologie", "Liquide d’ascite : infection", "unique", 2,
    "Liquide d’ascite : seuil de PNN définissant l’infection ?",
    ["> 250/mm³"],
    ["Ponction", "Cirrhose"],
    "Seuil",
    "Première ascite : examen clinique, échographie, ponction (protides, PNN, cytologie, flacons d’hémoculture au lit). PNN > 250/mm³ = infection. Doppler des veines hépatiques (Budd-Chiari). Circulation veineuse collatérale : hypertension portale. Exsudat lymphocytaire inexpliqué : laparoscopie (tuberculose péritonéale, carcinose, néoplasie digestive).",
    EASL, saisie=unique("+> 250/mm³", "> 50/mm³", "> 1 000/mm³", "> 10 000/mm³")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("asci-g3-gr1", "280-04", "biologie", "Ascite : gradient d’albumine", "unique", 3,
    "Gradient d’albumine sérum-ascite ≥ 11 g/L : orientation ?",
    ["Hypertension portale"],
    ["Ascite", "Ponction"],
    "Gradient",
    "Ponction d’ascite : aspect, protides, albumine, PNN (> 250/mm³ : infection), examen bactériologique en flacons d’hémoculture, cytologie ; gradient d’albumine sérum-ascite ≥ 11 g/L : hypertension portale (cirrhose, insuffisance cardiaque, Budd-Chiari) ; < 11 g/L : carcinose, tuberculose, pancréatique.",
    EASL, saisie=unique("+Hypertension portale", "Carcinose péritonéale", "Tuberculose péritonéale", "Ascite pancréatique")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("asci-k3-cau1", "280-02", "etiologies", "Ascite : causes fréquentes", "truefalse", 2,
    "Causes d’ascite : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ventre", "Liquide"],
    "Gradient",
    "Les deux causes les plus fréquentes d’ascite sont la cirrhose (liquide pauvre en protides, gradient albumine sérum-ascite ≥ 11 g/L) et la carcinose péritonéale (deuxième cause d’ascite en France ; cancers digestifs, ovaire ; cytologie pouvant retrouver des cellules malignes) ; l’insuffisance cardiaque droite et la péricardite constrictive donnent une ascite par hypertension post-sinusoïdale (gradient ≥ 11 g/L mais liquide riche en protides).",
    CDU, saisie=vrai_faux("V Carcinose : deuxième cause en France | Carcinose : cause exceptionnelle", "V Cirrhose : liquide pauvre en protides | Cirrhose : liquide riche en protides", "F Péricardite constrictive : liquide pauvre en protides | Péricardite constrictive : liquide riche en protides")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("asci-m3-dem1", "280-04", "biologie", "Ascite : démarche", "truefalse", 2,
    "Démarche diagnostique devant une ascite : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ascite", "Foie"],
    "Démarche",
    "Démarche : ponction exploratrice systématique : protéines, gradient d’albumine sérum-ascite (≥ 11 g/L : hypertension portale), polynucléaires neutrophiles, examen bactériologique avec ensemencement de flacons d’hémoculture, cytologie ; échographie hépatique ; le Doppler des veines hépatiques recherche un syndrome de Budd-Chiari ; ascite exsudative : néoplasie digestive (carcinose), tuberculose péritonéale ; circulation veineuse collatérale : hypertension portale.",
    EASL, saisie=vrai_faux("V Gradient ≥ 11 g/L : hypertension portale | Gradient ≥ 11 g/L : carcinose péritonéale", "V Ensemencement en flacons d’hémoculture | Culture en tube sec sans flacon", "F Doppler des veines hépatiques : recherche de thrombose porte isolée | Doppler des veines hépatiques : recherche de Budd-Chiari")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("asci-r3-vol1", "280-01", "seuils", "Ascite : seuil échographique", "unique", 2,
    "Ascite : volume minimal détectable à l’échographie ?",
    ["Environ 100 mL"],
    ["Péritoine", "Échographie"],
    "Seuil",
    "Ascite : épanchement liquidien non sanglant du péritoine ; vue seulement à l’échographie (dès 100 mL) quand elle est minime, distension modérée avec matité des flancs quand elle est de moyenne abondance, abdomen tendu si elle est abondante ; diagnostics différentiels de l’augmentation du volume abdominal : obésité, globe vésical, kyste ovarien, météorisme.",
    CDU, saisie=unique("+Environ 100 mL", "Environ 1,5 L", "Environ 5 L", "Environ 10 mL seulement")))

# --- questions nouvelles v69 ---
C(Carte("v69-280-01", "280-02", "sante-publique", "Part de la cirrhose", "unique", 4,
    "En France, quelle part des ascites vient d’une cirrhose ?",
    ["Environ 80 %"],
    ["Première cause", "Loin devant le cancer"],
    "Quatre sur cinq",
    "La cirrhose explique environ 80 % des ascites en France, la carcinose péritonéale environ 10 % ; le reste : cœur, tuberculose, pancréas.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Environ 80 %", "Environ 10 %", "Environ 30 %", "100 %")))
C(Carte("v69-280-02", "280-05", "imagerie", "Ascite d’origine cardiaque", "unique", 6,
    "Ascite d’origine cardiaque : quel aspect des veines hépatiques au Doppler ?",
    ["Dilatées"],
    ["Veine cave large", "Foie congestif"],
    "Pression droite élevée",
    "Veine cave et veines hépatiques larges, peu variables avec la respiration, orientent vers le cœur droit ; veines invisibles, vers un Budd-Chiari.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Dilatées", "Absentes", "Filiformes", "Calcifiées")))
C(Carte("v69-280-03", "280-05", "imagerie", "Grand épiploon épaissi", "unique", 6,
    "Carcinose au scanner : quel aspect prend le grand épiploon ?",
    ["Aspect en gâteau"],
    ["Nodules du péritoine", "Ascite cloisonnée"],
    "Plaque épaisse",
    "L’infiltration tumorale épaissit l’épiploon en « gâteau » ; avec nodules péritonéaux et ascite, elle oriente vers un cancer de l’ovaire ou digestif.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Aspect en gâteau", "Image en cocarde", "Signe du halo", "Croissant gazeux")))
C(Carte("v69-280-04", "280-05", "imagerie", "Tronc porte sans flux", "unique", 5,
    "Ascite, Doppler sans flux dans le tronc porte : quelle cause ?",
    ["Thrombose portale"],
    ["Cirrhose ou syndrome myéloprolifératif", "Varices possibles"],
    "Caillot",
    "Une thrombose de la veine porte peut décompenser une cirrhose ou révéler une thrombophilie ; Budd-Chiari touche les veines hépatiques.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Thrombose portale", "Syndrome de Budd-Chiari", "Péricardite constrictive", "Syndrome néphrotique")))
C(Carte("v69-280-05", "280-05", "imagerie", "Ascite et ovaires", "unique", 5,
    "Ascite chez une femme sans maladie du foie : quelle imagerie du pelvis ajouter ?",
    ["Échographie endovaginale"],
    ["CA-125 élevé", "Masse annexielle"],
    "Chercher une tumeur de l’ovaire",
    "Une ascite riche en protides avec foie normal fait chercher un cancer de l’ovaire : échographie pelvienne puis IRM et scanner.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Échographie endovaginale", "Hystérographie", "Radiographie du bassin", "Coloscopie")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-280-01", "280-01", "maladies", "Ascite", "unique", 4,
    "Comment nommer un épanchement péritonéal riche en triglycérides ?",
    ["Ascite chyleuse"],
    ["Aspect laiteux", "Lymphatiques"],
    "Diagnostic",
    "Liquide lactescent, triglycérides > 1,1 g/L : obstacle ou brèche lymphatique.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Ascite chyleuse", "Cholépéritoine postopératoire", "Hémopéritoine", "Pneumopéritoine")))
C(Carte("v70-280-02", "280-01", "signes", "Ascite", "unique", 4,
    "Ascite tendue : quelle gêne fonctionnelle apparaît ?",
    ["Dyspnée"],
    ["Diaphragme refoulé", "Ponction évacuatrice"],
    "Sémiologie",
    "La distension abdominale refoule les coupoles et limite l’inspiration.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Dyspnée", "Polyurie nocturne", "Vision floue", "Claudication des mollets")))
C(Carte("v70-280-03", "280-01", "signes", "Ascite", "unique", 5,
    "Signe du flot : que doit faire l’aide pendant la manœuvre ?",
    ["Main sur la ligne médiane"],
    ["Onde transmise", "Ascite abondante"],
    "Geste",
    "Une main posée sur la ligne blanche bloque la transmission par la paroi graisseuse.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Main sur la ligne médiane", "Appui sur le foie", "Compression des mollets", "Soulèvement des jambes")))
C(Carte("v70-280-04", "280-01", "signes", "Ascite", "unique", 4,
    "Gros ventre tympanique partout : quel diagnostic plutôt qu’une ascite ?",
    ["Météorisme"],
    ["Gaz digestifs", "Percussion sonore"],
    "Sémiologie",
    "Le tympanisme diffus traduit l’air ; la matité déclive traduit le liquide.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Météorisme", "Hépatomégalie", "Globe vésical", "Fibrome géant")))
C(Carte("v70-280-05", "280-01", "signes", "Ascite", "unique", 5,
    "Matité abdominale centrale et flancs sonores : que faut-il évoquer ?",
    ["Kyste ovarien ou globe"],
    ["Convexité vers le haut", "Pelvis"],
    "Sémiologie",
    "Inverse de l’ascite : matité médiane à convexité supérieure.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Kyste ovarien ou globe", "Ascite de grande abondance", "Occlusion du côlon", "Pneumopéritoine")))
C(Carte("v70-280-06", "280-02", "etiologies", "Ascite", "unique", 4,
    "Ascite en France : première cause ?",
    ["Cirrhose"],
    ["Hypertension portale", "Alcool"],
    "Étiologie",
    "La cirrhose explique environ 80 % des ascites, devant la carcinose.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Cirrhose", "Insuffisance cardiaque", "Syndrome néphrotique", "Pancréatite chronique")))
C(Carte("v70-280-07", "280-02", "etiologies", "Ascite", "unique", 5,
    "Ascite fébrile lymphocytaire chez un migrant : quelle cause ?",
    ["Tuberculose péritonéale"],
    ["Exsudat", "ADA élevée"],
    "Étiologie",
    "Liquide riche en protides et lymphocytes, granulations péritonéales en cœlioscopie.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Tuberculose péritonéale", "Infection spontanée à E. coli", "Carcinose ovarienne", "Budd-Chiari")))
C(Carte("v70-280-08", "280-02", "etiologies", "Ascite", "unique", 5,
    "Ascite avec protéinurie massive et albumine basse : quelle cause ?",
    ["Syndrome néphrotique"],
    ["Gradient bas", "Œdèmes"],
    "Étiologie",
    "Baisse de la pression oncotique : gradient < 11 g/L et liquide pauvre en protides.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Syndrome néphrotique", "Cirrhose compensée", "Acidose tubulaire", "Carcinose gastrique")))
C(Carte("v70-280-09", "280-02", "etiologies", "Ascite", "unique", 5,
    "Femme de 60 ans, ascite et masse annexielle : quel cancer ?",
    ["Ovaire"],
    ["CA 125", "Carcinose"],
    "Étiologie",
    "Le cancer de l’ovaire est la première cause de carcinose révélatrice chez la femme.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Ovaire", "Endomètre superficiel", "Vessie", "Sein lobulaire")))
C(Carte("v70-280-10", "280-02", "etiologies", "Ascite", "unique", 5,
    "Ascite douloureuse riche en amylase : quelle cause ?",
    ["Fistule pancréatique"],
    ["Buveur", "Wirsung"],
    "Étiologie",
    "La rupture canalaire déverse du suc pancréatique dans le péritoine.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Fistule pancréatique", "Ulcère gastrique cicatrisé", "Hépatite virale", "Hernie étranglée")))
C(Carte("v70-280-11", "280-02", "mecanismes", "Ascite", "unique", 5,
    "Ascite du cirrhotique : quel système hormonal retient le sel ?",
    ["Rénine-angiotensine-aldostérone"],
    ["Vasodilatation splanchnique", "Spironolactone"],
    "Mécanisme",
    "L’hypovolémie efficace active le SRAA : rétention rénale de sodium.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Rénine-angiotensine-aldostérone", "Hormone de croissance et IGF-1", "Prolactine", "Peptide natriurétique")))
C(Carte("v70-280-12", "280-03", "biologie", "Ascite", "unique", 5,
    "Ponction d’ascite : sur quel support ensemencer la culture ?",
    ["Flacons d’hémoculture"],
    ["Au lit du malade", "Rendement augmenté"],
    "Biologie",
    "L’ensemencement immédiat augmente la rentabilité bactériologique.",
    ("EASL Clinical Practice Guidelines for the management of patients with decompensated cirrhosis. J Hepatol 2018;69:406-60", "https://doi.org/10.1016/j.jhep.2018.03.024"), saisie=unique("+Flacons d’hémoculture", "Écouvillon sec", "Tube citraté", "Milieu de Sabouraud seul")))
C(Carte("v70-280-13", "280-03", "biologie", "Ascite", "unique", 5,
    "Ascite infectée à plusieurs germes, glucose bas : que craindre ?",
    ["Perforation digestive"],
    ["Péritonite secondaire", "Scanner"],
    "Complication",
    "Flore polymicrobienne, glucose bas, LDH hauts : péritonite secondaire.",
    ("EASL Clinical Practice Guidelines for the management of patients with decompensated cirrhosis. J Hepatol 2018;69:406-60", "https://doi.org/10.1016/j.jhep.2018.03.024"), saisie=unique("+Perforation digestive", "Infection spontanée banale", "Contamination cutanée", "Tuberculose")))
C(Carte("v70-280-14", "280-05", "imagerie", "Ascite", "unique", 4,
    "Échographie d’ascite : où le liquide apparaît-il en premier chez un patient couché ?",
    ["Espace de Morison"],
    ["Entre foie et rein droit", "Douglas aussi"],
    "Imagerie",
    "Le récessus hépato-rénal et le cul-de-sac de Douglas sont les plus déclives.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Espace de Morison", "Loge splénique haute", "Ligament falciforme", "Sous l’ombilic")))
C(Carte("v70-280-15", "280-05", "imagerie", "Ascite", "unique", 5,
    "Ascite sans maladie du foie ni du cœur : quel examen après l’échographie ?",
    ["Scanner thoraco-abdomino-pelvien"],
    ["Recherche d’un primitif", "Péritoine"],
    "Exploration",
    "Le scanner cherche un cancer et des nodules péritonéaux.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Scanner thoraco-abdomino-pelvien", "Coronarographie", "Doppler carotidien", "Scintigraphie rénale")))
C(Carte("v70-280-16", "280-05", "signes", "Ascite", "unique", 5,
    "Ponction d’ascite et TP à 40 % : faut-il transfuser du plasma avant ?",
    ["Non, geste à faible risque"],
    ["Hématome rare", "Aiguille fine"],
    "Principe",
    "Aucune correction systématique de l’hémostase avant une ponction d’ascite.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Non, geste à faible risque", "Non, sauf si plaquettes hautes", "Oui, systématiquement", "Oui, une heure avant")))
C(Carte("v70-280-17", "280-05", "imagerie", "Ascite", "unique", 5,
    "Ascite cardiaque : quel examen confirme la cause ?",
    ["Échocardiographie"],
    ["Ventricule droit, péricarde", "Veine cave dilatée"],
    "Exploration",
    "L’ETT cherche dysfonction droite, HTAP ou constriction péricardique.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Échocardiographie", "Fibroscopie", "Biopsie hépatique", "Épreuve d’effort")))
C(Carte("v70-280-18", "280-05", "imagerie", "Ascite", "unique", 5,
    "Budd-Chiari : quel vaisseau est obstrué ?",
    ["Veines hépatiques"],
    ["Caudé hypertrophié", "Thrombophilie"],
    "Imagerie",
    "L’obstacle au retour veineux sus-hépatique crée ascite, douleur et gros foie.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Veines hépatiques", "Artère hépatique propre", "Canal cholédoque", "Veine splénique")))
C(Carte("v70-280-19", "280-05", "imagerie", "Ascite", "unique", 5,
    "Où piquer pour ponctionner une ascite exploratrice ?",
    ["Tiers externe gauche"],
    ["Ligne ombilic-épine iliaque", "Matité"],
    "Imagerie",
    "Union tiers moyen-tiers externe de la ligne ombilic-épine iliaque antéro-supérieure gauche.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Tiers externe gauche", "Ombilic en plein centre", "Hypochondre droit", "Ligne blanche épigastrique")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-280-20", "280-03", "biologie", "Ascite", "unique", 7,
    "Ascite à protides > 25 g/L et gradient élevé : quelle cause ?",
    ["Cardiaque"],
    ["Péricardite constrictive", "Budd-Chiari aussi"],
    "Biologie",
    "La cirrhose donne des protides bas.",
    ("EASL Clinical Practice Guidelines for the management of patients with decompensated cirrhosis. J Hepatol 2018;69:406-60", "https://doi.org/10.1016/j.jhep.2018.03.024"), saisie=unique("+Cardiaque", "Cirrhose", "Carcinose", "Tuberculose")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-280-21", "280-03", "complications", "Ascite", "unique", 7,
    "Ascite soudain sanglante chez un cirrhotique : quelle cause ?",
    ["CHC rompu"],
    ["Douleur brutale", "Chute d’hémoglobine"],
    "Complication",
    "Angioscanner puis embolisation.",
    ("EASL Clinical Practice Guidelines for the management of patients with decompensated cirrhosis. J Hepatol 2018;69:406-60", "https://doi.org/10.1016/j.jhep.2018.03.024"), saisie=unique("+CHC rompu", "Hernie ombilicale", "Syndrome néphrotique", "Tuberculose")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-280-22", "280-01", "scores", "Ascite", "unique", 7,
    "Ascite de grade 1 : comment est-elle découverte ?",
    ["À l’échographie seulement"],
    ["Faible volume", "Pas de traitement diurétique"],
    "Évaluation",
    "Grade 2 : modérée ; grade 3 : tendue.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+À l’échographie seulement", "À l’inspection", "À la palpation", "Par le signe du glaçon")))
C(Carte("v70-280-23", "280-01", "complications", "Ascite", "unique", 7,
    "Ascite : quelle complication pariétale surveiller ?",
    ["Hernie ombilicale"],
    ["Rupture ou étranglement", "Pression abdominale"],
    "Repère",
    "Traiter l’ascite avant de l’opérer.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Hernie ombilicale", "Éventration lombaire", "Abcès de paroi", "Diastasis fémoral")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-280-24", "280-01", "maladies", "Ascite", "unique", 7,
    "Ascite réfractaire : quelle définition simple ?",
    ["Résiste au traitement diurétique"],
    ["Doses maximales ou intolérance", "Régime désodé suivi"],
    "Diagnostic",
    "Penser à la greffe.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Résiste au traitement diurétique", "Récidive une fois", "Liquide sanglant", "Dépasse 10 litres")))
C(Carte("v70-280-25", "280-02", "etiologies", "Ascite", "unique", 7,
    "Ascite et goitre avec thyroïde lente : quelle cause rare ?",
    ["Hypothyroïdie"],
    ["Liquide riche en protéines", "Régression sous lévothyroxine"],
    "Étiologie",
    "Myxœdème sévère.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Hypothyroïdie", "Hyperparathyroïdie", "Diabète", "Maladie de Cushing")))
C(Carte("v70-280-26", "280-02", "etiologies", "Ascite", "unique", 7,
    "Ascite et épanchement pleural par tumeur bénigne de l’ovaire : quel syndrome ?",
    ["Syndrome de Demons-Meigs"],
    ["Fibrome ovarien", "Guérison après exérèse"],
    "Étiologie",
    "Mime un cancer.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Syndrome de Demons-Meigs", "Syndrome de Fitz-Hugh-Curtis", "Syndrome de Mirizzi", "Syndrome d’Asherman")))
C(Carte("v70-280-27", "280-02", "mecanismes", "Ascite", "unique", 7,
    "Ascite de carcinose : quel mécanisme ?",
    ["Obstruction lymphatique et exsudation"],
    ["Liquide riche en protéines", "Diurétiques peu efficaces"],
    "Repère",
    "Ponctions répétées pour confort.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Obstruction lymphatique et exsudation", "Hypertension portale", "Excès de rénine", "Hypoalbuminémie seule")))
C(Carte("v70-280-28", "280-05", "biologie", "Ascite", "unique", 7,
    "Ascite chyleuse : quel dosage du liquide la confirme ?",
    ["Triglycérides"],
    ["Aspect laiteux", "Plus de 2 g/L"],
    "Biologie",
    "Lymphome ou plaie lymphatique.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Triglycérides", "Glucose", "Lipase", "Bilirubine")))
C(Carte("v70-280-29", "280-05", "biologie", "Ascite", "unique", 7,
    "Liquide péritonéal contenant plus de créatinine que le sang : quelle origine ?",
    ["Fuite urinaire"],
    ["Traumatisme vésical", "Anurie apparente"],
    "Biologie",
    "Uroscanner ou cystographie.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Fuite urinaire", "Fuite biliaire", "Perforation gastrique", "Pancréatite")))
C(Carte("v71-280-01", "280-05", "imagerie", "Foie de cirrhose", "unique", 5,
    "Foie bosselé, lobe caudé hypertrophié et ascite à l’échographie : quelle maladie ?",
    ["Cirrhose"],
    ["Foie dysmorphique", "Hypertension portale"],
    "Maladie",
    "Une rate augmentée et des voies de dérivation renforcent l’hypothèse.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Cirrhose", "Stéatose simple", "Hépatite aiguë", "Kyste hydatique")))
C(Carte("v71-280-02", "280-05", "signes", "Point de ponction", "unique", 3,
    "Aiguille d’ascite : de quel côté du ventre pique-t-on ?",
    ["À gauche"],
    ["Loin du cæcum", "Matité"],
    "Côté",
    "Point situé aux deux tiers externes de la ligne ombilic-épine iliaque, en pleine matité.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+À gauche", "À droite", "Sur la ligne médiane", "Sous les côtes")))
C(Carte("v71-280-03", "280-05", "imagerie", "Tablier infiltré", "unique", 7,
    "Épiploon épaissi « en gâteau » avec ascite : quelle maladie du péritoine ?",
    ["Carcinose péritonéale"],
    ["Ovaire, estomac, côlon", "Nodules"],
    "Maladie",
    "La cytologie du liquide est positive dans la majorité des cas. Sinon, on fait une cœlioscopie avec biopsies.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Carcinose péritonéale", "Péritonite biliaire", "Endométriose", "Lipomatose")))
C(Carte("v71-280-04", "280-05", "imagerie", "Thrombose portale", "unique", 6,
    "Cirrhose stable, ascite soudaine, tronc porte non circulant : quelle complication ?",
    ["Thrombose portale"],
    ["Carcinome à éliminer", "Doppler"],
    "Complication",
    "On cherche un carcinome hépatocellulaire, puis on discute l’anticoagulation.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Thrombose portale", "Budd-Chiari", "Péricardite constrictive", "Fistule")))
C(Carte("v71-280-05", "280-05", "imagerie", "Pelvis féminin", "unique", 5,
    "Ascite inexpliquée d’une femme de 60 ans : quel examen des ovaires ?",
    ["Échographie endovaginale"],
    ["Cancer de l’ovaire", "CA 125"],
    "Examen",
    "Complétée par une IRM pelvienne si une masse est vue ou douteuse.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Échographie endovaginale", "Hystéroscopie", "Colposcopie", "Mammographie")))
C(Carte("v71-280-06", "280-05", "imagerie", "Petite ascite", "unique", 6,
    "Récessus entre foie et rein droit : quel nom ?",
    ["Espace de Morison"],
    ["Zone déclive", "FAST écho"],
    "Nom",
    "Point le plus déclive de l’étage supérieur chez un sujet couché. Le Douglas est le plus bas du pelvis.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Espace de Morison", "Cul-de-sac de Douglas", "Gouttière gauche", "Trou de Winslow")))
C(Carte("v71-280-07", "280-05", "imagerie", "Bilan sans cause évidente", "unique", 6,
    "Ascite riche en protides, cœur et foie normaux : quelle imagerie large ?",
    ["Scanner thoraco-abdomino-pelvien"],
    ["Tumeur, pancréas, tuberculose", "Injection"],
    "Imagerie",
    "Il cherche une tumeur, une pancréatite ou des ganglions. La cœlioscopie vient si rien n’est trouvé.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Scanner thoraco-abdomino-pelvien", "Radiographie de l’abdomen", "Transit du grêle", "IRM lombaire")))
C(Carte("v71-280-08", "280-05", "prises-en-charge", "Ponction et coagulation", "unique", 7,
    "Plaquettes à 45 G/L et TP à 35 % : la ponction d’ascite est-elle possible ?",
    ["Oui, sans transfusion"],
    ["Risque hémorragique faible", "Cirrhose"],
    "Réponse",
    "Moins d’un hématome grave pour mille ponctions. Seule une CIVD ou une fibrinolyse fait surseoir.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Oui, sans transfusion", "Non, attendre 50 %", "Oui, après plasma", "Non, scanner à la place")))
C(Carte("v71-280-09", "280-05", "imagerie", "Ascite et cœur", "unique", 4,
    "Ascite, reflux hépato-jugulaire, BNP très élevé : quel examen prescrire ?",
    ["Échocardiographie"],
    ["Péricardite, valve tricuspide", "Fonction droite"],
    "Examen",
    "Le gradient d’albumine est supérieur à 11 g/L avec des protides élevés dans l’ascite cardiaque.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Échocardiographie", "Fibroscan", "Coloscopie", "Scintigraphie pulmonaire")))
C(Carte("v71-280-10", "280-05", "mecanismes", "Budd-Chiari", "unique", 6,
    "Contraception, foie douloureux et ascite rapide : quels vaisseaux sont thrombosés ?",
    ["Veines hépatiques"],
    ["Budd-Chiari", "Syndrome myéloprolifératif"],
    "Vaisseaux",
    "On cherche une mutation JAK2 et une thrombophilie. L’anticoagulation est immédiate.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Veines hépatiques", "Artères rénales", "Veine splénique", "Artère hépatique")))
C(Carte("v71-280-11", "280-05", "biologie", "Ascite laiteuse", "unique", 6,
    "Liquide d’ascite blanc laiteux : quel dosage prescrire ?",
    ["Triglycérides"],
    ["Plus de 2 g/L", "Lymphome"],
    "Dosage",
    "La lymphe riche en graisses fuit par rupture ou obstruction. Lymphome, chirurgie et tuberculose sont les causes à chercher.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Triglycérides", "Créatinine", "Amylase", "Bilirubine")))
C(Carte("v71-280-12", "280-05", "signes", "Point de ponction", "unique", 3,
    "De quel côté ponctionne-t-on une ascite ?",
    ["À gauche"],
    ["Tiers externe ombilic-épine iliaque", "Matité"],
    "Côté",
    "La paroi y est plus fine et l’on évite le cæcum et le foie.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+À gauche", "À droite", "Sur la ligne médiane haute", "Dans le dos")))
C(Carte("v71-280-13", "280-05", "medicaments", "Ponction et coagulation", "unique", 6,
    "TP à 35 % et plaquettes à 45 G/L : que fait-on avant de ponctionner l’ascite ?",
    ["Rien, geste à faible risque"],
    ["Cirrhose", "Hématome rare"],
    "Préparation",
    "La ponction ne doit pas attendre : infection du liquide à éliminer.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Rien, geste à faible risque", "Plasma frais", "Vitamine K et attente", "Plaquettes")))
C(Carte("v71-280-14", "280-05", "biologie", "Liquide et créatinine", "unique", 8,
    "Créatinine plus haute dans l’ascite que dans le sang : d’où vient le liquide ?",
    ["Voies urinaires"],
    ["Rupture de vessie", "Traumatisme, chirurgie"],
    "Origine",
    "Un cystoscanner confirme la fuite.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Voies urinaires", "Pancréas", "Vaisseaux lymphatiques", "Vésicule biliaire")))
C(Carte("v71-280-15", "280-05", "imagerie", "Gâteau épiploïque", "unique", 6,
    "Quel diagnostic évoque un épiploon épaissi en plaque avec ascite ?",
    ["Carcinose péritonéale"],
    ["Ovaire, estomac", "Biopsie cœlioscopique"],
    "Diagnostic",
    "La tuberculose péritonéale donne parfois la même image.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Carcinose péritonéale", "Péritonite biliaire", "Maladie de Whipple", "Lipome")))
C(Carte("v71-280-16", "280-05", "imagerie", "Cœur et ascite", "unique", 7,
    "Ascite et veines sus-hépatiques dilatées au Doppler : quelle origine ?",
    ["Cardiaque"],
    ["Reflux hépatojugulaire", "Protéines élevées"],
    "Origine",
    "Le liquide est riche en protéines avec un gradient élevé, contrairement à la cirrhose.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Cardiaque", "Rénale", "Pancréatique", "Tuberculeuse")))
C(Carte("v71-280-17", "280-05", "etiologies", "Origine des ascites", "unique", 3,
    "Devant une ascite, quelle affection du foie arrive en tête ?",
    ["Cirrhose"],
    ["Liquide pauvre en protéines", "Hypertension portale"],
    "Maladie",
    "Les autres causes se cherchent quand le liquide est riche en protéines.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Cirrhose", "Tuberculose", "Cancer de l’ovaire", "Syndrome néphrotique")))
C(Carte("v71-280-18", "280-05", "etiologies", "Jugulaires gonflées", "unique", 6,
    "Ascite riche en protéines et turgescence jugulaire : quelle origine ?",
    ["Cardiaque"],
    ["Reflux hépato-jugulaire", "Gradient élevé"],
    "Origine",
    "Une péricardite constrictive peut se cacher derrière.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Cardiaque", "Rénale", "Pancréatique", "Lymphatique")))
C(Carte("v71-280-19", "280-02", "mecanismes", "Calculer sérum moins ascite", "unique", 3,
    "SAAG élevé : quel mécanisme produit l’ascite ?",
    ["Hypertension portale"],
    ["Cirrhose ou cause cardiaque", "≥ 11 g/L"],
    "Mécanisme",
    "Un gradient bas oriente vers une atteinte du péritoine.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Hypertension portale", "Carcinose péritonéale", "Tuberculose péritonéale", "Inflammation du pancréas")))
C(Carte("v71-280-20", "280-02", "maladies", "Des urines qui moussent", "unique", 3,
    "Œdèmes blancs, ascite pauvre en protides, foie normal : quelle cause ?",
    ["Syndrome néphrotique"],
    ["Protéinurie > 3 g/24 h", "Gradient < 11 g/L"],
    "Cause",
    "La bandelette urinaire oriente en une minute.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Syndrome néphrotique", "Cirrhose biliaire primitive", "Tuberculose péritonéale", "Insuffisance cardiaque droite")))
C(Carte("v71-280-21", "280-02", "etiologies", "Un ventre qui grossit", "unique", 2,
    "Carcinose péritonéale et CA 125 élevé : quel organe en cause ?",
    ["Ovaire"],
    ["Femme ménopausée", "Échographie endovaginale"],
    "Organe",
    "Le CA 125 monte aussi dans l’ascite cirrhotique.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Ovaire", "Vessie", "Rein", "Thyroïde, forme médullaire")))
C(Carte("v71-280-22", "280-02", "mecanismes", "Le sel que garde le rein", "unique", 4,
    "Cirrhose et vasodilatation splanchnique : quel système provoque la rétention sodée ?",
    ["Rénine-angiotensine-aldostérone"],
    ["Hypovolémie efficace", "Spironolactone"],
    "Système",
    "La spironolactone en bloque l’effet final.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Rénine-angiotensine-aldostérone", "Kallicréine-bradykinine", "Glucagon-insuline", "Facteur atrial natriurétique")))
C(Carte("v71-280-23", "280-02", "etiologies", "Une ascite et un goitre", "unique", 5,
    "TSH à 60, ascite riche en protides : quelle cause rare ?",
    ["Hypothyroïdie"],
    ["Myxœdème", "Bradycardie"],
    "Cause",
    "Elle disparaît sous lévothyroxine.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Hypothyroïdie", "Maladie de Basedow", "Insuffisance surrénale", "Hyperparathyroïdie primaire")))
C(Carte("v71-280-24", "280-02", "maladies", "Bénigne malgré tout", "unique", 5,
    "Fibrome ovarien, ascite et pleurésie : quel syndrome ?",
    ["Syndrome de Demons-Meigs"],
    ["Guérison après exérèse", "Épanchement à droite"],
    "Syndrome",
    "Les épanchements disparaissent après l’opération.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Syndrome de Demons-Meigs", "Syndrome de Budd-Chiari", "Syndrome de Fitz-Hugh-Curtis", "Syndrome d’Ogilvie")))
C(Carte("v71-280-25", "280-02", "mecanismes", "Le péritoine envahi", "unique", 4,
    "Cancer de l’ovaire : comment naît l’ascite ?",
    ["Obstruction lymphatique et exsudation"],
    ["Protides > 25 g/L", "Cellules malignes"],
    "Mécanisme",
    "Les diurétiques y sont peu efficaces.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Obstruction lymphatique et exsudation", "Hyperpression porte et transsudation", "Rétention rénale de sel", "Rupture de varice péritonéale")))
C(Carte("v71-280-26", "280-02", "etiologies", "Le cou gonfle aussi", "unique", 3,
    "Ascite riche en protides avec jugulaires pleines : quelle cause ?",
    ["Insuffisance cardiaque droite"],
    ["Hépatomégalie douloureuse", "NT-proBNP élevé"],
    "Cause",
    "L’échocardiographie confirme le diagnostic.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Insuffisance cardiaque droite", "Cirrhose décompensée", "Syndrome néphrotique", "Dénutrition sévère")))
C(Carte("v71-280-27", "280-02", "etiologies", "Amylase dans le liquide", "unique", 4,
    "Rupture du canal de Wirsung dans le péritoine : quel nom ?",
    ["Fistule pancréatique"],
    ["Amylase très élevée", "Wirsung rompu"],
    "Cause",
    "Une prothèse canalaire peut la tarir.",
    ("Collège des universitaires en hépato-gastro-entérologie (CDU-HGE) · Item 280, ascite", "https://www.snfge.org"), saisie=unique("+Fistule pancréatique", "Rupture de varice", "Thrombose porte isolée", "Infection spontanée du liquide")))
