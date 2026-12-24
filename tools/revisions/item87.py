"""Item 87 · Épistaxis."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

SFORL = ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org")
COLL = ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 87 Épistaxis", "https://www.orlfrance.org")

LOT = Lot(items=[87], theme={87: "orl"}, icone={87: "droplet"}, etiquette={87: "Épistaxis"})
C = LOT.cartes.append

C(Carte("epis-def", "87-01", "signes", "Définition de l’épistaxis", "single", 1,
    "Qu’est-ce qu’une épistaxis ?",
    ["Saignement provenant des fosses nasales"],
    ["Antérieure", "Postérieure"],
    "Définition",
    "L’épistaxis est un saignement provenant des cavités nasales (ou des sinus et du nasopharynx), extériorisé par les narines (épistaxis antérieure) et/ou par le pharynx (épistaxis postérieure, déglutie). Le plus souvent bénigne, elle peut être grave par son abondance, sa répétition ou le terrain.",
    COLL, saisie=unique("+Saignement des fosses nasales", "Saignement d’origine bronchique distale", "Saignement d’origine gastrique", "Saignement gingival")))
C(Carte("epis-dd", "87-02", "signes", "Diagnostic différentiel de l’épistaxis", "match", 1,
    "Associe chaque saignement à son élément distinctif.",
    ["Hémoptysie : effort de toux, sang aéré ; hématémèse : vomissement ; épistaxis déglutie : sang au pharynx"],
    ["Toux", "Pharynx"],
    "Diagnostic différentiel",
    "L’épistaxis se distingue d’une hémoptysie (sang rouge, aéré, mousseux, émis lors d’un effort de toux), d’une hématémèse (sang émis lors d’un vomissement, souvent noirâtre) et d’un saignement buccal ou pharyngé. Une épistaxis postérieure déglutie peut être vomie et simuler une hématémèse, ou être inhalée : l’examen de l’oropharynx montrant un écoulement de sang en arrière du voile oriente vers une origine nasale.",
    COLL, saisie=appariement(("Hémoptysie", "Sang aéré émis lors d’un effort de toux"), ("Hématémèse", "Sang émis lors d’un vomissement"), ("Épistaxis postérieure", "Sang s’écoulant derrière le voile du palais"))))
C(Carte("epis-interrogatoire", "87-03", "signes", "Interrogatoire et examen", "multi", 1,
    "Quels éléments rechercher à l’interrogatoire et à l’examen devant une épistaxis ?",
    ["Abondance, côté, retentissement, antécédents, anticoagulants, pression artérielle"],
    ["Retentissement hémodynamique", "Traitements en cours"],
    "Interrogatoire et examen",
    "Interrogatoire : ancienneté, abondance, côté, caractère antérieur ou postérieur, récidives, antécédents (HTA, troubles de l’hémostase, maladie de Rendu-Osler, traumatisme, chirurgie nasale), traitements (anticoagulants, antiagrégants). Examen : retentissement hémodynamique (pouls, pression artérielle, pâleur, sueurs), examen endonasal après mouchage des caillots et méchage anesthésique et vasoconstricteur (siège, tache vasculaire), examen de l’oropharynx, recherche de télangiectasies cutanéomuqueuses, de purpura ou d’ecchymoses.",
    SFORL, saisie=multiple("+Recherche d’un traitement anticoagulant", "+Mesure du pouls et de la pression artérielle", "+Examen endonasal après mouchage", "+Recherche de télangiectasies", "Toucher rectal", "Examen du fond d’œil systématique")))
C(Carte("epis-biologie", "87-04", "biologie", "Biologie de base dans une épistaxis", "sort", 1,
    "Épistaxis : bilan biologique indiqué ou non ?",
    ["Indiqué : épistaxis grave, récidivante, anticoagulant ; non : épistaxis bénigne tarie"],
    ["NFS", "INR"],
    "Biologie",
    "Une épistaxis bénigne, tarie par une compression, ne nécessite pas d’examen. En cas d’épistaxis abondante, prolongée ou récidivante, de signes de gravité ou de traitement antithrombotique : NFS et plaquettes, groupe sanguin ABO-Rh et RAI, TP et TCA, INR sous AVK (activité anti-Xa ou dosage spécifique sous anticoagulant oral direct selon le contexte), voire bilan de l’hémostase spécialisé (Willebrand) en cas de saignements récidivants sans cause.",
    SFORL, saisie=tri("Bilan indiqué", "Pas de bilan", a=["Épistaxis abondante avec tachycardie", "Épistaxis sous AVK", "Épistaxis récidivante avec ecchymoses"], b=["Épistaxis de 5 minutes tarie par compression chez un enfant", "Épistaxis unique après grattage du nez", "Petit saignement narinaire par temps sec"])))
C(Carte("epis-imagerie", "87-05", "imagerie", "Imagerie devant une épistaxis", "multi", 2,
    "Quand une imagerie est-elle indiquée devant une épistaxis ?",
    ["Épistaxis grave résistante, suspicion tumorale, traumatisme"],
    ["Angioscanner", "Fibrome nasopharyngien"],
    "Indications de l’imagerie",
    "L’imagerie n’est pas indiquée en première intention. Elle se discute en cas d’épistaxis grave ou récidivante résistant aux tamponnements (angioscanner ou artériographie en vue d’une embolisation), de suspicion de tumeur (épistaxis unilatérale récidivante avec obstruction nasale, notamment chez l’adolescent de sexe masculin : fibrome nasopharyngien ; tumeur maligne naso-sinusienne), ou de traumatisme facial (scanner).",
    COLL, saisie=multiple("+Épistaxis grave résistant aux tamponnements", "+Adolescent avec obstruction nasale unilatérale et épistaxis récidivantes", "+Traumatisme facial", "+Bilan avant embolisation", "Épistaxis bénigne unique de l’enfant", "Épistaxis antérieure tarie par compression")))
C(Carte("epis-embolisation", "87-06", "prises-en-charge", "Radiologie interventionnelle", "truefalse", 2,
    "Embolisation dans l’épistaxis : vrai ou faux ?",
    ["Branches de la carotide externe ; pas les artères ethmoïdales"],
    ["Artère sphénopalatine", "Carotide interne"],
    "Radiologie interventionnelle",
    "L’embolisation sélective, après artériographie, cible les branches terminales de l’artère maxillaire (sphénopalatine), issue de la carotide externe, en cas d’épistaxis grave persistant malgré un tamponnement antéropostérieur. Les artères ethmoïdales, issues de l’artère ophtalmique (carotide interne), ne sont pas embolisables (risque de cécité et d’AVC) : leur saignement relève d’une ligature chirurgicale. La ligature endoscopique de l’artère sphénopalatine est une alternative à l’embolisation.",
    SFORL, saisie=vrai_faux("V L’embolisation cible les branches de la carotide externe | L’embolisation cible les branches de la carotide interne", "V Les artères ethmoïdales ne sont pas embolisées | Les artères ethmoïdales sont la cible habituelle de l’embolisation", "V La ligature endoscopique de l’artère sphénopalatine est une alternative | La ligature de l’artère sphénopalatine est contre-indiquée", "F L’embolisation est le traitement de première intention | L’embolisation est réservée aux échecs du tamponnement", "F L’artère ophtalmique est la cible habituelle de l’embolisation | L’artère ophtalmique n’est jamais embolisée")))
C(Carte("epis-strategie", "87-07", "prises-en-charge", "Stratégie thérapeutique", "order", 1,
    "Classe les étapes du traitement d’une épistaxis persistante.",
    ["Mouchage et compression, méchage et cautérisation, tamponnement antérieur, antéropostérieur, embolisation"],
    ["Compression bidigitale", "Escalade"],
    "Stratégie",
    "La prise en charge est graduée : patient assis penché en avant, mouchage des caillots, compression bidigitale de la partie molle du nez pendant 10 minutes ; méchage avec un coton imbibé d’anesthésique et de vasoconstricteur, puis cautérisation d’une tache vasculaire visible (nitrate d’argent ou électrocoagulation) ; tamponnement antérieur ; tamponnement antéropostérieur (sonde à double ballonnet) ; embolisation ou ligature chirurgicale. En parallèle : évaluation de la gravité, correction de l’hémostase, transfusion si besoin, gestion des antithrombotiques et traitement de la cause.",
    SFORL, saisie=ordre("Mouchage puis compression bidigitale 10 minutes", "Méchage vasoconstricteur et cautérisation", "Tamponnement antérieur", "Tamponnement antéropostérieur", "Embolisation ou ligature artérielle")))
C(Carte("epis-hta", "87-08", "prises-en-charge", "HTA au cours d’une épistaxis", "truefalse", 2,
    "HTA et épistaxis : vrai ou faux ?",
    ["HTA souvent réactionnelle, ne pas la baisser brutalement"],
    ["Anxiété", "Baisse progressive"],
    "Gestion de l’HTA",
    "Une pression artérielle élevée au cours d’une épistaxis est souvent réactionnelle (stress, douleur) ; l’HTA est un facteur aggravant plus qu’une cause. On mesure la pression artérielle, on rassure, on traite la douleur et l’anxiété, et on contrôle le saignement. Un traitement antihypertenseur ne se discute que si l’HTA reste sévère et persistante après ces mesures, avec une baisse progressive, sans chute brutale (risque d’ischémie, surtout chez le sujet âgé ou hypovolémique).",
    SFORL, saisie=vrai_faux("V L’HTA est souvent réactionnelle au stress | L’HTA est la cause de l’épistaxis", "V L’anxiolyse et l’antalgie sont les premières mesures | L’antihypertenseur IV est la première mesure", "V Une baisse tensionnelle brutale est dangereuse | Une baisse tensionnelle brutale est recommandée", "F L’HTA est la cause principale des épistaxis | L’HTA n’est pas la cause principale des épistaxis", "F Un antihypertenseur IV est systématique dès 160 mmHg | Un antihypertenseur IV n’est pas systématique")))
C(Carte("epis-etiologies", "87-09", "etiologies", "Principales étiologies des épistaxis", "match", 1,
    "Associe chaque contexte à la cause d’épistaxis la plus probable.",
    ["Enfant, tache vasculaire : essentielle ; télangiectasies familiales : Rendu-Osler ; adolescent, obstruction : fibrome"],
    ["Tache vasculaire", "Rendu-Osler"],
    "Principales étiologies",
    "L’épistaxis essentielle (rupture de la tache vasculaire de la tache de Kiesselbach, zone antérieure de la cloison) est la plus fréquente, surtout chez l’enfant et l’adulte jeune (grattage, air sec). Causes générales : HTA (facteur aggravant chez l’adulte âgé), traitements antithrombotiques, troubles de l’hémostase (thrombopénie, hémophilie, maladie de Willebrand), maladie de Rendu-Osler (télangiectasies héréditaires). Causes locales : traumatismes, tumeurs (fibrome nasopharyngien du garçon adolescent, cancers naso-sinusiens).",
    COLL, saisie=appariement(("Enfant de 8 ans, tache vasculaire de la cloison", "Épistaxis essentielle"), ("Télangiectasies des lèvres et épistaxis familiales", "Maladie de Rendu-Osler"), ("Garçon de 15 ans, obstruction nasale unilatérale", "Fibrome nasopharyngien"), ("Patient sous AVK avec INR à 6", "Surdosage en anticoagulant"))))
C(Carte("epis-autres", "87-10", "etiologies", "Autres étiologies", "multi", 2,
    "Quelles autres causes peuvent donner une épistaxis ?",
    ["Infection, corps étranger, chirurgie, vascularite, cocaïne, barotraumatisme"],
    ["Enfant", "Vascularite"],
    "Autres étiologies",
    "Autres causes : infections (rhinite, grippe, fièvre typhoïde), corps étranger nasal chez l’enfant (rhinorrhée unilatérale fétide), chirurgie et gestes nasaux (sonde nasogastrique, intubation), barotraumatisme, inhalation de cocaïne, granulomatose avec polyangéite et autres vascularites, intoxication par anticoagulants raticides, insuffisance hépatique, insuffisance rénale (thrombopathie urémique).",
    COLL, saisie=multiple("+Corps étranger nasal chez l’enfant", "+Granulomatose avec polyangéite", "+Prise de cocaïne nasale", "+Pose d’une sonde nasogastrique", "Hypothyroïdie", "Diabète équilibré")))
C(Carte("epis-tamponnement-ant", "87-11", "prises-en-charge", "Tamponnement antérieur", "multi", 1,
    "Quels principes du tamponnement antérieur sont exacts ?",
    ["Anesthésie locale, mèche le long du plancher, 24 à 48 h, résorbable si trouble de l’hémostase"],
    ["Direction horizontale", "Si troubles de l’hémostase"],
    "Tamponnement antérieur",
    "Après mouchage, anesthésie locale et vasoconstriction, on introduit horizontalement, le long du plancher de la fosse nasale (et non vers le haut), une mèche grasse ou un tampon expansif (type Merocel), laissé en place 24 à 48 heures. En cas de trouble de l’hémostase ou d’anticoagulant, on préfère un matériel résorbable qui évite le resaignement à l’ablation. L’antibioprophylaxie n’est pas systématique pour un tamponnement de courte durée.",
    SFORL, saisie=multiple("+Anesthésie locale préalable", "+Introduction le long du plancher nasal", "+Maintien 24 à 48 heures", "+Matériel résorbable si trouble de l’hémostase", "Introduction verticale vers la lame criblée", "Retrait au bout de 15 minutes")))
C(Carte("epis-tamponnement-ap", "87-12", "prises-en-charge", "Tamponnement antéropostérieur", "truefalse", 2,
    "Tamponnement antéropostérieur : vrai ou faux ?",
    ["Sonde à double ballonnet, hospitalisation, surveillance"],
    ["Double ballonnet", "Nécrose narinaire"],
    "Tamponnement antéropostérieur",
    "En cas d’échec du tamponnement antérieur ou d’épistaxis postérieure, on réalise un tamponnement antéropostérieur, le plus souvent par sonde à double ballonnet : le ballonnet postérieur est gonflé dans le nasopharynx et plaqué contre les choanes, puis le ballonnet antérieur dans la fosse nasale. Il impose une hospitalisation et une surveillance (malaise vagal, désaturation, nécrose de l’aile du nez ou de la columelle, sinusite), pendant 24 à 48 heures. En cas d’échec : embolisation ou ligature.",
    SFORL, saisie=vrai_faux("V Il utilise souvent une sonde à double ballonnet | Il utilise une simple mèche antérieure", "V Il impose une hospitalisation | Il se gère en ambulatoire", "V Il expose à une nécrose narinaire | Il est sans risque local", "F Il se pratique en première intention à domicile | Il se pratique à l’hôpital", "F Le ballonnet postérieur se gonfle dans l’oropharynx sous la luette | Le ballonnet postérieur se gonfle dans le cavum")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "epis-def": "edn-087-01-v55",
    "epis-etiologies": "edn-087-09-v55"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("epis-v-strat", "087-07", "prises-en-charge", "Stratégie devant une épistaxis", "single", 4,
    "Épistaxis antérieure de faible abondance : premier geste ?",
    ["Mouchage puis compression bidigitale"],
    ["Caillots", "Narines", "Dix minutes"],
    "Geste simple",
    "Épistaxis : évaluer la gravité (constantes, abondance, terrain, anticoagulants). Premier geste : mouchage des caillots puis compression bidigitale des ailes du nez 10 minutes, tête penchée en avant. En cas d’échec : méchage antérieur (± vasoconstricteur), cautérisation d’un point visible, puis tamponnement antéro-postérieur, embolisation ou ligature.",
    SFORL, saisie=unique("+Mouchage puis compression bidigitale", "Tamponnement antéro-postérieur par sonde", "Embolisation artérielle sélective", "Ligature de l’artère sphénopalatine")))
C(Carte("epis-v-tamp", "087-11", "prises-en-charge", "Tamponnement antérieur", "single", 5,
    "Tamponnement antérieur non résorbable pour épistaxis : durée habituelle ?",
    ["24 à 48 heures"],
    ["Mèche", "Retrait", "Infection"],
    "Durée",
    "Tamponnement antérieur : sous anesthésie locale, mèche ou tampon expansif glissé le long du plancher des fosses nasales, laissé 24 à 48 heures. Les mèches résorbables sont préférées en cas de trouble de l’hémostase. Au-delà, risque infectieux (choc toxique) : discuter une antibioprophylaxie si prolongé.",
    SFORL, saisie=unique("+24 à 48 heures", "2 à 3 heures", "7 à 10 jours", "3 à 4 semaines")))
C(Carte("epis-w-diff", "087-02", "signes", "Diagnostic différentiel de l’épistaxis", "single", 6,
    "Sang rouge rejeté lors d’efforts de toux : diagnostic à évoquer devant une fausse épistaxis ?",
    ["Hémoptysie"],
    ["Voies aériennes basses", "Toux", "Expectoration"],
    "Origine sous-glottique",
    "Diagnostics différentiels de l’épistaxis : hémoptysie (sang émis lors de la toux), hématémèse (vomissement), saignement buccal ou pharyngé. L’examen endonasal localise l’origine.",
    COLL, saisie=unique("+Hémoptysie", "Hématémèse", "Gingivorragie", "Saignement d’une amygdale après amygdalectomie")))
C(Carte("epis-w-grav", "087-03", "signes", "Examen devant une épistaxis", "single", 6,
    "Épistaxis : premier élément de gravité à apprécier à l’examen ?",
    ["Retentissement hémodynamique"],
    ["Pouls", "Pression artérielle", "Pâleur"],
    "Tolérance",
    "Gravité d’une épistaxis : retentissement hémodynamique (pouls, PA, pâleur, sueurs), abondance, durée, caractère bilatéral ou postérieur, terrain (anticoagulants, coagulopathie), récidive.",
    SFORL, saisie=unique("+Retentissement hémodynamique", "Couleur du sang", "Côté du saignement", "Température corporelle mesurée au tympan")))
C(Carte("epis-w-bio", "087-04", "biologie", "Biologie de l’épistaxis", "single", 6,
    "Épistaxis sous antivitamine K : examen biologique indispensable ?",
    ["INR"],
    ["Anticoagulant", "Surdosage", "Hémostase"],
    "Contrôle du traitement",
    "Épistaxis grave ou sous anticoagulant : NFS-plaquettes, groupe-Rhésus-RAI, hémostase (TP/INR sous AVK, TCA). Pas de bilan pour une épistaxis bénigne isolée.",
    SFORL, saisie=unique("+INR", "Troponine", "D-dimères", "Électrophorèse des protéines sériques")))
C(Carte("epis-w-rendu", "087-09", "etiologies", "Étiologies des épistaxis", "single", 6,
    "Épistaxis récidivantes, télangiectasies des lèvres, antécédent familial : diagnostic ?",
    ["Maladie de Rendu-Osler"],
    ["Télangiectasies hémorragiques héréditaires", "Autosomique dominante", "Malformations artérioveineuses"],
    "Cause génétique",
    "Maladie de Rendu-Osler : télangiectasies cutanéomuqueuses, épistaxis récidivantes, malformations artérioveineuses viscérales (poumon, foie, cerveau), transmission autosomique dominante.",
    COLL, saisie=unique("+Maladie de Rendu-Osler", "Hémophilie A", "Fibrome nasopharyngien", "Hypertension artérielle essentielle mal contrôlée")))
C(Carte("epis-w-def", "087-01", "signes", "Définition de l’épistaxis", "single", 6,
    "Épistaxis : définition ?",
    ["Saignement des fosses nasales"],
    ["Nez", "Hémorragie", "Cavités"],
    "Origine anatomique",
    "Épistaxis : écoulement de sang provenant des fosses nasales (ou des sinus), extériorisé par les narines et/ou le pharynx. Le plus souvent antérieur, à partir de la tache vasculaire.",
    COLL, saisie=unique("+Saignement des fosses nasales", "Saignement des gencives", "Sang dans les crachats", "Écoulement de sang par le conduit auditif externe")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("epis-u-st1", "087-07", "prises-en-charge", "Stratégie dans l’épistaxis", "order", 5,
    "Épistaxis antérieure persistante : ordonne la prise en charge.",
    ["Mouchage et compression", "Méchage anesthésique", "Cautérisation du point", "Tamponnement antérieur"],
    ["Graduation", "Étapes", "Tache rubis"],
    "Escalade",
    "La prise en charge est graduée : mouchage puis compression bidigitale 10 minutes, méchage avec un coton imbibé d’anesthésique et vasoconstricteur, cautérisation d’une tache vasculaire visible, tamponnement antérieur, puis tamponnement postérieur ou sonde à double ballonnet, embolisation ou ligature.",
    SFORL, saisie=ordre("Mouchage et compression bidigitale", "Méchage anesthésique et vasoconstricteur", "Cautérisation du point vasculaire", "Tamponnement antérieur")))
C(Carte("epis-u-st2", "087-07", "prises-en-charge", "Épistaxis postérieure", "single", 5,
    "Épistaxis postérieure persistante malgré tamponnement antérieur : dispositif suivant ?",
    ["Sonde à double ballonnet"],
    ["Postérieur", "Choanes", "Gonflement"],
    "Niveau suivant",
    "Après échec du tamponnement antérieur : tamponnement postérieur ou sonde à double ballonnet ; en cas d’échec, embolisation ou ligature artérielle.",
    SFORL, saisie=unique("+Sonde à double ballonnet", "Compression bidigitale de 2 minutes", "Corticoïdes en spray nasal", "Lavage au sérum physiologique")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("epis-s-dd1", "087-02", "signes", "Origine nasale", "single", 5,
    "Saignement par la bouche : signe orientant vers une épistaxis postérieure ?",
    ["Sang derrière le voile du palais"],
    ["Oropharynx", "Examen", "Fausse hématémèse"],
    "Différentiel",
    "Un écoulement de sang en arrière du voile à l’examen de l’oropharynx oriente vers une origine nasale postérieure ; le sang dégluti peut être vomi (fausse hématémèse) ou inhalé (fausse hémoptysie) ; l’examen endonasal localise l’origine.",
    SFORL, saisie=unique("+Sang derrière le voile du palais", "Toux productive avec sang aéré et spumeux", "Vomissement de sang noir", "Méléna associé")))
C(Carte("epis-s-dd2", "087-02", "signes", "Fausse hématémèse", "single", 5,
    "Vomissement de sang chez un patient au saignement nasal nocturne : hypothèse ?",
    ["Épistaxis déglutie"],
    ["Fosses nasales", "Dégluti", "Nuit"],
    "Différentiel",
    "Une épistaxis postérieure déglutie peut être vomie et simuler une hématémèse ; examen de l’oropharynx et endoscopie nasale avant d’envisager une endoscopie digestive.",
    SFORL, saisie=unique("+Épistaxis déglutie", "Ulcère gastroduodénal", "Varices œsophagiennes", "Syndrome de Mallory-Weiss")))
C(Carte("epis-s-int1", "087-03", "signes", "Terrain de l’épistaxis", "multi", 5,
    "Épistaxis : éléments de terrain à rechercher à l’interrogatoire ?",
    ["Anticoagulants ou antiagrégants", "HTA", "Maladie de Rendu-Osler", "Trouble de l’hémostase"],
    ["Traitements", "Tension", "Télangiectasies", "Coagulation"],
    "Interrogatoire",
    "Interrogatoire : abondance, côté, durée, récidives, traitements (anticoagulants, antiagrégants), HTA, troubles de l’hémostase, maladie de Rendu-Osler, chirurgie nasale récente, traumatisme ; examen : retentissement hémodynamique, caractère antérieur ou postérieur.",
    SFORL, saisie=multiple("+Anticoagulants ou antiagrégants", "+HTA", "+Maladie de Rendu-Osler", "+Trouble de l’hémostase", "Allergie aux pollens", "Vaccination récente")))
C(Carte("epis-s-int2", "087-03", "signes", "Épistaxis antérieure", "single", 5,
    "Épistaxis : zone la plus souvent responsable d’un saignement antérieur ?",
    ["Tache vasculaire"],
    ["Kiesselbach", "Cloison", "Antérieur"],
    "Examen",
    "La majorité des épistaxis sont antérieures, issues de la tache vasculaire (zone de Kiesselbach) de la cloison ; après mouchage et méchage anesthésique, l’examen endonasal localise le saignement.",
    SFORL, saisie=unique("+Tache vasculaire", "Artère sphénopalatine", "Cornet inférieur", "Sinus maxillaire")))
C(Carte("epis-s-tamp1", "087-11", "prises-en-charge", "Matériel de tamponnement", "single", 5,
    "Tamponnement antérieur : comment éviter le resaignement à l’ablation ?",
    ["Mèche résorbable"],
    ["Ablation", "Muqueuse", "Hémostatique"],
    "Tamponnement",
    "Tamponnement antérieur : après mouchage et anesthésie locale, mèche ou tampon expansif glissé le long du plancher des fosses nasales ; un matériel résorbable évite le resaignement à l’ablation ; antibioprophylaxie seulement si tamponnement prolongé.",
    SFORL, saisie=unique("+Mèche résorbable", "Mèche de coton sèche", "Coton hydrophile simple", "Ballonnet postérieur")))
C(Carte("epis-s-tamp2", "087-11", "prises-en-charge", "Antibioprophylaxie", "single", 5,
    "Tamponnement antérieur de 48 heures : antibioprophylaxie ?",
    ["Non, sauf si durée prolongée"],
    ["Durée", "Choc toxique", "Indication"],
    "Prescription",
    "L’antibioprophylaxie n’est pas systématique pour un tamponnement de courte durée ; elle se discute si le tamponnement est prolongé.",
    SFORL, saisie=unique("+Non, sauf si durée prolongée", "Oui, amoxicilline 10 jours", "Oui, fluoroquinolone 5 jours", "Non, sauf chez l’hypertendu")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("epis-j-bio1", "087-04", "biologie", "Épistaxis grave : bilan", "multi", 4,
    "Épistaxis grave : examens biologiques de base ?",
    ["Hémogramme", "Groupe et RAI", "TP et TCA"],
    ["Retentissement", "Transfusion", "Hémostase"],
    "Bilan",
    "Bilan biologique d’une épistaxis grave, récidivante ou sous anticoagulant : hémogramme, groupe et RAI, TP-TCA (INR sous AVK, dosage spécifique sous anticoagulant oral direct selon le contexte), voire bilan de l’hémostase spécialisé (Willebrand) si récidives ; aucun bilan pour une épistaxis bénigne isolée.",
    SFORL, saisie=multiple("+Hémogramme", "+Groupe et RAI", "+TP et TCA", "Troponine", "Lipasémie")))
C(Carte("epis-j-bio2", "087-04", "biologie", "Épistaxis bénigne", "single", 4,
    "Épistaxis antérieure bénigne isolée chez l’enfant : bilan ?",
    ["Aucun examen"],
    ["Bénin", "Tache vasculaire", "Isolée"],
    "Indication",
    "Une épistaxis antérieure bénigne isolée de l’enfant (tache vasculaire) ne justifie pas de bilan biologique.",
    SFORL, saisie=unique("+Aucun examen", "Bilan d’hémostase", "Scanner des sinus", "Myélogramme")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("epis-f-et1", "087-09", "etiologies", "Épistaxis : tumeur", "single", 6,
    "Épistaxis unilatérale récidivante avec obstruction nasale chez un adolescent : cause ?",
    ["Fibrome nasopharyngien"],
    ["Garçon", "Vascularisé"],
    "Tumeur",
    "Épistaxis : essentielle (tache vasculaire de la zone antérieure de la cloison) chez l’enfant, HTA facteur aggravant chez l’adulte âgé, troubles de l’hémostase et anticoagulants, Rendu-Osler, traumatismes, tumeurs (fibrome nasopharyngien du garçon pubère, cancers naso-sinusiens).",
    SFORL, saisie=unique("+Fibrome nasopharyngien", "Tache vasculaire", "Maladie de Rendu-Osler", "HTA")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("epis-b-def2", "087-01", "maladies", "Tache vasculaire", "single", 5,
    "Épistaxis antérieure : origine habituelle ?",
    ["Tache vasculaire"],
    ["Kiesselbach", "Cloison"],
    "Site",
    "L’épistaxis antérieure naît de la tache vasculaire (Kiesselbach) de la cloison.",
    SFORL, saisie=unique("+Tache vasculaire", "Artère sphénopalatine", "Cornet inférieur", "Nasopharynx")))
C(Carte("epis-b-def3", "087-01", "maladies", "Épistaxis postérieure", "single", 5,
    "Saignement nasal s’écoulant surtout dans la gorge : type ?",
    ["Postérieure"],
    ["Sphénopalatine", "Déglutition"],
    "Type",
    "L’épistaxis postérieure s’écoule dans le pharynx, souvent plus abondante.",
    SFORL, saisie=unique("+Postérieure", "Antérieure", "Unilatérale bénigne", "Vestibulaire")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("epis-t-hta1", "087-08", "prises-en-charge", "HTA et épistaxis", "truefalse", 4,
    "Épistaxis hypertensive : place de l’antihypertenseur ?",
    ["Évaluer"],
    ["Réactionnelle", "Anxiété"],
    "Prise en charge",
    "Une pression artérielle élevée au cours d’une épistaxis est souvent réactionnelle (stress, douleur) ; l’HTA est un facteur aggravant plus qu’une cause. On mesure la pression artérielle, on traite la douleur et l’anxiété ; un traitement antihypertenseur ne se discute que si l’HTA reste sévère et persistante après ces mesures.",
    SFORL, saisie=vrai_faux("V HTA souvent réactionnelle | HTA habituellement la cause", "V Traiter d’abord la douleur et l’anxiété | Antihypertenseur IV d’emblée", "V Antihypertenseur si HTA sévère persistante | Antihypertenseur dès 140 mmHg")))
C(Carte("epis-t-hta2", "087-08", "prises-en-charge", "Antihypertenseur dans l’épistaxis", "single", 4,
    "Épistaxis : quand traiter l’HTA ?",
    ["HTA sévère persistante"],
    ["Douleur", "Anxiolyse"],
    "Prise en charge",
    "Le traitement antihypertenseur ne se discute que si l’HTA reste sévère et persistante après le traitement de la douleur et de l’anxiété.",
    SFORL, saisie=unique("+HTA sévère persistante", "PA > 140/90", "Saignement antérieur de faible abondance", "Âge > 50 ans")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("epis-o-img1", "087-05", "imagerie", "Épistaxis et imagerie", "multiple", 4,
    "Épistaxis : quand demander une imagerie ?",
    ["Adolescent masculin avec obstruction nasale", "Suspicion de tumeur naso-sinusienne", "Avant embolisation"],
    ["Fibrome", "Angioscanner"],
    "Indications",
    "L’imagerie n’est pas indiquée en 1re intention. Scanner ou IRM si épistaxis unilatérale récidivante avec obstruction nasale (fibrome nasopharyngien, surtout chez l’adolescent de sexe masculin ; tumeur maligne naso-sinusienne) ; angioscanner ou artériographie avant embolisation ou après traumatisme.",
    SFORL, saisie=multiple("+Adolescent masculin avec obstruction nasale", "+Suspicion de tumeur naso-sinusienne", "+Avant embolisation", "Premier saignement antérieur de l’enfant", "Épistaxis sous anticoagulant équilibré")))
C(Carte("epis-o-eti1", "087-10", "etiologies", "Épistaxis : causes générales", "multiple", 4,
    "Épistaxis : causes générales ?",
    ["Insuffisance hépatique", "Insuffisance rénale", "Intoxication aux raticides", "Fièvre typhoïde"],
    ["Hémostase", "Infection"],
    "Étiologies",
    "Causes locales : traumatismes, gestes nasaux, corps étranger (rhinorrhée unilatérale fétide chez l’enfant), tumeurs. Causes générales : HTA (facteur aggravant), troubles de l’hémostase (anticoagulants, raticides, insuffisance hépatique ou rénale, hémopathies), maladie de Rendu-Osler, infections (fièvre typhoïde, grippe).",
    COLL, saisie=multiple("+Insuffisance hépatique", "+Insuffisance rénale", "+Intoxication aux raticides", "+Fièvre typhoïde", "Hypothyroïdie fruste", "Carence en vitamine D")))
C(Carte("epis-o-eti2", "087-10", "etiologies", "Épistaxis unilatérale de l’enfant", "unique", 3,
    "Enfant : épistaxis et rhinorrhée unilatérale fétide. Évoquer ?",
    ["Corps étranger"],
    ["Narine", "Odeur"],
    "Enfant",
    "Rhinorrhée unilatérale purulente et fétide, parfois sanglante, chez un jeune enfant : corps étranger nasal jusqu’à preuve du contraire ; extraction sous contrôle visuel.",
    COLL, saisie=unique("+Corps étranger", "Rhinite allergique", "Fibrome nasopharyngien", "Maladie de Rendu-Osler")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("epis-l-emb1", "087-06", "prises-en-charge", "Embolisation de l’épistaxis", "truefalse", 4,
    "Épistaxis : quelles artères emboliser, vrai ou faux ?",
    ["Évaluer"],
    ["Saignement", "Carotide"],
    "Principe",
    "L’embolisation, après artériographie, des branches de la carotide externe (artère sphéno-palatine) est indiquée en cas d’épistaxis grave persistant malgré un tamponnement antéropostérieur. Les artères ethmoïdales, issues de la carotide interne (ophtalmique), ne sont pas embolisées (risque de cécité) : leur saignement relève d’une ligature chirurgicale.",
    SFORL, saisie=vrai_faux("V Branches de la carotide externe | Branches de la carotide interne", "V Ethmoïdales : ligature chirurgicale | Ethmoïdales : embolisation de routine", "V Après échec du tamponnement postérieur | Avant le premier tamponnement")))
C(Carte("epis-l-emb2", "087-06", "complications", "Risque de l’embolisation", "unique", 4,
    "Embolisation des artères ethmoïdales : risque redouté ?",
    ["Cécité"],
    ["Ophtalmique", "Carotide"],
    "Risque",
    "Les artères ethmoïdales naissent de l’artère ophtalmique (carotide interne) : leur embolisation expose à la cécité et à l’AVC ; leur saignement relève d’une ligature chirurgicale.",
    SFORL, saisie=unique("+Cécité", "Surdité", "Paralysie faciale", "Anosmie")))
C(Carte("epis-l-tap1", "087-12", "prises-en-charge", "Tamponnement antéropostérieur", "order", 3,
    "Sonde à double ballonnet : étapes ?",
    ["Introduction par la narine", "Ballonnet postérieur gonflé", "Traction contre les choanes", "Ballonnet antérieur gonflé"],
    ["Saignement", "Cavum"],
    "Pose",
    "En cas d’épistaxis postérieure persistante, on réalise un tamponnement antéropostérieur : sonde introduite par la narine, ballonnet postérieur gonflé dans le cavum et plaqué contre les choanes par traction, puis le ballonnet antérieur dans la fosse nasale ; laissé 24 à 48 heures. Risques : malaise vagal, désaturation, nécrose.",
    SFORL, saisie=ordre("Introduction par la narine", "Ballonnet postérieur gonflé", "Traction contre les choanes", "Ballonnet antérieur gonflé")))
C(Carte("epis-l-tap2", "087-12", "prises-en-charge", "Durée et risques du tamponnement", "multiple", 3,
    "Tamponnement antéropostérieur : risques ?",
    ["Malaise vagal", "Désaturation", "Nécrose narinaire"],
    ["Saignement", "Cavum"],
    "Risques",
    "Le tamponnement antéropostérieur est laissé 24 à 48 heures, sous surveillance hospitalière : malaise vagal à la pose, désaturation (surtout chez le sujet âgé ou insuffisant respiratoire), nécrose narinaire, infection (sinusite).",
    SFORL, saisie=multiple("+Malaise vagal", "+Désaturation", "+Nécrose narinaire", "Surdité de perception", "Paralysie faciale")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("epis-p-cli1", "087-03", "signes", "Gravité d’une épistaxis", "multiple", 3,
    "Épistaxis : éléments de gravité ?",
    ["Retentissement hémodynamique", "Caractère bilatéral", "Traitement anticoagulant"],
    ["Nez", "Saignement"],
    "Gravité",
    "Gravité : abondance, retentissement hémodynamique, caractère bilatéral ou postérieur, récidive, terrain (anticoagulants, troubles de l’hémostase, HTA). La majorité des épistaxis sont antérieures (tache vasculaire), rechercher chirurgie nasale récente.",
    SFORL, saisie=multiple("+Retentissement hémodynamique", "+Caractère bilatéral", "+Traitement anticoagulant", "Âge de moins de 20 ans", "Saignement par une narine antérieure isolé")))
C(Carte("epis-p-cli2", "087-03", "prises-en-charge", "Épistaxis antérieure", "order", 3,
    "Épistaxis antérieure : ordonnez la conduite.",
    ["Mouchage des caillots", "Compression bidigitale 10 min", "Méchage anesthésique", "Tamponnement si échec"],
    ["Nez", "Hémostase"],
    "Démarche",
    "Mouchage des caillots, compression bidigitale 10 minutes tête penchée en avant, méchage anesthésique et vasoconstricteur pour localiser, puis tamponnement antérieur si échec ; cautérisation d’une tache vasculaire.",
    SFORL, saisie=ordre("Mouchage des caillots", "Compression bidigitale 10 min", "Méchage anesthésique", "Tamponnement si échec")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("epis-n2-trt1", "087-07", "prises-en-charge", "Stratégie graduée de l’épistaxis", "multiple", 3,
    "Épistaxis : mesures de la prise en charge graduée ?",
    ["Patient assis penché en avant", "Cautérisation au nitrate d’argent", "Correction de l’hémostase"],
    ["Nez", "Saignement"],
    "Traitement",
    "Prise en charge graduée : évaluation de la gravité, patient assis penché en avant, compression, méchage, cautérisation (nitrate d’argent), tamponnement, puis embolisation ou ligature ; correction de l’hémostase, transfusion si besoin.",
    SFORL, saisie=multiple("+Patient assis penché en avant", "+Cautérisation au nitrate d’argent", "+Correction de l’hémostase", "Tête en hyperextension", "Décubitus dorsal strict")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("epis-r2-tam1", "087-11", "prises-en-charge", "Tamponnement antérieur", "order", 2,
    "Épistaxis : ordonnez les étapes du tamponnement antérieur.",
    ["Ordre"],
    ["Nez", "Méchage"],
    "Technique",
    "Après mouchage (évacuer les caillots) et anesthésie locale vasoconstrictrice, tampon expansif (ou mèche) glissé le long du plancher des fosses nasales, laissé 24-48 h. L’antibioprophylaxie n’est pas systématique pour un tamponnement de courte durée. Si échec : tamponnement postérieur (sonde à ballonnets).",
    SFORL, saisie=ordre("Mouchage des caillots", "Anesthésie vasoconstrictrice locale", "Tampon le long du plancher", "Contrôle de l’arrêt du saignement")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("epis-s2-ddx1", "087-02", "signes", "Épistaxis : diagnostic différentiel", "truefalse", 3,
    "Épistaxis et diagnostics différentiels : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nez", "Saignement"],
    "Différentiel",
    "Diagnostics différentiels : hémoptysie, hématémèse, saignement buccal. Le sang d’une épistaxis postérieure peut être dégluti ou inhalé ; l’examen de l’oropharynx montrant un écoulement en arrière du voile oriente vers une origine nasale. L’examen endonasal (endoscopie nasale) localise l’origine avant d’envisager une endoscopie digestive.",
    SFORL, saisie=vrai_faux("V Sang derrière le voile : origine nasale | Sang derrière le voile : origine gastrique", "V Endoscopie nasale d’abord | Endoscopie digestive d’abord", "V Sang dégluti trompeur | Sang dégluti sans conséquence")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("epis-y2-eti1", "087-10", "etiologies", "Causes d’épistaxis", "match", 3,
    "Associer chaque contexte à la cause d’épistaxis évoquée.",
    ["Appariement"],
    ["Nez", "Saignement"],
    "Contexte",
    "Autres étiologies : corps étranger (rhinorrhée unilatérale fétide chez l’enfant, extraction sous contrôle visuel), maladie de Rendu-Osler (télangiectasies, épistaxis récidivantes), fibrome nasopharyngien (adolescent masculin), traumatismes et gestes nasaux, troubles de l’hémostase (thrombopathie urémique, anticoagulants).",
    SFORL, saisie=appariement(("Enfant, rhinorrhée unilatérale fétide", "Corps étranger"), ("Télangiectasies labiales", "Rendu-Osler"), ("Adolescent, obstruction nasale", "Fibrome nasopharyngien"), ("Insuffisance rénale chronique", "Thrombopathie urémique"))))

# --- couverture 2026-12 (vague 33) ---
C(Carte("epis-a3-post1", "087-01", "signes", "Épistaxis postérieure", "unique", 2,
    "Épistaxis : écoulement surtout pharyngé, signe de quel type ?",
    ["Postérieure"],
    ["Saignement", "Gorge"],
    "Type",
    "Épistaxis : saignement des fosses nasales extériorisé par les narines et/ou le pharynx ; antérieure (tache vasculaire) ou postérieure (écoulement pharyngé) ; gravité liée à l’abondance, à la répétition et au terrain ; diagnostic différentiel : hémoptysie, hématémèse, saignement du nasopharynx.",
    SFORL, saisie=unique("+Postérieure", "Antérieure par tache vasculaire", "Unilatérale de la cloison", "Capillaire diffuse bénigne")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("epis-b3-aod1", "087-04", "biologie", "Épistaxis sous anticoagulant direct", "unique", 3,
    "Épistaxis grave sous AOD : dosage spécifique possible ?",
    ["Activité anti-Xa"],
    ["Saignement", "Anticoagulant"],
    "Dosage",
    "Épistaxis : pas d’examen pour une épistaxis antérieure bénigne (tache vasculaire) ; si grave, récidivante ou sous antithrombotique : hémogramme, groupe-RAI, hémostase (TP, TCA), INR sous AVK, dosage spécifique sous anticoagulant oral direct selon le contexte (activité anti-Xa), voire bilan de l’hémostase spécialisé.",
    SFORL, saisie=unique("+Activité anti-Xa", "INR", "Fibrinogène", "D-dimères et produits de dégradation")))
C(Carte("epis-b3-rendu1", "087-09", "maladies", "Maladie de Rendu-Osler", "multiple", 2,
    "Maladie de Rendu-Osler : caractéristiques ?",
    ["Télangiectasies cutanéo-muqueuses", "Malformations artérioveineuses viscérales", "Transmission autosomique dominante"],
    ["Nez", "Génétique"],
    "Caractéristiques",
    "Causes locales (tache vasculaire chez l’enfant et l’adulte jeune, traumatisme, fibrome nasopharyngien de l’adolescent, cancers naso-sinusiens) et générales (HTA, facteur aggravant chez l’adulte âgé ; troubles de l’hémostase, anticoagulants ; maladie de Rendu-Osler : télangiectasies, épistaxis récidivantes, malformations artérioveineuses viscérales, transmission autosomique dominante).",
    SFORL, saisie=multiple("+Télangiectasies cutanéo-muqueuses", "+Malformations artérioveineuses viscérales", "+Transmission autosomique dominante", "Transmission liée à l’X", "Thrombopénie habituelle")))
C(Carte("epis-b3-int1", "087-03", "signes", "Épistaxis : interrogatoire", "multiple", 2,
    "Épistaxis : éléments d’interrogatoire ?",
    ["Chirurgie nasale récente", "Traitement antithrombotique", "Récidives"],
    ["Nez", "Saignement"],
    "Interrogatoire",
    "Interrogatoire : antécédents (HTA, troubles de l’hémostase, chirurgie nasale récente), traitements antithrombotiques, durée et abondance, côté, récidives ; examen : gravité (retentissement hémodynamique), mouchage, vasoconstricteur pour localiser ; la majorité des épistaxis sont antérieures (zone de Kiesselbach).",
    SFORL, saisie=multiple("+Chirurgie nasale récente", "+Traitement antithrombotique", "+Récidives", "Vaccinations à jour", "Groupe sanguin des parents")))
C(Carte("epis-b3-pec1", "087-07", "prises-en-charge", "Épistaxis : mesures associées", "multiple", 2,
    "Épistaxis grave : mesures associées au geste local ?",
    ["Gestion des antithrombotiques", "Transfusion si besoin", "Traitement de la cause"],
    ["Saignement", "Urgence"],
    "Mesures",
    "La prise en charge est graduée : évaluer la gravité, patient assis penché en avant, mouchage et compression bidigitale, méchage ou tamponnement antérieur, puis ballonnet postérieur, puis embolisation ou ligature ; associées : voie veineuse, transfusion si besoin, gestion des antithrombotiques, contrôle tensionnel, traitement de la cause.",
    SFORL, saisie=multiple("+Gestion des antithrombotiques", "+Transfusion si besoin", "+Traitement de la cause", "Position allongée tête en arrière", "Aspirine antalgique")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("epis-e3-hta1", "087-08", "prises-en-charge", "Épistaxis et HTA", "truefalse", 2,
    "Épistaxis et pression artérielle élevée : conduite, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nez", "Pression artérielle"],
    "HTA",
    "Épistaxis et HTA : l’HTA est souvent réactionnelle (stress, douleur) ; ne pas la baisser brutalement ; traiter d’abord le saignement (compression, méchage), rassurer, antalgie, anxiolytique si besoin ; antihypertenseur seulement si HTA sévère persistante, avec contrôle progressif ; l’HTA favorise la persistance du saignement.",
    SFORL, saisie=vrai_faux("V Souvent réactionnelle | Cause habituelle de l’épistaxis", "V Traiter d’abord le saignement | Baisser d’abord la PA rapidement", "F Baisse brutale recommandée | Baisse brutale à éviter")))
C(Carte("epis-e3-cau1", "087-10", "etiologies", "Épistaxis : causes locales", "match", 2,
    "Contexte d’épistaxis et cause : appariez.",
    ["Appariement"],
    ["Nez", "Saignement"],
    "Causes",
    "Causes d’épistaxis : essentielle (tache vasculaire, la plus fréquente), traumatique (grattage, fracture), tumorale (fibrome nasopharyngien de l’adolescent masculin, cancer des fosses nasales), corps étranger (enfant, rhinorrhée unilatérale fétide), maladie de Rendu-Osler (télangiectasies), troubles de l’hémostase, anticoagulants, granulomatose avec polyangéite.",
    SFORL, saisie=appariement(("Adolescent, obstruction nasale unilatérale", "Fibrome nasopharyngien"), ("Enfant, rhinorrhée fétide unilatérale", "Corps étranger"), ("Télangiectasies labiales", "Maladie de Rendu-Osler"), ("Croûtes nasales et atteinte rénale", "Granulomatose avec polyangéite"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("epis-g3-bio1", "087-04", "biologie", "Épistaxis récidivante : bilan", "multiple", 2,
    "Épistaxis récidivantes de l’adulte : examens biologiques ?",
    ["NFS-plaquettes", "TP et TCA", "Groupe et RAI si grave"],
    ["Nez", "Saignement"],
    "Bilan",
    "Épistaxis : pas de bilan si épistaxis antérieure bénigne isolée ; bilan si grave, récidivante ou sous antithrombotique : NFS-plaquettes, TP-INR, TCA, groupe-RAI si grave, facteur Willebrand selon contexte, fonction rénale ; récidives : rechercher une maladie de Rendu-Osler, une tumeur.",
    SFORL, saisie=multiple("+NFS-plaquettes", "+TP et TCA", "+Groupe et RAI si grave", "D-dimères", "Troponine")))
C(Carte("epis-g3-ro1", "087-03", "maladies", "Épistaxis : maladie de Rendu-Osler", "unique", 3,
    "Épistaxis récidivantes, télangiectasies, antécédent familial : diagnostic ?",
    ["Maladie de Rendu-Osler"],
    ["Nez", "Génétique"],
    "Diagnostic",
    "Maladie de Rendu-Osler (télangiectasie hémorragique héréditaire, autosomique dominante) : épistaxis spontanées récidivantes, télangiectasies cutanéo-muqueuses (lèvres, langue, doigts), malformations artério-veineuses viscérales (poumon, foie, cerveau), antécédent familial (critères de Curaçao).",
    COLL, saisie=unique("+Maladie de Rendu-Osler", "Maladie de Willebrand acquise", "Granulomatose avec polyangéite", "Hémophilie A mineure")))
C(Carte("epis-g3-gr1", "087-07", "prises-en-charge", "Épistaxis grave : traitement de recours", "multiple", 3,
    "Épistaxis grave rebelle aux tamponnements : traitements de recours ?",
    ["Coagulation de l’artère sphénopalatine", "Embolisation artérielle"],
    ["Nez", "Hémorragie"],
    "Recours",
    "Épistaxis grave persistante malgré méchage antérieur et tamponnement postérieur (sonde à double ballonnet) : ligature ou coagulation endoscopique de l’artère sphénopalatine, embolisation artérielle (carotide externe), ligature des artères ethmoïdales ; correction des troubles de l’hémostase, transfusion si besoin.",
    SFORL, saisie=multiple("+Coagulation de l’artère sphénopalatine", "+Embolisation artérielle", "Cautérisation chimique de la tache vasculaire", "Antibiothérapie générale")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("epis-h3-def1", "087-01", "signes", "Épistaxis : définition", "truefalse", 1,
    "Épistaxis : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nez", "Sang"],
    "Définition",
    "Épistaxis : écoulement de sang provenant des fosses nasales, extériorisé par le nez ou déglutie ; l’épistaxis antérieure naît de la tache vasculaire (Kiesselbach) ; gravité liée à l’abondance, à la répétition et au terrain ; diagnostic différentiel : hémoptysie, hématémèse.",
    SFORL, saisie=vrai_faux("V Antérieure : tache vasculaire de Kiesselbach | Antérieure : artère sphénopalatine", "V Gravité liée à l’abondance et à la répétition | Gravité liée à la couleur du sang", "F Une épistaxis déglutie est exclue | Une épistaxis peut être déglutie")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("epis-i3-cau1", "087-09", "etiologies", "Épistaxis : causes", "match", 2,
    "Associer chaque épistaxis à son terrain",
    ["Appariement"],
    ["Nez", "Sang"],
    "Étiologies",
    "Épistaxis essentielle de l’adulte jeune : rupture de la tache vasculaire de Kiesselbach (zone antérieure de la cloison) ; HTA : facteur aggravant chez l’adulte âgé ; causes générales : traitements antithrombotiques, troubles de l’hémostase, maladie de Rendu-Osler ; causes locales : traumatisme, fibrome nasopharyngien de l’adolescent, cancers naso-sinusiens.",
    SFORL, saisie=appariement(("Adulte jeune", "Tache vasculaire de Kiesselbach"), ("Garçon adolescent", "Fibrome nasopharyngien"), ("Télangiectasies familiales", "Maladie de Rendu-Osler"), ("Sujet âgé hypertendu", "HTA aggravante"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("epis-m3-exa1", "087-03", "signes", "Épistaxis : examen", "truefalse", 2,
    "Épistaxis : interrogatoire et examen, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nez", "Saignement"],
    "Examen",
    "La majorité des épistaxis sont antérieures (zone de Kiesselbach, tache vasculaire) ; gravité : abondance, durée, retentissement hémodynamique, terrain (anticoagulants, HTA) ; compression bidigitale 10 minutes tête penchée en avant ; examen endonasal après mouchage des caillots, méchage avec vasoconstricteur pour localiser ; télangiectasie hémorragique héréditaire (Rendu-Osler) : malformations artério-veineuses viscérales.",
    SFORL, saisie=vrai_faux("V Majorité antérieures | Majorité postérieures", "V Compression tête penchée en avant | Compression tête en arrière", "F Mouchage proscrit avant l’examen | Mouchage des caillots avant l’examen")))
C(Carte("epis-m3-bio1", "087-04", "biologie", "Épistaxis : biologie", "truefalse", 2,
    "Biologie devant une épistaxis : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nez", "Sang"],
    "Biologie",
    "Une épistaxis antérieure bénigne isolée de l’enfant ne nécessite pas d’examen ; épistaxis grave ou récidivante : NFS, groupe-RAI, hémostase (TP, TCA), dosage spécifique sous anticoagulant oral direct selon le contexte, INR sous AVK ; en cas de saignements récidivants sans cause : bilan de l’hémostase spécialisé (facteur Willebrand selon contexte) et rechercher une maladie de Rendu-Osler.",
    SFORL, saisie=vrai_faux("V Enfant, épistaxis antérieure bénigne : pas d’examen | Enfant, épistaxis antérieure bénigne : bilan d’hémostase complet", "V INR sous AVK | INR sous héparine", "F Récidives inexpliquées : pas de bilan | Récidives inexpliquées : facteur Willebrand")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("epis-n3-str1", "087-07", "prises-en-charge", "Épistaxis : stratégie graduée", "order", 2,
    "Épistaxis : remettre la prise en charge graduée dans l’ordre",
    ["Ordre"],
    ["Nez", "Saignement"],
    "Stratégie",
    "Prise en charge graduée : évaluer la gravité (hémodynamique, anticoagulants) et mouchage des caillots, compression bidigitale de la partie molle du nez pendant 10 minutes, puis cautérisation d’une tache vasculaire visible ou méchage antérieur, puis tamponnement postérieur par sonde à double ballonnet, enfin embolisation ou ligature artérielle si échec ; contrôle tensionnel, voie veineuse si grave.",
    SFORL, saisie=ordre("Compression bidigitale 10 minutes", "Méchage antérieur", "Tamponnement par sonde à ballonnet", "Embolisation ou ligature")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-087-01", "087-11", "complications", "Épistaxis", "unique", 4,
    "Mèche nasale en place : quelle prise en charge si l’hémorragie continue ?",
    ["Tamponnement antéropostérieur"],
    ["Ballonnet double", "Puis embolisation"],
    "Complication",
    "Escalade : antérieur, antéropostérieur, puis embolisation ou ligature.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Tamponnement antéropostérieur", "Seconde mèche dans l’oreille", "Aspirine", "Glace seule")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-087-02", "087-02", "signes", "Épistaxis", "unique", 5,
    "Bilan d’une épistaxis : quelle constante mesurer en premier ?",
    ["Pression artérielle"],
    ["Retentissement", "Pâleur, tachycardie"],
    "Exploration",
    "Une poussée hypertensive entretient le saignement.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Pression artérielle", "Saturation", "Débit de pointe", "Poids")))
C(Carte("v70-087-03", "087-11", "prises-en-charge", "Épistaxis", "unique", 6,
    "Avant de méchage du nez : que demander au patient de faire ?",
    ["Se moucher"],
    ["Évacuer les caillots", "Puis comprimer"],
    "Prise en charge",
    "Les caillots empêchent l’hémostase et masquent le point de saignement.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Se moucher", "Tousser", "Avaler sa salive", "S’allonger")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-087-04", "087-02", "signes", "Épistaxis", "unique", 6,
    "Épistaxis postérieure : par où s’écoule le sang ?",
    ["Pharynx"],
    ["Patient âgé hypertendu", "Artère sphénopalatine"],
    "Sémiologie",
    "Elle n’est pas toujours visible à la narine.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Pharynx", "Oreille", "Conjonctive", "Salive jugale")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-087-05", "087-05", "imagerie", "Épistaxis", "unique", 7,
    "Épistaxis, obstruction nasale unilatérale : quel examen avant l’imagerie ?",
    ["Nasofibroscopie"],
    ["Après méchage retiré", "Biopsie prudente"],
    "Exploration",
    "Le scanner et l’IRM viennent ensuite.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 87 Épistaxis", "https://www.orlfrance.org"), saisie=unique("+Nasofibroscopie", "Audiogramme", "Panoramique dentaire", "Échographie des sinus")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-087-06", "087-01", "medicaments", "Épistaxis", "unique", 7,
    "Épistaxis : quelle durée de compression digitale ?",
    ["10 minutes"],
    ["Tête penchée en avant", "Mouchage préalable"],
    "Repère",
    "Méchage si échec.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+10 minutes", "30 secondes", "1 heure", "2 minutes")))
C(Carte("v70-087-07", "087-09", "etiologies", "Épistaxis", "unique", 7,
    "Épistaxis et spray nasal : quel produit en est souvent la cause ?",
    ["Corticoïde nasal"],
    ["Jet dirigé vers la cloison", "Changer d’angle"],
    "Étiologie",
    "Viser l’aile du nez.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Corticoïde nasal", "Sérum physiologique", "Eau de mer", "Vaccin nasal")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-087-08", "087-05", "imagerie", "Épistaxis", "unique", 7,
    "Garçon de 14 ans, épistaxis et masse du cavum : que ne pas faire ?",
    ["Une biopsie"],
    ["Fibrome nasopharyngien", "Très vascularisé"],
    "Imagerie",
    "Embolisation préopératoire.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 87 Épistaxis", "https://www.orlfrance.org"), saisie=unique("+Une biopsie", "Un scanner", "Une IRM", "Une endoscopie douce")))
C(Carte("v70-087-09", "087-06", "complications", "Épistaxis", "unique", 7,
    "Embolisation d’une épistaxis : quelle artère cible-t-on ?",
    ["Maxillaire interne"],
    ["Carotide externe", "Risque d’AVC"],
    "Anatomie",
    "Sphénopalatine en aval.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Maxillaire interne", "Ethmoïdale", "Vertébrale", "Ophtalmique")))
C(Carte("v70-087-10", "087-12", "prises-en-charge", "Épistaxis", "unique", 7,
    "Méchage postérieur : quelle durée maximale ?",
    ["48 à 72 heures"],
    ["Antibiotique discuté", "Oxymétrie"],
    "Repère",
    "Au-delà : nécrose, infection.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+48 à 72 heures", "2 heures", "10 jours", "3 semaines")))
C(Carte("v71-087-01", "087-02", "signes", "Sang et toux", "unique", 4,
    "Sang rouge vif mêlé de bulles, précédé d’un chatouillement de gorge : quel saignement ?",
    ["Hémoptysie"],
    ["Origine bronchique", "Toux"],
    "Saignement",
    "L’hématémèse survient avec des vomissements et contient des aliments.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Hémoptysie", "Hématémèse", "Épistaxis", "Gingivorragie")))
C(Carte("v71-087-02", "087-02", "signes", "Sang avalé", "unique", 5,
    "Hématémèse au réveil, traces sèches dans une narine : quelle origine probable ?",
    ["Épistaxis déglutie"],
    ["Examen du nez et de la gorge", "Saignement postérieur"],
    "Origine",
    "Le sang coule dans le pharynx pendant le sommeil. On regarde la gorge avant l’endoscopie.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Épistaxis déglutie", "Ulcère gastrique", "Varices", "Mallory-Weiss")))
C(Carte("v71-087-03", "087-02", "prises-en-charge", "Constante", "unique", 2,
    "Nez qui saigne depuis une heure : quelle constante prendre d’emblée ?",
    ["Pression artérielle"],
    ["Avec le pouls", "Choc ou poussée"],
    "Constante",
    "Elle cherche une mauvaise tolérance et une poussée hypertensive, conséquence plus que cause.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Pression artérielle", "Température", "Saturation", "Débit de pointe")))
C(Carte("v71-087-04", "087-02", "signes", "Écoulement caché", "unique", 4,
    "Saignement nasal postérieur, tête droite : où voit-on le sang ?",
    ["Dans le pharynx"],
    ["Fond de la gorge", "Artère sphénopalatine"],
    "Endroit",
    "On fait ouvrir la bouche : un filet qui coule derrière la luette signe l’origine postérieure.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Dans le pharynx", "Dans l’oreille", "Sous la peau", "Dans la conjonctive")))
C(Carte("v71-087-05", "087-03", "signes", "Où ça saigne", "unique", 4,
    "Quelle région de la cloison nasale saigne dans l’épistaxis banale ?",
    ["Tache vasculaire"],
    ["Avant de la cloison", "Compression des ailes du nez"],
    "Région",
    "Cinq artères s’y rejoignent, juste derrière la narine.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Tache vasculaire", "Cornet supérieur", "Sinus sphénoïdal", "Cavum")))
C(Carte("v71-087-06", "087-09", "etiologies", "Mouchoirs tachés", "unique", 2,
    "Rhinite traitée chaque matin par un spray, mouchoirs rosés : quel médicament irrite la cloison ?",
    ["Corticoïde nasal"],
    ["Embout dirigé vers l’aile", "Sécheresse"],
    "Médicament",
    "Diriger l’embout vers l’extérieur limite le saignement.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Corticoïde nasal", "Antihistaminique par voie orale", "Eau de mer", "Antileucotriène")))
C(Carte("v71-087-07", "087-12", "seuils", "Retirer le tampon", "unique", 4,
    "Ballonnet posé pour une épistaxis postérieure : quand l’ôter ?",
    ["48 à 72 heures"],
    ["Risque de nécrose", "Antibiotique souvent associé"],
    "Durée",
    "Au-delà, la muqueuse risque la nécrose.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+48 à 72 heures", "2 à 6 heures", "12 à 24 heures", "7 à 10 jours")))
C(Carte("v71-087-08", "087-01", "mecanismes", "Un petit réseau fragile", "unique", 1,
    "Saignement antérieur du nez : quelle zone de la cloison saigne ?",
    ["Tache vasculaire"],
    ["Zone de Kiesselbach", "Grattage"],
    "Zone",
    "Kiesselbach et Little désignent la même zone.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Tache vasculaire", "Artère sphénopalatine en arrière", "Cornet inférieur", "Sinus maxillaire")))
C(Carte("v71-087-09", "087-01", "prises-en-charge", "Pincer sans relâcher", "unique", 1,
    "Pincer les ailes du nez, tête en avant : pendant combien de temps ?",
    ["10 minutes"],
    ["Sans interruption", "Se moucher avant"],
    "Durée",
    "On ne relâche pas pour vérifier.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+10 minutes", "2 minutes", "45 minutes", "1 heure")))
C(Carte("v71-087-10", "087-10", "etiologies", "Le sachet pour les rats", "unique", 2,
    "Épistaxis répétées, INR à 9 sans traitement : quelle cause toxique ?",
    ["Une intoxication aux raticides"],
    ["Vitamine K", "Demi-vie longue"],
    "Cause",
    "Le traitement par vitamine K dure des semaines.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 87 Épistaxis", "https://www.orlfrance.org"), saisie=unique("+Une intoxication aux raticides", "Une intoxication au paracétamol", "Une intoxication au plomb", "Une intoxication au CO")))
C(Carte("v71-087-11", "087-10", "etiologies", "Le foie ne fabrique plus", "unique", 2,
    "Épistaxis et TP à 38 % : quelle cause générale ?",
    ["Une insuffisance hépatique"],
    ["Facteur V bas", "Thrombopénie"],
    "Cause",
    "L’hypersplénisme aggrave le saignement.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 87 Épistaxis", "https://www.orlfrance.org"), saisie=unique("+Une insuffisance hépatique", "Une insuffisance thyroïdienne", "Une hémophilie A", "Une polykystose")))
C(Carte("v71-087-12", "087-03", "signes", "Regarder dans le nez", "unique", 2,
    "Devant une épistaxis, comment repérer la tache vasculaire ?",
    ["Examen endonasal après mouchage"],
    ["Bonne lumière", "Cloison antérieure"],
    "Moyen",
    "Sans évacuer les caillots, on ne voit rien.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Examen endonasal après mouchage", "Radiographie des sinus", "Palpation de l’arête", "Transillumination")))
C(Carte("v71-087-13", "087-03", "prises-en-charge", "Le pouce et l’index", "unique", 1,
    "Épistaxis antérieure : quelle conduite une fois les caillots évacués ?",
    ["Compression bidigitale 10 min"],
    ["Ailes du nez", "Tête en avant"],
    "Geste",
    "Un méchage suit en cas d’échec.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Compression bidigitale 10 min", "Coton sec 2 h", "Glace sur la nuque 1 h", "Sonde à ballonnet d’emblée")))
C(Carte("v71-087-14", "087-03", "etiologies", "Le nez déjà touché", "unique", 2,
    "Épistaxis : quel acte des semaines passées chercher à l’interrogatoire ?",
    ["Une chirurgie nasale récente"],
    ["Septoplastie", "Turbinectomie"],
    "Acte",
    "On demande aussi les traitements antithrombotiques.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Une chirurgie nasale récente", "Une extraction dentaire ancienne", "Une pose de lentilles", "Une épilation")))
C(Carte("v71-087-15", "087-03", "prises-en-charge", "Ni en arrière, ni couché", "unique", 1,
    "Épistaxis : dans quelle position comprimer ?",
    ["Tête penchée en avant"],
    ["Sang non dégluti", "Assis"],
    "Position",
    "En arrière, le sang coule dans la gorge.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Tête penchée en avant", "Tête renversée en arrière", "Allongé sur le dos", "Debout bras levés")))
C(Carte("v71-087-16", "087-11", "prises-en-charge", "Libérer les fosses nasales", "unique", 6,
    "Épistaxis qui ne cède pas : quel premier geste pour évacuer les caillots ?",
    ["Se moucher"],
    ["Caillots", "Avant compression"],
    "Geste",
    "La compression bidigitale dure ensuite dix minutes, tête en avant.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Se moucher", "Pencher la tête en arrière", "S’allonger", "Avaler de l’eau glacée")))
C(Carte("v71-087-17", "087-06", "mecanismes", "En amont du sphénopalatin", "unique", 7,
    "De quelle artère naît la sphénopalatine ?",
    ["Maxillaire interne"],
    ["Carotide externe", "Fosse ptérygopalatine"],
    "Artère",
    "C’est le territoire principal des épistaxis postérieures.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Maxillaire interne", "Carotide interne", "Faciale", "Ophtalmique")))
C(Carte("v71-087-18", "087-05", "imagerie", "Voir avant de scanner", "unique", 7,
    "Quel examen au cabinet visualise la cavité nasale et le cavum ?",
    ["Nasofibroscopie"],
    ["Optique souple", "Anesthésie locale"],
    "Examen",
    "Elle précède l’imagerie devant un signe unilatéral.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 87 Épistaxis", "https://www.orlfrance.org"), saisie=unique("+Nasofibroscopie", "Otoscopie", "Laryngoscopie indirecte", "Rhinomanométrie")))
C(Carte("v71-087-19", "087-05", "prises-en-charge", "Le nez du garçon", "unique", 7,
    "Angiofibrome nasopharyngien : quel geste diagnostique peut tuer ?",
    ["Une biopsie"],
    ["Tumeur très vascularisée", "Garçon pubère"],
    "Geste",
    "L’imagerie suffit, puis on embolise avant d’opérer.",
    ("Collège français d’ORL et de chirurgie cervicofaciale · Référentiel, item 87 Épistaxis", "https://www.orlfrance.org"), saisie=unique("+Une biopsie", "Une IRM", "Une embolisation", "Un audiogramme")))
C(Carte("v71-087-20", "087-04", "prises-en-charge", "Un mouchoir taché", "unique", 4,
    "Saignement de nez banal chez un écolier : quelles analyses ?",
    ["Aucun bilan"],
    ["Tache vasculaire", "Compression dix minutes"],
    "Analyses",
    "On explore si récidives, antécédent familial ou ecchymoses.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Aucun bilan", "Hémogramme et coagulation", "Scanner des sinus", "Test de Von Willebrand")))
C(Carte("v71-087-21", "087-11", "prises-en-charge", "Deux ballonnets", "unique", 5,
    "Sonde à double ballonnet dans une fosse nasale : quel geste réalise-t-elle ?",
    ["Tamponnement antéropostérieur"],
    ["Choane et fosse nasale", "Surveillance hospitalière"],
    "Geste",
    "On y recourt quand la mèche simple ne suffit pas.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Tamponnement antéropostérieur", "Cautérisation bipolaire", "Drainage sinusien", "Septoplastie")))
C(Carte("v71-087-22", "087-11", "medicaments", "Une mèche et une ordonnance", "unique", 5,
    "Mèche nasale retirée le lendemain : des antibiotiques préventifs ?",
    ["Non, sauf tamponnement prolongé"],
    ["Moins de 48 heures", "Immunocompétent"],
    "Réponse",
    "Elle se discute au-delà de 48 heures ou sur terrain fragile.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Non, sauf tamponnement prolongé", "Oui, pendant sept jours", "Oui, dose unique à la pose", "Oui, en application locale")))
C(Carte("v71-087-23", "087-07", "medicaments", "L’artère du fond", "unique", 5,
    "Épistaxis rebelle aux tamponnements : quelle artère le chirurgien coagule-t-il ?",
    ["L’artère sphénopalatine"],
    ["Voie endoscopique", "Branche de la maxillaire"],
    "Artère",
    "L’embolisation est l’autre recours, sauf pour les artères ethmoïdales.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+L’artère sphénopalatine", "L’artère faciale", "L’artère temporale superficielle", "La carotide interne")))
C(Carte("v71-087-24", "087-07", "prises-en-charge", "Un point qui saigne", "unique", 4,
    "Épistaxis antérieure, point de saignement visible : quel geste après la compression ?",
    ["Cautérisation au nitrate d’argent"],
    ["Tache vasculaire", "Un seul côté à la fois"],
    "Geste",
    "Cautériser les deux côtés expose à une perforation septale.",
    ("SFORL 2016 · Recommandation pour la pratique clinique : prise en charge des épistaxis de l’adulte", "https://www.orlfrance.org"), saisie=unique("+Cautérisation au nitrate d’argent", "Double tamponnement", "Ligature carotidienne", "Embolisation")))
