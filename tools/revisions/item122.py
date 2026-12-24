"""Item 122 · Principales techniques de rééducation et de réadaptation."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

COFEMER = ("Collège français des enseignants universitaires de médecine physique et de réadaptation · Référentiel, item 122", "https://www.cofemer.fr")
AMELI = ("Assurance maladie · Prescription des actes de masso-kinésithérapie et d’orthophonie", "https://www.ameli.fr")

LOT = Lot(items=[122], theme={122: "rhumato"}, icone={122: "motor"}, etiquette={122: "Rééducation et réadaptation"})
C = LOT.cartes.append

C(Carte("reed-medecin", "122-01", "prises-en-charge", "Rôle du médecin dans la rééducation", "truefalse", 2,
    "Vrai ou faux sur le rôle du médecin prescripteur de rééducation ?",
    ["Pose l’indication et coordonne"],
    ["Prescription", "Réévaluation"],
    "Indication",
    "Tout médecin, et notamment le médecin traitant, pose l’indication de la rééducation, rédige la prescription (diagnostic, objectifs, éventuelles contre-indications ou précautions), coordonne les intervenants, réévalue les résultats et décide de la poursuite ou de l’arrêt. Il adresse au médecin de médecine physique et de réadaptation les situations complexes.",
    COFEMER, saisie=vrai_faux("V Il pose l’indication de la rééducation", "V Il réévalue les résultats | Il ne réévalue pas les résultats", "F Il détaille chaque technique de kinésithérapie | Il n’a pas à détailler chaque technique de kinésithérapie", "F Seul le médecin MPR peut prescrire de la kinésithérapie | Tout médecin peut prescrire de la kinésithérapie")))
C(Carte("reed-mpr", "122-02", "prises-en-charge", "Rôle du médecin de MPR", "multi", 2,
    "Rôle du médecin de médecine physique et de réadaptation ?",
    ["Évaluation globale du handicap"],
    ["Projet de réadaptation", "Équipe"],
    "Chef d’orchestre",
    "Le médecin de médecine physique et de réadaptation (MPR) réalise l’évaluation globale des déficiences, limitations d’activité et restrictions de participation, élabore avec le patient le projet de rééducation et de réadaptation, coordonne l’équipe pluridisciplinaire (kinésithérapeutes, ergothérapeutes, orthophonistes, psychologues, neuropsychologues, orthoprothésistes, assistants sociaux), prescrit les appareillages et les traitements spécifiques (toxine botulique de la spasticité), et prépare la réinsertion familiale, sociale et professionnelle.",
    COFEMER, saisie=multiple("+Évaluation globale du handicap", "+Coordination de l’équipe pluridisciplinaire", "+Prescription d’appareillages", "+Traitement de la spasticité par toxine botulique", "Chirurgie orthopédique", "Pose de stimulateur cardiaque")))
C(Carte("reed-auxiliaires", "122-03", "prises-en-charge", "Rôle des auxiliaires médicaux", "match", 1,
    "Associez chaque professionnel à son domaine principal.",
    ["Ergothérapeute → autonomie dans les activités quotidiennes"],
    ["Orthophoniste", "Orthoptiste"],
    "Professions",
    "Auxiliaires médicaux de rééducation : masseur-kinésithérapeute (mobilité, force, équilibre, respiration, douleur), ergothérapeute (autonomie dans les activités de la vie quotidienne, aides techniques, aménagement du domicile), orthophoniste (langage oral et écrit, voix, parole, déglutition, communication), orthoptiste (troubles de la vision binoculaire et oculomoteurs), psychomotricien, pédicure-podologue (orthèses plantaires), orthoprothésiste (appareillage).",
    COFEMER, saisie=appariement(("Kinésithérapeute", "Mobilité et force"), ("Ergothérapeute", "Autonomie au quotidien"), ("Orthophoniste", "Langage et déglutition"), ("Orthoptiste", "Vision binoculaire"))))
C(Carte("reed-indications", "122-04", "prises-en-charge", "Indications d’un programme de rééducation", "multi", 2,
    "Situations indiquant un programme de rééducation ?",
    ["Après un AVC"],
    ["Postopératoire", "Maladie chronique"],
    "Indications",
    "Indications : affections neurologiques (AVC, traumatisme crânien, lésion médullaire, sclérose en plaques, maladie de Parkinson), affections de l’appareil locomoteur (suites de fracture ou de chirurgie orthopédique, prothèses, lombalgie chronique, entorses), affections cardiovasculaires et respiratoires (réadaptation cardiaque après syndrome coronarien, réhabilitation respiratoire de la BPCO), amputation, troubles de la déglutition, déconditionnement du sujet âgé et prévention des chutes, cancers.",
    COFEMER, saisie=multiple("+Après un AVC", "+Après une prothèse totale de hanche", "+BPCO", "+Après un syndrome coronarien aigu", "Rhinopharyngite aiguë", "Conjonctivite")))
C(Carte("reed-objectifs", "122-05", "prises-en-charge", "Objectifs de la rééducation", "sort", 2,
    "Objectif de rééducation ou de réadaptation ?",
    ["Renforcement musculaire : rééducation"],
    ["Fonction", "Participation"],
    "Rééducation et réadaptation",
    "La rééducation vise à réduire les déficiences et à restaurer les fonctions (mobilité articulaire, force, équilibre, marche, déglutition, langage). La réadaptation vise à réduire les limitations d’activité et les restrictions de participation en compensant ce qui ne peut être récupéré (aides techniques, aménagement de l’environnement, apprentissage de nouvelles stratégies), pour permettre l’autonomie et la réinsertion familiale, sociale et professionnelle.",
    COFEMER, saisie=tri("Rééducation", "Réadaptation", a=["Renforcement musculaire", "Travail de l’équilibre", "Récupération des amplitudes"], b=["Aménagement du domicile", "Fauteuil roulant", "Reprise du travail adaptée"])))
C(Carte("reed-kine-indications", "122-06", "prises-en-charge", "Indications de la kinésithérapie", "multi", 1,
    "Indications d’un programme de kinésithérapie ?",
    ["Raideur articulaire après immobilisation"],
    ["Respiratoire", "Équilibre"],
    "Kinésithérapie",
    "Indications de kinésithérapie : raideur articulaire et amyotrophie après immobilisation ou chirurgie, lombalgie chronique (exercices actifs), entorses et tendinopathies, rééducation de la marche et de l’équilibre (prévention des chutes), affections neurologiques (hémiplégie, Parkinson), désencombrement bronchique et réhabilitation respiratoire, rééducation périnéale (incontinence urinaire), lymphœdème (drainage, bandages), réadaptation à l’effort.",
    COFEMER, saisie=multiple("+Raideur après immobilisation", "+Prévention des chutes", "+Désencombrement bronchique", "+Rééducation périnéale", "Otite moyenne aiguë", "Cataracte")))
C(Carte("reed-kine-techniques", "122-07", "prises-en-charge", "Techniques de kinésithérapie", "sort", 3,
    "Technique active ou passive de kinésithérapie ?",
    ["Renforcement musculaire : active"],
    ["Patient acteur", "Mobilisation"],
    "Actif ou passif",
    "Techniques actives (le patient effectue le mouvement) : renforcement musculaire, travail de l’équilibre et de la marche, exercices d’endurance, rééducation proprioceptive, auto-rééducation. Techniques passives (réalisées par le kinésithérapeute ou un appareil) : mobilisations articulaires passives, postures, étirements, massages, drainage lymphatique, physiothérapie (froid, chaleur, électrothérapie, ultrasons), balnéothérapie (mixte). Les techniques actives sont privilégiées.",
    COFEMER, saisie=tri("Active", "Passive", a=["Renforcement musculaire", "Travail de l’équilibre", "Exercices d’endurance"], b=["Mobilisation passive", "Massage", "Drainage lymphatique"])))
C(Carte("reed-ergo", "122-08", "prises-en-charge", "Indications de l’ergothérapie", "multi", 2,
    "Indications d’un programme d’ergothérapie ?",
    ["Perte d’autonomie dans la vie quotidienne"],
    ["Aides techniques", "Lieu de vie"],
    "Autonomie",
    "Indications d’ergothérapie : limitation dans les activités de la vie quotidienne (toilette, habillage, repas, transferts), rééducation du membre supérieur et de la préhension (hémiplégie, traumatisme de la main), troubles cognitifs (stratégies de compensation), préconisation et essai d’aides techniques (fauteuil roulant, couverts adaptés), aménagement du domicile ou du poste de travail, orthèses de la main, troubles du développement de l’enfant (dyspraxie).",
    COFEMER, saisie=multiple("+Perte d’autonomie pour s’habiller", "+Choix d’un fauteuil roulant", "+Aménagement du domicile", "+Rééducation de la préhension", "Rééducation du langage écrit", "Désencombrement bronchique")))
C(Carte("reed-orthophonie", "122-09", "prises-en-charge", "Indications de l’orthophonie", "multi", 1,
    "Indications de l’orthophonie ?",
    ["Aphasie"],
    ["Fonctions oro-faciales", "Apprentissages"],
    "Communication",
    "Indications d’orthophonie : troubles du langage oral (aphasie, retard de langage de l’enfant), troubles du langage écrit (dyslexie, dysorthographie), troubles de la parole (dysarthrie, bégaiement) et de la voix (dysphonie, après laryngectomie), troubles de la déglutition (dysphagie neurologique, après chirurgie ORL), troubles de la communication liés à la surdité, au trouble du spectre de l’autisme ou aux maladies neurodégénératives, troubles du calcul (dyscalculie).",
    COFEMER, saisie=multiple("+Aphasie", "+Troubles de la déglutition", "+Dyslexie", "+Dysphonie", "Raideur de l’épaule", "Entorse de cheville")))
C(Carte("reed-prescription-kine", "122-10", "prises-en-charge", "Prescription de masso-kinésithérapie", "truefalse", 2,
    "Vrai ou faux sur la prescription de kinésithérapie ?",
    ["Le kinésithérapeute choisit les techniques"],
    ["Bilan diagnostic", "Nombre de séances"],
    "Liberté de technique",
    "Prescription de masso-kinésithérapie : sur ordonnance datée et signée, mentionnant l’identité du patient, l’indication (« rééducation de… ») et le motif, la région concernée, éventuellement les contre-indications, le caractère urgent ou à domicile. Le kinésithérapeute réalise un bilan diagnostique kinésithérapique et choisit les techniques et le nombre de séances, sauf si le médecin les précise (le prescripteur peut indiquer un nombre de séances). Certaines pathologies ont un référentiel de nombre de séances de l’assurance maladie, au-delà duquel une demande d’accord préalable est nécessaire. Accès direct possible dans certaines structures d’exercice coordonné.",
    AMELI, saisie=vrai_faux("V Le kinésithérapeute réalise un bilan diagnostique | Le kinésithérapeute ne réalise pas de bilan", "V Le kinésithérapeute choisit les techniques adaptées | Le médecin choisit les techniques à la place du kinésithérapeute", "F Le médecin doit détailler chaque technique", "F Aucune ordonnance n’est jamais nécessaire")))
C(Carte("reed-prescription-ortho", "122-11", "prises-en-charge", "Prescription d’orthophonie", "single", 2,
    "Que prescrit le médecin en première intention à l’orthophoniste ?",
    ["Bilan et rééducation si nécessaire"],
    ["Évaluation préalable", "Rééducation si nécessaire"],
    "Bilan",
    "Prescription d’orthophonie : le médecin prescrit un « bilan orthophonique avec rééducation si nécessaire » (ou un bilan seul), en précisant le motif. L’orthophoniste réalise le bilan, adresse un compte rendu au prescripteur, détermine le nombre et la fréquence des séances selon la nomenclature, et propose un renouvellement par un bilan de renouvellement si besoin. Accès direct possible dans certaines structures d’exercice coordonné.",
    AMELI, saisie=unique("+Bilan et rééducation si nécessaire", "Un nombre fixe de 30 séances", "Une rééducation sans bilan", "Un test de QI")))
C(Carte("reed-arret", "122-12", "prises-en-charge", "Arrêt de la rééducation", "multi", 3,
    "Motifs d’arrêt d’une rééducation ?",
    ["Objectifs atteints"],
    ["Récupération", "Autonomie"],
    "Réévaluer",
    "Arrêt de la rééducation : objectifs atteints, plateau de récupération sans progrès malgré une rééducation bien conduite, autonomie suffisante permettant de poursuivre par un programme d’auto-rééducation, refus ou non-adhésion du patient, complication ou contre-indication intercurrente. La décision repose sur une réévaluation régulière des objectifs avec le patient et le rééducateur.",
    COFEMER, saisie=multiple("+Objectifs atteints", "+Plateau de récupération", "+Relais par l’auto-rééducation", "+Refus du patient", "Fin d’un nombre arbitraire de semaines sans réévaluation", "Fatigue du kinésithérapeute")))
C(Carte("reed-entretien", "122-13", "prises-en-charge", "Rééducation d’entretien", "truefalse", 3,
    "Vrai ou faux sur la rééducation d’entretien ?",
    ["Maintenir les acquis dans une affection évolutive"],
    ["Maladie chronique", "Prévention"],
    "Maintien",
    "La rééducation d’entretien vise à maintenir les capacités fonctionnelles et à prévenir les complications (rétractions, escarres, encombrement, chutes) dans les affections chroniques évolutives ou les séquelles importantes : maladies neurodégénératives (Parkinson, sclérose en plaques, sclérose latérale amyotrophique), myopathies, paralysie cérébrale, séquelles lourdes d’AVC ou de lésion médullaire, polyarthrite, sujets âgés fragiles. Elle est prolongée, réévaluée régulièrement, et associe l’auto-rééducation et l’activité physique adaptée.",
    COFEMER, saisie=vrai_faux("V Elle concerne les affections chroniques évolutives | Elle concerne seulement les affections aiguës guéries", "V Elle prévient les rétractions et les chutes | Elle ne prévient pas les rétractions", "F Elle vise une récupération complète | Elle vise à maintenir les capacités", "F Elle n’est pas réévaluée | Elle est réévaluée régulièrement")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "reed-medecin": "edn-122-01-v58",
    "reed-mpr": "edn-122-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 19) ---
C(Carte("reed-i-ind1", "122-04", "prises-en-charge", "Rééducation : indications", "multiple", 3,
    "Programme de rééducation : indications ?",
    ["Accident vasculaire cérébral", "Lésion médullaire", "Réhabilitation respiratoire de la BPCO", "Prothèse totale de hanche"],
    ["MPR", "Pluridisciplinaire"],
    "Indications",
    "Indications : affections neurologiques (AVC, traumatisme crânien, lésion médullaire, sclérose en plaques, Parkinson), appareil locomoteur (arthroplasties, fractures, lombalgie chronique, amputations), cardiovasculaires et respiratoires (réhabilitation de la BPCO, réadaptation cardiaque).",
    COFEMER, saisie=multiple("+Accident vasculaire cérébral", "+Lésion médullaire", "+Réhabilitation respiratoire de la BPCO", "+Prothèse totale de hanche", "Angine érythémateuse", "Cystite simple")))
C(Carte("reed-i-ind2", "122-04", "prises-en-charge", "Rééducation : domaines", "match", 3,
    "Pathologie et domaine de rééducation : appariez.",
    ["Appariement"],
    ["MPR", "Spécialité"],
    "Domaines",
    "Neurologique : AVC, traumatisme crânien, sclérose en plaques. Locomoteur : arthroplasties, fractures, lombalgie. Respiratoire : BPCO. Cardiaque : après infarctus ou chirurgie cardiaque.",
    COFEMER, saisie=appariement(("Sclérose en plaques", "Neurologique"), ("Fracture du col fémoral opérée", "Locomoteur"), ("BPCO", "Respiratoire"), ("Après infarctus", "Cardiaque"))))
C(Carte("reed-i-obj1", "122-05", "prises-en-charge", "Rééducation ou réadaptation", "match", 4,
    "Démarche et objectif : appariez.",
    ["Appariement"],
    ["CIF", "Handicap"],
    "MPR",
    "La rééducation vise à réduire les déficiences, à restaurer les fonctions (mobilité articulaire, force). La réadaptation vise à réduire les limitations d’activité et les restrictions de participation en compensant ce qui ne peut être récupéré (aides techniques, nouvelles stratégies). La réinsertion vise le retour social et professionnel.",
    COFEMER, saisie=appariement(("Rééducation", "Réduire les déficiences"), ("Réadaptation", "Compenser ce qui n’est pas récupéré"), ("Réinsertion", "Retour social et professionnel"))))
C(Carte("reed-i-obj2", "122-05", "prises-en-charge", "Objectifs de la réadaptation", "multiple", 4,
    "Réadaptation : moyens ?",
    ["Aides techniques", "Apprentissage de nouvelles stratégies", "Aménagement du domicile", "Aides humaines"],
    ["Participation", "Activité"],
    "Compensation",
    "La réadaptation réduit les limitations d’activité et restrictions de participation en compensant : aides techniques, apprentissage de nouvelles stratégies, aménagement du domicile et du poste, aides humaines. La restauration de la mobilité articulaire relève de la rééducation.",
    COFEMER, saisie=multiple("+Aides techniques", "+Apprentissage de nouvelles stratégies", "+Aménagement du domicile", "+Aides humaines", "Restaurer la mobilité articulaire", "Renforcer la force musculaire")))
C(Carte("reed-i-erg2", "122-08", "prises-en-charge", "Rééducateur adapté", "match", 3,
    "Besoin et professionnel : appariez.",
    ["Appariement"],
    ["Rééducation", "Paramédical"],
    "Professionnels",
    "Ergothérapeute : activités de la vie quotidienne, aides techniques, aménagement du domicile. Orthophoniste : langage, déglutition, voix. Kinésithérapeute : mobilité, renforcement, drainage bronchique. Orthoptiste : rééducation oculomotrice.",
    COFEMER, saisie=appariement(("Aménagement du domicile", "Ergothérapeute"), ("Trouble de la déglutition", "Orthophoniste"), ("Drainage bronchique", "Kinésithérapeute"), ("Insuffisance de convergence", "Orthoptiste"))))
C(Carte("reed-i-orth1", "122-11", "prises-en-charge", "Prescription d’orthophonie", "multiple", 4,
    "Ordonnance d’orthophonie : règles ?",
    ["Bilan orthophonique avec motif", "Nombre de séances fixé par l’orthophoniste", "Compte rendu adressé au prescripteur", "Bilan de renouvellement si besoin"],
    ["Nomenclature", "Accès direct"],
    "Orthophonie",
    "Le médecin prescrit un bilan orthophonique en précisant le motif (± « avec rééducation si nécessaire ») ; l’orthophoniste détermine le nombre et la fréquence des séances selon la nomenclature, adresse un compte rendu au prescripteur et propose un renouvellement par un bilan de renouvellement. Accès direct possible dans certaines structures d’exercice coordonné.",
    AMELI, saisie=multiple("+Bilan orthophonique avec motif", "+Nombre de séances fixé par l’orthophoniste", "+Compte rendu adressé au prescripteur", "+Bilan de renouvellement si besoin", "Nombre de séances fixé par le médecin", "Prescription par le pharmacien")))
C(Carte("reed-i-orth2", "122-11", "prises-en-charge", "Orthophonie : accès direct", "vrai_faux", 4,
    "Prescription d’orthophonie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ordonnance", "Bilan"],
    "Règles",
    "Le médecin prescrit le bilan en précisant le motif ; l’orthophoniste fixe le nombre et la fréquence des séances et adresse un compte rendu. Accès direct possible dans certaines structures d’exercice coordonné.",
    AMELI, saisie=vrai_faux("V L’orthophoniste fixe le nombre de séances | Le médecin fixe le nombre de séances", "V Accès direct possible en exercice coordonné | Accès direct interdit en exercice coordonné", "V Compte rendu au prescripteur | Pas de compte rendu au prescripteur")))
C(Carte("reed-i-kin1", "122-06", "prises-en-charge", "Kinésithérapie : indications", "multiple", 3,
    "Kinésithérapie : indications ?",
    ["Lombalgie chronique", "Incontinence urinaire d’effort", "Réhabilitation respiratoire", "Hémiplégie vasculaire"],
    ["Exercices actifs", "Rééducation"],
    "Kinésithérapie",
    "Kinésithérapie : lombalgie chronique (exercices actifs), suites de fractures et d’arthroplasties, affections neurologiques (hémiplégie, Parkinson), réhabilitation respiratoire, rééducation périnéale (incontinence urinaire), drainage bronchique.",
    COFEMER, saisie=multiple("+Lombalgie chronique", "+Incontinence urinaire d’effort", "+Réhabilitation respiratoire", "+Hémiplégie vasculaire", "Dyslexie", "Trouble de la déglutition isolé")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("reed-l-ort1", "122-09", "prises-en-charge", "Indications de l’orthophonie", "multiple", 3,
    "Orthophonie chez l’enfant et après chirurgie ORL : indications ?",
    ["Retard de langage de l’enfant", "Voix après laryngectomie", "Troubles liés à la surdité"],
    ["Communication", "Rééducation"],
    "Indications",
    "Indications d’orthophonie : troubles du langage oral (retard de langage de l’enfant, aphasie) et écrit (dyslexie), troubles de la communication liés à la surdité ou au trouble du spectre de l’autisme, voix (dysphonie, après laryngectomie), déglutition, troubles cognitifs.",
    COFEMER, saisie=multiple("+Retard de langage de l’enfant", "+Voix après laryngectomie", "+Troubles liés à la surdité", "Lombalgie commune", "Entorse de cheville")))
C(Carte("reed-l-kin1", "122-10", "prises-en-charge", "Prescription de kinésithérapie", "truefalse", 3,
    "Kinésithérapie : séances, accord préalable, accès direct, vrai ou faux ?",
    ["Évaluer"],
    ["Ordonnance", "Rééducation"],
    "Règles",
    "Le médecin prescrit la rééducation (région, objectif, éventuellement les contre-indications) ; le masseur-kinésithérapeute choisit les techniques et le nombre de séances, sauf si le médecin les précise. Certaines pathologies ont un référentiel de nombre de séances de l’assurance maladie au-delà duquel une demande d’accord préalable est nécessaire. Accès direct possible dans certaines structures d’exercice coordonné.",
    AMELI, saisie=vrai_faux("V Techniques choisies par le kinésithérapeute | Techniques imposées par le médecin", "V Accord préalable au-delà du référentiel | Accord préalable dès la 1re séance", "V Accès direct possible en exercice coordonné | Accès direct interdit en France")))
C(Carte("reed-l-kin2", "122-10", "prises-en-charge", "Référentiel de séances", "unique", 3,
    "Kinésithérapie au-delà du référentiel de séances : démarche ?",
    ["Demande d’accord préalable"],
    ["Ordonnance", "Assurance maladie"],
    "Démarche",
    "Pour certaines pathologies (lombalgie, entorse, prothèse…), l’assurance maladie fixe un référentiel de nombre de séances ; au-delà, une demande d’accord préalable est nécessaire.",
    AMELI, saisie=unique("+Demande d’accord préalable", "Nouvelle prescription sans formalité", "Avis du médecin du travail", "Passage en commission MDPH")))
C(Carte("reed-l-mpr1", "122-02", "prises-en-charge", "Rôle du médecin MPR", "truefalse", 3,
    "Médecin de médecine physique et réadaptation : vrai ou faux ?",
    ["Évaluer"],
    ["Rééducation", "Équipe"],
    "Rôle",
    "Le médecin MPR évalue les déficiences, limitations d’activité et restrictions de participation, élabore avec le patient le projet de rééducation et de réadaptation, coordonne l’équipe (kinésithérapeutes, ergothérapeutes, orthophonistes, assistants sociaux) et prépare la réinsertion familiale, sociale et professionnelle.",
    COFEMER, saisie=vrai_faux("V Projet élaboré avec le patient | Projet décidé sans le patient", "V Prépare la réinsertion professionnelle | S’arrête à la sortie de l’hôpital", "V Coordonne l’équipe pluriprofessionnelle | Intervient en dehors de l’équipe")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("reed-a-arr1", "122-12", "prises-en-charge", "Arrêt de la rééducation", "multiple", 3,
    "Rééducation : quand l’interrompre ?",
    ["Plateau de récupération", "Autonomie suffisante pour l’auto-rééducation", "Contre-indication intercurrente"],
    ["Objectifs", "Réévaluation"],
    "Arrêt",
    "Motifs d’arrêt : objectifs atteints, plateau de récupération sans progrès malgré une rééducation bien conduite, autonomie suffisante permettant de poursuivre par un programme d’auto-rééducation, contre-indication intercurrente ou complication, non-adhésion du patient. La décision repose sur une réévaluation régulière des objectifs avec le patient.",
    COFEMER, saisie=multiple("+Plateau de récupération", "+Autonomie suffisante pour l’auto-rééducation", "+Contre-indication intercurrente", "Fin du mois civil", "Demande de l’employeur")))
C(Carte("reed-a-arr2", "122-12", "prises-en-charge", "Décision d’arrêt", "unique", 3,
    "Arrêt de la rééducation : sur quoi repose la décision ?",
    ["Réévaluation des objectifs avec le patient"],
    ["Progrès", "Plateau"],
    "Arrêt",
    "La décision d’arrêt repose sur une réévaluation régulière des objectifs avec le patient, et non sur un nombre de séances fixé d’avance.",
    COFEMER, saisie=unique("+Réévaluation des objectifs avec le patient", "Nombre fixe de séances", "Avis de la mutuelle", "Durée de l’arrêt de travail prescrit")))
C(Carte("reed-a-arr3", "122-12", "prises-en-charge", "Rééducation et adhésion", "truefalse", 3,
    "Arrêt de la rééducation : vrai ou faux ?",
    ["Évaluer"],
    ["Programme", "Patient"],
    "Arrêt",
    "Une non-adhésion du patient ou une complication peuvent justifier l’arrêt ; une autonomie suffisante permet de poursuivre par un programme d’auto-rééducation.",
    COFEMER, saisie=vrai_faux("V Auto-rééducation possible ensuite | Auto-rééducation déconseillée", "V Plateau sans progrès : arrêt discuté | Plateau sans progrès : séances doublées", "V Non-adhésion : motif d’arrêt | Non-adhésion : sans conséquence")))
C(Carte("reed-a-aux1", "122-03", "prises-en-charge", "Auxiliaires de rééducation", "match", 3,
    "Auxiliaire médical et rôle : appariez.",
    ["Appariement"],
    ["Rééducation", "Équipe"],
    "Rôles",
    "Masseur-kinésithérapeute : mobilité, renforcement, équilibre. Ergothérapeute : aides techniques, aménagement du domicile. Orthophoniste : langage, déglutition. Pédicure-podologue : orthèses plantaires. Orthoptiste : vision binoculaire.",
    COFEMER, saisie=appariement(("Kinésithérapeute", "Équilibre"), ("Ergothérapeute", "Aménagement du domicile"), ("Pédicure-podologue", "Orthèses plantaires"), ("Orthophoniste", "Déglutition"))))
C(Carte("reed-a-aux2", "122-03", "prises-en-charge", "Ergothérapeute", "unique", 2,
    "Aides techniques et aménagement du domicile : professionnel ?",
    ["Ergothérapeute"],
    ["Autonomie", "Domicile"],
    "Rôles",
    "L’ergothérapeute évalue l’autonomie, préconise les aides techniques et l’aménagement du domicile.",
    COFEMER, saisie=unique("+Ergothérapeute", "Orthoptiste", "Diététicien", "Psychomotricien")))
C(Carte("reed-a-med1", "122-01", "prises-en-charge", "Rôle du médecin en rééducation", "multiple", 3,
    "Prescripteur de kinésithérapie : missions ?",
    ["Poser le diagnostic", "Rédiger la prescription", "Vérifier les contre-indications"],
    ["Kinésithérapie", "MPR"],
    "Médecin",
    "Le médecin pose le diagnostic, recherche les éventuelles contre-indications, rédige la prescription, décide de la poursuite ; il adresse au médecin de médecine physique et de réadaptation les situations complexes.",
    COFEMER, saisie=multiple("+Poser le diagnostic", "+Rédiger la prescription", "+Vérifier les contre-indications", "Réaliser les séances", "Fabriquer les orthèses")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("reed-c-ent1", "122-13", "prises-en-charge", "Rééducation d’entretien", "multiple", 3,
    "Rééducation d’entretien : indications ?",
    ["Sclérose latérale amyotrophique", "Sujets âgés fragiles", "Séquelles importantes"],
    ["Maintien", "Chronique"],
    "Indications",
    "Elle vise à maintenir les capacités et à prévenir les complications dans les maladies évolutives (SLA, Parkinson, sclérose en plaques), chez les sujets âgés fragiles et en cas de séquelles importantes ; elle associe l’auto-rééducation et l’activité physique adaptée.",
    COFEMER, saisie=multiple("+Sclérose latérale amyotrophique", "+Sujets âgés fragiles", "+Séquelles importantes", "Entorse guérie", "Angine")))
C(Carte("reed-c-kin1", "122-07", "prises-en-charge", "Techniques de kinésithérapie", "match", 3,
    "Technique et définition : appariez.",
    ["Appariement"],
    ["Soins", "Rééducation"],
    "Techniques",
    "Mobilisation passive : réalisée par le kinésithérapeute ou un appareil. Mobilisation active : le patient effectue le mouvement. Postures : maintien prolongé d’une position. Rééducation proprioceptive : équilibre et stabilité. Auto-rééducation : exercices seul.",
    COFEMER, saisie=appariement(("Mobilisation passive", "Mouvement imposé par le kinésithérapeute"), ("Mobilisation active", "Mouvement du patient"), ("Proprioception", "Travail de l’équilibre"), ("Auto-rééducation", "Exercices à domicile"))))

# --- couverture 2026-12 (vague 31) ---

# --- couverture 2026-12 (vague 37) ---

# --- couverture 2026-12 (vague 43) ---
C(Carte("reed-k3-kine1", "122-06", "prises-en-charge", "Kinésithérapie : indications", "multiple", 1,
    "Kinésithérapie : principales indications ?",
    ["Raideur articulaire après immobilisation", "Lymphœdème", "Séquelles d’AVC"],
    ["Rééducation", "Mouvement"],
    "Kinésithérapie",
    "Indications de kinésithérapie : suites de fractures et de chirurgie (raideur articulaire, amyotrophie après immobilisation), affections neurologiques (AVC, Parkinson), lombalgies (exercices actifs), lymphœdème (drainage), respiratoire, prévention des chutes.",
    COFEMER, saisie=multiple("+Raideur articulaire après immobilisation", "+Lymphœdème", "+Séquelles d’AVC", "Hypothyroïdie", "Diabète équilibré")))
C(Carte("reed-k3-ergo1", "122-08", "prises-en-charge", "Ergothérapie : indications", "multiple", 2,
    "Ergothérapie : indications ?",
    ["Rééducation du membre supérieur après AVC", "Essai d’aides techniques", "Troubles cognitifs"],
    ["Autonomie", "Quotidien"],
    "Ergothérapie",
    "Indications d’ergothérapie : limitation dans les activités de la vie quotidienne, rééducation du membre supérieur (AVC, traumatisme de la main), troubles cognitifs (stratégies de compensation), essai d’aides techniques et aménagement du domicile, troubles du développement de l’enfant (graphisme).",
    COFEMER, saisie=multiple("+Rééducation du membre supérieur après AVC", "+Essai d’aides techniques", "+Troubles cognitifs", "Insuffisance respiratoire aiguë", "Antibiothérapie")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-122-01", "122-09", "sante-publique", "Rééducation", "unique", 7,
    "AVC, fausses routes : quel rééducateur ?",
    ["Orthophoniste"],
    ["Déglutition", "Textures adaptées"],
    "Santé publique",
    "Aussi langage et voix.",
    ("Collège français des enseignants universitaires de médecine physique et de réadaptation · Référentiel, item 122", "https://www.cofemer.fr"), saisie=unique("+Orthophoniste", "Ergothérapeute", "Psychomotricien", "Prothésiste")))
C(Carte("v71-122-01", "122-10", "prises-en-charge", "Nombre de séances", "unique", 7,
    "Ordonnance de rééducation sans nombre de séances : qui le fixe ?",
    ["Kinésithérapeute"],
    ["Bilan-diagnostic initial", "Fiche de synthèse au prescripteur"],
    "Professionnel",
    "Le prescripteur indique l’indication et la région à traiter. Le kinésithérapeute choisit les techniques et le nombre de séances.",
    ("Assurance maladie · Prescription des actes de masso-kinésithérapie et d’orthophonie", "https://www.ameli.fr"), saisie=unique("+Kinésithérapeute", "Pharmacien", "Médecin-conseil", "Patient")))
C(Carte("v71-122-02", "122-03", "prises-en-charge", "Appareillage", "unique", 5,
    "Prothèse de jambe après amputation : quel professionnel la fabrique ?",
    ["Orthoprothésiste"],
    ["Sur moulage", "Grand appareillage"],
    "Métier",
    "L’orthoprothésiste conçoit prothèses de membre et orthèses sur mesure. Le podo-orthésiste fait les chaussures orthopédiques.",
    ("Collège français des enseignants universitaires de médecine physique et de réadaptation · Référentiel, item 122", "https://www.cofemer.fr"), saisie=unique("+Orthoprothésiste", "Podologue", "Ergothérapeute", "Opticien")))
C(Carte("v71-122-03", "122-03", "prises-en-charge", "Basse vision", "unique", 6,
    "DMLA évoluée, lecture difficile : quel professionnel rééduque la basse vision ?",
    ["Orthoptiste"],
    ["Auxiliaire médical", "Fixation excentrée"],
    "Métier",
    "L’orthoptiste apprend à utiliser la rétine encore saine. L’opticien fournit les aides optiques.",
    ("Collège français des enseignants universitaires de médecine physique et de réadaptation · Référentiel, item 122", "https://www.cofemer.fr"), saisie=unique("+Orthoptiste", "Orthophoniste", "Audioprothésiste", "Psychomotricien")))
C(Carte("v71-122-04", "122-03", "prises-en-charge", "Psychomotricité", "unique", 6,
    "Enfant maladroit, troubles du schéma corporel : quel rééducateur ?",
    ["Psychomotricien"],
    ["Geste et corps", "Sur prescription"],
    "Métier",
    "Le psychomotricien travaille le schéma corporel, la coordination, le tonus et la relation.",
    ("Collège français des enseignants universitaires de médecine physique et de réadaptation · Référentiel, item 122", "https://www.cofemer.fr"), saisie=unique("+Psychomotricien", "Orthoptiste", "Orthophoniste", "Podologue")))
C(Carte("v71-122-05", "122-09", "prises-en-charge", "Manger sans danger", "unique", 1,
    "Toux à chaque gorgée après un infarctus cérébral : quel professionnel rééduque la déglutition ?",
    ["Orthophoniste"],
    ["Textures modifiées", "Bilan de déglutition"],
    "Professionnel",
    "Il rééduque aussi le langage.",
    ("Collège français des enseignants universitaires de médecine physique et de réadaptation · Référentiel, item 122", "https://www.cofemer.fr"), saisie=unique("+Orthophoniste", "Ergothérapeute à domicile", "Diététicien", "Orthoptiste")))
