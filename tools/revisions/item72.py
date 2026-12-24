"""Item 72 · Troubles à symptomatologie somatique et apparentés à tous les âges."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNUP = ("CNUP · Référentiel de psychiatrie et addictologie, item 72 Troubles à symptomatologie somatique et apparentés", "https://www.asso-aesp.fr")
DSM = ("American Psychiatric Association · DSM-5-TR (2022), troubles à symptomatologie somatique et apparentés", "https://www.psychiatry.org/psychiatrists/practice/dsm")

LOT = Lot(items=[72], theme={72: "psy"}, icone={72: "mind"}, etiquette={72: "Symptômes somatiques"})
C = LOT.cartes.append

C(Carte("tsom-definition", "72-01", "maladies", "Définition générale", "truefalse", 1,
    "Troubles à symptomatologie somatique (DSM-5) : vrai ou faux ?",
    ["Symptômes physiques avec réponse psychique excessive"],
    ["Détresse", "Explication médicale"],
    "Définition",
    "Les troubles à symptomatologie somatique et apparentés regroupent des troubles où des symptômes physiques (ou la crainte d’une maladie) s’accompagnent de pensées, émotions et comportements excessifs, d’une détresse et d’un retentissement important. Ils comprennent : trouble à symptomatologie somatique, crainte excessive d’avoir une maladie, trouble de conversion (trouble à symptomatologie neurologique fonctionnelle), facteurs psychologiques influençant une affection médicale, trouble factice. Depuis le DSM-5, l’absence d’explication médicale n’est plus requise : un patient peut avoir à la fois une maladie organique et un tel trouble.",
    DSM, saisie=vrai_faux("V Une maladie organique peut coexister | Une maladie organique associée exclut le diagnostic", "V La détresse et le retentissement sont requis | La détresse n’est pas requise", "V Le trouble de conversion en fait partie | Le trouble de conversion en est exclu", "F L’absence d’explication médicale est requise | L’absence d’explication médicale n’est pas requise", "F Les symptômes sont imaginaires | Les symptômes sont réellement ressentis")))
C(Carte("tsom-ne-sont-pas", "72-02", "maladies", "Ce que ces troubles ne sont pas", "sort", 2,
    "Simulation ou trouble factice ?",
    ["Arrêt de travail recherché : simulation"],
    ["Bénéfice", "Intention"],
    "Ce qu’ils ne sont pas",
    "Ces troubles ne sont ni une simulation, ni des symptômes « imaginaires », ni un diagnostic d’élimination. Dans le trouble à symptomatologie somatique et la conversion, les symptômes ne sont pas produits volontairement. La simulation (non un trouble mental) est la production intentionnelle de symptômes pour un bénéfice externe (argent, arrêt de travail, éviter une obligation). Le trouble factice est aussi intentionnel mais motivé par le besoin d’endosser le rôle de malade, sans bénéfice externe évident (syndrome de Münchhausen ; imposé à autrui, ex-Münchhausen par procuration).",
    CNUP, saisie=tri("Simulation", "Trouble factice", a=["Recherche d’un arrêt de travail", "Indemnisation financière visée", "Pas un trouble mental"], b=["Besoin d’être considéré comme malade", "Auto-injections d’insuline cachées", "Syndrome de Münchhausen"])))
C(Carte("tsom-ancien", "72-02", "maladies", "Ce que ces troubles ne sont pas", "sort", 3,
    "Terme du DSM-IV ou du DSM-5 ?",
    ["Hypocondrie : DSM-IV"],
    ["Somatoforme", "2013"],
    "Ancien ou actuel",
    "Le DSM-IV parlait de « troubles somatoformes » (somatisation, trouble douloureux, hypocondrie, trouble de conversion), définis par des symptômes médicalement inexpliqués. Le DSM-5 (2013) les remplace par les « troubles à symptomatologie somatique et apparentés », définis par des critères positifs (pensées, émotions et comportements excessifs) : trouble à symptomatologie somatique, crainte excessive d’avoir une maladie (ex-hypocondrie sans symptôme important), trouble à symptomatologie neurologique fonctionnelle.",
    DSM, saisie=tri("DSM-IV", "DSM-5", a=["Hypocondrie", "Trouble somatoforme", "Trouble somatisation"], b=["Crainte excessive d’avoir une maladie", "Trouble à symptomatologie somatique", "Trouble neurologique fonctionnel"])))
C(Carte("tsom-prevalence", "72-03", "sante-publique", "Prévalence générale", "single", 3,
    "Part des consultations de médecine générale pour symptômes sans explication lésionnelle ?",
    ["Environ 20 à 50 %"],
    ["Soins primaires", "Fréquence"],
    "Prévalence",
    "Les symptômes physiques sans explication lésionnelle suffisante représentent environ 20 à 50 % des motifs de consultation en soins primaires ; le trouble à symptomatologie somatique concerne environ 5 à 7 % de la population générale, davantage en soins primaires, avec une prédominance féminine.",
    CNUP, saisie=unique("+Environ 20 à 50 %", "Moins de 1 %", "Environ 5 %", "Plus de 90 %")))
C(Carte("tsom-prevalence-troubles", "72-04", "sante-publique", "Prévalence des principaux troubles", "truefalse", 3,
    "Prévalence des troubles à symptomatologie somatique : vrai ou faux ?",
    ["Troubles fonctionnels fréquents en consultation de neurologie"],
    ["Neurologie", "Factice"],
    "Épidémiologie",
    "Trouble à symptomatologie somatique : ≈ 5 à 7 % de la population. Crainte excessive d’avoir une maladie : ≈ 1 à 10 %. Troubles neurologiques fonctionnels : incidence ≈ 4 à 12 pour 100 000 par an, mais 15 à 30 % des consultations de neurologie ; crises non épileptiques psychogènes : 10 à 30 % des patients adressés pour épilepsie pharmacorésistante. Trouble factice : rare (≈ 1 % des hospitalisés), plus fréquent chez les professionnels de santé.",
    CNUP, saisie=vrai_faux("V Les troubles fonctionnels sont fréquents en neurologie | Les troubles fonctionnels sont rares en neurologie", "V Le trouble factice est plus fréquent chez les soignants | Le trouble factice est plus rare chez les soignants", "V Les crises psychogènes sont fréquentes chez les faux épileptiques résistants", "F Le trouble factice est le plus fréquent | Le trouble factice est rare", "F Ces troubles sont exceptionnels en soins primaires | Ces troubles sont fréquents en soins primaires")))
C(Carte("tsom-facteurs", "72-05", "mecanismes", "Facteurs prédisposants, précipitants et de maintien", "sort", 3,
    "Facteur prédisposant ou de maintien ?",
    ["Examens répétés : maintien"],
    ["Terrain", "Entretien"],
    "Modèle 3P",
    "Prédisposants : traumatismes et maltraitance dans l’enfance, antécédents familiaux de maladie, tempérament anxieux, alexithymie, troubles anxieux et dépressifs, sexe féminin. Précipitants : événement de vie stressant, maladie ou blessure physique, deuil, surmenage. De maintien : attention sélective aux sensations corporelles, catastrophisme, évitement et déconditionnement, réassurance médicale inefficace, examens et traitements répétés (iatrogénie), errance médicale, bénéfices secondaires.",
    CNUP, saisie=tri("Prédisposant", "De maintien", a=["Maltraitance dans l’enfance", "Alexithymie", "Tempérament anxieux"], b=["Examens répétés", "Évitement des activités", "Errance médicale"])))
C(Carte("tsom-semiologie", "72-06", "signes", "Sémiologie des principaux troubles", "match", 1,
    "Associez chaque trouble à sa présentation typique.",
    ["Conversion → déficit moteur avec signe de Hoover"],
    ["Inquiétude", "Intentionnel"],
    "Sémiologie",
    "Trouble à symptomatologie somatique : un ou plusieurs symptômes pénibles (douleurs, troubles digestifs, fatigue), avec pensées, anxiété et temps consacrés excessifs, depuis plus de 6 mois. Crainte excessive d’avoir une maladie : peur d’une maladie grave malgré des symptômes absents ou légers et des examens normaux, vérifications ou évitement. Trouble de conversion : déficit moteur ou sensitif, crises non épileptiques (yeux fermés, mouvements asynchrones, longue durée), avec signes positifs d’incohérence (signe de Hoover). Trouble factice : symptômes produits délibérément, hospitalisations multiples, histoire floue.",
    CNUP, saisie=appariement(("Trouble de conversion", "Déficit moteur avec signe de Hoover"), ("Crainte excessive d’avoir une maladie", "Peur d’un cancer malgré des examens normaux"), ("Trouble à symptomatologie somatique", "Douleurs multiples envahissant la vie depuis 6 mois"), ("Trouble factice", "Hypoglycémies par insuline cachée"))))
C(Carte("tsom-pec", "72-07", "prises-en-charge", "Principes généraux de prise en charge", "multi", 1,
    "Principes de prise en charge des troubles à symptomatologie somatique ?",
    ["Alliance, reconnaissance des symptômes, consultations programmées"],
    ["Examens", "Coordination"],
    "Prise en charge",
    "Reconnaître la réalité de la souffrance et des symptômes, construire l’alliance avec un médecin référent (souvent le généraliste), consultations régulières programmées et non déclenchées par les symptômes, examens complémentaires raisonnés (ni excès ni banalisation), explication du mécanisme selon un modèle biopsychosocial, objectifs fonctionnels (reprise d’activités), activité physique progressive, traitement des comorbidités psychiatriques, coordination des intervenants pour éviter l’errance médicale.",
    CNUP, saisie=multiple("+Reconnaître la réalité des symptômes", "+Médecin référent unique", "+Consultations programmées régulières", "+Objectifs de reprise fonctionnelle", "Multiplier les examens pour rassurer", "Dire au patient que c’est imaginaire")))
C(Carte("tsom-jeune", "72-08", "prises-en-charge", "Spécificités chez le sujet jeune", "multi", 3,
    "Spécificités chez l’enfant et l’adolescent ?",
    ["Douleurs abdominales, céphalées, approche familiale"],
    ["École", "Parents"],
    "Sujet jeune",
    "Chez l’enfant : plaintes somatiques fréquentes (douleurs abdominales récurrentes, céphalées, fatigue), souvent liées à un stress scolaire ou familial, à l’anxiété. Rechercher une maltraitance, un harcèlement, un trouble anxieux ou dépressif, et un trouble factice imposé à autrui par un parent. Prise en charge familiale, maintien ou reprise rapide de la scolarité (risque de déscolarisation), éviter l’escalade des examens, coordination avec l’école.",
    CNUP, saisie=multiple("+Douleurs abdominales récurrentes", "+Maintien de la scolarité", "+Recherche de maltraitance ou de harcèlement", "+Implication de la famille", "Déscolarisation recommandée", "Examens invasifs répétés")))
C(Carte("tsom-psychiatre", "72-09", "prises-en-charge", "Indications de l’évaluation psychiatrique", "multi", 2,
    "Quand demander une évaluation psychiatrique ?",
    ["Comorbidité, risque suicidaire, doute diagnostique, échec"],
    ["Suicide", "Délire"],
    "Psychiatrie",
    "Évaluation psychiatrique indiquée si : comorbidité psychiatrique (dépression, troubles anxieux, TSPT, addiction), risque suicidaire, doute diagnostique avec un trouble psychotique (conviction délirante hypocondriaque), suspicion de trouble factice, retentissement majeur, échec de la prise en charge de première ligne, trouble neurologique fonctionnel sévère. Elle se prépare avec le patient pour qu’il ne la vive pas comme un rejet.",
    CNUP, saisie=multiple("+Risque suicidaire", "+Conviction délirante d’être malade", "+Suspicion de trouble factice", "+Échec de la prise en charge initiale", "Symptôme isolé bien toléré depuis 1 semaine", "Avant l’examen somatique")))
C(Carte("tsom-non-medic", "72-10", "prises-en-charge", "Thérapeutiques non médicamenteuses", "multi", 2,
    "Thérapeutiques non médicamenteuses indiquées ?",
    ["TCC, psychoéducation, rééducation, activité physique"],
    ["Psychothérapie", "Rééducation"],
    "Non médicamenteux",
    "Thérapie cognitivo-comportementale (première intention, efficace sur les symptômes et le retentissement), psychoéducation, activité physique graduée, rééducation (kinésithérapie, ergothérapie) dans les troubles neurologiques fonctionnels, techniques de relaxation, hypnose, pleine conscience, thérapies psychodynamiques ou familiales selon les cas.",
    CNUP, saisie=multiple("+Thérapie cognitivo-comportementale", "+Kinésithérapie dans les troubles fonctionnels moteurs", "+Activité physique graduée", "+Psychoéducation", "Repos strict prolongé", "Chirurgie exploratrice")))
C(Carte("tsom-psychotropes", "72-11", "medicaments", "Indications des psychotropes", "sort", 2,
    "Psychotrope indiqué ou à éviter ?",
    ["Antidépresseur si dépression associée : indiqué"],
    ["Comorbidité", "Dépendance"],
    "Psychotropes",
    "Aucun médicament ne traite spécifiquement ces troubles. Antidépresseurs indiqués en cas d’épisode dépressif ou de trouble anxieux associés, ou pour des douleurs chroniques (tricycliques à faible dose, IRSNa comme la duloxétine). À éviter : benzodiazépines au long cours, opioïdes (dépendance, hyperalgésie), polymédication ; antipsychotiques seulement en cas de délire hypocondriaque.",
    CNUP, saisie=tri("Indiqué", "À éviter", a=["Antidépresseur si dépression associée", "Duloxétine pour douleurs chroniques"], b=["Benzodiazépine au long cours", "Opioïde pour douleurs diffuses", "Antipsychotique sans délire"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "tsom-ne-sont-pas": "edn-072-02-v58",
    "tsom-prevalence-troubles": "edn-072-04-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("tsom-w-pec", "72-07", "prises-en-charge", "Prise en charge des troubles somatiques", "single", 6,
    "Trouble à symptomatologie somatique : principe de suivi ?",
    ["Consultations régulières programmées"],
    ["Médecin traitant", "Alliance", "Pas à la demande"],
    "Rythme planifié",
    "Principes : reconnaître la réalité des symptômes, un médecin référent, consultations régulières programmées (pas à la demande), limiter les examens, TCC, activité physique, antidépresseur si indication.",
    CNUP, saisie=unique("+Consultations régulières programmées", "Examens répétés", "Antalgiques de palier 3", "Spécialistes multiples")))
C(Carte("tsom-w-sem", "72-06", "signes", "Sémiologie des troubles", "single", 6,
    "Crise de type épileptique, yeux fermés, mouvements asynchrones, sans morsure latérale : diagnostic ?",
    ["Crise fonctionnelle (psychogène)"],
    ["Trouble neurologique fonctionnel", "Vidéo-EEG", "Conversion"],
    "Non épileptique",
    "Crises fonctionnelles : yeux fermés, mouvements asynchrones et fluctuants, durée prolongée, pleurs ; EEG intercritique et vidéo-EEG normaux. Diagnostic positif, pas d’élimination.",
    DSM, saisie=unique("+Crise fonctionnelle (psychogène)", "Crise tonico-clonique", "Syncope convulsivante", "Absence de l’enfant")))
C(Carte("tsom-w-def", "72-01", "maladies", "Définition générale", "single", 6,
    "Trouble à symptomatologie somatique (DSM-5) : critère central ?",
    ["Pensées et comportements excessifs"],
    ["Préoccupation", "Anxiété de santé", "Retentissement"],
    "Réponse au symptôme",
    "DSM-5 : symptômes somatiques pénibles avec pensées, sentiments ou comportements excessifs (≥ 6 mois). L’absence d’explication médicale n’est plus requise : le diagnostic est positif.",
    DSM, saisie=unique("+Pensées et comportements excessifs", "Absence de lésion", "Simulation consciente", "Bénéfice financier")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("tsom-s-sem1", "072-06", "maladies", "Trouble factice", "single", 5,
    "Symptômes produits délibérément sans bénéfice matériel : trouble ?",
    ["Trouble factice"],
    ["Rôle de malade", "Intentionnel", "Münchhausen"],
    "Sémiologie",
    "Trouble factice : symptômes produits délibérément pour adopter un rôle de malade, sans bénéfice matériel (à la différence de la simulation) ; trouble à symptomatologie somatique : symptômes pénibles avec pensées et temps consacrés excessifs ; conversion : déficit neurologique fonctionnel, crises non épileptiques.",
    CNUP, saisie=unique("+Trouble factice", "Simulation", "Conversion", "Hypocondrie")))
C(Carte("tsom-s-sem2", "072-06", "maladies", "Symptomatologie somatique", "single", 5,
    "Plaintes somatiques multiples, inquiétude et temps consacrés excessifs : diagnostic ?",
    ["Trouble à symptomatologie somatique"],
    ["Préoccupation", "Six mois", "Plusieurs symptômes"],
    "Sémiologie",
    "Trouble à symptomatologie somatique (DSM-5) : un ou plusieurs symptômes somatiques pénibles, avec pensées, anxiété et temps consacrés excessifs, persistant plus de 6 mois.",
    DSM, saisie=unique("+Trouble à symptomatologie somatique", "Trouble factice", "Simulation", "Délire somatique")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("tsom-q-pec1", "072-07", "methodologie", "Modèle biopsychosocial", "single", 5,
    "Trouble à symptomatologie somatique : cadre d’explication des symptômes ?",
    ["Modèle biopsychosocial"],
    ["Explication", "Facteurs", "Reconnaissance"],
    "Principe",
    "Principes : alliance, reconnaissance de la réalité des symptômes, explication selon un modèle biopsychosocial, consultations régulières programmées, examens complémentaires raisonnés, coordination des intervenants pour éviter l’errance médicale, TCC.",
    CNUP, saisie=unique("+Modèle biopsychosocial", "Modèle lésionnel organique", "Simulation volontaire", "Origine purement imaginaire")))
C(Carte("tsom-q-pec2", "072-07", "medicaments", "TCC", "single", 5,
    "Trouble à symptomatologie somatique : psychothérapie la mieux validée ?",
    ["Thérapie cognitive et comportementale"],
    ["Psychothérapie", "Évidence", "Cognitions"],
    "Traitement",
    "La thérapie cognitive et comportementale est la psychothérapie la mieux validée dans les troubles à symptomatologie somatique.",
    CNUP, saisie=unique("+Thérapie cognitive et comportementale", "Psychanalyse", "Hypnose", "Sismothérapie")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("tsom-r-jeu1", "072-08", "prises-en-charge", "Troubles somatoformes de l’enfant", "multiple", 5,
    "Enfant, plaintes somatiques sans cause : principes de prise en charge ?",
    ["Prise en charge familiale", "Reprise rapide de la scolarité", "Éviter l’escalade des examens"],
    ["Stress scolaire", "Parent"],
    "Sujet jeune",
    "Chez l’enfant et l’adolescent : plaintes somatiques fréquentes (douleurs abdominales, céphalées), souvent liées à un stress scolaire ou familial ; éliminer une cause organique et un trouble factice imposé à autrui par un parent ; prise en charge familiale, reprise rapide de la scolarité, éviter l’escalade des examens.",
    CNUP, saisie=multiple("+Prise en charge familiale", "+Reprise rapide de la scolarité", "+Éviter l’escalade des examens", "Déscolarisation prolongée", "Examens répétés pour rassurer")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("tsom-o-psy1", "072-09", "prises-en-charge", "Symptômes somatiques : avis psychiatrique", "multiple", 4,
    "Trouble à symptomatologie somatique : quand un avis psychiatrique ?",
    ["Dépression associée", "Addiction associée", "Retentissement majeur", "Trouble neurologique fonctionnel sévère"],
    ["Rejet", "Comorbidité"],
    "Indications",
    "Évaluation psychiatrique indiquée si comorbidité (dépression, anxiété, addiction, risque suicidaire), retentissement majeur, trouble neurologique fonctionnel sévère, échec de la prise en charge initiale. Elle se prépare avec le patient pour qu’il ne la vive pas comme un rejet.",
    CNUP, saisie=multiple("+Dépression associée", "+Addiction associée", "+Retentissement majeur", "+Trouble neurologique fonctionnel sévère", "Premier symptôme bénin", "Examen clinique normal isolé")))
C(Carte("tsom-o-nm1", "072-10", "prises-en-charge", "Symptômes somatiques : non médicamenteux", "multiple", 3,
    "Trouble à symptomatologie somatique : approches non médicamenteuses ?",
    ["TCC", "Relaxation", "Pleine conscience", "Activité physique adaptée"],
    ["Première intention", "Retentissement"],
    "Thérapies",
    "Thérapies non médicamenteuses en 1re intention : TCC (efficace sur les symptômes et le retentissement), relaxation, pleine conscience, activité physique adaptée, kinésithérapie et ergothérapie pour les troubles fonctionnels moteurs.",
    CNUP, saisie=multiple("+TCC", "+Relaxation", "+Pleine conscience", "+Activité physique adaptée", "Repos strict prolongé", "Examens répétés rassurants")))
C(Carte("tsom-o-med1", "072-11", "medicaments", "Symptômes somatiques : psychotropes", "truefalse", 4,
    "Psychotropes et symptômes somatiques : vrai ou faux ?",
    ["Évaluer"],
    ["Comorbidité", "Antalgiques"],
    "Médicaments",
    "Aucun médicament ne traite spécifiquement ces troubles. Antidépresseurs si dépression ou trouble anxieux associés, tricycliques à faible dose ou IRSNa en cas de douleurs ; éviter benzodiazépines (dépendance) et opioïdes (dépendance, hyperalgésie).",
    CNUP, saisie=vrai_faux("V Antidépresseur si dépression associée | Antidépresseur sans indication possible", "V Opioïdes à éviter | Opioïdes recommandés", "V Tricycliques à faible dose si douleurs | Tricycliques à forte dose d’emblée")))
C(Carte("tsom-o-def1", "072-02", "maladies", "Symptômes somatiques et simulation", "match", 4,
    "Plaintes somatiques inexpliquées, situation et diagnostic : appariez.",
    ["Appariement"],
    ["Intention", "Bénéfice"],
    "Distinctions",
    "Trouble à symptomatologie somatique : symptômes non volontaires, critères positifs (pensées, émotions, comportements excessifs), pas un diagnostic d’élimination. Trouble factice : production intentionnelle sans bénéfice externe évident. Simulation : production intentionnelle pour un bénéfice externe.",
    DSM, saisie=appariement(("Symptômes non volontaires, inquiétude excessive", "Symptomatologie somatique"), ("Production intentionnelle sans bénéfice externe", "Trouble factice"), ("Production intentionnelle pour un bénéfice externe", "Simulation"))))

# --- couverture 2026-12 (vague 20) ---
C(Carte("tsom-l-epi1", "072-03", "seuils", "Trouble à symptomatologie somatique", "truefalse", 3,
    "Trouble à symptomatologie somatique : vrai ou faux ?",
    ["Évaluer"],
    ["Plaintes", "Somatisation"],
    "Épidémiologie",
    "Le trouble à symptomatologie somatique concerne environ 5 à 7 % de la population générale, davantage en soins primaires (≈ 15-20 %), avec une prédominance féminine.",
    DSM, saisie=vrai_faux("V Prédominance féminine | Prédominance masculine", "V Plus fréquent en soins primaires | Plus rare en soins primaires", "V ≈ 5 à 7 % en population | ≈ 0,1 % en population")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("tsom-a-fac1", "072-05", "etiologies", "Troubles à symptomatologie somatique", "match", 3,
    "Symptômes somatiques, facteur et type : appariez.",
    ["Appariement"],
    ["Somatisation", "Modèle"],
    "Facteurs",
    "Prédisposants : sexe féminin, antécédents familiaux de maladie, traumatismes précoces. Précipitants : événement de vie stressant, blessure physique, maladie. Maintien : attention sélective aux sensations corporelles, comportements d’évitement, réassurance médicale inefficace.",
    DSM, saisie=appariement(("Antécédents familiaux de maladie", "Prédisposant"), ("Événement de vie stressant", "Précipitant"), ("Réassurance médicale répétée", "Maintien"))))
C(Carte("tsom-a-fac2", "072-05", "etiologies", "Maintien des symptômes somatiques", "multiple", 3,
    "Trouble à symptomatologie somatique : facteurs de maintien ?",
    ["Attention sélective aux sensations", "Réassurance médicale inefficace", "Évitement des activités"],
    ["Cercle", "Entretien"],
    "Maintien",
    "Facteurs de maintien : attention sélective aux sensations corporelles, interprétation catastrophique, évitement, examens et réassurance médicale répétés qui soulagent peu.",
    DSM, saisie=multiple("+Attention sélective aux sensations", "+Réassurance médicale inefficace", "+Évitement des activités", "Activité physique adaptée", "Explication cohérente des symptômes")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("tsom-n2-sem1", "072-06", "maladies", "Troubles à symptomatologie somatique", "match", 4,
    "Description et trouble : appariez.",
    ["Appariement"],
    ["Somatisation", "Diagnostic"],
    "Sémiologie",
    "Symptômes produits délibérément pour adopter un rôle de malade : trouble factice. Symptômes pénibles avec pensées, anxiété et temps consacrés excessifs : trouble à symptomatologie somatique. Crises non épileptiques (yeux fermés, mouvements asynchrones) : trouble de conversion.",
    DSM, saisie=appariement(("Symptômes produits délibérément", "Trouble factice"), ("Préoccupations excessives", "Symptomatologie somatique"), ("Crises yeux fermés", "Trouble de conversion"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("tsom-q2-pec1", "072-07", "prises-en-charge", "Troubles somatiques fonctionnels", "truefalse", 3,
    "Troubles à symptomatologie somatique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Corps", "Relation"],
    "Prise en charge",
    "Reconnaître la réalité des symptômes (ni excès ni banalisation), examens complémentaires raisonnés (limiter la répétition), médecin référent et coordination des intervenants pour éviter l’errance médicale, activité physique progressive, TCC, traitement des comorbidités psychiatriques.",
    CNUP, saisie=vrai_faux("V Symptômes reconnus réels | Symptômes qualifiés d’imaginaires", "V Examens raisonnés | Examens répétés pour rassurer", "V Activité physique progressive | Repos prolongé conseillé")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("tsom-x2-jeu1", "072-08", "signes", "Troubles somatoformes de l’enfant", "truefalse", 2,
    "Plaintes somatiques de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Douleur"],
    "Contexte",
    "Chez l’enfant : plaintes somatiques fréquentes (douleurs abdominales, céphalées), souvent liées à un stress scolaire ou familial ; éliminer une cause organique, rechercher un trouble anxieux ou dépressif, une maltraitance et un trouble factice imposé à autrui par un parent ; risque de déscolarisation.",
    CNUP, saisie=vrai_faux("V Stress scolaire fréquent | Stress scolaire exceptionnel", "V Éliminer une cause organique | Cause organique non recherchée", "V Trouble factice imposé par un parent possible | Trouble factice inexistant chez l’enfant")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("tsom-a3-som1", "072-06", "maladies", "Trouble à symptomatologie somatique", "unique", 2,
    "Douleurs pénibles avec pensées et temps consacrés excessifs : trouble ?",
    ["Symptomatologie somatique"],
    ["Plainte", "Inquiétude"],
    "Diagnostic",
    "Trouble à symptomatologie somatique : symptômes pénibles avec pensées, sentiments ou comportements excessifs (temps et énergie consacrés), longue durée. Conversion : déficit avec signes positifs d’incohérence. Factice : production délibérée, histoire floue.",
    DSM, saisie=unique("+Symptomatologie somatique", "Trouble somatique fonctionnel moteur", "Trouble factice imposé à soi", "Simulation pour un bénéfice")))

# --- couverture 2026-12 (vague 37) ---

# --- couverture 2026-12 (vague 39) ---
C(Carte("tsom-g3-hoov1", "072-06", "signes", "Trouble de conversion : signe de Hoover", "unique", 3,
    "Signe de Hoover : trouble évoqué ?",
    ["Déficit moteur fonctionnel"],
    ["Somatisation", "Sémiologie"],
    "Trouble",
    "Trouble à symptomatologie neurologique fonctionnelle (conversion) : signes positifs d’incongruence : signe de Hoover (extension de hanche du côté parétique lors de la flexion contre résistance de la hanche controlatérale), marche atypique, crises fonctionnelles yeux fermés ; à distinguer du trouble factice (production volontaire) et de la simulation (bénéfice externe).",
    DSM, saisie=unique("+Déficit moteur fonctionnel", "Sclérose en plaques débutante", "Accident vasculaire lacunaire", "Simulation pour bénéfice matériel")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("tsom-k3-eval1", "072-09", "prises-en-charge", "Troubles somatoformes : avis psychiatrique", "truefalse", 2,
    "Symptômes somatiques : quand demander une évaluation psychiatrique ?",
    ["Vrai/Faux"],
    ["Douleur", "Psychiatre"],
    "Avis",
    "Indications d’une évaluation psychiatrique : échec de la prise en charge de première ligne, comorbidité psychiatrique sévère (dépression, risque suicidaire), doute diagnostique avec un trouble psychotique ; elle se prépare avec le patient pour qu’il ne la vive pas comme un rejet.",
    CNUP, saisie=vrai_faux("V Échec de la première ligne | Avant l’examen clinique", "V Préparée avec le patient | Imposée sans explication", "F Doute avec une psychose : pas d’avis | Doute avec une psychose : avis psychiatrique")))
C(Carte("tsom-k3-nm1", "072-10", "prises-en-charge", "Troubles somatoformes : non médicamenteux", "match", 2,
    "Associer chaque trouble à l’intervention non médicamenteuse",
    ["Appariement"],
    ["Corps", "Symptômes"],
    "Prise en charge",
    "Thérapies non médicamenteuses en première intention : thérapie cognitivo-comportementale efficace sur les symptômes et le retentissement, kinésithérapie et ergothérapie pour les troubles fonctionnels moteurs, activité physique adaptée, psychoéducation, thérapies familiales selon les cas.",
    CNUP, saisie=appariement(("Trouble neurologique fonctionnel moteur", "Ergothérapie et kinésithérapie"), ("Symptômes somatiques avec anxiété de santé", "TCC"), ("Retentissement familial important", "Thérapie familiale"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("tsom-m3-sem1", "072-06", "maladies", "Troubles à symptomatologie somatique", "match", 2,
    "Troubles somatoformes et factices : associer chaque trouble à sa caractéristique",
    ["Appariement"],
    ["Corps", "Symptôme"],
    "Sémiologie",
    "Trouble à symptomatologie somatique : symptômes somatiques avec pensées, temps consacrés excessifs, longue durée ; crainte excessive d’avoir une maladie (anxiété de maladie) : peur d’une maladie grave malgré des symptômes absents ou légers ; trouble de conversion : déficit avec signes positifs d’incohérence (signe de Hoover : extension de hanche du côté parétique lors de la flexion contre résistance de la hanche controlatérale) ; trouble factice : symptômes produits délibérément pour adopter un rôle de malade.",
    DSM, saisie=appariement(("Anxiété de maladie", "Peur d’une maladie grave"), ("Trouble de conversion", "Signe de Hoover"), ("Trouble factice", "Rôle de malade recherché"), ("Symptomatologie somatique", "Temps consacré excessif"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("tsom-o3-sem1", "072-06", "signes", "Troubles à symptomatologie somatique : sémiologie", "match", 2,
    "Associer chaque signe au trouble somatoforme évoqué",
    ["Appariement"],
    ["Corps", "Psychiatrie"],
    "Sémiologie",
    "Trouble à symptomatologie somatique : symptômes somatiques pénibles avec pensées, temps consacrés excessifs et anxiété persistante, depuis plus de 6 mois ; crainte excessive d’avoir une maladie (anxiété de maladie) ; trouble de conversion (symptôme neurologique fonctionnel) : déficit avec signes positifs d’incohérence (signe de Hoover : extension de hanche du côté parétique lors de la flexion contre résistance de la hanche controlatérale), crises non épileptiques psychogènes (mouvements asynchrones, yeux fermés, longue durée).",
    DSM, saisie=appariement(("Signe de Hoover", "Trouble neurologique fonctionnel"), ("Crise prolongée, yeux fermés, mouvements asynchrones", "Crise non épileptique psychogène"), ("Peur d’avoir un cancer malgré des examens normaux", "Anxiété de maladie"), ("Douleurs multiples depuis plus de 6 mois avec inquiétude excessive", "Trouble à symptomatologie somatique"))))

# --- couverture 2026-12 (vague 53) ---
C(Carte("tsom-u3-fon1", "072-04", "sante-publique", "Symptômes somatiques inexpliqués", "unique", 2,
    "Médecine générale : part des consultations pour symptômes physiques sans explication ?",
    ["Environ un quart"],
    ["Corps", "Plainte"],
    "Fréquence",
    "Prévalence : les symptômes physiques médicalement inexpliqués sont très fréquents (environ un quart à un tiers des consultations de soins primaires) ; trouble à symptomatologie somatique ≈ 5 à 7 % de la population ; trouble factice et simulation rares.",
    DSM, saisie=unique("+Environ un quart", "Moins de 1 %", "Environ 3 %", "Plus des trois quarts")))

# --- questions nouvelles v69 ---
C(Carte("v69-072-01", "072-01", "scores", "Conversion selon le DSM-5", "unique", 6,
    "Trouble de conversion : quel autre nom dans le DSM-5 ?",
    ["Trouble neurologique fonctionnel"],
    ["Paralysie ou crise sans lésion", "Signes positifs"],
    "Cerveau intact, commande perturbée",
    "Le DSM-5 parle de trouble à symptomatologie neurologique fonctionnelle : déficit ou mouvement incompatible avec une maladie neurologique, sans simulation.",
    ("American Psychiatric Association · DSM-5-TR (2022), troubles à symptomatologie somatique et apparentés", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Trouble neurologique fonctionnel", "Trouble factice", "Trouble panique", "Trouble dissociatif de l’identité")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-072-01", "072-01", "signes", "Trouble fonctionnel", "unique", 5,
    "Déficit moteur fonctionnel : signe d’examen qui montre une force préservée ?",
    ["Signe de Hoover"],
    ["Extension involontaire de hanche", "Incohérence clinique"],
    "Exploration",
    "Le signe de Hoover : l’extension de hanche « déficitaire » réapparaît quand l’autre jambe fléchit contre résistance.",
    ("American Psychiatric Association · DSM-5-TR (2022), troubles à symptomatologie somatique et apparentés", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Signe de Hoover", "Signe de Tinel", "Signe de Barré", "Signe de Lasègue")))
C(Carte("v70-072-02", "072-02", "mecanismes", "Trouble factice", "unique", 5,
    "Symptômes produits volontairement pour obtenir un arrêt de travail : quel terme ?",
    ["Simulation"],
    ["Bénéfice externe", "Intentionnel"],
    "Mécanisme",
    "La simulation vise un bénéfice externe ; le trouble factice vise le statut de malade ; la conversion n’est pas volontaire.",
    ("American Psychiatric Association · DSM-5-TR (2022), troubles à symptomatologie somatique et apparentés", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Simulation", "Trouble factice", "Conversion", "Trouble somatoforme")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-072-03", "072-07", "prises-en-charge", "Troubles somatoformes", "unique", 7,
    "Douleurs inexpliquées avec dépression : quel médicament peut aider ?",
    ["Antidépresseur"],
    ["Comorbidité", "Traiter l’affect"],
    "Prise en charge",
    "Les opioïdes sont à éviter.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 72 Troubles à symptomatologie somatique et apparentés", "https://www.asso-aesp.fr"), saisie=unique("+Antidépresseur", "Corticoïde", "Morphine", "Antipsychotique retard")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-072-04", "072-01", "signes", "Trouble somatique", "unique", 7,
    "Crise non épileptique et anesthésie en gant : quel mécanisme commun ?",
    ["Dissociation"],
    ["Trouble neurologique fonctionnel", "Territoire non anatomique"],
    "Sémiologie",
    "Rassurer et expliquer un mécanisme réel et réversible.",
    ("American Psychiatric Association · DSM-5-TR (2022), troubles à symptomatologie somatique et apparentés", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Dissociation", "Simulation", "Dégénérescence", "Infection")))
C(Carte("v70-072-05", "072-11", "medicaments", "Trouble somatique", "unique", 7,
    "Trouble somatique sans dépression : quel traitement en première ligne ?",
    ["Thérapie cognitive"],
    ["Consultations régulières", "Peu d’examens"],
    "Repère",
    "Un ISRS se discute en cas d’anxiété associée.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 72 Troubles à symptomatologie somatique et apparentés", "https://www.asso-aesp.fr"), saisie=unique("+Thérapie cognitive", "Antipsychotique", "Dérivé morphinique", "Benzodiazépine")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-072-06", "072-07", "prises-en-charge", "Trouble somatoforme", "unique", 6,
    "Patient aux symptômes inexpliqués : quelle phrase éviter dans l’annonce ?",
    ["« Vous n’avez rien »"],
    ["Alliance", "Légitimer la plainte"],
    "Prise en charge",
    "Donner une explication positive des symptômes.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 72 Troubles à symptomatologie somatique et apparentés", "https://www.asso-aesp.fr"), saisie=unique("+« Vous n’avez rien »", "« Vos douleurs sont réelles »", "« On se revoit bientôt »", "« Votre corps souffre »")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-072-07", "072-02", "sante-publique", "Trouble somatique", "unique", 7,
    "Trouble factice : qu’est-ce qui le distingue de la simulation ?",
    ["Rechercher le rôle de malade"],
    ["Symptômes provoqués", "Aucun bénéfice extérieur"],
    "Santé publique",
    "Forme par procuration : maltraitance.",
    ("American Psychiatric Association · DSM-5-TR (2022), troubles à symptomatologie somatique et apparentés", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Rechercher le rôle de malade", "Vouloir un arrêt de travail", "Obtenir de l’argent", "Éviter la prison")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-072-08", "072-01", "maladies", "Trouble somatique", "unique", 7,
    "Crainte d’avoir une maladie grave, presque sans symptôme : quel trouble ?",
    ["Hypocondrie"],
    ["Crainte excessive", "Vérifications, consultations répétées"],
    "Diagnostic",
    "DSM-5 : crainte excessive d’avoir une maladie.",
    ("American Psychiatric Association · DSM-5-TR (2022), troubles à symptomatologie somatique et apparentés", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Hypocondrie", "Trouble de conversion", "Trouble factice", "Simulation")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-072-09", "072-09", "signes", "Troubles somatiques", "unique", 7,
    "Peur d’une maladie grave, presque sans symptôme : quel diagnostic DSM-5 ?",
    ["Crainte excessive concernant sa santé"],
    ["Vérifications répétées", "Six mois"],
    "Sémiologie",
    "Ancienne hypocondrie.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 72 Troubles à symptomatologie somatique et apparentés", "https://www.asso-aesp.fr"), saisie=unique("+Crainte excessive concernant sa santé", "Trouble factice", "Conversion", "Trouble délirant")))
C(Carte("v70-072-10", "072-10", "prises-en-charge", "Troubles somatiques", "unique", 7,
    "Trouble somatique : quel rythme de consultation proposer ?",
    ["Rendez-vous fixes et rapprochés"],
    ["Médecin unique", "Peu d’examens"],
    "Prise en charge",
    "Reconnaître la souffrance.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 72 Troubles à symptomatologie somatique et apparentés", "https://www.asso-aesp.fr"), saisie=unique("+Rendez-vous fixes et rapprochés", "À la demande seulement", "Hospitalisation mensuelle", "Un spécialiste différent chaque fois")))
C(Carte("v71-072-01", "072-08", "signes", "Dépression masquée", "unique", 6,
    "Adolescent aux plaintes physiques répétées sans cause : quel trouble dépister ?",
    ["Dépression"],
    ["Fatigue, douleurs", "Sommeil et école"],
    "Trouble",
    "À cet âge, la tristesse s’exprime souvent par le corps. On demande aussi des idées suicidaires.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 72 Troubles à symptomatologie somatique et apparentés", "https://www.asso-aesp.fr"), saisie=unique("+Dépression", "Schizophrénie déficitaire", "Trisomie", "Trouble bipolaire de type I")))
C(Carte("v71-072-02", "072-08", "maladies", "Plaintes répétées", "unique", 5,
    "Fille de 14 ans, maux de tête, isolement, notes en chute : quel trouble rechercher ?",
    ["Dépression"],
    ["Idées suicidaires", "Plaintes physiques au premier plan"],
    "Trouble",
    "À cet âge, l’irritabilité remplace souvent la tristesse. On pose la question du suicide.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 72 Troubles à symptomatologie somatique et apparentés", "https://www.asso-aesp.fr"), saisie=unique("+Dépression", "Schizophrénie", "Migraine", "Épilepsie")))
C(Carte("v71-072-03", "072-09", "maladies", "Rassuré une heure", "unique", 2,
    "Dixième consultation, examens normaux, certitude anxieuse d’un cancer : quel diagnostic DSM-5 ?",
    ["Crainte excessive d’avoir une maladie"],
    ["Six mois au moins", "Symptômes absents ou légers"],
    "Diagnostic",
    "Elle dure au moins six mois malgré les examens normaux.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 72 Troubles à symptomatologie somatique et apparentés", "https://www.asso-aesp.fr"), saisie=unique("+Crainte excessive d’avoir une maladie", "Trouble à symptomatologie somatique", "Trouble factice", "Trouble de conversion avec anxiété associée")))
C(Carte("v71-072-04", "072-08", "prises-en-charge", "Retour en classe", "unique", 2,
    "Enfant aux plaintes somatiques sans lésion : que faire au sujet de l’école ?",
    ["Une reprise rapide de la scolarité"],
    ["Aménagement", "Médecin scolaire"],
    "Mesure",
    "Une absence longue entretient les symptômes.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 72 Troubles à symptomatologie somatique et apparentés", "https://www.asso-aesp.fr"), saisie=unique("+Une reprise rapide de la scolarité", "Un enseignement à domicile prolongé", "Un redoublement préventif", "Un arrêt jusqu’à disparition des douleurs")))
C(Carte("v71-072-05", "072-08", "etiologies", "Le parent qui en rajoute", "unique", 3,
    "Plaintes de l’enfant discordantes, multiples hospitalisations : quelle cause impliquant l’adulte envisager ?",
    ["Trouble factice imposé par un parent"],
    ["Symptômes absents hors de la maison", "Maltraitance"],
    "Cause",
    "Il correspond à l’ancien « syndrome de Münchhausen par procuration ».",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 72 Troubles à symptomatologie somatique et apparentés", "https://www.asso-aesp.fr"), saisie=unique("+Trouble factice imposé par un parent", "Trouble panique d’un parent", "Trouble oppositionnel avec provocation", "Trouble anxieux de séparation")))
C(Carte("v71-072-06", "072-08", "etiologies", "Ce que l’enfant tait", "unique", 2,
    "Spécificités de l’enfant : quelle violence rechercher devant des douleurs sans lésion ?",
    ["Une maltraitance ou un harcèlement"],
    ["Parler seul à seul", "École et foyer"],
    "Cause",
    "On implique la famille, sauf si elle est en cause.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 72 Troubles à symptomatologie somatique et apparentés", "https://www.asso-aesp.fr"), saisie=unique("+Une maltraitance ou un harcèlement", "Un conflit de voisinage", "Une dispute sportive", "Un litige entre enseignants")))
C(Carte("v71-072-07", "072-01", "mecanismes", "Couper le lien", "unique", 7,
    "Amnésie d’un choc et sensation d’être hors de soi : quel mécanisme ?",
    ["La dissociation"],
    ["Trauma", "Trouble fonctionnel"],
    "Mécanisme",
    "Elle rompt l’intégration entre conscience, corps et mémoire.",
    ("American Psychiatric Association · DSM-5-TR (2022), troubles à symptomatologie somatique et apparentés", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+La dissociation", "Le refoulement volontaire", "La simulation", "Le conditionnement")))
C(Carte("v71-072-08", "072-01", "signes", "Sûr d’être condamné", "unique", 6,
    "Bilans normaux répétés, certitude d’un cancer, aucun symptôme net : quel trouble ?",
    ["Une hypocondrie"],
    ["Auto-examen", "Nomadisme médical"],
    "Trouble",
    "Le DSM-5 parle de crainte excessive d’avoir une maladie.",
    ("American Psychiatric Association · DSM-5-TR (2022), troubles à symptomatologie somatique et apparentés", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Une hypocondrie", "Un trouble factice", "Une phobie sociale", "Une anorexie")))
C(Carte("v71-072-09", "072-02", "mecanismes", "Se faire soigner, à tout prix", "unique", 7,
    "Syndrome de Münchhausen : quel bénéfice recherche le patient ?",
    ["Le rôle de malade"],
    ["Symptômes provoqués", "Aucun gain matériel"],
    "Bénéfice",
    "Le simulateur vise, lui, un gain concret.",
    ("American Psychiatric Association · DSM-5-TR (2022), troubles à symptomatologie somatique et apparentés", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Le rôle de malade", "Une indemnité financière", "Une dispense de travail", "Une peine allégée")))
C(Carte("v71-072-10", "072-07", "medicaments", "Moins de douleur, meilleur moral", "unique", 6,
    "Trouble somatique, humeur triste, réveils à 4 heures : quelle classe essayer ?",
    ["Un antidépresseur"],
    ["IRS ou IRSN", "Quatre semaines"],
    "Classe",
    "Il s’ajoute à l’alliance et à la psychothérapie.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 72 Troubles à symptomatologie somatique et apparentés", "https://www.asso-aesp.fr"), saisie=unique("+Un antidépresseur", "Un opioïde fort", "Un antiépileptique", "Un corticoïde")))
C(Carte("v71-072-11", "072-11", "prises-en-charge", "Parler plutôt que prescrire", "unique", 6,
    "Symptômes somatiques handicapants, moral conservé : quel soin privilégier ?",
    ["Une thérapie cognitive"],
    ["Interprétations catastrophistes", "Reprise d’activité"],
    "Soin",
    "Les examens répétés entretiennent le trouble.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 72 Troubles à symptomatologie somatique et apparentés", "https://www.asso-aesp.fr"), saisie=unique("+Une thérapie cognitive", "Un antalgique de palier 3", "Une chirurgie exploratrice", "Un arrêt prolongé")))
C(Carte("v71-072-12", "072-07", "prises-en-charge", "La phrase qui blesse", "unique", 6,
    "Trouble somatoforme : quelle formule rompt l’alliance ?",
    ["« Vous n’avez rien »"],
    ["Déni de la plainte", "Nomadisme"],
    "Formule",
    "Il vaut mieux nommer le trouble et l’expliquer.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 72 Troubles à symptomatologie somatique et apparentés", "https://www.asso-aesp.fr"), saisie=unique("+« Vous n’avez rien »", "« Je vous crois »", "« Voyons-nous dans un mois »", "« Vos symptômes sont réels »")))
C(Carte("v71-072-13", "072-10", "prises-en-charge", "Avant qu’il ne le demande", "unique", 7,
    "Trouble à symptomatologie somatique : comment organiser le suivi ?",
    ["Rendez-vous fixes et rapprochés"],
    ["Médecin unique", "Examens limités"],
    "Organisation",
    "La plainte ne conditionne plus l’accès au médecin.",
    ("CNUP · Référentiel de psychiatrie et addictologie, item 72 Troubles à symptomatologie somatique et apparentés", "https://www.asso-aesp.fr"), saisie=unique("+Rendez-vous fixes et rapprochés", "Rendez-vous à la demande", "Suivi par les urgences", "Suivi par trois spécialistes")))
C(Carte("v71-072-14", "072-06", "maladies", "Des secousses dans tous les sens", "unique", 6,
    "Mouvements asynchrones, yeux clos, conscience variable : quelle crise ?",
    ["Crise fonctionnelle"],
    ["Vidéo-EEG", "Pas de morsure latérale"],
    "Crise",
    "Le diagnostic s’annonce sans parler de simulation.",
    ("American Psychiatric Association · DSM-5-TR (2022), troubles à symptomatologie somatique et apparentés", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Crise fonctionnelle", "Crise tonicoclonique", "Crise focale temporale", "Crise d’absence")))
C(Carte("v71-072-15", "072-02", "signes", "Un arrêt bien pratique", "unique", 5,
    "Bénéfice externe recherché par des symptômes inventés : quel diagnostic ?",
    ["Une simulation"],
    ["Procès, arrêt de travail", "Intention consciente"],
    "Diagnostic",
    "Dans le trouble factice, on recherche le rôle de malade.",
    ("American Psychiatric Association · DSM-5-TR (2022), troubles à symptomatologie somatique et apparentés", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Une simulation", "Un trouble factice", "Un trouble de conversion", "Une hypocondrie")))
C(Carte("v71-072-16", "072-01", "signes", "Pas la douleur, mais l’inquiétude", "unique", 6,
    "DSM-5, symptôme somatique durable : quel élément positif fait porter le diagnostic ?",
    ["Pensées et comportements excessifs"],
    ["Plus de six mois", "Une maladie réelle ne l’exclut pas"],
    "Élément",
    "L’absence d’explication médicale n’est plus exigée.",
    ("American Psychiatric Association · DSM-5-TR (2022), troubles à symptomatologie somatique et apparentés", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Pensées et comportements excessifs", "Bilan normal obligatoire", "Simulation prouvée", "Trauma dans l’enfance")))
C(Carte("v71-072-17", "072-01", "maladies", "Ni simulé ni imaginaire", "unique", 6,
    "Paralysie de jambe avec signe de Hoover, IRM normale : quel diagnostic ?",
    ["Trouble neurologique fonctionnel"],
    ["Signes positifs à l’examen", "Kinésithérapie"],
    "Diagnostic",
    "On l’appelait trouble de conversion.",
    ("American Psychiatric Association · DSM-5-TR (2022), troubles à symptomatologie somatique et apparentés", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Trouble neurologique fonctionnel", "Trouble factice", "Simulation", "Sclérose latérale amyotrophique")))
