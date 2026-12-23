"""Item 304 · Tumeurs du foie, primitives et secondaires."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

CDU = ("Collégiale des universitaires en hépato-gastro-entérologie · Référentiel, item 304", "https://www.cdu-hge.fr")
EASL = ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019")
EASLB = ("EASL · Clinical practice guidelines, benign liver tumours, J Hepatol 2016", "https://doi.org/10.1016/j.jhep.2016.04.001")
TNCD = ("TNCD · Thésaurus national de cancérologie digestive, CHC et cancers des voies biliaires", "https://www.snfge.org/tncd")

LOT = Lot(items=[304], theme={304: "gastro"}, icone={304: "stomach"}, etiquette={304: "Tumeurs du foie"})
C = LOT.cartes.append

C(Carte("tfoie-types", "304-01", "maladies", "Tumeurs bénignes ou malignes", "sort", 2,
    "Tumeur hépatique bénigne ou maligne ?",
    ["Bénignes : angiome, HNF, adénome ; malignes : CHC, cholangiocarcinome, métastases"],
    ["Histologie", "Hépatoblastome de l’enfant"],
    "Nature",
    "Tumeurs bénignes : hémangiome (la plus fréquente), hyperplasie nodulaire focale, adénome hépatocellulaire, kyste biliaire simple. Tumeurs malignes : métastases (les plus fréquentes des tumeurs malignes du foie), carcinome hépatocellulaire (premier cancer primitif), cholangiocarcinome intrahépatique, hépatoblastome chez l’enfant.",
    CDU, saisie=tri("Bénigne", "Maligne", a=["Hémangiome", "Hyperplasie nodulaire focale", "Adénome hépatocellulaire"], b=["Carcinome hépatocellulaire", "Cholangiocarcinome intrahépatique", "Métastase de cancer colorectal"])))
C(Carte("tfoie-benignes", "304-01", "maladies", "Tumeurs bénignes du foie", "match", 2,
    "Associe chaque tumeur bénigne à sa caractéristique.",
    ["Angiome : fréquent ; HNF : cicatrice centrale ; adénome : contraception orale, risque hémorragique"],
    ["Femme jeune", "Surveillance ou résection"],
    "Bénigne",
    "Hémangiome : très fréquent, asymptomatique, prise de contraste périphérique nodulaire et centripète, abstention. Hyperplasie nodulaire focale : femme jeune, cicatrice centrale, sans risque de complication, abstention. Adénome hépatocellulaire : femme sous contraception œstroprogestative, risque d’hémorragie et de transformation maligne (sous-type muté bêta-caténine), arrêt de la contraception, résection si plus de 5 cm persistant ou chez l’homme.",
    EASLB, saisie=appariement(("Hémangiome", "Prise de contraste nodulaire périphérique centripète"), ("Hyperplasie nodulaire focale", "Cicatrice centrale"), ("Adénome hépatocellulaire", "Risque d’hémorragie"), ("Kyste biliaire simple", "Lésion liquidienne anéchogène"))))
C(Carte("tfoie-epid", "304-02", "sante-publique", "Épidémiologie", "truefalse", 3,
    "Épidémiologie des tumeurs du foie : vrai ou faux ?",
    ["Métastases plus fréquentes que les cancers primitifs ; CHC sur cirrhose dans 90 %"],
    ["Angiome fréquent", "Homme"],
    "Fréquence",
    "Les métastases sont les tumeurs malignes du foie les plus fréquentes (colorectales en premier). Le carcinome hépatocellulaire, cancer primitif le plus fréquent, touche surtout l’homme et survient sur cirrhose dans environ 90 % des cas en France ; son incidence augmente (maladie métabolique). L’hémangiome concerne plusieurs % de la population et l’hyperplasie nodulaire focale et l’adénome surtout la femme jeune.",
    CDU, saisie=vrai_faux("V Les métastases sont plus fréquentes que le CHC | Le CHC est plus fréquent que les métastases", "V Le CHC survient surtout sur cirrhose | Le CHC survient surtout sur foie sain", "F L’adénome touche surtout l’homme âgé | L’adénome touche surtout la femme jeune", "V L’hémangiome est la tumeur bénigne la plus fréquente | L’hémangiome est une tumeur bénigne rare")))
C(Carte("tfoie-hepatopathies", "304-03", "etiologies", "Hépatopathies à risque de CHC", "multi", 1,
    "Hépatopathies exposant au carcinome hépatocellulaire ?",
    ["Cirrhose de toute cause, hépatite B même sans cirrhose, MASH, hémochromatose"],
    ["Surveillance semestrielle", "Virus hépatotropes"],
    "Hépatopathie chronique",
    "Principales situations à risque : cirrhose quelle qu’en soit la cause (alcool, VHC, VHB, maladie stéatosique métabolique, hémochromatose, déficit en alpha-1-antitrypsine, hépatite auto-immune), infection chronique par le VHB même sans cirrhose, stéatohépatite métabolique au stade de fibrose avancée, plus rarement adénome muté bêta-caténine. Les patients cirrhotiques ont une échographie hépatique tous les 6 mois.",
    EASL, saisie=multiple("+Cirrhose alcoolique", "+Hépatite B chronique sans cirrhose", "+Hémochromatose au stade de cirrhose", "+Stéatohépatite métabolique avancée", "Hémangiome hépatique", "Lithiase vésiculaire")))
C(Carte("tfoie-depistage", "304-03", "seuils", "Surveillance de la cirrhose", "slider", 1,
    "Intervalle de surveillance échographique du foie cirrhotique ?",
    ["6 mois"],
    ["Dépistage du CHC", "Échographie"],
    "Mois",
    "Le dépistage du carcinome hépatocellulaire chez le cirrhotique (et certains porteurs du VHB) repose sur une échographie hépatique tous les 6 mois, faite par un opérateur entraîné, avec ou sans dosage de l’alpha-fœtoprotéine, pour diagnostiquer des tumeurs accessibles à un traitement curatif.",
    EASL, saisie=curseur("Intervalle (mois)", 6, 1, 24, 1, "mois")))
C(Carte("tfoie-demarche", "304-04", "methodologie", "Démarche initiale", "order", 2,
    "Ordonne la démarche devant un nodule hépatique découvert à l’échographie.",
    ["Contexte, bilan hépatique et marqueurs, imagerie injectée, biopsie si atypique"],
    ["Cirrhose ou non", "Cancer connu"],
    "Démarche",
    "Démarche : contexte (cirrhose ou hépatopathie connue, cancer connu, sexe, âge, contraception), examen clinique, bilan hépatique et marqueurs (alpha-fœtoprotéine, ACE, CA 19-9 selon contexte), caractérisation par imagerie en coupe injectée (scanner multiphasique ou IRM hépatique), puis biopsie si l’imagerie n’est pas typique ou si une confirmation histologique est nécessaire, avant décision en réunion de concertation pluridisciplinaire.",
    CDU, saisie=ordre("Contexte clinique", "Bilan biologique et marqueurs", "Scanner ou IRM injectés", "Biopsie si imagerie atypique", "RCP")))
C(Carte("tfoie-chc-diag", "304-04", "imagerie", "Diagnostic non invasif du CHC", "truefalse", 2,
    "Nodule de 2 cm sur cirrhose : vrai ou faux ?",
    ["Hypervascularisation artérielle et lavage portal suffisent sans biopsie"],
    ["Phase veineuse", "Foie cirrhotique seulement"],
    "Wash-out",
    "Chez un patient cirrhotique, un nodule de plus de 1 cm présentant au scanner ou à l’IRM une hypervascularisation au temps artériel et un lavage (wash-out) au temps portal ou tardif permet un diagnostic non invasif de carcinome hépatocellulaire, sans biopsie. Sur foie non cirrhotique, ou si l’aspect est atypique, une biopsie est nécessaire. L’alpha-fœtoprotéine a une valeur pronostique, sa normalité n’élimine pas le diagnostic.",
    EASL, saisie=vrai_faux("V Le diagnostic peut être radiologique sur cirrhose | Le diagnostic exige une biopsie sur cirrhose", "F Une biopsie est toujours obligatoire | Une biopsie n’est pas toujours obligatoire", "F Une alpha-fœtoprotéine normale élimine le CHC | Une alpha-fœtoprotéine normale n’élimine pas le CHC", "V Sur foie sain, une biopsie est nécessaire | Sur foie sain, l’imagerie suffit au diagnostic")))
C(Carte("tfoie-imagerie", "304-05", "imagerie", "Stratégie d’imagerie", "match", 2,
    "Associe chaque situation à l’imagerie adaptée.",
    ["Dépistage : échographie ; caractérisation : IRM ou scanner multiphasique ; extension : scanner thoracique"],
    ["Injection", "Temps artériel et portal"],
    "Imagerie",
    "L’échographie est l’examen de dépistage et de découverte. La caractérisation repose sur l’IRM hépatique (examen le plus performant, notamment pour les tumeurs bénignes) ou le scanner multiphasique (temps artériel, portal et tardif). Le bilan d’extension d’un cancer comporte un scanner thoracique (et abdomino-pelvien). L’échographie de contraste aide en cas de contre-indication.",
    CDU, saisie=appariement(("Dépistage chez le cirrhotique", "Échographie"), ("Caractérisation d’une tumeur bénigne", "IRM hépatique"), ("Bilan d’extension d’un CHC", "Scanner thoracique"))))
C(Carte("tfoie-metastase", "304-06", "methodologie", "Diagnostic de métastase hépatique", "multi", 2,
    "Démarche devant des lésions hépatiques multiples évocatrices de métastases ?",
    ["Scanner TAP, recherche du primitif (coloscopie), ACE, biopsie si primitif inconnu"],
    ["Côlon en premier", "Hypodenses en cible"],
    "Origine",
    "Devant des métastases hépatiques : rechercher le cancer primitif (colorectal en premier, puis pancréas, estomac, sein, poumon, mélanome, tumeurs neuroendocrines) par l’examen clinique, le scanner thoraco-abdomino-pelvien, la coloscopie et les marqueurs orientés (ACE, CA 19-9). Une biopsie hépatique est nécessaire si le primitif reste inconnu ou en cas de doute diagnostique ; elle précise l’origine par immunohistochimie.",
    TNCD, saisie=multiple("+Scanner thoraco-abdomino-pelvien", "+Coloscopie", "+Dosage de l’ACE", "+Biopsie si primitif inconnu", "Ponction d’ascite", "Scintigraphie osseuse")))
C(Carte("tfoie-chc-clinique", "304-07", "signes", "Présentation du CHC", "multi", 2,
    "Circonstances de découverte d’un carcinome hépatocellulaire ?",
    ["Dépistage, décompensation de cirrhose, douleur, AEG, hémopéritoine, thrombose porte"],
    ["Souvent asymptomatique", "Paranéoplasique"],
    "Découverte",
    "Le CHC est souvent découvert lors du dépistage échographique, asymptomatique. Sinon : décompensation d’une cirrhose (ascite, ictère, encéphalopathie, hémorragie digestive), douleur de l’hypochondre droit, altération de l’état général, hépatomégalie dure et irrégulière, fièvre, hémopéritoine par rupture, thrombose portale tumorale, syndromes paranéoplasiques (polyglobulie, hypoglycémie, hypercalcémie).",
    CDU, saisie=multiple("+Décompensation de cirrhose", "+Thrombose portale", "+Hémopéritoine", "+Polyglobulie", "Ictère nu indolore avec grosse vésicule", "Hypokaliémie")))
C(Carte("tfoie-photo-meta", "304-08", "imagerie", "Scanner de métastases hépatiques", "single", 2,
    "Scanner au temps portal : multiples nodules hypodenses à rehaussement périphérique. Diagnostic ?",
    ["Métastases hépatiques"],
    ["Aspect en cible", "Cancer colorectal"],
    "Multiples",
    "Au scanner injecté au temps portal, les métastases hépatiques apparaissent comme des nodules multiples, de tailles variables, hypodenses, parfois avec un rehaussement périphérique en couronne ou en cible. Les métastases de tumeurs neuroendocrines ou de rein peuvent être hypervasculaires au temps artériel.",
    CDU, saisie=unique("+Métastases hépatiques", "Hémangiomes multiples", "Kystes biliaires simples", "Stéatose hépatique")))
C(Carte("tfoie-biliaire-fdr", "304-09", "etiologies", "Facteurs de risque des tumeurs biliaires", "sort", 3,
    "Facteur de risque du cholangiocarcinome ou du cancer de la vésicule ?",
    ["Cholangiocarcinome : CSP, Caroli, douves ; vésicule : lithiase, porcelaine, polype > 1 cm"],
    ["Inflammation chronique", "MICI"],
    "Inflammation biliaire",
    "Les tumeurs biliaires naissent d’une inflammation chronique de l’épithélium biliaire. Cholangiocarcinome : cholangite sclérosante primitive (souvent associée à une MICI), maladie de Caroli et kystes du cholédoque, lithiase intrahépatique, douves (Asie), cirrhose. Cancer de la vésicule : lithiase vésiculaire ancienne, vésicule porcelaine, polype vésiculaire de plus de 1 cm, anomalie de la jonction biliopancréatique.",
    TNCD, saisie=tri("Cholangiocarcinome", "Cancer de la vésicule", a=["Cholangite sclérosante primitive", "Maladie de Caroli", "Douves du foie"], b=["Vésicule porcelaine", "Polype vésiculaire de 15 mm", "Lithiase vésiculaire ancienne"])))
C(Carte("tfoie-biliaire-clinique", "304-10", "signes", "Présentation des tumeurs biliaires", "multi", 1,
    "Présentation typique d’un cholangiocarcinome péri-hilaire ?",
    ["Ictère cholestatique progressif indolore, prurit, selles décolorées, amaigrissement"],
    ["Pas de grosse vésicule si hilaire", "Courvoisier-Terrier si distal"],
    "Sans fièvre ni douleur",
    "Les tumeurs biliaires se révèlent le plus souvent par un ictère cholestatique d’installation progressive, sans fièvre ni douleur au début (ictère nu), avec prurit, urines foncées, selles décolorées, amaigrissement. Une grosse vésicule palpable (signe de Courvoisier-Terrier) oriente vers un obstacle sous le canal cystique (cholangiocarcinome distal, cancer du pancréas, ampullome) ; elle manque dans l’atteinte hilaire. Angiocholite rare avant instrumentation.",
    TNCD, saisie=multiple("+Ictère progressif", "+Prurit", "+Selles décolorées", "+Amaigrissement", "Fièvre élevée d’emblée", "Douleur biliaire typique")))
C(Carte("tfoie-ttt", "304-11", "prises-en-charge", "Traitement des tumeurs du foie", "match", 2,
    "Associe chaque tumeur à sa prise en charge de principe.",
    ["Angiome, HNF : abstention ; adénome : arrêt de la pilule ; petit CHC : curatif ; métastases : résection si possible"],
    ["RCP", "Transplantation"],
    "Traitement",
    "Hémangiome et hyperplasie nodulaire focale : abstention. Adénome : arrêt de la contraception œstroprogestative et contrôle de la perte de poids, résection si plus de 5 cm persistant, si homme ou si muté bêta-caténine. CHC : décision en RCP ; traitements curatifs (résection, transplantation selon les critères de Milan, destruction percutanée par radiofréquence des petites tumeurs) ou palliatifs (chimio-embolisation, immunothérapie associée à un anti-angiogénique, soins de support). Métastases colorectales : résection si possible, associée à la chimiothérapie.",
    TNCD, saisie=appariement(("Hémangiome asymptomatique", "Abstention"), ("Adénome sous contraception orale", "Arrêt de la contraception"), ("CHC unique de 2 cm sur cirrhose compensée", "Traitement curatif"), ("Métastases colorectales résécables", "Chirurgie et chimiothérapie"))))
C(Carte("tfoie-transplant", "304-11", "prises-en-charge", "Transplantation et CHC", "truefalse", 3,
    "Transplantation hépatique et CHC : vrai ou faux ?",
    ["Traite le cancer et la cirrhose ; critères de Milan ou score AFP"],
    ["Un nodule ≤ 5 cm", "Trois nodules ≤ 3 cm"],
    "Milan",
    "La transplantation hépatique traite à la fois la tumeur et la cirrhose sous-jacente. Elle est réservée aux CHC limités : critères de Milan (un nodule de 5 cm ou moins, ou jusqu’à 3 nodules de 3 cm ou moins, sans invasion vasculaire ni métastase) ; en France, le score AFP (taille, nombre, alpha-fœtoprotéine) est utilisé. Contre-indiquée en cas de métastases ou de thrombose portale tumorale.",
    EASL, saisie=vrai_faux("V Elle traite aussi la cirrhose | Elle laisse la cirrhose en place", "V Les critères de Milan limitent sa place | Les critères de Milan sont sans importance", "F Elle est indiquée en cas de métastases | Elle est contre-indiquée en cas de métastases", "V Le score AFP est utilisé en France | Le score AFP n’est pas utilisé en France")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "tfoie-ttt": "edn-304-11-v58",
    "tfoie-types": "lot-304-01",
    "tfoie-epid": "lot-304-02",
    "tfoie-hepatopathies": "lot-304-03",
    "tfoie-demarche": "lot-304-04",
    "tfoie-imagerie": "lot-304-05",
    "tfoie-chc-clinique": "lot-304-07",
    "tfoie-biliaire-fdr": "lot-304-09",
    "tfoie-biliaire-clinique": "lot-304-10"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("tfoie-v-chc", "304-07", "signes", "Présentation du CHC", "truefalse", 6,
    "Carcinome hépatocellulaire : vrai ou faux ?",
    ["Souvent asymptomatique, découvert au dépistage"],
    ["Cirrhose", "Échographie semestrielle", "Décompensation"],
    "Présentation",
    "Le CHC survient dans 90 % des cas sur cirrhose. Il est souvent asymptomatique et découvert lors de l’échographie semestrielle de dépistage. Il peut se révéler par une décompensation de la cirrhose, une douleur, une altération de l’état général ou une thrombose porte. Le diagnostic peut être radiologique sur cirrhose (prise de contraste artérielle et lavage).",
    EASL, saisie=vrai_faux("V Il survient le plus souvent sur cirrhose | Il survient rarement sur cirrhose",
                           "V Il peut révéler une décompensation de cirrhose | Il ne décompense pas la cirrhose",
                           "F Il est révélé par un ictère dans la plupart des cas | Il est souvent découvert par le dépistage",
                           "F Le dépistage repose sur un scanner annuel | Le dépistage repose sur une échographie semestrielle")))
C(Carte("tfoie-v-biliaire", "304-10", "signes", "Cholangiocarcinome", "single", 6,
    "Ictère progressif, prurit, vésicule non palpable, dilatation intrahépatique isolée : tumeur ?",
    ["Cholangiocarcinome hilaire"],
    ["Klatskin", "Voies biliaires", "Obstacle haut"],
    "Siège de l’obstacle",
    "Un cholangiocarcinome hilaire (tumeur de Klatskin) donne un ictère cholestatique progressif avec prurit, sans grosse vésicule (obstacle au-dessus du cystique), avec dilatation des voies biliaires intrahépatiques sans dilatation de la voie biliaire principale. Une tumeur de la tête du pancréas donne une grosse vésicule.",
    TNCD, saisie=unique("+Cholangiocarcinome hilaire", "Cancer de la tête du pancréas", "Ampullome vatérien", "Adénome hépatocellulaire")))
C(Carte("tfoie-w-dem1", "304-04", "imagerie", "Démarche diagnostique", "single", 6,
    "Nodule hépatique découvert à l’échographie : examen suivant ?",
    ["Imagerie en coupe injectée"],
    ["Scanner ou IRM", "Contraste", "Caractériser"],
    "Caractérisation",
    "Nodule hépatique : contexte (cirrhose, cancer connu), puis caractérisation par imagerie en coupe dynamique (scanner multiphasique ou IRM, ± échographie de contraste). Biopsie si l’imagerie n’est pas concluante.",
    CDU, saisie=unique("+Imagerie en coupe injectée", "Biopsie d’emblée", "Simple surveillance à 1 an", "Scintigraphie hépatobiliaire au HIDA")))
C(Carte("tfoie-w-dem2", "304-04", "methodologie", "Démarche diagnostique", "single", 6,
    "Nodule hépatique : premier élément d’orientation ?",
    ["Foie sain ou cirrhotique"],
    ["Terrain", "Hépatopathie", "Contexte"],
    "Contexte clinique",
    "Sur foie cirrhotique, un nodule est un carcinome hépatocellulaire jusqu’à preuve du contraire. Sur foie sain, penser d’abord aux lésions bénignes (angiome, hyperplasie nodulaire focale, adénome) ou aux métastases si cancer connu.",
    EASL, saisie=unique("+Foie sain ou cirrhotique", "Taille de la rate", "Groupe sanguin", "Taux d’alpha-fœtoprotéine isolé")))
C(Carte("tfoie-w-chc1", "304-07", "signes", "Tumeur primitive du foie", "single", 6,
    "Carcinome hépatocellulaire : circonstance de découverte idéale ?",
    ["Échographie de surveillance de cirrhose"],
    ["Dépistage", "Six mois", "Asymptomatique"],
    "Découverte précoce",
    "CHC : découverte idéale par la surveillance échographique semestrielle des cirrhoses (stade curable) ; sinon décompensation de cirrhose, douleur, AEG, ictère, hémopéritoine, thrombose portale.",
    EASL, saisie=unique("+Échographie de surveillance de cirrhose", "Ictère", "Hémopéritoine", "Altération de l’état général à un stade avancé")))
C(Carte("tfoie-w-chc2", "304-07", "signes", "Tumeur primitive du foie", "single", 6,
    "Cirrhotique stable qui décompense brutalement : diagnostic à rechercher ?",
    ["Carcinome hépatocellulaire"],
    ["Imagerie", "Thrombose porte", "Nodule"],
    "Cause de décompensation",
    "Toute décompensation inexpliquée d’une cirrhose (ascite, ictère, hémorragie digestive, encéphalopathie) doit faire rechercher un CHC et une thrombose portale (tumorale ou cruorique).",
    CDU, saisie=unique("+Carcinome hépatocellulaire", "Angiome hépatique", "Hyperplasie nodulaire focale", "Kyste biliaire simple")))
C(Carte("tfoie-w-bil1", "304-10", "signes", "Tumeurs biliaires", "single", 6,
    "Ictère sans fièvre, grosse vésicule palpable : obstacle évoqué ?",
    ["Tumeur sous le canal cystique"],
    ["Courvoisier", "Néoplasique", "Distal"],
    "Loi de Courvoisier-Terrier",
    "Loi de Courvoisier-Terrier : ictère + grosse vésicule = obstacle tumoral sous l’abouchement du cystique (cancer de la tête du pancréas, ampullome, cholangiocarcinome distal). Cholangiocarcinome péri-hilaire : vésicule non palpable, dilatation intrahépatique isolée.",
    CDU, saisie=unique("+Tumeur sous le canal cystique", "Lithiase vésiculaire", "Hépatite virale", "Tumeur du hile hépatique sans dilatation")))
C(Carte("tfoie-w-bil2", "304-10", "signes", "Tumeurs biliaires", "single", 6,
    "Cholangiocarcinome : signe révélateur le plus fréquent ?",
    ["Ictère cholestatique"],
    ["Prurit", "Urines foncées", "Selles décolorées"],
    "Obstruction",
    "Tumeurs biliaires : ictère cholestatique progressif sans fièvre avec prurit (cholangiocarcinome), douleur, AEG ; cancer de la vésicule souvent découvert sur pièce de cholécystectomie ou à un stade avancé.",
    CDU, saisie=unique("+Ictère cholestatique", "Hématémèse", "Diarrhée", "Fièvre isolée avec frissons")))
C(Carte("tfoie-w-hep1", "304-03", "etiologies", "Hépatopathies à risque", "single", 6,
    "Hépatite B sans cirrhose : risque de carcinome hépatocellulaire ?",
    ["Possible"],
    ["Oncogène", "Intégration", "Surveillance"],
    "Particularité virale",
    "Hépatopathies à risque de CHC : cirrhose de toute cause (alcool, VHC, VHB, NASH, hémochromatose), et hépatite B même sans cirrhose (intégration du génome viral), surtout si antécédent familial ou origine africaine/asiatique.",
    EASL, saisie=unique("+Possible", "Nul", "Identique à la population générale", "Plus faible qu’en population générale")))
C(Carte("tfoie-w-hep2", "304-03", "etiologies", "Hépatopathies à risque", "single", 6,
    "Maladie génétique du fer exposant au carcinome hépatocellulaire ?",
    ["Hémochromatose HFE"],
    ["Surcharge", "C282Y", "Ferritine"],
    "Cause métabolique",
    "L’hémochromatose génétique (mutation C282Y homozygote de HFE) expose au CHC surtout au stade de cirrhose. Autres : maladie de Wilson (rare), déficit en alpha-1-antitrypsine, stéatohépatite métabolique.",
    EASL, saisie=unique("+Hémochromatose HFE", "Thalassémie mineure", "Anémie ferriprive", "Drépanocytose hétérozygote AS")))
C(Carte("tfoie-w-meta", "304-06", "methodologie", "Métastases hépatiques", "single", 6,
    "Métastases hépatiques sans primitif connu : examen de preuve ?",
    ["Biopsie hépatique"],
    ["Histologie", "Immunohistochimie", "Primitif"],
    "Diagnostic positif",
    "Métastases hépatiques : diagnostic évoqué en imagerie (lésions multiples) ; sans cancer connu, biopsie hépatique guidée (histologie et immunohistochimie orientant le primitif), bilan d’extension et recherche du primitif (côlon, pancréas, sein, poumon).",
    CDU, saisie=unique("+Biopsie hépatique", "Dosage d’alpha-fœtoprotéine", "Scintigraphie", "Échographie de contraste de contrôle à trois mois")))
C(Carte("tfoie-w-strat", "304-05", "imagerie", "Stratégie d’exploration", "single", 6,
    "Nodule > 1 cm sur cirrhose : imagerie pour un diagnostic non invasif ?",
    ["Scanner ou IRM multiphasique"],
    ["Wash-out", "Hypervascularisation", "Temps artériel"],
    "Critères radiologiques",
    "Nodule > 1 cm sur cirrhose : imagerie dynamique (scanner ou IRM) ; hypervascularisation au temps artériel et lavage (wash-out) au temps portal ou tardif = CHC (critères non invasifs) ; sinon biopsie.",
    EASL, saisie=unique("+Scanner ou IRM multiphasique", "Radiographie de l’abdomen sans préparation", "Échographie simple", "TEP-scanner au FDG de première intention")))
C(Carte("tfoie-w-tdm", "304-08", "imagerie", "Scanner des métastases", "single", 6,
    "Scanner portal : métastases de cancer colorectal, aspect typique ?",
    ["Nodules multiples hypodenses"],
    ["Cible", "Rehaussement périphérique", "Hypovasculaire"],
    "Aspect radiologique",
    "Métastases hépatiques de cancer colorectal : nodules multiples, hypodenses au temps portal, à rehaussement périphérique (aspect en cible). Métastases hypervasculaires : tumeurs neuroendocrines, rein, mélanome, thyroïde.",
    CDU, saisie=unique("+Nodules multiples hypodenses", "Nodule unique hyperdense calcifié", "Kyste à paroi fine", "Prise de contraste nodulaire centripète de l’angiome")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("tfoie-x-bi1", "304-10", "signes", "Ictère tumoral", "truefalse", 4,
    "Ictère des tumeurs biliaires : vrai ou faux ?",
    ["Vrai"],
    ["Installation", "Fièvre", "Prurit"],
    "Cholestase",
    "Les tumeurs biliaires se révèlent le plus souvent par un ictère cholestatique d’installation progressive, sans fièvre ni douleur au début, avec prurit, urines foncées et selles décolorées. Angiocholite rare avant instrumentation.",
    CDU, saisie=vrai_faux("V L’installation est progressive | L’installation est brutale et fébrile",
                         "V Les urines sont foncées | Les urines sont claires",
                         "V L’angiocholite est rare avant instrumentation | L’angiocholite est le mode de révélation habituel")))
C(Carte("tfoie-x-bi2", "304-10", "signes", "Signe de Courvoisier-Terrier", "single", 5,
    "Ictère et grosse vésicule palpable : nom du signe ?",
    ["Courvoisier-Terrier"],
    ["Vésicule", "Obstacle bas", "Pancréas"],
    "Éponyme",
    "Signe de Courvoisier-Terrier : ictère sans fièvre avec grosse vésicule palpable, évoquant un obstacle tumoral sous l’abouchement du cystique (tête du pancréas, ampullome, cholangiocarcinome distal). Il manque dans l’atteinte hilaire.",
    CDU, saisie=unique("+Courvoisier-Terrier", "Murphy", "Triade de Charcot", "Signe de Cullen-Grey-Turner")))
C(Carte("tfoie-x-bi3", "304-10", "imagerie", "Niveau de l’obstacle", "match", 5,
    "Associez l’imagerie au niveau de l’obstacle biliaire.",
    ["Voies intrahépatiques seules : hile", "Voie principale et vésicule : obstacle bas"],
    ["Dilatation", "Cystique", "Échographie"],
    "Topographie",
    "Dilatation des voies biliaires intrahépatiques isolée, sans dilatation de la voie biliaire principale ni grosse vésicule : obstacle hilaire (tumeur de Klatskin). Dilatation de la voie principale et grosse vésicule : obstacle bas (tête du pancréas, ampoule).",
    CDU, saisie=appariement(("Dilatation intrahépatique isolée", "Cholangiocarcinome hilaire"), ("Voie principale et vésicule dilatées", "Cancer de la tête du pancréas"), ("Vésicule épaissie avec masse", "Cancer de la vésicule"))))
C(Carte("tfoie-x-bi4", "304-10", "maladies", "Cancer de la vésicule", "single", 5,
    "Cancer de la vésicule biliaire : circonstance de découverte fréquente ?",
    ["Examen de la pièce de cholécystectomie"],
    ["Lithiase", "Anatomopathologie", "Fortuit"],
    "Découverte",
    "Le cancer de la vésicule est souvent découvert sur pièce de cholécystectomie pour lithiase ; les formes symptomatiques sont souvent évoluées.",
    TNCD, saisie=unique("+Examen de la pièce de cholécystectomie", "Hémorragie digestive haute", "Dosage de l’alphafœtoprotéine en dépistage", "Occlusion intestinale aiguë")))
C(Carte("tfoie-x-bi5", "304-10", "signes", "Cholestase tumorale", "multi", 4,
    "Ictère par tumeur biliaire : signes associés ?",
    ["Prurit", "Urines foncées", "Selles décolorées", "Amaigrissement"],
    ["Bile", "Cholestase", "Altération"],
    "Rétention",
    "Ictère cholestatique tumoral : prurit, urines foncées, selles décolorées, amaigrissement et altération de l’état général ; fièvre et douleur absentes au début.",
    CDU, saisie=multiple("+Prurit", "+Urines foncées", "+Selles décolorées", "+Amaigrissement", "Fièvre élevée inaugurale", "Douleur biliaire brutale")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("tfoie-y-hp1", "304-03", "etiologies", "Hépatopathies à risque", "multi", 5,
    "Hépatopathies moins connues exposant au carcinome hépatocellulaire ?",
    ["Hémochromatose HFE", "Déficit en alpha-1-antitrypsine", "Hépatite auto-immune cirrhotique"],
    ["Fer", "Protéase", "Anticorps"],
    "Terrain",
    "Principales situations à risque : cirrhose de toute cause (alcool, virus B et C, MASH, hémochromatose, déficit en alpha-1-antitrypsine, hépatite auto-immune), hépatite B même sans cirrhose ; plus rarement adénome muté bêta-caténine.",
    EASL, saisie=multiple("+Hémochromatose HFE", "+Déficit en alpha-1-antitrypsine", "+Hépatite auto-immune cirrhotique", "Angiome hépatique", "Kyste biliaire simple")))
C(Carte("tfoie-y-hp2", "304-03", "mecanismes", "Hépatite B sans cirrhose", "single", 6,
    "Pourquoi le virus B expose-t-il au CHC même sans cirrhose ?",
    ["Intégration du génome viral"],
    ["ADN", "Hépatocyte", "Oncogenèse"],
    "Mécanisme",
    "Le VHB est un virus à ADN dont le génome s’intègre dans celui de l’hépatocyte, ce qui favorise directement la carcinogenèse : CHC possible même sans cirrhose.",
    EASLB, saisie=unique("+Intégration du génome viral", "Surcharge en fer hépatique", "Obstruction des voies biliaires", "Toxicité directe de l’éthanol")))
C(Carte("tfoie-y-hp3", "304-03", "prises-en-charge", "Surveillance du cirrhotique", "truefalse", 5,
    "Dépistage du CHC chez le cirrhotique : vrai ou faux ?",
    ["Vrai"],
    ["Opérateur", "Curatif", "Semestre"],
    "Dépistage",
    "Échographie hépatique tous les 6 mois, faite par un opérateur entraîné, avec ou sans dosage de l’alpha-fœtoprotéine, pour diagnostiquer des tumeurs accessibles à un traitement curatif.",
    EASL, saisie=vrai_faux("V L’échographie est faite tous les 6 mois | L’échographie est faite à 3 ans d’intervalle",
                           "V Le but est de trouver des tumeurs curables | Le but est de trouver des tumeurs métastatiques",
                           "V L’alpha-fœtoprotéine est facultative | L’alpha-fœtoprotéine remplace l’échographie")))
C(Carte("tfoie-y-hp4", "304-03", "maladies", "Adénome à risque", "single", 6,
    "Adénome hépatique à risque de transformation maligne : sous-type ?",
    ["Muté bêta-caténine"],
    ["Wnt", "Homme", "Mutation"],
    "Tumeur bénigne",
    "Parmi les adénomes hépatocellulaires, le sous-type muté bêta-caténine expose au risque de transformation en carcinome hépatocellulaire (surtout chez l’homme) ; il justifie une résection.",
    TNCD, saisie=unique("+Muté bêta-caténine", "Inflammatoire classique", "Inactivé HNF1α", "Hyperplasie nodulaire focale")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("tfoie-s-chc1", "304-07", "imagerie", "Diagnostic radiologique", "single", 6,
    "Nodule sur cirrhose avec wash-in artériel et wash-out portal : diagnostic ?",
    ["Carcinome hépatocellulaire"],
    ["Biopsie non obligatoire", "Scanner", "IRM"],
    "Diagnostic",
    "Sur cirrhose, le diagnostic de CHC peut être radiologique (nodule > 1 cm avec hypervascularisation artérielle et lavage portal ou tardif au scanner ou à l’IRM), sans biopsie ; présentation : dépistage échographique, décompensation de cirrhose, douleur de l’hypochondre droit, altération de l’état général.",
    EASL, saisie=unique("+Carcinome hépatocellulaire", "Hémangiome", "Hyperplasie nodulaire focale", "Kyste biliaire")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("tfoie-h-met1", "304-06", "biologie", "Métastase : immunohistochimie", "truefalse", 5,
    "Métastases hépatiques : vrai ou faux ?",
    ["La biopsie précise l’origine"],
    ["Primitif", "Scanner"],
    "Diagnostic",
    "Diagnostic évoqué en imagerie (lésions multiples, scanner thoraco-abdomino-pelvien), recherche du primitif (coloscopie, examen clinique) ; biopsie hépatique si primitif inconnu ou doute : elle précise l’origine par immunohistochimie.",
    TNCD, saisie=vrai_faux("V L’immunohistochimie oriente vers le primitif | L’immunohistochimie ne renseigne pas sur le primitif",
                          "V Une coloscopie cherche un primitif colique | Une coloscopie est inutile devant des métastases hépatiques",
                          "F La biopsie s’impose même si le primitif est prouvé | La biopsie est inutile si le primitif est prouvé et typique")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("tfoie-e-chc1", "304-05", "imagerie", "CHC : aspect typique", "single", 5,
    "Nodule > 1 cm sur cirrhose : aspect au scanner multiphasique affirmant un CHC ?",
    ["Wash-in artériel et wash-out portal"],
    ["Non invasif", "Contraste", "Lavage"],
    "Aspect",
    "Nodule > 1 cm sur cirrhose : diagnostic non invasif de CHC si hypervascularisation au temps artériel et lavage au temps portal ou tardif (scanner ou IRM multiphasique) ; l’échographie de contraste aide en cas de contre-indication.",
    EASL, saisie=unique("+Wash-in artériel et wash-out portal", "Hypodensité sans prise de contraste", "Calcifications", "Remplissage centripète")))
C(Carte("tfoie-e-ceus1", "304-05", "imagerie", "Échographie de contraste", "single", 5,
    "Caractérisation d’un nodule hépatique, scanner et IRM contre-indiqués : examen ?",
    ["Échographie de contraste"],
    ["Microbulles", "Allergie", "Insuffisance rénale"],
    "Examen",
    "L’échographie de contraste (microbulles) aide à caractériser un nodule hépatique en cas de contre-indication au scanner ou à l’IRM.",
    EASL, saisie=unique("+Échographie de contraste", "Radiographie de l’abdomen", "Scintigraphie osseuse", "Cholangiographie")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("tfoie-b-dem1", "304-04", "imagerie", "Nodule sur cirrhose", "single", 4,
    "Nodule hépatique sur cirrhose : hypothèse par défaut ?",
    ["Carcinome hépatocellulaire"],
    ["Wash-out", "Dynamique"],
    "Hypothèse",
    "Sur cirrhose, un nodule est un carcinome hépatocellulaire jusqu’à preuve du contraire : caractérisation par imagerie en coupe dynamique (scanner ou IRM) ; une hypervascularisation artérielle avec lavage (wash-out) portal ou tardif permet un diagnostic non invasif de CHC. Sur foie sain, penser d’abord aux lésions bénignes (angiome, HNF, adénome) et aux métastases ; AFP, ACE, CA 19-9 selon contexte, avant décision en RCP.",
    EASL, saisie=unique("+Carcinome hépatocellulaire", "Angiome", "Hyperplasie nodulaire focale", "Kyste biliaire")))
C(Carte("tfoie-b-dem2", "304-04", "imagerie", "Diagnostic non invasif du CHC", "single", 4,
    "CHC sur cirrhose : profil vasculaire diagnostique ?",
    ["Hypervascularisation artérielle puis lavage"],
    ["Temps portal", "Non invasif"],
    "Imagerie",
    "Hypervascularisation au temps artériel suivie d’un lavage au temps portal ou tardif : diagnostic non invasif de CHC chez le cirrhotique, sans biopsie.",
    EASL, saisie=unique("+Hypervascularisation artérielle puis lavage", "Remplissage centripète", "Cicatrice centrale", "Hypodensité sans rehaussement")))
C(Carte("tfoie-b-dem3", "304-04", "imagerie", "Nodule sur foie sain", "single", 5,
    "Nodule hépatique de découverte fortuite sur foie sain : première hypothèse ?",
    ["Lésion bénigne"],
    ["Angiome", "Fréquent"],
    "Hypothèse",
    "Sur foie sain, penser d’abord aux lésions bénignes (angiome, hyperplasie nodulaire focale, adénome) et, si contexte de cancer, aux métastases.",
    EASLB, saisie=unique("+Lésion bénigne", "Carcinome hépatocellulaire", "Cholangiocarcinome", "Abcès amibien")))
C(Carte("tfoie-b-met1", "304-08", "imagerie", "Métastases hépatiques au scanner", "single", 4,
    "Métastases hépatiques au temps portal : aspect habituel ?",
    ["Hypodenses multiples"],
    ["Cible", "Couronne"],
    "Aspect",
    "Au scanner injecté au temps portal, les métastases sont typiquement hypodenses, multiples, de tailles variables, parfois avec un rehaussement périphérique en couronne ou un aspect en cible. Les métastases de tumeurs neuroendocrines, de rein (et de mélanome, thyroïde) peuvent être hypervasculaires au temps artériel.",
    TNCD, saisie=unique("+Hypodenses multiples", "Hyperdenses calcifiées uniques", "Kystiques à paroi fine", "Graisseuses")))
C(Carte("tfoie-b-met2", "304-08", "imagerie", "Métastases hypervasculaires", "multiple", 5,
    "Métastases hépatiques hypervasculaires au temps artériel : primitifs ?",
    ["Tumeur neuroendocrine", "Rein", "Mélanome"],
    ["Artériel", "Rehaussement"],
    "Primitifs",
    "Hypervasculaires : tumeurs neuroendocrines, rein, mélanome, thyroïde ; les métastases colorectales sont hypovasculaires.",
    CDU, saisie=multiple("+Tumeur neuroendocrine", "+Rein", "+Mélanome", "Côlon", "Pancréas exocrine")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("tfoie-m-pec1", "304-11", "prises-en-charge", "Tumeurs du foie : traitement", "match", 5,
    "Associer tumeur hépatique et prise en charge",
    ["Associer"],
    ["Bénigne", "Maligne"],
    "Principes",
    "Hyperplasie nodulaire focale : abstention ; adénome : arrêt de la contraception œstroprogestative, contrôle de la perte de poids, résection si plus de 5 cm persistant ou si muté bêta-caténine ; CHC : résection, transplantation, destruction percutanée par radiofréquence des petites tumeurs, chimioembolisation, immunothérapie associée à un anti-angiogénique en stade avancé.",
    EASL, saisie=appariement(("Hyperplasie nodulaire focale", "Abstention"), ("Adénome muté bêta-caténine", "Résection"), ("Petit CHC", "Radiofréquence"), ("CHC avancé", "Atézolizumab-bévacizumab"))))
C(Carte("tfoie-m-pec2", "304-11", "seuils", "Adénome hépatique", "single", 5,
    "Adénome hépatique chez la femme : taille justifiant la résection ?",
    ["> 5 cm persistant"],
    ["Contraception", "Saignement"],
    "Seuil",
    "Adénome : arrêt de la contraception œstroprogestative et perte de poids ; résection si plus de 5 cm persistant après 6 mois, chez l’homme, ou si muté bêta-caténine.",
    EASLB, saisie=unique("+> 5 cm persistant", "> 1 cm", "> 10 cm d’emblée", "> 2 cm")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("tfoie-t-bil1", "304-09", "etiologies", "Facteurs de risque du cholangiocarcinome", "multiple", 5,
    "Cholangiocarcinome : facteurs de risque ?",
    ["Cholangite sclérosante primitive", "Kystes du cholédoque", "Cirrhose", "Lithiase intrahépatique"],
    ["MICI", "Inflammation"],
    "Physiopathologie",
    "Les tumeurs biliaires naissent d’une inflammation chronique de l’épithélium biliaire : cholangite sclérosante primitive (souvent associée à une MICI), kystes du cholédoque, lithiase intrahépatique, distomatose, cirrhose, anomalie de la jonction biliopancréatique.",
    EASLB, saisie=multiple("+Cholangite sclérosante primitive", "+Kystes du cholédoque", "+Cirrhose", "+Lithiase intrahépatique", "Hépatite A guérie", "Ulcère duodénal")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("tfoie-c-epi1", "304-02", "sante-publique", "Tumeurs du foie en chiffres", "match", 3,
    "Tumeur du foie et donnée épidémiologique : appariez.",
    ["Appariement"],
    ["Foie", "Fréquence"],
    "Épidémiologie",
    "Hémangiome : tumeur bénigne la plus fréquente, plusieurs % de la population. Hyperplasie nodulaire focale : 2e tumeur bénigne, femme jeune. Métastases : tumeurs malignes les plus fréquentes du foie, colorectales en premier. Carcinome hépatocellulaire : sur cirrhose, incidence en hausse (maladie métabolique).",
    CDU, saisie=appariement(("Hémangiome", "Bénigne la plus fréquente"), ("Métastases", "Malignes les plus fréquentes"), ("Carcinome hépatocellulaire", "Incidence en hausse"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("tfoie-q2-ris1", "304-03", "etiologies", "Hépatopathies à risque de CHC", "multiple", 3,
    "Situations à risque de carcinome hépatocellulaire justifiant une surveillance ?",
    ["Cirrhose", "Hépatite B chronique sans cirrhose d’origine africaine", "Hémochromatose C282Y avec fibrose sévère", "Stéatohépatite avec fibrose avancée"],
    ["Foie", "Dépistage"],
    "Surveillance",
    "Principales situations à risque : cirrhose quelle qu’en soit la cause, hépatite B chronique même sans cirrhose (origine africaine/asiatique, antécédent familial ; le VHB s’intègre au génome, ce qui favorise directement la carcinogenèse), fibrose avancée. Surveillance : échographie tous les 6 mois faite par un opérateur entraîné, pour diagnostiquer des tumeurs accessibles à un traitement curatif.",
    EASL, saisie=multiple("+Cirrhose", "+Hépatite B chronique sans cirrhose d’origine africaine", "+Hémochromatose C282Y avec fibrose sévère", "+Stéatohépatite avec fibrose avancée", "Angiome hépatique", "Kyste biliaire simple")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("tfoie-u2-chc1", "304-05", "imagerie", "Nodule hépatique sur cirrhose", "truefalse", 3,
    "Nodule hépatique sur cirrhose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Foie", "Cirrhose"],
    "Critères non invasifs",
    "Nodule > 1 cm sur cirrhose : scanner ou IRM multiphasique. Diagnostic non invasif de CHC si hypervascularisation au temps artériel avec lavage au temps portal ou tardif (LI-RADS 5) : biopsie non nécessaire. L’IRM est l’examen le plus performant et aide à caractériser un nodule hépatique en cas de contre-indication au scanner. Bilan d’extension : scanner thoracique et abdomino-pelvien.",
    EASL, saisie=vrai_faux("V Lavage au temps portal | Lavage au temps artériel", "V Biopsie non nécessaire si critères typiques | Biopsie nécessaire si critères typiques", "V Hypervascularisation artérielle | Hypovascularisation artérielle")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("tfoie-z2-chc1", "304-07", "imagerie", "Diagnostic radiologique du CHC", "unique", 3,
    "CHC sur cirrhose sans biopsie : critère d’imagerie ?",
    ["Wash-in artériel et wash-out"],
    ["Foie", "Nodule"],
    "Imagerie",
    "Le diagnostic de CHC peut être radiologique sur cirrhose : nodule > 1 cm avec hypervascularisation artérielle (prise de contraste artérielle, wash-in) et lavage portal ou tardif (wash-out) au scanner ou à l’IRM. Signes : souvent asymptomatique, douleur de l’hypochondre droit, altération de l’état général, décompensation, hémorragie digestive.",
    EASL, saisie=unique("+Wash-in artériel et wash-out", "Hypodensité sans injection", "Calcifications centrales en mottes", "Kyste à paroi fine")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("tfoie-c3-prim1", "304-06", "etiologies", "Métastases hépatiques : primitifs", "multiple", 2,
    "Métastases hépatiques : cancers primitifs les plus fréquents ?",
    ["Colorectal", "Pancréas", "Tumeurs neuroendocrines"],
    ["Foie", "Métastase"],
    "Primitifs",
    "Métastases hépatiques : diagnostic évoqué en imagerie (scanner TAP) ; cancers primitifs : colorectal en premier, puis pancréas, estomac, sein, poumon, mélanome, tumeurs neuroendocrines ; recherche du primitif guidée par l’examen clinique, l’imagerie, les endoscopies ; biopsie si pas de primitif connu ou doute.",
    TNCD, saisie=multiple("+Colorectal", "+Pancréas", "+Tumeurs neuroendocrines", "Prostate localisée", "Thyroïde différenciée")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("tfoie-f3-dep1", "304-07", "sante-publique", "CHC : dépistage", "unique", 2,
    "Cirrhose : dépistage du carcinome hépatocellulaire ?",
    ["Échographie tous les 6 mois"],
    ["Foie", "Dépistage"],
    "Dépistage",
    "Carcinome hépatocellulaire : sur cirrhose dans 90 % des cas, souvent asymptomatique ; circonstances : dépistage échographique (idéal), décompensation d’une cirrhose stable, douleur, AEG, hémopéritoine ; dépistage : échographie hépatique tous les 6 mois chez le cirrhotique (± AFP) ; diagnostic non invasif sur cirrhose : wash-in artériel et wash-out portal (> 1 cm).",
    EASL, saisie=unique("+Échographie tous les 6 mois", "Scanner annuel", "IRM tous les 5 ans", "AFP seule tous les 2 ans sans imagerie")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("tfoie-j3-met1", "304-08", "imagerie", "Métastases hépatiques : scanner", "truefalse", 2,
    "Scanner des métastases hépatiques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Foie", "Scanner"],
    "Métastases",
    "Au scanner injecté au temps portal : nodules multiples hypodenses de tailles variables, parfois avec un rehaussement périphérique en couronne (aspect en cible) ; les métastases colorectales sont hypovasculaires ; celles de tumeurs neuroendocrines, de rein, de thyroïde ou de mélanome peuvent être hypervasculaires au temps artériel.",
    CDU, saisie=vrai_faux("V Métastases colorectales hypodenses au temps portal | Métastases colorectales hyperdenses au temps portal", "V Rehaussement périphérique en couronne possible | Rehaussement central en rayons de roue", "F Métastases de rein hypovasculaires en règle | Métastases de rein parfois hypervasculaires")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("tfoie-l3-chc1", "304-07", "signes", "Carcinome hépatocellulaire : présentation", "truefalse", 2,
    "Nodule hépatique sur cirrhose, dépistage et diagnostic : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Foie", "Cirrhose"],
    "CHC",
    "Le CHC survient surtout sur cirrhose : dépistage par échographie hépatique tous les 6 mois chez le cirrhotique ; souvent asymptomatique, sinon douleur de l’hypochondre droit, altération de l’état général, décompensation de cirrhose, thrombose portale tumorale ; le diagnostic peut être radiologique (non invasif) sur cirrhose : nodule > 1 cm avec hypervascularisation (prise de contraste) artérielle et lavage portal ou tardif ; biopsie hors cirrhose.",
    EASL, saisie=vrai_faux("V Diagnostic non invasif sur cirrhose | Biopsie requise sur cirrhose typique", "V Hypervascularisation artérielle puis lavage | Hypovascularisation artérielle", "F Dépistage échographique annuel | Dépistage échographique semestriel")))

# --- questions nouvelles v69 ---
C(Carte("v69-304-01", "304-04", "etiologies", "Nodule et contraception", "unique", 5,
    "Nodule du foie sous contraception œstroprogestative : quelle lésion craindre ?",
    ["Adénome"],
    ["Risque de saignement", "Arrêter les œstrogènes"],
    "Tumeur bénigne",
    "L’adénome hépatocellulaire, favorisé par les œstrogènes et l’obésité, peut saigner ou se transformer au-delà de 5 cm ; l’IRM le caractérise.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Adénome", "Métastase", "Kyste simple du foie", "Abcès")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-304-01", "304-01", "maladies", "Tumeurs du foie", "unique", 4,
    "Tumeur bénigne du foie la plus fréquente ?",
    ["Hémangiome"],
    ["Hyperéchogène", "Femme"],
    "Diagnostic",
    "5 % de la population ; pas de surveillance s’il est typique.",
    ("Collégiale des universitaires en hépato-gastro-entérologie · Référentiel, item 304", "https://www.cdu-hge.fr"), saisie=unique("+Hémangiome", "Adénome hépatocellulaire", "Cystadénome", "Angiomyolipome")))
C(Carte("v70-304-02", "304-01", "maladies", "Tumeurs du foie", "unique", 5,
    "Hyperplasie nodulaire focale : quel aspect en imagerie ?",
    ["Cicatrice centrale"],
    ["Artère nourricière", "Femme jeune"],
    "Diagnostic",
    "Rehaussement artériel intense et homogène, cicatrice centrale tardive.",
    ("Collégiale des universitaires en hépato-gastro-entérologie · Référentiel, item 304", "https://www.cdu-hge.fr"), saisie=unique("+Cicatrice centrale", "Couronne calcifiée", "Contenu liquidien pur", "Lavage portal")))
C(Carte("v70-304-03", "304-03", "etiologies", "Carcinome hépatocellulaire", "unique", 4,
    "CHC : quelle proportion survient sur cirrhose en France ?",
    ["Environ 90 %"],
    ["Dépistage semestriel", "Foie remanié"],
    "Fréquence",
    "Plus de 80 à 90 % des CHC naissent sur une cirrhose.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Environ 90 %", "Environ 10 %", "Environ 30 %", "Moins de 1 %")))
C(Carte("v70-304-04", "304-04", "imagerie", "Nodule hépatique", "unique", 4,
    "Nodule du foie de moins de 1 cm chez un cirrhotique : que faire ?",
    ["Échographie à 3 mois"],
    ["Trop petit pour caractériser", "Contrôle rapproché"],
    "Imagerie",
    "Nodule < 1 cm : contrôle tous les 3 à 4 mois ; ≥ 1 cm : imagerie dynamique.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Échographie à 3 mois", "Chimioembolisation", "Biopsie immédiate", "Aucun suivi")))
C(Carte("v70-304-05", "304-04", "imagerie", "Nodule hépatique", "unique", 5,
    "Hémangiome typique en IRM : quel signal T2 ?",
    ["Hypersignal intense"],
    ["Liquidien", "Remplissage en mottes"],
    "Imagerie",
    "Hypersignal T2 franc et remplissage centripète en mottes périphériques.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Hypersignal intense", "Absence de signal", "Hyposignal en anneau", "Isosignal strict")))
C(Carte("v70-304-06", "304-04", "biologie", "Nodule hépatique", "unique", 5,
    "Alpha-fœtoprotéine : au-dessus de quel taux évoque-t-elle fortement un CHC ?",
    ["400 ng/mL"],
    ["Cirrhotique", "Imagerie nécessaire"],
    "Seuil",
    "Un taux > 400 ng/mL sur nodule est très évocateur, mais l’imagerie prime.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+400 ng/mL", "100 ng/mL", "25 ng/mL", "50 ng/mL")))
C(Carte("v70-304-07", "304-04", "prises-en-charge", "Nodule hépatique", "unique", 5,
    "Biopsie d’un nodule du foie : que risque-t-on en plus du saignement ?",
    ["Ensemencement du trajet"],
    ["Environ 2 %", "Cellules tumorales"],
    "Prise en charge",
    "Risque d’essaimage tumoral ≈ 2 %, hémorragie ≈ 0,5 %.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Ensemencement du trajet", "Cirrhose secondaire", "Allergie au formol", "Thrombose cave")))
C(Carte("v70-304-08", "304-06", "maladies", "Métastases hépatiques", "unique", 4,
    "Tumeur maligne du foie la plus fréquente en France ?",
    ["Métastase"],
    ["Colorectal, pancréas", "Foie sain"],
    "Diagnostic",
    "Les métastases sont bien plus fréquentes que le CHC.",
    ("TNCD · Thésaurus national de cancérologie digestive, CHC et cancers des voies biliaires", "https://www.snfge.org/tncd"), saisie=unique("+Métastase", "Cholangiocarcinome", "Angiosarcome", "Hépatoblastome")))
C(Carte("v70-304-09", "304-07", "signes", "Carcinome hépatocellulaire", "unique", 5,
    "CHC : quelle veine envahit-il volontiers ?",
    ["Veine porte"],
    ["Thrombus rehaussé", "Pronostic"],
    "Anatomie",
    "L’invasion portale contre-indique la résection et la greffe dans la plupart des cas.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Veine porte", "Veine azygos", "Veine splénique seule", "Veine jugulaire")))
C(Carte("v70-304-10", "304-07", "signes", "Carcinome hépatocellulaire", "unique", 5,
    "CHC : quel syndrome paranéoplasique donne un malaise à jeun ?",
    ["Hypoglycémie"],
    ["IGF-2", "Grosse tumeur"],
    "Sémiologie",
    "Consommation de glucose ou IGF-2 ; aussi polyglobulie et hypercalcémie.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Hypoglycémie", "Hypokaliémie", "Hyponatrémie", "Thyrotoxicose")))
C(Carte("v70-304-11", "304-07", "complications", "Carcinome hépatocellulaire", "unique", 4,
    "Cirrhotique : douleur brutale et choc, CHC connu : quelle complication ?",
    ["Rupture tumorale"],
    ["Hémopéritoine", "Embolisation"],
    "Repère",
    "La rupture d’un CHC sous-capsulaire se traite par embolisation.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Rupture tumorale", "Infarctus rénal", "Dissection aortique", "Volvulus")))
C(Carte("v70-304-12", "304-07", "medicaments", "Carcinome hépatocellulaire", "unique", 5,
    "Greffe pour CHC : critères de Milan pour un nodule unique ?",
    ["5 cm au plus"],
    ["Ou trois de 3 cm", "Pas d’invasion"],
    "Seuil",
    "Un nodule ≤ 5 cm ou 2-3 nodules ≤ 3 cm, sans invasion vasculaire.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+5 cm au plus", "1 cm au plus", "10 cm au plus", "15 cm au plus")))
C(Carte("v70-304-13", "304-07", "medicaments", "Carcinome hépatocellulaire", "unique", 5,
    "CHC avancé, Child A, invasion portale : quel traitement systémique ?",
    ["Atézolizumab et bévacizumab"],
    ["Immunothérapie", "Gastroscopie avant"],
    "Repère",
    "Association de première ligne ; dépister et traiter les varices avant.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Atézolizumab et bévacizumab", "Gemcitabine et cisplatine", "Tamoxifène", "Rituximab")))
C(Carte("v70-304-14", "304-09", "etiologies", "Tumeurs biliaires", "unique", 5,
    "Quel parasite asiatique favorise le cholangiocarcinome ?",
    ["Douve du foie"],
    ["Poisson cru", "Clonorchis"],
    "Microbiologie",
    "Clonorchis et Opisthorchis, par consommation de poisson d’eau douce cru.",
    ("TNCD · Thésaurus national de cancérologie digestive, CHC et cancers des voies biliaires", "https://www.snfge.org/tncd"), saisie=unique("+Douve du foie", "Ténia du porc", "Ankylostome", "Filaire")))
C(Carte("v70-304-15", "304-10", "signes", "Tumeurs biliaires", "unique", 5,
    "Tumeur de Klatskin : où siège-t-elle ?",
    ["Convergence des canaux hépatiques"],
    ["Hile", "Vésicule vide"],
    "Anatomie",
    "Cholangiocarcinome du hile : voies intra-hépatiques dilatées, vésicule plate.",
    ("Collégiale des universitaires en hépato-gastro-entérologie · Référentiel, item 304", "https://www.cdu-hge.fr"), saisie=unique("+Convergence des canaux hépatiques", "Bas cholédoque", "Vésicule biliaire", "Ampoule de Vater")))
C(Carte("v70-304-16", "304-10", "signes", "Tumeurs biliaires", "unique", 5,
    "Cancer de la vésicule : quel facteur de risque principal ?",
    ["Calculs biliaires"],
    ["Femme âgée", "Paroi calcifiée"],
    "Sémiologie",
    "Présent dans plus de 80 % des cas ; polype > 1 cm : cholécystectomie.",
    ("Collégiale des universitaires en hépato-gastro-entérologie · Référentiel, item 304", "https://www.cdu-hge.fr"), saisie=unique("+Calculs biliaires", "Ulcère duodénal", "Diverticulose", "Appendicectomie")))
C(Carte("v70-304-17", "304-10", "imagerie", "Tumeurs biliaires", "unique", 5,
    "Ictère tumoral : quel examen précise le niveau de l’obstacle ?",
    ["Bili-IRM"],
    ["Arbre biliaire", "Avant tout drainage"],
    "Exploration",
    "La bili-IRM se fait avant la pose de prothèse, qui gêne l’interprétation.",
    ("Collégiale des universitaires en hépato-gastro-entérologie · Référentiel, item 304", "https://www.cdu-hge.fr"), saisie=unique("+Bili-IRM", "Radiographie abdominale", "Scintigraphie osseuse", "Coloscopie")))
C(Carte("v70-304-18", "304-10", "biologie", "Tumeurs biliaires", "unique", 5,
    "Cholangiocarcinome : quel marqueur peut s’élever ?",
    ["CA 19-9"],
    ["Non spécifique", "Cholestase"],
    "Biologie",
    "Le CA 19-9 s’élève aussi en cas de simple cholestase.",
    ("Collégiale des universitaires en hépato-gastro-entérologie · Référentiel, item 304", "https://www.cdu-hge.fr"), saisie=unique("+CA 19-9", "Calcitonine", "PSA", "Chromogranine")))
C(Carte("v70-304-19", "304-11", "medicaments", "Tumeurs du foie", "unique", 5,
    "Adénome hépatique chez l’homme : quelle conduite ?",
    ["Résection systématique"],
    ["Risque de transformation", "Toute taille"],
    "Traitement",
    "Chez l’homme, le risque de transformation impose la résection quelle que soit la taille.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Résection systématique", "Simple surveillance à 5 ans", "Arrêt du tabac seul", "Embolisation annuelle")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-304-20", "304-07", "medicaments", "Carcinome hépatocellulaire", "unique", 6,
    "CHC de 2 cm sur cirrhose non opérable : quel traitement local curatif ?",
    ["Ablation percutanée"],
    ["Radiofréquence, micro-ondes", "Jusqu’à 3 cm"],
    "Repère",
    "La transplantation traite aussi le foie cirrhotique.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Ablation percutanée", "Chimiothérapie IV", "Surveillance simple", "Drain biliaire")))
C(Carte("v70-304-21", "304-07", "medicaments", "Carcinome hépatocellulaire", "unique", 7,
    "CHC multinodulaire sans invasion portale, Child A : quel traitement intra-artériel ?",
    ["Chimioembolisation"],
    ["Artère hépatique", "Palliatif"],
    "Repère",
    "Le CHC est nourri par l’artère, le foie sain par la porte.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Chimioembolisation", "Thrombolyse", "Ligature de varices", "Fibrinolyse")))
C(Carte("v70-304-22", "304-10", "etiologies", "Cholangiocarcinome", "unique", 6,
    "Quelle maladie inflammatoire des voies biliaires finit parfois en cancer biliaire ?",
    ["Cholangite sclérosante"],
    ["Rectocolite associée", "Sténoses multiples"],
    "Étiologie",
    "Risque de 10 à 15 % sur la vie.",
    ("Collégiale des universitaires en hépato-gastro-entérologie · Référentiel, item 304", "https://www.cdu-hge.fr"), saisie=unique("+Cholangite sclérosante", "Lithiase vésiculaire simple", "Gilbert", "Hépatite A")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-304-23", "304-03", "etiologies", "Carcinome hépatocellulaire", "unique", 7,
    "CHC sur foie d’Afrique subsaharienne : quelle toxine alimentaire favorise ?",
    ["Aflatoxine B1"],
    ["Arachides moisies", "Synergie avec le virus B"],
    "Nutrition",
    "Elle provoque une mutation typique de TP53.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Aflatoxine B1", "Toxine botulique", "Amanitine", "Histamine")))
C(Carte("v70-304-24", "304-03", "sante-publique", "Carcinome hépatocellulaire", "unique", 7,
    "Cirrhose virale C non guérie : quel risque annuel de CHC ?",
    ["3 à 5 %"],
    ["Dépistage rentable", "Fibrose F4"],
    "Proportion",
    "L’incidence est plus faible après guérison du virus.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+3 à 5 %", "12 à 15 %", "20 à 30 %", "50 %")))
C(Carte("v70-304-25", "304-04", "scores", "Carcinome hépatocellulaire", "unique", 7,
    "CHC : quel score intègre foie, tumeur et état général ?",
    ["BCLC"],
    ["Stades 0 à D", "Barcelone"],
    "Évaluation",
    "Il relie chaque stade à un traitement de référence.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+BCLC", "Forrest", "Rockall", "Alvarado")))
C(Carte("v70-304-26", "304-11", "medicaments", "Tumeurs du foie", "unique", 7,
    "CHC avancé avec thrombose porte : quelle association en première ligne ?",
    ["Atézolizumab-bévacizumab"],
    ["Fonction hépatique correcte", "Varices à traiter avant"],
    "Traitement",
    "Durvalumab-trémélimumab est une option.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Atézolizumab-bévacizumab", "Lénalidomide-dexaméthasone", "Tamoxifène-goséréline", "Cétuximab-irinotécan")))
C(Carte("v70-304-27", "304-11", "prises-en-charge", "Tumeurs du foie", "unique", 6,
    "Hyperplasie nodulaire focale certaine : quelle conduite ?",
    ["Aucune surveillance"],
    ["Bénigne", "Contraception autorisée"],
    "Prise en charge",
    "L’IRM avec prise de contraste typique suffit.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Aucune surveillance", "Arrêt de tout sport", "Embolisation", "Chimiothérapie")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-304-28", "304-02", "sante-publique", "Tumeurs du foie", "unique", 6,
    "Adénome hépatocellulaire : quel terrain ?",
    ["Femme sous œstroprogestatif"],
    ["Aussi stéroïdes anabolisants", "Risque hémorragique"],
    "Risque",
    "Arrêt de la pilule et IRM ; chirurgie si plus de 5 cm.",
    ("Collégiale des universitaires en hépato-gastro-entérologie · Référentiel, item 304", "https://www.cdu-hge.fr"), saisie=unique("+Femme sous œstroprogestatif", "Homme cirrhotique", "Enfant né prématuré", "Homme alcoolique")))
C(Carte("v70-304-29", "304-06", "imagerie", "Métastases hépatiques", "unique", 8,
    "Métastases hépatiques calcifiées : quel primitif évoquer ?",
    ["Côlon"],
    ["Type mucineux", "Scanner sans injection"],
    "Imagerie",
    "Les métastases neuroendocrines sont, elles, hypervasculaires.",
    ("TNCD · Thésaurus national de cancérologie digestive, CHC et cancers des voies biliaires", "https://www.snfge.org/tncd"), saisie=unique("+Côlon", "Poumon", "Œsophage", "Pancréas")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-304-30", "304-04", "imagerie", "Cancer du foie", "unique", 7,
    "CHC sur cirrhose : que devient le nodule au temps portal ou tardif ?",
    ["Lavage (wash-out)"],
    ["Après une prise artérielle", "Nodule ≥ 1 cm"],
    "Imagerie",
    "Critères LI-RADS 5.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Lavage (wash-out)", "Remplissage centripète", "Cicatrice rehaussée", "Rehaussement identique au foie")))
C(Carte("v70-304-31", "304-04", "imagerie", "Nodule du foie", "unique", 7,
    "Hyperplasie nodulaire focale : quelle image centrale est typique ?",
    ["Cicatrice stellaire"],
    ["Femme jeune", "Hypersignal T2 tardif"],
    "Imagerie",
    "Abstention, contraception possible.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Cicatrice stellaire", "Niveau liquide", "Calcification en popcorn", "Bulle gazeuse")))
C(Carte("v70-304-32", "304-10", "signes", "Tumeurs biliaires", "unique", 7,
    "Cancer de la tête du pancréas : quel organe se dilate avec la voie biliaire ?",
    ["Canal de Wirsung"],
    ["Signe des deux canaux", "Scanner"],
    "Anatomie",
    "Double canal : pensez aussi à l’ampullome.",
    ("Collégiale des universitaires en hépato-gastro-entérologie · Référentiel, item 304", "https://www.cdu-hge.fr"), saisie=unique("+Canal de Wirsung", "Veine cave", "Uretère droit", "Canal thoracique")))
C(Carte("v70-304-33", "304-10", "signes", "Tumeurs biliaires", "unique", 7,
    "Ampullome : quelles anomalies fluctuent ?",
    ["Ictère et anémie"],
    ["Nécrose de la tumeur", "Méléna possible"],
    "Sémiologie",
    "Duodénoscopie avec biopsies.",
    ("Collégiale des universitaires en hépato-gastro-entérologie · Référentiel, item 304", "https://www.cdu-hge.fr"), saisie=unique("+Ictère et anémie", "Fièvre et rash", "Diarrhée et goitre", "Toux et dyspnée")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-304-34", "304-01", "maladies", "Tumeurs du foie", "unique", 7,
    "Cancer des voies biliaires intrahépatiques : quel nom ?",
    ["Cholangiocarcinome"],
    ["Sténose hilaire", "Capsule rétractée"],
    "Diagnostic",
    "Deuxième cancer primitif du foie.",
    ("Collégiale des universitaires en hépato-gastro-entérologie · Référentiel, item 304", "https://www.cdu-hge.fr"), saisie=unique("+Cholangiocarcinome", "Hépatocarcinome", "Insulinome", "Adénome")))
C(Carte("v70-304-35", "304-03", "etiologies", "Carcinome hépatocellulaire", "unique", 7,
    "Diabétique obèse sans cirrhose : quelle maladie du foie expose au CHC ?",
    ["Stéatohépatite métabolique"],
    ["MASH", "Fibrose avancée surtout"],
    "Étiologie",
    "Cause croissante.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Stéatohépatite métabolique", "Hépatite A guérie", "Hyperplasie nodulaire", "Maladie de Gilbert")))
C(Carte("v70-304-36", "304-03", "sante-publique", "Carcinome hépatocellulaire", "unique", 7,
    "Prévention du CHC : quel vaccin ?",
    ["Hépatite B"],
    ["Premier « vaccin anticancer »", "Nourrissons"],
    "Vaccination",
    "Baisse du CHC de l’enfant à Taïwan.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Hépatite B", "Hépatite A", "Pneumocoque", "Zona")))
C(Carte("v70-304-37", "304-05", "imagerie", "Tumeur du foie", "unique", 7,
    "Prise de contraste en mottes périphériques puis remplissage : quelle lésion ?",
    ["Angiome"],
    ["Hypersignal T2 franc", "Bénin, fréquent"],
    "Imagerie",
    "Aucune surveillance si typique.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Angiome", "Adénome", "CHC", "Métastase")))
C(Carte("v70-304-38", "304-05", "imagerie", "Tumeur du foie", "unique", 7,
    "Cicatrice centrale stellaire à l’IRM du foie : quelle lésion ?",
    ["HNF"],
    ["Femme jeune", "Rehaussement artériel homogène"],
    "Imagerie",
    "Hyperplasie nodulaire focale, sans traitement.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+HNF", "Angiome", "Abcès", "Kyste simple")))
C(Carte("v70-304-39", "304-05", "medicaments", "Tumeur du foie", "unique", 7,
    "Adénome hépatique : quel traitement arrêter ?",
    ["Contraception œstroprogestative"],
    ["Risque hémorragique au-delà de 5 cm", "IRM diagnostique"],
    "Repère",
    "Peut régresser à l’arrêt.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Contraception œstroprogestative", "Lévothyroxine", "Paracétamol", "Vaccin")))
C(Carte("v70-304-40", "304-06", "imagerie", "Métastases hépatiques", "unique", 7,
    "Métastase d’un cancer du côlon : quel aspect au scanner injecté ?",
    ["Hypodense, prise en cible"],
    ["Temps portal", "Souvent multiple"],
    "Imagerie",
    "Tumeur neuroendocrine : hypervascularisée.",
    ("TNCD · Thésaurus national de cancérologie digestive, CHC et cancers des voies biliaires", "https://www.snfge.org/tncd"), saisie=unique("+Hypodense, prise en cible", "Hyperdense spontanée", "Remplissage en mottes", "Graisseuse")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-304-41", "304-02", "etiologies", "Tumeurs du foie", "unique", 7,
    "Cicatrice centrale étoilée à l’IRM, femme jeune : quelle tumeur ?",
    ["Hyperplasie nodulaire focale"],
    ["Bénigne", "Rehaussement artériel homogène"],
    "Étiologie",
    "Abstention, pilule possible.",
    ("Collégiale des universitaires en hépato-gastro-entérologie · Référentiel, item 304", "https://www.cdu-hge.fr"), saisie=unique("+Hyperplasie nodulaire focale", "Adénome", "CHC", "Métastase")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-304-42", "304-04", "biologie", "Nodule du foie", "unique", 7,
    "Tumeur du foie chez un adulte jeune, foie sain, AFP normale : quelle forme évoquer ?",
    ["Carcinome fibrolamellaire"],
    ["Avant 40 ans", "Cicatrice centrale calcifiée"],
    "Biologie",
    "La résection en est le traitement.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Carcinome fibrolamellaire", "Métastase colique", "Cholangiocarcinome du hile", "Angiosarcome")))
C(Carte("v70-304-43", "304-07", "complications", "Carcinome hépatocellulaire", "unique", 7,
    "CHC : quel premier site de métastase à distance ?",
    ["Poumons"],
    ["Voie veineuse sus-hépatique", "Scanner thoracique au bilan"],
    "Complication",
    "L’os vient ensuite.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Poumons", "Cerveau", "Rate", "Peau")))
C(Carte("v71-304-01", "304-03", "mecanismes", "ADN du virus B", "unique", 6,
    "Que fait l’ADN du virus B dans le noyau de l’hépatocyte ?",
    ["Intégration du génome viral"],
    ["Cancer sans cirrhose", "ADN et non ARN"],
    "Mécanisme",
    "Le virus C, à ARN, ne possède pas ce mécanisme.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Intégration du génome viral", "Blocage de la mitose", "Perte du noyau", "Dépôt de cuivre")))
C(Carte("v71-304-02", "304-03", "maladies", "Adénome à retirer", "unique", 7,
    "Quel adénome du foie retire-t-on même petit ?",
    ["Muté bêta-caténine"],
    ["Risque de cancer", "Homme surtout"],
    "Sous-type",
    "Chez l’homme, tout adénome se discute chirurgicalement.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Muté bêta-caténine", "Inflammatoire", "Muté HNF1A", "Muté sonic hedgehog")))
C(Carte("v71-304-03", "304-03", "mecanismes", "Arachides moisies", "unique", 4,
    "Arachides et maïs moisis : quel poison favorise le cancer du foie ?",
    ["Aflatoxine B1"],
    ["Aspergillus flavus", "Synergie avec le VHB"],
    "Substance",
    "Elle mute p53 au codon 249.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Aflatoxine B1", "Solanine", "Histamine", "Ergotamine")))
C(Carte("v71-304-04", "304-03", "sante-publique", "Protection dès la naissance", "unique", 2,
    "Quel vaccin a fait reculer le cancer du foie à Taïwan ?",
    ["Vaccin contre l’hépatite B"],
    ["Donné dès la naissance", "Trois doses"],
    "Vaccin",
    "C’est le premier vaccin à avoir réduit un cancer.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Vaccin contre l’hépatite B", "Vaccin contre l’hépatite A", "Vaccin contre le papillomavirus", "Vaccin contre la rougeole")))
C(Carte("v71-304-05", "304-04", "imagerie", "Trois temps d’injection", "unique", 2,
    "Image hépatique vue par l’échographiste : comment la caractériser ?",
    ["Imagerie en coupe injectée"],
    ["IRM de préférence", "Trois temps vasculaires"],
    "Examen",
    "L’IRM est l’examen le plus performant.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Imagerie en coupe injectée", "Radiographie d’abdomen", "Scintigraphie osseuse", "Coelioscopie d’emblée")))
C(Carte("v71-304-06", "304-04", "scores", "La question de départ", "unique", 2,
    "Tumeur hépatique : quelle question sur le reste de l’organe change tout ?",
    ["Foie sain ou cirrhotique"],
    ["Probabilité du CHC", "Signes d’HTP"],
    "Question",
    "La cirrhose fait craindre un carcinome d’emblée.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Foie sain ou cirrhotique", "Foie droit ou gauche", "Foie gras ou maigre", "Foie mobile ou fixe")))
C(Carte("v71-304-07", "304-04", "maladies", "Surveillance semestrielle", "unique", 1,
    "Échographie semestrielle d’un cirrhotique, nouvelle lésion de 2 cm : que craindre ?",
    ["Carcinome hépatocellulaire"],
    ["AFP", "Lavage tardif"],
    "Diagnostic",
    "Toute lésion nouvelle est suspecte dans ce contexte.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Carcinome hépatocellulaire", "Kyste biliaire", "Angiome", "Hyperplasie nodulaire focale")))
C(Carte("v71-304-08", "304-04", "imagerie", "Blanc puis noir", "unique", 3,
    "Lésion d’un cirrhotique : quel profil en trois temps dispense de biopsie ?",
    ["Hypervascularisation artérielle puis lavage"],
    ["Plus de 1 cm", "Critères non invasifs"],
    "Profil",
    "Ces critères ne valent que sur un foie de cirrhose.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Hypervascularisation artérielle puis lavage", "Remplissage centripète en mottes", "Absence de prise de contraste", "Couronne périphérique persistante")))
C(Carte("v71-304-09", "304-04", "maladies", "Souvent sans gravité", "unique", 1,
    "Femme de 35 ans en bonne santé, nodule hépatique découvert par hasard : quelle nature ?",
    ["Lésion bénigne"],
    ["Hémangiome le plus souvent", "IRM de caractérisation"],
    "Nature",
    "L’hémangiome touche environ un adulte sur vingt.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Lésion bénigne", "Métastase inconnue", "Carcinome débutant", "Abcès chronique")))
C(Carte("v71-304-10", "304-04", "medicaments", "La pilule et le nodule", "unique", 3,
    "Quelle tumeur bénigne du foie les œstrogènes font-ils grossir ?",
    ["Adénome"],
    ["Risque hémorragique", "Arrêt de la pilule"],
    "Tumeur",
    "Au-delà de 5 cm, la chirurgie est discutée.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Adénome", "Angiome caverneux géant", "Kyste simple", "Lipome")))
C(Carte("v71-304-11", "304-04", "prises-en-charge", "Trop petit pour trancher", "unique", 4,
    "Cirrhose, lésion de 7 mm à l’échographie : quelle suite ?",
    ["Échographie à 3 mois"],
    ["Taille sous le centimètre", "Caractérisation impossible"],
    "Suite",
    "Une croissance impose une imagerie injectée.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Échographie à 3 mois", "Biopsie sans délai", "Résection chirurgicale", "Contrôle à 2 ans")))
C(Carte("v71-304-12", "304-04", "imagerie", "Très blanc sur l’IRM", "unique", 4,
    "Angiome du foie : quel aspect en pondération T2 ?",
    ["Hypersignal intense"],
    ["Comparable à celui du liquide", "Remplissage centripète"],
    "Aspect",
    "Il ressemble au signal du liquide cérébrospinal.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Hypersignal intense", "Hyposignal franc", "Vide de signal", "Signal graisseux")))
C(Carte("v71-304-13", "304-04", "seuils", "Un marqueur imparfait", "unique", 4,
    "Cirrhotique avec nodule : quel taux d’AFP rend le carcinome très probable ?",
    ["400 ng/mL"],
    ["Normale dans un tiers des cas", "Aussi élevée dans l’hépatite"],
    "Taux",
    "Un taux normal n’écarte pas la tumeur.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+400 ng/mL", "10 ng/mL", "25 ng/mL", "4 ng/mL")))
C(Carte("v71-304-14", "304-04", "complications", "Une aiguille qui sème", "unique", 4,
    "Ponction d’un CHC à travers la peau : quelle complication tumorale ?",
    ["Ensemencement du trajet"],
    ["Rare, 1 à 3 %", "Nodule pariétal"],
    "Complication",
    "La ponction passe par du foie non tumoral pour la limiter.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Ensemencement du trajet", "Thrombose porte immédiate", "Métastase osseuse", "Fistule cutanée biliaire")))
C(Carte("v71-304-15", "304-04", "scores", "Barcelone a donné son nom", "unique", 3,
    "Quel système guide le traitement d’un CHC, de la résection aux soins de support ?",
    ["BCLC"],
    ["Cinq stades", "État général inclus"],
    "Système",
    "Il va du stade 0 au stade D.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+BCLC", "TNM seul", "Child-Pugh", "MELD")))
C(Carte("v71-304-16", "304-04", "imagerie", "La tache s’efface", "unique", 4,
    "Quel phénomène complète l’hypervascularisation d’un CHC ?",
    ["Lavage (wash-out)"],
    ["Après rehaussement artériel", "Critère de CHC"],
    "Nom",
    "Il s’associe à la prise de contraste artérielle.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Lavage (wash-out)", "Remplissage centripète", "Prise en cocarde", "Effet de masse")))
C(Carte("v71-304-17", "304-04", "imagerie", "Une étoile au milieu", "unique", 4,
    "IRM d’une lésion homogène du foie d’une femme jeune : quel détail central ?",
    ["Cicatrice stellaire"],
    ["Hyperplasie nodulaire focale", "Pas de traitement"],
    "Détail",
    "Elle prend le contraste tardivement.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Cicatrice stellaire", "Calcification en pop-corn", "Niveau liquide", "Bulle d’air")))
C(Carte("v71-304-18", "304-04", "maladies", "Le CHC des jeunes", "unique", 5,
    "Quel cancer primitif du foie touche les 20-30 ans sans cirrhose ni AFP élevée ?",
    ["Carcinome fibrolamellaire"],
    ["Calcifications centrales", "Résection"],
    "Cancer",
    "La chirurgie donne les meilleurs résultats.",
    ("EASL · Clinical practice guidelines, hepatocellular carcinoma, J Hepatol 2018", "https://doi.org/10.1016/j.jhep.2018.03.019"), saisie=unique("+Carcinome fibrolamellaire", "Hépatoblastome", "Angiosarcome", "Cholangiocarcinome hilaire")))
C(Carte("v71-304-19", "304-06", "biologie", "Quel cancer se cache ?", "unique", 2,
    "Foie truffé de lésions, examens négatifs ailleurs : comment identifier le cancer ?",
    ["Biopsie hépatique"],
    ["Immunohistochimie", "Hémostase vérifiée"],
    "Examen",
    "L’immunohistochimie oriente vers le primitif.",
    ("TNCD · Thésaurus national de cancérologie digestive, CHC et cancers des voies biliaires", "https://www.snfge.org/tncd"), saisie=unique("+Biopsie hépatique", "Dosage de tous les marqueurs", "Nouvelle échographie", "Coloscopie répétée")))
C(Carte("v71-304-20", "304-06", "maladies", "Rarement né sur place", "unique", 1,
    "Cancer trouvé dans un foie sain : quelle origine est la plus probable ?",
    ["Métastase"],
    ["Colorectal en tête", "Lésions multiples"],
    "Nature",
    "Le cancer colorectal est la première source.",
    ("TNCD · Thésaurus national de cancérologie digestive, CHC et cancers des voies biliaires", "https://www.snfge.org/tncd"), saisie=unique("+Métastase", "Carcinome hépatocellulaire", "Cholangiocarcinome", "Angiosarcome")))
C(Carte("v71-304-21", "304-06", "imagerie", "Des points de calcaire", "unique", 4,
    "Lésions secondaires du foie avec calcifications : quel tube digestif explorer ?",
    ["Côlon"],
    ["Adénocarcinome mucineux", "Coloscopie"],
    "Primitif",
    "Les formes mucineuses se calcifient volontiers.",
    ("TNCD · Thésaurus national de cancérologie digestive, CHC et cancers des voies biliaires", "https://www.snfge.org/tncd"), saisie=unique("+Côlon", "Œsophage", "Voies biliaires", "Pharynx")))
C(Carte("v71-304-22", "304-06", "imagerie", "Une cible au scanner", "unique", 3,
    "Lésion secondaire d’origine colique, temps portal : quel aspect ?",
    ["Hypodense, prise en cible"],
    ["Rehaussement périphérique", "Centre nécrosé"],
    "Aspect",
    "Le centre nécrosé ne prend pas le contraste.",
    ("TNCD · Thésaurus national de cancérologie digestive, CHC et cancers des voies biliaires", "https://www.snfge.org/tncd"), saisie=unique("+Hypodense, prise en cible", "Hyperdense, homogène et persistante", "Remplissage en mottes centripète", "Densité graisseuse pure")))
