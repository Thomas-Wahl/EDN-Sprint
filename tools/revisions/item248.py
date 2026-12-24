"""Item 248 · Prévention primaire par la nutrition chez l’adulte et l’enfant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEN = ("Collège des enseignants de nutrition · Référentiel, item 248 Prévention primaire par la nutrition", "https://www.sfnutrition.org")
SPF = ("Santé publique France · Recommandations relatives à l’alimentation, à l’activité physique et à la sédentarité (PNNS 4, 2019)", "https://www.mangerbouger.fr")
OMS = ("OMS · Lignes directrices sur l’activité physique et la sédentarité (2020)", "https://www.who.int")

LOT = Lot(items=[248], theme={248: "prevention"}, icone={248: "metabolism"}, etiquette={248: "Prévention par la nutrition"})
C = LOT.cartes.append

C(Carte("pnut-definitions", "248-01", "methodologie", "Activité physique, inactivité et sédentarité", "match", 1,
    "Activité physique et sédentarité : associez chaque notion à sa définition.",
    ["Sédentarité → position assise ou allongée éveillée"],
    ["Inactivité", "Condition physique"],
    "Distinguer",
    "Activité physique : tout mouvement corporel produit par les muscles squelettiques entraînant une dépense énergétique supérieure au repos. Inactivité physique : niveau d’activité inférieur aux recommandations. Sédentarité : situation d’éveil caractérisée par une faible dépense énergétique en position assise ou allongée (écrans, transports, bureau) ; on peut être actif et sédentaire. Condition physique : ensemble des capacités (endurance cardiorespiratoire, force, souplesse, équilibre) permettant de réaliser des activités physiques.",
    OMS, saisie=appariement(("Activité physique", "Mouvement augmentant la dépense énergétique"), ("Inactivité physique", "Niveau sous les recommandations"), ("Sédentarité", "Position assise éveillée prolongée"), ("Condition physique", "Capacités physiques mesurables"))))
C(Carte("pnut-modalites", "248-02", "methodologie", "Modalités d’activité physique", "sort", 2,
    "Activité d’intensité modérée ou élevée ?",
    ["Course à pied : élevée"],
    ["MET", "Essoufflement"],
    "Intensité",
    "Modalités d’activité physique : type (endurance aérobie, renforcement musculaire, souplesse, équilibre), contexte (déplacements actifs, travail, domestique, loisirs et sport), intensité (légère, inférieure à 3 MET ; modérée, 3 à 6 MET, essoufflement modéré, conversation possible : marche rapide, vélo tranquille, jardinage ; élevée, plus de 6 MET, conversation difficile : course, natation rapide, football), durée et fréquence.",
    OMS, saisie=tri("Modérée", "Élevée", a=["Marche rapide", "Jardinage", "Vélo tranquille"], b=["Course à pied", "Football", "Natation rapide"])))
C(Carte("pnut-evaluation", "248-03", "methodologie", "Évaluation du niveau d’activité physique", "multi", 3,
    "Outils d’évaluation du niveau d’activité physique ?",
    ["Questionnaire (GPAQ, Ricci et Gagnon)"],
    ["Nombre de pas", "Capteur porté"],
    "Mesurer",
    "Évaluation du niveau d’activité physique : questionnaires (GPAQ de l’OMS, questionnaire de Ricci et Gagnon, IPAQ), podomètre ou applications (nombre de pas, objectif indicatif d’environ 7 000 à 10 000 pas par jour), accéléromètres, cardiofréquencemètres ; évaluation de la condition physique (test de marche de 6 minutes, force de préhension, test du lever de chaise) et du temps de sédentarité (temps d’écran, temps assis).",
    CEN, saisie=multiple("+Questionnaire GPAQ", "+Podomètre", "+Accéléromètre", "+Test de marche de 6 minutes", "Dosage de la vitamine D", "Dosage de la ferritine")))
C(Carte("pnut-entretien", "248-04", "methodologie", "Évaluer l’activité physique à l’entretien", "truefalse", 3,
    "Vrai ou faux sur l’évaluation de l’activité physique en consultation ?",
    ["Explorer déplacements, travail, loisirs et sédentarité"],
    ["Contexte", "Temps d’écran"],
    "Tous les domaines",
    "À l’entretien, explorer chaque domaine : déplacements (marche, vélo), activité professionnelle ou scolaire, activités domestiques, loisirs et sports (type, intensité, durée, fréquence), temps de sédentarité (heures assises, temps d’écran), ainsi que la motivation, les préférences, les freins et les antécédents (blessures, maladies). Cela permet de fixer des objectifs personnalisés et progressifs.",
    CEN, saisie=vrai_faux("V Les déplacements actifs comptent comme activité physique | Les déplacements actifs ne comptent pas", "V Le temps d’écran est évalué | Le temps d’écran n’est pas évalué", "F Le sport en club est la seule activité prise en compte", "F La motivation du patient n’a pas d’importance | La motivation du patient est évaluée")))
C(Carte("pnut-effets-ap", "248-05", "prises-en-charge", "Effets de l’activité physique en prévention primaire", "multi", 1,
    "Effets de l’activité physique régulière en prévention primaire ?",
    ["Réduction de la mortalité toutes causes"],
    ["Oncologie", "Santé mentale"],
    "Bénéfices",
    "En prévention primaire, l’activité physique régulière et une bonne condition physique réduisent la mortalité toutes causes, les maladies cardiovasculaires, l’HTA, le diabète de type 2, l’obésité, certains cancers (côlon, sein, endomètre), l’ostéoporose et les chutes, la dépression et l’anxiété, le déclin cognitif ; elles améliorent le sommeil et la qualité de vie. Chez l’enfant : développement moteur, osseux, cardiorespiratoire et des compétences sociales. Relation dose-effet, bénéfice dès les faibles niveaux.",
    OMS, saisie=multiple("+Réduction de la mortalité", "+Moins de cancers du côlon", "+Moins de diabète de type 2", "+Moins de dépression", "Augmentation du risque d’ostéoporose", "Augmentation de la pression artérielle de repos")))
C(Carte("pnut-effets-alimentation", "248-06", "sante-publique", "Effets de l’alimentation sur la santé", "sort", 2,
    "Facteur alimentaire protecteur ou facteur de risque ?",
    ["Charcuterie : risque"],
    ["Fibres", "Sel"],
    "Effets",
    "Facteurs protecteurs : fruits et légumes, fibres et céréales complètes (cancer colorectal, maladies cardiovasculaires, diabète), légumineuses, fruits à coque, poissons gras, huiles riches en oméga-3, produits laitiers en quantité modérée, allaitement maternel. Facteurs de risque : excès de sel (HTA, cancer de l’estomac), viandes rouges et charcuteries (cancer colorectal ; la charcuterie est cancérogène certain), boissons sucrées et sucres ajoutés (obésité, diabète, caries), alcool (cancers, dès le premier verre), aliments ultra-transformés, excès d’acides gras saturés et trans.",
    SPF, saisie=tri("Protecteur", "Risque", a=["Fibres", "Fruits et légumes", "Légumineuses"], b=["Charcuterie", "Boissons sucrées", "Excès de sel"])))
C(Carte("pnut-sedentarite", "248-07", "complications", "Effets de l’inactivité et de la sédentarité", "truefalse", 2,
    "Vrai ou faux sur l’inactivité physique et la sédentarité ?",
    ["La sédentarité est un facteur de risque indépendant"],
    ["Temps assis", "Mortalité"],
    "Indépendant",
    "L’inactivité physique est l’un des principaux facteurs de risque de mortalité dans le monde (maladies cardiovasculaires, diabète, cancers, obésité). La sédentarité (temps assis prolongé, écrans) est un facteur de risque indépendant du niveau d’activité physique : il faut à la fois bouger plus et rompre les périodes assises (se lever toutes les 30 minutes à 1 heure, limiter les écrans, en particulier chez l’enfant).",
    OMS, saisie=vrai_faux("V La sédentarité est un facteur de risque indépendant | La sédentarité n’est pas un facteur de risque indépendant", "V Il faut interrompre régulièrement le temps assis | Le temps assis peut rester continu sans risque", "F Une heure de sport efface la sédentarité de la journée", "F L’inactivité n’a pas d’effet sur la mortalité | L’inactivité augmente la mortalité")))
C(Carte("pnut-freins", "248-08", "etiologies", "Freins aux changements de comportement", "multi", 3,
    "Freins aux changements de comportements alimentaires et d’activité physique ?",
    ["Manque de temps ressenti"],
    ["Budget", "Environnement"],
    "Freins",
    "Freins : individuels (manque de temps, de motivation, de connaissances, croyances, faible sentiment d’efficacité personnelle, douleurs ou maladies, plaisir associé aux habitudes), sociaux et économiques (coût des aliments sains, précarité, horaires de travail, normes familiales et culturelles), environnementaux (offre alimentaire, publicité, absence d’infrastructures, insécurité). Leviers : entretien motivationnel, objectifs progressifs, environnement favorable (Nutri-Score, aménagements urbains).",
    CEN, saisie=multiple("+Manque de temps", "+Coût des aliments", "+Faible sentiment d’efficacité personnelle", "+Absence d’infrastructures", "Excès d’informations nutritionnelles validées", "Accès facile aux équipements sportifs")))
C(Carte("pnut-reperes", "248-09", "seuils", "Repères de consommation", "match", 2,
    "Associez chaque catégorie d’aliments à son repère de consommation (PNNS 4).",
    ["Fruits et légumes → au moins 5 par jour"],
    ["Légumineuses", "Poisson"],
    "Repères",
    "Repères PNNS 4 (2019) pour l’adulte : au moins 5 fruits et légumes par jour, légumineuses au moins 2 fois par semaine, une petite poignée de fruits à coque non salés par jour, féculents complets au quotidien, poisson 2 fois par semaine dont un poisson gras, produits laitiers 2 par jour, viande (hors volaille) moins de 500 g par semaine, charcuterie moins de 150 g par semaine, limiter les boissons sucrées, le sel et les produits ultra-transformés, alcool maximum 10 verres par semaine et pas tous les jours.",
    SPF, saisie=appariement(("Fruits et légumes", "Au moins 5 par jour"), ("Légumineuses", "Au moins 2 fois par semaine"), ("Poisson", "2 fois par semaine"), ("Charcuterie", "Moins de 150 g par semaine"))))
C(Carte("pnut-enfant", "248-10", "prises-en-charge", "Conseils aux parents pour l’alimentation de l’enfant", "truefalse", 2,
    "Vrai ou faux sur les conseils alimentaires aux parents ?",
    ["Eau comme seule boisson indispensable"],
    ["Diversification", "Écrans"],
    "Repères",
    "Conseils aux parents : allaitement maternel exclusif recommandé jusqu’à 6 mois si possible, diversification alimentaire entre 4 et 6 mois (introduction des allergènes sans retard), 4 repas par jour sans grignotage, eau comme seule boisson indispensable (pas de boissons sucrées ni de jus en excès), repas en famille sans écran, respect des signaux de faim et de satiété de l’enfant (ne pas forcer), portions adaptées, ne pas utiliser la nourriture comme récompense, aliments peu transformés, limiter sel et sucres ajoutés, activité physique quotidienne.",
    SPF, saisie=vrai_faux("V L’eau est la seule boisson indispensable | Les jus de fruits sont indispensables", "V Les repas se prennent sans écran | Les repas devant un écran sont conseillés", "F Il faut retarder l’introduction des allergènes | Les allergènes s’introduisent sans retard", "F Il faut forcer l’enfant à finir son assiette | L’enfant n’est pas forcé à finir son assiette")))
C(Carte("pnut-ap-reco", "248-11", "prises-en-charge", "Recommandations d’activité physique", "match", 1,
    "Associez chaque population à sa recommandation d’activité physique.",
    ["Enfant et adolescent → 60 minutes par jour"],
    ["Adulte", "Sujet âgé"],
    "Recommandations",
    "Recommandations (OMS 2020, PNNS) : enfant et adolescent (5-17 ans), au moins 60 minutes par jour d’activité modérée à soutenue, dont des activités renforçant muscles et os 3 fois par semaine ; enfant de moins de 5 ans, au moins 3 heures d’activité par jour, pas d’écran avant 3 ans. Adulte : 150 à 300 minutes par semaine d’intensité modérée (ou 75 à 150 minutes soutenue), renforcement musculaire au moins 2 jours par semaine. Sujet âgé : idem, avec exercices d’équilibre au moins 3 jours par semaine. Pour tous : limiter la sédentarité.",
    OMS, saisie=appariement(("Enfant de 5 à 17 ans", "60 minutes par jour"), ("Adulte", "150 minutes modérées par semaine"), ("Sujet âgé", "Exercices d’équilibre en plus"))))
C(Carte("pnut-equilibre", "248-12", "prises-en-charge", "Principes d’une alimentation équilibrée", "multi", 1,
    "Principes d’une alimentation équilibrée chez l’adulte ?",
    ["Alimentation variée"],
    ["Légumineuses", "Additifs"],
    "Variété",
    "Alimentation équilibrée : variée, en quantité adaptée aux besoins, structurée en 3 repas (plus éventuellement une collation), riche en végétaux (fruits, légumes, légumineuses, céréales complètes, fruits à coque), apports protéiques diversifiés (privilégier volaille, poisson, œufs, légumineuses), matières grasses de qualité (huiles de colza et d’olive), produits laitiers modérés, eau à volonté, limitation du sel, des sucres ajoutés, des produits ultra-transformés, des charcuteries et de l’alcool. Le Nutri-Score aide au choix des produits. Plaisir et convivialité font partie de l’équilibre.",
    SPF, saisie=multiple("+Alimentation variée", "+Riche en fibres", "+Huiles de colza et d’olive", "+Limiter les produits ultra-transformés", "Supprimer totalement les matières grasses", "Repas unique quotidien")))
C(Carte("pnut-moyens", "248-13", "sante-publique", "Moyens de la prévention primaire par la nutrition", "multi", 3,
    "Moyens collectifs de prévention primaire par la nutrition ?",
    ["Programme national nutrition santé"],
    ["Étiquetage", "Cantine"],
    "Collectif et individuel",
    "Moyens : programme national nutrition santé (PNNS, depuis 2001) et repères nutritionnels, campagnes d’information (mangerbouger.fr), étiquetage nutritionnel (Nutri-Score), réglementation (restauration scolaire, encadrement de la publicité pour les enfants, taxe sur les boissons sucrées, réduction du sel dans le pain), aménagements urbains favorables aux mobilités actives, éducation nutritionnelle à l’école, conseil individuel par le médecin traitant et la PMI (suivi des courbes de corpulence), prescription d’activité physique.",
    SPF, saisie=multiple("+Programme national nutrition santé", "+Nutri-Score", "+Taxe sur les boissons sucrées", "+Encadrement de la restauration scolaire", "Publicité libre pour les enfants", "Distributeurs de sodas dans les écoles")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "pnut-definitions": "edn-248-01-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 18) ---
C(Carte("pnut-o-eq1", "248-12", "prises-en-charge", "Alimentation équilibrée", "truefalse", 3,
    "Alimentation équilibrée : vrai ou faux ?",
    ["Évaluer"],
    ["PNNS", "Repas"],
    "Principes",
    "Alimentation variée, en quantité adaptée aux besoins, structurée en 3 repas (± collation), riche en fruits, légumes, légumineuses et céréales complètes ; apports protéiques diversifiés ; matières grasses de qualité (colza, noix, olive) ; limiter sel, sucre, produits ultra-transformés. Le Nutri-Score aide au choix des produits ; plaisir et convivialité font partie de l’équilibre.",
    SPF, saisie=vrai_faux("V Structurée en 3 repas | Repas sautés recommandés", "V Plaisir et convivialité inclus | Plaisir sans importance", "V Nutri-Score aide au choix | Nutri-Score sans intérêt")))
C(Carte("pnut-o-eq2", "248-12", "sante-publique", "Nutri-Score", "unique", 3,
    "Nutri-Score : objectif ?",
    ["Comparer la qualité nutritionnelle"],
    ["Étiquetage", "Lettres"],
    "Étiquetage",
    "Le Nutri-Score (A à E) aide à comparer la qualité nutritionnelle des produits d’une même catégorie au moment de l’achat ; il ne remplace pas l’équilibre global de l’alimentation.",
    SPF, saisie=unique("+Comparer la qualité nutritionnelle", "Indiquer le prix au kilo", "Signaler les allergènes", "Mesurer l’empreinte carbone")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("pnut-i-ap1", "248-05", "sante-publique", "Activité physique : bénéfices", "multiple", 3,
    "Sédentaire qui reprend une activité : maladies évitées ?",
    ["Moins de maladies cardiovasculaires", "Moins de diabète de type 2", "Moins de certains cancers", "Moins de déclin cognitif"],
    ["Dose-effet", "Faible niveau"],
    "Prévention",
    "En prévention primaire, l’activité physique régulière et la condition physique réduisent la mortalité, les maladies cardiovasculaires, le diabète de type 2, certains cancers (côlon, sein), la dépression, le déclin cognitif. Relation dose-effet, avec un bénéfice dès les faibles niveaux.",
    OMS, saisie=multiple("+Moins de maladies cardiovasculaires", "+Moins de diabète de type 2", "+Moins de certains cancers", "+Moins de déclin cognitif", "Plus de fractures ostéoporotiques", "Plus d’hypertension artérielle")))
C(Carte("pnut-i-ap2", "248-05", "sante-publique", "Activité physique : dose-effet", "vrai_faux", 3,
    "Activité physique et santé : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Relation", "Niveau"],
    "Dose",
    "Relation dose-effet entre activité physique et santé, avec un bénéfice dès les faibles niveaux d’activité ; la condition physique (capacité cardiorespiratoire) est elle-même un fort prédicteur de mortalité.",
    OMS, saisie=vrai_faux("V Bénéfice dès les faibles niveaux | Bénéfice au-delà de 5 heures par semaine", "V Relation dose-effet | Absence de relation dose-effet", "V Condition physique prédictive de mortalité | Condition physique sans valeur pronostique")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("pnut-l-ali1", "248-06", "etiologies", "Alimentation et santé", "match", 3,
    "Aliment et effet : appariez.",
    ["Appariement"],
    ["Nutrition", "Prévention"],
    "Effets",
    "Protecteurs : céréales complètes, fruits et légumes, légumineuses, huiles riches en oméga-3 (colza, noix), produits laitiers en quantité modérée. Délétères : excès d’acides gras saturés, sel, sucres ajoutés, aliments ultra-transformés ; la charcuterie est cancérogène certain (CIRC groupe 1), la viande rouge probable.",
    OMS, saisie=appariement(("Charcuterie", "Cancérogène certain"), ("Viande rouge", "Cancérogène probable"), ("Huile de colza", "Riche en oméga-3"), ("Céréales complètes", "Protectrices"))))
C(Carte("pnut-l-sed1", "248-07", "etiologies", "Sédentarité", "truefalse", 3,
    "Sédentarité et santé : vrai ou faux ?",
    ["Évaluer"],
    ["Assis", "Écrans"],
    "Effets",
    "La sédentarité (temps assis) augmente le risque de maladies cardiovasculaires, de diabète et la mortalité, indépendamment du niveau d’activité physique : il faut à la fois bouger plus et rompre les périodes assises (se lever toutes les 30 minutes à 1 heure), limiter les écrans, en particulier chez l’enfant.",
    SPF, saisie=vrai_faux("V Risque indépendant de l’activité physique | Risque annulé par le sport", "V Se lever 1 à 2 fois par heure | Se lever une fois par jour suffit", "V Limiter les écrans chez l’enfant | Écrans sans lien avec la sédentarité")))
C(Carte("pnut-l-sed2", "248-07", "prises-en-charge", "Rompre la sédentarité", "unique", 3,
    "Travail de bureau : conseil contre la sédentarité ?",
    ["Se lever 1 à 2 fois par heure"],
    ["Assis", "Bureau"],
    "Conseil",
    "Recommandation : rompre les périodes assises en se levant et en bougeant quelques minutes toutes les 30 minutes à 1 heure, en plus de l’activité physique hebdomadaire.",
    SPF, saisie=unique("+Se lever 1 à 2 fois par heure", "Faire une heure de sport le dimanche", "Rester assis mais bien droit", "Se lever une fois par demi-journée")))
C(Carte("pnut-l-mod1", "248-02", "seuils", "Intensité de l’activité physique", "match", 3,
    "Intensité et dépense en MET : appariez.",
    ["Appariement"],
    ["Effort", "Énergie"],
    "Intensités",
    "Modalités : endurance aérobie, renforcement musculaire, souplesse, équilibre, activités de la vie quotidienne et déplacements actifs. Intensité : faible inférieure à 3 MET, modérée de 3 à 6 MET, élevée au-delà de 6 MET.",
    OMS, saisie=appariement(("Faible", "< 3 MET"), ("Modérée", "3 à 6 MET"), ("Élevée", "> 6 MET"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("pnut-a-eva1", "248-03", "methodologie", "Évaluer l’activité physique", "multiple", 3,
    "Mesurer l’activité physique d’un patient : outils ?",
    ["Questionnaire validé", "Podomètre", "Test du lever de chaise"],
    ["Sédentarité", "Condition"],
    "Évaluation",
    "Évaluation du niveau d’activité physique (questionnaires validés type GPAQ, podomètre avec objectif indicatif d’environ 7 000 à 10 000 pas par jour) et du temps de sédentarité ; évaluation de la condition physique (test de marche de 6 minutes, test du lever de chaise, force de préhension).",
    OMS, saisie=multiple("+Questionnaire validé", "+Podomètre", "+Test du lever de chaise", "Dosage de la CRP", "Échographie abdominale")))
C(Carte("pnut-a-eva2", "248-03", "seuils", "Repère de pas quotidiens", "unique", 2,
    "Podomètre : objectif indicatif de pas par jour ?",
    ["7 000 à 10 000"],
    ["Marche", "Activité"],
    "Repère",
    "Un objectif indicatif d’environ 7 000 à 10 000 pas par jour est associé à une baisse de la mortalité chez l’adulte.",
    OMS, saisie=unique("+7 000 à 10 000", "500 à 1 000", "30 000 à 40 000", "2 000 à 3 000")))
C(Carte("pnut-a-eva3", "248-03", "methodologie", "Condition physique", "match", 3,
    "Test et capacité évaluée : appariez.",
    ["Appariement"],
    ["Aptitude", "Mesure"],
    "Condition physique",
    "Test de marche de 6 minutes : endurance cardiorespiratoire. Lever de chaise : force des membres inférieurs. Dynamomètre de préhension : force musculaire globale. Appui unipodal : équilibre.",
    OMS, saisie=appariement(("Marche de 6 minutes", "Endurance"), ("Lever de chaise", "Force des membres inférieurs"), ("Force de préhension", "Force musculaire globale"), ("Appui unipodal", "Équilibre"))))
C(Carte("pnut-a-pnns1", "248-09", "prises-en-charge", "Repères PNNS 4", "match", 3,
    "Aliment et repère PNNS : appariez.",
    ["Appariement"],
    ["Nutrition", "Santé"],
    "Repères",
    "Repères PNNS 4 : au moins 5 fruits et légumes par jour ; une petite poignée de fruits à coque non salés par jour ; produits laitiers 2 par jour ; féculents complets au quotidien ; légumes secs au moins 2 fois par semaine ; alcool maximum 10 verres par semaine ; limiter les boissons sucrées, la charcuterie et la viande rouge.",
    SPF, saisie=appariement(("Fruits à coque", "Une petite poignée par jour"), ("Produits laitiers", "2 par jour"), ("Alcool", "10 verres par semaine au plus"), ("Légumes secs", "2 fois par semaine au moins"))))
C(Carte("pnut-a-pnns2", "248-09", "prises-en-charge", "PNNS : à augmenter", "multiple", 3,
    "PNNS 4 : consommations à augmenter ?",
    ["Fruits à coque non salés", "Féculents complets", "Légumes secs"],
    ["Repères", "Santé"],
    "Repères",
    "À augmenter : fruits et légumes, fruits à coque non salés, légumes secs, féculents complets, activité physique. À réduire : boissons sucrées, alcool, charcuterie, viande rouge, sel, produits ultra-transformés.",
    SPF, saisie=multiple("+Fruits à coque non salés", "+Féculents complets", "+Légumes secs", "Boissons sucrées", "Charcuterie")))
C(Carte("pnut-a-def1", "248-01", "methodologie", "Activité physique et sédentarité", "match", 3,
    "Activité physique, notion et définition : appariez.",
    ["Appariement"],
    ["Corps", "Énergie"],
    "Définitions",
    "Activité physique : tout mouvement corporel produit par les muscles squelettiques entraînant une dépense énergétique supérieure au repos (loisirs, travail, transports). Inactivité physique : niveau inférieur aux recommandations. Sédentarité : temps assis ou allongé éveillé à faible dépense ; on peut être actif et sédentaire. Condition physique : endurance cardiorespiratoire, force, souplesse, équilibre.",
    OMS, saisie=appariement(("Activité physique", "Mouvement avec dépense accrue"), ("Inactivité physique", "Sous les recommandations"), ("Sédentarité", "Temps assis éveillé"), ("Condition physique", "Endurance et force"))))
C(Carte("pnut-a-def2", "248-01", "methodologie", "Actif et sédentaire", "truefalse", 3,
    "Activité physique et sédentarité : vrai ou faux ?",
    ["Évaluer"],
    ["Assis", "Recommandations"],
    "Définitions",
    "Sédentarité et inactivité sont distinctes : on peut être actif (atteindre les recommandations) et sédentaire (longues heures assis). Les transports actifs (vélo, marche) comptent comme activité physique.",
    OMS, saisie=vrai_faux("V Actif et sédentaire possible | Actif donc non sédentaire", "V Transports actifs comptés | Transports exclus de l’activité", "V Souplesse composante de la condition | Souplesse hors de la condition physique")))
C(Carte("pnut-a-pre1", "248-13", "prises-en-charge", "Prévention primaire nutritionnelle", "match", 3,
    "Niveau d’action et exemple : appariez.",
    ["Appariement"],
    ["Population", "Individu"],
    "Prévention",
    "Individuel : conseil par le médecin traitant, suivi des courbes de corpulence, prescription d’activité physique. Collectif : éducation nutritionnelle à l’école, encadrement de la publicité pour les enfants, Nutri-Score. Environnemental : aménagements urbains favorables aux mobilités actives.",
    SPF, saisie=appariement(("Médecin traitant", "Conseil individuel"), ("École", "Éducation nutritionnelle"), ("Urbanisme", "Mobilités actives"), ("Publicité", "Encadrement pour les enfants"))))
C(Carte("pnut-a-fre1", "248-08", "prises-en-charge", "Freins au changement", "multiple", 3,
    "Changement de comportement nutritionnel : freins ?",
    ["Plaisir associé aux habitudes", "Horaires de travail", "Normes familiales"],
    ["Motivation", "Environnement"],
    "Freins",
    "Freins : plaisir associé aux habitudes, contraintes de temps (horaires de travail), coût, normes familiales et culturelles, environnement défavorable, faible sentiment d’efficacité. Leviers : entretien motivationnel, objectifs progressifs, environnement favorable.",
    SPF, saisie=multiple("+Plaisir associé aux habitudes", "+Horaires de travail", "+Normes familiales", "Objectifs progressifs", "Entretien motivationnel")))
C(Carte("pnut-a-fre2", "248-08", "prises-en-charge", "Leviers du changement", "unique", 3,
    "Ambivalence face au changement alimentaire : approche ?",
    ["Entretien motivationnel"],
    ["Motivation", "Ambivalence"],
    "Leviers",
    "L’entretien motivationnel explore l’ambivalence et renforce la motivation ; il s’associe à des objectifs progressifs et réalistes.",
    SPF, saisie=unique("+Entretien motivationnel", "Injonction autoritaire", "Régime strict imposé", "Menace de complications")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("pnut-c-ap1", "248-11", "prises-en-charge", "Activité physique selon l’âge", "match", 3,
    "Âge et recommandation d’activité physique : appariez.",
    ["Appariement"],
    ["OMS", "Sédentarité"],
    "Recommandations",
    "Adulte : 150 à 300 min d’intensité modérée par semaine et renforcement musculaire au moins 2 jours par semaine. Enfant de 5-17 ans : 60 min par jour, dont des activités renforçant muscles et os 3 fois par semaine. Enfant de 3-4 ans : au moins 3 heures d’activité par jour. Pas d’écran avant 3 ans ; limiter la sédentarité.",
    OMS, saisie=appariement(("Adulte", "150 à 300 min par semaine"), ("5 à 17 ans", "60 min par jour"), ("3 à 4 ans", "3 heures par jour"), ("Moins de 3 ans", "Pas d’écran"))))
C(Carte("pnut-c-ap2", "248-11", "prises-en-charge", "Renforcement musculaire", "unique", 2,
    "Renforcement musculaire chez l’adulte : quelle fréquence est recommandée ?",
    ["Au moins 2 jours par semaine"],
    ["Muscles", "OMS"],
    "Recommandation",
    "Renforcement musculaire au moins 2 jours par semaine chez l’adulte, en plus de l’activité d’endurance.",
    OMS, saisie=unique("+Au moins 2 jours par semaine", "Une fois par mois", "Une fois par an", "Deux fois par jour")))
C(Carte("pnut-c-ali1", "248-10", "prises-en-charge", "Alimentation de l’enfant", "truefalse", 2,
    "Diversification et récompenses alimentaires : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Repas", "Enfant"],
    "Conseils",
    "Allaitement maternel exclusif recommandé jusqu’à 6 mois si possible, diversification entre 4 et 6 mois ; 4 repas par jour sans grignotage ; pas de boissons sucrées ni de jus en excès ; respect des signaux de faim ; ne pas utiliser la nourriture comme récompense.",
    SPF, saisie=vrai_faux("V Diversification entre 4 et 6 mois | Diversification après 12 mois", "V Nourriture non utilisée en récompense | Nourriture utilisée en récompense", "V Quatre repas sans grignotage | Six collations libres par jour")))
C(Carte("pnut-c-ent1", "248-04", "prises-en-charge", "Interroger sur l’activité physique", "multiple", 2,
    "Entretien : paramètres de l’activité physique à préciser ?",
    ["Fréquence", "Intensité", "Heures assises"],
    ["Habitudes", "Évaluation"],
    "Entretien",
    "À l’entretien : type, fréquence, durée, intensité de l’activité (domestique, professionnelle ou scolaire, loisirs, transports) et temps de sédentarité (heures assises, écrans), pour fixer des objectifs personnalisés.",
    OMS, saisie=multiple("+Fréquence", "+Intensité", "+Heures assises", "Groupe sanguin", "Taille des chaussures")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("pnut-e3-fib1", "248-06", "sante-publique", "Alimentation : fibres", "multiple", 2,
    "Fibres alimentaires : effets démontrés ?",
    ["Moindre risque de cancer colorectal", "Moindre risque de diabète de type 2", "Amélioration du transit"],
    ["Alimentation", "Prévention"],
    "Effets",
    "Effets de l’alimentation sur la santé : facteurs protecteurs (fruits et légumes, fibres, céréales complètes, légumineuses, poissons) vs facteurs de risque (charcuterie et viandes rouges en excès : cancer colorectal ; sel : HTA ; sucres et boissons sucrées : obésité, diabète ; alcool) ; fibres : réduction du risque de cancer colorectal, de diabète de type 2, de maladies cardiovasculaires, amélioration du transit.",
    OMS, saisie=multiple("+Moindre risque de cancer colorectal", "+Moindre risque de diabète de type 2", "+Amélioration du transit", "Hausse du LDL-cholestérol", "Hausse de la glycémie")))
C(Carte("pnut-e3-frein1", "248-08", "sante-publique", "Changement de comportement : stades", "order", 2,
    "Modèle de Prochaska : stades du changement dans l’ordre ?",
    ["Ordre"],
    ["Comportement", "Motivation"],
    "Stades",
    "Freins aux changements de comportements : manque de temps, coût, plaisir et habitudes, environnement, croyances, faible estime de soi ; modèle transthéorique de Prochaska et DiClemente : précontemplation, contemplation, préparation, action, maintien (rechute possible) ; entretien motivationnel adapté au stade.",
    SPF, saisie=ordre("Précontemplation", "Contemplation", "Préparation", "Action", "Maintien")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("pnut-k3-fre1", "248-08", "prises-en-charge", "Freins au changement de comportement", "multiple", 2,
    "Freins au changement de comportement nutritionnel ?",
    ["Faible sentiment d’efficacité personnelle", "Contraintes économiques", "Environnement défavorable"],
    ["Habitudes", "Motivation"],
    "Freins",
    "Freins : faible sentiment d’efficacité personnelle, ambivalence, contraintes économiques et sociales, environnement défavorable (offre alimentaire, aménagements urbains), habitudes ; leviers : entretien motivationnel qui explore l’ambivalence (modèle transthéorique de Prochaska), objectifs progressifs, environnement favorable, Nutri-Score.",
    SPF, saisie=multiple("+Faible sentiment d’efficacité personnelle", "+Contraintes économiques", "+Environnement défavorable", "Objectifs progressifs", "Soutien familial")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-248-01", "248-05", "sante-publique", "Activité physique", "unique", 7,
    "Marcher davantage : à partir de combien de pas quotidiens le bénéfice plafonne-t-il chez l’adulte ?",
    ["≈ 7 000 à 10 000"],
    ["Gain dès 4 000", "Mortalité"],
    "Santé publique",
    "Plus tôt après 60 ans.",
    ("OMS · Lignes directrices sur l’activité physique et la sédentarité (2020)", "https://www.who.int"), saisie=unique("+≈ 7 000 à 10 000", "≈ 1 000", "≈ 30 000", "≈ 50 000")))
C(Carte("v70-248-02", "248-06", "sante-publique", "Alimentation", "unique", 7,
    "Charcuterie : quelle quantité hebdomadaire maximale ?",
    ["150 g"],
    ["Viande rouge : 500 g", "Sel, nitrites"],
    "Dose",
    "Privilégier la volaille.",
    ("OMS · Lignes directrices sur l’activité physique et la sédentarité (2020)", "https://www.who.int"), saisie=unique("+150 g", "15 g", "1 kg", "700 g")))
C(Carte("v70-248-03", "248-13", "sante-publique", "Nutrition", "unique", 7,
    "Nutri-Score : combien de classes ?",
    ["5"],
    ["A à E", "Pour 100 g"],
    "Seuil",
    "Algorithme révisé en 2024-2025.",
    ("Santé publique France · Recommandations relatives à l’alimentation, à l’activité physique et à la sédentarité (PNNS 4, 2019)", "https://www.mangerbouger.fr"), saisie=unique("+5", "3", "7", "10")))
C(Carte("v71-248-01", "248-06", "sante-publique", "Sel et santé", "unique", 5,
    "Sel : quel apport quotidien maximal recommande l’OMS chez l’adulte ?",
    ["5 g"],
    ["Hypertension", "Aliments transformés"],
    "Quantité",
    "L’OMS recommande moins de 5 g de sel par jour, soit 2 g de sodium. Les Français en consomment environ 8 g.",
    ("OMS, réduction de l’apport en sodium, 2025", "https://www.who.int/news-room/fact-sheets/detail/sodium-reduction"), saisie=unique("+5 g", "1 g", "8 g", "12 g")))
C(Carte("v71-248-02", "248-06", "sante-publique", "Sucres libres", "unique", 6,
    "Sucres libres : quelle part de l’énergie quotidienne ne pas dépasser (OMS) ?",
    ["10 %"],
    ["Boissons sucrées", "Caries et surpoids"],
    "Proportion",
    "L’OMS conseille moins de 10 % de l’énergie, idéalement moins de 5 %. Un jus de fruits compte comme sucre libre.",
    ("OMS, apport en sucres chez l’adulte et l’enfant, 2015", "https://www.who.int/publications/i/item/9789241549028"), saisie=unique("+10 %", "1 %", "20 %", "35 %")))
C(Carte("v71-248-03", "248-02", "mecanismes", "MET", "unique", 5,
    "À quelle situation correspond un MET ?",
    ["Repos assis"],
    ["Équivalent métabolique", "3,5 mL/kg/min"],
    "Situation",
    "Toutes les activités se comptent en multiples de cette dépense. Une marche rapide vaut environ 4 MET.",
    ("OMS · Lignes directrices sur l’activité physique et la sédentarité (2020)", "https://www.who.int"), saisie=unique("+Repos assis", "Marche rapide", "Montée d’escalier", "Sommeil profond")))
C(Carte("v71-248-04", "248-02", "signes", "Test de la parole", "unique", 4,
    "Activité d’intensité modérée : que peut-on encore faire ?",
    ["Parler"],
    ["Repère subjectif", "Essoufflement léger"],
    "Repère",
    "On parle sans chanter. À intensité élevée, on ne prononce plus que quelques mots.",
    ("OMS · Lignes directrices sur l’activité physique et la sédentarité (2020)", "https://www.who.int"), saisie=unique("+Parler", "Chanter", "Siffler longtemps", "Retenir sa respiration")))
C(Carte("v71-248-05", "248-02", "sante-publique", "Tai-chi", "unique", 4,
    "Tai-chi : quelle qualité physique travaille-t-il surtout ?",
    ["Équilibre"],
    ["Prévention des chutes", "Sujet âgé"],
    "Qualité",
    "Il réduit les chutes du sujet âgé. L’OMS conseille ce type d’exercice trois fois par semaine après 65 ans.",
    ("OMS · Lignes directrices sur l’activité physique et la sédentarité (2020)", "https://www.who.int"), saisie=unique("+Équilibre", "Vitesse", "Puissance maximale", "Détente verticale")))
C(Carte("v71-248-06", "248-02", "methodologie", "Prescription d’activité", "unique", 7,
    "Règle FITT : fréquence, intensité, temps et quoi ?",
    ["Type"],
    ["Ordonnance de sport", "Quatre rubriques"],
    "Rubrique",
    "Une ordonnance précise ces quatre points : par exemple, marche modérée, 30 minutes, cinq jours par semaine.",
    ("OMS · Lignes directrices sur l’activité physique et la sédentarité (2020)", "https://www.who.int"), saisie=unique("+Type", "Tarif", "Terrain", "Traumatisme")))
C(Carte("v71-248-07", "248-02", "signes", "L’unité de base de l’effort", "unique", 3,
    "3,5 mL d’O₂ par kg et par minute : quelle situation pour l’organisme ?",
    ["Repos assis"],
    ["Équivalent métabolique", "1 kcal/kg/h environ"],
    "Situation",
    "Marcher vite coûte quatre à cinq fois plus.",
    ("OMS · Lignes directrices sur l’activité physique et la sédentarité (2020)", "https://www.who.int"), saisie=unique("+Repos assis", "Marche lente", "Sommeil profond", "Station debout active")))
C(Carte("v71-248-08", "248-02", "signes", "Le test de la conversation", "unique", 2,
    "Effort modéré : quel test simple utilise la voix ?",
    ["Parler"],
    ["Essoufflement léger", "3 à 6 MET"],
    "Capacité",
    "À intensité élevée, on ne dit que quelques mots.",
    ("OMS · Lignes directrices sur l’activité physique et la sédentarité (2020)", "https://www.who.int"), saisie=unique("+Parler", "Chanter à pleine voix", "Siffler longtemps", "Rester en apnée")))
C(Carte("v71-248-09", "248-02", "prises-en-charge", "Éviter la prochaine chute", "unique", 3,
    "Quelle capacité entraînent la gymnastique douce chinoise et le yoga chez l’aîné ?",
    ["Équilibre"],
    ["Deux à trois fois par semaine", "Prévention des chutes"],
    "Qualité",
    "Elle s’ajoute à l’endurance et au renforcement.",
    ("OMS · Lignes directrices sur l’activité physique et la sédentarité (2020)", "https://www.who.int"), saisie=unique("+Équilibre", "Force maximale", "Vitesse", "Puissance explosive")))
C(Carte("v71-248-10", "248-02", "prises-en-charge", "Une ordonnance en quatre lettres", "unique", 3,
    "Marche, natation ou vélo : quelle lettre de FITT cela précise-t-il ?",
    ["Type"],
    ["Quatre rubriques", "Prescription d’activité physique"],
    "Rubrique",
    "On y ajoute parfois volume et progression.",
    ("OMS · Lignes directrices sur l’activité physique et la sédentarité (2020)", "https://www.who.int"), saisie=unique("+Type", "Temps", "Tension", "Technique")))
C(Carte("v71-248-11", "248-13", "sante-publique", "De A à E", "unique", 1,
    "Nutri-Score, du vert foncé à l’orange foncé : combien de niveaux ?",
    ["5"],
    ["Une lettre, une couleur", "Apposition volontaire en France"],
    "Nombre",
    "Les lettres vont de A à E.",
    ("Santé publique France · Recommandations relatives à l’alimentation, à l’activité physique et à la sédentarité (PNNS 4, 2019)", "https://www.mangerbouger.fr"), saisie=unique("+5", "3", "7", "10")))
