"""Item 55 · Développement psychomoteur du nourrisson et de l’enfant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNPU = ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr")
HAS = ("HAS · Troubles du neurodéveloppement : repérage et orientation des enfants à risque (2020)", "https://www.has-sante.fr")
INSERM = ("Inserm · Déficiences intellectuelles, expertise collective (2016)", "https://www.inserm.fr")

LOT = Lot(items=[55], theme={55: "ped"}, icone={55: "child"}, etiquette={55: "Développement psychomoteur"})
C = LOT.cartes.append

C(Carte("dpm-nourrisson", "55-01", "signes", "Étapes motrices du nourrisson", "order", 1,
    "Classez ces acquisitions dans leur ordre d’apparition chez le nourrisson.",
    ["Sourire-réponse, tenue de tête, assis, marche"],
    ["Céphalocaudal", "Mois"],
    "Développement normal du nourrisson",
    "Repères : sourire-réponse vers 6 semaines, tenue de tête vers 3 mois, préhension volontaire vers 4-5 mois, babillage vers 6 mois, station assise sans appui vers 6-9 mois, pince pouce-index vers 9 mois, angoisse de l’étranger vers 8 mois, marche autonome entre 12 et 18 mois, premiers mots vers 12 mois, association de deux mots vers 2 ans. Le développement suit une progression céphalocaudale ; il faut corriger l’âge pour la prématurité jusqu’à 2 ans.",
    CNPU, saisie=ordre("Sourire-réponse", "Tenue de la tête", "Station assise sans appui", "Pince pouce-index", "Marche autonome")))
C(Carte("dpm-marche", "55-02", "seuils", "Âge limite de la marche", "slider", 1,
    "Âge au-delà duquel l’absence de marche autonome impose un bilan, en mois ?",
    ["18"],
    ["Signe d’alerte", "Marche"],
    "Repérage des situations anormales du nourrisson",
    "Signes d’alerte chez le nourrisson : absence de tenue de tête à 4 mois, de station assise à 9-10 mois, de marche autonome à 18 mois, de babillage à 12 mois, de pointage à 18 mois, asymétrie motrice ou préférence manuelle avant 1 an (paralysie), hypotonie, anomalie du périmètre crânien, absence de contact visuel. Toute régression des acquisitions, à tout âge, est une urgence diagnostique. Outils : examens obligatoires du carnet de santé, grille de repérage HAS.",
    HAS, saisie=curseur("Mois", 18, 9, 36, 1, "mois")))
C(Carte("dpm-petit-enfant", "55-03", "signes", "Acquisitions du petit enfant", "match", 2,
    "Associez chaque acquisition à son âge habituel.",
    ["Copier un rond → 3 ans"],
    ["Graphisme", "Langage"],
    "Développement normal du petit enfant",
    "Graphisme : rond vers 3 ans, croix vers 4 ans, carré vers 4-5 ans, triangle vers 5-6 ans, losange vers 7 ans. Langage : association de deux mots vers 2 ans, phrases simples et utilisation du « je » vers 3 ans, langage intelligible par un étranger vers 4 ans. Motricité : monte les escaliers vers 2 ans, tricycle vers 3 ans, saute à cloche-pied vers 4-5 ans, vélo sans roulettes vers 6 ans. Habillage seul vers 4-5 ans.",
    CNPU, saisie=appariement(("Copier un rond", "3 ans"), ("Copier une croix", "4 ans"), ("Copier un triangle", "5 à 6 ans"), ("Associer deux mots", "2 ans"))))
C(Carte("dpm-alerte-2-6", "55-04", "signes", "Signes d’alerte entre 2 et 6 ans", "multi", 2,
    "Quels signes doivent alerter chez un enfant de 3 ans ?",
    ["Pas de phrase, inintelligible, pas de jeu"],
    ["Communication", "Jeu"],
    "Repérage des situations anormales du petit enfant",
    "Signes d’alerte (HAS 2020) : à 2 ans, absence d’association de deux mots, de pointage, de jeu de faire-semblant ; à 3 ans, absence de phrase, langage inintelligible pour l’entourage, incapacité à monter les escaliers ou à jouer avec d’autres enfants ; à 4 ans, ne peut pas copier une croix ni dessiner un bonhomme ; à tout âge, régression, difficultés relationnelles, stéréotypies, inquiétude des parents ou de l’école. Ils justifient une consultation dédiée et l’orientation vers une plateforme de coordination et d’orientation (PCO).",
    HAS, saisie=multiple("+Absence de phrase", "+Langage inintelligible pour l’entourage", "+Absence de jeu avec les autres enfants", "+Perte d’acquisitions", "Ne copie pas encore un losange", "Ne sait pas encore lire")))
C(Carte("dpm-sphincters", "55-05", "seuils", "Contrôle sphinctérien et sommeil", "truefalse", 1,
    "Sommeil, alimentation et propreté de l’enfant : vrai ou faux ?",
    ["Propreté nocturne acquise vers 3-4 ans"],
    ["Énurésie", "Diversification"],
    "Développement de l’alimentation, du sommeil et des sphincters",
    "Propreté diurne vers 2-3 ans, nocturne vers 3-4 ans ; on ne parle d’énurésie qu’après 5 ans. Sommeil : 16-20 h par jour chez le nouveau-né, nuits complètes vers 3-6 mois, sieste jusqu’à 4-5 ans ; coucher sur le dos. Alimentation : lait exclusif jusqu’à 4-6 mois, diversification entre 4 et 6 mois (pas avant 4 mois, pas après 6 mois), introduction précoce des allergènes, morceaux vers 8-10 mois, lait de croissance ou lait infantile jusqu’à 3 ans.",
    CNPU, saisie=vrai_faux("V La propreté nocturne s’acquiert vers 3 à 4 ans | La propreté nocturne s’acquiert vers 12 mois", "V On ne parle d’énurésie qu’après 5 ans | On parle d’énurésie dès 2 ans", "V La diversification débute entre 4 et 6 mois | La diversification débute après 1 an", "F Les allergènes doivent être retardés après 1 an | Les allergènes peuvent être introduits dès 4 mois", "F La propreté diurne est attendue à 12 mois | La propreté diurne est attendue vers 2 à 3 ans")))
C(Carte("dpm-sommeil-alerte", "55-06", "signes", "Troubles de l’alimentation et du sommeil", "multi", 2,
    "Quand un trouble du sommeil ou de l’alimentation devient-il anormal ?",
    ["Retentissement sur croissance ou développement"],
    ["Croissance", "Vie quotidienne"],
    "Repérage des situations anormales",
    "Les difficultés d’endormissement, réveils nocturnes, refus alimentaires et néophobie sont fréquents et souvent transitoires. Ils deviennent préoccupants s’il existe : cassure de la courbe de poids ou de taille, retentissement sur le développement ou le comportement diurne (somnolence, hyperactivité), ronflement avec pauses respiratoires (apnées obstructives), troubles de l’oralité avec fausses routes, contexte de trouble du neurodéveloppement (TSA), dysfonctionnement relationnel parent-enfant, énurésie secondaire (après 6 mois de propreté, rechercher une cause organique ou psychologique).",
    CNPU, saisie=multiple("+Cassure de la courbe de poids", "+Ronflement avec pauses respiratoires", "+Énurésie secondaire", "+Retentissement sur le comportement diurne", "Néophobie alimentaire passagère à 2 ans", "Réveils nocturnes occasionnels à 6 mois")))
C(Carte("dpm-prev-tdi", "55-07", "sante-publique", "Prévalence du trouble du développement intellectuel", "single", 3,
    "Quelle est la prévalence approximative du trouble du développement intellectuel ?",
    ["Environ 1 à 2 %"],
    ["Population générale", "Sévère"],
    "Prévalence du TDI",
    "Le trouble du développement intellectuel (TDI, ex-déficience intellectuelle) touche environ 1 à 2 % de la population (Inserm 2016), dont la forme sévère (QI < 50) environ 0,3 à 0,4 %. Les formes légères sont les plus fréquentes et les plus souvent sans cause identifiée ; une cause génétique est retrouvée plus souvent dans les formes sévères (syndrome de l’X fragile : première cause héréditaire ; trisomie 21 : première cause génétique).",
    INSERM, saisie=unique("+Environ 1 à 2 %", "Environ 0,01 %", "Environ 10 %", "Environ 25 %")))
C(Carte("dpm-prev-tnd", "55-08", "sante-publique", "Prévalence des troubles du neurodéveloppement", "order", 3,
    "Classez ces troubles du neurodéveloppement du plus au moins fréquent chez l’enfant.",
    ["Troubles DYS, TDAH, TSA, TDI"],
    ["Prévalence", "Ensemble"],
    "Prévalence des TND",
    "Les troubles du neurodéveloppement concernent environ 5 à 15 % des enfants selon les définitions. Ordres de grandeur : troubles spécifiques des apprentissages et du langage (DYS) 5 à 8 %, TDAH environ 5 %, trouble du spectre de l’autisme environ 1 %, TDI environ 1 %. Les comorbidités entre TND sont fréquentes (TSA et TDI, TDAH et DYS). Les chiffres varient selon les sources : retenir l’ordre.",
    HAS, saisie=ordre("Troubles spécifiques des apprentissages", "TDAH", "Trouble du spectre de l’autisme")))
C(Carte("dpm-fdr-tnd", "55-09", "etiologies", "Facteurs de risque des TND", "multi", 1,
    "Quels facteurs de risque de trouble du neurodéveloppement justifient une surveillance renforcée ?",
    ["Grande prématurité, alcool fœtal, antécédents familiaux"],
    ["Prématurité", "Toxiques in utero"],
    "Facteurs de risque",
    "Enfants à risque (HAS 2020) : prématurité (surtout avant 32 SA), retard de croissance intra-utérin, encéphalopathie anoxo-ischémique, exposition prénatale à l’alcool, aux toxiques ou à certains médicaments (valproate), infections congénitales (CMV), antécédent de TND chez un apparenté du premier degré, anomalies génétiques, épilepsie précoce, méningite ou traumatisme crânien graves, précarité et carences éducatives. Ils justifient un suivi rapproché du développement jusqu’à au moins 7 ans.",
    HAS, saisie=multiple("+Naissance avant 32 SA", "+Exposition prénatale à l’alcool", "+Exposition in utero au valproate", "+TND chez un frère", "Accouchement par césarienne programmée", "Naissance à terme par voie basse")))
C(Carte("dpm-relationnel", "55-10", "signes", "Repérer un dysfonctionnement relationnel", "multi", 2,
    "Quels signes de dysfonctionnement relationnel repérer chez un nourrisson de 18 mois ?",
    ["Pas de pointage, pas d’attention conjointe"],
    ["Communication non verbale", "Attention conjointe"],
    "Dysfonctionnements relationnels",
    "Signes de trouble de la communication sociale : absence de sourire-réponse, évitement du regard, absence de réponse au prénom, absence de pointage proto-déclaratif et d’attention conjointe à 18 mois, absence de jeu de faire-semblant, intérêts restreints, stéréotypies. Outils : M-CHAT entre 16 et 30 mois. Repérer aussi les dysfonctionnements de la relation parent-enfant : dépression du post-partum, interactions pauvres ou intrusives, carences, négligence, maltraitance.",
    HAS, saisie=multiple("+Absence de pointage", "+Absence de réponse au prénom", "+Évitement du regard", "+Absence de jeu de faire-semblant", "Peur de l’étranger", "Opposition aux consignes")))
C(Carte("dpm-tnd-dx", "55-11", "prises-en-charge", "Parcours diagnostique d’un TND", "truefalse", 2,
    "Diagnostic d’un trouble du neurodéveloppement : vrai ou faux ?",
    ["Orientation vers une PCO, bilan pluridisciplinaire"],
    ["PCO", "Sans attendre"],
    "Modalités du diagnostic d’un TND",
    "Devant des signes d’alerte, le médecin de premier recours fait une consultation dédiée et oriente vers une plateforme de coordination et d’orientation (PCO), qui finance un forfait d’intervention précoce (psychomotricien, ergothérapeute, psychologue) sans attendre le diagnostic. Le diagnostic est clinique et pluridisciplinaire (pédiatre ou pédopsychiatre, bilans orthophonique, psychomoteur, neuropsychologique), selon le DSM-5 ; il comprend un examen de l’audition et de la vision et un bilan étiologique orienté. Les interventions précoces améliorent le pronostic.",
    HAS, saisie=vrai_faux("V L’orientation se fait vers une plateforme de coordination et d’orientation | L’orientation se fait directement vers un hôpital psychiatrique", "V Les interventions débutent sans attendre le diagnostic | Les interventions attendent la confirmation diagnostique", "V L’audition et la vision sont vérifiées | L’audition et la vision sont sans intérêt", "F Il faut attendre l’âge de 6 ans pour poser le diagnostic | Le diagnostic peut être posé avant 6 ans", "F Un EEG suffit au diagnostic | L’EEG n’est pas un outil diagnostique des TND")))
C(Carte("dpm-tdi-dx", "55-12", "prises-en-charge", "Diagnostic du trouble du développement intellectuel", "multi", 2,
    "Quels éléments font partie du diagnostic d’un trouble du développement intellectuel ?",
    ["QI < 70 et déficit adaptatif"],
    ["QI", "Autonomie quotidienne"],
    "Diagnostic du TDI",
    "TDI (DSM-5) : déficit des fonctions intellectuelles (QI < 70, soit 2 écarts-types sous la moyenne, aux tests standardisés type WISC, WPPSI), déficit du fonctionnement adaptatif (conceptuel, social, pratique), début pendant la période de développement. La sévérité se juge sur le fonctionnement adaptatif. Bilan étiologique : examen clinique (dysmorphie, périmètre crânien, peau), analyse chromosomique sur puce à ADN (ACPA), X fragile, voire séquençage d’exome ; IRM cérébrale et EEG selon l’orientation.",
    INSERM, saisie=multiple("+QI inférieur à 70 aux tests standardisés", "+Déficit du fonctionnement adaptatif", "+Début pendant la période de développement", "+Analyse chromosomique sur puce à ADN", "Caryotype suffisant", "QI supérieur à 85")))
C(Carte("dpm-apprentissage", "55-13", "maladies", "Diagnostic d’un trouble des apprentissages", "multi", 2,
    "Quels critères sont requis pour diagnostiquer une dyslexie ?",
    ["Difficultés persistantes malgré aide, intelligence normale"],
    ["Résistance à l’intervention", "Exclusion"],
    "Troubles spécifiques",
    "Trouble spécifique des apprentissages (dyslexie, dysorthographie, dyscalculie) : difficultés persistant au moins 6 mois malgré une aide ciblée, performances nettement inférieures à l’attendu pour l’âge, retentissement scolaire, début pendant la scolarité, et non expliquées par un TDI, un déficit sensoriel, un trouble neurologique ou un défaut d’enseignement. Une dyslexie ne se diagnostique qu’après au moins 18 mois d’apprentissage de la lecture (fin de CE1). Bilan orthophonique, audition, vision, voire bilan neuropsychologique.",
    HAS, saisie=multiple("+Persistance malgré une aide ciblée", "+Absence de déficit sensoriel", "+Absence de trouble du développement intellectuel", "+Retentissement scolaire", "Diagnostic possible dès la grande section de maternelle", "Diagnostic sur un seul trimestre de difficultés")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "dpm-prev-tdi": "edn-055-07-v58",
    "dpm-prev-tnd": "edn-055-08-v58",
    "dpm-nourrisson": "lot-055-01",
    "dpm-marche": "lot-055-02",
    "dpm-petit-enfant": "lot-055-03",
    "dpm-alerte-2-6": "lot-055-04",
    "dpm-sphincters": "lot-055-05",
    "dpm-sommeil-alerte": "lot-055-06",
    "dpm-fdr-tnd": "lot-055-09",
    "dpm-relationnel": "lot-055-10",
    "dpm-tnd-dx": "lot-055-11",
    "dpm-tdi-dx": "lot-055-12",
    "dpm-apprentissage": "lot-055-13"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("dpm-v-tenue", "055-02", "seuils", "Repérage chez le nourrisson", "single", 6,
    "Âge au-delà duquel l’absence de tenue de tête doit alerter ?",
    ["4 mois"],
    ["Axial", "Tonus", "Nuque"],
    "Signe d’alerte",
    "Signes d’alerte chez le nourrisson : pas de tenue de tête à 4 mois, pas de station assise sans appui à 9 mois, pas de marche autonome à 18 mois, absence de babillage à 12 mois, régression à tout âge, asymétrie, troubles du tonus.",
    HAS, saisie=unique("+4 mois", "1 mois", "9 mois", "12 mois")))
C(Carte("dpm-v-langage", "055-04", "signes", "Repérage chez le petit enfant", "truefalse", 6,
    "Signes d’alerte entre 2 et 6 ans : vrai ou faux ?",
    ["Pas de phrase à 3 ans, pas de jeu"],
    ["Langage", "Jeu", "Régression"],
    "Repérage",
    "Signes d’alerte du petit enfant : absence d’association de deux mots à 2 ans, de phrase à 3 ans, langage inintelligible à 4 ans, absence de jeu symbolique ou d’intérêt pour les autres, maladresse importante, régression des acquisitions à tout âge.",
    HAS, saisie=vrai_faux("V L’absence de phrase à 3 ans doit alerter | L’absence de phrase à 3 ans est banale",
                          "V Une régression des acquis alerte à tout âge | Une régression des acquis est banale avant 4 ans",
                          "F L’absence de jeu symbolique est banale à 3 ans | L’absence de jeu symbolique doit alerter à 3 ans")))
C(Carte("dpm-v-enuresie", "055-06", "seuils", "Contrôle sphinctérien", "single", 6,
    "Âge à partir duquel on parle d’énurésie nocturne ?",
    ["5 ans"],
    ["Propreté", "Nuit", "Acquisition"],
    "Seuil",
    "Repérage des situations anormales : énurésie nocturne au-delà de 5 ans, encoprésie au-delà de 4 ans, troubles du sommeil ou de l’alimentation avec retentissement sur la croissance, le développement ou la famille.",
    CNPU, saisie=unique("+5 ans", "2 ans", "3 ans", "8 ans")))
C(Carte("dpm-w-nour", "055-01", "seuils", "Développement du nourrisson", "single", 6,
    "Âge habituel de la station assise sans appui ?",
    ["≈ 9 mois"],
    ["Motricité", "Tenue du tronc", "Étape"],
    "Repère moteur",
    "Repères moteurs : tenue de tête ≈ 3 mois, assis sans appui ≈ 9 mois (alerte si absent à 10 mois), marche autonome 12-18 mois (alerte à 18 mois). Langage : babillage 6-9 mois, premiers mots 12 mois, phrases de 2 mots 24 mois.",
    CNPU, saisie=unique("+≈ 9 mois", "≈ 3 mois", "≈ 18 mois", "≈ 24 mois")))
C(Carte("dpm-w-petit", "055-03", "seuils", "Développement du petit enfant", "single", 6,
    "Âge habituel de la copie d’un rond ?",
    ["3 ans"],
    ["Graphisme", "Motricité fine", "Dessin"],
    "Repère graphique",
    "Graphisme : trait vertical 2 ans, rond 3 ans, croix 4 ans, carré 4-5 ans, triangle 5-6 ans. Bonhomme têtard vers 3-4 ans. Langage : phrases à 3 ans, raconte à 4 ans.",
    CNPU, saisie=unique("+3 ans", "18 mois", "5 ans", "6 ans comme le triangle")))
C(Carte("dpm-w-propr", "055-05", "seuils", "Contrôle sphinctérien", "single", 6,
    "Âge au-delà duquel une énurésie nocturne est pathologique ?",
    ["5 ans"],
    ["Propreté nocturne", "Mictions", "Nuit"],
    "Seuil",
    "Propreté : diurne vers 2-3 ans, nocturne vers 3-5 ans ; énurésie nocturne au-delà de 5 ans. Sommeil : 16 h/j chez le nouveau-né, 12-13 h à 2 ans ; alimentation : diversification entre 4 et 6 mois.",
    CNPU, saisie=unique("+5 ans", "2 ans", "10 ans", "18 mois")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("dpm-u-ali", "055-06", "signes", "Troubles alimentaires du nourrisson", "single", 5,
    "Troubles alimentaires du jeune enfant : signe rendant la situation préoccupante ?",
    ["Fausses routes"],
    ["Oralité", "Déglutition", "Courbe"],
    "Drapeau rouge",
    "Les troubles de l’alimentation, du sommeil ou du contrôle sphinctérien deviennent préoccupants s’il existe une cassure staturo-pondérale, des troubles de l’oralité avec fausses routes, un trouble du neurodéveloppement ou un dysfonctionnement relationnel parent-enfant.",
    CNPU, saisie=unique("+Fausses routes", "Préférence pour le sucré", "Refus des légumes verts", "Repas de 30 minutes")))
C(Carte("dpm-u-enur", "055-06", "maladies", "Énurésie secondaire", "single", 5,
    "Enfant de {6-10} ans, fuites nocturnes après 6 mois de propreté : diagnostic ?",
    ["Énurésie secondaire"],
    ["Propreté acquise", "Rechute", "Contexte"],
    "Contrôle sphinctérien",
    "L’énurésie secondaire survient après au moins 6 mois de propreté ; rechercher un facteur déclenchant psychologique, une infection urinaire, un diabète ou une constipation.",
    CNPU, saisie=unique("+Énurésie secondaire", "Énurésie primaire isolée", "Encoprésie", "Retard d’acquisition de la propreté")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("dpm-s-rep1", "055-02", "signes", "Station assise", "single", 5,
    "Âge habituel d’acquisition de la station assise sans appui ?",
    ["9 à 10 mois"],
    ["Repère", "Tronc", "Carnet de santé"],
    "Repères",
    "Repères : tenue de tête vers 3-4 mois, station assise sans appui vers 9-10 mois, marche vers 12-18 mois ; signes d’alerte : absence de tenue de tête à 4 mois, de station assise à 10 mois, de marche à 18 mois, préférence manuelle avant 1 an, anomalie du périmètre crânien ; repérage lors des examens obligatoires du carnet de santé.",
    HAS, saisie=unique("+9 à 10 mois", "4 mois", "15 mois", "Au-delà de 2 ans")))
C(Carte("dpm-s-rep2", "055-02", "signes", "Préférence manuelle précoce", "single", 6,
    "Nourrisson de 8 mois utilisant toujours la même main : signification ?",
    ["Signe d’alerte"],
    ["Latéralisation", "Hémiplégie", "Avant 1 an"],
    "Neurologie",
    "Une préférence manuelle avant 1 an est un signe d’alerte (déficit moteur de l’autre côté, paralysie cérébrale) imposant un examen neurologique.",
    HAS, saisie=unique("+Signe d’alerte", "Variante normale", "Latéralisation précoce favorable", "Précocité intellectuelle")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("dpm-f-al1", "055-04", "signes", "Développement : 4 ans", "single", 6,
    "Enfant de 4 ans : signe d’alerte en motricité fine ou graphisme ?",
    ["Ne copie pas une croix"],
    ["Dessin", "Graphisme"],
    "Repère",
    "Signes d’alerte 2-6 ans : absence d’association de deux mots à 2 ans, pas de phrase à 3 ans, langage inintelligible, absence de jeu symbolique, incapacité à monter les escaliers, ne copie pas une croix ni ne dessine un bonhomme vers 4 ans.",
    HAS, saisie=unique("+Ne copie pas une croix", "Ne lit pas encore", "N’écrit pas son nom", "Ne fait pas de vélo sans roulettes")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("dpm-d-nour1", "055-01", "signes", "Angoisse de l’étranger", "single", 4,
    "Âge habituel d’apparition de l’angoisse de l’étranger ?",
    ["8 mois"],
    ["Attachement", "Spitz"],
    "Âge",
    "Repères : sourire-réponse 6 semaines, tenue de tête 3 mois, préhension volontaire 4-5 mois, assis 9 mois (alerte si absent à 10 mois), angoisse de l’étranger 8 mois, premiers mots 12 mois, marche 12-18 mois, association de deux mots vers 2 ans. Progression céphalocaudale.",
    CNPU, saisie=unique("+8 mois", "2 mois", "18 mois", "3 ans")))
C(Carte("dpm-d-nour2", "055-01", "signes", "Préhension volontaire", "single", 4,
    "Âge habituel de la préhension volontaire ?",
    ["4-5 mois"],
    ["Main", "Objet"],
    "Âge",
    "Préhension volontaire vers 4-5 mois, pince pouce-index vers 9-10 mois. Le développement suit une progression céphalocaudale.",
    CNPU, saisie=unique("+4-5 mois", "1 mois", "12 mois", "18 mois")))
C(Carte("dpm-d-nour3", "055-01", "signes", "Langage à 2 ans", "single", 5,
    "Enfant de 2 ans : acquisition de langage attendue ?",
    ["Association de deux mots"],
    ["Phrase", "Vocabulaire"],
    "Repère",
    "Premiers mots vers 12 mois, association de deux mots (phrases de 2 mots) vers 24 mois ; alerte si absente.",
    CNPU, saisie=unique("+Association de deux mots", "Babillage canonique", "Récit au passé", "Lecture de lettres")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("dpm-n-tsa1", "055-13", "maladies", "Diagnostic de dyslexie", "single", 4,
    "Dyslexie : délai minimal d’apprentissage avant diagnostic ?",
    ["18 mois"],
    ["Lecture", "CE1"],
    "Délai",
    "Une dyslexie ne se diagnostique qu’après au moins 18 mois d’apprentissage de la lecture. Trouble spécifique des apprentissages : performances nettement inférieures à l’attendu pour l’âge, persistantes malgré une aide ciblée, début pendant la scolarité, non expliquées par une déficience intellectuelle, sensorielle ou un défaut d’enseignement. Bilan orthophonique, psychomoteur ou ergothérapique, voire bilan neuropsychologique.",
    CNPU, saisie=unique("+18 mois", "3 mois", "6 ans", "1 mois")))
C(Carte("dpm-n-tsa2", "055-13", "maladies", "Exclusions du trouble des apprentissages", "multiple", 4,
    "Trouble spécifique des apprentissages : causes à exclure ?",
    ["Déficience intellectuelle", "Déficit sensoriel", "Défaut d’enseignement"],
    ["Spécifique", "Bilan"],
    "Exclusion",
    "Le trouble doit être spécifique : il n’est pas expliqué par une déficience intellectuelle, un déficit visuel ou auditif, ou un défaut d’enseignement.",
    INSERM, saisie=multiple("+Déficience intellectuelle", "+Déficit sensoriel", "+Défaut d’enseignement", "Gaucherie", "Bilinguisme précoce")))
C(Carte("dpm-n-tsa3", "055-13", "maladies", "Bilan de dyslexie", "single", 5,
    "Suspicion de dyslexie : bilan clé ?",
    ["Orthophonique"],
    ["Lecture", "Langage écrit"],
    "Bilan",
    "Le bilan orthophonique du langage écrit est central ; un bilan neuropsychologique (QI) élimine une déficience intellectuelle si besoin.",
    HAS, saisie=unique("+Orthophonique", "EEG", "IRM cérébrale", "Caryotype")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("dvp-m-tsa1", "055-10", "scores", "Repérage de l’autisme", "single", 5,
    "M-CHAT : âge d’utilisation ?",
    ["16 à 30 mois"],
    ["Autisme", "Questionnaire"],
    "Âge",
    "Repérage du trouble du spectre de l’autisme : M-CHAT entre 16 et 30 mois ; signes de trouble de la communication sociale (absence de pointage, de réponse au prénom, d’attention conjointe), intérêts restreints. Repérer aussi les dysfonctionnements de la relation parent-enfant (dépression du post-partum).",
    HAS, saisie=unique("+16 à 30 mois", "Naissance à 3 mois", "6 à 8 ans", "12 à 16 ans")))
C(Carte("dvp-m-tsa2", "055-10", "signes", "Signes d’alerte d’autisme", "multiple", 5,
    "Nourrisson : signes d’alerte d’un TSA ?",
    ["Pas de pointage", "Pas de réponse au prénom", "Intérêts restreints"],
    ["Communication", "Attention conjointe"],
    "Signes",
    "Signes d’alerte : absence de pointage, de réponse au prénom, d’attention conjointe, de babillage, régression du langage, intérêts restreints et comportements répétitifs.",
    HAS, saisie=multiple("+Pas de pointage", "+Pas de réponse au prénom", "+Intérêts restreints", "Marche à 13 mois", "Peur de l’étranger à 8 mois")))
C(Carte("dvp-m-tdi1", "055-12", "seuils", "Trouble du développement intellectuel", "single", 5,
    "Trouble du développement intellectuel : seuil de QI ?",
    ["< 70"],
    ["Écarts-types", "Adaptatif"],
    "Seuil",
    "TDI : déficit intellectuel (QI < 70, soit 2 écarts-types sous la moyenne) et adaptatif, débutant pendant le développement. Bilan étiologique : examen clinique (périmètre crânien, dysmorphie), ACPA puis séquençage d’exome, X fragile, IRM cérébrale selon le contexte.",
    INSERM, saisie=unique("+< 70", "< 100", "< 90", "< 50")))
C(Carte("dvp-m-tdi2", "055-12", "biologie", "Bilan génétique du TDI", "single", 5,
    "TDI inexpliqué : examen génétique de première intention actuel ?",
    ["ACPA ou exome"],
    ["Génome", "Variant"],
    "Examen",
    "Bilan génétique : analyse chromosomique sur puce (ACPA), voire séquençage d’exome ou de génome, et recherche d’X fragile.",
    INSERM, saisie=unique("+ACPA ou exome", "Caryotype standard", "Sérologie CMV", "EEG")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("dpm-r-acq1", "055-03", "signes", "Développement de 2 à 7 ans", "match", 4,
    "Associer acquisition et âge habituel",
    ["Associer"],
    ["Motricité", "Graphisme"],
    "Repères",
    "Monte les escaliers vers 2 ans ; trait vertical 2 ans, rond 3 ans, carré 4 ans, triangle 5 ans, losange vers 7 ans ; langage intelligible par un étranger vers 4 ans ; saute à cloche-pied vers 4-5 ans ; vélo sans roulettes vers 6 ans.",
    CNPU, saisie=appariement(("Monte les escaliers", "2 ans"), ("Cloche-pied", "4-5 ans"), ("Vélo sans roulettes", "6 ans"), ("Copie un losange", "7 ans"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("dpm-i-tnd1", "055-11", "prises-en-charge", "Repérage d’un TND", "order", 4,
    "Suspicion de TND : parcours ?",
    ["Consultation dédiée du médecin", "Adressage à la plateforme TND", "Bilans pluridisciplinaires", "Interventions précoces"],
    ["Forfait", "Repérage"],
    "Parcours",
    "Le médecin de premier recours fait une consultation dédiée (grille de repérage), puis adresse à la plateforme de coordination et d’orientation (PCO), qui finance un forfait d’intervention précoce : bilans orthophonique, psychomoteur (psychomotricien), ergothérapique, neuropsychologique, avec examen de l’audition et de la vision. Les interventions précoces améliorent le pronostic.",
    HAS, saisie=ordre("Consultation dédiée du médecin", "Adressage à la plateforme TND", "Bilans pluridisciplinaires", "Interventions précoces")))
C(Carte("dpm-i-tnd2", "055-11", "prises-en-charge", "Plateforme de coordination TND", "truefalse", 4,
    "Plateformes de coordination et d’orientation TND : vrai ou faux ?",
    ["Évaluer"],
    ["Forfait", "Psychomotricien"],
    "PCO",
    "Les plateformes financent un forfait d’intervention précoce (bilans et interventions de psychomotricien, ergothérapeute, psychologue sans reste à charge) avant tout diagnostic ; le bilan comprend un examen de l’audition et de la vision ; les interventions précoces améliorent le pronostic.",
    HAS, saisie=vrai_faux("V Forfait sans reste à charge | Bilans à la charge des familles", "V Avant tout diagnostic posé | Après le diagnostic posé", "V Audition examinée | Audition hors bilan")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("dpm-l-tdi1", "055-07", "seuils", "Prévalence du TDI", "match", 4,
    "Trouble et prévalence : appariez.",
    ["Appariement"],
    ["Inserm", "Enfant"],
    "Prévalences",
    "TDI (ex-déficience intellectuelle) : environ 1 à 2 % (Inserm 2016), forme sévère (QI < 50) environ 0,3 à 0,4 % ; une cause génétique est retrouvée plus souvent dans les formes sévères ; le syndrome de l’X fragile est la première cause héréditaire. TSA ≈ 1 %, TDAH ≈ 5 %, troubles DYS 5 à 8 %.",
    INSERM, saisie=appariement(("TDI, ensemble des formes", "≈ 1 à 2 %"), ("TDI sévère", "≈ 0,3 à 0,4 %"), ("TDAH", "≈ 5 %"), ("Troubles DYS", "5 à 8 %"))))
C(Carte("dpm-l-tdi2", "055-07", "etiologies", "Cause héréditaire du TDI", "unique", 3,
    "TDI : première cause héréditaire ?",
    ["Syndrome de l’X fragile"],
    ["Génétique", "Garçon"],
    "Cause",
    "Le syndrome de l’X fragile (FMR1) est la première cause héréditaire de TDI ; la trisomie 21, non héréditaire le plus souvent, est la première cause génétique. Une cause génétique est retrouvée plus souvent dans les formes sévères.",
    CNPU, saisie=unique("+Syndrome de l’X fragile", "Trisomie 21", "Syndrome de Turner", "Phénylcétonurie")))
C(Carte("dpm-l-tnd1", "055-08", "seuils", "Prévalence des TND", "unique", 3,
    "Troubles du neurodéveloppement : prévalence chez l’enfant ?",
    ["≈ 5 à 15 %"],
    ["Enfant", "Définitions"],
    "Prévalence",
    "Les troubles du neurodéveloppement concernent environ 5 à 15 % des enfants selon les définitions ; les chiffres varient selon les sources, il faut en retenir l’ordre. Les comorbidités entre TND sont fréquentes (TDAH et DYS, TSA et TDI).",
    HAS, saisie=unique("+≈ 5 à 15 %", "≈ 0,5 %", "≈ 30 à 40 %", "≈ 1 %")))
C(Carte("dpm-l-tnd2", "055-09", "etiologies", "Facteurs de risque des TND", "multiple", 3,
    "Enfant à risque de TND : facteurs ?",
    ["Retard de croissance intra-utérin", "Encéphalopathie anoxo-ischémique", "Apparenté du premier degré atteint"],
    ["Suivi", "Repérage"],
    "Facteurs",
    "Enfants à risque : grande prématurité, retard de croissance intra-utérin, encéphalopathie anoxo-ischémique, exposition prénatale à l’alcool ou à certains toxiques (valproate), infection ou traumatisme crânien graves, antécédent de TND chez un apparenté du premier degré. Ils justifient un suivi rapproché du développement jusqu’à au moins 7 ans.",
    HAS, saisie=multiple("+Retard de croissance intra-utérin", "+Encéphalopathie anoxo-ischémique", "+Apparenté du premier degré atteint", "Allaitement maternel", "Naissance par césarienne programmée à terme")))
C(Carte("dpm-l-tnd3", "055-09", "seuils", "Durée du suivi des enfants à risque", "unique", 3,
    "Enfant à risque de TND : suivi rapproché jusqu’à quel âge ?",
    ["Au moins 7 ans"],
    ["Repérage", "Développement"],
    "Durée",
    "Les enfants à risque de TND (grande prématurité, RCIU, encéphalopathie néonatale…) justifient un suivi rapproché du développement jusqu’à au moins 7 ans (HAS).",
    HAS, saisie=unique("+Au moins 7 ans", "Jusqu’à 6 mois", "Jusqu’à 2 ans", "Jusqu’à 18 ans")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("dpm-c-som1", "055-06", "signes", "Troubles du sommeil ou de l’alimentation préoccupants", "multiple", 3,
    "Trouble alimentaire, du sommeil ou sphinctérien : signes d’alerte ?",
    ["Cassure staturo-pondérale", "Trouble du neurodéveloppement", "Dysfonctionnement parent-enfant"],
    ["Repérage", "Nourrisson"],
    "Alerte",
    "Ils deviennent préoccupants s’il existe une cassure staturo-pondérale, un contexte de trouble du neurodéveloppement, un dysfonctionnement relationnel parent-enfant ; rechercher une cause organique et un facteur déclenchant psychologique.",
    HAS, saisie=multiple("+Cassure staturo-pondérale", "+Trouble du neurodéveloppement", "+Dysfonctionnement parent-enfant", "Réveil nocturne à 6 mois", "Refus d’un aliment nouveau")))
C(Carte("dpm-c-som2", "055-06", "prises-en-charge", "Énurésie secondaire", "unique", 3,
    "Énurésie réapparue après 6 mois de propreté : à rechercher d’abord ?",
    ["Cause organique"],
    ["Propreté", "Enfant"],
    "Démarche",
    "Une énurésie secondaire fait rechercher une cause organique (infection urinaire, diabète, constipation) et un facteur déclenchant psychologique.",
    CNPU, saisie=unique("+Cause organique", "Trouble autistique", "Déficit intellectuel", "Trouble de l’attention")))
C(Carte("dpm-c-pm1", "055-02", "signes", "Préférence manuelle précoce", "unique", 3,
    "Préférence manuelle franche avant 1 an : signification ?",
    ["Déficit moteur controlatéral"],
    ["Latéralité", "Nourrisson"],
    "Alerte",
    "Une préférence manuelle avant 1 an est un signe d’alerte : elle peut traduire un déficit moteur de l’autre côté, imposant un examen neurologique.",
    CNPU, saisie=unique("+Déficit moteur controlatéral", "Précocité intellectuelle", "Latéralité normale", "Trouble visuel")))
C(Carte("dpm-c-pm2", "055-02", "signes", "Signes d’alerte du développement", "multiple", 3,
    "Nourrisson : signes d’alerte du développement psychomoteur ?",
    ["Absence de contact visuel", "Anomalie du périmètre crânien", "Préférence manuelle avant 1 an"],
    ["Repérage", "Carnet de santé"],
    "Alerte",
    "Repérage lors des examens obligatoires du carnet de santé : absence de contact visuel ou de sourire réponse, anomalie du périmètre crânien, préférence manuelle avant 1 an, régression des acquisitions, hypotonie.",
    HAS, saisie=multiple("+Absence de contact visuel", "+Anomalie du périmètre crânien", "+Préférence manuelle avant 1 an", "Marche à 13 mois", "Babillage à 8 mois")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("dpm-s2-ale1", "055-04", "signes", "Développement 2-6 ans : alertes", "multiple", 2,
    "Signes d’alerte du développement entre 2 et 6 ans ?",
    ["Pas d’association de deux mots à 2 ans", "Escaliers impossibles à 3 ans", "Difficultés relationnelles", "Régression des acquis"],
    ["Enfant", "Repérage"],
    "Alerte",
    "Signes d’alerte : absence d’association de deux mots à 2 ans, incapacité à monter les escaliers, difficultés relationnelles, régression des acquis, inquiétude des parents. Ils justifient une consultation dédiée et l’orientation vers une plateforme de coordination et d’orientation (troubles du neurodéveloppement).",
    HAS, saisie=multiple("+Pas d’association de deux mots à 2 ans", "+Escaliers impossibles à 3 ans", "+Difficultés relationnelles", "+Régression des acquis", "Peur du noir à 4 ans", "Ami imaginaire à 4 ans")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("dpm-w2-ac1", "055-01", "signes", "Acquisitions psychomotrices", "match", 2,
    "Associer chaque acquisition à son âge habituel.",
    ["Appariement"],
    ["Nourrisson", "Développement"],
    "Repères",
    "Repères : sourire-réponse 6 semaines, tenue de tête 3 mois, assis sans appui 6-9 mois (alerte si absent à 10 mois), marche 12-18 mois (alerte à 18 mois), premiers mots vers 12 mois, phrases de 2 mots 24 mois. Le développement suit une progression céphalocaudale ; il faut corriger l’âge pour la prématurité jusqu’à 2 ans.",
    HAS, saisie=appariement(("Tenue de tête", "3 mois"), ("Assis sans appui", "6-9 mois"), ("Phrases de 2 mots", "24 mois"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("dpm-x2-tsa1", "055-10", "signes", "Signes d’alerte de l’autisme", "multiple", 2,
    "Signes d’alerte d’un trouble du spectre de l’autisme ?",
    ["Absence de pointage", "Régression du langage", "Pas de réponse au prénom"],
    ["Développement", "Communication"],
    "Repérage",
    "Signes de trouble de la communication sociale : absence de pointage, de babillage, de réponse au prénom, interactions pauvres ; régression du langage ou des interactions à tout âge. Repérer aussi les dysfonctionnements de la relation parent-enfant (dépression du post-partum).",
    HAS, saisie=multiple("+Absence de pointage", "+Régression du langage", "+Pas de réponse au prénom", "Marche à 12 mois", "Babillage à 8 mois")))
C(Carte("dpm-x2-tdi1", "055-12", "signes", "Diagnostic du trouble du développement intellectuel", "truefalse", 2,
    "Trouble du développement intellectuel : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Développement", "QI"],
    "Bilan",
    "Diagnostic : QI inférieur à 2 écarts-types sous la moyenne (≈ 70) avec retentissement adaptatif. Bilan étiologique : examen clinique (périmètre crânien, dysmorphie), analyse chromosomique sur puce à ADN, X fragile, voire séquençage d’exome ; IRM cérébrale selon le contexte.",
    CNPU, saisie=vrai_faux("V QI sous 2 écarts-types | QI sous 1 écart-type", "V Puce à ADN en première intention | Caryotype standard en première intention", "V IRM selon le contexte | IRM de principe")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("dpm-z2-reg1", "055-02", "signes", "Régression psychomotrice", "unique", 2,
    "Régression des acquisitions d’un nourrisson : conduite ?",
    ["Bilan neurologique rapide"],
    ["Développement", "Nourrisson"],
    "Régression",
    "Toute régression des acquisitions est une urgence diagnostique imposant un examen neurologique (encéphalopathie, maladie métabolique, épilepsie). Repérage lors des examens obligatoires du carnet de santé, grille de repérage HAS ; signes d’alerte : asymétrie motrice, absence de contact visuel.",
    HAS, saisie=unique("+Bilan neurologique rapide", "Surveillance à 1 an", "Rééducation d’emblée sans bilan", "Bilan orthophonique à 4 ans")))
C(Carte("dpm-z2-enc1", "055-06", "seuils", "Âge de l’encoprésie", "unique", 2,
    "Encoprésie : âge à partir duquel on la retient ?",
    ["4 ans"],
    ["Propreté", "Enfant"],
    "Âge",
    "Encoprésie : émission de selles inappropriée au-delà de 4 ans ; énurésie : au-delà de 5 ans. Les troubles du sommeil (difficultés d’endormissement, réveils nocturnes) et de l’alimentation deviennent préoccupants s’il existe un retentissement sur la croissance ou le développement.",
    HAS, saisie=unique("+4 ans", "18 mois", "2 ans", "10 ans")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("dpm-c3-alert1", "055-04", "signes", "Développement de 2 à 6 ans : alertes motrices", "multiple", 2,
    "Enfant de 4 ans : signes d’alerte moteurs ?",
    ["Incapacité à monter les escaliers", "Maladresse importante", "Ne copie pas une croix"],
    ["Développement", "Enfant"],
    "Motricité",
    "Signes d’alerte entre 2 et 6 ans : pas de phrase à 3 ans, langage inintelligible, pas de jeu symbolique, incapacité à monter les escaliers, maladresse importante, ne copie pas une croix à 4 ans, inquiétude des parents ; ils justifient une consultation dédiée et l’orientation vers une plateforme de coordination (troubles du neurodéveloppement).",
    HAS, saisie=multiple("+Incapacité à monter les escaliers", "+Maladresse importante", "+Ne copie pas une croix", "Ne fait pas de vélo sans roulettes", "Ne lit pas")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("dpm-e3-fdr1", "055-09", "etiologies", "TND : facteurs de risque", "multiple", 2,
    "Facteurs de risque de troubles du neurodéveloppement ?",
    ["Grande prématurité", "Exposition prénatale au valproate", "Antécédent de TND dans la fratrie"],
    ["Développement", "Grossesse"],
    "Facteurs",
    "Facteurs de risque des TND justifiant un suivi renforcé (au moins jusqu’à 7 ans) : grande prématurité (< 32 SA), RCIU, exposition prénatale à l’alcool, aux toxiques ou au valproate, encéphalopathie néonatale, infection congénitale (CMV), antécédent de TND dans la fratrie, anomalies génétiques.",
    HAS, saisie=multiple("+Grande prématurité", "+Exposition prénatale au valproate", "+Antécédent de TND dans la fratrie", "Allaitement maternel", "Naissance à terme")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("dpm-f3-lang1", "055-02", "signes", "Langage : signes d’alerte", "match", 2,
    "Âge et signe d’alerte du langage : appariez.",
    ["Appariement"],
    ["Nourrisson", "Langage"],
    "Alerte",
    "Signes d’alerte du développement : absence de tenue de tête à 4 mois, de station assise à 10 mois, de marche à 18 mois ; langage : absence de babillage à 12 mois, absence de mot à 18 mois, absence d’association de deux mots à 24 mois ; préférence manuelle avant 1 an, régression des acquisitions, absence de contact visuel.",
    CNPU, saisie=appariement(("12 mois", "Absence de babillage"), ("18 mois", "Aucun mot"), ("24 mois", "Pas d’association de deux mots"))))
C(Carte("dpm-f3-som1", "055-06", "maladies", "Sommeil de l’enfant : terreurs nocturnes", "unique", 2,
    "Jeune enfant, cris en début de nuit, amnésie au réveil : diagnostic ?",
    ["Terreurs nocturnes"],
    ["Enfant", "Nuit"],
    "Diagnostic",
    "Troubles du sommeil de l’enfant : terreurs nocturnes (parasomnie du sommeil lent profond, première partie de nuit, enfant agité non réveillable, amnésie : rassurer, ne pas réveiller), cauchemars (sommeil paradoxal, fin de nuit, souvenir du rêve), somnambulisme, insomnie d’opposition ; anormal si retentissement sur la croissance ou le développement.",
    INSERM, saisie=unique("+Terreurs nocturnes", "Cauchemars", "Épilepsie nocturne", "Syndrome d’apnées du sommeil")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("dpm-j3-tdi1", "055-12", "biologie", "Trouble du développement intellectuel : bilan", "multiple", 2,
    "Trouble du développement intellectuel : bilan étiologique ?",
    ["Recherche d’X fragile", "Mesure du périmètre crânien", "ACPA puce"],
    ["Enfant", "Gène"],
    "Bilan",
    "Trouble du développement intellectuel : début pendant la période de développement, déficit intellectuel et adaptatif ; la sévérité se juge sur le fonctionnement adaptatif ; bilan étiologique : examen clinique (périmètre crânien, dysmorphie), bilan génétique (ACPA puce, recherche d’X fragile, voire séquençage d’exome), IRM cérébrale et EEG selon l’orientation, bilan métabolique.",
    CNPU, saisie=multiple("+Recherche d’X fragile", "+Mesure du périmètre crânien", "+ACPA puce", "Ostéodensitométrie", "Coloscopie")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("dpm-k3-prev1", "055-07", "seuils", "Trouble du développement intellectuel : prévalence", "truefalse", 2,
    "Prévalence du trouble du développement intellectuel : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Gène"],
    "Prévalence",
    "Le trouble du développement intellectuel (ex-déficience intellectuelle) touche 1 à 2 % de la population ; formes sévères environ 0,3 à 0,4 % (Inserm 2016) ; les formes légères sont les plus fréquentes ; une cause génétique est retrouvée plus souvent dans les formes sévères ; trisomie 21 : première cause génétique ; le syndrome de l’X fragile est la première cause héréditaire.",
    INSERM, saisie=vrai_faux("V Formes légères les plus fréquentes | Formes sévères les plus fréquentes", "V X fragile : première cause héréditaire | X fragile : cause exceptionnelle", "F Cause génétique plus fréquente dans les formes légères | Cause génétique plus fréquente dans les formes sévères")))
C(Carte("dpm-k3-tnd1", "055-08", "seuils", "TND : prévalence", "truefalse", 2,
    "Prévalence des troubles du neurodéveloppement : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Développement"],
    "Ordres de grandeur",
    "Les troubles du neurodéveloppement concernent environ 5 à 15 % des enfants selon les définitions ; TSA environ 1 %, TDAH environ 5 %, troubles des apprentissages environ 8 % ; les chiffres varient selon les sources : retenir l’ordre de grandeur ; les comorbidités entre TND sont fréquentes.",
    HAS, saisie=vrai_faux("V Autisme environ 1 % | Autisme environ 20 %", "V Comorbidités entre TND fréquentes | Comorbidités entre TND exceptionnelles", "F TND chez moins de 1 enfant sur 1 000 | TND chez 5 à 15 % des enfants")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("dpm-l3-rep1", "055-06", "signes", "Sommeil et propreté : repérage", "match", 2,
    "Associer chaque trouble de l’enfant à sa caractéristique",
    ["Appariement"],
    ["Enfant", "Sommeil"],
    "Repérage",
    "Encoprésie : émission de selles inappropriée au-delà de 4 ans ; énurésie secondaire : après au moins 6 mois de propreté, rechercher un facteur déclenchant psychologique ; terreurs nocturnes : parasomnie du sommeil lent profond en première partie de nuit, enfant agité non réveillable, amnésie ; cauchemars : sommeil paradoxal, en fin de nuit, enfant réveillé qui se souvient ; préoccupant s’il existe une cassure staturo-pondérale.",
    CNPU, saisie=appariement(("Encoprésie", "Selles inappropriées après 4 ans"), ("Énurésie secondaire", "Après 6 mois de propreté"), ("Terreurs nocturnes", "Agité non réveillable"), ("Cauchemars", "Fin de nuit, souvenir du rêve"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("dpm-m3-dev1", "055-02", "signes", "Développement psychomoteur : alerte", "multiple", 2,
    "Développement du nourrisson : signes d’alerte ?",
    ["Régression des acquisitions", "Asymétrie motrice", "Pas de station assise sans appui à 10 mois"],
    ["Nourrisson", "Développement"],
    "Alerte",
    "Repérage lors des examens obligatoires du carnet de santé (grille de repérage HAS) : absence de station assise sans appui vers 9-10 mois, absence de marche à 18 mois, absence d’association de deux mots à 24 mois, absence de sourire réponse à 3 mois, asymétrie motrice, troubles du tonus ; toute régression des acquisitions est une urgence diagnostique imposant un examen neurologique.",
    HAS, saisie=multiple("+Régression des acquisitions", "+Asymétrie motrice", "+Pas de station assise sans appui à 10 mois", "Pas de marche à 12 mois", "Pas de phrases à 12 mois")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("dpm-o3-som1", "055-06", "signes", "Développement : repérage des situations anormales", "truefalse", 2,
    "Développement de l’enfant : situations anormales à repérer (sommeil, repas, propreté), vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Développement"],
    "Repérage",
    "Les troubles du sommeil, de l’alimentation et du contrôle sphinctérien deviennent préoccupants s’il existe un retentissement sur la croissance (cassure staturo-pondérale), un retentissement familial ou scolaire ; terreurs nocturnes : parasomnie du sommeil lent profond en première partie de nuit, bénigne ; énurésie secondaire : rechercher un facteur déclenchant psychologique ; refus alimentaires du jeune enfant fréquents.",
    CNPU, saisie=vrai_faux("V Terreurs nocturnes en première partie de nuit | Terreurs nocturnes en fin de nuit", "V Cassure de croissance préoccupante | Cassure de croissance anodine", "F Énurésie secondaire sans recherche de cause | Énurésie secondaire : chercher un déclencheur")))
C(Carte("dpm-o3-dev1", "055-02", "signes", "Développement psychomoteur : signes d’alerte", "match", 2,
    "Associer chaque absence d’acquisition à l’âge où elle doit alerter",
    ["Appariement"],
    ["Nourrisson", "Acquisitions"],
    "Repérage",
    "Signes d’alerte (grille de repérage HAS) : absence de sourire réponse à 3 mois, absence de tenue de tête à 4 mois, absence de station assise sans appui à 10 mois, absence de marche à 18 mois, absence d’association de deux mots à 24 mois ; troubles du tonus ; toute régression des acquisitions est une urgence diagnostique imposant un examen neurologique ; repérage lors des examens obligatoires du carnet de santé.",
    HAS, saisie=appariement(("Sourire réponse", "3 mois"), ("Tenue de tête", "4 mois"), ("Marche autonome", "18 mois"), ("Association de deux mots", "24 mois"))))

# --- questions nouvelles v69 ---
C(Carte("v69-055-01", "055-05", "seuils", "Sommeil de nuit du nourrisson", "unique", 4,
    "Vers quel âge le sommeil de nuit d’un bébé s’allonge-t-il ?",
    ["3 à 4 mois"],
    ["Rythme veille-sommeil", "Mélatonine"],
    "Fin des coliques",
    "Le rythme circadien s’installe entre 1 et 4 mois : vers 3 à 4 mois, la plupart des nourrissons dorment 6 à 8 heures d’affilée.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+3 à 4 mois", "15 jours", "12 mois", "2 ans")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-055-01", "055-03", "signes", "Développement psychomoteur", "unique", 4,
    "Enfant qui associe deux mots : âge attendu ?",
    ["2 ans"],
    ["« Encore gâteau »", "Environ 50 mots"],
    "Repère",
    "Deux mots associés vers 2 ans ; phrases de trois mots et « je » vers 3 ans.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+2 ans", "12 mois", "3 ans", "4 ans")))
C(Carte("v70-055-02", "055-05", "signes", "Développement psychomoteur", "unique", 4,
    "Propreté diurne : âge habituel d’acquisition ?",
    ["2 à 3 ans"],
    ["Avant la propreté nocturne", "Maturation sphinctérienne"],
    "Repère",
    "La propreté de jour s’acquiert entre 2 et 3 ans, de nuit entre 3 et 5 ans.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+2 à 3 ans", "6 à 9 mois", "12 mois", "5 à 6 ans")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-055-03", "055-04", "signes", "Développement psychomoteur", "unique", 4,
    "À quel âge un enfant fait-il une phrase de trois mots avec « je » ?",
    ["3 ans"],
    ["Sujet, verbe, complément", "Donne son prénom"],
    "Repère",
    "3 ans : « je », phrases, tricycle, cercle.",
    ("HAS · Troubles du neurodéveloppement : repérage et orientation des enfants à risque (2020)", "https://www.has-sante.fr"), saisie=unique("+3 ans", "1 an", "18 mois", "6 ans")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-055-04", "055-03", "seuils", "Développement psychomoteur", "unique", 3,
    "Pédaler sur un tricycle : quel âge attendu ?",
    ["3 ans"],
    ["Motricité globale", "Copie d’un rond"],
    "Repère",
    "À 3 ans, l’enfant pédale, monte l’escalier en alternant et dit son prénom.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+3 ans", "18 mois", "5 ans", "7 ans")))
C(Carte("v70-055-05", "055-04", "seuils", "Langage", "unique", 4,
    "Enfant qui commence à dire « je » : quel âge ?",
    ["3 ans"],
    ["Phrases avec verbe", "Notion de soi"],
    "Repère",
    "L’usage du « je » vers 3 ans marque la conscience de soi ; absent à 4 ans, il inquiète.",
    ("HAS · Troubles du neurodéveloppement : repérage et orientation des enfants à risque (2020)", "https://www.has-sante.fr"), saisie=unique("+3 ans", "1 an", "18 mois", "6 ans")))
C(Carte("v70-055-06", "055-05", "signes", "Sommeil de l’enfant", "unique", 5,
    "Terreurs nocturnes de l’enfant : à quel moment de la nuit ?",
    ["Premier tiers"],
    ["Sommeil lent profond", "Aucun souvenir"],
    "Sémiologie",
    "Elles surviennent en sommeil lent profond, les cauchemars en sommeil paradoxal de fin de nuit.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+Premier tiers", "Dernier tiers", "Au réveil", "À l’endormissement")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-055-07", "055-01", "signes", "Développement", "unique", 7,
    "Nourrisson : à quel âge apparaît le sourire-réponse ?",
    ["2 mois"],
    ["Au visage humain", "Absence à 3 mois : alerte"],
    "Repère",
    "Poursuite oculaire associée.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+2 mois", "6 mois", "5 mois", "4 mois")))
C(Carte("v70-055-08", "055-01", "signes", "Développement", "unique", 7,
    "Pince pouce-index fine : à quel âge ?",
    ["9 à 10 mois"],
    ["Attrape une miette", "Après la préhension palmaire"],
    "Repère",
    "Prévention des corps étrangers.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+9 à 10 mois", "18 à 20 mois", "5 mois", "24 mois")))
C(Carte("v70-055-09", "055-03", "signes", "Développement", "unique", 7,
    "Quel âge pour sauter à pieds joints ?",
    ["2 ans et demi"],
    ["Motricité globale", "Monter les marches avant"],
    "Repère",
    "Tricycle vers 3 ans.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+2 ans et demi", "12 mois", "18 mois", "6 ans")))
C(Carte("v70-055-10", "055-03", "signes", "Développement", "unique", 7,
    "Quel âge pour un bonhomme à trois éléments au moins ?",
    ["4 ans"],
    ["Tête, tronc, membres", "Dessin spontané"],
    "Repère",
    "Bonhomme têtard : 3 ans.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+4 ans", "2 ans", "18 mois", "8 ans")))
C(Carte("v70-055-11", "055-04", "signes", "Développement", "unique", 7,
    "Enfant de 5 ans : quel signe de motricité alerte ?",
    ["Ne tient pas à cloche-pied"],
    ["Quelques secondes d’équilibre", "Dyspraxie possible"],
    "Sémiologie",
    "Bilan psychomoteur.",
    ("HAS · Troubles du neurodéveloppement : repérage et orientation des enfants à risque (2020)", "https://www.has-sante.fr"), saisie=unique("+Ne tient pas à cloche-pied", "Ne nage pas", "Ne fait pas ses lacets seul", "Ne sait pas patiner")))
C(Carte("v70-055-12", "055-05", "sante-publique", "Développement", "unique", 7,
    "Jusqu’à quel âge le lait infantile de croissance est-il conseillé ?",
    ["3 ans"],
    ["Apport en fer", "500 mL par jour"],
    "Repère",
    "Lait entier admis en alternative.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+3 ans", "6 mois", "12 ans", "10 ans")))
C(Carte("v70-055-13", "055-05", "signes", "Développement", "unique", 7,
    "Combien d’heures dort un enfant de 1 à 2 ans par jour ?",
    ["11 à 14"],
    ["Sieste comprise", "Une sieste vers 18 mois"],
    "Nombre",
    "Nourrisson de 3 mois : 14 à 17.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+11 à 14", "6 à 7", "18 à 20", "8 à 9")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-055-14", "055-10", "signes", "Troubles du neurodéveloppement", "unique", 7,
    "Langage : quel signe d’alerte à 24 mois ?",
    ["Aucune association de deux mots"],
    ["Audition à vérifier", "Avis orthophonique"],
    "Sémiologie",
    "Aucun mot à 18 mois.",
    ("HAS · Troubles du neurodéveloppement : repérage et orientation des enfants à risque (2020)", "https://www.has-sante.fr"), saisie=unique("+Aucune association de deux mots", "Zézaiement", "Vocabulaire de 100 mots", "Bégaiement passager")))
C(Carte("v70-055-15", "055-11", "sante-publique", "Troubles du neurodéveloppement", "unique", 7,
    "Plateforme TND : pour quels enfants est-elle ouverte ?",
    ["0 à 12 ans"],
    ["Médecin de première ligne", "Bilans sans attendre"],
    "Durée",
    "D’abord 0-6 ans, puis 7-12.",
    ("HAS · Troubles du neurodéveloppement : repérage et orientation des enfants à risque (2020)", "https://www.has-sante.fr"), saisie=unique("+0 à 12 ans", "0 à 6 mois", "15 à 25 ans", "Adultes")))
C(Carte("v70-055-16", "055-12", "biologie", "Trouble du développement intellectuel", "unique", 7,
    "Garçon déficient, oreilles décollées, macroorchidie : quel gène ?",
    ["FMR1"],
    ["X fragile", "Triplets CGG"],
    "Génétique",
    "Mutation complète : > 200 triplets.",
    ("Inserm · Déficiences intellectuelles, expertise collective (2016)", "https://www.inserm.fr"), saisie=unique("+FMR1", "CFTR", "MECP2", "SMN1")))
C(Carte("v70-055-17", "055-13", "signes", "Troubles des apprentissages", "unique", 7,
    "Trouble isolé de l’acquisition du calcul : quel nom ?",
    ["Dyscalculie"],
    ["Sens du nombre", "Bilan orthophonique"],
    "Sémiologie",
    "Dysphasie : langage oral.",
    ("HAS · Troubles du neurodéveloppement : repérage et orientation des enfants à risque (2020)", "https://www.has-sante.fr"), saisie=unique("+Dyscalculie", "Dysorthographie", "Dyspraxie", "Dysphasie")))
C(Carte("v71-055-01", "055-05", "seuils", "Sommeil du bébé", "unique", 4,
    "Rythme jour-nuit du bébé : vers quel âge s’installe-t-il ?",
    ["3 à 4 mois"],
    ["Mélatonine", "Nuits plus longues"],
    "Âge",
    "La sécrétion de mélatonine se met en place et les réveils nocturnes s’espacent.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+3 à 4 mois", "1 à 2 semaines", "10 à 12 mois", "2 à 3 ans")))
C(Carte("v71-055-02", "055-05", "signes", "Heure des terreurs", "unique", 5,
    "Enfant qui hurle deux heures après le coucher, sans souvenir : quelle partie de nuit ?",
    ["Premier tiers"],
    ["Sommeil lent profond", "Cauchemars en fin de nuit"],
    "Moment",
    "Le sommeil lent profond domine en début de nuit. On ne réveille pas l’enfant.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+Premier tiers", "Milieu de nuit", "Dernier tiers", "Au réveil")))
C(Carte("v71-055-03", "055-05", "seuils", "Besoin de sommeil", "unique", 5,
    "Enfant de 18 mois : combien d’heures de sommeil, sieste comprise ?",
    ["11 à 14"],
    ["Sieste l’après-midi", "Un à deux ans"],
    "Durée",
    "De 3 à 5 ans, il faut 10 à 13 heures ; à l’adolescence, 8 à 10.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+11 à 14", "5 à 7", "8 à 9", "17 à 20")))
C(Carte("v71-055-04", "055-12", "biologie", "Toute la génétique d’un coup", "unique", 3,
    "Retard global et dysmorphie sans étiologie : quelles analyses génétiques ?",
    ["ACPA ou exome"],
    ["Rendement plus élevé", "Consentement écrit"],
    "Analyses",
    "Le caryotype standard passe au second plan.",
    ("Inserm · Déficiences intellectuelles, expertise collective (2016)", "https://www.inserm.fr"), saisie=unique("+ACPA ou exome", "Caryotype du fœtus", "Électrophorèse des protéines", "Test de Guthrie")))
C(Carte("v71-055-05", "055-12", "mecanismes", "Le grand-père tremble", "unique", 3,
    "Insuffisance ovarienne précoce et grand-père ataxique : quel gène ?",
    ["FMR1"],
    ["Répétitions de triplets", "Lié au chromosome sexuel"],
    "Gène",
    "La prémutation donne ces deux tableaux.",
    ("Inserm · Déficiences intellectuelles, expertise collective (2016)", "https://www.inserm.fr"), saisie=unique("+FMR1", "MECP2", "HTT", "SMN1")))
C(Carte("v71-055-06", "055-03", "seuils", "Deux mots mis bout à bout", "unique", 1,
    "« Encore lait », « maman partie » : à quel âge ces phrases sont-elles attendues ?",
    ["2 ans"],
    ["Cinquante mots environ", "Alerte si absent à 30 mois"],
    "Âge",
    "Le vocabulaire compte environ cinquante mots.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+2 ans", "9 mois", "12 mois", "4 ans")))
C(Carte("v71-055-07", "055-03", "seuils", "Une tête, des jambes, des yeux", "unique", 2,
    "Dessin d’un bonhomme avec tête, corps et jambes : quel âge pour ce résultat ?",
    ["4 ans"],
    ["Rond déjà acquis", "Dessine un carré ensuite"],
    "Âge",
    "Il dessine le carré un peu plus tard.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+4 ans", "18 mois", "2 ans", "8 ans")))
C(Carte("v71-055-08", "055-03", "seuils", "Les deux pieds quittent le sol", "unique", 2,
    "Il saute sur place des deux pieds, sans appui : à quel âge attend-on cela ?",
    ["2 ans et demi"],
    ["Avant le tricycle", "Après l’escalier"],
    "Âge",
    "Il pédale sur un tricycle un peu plus tard.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+2 ans et demi", "12 mois", "18 mois", "5 ans")))
C(Carte("v71-055-09", "055-04", "signes", "L’équilibre de grande section", "unique", 1,
    "Équilibre à 5 ans : quelle incapacité est anormale ?",
    ["Ne tient pas à cloche-pied"],
    ["Test au cabinet", "Bilan psychomoteur"],
    "Incapacité",
    "Un trouble du développement de la coordination peut s’annoncer ainsi.",
    ("HAS · Troubles du neurodéveloppement : repérage et orientation des enfants à risque (2020)", "https://www.has-sante.fr"), saisie=unique("+Ne tient pas à cloche-pied", "Ne saute pas à la corde", "Ne roule pas sans petites roues", "Ne jongle pas à trois balles")))
C(Carte("v71-055-10", "055-05", "mecanismes", "Encore des couches la nuit", "unique", 1,
    "Sommeil et propreté de l’enfant : à quel âge les nuits sèches ?",
    ["Vers 3 à 4 ans"],
    ["Après la propreté diurne", "Variabilité"],
    "Âge",
    "On ne parle d’énurésie qu’après 5 ans.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+Vers 3 à 4 ans", "Vers 12 à 15 mois", "Vers 7 à 8 ans", "Vers 9 à 10 mois")))
C(Carte("v71-055-11", "055-05", "prises-en-charge", "Pas avant deux ans, vraiment ?", "unique", 2,
    "Alimentation de l’enfant, œuf et arachide : quand débuter ?",
    ["Dès la diversification"],
    ["4 à 6 mois", "Même en cas d’atopie familiale"],
    "Moment",
    "Les retarder augmente le risque d’allergie.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+Dès la diversification", "Après 1 an", "Après 3 ans", "À la naissance")))
C(Carte("v71-055-12", "055-05", "signes", "Encore mouillé à quatre ans", "unique", 1,
    "Lit mouillé la nuit : à partir de quel âge parle-t-on d’énurésie ?",
    ["5 ans"],
    ["Propreté diurne acquise", "Avis médical"],
    "Âge",
    "Avant, l’acquisition nocturne est encore en cours.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+5 ans", "18 mois", "2 ans", "9 ans")))
C(Carte("v71-055-13", "055-05", "signes", "Une culotte pour dormir", "unique", 2,
    "Sommeil et alimentation de l’enfant : quelle acquisition attend-on vers 3 à 4 ans ?",
    ["La propreté nocturne"],
    ["Contrôle sphinctérien", "Après celle du jour"],
    "Acquisition",
    "On ne parle d’énurésie qu’après 5 ans.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+La propreté nocturne", "La marche autonome", "La pince fine", "La lecture")))
C(Carte("v71-055-14", "055-05", "seuils", "Sans couche au lit", "unique", 1,
    "Sommeil et propreté nocturne de l’enfant : à quel âge s’acquiert-elle ?",
    ["Vers 3 à 4 ans"],
    ["Après la propreté diurne", "Avant l’énurésie"],
    "Âge",
    "On ne parle d’énurésie qu’après 5 ans.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+Vers 3 à 4 ans", "Vers 12 mois", "Vers 7 à 8 ans", "Vers 18 mois")))
C(Carte("v71-055-15", "055-01", "seuils", "Il répond à la voix", "unique", 7,
    "Vers quel âge le bébé vocalise-t-il quand on lui parle ?",
    ["2 mois"],
    ["Voyelles", "Échange de regards"],
    "Âge",
    "Le babillage de syllabes vient plus tard, vers 7 mois.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+2 mois", "2 semaines", "5 mois", "9 mois")))
C(Carte("v71-055-16", "055-11", "seuils", "Une limite d’âge repoussée", "unique", 7,
    "Plateformes de coordination des TND : jusqu’à quel âge orientent-elles désormais ?",
    ["12 ans"],
    ["Forfait précoce", "Deux paliers"],
    "Âge",
    "Le palier des plus de 6 ans a été ajouté en 2021.",
    ("HAS · Troubles du neurodéveloppement : repérage et orientation des enfants à risque (2020)", "https://www.has-sante.fr"), saisie=unique("+12 ans", "3 ans", "16 ans", "21 ans")))
C(Carte("v71-055-17", "055-04", "signes", "Avant l’entrée en maternelle", "unique", 6,
    "Langage à 3 ans : quelle absence doit inquiéter ?",
    ["L’absence de phrase"],
    ["Audition à tester", "Orthophonie"],
    "Absence",
    "On vérifie d’abord l’audition.",
    ("HAS · Troubles du neurodéveloppement : repérage et orientation des enfants à risque (2020)", "https://www.has-sante.fr"), saisie=unique("+L’absence de phrase", "L’absence de lecture", "L’absence de passé composé", "L’absence de calcul")))
C(Carte("v71-055-18", "055-02", "signes", "Un sourire attendu", "unique", 6,
    "Pas de sourire-réponse à 3 mois : que faut-il y voir ?",
    ["Signe d’alerte"],
    ["Interaction pauvre", "Regard à étudier"],
    "Sens",
    "On vérifie la vue, l’audition et l’éveil.",
    ("HAS · Troubles du neurodéveloppement : repérage et orientation des enfants à risque (2020)", "https://www.has-sante.fr"), saisie=unique("+Signe d’alerte", "Variante normale", "Simple timidité", "Effet du sevrage")))
C(Carte("v71-055-19", "055-02", "seuils", "La tête qui tombe", "unique", 6,
    "Tête qui bascule en arrière au tiré-assis : jusqu’à quel âge l’admet-on ?",
    ["4 mois"],
    ["Tonus axial", "Terme corrigé"],
    "Âge",
    "Au-delà, on cherche une hypotonie.",
    ("HAS · Troubles du neurodéveloppement : repérage et orientation des enfants à risque (2020)", "https://www.has-sante.fr"), saisie=unique("+4 mois", "1 mois", "9 mois", "12 mois")))
C(Carte("v71-055-20", "055-04", "signes", "À l’entrée en maternelle", "unique", 6,
    "Quel constat de langage doit alerter chez un enfant de 3 ans ?",
    ["L’absence de phrase"],
    ["Audition à vérifier", "Bilan orthophonique"],
    "Constat",
    "Une régression des acquis alerte à tout âge.",
    ("HAS · Troubles du neurodéveloppement : repérage et orientation des enfants à risque (2020)", "https://www.has-sante.fr"), saisie=unique("+L’absence de phrase", "L’absence de pluriel", "Le défaut du son « r »", "L’oubli des articles")))
C(Carte("v71-055-21", "055-06", "seuils", "Avant, c’est normal", "unique", 6,
    "Draps mouillés la nuit : avant quel âge ne parle-t-on pas de trouble ?",
    ["5 ans"],
    ["Maturation vésicale", "Fréquent chez le garçon"],
    "Âge",
    "La propreté de nuit s’acquiert plus tard que celle de jour.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 55 Développement psychomoteur", "https://www.cnpu.fr"), saisie=unique("+5 ans", "2 ans", "8 ans", "10 ans")))
C(Carte("v71-055-22", "055-13", "maladies", "Un trouble des apprentissages", "unique", 7,
    "Dys des chiffres et des opérations : quel mot ?",
    ["Dyscalculie"],
    ["Intelligence normale", "Tables jamais acquises"],
    "Mot",
    "Le bilan se fait chez l’orthophoniste.",
    ("HAS · Troubles du neurodéveloppement : repérage et orientation des enfants à risque (2020)", "https://www.has-sante.fr"), saisie=unique("+Dyscalculie", "Dysphasie", "Dyspraxie", "Dysgraphie")))
C(Carte("v71-055-23", "055-10", "signes", "Rien ne s’enchaîne", "unique", 7,
    "Visite des deux ans : quel constat de langage doit faire agir ?",
    ["Aucune association de deux mots"],
    ["Vocabulaire pauvre", "Audiogramme"],
    "Constat",
    "L’enfant doit aussi comprendre une consigne simple.",
    ("HAS · Troubles du neurodéveloppement : repérage et orientation des enfants à risque (2020)", "https://www.has-sante.fr"), saisie=unique("+Aucune association de deux mots", "Aucun usage du pluriel", "Aucune phrase au passé", "Aucun emploi du « je »")))
