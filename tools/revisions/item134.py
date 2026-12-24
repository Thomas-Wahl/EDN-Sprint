"""Item 134 · Bases neurophysiologiques et mécanismes d’une douleur aiguë et chronique."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CED = ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org")
IASP = ("IASP 2020 · Raja SN et al. The revised IASP definition of pain. Pain 2020;161:1976-82", "https://doi.org/10.1097/j.pain.0000000000001939")
HAS = ("HAS · Douleur chronique : reconnaître le syndrome douloureux chronique, l’évaluer et orienter le patient (2008)", "https://www.has-sante.fr")

LOT = Lot(items=[134], theme={134: "neuro"}, icone={134: "brain"}, etiquette={134: "Douleur"})
C = LOT.cartes.append

C(Carte("dlr-definition", "134-01", "maladies", "Définition de la douleur", "truefalse", 1,
    "Définition de la douleur : vrai ou faux ?",
    ["Expérience sensorielle et émotionnelle désagréable"],
    ["Émotionnelle", "Lésion potentielle"],
    "Définition",
    "La douleur est « une expérience sensorielle et émotionnelle désagréable associée à, ou ressemblant à celle associée à, une lésion tissulaire réelle ou potentielle » (IASP 2020, définition reprise par l’OMS et les référentiels français ; la version de 1979 parlait d’une expérience « décrite dans des termes évoquant une telle lésion »). La douleur est toujours personnelle et subjective, influencée par des facteurs biologiques, psychologiques et sociaux. Elle ne se réduit pas à la nociception, et l’incapacité à la verbaliser n’exclut pas qu’une personne souffre.",
    IASP, saisie=vrai_faux("V Elle comporte une composante émotionnelle | Elle n’a pas de composante émotionnelle", "V Elle peut exister sans lésion tissulaire identifiée | Elle nécessite une lésion tissulaire identifiée", "V Une personne non communicante peut souffrir | Une personne non communicante ne peut pas souffrir", "F Elle se réduit à l’activation des nocicepteurs | Elle ne se réduit pas à l’activation des nocicepteurs", "F Une douleur sans lésion visible est imaginaire")))
C(Carte("dlr-neurophysio", "134-02", "mecanismes", "Bases neurophysiologiques de la douleur", "match", 2,
    "Associez chaque structure à son rôle dans la nociception.",
    ["Fibres C → douleur lente, diffuse, brûlure"],
    ["Fibres", "Contrôles"],
    "Neurophysiologie",
    "Nocicepteurs (terminaisons libres) transmettant par les fibres Aδ (myélinisées, douleur rapide, bien localisée, à type de piqûre) et C (amyéliniques, douleur lente, diffuse, à type de brûlure) vers la corne dorsale de la moelle, puis faisceau spinothalamique vers le thalamus et les cortex somesthésique (composante sensori-discriminative), insulaire, cingulaire et préfrontal (composantes émotionnelle et cognitive). Modulation : théorie du portillon (gate control, inhibition segmentaire par les fibres Aβ), contrôles inhibiteurs descendants (sérotonine, noradrénaline, opioïdes endogènes), sensibilisations périphérique et centrale.",
    CED, saisie=appariement(("Fibres Aδ", "Douleur rapide et bien localisée"), ("Fibres C", "Douleur lente à type de brûlure"), ("Faisceau spinothalamique", "Transmission vers le thalamus"), ("Contrôles inhibiteurs descendants", "Modulation par sérotonine et noradrénaline"))))
C(Carte("dlr-interrogatoire", "134-03", "signes", "Interrogatoire du patient douloureux", "multi", 1,
    "Quels éléments recueillir à l’interrogatoire d’un patient douloureux ?",
    ["Siège, type, intensité, horaire, retentissement"],
    ["Qualité de vie", "Croyances"],
    "Interrogatoire",
    "Interrogatoire : ancienneté et mode de début, circonstances, siège et irradiations (schéma), type (brûlure, décharge électrique, étau, pulsatile), intensité (échelle), horaire (mécanique ou inflammatoire), facteurs aggravants et soulageants, évolution, signes associés, retentissement (sommeil, humeur, activités, travail, vie sociale et sexuelle), traitements essayés (efficacité, effets indésirables, observance), représentations, croyances, attentes et contexte psychosocial.",
    CED, saisie=multiple("+Siège et irradiations", "+Type de douleur", "+Intensité sur une échelle", "+Retentissement sur le sommeil et l’humeur", "+Traitements déjà essayés", "Groupe sanguin")))
C(Carte("dlr-aigue-chronique", "134-04", "signes", "Douleur aiguë ou chronique", "sort", 1,
    "Classez chaque caractéristique : douleur aiguë ou douleur chronique ?",
    ["Persistance au-delà de 3 mois → chronique"],
    ["Signal d’alarme", "Maladie"],
    "Douleur aiguë et chronique",
    "Douleur aiguë : signal d’alarme utile, récente, liée à une lésion, avec réaction neurovégétative et anxiété, cédant avec le traitement de la cause et des antalgiques. Douleur chronique (HAS) : syndrome multidimensionnel persistant ou récurrent au-delà de ce qui est habituel pour la cause initiale, en particulier au-delà de 3 mois, répondant insuffisamment au traitement, avec détérioration significative et progressive des capacités fonctionnelles et relationnelles ; elle devient une maladie en soi, avec dépression fréquente, et relève d’une prise en charge pluriprofessionnelle biopsychosociale.",
    HAS, saisie=tri("Douleur aiguë", "Douleur chronique",
        a=["Signal d’alarme d’une lésion", "Réaction neurovégétative", "Cède avec le traitement de la cause"],
        b=["Persiste au-delà de 3 mois", "Retentissement fonctionnel et relationnel", "Prise en charge biopsychosociale"])))
C(Carte("dlr-epidemio", "134-05", "sante-publique", "Épidémiologie de la douleur", "truefalse", 3,
    "Épidémiologie de la douleur : vrai ou faux ?",
    ["Douleur chronique : environ 30 % des adultes"],
    ["Prévalence", "Consultation"],
    "Épidémiologie",
    "La douleur est le premier motif de consultation en médecine générale et aux urgences, et elle est fréquente à l’hôpital (douleurs postopératoires, douleurs induites par les soins). La douleur chronique concerne environ 20 à 30 % des adultes en France (lombalgies, arthrose, céphalées, douleurs neuropathiques), dont une partie avec une intensité modérée à sévère, plus souvent les femmes, les personnes âgées et les personnes en situation socio-économique défavorable ; elle est sous-traitée et coûteuse (arrêts de travail).",
    CED, saisie=vrai_faux("V La douleur est le premier motif de consultation | La douleur est un motif rare de consultation", "V La douleur chronique touche environ un adulte sur quatre", "V Les douleurs induites par les soins sont fréquentes à l’hôpital | Les douleurs induites par les soins sont rares à l’hôpital", "F La douleur chronique touche moins de 1 % des adultes", "F La douleur chronique est plus fréquente chez l’homme jeune | La douleur chronique est plus fréquente chez la femme")))
C(Carte("dlr-evaluation", "134-06", "scores", "Évaluer une douleur", "match", 1,
    "Associez chaque outil à son usage.",
    ["DN4 → dépistage d’une douleur neuropathique"],
    ["Auto-évaluation", "Hétéro-évaluation"],
    "Évaluation",
    "Auto-évaluation de l’intensité (patient communicant) : échelle visuelle analogique (EVA, 0 à 100 mm), échelle numérique (EN, 0 à 10), échelle verbale simple (EVS). Questionnaire DN4 : dépistage d’une composante neuropathique (positif si ≥ 4/10). Évaluation multidimensionnelle de la douleur chronique : questionnaire concis sur les douleurs (retentissement), échelle HAD (anxiété et dépression). Hétéro-évaluation chez la personne âgée non communicante : Algoplus (douleur aiguë, positif ≥ 2/5), Doloplus (douleur chronique, positif ≥ 5/30), ECPA.",
    CED, saisie=appariement(("Échelle numérique", "Intensité chez le patient communicant"), ("DN4", "Dépistage d’une douleur neuropathique"), ("Algoplus", "Douleur aiguë du sujet âgé non communicant"), ("Échelle HAD", "Anxiété et dépression"))))
C(Carte("dlr-nociception", "134-07", "signes", "Douleur par excès de nociception", "multi", 1,
    "Quels éléments caractérisent une douleur par excès de nociception ?",
    ["Lésion tissulaire, topographie concordante, examen neurologique normal"],
    ["Horaire", "Lésion"],
    "Douleur par excès de nociception",
    "Douleur nociceptive : liée à une stimulation excessive des nocicepteurs par une lésion tissulaire (traumatisme, inflammation, ischémie, distension). Arguments : lésion identifiée, topographie non neurologique concordante avec la lésion, rythme mécanique (aggravée par le mouvement) ou inflammatoire (nocturne, raideur matinale), examen neurologique normal, réponse aux antalgiques usuels (paliers OMS, AINS). Les douleurs viscérales sont mal localisées, parfois projetées (douleur de l’épaule dans une atteinte diaphragmatique).",
    CED, saisie=multiple("+Lésion tissulaire identifiée", "+Examen neurologique normal", "+Rythme mécanique ou inflammatoire", "+Réponse aux antalgiques usuels", "Allodynie dans un territoire nerveux", "Décharges électriques dans un territoire nerveux")))
C(Carte("dlr-neuropathique", "134-08", "signes", "Douleur neuropathique", "multi", 1,
    "Quels éléments orientent vers une douleur neuropathique ?",
    ["Brûlure, décharges, allodynie, territoire neurologique"],
    ["DN4", "Stimulus non douloureux"],
    "Douleur neuropathique",
    "Douleur neuropathique : conséquence d’une lésion ou d’une maladie du système nerveux somatosensoriel (neuropathie diabétique, zona, radiculopathie, lésion médullaire, AVC). Arguments : douleurs à type de brûlure, décharges électriques, froid douloureux, associées à des paresthésies (fourmillements, picotements), dans un territoire neurologique systématisé avec déficit sensitif (hypoesthésie), allodynie (douleur au frottement), DN4 ≥ 4/10. Traitement : gabapentinoïdes, antidépresseurs tricycliques ou IRSNA (duloxétine), topiques (lidocaïne, capsaïcine) ; les antalgiques usuels sont peu efficaces.",
    CED, saisie=multiple("+Douleur à type de brûlure", "+Décharges électriques", "+Allodynie au frottement", "+Hypoesthésie dans le territoire douloureux", "Douleur cédant au paracétamol", "Douleur purement mécanique articulaire")))
C(Carte("dlr-cancer", "134-09", "maladies", "Douleur du cancer", "truefalse", 2,
    "Douleur du cancer : vrai ou faux ?",
    ["Souvent mixte, accès paroxystiques fréquents"],
    ["Mixte", "Accès douloureux"],
    "Douleur du cancer",
    "La douleur du cancer est fréquente (plus de la moitié des patients, davantage aux stades avancés), souvent mixte (nociceptive et neuropathique), liée à la tumeur (envahissement osseux, nerveux, viscéral), aux traitements (chirurgie, chimiothérapie neurotoxique, radiothérapie) ou aux soins et examens. Elle associe une douleur de fond et des accès douloureux paroxystiques (spontanés ou provoqués). Elle impose une évaluation régulière, pluridimensionnelle (souffrance globale, psychique, sociale, spirituelle), et une adaptation rapide du traitement.",
    CED, saisie=vrai_faux("V Elle est souvent mixte, nociceptive et neuropathique | Elle est rarement neuropathique", "V Des accès douloureux paroxystiques sont fréquents | Les accès douloureux paroxystiques sont exceptionnels", "V Elle peut être liée aux traitements | Elle n’est pas liée aux traitements", "F Elle est toujours purement nociceptive | Elle n’est pas toujours purement nociceptive", "F Elle ne nécessite pas d’évaluation répétée | Elle nécessite une évaluation répétée")))
C(Carte("dlr-age", "134-10", "scores", "Douleur du sujet âgé", "multi", 2,
    "Quels éléments font évoquer une douleur chez un sujet âgé non communicant ?",
    ["Changement de comportement, agitation, refus de soins"],
    ["Hétéro-évaluation", "Comportement"],
    "Douleur du sujet âgé",
    "La douleur du sujet âgé est fréquente et sous-évaluée (troubles cognitifs, troubles sensoriels, banalisation). Chez le patient communicant, les échelles d’auto-évaluation restent préférables (échelle verbale simple souvent mieux comprise). Chez le non communicant, rechercher les modifications de comportement (agitation, cris, confusion, repli, refus de soins ou de s’alimenter, mimique, protection d’une zone, perturbation du sommeil) et utiliser une hétéro-évaluation (Algoplus pour la douleur aiguë, Doloplus ou ECPA pour la chronique), répétée par l’équipe.",
    CED, saisie=multiple("+Agitation inhabituelle", "+Refus de soins", "+Mimique douloureuse", "+Protection d’une zone du corps", "Amélioration de l’appétit", "Sommeil paisible")))
C(Carte("dlr-nociplastique", "134-11", "maladies", "Douleurs nociplastiques", "multi", 2,
    "Quels éléments caractérisent une douleur nociplastique comme la fibromyalgie ?",
    ["Douleurs diffuses chroniques, sans lésion, sensibilisation centrale"],
    ["Modulation altérée", "Bilan négatif"],
    "Douleur nociplastique",
    "La douleur nociplastique (IASP 2017) résulte d’une altération de la nociception sans lésion tissulaire ni lésion du système somatosensoriel, par sensibilisation centrale. Exemples : fibromyalgie (douleurs diffuses depuis plus de 3 mois, fatigue, sommeil non réparateur, troubles cognitifs et de l’humeur ; examen et bilan biologique normaux) et syndrome de l’intestin irritable (douleurs abdominales récurrentes associées à la défécation ou à une modification du transit, critères de Rome IV). Prise en charge : explication, activité physique adaptée, approche psychocorporelle et TCC, éviter la multiplication des examens et des opioïdes.",
    CED, saisie=multiple("+Douleurs diffuses depuis plus de 3 mois", "+Examens biologiques normaux", "+Sommeil non réparateur", "+Sensibilisation centrale", "Syndrome inflammatoire biologique franc", "Lésion tissulaire visible à l’imagerie")))

# --- variantes 2026-12 ---
C(Carte("dlr-w-interro", "134-03", "signes", "Interrogatoire du patient douloureux", "single", 6,
    "Interrogatoire d’une douleur : élément évaluant son retentissement ?",
    ["Impact sur le sommeil"],
    ["Activités", "Humeur", "Qualité de vie"],
    "Retentissement",
    "Interrogatoire : siège, irradiation, type, intensité (EVA, EN), horaire, facteurs déclenchants, ancienneté, traitements essayés, retentissement (sommeil, humeur, activités, travail), représentations et attentes.",
    CED, saisie=unique("+Impact sur le sommeil", "Groupe sanguin", "Statut vaccinal", "Antécédents familiaux de diabète")))
C(Carte("dlr-w-chron", "134-04", "signes", "Douleur aiguë et chronique", "single", 6,
    "Douleur chronique : durée définissant ?",
    ["Plus de 3 mois"],
    ["Persistance", "Au-delà de la cicatrisation", "Syndrome"],
    "Seuil temporel",
    "Douleur chronique : persistante ou récurrente au-delà de 3 mois, au-delà du délai normal de cicatrisation, avec retentissement fonctionnel et psychologique ; douleur aiguë = signal d’alarme.",
    HAS, saisie=unique("+Plus de 3 mois", "Plus de 1 semaine", "Plus de 1 an", "Plus de 48 heures")))
C(Carte("dlr-w-eval", "134-06", "scores", "Évaluation de la douleur", "single", 6,
    "Douleur de l’adulte communicant : échelle d’auto-évaluation de l’intensité ?",
    ["Échelle numérique"],
    ["0 à 10", "Chiffre", "Simple"],
    "Outil",
    "Auto-évaluation : échelle numérique (0-10), EVA, échelle verbale simple. Hétéro-évaluation chez le non-communicant : Algoplus, Doloplus, ECPA. Douleur neuropathique : DN4.",
    CED, saisie=unique("+Échelle numérique", "Algoplus", "Doloplus", "Score de Glasgow-Blatchford")))
C(Carte("dlr-w-noci", "134-07", "signes", "Douleur par excès de nociception", "single", 6,
    "Douleur par excès de nociception : caractéristique ?",
    ["Topographie concordant avec la lésion"],
    ["Mécanique", "Inflammatoire", "Antalgiques classiques"],
    "Origine périphérique",
    "Douleur nociceptive : liée à une lésion tissulaire, topographie concordante, rythme mécanique ou inflammatoire, examen neurologique normal, sensible aux antalgiques classiques et AINS.",
    CED, saisie=unique("+Topographie concordant avec la lésion", "Allodynie", "Décharges électriques", "Territoire neurologique systématisé avec hypoesthésie")))
C(Carte("dlr-w-neuro", "134-08", "scores", "Douleur neuropathique", "single", 6,
    "Questionnaire de dépistage d’une douleur neuropathique ?",
    ["DN4"],
    ["4 questions", "Seuil 4/10", "Brûlures"],
    "Outil",
    "DN4 : 10 items (brûlure, froid douloureux, décharges, fourmillements, picotements, engourdissements, démangeaisons, hypoesthésie au tact et à la piqûre, allodynie) ; positif si ≥ 4/10.",
    CED, saisie=unique("+DN4", "EVA", "Algoplus", "Fagerström")))
C(Carte("dlr-w-cancer", "134-09", "signes", "Douleur du cancer", "single", 6,
    "Douleur du cancer : douleur transitoire survenant sur un fond contrôlé ?",
    ["Accès douloureux paroxystique"],
    ["Interdose", "Pic", "Brève"],
    "Type de douleur",
    "Douleur du cancer : mixte (nociceptive et neuropathique), douleur de fond et accès douloureux paroxystiques (spontanés ou provoqués) ; évaluation répétée, antalgiques par paliers, interdoses.",
    CED, saisie=unique("+Accès douloureux paroxystique", "Douleur neuropathique pure", "Douleur psychogène", "Douleur projetée d’origine viscérale")))
C(Carte("dlr-w-age", "134-10", "scores", "Douleur du sujet âgé", "single", 6,
    "Sujet âgé non communicant, douleur aiguë : échelle d’hétéro-évaluation ?",
    ["Algoplus"],
    ["Visage", "Comportement", "Rapide"],
    "Outil",
    "Sujet âgé non communicant : Algoplus (douleur aiguë, 5 items, ≥ 2 = douleur), Doloplus ou ECPA (douleur chronique). Signes : modifications du comportement, agitation, repli, plaintes.",
    CED, saisie=unique("+Algoplus", "EVA", "DN4", "Mini Mental State Examination")))
C(Carte("dlr-w-nocipl", "134-11", "maladies", "Douleur nociplastique", "single", 6,
    "Douleurs diffuses, fatigue, troubles du sommeil, examen normal : diagnostic ?",
    ["Fibromyalgie"],
    ["Sensibilisation centrale", "Chronique", "Diffuse"],
    "Douleur nociplastique",
    "Douleur nociplastique : sensibilisation centrale sans lésion tissulaire ni nerveuse ; fibromyalgie, SII, céphalées de tension ; activité physique adaptée, TCC, éducation.",
    CED, saisie=unique("+Fibromyalgie", "Polyarthrite rhumatoïde", "Pseudopolyarthrite rhizomélique", "Polymyosite")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("dlr-g-neu1", "134-08", "scores", "DN4 : seuil", "single", 5,
    "Questionnaire DN4 : score évocateur de douleur neuropathique ?",
    ["≥ 4/10"],
    ["Brûlure", "Allodynie"],
    "Dépistage",
    "Douleur neuropathique : liée à une lésion ou une maladie du système nerveux somatosensoriel ; brûlure, décharges électriques, allodynie, dans un territoire neurologique systématisé avec déficit sensitif. DN4 (10 items) évocateur si ≥ 4/10.",
    CED, saisie=unique("+≥ 4/10", "≥ 7/10", "≥ 2/10", "≥ 9/10")))
C(Carte("dlr-g-noc1", "134-11", "maladies", "Douleur nociplastique : définition", "single", 5,
    "Douleur nociplastique : mécanisme ?",
    ["Altération de la nociception sans lésion"],
    ["Fibromyalgie", "Côlon irritable"],
    "Définition",
    "La douleur nociplastique résulte d’une altération de la nociception sans lésion tissulaire ni lésion du système somatosensoriel : fibromyalgie, syndrome de l’intestin irritable (douleurs abdominales récurrentes associées à la défécation).",
    IASP, saisie=unique("+Altération de la nociception sans lésion", "Lésion d’un nerf périphérique", "Inflammation tissulaire", "Trouble somatoforme simulé par le patient")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("dlr-f-ev1", "134-06", "scores", "Douleur chronique : multidimensionnelle", "single", 6,
    "Douleur chronique : outil d’évaluation multidimensionnelle du retentissement ?",
    ["Questionnaire concis sur les douleurs"],
    ["Retentissement", "Dimensions"],
    "Outil",
    "Évaluation de la douleur : auto-évaluation de l’intensité (EVA, échelle numérique, échelle verbale simple), DN4 pour la douleur neuropathique, évaluation multidimensionnelle de la douleur chronique (QCD ou Brief Pain Inventory, HAD pour anxiété-dépression), hétéro-évaluation chez la personne âgée non communicante (Algoplus, Doloplus).",
    HAS, saisie=unique("+Questionnaire concis sur les douleurs", "DN4", "Algoplus", "EVA")))
C(Carte("dlr-f-age1", "134-10", "scores", "Sujet âgé communicant : échelle", "single", 5,
    "Sujet âgé communicant avec troubles cognitifs légers : échelle souvent la mieux comprise ?",
    ["Échelle verbale simple"],
    ["Mots", "Auto-évaluation"],
    "Échelle",
    "La douleur du sujet âgé est fréquente et sous-évaluée ; les échelles d’auto-évaluation restent préférables tant que le patient communique (échelle verbale simple souvent mieux comprise que l’EVA) ; hétéro-évaluation (Algoplus, Doloplus) si non communicant.",
    HAS, saisie=unique("+Échelle verbale simple", "Algoplus", "Doloplus", "DN4")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("dlr-b-noc1", "134-07", "signes", "Douleur nociceptive", "single", 4,
    "Douleur mécanique aggravée par le mouvement : mécanisme ?",
    ["Excès de nociception"],
    ["Lésion tissulaire", "Antalgiques classiques"],
    "Mécanisme",
    "La douleur par excès de nociception est liée à une lésion tissulaire : mécanique (aggravée par le mouvement) ou inflammatoire (raideur matinale, réveils nocturnes) ; elle répond aux antalgiques classiques.",
    CED, saisie=unique("+Excès de nociception", "Neuropathique", "Nociplastique", "Neuropathique périphérique")))
C(Carte("dlr-b-noc2", "134-07", "signes", "Douleur viscérale", "single", 5,
    "Douleur viscérale : caractère sémiologique ?",
    ["Mal localisée, projetée"],
    ["Épaule", "Diaphragme"],
    "Sémiologie",
    "Les douleurs viscérales sont mal localisées et souvent projetées : douleur de l’épaule dans une atteinte diaphragmatique, du bras gauche dans l’ischémie myocardique.",
    CED, saisie=unique("+Mal localisée, projetée", "Brûlure avec allodynie au frottement", "Strictement limitée à un dermatome", "Insensible aux antalgiques")))
C(Carte("dlr-b-noc3", "134-07", "signes", "Douleur inflammatoire", "single", 4,
    "Douleur nociceptive avec raideur matinale prolongée : type ?",
    ["Inflammatoire"],
    ["Réveils nocturnes", "Dérouillage"],
    "Horaire",
    "Douleur nociceptive inflammatoire : réveils nocturnes, raideur matinale prolongée ; mécanique : aggravée par l’effort, calmée par le repos.",
    CED, saisie=unique("+Inflammatoire", "Mécanique", "Neuropathique", "Projetée sur un dermatome")))
C(Carte("dlr-b-chr2", "134-04", "signes", "Syndrome douloureux chronique", "truefalse", 5,
    "Douleur chronique (HAS) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["HAS 2008", "Retentissement"],
    "Critères",
    "HAS 2008 : syndrome multidimensionnel, quelle que soit sa topographie ou son intensité, persistant ou récurrent au-delà de ce qui est habituel pour la cause initiale, répondant insuffisamment au traitement, avec détérioration significative et progressive des capacités fonctionnelles et relationnelles.",
    HAS, saisie=vrai_faux("V Elle répond insuffisamment au traitement | Elle répond bien au traitement initial", "V Elle dépasse le délai normal de cicatrisation | Elle cesse avant le délai normal de cicatrisation", "V C’est un syndrome multidimensionnel | C’est un symptôme purement sensoriel", "V Elle détériore les capacités fonctionnelles | Elle laisse intactes les capacités fonctionnelles")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("dlr-n-can1", "134-09", "signes", "Douleur du cancer", "single", 4,
    "Douleur cancéreuse : composantes à distinguer ?",
    ["Fond et accès"],
    ["Paroxysmes", "Évaluation"],
    "Profil",
    "La douleur du cancer, plus fréquente aux stades avancés, associe une douleur de fond et des accès douloureux paroxystiques ; elle impose une évaluation régulière et une adaptation rapide du traitement.",
    CED, saisie=unique("+Fond et accès", "Aiguë et procédurale", "Nociceptive et psychogène", "Diurne et nocturne")))
C(Carte("dlr-n-can2", "134-09", "etiologies", "Mécanismes de la douleur cancéreuse", "multiple", 4,
    "Douleur du cancer : causes possibles ?",
    ["Envahissement osseux", "Compression nerveuse", "Chimiothérapie neurotoxique", "Radiothérapie"],
    ["Tumeur", "Traitement"],
    "Causes",
    "Causes : liées à la tumeur (envahissement osseux, compression nerveuse, viscérale) ou aux traitements (chimiothérapie neurotoxique, radiothérapie, chirurgie), ou intercurrentes.",
    CED, saisie=multiple("+Envahissement osseux", "+Compression nerveuse", "+Chimiothérapie neurotoxique", "+Radiothérapie", "Anémie modérée", "Hypokaliémie")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("dlr-o-def1", "134-01", "methodologie", "Définition de la douleur (IASP 2020)", "truefalse", 3,
    "Douleur selon l’IASP 2020 : vrai ou faux ?",
    ["Évaluer"],
    ["Expérience", "Lésion tissulaire"],
    "Définition",
    "IASP 2020, reprise par l’OMS : expérience sensorielle et émotionnelle désagréable associée, ou ressemblant à celle associée, à une lésion tissulaire réelle ou potentielle. Elle est influencée par des facteurs biologiques, psychologiques et sociaux, et l’incapacité à la verbaliser n’exclut pas qu’une personne souffre.",
    IASP, saisie=vrai_faux("V Expérience sensorielle et émotionnelle | Expérience sensorielle pure", "V Possible sans lésion tissulaire identifiée | Lésion tissulaire indispensable", "V Possible sans capacité de verbaliser | Verbalisation indispensable")))
C(Carte("dlr-o-def2", "134-01", "methodologie", "Évolution de la définition de la douleur", "unique", 4,
    "IASP 2020 : apport par rapport à 1979 ?",
    ["Douleur même sans verbalisation"],
    ["Révision", "Nourrisson"],
    "Révision",
    "La version de 1979 parlait d’une expérience « décrite dans des termes évoquant une telle lésion » ; la version 2020 retire la référence à la description verbale : l’incapacité à communiquer (nourrisson, démence) n’exclut pas la douleur.",
    IASP, saisie=unique("+Douleur même sans verbalisation", "Lésion visible exigée", "Douleur limitée à l’adulte", "Composante émotionnelle retirée")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("dlr-a-neu1", "134-02", "mecanismes", "Voies de la douleur", "order", 3,
    "Message douloureux : trajet ?",
    ["Terminaisons libres", "Corne dorsale de la moelle", "Thalamus", "Cortex somesthésique"],
    ["Nociception", "Neurone"],
    "Neurophysiologie",
    "Les nocicepteurs (terminaisons libres, fibres Aδ et C) projettent vers la corne dorsale de la moelle, puis par le faisceau spinothalamique vers le thalamus et les cortex somesthésique (composante sensori-discriminative), insulaire et cingulaire (composantes émotionnelle et cognitive).",
    IASP, saisie=ordre("Terminaisons libres", "Corne dorsale de la moelle", "Thalamus", "Cortex somesthésique")))
C(Carte("dlr-a-neu2", "134-02", "mecanismes", "Théorie du portillon", "unique", 3,
    "Théorie du portillon : principe ?",
    ["Fibres tactiles inhibant le message"],
    ["Melzack", "Moelle"],
    "Contrôle",
    "Théorie du portillon (Melzack et Wall) : l’activation des fibres tactiles de gros calibre (Aβ) inhibe, dans la corne dorsale, la transmission des messages nociceptifs ; base de la neurostimulation transcutanée.",
    IASP, saisie=unique("+Fibres tactiles inhibant le message", "Sécrétion d’histamine", "Blocage des canaux calciques spinaux", "Lésion du thalamus")))
C(Carte("dlr-a-neu3", "134-02", "mecanismes", "Composantes de la douleur", "multiple", 3,
    "Douleur : composantes ?",
    ["Sensori-discriminative", "Émotionnelle", "Cognitive"],
    ["Cortex", "Vécu"],
    "Composantes",
    "La douleur a des composantes sensori-discriminative (cortex somesthésique), émotionnelle (insula, cingulaire), cognitive et comportementale.",
    IASP, saisie=multiple("+Sensori-discriminative", "+Émotionnelle", "+Cognitive", "Endocrinienne exclusive", "Digestive")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("dlr-n2-neu1", "134-08", "signes", "Douleur neuropathique : définition", "truefalse", 3,
    "Reconnaître une douleur neuropathique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Douleur", "Nerf"],
    "Définition",
    "Douleur conséquence directe d’une lésion ou d’une maladie du système nerveux somatosensoriel (neuropathie diabétique, zona, lésion médullaire), dans un territoire neurologique systématisé avec déficit sensitif ; les antalgiques usuels sont peu efficaces.",
    IASP, saisie=vrai_faux("V Territoire systématisé | Territoire diffus sans topographie", "V Déficit sensitif associé | Sensibilité normale par définition", "V Antalgiques usuels peu efficaces | Paracétamol très efficace")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("dlr-q2-int1", "134-03", "signes", "Interrogatoire du patient douloureux", "multiple", 2,
    "Interrogatoire d’un patient douloureux : éléments à recueillir ?",
    ["Mode de début", "Facteurs aggravants", "Retentissement", "Traitements antérieurs"],
    ["Douleur", "Interrogatoire"],
    "Interrogatoire",
    "Mode de début, siège et irradiations, type (décharge électrique, brûlure…), intensité (échelle), facteurs déclenchants et aggravants, horaire, retentissement (sommeil, humeur, activité), traitements antérieurs (efficacité, effets indésirables), contexte psychosocial.",
    HAS, saisie=multiple("+Mode de début", "+Facteurs aggravants", "+Retentissement", "+Traitements antérieurs", "Groupe sanguin", "Statut vaccinal")))
C(Carte("dlr-q2-age1", "134-10", "scores", "Douleur du sujet âgé", "truefalse", 3,
    "Évaluer la douleur du sujet âgé : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Âge", "Évaluation"],
    "Sujet âgé",
    "La douleur du sujet âgé est fréquente et sous-évaluée. Les échelles d’auto-évaluation restent préférables tant que le patient communique (EVS souvent mieux comprise). Si troubles cognitifs ou de communication : hétéro-évaluation (Algoplus en aigu, Doloplus en chronique) et recherche des modifications de comportement.",
    HAS, saisie=vrai_faux("V Autoévaluation tant qu’il communique | Hétéroévaluation dès 75 ans", "V Algoplus en aigu | Algoplus réservé au nouveau-né", "V Changement de comportement : piste | Changement de comportement : sans lien")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("dlr-r2-sii1", "134-11", "signes", "Intestin irritable : critères", "truefalse", 3,
    "Syndrome de l’intestin irritable (Rome IV) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ventre", "Transit"],
    "Trouble fonctionnel",
    "Critères de Rome IV : douleurs abdominales récurrentes au moins 1 jour par semaine pendant 3 mois, associées à la défécation ou à un changement de fréquence ou de consistance des selles, début ≥ 6 mois. Éviter la multiplication des examens en l’absence de signe d’alarme ; activité physique adaptée.",
    CED, saisie=vrai_faux("V Douleur liée à la défécation | Douleur sans lien avec le transit", "V Au moins 1 jour par semaine | Au moins 1 jour par an", "V Examens limités sans signe d’alarme | Coloscopie à chaque consultation")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("dlr-u2-ech1", "134-06", "scores", "Échelles de douleur de l’adulte", "match", 2,
    "Associer chaque outil d’évaluation de la douleur à son usage.",
    ["Appariement"],
    ["Mesure", "Intensité"],
    "Outils",
    "Auto-évaluation de l’intensité : échelle visuelle analogique, échelle numérique, échelle verbale simple. Hétéro-évaluation chez la personne âgée non communicante : Algoplus (aiguë), Doloplus (chronique). Douleur neuropathique : DN4, positif si ≥ 4/10. Retentissement émotionnel : HAD.",
    CED, saisie=appariement(("Échelle visuelle analogique", "Auto-évaluation"), ("Algoplus", "Sujet âgé non communicant"), ("DN4", "Douleur neuropathique"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("dlr-w2-noc1", "134-07", "signes", "Douleur par excès de nociception", "truefalse", 2,
    "Douleur par excès de nociception : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lésion", "Nocicepteurs"],
    "Mécanique ou inflammatoire",
    "Douleur nociceptive : liée à une lésion tissulaire, rythme mécanique (aggravée par le mouvement, calmée par le repos) ou inflammatoire (réveils nocturnes, raideur matinale prolongée), topographie non neurologique, possible douleur projetée (douleur de l’épaule dans une atteinte diaphragmatique, du bras gauche dans l’ischémie myocardique). Sensible aux antalgiques classiques.",
    CED, saisie=vrai_faux("V Sensible aux antalgiques classiques | Résistante aux antalgiques classiques", "V Inflammatoire : réveils nocturnes | Inflammatoire : soulagée la nuit", "V Projetée possible à distance | Topographie neurologique systématisée")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("dlr-a3-sii1", "134-11", "maladies", "Syndrome de l’intestin irritable : critères", "unique", 2,
    "Intestin irritable (Rome IV) : symptôme central ?",
    ["Douleur liée à la défécation"],
    ["Fonctionnel", "Ventre"],
    "Critère",
    "Douleurs nociplastiques : fibromyalgie, syndrome de l’intestin irritable (critères de Rome IV : douleurs abdominales récurrentes associées à la défécation ou à un changement de fréquence ou d’aspect des selles, début ≥ 6 mois) ; éviter la multiplication des examens en l’absence de signe d’alarme ; activité physique adaptée.",
    CED, saisie=unique("+Douleur liée à la défécation", "Rectorragies répétées", "Amaigrissement progressif", "Diarrhée nocturne réveillant")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("dlr-b3-int1", "134-03", "signes", "Douleur : interrogatoire", "multiple", 2,
    "Patient douloureux : éléments d’interrogatoire ?",
    ["Effets indésirables des traitements", "Contexte psychosocial", "Rythme de la douleur"],
    ["Antalgie", "Évaluation"],
    "Interrogatoire",
    "Interrogatoire : siège, irradiation, type (brûlure, décharge électrique), intensité (échelles), mode de début, circonstances, rythme, facteurs aggravants et soulageants, retentissement (sommeil, activités, humeur), traitements reçus avec efficacité et effets indésirables, contexte psychosocial.",
    HAS, saisie=multiple("+Effets indésirables des traitements", "+Contexte psychosocial", "+Rythme de la douleur", "Groupe sanguin", "Vaccinations")))
C(Carte("dlr-b3-neu1", "134-08", "maladies", "Douleur neuropathique : définition", "unique", 2,
    "Douleur neuropathique : définition (IASP) ?",
    ["Lésion du système somatosensoriel"],
    ["Douleur", "Nerf"],
    "Définition",
    "Douleur neuropathique : douleur conséquence directe d’une lésion ou d’une maladie du système nerveux somatosensoriel (neuropathie diabétique, zona, lésion médullaire, AVC) ; brûlure, décharges, allodynie ; DN4 ≥ 4/10 ; traitement : antidépresseurs tricycliques, IRSNA, gabapentinoïdes.",
    IASP, saisie=unique("+Lésion du système somatosensoriel", "Excès de nociception tissulaire", "Douleur sans lésion identifiable", "Inflammation articulaire chronique")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("dlr-c3-age1", "134-10", "signes", "Douleur du sujet âgé : obstacles", "multiple", 2,
    "Évaluer la douleur du sujet âgé : obstacles ?",
    ["Troubles cognitifs", "Troubles sensoriels", "Troubles de la communication"],
    ["Douleur", "Gériatrie"],
    "Obstacles",
    "La douleur du sujet âgé est fréquente, sous-évaluée ; obstacles : troubles cognitifs, troubles sensoriels, troubles de la communication, croyances ; les échelles d’auto-évaluation restent préférables tant que le patient communique (échelle verbale simple) ; sinon rechercher les modifications de comportement et utiliser une hétéro-évaluation (Algoplus en aigu, Doloplus).",
    HAS, saisie=multiple("+Troubles cognitifs", "+Troubles sensoriels", "+Troubles de la communication", "Absence de douleur liée à l’âge", "Augmentation du seuil de douleur supprimant toute douleur")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("dlr-d3-acc1", "134-09", "signes", "Accès douloureux paroxystique", "multiple", 2,
    "Accès douloureux paroxystique du cancer : caractères ?",
    ["Installation rapide", "Courte durée", "Sur fond douloureux contrôlé"],
    ["Cancer", "Douleur"],
    "Caractères",
    "Douleur du cancer : souvent mixte (nociceptive et neuropathique), à composante de fond et accès douloureux paroxystiques (exacerbation transitoire, d’installation rapide, de courte durée, survenant sur une douleur de fond contrôlée, spontanée ou provoquée par un mouvement ou un soin) ; traitement des accès par fentanyl transmuqueux ou interdoses de morphine.",
    CED, saisie=multiple("+Installation rapide", "+Courte durée", "+Sur fond douloureux contrôlé", "Douleur de fond non contrôlée", "Durée de plusieurs jours")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("dlr-e3-neur1", "134-02", "mecanismes", "Nociception : fibres", "match", 2,
    "Structure nociceptive et rôle : appariez.",
    ["Appariement"],
    ["Algologie", "Nerfs"],
    "Structures",
    "Neurophysiologie de la douleur : nocicepteurs (terminaisons libres), fibres Aδ (douleur rapide, bien localisée, piqûre), fibres C (douleur lente, diffuse, brûlure), corne dorsale de la moelle (relais, théorie du portillon : les fibres tactiles Aβ inhibent le message), faisceau spinothalamique, contrôles inhibiteurs descendants ; composantes : sensori-discriminative, affective, cognitive, comportementale.",
    IASP, saisie=appariement(("Fibres Aδ", "Douleur rapide bien localisée"), ("Fibres C", "Douleur lente à type de brûlure"), ("Fibres Aβ", "Inhibition au portillon"), ("Faisceau spinothalamique", "Voie ascendante"))))

# --- couverture 2026-12 (vague 38) ---
C(Carte("dlr-f3-noci1", "134-11", "mecanismes", "Douleur nociplastique : exemples", "multiple", 2,
    "Douleurs nociplastiques : exemples ?",
    ["Fibromyalgie", "Syndrome de l’intestin irritable", "Cystite interstitielle"],
    ["Douleur", "Sensibilisation"],
    "Exemples",
    "Douleur nociplastique : douleur liée à une altération de la nociception sans lésion tissulaire ni nerveuse identifiable (sensibilisation centrale) : fibromyalgie, syndrome de l’intestin irritable (Rome IV : douleur abdominale liée à la défécation ≥ 1 jour par semaine sur 3 mois), céphalées de tension chroniques, cystite interstitielle, dysfonction temporo-mandibulaire.",
    IASP, saisie=multiple("+Fibromyalgie", "+Syndrome de l’intestin irritable", "+Cystite interstitielle", "Névralgie post-zostérienne", "Fracture du col fémoral")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("dlr-g3-ev1", "134-03", "scores", "Douleur : échelles d’auto-évaluation", "match", 2,
    "Échelle de la douleur et caractéristique : appariez.",
    ["Appariement"],
    ["Douleur", "Échelles"],
    "Échelles",
    "Évaluation de la douleur : auto-évaluation : EVA (réglette 0-100 mm), EN (0-10), EVS (verbale simple) ; hétéro-évaluation : Algoplus et Doloplus (sujet âgé non communicant), EVENDOL (enfant < 7 ans), BPS (patient intubé) ; DN4 : douleur neuropathique.",
    IASP, saisie=appariement(("EVA", "Réglette visuelle"), ("Algoplus", "Sujet âgé non communicant"), ("EVENDOL", "Jeune enfant"), ("DN4", "Neuropathique"))))

# --- couverture 2026-12 (vague 40) ---
C(Carte("dlr-h3-age1", "134-10", "signes", "Douleur du sujet âgé : évaluation", "truefalse", 2,
    "Évaluation de la douleur du sujet âgé : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Âge", "Douleur"],
    "Évaluation",
    "Douleur du sujet âgé : fréquente ; les échelles d’auto-évaluation restent préférables tant que le patient communique (échelle verbale simple souvent mieux comprise) ; sinon (troubles cognitifs) rechercher les modifications de comportement et utiliser une hétéro-évaluation (Algoplus pour l’aiguë, ECPA pour la chronique) ; perturbation du sommeil.",
    CED, saisie=vrai_faux("V Auto-évaluation préférable si le patient communique | Hétéro-évaluation préférable si le patient communique", "V ECPA pour la douleur chronique | ECPA pour la douleur aiguë", "F EVA mieux comprise que l’échelle verbale | Échelle verbale souvent mieux comprise")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("dlr-i3-neuro1", "134-08", "signes", "Douleur neuropathique : diagnostic", "multiple", 2,
    "Douleur neuropathique : arguments diagnostiques ?",
    ["Décharges électriques", "Fourmillements", "Topographie neurologique cohérente"],
    ["Nerf", "Douleur"],
    "Neuropathique",
    "Douleur neuropathique : conséquence directe d’une lésion ou d’une maladie du système nerveux somatosensoriel (neuropathie diabétique, radiculopathie, zona) ; descripteurs : brûlure, décharges électriques, fourmillements, picotements, allodynie ; topographie neurologique cohérente ; questionnaire DN4 ≥ 4/10 ; traitement : antidépresseurs tricycliques, gabapentinoïdes.",
    IASP, saisie=multiple("+Décharges électriques", "+Fourmillements", "+Topographie neurologique cohérente", "Douleur bien calmée par le paracétamol", "Douleur articulaire mécanique")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("dlr-m3-noc1", "134-11", "maladies", "Douleur nociplastique", "truefalse", 2,
    "Douleur nociplastique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Douleur", "Chronique"],
    "Nociplastique",
    "La douleur nociplastique résulte d’une altération de la nociception sans lésion tissulaire ni lésion du système somatosensoriel : fibromyalgie (douleurs diffuses, fatigue, troubles du sommeil), syndrome de l’intestin irritable (critères de Rome IV : douleurs abdominales récurrentes au moins 1 jour par semaine pendant 3 mois, associées à la défécation, début ≥ 6 mois), céphalées de tension chroniques ; éviter la multiplication des examens en l’absence de signe d’alarme ; activité physique adaptée, TCC.",
    IASP, saisie=vrai_faux("V Sans lésion tissulaire ni nerveuse | Avec lésion du système somatosensoriel", "V Activité physique adaptée | Repos strict prolongé", "F Multiplier les examens sans alarme | Éviter la multiplication des examens")))
C(Carte("dlr-m3-int1", "134-03", "scores", "Douleur : évaluation", "match", 2,
    "Associer chaque échelle de douleur à sa caractéristique",
    ["Appariement"],
    ["Douleur", "Échelle"],
    "Outils",
    "Interrogatoire d’un patient douloureux : mode de début, siège et irradiations, type (décharge électrique, brûlure), intensité par auto-évaluation : échelle numérique 0-10, échelle visuelle analogique (réglette 0-100 mm), échelle verbale simple ; facteurs aggravants et soulageants, retentissement, traitements reçus avec efficacité et tolérance ; hétéro-évaluation si communication impossible (Algoplus, Doloplus).",
    HAS, saisie=appariement(("Échelle visuelle analogique", "Réglette 0-100 mm"), ("Échelle numérique", "De 0 à 10"), ("Échelle verbale simple", "Mots qualificatifs"), ("Algoplus", "Hétéro-évaluation"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("dlr-n3-neu1", "134-08", "signes", "Douleur neuropathique : diagnostic", "truefalse", 2,
    "Douleur neuropathique : diagnostic, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nerf", "DN4"],
    "Diagnostic",
    "Douleur neuropathique : douleur conséquence directe d’une lésion ou d’une maladie du système nerveux somatosensoriel (neuropathie diabétique, radiculopathie, zona, AVC) ; arguments : topographie neurologique, brûlures, décharges électriques, picotements, allodynie, hypoesthésie ; questionnaire DN4 positif si ≥ 4/10 ; traitement : antidépresseurs tricycliques, IRSNA, gabapentinoïdes.",
    CED, saisie=vrai_faux("V DN4 positif si ≥ 4/10 | DN4 positif si ≥ 8/10", "V Topographie neurologique | Topographie sans systématisation", "F Paracétamol en traitement de fond efficace | Antidépresseurs tricycliques utiles")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("dlr-p3-rub1", "134-03", "signes", "Interrogatoire du douloureux : rubriques", "match", 2,
    "Douleur : relier chaque donnée recueillie à la rubrique de l’interrogatoire",
    ["Appariement"],
    ["Plainte", "Entretien"],
    "Interrogatoire",
    "Interrogatoire d’un patient douloureux : ancienneté et circonstances de survenue, siège et irradiations, type (brûlure, décharge électrique, pulsatile…), intensité (échelle numérique 0-10, hétéro-évaluation si communication impossible), horaire, facteurs aggravants ou soulageants, retentissement (sommeil, humeur, activités), traitements reçus avec efficacité et effets indésirables.",
    CED, saisie=appariement(("Début il y a 3 mois après une chute", "Histoire de la douleur"), ("Décharges électriques, brûlures", "Type de la douleur"), ("Cote à 7 sur 10", "Intensité"), ("Paracétamol peu efficace", "Traitements antérieurs"))))

# --- couverture 2026-12 (vague 53) ---
C(Carte("dlr-u3-chr1", "134-05", "seuils", "Douleur chronique : prévalence", "unique", 2,
    "Douleur chronique en France : proportion des adultes concernés ?",
    ["Environ 30 %"],
    ["Douleur", "Chronique"],
    "Prévalence",
    "Épidémiologie : la douleur est le premier motif de consultation (urgences, médecine générale) ; douleur chronique chez environ un adulte sur trois à un sur cinq selon les définitions (≈ 30 %), dont une part neuropathique ; douleurs induites par les soins fréquentes à l’hôpital.",
    HAS, saisie=unique("+Environ 30 %", "Environ 3 %", "Environ 60 %", "Moins de 1 %")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-134-01", "134-04", "signes", "Douleur", "unique", 4,
    "Rôle de la douleur aiguë par rapport à la chronique ?",
    ["Signal d’alarme"],
    ["Protectrice", "Lésion récente"],
    "Sémiologie",
    "La douleur aiguë protège et guide le diagnostic ; la chronique devient un syndrome autonome.",
    ("HAS · Douleur chronique : reconnaître le syndrome douloureux chronique, l’évaluer et orienter le patient (2008)", "https://www.has-sante.fr"), saisie=unique("+Signal d’alarme", "Maladie à part entière", "Sans utilité", "Séquelle")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-134-02", "134-06", "scores", "Douleur", "unique", 6,
    "Échelle numérique : à partir de quel score proposer un antalgique ?",
    ["Supérieur à 3"],
    ["Sur 10", "Réévaluer après la prise"],
    "Évaluation",
    "Au-delà de 6, la douleur est sévère.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+Supérieur à 3", "Supérieur à 7", "Supérieur à 0", "Supérieur à 9")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-134-03", "134-01", "mecanismes", "Douleur", "unique", 7,
    "Douleur sans lésion ni atteinte nerveuse, par sensibilisation : quel type ?",
    ["Nociplastique"],
    ["Fibromyalgie", "Troisième catégorie de l’IASP"],
    "Mécanisme",
    "Notion ajoutée en 2017.",
    ("IASP 2020 · Raja SN et al. The revised IASP definition of pain. Pain 2020;161:1976-82", "https://doi.org/10.1097/j.pain.0000000000001939"), saisie=unique("+Nociplastique", "Neuropathique", "Inflammatoire", "Projetée")))
C(Carte("v70-134-04", "134-04", "signes", "Douleur", "unique", 6,
    "Douleur aiguë : quel signe végétatif l’accompagne ?",
    ["Tachycardie"],
    ["Sueurs", "Hypertension"],
    "Sémiologie",
    "Ces signes s’effacent dans la douleur chronique.",
    ("HAS · Douleur chronique : reconnaître le syndrome douloureux chronique, l’évaluer et orienter le patient (2008)", "https://www.has-sante.fr"), saisie=unique("+Tachycardie", "Bloc auriculoventriculaire", "Hypothermie", "Pause sinusale")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-134-05", "134-06", "signes", "Douleur", "unique", 7,
    "Douleur postopératoire : quand mesurer son intensité ?",
    ["Au repos et au mouvement"],
    ["Avant puis après l’antalgique", "Comme une constante"],
    "Sémiologie",
    "Toux, marche, kinésithérapie.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+Au repos et au mouvement", "Une fois par jour", "À l’entrée seulement", "Pendant le sommeil")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-134-06", "134-09", "medicaments", "Douleur", "unique", 7,
    "Accès douloureux paroxystique du cancer : quel antalgique ?",
    ["Fentanyl transmuqueux"],
    ["Action en 10 minutes", "Fond déjà contrôlé"],
    "Traitement",
    "Au moins 60 mg de morphine orale par jour.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+Fentanyl transmuqueux", "Patch de fentanyl", "Méthadone d’emblée", "Paracétamol effervescent")))
C(Carte("v70-134-07", "134-10", "signes", "Douleur", "unique", 7,
    "Personne âgée démente : quel changement doit faire évoquer une douleur ?",
    ["Trouble récent du comportement"],
    ["Cris, refus de soins, repli", "Test antalgique"],
    "Sémiologie",
    "Globe vésical et fécalome à chercher.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+Trouble récent du comportement", "Couleur des yeux", "Mémoire ancienne", "Accent")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-134-08", "134-02", "mecanismes", "Douleur", "unique", 7,
    "Quel neurotransmetteur excitateur active les récepteurs NMDA dans la corne postérieure ?",
    ["Glutamate"],
    ["Sensibilisation centrale", "Kétamine antagoniste"],
    "Mécanisme",
    "Substance P associée.",
    ("IASP 2020 · Raja SN et al. The revised IASP definition of pain. Pain 2020;161:1976-82", "https://doi.org/10.1097/j.pain.0000000000001939"), saisie=unique("+Glutamate", "GABA", "Glycine", "Sérotonine")))
C(Carte("v71-134-01", "134-06", "scores", "Un corps dessiné, onze lignes à coter", "unique", 4,
    "Lombalgie de deux ans : quel outil mesure l’effet sur le sommeil, l’humeur et le travail ?",
    ["Questionnaire concis sur les douleurs"],
    ["Schéma corporel", "Retentissement coté de 0 à 10"],
    "Outil",
    "C’est la version française du Brief Pain Inventory.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+Questionnaire concis sur les douleurs", "Questionnaire DN4", "Échelle comportementale Algoplus", "Score de Glasgow")))
C(Carte("v71-134-02", "134-06", "seuils", "Au-dessus de trois, on agit", "unique", 2,
    "Cotation de 0 à 10 au réveil d’une opération : quel seuil pour soulager ?",
    ["Supérieur à 3"],
    ["Réévaluation après une heure", "Palier adapté"],
    "Seuil",
    "On réévalue une heure après la prise orale.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+Supérieur à 3", "Supérieur à 7", "Supérieur à 9", "Égal à 10")))
C(Carte("v71-134-03", "134-06", "scores", "Tousser, se lever, marcher", "unique", 3,
    "Lendemain d’une laparotomie : dans quelles deux conditions coter le mal ?",
    ["Au repos et au mouvement"],
    ["Kinésithérapie", "Toux"],
    "Conditions",
    "Un patient calme au lit peut souffrir en toussant.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+Au repos et au mouvement", "Au repas et au coucher", "Avant et après la visite", "Debout et assis en silence")))
C(Carte("v71-134-04", "134-09", "signes", "Le pic dans la plaine", "unique", 1,
    "Cancer soulagé par morphine LP, mais pics intenses de trente minutes : quel terme ?",
    ["Accès douloureux paroxystique"],
    ["Début en quelques minutes", "Interdose"],
    "Terme",
    "Il est prévisible ou spontané.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+Accès douloureux paroxystique", "Douleur de fin de dose", "Tolérance à la morphine", "Douleur psychogène")))
C(Carte("v71-134-05", "134-09", "signes", "Le socle et les pics", "unique", 2,
    "Traiter un cancer douloureux : quelles deux composantes séparer à l’interrogatoire ?",
    ["Fond et accès"],
    ["Deux ordonnances", "Forme LP et forme rapide"],
    "Composantes",
    "Chacune a son médicament.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+Fond et accès", "Matin et soir", "Droite et gauche", "Surface et profondeur")))
C(Carte("v71-134-06", "134-09", "medicaments", "Sous la langue", "unique", 2,
    "Pic douloureux cancéreux chez un patient à 60 mg de morphine : quel antalgique agit vite ?",
    ["Fentanyl transmuqueux"],
    ["Action en dix minutes", "Titration"],
    "Antalgique",
    "Un traitement de fond opioïde est exigé.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+Fentanyl transmuqueux", "Morphine à libération prolongée", "Patch d’opioïde", "Tramadol")))
C(Carte("v71-134-07", "134-04", "seuils", "Le calendrier de la plainte", "unique", 1,
    "Lombalgie qui traîne : à partir de quand la dire chronique ?",
    ["Plus de 3 mois"],
    ["Approche biopsychosociale", "Retentissement"],
    "Durée",
    "La prise en charge devient biopsychosociale.",
    ("HAS · Douleur chronique : reconnaître le syndrome douloureux chronique, l’évaluer et orienter le patient (2008)", "https://www.has-sante.fr"), saisie=unique("+Plus de 3 mois", "Plus de 3 jours", "Plus de 2 semaines", "Plus de 5 ans")))
C(Carte("v71-134-08", "134-04", "mecanismes", "Un détecteur de fumée", "unique", 1,
    "Retirer sa main du feu : à quoi sert ici la douleur ?",
    ["Signal d’alarme"],
    ["Utile et protectrice", "Excès de nociception"],
    "Rôle",
    "La forme chronique perd cette utilité.",
    ("HAS · Douleur chronique : reconnaître le syndrome douloureux chronique, l’évaluer et orienter le patient (2008)", "https://www.has-sante.fr"), saisie=unique("+Signal d’alarme", "Séquelle nerveuse", "Trouble de l’humeur", "Réaction allergique")))
C(Carte("v71-134-09", "134-04", "signes", "Le corps réagit", "unique", 2,
    "Fracture non calmée : que montre le scope d’un patient qui a très mal ?",
    ["Tachycardie"],
    ["Sueurs et mydriase", "Adrénaline"],
    "Signe",
    "La libération d’adrénaline l’explique.",
    ("HAS · Douleur chronique : reconnaître le syndrome douloureux chronique, l’évaluer et orienter le patient (2008)", "https://www.has-sante.fr"), saisie=unique("+Tachycardie", "Bradypnée", "Hypothermie", "Bloc de branche")))
C(Carte("v71-134-10", "134-10", "scores", "Cinq items, une minute", "unique", 1,
    "Douleur aiguë d’un résident mutique : quelle échelle en cinq items oui-non ?",
    ["Algoplus"],
    ["Traiter dès 2 sur 5", "Visage, regard, plaintes"],
    "Échelle",
    "Un score d’au moins deux fait traiter.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+Algoplus", "EVA", "EVENDOL", "DN4")))
C(Carte("v71-134-11", "134-10", "scores", "Des mots plutôt qu’un chiffre", "unique", 2,
    "Troubles cognitifs légers, chiffres mal compris : quelle échelle d’autoévaluation préférer ?",
    ["Échelle verbale simple"],
    ["Absente, faible, modérée, intense", "Mots usuels"],
    "Outil",
    "Elle propose quatre à cinq mots.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+Échelle verbale simple", "Échelle visuelle analogique", "Questionnaire de Saint-Antoine", "Échelle des visages pour enfants")))
C(Carte("v71-134-12", "134-11", "mecanismes", "Une alarme déréglée", "unique", 2,
    "Fibromyalgie ou intestin irritable : par quel mécanisme naît la douleur ?",
    ["Altération de la nociception sans lésion"],
    ["Douleur nociplastique", "IASP 2017"],
    "Mécanisme",
    "L’IASP a ajouté cette catégorie en 2017.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+Altération de la nociception sans lésion", "Compression d’une racine nerveuse", "Inflammation d’un tissu lésé", "Section d’un nerf périphérique")))
C(Carte("v71-134-13", "134-05", "sante-publique", "Presque un adulte sur trois", "unique", 1,
    "Douleur de plus de trois mois : combien de Français adultes sont touchés ?",
    ["Environ 30 %"],
    ["Enquête STOPNEP", "Femmes davantage"],
    "Proportion",
    "Les femmes sont davantage touchées.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+Environ 30 %", "Environ 5 %", "Environ 60 %", "Environ 80 %")))
C(Carte("v71-134-14", "134-08", "scores", "Quatre questions, dix points", "unique", 1,
    "Interrogatoire et examen de la peau terminés : quel DN4 oriente vers une origine neuropathique ?",
    ["≥ 4/10"],
    ["Brûlure, froid douloureux, décharges", "Examen compris"],
    "Score",
    "L’examen de la peau compte pour trois points.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+≥ 4/10", "≥ 1/10", "≥ 8/10", "≥ 9/10")))
C(Carte("v71-134-15", "134-08", "mecanismes", "Le câble est abîmé", "unique", 2,
    "Névralgie post-zostérienne ou membre fantôme : quelle atteinte est à l’origine de la douleur ?",
    ["Lésion du système somatosensoriel"],
    ["Périphérique ou centrale", "Antalgiques usuels peu efficaces"],
    "Définition",
    "L’atteinte est périphérique ou centrale.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+Lésion du système somatosensoriel", "Stimulation excessive des nocicepteurs", "Trouble de l’humeur", "Inflammation articulaire")))
C(Carte("v71-134-16", "134-01", "mecanismes", "Avoir mal sans pouvoir le dire", "unique", 2,
    "Nourrisson, dément ou comateux : qu’a reconnu la définition de la douleur de 2020 ?",
    ["Douleur même sans verbalisation"],
    ["Expérience personnelle", "Échelles comportementales"],
    "Apport",
    "Des échelles comportementales servent alors.",
    ("IASP 2020 · Raja SN et al. The revised IASP definition of pain. Pain 2020;161:1976-82", "https://doi.org/10.1097/j.pain.0000000000001939"), saisie=unique("+Douleur même sans verbalisation", "Douleur limitée aux lésions visibles", "Absence de souffrance", "Mesure par IRM obligatoire")))
C(Carte("v71-134-17", "134-01", "maladies", "Un amplificateur déréglé", "unique", 2,
    "Fibromyalgie : à quel mécanisme rattache-t-on cette douleur sans tissu lésé ?",
    ["Nociplastique"],
    ["Sensibilisation centrale", "Intestin irritable aussi"],
    "Mécanisme",
    "Le syndrome de l’intestin irritable en relève aussi.",
    ("IASP 2020 · Raja SN et al. The revised IASP definition of pain. Pain 2020;161:1976-82", "https://doi.org/10.1097/j.pain.0000000000001939"), saisie=unique("+Nociplastique", "Neuropathique", "Nociceptive", "Psychogène pure")))
C(Carte("v71-134-18", "134-07", "signes", "La carte de la douleur", "unique", 6,
    "Douleur nociceptive : que montre le schéma corporel ?",
    ["Topographie concordant avec la lésion"],
    ["Rythme mécanique ou inflammatoire", "Examen neurologique normal"],
    "Schéma",
    "Une douleur neuropathique suit un territoire nerveux.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+Topographie concordant avec la lésion", "Topographie systématisée à un nerf", "Topographie en gants et chaussettes", "Topographie étendue au corps entier")))
C(Carte("v71-134-19", "134-10", "signes", "Quand les mots manquent", "unique", 7,
    "Démence évoluée : quel indice non verbal traduit une douleur ?",
    ["Trouble récent du comportement"],
    ["ALGOPLUS", "Refus de la toilette"],
    "Indice",
    "Un antalgique d’épreuve aide parfois à conclure.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+Trouble récent du comportement", "Trouble ancien du langage", "Trouble progressif de la mémoire", "Trouble constant de l’équilibre")))
C(Carte("v71-134-20", "134-03", "signes", "Et la nuit ?", "unique", 6,
    "« Vous réveille-t-elle ? » : quel aspect de la douleur explore cette question ?",
    ["Impact sur le sommeil"],
    ["Retentissement", "Qualité de vie"],
    "Aspect",
    "Humeur, travail et loisirs complètent ce volet.",
    ("Collège des enseignants de la douleur (SFETD) · Référentiel, item 134 Douleur aiguë et chronique", "https://www.sfetd-douleur.org"), saisie=unique("+Impact sur le sommeil", "Type de mécanisme", "Siège exact", "Facteur déclenchant")))
