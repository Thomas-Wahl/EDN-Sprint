"""Item 245 · Insuffisance surrénale chez l’adulte et l’enfant."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

CEEDMM = ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 245 Insuffisance surrénale", "https://www.sfendocrino.org")
SFE = ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001")
PED = ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, insuffisance surrénale de l’enfant ; HAS PNDS hyperplasie congénitale des surrénales 2021", "https://www.has-sante.fr")

LOT = Lot(items=[245], theme={245: "endo"}, icone={245: "metabolism"}, etiquette={245: "Insuffisance surrénale"})
C = LOT.cartes.append

C(Carte("isur-def", "245-01", "maladies", "Définition de l’insuffisance surrénale", "sort", 1,
    "Insuffisance surrénale primaire ou corticotrope ?",
    ["Primaire : surrénale détruite, ACTH élevée ; corticotrope : déficit en ACTH"],
    ["ACTH", "Aldostérone"],
    "Définition",
    "L’insuffisance surrénale est un défaut de sécrétion de cortisol. Primaire (périphérique, maladie d’Addison) : destruction ou blocage des surrénales, avec déficit en cortisol et en aldostérone et ACTH élevée. Centrale (insuffisance corticotrope) : déficit en ACTH d’origine hypophysaire ou hypothalamique, avec déficit isolé en cortisol, la sécrétion d’aldostérone (régulée par le système rénine-angiotensine) étant préservée.",
    CEEDMM, saisie=tri("Primaire", "Corticotrope", a=["ACTH élevée", "Déficit en aldostérone", "Destruction des deux surrénales"], b=["ACTH basse ou normale", "Aldostérone préservée", "Adénome hypophysaire"])))
C(Carte("isur-deux-types", "245-02", "signes", "Sémiologie des deux types", "sort", 1,
    "Signe d’insuffisance surrénale primaire ou corticotrope ?",
    ["Primaire : mélanodermie, hyperkaliémie ; corticotrope : pâleur, autres déficits"],
    ["Mélanodermie", "Pâleur"],
    "Sémiologie",
    "Signes communs : asthénie, amaigrissement, anorexie, hypotension, nausées, hypoglycémie, hyponatrémie. Insuffisance primaire : mélanodermie (excès d’ACTH et de peptides apparentés : plis, cicatrices, muqueuses), hypotension orthostatique marquée, appétence pour le sel, hyperkaliémie (déficit en aldostérone). Insuffisance corticotrope : pâleur, pas d’hyperkaliémie ni de déshydratation majeure, hyponatrémie de dilution, signes d’autres déficits hypophysaires ou de tumeur (syndrome tumoral, troubles visuels).",
    CEEDMM, saisie=tri("Primaire", "Corticotrope", a=["Mélanodermie des plis", "Hyperkaliémie", "Appétence pour le sel"], b=["Pâleur", "Hypogonadisme associé", "Céphalées et hémianopsie bitemporale"])))
C(Carte("isur-primaire", "245-03", "signes", "Insuffisance surrénale primaire", "multi", 1,
    "Quels signes cliniques et biologiques évoquent une insuffisance surrénale primaire ?",
    ["Asthénie, amaigrissement, mélanodermie, hypotension, hyponatrémie, hyperkaliémie"],
    ["Excès d’ACTH", "Déficit en minéralocorticoïdes"],
    "Insuffisance primaire",
    "L’insuffisance surrénale primaire lente associe asthénie globale (physique, psychique, sexuelle) d’aggravation vespérale, amaigrissement, anorexie, mélanodermie (plis palmaires, cicatrices, aréoles, taches ardoisées des muqueuses), hypotension artérielle orthostatique, troubles digestifs, appétence pour le sel. Biologie : hyponatrémie, hyperkaliémie, insuffisance rénale fonctionnelle, hypoglycémie, parfois anémie, éosinophilie, hypercalcémie modérée.",
    CEEDMM, saisie=multiple("+Mélanodermie", "+Hypotension orthostatique", "+Hyponatrémie", "+Hyperkaliémie", "+Asthénie d’aggravation vespérale", "Hypertension artérielle")))
C(Carte("isur-corticotrope", "245-04", "signes", "Insuffisance corticotrope", "single", 1,
    "Pourquoi n’y a-t-il pas d’hyperkaliémie dans l’insuffisance corticotrope ?",
    ["L’aldostérone est préservée"],
    ["Rénine-angiotensine", "Pâleur"],
    "Insuffisance corticotrope",
    "Dans l’insuffisance corticotrope, seule la sécrétion de cortisol est altérée ; l’aldostérone, régulée par le système rénine-angiotensine et le potassium, est préservée : pas d’hyperkaliémie ni de déshydratation extracellulaire marquée. Clinique : asthénie, pâleur (absence de mélanodermie), hypotension modérée, hypoglycémies ; biologie : hyponatrémie de dilution (sécrétion inappropriée d’ADH liée au déficit en cortisol). On recherche les autres déficits antéhypophysaires et une cause tumorale.",
    CEEDMM, saisie=unique("+L’aldostérone est préservée", "L’ACTH est élevée", "Le cortisol est normal", "La rénine est effondrée")))
C(Carte("isur-cortisol8h", "245-05", "biologie", "Cortisolémie de 8 heures", "truefalse", 1,
    "Prescription de la cortisolémie de 8 heures : vrai ou faux ?",
    ["Prélevée vers 8 h, sans hydrocortisone la veille, prudence sous œstrogènes"],
    ["Rythme circadien", "Œstrogènes"],
    "Cortisolémie de 8 h",
    "La cortisolémie se dose entre 7 h et 9 h, au pic du rythme circadien, à distance d’une prise d’hydrocortisone (arrêt la veille au soir, 18 à 24 heures avant) et en tenant compte d’une contraception œstrogénique orale ou d’une grossesse, qui augmentent la protéine porteuse (CBG) et donc le cortisol total (faux normal). Interprétation (seuils variables selon la technique) : inférieure à 138 nmol/L (50 ng/mL), insuffisance surrénale très probable ; supérieure à 365 nmol/L (130 ng/mL) environ, insuffisance éliminée ; entre les deux, test au Synacthène. En situation de stress, une cortisolémie « normale » peut être inadaptée.",
    SFE, saisie=vrai_faux("V Le prélèvement se fait entre 7 h et 9 h | Le prélèvement se fait en fin d’après-midi", "V L’hydrocortisone est suspendue 18 à 24 heures avant | L’hydrocortisone est poursuivie le matin du test", "V Une pilule œstroprogestative peut donner un faux normal | Une pilule œstroprogestative ne modifie pas le dosage", "F Le dosage à 16 h est le plus informatif | Le dosage de 8 h est le plus informatif", "F Une valeur intermédiaire suffit à affirmer le diagnostic | Une valeur intermédiaire impose un test dynamique")))
C(Carte("isur-acth", "245-06", "biologie", "Dosage de l’ACTH", "single", 2,
    "Cortisol de 8 h effondré, ACTH très élevée : interprétation ?",
    ["Insuffisance surrénale primaire"],
    ["Tube EDTA", "Simultané"],
    "ACTH de 8 h",
    "L’ACTH se dose à 8 heures, en même temps que le cortisol, sur tube EDTA réfrigéré acheminé rapidement au laboratoire. Cortisol bas avec ACTH élevée : insuffisance surrénale primaire. Cortisol bas avec ACTH basse ou anormalement normale : insuffisance corticotrope. L’ACTH sert à localiser le niveau de l’atteinte, pas à affirmer l’insuffisance.",
    CEEDMM, saisie=unique("+Insuffisance surrénale primaire", "Insuffisance corticotrope", "Syndrome de Cushing", "Résultat normal")))
C(Carte("isur-synacthene", "245-07", "biologie", "Test au Synacthène", "truefalse", 1,
    "Test au Synacthène : vrai ou faux ?",
    ["250 µg, cortisol à 0 et 30-60 min, normal si pic suffisant"],
    ["Tétracosactide", "Faux négatif récent"],
    "Test au Synacthène",
    "Le test au Synacthène (tétracosactide, ACTH de synthèse) 250 µg IV ou IM mesure la cortisolémie à 0, 30 et/ou 60 minutes. Une réponse normale (pic supérieur à environ 500 nmol/L, seuil dépendant de la technique) élimine une insuffisance surrénale primaire. Une insuffisance corticotrope récente (moins d’un mois, par exemple après chirurgie hypophysaire) peut répondre normalement car les surrénales ne sont pas encore atrophiées : faux négatif.",
    SFE, saisie=vrai_faux("V Le Synacthène est un analogue de l’ACTH | Le Synacthène est un analogue du cortisol", "V On dose le cortisol 30 à 60 minutes après l’injection | On dose l’ACTH 24 heures après l’injection", "V Une insuffisance corticotrope récente peut donner un test normal | Une insuffisance corticotrope récente donne un test anormal", "F Le test mesure l’ACTH après injection de cortisol | Le test mesure le cortisol après injection d’un analogue de l’ACTH", "F Un test normal élimine une insuffisance corticotrope récente | Un test normal n’exclut pas une insuffisance corticotrope récente")))
C(Carte("isur-causes-primaire", "245-08", "etiologies", "Causes d’insuffisance surrénale primaire", "multi", 2,
    "Quelles sont des causes d’insuffisance surrénale primaire de l’adulte ?",
    ["Auto-immune, tuberculose, hémorragie bilatérale, métastases, iatrogène"],
    ["Anti-21-hydroxylase", "Calcifications"],
    "Étiologies",
    "Causes de l’adulte : rétraction corticale auto-immune (première cause, anticorps anti-21-hydroxylase, parfois polyendocrinopathie auto-immune), tuberculose (surrénales calcifiées), hémorragie ou thrombose bilatérale (anticoagulants, syndrome des antiphospholipides, sepsis à méningocoque), métastases bilatérales (poumon, sein), infections de l’immunodéprimé (CMV), adrénoleucodystrophie chez l’homme jeune, causes iatrogènes (surrénalectomie bilatérale, mitotane, kétoconazole, inhibiteurs de checkpoint). Le syndrome de Sheehan donne une insuffisance corticotrope, pas primaire.",
    CEEDMM, saisie=multiple("+Rétraction corticale auto-immune", "+Tuberculose surrénalienne", "+Hémorragie bilatérale sous anticoagulant", "+Métastases bilatérales", "Syndrome de Sheehan", "Adénome hypophysaire")))
C(Carte("isur-causes-corticotrope", "245-09", "etiologies", "Causes principales d’insuffisance corticotrope", "multi", 1,
    "Quelles sont les principales causes d’insuffisance corticotrope ?",
    ["Corticothérapie prolongée, tumeur hypothalamo-hypophysaire"],
    ["Freinage", "Tumeur de la selle turcique"],
    "Étiologies",
    "Les deux principales causes d’insuffisance corticotrope sont l’arrêt d’une corticothérapie prolongée (freinage de l’axe : première cause, d’où la décroissance progressive des doses) et les tumeurs de la région hypothalamo-hypophysaire (adénome hypophysaire, craniopharyngiome) ou leur traitement (chirurgie, radiothérapie).",
    CEEDMM, saisie=multiple("+Arrêt d’une corticothérapie prolongée", "+Adénome hypophysaire", "+Craniopharyngiome", "Tuberculose surrénalienne", "Rétraction corticale auto-immune")))
C(Carte("isur-autres-corticotrope", "245-10", "etiologies", "Autres causes d’insuffisance corticotrope", "multi", 2,
    "Quelles autres causes peuvent donner une insuffisance corticotrope ?",
    ["Apoplexie, Sheehan, hypophysite, infiltration, traumatisme crânien"],
    ["Anti-PD1 et anti-CTLA4", "Post-partum"],
    "Autres causes",
    "Autres causes : apoplexie hypophysaire, syndrome de Sheehan (nécrose hypophysaire après hémorragie du post-partum), hypophysites auto-immunes ou induites par immunothérapie (anti-CTLA-4, anti-PD-1), maladies infiltratives (sarcoïdose, histiocytose), traumatisme crânien grave, radiothérapie cérébrale, médicaments (opioïdes au long cours, mégestrol), causes génétiques. L’ACTH est basse ou normale de façon inappropriée.",
    CEEDMM, saisie=multiple("+Apoplexie hypophysaire", "+Syndrome de Sheehan", "+Hypophysite sous immunothérapie", "+Traumatisme crânien grave", "Tuberculose surrénalienne", "Maladie d’Addison auto-immune")))
C(Carte("isur-equivalences", "245-11", "medicaments", "Équivalences des corticoïdes", "match", 2,
    "Associe chaque corticoïde à la dose équivalente à 20 mg d’hydrocortisone.",
    ["Prednisone 5 mg ; méthylprednisolone 4 mg ; dexaméthasone 0,75 mg"],
    ["Activité glucocorticoïde", "Minéralocorticoïde"],
    "Pharmacologie",
    "Équivalences anti-inflammatoires : hydrocortisone 20 mg = prednisone ou prednisolone 5 mg = méthylprednisolone 4 mg = dexaméthasone 0,75 mg. L’hydrocortisone (demi-vie courte) a une activité minéralocorticoïde notable et reproduit le mieux la sécrétion physiologique : c’est le traitement substitutif de référence. La dexaméthasone, de demi-vie longue, n’a pas d’activité minéralocorticoïde ; la fludrocortisone est un minéralocorticoïde pur.",
    CEEDMM, saisie=appariement(("Prednisone", "5 mg"), ("Méthylprednisolone", "4 mg"), ("Dexaméthasone", "0,75 mg"), ("Hydrocortisone", "20 mg"))))
C(Carte("isur-isa-pec", "245-12", "prises-en-charge", "Traitement de l’insuffisance surrénale aiguë", "order", 1,
    "Classe les étapes du traitement d’une insuffisance surrénale aiguë.",
    ["Prélever cortisol et ACTH, hydrocortisone 100 mg, remplissage, traiter la cause"],
    ["Sans attendre", "100 mg"],
    "Prise en charge",
    "Urgence vitale traitée sans attendre les résultats : prélèvement pour cortisol et ACTH (et ionogramme, glycémie) sans retarder le traitement, hydrocortisone 100 mg IV (ou IM) en bolus puis 200 mg par 24 heures (50 mg toutes les 6 heures ou en continu), remplissage par sérum salé isotonique (1 litre la première heure) avec apport glucosé si hypoglycémie, pas d’apport de potassium, surveillance en soins intensifs, traitement du facteur déclenchant. La fludrocortisone est inutile tant que l’hydrocortisone dépasse 50 mg/j.",
    SFE, saisie=ordre("Prélever cortisol et ACTH sans retarder le traitement", "Hydrocortisone 100 mg IV", "Remplissage par sérum salé isotonique", "Hydrocortisone 200 mg par 24 heures", "Traitement du facteur déclenchant")))
C(Carte("isur-etp", "245-13", "prises-en-charge", "Éducation thérapeutique", "multi", 2,
    "Quels éléments enseigner à un patient insuffisant surrénalien chronique ?",
    ["Ne jamais arrêter, doubler les doses en cas de stress, injection si vomissements, carte"],
    ["Sur soi en permanence", "Kit injectable"],
    "Éducation thérapeutique",
    "Le patient doit savoir : ne jamais interrompre le traitement, doubler ou tripler la dose d’hydrocortisone en cas de fièvre, d’infection ou d’effort important, s’injecter 100 mg d’hydrocortisone IM (kit d’urgence) en cas de vomissements, diarrhée ou malaise, puis consulter, porter sur lui la carte d’insuffisant surrénalien, signaler sa maladie avant toute chirurgie ou soin, et ne pas suivre de régime sans sel (insuffisance primaire). L’entourage est formé à l’injection.",
    SFE, saisie=multiple("+Ne jamais arrêter le traitement", "+Doubler la dose en cas de fièvre", "+Injecter de l’hydrocortisone IM si vomissements", "+Porter la carte d’insuffisant surrénalien", "Suivre un régime sans sel", "Réduire la dose en cas de fièvre")))
C(Carte("isur-surveillance", "245-14", "prises-en-charge", "Surveillance du traitement", "single", 2,
    "Comment surveille-t-on le traitement substitutif d’une insuffisance surrénale ?",
    ["Cliniquement"],
    ["Pas de cortisolémie", "Surdosage"],
    "Surveillance",
    "La surveillance du traitement substitutif est essentiellement clinique : asthénie, poids, pression artérielle couchée et debout, signes de sous-dosage (asthénie, hypotension, mélanodermie) ou de surdosage (prise de poids, HTA, signes cushingoïdes, troubles du sommeil). Ni la cortisolémie ni l’ACTH ne sont utiles pour adapter l’hydrocortisone. Pour la fludrocortisone : pression artérielle, kaliémie et rénine.",
    SFE, saisie=unique("+Cliniquement", "Par la cortisolémie de 8 h", "Par l’ACTH plasmatique", "Par le test au Synacthène annuel")))
C(Carte("isur-isa-urgence", "245-15", "prises-en-charge", "Insuffisance surrénale aiguë : urgence vitale", "truefalse", 1,
    "Insuffisance surrénale aiguë : vrai ou faux ?",
    ["Urgence vitale, traiter avant la confirmation"],
    ["Choc", "Hydrocortisone"],
    "Urgence",
    "L’insuffisance surrénale aiguë est une urgence vitale (choc, hyperkaliémie, hypoglycémie) mortelle sans traitement. Toute suspicion impose l’injection immédiate d’hydrocortisone, sans attendre la confirmation biologique ; un prélèvement préalable pour cortisol et ACTH est fait si possible sans retarder l’injection.",
    SFE, saisie=vrai_faux("V C’est une urgence vitale | C’est une situation sans urgence", "V L’hydrocortisone est injectée sans attendre les résultats | L’hydrocortisone attend les résultats biologiques", "V Un choc réfractaire aux catécholamines peut la révéler | Un choc réfractaire aux catécholamines exclut ce diagnostic", "F Le diagnostic doit être confirmé par un test au Synacthène avant traitement | Le traitement n’attend pas le test au Synacthène", "F Elle se traite d’abord par fludrocortisone | Elle se traite d’abord par hydrocortisone IV")))
C(Carte("isur-isa-signes", "245-16", "signes", "Signes de l’insuffisance surrénale aiguë", "multi", 1,
    "Quels signes évoquent une insuffisance surrénale aiguë ?",
    ["Choc, douleurs abdominales, vomissements, fièvre, hyponatrémie, hyperkaliémie, hypoglycémie"],
    ["Abdomen", "Déshydratation"],
    "Signes",
    "Clinique : déshydratation extracellulaire, hypotension puis choc, douleurs abdominales parfois pseudo-chirurgicales, nausées, vomissements, diarrhée, fièvre, asthénie extrême, confusion ou coma, myalgies et crampes. Biologie : hyponatrémie, hyperkaliémie (forme primaire), hypoglycémie, insuffisance rénale fonctionnelle, hémoconcentration, acidose métabolique.",
    CEEDMM, saisie=multiple("+Douleurs abdominales pseudo-chirurgicales", "+Hypotension", "+Hyponatrémie", "+Hyperkaliémie", "+Hypoglycémie", "Hypernatrémie")))
C(Carte("isur-confirmer", "245-17", "biologie", "Confirmer une insuffisance surrénale aiguë", "single", 2,
    "Insuffisance surrénale aiguë suspectée en réanimation : quel dosage confirme le diagnostic ?",
    ["Cortisolémie basse inadaptée au stress"],
    ["Valeur attendue élevée", "Prélever avant"],
    "Confirmation",
    "En situation de stress, la cortisolémie devrait être élevée : une cortisolémie basse ou « normale » prélevée avant l’hydrocortisone est inadaptée et confirme l’insuffisance surrénale, l’ACTH précisant le niveau (élevée si primaire). Le test au Synacthène n’est pas nécessaire en urgence et se fait à distance. Le traitement ne doit jamais attendre ce dosage.",
    SFE, saisie=unique("+Cortisolémie basse inadaptée au stress", "Test au Synacthène en urgence", "Cortisol libre urinaire des 24 heures", "Scanner des surrénales")))
C(Carte("isur-decompensation", "245-18", "etiologies", "Causes de décompensation", "multi", 2,
    "Quelles causes déclenchent une insuffisance surrénale aiguë chez un patient traité ?",
    ["Infection, gastroentérite, chirurgie, arrêt du traitement, dose non adaptée"],
    ["Digestif", "Inducteur enzymatique"],
    "Facteurs de décompensation",
    "Causes de décompensation d’une insuffisance surrénale traitée : infection ou fièvre, gastroentérite (vomissements empêchant la prise orale, diarrhée), chirurgie, traumatisme, accouchement, arrêt intempestif ou défaut d’adaptation du traitement, prise d’un inducteur enzymatique (rifampicine, certains antiépileptiques), introduction de lévothyroxine chez un patient dont l’insuffisance surrénale associée n’est pas traitée.",
    CEEDMM, saisie=multiple("+Gastroentérite avec vomissements", "+Infection fébrile", "+Chirurgie sans adaptation", "+Introduction de rifampicine", "+Introduction de lévothyroxine sans hydrocortisone", "Arrêt d’un IPP")))
C(Carte("isur-revelatrice", "245-19", "maladies", "Insuffisance aiguë révélatrice", "single", 2,
    "Choc, douleurs abdominales et hyperkaliémie sous anticoagulant, sans antécédent : hypothèse ?",
    ["Insuffisance surrénale aiguë révélatrice"],
    ["Hémorragie bilatérale", "Révélation"],
    "Premier épisode",
    "L’insuffisance surrénale aiguë peut révéler la maladie : chez un patient sans antécédent, un choc avec douleurs abdominales, hyponatrémie et hyperkaliémie doit la faire évoquer, en particulier sous anticoagulant ou en cas de syndrome des antiphospholipides (hémorragie surrénalienne bilatérale), de sepsis à méningocoque (syndrome de Waterhouse-Friderichsen) ou d’insuffisance surrénale lente méconnue décompensée par une infection. Hydrocortisone immédiate.",
    CEEDMM, saisie=unique("+Insuffisance surrénale aiguë", "Occlusion intestinale aiguë sur bride", "Pancréatite aiguë", "Choc anaphylactique")))
C(Carte("isur-prevention", "245-20", "prises-en-charge", "Prévention de l’insuffisance surrénale aiguë", "multi", 2,
    "Comment prévenir l’insuffisance surrénale aiguë ?",
    ["Éducation, adaptation des doses, hydrocortisone périopératoire, décroissance des corticoïdes"],
    ["Sevrage", "Périopératoire"],
    "Prévention",
    "Prévention : éducation thérapeutique du patient et de son entourage (adaptation des doses, kit d’injection, carte), hydrocortisone parentérale lors d’une chirurgie, d’un accouchement ou d’un acte invasif, décroissance progressive d’une corticothérapie prolongée avec relais par hydrocortisone et évaluation de l’axe, information des médecins, adaptation lors d’une introduction d’inducteur enzymatique. L’arrêt brutal d’une corticothérapie prolongée est à proscrire.",
    SFE, saisie=multiple("+Éducation thérapeutique", "+Hydrocortisone parentérale lors d’une chirurgie", "+Décroissance progressive d’une corticothérapie prolongée", "+Carte d’insuffisant surrénalien", "Arrêt brutal des corticoïdes après 6 mois", "Diminuer la dose lors d’une infection")))
C(Carte("isur-stress", "245-21", "medicaments", "Adaptation au stress", "match", 2,
    "Associe chaque situation à l’adaptation de l’hydrocortisone.",
    ["Fièvre : doubler ou tripler ; vomissements : 100 mg IM ; chirurgie lourde : 100 mg IV puis 200 mg/24 h"],
    ["Stress mineur", "Stress majeur"],
    "Adaptation pharmacologique",
    "Stress mineur (fièvre, infection banale) : doubler ou tripler la dose orale d’hydrocortisone pendant l’épisode. Vomissements ou diarrhée : hydrocortisone 100 mg IM ou sous-cutanée et consultation. Chirurgie majeure, accouchement, sepsis : hydrocortisone 100 mg IV à l’induction puis 200 mg par 24 heures, décroissance en quelques jours. La fludrocortisone est inchangée.",
    SFE, saisie=appariement(("Fièvre à 38,5 °C", "Doubler ou tripler la dose orale"), ("Vomissements incoercibles", "Hydrocortisone 100 mg IM"), ("Colectomie programmée", "100 mg IV puis 200 mg par 24 heures"))))
C(Carte("isur-enfant-physio", "245-22", "mecanismes", "Physiopathologie chez l’enfant", "order", 2,
    "Classe les étapes physiopathologiques du déficit en 21-hydroxylase.",
    ["Défaut de cortisol, hausse de l’ACTH, hyperplasie, excès d’androgènes"],
    ["Rétrocontrôle", "Virilisation"],
    "Physiopathologie",
    "Chez l’enfant, l’insuffisance surrénale est surtout congénitale. Dans le déficit en 21-hydroxylase (hyperplasie congénitale des surrénales), le défaut de synthèse du cortisol (et souvent de l’aldostérone) lève le rétrocontrôle : l’ACTH augmente, les surrénales s’hyperplasient et les précurseurs (17-hydroxyprogestérone) sont déviés vers les androgènes, d’où une virilisation du fœtus féminin, et une perte de sel en cas de déficit en aldostérone.",
    PED, saisie=ordre("Défaut de synthèse du cortisol", "Augmentation de l’ACTH", "Hyperplasie des surrénales", "Accumulation de 17-hydroxyprogestérone", "Excès d’androgènes surrénaliens")))
C(Carte("isur-enfant-tableau", "245-23", "signes", "Tableaux chez l’enfant", "multi", 1,
    "Quels tableaux révèlent une insuffisance surrénale primaire chez le nouveau-né ?",
    ["Perte de sel, déshydratation, ambiguïté sexuelle, hypoglycémie"],
    ["2e-3e semaine", "Ambiguïté génitale"],
    "Tableaux cliniques",
    "Chez le nouveau-né : syndrome de perte de sel vers la 2e ou 3e semaine (stagnation ou perte de poids, vomissements, déshydratation, hyponatrémie, hyperkaliémie, collapsus), anomalie du développement génital chez la fille (virilisation : hypertrophie clitoridienne, fusion des bourrelets), hypoglycémie. Chez le garçon, les organes génitaux sont normaux, d’où un diagnostic plus tardif sans dépistage. Chez l’enfant plus grand : asthénie, mélanodermie, cassure staturopondérale, malaises hypoglycémiques. Les vomissements avec hyperkaliémie distinguent ce tableau d’une sténose du pylore (alcalose hypokaliémique).",
    PED, saisie=multiple("+Déshydratation avec hyponatrémie à 3 semaines", "+Hyperkaliémie", "+Virilisation des organes génitaux d’une fille", "+Hypoglycémie", "Alcalose hypokaliémique", "Hypertension artérielle")))
C(Carte("isur-enfant-bio", "245-24", "biologie", "Diagnostic biologique chez l’enfant", "truefalse", 2,
    "Diagnostic biologique de l’insuffisance surrénale de l’enfant : vrai ou faux ?",
    ["Dépistage néonatal de la 17-OHP, doses adaptées du Synacthène"],
    ["Guthrie", "17-OHP"],
    "Spécificités pédiatriques",
    "Spécificités : dépistage néonatal systématique du déficit en 21-hydroxylase par dosage de la 17-hydroxyprogestérone sur papier buvard à 72 heures de vie (faux positifs chez le prématuré), rythme circadien du cortisol absent les premiers mois, test au Synacthène à dose adaptée à la surface corporelle ou au poids, dosage de la rénine (élevée en cas de perte de sel) ; caryotype en cas d’ambiguïté sexuelle ; acides gras à très longue chaîne chez le garçon (adrénoleucodystrophie).",
    PED, saisie=vrai_faux("V La 17-hydroxyprogestérone est dépistée à la naissance | La 17-hydroxyprogestérone n’est dosée qu’à l’adolescence", "V Le rythme circadien du cortisol est absent chez le jeune nourrisson | Le rythme circadien du cortisol est présent dès la naissance", "V La dose de Synacthène est adaptée au poids ou à la surface | La dose de Synacthène est identique à celle de l’adulte", "F La cortisolémie de 8 h s’interprète comme chez l’adulte dès la naissance | La cortisolémie du nourrisson ne s’interprète pas comme chez l’adulte", "F Le dépistage néonatal repose sur le dosage de l’ACTH | Le dépistage néonatal se fait sur papier buvard vers J3")))
C(Carte("isur-nn-causes", "245-25", "etiologies", "Étiologies du nouveau-né et du nourrisson", "multi", 2,
    "Quelles causes d’insuffisance surrénale chez le nouveau-né et le nourrisson ?",
    ["Déficit en 21-hydroxylase, autres blocs, hypoplasie congénitale, déficit corticotrope"],
    ["Cause la plus fréquente", "95 %"],
    "Étiologies",
    "Chez le nouveau-né et le nourrisson : hyperplasies congénitales des surrénales (déficit en 21-hydroxylase, environ 95 % des cas, autosomique récessif ; plus rarement 11-bêta-hydroxylase, 3-bêta-hydroxystéroïde déshydrogénase, protéine StAR), hypoplasie congénitale des surrénales (gène NR0B1/DAX1, garçons), hémorragie surrénalienne néonatale, déficit corticotrope congénital (hypopituitarisme : hypoglycémie, micropénis, ictère cholestatique). L’insuffisance auto-immune survient plus tard dans l’enfance.",
    PED, saisie=multiple("+Déficit en 21-hydroxylase", "+Hypoplasie congénitale des surrénales", "+Hémorragie surrénalienne néonatale", "+Déficit corticotrope congénital", "Tuberculose surrénalienne", "Syndrome de Cushing")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "isur-def": "edn-245-definition",
    "isur-deux-types": "edn-245-pigmentation",
    "isur-primaire": "edn-245-potassium",
    "isur-corticotrope": "edn-245-aldosterone",
    "isur-cortisol8h": "edn-245-horaire",
    "isur-acth": "edn-245-acth",
    "isur-synacthene": "edn-245-synacthene",
    "isur-causes-primaire": "edn-245-autoimmunite",
    "isur-causes-corticotrope": "edn-245-corticotherapie",
    "isur-autres-corticotrope": "edn-245-sheehan",
    "isur-equivalences": "edn-245-equivalence",
    "isur-isa-pec": "edn-245-hydrocortisone",
    "isur-etp": "edn-245-trousse",
    "isur-surveillance": "edn-245-surveillance",
    "isur-isa-urgence": "edn-245-urgence",
    "isur-isa-signes": "edn-245-glycemie",
    "isur-confirmer": "edn-245-prelevements",
    "isur-decompensation": "edn-245-infection",
    "isur-revelatrice": "edn-245-revelation",
    "isur-prevention": "edn-245-carte",
    "isur-stress": "edn-245-stress",
    "isur-enfant-physio": "edn-245-androgenes",
    "isur-enfant-tableau": "edn-245-perte-sel",
    "isur-enfant-bio": "edn-245-17-ohp",
    "isur-nn-causes": "edn-245-enzyme"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("isur-w-isa1", "245-15", "prises-en-charge", "Insuffisance surrénale aiguë : urgence", "single", 6,
    "Suspicion d’insuffisance surrénale aiguë : conduite vis-à-vis des dosages ?",
    ["Traiter sans attendre les résultats"],
    ["Prélèvement", "Hydrocortisone", "Urgence vitale"],
    "Priorité",
    "ISA : urgence vitale ; prélever cortisol et ACTH puis injecter immédiatement hydrocortisone 100 mg IV ou IM, sans attendre les résultats ; remplissage, recherche du facteur déclenchant.",
    SFE, saisie=unique("+Traiter sans attendre les résultats", "Attendre le cortisol", "Faire un test au Synacthène d’abord", "Programmer une IRM hypophysaire en urgence")))
C(Carte("isur-w-isa2", "245-12", "medicaments", "Prise en charge de l’ISA", "single", 6,
    "Insuffisance surrénale aiguë : soluté de remplissage ?",
    ["Sérum salé isotonique"],
    ["Hyponatrémie", "Déshydratation", "Glucosé associé"],
    "Remplissage",
    "ISA : hydrocortisone 100 mg IV puis 200 mg/24 h, remplissage par sérum salé isotonique (+ glucosé si hypoglycémie), pas de potassium, correction du facteur déclenchant, surveillance en soins continus.",
    SFE, saisie=unique("+Sérum salé isotonique", "Glucosé 5 % sans sel", "Albumine", "Soluté enrichi en potassium")))
C(Carte("isur-w-2types", "245-02", "signes", "Deux types d’insuffisance surrénale lente", "single", 6,
    "Signe distinguant l’insuffisance surrénale primaire de la corticotrope ?",
    ["Mélanodermie"],
    ["ACTH élevée", "Pigmentation", "Plis palmaires"],
    "Signe cutané",
    "Insuffisance surrénale primaire : mélanodermie (ACTH élevée), hyperkaliémie (déficit en aldostérone). Insuffisance corticotrope : pâleur, pas d’hyperkaliémie, autres déficits hypophysaires possibles.",
    CEEDMM, saisie=unique("+Mélanodermie", "Asthénie", "Hypotension", "Hypoglycémie à jeun")))
C(Carte("isur-w-prim", "245-03", "biologie", "Insuffisance surrénale primaire", "single", 6,
    "Insuffisance surrénale primaire : anomalie du ionogramme ?",
    ["Hyperkaliémie"],
    ["Aldostérone", "Minéralocorticoïdes", "Natriurèse"],
    "Trouble ionique",
    "Insuffisance surrénale primaire : hyponatrémie avec natriurèse inadaptée, hyperkaliémie, hypoglycémie, insuffisance rénale fonctionnelle ; cortisol bas, ACTH élevée, rénine élevée.",
    CEEDMM, saisie=unique("+Hyperkaliémie", "Hypokaliémie", "Hypernatrémie", "Alcalose métabolique hypokaliémique")))
C(Carte("isur-w-cort", "245-04", "etiologies", "Insuffisance corticotrope", "single", 6,
    "Insuffisance corticotrope : cause la plus fréquente ?",
    ["Sevrage de glucocorticoïdes prolongés"],
    ["Freinage", "Iatrogène", "Sevrage"],
    "Cause iatrogène",
    "Insuffisance corticotrope : arrêt d’une corticothérapie prolongée (> 3 semaines à dose supraphysiologique), tumeurs hypophysaires, chirurgie, radiothérapie, hypophysite, immunothérapie, Sheehan.",
    CEEDMM, saisie=unique("+Sevrage de glucocorticoïdes prolongés", "Tuberculose surrénalienne", "Adrénalite auto-immune", "Hémorragie bilatérale des surrénales sous anticoagulant")))
C(Carte("isur-w-isa-sign", "245-16", "signes", "Signes de l’insuffisance surrénale aiguë", "single", 6,
    "Insuffisance surrénale aiguë : signe digestif trompeur ?",
    ["Douleurs abdominales"],
    ["Vomissements", "Pseudo-chirurgical", "Déshydratation"],
    "Piège diagnostique",
    "ISA : asthénie extrême, hypotension puis choc, douleurs abdominales pseudo-chirurgicales, vomissements, diarrhée, confusion, fièvre ; hyponatrémie, hyperkaliémie, hypoglycémie.",
    SFE, saisie=unique("+Douleurs abdominales", "Constipation opiniâtre", "Hématémèse", "Ascite abondante")))
C(Carte("isur-w-enf", "245-23", "etiologies", "Insuffisance surrénale de l’enfant", "single", 6,
    "Nouveau-née avec ambiguïté sexuelle et perte de sel : cause ?",
    ["Hyperplasie congénitale des surrénales"],
    ["21-hydroxylase", "17-OH-progestérone", "Dépistage néonatal"],
    "Bloc enzymatique",
    "Insuffisance surrénale primaire de l’enfant : hyperplasie congénitale des surrénales (déficit en 21-hydroxylase : virilisation chez la fille, perte de sel), dépistage néonatal (17-OHP) ; adrénoleucodystrophie chez le garçon.",
    PED, saisie=unique("+Hyperplasie congénitale des surrénales", "Syndrome de Turner", "Hypothyroïdie congénitale", "Syndrome de Klinefelter à révélation néonatale")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("isur-e-cort1", "245-02", "signes", "Insuffisance corticotrope : ionogramme", "single", 4,
    "Insuffisance corticotrope : ionogramme attendu ?",
    ["Pas d’hyperkaliémie"],
    ["Aldostérone", "Rénine", "Hyponatrémie"],
    "Ionogramme",
    "Insuffisance corticotrope : pâleur, pas d’hyperkaliémie ni de déshydratation majeure (aldostérone préservée, régulée par le système rénine-angiotensine), hyponatrémie possible par sécrétion inappropriée d’ADH ; autres déficits hypophysaires possibles. Primaire : mélanodermie, hypotension orthostatique marquée, hyperkaliémie.",
    CEEDMM, saisie=unique("+Pas d’hyperkaliémie", "Hyperkaliémie franche", "Hypernatrémie", "Hypercalcémie")))
C(Carte("isur-e-prim1", "245-03", "signes", "Muqueuses ardoisées", "single", 4,
    "Taches ardoisées des gencives et asthénie : diagnostic ?",
    ["Insuffisance surrénale primaire"],
    ["ACTH", "Pigmentation", "Addison"],
    "Diagnostic",
    "Insuffisance surrénale primaire : asthénie, amaigrissement, hypotension, mélanodermie et taches ardoisées des muqueuses, hyponatrémie, hyperkaliémie, insuffisance rénale fonctionnelle.",
    CEEDMM, saisie=unique("+Insuffisance surrénale primaire", "Insuffisance corticotrope", "Hémochromatose", "Hypothyroïdie")))
C(Carte("isur-e-ir1", "245-03", "biologie", "Insuffisance surrénale : rein", "single", 4,
    "Insuffisance surrénale primaire : anomalie rénale fréquente ?",
    ["Insuffisance rénale fonctionnelle"],
    ["Déshydratation", "Aldostérone", "Urée"],
    "Anomalie",
    "Le déficit en aldostérone entraîne perte de sel, déshydratation extracellulaire et insuffisance rénale fonctionnelle, avec hyperkaliémie.",
    CEEDMM, saisie=unique("+Insuffisance rénale fonctionnelle", "Insuffisance rénale organique", "Tubulopathie distale", "Glomérulonéphrite")))
C(Carte("isur-e-adh1", "245-04", "mecanismes", "Hyponatrémie corticotrope", "single", 6,
    "Insuffisance corticotrope : mécanisme de l’hyponatrémie ?",
    ["Sécrétion inappropriée d’ADH"],
    ["Cortisol", "Dilution", "Hypophyse"],
    "Mécanisme",
    "Dans l’insuffisance corticotrope, la carence en cortisol lève le frein sur l’ADH : hyponatrémie de dilution, sans hyperkaliémie ni déshydratation extracellulaire marquée.",
    CEEDMM, saisie=unique("+Sécrétion inappropriée d’ADH", "Perte rénale de sel", "Déficit en aldostérone", "Diurétique")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("isur-d-isa1", "245-12", "prises-en-charge", "ISA : hydrocortisone", "single", 4,
    "Insuffisance surrénale aiguë de l’adulte : hydrocortisone d’entretien ?",
    ["50 mg toutes les 6 heures"],
    ["Bolus 100 mg", "Intraveineux"],
    "Posologie",
    "ISA : urgence vitale traitée sans attendre les résultats : hydrocortisone 100 mg IV puis 50 mg toutes les 6 heures (ou 200 mg/24 h) ; sérum salé isotonique 1 litre la première heure, avec apport glucosé si hypoglycémie ; traiter le facteur déclenchant ; surveillance en soins intensifs. La fludrocortisone est inutile tant que l’hydrocortisone dépasse 50 mg/j.",
    CEEDMM, saisie=unique("+50 mg toutes les 6 heures", "10 mg par jour per os", "1 g en bolus unique", "5 mg deux fois par jour")))
C(Carte("isur-d-isa2", "245-12", "prises-en-charge", "ISA : remplissage", "single", 5,
    "Insuffisance surrénale aiguë : remplissage initial ?",
    ["1 litre de NaCl 0,9 % la première heure"],
    ["Hypovolémie", "Sodium"],
    "Soluté",
    "Sérum salé isotonique 1 L la première heure, puis selon l’hémodynamique ; glucosé si hypoglycémie.",
    CEEDMM, saisie=unique("+1 litre de NaCl 0,9 % la première heure", "Restriction hydrique", "Glucosé 5 % lent", "Albumine 20 %")))
C(Carte("isur-d-isa3", "245-12", "prises-en-charge", "Fludrocortisone", "single", 5,
    "ISA sous 200 mg/j d’hydrocortisone : fludrocortisone ?",
    ["Inutile"],
    ["Minéralocorticoïde", "Dose"],
    "Indication",
    "Au-delà de 50 mg/j, l’hydrocortisone a un effet minéralocorticoïde suffisant.",
    CEEDMM, saisie=unique("+Inutile", "Indispensable d’emblée", "À dose double", "En bolus IV")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("isur-b-sig1", "245-16", "biologie", "Biologie de l’insuffisance surrénale", "multiple", 4,
    "Insuffisance surrénale primaire : anomalies biologiques ?",
    ["Hyponatrémie", "Hyperkaliémie", "Insuffisance rénale fonctionnelle", "Acidose métabolique"],
    ["Minéralocorticoïdes", "Natriurèse"],
    "Biologie",
    "Clinique : asthénie extrême, amaigrissement, hypotension, mélanodermie (primaire), troubles digestifs (nausées, diarrhée). Biologie : hyponatrémie, hyperkaliémie, acidose métabolique, insuffisance rénale fonctionnelle par déshydratation extracellulaire, hypoglycémie.",
    CEEDMM, saisie=multiple("+Hyponatrémie", "+Hyperkaliémie", "+Insuffisance rénale fonctionnelle", "+Acidose métabolique", "Hypercalcémie majeure", "Alcalose hypokaliémique")))
C(Carte("isur-b-sig2", "245-16", "signes", "Clinique de l’insuffisance surrénale", "single", 4,
    "Insuffisance surrénale primaire : signe cutané ?",
    ["Mélanodermie"],
    ["ACTH", "Plis"],
    "Peau",
    "La mélanodermie (plis, cicatrices, muqueuses) traduit l’excès d’ACTH et oriente vers une cause primaire.",
    SFE, saisie=unique("+Mélanodermie", "Vitiligo isolé", "Vergetures pourpres", "Érythème facial")))
C(Carte("isur-b-cor1", "245-09", "etiologies", "Insuffisance corticotrope", "single", 4,
    "Insuffisance corticotrope : première cause ?",
    ["Corticothérapie prolongée"],
    ["Freinage", "Arrêt"],
    "Cause",
    "Les deux principales causes d’insuffisance corticotrope : corticothérapie prolongée (première cause, freinage de l’axe, d’où la décroissance progressive des doses) et tumeurs de la région hypothalamo-hypophysaire ou leur traitement (chirurgie, radiothérapie).",
    CEEDMM, saisie=unique("+Corticothérapie prolongée", "Tuberculose surrénalienne", "Rétraction corticale", "Hémorragie surrénalienne")))
C(Carte("isur-b-cor2", "245-09", "etiologies", "Arrêt de corticoïdes", "single", 5,
    "Corticothérapie longue : pourquoi décroître les doses ?",
    ["Hypophyse mise au repos"],
    ["Hypothalamo-hypophysaire", "Sevrage"],
    "Mécanisme",
    "La corticothérapie prolongée freine l’axe corticotrope : un arrêt brutal expose à l’insuffisance surrénale aiguë, d’où la décroissance progressive.",
    SFE, saisie=unique("+Hypophyse mise au repos", "Risque de rebond infectieux", "Prévention de l’ostéoporose", "Toxicité rénale")))
C(Carte("isur-b-cor3", "245-09", "etiologies", "Tumeur hypophysaire", "single", 5,
    "Adénome hypophysaire opéré : déficit corticotrope possible par ?",
    ["Chirurgie ou radiothérapie"],
    ["Tumeur", "Traitement"],
    "Cause",
    "Les tumeurs hypothalamo-hypophysaires donnent un déficit corticotrope par elles-mêmes ou par leur traitement (chirurgie, radiothérapie).",
    CEEDMM, saisie=unique("+Chirurgie ou radiothérapie", "Agonistes dopaminergiques", "Somatostatine", "Lévothyroxine")))
C(Carte("isur-b-enf1", "245-23", "maladies", "Hyperplasie congénitale", "single", 4,
    "Insuffisance surrénale du nouveau-né : cause la plus fréquente ?",
    ["Déficit en 21-hydroxylase"],
    ["Dépistage", "Virilisation"],
    "Cause",
    "Insuffisance surrénale primaire de l’enfant : surtout hyperplasie congénitale par déficit en 21-hydroxylase (dépistage néonatal par 17-OHP) : virilisation chez la fille (hypertrophie clitoridienne, fusion des bourrelets), perte de sel vers J7-J15 chez le garçon, d’où un diagnostic plus tardif sans dépistage. Les vomissements avec hyperkaliémie distinguent ce tableau d’une sténose du pylore (alcalose hypokaliémique).",
    PED, saisie=unique("+Déficit en 21-hydroxylase", "Adrénoleucodystrophie", "Hémorragie surrénalienne", "Tuberculose")))
C(Carte("isur-b-enf2", "245-23", "maladies", "Perte de sel ou sténose du pylore", "single", 5,
    "Nourrisson qui vomit : ionogramme orientant vers la perte de sel ?",
    ["Hyperkaliémie"],
    ["Pylore", "Alcalose"],
    "Biologie",
    "Des vomissements avec hyperkaliémie et hyponatrémie évoquent la perte de sel surrénalienne ; la sténose du pylore donne une alcalose hypokaliémique hypochlorémique.",
    PED, saisie=unique("+Hyperkaliémie", "Alcalose hypochlorémique", "Hypokaliémie", "Hypernatrémie")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("isur-n-urg1", "245-15", "prises-en-charge", "Suspicion d’ISA", "single", 4,
    "Suspicion d’insuffisance surrénale aiguë : premier geste ?",
    ["Hydrocortisone IV"],
    ["Prélèvement", "Délai"],
    "Geste",
    "Toute suspicion d’insuffisance surrénale aiguë impose l’injection immédiate d’hydrocortisone, après un prélèvement préalable pour cortisol et ACTH fait si possible sans retarder l’injection ; remplissage, glucosé, recherche du facteur déclenchant. Biologie : hyponatrémie, hyperkaliémie, hypoglycémie.",
    SFE, saisie=unique("+Hydrocortisone IV", "Test au Synacthène d’abord", "Scanner surrénalien", "Fludrocortisone orale")))
C(Carte("isur-n-urg2", "245-15", "biologie", "Biologie de l’ISA", "multiple", 5,
    "Insuffisance surrénale aiguë : ionogramme typique ?",
    ["Hyponatrémie", "Hyperkaliémie", "Hypoglycémie"],
    ["Minéralocorticoïde", "Déshydratation"],
    "Biologie",
    "ISA : hyponatrémie, hyperkaliémie (insuffisance primaire), hypoglycémie, insuffisance rénale fonctionnelle.",
    CEEDMM, saisie=multiple("+Hyponatrémie", "+Hyperkaliémie", "+Hypoglycémie", "Hypercalcémie majeure", "Alcalose hypokaliémique")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("isur-t-cor1", "245-05", "biologie", "Cortisolémie à 8 h", "truefalse", 4,
    "Cortisol de 8 h : vrai ou faux ?",
    ["Évaluer"],
    ["Protéine porteuse", "Seuils"],
    "Prescription",
    "Cortisolémie à 8 h, à distance d’une prise d’hydrocortisone (arrêt la veille au soir), en tenant compte d’une contraception œstrogénique orale qui augmentent la protéine porteuse (CBG) ; seuils variables selon la technique : très basse (< 50-80 nmol/L) insuffisance surrénale très probable, élevée (> 300-450) l’élimine ; entre les deux : test au Synacthène.",
    SFE, saisie=vrai_faux("V Hydrocortisone arrêtée la veille au soir | Prélèvement juste après l’hydrocortisone", "V Œstrogènes oraux : cortisol faussement haut | Œstrogènes oraux : cortisol faussement bas", "V Seuils variables selon la technique | Seuil universel unique")))
C(Carte("isur-t-cor2", "245-05", "biologie", "Cortisol intermédiaire", "single", 4,
    "Cortisol de 8 h intermédiaire : examen suivant ?",
    ["Test au Synacthène"],
    ["Stimulation", "ACTH"],
    "Prescription",
    "Cortisolémie intermédiaire : test de stimulation au Synacthène (tétracosactide) ; insuffisance surrénale si pic < seuil de la technique.",
    SFE, saisie=unique("+Test au Synacthène", "Test de freinage à la dexaméthasone", "Scanner surrénalien", "Cortisol de minuit")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("isur-o-eq1", "245-11", "medicaments", "Équivalences des corticoïdes", "match", 4,
    "Corticoïde et équivalent de 5 mg de prednisone : appariez.",
    ["Appariement"],
    ["Anti-inflammatoire", "Équivalence"],
    "Équivalences",
    "Équivalences anti-inflammatoires de 5 mg de prednisone : 20 mg d’hydrocortisone, 4 mg de méthylprednisolone, 0,75 mg de dexaméthasone, 0,75 mg de bétaméthasone.",
    CEEDMM, saisie=appariement(("Hydrocortisone", "20 mg"), ("Méthylprednisolone", "4 mg"), ("Dexaméthasone", "0,75 mg"), ("Prednisolone", "5 mg"))))
C(Carte("isur-o-eq2", "245-11", "medicaments", "Hydrocortisone substitutive", "truefalse", 4,
    "Hydrocortisone dans l’insuffisance surrénale : vrai ou faux ?",
    ["Évaluer"],
    ["Substitution", "Demi-vie"],
    "Pharmacologie",
    "L’hydrocortisone reproduit le mieux la sécrétion physiologique (demi-vie courte, plusieurs prises) et a une activité minéralocorticoïde notable : c’est le traitement substitutif de référence. Dexaméthasone : demi-vie longue, sans activité minéralocorticoïde.",
    SFE, saisie=vrai_faux("V Demi-vie courte | Demi-vie longue", "V Activité minéralocorticoïde notable | Activité minéralocorticoïde nulle", "V Plusieurs prises par jour | Une prise par semaine")))
C(Carte("isur-o-dg1", "245-17", "biologie", "Insuffisance surrénale aiguë : diagnostic", "multiple", 4,
    "Suspicion d’insuffisance surrénale aiguë : bonnes pratiques ?",
    ["Prélever cortisol et ACTH", "Hydrocortisone sans attendre", "Synacthène à distance"],
    ["Stress", "Urgence"],
    "Diagnostic",
    "En situation de stress, la cortisolémie devrait être élevée : une cortisolémie « normale » prélevée avant l’hydrocortisone est inadaptée et confirme l’insuffisance surrénale ; l’ACTH précise le niveau. Le traitement ne doit jamais attendre ce dosage ; le test au Synacthène n’est pas nécessaire en urgence.",
    SFE, saisie=multiple("+Prélever cortisol et ACTH", "+Hydrocortisone sans attendre", "+Synacthène à distance", "Attendre le résultat avant traiter", "Synacthène avant l’hydrocortisone")))
C(Carte("isur-o-dg2", "245-17", "biologie", "Cortisolémie en choc", "unique", 4,
    "Choc avec cortisolémie « normale » à 300 nmol/L : interprétation ?",
    ["Inadaptée au stress"],
    ["Insuffisance surrénale", "Choc"],
    "Interprétation",
    "En situation de stress aigu, la cortisolémie devrait être élevée : une valeur « normale » est inadaptée et oriente vers une insuffisance surrénale.",
    SFE, saisie=unique("+Inadaptée au stress", "Rassurante", "Témoin de surdosage", "Sans valeur interprétable")))
C(Carte("isur-o-pre1", "245-20", "prises-en-charge", "Prévention de l’insuffisance surrénale aiguë", "multiple", 3,
    "Insuffisance surrénale chronique : prévention de la crise ?",
    ["Doubler la dose si fièvre", "Injection avant acte invasif", "Carte d’insuffisant surrénalien", "Éducation de l’entourage"],
    ["Stress", "Hydrocortisone"],
    "Prévention",
    "Éducation du patient et de son entourage, carte et kit d’hydrocortisone injectable, augmentation des doses en cas de stress (fièvre, infection), injection avant un acte invasif ou une chirurgie, adaptation lors d’une introduction d’inducteur enzymatique, information des médecins. L’arrêt brutal d’une corticothérapie prolongée est à proscrire.",
    SFE, saisie=multiple("+Doubler la dose si fièvre", "+Injection avant acte invasif", "+Carte d’insuffisant surrénalien", "+Éducation de l’entourage", "Arrêt si vomissements", "Diminution en cas de fièvre")))
C(Carte("isur-o-sur1", "245-14", "prises-en-charge", "Surveillance de l’hydrocortisone", "multiple", 4,
    "Insuffisance surrénale traitée : éléments de surveillance ?",
    ["Asthénie", "Pression artérielle couchée-debout", "Prise de poids", "Troubles du sommeil"],
    ["Clinique", "Dose"],
    "Surveillance",
    "La surveillance est essentiellement clinique : sous-dosage (asthénie, hypotension, perte de poids), surdosage (prise de poids, troubles du sommeil, HTA). Ni la cortisolémie ni l’ACTH ne sont utiles pour adapter l’hydrocortisone ; rénine pour adapter la fludrocortisone.",
    CEEDMM, saisie=multiple("+Asthénie", "+Pression artérielle couchée-debout", "+Prise de poids", "+Troubles du sommeil", "Cortisolémie mensuelle", "ACTH trimestrielle")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("isur-i-def1", "245-01", "maladies", "Insuffisance surrénale : formes", "match", 4,
    "Forme d’insuffisance surrénale et caractéristique : appariez.",
    ["Appariement"],
    ["Cortisol", "Hypophyse"],
    "Définition",
    "Insuffisance surrénale = défaut de sécrétion de cortisol. Périphérique (maladie d’Addison) : atteinte surrénalienne, déficit en cortisol et en aldostérone, ACTH élevée, mélanodermie. Centrale (hypophysaire) : ACTH basse, avec déficit isolé en cortisol, l’aldostérone étant régulée par le système rénine-angiotensine.",
    CEEDMM, saisie=appariement(("Insuffisance périphérique", "ACTH élevée"), ("Insuffisance centrale", "Aldostérone préservée"), ("Maladie d’Addison", "Mélanodermie"))))
C(Carte("isur-i-def2", "245-01", "mecanismes", "IS centrale : aldostérone", "unique", 4,
    "Insuffisance surrénale centrale : pourquoi l’aldostérone est-elle préservée ?",
    ["Régulation par la rénine-angiotensine"],
    ["Hypophyse", "Minéralocorticoïde"],
    "Centrale",
    "L’aldostérone est principalement régulée par le système rénine-angiotensine et le potassium, non par l’ACTH : dans l’insuffisance centrale, le déficit porte sur le cortisol isolément (pas d’hyperkaliémie).",
    CEEDMM, saisie=unique("+Régulation par la rénine-angiotensine", "Sécrétion d’aldostérone par l’hypophyse", "Compensation par le cortisol", "Production hépatique d’aldostérone")))
C(Carte("isur-i-isa1", "245-19", "signes", "ISA révélatrice", "multiple", 4,
    "Insuffisance surrénale aiguë inaugurale : circonstances ?",
    ["Infection chez une IS lente méconnue", "Hémorragie surrénalienne sous anticoagulant", "Syndrome de Waterhouse-Friderichsen", "Arrêt brutal d’une corticothérapie"],
    ["Choc", "Hyperkaliémie"],
    "Révélation",
    "L’ISA peut être révélatrice : insuffisance surrénale lente méconnue décompensée par une infection, hémorragie surrénalienne bilatérale (en particulier sous anticoagulant, SAPL), syndrome de Waterhouse-Friderichsen (méningococcémie). Un choc avec douleurs abdominales, hyponatrémie et hyperkaliémie doit la faire évoquer.",
    CEEDMM, saisie=multiple("+Infection chez une IS lente méconnue", "+Hémorragie surrénalienne sous anticoagulant", "+Syndrome de Waterhouse-Friderichsen", "+Arrêt brutal d’une corticothérapie", "Hyperthyroïdie traitée", "Hypercalcémie isolée")))
C(Carte("isur-i-isa2", "245-19", "signes", "ISA : tableau", "unique", 4,
    "Choc avec douleurs abdominales, hyponatrémie et hyperkaliémie : diagnostic ?",
    ["Insuffisance surrénale aiguë"],
    ["Hydrocortisone", "Mélanodermie"],
    "Urgence",
    "Un choc avec douleurs abdominales (pseudo-chirurgicales), hyponatrémie et hyperkaliémie doit faire évoquer une insuffisance surrénale aiguë : hydrocortisone IV sans attendre les résultats.",
    CEEDMM, saisie=unique("+Insuffisance surrénale aiguë", "Pancréatite aiguë", "Occlusion intestinale", "Acidocétose diabétique")))
C(Carte("isur-i-isa3", "245-19", "complications", "Waterhouse-Friderichsen", "unique", 4,
    "Purpura fulminans avec choc réfractaire : atteinte surrénale ?",
    ["Hémorragie surrénalienne bilatérale"],
    ["Méningocoque", "Nécrose"],
    "Waterhouse",
    "Le syndrome de Waterhouse-Friderichsen associe purpura fulminans (méningocoque surtout) et hémorragie surrénalienne bilatérale avec insuffisance surrénale aiguë.",
    CEEDMM, saisie=unique("+Hémorragie surrénalienne bilatérale", "Adénome surrénalien sécrétant du cortisol", "Hyperplasie congénitale", "Phéochromocytome")))
C(Carte("isur-i-acth1", "245-06", "biologie", "ACTH : prélèvement", "multiple", 4,
    "Dosage de l’ACTH : modalités ?",
    ["À 8 heures", "Avec le cortisol", "Tube EDTA réfrigéré", "Acheminement rapide"],
    ["Niveau", "Localisation"],
    "ACTH",
    "L’ACTH se dose à 8 heures, en même temps que le cortisol, sur tube EDTA réfrigéré acheminé rapidement au laboratoire. Elle sert à localiser le niveau de l’atteinte : cortisol bas avec ACTH élevée = périphérique ; ACTH basse ou anormalement normale = centrale.",
    CEEDMM, saisie=multiple("+À 8 heures", "+Avec le cortisol", "+Tube EDTA réfrigéré", "+Acheminement rapide", "À 23 heures", "Tube sec à température ambiante")))
C(Carte("isur-i-acth2", "245-06", "biologie", "ACTH : interprétation", "match", 4,
    "Profil hormonal à 8 h et niveau d’atteinte : appariez.",
    ["Appariement"],
    ["Surrénale", "Hypophyse"],
    "Interprétation",
    "Cortisol bas avec ACTH élevée : insuffisance surrénale périphérique. Cortisol bas avec ACTH basse ou anormalement normale : insuffisance centrale. Cortisol normal : pas d’insuffisance (selon le seuil).",
    CEEDMM, saisie=appariement(("Cortisol bas, ACTH haute", "Atteinte périphérique"), ("Cortisol bas, ACTH normale", "Atteinte centrale"), ("Cortisol bas, ACTH basse", "Déficit corticotrope"))))
C(Carte("isur-i-syn1", "245-07", "biologie", "Test au Synacthène : limites", "unique", 5,
    "Insuffisance corticotrope récente après chirurgie hypophysaire : Synacthène ?",
    ["Faux négatif possible"],
    ["Atrophie", "Tétracosactide"],
    "Synacthène",
    "Test au tétracosactide : pic de cortisol supérieur à environ 500 nmol/L (seuil dépendant de la technique) = réponse normale. En cas d’insuffisance corticotrope récente (par exemple après chirurgie hypophysaire), la surrénale peut répondre normalement car elle n’est pas encore atrophiée : faux négatif.",
    CEEDMM, saisie=unique("+Faux négatif possible", "Faux positif fréquent", "Test infaisable", "Résultat fiable dès J1")))
C(Carte("isur-i-hcs1", "245-25", "etiologies", "IS du nouveau-né : causes", "multiple", 5,
    "Insuffisance surrénale néonatale : causes ?",
    ["Déficit en 21-hydroxylase", "Déficit en 3-bêta-HSD", "Mutation de StAR", "Hypoplasie congénitale DAX1"],
    ["Récessif", "Auto-immune"],
    "Nouveau-né",
    "Causes néonatales : hyperplasies congénitales des surrénales (autosomique récessif) — déficit en 21-hydroxylase (≈ 95 %), plus rarement 11-bêta-hydroxylase, 3-bêta-hydroxystéroïde déshydrogénase, protéine StAR ; hypoplasie congénitale (gène NR0B1/DAX1). L’insuffisance auto-immune survient plus tard dans l’enfance.",
    PED, saisie=multiple("+Déficit en 21-hydroxylase", "+Déficit en 3-bêta-HSD", "+Mutation de StAR", "+Hypoplasie congénitale DAX1", "Maladie d’Addison auto-immune", "Tuberculose surrénalienne")))
C(Carte("isur-i-hcs2", "245-25", "etiologies", "HCS : transmission", "unique", 4,
    "Déficit en 21-hydroxylase : mode de transmission ?",
    ["Autosomique récessif"],
    ["CYP21A2", "Dépistage néonatal"],
    "Génétique",
    "Le déficit en 21-hydroxylase (gène CYP21A2) est autosomique récessif ; dépistage néonatal par la 17-OH-progestérone ; forme classique avec perte de sel et virilisation chez la fille.",
    PED, saisie=unique("+Autosomique récessif", "Autosomique dominant", "Lié à l’X dominant", "Mitochondrial")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("isur-l-etp1", "245-13", "prises-en-charge", "Éducation de l’insuffisant surrénalien", "multiple", 3,
    "Insuffisance surrénale chronique : messages d’éducation ?",
    ["Augmenter l’hydrocortisone en cas d’infection", "Injection en cas de vomissements puis consulter", "Pas de régime sans sel"],
    ["Surrénale", "Stress"],
    "Éducation",
    "Ne pas arrêter le traitement ; doubler ou tripler l’hydrocortisone en cas d’infection, de fièvre ou d’effort important ; en cas de vomissements ou de diarrhée, injection d’hydrocortisone IM puis consulter ; porter une carte ; signaler sa maladie avant toute chirurgie ; ne pas suivre de régime sans sel.",
    CEEDMM, saisie=multiple("+Augmenter l’hydrocortisone en cas d’infection", "+Injection en cas de vomissements puis consulter", "+Pas de régime sans sel", "Arrêt du traitement si fièvre", "Régime hyposodé strict")))
C(Carte("isur-l-str1", "245-21", "medicaments", "Adaptation au stress", "match", 3,
    "Situation et adaptation : appariez.",
    ["Appariement"],
    ["Surrénale", "Stress"],
    "Adaptation",
    "Stress mineur (infection banale, fièvre) : doubler ou tripler l’hydrocortisone, décroissance en quelques jours. Vomissements ou diarrhée : hydrocortisone injectable puis consultation. Chirurgie lourde : hydrocortisone IV à forte dose. La fludrocortisone est inchangée.",
    SFE, saisie=appariement(("Infection banale", "Doubler la dose orale"), ("Vomissements", "Hydrocortisone injectable"), ("Fludrocortisone", "Dose inchangée"))))
C(Carte("isur-l-cor1", "245-10", "etiologies", "Causes d’insuffisance corticotrope", "multiple", 4,
    "Insuffisance corticotrope : causes hors corticothérapie ?",
    ["Syndrome de Sheehan", "Hypophysite sous anti-CTLA-4", "Opioïdes au long cours"],
    ["Hypophyse", "ACTH"],
    "Causes",
    "Causes : tumeurs hypothalamo-hypophysaires, nécrose hypophysaire après hémorragie du post-partum (Sheehan), hypophysites auto-immunes ou sous immunothérapie (anti-CTLA-4, plus rarement anti-PD-1), opioïdes au long cours, traumatisme crânien, irradiation. ACTH basse ou normale de façon inappropriée.",
    CEEDMM, saisie=multiple("+Syndrome de Sheehan", "+Hypophysite sous anti-CTLA-4", "+Opioïdes au long cours", "Tuberculose surrénalienne", "Adrénalite auto-immune")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("isur-a-eti1", "245-08", "etiologies", "Insuffisance surrénale : causes", "match", 3,
    "Cause d’insuffisance surrénale et indice : appariez.",
    ["Appariement"],
    ["Adulte", "Surrénales"],
    "Étiologies",
    "Rétraction corticale auto-immune (première cause) : anticorps anti-21-hydroxylase. Tuberculose : calcifications surrénaliennes. Adrénoleucodystrophie : homme jeune, acides gras à très longue chaîne. Hémorragie bilatérale : anticoagulants, syndrome des antiphospholipides. Syndrome de Sheehan : insuffisance corticotrope après hémorragie du post-partum.",
    CEEDMM, saisie=appariement(("Auto-immune", "Anti-21-hydroxylase"), ("Tuberculose", "Calcifications surrénaliennes"), ("Adrénoleucodystrophie", "Homme jeune"), ("Syndrome de Sheehan", "Hémorragie du post-partum"))))
C(Carte("isur-a-eti2", "245-08", "etiologies", "Première cause d’Addison", "unique", 2,
    "Insuffisance surrénale primaire de l’adulte : première cause ?",
    ["Auto-immune"],
    ["Rétraction", "Anticorps"],
    "Étiologie",
    "La rétraction corticale auto-immune (anticorps anti-21-hydroxylase) est la première cause d’insuffisance surrénale primaire de l’adulte en France, devant la tuberculose.",
    CEEDMM, saisie=unique("+Auto-immune", "Tuberculose", "Métastases", "Hémorragie bilatérale")))
C(Carte("isur-a-dec1", "245-18", "etiologies", "Décompensation d’une insuffisance surrénale", "multiple", 3,
    "Insuffisance surrénale traitée : causes de décompensation ?",
    ["Vomissements empêchant la prise orale", "Inducteur enzymatique", "Infection intercurrente"],
    ["Hydrocortisone", "Stress"],
    "Décompensation",
    "Décompensation : infection, diarrhée, vomissements empêchant la prise orale, traumatisme, chirurgie, accouchement sans adaptation des doses ; arrêt du traitement ; prise d’un inducteur enzymatique (rifampicine, certains antiépileptiques) accélérant le catabolisme de l’hydrocortisone.",
    CEEDMM, saisie=multiple("+Vomissements empêchant la prise orale", "+Inducteur enzymatique", "+Infection intercurrente", "Repos au lit", "Prise de paracétamol")))
C(Carte("isur-a-dec2", "245-18", "medicaments", "Inducteurs et hydrocortisone", "unique", 3,
    "Patient sous hydrocortisone débutant la rifampicine : risque ?",
    ["Insuffisance surrénale aiguë"],
    ["Inducteur", "Catabolisme"],
    "Interaction",
    "La rifampicine, inducteur enzymatique, accélère le catabolisme de l’hydrocortisone : il faut augmenter les doses pour éviter une décompensation.",
    CEEDMM, saisie=unique("+Insuffisance surrénale aiguë", "Syndrome de Cushing", "Hyperkaliémie isolée", "Hypertension artérielle maligne aiguë")))
C(Carte("isur-a-enf1", "245-24", "biologie", "Insuffisance surrénale de l’enfant : biologie", "truefalse", 3,
    "Hyperplasie congénitale des surrénales : biologie, vrai ou faux ?",
    ["Évaluer"],
    ["Néonatal", "Dépistage"],
    "Spécificités",
    "Dépistage néonatal de l’hyperplasie congénitale (17-hydroxyprogestérone), avec faux positifs chez le prématuré ; rénine élevée en cas de perte de sel ; caryotype en cas d’ambiguïté sexuelle ; acides gras à très longue chaîne chez le garçon (adrénoleucodystrophie).",
    PED, saisie=vrai_faux("V Faux positifs chez le prématuré | Faux positifs exclus chez le prématuré", "V Acides gras à très longue chaîne chez le garçon | Acides gras chez la fille seulement", "V Rénine élevée si perte de sel | Rénine basse si perte de sel")))
C(Carte("isur-a-phy1", "245-22", "mecanismes", "Hyperplasie congénitale des surrénales", "order", 3,
    "Déficit en 21-hydroxylase : séquence physiopathologique ?",
    ["Défaut de synthèse du cortisol", "Levée du rétrocontrôle", "Hausse de l’ACTH", "Excès d’androgènes"],
    ["Enfant", "Virilisation"],
    "Physiopathologie",
    "Chez l’enfant, l’insuffisance surrénale est surtout congénitale. Dans le déficit en 21-hydroxylase, le défaut de cortisol lève le rétrocontrôle, l’ACTH augmente et les précurseurs sont déviés vers les androgènes, d’où une virilisation du fœtus féminin, et une perte de sel en cas de déficit en aldostérone.",
    PED, saisie=ordre("Défaut de synthèse du cortisol", "Levée du rétrocontrôle", "Hausse de l’ACTH", "Excès d’androgènes")))
C(Carte("isur-a-phy2", "245-22", "complications", "Perte de sel néonatale", "unique", 3,
    "Hyperplasie congénitale avec déficit en aldostérone : risque néonatal ?",
    ["Syndrome de perte de sel"],
    ["Natrémie", "Kaliémie"],
    "Complication",
    "Le déficit en aldostérone entraîne, vers la 2e semaine de vie, un syndrome de perte de sel : hyponatrémie, hyperkaliémie, déshydratation.",
    PED, saisie=unique("+Syndrome de perte de sel", "Syndrome d’hypercorticisme", "Hypokaliémie", "Polyglobulie")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("isur-s2-cen1", "245-02", "signes", "Insuffisance surrénale : périphérique ou centrale", "match", 3,
    "Associer chaque signe au type d’insuffisance surrénale.",
    ["Appariement"],
    ["Surrénale", "Cortisol"],
    "Deux types",
    "Insuffisance surrénale périphérique : déficit en cortisol et en aldostérone (régulée par le système rénine-angiotensine) : hyperkaliémie, déshydratation, hypotension orthostatique marquée ; mélanodermie par excès d’ACTH. Centrale (corticotrope) : seule la sécrétion de cortisol est altérée, pas d’hyperkaliémie ni de déshydratation majeure, pâleur, hyponatrémie possible par sécrétion inappropriée d’ADH, autres déficits hypophysaires possibles.",
    CEEDMM, saisie=appariement(("Mélanodermie", "Périphérique"), ("Pâleur et autres déficits hypophysaires", "Centrale"), ("Hyperkaliémie", "Déficit en aldostérone"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("isur-u2-enf1", "245-23", "signes", "Insuffisance surrénale du nourrisson", "unique", 3,
    "Nourrisson, vomissements, déshydratation, hyponatrémie, hyperkaliémie : diagnostic ?",
    ["Hyperplasie congénitale des surrénales"],
    ["17-OHP", "Nouveau-né"],
    "Perte de sel",
    "Insuffisance surrénale primaire de l’enfant : chez le nourrisson, hyperplasie congénitale des surrénales (déficit en 21-hydroxylase) avec syndrome de perte de sel ; dépistage néonatal par 17-OHP ; hypertrophie clitoridienne chez la fille. Les vomissements avec hyperkaliémie distinguent ce tableau d’une sténose du pylore : la sténose du pylore donne une alcalose hypokaliémique hypochlorémique. Chez le garçon, sans ambiguïté génitale, d’où un diagnostic plus tardif sans dépistage.",
    CEEDMM, saisie=unique("+Hyperplasie congénitale des surrénales", "Sténose hypertrophique du pylore du nourrisson", "Gastroentérite aiguë virale", "Tubulopathie de Bartter")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("isur-w2-sig1", "245-03", "signes", "Insuffisance surrénale primaire", "multiple", 2,
    "Insuffisance surrénale primaire : signes cliniques et biologiques ?",
    ["Mélanodermie des plis palmaires", "Taches ardoisées des muqueuses", "Hyponatrémie avec natriurèse inadaptée", "Hyperkaliémie"],
    ["Cortisol", "Addison"],
    "Signes",
    "Insuffisance surrénale primaire : asthénie, amaigrissement, hypotension, troubles digestifs, mélanodermie (plis palmaires, cicatrices, taches ardoisées des muqueuses) par excès d’ACTH. Le déficit en aldostérone entraîne perte de sel : hyponatrémie avec natriurèse inadaptée, hyperkaliémie. Aussi hypoglycémie, hypercalcémie modérée.",
    CEEDMM, saisie=multiple("+Mélanodermie des plis palmaires", "+Taches ardoisées des muqueuses", "+Hyponatrémie avec natriurèse inadaptée", "+Hyperkaliémie", "Hypertension artérielle", "Hypokaliémie")))
C(Carte("isur-w2-isa1", "245-12", "prises-en-charge", "Insuffisance surrénale aiguë", "truefalse", 3,
    "Traiter une insuffisance surrénale aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cortisol", "Choc"],
    "Urgence",
    "Urgence vitale traitée sans attendre les résultats (prélever cortisol et ACTH avant) : hydrocortisone 100 mg IV puis 200 mg/24 h, réhydratation par sérum salé isotonique, avec apport glucosé si hypoglycémie, pas d’apport de potassium, surveillance en soins intensifs. À forte dose, l’hydrocortisone a un effet minéralocorticoïde suffisant : pas de fludrocortisone initiale, puis selon l’hémodynamique et la cause.",
    SFE, saisie=vrai_faux("V Traiter sans attendre les résultats | Attendre la cortisolémie avant de traiter", "V Pas d’apport de potassium | Supplémentation potassique d’emblée", "V Hydrocortisone à forte dose suffit | Fludrocortisone indispensable dès l’admission")))
C(Carte("isur-w2-cor1", "245-09", "etiologies", "Insuffisance corticotrope", "truefalse", 2,
    "Insuffisance surrénale d’origine hypophysaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["ACTH", "Hypophyse"],
    "Causes",
    "Deux principales causes d’insuffisance corticotrope : corticothérapie prolongée (première cause, freinage de l’axe : un arrêt brutal expose à l’insuffisance surrénale aiguë, d’où la décroissance progressive des doses) et tumeurs de la région hypothalamo-hypophysaire ou leur traitement (chirurgie, radiothérapie). Pas de mélanodermie ni d’hyperkaliémie.",
    SFE, saisie=vrai_faux("V Corticothérapie : première cause | Tuberculose surrénalienne : première cause", "V Décroissance progressive des corticoïdes | Arrêt brutal recommandé", "V Pas de mélanodermie | Mélanodermie typique")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("isur-x2-sig1", "245-16", "signes", "Signes de l’insuffisance surrénale primaire", "multiple", 2,
    "Insuffisance surrénale primaire : signes ?",
    ["Mélanodermie", "Hyperkaliémie", "Asthénie extrême"],
    ["Surrénale", "Cortisol"],
    "ACTH",
    "Insuffisance surrénale : asthénie extrême, amaigrissement, hypotension, troubles digestifs, hyponatrémie, hyperkaliémie (déficit minéralocorticoïde), hypoglycémie. La mélanodermie traduit l’excès d’ACTH et oriente vers une cause primaire.",
    SFE, saisie=multiple("+Mélanodermie", "+Hyperkaliémie", "+Asthénie extrême", "Hypertension artérielle", "Obésité facio-tronculaire")))
C(Carte("isur-x2-dia1", "245-17", "biologie", "Confirmer une insuffisance surrénale aiguë", "truefalse", 3,
    "Insuffisance surrénale aiguë, confirmation : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Surrénale", "Urgence"],
    "Dosage",
    "En situation de stress aigu, la cortisolémie devrait être élevée : une cortisolémie basse prélevée avant traitement confirme l’insuffisance surrénale, l’ACTH précisant le niveau. Le test au Synacthène n’est pas nécessaire en urgence. Le traitement n’attend pas ce dosage.",
    SFE, saisie=vrai_faux("V Cortisol bas en situation de stress : confirmation | Cortisol bas en situation de stress : normal", "V Prélever avant hydrocortisone | Prélever après 48 h d’hydrocortisone", "V Synacthène non nécessaire en urgence | Synacthène avant tout traitement")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("isur-y2-sv1", "245-14", "prises-en-charge", "Surveillance de l’insuffisance surrénale", "truefalse", 2,
    "Insuffisance surrénale traitée : surveillance, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cortisol", "Substitution"],
    "Suivi",
    "La surveillance est clinique : asthénie, poids, PA, signes de sous-dosage ou de surdosage (signes cushingoïdes). Ni la cortisolémie ni l’ACTH ne sont utiles pour adapter l’hydrocortisone ; kaliémie, PA et rénine pour adapter la fludrocortisone.",
    CEEDMM, saisie=vrai_faux("V Rénine pour la fludrocortisone | Rénine pour l’hydrocortisone", "V Suivi surtout clinique | Suivi par cortisolémie répétée", "V Signes cushingoïdes : surdosage | Signes cushingoïdes : sous-dosage")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("isur-b3-k1", "245-04", "mecanismes", "Insuffisance corticotrope : kaliémie", "unique", 2,
    "Insuffisance corticotrope : pourquoi la kaliémie est-elle normale ?",
    ["Aldostérone préservée"],
    ["Cortisol", "Potassium"],
    "Ions",
    "Insuffisance corticotrope : seule la sécrétion de cortisol est altérée ; l’aldostérone, régulée par le système rénine-angiotensine, est préservée : pas d’hyperkaliémie ni de déshydratation extracellulaire marquée ; hyponatrémie par sécrétion inappropriée d’ADH liée au déficit en cortisol (la carence en cortisol lève le frein sur l’ADH) ; cause la plus fréquente : arrêt d’une corticothérapie prolongée (> 3 semaines à dose supraphysiologique).",
    CEEDMM, saisie=unique("+Aldostérone préservée", "Excès de mélatonine", "Perte digestive de potassium", "Hypersécrétion de catécholamines")))
C(Carte("isur-b3-cort1", "245-04", "seuils", "Corticothérapie : risque d’insuffisance", "unique", 2,
    "Corticothérapie exposant à une insuffisance corticotrope à l’arrêt : durée ?",
    ["Plus de 3 semaines"],
    ["Corticoïdes", "Arrêt"],
    "Durée",
    "Risque d’insuffisance corticotrope après une corticothérapie de plus de 3 semaines à dose supraphysiologique (> 5-7,5 mg/j d’équivalent prednisone) ; décroissance progressive et test au Synacthène si besoin.",
    SFE, saisie=unique("+Plus de 3 semaines", "Plus de 3 jours", "Plus de 2 ans continus", "Plus de 6 mois")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("isur-c3-cort1", "245-02", "biologie", "Insuffisance corticotrope : ionogramme", "unique", 2,
    "Insuffisance corticotrope : anomalie du ionogramme possible ?",
    ["Hyponatrémie"],
    ["Hypophyse", "Sodium"],
    "Anomalie",
    "Insuffisance surrénale primaire : déficit en cortisol et en aldostérone (régulée par le système rénine-angiotensine) : mélanodermie par excès d’ACTH, hypotension orthostatique marquée, hyperkaliémie, déshydratation ; insuffisance corticotrope : seule la sécrétion de cortisol est altérée : pas de mélanodermie, pas d’hyperkaliémie ni de déshydratation majeure, hyponatrémie possible par sécrétion inappropriée d’ADH.",
    CEEDMM, saisie=unique("+Hyponatrémie", "Hyperkaliémie", "Hypercalcémie majeure", "Hypernatrémie")))
C(Carte("isur-c3-pyl1", "245-23", "biologie", "HCS vs sténose du pylore", "match", 3,
    "Nourrisson qui vomit : ionogramme et diagnostic : appariez.",
    ["Appariement"],
    ["Nourrisson", "Vomissements"],
    "Ionogramme",
    "Insuffisance surrénale primaire de l’enfant : hyperplasie congénitale des surrénales (déficit en 21-hydroxylase, dépistage néonatal par 17-OHP), avec perte de sel, hypertrophie clitoridienne chez la fille (chez le garçon pas d’ambiguïté, d’où un diagnostic plus tardif sans dépistage) ; les vomissements avec hyperkaliémie distinguent ce tableau d’une sténose du pylore (alcalose hypokaliémique hypochlorémique).",
    PED, saisie=appariement(("Hyperkaliémie, hyponatrémie", "Hyperplasie congénitale des surrénales"), ("Alcalose hypokaliémique hypochlorémique", "Sténose du pylore"), ("Natrémie et kaliémie normales", "Reflux gastro-œsophagien"))))
C(Carte("isur-c3-ca1", "245-03", "biologie", "Insuffisance surrénale : biologie", "multiple", 3,
    "Maladie d’Addison : quelles anomalies biologiques ?",
    ["Rénine élevée", "Hypercalcémie modérée", "Éosinophilie"],
    ["Surrénale", "Ionogramme"],
    "Anomalies",
    "Insuffisance surrénale primaire : le déficit en aldostérone entraîne perte de sel (hyponatrémie, déshydratation extracellulaire, insuffisance rénale fonctionnelle), hyperkaliémie, rénine élevée ; déficit en cortisol : hypoglycémie, éosinophilie, hypercalcémie modérée ; troubles digestifs, mélanodermie, asthénie.",
    CEEDMM, saisie=multiple("+Rénine élevée", "+Hypercalcémie modérée", "+Éosinophilie", "Hypokaliémie", "Hypernatrémie")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("isur-d3-ttt1", "245-15", "prises-en-charge", "ISA : traitement", "multiple", 2,
    "Insuffisance surrénale aiguë : traitement initial ?",
    ["Hydrocortisone 100 mg IV", "Sérum salé isotonique", "Traitement du facteur déclenchant"],
    ["Surrénale", "Urgence"],
    "Traitement",
    "Insuffisance surrénale aiguë : urgence vitale, traiter avant confirmation (prélever cortisol et ACTH sans attendre) : hydrocortisone 100 mg IV ou IM puis 200 mg/24 h, remplissage par sérum salé isotonique puis glucosé (hypoglycémie), traitement du facteur déclenchant, pas de minéralocorticoïde initial tant que l’hydrocortisone est à forte dose ; surveillance (kaliémie, glycémie, hémodynamique).",
    CEEDMM, saisie=multiple("+Hydrocortisone 100 mg IV", "+Sérum salé isotonique", "+Traitement du facteur déclenchant", "Restriction hydrique", "Insuline IV")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("isur-e3-cort1", "245-10", "etiologies", "Insuffisance corticotrope : causes", "match", 2,
    "Contexte et cause d’insuffisance corticotrope : appariez.",
    ["Appariement"],
    ["Hypophyse", "Cortisol"],
    "Causes",
    "Insuffisance corticotrope : cause la plus fréquente : arrêt d’une corticothérapie prolongée ; autres : tumeur hypophysaire (adénome, craniopharyngiome), apoplexie hypophysaire (céphalée brutale, troubles visuels), syndrome de Sheehan (hémorragie du post-partum), hypophysite (immunothérapies anti-CTLA-4), radiothérapie, infiltration (sarcoïdose).",
    CEEDMM, saisie=appariement(("Hémorragie de la délivrance", "Syndrome de Sheehan"), ("Céphalée brutale sur adénome", "Apoplexie hypophysaire"), ("Traitement par anti-CTLA-4", "Hypophysite"))))
C(Carte("isur-e3-prev1", "245-20", "prises-en-charge", "Insuffisance surrénale : carte", "multiple", 2,
    "Insuffisance surrénale traitée : outils de prévention de la crise ?",
    ["Carte d’insuffisant surrénalien", "Hydrocortisone injectable au domicile", "Dose augmentée en cas de fièvre"],
    ["Surrénale", "Éducation"],
    "Prévention",
    "Prévention de l’insuffisance surrénale aiguë : éducation (doubler ou tripler la dose d’hydrocortisone si fièvre ou stress), carte d’insuffisant surrénalien, kit d’hydrocortisone injectable (100 mg IM/SC) en cas de vomissements, adaptation péri-opératoire, ne jamais arrêter brutalement le traitement.",
    CEEDMM, saisie=multiple("+Carte d’insuffisant surrénalien", "+Hydrocortisone injectable au domicile", "+Dose augmentée en cas de fièvre", "Régime sans sel", "Arrêt du traitement en cas de vomissements")))
C(Carte("isur-e3-dec1", "245-18", "etiologies", "Insuffisance surrénale : interactions", "multiple", 3,
    "Insuffisance surrénale traitée : médicaments favorisant une décompensation ?",
    ["Rifampicine", "Carbamazépine", "Lévothyroxine débutée avant hydrocortisone"],
    ["Surrénale", "Médicament"],
    "Médicaments",
    "Causes de décompensation d’une insuffisance surrénale traitée : infection, gastro-entérite et vomissements, chirurgie, traumatisme, déshydratation, arrêt du traitement, inducteurs enzymatiques (rifampicine, phénytoïne, carbamazépine) accélérant le catabolisme de l’hydrocortisone, initiation de lévothyroxine avant hydrocortisone.",
    CEEDMM, saisie=multiple("+Rifampicine", "+Carbamazépine", "+Lévothyroxine débutée seule", "Paracétamol", "Amoxicilline")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("isur-g3-urg1", "245-04", "prises-en-charge", "Insuffisance surrénale aiguë : traitement", "multiple", 2,
    "Insuffisance surrénale aiguë : traitement immédiat ?",
    ["Hydrocortisone 100 mg IV", "Sérum salé isotonique", "Apport glucosé"],
    ["Surrénale", "Urgence"],
    "Traitement",
    "Insuffisance surrénale aiguë : urgence vitale : hydrocortisone 100 mg IV immédiatement puis 200 mg/24 h, remplissage par sérum salé isotonique et apport glucosé, traitement du facteur déclenchant, sans attendre les résultats (prélever cortisol et ACTH avant) ; prévention : éducation, carte, majoration des doses en cas de stress.",
    SFE, saisie=multiple("+Hydrocortisone 100 mg IV", "+Sérum salé isotonique", "+Apport glucosé", "Attendre le dosage du cortisol", "Restriction hydrique")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("isur-i3-type1", "245-02", "signes", "Insuffisance surrénale : périphérique ou centrale", "match", 3,
    "Mélanodermie ou pâleur : relier chaque signe au niveau de l’atteinte",
    ["Appariement"],
    ["Cortisol", "Hormones"],
    "Types",
    "Insuffisance surrénale primaire (périphérique) : déficit en cortisol et en aldostérone (régulée par le système rénine-angiotensine) : mélanodermie par excès d’ACTH et de peptides apparentés, hyperkaliémie, déshydratation, hypotension orthostatique marquée ; insuffisance corticotrope (centrale) : seule la sécrétion de cortisol est altérée, pas de mélanodermie (pâleur), pas d’hyperkaliémie ni de déshydratation majeure, hyponatrémie possible par sécrétion inappropriée d’ADH.",
    CEEDMM, saisie=appariement(("Mélanodermie", "Insuffisance surrénale primaire"), ("Hyperkaliémie", "Déficit en aldostérone"), ("Pâleur sans hyperkaliémie", "Insuffisance corticotrope"))))
C(Carte("isur-i3-enf1", "245-23", "signes", "Insuffisance surrénale de l’enfant", "match", 3,
    "Associer chaque tableau néonatal à son diagnostic",
    ["Appariement"],
    ["Nouveau-né", "Vomissements"],
    "Enfant",
    "Insuffisance surrénale primaire de l’enfant : hyperplasie congénitale des surrénales (déficit en 21-hydroxylase) : dépistage néonatal par 17-OHP, virilisation chez la fille (hypertrophie clitoridienne, fusion des bourrelets), perte de sel avec vomissements et hyperkaliémie (à distinguer d’une sténose du pylore : alcalose hypokaliémique hypochlorémique) ; chez l’enfant plus grand : diagnostic plus tardif sans dépistage.",
    PED, saisie=appariement(("Vomissements avec hyperkaliémie", "Perte de sel surrénalienne"), ("Vomissements avec alcalose hypokaliémique", "Sténose du pylore"), ("Hypertrophie clitoridienne", "Déficit en 21-hydroxylase"))))
C(Carte("isur-ov2-iono", "245-16", "biologie", "Insuffisance surrénale : ionogramme", "unique", 3,
    "Asthénie, hypotension, natrémie 128 et kaliémie 5,8 mmol/L : diagnostic à évoquer ?",
    ["Insuffisance surrénale primaire"],
    ["Cortisol", "Aldostérone"],
    "Ionogramme",
    "Insuffisance surrénale primaire : asthénie, amaigrissement, hypotension, troubles digestifs, mélanodermie ; hyponatrémie et hyperkaliémie (déficit en aldostérone) ; l’insuffisance corticotrope (secondaire) ne donne ni hyperkaliémie ni mélanodermie car l’aldostérone est préservée ; la sécrétion inappropriée d’ADH ne donne ni hypotension ni hyperkaliémie.",
    CEEDMM, saisie=unique("+Insuffisance surrénale primaire", "Insuffisance corticotrope", "Sécrétion inappropriée d’ADH", "Hypothyroïdie")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("isur-j3-ip1", "245-03", "signes", "Insuffisance surrénale primaire : signes", "match", 3,
    "Associer chaque signe à son mécanisme",
    ["Appariement"],
    ["Surrénale", "Hormones"],
    "Mécanismes",
    "Insuffisance surrénale primaire : déficit en cortisol (asthénie physique, amaigrissement, hypoglycémie, troubles digestifs), déficit en aldostérone (perte de sel, déshydratation extracellulaire, hypotension artérielle orthostatique, hyponatrémie, hyperkaliémie), mélanodermie et taches ardoisées des muqueuses par excès d’ACTH.",
    CEEDMM, saisie=appariement(("Taches ardoisées des muqueuses", "Excès d’ACTH"), ("Hyperkaliémie", "Déficit en aldostérone"), ("Hypoglycémie", "Déficit en cortisol"))))

# --- couverture 2026-12 (vague 44) ---
C(Carte("isur-l3-ico1", "245-04", "biologie", "Insuffisance corticotrope", "truefalse", 2,
    "Insuffisance corticotrope : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cortisol", "Hypophyse"],
    "Corticotrope",
    "Insuffisance corticotrope (origine hypophysaire, ou après corticothérapie de plus de 3 semaines à dose supraphysiologique > 5-7,5 mg/j d’équivalent prednisone) : seule la sécrétion de cortisol est altérée, l’aldostérone étant régulée par le système rénine-angiotensine : pas d’hyperkaliémie ni de déshydratation extracellulaire marquée, pas de mélanodermie (pâleur) ; hyponatrémie par sécrétion inappropriée d’ADH (la carence en cortisol lève le frein sur l’ADH) ; rechercher les autres déficits antéhypophysaires.",
    CEEDMM, saisie=vrai_faux("V Aldostérone préservée | Aldostérone effondrée", "V Hyponatrémie par excès d’ADH | Hyponatrémie par perte de sel rénale", "F Hyperkaliémie marquée | Kaliémie normale")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("isur-n3-cli1", "245-16", "signes", "Insuffisance surrénale : signes", "multiple", 2,
    "Insuffisance surrénale lente primaire : signes cliniques et biologiques ?",
    ["Mélanodermie", "Hyperkaliémie", "Hyponatrémie", "Hypotension artérielle"],
    ["Surrénale", "Cortisol"],
    "Signes",
    "Insuffisance surrénale lente primaire : asthénie, amaigrissement, hypotension, troubles digestifs, mélanodermie (traduit l’excès d’ACTH et oriente vers une cause primaire) ; biologie : hyponatrémie, hyperkaliémie (déficit minéralocorticoïde), insuffisance rénale fonctionnelle par déshydratation extracellulaire, hypoglycémie, éosinophilie.",
    CEEDMM, saisie=multiple("+Mélanodermie", "+Hyperkaliémie", "+Hyponatrémie", "+Hypotension artérielle", "Hypernatrémie", "Hypertension artérielle")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("isur-o3-cort1", "245-04", "biologie", "Insuffisance corticotrope", "truefalse", 2,
    "Insuffisance corticotrope : cortisol, ACTH et différences avec l’Addison, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Hypophyse", "Cortisol"],
    "Corticotrope",
    "Insuffisance corticotrope : cause la plus fréquente = arrêt d’une corticothérapie de plus de 3 semaines à dose supraphysiologique (> 5-7,5 mg/j d’équivalent prednisone) ; seule la sécrétion de cortisol est altérée, l’aldostérone étant régulée par le système rénine-angiotensine : pas d’hyperkaliémie ni de mélanodermie ; hyponatrémie par sécrétion inappropriée d’ADH liée au déficit en cortisol (la carence en cortisol lève le frein sur l’ADH), hypoglycémie ; on recherche les autres déficits antéhypophysaires.",
    SFE, saisie=vrai_faux("V Pas d’hyperkaliémie | Hyperkaliémie habituelle", "V Hyponatrémie par excès d’ADH | Hyponatrémie par perte rénale de sel", "F Mélanodermie présente | Pâleur cutanée")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("isur-ov2-gly1", "245-04", "biologie", "Insuffisance corticotrope : glycémie", "unique", 2,
    "Insuffisance corticotrope : anomalie glycémique attendue ?",
    ["Hypoglycémie"],
    ["Cortisol", "Jeûne"],
    "Métabolisme",
    "Insuffisance corticotrope : asthénie, hypotension, hypoglycémie (le cortisol est hyperglycémiant), hyponatrémie de dilution (levée du frein sur l’ADH) ; kaliémie normale car l’aldostérone, régulée par le système rénine-angiotensine, est préservée ; pas de mélanodermie.",
    SFE, saisie=unique("+Hypoglycémie", "Hyperglycémie à jeun", "Glycémie normale", "Hyperglycémie post-prandiale")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("isur-r3-mel1", "245-04", "signes", "Insuffisance corticotrope : peau", "unique", 2,
    "Insuffisance corticotrope : signe cutané absent, contrairement à l’insuffisance surrénale primaire ?",
    ["Mélanodermie"],
    ["Cortisol", "Peau"],
    "Différence",
    "Insuffisance corticotrope (après corticothérapie de plus de 3 semaines à dose supraphysiologique > 5-7,5 mg/j d’équivalent prednisone, ou atteinte hypophysaire) : pas de mélanodermie (ACTH basse, au contraire pâleur), pas d’hyperkaliémie (l’aldostérone étant régulée par le système rénine-angiotensine), hyponatrémie possible car la carence en cortisol lève le frein sur l’ADH.",
    CEEDMM, saisie=unique("+Mélanodermie", "Pâleur cutanée", "Vitiligo", "Purpura")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("isur-ov1-vit", "245-03", "maladies", "Addison auto-immune : dermatose associée", "unique", 3,
    "Insuffisance surrénale primaire auto-immune : dermatose auto-immune parfois associée ?",
    ["Vitiligo"],
    ["Achromie", "Polyendocrinopathie"],
    "Auto-immunité",
    "Insuffisance surrénale primaire auto-immune : mélanodermie (excès d’ACTH) parfois associée à un vitiligo (macules achromiques) ; rechercher les autres atteintes des polyendocrinopathies auto-immunes (thyroïdite, diabète de type 1, insuffisance ovarienne, maladie de Biermer, maladie cœliaque).",
    SFE, saisie=unique("+Vitiligo", "Psoriasis", "Lichen plan", "Pemphigus vulgaire")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-245-01", "245-07", "biologie", "Insuffisance surrénale", "unique", 5,
    "Synacthène : pic de cortisol écartant l’insuffisance surrénale ?",
    ["> 500 nmol/L"],
    ["250 µg", "T30 ou T60"],
    "Seuil",
    "Pic > 500-550 nmol/L (18-20 µg/dL) selon le dosage : réponse normale.",
    ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001"), saisie=unique("+> 500 nmol/L", "> 50 nmol/L", "> 100 nmol/L", "> 5 000 nmol/L")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-245-02", "245-05", "complications", "Corticothérapie", "unique", 6,
    "Quelles formes locales de corticoïdes peuvent freiner la surrénale ?",
    ["Infiltrations et inhalés"],
    ["Voies locales", "Cortisol à 8 h"],
    "Complication",
    "Dermocorticoïdes puissants sur de grandes surfaces aussi.",
    ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001"), saisie=unique("+Infiltrations et inhalés", "Collyres occasionnels", "Aucun autre", "Bain de bouche unique")))
C(Carte("v70-245-03", "245-07", "signes", "Insuffisance corticotrope", "unique", 5,
    "Patient en insuffisance corticotrope et fièvre : que faire de l’hydrocortisone ?",
    ["Doubler ou tripler"],
    ["Carte de surcharge", "Éducation"],
    "Sémiologie",
    "En cas de vomissements : 100 mg en injection et appel du 15.",
    ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001"), saisie=unique("+Doubler ou tripler", "Arrêter", "Diviser par deux", "Remplacer par un AINS")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-245-04", "245-05", "biologie", "Insuffisance surrénale", "unique", 7,
    "Cortisol de 8 h : au-dessous de quel taux l’insuffisance est-elle certaine ?",
    ["< 138 nmol/L"],
    ["Soit 5 µg/dL", "Hors urgence"],
    "Seuil",
    "Entre les deux : Synacthène.",
    ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001"), saisie=unique("+< 138 nmol/L", "< 500 nmol/L", "< 800 nmol/L", "< 5 nmol/L")))
C(Carte("v70-245-05", "245-09", "mecanismes", "Insuffisance surrénale", "unique", 7,
    "Insuffisance corticotrope : pourquoi pas d’hyperkaliémie ?",
    ["Aldostérone conservée"],
    ["Système rénine intact", "Pas de fludrocortisone"],
    "Mécanisme",
    "Hyponatrémie par SIADH relatif.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 245 Insuffisance surrénale", "https://www.sfendocrino.org"), saisie=unique("+Aldostérone conservée", "Cortisol élevé", "Testostérone conservée", "ADH effondrée")))
C(Carte("v70-245-06", "245-12", "medicaments", "Insuffisance surrénale", "unique", 7,
    "Insuffisant surrénalien vomissant chez lui : quelle voie d’hydrocortisone ?",
    ["Sous-cutanée ou intramusculaire"],
    ["100 mg", "Trousse d’urgence"],
    "Traitement",
    "Puis appel du 15.",
    ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001"), saisie=unique("+Sous-cutanée ou intramusculaire", "Orale doublée", "Transdermique", "Sublinguale")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-245-07", "245-11", "medicaments", "Corticoïdes", "unique", 7,
    "Quel corticoïde n’a aucun effet minéralocorticoïde ?",
    ["Dexaméthasone"],
    ["Demi-vie longue", "Freinage du soir"],
    "Traitement",
    "Œdème cérébral, vomissements.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 245 Insuffisance surrénale", "https://www.sfendocrino.org"), saisie=unique("+Dexaméthasone", "Hydrocortisone", "Cortisone", "Prednisone")))
C(Carte("v70-245-08", "245-21", "prises-en-charge", "Insuffisance surrénale", "unique", 7,
    "Addisonien, chirurgie majeure : quelle dose d’hydrocortisone le jour J ?",
    ["100 mg puis 100-200 mg/24 h"],
    ["IV continue", "Retour progressif"],
    "Quantité",
    "Accouchement : idem.",
    ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001"), saisie=unique("+100 mg puis 100-200 mg/24 h", "10 mg", "1 g toutes les heures", "Aucune")))
C(Carte("v70-245-09", "245-24", "biologie", "Insuffisance surrénale", "unique", 7,
    "Dépistage néonatal : quel dosage détecte l’hyperplasie congénitale des surrénales ?",
    ["17-hydroxyprogestérone"],
    ["Buvard à 48-72 heures", "Hyponatrémie, hyperkaliémie à J10"],
    "Seuil",
    "Prématuré : faux positifs.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, insuffisance surrénale de l’enfant ; HAS PNDS hyperplasie congénitale des surrénales 2021", "https://www.has-sante.fr"), saisie=unique("+17-hydroxyprogestérone", "TSH", "Trypsine", "Cortisol salivaire")))
C(Carte("v70-245-10", "245-25", "etiologies", "Insuffisance surrénale", "unique", 7,
    "Nouveau-né macrosome, accouchement difficile, masse lombaire, ictère : quelle cause ?",
    ["Hémorragie surrénalienne"],
    ["Échographie", "Souvent unilatérale à droite"],
    "Étiologie",
    "Calcifications ensuite.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, insuffisance surrénale de l’enfant ; HAS PNDS hyperplasie congénitale des surrénales 2021", "https://www.has-sante.fr"), saisie=unique("+Hémorragie surrénalienne", "Hyperplasie congénitale", "Adénome", "Tuberculose")))
C(Carte("v71-245-01", "245-12", "medicaments", "Hydrocortisone substitutive", "unique", 6,
    "Insuffisance surrénale de l’adulte : quelle dose quotidienne d’hydrocortisone ?",
    ["15 à 25 mg"],
    ["Deux ou trois prises", "Plus forte le matin"],
    "Dose",
    "15 à 25 mg par jour en 2 à 3 prises, la plus forte au lever ; ajouter la fludrocortisone dans la forme primitive.",
    ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001"), saisie=unique("+15 à 25 mg", "100 à 200 mg", "1 à 2 mg", "60 à 80 mg")))
C(Carte("v71-245-02", "245-25", "mecanismes", "Hérédité du bloc", "unique", 5,
    "Deux parents sains, fille au bloc en 21-hydroxylase : quelle hérédité ?",
    ["Autosomique récessive"],
    ["Risque de 25 %", "Dépistage néonatal"],
    "Hérédité",
    "Une personne sur cinquante environ porte la mutation sans le savoir.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, insuffisance surrénale de l’enfant ; HAS PNDS hyperplasie congénitale des surrénales 2021", "https://www.has-sante.fr"), saisie=unique("+Autosomique récessive", "Autosomique dominante", "Liée à l’X", "Mitochondriale")))
C(Carte("v71-245-03", "245-25", "etiologies", "Naissance difficile", "unique", 7,
    "Masse du flanc et ictère après un accouchement traumatique : quel saignement ?",
    ["Hémorragie surrénalienne"],
    ["Gros bébé", "Échographie"],
    "Saignement",
    "L’échographie la distingue d’un neuroblastome : l’image régresse en quelques semaines.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, insuffisance surrénale de l’enfant ; HAS PNDS hyperplasie congénitale des surrénales 2021", "https://www.has-sante.fr"), saisie=unique("+Hémorragie surrénalienne", "Hémorragie du cordon", "Hématome sous-dural", "Hémorragie gastrique")))
C(Carte("v71-245-04", "245-12", "prises-en-charge", "Quand rien ne passe par la bouche", "unique", 1,
    "Insuffisant surrénalien qui vomit : comment s’administre l’hydrocortisone au domicile ?",
    ["Sous-cutanée ou intramusculaire"],
    ["100 mg", "Appel du 15"],
    "Voie",
    "L’entourage apprend ce geste.",
    ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001"), saisie=unique("+Sous-cutanée ou intramusculaire", "Suppositoire du soir", "Sublinguale", "Nébulisation")))
C(Carte("v71-245-05", "245-12", "medicaments", "Un minéralocorticoïde de trop", "unique", 2,
    "Que penser d’un minéralocorticoïde pendant les premières heures d’une crise surrénalienne ?",
    ["Inutile"],
    ["Effet minéralocorticoïde suffisant", "Reprise plus tard"],
    "Attitude",
    "À forte dose, l’hydrocortisone agit aussi sur le sodium.",
    ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001"), saisie=unique("+Inutile", "À doubler le premier jour", "À donner par voie veineuse", "À associer au potassium")))
C(Carte("v71-245-06", "245-07", "biologie", "Un test trop tôt", "unique", 3,
    "Synacthène normal deux semaines après une chirurgie hypophysaire : que craindre ?",
    ["Faux négatif possible"],
    ["Surrénales pas encore atrophiées", "Six semaines"],
    "Interprétation",
    "Les surrénales répondent encore pendant quelques semaines.",
    ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001"), saisie=unique("+Faux négatif possible", "Hypercorticisme débutant", "Allergie retardée", "Surdosage")))
C(Carte("v71-245-07", "245-07", "medicaments", "Une grippe chez l’opéré de l’hypophyse", "unique", 1,
    "Insuffisance corticotrope et 39 °C : comment adapter l’hydrocortisone ?",
    ["Doubler ou tripler"],
    ["Règle des jours de maladie", "Carte de patient"],
    "Adaptation",
    "La dose habituelle est reprise après guérison.",
    ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001"), saisie=unique("+Doubler ou tripler", "Garder la dose habituelle", "Arrêter trois jours", "Diviser par deux")))
C(Carte("v71-245-08", "245-09", "etiologies", "Le traitement crée le manque", "unique", 2,
    "Macroadénome traité : quels gestes peuvent détruire la sécrétion d’ACTH ?",
    ["Chirurgie ou radiothérapie"],
    ["Délai de plusieurs années possible", "Hydrocortisone à vie"],
    "Causes",
    "Après les rayons, le manque apparaît des années plus tard.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 245 Insuffisance surrénale", "https://www.sfendocrino.org"), saisie=unique("+Chirurgie ou radiothérapie", "Cabergoline ou iode", "Statine ou metformine", "Repos ou régime")))
C(Carte("v71-245-09", "245-09", "mecanismes", "Le potassium reste normal", "unique", 2,
    "Manque d’ACTH : pourquoi le potassium reste-t-il normal ?",
    ["Aldostérone conservée"],
    ["Commandée par la rénine", "Pas de mélanodermie"],
    "Mécanisme",
    "Elle dépend surtout de la rénine.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 245 Insuffisance surrénale", "https://www.sfendocrino.org"), saisie=unique("+Aldostérone conservée", "Rein détruit", "Insuline effondrée", "Cortisol élevé")))
C(Carte("v71-245-10", "245-09", "mecanismes", "La surrénale endormie", "unique", 1,
    "Prednisone six mois : quel risque hormonal explique la baisse par paliers ?",
    ["Axe corticotrope freiné"],
    ["Insuffisance surrénale", "Test au Synacthène"],
    "Raison",
    "Un test au Synacthène peut vérifier la reprise.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 245 Insuffisance surrénale", "https://www.sfendocrino.org"), saisie=unique("+Axe corticotrope freiné", "Thyroïde bloquée", "Pancréas épuisé", "Ovaires stimulés")))
C(Carte("v71-245-11", "245-05", "biologie", "Stimuler pour savoir", "unique", 1,
    "Cortisol matinal à 300 nmol/L : par quel test explorer la réserve surrénale ?",
    ["Test au Synacthène"],
    ["ACTH de synthèse", "Dosage à 30 et 60 minutes"],
    "Test",
    "On dose le cortisol à trente et soixante minutes.",
    ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001"), saisie=unique("+Test au Synacthène", "Test au glucagon", "Freinage à la dexaméthasone", "Hyperglycémie provoquée")))
C(Carte("v71-245-12", "245-05", "etiologies", "Pas seulement les comprimés", "unique", 2,
    "Freinage surrénalien sans aucun corticoïde oral : quelles autres administrations incriminer ?",
    ["Infiltrations et inhalés"],
    ["Fluticasone à forte dose", "Dermocorticoïdes puissants"],
    "Formes",
    "Les dermocorticoïdes puissants sont aussi en cause.",
    ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001"), saisie=unique("+Infiltrations et inhalés", "Vaccins et sérums", "Collyres antibiotiques", "Pansements gras")))
C(Carte("v71-245-13", "245-05", "seuils", "La limite basse", "unique", 3,
    "Insuffisance surrénale affirmée d’emblée : quelle valeur du cortisol de 8 h ?",
    ["< 138 nmol/L"],
    ["Soit 5 µg/dL", "Pas de test dynamique alors"],
    "Valeur",
    "Elle correspond à cinq microgrammes par décilitre.",
    ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001"), saisie=unique("+< 138 nmol/L", "> 500 nmol/L", "< 400 nmol/L", "> 800 nmol/L")))
C(Carte("v71-245-14", "245-04", "etiologies", "Un axe endormi", "unique", 1,
    "Taux de cortisol et d’ACTH bas ensemble : quelle est la première explication ?",
    ["Arrêt d’une corticothérapie prolongée"],
    ["Freinage hypophysaire", "Hydrocortisone substitutive"],
    "Cause",
    "L’hypophyse met des mois à se réveiller.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 245 Insuffisance surrénale", "https://www.sfendocrino.org"), saisie=unique("+Arrêt d’une corticothérapie prolongée", "Tuberculose des surrénales", "Maladie d’Addison", "Métastases surrénaliennes")))
C(Carte("v71-245-15", "245-04", "mecanismes", "Une dilution sans perte de sel", "unique", 3,
    "Natrémie à 126 dans un déficit en ACTH, aldostérone conservée : quel mécanisme ?",
    ["Sécrétion inappropriée d’ADH"],
    ["Kaliémie normale", "Corrigée par l’hydrocortisone"],
    "Mécanisme",
    "Le cortisol freine normalement cette hormone.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 245 Insuffisance surrénale", "https://www.sfendocrino.org"), saisie=unique("+Sécrétion inappropriée d’ADH", "Perte de sel urinaire", "Excès d’aldostérone", "Polydipsie")))
C(Carte("v71-245-16", "245-04", "seuils", "Trois semaines, pas moins", "unique", 1,
    "Prednisone : à partir de quelle durée l’axe corticotrope risque-t-il d’être freiné ?",
    ["Plus de 3 semaines"],
    ["Dose supérieure à 5 mg par jour", "Décroissance progressive"],
    "Durée",
    "En deçà, l’arrêt peut être immédiat.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 245 Insuffisance surrénale", "https://www.sfendocrino.org"), saisie=unique("+Plus de 3 semaines", "Plus de 2 jours", "Plus de 6 mois", "Plus de 2 ans")))
C(Carte("v71-245-17", "245-04", "biologie", "Un sucre qui manque", "unique", 1,
    "Cortisol effondré, patient à jeun : vers quelle valeur la glycémie dérive-t-elle ?",
    ["Hypoglycémie"],
    ["Néoglucogenèse réduite", "Plus marquée chez l’enfant"],
    "Anomalie",
    "Elle est plus marquée chez l’enfant.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 245 Insuffisance surrénale", "https://www.sfendocrino.org"), saisie=unique("+Hypoglycémie", "Hyperglycémie", "Glycosurie rénale", "Acidocétose")))
C(Carte("v71-245-18", "245-01", "mecanismes", "Une hormone épargnée", "unique", 2,
    "Panhypopituitarisme, kaliémie normale : pourquoi l’aldostérone reste-t-elle sécrétée ?",
    ["Régulation par la rénine-angiotensine"],
    ["ACTH accessoire pour la zone glomérulée", "Pas de mélanodermie"],
    "Explication",
    "L’ACTH n’a qu’un rôle accessoire sur la zone glomérulée.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 245 Insuffisance surrénale", "https://www.sfendocrino.org"), saisie=unique("+Régulation par la rénine-angiotensine", "Stockage dans le foie", "Sécrétion par l’hypophyse postérieure", "Demi-vie très longue")))
C(Carte("v71-245-19", "245-11", "medicaments", "Pas un gramme de sel", "unique", 2,
    "Œdème cérébral tumoral : quel corticoïde puissant choisir car il ne retient pas le sel ?",
    ["Dexaméthasone"],
    ["Vingt-cinq fois l’hydrocortisone", "Action longue"],
    "Corticoïde",
    "Son action dure plus de 36 heures.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 245 Insuffisance surrénale", "https://www.sfendocrino.org"), saisie=unique("+Dexaméthasone", "Hydrocortisone", "Fludrocortisone", "Prednisolone")))
C(Carte("v71-245-20", "245-11", "mecanismes", "Le corticoïde du sel", "unique", 2,
    "Insuffisance surrénale primaire : quel stéroïde remplace l’aldostérone ?",
    ["Fludrocortisone"],
    ["Pression artérielle debout", "Inutile si cause hypophysaire"],
    "Stéroïde",
    "Il est inutile si la cause est hypophysaire.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 245 Insuffisance surrénale", "https://www.sfendocrino.org"), saisie=unique("+Fludrocortisone", "Dexaméthasone", "Bétaméthasone", "Méthylprednisolone")))
C(Carte("v71-245-21", "245-02", "biologie", "Un ion reste sage", "unique", 2,
    "Addison ou déficit en ACTH : quelle différence sur l’ionogramme du second ?",
    ["Pas d’hyperkaliémie"],
    ["Système rénine intact", "Peau pâle"],
    "Différence",
    "La sécrétion d’aldostérone est conservée.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 245 Insuffisance surrénale", "https://www.sfendocrino.org"), saisie=unique("+Pas d’hyperkaliémie", "Pas d’hyponatrémie", "Hypernatrémie franche", "Hyperchlorémie")))
C(Carte("v71-245-22", "245-02", "biologie", "L’eau retenue par excès d’ADH", "unique", 3,
    "Déficit en cortisol d’origine hypophysaire : quel trouble du sodium ?",
    ["Hyponatrémie"],
    ["Clairance de l’eau diminuée", "Corrigé par l’hydrocortisone"],
    "Trouble",
    "L’hydrocortisone corrige rapidement ce trouble.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel, item 245 Insuffisance surrénale", "https://www.sfendocrino.org"), saisie=unique("+Hyponatrémie", "Hypernatrémie", "Natriurie nulle", "Aucun trouble possible")))
C(Carte("v71-245-23", "245-13", "prises-en-charge", "Fièvre : doubler", "unique", 1,
    "Maladie d’Addison : que faire du traitement en cas d’infection ?",
    ["Augmenter l’hydrocortisone"],
    ["Stress", "Deux à trois fois"],
    "Conduite",
    "En cas de vomissements, on passe à la voie injectable puis on consulte.",
    ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001"), saisie=unique("+Augmenter l’hydrocortisone", "Arrêter l’hydrocortisone", "Doubler la fludrocortisone seule", "Remplacer par un AINS")))
C(Carte("v71-245-24", "245-13", "prises-en-charge", "Une carte dans la poche", "unique", 1,
    "Maladie d’Addison : quel document porter toujours sur soi ?",
    ["Une carte d’insuffisant surrénalien"],
    ["Urgences", "Hydrocortisone injectable"],
    "Document",
    "Elle guide les secours si le patient ne peut pas parler.",
    ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001"), saisie=unique("+Une carte d’insuffisant surrénalien", "Un carnet de vaccination", "Une carte de groupe sanguin", "Un certificat d’aptitude")))
C(Carte("v71-245-25", "245-15", "prises-en-charge", "Ne pas guetter le laboratoire", "unique", 6,
    "Suspicion de crise surrénalienne, tubes partis au laboratoire : quelle conduite ?",
    ["Traiter sans attendre les résultats"],
    ["Cortisol et ACTH", "Hydrocortisone 100 mg"],
    "Conduite",
    "Le retard de traitement peut coûter la vie.",
    ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001"), saisie=unique("+Traiter sans attendre les résultats", "Traiter si le sodium baisse", "Refaire le test à J1", "Attendre l’avis d’un endocrinologue")))
C(Carte("v71-245-26", "245-21", "medicaments", "Un jour d’opération", "unique", 7,
    "Addisonien opéré d’une colectomie : quel schéma d’hydrocortisone IV ?",
    ["100 mg puis 100-200 mg/24 h"],
    ["À l’induction", "Continu ou fractionné"],
    "Schéma",
    "On revient à la dose habituelle en quelques jours.",
    ("SFE 2017 · Consensus sur l’insuffisance surrénale de l’adulte (Ann Endocrinol 2017)", "https://doi.org/10.1016/j.ando.2017.10.001"), saisie=unique("+100 mg puis 100-200 mg/24 h", "10 mg puis 5 mg/24 h", "20 mg sans relais", "1 g puis 2 g/24 h")))
C(Carte("v71-245-27", "245-24", "biologie", "Une goutte au talon", "unique", 7,
    "17-hydroxyprogestérone élevée au buvard du nouveau-né : quelle maladie confirmer ?",
    ["Hyperplasie congénitale des surrénales"],
    ["Déficit en 21-hydroxylase", "Perte de sel"],
    "Maladie",
    "Les prématurés donnent des faux positifs.",
    ("Collège national des pédiatres universitaires · Référentiel de pédiatrie, insuffisance surrénale de l’enfant ; HAS PNDS hyperplasie congénitale des surrénales 2021", "https://www.has-sante.fr"), saisie=unique("+Hyperplasie congénitale des surrénales", "Mucoviscidose", "Phénylcétonurie", "Hypothyroïdie congénitale")))
