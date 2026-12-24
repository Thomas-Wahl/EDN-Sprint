"""Item 139 · Soins palliatifs pluridisciplinaires chez un malade en phase palliative ou terminale."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

CEMP = ("Collège national des enseignants pour la formation universitaire en soins palliatifs (CNEFUSP) · Référentiel, items 139-141", "https://www.sfap.org")
SFAP = ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org")
LOI = ("Loi Claeys-Leonetti du 2 février 2016 · Code de la santé publique, articles L1110-5 à L1111-12", "https://www.legifrance.gouv.fr")
HAS = ("HAS 2016-2018 · Fin de vie : sédation profonde et continue, antalgie et prise en charge des symptômes", "https://www.has-sante.fr")

LOT = Lot(items=[139], theme={139: "prevention"}, icone={139: "care"}, etiquette={139: "Soins palliatifs"})
C = LOT.cartes.append

C(Carte("pall-principes", "139-01", "prises-en-charge", "Principes des soins palliatifs", "truefalse", 1,
    "Principes des soins palliatifs : vrai ou faux ?",
    ["Soins actifs, globaux, interdisciplinaires, sans hâter ni retarder la mort"],
    ["Qualité de vie", "Obstination déraisonnable"],
    "Principes fondamentaux",
    "Les soins palliatifs sont des soins actifs, continus, évolutifs, coordonnés et pratiqués par une équipe pluriprofessionnelle, dans une approche globale de la personne atteinte d’une maladie grave, évolutive ou terminale. Ils visent à soulager la douleur et les autres symptômes, à prendre en compte la souffrance psychologique, sociale et spirituelle, à préserver la qualité de vie et à soutenir les proches, jusque dans le deuil. Ils ne hâtent ni ne retardent la mort et refusent l’obstination déraisonnable.",
    LOI, saisie=vrai_faux("V Ce sont des soins actifs | Ce sont des soins passifs", "V Ils prennent en compte les proches et le deuil | Ils ignorent les proches", "V Ils refusent l’obstination déraisonnable | Ils acceptent l’obstination déraisonnable", "F Ils ont pour but de hâter le décès | Ils ne visent ni à hâter ni à retarder le décès", "F Ils sont réservés aux patients atteints de cancer | Ils concernent toutes les maladies graves évolutives")))
C(Carte("pall-organisation", "139-02", "sante-publique", "Organisation des soins palliatifs", "match", 1,
    "Associe chaque structure de soins palliatifs à son rôle.",
    ["USP : situations complexes ; EMSP : conseil ; LISP : lits dans un service ; HAD : domicile"],
    ["Gradation", "Équipe mobile"],
    "Organisation en France",
    "L’organisation est graduée : soins palliatifs dans tout service et à domicile (premier niveau), lits identifiés de soins palliatifs (LISP) dans des services confrontés à des fins de vie fréquentes, unités de soins palliatifs (USP) pour les situations les plus complexes. Les équipes mobiles de soins palliatifs (EMSP) conseillent et soutiennent les équipes sans se substituer au médecin référent ; à domicile, hospitalisation à domicile (HAD), équipes d’appui et réseaux, médecin traitant, et bénévoles d’accompagnement. Il existe des équipes ressources régionales de soins palliatifs pédiatriques.",
    CEMP, saisie=appariement(("Unité de soins palliatifs", "Situations les plus complexes"), ("Équipe mobile de soins palliatifs", "Conseil et soutien des équipes"), ("Lits identifiés de soins palliatifs", "Lits dédiés au sein d’un service"), ("Hospitalisation à domicile", "Soins techniques au domicile"))))
C(Carte("pall-identifier", "139-03", "methodologie", "Identifier une situation palliative", "single", 1,
    "Quelle question aide à identifier un patient relevant d’une démarche palliative ?",
    ["Seriez-vous surpris qu’il décède dans l’année ?"],
    ["Intuition du clinicien", "SPICT"],
    "Identification",
    "La « question surprise » (seriez-vous surpris que ce patient décède dans les 12 prochains mois ?) aide à repérer les patients qui pourraient bénéficier d’une démarche palliative ; si la réponse est non, on complète par des indicateurs (outil SPICT : déclin fonctionnel, hospitalisations répétées, perte de poids, symptômes persistants, souhait du patient). Une situation palliative ne se limite pas à la phase terminale ni au cancer : insuffisances d’organe, maladies neurodégénératives, grand âge.",
    SFAP, saisie=unique("+Seriez-vous surpris qu’il décède sous 1 an ?", "A-t-il plus de 80 ans ?", "A-t-il un cancer métastatique évolutif ?", "A-t-il demandé une sédation ?")))
C(Carte("pall-symptomes", "139-04", "signes", "Symptômes fréquents en phase palliative", "multi", 1,
    "Quels symptômes sont les plus fréquents en phase palliative ?",
    ["Douleur, asthénie, dyspnée, anorexie, nausées, constipation, anxiété, confusion"],
    ["Évaluer", "Échelles"],
    "Symptômes",
    "Les symptômes les plus fréquents sont la douleur, l’asthénie, l’anorexie et la perte de poids, la dyspnée, les nausées et vomissements, la constipation (surtout sous opioïdes), la bouche sèche, l’anxiété, la dépression, les troubles du sommeil, la confusion et, en fin de vie, l’encombrement. On les évalue régulièrement par des échelles (EVA, ESAS, échelles d’hétéroévaluation comme Algoplus ou Doloplus si le patient ne communique pas) et on les hiérarchise selon la gêne du patient.",
    CEMP, saisie=multiple("+Douleur", "+Dyspnée", "+Constipation", "+Confusion", "+Anxiété", "Hyperphagie")))
C(Carte("pall-recours", "139-05", "prises-en-charge", "Faire appel aux équipes ressources", "single", 1,
    "Score PALLIA 10 à 4 chez un patient hospitalisé : conduite ?",
    ["Faire appel à une équipe de soins palliatifs"],
    ["PALLIA 10", "Au moins 3"],
    "Seuil atteint",
    "L’outil PALLIA 10 (SFAP) aide à décider du recours à une équipe spécialisée : au-delà de 3 réponses positives (maladie grave évolutive, symptômes non soulagés, souffrance psychique, questionnement éthique, difficultés de l’entourage, demande d’euthanasie ou de sédation…), il est recommandé de faire appel à une équipe mobile de soins palliatifs, à un réseau ou à une USP. L’équipe référente reste responsable du patient.",
    SFAP, saisie=unique("+Contacter l’équipe mobile spécialisée", "Transférer en réanimation", "Attendre l’aggravation", "Arrêter les traitements en cours")))
C(Carte("pall-soins", "139-06", "prises-en-charge", "Démarche de soins", "order", 2,
    "Classe les étapes de la démarche de soins en phase palliative.",
    ["Évaluer les besoins, définir le projet avec le patient, soins de confort, réévaluer"],
    ["Projet de soins", "Anticipation"],
    "Démarche de soins",
    "La démarche de soins est interdisciplinaire : recueil des besoins et des priorités du patient et de ses proches, définition d’un projet de soins partagé (lieu de vie et de fin de vie, objectifs), soins de confort (bouche, peau, prévention des escarres, positionnement, alimentation plaisir), anticipation des complications (prescriptions anticipées personnalisées), puis réévaluation régulière et transmission aux autres intervenants.",
    CEMP, saisie=ordre("Évaluer les besoins du patient et des proches", "Définir le projet de soins avec le patient", "Mettre en place les soins de confort", "Anticiper les complications", "Réévaluer régulièrement")))
C(Carte("pall-traitement", "139-07", "methodologie", "Démarche de traitement et décisions de limitation", "truefalse", 2,
    "Décisions thérapeutiques en phase palliative : vrai ou faux ?",
    ["Proportionnalité, procédure collégiale si le patient ne peut s’exprimer"],
    ["Procédure collégiale", "Directives anticipées"],
    "Démarche de traitement",
    "La démarche thérapeutique repose sur la proportionnalité : un traitement inutile, disproportionné ou n’ayant d’autre effet que le maintien artificiel de la vie peut être limité ou arrêté (obstination déraisonnable). Si le patient peut s’exprimer, il décide après information. S’il ne le peut pas, la décision est prise par le médecin après procédure collégiale, en tenant compte des directives anticipées (qui s’imposent sauf urgence vitale ou si elles sont manifestement inappropriées), puis de la personne de confiance, puis des proches. La nutrition et l’hydratation artificielles sont des traitements. La sédation profonde et continue maintenue jusqu’au décès est un droit dans les conditions fixées par la loi de 2016.",
    LOI, saisie=vrai_faux("V La nutrition artificielle est un traitement | La nutrition artificielle est un soin de base qui ne peut être arrêté", "V Une procédure collégiale précède la limitation chez un patient hors d’état de s’exprimer | La limitation chez un patient hors d’état de s’exprimer se décide sans procédure", "V Les directives anticipées s’imposent au médecin sauf exceptions | Les directives anticipées sont seulement indicatives", "F La personne de confiance décide à la place du médecin | La personne de confiance est consultée mais ne décide pas", "F Arrêter un traitement est juridiquement un homicide | Arrêter un traitement déraisonnable est légal")))
C(Carte("pall-accompagnement", "139-08", "prises-en-charge", "Accompagnement du patient et des proches", "multi", 2,
    "Quels éléments font partie de l’accompagnement en fin de vie ?",
    ["Écoute, information, personne de confiance, soutien des proches, deuil"],
    ["Aidants", "Droits de l’entourage"],
    "Patient et proches",
    "L’accompagnement comprend : écoute et communication honnête et adaptée, respect des souhaits (lieu de fin de vie), recueil des directives anticipées et désignation de la personne de confiance, soutien psychologique et spirituel, aide aux proches (information, présence, aides sociales : congé de solidarité familiale, allocation journalière d’accompagnement d’une personne en fin de vie), bénévoles, et suivi du deuil. Éviter de parler de la mort avec le patient n’est pas une attitude recommandée.",
    CEMP, saisie=multiple("+Recueil des directives anticipées", "+Désignation d’une personne de confiance", "+Soutien des proches", "+Accompagnement du deuil", "Éviter d’aborder la mort avec le patient", "Interdire les visites")))
C(Carte("pall-symptomes-ttt", "139-09", "medicaments", "Traitement des symptômes", "match", 1,
    "Associe chaque symptôme de fin de vie à son traitement.",
    ["Dyspnée : morphine ; râles agoniques : scopolamine ; confusion agitée : halopéridol"],
    ["Morphine", "Scopolamine"],
    "Traitements symptomatiques",
    "Dyspnée : position, air frais, oxygène si hypoxémie, morphine à faible dose (et benzodiazépine si anxiété). Encombrement terminal (râles) : position latérale, réduction des apports hydriques, butylbromure de scopolamine ; aspirations à éviter. Nausées : traitement selon la cause (halopéridol, métoclopramide, sétrons). Confusion avec agitation : recherche d’une cause (fécalome, rétention, médicament) puis halopéridol. Détresse asphyxique ou hémorragie massive : sédation par midazolam. Douleur : paliers OMS, opioïdes.",
    HAS, saisie=appariement(("Dyspnée", "Morphine à faible dose"), ("Râles agoniques", "Scopolamine"), ("Confusion avec agitation", "Halopéridol"), ("Détresse asphyxique", "Midazolam"))))
C(Carte("pall-agonie", "139-10", "signes", "Phase agonique", "multi", 1,
    "Quels signes caractérisent la phase agonique ?",
    ["Troubles de conscience, respiration irrégulière, râles, marbrures, extrémités froides"],
    ["Ventilation", "Signes cutanés"],
    "Phase agonique",
    "La phase agonique (dernières heures à jours) associe altération progressive de la conscience, respiration irrégulière (pauses, respiration de Cheyne-Stokes, gasps), râles agoniques par encombrement, marbrures et refroidissement des extrémités, pouls filant, hypotension, oligoanurie. On privilégie le confort (soins de bouche, positionnement, arrêt des examens et traitements inutiles), on prévient et soutient les proches.",
    CEMP, saisie=multiple("+Respiration de Cheyne-Stokes", "+Râles agoniques", "+Marbrures des genoux", "+Extrémités froides", "+Altération de la conscience", "Polyurie")))
C(Carte("pall-specificites", "139-11", "prises-en-charge", "Spécificités selon la pathologie", "match", 2,
    "Associe chaque contexte à sa spécificité palliative.",
    ["SLA : décisions de ventilation et gastrostomie ; hématologie : transfusions ; réanimation : limitation"],
    ["Anticiper", "Trajectoire"],
    "Spécificités",
    "Cancers solides : déclin rapide en fin d’évolution, douleur, urgences (compression, hypercalcémie). Hémopathies : transitions brutales, questions de transfusion et d’infections, accès plus tardif aux soins palliatifs. Maladies neurologiques (SLA) : décisions anticipées sur la ventilation non invasive, la gastrostomie, la trachéotomie, troubles de communication. Insuffisances d’organe : trajectoire en dents de scie. Réanimation : décisions de limitation et d’arrêt des thérapeutiques. Gériatrie : déclin lent, troubles cognitifs, place des proches.",
    CEMP, saisie=appariement(("Sclérose latérale amyotrophique", "Décisions anticipées sur ventilation et gastrostomie"), ("Leucémie aiguë", "Questions de transfusion en fin de vie"), ("Insuffisance cardiaque", "Évolution en dents de scie"), ("Réanimation", "Limitation et arrêt des thérapeutiques"))))

# --- variantes 2026-12 ---
C(Carte("pall-v-recours", "139-05", "prises-en-charge", "Équipes ressources en soins palliatifs", "truefalse", 6,
    "Recours aux équipes de soins palliatifs : vrai ou faux ?",
    ["EMSP, USP, HAD, réseaux"],
    ["Mobile", "Domicile", "Précoce"],
    "Ressources",
    "Ressources : équipes mobiles de soins palliatifs (conseil et soutien des soignants référents, sans se substituer à eux), unités de soins palliatifs (situations complexes), lits identifiés, HAD et réseaux pour le domicile. Recours possible précocement, l’outil PALLIA 10 aidant à le décider.",
    SFAP, saisie=vrai_faux("V Une équipe mobile conseille les soignants référents | Une équipe mobile remplace les soignants référents",
                           "V L’HAD peut assurer des soins palliatifs à domicile | L’HAD ne pratique pas les soins palliatifs",
                           "F Le recours est réservé aux dernières heures de vie | Le recours peut être précoce")))
C(Carte("pall-v-dysp", "139-09", "medicaments", "Dyspnée en fin de vie", "single", 6,
    "Fin de vie, dyspnée inconfortable malgré l’oxygène. Traitement de première ligne ?",
    ["Morphine à faible dose"],
    ["Opioïde", "Titration", "Confort"],
    "Soulager la sensation",
    "Symptômes en phase palliative : dyspnée (morphine à faible dose, ± benzodiazépine si anxiété), râles agoniques (scopolamine, arrêt des perfusions), douleur (paliers OMS, titration morphinique), nausées (antiémétiques selon la cause), confusion agitée (cause, halopéridol), constipation (laxatifs avec opioïdes).",
    CEMP, saisie=unique("+Morphine à faible dose", "Corticoïdes IV", "Antibiotique", "Diurétique")))
C(Carte("pall-v-ident", "139-03", "sante-publique", "Démarche palliative", "single", 6,
    "Une démarche palliative peut débuter ?",
    ["Dès l’annonce du diagnostic"],
    ["Précocité", "Maladie grave", "Intégration"],
    "Pas seulement la fin",
    "Les soins palliatifs concernent toute maladie grave, évolutive ou terminale ; la démarche peut débuter tôt, en parallèle des traitements spécifiques. Aide à l’identification : « Seriez-vous surpris que ce patient décède dans les 12 mois ? », outils SPICT, PALLIA 10.",
    CEMP, saisie=unique("+Dès l’annonce du diagnostic", "Aux dernières heures de vie", "Après l’arrêt des traitements spécifiques", "Sur demande de la famille")))
C(Carte("pall-v-eva", "139-04", "scores", "Évaluer les symptômes", "single", 6,
    "Évaluation de la douleur chez un patient palliatif communicant ?",
    ["Échelle visuelle analogique"],
    ["Réglette", "Soi-même", "0 à 100"],
    "Autoévaluation",
    "Évaluer les symptômes fréquents (douleur, asthénie, dyspnée, anorexie, nausées, constipation, anxiété, confusion) : autoévaluation si le patient communique (EVA, EN, échelle verbale simple, ESAS), hétéroévaluation sinon (Algoplus, Doloplus).",
    SFAP, saisie=unique("+Échelle visuelle analogique", "Algoplus", "Doloplus", "Échelle de Glasgow")))
C(Carte("pall-v-agonie", "139-10", "signes", "Phase agonique", "truefalse", 6,
    "Phase agonique : vrai ou faux ?",
    ["Coma, respiration irrégulière, râles, marbrures"],
    ["Peau", "Souffle", "Encombrement"],
    "Dernières heures",
    "Phase agonique : troubles de la conscience jusqu’au coma, respiration irrégulière (pauses, gasps), râles agoniques, marbrures, extrémités froides, hypotension. Arrêter les traitements inutiles et l’hydratation artificielle, qui majore l’encombrement ; accompagner les proches.",
    CEMP, saisie=vrai_faux("V Les marbrures sont un signe de phase agonique | Les marbrures écartent une phase agonique",
                           "V La respiration devient irrégulière | La respiration devient régulière et ample",
                           "F L’hydratation artificielle réduit les râles | L’hydratation artificielle peut majorer les râles")))
C(Carte("pall-w-emsp", "139-05", "prises-en-charge", "Équipes ressources", "single", 6,
    "Situation palliative complexe en service de médecine : équipe à solliciter ?",
    ["EMSP"],
    ["Conseil", "Transversal", "Hôpital"],
    "Appui aux soignants",
    "L’équipe mobile de soins palliatifs conseille et soutient les soignants dans les services ; les unités de soins palliatifs accueillent les situations les plus complexes ; réseaux et HAD au domicile.",
    SFAP, saisie=unique("+EMSP", "Équipe de réanimation", "Médecin du travail", "CPP")))
C(Carte("pall-w-dyspnee", "139-09", "medicaments", "Symptômes palliatifs", "single", 6,
    "Dyspnée réfractaire en phase palliative : médicament de première intention ?",
    ["Morphine à faible dose"],
    ["Opioïde", "Sensation", "Titration"],
    "Soulagement",
    "En phase palliative, la dyspnée réfractaire est soulagée par la morphine à faible dose, associée à l’oxygène si hypoxémie, aux benzodiazépines si anxiété, et aux mesures non médicamenteuses (ventilateur, position).",
    CEMP, saisie=unique("+Morphine à faible dose", "Midazolam à forte dose", "Diurétique", "Bronchodilatateur")))
C(Carte("pall-w-ident", "139-03", "methodologie", "Identifier une situation palliative", "single", 6,
    "Outil simple de repérage d’un patient relevant des soins palliatifs ?",
    ["Question surprise"],
    ["Pronostic", "Douze mois", "Anticipation"],
    "Intuition clinique",
    "La question surprise (« serais-je surpris si ce patient décédait dans les 12 mois ? ») et l’outil PALLIA 10 aident à repérer les patients relevant d’une démarche palliative.",
    SFAP, saisie=unique("+Question surprise", "Score de Glasgow", "Indice de masse corporelle", "Âge supérieur à 80 ans isolément")))
C(Carte("pall-w-douleur-eval", "139-04", "methodologie", "Évaluation des symptômes", "single", 6,
    "Patient non communicant en phase palliative : évaluation de la douleur ?",
    ["Échelle d’hétéroévaluation"],
    ["Algoplus", "Doloplus", "Comportement"],
    "Observation",
    "Chez un patient non communicant, la douleur est évaluée par hétéroévaluation (Algoplus, Doloplus, ECPA) ; chez le patient communicant, autoévaluation (EVA, EN).",
    CEMP, saisie=unique("+Échelle d’hétéroévaluation", "EVA", "Échelle numérique", "Impossible")))
C(Carte("pall-w-agonie", "139-10", "signes", "Phase agonique", "single", 6,
    "Signe respiratoire caractéristique de la phase agonique ?",
    ["Râles"],
    ["Encombrement", "Bruit", "Fin de vie"],
    "Encombrement terminal",
    "Phase agonique : troubles de conscience, marbrures, extrémités froides, respiration irrégulière (pauses, gasps), râles agoniques ; traitement anticholinergique (scopolamine), soins de bouche, accompagnement.",
    CEMP, saisie=unique("+Râles", "Stridor", "Wheezing", "Toux purulente")))
C(Carte("pall-w-principes", "139-01", "methodologie", "Principes des soins palliatifs", "single", 6,
    "Soins palliatifs : objectif principal ?",
    ["Qualité de vie"],
    ["Confort", "Globalité", "Proches"],
    "Approche globale",
    "Les soins palliatifs sont des soins actifs, continus, globaux, visant la qualité de vie du patient et de ses proches ; ils peuvent débuter tôt, en parallèle des traitements spécifiques.",
    CEMP, saisie=unique("+Qualité de vie", "Guérison", "Allongement de la vie coûte que coûte", "Raccourcir la vie")))
C(Carte("pall-w-had", "139-02", "sante-publique", "Organisation des soins palliatifs", "single", 6,
    "Patient en fin de vie souhaitant rester chez lui, soins complexes : structure ?",
    ["Hospitalisation à domicile"],
    ["Maison", "Infirmiers", "Coordination"],
    "Lieu de vie",
    "Au domicile : médecin traitant, infirmiers, HAD pour les soins complexes, réseaux ou dispositifs d’appui à la coordination ; à l’hôpital : EMSP, lits identifiés et unités de soins palliatifs.",
    SFAP, saisie=unique("+Hospitalisation à domicile", "Urgences", "Réanimation", "Soins de suite")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("pall-u-sympt", "139-04", "signes", "Symptômes en phase palliative", "multi", 5,
    "Phase palliative : symptômes fréquents à rechercher ?",
    ["Bouche sèche", "Troubles du sommeil", "Perte de poids", "Dyspnée"],
    ["Confort", "Évaluation", "Échelles"],
    "Symptômes",
    "Symptômes fréquents en phase palliative : douleur, dyspnée, asthénie, anorexie et perte de poids, bouche sèche, nausées, constipation, troubles du sommeil, anxiété, confusion ; on les évalue régulièrement par des échelles (EVA, échelle verbale simple, ESAS).",
    SFAP, saisie=multiple("+Bouche sèche", "+Troubles du sommeil", "+Perte de poids", "Polyurie", "Hypertension artérielle", "Polyglobulie")))
C(Carte("pall-u-echelle", "139-04", "scores", "Évaluation des symptômes", "single", 5,
    "Patient palliatif fatigué, incapable d’utiliser l’EVA : échelle d’autoévaluation possible ?",
    ["Échelle verbale simple"],
    ["Mots", "Autoévaluation", "Simplicité"],
    "Échelle",
    "Les symptômes s’évaluent régulièrement par des échelles : EVA, échelle numérique, échelle verbale simple si le patient ne peut utiliser l’EVA ; hétéro-évaluation (Algoplus, Doloplus) si la communication est impossible.",
    SFAP, saisie=unique("+Échelle verbale simple", "Score de Glasgow", "Échelle de Borg", "Score MMSE")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("pall-s-sym1", "139-09", "medicaments", "Râles agoniques", "single", 5,
    "Fin de vie, râles agoniques : mesure non médicamenteuse associée ?",
    ["Réduire les apports hydriques"],
    ["Encombrement", "Hydratation", "Scopolamine"],
    "Symptômes",
    "Symptômes en phase palliative : dyspnée (morphine à faible dose, oxygène si hypoxémie, benzodiazépine si anxiété), râles agoniques (scopolamine, réduction des apports hydriques, positionnement), douleur, nausées, anxiété, confusion.",
    SFAP, saisie=unique("+Réduire les apports hydriques", "Augmenter l’hydratation IV", "Aspirations répétées", "Kinésithérapie")))
C(Carte("pall-s-sym2", "139-09", "medicaments", "Dyspnée et anxiété", "single", 5,
    "Dyspnée de fin de vie avec forte anxiété : classe à associer à la morphine ?",
    ["Benzodiazépine"],
    ["Midazolam", "Angoisse", "Confort"],
    "Symptômes",
    "La dyspnée de fin de vie se traite par morphine à faible dose, oxygène si hypoxémie, et benzodiazépine (midazolam) en cas d’anxiété associée.",
    SFAP, saisie=unique("+Benzodiazépine", "Bêtabloquant", "Antibiotique", "Thiazidique")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("pall-q-id1", "139-03", "scores", "PALLIA 10", "single", 5,
    "Outil en 10 questions repérant le besoin d’une démarche palliative ?",
    ["PALLIA 10"],
    ["Repérage", "SFAP", "Questionnaire"],
    "Outil",
    "La question surprise (« Seriez-vous surpris que ce patient décède dans les 12 prochains mois ? ») et l’outil PALLIA 10 aident à repérer les patients relevant d’une démarche palliative ; une situation palliative ne se limite ni à la phase terminale ni au cancer.",
    SFAP, saisie=unique("+PALLIA 10", "Échelle PPS de performance palliative", "Glasgow", "IADL")))
C(Carte("pall-q-id2", "139-03", "methodologie", "Palliatif non cancéreux", "truefalse", 4,
    "Soins palliatifs : vrai ou faux ?",
    ["Démarche précoce et large"],
    ["Phase", "Pathologie"],
    "Champ",
    "Une démarche palliative peut débuter dès l’annonce d’une maladie grave, en parallèle des traitements, et concerne aussi les insuffisances d’organe et maladies neurologiques.",
    CEMP, saisie=vrai_faux("V Ils concernent l’insuffisance cardiaque terminale | Ils concernent surtout le cancer",
                           "V Ils peuvent accompagner des traitements spécifiques | Ils excluent les traitements spécifiques",
                           "F Ils débutent dans les dernières heures de vie | Ils peuvent débuter bien avant la phase terminale")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("pall-g-rec1", "139-05", "methodologie", "Soins palliatifs : domicile", "single", 5,
    "Patient en soins palliatifs complexes souhaitant rester chez lui : recours possible ?",
    ["Hospitalisation à domicile"],
    ["Maison", "Soins techniques"],
    "Recours",
    "Ressources palliatives : équipes mobiles (EMSP) à l’hôpital, unités de soins palliatifs (USP) pour les situations les plus complexes, lits identifiés (LISP), hospitalisation à domicile, équipes territoriales ; PALLIA 10 aide à décider du recours.",
    SFAP, saisie=unique("+Hospitalisation à domicile", "Service de réanimation", "Centre de rééducation", "Unité de long séjour")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("pall-d-ago1", "139-10", "signes", "Phase agonique", "multi", 4,
    "Signes de la phase agonique ?",
    ["Pouls filant, marbrures, râles, troubles respiratoires"],
    ["Dernières heures", "Défaillance"],
    "Fin de vie",
    "Phase agonique (dernières heures à jours) : altération de la conscience, pouls filant, marbrures, extrémités froides, respiration irrégulière (Cheyne-Stokes, pauses), râles agoniques. On privilégie le confort : arrêter les traitements inutiles et l’arrêt des examens, soins de bouche, accompagnement des proches.",
    SFAP, saisie=multiple("+Pouls filant", "+Marbrures", "+Râles agoniques", "Hypertension artérielle", "Fièvre à 40 °C")))
C(Carte("pall-d-ago2", "139-10", "prises-en-charge", "Soins en phase agonique", "multi", 5,
    "Phase agonique : mesures prioritaires ?",
    ["Confort, soins de bouche, arrêt des examens"],
    ["Inutile", "Proches"],
    "Priorité",
    "On privilégie le confort : soins de bouche, arrêt des traitements et examens inutiles, traitement des symptômes, présence des proches.",
    SFAP, saisie=multiple("+Soins de bouche", "+Arrêt des examens biologiques", "+Arrêt des traitements inutiles", "Bilan biologique quotidien", "Scanner de contrôle")))
C(Carte("pall-d-org1", "139-02", "sante-publique", "Organisation graduée", "single", 4,
    "Soins palliatifs : structure du recours le plus spécialisé ?",
    ["Unité de soins palliatifs"],
    ["Troisième niveau", "Situations complexes"],
    "Gradation",
    "L’organisation est graduée : premier niveau, prise en charge dans tous les services et à domicile ; lits identifiés de soins palliatifs dans des services confrontés à des fins de vie fréquentes ; unités de soins palliatifs pour les situations les plus complexes. Les équipes mobiles soutiennent les équipes sans se substituer au médecin référent ; il existe des équipes ressources régionales de soins palliatifs pédiatriques et des dispositifs d’appui à la coordination.",
    SFAP, saisie=unique("+Unité de soins palliatifs", "Lits identifiés en service de médecine", "Équipe mobile de soins palliatifs", "Médecin traitant à domicile")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("pall-r-dem1", "139-06", "prises-en-charge", "Démarche palliative", "multiple", 4,
    "Phase palliative : éléments de la démarche de soins ?",
    ["Priorités du patient", "Prescriptions anticipées personnalisées", "Alimentation plaisir", "Transmission aux intervenants"],
    ["Confort", "Entourage"],
    "Démarche",
    "Évaluer les besoins et les priorités du patient, définir les objectifs (confort), prescriptions anticipées personnalisées, soins de bouche, prévention des escarres, alimentation plaisir, soutien de l’entourage, transmission aux autres intervenants.",
    SFAP, saisie=multiple("+Priorités du patient", "+Prescriptions anticipées personnalisées", "+Alimentation plaisir", "+Transmission aux intervenants", "Bilan biologique quotidien", "Nutrition parentérale d’office")))
C(Carte("pall-r-spe1", "139-11", "prises-en-charge", "Trajectoires de fin de vie", "match", 5,
    "Associer maladie et trajectoire palliative",
    ["Associer"],
    ["Trajectoire", "Évolution"],
    "Spécificités",
    "Cancers solides : état fonctionnel conservé puis déclin rapide en fin d’évolution ; hémopathies malignes : transitions brutales, accès plus tardif aux soins palliatifs ; insuffisances d’organe : déclin en dents de scie avec décompensations ; maladies neurologiques : déclin lent, troubles de communication et de déglutition.",
    CEMP, saisie=appariement(("Cancer solide", "Déclin rapide final"), ("Insuffisance cardiaque", "Dents de scie"), ("Maladie neurodégénérative", "Déclin lent"), ("Hémopathie maligne", "Transitions brutales"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("pall-t-acc1", "139-08", "prises-en-charge", "Accompagnement en fin de vie", "truefalse", 4,
    "Accompagnement en phase palliative : vrai ou faux ?",
    ["Évaluer"],
    ["Entourage", "Spirituel"],
    "Démarche",
    "Communication honnête et progressive, respect des souhaits (directives anticipées, personne de confiance), soutien psychologique, social et spirituel, aides sociales, congé de solidarité familiale pour les proches. Éviter de parler de la mort avec le patient n’est pas une attitude recommandée.",
    SFAP, saisie=vrai_faux("V Parler de la mort si le patient le souhaite | Éviter de parler de la mort", "V Congé de solidarité familiale pour les proches | Pas de congé pour les proches", "V Besoins spirituels pris en compte | Besoins spirituels hors du soin")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("pall-o-def1", "139-01", "methodologie", "Principes des soins palliatifs", "truefalse", 3,
    "Soins palliatifs : moment et acteurs, vrai ou faux ?",
    ["Évaluer"],
    ["Pluriprofessionnelle", "Globale"],
    "Principes",
    "Soins actifs et continus, dans une approche globale de la personne atteinte d’une maladie grave, évolutive ou terminale, pratiqués par une équipe pluriprofessionnelle ; ils visent à soulager la douleur, à prendre en compte la souffrance psychologique, sociale et spirituelle, et peuvent être menés en parallèle des traitements spécifiques.",
    SFAP, saisie=vrai_faux("V Possibles en parallèle des traitements spécifiques | Réservés à l’arrêt des traitements", "V Équipe pluriprofessionnelle | Médecin isolé", "V Souffrance psychologique prise en compte | Douleur physique prioritaire")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("pall-c-sym1", "139-09", "prises-en-charge", "Encombrement terminal", "multiple", 3,
    "Encombrement bronchique terminal : prise en charge ?",
    ["Position latérale", "Scopolamine", "Réduire les apports hydriques"],
    ["Râles", "Agonie"],
    "Traitement",
    "Encombrement terminal : position latérale, réduction des apports hydriques, anticholinergique (scopolamine) ; aspirations à éviter (inconfortables) ; information des proches.",
    SFAP, saisie=multiple("+Position latérale", "+Scopolamine", "+Réduire les apports hydriques", "Aspirations répétées", "Hydratation intraveineuse abondante")))
C(Carte("pall-c-sym2", "139-09", "prises-en-charge", "Dyspnée en phase palliative", "truefalse", 3,
    "Dyspnée en soins palliatifs : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Morphine", "Confort"],
    "Traitement",
    "Traitement selon la cause si possible ; morphine à faible dose pour la sensation de dyspnée, associée à l’oxygène si hypoxémie ; benzodiazépine si composante anxieuse ; ventilateur, position.",
    SFAP, saisie=vrai_faux("V Morphine faible dose efficace | Morphine contre-indiquée", "V Oxygène si hypoxémie | Oxygène quelle que soit la saturation", "V Benzodiazépine si anxiété | Benzodiazépine en première intention sans morphine")))
C(Carte("pall-c-sym3", "139-09", "prises-en-charge", "Symptôme palliatif et traitement", "match", 3,
    "Symptôme en phase palliative et traitement : appariez.",
    ["Appariement"],
    ["Confort", "Soins palliatifs"],
    "Symptômes",
    "Occlusion digestive inopérable : anti-sécrétoires (octréotide, scopolamine) et corticoïdes. Nausées : antiémétique selon la cause. Agitation terminale : midazolam. Constipation sous opioïdes : laxatifs systématiques.",
    SFAP, saisie=appariement(("Occlusion inopérable", "Octréotide"), ("Agitation terminale", "Midazolam"), ("Constipation sous opioïdes", "Laxatifs"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("pall-q2-sym1", "139-04", "scores", "Symptômes en phase palliative", "truefalse", 3,
    "Évaluation des symptômes en soins palliatifs : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fin de vie", "Confort"],
    "Évaluation",
    "Symptômes fréquents : douleur, dyspnée, asthénie, anorexie, nausées, constipation, anxiété, confusion. Évaluation régulière par des échelles (ESAS), autoévaluation si le patient communique, hétéroévaluation (Doloplus, Algoplus) si la communication est impossible ; hiérarchiser selon la gêne du patient.",
    SFAP, saisie=vrai_faux("V Hiérarchiser selon la gêne du patient | Hiérarchiser selon la biologie", "V Doloplus si communication impossible | Doloplus conçu pour les enfants", "V Constipation fréquente | Constipation rare sous opioïdes")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("pall-w2-org1", "139-02", "sante-publique", "Organisation des soins palliatifs", "match", 2,
    "Associer chaque niveau de soins palliatifs à son rôle.",
    ["Appariement"],
    ["Fin de vie", "Gradation"],
    "Organisation",
    "L’organisation est graduée : premier niveau, prise en charge dans tous les services et au domicile (médecin traitant, HAD) ; lits identifiés de soins palliatifs (LISP) dans les services fréquemment confrontés ; unités de soins palliatifs (USP) pour les situations les plus complexes ; équipes mobiles (EMSP) en appui. Dispositifs d’appui à la coordination. Il existe des équipes ressources régionales de soins palliatifs pédiatriques.",
    SFAP, saisie=appariement(("USP", "Situations les plus complexes"), ("EMSP", "Appui aux équipes"), ("LISP", "Lits dans un service non spécialisé"))))

# --- couverture 2026-12 (vague 30) ---

# --- couverture 2026-12 (vague 35) ---
C(Carte("pall-c3-res1", "139-05", "prises-en-charge", "Soins palliatifs : ressources", "match", 2,
    "Situation palliative et ressource : appariez.",
    ["Appariement"],
    ["Fin de vie", "Ressources"],
    "Ressources",
    "Recours aux ressources palliatives : équipe mobile de soins palliatifs (conseil en service), unité de soins palliatifs (situations les plus complexes), HAD et réseaux (domicile), lits identifiés ; l’outil PALLIA 10 aide à décider du recours à une équipe spécialisée, au-delà de 3 réponses positives ; recours possible précocement dans toute maladie grave évolutive.",
    SFAP, saisie=appariement(("Situation complexe en service", "Équipe mobile"), ("Souhait de rester à domicile", "HAD"), ("Situation la plus complexe", "Unité de soins palliatifs"))))
C(Carte("pall-c3-ind1", "139-03", "signes", "Soins palliatifs : indicateurs", "multiple", 2,
    "Indicateurs d’une situation relevant de soins palliatifs ?",
    ["Déclin fonctionnel", "Hospitalisations répétées", "Perte de poids"],
    ["Soins palliatifs", "Repérage"],
    "Repérage",
    "Repérage : question surprise (« serais-je surpris si ce patient décédait dans les 12 mois ? »), on complète par des indicateurs généraux (déclin fonctionnel, hospitalisations répétées, perte de poids, demande du patient) et spécifiques de la maladie ; PALLIA 10 ; démarche palliative possible dès l’annonce du diagnostic.",
    SFAP, saisie=multiple("+Déclin fonctionnel", "+Hospitalisations répétées", "+Perte de poids", "Âge de plus de 60 ans", "Hypertension contrôlée")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("pall-d3-ago1", "139-10", "prises-en-charge", "Phase agonique : râles", "unique", 2,
    "Phase agonique, râles : traitement ?",
    ["Scopolamine"],
    ["Fin de vie", "Respiration"],
    "Traitement",
    "Phase agonique (dernières heures à jours) : troubles de conscience, respiration irrégulière avec pauses, râles agoniques, marbrures, extrémités froides, pouls filant ; priorité au confort : arrêt des examens et traitements inutiles, soins de bouche, position latérale, anticholinergique (scopolamine) pour les râles, limitation des aspirations ; accompagner les proches.",
    SFAP, saisie=unique("+Scopolamine", "Aspirations trachéales répétées chaque heure", "Furosémide", "Oxygénothérapie à haut débit")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("pall-e3-proj1", "139-06", "prises-en-charge", "Phase palliative : projet de soins", "truefalse", 2,
    "Démarche palliative et projet de soins : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Fin de vie", "Soins"],
    "Projet",
    "Démarche palliative : évaluation globale des besoins (physiques, psychologiques, sociaux, spirituels), projet de soins discuté avec le patient (et sa personne de confiance), réévalué régulièrement, réunion pluriprofessionnelle, anticipation des situations de crise (prescriptions anticipées), soutien de l’entourage.",
    SFAP, saisie=vrai_faux("V Projet réévalué régulièrement | Projet fixé une fois pour toutes", "V Prescriptions anticipées des situations de crise | Pas d’anticipation des crises", "F Entourage exclu de la démarche | Entourage soutenu dans la démarche")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("pall-g3-had1", "139-05", "sante-publique", "Soins palliatifs : structures", "match", 2,
    "Structure de soins palliatifs et mission : appariez.",
    ["Appariement"],
    ["Palliatif", "Ressources"],
    "Structures",
    "Organisation des soins palliatifs : EMSP (équipe mobile : conseil et soutien des équipes, intervient sans prendre en charge directement), USP (unité de soins palliatifs : situations les plus complexes), LISP (lits identifiés en service), HAD (hospitalisation à domicile), réseaux et équipes territoriales.",
    SFAP, saisie=appariement(("EMSP", "Conseil aux équipes"), ("USP", "Situations les plus complexes"), ("HAD", "Soins hospitaliers à domicile"), ("LISP", "Lits identifiés en service"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("pall-i3-ago1", "139-10", "signes", "Phase agonique : clinique", "multiple", 2,
    "Phase agonique : signes et accompagnement ?",
    ["Respiration de Cheyne-Stokes", "Limitation des aspirations", "Présence des proches"],
    ["Fin de vie", "Palliatif"],
    "Agonie",
    "Phase agonique (dernières heures à jours) : altération progressive de la conscience, respiration de Cheyne-Stokes, râles agoniques, marbrures, extrémités froides ; position latérale, limitation des aspirations, soins de bouche ; accompagner et soutenir les proches, favoriser leur présence.",
    SFAP, saisie=multiple("+Respiration de Cheyne-Stokes", "+Limitation des aspirations", "+Présence des proches", "Hydratation intraveineuse abondante", "Examens biologiques quotidiens")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("pall-n3-ago1", "139-10", "signes", "Phase agonique", "multiple", 2,
    "Phase agonique : signes cliniques ?",
    ["Marbrures", "Pauses respiratoires", "Oligoanurie", "Troubles de la conscience"],
    ["Fin de vie", "Agonie"],
    "Agonie",
    "La phase agonique (dernières heures à jours) associe altération progressive de la conscience jusqu’au coma, troubles respiratoires (pauses, respiration irrégulière, râles), défaillance circulatoire (hypotension, marbrures, extrémités froides), oligoanurie ; on prévient l’encombrement (position latérale, anticholinergiques) et on soulage, accompagnement des proches.",
    SFAP, saisie=multiple("+Marbrures", "+Pauses respiratoires", "+Oligoanurie", "+Troubles de la conscience", "Hypertension artérielle", "Polyurie")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("pall-u3-nut1", "139-07", "prises-en-charge", "Nutrition artificielle en fin de vie", "unique", 2,
    "Nutrition artificielle en phase terminale : statut juridique ?",
    ["Un traitement"],
    ["Fin de vie", "Nutrition"],
    "Statut",
    "Loi Claeys-Leonetti : la nutrition et l’hydratation artificielles sont des traitements, pouvant être limités ou arrêtés au titre du refus de l’obstination déraisonnable, après procédure collégiale si le patient ne peut s’exprimer ; les soins de confort (bouche, peau) sont toujours poursuivis.",
    LOI, saisie=unique("+Un traitement", "Un soin de base obligatoire", "Un acte interdit", "Une décision de la famille seule")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-139-01", "139-01", "sante-publique", "Soins palliatifs", "unique", 4,
    "Soins palliatifs : à partir de quel moment les introduire ?",
    ["Dès le diagnostic grave"],
    ["Précoces", "Avec les traitements spécifiques"],
    "Santé publique",
    "L’intégration précoce améliore qualité de vie et parfois survie.",
    ("Loi Claeys-Leonetti du 2 février 2016 · Code de la santé publique, articles L1110-5 à L1111-12", "https://www.legifrance.gouv.fr"), saisie=unique("+Dès le diagnostic grave", "Dernières 48 h", "Après l’arrêt de tout soin", "À la demande de la CPAM")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-139-02", "139-01", "sante-publique", "Soins palliatifs", "unique", 5,
    "Loi garantissant à tous l’accès aux soins palliatifs : quelle année ?",
    ["1999"],
    ["Loi du 9 juin", "Avant la loi Leonetti"],
    "Seuil",
    "1999 accès, 2005 Leonetti, 2016 Claeys-Leonetti.",
    ("Loi Claeys-Leonetti du 2 février 2016 · Code de la santé publique, articles L1110-5 à L1111-12", "https://www.legifrance.gouv.fr"), saisie=unique("+1999", "1975", "1988", "2012")))
C(Carte("v70-139-03", "139-03", "scores", "Soins palliatifs", "unique", 4,
    "Indice OMS à 4 : dans quel état est le patient ?",
    ["Alité en permanence"],
    ["Performance status", "Aide complète"],
    "Évaluation",
    "0 normal, 1 gêné, 2 alité moins de la moitié du jour, 3 plus de la moitié, 4 toujours.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Alité en permanence", "Activité normale", "Debout toute la journée", "Décédé")))
C(Carte("v70-139-04", "139-04", "medicaments", "Soins palliatifs", "unique", 7,
    "Hoquet rebelle en soins palliatifs : quel médicament proposer ?",
    ["Baclofène"],
    ["Spasme du diaphragme", "Sédation à surveiller"],
    "Traitement",
    "Autres options : chlorpromazine, métoclopramide.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Baclofène", "Lopéramide", "Furosémide", "Oméprazole seul")))
C(Carte("v70-139-05", "139-07", "prises-en-charge", "Fin de vie", "unique", 4,
    "Soif en fin de vie, langue sèche : comment soulager le mieux ?",
    ["Soins de bouche"],
    ["Toutes les 2 à 4 heures", "Confort"],
    "Prise en charge",
    "La soif du mourant vient de la sécheresse buccale, pas d’un manque de perfusion.",
    ("Loi Claeys-Leonetti du 2 février 2016 · Code de la santé publique, articles L1110-5 à L1111-12", "https://www.legifrance.gouv.fr"), saisie=unique("+Soins de bouche", "Perfusion de 2 litres", "Gavage", "Oxygène sec")))
C(Carte("v70-139-06", "139-08", "sante-publique", "Fin de vie", "unique", 5,
    "Congé de solidarité familiale : durée maximale initiale ?",
    ["3 mois"],
    ["Proche en fin de vie", "Renouvelable une fois"],
    "Repère",
    "Une allocation journalière d’accompagnement peut être versée 21 jours.",
    ("Collège national des enseignants pour la formation universitaire en soins palliatifs (CNEFUSP) · Référentiel, items 139-141", "https://www.sfap.org"), saisie=unique("+3 mois", "3 jours", "2 semaines", "2 ans")))
C(Carte("v70-139-07", "139-11", "prises-en-charge", "Insuffisance cardiaque terminale", "unique", 5,
    "Défibrillateur implanté en fin de vie : quelle fonction désactiver ?",
    ["Les chocs"],
    ["Aimant possible", "Décision anticipée"],
    "Prise en charge",
    "Des chocs douloureux au moment du décès sont évités ; la stimulation peut rester.",
    ("Collège national des enseignants pour la formation universitaire en soins palliatifs (CNEFUSP) · Référentiel, items 139-141", "https://www.sfap.org"), saisie=unique("+Les chocs", "La stimulation", "Le moniteur de nuit", "L’oxygène")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-139-08", "139-02", "methodologie", "Soins palliatifs", "unique", 7,
    "Proche en fin de vie : quel congé peut prendre un salarié ?",
    ["Congé de solidarité familiale"],
    ["3 mois renouvelables", "Allocation journalière"],
    "Méthode",
    "L’allocation est versée par l’assurance maladie, 21 jours à temps plein.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Congé de solidarité familiale", "Congé parental", "Congé sabbatique", "Congé de formation")))
C(Carte("v70-139-09", "139-05", "prises-en-charge", "Soins palliatifs", "unique", 6,
    "Équipe mobile de soins palliatifs : qui garde la prescription ?",
    ["Le médecin référent"],
    ["Rôle de conseil", "Pas de lits propres"],
    "Acteur",
    "Elle se déplace au lit du malade et soutient les soignants.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Le médecin référent", "Le psychologue de l’équipe", "L’agence régionale", "Le bénévole")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-139-10", "139-05", "sante-publique", "Soins palliatifs", "unique", 7,
    "Situation complexe à domicile : quel dispositif territorial aide le généraliste ?",
    ["DAC"],
    ["Un seul numéro", "Loi de 2019"],
    "Santé publique",
    "Il a regroupé réseaux, MAIA et plateformes.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+DAC", "CLUD", "CLIN", "SAMU social")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-139-11", "139-01", "sante-publique", "Soins palliatifs", "unique", 7,
    "Soins palliatifs : que font-ils de la durée de vie ?",
    ["Ni hâter ni retarder"],
    ["La mort est un processus naturel", "Définition de l’OMS"],
    "Santé publique",
    "Soulager, accompagner, soutenir les proches.",
    ("Loi Claeys-Leonetti du 2 février 2016 · Code de la santé publique, articles L1110-5 à L1111-12", "https://www.legifrance.gouv.fr"), saisie=unique("+Ni hâter ni retarder", "Raccourcir toujours", "Prolonger à tout prix", "Fixer une échéance")))
C(Carte("v70-139-12", "139-01", "sante-publique", "Soins palliatifs", "unique", 7,
    "Jusqu’à quand l’accompagnement des proches se poursuit-il ?",
    ["Jusqu’après le décès"],
    ["Suivi de deuil", "Psychologue ou bénévoles"],
    "Santé publique",
    "Repérer un deuil compliqué.",
    ("Loi Claeys-Leonetti du 2 février 2016 · Code de la santé publique, articles L1110-5 à L1111-12", "https://www.legifrance.gouv.fr"), saisie=unique("+Jusqu’après le décès", "Jusqu’à l’admission", "Jusqu’au dernier traitement", "Jusqu’à la sédation")))
C(Carte("v70-139-13", "139-02", "sante-publique", "Soins palliatifs", "unique", 7,
    "Combien de temps dure au maximum le congé de solidarité familiale ?",
    ["6 mois"],
    ["3 mois renouvelables une fois", "Allocation journalière"],
    "Durée",
    "Allocation d’accompagnement d’une fin de vie.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+6 mois", "15 jours", "1 mois", "2 ans")))
C(Carte("v70-139-14", "139-02", "sante-publique", "Soins palliatifs", "unique", 7,
    "Fin de vie à domicile : quel document transmettre au SAMU ?",
    ["Fiche « Urgence Pallia »"],
    ["Niveau de soins souhaité", "Renseignée par le médecin"],
    "Santé publique",
    "Évite une réanimation non voulue.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Fiche « Urgence Pallia »", "Bon de transport", "Certificat de décès", "Ordonnance de sortie seule")))
C(Carte("v70-139-15", "139-03", "signes", "Soins palliatifs", "unique", 7,
    "Insuffisance d’organe : quelle trajectoire de fin de vie est typique ?",
    ["Déclin avec exacerbations"],
    ["BPCO, insuffisance cardiaque", "Pronostic incertain"],
    "Repère",
    "Cancer : chute rapide terminale.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Déclin avec exacerbations", "Déclin rapide unique", "Plateau puis guérison", "Aucun déclin")))
C(Carte("v70-139-16", "139-03", "signes", "Soins palliatifs", "unique", 7,
    "PALLIA 10 : à partir de combien de réponses positives demander un avis ?",
    ["3"],
    ["Après la première question", "Outil de la SFAP"],
    "Nombre",
    "La première porte sur la gravité de la maladie.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+3", "1", "7", "10")))
C(Carte("v70-139-17", "139-04", "signes", "Soins palliatifs", "unique", 7,
    "Quel outil cote neuf symptômes de 0 à 10 en soins palliatifs ?",
    ["Edmonton"],
    ["ESAS", "Autoévaluation quotidienne"],
    "Sémiologie",
    "Douleur, fatigue, nausée, anxiété…",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Edmonton", "Braden", "Glasgow", "Karnofsky")))
C(Carte("v70-139-18", "139-04", "medicaments", "Soins palliatifs", "unique", 7,
    "Râles agoniques : quelle classe de médicaments les diminue ?",
    ["Anticholinergiques"],
    ["Scopolamine", "Encombrement terminal"],
    "Traitement",
    "Diminuer aussi l’hydratation.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Anticholinergiques", "Diurétiques seuls", "Bêtabloquants", "Morphiniques à fortes doses")))
C(Carte("v71-139-01", "139-05", "sante-publique", "Soins à domicile", "unique", 3,
    "Quelle structure apporte des soins hospitaliers au lit du patient, chez lui ?",
    ["HAD"],
    ["Équipe jour et nuit", "Prescription médicale"],
    "Structure",
    "Elle prend en charge pompes à morphine, pansements lourds et fin de vie.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+HAD", "EHPAD", "SSIAD", "SMUR")))
C(Carte("v71-139-02", "139-05", "sante-publique", "Qui prescrit", "unique", 5,
    "Qui signe les ordonnances quand l’équipe mobile de soins palliatifs conseille ?",
    ["Médecin référent"],
    ["Rôle de conseil", "Service d’accueil"],
    "Prescripteur",
    "L’équipe mobile se déplace, évalue, propose, soutient les soignants.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Médecin référent", "Équipe mobile", "Pharmacien", "Directeur de l’hôpital")))
C(Carte("v71-139-03", "139-05", "sante-publique", "Appui du généraliste", "unique", 6,
    "Quel dispositif aide le généraliste à coordonner un parcours complexe ?",
    ["DAC"],
    ["Numéro unique du territoire", "Médical et social"],
    "Dispositif",
    "Il a fusionné réseaux de santé, PTA et MAIA.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+DAC", "CMU", "DRESS", "GHT")))
C(Carte("v71-139-04", "139-01", "sante-publique", "Soins de support", "unique", 4,
    "Que cherche d’abord à améliorer un soin de support en cancérologie ?",
    ["Qualité de vie"],
    ["Douleur, nutrition, fatigue", "À tout stade"],
    "But",
    "Les soins palliatifs poursuivent le même but quand la guérison est impossible.",
    ("Loi Claeys-Leonetti du 2 février 2016 · Code de la santé publique, articles L1110-5 à L1111-12", "https://www.legifrance.gouv.fr"), saisie=unique("+Qualité de vie", "Taux de guérison", "Durée d’hospitalisation", "Coût du traitement")))
C(Carte("v71-139-05", "139-05", "sante-publique", "Soins lourds chez soi", "unique", 4,
    "Quel service assure des soins techniques lourds chez le patient ?",
    ["Hospitalisation à domicile"],
    ["Équipe joignable jour et nuit", "Prescrite par un médecin"],
    "Service",
    "Elle intervient aussi en EHPAD.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Hospitalisation à domicile", "Portage de repas", "Aide ménagère", "Accueil de jour")))
C(Carte("v71-139-06", "139-03", "sante-publique", "Pas seulement à la fin", "unique", 1,
    "À partir de quand peut-on proposer des soins palliatifs ?",
    ["Dès l’annonce du diagnostic"],
    ["Avec les traitements actifs", "Qualité de vie améliorée"],
    "Moment",
    "Ils améliorent la qualité de vie en parallèle des traitements.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Dès l’annonce du diagnostic", "Dans les dernières 48 heures", "Après l’arrêt de la nutrition", "Au premier comas")))
C(Carte("v71-139-07", "139-03", "signes", "Une question pour soi-même", "unique", 2,
    "Quel outil le médecin s’applique-t-il à lui-même pour repérer une fin de vie ?",
    ["Question surprise"],
    ["« Serais-je étonné… »", "Horizon d’un an"],
    "Outil",
    "Une réponse « non » invite à anticiper.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Question surprise", "Question à choix multiple", "Test de l’horloge", "Échelle de Glasgow")))
C(Carte("v71-139-08", "139-03", "signes", "Au lit toute la journée", "unique", 1,
    "Score de performance OMS le plus altéré avant le décès : quel état ?",
    ["Alité en permanence"],
    ["Stade 4", "Dépendance totale"],
    "État",
    "Une chimiothérapie est rarement utile à ce stade.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Alité en permanence", "Actif sans restriction", "Autonome mais fatigable", "Au fauteuil la moitié du jour")))
C(Carte("v71-139-09", "139-03", "mecanismes", "En dents de scie", "unique", 2,
    "Insuffisance cardiaque ou BPCO terminale : quelle trajectoire ?",
    ["Déclin avec exacerbations"],
    ["Récupération partielle", "Mort peu prévisible"],
    "Trajectoire",
    "Chaque épisode laisse un niveau plus bas.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Déclin avec exacerbations", "Déclin bref après stabilité", "Déclin lent en pente douce", "Plateau sans rechute")))
C(Carte("v71-139-10", "139-03", "signes", "Dix items", "unique", 2,
    "Quel outil de dix items aide à demander un avis en fin de vie ?",
    ["PALLIA 10"],
    ["Seuil à trois réponses positives", "Rempli en équipe"],
    "Outil",
    "Au-delà de trois oui, on demande un avis.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+PALLIA 10", "ALGOPLUS 5", "DOLOPLUS 2", "EPICES 11")))
C(Carte("v71-139-11", "139-02", "prises-en-charge", "Mourir dans son lit", "unique", 1,
    "Pompe à morphine et pansements lourds chez un mourant : quel dispositif chez lui ?",
    ["Hospitalisation à domicile"],
    ["Équipe joignable jour et nuit", "Médecin traitant associé"],
    "Dispositif",
    "Le médecin traitant reste au centre de la prise en charge.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Hospitalisation à domicile", "Hôpital de jour", "Soins de suite", "Portage de repas")))
C(Carte("v71-139-12", "139-02", "sante-publique", "Le niveau le plus élevé", "unique", 1,
    "Symptômes réfractaires en fin de vie : dans quel service hospitalier spécialisé orienter ?",
    ["Unité de soins palliatifs"],
    ["USP", "Lits identifiés et équipe mobile en amont"],
    "Service",
    "Ces services assurent aussi formation et recherche.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Unité de soins palliatifs", "Unité de soins continus", "Unité neurovasculaire", "Unité mobile de gériatrie")))
C(Carte("v71-139-13", "139-02", "sante-publique", "Rester près de sa mère", "unique", 1,
    "Salarié souhaitant accompagner un parent mourant : quel droit exercer ?",
    ["Congé de solidarité familiale"],
    ["Allocation journalière possible", "Non refusable par l’employeur"],
    "Droit",
    "Une allocation journalière peut être versée pendant 21 jours au plus.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Congé de solidarité familiale", "Congé parental d’éducation", "Congé sabbatique", "Congé sans solde")))
C(Carte("v71-139-14", "139-02", "seuils", "Trois mois, une fois renouvelés", "unique", 2,
    "Accompagner un proche mourant : combien de temps l’absence peut-elle durer, renouvellement compris ?",
    ["6 mois"],
    ["Fractionnement possible", "Temps partiel possible"],
    "Durée",
    "Il peut être fractionné ou pris à temps partiel.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+6 mois", "10 jours", "2 ans", "5 semaines")))
C(Carte("v71-139-15", "139-02", "sante-publique", "Prévenir les urgentistes", "unique", 3,
    "Éviter une réanimation non voulue à la maison : quel document envoyer au centre 15 ?",
    ["Fiche « Urgence Pallia »"],
    ["Souhaits et traitements en cours", "Accord du patient"],
    "Document",
    "Elle précise les souhaits du patient et les traitements prévus.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Fiche « Urgence Pallia »", "Fiche d’aptitude", "Carnet de vaccination", "Certificat de décès anticipé")))
C(Carte("v71-139-16", "139-01", "sante-publique", "Jusqu’où aller ?", "unique", 1,
    "Principes des soins palliatifs : que refusent-ils ?",
    ["L’obstination déraisonnable"],
    ["Actes inutiles", "Loi de 2005"],
    "Refus",
    "Ils ne hâtent pas la mort.",
    ("Loi Claeys-Leonetti du 2 février 2016 · Code de la santé publique, articles L1110-5 à L1111-12", "https://www.legifrance.gouv.fr"), saisie=unique("+L’obstination déraisonnable", "Les antalgiques puissants", "La présence des proches", "La nutrition plaisir")))
C(Carte("v71-139-17", "139-01", "sante-publique", "Pas seulement à la fin", "unique", 2,
    "Soins palliatifs : à quel moment par rapport à la chimiothérapie ?",
    ["En parallèle des traitements spécifiques"],
    ["Précoces", "Qualité de vie"],
    "Moment",
    "Une introduction précoce améliore la qualité de vie.",
    ("Loi Claeys-Leonetti du 2 février 2016 · Code de la santé publique, articles L1110-5 à L1111-12", "https://www.legifrance.gouv.fr"), saisie=unique("+En parallèle des traitements spécifiques", "Après le dernier échec", "Au moment du décès", "Avant toute biopsie")))
C(Carte("v71-139-18", "139-05", "sante-publique", "Quatre lettres à déplier", "unique", 2,
    "Structure de soins palliatifs LISP : à quoi correspond-elle ?",
    ["Des lits identifiés en service"],
    ["Oncologie", "Référent formé"],
    "Réponse",
    "L’USP accueille les situations les plus complexes.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Des lits identifiés en service", "Une équipe qui se déplace", "Un établissement autonome", "Une consultation externe")))
C(Carte("v71-139-19", "139-04", "medicaments", "Contractions du diaphragme", "unique", 7,
    "Hoquet de plusieurs jours chez un cancéreux gastrique : quel agoniste GABA-B ?",
    ["Le baclofène"],
    ["Spasticité", "Adapter au rein"],
    "Molécule",
    "Chlorpromazine et métoclopramide sont d’autres options.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Le baclofène", "Le gabapentin", "Le midazolam", "Le valproate")))
C(Carte("v71-139-20", "139-04", "scores", "Neuf curseurs", "unique", 6,
    "Symptômes d’un patient palliatif à suivre chaque jour : quelle échelle ?",
    ["L’échelle d’Edmonton"],
    ["ESAS", "Auto-évaluation"],
    "Échelle",
    "Elle évalue douleur, fatigue, nausée, dépression, anxiété et d’autres encore.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+L’échelle d’Edmonton", "L’échelle de Glasgow", "L’échelle de Norton", "L’échelle de Hamilton")))
C(Carte("v71-139-21", "139-04", "medicaments", "Le bruit de la fin", "unique", 6,
    "Encombrement bruyant des dernières heures : que contient la seringue sous-cutanée ?",
    ["Un anticholinergique"],
    ["Scopolamine", "Informer la famille"],
    "Classe",
    "Réduire les perfusions limite aussi les sécrétions.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Un anticholinergique", "Un antibiotique", "Un fluidifiant bronchique", "Un corticoïde inhalé")))
C(Carte("v71-139-22", "139-01", "sante-publique", "Le temps qui reste", "unique", 7,
    "Soins palliatifs : quelle position par rapport au moment de la mort ?",
    ["Ni hâter ni retarder"],
    ["Confort d’abord", "Mort vue comme naturelle"],
    "Position",
    "C’est la définition de l’OMS et de la SFAP.",
    ("Loi Claeys-Leonetti du 2 février 2016 · Code de la santé publique, articles L1110-5 à L1111-12", "https://www.legifrance.gouv.fr"), saisie=unique("+Ni hâter ni retarder", "La hâter si demandé", "La retarder à tout prix", "La fixer en équipe")))
C(Carte("v71-139-23", "139-01", "sante-publique", "Des bénévoles à l’écoute", "unique", 7,
    "Soutien des familles en soins palliatifs : quand se termine-t-il ?",
    ["Après le décès"],
    ["Bénévoles et psychologue", "Courrier aux proches"],
    "Moment",
    "Un courrier ou un appel est souvent proposé aux proches.",
    ("Loi Claeys-Leonetti du 2 février 2016 · Code de la santé publique, articles L1110-5 à L1111-12", "https://www.legifrance.gouv.fr"), saisie=unique("+Après le décès", "À l’entrée dans l’unité", "À l’arrêt des traitements", "Au dernier jour de vie")))
C(Carte("v71-139-24", "139-03", "scores", "Quand appeler l’équipe mobile", "unique", 7,
    "PALLIA 10 : quel seuil de réponses positives fait appeler une équipe de soins palliatifs ?",
    ["3"],
    ["Questionnaire de repérage", "Maladie évolutive incurable"],
    "Seuil",
    "Un avis précoce améliore la qualité de vie.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+3", "1", "7", "9")))
C(Carte("v71-139-25", "139-06", "medicaments", "Prévoir la nuit", "unique", 4,
    "Phase palliative à domicile : comment préparer une crise de dyspnée ?",
    ["Prescriptions anticipées personnalisées"],
    ["Nommées et datées", "Infirmière prévenue"],
    "Moyen",
    "Les intervenants reçoivent les transmissions écrites.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Prescriptions anticipées personnalisées", "Hospitalisation systématique", "Certificat rédigé d’avance", "Transfusion programmée")))
C(Carte("v71-139-26", "139-07", "prises-en-charge", "Du carton à humecter", "unique", 4,
    "Mourant qui ne boit plus : que faire plutôt qu’une perfusion pour sa soif ?",
    ["Soins de bouche"],
    ["Toutes les deux heures", "Famille associée"],
    "Soin",
    "L’hydratation artificielle peut aggraver l’encombrement.",
    ("Loi Claeys-Leonetti du 2 février 2016 · Code de la santé publique, articles L1110-5 à L1111-12", "https://www.legifrance.gouv.fr"), saisie=unique("+Soins de bouche", "Sonde gastrique", "Eau de force à la cuillère", "Soins d’escarre")))
C(Carte("v71-139-27", "139-10", "prises-en-charge", "Alléger la feuille", "unique", 5,
    "Phase agonique : que supprimer pour le confort ?",
    ["Examens biologiques et traitements inutiles"],
    ["Prescriptions relues", "Voie sous-cutanée"],
    "Suppressions",
    "On garde les antalgiques et les soins de bouche.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Examens biologiques et traitements inutiles", "Morphine et midazolam", "Soins de bouche et présence", "Musique et lumière douce")))
C(Carte("v71-139-28", "139-11", "prises-en-charge", "Un boîtier sous la peau", "unique", 5,
    "Défibrillateur implantable chez un mourant : que programmer avec le cardiologue ?",
    ["L’arrêt des chocs"],
    ["Aimant en secours", "Accord du patient"],
    "Réglage",
    "La fonction de stimulation reste active sans inconfort.",
    ("Collège national des enseignants pour la formation universitaire en soins palliatifs (CNEFUSP) · Référentiel, items 139-141", "https://www.sfap.org"), saisie=unique("+L’arrêt des chocs", "L’arrêt de la stimulation", "L’extraction de la sonde", "Le changement de pile")))
C(Carte("v71-139-29", "139-08", "sante-publique", "Quitter son poste un moment", "unique", 5,
    "Proche salarié d’un mourant : quelle durée maximale de congé avant renouvellement ?",
    ["3 mois"],
    ["Congé de solidarité familiale", "Renouvelable une fois"],
    "Durée",
    "Une allocation journalière en compense une partie.",
    ("Collège national des enseignants pour la formation universitaire en soins palliatifs (CNEFUSP) · Référentiel, items 139-141", "https://www.sfap.org"), saisie=unique("+3 mois", "3 jours", "3 semaines", "2 ans")))
C(Carte("v71-139-30", "139-04", "scores", "Quand il ne peut dire", "unique", 6,
    "Algoplus, Doloplus, ECPA : de quel type d’échelles s’agit-il ?",
    ["Hétéroévaluation"],
    ["Visage, corps, plaintes", "Patient non communicant"],
    "Type",
    "Le soignant cote ce qu’il observe.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Hétéroévaluation", "Autoévaluation", "Dépistage cognitif", "Qualité de vie")))
C(Carte("v71-139-31", "139-09", "medicaments", "Tarir les sécrétions", "unique", 4,
    "Phase palliative : quel traitement réduit les vomissements d’une occlusion inopérable ?",
    ["L’octréotide"],
    ["Analogue de la somatostatine", "Corticoïdes associés"],
    "Traitement",
    "Il évite parfois la sonde gastrique.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+L’octréotide", "Le lactulose", "Le midazolam", "Le fentanyl")))
C(Carte("v71-139-32", "139-05", "prises-en-charge", "Ils viennent au lit du malade", "unique", 6,
    "Service de médecine dépassé par une fin de vie complexe : quel sigle appeler ?",
    ["EMSP"],
    ["Conseille sans se substituer", "Soutien des soignants"],
    "Sigle",
    "Elle intervient aussi à domicile et en EHPAD.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+EMSP", "SMUR", "HAD", "CLIN")))
C(Carte("v71-139-33", "139-04", "signes", "Il peut encore répondre", "unique", 6,
    "Soins palliatifs, patient lucide : comment mesurer sa douleur ?",
    ["Échelle visuelle analogique"],
    ["Autoévaluation", "Réglette ou chiffre"],
    "Outil",
    "L’hétéroévaluation sert quand la communication est impossible.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Échelle visuelle analogique", "Échelle Algoplus", "Échelle Doloplus", "Échelle EVENDOL")))
C(Carte("v71-139-34", "139-10", "medicaments", "Un bruit qui effraie la famille", "unique", 2,
    "Encombrement sonore en fin de vie : quel médicament réduit les sécrétions ?",
    ["Scopolamine"],
    ["Anticholinergique", "Moins d’hydratation aussi"],
    "Médicament",
    "On explique à la famille que le patient n’en souffre pas.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Scopolamine", "Furosémide", "Salbutamol", "Naloxone")))
C(Carte("v71-139-35", "139-10", "signes", "Le souffle s’espace", "unique", 2,
    "Dernières heures de vie : quelle modification respiratoire observe-t-on ?",
    ["Pauses respiratoires"],
    ["Rythme de Cheyne-Stokes", "Marbrures, oligurie"],
    "Modification",
    "Des soins de confort et une présence sont proposés.",
    ("SFAP · Outil PALLIA 10 et recommandations de la Société française d’accompagnement et de soins palliatifs", "https://www.sfap.org"), saisie=unique("+Pauses respiratoires", "Toux productive", "Hoquet", "Respiration sifflante")))
