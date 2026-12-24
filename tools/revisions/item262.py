"""Item 262 · Néphropathies interstitielles."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CUEN = ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr")

LOT = Lot(items=[262], theme={262: "nephro"}, icone={262: "kidney"}, etiquette={262: "Néphropathies interstitielles"})
C = LOT.cartes.append

C(Carte("nic-clinique", "262-01", "signes", "Présentation d’une NIC", "multi", 1,
    "Présentation clinique d’une néphropathie interstitielle chronique ?",
    ["IRC lente, sans HTA ni œdème initiaux"],
    ["Concentration urinaire", "Tension"],
    "Clinique",
    "Néphropathie interstitielle chronique (NIC) : insuffisance rénale chronique d’installation lente, longtemps asymptomatique, sans HTA ni œdème au début (HTA tardive, au stade d’insuffisance rénale avancée), avec polyurie et nycturie par défaut de concentration des urines, parfois syndrome de perte de sel. Contexte évocateur : uropathie, infections urinaires récidivantes, prise médicamenteuse prolongée (lithium, AINS), maladie métabolique.",
    CUEN, saisie=multiple("+Insuffisance rénale lentement progressive", "+Polyurie et nycturie", "+HTA absente ou tardive", "+Absence d’œdème", "Syndrome néphrotique franc", "Hématurie macroscopique récidivante")))
C(Carte("nic-vs-glom", "262-01", "signes", "Présentation d’une NIC", "sort", 2,
    "Néphropathie interstitielle ou glomérulaire ?",
    ["Protéinurie < 1 g/j : interstitielle"],
    ["Protéinurie", "Hématurie"],
    "Orientation",
    "NIC : protéinurie faible (< 1 g/24 h, tubulaire), leucocyturie aseptique, pas d’hématurie, pas d’HTA ni d’œdème au début, acidose tubulaire précoce, polyurie. Néphropathie glomérulaire : protéinurie abondante (souvent > 1 g/24 h, à prédominance d’albumine), hématurie (cylindres hématiques), HTA et œdèmes précoces.",
    CUEN, saisie=tri("Interstitielle", "Glomérulaire", a=["Protéinurie inférieure à 1 g/j", "Leucocyturie aseptique", "Acidose tubulaire précoce"], b=["Protéinurie riche en albumine", "Hématurie avec cylindres hématiques", "HTA et œdèmes précoces"])))
C(Carte("nic-biologie", "262-02", "biologie", "Signes biologiques de NIC", "multi", 2,
    "Signes biologiques évocateurs de NIC ?",
    ["Protéinurie tubulaire, leucocyturie aseptique, acidose"],
    ["Tubule", "Fanconi"],
    "Biologie",
    "Signes biologiques : protéinurie faible (< 1 g/24 h) de type tubulaire (protéines de bas poids moléculaire : β2-microglobuline, α1-microglobuline ; albumine < 50 %), leucocyturie sans germe, absence d’hématurie, acidose métabolique hyperchlorémique à trou anionique normal (acidose tubulaire), défaut de concentration (urines hypotoniques), parfois syndrome de Fanconi (glycosurie normoglycémique, phosphaturie avec hypophosphatémie, hypo-uricémie, amino-acidurie). Imagerie : reins de petite taille, souvent asymétriques, contours bosselés, calcifications.",
    CUEN, saisie=multiple("+Protéinurie de bas poids moléculaire", "+Leucocyturie aseptique", "+Acidose hyperchlorémique", "+Glycosurie normoglycémique", "Protéinurie à 6 g/24 h", "Cylindres hématiques")))
C(Carte("nic-mecanismes", "262-03", "mecanismes", "Mécanismes des NIC", "match", 2,
    "Associez chaque mécanisme de NIC à son exemple.",
    ["Obstruction → hypertrophie bénigne de prostate"],
    ["Toxique", "Reflux"],
    "Mécanismes",
    "Mécanismes : obstruction chronique des voies urinaires (hypertrophie prostatique, lithiase, tumeur), reflux vésico-urétéral (néphropathie de reflux avec cicatrices corticales), toxicité directe (médicaments, métaux lourds, plantes), dépôts métaboliques (calcium, urate, oxalate), maladies immunologiques (sarcoïdose, Sjögren), infiltration (myélome, lymphome), causes héréditaires (polykystose, néphronophtise). Toutes aboutissent à une fibrose interstitielle et une atrophie tubulaire.",
    CUEN, saisie=appariement(("Obstruction", "Hypertrophie bénigne de prostate"), ("Reflux vésico-urétéral", "Cicatrices corticales"), ("Toxicité médicamenteuse", "Lithium au long cours"), ("Dépôts métaboliques", "Néphrocalcinose"), ("Immunologique", "Syndrome de Gougerot-Sjögren"))))
C(Carte("nic-causes", "262-04", "etiologies", "Causes urologiques, médicamenteuses et métaboliques", "sort", 3,
    "Cause de NIC : médicamenteuse ou métabolique ?",
    ["Lithium : médicamenteuse"],
    ["Toxique", "Dépôt"],
    "Causes",
    "Causes urologiques : obstacle chronique, reflux vésico-urétéral, vessie neurologique. Médicamenteuses et toxiques : lithium (diabète insipide néphrogénique, NIC), anticalcineurines (ciclosporine, tacrolimus), AINS et analgésiques (nécrose papillaire), acide aristolochique (néphropathie aux herbes chinoises, des Balkans), plomb (saturnisme), cadmium. Métaboliques : hypercalcémie et néphrocalcinose, hyperuricémie (goutte), hypokaliémie chronique, oxalose. Autres : myélome, drépanocytose (nécrose papillaire), sarcoïdose.",
    CUEN, saisie=tri("Médicamenteuse ou toxique", "Métabolique", a=["Lithium", "Ciclosporine", "Acide aristolochique", "Plomb"], b=["Hypercalcémie chronique", "Hyperuricémie", "Hypokaliémie chronique", "Oxalose"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "nic-clinique": "edn-262-nycturie",
    "nic-biologie": "edn-262-leucocyturie",
    "nic-mecanismes": "edn-262-obstacle",
    "nic-causes": "edn-262-lithium"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("nic-v-bio", "262-02", "biologie", "Biologie de la NIC", "truefalse", 5,
    "Néphropathie interstitielle chronique : vrai ou faux ?",
    ["Protéinurie faible, leucocyturie aseptique"],
    ["Tubule", "Urines", "Acidose"],
    "Profil tubulaire",
    "NIC : protéinurie de faible débit (< 1 g/j) de type tubulaire, leucocyturie aseptique, absence d’hématurie et d’œdème, HTA tardive, acidose tubulaire, défaut de concentration (polyurie). Insuffisance rénale lentement progressive, reins de taille réduite et contours bosselés selon la cause.",
    CUEN, saisie=vrai_faux("V La protéinurie est en général inférieure à 1 g/j | La protéinurie est en général supérieure à 3 g/j",
                           "V La leucocyturie est aseptique | La leucocyturie s’accompagne d’une uroculture positive",
                           "V Une acidose tubulaire peut s’observer | Une alcalose métabolique est caractéristique")))
C(Carte("nic-v-meca", "262-03", "etiologies", "Mécanismes de NIC", "single", 6,
    "NIC chez un patient traité au long cours par lithium : mécanisme ?",
    ["Toxicité médicamenteuse"],
    ["Psychiatrie", "Diabète insipide", "Tubule"],
    "Iatrogène",
    "Principaux mécanismes de NIC : obstruction (uropathie, reflux), toxique ou médicamenteux (lithium, anticalcineurines, analgésiques), métabolique (hypercalcémie, hyperuricémie, hypokaliémie), immunologique (sarcoïdose, Sjögren), infectieux, génétique. Le lithium donne aussi un diabète insipide néphrogénique.",
    CUEN, saisie=unique("+Toxicité médicamenteuse", "Obstruction des voies urinaires", "Maladie immunologique systémique", "Infection urinaire chronique")))
C(Carte("nic-w-prot", "262-02", "biologie", "Biologie de la NIC", "single", 6,
    "Protéinurie d’une NIC : caractéristiques habituelles ?",
    ["Faible, de bas poids moléculaire"],
    ["< 1 g/j", "Tubulaire", "Sans albumine"],
    "Atteinte tubulaire",
    "NIC : protéinurie < 1 g/j de type tubulaire (bas poids moléculaire, β2-microglobuline), leucocyturie aseptique, sans hématurie, défaut de concentration et acidose tubulaire.",
    CUEN, saisie=unique("+Faible, de bas poids moléculaire", "Néphrotique, faite d’albumine", "Absente", "Abondante et hématurique")))
C(Carte("nic-w-leuco", "262-02", "biologie", "Biologie de la NIC", "single", 6,
    "NIC : anomalie du sédiment urinaire typique ?",
    ["Leucocyturie aseptique"],
    ["ECBU stérile", "Sédiment", "Inflammation interstitielle"],
    "Urine sans germe",
    "Leucocyturie aseptique (sans bactériurie), sans hématurie ni cylindres hématiques, protéinurie tubulaire faible : profil d’atteinte tubulo-interstitielle.",
    CUEN, saisie=unique("+Leucocyturie aseptique", "Cylindres hématiques", "Hématurie macroscopique", "Protéinurie néphrotique avec albuminurie")))
C(Carte("nic-w-reflux", "262-03", "etiologies", "Mécanismes de NIC", "single", 6,
    "Infections urinaires répétées de l’enfance, cicatrices corticales : mécanisme de NIC ?",
    ["Reflux vésico-urétéral"],
    ["Pyélonéphrites", "Cicatrices", "Uropathie"],
    "Cause urologique",
    "NIC urologiques : reflux vésico-urétéral (pyélonéphrite chronique), obstacle chronique (lithiase, hypertrophie prostatique, vessie neurologique). Cicatrices corticales à l’imagerie.",
    CUEN, saisie=unique("+Reflux vésico-urétéral", "Toxicité chronique du lithium", "Hyperuricémie", "Néphropathie aux analgésiques combinés")))
C(Carte("nic-w-polyu", "262-01", "signes", "Clinique de la NIC", "single", 6,
    "NIC : symptôme lié au trouble de concentration des urines ?",
    ["Polyurie"],
    ["Nycturie", "Soif", "Tubule"],
    "Atteinte tubulaire distale",
    "NIC : insuffisance rénale lentement progressive, HTA tardive, absence d’œdèmes, polyurie-polydipsie (défaut de concentration), parfois perte de sel.",
    CUEN, saisie=unique("+Polyurie", "Œdèmes des membres inférieurs", "Hématurie macroscopique", "Oligurie avec prise de poids rapide")))
C(Carte("nic-w-hta", "262-01", "signes", "Clinique de la NIC", "single", 6,
    "NIC : particularité de l’hypertension artérielle ?",
    ["Tardive"],
    ["Évolution", "Absence d’œdèmes", "Perte de sel"],
    "Chronologie",
    "Dans les NIC, l’HTA est tardive et inconstante, souvent absente aux stades précoces (perte de sel). Elle est précoce dans les néphropathies glomérulaires et vasculaires.",
    CUEN, saisie=unique("+Tardive", "Précoce et sévère", "Maligne d’emblée", "Présente dès le diagnostic avec œdèmes")))
C(Carte("nic-w-cause", "262-04", "etiologies", "Causes de NIC", "single", 6,
    "Cause métabolique de néphropathie interstitielle chronique ?",
    ["Hypercalcémie chronique"],
    ["Néphrocalcinose", "Métabolisme", "Calcium"],
    "Désordre métabolique",
    "NIC métaboliques : hypercalcémie (néphrocalcinose), hyperuricémie, hypokaliémie chronique, oxalose. Médicamenteuses : lithium, anticalcineurines, analgésiques. Urologiques : reflux, obstacle.",
    CUEN, saisie=unique("+Hypercalcémie chronique", "Lithium", "Ciclosporine", "Reflux vésico-urétéral")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("nic-z-me1", "262-03", "etiologies", "Mécanismes de NIC", "multi", 5,
    "Principaux mécanismes de néphropathie interstitielle chronique ?",
    ["Obstruction chronique des voies urinaires", "Toxicité médicamenteuse", "Intoxication aux métaux lourds"],
    ["Uretère", "Lithium", "Plomb"],
    "Mécanismes",
    "Mécanismes : obstruction chronique des voies urinaires, reflux vésico-urétéral, infections, médicaments (lithium, analgésiques), métaux lourds (plomb), causes métaboliques et héréditaires ; toutes aboutissent à une fibrose interstitielle et une atrophie tubulaire.",
    CUEN, saisie=multiple("+Obstruction chronique des voies urinaires", "+Toxicité médicamenteuse", "+Intoxication aux métaux lourds", "Glomérulonéphrite à dépôts d’IgA", "Sténose de l’artère rénale")))
C(Carte("nic-z-me2", "262-03", "medicaments", "Lithium et rein", "truefalse", 5,
    "Lithium au long cours et rein : vrai ou faux ?",
    ["Vrai"],
    ["Urines", "Interstitium", "ADH"],
    "Iatrogénie",
    "Le lithium donne une néphropathie interstitielle chronique et un diabète insipide néphrogénique (résistance à l’ADH, polyurie).",
    CUEN, saisie=vrai_faux("V Il peut donner une NIC | Il protège de la NIC",
                           "V Il donne un diabète insipide néphrogénique | Il donne un diabète insipide central",
                           "V Il peut provoquer une polyurie | Il provoque une oligurie chronique")))
C(Carte("nic-z-me3", "262-03", "mecanismes", "Lésions finales", "single", 5,
    "Néphropathie interstitielle chronique : lésion histologique commune aux causes ?",
    ["Fibrose interstitielle"],
    ["Cicatrice", "Tubules", "Interstitium"],
    "Histologie",
    "Quel que soit le mécanisme, les NIC aboutissent à une fibrose interstitielle avec atrophie tubulaire.",
    CUEN, saisie=unique("+Fibrose interstitielle", "Prolifération mésangiale", "Croissants extracapillaires", "Dépôts sous-épithéliaux")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("nic-j-cl1", "262-01", "signes", "NIC : infections", "multi", 5,
    "Néphropathie interstitielle chronique : éléments évocateurs ?",
    ["Nycturie", "Protéinurie < 1 g/j", "Leucocyturie aseptique"],
    ["Tubules", "Concentration", "Interstitium"],
    "Clinique",
    "NIC : insuffisance rénale chronique lente, HTA tardive, sans œdème initial, polyurie et nycturie par défaut de concentration des urines, protéinurie < 1 g/j de type tubulaire, leucocyturie aseptique, infections urinaires récidivantes si uropathie, acidose tubulaire.",
    CUEN, saisie=multiple("+Nycturie", "+Protéinurie < 1 g/j", "+Leucocyturie aseptique", "Œdèmes précoces", "Syndrome néphrotique")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("nic-h-bio1", "262-02", "biologie", "NIC : acidose", "single", 5,
    "Néphropathie interstitielle chronique : trouble acido-basique typique ?",
    ["Acidose hyperchlorémique"],
    ["Tubule", "Trou anionique"],
    "Biologie",
    "NIC : insuffisance rénale lentement progressive, protéinurie faible (< 1 g/j) de bas poids moléculaire, leucocyturie aseptique, acidose métabolique hyperchlorémique à trou anionique normal précoce, défaut de concentration des urines.",
    CUEN, saisie=unique("+Acidose hyperchlorémique", "Alcalose métabolique", "Acidose lactique de type A", "Acidocétose diabétique sévère")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("nic-m-cau1", "262-04", "etiologies", "Causes de néphropathie interstitielle chronique", "match", 5,
    "Associer cause et type de NIC",
    ["Associer"],
    ["Interstitium", "Tubule"],
    "Causes",
    "Urologiques : reflux vésico-urétéral, obstacle, vessie neurologique ; médicamenteuses et toxiques : lithium (diabète insipide néphrogénique), AINS ou analgésiques (nécrose papillaire), néphropathie aux herbes chinoises (acide aristolochique), plomb ; métaboliques : hypercalcémie, hyperuricémie, hypokaliémie.",
    CUEN, saisie=appariement(("Reflux vésico-urétéral", "Urologique"), ("Lithium", "Médicamenteuse"), ("Hypercalcémie", "Métabolique"), ("Acide aristolochique", "Toxique"))))
C(Carte("nic-m-cau2", "262-04", "medicaments", "Lithium et rein", "single", 4,
    "Lithium au long cours : atteinte tubulaire typique ?",
    ["Diabète insipide"],
    ["Polyurie", "Néphrogénique"],
    "Médicament",
    "Lithium : diabète insipide néphrogénique (polyurie-polydipsie) et néphropathie interstitielle chronique.",
    CUEN, saisie=unique("+Diabète insipide", "Syndrome néphrotique pur", "Glomérulonéphrite rapidement progressive", "Hyperkaliémie isolée")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("nic-c-bio1", "262-02", "biologie", "Biologie de la NIC", "multiple", 3,
    "Néphropathie interstitielle chronique : signes biologiques ?",
    ["Acidose hyperchlorémique précoce", "Protéinurie faible", "Leucocyturie aseptique"],
    ["Tubule", "Interstitium"],
    "Profil",
    "Insuffisance rénale lentement progressive, acidose métabolique hyperchlorémique à trou anionique normal précoce, protéinurie faible (< 1 g/j) de type tubulaire, leucocyturie aseptique, sans hématurie ni cylindres hématiques : profil d’atteinte tubulo-interstitielle ; reins de petite taille, contours bosselés selon la cause.",
    CUEN, saisie=multiple("+Acidose hyperchlorémique précoce", "+Protéinurie faible", "+Leucocyturie aseptique", "Cylindres hématiques", "Protéinurie néphrotique")))
C(Carte("nic-c-bio2", "262-02", "biologie", "NIC ou glomérulopathie", "match", 3,
    "Signe urinaire et atteinte : appariez.",
    ["Appariement"],
    ["Rein", "Syndrome"],
    "Profils",
    "Atteinte tubulo-interstitielle : protéinurie faible tubulaire, leucocyturie aseptique, acidose hyperchlorémique précoce. Atteinte glomérulaire : protéinurie abondante d’albumine, hématurie avec cylindres hématiques.",
    CUEN, saisie=appariement(("Leucocyturie aseptique", "Tubulo-interstitielle"), ("Cylindres hématiques", "Glomérulaire"), ("Acidose hyperchlorémique précoce", "Tubulaire"))))
C(Carte("nic-c-bio3", "262-02", "imagerie", "Reins de NIC", "unique", 3,
    "Échographie d’une NIC évoluée : aspect ?",
    ["Petits reins bosselés"],
    ["Imagerie", "Cicatrices"],
    "Imagerie",
    "Reins de petite taille, contours bosselés selon la cause (pyélonéphrite chronique, reflux, néphropathie aux analgésiques).",
    CUEN, saisie=unique("+Petits reins bosselés", "Gros reins kystiques", "Reins de taille normale lisses", "Gros reins hyperéchogènes")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("nic-z2-dif1", "262-02", "biologie", "NIC : opposition glomérulaire", "truefalse", 2,
    "NIC : concentration urinaire et trou anionique, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Tubule"],
    "Biologie",
    "NIC : protéinurie faible de bas poids moléculaire (pas de protéinurie abondante d’albumine), leucocyturie aseptique, acidose métabolique hyperchlorémique à trou anionique normal précoce, défaut de concentration des urines ; insuffisance rénale lentement progressive ; reins de petite taille à contours bosselés selon la cause.",
    CUEN, saisie=vrai_faux("V Défaut de concentration des urines | Urines très concentrées", "V Trou anionique normal | Trou anionique élevé précoce", "V Albuminurie faible | Albuminurie néphrotique")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("nic-b3-fib1", "262-03", "mecanismes", "NIC : lésion commune", "unique", 2,
    "Néphropathies interstitielles chroniques : aboutissement histologique commun ?",
    ["Fibrose interstitielle et atrophie tubulaire"],
    ["Rein", "Histologie"],
    "Lésion",
    "Principaux mécanismes de NIC : obstruction chronique (hypertrophie prostatique, vessie neurologique), reflux vésico-urétéral, infections, toxiques et médicaments (lithium, analgésiques, anticalcineurines), causes métaboliques (hypercalcémie, hyperuricémie), immunologiques (sarcoïdose, Sjögren), causes héréditaires ; quel que soit le mécanisme, les NIC aboutissent à une fibrose interstitielle avec atrophie tubulaire.",
    CUEN, saisie=unique("+Fibrose interstitielle et atrophie tubulaire", "Prolifération mésangiale", "Croissants glomérulaires", "Dépôts sous-épithéliaux d’immuns complexes et de complément")))
C(Carte("nic-b3-mec1", "262-03", "etiologies", "NIC : causes immunologiques", "multiple", 3,
    "Néphropathie interstitielle chronique : causes immunologiques ou métaboliques ?",
    ["Sarcoïdose", "Syndrome de Sjögren", "Hypercalcémie chronique"],
    ["Rein", "Interstitium"],
    "Causes",
    "NIC : obstruction, reflux, médicaments (lithium, anticalcineurines), métaboliques (hypercalcémie, hyperuricémie, hypokaliémie chronique), immunologiques (sarcoïdose, syndrome de Sjögren), héréditaires.",
    CUEN, saisie=multiple("+Sarcoïdose", "+Syndrome de Sjögren", "+Hypercalcémie chronique", "Glomérulonéphrite extramembraneuse", "Hypokaliémie aiguë transitoire")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("nic-s3-pro1", "262-02", "biologie", "NIC : protéinurie", "unique", 2,
    "Néphropathie interstitielle chronique : type de protéinurie ?",
    ["Tubulaire, < 1 g/j"],
    ["Rein", "Urines"],
    "Protéinurie",
    "Néphropathie interstitielle chronique : insuffisance rénale lentement progressive, protéinurie de faible débit (< 1 g/j) de type tubulaire (β2-microglobuline), leucocyturie aseptique, défaut de concentration des urines, acidose tubulaire hyperchlorémique ; échographie : reins de taille réduite, à contours bosselés selon la cause (pyélonéphrite chronique).",
    CUEN, saisie=unique("+Tubulaire, < 1 g/j", "Glomérulaire sélective > 3 g/j", "Bence Jones isolée", "Absente")))
C(Carte("nic-s3-uro1", "262-03", "etiologies", "NIC : causes urologiques", "multiple", 2,
    "Néphropathie interstitielle chronique : causes urologiques ?",
    ["Reflux vésico-urétéral", "Vessie neurologique", "Obstacle chronique"],
    ["Rein", "Urines"],
    "Causes",
    "Principaux mécanismes de NIC : uropathies (reflux vésico-urétéral, obstacle chronique, vessie neurologique), toxiques et médicaments (lithium, AINS, anticalcineurines), causes immunologiques (sarcoïdose, Sjögren), métaboliques, causes héréditaires ; quel que soit le mécanisme, fibrose interstitielle et atrophie tubulaire.",
    CUEN, saisie=multiple("+Reflux vésico-urétéral", "+Vessie neurologique", "+Obstacle chronique", "Lithium", "Sarcoïdose")))

# --- questions nouvelles v69 ---
C(Carte("v69-262-01", "262-01", "mecanismes", "Régime sans sel mal supporté", "unique", 7,
    "Néphropathie interstitielle chronique : pourquoi le régime sans sel est-il mal supporté ?",
    ["Perte de sel urinaire"],
    ["Tubules lésés", "Hypotension possible"],
    "Déplétion",
    "Le tubule malade ne retient plus le sodium : un régime sans sel strict peut entraîner déplétion et aggraver la fonction rénale.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Perte de sel urinaire", "Rétention d’eau", "Hyperaldostéronisme", "Protéinurie massive")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-262-01", "262-01", "signes", "Néphropathie interstitielle", "unique", 5,
    "Néphropathie interstitielle chronique : que montre le sédiment urinaire ?",
    ["Leucocyturie sans germe"],
    ["ECBU stérile", "Protéinurie faible"],
    "Sémiologie",
    "Leucocyturie aseptique et protéinurie tubulaire < 1 g/24 h.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Leucocyturie sans germe", "Hématurie abondante", "Cylindres hématiques", "Cristaux d’urate")))
C(Carte("v70-262-02", "262-01", "etiologies", "Néphropathie interstitielle", "unique", 5,
    "Néphropathie interstitielle chronique toxique : quel psychotrope ?",
    ["Lithium"],
    ["Trouble bipolaire", "Polyurie"],
    "Étiologie",
    "Le lithium donne diabète insipide néphrogénique puis fibrose interstitielle.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Lithium", "Sertraline", "Halopéridol", "Méthylphénidate")))
C(Carte("v70-262-03", "262-01", "etiologies", "Néphropathie interstitielle", "unique", 4,
    "NIC : quelle plante chinoise néphrotoxique ?",
    ["Aristoloche"],
    ["Cancer urothélial", "Amaigrissement"],
    "Étiologie",
    "Acide aristolochique : fibrose rapide et cancer urothélial.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Aristoloche", "Ginseng", "Réglisse", "Millepertuis")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-262-04", "262-01", "etiologies", "Néphropathie interstitielle", "unique", 6,
    "MRC et mictions nocturnes d’un psychiatrisé de longue date : quel médicament ?",
    ["Lithium"],
    ["Diabète insipide néphrogénique", "Microkystes"],
    "Étiologie",
    "Surveiller créatinine, calcémie et TSH.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Lithium", "Halopéridol", "Lamotrigine", "Venlafaxine")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-262-05", "262-01", "etiologies", "Néphropathie interstitielle chronique", "unique", 7,
    "Néphropathie des Balkans et tumeurs urothéliales : quelle toxine ?",
    ["Acide aristolochique"],
    ["Farine contaminée", "Reins atrophiés"],
    "Étiologie",
    "La même molécule est en cause dans les tisanes chinoises.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Acide aristolochique", "Ochratoxine alimentaire", "Mercure", "Cadmium")))
C(Carte("v70-262-06", "262-01", "signes", "Néphropathie interstitielle chronique", "unique", 7,
    "NIC du drépanocytaire ou du diabétique : quelle nécrose survient ?",
    ["Papillaire"],
    ["Colique et hématurie", "Phénacétine autrefois"],
    "Sémiologie",
    "Les fragments peuvent boucher l’uretère.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Papillaire", "Corticale", "Glomérulaire", "Tubulaire aiguë")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-262-07", "262-02", "biologie", "Néphrite interstitielle", "unique", 7,
    "Néphropathie interstitielle chronique : que perdent les urines en premier ?",
    ["Pouvoir de concentration"],
    ["Polyurie, nycturie", "Médullaire lésée"],
    "Biologie",
    "L’anémie est précoce et l’HTA tardive.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Pouvoir de concentration", "Couleur", "Odeur", "Acidité totale")))
C(Carte("v70-262-08", "262-03", "mecanismes", "Néphrite interstitielle", "unique", 7,
    "Quelle maladie systémique à granulomes donne une néphrite interstitielle ?",
    ["Sarcoïdose"],
    ["Hypercalcémie associée", "Enzyme de conversion élevée"],
    "Mécanisme",
    "Corticosensible si traitée tôt.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Sarcoïdose", "Cryoglobulinémie", "Goutte", "Psoriasis")))
C(Carte("v70-262-09", "262-04", "etiologies", "Néphrite interstitielle", "unique", 8,
    "Drépanocytose : quelle lésion rénale chronique est typique ?",
    ["Nécrose papillaire"],
    ["Hématurie macroscopique", "Médullaire hypoxique"],
    "Étiologie",
    "Le diabète et les antalgiques en donnent aussi.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Nécrose papillaire", "Lithiase cystinique", "Angiomyolipome", "Rein en fer à cheval")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-262-10", "262-04", "etiologies", "Néphropathies interstitielles", "unique", 7,
    "Néphropathie interstitielle et vertiges après des herbes chinoises : quel cancer surveiller ?",
    ["Urothélial"],
    ["Acide aristolochique", "Cytologies urinaires"],
    "Étiologie",
    "Aussi néphropathie des Balkans.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Urothélial", "Prostate", "Cellules claires", "Lymphome")))
C(Carte("v70-262-11", "262-04", "etiologies", "Néphropathies interstitielles", "unique", 7,
    "Plomberie, goutte et rein atrophique : quelle cause ?",
    ["Saturnisme"],
    ["Hyperuricémie", "Liseré gingival"],
    "Étiologie",
    "Plomb osseux par fluorescence.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Saturnisme", "Arsenic", "Mercure", "Cadmium")))
C(Carte("v71-262-01", "262-03", "mecanismes", "Syndrome de Fanconi", "unique", 7,
    "Glycosurie à glycémie normale, hypophosphatémie, acidose : quel segment du tubule est atteint ?",
    ["Tube proximal"],
    ["Myélome, ténofovir", "Aminoacidurie"],
    "Segment",
    "Le syndrome de Fanconi traduit une perte de réabsorption proximale : glucose, phosphate, bicarbonate, acides aminés, urate.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Tube proximal", "Tube collecteur", "Anse de Henle", "Tube distal")))
C(Carte("v71-262-02", "262-04", "etiologies", "NIC et mésalazine", "unique", 8,
    "Rectocolite traitée, créatinine en hausse : quel médicament donne une néphrite interstitielle ?",
    ["Mésalazine"],
    ["5-ASA", "Surveillance de la créatinine"],
    "Molécule",
    "Les dérivés 5-aminosalicylés peuvent provoquer une néphrite interstitielle, d’où une créatininémie et une protéinurie régulières.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Mésalazine", "Infliximab", "Azathioprine", "Budésonide")))
C(Carte("v71-262-03", "262-03", "etiologies", "NIC et uvéite", "unique", 8,
    "Néphrite interstitielle aiguë et uvéite chez une adolescente : quel syndrome ?",
    ["Syndrome TINU"],
    ["Tubulo-interstitielle", "Œil rouge"],
    "Syndrome",
    "Le TINU associe néphrite tubulo-interstitielle et uvéite. La sarcoïdose et le syndrome de Sjögren sont à éliminer.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Syndrome TINU", "Syndrome d’Alport", "Maladie de Behçet", "Syndrome de Goodpasture")))
C(Carte("v71-262-04", "262-02", "biologie", "Pas d’albumine ou presque", "unique", 1,
    "Créatinine élevée, protéines urinaires à 0,5 g/g, peu d’albumine : quel profil ?",
    ["Faible, de bas poids moléculaire"],
    ["Tubule atteint", "Moins de 1 g par jour"],
    "Protéinurie",
    "Bêta-2 microglobuline et chaînes légères y dominent.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Faible, de bas poids moléculaire", "Massive et albuminurique", "Sélective et néphrotique", "Intermittente")))
C(Carte("v71-262-05", "262-02", "imagerie", "Des contours irréguliers", "unique", 1,
    "Reflux urinaire ancien, DFG à 28 : quel aspect ont les reins à l’échographie ?",
    ["Petits reins bosselés"],
    ["Asymétrie", "Encoches corticales"],
    "Aspect",
    "Des encoches siègent en regard des calices.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Petits reins bosselés", "Gros reins lisses", "Reins kystiques géants", "Reins normaux et symétriques")))
C(Carte("v71-262-06", "262-02", "signes", "Se lever la nuit", "unique", 2,
    "Nycturie ancienne, urines claires, créatinine presque normale : quelle fonction est perdue ?",
    ["Pouvoir de concentration"],
    ["Polyurie", "Atteinte de la médullaire"],
    "Fonction",
    "La médullaire est atteinte avant le glomérule.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Pouvoir de concentration", "Filtration du glucose", "Sécrétion d’insuline", "Synthèse d’urée")))
C(Carte("v71-262-07", "262-03", "etiologies", "Trente ans de comprimés", "unique", 1,
    "Rein tubulo-interstitiel d’un patient bipolaire traité depuis 25 ans : quelle origine ?",
    ["Toxicité médicamenteuse"],
    ["Diabète insipide associé", "Créatininémie semestrielle"],
    "Origine",
    "Un diabète insipide néphrogénique précède souvent.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Toxicité médicamenteuse", "Dépôts de cristaux d’urate", "Reflux vésico-urétéral", "Dépôts d’IgA")))
C(Carte("v71-262-08", "262-03", "etiologies", "Sucre sans diabète", "unique", 2,
    "Syndrome de Fanconi : quelle partie du néphron ne fonctionne plus ?",
    ["Tube proximal"],
    ["Réabsorption du glucose et du phosphate", "Ténofovir, chaînes légères"],
    "Segment",
    "Le ténofovir et les chaînes légères en sont des causes.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Tube proximal", "Glomérule", "Anse de Henle", "Tube collecteur")))
C(Carte("v71-262-09", "262-03", "etiologies", "Rein et œil rouges", "unique", 3,
    "Insuffisance rénale aiguë et œil rouge bilatéral à 15 ans, sans médicament : quel nom ?",
    ["Syndrome TINU"],
    ["Corticoïdes efficaces", "Récidives oculaires"],
    "Syndrome",
    "Les corticoïdes sont efficaces.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Syndrome TINU", "Syndrome d’Alport", "Syndrome de Goodpasture", "Syndrome de Sjögren")))
C(Carte("v71-262-10", "262-01", "signes", "Se lever la nuit", "unique", 1,
    "Lésion de la médullaire rénale : quel symptôme amène à consulter ?",
    ["Polyurie"],
    ["Nycturie", "Densité urinaire basse"],
    "Symptôme",
    "La nycturie en est souvent le premier signe.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Polyurie", "Dysurie", "Hématurie macroscopique", "Œdèmes")))
C(Carte("v71-262-11", "262-01", "signes", "Une tension longtemps sage", "unique", 2,
    "Tubulopathie chronique ou glomérulopathie : quand la tension monte-t-elle dans la première ?",
    ["Tardive"],
    ["Perte de sel", "Contraste avec les glomérulopathies"],
    "Moment",
    "La fuite de sel protège longtemps de l’HTA.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Tardive", "Précoce et sévère", "Présente dès la naissance", "Limitée au début")))
C(Carte("v71-262-12", "262-01", "mecanismes", "Le sel part tout seul", "unique", 2,
    "Régime désodé et malaises dans une NIC : quel mécanisme rénal ?",
    ["Perte de sel urinaire"],
    ["Hypotension orthostatique", "Natriurèse élevée malgré le régime"],
    "Mécanisme",
    "La natriurèse reste élevée malgré le régime.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Perte de sel urinaire", "Rétention d’eau libre", "Excès de rénine", "Fuite d’albumine")))
C(Carte("v71-262-13", "262-01", "etiologies", "Une tisane minceur", "unique", 3,
    "Cure d’amaigrissement à base de plantes chinoises, fibrose rénale rapide : quelle plante ?",
    ["Aristoloche"],
    ["Tumeurs urothéliales ensuite", "Surveillance urologique à vie"],
    "Plante",
    "Elle expose aussi à des tumeurs urothéliales.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Aristoloche", "Ginseng", "Réglisse", "Millepertuis")))
C(Carte("v71-262-14", "262-01", "complications", "Un bout de rein dans les urines", "unique", 2,
    "Diabète, AINS, drépanocytose : quelle partie du rein se nécrose et s’élimine ?",
    ["Papillaire"],
    ["Colique néphrétique et hématurie", "Image en anneau à l’uroscanner"],
    "Nécrose",
    "Le fragment éliminé peut obstruer l’uretère.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Papillaire", "Corticale", "Glomérulaire", "Capsulaire")))
C(Carte("v71-262-15", "262-01", "etiologies", "Une toxine dans la farine", "unique", 3,
    "Substance de plante contaminant le blé des riverains du Danube : laquelle ?",
    ["Acide aristolochique"],
    ["Fibrose rénale et cancer des voies urinaires", "Foyers familiaux non héréditaires"],
    "Toxine",
    "Elle abîme l’ADN de l’urothélium.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Acide aristolochique", "Acide oxalique", "Ochratoxine B", "Acide glycyrrhizique")))
C(Carte("v71-262-16", "262-04", "etiologies", "Le calcium abîme le tubule", "unique", 2,
    "Rein tubulo-interstitiel et sarcoïdose ancienne : quel trouble métabolique est en cause ?",
    ["Hypercalcémie chronique"],
    ["Néphrocalcinose", "Polyurie"],
    "Trouble",
    "L’hypokaliémie prolongée peut aussi léser l’interstitium.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Hypercalcémie chronique", "Hypocalcémie aiguë", "Hyperglycémie transitoire", "Hyponatrémie chronique")))
C(Carte("v71-262-17", "262-04", "complications", "Vingt ans de lithium", "unique", 1,
    "Bipolaire sous lithium, cinq litres d’urines par jour : quelle complication ?",
    ["Diabète insipide"],
    ["Urines diluées", "Résistance à l’ADH"],
    "Complication",
    "L’amiloride peut réduire la polyurie.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Diabète insipide", "Syndrome néphrotique", "Colique néphrétique", "Cystite interstitielle")))
C(Carte("v71-262-18", "262-04", "complications", "Une médullaire sans oxygène", "unique", 2,
    "Hématurie et colique chez un drépanocytaire : quelle lésion du rein ?",
    ["Nécrose papillaire"],
    ["Médullaire hypoxique", "Analgésiques aussi"],
    "Lésion",
    "La perte du pouvoir de concentration des urines est précoce.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Nécrose papillaire", "Polykystose", "Hydronéphrose congénitale", "Amylose")))
C(Carte("v71-262-19", "262-04", "complications", "Une tisane amincissante", "unique", 3,
    "Acide aristolochique et rein atrophique : quel cancer se développe ensuite ?",
    ["Urothélial"],
    ["Hématurie à surveiller", "Voie excrétrice"],
    "Type de cancer",
    "La cytologie urinaire et l’endoscopie assurent la surveillance.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Urothélial", "À cellules claires", "Hépatocellulaire", "Prostatique")))
C(Carte("v71-262-20", "262-04", "etiologies", "Liseré gris des gencives", "unique", 2,
    "Rénovateur de vieilles peintures, HTA, goutte, créatinine haute : quelle intoxication ?",
    ["Saturnisme"],
    ["Plombémie", "Maladie professionnelle"],
    "Intoxication",
    "Le liseré de Burton et l’anémie complètent le tableau.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Saturnisme", "Hydrargyrisme", "Intoxication au cadmium", "Benzolisme")))
C(Carte("v71-262-21", "262-04", "medicaments", "Le côlon va bien, le rein moins", "unique", 2,
    "Créatinine à surveiller sous 5-ASA : de quel médicament se méfier ?",
    ["Mésalazine"],
    ["Une à deux fois par an", "Leucocyturie"],
    "Médicament",
    "L’arrêt précoce permet souvent une récupération.",
    ("CUEN · Néphrologie, référentiel du Collège universitaire des enseignants de néphrologie, item 262 Néphropathies interstitielles", "https://www.cuen.fr"), saisie=unique("+Mésalazine", "Budésonide", "Lopéramide", "Cholestyramine")))
