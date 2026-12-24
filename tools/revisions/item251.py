"""Item 251 · Amaigrissement à tous les âges."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEN = ("Collège des enseignants de nutrition · Référentiel, item 251 Amaigrissement", "https://www.sfnutrition.org")
CDU = ("CDU-HGE · Malabsorption et maldigestion", "https://www.snfge.org")

LOT = Lot(items=[251], theme={251: "endo"}, icone={251: "metabolism"}, etiquette={251: "Amaigrissement"})
C = LOT.cartes.append

C(Carte("amgr-mecanismes", "251-01", "mecanismes", "Mécanismes de l’amaigrissement", "multi", 2,
    "Quatre grands mécanismes d’amaigrissement ?",
    ["Diminution des apports"],
    ["Digestif", "Hypercatabolisme"],
    "Quatre mécanismes",
    "Mécanismes : diminution des apports alimentaires (anorexie, obstacle, troubles de déglutition, causes sociales), malabsorption ou maldigestion (pertes digestives), augmentation des dépenses énergétiques (hypercatabolisme : inflammation, infection, cancer, hyperthyroïdie), pertes caloriques urinaires (diabète déséquilibré avec glycosurie). Plusieurs mécanismes s’associent souvent.",
    CEN, saisie=multiple("+Diminution des apports", "+Malabsorption ou maldigestion", "+Augmentation des dépenses", "+Pertes urinaires de glucose", "Rétention hydrosodée", "Hyperphagie")))
C(Carte("amgr-causes", "251-02", "etiologies", "Principales causes d’amaigrissement", "match", 2,
    "Associez chaque mécanisme d’amaigrissement à une cause typique.",
    ["Hypercatabolisme → hyperthyroïdie"],
    ["Anorexie mentale", "Diabète"],
    "Causes",
    "Quatre grandes causes : cancers (première cause organique chez l’adulte), maladies inflammatoires et infectieuses chroniques (tuberculose, VIH, MICI, connectivites), causes endocriniennes (hyperthyroïdie, diabète déséquilibré, insuffisance surrénale), causes psychiatriques (dépression, anorexie mentale), auxquelles s’ajoutent les causes digestives (malabsorption, maladie cœliaque, insuffisance pancréatique exocrine), sociales, médicamenteuses et l’âge (dénutrition).",
    CEN, saisie=appariement(("Hypercatabolisme", "Hyperthyroïdie"), ("Pertes urinaires", "Diabète déséquilibré"), ("Malabsorption", "Maladie cœliaque"), ("Diminution des apports", "Anorexie mentale"))))
C(Carte("amgr-diagnostic", "251-03", "signes", "Diagnostic positif et différentiel", "truefalse", 2,
    "Vrai ou faux sur le diagnostic d’un amaigrissement ?",
    ["Comparer à un poids antérieur documenté"],
    ["Œdèmes", "Courbe"],
    "Objectiver",
    "Diagnostic positif : perte de poids involontaire, objectivée par comparaison à un poids antérieur documenté (dossier médical, carnet de santé, courbe chez l’enfant), quantifiée en pourcentage et en vitesse (perte significative ≥ 5 % en 1 mois ou ≥ 10 % en 6 mois). Chez l’enfant : infléchissement de la courbe de poids. Diagnostic différentiel : amaigrissement volontaire, fluctuations, perte d’eau (déshydratation, diurétiques). Des œdèmes, une ascite ou une obésité peuvent masquer une perte de masse maigre.",
    CEN, saisie=vrai_faux("V La perte est comparée à un poids antérieur documenté | Un poids antérieur documenté est inutile", "V Des œdèmes peuvent masquer un amaigrissement | Des œdèmes accentuent l’amaigrissement apparent", "F La perte déclarée par le patient suffit", "F Chez l’enfant, le poids du jour suffit | Chez l’enfant, on suit la courbe de croissance")))
C(Carte("amgr-ingesta", "251-04", "signes", "Signes de diminution des ingesta", "multi", 1,
    "Éléments évoquant une diminution des apports alimentaires ?",
    ["Anorexie"],
    ["Déglutition", "Mastication"],
    "Apports",
    "Diminution des ingesta : anorexie (perte d’appétit, cancers, dépression, infections, médicaments), satiété précoce, dysphagie et odynophagie, douleurs postprandiales (peur de manger), nausées et vomissements, mauvais état bucco-dentaire, troubles du goût, restriction volontaire (troubles des conduites alimentaires, régimes), difficultés sociales et financières, dépendance pour les repas. Évaluation des apports : interrogatoire alimentaire, relevé sur plusieurs jours, échelle visuelle analogique des ingesta.",
    CEN, saisie=multiple("+Anorexie", "+Dysphagie", "+Mauvais état bucco-dentaire", "+Satiété précoce", "Polyphagie", "Hyperphagie")))
C(Carte("amgr-malabsorption", "251-05", "signes", "Signes de malabsorption et maldigestion", "multi", 2,
    "Signes cliniques évoquant une malabsorption ?",
    ["Stéatorrhée"],
    ["Vitamines", "Mange bien mais maigrit"],
    "Contraste avec l’amaigrissement",
    "Malabsorption ou maldigestion : amaigrissement malgré un appétit conservé, diarrhée chronique avec selles graisseuses, volumineuses, mousseuses, nauséabondes (stéatorrhée), ballonnements, et signes de carences : anémie (fer, folates, B12), œdèmes (hypoprotidémie), signes cutanéo-muqueux (glossite, chéilite), crampes et tétanie (hypocalcémie), ostéomalacie (vitamine D), troubles de l’hémostase (vitamine K), neuropathie (B12). Causes : maladie cœliaque, insuffisance pancréatique exocrine, MICI du grêle, résection intestinale, pullulation bactérienne.",
    CDU, saisie=multiple("+Stéatorrhée", "+Appétit conservé", "+Anémie carentielle", "+Hématomes par carence en vitamine K", "Constipation isolée", "Prise de poids")))
C(Carte("amgr-depistage", "251-06", "biologie", "Examens de dépistage d’une malabsorption", "multi", 3,
    "Examens de dépistage d’une malabsorption ou d’une maldigestion ?",
    ["Anticorps anti-transglutaminase IgA"],
    ["Fonction pancréatique exocrine", "Maladie cœliaque d’abord"],
    "Dépistage",
    "Dépistage : hémogramme, ferritine, folates, vitamine B12, albumine, calcémie, vitamine D, TP (vitamine K), cholestérol ; sérologie de la maladie cœliaque (anticorps anti-transglutaminase IgA avec dosage des IgA totales), avant toute éviction du gluten ; élastase fécale (insuffisance pancréatique exocrine) ; puis endoscopie avec biopsies duodénales (atrophie villositaire), imagerie pancréatique, test respiratoire (pullulation). Le dosage des graisses fécales (stéatorrhée supérieure à 7 g par jour) est rarement nécessaire.",
    CDU, saisie=multiple("+Anticorps anti-transglutaminase IgA", "+Dosage des IgA totales", "+Élastase fécale", "+Vitamine B12 et folates", "Coloscopie de première intention", "Scanner cérébral")))
C(Carte("amgr-raisonnement", "251-07", "methodologie", "Raisonnement devant un amaigrissement", "order", 2,
    "Ordonnez la démarche devant un amaigrissement involontaire de l’adulte.",
    ["Confirmer et quantifier la perte de poids"],
    ["Faim", "Bilan orienté"],
    "Appétit",
    "Démarche : confirmer et quantifier l’amaigrissement, évaluer l’appétit et les apports (oriente le mécanisme : apports diminués ou appétit conservé avec malabsorption, hypercatabolisme ou diabète), interrogatoire et examen clinique complets (signes d’appel), bilan de première intention (hémogramme, CRP, ionogramme, glycémie, bilan hépatique, TSH, albumine, électrophorèse des protéines, sérologie VIH, bandelette urinaire, radiographie thoracique), puis examens orientés (endoscopies, scanner thoraco-abdomino-pelvien). Évaluer la dénutrition et son retentissement en parallèle.",
    CEN, saisie=ordre("Confirmer et quantifier la perte", "Évaluer l’appétit et les apports", "Examen clinique complet", "Bilan de première intention", "Examens orientés")))

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 12) ---
C(Carte("amgr-d-ing1", "251-04", "scores", "Évaluer les ingesta", "single", 4,
    "Outil simple d’évaluation des ingesta au lit ?",
    ["Échelle visuelle analogique"],
    ["Portions", "Dénutrition"],
    "Outil",
    "Diminution des ingesta : perte d’appétit, repas laissés, satiété précoce ; causes : douleurs postprandiales (peur de manger, angor mésentérique), dysphagie, troubles des conduites alimentaires, dépression, isolement, troubles dentaires. Évaluation : échelle visuelle analogique des ingesta (EPA < 7/10 = risque), relevé des portions consommées.",
    CEN, saisie=unique("+Échelle visuelle analogique", "Score de Glasgow", "Indice de Karnofsky", "Échelle de Braden")))
C(Carte("amgr-d-ing2", "251-04", "etiologies", "Peur de manger", "single", 5,
    "Amaigrissement avec peur de manger et douleurs postprandiales : cause à évoquer ?",
    ["Ischémie mésentérique chronique"],
    ["Athérome", "Digestion"],
    "Vasculaire",
    "L’angor mésentérique donne des douleurs postprandiales et une peur de manger, d’où la diminution des ingesta.",
    CEN, saisie=unique("+Ischémie mésentérique chronique", "Anorexie mentale", "Hyperthyroïdie", "Diabète déséquilibré")))
C(Carte("amgr-d-ing3", "251-04", "etiologies", "Diminution des ingesta : causes", "multi", 5,
    "Diminution des ingesta : causes à rechercher ?",
    ["Dysphagie, dépression, troubles dentaires, douleur postprandiale"],
    ["Appétit", "Mastication"],
    "Causes",
    "Dysphagie, mauvais état dentaire, dépression, isolement social, douleurs postprandiales, troubles des conduites alimentaires, médicaments.",
    CEN, saisie=multiple("+Dysphagie", "+Dépression", "+Mauvais état dentaire", "Hyperthyroïdie", "Diabète insipide")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("amgr-n-dem1", "251-07", "prises-en-charge", "Bilan d’un amaigrissement", "multiple", 5,
    "Amaigrissement inexpliqué : bilan de première intention ?",
    ["NFS et CRP", "TSH", "Électrophorèse des protéines", "Radiographie thoracique"],
    ["Orientation", "Appétit"],
    "Bilan",
    "Raisonnement : appétit conservé (hyperthyroïdie, diabète, malabsorption) ou diminué (cancer, dépression, infection) ; bilan initial : NFS, CRP, ionogramme, créatinine, glycémie, bilan hépatique, TSH, électrophorèse des protéines, bandelette urinaire, radiographie thoracique ; scanner thoraco-abdomino-pelvien si orientation ; évaluer le retentissement en parallèle.",
    CDU, saisie=multiple("+NFS et CRP", "+TSH", "+Électrophorèse des protéines", "+Radiographie thoracique", "TEP-scanner d’emblée", "Coloscopie d’emblée")))
C(Carte("amgr-n-dem2", "251-07", "maladies", "Amaigrissement avec appétit conservé", "multiple", 5,
    "Perte de poids malgré un bon appétit : quelles causes évoquer ?",
    ["Hyperthyroïdie", "Diabète", "Malabsorption"],
    ["Hyperphagie", "Catabolisme"],
    "Causes",
    "Appétit conservé ou augmenté : hyperthyroïdie, diabète déséquilibré, malabsorption (maladie cœliaque, insuffisance pancréatique), phéochromocytome.",
    CEN, saisie=multiple("+Hyperthyroïdie", "+Diabète", "+Malabsorption", "Dépression", "Anorexie mentale")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("amgr-i-mal1", "251-05", "signes", "Malabsorption : signes", "multiple", 4,
    "Malabsorption : signes évocateurs ?",
    ["Selles graisseuses", "Amaigrissement", "Troubles de l’hémostase", "Signes cutanéo-muqueux"],
    ["Carences", "Grêle"],
    "Malabsorption",
    "Malabsorption ou maldigestion : diarrhée chronique avec selles graisseuses (stéatorrhée), amaigrissement, carences (anémie, troubles de l’hémostase par carence en vitamine K, ostéomalacie, signes cutanéo-muqueux : glossite, chéilite). Causes : maladie cœliaque, insuffisance pancréatique exocrine, MICI du grêle, grêle court.",
    CDU, saisie=multiple("+Selles graisseuses", "+Amaigrissement", "+Troubles de l’hémostase", "+Signes cutanéo-muqueux", "Rectorragies", "Polyglobulie")))
C(Carte("amgr-i-mal2", "251-05", "etiologies", "Malabsorption ou maldigestion", "match", 4,
    "Cause et mécanisme : appariez.",
    ["Appariement"],
    ["Digestion", "Pancréas"],
    "Mécanisme",
    "Maldigestion : insuffisance pancréatique exocrine (pancréatite chronique, mucoviscidose), défaut de sels biliaires. Malabsorption : atteinte de la muqueuse du grêle (maladie cœliaque, MICI du grêle, grêle court).",
    CDU, saisie=appariement(("Pancréatite chronique", "Maldigestion"), ("Maladie cœliaque", "Malabsorption"), ("Résection iléale étendue", "Grêle court"))))
C(Carte("amgr-i-exa1", "251-06", "biologie", "Malabsorption : examens", "order", 4,
    "Suspicion de maladie cœliaque : examens ?",
    ["Sérologie anti-transglutaminase IgA", "Endoscopie avec biopsies duodénales", "Régime sans gluten"],
    ["Cœliaque", "Atrophie"],
    "Démarche",
    "Sérologie de la maladie cœliaque (IgA anti-transglutaminase et IgA totales), puis endoscopie avec biopsies duodénales (atrophie villositaire), avant toute éviction du gluten ; régime sans gluten ensuite.",
    CDU, saisie=ordre("Sérologie anti-transglutaminase IgA", "Endoscopie avec biopsies duodénales", "Régime sans gluten")))
C(Carte("amgr-i-exa2", "251-06", "biologie", "Stéatorrhée et élastase", "multiple", 5,
    "Diarrhée graisseuse chronique : examens de première ligne ?",
    ["Élastase fécale", "Fécalogramme", "Sérologie de la maladie cœliaque", "Bilan des carences"],
    ["Pancréas", "Graisses"],
    "Dépistage",
    "Stéatorrhée supérieure à 7 g par jour au fécalogramme ; élastase fécale basse en cas d’insuffisance pancréatique exocrine ; sérologie de la maladie cœliaque avant toute éviction du gluten ; bilan des carences (fer, folates, B12, vitamine D, TP, albumine).",
    CDU, saisie=multiple("+Élastase fécale", "+Fécalogramme", "+Sérologie de la maladie cœliaque", "+Bilan des carences", "Coloscopie virtuelle", "Calprotectine fécale")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("amgr-a-cau1", "251-02", "etiologies", "Causes d’amaigrissement", "multiple", 3,
    "Amaigrissement : grandes catégories de causes ?",
    ["Cancers", "Causes psychiatriques", "Causes endocriniennes"],
    ["Bilan", "Poids"],
    "Étiologies",
    "Quatre grandes causes : cancers (première cause organique chez l’adulte), causes psychiatriques (dépression, anorexie mentale), causes endocriniennes (hyperthyroïdie, diabète déséquilibré, insuffisance surrénale), infectieuses chroniques (tuberculose, VIH), auxquelles s’ajoutent les causes digestives (malabsorption, insuffisance pancréatique exocrine).",
    CEN, saisie=multiple("+Cancers", "+Causes psychiatriques", "+Causes endocriniennes", "Hypothyroïdie", "Syndrome de Cushing")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("amgr-c-mec1", "251-01", "mecanismes", "Mécanismes d’amaigrissement", "match", 3,
    "Mécanisme d’amaigrissement et exemple : appariez.",
    ["Appariement"],
    ["Bilan énergétique", "Perte de poids"],
    "Mécanismes",
    "Baisse des apports (anorexie, troubles de déglutition, obstacle, causes sociales), malabsorption, hypercatabolisme (cancer, infection, hyperthyroïdie), pertes (diabète déséquilibré avec glycosurie) ; plusieurs mécanismes s’associent souvent.",
    CEN, saisie=appariement(("Baisse des apports", "Troubles de déglutition"), ("Pertes", "Glycosurie"), ("Hypercatabolisme", "Hyperthyroïdie"), ("Malabsorption", "Maladie cœliaque"))))
C(Carte("amgr-c-dia1", "251-03", "seuils", "Amaigrissement significatif", "multiple", 3,
    "Perte de poids significative : seuils ?",
    ["≥ 5 % en 1 mois", "≥ 10 % en 6 mois"],
    ["Pesée", "Dénutrition"],
    "Seuils",
    "Perte significative ≥ 5 % en 1 mois ou ≥ 10 % en 6 mois, objectivée par le dossier médical ou le carnet de santé ; des œdèmes ou une obésité peuvent masquer une perte de masse maigre.",
    CEN, saisie=multiple("+≥ 5 % en 1 mois", "+≥ 10 % en 6 mois", "≥ 1 % en 1 an", "≥ 2 % en 6 mois")))

# --- couverture 2026-12 (vague 28) ---

# --- couverture 2026-12 (vague 29) ---
C(Carte("amgr-w2-ing1", "251-04", "scores", "Diminution des ingesta", "truefalse", 2,
    "Évaluation des ingesta : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Alimentation", "Appétit"],
    "Évaluation",
    "Diminution des ingesta : perte d’appétit, peur de manger (douleur), troubles de la déglutition, troubles des conduites alimentaires, isolement. Évaluation : échelle visuelle des ingesta (EPA < 7/10 = risque de dénutrition), relevé des portions consommées, semainier alimentaire.",
    CEN, saisie=vrai_faux("V EPA < 7/10 : risque | EPA < 2/10 : seuil de risque", "V Relevé des portions consommées | Pesée quotidienne suffisante", "V Peur de manger possible | Peur de manger sans rapport")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("amgr-c3-bil1", "251-07", "biologie", "Amaigrissement : bilan initial", "multiple", 2,
    "Amaigrissement inexpliqué : examens de première intention ?",
    ["TSH", "Bandelette urinaire", "Glycémie"],
    ["Poids", "Bilan"],
    "Examens",
    "Raisonnement devant un amaigrissement : confirmer et quantifier, interrogatoire et examen complet, puis bilan de première intention (NFS, CRP, ionogramme, créatinine, glycémie, bilan hépatique, TSH, albumine, bandelette urinaire, radiographie thoracique), scanner thoraco-abdomino-pelvien si orientation ; évaluer le retentissement en parallèle ; causes avec appétit conservé : hyperthyroïdie, diabète, malabsorption (maladie cœliaque, insuffisance pancréatique).",
    CEN, saisie=multiple("+TSH", "+Bandelette urinaire", "+Glycémie", "TEP-scanner d’emblée", "Coloscopie d’emblée")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("amgr-e3-dep1", "251-06", "biologie", "Malabsorption : biologie", "multiple", 2,
    "Malabsorption : anomalies biologiques évocatrices ?",
    ["Hypoalbuminémie", "Baisse du TP", "Hypocalcémie"],
    ["Intestin", "Carence"],
    "Biologie",
    "Signes biologiques de malabsorption : anémie (carence martiale, folates, B12), hypoalbuminémie, hypocholestérolémie, hypocalcémie, baisse du TP (vitamine K) ; dépistage : anticorps anti-transglutaminase IgA (+ IgA totales), élastase fécale (maldigestion pancréatique), stéatorrhée ; endoscopie avec biopsies duodénales.",
    CEN, saisie=multiple("+Hypoalbuminémie", "+Baisse du TP", "+Hypocalcémie", "Polyglobulie", "Hypercholestérolémie")))
C(Carte("amgr-e3-sig1", "251-05", "signes", "Malabsorption : carences", "match", 2,
    "Carence de malabsorption et signe : appariez.",
    ["Appariement"],
    ["Intestin", "Carence"],
    "Carences",
    "Signes de malabsorption : diarrhée chronique, stéatorrhée, amaigrissement malgré des apports conservés, ballonnements ; signes de carence : anémie (fer, folates, B12), œdèmes (hypoprotidémie), tétanie ou ostéomalacie (calcium, vitamine D), ecchymoses (vitamine K), neuropathie (B12), héméralopie (vitamine A).",
    CDU, saisie=appariement(("Vitamine K", "Ecchymoses"), ("Vitamine A", "Héméralopie"), ("Vitamine D", "Ostéomalacie"), ("Vitamine B12", "Neuropathie"))))
C(Carte("amgr-e3-amai1", "251-02", "etiologies", "Amaigrissement : apports conservés", "multiple", 2,
    "Amaigrissement avec appétit conservé : causes ?",
    ["Hyperthyroïdie", "Diabète décompensé", "Malabsorption"],
    ["Poids", "Appétit"],
    "Causes",
    "Quatre mécanismes d’amaigrissement : apports insuffisants (anorexie, troubles digestifs, dépression, précarité), malabsorption ou maldigestion, hypercatabolisme (cancer, infections, hyperthyroïdie), pertes (diabète décompensé, glycosurie) ; appétit conservé ou augmenté : hyperthyroïdie, diabète décompensé, malabsorption.",
    CEN, saisie=multiple("+Hyperthyroïdie", "+Diabète décompensé", "+Malabsorption", "Dépression sévère", "Anorexie mentale")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("amgr-h3-dem1", "251-07", "biologie", "Amaigrissement : démarche", "truefalse", 2,
    "Amaigrissement : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poids", "Diagnostic"],
    "Démarche",
    "Amaigrissement : interrogatoire et examen clinique, puis bilan de première intention ; appétit conservé avec malabsorption (maladie cœliaque, insuffisance pancréatique) ou hyperthyroïdie ; scanner thoraco-abdomino-pelvien si orientation ; évaluer le retentissement en parallèle (dénutrition).",
    CDU, saisie=vrai_faux("V Appétit conservé : penser à la malabsorption | Appétit conservé : élimine la malabsorption", "V Évaluer le retentissement en parallèle | Évaluer le retentissement après le diagnostic", "F Scanner corps entier d’emblée | Scanner si orientation")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("amgr-k3-mal1", "251-05", "signes", "Malabsorption : signes", "truefalse", 2,
    "Malabsorption et maldigestion : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Selles", "Graisses"],
    "Stéatorrhée",
    "Signes évocateurs : diarrhée chronique avec selles graisseuses, volumineuses, mousseuses, nauséabondes (stéatorrhée), amaigrissement malgré un appétit conservé, carences (anémie, ostéomalacie, œdèmes) ; maldigestion : insuffisance pancréatique exocrine, défaut de sels biliaires ; malabsorption : maladie cœliaque, pullulation bactérienne.",
    CDU, saisie=vrai_faux("V Amaigrissement malgré l’appétit | Prise de poids avec anorexie", "V Selles volumineuses et mousseuses | Selles dures et rares", "F Insuffisance pancréatique : malabsorption pariétale | Insuffisance pancréatique : maldigestion")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-251-01", "251-04", "signes", "Amaigrissement", "unique", 7,
    "Score EPA de l’appétit et des ingesta : de 0 à combien ?",
    ["10"],
    ["Portions consommées au repas", "Risque sous 7"],
    "Seuil",
    "Se fait au lit du malade.",
    ("Collège des enseignants de nutrition · Référentiel, item 251 Amaigrissement", "https://www.sfnutrition.org"), saisie=unique("+10", "3", "20", "100")))
C(Carte("v70-251-02", "251-07", "sante-publique", "Amaigrissement", "unique", 7,
    "Amaigrissement du sujet âgé : quelle perte en 1 mois est alarmante ?",
    ["≥ 5 %"],
    ["Ou 10 % en six mois", "Poids antérieur"],
    "Seuil",
    "Critère de dénutrition HAS.",
    ("Collège des enseignants de nutrition · Référentiel, item 251 Amaigrissement", "https://www.sfnutrition.org"), saisie=unique("+≥ 5 %", "≥ 0,5 %", "≥ 1 %", "≥ 20 %")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-251-03", "251-06", "biologie", "Amaigrissement", "unique", 7,
    "Malabsorption étendue : quelle anomalie de la coagulation corrigée par la vitamine K ?",
    ["TP bas, facteur V normal"],
    ["Vitamine liposoluble", "Voie parentérale"],
    "Nutrition",
    "Insuffisance hépatique : V bas.",
    ("CDU-HGE · Malabsorption et maldigestion", "https://www.snfge.org"), saisie=unique("+TP bas, facteur V normal", "TCA isolé allongé", "Plaquettes basses", "Fibrinogène haut")))
C(Carte("v71-251-01", "251-07", "medicaments", "Médicaments qui font maigrir", "unique", 5,
    "Quel antidiabétique oral expose à un amaigrissement et à une acidocétose ?",
    ["Gliflozine"],
    ["Glycosurie", "Mycoses génitales"],
    "Iatrogénie",
    "Les inhibiteurs de SGLT2 font perdre du glucose dans les urines. Acidocétose possible avec glycémie peu élevée.",
    ("Collège des enseignants de nutrition · Référentiel, item 251 Amaigrissement", "https://www.sfnutrition.org"), saisie=unique("+Gliflozine", "Glimépiride", "Sitagliptine", "Repaglinide")))
C(Carte("v71-251-02", "251-05", "signes", "Dermatite herpétiforme", "unique", 7,
    "Amaigrissement et vésicules prurigineuses des coudes et genoux : quelle maladie digestive ?",
    ["Maladie cœliaque"],
    ["Dermatite herpétiforme", "Gluten"],
    "Association",
    "La dermatite herpétiforme est l’expression cutanée de la maladie cœliaque : IgA anti-transglutaminase, dapsone et régime sans gluten.",
    ("CDU-HGE · Malabsorption et maldigestion", "https://www.snfge.org"), saisie=unique("+Maladie cœliaque", "Maladie de Crohn", "Maladie de Whipple", "Gastrite atrophique")))
C(Carte("v71-251-03", "251-05", "maladies", "Maladie de Whipple", "unique", 8,
    "Homme, arthralgies anciennes puis diarrhée et amaigrissement : quelle infection rare ?",
    ["Maladie de Whipple"],
    ["Bactérie intracellulaire", "Macrophages PAS+"],
    "Étiologie",
    "Arthralgies intermittentes précédant de plusieurs années les signes digestifs. PCR, biopsies duodénales PAS+. Traitement long.",
    ("CDU-HGE · Malabsorption et maldigestion", "https://www.snfge.org"), saisie=unique("+Maladie de Whipple", "Giardiose", "Yersiniose", "Tuberculose ganglionnaire")))
C(Carte("v71-251-04", "251-06", "biologie", "Mal digérer, mal coaguler", "unique", 2,
    "Maladie cœliaque étendue avec ecchymoses : quel bilan de coagulation ?",
    ["TP bas, facteur V normal"],
    ["Vitamine liposoluble", "Correction par injection"],
    "Bilan",
    "Les vitamines A, D et E manquent aussi.",
    ("CDU-HGE · Malabsorption et maldigestion", "https://www.snfge.org"), saisie=unique("+TP bas, facteur V normal", "TP normal, TCA très long", "TP bas, fibrinogène nul", "TP normal, plaquettes basses")))
C(Carte("v71-251-05", "251-04", "scores", "Une assiette sur dix", "unique", 2,
    "Combien mangez-vous de 0 à 10 : quel outil est-ce là ?",
    ["Échelle visuelle analogique"],
    ["Seuil d’alerte à sept", "Une minute au lit"],
    "Outil",
    "Une note inférieure à sept fait craindre une dénutrition.",
    ("Collège des enseignants de nutrition · Référentiel, item 251 Amaigrissement", "https://www.sfnutrition.org"), saisie=unique("+Échelle visuelle analogique", "Mini-Cog", "Bilan calorique pesé", "Impédancemétrie")))
C(Carte("v71-251-06", "251-04", "maladies", "Il n’ose plus se mettre à table", "unique", 2,
    "Athérome diffus, 12 kg perdus, repas redoutés : quelle maladie digestive vasculaire ?",
    ["Ischémie mésentérique chronique"],
    ["Souffle abdominal", "Angioscanner"],
    "Maladie",
    "Deux troncs digestifs sur trois sont souvent atteints.",
    ("Collège des enseignants de nutrition · Référentiel, item 251 Amaigrissement", "https://www.sfnutrition.org"), saisie=unique("+Ischémie mésentérique chronique", "Maladie cœliaque", "Ulcère duodénal", "Pancréatite auto-immune")))
C(Carte("v71-251-07", "251-04", "scores", "Jusqu’où va la réglette", "unique", 1,
    "Score d’évaluation de la prise alimentaire : quelle note correspond à des apports complets ?",
    ["10"],
    ["Mange comme d’habitude", "Sous sept : dénutrition probable"],
    "Note",
    "Sept ou moins doit alerter.",
    ("Collège des enseignants de nutrition · Référentiel, item 251 Amaigrissement", "https://www.sfnutrition.org"), saisie=unique("+10", "3", "5", "100")))
C(Carte("v71-251-08", "251-07", "seuils", "La balance mensuelle", "unique", 1,
    "Poids d’un résident d’EHPAD : quelle perte en un mois définit la dénutrition ?",
    ["≥ 5 %"],
    ["Critère phénotypique", "Pesée répétée"],
    "Perte",
    "Un seul critère phénotypique et un étiologique suffisent au diagnostic.",
    ("Collège des enseignants de nutrition · Référentiel, item 251 Amaigrissement", "https://www.sfnutrition.org"), saisie=unique("+≥ 5 %", "≥ 1 %", "≥ 20 %", "≥ 30 %")))
C(Carte("v71-251-09", "251-07", "medicaments", "Le sucre s’en va", "unique", 2,
    "Quelle classe fait perdre du glucose dans les urines, et des kilos ?",
    ["Gliflozine"],
    ["Mycoses génitales", "Cétose à glycémie peu élevée"],
    "Classe",
    "On l’arrête avant une chirurgie ou en cas de jeûne.",
    ("Collège des enseignants de nutrition · Référentiel, item 251 Amaigrissement", "https://www.sfnutrition.org"), saisie=unique("+Gliflozine", "Sulfamide hypoglycémiant", "Glinide", "Gliptine")))
C(Carte("v71-251-10", "251-05", "maladies", "La peau trahit le grêle", "unique", 2,
    "Dermatite herpétiforme et fonte de poids : quelle entéropathie chercher ?",
    ["Maladie cœliaque"],
    ["IgA anti-transglutaminase", "Carence en fer"],
    "Maladie",
    "La dapsone calme les démangeaisons en quelques jours.",
    ("CDU-HGE · Malabsorption et maldigestion", "https://www.snfge.org"), saisie=unique("+Maladie cœliaque", "Maladie de Crohn", "Mucoviscidose", "Lambliase chronique")))
C(Carte("v71-251-11", "251-05", "maladies", "Des articulations puis l’intestin", "unique", 3,
    "Quelle maladie donne des macrophages PAS positifs à la biopsie du duodénum ?",
    ["Maladie de Whipple"],
    ["PCR sur salive et selles", "Antibiotiques prolongés"],
    "Maladie",
    "Une atteinte cardiaque ou neurologique est possible.",
    ("CDU-HGE · Malabsorption et maldigestion", "https://www.snfge.org"), saisie=unique("+Maladie de Whipple", "Maladie de Crohn", "Maladie de Behçet", "Maladie de Waldmann")))
