"""Item 260 · Hématurie."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CUEN = ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr")
CFU = ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org")
AFU = ("AFU · Recommandations du comité de cancérologie, tumeurs de la vessie 2024-2026", "https://www.urofrance.org")

LOT = Lot(items=[260], theme={260: "nephro"}, icone={260: "kidney"}, etiquette={260: "Hématurie"})
C = LOT.cartes.append

C(Carte("hemu-def", "260-01", "seuils", "Définition de l’hématurie", "slider", 1,
    "Seuil d’hématurie microscopique, en hématies par millilitre ?",
    ["10 000/mL"],
    ["10/mm³", "Macroscopique > 500 000/mL"],
    "Seuil",
    "L’hématurie est la présence de sang dans les urines : hématurie microscopique au-delà de 10 hématies/mm³ (10 000/mL) au compte d’Addis ou à l’examen cytologique urinaire ; hématurie macroscopique, visible à l’œil nu, au-delà d’environ 500 000 hématies/mL (urines rosées à rouges). La bandelette positive doit être confirmée par l’examen cytologique.",
    CUEN, saisie=curseur("Seuil d’hématurie", 10000, 1000, 100000, 1000, "hématies/mL")))
C(Carte("hemu-meca", "260-02", "mecanismes", "Mécanismes des hématuries", "sort", 2,
    "Range chaque mécanisme : hématurie glomérulaire ou urologique ?",
    ["Glomérulaire : lésion de la membrane basale ; urologique : saignement de la voie excrétrice"],
    ["Hématies déformées", "Cylindres"],
    "Mécanismes",
    "Hématurie néphrologique (glomérulaire) : passage des hématies à travers une membrane basale glomérulaire lésée (inflammation, amincissement, rupture) ; les hématies sont déformées (dysmorphiques) et peuvent former des cylindres hématiques. Hématurie urologique : saignement d’une lésion de la voie excrétrice ou du parenchyme (tumeur, lithiase, infection, traumatisme), avec hématies normales et possibles caillots. Les causes interstitielles et vasculaires (infarctus rénal, nécrose papillaire) sont plus rares.",
    CUEN, saisie=tri("Origine glomérulaire", "Origine urologique", a=["Hématies dysmorphiques", "Cylindres hématiques", "Rupture de la membrane basale"], b=["Caillots dans les urines", "Saignement d’une tumeur urothéliale", "Calcul urétéral"])))
C(Carte("hemu-diag", "260-03", "biologie", "Diagnostic d’une hématurie", "truefalse", 1,
    "Diagnostic d’une hématurie : vrai ou faux ?",
    ["Bandelette à confirmer par cytologie ; éliminer les fausses hématuries"],
    ["Urines rouges", "Myoglobine"],
    "Diagnostic",
    "Hématurie macroscopique : urines rouges, à distinguer des fausses hématuries (urines colorées par la betterave, des médicaments comme la rifampicine ou le métronidazole ; hémoglobinurie d’une hémolyse intravasculaire ; myoglobinurie d’une rhabdomyolyse ; saignement génital ou urétrorragie). Hématurie microscopique : bandelette positive à confirmer par un examen cytobactériologique quantitatif (ECBU), car la bandelette détecte aussi l’hémoglobine et la myoglobine libres.",
    CUEN, saisie=vrai_faux("V Une bandelette positive doit être confirmée par l’ECBU | Une bandelette positive suffit sans ECBU", "V La rifampicine colore les urines en rouge sans hématurie | La rifampicine provoque une vraie hématurie", "F La bandelette distingue hématies et myoglobine | La bandelette ne distingue pas hématies et myoglobine", "F Les règles n’interfèrent pas avec l’analyse | Les règles faussent l’analyse")))
C(Carte("hemu-epreuve", "260-04", "signes", "Valeur localisatrice de l’hématurie macroscopique", "match", 2,
    "Associe chaque type d’hématurie macroscopique à l’origine évoquée.",
    ["Initiale : urètre-prostate ; terminale : vessie ; totale : non localisatrice"],
    ["Épreuve des trois verres", "Caillots"],
    "Localisation",
    "Épreuve des trois verres (chronologie au cours de la miction) : hématurie initiale, origine urétroprostatique ; terminale, origine vésicale (col, trigone) ; totale, non localisatrice (rein, uretère, vessie si abondante). Des caillots orientent vers une cause urologique (ils sont absents dans les hématuries glomérulaires) ; des caillots filiformes vermiculaires évoquent une origine haute (uretère).",
    CFU, saisie=appariement(("Hématurie initiale", "Urètre ou prostate"), ("Hématurie terminale", "Vessie"), ("Hématurie totale", "Non localisatrice"), ("Caillots vermiculaires", "Haut appareil urinaire"))))
C(Carte("hemu-examens", "260-05", "imagerie", "Examens complémentaires devant une hématurie", "multi", 2,
    "Bilan d’une hématurie macroscopique sans caillots chez un fumeur ?",
    ["ECBU, créatinine, uroscanner, cystoscopie, cytologie urinaire"],
    ["Tumeur de vessie", "Tabac"],
    "Examens",
    "Bilan urologique d’une hématurie : ECBU (infection, confirmation), créatininémie, hémogramme et hémostase si besoin ; uroscanner (scanner avec temps excréteur) pour le haut appareil ; cystoscopie (urétrocystoscopie) pour la vessie, indispensable chez le fumeur ou après 40 ans ; cytologie urinaire (tumeur urothéliale de haut grade). Échographie si scanner contre-indiqué. Bilan néphrologique si arguments glomérulaires (protéinurie, HTA, insuffisance rénale).",
    AFU, saisie=multiple("+ECBU", "+Uroscanner", "+Cystoscopie", "+Cytologie urinaire", "Scintigraphie osseuse", "Coloscopie")))
C(Carte("hemu-imagerie", "260-06", "imagerie", "Causes fréquentes d’hématurie en imagerie", "match", 2,
    "Associe chaque image à la cause d’hématurie.",
    ["Lacune vésicale : tumeur de vessie ; masse rénale tissulaire : cancer du rein ; calcul : lithiase"],
    ["Uroscanner", "Échographie"],
    "Imagerie",
    "Exemples d’images en uroscanner ou échographie : lacune ou bourgeon intravésical (tumeur de vessie), masse tissulaire rénale rehaussée (carcinome à cellules rénales), défect de la voie excrétrice supérieure (tumeur urothéliale), calcul hyperdense avec dilatation d’amont (lithiase), hypertrophie prostatique avec lobe médian, polykystose rénale (gros reins multikystiques).",
    CFU, saisie=appariement(("Bourgeon endovésical", "Tumeur de vessie"), ("Masse rénale tissulaire rehaussée", "Cancer du rein"), ("Calcul hyperdense urétéral", "Lithiase urinaire"), ("Gros reins multikystiques", "Polykystose rénale"))))
C(Carte("hemu-macro-photo", "260-07", "signes", "Aspect d’une hématurie macroscopique", "single", 1,
    "Urines rouges avec caillots après la miction : origine la plus probable ?",
    ["Urologique"],
    ["Caillots", "Saignement des voies excrétrices"],
    "Aspect",
    "Une hématurie macroscopique rouge vif avec caillots est d’origine urologique jusqu’à preuve du contraire (tumeur de vessie chez le fumeur, cancer du rein, lithiase, infection, prostate). Des urines rouge foncé « bouillon sale » ou coca-cola sans caillots orientent vers une origine glomérulaire (glomérulonéphrite aiguë, néphropathie à IgA).",
    CFU, saisie=unique("+Urologique", "Glomérulaire", "Hémolytique", "Musculaire")))
C(Carte("hemu-bandelette", "260-08", "biologie", "Lecture d’une bandelette urinaire", "multi", 1,
    "Plages lues sur une bandelette urinaire standard ?",
    ["Sang, protéines, leucocytes, nitrites, glucose, pH, densité"],
    ["Lecture au temps indiqué", "Urine fraîche"],
    "Bandelette",
    "La bandelette urinaire, trempée dans une urine fraîche et lue au temps indiqué par comparaison à l’échelle colorimétrique, explore : sang (hématies et hémoglobine ou myoglobine libres), protéines (albumine), leucocytes, nitrites, glucose, cétones, pH, densité, parfois bilirubine et urobilinogène. Une plage sang positive avec des hématies intactes donne un aspect ponctué, l’hémoglobine libre une coloration homogène.",
    CUEN, saisie=multiple("+Sang", "+Protéines", "+Leucocytes", "+Nitrites", "Créatinine plasmatique", "Lipase")))
C(Carte("hemu-nephro", "260-09", "etiologies", "Causes néphrologiques d’hématurie", "match", 2,
    "Associe chaque tableau à la cause néphrologique d’hématurie.",
    ["Hématurie lors d’une angine : IgA ; 2 semaines après angine : GNA post-streptococcique ; surdité : Alport"],
    ["Délai", "Complément"],
    "Néphrologiques",
    "Causes glomérulaires : néphropathie à IgA (maladie de Berger, première glomérulonéphrite, hématurie macroscopique contemporaine d’une infection ORL), glomérulonéphrite aiguë post-infectieuse (10 à 15 jours après une angine streptococcique, complément abaissé, syndrome néphritique), syndrome d’Alport (hématurie familiale, surdité, atteinte oculaire, liée au collagène IV), maladie des membranes basales fines, glomérulonéphrite rapidement progressive (vascularites à ANCA, anti-MBG), lupus, purpura rhumatoïde chez l’enfant (vascularite à IgA).",
    CUEN, saisie=appariement(("Hématurie macroscopique pendant une angine", "Néphropathie à IgA"), ("Œdèmes 2 semaines après une angine, C3 bas", "Glomérulonéphrite post-streptococcique"), ("Hématurie familiale et surdité", "Syndrome d’Alport"), ("Hémoptysie et insuffisance rénale rapide", "Syndrome de Goodpasture"))))
C(Carte("hemu-uro", "260-10", "etiologies", "Causes urologiques d’hématurie", "multi", 1,
    "Causes urologiques d’hématurie chez l’adulte ?",
    ["Tumeurs de vessie et du rein, lithiase, infection, prostate, traumatisme"],
    ["Tabac", "Bilharziose"],
    "Urologiques",
    "Causes urologiques chez l’adulte : tumeurs de la vessie (tabac, expositions professionnelles aux amines aromatiques), du rein, de la voie excrétrice supérieure, de la prostate ; lithiase ; infections (cystite, pyélonéphrite, prostatite, tuberculose urogénitale, bilharziose) ; hypertrophie bénigne de la prostate (diagnostic d’élimination) ; traumatismes, polykystose. Chez l’enfant : infection, lithiase, malformation (syndrome de jonction), traumatisme, néphroblastome. Un traitement anticoagulant n’est pas une cause : il révèle une lésion qu’il faut rechercher.",
    CFU, saisie=multiple("+Tumeur de vessie", "+Lithiase urinaire", "+Cystite", "+Cancer du rein", "Néphropathie à IgA", "Syndrome d’Alport")))
C(Carte("hemu-arbre", "260-11", "prises-en-charge", "Arbre diagnostique des hématuries", "sort", 2,
    "Range chaque argument : origine néphrologique ou urologique ?",
    ["Néphrologique : protéinurie, cylindres, HTA, insuffisance rénale ; urologique : caillots, douleur lombaire, terrain tabagique"],
    ["Deux bilans", "Orientation"],
    "Arbre diagnostique",
    "Après confirmation et élimination d’une infection urinaire : arguments pour une origine néphrologique (protéinurie associée > 0,5 g/g de créatinine, hématies déformées, cylindres hématiques, HTA, insuffisance rénale, œdèmes, contexte systémique) qui mènent au bilan néphrologique voire à la biopsie rénale ; arguments urologiques (caillots, hématurie terminale ou initiale, douleur lombaire, troubles mictionnels, âge > 40 ans, tabac, exposition professionnelle) qui mènent au bilan urologique (uroscanner, cystoscopie, cytologie).",
    CUEN, saisie=tri("Origine néphrologique", "Origine urologique", a=["Protéinurie à 1,5 g/g", "Cylindres hématiques", "Hypertension artérielle récente"], b=["Caillots", "Fumeur de 65 ans", "Colique néphrétique"])))
C(Carte("hemu-caillotante", "260-12", "signes", "Hématurie caillotante grave", "multi", 2,
    "Signes de gravité d’une hématurie macroscopique caillotante ?",
    ["Rétention aiguë par caillotage, anémie, choc, anticoagulants surdosés"],
    ["Rétention", "Hémogramme"],
    "Gravité",
    "Gravité d’une hématurie caillotante : rétention aiguë d’urines par caillotage vésical (globe douloureux), retentissement hémodynamique (tachycardie, hypotension) et anémie aiguë (hémoglobine à doser), surdosage en anticoagulants (INR), insuffisance rénale obstructive, terrain fragile. Elle impose une prise en charge urgente.",
    CFU, saisie=multiple("+Globe vésical par caillotage", "+Tachycardie et hypotension", "+Hémoglobine à 7 g/dL", "+INR à 6 sous AVK", "Urines rosées sans caillots", "Bandelette positive isolée")))
C(Carte("hemu-pec", "260-13", "prises-en-charge", "Prise en charge d’une hématurie caillotante", "order", 3,
    "Classe la prise en charge d’une hématurie caillotante avec rétention.",
    ["Sonde double courant, décaillotage, lavage continu, éclaircissement, bilan étiologique"],
    ["Sonde à 3 voies", "Pas de sonde sus-pubienne"],
    "Traitement",
    "Hématurie caillotante : voie veineuse, bilan (hémogramme, hémostase, groupe, créatinine) ; pose d’une sonde vésicale urétrale double courant (3 voies) de gros calibre, décaillotage à la seringue puis irrigation (lavage) vésicale continue au sérum physiologique jusqu’à éclaircissement ; le cathéter sus-pubien est contre-indiqué (tumeur de vessie possible). Correction d’une anémie (transfusion selon la tolérance) et d’un surdosage en anticoagulant ; puis bilan étiologique (uroscanner, cystoscopie) ; hémostase endoscopique ou embolisation si échec.",
    CFU, saisie=ordre("Pose d’une sonde vésicale double courant", "Décaillotage à la seringue", "Lavage vésical continu", "Éclaircissement des urines", "Bilan étiologique à distance")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "hemu-def": "edn-260-definition",
    "hemu-meca": "edn-260-cylindres",
    "hemu-diag": "edn-260-micro",
    "hemu-epreuve": "edn-260-terminale",
    "hemu-examens": "edn-260-confirmation",
    "hemu-nephro": "edn-260-iga",
    "hemu-uro": "edn-260-vesicale",
    "hemu-arbre": "edn-260-albuminurie",
    "hemu-caillotante": "edn-260-retention",
    "hemu-pec": "edn-260-lavage"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("hemu-v-cail", "260-12", "prises-en-charge", "Hématurie caillotante", "single", 6,
    "Hématurie caillotante avec globe vésical douloureux. Geste ?",
    ["Sonde double courant et lavage"],
    ["Évacuation", "Irrigation", "Caillots"],
    "Rétention",
    "Hématurie macroscopique caillotante : rétention aiguë d’urine par caillotage, anémie, choc hémorragique. Prise en charge : sonde vésicale double courant de gros calibre, évacuation des caillots et lavage continu, NFS, groupe-RAI, transfusion si besoin, arrêt ou adaptation des anticoagulants, bilan étiologique.",
    CFU, saisie=unique("+Sonde double courant et lavage", "Sonde urinaire simple de petit calibre", "Diurétique IV", "Cystoscopie programmée")))
C(Carte("hemu-v-diag", "260-03", "biologie", "Diagnostic d’une hématurie", "truefalse", 6,
    "Affirmer une hématurie : vrai ou faux ?",
    ["≥ 10/mm³, confirmation cytologique"],
    ["Seuil", "Microscope", "Betterave"],
    "Confirmer",
    "Hématurie microscopique : ≥ 10 hématies/mm³ (ou 10 000/mL) à l’examen cytologique urinaire ; une bandelette positive doit être confirmée. Hématurie macroscopique : urines rouges (≥ 500 000/mL). Fausses hématuries : aliments (betterave), médicaments (rifampicine), myoglobinurie, hémoglobinurie, saignement génital.",
    CUEN, saisie=vrai_faux("V L’hématurie microscopique se définit à ≥ 10 hématies/mm³ | L’hématurie microscopique se définit à ≥ 1 000 hématies/mm³",
                           "V Une bandelette positive se confirme par cytologie | Une bandelette positive suffit au diagnostic",
                           "F Une urine rouge signe une hématurie | Une urine rouge peut être une fausse hématurie")))
C(Carte("hemu-v-arbre", "260-11", "etiologies", "Arbre diagnostique des hématuries", "single", 6,
    "Hématurie macroscopique sans caillots, avec protéinurie et HTA. Origine ?",
    ["Néphrologique"],
    ["Glomérule", "Cylindres", "Hématies déformées"],
    "Pas de caillot",
    "Origine néphrologique (glomérulaire) : hématurie totale sans caillots, protéinurie, cylindres hématiques, hématies déformées, HTA, insuffisance rénale, œdèmes. Origine urologique : caillots, douleurs lombaires, signes mictionnels, facteurs de risque (tabac, âge) : uroscanner et cystoscopie.",
    CUEN, saisie=unique("+Néphrologique", "Urologique", "Gynécologique (métrorragie)", "Digestive")))
C(Carte("hemu-w-cail", "260-12", "signes", "Hématurie caillotante", "single", 6,
    "Hématurie caillotante : signe de gravité ?",
    ["Rétention aiguë d’urine"],
    ["Caillots", "Globe", "Sonde"],
    "Complication mécanique",
    "Signes de gravité d’une hématurie macroscopique : rétention aiguë d’urine sur caillotage, retentissement hémodynamique, anémie mal tolérée, prise d’anticoagulant. Traitement : sonde vésicale double courant, lavage et irrigation.",
    CFU, saisie=unique("+Rétention aiguë d’urine", "Urines orangées", "Brûlures mictionnelles", "Pollakiurie nocturne modérée")))
C(Carte("hemu-w-micro", "260-03", "seuils", "Hématurie microscopique", "single", 6,
    "Hématurie microscopique : seuil au culot urinaire ?",
    ["> 10 hématies/mm³"],
    ["Cytologie", "Quantitative", "Confirmation"],
    "Seuil",
    "Hématurie : > 10 hématies/mm³ (> 10 000/mL) à l’examen cytologique quantitatif. Microscopique si invisible à l’œil nu ; macroscopique si visible (> 500 000/mL). Toute bandelette positive doit être confirmée par cytologie.",
    CUEN, saisie=unique("+> 10 hématies/mm³", "> 1 hématie/mm³", "> 1 000 hématies/mm³", "Une hématie isolée au culot")))
C(Carte("hemu-w-arbre", "260-11", "methodologie", "Arbre diagnostique", "single", 6,
    "Hématurie : premier temps de l’arbre diagnostique ?",
    ["Confirmer la présence d’hématies"],
    ["Fausse hématurie", "Cytologie", "Coloration"],
    "Vraie hématurie",
    "Démarche : confirmer une vraie hématurie (éliminer urines colorées par aliments, médicaments, myoglobinurie, hémoglobinurie), éliminer une infection urinaire, puis distinguer origine néphrologique (protéinurie, HTA, cylindres, hématies déformées) ou urologique (imagerie, cystoscopie).",
    CUEN, saisie=unique("+Confirmer la présence d’hématies", "Cystoscopie", "Biopsie rénale", "Uroscanner chez chaque patient d’emblée")))
C(Carte("hemu-w-nephro", "260-09", "etiologies", "Hématuries néphrologiques", "single", 6,
    "Hématurie macroscopique 48 h après une angine, adulte jeune : diagnostic ?",
    ["Néphropathie à IgA"],
    ["Synpharyngitique", "Glomérule", "Récidivante"],
    "Cause glomérulaire",
    "Néphropathie à IgA (maladie de Berger) : hématurie macroscopique récidivante, synchrone d’une infection ORL (1-2 jours). Glomérulonéphrite post-streptococcique : 10-15 jours après l’infection. Autres : syndrome d’Alport, vascularites.",
    CUEN, saisie=unique("+Néphropathie à IgA", "GN post-streptococcique", "Tumeur de vessie", "Lithiase urinaire obstructive")))
C(Carte("hemu-w-uro", "260-10", "etiologies", "Hématuries urologiques", "single", 6,
    "Hématurie macroscopique totale chez un fumeur : cause à éliminer ?",
    ["Tumeur de vessie"],
    ["Tabac", "Cystoscopie", "Urothélium"],
    "Cause urologique",
    "Causes urologiques : tumeurs (vessie, voie excrétrice, rein, prostate), lithiase, infection, hypertrophie prostatique, traumatisme. Chez l’enfant : malformations, lithiase, néphroblastome. Bilan : uroscanner, cytologie urinaire, cystoscopie.",
    AFU, saisie=unique("+Tumeur de vessie", "Néphropathie à IgA", "Effort physique", "Syndrome d’Alport de l’adulte")))
C(Carte("hemu-w-def", "260-01", "maladies", "Définition", "single", 6,
    "Hématurie : définition ?",
    ["Présence anormale de sang dans l’urine"],
    ["Hématies", "Urines", "Quantité"],
    "Définition",
    "Hématurie : présence de sang (hématies) en quantité anormale dans les urines. Hématurie initiale (urètre, prostate), terminale (vessie), totale (non localisatrice, souvent rénale ou vésicale abondante).",
    CUEN, saisie=unique("+Présence anormale de sang dans l’urine", "Urines foncées", "Pigments biliaires", "Myoglobine dans les urines après un effort intense")))
C(Carte("hemu-w-photo", "260-07", "signes", "Hématurie macroscopique", "single", 6,
    "Photographie : urines rouges, culot normal sans hématies. Diagnostic ?",
    ["Fausse hématurie"],
    ["Coloration", "Betterave", "Rifampicine"],
    "Piège",
    "Urines rouges sans hématies : fausse hématurie (betterave, rifampicine, métronidazole, porphyrie) ou pigmenturie (hémoglobinurie, myoglobinurie : bandelette positive sans hématies au culot). Sang à la miction sans urine : urétrorragie.",
    CFU, saisie=unique("+Fausse hématurie", "Hématurie glomérulaire", "Urétrorragie", "Tumeur de la voie excrétrice")))
C(Carte("hemu-w-bu", "260-08", "biologie", "Bandelette urinaire", "single", 6,
    "Bandelette urinaire positive pour le sang : faux positif possible ?",
    ["Myoglobinurie"],
    ["Rhabdomyolyse", "Peroxydase", "Pigment"],
    "Réaction croisée",
    "La plage sang de la bandelette détecte l’activité peroxydase de l’hémoglobine : faux positifs avec myoglobine (rhabdomyolyse), hémoglobine libre (hémolyse), antiseptiques oxydants. Confirmation par cytologie urinaire quantitative.",
    CUEN, saisie=unique("+Myoglobinurie", "Glycosurie", "Protéinurie", "Leucocyturie isolée")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("hemu-s-arb1", "260-11", "biologie", "Fausse hématurie", "single", 5,
    "Urines rouges, bandelette négative pour le sang : hypothèse ?",
    ["Coloration alimentaire ou médicamenteuse"],
    ["Betterave", "Rifampicine", "Hématies absentes"],
    "Premier temps",
    "Arbre diagnostique : confirmer l’hématurie (bandelette puis ECBU ≥ 10 hématies/mm³), éliminer les urines colorées par aliments ou médicaments, une infection urinaire, puis orienter : néphrologique (protéinurie > 0,5 g/g de créatinine, cylindres, hématies déformées, HTA, insuffisance rénale) vers le bilan néphrologique voire la biopsie rénale, ou urologique (caillots, douleur) vers l’uroscanner et la cystoscopie.",
    CUEN, saisie=unique("+Coloration alimentaire ou médicamenteuse", "Hématurie glomérulaire", "Cancer de vessie", "Lithiase urétérale obstructive avec colique")))
C(Carte("hemu-s-arb2", "260-11", "biologie", "Seuil de protéinurie", "single", 6,
    "Hématurie : protéinurie orientant vers une origine glomérulaire ?",
    ["> 0,5 g/g de créatinine"],
    ["Rapport", "Néphrologie", "Biopsie"],
    "Orientation",
    "Une protéinurie associée > 0,5 g/g de créatinine, des cylindres hématiques, des hématies déformées ou une HTA orientent vers une origine néphrologique.",
    CUEN, saisie=unique("+> 0,5 g/g de créatinine", "> 0,01 g/g", "> 20 g/g", "Absente ou à l’état de traces")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("hemu-j-uro1", "260-10", "etiologies", "Amines aromatiques", "single", 5,
    "Ancien ouvrier des colorants, hématurie macroscopique : cause à rechercher ?",
    ["Tumeur de vessie"],
    ["Professionnel", "Urothélium", "Cystoscopie"],
    "Cause",
    "Causes urologiques d’hématurie chez l’adulte : tumeurs de vessie (tabac, expositions professionnelles aux amines aromatiques) et du rein, lithiase, infection, prostate, traumatisme ; chez l’enfant : malformations, lithiase, infection, traumatisme, néphroblastome.",
    AFU, saisie=unique("+Tumeur de vessie", "Hypertrophie bénigne de prostate", "Néphropathie à IgA", "Kyste rénal simple")))
C(Carte("hemu-j-uro2", "260-10", "etiologies", "Néphroblastome", "single", 5,
    "Jeune enfant, masse abdominale et hématurie : tumeur à évoquer ?",
    ["Néphroblastome"],
    ["Wilms", "Rein", "Enfant"],
    "Cause",
    "Chez l’enfant, une masse abdominale avec hématurie évoque un néphroblastome (tumeur de Wilms).",
    CFU, saisie=unique("+Néphroblastome", "Carcinome urothélial", "Adénocarcinome rénal", "Angiomyolipome")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("hemu-h-def1", "260-01", "biologie", "Hématurie : confirmation", "single", 5,
    "Bandelette positive pour le sang : examen de confirmation ?",
    ["Cytologie urinaire quantitative"],
    ["Hématies", "Millilitre"],
    "Définition",
    "Hématurie : présence anormale de sang dans l’urine ; microscopique si ≥ 10 000 hématies/mL à l’examen cytologique urinaire. La bandelette positive doit être confirmée par l’ECBU (faux positifs : myoglobinurie, hémoglobinurie).",
    CUEN, saisie=unique("+Cytologie urinaire quantitative", "Cystoscopie", "Échographie vésicale", "Uroscanner avec temps excrétoire")))
C(Carte("hemu-h-bu1", "260-08", "biologie", "Bandelette : peroxydase", "truefalse", 5,
    "Plage sang de la bandelette urinaire : vrai ou faux ?",
    ["Détecte l’activité peroxydase"],
    ["Hémoglobine", "Ponctué"],
    "Lecture",
    "La plage sang détecte l’activité peroxydase de l’hémoglobine : aspect ponctué avec des hématies intactes, homogène avec hémoglobine ou myoglobine libre (faux positif). Plages : sang, protéines, leucocytes, nitrites, glucose, cétones, pH, densité.",
    CUEN, saisie=vrai_faux("V Une myoglobinurie positive la plage sang | Une myoglobinurie laisse la plage sang négative",
                          "V Des hématies intactes donnent un aspect ponctué | Des hématies intactes donnent un aspect homogène",
                          "F La plage protéines détecte surtout les chaînes légères | La plage protéines détecte surtout l’albumine")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("hemu-g-ph1", "260-07", "signes", "Hématurie : caillots", "single", 5,
    "Hématurie macroscopique avec caillots, homme fumeur : cause à éliminer ?",
    ["Tumeur de vessie"],
    ["Tabac", "Urothélium"],
    "Priorité",
    "Hématurie macroscopique avec caillots : origine urologique jusqu’à preuve du contraire ; chez le fumeur, éliminer une tumeur urothéliale (cystoscopie, uroscanner) ; urines coca-cola sans caillots : origine glomérulaire.",
    AFU, saisie=unique("+Tumeur de vessie", "Néphropathie à IgA", "Glomérulonéphrite post-infectieuse", "Rhabdomyolyse d’effort")))
C(Carte("hemu-g-ne1", "260-09", "maladies", "Hématurie : Alport", "single", 6,
    "Hématurie de l’enfant, surdité et antécédents familiaux d’insuffisance rénale : diagnostic ?",
    ["Syndrome d’Alport"],
    ["Collagène IV", "Héréditaire"],
    "Néphropathie",
    "Hématuries néphrologiques : néphropathie à IgA (concomitante d’une infection), glomérulonéphrite post-streptococcique (2-3 semaines après), syndrome d’Alport (collagène IV, surdité, atteinte oculaire), membranes basales fines (bénigne).",
    CUEN, saisie=unique("+Syndrome d’Alport", "Néphropathie à IgA", "Maladie de Berger isolée", "Polykystose rénale autosomique")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("hemu-e-ir1", "260-12", "complications", "Hématurie : complication rénale", "single", 5,
    "Hématurie caillotante avec caillotage bilatéral des uretères : complication ?",
    ["Insuffisance rénale obstructive"],
    ["Créatinine", "Anurie", "Caillots"],
    "Complication",
    "Gravité d’une hématurie caillotante : rétention aiguë par caillotage, anémie, choc, insuffisance rénale obstructive, terrain fragile (anticoagulant) ; elle impose une prise en charge urgente.",
    AFU, saisie=unique("+Insuffisance rénale obstructive", "Néphropathie à IgA", "Pyélonéphrite", "Colique néphrétique simple")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("hemu-b-cai1", "260-13", "prises-en-charge", "Sonde de décaillotage", "single", 4,
    "Hématurie caillotante : sonde ?",
    ["Sonde 3 voies de gros calibre"],
    ["Lavage", "Décaillotage"],
    "Sonde",
    "Hématurie caillotante : voie veineuse, NFS, groupe, hémostase ; sonde urétrovésicale à 3 voies de gros calibre, décaillotage et lavage continu. Le cathéter sus-pubien est contre-indiqué (tumeur de vessie possible, risque d’essaimage). Puis bilan étiologique (uroscanner, cystoscopie).",
    CFU, saisie=unique("+Sonde 3 voies de gros calibre", "Cathéter sus-pubien", "Sonde 2 voies fine", "Étui pénien")))
C(Carte("hemu-b-cai2", "260-13", "prises-en-charge", "Cathéter sus-pubien", "single", 5,
    "Hématurie caillotante : pourquoi éviter le cathéter sus-pubien ?",
    ["Tumeur de vessie possible"],
    ["Essaimage", "Paroi"],
    "Contre-indication",
    "Le cathéter sus-pubien est contre-indiqué devant une hématurie : une tumeur de vessie est possible, avec risque d’essaimage pariétal.",
    AFU, saisie=unique("+Tumeur de vessie possible", "Risque de fausse route urétrale", "Inconfort du patient", "Coût")))
C(Carte("hemu-b-cai3", "260-13", "prises-en-charge", "Bilan de l’hématurie caillotante", "multiple", 4,
    "Hématurie caillotante : mesures initiales ?",
    ["Voie veineuse", "NFS et groupe", "Lavage vésical continu"],
    ["Anémie", "Rétention"],
    "Prise en charge",
    "Mesures initiales : voie veineuse, NFS, groupe-rhésus, hémostase, sonde 3 voies et lavage continu, adaptation des anticoagulants.",
    CFU, saisie=multiple("+Voie veineuse", "+NFS et groupe", "+Lavage vésical continu", "Cathéter sus-pubien", "Restriction hydrique")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("hemu-n-loc1", "260-04", "signes", "Hématurie selon la miction", "match", 5,
    "Associer chronologie de l’hématurie et origine",
    ["Associer"],
    ["Trois verres", "Miction"],
    "Origine",
    "Épreuve des trois verres : initiale = origine urétroprostatique ; terminale = origine vésicale ; totale = sans valeur localisatrice (rein, uretère ou vessie). Des caillots orientent vers une cause urologique ; ils sont absents dans les hématuries glomérulaires.",
    CFU, saisie=appariement(("Initiale", "Urétroprostatique"), ("Terminale", "Vésicale"), ("Totale", "Non localisatrice"))))
C(Carte("hemu-n-loc2", "260-04", "signes", "Caillots et hématurie", "single", 5,
    "Hématurie avec caillots : origine ?",
    ["Urologique"],
    ["Glomérule", "Urokinase"],
    "Orientation",
    "Des caillots orientent vers une cause urologique ; ils sont absents dans les hématuries glomérulaires (urokinase tubulaire).",
    CUEN, saisie=unique("+Urologique", "Glomérulaire", "Médicamenteuse", "Alimentaire")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("hemu-m-ex1", "260-05", "imagerie", "Hématurie : bilan urologique", "multiple", 4,
    "Hématurie macroscopique non glomérulaire : bilan urologique ?",
    ["Uroscanner", "Cystoscopie", "Cytologie urinaire"],
    ["Urothélium", "Temps excréteur"],
    "Bilan",
    "Bilan urologique d’une hématurie : scanner avec temps excréteur (uroscanner), cystoscopie, cytologie urinaire (tumeur urothéliale de haut grade) ; échographie si scanner contre-indiqué ; ECBU, hémostase si besoin. Bilan néphrologique si arguments glomérulaires.",
    AFU, saisie=multiple("+Uroscanner", "+Cystoscopie", "+Cytologie urinaire", "Biopsie rénale", "Scintigraphie osseuse")))
C(Carte("hemu-m-ex2", "260-05", "biologie", "Hématurie glomérulaire", "single", 5,
    "Hématurie avec protéinurie et HTA : orientation ?",
    ["Néphrologique"],
    ["Cylindres", "Hématies déformées"],
    "Orientation",
    "Arguments glomérulaires (protéinurie, HTA, insuffisance rénale, cylindres hématiques, hématies déformées, hématurie sans caillots) : bilan néphrologique, discuter la biopsie rénale.",
    CUEN, saisie=unique("+Néphrologique", "Urologique par cystoscopie", "Gynécologique", "Surveillance simple")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("hemu-l-img1", "260-06", "imagerie", "Uroscanner et hématurie", "match", 3,
    "Image et diagnostic : appariez.",
    ["Appariement"],
    ["Uroscanner", "Saignement"],
    "Images",
    "Exemples d’images en uroscanner : défect de la voie excrétrice supérieure (tumeur urothéliale), lacune vésicale (tumeur de vessie), masse rénale rehaussée (carcinome à cellules rénales), hypertrophie prostatique avec lobe médian ; calcul spontanément dense. L’échographie est souvent l’examen initial.",
    AFU, saisie=appariement(("Défect de la voie excrétrice supérieure", "Tumeur urothéliale"), ("Masse rénale rehaussée", "Carcinome à cellules rénales"), ("Lobe médian saillant", "Hypertrophie prostatique"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("hemu-a-mec1", "260-02", "mecanismes", "Mécanismes des hématuries", "match", 3,
    "Hématurie et mécanisme : appariez.",
    ["Appariement"],
    ["Rein", "Urine"],
    "Mécanismes",
    "Hématurie néphrologique glomérulaire : passage des hématies à travers une membrane basale lésée (inflammation, amincissement). Causes interstitielles : nécrose papillaire, néphropathie interstitielle. Causes vasculaires : infarctus rénal, thrombose veineuse. Hématurie urologique : saignement d’une lésion des voies excrétrices (tumeur, lithiase, infection).",
    CUEN, saisie=appariement(("Glomérulaire", "Membrane basale lésée"), ("Interstitielle", "Nécrose papillaire"), ("Vasculaire", "Infarctus rénal"), ("Urologique", "Tumeur des voies excrétrices"))))
C(Carte("hemu-a-mec2", "260-02", "mecanismes", "Hématurie glomérulaire", "multiple", 3,
    "Hématurie d’origine glomérulaire : arguments ?",
    ["Hématies déformées", "Cylindres hématiques", "Protéinurie associée"],
    ["Néphrologique", "Caillots"],
    "Orientation",
    "Origine glomérulaire : hématurie sans caillot, hématies déformées (acanthocytes), cylindres hématiques, protéinurie, HTA, insuffisance rénale. Origine urologique : caillots, hématies normales.",
    CUEN, saisie=multiple("+Hématies déformées", "+Cylindres hématiques", "+Protéinurie associée", "Caillots", "Douleur lombaire colique")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("hemu-c-arb1", "260-11", "biologie", "Hématurie : néphro ou uro", "match", 3,
    "Caractéristique de l’hématurie et orientation : appariez.",
    ["Appariement"],
    ["Urine", "Démarche"],
    "Orientation",
    "Hématurie avec caillots, terminale ou initiale : bilan urologique (uroscanner, cystoscopie). Hématurie totale sans caillots avec protéinurie, HTA, insuffisance rénale, cylindres hématiques ou contexte systémique : bilan néphrologique voire biopsie rénale.",
    CUEN, saisie=appariement(("Hématurie avec caillots", "Bilan urologique"), ("Cylindres hématiques", "Bilan néphrologique"), ("Hématies déformées", "Origine glomérulaire"))))
C(Carte("hemu-c-arb2", "260-11", "seuils", "Définition de l’hématurie microscopique", "unique", 2,
    "Hématurie microscopique : seuil à l’ECBU ?",
    ["≥ 10 hématies/mm³"],
    ["Urine", "Cytologie"],
    "Définition",
    "Hématurie microscopique : ECBU ≥ 10 hématies/mm³ (≥ 10 000/mL), après élimination d’une infection urinaire.",
    CUEN, saisie=unique("+≥ 10 hématies/mm³", "≥ 1 000 hématies/mm³", "≥ 1 hématie/mm³", "≥ 500 hématies/mm³")))
C(Carte("hemu-c-arb3", "260-11", "biologie", "Démarche devant une hématurie", "order", 3,
    "Hématurie : premières étapes ?",
    ["Confirmer par ECBU", "Éliminer une infection urinaire", "Orienter néphro ou uro"],
    ["Urine", "Démarche"],
    "Étapes",
    "Confirmer par ECBU (une bandelette positive ne suffit pas), éliminer une infection urinaire, puis orienter vers une origine glomérulaire (bilan néphrologique) ou urologique.",
    CUEN, saisie=ordre("Confirmer par ECBU", "Éliminer une infection urinaire", "Orienter néphro ou uro")))
C(Carte("hemu-c-arb4", "260-11", "signes", "Hématurie glomérulaire", "multiple", 3,
    "Hématurie : arguments pour une origine glomérulaire ?",
    ["Cylindres hématiques", "Protéinurie associée", "Absence de caillots"],
    ["Rein", "Glomérule"],
    "Arguments",
    "Origine glomérulaire : hématurie totale sans caillots, cylindres hématiques, hématies déformées, protéinurie, HTA, insuffisance rénale, contexte systémique.",
    CUEN, saisie=multiple("+Cylindres hématiques", "+Protéinurie associée", "+Absence de caillots", "Caillots vermiformes", "Hématurie terminale")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("hemu-p-asp1", "260-07", "signes", "Aspect des urines", "match", 3,
    "Aspect des urines et orientation : appariez.",
    ["Appariement"],
    ["Urine", "Couleur"],
    "Orientation",
    "Rouge vif avec caillots : origine urologique jusqu’à preuve du contraire. Urines « coca-cola » ou « bouillon sale » sans caillots : origine glomérulaire. Urines rouges sans hématies au culot (bandelette positive) : hémoglobinurie, myoglobinurie, betterave, rifampicine.",
    CUEN, saisie=appariement(("Rouge vif avec caillots", "Urologique"), ("Coca-cola sans caillots", "Glomérulaire"), ("Rouges sans hématies au culot", "Pigment non hématique"))))
C(Carte("hemu-p-eti2", "260-10", "prises-en-charge", "Hématurie sous anticoagulant", "unique", 3,
    "Hématurie macroscopique sous anticoagulant à dose efficace : conduite ?",
    ["Bilan urologique complet"],
    ["Urine", "Anticoagulation"],
    "Démarche",
    "Un traitement anticoagulant n’est pas une cause d’hématurie : il révèle une lésion qu’il faut rechercher (scanner, cystoscopie, cytologie).",
    CFU, saisie=unique("+Bilan urologique complet", "Arrêt de l’anticoagulant et surveillance", "Simple ECBU", "Bilan inutile si INR élevé")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("hemu-r2-cai1", "260-12", "prises-en-charge", "Hématurie caillotante", "multiple", 3,
    "Hématurie macroscopique caillotante : prise en charge initiale ?",
    ["Sonde vésicale double courant", "Irrigation", "Bilan étiologique", "Transfusion si besoin"],
    ["Urines", "Urgence"],
    "Urgence",
    "Hématurie caillotante : risque de rétention vésicale par caillots, d’anémie et de choc, surtout sur terrain fragile. Elle impose une prise en charge urgente : sonde vésicale double courant, décaillotage, irrigation continue, NFS et groupe, transfusion si besoin, arrêt ou adaptation des antithrombotiques, puis bilan étiologique.",
    CUEN, saisie=multiple("+Sonde vésicale double courant", "+Irrigation", "+Bilan étiologique", "+Transfusion si besoin", "Retour à domicile avec antalgique", "Cathétérisme sus-pubien d’emblée")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("hemu-w2-neph1", "260-09", "etiologies", "Hématuries néphrologiques", "match", 3,
    "Associer chaque hématurie glomérulaire à son indice.",
    ["Appariement"],
    ["Glomérule", "Urines"],
    "Étiologies",
    "Hématuries néphrologiques : maladie de Berger (néphropathie à IgA, hématurie macroscopique contemporaine d’une infection ORL), purpura rhumatoïde chez l’enfant (vascularite à IgA), syndrome d’Alport (liée au collagène IV, surdité, atteinte oculaire), maladie des membranes basales fines (familiale, bénigne), glomérulonéphrite post-infectieuse (complément abaissé).",
    CUEN, saisie=appariement(("Berger", "Hématurie lors d’une angine"), ("Alport", "Surdité et atteinte oculaire"), ("Post-infectieuse", "C3 abaissé"), ("Purpura rhumatoïde", "Enfant avec purpura des jambes"))))

# --- couverture 2026-12 (vague 30) ---
C(Carte("hemu-x2-cai1", "260-13", "prises-en-charge", "Hématurie caillotante", "truefalse", 2,
    "Hématurie caillotante : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Vessie", "Sang"],
    "Prise en charge",
    "Hématurie caillotante : sonde vésicale double courant, décaillotage et lavage continu ; correction d’une anémie (transfusion selon la tolérance) et d’un surdosage en anticoagulant. Le cathéter sus-pubien est contre-indiqué devant une hématurie (tumeur de vessie possible, risque d’essaimage pariétal).",
    CFU, saisie=vrai_faux("V Sonde double courant | Cathéter sus-pubien", "V Corriger un surdosage en anticoagulant | Augmenter l’anticoagulant", "V Essaimage pariétal possible | Pas de risque tumoral")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("hemu-z2-ac1", "260-10", "prises-en-charge", "Hématurie sous anticoagulant", "unique", 2,
    "Hématurie sous anticoagulant équilibré : interprétation ?",
    ["Lésion révélée à rechercher"],
    ["Urine", "Sang"],
    "Révélateur",
    "Un traitement anticoagulant n’est pas une cause d’hématurie à lui seul : il révèle une lésion qu’il faut rechercher (bilan urologique complet). Causes : tumeurs de vessie (tabac, amines aromatiques), du rein ou de la voie excrétrice supérieure, lithiase, infection, hypertrophie bénigne de la prostate, tuberculose urogénitale.",
    CUEN, saisie=unique("+Lésion révélée à rechercher", "Cause suffisante", "Arrêt et sans bilan", "Hématurie bénigne attendue sous traitement")))
C(Carte("hemu-z2-asp1", "260-07", "signes", "Aspect des urines", "match", 2,
    "Associer chaque aspect des urines à son origine.",
    ["Appariement"],
    ["Urine", "Sang"],
    "Aspect",
    "Hématurie rouge vif avec caillots : origine urologique jusqu’à preuve du contraire ; urines rouge foncé « bouillon sale » sans caillots : origine néphrologique (glomérulaire) ; sang à la miction sans urine (urétrorragie) : origine urétrale ; urines rouges sans hématies au culot : fausse hématurie (myoglobine, betterave, rifampicine).",
    CFU, saisie=appariement(("Rouge vif avec caillots", "Urologique"), ("Bouillon sale sans caillots", "Glomérulaire"), ("Sang sans miction", "Urétrorragie"), ("Culot sans hématies", "Fausse hématurie"))))

# --- couverture 2026-12 (vague 33) ---
C(Carte("hemu-a3-fp1", "260-01", "biologie", "Bandelette : faux positifs d’hématurie", "multiple", 2,
    "Bandelette positive pour le sang : causes de faux positifs ?",
    ["Myoglobinurie", "Hémoglobinurie", "Antiseptiques oxydants"],
    ["Urines", "Rouge"],
    "Faux",
    "Hématurie : présence de sang en quantité anormale dans les urines (> 10 000 hématies/mL ou > 10/mm³ au compte d’Addis) ; macroscopique (urines rosées à rouges) ou microscopique. Bandelette : faux positifs (myoglobinurie, hémoglobinurie, antiseptiques oxydants) : confirmer par examen cytologique urinaire.",
    CUEN, saisie=multiple("+Myoglobinurie", "+Hémoglobinurie", "+Antiseptiques oxydants", "Betteraves", "Rifampicine")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("hemu-b3-grav1", "260-12", "signes", "Hématurie caillotante : gravité", "multiple", 2,
    "Hématurie caillotante : éléments imposant l’hospitalisation ?",
    ["Rétention aiguë d’urine", "Anémie mal tolérée", "Terrain fragile"],
    ["Hématurie", "Urgence"],
    "Gravité",
    "Hématurie macroscopique caillotante : elle impose une prise en charge urgente ; gravité : rétention aiguë d’urine par caillotage, anémie aiguë ou mauvaise tolérance hémodynamique, insuffisance rénale par caillotage bilatéral, terrain fragile ; sonde vésicale double courant avec lavage, adaptation des antithrombotiques.",
    CFU, saisie=multiple("+Rétention aiguë d’urine", "+Anémie mal tolérée", "+Terrain fragile", "Brûlures mictionnelles", "Urines foncées après betteraves")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("hemu-d3-loc1", "260-04", "signes", "Hématurie : valeur localisatrice", "match", 1,
    "Chronologie de l’hématurie et origine : appariez.",
    ["Appariement"],
    ["Urine", "Sang"],
    "Origine",
    "Valeur localisatrice de l’hématurie macroscopique (épreuve des trois verres) : initiale → urètre ou prostate (cervico-prostatique) ; terminale → vessie ; totale → toute la voie excrétrice, rein ou vessie si abondante ; caillots → origine urologique (non glomérulaire) ; hématurie glomérulaire : sans caillots, couleur coca-cola.",
    CFU, saisie=appariement(("Initiale", "Urètre ou prostate"), ("Terminale", "Vessie"), ("Totale", "Rein ou voie excrétrice"))))

# --- couverture 2026-12 (vague 38) ---
C(Carte("hemu-f3-cyst1", "260-10", "imagerie", "Hématurie : bilan urologique", "multiple", 2,
    "Hématurie macroscopique de l’adulte : bilan urologique ?",
    ["Cystoscopie", "Uroscanner", "Cytologie urinaire"],
    ["Urines", "Vessie"],
    "Bilan",
    "Hématurie urologique de l’adulte : tumeurs de vessie (fumeur, amines aromatiques) et du rein, lithiase, infection, HBP, tuberculose, bilharziose ; bilan : ECBU, cytologie urinaire, uroscanner (haut appareil), cystoscopie (vessie) ; une hématurie sous anticoagulant impose le même bilan (lésion révélée).",
    AFU, saisie=multiple("+Cystoscopie", "+Uroscanner", "+Cytologie urinaire", "Biopsie rénale en première intention", "Électromyogramme")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("hemu-g3-cyst1", "260-01", "imagerie", "Hématurie macroscopique : bilan urologique", "multiple", 2,
    "Hématurie macroscopique isolée chez un fumeur : examens ?",
    ["Cystoscopie", "Uroscanner", "Cytologie urinaire"],
    ["Urine", "Tumeur"],
    "Bilan",
    "Hématurie macroscopique sans cause évidente : rechercher un cancer urothélial (surtout fumeur, > 50 ans, exposition professionnelle) : cytologie urinaire, uroscanner, cystoscopie ; ECBU pour éliminer une infection ; caillots : sondage à double courant.",
    AFU, saisie=multiple("+Cystoscopie", "+Uroscanner", "+Cytologie urinaire", "Scintigraphie rénale", "Électromyogramme")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("hemu-i3-cail1", "260-12", "prises-en-charge", "Hématurie caillotante : gravité", "multiple", 2,
    "Urines rouges avec caillots : éléments imposant l’urgence ?",
    ["Rétention vésicale par caillots", "Mauvaise tolérance hémodynamique", "Insuffisance rénale par caillotage bilatéral"],
    ["Vessie", "Sang"],
    "Gravité",
    "Gravité d’une hématurie caillotante : rétention vésicale par caillots, mauvaise tolérance hémodynamique, anémie, insuffisance rénale par caillotage bilatéral ; prise en charge urgente : sonde double courant, décaillotage, lavage, adaptation des antithrombotiques.",
    AFU, saisie=multiple("+Rétention vésicale par caillots", "+Mauvaise tolérance hémodynamique", "+Insuffisance rénale par caillotage bilatéral", "Brûlures mictionnelles isolées", "Urines troubles sans sang")))
C(Carte("hemu-i3-bil1", "260-05", "imagerie", "Hématurie : bilan", "multiple", 2,
    "Hématurie macroscopique d’origine urologique : bilan ?",
    ["Scanner avec temps excréteur", "Cystoscopie", "Cytologie urinaire"],
    ["Vessie", "Sang"],
    "Bilan",
    "Bilan urologique d’une hématurie : uroscanner (scanner avec temps excréteur), échographie si scanner contre-indiqué, cystoscopie, cytologie urinaire (tumeur urothéliale de haut grade) ; créatininémie ; bilan néphrologique si arguments glomérulaires (protéinurie, HTA, hématies déformées) : discuter la biopsie rénale.",
    AFU, saisie=multiple("+Scanner avec temps excréteur", "+Cystoscopie", "+Cytologie urinaire", "Scintigraphie osseuse", "Coloscopie")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("hemu-k3-orig1", "260-07", "signes", "Hématurie macroscopique : orientation", "match", 2,
    "Associer chaque hématurie à son origine probable",
    ["Appariement"],
    ["Urine", "Sang"],
    "Origine",
    "Une hématurie macroscopique rouge vif avec caillots est d’origine urologique jusqu’à preuve du contraire (tumeur de vessie chez le fumeur, cancer du rein, lithiase, infection, prostate) ; initiale : origine urétrale ou prostatique ; totale sans caillot avec protéinurie, HTA, cylindres hématiques : origine néphrologique.",
    AFU, saisie=appariement(("Hématurie initiale", "Urètre ou prostate"), ("Hématurie avec caillots chez un fumeur", "Tumeur de vessie"), ("Hématurie avec protéinurie et HTA", "Glomérulopathie"), ("Hématurie avec colique néphrétique", "Lithiase"))))

# --- couverture 2026-12 (vague 44) ---
C(Carte("hemu-l3-def1", "260-01", "seuils", "Hématurie : définition", "truefalse", 2,
    "Définition de l’hématurie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Urine", "Sang"],
    "Définition",
    "Hématurie microscopique si ≥ 10 000 hématies/mL à l’examen cytologique urinaire (> 10/mm³ ; compte d’Addis > 10/mm³) ; macroscopique : urines rosées à rouges ; la bandelette positive doit être confirmée par l’examen cytologique ; ECBU pour éliminer une infection ; hématurie macroscopique sans cause évidente : rechercher un cancer urothélial (cystoscopie, uroscanner) ; caillotage : sondage à double courant.",
    CUEN, saisie=vrai_faux("V Microscopique : ≥ 10 000 hématies/mL | Microscopique : ≥ 1 000 hématies/mL", "V Bandelette positive à confirmer | Bandelette positive suffisante", "F Hématurie macroscopique inexpliquée : surveillance simple | Hématurie macroscopique inexpliquée : recherche d’un cancer urothélial")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("hemu-m3-eti1", "260-10", "etiologies", "Hématurie : étiologies urologiques", "truefalse", 2,
    "Étiologies des hématuries urologiques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Urine", "Sang"],
    "Étiologies",
    "Hématuries urologiques de l’adulte : tumeur de vessie (tabac, expositions professionnelles aux amines aromatiques), tumeur de la voie excrétrice supérieure, cancer du rein, lithiase, infection, hypertrophie bénigne de la prostate (diagnostic d’élimination), tuberculose urogénitale ; enfant : une masse abdominale avec hématurie évoque un néphroblastome ; un traitement anticoagulant n’est pas une cause d’hématurie : une hématurie sous anticoagulant impose le même bilan.",
    AFU, saisie=vrai_faux("V Amines aromatiques : tumeur de vessie | Amines aromatiques : lithiase rénale", "V Sous anticoagulant : bilan complet | Sous anticoagulant : simple arrêt du traitement", "F HBP : premier diagnostic retenu | HBP : diagnostic d’élimination")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("hemu-n3-exa1", "260-05", "imagerie", "Hématurie : examens", "match", 2,
    "Associer chaque situation d’hématurie à l’examen adapté",
    ["Appariement"],
    ["Urines", "Sang"],
    "Examens",
    "Bilan urologique d’une hématurie macroscopique : uroscanner (scanner avec temps excréteur), cystoscopie (tumeur urothéliale de haut grade), cytologie urinaire ; échographie si scanner contre-indiqué ; bilan néphrologique si arguments glomérulaires (protéinurie, hématurie avec cylindres ou hématies déformées, HTA, créatininémie) : discuter la biopsie rénale ; hémostase si besoin.",
    AFU, saisie=appariement(("Exploration du haut appareil", "Uroscanner"), ("Exploration vésicale", "Cystoscopie"), ("Hématies déformées et protéinurie", "Biopsie rénale discutée"), ("Insuffisance rénale sévère", "Échographie"))))

# --- couverture 2026-12 (vague 52) ---
C(Carte("hemu-t3-hb1", "260-03", "biologie", "Bandelette positive, culot négatif", "unique", 2,
    "Bandelette positive pour le sang, culot urinaire sans hématies : orientation ?",
    ["Hémoglobinurie ou myoglobinurie"],
    ["Urines", "Sang"],
    "Orientation",
    "Diagnostic d’une hématurie : confirmation au culot ou à l’ECBU (≥ 10 hématies/mm³ ou 10 000/mL), car la bandelette détecte aussi l’hémoglobine (hémoglobinurie d’une hémolyse intravasculaire) et la myoglobine ; éliminer un saignement génital, les urines colorées ; examen cytologique urinaire si suspicion de tumeur.",
    CUEN, saisie=unique("+Hémoglobinurie ou myoglobinurie", "Hématurie glomérulaire", "Cancer urothélial de la vessie", "Lithiase urinaire obstructive bilatérale")))
C(Carte("hemu-t3-ecbu1", "260-11", "biologie", "Hématurie : confirmation", "unique", 2,
    "Bandelette positive pour le sang : examen pour confirmer l’hématurie ?",
    ["ECBU avec compte des hématies"],
    ["Urines", "Confirmation"],
    "Confirmation",
    "Arbre diagnostique : une bandelette positive ne suffit pas, confirmation par ECBU avec compte des hématies ; puis orientation : urologique (troubles mictionnels, caillots, hématurie totale : uroscanner, cystoscopie) ou néphrologique (protéinurie, cylindres, contexte systémique, HTA) qui mènent au bilan néphrologique voire à la biopsie rénale.",
    CUEN, saisie=unique("+ECBU avec compte des hématies", "Cystoscopie sous anesthésie générale", "Uroscanner avec temps excrétoire", "Biopsie rénale")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-260-01", "260-03", "signes", "Hématurie", "unique", 4,
    "Urines rouges, bandelette négative pour le sang : que chercher ?",
    ["Aliment ou médicament colorant"],
    ["Betterave", "Pas d’hématie"],
    "Sémiologie",
    "Betterave, rifampicine, métronidazole colorent les urines sans hématurie.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Aliment ou médicament colorant", "Caillot dans l’uretère", "Tumeur de vessie débutante", "Glomérulonéphrite récente")))
C(Carte("v70-260-02", "260-03", "signes", "Hématurie", "unique", 4,
    "Hématurie en fin de miction : quelle origine ?",
    ["Vessie"],
    ["Épreuve des trois verres", "Terminale"],
    "Sémiologie",
    "Initiale : urètre ou prostate ; terminale : vessie ; totale : rein ou saignement abondant.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Vessie", "Urètre antérieur", "Rein droit seul", "Uretère proximal")))
C(Carte("v70-260-03", "260-03", "signes", "Hématurie", "unique", 4,
    "Hématurie au début de la miction : quelle origine ?",
    ["Urètre ou prostate"],
    ["Premier verre", "Initiale"],
    "Sémiologie",
    "Hématurie initiale : lésion urétroprostatique.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Urètre ou prostate", "Rein et bassinet", "Vessie seule", "Uretère distal")))
C(Carte("v70-260-04", "260-08", "biologie", "Bandelette urinaire", "unique", 4,
    "Bandelette : que révèlent des nitrites positifs ?",
    ["Entérobactéries"],
    ["Nitrate réductase", "Stase d’au moins 4 h"],
    "Biologie",
    "Les entérobactéries transforment les nitrates en nitrites ; cocci à Gram positif et Pseudomonas non.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Entérobactéries", "Staphylocoque saprophyte", "Entérocoque", "Candida")))
C(Carte("v70-260-05", "260-08", "biologie", "Bandelette urinaire", "unique", 5,
    "Photographie de bandelette : sang et protéines à 3 croix, quelle orientation ?",
    ["Glomérulaire"],
    ["Néphrologue", "Cylindres hématiques"],
    "Biologie",
    "L’association hématurie et protéinurie abondante oriente vers une glomérulopathie.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Glomérulaire", "Lithiasique simple", "Prostatique", "Vésicale tumorale")))
C(Carte("v70-260-06", "260-09", "etiologies", "Hématurie", "unique", 5,
    "Hématurie avec douleurs du flanc et gros reins bosselés : quelle maladie ?",
    ["Polykystose rénale"],
    ["Autosomique dominante", "Kystes hépatiques"],
    "Étiologie",
    "La rupture d’un kyste dans les voies urinaires donne une hématurie macroscopique.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Polykystose rénale", "Néphropathie diabétique", "Reflux vésico-urétéral", "Sténose artérielle")))
C(Carte("v70-260-07", "260-09", "etiologies", "Hématurie", "unique", 4,
    "Hématurie et hémoptysie avec insuffisance rénale : quel syndrome ?",
    ["Pneumorénal"],
    ["ANCA, anti-MBG", "Urgence"],
    "Étiologie",
    "Syndrome pneumorénal : vascularites à ANCA, Goodpasture, lupus.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Pneumorénal", "Néphrotique", "Hépatorénal", "Cardiorénal")))
C(Carte("v70-260-08", "260-12", "prises-en-charge", "Hématurie", "unique", 5,
    "Caillots vésicaux : pourquoi pas une sonde à simple courant ?",
    ["Lavage continu impossible"],
    ["Trois voies", "Décaillotage"],
    "Prise en charge",
    "La sonde à double courant (3 voies) permet d’irriguer après décaillotage manuel.",
    ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org"), saisie=unique("+Lavage continu impossible", "Risque de fausse route", "Calibre trop gros", "Allergie au latex")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-260-09", "260-03", "signes", "Hématurie", "unique", 6,
    "Hématurie avec cylindres hématiques : quelle origine ?",
    ["Glomérulaire"],
    ["Hématies déformées", "Protéinurie"],
    "Sémiologie",
    "L’absence de caillots va dans le même sens.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Glomérulaire", "Rénale tumorale", "Prostatique", "Urétrale")))
C(Carte("v70-260-10", "260-08", "biologie", "Bandelette urinaire", "unique", 6,
    "Bandelette : que détecte la plage « leucocytes » ?",
    ["Estérase"],
    ["Enzyme des neutrophiles", "Seuil 10⁴/mL"],
    "Biologie",
    "Une neutropénie peut la rendre négative.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Estérase", "Hémoglobine", "Uréase", "Glucose oxydase")))
C(Carte("v70-260-11", "260-08", "biologie", "Bandelette urinaire", "unique", 7,
    "Bandelette : quelle vitamine à forte dose fausse la case « sang » ?",
    ["Vitamine C"],
    ["Faux négatif", "Pouvoir réducteur"],
    "Nutrition",
    "Elle masque aussi le glucose.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Vitamine C", "Folates", "Vitamine B12", "Vitamine K")))
C(Carte("v70-260-12", "260-12", "prises-en-charge", "Hématurie caillotante", "unique", 7,
    "Caillots vésicaux : quel liquide de lavage utiliser ?",
    ["Sérum physiologique"],
    ["Stérile, en continu", "Bilan entrées-sorties"],
    "Prise en charge",
    "Décaillotage manuel à la seringue avant l’irrigation.",
    ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org"), saisie=unique("+Sérum physiologique", "Glucosé à 30 %", "Alcool dilué", "Bétadine pure")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-260-13", "260-09", "etiologies", "Hématurie", "unique", 8,
    "Hématurie familiale sans surdité, rein stable : quelle anomalie ?",
    ["Membranes basales fines"],
    ["Hétérozygotie COL4A3 ou A4", "Bénigne en général"],
    "Étiologie",
    "Surveiller quand même tension et protéinurie.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Membranes basales fines", "Dépôts d’IgA", "Kystes rénaux", "Croissants épithéliaux")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-260-14", "260-06", "imagerie", "Hématurie", "unique", 7,
    "Hématurie : quelle image donne un caillot dans la voie excrétrice au scanner ?",
    ["Lacune qui se déplace"],
    ["Densité spontanée 50 à 70 UH", "Contrôle à distance"],
    "Imagerie",
    "Une tumeur, elle, reste fixe et prend le contraste.",
    ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org"), saisie=unique("+Lacune qui se déplace", "Masse fixe rehaussée", "Kyste cortical", "Niveau gazeux")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-260-15", "260-01", "etiologies", "Hématurie", "unique", 7,
    "Urines rouges sans hématurie : quel antituberculeux ?",
    ["Rifampicine"],
    ["Larmes orangées", "Bandelette négative"],
    "Étiologie",
    "Betterave également.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Rifampicine", "Isoniazide", "Éthambutol", "Pyrazinamide")))
C(Carte("v70-260-16", "260-03", "signes", "Hématurie", "unique", 7,
    "Épreuve des trois verres : le sang dans tous les verres : quelle origine ?",
    ["Rénale"],
    ["Hématurie totale", "Pas de topographie basse"],
    "Sémiologie",
    "Sang total : haut appareil ou vessie abondante.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Rénale", "Urétrale", "Méatique", "Vaginale")))
C(Carte("v70-260-17", "260-07", "signes", "Hématurie", "unique", 7,
    "Urines brunes « Coca-Cola » avec œdèmes : quelle origine ?",
    ["Glomérulaire"],
    ["Sans caillot", "Protéinurie"],
    "Sémiologie",
    "Hémoglobine oxydée.",
    ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org"), saisie=unique("+Glomérulaire", "Urétrale", "Vésicale", "Urétérale")))
C(Carte("v70-260-18", "260-12", "sante-publique", "Hématurie", "unique", 7,
    "Globe sur caillots : quel geste avant de poser le lavage ?",
    ["Décaillotage à la seringue"],
    ["Sonde de gros calibre", "Vider la vessie"],
    "Santé publique",
    "Bloc si échec.",
    ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org"), saisie=unique("+Décaillotage à la seringue", "Cystectomie", "Sondage urétéral", "Embolisation")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-260-19", "260-04", "signes", "Hématurie", "unique", 7,
    "Épreuve des trois verres : hématurie au premier verre seul, quelle origine ?",
    ["Urétrale"],
    ["Initiale", "Chez l’homme : prostate aussi"],
    "Sémiologie",
    "Dernier verre : vessie.",
    ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org"), saisie=unique("+Urétrale", "Vésicale", "Rénale", "Urétérale")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-260-20", "260-02", "signes", "Hématurie", "unique", 7,
    "Hématies déformées aux urines : quel type précis signe l’origine glomérulaire ?",
    ["Acanthocytes"],
    ["Anneau avec bourgeons", "> 5 %"],
    "Sémiologie",
    "Microscope à contraste de phase.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Acanthocytes", "Schizocytes", "Drépanocytes", "Sphérocytes")))
C(Carte("v71-260-01", "260-07", "signes", "Caillots dans l’urine", "unique", 3,
    "Hématurie avec caillots : d’où vient le sang ?",
    ["Voies urinaires"],
    ["Urologue", "Cystoscopie"],
    "Origine",
    "Un glomérule ne fait pas de caillots car l’urokinase les dissout.",
    ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org"), saisie=unique("+Voies urinaires", "Glomérules", "Tubules", "Foie")))
C(Carte("v71-260-02", "260-07", "etiologies", "Rouge sans hématies", "unique", 4,
    "Urines rouges sans aucune hématie au microscope : comment l’appelle-t-on ?",
    ["Fausse hématurie"],
    ["Betterave, rifampicine", "Myoglobine"],
    "Nom",
    "Bandelette positive sans hématies : myoglobine ou hémoglobine libre.",
    ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org"), saisie=unique("+Fausse hématurie", "Hématurie microscopique", "Pyurie", "Chylurie")))
C(Carte("v71-260-03", "260-07", "signes", "Urines foncées", "unique", 5,
    "Urines « thé » sans caillot avec protéinurie : quelle origine ?",
    ["Glomérulaire"],
    ["Hématies déformées, cylindres", "Avis néphrologique"],
    "Origine",
    "Un mal de gorge deux jours avant évoque une néphropathie à IgA.",
    ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org"), saisie=unique("+Glomérulaire", "Vésicale", "Prostatique", "Urétrale")))
C(Carte("v71-260-04", "260-07", "etiologies", "Fumeur et sang", "unique", 3,
    "Fumeur qui urine rouge sans douleur : quel cancer chercher ?",
    ["Tumeur de vessie"],
    ["Cystoscopie, cytologie", "Colorants"],
    "Cancer",
    "Une seule hématurie macroscopique suffit, même sous anticoagulant.",
    ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org"), saisie=unique("+Tumeur de vessie", "Tumeur du testicule", "Tumeur de la verge", "Tumeur de la surrénale")))
C(Carte("v71-260-05", "260-01", "signes", "Rouge ou invisible", "unique", 2,
    "Que signifie le mot hématurie ?",
    ["Présence anormale de sang dans l’urine"],
    ["Plus de 10 hématies par mm³", "Macroscopique ou microscopique"],
    "Définition",
    "La bandelette doit être confirmée par un examen direct.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Présence anormale de sang dans l’urine", "Émission de pus par l’urètre", "Coloration rouge due aux aliments", "Fuite de protéines par le rein")))
C(Carte("v71-260-06", "260-01", "etiologies", "Larmes et urines orange", "unique", 3,
    "Quel antibiotique colore urines, larmes et lentilles en orangé ?",
    ["Rifampicine"],
    ["Prévenir le patient", "Bandelette négative"],
    "Médicament",
    "Il est aussi un puissant inducteur enzymatique.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Rifampicine", "Isoniazide", "Pyrazinamide", "Éthambutol")))
C(Carte("v71-260-07", "260-12", "prises-en-charge", "Trois voies, un seau", "unique", 1,
    "Lavage vésical continu sur sonde à trois voies : avec quel liquide ?",
    ["Sérum physiologique"],
    ["Isotonique", "Jusqu’aux urines claires"],
    "Liquide",
    "L’eau pure ferait lyser les globules rouges.",
    ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org"), saisie=unique("+Sérum physiologique", "Glucosé à 30 %", "Bicarbonate concentré", "Eau distillée")))
C(Carte("v71-260-08", "260-12", "complications", "Uretères bouchés par le sang", "unique", 2,
    "Caillots dans les deux uretères : quelle conséquence sur le rein ?",
    ["Insuffisance rénale obstructive"],
    ["Dilatation à l’échographie", "Drainage en urgence"],
    "Conséquence",
    "Dériver les urines fait repartir la diurèse.",
    ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org"), saisie=unique("+Insuffisance rénale obstructive", "Syndrome néphrotique", "Tubulopathie toxique", "Glomérulonéphrite aiguë")))
C(Carte("v71-260-09", "260-12", "prises-en-charge", "Avant d’ouvrir le robinet", "unique", 3,
    "Vessie pleine de caillots : quel geste précède le lavage continu ?",
    ["Décaillotage à la seringue"],
    ["Aspirations répétées", "Grosse sonde rigide"],
    "Geste",
    "Sinon le liquide s’accumule et la vessie se rompt.",
    ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org"), saisie=unique("+Décaillotage à la seringue", "Clampage de la sonde", "Massage sus-pubien", "Injection d’héparine")))
C(Carte("v71-260-10", "260-11", "signes", "Rouge ne veut pas dire sang", "unique", 1,
    "Bandelette positive pour le sang : que faire avant tout bilan d’hématurie ?",
    ["Confirmer la présence d’hématies"],
    ["Examen cytologique", "Seuil 10 par mm³"],
    "Étape",
    "Un ECBU la chiffre par mm³.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Confirmer la présence d’hématies", "Demander d’emblée une cystoscopie", "Doser le PSA", "Programmer un scanner")))
C(Carte("v71-260-11", "260-11", "etiologies", "La betterave d’hier soir", "unique", 1,
    "Urines roses, aucun sang au test : quelle cause évoquer ?",
    ["Coloration alimentaire ou médicamenteuse"],
    ["Betterave", "Rifampicine"],
    "Cause",
    "La rifampicine en est un exemple.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Coloration alimentaire ou médicamenteuse", "Tumeur de vessie", "Cystite hémorragique", "Glomérulonéphrite")))
C(Carte("v71-260-12", "260-11", "seuils", "Au-delà, penser au glomérule", "unique", 3,
    "Hématurie microscopique : quel rapport protéinurique fait appeler le néphrologue ?",
    ["> 0,5 g/g de créatinine"],
    ["Cylindres hématiques", "Sans caillots"],
    "Seuil",
    "Des cylindres hématiques vont dans le même sens.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+> 0,5 g/g de créatinine", "> 0,05 g/g de créatinine", "> 5 g/g de créatinine", "< 0,15 g/g de créatinine")))
C(Carte("v71-260-13", "260-07", "etiologies", "Des caillots parlants", "unique", 1,
    "Hématurie terminale avec caillots : quelle famille de causes ?",
    ["Urologique"],
    ["Uroscanner et cystoscopie", "Pas de cylindres"],
    "Origine",
    "Les maladies glomérulaires ne donnent pas de caillots.",
    ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org"), saisie=unique("+Urologique", "Néphrologique", "Hématologique", "Alimentaire")))
C(Carte("v71-260-14", "260-07", "mecanismes", "En aval du glomérule", "unique", 2,
    "Caillots à la miction : à quel niveau de l’appareil excréteur saigne-t-il ?",
    ["Voies urinaires"],
    ["Urokinase dépassée", "Bassinet, uretère, vessie"],
    "Siège",
    "Le glomérule, lui, donne des urines « coca-cola ».",
    ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org"), saisie=unique("+Voies urinaires", "Glomérule", "Tubule proximal", "Artériole afférente")))
C(Carte("v71-260-15", "260-03", "biologie", "Du sang sans globules", "unique", 2,
    "Sang à trois croix sur la bandelette, aucun globule rouge au microscope : que suspecter ?",
    ["Hémoglobinurie ou myoglobinurie"],
    ["Peroxydase", "CPK et haptoglobine à doser"],
    "Piste",
    "La bandelette réagit à l’hème, quelle que soit son origine.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Hémoglobinurie ou myoglobinurie", "Infection urinaire ou calcul", "Règles ou effort", "Cystite ou tumeur")))
C(Carte("v71-260-16", "260-03", "etiologies", "Une fausse alerte rouge", "unique", 1,
    "Betterave, rifampicine : que faut-il chercher à l’interrogatoire ?",
    ["Aliment ou médicament colorant"],
    ["Betterave", "Rifampicine"],
    "Explication",
    "La betterave et la rifampicine en sont les exemples classiques.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Aliment ou médicament colorant", "Glomérulonéphrite ou lithiase", "Tumeur ou polype", "Hémolyse ou rhabdomyolyse")))
C(Carte("v71-260-17", "260-03", "signes", "Le dernier jet", "unique", 1,
    "Sang en fin de jet : quel organe suspecter ?",
    ["Vessie"],
    ["Cystoscopie", "Tumeur ou cystite"],
    "Organe",
    "Chez un fumeur, il faut faire une cystoscopie.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Vessie", "Urètre", "Rein", "Prostate")))
C(Carte("v71-260-18", "260-03", "signes", "Le premier jet", "unique", 1,
    "Hématurie initiale : quelle partie de l’appareil urinaire saigne ?",
    ["Urètre ou prostate"],
    ["Premier jet teinté", "Sondage traumatique"],
    "Origine",
    "Le premier jet balaie la partie basse des voies urinaires.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Urètre ou prostate", "Rein ou bassinet", "Vessie ou trigone", "Uretère ou glomérule")))
C(Carte("v71-260-19", "260-03", "biologie", "Des moules de tubules", "unique", 1,
    "Cylindres de globules rouges dans l’urine : quelle origine au saignement ?",
    ["Glomérulaire"],
    ["Hématies déformées", "Protéinurie associée"],
    "Origine",
    "Les hématies se moulent dans les tubules du rein.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Glomérulaire", "Vésicale", "Prostatique", "Lithiasique")))
C(Carte("v71-260-20", "260-03", "signes", "Trois verres rouges", "unique", 1,
    "Hématurie totale, du début à la fin du jet : quelle origine évoquer ?",
    ["Rénale"],
    ["Sang mêlé à l’urine", "Saignement en amont"],
    "Origine",
    "Un saignement abondant de la vessie donne parfois le même aspect.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Rénale", "Urétrale", "Prostatique", "Méatique")))
C(Carte("v71-260-21", "260-09", "maladies", "Un rhume et des urines foncées", "unique", 1,
    "Urines rouges un à deux jours après un rhume : quelle glomérulopathie ?",
    ["Néphropathie à IgA"],
    ["Complément normal", "Récidives à chaque infection"],
    "Diagnostic",
    "C’est la glomérulonéphrite primitive la plus fréquente.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Néphropathie à IgA", "Glomérulonéphrite aiguë post-streptococcique", "Néphropathie diabétique", "Glomérulonéphrite extramembraneuse")))
C(Carte("v71-260-22", "260-09", "maladies", "Des oreilles et des reins", "unique", 2,
    "Collagène IV muté, oncle dialysé, garçon malentendant : quelle maladie ?",
    ["Syndrome d’Alport"],
    ["Liée à l’X le plus souvent", "Atteinte de l’œil"],
    "Diagnostic",
    "La transmission est liée à l’X dans la plupart des familles.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Syndrome d’Alport", "Maladie de Berger", "Polykystose récessive", "Néphronophtise")))
C(Carte("v71-260-23", "260-09", "maladies", "Des reins trop gros", "unique", 1,
    "Reins de 18 cm remplis de kystes, mère dialysée : quelle maladie ?",
    ["Polykystose rénale"],
    ["Transmission dominante", "Anévrisme cérébral parfois"],
    "Diagnostic",
    "Elle conduit souvent à la dialyse vers 60 ans.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Polykystose rénale", "Hydronéphrose bilatérale", "Cancer du rein", "Reins en éponge")))
C(Carte("v71-260-24", "260-09", "maladies", "Sang en haut, sang en bas", "unique", 2,
    "Crachats rouges et créatinine qui double en une semaine : quel syndrome ?",
    ["Pneumorénal"],
    ["Vascularite à ANCA ou Goodpasture", "Urgence thérapeutique"],
    "Syndrome",
    "ANCA et anticorps anti-MBG se dosent en urgence.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Pneumorénal", "Néphrotique", "Hépatorénal", "Cardiorénal")))
C(Carte("v71-260-25", "260-09", "maladies", "Une bandelette de famille", "unique", 3,
    "Hématurie microscopique chez une mère et ses deux enfants, rein normal : quelle anomalie glomérulaire ?",
    ["Membranes basales fines"],
    ["Audition normale", "Bon pronostic"],
    "Anomalie",
    "Le pronostic est bon dans la grande majorité des cas.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Membranes basales fines", "Croissants épithéliaux", "Dépôts d’IgA", "Nodules mésangiaux")))
C(Carte("v71-260-26", "260-08", "biologie", "Une transformation chimique", "unique", 1,
    "Quelles bactéries réduisent les nitrates urinaires ?",
    ["Entérobactéries"],
    ["E. coli surtout", "Urines stagnantes quatre heures"],
    "Bactéries",
    "Un résultat négatif n’élimine donc pas toute infection.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Entérobactéries", "Entérocoques", "Staphylocoques saprophytes", "Streptocoques")))
C(Carte("v71-260-27", "260-08", "biologie", "Deux cases virent ensemble", "unique", 1,
    "Protéinurie et hématurie associées sur une bandelette : quel étage du rein incriminer ?",
    ["Glomérulaire"],
    ["Cylindres hématiques", "Biopsie à discuter"],
    "Origine",
    "On complète par un examen du culot et un dosage des protéines.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Glomérulaire", "Tubulaire", "Urétéral", "Vésical")))
C(Carte("v71-260-28", "260-08", "biologie", "Une enzyme témoin", "unique", 2,
    "Leucocyturie sur bandelette : quelle enzyme réagit ?",
    ["Estérase"],
    ["Polynucléaires même lysés", "Valeur prédictive négative forte"],
    "Enzyme",
    "Elle reste détectable même si les cellules sont détruites.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Estérase", "Peroxydase", "Uréase", "Catalase")))
C(Carte("v71-260-29", "260-08", "biologie", "Trop de comprimés effervescents", "unique", 3,
    "Fausse négativité de la bandelette pour l’hématurie : quel supplément en est la cause ?",
    ["Vitamine C"],
    ["Effet réducteur", "Agrumes en excès"],
    "Supplément",
    "Son pouvoir réducteur bloque la réaction colorée.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Vitamine C", "Vitamine D", "Magnésium", "Fer")))
C(Carte("v71-260-30", "260-08", "biologie", "Rouge sans globules", "unique", 2,
    "CPK à 60 000 UI/L, urines foncées sans globules : quelle explication ?",
    ["Myoglobinurie"],
    ["CPK très élevées", "Rhabdomyolyse"],
    "Explication",
    "Les CPK sont très élevées.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 260, hématurie", "https://www.cuen.fr"), saisie=unique("+Myoglobinurie", "Glomérulonéphrite", "Cystite", "Calcul urétéral")))
C(Carte("v71-260-31", "260-04", "signes", "Ni cylindre ni protéine", "unique", 2,
    "Sang rouge avec caillots dans les urines, sans protéinurie : quelle origine ?",
    ["Urologique"],
    ["Hématies régulières", "Uroscanner et cystoscopie"],
    "Origine",
    "L’hématurie du glomérule ne caillote pas.",
    ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org"), saisie=unique("+Urologique", "Glomérulaire", "Hématologique", "Tubulaire")))
C(Carte("v71-260-32", "260-04", "signes", "Seulement au début du jet", "unique", 2,
    "Sang au tout début de la miction, urines claires ensuite : quelle origine ?",
    ["Urétrale"],
    ["Premier verre seul teinté", "Prostate également possible"],
    "Siège",
    "La fin de miction sanglante oriente vers la vessie.",
    ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org"), saisie=unique("+Urétrale", "Rénale", "Urétérale", "Vésicale")))
C(Carte("v71-260-33", "260-06", "imagerie", "L’image qui bouge", "unique", 7,
    "Uroscanner au temps excréteur : caillot ou tumeur, quel aspect plaide pour le premier ?",
    ["Une lacune qui se déplace"],
    ["Changement de position", "Non rehaussé"],
    "Aspect",
    "Une lacune fixe impose une urétéroscopie.",
    ("Collège français des urologues (CFU) · Item 260, hématurie", "https://www.urofrance.org"), saisie=unique("+Une lacune qui se déplace", "Une lacune rehaussée", "Une calcification fixe", "Un épaississement de paroi")))
C(Carte("v71-260-34", "260-10", "maladies", "Un œil sans iris", "unique", 5,
    "Aniridie ou hémihypertrophie : quelle tumeur rénale dépister ?",
    ["Néphroblastome"],
    ["Échographies répétées", "Avant 5 ans"],
    "Tumeur",
    "La palpation doit rester douce.",
    ("AFU · Recommandations du comité de cancérologie, tumeurs de la vessie 2024-2026", "https://www.urofrance.org"), saisie=unique("+Néphroblastome", "Angiomyolipome", "Oncocytome", "Carcinome urothélial")))
