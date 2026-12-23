"""Item 246 · Gynécomastie."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEEDMM = ("CEEDMM · Référentiel d’endocrinologie, item 246 Gynécomastie", "https://www.sfendocrino.org")

LOT = Lot(items=[246], theme={246: "endo"}, icone={246: "metabolism"}, etiquette={246: "Gynécomastie"})
C = LOT.cartes.append

C(Carte("gyma-definition", "246-01", "signes", "Définition de la gynécomastie", "single", 1,
    "Définition d’une gynécomastie ?",
    ["Hypertrophie de la glande mammaire masculine"],
    ["Tissu glandulaire", "Homme"],
    "Lipomastie à éliminer",
    "Gynécomastie : augmentation de volume de la glande mammaire chez l’homme, uni- ou bilatérale, par prolifération du tissu glandulaire. À distinguer de l’adipomastie (lipomastie), simple surcharge graisseuse sans glande palpable chez l’homme obèse, et du cancer du sein masculin.",
    CEEDMM, saisie=unique("+Hypertrophie mammaire masculine", "Surcharge graisseuse pectorale", "Écoulement mamelonnaire isolé", "Tumeur maligne du sein masculin")))
C(Carte("gyma-mecanisme", "246-02", "mecanismes", "Mécanisme de la gynécomastie", "single", 2,
    "Mécanisme commun des gynécomasties ?",
    ["Déséquilibre œstrogènes / androgènes"],
    ["Rapport œstradiol/testostérone", "Aromatase"],
    "Balance hormonale",
    "Toute gynécomastie résulte d’une augmentation du rapport œstrogènes/androgènes au niveau du tissu mammaire : excès d’œstrogènes (production tumorale, aromatisation périphérique accrue des androgènes : obésité, cirrhose, hyperthyroïdie ; apport exogène), déficit en androgènes (hypogonadisme), résistance aux androgènes, ou médicaments antiandrogènes ou bloquant le récepteur. La SHBG augmentée (cirrhose, hyperthyroïdie) diminue la testostérone libre.",
    CEEDMM, saisie=unique("+Excès œstrogènes / androgènes", "Excès isolé de prolactine", "Excès d’hormone de croissance", "Déficit en cortisol")))
C(Carte("gyma-physio", "246-02", "mecanismes", "Gynécomasties physiologiques", "multi", 2,
    "Périodes de gynécomastie physiologique ?",
    ["Puberté"],
    ["Œstrogènes maternels", "Andropause"],
    "Trois pics",
    "Gynécomasties physiologiques : néonatale (passage des œstrogènes maternels, régresse en quelques semaines), pubertaire (jusqu’à 50-60 % des garçons, 13-14 ans, souvent bilatérale et asymétrique, régressant en 1 à 2 ans), du sujet âgé (baisse de la testostérone, augmentation de la masse grasse et de l’aromatisation, polymédication).",
    CEEDMM, saisie=multiple("+Période néonatale", "+Puberté", "+Sujet âgé", "Âge de 30 ans", "Petite enfance (3-6 ans)")))
C(Carte("gyma-clinique", "246-03", "signes", "Examen clinique d’une gynécomastie", "multi", 2,
    "Signes d’une gynécomastie à la palpation ?",
    ["Disque glandulaire rétro-aréolaire ferme"],
    ["Topographie", "Pincement"],
    "Palpation en pince",
    "Gynécomastie : masse glandulaire ferme, élastique, centrée sous l’aréole, mobile, souvent sensible au début, perçue en pinçant entre pouce et index (alors que l’adipomastie est molle, sans disque palpable). Examen des testicules (volume, nodule tumoral), des caractères sexuels secondaires, signes d’hyperthyroïdie, d’insuffisance hépatocellulaire ou rénale. Signes évocateurs de cancer : masse dure, excentrée, unilatérale, adhérente, rétraction du mamelon, écoulement sanglant, adénopathie axillaire.",
    CEEDMM, saisie=multiple("+Disque rétro-aréolaire ferme", "+Centré sur le mamelon", "+Examen des testicules associé", "Masse dure excentrée adhérente", "Tissu mou sans disque")))
C(Carte("gyma-mammo", "246-04", "imagerie", "Place de la mammographie", "single", 3,
    "Quand demander une mammographie devant une gynécomastie ?",
    ["Suspicion de cancer du sein"],
    ["Unilatérale atypique", "Échographie associée"],
    "Pas systématique",
    "La mammographie (avec échographie) n’est pas systématique ; elle est indiquée en cas de doute diagnostique avec une adipomastie ou de suspicion de cancer du sein masculin : masse unilatérale, dure, excentrée, fixée, rétraction du mamelon, écoulement sanglant, adénopathie, homme âgé, antécédent familial ou mutation BRCA2. Biopsie si image suspecte.",
    CEEDMM, saisie=unique("+Suspicion de cancer du sein", "Chez l’adolescent", "Pas chez l’homme", "Gynécomastie pubertaire")))
C(Carte("gyma-generales", "246-05", "etiologies", "Causes générales de gynécomastie", "multi", 2,
    "Causes générales de gynécomastie ?",
    ["Cirrhose"],
    ["Maladies d’organe", "Renutrition"],
    "Maladies systémiques",
    "Causes générales : cirrhose (aromatisation accrue, SHBG élevée, alcool), insuffisance rénale chronique et dialyse (hypogonadisme), hyperthyroïdie (SHBG et aromatisation augmentées), renutrition après dénutrition (« gynécomastie de renutrition »), obésité (aromatisation par le tissu adipeux). Les médicaments associés à ces maladies (spironolactone dans la cirrhose) aggravent souvent le tableau.",
    CEEDMM, saisie=multiple("+Cirrhose", "+Insuffisance rénale chronique", "+Hyperthyroïdie", "Hypothyroïdie fruste isolée", "Asthme")))
C(Carte("gyma-medicaments", "246-06", "medicaments", "Causes médicamenteuses et toxiques", "multi", 1,
    "Médicaments ou toxiques donnant une gynécomastie ?",
    ["Spironolactone"],
    ["Antiandrogènes", "Cannabis"],
    "Iatrogénie fréquente",
    "Causes médicamenteuses et toxiques (≈ 20-25 % des cas) : spironolactone, antiandrogènes et agonistes de la GnRH (cancer de la prostate), inhibiteurs de la 5α-réductase (finastéride), œstrogènes, hCG, stéroïdes anabolisants (sportifs), kétoconazole, cimétidine, digoxine, neuroleptiques (hyperprolactinémie), certains antirétroviraux, alcool, cannabis, héroïne. L’éplérénone est une alternative à la spironolactone.",
    CEEDMM, saisie=multiple("+Spironolactone", "+Bicalutamide", "+Stéroïdes anabolisants", "Éplérénone", "Paracétamol")))
C(Carte("gyma-bilan", "246-07", "biologie", "Bilan étiologique de gynécomastie", "multi", 3,
    "Bilan hormonal de première intention d’une gynécomastie de l’adulte ?",
    ["Testostérone, œstradiol, LH, FSH"],
    ["Tumeur testiculaire", "Axe hypophysaire"],
    "Après bilan clinique",
    "Après exclusion d’une cause évidente (médicament, puberté), bilan : testostérone totale (± SHBG, testostérone biodisponible), œstradiol, LH, FSH, β-hCG (tumeur testiculaire germinale ou sécrétion ectopique), prolactine, TSH, bilan hépatique et créatinine. Échographie testiculaire si hCG ou œstradiol élevés, ou si nodule palpable. Selon les résultats : scanner surrénalien (œstradiol très élevé avec hCG normale), caryotype (Klinefelter).",
    CEEDMM, saisie=multiple("+Testostérone, œstradiol, LH, FSH", "+β-hCG", "+Prolactine et TSH", "Cortisol libre urinaire", "Dosage de l’IGF-1")))
C(Carte("gyma-endocrino", "246-08", "etiologies", "Causes endocriniennes", "match", 3,
    "Associez chaque cause endocrinienne à son profil hormonal.",
    ["Tumeur à hCG → hCG élevée, LH basse"],
    ["Klinefelter", "Tumeur de Leydig"],
    "Profils",
    "Hypogonadisme primaire (syndrome de Klinefelter 47,XXY, orchite, castration) : testostérone basse, LH et FSH élevées, petits testicules fermes. Hypogonadisme hypogonadotrope : testostérone basse, LH-FSH basses ou normales. Tumeur testiculaire sécrétant de l’hCG (germinale) ou sécrétion ectopique (poumon) : hCG élevée, LH freinée, œstradiol augmenté. Tumeur de Leydig ou de Sertoli : œstradiol élevé, LH basse. Corticosurrénalome féminisant : œstradiol très élevé, tumeur surrénalienne. Résistance aux androgènes : testostérone et LH élevées. Hyperthyroïdie.",
    CEEDMM, saisie=appariement(("Syndrome de Klinefelter", "Testostérone basse, FSH-LH élevées"), ("Tumeur germinale à hCG", "hCG élevée, LH freinée"), ("Tumeur de Leydig", "Œstradiol élevé, hCG normale"), ("Corticosurrénalome féminisant", "Œstrogènes très élevés, masse surrénale"))))
C(Carte("gyma-idiopathique", "246-09", "maladies", "Gynécomastie idiopathique", "single", 3,
    "Gynécomastie de l’adulte sans cause après bilan complet : conduite ?",
    ["Surveillance, chirurgie si persistante"],
    ["Idiopathique", "Fréquente"],
    "Diagnostic d’élimination",
    "La gynécomastie idiopathique (jusqu’à 25 % des cas de l’adulte) est un diagnostic d’élimination, après examen et bilan hormonal normaux : surveillance ; souvent régressive à la phase floride (< 1 an) ; tamoxifène hors AMM discuté si douloureuse et récente ; au-delà d’un an, fibrose et régression improbable : traitement chirurgical (mastectomie sous-cutanée, lipoaspiration) si gêne esthétique ou psychologique.",
    CEEDMM, saisie=unique("+Surveillance, chirurgie si persistante", "Testostérone en première intention", "Mastectomie totale avec curage", "Radiothérapie mammaire")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "gyma-definition": "edn-246-definition",
    "gyma-mecanisme": "edn-246-balance",
    "gyma-clinique": "edn-246-palpation",
    "gyma-mammo": "edn-246-mammographie",
    "gyma-generales": "edn-246-cirrhose",
    "gyma-medicaments": "edn-246-spironolactone",
    "gyma-bilan": "edn-246-testosterone",
    "gyma-endocrino": "edn-246-klinefelter",
    "gyma-idiopathique": "edn-246-idiopathique"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 19) ---
C(Carte("gyma-i-cli1", "246-03", "signes", "Gynécomastie : examen", "multiple", 4,
    "Gynécomastie vraie : signes ?",
    ["Disque glandulaire ferme rétro-aréolaire", "Souvent sensible au début", "Perçue en pinçant entre pouce et index", "Bilatérale le plus souvent"],
    ["Adipomastie", "Testicules"],
    "Gynécomastie",
    "Gynécomastie vraie : disque glandulaire ferme, centré sur le mamelon, perçu en pinçant entre pouce et index, souvent sensible au début, bilatérale le plus souvent, alors que l’adipomastie est molle. Rechercher un nodule tumoral (excentré, dur), examiner les testicules, les caractères sexuels secondaires, des signes d’insuffisance hépatocellulaire.",
    CEEDMM, saisie=multiple("+Disque glandulaire ferme rétro-aréolaire", "+Souvent sensible au début", "+Perçue en pinçant entre pouce et index", "+Bilatérale le plus souvent", "Masse excentrée dure adhérente", "Tissu mou sans disque")))
C(Carte("gyma-i-cli2", "246-03", "signes", "Gynécomastie ou adipomastie", "match", 4,
    "Aspect palpatoire et diagnostic : appariez.",
    ["Appariement"],
    ["Glande", "Homme"],
    "Palpation",
    "Gynécomastie : disque glandulaire ferme centré sur le mamelon. Adipomastie : tissu mou, sans disque, chez le sujet obèse. Cancer du sein : masse dure, excentrée, adhérente, unilatérale, rétraction du mamelon.",
    CEEDMM, saisie=appariement(("Disque ferme centré", "Gynécomastie"), ("Tissu mou sans disque", "Adipomastie"), ("Masse dure excentrée", "Cancer du sein"))))
C(Carte("gyma-i-cli3", "246-03", "signes", "Gynécomastie : examen général", "multiple", 4,
    "Gynécomastie : examen général ?",
    ["Palpation testiculaire", "Caractères sexuels secondaires", "Signes d’insuffisance hépatocellulaire", "Signes d’hyperthyroïdie"],
    ["Cause", "Tumeur"],
    "Examen",
    "Devant une gynécomastie : palpation des testicules (tumeur), caractères sexuels secondaires (hypogonadisme), signes d’insuffisance hépatocellulaire, d’hyperthyroïdie, d’insuffisance rénale, médicaments.",
    CEEDMM, saisie=multiple("+Palpation testiculaire", "+Caractères sexuels secondaires", "+Signes d’insuffisance hépatocellulaire", "+Signes d’hyperthyroïdie", "Fond d’œil", "Réflexes ostéotendineux")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("gyma-l-def1", "246-01", "maladies", "Gynécomastie et diagnostics différentiels", "match", 3,
    "Situation et diagnostic : appariez.",
    ["Appariement"],
    ["Homme", "Sein"],
    "Distinctions",
    "Gynécomastie : augmentation de volume de la glande mammaire chez l’homme par prolifération du tissu glandulaire (disque ferme rétro-aréolaire). À distinguer de l’adipomastie (simple surcharge graisseuse sans glande palpable chez l’homme obèse) et du cancer du sein masculin (masse dure, excentrée, adhérente).",
    CEEDMM, saisie=appariement(("Gynécomastie", "Glande palpable rétro-aréolaire"), ("Adipomastie", "Surcharge graisseuse sans glande"), ("Cancer du sein masculin", "Masse dure excentrée"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("gyma-a-med1", "246-06", "medicaments", "Gynécomastie médicamenteuse", "multiple", 3,
    "Gynécomastie : médicaments en cause ?",
    ["Spironolactone", "Agonistes de la GnRH", "Inhibiteurs de la 5α-réductase"],
    ["Iatrogénie", "Prostate"],
    "Causes",
    "Les causes médicamenteuses représentent ≈ 20-25 % des cas : spironolactone (l’éplérénone est une alternative), anti-androgènes et agonistes de la GnRH (cancer de la prostate), inhibiteurs de la 5α-réductase, œstrogènes, kétoconazole, cannabis, alcool.",
    CEEDMM, saisie=multiple("+Spironolactone", "+Agonistes de la GnRH", "+Inhibiteurs de la 5α-réductase", "Paracétamol", "Amoxicilline")))
C(Carte("gyma-a-med2", "246-06", "medicaments", "Alternative à la spironolactone", "unique", 3,
    "Gynécomastie sous spironolactone : alternative ?",
    ["Éplérénone"],
    ["Antialdostérone", "Sélectif"],
    "Alternative",
    "L’éplérénone, antagoniste plus sélectif du récepteur minéralocorticoïde, entraîne beaucoup moins de gynécomastie que la spironolactone.",
    CEEDMM, saisie=unique("+Éplérénone", "Furosémide", "Amiloride", "Hydrochlorothiazide")))
C(Carte("gyma-a-med3", "246-06", "sante-publique", "Part médicamenteuse", "unique", 3,
    "Gynécomastie de l’adulte : part des causes médicamenteuses ?",
    ["Environ 20-25 %"],
    ["Iatrogénie", "Fréquence"],
    "Épidémiologie",
    "Les médicaments expliquent environ 20 à 25 % des gynécomasties de l’adulte.",
    CEEDMM, saisie=unique("+Environ 20-25 %", "Moins de 1 %", "Environ 80 %", "Environ 50 %")))
C(Carte("gyma-a-gen1", "246-05", "etiologies", "Gynécomastie : causes générales", "match", 3,
    "Maladie et mécanisme de la gynécomastie : appariez.",
    ["Appariement"],
    ["Œstrogènes", "Androgènes"],
    "Causes générales",
    "Cirrhose : aromatisation accrue et SHBG élevée. Insuffisance rénale chronique : hypogonadisme. Obésité : aromatisation par le tissu adipeux. Renutrition après dénutrition : réactivation de l’axe gonadotrope. Hyperthyroïdie : SHBG élevée. Les médicaments associés à ces maladies participent.",
    CEEDMM, saisie=appariement(("Cirrhose", "Aromatisation accrue"), ("Obésité", "Aromatisation par le tissu adipeux"), ("Renutrition", "Réactivation gonadotrope"), ("Hyperthyroïdie", "SHBG élevée"))))
C(Carte("gyma-a-gen2", "246-05", "etiologies", "Gynécomastie et cirrhose", "truefalse", 3,
    "Gynécomastie des maladies générales : vrai ou faux ?",
    ["Évaluer"],
    ["Foie", "Rein"],
    "Causes générales",
    "La cirrhose augmente l’aromatisation des androgènes en œstrogènes et la SHBG ; l’insuffisance rénale chronique entraîne un hypogonadisme ; les médicaments associés (spironolactone) contribuent.",
    CEEDMM, saisie=vrai_faux("V Aromatisation accrue dans la cirrhose | Aromatisation diminuée dans la cirrhose", "V Hypogonadisme dans l’insuffisance rénale | Hyperandrogénie dans l’insuffisance rénale", "V Médicaments associés contributifs | Médicaments associés neutres")))
C(Carte("gyma-a-idi1", "246-09", "maladies", "Gynécomastie idiopathique", "truefalse", 3,
    "Gynécomastie idiopathique : vrai ou faux ?",
    ["Évaluer"],
    ["Élimination", "Bilan"],
    "Idiopathique",
    "La gynécomastie idiopathique, jusqu’à 25 % des cas de l’adulte, est un diagnostic d’élimination, avec examen clinique et bilan hormonal normaux ; souvent régressive à la phase floride ; tamoxifène hors AMM discuté si douloureuse, chirurgie si ancienne.",
    CEEDMM, saisie=vrai_faux("V Diagnostic d’élimination | Diagnostic posé d’emblée", "V Bilan hormonal normal | Bilan hormonal anormal", "V Tamoxifène hors AMM si douloureuse | Testostérone de première intention")))
C(Carte("gyma-a-idi2", "246-09", "prises-en-charge", "Traitement de la gynécomastie", "unique", 3,
    "Gynécomastie idiopathique récente et douloureuse : traitement discuté ?",
    ["Tamoxifène hors AMM"],
    ["Floride", "Douleur"],
    "Traitement",
    "En phase floride douloureuse, le tamoxifène hors AMM peut être discuté ; une gynécomastie ancienne fibreuse relève de la chirurgie.",
    CEEDMM, saisie=unique("+Tamoxifène hors AMM", "Testostérone", "Corticoïdes", "Radiothérapie")))
C(Carte("gyma-a-mam1", "246-04", "imagerie", "Mammographie et gynécomastie", "multiple", 3,
    "Gynécomastie : signes justifiant une mammographie ?",
    ["Masse unilatérale dure", "Rétraction du mamelon", "Écoulement sanglant"],
    ["Cancer", "Homme"],
    "Imagerie",
    "La mammographie (avec échographie) est indiquée en cas de doute diagnostique avec une adipomastie ou de suspicion de cancer : masse unilatérale, dure, excentrée, rétraction du mamelon, écoulement sanglant, adénopathie, antécédent familial (BRCA2). Biopsie si image suspecte.",
    CEEDMM, saisie=multiple("+Masse unilatérale dure", "+Rétraction du mamelon", "+Écoulement sanglant", "Gonflement bilatéral pubertaire", "Prise de poids récente")))
C(Carte("gyma-a-mam2", "246-04", "imagerie", "Adipomastie", "unique", 3,
    "Doute entre gynécomastie et adipomastie : examen ?",
    ["Mammographie ou échographie"],
    ["Graisse", "Glande"],
    "Imagerie",
    "La mammographie ou l’échographie distingue la gynécomastie (tissu glandulaire rétroaréolaire) de l’adipomastie (graisse) en cas de doute clinique.",
    CEEDMM, saisie=unique("+Mammographie ou échographie", "Scanner thoracique", "Scintigraphie", "IRM cérébrale")))
C(Carte("gyma-a-exp1", "246-07", "biologie", "Bilan étiologique de gynécomastie", "match", 3,
    "Résultat et orientation : appariez.",
    ["Appariement"],
    ["Hormones", "Cause"],
    "Bilan",
    "Après exclusion d’une cause évidente : testostérone, œstradiol, LH, FSH, hCG, TSH, bilan hépatique et rénal. hCG élevée : tumeur testiculaire germinale ou sécrétion ectopique, d’où une échographie testiculaire si hCG élevée. Œstradiol très élevé avec hCG normale : tumeur testiculaire à cellules de Leydig ou surrénalienne.",
    CEEDMM, saisie=appariement(("hCG élevée", "Tumeur germinale"), ("Œstradiol très élevé, hCG normale", "Tumeur de Leydig ou surrénale"), ("TSH basse", "Hyperthyroïdie"))))

# --- couverture 2026-12 (vague 22) ---
C(Carte("gyma-c-phy1", "246-02", "mecanismes", "Mécanismes de gynécomastie", "truefalse", 3,
    "Physiopathologie de la gynécomastie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Hormones", "Sein"],
    "Mécanisme",
    "Toute gynécomastie résulte d’une augmentation du rapport œstrogènes/androgènes au niveau du tissu mammaire : excès d’œstrogènes (aromatisation périphérique accrue des androgènes, obésité), déficit en androgènes, ou hausse de la SHBG qui diminue la testostérone libre.",
    CEEDMM, saisie=vrai_faux("V Rapport œstrogènes/androgènes augmenté | Rapport œstrogènes/androgènes diminué", "V Aromatisation accrue favorisante | Aromatisation accrue protectrice", "V SHBG élevée : testostérone libre basse | SHBG élevée : testostérone libre haute")))
C(Carte("gyma-c-phy2", "246-02", "maladies", "Gynécomasties physiologiques", "match", 3,
    "Âge et gynécomastie physiologique : appariez.",
    ["Appariement"],
    ["Âge", "Hormones"],
    "Physiologie",
    "Nouveau-né : passage des œstrogènes maternels, régresse en quelques semaines. Puberté : jusqu’à 50-60 % des garçons, régression en 1 à 2 ans. Sujet âgé : baisse de la testostérone et aromatisation.",
    CEEDMM, saisie=appariement(("Nouveau-né", "Œstrogènes maternels"), ("Puberté", "Jusqu’à 60 % des garçons"), ("Sujet âgé", "Baisse de la testostérone"))))
C(Carte("gyma-c-eti1", "246-08", "etiologies", "Causes endocriniennes de gynécomastie", "match", 4,
    "Cause endocrinienne et indice : appariez.",
    ["Appariement"],
    ["Puberté", "Hormones"],
    "Étiologies",
    "Hypogonadisme primaire (Klinefelter : petits testicules fermes, LH élevée). Hypogonadisme hypogonadotrope (LH basse). Tumeur testiculaire sécrétant de l’hCG ou sécrétion ectopique d’hCG. Résistance aux androgènes. Hyperthyroïdie.",
    CEEDMM, saisie=appariement(("Klinefelter", "Petits testicules fermes"), ("Tumeur germinale", "hCG élevée"), ("Hypogonadisme hypogonadotrope", "LH basse"))))
C(Carte("gyma-c-eti2", "246-08", "biologie", "hCG et gynécomastie", "unique", 3,
    "Gynécomastie de l’homme jeune, hCG élevée : diagnostic à évoquer ?",
    ["Tumeur testiculaire"],
    ["Germinale", "Testicule"],
    "Orientation",
    "Une tumeur testiculaire sécrétant de l’hCG (ou une sécrétion ectopique) stimule l’aromatase : échographie testiculaire.",
    CEEDMM, saisie=unique("+Tumeur testiculaire", "Klinefelter", "Hyperthyroïdie", "Cirrhose")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("gyma-e3-def1", "246-01", "maladies", "Gynécomastie : adipomastie", "unique", 2,
    "Augmentation mammaire masculine graisseuse sans glande : nom ?",
    ["Adipomastie"],
    ["Sein", "Homme"],
    "Définition",
    "Gynécomastie : hypertrophie bénigne de la glande mammaire chez l’homme, uni- ou bilatérale, à distinguer de l’adipomastie (lipomastie : tissu adipeux sans glande, obésité) et du cancer du sein (masse dure, excentrée, unilatérale, adhérente) ; physiologique chez le nouveau-né, à la puberté et chez le sujet âgé.",
    CEEDMM, saisie=unique("+Adipomastie", "Galactorrhée", "Mastose fibrokystique", "Hypertrophie glandulaire pubertaire")))
C(Carte("gyma-e3-tox1", "246-06", "etiologies", "Gynécomastie : toxiques", "multiple", 2,
    "Gynécomastie : toxiques en cause ?",
    ["Alcool", "Cannabis", "Stéroïdes anabolisants"],
    ["Sein", "Toxique"],
    "Toxiques",
    "Causes médicamenteuses et toxiques de gynécomastie : spironolactone (alternative : éplérénone), antiandrogènes et agonistes de la LH-RH, œstrogènes, kétoconazole, digoxine, IPP, neuroleptiques ; toxiques : alcool, cannabis, stéroïdes anabolisants, héroïne ; environ 20-25 % des gynécomasties de l’adulte.",
    CEEDMM, saisie=multiple("+Alcool", "+Cannabis", "+Stéroïdes anabolisants", "Caféine", "Thé")))
C(Carte("gyma-e3-mam1", "246-04", "imagerie", "Gynécomastie : imagerie", "truefalse", 2,
    "Mammographie devant une gynécomastie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sein", "Imagerie"],
    "Mammographie",
    "Gynécomastie : diagnostic clinique ; mammographie (± échographie) en cas de doute avec une adipomastie ou de suspicion de cancer (masse unilatérale, dure, excentrée, adhérente, écoulement sanglant, adénopathie) ; biopsie si image suspecte ; pas de mammographie systématique devant une gynécomastie bilatérale typique.",
    CEEDMM, saisie=vrai_faux("V Indiquée si masse dure excentrée | Inutile si masse dure excentrée", "V Utile si doute avec une adipomastie | Inutile si doute avec une adipomastie", "F Indiquée d’emblée si bilatérale typique | Non indiquée si bilatérale typique")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-246-01", "246-01", "etiologies", "Gynécomastie", "unique", 7,
    "Gynécomastie du garçon de 14 ans : quelle évolution ?",
    ["Régression en 1 à 2 ans"],
    ["Deux tiers des adolescents", "Palper les testicules"],
    "Étiologie",
    "Avis si > 2 ans ou > 4 cm.",
    ("CEEDMM · Référentiel d’endocrinologie, item 246 Gynécomastie", "https://www.sfendocrino.org"), saisie=unique("+Régression en 1 à 2 ans", "Cancer", "Persistance constante", "Chirurgie inévitable")))
C(Carte("v70-246-02", "246-05", "etiologies", "Gynécomastie", "unique", 7,
    "Cirrhose : pourquoi une gynécomastie ?",
    ["Excès relatif d’œstrogènes"],
    ["Aromatisation périphérique", "Angiomes stellaires"],
    "Étiologie",
    "Spironolactone en plus.",
    ("CEEDMM · Référentiel d’endocrinologie, item 246 Gynécomastie", "https://www.sfendocrino.org"), saisie=unique("+Excès relatif d’œstrogènes", "Excès de prolactine", "Manque d’insuline", "Déficit en vitamine D")))
C(Carte("v70-246-03", "246-06", "medicaments", "Gynécomastie", "unique", 7,
    "Traitement anti-reflux ou anti-ulcéreux ancien et gynécomastie : lequel ?",
    ["Cimétidine"],
    ["Anti-H2 antiandrogène", "Rarement utilisée"],
    "Repère",
    "IPP : cas rares.",
    ("CEEDMM · Référentiel d’endocrinologie, item 246 Gynécomastie", "https://www.sfendocrino.org"), saisie=unique("+Cimétidine", "Oméprazole", "Sucralfate", "Alginate")))
C(Carte("v71-246-01", "246-06", "medicaments", "Finastéride et sein", "unique", 5,
    "Homme traité pour une hypertrophie bénigne de prostate, gynécomastie : quel médicament en cause ?",
    ["Finastéride"],
    ["5-alpha-réductase", "Testostérone"],
    "Médicament",
    "Les inhibiteurs de la 5-alpha-réductase bloquent la conversion en DHT ; plus de testostérone est aromatisée en œstradiol.",
    ("CEEDMM · Référentiel d’endocrinologie, item 246 Gynécomastie", "https://www.sfendocrino.org"), saisie=unique("+Finastéride", "Tamsulosine", "Tadalafil", "Oxybutynine")))
C(Carte("v71-246-02", "246-03", "seuils", "Taille d’une gynécomastie", "unique", 7,
    "Gynécomastie : quel diamètre glandulaire minimal à la palpation ?",
    ["2 cm"],
    ["Disque rétro-aréolaire", "Pince entre deux doigts"],
    "Mesure",
    "On parle de gynécomastie dès 2 cm de tissu glandulaire ; moins de 2 cm est banal chez l’homme adulte.",
    ("CEEDMM · Référentiel d’endocrinologie, item 246 Gynécomastie", "https://www.sfendocrino.org"), saisie=unique("+2 cm", "5 mm", "8 cm", "10 cm")))
C(Carte("v71-246-03", "246-05", "mecanismes", "Angiomes et paumes rouges", "unique", 2,
    "Angiomes stellaires et paumes rouges du cirrhotique : quel déséquilibre hormonal ?",
    ["Excès relatif d’œstrogènes"],
    ["Clairance diminuée du foie", "Testostérone basse"],
    "Déséquilibre",
    "Le foie malade épure mal ces hormones.",
    ("CEEDMM · Référentiel d’endocrinologie, item 246 Gynécomastie", "https://www.sfendocrino.org"), saisie=unique("+Excès relatif d’œstrogènes", "Manque d’insuline", "Hypersécrétion d’hormone de croissance", "Excès de cortisol")))
