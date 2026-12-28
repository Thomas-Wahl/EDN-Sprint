"""Item 133 · Autonomie et dépendance chez le sujet âgé."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNEG = ("Collège national des enseignants de gériatrie · Référentiel, item 133 Autonomie et dépendance", "https://www.sfgg.org")
APA = ("Service-public.fr · Allocation personnalisée d’autonomie (APA), art. L. 232-1 et suivants du Code de l’action sociale et des familles", "https://www.service-public.fr/particuliers/vosdroits/F10009")

LOT = Lot(items=[133], theme={133: "geriatrie"}, icone={133: "cane"}, etiquette={133: "Dépendance du sujet âgé"})
C = LOT.cartes.append

C(Carte("depa-definitions", "133-01", "maladies", "Autonomie et dépendance", "truefalse", 1,
    "Autonomie et dépendance : vrai ou faux ?",
    ["On peut être dépendant mais autonome"],
    ["Choix", "Aide"],
    "Définitions",
    "Autonomie : capacité à se gouverner soi-même, à faire ses propres choix et à prendre ses décisions (notion décisionnelle). Indépendance : capacité à réaliser seul les activités de la vie quotidienne. Dépendance : besoin d’aide d’un tiers pour accomplir les actes essentiels de la vie quotidienne. Une personne tétraplégique est dépendante mais autonome ; une personne avec un trouble neurocognitif majeur peut être physiquement indépendante mais avoir perdu son autonomie décisionnelle.",
    CNEG, saisie=vrai_faux("V L’autonomie est la capacité de décider pour soi | L’autonomie est la capacité d’agir sans aide", "V La dépendance est le besoin d’aide d’un tiers | La dépendance est l’incapacité de décider pour soi", "V Un patient dépendant peut rester autonome", "F Autonomie et indépendance sont synonymes | Autonomie et indépendance sont distinctes", "F La dépendance supprime l’autonomie")))
C(Carte("depa-apa", "133-02", "sante-publique", "Allocation personnalisée d’autonomie", "multi", 2,
    "Conditions pour bénéficier de l’APA ?",
    ["60 ans ou plus, GIR 1 à 4"],
    ["AGGIR", "Collectivité"],
    "APA",
    "APA (2002) : personne âgée de 60 ans ou plus, résidant de façon stable en France, en perte d’autonomie classée en GIR 1 à 4 de la grille AGGIR, à domicile ou en établissement. Elle n’est pas soumise à condition de ressources pour l’ouverture du droit (le reste à charge en dépend), n’est pas récupérable sur la succession. Demande auprès du conseil départemental ; évaluation par l’équipe médico-sociale, qui établit un plan d’aide. Les GIR 5 et 6 relèvent des caisses de retraite.",
    APA, saisie=multiple("+Âge de 60 ans ou plus", "+Classement en GIR 1 à 4", "Réservée au domicile", "+Demande au conseil départemental", "Réservée aux revenus faibles", "Récupérable sur la succession")))
C(Carte("depa-causes", "133-03", "etiologies", "Causes de perte d’indépendance", "multi", 1,
    "Principales causes de perte d’indépendance fonctionnelle du sujet âgé ?",
    ["Troubles neurocognitifs, AVC, chutes, hospitalisation"],
    ["Cognition", "Iatrogénie"],
    "Causes",
    "Principales causes : troubles neurocognitifs majeurs (maladie d’Alzheimer, première cause d’entrée en institution), AVC, chutes et fractures (col du fémur), pathologies ostéoarticulaires (arthrose), insuffisances d’organe (cardiaque, respiratoire), maladie de Parkinson, dénutrition et sarcopénie, dépression, troubles sensoriels (vision, audition), hospitalisation et iatrogénie, isolement social.",
    CNEG, saisie=multiple("+Maladie d’Alzheimer", "+AVC", "+Fracture du col du fémur", "Myopie corrigée", "Hypertension bien contrôlée", "Presbytie corrigée")))
C(Carte("depa-echelles", "133-04", "scores", "Échelles d’évaluation de la dépendance", "match", 1,
    "Associez chaque échelle à ce qu’elle évalue.",
    ["IADL de Lawton → activités instrumentales"],
    ["Katz", "AGGIR"],
    "Échelles",
    "ADL de Katz : 6 activités de base (toilette, habillage, aller aux toilettes, transferts, continence, alimentation). IADL de Lawton : activités instrumentales (téléphone, courses, repas, ménage, transports, médicaments, finances), atteintes précocement, sensibles aux troubles cognitifs. Grille AGGIR : 6 groupes iso-ressources (GIR 1 le plus dépendant, GIR 6 autonome), outil d’attribution de l’APA. Index de Barthel et MIF (mesure de l’indépendance fonctionnelle) : rééducation.",
    CNEG, saisie=appariement(("ADL de Katz", "Activités de base de la vie quotidienne"), ("IADL de Lawton", "Activités instrumentales"), ("Grille AGGIR", "Groupes iso-ressources pour l’APA"), ("Mesure de l’indépendance fonctionnelle", "Suivi en rééducation"))))
C(Carte("depa-iatrogene", "133-05", "complications", "Dépendance iatrogène", "multi", 2,
    "Facteurs de dépendance iatrogène à l’hôpital ?",
    ["Alitement, contention, sonde urinaire, psychotropes"],
    ["Immobilisation", "Hospitalisation"],
    "Iatrogénie",
    "Un tiers des sujets âgés hospitalisés perdent de l’indépendance pendant le séjour, souvent par des facteurs évitables : alitement et immobilisation prolongés, contention physique, sonde urinaire et protections non justifiées, perfusions entravant la mobilité, psychotropes sédatifs, dénutrition (jeûne, régimes restrictifs), confusion non prévenue, environnement inadapté. Prévention : lever et mobilisation précoces, éviter contentions et sondes, réévaluer les traitements, nutrition, maintien des repères.",
    CNEG, saisie=multiple("+Alitement prolongé", "+Contention physique", "Sonde urinaire justifiée", "+Prescription de psychotropes sédatifs", "Lever précoce", "Mobilisation quotidienne par le kinésithérapeute")))
C(Carte("depa-consequences", "133-06", "complications", "Conséquences sur le patient et les aidants", "sort", 2,
    "Conséquence pour le patient ou pour l’aidant ?",
    ["Épuisement : aidant"],
    ["Zarit", "Institution"],
    "Conséquences",
    "Patient : altération de la qualité de vie, isolement, dépression, risque de maltraitance, institutionnalisation, surmortalité. Aidant : épuisement (fardeau évalué par l’échelle de Zarit), anxiété et dépression, troubles du sommeil, dégradation de sa propre santé, isolement social, difficultés professionnelles et financières. Repérer l’épuisement et proposer des solutions de répit (accueil de jour, hébergement temporaire, plateformes de répit, congé de proche aidant).",
    CNEG, saisie=tri("Patient", "Aidant", a=["Institutionnalisation", "Risque de maltraitance subie"], b=["Épuisement mesuré par l’échelle de Zarit", "Dépression de l’aidant", "Difficultés professionnelles"])))
C(Carte("depa-aides", "133-07", "prises-en-charge", "Aides humaines et techniques", "sort", 1,
    "Aide humaine ou aide technique ?",
    ["Téléassistance : technique"],
    ["Personnel", "Matériel"],
    "Aides",
    "Aides humaines : aide à domicile ou auxiliaire de vie (toilette simple, repas, ménage), SSIAD (service de soins infirmiers à domicile), infirmier libéral, kinésithérapeute, portage de repas, accueil de jour. Aides techniques : téléassistance, aménagement du logement (barres d’appui, douche de plain-pied, rehausseur de toilettes), déambulateur, fauteuil roulant, lit médicalisé, lève-personne, piluliers.",
    CNEG, saisie=tri("Aide humaine", "Aide technique", a=["Auxiliaire de vie", "SSIAD", "Portage de repas"], b=["Téléassistance", "Barres d’appui", "Lit médicalisé", "Déambulateur"])))
C(Carte("depa-social", "133-08", "prises-en-charge", "Prise en charge sociale", "multi", 2,
    "Éléments de la prise en charge sociale d’un sujet âgé dépendant ?",
    ["APA, aide sociale, protection juridique, coordination"],
    ["Protection", "Parcours"],
    "Social",
    "Aides financières : APA (GIR 1-4), aides des caisses de retraite (GIR 5-6), aide sociale à l’hébergement, allocation logement, crédit d’impôt pour l’emploi à domicile. Mesures de protection juridique si altération des facultés : sauvegarde de justice, curatelle, tutelle, habilitation familiale ; mandat de protection future anticipé. Coordination : dispositifs d’appui à la coordination (DAC, ex-CLIC et MAIA), assistant social, plan d’aide. Soutien des aidants (congé de proche aidant, répit).",
    CNEG, saisie=multiple("+Allocation personnalisée d’autonomie", "+Mesure de protection juridique si besoin", "Allocation de rentrée scolaire", "+Soutien des aidants", "Allocation aux adultes handicapés après 60 ans", "Placement en EHPAD")))
C(Carte("depa-hebergement", "133-09", "prises-en-charge", "Hébergements collectifs", "match", 3,
    "Associez chaque structure à son public.",
    ["USLD → dépendance avec besoins médicaux lourds"],
    ["Médicalisation", "Autonomie"],
    "Hébergement",
    "Résidences autonomie (ex-foyers-logements) : personnes âgées encore assez autonomes. EHPAD (établissement d’hébergement pour personnes âgées dépendantes) : personnes dépendantes, avec médecin coordonnateur et soins infirmiers ; unités protégées et PASA pour les troubles neurocognitifs. USLD (unités de soins de longue durée, rattachées à un hôpital) : dépendance avec pathologies instables nécessitant une surveillance médicale constante. Hébergement temporaire et accueil familial : répit, transitions.",
    CNEG, saisie=appariement(("USLD", "Surveillance médicale constante"), ("EHPAD", "Dépendance avec médecin coordonnateur"), ("Résidence autonomie", "Personnes encore assez autonomes"), ("Hébergement temporaire", "Répit des aidants"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "depa-definitions": "edn-133-01-v58",
    "depa-causes": "edn-133-03-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("depa-w-aides", "133-07", "prises-en-charge", "Aides au domicile", "single", 6,
    "Sujet âgé dépendant, aide pour la toilette au domicile : intervenant ?",
    ["Infirmier ou SSIAD"],
    ["Soins d’hygiène", "Prescription médicale", "Domicile"],
    "Soins remboursés",
    "Aides humaines : SSIAD ou infirmier libéral (toilette, soins), aide à domicile (ménage, repas), portage des repas, accueil de jour. Aides techniques : déambulateur, lit médicalisé, téléalarme.",
    CNEG, saisie=unique("+Infirmier ou SSIAD", "Kinésithérapeute", "Assistante sociale", "Ergothérapeute pour l’adaptation du logement")))
C(Carte("depa-w-soc", "133-08", "sante-publique", "Prise en charge sociale", "single", 6,
    "Aide financière principale du sujet âgé dépendant à domicile ?",
    ["APA"],
    ["Conseil départemental", "GIR 1 à 4", "Plus de 60 ans"],
    "Allocation départementale",
    "Allocation personnalisée d’autonomie : ≥ 60 ans, GIR 1 à 4, domicile ou établissement, versée par le conseil départemental, sans condition de ressources (participation modulée).",
    APA, saisie=unique("+APA", "AAH", "RSA", "Pension d’invalidité de l’Assurance maladie")))
C(Carte("depa-w-echel", "133-04", "signes", "Échelles de dépendance", "single", 6,
    "Échelle de dépendance qui détermine l’éligibilité à l’APA ?",
    ["Grille AGGIR"],
    ["GIR", "Six groupes", "Évaluation à domicile"],
    "Groupes iso-ressources",
    "AGGIR classe en 6 GIR (1 = dépendance totale, 6 = autonome) ; APA pour GIR 1 à 4. Autres échelles : ADL de Katz (activités de base), IADL de Lawton (activités instrumentales).",
    CNEG, saisie=unique("+Grille AGGIR", "Score MMSE", "Échelle de Glasgow", "Échelle visuelle analogique de la douleur")))
C(Carte("depa-w-def", "133-01", "maladies", "Autonomie et dépendance", "single", 6,
    "Capacité à se gouverner soi-même, à faire ses propres choix : définition de ?",
    ["Autonomie"],
    ["Décision", "Libre arbitre", "Distinct du physique"],
    "Liberté de choix",
    "Autonomie : capacité à se gouverner soi-même (décider). Indépendance : capacité à réaliser seul les activités de la vie quotidienne. Dépendance : besoin d’aide pour ces activités.",
    CNEG, saisie=unique("+Autonomie", "Dépendance", "Fragilité", "Handicap moteur reconnu par la MDPH")))
C(Carte("depa-w-cause", "133-03", "etiologies", "Causes de perte d’indépendance", "single", 6,
    "Sujet âgé hospitalisé : cause iatrogène fréquente de perte d’indépendance ?",
    ["Alitement prolongé"],
    ["Hôpital", "Déconditionnement", "Immobilité"],
    "Repos au lit",
    "Causes de perte d’indépendance : troubles neurocognitifs, AVC, chutes et fractures, dénutrition, dépression, déficits sensoriels ; dépendance iatrogène hospitalière : alitement, sonde, contention, médicaments.",
    CNEG, saisie=unique("+Alitement prolongé", "Lever précoce", "Kinésithérapie", "Mobilisation active quotidienne dès l’admission")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("depa-h-ech1", "133-04", "scores", "AGGIR : GIR", "single", 5,
    "Grille AGGIR : GIR donnant droit à l’APA ?",
    ["GIR 1 à 4"],
    ["Dépendance", "Département"],
    "Échelles",
    "AGGIR classe en 6 GIR (1 = dépendance la plus lourde) ; l’APA concerne les GIR 1 à 4. ADL de Katz (activités de base), IADL de Lawton (activités instrumentales, sensibles aux troubles cognitifs).",
    APA, saisie=unique("+GIR 1 à 4", "GIR 5 et 6", "GIR 1 seulement", "GIR 3 à 6")))
C(Carte("depa-h-soc1", "133-08", "methodologie", "Mandat de protection future", "single", 5,
    "Personne âgée lucide voulant organiser sa protection en cas de déclin : mesure ?",
    ["Mandat de protection future"],
    ["Anticipation", "Mandataire"],
    "Social",
    "Prise en charge sociale : APA, aide sociale à l’hébergement, crédit d’impôt pour l’emploi à domicile, services d’aide et de soins à domicile, coordination ; protection juridique (sauvegarde de justice, curatelle, tutelle, habilitation familiale) et mandat de protection future anticipé.",
    APA, saisie=unique("+Mandat de protection future", "Tutelle", "Protection par curatelle renforcée", "Sauvegarde de justice prononcée par le juge")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("depa-f-aid1", "133-07", "methodologie", "Domicile : aménagement", "single", 5,
    "Sujet âgé chutant dans la baignoire : aménagement à proposer ?",
    ["Douche de plain-pied"],
    ["Salle de bains", "Chute"],
    "Aide technique",
    "Aides au domicile : humaines (aide à domicile, auxiliaire de vie, SSIAD ou infirmier pour la toilette, portage de repas) et techniques (téléassistance, aménagement du logement : douche de plain-pied, barres d’appui, lit médicalisé, déambulateur) ; financement APA.",
    CNEG, saisie=unique("+Douche de plain-pied", "Siège posé sur le rebord", "Baignoire plus haute", "Éclairage tamisé")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("depa-d-cause1", "133-03", "etiologies", "Entrée en institution", "single", 4,
    "Sujet âgé : première cause d’entrée en institution ?",
    ["Troubles neurocognitifs"],
    ["Démence", "Cognition"],
    "Classement",
    "Causes de perte d’indépendance : troubles neurocognitifs (première cause d’entrée en institution), AVC, pathologies ostéoarticulaires et chutes, insuffisances d’organe, troubles sensoriels, dépression, dénutrition, dépendance iatrogène hospitalière.",
    CNEG, saisie=unique("+Troubles neurocognitifs", "Cataracte bilatérale", "Hypertension artérielle", "Diabète de type 2")))
C(Carte("depa-d-cause2", "133-03", "etiologies", "Dépendance iatrogène", "single", 5,
    "Perte d’autonomie après un séjour hospitalier : nom ?",
    ["Dépendance iatrogène"],
    ["Hospitalisation", "Alitement"],
    "Origine",
    "La dépendance iatrogène hospitalière résulte de l’alitement, des contentions, des sondes et des médicaments ; elle se prévient par la mobilisation précoce.",
    CNEG, saisie=unique("+Dépendance iatrogène", "Dépendance naturelle", "Syndrome de Diogène", "Syndrome de Korsakoff")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("aut-m-def1", "133-01", "maladies", "Autonomie et dépendance", "match", 4,
    "Associer terme et définition",
    ["Associer"],
    ["Décision", "Quotidien"],
    "Définitions",
    "Autonomie : capacité à se gouverner soi-même, à faire ses propres choix, à prendre ses décisions. Indépendance : capacité à réaliser seul les activités de la vie quotidienne. Dépendance : besoin d’aide d’un tiers pour accomplir les actes essentiels de la vie quotidienne. Une personne avec un trouble neurocognitif majeur peut être physiquement indépendante mais avoir perdu son autonomie décisionnelle.",
    CNEG, saisie=appariement(("Autonomie", "Faire ses choix"), ("Indépendance", "Agir seul"), ("Dépendance", "Aide d’un tiers"))))
C(Carte("aut-m-def2", "133-01", "maladies", "Autonomie et démence", "single", 5,
    "Patient dément marchant seul, incapable de gérer ses comptes : il a perdu ?",
    ["L’autonomie"],
    ["Décisionnelle", "Physique"],
    "Notion",
    "Une personne avec un trouble neurocognitif majeur peut être physiquement indépendante mais avoir perdu son autonomie décisionnelle.",
    CNEG, saisie=unique("+L’autonomie", "L’indépendance motrice", "Sa capacité de marche", "Sa mobilité")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("depa-t-aid1", "133-06", "complications", "Épuisement de l’aidant", "multiple", 3,
    "Aidant d’une personne dépendante : conséquences ?",
    ["Troubles du sommeil", "Isolement social", "Dégradation de sa santé"],
    ["Fardeau", "Zarit"],
    "Aidants",
    "Conséquences pour l’aidant : épuisement, dégradation de sa propre santé, troubles du sommeil, dépression, isolement social, altération de la qualité de vie ; évaluer (échelle de Zarit), proposer des solutions de répit (accueil de jour, hébergement temporaire), congé de proche aidant.",
    CNEG, saisie=multiple("+Troubles du sommeil", "+Isolement social", "+Dégradation de sa santé", "Amélioration de l’humeur", "Hausse des revenus")))
C(Carte("depa-t-aid2", "133-06", "prises-en-charge", "Soutien de l’aidant", "multiple", 4,
    "Aidant épuisé : propositions ?",
    ["Accueil de jour", "Hébergement temporaire", "Congé de proche aidant"],
    ["Répit", "Fardeau"],
    "Aidants",
    "Solutions de répit : accueil de jour, hébergement temporaire, plateformes d’accompagnement et de répit ; congé de proche aidant ; groupes de parole.",
    CNEG, saisie=multiple("+Accueil de jour", "+Hébergement temporaire", "+Congé de proche aidant", "Arrêt des aides à domicile", "Anxiolytique au long cours")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("depa-o-heb1", "133-09", "sante-publique", "Hébergement collectif des personnes âgées", "match", 4,
    "Structure et public : appariez.",
    ["Appariement"],
    ["Dépendance", "Institution"],
    "Structures",
    "Résidence autonomie (ex-foyers-logements) : personnes peu dépendantes. EHPAD : personnes dépendantes, soins infirmiers ; unités protégées et PASA pour les troubles neurocognitifs. USLD : unités de soins de longue durée, rattachées à un hôpital, pour les patients les plus médicalisés.",
    CNEG, saisie=appariement(("Résidence autonomie", "Peu dépendant"), ("EHPAD", "Dépendant avec soins infirmiers"), ("USLD", "Besoins médicaux lourds"), ("PASA", "Troubles neurocognitifs modérés"))))
C(Carte("depa-o-heb2", "133-09", "sante-publique", "USLD", "unique", 3,
    "Unités de soins de longue durée : rattachement ?",
    ["À un hôpital"],
    ["Médicalisation", "Long séjour"],
    "USLD",
    "Les USLD sont rattachées à un établissement hospitalier et accueillent les personnes très dépendantes nécessitant une surveillance médicale constante ; plus médicalisées que les EHPAD.",
    CNEG, saisie=unique("+À un hôpital", "À une mairie", "À une école", "À un cabinet libéral")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("depa-i-apa1", "133-02", "sante-publique", "APA : critères", "multiple", 3,
    "Allocation personnalisée d’autonomie : conditions ?",
    ["Âge de 60 ans ou plus", "GIR 1 à 4", "Résidence stable en France", "Évaluation par l’équipe médico-sociale"],
    ["AGGIR", "Département"],
    "APA",
    "APA : personne de 60 ans ou plus, en perte d’autonomie classée en GIR 1 à 4 de la grille AGGIR, résidant de façon stable en France ; évaluation par l’équipe médico-sociale du département. Pas de condition de ressources pour l’ouverture du droit (participation selon les revenus). GIR 5 et 6 relèvent des caisses de retraite.",
    APA, saisie=multiple("+Âge de 60 ans ou plus", "+GIR 1 à 4", "+Résidence stable en France", "+Évaluation par l’équipe médico-sociale", "Ressources inférieures à un plafond", "GIR 5 ou 6")))
C(Carte("depa-i-apa2", "133-02", "sante-publique", "APA : ressources", "vrai_faux", 4,
    "APA : vrai ou faux ?",
    ["Vrai/Faux"],
    ["AGGIR", "Département"],
    "APA",
    "L’APA n’est pas soumise à condition de ressources pour l’ouverture du droit (une participation financière dépend des revenus). GIR 5 et 6 relèvent des caisses de retraite. Versée par le conseil départemental.",
    APA, saisie=vrai_faux("F Ouverture soumise à plafond de ressources | Ouverture sans plafond de ressources", "V GIR 5 et 6 relevant des caisses de retraite | GIR 5 et 6 relevant de l’APA", "V Versée par le département | Versée par l’Assurance maladie")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("depa-a-iat1", "133-05", "complications", "Dépendance iatrogène", "multiple", 3,
    "Hospitalisation du sujet âgé : facteurs de dépendance iatrogène ?",
    ["Perfusions entravant la mobilité", "Protections non justifiées", "Régimes restrictifs"],
    ["Hôpital", "Évitable"],
    "Iatrogénie",
    "Un tiers des sujets âgés hospitalisés perdent de l’indépendance pendant le séjour, souvent par des facteurs évitables : alitement, perfusions entravant la mobilité, sondes, protections non justifiées, contentions, régimes restrictifs, confusion non prévenue.",
    CNEG, saisie=multiple("+Perfusions entravant la mobilité", "+Protections non justifiées", "+Régimes restrictifs", "Lever précoce", "Accompagnement aux toilettes")))
C(Carte("depa-a-iat2", "133-05", "complications", "Perte d’indépendance à l’hôpital", "unique", 3,
    "Sujets âgés hospitalisés perdant de l’indépendance : proportion ?",
    ["Environ un tiers"],
    ["Séjour", "Évitable"],
    "Épidémiologie",
    "Environ un tiers des sujets âgés hospitalisés perdent de l’indépendance pendant le séjour, souvent par des facteurs évitables.",
    CNEG, saisie=unique("+Environ un tiers", "Moins de 2 %", "Environ 90 %", "Environ 5 %")))
C(Carte("depa-a-iat3", "133-05", "complications", "Prévenir la dépendance iatrogène", "truefalse", 3,
    "Dépendance iatrogène : vrai ou faux ?",
    ["Évaluer"],
    ["Mobilité", "Hôpital"],
    "Prévention",
    "La prévention repose sur la mobilisation précoce, le retrait des perfusions et sondes inutiles, l’accompagnement aux toilettes plutôt que les protections, la prévention de la confusion et l’évitement des régimes restrictifs.",
    CNEG, saisie=vrai_faux("V Confusion à prévenir | Confusion inévitable à l’hôpital", "V Protections à justifier | Protections de principe", "V Régimes restrictifs à limiter | Régimes restrictifs encouragés")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("depa-n2-aid1", "133-08", "sante-publique", "Aides au sujet âgé dépendant", "match", 3,
    "Aide et organisme ou principe : appariez.",
    ["Appariement"],
    ["Sujet âgé", "Aides"],
    "Aides",
    "APA : versée par le conseil départemental. Crédit d’impôt : emploi à domicile. Congé de proche aidant : salarié aidant un proche. Dispositifs d’appui à la coordination : situations complexes. Aides des caisses de retraite pour les GIR 5-6.",
    APA, saisie=appariement(("APA", "Conseil départemental"), ("Crédit d’impôt", "Emploi à domicile"), ("Congé de proche aidant", "Salarié aidant"))))
C(Carte("depa-n2-ech1", "133-04", "scores", "Grille AGGIR", "truefalse", 3,
    "Grille AGGIR : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sujet âgé", "Autonomie"],
    "Échelle",
    "AGGIR classe en 6 GIR : GIR 1 = dépendance totale, GIR 6 autonome ; APA pour les GIR 1 à 4. Les IADL (activités instrumentales) sont atteintes précocement et sensibles aux troubles cognitifs ; ADL de Katz : toilette, habillage, aller aux toilettes, transferts, continence, repas.",
    CNEG, saisie=vrai_faux("V GIR 1 : dépendance totale | GIR 1 : autonomie complète", "V APA pour les GIR 1 à 4 | APA pour les GIR 5 et 6", "V IADL atteintes précocement | IADL atteintes tardivement")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("depa-r2-aid1", "133-07", "prises-en-charge", "Aides techniques au domicile", "match", 2,
    "Associer chaque difficulté à l’aide technique adaptée.",
    ["Appariement"],
    ["Domicile", "Autonomie"],
    "Maintien à domicile",
    "Aides humaines : aide à domicile (ménage, repas, toilette simple), infirmier, portage des repas, téléassistance. Aides techniques : aménagement du logement (barres d’appui, douche de plain-pied), rehausseur de toilettes, déambulateur, fauteuil roulant, lit médicalisé, lève-personne.",
    CNEG, saisie=appariement(("S’asseoir aux toilettes", "Rehausseur"), ("Transfert lit-fauteuil impossible", "Lève-personne"), ("Marche instable", "Déambulateur"), ("Chute sans pouvoir se relever", "Téléassistance"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("depa-w2-aut1", "133-01", "methodologie", "Autonomie et dépendance", "match", 2,
    "Associer chaque notion à sa définition.",
    ["Appariement"],
    ["Sujet âgé", "Vie quotidienne"],
    "Définitions",
    "Autonomie : capacité à se gouverner soi-même, à prendre ses décisions (notion décisionnelle). Indépendance : capacité à réaliser seul les activités de la vie quotidienne. Dépendance : besoin d’aide d’un tiers pour accomplir les actes essentiels de la vie quotidienne. Une personne avec un trouble neurocognitif majeur peut être physiquement indépendante mais avoir perdu son autonomie décisionnelle.",
    CNEG, saisie=appariement(("Autonomie", "Se gouverner soi-même"), ("Indépendance", "Faire les gestes sans aide"), ("Dépendance", "Aide d’un tiers nécessaire"))))

# --- couverture 2026-12 (vague 33) ---
C(Carte("depa-a3-gir1", "133-08", "sante-publique", "GIR 5-6 : aides", "unique", 2,
    "Personne âgée GIR 5 ou 6 : quelles aides ?",
    ["Aides des caisses de retraite"],
    ["Dépendance", "Domicile"],
    "Aides",
    "Prise en charge sociale : APA (GIR 1 à 4, département), aides des caisses de retraite pour les GIR 5-6, aide sociale à l’hébergement, dispositifs d’appui à la coordination ; protection : mandat de protection future, habilitation familiale, sauvegarde de justice, curatelle, tutelle.",
    CNEG, saisie=unique("+Aides des caisses de retraite", "Allocation personnalisée d’autonomie", "Prestation de compensation du handicap", "Allocation aux adultes handicapés")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("depa-c3-def1", "133-01", "sante-publique", "Autonomie et indépendance", "truefalse", 2,
    "Autonomie et dépendance : définitions précises, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Autonomie", "Gériatrie"],
    "Notions",
    "Autonomie : capacité à se gouverner soi-même, à prendre ses décisions (notion décisionnelle) ; indépendance : capacité à réaliser seul les activités de la vie quotidienne ; dépendance : besoin d’aide d’un tiers pour accomplir les actes essentiels de la vie quotidienne ; une personne avec un trouble neurocognitif majeur peut être physiquement indépendante mais non autonome.",
    CNEG, saisie=vrai_faux("V Autonomie : notion décisionnelle | Autonomie : notion physique", "V Dépendant mais autonome possible | Dépendance et autonomie incompatibles", "V Dépendance : aide d’un tiers | Dépendance : refus de soins")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("depa-d3-aide1", "133-07", "prises-en-charge", "Aides au domicile", "match", 1,
    "Intervenant au domicile et rôle : appariez.",
    ["Appariement"],
    ["Domicile", "Dépendance"],
    "Intervenants",
    "Aides au domicile du sujet âgé dépendant : aides humaines (aide à domicile pour ménage et repas, SSIAD ou infirmier pour toilette et soins, kinésithérapeute, portage des repas) et techniques (téléassistance, déambulateur, lit médicalisé, barres d’appui, douche de plain-pied, aménagement du logement) ; financement APA.",
    CNEG, saisie=appariement(("SSIAD", "Toilette et soins infirmiers"), ("Aide à domicile", "Ménage et courses"), ("Kinésithérapeute", "Rééducation de la marche"), ("Ergothérapeute", "Aménagement du logement"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("depa-e3-aid1", "133-06", "complications", "Aidant : épuisement", "multiple", 2,
    "Aidant d’une personne dépendante : signes d’épuisement ?",
    ["Troubles du sommeil", "Renoncement à ses propres soins", "Irritabilité"],
    ["Aidant", "Dépendance"],
    "Épuisement",
    "Conséquences de la dépendance : pour le patient (perte d’autonomie, isolement, risque de maltraitance, institutionnalisation) ; pour l’aidant (épuisement, troubles du sommeil, dépression, anxiété, isolement, renoncement à ses propres soins, maltraitance) ; repérage : échelle de Zarit ; propositions : accueil de jour, hébergement temporaire, plateformes de répit.",
    CNEG, saisie=multiple("+Troubles du sommeil", "+Renoncement à ses propres soins", "+Irritabilité", "Gain d’autonomie", "Meilleur sommeil")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("depa-g3-gir1", "133-08", "scores", "Grille AGGIR", "unique", 2,
    "Grille AGGIR : niveaux ouvrant droit à l’APA ?",
    ["GIR 1 à 4"],
    ["Dépendance", "Aides"],
    "GIR",
    "Grille AGGIR : 6 groupes iso-ressources (GIR 1 : dépendance la plus lourde, GIR 6 : autonome) ; APA (allocation personnalisée d’autonomie, conseil départemental, à partir de 60 ans) pour les GIR 1 à 4, à domicile ou en établissement ; GIR 5-6 : aides des caisses de retraite.",
    CNEG, saisie=unique("+GIR 1 à 4", "GIR 1 et 2 seulement", "GIR 5 et 6", "GIR 1 à 6")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("depa-h3-cau1", "133-03", "maladies", "Perte d’indépendance : causes", "multiple", 2,
    "Sujet âgé : principales causes de perte d’indépendance ?",
    ["Maladie d’Alzheimer", "Maladie de Parkinson", "Pathologies ostéoarticulaires"],
    ["Âge", "Autonomie"],
    "Causes",
    "Causes de perte d’indépendance : troubles neurocognitifs (maladie d’Alzheimer, première cause d’entrée en institution), maladie de Parkinson, AVC, pathologies ostéoarticulaires, chutes, insuffisances d’organe, dénutrition, hospitalisation (dépendance iatrogène, prévenue par la mobilisation précoce).",
    CNEG, saisie=multiple("+Maladie d’Alzheimer", "+Maladie de Parkinson", "+Pathologies ostéoarticulaires", "Hypertension artérielle contrôlée", "Myopie corrigée")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("depa-i3-def1", "133-01", "methodologie", "Autonomie et dépendance", "truefalse", 2,
    "Gouverner sa vie ou faire seul ses gestes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Âge", "Autonomie"],
    "Définitions",
    "Autonomie : capacité à se gouverner soi-même, à faire ses propres choix ; indépendance : capacité à réaliser seul les activités de la vie quotidienne ; dépendance : besoin d’aide d’un tiers pour accomplir les actes essentiels de la vie quotidienne ; une personne avec un trouble neurocognitif majeur peut être physiquement indépendante mais avoir perdu son autonomie décisionnelle.",
    CNEG, saisie=vrai_faux("V Autonomie : capacité à se gouverner soi-même | Autonomie : capacité à marcher sans aide", "V Dépendance : besoin d’aide d’un tiers | Dépendance : besoin d’un traitement", "F Indépendance physique implique autonomie décisionnelle | Indépendance physique possible sans autonomie")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("depa-m3-soc1", "133-08", "sante-publique", "Dépendance : aides sociales", "match", 2,
    "Associer chaque dispositif à la personne âgée concernée",
    ["Appariement"],
    ["Âgé", "Aide"],
    "Prise en charge sociale",
    "Allocation personnalisée d’autonomie (APA) : GIR 1 à 4 (6 groupes iso-ressources de la grille AGGIR), sans condition de ressources mais participation modulée ; aides des caisses de retraite pour les GIR 5-6 ; mesures de protection juridique si altération des facultés (sauvegarde de justice, curatelle, tutelle, habilitation familiale) ; dispositifs d’appui à la coordination.",
    APA, saisie=appariement(("GIR 1 à 4", "APA"), ("GIR 5-6", "Aides des caisses de retraite"), ("Mesure urgente et temporaire", "Sauvegarde de justice"), ("Proche désigné par le juge", "Habilitation familiale"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("depa-n3-def1", "133-01", "maladies", "Autonomie et dépendance", "match", 2,
    "Associer chaque notion gériatrique à sa définition",
    ["Appariement"],
    ["Sujet âgé", "Fonction"],
    "Définitions",
    "Autonomie : capacité à se gouverner soi-même, à faire ses propres choix (dimension décisionnelle) ; indépendance : capacité à réaliser seul les activités de la vie quotidienne ; dépendance : besoin d’aide d’un tiers pour accomplir les actes essentiels de la vie quotidienne ; une personne avec un trouble neurocognitif majeur peut être physiquement indépendante mais avoir perdu son autonomie décisionnelle ; évaluation par ADL de Katz, IADL de Lawton, grille AGGIR.",
    CNEG, saisie=appariement(("Faire ses propres choix", "Autonomie"), ("Réaliser sans aide les actes quotidiens", "Indépendance"), ("Besoin d’aide d’un tiers", "Dépendance"), ("Grille nationale d’évaluation", "AGGIR"))))
C(Carte("depa-n3-cau1", "133-03", "etiologies", "Perte d’indépendance : causes", "multiple", 2,
    "Sujet âgé : causes principales de perte d’indépendance fonctionnelle ?",
    ["Troubles neurocognitifs", "Accident vasculaire cérébral", "Chutes", "Hospitalisation prolongée"],
    ["Sujet âgé", "Dépendance"],
    "Causes",
    "Principales causes de perte d’indépendance : troubles neurocognitifs (première cause d’entrée en institution), pathologies neurologiques (AVC, Parkinson), pathologies ostéoarticulaires et chutes, insuffisances d’organe, troubles sensoriels, dépression, dénutrition, isolement social, hospitalisation (dépendance iatrogène, qui se prévient par la mobilisation précoce).",
    CNEG, saisie=multiple("+Troubles neurocognitifs", "+Accident vasculaire cérébral", "+Chutes", "+Hospitalisation prolongée", "Hypertension artérielle contrôlée", "Lunettes adaptées")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("depa-o3-soc1", "133-08", "sante-publique", "Sujet âgé dépendant : aides sociales", "truefalse", 2,
    "Allocation personnalisée d’autonomie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Dépendance", "Aides"],
    "APA",
    "APA : à partir de 60 ans, pour les GIR 1 à 4 parmi les 6 groupes iso-ressources de la grille AGGIR (GIR 1 = dépendance la plus lourde), sans condition de ressources mais participation modulée selon les revenus, versée par le département, à domicile ou en établissement ; autres aides : crédit d’impôt pour l’emploi à domicile, dispositifs d’appui à la coordination pour les situations complexes ; mesures de protection juridique si altération des facultés.",
    APA, saisie=vrai_faux("V Dès 60 ans | Dès 75 ans", "V GIR 1 à 4 | GIR 5 et 6", "F Soumise à condition de ressources | Sans condition de ressources")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("depa-p3-vf1", "133-03", "etiologies", "Perte d’indépendance : causes", "truefalse", 2,
    "Perte d’indépendance du sujet âgé : sens, isolement, alitement, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sujet âgé", "Autonomie"],
    "Causes",
    "Principales causes de perte d’indépendance fonctionnelle : troubles neurocognitifs (première cause d’entrée en institution), pathologies neurologiques (AVC, Parkinson), pathologies ostéoarticulaires, chutes, insuffisances d’organe, déficits sensoriels, dépression, isolement social ; dépendance iatrogène liée à l’hospitalisation, qui se prévient par la mobilisation précoce.",
    CNEG, saisie=vrai_faux("V Déficits sensoriels en cause | Déficits sensoriels sans rôle", "V Prévention par mobilisation précoce | Prévention par repos au lit", "F Isolement social sans influence | Isolement social favorisant")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-133-01", "133-04", "scores", "Dépendance", "unique", 4,
    "Échelle ADL de Katz : combien d’activités cote-t-elle ?",
    ["6"],
    ["Vie quotidienne", "Toilette et habillage"],
    "Nombre",
    "Toilette, habillage, WC, transferts, continence, alimentation.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 133 Autonomie et dépendance", "https://www.sfgg.org"), saisie=unique("+6", "3", "10", "30")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-133-02", "133-07", "sante-publique", "Dépendance", "unique", 6,
    "Personne âgée isolée qui tombe : quel dispositif installer d’abord ?",
    ["Téléalarme"],
    ["Médaillon ou bracelet", "Plateau d’écoute 24 h/24"],
    "Santé publique",
    "Finançable par l’APA.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 133 Autonomie et dépendance", "https://www.sfgg.org"), saisie=unique("+Téléalarme", "Lit médicalisé", "Lève-personne", "Fauteuil releveur")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-133-03", "133-04", "sante-publique", "Dépendance", "unique", 7,
    "Grille AGGIR : que cote-t-elle ?",
    ["Actes de la vie quotidienne"],
    ["Dix variables discriminantes", "Six groupes"],
    "Santé publique",
    "Cohérence, orientation, toilette…",
    ("Collège national des enseignants de gériatrie · Référentiel, item 133 Autonomie et dépendance", "https://www.sfgg.org"), saisie=unique("+Actes de la vie quotidienne", "Mémoire", "Douleur", "Risque de chute")))
C(Carte("v70-133-04", "133-04", "sante-publique", "Dépendance", "unique", 7,
    "IADL : quelle activité est la plus sensible au début ?",
    ["Gestion des médicaments"],
    ["Téléphone, courses, budget", "Trouble cognitif débutant"],
    "Santé publique",
    "ADL : se laver, s’habiller.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 133 Autonomie et dépendance", "https://www.sfgg.org"), saisie=unique("+Gestion des médicaments", "Marche", "Continence", "Transferts")))
C(Carte("v70-133-05", "133-04", "sante-publique", "Dépendance", "unique", 7,
    "MIF : que mesure cette échelle ?",
    ["Autonomie motrice et cognitive"],
    ["18 items", "Rééducation"],
    "Évaluation",
    "Note de 18 à 126.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 133 Autonomie et dépendance", "https://www.sfgg.org"), saisie=unique("+Autonomie motrice et cognitive", "Force d’un muscle", "Dénutrition", "État dépressif")))
C(Carte("v70-133-06", "133-07", "sante-publique", "Autonomie", "unique", 7,
    "Repas du sujet âgé qui ne cuisine plus : quelle aide de la commune ?",
    ["Portage à domicile"],
    ["CCAS", "Tarif selon les ressources"],
    "Santé publique",
    "Finançable par l’APA.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 133 Autonomie et dépendance", "https://www.sfgg.org"), saisie=unique("+Portage à domicile", "Hospitalisation à domicile", "Garde de nuit", "Livraison de médicaments")))
C(Carte("v70-133-07", "133-07", "sante-publique", "Autonomie", "unique", 7,
    "Aidant épuisé : quelle solution temporaire pour le malade ?",
    ["Hébergement de répit"],
    ["Accueil de jour aussi", "Quelques semaines"],
    "Santé publique",
    "Droit au répit dans l’APA.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 133 Autonomie et dépendance", "https://www.sfgg.org"), saisie=unique("+Hébergement de répit", "Mise sous tutelle", "Arrêt des soins", "Placement définitif immédiat")))
C(Carte("v71-133-01", "133-07", "prises-en-charge", "Enjamber devient dangereux", "unique", 1,
    "Salle de bains d’une octogénaire : par quoi remplacer la baignoire ?",
    ["Douche de plain-pied"],
    ["Barre d’appui", "Tapis antidérapant"],
    "Aménagement",
    "Une aide de l’ANAH existe.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 133 Autonomie et dépendance", "https://www.sfgg.org"), saisie=unique("+Douche de plain-pied", "Baignoire plus profonde", "Cabine à marche haute", "Baignoire sabot")))
C(Carte("v71-133-02", "133-07", "prises-en-charge", "Un bouton autour du cou", "unique", 1,
    "Restée huit heures au sol sans secours : quel dispositif prévoir ?",
    ["Téléalarme"],
    ["Médaillon ou bracelet", "Plateau d’écoute"],
    "Dispositif",
    "Elle peut être portée en bracelet ou en collier.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 133 Autonomie et dépendance", "https://www.sfgg.org"), saisie=unique("+Téléalarme", "Sonnette de porte", "Détecteur de fumée", "Télécommande universelle")))
C(Carte("v71-133-03", "133-07", "prises-en-charge", "Le repas sonne à la porte", "unique", 1,
    "Frigo vide et cuisine abandonnée : quel service municipal pour les repas ?",
    ["Portage à domicile"],
    ["CCAS", "Financé en partie par l’APA"],
    "Service",
    "L’APA peut en couvrir une partie.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 133 Autonomie et dépendance", "https://www.sfgg.org"), saisie=unique("+Portage à domicile", "Bon d’essence", "Cours de cuisine obligatoire", "Épicerie solidaire")))
C(Carte("v71-133-04", "133-07", "prises-en-charge", "Souffler quinze jours", "unique", 2,
    "Épouse à bout, mari dément : quelle formule de quelques semaines ?",
    ["Hébergement de répit"],
    ["Accueil temporaire", "Plateforme d’accompagnement"],
    "Formule",
    "L’APA finance un droit spécifique pour l’aidant.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 133 Autonomie et dépendance", "https://www.sfgg.org"), saisie=unique("+Hébergement de répit", "Tutelle d’urgence", "Hospitalisation sous contrainte", "Arrêt des soins")))
C(Carte("v71-133-05", "133-04", "scores", "Six items pour la journée", "unique", 7,
    "Katz et ses six items : que cotent-ils ?",
    ["Actes de la vie quotidienne"],
    ["Toilette", "Transferts"],
    "Contenu",
    "Un score sur 6 inférieur à 3 traduit une dépendance lourde.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 133 Autonomie et dépendance", "https://www.sfgg.org"), saisie=unique("+Actes de la vie quotidienne", "Mémoire et langage", "Humeur et sommeil", "Marche et équilibre")))
C(Carte("v71-133-06", "133-04", "scores", "La tâche la plus risquée", "unique", 7,
    "Quelle tâche instrumentale expose le plus à un accident iatrogène ?",
    ["Gestion des médicaments"],
    ["Pilulier", "Passage infirmier"],
    "Tâche",
    "C’est souvent la première aide professionnelle à mettre en place.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 133 Autonomie et dépendance", "https://www.sfgg.org"), saisie=unique("+Gestion des médicaments", "Gestion du budget", "Usage du téléphone", "Préparation des repas")))
C(Carte("v71-133-07", "133-04", "scores", "Dix-huit items, sept niveaux", "unique", 7,
    "Dix-huit items cotés de 1 à 7 : quel domaine la MIF explore-t-elle ?",
    ["Autonomie motrice et cognitive"],
    ["Rééducation", "Total sur 126"],
    "Domaine",
    "Elle inclut la communication et la mémoire.",
    ("Collège national des enseignants de gériatrie · Référentiel, item 133 Autonomie et dépendance", "https://www.sfgg.org"), saisie=unique("+Autonomie motrice et cognitive", "Douleur et humeur", "Force et sensibilité", "Nutrition et poids")))
