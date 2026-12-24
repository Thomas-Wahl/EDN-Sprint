"""Item 98 · Myasthénie."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEN = ("Collège des enseignants de neurologie · Référentiel, item 98 Myasthénie", "https://www.cen-neurologie.fr")
PNDS = ("HAS · PNDS Myasthénie autoimmune (2015)", "https://www.has-sante.fr")

LOT = Lot(items=[98], theme={98: "neuro"}, icone={98: "motor"}, etiquette={98: "Myasthénie"})
C = LOT.cartes.append

C(Carte("myas-physiopatho", "98-01", "mecanismes", "Mécanisme de la myasthénie", "single", 1,
    "Mécanisme de la myasthénie auto-immune ?",
    ["Anticorps anti-récepteurs de l’acétylcholine"],
    ["Postsynaptique", "Thymus"],
    "Bloc postsynaptique",
    "Maladie auto-immune de la jonction neuromusculaire : auto-anticorps dirigés contre les récepteurs nicotiniques de l’acétylcholine de la membrane postsynaptique (85 % des formes généralisées), plus rarement contre MuSK ou LRP4. Ils bloquent et détruisent les récepteurs (activation du complément), d’où un bloc postsynaptique avec fatigabilité. Le thymus joue un rôle central : hyperplasie thymique (sujet jeune) ou thymome (10 à 15 %).",
    CEN, saisie=unique("+Anticorps anti-récepteurs de l’acétylcholine", "Anticorps anti-canaux calciques présynaptiques", "Démyélinisation des nerfs moteurs", "Dégénérescence du motoneurone")))
C(Carte("myas-diagnostic", "98-02", "signes", "Signes cliniques de myasthénie", "multi", 1,
    "Signes évocateurs d’une myasthénie ?",
    ["Fatigabilité à l’effort"],
    ["Paupière", "Variabilité"],
    "Fatigabilité",
    "Signe cardinal : faiblesse musculaire fluctuante, aggravée par l’effort et en fin de journée, améliorée par le repos (fatigabilité). Atteintes : oculaire (ptosis asymétrique et variable, diplopie), bulbaire (voix nasonnée, troubles de déglutition et de mastication), faciale, des muscles du cou et des membres (proximaux), respiratoire. Pas de troubles sensitifs, réflexes ostéotendineux conservés, pas d’amyotrophie. Tests cliniques : épreuves d’effort répétées, test du glaçon sur le ptosis.",
    CEN, saisie=multiple("+Ptosis fluctuant", "+Diplopie", "+Aggravation en fin de journée", "+Voix nasonnée", "Abolition des réflexes ostéotendineux", "Fasciculations diffuses")))
C(Carte("myas-associations", "98-03", "maladies", "Pathologies associées à la myasthénie", "multi", 2,
    "Pathologies à rechercher chez un patient myasthénique ?",
    ["Thymome"],
    ["Scanner thoracique", "Auto-immunité"],
    "Médiastin antérieur",
    "Rechercher systématiquement : une pathologie thymique (thymome dans 10 à 15 % des cas, hyperplasie thymique) par scanner thoracique ; une autre maladie auto-immune, surtout une dysthyroïdie (Basedow, Hashimoto), mais aussi lupus, polyarthrite rhumatoïde, anémie de Biermer, vitiligo. Une myasthénie peut aussi être induite par la D-pénicillamine ou les inhibiteurs de points de contrôle immunitaires.",
    PNDS, saisie=multiple("+Thymome", "+Dysthyroïdie auto-immune", "+Lupus", "Cancer bronchique à petites cellules", "Diabète de type 2")))
C(Carte("myas-formes", "98-04", "maladies", "Formes oculaires et généralisées", "truefalse", 2,
    "Vrai ou faux sur les formes de myasthénie ?",
    ["La forme oculaire peut se généraliser"],
    ["Oculaire pure", "2 ans"],
    "Généralisation",
    "Forme oculaire pure (ptosis, diplopie) : environ 15 % des myasthénies après évolution ; la majorité des formes débutent par des signes oculaires et se généralisent, le plus souvent dans les 2 premières années. Les anticorps anti-RACh sont moins souvent positifs dans la forme oculaire (environ 50 %). Forme généralisée : atteinte bulbaire, des membres, respiratoire. Myasthénie à anticorps anti-MuSK : forme bulbaire et faciale, femme jeune, réponse moindre aux anticholinestérasiques.",
    CEN, saisie=vrai_faux("V Une forme oculaire peut se généraliser", "V Les anti-RACh sont moins souvent positifs dans la forme oculaire | Les anti-RACh sont plus souvent positifs dans la forme oculaire", "F Une forme oculaire ne se généralise pas", "F La forme oculaire pure est la plus fréquente à terme | La forme généralisée est la plus fréquente à terme")))
C(Carte("myas-paraclinique", "98-05", "biologie", "Examens paracliniques de la myasthénie", "multi", 1,
    "Examens confirmant le diagnostic de myasthénie ?",
    ["Anticorps anti-RACh"],
    ["Électrophysiologie", "ENMG"],
    "Biologie et électrophysiologie",
    "Diagnostic : dosage des anticorps anti-récepteurs de l’acétylcholine (spécifiques), puis anti-MuSK et anti-LRP4 si négatifs ; électroneuromyogramme avec stimulation nerveuse répétitive à basse fréquence (3 Hz) montrant un décrément supérieur à 10 % de l’amplitude, et éventuellement fibre unique (jitter) ; test thérapeutique à la néostigmine. Bilan : scanner thoracique (thymus), TSH, bilan auto-immun, EFR.",
    CEN, saisie=multiple("+Anticorps anti-RACh", "+Décrément à la stimulation répétitive", "+Test à la néostigmine", "Biopsie musculaire", "Ponction lombaire")))
C(Carte("myas-urgence", "98-06", "complications", "Crise myasthénique", "multi", 2,
    "Signes d’alerte d’une crise myasthénique ?",
    ["Troubles de la déglutition"],
    ["Respiratoire", "Bulbaire"],
    "Bulbaire et respiratoire",
    "Crise myasthénique : aggravation rapide avec atteinte bulbaire (troubles de la déglutition avec fausses routes, encombrement, voix nasonnée) et respiratoire (dyspnée, toux inefficace, faiblesse des muscles du cou, chute de la capacité vitale). Urgence vitale imposant l’hospitalisation en réanimation, surveillance de la capacité vitale. Facteurs déclenchants : infection, médicament contre-indiqué, chirurgie, grossesse et post-partum, arrêt du traitement. Diagnostic différentiel : crise cholinergique par surdosage (fasciculations, hypersécrétion, diarrhée, myosis).",
    CEN, saisie=multiple("+Troubles de la déglutition", "+Toux inefficace", "+Faiblesse des muscles du cou", "+Dyspnée", "Hypertonie pyramidale", "Ptosis isolé")))
C(Carte("myas-medicaments", "98-07", "medicaments", "Médicaments contre-indiqués dans la myasthénie", "multi", 1,
    "Médicaments à risque d’aggraver une myasthénie ?",
    ["Aminosides"],
    ["Antibiotiques", "Cardiotropes"],
    "Liste",
    "Risques et complications graves : crise myasthénique avec détresse respiratoire, fausses routes et pneumopathie d’inhalation, crise cholinergique, complications du traitement (corticoïdes, immunosuppresseurs), thymome invasif. Médicaments contre-indiqués ou à risque (carte de myasthénique) : aminosides, fluoroquinolones, macrolides, colistine, bêtabloquants (y compris collyres), quinine et dérivés, hydroxychloroquine, magnésium IV, curares, D-pénicillamine, toxine botulique, inhibiteurs de points de contrôle immunitaires.",
    PNDS, saisie=multiple("+Aminosides", "+Fluoroquinolones", "+Bêtabloquants", "+Sulfate de magnésium IV", "Paracétamol", "Amoxicilline")))
C(Carte("myas-urgence-pec", "98-08", "prises-en-charge", "Prise en charge de la crise myasthénique", "multi", 3,
    "Traitements de la crise myasthénique ?",
    ["Immunoglobulines IV ou échanges plasmatiques"],
    ["Réanimation", "Ventilation"],
    "Immunothérapie rapide",
    "Crise myasthénique : hospitalisation en réanimation, surveillance de la capacité vitale (intubation si inférieure à 15-20 mL/kg ou troubles de déglutition sévères), arrêt de l’alimentation orale (sonde), ventilation non invasive ou intubation ; traitement rapide par immunoglobulines intraveineuses ou échanges plasmatiques ; traitement du facteur déclenchant (infection) ; arrêt des médicaments contre-indiqués ; prévention des complications de décubitus. Les anticholinestérasiques sont suspendus en cas de ventilation (encombrement).",
    PNDS, saisie=multiple("+Immunoglobulines intraveineuses", "+Échanges plasmatiques", "+Surveillance de la capacité vitale", "+Traitement du facteur déclenchant", "Aminoside en cas d’infection", "Bêtabloquant IV")))
C(Carte("myas-traitement", "98-09", "prises-en-charge", "Principes du traitement de fond", "sort", 2,
    "Traitement symptomatique ou de fond ?",
    ["Pyridostigmine : symptomatique"],
    ["Anticholinestérasique", "Thymectomie"],
    "Deux niveaux",
    "Traitement symptomatique : anticholinestérasiques (pyridostigmine, ambénonium), ajustés à la fatigabilité. Traitement de fond : corticoïdes (augmentation progressive, risque d’aggravation transitoire), immunosuppresseurs d’épargne (azathioprine, mycophénolate mofétil), rituximab (formes anti-MuSK), anticorps anti-complément ou anti-FcRn (formes réfractaires). Thymectomie : systématique en cas de thymome ; recommandée dans la forme généralisée à anti-RACh du sujet de moins de 65 ans (essai MGTX). Éducation : carte de myasthénique, liste des médicaments contre-indiqués.",
    PNDS, saisie=tri("Symptomatique", "De fond", a=["Pyridostigmine", "Ambénonium"], b=["Corticoïdes", "Azathioprine", "Thymectomie"])))

# --- variantes 2026-12 ---
C(Carte("myas-w-urg", "98-06", "complications", "Urgences de la myasthénie", "single", 6,
    "Myasthénique, troubles de déglutition et dyspnée croissants : situation ?",
    ["Crise myasthénique"],
    ["Réanimation", "Capacité vitale", "Fausses routes"],
    "Décompensation respiratoire",
    "Crise myasthénique : atteinte bulbaire (troubles de déglutition, fausses routes) et respiratoire ; surveillance de la capacité vitale, réanimation, immunoglobulines IV ou échanges plasmatiques.",
    PNDS, saisie=unique("+Crise myasthénique", "Syndrome de Guillain-Barré", "AVC du tronc", "Surdosage simple en anticholinestérasiques sans gravité")))
C(Carte("myas-w-risk", "98-07", "complications", "Risques de la myasthénie", "single", 6,
    "Myasthénie : classe d’antibiotiques contre-indiquée ?",
    ["Aminosides"],
    ["Jonction neuromusculaire", "Liste PNDS", "Aggravation"],
    "Famille anti-infectieuse",
    "Médicaments contre-indiqués : aminosides, colistine, télithromycine, quinine, curares (prudence), bêtabloquants ; prudence avec fluoroquinolones et macrolides. Risque de crise myasthénique.",
    PNDS, saisie=unique("+Aminosides", "Bêtalactamines", "Paracétamol", "Inhibiteurs de la pompe à protons au long cours")))
C(Carte("myas-w-diag", "98-02", "signes", "Diagnostic de myasthénie", "single", 6,
    "Signe clinique typique de myasthénie ?",
    ["Fatigabilité à l’effort"],
    ["Fin de journée", "Ptosis", "Diplopie"],
    "Variabilité",
    "Myasthénie : faiblesse musculaire fluctuante, aggravée par l’effort et en fin de journée, améliorée par le repos ; atteinte oculaire (ptosis, diplopie) fréquente et inaugurale ; ni trouble sensitif ni amyotrophie.",
    CEN, saisie=unique("+Fatigabilité à l’effort", "Fasciculations", "Troubles sensitifs", "Aréflexie ostéotendineuse généralisée")))
C(Carte("myas-w-para", "98-05", "biologie", "Paraclinique de la myasthénie", "single", 6,
    "Myasthénie : auto-anticorps le plus fréquemment retrouvé ?",
    ["Anti-récepteurs de l’acétylcholine"],
    ["≈ 85 %", "Sérologie", "Forme généralisée"],
    "Cible post-synaptique",
    "Anticorps anti-RACh (≈ 85 % des formes généralisées), anti-MuSK ou anti-LRP4 sinon ; ENMG : décrément à la stimulation répétitive ; scanner thoracique pour le thymus.",
    PNDS, saisie=unique("+Anti-récepteurs de l’acétylcholine", "Anti-GQ1b", "Anti-MAG", "Anticorps anti-canaux calciques présynaptiques")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("myas-g-urg1", "098-06", "medicaments", "Myasthénie : médicaments à éviter", "multi", 5,
    "Médicaments pouvant décompenser une myasthénie ?",
    ["Aminosides", "Fluoroquinolones", "Bêtabloquants"],
    ["Contre-indications", "Crise"],
    "Urgence",
    "Crise myasthénique : aggravation rapide avec atteinte bulbaire (déglutition) et respiratoire : urgence vitale en réanimation. Facteurs : infection, arrêt du traitement, médicaments (aminosides, fluoroquinolones, macrolides, bêtabloquants, magnésium, curares).",
    PNDS, saisie=multiple("+Aminosides", "+Fluoroquinolones", "+Bêtabloquants", "Paracétamol", "Amoxicilline")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("myas-f-ris1", "098-07", "medicaments", "Myasthénie : immunothérapie", "single", 6,
    "Myasthénie induite après traitement d’un cancer : classe médicamenteuse en cause ?",
    ["Inhibiteurs de points de contrôle immunitaires"],
    ["Immunothérapie", "Auto-immunité"],
    "Iatrogénie",
    "Myasthénie : risque de crise myasthénique avec détresse respiratoire et troubles de déglutition ; médicaments contre-indiqués ou à risque : aminosides, fluoroquinolones, macrolides, bêtabloquants, curares, magnésium IV ; les inhibiteurs de points de contrôle immunitaires peuvent induire une myasthénie.",
    CEN, saisie=unique("+Inhibiteurs de points de contrôle immunitaires", "Inhibiteurs de l’aromatase", "Sels de platine", "Anthracyclines")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("myas-d-diag1", "098-02", "signes", "Test du glaçon", "single", 4,
    "Ptosis amélioré par l’application de glace : diagnostic évoqué ?",
    ["Myasthénie"],
    ["Froid", "Jonction"],
    "Froid",
    "Myasthénie : faiblesse musculaire fluctuante, fatigabilité à l’effort améliorée par le repos, réflexes conservés, ni trouble sensitif ni amyotrophie. Examen : épreuves d’effort répétées, test du glaçon sur le ptosis ; confirmation par anticorps anti-RACh ou anti-MuSK et ENMG (décrément).",
    CEN, saisie=unique("+Myasthénie", "Paralysie du III", "Syndrome de Claude Bernard-Horner", "Blépharospasme")))
C(Carte("myas-d-diag2", "098-02", "signes", "Réflexes et myasthénie", "single", 5,
    "Myasthénie : état des réflexes ostéotendineux ?",
    ["Conservés"],
    ["Jonction", "Sans sensitif"],
    "Réflexes",
    "Dans la myasthénie, les réflexes ostéotendineux sont conservés, sans trouble sensitif ni amyotrophie.",
    CEN, saisie=unique("+Conservés", "Abolis", "Vifs et polycinétiques", "Inversés")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("myas-n-dia1", "098-05", "biologie", "ENMG de la myasthénie", "single", 4,
    "Myasthénie : anomalie à la stimulation répétitive ?",
    ["Décrément > 10 %"],
    ["Basse fréquence", "Amplitude"],
    "ENMG",
    "Diagnostic : anticorps anti-récepteur de l’acétylcholine, puis anti-MuSK, anti-LRP4 si négatifs ; électroneuromyogramme avec stimulation nerveuse répétitive à basse fréquence montrant un décrément supérieur à 10 % de l’amplitude, et éventuellement fibre unique (jitter) ; scanner thoracique (thymome) ; bilan auto-immun (thyroïde).",
    PNDS, saisie=unique("+Décrément > 10 %", "Incrément > 100 %", "Ralentissement de conduction", "Potentiels de fibrillation")))
C(Carte("myas-n-dia2", "098-05", "biologie", "Anticorps de la myasthénie", "order", 5,
    "Myasthénie : ordre de recherche des anticorps ?",
    ["Anti-RACh", "Anti-MuSK", "Anti-LRP4"],
    ["Séronégatif", "Séquence"],
    "Ordre",
    "On recherche d’abord les anticorps anti-récepteur de l’acétylcholine, puis anti-MuSK, puis anti-LRP4 si négatifs.",
    CEN, saisie=ordre("Anti-récepteur de l’acétylcholine", "Anti-MuSK", "Anti-LRP4")))
C(Carte("myas-n-dia3", "098-05", "imagerie", "Thymome", "single", 4,
    "Myasthénie diagnostiquée : imagerie systématique ?",
    ["Scanner thoracique"],
    ["Thymus", "Médiastin"],
    "Imagerie",
    "Un scanner thoracique recherche un thymome ou une hyperplasie thymique.",
    PNDS, saisie=unique("+Scanner thoracique", "IRM cérébrale", "Échographie abdominale", "Scintigraphie osseuse")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("myas-o-ass1", "098-03", "maladies", "Myasthénie : pathologies associées", "multiple", 4,
    "Myasthénie : pathologies associées à rechercher ?",
    ["Thymome", "Hyperplasie thymique", "Dysthyroïdie auto-immune"],
    ["Scanner thoracique", "Terrain"],
    "Associations",
    "Rechercher une pathologie thymique (scanner thoracique) : hyperplasie (sujet jeune) ou thymome (10 à 15 % des cas) ; maladies auto-immunes (thyroïdite, lupus). Myasthénie induite : D-pénicillamine, inhibiteurs de points de contrôle immunitaires.",
    PNDS, saisie=multiple("+Thymome", "+Hyperplasie thymique", "+Dysthyroïdie auto-immune", "Hernie hiatale", "Lithiase rénale")))
C(Carte("myas-o-ind1", "098-03", "medicaments", "Myasthénies induites", "multiple", 4,
    "Médicaments pouvant induire une myasthénie ?",
    ["D-pénicillamine", "Inhibiteurs de points de contrôle"],
    ["Iatrogène", "Auto-anticorps"],
    "Iatrogénie",
    "Myasthénies induites : D-pénicillamine, inhibiteurs de points de contrôle immunitaires (anti-PD-1, anti-CTLA-4), parfois associées à une myosite ou une myocardite.",
    PNDS, saisie=multiple("+D-pénicillamine", "+Inhibiteurs de points de contrôle", "Paracétamol", "Oméprazole", "Amlodipine")))
C(Carte("myas-o-urg1", "098-08", "seuils", "Crise myasthénique : intubation", "unique", 4,
    "Crise myasthénique : capacité vitale imposant l’intubation ?",
    ["< 15-20 mL/kg"],
    ["Ventilation", "Réanimation"],
    "Seuil",
    "Crise myasthénique : réanimation, surveillance de la capacité vitale ; intubation si inférieure à 15-20 mL/kg ou troubles de déglutition sévères ; arrêt de l’alimentation orale ; arrêt des médicaments contre-indiqués ; échanges plasmatiques ou IgIV ; anticholinestérasiques suspendus en cas de ventilation.",
    PNDS, saisie=unique("+< 15-20 mL/kg", "< 50 mL/kg", "< 80 mL/kg", "< 2 mL/kg")))
C(Carte("myas-o-urg2", "098-08", "prises-en-charge", "Crise myasthénique : mesures", "multiple", 4,
    "Crise myasthénique : mesures ?",
    ["Échanges plasmatiques ou IgIV", "Arrêt des médicaments contre-indiqués", "Arrêt de l’alimentation orale", "Prévention des complications de décubitus"],
    ["Réanimation", "Déglutition"],
    "Urgence",
    "Hospitalisation en réanimation, échanges plasmatiques ou immunoglobulines IV, arrêt des médicaments contre-indiqués (aminosides, bêtabloquants, magnésium…), arrêt de l’alimentation orale si troubles de déglutition, prévention des complications de décubitus ; anticholinestérasiques suspendus en cas de ventilation.",
    PNDS, saisie=multiple("+Échanges plasmatiques ou IgIV", "+Arrêt des médicaments contre-indiqués", "+Arrêt de l’alimentation orale", "+Prévention des complications de décubitus", "Aminoside probabiliste", "Thymectomie en urgence")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("myas-i-trt1", "098-09", "prises-en-charge", "Myasthénie : thymectomie", "unique", 5,
    "Myasthénie généralisée anti-RACh, {25-45} ans, sans thymome : chirurgie ?",
    ["Thymectomie"],
    ["Moins de 65 ans", "Forme généralisée"],
    "Chirurgie",
    "La thymectomie est recommandée dans la myasthénie généralisée à anti-RACh du sujet de moins de 65 ans, même sans thymome ; elle est indiquée en cas de thymome quel que soit l’âge.",
    PNDS, saisie=unique("+Thymectomie", "Splénectomie", "Chirurgie différée après 65 ans", "Thyroïdectomie")))
C(Carte("myas-i-trt2", "098-09", "medicaments", "Myasthénie : traitement", "multiple", 5,
    "Myasthénie : principes du traitement ?",
    ["Anticholinestérasiques ajustés à la fatigabilité", "Corticoïdes à dose progressive", "Liste des médicaments contre-indiqués", "Immunosuppresseur d’épargne"],
    ["Aggravation transitoire", "Anti-complément"],
    "Traitement",
    "Anticholinestérasiques (pyridostigmine) ajustés à la fatigabilité ; corticoïdes à augmentation progressive (risque d’aggravation transitoire) ; immunosuppresseurs (azathioprine) ; anticorps anti-complément ou anti-FcRn dans les formes réfractaires ; carte et liste des médicaments contre-indiqués.",
    PNDS, saisie=multiple("+Anticholinestérasiques ajustés à la fatigabilité", "+Corticoïdes à dose progressive", "+Liste des médicaments contre-indiqués", "+Immunosuppresseur d’épargne", "Corticoïdes à pleine dose d’emblée", "Aminosides en cas d’infection")))
C(Carte("myas-i-trt3", "098-09", "medicaments", "Myasthénie : corticothérapie", "unique", 5,
    "Myasthénie : pourquoi augmenter progressivement la corticothérapie ?",
    ["Risque d’aggravation transitoire"],
    ["Instauration", "Crise"],
    "Paliers",
    "Les corticoïdes peuvent entraîner une aggravation transitoire, voire une crise myasthénique, à l’introduction : augmentation progressive des doses, en milieu hospitalier dans les formes sévères.",
    PNDS, saisie=unique("+Risque d’aggravation transitoire", "Risque d’hypokaliémie franche", "Inefficacité à forte dose initiale", "Interaction avec la pyridostigmine")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("myas-l-oc1", "098-04", "signes", "Formes de myasthénie", "truefalse", 3,
    "Myasthénie oculaire : fréquence et généralisation, vrai ou faux ?",
    ["Évaluer"],
    ["Jonction", "Ptosis"],
    "Formes",
    "Forme oculaire pure (ptosis, diplopie) : environ 15 % des myasthénies après évolution ; la majorité des formes débutent par des signes oculaires et se généralisent, le plus souvent dans les 2 premières années. Forme généralisée : atteinte bulbaire, des membres, respiratoire. Myasthénie à anti-MuSK : forme bulbaire et faciale, femme jeune, réponse moindre aux anticholinestérasiques.",
    PNDS, saisie=vrai_faux("V Début oculaire le plus fréquent | Début oculaire rare", "V Généralisation surtout dans les 2 premières années | Généralisation surtout après 10 ans", "V Forme oculaire pure ≈ 15 % | Forme oculaire pure ≈ 80 %")))
C(Carte("myas-l-musk1", "098-04", "signes", "Myasthénie anti-MuSK", "multiple", 4,
    "Myasthénie à anticorps anti-MuSK : caractéristiques ?",
    ["Atteinte bulbaire et faciale", "Femme jeune", "Réponse moindre aux anticholinestérasiques"],
    ["Jonction", "Anticorps"],
    "Profil",
    "La myasthénie à anticorps anti-MuSK touche surtout la femme jeune, avec une atteinte bulbaire et faciale prédominante, une réponse moindre aux anticholinestérasiques et une bonne réponse au rituximab.",
    CEN, saisie=multiple("+Atteinte bulbaire et faciale", "+Femme jeune", "+Réponse moindre aux anticholinestérasiques", "Thymome fréquent", "Forme oculaire pure habituelle")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("myas-a-phy1", "098-01", "mecanismes", "Myasthénie : mécanisme", "truefalse", 2,
    "Physiopathologie de la myasthénie : vrai ou faux ?",
    ["Évaluer"],
    ["Jonction", "Fatigabilité"],
    "Mécanisme",
    "Maladie auto-immune de la jonction neuromusculaire : auto-anticorps dirigés contre les récepteurs nicotiniques de l’acétylcholine de la membrane postsynaptique (85 % des formes généralisées), plus rarement contre MuSK ou LRP4, d’où un bloc postsynaptique avec fatigabilité. Le thymus joue un rôle central (hyperplasie, thymome).",
    PNDS, saisie=vrai_faux("V Bloc postsynaptique | Bloc présynaptique", "V Récepteurs nicotiniques | Récepteurs muscariniques", "V Rôle central du thymus | Thymus sans rôle")))
C(Carte("myas-a-phy2", "098-01", "biologie", "Anticorps de la myasthénie", "match", 3,
    "Anticorps et fréquence : appariez.",
    ["Appariement"],
    ["Sérologie", "Généralisée"],
    "Anticorps",
    "Anticorps anti-récepteurs de l’acétylcholine : environ 85 % des formes généralisées. Anti-MuSK : forme séronégative pour les anti-RACh, plus bulbaire. Anti-LRP4 : rares.",
    PNDS, saisie=appariement(("Anti-récepteur de l’acétylcholine", "85 % des formes généralisées"), ("Anti-MuSK", "Plus rare, bulbaire"), ("Anti-LRP4", "Exceptionnels"))))
C(Carte("myas-a-phy3", "098-01", "mecanismes", "Thymus et myasthénie", "unique", 3,
    "Myasthénie : organe au rôle central ?",
    ["Thymus"],
    ["Auto-immun", "Thymome"],
    "Mécanisme",
    "Le thymus joue un rôle central (hyperplasie thymique chez le jeune, thymome chez environ 10-15 % des patients) ; une thymectomie est discutée.",
    PNDS, saisie=unique("+Thymus", "Rate", "Thyroïde", "Surrénale")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("myas-q2-cri1", "098-06", "prises-en-charge", "Crise myasthénique", "multiple", 3,
    "Myasthénie : signes de crise imposant la réanimation ?",
    ["Troubles de déglutition", "Chute de la capacité vitale", "Voix nasonnée", "Toux inefficace"],
    ["Jonction", "Respiration"],
    "Urgence",
    "Aggravation rapide avec atteinte bulbaire (troubles de déglutition, voix nasonnée, fausses routes) ou respiratoire (chute de la capacité vitale, toux inefficace) : urgence vitale en réanimation. Rechercher un facteur déclenchant (infection, médicament contre-indiqué) et une crise cholinergique par surdosage.",
    PNDS, saisie=multiple("+Troubles de déglutition", "+Chute de la capacité vitale", "+Voix nasonnée", "+Toux inefficace", "Ptosis isolé du soir", "Diplopie fluctuante isolée")))
C(Carte("myas-q2-ci1", "098-07", "medicaments", "Myasthénie : médicaments à éviter", "multiple", 3,
    "Myasthénie : médicaments contre-indiqués ou à risque ?",
    ["Aminosides", "Fluoroquinolones", "Bêtabloquants", "Magnésium IV"],
    ["Jonction", "Prescription"],
    "Contre-indications",
    "Médicaments aggravant la myasthénie (risque de crise myasthénique avec détresse respiratoire) : aminosides, fluoroquinolones, macrolides IV, colistine, bêtabloquants (y compris collyres), magnésium IV, quinine, curares (précautions), D-pénicillamine.",
    PNDS, saisie=multiple("+Aminosides", "+Fluoroquinolones", "+Bêtabloquants", "+Magnésium IV", "Paracétamol", "Amoxicilline")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("myas-u2-dg1", "098-02", "signes", "Diagnostic de myasthénie", "multiple", 2,
    "Arguments pour une myasthénie ?",
    ["Faiblesse fluctuante aggravée par l’effort", "Amélioration du ptosis au test du glaçon", "Anticorps anti-récepteurs de l’acétylcholine"],
    ["Paupière", "Jonction"],
    "Fatigabilité",
    "Myasthénie : faiblesse musculaire fluctuante, aggravée par l’effort et en fin de journée (ptosis, diplopie, troubles de déglutition), sans trouble sensitif ni amyotrophie, réflexes normaux. Épreuves d’effort répétées, test du glaçon sur le ptosis, confirmation par anticorps anti-RACh (ou anti-MuSK) et ENMG (décrément).",
    CEN, saisie=multiple("+Faiblesse fluctuante aggravée par l’effort", "+Amélioration du ptosis au test du glaçon", "+Anticorps anti-récepteurs de l’acétylcholine", "Amyotrophie précoce", "Hypoesthésie distale")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("myas-y2-ttt1", "098-09", "prises-en-charge", "Traitement de la myasthénie", "truefalse", 2,
    "Traitement de la myasthénie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Jonction", "Fatigabilité"],
    "Traitement",
    "Myasthénie : anticholinestérasiques (pyridostigmine) ; thymectomie si thymome quel que soit l’âge (et dans les formes généralisées avec anti-RACh du sujet jeune) ; corticoïdes et immunosuppresseurs (azathioprine, mycophénolate mofétil) ; anticorps anti-complément ou anti-FcRn dans les formes réfractaires ; immunoglobulines ou échanges plasmatiques en milieu hospitalier dans les formes sévères voire une crise myasthénique.",
    PNDS, saisie=vrai_faux("V Thymectomie si thymome à tout âge | Thymectomie contre-indiquée après 60 ans", "V Échanges plasmatiques en crise | Échanges plasmatiques contre-indiqués en crise", "V Anti-FcRn si réfractaire | Anti-FcRn en première intention")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("myas-b3-cris1", "098-06", "prises-en-charge", "Crise myasthénique : diagnostic différentiel", "unique", 3,
    "Myasthénique en aggravation sous fortes doses d’anticholinestérasiques : à éliminer ?",
    ["Crise cholinergique"],
    ["Myasthénie", "Faiblesse"],
    "Différentiel",
    "Crise myasthénique : aggravation rapide avec atteinte bulbaire (troubles de déglutition) et respiratoire : réanimation, immunoglobulines IV ou échanges plasmatiques ; rechercher un facteur déclenchant (infection, médicament contre-indiqué : aminosides, fluoroquinolones, bêtabloquants) ; éliminer une crise cholinergique par surdosage (fasciculations, hypersécrétion, myosis).",
    PNDS, saisie=unique("+Crise cholinergique", "Syndrome de Guillain-Barré", "Botulisme", "Hypokaliémie")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("myas-c3-crise1", "098-07", "complications", "Crise myasthénique", "multiple", 2,
    "Myasthénie : complications graves ?",
    ["Détresse respiratoire", "Fausses routes", "Pneumopathie d’inhalation"],
    ["Myasthénie", "Urgence"],
    "Gravité",
    "Myasthénie : risque de crise myasthénique avec détresse respiratoire, troubles de déglutition (fausses routes, pneumopathie d’inhalation) ; médicaments contre-indiqués ou aggravant : aminosides, fluoroquinolones, macrolides, bêtabloquants, curares, magnésium IV, inhibiteurs de checkpoint immunitaire.",
    PNDS, saisie=multiple("+Détresse respiratoire", "+Fausses routes", "+Pneumopathie d’inhalation", "Hypertension intracrânienne", "Hypercalcémie")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("myas-d3-test1", "098-02", "signes", "Myasthénie : tests cliniques", "multiple", 2,
    "Myasthénie : tests cliniques au lit du malade ?",
    ["Test du glaçon", "Épreuves d’effort répétées", "Regard prolongé vers le haut"],
    ["Fatigabilité", "Muscle"],
    "Tests",
    "Myasthénie : faiblesse fluctuante aggravée par l’effort, atteinte oculaire (ptosis, diplopie), troubles de déglutition, réflexes normaux, ni trouble sensitif ni amyotrophie ; tests cliniques : épreuves d’effort répétées (ouverture-fermeture des yeux, bras tendus), test du glaçon sur le ptosis, test de fatigabilité du regard vers le haut.",
    PNDS, saisie=multiple("+Test du glaçon", "+Épreuves d’effort répétées", "+Regard prolongé vers le haut", "Recherche du signe de Lasègue", "Réflexe cornéen")))
C(Carte("myas-d3-thym1", "098-05", "imagerie", "Myasthénie : thymus", "unique", 2,
    "Myasthénie : pourquoi un scanner thoracique ?",
    ["Rechercher un thymome"],
    ["Thymus", "Imagerie"],
    "Raison",
    "Diagnostic : anticorps anti-RACh (≈ 85 % des formes généralisées), puis anti-MuSK, anti-LRP4 ; électroneuromyogramme avec stimulation nerveuse répétitive à basse fréquence montrant un décrément supérieur à 10 % de l’amplitude, et éventuellement fibre unique ; scanner thoracique pour rechercher un thymome ou une hyperplasie thymique ; bilan auto-immun (thyroïde).",
    PNDS, saisie=unique("+Rechercher un thymome", "Rechercher une sarcoïdose", "Rechercher une fibrose pulmonaire", "Rechercher une embolie")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("myas-e3-urg1", "098-08", "prises-en-charge", "Crise myasthénique", "multiple", 2,
    "Crise myasthénique : prise en charge ?",
    ["Immunoglobulines IV", "Échanges plasmatiques", "Surveillance de la capacité vitale"],
    ["Jonction neuromusculaire", "Urgence"],
    "Prise en charge",
    "Crise myasthénique (atteinte respiratoire ou de la déglutition) : hospitalisation en réanimation, surveillance de la capacité vitale (intubation si < 15-20 mL/kg), échanges plasmatiques ou immunoglobulines IV, recherche du facteur déclenchant (infection, médicament : aminosides, fluoroquinolones, bêtabloquants, curares), arrêt des médicaments contre-indiqués.",
    PNDS, saisie=multiple("+Immunoglobulines IV", "+Échanges plasmatiques", "+Surveillance de la capacité vitale", "Aminoside pour l’infection déclenchante", "Fluoroquinolone")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("myas-g3-ach1", "098-06", "biologie", "Myasthénie : anticorps", "unique", 2,
    "Myasthénie généralisée : anticorps le plus fréquent ?",
    ["Anti-récepteurs de l’acétylcholine"],
    ["Jonction", "Auto-immunité"],
    "Anticorps",
    "Myasthénie : anticorps anti-récepteurs de l’acétylcholine (≈ 85 % des formes généralisées), anti-MuSK (formes séronégatives, bulbaires), anti-LRP4 ; ENMG : décrément à la stimulation répétitive ; scanner thoracique : thymome ; crise : réanimation, immunoglobulines ou échanges plasmatiques.",
    PNDS, saisie=unique("+Anti-récepteurs de l’acétylcholine", "Anti-MuSK", "Anti-aquaporine 4", "Anti-canaux calciques voltage-dépendants")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("myas-h3-cpl1", "098-07", "complications", "Myasthénie : complications graves", "multiple", 2,
    "Myasthénie généralisée : quelles complications graves craindre ?",
    ["Crise myasthénique avec détresse respiratoire", "Crise cholinergique", "Thymome invasif"],
    ["Muscle", "Respiration"],
    "Complications",
    "Myasthénie : crise myasthénique avec détresse respiratoire et troubles de déglutition, crise cholinergique (surdosage en anticholinestérasiques), thymome invasif, complications du traitement ; médicaments aggravants (aminosides, bêtabloquants, curares…) ; les inhibiteurs de points de contrôle immunitaires peuvent induire une myasthénie.",
    CEN, saisie=multiple("+Crise myasthénique avec détresse respiratoire", "+Crise cholinergique", "+Thymome invasif", "Hémorragie cérébrale spontanée", "Hypercalcémie")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("myas-i3-diag1", "098-02", "signes", "Myasthénie : diagnostic", "truefalse", 2,
    "Diagnostic de la myasthénie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Muscle", "Paupière"],
    "Diagnostic",
    "Myasthénie : faiblesse fluctuante à l’effort, atteinte oculaire (ptosis, diplopie), troubles de déglutition, ni trouble sensitif ni amyotrophie, réflexes normaux ; tests cliniques : fatigabilité du regard vers le haut, ouverture-fermeture des yeux ; confirmation par anticorps anti-RACh, EMG (décrément).",
    CEN, saisie=vrai_faux("V Réflexes normaux | Réflexes abolis", "V Anticorps anti-RACh | Anticorps anti-GQ1b", "F Amyotrophie précoce de règle | Ni amyotrophie ni trouble sensitif")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("myas-j3-ass1", "098-03", "maladies", "Myasthénie : pathologies associées", "multiple", 2,
    "Myasthénie découverte : maladies associées à dépister ?",
    ["Thymome", "Dysthyroïdie auto-immune", "Anémie de Biermer"],
    ["Muscle", "Thymus"],
    "Associées",
    "Rechercher systématiquement un thymome (dans 10 à 15 % des cas) par scanner thoracique, une dysthyroïdie auto-immune, d’autres maladies auto-immunes (lupus, polyarthrite rhumatoïde, anémie de Biermer) ; une myasthénie peut aussi être induite par la D-pénicillamine ou les inhibiteurs de points de contrôle immunitaires (anti-PD-1, anti-CTLA-4).",
    PNDS, saisie=multiple("+Thymome", "+Dysthyroïdie auto-immune", "+Anémie de Biermer", "Cancer de la prostate", "Diabète de type 2")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("myas-m3-urg1", "098-06", "complications", "Myasthénie : urgences", "truefalse", 2,
    "Crise myasthénique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Muscle", "Respiration"],
    "Crise",
    "Crise myasthénique : aggravation rapide avec atteinte bulbaire (troubles de déglutition) et respiratoire : urgence vitale imposant l’hospitalisation en réanimation ; rechercher un facteur déclenchant : infection, médicament contre-indiqué (aminosides, fluoroquinolones, macrolides, bêtabloquants, curares, magnésium), post-partum, chirurgie, arrêt du traitement ; éliminer une crise cholinergique par surdosage en anticholinestérasiques ; traitement : immunoglobulines IV ou échanges plasmatiques.",
    CEN, saisie=vrai_faux("V Fluoroquinolone déclenchante | Paracétamol déclenchant", "V Crise cholinergique à éliminer | Crise cholinergique sans rapport", "F Prise en charge ambulatoire | Hospitalisation en réanimation")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("myas-o3-urg1", "098-06", "complications", "Myasthénie : crise", "multiple", 2,
    "Crise myasthénique : signes d’alerte respiratoires et bulbaires ?",
    ["Troubles de déglutition", "Capacité vitale effondrée", "Toux inefficace", "Voix nasonnée"],
    ["Jonction", "Réanimation"],
    "Crise",
    "Urgence vitale imposant l’hospitalisation en réanimation : aggravation rapide avec atteinte bulbaire (troubles de déglutition, voix nasonnée, fausses routes), atteinte respiratoire (dyspnée, toux inefficace, capacité vitale basse) ; rechercher un facteur déclenchant (infection, médicament contre-indiqué : aminosides, bêtabloquants, curares, macrolides, magnésium ; arrêt du traitement) ; immunoglobulines IV ou échanges plasmatiques.",
    PNDS, saisie=multiple("+Troubles de déglutition", "+Capacité vitale effondrée", "+Toux inefficace", "+Voix nasonnée", "Ptosis isolé fluctuant", "Diplopie isolée en fin de journée")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("myas-q3-dec1", "098-06", "etiologies", "Crise myasthénique : facteurs déclenchants", "multiple", 2,
    "Crise myasthénique : facteurs déclenchants à rechercher ?",
    ["Infection", "Aminoside ou fluoroquinolone", "Arrêt du traitement", "Chirurgie récente"],
    ["Muscle", "Urgence"],
    "Déclenchants",
    "Situations d’urgence de la myasthénie : crise myasthénique (aggravation rapide avec atteinte bulbaire et respiratoire, réanimation) ; rechercher un facteur déclenchant : infection, médicament contre-indiqué (aminosides, fluoroquinolones, macrolides, bêtabloquants, magnésium IV), sous-dosage ou arrêt du traitement, chirurgie, grossesse ; diagnostic : anticorps anti-RACh, décrément à la stimulation répétitive.",
    PNDS, saisie=multiple("+Infection", "+Aminoside ou fluoroquinolone", "+Arrêt du traitement", "+Chirurgie récente", "Exposition au froid", "Repos prolongé")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("myas-ov1-emg", "098-05", "imagerie", "Myasthénie séronégative : examen clé", "unique", 3,
    "Ptosis fluctuant, anticorps anti-récepteurs de l’acétylcholine négatifs : examen diagnostique clé ?",
    ["Électromyogramme"],
    ["Stimulation répétitive", "Décrément"],
    "Séronégative",
    "Myasthénie sans anticorps anti-récepteurs de l’acétylcholine (environ 10 à 15 % des formes généralisées, davantage des formes oculaires) : électromyogramme avec stimulation nerveuse répétitive (décrément de plus de 10 % de l’amplitude), voire étude en fibre unique ; doser aussi les anticorps anti-MuSK ; le scanner thoracique recherche ensuite un thymome.",
    CEN, saisie=unique("+Électromyogramme", "IRM cérébrale", "Ponction lombaire", "Scanner thoracique")))
C(Carte("myas-ov1-ocu", "098-04", "maladies", "Ptosis et diplopie isolés", "unique", 3,
    "Ptosis et diplopie fluctuants, sans autre atteinte depuis 3 ans : forme ?",
    ["Myasthénie oculaire"],
    ["Formes pures", "Bascule"],
    "Évolution",
    "Myasthénie : environ 15 % des formes restent oculaires pures (ptosis et diplopie fluctuants, à bascule) ; la généralisation survient surtout dans les 2 premières années, rarement au-delà ; anticorps anti-récepteurs de l’acétylcholine souvent négatifs dans ces formes ; le syndrome de Lambert-Eaton est présynaptique, avec aréflexie et amélioration à l’effort.",
    CEN, saisie=unique("+Myasthénie oculaire", "Myasthénie généralisée", "Syndrome de Lambert-Eaton", "Paralysie du III")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-098-01", "098-07", "complications", "Myasthénie", "unique", 7,
    "Crise myasthénique : quelle mesure respiratoire surveiller ?",
    ["Capacité vitale"],
    ["Voix nasonnée, toux faible", "Réanimation"],
    "Complication",
    "Hypercapnie tardive.",
    ("HAS · PNDS Myasthénie autoimmune (2015)", "https://www.has-sante.fr"), saisie=unique("+Capacité vitale", "VEMS", "Débit de pointe", "DLCO")))
C(Carte("v70-098-02", "098-07", "medicaments", "Myasthénie", "unique", 7,
    "Myasthénique et curare dépolarisant ou non : quelle précaution anesthésique ?",
    ["Doses réduites, monitorage"],
    ["Sensibilité accrue", "Sugammadex"],
    "Traitement",
    "Prévenir l’anesthésiste.",
    ("HAS · PNDS Myasthénie autoimmune (2015)", "https://www.has-sante.fr"), saisie=unique("+Doses réduites, monitorage", "Doses doublées", "Aucune", "Antibiotique aminoside préventif")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-098-03", "098-04", "sante-publique", "Myasthénie", "unique", 7,
    "Forme oculaire pure : après combien de temps la généralisation devient-elle peu probable ?",
    ["2 ans"],
    ["Deux tiers se généralisent", "Anti-RACh moins fréquents"],
    "Délai",
    "Surveiller la déglutition.",
    ("Collège des enseignants de neurologie · Référentiel, item 98 Myasthénie", "https://www.cen-neurologie.fr"), saisie=unique("+2 ans", "2 semaines", "2 mois", "20 ans")))
C(Carte("v70-098-04", "098-09", "medicaments", "Myasthénie", "unique", 7,
    "Pyridostigmine : quel effet indésirable digestif ?",
    ["Diarrhée, crampes"],
    ["Effet muscarinique", "Bradycardie"],
    "Pharmacologie",
    "Atropine si surdosage.",
    ("HAS · PNDS Myasthénie autoimmune (2015)", "https://www.has-sante.fr"), saisie=unique("+Diarrhée, crampes", "Constipation", "Dysphagie", "Bouche sèche")))
C(Carte("v71-098-01", "098-06", "maladies", "Quand l’avaler devient dangereux", "unique", 1,
    "Quelle urgence neuromusculaire traite-t-on par immunoglobulines ou échanges plasmatiques ?",
    ["Crise myasthénique"],
    ["Capacité vitale en baisse", "Réanimation"],
    "Urgence",
    "Elle est souvent déclenchée par une infection ou un médicament.",
    ("HAS · PNDS Myasthénie autoimmune (2015)", "https://www.has-sante.fr"), saisie=unique("+Crise myasthénique", "Dystrophie de Duchenne", "Paralysie périodique", "Sclérose latérale amyotrophique")))
C(Carte("v71-098-02", "098-06", "biologie", "Le thymus et la synapse", "unique", 2,
    "Myasthénie avec thymome : quels anticorps trouve-t-on presque constamment ?",
    ["Anti-récepteurs de l’acétylcholine"],
    ["Scanner du thymus", "Forme généralisée"],
    "Anticorps",
    "Leur absence fait douter du thymome.",
    ("HAS · PNDS Myasthénie autoimmune (2015)", "https://www.has-sante.fr"), saisie=unique("+Anti-récepteurs de l’acétylcholine", "Anti-canaux potassiques du cœur", "Anti-GQ1b", "Anti-Hu")))
C(Carte("v71-098-03", "098-07", "medicaments", "L’immunité déchaînée", "unique", 2,
    "Ptosis et diplopie sous pembrolizumab : quelle famille de médicaments est responsable ?",
    ["Inhibiteurs de points de contrôle"],
    ["Myosite et myocardite associées", "Anti-PD-1"],
    "Classe",
    "Une myocardite associée doit être cherchée.",
    ("HAS · PNDS Myasthénie autoimmune (2015)", "https://www.has-sante.fr"), saisie=unique("+Inhibiteurs de points de contrôle", "Antimétabolites", "Alkylants", "Hormonothérapies anti-androgènes")))
C(Carte("v71-098-04", "098-07", "seuils", "Mieux que l’oxymètre", "unique", 1,
    "Myasthénique essoufflé : quelle mesure répéter au lit pour prévoir l’intubation ?",
    ["Capacité vitale"],
    ["Compter en une expiration", "Avant l’hypercapnie"],
    "Mesure",
    "Compter à voix haute en une expiration l’estime.",
    ("HAS · PNDS Myasthénie autoimmune (2015)", "https://www.has-sante.fr"), saisie=unique("+Capacité vitale", "SpO2 seule", "Débit de pointe", "Périmètre thoracique")))
C(Carte("v71-098-05", "098-08", "seuils", "Le souffle en litres", "unique", 3,
    "Poussée myasthénique grave : sous quelle capacité vitale intuber ?",
    ["< 15-20 mL/kg"],
    ["Mesure répétée au lit", "Gaz du sang tardivement anormaux"],
    "Seuil",
    "Les gaz du sang se perturbent trop tard.",
    ("HAS · PNDS Myasthénie autoimmune (2015)", "https://www.has-sante.fr"), saisie=unique("+< 15-20 mL/kg", "< 5 mL/kg", "< 40 mL/kg", "< 60 mL/kg")))
C(Carte("v71-098-06", "098-08", "medicaments", "Deux traitements d’urgence", "unique", 2,
    "Crise myasthénique en réanimation : quel traitement agit en quelques jours ?",
    ["Immunoglobulines IV ou plasmaphérèse"],
    ["Corticoïdes parfois aggravants au début", "Anticholinestérasiques suspendus si ventilé"],
    "Traitement",
    "Les corticoïdes peuvent aggraver au début.",
    ("HAS · PNDS Myasthénie autoimmune (2015)", "https://www.has-sante.fr"), saisie=unique("+Immunoglobulines IV ou plasmaphérèse", "Thymectomie immédiate", "Azathioprine", "Rituximab")))
C(Carte("v71-098-07", "098-07", "medicaments", "Un muscle trop sensible", "unique", 7,
    "Rocuronium chez un myasthénique : comment l’employer ?",
    ["Doses réduites, monitorage"],
    ["Train de quatre", "Sugammadex disponible"],
    "Mode d’emploi",
    "La succinylcholine, elle, agit moins bien chez lui.",
    ("HAS · PNDS Myasthénie autoimmune (2015)", "https://www.has-sante.fr"), saisie=unique("+Doses réduites, monitorage", "Doses doublées, réveil rapide", "Doses habituelles, sans suivi", "Perfusion continue, à l’aveugle")))
C(Carte("v71-098-08", "098-02", "signes", "Fort le matin, faible le soir", "unique", 6,
    "Faiblesse qui apparaît à la répétition du mouvement et cède au repos : quelle maladie ?",
    ["Une myasthénie"],
    ["Fatigabilité", "Anticorps anti-RACh"],
    "Maladie",
    "Il n’y a pas de trouble sensitif.",
    ("Collège des enseignants de neurologie · Référentiel, item 98 Myasthénie", "https://www.cen-neurologie.fr"), saisie=unique("+Une myasthénie", "Une SLA", "Une polynévrite", "Une myopathie de Duchenne")))
