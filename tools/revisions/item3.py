"""Item 3 · Raisonnement et décision en médecine, EBM, décision partagée, controverse."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

SHS = ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Référentiel, item 3", "https://www.ecn-shs.fr")
HAS = ("HAS · Élaboration de recommandations de bonne pratique et niveaux de preuve (2013) ; patient et professionnels de santé : décider ensemble (2013)", "https://www.has-sante.fr")
CSP = ("Code de la santé publique · Art. L1111-6 (personne de confiance), L1110-5-1 et R4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[3], theme={3: "prevention"}, icone={3: "study"}, etiquette={3: "Raisonnement et décision"})
C = LOT.cartes.append

C(Carte("rais-ebm-grades", "3-01", "methodologie", "Grades des recommandations", "match", 1,
    "Associez chaque grade de recommandation HAS à son niveau de preuve.",
    ["Grade A → preuve scientifique établie"],
    ["Grade", "Accord d’experts"],
    "EBM et niveaux de preuve",
    "La médecine fondée sur les preuves intègre les meilleures données de la recherche, l’expertise du clinicien et les préférences du patient. Les recommandations HAS sont gradées selon le niveau de preuve des études : grade A, preuve scientifique établie (essais randomisés de forte puissance, méta-analyses : niveau 1) ; grade B, présomption scientifique (niveau 2) ; grade C, faible niveau de preuve (niveaux 3 et 4 : cas-témoins, séries) ; AE, accord d’experts en l’absence de données. Un faible grade ne signifie pas que la recommandation est fausse.",
    HAS, saisie=appariement(("Grade A", "Preuve scientifique établie"), ("Grade B", "Présomption scientifique"), ("Grade C", "Faible niveau de preuve"), ("AE", "Accord d’experts"))))
C(Carte("rais-incertitude", "3-02", "methodologie", "Savoirs, connaissances, incertitude", "truefalse", 2,
    "Savoirs et incertitude en médecine : vrai ou faux ?",
    ["L’incertitude est inhérente à la décision médicale"],
    ["Savoir-faire", "Incertitude"],
    "Savoirs et incertitude",
    "Les savoirs médicaux associent savoirs théoriques (connaissances), savoir-faire (compétences pratiques) et savoir-être (attitudes, relation). Les connaissances sont provisoires et évolutives. L’incertitude est inhérente à la médecine : limites des connaissances scientifiques, maîtrise imparfaite de ces connaissances par le médecin, variabilité individuelle du patient (on ne sait jamais à l’avance ce qui arrivera à ce patient). L’EBM ne la supprime pas ; il faut savoir la reconnaître, la partager avec le patient et décider malgré elle.",
    SHS, saisie=vrai_faux("V L’incertitude est inhérente à la décision médicale | La décision médicale est exempte d’incertitude", "V Les connaissances médicales sont évolutives | Les connaissances médicales sont figées", "V Le savoir-être fait partie des savoirs médicaux | Le savoir-être ne fait pas partie des savoirs médicaux", "F L’EBM supprime l’incertitude", "F L’incertitude doit être cachée au patient | L’incertitude peut être partagée avec le patient")))
C(Carte("rais-recommandations", "3-03", "methodologie", "Recommandations de bonne pratique", "multi", 1,
    "Quelles caractéristiques ont les recommandations de bonne pratique ?",
    ["Aide à la décision, gradées, révisables"],
    ["HAS", "Opposabilité"],
    "Recommandations",
    "Les recommandations de bonne pratique sont des propositions développées méthodiquement pour aider le praticien et le patient à rechercher les soins les plus appropriés dans des circonstances cliniques données (HAS). Méthodes : recommandations pour la pratique clinique, consensus formalisé, conférence de consensus. Elles sont gradées, datées, doivent être actualisées, avec déclaration des liens d’intérêts des experts. Elles ne s’imposent pas mécaniquement : le médecin les adapte au patient (et peut s’en écarter de façon argumentée), mais elles servent de référence en cas de litige.",
    HAS, saisie=multiple("+Élaborées selon une méthode explicite", "+Gradées selon le niveau de preuve", "+À adapter au patient", "+À actualiser régulièrement", "Opposables comme une loi", "Immuables une fois publiées")))
C(Carte("rais-styles", "3-04", "methodologie", "Styles de raisonnement clinique", "match", 2,
    "Associez chaque style de raisonnement à sa description.",
    ["Reconnaissance de forme → intuitive, experte"],
    ["Hypothèses", "Intuition"],
    "Styles de raisonnement",
    "Raisonnement hypothético-déductif : génération précoce d’hypothèses puis recueil orienté d’informations pour les confirmer ou les infirmer (le plus utilisé). Reconnaissance de forme (pattern recognition) : identification rapide et intuitive d’un tableau déjà rencontré, propre à l’expert (système 1). Raisonnement probabiliste (bayésien) : révision de la probabilité d’une maladie selon les résultats des tests. Raisonnement algorithmique : suivi d’un arbre décisionnel. Recueil exhaustif : collecte systématique de toutes les données, propre au novice. Le raisonnement expert combine système 1 intuitif et système 2 analytique.",
    SHS, saisie=appariement(("Hypothético-déductif", "Hypothèses testées par un recueil orienté"), ("Reconnaissance de forme", "Identification rapide d’un tableau connu"), ("Probabiliste", "Révision des probabilités après un test"), ("Algorithmique", "Suivi d’un arbre décisionnel"))))
C(Carte("rais-supports", "3-05", "methodologie", "Supports au raisonnement clinique", "multi", 2,
    "Quels outils peuvent soutenir le raisonnement clinique ?",
    ["Algorithmes, scores, check-lists, recommandations"],
    ["Biais cognitifs", "Outils de vérification"],
    "Supports au raisonnement",
    "Supports : algorithmes et arbres décisionnels, scores cliniques de probabilité (Wells, Centor), check-lists (sécurité opératoire), recommandations et fiches de synthèse, aides cognitives, systèmes d’aide à la décision informatisés, discussion collégiale et second avis. Ils limitent les biais cognitifs (biais d’ancrage, de disponibilité, de confirmation, clôture prématurée) mais ne remplacent pas le jugement clinique.",
    SHS, saisie=multiple("+Score de Wells", "+Check-list de sécurité", "+Algorithme décisionnel", "+Second avis d’un confrère", "Intuition sans vérification", "Tirage au sort de la décision")))
C(Carte("rais-biais", "3-06", "methodologie", "Démarche clinique et biais cognitifs", "match", 2,
    "Associez chaque biais cognitif à sa description.",
    ["Ancrage → rester fixé sur la première hypothèse"],
    ["Ancrage", "Disponibilité"],
    "Démarche clinique",
    "La démarche clinique (interrogatoire, examen physique, synthèse, hypothèses hiérarchisées, examens ciblés, décision, réévaluation) est exposée à des biais cognitifs. Ancrage : rester fixé sur la première impression. Disponibilité : surestimer un diagnostic récemment rencontré ou marquant. Confirmation : rechercher seulement les éléments qui confirment son hypothèse. Clôture prématurée : arrêter la réflexion dès qu’un diagnostic paraît plausible. L’examen clinique reste central : il oriente et hiérarchise.",
    SHS, saisie=appariement(("Biais d’ancrage", "Rester fixé sur la première impression"), ("Biais de disponibilité", "Surestimer un diagnostic vu récemment"), ("Biais de confirmation", "Chercher seulement ce qui confirme"), ("Clôture prématurée", "Arrêter la réflexion trop tôt"))))
C(Carte("rais-examens", "3-07", "methodologie", "Prescrire un examen complémentaire", "multi", 1,
    "Quels principes guident la prescription d’un examen complémentaire ?",
    ["Résultat modifiant la prise en charge"],
    ["Théorème de Bayes", "Utilité"],
    "Examens complémentaires",
    "Un examen complémentaire n’est utile que si son résultat peut modifier la probabilité diagnostique de façon à changer la décision. Il s’interprète selon ses performances (sensibilité, spécificité, rapports de vraisemblance) et selon la probabilité pré-test (prévalence, contexte clinique) : un test positif chez un patient à très faible probabilité donne beaucoup de faux positifs. Tenir compte des risques (irradiation, iatrogénie), du coût, de l’inconfort, des découvertes fortuites (incidentalomes).",
    SHS, saisie=multiple("+Son résultat doit pouvoir modifier la décision", "+Il s’interprète selon la probabilité pré-test", "+Ses risques et son coût comptent", "+Il expose à des découvertes fortuites", "Plus on prescrit d’examens, meilleure est la prise en charge", "Un examen normal élimine toujours le diagnostic")))
C(Carte("rais-bases", "3-08", "methodologie", "Bases d’information médicale", "match", 2,
    "Associez chaque base d’information à son contenu.",
    ["Cochrane → revues systématiques"],
    ["PubMed", "Médicament"],
    "Bases d’information",
    "PubMed (MEDLINE) : base bibliographique de la littérature biomédicale primaire. Cochrane Library : revues systématiques et méta-analyses. Base de données publique des médicaments (ANSM) et résumés des caractéristiques du produit : informations officielles sur les médicaments. Site de la HAS : recommandations de bonne pratique, avis de la commission de la transparence (SMR, ASMR). Revues indépendantes (Prescrire) : analyse critique. ClinicalTrials.gov : registre d’essais. Vérifier la date, la source et les liens d’intérêts.",
    SHS, saisie=appariement(("PubMed", "Littérature biomédicale primaire"), ("Cochrane Library", "Revues systématiques"), ("Base de données publique des médicaments", "RCP officiels des médicaments"), ("ClinicalTrials.gov", "Registre des essais cliniques"))))
C(Carte("rais-therapeutique", "3-09", "methodologie", "Logique thérapeutique", "order", 2,
    "Classez les étapes de la logique thérapeutique.",
    ["Objectif, options, balance, choix partagé, réévaluation"],
    ["Objectif", "Réévaluer"],
    "Logique thérapeutique",
    "Logique thérapeutique : définir l’objectif (guérir, prévenir, soulager, retarder) avec le patient ; recenser les options possibles (y compris l’abstention) ; évaluer pour chacune le rapport bénéfice/risque selon les données de la science et le terrain (comorbidités, interactions) ; choisir avec le patient en tenant compte de ses préférences, de la faisabilité et du coût ; surveiller l’efficacité et la tolérance et réévaluer (déprescription).",
    SHS, saisie=ordre("Définir l’objectif thérapeutique", "Recenser les options", "Évaluer le bénéfice et le risque", "Choisir avec le patient", "Surveiller et réévaluer")))
C(Carte("rais-efficience", "3-10", "methodologie", "Efficacité, effectivité, efficience, utilité", "match", 2,
    "Efficacité, effectivité, efficience : associez chaque notion à sa définition.",
    ["Efficience → résultat rapporté au coût"],
    ["Conditions idéales", "Coût"],
    "Efficacité, effectivité, efficience",
    "Efficacité théorique (efficacy) : effet obtenu dans les conditions idéales d’un essai contrôlé. Effectivité ou efficacité pratique (effectiveness) : effet obtenu en conditions réelles d’utilisation (observance, populations non sélectionnées). Efficience : rapport entre le résultat obtenu et les ressources consommées (coût). Utilité : valeur accordée par le patient ou la société au résultat obtenu, intégrant la qualité de vie (QALY : année de vie ajustée sur la qualité).",
    SHS, saisie=appariement(("Efficacité théorique", "Effet dans les conditions d’un essai"), ("Effectivité", "Effet en conditions réelles"), ("Efficience", "Résultat rapporté aux ressources"), ("Utilité", "Valeur intégrant la qualité de vie"))))
C(Carte("rais-decision", "3-11", "methodologie", "Définition de la décision médicale", "single", 2,
    "Qu’est-ce qu’une décision médicale ?",
    ["Choix entre options en situation d’incertitude"],
    ["Choix", "Incertitude"],
    "Décision médicale",
    "La décision médicale est le choix, à un moment donné, entre plusieurs options (diagnostiques, thérapeutiques, y compris l’abstention), en situation d’incertitude, en intégrant les données de la science, l’expertise du médecin, la situation et les préférences du patient, et les contraintes du contexte. Elle engage la responsabilité du médecin et, de plus en plus, se construit avec le patient.",
    SHS, saisie=unique("+Choix entre options dans l’incertitude", "L’application automatique d’une recommandation", "La prescription d’un examen", "Un acte décidé par le médecin sans le patient")))
C(Carte("rais-partagee", "3-12", "methodologie", "Modèles de décision", "match", 1,
    "Associez chaque modèle de décision à sa description.",
    ["Décision partagée → échange d’informations et choix commun"],
    ["Paternaliste", "Informé"],
    "Décision partagée et paternaliste",
    "Modèle paternaliste : le médecin décide seul de ce qui est bon pour le patient, qui consent. Modèle informatif (autonomiste) : le médecin informe, le patient décide seul. Décision médicale partagée : échange bidirectionnel d’informations (données médicales du médecin, valeurs et préférences du patient), délibération et choix commun de l’option retenue, que les deux acceptent. Elle est recommandée (HAS 2013) surtout quand plusieurs options sont raisonnables ; outils d’aide à la décision pour le patient.",
    HAS, saisie=appariement(("Modèle paternaliste", "Le médecin décide seul"), ("Modèle informatif", "Le patient décide seul après information"), ("Décision partagée", "Délibération et choix commun"))))
C(Carte("rais-confiance", "3-13", "prises-en-charge", "Personne de confiance", "truefalse", 1,
    "Personne de confiance : vrai ou faux ?",
    ["Désignée par écrit, révocable à tout moment"],
    ["Écrit", "Consultée"],
    "Personne de confiance",
    "Toute personne majeure peut désigner une personne de confiance (parent, proche, médecin traitant), par écrit cosigné par elle, révocable à tout moment ; elle est proposée lors de toute hospitalisation. Elle accompagne le patient dans ses démarches et entretiens médicaux s’il le souhaite, et est consultée en priorité s’il est hors d’état d’exprimer sa volonté : son témoignage prévaut sur tout autre témoignage non médical (famille), mais les directives anticipées priment. Elle ne décide pas à la place du patient et n’a pas accès au dossier de plein droit.",
    CSP, saisie=vrai_faux("V Sa désignation se fait par écrit | Sa désignation peut être orale", "V Elle est révocable à tout moment | Elle est irrévocable", "V Son témoignage prévaut sur celui de la famille | Son témoignage compte moins que celui de la famille", "F Elle décide à la place du patient | Elle ne décide pas à la place du patient", "F Son avis prime sur les directives anticipées | Les directives anticipées priment sur son avis")))
C(Carte("rais-attentes", "3-14", "methodologie", "Représentations et préférences du patient", "multi", 2,
    "Comment prendre en compte les représentations et attentes du patient ?",
    ["Explorer ses représentations, attentes, préférences"],
    ["Centré patient", "Représentations"],
    "Représentations, attentes, préférences",
    "Le patient a ses propres représentations de la maladie (cause, gravité, évolution, traitement : modèle explicatif profane), ses attentes (diagnostic, soulagement, réassurance, certificat), ses préférences (valeurs, priorités, tolérance au risque) et ses demandes explicites, qui peuvent différer des besoins identifiés par le médecin. L’approche centrée sur le patient les explore (questions ouvertes, reformulation, écoute active) pour construire un projet partagé, améliorer l’observance et éviter les malentendus.",
    SHS, saisie=multiple("+Questions ouvertes sur ses représentations", "+Recherche de ses attentes de consultation", "+Prise en compte de ses valeurs", "+Reformulation", "Imposer le modèle biomédical", "Interrompre le patient dès la première minute")))
C(Carte("rais-collegiale", "3-15", "prises-en-charge", "Procédure collégiale", "multi", 1,
    "Quels éléments composent la procédure collégiale de limitation des traitements ?",
    ["Concertation, médecin consultant, avis des proches, traçabilité"],
    ["Regard extérieur", "Traçabilité"],
    "Décision collégiale",
    "Chez un patient hors d’état d’exprimer sa volonté, une limitation ou un arrêt des traitements (obstination déraisonnable) ne peut être décidé qu’à l’issue d’une procédure collégiale (loi Claeys-Leonetti 2016) : concertation avec l’équipe de soins et avis motivé d’au moins un médecin consultant sans lien hiérarchique, recherche des directives anticipées, puis à défaut du témoignage de la personne de confiance, sinon de la famille ou des proches. La décision est prise par le médecin en charge du patient, motivée, inscrite dans le dossier, et les proches en sont informés.",
    CSP, saisie=multiple("+Concertation avec l’équipe de soins", "+Avis d’un médecin consultant sans lien hiérarchique", "+Recherche des directives anticipées", "+Inscription motivée dans le dossier", "Vote majoritaire de la famille", "Décision prise seule par l’interne de garde")))
C(Carte("rais-analyse-decision", "3-16", "methodologie", "Analyse décisionnelle", "single", 3,
    "Sur quoi repose l’analyse décisionnelle formelle ?",
    ["Arbre de décision : probabilités et utilités"],
    ["Modélisation", "Valeur attendue"],
    "Analyse décisionnelle",
    "L’analyse décisionnelle modélise une décision sous forme d’arbre : nœuds de décision (options), nœuds de chance (événements possibles avec leurs probabilités) et issues valorisées par leur utilité (préférences, qualité de vie). L’option recommandée est celle qui maximise l’utilité espérée (somme des probabilités multipliées par les utilités). Une analyse de sensibilité teste la robustesse du résultat aux hypothèses. Elle fonde les évaluations médico-économiques.",
    SHS, saisie=unique("+Arbre combinant probabilités et utilités", "Vote de l’équipe", "Opinion du médecin le plus expérimenté", "Tirage au sort")))
C(Carte("rais-dynamique", "3-17", "methodologie", "Dynamiques décisionnelles", "truefalse", 3,
    "Dynamique de la décision médicale : vrai ou faux ?",
    ["Processus dans le temps, révisable"],
    ["Processus", "Acteurs"],
    "Dynamiques décisionnelles",
    "La décision médicale n’est pas un acte ponctuel mais un processus qui se déroule dans le temps, en plusieurs étapes, impliquant plusieurs acteurs (patient, médecins, soignants, proches, institutions) dont les rôles, les informations et les émotions interagissent. Elle est influencée par le contexte (urgence, organisation, ressources), révisable selon l’évolution et les nouvelles informations, et doit être tracée. Ce modèle s’oppose à la vision d’une décision unique, rationnelle et individuelle.",
    SHS, saisie=vrai_faux("V La décision est un processus qui se déroule dans le temps", "V Plusieurs acteurs interagissent | Un acteur unique intervient", "V Elle est révisable | Elle est définitive", "F Elle est prise en un instant unique", "F Les émotions n’y jouent pas de rôle | Les émotions jouent un rôle dans la décision")))
C(Carte("rais-tic", "3-18", "methodologie", "TIC et aide à la décision", "multi", 2,
    "Quelles technologies de l’information aident à la décision clinique ?",
    ["Dossier informatisé, prescription électronique, télémédecine"],
    ["DMP", "Interactions médicamenteuses"],
    "TIC et aide à la décision",
    "Technologies de l’information et de la communication en santé : dossier patient informatisé et dossier médical partagé (Mon espace santé), logiciels d’aide à la prescription certifiés (alertes d’interactions, de contre-indications, d’adaptation à la fonction rénale), messagerie sécurisée de santé, télémédecine (téléconsultation, téléexpertise), accès aux bases documentaires et aux recommandations, applications de calcul de scores. Elles améliorent la sécurité et la coordination mais exposent à des erreurs propres (saisie, fatigue d’alerte) et à des enjeux de confidentialité.",
    SHS, saisie=multiple("+Logiciel d’aide à la prescription avec alertes", "+Dossier médical partagé", "+Téléexpertise", "+Calculateur de score en ligne", "Messagerie personnelle non sécurisée", "Réseau social grand public")))
C(Carte("rais-recherche", "3-19", "methodologie", "Résoudre un problème avec les TIC", "order", 3,
    "Classez les étapes de la recherche d’information pour répondre à une question clinique.",
    ["Question PICO, recherche, évaluation, application"],
    ["PICO", "Lecture critique"],
    "Résolution de problème",
    "Démarche EBM avec les outils numériques : formuler une question clinique précise (format PICO : patient, intervention, comparateur, outcome/critère), rechercher l’information dans les sources adaptées (recommandations, revues systématiques, puis littérature primaire : PubMed avec mots-clés MeSH), évaluer de façon critique la validité et la pertinence des résultats, appliquer au patient en tenant compte de ses préférences, puis évaluer sa propre pratique.",
    SHS, saisie=ordre("Formuler la question en PICO", "Rechercher dans les bases adaptées", "Évaluer de façon critique", "Appliquer au patient")))
C(Carte("rais-sad", "3-20", "methodologie", "Systèmes d’aide à la décision", "truefalse", 2,
    "Systèmes d’aide à la décision médicale : vrai ou faux ?",
    ["Aident sans remplacer le médecin"],
    ["Alertes", "Responsabilité"],
    "Systèmes d’aide à la décision",
    "Un système d’aide à la décision médicale (SADM) fournit au clinicien, au moment de la décision, des informations ou recommandations personnalisées à partir des données du patient : alertes d’interactions, rappels de dépistage, calcul de scores, suggestions diagnostiques, algorithmes d’intelligence artificielle (imagerie). Ils améliorent certaines pratiques mais exposent à la fatigue d’alerte, aux biais d’automatisation (confiance excessive) et aux biais des données d’apprentissage. Le médecin reste responsable de la décision.",
    SHS, saisie=vrai_faux("V Ils utilisent les données propres du patient | Ils ignorent les données propres du patient", "V Trop d’alertes entraînent leur contournement | Plus il y a d’alertes, mieux elles sont suivies", "V Le médecin reste responsable de la décision", "F Ils remplacent le jugement clinique", "F Une IA est exempte de biais | Une IA peut reproduire des biais")))
C(Carte("rais-si", "3-21", "methodologie", "Architecture des systèmes d’information", "match", 3,
    "Associez chaque élément du système d’information en santé à sa fonction.",
    ["INS → identifier le patient de façon unique"],
    ["Interopérabilité", "Identité"],
    "Architecture des systèmes d’information",
    "Un système d’information hospitalier relie des applications (dossier patient, prescription, laboratoire, imagerie, pharmacie, gestion administrative). Ses fondations : identification fiable du patient (identifiant national de santé, INS), interopérabilité (standards d’échange et terminologies communes : HL7, DICOM pour l’imagerie), hébergement agréé des données de santé (HDS), sécurité et confidentialité (authentification par carte CPS ou e-CPS, traçabilité des accès), espaces partagés (dossier médical partagé, messagerie sécurisée MSSanté).",
    SHS, saisie=appariement(("Identifiant national de santé", "Identifier le patient de façon unique"), ("DICOM", "Échanger les images médicales"), ("Carte CPS", "Authentifier le professionnel"), ("MSSanté", "Messagerie sécurisée entre professionnels"))))
C(Carte("rais-controverse", "3-22", "methodologie", "Définition d’une controverse", "multi", 3,
    "Quelles caractéristiques définissent une controverse ?",
    ["Débat public argumenté sur une question incertaine"],
    ["Incertitude", "Acteurs"],
    "Controverse",
    "Une controverse est un débat public et argumenté, durable, entre des acteurs aux positions opposées (scientifiques, experts, citoyens, associations, industriels, autorités), sur une question où les connaissances sont incertaines ou les valeurs divergentes. Elle a des enjeux (sanitaires, économiques, politiques), un espace public de discussion (médias, réseaux sociaux) et une dynamique (émergence, polarisation, clôture éventuelle). Elle peut faire progresser les connaissances et la démocratie sanitaire.",
    SHS, saisie=multiple("+Débat public et durable", "+Connaissances incertaines ou valeurs divergentes", "+Pluralité d’acteurs", "+Enjeux sanitaires ou sociaux", "Question déjà tranchée sans incertitude", "Absence d’acteurs concernés")))
C(Carte("rais-controverse-sante", "3-23", "sante-publique", "Particularités de la controverse en santé", "truefalse", 3,
    "Controverses en santé : vrai ou faux ?",
    ["Incertitude, médiatisation, intérêts, patients acteurs"],
    ["Médiatisation", "Confiance"],
    "Controverse en santé",
    "En santé, les controverses (vaccination, traitements discutés pendant une épidémie, dépistages, médicaments retirés) associent incertitude scientifique, enjeux vitaux individuels et collectifs, forte médiatisation et réseaux sociaux, conflits d’intérêts réels ou soupçonnés, rôle actif des associations de patients, décisions de santé publique devant être prises avant la fin du débat. Elles peuvent altérer la confiance envers les institutions et les soignants ; le médecin doit expliquer l’état des connaissances et ses incertitudes avec transparence.",
    SHS, saisie=vrai_faux("V Elles sont amplifiées par les réseaux sociaux | Les réseaux sociaux ne les modifient pas", "V Les associations de patients y prennent part | Les associations de patients en sont exclues", "V Des décisions doivent parfois être prises avant leur clôture | Une décision ne peut pas être prise avant leur clôture", "F Elles ne concernent que les scientifiques | Elles concernent aussi le grand public", "F Elles renforcent la confiance dans les institutions | Elles peuvent fragiliser la confiance dans les institutions")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "rais-ebm-grades": "edn-003-01-v58",
    "rais-decision": "edn-003-11-v58",
    "rais-partagee": "lot-003-12",
    "rais-attentes": "lot-003-14",
    "rais-confiance": "lot-003-13",
    "rais-collegiale": "lot-003-15",
    "rais-incertitude": "lot-003-02",
    "rais-recommandations": "lot-003-03",
    "rais-styles": "lot-003-04",
    "rais-supports": "lot-003-05",
    "rais-biais": "lot-003-06",
    "rais-examens": "lot-003-07",
    "rais-bases": "lot-003-08",
    "rais-therapeutique": "lot-003-09",
    "rais-efficience": "lot-003-10",
    "rais-analyse-decision": "lot-003-16",
    "rais-dynamique": "lot-003-17",
    "rais-tic": "lot-003-18",
    "rais-sad": "lot-003-20",
    "rais-si": "lot-003-21"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 12) ---
C(Carte("rais-d-faux1", "003-07", "methodologie", "Faux positifs et probabilité", "single", 4,
    "Test positif chez un patient à très faible probabilité pré-test : risque ?",
    ["Faux positif"],
    ["Prévalence basse", "Valeur prédictive"],
    "Bayes",
    "Un examen n’est utile que s’il peut changer la décision. Chez un patient à très faible probabilité pré-test, un test positif donne beaucoup de faux positifs (valeur prédictive positive basse) ; on raisonne avec les rapports de vraisemblance.",
    SHS, saisie=unique("+Faux positif", "Faux négatif", "Vrai négatif", "Diagnostic confirmé d’emblée")))
C(Carte("rais-d-incid1", "003-07", "methodologie", "Risques d’un examen", "multi", 4,
    "Inconvénients possibles d’un examen complémentaire non indispensable ?",
    ["Irradiation, iatrogénie, incidentalomes, inconfort"],
    ["Découverte fortuite", "Cascade"],
    "Coût caché",
    "Tout examen a des risques : irradiation, iatrogénie (geste invasif, injection), inconfort, coût, découvertes fortuites (incidentalomes) qui entraînent une cascade d’examens. Il s’interprète selon sensibilité, spécificité et prévalence.",
    SHS, saisie=multiple("+Irradiation", "+Incidentalomes", "+Iatrogénie", "Baisse de la prévalence", "Hausse de la sensibilité")))
C(Carte("rais-d-repres1", "003-14", "prises-en-charge", "Représentations du patient", "single", 4,
    "Explication de la maladie construite par le patient lui-même : nom ?",
    ["Modèle explicatif profane"],
    ["Représentation", "Approche centrée"],
    "Croyances",
    "Le patient a ses propres représentations (modèle explicatif profane), attentes (diagnostic, soulagement, réassurance, certificat) et préférences, parfois différentes des besoins vus par le médecin. On les explore par questions ouvertes, écoute active et reformulation pour construire un projet partagé.",
    SHS, saisie=unique("+Modèle explicatif profane", "Effet nocebo", "Biais de confirmation", "Observance")))
C(Carte("rais-d-attent1", "003-14", "prises-en-charge", "Explorer les attentes", "multi", 4,
    "Attentes fréquentes d’un patient qui consulte ?",
    ["Diagnostic, soulagement, réassurance, certificat"],
    ["Demande explicite", "Écoute active"],
    "Pourquoi il vient",
    "Attentes fréquentes : un diagnostic, un soulagement, une réassurance, un traitement, un document (certificat). Les explorer évite les malentendus et améliore l’observance ; elles peuvent différer des priorités du médecin.",
    SHS, saisie=multiple("+Réassurance", "+Soulagement", "+Certificat", "Désaccord de principe", "Prescription d’examens inutiles")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("rais-n-col1", "003-15", "sante-publique", "Procédure collégiale", "single", 4,
    "Arrêt des traitements chez un patient inconscient : qui décide ?",
    ["Le médecin en charge"],
    ["Collégiale", "Claeys-Leonetti"],
    "Décideur",
    "Chez un patient hors d’état d’exprimer sa volonté, un arrêt ou une limitation des traitements ne peut être décidé qu’à l’issue d’une procédure collégiale (loi Claeys-Leonetti 2016) : avis motivé d’au moins un médecin consultant sans lien hiérarchique, recherche des directives anticipées, à défaut du témoignage de la personne de confiance, puis de la famille. La décision est prise par le médecin en charge du patient et inscrite au dossier.",
    CSP, saisie=unique("+Le médecin en charge", "La personne de confiance", "La famille à l’unanimité", "Le juge des tutelles")))
C(Carte("rais-n-col2", "003-15", "sante-publique", "Volonté du patient", "order", 5,
    "Patient inconscient : ordre de recherche de sa volonté ?",
    ["Directives anticipées", "Personne de confiance", "Famille ou proches"],
    ["Hiérarchie", "Témoignage"],
    "Ordre",
    "On recherche d’abord les directives anticipées, puis à défaut le témoignage de la personne de confiance, puis celui de la famille ou des proches.",
    HAS, saisie=ordre("Directives anticipées", "Personne de confiance", "Famille ou proches")))
C(Carte("rais-n-col3", "003-15", "sante-publique", "Avis consultant", "single", 5,
    "Procédure collégiale : avis requis ?",
    ["Médecin consultant indépendant"],
    ["Hiérarchie", "Motivé"],
    "Avis",
    "La procédure collégiale requiert l’avis motivé d’au moins un médecin appelé en qualité de consultant, sans lien hiérarchique avec le médecin en charge, et une concertation avec l’équipe soignante.",
    CSP, saisie=unique("+Médecin consultant indépendant", "Comité d’éthique national", "Juge des libertés", "Médecin-conseil de la CPAM")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("rais-r-rec1", "003-03", "methodologie", "Recommandations de bonne pratique", "truefalse", 4,
    "Recommandations de bonne pratique : vrai ou faux ?",
    ["Évaluer"],
    ["Experts", "Litige"],
    "Définition",
    "Propositions développées méthodiquement pour aider le praticien et le patient à rechercher les soins les plus appropriés dans des circonstances cliniques données ; méthodes : recommandations pour la pratique clinique, consensus formalisé ; déclaration des liens d’intérêts des experts. Non opposables : le médecin peut s’en écarter de façon argumentée, mais elles servent de référence en cas de litige.",
    HAS, saisie=vrai_faux("V Le médecin peut s’en écarter de façon argumentée | Le médecin ne peut pas s’en écarter", "V Référence possible en cas de litige | Sans valeur en cas de litige", "V Liens d’intérêts des experts déclarés | Liens d’intérêts des experts confidentiels")))
C(Carte("rais-r-dec1", "003-11", "methodologie", "Décision médicale", "multiple", 4,
    "Décision médicale : éléments intégrés ?",
    ["Données de la science", "Expertise du médecin", "Préférences du patient", "Contraintes du contexte"],
    ["Responsabilité", "Abstention"],
    "Définition",
    "Choix entre plusieurs options (y compris l’abstention), à un moment donné, en intégrant les données de la science, l’expertise du médecin, les préférences du patient et les contraintes du contexte ; elle engage la responsabilité du médecin.",
    HAS, saisie=multiple("+Données de la science", "+Expertise du médecin", "+Préférences du patient", "+Contraintes du contexte", "Avis de la famille prioritaire", "Coût pour l’établissement")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("rais-o-dem1", "003-06", "methodologie", "Démarche clinique", "order", 3,
    "Démarche clinique : ordre ?",
    ["Interrogatoire", "Examen physique", "Hypothèses hiérarchisées", "Examens ciblés"],
    ["Raisonnement", "Central"],
    "Démarche",
    "La démarche clinique : interrogatoire, examen physique, formulation d’hypothèses hiérarchisées, puis examens complémentaires ciblés ; l’examen clinique reste central.",
    SHS, saisie=ordre("Interrogatoire", "Examen physique", "Hypothèses hiérarchisées", "Examens ciblés")))
C(Carte("rais-o-tic1", "003-18", "methodologie", "Outils numériques en clinique", "truefalse", 3,
    "Outils numériques et décision clinique : vrai ou faux ?",
    ["Évaluer"],
    ["Coordination", "Erreurs"],
    "TICE",
    "Outils : messagerie sécurisée de santé, accès aux bases documentaires, applications de calcul de scores et d’adaptation à la fonction rénale, logiciels d’aide à la prescription ; ils améliorent la coordination mais exposent à des erreurs propres (alertes ignorées, saisie).",
    HAS, saisie=vrai_faux("V Messagerie sécurisée pour échanger des données | Messagerie personnelle acceptable", "V Erreurs propres possibles | Outils exempts d’erreurs", "V Aide au calcul de la fonction rénale | Calculs à éviter sur logiciel")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("rais-i-ebm1", "003-01", "methodologie", "Niveaux de preuve", "order", 3,
    "Niveaux de preuve : du plus élevé au plus faible ?",
    ["Méta-analyse d’essais randomisés", "Essai randomisé de faible puissance", "Étude cas-témoins", "Série de cas"],
    ["Grade", "HAS"],
    "Niveaux",
    "HAS : niveau 1 (essais randomisés de forte puissance, méta-analyses), niveau 2 (essais de faible puissance, études de cohorte), niveau 3 (cas-témoins), niveau 4 (séries de cas, études rétrospectives) ; l’EBM intègre aussi l’expérience clinique et les préférences du patient.",
    HAS, saisie=ordre("Méta-analyse d’essais randomisés", "Essai randomisé de faible puissance", "Étude cas-témoins", "Série de cas")))
C(Carte("rais-i-sty1", "003-04", "methodologie", "Styles de raisonnement clinique", "match", 4,
    "Raisonnement et description : appariez.",
    ["Appariement"],
    ["Système 1", "Système 2"],
    "Styles",
    "Hypothético-déductif : génération précoce d’hypothèses puis vérification. Bayésien : révision de la probabilité d’une maladie selon les résultats des tests. Reconnaissance de forme (pattern recognition) : rapide, intuitive (système 1), propre à l’expert. Exhaustif : collecte systématique de toutes les données, propre au novice. Système 2 : analytique.",
    SHS, saisie=appariement(("Hypothético-déductif", "Hypothèses précoces"), ("Bayésien", "Probabilité révisée"), ("Reconnaissance de forme", "Intuition de l’expert"), ("Exhaustif", "Collecte de toutes les données"))))
C(Carte("rais-i-dec1", "003-12", "methodologie", "Modèles de décision", "match", 3,
    "Modèle de décision et caractéristique : appariez.",
    ["Appariement"],
    ["Autonomie", "Options"],
    "Modèles",
    "Paternaliste : le médecin décide seul. Informatif (autonomiste) : le patient décide seul après information. Décision partagée : échange des données médicales du médecin et des préférences du patient, délibération et décision que les deux acceptent, surtout quand plusieurs options sont raisonnables ; outils d’aide à la décision pour le patient.",
    HAS, saisie=appariement(("Paternaliste", "Le médecin décide seul"), ("Autonomiste", "Le patient décide seul"), ("Partagé", "Décision acceptée par les deux"))))
C(Carte("rais-i-tic1", "003-19", "methodologie", "Démarche EBM avec les outils numériques", "order", 4,
    "Démarche EBM : étapes ?",
    ["Formuler une question PICO", "Rechercher les données", "Évaluer la qualité", "Appliquer au patient", "Évaluer sa pratique"],
    ["PubMed", "MeSH"],
    "Étapes",
    "Formuler une question PICO (patient, intervention, comparateur, outcome/critère), rechercher (recommandations, revues, puis littérature primaire ; PubMed avec mots-clés MeSH), évaluer la validité, appliquer au patient en tenant compte de ses préférences, puis évaluer sa propre pratique.",
    SHS, saisie=ordre("Formuler une question PICO", "Rechercher les données", "Évaluer la qualité", "Appliquer au patient", "Évaluer sa pratique")))
C(Carte("rais-i-tic2", "003-19", "methodologie", "Question PICO", "match", 3,
    "Lettre PICO et signification : appariez.",
    ["Appariement"],
    ["Question", "Recherche"],
    "PICO",
    "PICO : P patient ou population, I intervention, C comparateur, O outcome (critère de jugement).",
    SHS, saisie=appariement(("P", "Population"), ("I", "Intervention"), ("C", "Comparateur"), ("O", "Critère de jugement"))))

# --- couverture 2026-12 (vague 20) ---
C(Carte("rais-l-dec1", "003-16", "methodologie", "Analyse décisionnelle", "multiple", 4,
    "Analyse décisionnelle : composantes ?",
    ["Probabilités des événements", "Utilités des issues", "Analyse de sensibilité"],
    ["Arbre", "Choix"],
    "Composantes",
    "L’analyse décisionnelle modélise un choix par un arbre : options, événements possibles avec leurs probabilités et issues valorisées par leur utilité (préférences). L’option recommandée maximise l’utilité espérée ; une analyse de sensibilité teste la robustesse du résultat aux hypothèses. Elle fonde les évaluations médico-économiques.",
    SHS, saisie=multiple("+Probabilités des événements", "+Utilités des issues", "+Analyse de sensibilité", "Tirage au sort des patients", "Comparaison à un placebo")))
C(Carte("rais-l-dec2", "003-16", "methodologie", "Option recommandée", "unique", 4,
    "Arbre de décision : option retenue ?",
    ["Utilité espérée maximale"],
    ["Arbre", "Choix"],
    "Critère",
    "L’option recommandée est celle qui maximise l’utilité espérée (somme des utilités pondérées par les probabilités). L’analyse de sensibilité fait varier les hypothèses pour tester la robustesse de ce choix.",
    SHS, saisie=unique("+Utilité espérée maximale", "Coût le plus bas", "Probabilité de guérison la plus haute", "Option la plus utilisée par les experts")))
C(Carte("rais-l-sup1", "003-05", "methodologie", "Supports au raisonnement", "truefalse", 3,
    "Supports au raisonnement clinique : vrai ou faux ?",
    ["Évaluer"],
    ["Décision", "Outils"],
    "Supports",
    "Supports au raisonnement : systèmes d’aide à la décision informatisés, fiches de synthèse, aides cognitives (check-lists, algorithmes), discussion collégiale. Ils limitent les biais cognitifs mais ne remplacent pas le jugement clinique.",
    HAS, saisie=vrai_faux("V Limitent les biais cognitifs | Augmentent les biais cognitifs", "V Ne remplacent pas le jugement clinique | Se substituent au jugement clinique", "V La discussion collégiale en fait partie | La discussion collégiale en est exclue")))
C(Carte("rais-l-the2", "003-09", "prises-en-charge", "Objectifs thérapeutiques", "multiple", 3,
    "Objectifs possibles d’un traitement ?",
    ["Prévenir", "Soulager", "Retarder l’évolution"],
    ["Finalité", "Démarche"],
    "Objectifs",
    "Un traitement peut viser à guérir, prévenir, retarder l’évolution ou soulager ; l’abstention fait partie des options à évaluer. Le choix repose sur le rapport bénéfice/risque et les préférences du patient.",
    SHS, saisie=multiple("+Prévenir", "+Soulager", "+Retarder l’évolution", "Satisfaire le prescripteur", "Augmenter l’activité du service")))
C(Carte("rais-l-si1", "003-21", "sante-publique", "Système d’information hospitalier", "multiple", 3,
    "Système d’information de santé : exigences ?",
    ["Hébergement agréé des données", "Traçabilité des accès", "Terminologies communes"],
    ["Hôpital", "Informatique"],
    "Exigences",
    "Un système d’information hospitalier relie des applications (gestion administrative, dossier patient, prescription, laboratoire, imagerie) ; il exige l’hébergement agréé des données de santé (HDS), la traçabilité des accès, l’interopérabilité par des terminologies communes et la connexion au dossier médical partagé.",
    CSP, saisie=multiple("+Hébergement agréé des données", "+Traçabilité des accès", "+Terminologies communes", "Accès libre au personnel", "Stockage sur poste personnel")))
C(Carte("rais-l-pc1", "003-13", "sante-publique", "Personne de confiance", "truefalse", 3,
    "Personne de confiance : choix, accès et rôle, vrai ou faux ?",
    ["Évaluer"],
    ["Désignation", "Loi"],
    "Rôle",
    "La personne de confiance (parent, proche ou médecin traitant) est désignée par écrit ; elle accompagne le patient dans ses démarches et peut assister aux entretiens médicaux s’il le souhaite ; elle est consultée en priorité s’il est hors d’état d’exprimer sa volonté. Elle n’a pas accès au dossier de plein droit. La désignation est proposée lors de toute hospitalisation.",
    CSP, saisie=vrai_faux("V Peut être le médecin traitant | Ne peut pas être un médecin", "V Pas d’accès au dossier de plein droit | Accès au dossier de plein droit", "V Proposée lors de toute hospitalisation | Proposée en réanimation, pas ailleurs")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("rais-a-inf1", "003-08", "methodologie", "Bases d’information", "multiple", 3,
    "Bases d’information fiables pour décider ?",
    ["Recommandations de bonne pratique", "Résumés des caractéristiques du produit", "Méta-analyses"],
    ["Analyse critique", "Date"],
    "Sources",
    "Sources : recommandations de bonne pratique (HAS), RCP des médicaments, avis de la commission de la transparence, revues systématiques et méta-analyses. Toujours vérifier la date et faire une analyse critique.",
    HAS, saisie=multiple("+Recommandations de bonne pratique", "+Résumés des caractéristiques du produit", "+Méta-analyses", "Forums de patients", "Brochures promotionnelles")))
C(Carte("rais-a-inf2", "003-08", "methodologie", "Avis médicament HAS", "unique", 3,
    "Avis sur le service médical rendu : instance de la HAS ?",
    ["Commission de la transparence"],
    ["SMR", "ASMR"],
    "Médicament",
    "La commission de la transparence de la HAS évalue le service médical rendu et l’amélioration du SMR des médicaments en vue du remboursement ; ses avis sont des sources d’information utiles avec le RCP.",
    HAS, saisie=unique("+Commission de la transparence", "Comité économique des produits de santé", "Agence européenne du médicament", "Comité de protection des personnes")))
C(Carte("rais-a-aid1", "003-20", "methodologie", "Aide à la décision", "truefalse", 3,
    "Aide informatisée à la décision clinique : vrai ou faux ?",
    ["Évaluer"],
    ["Logiciel", "Alertes"],
    "Outils",
    "Les systèmes d’aide à la décision fournissent au clinicien des recommandations personnalisées à partir des données du patient (rappels de dépistage, calcul de scores, alertes d’interaction), parfois par algorithmes d’intelligence artificielle. Ils améliorent certaines pratiques mais exposent à la fatigue d’alerte.",
    HAS, saisie=vrai_faux("V Exposent à la fatigue d’alerte | Suppriment la fatigue d’alerte", "V Proposent des rappels de dépistage | Remplacent la décision du clinicien", "V Peuvent calculer des scores | Ne traitent que des données populationnelles")))
C(Carte("rais-a-eff1", "003-10", "methodologie", "Efficacité et efficience", "match", 3,
    "Efficacité et efficience, notion et définition : appariez.",
    ["Appariement"],
    ["Évaluation", "Mesure"],
    "Définitions",
    "Efficacité théorique : résultat en conditions idéales (essai). Effectivité : résultat en conditions réelles, chez des populations non sélectionnées, dépendant de l’observance. Efficience : résultat rapporté au coût. Utilité : résultat pondéré par la qualité de vie (QALY).",
    SHS, saisie=appariement(("Efficacité théorique", "Conditions idéales d’essai"), ("Effectivité", "Conditions réelles de soins"), ("Efficience", "Résultat rapporté au coût"), ("Utilité", "Année de vie pondérée par la qualité"))))
C(Carte("rais-a-eff2", "003-10", "methodologie", "Effectivité", "unique", 3,
    "Écart entre efficacité théorique et effectivité : facteur classique ?",
    ["Observance"],
    ["Pratique", "Réel"],
    "Effectivité",
    "L’effectivité (efficacité pratique) mesure le résultat en population non sélectionnée ; elle est souvent inférieure à l’efficacité théorique du fait d’une observance moindre, de comorbidités et de conditions d’usage moins contrôlées.",
    SHS, saisie=unique("+Observance", "Randomisation", "Double aveugle", "Calcul du nombre de sujets nécessaires")))
C(Carte("rais-a-con1", "003-22", "methodologie", "Controverse", "multiple", 3,
    "Controverse : caractéristiques ?",
    ["Acteurs aux positions opposées", "Espace public de discussion", "Clôture éventuelle"],
    ["Débat", "Désaccord"],
    "Définition",
    "Une controverse est un débat entre des acteurs aux positions opposées (scientifiques, citoyens, associations), dans un espace public de discussion, avec une clôture éventuelle par consensus ou nouvelles données.",
    SHS, saisie=multiple("+Acteurs aux positions opposées", "+Espace public de discussion", "+Clôture éventuelle", "Limitée aux experts", "Tranchée par un juge")))
C(Carte("rais-a-con2", "003-22", "methodologie", "Acteurs d’une controverse", "truefalse", 3,
    "Controverse : vrai ou faux ?",
    ["Évaluer"],
    ["Débat", "Public"],
    "Acteurs",
    "La controverse mobilise des scientifiques, mais aussi des citoyens, des associations, des médias et des institutions ; elle se déroule dans un espace public et peut se clore ou rester ouverte.",
    SHS, saisie=vrai_faux("V Implique des associations | Implique des scientifiques seulement", "V Se déroule en public | Se déroule à huis clos", "V Peut rester ouverte | Se clôt dès sa publication")))
C(Carte("rais-a-dyn1", "003-17", "methodologie", "Dynamiques décisionnelles", "truefalse", 3,
    "Modèle des dynamiques décisionnelles : vrai ou faux ?",
    ["Évaluer"],
    ["Processus", "Temps"],
    "Modèle",
    "Le modèle des dynamiques décisionnelles voit la décision comme un processus évolutif plutôt qu’unique : elle est influencée par le contexte et les nouvelles informations, implique médecins, soignants, patient et proches, et doit être tracée.",
    SHS, saisie=vrai_faux("V Décision évolutive dans le temps | Décision figée dès le départ", "V Influencée par le contexte | Indépendante du contexte", "V Doit être tracée | Reste orale")))
C(Carte("rais-a-csa1", "003-23", "methodologie", "Controverse en santé", "multiple", 3,
    "Controverse en santé : particularités ?",
    ["Enjeux vitaux individuels", "Conflits d’intérêts réels", "Rôle actif des patients"],
    ["Épidémie", "Médicament"],
    "Spécificités",
    "En santé, la controverse porte sur des enjeux vitaux individuels (traitements discutés pendant une épidémie, médicaments retirés), avec des conflits d’intérêts réels et un rôle actif des associations de patients ; le médecin doit expliquer l’état des connaissances et ses incertitudes.",
    SHS, saisie=multiple("+Enjeux vitaux individuels", "+Conflits d’intérêts réels", "+Rôle actif des patients", "Absence d’incertitude", "Débat réservé à l’Académie")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("rais-w2-rep1", "003-14", "methodologie", "Représentations et attentes du patient", "truefalse", 2,
    "Représentations et attentes du patient : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Consultation", "Décision partagée"],
    "Approche centrée",
    "Le patient a ses propres représentations de la maladie, attentes, préférences et demandes, qui peuvent différer des besoins identifiés par le médecin. L’approche centrée sur le patient les explore par des questions ouvertes et la reformulation pour construire un projet partagé. Les explorer évite les malentendus et améliore l’adhésion.",
    HAS, saisie=vrai_faux("V Elles peuvent différer des priorités du médecin | Elles coïncident avec les priorités du médecin", "V Explorées par des questions ouvertes | Explorées par des questions fermées d’abord", "V Les explorer améliore l’adhésion | Les explorer allonge la consultation sans bénéfice")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("rais-x2-vpp1", "003-07", "methodologie", "Examens et prévalence faible", "unique", 2,
    "Test demandé dans une population à faible prévalence : conséquence ?",
    ["Valeur prédictive positive basse"],
    ["Raisonnement", "Probabilité"],
    "Prévalence",
    "Quand la probabilité pré-test est faible, la valeur prédictive positive est basse : nombreux faux positifs, qui entraînent une cascade d’examens, parfois invasifs. On raisonne avec les rapports de vraisemblance selon le contexte clinique.",
    SHS, saisie=unique("+Valeur prédictive positive basse", "Valeur prédictive négative basse", "Sensibilité diminuée", "Spécificité augmentée")))
C(Carte("rais-x2-dec1", "003-11", "methodologie", "Décision médicale", "truefalse", 2,
    "Décision médicale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Raisonnement", "Patient"],
    "Choix",
    "La décision médicale est un choix diagnostique ou thérapeutique, y compris l’abstention, pris à un moment donné ; elle engage la responsabilité du médecin et se construit avec le patient (décision partagée).",
    SHS, saisie=vrai_faux("V L’abstention est une décision | L’abstention n’est pas une décision", "V Construite avec le patient | Prise par le médecin sans le patient", "V Engage la responsabilité du médecin | N’engage pas la responsabilité du médecin")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("rais-d3-casc1", "003-07", "methodologie", "Examen non indispensable : risques", "multiple", 2,
    "Examen complémentaire non indispensable : inconvénients ?",
    ["Cascade d’examens", "Faux positifs", "Geste invasif secondaire"],
    ["Prescription", "Pertinence"],
    "Inconvénients",
    "Prescrire un examen : il doit modifier la prise en charge ; on raisonne avec les rapports de vraisemblance selon le contexte clinique (probabilité pré-test) ; un examen non indispensable expose aux faux positifs qui entraînent une cascade d’examens, à un geste invasif, à l’irradiation, aux découvertes fortuites, au retard et au coût.",
    HAS, saisie=multiple("+Cascade d’examens", "+Faux positifs", "+Geste invasif secondaire", "Meilleure valeur prédictive positive", "Diagnostic toujours plus rapide")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("rais-e3-hyp1", "003-06", "methodologie", "Démarche hypothético-déductive", "order", 2,
    "Démarche clinique hypothético-déductive : étapes dans l’ordre ?",
    ["Ordre"],
    ["Raisonnement", "Clinique"],
    "Étapes",
    "Démarche clinique : recueil des premiers indices (motif, terrain), génération précoce d’hypothèses, recherche orientée d’arguments à l’interrogatoire et à l’examen, hiérarchisation des hypothèses, examens complémentaires ciblés, puis décision ; biais cognitifs : ancrage, disponibilité, clôture prématurée.",
    SHS, saisie=ordre("Recueil des premiers indices", "Génération d’hypothèses", "Recherche orientée d’arguments", "Examens complémentaires ciblés")))
C(Carte("rais-e3-ebm1", "003-01", "methodologie", "EBM : trois piliers", "multiple", 1,
    "Médecine fondée sur les preuves : composantes ?",
    ["Données de la recherche", "Expertise du clinicien", "Préférences du patient"],
    ["Décision", "Preuves"],
    "Composantes",
    "La médecine fondée sur les preuves (EBM) intègre les meilleures données de la recherche clinique, l’expertise du clinicien et les préférences et valeurs du patient ; niveaux de preuve : méta-analyses d’essais randomisés et grands essais (niveau 1) jusqu’aux séries de cas et avis d’experts (niveau 4) ; grades HAS A, B, C et accord d’experts.",
    HAS, saisie=multiple("+Données de la recherche", "+Expertise du clinicien", "+Préférences du patient", "Avis du laboratoire fabricant", "Publicité")))
C(Carte("rais-e3-base1", "003-08", "methodologie", "Bases d’information", "match", 2,
    "Ressource et contenu : appariez.",
    ["Appariement"],
    ["Information", "Médicament"],
    "Ressources",
    "Bases d’information : Cochrane (revues systématiques), PubMed/Medline (littérature biomédicale), base de données publique des médicaments (RCP, notices), recommandations HAS, Thériaque et Vidal (monographies), CRAT (médicaments et grossesse) ; avis de la commission de la transparence sur le SMR et l’ASMR.",
    HAS, saisie=appariement(("Cochrane", "Revues systématiques"), ("CRAT", "Médicaments et grossesse"), ("Base publique des médicaments", "RCP et notices"), ("PubMed", "Littérature biomédicale"))))
C(Carte("rais-e3-log1", "003-09", "methodologie", "Logique thérapeutique", "multiple", 2,
    "Choix d’un traitement : éléments de la balance bénéfice-risque ?",
    ["Efficacité sur un critère clinique", "Effets indésirables", "Interactions médicamenteuses"],
    ["Traitement", "Décision"],
    "Balance",
    "Logique thérapeutique : définir l’objectif (guérir, prévenir, soulager, retarder), lister les options (dont l’abstention), évaluer la balance bénéfice-risque (efficacité démontrée sur un critère clinique, effets indésirables, terrain, interactions, contraintes, coût), décision partagée avec le patient, réévaluation programmée.",
    HAS, saisie=multiple("+Efficacité sur un critère clinique", "+Effets indésirables", "+Interactions médicamenteuses", "Notoriété de la molécule", "Couleur du comprimé")))
C(Carte("rais-e3-si1", "003-21", "sante-publique", "Système d’information de santé", "match", 2,
    "Élément du numérique en santé et fonction : appariez.",
    ["Appariement"],
    ["Numérique", "Informatique"],
    "Fonctions",
    "Architecture des systèmes d’information de santé : identifiant national de santé (INS : identification unique du patient), dossier médical partagé (Mon espace santé), messagerie sécurisée de santé (MSSanté : échanges entre professionnels), hébergeur de données de santé certifié (HDS), interopérabilité (normes HL7, CI-SIS).",
    SHS, saisie=appariement(("INS", "Identifier le patient de façon unique"), ("MSSanté", "Échanges sécurisés entre soignants"), ("Hébergeur HDS", "Stockage certifié des données"), ("DMP", "Dossier partagé du patient"))))
C(Carte("rais-e3-dec1", "003-16", "methodologie", "Analyse décisionnelle", "truefalse", 3,
    "Analyse décisionnelle formelle : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Décision", "Modèle"],
    "Analyse",
    "L’analyse décisionnelle formalise un choix à l’aide d’un arbre de décision : nœuds décisionnels (options), nœuds de chance (événements avec leurs probabilités), utilités des issues (QALY, préférences) ; on retient l’option de plus grande utilité espérée ; analyse de sensibilité pour tester la robustesse.",
    SHS, saisie=vrai_faux("V Probabilités et utilités | Probabilités seules", "V Utilité espérée maximale retenue | Coût minimal retenu", "F Pas d’analyse de sensibilité | Analyse de sensibilité recommandée")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("rais-j3-exc1", "003-07", "methodologie", "Examens complémentaires : raisonnement", "truefalse", 2,
    "Prescrire un examen complémentaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Probabilité", "Test"],
    "Bayes",
    "Un examen complémentaire n’est utile que si son résultat peut modifier la probabilité diagnostique de façon à changer la décision ; on raisonne avec les rapports de vraisemblance selon le contexte clinique (sensibilité, spécificité, prévalence) ; un test positif chez un patient à très faible probabilité donne beaucoup de faux positifs ; tenir compte des risques (irradiation, injection).",
    SHS, saisie=vrai_faux("V Utile s’il peut changer la décision | Utile quelle que soit la décision", "V Faible probabilité : nombreux faux positifs | Faible probabilité : nombreux vrais positifs", "F Prévalence sans influence sur l’interprétation | Prévalence influençant l’interprétation")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("rais-k3-ther1", "003-09", "methodologie", "Logique thérapeutique", "truefalse", 2,
    "Logique de la décision thérapeutique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Décision", "Patient"],
    "Bénéfice/risque",
    "Un traitement peut viser à guérir, soulager, prévenir ; recenser les options, y compris l’abstention, évaluer pour chacune le rapport bénéfice/risque selon les données de la science, tenir compte des comorbidités et de la faisabilité, puis choisir avec le patient en tenant compte de ses préférences.",
    SHS, saisie=vrai_faux("V Abstention parmi les options | Abstention exclue des options", "V Choix partagé avec le patient | Choix imposé par le médecin", "F Préférences du patient sans place | Préférences du patient prises en compte")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("rais-u3-inc1", "003-02", "methodologie", "Incertitude médicale : attitude", "unique", 2,
    "Incertitude diagnostique persistante : attitude recommandée envers le patient ?",
    ["L’expliquer et décider ensemble"],
    ["Décision", "Incertitude"],
    "Attitude",
    "Savoirs (scientifiques, expérientiels, profanes), connaissances (savoirs appropriés et mobilisables) et incertitude (inhérente à la médecine : limites des connaissances, variabilité individuelle, données incomplètes) ; l’incertitude se partage avec le patient en l’expliquant, elle se gère par la réévaluation et la décision partagée.",
    HAS, saisie=unique("+L’expliquer et décider ensemble", "La taire pour rassurer", "Multiplier les examens jusqu’à certitude", "Différer toute décision")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-003-01", "003-02", "sante-publique", "Compétence médicale", "unique", 3,
    "Poser une perfusion avec adresse : quel type de savoir ?",
    ["Savoir-faire"],
    ["Geste", "Entraînement"],
    "Santé publique",
    "Le savoir-être désigne les attitudes, le savoir les connaissances.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Référentiel, item 3", "https://www.ecn-shs.fr"), saisie=unique("+Savoir-faire", "Savoir théorique", "Savoir-être", "Métacognition")))
C(Carte("v70-003-02", "003-03", "sante-publique", "Recommandations", "unique", 5,
    "S’écarter d’une recommandation : quelle obligation pour le médecin ?",
    ["Justifier son choix"],
    ["Dossier médical", "Situation particulière"],
    "Santé publique",
    "La recommandation guide, mais le soin reste adapté au patient.",
    ("HAS · Élaboration de recommandations de bonne pratique et niveaux de preuve (2013) ; patient et professionnels de santé : décider ensemble (2013)", "https://www.has-sante.fr"), saisie=unique("+Justifier son choix", "Demander l’accord de la HAS", "Changer de service", "Faire signer une décharge")))
C(Carte("v70-003-03", "003-04", "methodologie", "Raisonnement clinique", "unique", 4,
    "Reconnaître un zona d’un seul regard : quel raisonnement ?",
    ["Non analytique"],
    ["Expérience", "Rapidité"],
    "Principe",
    "Il est rapide mais expose aux erreurs d’ancrage.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Référentiel, item 3", "https://www.ecn-shs.fr"), saisie=unique("+Non analytique", "Hypothético-déductif", "Bayésien", "Exhaustif")))
C(Carte("v70-003-04", "003-12", "sante-publique", "Relation médecin-patient", "unique", 3,
    "Médecin qui décide seul « pour le bien » du malade : quel modèle ?",
    ["Paternaliste"],
    ["Information minimale", "Modèle ancien"],
    "Santé publique",
    "La loi de 2002 l’a remplacé par une décision partagée.",
    ("HAS · Élaboration de recommandations de bonne pratique et niveaux de preuve (2013) ; patient et professionnels de santé : décider ensemble (2013)", "https://www.has-sante.fr"), saisie=unique("+Paternaliste", "Informatif", "Consumériste", "Autonomiste")))
C(Carte("v70-003-05", "003-13", "sante-publique", "Personne de confiance", "unique", 4,
    "Comment désigner une personne de confiance ?",
    ["Par écrit cosigné"],
    ["Révocable", "Accord de la personne"],
    "Santé publique",
    "Le document est signé par le patient et la personne choisie.",
    ("Code de la santé publique · Art. L1111-6 (personne de confiance), L1110-5-1 et R4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Par écrit cosigné", "Oralement devant témoin", "Par acte notarié", "Par le juge")))
C(Carte("v70-003-06", "003-18", "sante-publique", "Outils numériques", "unique", 6,
    "Logiciel qui aide au diagnostic : quelle certification est obligatoire ?",
    ["Marquage CE"],
    ["Dispositif médical", "Règlement européen"],
    "Santé publique",
    "Un logiciel à visée diagnostique est un dispositif médical.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Référentiel, item 3", "https://www.ecn-shs.fr"), saisie=unique("+Marquage CE", "Label bio", "Norme NF", "Visa de l’Ordre")))
C(Carte("v71-003-01", "003-03", "sante-publique", "Sortir du sentier balisé", "unique", 1,
    "Traitement différent de celui conseillé par la HAS : que doit pouvoir faire le prescripteur ?",
    ["Justifier son choix"],
    ["Intérêt du patient", "Raisons notées au dossier"],
    "Obligation",
    "Les raisons sont notées au dossier.",
    ("HAS · Élaboration de recommandations de bonne pratique et niveaux de preuve (2013) ; patient et professionnels de santé : décider ensemble (2013)", "https://www.has-sante.fr"), saisie=unique("+Justifier son choix", "Demander l’accord du préfet", "Avertir la presse", "Suspendre le remboursement")))
C(Carte("v71-003-02", "003-18", "sante-publique", "Un programme sous contrôle", "unique", 2,
    "Algorithme qui lit les mammographies, vendu en Europe : que doit-il porter ?",
    ["Marquage CE"],
    ["Dispositif médical numérique", "Classe selon le risque"],
    "Certification",
    "C’est un dispositif médical, classé selon son risque.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Référentiel, item 3", "https://www.ecn-shs.fr"), saisie=unique("+Marquage CE", "Label bio", "Brevet américain", "Visa publicitaire")))
C(Carte("v71-003-03", "003-05", "mecanismes", "Deux têtes valent mieux", "unique", 1,
    "Raisonnement clinique bloqué : quel recours humain peut soutenir le médecin ?",
    ["Le second avis d’un confrère"],
    ["Collégialité", "RCP"],
    "Recours",
    "Il aide à sortir d’une fermeture prématurée du raisonnement.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Référentiel, item 3", "https://www.ecn-shs.fr"), saisie=unique("+Le second avis d’un confrère", "Le dossier pharmaceutique", "Le moteur de recherche du patient", "Le devis de l’assurance")))
C(Carte("v71-003-04", "003-05", "mecanismes", "Les pièges de l’intuition", "unique", 2,
    "À quoi servent les supports au raisonnement clinique ?",
    ["Ils limitent les biais cognitifs"],
    ["Ancrage", "Confirmation"],
    "But",
    "Ils complètent le jugement clinique.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Référentiel, item 3", "https://www.ecn-shs.fr"), saisie=unique("+Ils limitent les biais cognitifs", "Ils remplacent l’interrogatoire", "Ils suppriment toute incertitude", "Ils raccourcissent l’examen")))
C(Carte("v71-003-05", "003-05", "mecanismes", "Un arbre pour décider", "unique", 2,
    "Quel outil de raisonnement clinique enchaîne des branches « oui » et « non » ?",
    ["Un algorithme décisionnel"],
    ["Si… alors", "Protocole"],
    "Outil",
    "Il guide, sans remplacer le jugement du clinicien.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Référentiel, item 3", "https://www.ecn-shs.fr"), saisie=unique("+Un algorithme décisionnel", "Un registre de naissances", "Une courbe de survie", "Un photolangage")))
C(Carte("v71-003-06", "003-19", "methodologie", "La troisième lettre", "unique", 1,
    "Lettre C de PICO : que signifie-t-elle ?",
    ["Le comparateur"],
    ["Placebo", "Traitement de référence"],
    "Signification",
    "P désigne la population, I l’intervention.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Référentiel, item 3", "https://www.ecn-shs.fr"), saisie=unique("+Le comparateur", "Le consentement", "Le coût", "Le calendrier")))
C(Carte("v71-003-07", "003-19", "methodologie", "La dernière lettre", "unique", 1,
    "Lettre O de PICO : que signifie-t-elle ?",
    ["Le critère de jugement"],
    ["Outcome", "Mortalité à un an"],
    "Signification",
    "I désigne l’intervention étudiée.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Référentiel, item 3", "https://www.ecn-shs.fr"), saisie=unique("+Le critère de jugement", "L’opérateur", "L’organisation", "L’origine des fonds")))
C(Carte("v71-003-08", "003-14", "sante-publique", "Derrière un symptôme banal", "unique", 4,
    "Attentes d’un patient qui consulte pour un symptôme bénin : que cherche-t-il ?",
    ["Une réassurance"],
    ["Peur du cancer", "Examen complet"],
    "Attente",
    "Soulagement, explication et certificat sont d’autres motifs.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Référentiel, item 3", "https://www.ecn-shs.fr"), saisie=unique("+Une réassurance", "Une hospitalisation", "Un avis chirurgical", "Un second dossier")))
C(Carte("v71-003-09", "003-15", "sante-publique", "Après la réunion", "unique", 4,
    "Limitation de soins au terme de la procédure collégiale : qui la signe ?",
    ["Le médecin en charge"],
    ["Motivée par écrit", "Dossier du patient"],
    "Décideur",
    "La personne de confiance est entendue, elle ne tranche pas.",
    ("Code de la santé publique · Art. L1111-6 (personne de confiance), L1110-5-1 et R4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Le médecin en charge", "Le directeur de l’hôpital", "Le juge des tutelles", "Le conjoint")))
C(Carte("v71-003-10", "003-15", "sante-publique", "Un regard extérieur", "unique", 5,
    "Arrêt de réanimation envisagé : quel avis extérieur à l’équipe faut-il ?",
    ["Médecin consultant indépendant"],
    ["Sans lien hiérarchique", "Examen du dossier"],
    "Avis requis",
    "L’équipe soignante est aussi concertée.",
    ("Code de la santé publique · Art. L1111-6 (personne de confiance), L1110-5-1 et R4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Médecin consultant indépendant", "Psychologue du service", "Représentant des usagers", "Avocat de l’hôpital")))
C(Carte("v71-003-11", "003-15", "sante-publique", "Une volonté écrite", "unique", 5,
    "Patient inconscient : quelle trace de sa volonté chercher en premier ?",
    ["Directives anticipées"],
    ["Dossier médical partagé", "Priment sur les proches"],
    "Source",
    "À défaut, on interroge la personne de confiance, puis la famille.",
    ("Code de la santé publique · Art. L1111-6 (personne de confiance), L1110-5-1 et R4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Directives anticipées", "Avis du voisin", "Carnet de vaccination", "Contrat d’assurance")))
C(Carte("v71-003-12", "003-14", "signes", "La théorie du malade", "unique", 4,
    "« C’est le froid qui m’a donné ça » : comment nommer cette théorie personnelle ?",
    ["Modèle explicatif profane"],
    ["Culture et entourage", "À explorer"],
    "Terme",
    "La connaître aide à négocier le traitement.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Référentiel, item 3", "https://www.ecn-shs.fr"), saisie=unique("+Modèle explicatif profane", "Déni de la maladie", "Alliance thérapeutique", "Bénéfice secondaire")))
C(Carte("v71-003-13", "003-04", "mecanismes", "Une seconde suffit", "unique", 4,
    "ECG d’infarctus reconnu en une seconde par un expert : quel raisonnement ?",
    ["Non analytique"],
    ["Reconnaissance de forme", "Expérience"],
    "Raisonnement",
    "Rapide, il expose à la fermeture prématurée.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Référentiel, item 3", "https://www.ecn-shs.fr"), saisie=unique("+Non analytique", "Hypothético-déductif", "Bayésien", "Exhaustif")))
C(Carte("v71-003-14", "003-11", "methodologie", "Ce que le soignant met sur la table", "unique", 4,
    "Décision médicale partagée : quel élément le médecin apporte-t-il ?",
    ["Les données de la science"],
    ["Essais et recommandations", "Expertise clinique"],
    "Élément",
    "Le patient apporte ses préférences et son mode de vie.",
    ("Collège des enseignants de sciences humaines et sociales en médecine et santé · Référentiel, item 3", "https://www.ecn-shs.fr"), saisie=unique("+Les données de la science", "Le vécu de la maladie", "Les valeurs personnelles", "Les attentes de l’entourage")))
C(Carte("v71-003-15", "003-13", "sante-publique", "La parole ne suffit pas", "unique", 4,
    "Personne de confiance choisie à l’oral : que manque-t-il pour la désigner valablement ?",
    ["Un écrit cosigné"],
    ["Révocable à tout moment", "Dans le dossier"],
    "Condition",
    "Elle peut être désignée à l’occasion de toute hospitalisation.",
    ("Code de la santé publique · Art. L1111-6 (personne de confiance), L1110-5-1 et R4127-37-2 (procédure collégiale)", "https://www.legifrance.gouv.fr"), saisie=unique("+Un écrit cosigné", "Un témoin médical", "Un acte notarié", "Un accord du juge")))
