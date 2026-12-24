"""Item 49 · Puberté normale et pathologique."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNPU = ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 49 Puberté normale et pathologique", "https://www.cnpu.fr")
SFEDP = ("SFEDP · Société française d’endocrinologie et diabétologie pédiatrique, puberté précoce centrale (PNDS 2023)", "https://www.sfedp.org")

LOT = Lot(items=[49], theme={49: "ped"}, icone={49: "growth"}, etiquette={49: "Puberté"})
C = LOT.cartes.append

C(Carte("pub-normal", "49-01", "seuils", "Âges normaux de la puberté", "truefalse", 1,
    "Développement pubertaire normal : vrai ou faux ?",
    ["Fille 8-13 ans, garçon 9-14 ans"],
    ["Premier signe", "Ménarche"],
    "Développement pubertaire normal",
    "Fille : premier signe, le développement des seins (thélarche), entre 8 et 13 ans (âge moyen environ 10,5-11 ans), puis pilosité pubienne, ménarche environ 2 ans après le début (âge moyen 12,5-13 ans). Garçon : premier signe, l’augmentation du volume testiculaire (≥ 4 mL ou longueur ≥ 25 mm), entre 9 et 14 ans (âge moyen environ 11,5-12 ans), puis pilosité pubienne, augmentation de la verge, mue de la voix, pilosité axillaire et faciale. La puberté dure 3 à 5 ans.",
    CNPU, saisie=vrai_faux("V Le premier signe chez la fille est le développement mammaire | Le premier signe chez la fille est la ménarche", "V Le premier signe chez le garçon est l’augmentation du volume testiculaire | Le premier signe chez le garçon est la mue de la voix", "V La ménarche survient environ 2 ans après le début de la puberté | La ménarche précède le développement mammaire", "F La pilosité pubienne est le premier signe chez le garçon", "F La ménarche marque le début de la puberté")))
C(Carte("pub-definitions", "49-02", "signes", "Pubarche, thélarche, ménarche", "match", 1,
    "Associez chaque terme à sa définition.",
    ["Thélarche → début du développement mammaire"],
    ["Seins", "Règles"],
    "Définitions",
    "Thélarche : début du développement des glandes mammaires (stade S2). Pubarche : apparition de la pilosité pubienne (stade P2). Ménarche : premières règles. Adrénarche : activation de la sécrétion des androgènes surrénaliens (DHEA), indépendante de l’axe gonadotrope, contribuant à la pilosité pubienne et axillaire. Gonadarche : activation de l’axe hypothalamo-hypophyso-gonadique.",
    CNPU, saisie=appariement(("Thélarche", "Début du développement mammaire"), ("Pubarche", "Apparition de la pilosité pubienne"), ("Ménarche", "Premières règles"), ("Adrénarche", "Activation des androgènes surrénaliens"))))
C(Carte("pub-croissance", "49-03", "seuils", "Gain de taille pubertaire", "single", 3,
    "Gain de taille moyen pendant la puberté ?",
    ["Environ 20 à 25 cm"],
    ["Garçon", "Fille"],
    "Croissance pubertaire",
    "La croissance pubertaire apporte en moyenne environ 20 à 25 cm (un peu plus chez le garçon, environ 25-28 cm, que chez la fille, environ 20-23 cm), avec un pic de vitesse de croissance d’environ 8 cm/an chez la fille et 9-10 cm/an chez le garçon. La puberté plus tardive du garçon (2 ans de croissance prépubertaire en plus) et son pic plus élevé expliquent l’écart de taille adulte d’environ 13 cm entre hommes et femmes.",
    CNPU, saisie=unique("+Environ 20 à 25 cm", "Environ 5 cm", "Environ 50 cm", "Environ 10 cm")))
C(Carte("pub-tanner", "49-04", "scores", "Stades de Tanner", "single", 2,
    "Fille avec bourgeon mammaire palpable et aréole élargie : stade de Tanner ?",
    ["S2"],
    ["Bourgeon", "Cinq stades"],
    "Stades de Tanner",
    "La classification de Tanner décrit le développement pubertaire en 5 stades (1 = prépubère, 5 = adulte), pour les seins (S), la pilosité pubienne (P) et les organes génitaux masculins (G). S2 : bourgeon mammaire, élargissement de l’aréole (début de la puberté). S3 : sein et aréole dépassent l’aréole. S4 : saillie de l’aréole et du mamelon. S5 : sein adulte. G2 : volume testiculaire ≥ 4 mL, peau scrotale plus fine. P2 : quelques poils pubiens. Les stades se notent séparément.",
    CNPU, saisie=unique("+S2", "S1", "S4", "S5")))
C(Carte("pub-pic", "49-05", "seuils", "Pic de croissance pubertaire", "sort", 3,
    "Classez chaque caractéristique : pic de croissance de la fille ou du garçon ?",
    ["Vers 12 ans, en début de puberté → fille"],
    ["Précoce", "Tardif"],
    "Pic de croissance",
    "Fille : pic de vitesse de croissance précoce dans la puberté (stade S2-S3), vers 11-12 ans, environ 8 cm/an ; la croissance ralentit après la ménarche (gain résiduel d’environ 5-7 cm). Garçon : pic plus tardif dans la puberté (stade G3-G4), vers 13-14 ans, environ 9-10 cm/an. Âge osseux au début de la puberté : environ 11 ans chez la fille et 13 ans chez le garçon (apparition du sésamoïde du pouce). La croissance s’arrête avec la soudure des cartilages de conjugaison (estrogènes).",
    CNPU, saisie=tri("Fille", "Garçon",
        a=["Pic vers 11-12 ans", "Pic dès le stade S2-S3", "Âge osseux d’environ 11 ans au début"],
        b=["Pic vers 13-14 ans", "Pic au stade G3-G4", "Âge osseux d’environ 13 ans au début"])))
C(Carte("pub-mecanismes", "49-06", "mecanismes", "Mécanismes de la puberté", "order", 2,
    "Classez les étapes de l’activation de l’axe gonadotrope à la puberté.",
    ["Kisspeptine, GnRH pulsatile, LH-FSH, stéroïdes sexuels"],
    ["Pulsatilité", "Hypothalamus"],
    "Mécanismes physiologiques",
    "La puberté résulte de la réactivation de l’axe gonadotrope, freiné pendant l’enfance (après la « mini-puberté » néonatale) : levée des freins centraux et stimulation par la kisspeptine des neurones à GnRH, sécrétion pulsatile de GnRH (d’abord nocturne), sécrétion hypophysaire de LH et FSH, puis sécrétion gonadique d’estradiol (ovaire) ou de testostérone (testicule, cellules de Leydig), responsables des caractères sexuels secondaires et de l’accélération de la croissance (avec la GH). L’adrénarche est indépendante de cet axe.",
    CNPU, saisie=ordre("Stimulation par la kisspeptine", "Sécrétion pulsatile de GnRH", "Sécrétion de LH et FSH", "Sécrétion d’estradiol ou de testostérone")))
C(Carte("pub-facteurs", "49-07", "etiologies", "Facteurs influençant l’âge de la puberté", "single", 2,
    "Quels sont les deux grands facteurs influençant l’âge de la puberté ?",
    ["Génétique et environnement"],
    ["Hérédité", "Nutrition"],
    "Inné et acquis",
    "L’âge de début de la puberté dépend de facteurs génétiques (environ 50 à 80 % de la variance : âge pubertaire des parents, origine ethnique, gènes comme MKRN3 ou KISS1) et environnementaux (état nutritionnel et masse grasse via la leptine, activité physique, maladies chroniques, stress, perturbateurs endocriniens, conditions de vie).",
    CNPU, saisie=unique("+Génétique et environnement", "Sexe et groupe sanguin", "Taille de naissance et rang dans la fratrie", "Saison de naissance et latitude")))
C(Carte("pub-exemples", "49-08", "etiologies", "Exemples d’influence génétique et environnementale", "sort", 3,
    "Classez chaque facteur : avance ou retarde la puberté ?",
    ["Obésité chez la fille → avance"],
    ["Masse grasse", "Dénutrition"],
    "Exemples",
    "Facteurs avançant la puberté : obésité chez la fille, antécédents familiaux de puberté précoce (mutation MKRN3), adoption internationale (enfant ayant connu une carence puis une amélioration nutritionnelle brutale), certains perturbateurs endocriniens. Facteurs retardant : antécédent familial de puberté tardive (retard simple), dénutrition et anorexie mentale, sport intensif (gymnastes, danseuses), maladies chroniques (maladie cœliaque, Crohn, insuffisance rénale), carences affectives graves. L’avancée séculaire de l’âge de la ménarche reflète l’amélioration des conditions de vie.",
    CNPU, saisie=tri("Avance la puberté", "Retarde la puberté",
        a=["Obésité chez la fille", "Adoption internationale", "Mutation familiale de MKRN3"],
        b=["Anorexie mentale", "Gymnastique intensive", "Maladie de Crohn"])))
C(Carte("pub-precoce-def", "49-09", "seuils", "Puberté précoce et avancée", "sort", 1,
    "Classez chaque situation : puberté précoce ou non ?",
    ["Seins à 7 ans → puberté précoce"],
    ["8 ans", "9 ans"],
    "Définitions",
    "Puberté précoce : apparition des caractères sexuels secondaires avant 8 ans chez la fille et avant 9 ans chez le garçon. Puberté avancée : début entre 8 et 10 ans chez la fille, entre 9 et 11 ans chez le garçon (variante de la normale, à surveiller). Une puberté précoce impose un bilan, car elle expose à une petite taille adulte (soudure prématurée des cartilages), à des difficultés psychologiques et peut révéler une lésion organique.",
    SFEDP, saisie=tri("Puberté précoce", "Puberté avancée ou normale",
        a=["Fille avec seins S2 à 7 ans", "Garçon avec testicules de 6 mL à 8 ans"],
        b=["Fille avec seins S2 à 9 ans", "Garçon débutant sa puberté à 12 ans"])))
C(Carte("pub-precoce-clinique", "49-10", "signes", "Clinique d’une puberté précoce", "multi", 1,
    "Quels éléments recueillir devant une suspicion de puberté précoce ?",
    ["Stades de Tanner, vitesse de croissance, signes neurologiques"],
    ["Courbe", "Neurologique"],
    "Interrogatoire et examen",
    "Interrogatoire : âge d’apparition et progression des signes, antécédents familiaux, céphalées, troubles visuels, antécédents neurologiques ou d’irradiation cérébrale, exposition à des estrogènes ou androgènes exogènes (gels, crèmes), pertes vaginales, saignements. Examen : stades de Tanner, courbe de croissance (accélération de la vitesse de croissance), taches café au lait (McCune-Albright, neurofibromatose de type 1), acné, odeur, examen des testicules (volume, asymétrie : tumeur), examen neurologique avec champ visuel et fond d’œil.",
    SFEDP, saisie=multiple("+Stades de Tanner", "+Accélération de la vitesse de croissance", "+Céphalées et troubles visuels", "+Taches café au lait", "Mesure du périmètre crânien isolée", "Mesure de la pression intraoculaire")))
C(Carte("pub-courbe", "49-11", "signes", "Interpréter une courbe de croissance", "single", 2,
    "Fille de {5-7} ans, courbe staturale franchissant deux couloirs vers le haut : interprétation ?",
    ["Accélération de croissance, puberté précoce"],
    ["Couloir", "Pente de la courbe"],
    "Interpréter une courbe",
    "Une courbe de croissance s’interprète en taille (position en DS par rapport à la moyenne et par rapport à la taille cible parentale), en vitesse (changement de couloir) et en corpulence (IMC). Une accélération de la vitesse de croissance avec franchissement de couloirs vers le haut, chez un enfant prépubère, évoque une puberté précoce (ou un excès d’hormones sexuelles) ; une cassure ou un ralentissement évoque une pathologie endocrinienne (hypothyroïdie, déficit en GH), chronique ou un retard pubertaire. Toujours reporter l’âge osseux.",
    CNPU, saisie=unique("+Accélération de la croissance", "Croissance normale", "Cassure de la courbe", "Petite taille familiale")))
C(Carte("pub-epidemio", "49-12", "sante-publique", "Épidémiologie de la puberté précoce", "truefalse", 3,
    "Épidémiologie de la puberté précoce : vrai ou faux ?",
    ["Fille ≫ garçon ; garçon souvent organique"],
    ["Sex-ratio", "Organique"],
    "Épidémiologie",
    "La puberté précoce centrale est environ 10 fois plus fréquente chez la fille que chez le garçon. Chez la fille, elle est le plus souvent idiopathique (environ 80-90 %), surtout après 6 ans. Chez le garçon, une cause organique (tumeur ou lésion cérébrale) est beaucoup plus fréquente : l’IRM est systématique. L’incidence augmente, en lien possible avec l’obésité et les perturbateurs endocriniens.",
    SFEDP, saisie=vrai_faux("V Elle est beaucoup plus fréquente chez la fille", "V Elle est le plus souvent idiopathique chez la fille | Elle est le plus souvent tumorale chez la fille", "V Une cause organique est plus fréquente chez le garçon | Une cause organique est plus fréquente chez la fille", "F Elle est plus fréquente chez le garçon", "F L’IRM est inutile chez le garçon | L’IRM est indiquée chez le garçon")))
C(Carte("pub-cadres", "49-13", "etiologies", "Cadres étiologiques des pubertés précoces", "sort", 2,
    "Classez chaque cause : puberté précoce centrale ou périphérique ?",
    ["Hamartome hypothalamique → centrale"],
    ["Gonadotrophines", "LHRH"],
    "Grands cadres étiologiques",
    "Puberté précoce centrale (gonadotrophine-dépendante, activation prématurée de l’axe hypothalamo-hypophysaire) : idiopathique, lésions du SNC (hamartome hypothalamique, gliome du chiasma dans la NF1, hydrocéphalie, séquelles d’irradiation ou de méningite). Puberté précoce périphérique (gonadotrophine-indépendante, sécrétion autonome de stéroïdes) : origine ovarienne (kyste fonctionnel, tumeur de la granulosa, syndrome de McCune-Albright), testiculaire (tumeur à cellules de Leydig, testotoxicose, tumeur sécrétant de l’hCG), surrénalienne (hyperplasie congénitale des surrénales, corticosurrénalome), ou exogène (gels ou crèmes hormonaux).",
    SFEDP, saisie=tri("Centrale", "Périphérique",
        a=["Hamartome hypothalamique", "Gliome du chiasma dans la NF1", "Forme idiopathique de la fille"],
        b=["Hyperplasie congénitale des surrénales", "Tumeur de la granulosa", "Gel de testostérone du père"])))
C(Carte("pub-etiologies", "49-14", "etiologies", "Étiologies précises des pubertés précoces", "match", 3,
    "Associez chaque tableau de puberté précoce à son étiologie.",
    ["Taches café au lait géographiques → McCune-Albright"],
    ["Café au lait", "Virilisation"],
    "Étiologies précises",
    "McCune-Albright : taches café au lait à bords irréguliers (« côte du Maine »), dysplasie fibreuse des os, puberté précoce périphérique par kystes ovariens autonomes (mutation activatrice de GNAS). Hyperplasie congénitale des surrénales (déficit en 21-hydroxylase) : pubarche et virilisation, 17-OH-progestérone élevée, âge osseux avancé, LH basse. Tumeur de Leydig : testicule unique augmenté de volume. Hamartome hypothalamique : puberté précoce centrale très précoce, crises gélastiques (épilepsie de rire). NF1 : gliome des voies optiques.",
    SFEDP, saisie=appariement(("Taches café au lait géographiques et dysplasie osseuse", "Syndrome de McCune-Albright"), ("Pubarche, clitoromégalie, 17-OH-progestérone élevée", "Hyperplasie congénitale des surrénales"), ("Un seul testicule augmenté de volume", "Tumeur à cellules de Leydig"), ("Crises de rire et puberté avant 4 ans", "Hamartome hypothalamique"))))
C(Carte("pub-bilan-precoce", "49-15", "biologie", "Bilan d’une puberté précoce", "multi", 2,
    "Quels examens prescrire devant une puberté précoce avérée ?",
    ["Âge osseux, test LHRH, stéroïdes sexuels, échographie"],
    ["Origine centrale ou périphérique", "Âge osseux"],
    "Bilan biologique",
    "Bilan : âge osseux (radiographie de la main et du poignet gauches), dosage de l’estradiol (fille) ou de la testostérone (garçon), test de stimulation à la LHRH (pic de LH > 5 UI/L et prédominant sur la FSH : origine centrale ; réponse plate : origine périphérique), LH basale (élevée : centrale), échographie pelvienne (fille). Selon l’orientation : 17-OH-progestérone et DHEA-S (surrénale), β-hCG et AFP (garçon), IRM hypothalamo-hypophysaire si origine centrale. Traitement de la forme centrale évolutive : analogues de la GnRH.",
    SFEDP, saisie=multiple("+Radiographie de la main et du poignet gauches", "+Test de stimulation à la LHRH", "+Estradiol ou testostérone", "+Échographie pelvienne chez la fille", "Dosage de la GH", "Dosage de l’insuline")))
C(Carte("pub-retard-def", "49-16", "seuils", "Définition du retard pubertaire", "sort", 1,
    "Classez chaque situation : retard pubertaire ou non ?",
    ["Fille sans seins à 13 ans → retard"],
    ["13 ans", "14 ans"],
    "Définition du retard pubertaire",
    "Retard pubertaire : absence de développement mammaire à 13 ans chez la fille, absence d’augmentation du volume testiculaire (< 4 mL) à 14 ans chez le garçon. On parle aussi de retard en cas d’arrêt de la progression pubertaire (par exemple absence de ménarche plus de 4 ans après le début du développement mammaire, aménorrhée primaire à 15 ans).",
    CNPU, saisie=tri("Retard pubertaire", "Pas de retard",
        a=["Fille de 13 ans sans développement mammaire", "Garçon de 14 ans avec testicules de 2 mL"],
        b=["Fille de 15 ans réglée avec seins S5", "Garçon de 12 ans avec testicules de 3 mL"])))
C(Carte("pub-retard-clinique", "49-17", "signes", "Clinique d’un retard pubertaire", "multi", 2,
    "Quels éléments orientent vers un retard pubertaire simple ?",
    ["Antécédents familiaux, petite taille harmonieuse, âge osseux retardé"],
    ["Familial", "Radiographie"],
    "Interrogatoire et examen",
    "Retard pubertaire simple (cause la plus fréquente, surtout chez le garçon) : antécédents familiaux de puberté tardive, ralentissement statural harmonieux avec taille dans la cible pour l’âge osseux, âge osseux retardé, examen normal. Éléments d’orientation pathologique : anosmie (syndrome de Kallmann), cryptorchidie ou micropénis, céphalées et troubles visuels (craniopharyngiome), signes d’une maladie chronique (digestive, rénale), dénutrition, sport intensif, syndrome dysmorphique (Turner chez la fille : petite taille, cou palmé, cubitus valgus).",
    CNPU, saisie=multiple("+Antécédents familiaux de puberté tardive", "+Âge osseux retardé", "+Taille cohérente avec l’âge osseux", "+Examen clinique normal", "Anosmie", "Cassure de la courbe staturale récente")))
C(Carte("pub-bilan-retard", "49-18", "biologie", "Bilan d’un retard pubertaire", "multi", 2,
    "Quels examens de première intention devant un retard pubertaire ?",
    ["LH, FSH, stéroïdes sexuels, âge osseux, bilan général"],
    ["FSH", "Maladie chronique"],
    "Bilan biologique",
    "Bilan : âge osseux, LH et FSH (basales et éventuellement après stimulation), estradiol ou testostérone, bilan d’une maladie chronique (NFS, CRP, ionogramme, créatinine, IgA anti-transglutaminase pour la maladie cœliaque), TSH et T4L, prolactine, IGF-1. FSH et LH élevées : insuffisance gonadique, caryotype (Turner 45,X chez la fille, Klinefelter 47,XXY chez le garçon). FSH et LH basses : IRM hypothalamo-hypophysaire, évaluation de l’odorat, recherche de déficits hypophysaires associés.",
    CNPU, saisie=multiple("+LH et FSH", "+Estradiol ou testostérone", "+Âge osseux", "+Anticorps anti-transglutaminase", "Dosage du cortisol libre urinaire", "Scintigraphie osseuse")))
C(Carte("pub-retard-cadres", "49-19", "etiologies", "Cadres étiologiques des retards pubertaires", "sort", 1,
    "Classez chaque cause : retard pubertaire hypogonadotrope ou hypergonadotrope ?",
    ["Syndrome de Turner → hypergonadotrope"],
    ["FSH élevée", "FSH basse"],
    "Deux grands cadres",
    "Hypogonadisme hypogonadotrope (origine hypothalamo-hypophysaire, LH et FSH basses) : retard pubertaire simple (fonctionnel), maladies chroniques, dénutrition, anorexie mentale, sport intensif, syndrome de Kallmann (anosmie), tumeur (craniopharyngiome), déficits hypophysaires multiples, hyperprolactinémie. Hypogonadisme hypergonadotrope (origine gonadique, LH et FSH élevées) : syndrome de Turner, syndrome de Klinefelter, castration après chimiothérapie ou radiothérapie, anorchidie, galactosémie.",
    CNPU, saisie=tri("Hypogonadotrope", "Hypergonadotrope",
        a=["Retard pubertaire simple", "Syndrome de Kallmann", "Craniopharyngiome", "Anorexie mentale"],
        b=["Syndrome de Turner", "Syndrome de Klinefelter", "Castration après chimiothérapie"])))
C(Carte("pub-courbe-precoce", "49-20", "signes", "Courbe de croissance d’une puberté précoce", "multi", 3,
    "Sur une courbe de croissance, quels éléments évoquent une puberté précoce ?",
    ["Accélération de la vitesse, âge osseux avancé"],
    ["Pente", "Maturation"],
    "Courbe et précocité pubertaire",
    "Courbe typique : croissance régulière sur un couloir, puis accélération nette de la vitesse de croissance (franchissement d’un ou deux couloirs vers le haut) à un âge prépubère, avec âge osseux avancé de plus de 2 ans par rapport à l’âge civil. Sans traitement, la soudure précoce des cartilages fait ensuite plafonner la taille, aboutissant à une taille adulte inférieure à la taille cible. À l’inverse, une prématurité thélarche isolée ne modifie pas la courbe.",
    SFEDP, saisie=multiple("+Accélération de la vitesse de croissance", "+Franchissement de couloirs vers le haut", "+Âge osseux avancé de plus de 2 ans", "+Risque de taille adulte réduite", "Cassure de la courbe vers le bas", "Âge osseux retardé")))
C(Carte("pub-thelarche", "49-21", "maladies", "Prématurité thélarche", "multi", 2,
    "Fille de {12-24} mois avec développement mammaire isolé : quels éléments rassurent ?",
    ["Pas d’accélération, âge osseux normal"],
    ["Isolée", "Régression"],
    "Prématurité thélarche",
    "La prématurité thélarche isolée est un développement mammaire uni- ou bilatéral isolé, le plus souvent avant 2-3 ans, sans autre signe pubertaire (pas de pilosité, pas de pertes, pas de saignement), sans accélération de la vitesse de croissance, avec âge osseux normal et utérus prépubère à l’échographie. Elle régresse ou se stabilise spontanément ; une surveillance clinique et de la courbe suffit. Une évolution (accélération de croissance, progression) doit faire réévaluer.",
    SFEDP, saisie=multiple("+Absence d’accélération de la vitesse de croissance", "+Âge osseux normal", "+Absence de pilosité pubienne", "+Utérus prépubère à l’échographie", "Pic de LH à 10 UI/L au test LHRH", "Accélération nette de la vitesse de croissance")))
C(Carte("pub-adrenarche", "49-22", "maladies", "Adrénarche prématurée", "single", 3,
    "Pilosité pubienne isolée à 7 ans, DHEA-S modérément élevé : quelle cause éliminer ?",
    ["Hyperplasie congénitale des surrénales non classique"],
    ["17-OH-progestérone", "Virilisation"],
    "Adrénarche",
    "L’adrénarche prématurée (pilosité pubienne et/ou axillaire isolée avant 8 ans chez la fille, 9 ans chez le garçon, odeur sudorale) est liée à une maturation précoce des surrénales : DHEA-S modérément élevé pour l’âge, pas de signe de virilisation, croissance et âge osseux peu ou pas avancés. Il faut éliminer une hyperplasie congénitale des surrénales non classique (17-OH-progestérone, éventuellement après test au Synacthène) et une tumeur surrénalienne (virilisation rapide, DHEA-S très élevé). Elle est associée au risque ultérieur de SOPK.",
    SFEDP, saisie=unique("+Bloc en 21-hydroxylase non classique", "Syndrome de Turner en mosaïque", "Hypothyroïdie", "Prématurité thélarche")))
C(Carte("pub-precoce-fille", "49-23", "signes", "Reconnaître une puberté précoce de la fille", "single", 2,
    "Fille de {5-7} ans, seins S3, pilosité P2 et taille accélérée : diagnostic ?",
    ["Puberté précoce"],
    ["Avant 8 ans", "Progression"],
    "Développement pubertaire",
    "Développement mammaire S3 avec pilosité pubienne et accélération de la vitesse de croissance chez une fille de 6 ans : puberté précoce (avant 8 ans). Le bilan précise l’origine centrale ou périphérique (test LHRH, estradiol, âge osseux, échographie pelvienne, IRM si centrale). Une forme centrale rapidement évolutive se traite par analogues de la GnRH jusqu’à l’âge normal de la puberté.",
    SFEDP, saisie=unique("+Puberté précoce", "Prématurité thélarche isolée", "Adrénarche prématurée", "Puberté avancée physiologique")))
C(Carte("pub-imagerie", "49-24", "imagerie", "Imagerie d’une puberté anormale", "match", 2,
    "Associez chaque situation pubertaire à l’imagerie indiquée.",
    ["Puberté précoce centrale du garçon → IRM cérébrale"],
    ["IRM", "Échographie"],
    "Indications de l’imagerie",
    "Âge osseux (radiographie de main et poignet gauches) : dans toute puberté anormale. Échographie pelvienne : fille avec puberté précoce (imprégnation estrogénique, kyste ou tumeur ovarienne). IRM hypothalamo-hypophysaire : puberté précoce centrale (systématique chez le garçon, et chez la fille surtout avant 6 ans ou en cas de signe neurologique ou d’évolution rapide), hypogonadisme hypogonadotrope (Kallmann : bulbes olfactifs ; tumeur). Échographie testiculaire : testicule asymétrique. Scanner ou échographie surrénaliens : suspicion de tumeur.",
    SFEDP, saisie=appariement(("Puberté précoce centrale du garçon", "IRM hypothalamo-hypophysaire"), ("Volume testiculaire asymétrique", "Échographie testiculaire"), ("Fille de 7 ans avec seins S3", "Échographie pelvienne"), ("Virilisation rapide avec DHEA-S très élevé", "Imagerie des surrénales"))))
C(Carte("pub-echo-radio", "49-25", "imagerie", "Objectifs de l’échographie pelvienne et de l’âge osseux", "sort", 2,
    "Classez chaque objectif : échographie pelvienne ou radiographie de main et poignet ?",
    ["Imprégnation estrogénique de l’utérus → échographie"],
    ["Utérus", "Maturation osseuse"],
    "Échographie pelvienne et âge osseux",
    "Échographie pelvienne : évaluer l’imprégnation estrogénique (utérus pubère : longueur > 35 mm, forme en poire avec corps plus épais que le col, ligne endométriale visible), la taille des ovaires et la présence de follicules, rechercher un kyste ou une tumeur ovarienne. Radiographie de la main et du poignet gauches : âge osseux (maturation), avance ou retard par rapport à l’âge civil, estimation du potentiel de croissance restant et du pronostic de taille adulte.",
    SFEDP, saisie=tri("Échographie pelvienne", "Radiographie de main et poignet",
        a=["Utérus de plus de 35 mm en forme de poire", "Ligne endométriale visible", "Recherche d’une tumeur ovarienne"],
        b=["Détermination de l’âge osseux", "Estimation du potentiel de croissance", "Pronostic de taille adulte"])))
C(Carte("pub-age-osseux", "49-26", "imagerie", "Interpréter un âge osseux", "multi", 3,
    "Quels principes guident l’interprétation d’un âge osseux ?",
    ["Atlas de Greulich et Pyle, main gauche"],
    ["Repère pubertaire", "Seuil"],
    "Interprétation de l’âge osseux",
    "L’âge osseux se détermine sur une radiographie de face de la main et du poignet gauches, par comparaison à l’atlas de Greulich et Pyle (noyaux d’ossification, cartilages de conjugaison). Un écart de plus de 2 ans avec l’âge civil est significatif (avance : puberté précoce, obésité, hyperthyroïdie ; retard : retard pubertaire simple, hypothyroïdie, déficit en GH, maladie chronique). L’apparition du sésamoïde du pouce correspond au début de la puberté (environ 11 ans d’âge osseux chez la fille, 13 ans chez le garçon). La soudure des cartilages marque la fin de la croissance.",
    CNPU, saisie=multiple("+Radiographie de la main et du poignet gauches", "+Comparaison à l’atlas de Greulich et Pyle", "+Écart significatif au-delà de 2 ans", "+Sésamoïde du pouce au début de la puberté", "Radiographie du bassin de profil", "Radiographie du crâne")))

# --- variantes 2026-12 ---
C(Carte("pub-w-prec", "49-10", "signes", "Puberté précoce", "single", 6,
    "Âge seuil définissant une puberté précoce chez la fille ?",
    ["Avant 8 ans"],
    ["Seins", "Tanner S2", "Âge chronologique"],
    "Seuil féminin",
    "Puberté précoce : signes pubertaires avant 8 ans chez la fille (S2) et avant 9 ans chez le garçon (volume testiculaire ≥ 4 mL). Accélération de la vitesse de croissance et avance d’âge osseux.",
    SFEDP, saisie=unique("+Avant 8 ans", "Avant 10 ans", "Avant 6 ans", "Avant 11 ans en cas d’antécédent familial")))
C(Carte("pub-w-courbe", "49-11", "signes", "Interpréter une courbe de croissance", "single", 6,
    "Cassure de la courbe staturale avec prise de poids conservée : orientation ?",
    ["Cause endocrinienne"],
    ["Hypothyroïdie", "GH", "Cushing"],
    "Taille qui fléchit seule",
    "Ralentissement statural avec poids conservé ou augmenté : cause endocrinienne (hypothyroïdie, déficit en GH, hypercorticisme). Poids infléchi en premier : cause nutritionnelle ou maladie chronique.",
    CNPU, saisie=unique("+Cause endocrinienne", "Dénutrition", "Maladie cœliaque", "Retard familial")))
C(Carte("pub-w-ret", "49-16", "signes", "Retard pubertaire", "single", 6,
    "Garçon de {14-15} ans, volume testiculaire < 4 mL : diagnostic ?",
    ["Retard pubertaire"],
    ["Testicules", "Garçon", "Seuil d’âge"],
    "Absence de démarrage",
    "Retard pubertaire : absence de développement des seins à 13 ans chez la fille, absence d’augmentation du volume testiculaire (< 4 mL) à 14 ans chez le garçon.",
    SFEDP, saisie=unique("+Retard pubertaire", "Puberté normale", "Puberté précoce", "Puberté avancée")))
C(Carte("pub-w-rsc", "49-17", "signes", "Retard pubertaire simple", "single", 6,
    "Argument pour un retard simple de croissance et de puberté ?",
    ["Antécédents familiaux similaires"],
    ["Hérédité", "Âge osseux retardé", "Garçon"],
    "Histoire familiale",
    "Retard simple : garçon, antécédents familiaux de puberté tardive, croissance lente mais régulière, âge osseux retardé, examen normal. Signes d’alerte : anosmie, cassure, signes neurologiques.",
    CNPU, saisie=unique("+Antécédents familiaux similaires", "Anosmie", "Cassure staturale", "Céphalées, troubles visuels")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("pub-d-ret1", "049-16", "signes", "Retard pubertaire de la fille", "single", 4,
    "Fille de {13-14} ans sans développement mammaire : interprétation ?",
    ["Retard pubertaire"],
    ["S2", "Seuil"],
    "Âge seuil",
    "Retard pubertaire : fille sans développement mammaire à 13 ans, garçon sans augmentation du volume testiculaire (< 4 mL) à 14 ans. On parle aussi de retard en cas d’arrêt de la progression pubertaire, par exemple absence de ménarche plus de 4 ans après le début des seins, ou aménorrhée primaire à 15 ans.",
    CNPU, saisie=unique("+Retard pubertaire", "Puberté normale", "Puberté précoce", "Aménorrhée secondaire")))
C(Carte("pub-d-ret2", "049-16", "signes", "Arrêt de progression", "single", 5,
    "Seins apparus à 11 ans, pas de règles à 16 ans : interprétation ?",
    ["Arrêt de progression pubertaire"],
    ["Ménarche", "Délai"],
    "Évolution",
    "Absence de ménarche plus de 4 ans après le début du développement mammaire, ou aménorrhée primaire à 15 ans : retard ou arrêt de progression pubertaire à explorer.",
    CNPU, saisie=unique("+Arrêt de progression pubertaire", "Variante normale du développement", "Puberté précoce centrale", "Hyperandrogénie")))
C(Carte("pub-d-prec1", "049-10", "signes", "Puberté précoce du garçon", "single", 4,
    "Garçon de {6-8} ans, volume testiculaire à 6 mL : interprétation ?",
    ["Puberté précoce"],
    ["Avant 9 ans", "Testicule"],
    "Volume",
    "Puberté précoce : seins avant 8 ans chez la fille, volume testiculaire ≥ 4 mL avant 9 ans chez le garçon. Interrogatoire : antécédents familiaux, irradiation cérébrale, exposition à des œstrogènes ou androgènes exogènes, pertes vaginales, signes neurologiques ; examen : Tanner, vitesse de croissance, taches café au lait (McCune-Albright).",
    CNPU, saisie=unique("+Puberté précoce", "Développement normal", "Retard pubertaire", "Hydrocèle")))
C(Carte("pub-d-prec2", "049-10", "signes", "Taches café au lait", "single", 5,
    "Puberté précoce avec taches café au lait et dysplasie osseuse : syndrome ?",
    ["McCune-Albright"],
    ["Périphérique", "GNAS"],
    "Triade",
    "Syndrome de McCune-Albright : puberté précoce périphérique, taches café au lait à bords irréguliers, dysplasie fibreuse des os.",
    CNPU, saisie=unique("+McCune-Albright", "Neurofibromatose de type 2", "Syndrome de Kallmann", "Syndrome de Turner")))
C(Carte("pub-d-courbe1", "049-11", "signes", "Infléchissement du poids", "single", 4,
    "Poids infléchi avant la taille : orientation ?",
    ["Cause digestive ou nutritionnelle"],
    ["Ordre", "Couloir"],
    "Qui chute d’abord",
    "Courbe de croissance : position en DS par rapport à la moyenne et à la taille cible parentale, changement de couloir. Poids infléchi en premier : cause nutritionnelle ou digestive (maladie cœliaque, MICI). Ralentissement statural avec poids conservé : cause endocrinienne. Accélération : puberté précoce ou excès d’hormones sexuelles.",
    CNPU, saisie=unique("+Cause digestive ou nutritionnelle", "Déficit en hormone de croissance", "Hypothyroïdie", "Puberté précoce")))
C(Carte("pub-d-courbe2", "049-11", "signes", "Taille cible", "single", 5,
    "Taille d’un enfant interprétée par rapport à quelle référence familiale ?",
    ["Taille cible parentale"],
    ["Parents", "DS"],
    "Famille",
    "La taille s’exprime en DS par rapport à la moyenne et se compare à la taille cible parentale.",
    CNPU, saisie=unique("+Taille cible parentale", "Taille de la fratrie", "Poids de naissance", "Périmètre crânien")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("pub-b-ret1", "049-17", "signes", "Retard simple", "single", 4,
    "Retard pubertaire : cause la plus fréquente chez le garçon ?",
    ["Retard simple constitutionnel"],
    ["Familial", "Âge osseux"],
    "Cause",
    "Retard pubertaire : le retard simple (constitutionnel) est la cause la plus fréquente, surtout chez le garçon : antécédents familiaux, croissance lente mais régulière, âge osseux retardé. Éléments d’orientation pathologique : signes d’une maladie chronique (MICI, maladie cœliaque), anosmie (syndrome de Kallmann), troubles visuels ou céphalées (tumeur hypothalamo-hypophysaire), cassure staturale, dysmorphie (Turner).",
    SFEDP, saisie=unique("+Retard simple constitutionnel", "Syndrome de Kallmann", "Craniopharyngiome", "Syndrome de Klinefelter")))
C(Carte("pub-b-ret2", "049-17", "signes", "Kallmann", "single", 5,
    "Retard pubertaire avec anosmie : diagnostic ?",
    ["Syndrome de Kallmann"],
    ["Odorat", "Hypogonadotrope"],
    "Syndrome",
    "Le syndrome de Kallmann associe hypogonadisme hypogonadotrope et anosmie.",
    SFEDP, saisie=unique("+Syndrome de Kallmann", "Syndrome de Turner", "Retard simple constitutionnel", "Syndrome de Prader-Willi")))
C(Carte("pub-b-ret3", "049-17", "signes", "Orientation organique", "multi", 5,
    "Retard pubertaire : éléments d’orientation pathologique ?",
    ["Troubles visuels, signes de maladie chronique, cassure staturale"],
    ["Tumeur", "Digestif"],
    "Alerte",
    "Troubles visuels ou céphalées, signes de maladie chronique, cassure staturale, anosmie, dysmorphie.",
    SFEDP, saisie=multiple("+Troubles visuels", "+Signes de maladie chronique", "+Cassure staturale", "Croissance lente mais régulière", "Antécédent familial de puberté tardive")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("pub-r-ret1", "049-19", "etiologies", "Retard pubertaire : cadres", "match", 5,
    "Associer cause de retard pubertaire et cadre",
    ["Associer"],
    ["Gonadotrophines", "Axe"],
    "Étiologies",
    "Origine hypothalamo-hypophysaire (gonadotrophines basses) : retard simple, fonctionnel (maladies chroniques, sport intensif, anorexie), déficits hypophysaires multiples, Kallmann, tumeur. Origine gonadique (gonadotrophines élevées) : Turner, Klinefelter, chimiothérapie.",
    SFEDP, saisie=appariement(("Syndrome de Turner", "Gonadique"), ("Maladie de Crohn", "Fonctionnel"), ("Syndrome de Kallmann", "Hypothalamique"), ("Craniopharyngiome", "Hypophysaire"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("pub-t-def1", "049-09", "seuils", "Puberté précoce", "match", 3,
    "Puberté précoce : seuil d’âge ?",
    ["Appariement"],
    ["Caractères sexuels", "Avant"],
    "Définition",
    "Puberté précoce : apparition des caractères sexuels secondaires avant 8 ans chez la fille et avant 9 ans chez le garçon ; puberté avancée : 8-10 ans (fille), 9-11 ans (garçon), à surveiller. Risques : petite taille adulte (soudure prématurée des cartilages), difficultés psychologiques ; peut révéler une lésion organique.",
    CNPU, saisie=appariement(("Fille", "8 ans"), ("Garçon", "9 ans"), ("Puberté avancée de la fille", "8 à 10 ans"))))
C(Carte("pub-t-def2", "049-09", "complications", "Conséquences de la puberté précoce", "multiple", 4,
    "Puberté précoce : pourquoi traiter ?",
    ["Petite taille adulte", "Difficultés psychologiques"],
    ["Cartilages", "Soudure"],
    "Enjeux",
    "Une puberté précoce expose à une petite taille adulte (soudure prématurée des cartilages de croissance) et à des difficultés psychologiques ; elle peut révéler une lésion organique (surtout chez le garçon).",
    CNPU, saisie=multiple("+Petite taille adulte", "+Difficultés psychologiques", "Stérilité définitive", "Grande taille adulte")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("pub-o-ec1", "049-25", "imagerie", "Échographie pelvienne et puberté", "unique", 4,
    "Échographie pelvienne : signe d’imprégnation œstrogénique ?",
    ["Utérus piriforme avec ligne endométriale"],
    ["Corps", "Col"],
    "Puberté",
    "Utérus prépubère : tubulaire, col ≥ corps, longueur < 35 mm. Imprégnation œstrogénique : utérus piriforme (corps > col), longueur > 35 mm, ligne endométriale visible. L’âge osseux (radiographie de main gauche) complète le bilan d’une puberté précoce.",
    SFEDP, saisie=unique("+Utérus piriforme avec ligne endométriale", "Utérus tubulaire, col dominant", "Ovaires sans follicule visible", "Utérus de moins de 25 mm")))
C(Carte("pub-o-ao1", "049-25", "imagerie", "Âge osseux", "unique", 3,
    "Âge osseux : méthode de référence ?",
    ["Radio de main gauche, Greulich-Pyle"],
    ["Atlas", "Avance"],
    "Maturation",
    "Âge osseux : radiographie de la main et du poignet gauches de face, comparée à l’atlas de Greulich et Pyle ; une avance d’âge osseux traduit une imprégnation en stéroïdes sexuels (puberté précoce).",
    CNPU, saisie=unique("+Radio de main gauche, Greulich-Pyle", "Radio de genou, Risser", "Échographie de hanche", "IRM de l’hypophyse")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("pub-i-def1", "049-02", "signes", "Pubarche, thélarche, ménarche", "match", 3,
    "Terme et définition : appariez.",
    ["Appariement"],
    ["Puberté", "Axe"],
    "Définitions",
    "Thélarche : début du développement mammaire (stade S2), premier signe pubertaire chez la fille, lié à l’activation de l’axe hypothalamo-hypophyso-gonadique (gonadarche). Pubarche : apparition de la pilosité pubienne et axillaire, liée aux androgènes surrénaliens (adrénarche), indépendante de l’axe gonadotrope. Ménarche : premières règles.",
    SFEDP, saisie=appariement(("Thélarche", "Développement mammaire"), ("Pubarche", "Pilosité pubienne"), ("Ménarche", "Premières règles"), ("Adrénarche", "Androgènes surrénaliens"))))

# --- couverture 2026-12 (vague 20) ---
C(Carte("pub-l-ret1", "049-18", "biologie", "Bilan d’un retard pubertaire", "multiple", 4,
    "Retard pubertaire : bilan ?",
    ["LH et FSH", "Caryotype si gonadotrophines élevées", "Bilan de maladie chronique"],
    ["Puberté", "Axe"],
    "Bilan",
    "Retard pubertaire : âge osseux, LH et FSH (éventuellement après stimulation), testostérone ou œstradiol, bilan d’une maladie chronique (NFS, CRP, créatinine, TSH, anticorps de la maladie cœliaque). Gonadotrophines élevées : caryotype (Turner 45,X chez la fille, Klinefelter 47,XXY chez le garçon). Basses : IRM hypothalamo-hypophysaire et recherche de déficits hypophysaires associés.",
    SFEDP, saisie=multiple("+LH et FSH", "+Caryotype si gonadotrophines élevées", "+Bilan de maladie chronique", "Test au Synacthène d’emblée", "Scintigraphie osseuse")))
C(Carte("pub-l-ret2", "049-18", "etiologies", "Hypogonadisme hypergonadotrope", "match", 4,
    "Retard pubertaire et cause : appariez.",
    ["Appariement"],
    ["Puberté", "Caryotype"],
    "Causes",
    "Hypogonadisme hypergonadotrope (FSH élevée) : Turner 45,X chez la fille, Klinefelter 47,XXY chez le garçon. Hypogonadotrope : Kallmann (anosmie), tumeur (craniopharyngiome), maladie chronique. Retard pubertaire simple : diagnostic d’élimination, surtout chez le garçon.",
    SFEDP, saisie=appariement(("Fille 45,X", "Syndrome de Turner"), ("Garçon 47,XXY", "Syndrome de Klinefelter"), ("Anosmie associée", "Syndrome de Kallmann"))))
C(Carte("pub-l-adr1", "049-22", "signes", "Adrénarche prématurée", "truefalse", 4,
    "Adrénarche prématurée : vrai ou faux ?",
    ["Évaluer"],
    ["Pilosité", "Surrénales"],
    "Adrénarche",
    "L’adrénarche prématurée (pilosité pubienne et/ou axillaire isolée avant 8 ans chez la fille, 9 ans chez le garçon) est liée à une maturation précoce des surrénales : DHEA-S modérément élevé pour l’âge ; 17-OH-progestérone pour éliminer un bloc en 21-hydroxylase, éventuellement après test au Synacthène. Elle est associée au risque ultérieur de SOPK.",
    SFEDP, saisie=vrai_faux("V Maturation précoce des surrénales | Activation précoce des gonades", "V DHEA-S modérément élevé | DHEA-S effondré", "V Risque ultérieur de SOPK | Risque ultérieur d’insuffisance ovarienne")))
C(Carte("pub-l-adr2", "049-22", "biologie", "Bloc en 21-hydroxylase", "unique", 4,
    "Pilosité pubienne isolée à 6 ans : dosage pour éliminer un bloc surrénalien ?",
    ["17-OH-progestérone"],
    ["Surrénales", "Synacthène"],
    "Dosage",
    "Devant une adrénarche prématurée, la 17-OH-progestérone (éventuellement après test au Synacthène) élimine une forme non classique de bloc en 21-hydroxylase ; le DHEA-S est modérément élevé pour l’âge.",
    SFEDP, saisie=unique("+17-OH-progestérone", "Cortisol libre urinaire", "Prolactine", "IGF-1")))
C(Carte("pub-l-tan1", "049-04", "scores", "Stades de Tanner", "truefalse", 3,
    "Classification de Tanner : vrai ou faux ?",
    ["Évaluer"],
    ["Puberté", "Stades"],
    "Tanner",
    "La classification de Tanner décrit le développement pubertaire en 5 stades pour les seins (S), la pilosité pubienne (P) et les organes génitaux masculins (G). Le stade G2 associe un volume testiculaire ≥ 4 mL et une peau scrotale plus fine ; P2 = quelques poils pubiens. Les stades se notent séparément.",
    SFEDP, saisie=vrai_faux("V 5 stades | 4 stades", "V Stades notés séparément | Stade global unique", "V G2 : volume testiculaire ≥ 4 mL | G2 : volume testiculaire ≥ 12 mL")))
C(Carte("pub-l-tan2", "049-04", "scores", "Début pubertaire du garçon", "unique", 3,
    "Garçon : signe du début pubertaire ?",
    ["Testicules ≥ 4 mL"],
    ["Puberté", "Orchidomètre"],
    "Signe",
    "Le premier signe pubertaire du garçon est l’augmentation du volume testiculaire (≥ 4 mL, longueur ≥ 25 mm) avec une peau scrotale plus fine (G2), vers 11-12 ans ; chez la fille, le développement mammaire (S2).",
    SFEDP, saisie=unique("+Testicules ≥ 4 mL", "Pilosité axillaire", "Mue de la voix", "Pic de croissance")))
C(Carte("pub-l-ao1", "049-26", "imagerie", "Âge osseux", "truefalse", 3,
    "Âge osseux sur la radiographie du poignet : vrai ou faux ?",
    ["Évaluer"],
    ["Poignet", "Greulich"],
    "Interprétation",
    "L’âge osseux (atlas de Greulich et Pyle) s’apprécie sur les noyaux d’ossification et les cartilages de conjugaison de la main et du poignet gauches ; le sésamoïde du pouce apparaît vers 11 ans d’âge osseux chez la fille (13 ans chez le garçon), marquant le début pubertaire. Il est retardé dans le retard pubertaire simple et la maladie chronique. La soudure des cartilages marque la fin de la croissance.",
    SFEDP, saisie=vrai_faux("V Sésamoïde ≈ 11 ans chez la fille | Sésamoïde ≈ 6 ans chez la fille", "V Retardé dans le retard pubertaire simple | Avancé dans le retard pubertaire simple", "V Soudure = fin de croissance | Soudure = début de puberté")))
C(Carte("pub-l-pp1", "049-23", "signes", "Puberté précoce de la fille", "multiple", 4,
    "Fille de {5-7} ans, S3 et pilosité pubienne : bilan initial ?",
    ["Âge osseux", "Test LHRH", "Échographie pelvienne"],
    ["Seins", "Croissance"],
    "Bilan",
    "Devant un développement mammaire S3 avec pilosité pubienne et accélération de la vitesse de croissance chez une fille de 6 ans : âge osseux, test LHRH, échographie pelvienne (utérus et ovaires stimulés). Le bilan précise l’origine centrale ; IRM si centrale. Une forme centrale rapidement évolutive se traite par analogues de la GnRH jusqu’à l’âge normal de la puberté.",
    SFEDP, saisie=multiple("+Âge osseux", "+Test LHRH", "+Échographie pelvienne", "Caryotype", "Biopsie ovarienne")))
C(Carte("pub-l-pp2", "049-13", "etiologies", "Causes de puberté précoce", "match", 4,
    "Cause et mécanisme : appariez.",
    ["Appariement"],
    ["Axe", "Stéroïdes"],
    "Cadres",
    "Centrale (gonadotrophine-dépendante) : activation prématurée de l’axe hypothalamo-hypophysaire, idiopathique chez la fille, tumorale (hamartome) ou séquelles d’irradiation. Périphérique (gonadotrophine-indépendante) : sécrétion autonome de stéroïdes (syndrome de McCune-Albright, tumeur ovarienne, tumeur à cellules de Leydig, hyperplasie congénitale des surrénales) ou exogène.",
    SFEDP, saisie=appariement(("Hamartome hypothalamique", "Origine centrale"), ("McCune-Albright", "Origine périphérique ovarienne"), ("Tumeur à cellules de Leydig", "Origine périphérique testiculaire"), ("Crème aux œstrogènes", "Origine exogène"))))
C(Carte("pub-l-pp3", "049-15", "biologie", "Test LHRH", "unique", 4,
    "Puberté précoce, réponse plate au test LHRH : origine ?",
    ["Périphérique"],
    ["Gonadotrophines", "Stimulation"],
    "Interprétation",
    "Test LHRH : pic de LH à prédominance LH = origine centrale (IRM hypothalamo-hypophysaire ; traitement de la forme centrale évolutive par analogues de la GnRH). Réponse plate = origine périphérique : stéroïdes sexuels, 17-OH-progestérone, échographie pelvienne ou testiculaire.",
    SFEDP, saisie=unique("+Périphérique", "Centrale idiopathique", "Hamartome hypothalamique", "Prémature thélarche")))
C(Carte("pub-l-crb1", "049-20", "signes", "Courbe de croissance et puberté précoce", "truefalse", 4,
    "Courbe de croissance en puberté précoce : vrai ou faux ?",
    ["Évaluer"],
    ["Croissance", "Cartilages"],
    "Courbe",
    "Courbe typique : accélération de la vitesse de croissance à un âge prépubère (franchissement de couloirs vers le haut) avec âge osseux avancé ; sans traitement, la soudure précoce des cartilages fait ensuite plafonner la taille, aboutissant à une taille adulte inférieure à la taille cible. Une prématurité thélarche isolée ne modifie pas la courbe.",
    SFEDP, saisie=vrai_faux("V Taille adulte inférieure à la cible | Taille adulte supérieure à la cible", "V Accélération à un âge prépubère | Ralentissement à un âge prépubère", "V Thélarche isolée : courbe normale | Thélarche isolée : courbe accélérée")))
C(Carte("pub-l-the1", "049-21", "signes", "Prématurité thélarche", "multiple", 3,
    "Prémature thélarche isolée : caractéristiques ?",
    ["Avant 2-3 ans le plus souvent", "Vitesse de croissance normale", "Stabilisation spontanée"],
    ["Seins", "Nourrisson"],
    "Caractéristiques",
    "La prématurité thélarche isolée est un développement mammaire uni- ou bilatéral isolé, le plus souvent avant 2-3 ans, sans accélération de la vitesse de croissance ni avance d’âge osseux ; elle se stabilise ou régresse spontanément ; une surveillance clinique de la courbe suffit.",
    SFEDP, saisie=multiple("+Avant 2-3 ans le plus souvent", "+Vitesse de croissance normale", "+Stabilisation spontanée", "Âge osseux très avancé", "Analogues de la GnRH indiqués")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("pub-a-fac1", "049-07", "mecanismes", "Facteurs de la puberté", "multiple", 3,
    "Âge de la puberté : facteurs d’influence ?",
    ["Âge pubertaire des parents", "État nutritionnel", "Origine ethnique"],
    ["Génétique", "Environnement"],
    "Facteurs",
    "Les facteurs génétiques expliquent environ 50 à 80 % de la variance (âge pubertaire des parents, origine ethnique, gènes comme MKRN3, KISS1) ; l’environnement agit via l’état nutritionnel (masse grasse via la leptine), le stress, les perturbateurs endocriniens.",
    SFEDP, saisie=multiple("+Âge pubertaire des parents", "+État nutritionnel", "+Origine ethnique", "Groupe sanguin", "Saison de naissance")))
C(Carte("pub-a-fac2", "049-07", "mecanismes", "Génétique de la puberté", "unique", 3,
    "Part génétique de la variance de l’âge pubertaire ?",
    ["50 à 80 %"],
    ["Héritabilité", "Parents"],
    "Génétique",
    "Les facteurs génétiques expliquent environ 50 à 80 % de la variance de l’âge pubertaire ; une mutation de MKRN3 est la cause génétique la plus fréquente de puberté précoce centrale familiale.",
    SFEDP, saisie=unique("+50 à 80 %", "Moins de 5 %", "Environ 20 %", "100 %")))
C(Carte("pub-a-fac3", "049-07", "mecanismes", "Leptine et puberté", "unique", 3,
    "Lien masse grasse et puberté : médiateur ?",
    ["Leptine"],
    ["Nutrition", "Tissu adipeux"],
    "Environnement",
    "La masse grasse influence le déclenchement pubertaire via la leptine ; l’obésité avance la puberté chez la fille, la dénutrition (anorexie, sport intensif) la retarde.",
    SFEDP, saisie=unique("+Leptine", "Insuline", "Cortisol", "Prolactine")))
C(Carte("pub-a-fac4", "049-07", "mecanismes", "Gène MKRN3", "unique", 3,
    "Puberté précoce centrale familiale : gène le plus souvent muté ?",
    ["MKRN3"],
    ["Génétique", "Frein"],
    "Génétique",
    "Les mutations perte de fonction de MKRN3 (gène soumis à empreinte, transmis par le père) sont la première cause génétique de puberté précoce centrale familiale.",
    SFEDP, saisie=unique("+MKRN3", "FGFR3", "CFTR", "BRCA1")))
C(Carte("pub-a-img1", "049-24", "imagerie", "Imagerie et puberté anormale", "match", 3,
    "Situation et imagerie : appariez.",
    ["Appariement"],
    ["Âge osseux", "Puberté"],
    "Imagerie",
    "Âge osseux : radiographie de main et poignet gauches. Imprégnation estrogénique ou tumeur ovarienne : échographie pelvienne. Puberté précoce centrale ou hypogonadisme hypogonadotrope : IRM hypothalamo-hypophysaire (avec analyse des bulbes olfactifs pour le syndrome de Kallmann).",
    SFEDP, saisie=appariement(("Âge osseux", "Main et poignet gauches"), ("Tumeur ovarienne", "Échographie pelvienne"), ("Puberté précoce centrale", "IRM hypothalamo-hypophysaire"))))
C(Carte("pub-a-img2", "049-24", "imagerie", "Kallmann : imagerie", "unique", 3,
    "Hypogonadisme hypogonadotrope avec anosmie : structure à voir en IRM ?",
    ["Bulbes olfactifs"],
    ["Kallmann", "Odorat"],
    "IRM",
    "Dans le syndrome de Kallmann (hypogonadisme hypogonadotrope et anosmie), l’IRM montre une hypoplasie ou agénésie des bulbes olfactifs.",
    SFEDP, saisie=unique("+Bulbes olfactifs", "Glandes surrénales", "Corps calleux", "Thyroïde")))
C(Carte("pub-a-cro1", "049-03", "seuils", "Pic de croissance pubertaire", "match", 3,
    "Sexe et pic de vitesse de croissance : appariez.",
    ["Appariement"],
    ["Vitesse", "Puberté"],
    "Croissance",
    "Pic de vitesse de croissance d’environ 8 cm/an chez la fille et 9-10 cm/an chez le garçon. La puberté plus tardive du garçon (2 ans de croissance prépubertaire en plus) et son pic plus élevé expliquent l’écart de taille adulte d’environ 13 cm.",
    SFEDP, saisie=appariement(("Fille", "Environ 8 cm/an"), ("Garçon", "Environ 9-10 cm/an"), ("Écart de taille adulte", "Environ 13 cm"))))
C(Carte("pub-a-cro2", "049-03", "seuils", "Écart de taille", "unique", 3,
    "Écart de taille adulte homme-femme : explication ?",
    ["Puberté plus tardive du garçon"],
    ["Pic", "Croissance"],
    "Croissance",
    "Le garçon bénéficie d’environ 2 ans de croissance prépubertaire en plus et d’un pic plus élevé (9-10 cm/an), d’où un écart de taille adulte d’environ 13 cm.",
    SFEDP, saisie=unique("+Puberté plus tardive du garçon", "Apports caloriques supérieurs", "Taille de naissance plus grande", "Croissance post-pubertaire prolongée de 5 ans")))
C(Carte("pub-a-mec1", "049-06", "mecanismes", "Mécanisme de la puberté", "order", 3,
    "Axe gonadotrope : chronologie ?",
    ["Mini-puberté néonatale", "Freinage pendant l’enfance", "Réactivation pubertaire"],
    ["GnRH", "Pulsatilité"],
    "Mécanisme",
    "Après la « mini-puberté » néonatale, l’axe gonadotrope est freiné pendant l’enfance ; la puberté résulte de sa réactivation par levée des freins centraux, avec une sécrétion pulsatile de GnRH d’abord nocturne, puis stéroïdes sexuels responsables des caractères sexuels secondaires.",
    SFEDP, saisie=ordre("Mini-puberté néonatale", "Freinage pendant l’enfance", "Réactivation pubertaire")))
C(Carte("pub-a-mec2", "049-06", "mecanismes", "Début de la sécrétion", "unique", 3,
    "Début de puberté : rythme initial des pulses de GnRH ?",
    ["Nocturne"],
    ["Pulsatile", "Sommeil"],
    "Mécanisme",
    "La réactivation de la sécrétion pulsatile de GnRH puis de LH est d’abord nocturne, pendant le sommeil, avant de s’étendre au nycthémère.",
    SFEDP, saisie=unique("+Nocturne", "Postprandial", "Matinal au réveil", "Continu sans pulsatilité")))
C(Carte("pub-a-pp1", "049-14", "etiologies", "Pubertés précoces périphériques", "multiple", 3,
    "Puberté précoce périphérique : étiologies ?",
    ["Kyste ovarien autonome", "Mutation activatrice de GNAS", "Déficit en 21-hydroxylase"],
    ["LH basse", "Gonadotrophines"],
    "Étiologies",
    "Périphérique (gonadotrophines freinées) : kystes ovariens autonomes, syndrome de McCune-Albright (mutation activatrice de GNAS, taches café au lait « côte du Maine »), hyperplasie congénitale des surrénales (déficit en 21-hydroxylase), tumeurs. Centrale : idiopathique chez la fille, tumeurs (gliome des voies optiques, hamartome) chez le garçon.",
    SFEDP, saisie=multiple("+Kyste ovarien autonome", "+Mutation activatrice de GNAS", "+Déficit en 21-hydroxylase", "Hamartome hypothalamique", "Gliome des voies optiques")))
C(Carte("pub-a-pp2", "049-14", "etiologies", "McCune-Albright", "unique", 3,
    "Taches café au lait à bords en « côte du Maine » et puberté précoce : diagnostic ?",
    ["McCune-Albright"],
    ["GNAS", "Dysplasie"],
    "Étiologie",
    "Le syndrome de McCune-Albright (mutation activatrice somatique de GNAS) associe puberté précoce périphérique, taches café au lait à bords irréguliers et dysplasie fibreuse des os.",
    SFEDP, saisie=unique("+McCune-Albright", "Neurofibromatose de type 1", "Syndrome de Turner", "Syndrome de Kallmann")))
C(Carte("pub-a-ag1", "049-05", "seuils", "Fin de croissance", "truefalse", 3,
    "Croissance pubertaire : vrai ou faux ?",
    ["Évaluer"],
    ["Ménarche", "Cartilages"],
    "Croissance",
    "Chez la fille, la croissance ralentit après la ménarche, avec un gain résiduel d’environ 5-7 cm. L’apparition du sésamoïde du pouce précède le pic de croissance. La croissance s’arrête avec la soudure des cartilages de conjugaison.",
    SFEDP, saisie=vrai_faux("V Gain résiduel de 5-7 cm après ménarche | Gain résiduel de 20 cm après ménarche", "V Arrêt à la soudure des cartilages | Arrêt à l’apparition du sésamoïde", "V Ralentissement après la ménarche | Accélération après la ménarche")))
C(Carte("pub-a-ag2", "049-05", "imagerie", "Sésamoïde du pouce", "unique", 3,
    "Sésamoïde du pouce sur l’âge osseux : signification ?",
    ["Début pubertaire, avant le pic"],
    ["Radiographie", "Main"],
    "Âge osseux",
    "L’apparition du sésamoïde du pouce (âge osseux environ 11 ans chez la fille, 13 ans chez le garçon) marque l’entrée en puberté et précède le pic de vitesse de croissance.",
    SFEDP, saisie=unique("+Début pubertaire, avant le pic", "Fin de croissance", "Retard pubertaire certain", "Soudure des cartilages")))
C(Carte("pub-a-env1", "049-08", "mecanismes", "Exemples environnementaux", "match", 3,
    "Situation et effet sur la puberté : appariez.",
    ["Appariement"],
    ["Environnement", "Âge"],
    "Exemples",
    "Enfant adopté ayant connu une carence puis une amélioration nutritionnelle brutale : puberté précoce. Carences affectives graves ou maladie chronique (insuffisance rénale) : retard pubertaire. Amélioration des conditions de vie : avancée séculaire de l’âge de la ménarche. Certains perturbateurs endocriniens pourraient avancer la puberté.",
    SFEDP, saisie=appariement(("Adoption après carence", "Puberté précoce"), ("Insuffisance rénale chronique", "Retard pubertaire"), ("Meilleures conditions de vie", "Ménarche plus précoce"))))
C(Carte("pub-a-env2", "049-08", "mecanismes", "Avancée séculaire", "unique", 3,
    "Avancée séculaire de l’âge de la ménarche : explication principale ?",
    ["Amélioration des conditions de vie"],
    ["Histoire", "Nutrition"],
    "Environnement",
    "L’âge de la ménarche a avancé au cours du siècle dernier, reflet de l’amélioration nutritionnelle et sanitaire ; il se stabilise dans les pays industrialisés.",
    SFEDP, saisie=unique("+Amélioration des conditions de vie", "Mutation génétique récente", "Baisse de l’activité physique", "Vaccination")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("pub-u2-ret1", "049-16", "seuils", "Retard pubertaire", "match", 2,
    "Associer chaque situation à son seuil de retard pubertaire.",
    ["Appariement"],
    ["Tanner", "Puberté"],
    "Âges",
    "Retard pubertaire : fille, absence de développement mammaire à 13 ans ; garçon, absence d’augmentation du volume testiculaire (< 4 mL) à 14 ans. Aménorrhée primaire à 15 ans, ou absence de ménarche plus de 3 ans après le début du développement mammaire.",
    CNPU, saisie=appariement(("Absence de seins chez la fille", "13 ans"), ("Volume testiculaire < 4 mL", "14 ans"), ("Absence de règles", "15 ans"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("pub-w2-pp1", "049-10", "signes", "Puberté précoce : orientation clinique", "match", 3,
    "Associer chaque seuil de puberté précoce au sexe concerné.",
    ["Appariement"],
    ["Tanner", "Avance"],
    "Seuils",
    "Puberté précoce : seins (S2) avant 8 ans chez la fille, volume testiculaire ≥ 4 mL avant 9 ans chez le garçon. Interrogatoire : antécédents familiaux, d’irradiation cérébrale, exposition à des estrogènes ou androgènes exogènes, céphalées, troubles visuels. Examen : stade de Tanner, vitesse de croissance, pertes vaginales, taches café au lait (McCune-Albright).",
    CNPU, saisie=appariement(("Seins avant 8 ans", "Fille"), ("Testicules ≥ 4 mL avant 9 ans", "Garçon"), ("Taches café au lait", "McCune-Albright"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("pub-x2-cour1", "049-11", "signes", "Lecture d’une courbe de croissance", "match", 2,
    "Associer chaque courbe à son orientation.",
    ["Appariement"],
    ["Croissance", "Taille"],
    "Courbes",
    "Poids infléchi en premier puis taille : cause digestive ou nutritionnelle (maladie cœliaque, MICI). Ralentissement statural avec poids conservé : cause endocrinienne (hypothyroïdie, déficit en GH, hypercorticisme). Accélération staturale : puberté précoce ou excès d’hormones sexuelles. Croissance lente mais régulière : retard constitutionnel.",
    CNPU, saisie=appariement(("Poids infléchi en premier", "Cause digestive"), ("Taille ralentie, poids conservé", "Cause endocrinienne"), ("Accélération staturale", "Excès d’hormones sexuelles"), ("Croissance lente régulière", "Retard constitutionnel"))))
C(Carte("pub-x2-ret1", "049-17", "etiologies", "Retard pubertaire", "truefalse", 2,
    "Retard pubertaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Puberté", "Croissance"],
    "Orientation",
    "Cause la plus fréquente : retard simple constitutionnel (croissance lente mais régulière, antécédents familiaux). Éléments d’orientation pathologique : anosmie (syndrome de Kallmann : hypogonadisme hypogonadotrope + anosmie), maladie chronique, sport intensif, signes de tumeur hypothalamo-hypophysaire.",
    CNPU, saisie=vrai_faux("V Retard simple : cause la plus fréquente | Tumeur cérébrale : cause la plus fréquente", "V Kallmann : anosmie associée | Kallmann : surdité associée", "V Sport intensif : cause possible | Sport intensif : facteur protecteur")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("pub-y2-ppc1", "049-23", "maladies", "Puberté précoce de la fille", "truefalse", 2,
    "Puberté précoce de la fille : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Puberté", "Fille"],
    "Prise en charge",
    "Puberté précoce : développement mammaire avant 8 ans chez la fille, avec accélération de la vitesse de croissance et avance d’âge osseux. Le bilan précise l’origine centrale (LH stimulée élevée, IRM) ou périphérique. Une forme centrale rapidement évolutive se traite par analogues de la GnRH jusqu’à l’âge normal de la puberté.",
    SFEDP, saisie=vrai_faux("V Seins avant 8 ans | Seins avant 13 ans", "V Forme centrale : IRM | Forme centrale : pas d’imagerie", "V Analogues de la GnRH | Testostérone")))
C(Carte("pub-y2-bio1", "049-18", "biologie", "Bilan d’un retard pubertaire", "multiple", 2,
    "Retard pubertaire : bilan initial ?",
    ["Âge osseux", "LH et FSH", "Sérologie de maladie cœliaque"],
    ["Puberté", "Hormones"],
    "Bilan",
    "Bilan : âge osseux, LH, FSH, testostérone ou œstradiol, éventuellement après stimulation, IGF-1, TSH, prolactine, NFS, CRP, sérologie cœliaque ; évaluation de l’odorat (Kallmann) ; IRM hypothalamo-hypophysaire si hypogonadisme hypogonadotrope, avec recherche de déficits hypophysaires associés.",
    CNPU, saisie=multiple("+Âge osseux", "+LH et FSH", "+Sérologie de maladie cœliaque", "Scintigraphie osseuse", "IRM cardiaque")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("pub-c3-fille1", "049-16", "seuils", "Retard pubertaire : fille", "unique", 2,
    "Retard pubertaire de la fille : définition ?",
    ["Pas de seins à 13 ans"],
    ["Puberté", "Fille"],
    "Fille",
    "Retard pubertaire : absence de développement mammaire à 13 ans chez la fille, volume testiculaire < 4 mL à 14 ans chez le garçon ; aussi arrêt de progression, par exemple absence de ménarche plus de 4 ans après le début du développement mammaire ; aménorrhée primaire à 15 ans.",
    SFEDP, saisie=unique("+Pas de seins à 13 ans", "Pas de règles à 12 ans", "Pas de seins à 10 ans", "Pas de pilosité à 11 ans")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("pub-e3-garc1", "049-10", "signes", "Puberté précoce du garçon", "unique", 2,
    "Garçon : puberté précoce si début avant quel âge ?",
    ["9 ans"],
    ["Puberté", "Garçon"],
    "Âge",
    "Puberté précoce : développement des caractères sexuels avant 8 ans chez la fille (seins) et avant 9 ans chez le garçon (volume testiculaire ≥ 4 mL ou longueur ≥ 25 mm) ; interrogatoire et examen : stades de Tanner, accélération de la vitesse de croissance, signes neurologiques (tumeur), taches café au lait (McCune-Albright, NF1).",
    CNPU, saisie=unique("+9 ans", "8 ans", "10 ans", "11 ans")))
C(Carte("pub-e3-lhrh1", "049-15", "biologie", "Puberté précoce : test LHRH", "match", 2,
    "Résultat et origine de la puberté précoce : appariez.",
    ["Appariement"],
    ["Puberté", "Hormones"],
    "Mécanisme",
    "Puberté précoce avérée : âge osseux avancé, échographie pelvienne (utérus pubère), stéroïdes sexuels ; test au LHRH : pic de LH élevé, prédominant sur la FSH : origine centrale (IRM hypothalamo-hypophysaire : hamartome, tumeur) ; réponse plate avec stéroïdes élevés : origine périphérique (tumeur gonadique ou surrénalienne, hyperplasie congénitale des surrénales, McCune-Albright).",
    CNPU, saisie=appariement(("Pic de LH élevé au test LHRH", "Origine centrale"), ("Réponse plate, stéroïdes élevés", "Origine périphérique"), ("17-OH-progestérone élevée", "Hyperplasie congénitale des surrénales"))))
C(Carte("pub-e3-axe1", "049-06", "mecanismes", "Puberté : premiers signes", "match", 1,
    "Sexe et premier signe pubertaire : appariez.",
    ["Appariement"],
    ["Puberté", "Axe gonadotrope"],
    "Premiers signes",
    "Mécanismes de la puberté : réactivation de la sécrétion pulsatile de GnRH (kisspeptine), d’abord nocturne, stimulant LH et FSH puis les stéroïdes sexuels ; premiers signes : développement mammaire (S2) vers 11 ans chez la fille, augmentation du volume testiculaire (≥ 4 mL) vers 12 ans chez le garçon ; ménarche environ 2 ans après S2.",
    CNPU, saisie=appariement(("Fille", "Développement mammaire"), ("Garçon", "Augmentation du volume testiculaire"), ("Ménarche", "Environ 2 ans après S2"))))
C(Carte("pub-e3-env1", "049-07", "etiologies", "Puberté : facteurs environnementaux", "multiple", 2,
    "Facteurs environnementaux influençant l’âge de la puberté ?",
    ["Obésité", "Sport intensif", "Perturbateurs endocriniens"],
    ["Puberté", "Environnement"],
    "Facteurs",
    "Âge de la puberté : génétique (50 à 80 % de la variance, âge pubertaire des parents, gène MKRN3 des pubertés précoces centrales familiales) et environnement : état nutritionnel et masse grasse (leptine : obésité avance, dénutrition et sport intensif retardent), maladies chroniques, perturbateurs endocriniens, adoption internationale, stress.",
    CNPU, saisie=multiple("+Obésité", "+Sport intensif", "+Perturbateurs endocriniens", "Groupe sanguin", "Couleur des yeux")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("pub-g3-rp1", "049-16", "seuils", "Retard pubertaire du garçon", "unique", 2,
    "Garçon : âge du retard pubertaire si testicules < 4 mL ?",
    ["14 ans"],
    ["Puberté", "Garçon"],
    "Âge",
    "Retard pubertaire : fille : absence de développement mammaire (S2) à 13 ans ; garçon : volume testiculaire < 4 mL (longueur < 25 mm) à 14 ans ; arrêt de progression : absence de règles 4 ans après le début de la puberté ; cause la plus fréquente : retard simple constitutionnel.",
    SFEDP, saisie=unique("+14 ans", "11 ans", "12 ans", "16 ans")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("pub-j3-pp1", "049-10", "signes", "Puberté précoce : interrogatoire et examen", "multiple", 2,
    "Puberté précoce : éléments à rechercher ?",
    ["Antécédent d’irradiation cérébrale", "Exposition à des estrogènes exogènes", "Champ visuel"],
    ["Enfant", "Croissance"],
    "Précoce",
    "Puberté précoce : développement des caractères sexuels avant 8 ans chez la fille, volume testiculaire ≥ 4 mL avant 9 ans chez le garçon ; interrogatoire : antécédents familiaux, d’irradiation cérébrale, exposition à des estrogènes ou androgènes exogènes, céphalées ; examen : stade de Tanner, courbe de croissance, pertes vaginales, examen neurologique avec champ visuel.",
    SFEDP, saisie=multiple("+Antécédent d’irradiation cérébrale", "+Exposition à des estrogènes exogènes", "+Champ visuel", "Âge des premières dents", "Pointure")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("pub-k3-croi1", "049-03", "seuils", "Croissance pubertaire", "truefalse", 2,
    "Croissance pubertaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Puberté", "Taille"],
    "Gain",
    "La croissance pubertaire apporte en moyenne environ 20 à 25 cm ; le garçon bénéficie d’environ 2 ans de croissance prépubertaire en plus, et son pic plus élevé expliquent l’écart de taille adulte d’environ 13 cm entre hommes et femmes.",
    SFEDP, saisie=vrai_faux("V Environ 20 à 25 cm | Environ 50 à 60 cm", "V Écart adulte d’environ 13 cm | Écart adulte d’environ 30 cm", "F Pic pubertaire plus élevé chez la fille | Pic pubertaire plus élevé chez le garçon")))
C(Carte("pub-k3-gen1", "049-07", "etiologies", "Puberté : génétique et environnement", "truefalse", 3,
    "Facteurs influençant l’âge de la puberté : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Puberté", "Gène"],
    "MKRN3",
    "Les facteurs génétiques expliquent environ 50 à 80 % de la variance de l’âge pubertaire ; une mutation perte de fonction de MKRN3 (gène soumis à empreinte, transmis par le père) est la cause génétique la plus fréquente de puberté précoce centrale familiale ; environnement : nutrition et obésité, activité physique intense, maladies chroniques, perturbateurs endocriniens, adoption internationale.",
    CNPU, saisie=vrai_faux("V MKRN3 transmis par le père | MKRN3 transmis par la mère", "V Génétique : 50 à 80 % de la variance | Génétique : moins de 5 % de la variance", "F Adoption internationale sans effet | Adoption internationale : puberté précoce possible")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("pub-m3-ret1", "049-16", "seuils", "Retard pubertaire : définition", "match", 2,
    "Associer chaque définition de retard pubertaire à son seuil",
    ["Appariement"],
    ["Puberté", "Âge"],
    "Définitions",
    "Retard pubertaire : fille sans développement mammaire à 13 ans ; garçon sans augmentation du volume testiculaire (longueur < 25 mm, volume < 4 mL) à 14 ans ; aménorrhée primaire à 15 ans ; absence de ménarche plus de 4 ans après le début du développement mammaire ; on parle aussi de retard en cas d’arrêt de la progression pubertaire ; cause la plus fréquente : retard simple constitutionnel.",
    SFEDP, saisie=appariement(("Fille sans seins", "13 ans"), ("Garçon testicules < 25 mm", "14 ans"), ("Aménorrhée primaire", "15 ans"), ("Pas de règles après les seins", "4 ans"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("pub-o3-ret1", "049-16", "seuils", "Retard pubertaire : définition", "match", 2,
    "Associer chaque situation à la définition du retard pubertaire",
    ["Appariement"],
    ["Puberté", "Âge"],
    "Définition",
    "Retard pubertaire : absence de développement mammaire (S2) après 13 ans chez la fille, absence d’augmentation du volume testiculaire (> 4 mL ou 25 mm) après 14 ans chez le garçon ; on parle aussi de retard en cas d’arrêt de la progression pubertaire, par exemple absence de ménarche plus de 4 ans après le début du développement mammaire ; cause la plus fréquente : retard simple constitutionnel (surtout chez le garçon).",
    SFEDP, saisie=appariement(("Fille de 13 ans sans seins", "Retard pubertaire féminin"), ("Garçon de 14 ans, testicules < 4 mL", "Retard pubertaire masculin"), ("Seins depuis 5 ans sans règles", "Arrêt de progression"), ("Garçon avec antécédent familial de puberté tardive", "Retard simple constitutionnel"))))

# --- couverture 2026-12 (vague 53) ---
C(Carte("pub-u3-age1", "049-01", "seuils", "Puberté normale : âges repères", "match", 2,
    "Puberté normale : associer chaque événement à son âge moyen.",
    ["Appariement"],
    ["Puberté", "Âge"],
    "Âges",
    "Développement pubertaire normal : chez la fille, développement mammaire (S2) vers 10,5-11 ans, ménarche environ 2 ans après (≈ 13 ans) ; chez le garçon, augmentation du volume testiculaire (≥ 4 mL) vers 11,5-12 ans ; pic de croissance plus précoce chez la fille (début de puberté) que chez le garçon (milieu de puberté).",
    SFEDP, saisie=appariement(("Thélarche", "≈ 10,5-11 ans"), ("Ménarche", "≈ 13 ans"), ("Volume testiculaire ≥ 4 mL", "≈ 11,5-12 ans"))))
C(Carte("pub-u3-sex1", "049-12", "etiologies", "Puberté précoce du garçon", "unique", 2,
    "Puberté précoce centrale du garçon : cause à rechercher en priorité ?",
    ["Lésion intracrânienne"],
    ["Garçon", "Puberté"],
    "Cause",
    "Épidémiologie de la puberté précoce : environ 10 fois plus fréquente chez la fille, où elle est le plus souvent centrale idiopathique ; chez le garçon, une cause organique (tumeur ou lésion intracrânienne, hamartome hypothalamique) est fréquente : IRM cérébrale systématique.",
    SFEDP, saisie=unique("+Lésion intracrânienne", "Forme idiopathique, sans examen", "Obésité", "Excès d’apports lactés")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-049-01", "049-19", "biologie", "Retard pubertaire", "unique", 5,
    "Retard pubertaire avec FSH et LH élevées : origine ?",
    ["Gonadique"],
    ["Turner ou Klinefelter", "Caryotype"],
    "Biologie",
    "Gonadotrophines élevées = atteinte des ovaires ou des testicules ; basses = cause centrale, fonctionnelle ou retard simple.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 49 Puberté normale et pathologique", "https://www.cnpu.fr"), saisie=unique("+Gonadique", "Hypothalamique", "Fonctionnelle", "Hypophysaire")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-049-02", "049-01", "seuils", "Puberté", "unique", 4,
    "Fille : délai habituel entre premiers bourgeons mammaires et premières règles ?",
    ["≈ 2 ans"],
    ["Thélarche", "Pic de croissance"],
    "Repère",
    "La ménarche suit la thélarche de 2 à 2,5 ans, après le pic de croissance.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 49 Puberté normale et pathologique", "https://www.cnpu.fr"), saisie=unique("+≈ 2 ans", "≈ 3 mois", "≈ 6 mois", "≈ 5 ans")))
C(Carte("v70-049-03", "049-02", "signes", "Puberté", "unique", 5,
    "Première émission de sperme : quel terme ?",
    ["Spermarche"],
    ["Garçon pubère", "Volume testiculaire augmenté"],
    "Sémiologie",
    "Équivalent masculin de la ménarche, vers 13-14 ans.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 49 Puberté normale et pathologique", "https://www.cnpu.fr"), saisie=unique("+Spermarche", "Pubarche", "Andropause", "Gonadarche")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-049-04", "049-25", "imagerie", "Puberté précoce", "unique", 7,
    "Puberté précoce : quel volume ovarien indique une stimulation centrale ?",
    ["Plus de 2 mL"],
    ["Utérus > 35 mm", "Ligne endométriale"],
    "Seuil",
    "L’âge osseux est avancé de plus d’un an.",
    ("SFEDP · Société française d’endocrinologie et diabétologie pédiatrique, puberté précoce centrale (PNDS 2023)", "https://www.sfedp.org"), saisie=unique("+Plus de 2 mL", "Moins de 0,5 mL", "Plus de 20 mL", "Exactement 1 mL")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-049-05", "049-17", "imagerie", "Puberté", "unique", 7,
    "Retard pubertaire : quel examen simple oriente vers un retard constitutionnel ?",
    ["Âge osseux"],
    ["Main et poignet gauches", "Retardé d’au moins deux ans"],
    "Exploration",
    "Puberté vers 13 ans osseux chez le garçon.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 49 Puberté normale et pathologique", "https://www.cnpu.fr"), saisie=unique("+Âge osseux", "IRM cérébrale", "Caryotype", "Densitométrie")))
C(Carte("v70-049-06", "049-17", "signes", "Puberté", "unique", 7,
    "Retard pubertaire : quel volume testiculaire à 14 ans l’affirme ?",
    ["< 4 mL"],
    ["Orchidomètre de Prader", "Longueur < 25 mm"],
    "Seuil",
    "Fille : pas de seins à 13 ans.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 49 Puberté normale et pathologique", "https://www.cnpu.fr"), saisie=unique("+< 4 mL", "< 10 mL", "< 15 mL", "< 25 mL")))
C(Carte("v70-049-07", "049-24", "imagerie", "Puberté anormale", "unique", 7,
    "Fille de 6 ans, seins développés, FSH basse : quel examen ovarien ?",
    ["Échographie pelvienne"],
    ["Utérus > 35 mm", "Tumeur ou kyste"],
    "Exploration",
    "Puis IRM si origine centrale.",
    ("SFEDP · Société française d’endocrinologie et diabétologie pédiatrique, puberté précoce centrale (PNDS 2023)", "https://www.sfedp.org"), saisie=unique("+Échographie pelvienne", "Scanner", "Cœlioscopie", "Radiographie")))
C(Carte("v70-049-08", "049-25", "imagerie", "Puberté", "unique", 7,
    "Puberté précoce centrale chez un garçon : quelle imagerie systématique ?",
    ["IRM cérébrale"],
    ["Hamartome, gliome", "Cause organique fréquente"],
    "Repère",
    "Chez la fille aussi, surtout avant 6 ans.",
    ("SFEDP · Société française d’endocrinologie et diabétologie pédiatrique, puberté précoce centrale (PNDS 2023)", "https://www.sfedp.org"), saisie=unique("+IRM cérébrale", "Scanner thoracique", "Scintigraphie", "Échographie cardiaque")))
C(Carte("v70-049-09", "049-26", "imagerie", "Âge osseux", "unique", 7,
    "Os de 10 ans chez une fille de 7 ans : quel risque adulte ?",
    ["Petite stature définitive"],
    ["Soudure précoce", "Pic déjà passé"],
    "Imagerie",
    "Freination par analogue de LHRH.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 49 Puberté normale et pathologique", "https://www.cnpu.fr"), saisie=unique("+Petite stature définitive", "Gigantisme", "Scoliose certaine", "Pieds géants")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-049-10", "049-06", "mecanismes", "Puberté", "unique", 7,
    "Quel premier signal hormonal déclenche la puberté ?",
    ["Sécrétion pulsatile de GnRH"],
    ["Kisspeptine", "D’abord la nuit"],
    "Mécanisme",
    "Puis LH et FSH.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 49 Puberté normale et pathologique", "https://www.cnpu.fr"), saisie=unique("+Sécrétion pulsatile de GnRH", "Pic d’insuline", "Arrêt de la mélatonine seule", "Hausse d’adrénaline")))
C(Carte("v70-049-11", "049-12", "sante-publique", "Puberté précoce", "unique", 7,
    "Puberté précoce centrale : combien de filles pour un garçon ?",
    ["≈ 10"],
    ["Garçon : chercher une tumeur", "Fille : souvent idiopathique"],
    "Santé publique",
    "IRM chez tous.",
    ("SFEDP · Société française d’endocrinologie et diabétologie pédiatrique, puberté précoce centrale (PNDS 2023)", "https://www.sfedp.org"), saisie=unique("+≈ 10", "≈ 2", "≈ 100", "≈ 0,1")))
C(Carte("v70-049-12", "049-13", "etiologies", "Puberté précoce", "unique", 7,
    "Fille : puberté précoce centrale, quelle cause la plus fréquente ?",
    ["Idiopathique"],
    ["≈ 90 %", "Garçon : cause organique fréquente"],
    "Étiologie",
    "IRM quand même.",
    ("SFEDP · Société française d’endocrinologie et diabétologie pédiatrique, puberté précoce centrale (PNDS 2023)", "https://www.sfedp.org"), saisie=unique("+Idiopathique", "Hamartome", "Craniopharyngiome", "Hypothyroïdie")))
C(Carte("v70-049-13", "049-14", "etiologies", "Puberté précoce", "unique", 7,
    "Crises de rire incontrôlables et puberté à 3 ans : quelle lésion ?",
    ["Hamartome hypothalamique"],
    ["Épilepsie gélastique", "IRM"],
    "Étiologie",
    "Analogues de la GnRH.",
    ("SFEDP · Société française d’endocrinologie et diabétologie pédiatrique, puberté précoce centrale (PNDS 2023)", "https://www.sfedp.org"), saisie=unique("+Hamartome hypothalamique", "Craniopharyngiome", "Méningiome", "Kyste arachnoïdien")))
C(Carte("v70-049-14", "049-22", "signes", "Adrénarche", "unique", 7,
    "Adrénarche précoce : quel signe doit manquer pour rester bénin ?",
    ["Clitoromégalie"],
    ["Vitesse de croissance normale", "Avant 8 ans"],
    "Sémiologie",
    "Sinon : virilisation pathologique.",
    ("SFEDP · Société française d’endocrinologie et diabétologie pédiatrique, puberté précoce centrale (PNDS 2023)", "https://www.sfedp.org"), saisie=unique("+Clitoromégalie", "Odeur de transpiration", "Pilosité pubienne", "Comédons")))
C(Carte("v71-049-01", "049-24", "imagerie", "Nez et puberté", "unique", 7,
    "Puberté absente à 17 ans, ne sent aucune odeur : quelle structure manque à l’IRM ?",
    ["Bulbes olfactifs"],
    ["Syndrome de Kallmann", "Gonadotrophines basses"],
    "Structure",
    "Les neurones à GnRH migrent avec les nerfs olfactifs pendant la vie fœtale.",
    ("SFEDP · Société française d’endocrinologie et diabétologie pédiatrique, puberté précoce centrale (PNDS 2023)", "https://www.sfedp.org"), saisie=unique("+Bulbes olfactifs", "Tige pituitaire", "Chiasma", "Glande pinéale")))
C(Carte("v71-049-02", "049-24", "imagerie", "Puberté avancée", "unique", 6,
    "Seins développés à 6 ans : quel examen mesure utérus et ovaires ?",
    ["Échographie pelvienne"],
    ["Utérus de plus de 35 mm", "Kyste ovarien"],
    "Examen",
    "Un utérus impubère avec un gros kyste oriente vers une origine ovarienne.",
    ("SFEDP · Société française d’endocrinologie et diabétologie pédiatrique, puberté précoce centrale (PNDS 2023)", "https://www.sfedp.org"), saisie=unique("+Échographie pelvienne", "Hystérographie", "Scanner abdominal", "Cœlioscopie")))
C(Carte("v71-049-03", "049-02", "signes", "Vers treize ans et demi", "unique", 1,
    "Puberté masculine : comment nomme-t-on l’équivalent des premières règles ?",
    ["Spermarche"],
    ["Éjaculation nocturne", "Fertilité possible"],
    "Terme",
    "Elle survient vers 13 à 14 ans.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 49 Puberté normale et pathologique", "https://www.cnpu.fr"), saisie=unique("+Spermarche", "Adrénarche", "Ménarche", "Pubarche")))
C(Carte("v71-049-04", "049-17", "etiologies", "Il est juste en retard", "unique", 1,
    "Garçon de 14 ans et demi sans puberté, en bonne santé : quelle cause d’abord ?",
    ["Retard simple constitutionnel"],
    ["Âge osseux < 13 ans", "Diagnostic d’élimination"],
    "Cause",
    "C’est une cause bénigne, retenue après élimination des autres.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 49 Puberté normale et pathologique", "https://www.cnpu.fr"), saisie=unique("+Retard simple constitutionnel", "Syndrome de Kallmann avec anosmie", "Klinefelter", "Craniopharyngiome")))
C(Carte("v71-049-05", "049-17", "imagerie", "Une main qui raconte", "unique", 1,
    "Impubère à 14 ans : quelle radiographie demander d’abord ?",
    ["Âge osseux"],
    ["Main et poignet gauches", "Atlas de Greulich et Pyle"],
    "Examen",
    "Il se lit sur un cliché de la main gauche.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 49 Puberté normale et pathologique", "https://www.cnpu.fr"), saisie=unique("+Âge osseux", "Téléradiographie du rachis", "Panoramique dentaire", "Thorax")))
C(Carte("v71-049-06", "049-17", "seuils", "Un orchidomètre et des perles", "unique", 1,
    "Orchidomètre chez un garçon de 14 ans : quel volume signe l’absence de démarrage ?",
    ["< 4 mL"],
    ["Ou longueur < 25 mm", "Perles de Prader"],
    "Volume",
    "La longueur correspondante est de 25 mm.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 49 Puberté normale et pathologique", "https://www.cnpu.fr"), saisie=unique("+< 4 mL", "< 12 mL", "< 20 mL", "< 15 mL")))
C(Carte("v71-049-07", "049-17", "etiologies", "Papa aussi a grandi tard", "unique", 1,
    "Garçon petit, impubère à 14 ans, examen normal : quel élément rassure ?",
    ["Antécédents familiaux similaires"],
    ["Mère réglée tard", "Âge osseux en retard"],
    "Argument",
    "On l’interroge sur la puberté de ses parents.",
    ("Collège national des pédiatres universitaires (CNPU) · Pédiatrie, item 49 Puberté normale et pathologique", "https://www.cnpu.fr"), saisie=unique("+Antécédents familiaux similaires", "Fatigue récente", "Céphalées", "Anosmie")))
C(Carte("v71-049-08", "049-25", "imagerie", "Un utérus qui change de forme", "unique", 2,
    "Échographie d’une fille de 7 ans aux seins développés : quel aspect prouve l’action des œstrogènes ?",
    ["Utérus piriforme avec ligne endométriale"],
    ["Longueur supérieure à 35 mm", "Corps plus large que le col"],
    "Aspect",
    "L’utérus dépasse alors 35 mm.",
    ("SFEDP · Société française d’endocrinologie et diabétologie pédiatrique, puberté précoce centrale (PNDS 2023)", "https://www.sfedp.org"), saisie=unique("+Utérus piriforme avec ligne endométriale", "Utérus tubulaire de 25 mm", "Ovaires non vus", "Vessie épaissie")))
C(Carte("v71-049-09", "049-25", "imagerie", "L’atlas de la main", "unique", 1,
    "Estimer la maturation du squelette d’un enfant : quel cliché, quel atlas ?",
    ["Radio de main gauche, Greulich-Pyle"],
    ["Points d’ossification", "Avancé dans la puberté précoce"],
    "Méthode",
    "Il est avancé dans la puberté précoce.",
    ("SFEDP · Société française d’endocrinologie et diabétologie pédiatrique, puberté précoce centrale (PNDS 2023)", "https://www.sfedp.org"), saisie=unique("+Radio de main gauche, Greulich-Pyle", "Radio du genou, Lagrange", "Scanner du bassin, Risser", "Radio du crâne, Tanner")))
C(Carte("v71-049-10", "049-25", "seuils", "Des ovaires qui se réveillent", "unique", 3,
    "Ovaires d’une fillette mesurés à l’échographie : quelle taille traduit une activation hypophysaire ?",
    ["Plus de 2 mL"],
    ["Pic de LH sous LH-RH", "Atteinte symétrique"],
    "Volume",
    "Le test au LH-RH confirme l’origine centrale.",
    ("SFEDP · Société française d’endocrinologie et diabétologie pédiatrique, puberté précoce centrale (PNDS 2023)", "https://www.sfedp.org"), saisie=unique("+Plus de 2 mL", "Plus de 0,1 mL", "Plus de 20 mL", "Plus de 50 mL")))
C(Carte("v71-049-11", "049-25", "imagerie", "Chez lui, toujours", "unique", 1,
    "Testicules développés à 8 ans, LH élevée : quel examen réaliser dans tous les cas ?",
    ["IRM cérébrale"],
    ["Tumeur hypothalamique", "Cause retrouvée plus souvent que chez la fille"],
    "Imagerie",
    "Une lésion est plus fréquente que chez la fille.",
    ("SFEDP · Société française d’endocrinologie et diabétologie pédiatrique, puberté précoce centrale (PNDS 2023)", "https://www.sfedp.org"), saisie=unique("+IRM cérébrale", "Scanner abdominal", "Radiographie du thorax", "Échographie rénale")))
