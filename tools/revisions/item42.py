"""Item 42 · Aménorrhée."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

COLL = ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr")
CEEDMM = ("Collège des enseignants d’endocrinologie (CEEDMM) · Aménorrhée et hyperprolactinémie", "https://www.sfendocrino.org")
ESHRE = ("ESHRE 2024 · Guideline on premature ovarian insufficiency ; Endocrine Society 2017, functional hypothalamic amenorrhea", "https://www.eshre.eu")

LOT = Lot(items=[42], theme={42: "gyn"}, icone={42: "uterus"}, etiquette={42: "Aménorrhée"})
C = LOT.cartes.append

C(Carte("amen-def", "42-01", "signes", "Aménorrhée primaire et secondaire", "match", 1,
    "Aménorrhée primaire ou secondaire : associe chaque terme à sa définition.",
    ["Primaire : pas de règles à 15 ans ; secondaire : arrêt ≥ 3 mois ; spanioménorrhée : cycles > 35-45 jours"],
    ["Ménarche", "Développement mammaire"],
    "Définitions",
    "Aménorrhée primaire : absence de premières règles à 15 ans (ou plus de 3 ans après le début du développement mammaire, ou absence de seins à 13 ans). Aménorrhée secondaire : absence de règles depuis au moins 3 mois chez une femme antérieurement réglée (certains retiennent 6 mois en cas de cycles irréguliers). Spanioménorrhée : cycles espacés de plus de 35 à 45 jours, qui s’explore comme une aménorrhée.",
    COLL, saisie=appariement(("Aménorrhée primaire", "Pas de règles à 15 ans"), ("Aménorrhée secondaire", "Arrêt des règles depuis au moins 3 mois"), ("Spanioménorrhée", "Cycles de plus de 35 à 45 jours"))))
C(Carte("amen-def-cas", "42-01", "signes", "Classer une aménorrhée", "single", 1,
    "Jeune fille de {16-17} ans, seins développés depuis 4 ans, jamais réglée : diagnostic ?",
    ["Aménorrhée primaire"],
    ["Ménarche", "Échographie pelvienne"],
    "Classement",
    "L’absence de ménarche à 16 ans, alors que le développement mammaire a débuté depuis plus de 3 ans, définit une aménorrhée primaire. Avec un développement pubertaire normal, on recherche d’abord une anomalie utérovaginale (échographie pelvienne : utérus présent ?), une imperforation hyménéale (hématocolpos), puis une cause endocrinienne.",
    COLL, saisie=unique("+Aménorrhée primaire", "Aménorrhée secondaire", "Spanioménorrhée", "Retard pubertaire simple")))
C(Carte("amen-axe", "42-02", "mecanismes", "Axe hypothalamo-hypophyso-ovarien", "order", 2,
    "Classe les étapes de la régulation de l’axe gonadotrope.",
    ["GnRH pulsatile, LH et FSH, follicule et œstradiol, ovulation, progestérone, rétrocontrôle"],
    ["Pulsatilité", "Prolactine inhibe"],
    "Physiologie",
    "L’hypothalamus sécrète la GnRH de façon pulsatile, qui stimule la sécrétion hypophysaire de FSH et LH ; la FSH assure la croissance folliculaire et la production d’œstradiol (prolifération de l’endomètre), le pic de LH déclenche l’ovulation ; le corps jaune produit la progestérone, dont la chute entraîne les règles. Les stéroïdes exercent un rétrocontrôle sur l’hypothalamus et l’hypophyse. La prolactine, le stress, le déficit énergétique inhibent la pulsatilité de la GnRH.",
    CEEDMM, saisie=ordre("GnRH pulsatile hypothalamique", "Sécrétion de FSH et LH", "Croissance folliculaire et œstradiol", "Ovulation déclenchée par le pic de LH", "Progestérone du corps jaune")))
C(Carte("amen-demarche", "42-03", "biologie", "Bilan d’une aménorrhée secondaire", "order", 1,
    "Classe la démarche devant une aménorrhée secondaire.",
    ["β-hCG, examen clinique, FSH, LH, œstradiol, prolactine, TSH, puis échographie et examens orientés"],
    ["Grossesse d’abord", "Hyperandrogénie"],
    "Démarche secondaire",
    "Devant une aménorrhée secondaire : éliminer d’abord une grossesse (β-hCG) ; interrogatoire (poids, sport, stress, médicaments, curetage, chimiothérapie, bouffées de chaleur, galactorrhée) et examen (IMC, signes d’hyperandrogénie, galactorrhée, signes de carence œstrogénique) ; dosages de FSH, LH, œstradiol, prolactine, TSH (± testostérone, 17-hydroxyprogestérone, AMH si hyperandrogénie ou SOPK suspecté) ; échographie pelvienne ; IRM hypothalamo-hypophysaire en cas d’insuffisance gonadotrope ou d’hyperprolactinémie.",
    COLL, saisie=ordre("Dosage de β-hCG", "Interrogatoire et examen clinique", "FSH, LH, œstradiol, prolactine, TSH", "Échographie pelvienne", "Examens orientés selon le profil")))
C(Carte("amen-demarche-primaire", "42-03", "prises-en-charge", "Démarche devant une aménorrhée primaire", "match", 2,
    "Associe chaque situation d’aménorrhée primaire à l’examen clé.",
    ["Utérus absent : caryotype ; FSH élevée : caryotype (Turner) ; FSH basse : IRM et odorat"],
    ["Développement pubertaire", "Hématocolpos"],
    "Démarche primaire",
    "Aménorrhée primaire : évaluer le développement pubertaire (stades de Tanner) et la taille. Puberté normale : échographie pelvienne (utérus absent : caryotype pour distinguer un syndrome de Rokitansky d’une insensibilité aux androgènes ; hématocolpos : imperforation hyménéale). Impubérisme avec FSH élevée : insuffisance ovarienne, caryotype (syndrome de Turner). Impubérisme avec FSH basse : insuffisance gonadotrope, IRM hypothalamo-hypophysaire et recherche d’une anosmie (syndrome de Kallmann), ou retard pubertaire simple.",
    COLL, saisie=appariement(("Puberté normale, utérus absent", "Caryotype"), ("Impubérisme, FSH élevée", "Caryotype pour un syndrome de Turner"), ("Impubérisme, FSH basse, anosmie", "Syndrome de Kallmann"), ("Douleurs pelviennes cycliques, hymen bombant", "Imperforation hyménéale"))))
C(Carte("amen-sans-uterus", "42-04", "maladies", "Absence d’utérus à l’échographie", "match", 3,
    "Associe chaque cause d’absence d’utérus à ses caractéristiques.",
    ["Rokitansky : 46,XX, pilosité normale ; insensibilité aux androgènes : 46,XY, pilosité absente, testicules"],
    ["Caryotype", "Gonadectomie"],
    "Absence d’utérus",
    "Deux diagnostics principaux devant une aménorrhée primaire avec absence d’utérus : le syndrome de Mayer-Rokitansky-Küster-Hauser (caryotype 46,XX, ovaires fonctionnels, développement mammaire et pilosité normaux, aplasie utérovaginale) et le syndrome d’insensibilité complète aux androgènes (caryotype 46,XY, testicules intra-abdominaux ou inguinaux, seins développés par aromatisation, pilosité pubienne et axillaire absente ou rare, vagin borgne ; gonadectomie discutée pour risque tumoral).",
    COLL, saisie=appariement(("Syndrome de Rokitansky", "Caryotype 46,XX"), ("Insensibilité complète aux androgènes", "Caryotype 46,XY"), ("Pilosité pubienne absente", "Insensibilité aux androgènes"))))
C(Carte("amen-uterine", "42-05", "etiologies", "Aménorrhée secondaire d’origine utérine", "multi", 2,
    "Deux principales causes utérines d’aménorrhée secondaire ?",
    ["Synéchies utérines et sténose cervicale"],
    ["Bilan hormonal normal", "Hystéroscopie"],
    "Causes utérines",
    "Une aménorrhée secondaire avec bilan hormonal normal, après un geste endo-utérin, évoque une cause utérine : synéchies utérines (syndrome d’Asherman, accolement des parois après curetage, IVG instrumentale, endométrite, tuberculose génitale) et sténose cervicale (après conisation, électrocoagulation, radiothérapie), parfois avec douleurs cycliques par rétention menstruelle. Diagnostic par échographie, hystérosonographie et hystéroscopie, qui permet le traitement.",
    COLL, saisie=multiple("+Synéchies utérines", "+Sténose cervicale", "Syndrome des ovaires polykystiques", "Hyperprolactinémie", "Anorexie mentale", "Syndrome de Turner")))
C(Carte("amen-ovaire", "42-06", "etiologies", "Causes d’insuffisance ovarienne", "multi", 2,
    "Causes d’insuffisance ovarienne prématurée ?",
    ["Turner, prémutation FMR1, auto-immune, chimiothérapie ou radiothérapie, chirurgie, idiopathique"],
    ["FSH élevée", "Avant 40 ans"],
    "Insuffisance ovarienne",
    "Insuffisance ovarienne (FSH élevée, œstradiol bas) avant 40 ans : causes génétiques (syndrome de Turner et mosaïques, prémutation du gène FMR1 de l’X fragile), auto-immunes (associée à une thyroïdite, une insuffisance surrénale), iatrogènes (chimiothérapie, surtout alkylants ; radiothérapie pelvienne ; chirurgie ovarienne bilatérale), infectieuses (oreillons), métaboliques (galactosémie) ; la majorité restent idiopathiques. Diagnostic : deux FSH élevées à au moins 4 semaines d’intervalle. Traitement hormonal substitutif jusqu’à l’âge de la ménopause.",
    ESHRE, saisie=multiple("+Syndrome de Turner", "+Prémutation FMR1", "+Chimiothérapie par alkylant", "+Origine auto-immune", "Adénome à prolactine", "Syndrome des ovaires polykystiques")))
C(Carte("amen-gonadotrope", "42-07", "etiologies", "Causes d’insuffisance gonadotrope", "match", 2,
    "Associe chaque tableau à la cause d’insuffisance gonadotrope.",
    ["Restriction calorique : hypothalamique fonctionnelle ; anosmie : Kallmann ; hémorragie du post-partum : Sheehan"],
    ["FSH, LH basses", "IRM"],
    "Insuffisance gonadotrope",
    "Insuffisance gonadotrope (œstradiol bas, FSH et LH basses ou inadaptées) : aménorrhée hypothalamique fonctionnelle (la plus fréquente), hyperprolactinémie, tumeurs hypothalamo-hypophysaires (adénome, craniopharyngiome), syndrome de Kallmann (avec anosmie), nécrose hypophysaire du post-partum (syndrome de Sheehan), maladies infiltratives (sarcoïdose, histiocytose), hémochromatose, irradiation, traumatisme crânien, corticothérapie ou opioïdes au long cours.",
    CEEDMM, saisie=appariement(("Jeune femme amaigrie sportive", "Aménorrhée hypothalamique fonctionnelle"), ("Anosmie congénitale", "Syndrome de Kallmann"), ("Absence de montée laiteuse après une hémorragie de l’accouchement", "Syndrome de Sheehan"), ("Céphalées et galactorrhée", "Adénome à prolactine"))))
C(Carte("amen-hyperandrogenie", "42-08", "etiologies", "Aménorrhée avec hyperandrogénie", "match", 2,
    "Associe chaque tableau d’hyperandrogénie à sa cause.",
    ["SOPK : cause la plus fréquente ; 17-OHP élevée : bloc en 21-hydroxylase ; virilisation rapide : tumeur"],
    ["Testostérone", "Rotterdam"],
    "Hyperandrogénie",
    "Aménorrhée ou spanioménorrhée avec hirsutisme ou acné : syndrome des ovaires polykystiques (de loin le plus fréquent ; critères de Rotterdam : troubles de l’ovulation, hyperandrogénie clinique ou biologique, ovaires multifolliculaires ou AMH élevée, 2 critères sur 3 après exclusion des autres causes), hyperplasie congénitale des surrénales non classique par déficit en 21-hydroxylase (17-hydroxyprogestérone élevée), tumeur virilisante ovarienne ou surrénalienne (virilisation rapide, testostérone très élevée), syndrome de Cushing.",
    CEEDMM, saisie=appariement(("Spanioménorrhée, hirsutisme, ovaires multifolliculaires", "Syndrome des ovaires polykystiques"), ("17-hydroxyprogestérone élevée", "Bloc en 21-hydroxylase non classique"), ("Virilisation rapide, testostérone très élevée", "Tumeur virilisante"), ("Vergetures pourpres et HTA", "Syndrome de Cushing"))))
C(Carte("amen-hypothalamique", "42-09", "maladies", "Aménorrhée hypothalamique fonctionnelle", "multi", 2,
    "Éléments du diagnostic d’aménorrhée hypothalamique fonctionnelle ?",
    ["Restriction énergétique, sport intensif ou stress ; œstradiol bas, FSH et LH basses, prolactine normale ; diagnostic d’élimination"],
    ["Triade de la sportive", "Ostéoporose"],
    "Hypothalamique fonctionnelle",
    "L’aménorrhée hypothalamique fonctionnelle est la première cause d’aménorrhée secondaire chez la femme jeune : déficit énergétique (restriction alimentaire, troubles du comportement alimentaire dont l’anorexie mentale), activité physique intense (triade de la sportive : déficit énergétique, aménorrhée, baisse de la densité osseuse), stress psychologique. Biologie : œstradiol bas, LH plus basse que la FSH, prolactine et TSH normales ; diagnostic d’élimination (IRM si doute, surtout si céphalées ou autres déficits). Risque d’ostéoporose ; traitement de la cause et apports énergétiques.",
    ESHRE, saisie=multiple("+Restriction alimentaire", "+Activité physique intensive", "+Œstradiol bas avec gonadotrophines basses", "+Prolactine normale", "FSH très élevée", "Hirsutisme marqué")))
C(Carte("amen-prolactine", "42-10", "etiologies", "Causes d’hyperprolactinémie", "multi", 1,
    "Causes d’hyperprolactinémie à rechercher ?",
    ["Grossesse, médicaments (neuroleptiques, antiémétiques), adénome à prolactine, hypothyroïdie, insuffisance rénale"],
    ["Interrogatoire médicamenteux", "Déconnexion"],
    "Hyperprolactinémie",
    "Devant une hyperprolactinémie (contrôlée, sans stress), éliminer d’abord une grossesse et une cause médicamenteuse : antipsychotiques, antiémétiques antidopaminergiques (métoclopramide, dompéridone), certains antidépresseurs, opioïdes, vérapamil. Puis : hypothyroïdie (TRH élevée), insuffisance rénale, macroprolactinémie (forme inactive) ; adénome à prolactine (micro ou macroadénome) ; hyperprolactinémie de déconnexion par compression de la tige pituitaire (autre tumeur hypophysaire, craniopharyngiome). IRM hypothalamo-hypophysaire après élimination des causes simples.",
    CEEDMM, saisie=multiple("+Grossesse", "+Métoclopramide", "+Hypothyroïdie", "+Adénome à prolactine", "Hyperthyroïdie", "Insuffisance surrénale")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "amen-demarche": "edn-042-03-v54",
    "amen-ovaire": "edn-042-06-v58",
    "amen-def": "lot-042-01",
    "amen-axe": "lot-042-02",
    "amen-sans-uterus": "lot-042-04",
    "amen-uterine": "lot-042-05",
    "amen-gonadotrope": "lot-042-07",
    "amen-hyperandrogenie": "lot-042-08",
    "amen-hypothalamique": "lot-042-09",
    "amen-prolactine": "lot-042-10"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("amen-v-hcg", "042-03", "biologie", "Démarche devant une aménorrhée", "single", 4,
    "Aménorrhée secondaire chez une femme jeune : premier examen ?",
    ["Dosage des β-hCG"],
    ["Grossesse", "Éliminer", "Première étape"],
    "Cause la plus fréquente",
    "Devant une aménorrhée secondaire, éliminer d’abord une grossesse (β-hCG). Ensuite : examen clinique (hirsutisme, galactorrhée, poids), FSH, LH, œstradiol, prolactine, TSH, ± test aux progestatifs, échographie pelvienne ; IRM hypophysaire si hyperprolactinémie ou hypogonadisme hypogonadotrope.",
    COLL, saisie=unique("+Dosage des β-hCG", "IRM hypophysaire", "Caryotype sanguin", "Hystéroscopie diagnostique")))
C(Carte("amen-w-dem1", "042-03", "biologie", "Démarche devant une aménorrhée", "single", 6,
    "Aménorrhée secondaire, hCG négatives : dosages hormonaux de première intention ?",
    ["FSH, œstradiol, prolactine"],
    ["Gonadotrophines", "Lactation", "Bilan initial"],
    "Bilan hormonal",
    "Aménorrhée secondaire : hCG d’abord ; puis FSH, LH, œstradiol, prolactine, TSH ± testostérone si hyperandrogénie. FSH élevée = cause ovarienne ; FSH basse ou normale = cause haute.",
    CEEDMM, saisie=unique("+FSH, œstradiol, prolactine", "Cortisol, ACTH", "GH, IGF-1", "Insuline, peptide C et glycémie à jeun")))
C(Carte("amen-w-dem2", "042-03", "signes", "Démarche devant une aménorrhée", "single", 6,
    "Aménorrhée primaire : premier élément clinique orientant la démarche ?",
    ["Développement des seins"],
    ["Puberté", "Tanner", "Imprégnation œstrogénique"],
    "Caractères sexuels secondaires",
    "Aménorrhée primaire : apprécier le développement pubertaire (seins, pilosité). Seins présents = cause anatomique (utérus, vagin) ou insensibilité aux androgènes ; absents = hypogonadisme haut ou bas.",
    COLL, saisie=unique("+Développement des seins", "Taille des mains", "Couleur des cheveux", "Mesure de la pression artérielle au bras gauche")))
C(Carte("amen-w-def1", "042-01", "seuils", "Définition de l’aménorrhée", "single", 6,
    "Aménorrhée primaire : âge limite sans règles retenu ?",
    ["15 ans"],
    ["Ménarche", "Puberté", "Absence de règles"],
    "Seuil d’âge",
    "Aménorrhée primaire : absence de règles à 15 ans (ou 3 ans après le début des seins). Secondaire : absence de règles depuis ≥ 3 mois chez une femme antérieurement réglée.",
    COLL, saisie=unique("+15 ans", "12 ans", "18 ans", "20 ans")))
C(Carte("amen-w-def2", "042-01", "seuils", "Définition de l’aménorrhée", "single", 6,
    "Spanioménorrhée : définition ?",
    ["Cycles de plus de 35 jours"],
    ["Intervalle prolongé", "Espacement", "Oligoménorrhée"],
    "Rythme des règles",
    "Spanioménorrhée : cycles longs > 35 jours (règles espacées). Aménorrhée secondaire : absence de règles ≥ 3 mois.",
    COLL, saisie=unique("+Cycles de plus de 35 jours", "Cycles de 28 jours", "Règles douloureuses", "Saignements entre les règles en milieu de cycle")))
C(Carte("amen-w-ute", "042-04", "maladies", "Absence d’utérus", "single", 6,
    "Aménorrhée primaire, seins développés, pilosité absente, caryotype 46,XY : diagnostic ?",
    ["Syndrome d’insensibilité aux androgènes"],
    ["Testicules", "Récepteur", "Phénotype féminin"],
    "Cause génétique",
    "Absence d’utérus : syndrome de Rokitansky (46,XX, pilosité normale) ou insensibilité complète aux androgènes (46,XY, pilosité absente, testostérone élevée, gonades à retirer).",
    COLL, saisie=unique("+Syndrome d’insensibilité aux androgènes", "Syndrome de Turner", "Syndrome de Kallmann", "Syndrome de Mayer-Rokitansky-Küster-Hauser")))
C(Carte("amen-w-uterin", "042-05", "etiologies", "Causes utérines d’aménorrhée secondaire", "single", 6,
    "Aménorrhée secondaire après curetage endo-utérin : diagnostic ?",
    ["Synéchie utérine"],
    ["Asherman", "Hystéroscopie", "Accolement"],
    "Après geste endocavitaire",
    "Causes utérines d’aménorrhée secondaire : synéchies (syndrome d’Asherman, après curetage ou infection) et sténose cervicale (après conisation). Bilan hormonal normal.",
    COLL, saisie=unique("+Synéchie utérine", "Atrophie utérine congénitale", "Hyperprolactinémie", "Syndrome des ovaires polykystiques")))
C(Carte("amen-w-iop", "042-06", "etiologies", "Causes d’insuffisance ovarienne", "single", 6,
    "Insuffisance ovarienne prématurée : cause iatrogène fréquente ?",
    ["Chimiothérapie"],
    ["Alkylants", "Gonadotoxicité", "Préservation"],
    "Cause acquise",
    "IOP : iatrogène (chimiothérapie, radiothérapie, chirurgie ovarienne), génétique (Turner, prémutation FMR1), auto-immune, idiopathique. FSH > 25 UI/L à deux reprises avant 40 ans.",
    ESHRE, saisie=unique("+Chimiothérapie", "Contraception orale", "Hyperprolactinémie", "Sport intensif avec perte de poids importante")))
C(Carte("amen-w-gona", "042-07", "etiologies", "Causes d’insuffisance gonadotrope", "single", 6,
    "Aménorrhée primaire, impubérisme, anosmie : diagnostic ?",
    ["Syndrome de Kallmann"],
    ["Odorat", "GnRH", "Bulbes olfactifs"],
    "Cause congénitale",
    "Insuffisance gonadotrope : congénitale (Kallmann : anosmie), tumorale (adénome, craniopharyngiome), fonctionnelle (anorexie, sport, stress), hyperprolactinémie, Sheehan après hémorragie de la délivrance.",
    CEEDMM, saisie=unique("+Syndrome de Kallmann", "Syndrome de Turner", "Syndrome de Sheehan", "Syndrome des ovaires polykystiques")))
C(Carte("amen-w-andro", "042-08", "etiologies", "Aménorrhée avec hyperandrogénie", "single", 6,
    "Aménorrhée, hirsutisme d’installation rapide, testostérone très élevée : cause à éliminer ?",
    ["Tumeur surrénalienne ou ovarienne"],
    ["Ovaire", "Surrénale", "Virilisation"],
    "Cause tumorale",
    "Aménorrhée avec hyperandrogénie : SOPK (le plus fréquent), bloc en 21-hydroxylase non classique, tumeur ovarienne ou surrénalienne (installation rapide, virilisation, testostérone très élevée), Cushing.",
    CEEDMM, saisie=unique("+Tumeur surrénalienne ou ovarienne", "Anorexie mentale", "Synéchie utérine", "Insuffisance ovarienne prématurée idiopathique")))
C(Carte("amen-w-ahf", "042-09", "etiologies", "Aménorrhée hypothalamique fonctionnelle", "single", 6,
    "Aménorrhée hypothalamique fonctionnelle : profil hormonal ?",
    ["FSH et LH basses ou normales"],
    ["Œstradiol bas", "Hypogonadisme", "Gonadotrophines"],
    "Bilan hormonal",
    "AHF : œstradiol bas, gonadotrophines basses ou normales, prolactine normale, IRM normale. Causes : restriction alimentaire, sport intensif, stress. Diagnostic d’élimination.",
    CEEDMM, saisie=unique("+FSH et LH basses ou normales", "FSH très haute", "FSH et LH hautes", "Testostérone haute")))
C(Carte("amen-w-prl", "042-10", "etiologies", "Causes d’hyperprolactinémie", "single", 6,
    "Hyperprolactinémie modérée chez une patiente sous rispéridone : cause ?",
    ["Médicamenteuse"],
    ["Antidopaminergique", "Neuroleptique", "Iatrogène"],
    "Cause fréquente",
    "Hyperprolactinémie : médicaments (neuroleptiques, métoclopramide, antidépresseurs), grossesse, hypothyroïdie, insuffisance rénale, prolactinome, déconnexion hypothalamo-hypophysaire, macroprolactine.",
    CEEDMM, saisie=unique("+Médicamenteuse", "Prolactinome", "Grossesse", "Insuffisance surrénale lente primitive")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("amen-x-pr1", "042-03", "etiologies", "Aménorrhée primaire", "sort", 5,
    "Aménorrhée primaire : range chaque cause selon le développement mammaire.",
    ["Syndrome de Rokitansky"],
    ["Œstrogènes présents", "Œstrogènes absents"],
    "Orientation clinique",
    "Aménorrhée primaire : seins présents = cause anatomique (syndrome de Rokitansky, insensibilité aux androgènes, imperforation hyménéale) ; seins absents = hypogonadisme, haut (FSH basse : insuffisance gonadotrope, retard pubertaire simple) ou ovarien (FSH élevée : syndrome de Turner).",
    COLL, saisie=tri("Seins présents", "Seins absents", a=("Syndrome de Rokitansky", "Imperforation hyménéale", "Insensibilité aux androgènes"), b=("Syndrome de Turner", "Retard pubertaire simple", "Insuffisance gonadotrope"))))
C(Carte("amen-x-pr2", "042-03", "biologie", "Aménorrhée primaire", "single", 5,
    "Aménorrhée primaire, seins développés, utérus absent : examen distinguant les deux causes ?",
    ["Caryotype"],
    ["Chromosomes", "Pilosité", "Androgènes"],
    "Examen clé",
    "Seins présents avec utérus absent : caryotype pour distinguer un syndrome de Rokitansky (46,XX, pilosité normale) d’une insensibilité aux androgènes (46,XY, pilosité rare).",
    COLL, saisie=unique("+Caryotype", "IRM hypophysaire", "Dosage de la TSH", "Échographie mammaire")))
C(Carte("amen-x-se1", "042-03", "etiologies", "Aménorrhée secondaire", "match", 5,
    "Aménorrhée secondaire, hCG négatives : associe le profil à la cause.",
    ["FSH élevée : cause ovarienne"],
    ["Gonadotrophines", "Lactation", "Androgènes"],
    "Interprétation",
    "Devant une aménorrhée secondaire, éliminer d’abord une grossesse. FSH élevée = cause ovarienne (insuffisance ovarienne prématurée) ; FSH basse ou normale avec œstradiol bas = cause haute (IRM hypothalamo-hypophysaire) ; prolactine élevée = hyperprolactinémie ; hyperandrogénie = SOPK ou bloc en 21-hydroxylase (17-hydroxyprogestérone).",
    CEEDMM, saisie=appariement(("FSH élevée, œstradiol bas", "Insuffisance ovarienne prématurée"), ("FSH basse, œstradiol bas", "Insuffisance gonadotrope"), ("Prolactine élevée", "Hyperprolactinémie"), ("Hirsutisme, 17-OHP élevée", "Bloc en 21-hydroxylase"))))
C(Carte("amen-x-se2", "042-03", "signes", "Aménorrhée secondaire", "multi", 5,
    "Aménorrhée secondaire : signes cliniques à rechercher ?",
    ["Bouffées de chaleur", "Galactorrhée", "Hirsutisme", "Amaigrissement"],
    ["Carence", "Lait", "Androgènes", "Poids"],
    "Examen",
    "Examen d’une aménorrhée secondaire : signes de carence œstrogénique (bouffées de chaleur, sécheresse vaginale), galactorrhée, signes d’hyperandrogénie (hirsutisme, acné), variations de poids (aménorrhée hypothalamique fonctionnelle), signes d’hypothyroïdie, céphalées et troubles visuels.",
    COLL, saisie=multiple("+Bouffées de chaleur", "+Galactorrhée", "+Hirsutisme", "+Amaigrissement", "Hypertrophie amygdalienne", "Splénomégalie")))
C(Carte("amen-x-se3", "042-03", "imagerie", "Aménorrhée secondaire", "single", 5,
    "Aménorrhée secondaire, FSH et œstradiol bas, prolactine normale : examen ?",
    ["IRM hypothalamo-hypophysaire"],
    ["Cause haute", "Selle turcique", "Imagerie"],
    "Insuffisance gonadotrope",
    "Une insuffisance gonadotrope (FSH et LH basses ou normales, œstradiol bas) impose une IRM hypothalamo-hypophysaire, sauf contexte évident d’aménorrhée hypothalamique fonctionnelle (amaigrissement, sport intensif, stress).",
    CEEDMM, saisie=unique("+IRM hypothalamo-hypophysaire", "Caryotype", "Radiographie de la selle turcique", "Cœlioscopie diagnostique avec biopsies ovariennes")))
C(Carte("amen-x-se4", "042-03", "biologie", "Aménorrhée secondaire", "truefalse", 5,
    "Démarche devant une aménorrhée secondaire : vrai ou faux ?",
    ["Vrai"],
    ["Grossesse", "Ovaire", "Hypophyse"],
    "Règles",
    "Devant une aménorrhée secondaire : éliminer d’abord une grossesse (β-hCG), puis FSH, œstradiol, prolactine, TSH. FSH élevée = cause ovarienne ; FSH normale ou basse = cause haute.",
    CEEDMM, saisie=vrai_faux("V On élimine d’abord une grossesse | On élimine d’abord un SOPK",
                         "V Une FSH élevée oriente vers l’ovaire | Une FSH élevée oriente vers l’hypophyse",
                         "V La prolactine fait partie du premier bilan | La prolactine se dose après l’IRM")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("amen-f-def1", "042-01", "seuils", "Aménorrhée primaire : seins", "single", 6,
    "Aménorrhée primaire : délai après le début du développement mammaire ?",
    ["Plus de 3 ans"],
    ["Puberté", "Thélarche"],
    "Définition",
    "Aménorrhée primaire : absence de règles à 15 ans ou plus de 3 ans après le début du développement mammaire ; secondaire : arrêt des règles ≥ 3 mois (certains retiennent 6 mois en cas de cycles irréguliers) ; spanioménorrhée : cycles > 35-45 jours.",
    COLL, saisie=unique("+Plus de 3 ans", "Plus de 6 mois", "Plus de 1 an", "Plus de 5 ans")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("amen-e-mrkh1", "042-04", "maladies", "MRKH", "single", 5,
    "Aménorrhée primaire, 46,XX, pilosité normale, absence d’utérus : syndrome ?",
    ["Mayer-Rokitansky-Küster-Hauser"],
    ["Ovaires normaux", "Aplasie", "Vagin"],
    "Syndrome",
    "Deux diagnostics devant une aménorrhée primaire avec absence d’utérus : syndrome de Mayer-Rokitansky-Küster-Hauser (46,XX, ovaires fonctionnels, pilosité normale) et insensibilité complète aux androgènes (46,XY, pilosité absente, testicules).",
    CEEDMM, saisie=unique("+Mayer-Rokitansky-Küster-Hauser", "Turner", "Kallmann", "Insensibilité aux androgènes")))
C(Carte("amen-e-ica1", "042-04", "prises-en-charge", "Insensibilité aux androgènes : gonades", "single", 6,
    "Insensibilité complète aux androgènes : conduite vis-à-vis des testicules ?",
    ["Gonadectomie discutée"],
    ["Risque tumoral", "46,XY", "Après la puberté"],
    "Conduite",
    "Insensibilité complète aux androgènes (46,XY) : gonadectomie discutée en raison du risque tumoral (souvent après la puberté), puis traitement hormonal substitutif.",
    CEEDMM, saisie=unique("+Gonadectomie discutée", "Abaissement des testicules", "Surveillance sans geste", "Testostérone")))
C(Carte("amen-e-iop1", "042-06", "seuils", "IOP : critère biologique", "single", 5,
    "Insuffisance ovarienne prématurée : critère biologique ?",
    ["FSH > 25 UI/L deux fois"],
    ["Avant 40 ans", "4 semaines", "Aménorrhée"],
    "Critère",
    "IOP (ESHRE) : aménorrhée ou spanioménorrhée ≥ 4 mois avant 40 ans + FSH > 25 UI/L à deux dosages espacés d’au moins 4 semaines ; traitement hormonal substitutif jusqu’à l’âge de la ménopause.",
    ESHRE, saisie=unique("+FSH > 25 UI/L deux fois", "AMH > 5 ng/mL", "Estradiol > 200 pg/mL", "LH < 1 UI/L")))
C(Carte("amen-e-iop2", "042-06", "medicaments", "IOP : traitement", "single", 4,
    "Insuffisance ovarienne prématurée : durée du traitement hormonal substitutif ?",
    ["Jusqu’à l’âge de la ménopause"],
    ["Os", "Cardiovasculaire", "Estrogènes"],
    "Durée",
    "IOP : traitement hormonal substitutif (estrogènes + progestatif) jusqu’à l’âge habituel de la ménopause, pour prévenir l’ostéoporose et le risque cardiovasculaire.",
    ESHRE, saisie=unique("+Jusqu’à l’âge de la ménopause", "Six mois", "Deux ans", "Pendant les symptômes")))
C(Carte("amen-e-prl1", "042-10", "biologie", "Hyperprolactinémie : premier geste", "single", 3,
    "Hyperprolactinémie chez une femme jeune : premier examen ?",
    ["β-hCG"],
    ["Aménorrhée", "Physiologique", "Avant IRM"],
    "Premier examen",
    "Devant une hyperprolactinémie : éliminer d’abord une grossesse (β-hCG) et une cause médicamenteuse, puis hypothyroïdie et insuffisance rénale ; IRM hypothalamo-hypophysaire ensuite.",
    CEEDMM, saisie=unique("+β-hCG", "IRM hypophysaire", "Cortisol", "IGF-1")))
C(Carte("amen-e-prl2", "042-10", "mecanismes", "Hyperprolactinémie de déconnexion", "single", 6,
    "Macroadénome non sécrétant et prolactine modérément élevée : mécanisme ?",
    ["Compression de la tige"],
    ["Dopamine", "Déconnexion", "Hypophyse"],
    "Mécanisme",
    "Hyperprolactinémie de déconnexion : compression de la tige pituitaire qui interrompt le frein dopaminergique hypothalamique ; prolactine modérément élevée, à distinguer d’un prolactinome.",
    CEEDMM, saisie=unique("+Compression de la tige", "Sécrétion tumorale", "Défaut de clairance", "Hyperstimulation TRH")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("amen-d-ash1", "042-05", "maladies", "Syndrome d’Asherman", "single", 4,
    "Synéchies utérines après curetage : autre nom ?",
    ["Syndrome d’Asherman"],
    ["Accolement", "Curetage"],
    "Éponyme",
    "Aménorrhée secondaire avec bilan hormonal normal : cause utérine. Synéchies (syndrome d’Asherman) : accolement des parois après curetage ou tuberculose génitale, parfois douleurs cycliques par rétention. Sténose cervicale après conisation. Diagnostic par échographie, hystéroscopie.",
    COLL, saisie=unique("+Syndrome d’Asherman", "Syndrome de Sheehan", "Syndrome de Turner", "Syndrome de Kallmann")))
C(Carte("amen-d-ash2", "042-05", "etiologies", "Sténose de l’orifice utérin", "single", 5,
    "Aménorrhée avec douleurs pelviennes cycliques après conisation : diagnostic ?",
    ["Sténose de l’orifice utérin"],
    ["Col", "Rétention"],
    "Col",
    "Les deux causes utérines d’aménorrhée secondaire : synéchies (après curetage, tuberculose génitale) et sténose cervicale (après conisation), avec rétention menstruelle douloureuse. Bilan hormonal normal.",
    COLL, saisie=unique("+Sténose de l’orifice utérin", "Grossesse", "Insuffisance ovarienne", "Adénomyose")))
C(Carte("amen-d-gona1", "042-07", "etiologies", "Hypogonadisme fonctionnel", "single", 4,
    "Cause la plus fréquente d’insuffisance gonadotrope de la jeune femme ?",
    ["Aménorrhée hypothalamique fonctionnelle"],
    ["Poids", "Stress"],
    "Fréquente",
    "Insuffisance gonadotrope (œstradiol bas, FSH-LH basses ou inadaptées) : le plus souvent hypothalamique fonctionnelle (restriction calorique, sport intense, stress). Autres : tumeurs hypothalamo-hypophysaires, maladies infiltratives, traumatisme crânien, Sheehan, opioïdes au long cours, Kallmann.",
    CEEDMM, saisie=unique("+Aménorrhée hypothalamique fonctionnelle", "Syndrome de Kallmann", "Adénome hypophysaire", "Syndrome de Sheehan")))
C(Carte("amen-d-gona2", "042-07", "biologie", "Profil hormonal", "single", 5,
    "Insuffisance gonadotrope : profil hormonal ?",
    ["Œstradiol bas, FSH-LH inadaptées"],
    ["Hypophyse", "Hypothalamus"],
    "Central",
    "Insuffisance gonadotrope : œstradiol bas avec FSH et LH basses ou normales (inadaptées). Insuffisance ovarienne : œstradiol bas avec FSH élevée.",
    CEEDMM, saisie=unique("+Œstradiol bas, FSH-LH inadaptées", "Œstradiol bas, FSH élevée", "Œstradiol élevé, LH élevée", "Prolactine basse isolée")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("amen-n-hyp1", "042-08", "etiologies", "Critères de Rotterdam", "multiple", 4,
    "Critères de Rotterdam du SOPK ?",
    ["Troubles de l’ovulation", "Hyperandrogénie", "Ovaires polymicrokystiques"],
    ["2 sur 3", "Exclusion"],
    "Critères",
    "SOPK : critères de Rotterdam, 2 critères sur 3 après exclusion des autres causes : troubles de l’ovulation, hyperandrogénie clinique ou biologique, aspect d’ovaires polymicrokystiques à l’échographie. Autres causes d’aménorrhée avec hyperandrogénie : hyperplasie congénitale des surrénales non classique par déficit en 21-hydroxylase (17-OHP), tumeur virilisante, Cushing.",
    ESHRE, saisie=multiple("+Troubles de l’ovulation", "+Hyperandrogénie", "+Ovaires polymicrokystiques", "Prolactine élevée", "FSH effondrée")))
C(Carte("amen-n-hyp2", "042-08", "etiologies", "HCS non classique", "single", 5,
    "Aménorrhée et hirsutisme, 17-OH-progestérone élevée : diagnostic ?",
    ["HCS non classique"],
    ["21-hydroxylase", "Surrénale"],
    "Diagnostic",
    "Une 17-OH-progestérone élevée (± test au Synacthène) oriente vers une hyperplasie congénitale des surrénales non classique par déficit en 21-hydroxylase.",
    CEEDMM, saisie=unique("+HCS non classique", "SOPK", "Syndrome de Cushing", "Tumeur ovarienne virilisante")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("amen-r-hyp1", "042-09", "etiologies", "Aménorrhée hypothalamique fonctionnelle", "multiple", 5,
    "Aménorrhée hypothalamique fonctionnelle : causes ?",
    ["Anorexie mentale", "Sport intensif", "Stress", "Perte de poids"],
    ["Triade", "Densité osseuse"],
    "Étiologies",
    "Première cause d’aménorrhée secondaire chez la femme jeune : déficit énergétique (troubles du comportement alimentaire dont l’anorexie mentale, perte de poids), sport intensif (triade de la sportive), stress ; estradiol bas, FSH/LH basses ou normales ; IRM si doute ; risque d’ostéoporose (baisse de la densité osseuse).",
    CEEDMM, saisie=multiple("+Anorexie mentale", "+Sport intensif", "+Stress", "+Perte de poids", "Syndrome des ovaires polykystiques", "Grossesse")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("amen-t-axe1", "042-02", "mecanismes", "Axe gonadotrope", "order", 4,
    "Axe gonadotrope : ordre de la cascade ?",
    ["GnRH pulsatile", "FSH et LH", "Estradiol", "Prolifération de l’endomètre"],
    ["Hypothalamus", "Ovaire"],
    "Régulation",
    "GnRH pulsatile hypothalamique → sécrétion hypophysaire de FSH et LH → estradiol ovarien → prolifération de l’endomètre ; la progestérone du corps jaune, dont la chute entraîne les règles ; le stress, la prolactine et le déficit énergétique inhibent la pulsatilité de la GnRH.",
    COLL, saisie=ordre("GnRH pulsatile", "FSH et LH", "Estradiol", "Prolifération de l’endomètre")))
C(Carte("amen-t-axe2", "042-02", "mecanismes", "Inhibition de la GnRH", "multiple", 4,
    "Freinent la pulsatilité de la GnRH ?",
    ["Hyperprolactinémie", "Déficit énergétique", "Stress"],
    ["Hypothalamus", "Aménorrhée"],
    "Régulation",
    "Le stress, l’hyperprolactinémie et le déficit énergétique (anorexie, sport intensif) inhibent la pulsatilité de la GnRH → aménorrhée hypothalamique.",
    COLL, saisie=multiple("+Hyperprolactinémie", "+Déficit énergétique", "+Stress", "Hypothyroïdie traitée", "Prise de poids modérée")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("amen-r2-iop1", "042-06", "etiologies", "Insuffisance ovarienne prématurée", "truefalse", 3,
    "Insuffisance ovarienne prématurée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ovaire", "FSH"],
    "IOP",
    "Aménorrhée ou spanioménorrhée ≥ 4 mois avant 40 ans + deux FSH > 25 UI/L à au moins 4 semaines d’intervalle. Causes : iatrogènes (chimiothérapie, radiothérapie, chirurgie), génétiques (Turner, prémutation FMR1), auto-immunes ; la majorité restent idiopathiques. Traitement hormonal substitutif.",
    ESHRE, saisie=vrai_faux("V Avant 40 ans | Avant 50 ans", "V Deux FSH à 4 semaines | Une FSH unique suffit", "V Prémutation FMR1 : cause | Prémutation FMR1 : sans lien")))
C(Carte("amen-r2-prl1", "042-10", "etiologies", "Causes d’hyperprolactinémie", "match", 3,
    "Cause d’hyperprolactinémie et mécanisme : appariez.",
    ["Appariement"],
    ["Hypophyse", "Dopamine"],
    "Causes",
    "Éliminer d’abord une grossesse, une hypothyroïdie, une insuffisance rénale, les médicaments (antipsychotiques, métoclopramide : antidopaminergiques). Macroadénome non sécrétant : compression de la tige pituitaire qui interrompt le frein dopaminergique hypothalamique. Prolactinome : sécrétion autonome. IRM hypothalamo-hypophysaire après élimination des causes simples.",
    CEEDMM, saisie=appariement(("Métoclopramide", "Antagonisme dopaminergique"), ("Macroadénome non sécrétant", "Déconnexion de la tige"), ("Prolactinome", "Sécrétion autonome"))))

# --- couverture 2026-12 (vague 27) ---

# --- couverture 2026-12 (vague 28) ---
C(Carte("amen-u2-gon1", "042-07", "etiologies", "Insuffisance gonadotrope", "multiple", 3,
    "Causes d’insuffisance gonadotrope (hypogonadisme hypogonadotrope) ?",
    ["Anorexie mentale ou sport intense", "Tumeur hypothalamo-hypophysaire", "Opioïdes au long cours", "Hyperprolactinémie"],
    ["FSH basse", "LH"],
    "Hypothalamus",
    "Insuffisance gonadotrope (FSH et LH basses ou inadaptées) : fonctionnelle (anorexie, sport intense, stress, dénutrition), hyperprolactinémie, tumeurs hypothalamo-hypophysaires, maladies infiltratives (hémochromatose, sarcoïdose), traumatisme crânien, opioïdes au long cours, causes congénitales (Kallmann). Le syndrome de Turner donne une insuffisance ovarienne (FSH élevée).",
    COLL, saisie=multiple("+Anorexie mentale ou sport intense", "+Tumeur hypothalamo-hypophysaire", "+Opioïdes au long cours", "+Hyperprolactinémie", "Syndrome de Turner", "Ménopause physiologique")))
C(Carte("amen-u2-ut1", "042-04", "maladies", "Absence d’utérus", "match", 3,
    "Aménorrhée primaire sans utérus : associer chaque élément à son diagnostic.",
    ["Appariement"],
    ["Échographie", "Puberté"],
    "Deux diagnostics",
    "Aménorrhée primaire avec absence d’utérus : syndrome de Rokitansky (MRKH, caryotype 46,XX, ovaires fonctionnels, pilosité normale) ou insensibilité complète aux androgènes (46,XY, testicules intra-abdominaux, seins développés par aromatisation, pilosité rare ; gonadectomie discutée en raison du risque tumoral, puis traitement hormonal substitutif). Le syndrome de Turner (45,X) donne un utérus présent mais hypoplasique, avec FSH élevée.",
    COLL, saisie=appariement(("Caryotype 46,XX et ovaires fonctionnels", "Rokitansky"), ("Caryotype 46,XY et gonades abdominales", "Insensibilité aux androgènes"), ("Hypoplasie utérine et FSH élevée", "Turner"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("amen-x2-axe1", "042-02", "mecanismes", "Axe hypothalamo-hypophyso-ovarien", "order", 2,
    "Axe gonadotrope féminin : ordonner la cascade.",
    ["Ordre"],
    ["Hormones", "Cycle"],
    "Cascade",
    "GnRH hypothalamique pulsatile, qui stimule la sécrétion hypophysaire de FSH et LH, puis croissance folliculaire et sécrétion d’œstradiol, pic de LH et ovulation, corps jaune sécrétant la progestérone dont la chute entraîne les règles.",
    COLL, saisie=ordre("GnRH pulsatile", "FSH et LH", "Œstradiol folliculaire", "Ovulation", "Progestérone du corps jaune")))
C(Carte("amen-x2-axe2", "042-02", "etiologies", "Aménorrhée hypothalamique fonctionnelle", "unique", 2,
    "Sport intensif et aménorrhée : mécanisme ?",
    ["Baisse de la pulsatilité de la GnRH"],
    ["Hormones", "Athlète"],
    "Niveau",
    "Le sport intensif, l’anorexie et le stress entraînent une baisse de la pulsatilité de la GnRH : aménorrhée hypothalamique fonctionnelle (hypogonadisme hypogonadotrope), FSH et LH basses ou normales, œstradiol bas.",
    CEEDMM, saisie=unique("+Baisse de la pulsatilité de la GnRH", "Insuffisance ovarienne primitive auto-immune", "Hyperprolactinémie tumorale", "Synéchies utérines")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("amen-b3-iop1", "042-06", "etiologies", "Insuffisance ovarienne prématurée : causes", "multiple", 2,
    "Insuffisance ovarienne prématurée : étiologies génétiques et acquises ?",
    ["Prémutation FMR1", "Syndrome de Turner", "Chimiothérapie"],
    ["Ovaire", "FSH"],
    "Causes",
    "IOP : spanioménorrhée ≥ 4 mois avant 40 ans + FSH > 25 UI/L à deux dosages espacés d’au moins 4 semaines. Causes génétiques (Turner, prémutation FMR1), auto-immunes (associée à une thyroïdite, une insuffisance surrénale), iatrogènes (chimiothérapie, radiothérapie, chirurgie) ; la majorité restent idiopathiques.",
    ESHRE, saisie=multiple("+Prémutation FMR1", "+Syndrome de Turner", "+Chimiothérapie", "Syndrome des ovaires polykystiques", "Hyperprolactinémie")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("amen-d3-gon1", "042-07", "etiologies", "Insuffisance gonadotrope : causes", "multiple", 3,
    "Insuffisance gonadotrope : causes ?",
    ["Craniopharyngiome", "Hémochromatose", "Traumatisme crânien"],
    ["Hypophyse", "Aménorrhée"],
    "Causes",
    "Insuffisance gonadotrope : fonctionnelle (aménorrhée hypothalamique, la plus fréquente, anorexie, sport), hyperprolactinémie, tumeurs (adénome, craniopharyngiome), maladies infiltratives (hémochromatose, sarcoïdose, histiocytose), traumatisme crânien, radiothérapie, syndrome de Kallmann ; le syndrome de Turner donne une insuffisance ovarienne (FSH élevée).",
    CEEDMM, saisie=multiple("+Craniopharyngiome", "+Hémochromatose", "+Traumatisme crânien", "Syndrome de Turner", "Insuffisance ovarienne prématurée")))
C(Carte("amen-d3-prl1", "042-10", "mecanismes", "Hyperprolactinémie de déconnexion", "unique", 3,
    "Macroadénome non sécrétant : mécanisme de l’hyperprolactinémie ?",
    ["Levée du frein dopaminergique"],
    ["Hypophyse", "Prolactine"],
    "Mécanisme",
    "Causes d’hyperprolactinémie : éliminer d’abord une grossesse, les médicaments (neuroleptiques, antiémétiques), l’hypothyroïdie, l’insuffisance rénale ; IRM hypothalamo-hypophysaire ensuite : prolactinome, ou déconnexion hypothalamo-hypophysaire (compression de la tige pituitaire qui interrompt le frein dopaminergique hypothalamique : prolactine modérément élevée).",
    CEEDMM, saisie=unique("+Levée du frein dopaminergique", "Sécrétion tumorale de prolactine", "Stimulation par la TRH", "Excès d’œstrogènes")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("amen-g3-ash1", "042-05", "imagerie", "Synéchie utérine : diagnostic", "unique", 2,
    "Synéchie utérine suspectée : examen diagnostique de référence ?",
    ["Hystéroscopie"],
    ["Utérus", "Aménorrhée"],
    "Examen",
    "Aménorrhée secondaire d’origine utérine : synéchies (syndrome d’Asherman, après curetage, endométrite, tuberculose génitale) et sténose cervicale (conisation) ; test aux progestatifs négatif sans saignement ; diagnostic par hystéroscopie (diagnostique et thérapeutique : section des synéchies).",
    COLL, saisie=unique("+Hystéroscopie", "Scanner abdomino-pelvien", "Cœlioscopie diagnostique", "Dosage de la FSH")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("amen-h3-iop1", "042-06", "maladies", "Insuffisance ovarienne prématurée : définition", "unique", 3,
    "Insuffisance ovarienne prématurée : critère hormonal ?",
    ["FSH > 25 UI/L à deux reprises"],
    ["Ovaire", "Ménopause"],
    "Critère",
    "Insuffisance ovarienne prématurée : aménorrhée ou spanioménorrhée ≥ 4 mois avant 40 ans + FSH > 25 UI/L à deux dosages espacés d’au moins 4 semaines ; causes : iatrogènes (chimiothérapie, radiothérapie, chirurgie ovarienne bilatérale), causes génétiques (Turner, prémutation FMR1), auto-immunes (associée à une thyroïdite, une insuffisance surrénale), la majorité restent idiopathiques ; traitement hormonal substitutif jusqu’à l’âge de la ménopause.",
    ESHRE, saisie=unique("+FSH > 25 UI/L à deux reprises", "Œstradiol élevé", "LH effondrée", "Prolactine > 25 ng/mL sur deux dosages successifs")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("amen-i3-prl1", "042-10", "etiologies", "Hyperprolactinémie : causes", "multiple", 2,
    "Hyperprolactinémie : causes à éliminer avant l’IRM ?",
    ["Grossesse", "Neuroleptiques", "Hypothyroïdie"],
    ["Hypophyse", "Lait"],
    "Étiologies",
    "Hyperprolactinémie : éliminer d’abord une grossesse, puis les médicaments (neuroleptiques, antiémétiques), l’hypothyroïdie, l’insuffisance rénale ; IRM hypothalamo-hypophysaire ensuite : prolactinome, ou compression de la tige pituitaire (déconnexion hypothalamo-hypophysaire) qui interrompt le frein dopaminergique hypothalamique, avec prolactine modérément élevée.",
    CEEDMM, saisie=multiple("+Grossesse", "+Neuroleptiques", "+Hypothyroïdie", "Hypercalcémie", "Hypokaliémie")))
C(Carte("amen-i3-gona1", "042-07", "etiologies", "Insuffisance gonadotrope : causes", "multiple", 2,
    "FSH et LH basses avec œstradiol bas : causes possibles ?",
    ["Syndrome de Sheehan", "Histiocytose", "Hyperprolactinémie"],
    ["Hypophyse", "Aménorrhée"],
    "Causes",
    "Insuffisance gonadotrope : fonctionnelle (anorexie, sport intensif, stress : la plus fréquente), hyperprolactinémie, tumeurs hypothalamo-hypophysaires, maladies infiltratives (sarcoïdose, histiocytose, hémochromatose), syndrome de Sheehan (nécrose hypophysaire du post-partum après hémorragie de la délivrance), syndrome de Kallmann ; le syndrome de Turner donne au contraire une insuffisance ovarienne (périphérique).",
    CEEDMM, saisie=multiple("+Syndrome de Sheehan", "+Histiocytose", "+Hyperprolactinémie", "Syndrome de Turner", "Ménopause")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("amen-j3-hyp1", "042-08", "etiologies", "Aménorrhée avec hyperandrogénie", "truefalse", 3,
    "Aménorrhée avec hyperandrogénie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cycle", "Androgènes"],
    "Hyperandrogénie",
    "SOPK : critères de Rotterdam, 2 critères sur 3 après exclusion des autres causes (oligo-anovulation, hyperandrogénie clinique ou biologique, aspect d’ovaires polymicrokystiques à l’échographie) ; une 17-OH-progestérone élevée (± test au Synacthène) oriente vers une hyperplasie congénitale des surrénales non classique par déficit en 21-hydroxylase ; tumeur ovarienne ou surrénalienne si virilisation rapide.",
    CEEDMM, saisie=vrai_faux("V SOPK : 2 critères sur 3 de Rotterdam | SOPK : 3 critères sur 3 de Rotterdam", "V 17-OH-progestérone : bloc en 21-hydroxylase | 17-OH-progestérone : SOPK", "F Virilisation rapide rassurante | Virilisation rapide évoquant une tumeur")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("amen-m3-iop1", "042-06", "etiologies", "Insuffisance ovarienne prématurée", "truefalse", 2,
    "Aménorrhée avant 40 ans avec FSH élevée, définition et causes : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ovaire", "Ménopause"],
    "IOP",
    "Insuffisance ovarienne prématurée : aménorrhée ou spanioménorrhée ≥ 4 mois avant 40 ans + FSH > 25 UI/L à deux dosages espacés d’au moins 4 semaines ; causes : iatrogènes (chimiothérapie, radiothérapie, chirurgie ovarienne bilatérale), génétiques (syndrome de Turner, prémutation FMR1), auto-immunes (associée à une thyroïdite, une insuffisance surrénale) ; la majorité restent idiopathiques ; traitement hormonal substitutif jusqu’à l’âge de la ménopause.",
    ESHRE, saisie=vrai_faux("V Avant 40 ans | Avant 55 ans", "V FSH > 25 UI/L à deux dosages | FSH basse à deux dosages", "F Traitement hormonal contre-indiqué | Traitement hormonal jusqu’à l’âge de la ménopause")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("amen-n3-ut1", "042-05", "etiologies", "Aménorrhée secondaire utérine", "multiple", 2,
    "Aménorrhée secondaire d’origine utérine : causes principales ?",
    ["Synéchies après curetage", "Sténose du col après conisation"],
    ["Utérus", "Cycle"],
    "Causes utérines",
    "Une aménorrhée secondaire avec bilan hormonal normal et test aux progestatifs négatif sans saignement évoque une cause utérine : synéchies utérines (syndrome d’Asherman, accolement des parois après curetage ou geste endo-utérin), sténose cervicale (après conisation), parfois avec douleurs cycliques par rétention menstruelle ; tuberculose génitale dans les zones d’endémie.",
    COLL, saisie=multiple("+Synéchies après curetage", "+Sténose du col après conisation", "Hyperprolactinémie", "Syndrome des ovaires polykystiques")))
C(Carte("amen-n3-gon1", "042-07", "etiologies", "Insuffisance gonadotrope : causes", "match", 2,
    "Associer chaque contexte à la cause d’insuffisance gonadotrope",
    ["Appariement"],
    ["Hypophyse", "Cycle"],
    "Causes",
    "Insuffisance gonadotrope : causes fonctionnelles (aménorrhée hypothalamique : la plus fréquente, stress, sport, anorexie), hyperprolactinémie, tumeurs hypothalamo-hypophysaires, nécrose hypophysaire du post-partum (Sheehan après hémorragie de la délivrance), maladies infiltratives (sarcoïdose, hémochromatose), irradiation, syndrome de Kallmann (anosmie) ; le syndrome de Turner donne au contraire une insuffisance ovarienne (FSH élevée).",
    CEEDMM, saisie=appariement(("Hémorragie de la délivrance", "Syndrome de Sheehan"), ("Anosmie congénitale", "Syndrome de Kallmann"), ("Sportive dénutrie", "Aménorrhée hypothalamique"), ("Galactorrhée", "Hyperprolactinémie"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("amen-o3-pro1", "042-05", "biologie", "Test aux progestatifs", "match", 2,
    "Associer chaque résultat du test aux progestatifs à son interprétation",
    ["Appariement"],
    ["Aménorrhée", "Test"],
    "Test",
    "Test aux progestatifs (10 jours) : saignement à l’arrêt = imprégnation œstrogénique suffisante et utérus fonctionnel (anovulation, SOPK) ; absence de saignement avec bilan hormonal normal évoque une cause utérine (synéchies, sténose cervicale ; parfois avec douleurs cycliques par rétention menstruelle) ; absence de saignement avec œstradiol bas : carence œstrogénique (insuffisance ovarienne ou gonadotrope) ; tuberculose génitale dans les zones d’endémie.",
    COLL, saisie=appariement(("Saignement à l’arrêt", "Imprégnation œstrogénique"), ("Pas de saignement, hormones normales", "Cause utérine"), ("Pas de saignement, œstradiol bas", "Carence œstrogénique"), ("Douleurs cycliques sans règles", "Rétention menstruelle"))))
C(Carte("amen-o3-iop1", "042-06", "etiologies", "Insuffisance ovarienne prématurée : causes", "multiple", 2,
    "Insuffisance ovarienne prématurée : causes ?",
    ["Prémutation FMR1", "Syndrome de Turner", "Chimiothérapie", "Auto-immunité surrénalienne"],
    ["Ovaire", "Ménopause précoce"],
    "Causes",
    "Insuffisance ovarienne prématurée : spanioménorrhée ≥ 4 mois avant 40 ans + FSH > 25 UI/L à deux dosages espacés d’au moins 4 semaines ; causes : iatrogènes (chimiothérapie, radiothérapie, chirurgie ovarienne bilatérale), génétiques (syndrome de Turner, prémutation FMR1), auto-immunes (associée à une thyroïdite, une insuffisance surrénale) ; la majorité restent idiopathiques ; traitement hormonal substitutif (estrogènes + progestatif) jusqu’à l’âge de la ménopause.",
    ESHRE, saisie=multiple("+Prémutation FMR1", "+Syndrome de Turner", "+Chimiothérapie", "+Auto-immunité surrénalienne", "Syndrome des ovaires polykystiques", "Hyperprolactinémie")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("amen-q3-tbc1", "042-05", "etiologies", "Aménorrhée utérine : cause infectieuse", "unique", 2,
    "Aménorrhée secondaire utérine, patiente d’une zone d’endémie : cause infectieuse ?",
    ["Tuberculose génitale"],
    ["Utérus", "Infection"],
    "Cause",
    "Aménorrhée secondaire d’origine utérine (bilan hormonal normal, test aux progestatifs négatif) : synéchies utérines (syndrome d’Asherman après curetage), sténose cervicale après conisation, tuberculose génitale dans les zones d’endémie ; diagnostic par échographie et hystéroscopie ; l’utérus fonctionnel est nécessaire aux règles.",
    COLL, saisie=unique("+Tuberculose génitale", "Chlamydia trachomatis", "Gonocoque", "Syphilis tertiaire")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("amen-s3-sec1", "042-01", "seuils", "Aménorrhée secondaire : durée", "unique", 2,
    "Aménorrhée secondaire : durée sans règles définissant ?",
    ["3 mois"],
    ["Règles", "Définition"],
    "Définition",
    "Aménorrhée secondaire : absence de règles depuis 3 mois chez une femme antérieurement réglée (certains retiennent 6 mois en cas de cycles irréguliers) ; aménorrhée primaire : absence de ménarche à 15-16 ans ou absence de seins à 13 ans ; spanioménorrhée : cycles de plus de 35 jours ; devant des seins développés sans règles, on recherche d’abord une anomalie utérovaginale.",
    COLL, saisie=unique("+3 mois", "1 mois", "1 an", "2 semaines")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-042-01", "042-01", "mecanismes", "Aménorrhée", "unique", 4,
    "Aménorrhée physiologique la plus fréquente hors ménopause ?",
    ["Grossesse"],
    ["Toujours à éliminer", "hCG"],
    "Mécanisme",
    "Toute aménorrhée secondaire impose d’abord un dosage des hCG.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Grossesse", "Allaitement", "Puberté", "Stress")))
C(Carte("v70-042-02", "042-03", "etiologies", "Aménorrhée", "unique", 6,
    "Aménorrhée après curetage, test aux progestatifs négatif, FSH normale : cause ?",
    ["Synéchies utérines"],
    ["Geste intracavitaire", "Bilan hormonal normal"],
    "Exploration",
    "Un curetage peut accoler les parois utérines : l’hystéroscopie confirme et traite.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Synéchies utérines", "Insuffisance ovarienne", "Prolactinome", "Anorexie")))
C(Carte("v70-042-03", "042-03", "biologie", "Aménorrhée", "unique", 5,
    "Aménorrhée avant 40 ans, FSH > 25 UI/L à deux reprises : diagnostic ?",
    ["Insuffisance ovarienne prématurée"],
    ["Bouffées de chaleur", "Œstradiol bas"],
    "Biologie",
    "FSH élevée deux fois à plus d’un mois avant 40 ans : caryotype, prémutation FMR1, auto-immunité.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Insuffisance ovarienne prématurée", "SOPK", "Prolactinome", "Aménorrhée hypothalamique")))
C(Carte("v70-042-04", "042-09", "medicaments", "Aménorrhée hypothalamique", "unique", 5,
    "Aménorrhée hypothalamique fonctionnelle : quel risque à long terme ?",
    ["Ostéoporose"],
    ["Hypo-œstrogénie prolongée", "Fractures de fatigue"],
    "Traitement",
    "Le déficit œstrogénique prolongé réduit la masse osseuse ; la correction de l’apport énergétique est le traitement clé.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Aménorrhée et hyperprolactinémie", "https://www.sfendocrino.org"), saisie=unique("+Ostéoporose", "Cancer de l’endomètre", "Hirsutisme", "Obésité")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-042-05", "042-01", "maladies", "Aménorrhée", "unique", 4,
    "Hypoménorrhée : que décrit ce mot ?",
    ["Faible abondance des règles"],
    ["Moins de 2 jours", "Flux"],
    "Diagnostic",
    "Hypoménorrhée : règles peu abondantes ; spanioménorrhée : règles espacées. « Oligoménorrhée » s’emploie dans les deux sens.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Faible abondance des règles", "Règles très douloureuses", "Cycles trop longs", "Absence de règles")))
C(Carte("v70-042-06", "042-01", "maladies", "Aménorrhée", "unique", 4,
    "Aucun développement pubertaire chez la fille : à partir de quel âge explorer ?",
    ["13 ans"],
    ["Seins absents", "Retard pubertaire"],
    "Repère",
    "Seins absents à 13 ans : retard pubertaire ; règles absentes à 15 ans.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+13 ans", "9 ans", "16 ans", "15 ans")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-042-07", "042-03", "biologie", "Aménorrhée", "unique", 6,
    "Saignement après 10 jours de progestatif : que prouve-t-il ?",
    ["Imprégnation en œstrogènes"],
    ["Aménorrhée secondaire", "Endomètre développé"],
    "Biologie",
    "Test positif : endomètre préparé et utérus perméable, comme dans le SOPK.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Imprégnation en œstrogènes", "Grossesse débutante", "Insuffisance ovarienne", "Synéchies utérines")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-042-08", "042-01", "signes", "Troubles du cycle", "unique", 4,
    "Cycles de moins de 21 jours : quel terme ?",
    ["Polyménorrhée"],
    ["Phase lutéale courte", "Préménopause"],
    "Sémiologie",
    "La spanioménorrhée désigne des cycles longs.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Polyménorrhée", "Spanioménorrhée", "Hypoménorrhée", "Ménorragie")))
C(Carte("v70-042-09", "042-01", "sante-publique", "Puberté", "unique", 3,
    "Âge moyen des premières règles en France ?",
    ["≈ 12,5 ans"],
    ["Deux ans après les seins", "Âge en baisse"],
    "Santé publique",
    "Des règles absentes à 15 ans doivent être explorées.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+≈ 12,5 ans", "≈ 9 ans", "≈ 15 ans", "≈ 17 ans")))
C(Carte("v70-042-10", "042-09", "maladies", "Aménorrhée hypothalamique", "unique", 7,
    "Sportive, aménorrhée, os fragile, apports insuffisants : quel sigle ?",
    ["RED-S"],
    ["Déficit énergétique relatif", "Hommes aussi"],
    "Diagnostic",
    "Le traitement est d’augmenter les apports et d’alléger l’entraînement.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Aménorrhée et hyperprolactinémie", "https://www.sfendocrino.org"), saisie=unique("+RED-S", "SOPK", "SAPHO", "POTS")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-042-11", "042-01", "etiologies", "Aménorrhée", "unique", 7,
    "Aménorrhée primaire avec douleurs cycliques : quelle malformation chercher ?",
    ["Hymen imperforé"],
    ["Bombement bleuté", "Hématocolpos"],
    "Étiologie",
    "Incision simple au bloc.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Hymen imperforé", "Utérus bicorne", "Ovaire surnuméraire", "Vessie double")))
C(Carte("v70-042-12", "042-03", "biologie", "Aménorrhée", "unique", 7,
    "Aménorrhée, LH élevée, FSH normale, testostérone un peu haute : quelle cause ?",
    ["Ovaires polykystiques"],
    ["Hirsutisme", "AMH élevée"],
    "Biologie",
    "Deux critères de Rotterdam sur trois suffisent.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Ovaires polykystiques", "Insuffisance ovarienne", "Hypophysite", "Grossesse")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-042-13", "042-04", "mecanismes", "Aménorrhée", "unique", 7,
    "Agénésie utérovaginale 46,XX : quel organe génital reste normal ?",
    ["Ovaires"],
    ["Puberté normale", "Rein à explorer"],
    "Anatomie",
    "Aplasie des canaux de Müller.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Ovaires", "Trompes et utérus", "Tiers supérieur du vagin", "Col")))
C(Carte("v70-042-14", "042-08", "imagerie", "Aménorrhée", "unique", 7,
    "Aménorrhée, testostérone au triple de la normale : quel examen ?",
    ["Imagerie des ovaires et surrénales"],
    ["Tumeur sécrétante", "Virilisation rapide"],
    "Exploration",
    "Échographie, puis scanner ou IRM.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Aménorrhée et hyperprolactinémie", "https://www.sfendocrino.org"), saisie=unique("+Imagerie des ovaires et surrénales", "Caryotype seul", "Hystérosalpingographie", "Test au synacthène isolé")))
C(Carte("v70-042-15", "042-09", "medicaments", "Aménorrhée", "unique", 7,
    "Aménorrhée par restriction alimentaire : quel premier traitement ?",
    ["Reprise de poids"],
    ["Moins de sport", "Soutien psychologique"],
    "Nutrition",
    "La pilule masque sans protéger l’os.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Aménorrhée et hyperprolactinémie", "https://www.sfendocrino.org"), saisie=unique("+Reprise de poids", "Pilule œstroprogestative", "Clomifène", "Cabergoline")))
C(Carte("v71-042-01", "042-10", "etiologies", "Avant l’IRM, l’ordonnance", "unique", 3,
    "Prolactine à 60 ng/mL et neuroleptique en cours : quelle origine probable ?",
    ["Médicamenteuse"],
    ["Antagoniste D2", "Grossesse écartée"],
    "Origine",
    "Un prolactinome donne souvent des taux plus hauts.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Aménorrhée et hyperprolactinémie", "https://www.sfendocrino.org"), saisie=unique("+Médicamenteuse", "Tumorale", "Auto-immune", "Infectieuse")))
C(Carte("v71-042-02", "042-10", "mecanismes", "La tige pituitaire pincée", "unique", 5,
    "Grosse tumeur non fonctionnelle et prolactine à 70 : comment l’expliquer ?",
    ["Compression de la tige"],
    ["Déconnexion hypothalamo-hypophysaire", "Taux < 150 ng/mL"],
    "Explication",
    "La chirurgie, et non la cabergoline, est ici indiquée.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Aménorrhée et hyperprolactinémie", "https://www.sfendocrino.org"), saisie=unique("+Compression de la tige", "Sécrétion tumorale autonome", "Prise cachée d’estrogènes", "Insuffisance rénale débutante")))
C(Carte("v71-042-03", "042-10", "mecanismes", "Une hormone sous tutelle", "unique", 5,
    "Pourquoi une déconnexion hypophysaire élève-t-elle la prolactine ?",
    ["Levée du frein dopaminergique"],
    ["Hypothalamus déconnecté", "Les autres hormones baissent"],
    "Mécanisme",
    "La prolactine est la seule hormone surtout freinée.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Aménorrhée et hyperprolactinémie", "https://www.sfendocrino.org"), saisie=unique("+Levée du frein dopaminergique", "Excès de TRH sérique", "Stimulation par le cortisol", "Défaut d’élimination hépatique")))
C(Carte("v71-042-04", "042-01", "seuils", "Un anniversaire à retenir", "unique", 2,
    "Seins développés, jamais réglée : à quel anniversaire commencer les explorations ?",
    ["15 ans"],
    ["Puberté par ailleurs normale", "Examen gynécologique adapté"],
    "Âge",
    "Au-delà, on parle d’aménorrhée primaire.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+15 ans", "13 ans", "17 ans", "18 ans")))
C(Carte("v71-042-05", "042-01", "etiologies", "Avant tout bilan", "unique", 1,
    "Règles en retard, aucune contraception : quelle cause écarter avant toute autre ?",
    ["Grossesse"],
    ["Dosage de l’hCG", "Nausées parfois"],
    "Cause",
    "Le dosage d’hCG ouvre toujours le bilan.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Grossesse", "Ménopause précoce", "Hyperprolactinémie", "Syndrome des ovaires polykystiques")))
C(Carte("v71-042-06", "042-01", "seuils", "Pas de bourgeon mammaire", "unique", 3,
    "Impubérisme féminin : à partir de quel anniversaire parle-t-on de retard ?",
    ["13 ans"],
    ["Stade S1 de Tanner", "Âge osseux utile"],
    "Âge",
    "Chez le garçon, la limite est de 14 ans.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+13 ans", "11 ans", "15 ans", "16 ans")))
C(Carte("v71-042-07", "042-01", "signes", "Vocabulaire du cycle", "unique", 3,
    "Règles toutes les trois semaines ou moins : quel nom ?",
    ["Polyménorrhée"],
    ["Phase folliculaire raccourcie", "Périménopause fréquente"],
    "Terme",
    "La spanioménorrhée est l’inverse : cycles longs.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Polyménorrhée", "Spanioménorrhée", "Hyperménorrhée", "Métrorragies fonctionnelles")))
C(Carte("v71-042-08", "042-01", "seuils", "La ménarche", "unique", 2,
    "Environ deux ans après le premier bourgeon mammaire : à quel âge la ménarche ?",
    ["≈ 12,5 ans"],
    ["Fin du pic de croissance", "Hérédité maternelle"],
    "Âge",
    "Elle survient après le pic de vitesse de croissance.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+≈ 12,5 ans", "≈ 9 ans", "≈ 10,5 ans", "≈ 15,5 ans")))
C(Carte("v71-042-09", "042-01", "maladies", "Douleurs qui reviennent chaque mois", "unique", 3,
    "Membrane bleutée bombant à la vulve d’une adolescente : quelle malformation ?",
    ["Hymen imperforé"],
    ["Hématocolpos", "Incision en croix"],
    "Malformation",
    "Le sang des règles s’accumule derrière la membrane.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Hymen imperforé", "Synéchie des petites lèvres", "Aplasie müllérienne", "Kyste de la glande de Bartholin")))
C(Carte("v71-042-10", "042-09", "complications", "Os d’une sportive", "unique", 3,
    "Carence en œstrogènes prolongée d’une danseuse maigre : quelle maladie du squelette ?",
    ["Ostéoporose"],
    ["Fractures de fatigue", "Densitométrie"],
    "Maladie",
    "Elle complète la triade de l’athlète féminine.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Aménorrhée et hyperprolactinémie", "https://www.sfendocrino.org"), saisie=unique("+Ostéoporose", "Ostéomalacie carentielle", "Maladie de Paget", "Ostéonécrose de la hanche")))
C(Carte("v71-042-11", "042-09", "prises-en-charge", "Rétablir les cycles", "unique", 3,
    "IMC à 16, règles absentes, gonadotrophines basses : quelle mesure rétablit les cycles ?",
    ["Reprise de poids"],
    ["Suivi nutritionnel", "Baisse du sport"],
    "Mesure",
    "Les hémorragies de privation de la pilule masquent le trouble.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Aménorrhée et hyperprolactinémie", "https://www.sfendocrino.org"), saisie=unique("+Reprise de poids", "Induction de l’ovulation par FSH", "Pilule œstroprogestative", "Bromocriptine")))
C(Carte("v71-042-12", "042-01", "signes", "Trouble du cycle révélateur", "unique", 2,
    "Syndrome de Turner découvert au lycée : quel trouble des règles le révèle ?",
    ["Aménorrhée primaire"],
    ["Petite taille", "Ovaires en bandelettes"],
    "Trouble",
    "L’insuffisance ovarienne précède ici toute menstruation.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Aménorrhée primaire", "Aménorrhée secondaire à un stress", "Oligoménorrhée", "Ménorragies")))
C(Carte("v71-042-13", "042-09", "biologie", "L’hypothalamus au repos", "unique", 4,
    "Marathonienne sans règles depuis six mois : que montrent les gonadotrophines ?",
    ["FSH et LH basses ou normales"],
    ["Estradiol bas", "IRM de l’hypophyse sans lésion"],
    "Dosage",
    "Le défaut de commande est hypothalamique, pas ovarien.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Aménorrhée et hyperprolactinémie", "https://www.sfendocrino.org"), saisie=unique("+FSH et LH basses ou normales", "FSH et LH hautes", "LH haute, FSH basse", "FSH haute, LH basse")))
C(Carte("v71-042-14", "042-02", "mecanismes", "Quand le cerveau coupe les cycles", "unique", 4,
    "Stress ou dénutrition : comment l’hypothalamus interrompt-il les cycles ?",
    ["Baisse de pulsatilité de la GnRH"],
    ["Leptine basse", "Réversible"],
    "Mécanisme",
    "Le retour à un bilan énergétique normal la restaure.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Baisse de pulsatilité de la GnRH", "Épuisement prématuré du stock de follicules", "Hypersécrétion de prolactine", "Excès d’androgènes ovariens")))
C(Carte("v71-042-15", "042-07", "maladies", "Ne sent pas les fleurs", "unique", 2,
    "Défaut de migration des neurones à GnRH et odorat absent : quel syndrome ?",
    ["Syndrome de Kallmann"],
    ["Bulbes olfactifs absents", "Hypogonadisme"],
    "Syndrome",
    "L’IRM montre l’agénésie des bulbes olfactifs.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Aménorrhée et hyperprolactinémie", "https://www.sfendocrino.org"), saisie=unique("+Syndrome de Kallmann", "Syndrome de Rokitansky", "Syndrome de Klinefelter", "Syndrome d’Asherman")))
C(Carte("v71-042-16", "042-07", "etiologies", "Trop de sport, pas assez d’assiette", "unique", 1,
    "Marathonienne, IMC à 17, règles absentes : quelle cause ?",
    ["Aménorrhée hypothalamique fonctionnelle"],
    ["Déficit énergétique", "Stress"],
    "Cause",
    "Reprendre du poids rétablit les cycles.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Aménorrhée et hyperprolactinémie", "https://www.sfendocrino.org"), saisie=unique("+Aménorrhée hypothalamique fonctionnelle", "Syndrome des ovaires polykystiques", "Ménopause précoce", "Synéchies")))
C(Carte("v71-042-17", "042-07", "biologie", "Des gonadotrophines trop calmes", "unique", 2,
    "Insuffisance hypophysaire : quel profil gonadique chez la femme ?",
    ["Œstradiol bas, FSH-LH inadaptées"],
    ["Pas de réponse au manque", "IRM hypophysaire"],
    "Profil",
    "Des gonadotrophines « normales » sont ici anormales.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Aménorrhée et hyperprolactinémie", "https://www.sfendocrino.org"), saisie=unique("+Œstradiol bas, FSH-LH inadaptées", "Œstradiol bas, FSH très haute", "FSH et LH élevées", "Progestérone haute")))
C(Carte("v71-042-18", "042-03", "biologie", "D’abord celui-là", "unique", 1,
    "Cycles réguliers interrompus à 27 ans : quel dosage avant tout autre ?",
    ["Dosage des β-hCG"],
    ["Même sous contraception", "Sang ou urine"],
    "Dosage",
    "Une contraception ne dispense pas de le faire.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Dosage des β-hCG", "Dosage de la testostérone", "Dosage du cortisol", "Dosage du CA 125")))
C(Carte("v71-042-19", "042-03", "signes", "Regarder la puberté", "unique", 1,
    "Seize ans sans règles : quel signe pubertaire regarder en premier ?",
    ["Développement des seins"],
    ["Stades de Tanner", "Reflet des œstrogènes"],
    "Signe",
    "Il témoigne d’une sécrétion d’œstrogènes.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Développement des seins", "Mue de la voix", "Pilosité du dos", "Taille des mains")))
C(Carte("v71-042-20", "042-03", "biologie", "46,XX ou 46,XY", "unique", 2,
    "Absence d’utérus à 17 ans : quel examen sépare Rokitansky et insensibilité aux androgènes ?",
    ["Caryotype"],
    ["46,XX ou 46,XY", "Consentement écrit"],
    "Examen",
    "46,XY fait chercher des testicules internes.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Caryotype", "IRM cérébrale", "Hystéroscopie", "Âge osseux")))
C(Carte("v71-042-21", "042-03", "imagerie", "Trop bas partout", "unique", 2,
    "Gonadotrophines effondrées, prolactine normale, pas d’anorexie : quel examen ?",
    ["IRM hypothalamo-hypophysaire"],
    ["Craniopharyngiome", "Hypogonadisme central"],
    "Examen",
    "Elle cherche une tumeur ou une infiltration.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+IRM hypothalamo-hypophysaire", "Échographie des seins", "Scanner pelvien", "Ostéodensitométrie d’emblée")))
C(Carte("v71-042-22", "042-03", "maladies", "Des bouffées à 34 ans", "unique", 1,
    "FSH à 60 puis 72 UI/L chez une femme de 34 ans : quel diagnostic ?",
    ["Insuffisance ovarienne prématurée"],
    ["Caryotype et FMR1", "Bouffées de chaleur"],
    "Diagnostic",
    "On cherche un syndrome de Turner ou une prémutation FMR1.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Insuffisance ovarienne prématurée", "Ovaires polykystiques", "Aménorrhée hypothalamique fonctionnelle", "Grossesse")))
C(Carte("v71-042-23", "042-03", "biologie", "Le saignement qui répond", "unique", 2,
    "Test aux progestatifs positif : que sait-on de l’endomètre ?",
    ["Imprégnation en œstrogènes"],
    ["Dix jours de dydrogestérone", "Hémorragie de privation"],
    "Conclusion",
    "Les ovaires sécrètent donc encore.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Imprégnation en œstrogènes", "Présence d’un cancer", "Absence d’utérus", "Endomètre atrophique")))
C(Carte("v71-042-24", "042-03", "etiologies", "Des règles tous les trois mois", "unique", 1,
    "Spanioménorrhée, acné, hirsutisme : quelle cause est la plus fréquente ?",
    ["Ovaires polykystiques"],
    ["Critères de Rotterdam", "Dix pour cent des femmes"],
    "Cause",
    "Deux critères de Rotterdam sur trois suffisent.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Ovaires polykystiques", "Tumeur de la surrénale", "Ménopause", "Syndrome de Turner")))
C(Carte("v71-042-25", "042-04", "maladies", "Des ovaires mais pas d’utérus", "unique", 2,
    "Puberté normale, vagin borgne, 46,XX : quel syndrome ?",
    ["Mayer-Rokitansky-Küster-Hauser"],
    ["Anomalies rénales associées", "Dilatations vaginales"],
    "Syndrome",
    "Une échographie des reins est nécessaire.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Mayer-Rokitansky-Küster-Hauser", "Turner", "Morris", "Kallmann-de Morsier avec anosmie")))
C(Carte("v71-042-26", "042-04", "mecanismes", "Ce qui fonctionne quand même", "unique", 1,
    "Syndrome de Rokitansky : quel organe explique des seins et des cycles hormonaux normaux ?",
    ["Ovaires"],
    ["Origine embryonnaire différente", "PMA possible"],
    "Organe",
    "Une grossesse par don d’utérus est possible.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Ovaires", "Surrénales", "Utérus", "Placenta")))
C(Carte("v71-042-27", "042-03", "etiologies", "Deux parois accolées", "unique", 2,
    "Quelle cause porte le nom de syndrome d’Asherman ?",
    ["Synéchies utérines"],
    ["Syndrome d’Asherman", "Hystéroscopie"],
    "Cause",
    "C’est le syndrome d’Asherman.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Synéchies utérines", "Ménopause précoce", "Fibrome sous-séreux", "Hyperprolactinémie")))
C(Carte("v71-042-28", "042-04", "medicaments", "Un risque de tumeur à terme", "unique", 3,
    "46,XY insensible aux androgènes, puberté finie : que proposer pour les testicules internes ?",
    ["Gonadectomie discutée"],
    ["Risque tumoral faible", "Après la puberté"],
    "Proposition",
    "Le risque de tumeur augmente à l’âge adulte.",
    ("Collège national des gynécologues et obstétriciens français (CNGOF) · Référentiel de gynécologie, item 42", "https://www.cngof.fr"), saisie=unique("+Gonadectomie discutée", "Testostérone à forte dose", "Fixation dans le scrotum", "Biopsie annuelle systématique")))
C(Carte("v71-042-29", "042-06", "medicaments", "Jusqu’à 51 ans environ", "unique", 2,
    "Ovaires épuisés à 32 ans : quand arrêter le traitement hormonal ?",
    ["Jusqu’à l’âge de la ménopause"],
    ["Os et artères protégés", "Vers 51 ans"],
    "Durée",
    "Il protège l’os et le cœur jusque vers 51 ans.",
    ("ESHRE 2024 · Guideline on premature ovarian insufficiency ; Endocrine Society 2017, functional hypothalamic amenorrhea", "https://www.eshre.eu"), saisie=unique("+Jusqu’à l’âge de la ménopause", "Pendant six mois", "Jusqu’à 70 ans", "Jusqu’à la prochaine grossesse")))
C(Carte("v71-042-30", "042-08", "etiologies", "La voix qui mue", "unique", 2,
    "Voix grave, golfes dégarnis, règles disparues en trois mois : quelle origine redouter ?",
    ["Tumeur virilisante"],
    ["Ovaire ou surrénale", "SDHA"],
    "Origine",
    "Elle siège à l’ovaire ou à la surrénale.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Aménorrhée et hyperprolactinémie", "https://www.sfendocrino.org"), saisie=unique("+Tumeur virilisante", "Anorexie mentale", "Hyperprolactinémie fonctionnelle", "Ménopause précoce")))
C(Carte("v71-042-31", "042-08", "maladies", "Un bloc enzymatique discret", "unique", 3,
    "Femme de 22 ans velue, cycles absents, test au Synacthène positif : quel diagnostic ?",
    ["HCS non classique"],
    ["Déficit en 21-hydroxylase", "Forme à révélation tardive"],
    "Diagnostic",
    "Un déficit partiel en 21-hydroxylase l’explique.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Aménorrhée et hyperprolactinémie", "https://www.sfendocrino.org"), saisie=unique("+HCS non classique", "SOPK", "Syndrome de Turner", "Prolactinome")))
C(Carte("v71-042-32", "042-08", "imagerie", "Localiser la source", "unique", 2,
    "Hyperandrogénie majeure d’une femme en aménorrhée : quelle exploration programmer ?",
    ["Imagerie des ovaires et surrénales"],
    ["Échographie puis scanner", "Lésion parfois petite"],
    "Exploration",
    "Elle associe échographie pelvienne et scanner abdominal.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Aménorrhée et hyperprolactinémie", "https://www.sfendocrino.org"), saisie=unique("+Imagerie des ovaires et surrénales", "IRM cérébrale seule", "Hystérosalpingographie", "Scintigraphie thyroïdienne")))
