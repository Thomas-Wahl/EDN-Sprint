"""Item 352 · Crise d’angoisse aiguë et attaque de panique."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNUP = ("CNUP · Référentiel de psychiatrie et addictologie, item 352 Crise d’angoisse aiguë et attaque de panique", "https://www.asso-aesp.fr")
DSM = ("American Psychiatric Association · DSM-5-TR (2022), attaque de panique et trouble panique", "https://www.psychiatry.org/psychiatrists/practice/dsm")
HAS = ("HAS · Affections psychiatriques de longue durée : troubles anxieux graves (2007)", "https://www.has-sante.fr")

LOT = Lot(items=[352], theme={352: "psy"}, icone={352: "mind"}, etiquette={352: "Attaque de panique"})
C = LOT.cartes.append

C(Carte("panq-definition", "352-01", "maladies", "Définition de l’attaque de panique", "truefalse", 1,
    "Attaque de panique : vrai ou faux ?",
    ["Peur intense, pic en quelques minutes"],
    ["Symptômes", "Durée"],
    "Définition",
    "Attaque de panique (crise d’angoisse aiguë) : montée brutale d’une peur ou d’un malaise intense, atteignant son acmé en quelques minutes, avec au moins 4 symptômes parmi 13 : palpitations, transpiration, tremblements, sensation d’essoufflement, d’étouffement, douleur thoracique, nausées, vertiges, frissons ou bouffées de chaleur, paresthésies, déréalisation ou dépersonnalisation, peur de perdre le contrôle ou de devenir fou, peur de mourir. Durée habituelle 20 à 30 min, rarement plus d’une heure. Elle peut être inattendue ou liée à une situation. Le trouble panique associe des attaques récurrentes inattendues et au moins un mois d’anxiété anticipatoire ou de changement de comportement.",
    DSM, saisie=vrai_faux("V L’acmé est atteinte en quelques minutes | L’acmé est atteinte en plusieurs heures", "V Il faut au moins 4 symptômes | Deux symptômes suffisent", "V La peur de mourir en fait partie | La peur de mourir n’en fait pas partie", "F Une crise dure habituellement plusieurs jours | Une crise dure habituellement moins d’une heure", "F Une attaque unique définit le trouble panique | Le trouble panique exige des attaques récurrentes")))
C(Carte("panq-epidemio", "352-02", "sante-publique", "Prévalence de l’attaque de panique", "multi", 3,
    "Épidémiologie des attaques de panique : vrais énoncés ?",
    ["Fréquentes, début chez l’adulte jeune"],
    ["Femmes", "Vie entière"],
    "Épidémiologie",
    "Environ 10 à 15 % des personnes présentent au moins une attaque de panique au cours de la vie ; le trouble panique touche 2 à 4 % de la population (vie entière). Début le plus souvent à la fin de l’adolescence ou chez l’adulte jeune (20-30 ans), rare après 45 ans ; prédominance féminine (sex-ratio ≈ 2). Fréquente comorbidité avec l’agoraphobie, la dépression et les addictions.",
    CNUP, saisie=multiple("+Plus de 10 % de la population sur la vie", "+Début chez l’adulte jeune", "+Prédominance féminine", "+Agoraphobie souvent associée", "Début habituel après 60 ans", "Prédominance masculine nette")))
C(Carte("panq-mecanismes", "352-03", "mecanismes", "Facteurs de risque et mécanismes", "multi", 3,
    "Mécanismes et facteurs de risque de l’attaque de panique ?",
    ["Hyperventilation, interprétation catastrophiste, vulnérabilité"],
    ["Gaz du sang", "Cognitif"],
    "Mécanismes",
    "Facteurs de risque : sexe féminin, antécédents familiaux de troubles anxieux, tempérament anxieux (affectivité négative), événements de vie stressants, maltraitance dans l’enfance, substances (caféine, cannabis, cocaïne, amphétamines, sevrage en alcool ou benzodiazépines). Mécanismes : hyperactivité noradrénergique (locus coeruleus), hyperventilation avec hypocapnie et alcalose respiratoire (paresthésies, vertiges, spasmes), interprétation catastrophiste des sensations corporelles qui entretient le cercle vicieux de l’angoisse (modèle cognitif), conditionnement.",
    CNUP, saisie=multiple("+Hyperventilation avec hypocapnie", "+Interprétation catastrophiste des sensations", "+Consommation de cannabis", "+Antécédents familiaux de troubles anxieux", "Hypoventilation alvéolaire", "Hypercapnie aiguë")))
C(Carte("panq-diagnostic", "352-04", "prises-en-charge", "Diagnostic d’une attaque de panique", "multi", 1,
    "Démarche diagnostique devant une première attaque de panique ?",
    ["Diagnostic clinique, éliminer une cause organique"],
    ["Cause cardiaque", "Cause métabolique"],
    "Diagnostic",
    "Le diagnostic est clinique mais n’est posé qu’après avoir éliminé une cause organique, surtout lors d’un premier épisode ou chez un patient avec facteurs de risque : examen clinique complet, constantes, ECG, glycémie capillaire ; autres examens orientés (troponine, D-dimères, TSH, calcémie, toxiques). Rechercher les prises de toxiques, un trouble psychiatrique associé et le risque suicidaire.",
    CNUP, saisie=multiple("+ECG", "+Glycémie capillaire", "+Examen clinique complet", "+Recherche de consommation de toxiques", "Scanner cérébral", "Coronarographie")))
C(Carte("panq-differentiels", "352-05", "etiologies", "Diagnostics différentiels", "sort", 2,
    "Diagnostic différentiel psychiatrique ou non psychiatrique ?",
    ["Hypoglycémie : non psychiatrique"],
    ["Organique", "Psychiatrique"],
    "Différentiels",
    "Non psychiatriques : syndrome coronarien aigu, trouble du rythme, embolie pulmonaire, crise d’asthme, hypoglycémie, hyperthyroïdie, phéochromocytome, hypocalcémie, épilepsie (crise focale), intoxication (cocaïne, amphétamines, caféine) ou sevrage (alcool, benzodiazépines). Psychiatriques : trouble anxieux généralisé, phobies, trouble stress post-traumatique, trouble obsessionnel compulsif, épisode dépressif, trouble psychotique, symptômes somatiques.",
    CNUP, saisie=tri("Non psychiatrique", "Psychiatrique", a=["Hypoglycémie", "Embolie pulmonaire", "Phéochromocytome", "Sevrage en alcool"], b=["Trouble anxieux généralisé", "Phobie spécifique", "Trouble stress post-traumatique", "Épisode dépressif caractérisé"])))
C(Carte("panq-aigu", "352-06", "prises-en-charge", "Prise en charge aiguë", "multi", 1,
    "Prise en charge aiguë d’une attaque de panique ?",
    ["Calme, réassurance, contrôle respiratoire"],
    ["Isolement", "Per os"],
    "Aigu",
    "Isoler le patient dans un endroit calme, adopter une attitude rassurante, expliquer le caractère bénin et transitoire de la crise, aider au contrôle de la respiration (respiration lente et abdominale). Éliminer une cause organique. Pas de traitement médicamenteux systématique ; si besoin, anxiolytique par voie orale en prise unique (hydroxyzine ou benzodiazépine), en évitant la voie injectable. La respiration dans un sac n’est pas recommandée.",
    CNUP, saisie=multiple("+Isoler dans un endroit calme", "+Rassurer et expliquer", "+Contrôle de la respiration", "+Anxiolytique oral si besoin", "Benzodiazépine injectable", "Respiration dans un sac en papier")))
C(Carte("panq-distance", "352-07", "medicaments", "Prise en charge à distance", "multi", 2,
    "Traitement de fond d’un trouble panique ?",
    ["TCC et antidépresseur ISRS"],
    ["Psychothérapie", "Durée"],
    "Fond",
    "Trouble panique : psychoéducation, thérapie cognitivo-comportementale (première intention : exposition intéroceptive, restructuration cognitive), antidépresseur ISRS (paroxétine, escitalopram, sertraline) ou IRSNa (venlafaxine), débuté à faible dose (risque d’aggravation anxieuse initiale), poursuivi 6 à 12 mois après la rémission. Les benzodiazépines ne sont utilisées que brièvement en début de traitement (risque de dépendance). Traiter les comorbidités (dépression, addictions, agoraphobie) et limiter les excitants.",
    HAS, saisie=multiple("+Thérapie cognitivo-comportementale", "+Inhibiteur sélectif de la recapture de la sérotonine", "+Poursuite 6 à 12 mois après rémission", "+Arrêt des excitants", "Benzodiazépine au long cours", "Antipsychotique de première intention")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "panq-definition": "edn-352-01-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("panq-v-aigu", "352-06", "prises-en-charge", "Attaque de panique en aigu", "single", 6,
    "Attaque de panique, bilan somatique rassurant. Première mesure ?",
    ["Réassurance et respiration lente"],
    ["Calme", "Expliquer", "Ventilation"],
    "Sans médicament d’abord",
    "Prise en charge aiguë : environnement calme, réassurance, explications sur la nature bénigne des symptômes, contrôle respiratoire (respiration lente, abdominale). Benzodiazépine d’action rapide en cure courte seulement si échec. Pas de sac en papier (risque d’hypoxie).",
    CNUP, saisie=unique("+Réassurance et respiration lente", "Benzodiazépine IV d’emblée", "Respiration dans un sac en papier", "Hospitalisation en psychiatrie")))
C(Carte("panq-v-diag", "352-04", "maladies", "Diagnostic d’une attaque de panique", "truefalse", 6,
    "Diagnostic d’une attaque de panique : vrai ou faux ?",
    ["Clinique, pic en minutes, éliminer l’organique"],
    ["Durée", "Somatique", "Peur"],
    "Diagnostic d’élimination",
    "Attaque de panique : montée brutale d’une peur intense, culminant en quelques minutes, avec au moins 4 symptômes (palpitations, sueurs, tremblements, dyspnée, douleur thoracique, nausées, vertiges, déréalisation, peur de mourir ou de devenir fou). Diagnostic clinique après élimination d’une cause organique à la première crise (ECG, glycémie).",
    DSM, saisie=vrai_faux("V Le pic d’intensité survient en quelques minutes | Le pic d’intensité survient en quelques heures",
                          "V On élimine une cause organique à la première crise | On néglige les causes organiques à la première crise",
                          "F Une douleur thoracique écarte une attaque de panique | Une douleur thoracique est fréquente dans l’attaque de panique")))
C(Carte("panq-v-ddx", "352-05", "maladies", "Diagnostics différentiels de la panique", "single", 6,
    "Crise d’angoisse avec palpitations : examen à faire pour une cause organique ?",
    ["ECG"],
    ["Rythme", "Cœur", "Tracé"],
    "Non psychiatrique",
    "Diagnostics différentiels non psychiatriques : syndrome coronarien, trouble du rythme, embolie pulmonaire, asthme, hypoglycémie, hyperthyroïdie, phéochromocytome, sevrage ou intoxication (alcool, cannabis, cocaïne, caféine). Psychiatriques : trouble anxieux généralisé, phobies, TSPT, dépression.",
    CNUP, saisie=unique("+ECG", "IRM cérébrale", "EEG", "Coloscopie")))
C(Carte("panq-w-aigu", "352-06", "prises-en-charge", "Prise en charge aiguë", "single", 6,
    "Attaque de panique, bilan somatique normal : première mesure ?",
    ["Réassurance dans un lieu calme"],
    ["Écoute", "Respiration", "Explication"],
    "Non médicamenteux",
    "Prise en charge aiguë : éliminer une urgence somatique, isoler dans un lieu calme, réassurance, explication des symptômes, contrôle respiratoire ; anxiolytique (benzodiazépine ou hydroxyzine) per os seulement si nécessaire, de courte durée.",
    CNUP, saisie=unique("+Réassurance dans un lieu calme", "Injection IM d’antipsychotique", "Hospitalisation sous contrainte", "Ventilation dans un sac en papier")))
C(Carte("panq-w-diag", "352-04", "signes", "Diagnostic", "single", 6,
    "Attaque de panique : délai d’atteinte du pic d’intensité ?",
    ["Quelques minutes"],
    ["Brutal", "Pic", "Résolution"],
    "Chronologie",
    "Attaque de panique (DSM-5) : montée brutale d’une peur ou d’un malaise intense, culminant en quelques minutes, avec ≥ 4 symptômes (palpitations, sueurs, tremblements, dyspnée, étouffement, douleur thoracique, nausées, vertiges, déréalisation, peur de mourir ou de devenir fou).",
    DSM, saisie=unique("+Quelques minutes", "Plusieurs heures", "Plusieurs jours", "Une à deux semaines")))
C(Carte("panq-w-diff", "352-05", "etiologies", "Diagnostics différentiels", "single", 6,
    "Attaque de panique après 50 ans : cause non psychiatrique à éliminer ?",
    ["Syndrome coronarien aigu"],
    ["ECG", "Douleur thoracique", "Facteurs de risque"],
    "Différentiel somatique",
    "Diagnostics différentiels non psychiatriques : SCA, troubles du rythme, embolie pulmonaire, asthme, hypoglycémie, hyperthyroïdie, phéochromocytome, sevrage ou intoxication (cannabis, cocaïne, caféine). Psychiatriques : troubles anxieux, dépression, troubles psychotiques.",
    CNUP, saisie=unique("+Syndrome coronarien aigu", "Hypothyroïdie", "Anémie ferriprive", "Migraine sans aura de la femme jeune")))
C(Carte("panq-w-def", "352-01", "maladies", "Définition", "single", 6,
    "Trouble panique : définition ?",
    ["Attaques récurrentes et anxiété anticipatoire"],
    ["Répétition", "Peur d’une nouvelle crise", "Un mois"],
    "Différence avec l’attaque isolée",
    "Attaque de panique : épisode aigu isolé possible. Trouble panique : attaques récurrentes inattendues, suivies pendant ≥ 1 mois d’une anxiété anticipatoire (peur d’une nouvelle crise) ou de changements de comportement (évitement, agoraphobie).",
    DSM, saisie=unique("+Attaques récurrentes et anxiété anticipatoire", "Une attaque unique", "Anxiété permanente", "Phobie spécifique d’un objet ou d’un animal précis")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("panq-u-ddx1", "352-05", "maladies", "Différentiels de l’attaque de panique", "multi", 5,
    "Attaque de panique : diagnostics non psychiatriques à éliminer ?",
    ["Hyperthyroïdie", "Crise d’asthme", "Crise focale", "Hypoglycémie"],
    ["Thyroïde", "Bronches", "Cerveau", "Glycémie"],
    "Causes somatiques",
    "Avant de retenir une attaque de panique : éliminer une cause somatique (SCA, embolie pulmonaire, crise d’asthme, hyperthyroïdie, hypoglycémie, crise focale, phéochromocytome, sevrage ou intoxication) ; différentiels psychiatriques : TOC, trouble de stress post-traumatique, trouble à symptomatologie somatique.",
    CNUP, saisie=multiple("+Hyperthyroïdie", "+Crise d’asthme", "+Crise focale", "+Hypoglycémie", "Psoriasis", "Gonarthrose")))
C(Carte("panq-u-ddx2", "352-05", "maladies", "Différentiels psychiatriques", "single", 5,
    "Anxiété intense déclenchée par la crainte de contamination, lavages répétés : diagnostic ?",
    ["Trouble obsessionnel compulsif"],
    ["Rituels", "Pensées", "Neutralisation"],
    "Différentiel psychiatrique",
    "L’anxiété liée à des obsessions (contamination) neutralisées par des compulsions (lavages) évoque un trouble obsessionnel compulsif, différentiel psychiatrique de l’attaque de panique.",
    DSM, saisie=unique("+Trouble obsessionnel compulsif", "Attaque de panique isolée", "Trouble anxieux généralisé chronique", "Schizophrénie paranoïde")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("panq-j-aig1", "352-06", "medicaments", "Attaque de panique : benzodiazépine", "single", 5,
    "Attaque de panique : place d’une benzodiazépine en aigu ?",
    ["Si échec de la réassurance"],
    ["Prise unique", "Voie orale"],
    "Conduite",
    "En aigu : éliminer une cause somatique, isoler dans un lieu calme, réassurer, contrôler la respiration ; benzodiazépine d’action rapide par voie orale en prise unique seulement si échec. Pas de prescription prolongée.",
    HAS, saisie=unique("+Si échec de la réassurance", "En première intention en IV", "En traitement de fond 3 mois", "Avant le bilan somatique")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("panq-f-dia1", "352-04", "methodologie", "Panique : premier épisode", "single", 6,
    "Premier épisode de panique avec douleur thoracique : premier examen ?",
    ["ECG"],
    ["Organique", "Cœur"],
    "Diagnostic différentiel",
    "Attaque de panique : montée brutale d’une peur intense avec pic en quelques minutes ; diagnostic clinique, mais éliminer une cause organique surtout lors d’un premier épisode (ECG, glycémie, selon contexte : SCA, embolie, hyperthyroïdie, sevrage) ; rechercher un trouble psychiatrique associé.",
    HAS, saisie=unique("+ECG", "EEG", "IRM cérébrale", "Scintigraphie thyroïdienne")))
C(Carte("panq-f-def1", "352-01", "seuils", "Attaque de panique : durée", "single", 5,
    "Attaque de panique : durée habituelle de l’épisode ?",
    ["20 à 30 minutes"],
    ["Pic", "Résolution"],
    "Durée",
    "Attaque de panique : peur intense, pic en quelques minutes, durée habituelle 20 à 30 min, épisode isolé possible ; trouble panique : attaques récurrentes inattendues suivies pendant ≥ 1 mois d’une anxiété anticipatoire ou de changements de comportement.",
    DSM, saisie=unique("+20 à 30 minutes", "Quelques secondes", "6 à 12 heures", "Plusieurs jours")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("panq-n-loin2", "352-07", "prises-en-charge", "TCC du trouble panique", "single", 5,
    "Trouble panique : technique de TCC spécifique ?",
    ["Exposition intéroceptive"],
    ["Sensations", "Corporel"],
    "Technique",
    "La TCC du trouble panique utilise l’exposition intéroceptive (reproduire les sensations corporelles redoutées) et la restructuration cognitive.",
    CNUP, saisie=unique("+Exposition intéroceptive", "Analyse des rêves", "Hypnose régressive", "Thérapie familiale")))
C(Carte("panq-n-loin3", "352-07", "medicaments", "Début d’ISRS", "single", 5,
    "ISRS dans le trouble panique : pourquoi débuter à faible dose ?",
    ["Aggravation anxieuse initiale"],
    ["Titration", "Début"],
    "Raison",
    "Les ISRS peuvent aggraver l’anxiété en début de traitement : débuter à faible dose puis augmenter.",
    CNUP, saisie=unique("+Aggravation anxieuse initiale", "Risque de syndrome sérotoninergique", "Hypotension orthostatique", "Prise de poids rapide")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("panq-r-fdr1", "352-03", "mecanismes", "Trouble panique : mécanismes", "multiple", 5,
    "Trouble panique : facteurs de risque ?",
    ["Sexe féminin", "Affectivité négative", "Événements de vie stressants", "Maltraitance dans l’enfance"],
    ["Catastrophiste", "Cercle vicieux"],
    "Facteurs",
    "Facteurs de risque : sexe féminin, affectivité négative (névrosisme), sensibilité à l’anxiété, événements de vie stressants, maltraitance dans l’enfance, tabac, antécédents familiaux. Mécanisme : interprétation catastrophiste des sensations corporelles qui entretient le cercle vicieux de l’angoisse.",
    CNUP, saisie=multiple("+Sexe féminin", "+Affectivité négative", "+Événements de vie stressants", "+Maltraitance dans l’enfance", "Sexe masculin", "Âge supérieur à 70 ans")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("panq-l-epi1", "352-02", "seuils", "Épidémiologie du trouble panique", "truefalse", 3,
    "Trouble panique : épidémiologie, vrai ou faux ?",
    ["Évaluer"],
    ["Anxiété", "Attaque"],
    "Épidémiologie",
    "Environ 10 à 15 % des personnes présentent au moins une attaque de panique au cours de la vie ; le trouble panique touche 2 à 4 % de la population, avec un début vers 20-30 ans, rare après 45 ans, sex-ratio ≈ 2 femmes pour 1 homme. Comorbidités fréquentes : agoraphobie, dépression, addictions.",
    DSM, saisie=vrai_faux("V Début vers 20-30 ans | Début habituel après 60 ans", "V Sex-ratio ≈ 2 femmes pour 1 homme | Sex-ratio ≈ 2 hommes pour 1 femme", "V Dépression comorbide fréquente | Dépression comorbide exceptionnelle")))
C(Carte("panq-l-epi2", "352-02", "seuils", "Attaques et trouble panique", "match", 3,
    "Phénomène et prévalence vie entière : appariez.",
    ["Appariement"],
    ["Anxiété", "Population"],
    "Prévalences",
    "Au moins une attaque de panique au cours de la vie : environ 10 à 15 % des personnes. Trouble panique (attaques récurrentes avec anxiété anticipatoire) : 2 à 4 % de la population.",
    CNUP, saisie=appariement(("Attaque de panique isolée", "≈ 10 à 15 %"), ("Trouble panique", "≈ 2 à 4 %"), ("Début typique", "20-30 ans"))))

# --- couverture 2026-12 (vague 23) ---
C(Carte("panq-p-aig1", "352-06", "prises-en-charge", "Attaque de panique", "order", 3,
    "Crise de panique aux urgences : ordre des étapes ?",
    ["Éliminer une cause organique", "Attitude rassurante", "Expliquer le caractère bénin", "Benzodiazépine orale si échec"],
    ["Anxiété", "Urgence"],
    "Aigu",
    "Après élimination d’une cause organique : adopter une attitude rassurante, isoler du bruit, explications sur la nature bénigne des symptômes, contrôle respiratoire ; anxiolytique (benzodiazépine d’action rapide) par voie orale en prise unique seulement si échec.",
    CNUP, saisie=ordre("Éliminer une cause organique", "Attitude rassurante", "Expliquer le caractère bénin", "Benzodiazépine orale si échec")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("panq-r2-def1", "352-01", "signes", "Attaque de panique", "truefalse", 2,
    "Trouble panique : durée et anticipation, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Angoisse", "Crise"],
    "Définition",
    "Attaque de panique (crise d’angoisse aiguë) : montée brutale d’une peur intense, maximale en quelques minutes, avec signes physiques (palpitations, sensation d’essoufflement, douleur thoracique) et cognitifs (peur de mourir, peur de perdre le contrôle). Épisode aigu isolé possible. Trouble panique : attaques récurrentes inattendues suivies pendant ≥ 1 mois d’une anxiété anticipatoire.",
    DSM, saisie=vrai_faux("V Pic en quelques minutes | Pic après plusieurs heures", "V Trouble panique : anticipation ≥ 1 mois | Trouble panique : anticipation ≥ 1 an", "V Crise isolée possible | Crise isolée = trouble panique")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("panq-s2-ddx1", "352-05", "maladies", "Attaque de panique : différentiels", "multiple", 2,
    "Diagnostics différentiels somatiques d’une attaque de panique ?",
    ["Syndrome coronarien", "Hypoglycémie", "Hyperthyroïdie", "Embolie pulmonaire"],
    ["Angoisse", "Somatique"],
    "Différentiel",
    "Avant de retenir une attaque de panique, éliminer une cause somatique : cardiaque (SCA, trouble du rythme), embolie pulmonaire, asthme, hypoglycémie, hyperthyroïdie, hypocalcémie, phéochromocytome, épilepsie, intoxication ou sevrage. Différentiels psychiatriques : trouble à symptomatologie somatique, dépression, troubles psychotiques.",
    HAS, saisie=multiple("+Syndrome coronarien", "+Hypoglycémie", "+Hyperthyroïdie", "+Embolie pulmonaire", "Hypothyroïdie ancienne substituée", "Arthrose cervicale")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("panq-w2-trt1", "352-07", "prises-en-charge", "Traitement de fond du trouble panique", "truefalse", 2,
    "Trouble panique, traitement de fond : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Anxiété", "Crise"],
    "Fond",
    "Trouble panique : ISRS en première intention, débutés à faible dose (aggravation possible de l’anxiété au début), et TCC avec exposition intéroceptive (reproduire les sensations corporelles redoutées). Benzodiazépines brèves en début de traitement (risque de dépendance).",
    CNUP, saisie=vrai_faux("V ISRS en première intention | Benzodiazépines au long cours en première intention", "V ISRS débutés à faible dose | ISRS débutés à pleine dose", "V Exposition aux sensations redoutées | Évitement des sensations redoutées")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("panq-x2-mec1", "352-03", "mecanismes", "Mécanismes de l’attaque de panique", "multiple", 3,
    "Trouble panique : mécanismes psychophysiologiques ?",
    ["Hyperactivité noradrénergique", "Alcalose respiratoire", "Interprétation catastrophiste"],
    ["Anxiété", "Crise"],
    "Cercle vicieux",
    "Mécanismes : hyperactivité noradrénergique (locus coeruleus), hyperventilation et alcalose respiratoire, interprétation catastrophiste des sensations corporelles qui entretient le cercle vicieux de l’angoisse. Facteurs de risque : antécédents familiaux, événements de vie, sevrage en alcool ou benzodiazépines, caféine, cannabis.",
    CNUP, saisie=multiple("+Hyperactivité noradrénergique", "+Alcalose respiratoire", "+Interprétation catastrophiste", "Hypersécrétion d’insuline", "Hypercalcémie")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("panq-z2-ap1", "352-06", "medicaments", "Benzodiazépine dans l’attaque de panique", "unique", 2,
    "Attaque de panique : modalité d’une benzodiazépine si besoin ?",
    ["Voie orale, prise unique"],
    ["Panique", "Anxiété"],
    "Voie",
    "Attaque de panique : lieu calme, réassurance, explications sur la nature bénigne des symptômes, contrôle respiratoire ; pas de traitement médicamenteux systématique ; benzodiazépine d’action rapide par voie orale en prise unique seulement si échec, en évitant la voie injectable.",
    CNUP, saisie=unique("+Voie orale, prise unique", "Voie intraveineuse en bolus", "Voie intramusculaire répétée", "Perfusion continue")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("panq-b3-sig1", "352-01", "signes", "Attaque de panique : symptômes", "multiple", 2,
    "Attaque de panique : symptômes ?",
    ["Peur de perdre le contrôle", "Douleur thoracique", "Bouffées de chaleur"],
    ["Anxiété", "Crise"],
    "Symptômes",
    "Attaque de panique (crise d’angoisse aiguë) : peur intense avec pic en quelques minutes, symptômes physiques (palpitations, douleur thoracique, sensation d’essoufflement, sueurs, tremblements, bouffées de chaleur, paresthésies) et psychiques (peur de mourir, peur de perdre le contrôle, déréalisation) ; épisode aigu isolé possible ; trouble panique : attaques récurrentes avec anxiété anticipatoire ≥ 1 mois.",
    DSM, saisie=multiple("+Peur de perdre le contrôle", "+Douleur thoracique", "+Bouffées de chaleur", "Hallucinations auditives", "Fièvre")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("panq-c3-sym1", "352-04", "signes", "Attaque de panique : critères", "multiple", 2,
    "Attaque de panique : critères diagnostiques ?",
    ["Pic en quelques minutes", "Au moins 4 symptômes", "Peur de mourir"],
    ["Anxiété", "Crise"],
    "Critères",
    "Attaque de panique (DSM-5) : montée brusque de peur intense, pic en quelques minutes, avec au moins 4 symptômes (palpitations, sueurs, tremblements, dyspnée, douleur thoracique, nausées, vertiges, paresthésies, peur de mourir, de perdre le contrôle) ; diagnostic clinique ; éliminer une cause organique chez un patient avec facteurs de risque (ECG, troponine, glycémie) ; rechercher un trouble psychiatrique associé et le risque suicidaire.",
    DSM, saisie=multiple("+Pic en quelques minutes", "+Au moins 4 symptômes", "+Peur de mourir", "Durée de plusieurs jours", "Début progressif sur des semaines")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("panq-d3-mec2", "352-03", "mecanismes", "Panique : cercle vicieux", "order", 2,
    "Attaque de panique : enchaînement cognitif dans l’ordre ?",
    ["Ordre"],
    ["Anxiété", "Panique"],
    "Ordre",
    "Modèle cognitif de l’attaque de panique (Clark) : sensation corporelle (palpitations), interprétation catastrophiste (« je vais mourir »), montée de l’anxiété, majoration des symptômes physiques (hyperventilation), puis évitement et anxiété anticipatoire entretenant le trouble.",
    DSM, saisie=ordre("Sensation corporelle", "Interprétation catastrophiste", "Montée de l’anxiété", "Majoration des symptômes")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("panq-g3-dd1", "352-04", "biologie", "Attaque de panique : diagnostics différentiels", "multiple", 2,
    "Attaque de panique inaugurale : quels examens avant de conclure ?",
    ["ECG", "Glycémie capillaire", "TSH"],
    ["Anxiété", "Bilan"],
    "Bilan",
    "Attaque de panique : diagnostic clinique (pic en quelques minutes, symptômes somatiques et cognitifs) après élimination d’une cause organique selon le contexte : ECG (SCA, trouble du rythme), glycémie capillaire, SpO2, TSH (hyperthyroïdie), recherche de toxiques (cocaïne, cannabis, caféine), sevrage.",
    HAS, saisie=multiple("+ECG", "+Glycémie capillaire", "+TSH", "IRM cérébrale", "Ponction lombaire")))
C(Carte("panq-g3-fond1", "352-06", "medicaments", "Trouble panique : traitement de fond", "unique", 2,
    "Trouble panique : traitement médicamenteux de fond ?",
    ["ISRS"],
    ["Anxiété", "Traitement"],
    "Fond",
    "Trouble panique : attaque aiguë : réassurance, contrôle respiratoire, benzodiazépine orale ponctuelle si échec ; traitement de fond : TCC et antidépresseur ISRS (ou IRSNA) en première intention, au long cours ; benzodiazépines au long cours évitées (dépendance).",
    CNUP, saisie=unique("+ISRS", "Benzodiazépine au long cours", "Neuroleptique", "Bêtabloquant")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("panq-h3-def1", "352-01", "maladies", "Attaque de panique et trouble panique", "truefalse", 2,
    "Attaque de panique et trouble panique, durées : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Anxiété", "Crise"],
    "Panique",
    "Attaque de panique (crise d’angoisse aiguë) : symptômes physiques (palpitations, sensation d’essoufflement) et psychiques, durée habituelle 20 à 30 min ; elle peut être inattendue ou liée à une situation ; épisode aigu isolé possible ; trouble panique : attaques récurrentes inattendues suivies pendant ≥ 1 mois d’une anxiété anticipatoire ou de changement de comportement.",
    DSM, saisie=vrai_faux("V Durée habituelle 20 à 30 min | Durée habituelle 6 à 8 heures", "V Trouble panique : anxiété anticipatoire ≥ 1 mois | Trouble panique : anxiété anticipatoire ≥ 1 an", "F Une attaque isolée définit le trouble panique | Épisode isolé possible sans trouble panique")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("panq-j3-mod1", "352-03", "mecanismes", "Trouble panique : mécanismes", "truefalse", 2,
    "Trouble panique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Angoisse", "Cœur"],
    "Panique",
    "Modèle cognitif de l’attaque de panique : interprétation catastrophiste des sensations corporelles (« je vais mourir ») qui entretient le cercle vicieux de l’angoisse, anxiété anticipatoire entretenant le trouble, évitement ; facteurs de risque : antécédents familiaux de troubles anxieux, événements de vie, caféine, cannabis, sevrage en alcool ; rôle du locus coeruleus (noradrénaline).",
    CNUP, saisie=vrai_faux("V Interprétation catastrophiste des sensations | Interprétation rassurante des sensations", "V Anxiété anticipatoire entretenant le trouble | Anxiété anticipatoire protectrice", "F Sevrage en alcool sans lien avec la panique | Sevrage en alcool : facteur déclenchant")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("panq-l3-aig1", "352-06", "prises-en-charge", "Attaque de panique : aigu", "truefalse", 2,
    "Attaque de panique en aigu : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Angoisse", "Crise"],
    "Aigu",
    "Prise en charge aiguë : éliminer une cause organique, isolement au calme, réassurance, explications sur la nature bénigne des symptômes, contrôle respiratoire ; pas de traitement médicamenteux systématique ; benzodiazépine d’action rapide par voie orale en prise unique seulement si échec, en évitant la voie injectable ; benzodiazépines au long cours évitées ; traitement de fond du trouble panique : ISRS et TCC.",
    HAS, saisie=vrai_faux("V Explications sur la nature bénigne | Explications évitées pour ne pas inquiéter", "V Benzodiazépine orale si échec | Benzodiazépine injectable d’emblée", "F Benzodiazépines au long cours | Benzodiazépines au long cours évitées")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("panq-m3-dg1", "352-04", "signes", "Attaque de panique : diagnostic", "truefalse", 2,
    "Crise d’angoisse aiguë, critères et diagnostic différentiel : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Angoisse", "Crise"],
    "Diagnostic",
    "Attaque de panique : montée brusque de peur intense atteignant son acmé en quelques minutes, avec symptômes somatiques (palpitations, dyspnée, douleur thoracique, sueurs) et cognitifs (peur de mourir, de perdre le contrôle) ; éliminer une cause organique : constantes, examen clinique complet, ECG (trouble du rythme, SCA), glycémie ; rechercher les prises de toxiques et un trouble psychiatrique associé ; évaluer le risque suicidaire.",
    CNUP, saisie=vrai_faux("V Acmé en quelques minutes | Acmé après plusieurs heures", "V ECG pour un trouble du rythme | ECG inutile chez le jeune", "F Risque suicidaire sans objet | Risque suicidaire à évaluer")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("panq-n3-def1", "352-01", "signes", "Attaque de panique : définition", "truefalse", 2,
    "Attaque de panique : définition, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Angoisse", "Crise"],
    "Définition",
    "L’attaque de panique est une crise d’angoisse aiguë : montée brutale d’une peur intense culminant en quelques minutes, avec au moins 4 symptômes (palpitations, douleur thoracique, sensation d’essoufflement, tremblements, sueurs, vertiges, paresthésies, déréalisation, peur de perdre le contrôle ou de mourir) ; elle peut être inattendue ou liée à une situation ; le trouble panique associe des attaques récurrentes et une inquiétude persistante ou un changement de comportement.",
    DSM, saisie=vrai_faux("V Pic en quelques minutes | Pic en quelques heures", "V Peut être inattendue | Nécessite un facteur déclenchant", "F Un symptôme isolé suffit | Au moins 4 symptômes")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("panq-o3-dia1", "352-04", "prises-en-charge", "Attaque de panique : démarche", "multiple", 2,
    "Première attaque de panique aux urgences : démarche diagnostique ?",
    ["Examen clinique complet", "ECG", "Glycémie capillaire", "Recherche d’intoxication ou de sevrage"],
    ["Anxiété", "Urgence"],
    "Diagnostic",
    "Diagnostic d’une attaque de panique : montée brusque de peur intense atteignant son acmé en quelques minutes avec symptômes physiques et cognitifs (peur de mourir, de perdre le contrôle) ; c’est un diagnostic d’élimination : examen clinique complet, ECG, glycémie, selon le contexte SpO2, TSH (éliminer SCA, embolie pulmonaire, trouble du rythme, hypoglycémie, hyperthyroïdie, sevrage ou intoxication) ; rechercher un trouble psychiatrique associé (trouble panique, dépression, addiction).",
    CNUP, saisie=multiple("+Examen clinique complet", "+ECG", "+Glycémie capillaire", "+Recherche d’intoxication ou de sevrage", "IRM cérébrale en urgence", "Ponction lombaire systématique")))
C(Carte("panq-o3-tp1", "352-01", "maladies", "Trouble panique", "truefalse", 2,
    "Trouble panique : définition, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Panique", "Angoisse"],
    "Trouble panique",
    "Le trouble panique associe des attaques de panique récurrentes et inattendues et, pendant au moins 1 mois, une inquiétude persistante d’avoir d’autres attaques (anxiété anticipatoire) ou un changement de comportement inadapté (évitement, agoraphobie) ; une attaque de panique isolée, liée à une situation, ne suffit pas au diagnostic ; complications : agoraphobie, dépression, addictions.",
    DSM, saisie=vrai_faux("V Attaques récurrentes inattendues | Attaque unique", "V Inquiétude persistante ≥ 1 mois | Inquiétude ≥ 1 an", "F Agoraphobie obligatoire | Agoraphobie possible")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("panq-q3-peur1", "352-04", "signes", "Attaque de panique : peurs", "unique", 2,
    "Attaque de panique : crainte typique exprimée pendant la crise ?",
    ["Perdre le contrôle"],
    ["Anxiété", "Crise"],
    "Symptômes",
    "Attaque de panique : montée brusque de peur intense atteignant son acmé en quelques minutes, avec au moins 4 symptômes (palpitations, sueurs, tremblements, dyspnée, douleur thoracique, nausées, vertige, déréalisation, peur de perdre le contrôle ou de devenir fou, peur de mourir) ; éliminer une cause organique selon le contexte (ECG, glycémie, SpO2) et rechercher un trouble psychiatrique associé.",
    DSM, saisie=unique("+Perdre le contrôle", "Être empoisonné par l’entourage", "Être suivi dans la rue", "Avoir commis une faute grave")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("panq-t3-med1", "352-06", "medicaments", "Attaque de panique : médicament", "unique", 2,
    "Attaque de panique aux urgences : place du traitement médicamenteux ?",
    ["Non systématique"],
    ["Anxiété", "Urgences"],
    "Place",
    "Prise en charge aiguë de l’attaque de panique : éliminer une cause organique, réassurance, environnement calme, contrôle respiratoire ; pas de traitement médicamenteux systématique ; benzodiazépine d’action rapide en cure courte seulement si échec ; traitement de fond du trouble panique : ISRS et TCC.",
    HAS, saisie=unique("+Non systématique", "Neuroleptique intramusculaire d’emblée", "Benzodiazépine au long cours systématique", "Antidépresseur intraveineux")))
C(Carte("panq-t3-dd1", "352-04", "etiologies", "Panique : diagnostics somatiques", "multiple", 2,
    "Attaque de panique : diagnostics somatiques à éliminer selon le contexte ?",
    ["Embolie pulmonaire", "Syndrome coronarien aigu", "Hypoglycémie"],
    ["Anxiété", "Somatique"],
    "Différentiels",
    "Attaque de panique : montée brusque de peur intense avec symptômes physiques (palpitations, dyspnée, douleur thoracique, paresthésies) et peur de mourir ; selon le contexte ECG, glycémie, SpO2 pour éliminer un syndrome coronarien, une embolie pulmonaire, une hypoglycémie, une hyperthyroïdie ; rechercher un trouble psychiatrique associé.",
    HAS, saisie=multiple("+Embolie pulmonaire", "+Syndrome coronarien aigu", "+Hypoglycémie", "Lombalgie commune", "Eczéma")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-352-01", "352-05", "signes", "Attaque de panique", "unique", 4,
    "Attaque de panique : quelle durée maximale habituelle ?",
    ["Moins d’une heure"],
    ["Pic en 10 minutes", "Peur de mourir"],
    "Sémiologie",
    "Pic en ≈ 10 min, résolution en 20-30 min.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 352 Crise d’angoisse aiguë et attaque de panique", "https://www.asso-aesp.fr"), saisie=unique("+Moins d’une heure", "Plus de 12 heures", "Trois jours", "Une journée entière")))
C(Carte("v70-352-02", "352-05", "etiologies", "Attaque de panique", "unique", 5,
    "Crises d’angoisse avec HTA et sueurs : quelle tumeur évoquer ?",
    ["Phéochromocytome"],
    ["Métanéphrines", "Céphalées"],
    "Étiologie",
    "Triade de Ménard : céphalées, sueurs, palpitations.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 352 Crise d’angoisse aiguë et attaque de panique", "https://www.asso-aesp.fr"), saisie=unique("+Phéochromocytome", "Prolactinome", "Lipome", "Insulinome malin")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-352-03", "352-03", "mecanismes", "Attaque de panique", "unique", 7,
    "Panique : pourquoi des fourmillements des mains ?",
    ["Hypocapnie"],
    ["Hyperventilation", "Calcium ionisé abaissé"],
    "Mécanisme",
    "Alcalose respiratoire.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 352 Crise d’angoisse aiguë et attaque de panique", "https://www.asso-aesp.fr"), saisie=unique("+Hypocapnie", "Hyperkaliémie", "Anémie", "Hypoglycémie")))
C(Carte("v70-352-04", "352-07", "sante-publique", "Trouble panique", "unique", 7,
    "Trouble panique : quelle proportion s’accompagne d’agoraphobie ?",
    ["Un tiers à la moitié"],
    ["Évitement des lieux", "Femme jeune"],
    "Fréquence",
    "TCC efficace.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 352 Crise d’angoisse aiguë et attaque de panique", "https://www.asso-aesp.fr"), saisie=unique("+Un tiers à la moitié", "Aucune", "1 pour 1 000", "La totalité")))
C(Carte("v71-352-01", "352-03", "biologie", "Hyperventilation", "unique", 6,
    "Crise d’angoisse avec hyperventilation : quel trouble acidobasique ?",
    ["Alcalose respiratoire"],
    ["Paresthésies péribuccales", "Main d’accoucheur"],
    "Trouble",
    "La baisse de la PaCO₂ élève le pH et diminue le calcium ionisé : fourmillements, spasmes, sensation vertigineuse.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 352 Crise d’angoisse aiguë et attaque de panique", "https://www.asso-aesp.fr"), saisie=unique("+Alcalose respiratoire", "Acidose métabolique", "Acidose hypercapnique", "Alcalose par vomissements")))
C(Carte("v71-352-02", "352-01", "signes", "Pic rapide", "unique", 2,
    "Combien de temps dure le plus souvent une attaque de panique ?",
    ["20 à 30 minutes"],
    ["Pic rapide", "Fin spontanée"],
    "Durée",
    "Savoir que cela passe tout seul aide déjà.",
    ("American Psychiatric Association · DSM-5-TR (2022), attaque de panique et trouble panique", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+20 à 30 minutes", "2 à 3 jours", "6 à 8 heures", "5 à 10 secondes")))
C(Carte("v71-352-03", "352-03", "mecanismes", "Trop souffler", "unique", 4,
    "Doigts qui picotent en pleine attaque de panique : quel gaz varie ?",
    ["Hypocapnie"],
    ["Hyperventilation", "Spasme des mains"],
    "Trouble",
    "Respirer lentement corrige la crise.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 352 Crise d’angoisse aiguë et attaque de panique", "https://www.asso-aesp.fr"), saisie=unique("+Hypocapnie", "Hypoxémie", "Hypercapnie", "Carboxyhémoglobine")))
C(Carte("v71-352-04", "352-03", "biologie", "Un gaz du sang inutile mais typique", "unique", 4,
    "Attaque de panique : quel résultat donneraient les gaz du sang ?",
    ["Alcalose respiratoire"],
    ["PaCO₂ basse, PaO₂ normale", "Calcium ionisé abaissé"],
    "Résultat",
    "Le gradient alvéolo-artériel est normal.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 352 Crise d’angoisse aiguë et attaque de panique", "https://www.asso-aesp.fr"), saisie=unique("+Alcalose respiratoire", "Acidose respiratoire", "Acidose métabolique", "Alcalose métabolique")))
C(Carte("v71-352-05", "352-06", "medicaments", "Un comprimé, une seule fois", "unique", 1,
    "Crise d’angoisse aiguë qui ne cède pas à la parole : comment donner l’alprazolam ?",
    ["Voie orale, prise unique"],
    ["Réassurance d’abord", "Pas d’ordonnance longue"],
    "Modalité",
    "On évite l’ordonnance de sortie prolongée.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 352 Crise d’angoisse aiguë et attaque de panique", "https://www.asso-aesp.fr"), saisie=unique("+Voie orale, prise unique", "Voie intramusculaire répétée", "Perfusion continue", "Cure de trois mois")))
C(Carte("v71-352-06", "352-06", "medicaments", "Traiter la peur d’avoir peur", "unique", 1,
    "Attaques répétées et anticipation anxieuse : quel médicament au long cours ?",
    ["ISRS"],
    ["Avec une TCC", "Effet en plusieurs semaines"],
    "Classe",
    "La TCC est aussi efficace.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 352 Crise d’angoisse aiguë et attaque de panique", "https://www.asso-aesp.fr"), saisie=unique("+ISRS", "Alprazolam", "Halopéridol", "Lithium")))
C(Carte("v71-352-07", "352-06", "medicaments", "Parler d’abord", "unique", 1,
    "Panique, hyperventilation, bilan normal : faut-il toujours un anxiolytique ?",
    ["Non systématique"],
    ["Calme, réassurance", "Guidance respiratoire"],
    "Place",
    "Le calme et la réassurance suffisent souvent.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 352 Crise d’angoisse aiguë et attaque de panique", "https://www.asso-aesp.fr"), saisie=unique("+Non systématique", "Obligatoire par voie veineuse", "Toujours en première ligne", "Imposé avant l’ECG")))
C(Carte("v71-352-08", "352-05", "etiologies", "Panique aux catécholamines", "unique", 2,
    "Crises d’angoisse avec céphalées, sueurs et tension à 22 : quelle tumeur chercher ?",
    ["Phéochromocytome"],
    ["Métanéphrines", "Surrénale"],
    "Tumeur",
    "On dose les métanéphrines.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 352 Crise d’angoisse aiguë et attaque de panique", "https://www.asso-aesp.fr"), saisie=unique("+Phéochromocytome", "Craniopharyngiome", "Lymphome de Hodgkin", "Insulinome")))
C(Carte("v71-352-09", "352-05", "maladies", "Laver, vérifier, recommencer", "unique", 1,
    "Peur d’être souillé, mains lavées cent fois par jour : quel diagnostic ?",
    ["Trouble obsessionnel compulsif"],
    ["Idées reconnues absurdes", "Plus d’une heure par jour"],
    "Diagnostic",
    "Il juge lui-même ses idées absurdes.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 352 Crise d’angoisse aiguë et attaque de panique", "https://www.asso-aesp.fr"), saisie=unique("+Trouble obsessionnel compulsif", "Phobie sociale", "Trouble délirant", "Hypocondrie")))
C(Carte("v71-352-10", "352-05", "seuils", "La vague retombe", "unique", 1,
    "Attaque de panique typique : au bout de combien de temps est-elle passée ?",
    ["Moins d’une heure"],
    ["Pic en dix minutes", "Fatigue ensuite"],
    "Durée",
    "Le pic survient en dix minutes.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 352 Crise d’angoisse aiguë et attaque de panique", "https://www.asso-aesp.fr"), saisie=unique("+Moins d’une heure", "Plus de 6 heures", "Une journée entière", "Une semaine")))
C(Carte("v71-352-11", "352-07", "prises-en-charge", "Tourner sur sa chaise, exprès", "unique", 3,
    "Provoquer volontairement vertiges et palpitations en séance : quelle technique de TCC ?",
    ["Exposition intéroceptive"],
    ["Hyperventilation ou rotation", "Sensations redoutées"],
    "Technique",
    "Le patient apprend que ces sensations sont sans danger.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 352 Crise d’angoisse aiguë et attaque de panique", "https://www.asso-aesp.fr"), saisie=unique("+Exposition intéroceptive", "Relaxation progressive", "Désensibilisation par mouvements oculaires", "Restructuration de rêve")))
C(Carte("v71-352-12", "352-07", "medicaments", "Un quart de comprimé la première semaine", "unique", 2,
    "Sertraline débutée à 25 mg chez un paniqueur : quel effet veut-on éviter ?",
    ["Aggravation anxieuse initiale"],
    ["Deux premières semaines", "Benzodiazépine brève possible"],
    "Effet évité",
    "Une benzodiazépine brève peut couvrir ce passage.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 352 Crise d’angoisse aiguë et attaque de panique", "https://www.asso-aesp.fr"), saisie=unique("+Aggravation anxieuse initiale", "Accoutumance rapide", "Sédation prolongée", "Virage maniaque tardif")))
C(Carte("v71-352-13", "352-07", "sante-publique", "Quand on n’ose plus prendre le bus", "unique", 2,
    "Attaques de panique répétées : quelle part des patients évite la foule et les transports ?",
    ["Un tiers à la moitié"],
    ["Agoraphobie associée", "Handicap social"],
    "Proportion",
    "L’évitement fait une grande partie du handicap.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 352 Crise d’angoisse aiguë et attaque de panique", "https://www.asso-aesp.fr"), saisie=unique("+Un tiers à la moitié", "Un sur cent", "Un sur vingt", "La quasi-totalité")))
C(Carte("v71-352-14", "352-01", "signes", "Une vague qui monte vite", "unique", 1,
    "Attaque de panique : quand l’acmé est-elle atteinte ?",
    ["En quelques minutes"],
    ["Début brutal", "Décroissance spontanée"],
    "Délai",
    "Elle ne dure pas plusieurs jours.",
    ("American Psychiatric Association · DSM-5-TR (2022), attaque de panique et trouble panique", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+En quelques minutes", "En quelques jours", "En une demi-journée", "En plusieurs semaines")))
C(Carte("v71-352-15", "352-01", "signes", "Devenir fou", "unique", 1,
    "Attaque de panique : quelle crainte, outre celle de mourir ?",
    ["Peur de perdre le contrôle"],
    ["Devenir fou", "Déréalisation"],
    "Symptôme",
    "Il faut au moins quatre symptômes.",
    ("American Psychiatric Association · DSM-5-TR (2022), attaque de panique et trouble panique", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Peur de perdre le contrôle", "Peur des araignées", "Peur du vide", "Peur du regard d’autrui")))
C(Carte("v71-352-16", "352-01", "signes", "Peur de la prochaine", "unique", 2,
    "Trouble panique : que faut-il entre les attaques ?",
    ["Une anticipation ≥ 1 mois"],
    ["Évitements", "Peur d’avoir peur"],
    "Critère",
    "Une crise isolée ne suffit pas.",
    ("American Psychiatric Association · DSM-5-TR (2022), attaque de panique et trouble panique", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Une anticipation ≥ 1 mois", "Une dépression ≥ 6 mois", "Une agoraphobie ≥ 2 ans", "Une insomnie ≥ 1 semaine")))
C(Carte("v71-352-17", "352-01", "signes", "Sans crier gare", "unique", 1,
    "Attaque de panique : que dire de son déclenchement ?",
    ["Elle peut être inattendue"],
    ["Repos", "Sommeil"],
    "Déclenchement",
    "Un symptôme isolé ne suffit pas à la définir.",
    ("American Psychiatric Association · DSM-5-TR (2022), attaque de panique et trouble panique", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Elle peut être inattendue", "Elle suit toujours un effort", "Elle exige un traumatisme", "Elle survient à heure fixe")))
C(Carte("v71-352-18", "352-01", "maladies", "Plusieurs fois, sans raison", "unique", 2,
    "Trouble panique, définition : quelles crises sont exigées ?",
    ["Des attaques récurrentes inattendues"],
    ["Répétition", "Hors contexte"],
    "Critère",
    "L’agoraphobie est fréquente, mais pas obligatoire.",
    ("American Psychiatric Association · DSM-5-TR (2022), attaque de panique et trouble panique", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Des attaques récurrentes inattendues", "Une crise unique et intense", "Des crises en public seulement", "Des crises après alcool")))
