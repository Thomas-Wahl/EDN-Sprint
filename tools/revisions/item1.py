"""Item 1 · La relation médecin-malade. Communication avec le patient et son entourage. Annonce d’une maladie grave."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SHS = ("Collège des enseignants de sciences humaines et sociales en médecine · Référentiel, item 1 Relation médecin-malade", "https://www.cnfu-shs.fr")
HAS = ("HAS · Annoncer une mauvaise nouvelle, guide (2008)", "https://www.has-sante.fr")
MR = ("Miller WR, Rollnick S · L’entretien motivationnel (3e édition, 2013)", "https://www.guilford.com")

LOT = Lot(items=[1], theme={1: "prevention"}, icone={1: "care"}, etiquette={1: "Relation médecin-malade"})
C = LOT.cartes.append

C(Carte("rmm-definition", "1-01", "methodologie", "Définition de la relation médecin-malade", "truefalse", 2,
    "Vrai ou faux sur la relation médecin-malade ?",
    ["Relation asymétrique fondée sur la confiance"],
    ["Savoir et vulnérabilité", "Confiance"],
    "Modèles successifs",
    "La relation médecin-malade est une relation interpersonnelle, professionnelle et asymétrique (savoir, vulnérabilité du patient), fondée sur la confiance, entre une personne qui demande de l’aide et un médecin. Elle a évolué d’un modèle paternaliste vers un modèle de partenariat (décision partagée, loi du 4 mars 2002 sur les droits des malades). Elle s’inscrit dans le colloque singulier mais aussi au sein d’une équipe pluriprofessionnelle.",
    SHS, saisie=vrai_faux("V Elle est asymétrique | Elle est parfaitement symétrique", "V Elle repose sur la confiance | Elle se passe de confiance", "F Le modèle paternaliste reste la référence | Le modèle délibératif est la référence", "F Elle exclut l’équipe soignante | Elle s’étend à l’équipe soignante")))
C(Carte("rmm-determinants", "1-02", "methodologie", "Déterminants de la relation", "multi", 2,
    "Déterminants de la relation médecin-malade ?",
    ["Personnalité du patient et du médecin"],
    ["Contexte", "Croyances"],
    "Plusieurs niveaux",
    "Déterminants : liés au patient (personnalité, histoire, représentations de la maladie, attentes, niveau de littératie, culture), au médecin (personnalité, formation, émotions, contre-transfert, contraintes), à la maladie (gravité, chronicité, caractère stigmatisant), au contexte (cadre de soin, urgence, temps disponible, environnement social, juridique et économique, place de l’entourage et de l’équipe).",
    SHS, saisie=multiple("+Personnalité du patient", "+Représentations de la maladie", "+Émotions du médecin", "+Cadre de soins", "Groupe sanguin du patient", "Taille du cabinet")))
C(Carte("rmm-correlats", "1-03", "methodologie", "Corrélats cliniques de la relation", "truefalse", 3,
    "Vrai ou faux sur les effets de la relation médecin-malade ?",
    ["Elle influence l’observance"],
    ["Satisfaction", "Observance"],
    "Effets mesurables",
    "La qualité de la relation est associée à des corrélats cliniques mesurables : satisfaction du patient, meilleure compréhension et mémorisation de l’information, observance, adaptation psychologique (anxiété, dépression), qualité de vie, parfois des critères cliniques (équilibre glycémique, contrôle tensionnel), moindre recours aux plaintes et procédures. Elle influe aussi sur le bien-être des soignants (prévention de l’épuisement professionnel).",
    SHS, saisie=vrai_faux("V Elle influence l’observance | Elle n’influence pas l’observance", "V Elle influence la satisfaction du patient | Elle n’influence pas la satisfaction du patient", "F Elle n’a pas d’effet clinique mesurable", "F Elle n’influence pas le soignant | Elle influence aussi le soignant")))
C(Carte("rmm-centree-patient", "1-04", "methodologie", "Approche centrée sur le patient", "multi", 2,
    "Principes de l’approche centrée sur le patient ?",
    ["Explorer la maladie et l’expérience vécue"],
    ["Entente", "Globalité"],
    "Stewart",
    "Approche centrée sur le patient (Stewart) : explorer à la fois la maladie et l’expérience qu’en a le patient (idées, émotions, attentes, retentissement), comprendre la personne dans sa globalité et son contexte, trouver un terrain d’entente sur les problèmes, les objectifs et les rôles (décision partagée), renforcer la relation médecin-patient, être réaliste sur le temps et les ressources. Elle s’oppose à l’approche centrée uniquement sur la maladie.",
    SHS, saisie=multiple("+Explorer l’expérience de la maladie", "+Comprendre la personne dans son contexte", "+Trouver un terrain d’entente", "+Décision partagée", "Imposer la décision médicale", "Ignorer les préférences")))
C(Carte("rmm-representations", "1-05", "methodologie", "Représentations de la maladie", "single", 2,
    "Qu’appelle-t-on représentation de la maladie ?",
    ["Croyances personnelles du patient sur sa maladie"],
    ["Profane", "Causalité"],
    "Point de vue du patient",
    "Les représentations de la maladie sont les croyances et connaissances profanes, personnelles et culturelles, que le patient se construit sur sa maladie : identité (symptômes, nom), cause, durée, conséquences, possibilité de contrôle ou de guérison. Elles orientent ses comportements de santé (consultation, observance) et ses réactions émotionnelles. Le médecin doit les explorer (« qu’en pensez-vous ? ») pour adapter son information.",
    SHS, saisie=unique("+Croyances du patient sur sa maladie", "Description scientifique", "Connaissance savante de la maladie", "Statistiques épidémiologiques")))
C(Carte("rmm-information", "1-06", "methodologie", "Facteurs influençant l’information", "multi", 2,
    "Facteurs influençant l’information délivrée au patient ?",
    ["Ce que le patient souhaite savoir"],
    ["Compréhension", "Affects"],
    "Adapter",
    "L’information (obligation légale, loi du 4 mars 2002 : loyale, claire, appropriée) est influencée par : les attentes et le souhait de savoir du patient (droit de ne pas savoir), son état émotionnel (l’anxiété réduit la mémorisation), son niveau de littératie et de langue, ses représentations, la gravité de la maladie, le temps disponible, les propres émotions et mécanismes de défense du médecin, la présence d’un proche. Vérifier la compréhension par la reformulation.",
    SHS, saisie=multiple("+Souhait du patient de savoir", "+État émotionnel", "+Niveau de littératie", "+Émotions du médecin", "Statut socioprofessionnel du médecin", "Marque du logiciel médical")))
C(Carte("rmm-coping", "1-07", "mecanismes", "Ajustement au stress (coping)", "sort", 2,
    "Stratégie d’ajustement centrée sur le problème ou sur l’émotion ?",
    ["Rechercher des informations : problème"],
    ["Coping", "Évitement"],
    "Lazarus",
    "L’ajustement au stress (coping, Lazarus et Folkman) désigne les efforts cognitifs et comportementaux, conscients, pour gérer une situation évaluée comme menaçante. Stratégies centrées sur le problème (rechercher des informations, planifier, agir) ou sur l’émotion (évitement, déni, recherche de réconfort, réévaluation positive) ; recherche de soutien social. Contrairement aux mécanismes de défense, le coping est conscient et volontaire. Aucune stratégie n’est bonne ou mauvaise en soi.",
    SHS, saisie=tri("Problème", "Émotion", a=["Rechercher des informations", "Planifier les soins", "Modifier son mode de vie"], b=["Éviter d’y penser", "Rechercher du réconfort", "Relativiser"])))
C(Carte("rmm-defenses", "1-08", "mecanismes", "Mécanismes de défense", "match", 2,
    "Associez chaque mécanisme de défense à son exemple.",
    ["Déni → « ce n’est pas possible »"],
    ["Inconscient", "Annonce"],
    "Inconscients",
    "Les mécanismes de défense sont des processus psychiques inconscients et involontaires qui protègent de l’angoisse. Chez le patient et ses proches : déni, isolation, déplacement, projection agressive, régression, maîtrise, sublimation, combativité. Chez le soignant : mensonge, banalisation, esquive, fausse réassurance, rationalisation, fuite en avant (tout dire d’emblée), identification projective. Ils sont à respecter et à repérer, sans les forcer.",
    SHS, saisie=appariement(("Déni", "Refuser la réalité de l’annonce"), ("Projection agressive", "Colère contre l’équipe"), ("Régression", "Dépendance accrue aux soignants"), ("Rationalisation", "Discours médical trop technique"))))
C(Carte("rmm-empathie", "1-09", "methodologie", "Empathie clinique", "single", 2,
    "Définition de l’empathie clinique ?",
    ["Comprendre et signifier le ressenti du patient"],
    ["Sympathie", "Distance"],
    "Juste distance",
    "L’empathie clinique est la capacité à comprendre le vécu et les émotions du patient, à lui communiquer cette compréhension et à agir en conséquence, tout en gardant une distance professionnelle (ne pas éprouver soi-même l’émotion, différence avec la sympathie ou la contagion émotionnelle). Elle comporte une dimension cognitive, affective et comportementale, s’apprend, et améliore la satisfaction, l’observance et les résultats.",
    SHS, saisie=unique("+Comprendre et signifier le ressenti du patient", "Ressentir la même émotion que le patient", "Rassurer le patient avant de l’écouter", "Partager son propre vécu de la maladie")))
C(Carte("rmm-alliance", "1-10", "methodologie", "Alliance thérapeutique", "truefalse", 2,
    "Vrai ou faux sur l’alliance thérapeutique ?",
    ["Collaboration autour d’objectifs communs"],
    ["Tâches", "Lien"],
    "Trois dimensions",
    "L’alliance thérapeutique (Bordin) est la collaboration active entre le patient et le soignant, reposant sur trois dimensions : l’accord sur les objectifs, l’accord sur les tâches (moyens) et le lien affectif de confiance. Elle se construit et se négocie dans le temps, peut se rompre et se réparer, et prédit l’efficacité des soins, notamment en psychiatrie et dans les maladies chroniques.",
    SHS, saisie=vrai_faux("V Elle repose sur un accord sur les objectifs | Elle se passe d’un accord sur les objectifs", "V Elle se construit au fil du temps | Elle est acquise dès la première minute", "F Elle est imposée par le médecin | Elle est co-construite avec le patient", "F Elle ne concerne que la psychothérapie | Elle concerne toute relation de soin")))
C(Carte("rmm-changement", "1-11", "methodologie", "Processus de changement", "order", 2,
    "Ordonnez les stades du changement de Prochaska et DiClemente.",
    ["Précontemplation d’abord"],
    ["Contemplation", "Rechute"],
    "Stades",
    "Modèle transthéorique du changement (Prochaska et DiClemente) : précontemplation (pas d’intention de changer), contemplation (ambivalence, envisage de changer), préparation (décision, planification), action (changement effectif), maintien (consolidation au-delà de 6 mois). La rechute fait partie du processus et ramène à un stade antérieur, sans être un échec. L’intervention est adaptée au stade du patient.",
    MR, saisie=ordre("Précontemplation", "Contemplation", "Préparation", "Action", "Maintien")))
C(Carte("rmm-motivationnel", "1-12", "methodologie", "Entretien motivationnel", "multi", 2,
    "Principes de l’entretien motivationnel ?",
    ["Explorer et résoudre l’ambivalence"],
    ["Style collaboratif", "Discours-changement"],
    "Ambivalence",
    "L’entretien motivationnel (Miller et Rollnick) est un style de conversation collaboratif visant à renforcer la motivation propre d’une personne au changement, en explorant et en résolvant son ambivalence. Indications : addictions, observance, mode de vie, maladies chroniques. Esprit : partenariat, acceptation, altruisme, évocation. Outils : questions ouvertes, valorisation, reflets, résumés (OuVER), susciter le discours-changement, éviter le réflexe correcteur et la confrontation, respecter l’autonomie.",
    MR, saisie=multiple("+Explorer l’ambivalence", "+Questions ouvertes", "+Reflets", "+Respecter l’autonomie", "Confronter le patient à ses contradictions", "Argumenter pour convaincre")))
C(Carte("rmm-etre-empathique", "1-13", "methodologie", "Se montrer empathique", "multi", 2,
    "Attitudes empathiques en consultation ?",
    ["Nommer l’émotion perçue"],
    ["Reflet", "Pauses"],
    "Reconnaître",
    "Se montrer empathique : écoute active, laisser parler sans interrompre, repérer les indices émotionnels, nommer et légitimer l’émotion (« je vois que cela vous inquiète, c’est compréhensible »), reformuler, respecter les silences, regard et posture ouverts, exprimer son soutien et son engagement à accompagner. Éviter la fausse réassurance, la banalisation, les conseils prématurés et le jargon.",
    SHS, saisie=multiple("+Nommer l’émotion perçue", "+Reformuler", "+Respecter les silences", "+Légitimer l’émotion", "Rassurer d’emblée que ça ira bien", "Couper la parole")))
C(Carte("rmm-communication", "1-14", "methodologie", "Communication verbale et non verbale", "truefalse", 1,
    "Vrai ou faux sur la communication avec le patient ?",
    ["Le non-verbal compte autant que les mots"],
    ["Questions ouvertes", "Jargon"],
    "Verbal et non verbal",
    "Communication adaptée : environnement calme, se présenter, s’asseoir à hauteur du patient, regard, posture ouverte, ton de voix ; commencer par des questions ouvertes puis fermées ; langage clair sans jargon ; messages courts et hiérarchisés ; vérifier la compréhension (reformulation par le patient) ; supports écrits ; interprète professionnel si besoin ; impliquer l’entourage avec l’accord du patient. La concordance entre verbal et non verbal conditionne la confiance.",
    SHS, saisie=vrai_faux("V Commencer par des questions ouvertes | Commencer par des questions fermées", "V Vérifier la compréhension par reformulation | La reformulation est inutile", "F Un proche est l’interprète à privilégier | Un interprète professionnel est préférable à un proche", "F Le jargon médical rassure le patient | Le jargon médical gêne la compréhension")))
C(Carte("rmm-annonce", "1-15", "methodologie", "Annonce d’une mauvaise nouvelle", "order", 1,
    "Ordonnez les étapes de l’annonce d’une mauvaise nouvelle (SPIKES).",
    ["Préparer l’entretien et le cadre"],
    ["Ce que sait le patient", "Plan"],
    "SPIKES",
    "Annonce d’une mauvaise nouvelle (protocole SPIKES de Buckman, guide HAS 2008) : préparer le cadre (lieu calme, temps, pas de dérangement, proche si souhaité) ; évaluer ce que le patient sait ; évaluer ce qu’il veut savoir ; délivrer l’information progressivement, avec des mots simples, en annonçant d’emblée qu’il s’agit d’une mauvaise nouvelle ; accueillir les émotions avec empathie ; proposer une stratégie et un plan de suivi, sans supprimer tout espoir. Dispositif d’annonce en cancérologie (plan cancer) : temps médical, temps soignant, accès aux soins de support, lien avec le médecin traitant.",
    HAS, saisie=ordre("Préparer le cadre", "Évaluer ce que sait le patient", "Évaluer ce qu’il veut savoir", "Délivrer l’information", "Accueillir les émotions", "Proposer un plan")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "rmm-definition": "edn-001-01-v58",
    "rmm-centree-patient": "lot-001-04",
    "rmm-representations": "lot-001-05",
    "rmm-information": "lot-001-06",
    "rmm-communication": "lot-001-14",
    "rmm-empathie": "lot-001-09",
    "rmm-alliance": "lot-001-10",
    "rmm-changement": "lot-001-11",
    "rmm-motivationnel": "lot-001-12",
    "rmm-etre-empathique": "lot-001-13",
    "rmm-defenses": "lot-001-08",
    "rmm-annonce": "lot-001-15",
    "rmm-determinants": "lot-001-02",
    "rmm-correlats": "lot-001-03",
    "rmm-coping": "lot-001-07"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 17) ---
C(Carte("rmm-t-emp1", "001-13", "prises-en-charge", "Attitude empathique", "multiple", 3,
    "Attitude empathique en consultation ?",
    ["Laisser parler sans interrompre", "Repérer les indices émotionnels", "Nommer l’émotion perçue"],
    ["Écoute", "Inquiétude"],
    "Relation soignant-soigné",
    "Empathie : écoute active, laisser parler sans interrompre, repérer les indices émotionnels et les nommer (« je vois que cela vous inquiète »), éviter la fausse réassurance.",
    SHS, saisie=multiple("+Laisser parler sans interrompre", "+Repérer les indices émotionnels", "+Nommer l’émotion perçue", "Rassurer d’emblée", "Changer vite de sujet")))
C(Carte("rmm-t-emp2", "001-13", "prises-en-charge", "Fausse réassurance", "truefalse", 3,
    "Empathie : vrai ou faux ?",
    ["Évaluer"],
    ["Écoute", "Émotion"],
    "Communication",
    "La fausse réassurance (« ce n’est rien ») coupe l’expression du patient ; on reformule et on nomme l’émotion.",
    SHS, saisie=vrai_faux("V Éviter la fausse réassurance | Rassurer d’emblée « ce n’est rien »", "V Reformuler ce que dit le patient | Interrompre pour gagner du temps", "V Nommer l’émotion perçue | Ignorer les indices émotionnels")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("rmm-o-ann1", "001-15", "prises-en-charge", "Annonce d’une mauvaise nouvelle", "order", 4,
    "Protocole SPIKES : ordre des étapes ?",
    ["Préparer l’entretien", "Évaluer ce que sait le patient", "Demander ce qu’il veut savoir", "Donner l’information", "Accueillir les émotions", "Proposer une stratégie"],
    ["Buckman", "Annonce"],
    "Annonce",
    "Protocole SPIKES de Buckman : Setting (préparer), Perception (ce que sait le patient), Invitation (ce qu’il veut savoir), Knowledge (informer, en annonçant d’emblée qu’il s’agit d’une mauvaise nouvelle), Emotions (empathie), Strategy and Summary (plan, suivi). Dispositif d’annonce en cancérologie : temps médical, temps soignant, accès aux soins de support, lien avec le médecin traitant (guide HAS 2008).",
    HAS, saisie=ordre("Préparer l’entretien", "Évaluer ce que sait le patient", "Demander ce qu’il veut savoir", "Donner l’information", "Accueillir les émotions", "Proposer une stratégie")))
C(Carte("rmm-o-ann2", "001-15", "prises-en-charge", "Dispositif d’annonce", "multiple", 3,
    "Dispositif d’annonce en cancérologie : composantes ?",
    ["Temps médical", "Temps soignant", "Accès aux soins de support", "Lien avec le médecin traitant"],
    ["Plan cancer", "Infirmier"],
    "Annonce",
    "Dispositif d’annonce : temps médical (annonce, proposition thérapeutique), temps d’accompagnement soignant (infirmier), accès aux soins de support, articulation avec le médecin traitant.",
    HAS, saisie=multiple("+Temps médical", "+Temps soignant", "+Accès aux soins de support", "+Lien avec le médecin traitant", "Envoi du diagnostic par courrier", "Résultats donnés par téléphone")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("rmm-i-rep1", "001-05", "methodologie", "Représentations de la maladie", "truefalse", 3,
    "Représentations de la maladie : vrai ou faux ?",
    ["Évaluer"],
    ["Profane", "Croyances"],
    "Représentations",
    "Représentations = connaissances profanes et croyances du patient sur sa maladie (cause, gravité, durée, possibilité de contrôle) ; elles orientent ses comportements de santé et ses réactions émotionnelles. Le médecin doit les explorer par des questions ouvertes (« qu’en pensez-vous ? »).",
    SHS, saisie=vrai_faux("V Orientent les comportements de santé | Sans effet sur les comportements", "V À explorer par des questions ouvertes | À corriger sans les explorer", "V Incluent la possibilité de contrôle | Limitées au nom de la maladie")))
C(Carte("rmm-i-emp1", "001-09", "methodologie", "Empathie clinique", "match", 3,
    "Attitude et définition : appariez.",
    ["Appariement"],
    ["Distance", "Relation"],
    "Empathie",
    "Empathie clinique : comprendre ce que vit le patient (dimension cognitive), le lui communiquer et agir en conséquence, sans éprouver soi-même l’émotion, en gardant une distance professionnelle. Sympathie : partager l’émotion. Contagion émotionnelle : être envahi par l’émotion de l’autre.",
    SHS, saisie=appariement(("Empathie", "Comprendre sans éprouver"), ("Sympathie", "Partager l’émotion"), ("Contagion émotionnelle", "Être envahi par l’émotion"))))
C(Carte("rmm-i-emp2", "001-09", "methodologie", "Empathie : composantes", "truefalse", 3,
    "Empathie clinique : vrai ou faux ?",
    ["Évaluer"],
    ["Cognitif", "Professionnel"],
    "Composantes",
    "L’empathie clinique comporte une dimension cognitive (comprendre le vécu du patient), une dimension communicationnelle (lui montrer qu’on a compris) et une dimension comportementale (agir en conséquence) ; elle préserve une distance professionnelle.",
    SHS, saisie=vrai_faux("V Dimension cognitive | Dimension purement affective", "V Distance professionnelle gardée | Fusion avec le patient", "V Communiquer ce qu’on a compris | Garder sa compréhension pour soi")))
C(Carte("rmm-i-chg1", "001-11", "methodologie", "Modèle transthéorique du changement", "order", 3,
    "Stades du changement (Prochaska) : ordre ?",
    ["Pré-intention", "Intention", "Préparation", "Action", "Maintien"],
    ["Prochaska", "Motivation"],
    "Stades",
    "Modèle transthéorique (Prochaska et DiClemente) : pré-intention (pas d’intention de changer), intention, préparation, action, maintien (consolidation au-delà de 6 mois). La rechute fait partie du processus et ramène à un stade antérieur ; l’intervention est adaptée au stade du patient.",
    MR, saisie=ordre("Pré-intention", "Intention", "Préparation", "Action", "Maintien")))
C(Carte("rmm-i-chg2", "001-11", "methodologie", "Rechute et changement", "unique", 3,
    "Modèle de Prochaska : place de la rechute ?",
    ["Partie normale du processus"],
    ["Stade antérieur", "Cycle"],
    "Rechute",
    "La rechute fait partie du processus de changement : elle ramène à un stade antérieur, d’où un nouveau cycle ; elle ne signe pas un échec définitif.",
    MR, saisie=unique("+Partie normale du processus", "Échec définitif du patient", "Contre-indication au suivi", "Signe de mauvaise foi")))
C(Carte("rmm-i-em2", "001-12", "methodologie", "Entretien motivationnel : indications", "multiple", 3,
    "Entretien motivationnel : indications ?",
    ["Addictions", "Maladies chroniques", "Observance thérapeutique"],
    ["Changement", "Ambivalence"],
    "Indications",
    "Indications : addictions (tabac, alcool), maladies chroniques (diabète, HTA), observance thérapeutique, changement d’hygiène de vie, quand le patient est ambivalent.",
    MR, saisie=multiple("+Addictions", "+Maladies chroniques", "+Observance thérapeutique", "Urgence vitale", "Annonce d’un décès")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("rmm-l-inf1", "001-06", "methodologie", "Information du patient : facteurs", "multiple", 3,
    "Information délivrée : facteurs qui l’influencent ?",
    ["Anxiété du patient", "Gravité de la maladie", "Mécanismes de défense du médecin"],
    ["Mémorisation", "Annonce"],
    "Facteurs",
    "L’information est influencée par le patient (anxiété qui réduit la mémorisation, représentations, littératie), par la maladie (gravité) et par le médecin (mécanismes de défense, temps). Elle est une obligation légale (loi du 4 mars 2002) ; on vérifie la compréhension par la reformulation.",
    SHS, saisie=multiple("+Anxiété du patient", "+Gravité de la maladie", "+Mécanismes de défense du médecin", "Groupe sanguin du patient", "Date de création du dossier")))
C(Carte("rmm-l-inf2", "001-06", "methodologie", "Vérifier la compréhension", "unique", 3,
    "Information : comment vérifier la compréhension ?",
    ["Reformulation par le patient"],
    ["Mémorisation", "Retour"],
    "Méthode",
    "On vérifie la compréhension en demandant au patient de reformuler ce qu’il a retenu ; l’anxiété réduit la mémorisation, d’où l’intérêt de répéter, de remettre un document écrit et de proposer une nouvelle consultation.",
    SHS, saisie=unique("+Reformulation par le patient", "Signature d’un formulaire type", "Question fermée « avez-vous compris ? »", "Remise d’une brochure en fin de visite")))
C(Carte("rmm-l-coping1", "001-07", "methodologie", "Ajustement au stress", "truefalse", 3,
    "Ajustement au stress (coping) : vrai ou faux ?",
    ["Évaluer"],
    ["Menace", "Lazarus"],
    "Coping",
    "L’ajustement au stress (coping, Lazarus et Folkman) désigne les efforts cognitifs et comportementaux, conscients, pour gérer une situation évaluée comme menaçante : centré sur le problème, sur l’émotion (réévaluation positive) ou recherche de soutien social. Contrairement aux mécanismes de défense, il est conscient et volontaire.",
    SHS, saisie=vrai_faux("V Efforts conscients | Processus inconscients", "V Recherche de soutien social possible | Excluant l’entourage", "V Réévaluation positive possible | Déni de la situation")))
C(Carte("rmm-l-coping2", "001-07", "methodologie", "Coping et défense", "match", 3,
    "Processus et caractéristique : appariez.",
    ["Appariement"],
    ["Menace", "Psychisme"],
    "Distinction",
    "Coping : stratégies conscientes et volontaires (centrées sur le problème, l’émotion ou le soutien social). Mécanismes de défense : processus psychiques inconscients et involontaires qui protègent de l’angoisse.",
    SHS, saisie=appariement(("Ajustement au stress", "Conscient et volontaire"), ("Mécanisme de défense", "Inconscient et involontaire"), ("Réévaluation positive", "Trouver un sens favorable"))))
C(Carte("rmm-l-def1", "001-08", "methodologie", "Défenses du médecin à l’annonce", "multiple", 3,
    "Annonce : mécanismes de défense du soignant ?",
    ["Fausse réassurance", "Fuite en avant", "Rationalisation"],
    ["Angoisse", "Soignant"],
    "Défenses",
    "Mécanismes de défense des soignants (Ruszniewski) : mensonge, banalisation, esquive, fausse réassurance, rationalisation, évitement, dérision, fuite en avant (tout dire d’emblée), identification projective. Chez le patient : déni, isolation, déplacement, projection, régression, sublimation.",
    SHS, saisie=multiple("+Fausse réassurance", "+Fuite en avant", "+Rationalisation", "Déni du diagnostic par le soignant lui-même", "Sublimation")))
C(Carte("rmm-l-def2", "001-08", "methodologie", "Défenses du patient", "match", 3,
    "Mécanisme de défense et exemple : appariez.",
    ["Appariement"],
    ["Psychisme", "Annonce"],
    "Défenses",
    "Isolation : le patient parle de sa maladie sans émotion, en détachant l’affect. Déplacement : l’angoisse se reporte sur un objet secondaire. Déni : refus de la réalité. Projection : attribuer à autrui ses propres affects (agressivité envers l’équipe).",
    SHS, saisie=appariement(("Isolation", "Récit sans émotion"), ("Déplacement", "Angoisse reportée sur un détail"), ("Déni", "Refus de la réalité"), ("Projection", "Reproches à l’équipe"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("rmm-a-com1", "001-14", "methodologie", "Communication adaptée", "multiple", 2,
    "Communication adaptée avec le patient : bonnes pratiques ?",
    ["Langage clair sans jargon", "S’asseoir à sa hauteur", "Environnement calme"],
    ["Confiance", "Non-verbal"],
    "Consultation",
    "Une communication adaptée associe un langage clair sans jargon, un environnement calme, une posture assise à hauteur du patient et une attention au non-verbal, qui conditionne la confiance. L’entourage est impliqué avec l’accord du patient.",
    SHS, saisie=multiple("+Langage clair sans jargon", "+S’asseoir à sa hauteur", "+Environnement calme", "Informer la famille avant le patient", "Rester debout près de la porte")))
C(Carte("rmm-a-acp1", "001-04", "methodologie", "Approche centrée sur le patient", "truefalse", 2,
    "Approche centrée sur le patient : vrai ou faux ?",
    ["Évaluer"],
    ["Relation", "Perspective"],
    "Modèle",
    "L’approche centrée sur le patient explore sa perspective (émotions, attentes, idées, retentissement de la maladie), cherche un terrain d’entente sur les objectifs et renforce la relation médecin-patient, en restant réaliste sur le temps disponible.",
    SHS, saisie=vrai_faux("V Explore les attentes du patient | Ignore les attentes du patient", "V Explore les émotions du patient | Écarte les émotions du patient", "V Fixe des objectifs partagés | Fixe les objectifs sans le patient")))
C(Carte("rmm-a-acp2", "001-04", "methodologie", "Approche centrée : composantes", "multiple", 3,
    "Approche centrée sur le patient : dimensions explorées ?",
    ["Émotions", "Attentes", "Retentissement de la maladie"],
    ["Perspective", "Vécu"],
    "Exploration",
    "On explore le vécu du patient : idées, émotions, attentes et retentissement de la maladie sur sa vie, puis on s’accorde sur les objectifs ; le temps doit être géré de façon réaliste.",
    SHS, saisie=multiple("+Émotions", "+Attentes", "+Retentissement de la maladie", "Revenus du foyer", "Antécédents des voisins")))
C(Carte("rmm-a-def1", "001-01", "methodologie", "Relation médecin-malade", "unique", 2,
    "Relation médecin-malade : texte qui fonde les droits des malades ?",
    ["Loi du 4 mars 2002"],
    ["Kouchner", "Droits"],
    "Cadre légal",
    "La relation médecin-malade unit une personne qui demande de l’aide (vulnérable) et un professionnel ; elle s’inscrit dans le colloque singulier et en équipe pluriprofessionnelle, vers la décision partagée. Les droits des malades sont fixés par la loi du 4 mars 2002.",
    SHS, saisie=unique("+Loi du 4 mars 2002", "Loi Leonetti de 2005", "Loi Claeys-Leonetti de 2016", "Loi HPST de 2009")))
C(Carte("rmm-a-cor1", "001-03", "methodologie", "Corrélats de la relation", "multiple", 3,
    "Bonne relation médecin-malade : effets démontrés ?",
    ["Meilleure mémorisation de l’information", "Moins de plaintes", "Meilleur équilibre glycémique"],
    ["Diabète", "Litiges"],
    "Corrélats",
    "Une bonne relation améliore la compréhension et la mémorisation de l’information, l’adaptation psychologique, l’observance et certains résultats (équilibre glycémique), réduit le recours aux plaintes et prévient l’épuisement professionnel du médecin.",
    SHS, saisie=multiple("+Meilleure mémorisation de l’information", "+Moins de plaintes", "+Meilleur équilibre glycémique", "Durée de consultation doublée", "Plus d’examens prescrits")))
C(Carte("rmm-a-all1", "001-10", "methodologie", "Alliance thérapeutique", "multiple", 3,
    "Alliance thérapeutique : dimensions ?",
    ["Accord sur les objectifs", "Accord sur les tâches", "Lien affectif de confiance"],
    ["Bordin", "Trois"],
    "Modèle",
    "L’alliance thérapeutique repose sur trois dimensions (Bordin) : accord sur les objectifs, accord sur les tâches et lien affectif de confiance entre le patient et le soignant ; elle prédit l’efficacité des soins, notamment dans les maladies chroniques.",
    SHS, saisie=multiple("+Accord sur les objectifs", "+Accord sur les tâches", "+Lien affectif de confiance", "Contrat écrit signé", "Paiement direct des honoraires")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("rmm-x2-tra1", "001-02", "sante-publique", "Transfert et contre-transfert", "truefalse", 2,
    "Relation médecin-malade : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Soin", "Communication"],
    "Psychologie",
    "Le transfert désigne les sentiments du patient envers le médecin, le contre-transfert ceux du médecin envers le patient ; les reconnaître aide à garder la bonne distance. Une maladie stigmatisante et une faible littératie modifient la relation.",
    SHS, saisie=vrai_faux("V Contre-transfert : ressenti du médecin | Contre-transfert : ressenti du patient", "V Maladie stigmatisante : relation modifiée | Maladie stigmatisante : relation inchangée", "V Entourage intégré à la relation | Entourage exclu de la relation")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("rmm-y2-em1", "001-12", "methodologie", "Entretien motivationnel", "truefalse", 2,
    "Conduire un entretien motivationnel : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Changement", "Patient"],
    "Style",
    "L’entretien motivationnel est un style de conversation collaboratif visant à renforcer la motivation propre d’une personne au changement : questions ouvertes, valorisation, écoute réflexive, résumés ; susciter le discours-changement, éviter le réflexe correcteur. Indications : changement d’hygiène de vie, addictions, observance.",
    SHS, saisie=vrai_faux("V Éviter le réflexe correcteur | Corriger d’emblée les arguments du patient", "V Susciter le discours-changement | Imposer les objectifs du médecin", "V Questions ouvertes | Questions fermées privilégiées")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("rmm-e3-info1", "001-06", "methodologie", "Information : obstacles", "multiple", 2,
    "Information du patient : obstacles à la compréhension ?",
    ["Sidération après une annonce", "Faible littératie en santé", "Jargon médical"],
    ["Patient", "Communication"],
    "Obstacles",
    "L’information délivrée dépend de ce que le patient souhaite savoir, de son état émotionnel (anxiété, sidération après une annonce), de son niveau de littératie en santé, de la langue, de troubles cognitifs ou sensoriels, du contexte (urgence) et du jargon médical ; vérifier la compréhension par la reformulation et recourir à un interprète professionnel si besoin.",
    HAS, saisie=multiple("+Sidération après une annonce", "+Faible littératie en santé", "+Jargon médical", "Remise d’un document écrit", "Reformulation")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("rmm-k3-info1", "001-06", "sante-publique", "Information du patient : facteurs", "truefalse", 2,
    "Facteurs influençant l’information du patient : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Patient", "Comprendre"],
    "Information",
    "L’information délivrée dépend de ce que le patient souhaite savoir, de son état émotionnel (l’anxiété réduit la mémorisation), de sa littératie en santé, de la langue (recourir à un interprète professionnel si besoin) ; obligation légale (loi du 4 mars 2002) ; on vérifie la compréhension en demandant au patient de reformuler ce qu’il a retenu ; il est utile de remettre un document écrit et de proposer une nouvelle consultation.",
    SHS, saisie=vrai_faux("V Anxiété réduisant la mémorisation | Anxiété améliorant la mémorisation", "V Reformulation par le patient | Question fermée « avez-vous compris ? »", "F Interprète familial préférable | Interprète professionnel si besoin")))
C(Carte("v71-001-01", "001-07", "methodologie", "Modèle du stress", "unique", 7,
    "Modèle transactionnel du stress : quels auteurs ?",
    ["Lazarus et Folkman"],
    ["Évaluation, coping", "1984"],
    "Auteurs",
    "Le stress naît de l’écart perçu entre les exigences et les ressources. Le patient évalue, puis s’ajuste.",
    ("Collège des enseignants de sciences humaines et sociales en médecine · Référentiel, item 1 Relation médecin-malade", "https://www.cnfu-shs.fr"), saisie=unique("+Lazarus et Folkman", "Kübler-Ross et Bowlby", "Balint et Rogers", "Prochaska et DiClemente")))
C(Carte("v71-001-02", "001-07", "signes", "Évaluation du stress", "unique", 7,
    "Face à un stress, « Que puis-je faire ? » : quelle évaluation cognitive ?",
    ["Évaluation secondaire"],
    ["Ressources", "Modèle transactionnel"],
    "Étape",
    "La première évaluation juge la menace, la suivante juge les moyens d’y répondre.",
    ("Collège des enseignants de sciences humaines et sociales en médecine · Référentiel, item 1 Relation médecin-malade", "https://www.cnfu-shs.fr"), saisie=unique("+Évaluation secondaire", "Évaluation primaire", "Évaluation tertiaire", "Évaluation automatique")))
C(Carte("v71-001-03", "001-07", "sante-publique", "Père du coping", "unique", 6,
    "Quels psychologues ont défini le coping en 1984 ?",
    ["Lazarus et Folkman"],
    ["Transaction entre personne et milieu", "Évaluation primaire puis secondaire"],
    "Auteurs",
    "Le coping regroupe les efforts pour faire face à une situation.",
    ("Collège des enseignants de sciences humaines et sociales en médecine · Référentiel, item 1 Relation médecin-malade", "https://www.cnfu-shs.fr"), saisie=unique("+Lazarus et Folkman", "Balint et Rogers", "Beck et Ellis", "Miller et Rollnick")))
C(Carte("v71-001-04", "001-09", "sante-publique", "Se mettre à sa place, et le dire", "unique", 1,
    "Reformuler la peur d’un malade sans la partager : quelle définition illustre-t-on ?",
    ["Comprendre le ressenti et le signifier"],
    ["Distinction soi-autrui conservée", "Différente de la sympathie"],
    "Définition",
    "La distinction entre soi et l’autre est gardée.",
    ("Collège des enseignants de sciences humaines et sociales en médecine · Référentiel, item 1 Relation médecin-malade", "https://www.cnfu-shs.fr"), saisie=unique("+Comprendre le ressenti et le signifier", "Éprouver soi-même la douleur du patient", "Rassurer le patient à tout prix", "Consoler par le contact physique")))
C(Carte("v71-001-05", "001-05", "sante-publique", "Ce que le patient croit", "unique", 2,
    "« Mon diabète vient d’une émotion » : comment nomme-t-on cette idée ?",
    ["Croyances du patient sur sa maladie"],
    ["Cause, évolution, contrôle", "Influence l’observance"],
    "Notion",
    "Les explorer améliore l’adhésion au traitement.",
    ("Collège des enseignants de sciences humaines et sociales en médecine · Référentiel, item 1 Relation médecin-malade", "https://www.cnfu-shs.fr"), saisie=unique("+Croyances du patient sur sa maladie", "Délire de persécution", "Alliance thérapeutique avec le médecin", "Diagnostic médical")))
C(Carte("v71-001-06", "001-01", "sante-publique", "Un texte fondateur", "unique", 1,
    "Accès direct au dossier et consentement : quel texte les garantit ?",
    ["Loi du 4 mars 2002"],
    ["Dite loi Kouchner", "Droits des malades"],
    "Texte",
    "Elle crée aussi l’indemnisation de l’aléa thérapeutique.",
    ("Collège des enseignants de sciences humaines et sociales en médecine · Référentiel, item 1 Relation médecin-malade", "https://www.cnfu-shs.fr"), saisie=unique("+Loi du 4 mars 2002", "Loi du 1er juillet 1901", "Loi du 9 décembre 1905", "Loi du 31 décembre 1970")))
C(Carte("v71-001-07", "001-11", "sante-publique", "Il a repris à Noël", "unique", 1,
    "Fumeur qui a repris après trois mois : que dit le modèle de Prochaska ?",
    ["Partie normale du processus"],
    ["Cycle, pas ligne droite", "Sans culpabiliser"],
    "Interprétation",
    "Plusieurs tentatives précèdent souvent l’arrêt durable.",
    ("Miller WR, Rollnick S · L’entretien motivationnel (3e édition, 2013)", "https://www.guilford.com"), saisie=unique("+Partie normale du processus", "Échec définitif", "Preuve de mauvaise volonté", "Contre-indication à un nouvel essai")))
C(Carte("v71-001-08", "001-07", "mecanismes", "Demander un coup de main", "unique", 2,
    "Coping : comment nomme-t-on le recours à l’entourage face au stress ?",
    ["La recherche de soutien social"],
    ["Conscient", "Volontaire"],
    "Stratégie",
    "Les mécanismes de défense sont, eux, inconscients.",
    ("Collège des enseignants de sciences humaines et sociales en médecine · Référentiel, item 1 Relation médecin-malade", "https://www.cnfu-shs.fr"), saisie=unique("+La recherche de soutien social", "Le refoulement", "Le clivage", "La régression")))
C(Carte("v71-001-09", "001-07", "mecanismes", "Un mal pour un bien", "unique", 2,
    "« Cette maladie m’a appris l’essentiel » : quelle stratégie d’ajustement ?",
    ["La réévaluation positive"],
    ["Trouver un sens", "Émotion"],
    "Stratégie",
    "Elle modifie le regard porté sur la situation, pas la situation.",
    ("Collège des enseignants de sciences humaines et sociales en médecine · Référentiel, item 1 Relation médecin-malade", "https://www.cnfu-shs.fr"), saisie=unique("+La réévaluation positive", "La résignation", "La banalisation", "L’évitement")))
C(Carte("v71-001-10", "001-07", "sante-publique", "Un appel à une amie", "unique", 2,
    "Ajustement centré sur l’émotion : quelle stratégie l’illustre ?",
    ["Rechercher du réconfort"],
    ["Soutien", "Apaisement"],
    "Stratégie",
    "Aucune stratégie n’est mauvaise en soi.",
    ("Collège des enseignants de sciences humaines et sociales en médecine · Référentiel, item 1 Relation médecin-malade", "https://www.cnfu-shs.fr"), saisie=unique("+Rechercher du réconfort", "Rechercher des informations", "Planifier les soins", "Modifier son mode de vie")))
C(Carte("v71-001-11", "001-07", "sante-publique", "Un bien dans le mal", "unique", 2,
    "Processus d’ajustement : que fait celui qui réévalue positivement ?",
    ["Trouver un sens favorable"],
    ["Croissance personnelle", "Conscient"],
    "Action",
    "C’est une stratégie volontaire, à la différence d’un mécanisme de défense.",
    ("Collège des enseignants de sciences humaines et sociales en médecine · Référentiel, item 1 Relation médecin-malade", "https://www.cnfu-shs.fr"), saisie=unique("+Trouver un sens favorable", "Nier la maladie", "Chercher un coupable", "S’informer sans cesse")))
C(Carte("v71-001-12", "001-14", "prises-en-charge", "Un patient qui hoche la tête", "unique", 2,
    "Communication avec le patient : quelle pratique aide à être compris ?",
    ["Un langage clair, sans jargon"],
    ["Faire reformuler", "Phrases courtes"],
    "Pratique",
    "S’asseoir à sa hauteur et baisser le bruit comptent aussi.",
    ("Collège des enseignants de sciences humaines et sociales en médecine · Référentiel, item 1 Relation médecin-malade", "https://www.cnfu-shs.fr"), saisie=unique("+Un langage clair, sans jargon", "Un débit rapide et précis", "Un compte rendu brut remis sans mot", "Un silence prolongé")))
