"""Item 227 · Insuffisance veineuse chronique. Varices."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEMV = ("Collège des enseignants de médecine vasculaire · Référentiel, item 227 Insuffisance veineuse chronique, varices", "https://www.cemv.fr")
CEAP = ("Lurie F et al. The 2020 update of the CEAP classification system. J Vasc Surg Venous Lymphat Disord 2020;8:342-52", "https://doi.org/10.1016/j.jvsv.2019.12.075")
HAS = ("HAS · Prise en charge de l’ulcère de jambe à prédominance veineuse hors pansement (2006)", "https://www.has-sante.fr")

LOT = Lot(items=[227], theme={227: "cardio"}, icone={227: "heart"}, etiquette={227: "Insuffisance veineuse"})
C = LOT.cartes.append

C(Carte("ivc-definition", "227-01", "maladies", "Définition de l’IVC et des varices", "truefalse", 1,
    "Insuffisance veineuse chronique et varices : vrai ou faux ?",
    ["Varice : veine sous-cutanée dilatée ≥ 3 mm"],
    ["Calibre", "Reflux"],
    "Définition",
    "Varice : veine sous-cutanée dilatée de diamètre ≥ 3 mm en position debout, souvent tortueuse. IVC : ensemble des manifestations liées à une hyperpression veineuse ambulatoire prolongée (reflux et/ou obstruction), avec signes cutanés (œdème, troubles trophiques, ulcère : stades C3 à C6 de la CEAP). Télangiectasies < 1 mm, veines réticulaires 1 à 3 mm.",
    CEAP, saisie=vrai_faux("V Une varice mesure au moins 3 mm debout | Une varice mesure moins de 3 mm debout", "V Les télangiectasies mesurent moins de 1 mm | Les télangiectasies mesurent plus de 3 mm", "V L’IVC correspond aux stades C3 à C6 | L’IVC correspond aux stades C1 et C2", "F Une varice isolée définit une IVC sévère | Une varice isolée ne définit pas une IVC", "F Les veines réticulaires dépassent 5 mm | Les veines réticulaires mesurent 1 à 3 mm")))
C(Carte("ivc-physiopath", "227-02", "mecanismes", "Physiopathologie de l’IVC", "multi", 2,
    "Mécanismes de l’insuffisance veineuse chronique ?",
    ["Reflux, obstruction, défaillance de la pompe"],
    ["Valvules", "Muscles"],
    "Hyperpression",
    "L’IVC résulte d’une hyperpression veineuse ambulatoire : reflux par incontinence valvulaire (superficielle et/ou profonde), obstruction (séquelle de thrombose), défaillance de la pompe musculaire du mollet (ankylose de cheville, sédentarité, obésité). Conséquences : stase, extravasation, inflammation de la microcirculation, fibrose (dermo-hypodermite), ulcère.",
    CEMV, saisie=multiple("+Incontinence valvulaire", "+Obstruction post-thrombotique", "+Défaillance de la pompe du mollet", "Hypertension artérielle systémique", "Sténose de l’artère fémorale")))
C(Carte("ivc-spt", "227-03", "complications", "Syndrome post-thrombotique", "single", 2,
    "Syndrome post-thrombotique : définition ?",
    ["IVC secondaire à une thrombose veineuse profonde"],
    ["Séquelle", "Délai"],
    "SPT",
    "Le syndrome post-thrombotique est une IVC secondaire à une thrombose veineuse profonde (obstruction résiduelle et destruction valvulaire), survenant chez 20 à 50 % des patients dans les mois à années suivant la TVP, surtout proximale (iliofémorale). Évalué par le score de Villalta. Prévention : traitement anticoagulant bien conduit, mobilisation précoce ; l’intérêt de la compression systématique est discuté (étude SOX 2014 négative).",
    CEMV, saisie=unique("+IVC secondaire à une thrombose veineuse profonde", "Thrombose veineuse superficielle récidivante", "Ulcère artériel après pontage", "Lymphœdème après curage ganglionnaire")))
C(Carte("ivc-etiologies", "227-04", "etiologies", "Étiologies des varices et de l’IVC", "sort", 3,
    "Varices : primitives ou secondaires ?",
    ["Séquelle de TVP : secondaire"],
    ["Paroi", "Cause"],
    "Étiologie",
    "Les varices sont surtout primitives (≈ 70-80 %) : maladie de la paroi veineuse et des valvules, terrain familial. Varices secondaires : syndrome post-thrombotique, compression (syndrome de Cockett-May-Thurner), fistule artérioveineuse, angiodysplasie congénitale (syndrome de Klippel-Trenaunay), grossesse (varices vulvaires).",
    CEMV, saisie=tri("Primitive", "Secondaire", a=["Altération pariétale avec hérédité", "Incontinence de la grande saphène isolée"], b=["Séquelle de TVP", "Fistule artérioveineuse", "Syndrome de Klippel-Trenaunay", "Compression iliaque de Cockett"])))
C(Carte("ivc-facteurs", "227-05", "etiologies", "Facteurs favorisants de l’IVC", "multi", 1,
    "Facteurs favorisant l’insuffisance veineuse chronique ?",
    ["Âge, femme, hérédité, grossesse, obésité"],
    ["Terrain", "Posture professionnelle"],
    "Facteurs de risque",
    "Facteurs favorisants : âge, sexe féminin, hérédité (facteur principal), grossesses multiples, obésité, station debout ou assise prolongée (professions), sédentarité, antécédent de TVP, grande taille. Le tabac et la contraception orale ne sont pas des facteurs de risque démontrés des varices (la contraception est un facteur de risque de thrombose).",
    CEMV, saisie=multiple("+Antécédents familiaux", "Contraception progestative pure", "+Station debout prolongée", "+Obésité", "Hypercholestérolémie", "Diabète de type 1")))
C(Carte("ivc-prevalence", "227-06", "sante-publique", "Prévalence de l’IVC", "single", 3,
    "Prévalence des varices chez l’adulte en France ?",
    ["Environ 30 %"],
    ["Fréquence", "Ulcère"],
    "Épidémiologie",
    "Les varices touchent environ 20 à 35 % des adultes (plus les femmes), les signes d’IVC (œdème, troubles trophiques) 5 à 10 %, l’ulcère veineux actif ≈ 0,3 % et 1 % ont eu un ulcère au cours de la vie. Coût important (2 % des dépenses de santé dans certains pays).",
    CEMV, saisie=unique("+Environ 30 %", "Environ 1 %", "Environ 5 %", "Environ 80 %")))
C(Carte("ivc-ceap", "227-07", "signes", "Classification CEAP", "order", 2,
    "Classez les stades cliniques CEAP du moins au plus sévère.",
    ["C1, C2, C3, C4, C5, C6"],
    ["Clinique", "Ulcère"],
    "CEAP",
    "Classification CEAP (révision 2020) : C0 pas de signe, C1 télangiectasies ou veines réticulaires, C2 varices (C2r récidivées), C3 œdème, C4 troubles trophiques (C4a pigmentation-eczéma, C4b lipodermatosclérose-atrophie blanche, C4c corona phlebectatica, ajoutée en 2020), C5 ulcère cicatrisé, C6 ulcère actif (C6r récidivé). Symptômes : jambes lourdes, douleurs, crampes nocturnes, impatiences, majorés par la chaleur et la station debout, soulagés par la marche et la surélévation.",
    CEAP, saisie=ordre("Télangiectasies", "Varices", "Œdème", "Troubles trophiques", "Ulcère cicatrisé", "Ulcère actif")))
C(Carte("ivc-ulcere", "227-08", "signes", "Ulcère variqueux", "sort", 1,
    "Ulcère de jambe : veineux ou artériel ?",
    ["Malléolaire interne, peu douloureux : veineux"],
    ["Siège", "Pouls"],
    "Ulcère",
    "Ulcère veineux : siège sus-malléolaire interne, grand, superficiel, fond fibrineux ou bourgeonnant, bords irréguliers, peu douloureux (soulagé par la surélévation), peau péri-ulcéreuse avec dermite ocre, lipodermatosclérose, atrophie blanche ; pouls présents. Ulcère artériel : siège distal ou antérieur, creusant, à l’emporte-pièce, très douloureux (aggravé par la surélévation), peau fine dépilée, pouls abolis. Toujours mesurer l’IPS avant une compression : ulcère mixte si IPS 0,7-0,9.",
    HAS, saisie=tri("Veineux", "Artériel", a=["Sus-malléolaire interne", "Dermite ocre autour", "Soulagé par la surélévation"], b=["Creusant à l’emporte-pièce", "Pouls distaux abolis", "Douleur aggravée par la surélévation"])))
C(Carte("ivc-echodoppler", "227-09", "imagerie", "Diagnostic de l’IVC", "single", 1,
    "Examen de référence pour explorer une insuffisance veineuse chronique ?",
    ["Écho-Doppler veineux"],
    ["Reflux", "Cartographie"],
    "Examen",
    "Le diagnostic est clinique (examen debout), complété par l’écho-Doppler veineux des membres inférieurs, examen de référence : cartographie des reflux superficiels et profonds (reflux pathologique > 0,5 s en superficiel, > 1 s en fémoro-poplité), séquelles de thrombose, perforantes. Mesure de l’IPS systématique pour éliminer une artériopathie associée. Phlébographie et angioscanner seulement en préthérapeutique (obstruction iliaque).",
    CEMV, saisie=unique("+Écho-Doppler veineux", "Phlébographie veineuse", "Angioscanner", "Pléthysmographie", "D-dimères")))
C(Carte("ivc-traitement", "227-10", "prises-en-charge", "Traitement de l’IVC", "multi", 2,
    "Prise en charge de l’insuffisance veineuse chronique ?",
    ["Compression, hygiène de vie, traitement des varices"],
    ["Bas", "Contre-indication"],
    "Traitement",
    "Pilier : compression médicale (bas de classe 2 à 3 en France, 15 à 36 mmHg ; bandes pour l’ulcère), contre-indiquée si IPS < 0,6 (artériopathie sévère). Hygiène de vie : marche, surélévation, perte de poids, kinésithérapie de la cheville. Traitement des varices : ablation thermique endoveineuse (laser, radiofréquence, désormais de première intention), sclérothérapie à la mousse, chirurgie (stripping). Les veinotoniques soulagent les symptômes mais ne sont plus remboursés depuis 2008. Ulcère : soins locaux, compression, éviter les antibiotiques locaux.",
    HAS, saisie=multiple("+Compression médicale", "+Marche et surélévation", "+Ablation thermique endoveineuse", "Compression forte si IPS à 0,5", "Antibiothérapie locale de l’ulcère", "Veinotoniques pour cicatriser l’ulcère")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "ivc-definition": "edn-227-01-v58",
    "ivc-spt": "edn-227-03-v58",
    "ivc-physiopath": "lot-227-02",
    "ivc-etiologies": "lot-227-04",
    "ivc-facteurs": "lot-227-05",
    "ivc-ceap": "lot-227-07",
    "ivc-ulcere": "lot-227-08",
    "ivc-echodoppler": "lot-227-09",
    "ivc-traitement": "lot-227-10"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("ivc-w-signes", "227-07", "signes", "Varices et IVC", "single", 6,
    "IVC : symptôme typique ?",
    ["Lourdeur des jambes le soir"],
    ["Chaleur", "Station debout", "Soulagée par l’élévation"],
    "Symptôme",
    "IVC : lourdeurs, douleurs, prurit, crampes, aggravés par la station debout et la chaleur, soulagés par la marche et la surélévation ; œdème, varices, troubles trophiques (dermite ocre, atrophie blanche).",
    CEMV, saisie=unique("+Lourdeur des jambes le soir", "Claudication à la marche", "Douleur de décubitus", "Froideur des pieds")))
C(Carte("ivc-w-ulc", "227-08", "signes", "Ulcère variqueux", "single", 6,
    "Ulcère veineux : localisation typique ?",
    ["Région malléolaire interne"],
    ["Guêtre", "Superficiel", "Peu douloureux"],
    "Siège",
    "Ulcère veineux : malléolaire interne (zone de la guêtre), superficiel, à bords nets, peu douloureux, fond fibrineux, peau péri-ulcéreuse pathologique. Ulcère artériel : creusant, douloureux, distal (orteils, face antérieure).",
    HAS, saisie=unique("+Région malléolaire interne", "Pulpe des orteils", "Talon", "Dos du pied")))
C(Carte("ivc-w-dg", "227-09", "imagerie", "Méthodes diagnostiques de l’IVC", "single", 6,
    "IVC : examen à réaliser avant de traiter des varices ?",
    ["Écho-Doppler veineux"],
    ["Reflux", "Cartographie", "Perforantes"],
    "Examen de référence",
    "Écho-Doppler veineux : reflux superficiel ou profond, cartographie des varices, séquelles de thrombose, obstruction. Mesurer l’IPS si ulcère ou compression envisagée (élimine une AOMI).",
    CEMV, saisie=unique("+Écho-Doppler veineux", "Phlébographie veineuse", "Angioscanner", "Pléthysmographie")))
C(Carte("ivc-w-fdr", "227-05", "etiologies", "Facteurs favorisant l’IVC", "single", 6,
    "IVC : facteur de risque principal ?",
    ["Hérédité"],
    ["Antécédents familiaux", "Paroi veineuse", "Âge"],
    "Facteur génétique",
    "Facteurs favorisants : hérédité, âge, sexe féminin, grossesses, obésité, station debout prolongée, sédentarité, chaleur, antécédent de thrombose veineuse profonde.",
    CEMV, saisie=unique("+Hérédité", "Tabagisme", "Hypertension artérielle", "Diabète")))
C(Carte("ivc-w-def", "227-01", "maladies", "Définition de l’IVC", "single", 6,
    "Varice des membres inférieurs : comment la définir ?",
    ["Veine sous-cutanée dilatée ≥ 3 mm"],
    ["Tortueuse", "Debout", "Calibre"],
    "Critère de calibre",
    "Varice : veine sous-cutanée dilatée ≥ 3 mm en position debout, souvent tortueuse. IVC : anomalies fonctionnelles du système veineux (reflux, obstruction) avec symptômes et signes (CEAP C3 à C6).",
    CEAP, saisie=unique("+Veine sous-cutanée dilatée ≥ 3 mm", "Thrombose veineuse superficielle", "Télangiectasie < 1 mm", "Veine profonde occluse")))
C(Carte("ivc-w-spt", "227-03", "complications", "Syndrome post-thrombotique", "single", 6,
    "Syndrome post-thrombotique : délai d’apparition après la TVP ?",
    ["Mois ou années"],
    ["Chronique", "Séquelle", "Valves"],
    "Chronologie",
    "Syndrome post-thrombotique : IVC secondaire à une TVP (destruction valvulaire, obstruction résiduelle), apparaissant dans les mois ou années suivantes ; prévention par compression et traitement anticoagulant adapté.",
    CEMV, saisie=unique("+Mois ou années", "Quelques heures", "24 heures", "Pendant la phase aiguë de la thrombose")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("ivc-s-ceap1", "227-07", "scores", "CEAP C4", "single", 6,
    "CEAP : stade de la lipodermatosclérose ?",
    ["C4b"],
    ["Troubles trophiques", "Atrophie blanche", "Peau"],
    "Classification",
    "Classification CEAP (révision 2020) : C1 télangiectasies, C2 varices, C3 œdème, C4a pigmentation-eczéma, C4b lipodermatosclérose-atrophie blanche, C4c corona phlebectatica, C5 ulcère cicatrisé, C6 ulcère ouvert.",
    CEAP, saisie=unique("+C4b", "C4a", "C3", "C4c")))
C(Carte("ivc-s-ceap2", "227-07", "signes", "Symptômes de l’IVC", "single", 5,
    "Insuffisance veineuse chronique : facteur aggravant les symptômes ?",
    ["Station debout prolongée"],
    ["Orthostatisme", "Chaleur", "Soir"],
    "Clinique",
    "Symptômes de l’IVC : lourdeur, douleurs, prurit, crampes, aggravés par la station debout prolongée et la chaleur, soulagés par la marche et la surélévation des membres.",
    CEMV, saisie=unique("+Station debout prolongée", "Marche rapide", "Surélévation nocturne", "Froid")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("ivc-j-ulc1", "227-08", "signes", "Ulcère veineux : aspect", "truefalse", 5,
    "Ulcère variqueux : vrai ou faux ?",
    ["Peu douloureux, péri-malléolaire"],
    ["Dermite ocre", "IPS"],
    "Clinique",
    "L’ulcère veineux est péri-malléolaire (interne surtout), peu profond, peu douloureux, sur peau de dermite ocre ou lipodermatosclérose ; IPS normal. Peau fine dépilée et douleur de décubitus évoquent l’artériel ; IPS 0,7-0,9 : ulcère mixte.",
    CEMV, saisie=vrai_faux("V Il siège volontiers en région malléolaire interne | Il siège volontiers sur le dos du pied",
                          "V Il survient sur une dermite ocre | Il survient sur une peau fine dépilée",
                          "F Il est très douloureux en décubitus | Il est plutôt peu douloureux")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("ivc-h-dg1", "227-09", "imagerie", "IVC : écho-doppler", "truefalse", 5,
    "Exploration de l’insuffisance veineuse chronique : vrai ou faux ?",
    ["Reflux superficiel pathologique > 0,5 s"],
    ["Doppler", "IPS"],
    "Diagnostic",
    "Diagnostic clinique (classification CEAP), confirmé par écho-doppler veineux : reflux pathologique > 0,5 s en superficiel, séquelles de thrombose, perméabilité profonde. Mesure de l’IPS pour éliminer une artériopathie associée avant compression.",
    CEMV, saisie=vrai_faux("V L’IPS se mesure avant une compression forte | L’IPS est inutile avant une compression forte",
                          "V La classification CEAP décrit la sévérité clinique | La classification CEAP décrit le reflux à l’écho-doppler",
                          "F Une phlébographie est l’examen de première intention | Un écho-doppler est l’examen de première intention")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("ivc-g-fdr1", "227-05", "etiologies", "IVC : facteur mécanique", "single", 5,
    "IVC : facteur professionnel favorisant ?",
    ["Station debout prolongée"],
    ["Travail", "Posture"],
    "Facteur favorisant",
    "Facteurs favorisant l’IVC : âge, sexe féminin, hérédité (le plus important), grossesses, obésité, station debout ou assise prolongée, sédentarité, antécédent de thrombose veineuse (syndrome post-thrombotique).",
    CEMV, saisie=unique("+Station debout prolongée", "Travail de nuit", "Bruit", "Travail sur écran")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("ivc-d-spt1", "227-03", "complications", "Syndrome post-thrombotique", "single", 4,
    "Syndrome post-thrombotique : fréquence après TVP ?",
    ["20 à 50 %"],
    ["Mois", "Années"],
    "Fréquence",
    "Syndrome post-thrombotique : insuffisance veineuse chronique (œdème, douleurs, varices, troubles trophiques, ulcère) survenant chez 20 à 50 % des patients dans les mois à années suivant la TVP, malgré un traitement anticoagulant bien conduit ; évalué par le score de Villalta. Prévention : traitement anticoagulant adapté ; l’intérêt de la compression systématique est discuté (étude SOX 2014 négative).",
    CEMV, saisie=unique("+20 à 50 %", "Moins de 1 %", "90 %", "5 %")))
C(Carte("ivc-d-spt2", "227-03", "scores", "Score de Villalta", "single", 5,
    "Score évaluant le syndrome post-thrombotique ?",
    ["Villalta"],
    ["Clinique", "Gravité"],
    "Score",
    "Le score de Villalta cote symptômes et signes cliniques ; ≥ 5 définit le syndrome post-thrombotique.",
    CEMV, saisie=unique("+Villalta", "Wells", "CEAP", "Caprini")))
C(Carte("ivc-d-spt3", "227-03", "prises-en-charge", "Compression après TVP", "single", 5,
    "Compression systématique pour prévenir le syndrome post-thrombotique : niveau de preuve ?",
    ["Discuté (SOX négative)"],
    ["Essai", "Bas"],
    "Preuve",
    "L’essai SOX (2014) n’a pas montré de bénéfice ; la compression reste utile pour les symptômes.",
    CEMV, saisie=unique("+Discuté (SOX négative)", "Démontré par plusieurs essais", "Contre-indiqué", "Recommandé à vie")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("ivc-r-def1", "227-01", "maladies", "Insuffisance veineuse chronique", "match", 4,
    "Maladie veineuse : associer terme et définition",
    ["Associer"],
    ["Veines", "Stades"],
    "Définitions",
    "Insuffisance veineuse chronique : ensemble des manifestations liées à une hyperpression veineuse ambulatoire prolongée par anomalies fonctionnelles du système veineux (reflux et/ou obstruction), avec symptômes et troubles trophiques ; varice : veine sous-cutanée dilatée ≥ 3 mm en position debout, souvent tortueuse ; classification CEAP.",
    CEAP, saisie=appariement(("Varice", "Veine dilatée ≥ 3 mm"), ("IVC", "Hyperpression veineuse prolongée"), ("CEAP", "Classification"))))
C(Carte("ivc-r-tt1", "227-10", "prises-en-charge", "Traitement de l’IVC", "truefalse", 5,
    "Traitement de l’insuffisance veineuse chronique : vrai ou faux ?",
    ["Évaluer"],
    ["Compression", "IPS"],
    "Traitement",
    "Compression : bas de classe 2 à 3 en France (15 à 36 mmHg), contre-indiquée si IPS < 0,6 ; traitements endoveineux thermiques désormais de première intention pour les varices tronculaires ; ulcère : soins locaux, éviter les antibiotiques locaux ; veinotoniques : soulagent les symptômes mais ne sont plus remboursés depuis 2008.",
    HAS, saisie=vrai_faux("V Compression contre-indiquée si IPS < 0,6 | Compression contre-indiquée si IPS > 1", "V Endoveineux thermique en première intention | Stripping en première intention", "V Antibiotiques locaux à éviter | Antibiotiques locaux recommandés")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("ivc-i-eti1", "227-04", "etiologies", "Varices : étiologies", "match", 4,
    "Type de varices et cause : appariez.",
    ["Appariement"],
    ["Membres inférieurs", "Primitif"],
    "Étiologies",
    "Varices primitives (≈ 70-80 %) : maladie de la paroi veineuse, terrain familial. Secondaires : syndrome post-thrombotique. Congénitales : angiodysplasie (Klippel-Trenaunay). Pelviennes : varices vulvaires (syndrome de congestion pelvienne).",
    CEMV, saisie=appariement(("Varices primitives", "Paroi veineuse"), ("Varices secondaires", "Syndrome post-thrombotique"), ("Varices congénitales", "Angiodysplasie"), ("Varices vulvaires", "Origine pelvienne"))))
C(Carte("ivc-i-eti2", "227-04", "seuils", "Varices primitives : part", "unique", 4,
    "Varices : part des formes primitives ?",
    ["Environ 70 à 80 %"],
    ["Familial", "Paroi"],
    "Fréquence",
    "Les varices primitives (maladie de la paroi veineuse, terrain familial) représentent environ 70-80 % des cas ; les secondaires (syndrome post-thrombotique) et congénitales sont minoritaires.",
    CEMV, saisie=unique("+Environ 70 à 80 %", "Environ 10 %", "Environ 30 %", "Environ 99 %")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("ivc-l-phy1", "227-02", "mecanismes", "Physiopathologie de l’IVC", "truefalse", 3,
    "Mécanismes de l’insuffisance veineuse chronique : vrai ou faux ?",
    ["Évaluer"],
    ["Jambes", "Reflux"],
    "Mécanismes",
    "L’IVC résulte d’une hyperpression veineuse ambulatoire par reflux (incontinence valvulaire superficielle et/ou profonde), obstruction (syndrome post-thrombotique) ou défaillance de la pompe musculaire du mollet (ankylose de cheville, sédentarité, obésité). L’inflammation de la microcirculation explique les troubles trophiques (dermo-hypodermite, ulcère).",
    CEMV, saisie=vrai_faux("V Hyperpression veineuse à la marche | Hypotension veineuse à la marche", "V Ankylose de cheville aggravante | Ankylose de cheville protectrice", "V Inflammation microcirculatoire | Ischémie artérielle primitive")))
C(Carte("ivc-l-phy2", "227-02", "etiologies", "Pompe musculaire", "multiple", 3,
    "IVC : facteurs altérant la pompe musculaire ?",
    ["Ankylose de cheville", "Sédentarité", "Obésité"],
    ["Mollet", "Retour veineux"],
    "Facteurs",
    "La pompe musculaire du mollet (et la voûte plantaire) assure le retour veineux à la marche ; elle est altérée par l’ankylose de cheville, la sédentarité, l’obésité, une marche réduite.",
    HAS, saisie=multiple("+Ankylose de cheville", "+Sédentarité", "+Obésité", "Marche quotidienne", "Port de bas de compression")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("ivc-a-epi1", "227-06", "sante-publique", "Insuffisance veineuse : épidémiologie", "truefalse", 3,
    "Insuffisance veineuse chronique : vrai ou faux ?",
    ["Évaluer"],
    ["Varices", "Ulcère"],
    "Épidémiologie",
    "Les varices touchent environ 20 à 35 % des adultes ; les troubles trophiques environ 5 à 10 % ; environ 1 % ont eu un ulcère au cours de la vie et l’ulcère veineux actif concerne ≈ 0,3 %. L’IVC représente jusqu’à 2 % des dépenses de santé dans certains pays.",
    CEMV, saisie=vrai_faux("V Varices chez 20 à 35 % des adultes | Varices chez 1 % des adultes", "V Ulcère actif ≈ 0,3 % | Ulcère actif ≈ 10 %", "V Coût notable pour la santé | Coût négligeable")))
C(Carte("ivc-a-epi2", "227-06", "sante-publique", "Ulcère veineux : prévalence", "unique", 3,
    "Ulcère veineux actif : prévalence en population adulte ?",
    ["Environ 0,3 %"],
    ["Trophique", "Jambe"],
    "Épidémiologie",
    "L’ulcère veineux actif concerne environ 0,3 % des adultes ; environ 1 % ont eu un ulcère au cours de la vie.",
    CEMV, saisie=unique("+Environ 0,3 %", "Environ 10 %", "Environ 30 %", "Environ 0,001 %")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("ivc-c-ceap1", "227-07", "scores", "Classification CEAP", "match", 3,
    "Classe clinique CEAP et signe : appariez.",
    ["Appariement"],
    ["Jambes", "Classification"],
    "CEAP",
    "Classification CEAP (révision 2020) : C1 télangiectasies ou veines réticulaires ; C2 varices ; C3 œdème ; C4a pigmentation-eczéma ; C4b lipodermatosclérose-atrophie blanche ; C4c corona phlebectatica ; C5 ulcère cicatrisé ; C6 ulcère ouvert.",
    CEAP, saisie=appariement(("C1", "Veines réticulaires"), ("C4a", "Pigmentation-eczéma"), ("C4b", "Lipodermatosclérose"), ("C6", "Ulcère ouvert"))))
C(Carte("ivc-c-ceap2", "227-07", "scores", "Corona phlebectatica", "unique", 4,
    "CEAP 2020 : classe de la corona phlebectatica ?",
    ["C4c"],
    ["Cheville", "Révision"],
    "CEAP",
    "La révision 2020 de la CEAP a ajouté C4c (corona phlebectatica) aux C4a (pigmentation-eczéma) et C4b (lipodermatosclérose-atrophie blanche).",
    CEAP, saisie=unique("+C4c", "C1", "C2", "C6")))
C(Carte("ivc-c-ceap3", "227-07", "signes", "Varice ou télangiectasie", "truefalse", 3,
    "Maladie veineuse chronique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Veines", "Diamètre"],
    "Définitions",
    "Varice : veine sous-cutanée dilatée ≥ 3 mm en position debout (C2) ; veines réticulaires 1-3 mm et télangiectasies < 1 mm (C1) ; insuffisance veineuse chronique : à partir de C3.",
    CEAP, saisie=vrai_faux("V Varice ≥ 3 mm debout | Varice ≥ 3 cm debout", "V IVC à partir de C3 | IVC dès C1", "V Télangiectasies < 1 mm | Télangiectasies > 5 mm")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("ivc-r2-spt1", "227-03", "maladies", "Syndrome post-thrombotique", "truefalse", 3,
    "Syndrome post-thrombotique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Jambe", "Séquelle"],
    "Définition",
    "Syndrome post-thrombotique : insuffisance veineuse chronique secondaire à une TVP (destruction valvulaire, obstruction résiduelle), pouvant survenir malgré un traitement anticoagulant bien conduit ; lourdeurs, œdème, troubles trophiques, ulcère. La compression ne prévient pas son apparition (étude SOX 2014 négative) mais reste utile pour les symptômes.",
    CEMV, saisie=vrai_faux("V Séquelle d’une TVP | Séquelle d’une embolie artérielle", "V Possible malgré anticoagulation correcte | Prévenu par l’anticoagulation", "V Compression utile aux symptômes | Compression contre-indiquée")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("ivc-s2-fdr1", "227-05", "etiologies", "IVC : facteurs favorisants", "truefalse", 3,
    "Varices : hérédité, pilule et station debout, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Veines", "Varices"],
    "Facteurs",
    "Facteurs favorisants : hérédité (facteur principal), âge, sexe féminin, grossesses, obésité, station debout prolongée, antécédent de TVP (syndrome post-thrombotique). La contraception orale n’est pas un facteur de risque démontré des varices (elle est un facteur de risque de thrombose).",
    CEMV, saisie=vrai_faux("V Hérédité : facteur principal | Tabac : facteur principal", "V Pilule : pas de risque démontré de varices | Pilule : cause majeure de varices", "V Station debout prolongée | Marche quotidienne")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("ivc-b3-mec1", "227-03", "mecanismes", "Syndrome post-thrombotique : mécanismes", "multiple", 2,
    "Syndrome post-thrombotique : mécanismes ?",
    ["Obstruction résiduelle", "Destruction valvulaire"],
    ["Veine", "Thrombose"],
    "Mécanisme",
    "Syndrome post-thrombotique : insuffisance veineuse chronique secondaire à une TVP, par obstruction résiduelle et destruction valvulaire (reflux) ; survient dans les mois ou années, pouvant survenir malgré un traitement anticoagulant bien conduit ; la compression ne prévient pas son apparition (étude SOX 2014 négative) ; score de Villalta.",
    CEMV, saisie=multiple("+Obstruction résiduelle", "+Destruction valvulaire", "Spasme artériel", "Lymphœdème congénital")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("ivc-c3-var1", "227-07", "signes", "Varice : définition", "unique", 2,
    "Varice : définition ?",
    ["Veine dilatée ≥ 3 mm debout"],
    ["Veine", "Jambe"],
    "Définition",
    "Varice : veine sous-cutanée dilatée ≥ 3 mm en position debout (C2) ; télangiectasies et veines réticulaires (C1) ; œdème (C3) ; troubles trophiques (C4a pigmentation-eczéma, C4b lipodermatosclérose-atrophie blanche, C4c corona phlebectatica ajouté par la révision 2020 de la CEAP) ; ulcère cicatrisé (C5) ou actif (C6).",
    CEAP, saisie=unique("+Veine dilatée ≥ 3 mm debout", "Veine dilatée ≥ 1 cm couchée", "Veine profonde thrombosée", "Télangiectasie de moins de 1 mm")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("ivc-d3-fdr1", "227-05", "etiologies", "IVC : facteurs favorisants", "multiple", 1,
    "Insuffisance veineuse chronique : facteurs favorisants ?",
    ["Grossesses multiples", "Antécédent de thrombose veineuse profonde", "Station debout prolongée"],
    ["Veines", "Jambes"],
    "Facteurs",
    "Facteurs favorisant l’insuffisance veineuse chronique : hérédité (principal), âge, sexe féminin, grossesses, obésité, station debout prolongée (professionnelle), sédentarité, exposition à la chaleur, antécédent de thrombose veineuse profonde (syndrome post-thrombotique).",
    CEMV, saisie=multiple("+Grossesses multiples", "+Antécédent de thrombose veineuse profonde", "+Station debout prolongée", "Tabagisme", "Activité sportive régulière")))
C(Carte("ivc-d3-ulc1", "227-08", "signes", "Ulcère veineux vs artériel", "multiple", 2,
    "Ulcère de jambe d’origine veineuse : caractères ?",
    ["Siège malléolaire interne", "Peu douloureux", "Dermite ocre périlésionnelle"],
    ["Jambe", "Plaie"],
    "Caractères",
    "Ulcère veineux (variqueux) : région malléolaire interne, peu douloureux, grand, superficiel, à bords plans, fond fibrineux ou bourgeonnant, sur peau de dermite ocre et lipodermatosclérose, pouls perçus ; ulcère artériel : distal ou suspendu, douloureux (calmé jambe pendante), creusant, à l’emporte-pièce, nécrotique, pouls abolis.",
    CEMV, saisie=multiple("+Siège malléolaire interne", "+Peu douloureux", "+Dermite ocre périlésionnelle", "Aspect creusant à l’emporte-pièce", "Nécrose noire sèche des orteils")))
C(Carte("ivc-d3-ceap1", "227-01", "maladies", "Classification CEAP", "match", 2,
    "Des télangiectasies à l’ulcère, classe CEAP et signe : appariez.",
    ["Appariement"],
    ["Veines", "Classification"],
    "CEAP",
    "Classification CEAP (clinique) : C0 pas de signe, C1 télangiectasies ou veines réticulaires, C2 varices (veine sous-cutanée dilatée ≥ 3 mm en position debout), C3 œdème, C4 troubles trophiques (dermite ocre, eczéma, lipodermatosclérose, atrophie blanche), C5 ulcère cicatrisé, C6 ulcère actif ; insuffisance veineuse chronique : C3 à C6.",
    CEAP, saisie=appariement(("C1", "Télangiectasies"), ("C2", "Varices"), ("C4", "Dermite ocre"), ("C6", "Ulcère actif"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("ivc-g3-ulc1", "227-08", "prises-en-charge", "Ulcère veineux : traitement", "multiple", 2,
    "Ulcère veineux pur : piliers du traitement ?",
    ["Compression veineuse forte", "Vérifier l’IPS avant compression", "Vaccination antitétanique à jour"],
    ["Veine", "Ulcère"],
    "Traitement",
    "Ulcère veineux : compression veineuse forte (bandes multicouches, 30-40 mmHg) après vérification de l’IPS (> 0,8 pour une compression forte), soins locaux (détersion, pansements adaptés), surélévation des jambes, marche, traitement de la cause (varices : ablation), vaccination antitétanique.",
    CEMV, saisie=multiple("+Compression veineuse forte", "+Vérifier l’IPS avant compression", "+Vaccination antitétanique à jour", "Antibiothérapie locale prolongée", "Repos strict au lit")))
C(Carte("ivc-g3-ceap1", "227-03", "scores", "Classification CEAP", "match", 3,
    "Des varices à l’ulcère, classe CEAP et signe : appariez.",
    ["Appariement"],
    ["Veine", "Classification"],
    "CEAP",
    "Classification CEAP (insuffisance veineuse chronique) : C0 sans signe, C1 télangiectasies, C2 varices, C3 œdème, C4 troubles trophiques (pigmentation, eczéma, lipodermatosclérose, atrophie blanche), C5 ulcère cicatrisé, C6 ulcère actif ; syndrome post-thrombotique : score de Villalta.",
    CEAP, saisie=appariement(("C2", "Varices"), ("C3", "Œdème"), ("C5", "Ulcère cicatrisé"), ("C6", "Ulcère actif"))))

# --- couverture 2026-12 (vague 40) ---
C(Carte("ivc-h3-diag1", "227-09", "imagerie", "IVC : échodoppler", "truefalse", 2,
    "Diagnostic de l’insuffisance veineuse chronique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Veine", "Jambe"],
    "Échodoppler",
    "IVC : échodoppler veineux : reflux pathologique > 0,5 s en superficiel, > 1 s en fémoro-poplité ; recherche de séquelles de thrombose, obstruction iliaque ; cartographie des varices ; mesure de l’IPS systématique pour éliminer une artériopathie associée ; angioscanner seulement en préthérapeutique.",
    CEMV, saisie=vrai_faux("V Reflux fémoro-poplité pathologique > 1 s | Reflux fémoro-poplité pathologique > 5 s", "V IPS systématique | IPS réservé aux diabétiques", "F Angioscanner en première intention | Angioscanner en préthérapeutique")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("ivc-i3-fdr1", "227-05", "etiologies", "IVC : facteurs favorisants", "multiple", 2,
    "Varices et œdèmes vespéraux : terrains et métiers favorisants ?",
    ["Grande taille", "Exposition à la chaleur", "Syndrome post-thrombotique"],
    ["Veine", "Jambe"],
    "Facteurs",
    "Facteurs favorisant l’insuffisance veineuse chronique : âge, hérédité, sexe féminin, grossesses, obésité, grande taille, station debout prolongée (professions), sédentarité, exposition à la chaleur, syndrome post-thrombotique.",
    CEMV, saisie=multiple("+Grande taille", "+Exposition à la chaleur", "+Syndrome post-thrombotique", "Tabagisme actif", "Marche régulière")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("ivc-l3-ulc1", "227-08", "signes", "Ulcère veineux", "truefalse", 2,
    "Ulcère veineux de jambe : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Jambe", "Veine"],
    "Variqueux",
    "Ulcère veineux : superficiel, bords irréguliers, fond fibrineux, peu douloureux, calmé jambe surélevée, siège malléolaire interne, peau péri-ulcéreuse avec dermite ocre, atrophie blanche, eczéma ; douleur de décubitus calmée jambe pendante : artériel ; IPS indispensable : compression forte (30-40 mmHg) si IPS > 0,8 ; ulcère mixte si IPS 0,7-0,9.",
    CEMV, saisie=vrai_faux("V Fond fibrineux, bords irréguliers | Fond nécrotique, à l’emporte-pièce", "V Atrophie blanche péri-ulcéreuse | Peau péri-ulcéreuse dépilée et froide", "F Compression forte si IPS < 0,5 | Compression forte si IPS > 0,8")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("ivc-m3-spt1", "227-03", "complications", "Syndrome post-thrombotique", "truefalse", 2,
    "Séquelles veineuses après une TVP, fréquence et prévention : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Jambe", "Thrombose"],
    "Post-thrombotique",
    "Le syndrome post-thrombotique est une IVC secondaire à une thrombose veineuse profonde, survenant chez 20 à 50 % des patients dans les mois à années suivant la TVP (œdème, douleurs, varices, troubles trophiques, ulcère), pouvant survenir malgré un traitement anticoagulant bien conduit ; prévention : traitement anticoagulant adapté, mobilisation précoce ; la compression systématique n’a pas montré de bénéfice (étude SOX 2014 négative).",
    CEMV, saisie=vrai_faux("V 20 à 50 % après une TVP | Moins de 1 % après une TVP", "V Possible malgré anticoagulation bien conduite | Prévenu par l’anticoagulation", "F Bénéfice démontré de la compression préventive (SOX) | Étude SOX négative")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("ivc-o3-spt1", "227-03", "complications", "Syndrome post-thrombotique", "truefalse", 2,
    "Syndrome post-thrombotique : signes et prévention après TVP, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Veine", "Thrombose"],
    "Post-thrombotique",
    "Le syndrome post-thrombotique est une IVC secondaire à une thrombose veineuse profonde, survenant chez 20 à 50 % des patients dans les mois à années suivant la TVP, pouvant survenir malgré un traitement anticoagulant bien conduit : lourdeurs, œdème, varices, troubles trophiques (dermite ocre, atrophie blanche, ulcère) ; classification CEAP ; prévention : traitement anticoagulant adapté, mobilisation précoce, compression.",
    CEMV, saisie=vrai_faux("V 20 à 50 % après une TVP | Moins de 1 % après une TVP", "V Possible malgré l’anticoagulation | Impossible sous anticoagulant", "F Atrophie blanche exclue | Atrophie blanche possible")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("ivc-q3-sig1", "227-03", "signes", "Syndrome post-thrombotique : signes", "multiple", 2,
    "Séquelles veineuses d’une TVP : manifestations cliniques attendues ?",
    ["Œdème de jambe", "Lourdeurs", "Varices secondaires", "Ulcère veineux"],
    ["Veine", "Thrombose"],
    "Clinique",
    "Syndrome post-thrombotique : insuffisance veineuse chronique secondaire à une TVP, pouvant survenir malgré un traitement anticoagulant bien conduit : œdème, lourdeurs, douleurs, varices secondaires, troubles trophiques (dermite ocre, ulcère) ; score de Villalta ; prévention : traitement anticoagulant adapté, mobilisation précoce.",
    CEMV, saisie=multiple("+Œdème de jambe", "+Lourdeurs", "+Varices secondaires", "+Ulcère veineux", "Claudication intermittente", "Gangrène des orteils")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-227-01", "227-09", "signes", "Insuffisance veineuse", "unique", 4,
    "Classification CEAP : que désigne C6 ?",
    ["Ulcère actif"],
    ["C5 : cicatrisé", "Stade maximal"],
    "Évaluation",
    "C1 télangiectasies, C2 varices, C3 œdème, C4 trophiques, C5 cicatrisé, C6 actif.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 227 Insuffisance veineuse chronique, varices", "https://www.cemv.fr"), saisie=unique("+Ulcère actif", "Dermite ocre", "Œdème", "Télangiectasies")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-227-02", "227-01", "scores", "Insuffisance veineuse", "unique", 7,
    "Atrophie blanche : quelle classe CEAP ?",
    ["C4b"],
    ["Avec la lipodermatosclérose", "Avant l’ulcère"],
    "Évaluation",
    "C5 : ulcère cicatrisé.",
    ("Lurie F et al. The 2020 update of the CEAP classification system. J Vasc Surg Venous Lymphat Disord 2020;8:342-52", "https://doi.org/10.1016/j.jvsv.2019.12.075"), saisie=unique("+C4b", "C2", "C5", "C1")))
C(Carte("v70-227-03", "227-09", "imagerie", "Insuffisance veineuse", "unique", 8,
    "Écho-Doppler : quelle durée de reflux saphène est pathologique ?",
    ["Plus de 0,5 seconde"],
    ["Patient debout", "Chasse du mollet"],
    "Repère",
    "Veine profonde fémorale ou poplitée : plus de 1 seconde.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 227 Insuffisance veineuse chronique, varices", "https://www.cemv.fr"), saisie=unique("+Plus de 0,5 seconde", "Plus de 5 secondes", "Plus de 10 secondes", "Plus de 1 minute")))
C(Carte("v70-227-04", "227-10", "medicaments", "Insuffisance veineuse", "unique", 8,
    "Sclérose à la mousse : quelle anomalie cardiaque la contre-indique ?",
    ["Foramen ovale perméable"],
    ["Bulles vers le cerveau", "Migraine avec aura"],
    "Traitement",
    "Contre-indication si le shunt est connu et symptomatique.",
    ("HAS · Prise en charge de l’ulcère de jambe à prédominance veineuse hors pansement (2006)", "https://www.has-sante.fr"), saisie=unique("+Foramen ovale perméable", "Hypertrophie du septum", "Bloc de branche droit", "Souffle innocent")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-227-05", "227-08", "maladies", "Ulcère de jambe", "unique", 7,
    "Ulcère très douloureux, bords violacés, nécrose de l’angiodermite : quel terrain ?",
    ["HTA et diabète"],
    ["Femme âgée", "Face antéro-externe de jambe"],
    "Risque",
    "Greffe cutanée précoce à visée antalgique.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 227 Insuffisance veineuse chronique, varices", "https://www.cemv.fr"), saisie=unique("+HTA et diabète", "Varices et obésité", "Insuffisance lymphatique", "Lèpre")))
C(Carte("v70-227-06", "227-09", "scores", "Insuffisance veineuse", "unique", 7,
    "Classification CEAP : que désigne C2 ?",
    ["Varices"],
    ["Diamètre d’au moins 3 mm", "Debout"],
    "Évaluation",
    "C3 : œdème ; C4 : troubles trophiques.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 227 Insuffisance veineuse chronique, varices", "https://www.cemv.fr"), saisie=unique("+Varices", "Télangiectasies", "Œdème", "Ulcère cicatrisé")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-227-07", "227-01", "signes", "Insuffisance veineuse", "unique", 7,
    "Lipodermatosclérose : quelle forme prend la jambe ?",
    ["Bouteille de champagne renversée"],
    ["Guêtre rigide", "CEAP C4b"],
    "Sémiologie",
    "Hypodermite scléreuse.",
    ("Lurie F et al. The 2020 update of the CEAP classification system. J Vasc Surg Venous Lymphat Disord 2020;8:342-52", "https://doi.org/10.1016/j.jvsv.2019.12.075"), saisie=unique("+Bouteille de champagne renversée", "Poteau", "Sabre", "Baïonnette")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-227-08", "227-02", "mecanismes", "Insuffisance veineuse", "unique", 7,
    "Quelle pompe assure surtout le retour veineux à la marche ?",
    ["Pompe musculaire du mollet"],
    ["Soléaire, jumeaux", "Semelle plantaire de Lejars"],
    "Mécanisme",
    "Ankylose : défaillance.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 227 Insuffisance veineuse chronique, varices", "https://www.cemv.fr"), saisie=unique("+Pompe musculaire du mollet", "Pompe cardiaque droite seule", "Voûte palatine", "Muscles du bras")))
C(Carte("v71-227-01", "227-10", "maladies", "Une bulle qui passe à gauche", "unique", 4,
    "Mousse sclérosante veineuse : quelle communication entre oreillettes est dangereuse ?",
    ["Foramen ovale perméable"],
    ["AVC", "Troubles visuels transitoires"],
    "Anomalie",
    "Des troubles visuels ou un AVC ont été décrits.",
    ("HAS · Prise en charge de l’ulcère de jambe à prédominance veineuse hors pansement (2006)", "https://www.has-sante.fr"), saisie=unique("+Foramen ovale perméable", "Rétrécissement mitral", "Sinus coronaire dilaté", "Prolapsus de la valve tricuspide")))
C(Carte("v71-227-02", "227-07", "etiologies", "Des métiers à risque", "unique", 1,
    "Coiffeuse, serveur, chirurgien : quel facteur commun aggrave leurs varices ?",
    ["Station debout prolongée"],
    ["Pompe du mollet au repos", "Chaleur aussi"],
    "Facteur",
    "La pompe du mollet y est au repos.",
    ("Lurie F et al. The 2020 update of the CEAP classification system. J Vasc Surg Venous Lymphat Disord 2020;8:342-52", "https://doi.org/10.1016/j.jvsv.2019.12.075"), saisie=unique("+Station debout prolongée", "Marche quotidienne", "Port de charges légères", "Travail au froid")))
C(Carte("v71-227-03", "227-07", "scores", "Un éventail à la cheville", "unique", 3,
    "Éventail de petites veines sous la malléole interne : quel stade CEAP ?",
    ["C4c"],
    ["Révision de 2020", "Risque d’ulcère"],
    "Stade",
    "La révision de 2020 l’a ajouté.",
    ("Lurie F et al. The 2020 update of the CEAP classification system. J Vasc Surg Venous Lymphat Disord 2020;8:342-52", "https://doi.org/10.1016/j.jvsv.2019.12.075"), saisie=unique("+C4c", "C1", "C2", "C6")))
C(Carte("v71-227-04", "227-07", "seuils", "Mesurée à l’écho-Doppler", "unique", 2,
    "À partir de quel calibre une veine superficielle tortueuse devient-elle une varice ?",
    ["Veine dilatée ≥ 3 mm debout"],
    ["Reflux associé", "Stade C2"],
    "Définition",
    "Elle correspond au stade C2.",
    ("Lurie F et al. The 2020 update of the CEAP classification system. J Vasc Surg Venous Lymphat Disord 2020;8:342-52", "https://doi.org/10.1016/j.jvsv.2019.12.075"), saisie=unique("+Veine dilatée ≥ 3 mm debout", "Veine dilatée ≥ 1 mm couché", "Veine dilatée ≥ 10 mm debout", "Veine profonde de 5 mm")))
C(Carte("v71-227-05", "227-07", "signes", "Quand la journée finit", "unique", 1,
    "Varices depuis dix ans : de quoi se plaint typiquement cette vendeuse ?",
    ["Lourdeur des jambes le soir"],
    ["Soulagée pieds surélevés", "Aggravée par la chaleur"],
    "Symptôme",
    "Elle cède en surélevant les membres.",
    ("Lurie F et al. The 2020 update of the CEAP classification system. J Vasc Surg Venous Lymphat Disord 2020;8:342-52", "https://doi.org/10.1016/j.jvsv.2019.12.075"), saisie=unique("+Lourdeur des jambes le soir", "Crampe du mollet à la marche", "Douleur du matin au réveil", "Pied froid la nuit")))
C(Carte("v71-227-06", "227-09", "scores", "Le dernier stade", "unique", 1,
    "Insuffisance veineuse la plus sévère de la classification CEAP : quel signe clinique ?",
    ["Ulcère actif"],
    ["C6", "Plaie ouverte"],
    "Stade",
    "Le stade C5 correspond à une plaie cicatrisée.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 227 Insuffisance veineuse chronique, varices", "https://www.cemv.fr"), saisie=unique("+Ulcère actif", "Œdème", "Télangiectasies", "Dermite ocre")))
C(Carte("v71-227-07", "227-09", "seuils", "Le sang qui redescend", "unique", 3,
    "Valve saphène incontinente : combien de temps le flux inversé doit-il durer ?",
    ["Plus de 0,5 seconde"],
    ["Manœuvre de compression du mollet", "Patient debout"],
    "Durée",
    "On examine le patient debout après compression du mollet.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 227 Insuffisance veineuse chronique, varices", "https://www.cemv.fr"), saisie=unique("+Plus de 0,5 seconde", "Plus de 10 secondes", "Plus de 0,01 seconde", "Plus de 30 secondes")))
C(Carte("v71-227-08", "227-09", "scores", "Plus de trois millimètres", "unique", 1,
    "Veines sinueuses de plus de 3 mm : quel signe de la CEAP ?",
    ["Varices"],
    ["Stade C2", "Station debout"],
    "Signe",
    "Les télangiectasies, plus fines, sont au stade C1.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 227 Insuffisance veineuse chronique, varices", "https://www.cemv.fr"), saisie=unique("+Varices", "Télangiectasies", "Œdème", "Ulcère cicatrisé")))
C(Carte("v71-227-09", "227-04", "methodologie", "Quand le stéthoscope se tait", "unique", 2,
    "Sensibilité de l’auscultation pour l’hypertrophie avec sténose de l’orifice aortique : quel ordre de grandeur ?",
    ["Environ 70 à 80 %"],
    ["Souffle parfois discret", "Écho en cas de doute"],
    "Ordre de grandeur",
    "Un doute conduit à l’échocardiographie.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 227 Insuffisance veineuse chronique, varices", "https://www.cemv.fr"), saisie=unique("+Environ 70 à 80 %", "Environ 10 à 20 %", "Environ 30 à 40 %", "Presque 100 %")))
C(Carte("v71-227-10", "227-02", "mecanismes", "Le cœur du mollet", "unique", 1,
    "Marcher soulage les jambes lourdes : quel moteur chasse le sang veineux vers le haut ?",
    ["Pompe musculaire du mollet"],
    ["Valvules antireflux", "Semelle plantaire auparavant"],
    "Moteur",
    "Les valvules empêchent le reflux.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 227 Insuffisance veineuse chronique, varices", "https://www.cemv.fr"), saisie=unique("+Pompe musculaire du mollet", "Contraction des artérioles", "Battement de l’aorte", "Osmose capillaire")))
C(Carte("v71-227-11", "227-08", "etiologies", "Le terrain des petites artères", "unique", 2,
    "Angiodermite nécrotique : quelles deux maladies chroniques la favorisent ?",
    ["HTA et diabète"],
    ["Femme après 60 ans", "Artérioles cutanées occluses"],
    "Terrain",
    "La douleur est disproportionnée par rapport à la taille de l’ulcère.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 227 Insuffisance veineuse chronique, varices", "https://www.cemv.fr"), saisie=unique("+HTA et diabète", "Goutte et psoriasis", "Asthme et eczéma", "Cirrhose et hémochromatose")))
C(Carte("v71-227-12", "227-03", "maladies", "Une cicatrice veineuse", "unique", 1,
    "Jambe gonflée et brune trois ans après une phlébite : que désigne le SPT ?",
    ["IVC secondaire à une thrombose profonde"],
    ["Valvules détruites", "Compression"],
    "Définition",
    "Il touche un tiers à la moitié des thromboses proximales.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 227 Insuffisance veineuse chronique, varices", "https://www.cemv.fr"), saisie=unique("+IVC secondaire à une thrombose profonde", "Récidive de TVP", "Lymphœdème congénital", "Artériopathie diabétique")))
C(Carte("v71-227-13", "227-03", "signes", "Des séquelles tardives", "unique", 1,
    "Phlébite guérie : quand guetter les premières séquelles veineuses ?",
    ["Mois ou années"],
    ["Souvent dans les deux ans", "Suivi prolongé"],
    "Délai",
    "On attend au moins trois à six mois avant d’en parler.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 227 Insuffisance veineuse chronique, varices", "https://www.cemv.fr"), saisie=unique("+Mois ou années", "Heures ou jours", "Dès la première semaine", "Pendant l’hospitalisation")))
C(Carte("v71-227-14", "227-03", "scores", "Cinq symptômes, six signes", "unique", 2,
    "Lourdeur, crampes, œdème, pigmentation notés après une TVP : quel score ?",
    ["Villalta"],
    ["SPT à partir de 5", "Sévère si ulcère"],
    "Score",
    "Il se calcule au moins trois mois après l’accident aigu.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 227 Insuffisance veineuse chronique, varices", "https://www.cemv.fr"), saisie=unique("+Villalta", "Wells", "Genève", "Khorana")))
C(Carte("v71-227-15", "227-03", "medicaments", "Un bas remis en question", "unique", 3,
    "Bas pendant deux ans pour éviter le SPT : que disent les essais ?",
    ["Discuté (SOX négative)"],
    ["Essai contre placebo", "Utile sur les symptômes"],
    "Niveau de preuve",
    "On les garde si la jambe gonfle ou fait mal.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 227 Insuffisance veineuse chronique, varices", "https://www.cemv.fr"), saisie=unique("+Discuté (SOX négative)", "Efficacité certaine", "Danger prouvé", "Bénéfice majeur chez tous")))
C(Carte("v71-227-16", "227-01", "scores", "Une cicatrice sans ulcère", "unique", 7,
    "Plaque ivoire cernée de capillaires dilatés à la cheville : quel stade veineux ?",
    ["C4b"],
    ["CEAP", "Peau fragile"],
    "Stade",
    "La lipodermatosclérose est classée au même stade.",
    ("Lurie F et al. The 2020 update of the CEAP classification system. J Vasc Surg Venous Lymphat Disord 2020;8:342-52", "https://doi.org/10.1016/j.jvsv.2019.12.075"), saisie=unique("+C4b", "C2", "C3", "C6")))
C(Carte("v71-227-17", "227-01", "signes", "Taille fine, mollet rond", "unique", 7,
    "Panniculite scléreuse du bas de jambe variqueux : à quel objet la compare-t-on ?",
    ["Une bouteille de champagne renversée"],
    ["Guêtre rigide", "Lipodermatosclérose"],
    "Comparaison",
    "Le tiers inférieur se rétrécit, l’œdème siège au-dessus.",
    ("Lurie F et al. The 2020 update of the CEAP classification system. J Vasc Surg Venous Lymphat Disord 2020;8:342-52", "https://doi.org/10.1016/j.jvsv.2019.12.075"), saisie=unique("+Une bouteille de champagne renversée", "Un poteau", "Une peau de crocodile", "Un tronc d’éléphant")))
C(Carte("v71-227-18", "227-01", "seuils", "Trois millimètres debout", "unique", 6,
    "Varice : quel diamètre minimal debout la distingue d’une veine réticulaire ?",
    ["3 mm"],
    ["Sous-cutanée, tortueuse", "Reflux au Doppler"],
    "Diamètre",
    "Sous 1 mm, on parle de télangiectasies.",
    ("Lurie F et al. The 2020 update of the CEAP classification system. J Vasc Surg Venous Lymphat Disord 2020;8:342-52", "https://doi.org/10.1016/j.jvsv.2019.12.075"), saisie=unique("+3 mm", "1 mm", "10 mm", "20 mm")))
C(Carte("v71-227-19", "227-05", "etiologies", "Toute la journée près du four", "unique", 3,
    "Boulanger aux jambes lourdes le soir : quel facteur professionnel aggrave ses varices ?",
    ["Exposition à la chaleur"],
    ["Dilatation des veines", "Station debout associée"],
    "Facteur",
    "La grande taille et les grossesses sont d’autres facteurs.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 227 Insuffisance veineuse chronique, varices", "https://www.cemv.fr"), saisie=unique("+Exposition à la chaleur", "Exposition à la farine", "Exposition au bruit", "Exposition aux vibrations")))
C(Carte("v71-227-20", "227-05", "etiologies", "Le caillot laisse des traces", "unique", 4,
    "Varices après une phlébite ancienne : quel nom porte ce tableau ?",
    ["Syndrome post-thrombotique"],
    ["Reflux ou obstruction profonde", "Compression au long cours"],
    "Nom",
    "L’ulcère veineux en est la forme la plus sévère.",
    ("Collège des enseignants de médecine vasculaire · Référentiel, item 227 Insuffisance veineuse chronique, varices", "https://www.cemv.fr"), saisie=unique("+Syndrome post-thrombotique", "Syndrome de Cockett", "Syndrome des loges", "Syndrome de Raynaud")))
