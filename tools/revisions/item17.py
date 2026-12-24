"""Item 17 · Télémédecine, télésanté et téléservices en santé."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CSP = ("Collège universitaire des enseignants de santé publique · Référentiel, item 17 Télémédecine", "https://www.cuesp.fr")
HAS = ("HAS · Qualité et sécurité des actes de téléconsultation et de téléexpertise, fiche mémo (2019)", "https://www.has-sante.fr")

LOT = Lot(items=[17], theme={17: "prevention"}, icone={17: "care"}, etiquette={17: "Télémédecine et télésanté"})
C = LOT.cartes.append

C(Carte("tlms-actes", "17-01", "methodologie", "Actes de télémédecine", "match", 1,
    "Associez chaque acte de télémédecine à sa définition.",
    ["Téléexpertise → avis d’un confrère à distance"],
    ["Téléconsultation", "Télésurveillance"],
    "Cinq actes",
    "Télésanté : ensemble des pratiques de soins à distance utilisant le numérique, regroupant la télémédecine (actes médicaux) et le télésoin (actes des pharmaciens et auxiliaires médicaux). Cinq actes de télémédecine (décret de 2010) : téléconsultation (consultation à distance d’un patient), téléexpertise (avis d’un professionnel sollicité par un autre), télésurveillance médicale (interprétation à distance de données du patient, insuffisance cardiaque, diabète, dialyse), téléassistance médicale (assistance à distance d’un professionnel pendant un acte), régulation médicale (centre 15). Santé digitale : objets connectés, applications, dossier médical partagé, messagerie sécurisée, Mon espace santé.",
    CSP, saisie=appariement(("Téléconsultation", "Consultation du patient à distance"), ("Téléexpertise", "Avis d’un confrère à distance"), ("Télésurveillance", "Interprétation de données transmises"), ("Téléassistance", "Aide à distance pendant un acte"))))
C(Carte("tlms-interet", "17-02", "sante-publique", "Intérêt de la télésanté", "multi", 2,
    "Intérêts de la télésanté dans les pratiques professionnelles ?",
    ["Améliorer l’accès aux soins"],
    ["Déserts médicaux", "Coordination"],
    "Distance",
    "Intérêts : améliorer l’accès aux soins (zones sous-denses, patients à mobilité réduite, établissements pour personnes âgées, milieu carcéral), accès plus rapide à l’avis spécialisé (dermatologie, cardiologie, neurologie pour la thrombolyse de l’AVC), suivi des maladies chroniques et prévention des hospitalisations (télésurveillance de l’insuffisance cardiaque), coordination des professionnels, réduction des transports. Limites : absence d’examen physique complet, fracture numérique, sécurité des données.",
    CSP, saisie=multiple("+Accès aux soins en zone sous-dense", "+Avis spécialisé rapide", "+Suivi des maladies chroniques", "+Moins de transports", "Supprimer l’examen clinique", "Augmenter les déplacements")))
C(Carte("tlms-ethique", "17-03", "methodologie", "Cadre éthique et déontologique", "truefalse", 2,
    "Vrai ou faux sur le cadre de la téléconsultation ?",
    ["Consentement libre et éclairé du patient"],
    ["Secret", "Hébergeur agréé"],
    "Mêmes règles",
    "La télémédecine obéit aux mêmes règles que tout acte médical : information et consentement libre et éclairé du patient, respect du secret médical et de la confidentialité (lieu adapté, outils sécurisés, hébergeur de données de santé certifié HDS), traçabilité dans le dossier du patient (compte rendu), authentification des professionnels et identification du patient, pertinence de l’acte à distance (le médecin juge si la téléconsultation est adaptée), responsabilité de chaque professionnel. Respect du RGPD.",
    HAS, saisie=vrai_faux("V Le patient donne son consentement éclairé | Le consentement du patient n’est pas requis", "V Les données sont hébergées par un hébergeur certifié | Les données peuvent être hébergées sur un cloud grand public", "F Le secret médical ne s’applique pas à distance | Le secret médical s’applique à distance", "F Un compte rendu est inutile | Un compte rendu est nécessaire")))
C(Carte("tlms-cooperation", "17-04", "methodologie", "Communication à distance et coopérations", "multi", 3,
    "Outils de communication et de coopération à distance entre professionnels ?",
    ["Messagerie sécurisée de santé"],
    ["DMP", "Télésoin"],
    "Outils",
    "Communication à distance et coopérations : messageries sécurisées de santé (MSSanté) pour échanger des données, dossier médical partagé intégré à Mon espace santé, téléexpertise entre médecins ou avec d’autres professionnels, télésoin (pharmaciens, infirmiers, kinésithérapeutes, orthophonistes), téléconsultation assistée par un infirmier ou un pharmacien auprès du patient, protocoles de coopération pluriprofessionnels, réunions de concertation pluridisciplinaires en visioconférence. L’usage d’une messagerie grand public non sécurisée pour des données de santé est proscrit.",
    CSP, saisie=multiple("+Messagerie sécurisée de santé", "+Dossier médical partagé", "+Téléexpertise", "+Téléconsultation assistée par un infirmier", "Messagerie grand public non sécurisée", "Courrier postal seul")))
C(Carte("tlms-projet", "17-05", "prises-en-charge", "Mise en œuvre d’une téléconsultation", "truefalse", 2,
    "Vrai ou faux sur la mise en œuvre d’une téléconsultation ?",
    ["Vidéotransmission obligatoire"],
    ["Médecin traitant", "Remboursement"],
    "Vidéo",
    "Téléconsultation remboursée : réalisée par vidéotransmission (le téléphone seul n’est admis que dans des situations dérogatoires), en respectant le parcours de soins (médecin traitant ou orienté par lui, sauf exceptions : moins de 16 ans, spécialistes en accès direct, absence de médecin traitant disponible), avec une connaissance préalable du patient (consultation présentielle dans les 12 mois, hors exceptions) ; plafond d’activité à distance (environ 20 % de l’activité). Le médecin juge la pertinence, prévoit une consultation présentielle si besoin, rédige un compte rendu, peut prescrire (ordonnance électronique). Projet de télémédecine : besoin identifié, acteurs, convention, outils sécurisés, formation, évaluation.",
    HAS, saisie=vrai_faux("V La vidéotransmission est la règle | Le téléphone seul est la règle", "V Une consultation présentielle est organisée si nécessaire | Une consultation présentielle n’est pas prévue", "F Une activité peut être réalisée à distance sans limite | Certaines situations exigent un examen présentiel", "F Le médecin ne peut pas prescrire en téléconsultation | Le médecin peut prescrire en téléconsultation")))
C(Carte("tlms-evaluation", "17-06", "methodologie", "Évaluation de la télémédecine", "multi", 3,
    "Dimensions de l’évaluation d’un projet de télémédecine ?",
    ["Impact médical"],
    ["Économie", "Usagers"],
    "Multidimensionnelle",
    "Évaluation (HAS, modèle MAST) : impact clinique et de santé publique (qualité des soins, morbidité, hospitalisations évitées), accès aux soins, organisation et pratiques professionnelles, aspects économiques (coût-efficacité, transports évités), satisfaction et acceptabilité des patients et des professionnels, sécurité (incidents, données), aspects éthiques et juridiques. Méthodes : indicateurs de suivi, études comparatives, essais randomisés quand c’est possible.",
    HAS, saisie=multiple("+Impact clinique", "+Efficience économique", "+Satisfaction des patients", "+Sécurité des données", "Nombre de connexions au site web", "Couleur de l’interface")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "tlms-actes": "edn-017-01-v58",
    "tlms-interet": "lot-017-02",
    "tlms-ethique": "lot-017-03",
    "tlms-cooperation": "lot-017-04",
    "tlms-projet": "lot-017-05",
    "tlms-evaluation": "lot-017-06"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("tlms-w-proj", "17-05", "methodologie", "Projet de télémédecine", "single", 6,
    "Téléconsultation : condition préalable à respecter ?",
    ["Consentement du patient"],
    ["Information", "Accord", "Traçabilité"],
    "Accord libre",
    "Télémédecine : consentement libre et éclairé du patient, authentification des professionnels, confidentialité et sécurité des données (hébergeur agréé), traçabilité dans le dossier, compte rendu.",
    CSP, saisie=unique("+Consentement du patient", "Accord de la CPAM", "Présence d’un infirmier", "Validation par l’ARS")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("tlm-m-def1", "017-01", "sante-publique", "Actes de télémédecine", "multiple", 4,
    "Actes de télémédecine ?",
    ["Téléconsultation", "Téléexpertise", "Télésurveillance", "Téléassistance"],
    ["Distance", "Numérique"],
    "Actes",
    "La télésanté regroupe la télémédecine (actes médicaux à distance) et le télésoin. Cinq actes de télémédecine : téléconsultation, téléexpertise (avis d’un professionnel sollicité par un autre), télésurveillance, téléassistance, régulation médicale. Services supports : dossier médical partagé, messagerie sécurisée.",
    CSP, saisie=multiple("+Téléconsultation", "+Téléexpertise", "+Télésurveillance", "+Téléassistance", "Télétravail", "Téléachat")))
C(Carte("tlm-m-def2", "017-01", "sante-publique", "Téléexpertise", "single", 4,
    "Téléexpertise : définition ?",
    ["Avis entre professionnels"],
    ["Sollicité", "Distance"],
    "Définition",
    "La téléexpertise est l’avis d’un professionnel médical sollicité à distance par un autre professionnel de santé.",
    CSP, saisie=unique("+Avis entre professionnels", "Consultation vidéo du patient", "Suivi de données à domicile", "Appel au SAMU")))
C(Carte("tlm-m-mo1", "017-05", "sante-publique", "Téléconsultation remboursée", "multiple", 5,
    "Téléconsultation remboursée : conditions ?",
    ["Parcours de soins respecté", "Médecin connaissant le patient", "Compte rendu rédigé"],
    ["Vidéo", "Pertinence"],
    "Conditions",
    "Téléconsultation remboursée : en respectant le parcours de soins (médecin traitant ou orientation, sauf exceptions : spécialistes en accès direct, moins de 16 ans, absence de médecin traitant disponible), avec un médecin ayant vu le patient dans les 12 mois sauf exceptions ; le médecin juge la pertinence, la fait en vidéo et rédige un compte rendu.",
    HAS, saisie=multiple("+Parcours de soins respecté", "+Médecin connaissant le patient", "+Compte rendu rédigé", "Appel téléphonique sans vidéo", "Prescription d’arrêt de 30 jours")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("tlms-r-int1", "017-02", "sante-publique", "Télésanté : intérêts et limites", "match", 4,
    "Associer situation et apport de la télésanté",
    ["Associer"],
    ["Distance", "Accès"],
    "Intérêts",
    "Accès aux soins dans les zones sous-denses, pour les patients à mobilité réduite, en établissements pour personnes âgées, en milieu carcéral ; télésurveillance de l’insuffisance cardiaque ; limite : absence d’examen physique complet.",
    HAS, saisie=appariement(("Insuffisance cardiaque", "Télésurveillance"), ("Zone sous-dense", "Téléconsultation"), ("Avis d’un dermatologue à distance", "Téléexpertise"), ("Limite principale", "Pas d’examen physique complet"))))
C(Carte("tlms-r-com1", "017-04", "sante-publique", "Communication à distance", "truefalse", 4,
    "Échanges à distance entre professionnels : vrai ou faux ?",
    ["Évaluer"],
    ["Sécurisée", "Coopération"],
    "Coopérations",
    "Messagerie sécurisée de santé pour échanger des données ; l’usage d’une messagerie grand public non sécurisée pour des données de santé est proscrit ; RCP en visioconférence ; protocoles de coopération pluriprofessionnels ; téléassistance : un professionnel (pharmacien, infirmier) auprès du patient.",
    CSP, saisie=vrai_faux("V Messagerie grand public proscrite pour les données de santé | Messagerie grand public autorisée pour les données de santé", "V RCP possible en visioconférence | RCP réservée au présentiel", "V Téléassistance : un professionnel aide auprès du patient | Téléassistance : le patient se connecte sans professionnel")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("tlms-o-eth1", "017-03", "methodologie", "Cadre de la télémédecine", "truefalse", 3,
    "Téléconsultation : pertinence et éthique, vrai ou faux ?",
    ["Évaluer"],
    ["Acte", "Distance"],
    "Éthique",
    "La télémédecine obéit aux mêmes règles que tout acte médical : consentement, secret, le médecin juge si la téléconsultation est adaptée (pertinence de l’acte à distance), lieu adapté, outils sécurisés, traçabilité dans le dossier du patient.",
    CSP, saisie=vrai_faux("V Mêmes règles que l’acte présentiel | Règles allégées à distance", "V Médecin juge la pertinence | Patient juge final de la pertinence", "V Traçabilité dans le dossier | Pas de trace dans le dossier")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("tlms-l-eva1", "017-06", "methodologie", "Évaluation de la télémédecine", "multiple", 4,
    "Télémédecine : dimensions à évaluer ?",
    ["Qualité des soins", "Accès aux soins", "Hospitalisations évitées"],
    ["Distance", "Impact"],
    "Dimensions",
    "L’évaluation de la télémédecine (modèle MAST) porte sur la qualité des soins, l’accès aux soins, la satisfaction, l’impact médico-économique (hospitalisations évitées, transports) et l’impact de santé publique ; elle repose sur des essais randomisés quand c’est possible.",
    HAS, saisie=multiple("+Qualité des soins", "+Accès aux soins", "+Hospitalisations évitées", "Chiffre d’affaires du prestataire", "Nombre de brevets")))
C(Carte("tlms-l-eva2", "017-06", "methodologie", "Modèle d’évaluation", "unique", 4,
    "Évaluation multidimensionnelle de la télémédecine : modèle ?",
    ["MAST"],
    ["Distance", "Impact"],
    "Modèle",
    "Le modèle MAST (Model for ASsessment of Telemedicine) évalue la télémédecine selon plusieurs domaines : problème de santé, sécurité, efficacité clinique, perspective du patient, aspects économiques, organisationnels et socioculturels.",
    HAS, saisie=unique("+MAST", "PRISMA", "CONSORT", "GRADE")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("tlms-x2-int1", "017-02", "sante-publique", "Intérêt de la télésanté", "multiple", 2,
    "Situations où la télésanté est particulièrement utile ?",
    ["Milieu carcéral", "Télé-AVC pour la thrombolyse", "EHPAD"],
    ["Distance", "Numérique"],
    "Accès",
    "Intérêt : accès aux soins pour les patients à mobilité réduite, en établissement pour personnes âgées, en milieu carcéral, dans les déserts médicaux ; neurologie pour la thrombolyse de l’AVC (télé-AVC) ; prévention des hospitalisations ; coordination des professionnels.",
    HAS, saisie=multiple("+Milieu carcéral", "+Télé-AVC pour la thrombolyse", "+EHPAD", "Examen physique complet", "Chirurgie à distance")))

# --- couverture 2026-12 (vague 31) ---

# --- couverture 2026-12 (vague 36) ---
C(Carte("tlms-d3-mt1", "017-05", "prises-en-charge", "Téléconsultation remboursée : exceptions", "multiple", 3,
    "Téléconsultation remboursée sans médecin traitant : exceptions ?",
    ["Spécialistes en accès direct", "Absence de médecin traitant disponible", "Patient de moins de 16 ans"],
    ["Télémédecine", "Remboursement"],
    "Exceptions",
    "Téléconsultation : le médecin juge la pertinence, consentement du patient, vidéotransmission ; remboursée si respect du parcours de soins, avec un médecin ayant vu le patient dans les 12 mois sauf exceptions : spécialistes en accès direct, patients de moins de 16 ans, absence de médecin traitant disponible, urgence ; ordonnance électronique possible.",
    CSP, saisie=multiple("+Spécialistes en accès direct", "+Absence de médecin traitant disponible", "+Patient de moins de 16 ans", "Demande de l’employeur", "Simple convenance du patient de 40 ans")))
C(Carte("tlms-d3-actes1", "017-01", "sante-publique", "Télémédecine : cinq actes", "multiple", 2,
    "Télémédecine (CSP) : actes réglementaires ?",
    ["Télésurveillance", "Téléassistance", "Régulation médicale"],
    ["Distance", "Numérique"],
    "Actes",
    "La télésanté regroupe la télémédecine (actes médicaux à distance) et le télésoin ; cinq actes de télémédecine : téléconsultation, téléexpertise (avis d’un professionnel médical sollicité à distance par un autre), télésurveillance, téléassistance, régulation médicale ; la santé numérique englobe l’ensemble des pratiques de soins à distance utilisant le numérique (dossier médical partagé).",
    HAS, saisie=multiple("+Télésurveillance", "+Téléassistance", "+Régulation médicale", "Télésoin", "Téléphone personnel")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("tlms-e3-int1", "017-02", "sante-publique", "Télésanté : intérêts", "multiple", 1,
    "Télésanté : intérêts pour les pratiques ?",
    ["Accès aux soins en zone sous-dotée", "Moins de déplacements", "Accès à l’expertise"],
    ["Distance", "Numérique"],
    "Intérêts",
    "Télésanté (télémédecine et télésoin) : améliorer l’accès aux soins (déserts médicaux, EHPAD, milieu carcéral, patients à mobilité réduite), réduire les déplacements et délais, faciliter le suivi des maladies chroniques (télésurveillance), l’accès à l’expertise (téléexpertise), la coordination ; limites : absence d’examen physique, fracture numérique.",
    HAS, saisie=multiple("+Accès aux soins en zone sous-dotée", "+Moins de déplacements", "+Accès à l’expertise", "Examen physique complet à distance", "Suppression de l’examen clinique")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("tlms-j3-def1", "017-01", "sante-publique", "Télésanté : définitions", "match", 2,
    "Associer chaque acte de télémédecine à sa définition",
    ["Appariement"],
    ["Écran", "Numérique"],
    "Télémédecine",
    "La télésanté regroupe la télémédecine (cinq actes, décret de 2010 : téléconsultation, téléexpertise, télésurveillance, téléassistance, régulation) et le télésoin (actes des pharmaciens, paramédicaux) ; la santé numérique englobe l’ensemble des pratiques de soins à distance utilisant le numérique, avec des services supports (dossier médical partagé, messagerie sécurisée).",
    CSP, saisie=appariement(("Téléexpertise", "Avis d’un médecin sollicité à distance par un professionnel"), ("Téléassistance", "Aide à distance pendant un acte"), ("Télésurveillance", "Interprétation à distance de données de suivi"), ("Téléconsultation", "Consultation à distance avec le patient"))))

# --- couverture 2026-12 (vague 43) ---
C(Carte("tlms-k3-eval1", "017-06", "sante-publique", "Télémédecine : évaluation", "truefalse", 3,
    "Évaluation de la télémédecine : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Distance", "Évaluation"],
    "MAST",
    "Le modèle MAST (Model for ASsessment of Telemedicine) évalue la télémédecine selon plusieurs domaines : problème de santé, sécurité, efficacité clinique, perspective du patient, aspects économiques (coût-efficacité), organisationnels (pratiques professionnelles), socioculturels, éthiques et juridiques ; elle repose sur des essais randomisés quand c’est possible et porte sur la qualité des soins, l’impact médico-économique et l’impact de santé publique.",
    HAS, saisie=vrai_faux("V Modèle MAST multidomaine | Modèle MAST limité au coût", "V Essais randomisés quand possible | Essais randomisés inadaptés par principe", "F Perspective du patient exclue | Perspective du patient incluse")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-017-01", "017-04", "sante-publique", "Télémédecine", "unique", 4,
    "Réponse téléphonique du médecin du SAMU : quel acte de télémédecine ?",
    ["Régulation médicale"],
    ["Appel au 15", "Orientation du patient"],
    "Santé publique",
    "C’est l’un des cinq actes de télémédecine.",
    ("Collège universitaire des enseignants de santé publique · Référentiel, item 17 Télémédecine", "https://www.cuesp.fr"), saisie=unique("+Régulation médicale", "Formation à distance", "Télésurveillance", "Téléassistance")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-017-02", "017-03", "sante-publique", "Télémédecine", "unique", 5,
    "Téléconsultation d’un patient inconnu : que vérifier en premier ?",
    ["Son identité"],
    ["Identité nationale de santé", "Avant tout échange médical"],
    "Santé publique",
    "Sans identification sûre, pas de prescription.",
    ("HAS · Qualité et sécurité des actes de téléconsultation et de téléexpertise, fiche mémo (2019)", "https://www.has-sante.fr"), saisie=unique("+Son identité", "Son débit internet", "Son tiers payant", "Son employeur")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-017-03", "017-05", "sante-publique", "Télémédecine", "unique", 7,
    "Avis demandé à un confrère à distance, sans le patient : quel acte ?",
    ["Téléexpertise"],
    ["Dossier et images transmis", "Messagerie sécurisée"],
    "Santé publique",
    "Les deux médecins sont rémunérés.",
    ("HAS · Qualité et sécurité des actes de téléconsultation et de téléexpertise, fiche mémo (2019)", "https://www.has-sante.fr"), saisie=unique("+Téléexpertise", "Téléconsultation", "Télésurveillance", "Régulation médicale")))
C(Carte("v70-017-04", "017-05", "sante-publique", "Télémédecine", "unique", 7,
    "Suivi à distance des constantes d’un insuffisant cardiaque : quel acte ?",
    ["Télésurveillance"],
    ["Poids quotidien, alertes", "Remboursée depuis 2023"],
    "Santé publique",
    "Diabète, prothèses rythmiques aussi.",
    ("HAS · Qualité et sécurité des actes de téléconsultation et de téléexpertise, fiche mémo (2019)", "https://www.has-sante.fr"), saisie=unique("+Télésurveillance", "Téléexpertise", "Téléconsultation", "Téléassistance")))
C(Carte("v71-017-01", "017-04", "sante-publique", "Au bout du 15", "unique", 1,
    "Parmi les cinq actes de télémédecine, lequel se pratique au 15 ?",
    ["Régulation médicale"],
    ["Appel enregistré", "Décision d’envoi du SMUR"],
    "Acte",
    "Les appels sont enregistrés.",
    ("Collège universitaire des enseignants de santé publique · Référentiel, item 17 Télémédecine", "https://www.cuesp.fr"), saisie=unique("+Régulation médicale", "Téléexpertise", "Télésurveillance", "Téléassistance")))
C(Carte("v71-017-02", "017-05", "prises-en-charge", "Avant d’allumer la caméra", "unique", 1,
    "Consulter à distance par vidéo : que faut-il obtenir avant de commencer ?",
    ["Consentement du patient"],
    ["Libre et éclairé", "Recours au présentiel possible"],
    "Préalable",
    "Il est libre et éclairé, comme en présentiel.",
    ("HAS · Qualité et sécurité des actes de téléconsultation et de téléexpertise, fiche mémo (2019)", "https://www.has-sante.fr"), saisie=unique("+Consentement du patient", "Accord du conseil de l’Ordre", "Avance des frais", "Présence d’un infirmier")))
C(Carte("v71-017-03", "017-05", "prises-en-charge", "Une photo envoyée au dermatologue", "unique", 1,
    "Généraliste qui adresse un cliché de lésion à un spécialiste : comment nommer cet acte ?",
    ["Téléexpertise"],
    ["Deux professionnels", "Messagerie sécurisée"],
    "Acte",
    "Le patient peut ne pas être présent.",
    ("HAS · Qualité et sécurité des actes de téléconsultation et de téléexpertise, fiche mémo (2019)", "https://www.has-sante.fr"), saisie=unique("+Téléexpertise", "Téléconsultation", "Télésurveillance", "Téléassistance")))
C(Carte("v71-017-04", "017-05", "prises-en-charge", "La balance connectée", "unique", 1,
    "Poids quotidien d’un cardiaque transmis à l’équipe avec alertes : quel acte ?",
    ["Télésurveillance"],
    ["Données interprétées par un médecin", "Dispositif agréé"],
    "Acte",
    "Un professionnel interprète les données recueillies au domicile.",
    ("HAS · Qualité et sécurité des actes de téléconsultation et de téléexpertise, fiche mémo (2019)", "https://www.has-sante.fr"), saisie=unique("+Télésurveillance", "Téléexpertise", "Téléconsultation", "Télésoin")))
C(Carte("v71-017-05", "017-03", "sante-publique", "Avant de commencer l’appel", "unique", 5,
    "Consultation vidéo : par quelle vérification commencer ?",
    ["Son identité"],
    ["Pièce montrée à la caméra", "Consentement ensuite"],
    "Vérification",
    "On note aussi l’adresse, utile en cas d’urgence.",
    ("HAS · Qualité et sécurité des actes de téléconsultation et de téléexpertise, fiche mémo (2019)", "https://www.has-sante.fr"), saisie=unique("+Son identité", "Sa fibre optique", "Sa profession", "Sa mutuelle")))
