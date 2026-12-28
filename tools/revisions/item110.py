"""Item 110 · Troubles du sommeil de l’enfant et de l’adulte."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

SFRMS = ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org")
HASI = ("HAS · Prise en charge du patient adulte se plaignant d’insomnie en médecine générale", "https://www.has-sante.fr")
HASS = ("HAS · Évaluation clinique et économique des dispositifs de traitement du SAHOS, 2014", "https://www.has-sante.fr")
SPLF = ("SPLF · Recommandations pour la pratique clinique du SAHOS de l’adulte, 2010", "https://splf.fr")
PED = ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr")
ORL = ("Collège français d’ORL · Référentiel, hypertrophie adéno-amygdalienne", "https://www.orlfrance.org")
PERMIS = ("Arrêté du 28 mars 2022 · Affections médicales incompatibles avec la conduite", "https://www.legifrance.gouv.fr")

LOT = Lot(items=[110], theme={110: "pneumo"}, icone={110: "clock"}, etiquette={110: "Sommeil"})
C = LOT.cartes.append

C(Carte("somm-cycles", "110-01", "mecanismes", "Architecture du sommeil", "multi", 2,
    "Architecture du sommeil normal de l’adulte ?",
    ["Cycles de 90 min, 4 à 6 par nuit, lent profond en début, paradoxal en fin"],
    ["Hypnogramme", "Sommeil paradoxal 20-25 %"],
    "Cycles",
    "Le sommeil de l’adulte comporte 4 à 6 cycles de 90 minutes environ, chacun associant sommeil lent léger (N1, N2), sommeil lent profond (N3) et sommeil paradoxal (REM, environ 20 à 25 % du temps de sommeil). Le sommeil lent profond prédomine en début de nuit et le sommeil paradoxal en fin de nuit. Avec l’âge, le sommeil lent profond diminue et les éveils nocturnes augmentent.",
    SFRMS, saisie=multiple("+Cycles d’environ 90 minutes", "Sommeil lent profond en fin de nuit", "+Sommeil paradoxal en fin de nuit", "+Diminution du sommeil profond avec l’âge", "Sommeil paradoxal majoritaire chez l’adulte", "Un cycle par nuit")))
C(Carte("somm-stades", "110-01", "mecanismes", "Stades du sommeil", "match", 2,
    "Associe chaque stade à sa caractéristique.",
    ["N2 fuseaux, N3 ondes lentes, paradoxal atonie et mouvements oculaires"],
    ["EEG", "Rêves"],
    "Stade",
    "N1 : transition veille-sommeil ; N2 : fuseaux du sommeil et complexes K, stade le plus abondant ; N3 : ondes lentes delta de grande amplitude, sommeil récupérateur ; sommeil paradoxal : activité EEG rapide, atonie musculaire, mouvements oculaires rapides, rêves.",
    SFRMS, saisie=appariement(("Stade N2", "Fuseaux du sommeil"), ("Stade N3", "Ondes lentes delta"), ("Sommeil paradoxal", "Atonie musculaire et rêves"), ("Stade N1", "Transition veille-sommeil"))))
C(Carte("somm-circadien", "110-01", "mecanismes", "Rythme veille-sommeil", "multi", 2,
    "Régulation du rythme veille-sommeil ?",
    ["Processus homéostatique et circadien ; lumière et mélatonine"],
    ["Hypothalamus", "Synchroniseur externe"],
    "Horloge",
    "Le sommeil dépend d’un processus homéostatique (pression de sommeil qui augmente avec la durée d’éveil) et d’un processus circadien (horloge du noyau suprachiasmatique, période proche de 24 h). La lumière est le principal synchroniseur ; la mélatonine, sécrétée la nuit, favorise l’endormissement. Autres synchroniseurs : horaires des repas, activité physique, vie sociale.",
    SFRMS, saisie=multiple("Noyau du tractus solitaire", "+La lumière est le principal synchroniseur", "+Mélatonine sécrétée la nuit", "+Pression de sommeil croissante pendant l’éveil", "Mélatonine sécrétée le matin", "Rythme strictement de 12 heures")))
C(Carte("somm-enfant", "110-02", "mecanismes", "Sommeil du nourrisson", "truefalse", 2,
    "Sommeil du nouveau-né et du nourrisson : vrai ou faux ?",
    ["16 à 17 h, sommeil agité 50 %, cycles de 50 à 60 min, nuits vers 3-6 mois"],
    ["Endormissement en sommeil agité", "Siestes"],
    "Spécificités",
    "Le nouveau-né dort 16 à 17 h par 24 h, en cycles courts (50 à 60 minutes), s’endort en sommeil agité (équivalent du paradoxal, environ 50 % du sommeil), sans rythme jour-nuit. Le rythme circadien s’installe vers 3 à 6 mois avec des nuits complètes. Les siestes disparaissent vers 3 à 6 ans. À l’adolescence, retard physiologique de phase avec besoin d’environ 9 heures.",
    PED, saisie=vrai_faux("V Le nouveau-né s’endort en sommeil agité | Le nouveau-né s’endort en sommeil lent profond", "V Les cycles durent 50 à 60 minutes | Les cycles durent 90 à 120 minutes", "F Le rythme jour-nuit est acquis à la naissance | Le rythme jour-nuit s’acquiert au cours des premiers mois", "V L’adolescent a un retard de phase physiologique | L’adolescent a une avance de phase physiologique")))
C(Carte("somm-besoin", "110-02", "seuils", "Durée de sommeil selon l’âge", "match", 2,
    "Associe chaque âge à son besoin de sommeil approximatif par 24 h.",
    ["Nouveau-né 16-17 h, 4 ans 12 h, 10 ans 10 h, adulte 7-8 h"],
    ["Variabilité individuelle", "Courts et longs dormeurs"],
    "Heures",
    "Besoins approximatifs : nouveau-né 16 à 17 h, nourrisson de 1 an 13 à 14 h, enfant de 4 ans 11 à 12 h, enfant de 10 ans 9 à 10 h, adolescent 8 à 10 h, adulte 7 à 8 h, avec une importante variabilité individuelle (courts et longs dormeurs).",
    PED, saisie=appariement(("Nouveau-né", "16 à 17 h"), ("Enfant de 4 ans", "11 à 12 h"), ("Enfant de 10 ans", "9 à 10 h"), ("Adulte", "7 à 8 h"))))
C(Carte("somm-hygiene", "110-03", "prises-en-charge", "Hygiène du sommeil", "multi", 1,
    "Conseils d’hygiène du sommeil ?",
    ["Horaires réguliers, lumière le matin, pas d’écran le soir, éviter caféine et alcool"],
    ["Chambre calme", "Sieste courte"],
    "Régularité",
    "Conseils : horaires de lever réguliers même le week-end, exposition à la lumière du jour le matin, activité physique régulière mais pas en soirée, éviter caféine et nicotine dans l’après-midi, éviter l’alcool le soir, dîner léger, pas d’écrans dans l’heure précédant le coucher, chambre calme, sombre et fraîche, sieste courte (moins de 20 à 30 minutes) et avant 15 h.",
    SFRMS, saisie=multiple("+Lever à heure fixe", "Exposition à la lumière le soir", "+Pas d’écran avant le coucher", "+Éviter la caféine l’après-midi", "Sport intense au coucher", "Longue sieste en fin d’après-midi")))
C(Carte("somm-def-insomnie", "110-04", "maladies", "Insomnie chronique", "multi", 2,
    "Critères d’insomnie chronique ?",
    ["Plainte ≥ 3 nuits par semaine depuis ≥ 3 mois avec retentissement diurne"],
    ["Endormissement, maintien, réveil précoce", "Environnement favorable"],
    "3 et 3",
    "Insomnie chronique (ICSD-3, DSM-5) : difficulté d’endormissement, de maintien du sommeil ou réveil précoce, au moins 3 nuits par semaine depuis au moins 3 mois, malgré des conditions adéquates de sommeil, avec retentissement diurne (fatigue, troubles de l’attention, de l’humeur, somnolence). Elle concerne 15 à 20 % des adultes.",
    HASI, saisie=multiple("+Au moins 3 nuits par semaine", "Depuis au moins 1 semaine", "+Retentissement diurne", "+Malgré des conditions de sommeil adéquates", "Durée de sommeil inférieure à 6 h", "Polysomnographie anormale")))
C(Carte("somm-classif", "110-04", "maladies", "Grandes familles de troubles", "match", 2,
    "Associe chaque trouble à sa famille de la classification ICSD-3.",
    ["Insomnie, hypersomnolence, troubles respiratoires, parasomnies, troubles du rythme"],
    ["ICSD-3", "Mouvements"],
    "Classification",
    "ICSD-3 : insomnies ; troubles respiratoires liés au sommeil (apnées) ; hypersomnolences d’origine centrale (narcolepsie, hypersomnie idiopathique) ; troubles du rythme circadien (retard de phase) ; parasomnies (somnambulisme, terreurs nocturnes, trouble du comportement en sommeil paradoxal) ; mouvements anormaux liés au sommeil (jambes sans repos, mouvements périodiques).",
    SFRMS, saisie=appariement(("Somnambulisme", "Parasomnie"), ("Narcolepsie", "Hypersomnolence centrale"), ("Retard de phase", "Trouble du rythme circadien"), ("Syndrome d’apnées obstructives", "Trouble respiratoire du sommeil"))))
C(Carte("somm-parasomnies", "110-04", "maladies", "Parasomnies de l’enfant", "sort", 3,
    "Parasomnie du sommeil lent profond ou du sommeil paradoxal ?",
    ["Lent profond : somnambulisme, terreurs ; paradoxal : cauchemars"],
    ["Début ou fin de nuit", "Souvenir"],
    "Moment",
    "Les parasomnies du sommeil lent profond (somnambulisme, terreurs nocturnes, éveils confusionnels) surviennent en début de nuit, sans souvenir au réveil, fréquentes et bénignes chez l’enfant. Les cauchemars surviennent en sommeil paradoxal, en fin de nuit, avec souvenir du rêve. Le trouble du comportement en sommeil paradoxal du sujet âgé peut précéder une maladie de Parkinson.",
    PED, saisie=tri("Sommeil lent profond", "Sommeil paradoxal", a=["Terreurs nocturnes", "Somnambulisme", "Amnésie de l’épisode"], b=["Cauchemars", "Souvenir du rêve", "Trouble du comportement du sujet âgé"])))
C(Carte("somm-etiologies", "110-05", "etiologies", "Causes d’insomnie", "multi", 2,
    "Causes d’insomnie à rechercher ?",
    ["Anxiété, dépression, douleur, médicaments, alcool, SAS, jambes sans repos"],
    ["Comorbidités", "Psychophysiologique"],
    "Causes",
    "Insomnies : psychophysiologique (conditionnement, la plus fréquente des primaires), comorbide d’une pathologie psychiatrique (dépression, anxiété), médicale (douleur, reflux, nycturie, insuffisance cardiaque, hyperthyroïdie), d’un autre trouble du sommeil (SAS, jambes sans repos), substances (caféine, alcool, corticoïdes, bêta-agonistes, sevrage en hypnotiques), environnementale, ou trouble du rythme circadien.",
    HASI, saisie=multiple("+Dépression", "+Douleur chronique", "Paracétamol", "+Syndrome des jambes sans repos", "Hypothyroïdie traitée et équilibrée", "Myopie")))
C(Carte("somm-enfant-causes", "110-05", "etiologies", "Troubles du sommeil de l’enfant", "multi", 2,
    "Causes fréquentes de troubles du sommeil chez l’enfant ?",
    ["Mauvaises associations d’endormissement, écrans, horaires irréguliers, SAOS, TDAH"],
    ["Hygiène de sommeil", "Ronflement"],
    "Enfant",
    "Chez l’enfant : insomnie comportementale (associations d’endormissement inadaptées, absence de limites, rituel absent), horaires irréguliers et écrans, anxiété, douleur (otite, reflux), apnées obstructives par hypertrophie adéno-amygdalienne, TDAH, troubles du spectre autistique, épilepsie. Chez l’adolescent : retard de phase, privation chronique de sommeil, écrans.",
    PED, saisie=multiple("+Absence de rituel du coucher", "+Écrans le soir", "Activité physique en journée", "+Retard de phase de l’adolescent", "Croissance staturale", "Vaccination récente")))
C(Carte("somm-ttt-principes", "110-06", "prises-en-charge", "Traitement de l’insomnie", "sort", 2,
    "Insomnie chronique : à privilégier ou à éviter ?",
    ["Privilégier TCC-I ; éviter hypnotiques au long cours"],
    ["Thérapie cognitive et comportementale", "Dépendance"],
    "TCC",
    "Traitement de l’insomnie chronique : thérapie cognitivo-comportementale de l’insomnie en première intention (contrôle du stimulus, restriction du temps passé au lit, restructuration cognitive, relaxation), traitement des causes. Les hypnotiques (benzodiazépines, zolpidem, zopiclone) sont réservés à l’insomnie aiguë sévère, sur une durée courte (4 semaines maximum, sevrage compris), en raison de la tolérance, de la dépendance, des chutes et des troubles cognitifs.",
    HASI, saisie=tri("À privilégier", "À éviter", a=["Thérapie cognitivo-comportementale", "Restriction du temps passé au lit", "Contrôle du stimulus"], b=["Hypnotique au long cours", "Benzodiazépine chez le sujet âgé", "Alcool pour s’endormir"])))
C(Carte("somm-hypnotiques", "110-06", "seuils", "Durée des hypnotiques", "slider", 2,
    "Durée maximale de prescription du zolpidem, sevrage compris ?",
    ["4 semaines"],
    ["Ordonnance sécurisée", "Dépendance"],
    "Semaines",
    "Les hypnotiques benzodiazépines et apparentés (zolpidem, zopiclone) ont une durée maximale de prescription de 4 semaines, sevrage compris. Le zolpidem est prescrit sur ordonnance sécurisée. Arrêt progressif en cas de traitement prolongé.",
    HASI, saisie=curseur("Durée (semaines)", 4, 1, 12, 1, "semaines")))
C(Carte("somm-prevention", "110-07", "prises-en-charge", "Prévention chez l’enfant", "multi", 2,
    "Mesures de prévention des troubles du sommeil chez l’enfant ?",
    ["Rituel du coucher, horaires réguliers, pas d’écran dans la chambre, coucher éveillé"],
    ["Autonomie d’endormissement", "Parents"],
    "Régularité",
    "Prévention : rituel du coucher calme et régulier, horaires stables, coucher le nourrisson somnolent mais éveillé pour qu’il apprenne à s’endormir seul, couchage sur le dos dans un lit à part dans la chambre des parents les premiers mois (prévention de la mort inattendue), pas d’écran dans la chambre ni avant le coucher, activité physique et lumière dans la journée.",
    PED, saisie=multiple("+Rituel du coucher régulier", "Coucher l’enfant endormi", "+Pas d’écran dans la chambre", "+Couchage sur le dos", "Biberon au lit pour s’endormir", "Sirop sédatif")))
C(Carte("somm-diff-insomnie", "110-08", "maladies", "Diagnostic différentiel de l’insomnie", "sort", 3,
    "Insomnie chronique ou autre diagnostic ?",
    ["Court dormeur et retard de phase : pas d’insomnie si sommeil adapté"],
    ["Retentissement diurne", "Horaires imposés"],
    "Différentiel",
    "Le court dormeur dort peu (moins de 6 h) sans aucun retentissement diurne : ce n’est pas une insomnie. Dans le syndrome de retard de phase, l’endormissement est tardif mais le sommeil est normal quand l’horaire de lever est libre (vacances) ; la plainte vient des horaires sociaux imposés. L’insomnie associe plainte nocturne et retentissement diurne.",
    SFRMS, saisie=tri("Insomnie chronique", "Autre diagnostic", a=["Réveils nocturnes avec fatigue diurne", "Difficulté d’endormissement avec irritabilité"], b=["Sommeil de 5 h sans aucune plainte diurne", "Endormissement à 3 h, sommeil normal en vacances"])))
C(Carte("somm-bilan-insomnie", "110-09", "methodologie", "Bilan d’une insomnie", "truefalse", 2,
    "Bilan d’une insomnie chronique : vrai ou faux ?",
    ["Agenda du sommeil ; pas de polysomnographie systématique"],
    ["Questionnaires", "Polysomnographie si SAS ou mouvements"],
    "Agenda",
    "Le bilan est clinique : interrogatoire du patient et du conjoint, agenda du sommeil sur 2 à 3 semaines, questionnaires (sévérité de l’insomnie, Epworth, anxiété, dépression), recherche de comorbidités et de substances. La polysomnographie n’est pas indiquée en routine ; elle se discute si suspicion d’apnées, de mouvements périodiques, de parasomnie, ou d’insomnie résistante. L’actimétrie aide pour les troubles du rythme.",
    HASI, saisie=vrai_faux("V L’agenda du sommeil est l’outil de base | La polysomnographie est l’outil de base", "F La polysomnographie est systématique | La polysomnographie n’est pas systématique", "V Le conjoint aide à repérer ronflements et apnées | Le conjoint n’apporte pas d’information utile", "V L’actimétrie explore les troubles du rythme | L’actimétrie explore les apnées")))
C(Carte("somm-regles-insomnie", "110-10", "prises-en-charge", "Règles contre l’insomnie", "multi", 2,
    "Règles comportementales contre l’insomnie chronique ?",
    ["Se lever si pas endormi en 20 min, lit réservé au sommeil, lever fixe"],
    ["Contrôle du stimulus", "Restriction"],
    "Lit",
    "Règles de contrôle du stimulus : n’aller au lit qu’en cas de somnolence, se lever et faire une activité calme si l’on ne s’endort pas en 15 à 20 minutes, réserver le lit au sommeil et à la sexualité (pas d’écran, de travail ni de repas au lit), heure de lever fixe quelle que soit la nuit, éviter les siestes. Restriction du temps passé au lit au temps de sommeil réel, puis augmentation progressive.",
    HASI, saisie=multiple("+Se lever si l’endormissement tarde", "+Lit réservé au sommeil", "+Heure de lever fixe", "Allonger le temps passé au lit", "Rester au lit pour récupérer", "Regarder l’heure à chaque réveil")))
C(Carte("somm-epworth", "110-11", "scores", "Échelle d’Epworth", "slider", 2,
    "Score d’Epworth au-delà duquel on parle de somnolence diurne excessive ?",
    ["10"],
    ["Sur 24", "Huit situations"],
    "Epworth",
    "L’échelle d’Epworth évalue le risque de s’assoupir dans 8 situations de la vie courante (score sur 24). Un score supérieur à 10 traduit une somnolence diurne excessive, supérieur à 16 une somnolence sévère. La première cause d’hypersomnolence est la privation chronique de sommeil.",
    SFRMS, saisie=curseur("Score d’Epworth", 10, 0, 24, 1, "points")))
C(Carte("somm-narcolepsie", "110-11", "maladies", "Narcolepsie", "single", 3,
    "Somnolence, chute brutale du tonus déclenchée par le rire : diagnostic ?",
    ["Narcolepsie de type 1"],
    ["Émotion déclenchante", "Hypocrétine"],
    "Cataplexie",
    "La narcolepsie de type 1 associe somnolence diurne excessive avec endormissements irrépressibles et cataplexies (perte brutale du tonus musculaire, conscience préservée, déclenchée par une émotion, le rire), parfois hallucinations hypnagogiques et paralysies du sommeil. Déficit en hypocrétine. Diagnostic : polysomnographie et tests itératifs de latence d’endormissement (endormissements rapides en sommeil paradoxal).",
    SFRMS, saisie=unique("+Narcolepsie de type 1", "Crise d’épilepsie atonique", "Syncope vasovagale", "Hypersomnie idiopathique")))
C(Carte("somm-hypersomnolence", "110-11", "etiologies", "Causes d’hypersomnolence", "multi", 2,
    "Causes de somnolence diurne excessive ?",
    ["Privation de sommeil, SAS, médicaments sédatifs, dépression, narcolepsie"],
    ["Première cause", "Conduite"],
    "Somnolence",
    "Causes : privation chronique de sommeil (première cause), syndrome d’apnées du sommeil, médicaments sédatifs (benzodiazépines, antihistaminiques, opioïdes, antipsychotiques), alcool, dépression, mouvements périodiques, hypothyroïdie, causes centrales (narcolepsie, hypersomnie idiopathique), lésions neurologiques.",
    SFRMS, saisie=multiple("+Privation de sommeil", "+Apnées du sommeil", "Activité physique régulière", "+Narcolepsie", "Hyperthyroïdie", "Caféine")))
C(Carte("somm-sjsr", "110-12", "maladies", "Syndrome des jambes sans repos", "multi", 2,
    "Critères du syndrome des jambes sans repos ?",
    ["Besoin impérieux de bouger, au repos, le soir, soulagé par le mouvement"],
    ["Ferritine", "Clinique"],
    "Impatiences",
    "Syndrome des jambes sans repos (maladie de Willis-Ekbom), diagnostic clinique : besoin impérieux de bouger les jambes, souvent associé à des sensations désagréables, débutant ou s’aggravant au repos, soulagé par le mouvement, prédominant le soir et la nuit. Causes secondaires : carence martiale (ferritine à doser), insuffisance rénale, grossesse, neuropathie, médicaments (neuroleptiques, antidépresseurs, antihistaminiques).",
    SFRMS, saisie=multiple("+Besoin impérieux de bouger", "Soulagé au repos", "+Soulagé par le mouvement", "+Prédominance vespérale", "Aggravé par la marche", "Prédominance matinale")))
C(Carte("somm-sjsr-ttt", "110-12", "prises-en-charge", "Prise en charge des jambes sans repos", "truefalse", 3,
    "Syndrome des jambes sans repos : vrai ou faux ?",
    ["Supplémenter si ferritine < 75 µg/L ; agonistes dopaminergiques ou gabapentinoïdes"],
    ["Phénomène d’augmentation", "Mouvements périodiques"],
    "Fer",
    "Prise en charge : correction d’une carence martiale (fer si ferritine inférieure à 75 µg/L), arrêt des médicaments aggravants, hygiène de sommeil ; traitement de fond si gêne : agonistes dopaminergiques à faible dose (risque de phénomène d’augmentation) ou gabapentinoïdes (prégabaline, gabapentine), opioïdes dans les formes sévères. Les mouvements périodiques du sommeil (flexions répétées des membres inférieurs) sont objectivés à la polysomnographie et souvent associés.",
    SFRMS, saisie=vrai_faux("V La ferritine doit être dosée | La ferritine est sans intérêt", "V Le fer est indiqué si ferritine inférieure à 75 µg/L | Le fer est contre-indiqué si la ferritine est basse", "F Les neuroleptiques améliorent les symptômes | Les neuroleptiques aggravent les symptômes", "V Les agonistes dopaminergiques exposent à l’augmentation | Les agonistes dopaminergiques sont sans risque d’augmentation")))
C(Carte("somm-sas-def", "110-13", "seuils", "Définition du SAHOS", "range", 2,
    "Intervalle d’IAH définissant un SAHOS modéré ?",
    ["15 à 30 par heure"],
    ["Apnées et hypopnées", "Léger, modéré, sévère"],
    "IAH",
    "Le syndrome d’apnées-hypopnées obstructives du sommeil (SAHOS) associe des symptômes (somnolence, ronflement, sommeil non réparateur) et un index d’apnées-hypopnées (IAH) ≥ 5 par heure, ou un IAH ≥ 15 par heure même peu symptomatique. Sévérité : léger 5 à 15, modéré 15 à 30, sévère ≥ 30 par heure. Apnée : arrêt du débit aérien ≥ 10 s ; hypopnée : baisse du débit ≥ 30 % avec désaturation ou micro-éveil.",
    SPLF, saisie=intervalle("IAH (par heure)", 15, 30, 0, 60, 5, "/h")))
C(Carte("somm-sas-type", "110-13", "mecanismes", "Apnée obstructive ou centrale", "sort", 3,
    "Apnée obstructive ou centrale ?",
    ["Obstructive : efforts respiratoires persistants ; centrale : absence d’effort"],
    ["Polygraphie", "Insuffisance cardiaque"],
    "Effort",
    "Apnée obstructive : arrêt du débit aérien par collapsus pharyngé avec persistance des efforts thoraco-abdominaux. Apnée centrale : absence de commande ventilatoire, sans effort respiratoire (insuffisance cardiaque avec respiration de Cheyne-Stokes, opioïdes, AVC, haute altitude).",
    SPLF, saisie=tri("Obstructive", "Centrale", a=["Efforts thoraciques persistants", "Collapsus pharyngé", "Obésité"], b=["Absence d’effort respiratoire", "Respiration de Cheyne-Stokes", "Opioïdes"])))
C(Carte("somm-sas-epid", "110-14", "sante-publique", "Épidémiologie du SAHOS", "truefalse", 3,
    "Épidémiologie du SAHOS : vrai ou faux ?",
    ["Fréquent, sous-diagnostiqué, augmente avec l’âge et l’obésité"],
    ["Homme", "Ménopause"],
    "Fréquent",
    "Le SAHOS est fréquent (plusieurs % des adultes pour les formes symptomatiques, bien plus si l’on considère l’IAH seul), largement sous-diagnostiqué, plus fréquent chez l’homme, augmente avec l’âge, l’obésité et après la ménopause. Il est fréquent chez les patients hypertendus résistants, diabétiques de type 2 et coronariens.",
    SPLF, saisie=vrai_faux("V Il est largement sous-diagnostiqué | Il est largement surdiagnostiqué", "F Il est plus fréquent chez la femme jeune | Il est plus fréquent chez l’homme", "V Sa prévalence augmente avec l’âge | Sa prévalence diminue avec l’âge", "V Il est fréquent dans l’HTA résistante | Il est rare dans l’HTA résistante")))
C(Carte("somm-sas-fdr", "110-15", "etiologies", "Facteurs de risque du SAHOS", "multi", 2,
    "Facteurs de risque de SAHOS ?",
    ["Obésité, sexe masculin, âge, rétrognathie, alcool, sédatifs, hypothyroïdie, acromégalie"],
    ["Cou large", "Anatomie"],
    "Terrain",
    "Facteurs : obésité (surtout abdominale, tour de cou élevé), sexe masculin, âge, ménopause, anomalies anatomiques (rétrognathie, macroglossie, hypertrophie amygdalienne), obstruction nasale, alcool, benzodiazépines et opioïdes, tabac, hypothyroïdie, acromégalie.",
    SPLF, saisie=multiple("+Obésité", "Prognathie", "+Alcool le soir", "+Acromégalie", "Hyperthyroïdie", "Asthme bien contrôlé")))
C(Carte("somm-sas-compl", "110-15", "complications", "Complications du SAHOS", "multi", 2,
    "Comorbidités et complications associées au SAHOS ?",
    ["HTA résistante, FA, AVC, coronaropathie, diabète, accidents de la route"],
    ["Cardiovasculaire", "Somnolence au volant"],
    "Retentissement",
    "Complications : cardiovasculaires (HTA, notamment résistante et non dipper, fibrillation atriale, coronaropathie, insuffisance cardiaque, AVC), métaboliques (insulinorésistance, diabète de type 2, stéatose), accidents de la route et du travail liés à la somnolence, troubles cognitifs et de l’humeur, altération de la qualité de vie.",
    SPLF, saisie=multiple("+HTA résistante", "+Fibrillation atriale", "+AVC", "Glaucome aigu", "Ostéoporose", "Hypothyroïdie")))
C(Carte("somm-sas-pro", "110-16", "sante-publique", "SAHOS et conduite", "truefalse", 3,
    "SAHOS avec somnolence chez un chauffeur routier : vrai ou faux ?",
    ["Conduite incompatible jusqu’au traitement efficace ; avis d’un médecin agréé"],
    ["Permis du groupe lourd", "Médecin du travail"],
    "Permis",
    "La somnolence diurne excessive, quelle qu’en soit la cause, est incompatible avec la conduite jusqu’à un traitement efficace. Pour les permis du groupe lourd (poids lourds, transport de personnes), l’aptitude est évaluée par un médecin agréé, avec contrôle de l’efficacité du traitement (observance de la PPC, voire tests de maintien de l’éveil). Le médecin informe le patient et le trace dans le dossier ; le médecin du travail évalue les postes de sécurité.",
    PERMIS, saisie=vrai_faux("V La conduite est déconseillée jusqu’au traitement efficace | La conduite reste autorisée sans restriction", "V L’aptitude relève d’un médecin agréé | L’aptitude relève du médecin traitant", "F Le médecin traitant doit prévenir la préfecture | Le médecin traitant ne prévient pas la préfecture", "V Le médecin du travail évalue les postes de sécurité | Le médecin du travail n’intervient pas")))
C(Carte("somm-sas-signes", "110-17", "signes", "Signes du SAHOS de l’adulte", "multi", 1,
    "Signes évocateurs d’un SAHOS chez l’adulte ?",
    ["Ronflement, apnées constatées, somnolence, nycturie, céphalées matinales, sommeil non réparateur"],
    ["Témoin nocturne", "Diurnes et nocturnes"],
    "Bruit nocturne",
    "Signes nocturnes : ronflement sévère et quotidien, pauses respiratoires constatées par l’entourage, réveils en suffocation, nycturie, sueurs, sommeil non réparateur. Signes diurnes : somnolence diurne excessive, fatigue, céphalées matinales, troubles de la concentration et de la mémoire, irritabilité, baisse de la libido.",
    SPLF, saisie=multiple("+Ronflement quotidien", "+Apnées constatées par le conjoint", "Polyurie diurne", "+Céphalées matinales", "Insomnie d’endormissement isolée", "Douleurs des mollets nocturnes")))
C(Carte("somm-sas-enfant", "110-18", "signes", "SAOS de l’enfant", "multi", 2,
    "Signes évocateurs de SAOS chez l’enfant ?",
    ["Ronflement, pauses, sommeil agité, sueurs, énurésie, hyperactivité, cassure pondérale"],
    ["Comportement diurne trompeur", "Amygdales"],
    "Agitation",
    "Chez l’enfant (pic 2 à 6 ans, hypertrophie adéno-amygdalienne), le SAOS se manifeste par un ronflement, des pauses respiratoires, une respiration buccale, un sommeil agité avec positions anormales (hyperextension du cou), des sueurs, une énurésie secondaire, et le jour par une hyperactivité, des troubles de l’attention et des apprentissages plus qu’une somnolence, une cassure de la courbe staturo-pondérale.",
    PED, saisie=multiple("+Ronflement", "Sommeil calme sans sueurs", "+Énurésie secondaire", "+Hyperactivité diurne", "Somnolence diurne prédominante", "Prise de poids rapide")))
C(Carte("somm-sas-eval", "110-19", "imagerie", "Explorations du SAHOS", "truefalse", 2,
    "Explorations d’un SAHOS suspecté : vrai ou faux ?",
    ["Polygraphie ventilatoire en première intention si forte suspicion ; polysomnographie sinon"],
    ["Epworth", "STOP-Bang"],
    "Polygraphie",
    "Évaluation : clinique (Epworth, questionnaires de dépistage comme STOP-Bang, examen ORL et maxillo-facial), puis enregistrement nocturne. La polygraphie ventilatoire (débit, efforts, saturation) suffit en première intention en cas de forte probabilité clinique sans comorbidité majeure. La polysomnographie (avec EEG) est indiquée si polygraphie non concluante, suspicion d’autre trouble du sommeil ou comorbidités importantes.",
    HASS, saisie=vrai_faux("V La polygraphie suffit si la suspicion est forte | La polysomnographie est requise même si la suspicion est forte", "V La polysomnographie enregistre l’EEG | La polysomnographie n’enregistre pas l’EEG", "F L’oxymétrie seule suffit au diagnostic | L’oxymétrie seule ne suffit pas au diagnostic", "V L’échelle d’Epworth évalue la somnolence | L’échelle d’Epworth mesure l’index d’apnées")))
C(Carte("somm-sas-ttt", "110-20", "prises-en-charge", "Traitement du SAHOS", "sort", 2,
    "SAHOS : PPC ou orthèse d’avancée mandibulaire en première intention ?",
    ["PPC si IAH ≥ 30 ; orthèse si 15-30 sans comorbidité cardiovasculaire grave"],
    ["Pression positive continue", "Mesures associées"],
    "Sévérité",
    "Traitement : mesures associées (perte de poids, arrêt de l’alcool le soir et des sédatifs, traitement positionnel), puis pression positive continue (PPC) en première intention si IAH ≥ 30 par heure, ou 15 à 30 avec somnolence sévère ou comorbidité cardiovasculaire grave. L’orthèse d’avancée mandibulaire est proposée en première intention si IAH 15 à 30 sans comorbidité cardiovasculaire grave, ou en cas de refus ou d’intolérance de la PPC. Chirurgie ORL ou maxillo-faciale dans des cas sélectionnés.",
    HASS, saisie=tri("PPC", "Orthèse d’avancée mandibulaire", a=["IAH de 45 par heure", "IAH de 25 avec insuffisance coronaire", "IAH de 35 sans comorbidité"], b=["IAH de 20 sans comorbidité cardiovasculaire", "Intolérance de la PPC", "Refus de la PPC"])))
C(Carte("somm-adenoides", "110-21", "signes", "Hypertrophie adénoïdienne obstructive", "multi", 2,
    "Signes d’hypertrophie des végétations adénoïdes obstructive ?",
    ["Obstruction nasale, respiration buccale, rhinolalie fermée, otites, ronflement"],
    ["Faciès adénoïdien", "Rhinopharynx"],
    "Nez bouché",
    "L’hypertrophie obstructive des végétations adénoïdes associe obstruction nasale chronique, respiration buccale, ronflement, voix nasonnée (rhinolalie fermée), rhinorrhée et rhinopharyngites à répétition, otites séreuses ou moyennes aiguës récidivantes, faciès adénoïdien (bouche ouverte, palais ogival). Elle est confirmée par nasofibroscopie.",
    ORL, saisie=multiple("+Respiration buccale", "Rhinolalie ouverte", "+Otites séreuses", "+Ronflement", "Voix éraillée de l’adulte", "Dysphagie aux liquides isolée")))
C(Carte("somm-amygdales", "110-22", "signes", "Hypertrophie amygdalienne obstructive", "multi", 2,
    "Signes d’hypertrophie amygdalienne obstructive chez l’enfant ?",
    ["Ronflement, apnées, voix de patate chaude, dysphagie aux solides, troubles alimentaires"],
    ["Adénoamygdalectomie", "SAOS"],
    "Amygdales",
    "L’hypertrophie amygdalienne obstructive se manifeste par un ronflement et des apnées du sommeil, une voix étouffée de « patate chaude », une dysphagie aux solides avec lenteur des repas, des troubles alimentaires et parfois une cassure de la courbe pondérale. Le traitement du SAOS de l’enfant par hypertrophie adéno-amygdalienne est l’adénoamygdalectomie.",
    ORL, saisie=multiple("+Ronflement", "+Voix de patate chaude", "Dysphagie aux liquides", "+Apnées du sommeil", "Fièvre au long cours", "Trismus")))
C(Carte("somm-amygdales-photo", "110-23", "signes", "Photographie d’amygdales obstructives", "single", 2,
    "Photo : amygdales se touchant sur la ligne médiane, enfant ronfleur. Conduite ?",
    ["Adénoamygdalectomie si SAOS"],
    ["Grade 4", "Bouche ouverte"],
    "Ligne médiane",
    "Sur une photographie, l’hypertrophie amygdalienne obstructive montre deux amygdales volumineuses, non inflammatoires, débordant les piliers et se touchant presque ou complètement sur la ligne médiane (amygdales « qui s’embrassent »). Chez un enfant ronfleur avec signes de SAOS, l’adénoamygdalectomie est indiquée ; un enregistrement du sommeil se discute si le tableau est atypique ou l’enfant à risque.",
    ORL, saisie=unique("+Adénoamygdalectomie si SAOS", "Antibiothérapie prolongée", "Corticothérapie orale au long cours", "Surveillance jusqu’à l’adolescence sans traitement")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {"somm-sas-signes": "sas-diagnostic", "somm-enfant": "edn-110-02-v58", "somm-etiologies": "edn-110-05-v58"}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("somm-w-hyg", "110-03", "prises-en-charge", "Hygiène du sommeil", "single", 6,
    "Hygiène du sommeil : conseil concernant les écrans ?",
    ["Les arrêter avant le coucher"],
    ["Lumière bleue", "Mélatonine", "Soirée"],
    "Exposition lumineuse",
    "Hygiène du sommeil : horaires réguliers, éviter écrans, caféine, alcool, nicotine et repas copieux le soir, activité physique en journée (pas tardive), chambre calme, sombre, fraîche.",
    SFRMS, saisie=unique("+Les arrêter avant le coucher", "Les utiliser au lit", "Augmenter la luminosité", "Regarder un film pour s’endormir")))
C(Carte("somm-w-prev", "110-07", "prises-en-charge", "Prévention des troubles du sommeil", "single", 6,
    "Nourrisson : mesure favorisant l’apprentissage du sommeil ?",
    ["Coucher éveillé dans son lit"],
    ["Rituel", "Autonomie", "Endormissement"],
    "Conditionnement",
    "Prévention chez l’enfant : rituel du coucher, coucher l’enfant éveillé dans son lit, horaires réguliers, pas d’écran dans la chambre, alternance jour-nuit marquée.",
    PED, saisie=unique("+Coucher éveillé dans son lit", "Endormir dans les bras", "Biberon au lit", "Tétée à chaque réveil")))
C(Carte("somm-w-insom", "110-10", "prises-en-charge", "Règles contre l’insomnie", "single", 6,
    "Insomnie chronique : règle de contrôle du stimulus ?",
    ["Se lever si l’éveil dure"],
    ["Lit", "20 minutes", "Association"],
    "Thérapie comportementale",
    "Contrôle du stimulus : n’utiliser le lit que pour dormir, se coucher seulement en cas de somnolence, se lever si l’endormissement tarde (≈ 20 min), lever fixe, pas de sieste longue ; restriction du temps passé au lit.",
    HASI, saisie=unique("+Se lever si l’éveil dure", "Rester au lit éveillé", "Faire une longue sieste", "Avancer l’heure du coucher")))
C(Carte("somm-w-sas", "110-17", "signes", "Signes du SAHOS", "single", 6,
    "SAHOS : signe nocturne rapporté par le conjoint ?",
    ["Pauses respiratoires"],
    ["Ronflement", "Apnées", "Témoin"],
    "Signe nocturne",
    "SAHOS : ronflement, pauses respiratoires constatées, éveils avec suffocation, nycturie ; somnolence diurne (Epworth > 10), céphalées matinales, troubles de concentration ; obésité, HTA résistante.",
    SPLF, saisie=unique("+Pauses respiratoires", "Somnambulisme", "Bruxisme", "Mouvements des jambes")))
C(Carte("somm-w-adeno", "110-21", "signes", "Hypertrophie des végétations obstructive", "single", 6,
    "Hypertrophie des végétations adénoïdes obstructive : signe typique ?",
    ["Respiration buccale"],
    ["Bouche ouverte", "Rhinorrhée", "Ronflement"],
    "Obstruction nasale",
    "Végétations obstructives : obstruction nasale, respiration buccale, ronflement, rhinorrhée chronique, voix nasonnée (rhinolalie fermée), otites séromuqueuses récidivantes.",
    ORL, saisie=unique("+Respiration buccale", "Dysphagie aux solides", "Voix bitonale", "Stridor inspiratoire")))
C(Carte("somm-w-amyg", "110-22", "signes", "Hypertrophie amygdalienne obstructive", "single", 6,
    "Enfant ronfleur avec hypertrophie amygdalienne : signe diurne de SAOS ?",
    ["Hyperactivité, troubles de l’attention"],
    ["Comportement", "École", "Somnolence atypique"],
    "Retentissement diurne",
    "SAOS de l’enfant : ronflement, apnées, sueurs, sommeil agité, énurésie secondaire ; le jour : hyperactivité, troubles de l’attention, difficultés scolaires, cassure staturo-pondérale.",
    PED, saisie=unique("+Hyperactivité, troubles de l’attention", "Prise de poids rapide", "Fièvre", "Douleurs abdominales récurrentes nocturnes")))
C(Carte("somm-w-bilan", "110-09", "imagerie", "Bilan d’une insomnie", "single", 6,
    "Insomnie chronique : outil de bilan de première intention ?",
    ["Agenda du sommeil"],
    ["Deux semaines", "Horaires", "Auto-évaluation"],
    "Outil simple",
    "Insomnie : interrogatoire, agenda du sommeil (2-3 semaines), recherche de comorbidités (dépression, anxiété, douleur, SAHOS, jambes sans repos) ; polysomnographie seulement si doute diagnostique.",
    HASI, saisie=unique("+Agenda du sommeil", "Polysomnographie", "IRM cérébrale", "Dosage de la mélatonine")))
C(Carte("somm-w-amyg-photo", "110-23", "signes", "Photographie d’hypertrophie amygdalienne", "single", 6,
    "Photographie : amygdales occupant plus de 75 % de l’oropharynx : grade ?",
    ["Grade 4"],
    ["Brodsky", "Ligne médiane", "Obstruction"],
    "Classification",
    "Classification de Brodsky : grade 1 (< 25 %), 2 (25-50 %), 3 (50-75 %), 4 (> 75 % de l’espace oropharyngé, amygdales se touchant). Amygdalectomie si SAOS avec hypertrophie obstructive.",
    ORL, saisie=unique("+Grade 4", "Grade 1", "Grade 2", "Grade 0")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("somm-s-sas1", "110-17", "signes", "SAHOS", "truefalse", 5,
    "Symptômes des apnées du sommeil : vrai ou faux ?",
    ["Somnolence, réveils en suffocation, nycturie"],
    ["Ronflement", "Concentration", "Libido"],
    "Clinique",
    "SAHOS de l’adulte : ronflement, apnées constatées par l’entourage, réveils en suffocation, nycturie, céphalées matinales, somnolence diurne excessive, troubles de la concentration, baisse de la libido ; terrain : obésité, HTA résistante.",
    SFRMS, saisie=vrai_faux("V Une nycturie est fréquente | Une nycturie élimine le diagnostic",
                            "V Les céphalées matinales sont évocatrices | Les céphalées sont plutôt vespérales",
                            "V Une baisse de la libido peut s’associer | La libido est augmentée")))
C(Carte("somm-s-sas2", "110-17", "scores", "Somnolence", "single", 5,
    "Score utilisé pour quantifier la somnolence diurne ?",
    ["Échelle d’Epworth"],
    ["Questionnaire", "Situations", "24 points"],
    "Somnolence",
    "La somnolence diurne excessive se quantifie par l’échelle d’Epworth (8 situations, score sur 24, anormal > 10) ; diagnostic du SAHOS par polygraphie ventilatoire ou polysomnographie.",
    SFRMS, saisie=unique("+Échelle d’Epworth", "Score STOP-Bang", "Échelle de Glasgow", "Score de Wells")))
C(Carte("somm-s-adeno1", "110-21", "signes", "Végétations et oreille", "single", 5,
    "Hypertrophie adénoïdienne : complication otologique classique ?",
    ["Otites séromuqueuses récidivantes"],
    ["Trompe", "Rhinopharynx", "Hypoacousie"],
    "Complications",
    "L’hypertrophie obstructive des végétations adénoïdes entraîne obstruction nasale, respiration buccale, ronflement, voix nasonnée, rhinopharyngites à répétition, otites moyennes aiguës ou séromuqueuses récidivantes (dysfonction tubaire).",
    ORL, saisie=unique("+Otites séromuqueuses récidivantes", "Otite externe", "Cholestéatome congénital", "Surdité de perception brusque unilatérale")))
C(Carte("somm-s-adeno2", "110-21", "signes", "Voix", "single", 5,
    "Enfant aux végétations obstructives : modification de la voix ?",
    ["Voix nasonnée"],
    ["Rhinolalie", "Fermée", "Rhinopharynx"],
    "Voix",
    "L’hypertrophie adénoïdienne donne une rhinolalie fermée (voix nasonnée), respiration buccale, ronflement et parfois apnées du sommeil.",
    ORL, saisie=unique("+Voix nasonnée", "Voix bitonale", "Dysphonie rauque", "Voix de canard")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("somm-q-ins1", "110-10", "prises-en-charge", "Restriction du sommeil", "single", 6,
    "Insomnie chronique : principe de la restriction du temps passé au lit ?",
    ["Autant que le sommeil réel"],
    ["Efficacité", "Progressif", "Dette accumulée"],
    "TCC-I",
    "Règles de contrôle du stimulus : lit réservé au sommeil, se lever et faire une activité calme si l’on ne s’endort pas en 15 à 20 minutes, lever fixe ; restriction du sommeil : temps au lit limité au temps de sommeil réel, puis augmentation progressive.",
    HASI, saisie=unique("+Autant que le sommeil réel", "Rester au lit 10 heures", "Se coucher très tôt", "Faire une longue sieste en début d’après-midi")))
C(Carte("somm-q-ins2", "110-10", "prises-en-charge", "Lever fixe", "single", 5,
    "Insomnie : règle concernant l’heure du lever ?",
    ["Heure fixe, même le week-end"],
    ["Rythme", "Horloge", "Régularité"],
    "Contrôle du stimulus",
    "L’heure de lever fixe, y compris le week-end, stabilise le rythme veille-sommeil ; elle fait partie du contrôle du stimulus.",
    HASI, saisie=unique("+Heure fixe, même le week-end", "Au réveil spontané", "Plus tard après une mauvaise nuit", "Variable selon la fatigue")))
C(Carte("somm-q-hyg1", "110-03", "prises-en-charge", "Sieste", "single", 5,
    "Hygiène du sommeil : durée maximale conseillée de la sieste ?",
    ["20 à 30 minutes"],
    ["Début d’après-midi", "Courte", "Inertie"],
    "Conseils",
    "Hygiène du sommeil : horaires réguliers, lumière le matin, écrans arrêtés avant le coucher, pas de café ni d’alcool le soir, pas de repas copieux le soir, activité physique régulière mais pas en soirée, sieste courte (moins de 20 à 30 minutes) en début d’après-midi.",
    HASS, saisie=unique("+20 à 30 minutes", "2 heures", "3 heures", "Plusieurs heures l’après-midi")))
C(Carte("somm-q-hyg2", "110-03", "prises-en-charge", "Activité physique", "single", 5,
    "Hygiène du sommeil : moment de l’activité physique à éviter ?",
    ["En soirée"],
    ["Éveil", "Température", "Horaire"],
    "Conseils",
    "L’activité physique régulière favorise le sommeil, mais pratiquée en soirée elle retarde l’endormissement (éveil, hausse de température).",
    HASS, saisie=unique("+En soirée", "Le matin", "À midi", "En début d’après-midi")))
C(Carte("somm-q-prev1", "110-07", "prises-en-charge", "Couchage du nourrisson", "single", 5,
    "Nourrisson : position de couchage recommandée ?",
    ["Sur le dos"],
    ["Mort inattendue", "Lit à part", "Prévention"],
    "Prévention",
    "Prévention de la mort inattendue du nourrisson : couchage sur le dos, dans un lit à part (dans la chambre des parents les premiers mois), sur un matelas ferme, sans couette ni oreiller, pièce à 18-20 °C ; alternance jour-nuit marquée et rituel du coucher pour l’apprentissage du sommeil.",
    PED, saisie=unique("+Sur le dos", "Sur le ventre", "Sur le côté calé", "Dans le lit des parents")))
C(Carte("somm-q-prev2", "110-07", "prises-en-charge", "Enfant", "single", 5,
    "Enfant d’âge scolaire : mesure de prévention des troubles du sommeil ?",
    ["Rituel du coucher régulier"],
    ["Horaires", "Écrans", "Chambre"],
    "Prévention",
    "Chez l’enfant : horaires réguliers, rituel du coucher, pas d’écran dans la chambre ni avant le coucher, alternance jour-nuit marquée.",
    PED, saisie=unique("+Rituel du coucher régulier", "Tablette pour s’endormir", "Coucher variable selon l’envie", "Mélatonine chaque soir")))
C(Carte("somm-q-amyg1", "110-22", "prises-en-charge", "Adénoamygdalectomie", "single", 5,
    "SAOS de l’enfant par hypertrophie adéno-amygdalienne : traitement ?",
    ["Adénoamygdalectomie"],
    ["Chirurgie", "Obstacle", "ORL"],
    "Traitement",
    "Hypertrophie amygdalienne obstructive : ronflement, apnées, voix de patate chaude, troubles de déglutition, énurésie secondaire, hyperactivité, troubles de l’attention, parfois cassure de la courbe pondérale ; traitement du SAOS : adénoamygdalectomie.",
    ORL, saisie=unique("+Adénoamygdalectomie", "Pression positive continue d’emblée", "Corticoïdes au long cours", "Antibiotiques répétés")))
C(Carte("somm-q-amyg2", "110-22", "signes", "Énurésie", "single", 5,
    "Enfant ronfleur avec grosses amygdales : signe urinaire possible ?",
    ["Énurésie secondaire"],
    ["Nuit", "Apnées", "Reprise"],
    "Clinique",
    "Le SAOS de l’enfant peut entraîner une énurésie secondaire, une hyperactivité, des troubles de l’attention et une cassure de la courbe pondérale.",
    ORL, saisie=unique("+Énurésie secondaire", "Pollakiurie diurne", "Hématurie", "Rétention urinaire aiguë avec globe vésical")))
C(Carte("somm-q-fdr1", "110-15", "etiologies", "Tour de cou", "single", 5,
    "SAHOS : mesure anthropométrique associée au risque ?",
    ["Tour de cou élevé"],
    ["Voies aériennes", "Graisse", "Anatomie"],
    "Facteurs",
    "Facteurs de risque de SAHOS : obésité, tour de cou élevé, sexe masculin, âge, anomalies anatomiques (rétrognathie, macroglossie), alcool, sédatifs, hypothyroïdie, acromégalie ; complications : HTA résistante, FA, AVC, coronaropathie, diabète, accidents de la route et du travail liés à la somnolence.",
    SFRMS, saisie=unique("+Tour de cou élevé", "Tour de poignet faible", "Taille élevée", "Pointure élevée")))
C(Carte("somm-q-fdr2", "110-15", "complications", "Accidents", "single", 5,
    "SAHOS non traité : complication liée à la somnolence ?",
    ["Accidents de la route"],
    ["Conduite", "Vigilance", "Travail"],
    "Complications",
    "La somnolence diurne du SAHOS expose aux accidents de la route et du travail ; la conduite peut être restreinte jusqu’au traitement efficace.",
    PERMIS, saisie=unique("+Accidents de la route", "Insuffisance hépatique", "Ostéoporose", "Anémie")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("somm-h-etio1", "110-05", "etiologies", "Ronflement de l’enfant", "single", 5,
    "Jeune enfant, ronflement, pauses respiratoires, hyperactivité : cause ?",
    ["Hypertrophie adéno-amygdalienne"],
    ["Apnées", "Végétations"],
    "Étiologie",
    "Insomnie de l’adulte : souvent comorbide d’une pathologie psychiatrique, douleur, médicaments, alcool, SAOS, jambes sans repos. Chez l’enfant, apnées obstructives par hypertrophie adéno-amygdalienne (ronflement, pauses, hyperactivité diurne).",
    SFRMS, saisie=unique("+Hypertrophie adéno-amygdalienne", "Trouble anxieux généralisé", "Hypothyroïdie congénitale", "Reflux gastro-œsophagien nocturne acide")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("somm-g-amyg1", "110-23", "imagerie", "Hypertrophie amygdalienne : signe associé", "single", 5,
    "Enfant, grosses amygdales, ronflements et pauses respiratoires : diagnostic ?",
    ["SAOS de l’enfant"],
    ["Sommeil", "Obstruction"],
    "Cause principale",
    "Chez l’enfant, l’hypertrophie adéno-amygdalienne est la première cause de SAOS : ronflement, pauses, sommeil agité, énurésie, troubles du comportement et de la croissance ; traitement par adénoamygdalectomie.",
    ORL, saisie=unique("+SAOS de l’enfant", "Angine érythémato-pultacée", "Phlegmon péri-amygdalien", "Asthme nocturne de l’enfant")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("somm-f-ins1", "110-09", "methodologie", "Insomnie : durée de l’agenda", "single", 5,
    "Insomnie chronique : durée de tenue de l’agenda du sommeil ?",
    ["2 à 3 semaines"],
    ["Recueil", "Nuits"],
    "Bilan",
    "Insomnie : interrogatoire, agenda du sommeil sur 2 à 3 semaines, recherche de comorbidités (dépression, anxiété, SAOS, jambes sans repos, médicaments) ; la polysomnographie n’est pas indiquée en routine, seulement si doute diagnostique.",
    HASI, saisie=unique("+2 à 3 semaines", "1 nuit", "6 mois", "3 jours")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("somm-e-apn1", "110-13", "seuils", "Apnée : durée", "single", 3,
    "Apnée au cours du sommeil : durée minimale d’arrêt du débit aérien ?",
    ["10 secondes"],
    ["Polygraphie", "IAH", "Événement"],
    "Durée",
    "Apnée : arrêt du débit aérien ≥ 10 s ; hypopnée : baisse du débit ≥ 30 % pendant ≥ 10 s avec désaturation ≥ 3 % ou micro-éveil. SAHOS : IAH ≥ 15 ou ≥ 5 avec symptômes.",
    SFRMS, saisie=unique("+10 secondes", "3 secondes", "30 secondes", "60 secondes")))
C(Carte("somm-e-hyp1", "110-13", "seuils", "Hypopnée : définition", "single", 5,
    "Hypopnée : baisse du débit aérien retenue ?",
    ["≥ 30 % avec désaturation"],
    ["10 secondes", "Micro-éveil", "IAH"],
    "Critère",
    "Hypopnée : baisse du débit aérien ≥ 30 % pendant au moins 10 s, associée à une désaturation ≥ 3 % ou à un micro-éveil.",
    SFRMS, saisie=unique("+≥ 30 % avec désaturation", "≥ 10 % sans désaturation", "≥ 90 %", "≥ 5 % isolée")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("somm-r-epw1", "110-11", "scores", "Échelle d’Epworth", "single", 5,
    "Score d’Epworth de somnolence sévère ?",
    ["> 16"],
    ["Somnolence", "Situations"],
    "Hypersomnolence",
    "Epworth : risque de s’assoupir dans 8 situations de la vie courante (0-24) ; > 10 somnolence excessive, > 16 somnolence sévère. Narcolepsie : cataplexie (perte brutale du tonus musculaire, conscience préservée), tests itératifs de latence d’endormissement (endormissements rapides en sommeil paradoxal).",
    SFRMS, saisie=unique("+> 16", "> 5", "> 30", "> 2")))
C(Carte("somm-r-cat1", "110-11", "signes", "Cataplexie", "multiple", 5,
    "Cataplexie : caractéristiques ?",
    ["Perte brutale du tonus", "Conscience préservée", "Déclenchée par une émotion"],
    ["Narcolepsie", "Rire"],
    "Sémiologie",
    "Cataplexie : perte brutale du tonus musculaire déclenchée par une émotion (rire), conscience préservée ; pathognomonique de la narcolepsie de type 1.",
    SFRMS, saisie=multiple("+Perte brutale du tonus", "+Conscience préservée", "+Déclenchée par une émotion", "Perte de connaissance", "Mouvements cloniques")))
C(Carte("somm-r-saos1", "110-20", "prises-en-charge", "SAOS : traitement", "multiple", 4,
    "SAOS : mesures thérapeutiques ?",
    ["Pression positive continue", "Perte de poids", "Arrêt de l’alcool le soir", "Orthèse d’avancée mandibulaire"],
    ["Positionnel", "Maxillo-facial"],
    "Traitement",
    "Mesures associées : perte de poids, arrêt de l’alcool le soir et des sédatifs, traitement positionnel ; pression positive continue (forme sévère ou symptomatique) ou orthèse d’avancée mandibulaire ; chirurgie ORL ou maxillo-faciale dans des cas sélectionnés.",
    SPLF, saisie=multiple("+Pression positive continue", "+Perte de poids", "+Arrêt de l’alcool le soir", "+Orthèse d’avancée mandibulaire", "Benzodiazépine au coucher", "Oxygène nocturne isolé")))
C(Carte("somm-r-ret1", "110-08", "maladies", "Retard de phase", "single", 5,
    "Coucher à 3 h, sommeil normal en vacances, réveil difficile en semaine ?",
    ["Retard de phase"],
    ["Horaires", "Adolescent"],
    "Différentiel",
    "Syndrome de retard de phase : l’endormissement est tardif mais le sommeil est normal quand l’horaire de lever est libre ; la plainte vient des horaires sociaux imposés (dette de sommeil, moins de 6 h en semaine). Principal diagnostic différentiel de l’insomnie chronique.",
    HASI, saisie=unique("+Retard de phase", "Insomnie psychophysiologique", "Narcolepsie", "Syndrome des jambes sans repos")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("somm-o-def1", "110-04", "maladies", "Troubles du sommeil : classification", "match", 4,
    "Trouble du sommeil et exemple : appariez.",
    ["Appariement"],
    ["ICSD-3", "Nuit"],
    "Classification",
    "Classification : insomnies (difficulté d’endormissement, réveils, réveil précoce ; 15 à 20 % des adultes), hypersomnolences centrales (narcolepsie, hypersomnie idiopathique), troubles respiratoires (apnées), parasomnies (somnambulisme, terreurs nocturnes en début de nuit chez l’enfant), mouvements anormaux liés au sommeil (jambes sans repos).",
    SFRMS, saisie=appariement(("Réveil précoce", "Insomnie"), ("Hypersomnie idiopathique", "Hypersomnolence centrale"), ("Terreurs nocturnes", "Parasomnie"), ("Jambes sans repos", "Mouvement lié au sommeil"))))
C(Carte("somm-o-def2", "110-04", "seuils", "Prévalence de l’insomnie", "unique", 3,
    "Insomnie chronique : prévalence chez l’adulte ?",
    ["15 à 20 %"],
    ["Endormissement", "Population"],
    "Épidémiologie",
    "L’insomnie concerne 15 à 20 % des adultes (difficulté d’endormissement, réveils nocturnes, réveil précoce, avec retentissement diurne) ; chronique si ≥ 3 nuits par semaine depuis ≥ 3 mois.",
    HASI, saisie=unique("+15 à 20 %", "1 à 2 %", "50 à 60 %", "80 à 90 %")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("somm-i-pro1", "110-16", "sante-publique", "SAS et conduite professionnelle", "unique", 5,
    "Chauffeur poids lourd avec SAS traité : condition de reprise ?",
    ["Avis du médecin agréé"],
    ["Groupe lourd", "Maintien de l’éveil"],
    "Permis",
    "La somnolence diurne excessive, quelle qu’en soit la cause, est incompatible avec la conduite. Pour les permis du groupe lourd (poids lourds, transport de personnes), reprise après contrôle de l’efficacité du traitement, avis du médecin agréé, voire tests de maintien de l’éveil.",
    PERMIS, saisie=unique("+Avis du médecin agréé", "Reprise immédiate sans contrôle", "Interdiction définitive", "Simple attestation du patient")))
C(Carte("somm-i-pro2", "110-16", "sante-publique", "Somnolence et travail", "vrai_faux", 5,
    "Somnolence diurne et conduite : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Permis", "Éveil"],
    "Aptitude",
    "La somnolence diurne excessive, quelle qu’en soit la cause, contre-indique la conduite. Groupe lourd : avis du médecin agréé, test de maintien de l’éveil possible. Le travail posté ou de nuit et les postes de sécurité exposent davantage.",
    PERMIS, saisie=vrai_faux("V Somnolence excessive incompatible avec la conduite | Somnolence excessive compatible avec la conduite", "V Test de maintien de l’éveil possible | Test de maintien de l’éveil exclu", "V Postes de sécurité plus exposés | Postes de sécurité moins exposés")))
C(Carte("somm-i-eva1", "110-19", "imagerie", "SAOS : démarche diagnostique", "order", 4,
    "Suspicion de SAOS : démarche ?",
    ["Questionnaire de dépistage", "Polygraphie ventilatoire", "Polysomnographie si non concluante"],
    ["STOP-Bang", "Nocturne"],
    "Diagnostic",
    "Questionnaires de dépistage (STOP-Bang, Epworth pour la somnolence) puis enregistrement nocturne : polygraphie ventilatoire en première intention ; polysomnographie si polygraphie non concluante, suspicion d’autre trouble du sommeil ou comorbidités importantes.",
    SFRMS, saisie=ordre("Questionnaire de dépistage", "Polygraphie ventilatoire", "Polysomnographie si non concluante")))
C(Carte("somm-i-eva2", "110-19", "imagerie", "SAOS : indication de polysomnographie", "multiple", 5,
    "SAOS suspect : indications de polysomnographie d’emblée ?",
    ["Suspicion d’un autre trouble du sommeil", "Comorbidités importantes", "Polygraphie non concluante", "Insuffisance cardiaque sévère"],
    ["Enregistrement", "Laboratoire"],
    "Indications",
    "La polysomnographie (EEG, EOG, EMG) est indiquée si la polygraphie n’est pas concluante, s’il existe une suspicion d’autre trouble du sommeil (narcolepsie, mouvements périodiques) ou des comorbidités importantes (insuffisance cardiaque ou respiratoire, maladie neuromusculaire).",
    SFRMS, saisie=multiple("+Suspicion d’un autre trouble du sommeil", "+Comorbidités importantes", "+Polygraphie non concluante", "+Insuffisance cardiaque sévère", "Ronflement simple chez l’adulte jeune", "Obésité isolée sans symptôme")))
C(Carte("somm-i-enf1", "110-18", "signes", "SAOS de l’enfant", "multiple", 4,
    "Enfant ronfleur : quels signes orientent vers un SAOS ?",
    ["Respiration buccale", "Troubles de l’attention", "Hyperextension du cou pendant le sommeil", "Énurésie secondaire"],
    ["Amygdales", "2 à 6 ans"],
    "Enfant",
    "SAOS de l’enfant (pic 2 à 6 ans, hypertrophie adéno-amygdalienne) : ronflement, pauses, respiration buccale, sommeil agité, hyperextension du cou, sueurs, énurésie ; le jour : troubles de l’attention, hyperactivité, troubles des apprentissages plus qu’une somnolence, retard de croissance.",
    PED, saisie=multiple("+Respiration buccale", "+Troubles de l’attention", "+Hyperextension du cou pendant le sommeil", "+Énurésie secondaire", "Somnolence diurne au premier plan", "Prise de poids rapide")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("somm-l-arc1", "110-01", "mecanismes", "Architecture du sommeil", "truefalse", 3,
    "Sommeil normal de l’adulte : vrai ou faux ?",
    ["Évaluer"],
    ["Cycles", "Hypnogramme"],
    "Architecture",
    "Le sommeil comprend 4 à 6 cycles d’environ 90 minutes, chacun associant sommeil lent léger, sommeil lent profond et sommeil paradoxal (activité EEG rapide, atonie, ≈ 20 à 25 % du temps de sommeil). Le rythme veille-sommeil est réglé par l’horloge du noyau suprachiasmatique (période proche de 24 h, synchronisée par la lumière). Avec l’âge, le sommeil lent profond diminue et les éveils nocturnes augmentent.",
    SFRMS, saisie=vrai_faux("V Paradoxal ≈ 20-25 % | Paradoxal ≈ 60 %", "V Noyau suprachiasmatique | Noyau caudé", "V Éveils plus fréquents avec l’âge | Éveils plus rares avec l’âge")))
C(Carte("somm-l-sjsr1", "110-12", "signes", "Jambes sans repos et mouvements périodiques", "match", 3,
    "Trouble et description : appariez.",
    ["Appariement"],
    ["Nuit", "Membres"],
    "Distinction",
    "Syndrome des jambes sans repos (maladie de Willis-Ekbom) : besoin impérieux de bouger les jambes, souvent associé à des sensations désagréables, au repos, le soir, soulagé par le mouvement. Mouvements périodiques du sommeil : flexions répétées des membres inférieurs pendant le sommeil. Prise en charge : correction d’une carence martiale, arrêt des médicaments aggravants, traitement de fond si gêne.",
    SFRMS, saisie=appariement(("Jambes sans repos", "Besoin impérieux de bouger"), ("Mouvements périodiques", "Flexions répétées pendant le sommeil"), ("Carence martiale", "Facteur à corriger"))))

# --- couverture 2026-12 (vague 23) ---
C(Carte("somm-p-eti1", "110-05", "etiologies", "Insomnie : causes", "multiple", 3,
    "Insomnie : maladies somatiques ou psychiatriques en cause ?",
    ["Pathologie psychiatrique", "Insuffisance cardiaque", "Trouble du rythme circadien"],
    ["Sommeil", "Étiologie"],
    "Étiologies",
    "L’insomnie psychophysiologique est la plus fréquente des primaires ; rechercher une insomnie comorbide d’une pathologie psychiatrique, d’une maladie somatique (insuffisance cardiaque, douleur), d’un trouble du rythme circadien, d’une privation chronique de sommeil ; chez l’enfant, troubles du spectre autistique.",
    SFRMS, saisie=multiple("+Pathologie psychiatrique", "+Insuffisance cardiaque", "+Trouble du rythme circadien", "Myopie forte", "Psoriasis limité aux coudes")))
C(Carte("somm-p-adn1", "110-21", "signes", "Hypertrophie adénoïdienne", "multiple", 3,
    "Hypertrophie des végétations : signes cliniques ?",
    ["Respiration bouche ouverte", "Rhinopharyngites à répétition", "Otites moyennes récidivantes"],
    ["Enfant", "Nez"],
    "Sémiologie",
    "Respiration bouche ouverte, ronflement, faciès adénoïdien, palais ogival, rhinopharyngites à répétition, otites moyennes aiguës récidivantes ; confirmée par nasofibroscopie.",
    ORL, saisie=multiple("+Respiration bouche ouverte", "+Rhinopharyngites à répétition", "+Otites moyennes récidivantes", "Strabisme convergent", "Torticolis congénital")))
C(Carte("somm-p-sas2", "110-15", "sante-publique", "SAHOS et conduite", "unique", 3,
    "SAHOS somnolent non traité : conduite automobile ?",
    ["Restreinte jusqu’au traitement efficace"],
    ["Sommeil", "Permis"],
    "Aptitude",
    "La somnolence diurne du SAHOS expose aux accidents de la route et du travail : la conduite peut être restreinte jusqu’au traitement efficace (contrôle médical d’aptitude).",
    PERMIS, saisie=unique("+Restreinte jusqu’au traitement efficace", "Autorisée sans condition", "Interdite à vie", "Autorisée la nuit")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("somm-n2-hyg1", "110-10", "prises-en-charge", "Contrôle du stimulus", "multiple", 3,
    "Insomnie : règles de contrôle du stimulus ?",
    ["Se coucher seulement si somnolent", "Se lever si pas endormi en 20 minutes", "Heure de lever fixe"],
    ["Sommeil", "Comportement"],
    "Thérapie",
    "Règles de contrôle du stimulus : n’aller au lit qu’en cas de somnolence, faire une activité calme hors du lit si l’on ne s’endort pas en 15 à 20 minutes, lever à heure fixe qui stabilise le rythme veille-sommeil, pas de sieste ; restriction du temps passé au lit puis augmentation progressive.",
    SFRMS, saisie=multiple("+Se coucher seulement si somnolent", "+Se lever si pas endormi en 20 minutes", "+Heure de lever fixe", "Rester au lit pour récupérer", "Sieste longue l’après-midi")))
C(Carte("somm-n2-hyg2", "110-03", "prises-en-charge", "Sport et sommeil", "truefalse", 3,
    "Hygiène du sommeil : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sommeil", "Conseils"],
    "Conseils",
    "L’activité physique régulière en journée favorise le sommeil, mais pratiquée en soirée elle retarde l’endormissement ; dîner léger, éviter repas copieux le soir, caféine et alcool ; chambre calme, sombre, fraîche.",
    HASS, saisie=vrai_faux("V Sport en journée favorable | Sport en journée défavorable", "V Sport tardif retarde l’endormissement | Sport tardif accélère l’endormissement", "V Dîner léger | Repas copieux le soir")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("somm-r2-amy1", "110-23", "signes", "Hypertrophie amygdalienne obstructive", "multiple", 2,
    "Aspect d’une hypertrophie amygdalienne obstructive à l’examen ?",
    ["Amygdales jointives sur la ligne médiane", "Plus de 75 % de l’oropharynx", "Débord des piliers"],
    ["Enfant", "Ronflement"],
    "Gorge",
    "Hypertrophie amygdalienne obstructive : deux amygdales volumineuses, presque jointives sur la ligne médiane, occupant plus de 75 % de l’espace oropharyngé et débordant les piliers (grade 3-4). Première cause de SAOS de l’enfant ; un enregistrement du sommeil se discute si le tableau est atypique.",
    ORL, saisie=multiple("+Amygdales jointives sur la ligne médiane", "+Plus de 75 % de l’oropharynx", "+Débord des piliers", "Enduit blanchâtre en fausses membranes", "Ulcération unilatérale nécrotique")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("somm-s2-ins1", "110-09", "prises-en-charge", "Insomnie : bilan", "truefalse", 2,
    "Insomnie : quand demander une polysomnographie ? Vrai ou faux",
    ["Vrai/Faux"],
    ["Sommeil", "Bilan"],
    "Clinique",
    "Le bilan de l’insomnie est clinique : agenda du sommeil, sévérité de l’insomnie, recherche de comorbidités (dépression, anxiété, douleur), de substances et de médicaments. La polysomnographie n’est pas indiquée en routine : elle se discute si suspicion d’apnées, de mouvements périodiques ou doute diagnostique.",
    HASI, saisie=vrai_faux("V Bilan clinique et agenda | Polysomnographie de routine", "V Rechercher une dépression | Comorbidités sans intérêt", "V Polysomnographie si apnées suspectées | Polysomnographie inutile si apnées")))
C(Carte("somm-s2-sas1", "110-13", "seuils", "SAHOS : définition", "match", 3,
    "Associer chaque IAH à la sévérité du SAHOS.",
    ["Appariement"],
    ["Sommeil", "Index"],
    "Sévérité",
    "SAHOS : symptômes (somnolence, ronflement, pauses respiratoires) et un index d’apnées-hypopnées (IAH) ≥ 5/h ; léger 5 à 15, modéré 15 à 30, sévère ≥ 30. Hypopnée : baisse du débit associée à une désaturation ≥ 3 % ou un micro-éveil. Apnée centrale : absence de commande ventilatoire.",
    SFRMS, saisie=appariement(("5 à 15/h", "Léger"), ("15 à 30/h", "Modéré"), ("≥ 30/h", "Sévère"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("somm-x2-hyp1", "110-11", "signes", "Narcolepsie de type 1", "multiple", 3,
    "Narcolepsie de type 1 : éléments diagnostiques ?",
    ["Cataplexie", "Déficit en hypocrétine", "Endormissements en sommeil paradoxal"],
    ["Narcolepsie", "Vigilance"],
    "Diagnostic",
    "Narcolepsie de type 1 : somnolence diurne, cataplexies, parfois hallucinations hypnagogiques et paralysies du sommeil ; tests itératifs de latence d’endormissement (endormissements rapides en sommeil paradoxal), déficit en hypocrétine dans le LCS. L’échelle d’Epworth évalue le risque de s’assoupir dans 8 situations.",
    SFRMS, saisie=multiple("+Cataplexie", "+Déficit en hypocrétine", "+Endormissements en sommeil paradoxal", "Mouvements périodiques des jambes", "Ronflement isolé")))
C(Carte("somm-x2-ret1", "110-08", "maladies", "Retard de phase", "unique", 2,
    "Coucher tardif, sommeil normal en vacances, lever difficile : diagnostic ?",
    ["Retard de phase"],
    ["Sommeil", "Adolescent"],
    "Rythme",
    "Syndrome de retard de phase : endormissement tardif mais sommeil normal quand l’horaire de lever est libre ; la plainte vient des horaires sociaux imposés (souvent moins de 6 h en semaine). Principal diagnostic différentiel de l’insomnie chronique.",
    SFRMS, saisie=unique("+Retard de phase", "Insomnie psychophysiologique", "Narcolepsie", "Apnées du sommeil")))
C(Carte("somm-x2-ttt1", "110-06", "prises-en-charge", "Traitement de l’insomnie chronique", "truefalse", 2,
    "Insomnie chronique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sommeil", "Traitement"],
    "Approche",
    "Insomnie chronique : traitement des causes, TCC de l’insomnie en première intention (restriction du temps au lit, contrôle du stimulus, hygiène du sommeil). Les hypnotiques sont réservés à l’insomnie aiguë sévère, sur une courte durée ; arrêt progressif en cas de traitement prolongé.",
    HASS, saisie=vrai_faux("V TCC en première intention | Hypnotique au long cours en première intention", "V Arrêt progressif d’un hypnotique | Arrêt brutal d’un hypnotique", "V Restriction du temps au lit | Allongement du temps au lit")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("somm-z2-ins1", "110-05", "etiologies", "Causes médicamenteuses d’insomnie", "multiple", 2,
    "Insomnie : causes médicamenteuses ou toxiques ?",
    ["Corticoïdes", "Bêta-agonistes", "Sevrage en hypnotiques"],
    ["Sommeil", "Nuit"],
    "Iatrogénie",
    "Causes d’insomnie : psychophysiologique (la plus fréquente des primaires), anxiété, dépression, douleur, SAHOS, jambes sans repos, médicaments (corticoïdes, bêta-agonistes, certains antidépresseurs), caféine, alcool, sevrage en hypnotiques ; chez l’enfant : insomnie comportementale, écrans, troubles du spectre autistique.",
    SFRMS, saisie=multiple("+Corticoïdes", "+Bêta-agonistes", "+Sevrage en hypnotiques", "Mélatonine", "Paracétamol")))
C(Carte("somm-z2-sas1", "110-15", "sante-publique", "SAHOS et conduite", "truefalse", 2,
    "SAHOS et conduite automobile : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sommeil", "Volant"],
    "Aptitude",
    "SAHOS : facteurs de risque (obésité, tour de cou, rétrognathie, hypertrophie amygdalienne, obstruction nasale, alcool) ; accidents de la route et du travail liés à la somnolence ; la somnolence non traitée est incompatible avec la conduite jusqu’à traitement efficace, puis contrôle médical d’aptitude (permis du groupe lourd).",
    PERMIS, saisie=vrai_faux("V Conduite déconseillée si somnolence non traitée | Conduite autorisée si somnolence non traitée", "V Contrôle d’aptitude après traitement | Contrôle d’aptitude sans intérêt", "V Accidents du travail liés | Accidents du travail sans lien")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("somm-a3-sti1", "110-10", "prises-en-charge", "Insomnie : contrôle du stimulus", "truefalse", 1,
    "Insomnie chronique, contrôle du stimulus : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lit", "Endormissement"],
    "Règles",
    "Contrôle du stimulus : ne se coucher que somnolent, n’utiliser le lit que pour dormir (pas de travail ni de repas au lit), se lever et faire une activité calme hors du lit si l’on ne s’endort pas en 15 à 20 minutes, heure de lever fixe, éviter les siestes. Restriction du temps au lit puis augmentation progressive.",
    SFRMS, saisie=vrai_faux("V Se lever si non endormi en 20 minutes | Rester au lit jusqu’à l’endormissement", "V Pas de travail au lit | Lecture professionnelle au lit conseillée", "V Éviter les siestes | Sieste longue l’après-midi conseillée")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("somm-b3-mnin1", "110-07", "prises-en-charge", "Prévention de la mort inattendue du nourrisson", "multiple", 1,
    "Couchage du nourrisson : mesures préventives ?",
    ["Couchage sur le dos", "Turbulette sans couette", "Pièce à 18-20 °C"],
    ["Nourrisson", "Sommeil"],
    "Couchage",
    "Prévention de la mort inattendue du nourrisson : couchage sur le dos dans un lit à part dans la chambre des parents les premiers mois, matelas ferme, sans oreiller ni couette, turbulette, pièce à 18-20 °C, pas de tabagisme. Enfant : rituel du coucher, horaires réguliers, alternance jour-nuit marquée, lumière dans la journée, activité physique, pas d’écran le soir.",
    PED, saisie=multiple("+Couchage sur le dos", "+Turbulette sans couette", "+Pièce à 18-20 °C", "Couchage sur le ventre", "Oreiller moelleux")))
C(Carte("somm-b3-adn1", "110-21", "signes", "Végétations adénoïdes : faciès", "multiple", 2,
    "Hypertrophie obstructive des végétations : signes ?",
    ["Faciès adénoïdien", "Palais ogival", "Rhinorrhée chronique"],
    ["Enfant", "Nez"],
    "Signes",
    "Hypertrophie obstructive des végétations adénoïdes : obstruction nasale, respiration buccale (bouche ouverte), ronflement, voix nasonnée, rhinorrhée chronique, faciès adénoïdien, palais ogival, otites séromuqueuses par dysfonction tubaire, parfois apnées du sommeil. Elle est confirmée par nasofibroscopie.",
    ORL, saisie=multiple("+Faciès adénoïdien", "+Palais ogival", "+Rhinorrhée chronique", "Dysphonie aiguë", "Épistaxis unilatérale")))
C(Carte("somm-b3-amy1", "110-22", "signes", "Hypertrophie amygdalienne : retentissement", "multiple", 2,
    "Enfant ronfleur avec grosses amygdales : retentissements possibles ?",
    ["Énurésie secondaire", "Difficultés scolaires", "Cassure pondérale"],
    ["Ronflement", "Apnées"],
    "Retentissement",
    "Hypertrophie amygdalienne obstructive : ronflement, apnées, sommeil agité, sueurs nocturnes, énurésie secondaire ; le jour : hyperactivité, troubles de l’attention, difficultés scolaires, parfois une cassure de la courbe pondérale ; traitement : adénoamygdalectomie si SAOS.",
    ORL, saisie=multiple("+Énurésie secondaire", "+Difficultés scolaires", "+Cassure pondérale", "Hypertension intracrânienne", "Surdité de perception")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("somm-c3-psg1", "110-09", "imagerie", "Insomnie : polysomnographie", "multiple", 2,
    "Insomnie : indications de la polysomnographie ?",
    ["Suspicion d’apnées", "Mouvements périodiques des jambes", "Insomnie résistante"],
    ["Sommeil", "Examen"],
    "Indications",
    "Bilan d’une insomnie chronique : agenda du sommeil sur 2 à 3 semaines, échelles de sévérité de l’insomnie ; polysomnographie seulement si doute diagnostique : elle se discute si suspicion d’apnées, de mouvements périodiques des jambes (jambes sans repos), ou d’insomnie résistante au traitement.",
    HASI, saisie=multiple("+Suspicion d’apnées", "+Mouvements périodiques des jambes", "+Insomnie résistante", "Insomnie récente de 1 semaine", "Mauvaise nuit isolée")))
C(Carte("somm-c3-sahos1", "110-17", "signes", "SAHOS : signes diurnes", "multiple", 2,
    "SAHOS : signes diurnes ?",
    ["Céphalées matinales", "Troubles de la concentration", "Somnolence diurne"],
    ["Apnées", "Journée"],
    "Diurnes",
    "SAHOS de l’adulte : ronflement, pauses respiratoires constatées par le conjoint, réveils en suffocation, nycturie ; diurnes : somnolence (échelle d’Epworth), troubles de la concentration, céphalées matinales, irritabilité ; diagnostic du SAHOS par polygraphie ventilatoire ou polysomnographie.",
    SPLF, saisie=multiple("+Céphalées matinales", "+Troubles de la concentration", "+Somnolence diurne", "Polyurie diurne", "Hyperactivité")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("somm-d3-hyp1", "110-13", "seuils", "Hypopnée : définition", "unique", 3,
    "Hypopnée : critères ?",
    ["Baisse ≥ 30 % avec désaturation ≥ 3 %"],
    ["Sommeil", "Respiration"],
    "Critères",
    "Le syndrome d’apnées-hypopnées obstructives du sommeil associe des symptômes (somnolence, ronflement, sommeil non réparateur) et un index d’apnées-hypopnées ≥ 15/h (5 si symptômes) ; apnée : arrêt du débit ≥ 10 s ; hypopnée : baisse du débit ≥ 30 % pendant ≥ 10 s associée à une désaturation ≥ 3 % ou à un micro-éveil ; apnée centrale : absence de commande ventilatoire.",
    SPLF, saisie=unique("+Baisse ≥ 30 % avec désaturation ≥ 3 %", "Arrêt complet du débit pendant 10 s", "Baisse ≥ 90 % sans désaturation", "Désaturation isolée ≥ 1 % sans baisse du débit aérien")))
C(Carte("somm-d3-amyg1", "110-23", "prises-en-charge", "SAOS de l’enfant : bilan", "unique", 3,
    "Enfant ronfleur, grosses amygdales, tableau typique : enregistrement du sommeil ?",
    ["Non nécessaire"],
    ["Enfant", "Amygdales"],
    "Indication",
    "Chez l’enfant, l’hypertrophie adéno-amygdalienne est la première cause de SAOS (ronflement, pauses, sommeil agité, énurésie, troubles du comportement) ; amygdales se touchant presque (classification de Brodsky 3-4) ; un enregistrement du sommeil se discute si le tableau est atypique ou s’il existe des comorbidités ; traitement : adéno-amygdalectomie.",
    ORL, saisie=unique("+Non nécessaire", "Indispensable avant une chirurgie", "Seulement après 12 ans", "Remplacé par une radiographie du cavum")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("somm-e3-court1", "110-08", "maladies", "Insomnie vs court dormeur", "match", 2,
    "Profil de sommeil et diagnostic : appariez.",
    ["Appariement"],
    ["Sommeil", "Nuit"],
    "Profils",
    "Diagnostic différentiel de l’insomnie chronique : court dormeur (sommeil court sans plainte ni retentissement diurne), retard de phase (endormissement et réveil tardifs, sommeil normal quand les horaires sont libres : adolescents), avance de phase (sujet âgé : coucher et réveil précoces), syndrome des jambes sans repos, apnées du sommeil.",
    SFRMS, saisie=appariement(("Sommeil court sans retentissement", "Court dormeur"), ("Coucher à 3 h, sommeil normal en vacances", "Retard de phase"), ("Coucher à 20 h, réveil à 4 h", "Avance de phase"), ("Impatiences vespérales", "Syndrome des jambes sans repos"))))
C(Carte("somm-e3-hyp1", "110-11", "maladies", "Narcolepsie : tétrade", "multiple", 2,
    "Narcolepsie de type 1 : symptômes ?",
    ["Cataplexie", "Hallucinations hypnagogiques", "Paralysie du sommeil"],
    ["Nuit", "Somnolence"],
    "Symptômes",
    "Hypersomnolence : somnolence diurne excessive (score d’Epworth > 10, sévère > 16) ; causes : privation de sommeil, SAHOS, médicaments sédatifs, dépression, hypersomnies centrales ; narcolepsie de type 1 : somnolence avec accès de sommeil irrépressibles, cataplexie (perte brutale du tonus déclenchée par une émotion, rire), hallucinations hypnagogiques, paralysie du sommeil ; déficit en hypocrétine.",
    SFRMS, saisie=multiple("+Cataplexie", "+Hallucinations hypnagogiques", "+Paralysie du sommeil", "Endormissement difficile le soir", "Réveil trop précoce")))
C(Carte("somm-e3-ppc1", "110-20", "prises-en-charge", "SAHOS : mesures associées", "multiple", 2,
    "SAHOS : mesures associées au traitement ?",
    ["Perte de poids", "Arrêt de l’alcool le soir", "Éviter le décubitus dorsal"],
    ["Sommeil", "Apnées"],
    "Mesures",
    "Traitement du SAHOS : PPC en première intention si IAH ≥ 30 (ou 15-30 avec somnolence sévère ou comorbidité cardiovasculaire), orthèse d’avancée mandibulaire si IAH 15-30 sans comorbidité ou intolérance à la PPC ; mesures associées : perte de poids, arrêt de l’alcool et des sédatifs le soir, traitement positionnel (apnées en décubitus dorsal), prise en charge des facteurs de risque cardiovasculaire ; aptitude à la conduite.",
    SFRMS, saisie=multiple("+Perte de poids", "+Arrêt de l’alcool le soir", "+Éviter le décubitus dorsal", "Benzodiazépine au coucher", "Repas copieux le soir")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("somm-f3-sjsr1", "110-05", "maladies", "Jambes sans repos", "multiple", 2,
    "Syndrome des jambes sans repos : causes secondaires ?",
    ["Carence martiale", "Insuffisance rénale chronique", "Grossesse"],
    ["Nuit", "Jambes"],
    "Causes",
    "Causes de troubles du sommeil : insomnie (anxiété, dépression, douleur, médicaments : corticoïdes, bêta-agonistes ; alcool, café), SAOS, syndrome des jambes sans repos (impatiences vespérales soulagées par le mouvement ; secondaire : carence martiale, insuffisance rénale, grossesse, neuropathie, médicaments : antidépresseurs, neuroleptiques), narcolepsie, troubles du rythme circadien.",
    SFRMS, saisie=multiple("+Carence martiale", "+Insuffisance rénale chronique", "+Grossesse", "Hyperkaliémie", "Hypertension artérielle")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("somm-g3-sas1", "110-15", "scores", "SAHOS : échelle de somnolence", "unique", 2,
    "Échelle évaluant la somnolence diurne dans le SAHOS ?",
    ["Epworth"],
    ["Sommeil", "Échelle"],
    "Échelle",
    "SAHOS : somnolence évaluée par l’échelle d’Epworth (> 10 : somnolence excessive) ; questionnaires de dépistage (STOP-Bang, Berlin) ; diagnostic par polygraphie ventilatoire ou polysomnographie (IAH ≥ 15/h, sévère ≥ 30/h) ; traitement par PPC.",
    SFRMS, saisie=unique("+Epworth", "MMSE", "Fagerström", "Hamilton")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("somm-h3-mor1", "110-07", "sante-publique", "Prévention de la mort inattendue du nourrisson", "multiple", 2,
    "Prévention de la mort inattendue du nourrisson : couchage ?",
    ["Sur le dos", "Lit à part dans la chambre des parents", "Sans oreiller ni couette"],
    ["Nourrisson", "Sommeil"],
    "Couchage",
    "Prévention de la mort inattendue du nourrisson : couchage sur le dos, dans un lit à part dans la chambre des parents les premiers mois, matelas ferme, sans oreiller ni couette, turbulette, pas de tabac ; prévention chez l’enfant : rituels, alternance jour-nuit marquée, pas d’écran avant le coucher ; adulte : lumière dans la journée, activité physique.",
    HASS, saisie=multiple("+Sur le dos", "+Lit à part dans la chambre des parents", "+Sans oreiller ni couette", "Sur le ventre après les tétées", "Dans le lit parental")))
C(Carte("somm-h3-amyg1", "110-22", "signes", "Hypertrophie amygdalienne : signes", "multiple", 2,
    "Hypertrophie amygdalienne obstructive de l’enfant : signes ?",
    ["Ronflement", "Sueurs nocturnes", "Sommeil agité"],
    ["Enfant", "Nuit"],
    "Signes",
    "Hypertrophie amygdalienne obstructive : ronflement, apnées, sueurs nocturnes, sommeil agité, énurésie, troubles de l’attention ; traitement du SAOS : adénoamygdalectomie.",
    ORL, saisie=multiple("+Ronflement", "+Sueurs nocturnes", "+Sommeil agité", "Prise de poids rapide", "Toux productive")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("somm-i3-epw1", "110-17", "scores", "SAHOS : échelle d’Epworth", "unique", 2,
    "Échelle d’Epworth : seuil de somnolence anormale ?",
    ["Score > 10"],
    ["Sommeil", "Score"],
    "Epworth",
    "La somnolence diurne excessive se quantifie par l’échelle d’Epworth : 8 situations cotées de 0 à 3, score sur 24, anormal > 10 ; signes nocturnes : ronflement, pauses respiratoires constatées par l’entourage, nycturie ; diagnostic du SAHOS par polygraphie ventilatoire ou polysomnographie.",
    SFRMS, saisie=unique("+Score > 10", "Score > 3", "Score > 20", "Score > 15 sur 30")))
C(Carte("somm-i3-adn1", "110-21", "signes", "Hypertrophie adénoïdienne : signes", "multiple", 2,
    "Hypertrophie adénoïdienne obstructive de l’enfant : signes ?",
    ["Rhinolalie fermée", "Otites séromuqueuses", "Respiration buccale"],
    ["Enfant", "Nez"],
    "Végétations",
    "Hypertrophie adénoïdienne obstructive : obstruction nasale avec respiration buccale, rhinolalie fermée, ronflement, parfois apnées du sommeil, otites séromuqueuses par dysfonction tubaire, rhinopharyngites récidivantes ; confirmée par nasofibroscopie.",
    ORL, saisie=multiple("+Rhinolalie fermée", "+Otites séromuqueuses", "+Respiration buccale", "Dysphonie aiguë fébrile", "Prurit nasal")))
C(Carte("somm-i3-brod1", "110-23", "signes", "Hypertrophie amygdalienne : aspect", "truefalse", 2,
    "Hypertrophie amygdalienne obstructive : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Gorge"],
    "Brodsky",
    "L’hypertrophie amygdalienne obstructive montre deux amygdales volumineuses, se touchant presque (classification de Brodsky 3-4 : > 50 % de l’oropharynx) ; l’hypertrophie adéno-amygdalienne est la première cause de SAOS de l’enfant (ronflement, sommeil agité, troubles du comportement) ; un enregistrement du sommeil se discute si le tableau est atypique.",
    ORL, saisie=vrai_faux("V Brodsky 3-4 : amygdales obstructives | Brodsky 3-4 : amygdales normales", "V Première cause de SAOS de l’enfant | Cause rare de SAOS de l’enfant", "F Enregistrement du sommeil pour chaque enfant | Enregistrement si tableau atypique")))
C(Carte("somm-i3-hyg1", "110-03", "prises-en-charge", "Hygiène du sommeil", "multiple", 1,
    "Insomnie : horaires, sieste et sport à conseiller ?",
    ["Lever régulier même le week-end", "Sieste courte", "Activité physique en journée"],
    ["Sommeil", "Nuit"],
    "Conseils",
    "Hygiène du sommeil : horaires de lever réguliers même le week-end, chambre calme, sombre et fraîche (éviter la hausse de température), sieste courte, activité physique régulière en journée mais pas en soirée, éviter écrans, caféine et alcool le soir.",
    SFRMS, saisie=multiple("+Lever régulier même le week-end", "+Sieste courte", "+Activité physique en journée", "Sport intense juste avant le coucher", "Café le soir")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("somm-j3-saos1", "110-13", "maladies", "SAOS : définition", "truefalse", 2,
    "Syndrome d’apnées du sommeil : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sommeil", "Respiration"],
    "SAOS",
    "Le SAHOS associe des symptômes (somnolence, sommeil non réparateur, ronflement) et un index d’apnées-hypopnées ≥ 15/h ; apnée obstructive : arrêt du débit aérien par collapsus pharyngé avec persistance des efforts thoraco-abdominaux, terminée par un micro-éveil ; apnée centrale : absence de commande ventilatoire (insuffisance cardiaque avec Cheyne-Stokes, opioïdes, haute altitude).",
    SFRMS, saisie=vrai_faux("V Apnée obstructive : efforts thoraciques persistants | Apnée obstructive : efforts thoraciques absents", "V Apnée centrale : absence de commande ventilatoire | Apnée centrale : collapsus pharyngé", "F Cheyne-Stokes typique du SAOS | Cheyne-Stokes typique des apnées centrales")))
C(Carte("somm-j3-hyps1", "110-11", "maladies", "Hypersomnolence", "truefalse", 2,
    "Hypersomnolence : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sommeil", "Jour"],
    "Epworth",
    "L’échelle d’Epworth évalue le risque de s’assoupir dans 8 situations de la vie courante : un score supérieur à 10 traduit une somnolence diurne excessive ; causes : SAOS, mouvements périodiques, causes centrales (narcolepsie de type 1 : somnolence avec endormissements irrépressibles et cataplexie ; hypersomnie idiopathique), lésions neurologiques, médicaments ; tests itératifs de latence d’endormissement.",
    SFRMS, saisie=vrai_faux("V Epworth : 8 situations | Epworth : 3 situations", "V Score > 10 : somnolence excessive | Score > 20 seulement pathologique", "F Narcolepsie de type 1 sans cataplexie | Narcolepsie de type 1 avec cataplexie")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("somm-l3-cau1", "110-05", "etiologies", "Troubles du sommeil : causes", "match", 2,
    "Associer chaque cause de trouble du sommeil à son trait",
    ["Appariement"],
    ["Sommeil", "Nuit"],
    "Causes",
    "Causes de troubles du sommeil : insomnie psychophysiologique (la plus fréquente des primaires), syndrome des jambes sans repos (impatiences vespérales soulagées par le mouvement), insomnie comorbide d’une pathologie psychiatrique ou somatique, privation chronique de sommeil ; chez l’enfant : apnées obstructives par hypertrophie adéno-amygdalienne, insomnie comportementale, troubles du spectre autistique.",
    SFRMS, saisie=appariement(("Jambes sans repos", "Soulagées par le mouvement"), ("Insomnie psychophysiologique", "Insomnie primaire la plus fréquente"), ("Hypertrophie adéno-amygdalienne", "Apnées de l’enfant"), ("Insomnie comorbide", "Pathologie psychiatrique"))))
C(Carte("somm-l3-sas1", "110-15", "etiologies", "SAHOS : facteurs et complications", "truefalse", 2,
    "Syndrome d’apnées obstructives du sommeil : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sommeil", "Ronflement"],
    "SAHOS",
    "Facteurs de risque de SAHOS : obésité, âge, sexe masculin, anomalies anatomiques (rétrognathie, macroglossie, hypertrophie amygdalienne), obstruction nasale, alcool, sédatifs ; comorbidités : HTA résistante, FA, AVC, diabète ; somnolence évaluée par l’échelle d’Epworth ; diagnostic par polygraphie ventilatoire ; la conduite peut être restreinte jusqu’au traitement efficace (permis du groupe lourd).",
    SPLF, saisie=vrai_faux("V Obstruction nasale | Hyperventilation nasale", "V HTA résistante associée | HTA résistante sans lien", "F Diagnostic par EEG de veille | Diagnostic par polygraphie ventilatoire")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("somm-n3-prev1", "110-07", "sante-publique", "Sommeil : prévention chez l’enfant", "multiple", 2,
    "Sommeil du nourrisson : conseils de prévention ?",
    ["Couchage sur le dos", "Matelas ferme sans oreiller", "Lit à part dans la chambre des parents", "Coucher somnolent mais éveillé"],
    ["Nourrisson", "Couchage"],
    "Prévention",
    "Prévention de la mort inattendue du nourrisson : couchage sur le dos, sur un matelas ferme, dans un lit à part dans la chambre des parents les premiers mois, sans oreiller ni couette, pièce à 18-20 °C, sans tabac ; coucher le nourrisson somnolent mais éveillé pour qu’il apprenne à s’endormir seul ; alternance jour-nuit marquée avec lumière dans la journée.",
    PED, saisie=multiple("+Couchage sur le dos", "+Matelas ferme sans oreiller", "+Lit à part dans la chambre des parents", "+Coucher somnolent mais éveillé", "Couchage sur le ventre après les repas", "Couette épaisse et oreiller")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("somm-o3-eti1", "110-05", "etiologies", "Troubles du sommeil : étiologies", "match", 2,
    "Associer chaque plainte de sommeil à son étiologie",
    ["Appariement"],
    ["Vigilance", "Nuit"],
    "Étiologies",
    "Causes de troubles du sommeil : insomnie psychophysiologique (conditionnement, la plus fréquente des primaires), troubles anxio-dépressifs, syndrome des jambes sans repos (impatiences vespérales soulagées par le mouvement), apnées du sommeil, mauvaise hygiène de sommeil et privation chronique de sommeil, symptôme d’une maladie somatique (douleur, reflux, nycturie), médicaments et substances ; chez l’enfant : hyperactivité diurne, troubles du spectre autistique.",
    SFRMS, saisie=appariement(("Impatiences vespérales soulagées par la marche", "Jambes sans repos"), ("Ronflements et somnolence diurne", "Apnées du sommeil"), ("Réveil précoce et tristesse", "Dépression"), ("Anxiété de ne pas dormir au coucher", "Insomnie psychophysiologique"))))
C(Carte("somm-o3-sas1", "110-15", "complications", "Apnées du sommeil : comorbidités", "multiple", 2,
    "Apnées obstructives du sommeil : complications associées ?",
    ["HTA résistante", "Fibrillation atriale", "Accidents de la route", "Troubles cognitifs"],
    ["Sommeil", "Apnées"],
    "Complications",
    "Facteurs de risque de SAHOS : obésité, âge, sexe masculin, anomalies anatomiques (rétrognathie, hypertrophie amygdalienne, macroglossie), alcool, sédatifs, ménopause ; complications : HTA résistante, troubles du rythme (FA), insuffisance cardiaque, AVC, diabète, troubles cognitifs, accidents (somnolence évaluée par l’échelle d’Epworth) ; la conduite peut être restreinte jusqu’au traitement efficace (permis du groupe lourd).",
    SPLF, saisie=multiple("+HTA résistante", "+Fibrillation atriale", "+Accidents de la route", "+Troubles cognitifs", "Hypotension orthostatique", "Hypothyroïdie")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("somm-q3-ana1", "110-15", "etiologies", "SAHOS : facteurs anatomiques", "multiple", 2,
    "Apnées obstructives du sommeil : facteurs de risque anatomiques ?",
    ["Rétrognathie", "Hypertrophie amygdalienne", "Macroglossie", "Cou large"],
    ["Nuit", "Voies aériennes"],
    "Facteurs",
    "Facteurs de risque de SAHOS : obésité (tour de cou), sexe masculin, âge, anomalies anatomiques (rétrognathie, macroglossie, hypertrophie amygdalienne surtout chez l’enfant, obstruction nasale), alcool et sédatifs ; complications : HTA, troubles du rythme, AVC, accidents par somnolence (aptitude à la conduite, permis du groupe lourd).",
    SFRMS, saisie=multiple("+Rétrognathie", "+Hypertrophie amygdalienne", "+Macroglossie", "+Cou large", "Myopie", "Prognathisme mandibulaire isolé")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("somm-u3-sas1", "110-14", "seuils", "SAHOS : fréquence", "unique", 2,
    "Syndrome d’apnées obstructives du sommeil de l’adulte : que sait-on de sa fréquence ?",
    ["Fréquent et sous-diagnostiqué"],
    ["Sommeil", "Apnée"],
    "Épidémiologie",
    "Épidémiologie du SAHOS : fréquent (plusieurs % des adultes, davantage avec l’âge et l’obésité), prédominance masculine avant la ménopause, largement sous-diagnostiqué ; conséquences : accidents de la route et du travail, risque cardiovasculaire (HTA, AVC, troubles du rythme).",
    SPLF, saisie=unique("+Fréquent et sous-diagnostiqué", "Rare et surdiagnostiqué", "Fréquent, surtout chez la femme jeune", "Exceptionnel avant 70 ans")))

# --- questions nouvelles v69 ---
C(Carte("v69-110-01", "110-02", "seuils", "Fin de la sieste", "unique", 3,
    "Vers quel âge la sieste disparaît-elle normalement ?",
    ["4 à 6 ans"],
    ["École maternelle", "Variable selon l’enfant"],
    "Avant le primaire",
    "La sieste s’espace après 3 ans et disparaît entre 4 et 6 ans ; une sieste persistante après 7 ans fait chercher une dette de sommeil ou une hypersomnie.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+4 à 6 ans", "6 à 12 mois", "12 à 14 ans", "18 à 24 mois")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-110-01", "110-02", "mecanismes", "Sommeil", "unique", 4,
    "Sommeil lent profond : dans quelle partie de la nuit ?",
    ["Premier tiers"],
    ["Récupération physique", "Somnambulisme"],
    "Mécanisme",
    "Le sommeil lent profond domine au premier tiers, le paradoxal au dernier : terreurs nocturnes tôt, cauchemars tard.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Premier tiers", "Dernier tiers", "Milieu exact", "Réveil")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-110-02", "110-09", "scores", "Insomnie", "unique", 6,
    "Score de sévérité de l’insomnie en 7 questions : lequel ?",
    ["ISI"],
    ["Auto-questionnaire", "Seuil à 15"],
    "Évaluation",
    "ISI à 15 ou plus : insomnie clinique ; Epworth mesure la somnolence.",
    ("HAS · Prise en charge du patient adulte se plaignant d’insomnie en médecine générale", "https://www.has-sante.fr"), saisie=unique("+ISI", "Epworth", "Berlin", "STOP-Bang")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-110-03", "110-01", "mecanismes", "Sommeil normal", "unique", 6,
    "Sommeil : quel stade domine au début de la nuit ?",
    ["Lent profond"],
    ["Récupération physique", "Diminue avec l’âge"],
    "Mécanisme",
    "Le paradoxal prédomine en fin de nuit.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+Lent profond", "Paradoxal", "Lent léger N2", "Stade N1")))
C(Carte("v70-110-04", "110-02", "seuils", "Sommeil de l’enfant", "unique", 6,
    "À quel âge un enfant sain peut-il faire ses nuits ?",
    ["3 à 6 mois"],
    ["Rythme jour-nuit installé", "Six à huit heures d’affilée"],
    "Repère",
    "Le rythme circadien se met en place vers 1 à 3 mois.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+3 à 6 mois", "15 jours", "2 ans", "5 ans")))
C(Carte("v70-110-05", "110-03", "sante-publique", "Hygiène du sommeil", "unique", 5,
    "Température idéale de la chambre pour dormir ?",
    ["18 à 20 °C"],
    ["Refroidissement du corps", "Pièce sombre et calme"],
    "Seuil",
    "L’endormissement suit une baisse de la température centrale.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+18 à 20 °C", "12 à 14 °C", "24 à 26 °C", "28 à 30 °C")))
C(Carte("v70-110-06", "110-10", "seuils", "Insomnie", "unique", 6,
    "Café et sommeil : combien d’heures dure la demi-vie de la caféine ?",
    ["≈ 5 h"],
    ["Variable selon les personnes", "Pas après 14-16 h"],
    "Repère",
    "D’où le conseil d’arrêter en début d’après-midi.",
    ("HAS · Prise en charge du patient adulte se plaignant d’insomnie en médecine générale", "https://www.has-sante.fr"), saisie=unique("+≈ 5 h", "≈ 30 min", "≈ 24 h", "≈ 48 h")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-110-07", "110-17", "signes", "Apnées du sommeil", "unique", 6,
    "SAHOS : quel signe urinaire est évocateur la nuit ?",
    ["Nycturie"],
    ["Plusieurs levers", "Peptide natriurétique"],
    "Sémiologie",
    "La pression positive la fait souvent régresser.",
    ("SPLF · Recommandations pour la pratique clinique du SAHOS de l’adulte, 2010", "https://splf.fr"), saisie=unique("+Nycturie", "Hématurie", "Dysurie", "Pollakiurie diurne")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-110-08", "110-01", "mecanismes", "Sommeil", "unique", 7,
    "Sommeil lent profond : quelle sécrétion hypophysaire survient alors ?",
    ["Hormone de croissance"],
    ["Début de nuit", "Enfant surtout"],
    "Biologie",
    "Cortisol : pic au réveil.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+Hormone de croissance", "Cortisol", "Adrénaline", "Hormone thyroïdienne")))
C(Carte("v70-110-09", "110-01", "signes", "Sommeil", "unique", 7,
    "Sommeil paradoxal : quel état des muscles ?",
    ["Atonie"],
    ["Mouvements oculaires rapides", "Rêves"],
    "Sémiologie",
    "Perte dans le trouble comportemental.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+Atonie", "Hypertonie", "Myoclonies continues", "Rigidité")))
C(Carte("v70-110-10", "110-09", "signes", "Insomnie", "unique", 7,
    "Insomnie : quelle envie irrépressible du soir faut-il rechercher ?",
    ["Bouger les jambes"],
    ["Ferritine à doser", "Soulagé par la marche"],
    "Sémiologie",
    "Syndrome des jambes sans repos.",
    ("HAS · Prise en charge du patient adulte se plaignant d’insomnie en médecine générale", "https://www.has-sante.fr"), saisie=unique("+Bouger les jambes", "Manger salé", "Uriner", "Crier")))
C(Carte("v70-110-11", "110-09", "imagerie", "Insomnie", "unique", 7,
    "Insomnie : quelle montre enregistre l’alternance veille-sommeil ?",
    ["Actimètre"],
    ["Poignet, une à deux semaines", "Ambulatoire"],
    "Imagerie",
    "Complète l’agenda.",
    ("HAS · Prise en charge du patient adulte se plaignant d’insomnie en médecine générale", "https://www.has-sante.fr"), saisie=unique("+Actimètre", "Polygraphe", "Oxymètre", "Capnographe")))
C(Carte("v70-110-12", "110-22", "signes", "Hypertrophie amygdalienne", "unique", 7,
    "Enfant ronfleur : comment respire-t-il dans la journée ?",
    ["Bouche ouverte"],
    ["Faciès adénoïdien", "Lèvres sèches"],
    "Sémiologie",
    "Obstruction nasale chronique.",
    ("Collège français d’ORL · Référentiel, hypertrophie adéno-amygdalienne", "https://www.orlfrance.org"), saisie=unique("+Bouche ouverte", "Par le ventre", "Par le nez", "Lèvres pincées")))
C(Carte("v70-110-13", "110-22", "signes", "Hypertrophie amygdalienne", "unique", 7,
    "Hypertrophie amygdalienne : quelle échelle cote la taille ?",
    ["Friedman"],
    ["De 0 à 4", "Espace entre les piliers"],
    "Évaluation",
    "Grade 4 : contact médian.",
    ("Collège français d’ORL · Référentiel, hypertrophie adéno-amygdalienne", "https://www.orlfrance.org"), saisie=unique("+Friedman", "Tanner", "Mallampati", "Glasgow")))
C(Carte("v70-110-14", "110-22", "complications", "Hypertrophie amygdalienne", "unique", 7,
    "Apnées obstructives de l’enfant non traitées : quelle complication cardiaque ?",
    ["Hypertension pulmonaire"],
    ["Hypoxies nocturnes", "Cœur droit"],
    "Repère",
    "Rare mais grave.",
    ("Collège français d’ORL · Référentiel, hypertrophie adéno-amygdalienne", "https://www.orlfrance.org"), saisie=unique("+Hypertension pulmonaire", "Rétrécissement mitral", "Péricardite", "Coarctation")))
C(Carte("v70-110-15", "110-23", "signes", "SAOS de l’enfant", "unique", 7,
    "SAOS de l’enfant : quel signe diurne remplace la somnolence ?",
    ["Hyperactivité"],
    ["Irritabilité, échec scolaire", "Ronflement"],
    "Sémiologie",
    "Cassure staturopondérale possible.",
    ("Collège français d’ORL · Référentiel, hypertrophie adéno-amygdalienne", "https://www.orlfrance.org"), saisie=unique("+Hyperactivité", "Obésité systématique", "Mutisme", "Hypersialorrhée")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-110-16", "110-06", "medicaments", "Troubles du sommeil", "unique", 7,
    "Mélatonine LP dans l’insomnie après 55 ans : quelle dose ?",
    ["2 mg"],
    ["Une à deux heures avant le coucher", "Après TCC"],
    "Dose",
    "Treize semaines au plus, non remboursée.",
    ("HAS · Prise en charge du patient adulte se plaignant d’insomnie en médecine générale", "https://www.has-sante.fr"), saisie=unique("+2 mg", "0,1 mg", "20 mg", "0,02 mg")))
C(Carte("v70-110-17", "110-12", "medicaments", "Jambes sans repos", "unique", 7,
    "Jambes sans repos : au-dessous de quelle ferritine donner du fer ?",
    ["75 µg/L"],
    ["Seuil plus haut que l’anémie", "Contrôle à 3 mois"],
    "Seuil",
    "Même sans anémie.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+75 µg/L", "5 µg/L", "500 µg/L", "1 000 µg/L")))
C(Carte("v70-110-18", "110-12", "medicaments", "Jambes sans repos", "unique", 7,
    "Agoniste dopaminergique au long cours : quel effet paradoxal sur les impatiences ?",
    ["Augmentation"],
    ["Symptômes plus tôt dans la journée", "Bras atteints"],
    "Traitement",
    "Changer pour un gabapentinoïde.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+Augmentation", "Dyskinésie", "Cataplexie", "Effet nocebo")))
C(Carte("v70-110-19", "110-16", "sante-publique", "Apnées du sommeil", "unique", 7,
    "Conducteur traité par PPC : quelle observance minimale par nuit ?",
    ["4 heures"],
    ["70 % des nuits", "Télésuivi"],
    "Durée",
    "Condition de remboursement.",
    ("Arrêté du 28 mars 2022 · Affections médicales incompatibles avec la conduite", "https://www.legifrance.gouv.fr"), saisie=unique("+4 heures", "30 minutes", "1 heure", "10 heures")))
C(Carte("v70-110-20", "110-18", "signes", "Apnées de l’enfant", "unique", 7,
    "SAOS de l’enfant : quel traitement de première ligne ?",
    ["Amygdalectomie et adénoïdectomie"],
    ["3 à 6 ans", "Pharynx encombré"],
    "Sémiologie",
    "Corticoïde nasal si léger.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Amygdalectomie et adénoïdectomie", "PPC d’emblée", "Orthèse d’avancée", "Mélatonine")))
C(Carte("v70-110-21", "110-19", "signes", "Apnées du sommeil", "unique", 7,
    "Questionnaire de dépistage STOP-BANG : à partir de combien le risque est-il notable ?",
    ["3"],
    ["Huit items", "Ronflement, HTA, cou"],
    "Nombre",
    "≥ 5 : haut risque.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+3", "1", "8", "15")))
C(Carte("v70-110-22", "110-20", "prises-en-charge", "Apnées du sommeil", "unique", 7,
    "Orthèse d’avancée mandibulaire : quelle contre-indication ?",
    ["Parodontite sévère"],
    ["Dents piliers nécessaires", "Avis dentaire"],
    "Risque",
    "ATM douloureuse également.",
    ("HAS · Évaluation clinique et économique des dispositifs de traitement du SAHOS, 2014", "https://www.has-sante.fr"), saisie=unique("+Parodontite sévère", "Obésité", "HTA", "Ronflement")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-110-23", "110-14", "sante-publique", "SAOS", "unique", 7,
    "SAOS modéré à sévère : quelle fréquence chez l’homme d’âge moyen ?",
    ["≈ 10 à 20 %"],
    ["Double après la ménopause chez la femme", "Obésité"],
    "Santé publique",
    "Accidents de la route.",
    ("SPLF · Recommandations pour la pratique clinique du SAHOS de l’adulte, 2010", "https://splf.fr"), saisie=unique("+≈ 10 à 20 %", "≈ 50 %", "≈ 70 %", "≈ 1 %")))
C(Carte("v71-110-01", "110-19", "seuils", "SAOS sévère", "unique", 5,
    "Apnées du sommeil : à partir de quel index d’apnées-hypopnées parle-t-on de forme sévère ?",
    ["30 par heure"],
    ["Polygraphie ventilatoire", "Somnolence"],
    "Seuil",
    "Léger de 5 à 15, modéré de 15 à 30, sévère à partir de 30 événements par heure. La pression positive continue est alors le traitement de référence.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+30 par heure", "5 par heure", "15 par heure", "60 par heure")))
C(Carte("v71-110-02", "110-14", "sante-publique", "Fréquence des apnées", "unique", 5,
    "Quelle proportion d’hommes d’âge moyen a des apnées au moins modérées ?",
    ["10 à 20 %"],
    ["Sous-diagnostic", "Surpoids"],
    "Proportion",
    "Chez la femme, la fréquence rejoint celle de l’homme après la ménopause.",
    ("SPLF · Recommandations pour la pratique clinique du SAHOS de l’adulte, 2010", "https://splf.fr"), saisie=unique("+10 à 20 %", "0,1 à 0,5 %", "60 à 70 %", "80 à 90 %")))
C(Carte("v71-110-03", "110-19", "scores", "Questionnaire du ronfleur", "unique", 6,
    "Quel score STOP-BANG fait suspecter des apnées ?",
    ["3"],
    ["Huit questions", "Cou, IMC, âge"],
    "Score",
    "À partir de cinq, le risque d’apnées sévères est élevé.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+3", "1", "6", "8")))
C(Carte("v71-110-04", "110-19", "scores", "Apnées sévères", "unique", 4,
    "Combien d’apnées et hypopnées par heure définissent une forme sévère ?",
    ["30"],
    ["Polygraphie", "PPC"],
    "Nombre",
    "5 à 15 : léger ; 15 à 30 : modéré.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+30", "5", "15", "100")))
C(Carte("v71-110-05", "110-03", "prises-en-charge", "Lumière du soir", "unique", 2,
    "Quel objet éteint-on une heure avant de dormir ?",
    ["Écran"],
    ["Lumière bleue", "Mélatonine retardée"],
    "Objet",
    "Lire sous une lampe douce est une bonne alternative.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+Écran", "Radiateur", "Réveil", "Ventilateur")))
C(Carte("v71-110-06", "110-03", "prises-en-charge", "Dormir l’après-midi", "unique", 3,
    "Quelle sieste peut-on garder quand on souffre d’insomnie ?",
    ["20 à 30 minutes"],
    ["Avant 15 heures", "Assis possible"],
    "Durée",
    "Plus longue, elle entame le besoin de sommeil de la nuit.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+20 à 30 minutes", "2 heures", "3 heures", "90 minutes le soir")))
C(Carte("v71-110-07", "110-03", "prises-en-charge", "Sport du soir", "unique", 3,
    "À quel moment le sport intense gêne-t-il l’endormissement ?",
    ["En soirée"],
    ["Température du corps", "Trois heures avant"],
    "Moment",
    "Pratiqué le jour, il approfondit au contraire le sommeil.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+En soirée", "Le matin", "À midi", "Au réveil")))
C(Carte("v71-110-08", "110-03", "prises-en-charge", "Chambre fraîche", "unique", 3,
    "Quelle température de chambre facilite le sommeil ?",
    ["18 à 20 °C"],
    ["Fraîche, sombre", "Pieds chauds"],
    "Température",
    "S’endormir suppose que la température interne baisse.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+18 à 20 °C", "10 à 12 °C", "24 à 26 °C", "27 à 29 °C")))
C(Carte("v71-110-09", "110-03", "prises-en-charge", "Règle du réveil", "unique", 3,
    "Quel conseil d’horaire aide le plus l’insomniaque ?",
    ["Lever à heure fixe"],
    ["Week-end compris", "Synchronisation"],
    "Conseil",
    "L’heure du lever cale l’horloge mieux que celle du coucher.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+Lever à heure fixe", "Coucher très tôt", "Grasse matinée", "Siestes répétées")))
C(Carte("v71-110-10", "110-17", "scores", "Huit situations", "unique", 4,
    "Quel questionnaire estime le risque de s’endormir dans huit situations ?",
    ["Échelle d’Epworth"],
    ["Sur 24", "Anormal au-delà de 10"],
    "Questionnaire",
    "Elle mesure la somnolence, pas l’apnée elle-même.",
    ("SPLF · Recommandations pour la pratique clinique du SAHOS de l’adulte, 2010", "https://splf.fr"), saisie=unique("+Échelle d’Epworth", "Score de Pittsburgh", "Échelle de Fagerström", "Échelle de Borg")))
C(Carte("v71-110-11", "110-17", "signes", "Lever nocturne", "unique", 4,
    "Quel symptôme urinaire nocturne fait évoquer des apnées du sommeil ?",
    ["Nycturie"],
    ["Peptide natriurétique", "Plusieurs levers"],
    "Symptôme",
    "Elle recule souvent dès les premières nuits de PPC.",
    ("SPLF · Recommandations pour la pratique clinique du SAHOS de l’adulte, 2010", "https://splf.fr"), saisie=unique("+Nycturie", "Énurésie de l’enfant", "Dysurie", "Brûlure")))
C(Carte("v71-110-12", "110-17", "signes", "Témoin de la nuit", "unique", 3,
    "Que décrit le conjoint d’un patient atteint d’apnées du sommeil ?",
    ["Pauses respiratoires"],
    ["Reprise bruyante", "Ronflement"],
    "Signe",
    "Les coups et les cris évoquent un trouble du sommeil paradoxal.",
    ("SPLF · Recommandations pour la pratique clinique du SAHOS de l’adulte, 2010", "https://splf.fr"), saisie=unique("+Pauses respiratoires", "Mouvements dansants", "Cris et coups", "Déambulation")))
C(Carte("v71-110-13", "110-17", "signes", "Tête lourde au réveil", "unique", 3,
    "Quel mal du matin accompagne les apnées du sommeil ?",
    ["Céphalées"],
    ["Disparaissent en matinée", "Hypercapnie nocturne"],
    "Mal",
    "Somnolence, irritabilité et troubles de concentration complètent le tableau.",
    ("SPLF · Recommandations pour la pratique clinique du SAHOS de l’adulte, 2010", "https://splf.fr"), saisie=unique("+Céphalées", "Lombalgies", "Arthralgies", "Otalgies")))
C(Carte("v71-110-14", "110-17", "scores", "Huit situations", "unique", 2,
    "Questionnaire de huit situations d’endormissement : quel résultat est pathologique ?",
    ["Score > 10"],
    ["Maximum 24", "Échelle subjective"],
    "Résultat",
    "Il mesure un ressenti et non la gravité des apnées.",
    ("SPLF · Recommandations pour la pratique clinique du SAHOS de l’adulte, 2010", "https://splf.fr"), saisie=unique("+Score > 10", "Score > 3", "Score < 5", "Score > 24")))
C(Carte("v71-110-15", "110-17", "signes", "Un réveil douloureux", "unique", 2,
    "SAOS : quel symptôme matinal en plus de la fatigue ?",
    ["Céphalées"],
    ["Sommeil non réparateur", "Nycturie"],
    "Symptôme",
    "Elles cèdent en général dans la matinée.",
    ("SPLF · Recommandations pour la pratique clinique du SAHOS de l’adulte, 2010", "https://splf.fr"), saisie=unique("+Céphalées", "Vertiges", "Nausées", "Raideur articulaire")))
C(Carte("v71-110-16", "110-03", "prises-en-charge", "Lumière bleue", "unique", 1,
    "Insomnie d’endormissement d’un adolescent connecté : quel conseil pour le soir ?",
    ["Les arrêter avant le coucher"],
    ["Lumière bleue", "Téléphone hors de la chambre"],
    "Conseil",
    "La lumière bleue retarde la sécrétion de mélatonine.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+Les arrêter avant le coucher", "Baisser seulement le son", "Réduire la taille des caractères", "Les utiliser en mode nuit")))
C(Carte("v71-110-17", "110-03", "mecanismes", "Mélatonine retardée", "unique", 1,
    "Quel objet du quotidien freine la mélatonine avec sa lumière bleue ?",
    ["Écran"],
    ["Téléphone", "Rétine"],
    "Objet",
    "Son usage au lit décale l’horloge interne.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+Écran", "Radio-réveil éteint", "Livre en papier", "Ventilateur")))
C(Carte("v71-110-18", "110-23", "scores", "Quand les amygdales se touchent", "unique", 1,
    "Amygdales de l’enfant qui se touchent presque : quel grade de Friedman ?",
    ["Grade 4"],
    ["Plus de 75 %", "Ronflement"],
    "Grade",
    "Le grade seul ne suffit pas à opérer.",
    ("Collège français d’ORL · Référentiel, hypertrophie adéno-amygdalienne", "https://www.orlfrance.org"), saisie=unique("+Grade 4", "Grade 0", "Grade 2", "Grade 1")))
C(Carte("v71-110-19", "110-23", "signes", "Jamais fatigué, toujours agité", "unique", 1,
    "Enfant ronfleur : quel trouble du comportement traduit son mauvais sommeil ?",
    ["Hyperactivité"],
    ["Attention réduite", "Énurésie"],
    "Signe",
    "Chez l’adulte, on observe plutôt une somnolence.",
    ("Collège français d’ORL · Référentiel, hypertrophie adéno-amygdalienne", "https://www.orlfrance.org"), saisie=unique("+Hyperactivité", "Apathie complète", "Mutisme", "Tics vocaux")))
C(Carte("v71-110-20", "110-22", "prises-en-charge", "Libérer le passage", "unique", 1,
    "Apnées et grosses végétations à 4 ans : quelle intervention ?",
    ["Adénoamygdalectomie"],
    ["Guérison dans trois quarts des cas", "Contrôle après l’opération"],
    "Traitement",
    "Elle guérit la plupart des enfants sans obésité.",
    ("Collège français d’ORL · Référentiel, hypertrophie adéno-amygdalienne", "https://www.orlfrance.org"), saisie=unique("+Adénoamygdalectomie", "Trachéotomie", "Septoplastie", "Pose de drains")))
C(Carte("v71-110-21", "110-22", "signes", "Le visage d’un enfant encombré", "unique", 1,
    "Obstruction du cavum : quel aspect du visage le jour ?",
    ["Bouche ouverte"],
    ["Faciès allongé", "Palais ogival"],
    "Aspect",
    "Cette respiration gêne à la longue la croissance de la face.",
    ("Collège français d’ORL · Référentiel, hypertrophie adéno-amygdalienne", "https://www.orlfrance.org"), saisie=unique("+Bouche ouverte", "Paupières tombantes", "Lèvres pincées", "Joues creusées")))
C(Carte("v71-110-22", "110-22", "scores", "De 1 à 4", "unique", 2,
    "Amygdales jointives cotées 4 : selon quelle classification ?",
    ["Friedman"],
    ["Stades de 1 à 4", "Examen de la gorge"],
    "Classification",
    "Le stade 4 désigne des amygdales qui se touchent.",
    ("Collège français d’ORL · Référentiel, hypertrophie adéno-amygdalienne", "https://www.orlfrance.org"), saisie=unique("+Friedman", "Mallampati", "Epworth", "Cobb")))
C(Carte("v71-110-23", "110-22", "complications", "Le cœur droit fatigue", "unique", 2,
    "Hypoxies nocturnes répétées de l’enfant : quel retentissement vasculaire du poumon ?",
    ["Hypertension pulmonaire"],
    ["Vasoconstriction hypoxique", "Cœur droit à l’échographie"],
    "Complication",
    "Elle régresse le plus souvent après l’opération.",
    ("Collège français d’ORL · Référentiel, hypertrophie adéno-amygdalienne", "https://www.orlfrance.org"), saisie=unique("+Hypertension pulmonaire", "Embolie pulmonaire", "Coarctation de l’aorte", "Fistule artérioveineuse")))
C(Carte("v71-110-24", "110-22", "signes", "Turbulent plutôt que somnolent", "unique", 1,
    "Apnées du sommeil à 6 ans : quel comportement en classe ?",
    ["Hyperactivité, troubles de l’attention"],
    ["Somnolence rare à cet âge", "Résultats en baisse"],
    "Signe",
    "Contrairement à l’adulte, il est rarement somnolent.",
    ("Collège français d’ORL · Référentiel, hypertrophie adéno-amygdalienne", "https://www.orlfrance.org"), saisie=unique("+Hyperactivité, troubles de l’attention", "Mutisme, repli sur soi", "Refus de parler à l’école", "Tics vocaux, compulsions")))
C(Carte("v71-110-25", "110-15", "signes", "Le mètre ruban autour du col", "unique", 2,
    "Ronfleur somnolent : quelle mesure au ruban, en plus de l’IMC, fait craindre des apnées ?",
    ["Tour de cou élevé"],
    ["Plus de 43 cm chez l’homme", "Rétrognathie associée"],
    "Mesure",
    "Le seuil est d’environ 43 cm chez l’homme.",
    ("SPLF · Recommandations pour la pratique clinique du SAHOS de l’adulte, 2010", "https://splf.fr"), saisie=unique("+Tour de cou élevé", "Périmètre crânien élevé", "Tour de mollet élevé", "Envergure élevée")))
C(Carte("v71-110-26", "110-15", "prises-en-charge", "Le camion reste au garage", "unique", 1,
    "Chauffeur routier apnéique qui s’assoupit au volant : que lui annoncer sur la conduite ?",
    ["Restreinte jusqu’au traitement efficace"],
    ["Test de maintien d’éveil si professionnel", "Médecin agréé"],
    "Conduite automobile",
    "Un test de maintien d’éveil est demandé au professionnel.",
    ("SPLF · Recommandations pour la pratique clinique du SAHOS de l’adulte, 2010", "https://splf.fr"), saisie=unique("+Restreinte jusqu’au traitement efficace", "Autorisée de jour seulement", "Interdite à vie", "Libre avec un café")))
C(Carte("v71-110-27", "110-15", "scores", "Huit situations, une note", "unique", 1,
    "Lire, regarder la télévision, attendre au feu : quelle échelle cote le risque de s’assoupir ?",
    ["Epworth"],
    ["Score pathologique au-dessus de 10", "Autoquestionnaire"],
    "Échelle",
    "Un score supérieur à 10 est pathologique.",
    ("SPLF · Recommandations pour la pratique clinique du SAHOS de l’adulte, 2010", "https://splf.fr"), saisie=unique("+Epworth", "Berlin", "Pittsburgh", "Hamilton")))
C(Carte("v71-110-28", "110-09", "seuils", "Noter ses nuits", "unique", 1,
    "Agenda de sommeil avant une thérapie de l’insomnie : pendant combien de temps le remplir ?",
    ["2 à 3 semaines"],
    ["Jours de repos compris", "Chaque matin"],
    "Durée",
    "On le remplit chaque matin, repos compris.",
    ("HAS · Prise en charge du patient adulte se plaignant d’insomnie en médecine générale", "https://www.has-sante.fr"), saisie=unique("+2 à 3 semaines", "1 à 2 nuits", "3 à 4 mois", "1 an")))
C(Carte("v71-110-29", "110-09", "imagerie", "Une montre pour dormir", "unique", 2,
    "Insomnie avec doute sur les horaires : quel appareil porté au poignet ?",
    ["Actimètre"],
    ["Mouvements enregistrés plusieurs jours", "Rythmes circadiens"],
    "Appareil",
    "Il enregistre les mouvements plusieurs jours.",
    ("HAS · Prise en charge du patient adulte se plaignant d’insomnie en médecine générale", "https://www.has-sante.fr"), saisie=unique("+Actimètre", "Holter tensionnel", "Oxymètre de pouls", "Podomètre")))
C(Carte("v71-110-30", "110-09", "signes", "Des fourmis au coucher", "unique", 1,
    "Insomnie d’endormissement : quel besoin nocturne oriente vers une carence en fer ?",
    ["Bouger les jambes"],
    ["Soulagé par la marche", "Ferritine à doser"],
    "Besoin",
    "On dose alors la ferritine.",
    ("HAS · Prise en charge du patient adulte se plaignant d’insomnie en médecine générale", "https://www.has-sante.fr"), saisie=unique("+Bouger les jambes", "Manger du sucré", "Boire de l’eau", "Se laver les mains")))
C(Carte("v71-110-31", "110-21", "signes", "Comme un rhume sans fin", "unique", 1,
    "Cavum encombré par les végétations : comment parle l’enfant ?",
    ["Voix nasonnée"],
    ["« Baban » pour « maman »", "Bouche ouverte la nuit"],
    "Timbre",
    "L’air ne passe plus par le nez pour les consonnes m et n.",
    ("Collège français d’ORL · Référentiel, hypertrophie adéno-amygdalienne", "https://www.orlfrance.org"), saisie=unique("+Voix nasonnée", "Voix bitonale", "Voix soufflée", "Voix grave et rauque")))
C(Carte("v71-110-32", "110-01", "signes", "Le premier tiers de la nuit", "unique", 1,
    "Stade N3 : de quel sommeil s’agit-il ?",
    ["Lent profond"],
    ["Ondes delta amples", "Réveil difficile"],
    "Sommeil",
    "Il se raréfie avec l’âge.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+Lent profond", "Paradoxal", "Léger", "Transitionnel")))
C(Carte("v71-110-33", "110-01", "mecanismes", "Un pic en première partie de nuit", "unique", 2,
    "Quelle hormone hypophysaire est sécrétée surtout la nuit chez l’enfant ?",
    ["Hormone de croissance"],
    ["Pic au stade N3", "Anabolisme"],
    "Hormone",
    "Un manque chronique de sommeil réduit ce pic.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+Hormone de croissance", "Hormone antidiurétique", "Hormone folliculostimulante", "Hormone lutéinisante")))
C(Carte("v71-110-34", "110-01", "mecanismes", "Rêver sans mimer", "unique", 1,
    "Rêver sans bouger : quel état des muscles le permet ?",
    ["Atonie"],
    ["Muscles respiratoires épargnés", "Yeux en mouvement"],
    "État",
    "Sa perte annonce parfois une maladie de Parkinson.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+Atonie", "Hypertonie", "Myoclonies rythmées", "Tremblement de repos")))
C(Carte("v71-110-35", "110-11", "scores", "Huit situations, une note", "unique", 1,
    "Questionnaire de somnolence d’Epworth : quelle note devient anormale ?",
    ["10"],
    ["Score sur 24", "Risque de s’assoupir au volant"],
    "Seuil",
    "Une note normale n’élimine pas un syndrome d’apnées.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+10", "4", "18", "24")))
C(Carte("v71-110-36", "110-11", "scores", "Dormir partout", "unique", 2,
    "Epworth : quelle note traduit une somnolence majeure ?",
    ["> 16"],
    ["Maximum 24", "Conduite déconseillée"],
    "Note",
    "Un test itératif d’endormissement objective la somnolence.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+> 16", "> 4", "> 8", "> 23")))
C(Carte("v71-110-37", "110-19", "imagerie", "La nuit avec électrodes", "unique", 2,
    "SAHOS suspecté : quel examen enregistre l’EEG pendant le sommeil ?",
    ["La polysomnographie"],
    ["Laboratoire de sommeil", "Micro-éveils"],
    "Examen",
    "La polygraphie suffit si la suspicion est forte.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+La polysomnographie", "La polygraphie ventilatoire", "L’oxymétrie", "L’actimétrie")))
C(Carte("v71-110-38", "110-19", "scores", "Huit situations, 24 points", "unique", 1,
    "Explorations d’un SAHOS suspecté : que mesure l’échelle d’Epworth ?",
    ["La somnolence"],
    ["Huit situations", "Plus de 10"],
    "Mesure",
    "Elle ne suffit pas au diagnostic.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+La somnolence", "La saturation nocturne", "Le ronflement", "L’anxiété")))
C(Carte("v71-110-39", "110-19", "imagerie", "Un capteur nasal à domicile", "unique", 2,
    "Forte suspicion de SAHOS sans comorbidité : quel enregistrement suffit ?",
    ["Une polygraphie ventilatoire"],
    ["Débit nasal, efforts", "À domicile"],
    "Examen",
    "L’oxymétrie seule ne suffit pas.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+Une polygraphie ventilatoire", "Une oxymétrie seule", "Une radiographie", "Un EEG de veille")))
C(Carte("v71-110-40", "110-07", "prises-en-charge", "Dans une gigoteuse", "unique", 1,
    "Couchage du nourrisson : que mettre à la place de la couette ?",
    ["Une turbulette"],
    ["Matelas ferme", "Rien dans le lit"],
    "Équipement",
    "On le couche toujours sur le dos.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Une turbulette", "Un drap et une couverture", "Un oreiller plat", "Un drap serré")))
C(Carte("v71-110-41", "110-07", "prises-en-charge", "À portée de bras", "unique", 2,
    "Couchage du nourrisson : où placer son lit les six premiers mois ?",
    ["Dans la chambre des parents"],
    ["Lit séparé", "Allaitement facilité"],
    "Lieu",
    "Le partage du lit, lui, est déconseillé.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Dans la chambre des parents", "Dans le salon", "Dans le lit parental", "Contre un radiateur")))
C(Carte("v71-110-42", "110-14", "sante-publique", "La partie cachée", "unique", 2,
    "Épidémiologie du SAHOS : les chiffres officiels reflètent-ils la réalité ?",
    ["Non, largement sous-diagnostiqué"],
    ["Ronfleurs non explorés", "Fatigue banalisée"],
    "Constat",
    "Sa prévalence augmente avec l’âge et l’obésité.",
    ("SPLF · Recommandations pour la pratique clinique du SAHOS de l’adulte, 2010", "https://splf.fr"), saisie=unique("+Non, largement sous-diagnostiqué", "Non, fortement surestimé", "Oui, presque exacts", "Oui, depuis le dépistage national")))
C(Carte("v71-110-43", "110-10", "prises-en-charge", "Le lit, c’est pour dormir", "unique", 6,
    "Vingt minutes à fixer le plafond : que recommande la thérapie de l’insomnie ?",
    ["Se lever si l’éveil persiste"],
    ["Contrôle du stimulus", "Activité calme"],
    "Consigne",
    "Le lit doit redevenir associé au sommeil.",
    ("HAS · Prise en charge du patient adulte se plaignant d’insomnie en médecine générale", "https://www.has-sante.fr"), saisie=unique("+Se lever si l’éveil persiste", "Regarder l’heure", "Consulter son téléphone", "Prendre un second comprimé")))
C(Carte("v71-110-44", "110-10", "seuils", "L’expresso de 16 heures", "unique", 6,
    "Café de l’après-midi : au bout de combien d’heures la moitié reste-t-elle ?",
    ["Environ 5 h"],
    ["Demi-vie", "Blocage de l’adénosine"],
    "Durée",
    "Elle s’allonge avec la pilule et la grossesse.",
    ("HAS · Prise en charge du patient adulte se plaignant d’insomnie en médecine générale", "https://www.has-sante.fr"), saisie=unique("+Environ 5 h", "Environ 1 h", "Environ 15 h", "Environ 24 h")))
C(Carte("v71-110-45", "110-10", "prises-en-charge", "Moins au lit pour mieux dormir", "unique", 6,
    "Dix heures couché pour cinq heures dormies : que propose la TCC ?",
    ["Limiter au temps de sommeil réel"],
    ["Agenda", "Efficacité à 85 %"],
    "Proposition",
    "On rallonge ensuite par paliers quand l’efficacité dépasse 85 %.",
    ("HAS · Prise en charge du patient adulte se plaignant d’insomnie en médecine générale", "https://www.has-sante.fr"), saisie=unique("+Limiter au temps de sommeil réel", "Allonger la nuit", "Fractionner en deux siestes", "Se coucher plus tôt")))
C(Carte("v71-110-46", "110-02", "seuils", "Le jour et la nuit s’installent", "unique", 6,
    "Quand le rythme veille-sommeil se cale-t-il sur la nuit ?",
    ["Entre 3 et 6 mois"],
    ["Mélatonine endogène", "Rituel du coucher"],
    "Âge",
    "Avant, les réveils sont physiologiques.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Entre 3 et 6 mois", "Dès la naissance", "Vers 18 mois", "Vers 3 ans")))
C(Carte("v71-110-47", "110-06", "medicaments", "Une à deux heures avant le lit", "unique", 7,
    "Circadin : quelle dose par prise ?",
    ["2 mg"],
    ["Libération prolongée", "Treize semaines au plus"],
    "Dose",
    "Le bénéfice est modeste mais le risque de dépendance faible.",
    ("HAS · Prise en charge du patient adulte se plaignant d’insomnie en médecine générale", "https://www.has-sante.fr"), saisie=unique("+2 mg", "0,1 mg", "10 mg", "50 mg")))
C(Carte("v71-110-48", "110-16", "seuils", "La carte de la machine", "unique", 7,
    "Permis et apnées du sommeil : quelle utilisation de la PPC exige-t-on ?",
    ["4 heures"],
    ["Par nuit", "Relevé télétransmis"],
    "Utilisation",
    "Un test de maintien d’éveil est demandé aux professionnels.",
    ("Arrêté du 28 mars 2022 · Affections médicales incompatibles avec la conduite", "https://www.legifrance.gouv.fr"), saisie=unique("+4 heures", "30 minutes", "1 heure", "10 heures")))
C(Carte("v71-110-49", "110-20", "complications", "Des dents pour la tenir", "unique", 7,
    "Orthèse nocturne pour apnées : quel état buccal l’interdit ?",
    ["Parodontite sévère"],
    ["Dents mobiles", "Dix dents par arcade"],
    "État",
    "L’articulation temporomandibulaire est examinée aussi.",
    ("HAS · Évaluation clinique et économique des dispositifs de traitement du SAHOS, 2014", "https://www.has-sante.fr"), saisie=unique("+Parodontite sévère", "Dents blanchies", "Langue géographique", "Carie soignée")))
C(Carte("v71-110-50", "110-18", "prises-en-charge", "Dégager la gorge", "unique", 7,
    "Enfant ronfleur avec pauses respiratoires : quelle chirurgie ?",
    ["Amygdalectomie et adénoïdectomie"],
    ["Hypertrophie lymphoïde", "Guérison fréquente"],
    "Chirurgie",
    "Un contrôle est prévu si l’enfant est obèse.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Amygdalectomie et adénoïdectomie", "Uvuloplastie et septoplastie", "Trachéotomie et turbinectomie", "Frénotomie et glossectomie")))
C(Carte("v71-110-51", "110-04", "signes", "Dormir peu par choix", "unique", 4,
    "Coucher tardif volontaire, lever à 6 h : quel critère d’insomnie manque ?",
    ["Conditions de sommeil adéquates"],
    ["Temps au lit suffisant", "Chambre calme"],
    "Critère",
    "Se priver de sommeil n’est pas être insomniaque.",
    ("HAS · Prise en charge du patient adulte se plaignant d’insomnie en médecine générale", "https://www.has-sante.fr"), saisie=unique("+Conditions de sommeil adéquates", "Fatigue dans la journée", "Ancienneté de trois mois", "Trois nuits par semaine")))
C(Carte("v71-110-52", "110-12", "seuils", "Une réserve à remplir", "unique", 6,
    "Impatiences des jambes : quel objectif de ferritine sous supplémentation ?",
    ["Plus de 75 µg/L"],
    ["Dosage au bilan initial", "Fer oral"],
    "Objectif",
    "Le fer cérébral participe à la synthèse de la dopamine.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+Plus de 75 µg/L", "Plus de 5 µg/L", "Plus de 15 µg/L", "Plus de 500 µg/L")))
C(Carte("v71-110-53", "110-12", "complications", "Plus tôt, plus haut, plus fort", "unique", 7,
    "Ropinirole : symptômes dès midi et gagnant les bras, quel phénomène ?",
    ["Augmentation"],
    ["Dose trop forte", "Années de traitement"],
    "Phénomène",
    "Monter la dose l’aggrave ; on la réduit ou on change de classe.",
    ("SFRMS · Société française de recherche et médecine du sommeil", "https://www.sfrms-sommeil.org"), saisie=unique("+Augmentation", "Sevrage", "Allergie", "Effet nocebo")))
C(Carte("v71-110-54", "110-02", "signes", "En début de nuit", "unique", 4,
    "Somnambulisme : dans quelle partie de la nuit survient-il ?",
    ["Le premier tiers"],
    ["Sommeil lent profond", "Amnésie"],
    "Partie",
    "Les cauchemars viennent plutôt en fin de nuit.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr"), saisie=unique("+Le premier tiers", "Le dernier tiers", "Le petit matin", "La sieste")))
C(Carte("v71-110-55", "110-21", "signes", "Bouche ouverte et cernes", "unique", 2,
    "Grosses végétations chez l’enfant : quel aspect du visage en résulte ?",
    ["Faciès adénoïdien"],
    ["Bouche ouverte, visage allongé", "Respiration buccale"],
    "Aspect",
    "Le palais devient étroit et ogival.",
    ("Collège français d’ORL · Référentiel, hypertrophie adéno-amygdalienne", "https://www.orlfrance.org"), saisie=unique("+Faciès adénoïdien", "Faciès lunaire", "Faciès figé", "Faciès vultueux")))
