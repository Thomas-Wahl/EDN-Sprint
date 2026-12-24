"""Item 118 · La personne handicapée : bases de l’évaluation fonctionnelle et thérapeutique."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

COFEMER = ("Collège français des enseignants universitaires de médecine physique et de réadaptation · Référentiel, item 118", "https://www.cofemer.fr")
LOI = ("Loi n° 2005-102 du 11 février 2005 pour l’égalité des droits et des chances des personnes handicapées", "https://www.legifrance.gouv.fr")
OMS = ("OMS · Classification internationale du fonctionnement, du handicap et de la santé (CIF, 2001)", "https://www.who.int")

LOT = Lot(items=[118], theme={118: "neuro"}, icone={118: "motor"}, etiquette={118: "Personne handicapée"})
C = LOT.cartes.append

C(Carte("phan-definitions", "118-01", "methodologie", "Modèles du handicap", "match", 2,
    "Associez chaque niveau de la CIF à un exemple après un AVC.",
    ["Déficience → hémiparésie"],
    ["Activité", "Participation"],
    "CIF",
    "Évolution des définitions : modèle biomédical, puis classification de Wood (1980 : déficience, incapacité, désavantage), puis Classification internationale du fonctionnement (CIF, OMS 2001), modèle biopsychosocial : déficiences (altération d’une fonction ou d’une structure), limitations d’activité, restrictions de participation, en interaction avec les facteurs environnementaux (obstacles ou facilitateurs) et personnels. Enjeu : le handicap n’est pas seulement une caractéristique de la personne mais le résultat de son interaction avec l’environnement.",
    OMS, saisie=appariement(("Déficience", "Hémiparésie droite"), ("Limitation d’activité", "Impossibilité de marcher seul"), ("Restriction de participation", "Impossibilité de reprendre son travail"), ("Facteur environnemental", "Logement sans ascenseur"))))
C(Carte("phan-loi", "118-02", "sante-publique", "Cadre législatif", "truefalse", 2,
    "Vrai ou faux sur la loi du 11 février 2005 ?",
    ["Création des MDPH"],
    ["Compensation", "Accessibilité"],
    "Loi 2005",
    "Loi du 11 février 2005 pour l’égalité des droits et des chances, la participation et la citoyenneté des personnes handicapées : définition légale du handicap (limitation d’activité ou restriction de participation subie dans son environnement en raison d’une altération durable ou définitive d’une ou plusieurs fonctions physiques, sensorielles, mentales, cognitives ou psychiques), droit à compensation (prestation de compensation du handicap), accessibilité, scolarisation en milieu ordinaire, emploi, création des maisons départementales des personnes handicapées (MDPH) et de la CDAPH qui attribue les droits.",
    LOI, saisie=vrai_faux("V Elle a créé les MDPH | Elle a créé les ARS", "V Elle inclut le handicap psychique | Elle exclut le handicap psychique", "F Elle exclut le handicap cognitif | Elle inclut le handicap cognitif", "F Elle supprime l’obligation d’accessibilité | Elle renforce l’obligation d’accessibilité")))
C(Carte("phan-usagers", "118-03", "prises-en-charge", "Partenariat avec les usagers", "multi", 3,
    "Formes de partenariat avec les personnes handicapées et leurs proches ?",
    ["Projet de vie co-construit"],
    ["Représentants", "Expérience partagée"],
    "Partenariat",
    "Partenariat avec les usagers : co-construction du projet de vie et du projet de soins avec la personne (décision partagée), reconnaissance de son expertise d’usage, implication des aidants, lien avec les associations de patients et de personnes handicapées, pair-aidance, représentants des usagers dans les établissements, éducation thérapeutique, participation à la formation des soignants et à la recherche.",
    COFEMER, saisie=multiple("+Projet de vie co-construit", "+Associations de personnes handicapées", "+Pair-aidance", "+Implication des aidants", "Décisions prises sans la personne", "Exclusion des proches")))
C(Carte("phan-domicile", "118-04", "prises-en-charge", "Moyens du retour à domicile", "multi", 2,
    "Moyens facilitant le retour à domicile d’une personne handicapée ?",
    ["Aides humaines"],
    ["Matériel", "MDPH"],
    "Droits",
    "Retour à domicile : aides humaines (aidants, auxiliaires de vie, services d’aide et d’accompagnement à domicile, SSIAD), aides techniques (fauteuil roulant, aides à la marche, lit médicalisé, aides à la communication), aménagement du logement, services de soins (HAD, kinésithérapie, orthophonie, équipes mobiles de réadaptation), aides financières (prestation de compensation du handicap via la MDPH, allocation aux adultes handicapés), services d’accompagnement (SAVS, SAMSAH).",
    COFEMER, saisie=multiple("+Aides humaines", "+Aides techniques", "+Aménagement du logement", "+Prestation de compensation du handicap", "Institutionnalisation", "Hospitalisation prolongée")))
C(Carte("phan-moteur", "118-05", "signes", "Évaluation d’une déficience motrice", "multi", 2,
    "Éléments de l’évaluation clinique d’une déficience motrice ?",
    ["Testing musculaire"],
    ["Spasticité", "Amplitudes"],
    "Examen",
    "Évaluation d’une déficience motrice : force musculaire (testing coté de 0 à 5, échelle MRC), tonus (spasticité cotée par l’échelle d’Ashworth modifiée), amplitudes articulaires (goniométrie, rétractions), sensibilité, coordination, équilibre et posture, commande motrice et motricité fine, douleur ; analyse de la marche et des transferts ; démarche étiologique (lésion centrale ou périphérique) ; retentissement fonctionnel (mesure d’indépendance fonctionnelle, indice de Barthel).",
    COFEMER, saisie=multiple("+Testing musculaire", "+Échelle d’Ashworth", "+Goniométrie", "+Analyse de la marche", "Audiogramme", "Fond d’œil")))
C(Carte("phan-sensoriel", "118-06", "signes", "Évaluation des déficiences sensorielles", "match", 2,
    "Associez chaque déficience sensorielle à son évaluation clinique.",
    ["Vision → acuité visuelle et champ visuel"],
    ["Proprioception", "Audition"],
    "Sens",
    "Évaluation des déficiences sensorielles : vision (acuité visuelle de loin et de près, champ visuel au doigt puis périmétrie, hémianopsie latérale homonyme), audition (acoumétrie, audiométrie), sensibilité somesthésique (tact, douleur, température, sens de position du gros orteil, vibrations au diapason, épreuve de Romberg pour la proprioception), vestibulaire (équilibre). Elles majorent le handicap moteur et cognitif et le risque de chute.",
    COFEMER, saisie=appariement(("Vision", "Acuité et champ visuel"), ("Audition", "Audiométrie"), ("Proprioception", "Sens de position et Romberg"), ("Sensibilité thermique", "Chaud et froid"))))
C(Carte("phan-cognitif", "118-07", "signes", "Évaluation d’une déficience cognitive", "truefalse", 2,
    "Vrai ou faux sur l’évaluation d’une déficience cognitive ?",
    ["Tests de dépistage puis bilan neuropsychologique"],
    ["MMSE", "Neuropsychologue"],
    "Deux temps",
    "Évaluation cognitive : interrogatoire du patient et de l’entourage (plainte, retentissement), tests de dépistage rapides (MMSE, MoCA, test de l’horloge, BREF pour les fonctions exécutives), puis bilan neuropsychologique complet par un neuropsychologue (mémoire, attention, fonctions exécutives, langage, praxies, gnosies, fonctions visuo-spatiales), évaluation du retentissement fonctionnel et comportemental, recherche d’une anosognosie, d’un syndrome dépressif et des déficits sensoriels confondants.",
    COFEMER, saisie=vrai_faux("V Le MoCA est un test de dépistage | Le MoCA est un test diagnostique de certitude", "V L’entourage est interrogé | L’entourage n’est pas interrogé", "F Un MMSE normal élimine un trouble cognitif | Un MMSE normal n’élimine pas un trouble cognitif", "F Les déficits sensoriels n’influencent pas les tests | Les déficits sensoriels faussent les tests")))
C(Carte("phan-fonctions", "118-08", "mecanismes", "Fonctions cognitives", "match", 2,
    "Associez chaque fonction cognitive à sa définition.",
    ["Praxie → réaliser un geste appris"],
    ["Gnosie", "Fonctions exécutives"],
    "Fonctions",
    "Principales fonctions cognitives : mémoire (épisodique, sémantique, de travail, procédurale), attention, fonctions exécutives (planification, flexibilité, inhibition, raisonnement), langage, praxies (capacité à réaliser des gestes appris et finalisés), gnosies (capacité à reconnaître des objets ou des personnes par un sens, alors que la perception est intacte), fonctions visuo-spatiales, cognition sociale.",
    COFEMER, saisie=appariement(("Praxie", "Réaliser un geste appris"), ("Gnosie", "Reconnaître par un sens"), ("Fonctions exécutives", "Planifier et s’adapter"), ("Mémoire de travail", "Maintenir une information à court terme"))))
C(Carte("phan-memoire", "118-09", "signes", "Évaluer la mémoire", "single", 2,
    "Test évaluant la mémoire épisodique verbale avec indiçage ?",
    ["Test des 5 mots de Dubois"],
    ["Rappel indicé", "Hippocampe"],
    "Indiçage",
    "Évaluer la mémoire : plainte et retentissement, épreuves de rappel (rappel des 3 mots du MMSE), test des 5 mots de Dubois (encodage, rappel libre puis indicé), test RL/RI-16 (Grober et Buschke) en bilan neuropsychologique. Un déficit de rappel non amélioré par l’indiçage (syndrome amnésique de type hippocampique) évoque une maladie d’Alzheimer ; un rappel amélioré par l’indice oriente vers un trouble de la récupération (frontal, dépression, attention).",
    COFEMER, saisie=unique("+Test des 5 mots de Dubois", "Test de l’horloge", "BREF", "Test de Romberg")))
C(Carte("phan-langage", "118-10", "signes", "Évaluation du langage", "order", 3,
    "Ordonnez les temps de l’évaluation clinique du langage.",
    ["Langage spontané d’abord"],
    ["Compréhension", "Dénomination"],
    "Temps",
    "Évaluation du langage : langage spontané (fluence, manque du mot, paraphasies, jargon), compréhension orale (ordres simples puis complexes), dénomination d’objets ou d’images, répétition de mots et de phrases, lecture et écriture. Elle permet de caractériser une aphasie (non fluente de Broca, fluente de Wernicke, de conduction, transcorticale) et de distinguer une dysarthrie. Bilan orthophonique pour la rééducation.",
    COFEMER, saisie=ordre("Langage spontané", "Compréhension orale", "Dénomination", "Répétition", "Lecture et écriture")))
C(Carte("phan-negligence", "118-11", "signes", "Négligence unilatérale", "multi", 2,
    "Signes d’une négligence spatiale unilatérale gauche ?",
    ["Ignore l’hémi-espace gauche"],
    ["Tests papier-crayon", "Hémisphère droit"],
    "Lésion controlatérale",
    "La négligence spatiale unilatérale (le plus souvent gauche, par lésion pariétale de l’hémisphère droit) est un défaut de prise en compte de l’hémi-espace controlatéral à la lésion, sans déficit sensoriel ou moteur suffisant pour l’expliquer : le patient ignore les stimulations à gauche, ne mange que la moitié droite de son assiette, se cogne à gauche, regard dévié à droite, souvent associée à une anosognosie de l’hémiplégie. Tests : barrage de cloches, bissection de lignes, copie de dessin. Elle aggrave le pronostic fonctionnel et le risque de chute.",
    COFEMER, saisie=multiple("+Ignore les stimulations à gauche", "+Mange la moitié droite de l’assiette", "+Échec au test de barrage à gauche", "+Anosognosie de l’hémiplégie", "Lésion de l’hémisphère gauche le plus souvent", "Hémianopsie droite isolée")))
C(Carte("phan-iadl", "118-12", "scores", "Activités instrumentales de la vie quotidienne", "single", 1,
    "Échelle des activités instrumentales de la vie quotidienne ?",
    ["IADL de Lawton"],
    ["Téléphone", "Finances"],
    "Activités complexes",
    "Activités instrumentales de la vie quotidienne (échelle IADL de Lawton) : utiliser le téléphone, faire les courses, préparer les repas, entretenir la maison, faire la lessive, utiliser les transports, gérer ses médicaments et son budget. Elles sont touchées précocement dans les troubles cognitifs. Activités de base (ADL de Katz) : se laver, s’habiller, aller aux toilettes, se déplacer (transferts), être continent, s’alimenter.",
    COFEMER, saisie=unique("+IADL de Lawton", "ADL de Katz (activités de base)", "MMSE", "Échelle de Rankin")))
C(Carte("phan-participation", "118-13", "scores", "Évaluation des limitations d’activité", "match", 3,
    "Associez chaque outil à ce qu’il évalue.",
    ["Mesure d’indépendance fonctionnelle → dépendance"],
    ["Rankin", "Barthel"],
    "Outils",
    "Évaluation des limitations d’activité et de participation : mesure d’indépendance fonctionnelle (MIF, 18 items moteurs et cognitifs), indice de Barthel (activités de base), échelle de Rankin modifiée (handicap global après AVC), grille AGGIR (degré d’autonomie de la personne âgée, attribution de l’APA), questionnaires de qualité de vie, guide d’évaluation des besoins de compensation de la MDPH (GEVA). Ces outils guident le projet de réadaptation et l’attribution des aides.",
    COFEMER, saisie=appariement(("Mesure d’indépendance fonctionnelle", "Dépendance motrice et cognitive"), ("Échelle de Rankin modifiée", "Handicap global après AVC"), ("Grille AGGIR", "Autonomie de la personne âgée"), ("GEVA", "Besoins de compensation à la MDPH"))))
C(Carte("phan-logement", "118-14", "prises-en-charge", "Logement et handicap", "truefalse", 3,
    "Vrai ou faux sur l’adaptation du logement d’une personne handicapée ?",
    ["Visite à domicile par un ergothérapeute"],
    ["Ergothérapeute", "PCH"],
    "Ergothérapie",
    "Adaptation du logement : évaluation à domicile par un ergothérapeute (accessibilité, circulation en fauteuil, salle de bains, toilettes, transferts), préconisations (suppression des obstacles, barres d’appui, douche de plain-pied, monte-escalier, domotique), financement possible par la prestation de compensation du handicap (volet aménagement du logement), l’Anah ou les caisses de retraite. Changement de logement parfois nécessaire.",
    COFEMER, saisie=vrai_faux("V Un ergothérapeute évalue le domicile | Un ergothérapeute n’intervient pas au domicile", "V La PCH peut financer l’aménagement | La PCH ne finance pas l’aménagement", "F L’aménagement est à la charge exclusive du patient", "F La baignoire est préférable à la douche de plain-pied | La douche de plain-pied est préférable à la baignoire")))
C(Carte("phan-conduite", "118-15", "prises-en-charge", "Conduite automobile et handicap", "truefalse", 2,
    "Vrai ou faux sur la conduite automobile après une atteinte handicapante ?",
    ["Avis du médecin agréé par la préfecture"],
    ["Aptitude", "Aménagement"],
    "Médecin agréé",
    "Certaines affections (épilepsie, AVC, troubles cognitifs, déficits visuels, moteurs) sont incompatibles temporairement ou définitivement avec la conduite (arrêté fixant la liste des affections médicales). Le médecin traitant informe le patient de l’interdiction ou des restrictions, sans pouvoir le déclarer lui-même ; l’aptitude est évaluée par un médecin agréé par la préfecture, éventuellement avec essai sur route en auto-école spécialisée, et peut être subordonnée à un aménagement du véhicule (boîte automatique, commandes au volant) mentionné sur le permis.",
    COFEMER, saisie=vrai_faux("V L’aptitude est évaluée par un médecin agréé | L’aptitude est évaluée par le médecin traitant", "V Le véhicule peut être aménagé | Le véhicule ne peut pas être aménagé", "F Le médecin traitant signale lui-même le patient à la préfecture | Le patient fait lui-même la démarche auprès de la préfecture", "F Un handicap moteur interdit la conduite | Un handicap moteur est compatible avec la conduite après évaluation")))
C(Carte("phan-hebergement", "118-16", "prises-en-charge", "Structures d’hébergement", "match", 3,
    "Associez chaque structure à la population accueillie.",
    ["MAS → adultes lourdement handicapés dépendants"],
    ["FAM", "IME"],
    "Structures",
    "Structures pour personnes lourdement handicapées (orientation par la CDAPH de la MDPH) : maison d’accueil spécialisée (MAS, adultes très dépendants nécessitant une surveillance médicale et des soins constants, financement assurance maladie), foyer d’accueil médicalisé (FAM, devenu établissement d’accueil médicalisé), foyer de vie ou d’hébergement (adultes plus autonomes), institut médico-éducatif (IME, enfants et adolescents avec déficience intellectuelle), EHPAD (personnes âgées dépendantes).",
    COFEMER, saisie=appariement(("Maison d’accueil spécialisée", "Adultes très dépendants"), ("Institut médico-éducatif", "Enfants avec déficience intellectuelle"), ("Foyer de vie", "Adultes plus autonomes"))))
C(Carte("phan-travail", "118-17", "prises-en-charge", "Retour au travail", "multi", 2,
    "Dispositifs favorisant le retour au travail d’une personne handicapée ?",
    ["Reconnaissance de la qualité de travailleur handicapé"],
    ["Statut délivré par la MDPH", "Santé au travail"],
    "RQTH",
    "Retour au travail : visite de préreprise et de reprise avec le médecin du travail (aménagement de poste, temps partiel thérapeutique), reconnaissance de la qualité de travailleur handicapé (RQTH, par la MDPH), obligation d’emploi de 6 % de travailleurs handicapés dans les entreprises de plus de 20 salariés, aides de l’Agefiph (privé) ou du FIPHFP (public), Cap emploi, reclassement professionnel, établissements et services d’aide par le travail (ESAT) pour un travail protégé, entreprises adaptées.",
    COFEMER, saisie=multiple("+Reconnaissance de la qualité de travailleur handicapé", "+Visite de préreprise avec le médecin du travail", "+Aménagement de poste", "+Établissement et service d’aide par le travail", "Licenciement pour inaptitude", "Arrêt de travail illimité")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "phan-fonctions": "edn-118-08-v56"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 19) ---
C(Carte("phan-i-mem1", "118-09", "signes", "Mémoire : indiçage", "unique", 4,
    "Rappel libre déficitaire, non amélioré par l’indiçage : profil ?",
    ["Amnésie hippocampique"],
    ["RL/RI-16", "Encodage"],
    "Indiçage",
    "Un déficit de rappel non amélioré par l’indiçage traduit un trouble du stockage (syndrome amnésique de type hippocampique), qui évoque une maladie d’Alzheimer ; un rappel amélioré par l’indice oriente vers un trouble de la récupération (frontal, dépression).",
    COFEMER, saisie=unique("+Amnésie hippocampique", "Trouble de la récupération", "Trouble attentionnel isolé", "Oubli bénin lié à l’âge")))
C(Carte("phan-i-mem2", "118-09", "scores", "Évaluer la mémoire", "multiple", 4,
    "Évaluer la mémoire : outils ?",
    ["Rappel des 3 mots du MMSE", "Test des 5 mots de Dubois", "RL/RI-16", "Interrogatoire de l’entourage"],
    ["Épisodique", "Indiçage"],
    "Mémoire",
    "Évaluer la mémoire : plainte et interrogatoire de l’entourage ; rappel des 3 mots du MMSE ; test des 5 mots de Dubois ; RL/RI-16 (Grober et Buschke) en neuropsychologie, avec indiçage pour distinguer stockage et récupération.",
    COFEMER, saisie=multiple("+Rappel des 3 mots du MMSE", "+Test des 5 mots de Dubois", "+RL/RI-16", "+Interrogatoire de l’entourage", "Test de Lasègue", "Échelle d’Ashworth")))
C(Carte("phan-i-mem3", "118-09", "signes", "Rappel amélioré par l’indice", "unique", 4,
    "Rappel libre faible, normalisé par l’indice : trouble ?",
    ["Trouble de la récupération"],
    ["Frontal", "Dépression"],
    "Indice",
    "Un rappel amélioré par l’indice oriente vers un trouble de la récupération (sous-cortico-frontal, dépression, anxiété), et non vers un défaut de stockage hippocampique.",
    COFEMER, saisie=unique("+Trouble de la récupération", "Amnésie hippocampique", "Aphasie de Wernicke de conduction", "Agnosie visuelle")))
C(Carte("phan-i-iad1", "118-12", "scores", "IADL : activités", "multiple", 3,
    "Activités instrumentales de la vie quotidienne ?",
    ["Utiliser le téléphone", "Préparer les repas", "Gérer ses médicaments", "Utiliser les transports"],
    ["Lawton", "Précoce"],
    "IADL",
    "Échelle IADL de Lawton : utiliser le téléphone, faire les courses, préparer les repas, entretenir la maison, faire la lessive, utiliser les transports, gérer ses médicaments et son budget. Atteintes précocement dans les troubles cognitifs, avant les ADL de base (toilette, habillage).",
    COFEMER, saisie=multiple("+Utiliser le téléphone", "+Préparer les repas", "+Gérer ses médicaments", "+Utiliser les transports", "Se laver", "S’habiller")))
C(Carte("phan-i-iad2", "118-12", "scores", "IADL et troubles cognitifs", "unique", 4,
    "Troubles cognitifs débutants : activités atteintes en premier ?",
    ["Activités instrumentales"],
    ["Lawton", "Gestion du budget"],
    "Autonomie",
    "Les activités instrumentales (IADL, échelle de Lawton) sont touchées précocement dans les troubles cognitifs, avant les activités de base (ADL de Katz : toilette, habillage, continence, alimentation).",
    COFEMER, saisie=unique("+Activités instrumentales", "Continence", "Alimentation", "Transferts lit-fauteuil")))
C(Carte("phan-i-iad3", "118-12", "scores", "ADL ou IADL", "match", 3,
    "Échelle et activité : appariez.",
    ["Appariement"],
    ["Katz", "Lawton"],
    "Autonomie",
    "ADL de Katz (activités de base) : toilette, habillage, aller aux toilettes, transferts, continence, alimentation. IADL de Lawton (instrumentales) : téléphone, courses, repas, ménage, transports, médicaments, budget.",
    COFEMER, saisie=appariement(("Toilette", "ADL de base"), ("Utiliser les transports", "IADL"), ("Continence", "Activité de base"), ("Gérer le budget", "Activité instrumentale"))))
C(Carte("phan-i-mot1", "118-05", "scores", "Déficience motrice : échelles", "match", 4,
    "Élément évalué et outil : appariez.",
    ["Appariement"],
    ["MPR", "Bilan"],
    "Évaluation",
    "Force : testing musculaire coté de 0 à 5. Spasticité : échelle d’Ashworth modifiée. Amplitudes articulaires : goniométrie. Indépendance fonctionnelle : MIF (mesure d’indépendance fonctionnelle). Évaluer aussi la commande motrice et la coordination.",
    COFEMER, saisie=appariement(("Force", "Testing de 0 à 5"), ("Spasticité", "Ashworth modifiée"), ("Amplitudes articulaires", "Goniométrie"), ("Indépendance fonctionnelle", "MIF"))))
C(Carte("phan-i-mot2", "118-05", "scores", "Testing musculaire", "unique", 3,
    "Testing musculaire : mouvement contre pesanteur sans résistance ?",
    ["3"],
    ["Cotation", "Zéro à cinq"],
    "Force",
    "Testing de 0 à 5 : 0 aucune contraction, 1 contraction sans mouvement, 2 mouvement sans pesanteur, 3 contre pesanteur, 4 contre résistance modérée, 5 force normale.",
    COFEMER, saisie=unique("+3", "1", "2", "4")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("phan-l-usa1", "118-03", "sante-publique", "Partenariat avec les usagers", "multiple", 3,
    "Partenariat avec les usagers : formes ?",
    ["Représentants des usagers", "Participation à la formation des soignants", "Décision partagée"],
    ["Patient", "Expertise"],
    "Formes",
    "Partenariat avec les usagers : reconnaissance de son expertise d’usage, représentants des usagers dans les établissements (commission des usagers), patients partenaires dans l’éducation thérapeutique, participation à la formation des soignants et à la recherche, décision partagée.",
    LOI, saisie=multiple("+Représentants des usagers", "+Participation à la formation des soignants", "+Décision partagée", "Délégation de prescription", "Accès libre aux dossiers des autres patients")))
C(Carte("phan-l-dom1", "118-04", "prises-en-charge", "Retour à domicile et handicap", "match", 3,
    "Moyen et nature : appariez.",
    ["Appariement"],
    ["Domicile", "MDPH"],
    "Moyens",
    "Retour à domicile : aides humaines (services d’aide et d’accompagnement à domicile, SAMSAH), aides techniques (fauteuil roulant, aménagement du logement), équipes mobiles de réadaptation, aides financières (allocation aux adultes handicapés, prestation de compensation du handicap) via la MDPH.",
    LOI, saisie=appariement(("Fauteuil roulant", "Aide technique"), ("Allocation aux adultes handicapés", "Aide financière"), ("Service d’aide à domicile", "Aide humaine"), ("Équipe mobile de réadaptation", "Expertise au domicile"))))
C(Carte("phan-l-sen1", "118-06", "signes", "Déficiences sensorielles", "truefalse", 3,
    "Évaluation des déficiences sensorielles : vrai ou faux ?",
    ["Évaluer"],
    ["Handicap", "Examen"],
    "Évaluation",
    "Évaluation des déficiences sensorielles : vision (acuité, champ visuel au doigt puis périmétrie : hémianopsie latérale homonyme), audition, sensibilité (tact, vibrations au diapason, sens de position). Elles majorent le handicap moteur et le risque de chute.",
    COFEMER, saisie=vrai_faux("V Majorent le risque de chute | Sans effet sur le risque de chute", "V Champ visuel par périmétrie | Champ visuel par fond d’œil", "V Vibrations au diapason | Vibrations au marteau réflexe")))
C(Carte("phan-l-lan1", "118-10", "signes", "Évaluation du langage", "match", 3,
    "Aphasie et caractéristique : appariez.",
    ["Appariement"],
    ["Neurologie", "Hémisphère"],
    "Évaluation",
    "Évaluation du langage : expression spontanée, dénomination, répétition, compréhension (ordres simples), lecture, écriture. Elle permet de caractériser une aphasie (non fluente de Broca, fluente de Wernicke) et de distinguer une dysarthrie. Bilan orthophonique pour la rééducation.",
    COFEMER, saisie=appariement(("Broca", "Non fluente"), ("Wernicke", "Fluente, compréhension altérée"), ("Dysarthrie", "Langage intact, articulation altérée"))))
C(Carte("phan-l-neg1", "118-11", "signes", "Négligence unilatérale", "truefalse", 3,
    "Négligence spatiale unilatérale : vrai ou faux ?",
    ["Évaluer"],
    ["Hémi-espace", "Pariétal"],
    "Sémiologie",
    "La négligence spatiale unilatérale est un défaut de prise en compte de l’hémi-espace controlatéral à la lésion, sans déficit sensoriel ou moteur suffisant pour l’expliquer ; le plus souvent par lésion pariétale de l’hémisphère droit (négligence gauche, regard dévié à droite). Elle aggrave le pronostic fonctionnel.",
    COFEMER, saisie=vrai_faux("V Lésion pariétale droite | Lésion frontale gauche", "V Aggrave le pronostic fonctionnel | Améliore le pronostic fonctionnel", "V Non expliquée par un déficit moteur | Expliquée par l’hémiplégie")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("phan-a-def1", "118-01", "sante-publique", "Modèles du handicap", "order", 3,
    "Définitions du handicap : chronologie ?",
    ["Modèle biomédical", "Classification de Wood", "Classification internationale du fonctionnement"],
    ["OMS", "Environnement"],
    "Histoire",
    "Évolution : modèle biomédical (handicap = maladie), puis classification de Wood (1980 : déficience, incapacité, désavantage), puis Classification internationale du fonctionnement (CIF, OMS 2001), modèle biopsychosocial : le handicap n’est pas seulement une caractéristique de la personne mais le résultat de son interaction avec l’environnement.",
    OMS, saisie=ordre("Modèle biomédical", "Classification de Wood", "Classification internationale du fonctionnement")))
C(Carte("phan-a-def2", "118-01", "sante-publique", "Modèle biopsychosocial", "unique", 2,
    "Modèle biopsychosocial du handicap : idée centrale ?",
    ["Interaction personne-environnement"],
    ["CIF", "Participation"],
    "Modèle",
    "Dans la CIF (OMS 2001), le handicap résulte de l’interaction entre la personne (problème de santé) et son environnement (facteurs contextuels), et pas seulement d’une caractéristique individuelle.",
    OMS, saisie=unique("+Interaction personne-environnement", "Déficience organique de la personne", "Désavantage économique", "Diagnostic médical")))
C(Carte("phan-a-def3", "118-01", "sante-publique", "Classification de Wood", "multiple", 3,
    "Classification de Wood (1980) : niveaux ?",
    ["Déficience", "Incapacité", "Désavantage"],
    ["OMS", "Séquence"],
    "Histoire",
    "La classification de Wood (CIH, 1980) décrit une séquence : déficience (lésion), incapacité (limitation fonctionnelle), désavantage (social). Elle a été remplacée par la CIF en 2001.",
    OMS, saisie=multiple("+Déficience", "+Incapacité", "+Désavantage", "Participation", "Facteurs environnementaux")))
C(Carte("phan-a-cog1", "118-08", "signes", "Fonctions cognitives", "match", 3,
    "Fonction cognitive et définition : appariez.",
    ["Appariement"],
    ["Cognition", "Neuropsychologie"],
    "Définitions",
    "Gnosies : capacité à reconnaître des objets alors que la perception est intacte. Mémoire épisodique : événements vécus. Mémoire sémantique : connaissances générales. Fonctions visuo-spatiales : orientation dans l’espace. Cognition sociale : compréhension d’autrui.",
    COFEMER, saisie=appariement(("Gnosies", "Reconnaître les objets"), ("Mémoire épisodique", "Événements vécus"), ("Mémoire sémantique", "Connaissances générales"), ("Cognition sociale", "Comprendre autrui"))))
C(Carte("phan-a-cog2", "118-08", "signes", "Agnosie", "unique", 3,
    "Agnosie visuelle : définition ?",
    ["Non-reconnaissance malgré une vision intacte"],
    ["Gnosies", "Perception"],
    "Définition",
    "L’agnosie est un trouble de la reconnaissance des objets alors que la perception élémentaire est intacte.",
    COFEMER, saisie=unique("+Non-reconnaissance malgré une vision intacte", "Cécité corticale", "Trouble du langage oral", "Perte de la mémoire des faits")))
C(Carte("phan-a-cog3", "118-08", "signes", "Mémoire épisodique", "unique", 2,
    "Souvenir de son dernier anniversaire : type de mémoire ?",
    ["Épisodique"],
    ["Vécu", "Contexte"],
    "Mémoire",
    "La mémoire épisodique porte sur les événements vécus situés dans le temps et l’espace ; la mémoire sémantique sur les connaissances générales.",
    COFEMER, saisie=unique("+Épisodique", "Sémantique", "Procédurale", "De travail")))
C(Carte("phan-a-eva1", "118-07", "signes", "Évaluation cognitive", "multiple", 3,
    "Évaluation d’une déficience cognitive : éléments ?",
    ["Recherche d’une anosognosie", "Recherche d’un syndrome dépressif", "Retentissement fonctionnel"],
    ["Tests", "Bilan"],
    "Évaluation",
    "Examen clinique, tests ciblés (MMSE, MoCA, BREF pour les fonctions exécutives) explorant mémoire, attention, langage, fonctions visuo-spatiales ; recherche d’une anosognosie et d’un syndrome dépressif ; évaluation du retentissement fonctionnel.",
    COFEMER, saisie=multiple("+Recherche d’une anosognosie", "+Recherche d’un syndrome dépressif", "+Retentissement fonctionnel", "Dosage du PSA", "Électromyogramme")))
C(Carte("phan-a-lim1", "118-13", "scores", "Évaluation des activités", "match", 3,
    "Outil et domaine : appariez.",
    ["Appariement"],
    ["Autonomie", "Réadaptation"],
    "Outils",
    "Indice de Barthel : activités de base de la vie quotidienne. MIF (mesure d’indépendance fonctionnelle) : 18 items dont 13 moteurs. IADL de Lawton : activités instrumentales. Questionnaires de qualité de vie : participation. Ces outils guident le projet de réadaptation.",
    COFEMER, saisie=appariement(("Indice de Barthel", "Activités de base"), ("IADL de Lawton", "Activités instrumentales"), ("Questionnaire de qualité de vie", "Participation"))))
C(Carte("phan-a-lim2", "118-13", "scores", "MIF", "unique", 3,
    "Mesure d’indépendance fonctionnelle : nombre d’items ?",
    ["18"],
    ["Autonomie", "Score"],
    "Outils",
    "La MIF comporte 18 items (13 moteurs, 5 cognitifs), chacun coté de 1 à 7.",
    COFEMER, saisie=unique("+18", "5", "10", "30")))
C(Carte("phan-a-lim3", "118-13", "scores", "Barthel", "unique", 2,
    "Indice de Barthel : domaine évalué ?",
    ["Activités de base de la vie quotidienne"],
    ["Autonomie", "Score"],
    "Outils",
    "L’indice de Barthel évalue les activités de base de la vie quotidienne (alimentation, toilette, continence, transferts, marche).",
    COFEMER, saisie=unique("+Activités de base de la vie quotidienne", "Fonctions cognitives", "Qualité de vie", "Activités professionnelles et de loisirs")))
C(Carte("phan-a-log1", "118-14", "prises-en-charge", "Adaptation du logement", "multiple", 2,
    "Adaptation du logement d’une personne en fauteuil : mesures ?",
    ["Suppression des obstacles", "Salle de bains adaptée", "Largeur de passage pour le fauteuil"],
    ["Ergothérapeute", "Domicile"],
    "Logement",
    "Adaptation du logement après visite à domicile par l’ergothérapeute : suppression des obstacles (marches, tapis), circulation en fauteuil (portes élargies), salle de bains adaptée (douche de plain-pied, barres d’appui). Changement de logement parfois nécessaire.",
    COFEMER, saisie=multiple("+Suppression des obstacles", "+Salle de bains adaptée", "+Largeur de passage pour le fauteuil", "Baignoire à rebord haut", "Ajout de tapis")))
C(Carte("phan-a-log2", "118-14", "sante-publique", "Financement du logement adapté", "unique", 3,
    "Aménagement du logement d’une personne handicapée : aide financière ?",
    ["Prestation de compensation du handicap"],
    ["MDPH", "Aménagement"],
    "Financement",
    "La prestation de compensation du handicap (PCH), attribuée par la MDPH, peut financer l’aménagement du logement ; l’ANAH peut compléter.",
    LOI, saisie=unique("+Prestation de compensation du handicap", "Indemnités journalières", "Allocation de rentrée scolaire majorée", "Prime d’activité")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("phan-c-heb1", "118-16", "prises-en-charge", "Hébergement des personnes handicapées", "match", 3,
    "Adulte handicapé ou âgé, structure et public : appariez.",
    ["Appariement"],
    ["Hébergement", "MDPH"],
    "Structures",
    "MAS : adultes très dépendants nécessitant des soins constants, financement assurance maladie. FAM, devenu établissement d’accueil médicalisé : financement mixte. EHPAD : personnes âgées dépendantes. Orientation par la CDAPH de la MDPH.",
    COFEMER, saisie=appariement(("MAS", "Soins médicaux lourds"), ("EHPAD", "Personnes âgées dépendantes"), ("CDAPH", "Décision d’orientation"))))
C(Carte("phan-c-heb2", "118-16", "prises-en-charge", "Orientation en établissement", "unique", 3,
    "Adulte handicapé : qui décide de l’orientation en MAS ?",
    ["CDAPH"],
    ["MDPH", "Hébergement"],
    "Orientation",
    "L’orientation est décidée par la CDAPH de la MDPH ; la MAS est financée par l’assurance maladie.",
    LOI, saisie=unique("+CDAPH", "Médecin traitant", "ARS", "Préfet")))
C(Carte("phan-c-tra1", "118-17", "sante-publique", "Emploi des travailleurs handicapés", "truefalse", 3,
    "Travail et handicap : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Entreprise", "Maintien"],
    "Emploi",
    "Obligation d’emploi de 6 % de travailleurs handicapés dans les entreprises de plus de 20 salariés ; aides de l’Agefiph ; temps partiel thérapeutique, reclassement professionnel ; entreprises adaptées et ESAT.",
    LOI, saisie=vrai_faux("V Obligation de 6 % | Obligation de 25 %", "V Entreprises de plus de 20 salariés | Entreprises de plus de 500 salariés", "V Agefiph : aides financières | Agefiph : contrôle des arrêts")))
C(Carte("phan-c-tra2", "118-17", "prises-en-charge", "Reprendre le travail", "multiple", 3,
    "Retour au travail d’une personne handicapée : outils ?",
    ["Temps partiel thérapeutique", "Reclassement professionnel", "Aides de l’Agefiph"],
    ["Maintien", "Emploi"],
    "Outils",
    "Temps partiel thérapeutique, aménagement du poste, reclassement professionnel, aides de l’Agefiph, entreprises adaptées, visite de préreprise avec le médecin du travail.",
    LOI, saisie=multiple("+Temps partiel thérapeutique", "+Reclassement professionnel", "+Aides de l’Agefiph", "Licenciement d’office", "Arrêt définitif imposé")))
C(Carte("phan-c-aut1", "118-15", "prises-en-charge", "Conduite et handicap", "truefalse", 3,
    "Permis de conduire et affection médicale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Aptitude", "Permis"],
    "Conduite",
    "Certaines affections (troubles cognitifs, déficits visuels, épilepsie) figurent dans l’arrêté fixant la liste des affections médicales ; l’aptitude est évaluée par un médecin agréé, éventuellement avec essai sur route en auto-école spécialisée ; le médecin traitant informe le patient sans pouvoir le déclarer lui-même.",
    LOI, saisie=vrai_faux("V Médecin agréé évalue l’aptitude | Médecin traitant délivre l’aptitude", "V Médecin traitant informe sans déclarer | Médecin traitant déclare à la préfecture", "V Essai sur route possible | Essai sur route interdit")))
C(Carte("phan-c-loi1", "118-02", "sante-publique", "Loi de 2005", "multiple", 2,
    "Loi du 11 février 2005 : apports ?",
    ["Définition légale du handicap", "Création des MDPH", "Prestation de compensation"],
    ["Égalité", "Citoyenneté"],
    "Loi",
    "Loi du 11 février 2005 pour l’égalité des droits et des chances, la participation et la citoyenneté des personnes handicapées : définition légale du handicap (restriction de participation subie dans son environnement en raison d’une altération durable d’une ou plusieurs fonctions), création des MDPH, prestation de compensation du handicap, accessibilité.",
    LOI, saisie=multiple("+Définition légale du handicap", "+Création des MDPH", "+Prestation de compensation", "Création de la Sécurité sociale", "Création des ARS")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("phan-e3-mem1", "118-09", "signes", "Profils mnésiques", "match", 2,
    "Profil au test des 5 mots et trouble : appariez.",
    ["Appariement"],
    ["Neuropsychologie", "Cognition"],
    "Profils",
    "Évaluation de la mémoire : test des 5 mots de Dubois (rappel libre puis indicé), rappel des 3 mots du MMSE, RL/RI-16 ; amnésie hippocampique (Alzheimer) : rappel libre déficitaire non amélioré par l’indiçage, intrusions ; trouble de la récupération (sous-cortico-frontal, dépression) : rappel libre faible normalisé par l’indiçage.",
    COFEMER, saisie=appariement(("Rappel non amélioré par l’indice", "Amnésie hippocampique"), ("Rappel normalisé par l’indice", "Trouble de la récupération"), ("Rappels libres et indicés normaux", "Mémoire épisodique préservée"))))

# --- couverture 2026-12 (vague 43) ---
C(Carte("phan-k3-usa1", "118-03", "sante-publique", "Partenariat avec les usagers", "truefalse", 2,
    "Partenariat avec les usagers et patients : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Patient", "Expertise"],
    "Partenariat",
    "Partenariat : co-construction du projet de soins avec la personne, reconnaissance de son expertise d’usage (savoir expérientiel), patients partenaires dans l’éducation thérapeutique, la formation des soignants et la recherche ; représentants des usagers dans les établissements (commission des usagers).",
    COFEMER, saisie=vrai_faux("V Expertise d’usage reconnue | Expertise d’usage niée", "V Représentants des usagers dans les établissements | Représentants des usagers interdits", "F Patients exclus de la recherche | Patients partenaires de la recherche")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-118-01", "118-01", "sante-publique", "Handicap", "unique", 7,
    "Classification du handicap de 2001 par l’OMS : quel sigle ?",
    ["CIF"],
    ["Fonctions, activités, participation", "Facteurs environnementaux"],
    "Évaluation",
    "Remplace la CIH de 1980.",
    ("OMS · Classification internationale du fonctionnement, du handicap et de la santé (CIF, 2001)", "https://www.who.int"), saisie=unique("+CIF", "CIM", "DSM", "GIR")))
C(Carte("v70-118-02", "118-05", "signes", "Handicap", "unique", 7,
    "Spasticité : quelle échelle la cote ?",
    ["Ashworth modifiée"],
    ["0 à 4", "Dépend de la vitesse d’étirement"],
    "Évaluation",
    "Toxine botulique si focale.",
    ("Collège français des enseignants universitaires de médecine physique et de réadaptation · Référentiel, item 118", "https://www.cofemer.fr"), saisie=unique("+Ashworth modifiée", "Tardieu simplifiée", "Barthel", "NIHSS")))
C(Carte("v70-118-03", "118-08", "signes", "Fonctions cognitives", "unique", 7,
    "Agnosie des visages familiers : quel nom ?",
    ["Prosopagnosie"],
    ["Lésion temporo-occipitale droite", "Reconnaît la voix"],
    "Sémiologie",
    "Capgras : délire, pas agnosie.",
    ("Collège français des enseignants universitaires de médecine physique et de réadaptation · Référentiel, item 118", "https://www.cofemer.fr"), saisie=unique("+Prosopagnosie", "Anosognosie", "Achromatopsie", "Asomatognosie")))
C(Carte("v70-118-04", "118-10", "signes", "Langage", "unique", 7,
    "Aphasie, répétition seule très perturbée : quel type ?",
    ["Conduction"],
    ["Faisceau arqué", "Compréhension conservée"],
    "Sémiologie",
    "Transcorticale : répétition intacte.",
    ("Collège français des enseignants universitaires de médecine physique et de réadaptation · Référentiel, item 118", "https://www.cofemer.fr"), saisie=unique("+Conduction", "Anomique pure", "Wernicke", "Globale")))
C(Carte("v70-118-05", "118-11", "signes", "Négligence", "unique", 7,
    "Négligence spatiale : quel test au lit du malade ?",
    ["Bissection de lignes"],
    ["Barrage de cloches", "Déviation vers la droite"],
    "Exploration",
    "Dessin d’une horloge.",
    ("Collège français des enseignants universitaires de médecine physique et de réadaptation · Référentiel, item 118", "https://www.cofemer.fr"), saisie=unique("+Bissection de lignes", "Test des 5 mots", "Rinne", "Fluence verbale")))
C(Carte("v70-118-06", "118-15", "sante-publique", "Handicap", "unique", 7,
    "Permis après un AVC : qui statue sur l’aptitude à conduire ?",
    ["Médecin agréé par la préfecture"],
    ["Le soignant informe, sans signaler", "Test sur route"],
    "Acteur",
    "Patient : démarche volontaire.",
    ("Collège français des enseignants universitaires de médecine physique et de réadaptation · Référentiel, item 118", "https://www.cofemer.fr"), saisie=unique("+Médecin agréé par la préfecture", "Médecin traitant", "Neurologue du service", "Assureur")))
C(Carte("v71-118-01", "118-01", "sante-publique", "Auteur de la CIF", "unique", 5,
    "Classification internationale du fonctionnement (CIF) : quelle organisation l’a publiée ?",
    ["OMS"],
    ["Adoptée en 2001", "Activité et participation"],
    "Organisation",
    "La CIF décrit fonctions, activités, participation et facteurs environnementaux. Elle a remplacé le modèle de Wood.",
    ("OMS · Classification internationale du fonctionnement, du handicap et de la santé (CIF, 2001)", "https://www.who.int"), saisie=unique("+OMS", "Unesco", "Commission européenne", "Haute Autorité de santé")))
C(Carte("v71-118-02", "118-14", "sante-publique", "Des travaux pour rester chez soi", "unique", 1,
    "Douche à l’italienne et rampe pour un tétraplégique de 40 ans : quelle aide solliciter ?",
    ["Prestation de compensation du handicap"],
    ["MDPH", "Aides humaines et techniques comprises"],
    "Aide",
    "La demande se fait à la MDPH.",
    ("Collège français des enseignants universitaires de médecine physique et de réadaptation · Référentiel, item 118", "https://www.cofemer.fr"), saisie=unique("+Prestation de compensation du handicap", "Indemnités journalières", "Allocation de rentrée", "Prime d’activité")))
C(Carte("v71-118-03", "118-10", "signes", "Il comprend, il parle, il ne répète pas", "unique", 2,
    "Parole fluide, compréhension correcte, « répétez : éléphant » impossible : quel type d’aphasie ?",
    ["Conduction"],
    ["Faisceau arqué", "Approches successives du mot"],
    "Type",
    "Le faisceau arqué est lésé.",
    ("Collège français des enseignants universitaires de médecine physique et de réadaptation · Référentiel, item 118", "https://www.cofemer.fr"), saisie=unique("+Conduction", "Broca", "Wernicke", "Transcorticale motrice")))
C(Carte("v71-118-04", "118-11", "signes", "Un trait mal placé", "unique", 1,
    "AVC pariétal droit : quelle épreuve papier-crayon montre un milieu décalé vers la droite ?",
    ["Bissection de lignes"],
    ["Complétée par le barrage de cloches", "Prédit le risque de chute"],
    "Test",
    "On la complète par le barrage de cloches.",
    ("Collège français des enseignants universitaires de médecine physique et de réadaptation · Référentiel, item 118", "https://www.cofemer.fr"), saisie=unique("+Bissection de lignes", "Copie de la figure de Rey", "Test des trois papiers", "Fluence verbale")))
C(Carte("v71-118-05", "118-05", "scores", "La gravité, rien de plus", "unique", 1,
    "Le bras se lève mais retombe dès qu’on appuie : quelle cotation musculaire ?",
    ["3"],
    ["Échelle MRC", "Résistance non tenue"],
    "Cotation",
    "Le membre vainc la pesanteur seule.",
    ("Collège français des enseignants universitaires de médecine physique et de réadaptation · Référentiel, item 118", "https://www.cofemer.fr"), saisie=unique("+3", "1", "2", "5")))
C(Carte("v71-118-06", "118-05", "scores", "Un frémissement sous le doigt", "unique", 2,
    "Tendon qui se tend, jambe immobile : quelle cote MRC ?",
    ["1"],
    ["Échelle MRC", "Tendon qui se tend"],
    "Cotation",
    "Le tendon se tend sans mouvement.",
    ("Collège français des enseignants universitaires de médecine physique et de réadaptation · Référentiel, item 118", "https://www.cofemer.fr"), saisie=unique("+1", "0", "2", "4")))
C(Carte("v71-118-07", "118-09", "signes", "Le mot est là, la clé manque", "unique", 3,
    "Maladie de Parkinson ou dépression : quel profil de mémoire aux 16 mots ?",
    ["Trouble de la récupération"],
    ["Indices efficaces", "Atteinte sous-cortico-frontale"],
    "Profil",
    "L’information est stockée, l’indice la fait ressortir.",
    ("Collège français des enseignants universitaires de médecine physique et de réadaptation · Référentiel, item 118", "https://www.cofemer.fr"), saisie=unique("+Trouble de la récupération", "Trouble de l’encodage visuel", "Trouble du stockage", "Oubli sémantique isolé")))
