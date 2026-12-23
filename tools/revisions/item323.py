"""Item 323 · Analyser et utiliser les résultats des études cliniques (EBM, niveaux de preuve)."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNPRT = ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 323 Analyse critique et niveaux de preuve", "https://pharmacomedicale.org")
HAS = ("HAS · Niveau de preuve et gradation des recommandations de bonne pratique (2013)", "https://www.has-sante.fr")
CONSORT = ("CONSORT 2010 · Schulz KF et al. BMJ 2010;340:c332", "https://doi.org/10.1136/bmj.c332")

LOT = Lot(items=[323], theme={323: "prevention"}, icone={323: "study"}, etiquette={323: "Médecine fondée sur les preuves"})
C = LOT.cartes.append

C(Carte("ebm-definition", "323-01", "methodologie", "Médecine fondée sur les preuves", "multi", 1,
    "Quelles composantes intègre la médecine fondée sur les preuves (EBM) ?",
    ["Preuves, expertise clinique, préférences du patient"],
    ["Trois piliers", "Sackett"],
    "Définition de l’EBM",
    "L’evidence-based medicine (Sackett, 1996) est l’utilisation consciencieuse, explicite et judicieuse des meilleures données actuelles de la recherche pour la prise en charge de chaque patient. Elle intègre trois composantes : les meilleures preuves scientifiques disponibles, l’expertise clinique du médecin, les valeurs et préférences du patient (décision partagée). Sa finalité : choisir l’intervention au meilleur rapport bénéfice/risque pour ce patient. L’évaluation thérapeutique vise à démontrer l’efficacité et la tolérance d’une intervention, médicamenteuse ou non.",
    CNPRT, saisie=multiple("+Meilleures données de la recherche", "+Expertise clinique du médecin", "+Préférences du patient", "Avis de l’industriel", "Habitudes du service")))
C(Carte("ebm-non-medic", "323-02", "methodologie", "Évaluer une thérapeutique non médicamenteuse", "truefalse", 2,
    "Évaluation d’une thérapeutique, médicamenteuse ou non : vrai ou faux ?",
    ["Essai randomisé contrôlé, même exigence"],
    ["Chirurgie", "Insu"],
    "Évaluer une thérapeutique",
    "Toute intervention (médicament, chirurgie, dispositif, psychothérapie, kinésithérapie, éducation) doit être évaluée avec la même exigence : essai comparatif randomisé, critère de jugement cliniquement pertinent. Les thérapeutiques non médicamenteuses posent des difficultés propres : insu du patient et de l’opérateur souvent impossible (on garde un évaluateur en aveugle), effet opérateur et courbe d’apprentissage, standardisation de l’intervention, choix du comparateur (traitement simulé). On peut alors randomiser par centre ou par opérateur (essais en grappes).",
    CNPRT, saisie=vrai_faux("V L’essai randomisé reste la référence pour une chirurgie | L’essai randomisé est impossible pour une chirurgie", "V L’insu de l’évaluateur peut compenser l’absence d’insu du patient | L’insu de l’évaluateur est inutile sans insu du patient", "V L’expérience de l’opérateur peut biaiser les résultats | L’expérience de l’opérateur n’influence pas les résultats", "F Une technique chirurgicale n’a pas besoin d’essai comparatif | Une technique chirurgicale doit être évaluée par un essai comparatif", "F Une série de cas suffit à démontrer l’efficacité | Une série de cas ne suffit pas à démontrer l’efficacité")))
C(Carte("ebm-meta", "323-03", "methodologie", "Principes de la méta-analyse", "order", 2,
    "Classez les étapes d’une méta-analyse d’essais dans l’ordre.",
    ["Question, recherche exhaustive, sélection, synthèse"],
    ["Revue systématique", "Hétérogénéité"],
    "Méta-analyse",
    "Une méta-analyse combine statistiquement les résultats de plusieurs essais répondant à la même question, au sein d’une revue systématique : question précise (PICO) et protocole enregistré (PROSPERO), recherche exhaustive (plusieurs bases, littérature grise, essais non publiés : biais de publication évalué par le funnel plot), sélection sur critères prédéfinis, évaluation de la qualité et extraction en double, analyse (forest plot, estimation globale pondérée, hétérogénéité I², modèle fixe ou aléatoire). Référentiel de rédaction : PRISMA.",
    CNPRT, saisie=ordre("Formuler la question et le protocole", "Rechercher de façon exhaustive les essais", "Sélectionner les essais selon des critères prédéfinis", "Évaluer la qualité et extraire les données", "Combiner les résultats et étudier l’hétérogénéité")))
C(Carte("ebm-pharmacoepi", "323-04", "methodologie", "Études de pharmaco-épidémiologie", "multi", 2,
    "Pourquoi réaliser des études de pharmaco-épidémiologie après la mise sur le marché ?",
    ["Effets rares, populations exclues, vie réelle"],
    ["Après l’AMM", "Grands effectifs"],
    "Pharmaco-épidémiologie",
    "La pharmaco-épidémiologie étudie l’usage et les effets des médicaments en population, en vie réelle, par des études observationnelles (cohortes, cas-témoins, bases médico-administratives comme le SNDS). Justification : les essais avant AMM portent sur peu de patients, sélectionnés (exclusion des sujets âgés, femmes enceintes, polymédiqués), pendant une durée courte : ils ne détectent pas les effets indésirables rares ou retardés ni le mésusage. Interprétation prudente : biais d’indication et facteurs de confusion, association et non causalité.",
    CNPRT, saisie=multiple("+Détecter des effets indésirables rares", "+Étudier des populations exclues des essais", "+Décrire l’usage en vie réelle", "+Repérer le mésusage", "Démontrer l’efficacité avant l’AMM", "Fixer le prix du médicament")))
C(Carte("ebm-placebo-nocebo", "323-05", "mecanismes", "Effets placebo et nocebo", "sort", 1,
    "Classez chaque observation : effet placebo ou effet nocebo ?",
    ["Nausées sous comprimé inerte → nocebo"],
    ["Attente négative", "Bras témoin"],
    "Effets placebo et nocebo",
    "Effet placebo : effet favorable observé après administration d’un traitement, non attribuable à son action pharmacologique (attentes, conditionnement, relation soignant-patient). Effet nocebo : effet défavorable (effets indésirables) dans les mêmes conditions, lié aux attentes négatives (lecture de la notice, information sur les effets indésirables). Dans un essai, les deux s’observent dans le bras placebo : c’est pourquoi seule la comparaison avec le groupe témoin permet d’attribuer un effet ou un effet indésirable au traitement.",
    CNPRT, saisie=tri("Effet placebo", "Effet nocebo",
        a=["Baisse de la douleur sous comprimé inerte", "Amélioration du sommeil sous gélule de lactose"],
        b=["Nausées sous comprimé inerte", "Céphalées après lecture de la notice du placebo"])))
C(Carte("ebm-placebo-role", "323-06", "methodologie", "Définition et rôle du placebo", "multi", 1,
    "Quel est le rôle d’un placebo dans un essai thérapeutique ?",
    ["Permettre l’insu et isoler l’effet propre"],
    ["Indiscernable", "Comparateur"],
    "Rôle du placebo",
    "Un placebo est une préparation dépourvue d’activité pharmacologique propre, indiscernable du traitement testé (forme, goût, couleur, voie, schéma d’administration). Dans un essai, il permet le double insu et l’estimation de l’effet propre du traitement en contrôlant l’effet placebo, l’évolution naturelle de la maladie, la régression à la moyenne et les traitements associés. Son usage n’est éthique que s’il n’existe pas de traitement de référence efficace ou s’il est donné en plus du traitement standard (add-on).",
    CNPRT, saisie=multiple("+Permettre le maintien de l’insu", "+Contrôler l’évolution naturelle de la maladie", "+Contrôler la régression à la moyenne", "+Estimer l’effet propre du traitement", "Remplacer un traitement efficace existant dans une maladie grave", "Améliorer la vitesse d’inclusion")))
C(Carte("ebm-placebo-facteurs", "323-07", "mecanismes", "Facteurs de l’effet placebo", "multi", 3,
    "Quels facteurs augmentent l’effet placebo ?",
    ["Attentes, relation médecin-patient, forme galénique"],
    ["Mode d’administration", "Attentes"],
    "Mécanismes de l’effet placebo",
    "Mécanismes : attentes du patient (suggestion), conditionnement pavlovien, libération d’opioïdes endogènes (effet antagonisé par la naloxone) et de dopamine. Facteurs favorisants : qualité de la relation et conviction du soignant, symptômes subjectifs (douleur, anxiété, sommeil, nausées), voie injectable plus que orale, gros comprimé coloré, prix élevé, nom de marque, nombre de prises, antécédent de réponse favorable. Il n’existe pas de « profil » de patient placebo-répondeur stable.",
    CNPRT, saisie=multiple("+Relation de confiance avec le soignant", "+Administration par injection", "+Prix élevé annoncé", "+Symptôme subjectif comme la douleur", "Profil de personnalité suggestible constant", "Gratuité totale annoncée")))
C(Carte("ebm-sources", "323-08", "methodologie", "Sources d’information thérapeutique", "match", 2,
    "Associez chaque source à son type de littérature.",
    ["Essai publié → littérature primaire"],
    ["Primaire", "Tertiaire"],
    "Sources d’informations",
    "Littérature primaire : publications originales (essais, cohortes) dans des revues à comité de lecture. Secondaire : synthèses de la littérature primaire (revues systématiques, méta-analyses, recommandations de bonne pratique de la HAS, revues de type Prescrire). Tertiaire : ouvrages de référence et bases synthétiques (manuels, Vidal, résumé des caractéristiques du produit, bases de données sur le médicament). Apprécier la pertinence : indépendance de la source, méthodologie, date, liens d’intérêts.",
    CNPRT, saisie=appariement(("Essai randomisé publié dans une revue à comité de lecture", "Littérature primaire"), ("Méta-analyse Cochrane", "Littérature secondaire"), ("Manuel ou base de données sur les médicaments", "Littérature tertiaire"))))
C(Carte("ebm-liens-interet", "323-09", "sante-publique", "Liens d’intérêts", "truefalse", 1,
    "Liens d’intérêts et information médicale : vrai ou faux ?",
    ["Déclaration publique obligatoire, base Transparence"],
    ["Transparence", "Biais"],
    "Liens d’intérêts",
    "Un lien d’intérêts est une relation (financière, professionnelle, familiale) susceptible d’influencer le jugement. Ils doivent être déclarés (publications, interventions, experts) ; en France, les avantages et conventions entre industriels et professionnels de santé sont publics sur la base Transparence Santé (loi Bertrand, 2011). Les études financées par l’industrie concluent plus souvent en faveur du produit (choix du comparateur, du critère, publication sélective). Un lien d’intérêts ne rend pas une étude fausse, mais impose une lecture plus critique.",
    CNPRT, saisie=vrai_faux("V Ils doivent être déclarés dans les publications | Ils restent confidentiels", "V La base Transparence Santé est publique | La base Transparence Santé est réservée aux autorités", "V Les études financées par l’industrie concluent plus souvent favorablement | Les études financées par l’industrie concluent plus souvent défavorablement", "F Un lien d’intérêts invalide automatiquement une étude | Un lien d’intérêts n’invalide pas automatiquement une étude", "F Les liens financiers sont les seuls à compter | Les liens non financiers comptent aussi")))
C(Carte("ebm-industrie", "323-10", "sante-publique", "Limites de l’information industrielle", "multi", 2,
    "Quelles limites présente l’information délivrée par l’industrie pharmaceutique ?",
    ["Sélection des résultats favorables, but promotionnel"],
    ["Promotion", "Sélection"],
    "Information de l’industrie",
    "L’information industrielle (visiteurs médicaux, brochures, congrès sponsorisés, publicité) a un but promotionnel : sélection des résultats favorables, mise en avant de critères intermédiaires ou de sous-groupes, présentation en risque relatif plutôt qu’absolu, comparaison au placebo plutôt qu’au traitement de référence, minimisation des effets indésirables, publication sélective. La visite médicale est encadrée par une charte et une certification HAS. Confronter toujours aux sources indépendantes.",
    CNPRT, saisie=multiple("+Présentation des résultats en risque relatif", "+Mise en avant de sous-groupes favorables", "+Minimisation des effets indésirables", "+Comparaison au placebo plutôt qu’au traitement de référence", "Obligation de présenter les essais négatifs", "Indépendance totale vis-à-vis des promoteurs")))
C(Carte("ebm-niveaux", "323-11", "methodologie", "Niveaux de preuve", "order", 1,
    "Classez ces études du niveau de preuve le plus élevé au plus faible.",
    ["Méta-analyse d’essais, essai randomisé, cohorte, cas-témoins"],
    ["HAS", "Grade"],
    "Niveaux de preuve",
    "Niveaux de preuve (HAS 2013) : niveau 1, essais comparatifs randomisés de forte puissance, méta-analyses d’essais randomisés ; niveau 2, essais randomisés de faible puissance, études comparatives non randomisées bien menées, cohortes ; niveau 3, études cas-témoins ; niveau 4, études comparatives avec biais importants, études rétrospectives, séries de cas, études descriptives. Grades de recommandation : A (preuve scientifique établie), B (présomption scientifique), C (faible niveau de preuve), AE (accord d’experts).",
    HAS, saisie=ordre("Méta-analyse d’essais randomisés", "Essai randomisé de faible puissance", "Étude de cohorte", "Étude cas-témoins", "Série de cas")))
C(Carte("ebm-taille-effet", "323-12", "methodologie", "Taille de l’effet", "single", 2,
    "Qu’exprime la taille de l’effet dans un essai ?",
    ["Ampleur de la différence entre groupes"],
    ["Significativité", "Ampleur"],
    "Taille de l’effet",
    "La taille de l’effet est l’ampleur de la différence observée entre les groupes : différence de moyennes, différence de risques (réduction absolue), risque relatif, odds ratio, hazard ratio, nombre de sujets à traiter (NST = 1/réduction absolue du risque), avec son intervalle de confiance. Elle se distingue de la significativité statistique (p) : un très grand essai peut rendre significative une différence minime, cliniquement sans intérêt.",
    CNPRT, saisie=unique("+L’ampleur de la différence entre les groupes", "La probabilité d’un hasard", "La puissance de l’essai", "Le nombre de sujets inclus")))
C(Carte("ebm-cadre", "323-13", "methodologie", "Cadre de l’évaluation thérapeutique", "order", 2,
    "Classez les phases du développement d’un médicament.",
    ["Phase I, II, III, IV"],
    ["Volontaires sains", "Après AMM"],
    "Cadre de l’évaluation thérapeutique",
    "Phase I : tolérance et pharmacocinétique, sur un petit nombre de volontaires sains (sauf oncologie). Phase II : recherche de dose et preuve de concept chez des patients. Phase III : essais comparatifs randomisés de grande taille démontrant l’efficacité et la tolérance, base de l’AMM. Phase IV : après AMM, pharmacovigilance, études en vie réelle. Cadre réglementaire : loi Jardé (2012), avis d’un comité de protection des personnes (CPP), autorisation ANSM, consentement éclairé, assurance.",
    CNPRT, saisie=ordre("Phase I chez des volontaires sains", "Phase II de recherche de dose", "Phase III comparative avant AMM", "Phase IV après mise sur le marché")))
C(Carte("ebm-randomisation", "323-14", "methodologie", "Randomisation", "single", 1,
    "Quel est l’objectif principal de la randomisation ?",
    ["Comparabilité initiale des groupes"],
    ["Hasard", "Comparabilité"],
    "Randomisation",
    "La randomisation est l’attribution du traitement par tirage au sort. Elle rend les groupes comparables en moyenne pour tous les facteurs pronostiques, connus et inconnus, et supprime le biais de sélection lié au choix du traitement par l’investigateur : toute différence observée en fin d’essai peut être attribuée au traitement ou au hasard (que les tests statistiques quantifient). Elle peut être stratifiée (centre, facteur pronostique majeur) ou par blocs.",
    CNPRT, saisie=unique("+Rendre les groupes comparables", "Garantir l’insu du patient", "Augmenter la puissance de l’essai", "Assurer la représentativité de la population générale")))
C(Carte("ebm-aveugle", "323-15", "methodologie", "Insu dans les essais", "multi", 1,
    "Quels biais l’insu (aveugle) permet-il de limiter ?",
    ["Biais de suivi et de mesure"],
    ["Évaluateur", "Double insu"],
    "Aveugle",
    "L’insu (aveugle) consiste à ce que le patient, le soignant qui le prend en charge et/ou l’évaluateur du critère de jugement ignorent le traitement reçu. Il limite le biais de suivi (prise en charge différente selon le groupe, traitements associés, sorties d’étude) et le biais d’évaluation ou de mesure (surtout pour les critères subjectifs), ainsi que l’effet placebo différentiel. Double insu : patient et investigateur. Il se distingue de l’assignation secrète, qui protège la randomisation avant l’inclusion.",
    CONSORT, saisie=multiple("+Biais de suivi", "+Biais d’évaluation du critère de jugement", "+Effet placebo différentiel", "Biais de sélection à l’inclusion", "Biais de publication")))
C(Carte("ebm-simple-insu", "323-16", "methodologie", "Situations de simple insu acceptables", "multi", 3,
    "Dans quelles situations un essai sans double insu reste-t-il acceptable ?",
    ["Chirurgie, critère objectif, évaluateur aveugle"],
    ["Mesure non influençable", "PROBE"],
    "Simple insu",
    "Le double insu est parfois impossible : chirurgie, radiothérapie, psychothérapie, rééducation, voie ou schéma d’administration très différents, effets indésirables trop caractéristiques. On accepte alors un essai ouvert ou en simple insu si le critère de jugement est objectif (décès toutes causes) ou évalué par un comité indépendant en aveugle (schéma PROBE : prospective randomised open blinded endpoint), avec une prise en charge standardisée. Un critère subjectif (douleur, qualité de vie) évalué sans insu est très exposé aux biais.",
    CNPRT, saisie=multiple("+Comparaison d’une chirurgie et d’un médicament", "+Critère de jugement objectif comme la mortalité", "+Évaluation par un comité aveugle", "Critère subjectif évalué par l’investigateur", "Médicaments de même forme galénique facilement disponibles en placebo")))
C(Carte("ebm-assignation", "323-17", "methodologie", "Assignation secrète", "single", 2,
    "Quel biais l’assignation secrète du traitement prévient-elle ?",
    ["Biais de sélection"],
    ["Avant l’inclusion", "Enveloppes"],
    "Assignation secrète",
    "L’assignation secrète (allocation concealment) garantit que l’investigateur ne peut pas connaître le traitement qui sera attribué avant d’avoir inclus le patient (randomisation centralisée par téléphone ou internet, enveloppes opaques scellées numérotées). Elle prévient le biais de sélection : sans elle, l’investigateur pourrait inclure ou exclure un patient selon le traitement à venir. Elle est toujours possible, même dans un essai ouvert, contrairement à l’insu.",
    CONSORT, saisie=unique("+Biais de sélection", "Biais de mesure différée", "Biais d’attrition", "Biais de publication")))
C(Carte("ebm-pertinence", "323-18", "methodologie", "Pertinence clinique", "single", 2,
    "Baisse significative de la PAS de 1 mmHg sur 20 000 patients. Que conclure ?",
    ["Significatif mais cliniquement peu pertinent"],
    ["Critère intermédiaire", "Puissance"],
    "Taille d’effet",
    "La pertinence clinique d’un résultat dépend de la taille de l’effet (assez grande pour importer au patient), du critère de jugement (critère clinique dur comme la mortalité ou les événements, plutôt qu’un critère intermédiaire biologique ou radiologique non validé), du comparateur (traitement de référence plutôt que placebo) et de la population. Un résultat statistiquement significatif n’est pas forcément pertinent cliniquement, surtout dans un essai de très grande taille.",
    CNPRT, saisie=unique("+Significatif, peu pertinent", "Résultat non significatif", "Effet cliniquement majeur", "Essai manquant de puissance")))
C(Carte("ebm-transposabilite", "323-19", "methodologie", "Transposabilité des résultats", "multi", 2,
    "Quels éléments limitent la transposabilité d’un essai à vos patients ?",
    ["Sélection restrictive, centres experts, suivi intensif"],
    ["Validité externe", "Critères d’exclusion"],
    "Transposabilité",
    "La transposabilité (validité externe, extrapolation) est la possibilité d’appliquer les résultats à d’autres patients et contextes. Limites : critères d’inclusion très restrictifs (exclusion des sujets âgés, des comorbidités, des insuffisants rénaux), période de pré-inclusion excluant les non-observants, centres experts, suivi plus intensif que la pratique, traitement de référence différent, durée courte. Elle se discute toujours, même pour un essai à forte validité interne.",
    CNPRT, saisie=multiple("+Exclusion des patients âgés polypathologiques", "+Réalisation dans des centres experts", "+Suivi plus intensif qu’en pratique courante", "+Période de pré-inclusion excluant les non-observants", "Randomisation avec assignation secrète", "Analyse en intention de traiter")))
C(Carte("ebm-validites", "323-20", "methodologie", "Validité interne, externe, cohérence", "match", 2,
    "Associez chaque notion à sa définition.",
    ["Validité interne → absence de biais"],
    ["Biais", "Autres études"],
    "Validités",
    "Validité interne : capacité de l’essai à fournir un résultat non biaisé pour la population étudiée (randomisation, assignation secrète, insu, analyse en intention de traiter, peu de perdus de vue). Validité externe : possibilité de généraliser les résultats à d’autres populations et contextes. Cohérence externe : concordance des résultats avec ceux des autres études et avec les connaissances (mécanisme plausible, effet de classe). Une validité interne insuffisante rend inutile la discussion de la validité externe.",
    CNPRT, saisie=appariement(("Validité interne", "Résultat non biaisé dans l’essai"), ("Validité externe", "Généralisation à d’autres patients"), ("Cohérence externe", "Concordance avec les autres études"))))
C(Carte("ebm-protocole", "323-21", "methodologie", "Lecture critique d’un protocole", "multi", 2,
    "Quels éléments vérifier en priorité dans le protocole d’un essai thérapeutique ?",
    ["Critère principal, calcul d’effectif, randomisation, insu"],
    ["Critère principal", "Transparence"],
    "Lecture critique d’un protocole",
    "Points clés : question et hypothèse (supériorité, non-infériorité), population (critères d’inclusion et d’exclusion), intervention et comparateur, critère de jugement principal unique, défini a priori, pertinent et mesuré de façon fiable, calcul du nombre de sujets nécessaire (risques alpha et bêta, effet attendu), modalités de randomisation et d’assignation secrète, insu, analyse prévue (intention de traiter), enregistrement préalable (ClinicalTrials.gov), éthique (CPP, consentement). Grille CONSORT pour la publication.",
    CONSORT, saisie=multiple("+Critère de jugement principal défini a priori", "+Calcul du nombre de sujets nécessaire", "+Modalités de randomisation", "+Enregistrement préalable de l’essai", "Nombre de critères secondaires significatifs", "Nombre d’auteurs de la publication")))
C(Carte("ebm-comparabilite", "323-22", "methodologie", "Comparabilité initiale des groupes", "truefalse", 2,
    "Vérification de la comparabilité initiale des groupes : vrai ou faux ?",
    ["Tableau 1 descriptif, sans test statistique"],
    ["Tableau 1", "Hasard"],
    "Comparabilité initiale",
    "On vérifie la comparabilité initiale en examinant le tableau des caractéristiques à l’inclusion (« tableau 1 ») : âge, sexe, gravité, facteurs pronostiques, traitements. Après randomisation, les différences sont dues au hasard par définition : les tests statistiques de comparaison sont inutiles (CONSORT les déconseille) ; on juge cliniquement l’importance d’un éventuel déséquilibre sur un facteur pronostique majeur, qui peut être pris en compte par ajustement prévu. Une non-comparabilité importante fait suspecter un défaut de randomisation.",
    CONSORT, saisie=vrai_faux("V Elle repose sur le tableau des caractéristiques initiales | Elle repose sur le critère de jugement principal", "V Un déséquilibre après randomisation est dû au hasard | Un déséquilibre après randomisation signe un biais", "V Elle se juge sur les facteurs pronostiques importants | Elle se juge sur des variables sans valeur pronostique", "F Des tests statistiques sont indispensables | Les tests statistiques ne sont pas pertinents", "F Elle garantit la validité externe | Elle ne garantit pas la validité externe")))
C(Carte("ebm-benefice-risque", "323-23", "methodologie", "Rapport bénéfice/risque", "single", 2,
    "NST de 50 pour éviter un AVC, NNH de 25 pour une hémorragie grave. Conclusion ?",
    ["Balance défavorable : plus de dommages"],
    ["NST", "NNH"],
    "Rapport bénéfice/risque",
    "Le rapport bénéfice/risque met en balance l’efficacité (événements évités) et les risques (effets indésirables provoqués), idéalement en termes absolus et à gravité comparable. NST (nombre de sujets à traiter pour éviter un événement) = 1/réduction absolue du risque ; NNH (nombre de sujets à traiter pour provoquer un effet indésirable) = 1/augmentation absolue du risque. Ici, pour 100 patients traités : 2 AVC évités contre 4 hémorragies graves. Il dépend du risque de base du patient et est réévalué après l’AMM.",
    CNPRT, saisie=unique("+Balance défavorable, plus de dommages que de bénéfices", "Balance favorable car le NST est supérieur au NNH", "Bénéfice et risque équivalents", "Impossible à interpréter sans p")))
C(Carte("ebm-typologie", "323-24", "methodologie", "Typologie des essais randomisés", "match", 2,
    "Associez chaque schéma d’essai à sa caractéristique.",
    ["Croisé → chaque patient reçoit les deux traitements"],
    ["Wash-out", "Grappes"],
    "Typologie des essais",
    "Essai en groupes parallèles : chaque patient reçoit un seul traitement (le plus fréquent). Essai croisé (cross-over) : chaque patient reçoit successivement les deux traitements dans un ordre tiré au sort, avec période de wash-out ; réservé aux maladies chroniques stables. Essai factoriel : teste deux traitements à la fois (A, B, A+B, aucun). Essai en grappes (cluster) : on randomise des groupes (services, médecins). Selon l’objectif : supériorité, non-infériorité (marge prédéfinie), équivalence. Explicatif ou pragmatique.",
    CNPRT, saisie=appariement(("Essai croisé", "Chaque patient reçoit les deux traitements"), ("Essai en grappes", "Randomisation de services ou de cabinets"), ("Essai factoriel", "Deux traitements testés simultanément"), ("Essai de non-infériorité", "Marge de non-infériorité prédéfinie"))))
C(Carte("ebm-itt", "323-25", "methodologie", "Intention de traiter et per protocole", "sort", 1,
    "Classez chaque caractéristique : analyse en intention de traiter ou per protocole ?",
    ["Respecte la randomisation → intention de traiter"],
    ["Randomisation", "Non-infériorité"],
    "Intention de traiter",
    "Analyse en intention de traiter (ITT) : tous les patients randomisés sont analysés dans leur groupe d’attribution, quel que soit le traitement réellement reçu ; elle préserve la comparabilité apportée par la randomisation, c’est l’analyse de référence des essais de supériorité (conservatrice). Analyse per protocole : seuls les patients ayant respecté le protocole sont analysés ; elle rompt la randomisation et favorise les biais, mais est demandée en complément dans les essais de non-infériorité (l’ITT y est moins conservatrice).",
    CONSORT, saisie=tri("Intention de traiter", "Per protocole",
        a=["Analyse de référence des essais de supériorité", "Patients analysés dans leur groupe d’attribution", "Préserve la randomisation"],
        b=["Exclut les patients non observants", "Exigée en complément en non-infériorité"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "ebm-taille-effet": "edn-323-12-v58",
    "ebm-definition": "lot-323-01",
    "ebm-non-medic": "lot-323-02",
    "ebm-meta": "lot-323-03",
    "ebm-pharmacoepi": "lot-323-04",
    "ebm-placebo-nocebo": "lot-323-05",
    "ebm-placebo-role": "lot-323-06",
    "ebm-placebo-facteurs": "lot-323-07",
    "ebm-sources": "lot-323-08",
    "ebm-liens-interet": "lot-323-09",
    "ebm-industrie": "lot-323-10",
    "ebm-niveaux": "lot-323-11",
    "ebm-cadre": "lot-323-13",
    "ebm-randomisation": "lot-323-14",
    "ebm-aveugle": "lot-323-15",
    "ebm-simple-insu": "lot-323-16",
    "ebm-assignation": "lot-323-17",
    "ebm-pertinence": "lot-323-18",
    "ebm-transposabilite": "lot-323-19",
    "ebm-validites": "lot-323-20",
    "ebm-protocole": "lot-323-21",
    "ebm-comparabilite": "lot-323-22",
    "ebm-benefice-risque": "lot-323-23",
    "ebm-typologie": "lot-323-24",
    "ebm-itt": "lot-323-25"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 15) ---
C(Carte("ebm-m-prot1", "323-21", "methodologie", "Lire un protocole d’essai", "multiple", 4,
    "Protocole d’essai : points à vérifier ?",
    ["Critère principal fiable", "Calcul d’effectif", "Assignation secrète", "Analyse en intention de traiter"],
    ["CONSORT", "Alpha"],
    "Points clés",
    "Points clés : question et critère principal unique, pertinent, mesuré de façon fiable ; calcul du nombre de sujets (effet attendu, risques alpha et bêta) ; randomisation avec assignation secrète ; aveugle ; analyse en intention de traiter. Grille CONSORT pour la publication.",
    CONSORT, saisie=multiple("+Critère principal fiable", "+Calcul d’effectif", "+Assignation secrète", "+Analyse en intention de traiter", "Plusieurs critères principaux", "Choix du bras par l’investigateur")))
C(Carte("ebm-m-prot2", "323-21", "methodologie", "Calcul d’effectif", "multiple", 5,
    "Paramètres du calcul du nombre de sujets ?",
    ["Effet attendu", "Risque alpha", "Puissance"],
    ["Bêta", "Hypothèse"],
    "Effectif",
    "Calcul d’effectif : effet attendu (différence cliniquement pertinente), variabilité, risque alpha, puissance (1 − bêta).",
    CNPRT, saisie=multiple("+Effet attendu", "+Risque alpha", "+Puissance", "Valeur p observée", "Résultat final")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("ebm-r-def1", "323-01", "methodologie", "Médecine fondée sur les preuves", "multiple", 4,
    "EBM : composantes de la décision ?",
    ["Meilleures données de la recherche", "Expertise clinique", "Préférences du patient"],
    ["Sackett", "Consciencieuse"],
    "Définition",
    "L’evidence-based medicine est l’utilisation consciencieuse, explicite et judicieuse des meilleures données actuelles de la recherche pour la prise en charge de chaque patient ; elle intègre trois composantes : données de la recherche, expertise du clinicien, préférences du patient ; but : choisir l’intervention au meilleur rapport bénéfice/risque pour ce patient.",
    HAS, saisie=multiple("+Meilleures données de la recherche", "+Expertise clinique", "+Préférences du patient", "Avis de l’industriel", "Habitudes du service")))
C(Carte("ebm-r-nst1", "323-12", "methodologie", "Nombre de sujets à traiter", "single", 4,
    "Réduction absolue du risque de 5 % : NST ?",
    ["20"],
    ["Inverse", "Absolue"],
    "Taille de l’effet",
    "NST = 1/réduction absolue du risque = 1/0,05 = 20. La taille de l’effet (RR, OR, différence absolue, NST) se distingue de la significativité statistique : un très grand essai peut rendre significative une différence minime.",
    CNPRT, saisie=unique("+20", "5", "50", "200")))
C(Carte("ebm-r-pha1", "323-13", "methodologie", "Phases des essais", "match", 4,
    "Associer phase d’essai et objectif",
    ["Associer"],
    ["CPP", "Volontaires"],
    "Cadre",
    "Phase I : tolérance, pharmacocinétique, volontaires sains (sauf oncologie) ; phase II : preuve de concept chez des patients, dose ; phase III : essais comparatifs randomisés de grande taille démontrant l’efficacité ; phase IV : études en vie réelle après mise sur le marché. Avis d’un comité de protection des personnes et autorisation de l’ANSM.",
    CNPRT, saisie=appariement(("Phase I", "Tolérance"), ("Phase II", "Preuve de concept"), ("Phase III", "Efficacité comparative"), ("Phase IV", "Vie réelle"))))
C(Carte("ebm-r-av1", "323-15", "methodologie", "Aveugle ou assignation secrète", "match", 5,
    "Associer procédure et biais évité",
    ["Associer"],
    ["Insu", "Inclusion"],
    "Aveugle",
    "Aveugle : le patient, le soignant qui le prend en charge et/ou l’évaluateur du critère de jugement ignorent le traitement reçu ; il évite une prise en charge différente selon le groupe (traitements associés, sorties d’étude) et une évaluation biaisée. Il se distingue de l’assignation secrète, qui protège la randomisation avant l’inclusion.",
    CONSORT, saisie=appariement(("Assignation secrète", "Biais de sélection"), ("Aveugle de l’évaluateur", "Biais de mesure"), ("Aveugle du soignant", "Biais de suivi"))))
C(Carte("ebm-r-val1", "323-20", "methodologie", "Validités d’un essai", "match", 5,
    "Associer notion et définition",
    ["Associer"],
    ["Biais", "Généralisation"],
    "Validité",
    "Validité interne : capacité de l’essai à fournir un résultat non biaisé pour la population étudiée (assignation secrète, aveugle, analyse en intention de traiter) ; validité externe : extrapolabilité à d’autres patients ; cohérence externe : concordance avec les autres études, mécanisme plausible, effet de classe. Une validité interne insuffisante rend inutile la discussion de la validité externe.",
    CONSORT, saisie=appariement(("Validité interne", "Résultat non biaisé"), ("Validité externe", "Extrapolabilité"), ("Cohérence externe", "Concordance des études"))))
C(Carte("ebm-r-as1", "323-17", "methodologie", "Assignation secrète", "truefalse", 5,
    "Assignation secrète : vrai ou faux ?",
    ["Évaluer"],
    ["Enveloppes", "Inclusion"],
    "Définition",
    "Elle garantit que l’investigateur ne peut pas connaître le traitement qui sera attribué avant d’avoir inclus le patient (sinon il pourrait inclure ou exclure un patient selon le traitement à venir) ; moyens : randomisation centralisée par téléphone ou internet, enveloppes opaques scellées numérotées ; possible même dans un essai ouvert.",
    CONSORT, saisie=vrai_faux("V Possible même dans un essai ouvert | Irréalisable dans un essai ouvert", "V Protège avant l’inclusion | Protège après l’inclusion seulement", "V Randomisation centralisée | Liste de randomisation affichée dans le service")))
C(Carte("ebm-r-per1", "323-18", "methodologie", "Pertinence clinique", "multiple", 5,
    "Éléments d’un résultat cliniquement pertinent ?",
    ["Taille d’effet importante pour le patient", "Critère clinique dur", "Comparateur de référence"],
    ["Mortalité", "Intermédiaire"],
    "Pertinence",
    "La pertinence clinique d’un résultat dépend de la taille de l’effet (assez grande pour importer au patient), du critère de jugement (critère clinique dur comme la mortalité plutôt qu’un critère intermédiaire biologique) et du comparateur (traitement de référence plutôt que placebo) ; un résultat significatif peut être non pertinent, surtout dans un essai de très grande taille.",
    CNPRT, saisie=multiple("+Taille d’effet importante pour le patient", "+Critère clinique dur", "+Comparateur de référence", "p < 0,0001", "Critère biologique intermédiaire")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("ebm-t-rand1", "323-14", "methodologie", "Randomisation", "truefalse", 3,
    "Randomisation : vrai ou faux ?",
    ["Évaluer"],
    ["Tirage au sort", "Comparabilité"],
    "Définition",
    "La randomisation est l’attribution du traitement par tirage au sort. Elle rend les groupes comparables en moyenne pour tous les facteurs pronostiques, connus ou inconnus, et supprime le biais de sélection lié au choix du traitement par l’investigateur ; toute différence observée en fin d’essai peut être attribuée au traitement ou au hasard, que les tests statistiques quantifient. Stratification possible sur un facteur pronostique majeur.",
    CONSORT, saisie=vrai_faux("V Comparabilité aussi pour les facteurs inconnus | Comparabilité seulement pour les facteurs connus", "V Supprime le biais de sélection | Supprime le biais de mesure", "V Stratification sur un facteur majeur possible | Stratification interdite")))
C(Carte("ebm-t-rand2", "323-14", "methodologie", "Biais supprimé par la randomisation", "single", 3,
    "Randomisation : biais supprimé ?",
    ["Biais de sélection"],
    ["Investigateur", "Attribution"],
    "Définition",
    "La randomisation supprime le biais de sélection lié au choix du traitement par l’investigateur ; l’aveugle limite le biais de mesure.",
    CONSORT, saisie=unique("+Biais de sélection", "Biais de mesure du critère", "Biais d’attrition", "Biais de publication")))
C(Carte("ebm-t-bnr1", "323-23", "methodologie", "NNT et NNH", "match", 4,
    "Rapport bénéfice/risque : indicateur ?",
    ["Appariement"],
    ["Absolue", "Balance"],
    "Définitions",
    "Le rapport bénéfice/risque met en balance l’efficacité et les effets indésirables provoqués. NNT : nombre de sujets à traiter pour éviter un événement = 1/réduction absolue du risque. NNH : nombre de sujets à traiter pour provoquer un effet indésirable. Exemple : 2 AVC évités contre 4 hémorragies graves pour 1 000 patients.",
    HAS, saisie=appariement(("NNT", "Éviter un événement"), ("NNH", "Provoquer un effet indésirable"), ("1/réduction absolue", "NNT"))))
C(Carte("ebm-t-bnr2", "323-23", "methodologie", "Calcul du NNT", "single", 4,
    "Réduction absolue du risque de 5 % : NNT ?",
    ["20"],
    ["1/RAR", "Inverse"],
    "Calcul",
    "NNT = 1/réduction absolue du risque = 1/0,05 = 20.",
    HAS, saisie=unique("+20", "5", "50", "95")))
C(Carte("ebm-t-bnr3", "323-23", "methodologie", "Balance bénéfice/risque", "truefalse", 4,
    "Rapport bénéfice/risque : vrai ou faux ?",
    ["Évaluer"],
    ["Balance", "Exemple"],
    "Interprétation",
    "Le rapport bénéfice/risque met en balance l’efficacité (événements évités) et les effets indésirables provoqués, de même gravité ou pondérés ; il s’exprime au mieux en valeurs absolues (NNT, NNH).",
    HAS, saisie=vrai_faux("V Exprimé au mieux en valeurs absolues | Exprimé au mieux en risque relatif", "V Intègre les effets indésirables | Ignore les effets indésirables", "V Dépend du risque de base du patient | Identique quel que soit le risque de base")))
C(Carte("ebm-t-plac1", "323-05", "methodologie", "Effets placebo et nocebo", "truefalse", 3,
    "Placebo et nocebo : vrai ou faux ?",
    ["Évaluer"],
    ["Groupe témoin", "Pharmacologique"],
    "Définitions",
    "Effet placebo : amélioration non attribuable à son action pharmacologique (attentes, relation soignant-patient, évolution naturelle). Effet nocebo : effet indésirable ressenti, favorisé par l’information sur les effets indésirables. C’est pourquoi seule la comparaison avec le groupe témoin, traité dans les mêmes conditions, permet d’attribuer un effet ou un effet indésirable au traitement.",
    HAS, saisie=vrai_faux("V Nocebo : effet indésirable sans cause pharmacologique | Nocebo : effet bénéfique sans cause", "V Comparaison au groupe témoin indispensable | Comparaison avant-après suffisante", "V Information sur les effets indésirables favorise le nocebo | Information sans effet")))
C(Carte("ebm-t-plac2", "323-06", "medicaments", "Médicament placebo", "truefalse", 3,
    "Placebo dans un essai : vrai ou faux ?",
    ["Évaluer"],
    ["Éthique", "Indiscernable"],
    "Définition",
    "Un placebo est une préparation dépourvue d’activité pharmacologique propre, indiscernable du traitement testé (aspect, goût, schéma d’administration). Son usage n’est éthique que s’il n’existe pas de traitement de référence efficace, ou s’il est donné en plus du traitement standard (add-on).",
    HAS, saisie=vrai_faux("V Indiscernable du traitement testé | Facilement reconnaissable", "V Possible en plus du traitement standard | Remplace un traitement efficace existant", "V Sans activité pharmacologique propre | Activité pharmacologique faible")))
C(Carte("ebm-t-src1", "323-08", "methodologie", "Littérature médicale", "match", 4,
    "Source d’information : type ?",
    ["Appariement"],
    ["Hiérarchie", "Pertinence"],
    "Sources",
    "Littérature primaire : publications originales. Secondaire : revues systématiques, méta-analyses, revues de type Prescrire. Tertiaire : ouvrages de référence, recommandations de bonne pratique de la HAS. Le résumé des caractéristiques du produit (RCP) encadre la prescription.",
    HAS, saisie=appariement(("Essai publié", "Primaire"), ("Méta-analyse", "Secondaire"), ("Ouvrage de référence", "Tertiaire"))))
C(Carte("ebm-t-ind1", "323-10", "methodologie", "Information de l’industrie", "multiple", 4,
    "Information industrielle : limites ?",
    ["Critères intermédiaires mis en avant", "Résultats favorables sélectionnés", "Risque relatif plutôt qu’absolu"],
    ["Indépendantes", "Charte"],
    "Esprit critique",
    "L’information industrielle (visite médicale, brochures, congrès sponsorisés) : sélection des résultats favorables, mise en avant de critères intermédiaires, risque relatif plutôt qu’absolu, comparateurs choisis. La visite médicale est encadrée par une charte. Confronter toujours aux sources indépendantes.",
    HAS, saisie=multiple("+Critères intermédiaires mis en avant", "+Résultats favorables sélectionnés", "+Risque relatif plutôt qu’absolu", "Information validée par la HAS", "Données exhaustives garanties")))
C(Carte("ebm-t-typ1", "323-24", "methodologie", "Essai croisé", "truefalse", 4,
    "Essai en cross-over : vrai ou faux ?",
    ["Évaluer"],
    ["Wash-out", "Successivement"],
    "Types d’essais",
    "Essai en groupes parallèles : le plus fréquent, chaque groupe reçoit un traitement. Cross-over : chaque patient reçoit successivement les deux traitements dans un ordre tiré au sort, avec période de wash-out ; réservé aux maladies chroniques stables. Essai factoriel : deux traitements testés simultanément.",
    CONSORT, saisie=vrai_faux("V Chaque patient reçoit les deux traitements | Chaque patient reçoit un traitement unique", "V Wash-out entre les périodes | Pas de wash-out nécessaire", "V Maladie chronique stable | Maladie aiguë guérissable")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("ebm-l-niv1", "323-11", "methodologie", "Niveaux de preuve HAS", "match", 3,
    "Type d’étude et niveau de preuve : appariez.",
    ["Appariement"],
    ["Recommandations", "Grade"],
    "Niveaux",
    "Niveau 1 (preuve scientifique établie, grade A) : essais randomisés de forte puissance, méta-analyses. Niveau 2 (présomption scientifique, grade B) : essais randomisés de faible puissance, études comparatives non randomisées bien menées, cohortes. Niveau 3 : études cas-témoins. Niveau 4 (grade C) : études comparatives avec biais importants, séries de cas.",
    HAS, saisie=appariement(("Méta-analyse d’essais randomisés", "Niveau 1"), ("Cohorte bien menée", "Niveau 2"), ("Étude cas-témoins", "Niveau 3"), ("Série de cas", "Niveau 4"))))
C(Carte("ebm-l-ext1", "323-19", "methodologie", "Validité externe", "multiple", 3,
    "Essai thérapeutique : limites de la transposabilité ?",
    ["Exclusion des insuffisants rénaux", "Traitement de référence différent", "Durée de suivi courte"],
    ["Essai", "Extrapolation"],
    "Limites",
    "La transposabilité (validité externe) est la possibilité d’appliquer les résultats à d’autres patients que ceux de l’essai, même pour un essai à forte validité interne. Elle est limitée par des critères d’inclusion restrictifs (exclusion des sujets âgés, des insuffisants rénaux), un traitement de référence différent de la pratique, une durée courte, des centres experts.",
    CNPRT, saisie=multiple("+Exclusion des insuffisants rénaux", "+Traitement de référence différent", "+Durée de suivi courte", "Tirage au sort centralisé", "Analyse en intention de traiter")))
C(Carte("ebm-l-cmp1", "323-22", "methodologie", "Comparabilité initiale des groupes", "truefalse", 4,
    "Tableau 1 d’un essai randomisé : vrai ou faux ?",
    ["Évaluer"],
    ["Essai", "Randomisation"],
    "Comparabilité",
    "On vérifie la comparabilité initiale des groupes par une description (tableau 1) des caractéristiques et des traitements. Après tirage au sort, les différences sont dues au hasard par définition : les tests statistiques de comparaison sont inutiles et CONSORT les déconseille. Un déséquilibre sur un facteur pronostique majeur peut être pris en compte par un ajustement prévu au protocole.",
    CONSORT, saisie=vrai_faux("V Différences dues au hasard | Différences dues à un biais", "V Tests de comparaison déconseillés | Tests de comparaison exigés", "V Ajustement prévu au protocole | Ajustement décidé après les résultats")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("ebm-a-phe1", "323-04", "methodologie", "Intérêt de la pharmaco-épidémiologie", "multiple", 3,
    "Essais avant AMM : limites justifiant la pharmaco-épidémiologie ?",
    ["Durée courte", "Sujets âgés exclus", "Femmes enceintes exclues"],
    ["Vie réelle", "Après AMM"],
    "Justification",
    "Les essais portent sur peu de patients, pendant une durée courte, avec exclusion des sujets âgés et des femmes enceintes ; les effets rares ou tardifs sont étudiés après l’AMM par des études observationnelles (SNDS), d’interprétation prudente (biais de confusion).",
    HAS, saisie=multiple("+Durée courte", "+Sujets âgés exclus", "+Femmes enceintes exclues", "Absence de randomisation", "Effectifs trop grands")))
C(Carte("ebm-a-pla1", "323-07", "mecanismes", "Facteurs de l’effet placebo", "truefalse", 3,
    "Effet placebo : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Attente", "Opioïdes"],
    "Mécanismes",
    "Libération d’opioïdes endogènes (effet antagonisé par la naloxone), conditionnement et attente ; majoré par la voie injectable plus que orale, un gros comprimé coloré, un antécédent de réponse favorable. Pas de profil de patient placebo-répondeur stable.",
    HAS, saisie=vrai_faux("V Effet antagonisé par la naloxone | Effet majoré par la naloxone", "V Injectable plus efficace que l’oral | Oral plus efficace que l’injectable", "V Pas de profil répondeur stable | Profil répondeur stable identifiable")))
C(Carte("ebm-a-ins1", "323-16", "methodologie", "Essai PROBE", "unique", 4,
    "Essai ouvert à critère jugé en aveugle : nom ?",
    ["PROBE"],
    ["Insu", "Évaluation"],
    "Schéma",
    "Quand le double insu est impossible (schémas d’administration très différents, effets indésirables trop caractéristiques), on accepte un essai ouvert avec évaluation du critère en aveugle (prospective randomised open blinded endpoint) ; un critère subjectif évalué sans insu est très exposé aux biais.",
    CONSORT, saisie=unique("+PROBE", "Cross-over", "Essai en grappes", "Plan factoriel")))
C(Carte("ebm-a-itt1", "323-25", "methodologie", "Intention de traiter", "truefalse", 3,
    "Analyse en intention de traiter : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Randomisation", "Comparabilité"],
    "Analyse",
    "Chaque patient est analysé dans son groupe de randomisation quel que soit le traitement réellement reçu : comparabilité préservée, analyse conservatrice (vers l’absence de différence). L’analyse per protocole favorise les biais.",
    CONSORT, saisie=vrai_faux("V Groupe de randomisation conservé | Groupe du traitement reçu", "V Analyse conservatrice | Analyse qui majore l’effet", "V Per protocole exposée aux biais | Per protocole protège des biais")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("ebm-c-met1", "323-03", "methodologie", "Étapes d’une méta-analyse", "order", 3,
    "Revue systématique avec méta-analyse : ordre des étapes ?",
    ["Question et protocole", "Recherche dans plusieurs bases", "Extraction en double", "Estimation globale pondérée"],
    ["Synthèse", "Essais"],
    "Démarche",
    "Une méta-analyse s’inscrit dans une revue systématique : protocole et question, recherche exhaustive (plusieurs bases et littérature grise), sélection et extraction en double, puis estimation globale pondérée et analyse de l’hétérogénéité et du biais de publication (funnel plot).",
    CNPRT, saisie=ordre("Question et protocole", "Recherche dans plusieurs bases", "Extraction en double", "Estimation globale pondérée")))
C(Carte("ebm-c-met2", "323-03", "methodologie", "Biais de publication", "unique", 3,
    "Méta-analyse : graphique pour évaluer le biais de publication ?",
    ["Funnel plot"],
    ["Synthèse", "Graphique"],
    "Biais",
    "Le funnel plot (graphique en entonnoir) évalue le biais de publication : asymétrie si les petites études négatives manquent ; la recherche de la littérature grise limite ce biais.",
    CNPRT, saisie=unique("+Funnel plot", "Forest plot des sous-groupes", "Courbe de Kaplan-Meier", "Courbe ROC")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("ebm-x2-tai1", "323-12", "methodologie", "Taille de l’effet", "truefalse", 2,
    "Taille de l’effet : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Essai", "Statistique"],
    "Ampleur",
    "Taille de l’effet : ampleur de la différence entre les groupes (risque relatif, réduction absolue du risque, nombre de sujets à traiter). Elle se distingue de la significativité statistique : un très grand essai peut rendre significative une différence minime.",
    CNPRT, saisie=vrai_faux("V Distincte de la significativité | Synonyme de significativité", "V Exprimée par un risque relatif | Exprimée par un p", "V Grand essai : différence minime significative possible | Grand essai : significativité garantie pertinente")))
C(Carte("ebm-x2-ass1", "323-17", "methodologie", "Assignation secrète", "unique", 2,
    "Assignation secrète : garantit quoi ?",
    ["Traitement inconnu avant l’inclusion"],
    ["Essai", "Randomisation"],
    "Allocation",
    "L’assignation secrète (allocation concealment) garantit que l’investigateur ne peut pas connaître le traitement qui sera attribué avant d’avoir inclus le patient (randomisation centralisée, enveloppes opaques scellées numérotées) ; sinon il pourrait inclure ou exclure un patient selon le traitement à venir. Elle diffère de l’insu.",
    CONSORT, saisie=unique("+Traitement inconnu avant l’inclusion", "Patient ignorant son traitement", "Analyse en intention de traiter", "Équilibre des groupes en fin d’étude garanti")))
C(Carte("ebm-x2-cad1", "323-13", "methodologie", "Cadre de l’évaluation thérapeutique", "multiple", 2,
    "Essai thérapeutique en France : prérequis réglementaires ?",
    ["Avis d’un CPP", "Autorisation ANSM", "Consentement éclairé"],
    ["Essai", "Éthique"],
    "Réglementaire",
    "Cadre réglementaire : avis d’un comité de protection des personnes, autorisation ANSM, consentement éclairé écrit, assurance du promoteur. Une AMM repose sur des essais comparatifs randomisés de grande taille démontrant l’efficacité (sauf oncologie ou maladies rares, parfois essais plus petits).",
    CNPRT, saisie=multiple("+Avis d’un CPP", "+Autorisation ANSM", "+Consentement éclairé", "Accord du médecin traitant", "Avis du maire")))
C(Carte("ebm-x2-per1", "323-18", "methodologie", "Pertinence clinique", "truefalse", 2,
    "Pertinence clinique d’un essai : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Essai", "Critère"],
    "Pertinence",
    "Pertinence clinique : critère clinique dur comme la mortalité ou les événements plutôt qu’un critère intermédiaire biologique ou radiologique non validé, comparateur = traitement de référence plutôt que placebo, effet assez grand pour importer au patient, surtout dans un essai de très grande taille.",
    CNPRT, saisie=vrai_faux("V Critère dur préféré | Critère intermédiaire préféré", "V Comparaison au traitement de référence | Comparaison au placebo préférée", "V Effet assez grand pour le patient | Significativité suffisante")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("ebm-y2-ins1", "323-16", "methodologie", "Essai en simple insu", "multiple", 3,
    "Essai : situations justifiant l’absence de double insu ?",
    ["Comparaison chirurgie-médicament", "Effets indésirables caractéristiques", "Schémas d’administration différents"],
    ["Essai", "Aveugle"],
    "Insu",
    "Le double insu est parfois impossible : chirurgie ou rééducation, schéma d’administration très différent, effets indésirables trop caractéristiques. On préfère alors un critère objectif évalué en insu (schéma PROBE : prospective randomised open blinded endpoint) avec une prise en charge standardisée ; un critère subjectif évalué sans insu est très exposé aux biais.",
    CONSORT, saisie=multiple("+Comparaison chirurgie-médicament", "+Effets indésirables caractéristiques", "+Schémas d’administration différents", "Critère de jugement subjectif", "Comparaison de deux comprimés identiques")))
C(Carte("ebm-ov2-pro1", "323-16", "methodologie", "Schéma PROBE : qui est en insu", "unique", 3,
    "Essai PROBE : qui reste en insu du traitement reçu ?",
    ["Le comité d’évaluation"],
    ["Randomisation", "Ouvert"],
    "Aveugle",
    "PROBE (prospective randomised open blinded endpoint) : patient et médecin connaissent le traitement, mais le critère de jugement est évalué par un comité en insu ; schéma acceptable quand le double insu n’est pas faisable (chirurgie, rééducation), de préférence avec un critère objectif.",
    CONSORT, saisie=unique("+Le comité d’évaluation", "Le patient", "Le médecin qui traite", "Le patient et le médecin")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("ebm-d3-ass1", "323-17", "methodologie", "Assignation secrète vs aveugle", "truefalse", 2,
    "Assignation secrète (essai randomisé) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Essai", "Randomisation"],
    "Assignation",
    "Assignation secrète (allocation concealment) : l’investigateur ne peut connaître le traitement attribué avant l’inclusion du patient (randomisation centralisée, enveloppes opaques scellées numérotées) ; prévient le biais de sélection ; toujours possible, contrairement à l’aveugle (insu), qui protège contre les biais de suivi et de mesure après la randomisation.",
    CONSORT, saisie=vrai_faux("V Prévient le biais de sélection | Prévient le biais de mesure", "V Avant l’inclusion | Après l’inclusion", "F Synonyme du double aveugle | Distincte du double aveugle")))
C(Carte("ebm-d3-val1", "323-20", "methodologie", "Validité interne et externe", "match", 2,
    "Notion et définition : appariez.",
    ["Appariement"],
    ["Essai", "Validité"],
    "Notions",
    "Validité interne : résultats exempts de biais (randomisation, aveugle, analyse en intention de traiter) ; validité externe : capacité à extrapoler les résultats à d’autres populations (critères d’inclusion, contexte de l’étude) ; cohérence externe : concordance des résultats avec ceux d’autres études et les connaissances (plausibilité).",
    CNPRT, saisie=appariement(("Validité interne", "Absence de biais"), ("Validité externe", "Extrapolation à la pratique"), ("Cohérence externe", "Concordance avec d’autres études"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("ebm-e3-niv1", "323-01", "methodologie", "Niveaux de preuve : hiérarchie", "unique", 2,
    "Niveau de preuve le plus élevé (HAS, grade A) ?",
    ["Méta-analyse d’essais randomisés"],
    ["Preuve", "Étude"],
    "Niveau",
    "Médecine fondée sur les preuves : intégrer les meilleures données de la recherche, l’expertise clinique et les préférences du patient ; niveaux de preuve (HAS) : 1 (essais randomisés de forte puissance, méta-analyses d’essais randomisés : grade A), 2 (essais de moindre puissance, cohortes : grade B), 3-4 (cas-témoins, séries de cas : grade C), accord d’experts.",
    HAS, saisie=unique("+Méta-analyse d’essais randomisés", "Étude cas-témoins", "Série de cas", "Avis d’experts réunis en conférence de consensus")))
C(Carte("ebm-e3-ph1", "323-13", "methodologie", "Essai de phase I", "unique", 2,
    "Essai de phase I : objectif principal ?",
    ["Tolérance et pharmacocinétique"],
    ["Médicament", "Essai"],
    "Phase I",
    "Phases du développement : préclinique (animal), phase I (tolérance, pharmacocinétique, dose maximale tolérée, volontaires sains ou patients en oncologie), phase II (efficacité préliminaire, dose optimale), phase III (essais comparatifs randomisés : AMM), phase IV (post-AMM, pharmacovigilance) ; prérequis : avis d’un CPP, autorisation de l’ANSM, consentement.",
    CNPRT, saisie=unique("+Tolérance et pharmacocinétique", "Supériorité sur le traitement de référence", "Pharmacovigilance après AMM", "Comparaison au placebo sur la mortalité")))
C(Carte("ebm-e3-ext1", "323-19", "methodologie", "Validité externe : essai pragmatique", "unique", 3,
    "Essai à critères d’inclusion larges en conditions réelles : nom ?",
    ["Essai pragmatique"],
    ["Essai", "Généralisation"],
    "Type",
    "Transposabilité (validité externe) : limitée par des critères d’inclusion restrictifs (exclusion des sujets âgés, insuffisants rénaux, polymédiqués), des centres experts, un suivi rapproché, une durée courte ; les essais pragmatiques (conditions proches de la pratique, inclusion large) favorisent la transposabilité, les essais explicatifs la validité interne.",
    CONSORT, saisie=unique("+Essai pragmatique", "Essai explicatif", "Essai de phase I", "Essai en cross-over")))
C(Carte("ebm-e3-pe1", "323-04", "methodologie", "Pharmaco-épidémiologie : schémas", "multiple", 2,
    "Pharmaco-épidémiologie : types d’études utilisés ?",
    ["Cohortes sur bases médico-administratives", "Études cas-témoins", "Notifications de pharmacovigilance"],
    ["Médicament", "Population"],
    "Études",
    "Pharmaco-épidémiologie : étude de l’usage et des effets des médicaments en population réelle après l’AMM ; justifiée par les limites des essais (effectifs limités, durée courte, populations sélectionnées : effets rares ou retardés non vus) ; méthodes : cohortes (bases médico-administratives : SNDS), cas-témoins, notifications spontanées de pharmacovigilance.",
    CNPRT, saisie=multiple("+Cohortes sur bases médico-administratives", "+Études cas-témoins", "+Notifications de pharmacovigilance", "Essais de phase I", "Études in vitro")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("ebm-j3-val1", "323-20", "methodologie", "Validités interne et externe", "match", 2,
    "Associer chaque notion à sa définition",
    ["Appariement"],
    ["Étude", "Biais"],
    "Validité",
    "Validité interne : capacité de l’essai à fournir un résultat non biaisé pour la population étudiée (randomisation, assignation secrète, double aveugle, analyse en intention de traiter) ; validité externe : capacité à extrapoler les résultats à d’autres populations ; cohérence externe : concordance avec les autres études, mécanisme plausible, effet de classe ; une validité interne insuffisante rend inutile la discussion de la validité externe.",
    CONSORT, saisie=appariement(("Validité interne", "Résultat non biaisé dans l’essai"), ("Validité externe", "Extrapolation à d’autres populations"), ("Cohérence externe", "Concordance avec les autres données"))))

# --- couverture 2026-12 (vague 43) ---
C(Carte("ebm-k3-cad1", "323-13", "methodologie", "Évaluation thérapeutique : phases", "match", 2,
    "Associer chaque phase des essais à son objectif",
    ["Appariement"],
    ["Recherche", "Médicament"],
    "Phases",
    "Phase 1 : tolérance, pharmacocinétique, dose maximale tolérée sur un petit nombre de volontaires sains (sauf oncologie) ; phase 2 : efficacité et dose optimale ; phase 3 : essais comparatifs randomisés de grande taille démontrant l’efficacité, sur lesquels repose une AMM ; phase 4 : études en vie réelle après mise sur le marché ; cadre réglementaire : avis d’un comité de protection des personnes, autorisation de l’ANSM.",
    CNPRT, saisie=appariement(("Phase 1", "Dose maximale tolérée"), ("Phase 2", "Dose optimale"), ("Phase 3", "Essai randomisé pour l’AMM"), ("Phase 4", "Vie réelle après commercialisation"))))
C(Carte("ebm-k3-ext1", "323-19", "methodologie", "Transposabilité", "truefalse", 2,
    "Transposabilité des résultats d’un essai : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Essai", "Patient"],
    "Validité externe",
    "La transposabilité (validité externe) est la possibilité d’appliquer les résultats à d’autres patients que ceux de l’essai ; elle peut être limitée même pour un essai à forte validité interne : critères d’inclusion très restrictifs, période de pré-inclusion excluant les non-observants, centres experts ; les essais pragmatiques (conditions proches de la pratique) favorisent la transposabilité, les essais explicatifs la validité interne.",
    CONSORT, saisie=vrai_faux("V Essais pragmatiques : meilleure transposabilité | Essais pragmatiques : moindre transposabilité", "V Pré-inclusion des observants : limite la transposabilité | Pré-inclusion des observants : améliore la transposabilité", "F Forte validité interne : transposabilité garantie | Forte validité interne : transposabilité non garantie")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("ebm-u3-rct1", "323-02", "methodologie", "Évaluation d’une thérapeutique", "unique", 2,
    "Évaluer l’efficacité d’un traitement : schéma d’étude de référence ?",
    ["Essai contrôlé randomisé"],
    ["Niveau", "Preuve"],
    "Méthode",
    "Évaluation d’un médicament ou d’une thérapeutique non médicamenteuse : l’essai contrôlé randomisé est la référence (comparabilité des groupes) ; insu du patient et de l’évaluateur si possible (sinon évaluation en aveugle du critère) ; critère de jugement clinique pertinent ; méta-analyses ; études observationnelles en vie réelle pour la tolérance.",
    HAS, saisie=unique("+Essai contrôlé randomisé", "Série de cas", "Étude cas-témoins", "Avis d’expert d’un comité scientifique")))
C(Carte("ebm-u3-coi1", "323-09", "methodologie", "Liens d’intérêts : transparence", "unique", 2,
    "Liens d’intérêts des professionnels de santé : où sont-ils rendus publics ?",
    ["Base Transparence Santé"],
    ["Industrie", "Publicité"],
    "Site",
    "Liens d’intérêts : à déclarer dans les publications, les présentations et les expertises ; base publique Transparence Santé (avantages et conventions avec l’industrie) ; les études financées par l’industrie concluent plus souvent en faveur du produit ; lecture critique des sources d’information.",
    HAS, saisie=unique("+Base Transparence Santé", "Dossier médical partagé", "Site de l’Ordre seulement", "Ils restent confidentiels")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-323-01", "323-05", "mecanismes", "Effet placebo", "unique", 5,
    "Effet nocebo : que ressent le patient ?",
    ["Des effets indésirables attendus"],
    ["Information reçue", "Comprimé inactif"],
    "Mécanisme",
    "Une information anxiogène augmente les plaintes sous traitement inactif.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 323 Analyse critique et niveaux de preuve", "https://pharmacomedicale.org"), saisie=unique("+Des effets indésirables attendus", "Une amélioration inattendue", "Aucun changement", "Une dépendance")))
C(Carte("v70-323-02", "323-05", "mecanismes", "Effet placebo", "unique", 6,
    "Retour spontané vers une valeur habituelle après une mesure extrême : quel nom ?",
    ["Régression à la moyenne"],
    ["Fausse efficacité", "Groupe témoin utile"],
    "Mécanisme",
    "On traite au pire moment, puis tout s’améliore seul.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 323 Analyse critique et niveaux de preuve", "https://pharmacomedicale.org"), saisie=unique("+Régression à la moyenne", "Effet rebond", "Effet dose", "Biais de rappel")))
C(Carte("v70-323-03", "323-06", "mecanismes", "Placebo", "unique", 5,
    "Placebo dans un essai : à quoi doit-il ressembler ?",
    ["Au traitement testé"],
    ["Aspect, goût, rythme", "Double aveugle"],
    "Mécanisme",
    "Sinon le patient ou l’investigateur devine le groupe.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 323 Analyse critique et niveaux de preuve", "https://pharmacomedicale.org"), saisie=unique("+Au traitement testé", "À un antalgique connu", "À un complément sucré visible", "À rien de précis")))
C(Carte("v70-323-04", "323-08", "mecanismes", "Information thérapeutique", "unique", 5,
    "Quel type de source fait la synthèse des essais existants ?",
    ["Secondaire"],
    ["Revue systématique", "Méta-analyse"],
    "Mécanisme",
    "Primaire : étude originale ; tertiaire : manuel ou base.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 323 Analyse critique et niveaux de preuve", "https://pharmacomedicale.org"), saisie=unique("+Secondaire", "Primaire", "Publicitaire", "Orale")))
C(Carte("v70-323-05", "323-24", "mecanismes", "Essai randomisé", "unique", 6,
    "Essai croisé : quel danger si la pause est trop courte ?",
    ["Effet résiduel"],
    ["Carry-over", "Demi-vie"],
    "Mécanisme",
    "La période de lavage doit dépasser 5 demi-vies.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 323 Analyse critique et niveaux de preuve", "https://pharmacomedicale.org"), saisie=unique("+Effet résiduel", "Perte d’aveugle", "Contamination", "Migration")))
C(Carte("v70-323-06", "323-24", "mecanismes", "Essai randomisé", "unique", 6,
    "Essai de non-infériorité positif : que peut-on conclure ?",
    ["Perte d’efficacité acceptable"],
    ["Marge fixée d’avance", "Autre avantage attendu"],
    "Mécanisme",
    "Analyser en intention de traiter et per protocole.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 323 Analyse critique et niveaux de preuve", "https://pharmacomedicale.org"), saisie=unique("+Perte d’efficacité acceptable", "Supériorité démontrée", "Absence totale d’effet", "Efficacité strictement identique")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-323-07", "323-10", "methodologie", "Information de l’industrie", "unique", 7,
    "Publicité d’un médicament : que cache souvent « –50 % » ?",
    ["Un faible risque absolu"],
    ["Demander l’effectif", "Nombre de sujets à traiter"],
    "Méthode",
    "Passer de 2 à 1 pour 1 000 donne aussi –50 %.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 323 Analyse critique et niveaux de preuve", "https://pharmacomedicale.org"), saisie=unique("+Un faible risque absolu", "Un essai arrêté", "Une erreur de calcul", "Un placebo actif")))
C(Carte("v70-323-08", "323-10", "methodologie", "Information de l’industrie", "unique", 7,
    "Visite médicale : quel texte encadre sa qualité en France ?",
    ["Charte de l’information promotionnelle"],
    ["Certification par la HAS", "Cadeaux interdits"],
    "Méthode",
    "Avantages déclarés sur la base Transparence Santé.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 323 Analyse critique et niveaux de preuve", "https://pharmacomedicale.org"), saisie=unique("+Charte de l’information promotionnelle", "Serment d’Hippocrate", "Loi Kouchner", "Charte d’Ottawa")))
C(Carte("v70-323-09", "323-10", "methodologie", "Information de l’industrie", "unique", 6,
    "Où lire les liens entre un expert et les laboratoires ?",
    ["Base Transparence Santé"],
    ["Site public", "Montants publiés"],
    "Méthode",
    "Obligation de déclaration issue de la loi de 2011.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 323 Analyse critique et niveaux de preuve", "https://pharmacomedicale.org"), saisie=unique("+Base Transparence Santé", "Vidal", "Ameli", "Infoclimat")))
C(Carte("v70-323-10", "323-15", "methodologie", "Aveugle", "unique", 7,
    "Essai chirurgical : qui peut toujours être en aveugle, au minimum ?",
    ["L’évaluateur du critère"],
    ["Schéma PROBE", "Comité indépendant"],
    "Acteur",
    "D’autant plus utile que le critère est subjectif.",
    ("CONSORT 2010 · Schulz KF et al. BMJ 2010;340:c332", "https://doi.org/10.1136/bmj.c332"), saisie=unique("+L’évaluateur du critère", "Le chirurgien", "L’anesthésiste", "L’instrumentiste")))
C(Carte("v70-323-11", "323-15", "methodologie", "Aveugle", "unique", 7,
    "Deux médicaments de formes différentes : quel procédé garde l’aveugle ?",
    ["Double placebo"],
    ["Comprimé et injection", "Chaque patient reçoit les deux formes"],
    "Méthode",
    "Un seul des deux produits est actif dans chaque groupe.",
    ("CONSORT 2010 · Schulz KF et al. BMJ 2010;340:c332", "https://doi.org/10.1136/bmj.c332"), saisie=unique("+Double placebo", "Double dose", "Double randomisation", "Double consentement")))
C(Carte("v70-323-12", "323-15", "methodologie", "Aveugle", "unique", 7,
    "Un effet indésirable révèle le traitement reçu : quelle conséquence ?",
    ["Levée de l’aveugle"],
    ["Bradycardie, coloration des urines", "Questionner les patients"],
    "Pharmacologie",
    "Le biais d’évaluation redevient alors possible.",
    ("CONSORT 2010 · Schulz KF et al. BMJ 2010;340:c332", "https://doi.org/10.1136/bmj.c332"), saisie=unique("+Levée de l’aveugle", "Perte de puissance", "Erreur bêta", "Randomisation annulée")))
C(Carte("v70-323-13", "323-22", "methodologie", "Comparabilité initiale", "unique", 7,
    "Tableau 1 d’un essai : pourquoi éviter les tests de comparaison ?",
    ["Le hasard explique déjà les écarts"],
    ["Après randomisation correcte", "Juger la pertinence clinique"],
    "Méthode",
    "Un écart notable sur un facteur pronostique mérite un ajustement.",
    ("CONSORT 2010 · Schulz KF et al. BMJ 2010;340:c332", "https://doi.org/10.1136/bmj.c332"), saisie=unique("+Le hasard explique déjà les écarts", "Ils sont payants", "Ils prennent un an", "Ils sont interdits par la loi")))
C(Carte("v70-323-14", "323-22", "methodologie", "Comparabilité initiale", "unique", 7,
    "Quel procédé équilibre un facteur pronostique majeur dès le tirage ?",
    ["Stratification"],
    ["Par centre ou par stade", "Avant l’allocation"],
    "Méthode",
    "Utile surtout quand l’effectif est petit.",
    ("CONSORT 2010 · Schulz KF et al. BMJ 2010;340:c332", "https://doi.org/10.1136/bmj.c332"), saisie=unique("+Stratification", "Imputation", "Appariement a posteriori", "Double aveugle")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-323-15", "323-06", "methodologie", "Placebo", "unique", 7,
    "Placebo donné à l’insu du patient en soin courant : que dit la déontologie ?",
    ["Contraire à l’information due"],
    ["Code de déontologie", "Loyauté"],
    "Méthode",
    "Hors essai clinique.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 323 Analyse critique et niveaux de preuve", "https://pharmacomedicale.org"), saisie=unique("+Contraire à l’information due", "Recommandé par la HAS", "Obligatoire avant opioïde", "Réservé au pharmacien")))
C(Carte("v70-323-16", "323-08", "methodologie", "Sources d’information", "unique", 7,
    "Où lire gratuitement un résumé des caractéristiques du produit ?",
    ["Base publique des médicaments"],
    ["ANSM, HAS, Assurance maladie", "Notice aussi"],
    "Méthode",
    "Thésaurus des interactions : ANSM.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 323 Analyse critique et niveaux de preuve", "https://pharmacomedicale.org"), saisie=unique("+Base publique des médicaments", "Wikipédia", "PubMed", "Cochrane")))
C(Carte("v70-323-17", "323-08", "methodologie", "Sources d’information", "unique", 7,
    "Quelle collaboration publie des revues systématiques indépendantes ?",
    ["Cochrane"],
    ["Méthode standardisée", "Méta-analyses"],
    "Méthode",
    "PubMed : base bibliographique.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 323 Analyse critique et niveaux de preuve", "https://pharmacomedicale.org"), saisie=unique("+Cochrane", "LEEM", "PubMed", "Orphanet")))
C(Carte("v70-323-18", "323-20", "methodologie", "Validité", "unique", 7,
    "Essai sur des hommes de 40 ans, malade de 85 ans : quelle validité manque ?",
    ["Externe"],
    ["Population différente", "Extrapolation"],
    "Méthode",
    "Interne : biais maîtrisés.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 323 Analyse critique et niveaux de preuve", "https://pharmacomedicale.org"), saisie=unique("+Externe", "Interne", "Statistique", "Métrologique")))
C(Carte("v70-323-19", "323-21", "methodologie", "Protocole d’essai", "unique", 7,
    "Où vérifier que le critère principal n’a pas changé en cours d’essai ?",
    ["Registre public d’essais"],
    ["ClinicalTrials.gov", "Avant inclusion"],
    "Méthode",
    "Aussi protocole publié.",
    ("CONSORT 2010 · Schulz KF et al. BMJ 2010;340:c332", "https://doi.org/10.1136/bmj.c332"), saisie=unique("+Registre public d’essais", "Conclusion", "Bibliographie", "Remerciements")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-323-20", "323-11", "methodologie", "Niveaux de preuve", "unique", 7,
    "HAS : quel grade correspond à une preuve scientifique établie ?",
    ["A"],
    ["Niveau 1", "Essais de forte puissance"],
    "Méthode",
    "B : présomption, C : faible.",
    ("HAS · Niveau de preuve et gradation des recommandations de bonne pratique (2013)", "https://www.has-sante.fr"), saisie=unique("+A", "B", "AE", "D")))
C(Carte("v71-323-01", "323-03", "methodologie", "Hétérogénéité", "unique", 7,
    "Méta-analyse : quel indice chiffre l’hétérogénéité entre les essais ?",
    ["I²"],
    ["Exprimé en pourcentage", "Test Q de Cochran"],
    "Indice",
    "I² estime la part de variation entre essais qui n’est pas due au hasard. Au-delà de 50 %, l’hétérogénéité est jugée importante.",
    ("Collège national de pharmacologie médicale (CNPM) · Référentiel, item 323 Analyse critique et niveaux de preuve", "https://pharmacomedicale.org"), saisie=unique("+I²", "Coefficient kappa", "Alpha de Cronbach", "Coefficient de Pearson")))
C(Carte("v71-323-02", "323-23", "sante-publique", "Pharmacovigilance", "unique", 6,
    "Bénéfice-risque devenu défavorable après commercialisation : quelle mesure ?",
    ["Retrait de l’AMM"],
    ["Pharmacovigilance", "Agence du médicament"],
    "Mesure",
    "L’autorisation peut être suspendue ou retirée à tout moment. Le déremboursement, lui, répond à un service médical insuffisant.",
    ("HAS · Niveau de preuve et gradation des recommandations de bonne pratique (2013)", "https://www.has-sante.fr"), saisie=unique("+Retrait de l’AMM", "Baisse du prix", "Déremboursement", "Changement de nom")))
