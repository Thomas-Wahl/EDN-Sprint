"""Item 185 · Réaction inflammatoire : aspects biologiques et cliniques. Conduite à tenir."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CFR = ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org")
HAS = ("HAS · Vitesse de sédimentation, CRP : indications des dosages (2005)", "https://www.has-sante.fr")

LOT = Lot(items=[185], theme={185: "rhumato"}, icone={185: "fever"}, etiquette={185: "Réaction inflammatoire"})
C = LOT.cartes.append

C(Carte("infl-definition", "185-01", "mecanismes", "Définition de la réaction inflammatoire", "truefalse", 1,
    "Réaction inflammatoire : vrai ou faux ?",
    ["Réponse de défense non spécifique à une agression"],
    ["Défense", "Résolution"],
    "Définition",
    "La réaction inflammatoire est la réponse de défense, non spécifique, de l’organisme à une agression (infectieuse, traumatique, chimique, immunologique, ischémique, tumorale). Elle comporte une composante locale et une composante systémique (réaction de phase aiguë), et aboutit normalement à la réparation tissulaire et à sa résolution. Elle devient délétère lorsqu’elle est excessive ou prolongée.",
    CFR, saisie=vrai_faux("V Elle est non spécifique de la cause | Elle est spécifique de la cause", "V Elle comporte une composante systémique | Elle reste locale", "V Elle se résout normalement | Elle devient normalement chronique", "F Elle n’existe qu’en cas d’infection | Elle existe aussi sans infection", "F Elle est par nature délétère | Elle est souvent bénéfique")))
C(Carte("infl-mediateurs", "185-02", "mecanismes", "Mécanismes et médiateurs", "multi", 2,
    "Médiateurs principaux de la réaction inflammatoire ?",
    ["IL-1, IL-6, TNF-α, prostaglandines"],
    ["Cytokines", "Foie"],
    "Médiateurs",
    "Phase vasculaire (vasodilatation, augmentation de la perméabilité, œdème), phase cellulaire (afflux de polynucléaires puis de monocytes et macrophages), phase de résolution et de réparation. Médiateurs : amines vasoactives (histamine, sérotonine), métabolites de l’acide arachidonique (prostaglandines, leucotriènes), complément, kinines, cytokines pro-inflammatoires (IL-1, IL-6, TNF-α). L’IL-6 stimule la synthèse hépatique des protéines de l’inflammation (CRP, fibrinogène) et l’hepcidine.",
    CFR, saisie=multiple("+Interleukine 6", "+TNF-α", "Mélatonine", "+Interleukine 1", "Insuline", "Hormone de croissance")))
C(Carte("infl-signes", "185-03", "signes", "Signes cliniques d’inflammation", "sort", 1,
    "Signe local ou systémique d’inflammation ?",
    ["Fièvre : systémique"],
    ["Celse", "Général"],
    "Clinique",
    "Signes locaux (tétrade de Celse) : rougeur, chaleur, tuméfaction, douleur, avec impotence fonctionnelle. Signes systémiques : fièvre, asthénie, anorexie, amaigrissement, altération de l’état général, liés aux cytokines (IL-1, IL-6, TNF-α).",
    CFR, saisie=tri("Local", "Systémique", a=["Rougeur", "Chaleur", "Tuméfaction"], b=["Fièvre", "Anorexie", "Amaigrissement"])))
C(Carte("infl-marqueurs", "185-04", "biologie", "Marqueurs biologiques", "multi", 1,
    "Marqueurs biologiques usuels d’un syndrome inflammatoire ?",
    ["CRP, VS, fibrinogène"],
    ["Dosage", "Indirect"],
    "Marqueurs",
    "Marqueurs usuels : CRP (marqueur de référence, sensible, cinétique rapide), vitesse de sédimentation (marqueur indirect, influencé par de nombreux facteurs non inflammatoires), fibrinogène, électrophorèse des protéines sériques (hypoalbuminémie, élévation des α2-globulines, hypergammaglobulinémie polyclonale si chronique), procalcitonine (orientation vers une infection bactérienne). La HAS recommande de privilégier la CRP.",
    HAS, saisie=multiple("+Protéine C réactive", "+Vitesse de sédimentation", "Lipase", "+Électrophorèse des protéines sériques", "Troponine", "Lipasémie")))
C(Carte("infl-cinetique", "185-05", "biologie", "Cinétique des marqueurs", "order", 2,
    "Classez ces marqueurs du plus rapide au plus lent à se normaliser.",
    ["Procalcitonine, CRP, fibrinogène, VS"],
    ["Demi-vie", "Suivi"],
    "Cinétique",
    "Procalcitonine : élévation en 3 à 6 h, demi-vie ≈ 24 h. CRP : élévation 6 à 8 h après le début, pic vers 48 h, demi-vie ≈ 19 h, normalisation en quelques jours après la guérison : c’est le meilleur marqueur de suivi. Fibrinogène et haptoglobine : demi-vie ≈ 3 à 5 jours. VS : élévation lente (plusieurs jours) et normalisation en plusieurs semaines, peu utile pour le suivi d’une inflammation aiguë.",
    HAS, saisie=ordre("Procalcitonine", "CRP", "Fibrinogène", "Vitesse de sédimentation")))
C(Carte("infl-manifestations", "185-06", "biologie", "Manifestations biologiques", "multi", 1,
    "Manifestations biologiques d’une réaction inflammatoire prolongée ?",
    ["Anémie inflammatoire, thrombocytose, hypoalbuminémie"],
    ["Ferritine", "Plaquettes"],
    "Biologie",
    "Anémie inflammatoire : normocytaire puis microcytaire, arégénérative, fer sérique bas, transferrine et coefficient de saturation bas, ferritine normale ou élevée (hepcidine). Hyperleucocytose à polynucléaires neutrophiles, thrombocytose, hypoalbuminémie, élévation des α2-globulines et du fibrinogène, hypergammaglobulinémie polyclonale dans les inflammations chroniques, élévation de la ferritine.",
    CFR, saisie=multiple("+Anémie avec ferritine normale ou élevée", "Thrombopénie", "+Hypoalbuminémie", "+Hyperleucocytose à neutrophiles", "Ferritine effondrée", "Thrombopénie constante")))
C(Carte("infl-proteines", "185-07", "biologie", "Protéines de l’inflammation", "sort", 2,
    "Protéine augmentée ou diminuée lors de l’inflammation ?",
    ["Albumine : diminuée"],
    ["Positive", "Négative"],
    "Protéines",
    "Protéines de l’inflammation « positives » (augmentées) : CRP, fibrinogène, haptoglobine, orosomucoïde, ferritine, α1-antitrypsine, céruléoplasmine, sérum amyloïde A, procalcitonine. Protéines « négatives » (diminuées) : albumine, transferrine, préalbumine (transthyrétine). Le couple haptoglobine-orosomucoïde aide à interpréter une haptoglobine basse (hémolyse) en contexte inflammatoire.",
    CFR, saisie=tri("Augmentée", "Diminuée", a=["CRP", "Haptoglobine", "Orosomucoïde", "Ferritine"], b=["Albumine", "Transferrine", "Préalbumine"])))
C(Carte("infl-etiologies", "185-08", "etiologies", "Principales étiologies", "multi", 1,
    "Causes principales d’un syndrome inflammatoire ?",
    ["Infections, cancers, maladies inflammatoires, thromboses"],
    ["Trois grandes", "Nécrose"],
    "Étiologies",
    "Trois grandes causes à rechercher : infections (bactériennes surtout : endocardite, abcès profond, tuberculose), cancers et hémopathies (lymphomes, cancer du rein, métastases), maladies inflammatoires systémiques (vascularites, dont maladie de Horton chez le sujet âgé, connectivites, polyarthrite rhumatoïde, spondyloarthrites, MICI). Autres : thromboses et nécroses (infarctus, embolie pulmonaire), traumatismes et chirurgie, pancréatite, médicaments, maladies auto-inflammatoires.",
    CFR, saisie=multiple("+Endocardite infectieuse", "+Lymphome", "+Maladie de Horton", "Carence martiale", "Hypothyroïdie", "Carence en vitamine D")))
C(Carte("infl-dissocie", "185-09", "biologie", "Syndrome inflammatoire dissocié", "sort", 3,
    "Cause de VS élevée avec CRP normale, ou de CRP élevée avec VS normale ?",
    ["Myélome : VS élevée, CRP normale"],
    ["Gammapathie", "Polyglobulie"],
    "Dissociation",
    "VS élevée avec CRP normale (VS non inflammatoire) : gammapathie monoclonale (myélome, Waldenström), hypergammaglobulinémie polyclonale, anémie, hypoalbuminémie (syndrome néphrotique), insuffisance rénale, grossesse, âge, lupus en poussée (les interférons freinent la CRP). CRP élevée avec VS normale : inflammation très récente (< 48 h), polyglobulie, hypofibrinogénémie (CIVD, insuffisance hépatique), drépanocytose. Un traitement anti-IL-6 (tocilizumab) normalise la CRP même en cas d’infection.",
    CFR, saisie=tri("VS élevée, CRP normale", "CRP élevée, VS normale", a=["Myélome", "Syndrome néphrotique", "Lupus en poussée"], b=["Inflammation de moins de 48 h", "Polyglobulie", "Hypofibrinogénémie"])))
C(Carte("infl-complications", "185-10", "complications", "Complications d’un syndrome inflammatoire prolongé", "multi", 2,
    "Complications d’une inflammation chronique ?",
    ["Anémie, dénutrition, amylose AA, athérosclérose"],
    ["Dépôts", "Squelette"],
    "Complications",
    "Une inflammation prolongée expose à : anémie inflammatoire, dénutrition et amyotrophie (cachexie), amylose AA (dépôts de protéine sérum amyloïde A : atteinte rénale avec protéinurie), athérosclérose accélérée et événements cardiovasculaires, ostéoporose, thromboses veineuses, retard de croissance chez l’enfant, asthénie chronique.",
    CFR, saisie=multiple("+Amylose AA", "+Athérosclérose accélérée", "+Dénutrition", "Polyglobulie secondaire", "Polyglobulie", "Hypercholestérolémie familiale")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "infl-definition": "edn-185-01-v58",
    "infl-signes": "edn-185-03-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("infl-w-sign", "185-03", "signes", "Signes cliniques d’inflammation", "single", 6,
    "Signes locaux cardinaux de l’inflammation ?",
    ["Rougeur, chaleur, tuméfaction, douleur"],
    ["Celsus", "Quatre signes", "Vasodilatation"],
    "Tétrade",
    "Signes locaux : rougeur, chaleur, tuméfaction (œdème), douleur, ± impotence fonctionnelle. Signes généraux : fièvre, asthénie, anorexie, amaigrissement.",
    CFR, saisie=unique("+Rougeur, chaleur, tuméfaction, douleur", "Pâleur, froideur, anesthésie", "Prurit et desquamation", "Cyanose et marbrures des extrémités inférieures")))
C(Carte("infl-w-crp", "185-04", "biologie", "Marqueurs du syndrome inflammatoire", "single", 6,
    "Marqueur inflammatoire qui s’élève le plus vite (6-8 h) ?",
    ["CRP"],
    ["Protéine de phase aiguë", "Demi-vie courte", "Foie"],
    "Cinétique rapide",
    "CRP : élévation en 6-8 h, pic à 48 h, demi-vie ≈ 19 h, normalisation rapide. VS : lente, influencée par l’anémie, l’âge, les immunoglobulines. Fibrinogène : cinétique intermédiaire.",
    HAS, saisie=unique("+CRP", "VS", "Haptoglobine", "Albumine sérique dosée par électrophorèse")))
C(Carte("infl-w-bio", "185-06", "biologie", "Manifestations biologiques", "single", 6,
    "Inflammation chronique : type d’anémie attendue ?",
    ["Anémie à ferritine élevée"],
    ["Hepcidine", "Fer séquestré", "Hypochrome"],
    "Bilan martial",
    "Inflammation prolongée : anémie inflammatoire (normo- puis microcytaire, fer sérique bas, ferritine normale ou haute), thrombocytose, hyperleucocytose, hypoalbuminémie, hyper-alpha-2 globulines.",
    CFR, saisie=unique("+Anémie à ferritine élevée", "Anémie mégaloblastique", "Anémie hémolytique", "Anémie ferriprive à ferritine effondrée")))
C(Carte("infl-w-etio", "185-08", "etiologies", "Étiologies d’un syndrome inflammatoire", "single", 6,
    "Syndrome inflammatoire inexpliqué après 50 ans, céphalées : cause à évoquer ?",
    ["Artérite à cellules géantes"],
    ["Horton", "Artère temporale", "Cécité"],
    "Vascularite des gros vaisseaux",
    "Principales causes de syndrome inflammatoire : infections, cancers et hémopathies, maladies inflammatoires (artérite à cellules géantes, PPR, PR, lupus), thromboses. Après 50 ans + céphalées : Horton.",
    CFR, saisie=unique("+Artérite à cellules géantes", "Migraine", "Hypothyroïdie", "Céphalée de tension liée à une anxiété chronique")))
C(Carte("infl-w-def", "185-01", "mecanismes", "Définition de la réaction inflammatoire", "single", 6,
    "Cytokine induisant la synthèse hépatique des protéines de phase aiguë ?",
    ["Interleukine 6"],
    ["Hépatocyte", "Fièvre", "Tocilizumab"],
    "Cytokine pro-inflammatoire",
    "La réaction inflammatoire est une réponse de défense à une agression. L’IL-6 (avec IL-1 et TNF-α) stimule la synthèse hépatique de CRP, fibrinogène, haptoglobine et l’hepcidine.",
    CFR, saisie=unique("+Interleukine 6", "Interleukine 10", "Insuline", "Hormone de croissance d’origine hypophysaire")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("infl-h-sig1", "185-03", "signes", "Inflammation : signes généraux", "multi", 5,
    "Signes généraux d’un syndrome inflammatoire ?",
    ["Fièvre", "Altération de l’état général", "Amaigrissement"],
    ["Celse", "Systémique"],
    "Clinique",
    "Signes locaux : tétrade de Celse (rougeur, chaleur, tuméfaction, douleur) et impotence. Signes généraux : fièvre, altération de l’état général, asthénie, amaigrissement, anorexie ; conséquences : anémie inflammatoire, dénutrition, risque thrombotique.",
    CFR, saisie=multiple("+Fièvre", "+Altération de l’état général", "+Amaigrissement", "Bradycardie", "Polyurie")))
C(Carte("infl-h-vs1", "185-04", "biologie", "VS : limites", "truefalse", 5,
    "Vitesse de sédimentation : vrai ou faux ?",
    ["Élevée lors d’une anémie"],
    ["Âge", "Grossesse"],
    "Marqueurs",
    "La VS est un marqueur lent, influencé par de nombreux facteurs non inflammatoires (âge, sexe féminin, grossesse, anémie, gammapathie, insuffisance rénale). La CRP s’élève en 6-8 h. Électrophorèse : élévation des α2-globulines. Fibrinogène et ferritine aussi élevés.",
    CFR, saisie=vrai_faux("V La grossesse élève la VS | La grossesse abaisse la VS",
                          "V Une gammapathie monoclonale élève la VS | Une gammapathie monoclonale abaisse la VS",
                          "F La VS s’élève plus vite que la CRP | La CRP s’élève plus vite que la VS")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("infl-f-bio1", "185-06", "biologie", "Inflammation : électrophorèse", "single", 5,
    "Syndrome inflammatoire aigu : anomalie typique de l’électrophorèse des protéines ?",
    ["Hyper-alpha-2"],
    ["Fractions", "Protéines de phase aiguë"],
    "Électrophorèse",
    "Inflammation biologique : CRP, fibrinogène et haptoglobine élevés (élévation des α2-globulines), hypoalbuminémie ; inflammation chronique : anémie à ferritine élevée, thrombocytose, hypergammaglobulinémie polyclonale.",
    CFR, saisie=unique("+Hyper-alpha-2", "Pic monoclonal étroit", "Hypogammaglobulinémie profonde", "Bloc bêta-gamma")))
C(Carte("infl-f-et1", "185-08", "etiologies", "Inflammation : abcès", "single", 6,
    "Syndrome inflammatoire inexpliqué après chirurgie digestive récente : cause à rechercher ?",
    ["Abcès profond"],
    ["Postopératoire", "Collection"],
    "Étiologie",
    "Trois grandes causes de syndrome inflammatoire : infections (endocardite, abcès profond, tuberculose), cancers (rein, lymphome, foie) et maladies inflammatoires (Horton après 50 ans avec céphalées, PPR, vascularites) ; aussi thromboses.",
    CFR, saisie=unique("+Abcès profond", "Lymphome de Hodgkin", "Maladie de Horton", "Thyroïdite subaiguë")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("infl-t-def1", "185-01", "mecanismes", "Réaction inflammatoire", "truefalse", 3,
    "Inflammation : issue, site de synthèse de la CRP, causes ?",
    ["Évaluer"],
    ["Agression", "IL-6"],
    "Définition",
    "Réponse de défense à une agression (infectieuse, traumatique, chimique, immunologique, tumorale), qui aboutit normalement à la réparation tissulaire ; la réaction de phase aiguë, via l’IL-6, stimule la synthèse hépatique de CRP.",
    CFR, saisie=vrai_faux("V Aboutit normalement à la réparation | Aboutit normalement à la nécrose", "V CRP synthétisée par le foie | CRP synthétisée par le rein", "V Agression chimique possible | Seulement d’origine infectieuse")))
C(Carte("infl-t-def2", "185-01", "mecanismes", "Synthèse de la CRP", "single", 4,
    "CRP : cytokine qui stimule sa synthèse ?",
    ["IL-6"],
    ["Hépatique", "Phase aiguë"],
    "Médiateurs",
    "L’IL-6 (avec IL-1 et TNF-α) stimule la synthèse hépatique des protéines de la phase aiguë dont la CRP.",
    CFR, saisie=unique("+IL-6", "IL-4 lymphocytaire", "IL-10 régulatrice", "Interféron alpha")))
C(Carte("infl-t-cmp1", "185-10", "complications", "Inflammation prolongée", "multiple", 4,
    "Syndrome inflammatoire prolongé : complications ?",
    ["Amylose AA", "Anémie inflammatoire", "Dénutrition", "Thromboses veineuses"],
    ["Protéinurie", "Sérum amyloïde"],
    "Complications",
    "Une inflammation prolongée expose à l’amylose AA (dépôts de protéine sérum amyloïde A, atteinte rénale avec protéinurie), l’anémie inflammatoire, la dénutrition, l’ostéoporose, des événements cardiovasculaires, des thromboses veineuses, un retard de croissance chez l’enfant.",
    CFR, saisie=multiple("+Amylose AA", "+Anémie inflammatoire", "+Dénutrition", "+Thromboses veineuses", "Polyglobulie", "Hypercholestérolémie familiale")))
C(Carte("infl-t-prot1", "185-07", "biologie", "Protéines de l’inflammation", "match", 4,
    "Protéine : comportement dans l’inflammation ?",
    ["Appariement"],
    ["Positives", "Négatives"],
    "Biologie",
    "Protéines de l’inflammation « positives » : CRP, sérum amyloïde A, fibrinogène, haptoglobine, orosomucoïde, α1-antitrypsine, ferritine. Protéines « négatives » : albumine, transferrine, préalbumine. Le couple haptoglobine-orosomucoïde aide à interpréter une haptoglobine basse (hémolyse) en contexte inflammatoire.",
    CFR, saisie=appariement(("CRP", "Positive, cinétique rapide"), ("Fibrinogène", "Positive, cinétique lente"), ("Albumine", "Négative"), ("Haptoglobine basse, orosomucoïde haute", "Hémolyse associée"))))
C(Carte("infl-t-dis1", "185-09", "biologie", "Syndrome inflammatoire dissocié", "match", 4,
    "Dissociation VS-CRP : cause ?",
    ["Appariement"],
    ["Dissocié", "Protéines"],
    "Mécanismes",
    "VS élevée, CRP normale : gammapathie monoclonale, hypergammaglobulinémie polyclonale, anémie, insuffisance rénale, grossesse. CRP élevée, VS normale : inflammation très récente. Un traitement anti-IL-6 (tocilizumab) normalise la CRP même en cas d’infection.",
    CFR, saisie=appariement(("VS haute, CRP normale", "Gammapathie monoclonale"), ("CRP haute, VS normale", "Inflammation très récente"), ("CRP normale malgré sepsis", "Anti-IL-6"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("infl-i-cin1", "185-05", "biologie", "Cinétique des marqueurs", "match", 4,
    "Marqueur et cinétique : appariez.",
    ["Appariement"],
    ["Inflammation", "Suivi"],
    "Cinétique",
    "Procalcitonine : élévation en 3 à 6 h. CRP : élévation 6 à 8 h après le début, demi-vie courte, normalisation en quelques jours après la guérison : meilleur marqueur de suivi. Fibrinogène : demi-vie ≈ 3 à 5 jours. VS : lente, peu utile pour le suivi d’une inflammation aiguë.",
    CFR, saisie=appariement(("Procalcitonine", "Élévation en 3 à 6 heures"), ("CRP", "Élévation en 6 à 8 heures"), ("Fibrinogène", "Demi-vie de 3 à 5 jours"), ("VS", "Normalisation en semaines"))))
C(Carte("infl-i-cin2", "185-05", "biologie", "Suivi de l’inflammation aiguë", "unique", 4,
    "Inflammation aiguë : meilleur marqueur de suivi ?",
    ["CRP"],
    ["Demi-vie courte", "Quelques jours"],
    "Suivi",
    "La CRP, de demi-vie courte, s’élève 6 à 8 h après le début et se normalise en quelques jours après la guérison : c’est le meilleur marqueur de suivi. La VS, lente, est peu utile pour le suivi d’une inflammation aiguë.",
    CFR, saisie=unique("+CRP", "VS", "Fibrinogène", "Haptoglobine")))
C(Carte("infl-i-cin3", "185-05", "biologie", "VS et suivi", "vrai_faux", 4,
    "Marqueurs de l’inflammation : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cinétique", "Délai"],
    "Marqueurs",
    "La procalcitonine s’élève en 3 à 6 h, la CRP en 6 à 8 h. La VS est lente et peu utile pour le suivi d’une inflammation aiguë. Le fibrinogène a une demi-vie de 3 à 5 jours.",
    CFR, saisie=vrai_faux("V VS peu utile au suivi aigu | VS idéale au suivi aigu", "V Procalcitonine plus précoce que la CRP | Procalcitonine plus tardive que la CRP", "V Fibrinogène de demi-vie plus longue | Fibrinogène de demi-vie plus courte")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("infl-l-med1", "185-02", "mecanismes", "Phases de l’inflammation", "match", 3,
    "Phase et événement : appariez.",
    ["Appariement"],
    ["Réaction", "Médiateurs"],
    "Phases",
    "Phase vasculaire : vasodilatation, augmentation de la perméabilité (œdème), médiateurs (histamine, métabolites de l’acide arachidonique : prostaglandines, leucotriènes). Phase cellulaire : afflux de polynucléaires puis de monocytes-macrophages. Cytokines : l’IL-6 stimule la synthèse hépatique des protéines de l’inflammation (CRP, fibrinogène).",
    CFR, saisie=appariement(("Phase vasculaire", "Perméabilité augmentée"), ("Phase cellulaire", "Afflux de polynucléaires"), ("IL-6", "Synthèse hépatique de CRP"))))
C(Carte("infl-l-med2", "185-02", "mecanismes", "Médiateurs lipidiques", "unique", 3,
    "Prostaglandines et leucotriènes : origine ?",
    ["Acide arachidonique"],
    ["Membranes", "Médiateurs"],
    "Origine",
    "Prostaglandines (voie des cyclo-oxygénases, cible des AINS) et leucotriènes (voie de la lipoxygénase) sont des métabolites de l’acide arachidonique libéré des membranes par la phospholipase A2 (cible des corticoïdes).",
    CFR, saisie=unique("+Acide arachidonique", "Cholestérol", "Tryptophane", "Acide urique")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("infl-n2-mq1", "185-04", "biologie", "Marqueurs de l’inflammation", "match", 3,
    "Marqueur et caractéristique : appariez.",
    ["Appariement"],
    ["Biologie", "Cinétique"],
    "Marqueurs",
    "CRP : s’élève en 6-8 h, demi-vie courte, suit bien l’évolution. VS : lente, influencée par de nombreux facteurs non inflammatoires (âge, anémie, grossesse, gammapathie). Procalcitonine : oriente vers une infection bactérienne. Électrophorèse : élévation des α2-globulines, hypergammaglobulinémie polyclonale si chronique.",
    CFR, saisie=appariement(("CRP", "Élévation en 6-8 h"), ("VS", "Modifiée par l’anémie"), ("Procalcitonine", "Infection bactérienne"), ("Électrophorèse", "Hausse des α2-globulines"))))

# --- couverture 2026-12 (vague 26) ---
C(Carte("infl-r2-cel1", "185-03", "signes", "Inflammation : signes", "truefalse", 2,
    "Signes et conséquences de l’inflammation : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cytokines", "Clinique"],
    "Celse",
    "Signes locaux : tétrade de Celse (rougeur, chaleur, tuméfaction, douleur) avec impotence fonctionnelle. Signes généraux liés aux cytokines : fièvre, asthénie, amaigrissement. Conséquences : anémie inflammatoire, risque thrombotique, amylose si chronique.",
    CFR, saisie=vrai_faux("V Tétrade : rougeur, chaleur, tuméfaction, douleur | Tétrade : pâleur, froid, tuméfaction, douleur", "V Anémie inflammatoire | Polyglobulie inflammatoire", "V Risque thrombotique accru | Risque thrombotique diminué")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("infl-w2-bio1", "185-06", "biologie", "Biologie de l’inflammation", "multiple", 3,
    "Anomalies biologiques d’un syndrome inflammatoire ?",
    ["CRP et fibrinogène élevés", "Élévation des α2-globulines", "Anémie avec ferritine normale ou haute", "Thrombocytose"],
    ["Inflammation", "Protéines"],
    "Protéines de phase aiguë",
    "Syndrome inflammatoire : CRP, fibrinogène, haptoglobine élevés, VS accélérée, élévation des α2-globulines, hypoalbuminémie ; hypergammaglobulinémie polyclonale dans les inflammations chroniques. Anémie inflammatoire normocytaire puis microcytaire, fer bas, coefficient de saturation bas, ferritine normale ou haute ; thrombocytose, hyperleucocytose. Une haptoglobine effondrée oriente vers une hémolyse.",
    CFR, saisie=multiple("+CRP et fibrinogène élevés", "+Élévation des α2-globulines", "+Anémie avec ferritine normale ou haute", "+Thrombocytose", "Haptoglobine effondrée", "Hypogammaglobulinémie")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("infl-y2-med1", "185-02", "mecanismes", "Médiateurs de l’inflammation", "match", 2,
    "Associer chaque médiateur à sa famille.",
    ["Appariement"],
    ["Inflammation", "Médiateur"],
    "Familles",
    "Médiateurs : amines vasoactives (histamine, sérotonine), métabolites de l’acide arachidonique libéré par la phospholipase A2 (prostaglandines par la voie des cyclo-oxygénases, cible des AINS ; leucotriènes par la lipo-oxygénase), cytokines pro-inflammatoires de monocytes-macrophages (IL-1, IL-6, TNF-α), complément.",
    CFR, saisie=appariement(("Histamine", "Amine vasoactive"), ("Prostaglandine E2", "Cyclo-oxygénase"), ("Leucotriène B4", "Lipo-oxygénase"), ("TNF-α", "Cytokine"))))

# --- couverture 2026-12 (vague 32) ---
C(Carte("infl-z2-vs1", "185-04", "biologie", "Facteurs influençant la VS", "multiple", 2,
    "Vitesse de sédimentation : facteurs non inflammatoires l’augmentant ?",
    ["Anémie", "Grossesse", "Âge avancé"],
    ["Inflammation", "Sang"],
    "Pièges",
    "La VS est influencée par de nombreux facteurs non inflammatoires : âge, sexe féminin, grossesse, anémie, hypergammaglobulinémie (myélome), insuffisance rénale, obésité. La CRP est le marqueur de référence (cinétique rapide, suit bien l’évolution) ; fibrinogène ; hypergammaglobulinémie polyclonale si inflammation chronique.",
    CFR, saisie=multiple("+Anémie", "+Grossesse", "+Âge avancé", "Polyglobulie", "Hypergammaglobulinémie monoclonale")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("infl-a3-cau1", "185-08", "etiologies", "Syndrome inflammatoire : causes non infectieuses", "multiple", 2,
    "Syndrome inflammatoire inexpliqué : causes non infectieuses ?",
    ["Embolie pulmonaire", "Polyarthrite rhumatoïde", "Lymphome"],
    ["CRP", "Fièvre"],
    "Causes",
    "Causes : infections (bactériennes surtout), cancers et hémopathies, maladies inflammatoires (Horton après 50 ans avec céphalées, pseudo-polyarthrite rhizomélique, polyarthrite rhumatoïde, lupus), thromboses (embolie pulmonaire, phlébite), causes médicamenteuses.",
    CFR, saisie=multiple("+Embolie pulmonaire", "+Polyarthrite rhumatoïde", "+Lymphome", "Hypothyroïdie", "Anémie ferriprive isolée")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("infl-c3-amyl1", "185-03", "complications", "Inflammation chronique : conséquences", "multiple", 2,
    "Inflammation chronique prolongée : conséquences ?",
    ["Amylose AA", "Anémie inflammatoire", "Dénutrition"],
    ["Inflammation", "Chronique"],
    "Conséquences",
    "Signes de l’inflammation : locaux (rougeur, chaleur, tuméfaction, douleur, avec impotence fonctionnelle) ; généraux liés aux cytokines (fièvre, asthénie, anorexie, amaigrissement) ; conséquences d’une inflammation chronique : anémie inflammatoire, dénutrition, athérosclérose accélérée, amylose AA.",
    CFR, saisie=multiple("+Amylose AA", "+Anémie inflammatoire", "+Dénutrition", "Polyglobulie", "Hypercholestérolémie familiale")))
C(Carte("infl-c3-cyto1", "185-03", "mecanismes", "Inflammation : signes généraux", "unique", 2,
    "Fièvre et amaigrissement inflammatoires : médiateurs en cause ?",
    ["Cytokines pro-inflammatoires"],
    ["Inflammation", "Fièvre"],
    "Médiateurs",
    "Les signes généraux de l’inflammation (fièvre, asthénie, anorexie, amaigrissement) sont liés aux cytokines pro-inflammatoires (IL-1, IL-6, TNF-α) ; l’IL-6 induit la synthèse hépatique des protéines de l’inflammation (CRP, fibrinogène) et de l’hepcidine (anémie inflammatoire).",
    CFR, saisie=unique("+Cytokines pro-inflammatoires", "Protéines inflammatoires (CRP, SAA)", "Hormones thyroïdiennes", "Catécholamines surrénaliennes")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("infl-e3-cpl1", "185-10", "complications", "Inflammation prolongée : anémie", "unique", 2,
    "Anémie inflammatoire : profil martial ?",
    ["Fer bas, ferritine normale ou élevée"],
    ["Sang", "Fer"],
    "Profil",
    "Complications d’un syndrome inflammatoire prolongé : anémie inflammatoire (normocytaire puis microcytaire, fer sérique bas, ferritine normale ou élevée, coefficient de saturation bas, médiée par l’hepcidine), dénutrition, amylose AA, athérosclérose accélérée, ostéoporose.",
    CFR, saisie=unique("+Fer bas, ferritine normale ou élevée", "Fer bas, ferritine effondrée", "Fer élevé, ferritine basse", "Fer et ferritine élevés avec saturation à 90 %")))
C(Carte("infl-e3-prot1", "185-07", "biologie", "Protéines de l’inflammation : cinétique", "order", 2,
    "Inflammation aiguë : protéines par cinétique croissante d’élévation ?",
    ["Ordre"],
    ["Foie", "Protéines"],
    "Cinétique",
    "Protéines de l’inflammation (synthèse hépatique sous IL-6) : CRP (élévation en 6-8 h, demi-vie ≈ 19 h), procalcitonine (rapide, infection bactérienne), fibrinogène et haptoglobine (élévation en 2-3 jours, demi-vie 3-4 jours), orosomucoïde ; protéines négatives : albumine, transferrine, préalbumine diminuées.",
    CFR, saisie=ordre("Procalcitonine", "CRP", "Fibrinogène")))
C(Carte("infl-e3-med1", "185-02", "mecanismes", "Fièvre : médiateur", "unique", 2,
    "Cytokine principale de la synthèse hépatique des protéines inflammatoires ?",
    ["Interleukine 6"],
    ["Foie", "Cytokine"],
    "Médiateur",
    "Inflammation : phase vasculaire (vasodilatation, perméabilité : histamine, bradykinine), cellulaire (polynucléaires puis macrophages), résolution ; cytokines pro-inflammatoires IL-1, IL-6, TNF-α ; l’IL-6 stimule la synthèse hépatique des protéines de la phase aiguë (CRP) ; prostaglandines (fièvre, douleur) et leucotriènes issus de l’acide arachidonique.",
    CFR, saisie=unique("+Interleukine 6", "Interleukine 4", "Interféron gamma", "Interleukine 10")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("infl-f3-pct1", "185-04", "biologie", "Procalcitonine", "unique", 2,
    "Procalcitonine élevée : orientation ?",
    ["Infection bactérienne systémique"],
    ["Sang", "Infection"],
    "Orientation",
    "Marqueurs d’un syndrome inflammatoire : CRP (s’élève en 6-8 h, demi-vie courte), VS (lente, augmentée par l’anémie, la grossesse, l’âge, les gammapathies), fibrinogène, haptoglobine ; procalcitonine : élévation rapide et marquée dans les infections bactériennes systémiques (peu en cas d’infection virale), aide à la décision d’antibiothérapie et à son arrêt.",
    CFR, saisie=unique("+Infection bactérienne systémique", "Infection virale banale", "Maladie auto-immune quiescente sans infection", "Carence martiale")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("infl-g3-fio1", "185-08", "etiologies", "Syndrome inflammatoire : causes néoplasiques", "multiple", 2,
    "Syndrome inflammatoire inexpliqué : cancers à rechercher ?",
    ["Cancer du rein", "Lymphome", "Cancer du côlon"],
    ["Inflammation", "Oncologie"],
    "Cancers",
    "Syndrome inflammatoire biologique prolongé inexpliqué : infections (endocardite, tuberculose, abcès profond), cancers (rein, lymphomes, hépatocarcinome, côlon), maladies inflammatoires (Horton, PPR, vascularites, Still), maladie thromboembolique ; bilan orienté puis scanner thoraco-abdomino-pelvien, TEP selon le cas.",
    CFR, saisie=multiple("+Cancer du rein", "+Lymphome", "+Cancer du côlon", "Adénome hypophysaire", "Lipome")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("infl-j3-dis1", "185-09", "biologie", "Syndrome inflammatoire dissocié", "match", 3,
    "Associer chaque dissociation à sa cause",
    ["Appariement"],
    ["Sang", "Protéines"],
    "Dissocié",
    "VS élevée et CRP normale : hypergammaglobulinémie polyclonale, myélome, Waldenström, anémie, insuffisance rénale, lupus (les interférons freinent la CRP) ; CRP élevée et VS normale : inflammation très récente, polyglobulie ; CRP basse malgré une infection : insuffisance hépatique, traitement anti-IL-6 (tocilizumab) qui normalise la CRP même en cas d’infection.",
    CFR, saisie=appariement(("VS élevée, CRP normale", "Hypergammaglobulinémie"), ("CRP élevée, VS normale", "Inflammation très récente"), ("CRP normale malgré une infection", "Traitement anti-IL-6"), ("CRP basse au cours d’une poussée lupique", "Effet des interférons"))))

# --- couverture 2026-12 (vague 43) ---
C(Carte("infl-k3-med1", "185-02", "mecanismes", "Médiateurs de l’inflammation", "match", 3,
    "Associer chaque médiateur à son origine ou sa cible",
    ["Appariement"],
    ["Inflammation", "Médiateur"],
    "Médiateurs",
    "Prostaglandines par la voie des cyclo-oxygénases (cible des AINS) et leucotriènes par la voie de la lipoxygénase sont des métabolites de l’acide arachidonique libéré des membranes par la phospholipase A2 (cible des corticoïdes) ; cytokines pro-inflammatoires (IL-1, IL-6, TNF) de monocytes-macrophages ; histamine (vasodilatation).",
    CFR, saisie=appariement(("Cyclo-oxygénase", "Cible des AINS"), ("Phospholipase A2", "Cible des corticoïdes"), ("Leucotriènes", "Voie de la lipoxygénase"), ("IL-6", "Monocytes-macrophages"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("infl-m3-mar1", "185-04", "biologie", "Syndrome inflammatoire : marqueurs", "match", 2,
    "Associer chaque marqueur à sa caractéristique",
    ["Appariement"],
    ["Inflammation", "Biologie"],
    "Marqueurs",
    "Marqueurs usuels : CRP (cinétique rapide, suit bien l’évolution), VS (lente, influencée par de nombreux facteurs non inflammatoires : âge, anémie, grossesse, gammapathie), procalcitonine (infection bactérienne, aide à la décision d’antibiothérapie), fibrinogène ; électrophorèse des protéines sériques : élévation des α2-globulines, hypergammaglobulinémie polyclonale si inflammation chronique.",
    CFR, saisie=appariement(("CRP", "Suit bien l’évolution"), ("VS", "Influencée par l’anémie"), ("Procalcitonine", "Infection bactérienne"), ("Électrophorèse", "α2-globulines élevées"))))
C(Carte("infl-m3-eti1", "185-08", "etiologies", "Syndrome inflammatoire : causes", "truefalse", 2,
    "Étiologies d’un syndrome inflammatoire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Inflammation", "Cause"],
    "Étiologies",
    "Trois grandes causes de syndrome inflammatoire : infections, cancers (et hémopathies), maladies inflammatoires systémiques (artérite à cellules géantes après 50 ans avec céphalées, pseudo-polyarthrite rhizomélique, vascularites, connectivites) ; causes médicamenteuses ; syndrome inflammatoire biologique prolongé inexpliqué : bilan orienté puis scanner thoraco-abdomino-pelvien, voire TEP.",
    CFR, saisie=vrai_faux("V Horton après 50 ans avec céphalées | Horton chez l’enfant", "V Scanner thoraco-abdomino-pelvien si inexpliqué | Scanner cérébral si inexpliqué", "F Cancers exclus des causes | Cancers parmi les grandes causes")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("infl-o3-mrq1", "185-04", "biologie", "Syndrome inflammatoire : marqueurs", "match", 2,
    "Associer chaque marqueur inflammatoire à sa cinétique ou son intérêt",
    ["Appariement"],
    ["Inflammation", "Biologie"],
    "Marqueurs",
    "Marqueurs usuels : CRP (marqueur de référence, élévation en 6-8 h, pic à 48 h, demi-vie courte), VS (lente, influencée par de nombreux facteurs non inflammatoires : âge, anémie, grossesse, gammapathie), procalcitonine (infection bactérienne, aide à la décision d’antibiothérapie), fibrinogène, électrophorèse des protéines sériques (hyperalpha-2-globulinémie ; hypergammaglobulinémie polyclonale si inflammation chronique).",
    CFR, saisie=appariement(("CRP", "Élévation en 6-8 heures"), ("Vitesse de sédimentation", "Modifiée par l’anémie"), ("Procalcitonine", "Orientation bactérienne"), ("Électrophorèse", "Hyperalpha-2-globulinémie"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("infl-q3-epp1", "185-04", "biologie", "Inflammation chronique : électrophorèse", "unique", 2,
    "Inflammation chronique : anomalie attendue à l’électrophorèse des protéines ?",
    ["Hypergammaglobulinémie polyclonale"],
    ["Protéines", "Sang"],
    "Électrophorèse",
    "Marqueurs d’un syndrome inflammatoire : CRP (s’élève en 6-8 h), fibrinogène, haptoglobine, VS (lente, influencée par de nombreux facteurs non inflammatoires : âge, anémie, grossesse, gammapathie), procalcitonine (infection bactérienne, aide à la décision d’antibiothérapie) ; électrophorèse : hyperalpha-2-globulinémie, hypoalbuminémie, hypergammaglobulinémie polyclonale si inflammation chronique.",
    CFR, saisie=unique("+Hypergammaglobulinémie polyclonale", "Pic monoclonal étroit en zone gamma", "Hypogammaglobulinémie profonde", "Albumine augmentée")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("infl-s3-pct1", "185-04", "biologie", "Procalcitonine : intérêt", "unique", 2,
    "Infection respiratoire basse : marqueur aidant à décider d’une antibiothérapie ?",
    ["Procalcitonine"],
    ["Infection", "Biologie"],
    "Marqueur",
    "Marqueurs usuels d’un syndrome inflammatoire : CRP (cinétique rapide), VS (influencée par de nombreux facteurs non inflammatoires : âge, sexe, anémie, grossesse, gammapathie), fibrinogène ; la procalcitonine, élevée surtout dans les infections bactériennes, aide à la décision d’antibiothérapie.",
    HAS, saisie=unique("+Procalcitonine", "Vitesse de sédimentation", "Ferritine", "Fibrinogène")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-185-01", "185-06", "biologie", "Inflammation", "unique", 5,
    "VS à 100 mm, CRP normale : quelle cause évoquer ?",
    ["Gammapathie monoclonale"],
    ["Électrophorèse", "Anémie associée"],
    "Biologie",
    "Anémie, grossesse, obésité et syndrome néphrotique élèvent aussi la VS seule.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Gammapathie monoclonale", "Infection bactérienne", "Polyarthrite en poussée", "Fièvre récente")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-185-02", "185-03", "complications", "Inflammation", "unique", 7,
    "Inflammation prolongée : quelle protéine se dépose dans l’amylose AA ?",
    ["SAA"],
    ["Rein : protéinurie", "Foyer chronique"],
    "Biologie",
    "Traiter la cause.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+SAA", "Transthyrétine", "Chaînes légères", "Bêta-amyloïde")))
C(Carte("v70-185-03", "185-06", "biologie", "Syndrome inflammatoire", "unique", 7,
    "VS élevée, CRP normale : quelle situation physiologique ?",
    ["Grossesse"],
    ["Fibrinogène augmenté", "Anémie de dilution"],
    "Biologie",
    "Penser aussi au syndrome néphrotique.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Grossesse", "Effort bref", "Jeûne", "Ovulation")))
C(Carte("v70-185-04", "185-06", "biologie", "Inflammation", "unique", 7,
    "CRP : en combien de temps double-t-elle après une agression ?",
    ["≈ 8 heures"],
    ["Synthèse hépatique", "Pic à 48 heures"],
    "Biologie",
    "Demi-vie : 19 heures environ.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+≈ 8 heures", "≈ 1 minute", "≈ 5 jours", "≈ 3 semaines")))
C(Carte("v70-185-05", "185-06", "biologie", "Inflammation", "unique", 7,
    "VS : quelle anomalie des hématies l’élève sans inflammation ?",
    ["Anémie"],
    ["Moins de globules, chute plus rapide", "Grossesse aussi"],
    "Biologie",
    "Drépanocytose : VS basse.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Anémie", "Polyglobulie", "Sphérocytose", "Microcytose isolée")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-185-06", "185-01", "mecanismes", "Inflammation", "unique", 7,
    "Inflammation aiguë : quelles cellules arrivent en premier ?",
    ["Neutrophiles"],
    ["6 à 24 heures", "Puis monocytes"],
    "Mécanisme",
    "Diapédèse.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Neutrophiles", "Lymphocytes", "Plasmocytes", "Fibroblastes")))
C(Carte("v70-185-07", "185-01", "mecanismes", "Inflammation", "unique", 7,
    "Inflammation : quels médiateurs viennent de l’acide arachidonique ?",
    ["Prostaglandines, leucotriènes"],
    ["Cyclo-oxygénase", "Cible des AINS"],
    "Mécanisme",
    "Corticoïdes : amont, phospholipase A2.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Prostaglandines, leucotriènes", "Histamine, sérotonine", "Interleukines", "Fractions du complément")))
C(Carte("v70-185-08", "185-07", "biologie", "Syndrome inflammatoire", "unique", 7,
    "CRP : quelle est la demi-vie ?",
    ["≈ 19 heures"],
    ["Synthèse hépatique", "S’élève dès la 6e heure"],
    "Durée",
    "VS : plusieurs semaines.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+≈ 19 heures", "≈ 5 minutes", "≈ 3 semaines", "≈ 2 mois")))
C(Carte("v70-185-09", "185-09", "biologie", "Syndrome inflammatoire", "unique", 7,
    "VS à 100, CRP à 3 : quel examen demander ?",
    ["Électrophorèse des protéines"],
    ["Myélome", "Grossesse, anémie aussi"],
    "Exploration",
    "Gammapathie.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Électrophorèse des protéines", "Procalcitonine", "Troponine", "Hémoculture")))
C(Carte("v70-185-10", "185-10", "complications", "Syndrome inflammatoire", "unique", 7,
    "Amylose AA : quel organe est le plus touché ?",
    ["Rein"],
    ["Protéinurie", "Fièvre méditerranéenne"],
    "Anatomie",
    "Syndrome néphrotique.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Rein", "Poumon", "Œil", "Peau")))
C(Carte("v71-185-01", "185-01", "signes", "Signes cardinaux", "unique", 2,
    "Rougeur, chaleur, douleur et quel quatrième signe de l’inflammation ?",
    ["Œdème"],
    ["Celse", "Fuite de plasma"],
    "Signe",
    "Le plasma sort des vaisseaux devenus perméables. La perte de fonction est parfois ajoutée comme cinquième signe.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Œdème", "Fièvre", "Prurit", "Pâleur")))
C(Carte("v71-185-02", "185-01", "mecanismes", "Diapédèse", "unique", 5,
    "Passage des leucocytes à travers la paroi du vaisseau : quel nom ?",
    ["Diapédèse"],
    ["Sélectines, intégrines", "Inflammation aiguë"],
    "Étape",
    "Les leucocytes roulent, adhèrent, puis traversent l’endothélium vers le foyer.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Diapédèse", "Opsonisation", "Apoptose", "Hématopoïèse")))
C(Carte("v71-185-03", "185-01", "mecanismes", "Inflammation chronique", "unique", 6,
    "Inflammation chronique : quelles cellules dominent le tissu ?",
    ["Macrophages et lymphocytes"],
    ["Mois, années", "Fibrose"],
    "Cellules",
    "Les neutrophiles marquent la phase aiguë. La persistance de l’agent ou l’auto-immunité entretient l’infiltrat.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Macrophages et lymphocytes", "Neutrophiles et plaquettes", "Hématies et mégacaryocytes", "Mastocytes et neurones")))
C(Carte("v71-185-04", "185-01", "mecanismes", "Premières cellules", "unique", 3,
    "Quels globules blancs accourent dans les premières heures d’une inflammation ?",
    ["Neutrophiles"],
    ["Pus", "Puis les monocytes"],
    "Cellules",
    "Les monocytes prennent la relève après un ou deux jours.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Neutrophiles", "Plasmocytes", "Éosinophiles", "Lymphocytes")))
C(Carte("v71-185-05", "185-01", "mecanismes", "Sortir du vaisseau", "unique", 5,
    "Comment se nomme la traversée de la paroi par les leucocytes ?",
    ["Diapédèse"],
    ["Après roulement et adhésion", "Entre les cellules"],
    "Nom",
    "Sélectines puis intégrines ralentissent et accrochent la cellule.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Diapédèse", "Phagocytose", "Opsonisation", "Apoptose")))
C(Carte("v71-185-06", "185-01", "mecanismes", "Inflammation qui dure", "unique", 5,
    "Quelles cellules trouve-t-on surtout dans une inflammation chronique ?",
    ["Macrophages et lymphocytes"],
    ["Fibrose", "Parfois granulome"],
    "Cellules",
    "Destruction et réparation avancent en même temps.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Macrophages et lymphocytes", "Neutrophiles", "Plaquettes", "Basophiles")))
C(Carte("v71-185-07", "185-01", "mecanismes", "Dérivés de l’acide arachidonique", "unique", 5,
    "Quels médiateurs fabrique la cyclo-oxygénase ?",
    ["Prostaglandines"],
    ["Cible des AINS", "Fièvre, douleur"],
    "Médiateurs",
    "La lipo-oxygénase, elle, donne les leucotriènes.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Prostaglandines", "Cytokines", "Histamine", "Bradykinine")))
C(Carte("v71-185-08", "185-06", "biologie", "Des piles de pièces", "unique", 2,
    "Hématies en rouleaux et VS très élevée : quelle cause suspecter ?",
    ["Gammapathie monoclonale"],
    ["Pic étroit", "Protides augmentés"],
    "Cause",
    "Un myélome doit alors être recherché.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Gammapathie monoclonale", "Anémie ferriprive simple", "Polyglobulie", "Drépanocytose")))
C(Carte("v71-185-09", "185-06", "biologie", "Un fibrinogène de saison", "unique", 2,
    "Fibrinogène à 5 g/L chez une femme jeune bien portante : quelle explication ?",
    ["Grossesse"],
    ["VS augmentée", "Troisième trimestre"],
    "Explication",
    "La VS perd alors son intérêt.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Grossesse", "Prise de vitamine C", "Régime végétarien", "Sport intense")))
C(Carte("v71-185-10", "185-06", "biologie", "Une bosse près de l’albumine", "unique", 3,
    "Haptoglobine élevée : quelle fraction de l’électrophorèse augmente ?",
    ["Hyper-alpha-2"],
    ["Inflammation aiguë", "Albumine basse"],
    "Profil",
    "Le bloc bêta-gamma évoque la cirrhose.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Hyper-alpha-2", "Hypogammaglobulinémie globale", "Bloc bêta-gamma", "Pic monoclonal")))
C(Carte("v71-185-11", "185-08", "etiologies", "Au contact de l’anastomose", "unique", 1,
    "Colectomie il y a douze jours, CRP qui remonte à 180 : que chercher au scanner ?",
    ["Abcès profond"],
    ["Drainage radioguidé", "Fièvre oscillante"],
    "Cause",
    "Il se draine sous contrôle radiologique.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Abcès profond", "Œdème de paroi", "Hernie interne", "Lipome mésentérique")))
C(Carte("v71-185-12", "185-08", "etiologies", "La tempe et la mâchoire", "unique", 1,
    "VS à 95 chez une femme de 74 ans, cuir chevelu douloureux : quelle vascularite ?",
    ["Artérite à cellules géantes"],
    ["Échographie des tempes", "Risque de cécité"],
    "Vascularite",
    "Elle peut rendre aveugle en quelques heures.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Artérite à cellules géantes", "Périartérite noueuse", "Vascularite associée aux IgA", "Maladie de Behçet")))
C(Carte("v71-185-13", "185-07", "biologie", "Presque une journée", "unique", 2,
    "CRP : en combien de temps sa concentration est-elle divisée par deux ?",
    ["≈ 19 heures"],
    ["Suivi d’un antibiotique", "Constante"],
    "Demi-vie",
    "Elle permet de suivre l’effet d’un traitement au jour le jour.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+≈ 19 heures", "≈ 1 heure", "≈ 4 heures", "≈ 21 jours")))
C(Carte("v71-185-14", "185-03", "mecanismes", "Des messagers de l’inflammation", "unique", 2,
    "IL-1, IL-6, TNF alpha : quelle famille de médiateurs explique fièvre, asthénie et perte de poids ?",
    ["Cytokines pro-inflammatoires"],
    ["Action sur l’hypothalamus", "CRP fabriquée par le foie"],
    "Médiateurs",
    "Elles agissent sur l’hypothalamus et le foie.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Cytokines pro-inflammatoires", "Hormones thyroïdiennes", "Histamine", "Endorphines")))
C(Carte("v71-185-15", "185-04", "biologie", "Un marqueur qui oriente", "unique", 1,
    "Procalcitonine à 12 ng/mL chez un fébrile : quelle origine privilégier ?",
    ["Infection bactérienne systémique"],
    ["Choc possible", "Peu élevée dans les viroses"],
    "Orientation",
    "Une chirurgie lourde ou un polytraumatisme l’élèvent aussi.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Infection bactérienne systémique", "Grippe simple", "Maladie auto-immune", "Allergie")))
C(Carte("v71-185-16", "185-04", "biologie", "Une bosse large", "unique", 1,
    "Polyarthrite active depuis des années : que montre la zone gamma à l’électrophorèse ?",
    ["Hypergammaglobulinémie polyclonale"],
    ["Aspect en dôme", "Albumine un peu basse"],
    "Anomalie",
    "Un pic étroit ferait chercher un myélome.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Hypergammaglobulinémie polyclonale", "Pic étroit monoclonal", "Hypogammaglobulinémie", "Bloc bêta-gamma isolé")))
C(Carte("v71-185-17", "185-04", "biologie", "Prescrire ou s’abstenir", "unique", 2,
    "Toux fébrile aux urgences : quel dosage peut éviter un antibiotique inutile ?",
    ["Procalcitonine"],
    ["Sous 0,25 ng/mL, plutôt viral", "Résultat rapide"],
    "Marqueur",
    "Elle aide, mais ne remplace pas l’examen clinique.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Procalcitonine", "D-dimères", "Ferritine", "Fibrinogène")))
C(Carte("v71-185-18", "185-01", "mecanismes", "Refermer la plaie", "unique", 1,
    "Inflammation : à quelle issue aboutit-elle normalement ?",
    ["À la réparation"],
    ["Détersion", "Cicatrisation"],
    "Issue",
    "La CRP, synthétisée par le foie, redescend en parallèle.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+À la réparation", "À la dégénérescence maligne", "À la calcification", "À l’atrophie du thymus")))
C(Carte("v71-185-19", "185-01", "mecanismes", "Au-delà du foyer", "unique", 2,
    "Réaction inflammatoire : que comporte-t-elle en plus du foyer local ?",
    ["Une composante systémique"],
    ["Cytokines", "Foie"],
    "Signification",
    "Elle ne dit rien de la cause.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Une composante systémique", "Une guérison acquise", "Une allergie", "Une tumeur cachée")))
C(Carte("v71-185-20", "185-10", "complications", "Des dépôts silencieux", "unique", 7,
    "Amylose AA d’une vieille polyarthrite : quel organe fait le pronostic ?",
    ["Rein"],
    ["Bandelette urinaire", "Rouge Congo"],
    "Organe",
    "Un syndrome néphrotique révèle souvent la maladie.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Rein", "Poumon", "Thyroïde", "Peau")))
C(Carte("v71-185-21", "185-06", "biologie", "Deux tubes à comparer", "unique", 7,
    "CRP répétée au début d’une infection : quel temps de doublement ?",
    ["≈ 8 heures"],
    ["Foie", "Interleukine 6"],
    "Durée",
    "Elle culmine vers la 48e heure.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+≈ 8 heures", "≈ 30 minutes", "≈ 3 jours", "≈ 1 heure")))
C(Carte("v71-185-22", "185-09", "biologie", "Une discordance", "unique", 7,
    "Vitesse de sédimentation élevée sans syndrome inflammatoire : par quel test poursuivre ?",
    ["Électrophorèse des protéines"],
    ["Hypergammaglobulinémie", "Anémie, grossesse"],
    "Test",
    "Un pic monoclonal est la cause à ne pas manquer.",
    ("Collège français des enseignants en rhumatologie (COFER) et en médecine interne · Référentiel, item 185 Réaction inflammatoire", "https://www.lecofer.org"), saisie=unique("+Électrophorèse des protéines", "Dosage de la procalcitonine", "Fibroscopie gastrique", "Sérologie de Lyme")))
