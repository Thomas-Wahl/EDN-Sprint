"""Item 225 · Artériopathie des membres inférieurs, anévrismes, ischémie intestinale."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CEMV = ("Collège des enseignants de médecine vasculaire et de chirurgie vasculaire · Référentiel, item 225", "https://www.vasculaire.com")
ESC = ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095")
ESVS = ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002")
HAS = ("HAS · Dépistage et prévention des anévrismes de l’aorte abdominale, 2012", "https://www.has-sante.fr")
SFNGE = ("SNFGE · Ischémie mésentérique, Thésaurus et référentiel d’hépato-gastroentérologie", "https://www.snfge.org")

LOT = Lot(items=[225], theme={225: "cardio"}, icone={225: "heart"}, etiquette={225: "Artériopathie et anévrismes"})
C = LOT.cartes.append

C(Carte("artm-ips", "225-01", "seuils", "Index de pression systolique", "match", 1,
    "Associe chaque valeur d’IPS à son interprétation.",
    ["< 0,90 : AOMI ; 0,90-1,40 : normal ; > 1,40 : artères incompressibles"],
    ["Cheville sur bras", "Diabète"],
    "IPS",
    "L’index de pression systolique (pression à la cheville divisée par la pression humérale) définit l’AOMI quand il est inférieur à 0,90. Entre 0,90 et 1,40 : normal. Au-dessus de 1,40 : artères incompressibles (médiacalcose du diabétique ou de l’insuffisant rénal) ; mesurer alors la pression à l’orteil. Un IPS inférieur à 0,50 traduit une atteinte sévère.",
    ESC, saisie=appariement(("IPS à 0,70", "Artériopathie oblitérante"), ("IPS à 1,10", "Normal"), ("IPS à 1,60", "Artères incompressibles"))))
C(Carte("artm-def", "225-01", "maladies", "Définition de l’AOMI", "truefalse", 1,
    "AOMI : vrai ou faux ?",
    ["IPS < 0,90, souvent asymptomatique, fréquente après 60 ans"],
    ["Athérome", "Marqueur de risque"],
    "Définition",
    "L’AOMI est l’obstruction partielle ou totale des artères des membres inférieurs, définie par un IPS inférieur à 0,90 ; elle touche environ 10 à 20 % des plus de 60 ans, majoritairement sans symptôme. Elle est un marqueur de maladie athéromateuse diffuse et de haut risque cardiovasculaire, même asymptomatique.",
    ESC, saisie=vrai_faux("V Elle est définie par un IPS inférieur à 0,90 | Elle est définie par un IPS inférieur à 0,50", "V Elle est souvent asymptomatique | Elle est habituellement symptomatique", "F Elle n’a de valeur que si elle est symptomatique | Elle a une valeur pronostique même asymptomatique", "V Elle signe un risque cardiovasculaire élevé | Elle signe un risque cardiovasculaire faible")))
C(Carte("artm-fdr", "225-02", "etiologies", "Facteurs de risque de l’AOMI", "multi", 1,
    "Facteurs de risque principaux de l’AOMI ?",
    ["Tabac, diabète, âge, HTA, dyslipidémie, insuffisance rénale"],
    ["Athérome", "Tabac au premier plan"],
    "Risque",
    "L’AOMI est d’origine athéromateuse dans l’immense majorité des cas. Le tabac est le facteur de risque le plus puissant, suivi du diabète (atteinte distale, médiacalcose), de l’âge, du sexe masculin, de l’HTA, des dyslipidémies et de l’insuffisance rénale chronique. Causes rares chez le sujet jeune : maladie de Buerger, artère poplitée piégée, endofibrose iliaque du cycliste, Takayasu.",
    CEMV, saisie=multiple("+Tabagisme", "+Diabète", "+Âge", "Hypothyroïdie fruste", "Hypothyroïdie", "Consommation de café")))
C(Carte("artm-buerger", "225-02", "etiologies", "Maladie de Buerger", "single", 3,
    "Homme jeune, gros fumeur, ischémie distale des orteils : diagnostic ?",
    ["Maladie de Buerger"],
    ["Thromboangéite oblitérante", "Arrêt du tabac"],
    "Jeune fumeur",
    "La thromboangéite oblitérante (maladie de Buerger) atteint l’homme jeune fumeur (tabac ou cannabis) : ischémie distale des quatre membres, phlébites superficielles, phénomène de Raynaud. L’arrêt total du tabac est le seul traitement efficace.",
    CEMV, saisie=unique("+Maladie de Buerger", "Athérome", "Artère poplitée piégée", "Maladie de Takayasu")))
C(Carte("artm-fontaine", "225-03", "scores", "Classification de Leriche et Fontaine", "match", 1,
    "Associe chaque stade de Leriche et Fontaine à sa clinique.",
    ["I : asymptomatique ; II : claudication ; III : douleur de décubitus ; IV : troubles trophiques"],
    ["Ischémie permanente", "Périmètre de marche"],
    "Stade",
    "Stade I : asymptomatique (abolition de pouls, IPS bas). Stade II : claudication intermittente d’effort (IIa au-delà de 200 m, IIb en dessous). Stade III : douleurs de décubitus, soulagées jambes pendantes. Stade IV : troubles trophiques (ulcère, gangrène). Les stades III et IV, avec pressions basses, définissent l’ischémie chronique menaçant le membre.",
    CEMV, saisie=appariement(("Stade I", "Asymptomatique"), ("Stade II", "Claudication intermittente"), ("Stade III", "Douleurs de décubitus"), ("Stade IV", "Ulcère ou gangrène"))))
C(Carte("artm-claudication", "225-03", "signes", "Claudication artérielle", "multi", 1,
    "Caractéristiques d’une claudication intermittente artérielle ?",
    ["Crampe du mollet à la marche, cède en quelques minutes à l’arrêt"],
    ["Distance", "Niveau de la lésion"],
    "Claudication",
    "Claudication artérielle : douleur à type de crampe, survenant à la marche après une distance reproductible (périmètre de marche), obligeant à l’arrêt et cédant en moins de 10 minutes à l’arrêt debout. Siège au mollet (lésion fémoro-poplitée), à la cuisse ou à la fesse (lésion iliaque, avec dysfonction érectile dans le syndrome de Leriche), au pied (lésion distale).",
    CEMV, saisie=multiple("+Crampe du mollet à la marche", "+Distance d’apparition reproductible", "+Cède rapidement à l’arrêt debout", "Soulagée seulement en position assise penchée", "Paresthésies de repos", "Douleur au premier pas du matin")))
C(Carte("artm-diff", "225-03", "maladies", "Claudication artérielle ou neurogène", "sort", 2,
    "Claudication artérielle ou neurogène ?",
    ["Neurogène : paresthésies, soulagée penché ou assis, pouls présents"],
    ["Canal lombaire étroit", "Pouls"],
    "Différentiel",
    "Claudication neurogène du canal lombaire étroit : douleurs et paresthésies radiculaires, souvent bilatérales, soulagées par la flexion du tronc ou la position assise, pas par le simple arrêt debout ; pouls perçus et IPS normal. Claudication artérielle : crampe, soulagée par l’arrêt debout, pouls abolis.",
    CEMV, saisie=tri("Artérielle", "Neurogène", a=["Crampe cédant à l’arrêt debout", "Pouls distaux abolis", "IPS à 0,6"], b=["Paresthésies descendantes", "Soulagement en se penchant en avant", "Pouls distaux perçus"])))
C(Carte("artm-cmi", "225-03", "maladies", "Ischémie chronique menaçant le membre", "single", 2,
    "Douleur de décubitus soulagée jambe pendante : quelle situation ?",
    ["Ischémie chronique menaçant le membre"],
    ["Stade III", "Revascularisation urgente"],
    "Gravité",
    "Une douleur de décubitus, soulagée jambe pendante (le patient dort assis), ou un trouble trophique qui ne cicatrise pas depuis plus de deux semaines, avec pressions distales effondrées, définissent l’ischémie chronique menaçant le membre : hospitalisation, bilan artériel et revascularisation rapide, sous peine d’amputation.",
    ESC, saisie=unique("+Ischémie critique de membre", "Claudication stade IIa", "Neuropathie diabétique", "Insuffisance veineuse")))
C(Carte("artm-examens", "225-04", "imagerie", "Examens de première intention", "multi", 1,
    "Examens de première intention devant une claudication suspecte d’AOMI ?",
    ["IPS, écho-doppler artériel, bilan des facteurs de risque"],
    ["Angioscanner si revascularisation", "Autres territoires"],
    "Examens",
    "Première intention : IPS et écho-doppler artériel des membres inférieurs (sièges et sévérité des lésions), bilan des facteurs de risque (lipides, glycémie à jeun ou HbA1c, créatinine). Recherche d’autres localisations : ECG, écho-doppler des troncs supra-aortiques selon le contexte, recherche d’anévrisme de l’aorte abdominale. Angioscanner ou angio-IRM seulement si une revascularisation est envisagée. Test de marche sur tapis pour objectiver le périmètre.",
    ESC, saisie=multiple("+Index de pression systolique", "+Écho-doppler artériel", "+Bilan lipidique et glycémique", "Dosage de la TSH", "Artériographie d’emblée", "Scintigraphie myocardique")))
C(Carte("artm-ttt", "225-05", "prises-en-charge", "Traitement médical de l’AOMI", "multi", 1,
    "Traitement d’une AOMI au stade de claudication ?",
    ["Arrêt du tabac, marche supervisée, statine, antiagrégant, IEC"],
    ["Prévention secondaire", "Trois mois"],
    "Traitement",
    "Traitement de toute AOMI symptomatique : arrêt total du tabac, réadaptation à la marche supervisée (au moins 30 minutes trois fois par semaine pendant trois mois), statine (LDL inférieur à 0,55 g/L et baisse d’au moins 50 %), antiagrégant plaquettaire (aspirine ou clopidogrel), IEC ou ARA2, équilibre du diabète et de la pression artérielle. Revascularisation si la gêne persiste malgré trois à six mois de traitement bien conduit.",
    ESC, saisie=multiple("+Arrêt du tabac", "Marche spontanée", "+Statine", "+Antiagrégant plaquettaire", "Anticoagulation curative au long cours", "Repos et limitation de la marche")))
C(Carte("artm-revasc", "225-05", "prises-en-charge", "Indications de revascularisation", "sort", 2,
    "Revascularisation indiquée ou non ?",
    ["Indiquée : ischémie menaçante, claudication invalidante réfractaire ; non : AOMI asymptomatique"],
    ["Angioplastie ou pontage", "Traitement médical d’abord"],
    "Revascularisation",
    "Revascularisation (angioplastie avec ou sans stent, pontage, endartériectomie) : en urgence dans l’ischémie chronique menaçant le membre ; en cas de claudication invalidante malgré au moins trois mois de traitement médical et de réadaptation. Jamais pour une AOMI asymptomatique. L’amputation est le dernier recours.",
    ESC, saisie=tri("Revascularisation indiquée", "Pas de revascularisation", a=["Ulcère ischémique avec pression d’orteil effondrée", "Claudication invalidante après 3 mois de traitement"], b=["IPS à 0,8 sans symptôme", "Claudication à 500 m débutée le mois dernier"])))
C(Carte("artm-pronostic", "225-06", "complications", "Pronostic de l’AOMI", "truefalse", 2,
    "Pronostic de l’AOMI : vrai ou faux ?",
    ["Mortalité surtout coronaire et cérébrale ; risque local faible au stade de claudication"],
    ["Marqueur de risque", "Amputation"],
    "Pronostic",
    "Le pronostic de l’AOMI est surtout général : mortalité cardiovasculaire élevée (infarctus, AVC), d’autant plus que l’IPS est bas. Au stade de claudication, le risque local est faible (moins de 5 % d’amputation à 5 ans) ; il devient majeur dans l’ischémie chronique menaçant le membre. Complication aiguë : ischémie aiguë par thrombose d’une sténose ou embolie.",
    ESC, saisie=vrai_faux("V La mortalité est surtout coronaire et cérébrale | La mortalité est surtout liée à l’amputation", "F La claudication mène le plus souvent à l’amputation | La claudication mène rarement à l’amputation", "V Un IPS bas est un marqueur de mortalité | Un IPS bas est sans valeur pronostique", "V Une thrombose peut provoquer une ischémie aiguë | Une ischémie aiguë est impossible")))
C(Carte("artm-ia-signes", "225-07", "signes", "Ischémie aiguë des membres", "multi", 1,
    "Signes d’une ischémie aiguë de membre ?",
    ["Douleur brutale, pâleur, froideur, abolition des pouls, déficit sensitivomoteur"],
    ["Urgence", "Membre froid"],
    "Ischémie aiguë",
    "Ischémie aiguë : douleur brutale et intense, membre pâle puis marbré, froid, pouls abolis en aval, veines plates ; puis troubles sensitifs (paresthésies, hypoesthésie) et moteurs (parésie, paralysie), qui définissent la gravité. Urgence vitale et fonctionnelle.",
    CEMV, saisie=multiple("+Douleur brutale", "+Pâleur", "+Froideur", "+Abolition des pouls", "+Paresthésies", "Œdème rouge et chaud", "Veines turgescentes")))
C(Carte("artm-ia-stades", "225-07", "signes", "Ischémie aiguë complète ou incomplète", "match", 2,
    "Associe chaque tableau au stade de l’ischémie aiguë.",
    ["Incomplète : pas de déficit ; complète : déficit sensitivomoteur ; dépassée : rigidité, marbrures fixées"],
    ["Délai", "Amputation"],
    "Stade",
    "Ischémie incomplète : douleur, pâleur, froideur, sans déficit sensitivomoteur ; revascularisation rapide. Ischémie complète : déficit sensitif et moteur ; revascularisation en extrême urgence, dans les 6 heures. Ischémie dépassée : rigidité musculaire, marbrures fixées, phlyctènes ; amputation, car la revascularisation exposerait à un syndrome de revascularisation mortel.",
    CEMV, saisie=appariement(("Pâleur et froideur sans déficit", "Ischémie incomplète"), ("Paralysie et anesthésie du pied", "Ischémie complète"), ("Rigidité et marbrures fixées", "Ischémie dépassée"))))
C(Carte("artm-embolie-thrombose", "225-08", "etiologies", "Embolie ou thrombose", "sort", 2,
    "Ischémie aiguë par embolie ou par thrombose ?",
    ["Embolie : FA, début très brutal, pouls controlatéraux présents ; thrombose : AOMI connue"],
    ["Terrain", "Cœur emboligène"],
    "Mécanisme",
    "Embolie : cardiopathie emboligène (fibrillation atriale, thrombus post-infarctus, endocardite), début très brutal, pas d’antécédent artériel, pouls controlatéraux présents. Thrombose : sur AOMI connue avec claudication ancienne, début plus progressif, pouls controlatéraux souvent abolis, circulation collatérale.",
    CEMV, saisie=tri("Embolie", "Thrombose", a=["Fibrillation atriale non anticoagulée", "Pouls controlatéraux perçus", "Aucun antécédent de claudication"], b=["Claudication connue depuis 5 ans", "Pouls controlatéraux abolis", "Circulation collatérale développée"])))
C(Carte("artm-ia-causes", "225-08", "etiologies", "Autres causes d’ischémie aiguë", "multi", 3,
    "Ischémie aiguë, ni arythmie ni athérome : quelles causes chercher ?",
    ["Anévrisme poplité thrombosé, dissection aortique, traumatisme, thrombopénie à l’héparine"],
    ["Rechercher l’autre côté", "Iatrogène"],
    "Causes",
    "Autres causes : thrombose ou embolie d’un anévrisme poplité (rechercher un anévrisme controlatéral et aortique), dissection aortique, traumatisme ou cathétérisme artériel, thrombose de pontage ou de stent, thrombopénie induite par l’héparine, syndrome des antiphospholipides, néoplasie, compression (artère poplitée piégée), ergotisme.",
    CEMV, saisie=multiple("+Anévrisme poplité thrombosé", "+Dissection aortique", "Thrombopénie immunologique", "+Traumatisme artériel", "Thrombose veineuse profonde isolée", "Lymphœdème")))
C(Carte("artm-ia-ttt", "225-09", "prises-en-charge", "Traitement de l’ischémie aiguë", "multi", 1,
    "Mesures urgentes devant une ischémie aiguë de membre ?",
    ["Héparine IV, antalgiques, membre protégé, revascularisation urgente"],
    ["Embolectomie", "Aponévrotomie"],
    "Anticoagulation",
    "Héparine non fractionnée IV en bolus puis continue (sauf contre-indication), antalgiques (morphine), membre protégé en position déclive, sans compression ni bouillotte, à jeun, bilan préopératoire (kaliémie, CPK, créatinine). Revascularisation en urgence : embolectomie à la sonde de Fogarty, thrombolyse in situ, angioplastie ou pontage ; aponévrotomie si syndrome des loges. Surveiller le syndrome de revascularisation (hyperkaliémie, acidose, myoglobinurie, insuffisance rénale).",
    ESC, saisie=multiple("+Héparine non fractionnée IV", "+Antalgiques morphiniques", "+Revascularisation en urgence", "Surveillance de la natrémie", "Surélévation du membre", "Bouillotte chaude")))
C(Carte("artm-aaa-def", "225-10", "maladies", "Définition de l’anévrisme de l’aorte abdominale", "slider", 1,
    "Diamètre définissant un anévrisme de l’aorte abdominale (mm) ?",
    ["30 mm"],
    ["Perte du parallélisme", "Sous-rénal"],
    "Diamètre",
    "Un anévrisme de l’aorte abdominale est une dilatation localisée avec perte du parallélisme des bords, de diamètre supérieur ou égal à 30 mm (ou 1,5 fois le diamètre normal), le plus souvent sous-rénal. Il augmente de 2 à 3 mm par an en moyenne, plus vite quand il est gros ; le risque de rupture croît avec le diamètre.",
    ESVS, saisie=curseur("Diamètre (mm)", 30, 10, 80, 5, "mm")))
C(Carte("artm-aaa-autres", "225-10", "maladies", "Autres localisations anévrismales", "multi", 2,
    "Devant un anévrisme de l’aorte abdominale, quelles localisations rechercher ?",
    ["Poplitées, fémorales, iliaques, aorte thoracique"],
    ["Polyanévrismal", "Écho-doppler"],
    "Localisations",
    "La maladie anévrismale est souvent diffuse : rechercher des anévrismes poplités (souvent bilatéraux, risque d’ischémie aiguë), fémoraux, iliaques et de l’aorte thoracique. Rechercher aussi les autres localisations athéromateuses (coronaires, carotides, AOMI).",
    ESVS, saisie=multiple("+Artères poplitées", "+Artères fémorales", "+Artères iliaques", "Artères mésentériques", "Artères radiales", "Veines saphènes")))
C(Carte("artm-aaa-depistage", "225-11", "sante-publique", "Dépistage de l’anévrisme", "single", 2,
    "Population ciblée par le dépistage échographique de l’anévrisme de l’aorte abdominale ?",
    ["Hommes de 65 à 75 ans, fumeurs ou anciens fumeurs"],
    ["Écho unique", "Antécédent familial"],
    "Dépistage",
    "La HAS (2012) recommande un dépistage ciblé opportuniste par échographie abdominale unique chez les hommes de 65 à 75 ans fumeurs ou anciens fumeurs, et chez les hommes de 50 à 75 ans ayant un antécédent familial d’anévrisme. Étiologies : dégénérative athéromateuse (majorité), plus rarement inflammatoire, infectieuse (mycotique), dystrophique (Marfan, Ehlers-Danlos), aortite.",
    HAS, saisie=unique("+Hommes de 65-75 ans fumeurs", "Population générale après 50 ans", "Femmes après la ménopause", "Diabétiques de type 1")))
C(Carte("artm-aaa-etio", "225-11", "etiologies", "Étiologies des anévrismes", "match", 3,
    "Associe chaque contexte à l’étiologie de l’anévrisme aortique.",
    ["Homme âgé fumeur : dégénératif ; fièvre, hémocultures positives : infectieux ; sujet jeune grand : Marfan"],
    ["Athérome", "Mycotique"],
    "Étiologie",
    "Anévrisme dégénératif (athéromateux) : homme âgé, fumeur, hypertendu, la grande majorité. Infectieux (mycotique) : fièvre, bactériémie, endocardite, croissance rapide, aspect sacciforme. Inflammatoire : fibrose périaortique, syndrome inflammatoire. Dystrophique : maladie de Marfan, Ehlers-Danlos vasculaire, sujet jeune.",
    ESVS, saisie=appariement(("Homme de 72 ans, fumeur, hypertendu", "Dégénératif athéromateux"), ("Fièvre et hémocultures positives", "Infectieux"), ("Sujet jeune grand avec ectopie du cristallin", "Maladie de Marfan"))))
C(Carte("artm-aaa-clinique", "225-12", "signes", "Clinique de l’anévrisme", "multi", 1,
    "Signes cliniques d’un anévrisme de l’aorte abdominale non compliqué ?",
    ["Souvent asymptomatique ; masse battante et expansive, souffle"],
    ["Découverte fortuite", "Collet sous-rénal"],
    "Palpation",
    "L’anévrisme est le plus souvent asymptomatique, découvert par hasard en imagerie ou par dépistage. Examen : masse abdominale para-ombilicale battante et expansive, parfois soufflante ; signe de De Bakey (on peut glisser la main entre l’anévrisme et le rebord costal) en faveur d’un anévrisme sous-rénal. La douleur abdominale ou lombaire doit faire craindre une fissuration.",
    CEMV, saisie=multiple("+Souvent asymptomatique", "+Masse battante et expansive", "+Souffle abdominal", "Signe de Murphy", "Ictère", "Ascite")))
C(Carte("artm-aaa-diag", "225-13", "imagerie", "Diagnostic de l’anévrisme", "match", 2,
    "Associe chaque situation à l’examen adapté.",
    ["Dépistage et suivi : échographie ; bilan préopératoire : angioscanner"],
    ["Diamètre maximal", "Rupture instable"],
    "Examen",
    "Échographie abdominale : dépistage, diagnostic et surveillance du diamètre. Angioscanner thoraco-abdomino-pelvien : bilan préopératoire (collet, extension, iliaques), suspicion de fissuration chez un patient stable. Patient en choc avec suspicion de rupture : bloc opératoire sans imagerie préalable (échographie au lit au plus).",
    ESVS, saisie=appariement(("Dépistage et surveillance", "Échographie abdominale"), ("Bilan avant traitement", "Angioscanner aortique"), ("Rupture avec état de choc", "Bloc opératoire sans délai"))))
C(Carte("artm-aaa-seuil", "225-14", "seuils", "Seuil opératoire de l’anévrisme", "slider", 2,
    "Diamètre d’indication opératoire d’un anévrisme aortique chez l’homme (mm) ?",
    ["55 mm"],
    ["50 mm chez la femme", "Croissance rapide"],
    "Seuil",
    "Indication de traitement : diamètre d’au moins 55 mm chez l’homme, 50 mm chez la femme, croissance de plus de 10 mm par an, anévrisme symptomatique ou compliqué. Sinon : surveillance échographique d’autant plus rapprochée que le diamètre est grand, arrêt du tabac, statine, antiagrégant, contrôle de la pression artérielle. Techniques : mise à plat-greffe prothétique ou endoprothèse.",
    ESVS, saisie=curseur("Diamètre (mm)", 55, 30, 80, 5, "mm")))
C(Carte("artm-aaa-ttt", "225-14", "prises-en-charge", "Principes du traitement de l’anévrisme", "truefalse", 2,
    "Traitement de l’anévrisme de l’aorte abdominale : vrai ou faux ?",
    ["Surveillance sous seuil ; chirurgie ouverte ou endoprothèse au-delà"],
    ["Endoprothèse", "Surveillance à vie"],
    "Traitement",
    "Sous le seuil : surveillance échographique et contrôle des facteurs de risque. Au-delà : chirurgie ouverte (mise à plat-greffe prothétique) ou endoprothèse aortique (moins de morbidité précoce mais surveillance à vie par imagerie, endofuites). Aucun médicament n’empêche la croissance de l’anévrisme ; l’arrêt du tabac la ralentit.",
    ESVS, saisie=vrai_faux("V Sous le seuil, une surveillance échographique suffit | Sous le seuil, une chirurgie est recommandée", "V L’endoprothèse impose une surveillance à vie | L’endoprothèse se passe de surveillance", "F Les bêtabloquants empêchent sa croissance | Les bêtabloquants n’empêchent pas sa croissance", "V L’arrêt du tabac ralentit sa croissance | L’arrêt du tabac ne modifie pas sa croissance")))
C(Carte("artm-aaa-rupture", "225-15", "complications", "Rupture d’anévrisme", "multi", 1,
    "Rupture d’anévrisme aortique avec choc : conduite à tenir ?",
    ["Bloc opératoire immédiat, hypotension permissive, sang"],
    ["Pas d’imagerie si instable", "Remplissage limité"],
    "Rupture",
    "Rupture : douleur abdominale ou lombaire brutale, choc hémorragique, masse battante. Patient instable : transfert immédiat au bloc de chirurgie vasculaire, sans imagerie, deux voies veineuses, commande de sang, hypotension permissive (remplissage limité pour ne pas aggraver le saignement). Patient stable (fissuration) : angioscanner en urgence puis traitement.",
    ESVS, saisie=multiple("+Transfert au bloc sans délai", "Pression artérielle cible normale haute", "+Commande de culots globulaires", "+Deux voies veineuses", "Angioscanner avant le geste", "Remplissage massif jusqu’à 140 mmHg")))
C(Carte("artm-aaa-colique", "225-15", "complications", "Pièges de la fissuration", "single", 2,
    "Homme âgé, douleur lombaire gauche brutale, malaise : diagnostic à éliminer ?",
    ["Fissuration d’anévrisme aortique"],
    ["Fausse colique néphrétique", "Échographie au lit"],
    "Piège",
    "Une douleur lombaire ou abdominale brutale chez un homme de plus de 60 ans, fumeur ou hypertendu, avec malaise ou hypotension, est une fissuration d’anévrisme jusqu’à preuve du contraire, et non une colique néphrétique. Palper l’abdomen, échographie au lit puis angioscanner si stable.",
    CEMV, saisie=unique("+Fissuration d’anévrisme", "Colique néphrétique", "Lombalgie commune aiguë", "Pyélonéphrite")))
C(Carte("artm-ii-def", "225-16", "maladies", "Ischémie intestinale aiguë et chronique", "sort", 2,
    "Ischémie intestinale aiguë ou chronique ?",
    ["Aiguë : interruption brutale, nécrose ; chronique : angor mésentérique"],
    ["Mésentérique supérieure", "Amaigrissement"],
    "Ischémie intestinale",
    "Ischémie intestinale aiguë : interruption brutale du flux mésentérique (embolie, thrombose sur athérome, bas débit non occlusif, thrombose veineuse) menant à la nécrose : urgence vitale. Ischémie chronique (angor mésentérique) : sténoses athéromateuses d’au moins deux des trois artères digestives, douleurs post-prandiales, peur de manger, amaigrissement.",
    SFNGE, saisie=tri("Aiguë", "Chronique", a=["Embolie de l’artère mésentérique supérieure", "Nécrose intestinale", "Bas débit en réanimation"], b=["Douleur 30 minutes après les repas", "Peur de manger", "Amaigrissement progressif"])))
C(Carte("artm-ii-signes", "225-17", "signes", "Sémiologie de l’ischémie mésentérique aiguë", "multi", 2,
    "Signes évocateurs d’une ischémie mésentérique aiguë ?",
    ["Douleur intense contrastant avec un examen pauvre, diarrhée, terrain emboligène"],
    ["Imagerie", "Lactates tardifs"],
    "Contraste",
    "Ischémie mésentérique aiguë : douleur abdominale brutale, intense, résistant aux antalgiques, contrastant avec un abdomen souple et un examen pauvre au début ; puis vomissements, diarrhée parfois sanglante, iléus, défense et choc à la phase de nécrose. Terrain : fibrillation atriale, athérome. Les lactates s’élèvent tardivement. Angioscanner abdominal en urgence.",
    SFNGE, saisie=multiple("+Douleur intense avec abdomen souple", "Rythme sinusal régulier", "+Diarrhée sanglante secondaire", "+Angioscanner en urgence", "Lactates normaux éliminant le diagnostic", "Ictère fébrile")))
C(Carte("artm-angor", "225-17", "signes", "Angor mésentérique", "single", 2,
    "Douleurs abdominales après chaque repas, amaigrissement, polyvasculaire : diagnostic ?",
    ["Ischémie mésentérique chronique"],
    ["Sitiophobie", "Angioscanner"],
    "Angor digestif",
    "L’angor mésentérique associe douleurs abdominales post-prandiales (15 à 30 minutes après le repas, durant une à trois heures), restriction alimentaire par peur de la douleur et amaigrissement, chez un patient polyvasculaire. Un souffle épigastrique est possible. Diagnostic par angioscanner ; revascularisation (angioplastie) pour prévenir l’infarctus mésentérique.",
    SFNGE, saisie=unique("+Ischémie mésentérique", "Ulcère gastrique", "Cancer du pancréas", "Colopathie fonctionnelle chronique")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "artm-ips": "edn-225-aomi",
    "artm-fdr": "edn-225-atherosclerose",
    "artm-fontaine": "edn-225-claudication",
    "artm-examens": "edn-225-ips",
    "artm-ttt": "edn-225-marche",
    "artm-pronostic": "edn-225-pronostic",
    "artm-ia-signes": "edn-225-deficit",
    "artm-embolie-thrombose": "edn-225-embolie",
    "artm-ia-ttt": "edn-225-heparine",
    "artm-aaa-def": "edn-225-diametre",
    "artm-aaa-depistage": "edn-225-echo-depistage",
    "artm-aaa-clinique": "edn-225-masse",
    "artm-aaa-diag": "edn-225-angioscanner",
    "artm-aaa-seuil": "edn-225-endoprothese",
    "artm-aaa-rupture": "edn-225-rupture",
    "artm-ii-def": "edn-225-mesenterique",
    "artm-ii-signes": "edn-225-postprandiale"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("artm-v-ia", "225-09", "prises-en-charge", "Traitement urgent de l’ischémie aiguë", "single", 5,
    "Ischémie aiguë du membre inférieur : traitement médical à débuter sans délai ?",
    ["Héparine non fractionnée IV"],
    ["Anticoagulation", "Bolus", "Extension"],
    "Avant la revascularisation",
    "Ischémie aiguë de membre : urgence ; héparine non fractionnée IV (bolus puis IVSE) pour limiter l’extension du thrombus, antalgiques, membre protégé, déclive, sans compression, à jeun, puis revascularisation en urgence (embolectomie, thrombolyse, pontage) selon la cause et le stade.",
    CEMV, saisie=unique("+Héparine non fractionnée IV", "Aspirine à faible dose per os", "Vasodilatateur oral", "Compression élastique du membre")))
C(Carte("artm-w-aaa", "225-12", "signes", "Signes des anévrismes de l’aorte", "single", 6,
    "Anévrisme de l’aorte abdominale non compliqué : signe à la palpation ?",
    ["Masse battante et expansive"],
    ["Ombilic", "Pulsatile", "Palpation"],
    "Signe de De Bakey",
    "AAA : souvent asymptomatique, masse pulsatile, battante et expansive, para-ombilicale ; signe de De Bakey (on peut glisser la main entre le rebord costal et le pôle supérieur : AAA sous-rénal).",
    CEMV, saisie=unique("+Masse battante et expansive", "Défense épigastrique", "Matité des flancs", "Souffle systolique isolé en fosse iliaque")))
C(Carte("artm-w-ex", "225-04", "imagerie", "Examens de première intention de l’AOMI", "single", 6,
    "Claudication du mollet : examen de première intention au cabinet ?",
    ["Index de pression systolique"],
    ["Cheville", "Bras", "Doppler de poche"],
    "Mesure simple",
    "AOMI : IPS (pression cheville/bras) au repos, pathologique si < 0,90 ; > 1,40 = artères incompressibles (diabète, IRC) ; puis écho-Doppler artériel. Bilan des facteurs de risque.",
    ESC, saisie=unique("+Index de pression systolique", "Artériographie", "Angioscanner", "Échographie cardiaque transthoracique")))
C(Carte("artm-w-aaa-dg", "225-13", "imagerie", "Diagnostic des anévrismes de l’aorte abdominale", "single", 6,
    "AAA de 52 mm découvert à l’échographie : examen avant intervention ?",
    ["Angioscanner aortique"],
    ["Bilan préopératoire", "Collets", "Extension"],
    "Imagerie préthérapeutique",
    "AAA : échographie pour le dépistage et le suivi ; angioscanner pour le bilan préthérapeutique (diamètre, collets, artères iliaques, faisabilité d’une endoprothèse) ou en urgence si suspicion de rupture chez un patient stable.",
    ESVS, saisie=unique("+Angioscanner aortique", "Échographie annuelle", "IRM cardiaque", "Abdomen sans préparation de profil")))
C(Carte("artm-w-iia", "225-16", "maladies", "Ischémie intestinale aiguë et chronique", "single", 6,
    "Ischémie intestinale chronique : symptôme typique ?",
    ["Angor mésentérique postprandial"],
    ["Repas", "Peur de manger", "Amaigrissement"],
    "Chronologie",
    "Ischémie intestinale chronique : douleur postprandiale (angor mésentérique), peur de manger, amaigrissement, chez un patient athéromateux. Aiguë : douleur brutale intense, abdomen souple au début, urgence vitale.",
    SFNGE, saisie=unique("+Angor mésentérique postprandial", "Rectorragies isolées", "Diarrhée nocturne", "Ascite abondante avec circulation collatérale")))
C(Carte("artm-w-prono", "225-06", "complications", "Pronostic de l’AOMI", "single", 6,
    "AOMI : première cause de décès des patients ?",
    ["Événements coronariens"],
    ["Polyvasculaire", "Cœur", "Athérome"],
    "Pronostic général",
    "AOMI : marqueur de maladie athéromateuse diffuse ; mortalité dominée par les infarctus du myocarde et les AVC. Risque local : ischémie critique, ischémie aiguë, amputation.",
    ESC, saisie=unique("+Événements coronariens", "Gangrène", "Amputation", "Ischémie aiguë des membres inférieurs")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("artm-u-aaa1", "225-15", "maladies", "Rupture d’anévrisme aortique", "single", 5,
    "Douleur abdomino-lombaire brutale, choc, masse battante : diagnostic ?",
    ["Rupture d’anévrisme de l’aorte"],
    ["Masse battante", "Hémorragie", "Rétropéritoine"],
    "Urgence vitale",
    "La rupture d’un anévrisme de l’aorte abdominale donne une douleur abdominale ou lombaire brutale chez un homme de plus de 60 ans, avec choc hémorragique : transfert direct au bloc, remplissage limité (hypotension permissive) pour ne pas aggraver le saignement.",
    ESVS, saisie=unique("+Rupture d’anévrisme de l’aorte", "Colique néphrétique droite", "Pancréatite aiguë œdémateuse et biliaire", "Lumbago aigu mécanique")))
C(Carte("artm-u-aaa2", "225-15", "prises-en-charge", "Rupture d’anévrisme aortique", "truefalse", 5,
    "Rupture d’anévrisme de l’aorte abdominale : vrai ou faux ?",
    ["Bloc direct, remplissage limité"],
    ["Hypotension permissive", "Chirurgie", "Transfert"],
    "Conduite",
    "Rupture d’AAA : transfert direct au bloc (chirurgie ou endoprothèse), remplissage limité pour ne pas aggraver le saignement ; angioscanner seulement si l’état hémodynamique le permet.",
    ESVS, saisie=vrai_faux("V Le remplissage est limité pour ne pas aggraver le saignement | Le remplissage massif vise une PA systolique de 160 mmHg",
                           "V Le transfert au bloc est direct | Une surveillance en médecine précède la chirurgie",
                           "V L’angioscanner se fait si l’état hémodynamique le permet | L’angioscanner précède le bloc chez le patient en choc")))
C(Carte("artm-u-iam1", "225-09", "prises-en-charge", "Ischémie aiguë de membre", "multi", 5,
    "Ischémie aiguë de membre : mesures immédiates ?",
    ["Héparine IV", "Membre déclive", "Avis chirurgical urgent"],
    ["Thrombus", "Position", "Revascularisation"],
    "Urgence",
    "Ischémie aiguë : héparine IV (sauf contre-indication) pour limiter l’extension du thrombus, membre en position déclive, sans compression ni bouillotte, antalgiques ; revascularisation urgente (embolectomie à la sonde de Fogarty, thrombolyse) ; aponévrotomie si syndrome des loges.",
    ESVS, saisie=multiple("+Héparine IV", "+Membre déclive", "+Avis chirurgical urgent", "Bouillotte chaude", "Bas de contention")))
C(Carte("artm-u-iam2", "225-09", "prises-en-charge", "Embolie artérielle", "single", 5,
    "Ischémie aiguë de membre par embolie sur FA : geste de revascularisation ?",
    ["Embolectomie à la sonde de Fogarty"],
    ["Ballonnet", "Chirurgie", "Cœur"],
    "Revascularisation",
    "L’embolie artérielle (souvent cardiaque, FA) se traite par embolectomie à la sonde de Fogarty ; aponévrotomie si syndrome des loges après revascularisation.",
    ESVS, saisie=unique("+Embolectomie à la sonde de Fogarty", "Amputation de première intention en urgence", "Marche supervisée", "Sympathectomie lombaire")))
C(Carte("artm-u-mes1", "225-17", "signes", "Angor mésentérique", "single", 5,
    "Douleurs abdominales 15 à 30 minutes après les repas, amaigrissement, artéritique : diagnostic ?",
    ["Angor mésentérique"],
    ["Post-prandial", "Peur de manger", "Athérome"],
    "Ischémie chronique",
    "L’angor mésentérique (ischémie intestinale chronique) associe douleurs abdominales post-prandiales (15 à 30 minutes après le repas), restriction alimentaire par peur de la douleur et amaigrissement.",
    SFNGE, saisie=unique("+Angor mésentérique", "Ulcère gastrique", "Colopathie fonctionnelle", "Cholécystite chronique")))
C(Carte("artm-u-mes2", "225-17", "signes", "Ischémie mésentérique aiguë", "single", 5,
    "Ischémie mésentérique aiguë débutante : contraste clinique typique ?",
    ["Douleur intense, abdomen souple"],
    ["Discordance", "Examen", "Retard"],
    "Discordance",
    "L’ischémie intestinale aiguë donne une douleur abdominale brutale et intense contrastant avec un abdomen souple au début ; défense, choc et rectorragies apparaissent à la phase de nécrose.",
    SFNGE, saisie=unique("+Douleur intense, abdomen souple", "Douleur faible, contracture généralisée", "Fièvre isolée sans douleur", "Ictère cutanéo-muqueux précoce")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("artm-q-tt1", "225-05", "methodologie", "Marche supervisée", "single", 5,
    "AOMI avec claudication : programme de marche supervisée recommandé ?",
    ["30 min, 3 fois/semaine, 3 mois"],
    ["Réadaptation", "Périmètre", "Entraînement"],
    "Programme",
    "Traitement de la claudication : arrêt du tabac, marche supervisée (au moins 30 minutes trois fois par semaine pendant trois mois), statine, antiagrégant, IEC si indiqué ; revascularisation si la gêne persiste malgré trois à six mois de traitement bien conduit, et en urgence dans l’ischémie chronique menaçant le membre.",
    ESVS, saisie=unique("+30 min, 3 fois/semaine, 3 mois", "5 min par jour pendant 1 semaine", "2 heures une fois par mois", "Repos strict pendant 3 mois")))
C(Carte("artm-q-tt2", "225-05", "methodologie", "Délai avant revascularisation", "single", 6,
    "Claudication invalidante : durée de traitement médical avant revascularisation ?",
    ["3 à 6 mois"],
    ["Échec", "Persistance", "Gêne"],
    "Délai",
    "La revascularisation d’une claudication se discute si la gêne persiste malgré trois à six mois de traitement médical et de marche bien conduits.",
    ESVS, saisie=unique("+3 à 6 mois", "48 heures", "2 ans", "10 ans de suivi")))
C(Carte("artm-q-tt3", "225-05", "medicaments", "AOMI : antiagrégant", "single", 4,
    "AOMI symptomatique : antiagrégant de référence ?",
    ["Clopidogrel ou aspirine"],
    ["Plaquettes", "Athérome", "Prévention"],
    "Traitement",
    "L’AOMI symptomatique justifie un antiagrégant plaquettaire au long cours (aspirine ou clopidogrel), une statine à forte dose et le contrôle des facteurs de risque.",
    ESC, saisie=unique("+Clopidogrel ou aspirine", "AVK au long cours", "Héparine", "Ticagrélor et prasugrel associés")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("artm-h-ia1", "225-07", "signes", "Ischémie dépassée", "truefalse", 5,
    "Gravité d’une ischémie aiguë de membre : vrai ou faux ?",
    ["Ischémie dépassée : rigidité, marbrures fixes"],
    ["Revascularisation", "Déficit"],
    "Stades",
    "Ischémie incomplète : douleur, froideur, pâleur, pouls abolis en aval, sans déficit. Complète : déficit sensitivomoteur, urgence absolue. Dépassée : rigidité, marbrures fixes, amputation car la revascularisation exposerait à un syndrome de revascularisation mortel.",
    CEMV, saisie=vrai_faux("V Un déficit moteur signe l’ischémie complète | Un déficit moteur signe l’ischémie incomplète",
                          "V Les marbrures fixes signent une ischémie dépassée | Les marbrures fixes signent une ischémie débutante",
                          "F Une ischémie dépassée se revascularise en urgence | Une ischémie dépassée conduit à l’amputation")))
C(Carte("artm-h-ex1", "225-04", "imagerie", "AOMI : angio-IRM", "single", 5,
    "AOMI : quand demander une angio-IRM ou un angioscanner ?",
    ["Si revascularisation envisagée"],
    ["Cartographie", "Lésions"],
    "Examens",
    "Première intention : IPS, écho-doppler artériel des membres inférieurs, bilan des facteurs de risque, recherche d’autres localisations (écho-doppler des troncs supra-aortiques selon le contexte, ECG). Angio-IRM ou angioscanner seulement si une revascularisation est envisagée.",
    HAS, saisie=unique("+Si revascularisation envisagée", "Dès le diagnostic de claudication", "Pour mesurer l’IPS", "Pour le dépistage annuel")))
C(Carte("artm-h-aaa1", "225-12", "signes", "AAA : signe de De Bakey", "single", 6,
    "Masse battante abdominale : manœuvre suggérant un anévrisme sous-rénal ?",
    ["Signe de De Bakey"],
    ["Rebord costal", "Main"],
    "Clinique",
    "AAA souvent asymptomatique, découvert par hasard en imagerie ; masse battante et expansive ; signe de De Bakey : on peut glisser la main entre le rebord costal et le pôle supérieur de l’anévrisme, en faveur d’un anévrisme sous-rénal.",
    CEMV, saisie=unique("+Signe de De Bakey", "Signe de Murphy", "Signe de Blumberg", "Signe de Cullen")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("artm-e-cmi1", "225-03", "signes", "Ischémie chronique : trouble trophique", "single", 5,
    "Ischémie chronique menaçant le membre : durée de non-cicatrisation d’un trouble trophique ?",
    ["Plus de deux semaines"],
    ["Plaie", "Pied", "Décubitus"],
    "Durée",
    "Ischémie chronique menaçant le membre : douleur de décubitus ou trouble trophique qui ne cicatrise pas depuis plus de deux semaines, avec preuve hémodynamique d’ischémie.",
    ESVS, saisie=unique("+Plus de deux semaines", "Plus de deux jours", "Plus d’un an", "Plus de six mois")))
C(Carte("artm-e-ler1", "225-03", "maladies", "Syndrome de Leriche", "single", 5,
    "Claudication des fesses et dysfonction érectile : syndrome ?",
    ["Leriche"],
    ["Aorto-iliaque", "Pouls fémoraux", "Bifurcation"],
    "Syndrome",
    "Syndrome de Leriche : occlusion aorto-iliaque, claudication fessière bilatérale avec dysfonction érectile, pouls fémoraux abolis. À distinguer de la claudication neurogène du canal lombaire étroit.",
    ESVS, saisie=unique("+Leriche", "Raynaud", "Buerger", "Takayasu")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("artm-b-aaa1", "225-10", "maladies", "Définition de l’AAA", "single", 4,
    "Anévrisme de l’aorte abdominale : définition ?",
    ["Diamètre ≥ 30 mm"],
    ["1,5 fois", "Normal"],
    "Seuil",
    "AAA : diamètre ≥ 30 mm ou 1,5 fois le diamètre normal. Il augmente de 2 à 3 mm par an en moyenne et le risque de rupture croît avec le diamètre. La maladie anévrismale est souvent diffuse : rechercher anévrismes poplités (risque d’ischémie aiguë), fémoraux, iliaques, et les autres localisations athéromateuses.",
    ESVS, saisie=unique("+Diamètre ≥ 30 mm", "Diamètre ≥ 55 mm", "Diamètre ≥ 20 mm", "Diamètre ≥ 40 mm")))
C(Carte("artm-b-aaa2", "225-10", "maladies", "Croissance de l’AAA", "single", 5,
    "AAA : vitesse de croissance moyenne ?",
    ["2 à 3 mm par an"],
    ["Surveillance", "Rupture"],
    "Évolution",
    "L’AAA grossit en moyenne de 2 à 3 mm par an ; une croissance > 10 mm/an est une indication opératoire.",
    ESVS, saisie=unique("+2 à 3 mm par an", "1 cm par mois", "1 mm par décennie", "5 cm par an")))
C(Carte("artm-b-aaa3", "225-10", "maladies", "Anévrisme poplité", "single", 4,
    "AAA : autre localisation anévrismale à rechercher ?",
    ["Poplitée"],
    ["Ischémie aiguë", "Diffuse"],
    "Localisation",
    "La maladie anévrismale est souvent diffuse : rechercher un anévrisme poplité (risque d’ischémie aiguë par thrombose ou embolie), fémoral ou iliaque.",
    CEMV, saisie=unique("+Poplitée", "Carotide interne intracrânienne", "Artère radiale", "Artère temporale")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("artm-r-def1", "225-16", "maladies", "Ischémie intestinale aiguë ou chronique", "match", 5,
    "Associer forme d’ischémie mésentérique et caractéristique",
    ["Associer"],
    ["Mésentère", "Artères"],
    "Définitions",
    "Ischémie aiguë : urgence vitale, douleur intense avec abdomen souple au début ; causes : embolie, thrombose sur athérome, thrombose veineuse, ischémie non occlusive (bas débit). Ischémie chronique (angor mésentérique) : sténoses athéromateuses d’au moins deux des trois artères digestives, douleur post-prandiale, amaigrissement.",
    ESVS, saisie=appariement(("Aiguë", "Abdomen souple au début"), ("Chronique", "Douleur post-prandiale"), ("Bas débit cardiaque", "Non occlusive"), ("Sténose de 2 artères sur 3", "Angor mésentérique"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("artm-i-def1", "225-01", "seuils", "AOMI : IPS", "match", 4,
    "Valeur d’IPS et interprétation : appariez.",
    ["Appariement"],
    ["Cheville", "Bras"],
    "IPS",
    "L’AOMI est l’obstruction partielle ou totale des artères des membres inférieurs. IPS = pression à la cheville divisée par la pression humérale. IPS < 0,90 : AOMI. 0,90-1,40 : normal. > 1,40 : artères incompressibles (médiacalcose), mesurer alors la pression à l’orteil. Marqueur de maladie athéromateuse diffuse.",
    ESC, saisie=appariement(("IPS inférieur à 0,90", "AOMI"), ("IPS de 0,90 à 1,40", "Normal"), ("IPS supérieur à 1,40", "Artères incompressibles"))))
C(Carte("artm-i-pro1", "225-06", "complications", "AOMI : pronostic", "multiple", 4,
    "AOMI : pronostic ?",
    ["Mortalité cardiovasculaire élevée", "Décès surtout par infarctus", "Risque d’amputation en ischémie menaçante", "Ischémie aiguë possible"],
    ["Polyvasculaire", "Membre"],
    "Pronostic",
    "L’AOMI est un marqueur de maladie athéromateuse diffuse : mortalité cardiovasculaire élevée, dominée par les infarctus du myocarde ; le risque d’amputation est faible dans la claudication et devient majeur dans l’ischémie chronique menaçant le membre ; ischémie aiguë par thrombose ou embolie.",
    ESC, saisie=multiple("+Mortalité cardiovasculaire élevée", "+Décès surtout par infarctus", "+Risque d’amputation en ischémie menaçante", "+Ischémie aiguë possible", "Amputation fréquente dans la claudication", "Pronostic vital identique à la population générale")))
C(Carte("artm-i-aaa1", "225-11", "prises-en-charge", "Anévrisme aortique : dépistage", "multiple", 4,
    "Anévrisme aortique abdominal : qui dépister et comment ?",
    ["Homme de 65 à 75 ans fumeur ou ex-fumeur", "Homme de 50 à 75 ans avec antécédent familial", "Échographie unique", "Ehlers-Danlos vasculaire"],
    ["Athérome", "Croissance"],
    "Dépistage",
    "Étiologie athéromateuse dans la grande majorité, plus rarement inflammatoire, infectieuse (aspect sacciforme, croissance rapide) ou génétique (Marfan, Ehlers-Danlos vasculaire). Dépistage échographique ponctuel chez les hommes de 65 à 75 ans fumeurs ou ex-fumeurs, et chez les hommes de 50 à 75 ans ayant un antécédent familial d’anévrisme.",
    HAS, saisie=multiple("+Homme de 65 à 75 ans fumeur ou ex-fumeur", "+Homme de 50 à 75 ans avec antécédent familial", "+Échographie unique", "+Ehlers-Danlos vasculaire", "Femme de 40 ans asymptomatique", "Scanner annuel de dépistage")))
C(Carte("artm-i-fdr1", "225-02", "etiologies", "AOMI : causes", "match", 5,
    "Cause d’artériopathie et indice : appariez.",
    ["Appariement"],
    ["Artère", "Tabac"],
    "Étiologies",
    "Athérome : immense majorité des cas. Thromboangéite oblitérante (Buerger) : homme jeune fumeur, ischémie distale des quatre membres ; l’arrêt total du tabac est le seul traitement efficace. Causes rares chez le sujet jeune : artère poplitée piégée, kyste adventitiel, endofibrose iliaque du cycliste.",
    ESC, saisie=appariement(("Thromboangéite oblitérante", "Ischémie distale des quatre membres"), ("Artère poplitée piégée", "Sportif jeune"), ("Endofibrose iliaque", "Cycliste"), ("Athérome", "Immense majorité des cas"))))
C(Carte("artm-i-fdr2", "225-02", "prises-en-charge", "Maladie de Buerger", "unique", 4,
    "Thromboangéite oblitérante : traitement le plus efficace ?",
    ["Arrêt total du tabac"],
    ["Homme jeune", "Distal"],
    "Buerger",
    "Dans la thromboangéite oblitérante (Buerger), qui atteint l’homme jeune fumeur, l’arrêt total du tabac (y compris le cannabis) est le seul traitement efficace pour stopper l’évolution.",
    ESC, saisie=unique("+Arrêt total du tabac", "Pontage fémoro-poplité", "Statine forte dose", "Anticoagulation au long cours")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("artm-l-aaa1", "225-14", "prises-en-charge", "Traitement de l’anévrisme aortique", "match", 3,
    "Option et caractéristique : appariez.",
    ["Appariement"],
    ["Aorte", "Diamètre"],
    "Options",
    "Petit anévrisme : surveillance échographique d’autant plus rapprochée que le diamètre est grand, contrôle de la pression artérielle et des facteurs de risque (statine, arrêt du tabac). Indication de traitement (≥ 5,5 cm chez l’homme, ≥ 5 cm chez la femme, croissance > 1 cm/an, symptômes) : mise à plat-greffe prothétique ou endoprothèse (moins de morbidité précoce mais surveillance à vie par imagerie).",
    ESVS, saisie=appariement(("Endoprothèse", "Surveillance à vie par imagerie"), ("Mise à plat-greffe", "Chirurgie ouverte"), ("Petit diamètre", "Surveillance échographique"))))
C(Carte("artm-l-aaa2", "225-14", "seuils", "Seuil d’intervention", "unique", 3,
    "Anévrisme de l’aorte abdominale de l’homme : diamètre d’intervention ?",
    ["≥ 5,5 cm"],
    ["Aorte", "Échographie"],
    "Seuil",
    "Indication de traitement : diamètre ≥ 5,5 cm chez l’homme (≥ 5 cm chez la femme), croissance > 1 cm/an ou anévrisme symptomatique.",
    ESVS, saisie=unique("+≥ 5,5 cm", "≥ 3 cm", "≥ 4 cm", "≥ 8 cm")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("artm-a-isc1", "225-08", "etiologies", "Ischémie aiguë : autres causes", "multiple", 3,
    "Ischémie aiguë de membre : causes hors athérome et FA ?",
    ["Thrombus post-infarctus", "Artère poplitée piégée", "Syndrome des antiphospholipides"],
    ["Embolie", "Thrombose"],
    "Étiologies",
    "Autres causes : embolie d’un thrombus post-infarctus (ventricule gauche), endocardite, anévrisme poplité thrombosé, artère poplitée piégée (sujet jeune sportif), dissection, compression, thrombophilie (syndrome des antiphospholipides), néoplasie, iatrogénie (cathétérisme).",
    CEMV, saisie=multiple("+Thrombus post-infarctus", "+Artère poplitée piégée", "+Syndrome des antiphospholipides", "Varices superficielles", "Lymphœdème")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("artm-c-sem1", "225-17", "signes", "Ischémie intestinale aiguë", "truefalse", 3,
    "Ischémie mésentérique aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Abdomen", "Urgence"],
    "Sémiologie",
    "Douleur abdominale brutale et intense contrastant avec un examen pauvre au début ; rectorragies, défense et choc à la phase de nécrose.",
    ESVS, saisie=vrai_faux("V Examen pauvre au début | Contracture dès la première heure", "V Rectorragies à la phase de nécrose | Rectorragies au premier symptôme", "V Douleur intense brutale | Douleur modérée progressive")))
C(Carte("artm-c-sem2", "225-17", "signes", "Angor mésentérique", "multiple", 3,
    "Ischémie intestinale chronique : signes ?",
    ["Douleur 15 à 30 min après le repas", "Restriction alimentaire", "Amaigrissement"],
    ["Abdomen", "Athérome"],
    "Sémiologie",
    "Angor mésentérique : douleur abdominale 15 à 30 minutes après le repas, restriction alimentaire par peur de la douleur, amaigrissement ; terrain athéromateux.",
    ESVS, saisie=multiple("+Douleur 15 à 30 min après le repas", "+Restriction alimentaire", "+Amaigrissement", "Diarrhée glairo-sanglante chronique", "Ictère")))
C(Carte("artm-c-sem3", "225-17", "signes", "Délai de l’angor mésentérique", "unique", 3,
    "Angor mésentérique : délai de la douleur après le repas ?",
    ["15 à 30 minutes"],
    ["Repas", "Ischémie"],
    "Repère",
    "La douleur survient 15 à 30 minutes après le repas, d’où une restriction alimentaire.",
    ESVS, saisie=unique("+15 à 30 minutes", "Immédiate", "6 à 8 heures", "Au réveil")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("artm-p-trt1", "225-05", "medicaments", "Traitement médical de l’AOMI", "multiple", 3,
    "AOMI symptomatique : traitement médical de fond ?",
    ["Antiagrégant plaquettaire au long cours", "Statine à forte dose", "Programme de marche supervisé"],
    ["Artères", "Jambes"],
    "Traitement",
    "AOMI symptomatique : antiagrégant plaquettaire au long cours, statine à forte dose (LDL < 0,55 g/L), arrêt du tabac, programmes de marche bien conduits ; revascularisation en urgence dans l’ischémie chronique menaçant le membre ; l’amputation est le dernier recours.",
    ESC, saisie=multiple("+Antiagrégant plaquettaire au long cours", "+Statine à forte dose", "+Programme de marche supervisé", "Anticoagulant curatif au long cours", "Vasodilatateur périphérique")))
C(Carte("artm-p-isc2", "225-09", "complications", "Après revascularisation", "unique", 4,
    "Après revascularisation d’une ischémie aiguë : complication locale à guetter ?",
    ["Syndrome des loges"],
    ["Artères", "Reperfusion"],
    "Complications",
    "Surveiller le syndrome de revascularisation (hyperkaliémie, rhabdomyolyse, insuffisance rénale) et le syndrome des loges, traité par aponévrotomie.",
    ESVS, saisie=unique("+Syndrome des loges", "Érysipèle", "Thrombose veineuse superficielle", "Lymphangite")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("artm-n2-ips1", "225-04", "seuils", "Index de pression systolique", "match", 3,
    "IPS cheville/bras et interprétation : appariez.",
    ["Appariement"],
    ["Cheville", "Pression"],
    "Interprétation",
    "IPS normal 0,90-1,40 ; < 0,90 : AOMI ; < 0,50 : ischémie sévère ; > 1,40 : artères incompressibles (médiacalcose : diabète, insuffisance rénale) → index d’orteil. Compléter par écho-doppler, test de marche sur tapis, recherche d’anévrisme de l’aorte abdominale.",
    ESC, saisie=appariement(("IPS 1,10", "Normal"), ("IPS 0,75", "AOMI"), ("IPS 1,60", "Artères incompressibles"))))
C(Carte("artm-n2-aaa1", "225-12", "signes", "Anévrisme de l’aorte abdominale", "truefalse", 3,
    "Anévrisme aortique sous-rénal : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Aorte", "Masse"],
    "Examen",
    "Souvent asymptomatique, découvert par hasard en imagerie ; masse battante et expansive ; signe de De Bakey (on peut glisser la main entre le rebord costal et le pôle supérieur) en faveur d’un anévrisme sous-rénal. Douleur abdominale ou lombaire = crainte de fissuration.",
    ESVS, saisie=vrai_faux("V De Bakey : anévrisme sous-rénal | De Bakey : anévrisme sus-rénal", "V Souvent découvert par hasard | Souvent révélé par une claudication", "V Douleur lombaire : craindre une fissuration | Douleur lombaire : signe banal")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("artm-r2-aaa1", "225-13", "imagerie", "AAA : diagnostic", "truefalse", 3,
    "Diagnostic d’un anévrisme de l’aorte abdominale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Aorte", "Examen"],
    "Imagerie",
    "Dépistage et diagnostic : échographie abdominale (diamètre). Angioscanner pour le bilan préopératoire (extension aux artères iliaques, faisabilité d’une endoprothèse) ou en urgence si suspicion de rupture ou de fissuration chez un patient stable ; un patient instable avec AAA connu va directement au bloc.",
    ESVS, saisie=vrai_faux("V Échographie en première intention | Artériographie en première intention", "V Angioscanner avant endoprothèse | Endoprothèse sans imagerie", "V Instable : bloc sans scanner | Instable : scanner avant tout")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("artm-s2-cla1", "225-03", "signes", "AOMI : claudication", "match", 3,
    "Associer chaque claudication à son mécanisme.",
    ["Appariement"],
    ["Jambe", "Marche"],
    "Différentiel",
    "Claudication artérielle : douleur à la marche, soulagée à l’arrêt en quelques minutes ; siège selon la lésion (mollet : fémoro-poplitée ; fesse bilatérale avec dysfonction érectile : aorto-iliaque, syndrome de Leriche). Claudication neurogène du canal lombaire étroit : douleurs soulagées par la flexion du tronc ou l’assise. Ischémie permanente : douleurs de décubitus soulagées jambes pendantes, pressions distales effondrées.",
    CEMV, saisie=appariement(("Fesses et impuissance", "Lésion aorto-iliaque"), ("Soulagée en se penchant en avant", "Canal lombaire étroit"), ("Douleur nocturne jambe pendante", "Ischémie permanente"))))

# --- couverture 2026-12 (vague 32) ---
C(Carte("artm-z2-tm1", "225-04", "imagerie", "Bilan de l’AOMI", "multiple", 2,
    "AOMI : bilan des autres localisations athéromateuses ?",
    ["Échographie de l’aorte abdominale", "Écho-doppler des troncs supra-aortiques", "Bilan lipidique"],
    ["Artère", "Claudication"],
    "Extension",
    "Première intention : IPS (pression cheville/bras, pathologique si < 0,90), écho-doppler artériel des membres inférieurs ; test de marche sur tapis pour objectiver le périmètre ; recherche d’anévrisme de l’aorte abdominale ; écho-doppler des troncs supra-aortiques selon le contexte ; bilan des facteurs de risque.",
    ESVS, saisie=multiple("+Échographie de l’aorte abdominale", "+Écho-doppler des troncs supra-aortiques", "+Bilan lipidique", "Phlébographie", "Fibroscopie bronchique")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("artm-a3-urg1", "225-09", "prises-en-charge", "Ischémie aiguë de membre : mesures", "truefalse", 2,
    "Ischémie aiguë de membre : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Membre", "Artère"],
    "Urgence",
    "Ischémie aiguë : héparine IV non fractionnée (sauf contre-indication) pour limiter l’extension du thrombus, antalgiques, membre protégé sans compression ni bouillotte, bilan préopératoire ; revascularisation : embolectomie, thrombolyse in situ, pontage ; après revascularisation : syndrome de reperfusion (loges, hyperkaliémie, insuffisance rénale).",
    ESVS, saisie=vrai_faux("V Héparine IV sauf contre-indication | Aspirine seule en attente", "V Pas de bouillotte | Réchauffer avec une bouillotte", "V Thrombolyse in situ possible | Thrombolyse proscrite")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("artm-b3-ldl1", "225-05", "seuils", "AOMI : cible de LDL", "unique", 2,
    "AOMI symptomatique : cible de LDL-cholestérol ?",
    ["< 0,55 g/L"],
    ["AOMI", "Statine"],
    "Cible",
    "AOMI : traitement médical : arrêt du tabac, marche supervisée, antiagrégant plaquettaire, statine avec LDL inférieur à 0,55 g/L et baisse d’au moins 50 %, IEC, équilibre du diabète, contrôle des facteurs de risque ; revascularisation si ischémie menaçante ou claudication invalidante après 3 à 6 mois ; l’amputation est le dernier recours.",
    ESC, saisie=unique("+< 0,55 g/L", "< 1,6 g/L", "< 1,3 g/L", "< 1,0 g/L en prévention")))
C(Carte("artm-b3-iec1", "225-05", "medicaments", "AOMI : traitement de fond", "multiple", 2,
    "AOMI symptomatique : médicaments du traitement de fond ?",
    ["Statine", "Antiagrégant plaquettaire", "IEC"],
    ["AOMI", "Prévention"],
    "Fond",
    "AOMI symptomatique : antiagrégant plaquettaire (aspirine ou clopidogrel), statine à forte dose, IEC (protection cardiovasculaire), contrôle tensionnel et glycémique ; arrêt du tabac et marche supervisée.",
    HAS, saisie=multiple("+Statine", "+Antiagrégant plaquettaire", "+IEC", "AVK au long cours", "Vasodilatateur seul")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("artm-c3-rup1", "225-15", "signes", "Rupture d’AAA : piège", "unique", 2,
    "Homme âgé, « colique néphrétique » gauche brutale : diagnostic à éliminer ?",
    ["Fissuration d’anévrisme aortique"],
    ["Aorte", "Lombalgie"],
    "Éliminer",
    "Rupture ou fissuration d’anévrisme de l’aorte abdominale : douleur abdominale ou lombaire brutale chez un homme de plus de 60 ans, choc, masse battante ; une douleur lombaire « colique néphrétique » chez un homme âgé doit faire évoquer une fissuration et non une colique néphrétique ; palper l’abdomen ; si choc : bloc opératoire direct.",
    CEMV, saisie=unique("+Fissuration d’anévrisme aortique", "Pyélonéphrite aiguë gauche", "Lumbago commun", "Zona lombaire gauche au stade pré-éruptif")))
C(Carte("artm-c3-dbk1", "225-12", "signes", "Signe de De Bakey", "unique", 3,
    "Signe de De Bakey : signification ?",
    ["Anévrisme sous-rénal"],
    ["Aorte", "Palpation"],
    "Signification",
    "Anévrisme de l’aorte abdominale : souvent asymptomatique, découvert par dépistage ou fortuitement ; masse battante et expansive ; signe de De Bakey : on peut glisser la main entre le rebord costal et le pôle supérieur de l’anévrisme, en faveur d’un anévrisme sous-rénal.",
    CEMV, saisie=unique("+Anévrisme sous-rénal", "Anévrisme sus-rénal", "Dissection aortique de type A", "Anévrisme fissuré en voie de rupture")))
C(Carte("artm-c3-fon1", "225-03", "signes", "Leriche-Fontaine : stade II", "unique", 2,
    "Claudication au-delà de 200 m : stade de Leriche-Fontaine ?",
    ["IIa"],
    ["AOMI", "Marche"],
    "Stade",
    "Classification de Leriche et Fontaine : I asymptomatique ; II claudication (IIa au-delà de 200 m, IIb en dessous) ; III douleurs de décubitus ; IV troubles trophiques ; ischémie chronique menaçant le membre : douleurs de repos ou troubles trophiques (> 2 semaines) avec preuve hémodynamique d’ischémie (pressions distales effondrées) ; syndrome de Leriche : claudication fessière bilatérale avec dysfonction érectile.",
    ESC, saisie=unique("+IIa", "IIb", "III", "IV")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("artm-e3-buer1", "225-02", "maladies", "Maladie de Buerger : terrain", "multiple", 2,
    "Thromboangéite oblitérante : caractéristiques ?",
    ["Sujet jeune gros fumeur", "Atteinte distale", "Phlébites superficielles"],
    ["Artère", "Tabac"],
    "Caractéristiques",
    "AOMI : athérosclérose dans plus de 95 % des cas (tabac, diabète, âge, HTA, dyslipidémie, insuffisance rénale) ; causes non athéromateuses : maladie de Buerger (sujet jeune, gros fumeur, atteinte distale des quatre membres, phlébites superficielles, arrêt du tabac indispensable), artérite radique, Takayasu, dysplasie fibromusculaire, emboles.",
    CEMV, saisie=multiple("+Sujet jeune gros fumeur", "+Atteinte distale", "+Phlébites superficielles", "Atteinte aortique proximale isolée", "Sujet âgé non fumeur")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("artm-g3-ips1", "225-04", "seuils", "IPS : médiacalcose", "unique", 3,
    "IPS supérieur à 1,3 : interprétation ?",
    ["Artères incompressibles"],
    ["Artère", "Index"],
    "Interprétation",
    "Index de pression systolique cheville/bras : normal 0,9-1,3 ; < 0,9 : AOMI ; < 0,5 : ischémie sévère ; > 1,3 : artères incompressibles (médiacalcose, diabète, insuffisance rénale) : mesurer l’index d’orteil (pression d’orteil) ; écho-doppler artériel pour la topographie.",
    ESVS, saisie=unique("+Artères incompressibles", "AOMI sévère", "Valeur normale", "Sténose de l’artère sous-clavière")))
C(Carte("artm-g3-rev1", "225-05", "prises-en-charge", "Ischémie critique : conduite", "unique", 2,
    "Ischémie chronique menaçant le membre : conduite ?",
    ["Revascularisation rapide"],
    ["Artère", "Membre"],
    "Conduite",
    "AOMI : stade de claudication : traitement médical (arrêt du tabac, marche supervisée, antiagrégant, statine, IEC selon terrain) au moins 3 mois avant de discuter une revascularisation ; ischémie chronique menaçant le membre (douleur de décubitus, troubles trophiques) : bilan lésionnel et revascularisation en urgence relative.",
    HAS, saisie=unique("+Revascularisation rapide", "Marche supervisée 3 mois", "Vasodilatateur oral", "Surveillance annuelle")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("artm-h3-aaa1", "225-12", "signes", "Anévrisme de l’aorte abdominale : examen", "truefalse", 2,
    "Anévrisme de l’aorte abdominale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Aorte", "Abdomen"],
    "Examen",
    "AAA : souvent découvert fortuitement ; masse battante, expansive, parfois soufflante ; signe de De Bakey : on peut glisser la main entre le rebord costal et le pôle supérieur de l’anévrisme (anévrisme sous-rénal).",
    CEMV, saisie=vrai_faux("V Souvent découvert fortuitement | Révélé par des douleurs dans la majorité des cas", "V Masse battante et expansive | Masse battante non expansive", "F De Bakey positif : anévrisme sus-rénal | De Bakey positif : anévrisme sous-rénal")))
C(Carte("artm-h3-aomi1", "225-03", "signes", "AOMI : classification", "match", 3,
    "Associer chaque stade de Leriche-Fontaine à sa clinique",
    ["Appariement"],
    ["Artères", "Jambe"],
    "Stades",
    "Leriche-Fontaine : I asymptomatique ; IIa claudication au-delà de 200 m ; IIb en deçà de 200 m ; III douleur de décubitus ; IV troubles trophiques ; ischémie critique : douleur de repos ou trouble trophique qui ne cicatrise pas depuis plus de deux semaines, avec pressions distales effondrées ; claudication fessière bilatérale avec dysfonction érectile = Leriche ; à distinguer de la claudication neurogène du canal lombaire étroit.",
    CEMV, saisie=appariement(("Stade IIa", "Claudication au-delà de 200 m"), ("Stade IIb", "Claudication en deçà de 200 m"), ("Stade III", "Douleur de décubitus"), ("Stade IV", "Troubles trophiques"))))
C(Carte("artm-h3-aomi2", "225-03", "maladies", "Claudication : diagnostics", "match", 2,
    "Associer chaque claudication à son origine",
    ["Appariement"],
    ["Artères", "Marche"],
    "Différentiel",
    "Claudication fessière bilatérale avec dysfonction érectile : lésion aorto-iliaque (Leriche) ; claudication du mollet : lésion fémoro-poplitée ; claudication neurogène du canal lombaire étroit : soulagée par l’antéflexion, pouls présents.",
    ESC, saisie=appariement(("Fessière avec dysfonction érectile", "Lésion aorto-iliaque"), ("Mollet", "Lésion fémoro-poplitée"), ("Soulagée par l’antéflexion", "Canal lombaire étroit"))))

# --- couverture 2026-12 (vague 43) ---
C(Carte("artm-k3-isch1", "225-09", "prises-en-charge", "Ischémie aiguë de membre : traitement", "truefalse", 2,
    "Membre froid et douloureux brutal, traitement urgent : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Jambe", "Artère"],
    "Revascularisation",
    "Ischémie aiguë : héparine IV continue pour limiter l’extension du thrombus, antalgie, bilan préopératoire ; l’embolie artérielle se traite par embolectomie à la sonde de Fogarty, la thrombose par revascularisation (thrombolyse, pontage) ; aponévrotomie si syndrome des loges après revascularisation ; surveiller hyperkaliémie, insuffisance rénale (syndrome de revascularisation).",
    CEMV, saisie=vrai_faux("V Embolie : embolectomie à la sonde de Fogarty | Embolie : amputation d’emblée", "V Héparine IV continue | Antiagrégant sans héparine", "F Syndrome des loges traité par compression | Syndrome des loges traité par aponévrotomie")))
C(Carte("artm-k3-aaa1", "225-15", "prises-en-charge", "Rupture d’anévrisme aortique", "truefalse", 2,
    "Rupture d’un anévrisme de l’aorte abdominale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Aorte", "Ventre"],
    "Rupture",
    "La rupture d’un anévrisme de l’aorte abdominale donne une douleur abdominale ou lombaire brutale chez un homme de plus de 60 ans, avec choc, masse battante (palper l’abdomen) ; patient instable : bloc opératoire sans imagerie, deux voies veineuses, hypotension permissive ; stable : angioscanner.",
    ESVS, saisie=vrai_faux("V Patient instable : bloc sans imagerie | Patient instable : IRM avant le bloc", "V Masse battante abdominale | Masse molle indolore", "F Remplissage massif pour normaliser la PA | Hypotension permissive")))
C(Carte("artm-k3-aomi1", "225-02", "etiologies", "AOMI : étiologie et facteurs", "truefalse", 2,
    "Artériopathie oblitérante des membres inférieurs : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Jambe", "Tabac"],
    "Athérome",
    "L’AOMI est d’origine athéromateuse dans l’immense majorité des cas : tabac (y compris le cannabis), diabète, âge, sexe masculin, HTA, dyslipidémie, insuffisance rénale ; l’arrêt total du tabac est le seul traitement efficace pour stopper l’évolution ; causes non athéromateuses : thromboangéite de Buerger, kyste adventitiel, artérite radique, syndrome de l’artère poplitée piégée.",
    ESC, saisie=vrai_faux("V Origine athéromateuse majoritaire | Origine inflammatoire majoritaire", "V Cannabis : facteur de risque | Cannabis protecteur", "F Réduction du tabac suffisante | Arrêt total du tabac nécessaire")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("artm-m3-trt1", "225-05", "prises-en-charge", "AOMI : traitement", "truefalse", 2,
    "Traitement de l’artériopathie des membres inférieurs : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Artère", "Marche"],
    "Traitement",
    "Traitement médical : arrêt du tabac, contrôle des facteurs de risque, équilibre du diabète, protection cardiovasculaire (antiagrégant, statine, IEC), réadaptation à la marche supervisée (au moins 30 minutes trois fois par semaine pendant trois mois) ; la revascularisation d’une claudication se discute si la gêne persiste malgré trois à six mois de traitement médical ; ischémie critique : revascularisation en urgence relative ; l’amputation est le dernier recours.",
    ESC, saisie=vrai_faux("V Marche supervisée 3 fois par semaine | Repos des membres inférieurs", "V Revascularisation après 3-6 mois de traitement médical | Revascularisation d’emblée de la claudication", "F Ischémie critique : traitement médical exclusif | Ischémie critique : revascularisation en urgence relative")))
C(Carte("artm-m3-ex1", "225-04", "imagerie", "AOMI : examens", "multiple", 2,
    "Artériopathie des membres inférieurs : examens de première intention ?",
    ["Index de pression systolique", "Écho-doppler artériel", "Test de marche sur tapis"],
    ["Artère", "Jambe"],
    "Première intention",
    "Première intention : index de pression systolique (pathologique si < 0,90 ; si > 1,30 artères incompressibles : mesurer l’index d’orteil), écho-doppler artériel des membres inférieurs (sévérité des lésions, topographie) ; test de marche sur tapis pour objectiver le périmètre ; recherche d’autres localisations : ECG, écho-doppler des troncs supra-aortiques selon le contexte, écho de l’aorte abdominale.",
    HAS, saisie=multiple("+Index de pression systolique", "+Écho-doppler artériel", "+Test de marche sur tapis", "Artériographie d’emblée", "Scintigraphie osseuse")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("artm-o3-exa1", "225-04", "imagerie", "AOMI : examens de première intention", "match", 2,
    "Associer chaque examen de l’artériopathie à son intérêt",
    ["Appariement"],
    ["Artères", "Jambes"],
    "Examens",
    "Première intention : index de pression systolique cheville/bras (pathologique si < 0,90 ; si > 1,30 artères incompressibles : mesurer l’index d’orteil), écho-doppler artériel des membres inférieurs (localisation et sévérité des lésions) ; recherche d’autres localisations : ECG, écho-doppler des troncs supra-aortiques selon le contexte, aorte abdominale ; angioscanner ou angio-IRM seulement si une revascularisation est envisagée (ischémie sévère).",
    HAS, saisie=appariement(("IPS < 0,90", "AOMI"), ("IPS > 1,30", "Index d’orteil"), ("Revascularisation envisagée", "Angioscanner"), ("Siège et sévérité des sténoses", "Écho-doppler artériel"))))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-225-01", "225-01", "sante-publique", "AOMI", "unique", 5,
    "AOMI : part des patients sans symptôme ?",
    ["Plus de la moitié"],
    ["Dépister par IPS", "Diabétique"],
    "Proportion",
    "La majorité est asymptomatique mais à haut risque cardiovasculaire.",
    ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095"), saisie=unique("+Plus de la moitié", "Environ un sur vingt", "Environ 5 %", "Un sur cent")))
C(Carte("v70-225-02", "225-06", "complications", "AOMI", "unique", 5,
    "Ischémie critique chronique : risque d’amputation à 1 an ?",
    ["Environ 25 %"],
    ["Douleur de repos, ulcère", "Revasculariser"],
    "Proportion",
    "Ischémie permanente : ≈ 25 % d’amputation et 25 % de décès à un an.",
    ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095"), saisie=unique("+Environ 25 %", "Environ 1 %", "Environ 3 %", "Environ 90 %")))
C(Carte("v70-225-03", "225-07", "signes", "Ischémie aiguë", "unique", 5,
    "Ischémie aiguë de jambe : délai de souffrance irréversible du nerf et du muscle ?",
    ["6 heures"],
    ["Paralysie", "Urgence"],
    "Échéance",
    "Au-delà de 6 h, lésions nerveuses et musculaires irréversibles.",
    ("Collège des enseignants de médecine vasculaire et de chirurgie vasculaire · Référentiel, item 225", "https://www.vasculaire.com"), saisie=unique("+6 heures", "10 minutes", "3 jours", "30 minutes")))
C(Carte("v70-225-04", "225-07", "etiologies", "Ischémie aiguë", "unique", 5,
    "Ischémie aiguë brutale chez un patient en FA : mécanisme ?",
    ["Embolie"],
    ["Pouls controlatéraux présents", "Début brutal"],
    "Étiologie",
    "Embolie : brutal, artères saines ; thrombose : AOMI connue, progressif.",
    ("Collège des enseignants de médecine vasculaire et de chirurgie vasculaire · Référentiel, item 225", "https://www.vasculaire.com"), saisie=unique("+Embolie", "Thrombose in situ", "Compression", "Vasospasme")))
C(Carte("v70-225-05", "225-16", "etiologies", "Ischémie intestinale", "unique", 5,
    "Douleur abdominale intense, ventre souple, FA : diagnostic ?",
    ["Ischémie mésentérique"],
    ["Lactates", "Angioscanner"],
    "Étiologie",
    "Discordance douleur-examen : ischémie mésentérique jusqu’à preuve du contraire.",
    ("SNFGE · Ischémie mésentérique, Thésaurus et référentiel d’hépato-gastroentérologie", "https://www.snfge.org"), saisie=unique("+Ischémie mésentérique", "Appendicite", "Colique hépatique", "Occlusion fonctionnelle")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-225-06", "225-13", "signes", "Anévrisme de l’aorte", "unique", 4,
    "Masse abdominale battante : quel signe la distingue d’une masse transmise ?",
    ["Expansion latérale"],
    ["Signe de De Bakey", "Deux mains"],
    "Sémiologie",
    "Masse battante et expansive : anévrisme.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Expansion latérale", "Douleur au toucher", "Mobilité", "Souffle absent")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-225-07", "225-07", "signes", "Ischémie aiguë", "unique", 6,
    "Ischémie aiguë de jambe : quel signe neurologique impose la chirurgie immédiate ?",
    ["Déficit moteur"],
    ["Stade IIb de Rutherford", "Loge antérieure"],
    "Sémiologie",
    "Un déficit sensitif isolé laisse un peu plus de temps.",
    ("Collège des enseignants de médecine vasculaire et de chirurgie vasculaire · Référentiel, item 225", "https://www.vasculaire.com"), saisie=unique("+Déficit moteur", "Fourmillements", "Fasciculations", "Réflexe vif")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-225-08", "225-01", "sante-publique", "AOMI", "unique", 6,
    "AOMI : quelle est la première cause de décès de ces patients ?",
    ["Infarctus et AVC"],
    ["Maladie de tout le réseau artériel", "Statine obligatoire"],
    "Santé publique",
    "Le risque pour la vie dépasse celui pour la jambe.",
    ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095"), saisie=unique("+Infarctus et AVC", "Gangrène", "Insuffisance rénale", "Hémorragie")))
C(Carte("v70-225-09", "225-15", "complications", "Anévrisme aortique", "unique", 7,
    "Prothèse aortique ancienne, méléna et fièvre : quelle complication ?",
    ["Fistule aortodigestive"],
    ["Troisième duodénum", "Infection de prothèse"],
    "Repère",
    "Hémorragie sentinelle avant un saignement massif.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Fistule aortodigestive", "Ulcère de stress", "Angiodysplasie", "Colite")))
C(Carte("v70-225-10", "225-16", "signes", "Ischémie intestinale", "unique", 6,
    "Ischémie mésentérique au début : comment est le ventre à la palpation ?",
    ["Souple"],
    ["Douleur atroce discordante", "Vomissements"],
    "Sémiologie",
    "La défense est tardive et signe la nécrose.",
    ("SNFGE · Ischémie mésentérique, Thésaurus et référentiel d’hépato-gastroentérologie", "https://www.snfge.org"), saisie=unique("+Souple", "En bois", "Battant", "Empâté")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-225-11", "225-13", "imagerie", "Anévrisme aortique", "unique", 8,
    "Anévrisme aortique douloureux, scanner sans injection : quel signe de fissuration ?",
    ["Croissant hyperdense"],
    ["Sang frais dans le thrombus", "Rupture proche"],
    "Imagerie",
    "Il impose un traitement en urgence.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Croissant hyperdense", "Calcification en coquille", "Signe du delta", "Air dans la paroi")))
C(Carte("v70-225-12", "225-13", "imagerie", "Anévrisme aortique", "unique", 6,
    "Aorte abdominale mal vue en échographie : quelle cause fréquente ?",
    ["Gaz digestifs"],
    ["Obésité aussi", "À jeun de préférence"],
    "Imagerie",
    "Le scanner prend alors le relais.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Gaz digestifs", "Calculs du rein", "Vessie pleine", "Ascite")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-225-13", "225-07", "signes", "Ischémie aiguë", "unique", 7,
    "Ischémie aiguë : quelle classe de Rutherford désigne un membre perdu ?",
    ["Classe III"],
    ["Paralysie et anesthésie complètes", "Doppler muet"],
    "Sémiologie",
    "Classe IIb : revascularisation immédiate.",
    ("Collège des enseignants de médecine vasculaire et de chirurgie vasculaire · Référentiel, item 225", "https://www.vasculaire.com"), saisie=unique("+Classe III", "Classe I", "Classe IIa", "Classe IIb")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-225-14", "225-06", "sante-publique", "AOMI", "unique", 7,
    "Claudication simple : quel risque d’amputation à 5 ans ?",
    ["< 5 %"],
    ["Pronostic local plutôt bon", "Pronostic vital cardiaque"],
    "Seuil",
    "Stable chez trois quarts des patients.",
    ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095"), saisie=unique("+< 5 %", "≈ 30 %", "≈ 20 %", "≈ 90 %")))
C(Carte("v70-225-15", "225-06", "complications", "AOMI", "unique", 7,
    "Ischémie critique : quelle douleur définit le stade III ?",
    ["Douleur de repos"],
    ["Plus de 15 jours", "Jambe pendante soulage"],
    "Complication",
    "Stade IV : trouble trophique.",
    ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095"), saisie=unique("+Douleur de repos", "Douleur à la marche", "Douleur au froid", "Aucune")))
C(Carte("v70-225-16", "225-12", "signes", "Anévrisme de l’aorte", "unique", 7,
    "Anévrisme thoracique : quel nerf comprimé donne une voix bitonale ?",
    ["Laryngé inférieur gauche"],
    ["Crosse aortique", "Dysphonie"],
    "Anatomie",
    "Récurrent gauche, sous la crosse.",
    ("Collège des enseignants de médecine vasculaire et de chirurgie vasculaire · Référentiel, item 225", "https://www.vasculaire.com"), saisie=unique("+Laryngé inférieur gauche", "Phrénique droit", "Trijumeau", "Facial")))
C(Carte("v70-225-17", "225-12", "signes", "Anévrisme de l’aorte", "unique", 7,
    "Anévrisme rompu contenu : quelle triade ?",
    ["Douleur, masse, hypotension"],
    ["Rupture rétropéritonéale", "Bloc d’urgence"],
    "Sémiologie",
    "Mortalité majeure.",
    ("Collège des enseignants de médecine vasculaire et de chirurgie vasculaire · Référentiel, item 225", "https://www.vasculaire.com"), saisie=unique("+Douleur, masse, hypotension", "Fièvre, ictère, douleur", "Céphalée, sueurs, palpitations", "Toux, sang, fièvre")))
C(Carte("v70-225-18", "225-12", "complications", "Anévrisme de l’aorte", "unique", 7,
    "Anévrisme abdominal : quelle complication distale d’origine emboligène ?",
    ["Orteils bleus"],
    ["Cristaux de cholestérol", "Pouls périphériques présents"],
    "Repère",
    "Après cathétérisme parfois.",
    ("Collège des enseignants de médecine vasculaire et de chirurgie vasculaire · Référentiel, item 225", "https://www.vasculaire.com"), saisie=unique("+Orteils bleus", "Purpura des coudes", "Ongles jaunes", "Varices")))
C(Carte("v70-225-19", "225-15", "sante-publique", "Anévrisme aortique", "unique", 7,
    "Anévrisme rompu instable : quelle tension viser avant l’opération ?",
    ["80 à 90 mmHg"],
    ["Hypotension permissive", "Éviter de déloger le caillot"],
    "Seuil",
    "Transfusion au bloc.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+80 à 90 mmHg", "140 à 160 mmHg", "40 mmHg", "180 mmHg")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-225-20", "225-01", "sante-publique", "AOMI", "unique", 7,
    "AOMI : quelle mortalité à 5 ans pour une ischémie critique ?",
    ["≈ 50 %"],
    ["Surtout cardiovasculaire", "Pire que bien des cancers"],
    "Santé publique",
    "Un quart d’amputés à un an.",
    ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095"), saisie=unique("+≈ 50 %", "≈ 2 %", "≈ 10 %", "≈ 95 %")))
C(Carte("v70-225-21", "225-06", "medicaments", "AOMI", "unique", 7,
    "Ischémie critique : quelle pression d’orteil la confirme ?",
    ["< 30 mmHg"],
    ["Artères incompressibles", "Diabétique"],
    "Seuil",
    "Cheville : < 50 mmHg.",
    ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095"), saisie=unique("+< 30 mmHg", "< 70 mmHg", "< 100 mmHg", "< 130 mmHg")))
C(Carte("v70-225-22", "225-08", "etiologies", "Ischémie aiguë", "unique", 7,
    "Sportif jeune, ischémie du mollet à la dorsiflexion : quelle cause ?",
    ["Artère poplitée piégée"],
    ["Jumeau interne anormal", "Pouls disparaît en extension"],
    "Étiologie",
    "IRM, chirurgie.",
    ("Collège des enseignants de médecine vasculaire et de chirurgie vasculaire · Référentiel, item 225", "https://www.vasculaire.com"), saisie=unique("+Artère poplitée piégée", "Athérome", "Embolie", "Buerger")))
C(Carte("v70-225-23", "225-14", "sante-publique", "Anévrisme aortique", "unique", 7,
    "Anévrisme de 45 mm : quel rythme de surveillance ?",
    ["Tous les ans environ"],
    ["Échographie-Doppler", "6 mois si > 50 mm"],
    "Santé publique",
    "Croissance > 1 cm par an : opérer.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Tous les ans environ", "Tous les 5 ans", "Chaque semaine", "Jamais")))
C(Carte("v70-225-24", "225-14", "complications", "Anévrisme aortique", "unique", 7,
    "Endoprothèse aortique : quelle complication impose un suivi à vie ?",
    ["Endofuite"],
    ["Scanner ou Doppler", "Sac qui grossit"],
    "Repère",
    "Type I : à traiter.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Endofuite", "Fistule artérioveineuse", "Dissection coronaire", "Phlébite")))
C(Carte("v70-225-25", "225-16", "biologie", "Ischémie mésentérique", "unique", 7,
    "Ischémie mésentérique : quel marqueur est tardif et de mauvais pronostic ?",
    ["Lactates"],
    ["Normaux au début", "Nécrose installée"],
    "Biologie",
    "Ne jamais les attendre pour le scanner.",
    ("SNFGE · Ischémie mésentérique, Thésaurus et référentiel d’hépato-gastroentérologie", "https://www.snfge.org"), saisie=unique("+Lactates", "Bilirubine", "Fer", "TSH")))
C(Carte("v70-225-26", "225-16", "medicaments", "Ischémie mésentérique", "unique", 7,
    "Ischémie intestinale sur embolie d’origine cardiaque : quelle artère atteinte ?",
    ["Mésentérique supérieure"],
    ["Fibrillation atriale", "Grêle et côlon droit"],
    "Anatomie",
    "Embolectomie en urgence.",
    ("SNFGE · Ischémie mésentérique, Thésaurus et référentiel d’hépato-gastroentérologie", "https://www.snfge.org"), saisie=unique("+Mésentérique supérieure", "Mésentérique inférieure", "Hépatique", "Splénique")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-225-27", "225-09", "complications", "Ischémie aiguë de membre", "unique", 7,
    "Ischémie aiguë revascularisée : quel trouble du rythme craindre à la levée du clamp ?",
    ["Par hyperkaliémie"],
    ["Rhabdomyolyse", "Dialyse parfois"],
    "Complication",
    "Syndrome de reperfusion : acidose, myoglobine.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Par hyperkaliémie", "Par hypocalcémie isolée", "Par hypothyroïdie", "Par alcalose")))
C(Carte("v70-225-28", "225-09", "prises-en-charge", "Ischémie aiguë de membre", "unique", 7,
    "En attendant le bloc, comment placer un membre ischémié ?",
    ["Légèrement déclive"],
    ["Talon protégé", "Pas de source de chaleur"],
    "Prise en charge",
    "Un matelas mousse évite les escarres.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Légèrement déclive", "Surélevé", "Dans la glace", "Sous bouillotte")))
C(Carte("v71-225-01", "225-15", "maladies", "Triade de rupture", "unique", 4,
    "Homme de 74 ans, lombalgie brutale, pâleur, masse battante : quelle urgence ?",
    ["Rupture d’anévrisme de l’aorte"],
    ["Fumeur, hypertendu", "Bloc immédiat"],
    "Urgence",
    "La mortalité dépasse 80 %. Un patient instable va au bloc sans scanner.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Rupture d’anévrisme de l’aorte", "Colique néphrétique", "Lumbago", "Pancréatite")))
C(Carte("v71-225-02", "225-15", "complications", "Prothèse et digestif", "unique", 8,
    "Aorte opérée il y a huit ans, hématémèse : quelle complication évoquer d’abord ?",
    ["Fistule aortodigestive"],
    ["Troisième duodénum", "Hémorragie sentinelle"],
    "Complication",
    "Un petit saignement annonce souvent l’hémorragie massive. Angioscanner sans attendre.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Fistule aortodigestive", "Ulcère de stress", "Varices", "Mallory-Weiss")))
C(Carte("v71-225-03", "225-15", "seuils", "Pression tolérée", "unique", 7,
    "Anévrisme rompu, patient conscient à 85 mmHg : faut-il remplir ?",
    ["Non, viser 80 à 90 mmHg"],
    ["Hypotension permissive", "Avant le clampage"],
    "Cible",
    "Remonter la pression ferait céder l’hématome qui tamponne la brèche.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Non, viser 80 à 90 mmHg", "Oui, viser 120 mmHg", "Oui, viser 150 mmHg", "Non, viser 40 mmHg")))
C(Carte("v71-225-04", "225-06", "signes", "Jambe hors du lit", "unique", 3,
    "Artérite : quel symptôme fait pendre la jambe hors du lit ?",
    ["Douleur de repos"],
    ["Orteils et avant-pied", "Plus de deux semaines"],
    "Symptôme",
    "C’est le stade III de Leriche et Fontaine.",
    ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095"), saisie=unique("+Douleur de repos", "Crampe d’effort", "Prurit", "Impatiences")))
C(Carte("v71-225-05", "225-05", "prises-en-charge", "Marcher pour guérir", "unique", 4,
    "Artérite avec crampe à 200 m : quel temps donner au traitement médical ?",
    ["3 à 6 mois"],
    ["Marche encadrée, sevrage tabagique", "Avant tout stent"],
    "Durée",
    "La marche double souvent la distance parcourue.",
    ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095"), saisie=unique("+3 à 6 mois", "1 semaine", "15 jours", "3 ans")))
C(Carte("v71-225-06", "225-05", "prises-en-charge", "Orteil noir", "unique", 4,
    "Artérite, douleurs de repos et orteil noir : quelle priorité ?",
    ["Revascularisation rapide"],
    ["Pontage ou angioplastie", "Amputation à éviter"],
    "Priorité",
    "On soigne la plaie en même temps.",
    ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095"), saisie=unique("+Revascularisation rapide", "Programme de marche", "Bas de contention", "Surveillance annuelle")))
C(Carte("v71-225-07", "225-01", "sante-publique", "La partie immergée", "unique", 4,
    "AOMI dépistée par l’IPS : quelle proportion ne se plaint de rien ?",
    ["Plus de la moitié"],
    ["Dépistage par l’IPS", "Même risque cardiovasculaire"],
    "Proportion",
    "D’où l’intérêt de palper les pouls.",
    ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095"), saisie=unique("+Plus de la moitié", "Moins de 5 %", "Un dixième", "Un quart")))
C(Carte("v71-225-08", "225-01", "complications", "La jambe annonce le cœur", "unique", 3,
    "De quoi meurent surtout les artéritiques ?",
    ["Infarctus et AVC"],
    ["Athérome diffus", "Statine pour tous"],
    "Causes",
    "Le risque de décès dépasse celui d’amputation.",
    ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095"), saisie=unique("+Infarctus et AVC", "Gangrène et septicémie", "Embolie pulmonaire et cancer", "Insuffisance rénale et hépatique")))
C(Carte("v71-225-09", "225-01", "complications", "Un pronostic de cancer", "unique", 5,
    "Douleurs de repos et ulcère artériel : quel taux de décès à cinq ans ?",
    ["≈ 50 %"],
    ["Pire que bien des cancers", "Amputation fréquente la première année"],
    "Taux",
    "D’où une prise en charge multidisciplinaire rapide.",
    ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095"), saisie=unique("+≈ 50 %", "≈ 5 %", "≈ 15 %", "≈ 95 %")))
C(Carte("v71-225-10", "225-12", "signes", "La voix casse", "unique", 4,
    "Dysphonie et crosse aortique dilatée : quel nerf est étiré ?",
    ["Laryngé inférieur gauche"],
    ["Il contourne la crosse", "Corde vocale immobile"],
    "Nerf",
    "Le droit passe sous l’artère sous-clavière.",
    ("Collège des enseignants de médecine vasculaire et de chirurgie vasculaire · Référentiel, item 225", "https://www.vasculaire.com"), saisie=unique("+Laryngé inférieur gauche", "Laryngé inférieur droit", "Phrénique droit", "Glossopharyngien gauche")))
C(Carte("v71-225-11", "225-12", "signes", "Le ventre qui bat", "unique", 2,
    "Fumeur de 70 ans, malaise et lombes brutalement douloureuses : quelle triade chercher ?",
    ["Douleur, masse, hypotension"],
    ["Aorte abdominale", "Chirurgien vasculaire aussitôt"],
    "Triade",
    "Elle est complète dans la moitié des cas.",
    ("Collège des enseignants de médecine vasculaire et de chirurgie vasculaire · Référentiel, item 225", "https://www.vasculaire.com"), saisie=unique("+Douleur, masse, hypotension", "Fièvre, ictère, prurit", "Céphalées, sueurs, palpitations", "Hématurie, œdèmes, HTA")))
C(Carte("v71-225-12", "225-12", "complications", "Le bout du pied vire", "unique", 3,
    "Pouls présents, extrémités violacées et douloureuses : quel tableau dû à une aorte athéromateuse ?",
    ["Orteils bleus"],
    ["Emboles de cristaux", "Fragments de thrombus mural"],
    "Tableau",
    "Un écho-Doppler de l’aorte est indiqué.",
    ("Collège des enseignants de médecine vasculaire et de chirurgie vasculaire · Référentiel, item 225", "https://www.vasculaire.com"), saisie=unique("+Orteils bleus", "Ongles incarnés", "Pied creux", "Maladie de Raynaud")))
C(Carte("v71-225-13", "225-13", "signes", "Entre les deux mains", "unique", 3,
    "Palper un AAA à deux mains : quel mouvement écarte les doigts ?",
    ["Expansion latérale"],
    ["Masse battante", "Signe de De Bakey"],
    "Mouvement",
    "Une masse posée sur l’aorte bat sans s’élargir.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Expansion latérale", "Frémissement diastolique", "Ondulation péristaltique", "Bascule respiratoire")))
C(Carte("v71-225-14", "225-13", "imagerie", "Sang dans le thrombus", "unique", 3,
    "Scanner sans injection d’un AAA : quel signe de rupture imminente ?",
    ["Croissant hyperdense"],
    ["Dans le thrombus mural", "Au temps sans contraste"],
    "Signe",
    "Du sang frais pénètre le thrombus.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Croissant hyperdense", "Halo graisseux clair", "Bulle d’air pariétale", "Liseré calcique interne")))
C(Carte("v71-225-15", "225-13", "imagerie", "Pourquoi venir à jeun", "unique", 2,
    "Pourquoi demander le jeûne avant une échographie de l’aorte ?",
    ["Gaz digestifs"],
    ["Fenêtre acoustique", "Obésité, autre limite"],
    "Raison",
    "L’air arrête les ultrasons.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Gaz digestifs", "Risque d’inhalation", "Allergie au gel", "Vessie pleine à éviter")))
C(Carte("v71-225-16", "225-13", "imagerie", "Mesurer le collet", "unique", 2,
    "Collet et diamètres avant la pose d’une endoprothèse : quel examen ?",
    ["Angioscanner aortique"],
    ["Trois dimensions", "Fonction rénale vérifiée"],
    "Examen",
    "Il donne le collet, les iliaques et les artères rénales.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Angioscanner aortique", "Radiographie de l’abdomen", "Scintigraphie cardiaque", "Pléthysmographie")))
C(Carte("v71-225-17", "225-09", "complications", "Ouvrir pour décomprimer", "unique", 2,
    "Aponévrotomie de jambe après embolectomie : quelle complication prévient-elle ?",
    ["Syndrome des loges"],
    ["Œdème de reperfusion", "Douleur à l’étirement"],
    "Complication",
    "L’étirement passif des orteils la révèle.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Syndrome des loges", "Phlébite surale profonde", "Gangrène gazeuse", "Nouvelle embolie")))
C(Carte("v71-225-18", "225-09", "biologie", "Un relargage brutal", "unique", 2,
    "Reperfusion d’un membre : quel trouble ionique menace le cœur ?",
    ["Hyperkaliémie"],
    ["Rhabdomyolyse", "Acidose associée"],
    "Trouble",
    "Les cellules musculaires lysées en sont la source.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Hyperkaliémie", "Hypocalcémie", "Hypoglycémie", "Hypernatrémie")))
C(Carte("v71-225-19", "225-09", "prises-en-charge", "Aider la gravité", "unique", 1,
    "Membre froid et pâle : quelle position favorise la perfusion distale ?",
    ["Légèrement déclive"],
    ["Pression hydrostatique", "Talon protégé"],
    "Position",
    "On protège aussi le talon du matelas.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Légèrement déclive", "Surélevée sur deux oreillers", "À plat sous un cerceau glacé", "Genou fléchi")))
C(Carte("v71-225-20", "225-05", "prises-en-charge", "Un programme chiffré", "unique", 3,
    "Rééducation d’une claudication artérielle : quel volume de marche prescrire ?",
    ["30 min, 3 fois/semaine, 3 mois"],
    ["Séances supervisées", "Marcher jusqu’à la gêne"],
    "Programme",
    "Le périmètre de marche peut doubler.",
    ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095"), saisie=unique("+30 min, 3 fois/semaine, 3 mois", "10 min, 1 fois/semaine, 1 mois", "2 h, 7 fois/semaine, 1 an", "5 min, 2 fois/mois, 6 mois")))
C(Carte("v71-225-21", "225-05", "medicaments", "Un seul antiplaquettaire", "unique", 1,
    "Artérite des membres inférieurs symptomatique : quel antithrombotique quotidien ?",
    ["Clopidogrel ou aspirine"],
    ["Prévention cardiovasculaire", "Avec statine et IEC"],
    "Antithrombotique",
    "Il se prescrit avec une statine et un IEC ou un sartan.",
    ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095"), saisie=unique("+Clopidogrel ou aspirine", "Apixaban ou warfarine", "Héparine ou fondaparinux", "Dipyridamole ou héparinoïde")))
C(Carte("v71-225-22", "225-05", "seuils", "Très haut risque", "unique", 2,
    "Artériopathie périphérique : sous quel LDL ramener le patient ?",
    ["< 0,55 g/L"],
    ["Très haut risque cardiovasculaire", "Statine forte"],
    "Cible",
    "L’AOMI symptomatique classe d’emblée à très haut risque.",
    ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095"), saisie=unique("+< 0,55 g/L", "< 1,00 g/L", "< 1,30 g/L", "< 1,60 g/L")))
C(Carte("v71-225-23", "225-07", "seuils", "Une course contre la montre", "unique", 1,
    "Occlusion artérielle aiguë d’un membre : combien de temps pour sauver le muscle ?",
    ["6 heures"],
    ["Paralysie tardive", "Syndrome de loges au-delà"],
    "Délai",
    "Au-delà, le risque de nécrose et de syndrome de loges grimpe.",
    ("Collège des enseignants de médecine vasculaire et de chirurgie vasculaire · Référentiel, item 225", "https://www.vasculaire.com"), saisie=unique("+6 heures", "3 jours", "48 heures", "20 minutes")))
C(Carte("v71-225-24", "225-07", "mecanismes", "Un caillot parti du cœur", "unique", 1,
    "Jambe brutalement froide, artères saines de l’autre côté : quel mécanisme ?",
    ["Embolie"],
    ["Caillot d’origine cardiaque", "Fibrillation atriale"],
    "Mécanisme",
    "Les pouls de l’autre jambe restent bien perçus.",
    ("Collège des enseignants de médecine vasculaire et de chirurgie vasculaire · Référentiel, item 225", "https://www.vasculaire.com"), saisie=unique("+Embolie", "Thrombose sur plaque", "Vasospasme", "Compression externe")))
C(Carte("v71-225-25", "225-07", "signes", "Bouger les orteils", "unique", 1,
    "Ischémie de jambe : quel signe classe le stade en urgence immédiate ?",
    ["Déficit moteur"],
    ["Rutherford IIb", "Orteils immobiles"],
    "Signe",
    "La perte de sensibilité le précède en général.",
    ("Collège des enseignants de médecine vasculaire et de chirurgie vasculaire · Référentiel, item 225", "https://www.vasculaire.com"), saisie=unique("+Déficit moteur", "Froideur cutanée", "Pâleur", "Abolition d’un pouls")))
C(Carte("v71-225-26", "225-10", "seuils", "Quelques millimètres", "unique", 2,
    "Petit anévrisme sous-rénal surveillé par écho : de combien grossit-il d’une année à l’autre ?",
    ["2 à 3 mm par an"],
    ["Plus rapide chez le fumeur", "Plus de 1 cm par an : chirurgie"],
    "Vitesse",
    "Une croissance de plus de 1 cm par an fait opérer.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+2 à 3 mm par an", "1 à 2 cm par an", "0,1 mm par an", "5 à 8 mm par mois")))
C(Carte("v71-225-27", "225-16", "signes", "Douleur hurlante, main rassurée", "unique", 2,
    "Embolie mésentérique récente : comment est la paroi abdominale malgré la douleur ?",
    ["Souple"],
    ["Discordance avec la plainte", "Stade encore réversible"],
    "Palpation",
    "La contracture signe la nécrose et la péritonite.",
    ("SNFGE · Ischémie mésentérique, Thésaurus et référentiel d’hépato-gastroentérologie", "https://www.snfge.org"), saisie=unique("+Souple", "Contracturée", "En défense généralisée", "Distendue et tympanique")))
C(Carte("v71-225-28", "225-16", "biologie", "Normal au début, haut trop tard", "unique", 2,
    "Quel dosage sanguin normal n’écarte pas une ischémie mésentérique débutante ?",
    ["Lactates"],
    ["Témoin de l’hypoxie cellulaire", "S’élève avec la nécrose"],
    "Dosage",
    "L’angioscanner ne doit pas attendre ce résultat.",
    ("SNFGE · Ischémie mésentérique, Thésaurus et référentiel d’hépato-gastroentérologie", "https://www.snfge.org"), saisie=unique("+Lactates", "Acide urique", "Ferritine", "TSH")))
C(Carte("v71-225-29", "225-15", "prises-en-charge", "Pas trop, surtout", "unique", 3,
    "Rupture d’anévrisme de l’aorte abdominale : comment conduire la perfusion ?",
    ["Un remplissage limité"],
    ["Hypotension permissive", "Clampage"],
    "Conduite",
    "Remonter trop la pression aggrave le saignement.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Un remplissage limité", "Un apport de 5 litres d’emblée", "Un remplissage à l’albumine seule", "Un arrêt de toute perfusion")))
C(Carte("v71-225-30", "225-15", "prises-en-charge", "Du sang avant le bistouri", "unique", 2,
    "Rupture d’anévrisme aortique avec choc : que demander à la banque du sang ?",
    ["Des culots globulaires"],
    ["Groupe et RAI", "Transfusion massive"],
    "Demande",
    "Deux voies veineuses de gros calibre sont posées sans retarder le bloc.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Des culots globulaires", "Des cellules souches", "Des granulocytes", "Du plasma lyophilisé pour un mois")))
C(Carte("v71-225-31", "225-15", "signes", "Ça bat sous la main", "unique", 1,
    "Rupture d’un anévrisme de l’aorte abdominale : que palpe-t-on ?",
    ["Une masse battante"],
    ["Douleur lombaire", "Collapsus"],
    "Signe",
    "Elle manque chez le patient obèse ou très hypotendu.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Une masse battante", "Une masse mobile indolore", "Un foie nodulaire", "Un globe vésical")))
C(Carte("v71-225-32", "225-15", "prises-en-charge", "Pas trop remplir", "unique", 3,
    "Rupture d’anévrisme aortique avant clampage : quel objectif tensionnel ?",
    ["Une hypotension permissive"],
    ["PAS vers 80", "Patient conscient"],
    "Objectif",
    "Un remplissage massif aggrave le saignement.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Une hypotension permissive", "Une pression normale", "Une hypertension provoquée", "Une pression supérieure à 160")))
C(Carte("v71-225-33", "225-15", "prises-en-charge", "Direct au bloc", "unique", 2,
    "Rupture d’un anévrisme abdominal connu, patient instable : quelle suite immédiate ?",
    ["Le bloc sans imagerie"],
    ["Collapsus", "Chirurgien prévenu"],
    "Suite",
    "Chez le patient stable, un angioscanner est fait.",
    ("ESVS · Clinical practice guidelines on the management of abdominal aorto-iliac artery aneurysms, Eur J Vasc Endovasc Surg 2024", "https://doi.org/10.1016/j.ejvs.2023.11.002"), saisie=unique("+Le bloc sans imagerie", "L’artériographie diagnostique", "L’IRM", "La coelioscopie exploratrice")))
C(Carte("v71-225-34", "225-06", "sante-publique", "Une crainte fréquente", "unique", 7,
    "Claudication stable : quelle probabilité d’amputation à moyen terme ?",
    ["< 5 %"],
    ["Marche entraînée", "Cœur plus menacé"],
    "Probabilité",
    "L’infarctus et l’AVC tuent bien plus souvent ces malades.",
    ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095"), saisie=unique("+< 5 %", "≈ 25 %", "≈ 50 %", "> 80 %")))
C(Carte("v71-225-35", "225-06", "seuils", "Un petit brassard", "unique", 7,
    "Ulcère artériel du pied : quelle pression d’orteil annonce l’ischémie critique ?",
    ["< 30 mmHg"],
    ["Doigtier", "Artères calcifiées"],
    "Seuil",
    "La pression de cheville est peu fiable chez le diabétique.",
    ("ESC/ESVS · Guidelines on the diagnosis and treatment of peripheral arterial diseases, Eur Heart J 2018", "https://doi.org/10.1093/eurheartj/ehx095"), saisie=unique("+< 30 mmHg", "< 70 mmHg", "< 100 mmHg", "< 120 mmHg")))
C(Carte("v71-225-36", "225-17", "signes", "Peu de signes, beaucoup de douleur", "unique", 4,
    "Ischémie mésentérique aiguë débutante : que trouve-t-on à l’examen du ventre ?",
    ["Un examen pauvre"],
    ["Douleur intense et brutale", "Fibrillation atriale"],
    "Examen",
    "La rectorragie arrive tard, avec la nécrose.",
    ("SNFGE · Ischémie mésentérique, Thésaurus et référentiel d’hépato-gastroentérologie", "https://www.snfge.org"), saisie=unique("+Un examen pauvre", "Un examen de péritonite", "Une masse battante", "Un météorisme géant")))
C(Carte("v71-225-37", "225-17", "signes", "La peur de manger", "unique", 4,
    "Ischémie intestinale chronique : pourquoi le patient maigrit-il ?",
    ["Restriction alimentaire volontaire"],
    ["Douleur après les repas", "Athérome"],
    "Raison",
    "La douleur commence 15 à 30 minutes après le repas.",
    ("SNFGE · Ischémie mésentérique, Thésaurus et référentiel d’hépato-gastroentérologie", "https://www.snfge.org"), saisie=unique("+Restriction alimentaire volontaire", "Vomissements incoercibles", "Diarrhée motrice", "Hypermétabolisme")))
