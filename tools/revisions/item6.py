"""Item 6 · L’organisation de l’exercice clinique et les méthodes qui permettent de sécuriser le parcours du patient."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

HAS = ("HAS · Outils de sécurisation et d’autoévaluation des soins : RMM, check-list, RCP, protocoles pluriprofessionnels", "https://www.has-sante.fr")
SAMU = ("SAMU-Urgences de France · Organisation de la régulation médicale et de l’aide médicale urgente", "https://www.samu-urgences-de-france.fr")

LOT = Lot(items=[6], theme={6: "prevention"}, icone={6: "shield"}, etiquette={6: "Sécuriser le parcours du patient"})
C = LOT.cartes.append

C(Carte("secp-equipe", "6-01", "methodologie", "Travail en équipe pluriprofessionnelle", "single", 2,
    "Définition du travail en équipe pluriprofessionnelle ?",
    ["Professionnels différents autour d’objectifs communs"],
    ["Coordination", "Partage"],
    "Projet partagé",
    "Le travail en équipe pluriprofessionnelle réunit des professionnels de métiers différents (médecins, infirmiers, pharmaciens, kinésithérapeutes, travailleurs sociaux…) qui partagent des objectifs communs pour un patient ou une population, coordonnent leurs actions, communiquent et partagent l’information (dossier partagé), avec une répartition claire des rôles. Il améliore la qualité et la sécurité des soins ; les défauts de communication sont une cause majeure d’événements indésirables.",
    HAS, saisie=unique("+Métiers différents, objectifs communs", "Médecins d’une même spécialité", "Interventions juxtaposées", "Hiérarchie stricte sans échange")))
C(Carte("secp-dispositifs", "6-02", "sante-publique", "Dispositifs du travail en équipe", "multi", 2,
    "Dispositifs favorisant le travail en équipe pluriprofessionnelle en ville ?",
    ["Maison de santé pluriprofessionnelle"],
    ["Échelle territoriale", "Protocoles"],
    "Exercice coordonné",
    "Dispositifs : maisons de santé pluriprofessionnelles et centres de santé, communautés professionnelles territoriales de santé (CPTS), équipes de soins primaires, dispositifs d’appui à la coordination (DAC) pour les situations complexes, protocoles de coopération et protocoles pluriprofessionnels, réunions de concertation, dossier médical partagé et messagerie sécurisée, pratique avancée infirmière, assistants médicaux. À l’hôpital : transmissions, staffs, RCP, RMM, check-lists.",
    HAS, saisie=multiple("+Maison de santé pluriprofessionnelle", "+CPTS", "+Dispositif d’appui à la coordination", "+Messagerie sécurisée de santé", "Exercice isolé sans transmission", "Fax non sécurisé")))
C(Carte("secp-parcours", "6-03", "sante-publique", "Parcours de soins", "truefalse", 1,
    "Vrai ou faux sur le parcours de soins ?",
    ["Coordonné par le médecin traitant"],
    ["Ville-hôpital", "Médico-social"],
    "Coordination",
    "Le parcours de soins désigne la prise en charge globale et coordonnée d’un patient dans le temps et entre les acteurs (ville, hôpital, médico-social, social), au bon moment et au bon endroit. Le parcours de soins coordonnés (2004) repose sur le médecin traitant, qui oriente vers les spécialistes (majoration du ticket modérateur en dehors du parcours, sauf accès direct autorisé). Les parcours de santé incluent la prévention et l’accompagnement social. Points de rupture à risque : entrée et sortie d’hospitalisation, transitions entre structures.",
    HAS, saisie=vrai_faux("V Le médecin traitant coordonne le parcours | Le spécialiste d’organe coordonne le parcours", "V Les sorties d’hospitalisation sont des points de rupture | Les sorties d’hospitalisation sont sans risque de rupture", "F Le parcours ne concerne que l’hôpital | Le parcours inclut la ville et l’hôpital", "F Consulter hors parcours ne modifie pas le remboursement | Consulter hors parcours réduit le remboursement")))
C(Carte("secp-protocoles", "6-04", "methodologie", "Protocoles pluriprofessionnels", "multi", 3,
    "Objectifs des protocoles pluriprofessionnels ?",
    ["Harmoniser les pratiques"],
    ["Répartition", "Sécurité"],
    "Uniformité",
    "Un protocole pluriprofessionnel est un document élaboré par une équipe pluriprofessionnelle, qui décrit, pour une situation fréquente ou à risque (suivi d’un patient sous AVK, plaie chronique, insuffisance cardiaque), la conduite à tenir et la répartition des tâches entre professionnels, à partir des recommandations, adaptée au contexte local. Objectifs : harmoniser les pratiques, clarifier les rôles, sécuriser la prise en charge, améliorer la coordination. Les protocoles de coopération permettent en plus des transferts d’actes encadrés.",
    HAS, saisie=multiple("+Harmoniser les pratiques", "+Clarifier les rôles", "+Sécuriser la prise en charge", "+S’appuyer sur les recommandations", "Remplacer le jugement clinique", "Augmenter la durée d’hospitalisation")))
C(Carte("secp-rcp", "6-05", "methodologie", "Réunions de concertation pluridisciplinaire", "truefalse", 1,
    "Vrai ou faux sur la réunion de concertation pluridisciplinaire en cancérologie ?",
    ["Obligatoire pour tout patient atteint de cancer"],
    ["Quorum", "Programme personnalisé"],
    "Plan cancer",
    "La RCP réunit au moins trois médecins de spécialités différentes pour discuter du diagnostic et de la stratégie thérapeutique d’un patient, à partir des référentiels. En cancérologie, elle est obligatoire pour tout nouveau patient (plan cancer) ; l’avis est tracé dans le dossier et le patient en est informé lors de la consultation d’annonce (programme personnalisé de soins). Elle existe aussi dans d’autres domaines (maladies rares, infections ostéo-articulaires, endocardites). Le médecin traitant peut y participer.",
    HAS, saisie=vrai_faux("V Elle est obligatoire pour tout nouveau cancer | Elle est réservée aux cancers métastatiques", "V L’avis est tracé dans le dossier | L’avis n’est pas tracé", "F Elle se tient sans quorum | Elle exige un quorum", "F Le patient n’est pas informé de l’avis | Le patient est informé de l’avis")))
C(Carte("secp-checklist", "6-06", "methodologie", "Listes de vérification", "single", 2,
    "Objectif principal de la check-list « sécurité du patient au bloc opératoire » ?",
    ["Prévenir les erreurs évitables"],
    ["Trois temps", "Équipe"],
    "Barrière",
    "Une liste de vérification (check-list) est un outil de sécurité qui énumère des points critiques à vérifier de façon systématique et croisée par l’équipe à des moments clés, pour prévenir les erreurs évitables (erreur de patient, de côté, de procédure, oubli). Check-list au bloc opératoire (OMS, HAS, obligatoire depuis 2010) : avant l’induction anesthésique, avant l’incision (pause), avant la sortie de salle. Elle améliore aussi la communication. D’autres existent (endoscopie, radiologie interventionnelle, pose de cathéter central).",
    HAS, saisie=unique("+Prévenir les erreurs évitables", "Satisfaction du patient", "Facturer les actes", "Remplacer le dossier médical")))
C(Carte("secp-rmm", "6-07", "methodologie", "Revues de morbi-mortalité", "truefalse", 2,
    "Vrai ou faux sur la revue de morbi-mortalité ?",
    ["Analyse collective, systémique et non punitive"],
    ["Causes profondes", "Actions"],
    "Non punitive",
    "La revue de morbi-mortalité (RMM) est une analyse collective, rétrospective et systémique de cas marqués par un décès, une complication ou un événement qui aurait pu causer un dommage, afin de rechercher les causes (méthode ALARM : facteurs liés au patient, aux tâches, aux individus, à l’équipe, à l’environnement, à l’organisation) et de mettre en œuvre et suivre des actions d’amélioration. Elle est non punitive (recherche de causes et non de coupables) et participe à l’évaluation des pratiques et à la certification.",
    HAS, saisie=vrai_faux("V Elle recherche les causes profondes | Elle s’arrête aux causes immédiates", "V Elle débouche sur des actions d’amélioration suivies | Elle ne débouche pas sur des actions", "F Elle vise à sanctionner le professionnel en cause | Elle n’a pas de visée de sanction", "F Elle ne concerne que les décès | Elle concerne aussi la morbidité")))
C(Carte("secp-urgences", "6-08", "prises-en-charge", "Organisation des urgences et régulation", "order", 2,
    "Ordonnez la gestion d’un appel au SAMU-centre 15.",
    ["Réception par l’assistant de régulation médicale"],
    ["Régulation", "SMUR"],
    "Régulation médicale",
    "Organisation : le SAMU (centre 15) assure la régulation médicale des appels d’urgence ; le SMUR (équipe médicale mobile) intervient sur place ; les structures des urgences accueillent les patients ; les filières spécialisées (unités neurovasculaires, centres de traumatologie, cardiologie interventionnelle) sont mobilisées directement. Gestion d’un appel : réception par l’assistant de régulation médicale (localisation, identité, motif), régulation par le médecin régulateur (interrogatoire, niveau de gravité), décision (conseil médical, médecin généraliste, ambulance, pompiers, envoi d’un SMUR), suivi jusqu’à l’orientation vers la structure adaptée.",
    SAMU, saisie=ordre("Réception par l’assistant de régulation médicale", "Évaluation par le médecin régulateur", "Décision et envoi du moyen adapté", "Suivi et orientation vers la structure adaptée")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "secp-equipe": "edn-006-01-v58",
    "secp-parcours": "edn-006-03-v58",
    "secp-dispositifs": "lot-006-02",
    "secp-protocoles": "lot-006-04",
    "secp-rcp": "lot-006-05",
    "secp-checklist": "lot-006-06",
    "secp-rmm": "lot-006-07",
    "secp-urgences": "lot-006-08"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 19) ---
C(Carte("secp-i-urg1", "006-08", "sante-publique", "Organisation des urgences", "match", 3,
    "Urgences, structure et rôle : appariez.",
    ["Appariement"],
    ["Appel", "Centre 15"],
    "Urgences",
    "SAMU (centre 15) : assure la régulation médicale des appels d’urgence et décide de la réponse. SMUR : équipe médicale mobile qui intervient sur place. Structures des urgences : accueillent les patients. Filières spécialisées : AVC (UNV), coronaires, traumatologie.",
    SAMU, saisie=appariement(("SAMU", "Régulation médicale"), ("SMUR", "Équipe mobile sur place"), ("Structure des urgences", "Accueil des patients"), ("Unité neurovasculaire", "Filière AVC"))))
C(Carte("secp-i-eq1", "006-01", "methodologie", "Travail en équipe pluriprofessionnelle", "truefalse", 3,
    "Travail en équipe pluriprofessionnelle : vrai ou faux ?",
    ["Évaluer"],
    ["Coordination", "Information"],
    "Équipe",
    "Des professionnels de métiers différents (médecins, infirmiers, travailleurs sociaux…) partagent l’information (dossier partagé), coordonnent leurs actions autour d’objectifs communs avec une répartition claire des rôles ; les défauts de communication sont une cause majeure d’événements indésirables.",
    HAS, saisie=vrai_faux("V Répartition claire des rôles | Rôles volontairement flous", "V Défaut de communication à risque | Communication sans effet sur la sécurité", "V Travailleurs sociaux inclus | Médecins exclusifs")))
C(Carte("secp-i-eq2", "006-01", "methodologie", "Événements indésirables et équipe", "unique", 3,
    "Cause majeure d’événements indésirables liés au travail en équipe ?",
    ["Défaut de communication"],
    ["Transmission", "Sécurité"],
    "Risque",
    "Les défauts de communication (transmissions incomplètes, absence de dossier partagé, rôles flous) sont une cause majeure d’événements indésirables associés aux soins ; outils : SAED, check-lists, briefings.",
    HAS, saisie=unique("+Défaut de communication", "Excès de personnel", "Locaux trop grands", "Matériel trop récent")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("secp-l-chk1", "006-06", "prises-en-charge", "Check-list au bloc", "truefalse", 3,
    "Check-list « sécurité du patient au bloc » : vrai ou faux ?",
    ["Évaluer"],
    ["Bloc", "Équipe"],
    "Principes",
    "Une liste de vérification est un outil de sécurité qui énumère des points critiques à vérifier de façon systématique et croisée par l’équipe à des moments clés. La check-list au bloc opératoire (HAS, inspirée de l’OMS) est obligatoire depuis 2010 ; d’autres existent (pose de cathéter central, endoscopie).",
    HAS, saisie=vrai_faux("V Vérification croisée par l’équipe | Remplie par le chirurgien en fin d’intervention", "V Exigée depuis 2010 | Facultative au bloc", "V Existe aussi pour la pose de cathéter central | Réservée au bloc opératoire")))
C(Carte("secp-l-chk2", "006-06", "prises-en-charge", "Temps de la check-list", "order", 3,
    "Check-list au bloc : temps successifs ?",
    ["Avant l’induction", "Avant l’incision", "Avant la sortie de salle"],
    ["Bloc", "Équipe"],
    "Temps",
    "La check-list HAS comporte trois temps : avant l’induction anesthésique (identité, site, allergie), avant l’incision (« time-out », antibioprophylaxie), avant la sortie de salle (comptes, étiquetage, prescriptions postopératoires).",
    HAS, saisie=ordre("Avant l’induction", "Avant l’incision", "Avant la sortie de salle")))
C(Carte("secp-l-eq1", "006-02", "prises-en-charge", "Dispositifs du travail en équipe", "match", 3,
    "Dispositif et définition : appariez.",
    ["Appariement"],
    ["Coordination", "Ville"],
    "Dispositifs",
    "CPTS : communautés professionnelles territoriales de santé, à l’échelle d’un territoire. ESP : équipes de soins primaires autour du médecin généraliste. Protocoles de coopération : délégation d’actes entre professionnels. Pratique avancée infirmière : suivi de patients chroniques. DAC : appui pour les situations complexes.",
    HAS, saisie=appariement(("CPTS", "Échelle d’un territoire"), ("Protocole de coopération", "Délégation d’actes"), ("Dispositif d’appui à la coordination", "Situations complexes"), ("Équipe de soins primaires", "Autour du généraliste"))))
C(Carte("secp-l-rcp1", "006-05", "prises-en-charge", "RCP : principes", "truefalse", 3,
    "RCP : composition et champ, vrai ou faux ?",
    ["Évaluer"],
    ["Cancer", "Concertation"],
    "Principes",
    "La RCP réunit au moins trois médecins de spécialités différentes pour discuter du diagnostic et de la stratégie thérapeutique d’un patient ; le patient en est informé lors de la consultation d’annonce et reçoit un programme personnalisé de soins. Le médecin traitant peut y participer. Elle existe aussi hors cancer (infections ostéo-articulaires).",
    HAS, saisie=vrai_faux("V Au moins trois spécialités | Au moins deux spécialités", "V Le médecin traitant peut participer | Le médecin traitant en est exclu", "V Existe hors cancer | Limitée au cancer")))
C(Carte("secp-l-rcp2", "006-05", "prises-en-charge", "Suite de la RCP", "unique", 3,
    "Après la RCP : document remis au patient ?",
    ["Programme personnalisé de soins"],
    ["Cancer", "Annonce"],
    "Document",
    "La proposition de la RCP est présentée au patient lors de la consultation d’annonce ; elle aboutit au programme personnalisé de soins (PPS), remis au patient et transmis au médecin traitant.",
    HAS, saisie=unique("+Programme personnalisé de soins", "Directives anticipées", "Plan d’accompagnement personnalisé scolaire", "Lettre de liaison de sortie")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("secp-a-par1", "006-03", "sante-publique", "Parcours de soins", "truefalse", 2,
    "Médecin traitant et parcours coordonné : vrai ou faux ?",
    ["Évaluer"],
    ["Traitant", "Remboursement"],
    "Parcours",
    "Le parcours de soins coordonnés passe par le médecin traitant, sauf accès direct autorisé (gynécologue, ophtalmologue, psychiatre jeune) ; hors parcours, le ticket modérateur est majoré. Le parcours de santé inclut aussi la prévention et le médico-social.",
    HAS, saisie=vrai_faux("V Hors parcours, remboursement minoré | Hors parcours, remboursement identique", "V Accès direct à l’ophtalmologue autorisé | Accès direct au cardiologue autorisé", "V Le parcours de santé inclut la prévention | Le parcours de santé laisse la prévention de côté")))
C(Carte("secp-a-rmm1", "006-07", "methodologie", "RMM", "multiple", 2,
    "Revue de morbi-mortalité : caractéristiques ?",
    ["Analyse collective et rétrospective", "Non culpabilisante", "Actions d’amélioration suivies"],
    ["Événement", "Équipe"],
    "Principes",
    "La RMM analyse de façon collective, rétrospective et non culpabilisante un décès, une complication ou un événement qui aurait pu causer un dommage, par une méthode (ALARM : facteurs liés au patient, aux tâches, à l’équipe, à l’organisation), pour mettre en œuvre et suivre des actions ; elle participe à l’évaluation des pratiques.",
    HAS, saisie=multiple("+Analyse collective et rétrospective", "+Non culpabilisante", "+Actions d’amélioration suivies", "Recherche d’un responsable", "Réservée aux décès")))
C(Carte("secp-a-pro1", "006-04", "sante-publique", "Protocole pluriprofessionnel", "multiple", 3,
    "Protocole pluriprofessionnel : caractéristiques ?",
    ["Élaboré par l’équipe", "Adapté au contexte local", "Situation fréquente"],
    ["Coordination", "Soins primaires"],
    "Définition",
    "Un protocole pluriprofessionnel est élaboré par une équipe pluriprofessionnelle (maison de santé), adapté au contexte local, pour une situation fréquente (plaie chronique, AVK) ; il précise la répartition des tâches. Les protocoles de coopération permettent en plus des transferts d’actes encadrés.",
    HAS, saisie=multiple("+Élaboré par l’équipe", "+Adapté au contexte local", "+Situation fréquente", "Imposé par l’ARS", "Valable pour une maladie rare")))
C(Carte("secp-a-pro2", "006-04", "sante-publique", "Protocole de coopération", "unique", 3,
    "Transfert d’actes entre professionnels : cadre ?",
    ["Protocole de coopération"],
    ["Délégation", "Encadré"],
    "Partage",
    "Le protocole pluriprofessionnel organise la répartition des tâches sans transfert d’actes ; le protocole de coopération autorise des transferts d’actes ou d’activités encadrés (dérogation).",
    HAS, saisie=unique("+Protocole de coopération", "Protocole pluriprofessionnel", "Charte de fonctionnement", "Dossier médical partagé")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("secp-e3-prot1", "006-04", "methodologie", "Protocole de coopération", "truefalse", 2,
    "Protocoles pluriprofessionnels : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Équipe", "Soins primaires"],
    "Protocoles",
    "Protocoles pluriprofessionnels de soins de premier recours : élaborés par l’équipe (maison de santé), adaptés à la pratique locale, pour harmoniser les pratiques et clarifier les rôles ; protocole de coopération (article 51) : transfert d’actes ou de dérogations entre professionnels, autorisé et encadré.",
    HAS, saisie=vrai_faux("V Élaborés par l’équipe locale | Imposés par l’Assurance maladie", "V Harmonisent les pratiques | Remplacent la décision médicale", "F Sans cadre pour le transfert d’actes | Transfert d’actes encadré")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-006-01", "006-08", "sante-publique", "Organisation des urgences", "unique", 7,
    "Quel professionnel décroche en premier au 15 ?",
    ["Assistant de régulation médicale"],
    ["Localisation, motif", "Puis transfert au médecin"],
    "Acteur",
    "Appel enregistré.",
    ("SAMU-Urgences de France · Organisation de la régulation médicale et de l’aide médicale urgente", "https://www.samu-urgences-de-france.fr"), saisie=unique("+Assistant de régulation médicale", "Médecin régulateur", "Infirmier du SMUR", "Pompier")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-006-02", "006-02", "sante-publique", "Travail en équipe", "unique", 7,
    "Transmettre une situation urgente entre soignants : quel outil structuré ?",
    ["SAED"],
    ["Situation, antécédents, évaluation, demande", "HAS"],
    "Santé publique",
    "SBAR en anglais.",
    ("HAS · Outils de sécurisation et d’autoévaluation des soins : RMM, check-list, RCP, protocoles pluriprofessionnels", "https://www.has-sante.fr"), saisie=unique("+SAED", "PICO", "SOAP", "CAGE")))
C(Carte("v70-006-03", "006-06", "sante-publique", "Check-list", "unique", 7,
    "Check-list au bloc : combien de temps de vérification ?",
    ["3"],
    ["Avant induction, avant incision, avant sortie", "Coordonnateur désigné"],
    "Nombre",
    "OMS puis HAS.",
    ("HAS · Outils de sécurisation et d’autoévaluation des soins : RMM, check-list, RCP, protocoles pluriprofessionnels", "https://www.has-sante.fr"), saisie=unique("+3", "1", "6", "10")))
C(Carte("v71-006-01", "006-05", "sante-publique", "Document partagé", "unique", 3,
    "Dates des cures, coordonnées de l’équipe, soins de support : quel document ?",
    ["Programme personnalisé de soins"],
    ["Après la RCP", "Consultation d’annonce"],
    "Document",
    "Il est remis au patient et adressé au médecin traitant.",
    ("HAS · Outils de sécurisation et d’autoévaluation des soins : RMM, check-list, RCP, protocoles pluriprofessionnels", "https://www.has-sante.fr"), saisie=unique("+Programme personnalisé de soins", "Dossier de l’assurance", "Projet d’accueil individualisé", "Dossier de soins infirmiers")))
C(Carte("v71-006-02", "006-06", "sante-publique", "Pause avant l’incision", "unique", 3,
    "Avant l’incision, à quoi sert l’arrêt de toute l’équipe ?",
    ["Prévenir les erreurs évitables"],
    ["Identité, côté, antibioprophylaxie", "Trois temps"],
    "But",
    "Elle a diminué la mortalité opératoire dans l’étude de l’OMS.",
    ("HAS · Outils de sécurisation et d’autoévaluation des soins : RMM, check-list, RCP, protocoles pluriprofessionnels", "https://www.has-sante.fr"), saisie=unique("+Prévenir les erreurs évitables", "Gagner du temps", "Former les étudiants", "Facturer l’acte")))
C(Carte("v71-006-03", "006-06", "sante-publique", "Trois pauses au bloc", "unique", 1,
    "Liste de contrôle de la HAS au bloc : combien de temps de pause ?",
    ["3"],
    ["Induction, incision, sortie", "Vérification croisée"],
    "Nombre",
    "Avant l’induction, avant l’incision et avant la sortie de salle.",
    ("HAS · Outils de sécurisation et d’autoévaluation des soins : RMM, check-list, RCP, protocoles pluriprofessionnels", "https://www.has-sante.fr"), saisie=unique("+3", "1", "5", "10")))
C(Carte("v71-006-04", "006-05", "sante-publique", "Trois regards minimum", "unique", 2,
    "RCP de cancérologie : combien de spécialités différentes au moins ?",
    ["Au moins trois spécialités"],
    ["Quorum", "Fiche"],
    "Composition",
    "L’avis est tracé dans le dossier et présenté au patient.",
    ("HAS · Outils de sécurisation et d’autoévaluation des soins : RMM, check-list, RCP, protocoles pluriprofessionnels", "https://www.has-sante.fr"), saisie=unique("+Au moins trois spécialités", "Au moins six spécialités", "Une seule spécialité", "Au moins dix spécialités")))
C(Carte("v71-006-05", "006-05", "sante-publique", "Pas seulement le cancer", "unique", 2,
    "RCP : qui, en dehors de l’hôpital, peut y prendre part ?",
    ["Le médecin traitant peut participer"],
    ["Visioconférence", "Connaissance du patient"],
    "Médecin de ville",
    "Ces réunions existent aussi hors cancer.",
    ("HAS · Outils de sécurisation et d’autoévaluation des soins : RMM, check-list, RCP, protocoles pluriprofessionnels", "https://www.has-sante.fr"), saisie=unique("+Le médecin traitant peut participer", "Le conjoint peut voter", "Le pharmacien d’industrie peut voter", "L’assureur peut assister")))
C(Carte("v71-006-06", "006-05", "sante-publique", "Pas à deux dans un couloir", "unique", 2,
    "Réunion de concertation pluridisciplinaire en cancérologie : quelle condition de validité ?",
    ["Un quorum"],
    ["≥ 3 spécialités", "Avis tracé"],
    "Condition",
    "L’avis est consigné dans le dossier et expliqué au patient.",
    ("HAS · Outils de sécurisation et d’autoévaluation des soins : RMM, check-list, RCP, protocoles pluriprofessionnels", "https://www.has-sante.fr"), saisie=unique("+Un quorum", "Un notaire", "Un vote du patient", "Un délai de deux mois")))
