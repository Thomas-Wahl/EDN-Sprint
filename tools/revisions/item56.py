"""Item 56 · L’enfant handicapé : orientation et prise en charge."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNPU = ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 56 L’enfant handicapé", "https://www.sfpediatrie.com")
LOI = ("Loi n° 2005-102 du 11 février 2005 pour l’égalité des droits et des chances des personnes handicapées", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[56], theme={56: "ped"}, icone={56: "child"}, etiquette={56: "Enfant handicapé"})
C = LOT.cartes.append

C(Carte("ehan-definition", "56-01", "methodologie", "Définition du handicap", "single", 1,
    "Selon la loi de 2005, le handicap est défini comme :",
    ["Limitation subie dans son environnement"],
    ["Modèle social", "Durable"],
    "Interaction",
    "Loi du 11 février 2005 : constitue un handicap toute limitation d’activité ou restriction de participation à la vie en société subie dans son environnement par une personne en raison d’une altération substantielle, durable ou définitive d’une ou plusieurs fonctions physiques, sensorielles, mentales, cognitives ou psychiques, d’un polyhandicap ou d’un trouble de santé invalidant. Le handicap résulte de l’interaction entre la personne et son environnement (modèle de la CIF).",
    LOI, saisie=unique("+Limitation subie dans son environnement", "Maladie chronique", "Déficience mesurée seulement par le QI", "Incapacité temporaire")))
C(Carte("ehan-typologie", "56-02", "maladies", "Typologie du handicap de l’enfant", "match", 2,
    "Associez chaque type de handicap de l’enfant à un exemple.",
    ["Polyhandicap → déficience motrice et intellectuelle sévères"],
    ["Moteur", "Psychique"],
    "Types",
    "Typologie : handicap moteur (paralysie cérébrale, myopathies, spina bifida), sensoriel (surdité, déficience visuelle), intellectuel ou mental (déficience intellectuelle, trisomie 21), psychique (trouble du spectre de l’autisme, troubles psychiatriques), cognitif (troubles spécifiques des apprentissages, dys), polyhandicap (déficience motrice et intellectuelle sévères associées, restriction extrême de l’autonomie), plurihandicap (plusieurs déficiences sans déficience intellectuelle sévère), maladies chroniques invalidantes.",
    CNPU, saisie=appariement(("Handicap moteur", "Paralysie cérébrale"), ("Handicap sensoriel", "Surdité profonde"), ("Handicap psychique", "Trouble du spectre de l’autisme"), ("Polyhandicap", "Déficiences motrice et intellectuelle sévères"))))
C(Carte("ehan-evaluation", "56-03", "signes", "Évaluation de l’enfant handicapé", "multi", 2,
    "Éléments de l’évaluation clinique d’un enfant handicapé ?",
    ["Développement psychomoteur"],
    ["Croissance", "Comorbidités"],
    "Globale",
    "Évaluation : anamnèse (grossesse, périnatalité, antécédents familiaux, étapes du développement psychomoteur, régression éventuelle), examen clinique complet (croissance et périmètre crânien, dysmorphie, examen neurologique, tonus, orthopédique, cutané), évaluation sensorielle systématique (audition, vision), évaluation des comorbidités (épilepsie, troubles de déglutition et nutrition, troubles orthopédiques, douleur, sommeil, comportement), évaluation fonctionnelle (autonomie, communication, apprentissages) et de l’environnement familial et scolaire.",
    CNPU, saisie=multiple("+Développement psychomoteur", "+Périmètre crânien", "+Évaluation de l’audition et de la vision", "+Recherche d’une épilepsie", "Densitométrie osseuse", "Bilan lipidique")))
C(Carte("ehan-scolarisation", "56-04", "prises-en-charge", "Scolarisation de l’enfant handicapé", "truefalse", 1,
    "Vrai ou faux sur la scolarisation de l’enfant handicapé ?",
    ["Scolarisation en milieu ordinaire privilégiée"],
    ["PPS", "AESH"],
    "Milieu ordinaire",
    "Principes : prise en charge précoce, globale, individualisée et continue, centrée sur l’enfant et sa famille. Tout enfant handicapé a droit à une scolarisation, en priorité en milieu ordinaire dans l’école la plus proche (loi de 2005) : projet personnalisé de scolarisation (PPS) élaboré par la MDPH, accompagnant d’élève en situation de handicap (AESH), matériel adapté, dispositifs collectifs (ULIS), aménagements des examens. Unités d’enseignement en établissement médico-social si nécessaire. Projet d’accueil individualisé (PAI) pour une maladie chronique sans handicap.",
    LOI, saisie=vrai_faux("V Le milieu ordinaire est privilégié | Le milieu spécialisé est privilégié", "V Le PPS est élaboré avec la MDPH | Le PPS est élaboré par l’enseignant", "F Un enfant handicapé est dispensé d’école | Un enfant handicapé a droit à la scolarisation", "F Le PAI remplace le PPS | Le PAI ne remplace pas le PPS")))
C(Carte("ehan-multidisciplinarite", "56-05", "prises-en-charge", "Prise en charge multidisciplinaire", "multi", 2,
    "Structures de prise en charge précoce de l’enfant handicapé ?",
    ["CAMSP"],
    ["Intervention en milieu de vie", "Équipes pluridisciplinaires"],
    "Équipe",
    "Prise en charge multidisciplinaire : médecins (pédiatre, neuropédiatre, médecin de MPR, pédopsychiatre), rééducateurs (kinésithérapeute, psychomotricien, orthophoniste, ergothérapeute, orthoptiste), psychologue, éducateurs, assistant social, enseignants. Structures : centres d’action médico-sociale précoce (CAMSP, enfants de 0 à 6 ans), centres médico-psycho-pédagogiques (CMPP), services d’éducation spéciale et de soins à domicile (SESSAD), plateformes de coordination et d’orientation pour les troubles du neurodéveloppement, établissements médico-sociaux (IME, IEM). Soutien aux parents et à la fratrie.",
    CNPU, saisie=multiple("+CAMSP", "+SESSAD", "+Plateforme de coordination et d’orientation", "+Psychomotricien", "Service de chirurgie esthétique", "EHPAD")))
C(Carte("ehan-mdph", "56-06", "sante-publique", "Maison départementale des personnes handicapées", "truefalse", 1,
    "Vrai ou faux sur la MDPH ?",
    ["Guichet unique créé par la loi de 2005"],
    ["CDAPH", "AEEH"],
    "Guichet unique",
    "La maison départementale des personnes handicapées (MDPH), créée par la loi de 2005, est un guichet unique d’accueil, d’information, d’évaluation et d’accompagnement. Son équipe pluridisciplinaire évalue les besoins (dossier avec certificat médical) et élabore le plan personnalisé de compensation ; la commission des droits et de l’autonomie des personnes handicapées (CDAPH) décide des droits : allocation d’éducation de l’enfant handicapé (AEEH) et ses compléments, prestation de compensation du handicap, carte mobilité inclusion, orientation scolaire et en établissement médico-social, AESH.",
    LOI, saisie=vrai_faux("V La CDAPH attribue les droits | Le médecin traitant attribue les droits", "V L’AEEH est attribuée par la MDPH | L’AEEH est attribuée par l’assurance maladie", "F La MDPH relève de l’assurance maladie | La MDPH relève du département", "F Un certificat médical n’est pas nécessaire | Un certificat médical est nécessaire")))
C(Carte("ehan-situations", "56-07", "sante-publique", "Grandes situations de handicap de l’enfant", "multi", 3,
    "Situations de handicap fréquentes chez l’enfant en France ?",
    ["Troubles du neurodéveloppement"],
    ["Atteinte motrice", "Communication sociale"],
    "Fréquence",
    "Environ 2 à 3 % des enfants ont un handicap. Principales situations : troubles du neurodéveloppement (déficience intellectuelle, trouble du spectre de l’autisme, environ 1 % des enfants, troubles spécifiques des apprentissages, TDAH), paralysie cérébrale (environ 2 pour 1 000 naissances, première cause de handicap moteur de l’enfant, favorisée par la grande prématurité), déficiences sensorielles (surdité permanente environ 1 pour 1 000), maladies neuromusculaires, polyhandicap, maladies chroniques invalidantes.",
    CNPU, saisie=multiple("+Troubles du neurodéveloppement", "+Paralysie cérébrale", "+Trouble du spectre de l’autisme", "+Surdité permanente", "Myopie corrigée", "Allergie saisonnière")))
C(Carte("ehan-etiologie", "56-08", "etiologies", "Démarche étiologique du handicap", "multi", 3,
    "Examens de la démarche étiologique d’une déficience intellectuelle de l’enfant ?",
    ["Analyse chromosomique sur puce à ADN"],
    ["Origine héréditaire", "IRM"],
    "Première cause",
    "Démarche étiologique : anamnèse (périnatale, familiale, consanguinité, exposition prénatale à l’alcool ou aux toxiques, infections congénitales), examen clinique et dysmorphologique, consultation de génétique, analyse chromosomique sur puce à ADN (ACPA) et recherche du syndrome de l’X fragile en première intention, séquençage (exome, génome) selon le contexte, IRM cérébrale selon les signes neurologiques, bilan métabolique orienté, EEG en cas d’épilepsie. Objectifs : diagnostic, pronostic, conseil génétique, prise en charge spécifique. La cause reste inconnue dans une part des cas.",
    CNPU, saisie=multiple("+Analyse chromosomique sur puce à ADN", "+Recherche de l’X fragile", "+Consultation de génétique", "+IRM cérébrale selon les signes", "Scanner thoraco-abdominal", "Coloscopie")))
C(Carte("ehan-orientation", "56-09", "prises-en-charge", "Orientation selon le handicap", "match", 3,
    "Associez chaque structure à la population d’enfants accueillie.",
    ["IME → déficience intellectuelle"],
    ["IEM", "ITEP"],
    "Établissements",
    "Orientations (décidées par la CDAPH) : institut médico-éducatif (IME, déficience intellectuelle), institut d’éducation motrice (IEM, handicap moteur), institut thérapeutique, éducatif et pédagogique (ITEP, troubles du comportement et difficultés psychologiques), établissements pour enfants polyhandicapés, instituts pour déficients sensoriels (auditifs, visuels), SESSAD (accompagnement en milieu ordinaire). Le choix dépend du handicap, des besoins et du projet de la famille ; l’inclusion en milieu ordinaire reste privilégiée.",
    CNPU, saisie=appariement(("IME", "Déficience intellectuelle"), ("IEM", "Handicap moteur"), ("ITEP", "Troubles du comportement"), ("SESSAD", "Accompagnement en milieu ordinaire"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "ehan-definition": "edn-056-01-v58",
    "ehan-mdph": "edn-056-06-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 18) ---
C(Carte("ehan-o-str1", "056-05", "sante-publique", "Structures pour enfant handicapé", "match", 4,
    "Structure et rôle : appariez.",
    ["Appariement"],
    ["Dépistage", "Accompagnement"],
    "Structures",
    "CAMSP : dépistage, diagnostic et soins précoces de 0 à 6 ans. CMPP : soins psychologiques ambulatoires de l’enfant. SESSAD : accompagnement à domicile et à l’école. Plateformes de coordination TND : bilans et interventions précoces sans reste à charge.",
    LOI, saisie=appariement(("CAMSP", "Soins précoces de 0 à 6 ans"), ("CMPP", "Soins psychologiques ambulatoires"), ("SESSAD", "Soutien à domicile et à l’école"), ("Plateforme TND", "Bilans précoces sans reste à charge"))))
C(Carte("ehan-o-cam1", "056-05", "seuils", "CAMSP", "unique", 3,
    "CAMSP : âges accueillis ?",
    ["0 à 6 ans"],
    ["Action médico-sociale", "Précoce"],
    "CAMSP",
    "Centre d’action médico-sociale précoce : dépistage, diagnostic, soins et accompagnement des enfants de 0 à 6 ans présentant ou risquant un handicap, sans notification MDPH.",
    LOI, saisie=unique("+0 à 6 ans", "0 à 3 ans", "6 à 12 ans", "0 à 20 ans")))
C(Carte("ehan-o-mdph1", "056-03", "sante-publique", "Compensation du handicap de l’enfant", "multiple", 3,
    "Enfant handicapé : aides attribuées par la MDPH ?",
    ["AEEH", "PCH", "Accompagnant AESH"],
    ["CDAPH", "Scolarisation"],
    "MDPH",
    "La CDAPH (au sein de la MDPH) attribue l’AEEH et ses compléments, la PCH, l’orientation scolaire ou médico-sociale et l’aide humaine à la scolarisation (AESH) dans le cadre du PPS.",
    LOI, saisie=multiple("+AEEH", "+PCH", "+Accompagnant AESH", "Allocation adulte handicapé", "Pension d’invalidité")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("ehan-l-sco1", "056-04", "prises-en-charge", "Scolarisation et handicap", "match", 3,
    "Situation et dispositif scolaire : appariez.",
    ["Appariement"],
    ["École", "Scolarité"],
    "Dispositifs",
    "Projet personnalisé de scolarisation (PPS) : handicap reconnu par la MDPH (AESH, ULIS, matériel). Projet d’accueil individualisé (PAI) : pour une maladie chronique sans handicap (asthme, allergie, diabète). Plan d’accompagnement personnalisé (PAP) : troubles des apprentissages. Unités d’enseignement en établissement médico-social si nécessaire.",
    CNPU, saisie=appariement(("Projet personnalisé de scolarisation", "Handicap reconnu par la MDPH"), ("Projet d’accueil individualisé", "Maladie chronique sans handicap"), ("Plan d’accompagnement personnalisé", "Troubles des apprentissages"))))
C(Carte("ehan-l-sco2", "056-04", "prises-en-charge", "AESH", "unique", 3,
    "Accompagnant d’élève en situation de handicap : attribution par ?",
    ["La CDAPH (MDPH)"],
    ["École", "Aide humaine"],
    "Attribution",
    "L’accompagnant d’élève en situation de handicap (AESH) est attribué par la CDAPH de la MDPH dans le cadre du projet personnalisé de scolarisation ; la prise en charge précoce et la scolarisation en milieu ordinaire sont privilégiées.",
    LOI, saisie=unique("+La CDAPH (MDPH)", "Le médecin traitant", "Le directeur d’école", "La caisse d’allocations familiales")))
C(Carte("ehan-l-def1", "056-01", "sante-publique", "Définition légale du handicap", "truefalse", 3,
    "Handicap (loi du 11 février 2005) : vrai ou faux ?",
    ["Évaluer"],
    ["Loi", "Participation"],
    "Définition",
    "Loi du 11 février 2005 : constitue un handicap toute limitation d’activité ou restriction de participation à la vie en société subie dans son environnement par une personne en raison d’une altération substantielle, durable ou définitive d’une ou plusieurs fonctions physiques, sensorielles, mentales, cognitives ou psychiques, d’un polyhandicap ou d’un trouble de santé invalidant. Le handicap résulte de l’interaction entre la personne et son environnement.",
    LOI, saisie=vrai_faux("V Interaction personne-environnement | Propriété de la personne isolée", "V Altération durable ou définitive | Altération transitoire suffisante", "V Inclut les fonctions psychiques | Ignore les fonctions psychiques")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("ehan-a-eti1", "056-08", "etiologies", "Bilan étiologique du handicap", "multiple", 3,
    "Déficience intellectuelle : examens de première intention ?",
    ["ACPA (puce à ADN)", "Recherche de l’X fragile", "Examen clinique dysmorphologique"],
    ["Génétique", "Cause"],
    "Démarche",
    "Démarche étiologique : anamnèse (exposition prénatale à l’alcool, souffrance néonatale), examen clinique dysmorphologique, ACPA et recherche du syndrome de l’X fragile en première intention, puis séquençage haut débit, bilan métabolique orienté, IRM selon le contexte. La cause reste inconnue dans une part des cas ; un diagnostic permet une prise en charge spécifique et un conseil génétique.",
    CNPU, saisie=multiple("+ACPA (puce à ADN)", "+Recherche de l’X fragile", "+Examen clinique dysmorphologique", "Scanner thoraco-abdominal", "Dosage des marqueurs tumoraux")))
C(Carte("ehan-a-eti2", "056-08", "etiologies", "Cause non génétique évitable", "unique", 3,
    "Déficience intellectuelle : première cause non génétique évitable ?",
    ["Exposition prénatale à l’alcool"],
    ["Grossesse", "Prévention"],
    "Étiologie",
    "L’exposition prénatale à l’alcool (troubles du spectre de l’alcoolisation fœtale) est la première cause non génétique évitable de déficience intellectuelle.",
    CNPU, saisie=unique("+Exposition prénatale à l’alcool", "Vaccination", "Prématurité tardive", "Allaitement prolongé")))
C(Carte("ehan-a-eti3", "056-08", "etiologies", "Intérêt du diagnostic", "truefalse", 3,
    "Bilan étiologique d’un handicap : vrai ou faux ?",
    ["Évaluer"],
    ["Famille", "Cause"],
    "Démarche",
    "Le diagnostic étiologique permet une prise en charge spécifique, un conseil génétique et l’accès aux associations ; la cause reste inconnue dans une part des cas malgré un bilan complet.",
    CNPU, saisie=vrai_faux("V Cause parfois non retrouvée | Cause retrouvée par un bilan complet", "V Permet un conseil génétique | Sans intérêt pour la famille", "V Bilan métabolique orienté | Bilan métabolique large de routine")))
C(Carte("ehan-a-typ1", "056-02", "maladies", "Typologie du handicap", "match", 3,
    "Type de handicap et exemple : appariez.",
    ["Appariement"],
    ["Enfant", "Déficience"],
    "Typologie",
    "Handicap moteur : spina bifida, paralysie cérébrale. Handicap intellectuel : trisomie 21. Troubles spécifiques des apprentissages : dyslexie. Polyhandicap : déficience mentale sévère et motrice avec restriction extrême de l’autonomie. Handicap lié aux maladies chroniques invalidantes.",
    CNPU, saisie=appariement(("Moteur", "Spina bifida"), ("Intellectuel", "Trisomie 21"), ("Apprentissages", "Dyslexie"), ("Polyhandicap", "Restriction extrême de l’autonomie"))))
C(Carte("ehan-a-typ2", "056-02", "maladies", "Polyhandicap", "unique", 3,
    "Polyhandicap : définition ?",
    ["Déficiences mentale et motrice sévères"],
    ["Autonomie", "Association"],
    "Typologie",
    "Le polyhandicap associe une déficience mentale sévère et une déficience motrice, entraînant une restriction extrême de l’autonomie.",
    CNPU, saisie=unique("+Déficiences mentale et motrice sévères", "Surdité isolée", "Dyslexie et dyspraxie", "Asthme sévère")))
C(Carte("ehan-a-mdph1", "056-06", "sante-publique", "MDPH", "multiple", 2,
    "MDPH : rôles ?",
    ["Évaluer les besoins", "Plan personnalisé de compensation", "Accueil des familles"],
    ["Département", "Équipe"],
    "MDPH",
    "La MDPH (guichet unique départemental) accueille et informe ; son équipe pluridisciplinaire évalue les besoins et élabore le plan personnalisé de compensation ; la CDAPH décide des droits (AEEH, PCH, orientation). Financement en partie par la Caisse nationale de solidarité pour l’autonomie.",
    LOI, saisie=multiple("+Évaluer les besoins", "+Plan personnalisé de compensation", "+Accueil des familles", "Verser les indemnités journalières", "Délivrer les diplômes")))
C(Carte("ehan-a-ori1", "056-09", "prises-en-charge", "Orientation selon le handicap", "match", 3,
    "Handicap et structure : appariez.",
    ["Appariement"],
    ["CDAPH", "Orientation"],
    "Orientation",
    "L’inclusion en milieu ordinaire (avec AESH, ULIS) reste privilégiée. Déficience intellectuelle : institut médico-éducatif (IME). Troubles du comportement : institut thérapeutique, éducatif et pédagogique (ITEP). Surdité, cécité : instituts pour déficients sensoriels. Les orientations sont décidées par la CDAPH.",
    LOI, saisie=appariement(("Déficience intellectuelle", "IME"), ("Troubles du comportement", "ITEP"), ("Surdité", "Institut pour déficients sensoriels"))))
C(Carte("ehan-a-ori2", "056-09", "prises-en-charge", "Inclusion scolaire", "unique", 3,
    "Enfant handicapé : orientation à privilégier ?",
    ["Milieu ordinaire avec aides"],
    ["École", "Inclusion"],
    "Orientation",
    "L’inclusion en milieu ordinaire (AESH, ULIS, PPS) est privilégiée ; l’orientation en établissement spécialisé est décidée par la CDAPH selon le handicap.",
    LOI, saisie=unique("+Milieu ordinaire avec aides", "Établissement spécialisé d’emblée", "Instruction à domicile imposée", "Hospitalisation de jour")))
C(Carte("ehan-a-ori3", "056-09", "prises-en-charge", "Décision d’orientation", "unique", 2,
    "Orientation en établissement médico-social : qui décide ?",
    ["La CDAPH"],
    ["Commission", "Droits"],
    "Orientation",
    "La commission des droits et de l’autonomie des personnes handicapées (CDAPH), au sein de la MDPH, décide des orientations et des prestations.",
    LOI, saisie=unique("+La CDAPH", "Le médecin traitant", "Le directeur d’école", "La CPAM")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("ehan-c-epi1", "056-07", "sante-publique", "Handicap de l’enfant en chiffres", "truefalse", 3,
    "Handicap de l’enfant en France : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Fréquence"],
    "Épidémiologie",
    "Environ 2 à 3 % des enfants ont un handicap ; la paralysie cérébrale (≈ 2 pour 1 000 naissances, favorisée par la grande prématurité) est la première cause de handicap moteur ; troubles spécifiques des apprentissages, TSA, déficience intellectuelle, maladies chroniques invalidantes.",
    CNPU, saisie=vrai_faux("V Paralysie cérébrale : 1re cause motrice | Myopathie : 1re cause motrice", "V ≈ 2 pour 1 000 naissances | ≈ 2 pour 100 naissances", "V Favorisée par la grande prématurité | Favorisée par la post-maturité")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("ehan-x2-eva1", "056-03", "signes", "Évaluation de l’enfant handicapé", "multiple", 2,
    "Évaluation d’un enfant en situation de handicap ?",
    ["Évaluation sensorielle", "Examen neurologique", "Recherche d’une régression"],
    ["Handicap", "Enfant"],
    "Évaluation",
    "Évaluation : antécédents familiaux, histoire du développement et régression éventuelle, examen clinique complet et neurologique, évaluation sensorielle systématique (vision, audition), retentissement scolaire et besoins (aide humaine à la scolarisation).",
    CNPU, saisie=multiple("+Évaluation sensorielle", "+Examen neurologique", "+Recherche d’une régression", "Électromyogramme de principe", "Scanner thoracique")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("ehan-e3-aide1", "056-03", "prises-en-charge", "Handicap de l’enfant : aides", "match", 2,
    "Dispositif et rôle pour l’enfant handicapé : appariez.",
    ["Appariement"],
    ["Handicap", "Enfant"],
    "Dispositifs",
    "Enfant en situation de handicap : évaluation globale (développement, sensoriel, moteur, cognitif, comportement, retentissement familial) ; MDPH : AEEH (allocation d’éducation de l’enfant handicapé), PPS (projet personnalisé de scolarisation), AESH (accompagnant), orientation en établissement ; CAMSP de 0 à 6 ans.",
    LOI, saisie=appariement(("AEEH", "Allocation financière"), ("PPS", "Scolarisation adaptée"), ("AESH", "Accompagnant en classe"), ("CAMSP", "Prise en charge précoce de 0 à 6 ans"))))
C(Carte("ehan-e3-str1", "056-05", "prises-en-charge", "Handicap : structures", "match", 2,
    "Enfant handicapé, structure et public : appariez.",
    ["Appariement"],
    ["Handicap", "Structures"],
    "Structures",
    "Prise en charge multidisciplinaire de l’enfant handicapé : CAMSP (0 à 6 ans, dépistage et soins précoces), CMPP (troubles psychiques et des apprentissages), SESSAD (soins et éducation à domicile ou à l’école), IME (déficience intellectuelle), ULIS (classes d’inclusion) ; plateformes de coordination et d’orientation TND.",
    LOI, saisie=appariement(("SESSAD", "Soins à l’école ou à domicile"), ("IME", "Déficience intellectuelle"), ("ULIS", "Inclusion scolaire"), ("Plateforme TND", "Diagnostic précoce coordonné"))))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-056-01", "056-04", "sante-publique", "Scolarisation et handicap", "unique", 7,
    "Asthme ou allergie à l’école : quel document rédiger ?",
    ["PAI"],
    ["Protocole d’urgence", "Médecin scolaire"],
    "Santé publique",
    "PPS : handicap reconnu.",
    ("Loi n° 2005-102 du 11 février 2005 pour l’égalité des droits et des chances des personnes handicapées", "https://www.legifrance.gouv.fr"), saisie=unique("+PAI", "PPS", "PAP", "PPRE")))
C(Carte("v70-056-02", "056-04", "sante-publique", "Scolarisation et handicap", "unique", 7,
    "Dyslexie sans dossier MDPH : quel plan demander ?",
    ["PAP"],
    ["Aménagements en classe", "Avis du médecin scolaire"],
    "Santé publique",
    "Tiers temps possible.",
    ("Loi n° 2005-102 du 11 février 2005 pour l’égalité des droits et des chances des personnes handicapées", "https://www.legifrance.gouv.fr"), saisie=unique("+PAP", "PPS", "PAI", "AEEH")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-056-03", "056-01", "sante-publique", "Handicap", "unique", 7,
    "Handicap reconnu : à partir de quel taux l’AEEH est-elle possible ?",
    ["50 %"],
    ["Demande à la MDPH", "80 % : droit de base"],
    "Proportion",
    "Entre 50 et 79 % : sous conditions.",
    ("Loi n° 2005-102 du 11 février 2005 pour l’égalité des droits et des chances des personnes handicapées", "https://www.legifrance.gouv.fr"), saisie=unique("+50 %", "10 %", "25 %", "100 %")))
C(Carte("v70-056-04", "056-07", "etiologies", "Handicap de l’enfant", "unique", 7,
    "Paralysie cérébrale : quel signe moteur avant un an ?",
    ["Préhension d’une seule main"],
    ["Prématurité", "Raideur d’un côté"],
    "Étiologie",
    "IRM cérébrale.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, item 56 L’enfant handicapé", "https://www.sfpediatrie.com"), saisie=unique("+Préhension d’une seule main", "Marche à 12 mois", "Babillage", "Peur de l’étranger")))
C(Carte("v71-056-01", "056-01", "sante-publique", "La marche de trop", "unique", 3,
    "Fauteuil roulant devant un escalier : comment la loi de 2005 pense-t-elle le handicap ?",
    ["Limitation subie dans son environnement"],
    ["Accessibilité", "Participation à la vie sociale"],
    "Définition",
    "La rampe d’accès réduit donc la situation de handicap.",
    ("Loi n° 2005-102 du 11 février 2005 pour l’égalité des droits et des chances des personnes handicapées", "https://www.legifrance.gouv.fr"), saisie=unique("+Limitation subie dans son environnement", "Maladie inscrite sur une liste nationale", "Déficit chiffré par un barème", "Accident reconnu par l’employeur")))
C(Carte("v71-056-02", "056-01", "seuils", "Allocation pour un enfant", "unique", 4,
    "Enfant suivi par un SESSAD : dès quel taux d’incapacité l’AEEH est-elle possible ?",
    ["50 %"],
    ["Décision de la CDAPH", "Accompagnement spécialisé"],
    "Taux",
    "Entre 50 et 79 %, il faut aussi un accompagnement.",
    ("Loi n° 2005-102 du 11 février 2005 pour l’égalité des droits et des chances des personnes handicapées", "https://www.legifrance.gouv.fr"), saisie=unique("+50 %", "20 %", "80 %", "100 %")))
