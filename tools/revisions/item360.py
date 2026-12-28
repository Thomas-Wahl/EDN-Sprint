"""Item 360 · Pneumothorax."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEP = ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr")
SPLF = ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr")
BTS = ("British Thoracic Society · Guideline for pleural disease, Thorax 2023", "https://doi.org/10.1136/thorax-2022-219784")

LOT = Lot(items=[360], theme={360: "pneumo"}, icone={360: "lungs"}, etiquette={360: "Pneumothorax"})
C = LOT.cartes.append

C(Carte("pnx-def", "360-01", "maladies", "Définition du pneumothorax", "single", 1,
    "Définition du pneumothorax ?",
    ["Air dans la cavité pleurale"],
    ["Plèvre", "Décollement du poumon"],
    "Air",
    "Le pneumothorax est la présence d’air dans la cavité pleurale, entre plèvre viscérale et plèvre pariétale, entraînant un collapsus partiel ou complet du poumon. Il est spontané (primaire ou secondaire) ou traumatique (dont iatrogène).",
    CEP, saisie=unique("+Air dans la cavité pleurale", "Liquide dans la cavité pleurale", "Air dans le médiastin", "Air dans le parenchyme pulmonaire")))
C(Carte("pnx-types", "360-02", "mecanismes", "Primaire ou secondaire", "sort", 1,
    "Pneumothorax spontané primaire ou secondaire ?",
    ["Primaire : poumon sain, homme jeune longiligne fumeur ; secondaire : poumon pathologique"],
    ["Blebs apicaux", "BPCO"],
    "Terrain",
    "Pneumothorax spontané primaire : poumon apparemment sain, rupture de blebs ou de bulles sous-pleurales apicales, homme jeune, grand et mince, fumeur (tabac, cannabis). Secondaire : complication d’une maladie pulmonaire (BPCO et emphysème le plus souvent, mucoviscidose, pneumocystose, tuberculose, histiocytose langerhansienne, lymphangioléiomyomatose, endométriose thoracique cataméniale), plus grave car sur réserve respiratoire réduite.",
    CEP, saisie=tri("Primaire", "Secondaire", a=["Homme de 20 ans, grand et mince", "Rupture de blebs apicaux", "Fumeur de cannabis sans maladie pulmonaire"], b=["BPCO emphysémateuse", "Mucoviscidose", "Pneumocystose"])))
C(Carte("pnx-clinique", "360-03", "signes", "Clinique du pneumothorax", "multi", 1,
    "Signes d’un pneumothorax ?",
    ["Douleur thoracique brutale latérale, dyspnée, abolition du murmure, tympanisme"],
    ["Triade", "Toux sèche"],
    "Clinique",
    "Douleur thoracique brutale, latérale, de type pleural, augmentée par l’inspiration et la toux, avec dyspnée et toux sèche. Examen du côté atteint : diminution ou abolition du murmure vésiculaire, tympanisme à la percussion, abolition des vibrations vocales, parfois distension de l’hémithorax. L’examen peut être normal si le décollement est minime.",
    CEP, saisie=multiple("+Douleur thoracique brutale latérale", "+Abolition du murmure vésiculaire", "+Tympanisme", "+Abolition des vibrations vocales", "Matité déclive", "Crépitants bilatéraux")))
C(Carte("pnx-diff", "360-03", "maladies", "Diagnostics différentiels", "multi", 2,
    "Diagnostics différentiels d’un pneumothorax ?",
    ["Embolie pulmonaire, syndrome coronarien, péricardite, dissection, bulle géante"],
    ["Douleur thoracique", "Scanner si doute"],
    "Différentiel",
    "Toute douleur thoracique aiguë : embolie pulmonaire, syndrome coronaire aigu, péricardite, dissection aortique, pleurésie, pneumopathie. Sur l’imagerie, une bulle d’emphysème géante peut simuler un pneumothorax : un drain posé dans une bulle provoque une fistule ; le scanner tranche en cas de doute chez l’emphysémateux.",
    CEP, saisie=multiple("+Embolie pulmonaire", "+Syndrome coronaire aigu", "+Péricardite", "+Bulle d’emphysème géante", "Appendicite", "Pyélonéphrite")))
C(Carte("pnx-radio", "360-04", "imagerie", "Sémiologie radiologique", "multi", 1,
    "Signes radiographiques d’un pneumothorax ?",
    ["Hyperclarté avasculaire périphérique, liseré pleural viscéral"],
    ["Radiographie de face en inspiration", "Échographie"],
    "Radiographie",
    "Radiographie de face debout en inspiration : hyperclarté avasculaire (sans trame vasculaire) périphérique, limitée en dedans par un fin liseré correspondant à la plèvre viscérale, moignon pulmonaire rétracté vers le hile. Le cliché en expiration n’est plus recommandé. L’échographie (absence de glissement pleural, point poumon) et le scanner aident dans les cas difficiles ou chez le traumatisé couché.",
    CEP, saisie=multiple("+Hyperclarté avasculaire périphérique", "+Liseré pleural viscéral", "+Poumon rétracté vers le hile", "Opacité déclive à limite supérieure concave", "Bronchogramme aérique", "Images en verre dépoli")))
C(Carte("pnx-moyen", "360-05", "imagerie", "Pneumothorax d’abondance moyenne", "single", 2,
    "Radiographie : liseré pleural décollé sur toute la hauteur axillaire, poumon non rétracté au hile. Abondance ?",
    ["Pneumothorax de grande abondance"],
    ["Toute la hauteur", "Exsufflation"],
    "Abondance",
    "Selon les recommandations françaises, un pneumothorax est de grande abondance quand le décollement s’étend sur toute la hauteur de la ligne axillaire, et de petite abondance quand il est partiel (souvent apical). Les recommandations britanniques retiennent un décollement de plus de 2 cm au niveau du hile. Le traitement dépend surtout de la tolérance clinique.",
    SPLF, saisie=unique("+Pneumothorax de grande abondance", "Pneumothorax de petite abondance", "Pneumothorax compressif", "Pas de pneumothorax")))
C(Carte("pnx-complet", "360-06", "imagerie", "Pneumothorax complet", "multi", 2,
    "Radiographie d’un pneumothorax complet : signes ?",
    ["Poumon rétracté au hile, hémithorax hyperclair sans trame"],
    ["Parenchyme collabé", "Signes de compression"],
    "Complet",
    "Pneumothorax complet : poumon entièrement rétracté en moignon au hile, hémithorax hyperclair sans trame vasculaire. Rechercher des signes de compression : déviation du médiastin et de la trachée du côté opposé, abaissement de la coupole diaphragmatique, élargissement des espaces intercostaux. Un niveau hydroaérique évoque un hémopneumothorax.",
    CEP, saisie=multiple("+Poumon rétracté en moignon au hile", "+Hémithorax hyperclair", "+Déviation médiastinale controlatérale si compressif", "Ascension de la coupole du côté atteint", "Attraction du médiastin du côté atteint", "Opacité lobaire systématisée")))
C(Carte("pnx-etio", "360-07", "etiologies", "Causes de pneumothorax", "match", 2,
    "Associe chaque contexte au type de pneumothorax.",
    ["Jeune fumeur sain : spontané primaire ; BPCO : secondaire ; pose de voie sous-clavière : iatrogène"],
    ["Traumatique", "Cataménial"],
    "Contexte",
    "Spontané primaire : sujet jeune sans maladie pulmonaire connue. Spontané secondaire : maladie pulmonaire sous-jacente (BPCO, mucoviscidose, infection, maladie kystique). Traumatique : traumatisme thoracique fermé (fracture de côte) ou pénétrant. Iatrogène : ponction pleurale, voie veineuse sous-clavière, biopsie, ventilation mécanique. Cataménial : récidive au moment des règles (endométriose thoracique).",
    CEP, saisie=appariement(("Homme de 22 ans, fumeur, sans antécédent", "Spontané primaire"), ("BPCO emphysémateuse", "Spontané secondaire"), ("Après pose d’une voie sous-clavière", "Iatrogène"), ("Récidive au moment des règles", "Cataménial"), ("Fractures de côtes après chute", "Traumatique"))))
C(Carte("pnx-gravite", "360-08", "signes", "Signes de gravité", "multi", 1,
    "Signes de gravité d’un pneumothorax ?",
    ["Détresse respiratoire, hypotension, turgescence jugulaire, déviation médiastinale"],
    ["Compressif", "Urgence"],
    "Gravité",
    "Gravité : détresse respiratoire (polypnée supérieure à 30, cyanose, SpO2 basse), signes de compression avec retentissement hémodynamique (tachycardie supérieure à 120, hypotension, turgescence jugulaire, pouls paradoxal), bilatéralité, pneumothorax sur poumon pathologique ou unique, hémopneumothorax. Le pneumothorax compressif (sous tension) est une urgence vitale.",
    SPLF, saisie=multiple("+Hypotension artérielle", "+Turgescence jugulaire", "+Polypnée supérieure à 30", "+Déviation médiastinale controlatérale", "Douleur latérale isolée", "Toux sèche")))
C(Carte("pnx-compressif", "360-08", "prises-en-charge", "Pneumothorax compressif", "single", 1,
    "Pneumothorax suffocant avec hypotension : premier geste ?",
    ["Exsufflation à l’aiguille immédiate"],
    ["Sans attendre la radiographie", "Puis drainage"],
    "Urgence",
    "Un pneumothorax compressif avec instabilité hémodynamique se décomprime immédiatement, sans attendre l’imagerie : exsufflation à l’aiguille (2e espace intercostal sur la ligne médioclaviculaire ou 4e-5e espace sur la ligne axillaire moyenne), oxygène, puis drainage pleural.",
    SPLF, saisie=unique("+Exsufflation à l’aiguille immédiate", "Radiographie de thorax d’abord", "Scanner thoracique", "Oxygène et surveillance")))
C(Carte("pnx-gravite-ordre", "360-08", "prises-en-charge", "Hiérarchie de la prise en charge", "order", 2,
    "Classe la prise en charge d’un pneumothorax spontané primaire mal toléré.",
    ["Oxygène, radiographie, exsufflation, contrôle, drainage si échec"],
    ["Stratégie", "Échec"],
    "Étapes",
    "Pneumothorax spontané primaire de grande abondance ou symptomatique, sans instabilité : oxygène et antalgiques, radiographie de confirmation, exsufflation à l’aiguille (ou mise en place d’un petit drain), radiographie de contrôle, puis drainage si l’exsufflation échoue. Un pneumothorax de petite abondance bien toléré peut être simplement surveillé.",
    SPLF, saisie=ordre("Oxygène et antalgiques", "Radiographie de thorax", "Exsufflation", "Radiographie de contrôle", "Drainage si échec")))
C(Carte("pnx-exsuff", "360-09", "prises-en-charge", "Exsufflation pleurale", "truefalse", 2,
    "Exsufflation d’un pneumothorax : vrai ou faux ?",
    ["Aiguille ou cathéter, 2e espace médioclaviculaire, primaire symptomatique, en ambulatoire possible"],
    ["Première intention", "Contrôle radiographique"],
    "Exsufflation",
    "L’exsufflation consiste à évacuer l’air par une aiguille ou un cathéter, au 2e espace intercostal sur la ligne médioclaviculaire (ou en axillaire), raccordé à une seringue et un robinet, puis retiré. Elle est la première intention dans le pneumothorax spontané primaire de grande abondance ou symptomatique, et permet une prise en charge ambulatoire si le contrôle est satisfaisant. Moins indiquée dans le secondaire.",
    SPLF, saisie=vrai_faux("V Elle se fait au 2e espace intercostal médioclaviculaire | Elle se fait au 8e espace intercostal", "V Elle est la première intention du primaire symptomatique | Elle est réservée aux échecs du drainage", "F Elle impose une anesthésie générale | Elle se fait sous anesthésie locale", "V Une radiographie de contrôle suit le geste | Le geste n’est pas suivi d’une radiographie")))
C(Carte("pnx-drainage", "360-10", "prises-en-charge", "Drainage pleural", "multi", 2,
    "Indications du drainage pleural dans le pneumothorax ?",
    ["Échec d’exsufflation, secondaire, bilatéral, hémopneumothorax, ventilation mécanique"],
    ["Triangle de sécurité", "Valve ou aspiration"],
    "Drainage",
    "Drainage pleural : échec de l’exsufflation, pneumothorax secondaire mal toléré ou de grande abondance, bilatéral, hémopneumothorax, pneumothorax sous ventilation mécanique, après décompression d’un pneumothorax compressif. Pose dans le triangle de sécurité axillaire (4e-5e espace, ligne axillaire moyenne), au bord supérieur de la côte inférieure, raccord à une valve unidirectionnelle ou à un bocal avec aspiration douce.",
    SPLF, saisie=multiple("+Échec de l’exsufflation", "+Hémopneumothorax", "+Pneumothorax sous ventilation mécanique", "+Pneumothorax bilatéral", "Pneumothorax minime bien toléré", "Premier épisode primaire de petite abondance")))
C(Carte("pnx-recidive", "360-11", "prises-en-charge", "Prévention des récidives", "multi", 1,
    "Mesures de prévention des récidives de pneumothorax ?",
    ["Arrêt du tabac et du cannabis, pleurodèse après récidive"],
    ["Thoracoscopie", "Talcage"],
    "Récidive",
    "Le risque de récidive est d’environ 30 % après un premier pneumothorax primaire. Prévention : arrêt du tabac et du cannabis (mesure majeure). Pleurodèse chirurgicale par vidéothoracoscopie (abrasion, pleurectomie, talcage, avec résection des bulles) après une récidive homolatérale, dès le premier épisode en cas de pneumothorax secondaire, bilatéral, de fuite persistante ou de profession à risque (pilote, plongeur).",
    CEP, saisie=multiple("+Arrêt du tabac", "+Arrêt du cannabis", "+Pleurodèse après récidive", "+Pleurodèse dès le premier épisode chez un plongeur professionnel", "Corticothérapie inhalée", "Repos strict prolongé")))
C(Carte("pnx-conseils", "360-11", "prises-en-charge", "Conseils après un pneumothorax", "truefalse", 2,
    "Conseils après un pneumothorax spontané : vrai ou faux ?",
    ["Pas d’avion avant guérison radiologique ; plongée contre-indiquée sauf pleurodèse"],
    ["Variation de pression", "Consulter si douleur"],
    "Conseils",
    "Après un pneumothorax : pas de voyage en avion avant la résolution radiologique (en pratique une à deux semaines après), contre-indication définitive de la plongée sous-marine en bouteille sauf pleurectomie bilatérale, arrêt du tabac et du cannabis, consultation immédiate en cas de nouvelle douleur ou dyspnée.",
    CEP, saisie=vrai_faux("V L’avion est déconseillé avant la guérison radiologique | L’avion est autorisé dès le lendemain du drainage", "V La plongée en bouteille est contre-indiquée | La plongée en bouteille est autorisée", "F Le sport est interdit à vie | Le sport est repris après guérison", "V Le cannabis favorise la récidive | Le cannabis protège de la récidive")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "pnx-clinique": "pneumothorax-diagnostic",
    "pnx-def": "edn-360-air",
    "pnx-types": "edn-360-blebs",
    "pnx-radio": "edn-360-ligne",
    "pnx-etio": "edn-360-secondaire",
    "pnx-gravite": "edn-360-tension",
    "pnx-exsuff": "edn-360-decompression",
    "pnx-drainage": "edn-360-drain",
    "pnx-recidive": "edn-360-sevrage"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("pnx-v-exsuff", "360-09", "prises-en-charge", "Exsufflation pleurale", "single", 6,
    "Pneumothorax spontané primaire, grande abondance, dyspnée. Geste de première intention ?",
    ["Exsufflation"],
    ["Aiguille", "2e espace", "Ambulatoire"],
    "Première intention",
    "Exsufflation : aspiration à l’aiguille ou au cathéter (2e espace intercostal sur la ligne médioclaviculaire ou voie axillaire), indiquée en première intention dans le pneumothorax spontané primaire symptomatique ; prise en charge ambulatoire possible. Drainage si échec, pneumothorax secondaire mal toléré ou traumatique.",
    SPLF, saisie=unique("+Exsufflation", "Pleurodèse par talc", "Thoracotomie", "Ventilation non invasive")))
C(Carte("pnx-v-radio", "360-04", "imagerie", "Sémiologie radiologique du pneumothorax", "truefalse", 6,
    "Radiographie d’un pneumothorax : vrai ou faux ?",
    ["Hyperclarté sans trame, liseré viscéral"],
    ["Vaisseaux", "Bordure", "Piège"],
    "Cliché de face",
    "Signes : hyperclarté périphérique avasculaire (sans trame), liseré pleural viscéral fin délimitant le poumon décollé. Cliché de face en inspiration (l’expiration n’est pas recommandée). Pièges : pli cutané, bulle d’emphysème (scanner au moindre doute).",
    CEP, saisie=vrai_faux("V La trame vasculaire disparaît au-delà du liseré | La trame vasculaire persiste au-delà du liseré",
                          "V Le cliché en expiration n’est pas recommandé | Le cliché en expiration est recommandé",
                          "F Un pli cutané ne mime pas un pneumothorax | Un pli cutané peut mimer un pneumothorax")))
C(Carte("pnx-v-etio", "360-07", "etiologies", "Type de pneumothorax", "single", 5,
    "Pneumothorax chez un emphysémateux : type ?",
    ["Spontané secondaire"],
    ["Poumon malade", "Bulles", "Terrain"],
    "Pathologie sous-jacente",
    "Pneumothorax spontané primaire : sujet jeune, longiligne, fumeur, sans maladie pulmonaire connue (blebs apicaux). Secondaire : maladie pulmonaire sous-jacente (BPCO-emphysème, mucoviscidose, pneumocystose, LAM, endométriose). Traumatique : traumatisme ou iatrogène (voie veineuse centrale, ponction).",
    CEP, saisie=unique("+Spontané secondaire", "Spontané primaire idiopathique", "Iatrogène", "Traumatique fermé")))
C(Carte("pnx-v-def", "360-01", "maladies", "Définition du pneumothorax", "truefalse", 5,
    "Définition du pneumothorax : vrai ou faux ?",
    ["Air dans la cavité pleurale"],
    ["Plèvre", "Feuillets", "Gaz"],
    "Définition",
    "Pneumothorax : présence d’air dans la cavité pleurale, entre plèvre viscérale et plèvre pariétale, entraînant un collapsus pulmonaire plus ou moins complet. Le pneumomédiastin (air dans le médiastin) est une entité distincte.",
    CEP, saisie=vrai_faux("V C’est de l’air entre les deux feuillets pleuraux | C’est de l’air dans le médiastin",
                          "V Il est primaire sans maladie pulmonaire connue | Il est primaire en cas de BPCO connue",
                          "F Le pneumomédiastin en est un synonyme | Le pneumomédiastin est une entité distincte")))
C(Carte("pnx-v-grav", "360-05", "imagerie", "Gravité radiologique du pneumothorax", "multi", 6,
    "Radiographie d’un pneumothorax : signes radiologiques de gravité ?",
    ["Déviation médiastinale, coupole abaissée, niveau liquide"],
    ["Compression", "Tension", "Sang"],
    "Compressif ou associé",
    "Signes radiologiques de gravité : déviation du médiastin du côté opposé et abaissement de la coupole (pneumothorax compressif, dont le diagnostic reste clinique), niveau hydro-aérique (hémopneumothorax), pneumothorax bilatéral, poumon sous-jacent pathologique.",
    CEP, saisie=multiple("+Déviation médiastinale controlatérale", "+Abaissement de la coupole", "+Niveau hydro-aérique", "Liseré apical de 1 cm", "Trame visible jusqu’à la paroi")))
C(Carte("pnx-v-complet", "360-06", "imagerie", "Pneumothorax complet", "single", 6,
    "Radiographie : poumon rétracté au hile, hémithorax hyperclair sans trame. Diagnostic ?",
    ["Pneumothorax complet"],
    ["Moignon", "Totalité", "Collapsus"],
    "Tout l’hémithorax",
    "Pneumothorax complet : le poumon est rétracté en moignon au hile, l’hémithorax est hyperclair sans trame vasculaire. Rechercher une déviation médiastinale controlatérale (compression) et un niveau liquide.",
    CEP, saisie=unique("+Pneumothorax complet", "Pneumothorax partiel apical", "Atélectasie complète", "Bulle d’emphysème géante")))
C(Carte("pnx-w-exsuff-site", "360-09", "methodologie", "Exsufflation pleurale", "single", 6,
    "Exsufflation d’un pneumothorax : site de ponction habituel ?",
    ["2e espace médioclaviculaire"],
    ["Antérieur", "Aiguille", "Côte"],
    "Repère antérieur",
    "L’exsufflation se fait à l’aiguille ou au cathéter au 2e espace intercostal, ligne médioclaviculaire (ou 4e-5e espace axillaire), au bord supérieur de la côte inférieure.",
    SPLF, saisie=unique("+2e espace médioclaviculaire", "10e espace paravertébral", "Creux sus-claviculaire", "Bord inférieur de la côte supérieure")))
C(Carte("pnx-w-radio-exp", "360-04", "imagerie", "Radiographie du pneumothorax", "single", 6,
    "Suspicion de pneumothorax : cliché recommandé ?",
    ["Face en inspiration"],
    ["Debout", "Liseré", "Expiration"],
    "Cliché standard",
    "La radiographie de face en inspiration, debout, suffit ; le cliché en expiration n’est plus recommandé. Signes : liseré pleural viscéral, hyperclarté avasculaire périphérique.",
    SPLF, saisie=unique("+Face en inspiration", "Profil couché", "Face en expiration forcée", "Cliché en décubitus latéral")))
C(Carte("pnx-w-etio-iatro", "360-07", "etiologies", "Pneumothorax iatrogène", "single", 6,
    "Dyspnée après pose d’un cathéter veineux sous-clavier : complication ?",
    ["Pneumothorax iatrogène"],
    ["Ponction", "Plèvre", "Geste"],
    "Complication d’un acte",
    "Les pneumothorax iatrogènes surviennent après cathétérisme sous-clavier, ponction pleurale, biopsie transthoracique, ventilation mécanique. Le spontané primaire touche le jeune fumeur longiligne.",
    CEP, saisie=unique("+Pneumothorax iatrogène", "Embolie gazeuse", "Hémothorax spontané", "Tamponnade péricardique par plaie du ventricule")))
C(Carte("pnx-w-def-vf", "360-01", "maladies", "Définition du pneumothorax", "truefalse", 6,
    "Pneumothorax, types et terrain : vrai ou faux ?",
    ["Épanchement gazeux pleural"],
    ["Plèvre", "Poumon", "Décollement"],
    "Cavité virtuelle",
    "Le pneumothorax est un épanchement d’air dans la cavité pleurale, décollant le poumon de la paroi ; il peut être spontané (primaire ou secondaire), traumatique ou iatrogène.",
    CEP, saisie=vrai_faux("V L’air se situe entre plèvre viscérale et pariétale | L’air se situe dans le médiastin",
                          "V Il peut être traumatique | Il est d’origine spontanée dans chaque cas",
                          "V Le spontané primaire touche des poumons sains | Le spontané primaire touche des poumons emphysémateux")))
C(Carte("pnx-w-moyen-mesure", "360-05", "imagerie", "Abondance du pneumothorax", "single", 6,
    "Mesure radiographique d’un grand pneumothorax selon les recommandations britanniques ?",
    ["Décollement ≥ 2 cm au hile"],
    ["Distance", "Paroi", "Grande abondance"],
    "Seuil d’abondance",
    "Un pneumothorax est considéré comme grand si la distance entre paroi et poumon au niveau du hile est ≥ 2 cm (BTS) ; la tolérance clinique prime sur la taille pour décider d’un geste.",
    BTS, saisie=unique("+Décollement ≥ 2 cm au hile", "Décollement apical de 5 mm", "Hyperclarté de quelques millimètres", "Décollement de 1 cm à la base")))
C(Carte("pnx-w-complet-sign", "360-06", "imagerie", "Pneumothorax complet", "single", 6,
    "Pneumothorax complet avec médiastin refoulé et coupole abaissée : signification ?",
    ["Pneumothorax sous tension"],
    ["Compression", "Retour veineux", "Urgence"],
    "Mécanisme de soupape",
    "Un pneumothorax complet avec déviation médiastinale controlatérale et coupole abaissée évoque un pneumothorax compressif ; s’il y a retentissement hémodynamique, exsufflation immédiate sans attendre la radiographie.",
    CEP, saisie=unique("+Pneumothorax sous tension", "Atélectasie", "Pleurésie", "Emphysème bulleux sans décollement")))
C(Carte("pnx-w-clin-tymp", "360-03", "signes", "Examen d’un pneumothorax", "single", 6,
    "Pneumothorax : résultat de la percussion du côté atteint ?",
    ["Tympanisme"],
    ["Sonorité", "Air", "Hémithorax"],
    "Hypersonorité",
    "Triade de Galliard : tympanisme, abolition des vibrations vocales et du murmure vésiculaire. La matité oriente vers un épanchement liquidien.",
    CEP, saisie=unique("+Tympanisme", "Matité", "Sonorité normale", "Matité déclive mobile avec la position")))
C(Carte("pnx-w-grav-bilat", "360-08", "signes", "Gravité d’un pneumothorax", "single", 6,
    "Pneumothorax : terrain imposant une prise en charge plus agressive ?",
    ["BPCO sous-jacente"],
    ["Réserve", "Secondaire", "Insuffisance respiratoire"],
    "Faible réserve",
    "Gravité : détresse respiratoire, instabilité hémodynamique, pneumothorax bilatéral ou sous tension, terrain respiratoire sous-jacent (BPCO), hémopneumothorax. Le spontané secondaire est en général drainé.",
    CEP, saisie=unique("+BPCO sous-jacente", "Âge de 20 ans", "Sexe masculin", "Morphotype longiligne")))
C(Carte("pnx-w-drain-hemo", "360-10", "prises-en-charge", "Drainage pleural", "single", 6,
    "Traumatisé, pneumothorax avec niveau hydroaérique abondant : geste ?",
    ["Drainage pleural"],
    ["Sang", "Gros calibre", "Hémothorax"],
    "Évacuation de l’air et du sang",
    "Un hémopneumothorax, un pneumothorax secondaire, bilatéral, sous ventilation mécanique ou un échec d’exsufflation relèvent du drainage pleural.",
    CEP, saisie=unique("+Drainage pleural", "Exsufflation", "Surveillance simple", "Oxygénothérapie à domicile")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("pnx-y-gr1", "360-08", "signes", "Pneumothorax compressif", "multi", 5,
    "Signes d’un pneumothorax compressif ?",
    ["Hypotension", "Turgescence jugulaire", "Déviation trachéale"],
    ["Retour veineux", "Médiastin", "Tension"],
    "Compression",
    "Le pneumothorax sous tension associe détresse respiratoire, tachycardie > 120/min, hypotension, turgescence jugulaire et déviation controlatérale du médiastin et de la trachée : décompression immédiate.",
    CEP, saisie=multiple("+Hypotension", "+Turgescence jugulaire", "+Déviation trachéale controlatérale", "Hippocratisme digital", "Fièvre à 39 °C")))
C(Carte("pnx-y-gr2", "360-08", "prises-en-charge", "Site d’exsufflation", "match", 5,
    "Associez le geste au site de ponction.",
    ["Exsufflation : 2e espace, ligne médioclaviculaire", "Drain : 4e-5e espace, ligne axillaire moyenne"],
    ["Antérieur", "Latéral", "Côte"],
    "Repères",
    "Exsufflation à l’aiguille : 2e espace intercostal sur la ligne médioclaviculaire (ou 4e-5e espace axillaire) ; drainage : 4e-5e espace sur la ligne axillaire moyenne, dans le triangle de sécurité.",
    BTS, saisie=appariement(("Exsufflation à l’aiguille", "2e espace, ligne médioclaviculaire"), ("Drain thoracique", "4e-5e espace, ligne axillaire moyenne"), ("Repère supérieur du triangle de sécurité", "Creux axillaire"))))
C(Carte("pnx-y-gr3", "360-08", "prises-en-charge", "Pneumothorax bien toléré", "truefalse", 5,
    "Prise en charge d’un pneumothorax spontané : vrai ou faux ?",
    ["Vrai"],
    ["Abondance", "Tolérance", "Poumon sain"],
    "Stratégie",
    "Un pneumothorax spontané primaire de petite abondance bien toléré peut être surveillé ; de grande abondance ou symptomatique, il est exsufflé ou drainé par un petit drain ; le spontané secondaire (BPCO) est en général drainé.",
    SPLF, saisie=vrai_faux("V Un petit pneumothorax bien toléré peut être surveillé | Un petit pneumothorax bien toléré impose une chirurgie",
                           "V Le secondaire sur BPCO est en général drainé | Le secondaire sur BPCO est simplement surveillé",
                           "V L’exsufflation est possible en cas de grande abondance | L’exsufflation est interdite en cas de grande abondance")))
C(Carte("pnx-y-gr4", "360-08", "seuils", "Tachycardie de gravité", "value", 5,
    "Pneumothorax : fréquence cardiaque au-delà de laquelle on parle de gravité ?",
    ["120"],
    ["Pouls", "Tolérance", "Battements"],
    "Seuil",
    "Signes de gravité : fréquence respiratoire > 30/min, fréquence cardiaque > 120/min, hypotension, désaturation, signes de compression ; tout pneumothorax mal toléré impose une évacuation urgente.",
    CEP, saisie=curseur("Fréquence cardiaque", 120, 60, 200, 10, "/min")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("pnx-u-echo", "360-04", "imagerie", "Échographie du pneumothorax", "single", 5,
    "Échographie pleurale : signe évoquant un pneumothorax ?",
    ["Abolition du glissement pleural"],
    ["Sonde", "Plèvre", "Mouvement"],
    "Échographie",
    "À l’échographie, l’absence de glissement pleural évoque un pneumothorax, utile chez le traumatisé couché ; le scanner aide dans les cas difficiles.",
    BTS, saisie=unique("+Abolition du glissement pleural", "Image hilaire en aile de papillon bilatérale", "Épanchement pleural déclive", "Ligne de Kerley B isolée")))
C(Carte("pnx-u-liser", "360-04", "imagerie", "Liseré pleural", "single", 5,
    "Radiographie : ligne fine limitant en dedans une hyperclarté sans trame ?",
    ["Plèvre viscérale"],
    ["Bord", "Poumon", "Décollement"],
    "Liseré",
    "L’hyperclarté avasculaire périphérique du pneumothorax est limitée en dedans par un fin liseré qui correspond à la plèvre viscérale.",
    CEP, saisie=unique("+Plèvre viscérale", "Plèvre pariétale", "Scissure horizontale", "Bord du médiastin")))
C(Carte("pnx-u-bulle", "360-03", "maladies", "Bulle et pneumothorax", "truefalse", 5,
    "Pneumothorax et emphysème : vrai ou faux ?",
    ["Scanner si doute avec bulle"],
    ["Emphysème", "Drain", "Fistule"],
    "Différentiel",
    "Chez l’emphysémateux, une bulle géante peut simuler un pneumothorax : le scanner tranche en cas de doute, car un drain posé dans une bulle provoque une fistule.",
    CEP, saisie=vrai_faux("V Une bulle d’emphysème peut simuler un pneumothorax | Une bulle d’emphysème se distingue du pneumothorax par l’auscultation",
                          "V Un drain posé dans une bulle provoque une fistule | Un drain posé dans une bulle la traite sans risque",
                          "V L’examen peut être normal si le décollement est minime | L’examen est anormal quelle que soit l’étendue")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("pnx-h-etio1", "360-07", "etiologies", "Pneumothorax cataménial", "single", 6,
    "Pneumothorax droit récidivant au moment des règles : cause ?",
    ["Endométriose thoracique"],
    ["Cataménial", "Cycle"],
    "Étiologie",
    "Spontané primaire : sujet jeune, longiligne, fumeur, sans maladie pulmonaire connue. Secondaire : maladie pulmonaire sous-jacente (BPCO, emphysème, mucoviscidose). Traumatique ou iatrogène (voie sous-clavière, ponction). Cataménial : endométriose thoracique, plutôt à droite.",
    CEP, saisie=unique("+Endométriose thoracique", "Emphysème bulleux", "Pneumocystose", "Lymphangioléiomyomatose")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("pnx-e-cote1", "360-09", "mecanismes", "Exsufflation : repère costal", "single", 4,
    "Ponction pleurale : où passer l’aiguille par rapport aux côtes ?",
    ["Bord supérieur de la côte inférieure"],
    ["Pédicule", "Intercostal", "Vaisseaux"],
    "Repère",
    "L’aiguille passe au bord supérieur de la côte inférieure pour éviter le pédicule intercostal ; l’exsufflation permet une prise en charge ambulatoire si le contrôle est satisfaisant ; drainage si pneumothorax secondaire mal toléré.",
    BTS, saisie=unique("+Bord supérieur de la côte inférieure", "Bord inférieur de la côte supérieure", "Milieu de l’espace", "Contre le sternum")))
C(Carte("pnx-e-amb1", "360-09", "prises-en-charge", "Exsufflation réussie", "single", 4,
    "Pneumothorax primaire exsufflé, radio de contrôle satisfaisante : suite ?",
    ["Prise en charge ambulatoire"],
    ["Retour", "Contrôle", "Surveillance"],
    "Suite",
    "Après une exsufflation efficace d’un pneumothorax primaire, prise en charge ambulatoire avec consignes de reconsultation.",
    BTS, saisie=unique("+Prise en charge ambulatoire", "Drainage thoracique", "Réanimation", "Pleurodèse immédiate")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("pnx-b-dr1", "360-10", "prises-en-charge", "Site de drainage", "single", 4,
    "Drainage pleural : site de pose ?",
    ["Triangle de sécurité axillaire"],
    ["Grand pectoral", "5e espace"],
    "Site",
    "Drainage pleural : indiqué après décompression d’un pneumothorax compressif, pneumothorax mal toléré ou volumineux, hémothorax. Pose dans le triangle de sécurité axillaire (ligne axillaire moyenne, 4e-5e espace), au bord supérieur de la côte inférieure, raccord à une valve unidirectionnelle ou à un bocal avec aspiration douce.",
    BTS, saisie=unique("+Triangle de sécurité axillaire", "2e espace parasternal", "Ligne scapulaire postérieure", "Sous-xiphoïdien")))
C(Carte("pnx-b-dr2", "360-10", "prises-en-charge", "Bord costal", "single", 4,
    "Drain pleural : passage par rapport à la côte ?",
    ["Bord supérieur de la côte inférieure"],
    ["Pédicule", "Intercostal"],
    "Repère",
    "Le drain passe au bord supérieur de la côte inférieure pour éviter le pédicule vasculo-nerveux intercostal, situé au bord inférieur de la côte.",
    CEP, saisie=unique("+Bord supérieur de la côte inférieure", "Bord inférieur de la côte supérieure", "Milieu de l’espace", "À travers la côte")))
C(Carte("pnx-b-dr3", "360-10", "prises-en-charge", "Après exsufflation", "single", 5,
    "Pneumothorax compressif exsufflé à l’aiguille : suite ?",
    ["Drainage thoracique"],
    ["Décompression", "Récidive"],
    "Conduite",
    "Après décompression à l’aiguille d’un pneumothorax compressif, un drainage thoracique est posé.",
    SPLF, saisie=unique("+Drainage thoracique", "Surveillance simple", "Pleurodèse immédiate", "Radiographie à J7")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("pnx-r-rec1", "360-11", "prises-en-charge", "Prévenir la récidive du pneumothorax", "truefalse", 5,
    "Pneumothorax, plongée et avion : vrai ou faux ?",
    ["Évaluer"],
    ["Plongée", "Avion"],
    "Prévention",
    "Arrêt du tabac et du cannabis : mesure majeure ; pleurodèse chirurgicale par vidéothoracoscopie avec résection des bulles après récidive ou dès le premier épisode selon le contexte (professions à risque) ; contre-indication définitive de la plongée sous-marine en bouteille sauf pleurectomie bilatérale ; avion en pratique une à deux semaines après la résolution ; consultation immédiate en cas de nouvelle douleur.",
    BTS, saisie=vrai_faux("V Plongée en bouteille contre-indiquée | Plongée en bouteille autorisée à 1 mois", "V Avion 1 à 2 semaines après la résolution | Avion dès le lendemain du drainage", "V Arrêt du cannabis recommandé | Cannabis sans effet sur la récidive")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("pnx-t-def1", "360-01", "maladies", "Pneumothorax", "match", 3,
    "Pneumothorax : type ?",
    ["Appariement"],
    ["Plèvre", "Poumon sain"],
    "Définition",
    "Pneumothorax : air dans l’espace pleural, décollant le poumon de la paroi et entraînant un collapsus partiel ou complet. Spontané primaire (poumon sain), spontané secondaire (BPCO, emphysème), traumatique dont iatrogène.",
    SPLF, saisie=appariement(("Poumon sain, sujet jeune", "Spontané primaire"), ("BPCO", "Spontané secondaire"), ("Après ponction pleurale", "Iatrogène"))))

# --- couverture 2026-12 (vague 20) ---
C(Carte("pnx-l-phy1", "360-02", "mecanismes", "Pneumothorax primitif et secondaire", "match", 3,
    "Type de pneumothorax et mécanisme : appariez.",
    ["Appariement"],
    ["Plèvre", "Thorax"],
    "Mécanismes",
    "Primitif : rupture de bulles sous-pleurales apicales (blebs) chez un sujet jeune, longiligne, fumeur. Secondaire : sur pathologie pulmonaire (BPCO et emphysème, mucoviscidose, tuberculose, pneumocystose, histiocytose langerhansienne, lymphangioléiomyomatose, endométriose thoracique cataméniale), plus grave car sur réserve respiratoire réduite.",
    SPLF, saisie=appariement(("Primitif", "Bulles sous-pleurales apicales"), ("Cataménial", "Endométriose thoracique"), ("Secondaire sur BPCO", "Réserve respiratoire réduite"))))
C(Carte("pnx-l-phy2", "360-02", "etiologies", "Causes de pneumothorax secondaire", "multiple", 4,
    "Pneumothorax secondaire : causes ?",
    ["Histiocytose langerhansienne", "Lymphangioléiomyomatose", "Tuberculose"],
    ["Plèvre", "Poumon"],
    "Causes",
    "Pneumothorax secondaires : BPCO et emphysème (les plus fréquents), mucoviscidose, infections (tuberculose, pneumocystose), pneumopathies kystiques (histiocytose langerhansienne, lymphangioléiomyomatose), endométriose thoracique cataméniale, cancer.",
    BTS, saisie=multiple("+Histiocytose langerhansienne", "+Lymphangioléiomyomatose", "+Tuberculose", "Asthme bien contrôlé de l’enfant", "Embolie pulmonaire distale")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("pnx-c-rad1", "360-04", "imagerie", "Imagerie du pneumothorax", "match", 4,
    "Situation et examen du pneumothorax : appariez.",
    ["Appariement"],
    ["Plèvre", "Imagerie"],
    "Sémiologie",
    "Radiographie de face : examen de première intention. Échographie : utile chez le traumatisé couché (absence de glissement pleural). Scanner : au moindre doute, cas difficiles, distinguer d’une bulle d’emphysème.",
    SPLF, saisie=appariement(("Première intention", "Radiographie de face"), ("Traumatisé couché", "Échographie pleurale"), ("Doute avec une bulle d’emphysème", "Scanner thoracique"))))

# --- couverture 2026-12 (vague 24) ---
C(Carte("pnx-n2-tol1", "360-05", "prises-en-charge", "Pneumothorax : décision", "unique", 3,
    "Pneumothorax spontané : critère principal pour décider d’un geste ?",
    ["Tolérance clinique"],
    ["Plèvre", "Air"],
    "Décision",
    "Le traitement dépend surtout de la tolérance clinique (puis de la taille : grand si distance paroi-poumon ≥ 2 cm au hile, BTS) et du terrain (poumon sous-jacent pathologique = secondaire). Pneumothorax de petite abondance quand il est partiel.",
    BTS, saisie=unique("+Tolérance clinique", "Taille radiologique", "Âge du patient", "Côté atteint")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("pnx-q2-com1", "360-06", "imagerie", "Pneumothorax complet", "truefalse", 3,
    "Pneumothorax complet sur radiographie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Plèvre", "Radiographie"],
    "Radiographie",
    "Hyperclarté avasculaire, poumon rétracté au hile. Compressif : déviation du médiastin et de la trachée du côté opposé, abaissement de la coupole diaphragmatique, élargissement des espaces intercostaux. Un niveau hydroaérique évoque un hémopneumothorax. Si mauvaise tolérance : exsufflation immédiate sans attendre la radiographie.",
    BTS, saisie=vrai_faux("V Trachée déviée du côté opposé | Trachée attirée du côté atteint", "V Niveau liquide : hémopneumothorax | Niveau liquide : pneumothorax simple", "V Mauvaise tolérance : exsufflation sans radiographie | Mauvaise tolérance : radiographie avant tout")))

# --- couverture 2026-12 (vague 26) ---

# --- couverture 2026-12 (vague 29) ---
C(Carte("pnx-w2-dra1", "360-10", "prises-en-charge", "Point d’insertion du drain", "unique", 2,
    "Drain thoracique : insertion par rapport aux côtes ?",
    ["Bord supérieur de la côte inférieure"],
    ["Plèvre", "Pédicule"],
    "Repère",
    "Le drain passe au bord supérieur de la côte inférieure pour éviter le pédicule vasculo-nerveux intercostal, dans le triangle de sécurité (4e-5e espace, ligne axillaire moyenne), relié à une valve unidirectionnelle ou à un bocal avec aspiration douce.",
    SPLF, saisie=unique("+Bord supérieur de la côte inférieure", "Bord inférieur de la côte supérieure", "Milieu de l’espace intercostal", "Face postérieure de la côte")))
C(Carte("pnx-w2-dra2", "360-10", "prises-en-charge", "Indications du drainage pleural", "multiple", 2,
    "Indications d’un drainage pleural ?",
    ["Après décompression d’un pneumothorax compressif", "Pleurésie purulente", "Hémothorax"],
    ["Plèvre", "Thorax"],
    "Indications",
    "Drainage pleural : pneumothorax compressif après décompression à l’aiguille, pneumothorax de grande abondance mal toléré ou sous ventilation, pleurésie purulente, hémothorax. Un petit pneumothorax bien toléré relève de la surveillance ou de l’exsufflation.",
    SPLF, saisie=multiple("+Après décompression d’un pneumothorax compressif", "+Pleurésie purulente", "+Hémothorax", "Petit pneumothorax bien toléré", "Atélectasie")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("pnx-b3-scan1", "360-04", "imagerie", "Pneumothorax : cas difficiles", "unique", 2,
    "Pneumothorax : examen dans les cas difficiles (bulles, emphysème) ?",
    ["Scanner thoracique"],
    ["Plèvre", "Imagerie"],
    "Difficile",
    "Pneumothorax : radiographie de face en inspiration (hyperclarté avasculaire périphérique, liseré de la plèvre viscérale) ; l’échographie (abolition du glissement pleural) et le scanner aident dans les cas difficiles (bulles, emphysème, traumatisé).",
    BTS, saisie=unique("+Scanner thoracique", "IRM thoracique", "Radiographie en expiration", "Scintigraphie pulmonaire")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("pnx-c3-gal1", "360-03", "signes", "Triade de Galliard", "multiple", 2,
    "Pneumothorax : triade de Galliard ?",
    ["Tympanisme", "Abolition des vibrations vocales", "Abolition du murmure vésiculaire"],
    ["Plèvre", "Examen"],
    "Triade",
    "Pneumothorax : douleur thoracique brutale latérale augmentée par l’inspiration, dyspnée ; examen du côté atteint : triade de Galliard (tympanisme, abolition des vibrations vocales, abolition du murmure vésiculaire), parfois distension de l’hémithorax ; la matité oriente vers un épanchement liquidien.",
    CEP, saisie=multiple("+Tympanisme", "+Abolition des vibrations vocales", "+Abolition du murmure vésiculaire", "Murmure vésiculaire renforcé", "Matité")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("pnx-d3-dra1", "360-10", "prises-en-charge", "Drainage pleural : technique", "multiple", 2,
    "Drainage pleural : règles de pose ?",
    ["Triangle de sécurité axillaire", "Bord supérieur de la côte inférieure", "Radiographie de contrôle"],
    ["Plèvre", "Thorax"],
    "Règles",
    "Drainage pleural : indications (pneumothorax mal toléré ou après décompression d’un pneumothorax compressif, échec d’exsufflation, pneumothorax secondaire ou bilatéral, hémopneumothorax, épanchement infecté) ; pose dans le triangle de sécurité axillaire (4e-5e espace, ligne axillaire moyenne), au bord supérieur de la côte inférieure (pédicule intercostal), asepsie, anesthésie locale, radiographie de contrôle, aspiration ou valve.",
    SPLF, saisie=multiple("+Triangle de sécurité axillaire", "+Bord supérieur de la côte inférieure", "+Radiographie de contrôle", "Bord inférieur de la côte supérieure", "Pose par le cou")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("pnx-e3-spt1", "360-02", "mecanismes", "Pneumothorax primaire : mécanisme", "unique", 2,
    "Pneumothorax spontané primaire : lésion en cause ?",
    ["Rupture de blebs apicaux"],
    ["Plèvre", "Air"],
    "Mécanisme",
    "Pneumothorax spontané primaire : sur poumon sain, homme jeune longiligne, tabac et cannabis ; rupture de bulles ou blebs sous-pleuraux apicaux ; secondaire : sur pathologie pulmonaire (BPCO, emphysème, mucoviscidose, histiocytose langerhansienne, lymphangioléiomyomatose, pneumocystose, endométriose : pneumothorax cataménial).",
    BTS, saisie=unique("+Rupture de blebs apicaux", "Bronchectasies diffuses", "Fibrose pulmonaire", "Cancer bronchique excavé périphérique")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("pnx-f3-cause1", "360-07", "etiologies", "Pneumothorax secondaire : causes", "multiple", 2,
    "Pneumothorax secondaire : pathologies sous-jacentes ?",
    ["BPCO emphysémateuse", "Mucoviscidose", "Pneumocystose"],
    ["Plèvre", "Causes"],
    "Causes",
    "Pneumothorax : primaire (sujet jeune longiligne, tabac, bulles apicales) ou secondaire sur pathologie pulmonaire : BPCO et emphysème (première cause), mucoviscidose, pneumocystose, histiocytose, lymphangioléiomyomatose, tuberculose ; cataménial (endométriose) ; traumatique ou iatrogène.",
    SPLF, saisie=multiple("+BPCO emphysémateuse", "+Mucoviscidose", "+Pneumocystose", "Asthme intermittent bien contrôlé", "Hypertension artérielle")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("pnx-g3-trt1", "360-05", "prises-en-charge", "Pneumothorax spontané : traitement", "multiple", 2,
    "Pneumothorax spontané primaire symptomatique : options thérapeutiques ?",
    ["Exsufflation à l’aiguille", "Drain de petit calibre", "Arrêt du tabac"],
    ["Plèvre", "Traitement"],
    "Options",
    "Pneumothorax spontané primaire : petit et bien toléré : surveillance (voire ambulatoire) ; symptomatique ou grand : exsufflation à l’aiguille ou drain de petit calibre ; compressif : exsufflation immédiate ; récidive : pleurodèse (talcage, abrasion) par vidéo-thoracoscopie ; arrêt du tabac.",
    BTS, saisie=multiple("+Exsufflation à l’aiguille", "+Drain de petit calibre", "+Arrêt du tabac", "Pleurodèse dès le premier épisode", "Oxygène hyperbare")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("pnx-h3-rx1", "360-04", "imagerie", "Pneumothorax : radiographie", "unique", 1,
    "Pneumothorax : ce qui limite l’hyperclarté en dedans ?",
    ["La plèvre viscérale"],
    ["Poumon", "Radiographie"],
    "Liseré",
    "L’hyperclarté avasculaire périphérique du pneumothorax est limitée en dedans par un fin liseré qui correspond à la plèvre viscérale délimitant le poumon décollé.",
    CEP, saisie=unique("+La plèvre viscérale", "La plèvre pariétale costale", "Une scissure interlobaire accessoire", "Le bord interne de l’omoplate")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("pnx-j3-dr1", "360-10", "prises-en-charge", "Drainage pleural : principes", "truefalse", 2,
    "Drainage pleural du pneumothorax : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Plèvre", "Drain"],
    "Drain",
    "Drain posé dans le triangle de sécurité (ligne axillaire moyenne, 4e-5e espace) au bord supérieur de la côte inférieure pour éviter le pédicule intercostal ; raccord à une valve unidirectionnelle ou à un bocal avec aspiration douce ; indiqué si pneumothorax de grande abondance mal toléré, échec d’exsufflation, après décompression d’un compressif ; un petit pneumothorax bien toléré relève de la surveillance.",
    SPLF, saisie=vrai_faux("V Drain au bord supérieur de la côte inférieure | Drain au bord inférieur de la côte supérieure", "V Drain après décompression d’un compressif | Drain inutile après décompression d’un compressif", "F Petit pneumothorax bien toléré : drainage | Petit pneumothorax bien toléré : surveillance")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("pnx-l3-abd1", "360-05", "imagerie", "Pneumothorax : abondance", "truefalse", 2,
    "Abondance d’un pneumothorax à la radiographie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Plèvre", "Radio"],
    "Abondance",
    "Selon les recommandations françaises, un pneumothorax est de grande abondance quand le décollement s’étend sur toute la hauteur de la ligne axillaire ; les recommandations britanniques retiennent un décollement de plus de 2 cm au niveau du hile ; pneumothorax spontané primaire : poumon sain ; poumon sous-jacent pathologique : secondaire ; signes radiologiques de gravité : compressif (déviation médiastinale), bilatéral, épanchement associé ; le diagnostic de gravité reste clinique.",
    SPLF, saisie=vrai_faux("V Décollement le long de la ligne axillaire : grande abondance | Décollement apical de 1 cm : grande abondance", "V Critère britannique : plus de 2 cm au hile | Critère britannique : plus de 2 cm à la base", "F Poumon pathologique : pneumothorax primaire | Poumon pathologique : pneumothorax secondaire")))
C(Carte("pnx-l3-eti1", "360-07", "etiologies", "Pneumothorax : étiologies", "match", 2,
    "Associer chaque pneumothorax à son contexte",
    ["Appariement"],
    ["Plèvre", "Air"],
    "Étiologies",
    "Pneumothorax spontané primaire : sujet jeune longiligne fumeur sans maladie pulmonaire connue (blebs apicaux) ; secondaire : maladie pulmonaire sous-jacente (BPCO emphysémateuse, mucoviscidose, maladie kystique, pneumocystose) ; traumatique : traumatisme thoracique fermé ou pénétrant ; iatrogène : ponction pleurale, pose de cathéter central, biopsie transthoracique, ventilation mécanique.",
    SPLF, saisie=appariement(("Spontané primaire", "Jeune longiligne fumeur"), ("Spontané secondaire", "BPCO emphysémateuse"), ("Iatrogène", "Ponction pleurale"), ("Traumatique", "Fracture de côte"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("pnx-o3-eti1", "360-07", "etiologies", "Pneumothorax : étiologies", "match", 2,
    "Associer chaque situation au type de pneumothorax",
    ["Appariement"],
    ["Plèvre", "Air"],
    "Étiologies",
    "Pneumothorax spontané primaire : sujet jeune longiligne fumeur sans maladie pulmonaire connue (bulles apicales) ; spontané secondaire sur maladie pulmonaire sous-jacente (BPCO, emphysème, mucoviscidose, maladie kystique, pneumocystose) ; traumatique : traumatisme thoracique fermé (fracture de côte) ou pénétrant ; iatrogène : pose de cathéter central par voie veineuse sous-clavière, ponction pleurale, biopsie transthoracique, ventilation mécanique.",
    SPLF, saisie=appariement(("Grand mince fumeur de 22 ans", "Spontané primaire"), ("BPCO emphysémateuse", "Spontané secondaire"), ("Après pose de voie sous-clavière", "Iatrogène"), ("Fracture de côte", "Traumatique"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("pnx-q3-vm1", "360-07", "etiologies", "Pneumothorax sous ventilation mécanique", "unique", 2,
    "Pneumothorax chez un patient sous ventilation mécanique : mécanisme ?",
    ["Barotraumatisme"],
    ["Plèvre", "Réanimation"],
    "Mécanisme",
    "Pneumothorax : spontané primaire (sujet jeune longiligne fumeur sans maladie pulmonaire connue), spontané secondaire sur maladie pulmonaire sous-jacente (BPCO emphysémateuse, mucoviscidose, maladie kystique), traumatique, iatrogène (cathéter sous-clavier, ponction pleurale, ventilation mécanique par barotraumatisme), cataménial (endométriose thoracique).",
    CEP, saisie=unique("+Barotraumatisme", "Endométriose thoracique", "Rupture de bulle apicale du sujet sain", "Plaie thoracique pénétrante")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("pnx-r3-ter1", "360-07", "etiologies", "Pneumothorax spontané primaire : terrain", "unique", 2,
    "Pneumothorax spontané primaire : terrain typique ?",
    ["Homme jeune, longiligne"],
    ["Plèvre", "Épidémiologie"],
    "Terrain",
    "Pneumothorax spontané primaire : sujet jeune longiligne, souvent fumeur, sans maladie pulmonaire connue (bulles ou blebs apicales) ; pneumothorax spontané secondaire : maladie pulmonaire sous-jacente (BPCO emphysémateuse, mucoviscidose, pneumocystose) ; pneumothorax traumatique ou iatrogène (ponction, ventilation mécanique) ; cataménial au moment des règles.",
    CEP, saisie=unique("+Homme jeune, longiligne", "Patient BPCO emphysémateux", "Femme âgée obèse", "Mucoviscidose connue")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("pnx-s3-sf1", "360-03", "signes", "Pneumothorax : symptômes", "multiple", 2,
    "Pneumothorax : symptômes fonctionnels typiques ?",
    ["Douleur thoracique brutale", "Dyspnée", "Toux sèche"],
    ["Plèvre", "Thorax"],
    "Symptômes",
    "Pneumothorax : douleur thoracique brutale, latérale, augmentée à l’inspiration, dyspnée, toux sèche ; examen du côté atteint : abolition du murmure vésiculaire et des vibrations vocales, tympanisme (la matité oriente vers un épanchement liquidien), parfois distension de l’hémithorax ; radiographie de thorax.",
    SPLF, saisie=multiple("+Douleur thoracique brutale", "+Dyspnée", "+Toux sèche", "Hémoptysie abondante", "Fièvre élevée")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-360-01", "360-01", "etiologies", "Pneumothorax", "unique", 4,
    "Pneumothorax spontané primaire : quel profil morphologique ?",
    ["Homme jeune longiligne"],
    ["Fumeur", "Bulles apicales"],
    "Étiologie",
    "Homme de 15-35 ans, grand, mince, fumeur.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Homme jeune longiligne", "Femme obèse et sédentaire", "Femme âgée obèse", "Sujet âgé voûté")))
C(Carte("v70-360-02", "360-01", "etiologies", "Pneumothorax", "unique", 5,
    "Pneumothorax rythmé par les règles : quel nom ?",
    ["Cataménial"],
    ["Endométriose diaphragmatique", "À droite"],
    "Étiologie",
    "Dans les 72 heures des règles, endométriose thoracique.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Cataménial", "Iatrogène", "Ex vacuo", "Gestationnel")))
C(Carte("v70-360-03", "360-03", "signes", "Pneumothorax", "unique", 4,
    "Pneumothorax : que deviennent les vibrations vocales ?",
    ["Abolies"],
    ["Tympanisme", "Murmure absent"],
    "Sémiologie",
    "Trépied : tympanisme, abolition du murmure et des vibrations.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Abolies", "Augmentées", "Normales", "Doublées")))
C(Carte("v70-360-04", "360-03", "imagerie", "Pneumothorax", "unique", 4,
    "Suspicion de pneumothorax : quel cliché suffit ?",
    ["Face en inspiration"],
    ["Debout", "Ligne pleurale"],
    "Imagerie",
    "Le cliché en expiration n’est plus recommandé en première intention.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Face en inspiration", "Profil couché", "Expiration forcée", "Gril costal")))
C(Carte("v70-360-05", "360-06", "imagerie", "Pneumothorax", "unique", 5,
    "Pneumothorax : à partir de quelle taille est-il dit grand (recommandations européennes) ?",
    ["2 cm au niveau du hile"],
    ["Décollement axillaire", "Sur toute la hauteur"],
    "Seuil",
    "Grand : décollement ≥ 2 cm au hile (BTS), sur toute la hauteur axillaire (SPLF).",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+2 cm au niveau du hile", "2 mm à l’apex", "10 cm à la base", "5 mm au sommet du poumon")))
C(Carte("v70-360-06", "360-06", "imagerie", "Pneumothorax", "unique", 5,
    "Pneumothorax du patient couché : quel signe sur la radiographie ?",
    ["Cul-de-sac costal profond"],
    ["Air antérieur et basal", "Réanimation"],
    "Imagerie",
    "Deep sulcus sign : clarté du cul-de-sac costodiaphragmatique.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Cul-de-sac costal profond", "Niveau horizontal", "Double contour aortique", "Coupole diaphragmatique surélevée")))
C(Carte("v70-360-07", "360-08", "signes", "Pneumothorax", "unique", 4,
    "Pneumothorax bilatéral : quelle gravité ?",
    ["Toujours grave"],
    ["Hospitalisation", "Drainage"],
    "Sémiologie",
    "Bilatéral, sous tension, secondaire, bridé avec hémothorax : graves.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Toujours grave", "Bénin si primaire", "Sans conséquence", "Grave après 60 ans seulement")))
C(Carte("v70-360-08", "360-09", "medicaments", "Pneumothorax", "unique", 4,
    "Petit pneumothorax primaire bien toléré : quelle conduite ?",
    ["Surveillance simple"],
    ["Radiographie de contrôle", "Ambulatoire"],
    "Traitement",
    "Repos, antalgiques, contrôle radiographique.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Surveillance simple", "Drainage d’office", "Thoracotomie", "Exsufflation répétée")))
C(Carte("v70-360-09", "360-09", "medicaments", "Pneumothorax", "unique", 4,
    "Exsufflation : quel risque si l’aiguille passe sous une côte ?",
    ["Hémothorax"],
    ["Pédicule intercostal", "Bord supérieur"],
    "Traitement",
    "Artère, veine et nerf cheminent sous le bord inférieur de la côte.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Hémothorax", "Hoquet", "Emphysème", "Atélectasie")))
C(Carte("v70-360-10", "360-09", "prises-en-charge", "Pneumothorax", "unique", 4,
    "Après un pneumothorax : quelle activité est contre-indiquée à vie sans chirurgie ?",
    ["Plongée en bouteille"],
    ["Variation de pression", "Récidive"],
    "Prise en charge",
    "Plongée contre-indiquée ; avion après résolution.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Plongée en bouteille", "Natation", "Escalade en salle", "Course à pied de fond")))
C(Carte("v70-360-11", "360-09", "prises-en-charge", "Pneumothorax", "unique", 4,
    "Premier pneumothorax spontané primaire : quel risque de récidive ?",
    ["Environ 30 %"],
    ["Tabac", "Première année"],
    "Proportion",
    "≈ 30 % ; > 50 % après une première récidive : pleurodèse.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Environ 30 %", "Environ 1 %", "Environ 90 %", "100 %")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-360-12", "360-01", "etiologies", "Pneumothorax secondaire", "unique", 7,
    "Femme jeune, pneumothorax à répétition, kystes pulmonaires diffus : quelle maladie ?",
    ["Lymphangioléiomyomatose"],
    ["Scanner", "Angiomyolipomes rénaux"],
    "Étiologie",
    "Association possible à la sclérose tubéreuse.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Lymphangioléiomyomatose", "Emphysème centrolobulaire", "Asthme", "Sarcoïdose")))
C(Carte("v70-360-13", "360-01", "etiologies", "Pneumothorax secondaire", "unique", 6,
    "Grand, doigts longs, cristallin luxé, pneumothorax : quelle maladie ?",
    ["Marfan"],
    ["Fibrilline", "Aorte à surveiller"],
    "Étiologie",
    "Échographie cardiaque à la recherche d’une dilatation aortique.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Marfan", "Turner", "Klinefelter", "Acromégalie")))
C(Carte("v70-360-14", "360-05", "complications", "Pneumothorax", "unique", 7,
    "Poumon collabé réexpandu trop vite : quelle complication ?",
    ["Œdème a vacuo"],
    ["Collapsus de plusieurs jours", "Toux pendant le drainage"],
    "Repère",
    "Prévention : pas d’aspiration forte d’emblée.",
    ("British Thoracic Society · Guideline for pleural disease, Thorax 2023", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Œdème a vacuo", "Pleurésie purulente", "Abcès", "Fibrose")))
C(Carte("v70-360-15", "360-06", "imagerie", "Pneumothorax", "unique", 6,
    "Pneumothorax avec niveau liquide horizontal : quelle lésion associée redouter ?",
    ["Hémothorax"],
    ["Bride rompue", "Hémoglobine à contrôler"],
    "Imagerie",
    "Un drainage est nécessaire.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Hémothorax", "Pneumonie", "Péricardite", "Chylothorax")))
C(Carte("v70-360-16", "360-09", "prises-en-charge", "Pneumothorax", "unique", 6,
    "Drain thoracique pour pneumothorax : quand peut-on le retirer ?",
    ["Poumon à la paroi, sans bullage"],
    ["Radiographie", "Bocal observé"],
    "Prise en charge",
    "Un clampage d’essai est parfois réalisé.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Poumon à la paroi, sans bullage", "Dès la fin de la douleur", "Au premier jour", "Après une semaine fixe")))
C(Carte("v70-360-17", "360-09", "prises-en-charge", "Pneumothorax", "unique", 7,
    "Drain qui bulle encore après cinq jours : quelle étape ?",
    ["Avis chirurgical"],
    ["Fistule bronchopleurale", "Thoracoscopie"],
    "Prise en charge",
    "Résection des bulles et symphyse pleurale.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Avis chirurgical", "Retrait du drain", "Exsufflation", "Antibiothérapie")))
C(Carte("v70-360-18", "360-11", "prises-en-charge", "Pneumothorax", "unique", 5,
    "Prévention des récidives de pneumothorax : quelle intervention ?",
    ["Pleurodèse"],
    ["Accolement des feuillets", "Thoracoscopie"],
    "Prise en charge",
    "Par talcage, abrasion ou pleurectomie.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Pleurodèse", "Pneumonectomie", "Drain à vie", "Thoracoplastie")))
C(Carte("v70-360-19", "360-11", "prises-en-charge", "Pneumothorax", "unique", 7,
    "Premier pneumothorax : quel métier fait discuter d’emblée une symphyse ?",
    ["Pilote d’avion"],
    ["Variations de pression", "Personnel navigant"],
    "Prise en charge",
    "Même logique pour les plongeurs professionnels.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Pilote d’avion", "Boulanger", "Enseignant", "Comptable")))
C(Carte("v70-360-20", "360-11", "sante-publique", "Pneumothorax", "unique", 6,
    "Quelle substance inhalée, hors tabac, favorise le pneumothorax ?",
    ["Cannabis"],
    ["Bulles apicales", "Inspiration forcée"],
    "Santé publique",
    "Son arrêt fait partie de la prévention.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Cannabis", "Vapeur d’eau", "Pollen", "Salbutamol")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-360-21", "360-03", "signes", "Pneumothorax", "unique", 6,
    "Pneumothorax : qu’est-ce qui aggrave la douleur ?",
    ["L’inspiration profonde"],
    ["Toux sèche", "Côté atteint"],
    "Sémiologie",
    "La péricardite, elle, est calmée en se penchant en avant.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+L’inspiration profonde", "La flexion du tronc", "Le repas", "L’appui sur le foie")))
C(Carte("v70-360-22", "360-04", "signes", "Pneumothorax", "unique", 7,
    "Échographie pleurale en mode TM : quel aspect évoque le pneumothorax ?",
    ["Code-barres"],
    ["Glissement absent", "Point poumon spécifique"],
    "Sémiologie",
    "Le « bord de mer » est l’aspect normal.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Code-barres", "Bord de mer", "Vol de mouettes", "Queue de comète")))
C(Carte("v70-360-23", "360-08", "signes", "Pneumothorax compressif", "unique", 7,
    "Pneumothorax compressif : quel signe apparaît aux veines du cou ?",
    ["Turgescence"],
    ["Retour veineux gêné", "Hypotension"],
    "Sémiologie",
    "Elle manque si une hémorragie est associée.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Turgescence", "Effacement", "Pulsation systolique", "Souffle")))
C(Carte("v70-360-24", "360-08", "prises-en-charge", "Pneumothorax compressif", "unique", 7,
    "Pneumothorax compressif : que faire de la radiographie ?",
    ["Ne pas l’attendre"],
    ["Diagnostic clinique", "Exsufflation"],
    "Prise en charge",
    "L’échographie au lit est une aide si elle est immédiate.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Ne pas l’attendre", "La demander d’abord", "La faire en expiration", "La remplacer par un scanner")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-360-25", "360-03", "sante-publique", "Pneumothorax", "unique", 5,
    "Pneumothorax spontané primaire : quel profil ?",
    ["Homme jeune, grand, maigre"],
    ["Tabac, cannabis", "Bulles des sommets"],
    "Santé publique",
    "Sur poumon malade, on parle de forme secondaire.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Homme jeune, grand, maigre", "Femme obèse de 50 ans", "Nourrisson prématuré né à terme", "Homme de 80 ans")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-360-26", "360-04", "imagerie", "Pneumothorax", "unique", 7,
    "Échographie : quel signe disparaît entre poumon et paroi dans le pneumothorax ?",
    ["Lignes B"],
    ["Queue de comète", "Leur présence l’exclut"],
    "Imagerie",
    "Le point poumon, lui, l’affirme.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Lignes B", "Lignes A", "Ombre costale", "Hépatisation")))
C(Carte("v70-360-27", "360-05", "prises-en-charge", "Pneumothorax", "unique", 7,
    "Premier pneumothorax spontané peu symptomatique : quelle option sans geste ?",
    ["Surveillance ambulatoire"],
    ["Radiographie de contrôle", "Consignes écrites"],
    "Prise en charge",
    "Même si le décollement est grand, selon des essais récents.",
    ("British Thoracic Society · Guideline for pleural disease, Thorax 2023", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Surveillance ambulatoire", "Antibiothérapie", "Oxygène à domicile un mois", "Pleurodèse")))
C(Carte("v70-360-28", "360-06", "complications", "Pneumothorax", "unique", 6,
    "Après un pneumothorax spontané : quel loisir devient interdit à vie ?",
    ["Plongée en bouteille"],
    ["Variation de pression", "Sauf pleurodèse bilatérale"],
    "Complication",
    "Avion : attendre la réexpansion, 2 à 3 semaines.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Plongée en bouteille", "Natation en surface", "Vélo", "Course à pied")))
C(Carte("v70-360-29", "360-08", "scores", "Pneumothorax", "unique", 7,
    "Pneumothorax de grande taille : quel décollement au hile est retenu (BTS) ?",
    ["≥ 2 cm"],
    ["Sur toute la hauteur", "Cliché de face"],
    "Seuil",
    "La tolérance clinique prime.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+≥ 2 cm", "≥ 0,2 cm", "≥ 6 cm", "≥ 10 cm")))
C(Carte("v71-360-01", "360-05", "scores", "Le malade avant l’image", "unique", 2,
    "Drain ou surveillance : sur quoi repose la décision devant une plèvre pleine d’air ?",
    ["Tolérance clinique"],
    ["SpO2 et dyspnée", "Consensus récent"],
    "Critère",
    "La taille du décollement est devenue secondaire.",
    ("British Thoracic Society · Guideline for pleural disease, Thorax 2023", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Tolérance clinique", "Âge du patient", "Côté atteint", "Taille du patient")))
C(Carte("v71-360-02", "360-05", "complications", "Trop vite dehors", "unique", 4,
    "Toux et désaturation une heure après un drainage aspiratif rapide : quelle complication ?",
    ["Œdème a vacuo"],
    ["Décollement ancien", "Aspiration trop forte"],
    "Complication",
    "On évite l’aspiration d’emblée sur un décollement ancien.",
    ("British Thoracic Society · Guideline for pleural disease, Thorax 2023", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Œdème a vacuo", "Embolie graisseuse", "Pneumopathie d’inhalation", "Hémothorax gauche")))
C(Carte("v71-360-03", "360-05", "prises-en-charge", "Rentrer avec des consignes", "unique", 3,
    "Premier décollement chez un jeune qui respire bien : quelle conduite simple ?",
    ["Surveillance ambulatoire"],
    ["Consignes écrites", "Contrôle à 24-72 heures"],
    "Conduite",
    "Il revient en cas d’essoufflement.",
    ("British Thoracic Society · Guideline for pleural disease, Thorax 2023", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Surveillance ambulatoire", "Pleurodèse immédiate", "Thoracotomie", "Ventilation non invasive")))
C(Carte("v71-360-04", "360-06", "imagerie", "Un poumon tout au fond", "unique", 2,
    "Jeune homme essoufflé, trame absente jusqu’au hile sur le cliché : quel diagnostic ?",
    ["Pneumothorax complet"],
    ["Décollement sur toute la hauteur", "Drainage ou exsufflation"],
    "Diagnostic",
    "Une bulle géante a une paroi concave visible.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Pneumothorax complet", "Pneumothorax du sommet", "Atélectasie complète", "Bulle géante")))
C(Carte("v71-360-05", "360-06", "imagerie", "Tout est repoussé", "unique", 2,
    "Trachée déviée, coupole aplatie, collapsus : que traduit ce cliché ?",
    ["Pneumothorax sous tension"],
    ["Exsuffler avant le cliché", "Gêne au retour veineux"],
    "Signification",
    "Le diagnostic aurait dû précéder la radiographie.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Pneumothorax sous tension", "Pneumothorax partiel bien toléré", "Épanchement cloisonné", "Atélectasie du même côté")))
C(Carte("v71-360-06", "360-06", "seuils", "Mesurer l’écart", "unique", 4,
    "Entre poumon et paroi, à la hauteur du hile : quelle valeur sépare petit et grand ?",
    ["2 cm au niveau du hile"],
    ["Environ la moitié du volume", "Recommandation britannique et européenne"],
    "Valeur",
    "Cela correspond à environ la moitié du volume.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+2 cm au niveau du hile", "2 mm au niveau du sommet", "10 cm au niveau de la base", "5 mm au niveau du hile")))
C(Carte("v71-360-07", "360-06", "imagerie", "Une ligne trop droite", "unique", 3,
    "Quel épanchement se forme quand une bride pleurale vasculaire se rompt ?",
    ["Hémothorax"],
    ["Bride vasculaire rompue", "Drain et chirurgien"],
    "Lésion",
    "Une bride vasculaire de la plèvre s’est rompue.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Hémothorax", "Chylothorax", "Pyothorax", "Hydrothorax cirrhotique")))
C(Carte("v71-360-08", "360-06", "prises-en-charge", "Adieu les fonds marins", "unique", 2,
    "Blebs opérés, il veut reprendre ses loisirs : lequel lui interdire ?",
    ["Plongée en bouteille"],
    ["Pression ambiante variable", "L’avion est possible après guérison"],
    "Loisir",
    "L’avion est autorisé après guérison radiologique.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Plongée en bouteille", "Natation en piscine", "Course à pied", "Vélo de route")))
C(Carte("v71-360-09", "360-06", "imagerie", "Allongé, l’air va devant", "unique", 5,
    "Polytraumatisé couché, angle entre côtes et diaphragme anormalement creusé : quel signe ?",
    ["Cul-de-sac costal profond"],
    ["« Deep sulcus sign »", "Échographie plus sensible"],
    "Signe",
    "L’échographie fait mieux que ce cliché.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Cul-de-sac costal profond", "Signe de la silhouette", "Ligne bleue de Damoiseau", "Image en hamac")))
C(Carte("v71-360-10", "360-03", "signes", "Le tambour", "unique", 1,
    "Percuter un poumon décollé par l’air : quel son ?",
    ["Tympanisme"],
    ["Sonorité excessive", "Côté muet à l’auscultation"],
    "Son",
    "Une matité orienterait vers du liquide.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Tympanisme", "Matité franche", "Submatité", "Wheezing")))
C(Carte("v71-360-11", "360-03", "signes", "Dites « trente-trois »", "unique", 1,
    "« Trente-trois » devant un épanchement gazeux : que sont les vibrations ?",
    ["Abolies"],
    ["Air entre poumon et paroi", "Même effet du liquide"],
    "Vibrations",
    "Seule la condensation les renforce.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Abolies", "Augmentées", "Conservées", "Asymétriques du côté sain")))
C(Carte("v71-360-12", "360-03", "maladies", "Le longiligne fumeur", "unique", 1,
    "Qui a souvent des blebs apicaux sans maladie pulmonaire connue ?",
    ["Homme jeune, grand, maigre"],
    ["Tabac et cannabis", "Bulles apicales"],
    "Profil",
    "Le tabac multiplie nettement le risque.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Homme jeune, grand, maigre", "Femme âgée et obèse", "Enfant asthmatique léger", "Homme de 70 ans, emphysémateux")))
C(Carte("v71-360-13", "360-01", "signes", "Un espace qui n’en est pas un", "unique", 1,
    "Que contient l’espace entre les deux feuillets quand le poumon se décolle brutalement ?",
    ["Air dans la cavité pleurale"],
    ["Pression positive", "Poumon rétracté"],
    "Définition",
    "Le poumon se rétracte alors vers le hile.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Air dans la cavité pleurale", "Pus dans la cavité péricardique", "Sang dans l’alvéole", "Lymphe dans le médiastin")))
C(Carte("v71-360-14", "360-01", "maladies", "Des trous partout", "unique", 3,
    "Kystes à paroi fine des deux poumons et angiomyolipome rénal : quelle maladie féminine ?",
    ["Lymphangioléiomyomatose"],
    ["Sclérose tubéreuse parfois", "Sirolimus"],
    "Maladie",
    "Le sirolimus la freine.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Lymphangioléiomyomatose", "Histiocytose", "Silicose", "Protéinose alvéolaire")))
C(Carte("v71-360-15", "360-01", "maladies", "Une fibrilline défectueuse", "unique", 2,
    "Pneumothorax chez un sujet à l’aorte dilatée et au sternum creusé : quelle maladie ?",
    ["Marfan"],
    ["Fibrilline", "Risque de dissection"],
    "Maladie",
    "Elle vient d’une anomalie de la fibrilline.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Marfan", "Turner", "Klinefelter", "Recklinghausen")))
C(Carte("v71-360-16", "360-08", "prises-en-charge", "Pas le temps d’une radio", "unique", 1,
    "75/40, asymétrie du thorax, jugulaires pleines : quel geste dans la minute ?",
    ["Exsufflation à l’aiguille immédiate"],
    ["Deuxième espace intercostal", "Drain ensuite"],
    "Geste",
    "Un drain est posé juste après.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Exsufflation à l’aiguille immédiate", "Kinésithérapie", "Pose d’un drain programmée au bloc", "Thoracoscopie")))
C(Carte("v71-360-17", "360-08", "prises-en-charge", "Peu de réserves", "unique", 2,
    "Petit décollement du poumon mal toléré à 70 ans : quelle maladie explique qu’on draine vite ?",
    ["BPCO sous-jacente"],
    ["Hospitalisation systématique", "Pneumothorax secondaire"],
    "Terrain",
    "Le pneumothorax est alors dit secondaire.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+BPCO sous-jacente", "HTA ancienne", "Diabète équilibré", "Rhinite allergique")))
C(Carte("v71-360-18", "360-08", "seuils", "Le pouls qui inquiète", "unique", 2,
    "Critères de gravité d’un pneumothorax : quel pouls faut-il dépasser ?",
    ["120"],
    ["Avec PA < 90 mmHg", "SpO2 < 90 %"],
    "Seuil",
    "Une PA sous 90 mmHg a la même valeur.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+120", "60", "80", "160")))
C(Carte("v71-360-19", "360-01", "sante-publique", "Grand et fin", "unique", 1,
    "Pneumothorax sans maladie du poumon : quel patient typique décrire ?",
    ["Homme jeune longiligne"],
    ["Tabac et cannabis", "Au repos"],
    "Profil",
    "Le tabac et le cannabis augmentent son risque.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Homme jeune longiligne", "Femme âgée obèse", "Enfant asthmatique", "Homme de 70 ans emphysémateux")))
C(Carte("v71-360-20", "360-01", "maladies", "À date fixe", "unique", 2,
    "Poumon droit décollé trois fois, toujours au début des règles : quel adjectif ?",
    ["Cataménial"],
    ["Endométriose du diaphragme", "Côté droit"],
    "Type",
    "Une endométriose du diaphragme l’explique.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Cataménial", "Iatrogène", "Barotraumatique", "Idiopathique")))
C(Carte("v71-360-21", "360-08", "complications", "Des deux côtés à la fois", "unique", 2,
    "Poumons droit et gauche décollés en même temps : quel niveau de sévérité ?",
    ["Toujours grave"],
    ["Drainage et hospitalisation", "Même peu symptomatique"],
    "Sévérité",
    "Le nombre de côtés suffit, même sans symptôme marqué.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Toujours grave", "Bénin si peu essoufflé", "Modéré avant 40 ans", "Selon le tabac")))
C(Carte("v71-360-22", "360-08", "imagerie", "Le cliché attendra", "unique", 1,
    "Cou distendu, 70/40, côté tympanique : le manipulateur propose un cliché. Que répondre ?",
    ["Ne pas l’attendre"],
    ["Diagnostic clinique", "Aiguille d’abord"],
    "Conduite",
    "Le diagnostic est clinique, le geste immédiat.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Ne pas l’attendre", "Le faire debout", "Le remplacer par un scanner", "Le faire en expiration")))
C(Carte("v71-360-23", "360-08", "seuils", "Une mesure à mi-hauteur", "unique", 3,
    "Décollement mesuré au niveau du hile : à partir de quand est-il de grande taille ?",
    ["≥ 2 cm"],
    ["Référence britannique", "Environ la moitié du volume"],
    "Seuil",
    "Il correspond à près de la moitié du volume.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+≥ 2 cm", "≥ 0,5 cm", "≥ 5 cm", "≥ 8 cm")))
C(Carte("v71-360-24", "360-09", "prises-en-charge", "Vider à l’aiguille", "unique", 1,
    "Décollement complet du poumon chez un étudiant essoufflé, stable, sans maladie connue : quel premier geste ?",
    ["Exsufflation"],
    ["Cathéter fin et seringue", "Drain en cas d’échec"],
    "Geste",
    "On pose un drain en cas d’échec.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Exsufflation", "Thoracotomie", "Talcage", "Ventilation non invasive")))
C(Carte("v71-360-25", "360-09", "mecanismes", "Raser le bon bord", "unique", 1,
    "Ponctionner un épanchement sans blesser l’artère intercostale : où piquer ?",
    ["Bord supérieur de la côte inférieure"],
    ["Paquet vasculonerveux sous chaque côte", "Repérage échographique"],
    "Repère",
    "Vaisseaux et nerf courent sous chaque côte.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Bord supérieur de la côte inférieure", "Bord inférieur de la côte supérieure", "Milieu du corps de la côte", "Angle du sternum")))
C(Carte("v71-360-26", "360-09", "prises-en-charge", "Rentrer avec un poumon regonflé", "unique", 2,
    "Aspiration réussie, patient confortable, poumon recollé au cliché : que décider ?",
    ["Prise en charge ambulatoire"],
    ["Consignes écrites", "Contrôle à court terme"],
    "Suite",
    "On donne des consignes écrites et un contrôle proche.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Prise en charge ambulatoire", "Drainage de principe", "Hospitalisation d’une semaine", "Pleurodèse immédiate")))
C(Carte("v71-360-27", "360-09", "prises-en-charge", "Ne rien faire, mais regarder", "unique", 1,
    "Lame d’air de 1 cm à l’apex, aucune gêne : que proposer à ce jeune patient ?",
    ["Surveillance simple"],
    ["Résorption spontanée", "Antalgiques et repos"],
    "Conduite",
    "L’air se résorbe en une à trois semaines.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Surveillance simple", "Drain thoracique", "Exsufflation systématique", "Chirurgie le jour même")))
C(Carte("v71-360-28", "360-09", "complications", "Une artère sur le passage", "unique", 2,
    "Aiguille passée au ras inférieur d’une côte, choc une heure après : quel accident ?",
    ["Hémothorax"],
    ["Artère intercostale", "Matité nouvelle"],
    "Accident",
    "C’est l’artère intercostale qui saigne.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Hémothorax", "Chylothorax", "Pyothorax", "Fistule bronchique")))
C(Carte("v71-360-29", "360-09", "sante-publique", "Plus jamais sous l’eau", "unique", 1,
    "Guéri d’un décollement spontané du poumon, non opéré : quel loisir lui interdire définitivement ?",
    ["Plongée en bouteille"],
    ["Variation de pression à la remontée", "Autorisation possible après pleurodèse"],
    "Activité",
    "La remontée peut provoquer un accident mortel.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Plongée en bouteille", "Course à pied", "Voyage en avion après guérison", "Randonnée en montagne")))
C(Carte("v71-360-30", "360-09", "seuils", "Un sur trois", "unique", 1,
    "« Est-ce que ça va revenir ? », premier décollement pulmonaire du jeune : quelle probabilité ?",
    ["Environ 30 %"],
    ["Surtout la première année", "Sevrage tabagique protecteur"],
    "Risque",
    "Arrêter le tabac diminue ce risque.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Environ 30 %", "Environ 3 %", "Environ 60 %", "Environ 90 %")))
C(Carte("v71-360-31", "360-09", "prises-en-charge", "Quand débrancher", "unique", 2,
    "Drain pleural en place depuis trois jours : quelles deux conditions autorisent son ablation ?",
    ["Poumon à la paroi, sans bullage"],
    ["Radiographie de contrôle", "Épreuve de clampage selon les équipes"],
    "Conditions",
    "Une radiographie le vérifie avant le retrait.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Poumon à la paroi, sans bullage", "Douleur absente, appétit revenu", "Température normale, CRP basse", "Radiographie inutile, sommeil correct")))
C(Carte("v71-360-32", "360-09", "prises-en-charge", "Une fuite qui dure", "unique", 2,
    "Bullage persistant au sixième jour de drainage : vers qui se tourner ?",
    ["Avis chirurgical"],
    ["Vidéothoracoscopie", "Résection de bulles et pleurodèse"],
    "Étape",
    "Le chirurgien résèque les bulles et accole la plèvre.",
    ("SPLF, SFMU, SRLF, SFAR, SFCTCV · Prise en charge du pneumothorax spontané, recommandations 2023", "https://splf.fr"), saisie=unique("+Avis chirurgical", "Avis psychiatrique", "Kinésithérapie seule", "Oxygène hyperbare")))
C(Carte("v71-360-33", "360-11", "sante-publique", "Pas de seconde chance là-haut", "unique", 2,
    "Variations de pression en cabine : quel professionnel opère-t-on tôt d’un pneumothorax ?",
    ["Pilote d’avion"],
    ["Avis d’aptitude spécialisé", "Symphyse discutée d’emblée"],
    "Métier",
    "Le plongeur professionnel relève de la même prudence.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Pilote d’avion", "Boulanger", "Chauffeur routier", "Maçon")))
C(Carte("v71-360-34", "360-11", "etiologies", "Retenir sa bouffée", "unique", 2,
    "Bouffée profonde puis apnée volontaire : quel produit favorise bulles et pneumothorax ?",
    ["Cannabis"],
    ["Bulles des sommets", "À demander chez tout jeune"],
    "Produit",
    "Le tabac associé aggrave encore les lésions.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Cannabis", "Protoxyde d’azote", "Cocaïne prisée", "Alcool")))
C(Carte("v71-360-35", "360-04", "imagerie", "Des lignes sans plage", "unique", 7,
    "Mode TM, disparition du bord de mer : quel aspect le remplace ?",
    ["Code-barres"],
    ["Glissement aboli", "Point poumon"],
    "Aspect",
    "Le point poumon est, lui, spécifique.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Code-barres", "Queue de comète", "Verre dépoli", "Rayon de miel")))
C(Carte("v71-360-36", "360-04", "imagerie", "Une fusée qui rassure", "unique", 7,
    "Quelles lignes verticales, si on les voit, écartent un pneumothorax à cet endroit ?",
    ["Lignes B"],
    ["Queues de comète", "Plèvre accolée"],
    "Lignes",
    "Le glissement pleural a la même valeur.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Lignes B", "Lignes A", "Lignes de Looser", "Lignes de Shenton")))
C(Carte("v71-360-37", "360-04", "imagerie", "Au-delà du trait", "unique", 6,
    "Pneumothorax : que devient la trame vasculaire au-delà du liseré ?",
    ["Elle disparaît"],
    ["Hyperclarté", "Poumon rétracté"],
    "Trame",
    "Un pli cutané la laisse au contraire se poursuivre.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Elle disparaît", "Elle se densifie", "Elle s’élargit", "Elle se calcifie")))
C(Carte("v71-360-38", "360-04", "imagerie", "Un seul cliché suffit", "unique", 6,
    "Douleur thoracique du sujet longiligne : quelle radiographie demander ?",
    ["Face en inspiration"],
    ["Liseré", "Debout"],
    "Cliché",
    "Le cliché expiratoire n’apporte rien de plus.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Face en inspiration", "Face en expiration", "Profil couché", "Gril costal")))
C(Carte("v71-360-39", "360-07", "complications", "L’aiguille a dépassé la veine", "unique", 6,
    "Biopsie pulmonaire ou voie sous-clavière : quelle complication pleurale commune ?",
    ["Pneumothorax iatrogène"],
    ["Radiographie de contrôle", "Mésothérapie aussi"],
    "Complication",
    "Le guidage échographique en réduit le risque.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Pneumothorax iatrogène", "Chylothorax tuberculeux", "Pleurésie purulente", "Pachypleurite calcifiée")))
C(Carte("v71-360-40", "360-07", "etiologies", "Au rythme des cycles", "unique", 6,
    "Pneumothorax cataménial : quelle maladie sous-jacente ?",
    ["Endométriose thoracique"],
    ["Dans les 72 h des menstruations", "Côté droit"],
    "Maladie",
    "Des perforations du diaphragme sont parfois visibles.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Endométriose thoracique", "Lymphangioléiomyomatose", "Tuberculose pleurale", "Sarcoïdose")))
C(Carte("v71-360-41", "360-05", "imagerie", "Un grand mince essoufflé", "unique", 6,
    "Pneumothorax : quel signe radiologique de gravité trahit du sang associé ?",
    ["Niveau hydro-aérique"],
    ["Cliché debout", "Bride rompue"],
    "Signe",
    "Déviation du médiastin et bilatéralité comptent aussi.",
    ("British Thoracic Society · Guideline for pleural disease, Thorax 2023", "https://doi.org/10.1136/thorax-2022-219784"), saisie=unique("+Niveau hydro-aérique", "Décollement du sommet", "Ligne pleurale fine", "Côte ancienne")))
C(Carte("v71-360-42", "360-03", "complications", "Un drain mal placé", "unique", 5,
    "Drain thoracique posé par erreur dans une bulle : quelle complication ?",
    ["Une fistule bronchopleurale"],
    ["Bullage persistant", "Avis chirurgical"],
    "Complication",
    "Le scanner départage les images douteuses.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Une fistule bronchopleurale", "Une embolie graisseuse", "Un chylothorax", "Une paralysie diaphragmatique")))
C(Carte("v71-360-43", "360-03", "imagerie", "Une fausse poche d’air", "unique", 5,
    "Clarté arrondie du sommet chez un BPCO : quelle image peut simuler un pneumothorax ?",
    ["Une bulle d’emphysème"],
    ["Scanner avant de drainer", "Bord concave vers les côtes"],
    "Diagnostic",
    "Un drain posé dedans créerait une fistule.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Une bulle d’emphysème", "Une caverne ancienne", "Un abcès", "Une hernie graisseuse")))
C(Carte("v71-360-44", "360-03", "signes", "Une auscultation rassurante", "unique", 5,
    "Pneumothorax au décollement minime : comment peut être l’examen ?",
    ["Tout à fait normal"],
    ["Radiographie nécessaire", "Douleur brève"],
    "Résultat",
    "Un grand décollement abolit le murmure vésiculaire.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Tout à fait normal", "Silencieux des deux côtés", "Riche en crépitants", "Marqué par un souffle")))
C(Carte("v71-360-45", "360-01", "maladies", "Des poumons sains, en apparence", "unique", 6,
    "Pneumothorax du grand jeune homme fumeur, sans maladie connue : quel type ?",
    ["Spontané primaire"],
    ["Rupture de blebs apicaux", "Tabac et cannabis"],
    "Type",
    "Le secondaire survient sur un poumon déjà malade.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Spontané primaire", "Spontané secondaire", "Traumatique", "Iatrogène")))
C(Carte("v71-360-46", "360-01", "mecanismes", "De l’air au mauvais endroit", "unique", 6,
    "Pneumothorax : où l’air s’accumule-t-il ?",
    ["Entre les deux plèvres"],
    ["Cavité virtuelle", "Pression négative perdue"],
    "Lieu",
    "Le poumon se rétracte vers le hile.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Entre les deux plèvres", "Dans le médiastin", "Sous la peau", "Dans le péricarde")))
C(Carte("v71-360-47", "360-07", "maladies", "Un poumon déjà usé", "unique", 5,
    "Pneumothorax avec une BPCO sévère : quel type et quel risque ?",
    ["Spontané secondaire"],
    ["Mal toléré", "Drainage presque toujours"],
    "Type",
    "Même petit, il peut entraîner une détresse respiratoire.",
    ("Collège des enseignants de pneumologie · Référentiel, item 360", "https://cep.splf.fr"), saisie=unique("+Spontané secondaire", "Spontané primaire", "Traumatique fermé", "Cataménial")))
