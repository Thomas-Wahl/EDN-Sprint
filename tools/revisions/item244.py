"""Item 244 · Adénome hypophysaire."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

CEEDMM = ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org")
SFE = ("SFE · Consensus sur l’hyperprolactinémie, Ann Endocrinol 2006 ; prise en charge des adénomes hypophysaires", "https://www.sfendocrino.org")

LOT = Lot(items=[244], theme={244: "endo"}, icone={244: "brain"}, etiquette={244: "Adénome hypophysaire"})
C = LOT.cartes.append

C(Carte("adhy-tumoral", "244-01", "signes", "Syndrome tumoral hypophysaire", "multi", 1,
    "Signes du syndrome tumoral d’un macroadénome hypophysaire ?",
    ["Céphalées, hémianopsie bitemporale, paralysies oculomotrices"],
    ["Chiasma", "Sinus caverneux"],
    "Tumoral",
    "Un macroadénome (plus de 10 mm) peut donner des céphalées rétro-orbitaires, une atteinte visuelle par compression du chiasma (quadranopsie puis hémianopsie bitemporale, baisse d’acuité, atrophie optique), et par extension au sinus caverneux une paralysie du III, du IV ou du VI. Rhinorrhée de LCS en cas d’extension vers le sinus sphénoïdal.",
    CEEDMM, saisie=multiple("+Céphalées", "+Hémianopsie bitemporale", "+Paralysie oculomotrice", "+Baisse d’acuité visuelle", "Hémianopsie latérale homonyme", "Surdité unilatérale")))
C(Carte("adhy-champ", "244-01", "signes", "Atteinte du champ visuel", "single", 1,
    "Atteinte du champ visuel typique d’une compression chiasmatique ?",
    ["Hémianopsie bitemporale"],
    ["Fibres croisées", "Débute en temporal supérieur"],
    "Champ visuel",
    "La compression du chiasma par le bas atteint les fibres nasales croisées : quadranopsie temporale supérieure, puis hémianopsie bitemporale. Champ visuel (Goldmann ou automatisé) et OCT des fibres optiques à faire devant tout macroadénome au contact du chiasma.",
    CEEDMM, saisie=unique("+Hémianopsie bitemporale", "Hémianopsie latérale homonyme", "Scotome central unilatéral", "Quadranopsie inférieure homonyme")))
C(Carte("adhy-apoplexie", "244-01", "maladies", "Apoplexie hypophysaire", "multi", 2,
    "Signes d’une apoplexie hypophysaire ?",
    ["Céphalée brutale, baisse visuelle, ophtalmoplégie, insuffisance corticotrope aiguë"],
    ["Urgence", "Hydrocortisone"],
    "Apoplexie",
    "L’apoplexie hypophysaire est une nécrose hémorragique brutale d’un adénome : céphalée brutale intense, vomissements, baisse visuelle ou hémianopsie, ophtalmoplégie, syndrome méningé, troubles de conscience, et insuffisance corticotrope aiguë. Urgence : hydrocortisone sans attendre, IRM, avis neurochirurgical si atteinte visuelle grave.",
    CEEDMM, saisie=multiple("+Céphalée brutale", "+Baisse visuelle brutale", "+Ophtalmoplégie", "+Insuffisance corticotrope aiguë", "Polyurie hypertonique", "Galactorrhée isolée")))
C(Carte("adhy-hypersecretion", "244-02", "signes", "Hypersécrétions hypophysaires", "match", 1,
    "Associe chaque adénome sécrétant à son tableau clinique.",
    ["Prolactine : aménorrhée-galactorrhée ; GH : acromégalie ; ACTH : Cushing ; TSH : hyperthyroïdie"],
    ["Hypersécrétion", "Adénome fonctionnel"],
    "Sécrétion",
    "Adénome à prolactine (le plus fréquent) : aménorrhée-galactorrhée, infertilité, baisse de libido et dysfonction érectile chez l’homme. Adénome somatotrope : acromégalie (gigantisme avant la soudure des cartilages). Adénome corticotrope : maladie de Cushing. Adénome thyréotrope : hyperthyroïdie avec TSH non freinée. Adénome gonadotrope : le plus souvent cliniquement non sécrétant, révélé par un syndrome tumoral.",
    CEEDMM, saisie=appariement(("Adénome à prolactine", "Aménorrhée et galactorrhée"), ("Adénome somatotrope", "Acromégalie"), ("Adénome corticotrope", "Syndrome de Cushing"), ("Adénome thyréotrope", "Hyperthyroïdie avec TSH non freinée"))))
C(Carte("adhy-acromegalie", "244-02", "signes", "Signes d’acromégalie", "multi", 1,
    "Signes évocateurs d’acromégalie ?",
    ["Dysmorphie faciale, mains et pieds élargis, sueurs, canal carpien, HTA, diabète"],
    ["Évolution insidieuse", "Photographies anciennes"],
    "Acromégalie",
    "Acromégalie : syndrome dysmorphique d’installation lente (traits épaissis, prognathisme, écartement des dents, macroglossie, mains et pieds élargis, changement de pointure ou de bague), sueurs, céphalées, syndrome du canal carpien, arthropathies, apnées du sommeil, HTA, cardiomyopathie, diabète, polypes coliques. Comparer avec des photographies anciennes.",
    CEEDMM, saisie=multiple("+Élargissement des mains et des pieds", "+Prognathisme", "+Hypersudation", "+Syndrome du canal carpien", "+Apnées du sommeil", "Exophtalmie", "Amaigrissement")))
C(Carte("adhy-cushing", "244-02", "signes", "Signes d’hypercortisolisme", "multi", 2,
    "Signes les plus spécifiques d’un hypercortisolisme ?",
    ["Vergetures pourpres larges, amyotrophie proximale, ecchymoses, érythrose faciale"],
    ["Catabolisme protidique", "Obésité facio-tronculaire"],
    "Cushing",
    "Signes de l’hypercortisolisme : obésité facio-tronculaire, érythrose faciale, comblement des creux sus-claviculaires, bosse de bison, et surtout signes cataboliques plus spécifiques : vergetures pourpres larges, peau fine, ecchymoses faciles, amyotrophie proximale. Associés : HTA, diabète, ostéoporose, troubles psychiques, infections. Origine hypophysaire (maladie de Cushing) dans la majorité des Cushing ACTH-dépendants.",
    CEEDMM, saisie=multiple("+Vergetures pourpres larges", "+Amyotrophie proximale", "+Ecchymoses faciles", "+Érythrose faciale", "Mélanodermie isolée", "Hypotension orthostatique")))
C(Carte("adhy-prl-homme", "244-02", "signes", "Hyperprolactinémie de l’homme", "single", 2,
    "Mode de révélation habituel d’un prolactinome chez l’homme ?",
    ["Baisse de libido, dysfonction érectile, syndrome tumoral"],
    ["Diagnostic tardif", "Macroadénome"],
    "Homme",
    "Chez l’homme, l’hyperprolactinémie entraîne un hypogonadisme (baisse de libido, dysfonction érectile, infertilité, gynécomastie, rarement galactorrhée), souvent négligé : le diagnostic est tardif, au stade de macroprolactinome avec céphalées et troubles visuels. Chez la femme, l’aménorrhée-galactorrhée révèle plutôt un microadénome.",
    SFE, saisie=unique("+Baisse de libido, impuissance", "Galactorrhée abondante isolée", "Hyperthyroïdie biologique", "Polyurie")))
C(Carte("adhy-insuff", "244-03", "signes", "Insuffisance antéhypophysaire", "match", 1,
    "Associe chaque déficit hypophysaire à son tableau.",
    ["Corticotrope : asthénie, hypoglycémie, hyponatrémie ; thyréotrope : hypothyroïdie ; gonadotrope : aménorrhée, baisse de libido"],
    ["Pâleur", "Pas de mélanodermie"],
    "Déficit",
    "Insuffisance corticotrope : asthénie, hypotension, hypoglycémie, hyponatrémie de dilution, sans mélanodermie (pâleur) et sans hyperkaliémie (aldostérone préservée). Insuffisance thyréotrope : hypothyroïdie avec T4 libre basse et TSH normale ou basse. Insuffisance gonadotrope : aménorrhée, baisse de libido, dépilation, infertilité. Déficit somatotrope : retard de croissance chez l’enfant ; asthénie et adiposité chez l’adulte.",
    CEEDMM, saisie=appariement(("Déficit corticotrope", "Hypoglycémie et hyponatrémie"), ("Déficit thyréotrope", "T4 libre basse avec TSH non élevée"), ("Déficit gonadotrope", "Aménorrhée et baisse de libido"), ("Déficit somatotrope de l’enfant", "Ralentissement de la croissance"))))
C(Carte("adhy-paleur", "244-03", "signes", "Corticotrope ou surrénalienne", "sort", 2,
    "Insuffisance surrénale basse (corticotrope) ou périphérique ?",
    ["Basse : pâleur, pas d’hyperkaliémie ; périphérique : mélanodermie, hyperkaliémie"],
    ["ACTH", "Aldostérone"],
    "Origine",
    "Insuffisance corticotrope : ACTH basse, donc pâleur ; l’aldostérone, réglée par le système rénine-angiotensine, est préservée : pas d’hyperkaliémie ni de déshydratation majeure. Insuffisance surrénale périphérique (Addison) : ACTH élevée, mélanodermie, déficit en aldostérone avec hyperkaliémie et perte de sel.",
    CEEDMM, saisie=tri("Insuffisance corticotrope", "Insuffisance surrénale périphérique", a=["Pâleur", "Kaliémie normale", "ACTH basse ou normale"], b=["Mélanodermie", "Hyperkaliémie", "ACTH élevée"])))
C(Carte("adhy-urgence-hc", "244-03", "prises-en-charge", "Ordre de substitution", "single", 3,
    "Déficits corticotrope et thyréotrope : quelle substitution en premier ?",
    ["Hydrocortisone avant lévothyroxine"],
    ["Insuffisance surrénale aiguë", "Métabolisme du cortisol"],
    "Ordre",
    "En cas de déficit corticotrope et thyréotrope associés, l’hydrocortisone est débutée avant la lévothyroxine : la restauration de l’euthyroïdie accélère le catabolisme du cortisol et peut déclencher une insuffisance surrénale aiguë. Éducation : doublement des doses en cas de stress, injection en cas de vomissements, carte d’insuffisant surrénalien.",
    CEEDMM, saisie=unique("+Hydrocortisone avant lévothyroxine", "Lévothyroxine avant hydrocortisone", "Les deux en même temps sans précaution", "Seulement la lévothyroxine")))
C(Carte("adhy-di", "244-04", "signes", "Diabète insipide central", "multi", 1,
    "Signes d’un diabète insipide central ?",
    ["Polyurie hypotonique, polydipsie, soif, nycturie, préférence pour l’eau froide"],
    ["Urines diluées", "Natrémie"],
    "Diabète insipide",
    "Diabète insipide central (déficit en ADH) : polyurie abondante, hypotonique (osmolalité urinaire basse, souvent inférieure à 200-300 mOsm/kg), polydipsie, soif intense, nycturie, attirance pour l’eau glacée ; glycosurie absente. Natrémie normale ou haute ; hypernatrémie grave si l’accès à l’eau est limité (sujet âgé, troubles de conscience, nourrisson).",
    CEEDMM, saisie=multiple("+Polyurie hypotonique", "+Soif intense", "+Nycturie", "+Préférence pour l’eau froide", "Glycosurie", "Œdèmes des membres inférieurs")))
C(Carte("adhy-di-cause", "244-04", "etiologies", "Diabète insipide et adénome", "truefalse", 3,
    "Diabète insipide et lésions hypophysaires : vrai ou faux ?",
    ["Rare dans l’adénome ; évoque craniopharyngiome, métastase, infiltration, chirurgie"],
    ["Post-hypophyse", "Tige pituitaire"],
    "Cause",
    "Le diabète insipide est rare dans l’adénome hypophysaire non opéré et doit faire chercher une autre lésion de la région hypothalamo-hypophysaire : craniopharyngiome, germinome, métastase, histiocytose langerhansienne, sarcoïdose, hypophysite. Il est fréquent, souvent transitoire, après chirurgie hypophysaire. Desmopressine en traitement.",
    CEEDMM, saisie=vrai_faux("V Il est rare dans un adénome non opéré | Il est fréquent dans un adénome non opéré", "V Il évoque un craniopharyngiome ou une métastase | Il évoque un prolactinome", "F Il se traite par hydrochlorothiazide en première intention | Il se traite par desmopressine", "V Il peut suivre une chirurgie hypophysaire | Il ne survient pas après une chirurgie hypophysaire")))
C(Carte("adhy-bilan", "244-05", "biologie", "Bilan antéhypophysaire statique", "match", 2,
    "Associe chaque axe hypophysaire à son bilan statique.",
    ["Corticotrope : cortisol 8 h ; thyréotrope : T4L et TSH ; gonadotrope : testostérone ou œstradiol, LH, FSH ; somatotrope : IGF-1"],
    ["Prélèvement à 8 heures", "Ne pas doser la TSH seule"],
    "Bilan",
    "Bilan statique : cortisol à 8 heures (avec ACTH), T4 libre et TSH (la TSH seule est trompeuse en cas d’insuffisance thyréotrope), testostérone totale, LH et FSH chez l’homme, œstradiol, LH et FSH chez la femme (cycle régulier : axe probablement normal), IGF-1, prolactine. Des tests dynamiques complètent si besoin.",
    CEEDMM, saisie=appariement(("Axe corticotrope", "Cortisol à 8 heures"), ("Axe thyréotrope", "T4 libre et TSH"), ("Axe gonadotrope chez l’homme", "Testostérone, LH et FSH"), ("Axe somatotrope", "IGF-1"))))
C(Carte("adhy-tsh-piege", "244-05", "biologie", "Piège de la TSH", "single", 2,
    "T4 libre basse, TSH normale : interprétation ?",
    ["Insuffisance thyréotrope"],
    ["Origine haute", "TSH inappropriée"],
    "TSH",
    "Une T4 libre basse avec TSH normale ou basse (inappropriée) traduit une insuffisance thyréotrope d’origine hypothalamo-hypophysaire. Doser la seule TSH la méconnaîtrait. Le suivi sous lévothyroxine se fait alors sur la T4 libre, pas sur la TSH.",
    CEEDMM, saisie=unique("+Insuffisance thyréotrope", "Hypothyroïdie périphérique", "Euthyroïdie", "Hyperthyroïdie infraclinique")))
C(Carte("adhy-irm", "244-06", "imagerie", "Indications de l’IRM hypophysaire", "multi", 2,
    "Indications de l’IRM hypophysaire ?",
    ["Hyperprolactinémie confirmée inexpliquée, acromégalie, Cushing ACTH-dépendant, insuffisance hypophysaire, diabète insipide, syndrome chiasmatique"],
    ["Après la biologie", "Incidentalome"],
    "IRM",
    "L’IRM hypophysaire (coupes coronales et sagittales T1 avant et après gadolinium, T2) est demandée après confirmation biologique : hyperprolactinémie confirmée sans cause médicamenteuse ou autre, acromégalie (IGF-1 élevée, GH non freinée), Cushing ACTH-dépendant, insuffisance antéhypophysaire, diabète insipide central, et devant un syndrome chiasmatique ou des signes oculomoteurs. Le scanner ne sert qu’en cas de contre-indication.",
    CEEDMM, saisie=multiple("+Hyperprolactinémie confirmée sans cause médicamenteuse", "+Acromégalie confirmée", "+Insuffisance antéhypophysaire", "+Hémianopsie bitemporale", "Hyperprolactinémie sous neuroleptique avant arrêt", "Céphalées de tension")))
C(Carte("adhy-micro-macro", "244-06", "imagerie", "Micro ou macroadénome", "single", 1,
    "Seuil de taille séparant microadénome et macroadénome ?",
    ["10 mm"],
    ["IRM", "Syndrome tumoral"],
    "Taille",
    "Microadénome : moins de 10 mm, sans syndrome tumoral. Macroadénome : 10 mm ou plus, pouvant comprimer le chiasma ou envahir le sinus caverneux (bilan ophtalmologique obligatoire). Un macroadénome peut causer une hyperprolactinémie modérée par déconnexion de la tige, sans être un prolactinome.",
    CEEDMM, saisie=unique("+10 mm", "5 mm", "20 mm", "30 mm")))
C(Carte("adhy-prl-causes", "244-07", "etiologies", "Causes d’hyperprolactinémie", "multi", 1,
    "Causes d’hyperprolactinémie à éliminer avant l’IRM ?",
    ["Grossesse, médicaments, hypothyroïdie, insuffisance rénale, macroprolactinémie"],
    ["βhCG d’abord", "Médicaments antidopaminergiques"],
    "Hyperprolactinémie",
    "Avant d’évoquer un prolactinome : grossesse (βhCG), médicaments (neuroleptiques, métoclopramide, dompéridone, antidépresseurs, opiacés, œstrogènes à forte dose), hypothyroïdie périphérique (TRH), insuffisance rénale chronique, cirrhose, macroprolactinémie (forme inactive, à rechercher si asymptomatique), stimulation thoracique (zona, mamelon). Les lésions comprimant la tige donnent une hyperprolactinémie de déconnexion.",
    SFE, saisie=multiple("+Grossesse", "+Neuroleptiques", "+Hypothyroïdie périphérique", "+Insuffisance rénale chronique", "+Macroprolactinémie", "Hyperthyroïdie", "Hypercalcémie")))
C(Carte("adhy-prl-ordre", "244-07", "biologie", "Démarche devant une hyperprolactinémie", "order", 2,
    "Classe les étapes devant une hyperprolactinémie.",
    ["Contrôle, βhCG et médicaments, TSH et créatinine, IRM"],
    ["Éliminer les causes simples", "Imagerie en dernier"],
    "Démarche",
    "Contrôler la prolactinémie (prélèvement sans stress), éliminer une grossesse et une cause médicamenteuse, doser TSH et créatinine, rechercher une macroprolactinémie si le tableau est pauvre, puis seulement demander une IRM hypophysaire. Prolactinome : traitement de première intention par agoniste dopaminergique (cabergoline).",
    SFE, saisie=ordre("Contrôler la prolactinémie", "βhCG et revue des médicaments", "TSH et créatinine", "IRM hypophysaire")))
C(Carte("adhy-prl-neuroleptique", "244-07", "medicaments", "Hyperprolactinémie sous neuroleptique", "single", 2,
    "Aménorrhée sous rispéridone, prolactine élevée : première démarche ?",
    ["Évoquer la cause médicamenteuse, avis psychiatrique"],
    ["Antagonistes dopaminergiques", "Pas d’arrêt brutal"],
    "Médicament",
    "Les neuroleptiques, antagonistes dopaminergiques, sont une cause fréquente d’hyperprolactinémie. Discuter avec le psychiatre un changement de molécule (aripiprazole) ou une fenêtre thérapeutique ; si l’arrêt est impossible ou si la prolactine reste élevée après arrêt, IRM hypophysaire. Ne pas arrêter brutalement le traitement psychiatrique.",
    SFE, saisie=unique("+Cause médicamenteuse, avis psy", "Arrêt immédiat de la rispéridone", "IRM hypophysaire d’emblée", "Cabergoline d’emblée")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "adhy-tumoral": "edn-244-champ",
    "adhy-hypersecretion": "edn-244-acromegalie",
    "adhy-insuff": "edn-244-central",
    "adhy-di": "edn-244-diabete-insipide",
    "adhy-bilan": "edn-244-igf1",
    "adhy-irm": "edn-244-irm",
    "adhy-prl-causes": "edn-244-neuroleptiques"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("adhy-v-di", "244-04", "signes", "Signes du diabète insipide", "single", 5,
    "Polyurie à 6 L/j, osmolalité urinaire 100 mOsm/kg, glycémie normale : diagnostic à évoquer ?",
    ["Diabète insipide"],
    ["Urines diluées", "Soif", "ADH"],
    "Polyurie hypotonique",
    "Diabète insipide : polyurie hypotonique (osmolalité urinaire < 300 mOsm/kg), polydipsie, soif intense, nycturie, préférence pour l’eau froide. Central (déficit en ADH) ou néphrogénique (lithium, hypercalcémie). Diagnostic différentiel : potomanie. Natrémie élevée si l’accès à l’eau est limité.",
    CEEDMM, saisie=unique("+Diabète insipide", "Diabète sucré déséquilibré", "Syndrome de sécrétion inappropriée d’ADH", "Insuffisance surrénale aiguë")))
C(Carte("adhy-w-di1", "244-04", "biologie", "Signes du diabète insipide", "single", 6,
    "Diabète insipide central : natrémie si l’accès à l’eau est préservé ?",
    ["Normale ou légèrement élevée"],
    ["Soif", "Compensation", "Polydipsie"],
    "Équilibre hydrique",
    "Diabète insipide : polyurie hypotonique (> 3 L/j, osmolalité urinaire < 300 mOsm/kg), polydipsie, natrémie normale si la soif est conservée ; hypernatrémie si l’accès à l’eau est limité.",
    CEEDMM, saisie=unique("+Normale ou légèrement élevée", "Effondrée", "Inférieure à 120 mmol/L", "Basse avec urines très concentrées")))
C(Carte("adhy-w-di2", "244-04", "prises-en-charge", "Signes du diabète insipide", "single", 6,
    "Diabète insipide central confirmé : traitement ?",
    ["Desmopressine"],
    ["Analogue", "Hormone antidiurétique", "Voie nasale ou orale"],
    "Substitution",
    "Diabète insipide central : desmopressine (analogue de l’ADH) par voie orale ou nasale ; surveiller la natrémie (risque d’hyponatrémie). Le diabète insipide néphrogénique ne répond pas à la desmopressine.",
    CEEDMM, saisie=unique("+Desmopressine", "Hydrocortisone", "Furosémide", "Restriction hydrique stricte")))
C(Carte("adhy-w-tum1", "244-01", "signes", "Syndrome tumoral hypophysaire", "single", 6,
    "Macroadénome hypophysaire : céphalées et quel trouble visuel ?",
    ["Hémianopsie bitemporale"],
    ["Chiasma", "Champ visuel", "Compression"],
    "Atteinte du champ visuel",
    "Syndrome tumoral hypophysaire : céphalées rétro-orbitaires, troubles visuels (quadranopsie puis hémianopsie bitemporale par compression chiasmatique), paralysies oculomotrices (sinus caverneux).",
    CEEDMM, saisie=unique("+Hémianopsie bitemporale", "Hémianopsie latérale homonyme", "Scotome central unilatéral", "Cécité monoculaire transitoire brutale")))
C(Carte("adhy-w-tum2", "244-01", "imagerie", "Syndrome tumoral hypophysaire", "single", 6,
    "Suspicion d’adénome hypophysaire : examen d’imagerie de référence ?",
    ["IRM hypophysaire"],
    ["Coupes fines", "Gadolinium", "Selle turcique"],
    "Imagerie de la selle",
    "IRM hypophysaire avec injection de gadolinium : taille (micro < 10 mm, macro ≥ 10 mm), extension (chiasma, sinus caverneux). Bilan ophtalmologique (champ visuel) si macroadénome.",
    CEEDMM, saisie=unique("+IRM hypophysaire", "Scanner cérébral", "Radiographie de crâne", "TEP cérébrale au fluorodésoxyglucose")))
C(Carte("adhy-w-ia1", "244-03", "signes", "Insuffisance antéhypophysaire", "single", 6,
    "Insuffisance corticotrope : différence clinique avec l’insuffisance surrénale primaire ?",
    ["Pas de mélanodermie"],
    ["ACTH basse", "Pigmentation", "Peau pâle"],
    "Signe cutané",
    "Insuffisance corticotrope : asthénie, hypotension, hypoglycémie, hyponatrémie, sans mélanodermie (ACTH basse) ni hyperkaliémie (aldostérone préservée). Pâleur fréquente.",
    CEEDMM, saisie=unique("+Pas de mélanodermie", "Mélanodermie", "Hyperkaliémie", "Hypertension artérielle avec hypokaliémie")))
C(Carte("adhy-w-ia2", "244-03", "biologie", "Insuffisance antéhypophysaire", "single", 6,
    "Insuffisance gonadotrope chez la femme : profil hormonal ?",
    ["Œstradiol bas, FSH et LH basses"],
    ["Gonadotrophines", "Aménorrhée", "Origine haute"],
    "Bilan hormonal",
    "Insuffisance gonadotrope : œstradiol (ou testostérone) bas avec FSH et LH basses ou inappropriées. Insuffisance ovarienne primitive : œstradiol bas, FSH élevée.",
    CEEDMM, saisie=unique("+Œstradiol bas, FSH et LH basses", "Œstradiol bas, FSH élevée", "Prolactine basse", "Œstradiol élevé avec FSH et LH effondrées")))
C(Carte("adhy-w-hyper", "244-02", "signes", "Hypersécrétion antéhypophysaire", "single", 6,
    "Élargissement des mains et des pieds, prognathisme, sueurs : hypersécrétion ?",
    ["Hormone de croissance"],
    ["Acromégalie", "IGF-1", "Dysmorphie"],
    "Sécrétion en excès",
    "Acromégalie : excès de GH (IGF-1 élevé, GH non freinée par HGPO) : dysmorphie (mains, pieds, faciès), sueurs, céphalées, HTA, diabète, apnées, syndrome du canal carpien.",
    CEEDMM, saisie=unique("+Hormone de croissance", "Prolactine", "ACTH", "Thyréostimuline hypophysaire")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("adhy-x-ac1", "244-02", "signes", "Acromégalie", "multi", 5,
    "Acromégalie : modifications morphologiques évocatrices ?",
    ["Écartement des dents", "Changement de pointure", "Traits épaissis", "Prognathisme"],
    ["Visage", "Extrémités", "Photographies"],
    "Dysmorphie",
    "Acromégalie : traits épaissis, prognathisme, écartement des dents, élargissement des mains et des pieds (changement de pointure, de taille de bague), macroglossie, sueurs. Comparer avec des photographies anciennes ; avant la soudure des cartilages, l’excès de GH donne un gigantisme.",
    CEEDMM, saisie=multiple("+Écartement des dents", "+Changement de pointure", "+Traits épaissis", "+Prognathisme", "Exophtalmie bilatérale", "Alopécie frontale")))
C(Carte("adhy-x-ac2", "244-02", "complications", "Acromégalie", "single", 5,
    "Acromégalie : examen digestif de dépistage recommandé ?",
    ["Coloscopie"],
    ["Polypes", "Côlon", "Cancer"],
    "Complication",
    "L’acromégalie expose aux polypes coliques et au cancer colorectal : coloscopie au diagnostic. Autres complications : HTA, cardiomyopathie, diabète, syndrome d’apnées du sommeil, canal carpien, arthropathie.",
    CEEDMM, saisie=unique("+Coloscopie", "Fibroscopie œsogastrique", "Échographie hépatique", "Capsule du grêle")))
C(Carte("adhy-x-ac3", "244-02", "signes", "Hypersécrétion de GH", "single", 5,
    "Excès de GH avant la soudure des cartilages de croissance : tableau ?",
    ["Gigantisme"],
    ["Enfant", "Taille", "Croissance"],
    "Âge",
    "Avant la soudure des cartilages de croissance, l’hypersécrétion de GH donne un gigantisme (accélération de la croissance staturale) ; après, elle donne une acromégalie.",
    CEEDMM, saisie=unique("+Gigantisme", "Nanisme harmonieux", "Puberté précoce centrale", "Obésité")))
C(Carte("adhy-x-cu1", "244-02", "signes", "Hypercorticisme", "multi", 5,
    "Hypercortisolisme : répartition des graisses typique ?",
    ["Obésité facio-tronculaire", "Bosse de bison", "Comblement des creux sus-claviculaires", "Visage arrondi"],
    ["Tronc", "Nuque", "Face"],
    "Morphologie",
    "Hypercorticisme : obésité facio-tronculaire avec membres grêles, bosse de bison, comblement des creux sus-claviculaires, visage arrondi érythrosique ; signes plus spécifiques : vergetures pourpres larges, amyotrophie proximale, ecchymoses.",
    CEEDMM, saisie=multiple("+Obésité facio-tronculaire", "+Bosse de bison", "+Comblement des creux sus-claviculaires", "+Visage arrondi", "Obésité gynoïde des hanches", "Membres inférieurs volumineux")))
C(Carte("adhy-x-pr1", "244-02", "signes", "Prolactinome", "sort", 5,
    "Prolactinome : range chaque élément selon le sexe chez qui il est typique.",
    ["Aménorrhée-galactorrhée"],
    ["Femme", "Homme"],
    "Révélation",
    "Chez la femme, l’aménorrhée-galactorrhée révèle plutôt un microadénome. Chez l’homme, l’hyperprolactinémie entraîne un hypogonadisme (baisse de libido, dysfonction érectile) et le diagnostic se fait souvent au stade de macroprolactinome avec céphalées et troubles visuels.",
    CEEDMM, saisie=tri("Femme", "Homme", a=("Aménorrhée-galactorrhée", "Microadénome"), b=("Dysfonction érectile", "Macroprolactinome avec céphalées"))))
C(Carte("adhy-x-pr2", "244-02", "mecanismes", "Prolactinome", "truefalse", 5,
    "Hyperprolactinémie : vrai ou faux ?",
    ["Vrai"],
    ["Gonades", "GnRH", "Taille tumorale"],
    "Mécanisme",
    "L’hyperprolactinémie inhibe la GnRH et entraîne un hypogonadisme hypogonadotrope (aménorrhée, baisse de libido, infertilité, ostéoporose). Les adénomes hypophysaires les plus fréquents sont cliniquement non sécrétants.",
    CEEDMM, saisie=vrai_faux("V Elle entraîne un hypogonadisme | Elle entraîne une hypersécrétion de testostérone",
                         "V Elle peut causer une ostéoporose | Elle protège contre l’ostéoporose",
                         "V Les adénomes hypophysaires sont souvent non sécrétants | Les adénomes hypophysaires sont souvent des prolactinomes géants")))
C(Carte("adhy-x-ma1", "244-02", "signes", "Adénomes hypophysaires", "match", 5,
    "Associe chaque adénome à un signe d’hypersécrétion.",
    ["Somatotrope : canal carpien"],
    ["Hormone", "Peau", "Lait"],
    "Tableaux",
    "Adénome somatotrope (GH) : acromégalie, sueurs, canal carpien. Corticotrope (ACTH) : hypercorticisme, vergetures pourpres. Lactotrope : galactorrhée, hypogonadisme. Thyréotrope : hyperthyroïdie avec TSH non freinée.",
    CEEDMM, saisie=appariement(("Adénome somatotrope", "Syndrome du canal carpien"), ("Adénome corticotrope", "Vergetures pourpres"), ("Adénome lactotrope", "Galactorrhée"), ("Adénome thyréotrope", "Thyrotoxicose à TSH non freinée"))))
C(Carte("adhy-x-ac4", "244-02", "signes", "Acromégalie", "truefalse", 5,
    "Diagnostic clinique de l’acromégalie : vrai ou faux ?",
    ["Vrai"],
    ["Lenteur", "Photos", "Sueurs"],
    "Démarche",
    "L’installation de l’acromégalie est lente : le diagnostic est souvent tardif. Comparer avec des photographies anciennes ; rechercher sueurs, céphalées, canal carpien, ronflement. Biologie : IGF-1 élevée, GH non freinée par l’HGPO.",
    CEEDMM, saisie=vrai_faux("V Des photographies anciennes aident au diagnostic | Des photographies anciennes n’ont pas d’intérêt",
                         "V Le diagnostic est souvent tardif | Le diagnostic est souvent fait en quelques jours",
                         "V Une hypersudation est fréquente | Une peau très sèche est typique")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("adhy-y-di1", "244-04", "biologie", "Profil urinaire", "single", 5,
    "Diabète insipide : osmolalité urinaire typique ?",
    ["Inférieure à 300 mOsm/kg"],
    ["Hypotonie", "Dilution", "Urine"],
    "Biologie",
    "Le diabète insipide donne une polyurie hypotonique : osmolalité urinaire < 300 mOsm/kg (souvent < 200), sans glycosurie, avec natrémie normale ou haute.",
    CEEDMM, saisie=unique("+Inférieure à 300 mOsm/kg", "Supérieure à 800 mOsm/kg", "Égale à 600 mOsm/kg", "Supérieure à 1 200 mOsm/kg")))
C(Carte("adhy-y-di2", "244-04", "complications", "Accès à l’eau limité", "single", 5,
    "Diabète insipide chez un patient privé d’eau : complication ?",
    ["Hypernatrémie grave"],
    ["Soif", "Déshydratation", "Conscience"],
    "Complication",
    "Si l’accès à l’eau est limité (sujet âgé, troubles de conscience, post-opératoire), le diabète insipide entraîne une déshydratation intracellulaire avec hypernatrémie grave et troubles de conscience.",
    CEEDMM, saisie=unique("+Hypernatrémie grave", "Hyponatrémie profonde", "Hyperkaliémie menaçante", "Hypoglycémie sévère")))
C(Carte("adhy-y-di3", "244-04", "signes", "Clinique du diabète insipide", "truefalse", 4,
    "Diabète insipide central : vrai ou faux ?",
    ["Vrai"],
    ["Froid", "Nuit", "Sucre"],
    "Clinique",
    "Polyurie hypotonique, polydipsie, soif intense avec attirance pour l’eau glacée, nycturie ; glycosurie absente. Associé à un adénome hypophysaire, il doit faire chercher une autre lésion hypothalamo-hypophysaire.",
    SFE, saisie=vrai_faux("V La soif porte sur l’eau glacée | La soif porte sur les boissons chaudes",
                          "V La glycosurie est absente | La glycosurie est franche",
                          "V La polyurie persiste la nuit | La polyurie disparaît la nuit")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("adhy-z-cav", "244-01", "signes", "Extension au sinus caverneux", "single", 5,
    "Macroadénome hypophysaire avec ptosis et mydriase : extension vers ?",
    ["Sinus caverneux"],
    ["Latéral", "Oculomoteur", "Diplopie"],
    "Extension latérale",
    "L’extension latérale d’un adénome vers le sinus caverneux peut donner une paralysie du III (ptosis, mydriase), du IV ou du VI ; l’extension supérieure comprime le chiasma.",
    CEEDMM, saisie=unique("+Sinus caverneux", "Sinus sphénoïdal", "Troisième ventricule", "Lobe temporal")))
C(Carte("adhy-z-bilan", "244-01", "imagerie", "Bilan ophtalmologique", "multi", 5,
    "Macroadénome au contact du chiasma : bilan ophtalmologique ?",
    ["Champ visuel", "OCT des fibres optiques", "Acuité visuelle"],
    ["Chiasma", "Compression", "Suivi"],
    "Retentissement optique",
    "Devant tout macroadénome au contact du chiasma : acuité visuelle, champ visuel et OCT des fibres optiques ; avis neurochirurgical si atteinte visuelle grave.",
    CEEDMM, saisie=multiple("+Champ visuel", "+OCT des fibres optiques", "+Acuité visuelle", "Angiographie à la fluorescéine", "Électrorétinogramme")))
C(Carte("adhy-z-nasal", "244-01", "mecanismes", "Compression chiasmatique", "single", 5,
    "Compression du chiasma par le bas : fibres atteintes ?",
    ["Fibres nasales croisées"],
    ["Décussation", "Bitemporale", "Quadrant supérieur"],
    "Anatomie",
    "La compression du chiasma par le bas atteint les fibres nasales croisées, d’abord inférieures : quadranopsie bitemporale supérieure puis hémianopsie bitemporale.",
    CEEDMM, saisie=unique("+Fibres nasales croisées", "Fibres temporales directes", "Faisceau maculaire du nerf optique", "Radiations optiques occipitales")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("adhy-q-prl1", "244-07", "mecanismes", "Déconnexion", "single", 6,
    "Macroadénome non sécrétant comprimant la tige pituitaire : effet sur la prolactine ?",
    ["Hyperprolactinémie modérée"],
    ["Dopamine", "Tige", "Inhibition levée"],
    "Mécanisme",
    "Avant de retenir un prolactinome : éliminer grossesse, médicaments (neuroleptiques, métoclopramide), hypothyroïdie, insuffisance rénale, macroprolactine ; puis seulement IRM hypophysaire ; les lésions comprimant la tige donnent une hyperprolactinémie de déconnexion, souvent modérée ; prolactinome : agoniste dopaminergique en première intention.",
    SFE, saisie=unique("+Hyperprolactinémie modérée", "Prolactine effondrée", "Prolactine inchangée", "Hyperprolactinémie > 500 ng/mL")))
C(Carte("adhy-q-prl2", "244-07", "biologie", "Macroprolactine", "single", 6,
    "Hyperprolactinémie asymptomatique : forme biologique à éliminer ?",
    ["Macroprolactinémie"],
    ["Complexe", "Inactive", "Asymptomatique"],
    "Biologie",
    "La macroprolactine (complexe prolactine-IgG, peu active) donne une hyperprolactinémie sans symptôme ; elle est recherchée devant une hyperprolactinémie asymptomatique.",
    SFE, saisie=unique("+Macroprolactinémie", "Prolactinome géant", "Syndrome de Cushing", "Acromégalie")))
C(Carte("adhy-q-prl3", "244-07", "medicaments", "Prolactinome : traitement", "single", 4,
    "Prolactinome : traitement de première intention ?",
    ["Agoniste dopaminergique"],
    ["Cabergoline", "Dopamine", "Médical"],
    "Traitement",
    "Le prolactinome se traite en première intention par un agoniste dopaminergique (cabergoline), même en cas de macroadénome.",
    SFE, saisie=unique("+Agoniste dopaminergique", "Chirurgie transsphénoïdale", "Radiothérapie hypophysaire", "Neuroleptique")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("adhy-g-bil1", "244-05", "biologie", "Bilan hypophysaire : corticotrope", "single", 5,
    "Suspicion d’insuffisance corticotrope : dosage statique de première intention ?",
    ["Cortisol à 8 h"],
    ["Matin", "Surrénale"],
    "Axe",
    "Bilan antéhypophysaire statique : cortisol à 8 h (corticotrope), T4 libre avec TSH (thyréotrope), testostérone ou estradiol avec FSH-LH (gonadotrope), IGF-1 (somatotrope), prolactine ; tests dynamiques si besoin.",
    SFE, saisie=unique("+Cortisol à 8 h", "Cortisol libre urinaire", "ACTH à minuit", "Rénine plasmatique")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("adhy-f-irm1", "244-06", "biologie", "Hyperprolactinémie : macroadénome", "single", 6,
    "Macroadénome non sécrétant avec prolactine modérément élevée : mécanisme ?",
    ["Déconnexion de la tige"],
    ["Dopamine", "Compression"],
    "Interprétation",
    "IRM hypophysaire, demandée après confirmation biologique (hyperprolactinémie, acromégalie, Cushing ACTH-dépendant, insuffisance hypophysaire, diabète insipide) ; un macroadénome peut causer une hyperprolactinémie modérée par déconnexion de la tige (levée de l’inhibition dopaminergique) ; scanner seulement si contre-indication.",
    SFE, saisie=unique("+Déconnexion de la tige", "Sécrétion tumorale", "Insuffisance rénale", "Hypothyroïdie")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("adhy-d-cort1", "244-03", "maladies", "Insuffisance corticotrope", "single", 4,
    "Insuffisance surrénale d’origine hypophysaire : pourquoi pas d’hyperkaliémie ?",
    ["Aldostérone préservée"],
    ["Rénine-angiotensine", "Minéralocorticoïde"],
    "Mécanisme",
    "Insuffisance corticotrope : l’aldostérone, réglée par le système rénine-angiotensine, est préservée : pas d’hyperkaliémie ni de déshydratation majeure, pas de mélanodermie. Si hypothyroïdie associée, corriger le cortisol d’abord : la restauration de l’euthyroïdie accélère le catabolisme du cortisol (risque de crise aiguë). Éducation : doublement des doses en cas de stress.",
    CEEDMM, saisie=unique("+Aldostérone préservée", "Excès de cortisol", "Fuite rénale de potassium", "Hyperaldostéronisme associé")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("adhy-p-tum1", "244-01", "signes", "Syndrome tumoral hypophysaire", "match", 4,
    "Extension d’un adénome hypophysaire et signe : appariez.",
    ["Appariement"],
    ["Hypophyse", "Compression"],
    "Sémiologie",
    "Extension supérieure : compression du chiasma (quadranopsie temporale supérieure puis hémianopsie bitemporale). Extension latérale vers le sinus caverneux : paralysie du III. Tension de la dure-mère : céphalées rétro-orbitaires. Avis neurochirurgical si atteinte visuelle grave.",
    CEEDMM, saisie=appariement(("Extension supérieure", "Atteinte du chiasma"), ("Extension vers le sinus caverneux", "Paralysie du III"), ("Distension de la selle", "Céphalées rétro-orbitaires"))))
C(Carte("adhy-p-tum2", "244-01", "signes", "Atteinte visuelle précoce", "unique", 4,
    "Compression chiasmatique débutante : déficit visuel ?",
    ["Quadranopsie temporale supérieure"],
    ["Hypophyse", "Champ visuel"],
    "Champ visuel",
    "La compression du chiasma par le bas donne d’abord une quadranopsie temporale supérieure bilatérale, puis une hémianopsie bitemporale.",
    CEEDMM, saisie=unique("+Quadranopsie temporale supérieure", "Hémianopsie latérale homonyme", "Scotome central unilatéral", "Cécité monoculaire brutale")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("adhy-n2-prl1", "244-07", "etiologies", "Hyperprolactinémie sous neuroleptique", "order", 4,
    "Hyperprolactinémie sous antipsychotique : ordonnez la démarche.",
    ["Ordre"],
    ["Hypophyse", "Médicament"],
    "Démarche",
    "Éliminer grossesse, hypothyroïdie, insuffisance rénale, macroprolactinémie. Sous antipsychotique : discuter avec le psychiatre un changement de molécule (sans arrêt brutal), redoser la prolactine, puis IRM hypophysaire seulement si elle reste élevée après le changement ou si le tableau est atypique.",
    CEEDMM, saisie=ordre("Éliminer une grossesse", "Avis du psychiatre", "Changement de molécule", "IRM si prolactine élevée")))
C(Carte("adhy-n2-cor1", "244-03", "prises-en-charge", "Insuffisance hypophysaire : substitution", "unique", 4,
    "Insuffisance corticotrope et thyréotrope : hormone à substituer d’abord ?",
    ["Hydrocortisone"],
    ["Hypophyse", "Hormones"],
    "Ordre de substitution",
    "Corriger le cortisol d’abord : la restauration de l’euthyroïdie accélère le catabolisme du cortisol et peut déclencher une insuffisance surrénale aiguë. Pas de minéralocorticoïde (aldostérone réglée par le système rénine-angiotensine) ; doublement des doses en cas de stress.",
    CEEDMM, saisie=unique("+Hydrocortisone", "Lévothyroxine", "Fludrocortisone", "Œstroprogestatif")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("adhy-r2-irm1", "244-06", "imagerie", "IRM hypophysaire : indications", "truefalse", 3,
    "IRM hypophysaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Hypophyse", "Imagerie"],
    "Indications",
    "L’IRM hypophysaire est demandée après confirmation biologique d’un excès ou d’un déficit hormonal, ou devant un syndrome tumoral (céphalées, atteinte visuelle). Un macroadénome peut comprimer le chiasma ou envahir le sinus caverneux : bilan ophtalmologique (champ visuel). Le scanner ne sert qu’en cas de contre-indication.",
    CEEDMM, saisie=vrai_faux("V Après confirmation biologique | Avant tout dosage hormonal", "V Macroadénome : champ visuel | Macroadénome : examen visuel inutile", "V Scanner si contre-indication | Scanner en première intention")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("adhy-z2-cor1", "244-03", "medicaments", "Ordre de substitution hypophysaire", "unique", 2,
    "Déficits corticotrope et thyréotrope : pourquoi l’hydrocortisone d’abord ?",
    ["Euthyroïdie : catabolisme du cortisol accéléré"],
    ["Hypophyse", "Cortisol"],
    "Ordre",
    "Corriger le cortisol d’abord : la restauration de l’euthyroïdie accélère le catabolisme du cortisol et peut déclencher une insuffisance surrénale aiguë. Insuffisance corticotrope : pas d’hyperkaliémie ni de déshydratation majeure (aldostérone réglée par le système rénine-angiotensine) ; doublement des doses en cas de stress.",
    SFE, saisie=unique("+Euthyroïdie : catabolisme du cortisol accéléré", "Lévothyroxine inactive sans cortisol", "Hydrocortisone moins chère", "Interaction d’absorption digestive entre les deux hormones")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("adhy-a3-psy1", "244-07", "prises-en-charge", "Hyperprolactinémie sous antipsychotique", "truefalse", 2,
    "Hyperprolactinémie sous antipsychotique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Prolactine", "Psychiatrie"],
    "Conduite",
    "Hyperprolactinémie : contrôle, βhCG, médicaments (antipsychotiques, métoclopramide, œstrogènes à forte dose), TSH et créatinine, macroprolactinémie si le tableau est pauvre, puis IRM hypophysaire seulement si la prolactine reste élevée après arrêt ou changement. Ne pas arrêter brutalement le traitement psychiatrique : en discuter avec le psychiatre.",
    SFE, saisie=vrai_faux("V Avis du psychiatre avant de changer | Arrêt brutal de l’antipsychotique", "V IRM si persistance après changement | IRM en première intention", "V Rechercher une macroprolactinémie | Prolactine sans forme circulante")))
C(Carte("adhy-a3-thy1", "244-05", "biologie", "Insuffisance thyréotrope : suivi", "unique", 2,
    "Insuffisance thyréotrope sous lévothyroxine : paramètre de suivi ?",
    ["T4 libre"],
    ["Hypophyse", "Thyroïde"],
    "Suivi",
    "Bilan antéhypophysaire statique : cortisol à 8 h, T4 libre et TSH, FSH-LH avec œstradiol ou testostérone (cycle régulier rassurant), IGF-1, prolactine ; une T4 libre basse avec TSH normale traduit une insuffisance thyréotrope d’origine hypothalamo-hypophysaire ; le suivi sous lévothyroxine se fait alors sur la T4 libre ; tests dynamiques si besoin.",
    SFE, saisie=unique("+T4 libre", "TSH", "T3 reverse", "Thyroglobuline")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("adhy-f3-ant1", "244-03", "biologie", "Insuffisance thyréotrope : biologie", "unique", 2,
    "Insuffisance thyréotrope : profil biologique ?",
    ["T4L basse et TSH non élevée"],
    ["Hypophyse", "Thyroïde"],
    "Profil",
    "Insuffisance antéhypophysaire : corticotrope (asthénie, hypoglycémie, hyponatrémie de dilution, pâleur, pas d’hyperkaliémie ni de mélanodermie), thyréotrope (T4L basse avec TSH normale ou basse, inadaptée : ne pas se fier à la TSH seule), gonadotrope (œstradiol ou testostérone bas avec FSH et LH non élevées), somatotrope ; substituer l’hydrocortisone avant la lévothyroxine.",
    CEEDMM, saisie=unique("+T4L basse et TSH non élevée", "T4L basse et TSH très élevée", "T4L élevée et TSH effondrée", "T3 élevée et TSH élevée")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("adhy-g3-somat1", "244-05", "biologie", "Insuffisance somatotrope : dosage", "unique", 3,
    "Bilan statique de l’axe somatotrope chez l’adulte : dosage ?",
    ["IGF-1"],
    ["Hypophyse", "Hormones"],
    "Dosage",
    "Bilan antéhypophysaire statique : corticotrope (cortisol à 8 h), thyréotrope (T4 libre + TSH), gonadotrope (testostérone ou œstradiol + LH, FSH), somatotrope (IGF-1), lactotrope (prolactine) ; tests dynamiques (hypoglycémie insulinique, Synacthène) en milieu spécialisé.",
    CEEDMM, saisie=unique("+IGF-1", "GH aléatoire", "Prolactine", "Cortisol libre urinaire")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("adhy-l3-iah1", "244-03", "maladies", "Insuffisance antéhypophysaire", "truefalse", 2,
    "Insuffisance antéhypophysaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Hypophyse", "Hormones"],
    "Antéhypophysaire",
    "Insuffisance antéhypophysaire : déficit corticotrope (aldostérone réglée par le système rénine-angiotensine : pas d’hyperkaliémie ni de déshydratation majeure, pâleur), thyréotrope (T4 basse, TSH non élevée), gonadotrope (hypogonadisme), somatotrope (adiposité chez l’adulte) ; la restauration de l’euthyroïdie accélère le catabolisme du cortisol et peut déclencher une insuffisance surrénale aiguë : substituer le cortisol avant la thyroxine ; doublement des doses d’hydrocortisone en cas de stress.",
    CEEDMM, saisie=vrai_faux("V Cortisol substitué avant la thyroxine | Thyroxine avant le cortisol", "V Doublement de l’hydrocortisone en cas de stress | Arrêt de l’hydrocortisone en cas de fièvre", "F Déficit thyréotrope : TSH très élevée | Déficit thyréotrope : TSH non élevée")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("adhy-m3-bil1", "244-05", "biologie", "Bilan antéhypophysaire statique", "match", 2,
    "Associer chaque axe hypophysaire à son bilan statique",
    ["Appariement"],
    ["Hypophyse", "Bilan"],
    "Statique",
    "Bilan antéhypophysaire statique : corticotrope : cortisol à 8 h (± ACTH) ; thyréotrope : T4 libre et TSH (une T4 libre basse avec TSH normale traduit une insuffisance thyréotrope : doser la seule TSH la méconnaîtrait) ; gonadotrope : œstradiol ou testostérone avec FSH et LH (cycle régulier rassurant chez la femme : axe probablement normal) ; somatotrope : IGF-1 ; prolactine ; des tests dynamiques complètent si besoin.",
    CEEDMM, saisie=appariement(("Corticotrope", "Cortisol à 8 h"), ("Thyréotrope", "T4 libre avec TSH"), ("Somatotrope", "IGF-1"), ("Gonadotrope chez l’homme", "Testostérone avec LH"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("adhy-ov2-gon1", "244-05", "biologie", "Bilan statique gonadotrope masculin", "unique", 3,
    "Homme : testostérone basse, LH et FSH normales : interprétation ?",
    ["Insuffisance gonadotrope"],
    ["Hypophyse", "Rétrocontrôle"],
    "Inappropriée",
    "Une hormone périphérique basse avec des stimulines normales (donc inappropriées) traduit une atteinte centrale : testostérone basse avec LH et FSH normales ou basses = insuffisance gonadotrope ; dans l’insuffisance testiculaire primitive, LH et FSH sont élevées ; même logique pour une T4 libre basse avec TSH normale (insuffisance thyréotrope).",
    CEEDMM, saisie=unique("+Insuffisance gonadotrope", "Insuffisance testiculaire primitive", "Axe gonadotrope normal", "Résistance aux androgènes")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("adhy-q3-cyc1", "244-05", "biologie", "Bilan antéhypophysaire : axe gonadotrope", "unique", 2,
    "Femme non ménopausée : élément rassurant sur l’axe gonadotrope ?",
    ["Cycles réguliers"],
    ["Hypophyse", "Femme"],
    "Axe gonadotrope",
    "Bilan antéhypophysaire statique : corticotrope (cortisol à 8 h), thyréotrope (T4 libre et TSH : une T4 libre basse avec TSH normale signe une insuffisance thyréotrope), gonadotrope (cycle régulier rassurant chez la femme ; œstradiol, FSH, LH ; testostérone chez l’homme), somatotrope (IGF-1), prolactine ; des tests dynamiques complètent si besoin.",
    SFE, saisie=unique("+Cycles réguliers", "Prolactine normale", "Pilosité normale", "Libido conservée")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("adhy-r3-cau1", "244-04", "etiologies", "Diabète insipide central : causes", "multiple", 2,
    "Diabète insipide central : causes à rechercher ?",
    ["Craniopharyngiome", "Histiocytose langerhansienne", "Germinome"],
    ["Hypophyse", "Polyurie"],
    "Causes",
    "Diabète insipide : polyuro-polydipsie avec osmolalité urinaire basse ; central : tumeur (craniopharyngiome, germinome), histiocytose langerhansienne, traumatisme, chirurgie hypophysaire, infiltration ; il doit faire chercher une autre lésion de la région hypothalamo-hypophysaire ; néphrogénique : lithium, hypercalcémie ; privé d’eau : hypernatrémie et troubles de conscience.",
    CEEDMM, saisie=multiple("+Craniopharyngiome", "+Histiocytose langerhansienne", "+Germinome", "Traitement par lithium", "Hypercalcémie")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("adhy-ov1-rh", "244-04", "imagerie", "Polyuro-polydipsie : épreuve diagnostique", "unique", 3,
    "Polyuro-polydipsie hypotonique : épreuve distinguant potomanie et diabète insipide ?",
    ["Restriction hydrique stricte"],
    ["Osmolalité urinaire", "Desmopressine"],
    "Épreuve hospitalière",
    "Polyuro-polydipsie hypotonique : l’épreuve de restriction hydrique, réalisée à l’hôpital sous surveillance (poids, natrémie, osmolalités), distingue la potomanie (les urines se concentrent) du diabète insipide (urines qui restent diluées malgré la déshydratation) ; la réponse à la desmopressine sépare ensuite diabète insipide central et néphrogénique ; le dosage de la copeptine est une alternative.",
    SFE, saisie=unique("+Restriction hydrique stricte", "Test au Synacthène", "HGPO", "Freinage à la dexaméthasone")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-244-01", "244-01", "signes", "Adénome hypophysaire", "unique", 5,
    "Céphalée brutale, vomissements, diplopie, adénome connu : complication ?",
    ["Apoplexie hypophysaire"],
    ["Nécrose hémorragique", "Hydrocortisone"],
    "Sémiologie",
    "Urgence : hydrocortisone, IRM, avis neurochirurgical si trouble visuel.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Apoplexie hypophysaire", "Migraine ophtalmique", "Thrombophlébite", "Méningite")))
C(Carte("v70-244-02", "244-01", "signes", "Adénome hypophysaire", "unique", 5,
    "Tumeur supra-sellaire calcifiée de l’enfant ?",
    ["Craniopharyngiome"],
    ["Retard de croissance", "Diabète insipide"],
    "Sémiologie",
    "Calcifications et kystes au-dessus de la selle : craniopharyngiome.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Craniopharyngiome", "Adénome", "Méningiome", "Médulloblastome")))
C(Carte("v70-244-03", "244-01", "signes", "Adénome hypophysaire", "unique", 5,
    "Adénome vers le sinus caverneux : quel nerf crânien est touché en premier ?",
    ["III"],
    ["Ptosis, mydriase", "Diplopie"],
    "Anatomie",
    "III, IV, VI et V1 cheminent dans le sinus caverneux ; le III est le plus souvent atteint.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+III", "I", "VII", "XII")))
C(Carte("v70-244-04", "244-03", "signes", "Insuffisance hypophysaire", "unique", 5,
    "Insuffisance antéhypophysaire : aspect de la peau ?",
    ["Pâle, fine, dépilée"],
    ["Face vieillotte", "ACTH basse"],
    "Sémiologie",
    "Peau pâle et fine, dépilation, rides fines : contraste avec Addison.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Pâle, fine, dépilée", "Bronzée", "Vergetures pourpres", "Violacée")))
C(Carte("v70-244-05", "244-03", "signes", "Insuffisance hypophysaire", "unique", 5,
    "Insuffisance hypophysaire du post-partum : premier signe ?",
    ["Absence de montée de lait"],
    ["Sheehan", "Hémorragie de la délivrance"],
    "Sémiologie",
    "Nécrose hypophysaire après hémorragie : agalactie, puis aménorrhée.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Absence de montée de lait", "Fièvre avec mastodynie", "Mastite", "Hypertension")))
C(Carte("v70-244-06", "244-03", "biologie", "Insuffisance hypophysaire", "unique", 5,
    "Déficit en GH de l’adulte : test de stimulation ?",
    ["Hypoglycémie insulinique"],
    ["Réponse GH et cortisol", "Surveillance"],
    "Exploration",
    "L’hypoglycémie insulinique explore GH et ACTH ; contre-indiquée si épilepsie, coronaropathie.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Hypoglycémie insulinique", "Freinage à la dexaméthasone", "HGPO", "Restriction hydrique")))
C(Carte("v70-244-07", "244-04", "mecanismes", "Diabète insipide", "unique", 5,
    "Diabète insipide néphrogénique : médicament responsable classique ?",
    ["Lithium"],
    ["Trouble bipolaire", "Résistance à l’ADH"],
    "Mécanisme",
    "Le lithium rend le tube insensible à l’ADH ; hypercalcémie, hypokaliémie aussi.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Lithium", "Metformine", "Aspirine", "Valproate")))
C(Carte("v70-244-08", "244-04", "biologie", "Diabète insipide", "unique", 6,
    "Copeptine : à quoi sert ce dosage ?",
    ["Distinguer diabète insipide et potomanie"],
    ["Fragment de la pré-vasopressine", "Test au sérum salé"],
    "Biologie",
    "La copeptine stimulée est basse en cas de diabète insipide central.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Distinguer diabète insipide et potomanie", "Confirmer une insuffisance surrénale", "Dépister l’Addison", "Suivre un cancer")))
C(Carte("v70-244-09", "244-04", "prises-en-charge", "Diabète insipide", "unique", 5,
    "Diabète insipide : risque principal si le patient ne peut pas boire ?",
    ["Déshydratation hypernatrémique"],
    ["Coma, opération", "Natrémie"],
    "Prise en charge",
    "Au bloc ou en coma, compenser les pertes d’eau et poursuivre la desmopressine.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Déshydratation hypernatrémique", "Alcalose", "Hyponatrémie de dilution", "Hyperkaliémie")))
C(Carte("v70-244-10", "244-06", "imagerie", "Hypophyse", "unique", 5,
    "IRM hypophysaire : injection de quel produit ?",
    ["Gadolinium"],
    ["Microadénome peu rehaussé", "Séquences dynamiques"],
    "Imagerie",
    "L’adénome se rehausse moins et plus tard que l’hypophyse saine.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Gadolinium", "Iode", "Baryum", "Technétium")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-244-11", "244-01", "etiologies", "Tumeur hypophysaire", "unique", 6,
    "Adénome hypophysaire le plus fréquent : lequel ?",
    ["À prolactine"],
    ["40 à 50 %", "Agoniste dopaminergique"],
    "Étiologie",
    "Viennent ensuite les adénomes non fonctionnels.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+À prolactine", "Mixte GH et TSH", "À ACTH", "À TSH")))
C(Carte("v70-244-12", "244-02", "biologie", "Acromégalie", "unique", 6,
    "Acromégalie : quel dosage unique sert au dépistage ?",
    ["IGF-1"],
    ["Stable sur 24 heures", "Norme selon l’âge"],
    "Biologie",
    "Confirmation : absence de freinage de la GH sous HGPO.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+IGF-1", "GH de base", "Cortisol", "Insuline")))
C(Carte("v70-244-13", "244-04", "etiologies", "Diabète insipide", "unique", 6,
    "Polyurie transitoire en fin de grossesse : quelle enzyme placentaire ?",
    ["Vasopressinase"],
    ["Détruit l’ADH", "Desmopressine efficace"],
    "Biologie",
    "La desmopressine résiste à l’enzyme ; le trouble cède après l’accouchement.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Vasopressinase", "Aromatase", "Lactase", "11β-hydroxylase")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-244-14", "244-01", "signes", "Adénome hypophysaire", "unique", 7,
    "Tumeur de l’hypophyse : où siège typiquement la céphalée ?",
    ["Rétro-orbitaire ou frontale"],
    ["Distension de la dure-mère", "Permanente ou intermittente"],
    "Anatomie",
    "Souvent sans valeur localisatrice nette.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Rétro-orbitaire ou frontale", "Occipitale", "Mandibulaire", "Hémicrânienne postérieure")))
C(Carte("v70-244-15", "244-02", "biologie", "Adénome hypophysaire", "unique", 7,
    "Acromégalie : quel test confirme l’excès de GH ?",
    ["HGPO sans freinage de GH"],
    ["75 g de sucre", "Nadir > 0,4 µg/L"],
    "Exploration",
    "L’IGF-1 élevée oriente avant.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+HGPO sans freinage de GH", "Synacthène", "Freinage à la dexaméthasone", "Test à la TRH seule")))
C(Carte("v70-244-16", "244-02", "signes", "Adénome hypophysaire", "unique", 7,
    "Acromégalie : quelle complication cardiaque domine ?",
    ["Cardiomyopathie hypertrophique"],
    ["HTA associée", "Première cause de décès"],
    "Sémiologie",
    "ETT dès le diagnostic.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Cardiomyopathie hypertrophique", "Endocardite", "Péricardite", "Sténose pulmonaire")))
C(Carte("v70-244-17", "244-03", "biologie", "Insuffisance antéhypophysaire", "unique", 7,
    "Insuffisance corticotrope : quel cortisol de 8 heures affirme le déficit ?",
    ["< 30 à 50 µg/L"],
    ["Sinon test dynamique", "ACTH non élevée"],
    "Seuil",
    "Traiter sans attendre si malaise.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+< 30 à 50 µg/L", "> 180 µg/L", "> 300 µg/L", "Entre 120 et 150 µg/L")))
C(Carte("v70-244-18", "244-03", "signes", "Insuffisance antéhypophysaire", "unique", 7,
    "Insuffisance hypophysaire de l’enfant : quel signe attire l’attention ?",
    ["Cassure de la croissance"],
    ["Hypoglycémies néonatales", "Micropénis"],
    "Sémiologie",
    "IRM hypophysaire systématique.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Cassure de la croissance", "Puberté précoce", "Macrocéphalie", "Obésité avec avance staturale")))
C(Carte("v70-244-19", "244-04", "imagerie", "Diabète insipide", "unique", 7,
    "Diabète insipide central : que montre l’IRM en T1 ?",
    ["Perte de l’hypersignal posthypophysaire"],
    ["Stock d’ADH vidé", "Tige à examiner"],
    "Imagerie",
    "Tige épaissie : infiltration ou germinome.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Perte de l’hypersignal posthypophysaire", "Selle turcique calcifiée", "Épiphyse agrandie", "Kyste arachnoïdien temporal")))
C(Carte("v70-244-20", "244-04", "medicaments", "Diabète insipide", "unique", 7,
    "Desmopressine : quel est son principal danger ?",
    ["Hyponatrémie"],
    ["Excès d’eau bue", "Convulsions"],
    "Traitement",
    "Laisser une phase de polyurie avant la dose suivante.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Hyponatrémie", "Hypercalcémie", "Hypomagnésémie", "Hyperkaliémie")))
C(Carte("v70-244-21", "244-06", "imagerie", "Adénome hypophysaire", "unique", 7,
    "IRM : que montre une posthypophyse normale en T1 ?",
    ["Hypersignal spontané"],
    ["Absent dans le diabète insipide", "Vasopressine stockée"],
    "Imagerie",
    "Sa disparition n’est pas toujours pathologique.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Hypersignal spontané", "Vide total", "Vide de flux", "Prise de contraste annulaire")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-244-22", "244-06", "imagerie", "Hypophyse", "unique", 7,
    "Adénome hypophysaire : quel sinus veineux voisin peut-il envahir ?",
    ["Caverneux"],
    ["Paralysie oculomotrice", "Carotide engainée"],
    "Imagerie",
    "Exérèse alors incomplète.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Caverneux", "Sagittal supérieur", "Droit", "Sigmoïde")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-244-23", "244-01", "signes", "Adénome hypophysaire", "unique", 7,
    "Hémianopsie bitemporale : quelle gêne dans la vie courante ?",
    ["Heurte les objets latéraux"],
    ["Accrochages en voiture", "Acuité conservée"],
    "Sémiologie",
    "Champ visuel à faire même sans plainte.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Heurte les objets latéraux", "Voit double de près", "Ne lit plus les couleurs", "Éblouissement nocturne")))
C(Carte("v70-244-24", "244-02", "signes", "Hypersécrétion hypophysaire", "unique", 7,
    "Acromégalie : quel signe demander au conjoint ?",
    ["Ronflements"],
    ["Apnées du sommeil", "Macroglossie"],
    "Sémiologie",
    "Sueurs nocturnes aussi.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Ronflements", "Grincements de dents", "Cauchemars", "Anorexie")))
C(Carte("v70-244-25", "244-02", "signes", "Hypersécrétion hypophysaire", "unique", 7,
    "Adénome thyréotrope : quel profil sanguin ?",
    ["TSH normale ou haute, T4L haute"],
    ["Thyrotoxicose avec goitre", "Sécrétion inappropriée"],
    "Sémiologie",
    "À différencier d’une résistance aux hormones.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+TSH normale ou haute, T4L haute", "TSH basse, T4L haute", "TSH haute, T4L basse", "TSH basse, T4L basse")))
C(Carte("v70-244-26", "244-03", "signes", "Insuffisance antéhypophysaire", "unique", 7,
    "Après l’accouchement, quel premier signe évoque un syndrome de Sheehan ?",
    ["Absence de montée laiteuse"],
    ["Hémorragie de la délivrance", "Aménorrhée durable"],
    "Sémiologie",
    "Nécrose de l’antéhypophyse.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Absence de montée laiteuse", "Galactorrhée", "Lochies abondantes", "Frissons")))
C(Carte("v70-244-27", "244-03", "biologie", "Insuffisance antéhypophysaire", "unique", 7,
    "Insuffisance hypophysaire : quelle anomalie sanguine courante ?",
    ["Anémie normocytaire"],
    ["Arégénérative", "Hyponatrémie associée"],
    "Biologie",
    "Hypoglycémie possible, surtout chez l’enfant.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Anémie normocytaire", "Anémie macrocytaire régénérative", "Hyperplaquettose", "Polyglobulie")))
C(Carte("v70-244-28", "244-04", "signes", "Diabète insipide", "unique", 7,
    "Diabète insipide central : pour quel type de boisson existe une envie caractéristique ?",
    ["Eau glacée"],
    ["Jour et nuit", "Début brutal"],
    "Sémiologie",
    "Dans la potomanie, la nuit est épargnée.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Eau glacée", "Lait chaud", "Boissons sucrées", "Alcool")))
C(Carte("v71-244-01", "244-03", "biologie", "Hormones basses de la femme", "unique", 6,
    "Ovaires sains, hypophyse défaillante : que valent les gonadotrophines ?",
    ["FSH et LH basses"],
    ["Œstradiol effondré", "Aménorrhée"],
    "Profil",
    "Dans la ménopause, la même carence en œstradiol s’accompagne d’une FSH haute.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+FSH et LH basses", "FSH et LH hautes", "FSH haute isolée", "LH haute isolée")))
C(Carte("v71-244-02", "244-03", "mecanismes", "Potassium préservé", "unique", 7,
    "Quelle hormone surrénalienne échappe au contrôle de l’ACTH ?",
    ["Aldostérone préservée"],
    ["Commande par la rénine", "Pas de mélanodermie"],
    "Raison",
    "La natrémie peut baisser, elle, par manque de cortisol.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Aldostérone préservée", "Cortisol normal", "Rein malade", "Apport faible")))
C(Carte("v71-244-03", "244-03", "medicaments", "Ordre des hormones", "unique", 7,
    "Deux déficits, cortisol et thyroïde : quelle hormone remplace-t-on en premier ?",
    ["Hydrocortisone"],
    ["Éviter une crise surrénalienne", "24 à 48 heures avant"],
    "Hormone",
    "La thyroxine accélère la destruction du peu de cortisol restant.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Hydrocortisone", "Lévothyroxine", "Œstradiol", "Hormone de croissance")))
C(Carte("v71-244-04", "244-03", "biologie", "Thyroïde mal commandée", "unique", 6,
    "Quel profil a l’hypothyroïdie d’origine hypophysaire ?",
    ["T4L basse, TSH non élevée"],
    ["Suivi sur la T4L", "TSH trompeuse"],
    "Profil",
    "Une TSH seule passe donc à côté du diagnostic.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+T4L basse, TSH non élevée", "T4L basse, TSH très haute", "T4L haute, TSH basse", "T4L normale, TSH haute")))
C(Carte("v71-244-05", "244-03", "signes", "Peau de l’hypopituitaire", "unique", 5,
    "Quelle teinte de peau évoque une insuffisance antéhypophysaire ?",
    ["Pâle"],
    ["ACTH basse", "Dépilation des aisselles"],
    "Teinte",
    "L’insuffisance surrénale primaire fonce au contraire la peau.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Pâle", "Bronzée", "Jaune", "Violacée")))
C(Carte("v71-244-06", "244-03", "signes", "Courbe de taille", "unique", 4,
    "Quelle anomalie du carnet de santé fait penser à l’hypophyse ?",
    ["Cassure de la croissance"],
    ["Taille qui quitte son couloir", "IRM"],
    "Signe",
    "Le craniopharyngiome est la tumeur à chercher.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Cassure de la croissance", "Puberté précoce", "Obésité", "Peau foncée")))
C(Carte("v71-244-07", "244-03", "biologie", "Sang de l’hypopituitaire", "unique", 6,
    "Quelle anémie accompagne une insuffisance hypophysaire ?",
    ["Normocytaire"],
    ["Modérée", "Hyponatrémie parfois"],
    "Type",
    "Elle se corrige avec les hormones manquantes.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Normocytaire", "Microcytaire", "Hémolytique", "Mégaloblastique")))
C(Carte("v71-244-08", "244-01", "maladies", "Tumeur calcifiée", "unique", 5,
    "Quelle tumeur près de l’hypophyse contient des calcifications chez l’enfant ?",
    ["Craniopharyngiome"],
    ["Kyste et calcium", "Croissance ralentie"],
    "Tumeur",
    "Après l’opération, une obésité hypothalamique est fréquente.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Craniopharyngiome", "Méningiome", "Prolactinome", "Gliome du tronc")))
C(Carte("v71-244-09", "244-01", "signes", "Fibres croisées", "unique", 6,
    "Quelles fibres le chiasma fait-il passer de l’autre côté ?",
    ["Fibres nasales"],
    ["Champ temporal perdu", "Compression par le bas"],
    "Fibres",
    "Les fibres temporales restent du même côté.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Fibres nasales", "Fibres temporales", "Fibres maculaires directes", "Fibres motrices")))
C(Carte("v71-244-10", "244-01", "signes", "Quart de champ", "unique", 7,
    "Quel déficit débute une compression du chiasma par en dessous ?",
    ["Quadranopsie bitemporale supérieure"],
    ["Adénome qui monte", "Puis hémianopsie"],
    "Déficit",
    "Un craniopharyngiome, qui descend, commence par le quart inférieur.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Quadranopsie bitemporale supérieure", "Quadranopsie nasale inférieure", "Hémianopsie latérale homonyme", "Scotome central")))
C(Carte("v71-244-11", "244-01", "maladies", "Adénome fréquent", "unique", 4,
    "Quel type d’adénome hypophysaire rencontre-t-on le plus ?",
    ["Prolactine"],
    ["Aménorrhée, galactorrhée", "Cabergoline"],
    "Hormone",
    "C’est le seul adénome qui se traite d’abord par médicament.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Prolactine", "Hormone de croissance", "ACTH", "TSH")))
C(Carte("v71-244-12", "244-01", "signes", "Vie de tous les jours", "unique", 5,
    "De quoi se plaint celui qui a une hémianopsie bitemporale ?",
    ["Heurte les objets latéraux"],
    ["Conduite dangereuse", "Chiasma"],
    "Plainte",
    "Beaucoup ne se plaignent de rien : tester au doigt.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Heurte les objets latéraux", "Voit double", "Voit jaune", "Confond les couleurs")))
C(Carte("v71-244-13", "244-01", "signes", "Sinus caverneux", "unique", 7,
    "Quel nerf crânien un adénome latéral touche-t-il d’abord ?",
    ["Nerf III"],
    ["Ptosis, mydriase", "Sinus caverneux"],
    "Nerf",
    "Une paralysie brutale avec céphalée : penser à l’apoplexie.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Nerf III", "Nerf VII", "Nerf IX", "Nerf XII")))
C(Carte("v71-244-14", "244-03", "biologie", "Gonadotrophines freinées", "unique", 5,
    "Hyperprolactinémie : que deviennent les gonadotrophines ?",
    ["FSH et LH basses"],
    ["Aménorrhée ou impuissance", "Testostérone basse"],
    "Profil",
    "Le même profil s’observe dans l’anorexie mentale.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+FSH et LH basses", "FSH et LH hautes", "TSH haute", "ACTH haute")))
C(Carte("v71-244-15", "244-03", "biologie", "Deux axes, un test", "unique", 7,
    "Quel test stimule à la fois cortisol et hormone de croissance ?",
    ["Hypoglycémie insulinique"],
    ["Glycémie sous 0,4 g/L", "Interdit si épilepsie ou angor"],
    "Test",
    "Le stress provoqué réveille les deux axes en une demi-heure.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Hypoglycémie insulinique", "Test au Synacthène", "Freinage minute", "Charge orale en glucose")))
C(Carte("v71-244-16", "244-01", "signes", "Mal de tête d’origine sellaire", "unique", 4,
    "Quel siège de céphalée fait penser à une masse de la selle turcique ?",
    ["Rétro-orbitaire ou frontale"],
    ["Permanente", "Champ visuel à tester"],
    "Siège",
    "Une céphalée brutale fait craindre une apoplexie.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Rétro-orbitaire ou frontale", "Occipitale et cervicale", "Temporale pulsatile", "En casque, du vertex à la nuque")))
C(Carte("v71-244-17", "244-01", "signes", "Extension vers le sinus caverneux", "unique", 5,
    "Sinus caverneux envahi par un adénome : quel oculomoteur est paralysé en premier ?",
    ["Nerf III"],
    ["Diplopie", "Ptosis possible"],
    "Nerf",
    "L’atteinte visuelle chiasmatique est bien plus fréquente.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Nerf III", "Nerf IV", "Nerf VI", "Nerf V1")))
C(Carte("v71-244-18", "244-05", "biologie", "Une TSH faussement rassurante", "unique", 3,
    "Fatigue et adénome volumineux, T4L à 8 pmol/L, TSH à 2 : quel diagnostic ?",
    ["Insuffisance thyréotrope"],
    ["Atteinte hypophysaire", "Corriger le cortisol d’abord"],
    "Diagnostic",
    "Le cortisol est substitué avant la lévothyroxine.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Insuffisance thyréotrope", "Hypothyroïdie primaire", "Résistance aux hormones", "Bilan normal")))
C(Carte("v71-244-19", "244-05", "biologie", "La TSH ne sert plus à rien", "unique", 3,
    "Lésion hypophysaire et lévothyroxine : sur quel dosage régler les comprimés ?",
    ["T4 libre"],
    ["Moitié haute de la normale", "TSH ininterprétable"],
    "Dosage",
    "On vise la moitié haute de la normale.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+T4 libre", "TSH seule", "Thyroglobuline", "Calcitonine")))
C(Carte("v71-244-20", "244-05", "biologie", "Le reflet stable de la GH", "unique", 2,
    "Acromégalie ou déficit en GH : quel dosage à jeun en première intention ?",
    ["IGF-1"],
    ["Synthèse hépatique", "Selon l’âge"],
    "Dosage",
    "Un taux normal n’exclut pas un déficit.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+IGF-1", "GH isolée", "Insuline", "Prolactine")))
C(Carte("v71-244-21", "244-05", "biologie", "Des gonadotrophines trop sages", "unique", 3,
    "Baisse de libido, hormone mâle effondrée sans élévation de la LH : quel siège ?",
    ["Insuffisance gonadotrope"],
    ["Doser la prolactine", "IRM hypophysaire"],
    "Interprétation",
    "Une hyperprolactinémie est à chercher.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Insuffisance gonadotrope", "Insuffisance testiculaire primaire", "Résistance aux androgènes", "Hyperplasie surrénale")))
C(Carte("v71-244-22", "244-05", "signes", "L’interrogatoire suffit", "unique", 1,
    "Macroadénome à 32 ans, sans pilule : quel élément rassure sur LH et FSH ?",
    ["Cycles réguliers"],
    ["Pas de contraception hormonale", "Ovulation"],
    "Élément",
    "Aucun dosage n’est alors utile sur cet axe.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Cycles réguliers", "Poids stable", "Sommeil profond", "Peau grasse")))
C(Carte("v71-244-23", "244-02", "signes", "Il consulte tard", "unique", 3,
    "Prolactinome de l’homme : quel symptôme mène chez l’urologue ?",
    ["Baisse de libido, impuissance"],
    ["Testostérone basse", "Macroadénome fréquent"],
    "Symptôme",
    "L’adénome est souvent déjà volumineux.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Baisse de libido, impuissance", "Puberté précoce", "Pollakiurie nocturne", "Priapisme répété")))
C(Carte("v71-244-24", "244-02", "biologie", "Bagues et chaussures", "unique", 1,
    "Pointure passée de 41 à 44, traits épaissis : quelle hormone est en excès ?",
    ["Hormone de croissance"],
    ["IGF-1", "Adénome somatotrope"],
    "Hormone",
    "L’IGF-1 relaie son action.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Hormone de croissance", "Cortisol", "Hormone thyréotrope", "Prolactine")))
C(Carte("v71-244-25", "244-02", "imagerie", "Du nez au rectum", "unique", 4,
    "Acromégale de 50 ans : quel examen endoscopique systématique ?",
    ["Coloscopie"],
    ["Polypes", "Vers 40 ans puis selon résultats"],
    "Examen",
    "Les polypes y sont plus fréquents.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Coloscopie", "Fibroscopie œsogastrique", "Bronchoscopie", "Cystoscopie")))
C(Carte("v71-244-26", "244-02", "maladies", "Trop grand trop tôt", "unique", 2,
    "Adénome somatotrope à 12 ans, 1,95 m : quel nom ?",
    ["Gigantisme"],
    ["Cartilages encore ouverts", "IGF-1 élevée"],
    "Nom",
    "Chez l’adulte, seuls les extrémités et les tissus mous grandissent.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Gigantisme", "Acromégalie de l’adulte", "Syndrome de Marfan", "Puberté précoce")))
C(Carte("v71-244-27", "244-02", "biologie", "Un reflet de 24 heures", "unique", 3,
    "GH pulsatile, dosage isolé inutile : quel autre dosage reflète la sécrétion ?",
    ["IGF-1"],
    ["Produit par le foie", "Normes selon l’âge"],
    "Dosage",
    "Ses normes dépendent de l’âge.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+IGF-1", "Prolactine de base", "Insuline à jeun", "Cortisol salivaire")))
C(Carte("v71-244-28", "244-02", "biologie", "Le sucre doit l’éteindre", "unique", 4,
    "IGF-1 élevée : que montre l’épreuve qui confirme l’acromégalie ?",
    ["HGPO sans freinage de GH"],
    ["75 g de glucose", "Nadir de GH"],
    "Épreuve",
    "Le glucose freine normalement la GH.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+HGPO sans freinage de GH", "Synacthène sans réponse du cortisol", "Dexaméthasone et cortisol freiné", "Glucagon et GH effondrée")))
C(Carte("v71-244-29", "244-02", "complications", "Un cœur trop épais", "unique", 4,
    "Acromégalie ancienne : quel aspect du cœur à l’échographie ?",
    ["Cardiomyopathie hypertrophique"],
    ["Dysfonction diastolique", "HTA"],
    "Aspect",
    "Elle évolue vers l’insuffisance cardiaque.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Cardiomyopathie hypertrophique", "Péricardite calcifiée", "Sténose pulmonaire congénitale", "Myxome")))
C(Carte("v71-244-30", "244-02", "signes", "Une question au partenaire", "unique", 2,
    "Macroglossie d’un acromégale : quel bruit nocturne rapporte la famille ?",
    ["Ronflements"],
    ["Apnées du sommeil", "Polygraphie"],
    "Signe",
    "Ils font chercher des apnées du sommeil.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+Ronflements", "Grincements de dents", "Somniloquie", "Sifflements")))
C(Carte("v71-244-31", "244-02", "biologie", "Une thyroïde sous ordre", "unique", 5,
    "Thyrotoxicose, goitre et IRM hypophysaire anormale : quels dosages attendre ?",
    ["TSH normale ou haute, T4L haute"],
    ["Sécrétion inappropriée", "Résistance à écarter"],
    "Dosages",
    "La TSH devrait être effondrée.",
    ("Collège des enseignants d’endocrinologie, diabète et maladies métaboliques · Référentiel, item 244", "https://www.sfendocrino.org"), saisie=unique("+TSH normale ou haute, T4L haute", "TSH effondrée et T4L haute", "TSH haute et T4L basse", "TSH et T4L basses")))
