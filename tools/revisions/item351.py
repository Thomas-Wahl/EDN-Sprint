"""Item 351 · Agitation et délire aigu."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

CNUP = ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr")
DSM = ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787")
SFMU = ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org")
CSP = ("Code de la santé publique · Articles L3211-1 et suivants, soins psychiatriques sans consentement", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006140643")
HAS = ("HAS · Isolement et contention en psychiatrie générale, 2017", "https://www.has-sante.fr")

LOT = Lot(items=[351], theme={351: "psy"}, icone={351: "urgent"}, etiquette={351: "Agitation"})
C = LOT.cartes.append

C(Carte("agit-def", "351-01", "signes", "Définition de l’agitation", "truefalse", 1,
    "Agitation : vrai ou faux ?",
    ["Hyperactivité motrice et verbale désordonnée ; symptôme, pas un diagnostic"],
    ["Toutes causes", "Hétéro-agressivité"],
    "Symptôme",
    "L’agitation est une perturbation du comportement moteur, psychique et relationnel, faite d’une hyperactivité motrice et verbale désordonnée, sans but, souvent avec tension et irritabilité, pouvant aller jusqu’à l’agressivité. C’est un symptôme et non un diagnostic : causes psychiatriques, organiques, toxiques ou situationnelles.",
    SFMU, saisie=vrai_faux("V C’est un symptôme | C’est un diagnostic", "F Elle est toujours d’origine psychiatrique | Elle n’est pas toujours d’origine psychiatrique", "V Elle peut s’accompagner d’agressivité | Elle exclut l’agressivité", "V Une cause organique doit toujours être recherchée | Une cause organique est recherchée seulement en cas d’échec")))
C(Carte("agit-delire-def", "351-02", "signes", "Idée délirante et hallucination", "match", 1,
    "Associe chaque terme à sa définition.",
    ["Idée délirante : conviction inébranlable ; hallucination : perception sans objet"],
    ["Illusion", "Adhésion"],
    "Définitions",
    "Idée délirante : croyance erronée, inébranlable, non partagée par le groupe socioculturel, inaccessible à l’argumentation. Hallucination : perception sans objet à percevoir, vécue comme réelle. Illusion : perception déformée d’un objet réel. Interprétation : raisonnement faux à partir d’un fait réel.",
    DSM, saisie=appariement(("Idée délirante", "Conviction inébranlable non partagée"), ("Hallucination", "Perception sans objet"), ("Illusion", "Perception déformée d’un objet réel"), ("Interprétation délirante", "Déduction fausse à partir d’un fait réel"))))
C(Carte("agit-bda", "351-03", "maladies", "Délire aigu", "multi", 2,
    "Caractéristiques d’un épisode délirant aigu (trouble psychotique bref) ?",
    ["Début brutal, polymorphe, fluctuant, durée de 1 jour à moins de 1 mois, retour à l’état antérieur"],
    ["Bouffée délirante aiguë", "Adulte jeune"],
    "Mode d’installation",
    "Le délire aigu (bouffée délirante aiguë, trouble psychotique bref du DSM-5) débute brutalement, souvent chez l’adulte jeune, avec un délire polymorphe dans ses thèmes et ses mécanismes, fluctuant, vécu avec une adhésion totale, des troubles thymiques et une angoisse importante, sans confusion. Durée de 1 jour à moins de 1 mois, avec retour à l’état antérieur ; au-delà, trouble schizophréniforme. Évolution possible vers un épisode unique, une récidive, un trouble bipolaire ou une schizophrénie.",
    DSM, saisie=multiple("+Début brutal", "+Délire polymorphe", "+Durée inférieure à un mois", "+Fluctuations", "Délire systématisé ancien", "Confusion mentale")))
C(Carte("agit-duree", "351-03", "seuils", "Trouble psychotique bref", "range", 2,
    "Durée du trouble psychotique bref selon le DSM-5 ?",
    ["De 1 jour à moins de 1 mois"],
    ["Schizophréniforme ensuite", "Retour complet"],
    "Durée",
    "Trouble psychotique bref : au moins 1 jour et moins de 1 mois, avec retour complet au niveau de fonctionnement antérieur. De 1 à 6 mois : trouble schizophréniforme ; au-delà de 6 mois : schizophrénie si les critères sont remplis.",
    DSM, saisie=intervalle("Durée (jours)", 1, 30, 0, 180, 1, "jours")))
C(Carte("agit-causes-age", "351-04", "etiologies", "Causes selon l’âge", "match", 2,
    "Associe chaque terrain à la cause d’agitation la plus probable.",
    ["Sujet âgé : confusion (rétention, fécalome) ; adulte jeune : toxiques"],
    ["Organique d’abord", "Iatrogénie"],
    "Âge",
    "Chez le sujet âgé, l’agitation traduit souvent une confusion (rétention urinaire, fécalome, infection, iatrogénie anticholinergique, douleur, déshydratation) ou un trouble du comportement d’une démence. Chez l’adulte jeune : intoxication ou sevrage (alcool, cannabis, cocaïne, amphétamines, nouveaux produits de synthèse), manie, délire aigu. Chez l’enfant et l’adolescent : intoxication, troubles anxieux, TDAH, troubles du neurodéveloppement, maltraitance.",
    CNUP, saisie=appariement(("Femme de 86 ans, globe vésical", "Rétention urinaire"), ("Homme de 22 ans en soirée, mydriase", "Intoxication aux psychostimulants"), ("Homme de 50 ans, 3e jour d’hospitalisation, tremblements", "Sevrage alcoolique"), ("Patient âgé sous anticholinergiques", "Confusion iatrogène"))))
C(Carte("agit-organique", "351-04", "etiologies", "Causes organiques d’agitation", "multi", 1,
    "Causes organiques d’agitation à éliminer en urgence ?",
    ["Hypoglycémie, hypoxie, hypercapnie, sepsis, AVC, hématome, épilepsie, sevrage, intoxication"],
    ["Glycémie capillaire", "Constantes"],
    "Organique",
    "Causes organiques à éliminer : hypoglycémie (glycémie capillaire immédiate), hypoxie et hypercapnie, sepsis et méningo-encéphalite, AVC, hématome sous-dural ou traumatisme crânien, état post-critique, troubles ioniques (hyponatrémie, hypercalcémie), thyrotoxicose, rétention urinaire, douleur, sevrage alcoolique ou en benzodiazépines, intoxications (alcool, anticholinergiques, psychostimulants, syndrome sérotoninergique).",
    SFMU, saisie=multiple("+Hypoglycémie", "+Hypoxie", "+Hématome sous-dural", "+Méningo-encéphalite", "Hypokaliémie modérée isolée", "Anémie ferriprive")))
C(Carte("agit-delire-causes", "351-05", "etiologies", "Causes de délire aigu", "sort", 2,
    "Cause de délire aigu psychiatrique ou non psychiatrique ?",
    ["Psychiatrique : BDA, manie, schizophrénie ; non psychiatrique : cannabis, corticoïdes, encéphalite"],
    ["Toxiques", "Post-partum"],
    "Cause",
    "Causes psychiatriques : trouble psychotique bref, épisode maniaque ou dépressif avec caractéristiques psychotiques, schizophrénie débutante, psychose du post-partum. Causes toxiques : cannabis, cocaïne, amphétamines, hallucinogènes, sevrage alcoolique (delirium tremens). Causes médicales : corticoïdes, lévodopa, encéphalite (auto-immune anti-NMDA, herpétique), épilepsie temporale, tumeur cérébrale, dysthyroïdie, lupus, VIH, syphilis.",
    CNUP, saisie=tri("Psychiatrique", "Non psychiatrique", a=["Trouble psychotique bref", "Manie délirante", "Schizophrénie débutante"], b=["Encéphalite anti-NMDA", "Corticothérapie à forte dose", "Intoxication au cannabis"])))
C(Carte("agit-diag", "351-06", "signes", "Diagnostiquer une agitation", "multi", 2,
    "Éléments de l’évaluation initiale d’un patient agité ?",
    ["Dangerosité, constantes, glycémie, conscience et orientation, signes neurologiques, contexte"],
    ["Sécurité d’abord", "Entourage"],
    "Premier temps",
    "Évaluation initiale, en sécurité : niveau de dangerosité (menaces, armes, passage à l’acte), constantes (pression artérielle, fréquence cardiaque, température, saturation), glycémie capillaire, vigilance, orientation et attention (confusion), examen neurologique, signes de traumatisme, toxidrome, recueil auprès de l’entourage et des secours (antécédents, traitements, prises de toxiques, mode d’installation).",
    SFMU, saisie=multiple("+Glycémie capillaire", "+Évaluation de la dangerosité", "+Recherche d’une confusion", "+Informations de l’entourage", "Bilan neuropsychologique complet", "Imagerie avant l’examen clinique")))
C(Carte("agit-themes", "351-07", "signes", "Analyse d’un délire", "match", 2,
    "Associe chaque élément d’analyse d’un délire à un exemple.",
    ["Thème, mécanisme, systématisation, adhésion"],
    ["Persécution", "Interprétatif"],
    "Analyse",
    "Analyse sémiologique d’un délire : thèmes (persécution, grandeur, mystique, jalousie, érotomanie, hypocondriaque, influence, filiation), mécanismes (hallucinatoire, interprétatif, intuitif, imaginatif), systématisation (organisé et cohérent ou flou), adhésion (totale ou partielle), retentissement émotionnel et comportemental, dangerosité (persécuté-persécuteur).",
    CNUP, saisie=appariement(("Thème", "Persécution"), ("Mécanisme", "Interprétatif"), ("Systématisation", "Délire cohérent et organisé"), ("Adhésion", "Conviction totale"))))
C(Carte("agit-dangerosite", "351-07", "complications", "Dangerosité d’un délire", "multi", 2,
    "Éléments de dangerosité d’un syndrome délirant ?",
    ["Persécuteur désigné, adhésion totale, injonctions hallucinatoires, toxiques, angoisse"],
    ["Hétéro-agressivité", "Suicide"],
    "Risque",
    "Facteurs de dangerosité : persécuteur nommément désigné, thèmes de jalousie ou d’érotomanie, adhésion totale, hallucinations impératives (injonctions), angoisse ou exaltation majeures, consommation de toxiques ou d’alcool, antécédents de violence, accès à une arme. Le risque suicidaire doit toujours être évalué.",
    CNUP, saisie=multiple("+Persécuteur désigné", "+Hallucinations impératives", "+Consommation d’alcool", "+Accès à une arme", "Adhésion partielle", "Critique du délire")))
C(Carte("agit-hallu", "351-08", "signes", "Types d’hallucinations", "sort", 2,
    "Hallucination psychosensorielle ou intrapsychique ?",
    ["Psychosensorielle : perçue par les sens ; intrapsychique : sans sensorialité"],
    ["Automatisme mental", "Voix extérieures"],
    "Sensorialité",
    "Hallucinations psychosensorielles : perçues par un organe des sens, localisées dans l’espace (auditives, visuelles, olfactives, gustatives, tactiles, cénesthésiques). Hallucinations intrapsychiques : sans sensorialité, dans la tête (voix intérieures, transmission ou vol de la pensée, pensées imposées), constitutives du syndrome d’automatisme mental. Les hallucinations visuelles orientent vers une cause organique ou toxique.",
    CNUP, saisie=tri("Psychosensorielle", "Intrapsychique", a=["Voix venant de la rue", "Odeur de brûlé inexistante", "Insectes vus sur les murs"], b=["Vol de la pensée", "Pensées imposées", "Écho de la pensée"])))
C(Carte("agit-hallu-visuelles", "351-08", "signes", "Hallucinations visuelles", "single", 2,
    "Hallucinations visuelles zoopsiques chez un patient tremblant et sueurs : diagnostic ?",
    ["Delirium tremens"],
    ["Sevrage alcoolique", "Urgence vitale"],
    "Zoopsies",
    "Des hallucinations visuelles, notamment zoopsiques (animaux), avec confusion, agitation, tremblements, sueurs, fièvre et tachycardie, évoquent un delirium tremens (sevrage alcoolique compliqué), urgence vitale traitée par benzodiazépines, hydratation, vitamine B1. Les hallucinations visuelles orientent plus généralement vers une cause organique.",
    CNUP, saisie=unique("+Delirium tremens", "Schizophrénie", "Épisode maniaque avec agitation", "Trouble psychotique bref")))
C(Carte("agit-orientation", "351-09", "signes", "Psychiatrique ou non psychiatrique", "sort", 2,
    "Élément orientant vers une cause psychiatrique ou non psychiatrique ?",
    ["Organique : âge > 40 ans, confusion, hallucinations visuelles, signes neurologiques, fièvre"],
    ["Premier épisode", "Conscience claire"],
    "Orientation",
    "Orientent vers une cause non psychiatrique : premier épisode après 40 ans, absence d’antécédent psychiatrique, début brutal, troubles de la vigilance, désorientation et fluctuations (confusion), hallucinations visuelles, signes neurologiques focaux, fièvre, anomalie des constantes, prise de toxiques ou de médicaments. Orientent vers une cause psychiatrique : antécédents psychiatriques, adulte jeune, conscience claire, orientation conservée, hallucinations auditives, facteurs de stress.",
    CNUP, saisie=tri("Psychiatrique", "Non psychiatrique", a=["Hallucinations auditives", "Orientation conservée", "Antécédent d’épisode similaire"], b=["Désorientation temporo-spatiale", "Hallucinations visuelles", "Premier épisode à 65 ans"])))
C(Carte("agit-examens", "351-10", "biologie", "Examens complémentaires", "multi", 2,
    "Examens devant un premier épisode d’agitation délirante ?",
    ["Glycémie, ionogramme, calcémie, NFS, CRP, toxiques, alcoolémie, ECG, βhCG"],
    ["Imagerie si signes neurologiques", "Avant antipsychotique"],
    "Bilan",
    "Bilan orienté : glycémie capillaire immédiate, ionogramme, calcémie, créatinine, NFS, CRP, bilan hépatique, TSH, alcoolémie et recherche de toxiques urinaires, βhCG chez la femme, ECG (QT avant antipsychotique). Imagerie cérébrale si premier épisode atypique, signes neurologiques, traumatisme crânien, sujet âgé ; ponction lombaire si fièvre ou suspicion d’encéphalite ; EEG si suspicion d’état de mal non convulsif.",
    CNUP, saisie=multiple("+Glycémie", "+Recherche de toxiques", "+ECG", "+βhCG chez la femme", "Coronarographie", "Biopsie cérébrale")))
C(Carte("agit-imagerie", "351-10", "imagerie", "Indications de l’imagerie cérébrale", "truefalse", 3,
    "Imagerie cérébrale devant une agitation : vrai ou faux ?",
    ["Indiquée si signes neurologiques, trauma, confusion, premier épisode atypique ou âgé"],
    ["Scanner ou IRM", "Pas systématique"],
    "Indication",
    "L’imagerie cérébrale n’est pas systématique devant une agitation d’allure psychiatrique typique chez un patient connu. Elle est indiquée si signes neurologiques, traumatisme crânien, confusion, céphalées inhabituelles, premier épisode psychotique (IRM recommandée), sujet âgé, fièvre, immunodépression. Elle ne doit pas retarder la sédation d’un patient dangereux ni le traitement d’une cause urgente.",
    CNUP, saisie=vrai_faux("V Elle est indiquée en cas de traumatisme crânien | Elle est inutile en cas de traumatisme crânien", "F Elle est systématique chez tout patient connu | Elle n’est pas systématique chez un patient connu", "V Elle est recommandée lors d’un premier épisode psychotique | Elle est inutile lors d’un premier épisode psychotique", "V La glycémie capillaire passe avant l’imagerie | L’imagerie passe avant la glycémie capillaire")))
C(Carte("agit-ttt", "351-11", "prises-en-charge", "Prise en charge de l’agitation", "order", 2,
    "Ordonne la prise en charge d’un patient agité.",
    ["Sécurité, désescalade verbale, examen, sédation si échec, contention en dernier recours"],
    ["Alliance", "Surveillance"],
    "Gradation",
    "Prise en charge graduée : sécuriser l’environnement (équipe en nombre, retirer les objets dangereux, lieu calme), approche relationnelle et désescalade verbale, proposition d’un traitement per os, examen et recherche d’une cause organique, sédation médicamenteuse si échec (benzodiazépine, ou antipsychotique sédatif comme la loxapine en cas de trouble psychotique), contention physique en dernier recours, sur prescription médicale, avec surveillance rapprochée, et traitement de la cause.",
    SFMU, saisie=ordre("Sécuriser l’environnement", "Désescalade verbale", "Proposer un traitement per os", "Sédation injectable si échec", "Contention en dernier recours")))
C(Carte("agit-sedation", "351-11", "medicaments", "Choix de la sédation", "match", 3,
    "Associe chaque situation au traitement sédatif privilégié.",
    ["Sevrage alcoolique : benzodiazépine ; délire aigu : antipsychotique ; insuffisance respiratoire : pas de BZD"],
    ["Cause", "ECG"],
    "Sédation",
    "Sevrage alcoolique ou en benzodiazépines, intoxication par psychostimulants : benzodiazépine. Agitation délirante psychotique ou maniaque : antipsychotique sédatif (loxapine, cyamémazine, halopéridol), éventuellement associé à une benzodiazépine. Sujet âgé confus : traitement de la cause, faibles doses, éviter les benzodiazépines et les anticholinergiques. Les benzodiazépines sont à éviter en cas d’insuffisance respiratoire ou d’intoxication alcoolique aiguë massive.",
    SFMU, saisie=appariement(("Delirium tremens", "Benzodiazépine"), ("Agitation délirante d’un patient schizophrène", "Antipsychotique sédatif"), ("Intoxication à la cocaïne", "Benzodiazépine en premier"), ("Sujet âgé confus", "Traitement de la cause et faibles doses"))))
C(Carte("agit-contention", "351-11", "seuils", "Isolement et contention", "match", 3,
    "Associe chaque mesure à sa durée maximale initiale (loi de 2022).",
    ["Isolement 12 h, contention 6 h, renouvelables"],
    ["Décision psychiatrique", "Juge des libertés"],
    "Durée",
    "En psychiatrie, l’isolement et la contention sont des mesures de dernier recours, sur décision d’un psychiatre, pour prévenir un dommage immédiat ou imminent. Isolement : 12 heures maximum, renouvelable dans la limite de 48 heures ; contention : 6 heures maximum, renouvelable dans la limite de 24 heures. Au-delà, le juge des libertés et de la détention est saisi. Surveillance médicale et traçabilité dans un registre.",
    CSP, saisie=appariement(("Isolement, décision initiale", "12 heures"), ("Contention, décision initiale", "6 heures"), ("Isolement, durée totale avant saisine du juge", "48 heures"), ("Contention, durée totale avant saisine du juge", "24 heures"))))
C(Carte("agit-sdt", "351-12", "prises-en-charge", "Soins sans consentement", "match", 2,
    "Associe chaque situation au mode d’hospitalisation adapté.",
    ["Tiers présent : SDT ; aucun tiers et péril imminent : péril imminent ; ordre public : SDRE"],
    ["Certificats", "Préfet"],
    "Mode",
    "Soins libres à privilégier. Soins à la demande d’un tiers (SDT) : troubles mentaux rendant impossible le consentement et imposant des soins immédiats avec surveillance constante ; demande d’un tiers et 2 certificats médicaux (le premier par un médecin extérieur à l’établissement), ou 1 seul certificat en cas d’urgence avec risque grave d’atteinte à l’intégrité du malade. Péril imminent sans tiers : 1 certificat d’un médecin extérieur. Soins sur décision du représentant de l’État (SDRE) : troubles compromettant la sûreté des personnes ou portant atteinte de façon grave à l’ordre public, arrêté préfectoral (ou mesure provisoire du maire en cas de danger imminent). Contrôle du juge avant 12 jours.",
    CSP, saisie=appariement(("Patient mélancolique, sœur présente", "Soins à la demande d’un tiers"), ("Patient isolé, sans tiers, risque vital", "Soins en péril imminent"), ("Patient délirant menaçant ses voisins avec une arme", "Soins sur décision du représentant de l’État"), ("Patient consentant et coopérant", "Soins libres"))))
C(Carte("agit-mineur", "351-12", "prises-en-charge", "Hospitalisation d’un mineur", "truefalse", 3,
    "Hospitalisation psychiatrique d’un mineur : vrai ou faux ?",
    ["Décidée par les titulaires de l’autorité parentale ; pas de SDT ; SDRE possible"],
    ["Juge des enfants", "Ordonnance de placement provisoire"],
    "Autorité parentale",
    "L’hospitalisation d’un mineur en psychiatrie est décidée par les titulaires de l’autorité parentale (ou le tuteur), même si l’adolescent refuse : elle relève des soins libres au sens juridique. Les soins à la demande d’un tiers ne s’appliquent pas aux mineurs. En cas de refus des parents mettant l’enfant en danger : juge des enfants ou ordonnance de placement provisoire du procureur. Les soins sur décision du représentant de l’État restent possibles.",
    CSP, saisie=vrai_faux("V Les parents décident de l’hospitalisation | Le mineur décide de son hospitalisation", "F Les soins à la demande d’un tiers s’appliquent au mineur | Les soins à la demande d’un tiers ne s’appliquent pas au mineur", "V Le juge des enfants peut intervenir en cas de refus parental | Le juge des enfants ne peut pas intervenir", "V Une mesure préfectorale reste possible | Une mesure préfectorale est impossible chez le mineur")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "agit-def": "edn-351-01-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("agit-v-glyc", "351-06", "biologie", "Évaluation d’un patient agité", "single", 4,
    "Patient agité aux urgences : premier examen au lit à faire ?",
    ["Glycémie capillaire"],
    ["Bedside", "Métabolique", "Rapide"],
    "Cause curable",
    "Devant toute agitation, rechercher d’abord une cause organique curable : glycémie capillaire, constantes (température, SpO2), examen neurologique, recherche de toxiques, de rétention urinaire, de douleur. Une hypoglycémie se corrige immédiatement et peut mimer un trouble psychiatrique.",
    SFMU, saisie=unique("+Glycémie capillaire", "Scanner cérébral injecté", "Électroencéphalogramme standard", "Dosage de la TSH")))
C(Carte("agit-v-age", "351-05", "etiologies", "Délire aigu selon l’âge", "single", 6,
    "Délire aigu chez un sujet âgé sans antécédent psychiatrique : penser d’abord ?",
    ["Confusion de cause organique"],
    ["Âge", "Premier épisode", "Somatique"],
    "Sujet âgé",
    "Un délire aigu inaugural après 50-60 ans évoque d’abord une cause organique (confusion : infection, médicaments, rétention, fécalome, déshydratation, hyponatrémie, AVC). Chez l’adolescent et l’adulte jeune : toxiques (cannabis), bouffée délirante aiguë, entrée dans la schizophrénie ou trouble bipolaire.",
    CNUP, saisie=unique("+Confusion de cause organique", "Bouffée délirante aiguë inaugurale", "Entrée dans une schizophrénie", "Épisode maniaque délirant isolé")))
C(Carte("agit-w-diag", "351-06", "signes", "Diagnostic d’une agitation", "single", 6,
    "Agitation chez un BPCO somnolent par moments : examen biologique clé ?",
    ["Gaz du sang artériel"],
    ["Hypercapnie", "Encéphalopathie", "Ventilation"],
    "Cause respiratoire",
    "Évaluation d’une agitation : sécurité, constantes, glycémie capillaire, examen neurologique, recherche de toxiques et de sevrage. Chez un insuffisant respiratoire, l’agitation alternant avec la somnolence évoque une hypercapnie : gaz du sang artériel.",
    SFMU, saisie=unique("+Gaz du sang artériel", "Troponine", "Lipasémie", "Alcoolémie")))
C(Carte("agit-w-etio-del", "351-05", "etiologies", "Délire aigu selon l’âge", "single", 6,
    "Délire aigu chez un adolescent : cause toxique fréquente ?",
    ["Cannabis"],
    ["Toxique", "Jeune", "Dépistage urinaire"],
    "Cause toxique",
    "Syndromes délirants aigus : adolescent et adulte jeune (trouble psychotique bref, schizophrénie débutante, trouble bipolaire, toxiques : cannabis, cocaïne, amphétamines, cathinones) ; sujet âgé (confusion, causes organiques, démence, iatrogénie).",
    CNUP, saisie=unique("+Cannabis", "Paracétamol", "Caféine", "Tabac à rouler")))
C(Carte("agit-w-def", "351-01", "signes", "Définition de l’agitation", "single", 6,
    "Agitation : définition ?",
    ["Excès d’activité motrice et psychique"],
    ["Comportement", "Désorganisation", "Tension"],
    "Définition",
    "Agitation : état d’excitation psychomotrice associant hyperactivité motrice désordonnée, tension psychique, parfois agressivité, symptôme non spécifique (causes organiques, toxiques, psychiatriques).",
    SFMU, saisie=unique("+Excès d’activité motrice et psychique", "Ralentissement psychomoteur", "Trouble isolé du langage", "Somnolence diurne")))
C(Carte("agit-w-hal", "351-02", "signes", "Idées délirantes et hallucinations", "single", 6,
    "Hallucination : définition ?",
    ["Perception sans objet"],
    ["Sens", "Conviction", "Réalité"],
    "Définition",
    "Hallucination : perception sans objet à percevoir, avec conviction de sa réalité. Illusion : perception déformée d’un objet réel. Idée délirante : croyance fausse, inébranlable, non partagée par le groupe culturel.",
    DSM, saisie=unique("+Perception sans objet", "Perception déformée d’un objet réel", "Croyance fausse inébranlable", "Souvenir intrusif d’un traumatisme")))
C(Carte("agit-w-exam", "351-10", "imagerie", "Examens complémentaires", "single", 6,
    "Premier épisode délirant, examen neurologique normal : imagerie cérébrale ?",
    ["Oui, IRM de préférence"],
    ["Bilan organique", "Premier épisode", "Lésion"],
    "Indication",
    "Premier épisode psychotique : bilan organique (NFS, ionogramme, calcémie, glycémie, TSH, bilan hépatique, toxiques, sérologies VIH et syphilis) et imagerie cérébrale (IRM de préférence) pour éliminer une cause organique, même avec un examen neurologique normal.",
    CNUP, saisie=unique("+Oui, IRM de préférence", "Non, inutile", "Après 60 ans", "Oui, radiographie du crâne")))
C(Carte("agit-w-hosp", "351-12", "methodologie", "Hospitalisation sans consentement", "single", 6,
    "Soins à la demande d’un tiers : nombre de certificats médicaux initiaux ?",
    ["Deux"],
    ["SDT", "Médecins", "Urgence"],
    "Procédure",
    "Soins psychiatriques à la demande d’un tiers (SDT) : demande du tiers + 2 certificats médicaux de moins de 15 jours (le premier par un médecin extérieur à l’établissement) ; procédure d’urgence (1 certificat) ou péril imminent (sans tiers, 1 certificat d’un médecin extérieur). Mineur : décision des titulaires de l’autorité parentale.",
    CSP, saisie=unique("+Deux", "Un", "Trois", "Quatre certificats concordants")))
C(Carte("agit-w-delir", "351-07", "signes", "Analyse d’un syndrome délirant", "single", 6,
    "Analyse d’un délire : critères à décrire ?",
    ["Thèmes, mécanismes, adhésion, systématisation"],
    ["Persécution", "Interprétation", "Organisation"],
    "Sémiologie",
    "Analyse sémiologique d’un délire : thèmes (persécution, mégalomanie, érotomanie, mystique…), mécanismes (interprétatif, hallucinatoire, intuitif, imaginatif), adhésion, systématisation, retentissement affectif et comportemental (dangerosité).",
    CNUP, saisie=unique("+Thèmes, mécanismes, adhésion, systématisation", "Durée du sommeil", "Poids", "Antécédents familiaux")))
C(Carte("agit-w-halsem", "351-08", "signes", "Analyse d’un syndrome hallucinatoire", "single", 6,
    "Voix entendues « dans la tête », sans sensorialité : type d’hallucination ?",
    ["Intrapsychique"],
    ["Automatisme mental", "Sans perception", "Pensée"],
    "Classification",
    "Hallucinations psychosensorielles : perçues par un sens, localisées dans l’espace (auditives, visuelles, olfactives, cénesthésiques). Intrapsychiques : sans sensorialité, dans la pensée (écho, vol de la pensée, automatisme mental).",
    CNUP, saisie=unique("+Intrapsychique", "Psychosensorielle auditive", "Illusion", "Hallucinose critiquée par le patient")))
C(Carte("agit-w-etio-ag", "351-04", "etiologies", "Agitation selon l’âge", "single", 6,
    "Sujet âgé agité, globe vésical palpable : cause ?",
    ["Rétention aiguë d’urine"],
    ["Douleur", "Anticholinergique", "Sonde"],
    "Cause organique",
    "Agitation du sujet âgé : confusion par cause organique (rétention urinaire, fécalome, douleur, infection, hypoxie, déshydratation, hyponatrémie), iatrogénie (anticholinergiques, benzodiazépines, opioïdes), sevrage, démence.",
    SFMU, saisie=unique("+Rétention aiguë d’urine", "Démence frontotemporale évoluée", "Schizophrénie tardive", "Trouble bipolaire à début tardif")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("agit-y-de1", "351-05", "etiologies", "Délire aigu psychiatrique", "multi", 4,
    "Causes psychiatriques d’un syndrome délirant aigu ?",
    ["Bouffée délirante aiguë", "Épisode maniaque", "Dépression avec caractéristiques psychotiques", "Psychose du post-partum"],
    ["Humeur", "Accouchement", "Primaire"],
    "Psychiatrie",
    "Syndromes délirants aigus psychiatriques : bouffée délirante aiguë (trouble psychotique bref), épisode maniaque ou dépressif avec caractéristiques psychotiques, entrée dans la schizophrénie, psychose du post-partum.",
    CNUP, saisie=multiple("+Bouffée délirante aiguë", "+Épisode maniaque", "+Dépression avec caractéristiques psychotiques", "+Psychose du post-partum", "Trouble anxieux généralisé", "Trouble obsessionnel compulsif")))
C(Carte("agit-y-de2", "351-05", "etiologies", "Délire aigu d’origine médicale", "multi", 5,
    "Causes médicales d’un délire aigu ?",
    ["Épilepsie temporale", "Tumeur cérébrale", "Encéphalite", "Hyperthyroïdie"],
    ["Cerveau", "Hormones", "Organique"],
    "Organique",
    "Causes médicales : épilepsie temporale, tumeur cérébrale, encéphalite (dont auto-immune), AVC, endocrinopathies (dysthyroïdie, hypercorticisme), troubles métaboliques. Toute première bouffée délirante impose un bilan organique.",
    CNUP, saisie=multiple("+Épilepsie temporale", "+Tumeur cérébrale", "+Encéphalite", "+Hyperthyroïdie", "Hypertension artérielle traitée", "Lombalgie commune")))
C(Carte("agit-y-de3", "351-05", "etiologies", "Délire aigu toxique", "match", 5,
    "Associez la situation toxique au délire aigu typique.",
    ["Cannabis : adolescent", "Sevrage alcoolique : delirium tremens", "Corticoïdes : délire iatrogène"],
    ["Substance", "Arrêt", "Médicament"],
    "Toxiques",
    "Causes toxiques : cannabis, cocaïne, amphétamines, hallucinogènes ; sevrage alcoolique (delirium tremens) ou en benzodiazépines ; médicaments (corticoïdes, antiparkinsoniens, anticholinergiques).",
    CNUP, saisie=appariement(("Cannabis chez l’adolescent", "Épisode psychotique induit"), ("Sevrage alcoolique", "Delirium tremens"), ("Corticothérapie à forte dose", "Délire iatrogène"), ("Antiparkinsoniens", "Hallucinations iatrogènes"))))
C(Carte("agit-y-de4", "351-05", "etiologies", "Délire aigu selon l’âge", "truefalse", 5,
    "Délire aigu selon l’âge : vrai ou faux ?",
    ["Vrai"],
    ["Jeune", "Âgé", "Accouchement"],
    "Terrain",
    "Chez l’adulte jeune : entrée dans une psychose, bouffée délirante, toxiques. Chez le sujet âgé sans antécédent : cause organique (confusion, démence, AVC) d’abord. Post-partum : psychose puerpérale, urgence.",
    CNUP, saisie=vrai_faux("V Chez le sujet âgé, la cause organique est à évoquer d’abord | Chez le sujet âgé, la schizophrénie débutante est la cause la plus fréquente",
                         "V Chez l’adulte jeune, les toxiques sont fréquents | Chez l’adulte jeune, les toxiques sont exceptionnels",
                         "V La psychose du post-partum est une urgence | La psychose du post-partum se surveille en consultation")))
C(Carte("agit-y-ag1", "351-06", "prises-en-charge", "Agitation : démarche", "order", 4,
    "Patient agité aux urgences : ordre de la démarche ?",
    ["Sécurité", "Glycémie et constantes", "Cause organique", "Cause psychiatrique"],
    ["Priorité", "Curable", "Psychiatrie"],
    "Démarche",
    "Agitation : mettre le patient et l’équipe en sécurité, prendre les constantes et la glycémie capillaire (une hypoglycémie se corrige immédiatement), rechercher d’abord une cause organique curable, puis une cause psychiatrique.",
    SFMU, saisie=ordre("Mise en sécurité", "Constantes et glycémie capillaire", "Recherche d’une cause organique", "Recherche d’une cause psychiatrique")))
C(Carte("agit-y-ag2", "351-06", "signes", "Agitation organique", "multi", 5,
    "Patient agité : causes organiques à rechercher ?",
    ["Hypoglycémie", "Hypercapnie", "Rétention urinaire", "Prise de toxiques"],
    ["Sucre", "Vessie", "CO2"],
    "Organique",
    "Une cause organique peut mimer un trouble psychiatrique : hypoglycémie, hypoxie ou hypercapnie (insuffisant respiratoire, agitation alternant avec somnolence), rétention urinaire, fécalome, douleur, toxiques ou sevrage, infection.",
    SFMU, saisie=multiple("+Hypoglycémie", "+Hypercapnie", "+Rétention urinaire", "+Prise de toxiques", "Myopie", "Hypertension artérielle traitée")))
C(Carte("agit-y-ag3", "351-06", "signes", "Évaluation de l’agitation", "truefalse", 5,
    "Évaluation d’un patient agité : vrai ou faux ?",
    ["Vrai"],
    ["Entourage", "Installation", "Risque"],
    "Anamnèse",
    "L’évaluation repose aussi sur le recueil auprès de l’entourage (antécédents, toxiques, mode d’installation) et sur le risque de passage à l’acte. Un début brutal chez un patient sans antécédent oriente vers une cause organique.",
    SFMU, saisie=vrai_faux("V L’entourage apporte des informations clés | L’entourage est à tenir à l’écart de l’évaluation",
                          "V Un début brutal sans antécédent oriente vers une cause organique | Un début brutal sans antécédent oriente vers une cause psychiatrique",
                          "V Le risque de passage à l’acte s’évalue d’emblée | Le risque de passage à l’acte s’évalue après la sédation")))
C(Carte("agit-y-ag4", "351-06", "biologie", "Agitation de l’insuffisant respiratoire", "single", 6,
    "BPCO agité, puis somnolent par moments : diagnostic à évoquer ?",
    ["Encéphalopathie hypercapnique"],
    ["CO2", "Gaz du sang", "Ventilation"],
    "Respiratoire",
    "Chez un insuffisant respiratoire, l’agitation alternant avec la somnolence évoque une hypercapnie : gaz du sang, prudence avec les sédatifs, ventilation non invasive si acidose.",
    SFMU, saisie=unique("+Encéphalopathie hypercapnique", "Trouble panique isolé", "Épisode maniaque", "Sevrage tabagique")))
C(Carte("agit-y-ha1", "351-08", "signes", "Modalités hallucinatoires", "multi", 4,
    "Hallucinations psychosensorielles : modalités possibles ?",
    ["Auditives", "Visuelles", "Olfactives", "Cénesthésiques"],
    ["Sens", "Corps", "Perception"],
    "Sensorialité",
    "Hallucinations psychosensorielles, localisées dans l’espace et perçues par les sens : auditives, visuelles (souvent zoopsiques dans le delirium tremens), olfactives, gustatives, tactiles, cénesthésiques (sensations corporelles).",
    CNUP, saisie=multiple("+Auditives", "+Visuelles", "+Olfactives", "+Cénesthésiques", "Pragmatiques", "Mnésiques")))
C(Carte("agit-y-ha2", "351-08", "signes", "Hallucinations visuelles", "single", 5,
    "Hallucinations visuelles isolées : orientation étiologique principale ?",
    ["Cause organique"],
    ["Toxique", "Neurologie", "Confusion"],
    "Orientation",
    "Les hallucinations visuelles orientent plus généralement vers une cause organique (confusion, sevrage, toxiques, démence à corps de Lewy, épilepsie) que vers une psychose.",
    CNUP, saisie=unique("+Cause organique", "Schizophrénie paranoïde", "Trouble anxieux généralisé", "Personnalité histrionique")))
C(Carte("agit-y-ha3", "351-08", "signes", "Automatisme mental", "truefalse", 6,
    "Syndrome d’automatisme mental : vrai ou faux ?",
    ["Vrai"],
    ["Pensée", "Intrapsychique", "Schizophrénie"],
    "Clérambault",
    "Les hallucinations intrapsychiques (voix dans la tête, transmission ou vol de la pensée, écho de la pensée) sont constitutives du syndrome d’automatisme mental, évocateur de psychose chronique.",
    CNUP, saisie=vrai_faux("V Il comporte la transmission de la pensée | Il comporte surtout des hallucinations olfactives",
                          "V Les hallucinations y sont intrapsychiques | Les hallucinations y sont localisées dans l’espace",
                          "V Il évoque une psychose chronique | Il évoque une démence débutante")))
C(Carte("agit-y-ha4", "351-08", "prises-en-charge", "Delirium tremens", "single", 5,
    "Hallucinations zoopsiques, tremblements, fièvre après arrêt de l’alcool : traitement ?",
    ["Benzodiazépines"],
    ["Sevrage", "Réanimation", "Thiamine"],
    "Urgence vitale",
    "Delirium tremens : sevrage alcoolique compliqué, urgence vitale traitée par benzodiazépines, hydratation, vitamine B1, surveillance rapprochée.",
    SFMU, saisie=unique("+Benzodiazépines", "Halopéridol en monothérapie", "Antidépresseur tricyclique", "Lithium")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("agit-z-pc1", "351-11", "prises-en-charge", "Prise en charge graduée", "truefalse", 5,
    "Patient agité aux urgences : vrai ou faux ?",
    ["Vrai"],
    ["Calme", "Objets", "Organique"],
    "Principes",
    "Prise en charge graduée : lieu calme, retirer les objets dangereux, désescalade verbale, équipe en nombre si besoin ; recherche systématique d’une cause organique ; isolement ou contention uniquement en dernier recours pour prévenir un dommage immédiat.",
    HAS, saisie=vrai_faux("V On retire les objets dangereux | On laisse les objets à portée pour ne pas provoquer",
                          "V Une cause organique est recherchée | Une cause organique est exclue d’emblée chez un patient psychiatrique",
                          "V La contention est un dernier recours | La contention est le premier geste")))
C(Carte("agit-z-pc2", "351-11", "prises-en-charge", "Désescalade", "single", 4,
    "Patient agité mais accessible au dialogue : premier outil ?",
    ["Désescalade verbale"],
    ["Parole", "Calme", "Écoute"],
    "Première étape",
    "La désescalade verbale (ton calme, écoute, propositions) est la première étape avant toute sédation ou contrainte.",
    HAS, saisie=unique("+Désescalade verbale", "Contention immédiate", "Injection d’halopéridol d’emblée", "Isolement sans échange")))
C(Carte("agit-z-pc3", "351-11", "medicaments", "Sédation de l’épisode délirant", "single", 5,
    "Épisode délirant aigu avec agitation, échec de la désescalade : classe sédative privilégiée ?",
    ["Antipsychotique"],
    ["Délire", "Neuroleptique", "Sédatif"],
    "Sédation",
    "En cas d’échec de la désescalade : antipsychotique sédatif si délire, benzodiazépine si sevrage alcoolique ou anxiété majeure ; voie orale proposée d’abord.",
    SFMU, saisie=unique("+Antipsychotique", "Antidépresseur ISRS", "Thymorégulateur au lithium", "Psychostimulant")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("agit-u-et1", "351-04", "etiologies", "Agitation du sujet âgé", "single", 5,
    "Sujet âgé brutalement agité : première hypothèse à éliminer ?",
    ["Cause organique (confusion)"],
    ["Rétention", "Infection", "Médicaments"],
    "Selon l’âge",
    "Chez le sujet âgé, une agitation brutale est une confusion jusqu’à preuve du contraire (globe, fécalome, infection, médicaments, douleur) ou un trouble du comportement d’une démence ; glycémie capillaire immédiate.",
    CNUP, saisie=unique("+Cause organique (confusion)", "Schizophrénie à début tardif", "Trouble de la personnalité antisociale", "Simulation")))
C(Carte("agit-u-et2", "351-04", "etiologies", "Agitation toxique", "multi", 5,
    "Agitation de l’adulte jeune : causes toxiques ?",
    ["Cocaïne", "Nouveaux produits de synthèse", "Sevrage alcoolique", "Intoxication alcoolique"],
    ["Substances", "Manque", "Toxiques"],
    "Toxiques",
    "Causes toxiques : intoxication (alcool, cocaïne, amphétamines, nouveaux produits de synthèse, cannabis) ou sevrage (alcool, benzodiazépines) ; causes organiques à éliminer : hypoglycémie (glycémie capillaire immédiate), état post-critique, hypoxie, infection.",
    SFMU, saisie=multiple("+Cocaïne", "+Nouveaux produits de synthèse", "+Sevrage alcoolique", "+Intoxication alcoolique", "Paracétamol à dose usuelle", "Vitamine D")))
C(Carte("agit-u-et3", "351-04", "etiologies", "Agitation post-critique", "single", 5,
    "Agitation après une perte de connaissance avec morsure latérale de langue : cause ?",
    ["État post-critique"],
    ["Crise", "Langue", "Confusion"],
    "Neurologique",
    "Une agitation confuse après une crise convulsive (morsure latérale de langue, perte d’urines) correspond à un état post-critique, à surveiller.",
    SFMU, saisie=unique("+État post-critique", "Attaque de panique", "Intoxication au cannabis", "Bouffée délirante aiguë")))
C(Carte("agit-u-del1", "351-07", "signes", "Dangerosité d’un délire", "multi", 5,
    "Syndrome délirant : facteurs de dangerosité ?",
    ["Persécuteur désigné", "Antécédents de violence", "Exaltation majeure", "Adhésion totale"],
    ["Passage à l’acte", "Persécution", "Conviction"],
    "Risque",
    "Facteurs de dangerosité d’un délire : persécuteur désigné, adhésion totale, retentissement émotionnel et exaltation majeurs, antécédents de violence, consommation de toxiques ; le risque suicidaire est à évaluer dans tous les cas.",
    CNUP, saisie=multiple("+Persécuteur désigné", "+Antécédents de violence", "+Exaltation majeure", "+Adhésion totale", "Critique du délire", "Bon insight")))
C(Carte("agit-u-del2", "351-07", "signes", "Analyse du délire", "single", 5,
    "Syndrome délirant : critère d’analyse décrivant le degré de conviction ?",
    ["Adhésion"],
    ["Conviction", "Critique", "Croyance"],
    "Sémiologie",
    "Analyse d’un délire : mécanismes (hallucinatoire, interprétatif, intuitif, imaginatif), thèmes, organisation (systématisé ou non), adhésion (degré de conviction), retentissement émotionnel et comportemental.",
    CNUP, saisie=unique("+Adhésion", "Mécanisme", "Thème", "Systématisation")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("agit-s-bda1", "351-03", "maladies", "Évolution de la BDA", "single", 5,
    "Bouffée délirante aiguë : évolution à court terme attendue ?",
    ["Retour au fonctionnement antérieur"],
    ["Rémission", "Épisode unique", "Récurrence"],
    "Définition",
    "Le trouble psychotique bref du DSM-5 (bouffée délirante aiguë) dure de 1 jour à moins de 1 mois avec retour complet au niveau de fonctionnement antérieur ; évolution possible vers un épisode unique, des récurrences, une schizophrénie ou un trouble bipolaire.",
    CNUP, saisie=unique("+Retour au fonctionnement antérieur", "Démence irréversible", "Déficit définitif", "Décès fréquent")))
C(Carte("agit-s-bda2", "351-03", "maladies", "Bouffée délirante", "truefalse", 5,
    "Bouffée délirante aiguë : vrai ou faux ?",
    ["Début brutal, polymorphe, peut évoluer"],
    ["DSM-5", "Thèmes", "Fluctuation"],
    "Définition",
    "Bouffée délirante aiguë : début brutal, délire polymorphe (thèmes et mécanismes multiples), fluctuant, avec retentissement émotionnel intense ; elle peut rester un épisode unique ou évoluer vers une schizophrénie ou un trouble bipolaire.",
    CNUP, saisie=vrai_faux("V Le début est brutal | Le début est progressif sur des années",
                           "V Elle peut évoluer vers un trouble bipolaire | Elle ne peut pas évoluer vers un trouble bipolaire",
                           "V Les thèmes délirants sont multiples | Le thème délirant est unique et systématisé")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("agit-d-ex1", "351-10", "biologie", "Bilan de l’agitation", "multi", 4,
    "Agitation : examens orientés pour éliminer une cause organique ?",
    ["Glycémie, ionogramme, calcémie, alcoolémie, toxiques"],
    ["Somatique", "Orienté"],
    "Bilan",
    "Bilan orienté pour éliminer une cause organique : glycémie capillaire, ionogramme, calcémie, NFS, CRP, alcoolémie, toxiques ; scanner cérébral si signe focal, traumatisme ou premier épisode après 40 ans, même avec un examen neurologique normal ; ponction lombaire si fièvre ; EEG si suspicion d’état de mal non convulsif. Elle ne doit pas retarder la sédation d’un patient dangereux ni le traitement d’une cause urgente.",
    SFMU, saisie=multiple("+Glycémie capillaire", "+Calcémie", "+Alcoolémie", "Électromyogramme", "Échographie abdominale")))
C(Carte("agit-d-ex2", "351-10", "biologie", "Agitation fébrile", "single", 5,
    "Agitation fébrile sans cause évidente : examen à discuter ?",
    ["Ponction lombaire"],
    ["Méningo-encéphalite", "Fièvre"],
    "Infection",
    "Fièvre et agitation : ponction lombaire (méningo-encéphalite), après imagerie si besoin.",
    SFMU, saisie=unique("+Ponction lombaire", "Électroencéphalogramme différé", "IRM médullaire", "Scintigraphie cérébrale")))
C(Carte("agit-d-ssc1", "351-12", "sante-publique", "SDT : certificats", "single", 4,
    "Soins à la demande d’un tiers classique : pièces ?",
    ["Demande du tiers + 2 certificats"],
    ["15 jours", "Médecins"],
    "Dossier",
    "Soins sans consentement à la demande d’un tiers : troubles mentaux rendant impossible le consentement, imposant des soins immédiats avec surveillance constante ; demande du tiers + 2 certificats médicaux de moins de 15 jours (le premier par un médecin extérieur à l’établissement), ou 1 seul certificat en cas d’urgence avec risque grave d’atteinte à l’intégrité du malade ; péril imminent sans tiers. Soins sur décision du représentant de l’État : troubles portant atteinte de façon grave à l’ordre public ou à la sûreté des personnes, ou mesure provisoire du maire en cas de danger imminent.",
    CSP, saisie=unique("+Demande du tiers + 2 certificats", "Décision du juge des tutelles", "Arrêté du préfet sans certificat", "Accord écrit du patient")))
C(Carte("agit-d-ssc2", "351-12", "sante-publique", "SDRE", "single", 5,
    "Troubles mentaux portant gravement atteinte à l’ordre public : mesure ?",
    ["SDRE"],
    ["Préfet", "Sûreté"],
    "Cadre",
    "Soins sur décision du représentant de l’État (préfet), ou mesure provisoire du maire en cas de danger imminent.",
    CSP, saisie=unique("+SDRE", "Soins à la demande d’un tiers", "Hospitalisation libre", "Sauvegarde de justice")))
C(Carte("agit-d-del1", "351-02", "signes", "Idée délirante", "single", 4,
    "Idée délirante : définition ?",
    ["Croyance erronée, inébranlable"],
    ["Argumentation", "Culture"],
    "Définition",
    "Idée délirante : croyance erronée, inaccessible à l’argumentation, non partagée par le groupe socioculturel. Hallucination : perception sans objet, vécue comme réelle.",
    HAS, saisie=unique("+Croyance erronée, inébranlable", "Perception sans objet à percevoir", "Pensée obsédante reconnue absurde", "Souvenir déformé par l’émotion")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("agit-n-def2", "351-01", "etiologies", "Causes d’agitation", "multiple", 4,
    "Agitation : grandes familles de causes ?",
    ["Organiques", "Toxiques", "Psychiatriques"],
    ["Confusion", "Sevrage"],
    "Causes",
    "Causes : organiques (hypoglycémie, hypoxie, sepsis, AVC, rétention urinaire), toxiques (intoxication, sevrage), psychiatriques ; éliminer d’abord une cause organique.",
    SFMU, saisie=multiple("+Organiques", "+Toxiques", "+Psychiatriques", "Génétiques", "Allergiques")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("agit-m-org1", "351-09", "signes", "Agitation : cause non psychiatrique", "multiple", 4,
    "Agitation : arguments pour une cause non psychiatrique ?",
    ["Début brutal", "Troubles de la vigilance", "Anomalie des constantes", "Âge > 40 ans sans antécédent"],
    ["Confusion", "Organique"],
    "Orientation",
    "Cause organique : début brutal, troubles de la vigilance et désorientation, anomalie des constantes, fièvre, signes neurologiques, prise de toxiques, premier épisode après 40 ans. Cause psychiatrique : adulte jeune, antécédents psychiatriques, conscience claire, constantes normales.",
    SFMU, saisie=multiple("+Début brutal", "+Troubles de la vigilance", "+Anomalie des constantes", "+Âge > 40 ans sans antécédent", "Conscience claire", "Antécédent de schizophrénie")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("agit-c-eti1", "351-04", "etiologies", "Agitation aiguë : causes", "match", 4,
    "Contexte d’agitation et cause : appariez.",
    ["Appariement"],
    ["Comportement", "Contexte"],
    "Étiologie",
    "Agitation brutale : confusion jusqu’à preuve du contraire (glycémie capillaire immédiate). Morsure latérale de langue : phase postcritique d’une crise convulsive. Sujet âgé avec troubles cognitifs : trouble du comportement d’une démence. Idées délirantes chez un jeune : délire aigu.",
    SFMU, saisie=appariement(("Morsure latérale de langue", "Phase postcritique"), ("Sujet âgé avec troubles cognitifs", "Démence"), ("Idées délirantes chez un jeune", "Délire aigu"), ("Sueurs, diabétique traité", "Hypoglycémie"))))
C(Carte("agit-c-eti2", "351-04", "prises-en-charge", "Premier examen devant une agitation", "unique", 3,
    "Agitation brutale : premier examen ?",
    ["Glycémie capillaire"],
    ["Comportement", "Urgence"],
    "Bilan",
    "Une agitation brutale est une confusion jusqu’à preuve du contraire : glycémie capillaire immédiate, recherche d’une cause organique ou toxique avant d’évoquer une cause psychiatrique.",
    SFMU, saisie=unique("+Glycémie capillaire", "Scanner cérébral injecté", "Électroencéphalogramme en urgence", "Bilan thyroïdien complet")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("agit-n2-del1", "351-07", "signes", "Analyse d’un délire", "match", 3,
    "Caractéristique d’un délire et exemple : appariez.",
    ["Appariement"],
    ["Psychose", "Thème"],
    "Sémiologie",
    "Analyser : thèmes (persécution, grandeur, mystique, érotomanie, jalousie), mécanismes (interprétatif, hallucinatoire, intuitif, imaginatif), structure (systématisé ou non), adhésion, retentissement affectif et comportemental. Évaluer la dangerosité et le risque suicidaire.",
    CNUP, saisie=appariement(("Thème", "Persécution"), ("Mécanisme", "Hallucinatoire"), ("Structure", "Systématisé"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("agit-x2-ori1", "351-09", "signes", "Agitation psychiatrique ou organique", "match", 2,
    "Associer chaque élément à l’orientation évoquée devant une agitation.",
    ["Appariement"],
    ["Agitation", "Urgence"],
    "Orientation",
    "En faveur d’une cause non psychiatrique : début brutal sans antécédent, troubles de la vigilance, désorientation, fièvre, signes neurologiques, prise de toxiques ou de médicaments. En faveur d’une cause psychiatrique : conscience claire, antécédents psychiatriques, facteurs de stress, délire structuré.",
    CNUP, saisie=appariement(("Fluctuation de la vigilance", "Cause organique"), ("Conscience claire et délire structuré", "Cause psychiatrique"), ("Mydriase et tachycardie", "Cause toxique"))))

# --- couverture 2026-12 (vague 32) ---
C(Carte("agit-z2-del1", "351-07", "signes", "Délire : retentissement", "multiple", 2,
    "Délire : éléments à évaluer au-delà de la sémiologie ?",
    ["Risque suicidaire", "Retentissement affectif", "Dangerosité"],
    ["Délire", "Danger"],
    "Évaluation",
    "Analyse d’un délire : thèmes, mécanismes, systématisation, adhésion, retentissement émotionnel et affectif, comportemental. Évaluer la dangerosité : persécuteur désigné, adhésion totale, retentissement thymique ; le risque suicidaire doit être évalué.",
    CNUP, saisie=multiple("+Risque suicidaire", "+Retentissement affectif", "+Dangerosité", "Groupe sanguin", "Taille")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("agit-b3-pi1", "351-12", "sante-publique", "Soins en péril imminent", "multiple", 3,
    "Soins psychiatriques en péril imminent : conditions ?",
    ["Absence de tiers joignable", "Certificat d’un médecin extérieur", "Consentement impossible"],
    ["Psychiatrie", "Contrainte"],
    "Péril",
    "Soins sans consentement : SDT (troubles mentaux rendant impossible le consentement, imposant des soins immédiats avec surveillance constante ; demande du tiers et 2 certificats, ou 1 seul certificat en cas d’urgence avec risque grave d’atteinte à l’intégrité du malade) ; péril imminent sans tiers (1 certificat d’un médecin extérieur à l’établissement) ; SDRE (troubles portant atteinte de façon grave à l’ordre public, arrêté préfectoral, ou mesure provisoire du maire en cas de danger imminent).",
    CSP, saisie=multiple("+Absence de tiers joignable", "+Certificat d’un médecin extérieur", "+Consentement impossible", "Accord du juge préalable", "Demande écrite d’un tiers")))
C(Carte("agit-b3-min1", "351-12", "sante-publique", "Mineur : hospitalisation", "unique", 3,
    "Mineur hospitalisé en psychiatrie à la demande des parents : statut juridique ?",
    ["Soins libres"],
    ["Mineur", "Psychiatrie"],
    "Statut",
    "Hospitalisation d’un mineur décidée par les titulaires de l’autorité parentale : elle relève des soins libres au sens juridique (pas de SDT) ; SDRE possible ; le juge des enfants peut ordonner un placement.",
    CSP, saisie=unique("+Soins libres", "Soins à la demande d’un tiers", "Soins sur décision du préfet", "Péril imminent automatique")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("agit-c3-amen1", "351-08", "etiologies", "Hallucinations visuelles : causes", "multiple", 2,
    "Hallucinations visuelles : causes organiques ?",
    ["Démence à corps de Lewy", "Sevrage alcoolique compliqué", "Confusion"],
    ["Hallucination", "Vision"],
    "Causes",
    "Hallucinations visuelles : orientation vers une cause organique : sevrage alcoolique compliqué (delirium tremens : zoopsies, tremblements, sueurs ; benzodiazépines, hydratation, vitamine B1, surveillance rapprochée), démence à corps de Lewy, confusion, toxiques, épilepsie ; hallucinations intrapsychiques et psychosensorielles (auditives, sensations corporelles) constitutives du syndrome d’automatisme mental.",
    CNUP, saisie=multiple("+Démence à corps de Lewy", "+Sevrage alcoolique compliqué", "+Confusion", "Trouble anxieux généralisé", "Phobie sociale")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("agit-f3-cause1", "351-04", "etiologies", "Agitation : causes organiques", "multiple", 2,
    "Agitation aiguë : causes organiques à rechercher d’abord ?",
    ["Hypoglycémie", "Rétention urinaire", "Sevrage alcoolique"],
    ["Agitation", "Urgence"],
    "Causes",
    "Agitation aiguë : éliminer d’abord une cause organique : hypoglycémie, hypoxie, sevrage alcoolique (delirium tremens), intoxication, rétention urinaire ou fécalome chez le sujet âgé, douleur, infection, hématome intracrânien ; puis causes psychiatriques (manie, épisode psychotique, attaque de panique).",
    SFMU, saisie=multiple("+Hypoglycémie", "+Rétention urinaire", "+Sevrage alcoolique", "Trouble anxieux généralisé", "Personnalité histrionique")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("agit-g3-cont1", "351-07", "prises-en-charge", "Délire dangereux : hospitalisation sans consentement", "unique", 3,
    "Patient délirant dangereux refusant les soins, aucun tiers joignable : mesure ?",
    ["Soins pour péril imminent"],
    ["Délire", "Psychiatrie"],
    "Mesure",
    "Syndrome délirant : évaluer la dangerosité (persécuteur désigné, adhésion totale, passages à l’acte, risque suicidaire) ; soins psychiatriques sans consentement : à la demande d’un tiers (SDT, urgence ou péril imminent si pas de tiers) ou sur décision du représentant de l’État (SDRE, sûreté des personnes, ordre public).",
    CSP, saisie=unique("+Soins pour péril imminent", "Sauvegarde de justice", "Garde à vue", "Hospitalisation libre imposée")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("agit-l3-sdc1", "351-07", "sante-publique", "Délire : soins sans consentement", "truefalse", 2,
    "Syndrome délirant et soins sans consentement : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Délire", "Loi"],
    "Soins sans consentement",
    "Devant un syndrome délirant : évaluer le risque de passage à l’acte (hétéro-agressif, suicidaire) et l’adhésion aux soins ; soins psychiatriques sans consentement à la demande d’un tiers (troubles rendant impossible le consentement et nécessitant des soins immédiats) ou sur décision du représentant de l’État (sûreté des personnes ou atteinte grave à l’ordre public) ; le risque suicidaire doit être évalué.",
    CSP, saisie=vrai_faux("V SDRE : décision du représentant de l’État | SDRE : décision du médecin traitant", "V SDRE motivé par la sûreté des personnes | SDRE motivé par la demande de la famille", "F Risque de passage à l’acte non évalué | Risque de passage à l’acte évalué")))
C(Carte("agit-l3-eti1", "351-04", "etiologies", "Agitation : causes", "truefalse", 2,
    "Étiologies d’une agitation : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Agitation", "Confusion"],
    "Causes",
    "Une agitation brutale est une confusion jusqu’à preuve du contraire : rechercher d’abord une cause organique ou toxique avant d’évoquer une cause psychiatrique (hypoglycémie, hypoxie, globe, traumatisme crânien, sevrage, intoxication, syndrome sérotoninergique) ; agitation confuse après une crise convulsive (phase postcritique, perte d’urines, morsure) ; puis causes psychiatriques (manie, délire, attaque de panique).",
    SFMU, saisie=vrai_faux("V Agitation brutale : confusion jusqu’à preuve du contraire | Agitation brutale : cause psychiatrique d’emblée", "V Phase postcritique d’une crise | Phase prodromique d’une migraine", "F Causes psychiatriques recherchées en premier | Causes organiques recherchées en premier")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("agit-s3-eeg1", "351-10", "imagerie", "Agitation : état de mal non convulsif", "unique", 2,
    "Agitation confuse fluctuante inexpliquée : examen recherchant un état de mal non convulsif ?",
    ["EEG"],
    ["Cerveau", "Conscience"],
    "Examen",
    "Agitation : bilan orienté pour éliminer une cause organique (glycémie, ionogramme, toxiques, bilan infectieux) ; imagerie cérébrale devant un premier épisode délirant, même avec un examen neurologique normal ; EEG si suspicion d’état de mal non convulsif ; elle ne doit pas retarder la sédation d’un patient dangereux.",
    SFMU, saisie=unique("+EEG", "IRM médullaire", "Électromyogramme", "Scintigraphie cérébrale")))
C(Carte("agit-s3-po1", "351-11", "medicaments", "Sédation : voie d’abord", "unique", 2,
    "Patient agité, sédation nécessaire : voie d’administration à proposer d’abord ?",
    ["Voie orale"],
    ["Agitation", "Sédation"],
    "Voie",
    "Prise en charge graduée de l’agitation : désescalade verbale, environnement calme, puis sédation médicamenteuse avec voie orale proposée d’abord, intramusculaire si refus ou danger ; isolement et contention uniquement en dernier recours pour prévenir un dommage immédiat, sur décision médicale, avec surveillance.",
    HAS, saisie=unique("+Voie orale", "Voie intramusculaire", "Voie intraveineuse", "Voie intrarectale")))
C(Carte("agit-s3-spdt1", "351-12", "sante-publique", "Soins à la demande d’un tiers : conditions", "multiple", 2,
    "Soins psychiatriques à la demande d’un tiers : conditions requises ?",
    ["Consentement impossible du fait des troubles", "Soins immédiats avec surveillance constante"],
    ["Psychiatrie", "Contrainte"],
    "Conditions",
    "Soins sans consentement à la demande d’un tiers : troubles mentaux rendant impossible le consentement et état imposant des soins immédiats avec surveillance constante ; deux certificats, ou 1 seul certificat en cas d’urgence avec risque grave d’atteinte à l’intégrité du malade ; soins sur décision du préfet si troubles portant atteinte de façon grave à l’ordre public.",
    CSP, saisie=multiple("+Consentement impossible du fait des troubles", "+Soins immédiats avec surveillance constante", "Atteinte grave à l’ordre public", "Refus d’un traitement somatique")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("agit-t3-gly1", "351-06", "biologie", "Agitation : examen immédiat", "unique", 2,
    "Patient agité : examen à réaliser immédiatement au lit ?",
    ["Glycémie capillaire"],
    ["Agitation", "Urgence"],
    "Examen",
    "Diagnostic d’une agitation : éliminer une cause organique ; une hypoglycémie se corrige immédiatement (glycémie capillaire) ; l’agitation alternant avec la somnolence évoque une hypercapnie (gaz du sang, ventilation non invasive si acidose) ; l’évaluation repose aussi sur le recueil auprès de l’entourage.",
    SFMU, saisie=unique("+Glycémie capillaire", "Scanner cérébral", "EEG", "Ponction lombaire en urgence")))

# --- questions nouvelles v69 ---
C(Carte("v69-351-01", "351-01", "signes", "Besoin de bouger", "unique", 5,
    "Besoin de bouger sans arrêt sous neuroleptique : quel terme ?",
    ["Akathisie"],
    ["Ne tient pas assis", "Angoisse"],
    "Effet du médicament",
    "L’akathisie est une impatience motrice sous neuroleptique, prise à tort pour une agitation psychotique : augmenter la dose l’aggrave.",
    ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org"), saisie=unique("+Akathisie", "Catatonie", "Dyskinésie tardive", "Manie")))
C(Carte("v69-351-02", "351-02", "signes", "Objet mal perçu", "unique", 4,
    "Objet réel perçu de façon déformée : quel terme ?",
    ["Illusion"],
    ["Stimulus présent", "Pénombre, fatigue"],
    "Quelque chose existe vraiment",
    "Prendre un manteau pour un homme est une illusion : l’objet existe. Dans l’hallucination, il n’y a aucun objet.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Illusion", "Hallucination", "Idée délirante", "Agnosie")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-351-01", "351-01", "maladies", "Agitation", "unique", 4,
    "Agitation brève avec amnésie et violence sous alcool : quel nom ?",
    ["Ivresse pathologique"],
    ["Dose modérée", "Médico-légal"],
    "Diagnostic",
    "Ivresse excitomotrice, hallucinatoire ou délirante.",
    ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org"), saisie=unique("+Ivresse pathologique", "Attaque de panique", "Accès maniaque", "Fugue dissociative")))
C(Carte("v70-351-02", "351-01", "signes", "Agitation", "unique", 4,
    "Agitation : quel signe annonce un passage à l’acte violent ?",
    ["Tension motrice croissante"],
    ["Voix qui monte", "Poings serrés"],
    "Sémiologie",
    "Déambulation, ton élevé, poings fermés, menaces verbales.",
    ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org"), saisie=unique("+Tension motrice croissante", "Bâillements", "Sommeil très prolongé", "Repli silencieux ancien")))
C(Carte("v70-351-03", "351-02", "maladies", "Idées délirantes", "unique", 4,
    "Délire : quel mécanisme attribue un sens faux à un fait réel ?",
    ["Interprétation"],
    ["Fait exact", "Persécution"],
    "Diagnostic",
    "Interprétation, intuition, imagination, hallucination, illusion.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Interprétation", "Hallucination", "Imagination", "Illusion")))
C(Carte("v70-351-04", "351-02", "maladies", "Idées délirantes", "unique", 5,
    "Pensées perçues comme imposées par autrui : quel syndrome ?",
    ["Automatisme mental"],
    ["Vol de la pensée", "Schizophrénie"],
    "Diagnostic",
    "Automatisme mental : vol, devinement, écho de la pensée.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Automatisme mental", "Syndrome dépressif", "Catatonie", "Cotard")))
C(Carte("v70-351-05", "351-02", "maladies", "Idées délirantes", "unique", 5,
    "Conviction qu’un proche est remplacé par un sosie : quel syndrome ?",
    ["Capgras"],
    ["Prosopagnosie affective", "Démence"],
    "Diagnostic",
    "Capgras : sosie ; Cotard : négation d’organes ; Frégoli : persécuteur déguisé.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Capgras", "Cotard", "Ganser", "Frégoli")))
C(Carte("v70-351-06", "351-03", "sante-publique", "Bouffée délirante", "unique", 4,
    "Trouble psychotique bref : quelle part évolue vers une schizophrénie ?",
    ["Un tiers"],
    ["Guérison possible", "Suivi"],
    "Proportion",
    "Règle des tiers : guérison, récidives, schizophrénie.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Un tiers", "Un sur cent", "Neuf sur dix", "Aucun")))
C(Carte("v70-351-07", "351-03", "medicaments", "Bouffée délirante", "unique", 4,
    "Premier épisode psychotique : durée minimale du traitement après rémission ?",
    ["1 à 2 ans"],
    ["Prévention des rechutes", "Décroissance"],
    "Délai",
    "Antipsychotique maintenu 12 à 24 mois après rémission.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+1 à 2 ans", "6 semaines", "1 mois", "3 mois")))
C(Carte("v70-351-08", "351-10", "biologie", "Agitation", "unique", 5,
    "Agitation, sueurs, tachycardie, exophtalmie : quel dosage ?",
    ["TSH"],
    ["Tremblement", "Amaigrissement"],
    "Biologie",
    "Hyperthyroïdie : cause d’agitation et de délire.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+TSH", "Prolactine", "PTH", "Gastrine")))
C(Carte("v70-351-09", "351-10", "signes", "Agitation", "unique", 4,
    "Agitation d’un sujet âgé alité : quelle cause locale chercher ?",
    ["Rétention d’urine"],
    ["Fécalome aussi", "Examen de l’abdomen"],
    "Sémiologie",
    "Globe vésical et fécalome : causes fréquentes et simples.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Rétention d’urine", "Hernie réductible", "Varices des jambes", "Goitre ancien")))
C(Carte("v70-351-10", "351-11", "medicaments", "Agitation", "unique", 4,
    "Benzodiazépine et agitation : quel risque en cas de BPCO ?",
    ["Dépression respiratoire"],
    ["Hypercapnie", "Surveillance SpO₂"],
    "Traitement",
    "Préférer un antipsychotique à faible dose et surveiller.",
    ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org"), saisie=unique("+Dépression respiratoire", "Bronchospasme allergique", "Hémoptysie", "Pneumothorax")))
C(Carte("v70-351-11", "351-11", "prises-en-charge", "Agitation", "unique", 4,
    "Patient agité : combien de soignants pour une contention sûre ?",
    ["Cinq"],
    ["Un par membre, un pour la tête", "Prescription"],
    "Prise en charge",
    "Cinq personnes : un par membre et un pour la tête.",
    ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org"), saisie=unique("+Cinq", "Un", "Deux", "Dix")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-351-12", "351-10", "biologie", "Agitation", "unique", 8,
    "Agité sous toxique : quelle famille échappe aux tests urinaires courants ?",
    ["Cathinones de synthèse"],
    ["Test négatif trompeur", "Chemsex"],
    "Biologie",
    "Un test négatif n’écarte pas une prise de toxique.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Cathinones de synthèse", "Cocaïne", "Cannabis", "Opiacés")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-351-13", "351-01", "signes", "Agitation", "unique", 7,
    "Agitation avec trouble de la conscience et sueurs : quel cadre ?",
    ["Confusion"],
    ["Cause organique", "Désorientation"],
    "Sémiologie",
    "Aucun sédatif avant d’avoir éliminé hypoglycémie et hypoxie.",
    ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org"), saisie=unique("+Confusion", "Manie", "Trouble panique", "Hystérie")))
C(Carte("v70-351-14", "351-03", "signes", "Délire aigu", "unique", 7,
    "Fait réel auquel le délirant donne un sens faux : quel mécanisme ?",
    ["Interprétation"],
    ["Fait anodin", "Conviction immédiate"],
    "Sémiologie",
    "L’hallucination, elle, est une perception sans objet.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Interprétation", "Hallucination", "Imagination", "Automatisme mental")))
C(Carte("v70-351-15", "351-03", "etiologies", "Délire aigu", "unique", 7,
    "Premier épisode délirant : quel dépistage urinaire demander ?",
    ["Toxiques"],
    ["Cannabis, cocaïne", "Cause secondaire"],
    "Étiologie",
    "Imagerie cérébrale et bilan auto-immun selon le contexte.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Toxiques", "Bactéries", "Protéines", "Glucose")))
C(Carte("v70-351-16", "351-06", "prises-en-charge", "Agitation", "unique", 6,
    "Patient agité : dans quelles conditions l’examiner ?",
    ["Pièce calme, porte accessible"],
    ["Équipe prévenue", "Objets dangereux retirés"],
    "Prise en charge",
    "Garder une distance et parler calmement.",
    ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org"), saisie=unique("+Pièce calme, porte accessible", "Bureau fermé à clé", "Couloir bondé", "Seul et au contact")))
C(Carte("v70-351-17", "351-06", "medicaments", "Agitation", "unique", 7,
    "Agitation non organique et refus de tout : quel neuroleptique IM ?",
    ["Loxapine"],
    ["Par voie injectable", "Surveillance de la tension"],
    "Traitement",
    "La benzodiazépine orale reste préférée si l’accord est obtenu.",
    ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org"), saisie=unique("+Loxapine", "Clozapine", "Lithium", "Halopéridol retard")))
C(Carte("v70-351-18", "351-12", "sante-publique", "Soins sans consentement", "unique", 7,
    "Soins à la demande d’un tiers : que doit justifier le signataire ?",
    ["Des relations antérieures"],
    ["Intérêt du malade", "Écrit manuscrit"],
    "Santé publique",
    "Le tuteur peut aussi signer.",
    ("Code de la santé publique · Articles L3211-1 et suivants, soins psychiatriques sans consentement", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006140643"), saisie=unique("+Des relations antérieures", "Un diplôme médical", "Un mandat de police", "Un domicile commun")))
C(Carte("v70-351-19", "351-12", "sante-publique", "Soins sans consentement", "unique", 7,
    "SDRE : quelle autorité signe l’arrêté ?",
    ["Préfet"],
    ["Trouble grave de l’ordre public", "Certificat médical"],
    "Cadre légal",
    "Le maire peut prendre un arrêté provisoire en cas de danger imminent.",
    ("Code de la santé publique · Articles L3211-1 et suivants, soins psychiatriques sans consentement", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006140643"), saisie=unique("+Préfet", "Directeur de l’hôpital", "Médecin chef", "Maire seul définitivement")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-351-20", "351-05", "sante-publique", "Délire aigu", "unique", 7,
    "Psychose puerpérale : quand débute-t-elle le plus souvent ?",
    ["Premières semaines du post-partum"],
    ["Fluctuation, confusion", "Trouble bipolaire"],
    "Santé publique",
    "Hospitalisation mère-enfant, risque d’infanticide.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Premières semaines du post-partum", "Premier trimestre", "Pendant le travail", "Deuxième trimestre")))
C(Carte("v70-351-21", "351-08", "signes", "Hallucinations", "unique", 6,
    "Prendre un manteau accroché pour un homme : quel phénomène ?",
    ["Illusion"],
    ["Objet bien réel", "Mauvais éclairage"],
    "Sémiologie",
    "L’hallucination est une perception sans objet.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Illusion", "Hallucination", "Interprétation délirante", "Confabulation")))
C(Carte("v70-351-22", "351-09", "signes", "Délire aigu", "unique", 6,
    "Délire avec désorientation dans le temps : quelle origine ?",
    ["Organique"],
    ["Vigilance fluctuante", "Bilan en urgence"],
    "Sémiologie",
    "Un délire psychiatrique garde l’orientation.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Organique", "Schizophrénique", "Hystérique", "Maniaque")))
C(Carte("v70-351-23", "351-11", "prises-en-charge", "Agitation", "unique", 6,
    "Patient sous contention : quelle complication vasculaire prévenir ?",
    ["Thrombose veineuse"],
    ["Immobilité", "HBPM préventive"],
    "Prise en charge",
    "Prescription médicale, surveillance rapprochée, durée minimale.",
    ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org"), saisie=unique("+Thrombose veineuse", "Embolie graisseuse", "Ischémie coronaire", "Vascularite")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-351-24", "351-10", "biologie", "Agitation", "unique", 7,
    "Patient agité et contenu des heures : quelle enzyme doser ?",
    ["CPK"],
    ["Rhabdomyolyse", "Hydratation"],
    "Biologie",
    "Urines foncées, hyperkaliémie, insuffisance rénale.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+CPK", "Gamma-GT", "Troponine I seule", "Phosphatases alcalines")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-351-25", "351-07", "signes", "Syndrome délirant", "unique", 7,
    "Délire : quels sont les cinq mécanismes ?",
    ["Hallucination, interprétation, intuition, illusion, imagination"],
    ["Comment l’idée naît", "À distinguer des thèmes"],
    "Sémiologie",
    "Un ou plusieurs coexistent.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Hallucination, interprétation, intuition, illusion, imagination", "Peur, colère, tristesse, joie, dégoût", "Persécution, grandeur, jalousie, ruine, mystique", "Aigu, chronique, bref, fixe, mobile")))
C(Carte("v70-351-26", "351-08", "signes", "Syndrome hallucinatoire", "unique", 7,
    "Le patient parle seul et s’arrête brusquement : que suspecter ?",
    ["Hallucinations auditives"],
    ["Attitude d’écoute", "Casque ou bouchons"],
    "Sémiologie",
    "Réponses à des voix.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Hallucinations auditives", "Écholalie", "Absences", "Tics")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-351-27", "351-09", "signes", "Agitation", "unique", 7,
    "Hallucinations visuelles et tremblements chez un hospitalisé de J2 : quelle cause ?",
    ["Sevrage alcoolique"],
    ["Sueurs, tachycardie", "Benzodiazépine, vitamine B1"],
    "Sémiologie",
    "Delirium tremens.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Sevrage alcoolique", "Schizophrénie", "Manie", "Trouble panique")))
C(Carte("v71-351-01", "351-12", "sante-publique", "Ordre public", "unique", 4,
    "Quelle mesure répond à un trouble mental qui menace l’ordre public ?",
    ["SDRE"],
    ["Arrêté du préfet", "Sûreté des personnes"],
    "Mesure",
    "Un certificat d’un médecin extérieur à l’établissement la précède.",
    ("Code de la santé publique · Articles L3211-1 et suivants, soins psychiatriques sans consentement", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006140643"), saisie=unique("+SDRE", "SDT", "Soins libres", "Tutelle")))
C(Carte("v71-351-02", "351-12", "sante-publique", "Signature de l’arrêté", "unique", 3,
    "Quelle autorité prononce des soins sans consentement pour ordre public ?",
    ["Préfet"],
    ["Représentant de l’État", "Maire en provisoire"],
    "Autorité",
    "À Paris, c’est le préfet de police.",
    ("Code de la santé publique · Articles L3211-1 et suivants, soins psychiatriques sans consentement", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006140643"), saisie=unique("+Préfet", "Maire seul", "Juge", "Directeur de l’hôpital")))
C(Carte("v71-351-03", "351-12", "sante-publique", "Lien avec le malade", "unique", 5,
    "Que vérifie-t-on chez le signataire d’une demande de soins sous contrainte ?",
    ["Relations antérieures"],
    ["Agir dans son intérêt", "Pas un soignant du service"],
    "Condition",
    "Un ami ou un voisin peut donc signer.",
    ("Code de la santé publique · Articles L3211-1 et suivants, soins psychiatriques sans consentement", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006140643"), saisie=unique("+Relations antérieures", "Lien de sang obligatoire", "Même adresse", "Même employeur")))
C(Carte("v71-351-04", "351-12", "sante-publique", "Deux avis", "unique", 4,
    "Quel nombre de certificats accompagne la demande du tiers en procédure classique ?",
    ["Deux"],
    ["Moins de 15 jours", "Un médecin extérieur"],
    "Nombre",
    "En urgence, un seul suffit, d’un médecin de l’établissement possible.",
    ("Code de la santé publique · Articles L3211-1 et suivants, soins psychiatriques sans consentement", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006140643"), saisie=unique("+Deux", "Aucun", "Quatre", "Six")))
C(Carte("v71-351-05", "351-12", "sante-publique", "Mineur et parents", "unique", 5,
    "Quel statut juridique a une adolescente admise en psychiatrie par ses parents ?",
    ["Soins libres"],
    ["Autorité parentale", "Psychiatrie"],
    "Régime",
    "Seul le préfet peut imposer des soins sans consentement à un mineur.",
    ("Code de la santé publique · Articles L3211-1 et suivants, soins psychiatriques sans consentement", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006140643"), saisie=unique("+Soins libres", "SDRE", "Péril imminent", "Tutelle d’État")))
C(Carte("v71-351-06", "351-12", "sante-publique", "Un proche et deux médecins", "unique", 3,
    "SDT sans péril imminent : quels papiers réunir ?",
    ["Demande du tiers + 2 certificats"],
    ["Un médecin extérieur", "Délai de quinze jours"],
    "Pièces",
    "Un des deux médecins est extérieur à l’établissement.",
    ("Code de la santé publique · Articles L3211-1 et suivants, soins psychiatriques sans consentement", "https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006072665/LEGISCTA000006140643"), saisie=unique("+Demande du tiers + 2 certificats", "Arrêté du préfet seul", "Ordonnance du juge + 1 témoin", "Lettre du patient + 1 ordonnance")))
C(Carte("v71-351-07", "351-11", "medicaments", "Calmer sans endormir", "unique", 1,
    "Agitation délirante : quelle classe agit sur la cause psychotique ?",
    ["Antipsychotique"],
    ["Loxapine ou olanzapine", "ECG si possible"],
    "Classe",
    "Loxapine et olanzapine en font partie.",
    ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org"), saisie=unique("+Antipsychotique", "Antidépresseur sédatif", "Benzodiazépine", "Thymorégulateur")))
C(Carte("v71-351-08", "351-11", "medicaments", "Proposer avant d’imposer", "unique", 1,
    "Quelle voie préserve l’alliance avec un patient agité ?",
    ["Voie orale"],
    ["Alliance", "Forme buvable"],
    "Voie",
    "L’injection est réservée au refus ou au danger immédiat.",
    ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org"), saisie=unique("+Voie orale", "Voie intramusculaire d’emblée", "Voie rectale", "Voie inhalée")))
C(Carte("v71-351-09", "351-11", "prises-en-charge", "Une équipe, un chef", "unique", 2,
    "Contention physique : quel effectif, un par membre et un pour la tête ?",
    ["Cinq"],
    ["Un coordinateur désigné", "Prescription médicale"],
    "Effectif",
    "Une personne coordonne et parle au patient.",
    ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org"), saisie=unique("+Cinq", "Deux", "Trois", "Huit")))
C(Carte("v71-351-10", "351-11", "complications", "Attaché et immobile", "unique", 2,
    "Contention prolongée au lit : quel accident prévenir par une HBPM ?",
    ["Thrombose veineuse"],
    ["Réévaluation fréquente", "Hydratation"],
    "Complication",
    "La contention doit être réévaluée et levée au plus tôt.",
    ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org"), saisie=unique("+Thrombose veineuse", "Escarre de l’oreille", "Pneumothorax", "Fracture de côte")))
C(Carte("v71-351-11", "351-11", "complications", "Une sédation trop profonde", "unique", 1,
    "Midazolam chez un BPCO agité : quel danger ?",
    ["Dépression respiratoire"],
    ["Oxymètre", "Flumazénil disponible"],
    "Risque",
    "L’alcool aggrave ce risque.",
    ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org"), saisie=unique("+Dépression respiratoire", "Hépatite fulminante", "Convulsions", "Hyperthermie maligne")))
C(Carte("v71-351-12", "351-05", "maladies", "Pas une schizophrénie à 80 ans", "unique", 1,
    "Octogénaire qui voit des insectes, somnolent puis agité : quelle hypothèse ?",
    ["Confusion de cause organique"],
    ["Médicaments, rétention, infection", "Fluctuations"],
    "Hypothèse",
    "On cherche infection, rétention d’urine ou médicament.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Confusion de cause organique", "Trouble bipolaire", "Schizophrénie d’apparition tardive", "Névrose hystérique")))
C(Carte("v71-351-13", "351-05", "etiologies", "La question à poser à dix-sept ans", "unique", 1,
    "Délire brutal d’un lycéen : quel produit chercher dans les urines ?",
    ["Cannabis"],
    ["THC", "Facteur de schizophrénie"],
    "Toxique",
    "Il peut révéler une schizophrénie.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Cannabis", "Nicotine", "Caféine", "Alcool")))
C(Carte("v71-351-14", "351-05", "seuils", "Avant la fin du premier mois", "unique", 2,
    "Délire centré sur le bébé après l’accouchement : quelle période est typique ?",
    ["Premières semaines du post-partum"],
    ["Bipolarité à chercher", "Risque d’infanticide"],
    "Période",
    "Elle révèle souvent un trouble bipolaire.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Premières semaines du post-partum", "Dernier trimestre de la grossesse", "Un an après", "Pendant le travail")))
C(Carte("v71-351-15", "351-07", "prises-en-charge", "Sans tiers ni préfet", "unique", 2,
    "Délire dangereux pour lui-même, famille introuvable : quel mode d’hospitalisation ?",
    ["Soins pour péril imminent"],
    ["Un certificat d’un médecin extérieur", "Directeur décide"],
    "Mesure",
    "Un médecin extérieur à l’établissement le certifie.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Soins pour péril imminent", "Soins libres", "Tutelle prononcée en urgence", "Garde à vue")))
C(Carte("v71-351-16", "351-07", "signes", "Cinq façons de délirer", "unique", 2,
    "« Mon voisin tousse, c’est un code » : dans quelle liste ce mécanisme figure-t-il ?",
    ["Hallucination, interprétation, intuition, illusion, imagination"],
    ["Cinq éléments", "Thèmes à part"],
    "Liste",
    "Les thèmes en sont distincts.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Hallucination, interprétation, intuition, illusion, imagination", "Persécution, grandeur, jalousie, mystique, hypocondrie", "Refoulement, déni, projection, clivage, régression", "Paranoïde, paranoïaque, aigu, chronique, induit")))
C(Carte("v71-351-17", "351-08", "signes", "Sans passer par l’oreille", "unique", 2,
    "Télépathie, pensées imposées : quel type d’hallucination ?",
    ["Intrapsychique"],
    ["Automatisme mental", "Schizophrénie"],
    "Type",
    "Elles appartiennent souvent à l’automatisme mental.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Intrapsychique", "Acoustico-verbale", "Cénesthésique", "Hypnagogique")))
C(Carte("v71-351-18", "351-08", "etiologies", "Voir n’est pas entendre", "unique", 1,
    "Visions sans voix ni idée délirante chez un adulte jusque-là indemne : où chercher ?",
    ["Cause organique"],
    ["Toxique, sevrage, lésion cérébrale", "Bilan avant la psychiatrie"],
    "Orientation",
    "Un bilan somatique précède l’avis psychiatrique.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Cause organique", "Conflit familial", "Trouble de la personnalité", "Schizophrénie paranoïde")))
C(Carte("v71-351-19", "351-08", "medicaments", "Calmer le sevrage", "unique", 1,
    "Delirium tremens : quelle classe à forte dose, avec hydratation et vitamine B1 ?",
    ["Benzodiazépines"],
    ["Diazépam", "Prévention des convulsions"],
    "Classe",
    "Les neuroleptiques seuls abaissent le seuil épileptogène.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Benzodiazépines", "Neuroleptiques seuls", "Bêtabloquants seuls", "Antidépresseurs")))
C(Carte("v71-351-20", "351-08", "signes", "Un objet mal vu", "unique", 1,
    "Perception déformée d’un objet réellement présent : quel mot ?",
    ["Illusion"],
    ["Objet présent", "Pénombre, confusion"],
    "Phénomène",
    "L’hallucination, elle, se passe d’objet.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Illusion", "Hallucination", "Interprétation", "Intuition")))
C(Carte("v71-351-21", "351-08", "signes", "Une oreille ailleurs", "unique", 2,
    "Regard qui se détourne, réponses à un interlocuteur invisible, écouteurs permanents : que suspecter ?",
    ["Hallucinations auditives"],
    ["Attitude d’écoute", "Musique forte pour les couvrir"],
    "Symptôme",
    "Le patient n’en parle pas toujours spontanément.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Hallucinations auditives", "Surdité de perception", "Mutisme", "Trouble de l’attention")))
C(Carte("v71-351-22", "351-08", "signes", "Des bêtes sur le mur", "unique", 1,
    "Hospitalisé depuis trois jours, il chasse des insectes de son drap, sueurs : quel diagnostic ?",
    ["Delirium tremens"],
    ["Sevrage alcoolique", "Onirisme vécu et agi"],
    "Diagnostic",
    "Le sevrage d’alcool date de deux à trois jours.",
    ("Collège national des universitaires de psychiatrie · Référentiel, item 351", "https://www.asso-aesp.fr"), saisie=unique("+Delirium tremens", "Schizophrénie", "Démence à corps de Lewy", "Bouffée délirante")))
C(Carte("v71-351-23", "351-03", "biologie", "Un flacon d’urine avant tout", "unique", 1,
    "20 ans, idées de persécution après une soirée : que chercher dans les urines ?",
    ["Toxiques"],
    ["Cannabis, amphétamines, cocaïne", "Imagerie cérébrale à discuter"],
    "Recherche",
    "Cannabis et stimulants sont les plus en cause.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Toxiques", "Protéines", "Sucre", "Germes")))
C(Carte("v71-351-24", "351-03", "sante-publique", "Une rechute qui change de nom", "unique", 2,
    "Cent bouffées délirantes : combien deviennent une schizophrénie, en proportion ?",
    ["Un tiers"],
    ["Un autre groupe sans récidive", "Trouble bipolaire également possible"],
    "Proportion",
    "Un autre groupe ne rechute pas, un autre devient bipolaire.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Un tiers", "Un vingtième", "Un centième", "La quasi-totalité")))
C(Carte("v71-351-25", "351-03", "mecanismes", "Le facteur le surveille", "unique", 2,
    "Voisin qui ferme ses volets, « un signal contre moi » : quel mécanisme délirant ?",
    ["Interprétation"],
    ["Perception exacte, sens faux", "Fréquente dans la paranoïa"],
    "Mécanisme",
    "La perception est exacte, le jugement est faux.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Interprétation", "Hallucination", "Imagination", "Automatisme mental")))
C(Carte("v71-351-26", "351-03", "prises-en-charge", "Ne pas arrêter trop tôt", "unique", 2,
    "Voix disparues depuis un mois sous aripiprazole, tout premier épisode : combien de temps continuer ?",
    ["1 à 2 ans"],
    ["Rechute fréquente si arrêt précoce", "Décroissance progressive"],
    "Durée",
    "L’arrêt se fait ensuite par paliers.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+1 à 2 ans", "1 à 2 semaines", "1 à 2 mois", "10 à 15 ans")))
C(Carte("v71-351-27", "351-03", "prises-en-charge", "Le retour à la vie d’avant", "unique", 1,
    "Trouble psychotique bref : comment vit le patient une fois l’épisode terminé ?",
    ["Retour au fonctionnement antérieur"],
    ["Moins d’un mois", "Surveillance prolongée malgré tout"],
    "Évolution",
    "Le suivi se prolonge malgré la guérison.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+Retour au fonctionnement antérieur", "Déficit cognitif définitif", "Symptômes négatifs durables", "Délire enkysté à vie")))
C(Carte("v71-351-28", "351-03", "seuils", "Moins qu’un mois", "unique", 2,
    "Délire soudain, puis guérison : quelle durée totale reste compatible avec un trouble psychotique bref ?",
    ["1 jour à 1 mois"],
    ["Schizophréniforme au-delà", "Guérison complète exigée"],
    "Durée",
    "Au-delà, on parle de trouble schizophréniforme.",
    ("American Psychiatric Association · DSM-5-TR, 2022", "https://doi.org/10.1176/appi.books.9780890425787"), saisie=unique("+1 jour à 1 mois", "De 1 à 6 mois", "Plus de 6 mois", "De 1 à 6 heures")))
C(Carte("v71-351-29", "351-06", "biologie", "Avant le calmant, une aiguille au poignet", "unique", 1,
    "BPCO agressif puis somnolent : quel prélèvement avant toute benzodiazépine ?",
    ["Gaz du sang artériel"],
    ["PaCO2 et pH", "Sédatif contre-indiqué si élevé"],
    "Prélèvement",
    "Une PaCO2 haute contre-indique le sédatif.",
    ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org"), saisie=unique("+Gaz du sang artériel", "Alcoolémie seule", "Troponine", "Bandelette urinaire")))
C(Carte("v71-351-30", "351-06", "maladies", "Trop d’oxygène, trop calme", "unique", 1,
    "BPCO sous 10 L/min d’oxygène, sueurs, astérixis, propos incohérents : quel diagnostic ?",
    ["Encéphalopathie hypercapnique"],
    ["Ventilation non invasive", "Débit à réduire"],
    "Diagnostic",
    "On réduit le débit et on discute la VNI.",
    ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org"), saisie=unique("+Encéphalopathie hypercapnique", "Delirium tremens", "Accès maniaque", "Hypoglycémie")))
C(Carte("v71-351-31", "351-06", "prises-en-charge", "Où se placer", "unique", 1,
    "Entretien aux urgences avec un malade menaçant : quel cadre choisir ?",
    ["Pièce calme, porte accessible"],
    ["Objets dangereux retirés", "Collègues prévenus"],
    "Cadre",
    "On retire les objets dangereux et on prévient l’équipe.",
    ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org"), saisie=unique("+Pièce calme, porte accessible", "Couloir bondé", "Bureau fermé à clé", "Local sombre sans issue")))
C(Carte("v71-351-32", "351-06", "medicaments", "L’injection de dernier recours", "unique", 2,
    "Agitation psychotique, comprimé refusé, contention discutée : quel antipsychotique sédatif injecter ?",
    ["Loxapine"],
    ["50 à 100 mg", "Voie musculaire"],
    "Molécule",
    "On en donne 50 à 100 mg dans le muscle.",
    ("SFMU · Agitation en urgence (petit enfant excepté), conférence de consensus 2002", "https://www.sfmu.org"), saisie=unique("+Loxapine", "Aripiprazole retard", "Clozapine", "Lithium")))
