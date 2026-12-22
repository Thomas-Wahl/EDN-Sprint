"""Item 311 · Tumeurs du rein de l’adulte."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

CFU = ("Collège français des urologues · Référentiel", "https://www.urofrance.org")
AFU = ("CCAFU · Recommandations cancer du rein (2022-2024)", "https://www.urofrance.org")
INCA = ("INCa · Cancer du rein", "https://www.e-cancer.fr")
BOSNIAK = ("Silverman SG et al. · Classification de Bosniak, version 2019", "https://doi.org/10.1148/radiol.2019182646")

LOT = Lot(items=[311], theme={311: "uro"}, icone={311: "droplet"}, etiquette={311: "Tumeurs du rein"})
C = LOT.cartes.append

C(Carte("rein-epid", "311-01", "sante-publique", "Épidémiologie du cancer du rein", "truefalse", 2,
    "Épidémiologie du cancer du rein de l’adulte : vrai ou faux ?",
    ["Homme, 60-70 ans, découverte fortuite majoritaire"],
    ["Environ 15 000 cas par an", "Incidence en hausse"],
    "Découverte fortuite",
    "Le cancer du rein représente environ 3 % des cancers de l’adulte, environ 15 000 nouveaux cas par an en France, 2 hommes pour 1 femme, âge moyen au diagnostic vers 65 ans. L’incidence augmente, surtout du fait des découvertes fortuites sur une imagerie faite pour une autre raison (plus de la moitié des cas), souvent à un stade localisé.",
    INCA, saisie=vrai_faux("V Il touche plus l’homme que la femme | Il touche plus la femme que l’homme", "V Plus de la moitié sont découverts fortuitement | Moins de 10 % sont découverts fortuitement", "F La triade classique révèle la majorité des cas | La triade classique révèle une minorité des cas",
                           "V L’âge moyen au diagnostic est d’environ 65 ans | L’âge moyen au diagnostic est d’environ 35 ans")))
C(Carte("rein-epid-sexe", "311-01", "seuils", "Sex-ratio", "range", 3,
    "Sex-ratio homme/femme du cancer du rein ?",
    ["2"],
    ["Prédominance masculine", "Tabac"],
    "Ratio en nombre d’hommes",
    "Le cancer du rein touche environ 2 hommes pour 1 femme, avec un âge moyen au diagnostic d’environ 65 ans.",
    INCA, saisie=curseur("Hommes pour 1 femme", 2, 1, 5, 0.5, "hommes")))
C(Carte("rein-fdr", "311-02", "etiologies", "Facteurs de risque", "multi", 1,
    "Facteurs de risque du cancer du rein ?",
    ["Tabac, obésité, HTA, insuffisance rénale terminale, VHL"],
    ["Dialyse : kystes acquis", "Formes héréditaires"],
    "Facteur modifiable majeur",
    "Facteurs de risque : tabac, obésité, HTA, insuffisance rénale chronique terminale et dialyse (maladie kystique acquise), exposition au trichloréthylène, formes héréditaires (maladie de von Hippel-Lindau, sclérose tubéreuse de Bourneville, cancer papillaire héréditaire). Une forme héréditaire est évoquée devant un sujet jeune, des tumeurs bilatérales ou multiples, ou des antécédents familiaux.",
    CFU, saisie=multiple("+Tabac", "+Obésité", "+Hémodialyse au long cours", "+Maladie de von Hippel-Lindau", "Consommation de café", "Lithiase urinaire")))
C(Carte("rein-hered", "311-02", "etiologies", "Formes héréditaires", "multi", 2,
    "Éléments évoquant une forme héréditaire de cancer du rein ?",
    ["Sujet jeune, bilatéral, multiple, antécédents familiaux"],
    ["Avant 46 ans", "Consultation d’oncogénétique"],
    "Bilatéralité",
    "Une forme héréditaire est évoquée devant un diagnostic avant 46 ans, des tumeurs bilatérales ou multifocales, des antécédents familiaux de cancer du rein, ou des lésions associées (hémangioblastomes du système nerveux central et de la rétine, phéochromocytome dans la maladie de von Hippel-Lindau). Une consultation d’oncogénétique est alors proposée.",
    AFU, saisie=multiple("+Tumeurs rénales bilatérales", "+Diagnostic à 35 ans", "+Hémangioblastome cérébelleux", "Tumeur unique à 72 ans", "Tabagisme actif")))
C(Carte("rein-vhl", "311-02", "etiologies", "Von Hippel-Lindau", "single", 3,
    "Type histologique associé à la maladie de von Hippel-Lindau ?",
    ["Carcinome à cellules claires"],
    ["Gène VHL", "Hémangioblastomes"],
    "Sous-type le plus fréquent",
    "La maladie de von Hippel-Lindau (autosomique dominante, gène suppresseur VHL) associe carcinomes rénaux à cellules claires multiples et bilatéraux, hémangioblastomes du système nerveux central et de la rétine, phéochromocytomes, kystes et tumeurs pancréatiques. L’inactivation de VHL est aussi présente dans la majorité des carcinomes à cellules claires sporadiques.",
    AFU, saisie=unique("+Carcinome à cellules claires", "Carcinome papillaire de type 1", "Oncocytome", "Carcinome urothélial")))

C(Carte("rein-histo", "311-03", "maladies", "Types histologiques", "match", 2,
    "Associe chaque tumeur rénale à sa caractéristique.",
    ["Cellules claires, papillaire, chromophobe, oncocytome, angiomyolipome"],
    ["Cellules claires : 75 %", "Bénignes : oncocytome, angiomyolipome"],
    "Fréquence et nature",
    "Tumeurs malignes : carcinome à cellules claires (environ 75 %), carcinome papillaire (10 à 15 %), carcinome chromophobe (environ 5 %), carcinome des tubes collecteurs (rare, agressif). Tumeurs bénignes : oncocytome, angiomyolipome (contient de la graisse, associé à la sclérose tubéreuse de Bourneville), kystes simples.",
    CFU, saisie=appariement(("Carcinome à cellules claires", "Le plus fréquent"), ("Carcinome papillaire", "Deuxième en fréquence"),
                            ("Angiomyolipome", "Tumeur bénigne contenant de la graisse"), ("Oncocytome", "Tumeur bénigne sans graisse"))))
C(Carte("rein-benin-malin", "311-03", "maladies", "Bénin ou malin ?", "sort", 2,
    "Range chaque tumeur rénale : bénigne ou maligne ?",
    ["Bénignes : oncocytome, angiomyolipome ; malignes : carcinomes"],
    ["Biopsie si doute", "Graisse au scanner"],
    "Nature",
    "Tumeurs bénignes du rein : kyste simple, angiomyolipome, oncocytome. Tumeurs malignes : carcinomes à cellules claires, papillaire, chromophobe, des tubes collecteurs. Le carcinome urothélial des cavités pyélocalicielles relève d’un autre item. Un angiomyolipome volumineux peut saigner (syndrome de Wunderlich).",
    CFU, saisie=tri("Bénigne", "Maligne", a=["Oncocytome", "Angiomyolipome", "Kyste simple"],
                    b=["Carcinome à cellules claires", "Carcinome papillaire", "Carcinome chromophobe"])))
C(Carte("rein-amp", "311-03", "imagerie", "Angiomyolipome", "single", 2,
    "Signe scanographique typique d’un angiomyolipome rénal ?",
    ["Densité graisseuse"],
    ["Unités Hounsfield", "Sclérose tubéreuse de Bourneville"],
    "Graisse",
    "L’angiomyolipome contient de la graisse, visible au scanner par une densité négative (inférieure à -10 UH) et à l’échographie par une lésion très hyperéchogène. Il est bénin mais peut se rompre et saigner quand il est volumineux (plus de 4 cm), d’où un traitement préventif (embolisation) dans ce cas.",
    CFU, saisie=unique("+Densité graisseuse négative", "Calcifications périphériques", "Image anéchogène", "Prise de contraste en anneau"),
    precisions=[P("Complication hémorragique d’un angiomyolipome ?", ["syndrome de Wunderlich", "Wunderlich", "hématome rétropéritonéal"])]))

C(Carte("rein-clin", "311-04", "signes", "Circonstances de découverte", "multi", 1,
    "Circonstances de découverte possibles d’un cancer du rein ?",
    ["Fortuite, hématurie, douleur lombaire, masse, varicocèle"],
    ["Triade rare", "Syndrome paranéoplasique"],
    "Circonstance la plus fréquente",
    "Le cancer du rein est le plus souvent découvert fortuitement à l’imagerie. Signes locaux : hématurie macroscopique totale, douleur lombaire, masse du flanc (triade complète rare et tardive). Autres : varicocèle gauche récente, syndrome paranéoplasique, métastase révélatrice, altération de l’état général.",
    CFU, saisie=multiple("+Découverte fortuite à l’échographie", "+Hématurie macroscopique totale", "+Varicocèle gauche récente", "+Masse lombaire",
                         "Brûlures mictionnelles", "Pollakiurie isolée")))
C(Carte("rein-triade", "311-04", "signes", "Triade classique", "truefalse", 2,
    "Triade du cancer du rein : vrai ou faux ?",
    ["Hématurie, douleur lombaire, masse"],
    ["Moins de 10 % des cas", "Stade évolué"],
    "Rare et tardive",
    "La triade classique hématurie, douleur lombaire et masse palpable est présente dans moins de 10 % des cas et traduit une tumeur évoluée. Une hématurie macroscopique totale chez un adulte impose une imagerie du haut appareil (uroscanner) et une cystoscopie.",
    CFU, saisie=vrai_faux("V Elle associe hématurie, douleur et masse | Elle associe fièvre, ictère et douleur", "F Elle est présente dans la majorité des cas | Elle est présente dans une minorité des cas", "V Elle traduit une tumeur évoluée | Elle traduit une tumeur débutante",
                          "V Une hématurie totale impose une imagerie | Une hématurie totale se surveille sans imagerie")))
C(Carte("rein-varico", "311-04", "signes", "Varicocèle symptomatique", "single", 2,
    "Varicocèle gauche récente chez un homme âgé : mécanisme à évoquer ?",
    ["Thrombus tumoral de la veine rénale gauche"],
    ["Anatomie du drainage gonadique", "Scanner"],
    "Envahissement veineux",
    "La veine spermatique gauche se draine dans la veine rénale gauche. Une varicocèle gauche d’apparition récente chez l’adulte, surtout non réductible en décubitus, fait évoquer une compression ou un thrombus tumoral de la veine rénale gauche par un cancer du rein. Un thrombus cave peut donner des œdèmes des membres inférieurs et une circulation collatérale abdominale.",
    CFU, saisie=unique("+Thrombus de la veine rénale gauche", "Hernie inguinale", "Torsion du cordon", "Orchi-épididymite aiguë gauche")))
C(Carte("rein-paraneo", "311-04", "signes", "Syndromes paranéoplasiques", "match", 2,
    "Associe chaque syndrome paranéoplasique à son mécanisme.",
    ["Polyglobulie, hypercalcémie, HTA, Stauffer"],
    ["Sécrétions tumorales", "Disparaissent après néphrectomie"],
    "Sécrétion",
    "Syndromes paranéoplasiques du cancer du rein : polyglobulie (sécrétion d’érythropoïétine), hypercalcémie (PTHrP ou métastases osseuses), HTA (rénine), fièvre prolongée inexpliquée, syndrome de Stauffer (cholestase anictérique sans métastase hépatique), altération de l’état général, anémie. Ils régressent après exérèse de la tumeur ; leur réapparition fait chercher une récidive.",
    CFU, saisie=appariement(("Polyglobulie", "Érythropoïétine"), ("Hypercalcémie", "PTHrP"), ("Hypertension artérielle", "Rénine"),
                            ("Syndrome de Stauffer", "Cholestase anictérique"))))
C(Carte("rein-meta", "311-04", "complications", "Sites métastatiques", "multi", 2,
    "Sites métastatiques principaux du cancer du rein ?",
    ["Poumon, os, ganglions, foie, cerveau, surrénale"],
    ["Lâchers de ballons", "Métastases osseuses lytiques"],
    "Dissémination hématogène",
    "Le cancer du rein métastase surtout au poumon (nodules en lâcher de ballons), à l’os (lésions lytiques, hypervascularisées), aux ganglions rétropéritonéaux, au foie, aux surrénales et au cerveau. Environ un quart des patients sont métastatiques au diagnostic ou le deviennent.",
    CFU, saisie=multiple("+Poumon", "+Os", "+Cerveau", "+Surrénale", "Péritoine en premier lieu", "Rate en premier lieu")))
C(Carte("rein-thrombus", "311-04", "complications", "Extension veineuse", "truefalse", 3,
    "Extension veineuse du cancer du rein : vrai ou faux ?",
    ["Thrombus de la veine rénale puis cave"],
    ["Œdèmes des membres inférieurs", "IRM pour sa hauteur"],
    "Thrombus tumoral",
    "Le cancer du rein a un tropisme veineux : thrombus tumoral de la veine rénale pouvant s’étendre dans la veine cave inférieure, jusqu’à l’oreillette droite. Signes : varicocèle gauche, œdèmes des membres inférieurs, circulation collatérale, embolie pulmonaire. Le scanner et l’IRM précisent la hauteur du thrombus, déterminante pour la chirurgie.",
    CFU, saisie=vrai_faux("V Le thrombus peut atteindre l’oreillette droite | Le thrombus reste limité à la veine rénale", "V L’IRM précise sa hauteur | L’IRM n’apporte rien sur sa hauteur", "F Le thrombus tumoral contre-indique toujours la chirurgie | Le thrombus tumoral ne contre-indique pas toujours la chirurgie",
                          "V Il peut donner des œdèmes des membres inférieurs | Il ne donne pas d’œdème")))

C(Carte("rein-tdm", "311-05", "imagerie", "Examen de référence", "single", 1,
    "Examen de référence pour caractériser une masse rénale ?",
    ["Scanner abdominal sans et avec injection"],
    ["Rehaussement", "Phase tardive"],
    "Prise de contraste",
    "Le scanner abdominal sans puis avec injection de produit de contraste (phases artérielle, portale et tardive) est l’examen de référence : une masse solide qui se rehausse de plus de 15 à 20 UH est suspecte de cancer. L’IRM le remplace en cas d’insuffisance rénale ou d’allergie à l’iode, et précise un thrombus ou un kyste complexe. L’échographie est souvent l’examen de découverte.",
    AFU, saisie=unique("+Scanner avec injection", "Échographie", "Urographie intraveineuse", "Scintigraphie osseuse", "Cytologie urinaire")))
C(Carte("rein-extension", "311-05", "imagerie", "Bilan d’extension", "multi", 2,
    "Bilan d’extension d’un cancer du rein ?",
    ["Scanner thoraco-abdomino-pelvien, créatinine et DFG"],
    ["Pas de scintigraphie osseuse systématique", "IRM cérébrale si signes"],
    "Imagerie en coupes",
    "Bilan : scanner thoraco-abdomino-pelvien injecté (extension locale, ganglions, veine rénale et cave, poumon, foie, surrénales, rein controlatéral), créatinine et estimation du DFG (fonction rénale avant néphrectomie), bilan biologique (NFS, calcémie). Scintigraphie osseuse et IRM cérébrale seulement en cas de signes d’appel.",
    AFU, saisie=multiple("+Scanner thoracique", "+Créatinine et DFG", "+Calcémie", "Scintigraphie osseuse", "PSA", "Cytologie urinaire")))
C(Carte("rein-biopsie", "311-05", "prises-en-charge", "Biopsie d’une masse rénale", "truefalse", 2,
    "Biopsie percutanée d’une masse rénale : vrai ou faux ?",
    ["Pas systématique, utile si elle change la décision"],
    ["Avant surveillance ou ablation", "Métastatique avant traitement systémique"],
    "Change la décision",
    "La biopsie percutanée n’est pas systématique avant néphrectomie. Elle est indiquée si son résultat modifie la prise en charge : petite tumeur avant surveillance active ou traitement ablatif (radiofréquence, cryothérapie), doute avec un lymphome, une métastase ou un abcès, forme métastatique avant traitement systémique. Le risque d’essaimage est très faible.",
    AFU, saisie=vrai_faux("V Elle est utile avant un traitement ablatif | Elle est inutile avant un traitement ablatif", "F Elle est obligatoire avant toute néphrectomie | Elle n’est pas obligatoire avant une néphrectomie", "V Elle précède un traitement systémique | Elle est inutile avant un traitement systémique",
                          "V Elle est utile si on suspecte un lymphome | Elle est inutile si on suspecte un lymphome")))
C(Carte("rein-irm", "311-05", "imagerie", "Place de l’IRM", "multi", 2,
    "Indications de l’IRM devant une tumeur du rein ?",
    ["Insuffisance rénale, allergie à l’iode, thrombus, kyste complexe"],
    ["Imagerie de recours", "Gadolinium"],
    "Contre-indication à l’iode",
    "L’IRM est indiquée en cas de contre-indication au produit de contraste iodé (insuffisance rénale sévère, allergie), pour préciser l’extension d’un thrombus veineux et pour caractériser un kyste complexe ou une lésion indéterminée au scanner.",
    AFU, saisie=multiple("+Allergie au produit de contraste iodé", "+Extension d’un thrombus cave", "+Kyste indéterminé au scanner", "Bilan de chaque tumeur",
                         "Recherche de métastases osseuses")))
C(Carte("rein-hematurie", "311-05", "prises-en-charge", "Bilan d’une hématurie", "order", 2,
    "Ordonne le bilan d’une hématurie macroscopique totale chez un fumeur.",
    ["ECBU, uroscanner, cystoscopie"],
    ["Éliminer une infection", "Haut et bas appareil"],
    "Uroscanner",
    "Hématurie macroscopique totale chez l’adulte : ECBU pour éliminer une infection, puis exploration du haut appareil par uroscanner (tumeur du rein, tumeur urothéliale, lithiase) et du bas appareil par cystoscopie (tumeur de vessie), avec cytologie urinaire chez le fumeur.",
    CFU, saisie=ordre("ECBU", "Uroscanner", "Cystoscopie")))
C(Carte("rein-kyste-bosniak", "311-05", "imagerie", "Classification de Bosniak", "sort", 3,
    "Range chaque kyste rénal : surveillance inutile ou chirurgie à discuter ?",
    ["Bosniak I-II : rien ; III-IV : chirurgie"],
    ["Cloisons, paroi, prise de contraste", "Bosniak IIF : surveillance"],
    "Rehaussement",
    "Classification de Bosniak (scanner ou IRM) : I (kyste simple) et II (quelques cloisons fines, calcifications fines) sont bénins, sans surveillance. IIF : surveillance par imagerie. III (paroi ou cloisons épaisses rehaussées) et IV (composante tissulaire rehaussée) sont suspects : la chirurgie ou la surveillance active se discute en réunion.",
    BOSNIAK, saisie=tri("Surveillance inutile", "Chirurgie à discuter", a=["Bosniak I", "Bosniak II"], b=["Bosniak III", "Bosniak IV"])))
C(Carte("rein-kyste-echo", "311-06", "imagerie", "Kyste rénal simple à l’échographie", "multi", 1,
    "Critères échographiques d’un kyste rénal simple ?",
    ["Anéchogène, paroi fine, renforcement postérieur, rond"],
    ["Pas de végétation", "Aucune surveillance"],
    "Contenu",
    "Kyste rénal simple à l’échographie : image ronde ou ovale, anéchogène (contenu liquidien), à paroi fine et régulière, sans cloison ni végétation, avec renforcement postérieur des échos. Il est très fréquent après 50 ans et ne nécessite ni surveillance ni traitement. Tout critère manquant impose un scanner ou une IRM (Bosniak).",
    CFU, saisie=multiple("+Contenu anéchogène", "+Renforcement postérieur", "+Paroi fine et régulière", "Végétation pariétale", "Cloisons épaisses",
                         "Vascularisation au Doppler"),
    precisions=[P("Surveillance d’un kyste rénal simple ?", ["aucune", "pas de surveillance", "rien"])]))

LOT.combos += [("Tumeurs du rein", ["rein-clin", "rein-paraneo", "rein-tdm", "rein-extension", "rein-kyste-echo"])]

# --- variantes 2026-12 ---
C(Carte("rein-v-kyste", "311-06", "imagerie", "Kyste rénal simple", "single", 5,
    "Image rénale ronde, anéchogène, paroi fine, renforcement postérieur : conduite ?",
    ["Pas de surveillance"],
    ["Bosniak", "Bénin", "Échographie"],
    "Classe I",
    "Kyste rénal simple (Bosniak I) : rond, anéchogène, à paroi fine, avec renforcement postérieur. Lésion bénigne, très fréquente après 50 ans : ni surveillance ni traitement. Une cloison épaisse, une calcification irrégulière ou un bourgeon charnu imposent un scanner ou une IRM (Bosniak III-IV, suspect).",
    BOSNIAK, saisie=unique("+Pas de surveillance", "Ponction écho-guidée diagnostique", "Néphrectomie partielle", "Scanner annuel pendant 5 ans")))
C(Carte("rein-w-kyste", "311-06", "imagerie", "Kyste rénal simple", "single", 6,
    "Kyste rénal simple (Bosniak I) découvert fortuitement : conduite ?",
    ["Pas de suivi"],
    ["Anéchogène", "Paroi fine", "Bénin"],
    "Lésion bénigne",
    "Kyste simple (Bosniak I) : anéchogène, paroi fine, renforcement postérieur, contours nets ; bénin, aucune surveillance. Bosniak III-IV : chirurgie à discuter.",
    BOSNIAK, saisie=unique("+Pas de suivi", "Biopsie percutanée", "Néphrectomie partielle", "Scanner de contrôle semestriel pendant cinq ans")))
C(Carte("rein-w-pres1", "311-04", "signes", "Présentations des tumeurs du rein", "single", 6,
    "Cancer du rein : circonstance de découverte la plus fréquente actuellement ?",
    ["Découverte fortuite en imagerie"],
    ["Échographie", "Asymptomatique", "Plus de 50 %"],
    "Incidentalome",
    "Cancer du rein : > 50 % découverts fortuitement (échographie, scanner). La triade hématurie, douleur lombaire, masse palpable est rare (< 10 %) et tardive.",
    AFU, saisie=unique("+Découverte fortuite en imagerie", "Hématurie macroscopique", "Masse lombaire palpable", "Triade hématurie, douleur et masse lombaire")))
C(Carte("rein-w-pres2", "311-04", "signes", "Présentations des tumeurs du rein", "single", 6,
    "Cancer du rein : syndrome paranéoplasique biologique classique ?",
    ["Polyglobulie"],
    ["Érythropoïétine", "Hématocrite", "Sécrétion ectopique"],
    "Anomalie de la NFS",
    "Syndromes paranéoplasiques du cancer du rein : polyglobulie (EPO), hypercalcémie (PTHrP), HTA (rénine), syndrome de Stauffer (cholestase anictérique), fièvre, AEG.",
    CFU, saisie=unique("+Polyglobulie", "Thrombopénie", "Hyperkaliémie", "Hyponatrémie par sécrétion inappropriée d’hormone antidiurétique")))
C(Carte("rein-w-pres3", "311-04", "signes", "Présentations des tumeurs du rein", "single", 6,
    "Cholestase anictérique régressant après néphrectomie : syndrome ?",
    ["Syndrome de Stauffer"],
    ["Paranéoplasique", "Phosphatases alcalines", "Sans métastase"],
    "Atteinte hépatique",
    "Syndrome de Stauffer : cholestase anictérique sans métastase hépatique, paranéoplasique du cancer du rein, régressant après néphrectomie.",
    CFU, saisie=unique("+Syndrome de Stauffer", "Syndrome de Budd-Chiari", "Syndrome de Gilbert", "Métastases hépatiques diffuses non visibles au scanner")))
C(Carte("rein-w-pres4", "311-04", "signes", "Présentations des tumeurs du rein", "single", 6,
    "Cancer du rein : signe veineux évoquant un thrombus de la veine cave ?",
    ["Œdèmes bilatéraux des membres inférieurs"],
    ["Extension endoluminale", "Circulation collatérale", "Thrombus tumoral"],
    "Signe d’extension",
    "Thrombus tumoral de la veine rénale et de la veine cave inférieure : œdèmes bilatéraux des membres inférieurs, circulation veineuse collatérale abdominale, varicocèle gauche récente (veine rénale gauche).",
    AFU, saisie=unique("+Œdèmes bilatéraux des membres inférieurs", "Hémoptysie", "Ascite", "Turgescence jugulaire avec reflux hépatojugulaire")))
C(Carte("rein-w-pres5", "311-04", "signes", "Présentations des tumeurs du rein", "single", 6,
    "Cancer du rein métastatique : site le plus fréquent ?",
    ["Poumon"],
    ["Lâcher de ballons", "Thorax", "Scanner"],
    "Métastase la plus fréquente",
    "Métastases du cancer du rein : poumon (lâcher de ballons), os (lésions lytiques), foie, cerveau, surrénale. Bilan d’extension : scanner thoraco-abdomino-pelvien.",
    AFU, saisie=unique("+Poumon", "Peau", "Rate", "Ganglion de Troisier sus-claviculaire")))
C(Carte("rein-w-pres6", "311-04", "maladies", "Présentations des tumeurs du rein", "single", 6,
    "Tumeur rénale bénigne contenant de la graisse, associée à la sclérose tubéreuse ?",
    ["Angiomyolipome"],
    ["Densité négative", "Bourneville", "Hémorragie"],
    "Tumeur bénigne",
    "Angiomyolipome : tumeur bénigne contenant de la graisse (densité négative au scanner), associée à la sclérose tubéreuse de Bourneville ; risque hémorragique (Wunderlich) si > 4 cm.",
    CFU, saisie=unique("+Angiomyolipome", "Oncocytome", "Carcinome à cellules claires", "Carcinome tubulopapillaire de type 1")))
C(Carte("rein-w-ex1", "311-05", "imagerie", "Examens devant une tumeur du rein", "single", 6,
    "Masse rénale découverte à l’échographie : examen de caractérisation ?",
    ["Scanner abdominal injecté"],
    ["Prise de contraste", "Quatre temps", "Rehaussement"],
    "Examen de référence",
    "Masse rénale : scanner abdominal avec injection (temps sans injection, artériel, portal, tardif) pour la caractérisation ; IRM si insuffisance rénale ou allergie, ou doute.",
    AFU, saisie=unique("+Scanner abdominal injecté", "Urographie intraveineuse", "Scintigraphie rénale", "Abdomen sans préparation en décubitus dorsal")))
C(Carte("rein-w-ex2", "311-05", "imagerie", "Examens devant une tumeur du rein", "single", 6,
    "Cancer du rein : bilan d’extension de base ?",
    ["Scanner thoraco-abdomino-pelvien"],
    ["Poumon", "Ganglions", "Surrénales"],
    "Bilan initial",
    "Bilan d’extension : scanner thoraco-abdomino-pelvien injecté. Scintigraphie osseuse et IRM cérébrale seulement si signes d’appel. Bilan biologique : créatinine, NFS, calcémie.",
    AFU, saisie=unique("+Scanner thoraco-abdomino-pelvien", "TEP au FDG", "Scintigraphie osseuse", "IRM cérébrale et médullaire sans signe d’appel")))
C(Carte("rein-w-ex3", "311-05", "biologie", "Examens devant une tumeur du rein", "single", 6,
    "Tumeur du rein : examen biologique avant néphrectomie évaluant la fonction rénale ?",
    ["Débit de filtration glomérulaire"],
    ["Créatininémie", "Rein controlatéral", "Néphrectomie partielle"],
    "Fonction globale",
    "Avant traitement : créatinine et DFG estimé (choix néphrectomie partielle ou totale), scintigraphie rénale si doute sur la fonction séparée, NFS, calcémie.",
    AFU, saisie=unique("+Débit de filtration glomérulaire", "PSA", "Alpha-fœtoprotéine", "Dosage des catécholamines urinaires des vingt-quatre heures")))
C(Carte("rein-w-ex4", "311-05", "imagerie", "Examens devant une tumeur du rein", "single", 6,
    "Masse rénale, insuffisance rénale sévère : imagerie de caractérisation préférée ?",
    ["IRM rénale"],
    ["Gadolinium", "Néphrotoxicité", "Iode"],
    "Alternative au scanner",
    "IRM rénale : alternative au scanner en cas d’insuffisance rénale, d’allergie à l’iode, de lésion indéterminée ou de thrombus veineux à préciser.",
    AFU, saisie=unique("+IRM rénale", "Scanner injecté", "Urographie intraveineuse", "Artériographie rénale sélective avec embolisation")))
C(Carte("rein-w-ex5", "311-05", "prises-en-charge", "Examens devant une tumeur du rein", "single", 6,
    "Masse rénale : indication de biopsie percutanée ?",
    ["Avant traitement non chirurgical"],
    ["Surveillance active", "Ablation", "Histologie"],
    "Situation",
    "Biopsie d’une masse rénale : avant surveillance active, traitement ablatif (radiofréquence, cryothérapie) ou traitement systémique d’une forme métastatique ; doute diagnostique (lymphome, métastase).",
    AFU, saisie=unique("+Avant traitement non chirurgical", "Kyste Bosniak I", "Angiomyolipome typique", "Avant une néphrectomie élargie programmée")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("rein-x-ex6", "311-05", "imagerie", "Rehaussement d’une masse rénale", "range", 5,
    "Rehaussement d’une masse rénale solide suspect au scanner (UH) ?",
    ["15 à 20"],
    ["Injection", "Densité", "Solide"],
    "Caractérisation",
    "Au scanner sans puis avec injection, une masse solide qui se rehausse de plus de 15 à 20 UH est suspecte de cancer du rein.",
    AFU, saisie=intervalle("Rehaussement (UH)", 15, 20, 0, 60, 5, "UH")))
C(Carte("rein-x-ex7", "311-05", "imagerie", "Bilan d’une masse rénale", "truefalse", 5,
    "Bilan d’une tumeur du rein : vrai ou faux ?",
    ["Vrai"],
    ["Cerveau", "Os", "Fonction séparée"],
    "Extension",
    "Bilan d’extension : scanner thoraco-abdomino-pelvien ; IRM cérébrale ou scintigraphie osseuse seulement en cas de signes d’appel ; scintigraphie rénale si doute sur la fonction rénale séparée.",
    AFU, saisie=vrai_faux("V L’IRM cérébrale se fait sur signes d’appel | L’IRM cérébrale se fait chez chaque patient",
                         "V La scintigraphie rénale évalue la fonction séparée | La scintigraphie rénale caractérise la masse",
                         "V L’échographie est souvent l’examen de découverte | L’échographie est l’examen de caractérisation de référence")))
C(Carte("rein-x-bx", "311-05", "prises-en-charge", "Biopsie rénale percutanée", "multi", 6,
    "Masse rénale : indications de la biopsie percutanée ?",
    ["Petite tumeur avant surveillance active", "Avant traitement ablatif", "Avant traitement systémique"],
    ["Histologie", "Décision", "Aiguille"],
    "Indication",
    "La biopsie est indiquée si son résultat modifie la prise en charge : petite tumeur avant surveillance active ou ablation percutanée, maladie métastatique avant traitement systémique, doute avec lymphome ou métastase. Le risque d’essaimage est très faible.",
    AFU, saisie=multiple("+Petite tumeur avant surveillance active", "+Avant traitement ablatif", "+Avant traitement systémique", "Kyste Bosniak I", "Angiomyolipome typique riche en graisse")))
C(Carte("rein-x-hu", "311-05", "biologie", "Hématurie du fumeur", "single", 5,
    "Hématurie macroscopique totale chez un fumeur : examen urinaire ajouté à la cystoscopie ?",
    ["Cytologie urinaire"],
    ["Vessie", "Tabac", "Carcinome"],
    "Urothélium",
    "Hématurie macroscopique totale chez l’adulte : ECBU pour éliminer une infection, uroscanner pour le haut appareil, cystoscopie, avec cytologie urinaire chez le fumeur (carcinome urothélial).",
    CFU, saisie=unique("+Cytologie urinaire", "Protéinurie des 24 heures", "Ionogramme urinaire", "Recherche de cristaux urinaires")))
C(Carte("rein-x-es", "311-05", "complications", "Biopsie rénale : risque", "single", 6,
    "Biopsie percutanée d’une tumeur du rein : risque d’essaimage sur le trajet ?",
    ["Très faible"],
    ["Trajet", "Aiguille", "Tumeur"],
    "Sécurité",
    "Le risque d’essaimage tumoral sur le trajet de biopsie d’une masse rénale est très faible ; les complications sont surtout hémorragiques et rares.",
    AFU, saisie=unique("+Très faible", "Environ 10 %", "Environ 30 %", "Majeur, contre-indiquant la biopsie")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("rein-y-cl1", "311-04", "signes", "Signes veineux", "multi", 5,
    "Cancer du rein : signes évoquant une extension veineuse ?",
    ["Varicocèle gauche récente", "Œdèmes des membres inférieurs", "Circulation collatérale abdominale"],
    ["Testicule", "Jambes", "Abdomen"],
    "Tropisme veineux",
    "Le cancer du rein a un tropisme veineux : thrombus de la veine rénale puis de la veine cave inférieure, révélé par une varicocèle gauche récente, des œdèmes des membres inférieurs ou une circulation veineuse collatérale abdominale.",
    AFU, saisie=multiple("+Varicocèle gauche récente", "+Œdèmes des membres inférieurs", "+Circulation collatérale abdominale", "Hippocratisme digital", "Ictère cutanéomuqueux franc")))
C(Carte("rein-y-cl2", "311-04", "signes", "Syndromes paranéoplasiques", "truefalse", 5,
    "Syndromes paranéoplasiques du cancer du rein : vrai ou faux ?",
    ["Vrai"],
    ["Exérèse", "Température", "Amaigrissement"],
    "Paranéoplasie",
    "Syndromes paranéoplasiques : polyglobulie, hypercalcémie, HTA, syndrome de Stauffer, fièvre prolongée inexpliquée, altération de l’état général ; ils régressent après exérèse de la tumeur.",
    CFU, saisie=vrai_faux("V Ils régressent après exérèse de la tumeur | Ils persistent après exérèse de la tumeur",
                          "V Une fièvre prolongée inexpliquée peut révéler le cancer | Une fièvre prolongée écarte un cancer du rein",
                          "V Une hypercalcémie est possible | Une hypocalcémie est le profil classique")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("rein-u-kyste1", "311-06", "imagerie", "Kyste rénal simple", "multi", 5,
    "Échographie : critères d’un kyste rénal simple ?",
    ["Anéchogène", "Paroi fine et régulière", "Renforcement postérieur"],
    ["Contenu", "Contour", "Ultrasons"],
    "Critères",
    "Kyste rénal simple à l’échographie : contenu anéchogène, paroi fine et régulière, contours nets, renforcement postérieur ; tout critère manquant (cloisons, calcifications, bourgeon charnu) impose un scanner (classification de Bosniak).",
    CFU, saisie=multiple("+Anéchogène", "+Paroi fine et régulière", "+Renforcement postérieur", "Bourgeon charnu vascularisé", "Cloisons épaisses")))
C(Carte("rein-u-kyste2", "311-06", "prises-en-charge", "Kyste rénal simple", "single", 5,
    "Kyste rénal simple typique de découverte fortuite : conduite ?",
    ["Ni surveillance ni traitement"],
    ["Bénin", "Fréquent", "Bosniak I"],
    "Conduite",
    "Le kyste rénal simple (Bosniak I), très fréquent après 50 ans, ne nécessite ni surveillance ni traitement ; des cloisons ou un bourgeon charnu imposent un scanner.",
    BOSNIAK, saisie=unique("+Ni surveillance ni traitement", "Néphrectomie partielle programmée", "Biopsie percutanée sous échographie", "Scanner de contrôle semestriel prolongé")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("rein-g-vhl1", "311-02", "maladies", "VHL : atteintes", "multi", 5,
    "Atteintes de la maladie de von Hippel-Lindau ?",
    ["Hémangioblastomes du SNC", "Phéochromocytome", "Carcinomes rénaux à cellules claires"],
    ["Héréditaire", "Multiple"],
    "Forme héréditaire",
    "Facteurs de risque : tabac, obésité, HTA, insuffisance rénale terminale (dialyse), formes héréditaires (sujet jeune, bilatéral, multiple). VHL : carcinomes rénaux à cellules claires, hémangioblastomes du système nerveux central et de la rétine, phéochromocytomes, kystes pancréatiques.",
    AFU, saisie=multiple("+Hémangioblastomes du SNC", "+Phéochromocytome", "+Carcinomes rénaux à cellules claires", "Polypose colique", "Cancer médullaire de la thyroïde")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("rein-e-amp1", "311-03", "maladies", "Angiomyolipome et Bourneville", "single", 5,
    "Angiomyolipomes rénaux multiples bilatéraux : maladie associée ?",
    ["Sclérose tubéreuse de Bourneville"],
    ["Génétique", "Phacomatose", "Épilepsie"],
    "Maladie",
    "L’angiomyolipome (tumeur bénigne) est caractérisé au scanner par une densité graisseuse et à l’échographie par une lésion très hyperéchogène ; les formes multiples sont associées à la sclérose tubéreuse de Bourneville.",
    AFU, saisie=unique("+Sclérose tubéreuse de Bourneville", "Von Hippel-Lindau", "Neurofibromatose de type 2", "Polykystose")))
C(Carte("rein-e-amp2", "311-03", "imagerie", "Angiomyolipome : échographie", "single", 4,
    "Angiomyolipome rénal : aspect échographique ?",
    ["Très hyperéchogène"],
    ["Graisse", "Bénin", "Cortical"],
    "Aspect",
    "Angiomyolipome : lésion très hyperéchogène à l’échographie, densité graisseuse négative au scanner.",
    AFU, saisie=unique("+Très hyperéchogène", "Anéchogène", "Hypoéchogène", "Kystique cloisonné")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("rein-b-epi1", "311-01", "maladies", "Épidémiologie du cancer du rein", "single", 4,
    "Cancer du rein : part des cancers de l’adulte ?",
    ["≈ 3 %"],
    ["Homme", "Incidence"],
    "Fréquence",
    "Le cancer du rein représente environ 3 % des cancers de l’adulte, environ 15 000 nouveaux cas par an en France. L’incidence augmente, surtout du fait des découvertes fortuites sur une imagerie faite pour une autre raison, souvent à un stade localisé.",
    INCA, saisie=unique("+≈ 3 %", "≈ 30 %", "≈ 0,1 %", "≈ 15 %")))
C(Carte("rein-b-epi2", "311-01", "maladies", "Découverte fortuite", "single", 4,
    "Cancer du rein : mode de découverte le plus fréquent ?",
    ["Fortuit"],
    ["Imagerie", "Localisé"],
    "Découverte",
    "La majorité des cancers du rein sont découverts fortuitement sur une imagerie (échographie, scanner) faite pour une autre raison, souvent à un stade localisé ; la triade hématurie-douleur-masse est devenue rare.",
    CFU, saisie=unique("+Fortuit", "Triade hématurie, douleur et masse", "Métastase osseuse révélatrice", "Polyglobulie paranéoplasique")))
C(Carte("rein-b-epi3", "311-01", "maladies", "Incidence du cancer du rein", "single", 5,
    "Cancer du rein en France : nouveaux cas par an ?",
    ["≈ 15 000"],
    ["Tendance", "Hausse"],
    "Incidence",
    "Environ 15 000 nouveaux cas par an en France, en hausse (imagerie plus fréquente, obésité, HTA).",
    INCA, saisie=unique("+≈ 15 000", "≈ 1 500", "≈ 150 000", "≈ 60 000")))

# --- couverture 2026-12 (vague 25) ---

# --- couverture 2026-12 (vague 26) ---

# --- couverture 2026-12 (vague 28) ---
C(Carte("rein-u2-epi1", "311-01", "sante-publique", "Épidémiologie du cancer du rein", "truefalse", 2,
    "Épidémiologie des tumeurs du rein : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Incidence"],
    "Découverte fortuite",
    "L’incidence des cancers du rein augmente, surtout du fait des découvertes fortuites sur une imagerie faite pour une autre raison (échographie, scanner), donc souvent à un stade localisé. La triade hématurie-douleur-masse est devenue rare. Facteurs de risque : tabac, obésité, HTA, dialyse.",
    INCA, saisie=vrai_faux("V Découverte fortuite fréquente | Découverte par la triade classique fréquente", "V Incidence en hausse | Incidence en baisse", "V Tabac facteur de risque | Tabac sans lien")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("rein-a3-kys1", "311-06", "imagerie", "Kyste rénal : critères manquants", "unique", 2,
    "Kyste rénal avec cloison épaisse ou bourgeon : examen suivant ?",
    ["Scanner avec classification de Bosniak"],
    ["Rein", "Kyste"],
    "Examen",
    "Kyste rénal simple à l’échographie : anéchogène, paroi fine, sans cloison ni végétation, renforcement postérieur ; très fréquent après 50 ans, ni surveillance ni traitement. Tout critère manquant, une paroi épaisse ou un bourgeon charnu imposent un scanner (classification de Bosniak).",
    BOSNIAK, saisie=unique("+Scanner avec classification de Bosniak", "Ponction-biopsie immédiate", "Simple surveillance clinique annuelle sans imagerie", "Scintigraphie rénale DMSA")))
C(Carte("rein-a3-her1", "311-02", "etiologies", "Cancer du rein héréditaire", "multiple", 2,
    "Cancer du rein : arguments pour une forme héréditaire ?",
    ["Sujet jeune", "Tumeurs bilatérales", "Antécédents familiaux"],
    ["Rein", "Génétique"],
    "Héréditaire",
    "Facteurs de risque : tabac, obésité, HTA, insuffisance rénale terminale (maladie kystique acquise). Formes héréditaires : von Hippel-Lindau (carcinome à cellules claires, hémangioblastomes du système nerveux central), cancer papillaire héréditaire, sclérose tubéreuse de Bourneville ; sujet jeune, tumeurs bilatérales ou multiples, antécédents familiaux : consultation d’oncogénétique.",
    CFU, saisie=multiple("+Sujet jeune", "+Tumeurs bilatérales", "+Antécédents familiaux", "Hématurie macroscopique", "Découverte fortuite après 70 ans")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("rein-i3-her1", "311-02", "etiologies", "Cancer du rein : formes héréditaires", "multiple", 3,
    "Cancer du rein : situations évoquant une forme héréditaire ?",
    ["Diagnostic avant 46 ans", "Hémangioblastomes du système nerveux central", "Sclérose tubéreuse de Bourneville"],
    ["Rein", "Gène"],
    "Hérédité",
    "Forme héréditaire évoquée devant un diagnostic avant 46 ans, une tumeur bilatérale ou multifocale, des antécédents familiaux : maladie de von Hippel-Lindau (hémangioblastomes du système nerveux central, carcinome à cellules claires), sclérose tubéreuse de Bourneville, cancer papillaire héréditaire ; consultation d’oncogénétique proposée ; facteurs acquis : tabac, obésité, HTA, maladie kystique acquise de l’insuffisance rénale terminale.",
    AFU, saisie=multiple("+Diagnostic avant 46 ans", "+Hémangioblastomes du système nerveux central", "+Sclérose tubéreuse de Bourneville", "Lithiase urinaire récidivante", "Hypertension artérielle")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("rein-s3-crc1", "311-03", "maladies", "Carcinome rénal : sous-types", "multiple", 2,
    "Carcinome à cellules rénales : sous-types histologiques ?",
    ["À cellules claires", "Papillaire", "Chromophobe"],
    ["Rein", "Histologie"],
    "Sous-types",
    "Tumeurs du rein : carcinome à cellules claires (≈ 75 %), papillaire (10 à 15 %), chromophobe, carcinome des tubes collecteurs ; tumeurs bénignes : oncocytome, angiomyolipome (un angiomyolipome volumineux peut saigner) ; le carcinome urothélial des cavités pyélocalicielles relève d’un autre item.",
    AFU, saisie=multiple("+À cellules claires", "+Papillaire", "+Chromophobe", "Urothélial", "Oncocytome")))
C(Carte("rein-s3-ks1", "311-06", "prises-en-charge", "Kyste rénal simple : suivi", "truefalse", 2,
    "Kyste rénal simple : fréquence et suivi, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Échographie"],
    "Suivi",
    "Kyste rénal simple à l’échographie : image ronde, anéchogène, à paroi fine, avec renforcement postérieur ; il est très fréquent après 50 ans et ne demande aucune surveillance s’il est typique (Bosniak I) ; tout critère manquant impose un scanner pour le classer selon Bosniak.",
    BOSNIAK, saisie=vrai_faux("V Très fréquent après 50 ans | Rare après 50 ans", "V Aucune surveillance s’il est typique | Surveillance échographique annuelle s’il est typique", "V Critère manquant : scanner | Critère manquant : simple surveillance clinique")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("rein-ov4-epo1", "311-04", "mecanismes", "Polyglobulie et masse rénale : sécrétion tumorale d’érythropoïétine", "unique", 7,
    "Hémoglobine à {18,5-20,5} g/dL, masse rénale tissulaire : mécanisme ?",
    ["Sécrétion tumorale d’érythropoïétine"],
    ["Syndrome paranéoplasique", "Polyglobulie"],
    "Hormone produite par la tumeur",
    "Le cancer du rein est pourvoyeur de syndromes paranéoplasiques : polyglobulie par sécrétion tumorale d’érythropoïétine, hypercalcémie par sécrétion de PTHrp, HTA par sécrétion de rénine, syndrome de Stauffer (cholestase anictérique régressant après néphrectomie), fièvre et altération de l’état général. Ils régressent après traitement de la tumeur.",
    CFU, saisie=unique("+Sécrétion tumorale d’érythropoïétine", "Sécrétion de PTHrp", "Hypoxie chronique", "Hémoconcentration par déshydratation")))
C(Carte("rein-ov4-hca1", "311-04", "mecanismes", "Hypercalcémie à PTH basse sans lésion osseuse dans un cancer du rein : PTHrp", "unique", 7,
    "Tumeur rénale, hypercalcémie, PTH basse, scintigraphie osseuse normale : mécanisme ?",
    ["Sécrétion de PTHrp"],
    ["PTH freinée", "Pas de lyse osseuse"],
    "Hypercalcémie humorale",
    "Une hypercalcémie avec PTH basse (freinée) chez un patient atteint de cancer, sans métastase osseuse, est une hypercalcémie humorale par sécrétion tumorale de PTHrp, peptide qui mime l’action de la PTH sur l’os et le rein. Le cancer du rein en est une cause classique, comme les carcinomes épidermoïdes. Une PTH élevée orienterait vers une hyperparathyroïdie primaire.",
    CFU, saisie=unique("+Sécrétion de PTHrp", "Sécrétion tumorale d’érythropoïétine", "Métastases osseuses lytiques", "Hyperparathyroïdie primaire")))
C(Carte("rein-ov4-vhl1", "311-02", "maladies", "Hémangioblastome cérébelleux et tumeurs rénales bilatérales : von Hippel-Lindau", "unique", 4,
    "Hémangioblastome cérébelleux, tumeurs rénales bilatérales : syndrome ?",
    ["Maladie de von Hippel-Lindau"],
    ["Forme héréditaire", "Sujet jeune et bilatéralité"],
    "Prédisposition autosomique dominante",
    "La maladie de von Hippel-Lindau (autosomique dominante, gène VHL) associe des carcinomes rénaux à cellules claires multiples et bilatéraux, des hémangioblastomes du système nerveux central et de la rétine, des phéochromocytomes et des kystes rénaux et pancréatiques. Un cancer du rein jeune, bilatéral ou multifocal impose une consultation d’oncogénétique.",
    AFU, saisie=unique("+Maladie de von Hippel-Lindau", "Sclérose tubéreuse de Bourneville", "Neurofibromatose de type 1", "Polykystose rénale autosomique dominante")))
C(Carte("rein-ov4-dial1", "311-02", "etiologies", "Hémodialyse ancienne et kystes rénaux acquis : risque de cancer du rein", "unique", 4,
    "Hémodialyse depuis {10-15} ans, kystes rénaux acquis : risque ?",
    ["Carcinome rénal"],
    ["Maladie kystique acquise", "Insuffisance terminale dialysée"],
    "Dégénérescence des kystes acquis",
    "Chez l’insuffisant rénal chronique dialysé, des kystes rénaux acquis multiples apparaissent avec l’ancienneté de la dialyse (maladie kystique acquise) et exposent à un risque accru de cancer du rein, justifiant une surveillance échographique. Autres facteurs de risque : tabac, obésité, HTA, formes héréditaires (von Hippel-Lindau, sclérose tubéreuse de Bourneville).",
    CFU, saisie=unique("+Carcinome rénal", "Polykystose autosomique dominante", "Angiomyolipome", "Lithiase urique")))
C(Carte("rein-ov4-amp1", "311-03", "maladies", "Masse rénale contenant de la graisse au scanner : angiomyolipome", "unique", 4,
    "Masse rénale de densité négative, graisseuse, au scanner : diagnostic ?",
    ["Angiomyolipome"],
    ["Graisse macroscopique", "Tumeur bénigne"],
    "Densité graisseuse",
    "L’angiomyolipome est une tumeur rénale bénigne faite de vaisseaux, de muscle lisse et de graisse : la graisse macroscopique, de densité négative au scanner (très hyperéchogène en échographie), signe le diagnostic. Multiples et bilatéraux, ils font rechercher une sclérose tubéreuse de Bourneville. Risque principal : hémorragie, surtout au-delà de 4 cm.",
    CFU, saisie=unique("+Angiomyolipome", "Oncocytome", "Carcinome à cellules claires", "Kyste rénal Bosniak II")))
C(Carte("rein-ov4-bos1", "311-05", "imagerie", "Kyste rénal avec nodule tissulaire rehaussé : Bosniak IV", "unique", 7,
    "Kyste rénal au scanner avec nodule tissulaire rehaussé : classification ?",
    ["Bosniak IV"],
    ["Composante tissulaire rehaussée", "Risque élevé de malignité"],
    "Nodule qui prend le contraste",
    "La classification de Bosniak (scanner ou IRM) grade les kystes rénaux : I (simple) et II (cloisons fines, calcifications fines) sont bénins, sans suivi ; IIF justifie une surveillance ; III (paroi ou cloisons épaissies rehaussées) et IV (nodule tissulaire rehaussé) sont suspects de malignité (environ 50 % et 90 %) et relèvent le plus souvent de la chirurgie.",
    BOSNIAK, saisie=unique("+Bosniak IV", "Bosniak I", "Bosniak II", "Bosniak IIF")))
C(Carte("rein-ov4-hem1", "311-05", "imagerie", "Hématurie macroscopique totale chez un fumeur : uroscanner", "unique", 7,
    "Tabagisme, hématurie macroscopique totale, ECBU stérile : imagerie ?",
    ["Uroscanner"],
    ["Tumeur urothéliale à éliminer", "Exploration du haut appareil"],
    "Tabac : risque urothélial",
    "Une hématurie macroscopique totale chez un fumeur, sans infection, impose l’exploration de tout l’appareil urinaire : uroscanner (rein et voie excrétrice) et cystoscopie avec cytologie urinaire (vessie), à la recherche d’une tumeur urothéliale ou rénale. Une échographie isolée ne suffit pas.",
    CFU, saisie=unique("+Uroscanner", "Échographie rénale et vésicale", "IRM pelvienne", "Abdomen sans préparation")))
C(Carte("rein-ov4-bx1", "311-05", "prises-en-charge", "Petite masse rénale avant surveillance active : biopsie percutanée", "unique", 7,
    "Comorbidités, masse rénale solide de {2-3} cm, surveillance envisagée : examen préalable ?",
    ["Biopsie percutanée"],
    ["Petite tumeur", "Décision non chirurgicale"],
    "Preuve histologique avant abstention",
    "La biopsie percutanée d’une masse rénale n’est pas systématique : elle est indiquée quand son résultat modifie la décision, notamment avant une surveillance active d’une petite tumeur chez un patient âgé ou fragile, avant un traitement ablatif (radiofréquence, cryothérapie) ou un traitement systémique d’emblée. Le risque d’essaimage sur le trajet est très faible.",
    AFU, saisie=unique("+Biopsie percutanée", "TEP au FDG", "Scintigraphie osseuse", "Artériographie rénale")))

# --- questions nouvelles v69 ---
C(Carte("v69-311-01", "311-04", "maladies", "Rein, cervelet, rétine", "unique", 7,
    "Cancers des deux reins et hémangioblastome du cervelet : quelle maladie ?",
    ["Von Hippel-Lindau"],
    ["Sujet jeune", "Phéochromocytome possible"],
    "Transmission dominante",
    "La maladie de von Hippel-Lindau (gène VHL) associe carcinomes à cellules claires, hémangioblastomes du cervelet et de la rétine, phéochromocytome, kystes du pancréas.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Von Hippel-Lindau", "Sclérose tubéreuse", "Neurofibromatose 1", "Syndrome de Lynch")))
C(Carte("v69-311-02", "311-04", "scores", "Petite tumeur du rein", "unique", 6,
    "Cancer du rein de {2-3} cm limité au rein : quel stade T ?",
    ["T1a"],
    ["Au plus 4 cm", "Néphrectomie partielle"],
    "Le plus petit",
    "T1a : ≤ 4 cm ; T1b : 4 à 7 cm ; T2 : > 7 cm limité au rein ; T3 : extension à la graisse ou à la veine rénale.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+T1a", "T2", "T3a", "T4")))
C(Carte("v69-311-03", "311-04", "signes", "Moment du saignement", "unique", 5,
    "Hématurie d’un cancer du rein : à quel temps de la miction ?",
    ["Totale"],
    ["Indolore", "Caillots possibles"],
    "Du début à la fin",
    "Un saignement d’origine rénale est présent pendant toute la miction ; initial, il évoque l’urètre ou la prostate ; terminal, la vessie.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Totale", "Initiale", "Terminale", "Entre les mictions")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-311-01", "311-03", "maladies", "Cancer du rein", "unique", 4,
    "Type histologique le plus fréquent du cancer du rein ?",
    ["Carcinome à cellules claires"],
    ["VHL", "75 % des cas"],
    "Diagnostic",
    "Cellules claires ≈ 75 %, papillaire ≈ 10-15 %, chromophobe ≈ 5 %.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Carcinome à cellules claires", "Carcinome papillaire", "Oncocytome à petites cellules", "Carcinome urothélial")))
C(Carte("v70-311-02", "311-04", "signes", "Cancer du rein", "unique", 4,
    "Triade classique du cancer du rein : que comprend-elle avec l’hématurie ?",
    ["Douleur et masse du flanc"],
    ["Rare aujourd’hui", "Forme évoluée"],
    "Sémiologie",
    "Hématurie, douleur lombaire, masse palpable : moins de 10 % des cas.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Douleur et masse du flanc", "Fièvre et frissons", "Dysurie et pollakiurie", "Colique et vomissements répétés")))
C(Carte("v70-311-03", "311-04", "sante-publique", "Cancer du rein", "unique", 4,
    "Cancer du rein : principaux facteurs de risque évitables ?",
    ["Tabac et obésité"],
    ["HTA aussi", "Dialyse longue"],
    "Santé publique",
    "Tabac, surpoids, HTA ; dialyse prolongée (kystes acquis).",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Tabac et obésité", "Soleil et alcool", "Sucre et café", "Bruit et stress")))
C(Carte("v70-311-04", "311-04", "sante-publique", "Cancer du rein", "unique", 4,
    "Cancer du rein : sexe le plus touché ?",
    ["Homme, deux fois plus"],
    ["Âge médian ≈ 67 ans", "Tabac"],
    "Santé publique",
    "Sex-ratio 2 hommes pour 1 femme.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Homme, deux fois plus", "Femme, trois fois plus", "Égalité parfaite", "Femme enceinte")))
C(Carte("v70-311-05", "311-04", "etiologies", "Cancer du rein", "unique", 5,
    "Dialysé depuis dix ans : quelle anomalie du rein peut dégénérer ?",
    ["Kystes acquis"],
    ["Échographie annuelle", "Reins atrophiques"],
    "Étiologie",
    "La dysplasie multikystique acquise expose au carcinome papillaire.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Kystes acquis", "Calculs coralliens", "Diverticules caliciels", "Fibrose hilaire")))
C(Carte("v70-311-06", "311-04", "signes", "Cancer du rein", "unique", 5,
    "Fièvre prolongée inexpliquée, CRP haute, hémocultures négatives : quelle tumeur solide ?",
    ["Cancer du rein"],
    ["Paranéoplasique", "Scanner"],
    "Sémiologie",
    "La fièvre au long cours est un syndrome paranéoplasique du cancer rénal.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Cancer du rein", "Cancer de la peau", "Cancer du testicule", "Cancer de la vessie superficiel")))
C(Carte("v70-311-07", "311-04", "complications", "Cancer du rein", "unique", 5,
    "Cancer du rein : quelles métastases osseuses à la radiographie ?",
    ["Lytiques et soufflantes"],
    ["Très vascularisées", "Fracture"],
    "Complication",
    "Lésions lytiques hypervascularisées, risque hémorragique à la chirurgie.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Lytiques et soufflantes", "Condensantes en ivoire", "Calcifiées en anneau", "Ponctuées en grains")))
C(Carte("v70-311-08", "311-04", "signes", "Cancer du rein", "unique", 5,
    "Cancer du rein avec HTA récente : quelle hormone tumorale ?",
    ["Rénine"],
    ["Paranéoplasique", "Régresse après chirurgie"],
    "Biologie",
    "Sécrétion de rénine ou compression artérielle.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Rénine", "Cortisol", "Calcitonine", "Vasopressine")))
C(Carte("v70-311-09", "311-04", "signes", "Cancer du rein", "unique", 4,
    "Quelle étendue tumorale définit un T2 rénal ?",
    ["Plus de 7 cm, limité"],
    ["TNM", "Sans atteinte veineuse"],
    "Seuil",
    "T1 ≤ 7 cm (T1a ≤ 4 cm), T2 > 7 cm limité au rein, T3 veines ou graisse.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Plus de 7 cm, limité", "Moins de 2 cm", "Atteinte de la veine cave", "Surrénale envahie")))
C(Carte("v70-311-10", "311-04", "signes", "Cancer du rein", "unique", 5,
    "Cancer du rein avec thrombus de la veine rénale : quel stade T ?",
    ["T3a"],
    ["Extension veineuse", "Chirurgie possible"],
    "Évaluation",
    "T3a : veine rénale ou graisse ; T3b-c : veine cave ; T4 : au-delà du fascia de Gerota.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+T3a", "T1b", "T2", "T4")))
C(Carte("v70-311-11", "311-04", "etiologies", "Cancer du rein", "unique", 5,
    "Von Hippel-Lindau : quelle tumeur surrénalienne associée ?",
    ["Phéochromocytome"],
    ["Hémangioblastome", "Dépistage familial"],
    "Étiologie",
    "VHL : cancer rénal, hémangioblastomes, phéochromocytome, tumeurs du pancréas.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Phéochromocytome", "Corticosurrénalome", "Neuroblastome", "Myélolipome")))
C(Carte("v70-311-12", "311-04", "signes", "Cancer du rein", "unique", 4,
    "Cancer du rein : quelle proportion est découverte par hasard ?",
    ["Plus de la moitié"],
    ["Échographie, scanner", "Petite taille"],
    "Fréquence",
    "60 à 70 % sont des incidentalomes.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Plus de la moitié", "Moins de 1 %", "Environ 5 %", "Environ 10 %")))
C(Carte("v70-311-13", "311-04", "complications", "Cancer du rein", "unique", 5,
    "Cancer du rein : métastase tardive possible, après combien de temps ?",
    ["Plus de dix ans"],
    ["Suivi prolongé", "Pancréas, thyroïde"],
    "Complication",
    "Des métastases peuvent survenir plus de 10 ans après la néphrectomie.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Plus de dix ans", "Jamais après un an", "Deux ans au plus", "Six mois au plus")))
C(Carte("v70-311-14", "311-05", "imagerie", "Cancer du rein", "unique", 4,
    "Masse rénale au scanner : quel critère montre qu’elle est tissulaire ?",
    ["Rehaussement après injection"],
    ["> 15-20 UH", "Kyste exclu"],
    "Imagerie",
    "Une prise de contraste > 20 UH signe une masse solide.",
    ("CCAFU · Recommandations cancer du rein (2022-2024)", "https://www.urofrance.org"), saisie=unique("+Rehaussement après injection", "Calcifications fines en périphérie", "Bords nets et ronds", "Calcification fine")))
C(Carte("v70-311-15", "311-05", "imagerie", "Cancer du rein", "unique", 5,
    "Classification de Bosniak : à partir de quel type opère-t-on en général ?",
    ["III"],
    ["Risque malin > 50 %", "Kyste atypique"],
    "Évaluation",
    "IIF : surveiller ; III et IV : exérèse.",
    ("CCAFU · Recommandations cancer du rein (2022-2024)", "https://www.urofrance.org"), saisie=unique("+III", "V", "IIa", "IIF")))
C(Carte("v70-311-16", "311-05", "imagerie", "Cancer du rein", "unique", 5,
    "Kyste rénal Bosniak IIF : quelle conduite ?",
    ["Surveiller par imagerie"],
    ["F pour follow-up", "5 ans"],
    "Repère",
    "Scanner ou IRM à 6 mois puis chaque année pendant 5 ans.",
    ("CCAFU · Recommandations cancer du rein (2022-2024)", "https://www.urofrance.org"), saisie=unique("+Surveiller par imagerie", "Opérer sans délai", "Ne plus rien faire", "Ponctionner et scléroser")))
C(Carte("v70-311-17", "311-05", "biologie", "Cancer du rein", "unique", 4,
    "Tumeur du rein : pourquoi doser la créatinine avant la chirurgie ?",
    ["Prévoir la fonction résiduelle"],
    ["Néphrectomie", "DFG"],
    "Biologie",
    "La fonction rénale oriente vers une chirurgie conservatrice.",
    ("CCAFU · Recommandations cancer du rein (2022-2024)", "https://www.urofrance.org"), saisie=unique("+Prévoir la fonction résiduelle", "Mesurer le thrombus", "Choisir l’antalgique", "Confirmer la nature maligne")))
C(Carte("v70-311-18", "311-05", "medicaments", "Cancer du rein", "unique", 4,
    "Tumeur rénale de 3 cm : quelle chirurgie de référence ?",
    ["Néphrectomie partielle"],
    ["T1a", "Épargne néphronique"],
    "Traitement",
    "Tumorectomie dès que possible pour T1a, voire T1b.",
    ("CCAFU · Recommandations cancer du rein (2022-2024)", "https://www.urofrance.org"), saisie=unique("+Néphrectomie partielle", "Néphrectomie élargie", "Autogreffe", "Surrénalectomie")))
C(Carte("v70-311-19", "311-05", "medicaments", "Cancer du rein", "unique", 5,
    "Petite tumeur rénale chez un patient fragile : quelle option moins invasive ?",
    ["Ablation percutanée"],
    ["Cryothérapie, radiofréquence", "Ou surveillance"],
    "Traitement",
    "Cryoablation, radiofréquence ou surveillance active après biopsie.",
    ("CCAFU · Recommandations cancer du rein (2022-2024)", "https://www.urofrance.org"), saisie=unique("+Ablation percutanée", "Chimiothérapie IV", "Néphrectomie bilatérale", "Radiothérapie du bassin")))
C(Carte("v70-311-20", "311-05", "medicaments", "Cancer du rein", "unique", 5,
    "Cancer du rein métastatique : quels traitements systémiques ?",
    ["Immunothérapie et antiangiogénique"],
    ["Chimiorésistant", "Anti-PD-1"],
    "Repère",
    "Anti-PD-1 associé à un anti-CTLA-4 ou à un inhibiteur du VEGFR.",
    ("CCAFU · Recommandations cancer du rein (2022-2024)", "https://www.urofrance.org"), saisie=unique("+Immunothérapie et antiangiogénique", "Platine et étoposide", "Méthotrexate et 5-FU", "Chimiothérapie par platine seule")))
C(Carte("v70-311-21", "311-05", "imagerie", "Cancer du rein", "unique", 5,
    "Thrombus cave d’un cancer rénal : quel examen précise sa limite haute ?",
    ["IRM"],
    ["Diaphragme", "Voie d’abord"],
    "Exploration",
    "L’IRM (ou l’écho-Doppler) situe le sommet du thrombus.",
    ("CCAFU · Recommandations cancer du rein (2022-2024)", "https://www.urofrance.org"), saisie=unique("+IRM", "Lavement", "Urographie", "Scintigraphie rénale")))
C(Carte("v70-311-22", "311-05", "imagerie", "Cancer du rein", "unique", 5,
    "Cancer du rein : quand faire une imagerie cérébrale ?",
    ["Si signes neurologiques"],
    ["Ou maladie métastatique", "IRM"],
    "Repère",
    "Pas d’imagerie cérébrale systématique dans les formes localisées.",
    ("CCAFU · Recommandations cancer du rein (2022-2024)", "https://www.urofrance.org"), saisie=unique("+Si signes neurologiques", "Chez toute femme", "Avant l’échographie", "Jamais, même métastatique")))
C(Carte("v70-311-23", "311-05", "imagerie", "Cancer du rein", "unique", 5,
    "TEP au FDG et cancer du rein : quelle place dans le bilan initial ?",
    ["Aucune en routine"],
    ["Élimination urinaire", "Faible sensibilité"],
    "Exploration",
    "Le FDG est peu fixé et éliminé par le rein : scanner TAP suffit.",
    ("CCAFU · Recommandations cancer du rein (2022-2024)", "https://www.urofrance.org"), saisie=unique("+Aucune en routine", "Examen de référence", "Remplace le scanner", "Obligatoire avant biopsie")))
C(Carte("v70-311-24", "311-06", "imagerie", "Kyste du rein", "unique", 4,
    "Kyste simple du rein : quel aspect derrière le kyste en échographie ?",
    ["Renforcement postérieur"],
    ["Anéchogène", "Bosniak I"],
    "Imagerie",
    "Le liquide transmet les ultrasons : renforcement en arrière.",
    ("Silverman SG et al. · Classification de Bosniak, version 2019", "https://doi.org/10.1148/radiol.2019182646"), saisie=unique("+Renforcement postérieur", "Bruit parasite", "Queue de comète", "Cône d’ombre postérieur")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-311-25", "311-03", "signes", "Cancer du rein", "unique", 5,
    "Cancer du rein aujourd’hui : comment est-il surtout découvert ?",
    ["Par hasard en imagerie"],
    ["Plus de 60 % des cas", "Échographie"],
    "Sémiologie",
    "Triade douleur, hématurie, masse : moins de 10 % et tardive.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Par hasard en imagerie", "Triade clinique complète", "Hématurie toujours", "Fièvre")))
C(Carte("v70-311-26", "311-03", "complications", "Cancer du rein", "unique", 6,
    "Varicocèle gauche récente après 40 ans : quelle tumeur chercher ?",
    ["Cancer du rein"],
    ["Veine rénale", "Ne se vide pas couché"],
    "Complication",
    "Le thrombus tumoral bloque la veine spermatique gauche.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Cancer du rein", "Cancer du testicule", "Lymphome", "Cancer de vessie")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-311-27", "311-06", "imagerie", "Kyste rénal", "unique", 7,
    "Classification de Bosniak : quel stade impose en général la chirurgie ?",
    ["Stade IV"],
    ["Portion tissulaire rehaussée", "≈ 90 % de cancers"],
    "Évaluation",
    "Le stade IIF appelle une simple surveillance.",
    ("Silverman SG et al. · Classification de Bosniak, version 2019", "https://doi.org/10.1148/radiol.2019182646"), saisie=unique("+Stade IV", "Stade I", "Stade II", "Stade IIF")))
C(Carte("v70-311-28", "311-06", "signes", "Kyste rénal", "unique", 6,
    "Kyste rénal : que voit-on à l’échographie si le contenu n’est pas pur ?",
    ["Échos internes"],
    ["Saignement ou infection", "Contrôle par scanner"],
    "Sémiologie",
    "La paroi épaissie est aussi un critère atypique.",
    ("Silverman SG et al. · Classification de Bosniak, version 2019", "https://doi.org/10.1148/radiol.2019182646"), saisie=unique("+Échos internes", "Cône d’ombre", "Halo vasculaire", "Flux doppler")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-311-29", "311-04", "mecanismes", "Cancer du rein", "unique", 7,
    "Cancer du rein : de quelle structure du néphron naît la forme à cellules claires ?",
    ["Tube proximal"],
    ["75 % des cas", "Gène VHL inactivé"],
    "Anatomie",
    "Très vascularisé.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Tube proximal", "Glomérule", "Tube collecteur", "Uretère")))
C(Carte("v70-311-30", "311-04", "maladies", "Cancer du rein", "unique", 7,
    "Cancer du rein : quel est le deuxième type histologique ?",
    ["Papillaire"],
    ["10 à 15 %", "Peu rehaussé au scanner"],
    "Diagnostic",
    "Chromophobe : 5 %.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Papillaire", "Neuroendocrine", "Épidermoïde", "Germinal")))
C(Carte("v70-311-31", "311-04", "signes", "Cancer du rein", "unique", 7,
    "Cancer du rein chez l’enfant de 3 ans : comment s’appelle-t-il ?",
    ["Néphroblastome"],
    ["Tumeur de Wilms", "Masse palpée par les parents"],
    "Sémiologie",
    "Ne pas palper à répétition.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Néphroblastome", "Neuroblastome", "Rhabdomyosarcome", "Rétinoblastome")))
C(Carte("v70-311-32", "311-04", "complications", "Cancer du rein", "unique", 7,
    "Angiomyolipome rompu : quel tableau brutal ?",
    ["Hématome rétropéritonéal"],
    ["Douleur lombaire et choc", "Syndrome de Wunderlich"],
    "Complication",
    "Embolisation.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+Hématome rétropéritonéal", "Péritonite", "Thrombose cave", "Pneumothorax")))
C(Carte("v70-311-33", "311-05", "imagerie", "Cancer du rein", "unique", 7,
    "Tumeur rénale : quels temps du scanner sont indispensables ?",
    ["Sans puis avec injection"],
    ["Mesure du rehaussement", "Temps artériel et néphrographique"],
    "Imagerie",
    "Rehaussement supérieur à 15-20 UH.",
    ("CCAFU · Recommandations cancer du rein (2022-2024)", "https://www.urofrance.org"), saisie=unique("+Sans puis avec injection", "Tardif seul", "Osseux seul", "Expiratoire")))
C(Carte("v70-311-34", "311-05", "imagerie", "Cancer du rein", "unique", 7,
    "Bosniak I : que faire de ce kyste ?",
    ["Rien"],
    ["Paroi fine, liquide pur", "Très fréquent après 50 ans"],
    "Imagerie",
    "Aucune surveillance.",
    ("CCAFU · Recommandations cancer du rein (2022-2024)", "https://www.urofrance.org"), saisie=unique("+Rien", "IRM annuelle", "Ponction", "Scanner à 3 mois")))
C(Carte("v70-311-35", "311-05", "medicaments", "Cancer du rein", "unique", 7,
    "Cancer du rein localisé de plus de 7 cm : quelle opération ?",
    ["Néphrectomie élargie"],
    ["Voie coelioscopique si possible", "Surrénale conservée"],
    "Traitement",
    "Suivi du DFG ensuite.",
    ("CCAFU · Recommandations cancer du rein (2022-2024)", "https://www.urofrance.org"), saisie=unique("+Néphrectomie élargie", "Énucléation simple", "Cystectomie", "Embolisation seule")))
C(Carte("v70-311-36", "311-05", "scores", "Cancer du rein", "unique", 7,
    "Cancer du rein : quel grade histologique est utilisé ?",
    ["ISUP"],
    ["De 1 à 4", "Aspect des nucléoles"],
    "Évaluation",
    "Remplace Fuhrman.",
    ("CCAFU · Recommandations cancer du rein (2022-2024)", "https://www.urofrance.org"), saisie=unique("+ISUP", "Child", "Breslow", "Dukes")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-311-37", "311-01", "etiologies", "Cancer du rein", "unique", 7,
    "Cancer du rein : quel facteur lié à la dialyse ?",
    ["Dysplasie multikystique acquise"],
    ["Après plusieurs années", "Échographie annuelle"],
    "Risque",
    "HTA, obésité, tabac sinon.",
    ("INCa · Cancer du rein", "https://www.e-cancer.fr"), saisie=unique("+Dysplasie multikystique acquise", "Hémodialyse par cathéter", "Néphrocalcinose", "Héparine")))
C(Carte("v70-311-38", "311-03", "maladies", "Cancer du rein", "unique", 7,
    "Cancer du rein à cellules claires : quel gène est en cause ?",
    ["VHL"],
    ["Bras court du chromosome 3", "Angiogenèse"],
    "Génétique",
    "D’où les antiangiogéniques.",
    ("Collège français des urologues · Référentiel", "https://www.urofrance.org"), saisie=unique("+VHL", "TP53", "MEN1", "APC")))
C(Carte("v70-311-39", "311-06", "complications", "Kyste rénal", "unique", 7,
    "Kystes rénaux multiples et père dialysé : quelle maladie ?",
    ["Polykystose autosomique dominante"],
    ["Gros reins", "Anévrismes cérébraux"],
    "Complication",
    "Gènes PKD1 et PKD2.",
    ("Silverman SG et al. · Classification de Bosniak, version 2019", "https://doi.org/10.1148/radiol.2019182646"), saisie=unique("+Polykystose autosomique dominante", "Kystes simples", "Sclérose tubéreuse", "Rein en éponge")))
