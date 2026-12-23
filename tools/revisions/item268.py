"""Item 268 · Hypercalcémie."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

CUEN = ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr")
CEEDMM = ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel", "https://www.sfendocrino.org")
SFE = ("SFE 2024 · Consensus sur l’hyperparathyroïdie primaire", "https://www.sfendocrino.org")
SFR = ("SFR-SFEndo · Prise en charge de l’hypercalcémie", "https://www.sfendocrino.org")

LOT = Lot(items=[268], theme={268: "nephro"}, icone={268: "metabolism"}, etiquette={268: "Hypercalcémie"})
C = LOT.cartes.append

C(Carte("hca-norme", "268-01", "seuils", "Calcémie totale normale", "interval", 1,
    "Valeurs normales de la calcémie totale ?",
    ["2,20 à 2,60 mmol/L"],
    ["Seuil haut définissant l’hypercalcémie", "Liée à l’albumine"],
    "Calcium total, pas ionisé",
    "Calcémie totale normale : 2,20 à 2,60 mmol/L (88 à 104 mg/L). Environ 40 % du calcium est lié à l’albumine, 50 % est ionisé (forme active). Hypercalcémie : calcémie totale supérieure à 2,60 mmol/L ou calcémie ionisée supérieure à 1,30 mmol/L.",
    CUEN, saisie=intervalle("Calcémie totale", 2.20, 2.60, 1.60, 3.60, 0.05, "mmol/L")))
C(Carte("hca-ionise", "268-01", "seuils", "Calcémie ionisée normale", "interval", 2,
    "Valeurs normales de la calcémie ionisée ?",
    ["1,15 à 1,30 mmol/L"],
    ["Forme biologiquement active", "Indépendante de l’albumine"],
    "Environ la moitié du calcium total",
    "Calcémie ionisée normale : 1,15 à 1,30 mmol/L. Elle reflète la forme active, indépendamment de l’albuminémie, et doit être préférée en cas d’hypo- ou d’hyperprotidémie, d’insuffisance rénale ou de trouble acido-basique (l’acidose augmente la fraction ionisée).",
    CUEN, saisie=intervalle("Calcémie ionisée", 1.15, 1.30, 0.80, 1.80, 0.05, "mmol/L")))
C(Carte("hca-correction", "268-02", "biologie", "Calcémie corrigée", "single", 2,
    "Formule de la calcémie corrigée par l’albumine ?",
    ["Ca + 0,02 × (40 − albumine)"],
    ["Albumine en g/L", "Ionisée préférable"],
    "Albumine",
    "Calcémie corrigée (mmol/L) = calcémie mesurée + 0,02 × (40 − albuminémie en g/L). Une hypoalbuminémie fait sous-estimer la calcémie totale. Une hyperprotidémie (myélome) peut donner une fausse hypercalcémie totale avec calcémie ionisée normale. La calcémie ionisée reste la référence.",
    CUEN, saisie=unique("+Calcémie + 0,02 × (40 − albumine)", "Calcémie − 0,02 × (40 − albumine)", "Calcémie × albumine / 40", "Calcémie + 0,2 × (albumine − 40)"),
    precisions=[P("Calcémie corrigée si calcémie 2,50 mmol/L et albumine 30 g/L ?", ["2,70 mmol/L", "2,70", "2,7"])]))
C(Carte("hca-identifier", "268-02", "biologie", "Identifier une vraie hypercalcémie", "truefalse", 2,
    "Interprétation d’une calcémie élevée : vrai ou faux ?",
    ["Contrôler, corriger par l’albumine, ionisée"],
    ["Garrot prolongé", "Hypoalbuminémie masquante"],
    "Calcémie ionisée",
    "Devant une calcémie élevée : contrôler sans garrot prolongé, corriger par l’albumine ou doser la calcémie ionisée. Une hypercalcémie est sévère au-delà de 3,5 mmol/L ou si elle est mal tolérée (signes neurologiques, digestifs, ECG, insuffisance rénale) : urgence.",
    CUEN, saisie=vrai_faux("V Une hypoalbuminémie peut masquer une hypercalcémie | Une hypoalbuminémie surestime l’hypercalcémie", "V Un garrot prolongé majore la calcémie | Un garrot prolongé diminue la calcémie", "F Un myélome donne toujours une hypercalcémie ionisée | Un myélome ne donne pas toujours une hypercalcémie",
                           "V Plus de 3,5 mmol/L définit une forme sévère | Plus de 2,7 mmol/L définit une forme sévère"),
    precisions=[P("Seuil de calcémie totale d’une hypercalcémie sévère ?", ["3,5 mmol/L", "3,5", "3.5"])]))
C(Carte("hca-mecanismes", "268-03", "mecanismes", "Mécanismes des hypercalcémies", "match", 3,
    "Associe chaque cause à son mécanisme principal.",
    ["Résorption osseuse, absorption digestive, réabsorption rénale"],
    ["Trois flux", "PTH et vitamine D"],
    "Flux de calcium",
    "Trois mécanismes : augmentation de la résorption osseuse (hyperparathyroïdie, PTHrP, métastases ostéolytiques, myélome, immobilisation, hyperthyroïdie), augmentation de l’absorption intestinale (intoxication à la vitamine D, production de calcitriol par les granulomatoses et lymphomes), diminution de l’excrétion rénale (thiazidiques, PTH, hypercalcémie hypocalciurique familiale). La déshydratation entretient le cercle vicieux.",
    CEEDMM, saisie=appariement(("Métastases ostéolytiques", "Résorption osseuse"), ("Sarcoïdose", "Absorption intestinale"),
                               ("Diurétique thiazidique", "Réabsorption rénale accrue"))))
C(Carte("hca-signes", "268-04", "signes", "Signes de l’hypercalcémie", "multi", 1,
    "Signes cliniques de l’hypercalcémie ?",
    ["Asthénie, constipation, polyurie, confusion"],
    ["Digestifs, rénaux, neuropsychiques", "Souvent asymptomatique"],
    "Diabète insipide néphrogénique",
    "Signes généraux : asthénie, anorexie. Digestifs : nausées, vomissements, constipation, douleurs abdominales, pancréatite aiguë, ulcère. Rénaux : polyuro-polydipsie (diabète insipide néphrogénique), déshydratation, insuffisance rénale aiguë fonctionnelle, lithiase, néphrocalcinose. Neuropsychiques : troubles de l’humeur, confusion, somnolence, coma. Cardiovasculaires : HTA, troubles du rythme. Une hypercalcémie modérée est souvent asymptomatique.",
    CUEN, saisie=multiple("+Constipation", "Oligo-anurie", "+Confusion", "+Nausées", "Diarrhée profuse", "Tétanie", "Signe de Chvostek")))
C(Carte("hca-complications", "268-04", "complications", "Complications", "multi", 2,
    "Complications graves de l’hypercalcémie ?",
    ["Insuffisance rénale aiguë, troubles du rythme, coma, pancréatite"],
    ["Cercle vicieux de la déshydratation", "Digitaliques"],
    "Déshydratation",
    "Complications : déshydratation extracellulaire par polyurie avec insuffisance rénale aiguë fonctionnelle (qui aggrave l’hypercalcémie), troubles du rythme ventriculaire (majorés par les digitaliques), coma, pancréatite aiguë. Chroniques : lithiase calcique, néphrocalcinose, insuffisance rénale chronique.",
    CUEN, saisie=multiple("+Insuffisance rénale aiguë", "+Troubles du rythme ventriculaire", "+Pancréatite aiguë", "+Coma", "Hyperkaliémie", "Tétanie")))
C(Carte("hca-ecg", "268-05", "signes", "ECG de l’hypercalcémie", "multi", 2,
    "Anomalies ECG de l’hypercalcémie ?",
    ["QT court, tachycardie, troubles du rythme"],
    ["Repolarisation accélérée", "Contre-indication des digitaliques"],
    "QT court",
    "ECG : raccourcissement de l’intervalle QT (par raccourcissement du segment ST), tachycardie, troubles de conduction, puis troubles du rythme ventriculaire dans les formes sévères. Les digitaliques sont contre-indiqués (toxicité majorée). L’hypocalcémie donne au contraire un QT long.",
    CUEN, saisie=multiple("+QT raccourci", "+Raccourcissement du segment ST", "+Troubles du rythme ventriculaire", "QT allongé", "Ondes T amples et pointues")))
C(Carte("hca-ecg-tri", "268-05", "signes", "QT court ou long ?", "sort", 2,
    "Range chaque trouble : QT court ou QT long ?",
    ["Hypercalcémie : court ; hypocalcémie : long"],
    ["Calcium et segment ST", "Potassium et onde U"],
    "Calcium",
    "L’hypercalcémie raccourcit le QT (segment ST court) ; l’hypocalcémie l’allonge (segment ST long). L’hypokaliémie et l’hypomagnésémie allongent aussi le QT ; la digoxine le raccourcit (cupule).",
    CUEN, saisie=tri("QT court", "QT long", a=["Hypercalcémie", "Imprégnation digitalique"], b=["Hypocalcémie", "Hypokaliémie"])))

C(Carte("hca-bilan1", "268-06", "biologie", "Bilan de première intention", "multi", 1,
    "Examens de première intention devant une hypercalcémie ?",
    ["Albumine, PTH, phosphatémie, créatinine, 25-OH vitamine D, ECG"],
    ["Dosage hormonal clé", "Calciurie des 24 h"],
    "Orientation étiologique",
    "Première intention : calcémie totale avec albumine ou calcémie ionisée, PTH intacte, phosphatémie, créatinine, ionogramme, 25-OH vitamine D, calciurie des 24 heures, ECG. Selon le contexte : électrophorèse des protéines sériques (myélome), TSH, médicaments. La PTH sépare les causes parathyroïdiennes des autres.",
    CUEN, saisie=multiple("+PTH", "+Phosphatémie", "+Créatinine", "+ECG", "Calcitonine", "Échographie cervicale d’emblée")))
C(Carte("hca-contexte", "268-06", "biologie", "Bilan selon le contexte", "match", 2,
    "Associe chaque contexte à l’examen à ajouter.",
    ["Électrophorèse, TSH, 25-OH D, scanner"],
    ["Orientation clinique", "Myélome chez le sujet âgé"],
    "Contexte",
    "Selon le contexte : douleurs osseuses, anémie ou insuffisance rénale chez un sujet âgé : électrophorèse des protéines sériques et chaînes légères libres (myélome). Prise de vitamine D : 25-OH vitamine D. Signes de thyrotoxicose : TSH. Altération de l’état général chez un fumeur : scanner thoraco-abdomino-pelvien.",
    CUEN, saisie=appariement(("Anémie et insuffisance rénale chez un sujet âgé", "Électrophorèse des protéines"), ("Supplémentation en vitamine D", "25-OH vitamine D"),
                             ("Tremblement et tachycardie", "TSH"), ("Amaigrissement chez un fumeur", "Scanner thoraco-abdomino-pelvien"))))
C(Carte("hca-urgence", "268-06", "prises-en-charge", "Hypercalcémie mal tolérée", "truefalse", 2,
    "Hypercalcémie à 3,8 mmol/L avec confusion : vrai ou faux ?",
    ["Urgence, ECG, hospitalisation"],
    ["Ne pas attendre le bilan étiologique", "Scope"],
    "Urgence",
    "Une hypercalcémie sévère (plus de 3,5 mmol/L) ou symptomatique est une urgence : hospitalisation, ECG et surveillance scopée, bilan de première intention prélevé avant traitement, mais le traitement symptomatique ne doit pas attendre les résultats étiologiques.",
    CUEN, saisie=vrai_faux("V Un ECG est fait en urgence | L’ECG peut attendre", "V L’hospitalisation est nécessaire | Un traitement ambulatoire suffit", "F Le traitement attend le résultat de la PTH | Le traitement n’attend pas le résultat de la PTH",
                           "V La PTH est prélevée avant traitement | La PTH est prélevée après traitement")))

C(Carte("hca-pth-tri", "268-07", "etiologies", "PTH élevée ou basse ?", "sort", 1,
    "Range chaque cause d’hypercalcémie selon la PTH attendue.",
    ["PTH élevée : hyperparathyroïdie ; basse : cancer, vitamine D"],
    ["PTH normale = inadaptée", "Lithium et thiazidiques"],
    "PTH",
    "PTH élevée ou normale (donc inadaptée) : hyperparathyroïdie primaire, hyperparathyroïdie sous lithium, hypercalcémie hypocalciurique familiale (calciurie basse). PTH basse (adaptée) : cancers (métastases osseuses, PTHrP), myélome, intoxication à la vitamine D, granulomatoses, hyperthyroïdie, immobilisation, thiazidiques.",
    CEEDMM, saisie=tri("PTH élevée ou normale", "PTH basse", a=["Adénome parathyroïdien", "Traitement par lithium", "Hypercalcémie hypocalciurique familiale"],
                       b=["Métastases osseuses", "Sarcoïdose", "Intoxication à la vitamine D", "Myélome"])))
C(Carte("hca-hpt", "268-07", "biologie", "Hyperparathyroïdie primaire", "multi", 2,
    "Profil biologique de l’hyperparathyroïdie primaire ?",
    ["Calcium haut, PTH haute ou normale, phosphore bas"],
    ["Calciurie normale ou haute", "Adénome unique"],
    "PTH inadaptée",
    "Hyperparathyroïdie primaire : hypercalcémie avec PTH élevée ou normale (inadaptée), phosphatémie basse ou normale basse, calciurie normale ou élevée. Cause : adénome parathyroïdien unique (environ 85 %), hyperplasie (NEM), rarement carcinome. La calciurie basse oriente vers une hypercalcémie hypocalciurique familiale.",
    SFE, saisie=multiple("+PTH élevée ou normale", "+Phosphatémie basse", "+Calciurie normale ou élevée", "PTH effondrée", "Calciurie effondrée")))
C(Carte("hca-localisation", "268-07", "imagerie", "Localiser l’adénome", "truefalse", 2,
    "Imagerie de l’hyperparathyroïdie primaire : vrai ou faux ?",
    ["Après le diagnostic biologique, avant la chirurgie"],
    ["Échographie cervicale et scintigraphie", "TEP-choline"],
    "Localisation préopératoire",
    "Le diagnostic d’hyperparathyroïdie primaire est biologique. L’imagerie sert seulement à localiser l’adénome avant la chirurgie : échographie cervicale et scintigraphie au sestamibi, ou TEP à la fluorocholine. Une imagerie négative n’élimine pas le diagnostic.",
    SFE, saisie=vrai_faux("V Le diagnostic est biologique | Le diagnostic repose sur l’imagerie", "V L’imagerie précède la chirurgie | L’imagerie n’a pas d’intérêt avant la chirurgie", "F Une scintigraphie négative élimine le diagnostic | Une scintigraphie négative n’élimine pas le diagnostic",
                          "V La TEP à la fluorocholine peut localiser l’adénome | La TEP à la fluorocholine est inutile")))
C(Carte("hca-etio-cancer", "268-07", "biologie", "Bilan d’une PTH basse", "match", 3,
    "Associe chaque piste à l’examen étiologique.",
    ["PTHrP, électrophorèse, 1,25-OH D, scanner"],
    ["PTH basse", "Calcitriol élevé dans la sarcoïdose"],
    "Examen",
    "PTH basse : chercher un cancer (scanner thoraco-abdomino-pelvien, PTHrP, scintigraphie osseuse, mammographie, PSA selon le terrain), un myélome (électrophorèse et immunofixation des protéines sériques, chaînes légères libres), une intoxication à la vitamine D (25-OH D élevée), une granulomatose ou un lymphome (1,25-OH₂ D élevée, scanner thoracique, enzyme de conversion).",
    CEEDMM, saisie=appariement(("Myélome", "Électrophorèse des protéines sériques"), ("Sarcoïdose", "1,25-OH₂ vitamine D"),
                               ("Intoxication à la vitamine D", "25-OH vitamine D"), ("Cancer épidermoïde pulmonaire", "PTHrP"))))

C(Carte("hca-etio", "268-08", "etiologies", "Causes principales", "multi", 1,
    "Deux causes représentant 90 % des hypercalcémies ?",
    ["Hyperparathyroïdie primaire et cancers"],
    ["En ville : cause endocrine", "À l’hôpital : cause tumorale"],
    "90 %",
    "L’hyperparathyroïdie primaire (première cause en ambulatoire) et les cancers (première cause à l’hôpital : métastases osseuses de sein, poumon, rein, prostate, myélome, sécrétion de PTHrP par les carcinomes épidermoïdes et rénaux) représentent environ 90 % des hypercalcémies.",
    CEEDMM, saisie=multiple("+Hyperparathyroïdie primaire", "+Cancers et myélome", "Hypothyroïdie", "Insuffisance rénale chronique", "Ostéoporose")))
C(Carte("hca-medic", "268-08", "medicaments", "Médicaments hypercalcémiants", "multi", 1,
    "Médicaments pouvant causer une hypercalcémie ?",
    ["Thiazidiques, lithium, vitamine D, calcium"],
    ["À arrêter", "Vitamine A"],
    "Thiazidiques",
    "Médicaments : diurétiques thiazidiques (réabsorption tubulaire du calcium), lithium (augmente le seuil de sensibilité au calcium des parathyroïdes), vitamine D et dérivés, calcium, vitamine A et rétinoïdes, tériparatide. Ils doivent être arrêtés devant une hypercalcémie. Le furosémide augmente la calciurie.",
    CEEDMM, saisie=multiple("+Hydrochlorothiazide", "+Lithium", "+Cholécalciférol à forte dose", "Furosémide", "Bisphosphonates")))
C(Carte("hca-arbre", "268-08", "etiologies", "Arbre diagnostique", "order", 2,
    "Ordonne la démarche étiologique d’une hypercalcémie.",
    ["Confirmer, PTH, puis causes selon la PTH"],
    ["Vraie hypercalcémie", "Médicaments"],
    "PTH",
    "Démarche : confirmer une vraie hypercalcémie (calcémie ionisée ou corrigée), chercher un médicament, doser la PTH ; si PTH élevée ou normale : hyperparathyroïdie primaire (calciurie pour éliminer l’hypercalcémie hypocalciurique familiale) ; si PTH basse : cancer, myélome, vitamine D, granulomatose, hyperthyroïdie.",
    CEEDMM, saisie=ordre("Confirmer la calcémie ionisée", "Chercher un médicament en cause", "Doser la PTH", "Explorer selon le niveau de PTH")))
C(Carte("hca-hhf", "268-08", "etiologies", "Hypercalcémie hypocalciurique familiale", "truefalse", 3,
    "Hypercalcémie hypocalciurique familiale : vrai ou faux ?",
    ["Calciurie basse, PTH normale, pas de chirurgie"],
    ["Mutation du récepteur sensible au calcium", "Diagnostic différentiel de l’HPT"],
    "Rapport clairance calcium/créatinine",
    "L’hypercalcémie hypocalciurique familiale (transmission autosomique dominante, mutation du récepteur sensible au calcium CaSR) donne une hypercalcémie modérée asymptomatique, une PTH normale ou un peu élevée et une calciurie basse (rapport de clairance calcium/créatinine inférieur à 0,01). Elle est bénigne et ne relève pas de la chirurgie.",
    SFE, saisie=vrai_faux("V La calciurie est basse | La calciurie est élevée", "F Elle relève d’une parathyroïdectomie | Elle ne relève pas d’une parathyroïdectomie", "V Elle est familiale | Elle est acquise", "V Elle mime une hyperparathyroïdie primaire | Elle se distingue facilement d’une hyperparathyroïdie primaire")))

C(Carte("hca-ttt", "268-09", "prises-en-charge", "Traitement de l’hypercalcémie sévère", "order", 1,
    "Ordonne le traitement d’une hypercalcémie sévère.",
    ["Arrêter, réhydrater, bisphosphonate, cause"],
    ["Sérum salé isotonique", "Délai d’action de 48 h"],
    "Réhydratation",
    "Traitement : hospitalisation et scope, arrêt des médicaments hypercalcémiants (thiazidiques, lithium, vitamine D, calcium, digitaliques), réhydratation par sérum salé isotonique (2 à 4 L/24 h selon la tolérance cardiaque), puis bisphosphonate IV (zolédronate ou pamidronate, adaptés à la fonction rénale, efficaces en 48 à 72 heures), et traitement de la cause.",
    SFR, saisie=ordre("Arrêter les médicaments hypercalcémiants", "Réhydrater par sérum salé isotonique", "Perfuser un bisphosphonate", "Traiter la cause")))
C(Carte("hca-ttt-match", "268-09", "medicaments", "Traitements selon la situation", "match", 2,
    "Associe chaque situation au traitement adapté.",
    ["Bisphosphonate, corticoïdes, dialyse, dénosumab"],
    ["Cause et fonction rénale", "Calcitriol des granulomatoses"],
    "Mécanisme",
    "Hypercalcémie maligne : bisphosphonate IV ou dénosumab (utile en insuffisance rénale). Granulomatose, lymphome, intoxication à la vitamine D : corticoïdes. Insuffisance rénale oligo-anurique ou hypercalcémie menaçante : hémodialyse avec bain pauvre en calcium. Calcitonine : action rapide mais transitoire (échappement en 48 heures).",
    SFR, saisie=appariement(("Métastases osseuses", "Bisphosphonate IV"), ("Sarcoïdose", "Corticoïdes"),
                            ("Anurie et calcémie à 4,2 mmol/L", "Hémodialyse"), ("Insuffisance rénale sévère et cancer", "Dénosumab"))))
C(Carte("hca-furosemide", "268-09", "medicaments", "Diurétiques et hypercalcémie", "truefalse", 2,
    "Hypercalcémie sévère : vrai ou faux ?",
    ["Réhydrater d’abord, furosémide seulement si surcharge"],
    ["Thiazidiques interdits", "Pas de furosémide systématique"],
    "Furosémide",
    "Le furosémide n’est pas systématique : il ne se discute qu’après réhydratation et en cas de surcharge hydrosodée. Les thiazidiques sont contre-indiqués (ils diminuent la calciurie). Les digitaliques sont arrêtés. Une réhydratation trop rapide expose à l’œdème pulmonaire chez l’insuffisant cardiaque.",
    SFR, saisie=vrai_faux("V Le furosémide se discute après réhydratation | Le furosémide est débuté avant la réhydratation", "F Un thiazidique augmente l’élimination du calcium | Un thiazidique diminue l’élimination du calcium", "V Les digitaliques sont arrêtés | Les digitaliques sont poursuivis",
                          "V La réhydratation tient compte du cœur | La réhydratation ignore la fonction cardiaque")))
C(Carte("hca-hpt-ttt", "268-09", "prises-en-charge", "Traitement de l’hyperparathyroïdie", "single", 2,
    "Traitement curatif d’une hyperparathyroïdie primaire par adénome ?",
    ["Parathyroïdectomie"],
    ["Après localisation", "Cinacalcet si inopérable"],
    "Chirurgie",
    "Le seul traitement curatif de l’hyperparathyroïdie primaire est la parathyroïdectomie (exérèse de l’adénome), indiquée si elle est symptomatique, si la calcémie dépasse la normale de plus de 0,25 mmol/L, en cas d’atteinte rénale, osseuse ou chez un sujet de moins de 50 ans. Le cinacalcet (calcimimétique) est réservé aux patients inopérables.",
    SFE, saisie=unique("+Parathyroïdectomie", "Bisphosphonate au long cours", "Thiazidique", "Régime sans calcium strict")))

LOT.combos += [("Hypercalcémie de A à Z", ["hca-norme", "hca-signes", "hca-bilan1", "hca-pth-tri", "hca-ttt"])]

# --- variantes 2026-12 ---
C(Carte("hca-v-corr", "268-02", "biologie", "Identifier une hypercalcémie", "single", 6,
    "Calcémie totale 2,70 mmol/L, albumine 25 g/L. Calcémie corrigée ?",
    ["3,00 mmol/L"],
    ["Albumine", "Formule", "Protéines"],
    "Correction",
    "Hypercalcémie : calcémie totale > 2,60 mmol/L, à corriger selon l’albumine (Ca corrigée = Ca + 0,02 × (40 − albumine en g/L)) ou par le calcium ionisé (> 1,32 mmol/L). Toujours contrôler un résultat isolé.",
    CUEN, saisie=unique("+3,00 mmol/L", "2,40 mmol/L", "2,70 mmol/L", "3,50 mmol/L")))
C(Carte("hca-v-ecg", "268-04", "signes", "Signes de l’hypercalcémie", "single", 6,
    "Hypercalcémie sévère : anomalie ECG typique ?",
    ["QT raccourci"],
    ["Repolarisation", "Arythmie", "Digitaliques"],
    "Électrocardiogramme",
    "Signes de l’hypercalcémie : asthénie, polyuro-polydipsie, constipation, nausées, douleurs abdominales, confusion jusqu’au coma, déshydratation ; ECG : raccourcissement du QT, troubles du rythme ; complications : insuffisance rénale aiguë, pancréatite, lithiases.",
    CEEDMM, saisie=unique("+QT raccourci", "QT allongé", "Onde U", "Bloc AV")))
C(Carte("hca-w-id1", "268-02", "seuils", "Identifier une hypercalcémie", "single", 6,
    "Hypercalcémie : seuil de calcémie totale ?",
    ["> 2,60 mmol/L"],
    ["Calcium", "Albumine", "Correction"],
    "Seuil",
    "Hypercalcémie : calcémie totale > 2,60 mmol/L (ou calcémie ionisée > 1,30 mmol/L), à corriger selon l’albuminémie ; sévère si > 3,5 mmol/L ou mal tolérée.",
    CUEN, saisie=unique("+> 2,60 mmol/L", "> 2,20 mmol/L", "> 4,00 mmol/L à jeun", "> 1,30 mmol/L en calcémie totale")))
C(Carte("hca-w-id2", "268-02", "biologie", "Identifier une hypercalcémie", "single", 6,
    "Calcémie totale élevée avec albumine très élevée : examen à demander ?",
    ["Calcémie ionisée"],
    ["Fausse hypercalcémie", "Hémoconcentration", "Protéines"],
    "Confirmation",
    "Une hyperalbuminémie (déshydratation) ou une hyperprotidémie (myélome) peut élever la calcémie totale sans hypercalcémie vraie : vérifier par la calcémie ionisée ou la calcémie corrigée.",
    CUEN, saisie=unique("+Calcémie ionisée", "Phosphorémie", "Dosage de la magnésémie", "Dosage de la vitamine D3")))
C(Carte("hca-w-cli1", "268-04", "signes", "Signes cliniques", "single", 6,
    "Hypercalcémie : signe digestif ?",
    ["Constipation"],
    ["Transit", "Nausées", "Pancréatite"],
    "Signes digestifs",
    "Signes de l’hypercalcémie : digestifs (nausées, vomissements, constipation, douleurs, pancréatite), neuropsychiques (asthénie, confusion, coma), rénaux (polyuro-polydipsie, déshydratation, lithiase, insuffisance rénale), cardiaques (QT court, troubles du rythme).",
    CEEDMM, saisie=unique("+Constipation", "Diarrhée", "Hématémèse", "Ictère")))
C(Carte("hca-w-cli2", "268-04", "signes", "Signes cliniques", "single", 6,
    "Hypercalcémie : mécanisme du syndrome polyuro-polydipsique ?",
    ["Diabète insipide néphrogénique"],
    ["Rein", "Concentration urinaire", "Déshydratation"],
    "Mécanisme rénal",
    "L’hypercalcémie diminue le pouvoir de concentration des urines (diabète insipide néphrogénique) : polyurie, polydipsie, déshydratation extracellulaire qui aggrave l’hypercalcémie (cercle vicieux) ; risque d’insuffisance rénale fonctionnelle.",
    CUEN, saisie=unique("+Diabète insipide néphrogénique", "Hyperglycémie", "Potomanie", "Diabète insipide central")))
C(Carte("hca-w-ex1", "268-06", "biologie", "Examens de première intention", "single", 6,
    "Hypercalcémie : dosage hormonal clé de première intention ?",
    ["PTH"],
    ["Parathyroïde", "Orientation", "Dépendante"],
    "Hormone clé",
    "Démarche : PTH en premier. PTH élevée ou inadaptée (normale) : hyperparathyroïdie primaire. PTH basse : causes non parathyroïdiennes (cancers, myélome, vitamine D, granulomatoses) → électrophorèse des protéines, PTHrp, 25-OH et 1,25-OH vitamine D, imagerie.",
    CEEDMM, saisie=unique("+PTH", "TSH", "Cortisol", "Hormone de croissance")))
C(Carte("hca-w-ex2", "268-06", "biologie", "Examens de première intention", "single", 6,
    "Hypercalcémie à PTH basse : examen orientant vers un myélome ?",
    ["Électrophorèse des protéines sériques"],
    ["Pic monoclonal", "Immunofixation", "Chaînes légères"],
    "Orientation",
    "Hypercalcémie avec PTH basse : rechercher un cancer (métastases osseuses, PTHrp) ou un myélome (électrophorèse et immunofixation des protéines sériques, chaînes légères libres), une intoxication à la vitamine D, une granulomatose.",
    CEEDMM, saisie=unique("+Électrophorèse des protéines sériques", "Calciurie des 24 h", "Échographie cervicale", "Scintigraphie au sestamibi")))
C(Carte("hca-w-norm1", "268-01", "seuils", "Normes de la calcémie", "single", 6,
    "Calcémie totale normale de l’adulte ?",
    ["2,20 à 2,60 mmol/L"],
    ["Plasma", "Normes", "Laboratoire"],
    "Valeurs de référence",
    "Calcémie totale normale : 2,20-2,60 mmol/L (88-104 mg/L). Calcémie ionisée : 1,15-1,30 mmol/L (≈ 50 % du calcium total). Calcémie corrigée = calcémie mesurée + 0,02 × (40 − albuminémie en g/L).",
    CUEN, saisie=unique("+2,20 à 2,60 mmol/L", "1,15 à 1,30 mmol/L", "3,00 à 3,50 mmol/L", "0,80 à 1,50 mmol/L")))
C(Carte("hca-w-norm2", "268-01", "seuils", "Normes de la calcémie", "single", 6,
    "Calcémie ionisée normale ?",
    ["1,15 à 1,30 mmol/L"],
    ["Fraction libre", "Active", "Gaz du sang"],
    "Fraction active",
    "La calcémie ionisée (fraction libre, biologiquement active) représente ≈ 50 % du calcium total ; normale 1,15-1,30 mmol/L ; diminue en alcalose (liaison accrue à l’albumine), augmente en acidose.",
    CUEN, saisie=unique("+1,15 à 1,30 mmol/L", "2,20 à 2,60 mmol/L", "0,50 à 0,70 mmol/L", "1,80 à 2,00 mmol/L")))
C(Carte("hca-w-ttt1", "268-09", "prises-en-charge", "Hypercalcémie sévère", "single", 6,
    "Hypercalcémie sévère : premier traitement ?",
    ["Réhydratation par sérum salé"],
    ["Volémie", "Calciurèse", "IV"],
    "Base du traitement",
    "Hypercalcémie sévère : réhydratation IV par sérum salé isotonique (restaure la volémie et la calciurèse), bisphosphonate IV (zolédronate, action en 48-72 h) ou dénosumab, corticoïdes si granulomatose ou hémopathie, dialyse si insuffisance rénale sévère ; arrêt des médicaments hypercalcémiants.",
    SFR, saisie=unique("+Réhydratation par sérum salé", "Furosémide d’emblée", "Restriction hydrique de 500 mL", "Supplémentation en vitamine D")))
C(Carte("hca-w-ttt2", "268-09", "medicaments", "Hypercalcémie sévère", "single", 6,
    "Hypercalcémie maligne : délai d’action des bisphosphonates IV ?",
    ["48 à 72 heures"],
    ["Résorption osseuse", "Zolédronate", "Ostéoclastes"],
    "Délai",
    "Bisphosphonates IV (zolédronate, pamidronate) : inhibent la résorption ostéoclastique, efficaces en 48-72 h, durée 2-4 semaines ; adapter à la fonction rénale. Le furosémide n’est utilisé qu’après correction de la volémie, en cas de surcharge.",
    SFR, saisie=unique("+48 à 72 heures", "15 minutes", "3 semaines", "Six mois")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("hca-x-re1", "268-04", "mecanismes", "Hypercalcémie et rein", "order", 5,
    "Hypercalcémie : ordonne le cercle vicieux rénal.",
    ["Défaut de concentration des urines"],
    ["Polyurie", "Volume", "Filtration"],
    "Physiopathologie",
    "L’hypercalcémie diminue le pouvoir de concentration des urines (diabète insipide néphrogénique) : polyurie, déshydratation extracellulaire, insuffisance rénale aiguë fonctionnelle, baisse de l’excrétion du calcium qui aggrave l’hypercalcémie (cercle vicieux).",
    CUEN, saisie=ordre("Défaut de concentration des urines", "Polyurie", "Déshydratation extracellulaire", "Insuffisance rénale fonctionnelle")))
C(Carte("hca-x-re2", "268-04", "complications", "Hypercalcémie et rein", "truefalse", 5,
    "Hypercalcémie et rein : vrai ou faux ?",
    ["Vrai"],
    ["Urines", "Volume", "Lithiase"],
    "Retentissement rénal",
    "L’hypercalcémie provoque une polyurie par diabète insipide néphrogénique, une déshydratation extracellulaire avec insuffisance rénale fonctionnelle, et à long terme lithiase calcique et néphrocalcinose.",
    CUEN, saisie=vrai_faux("V Elle donne une polyurie | Elle donne une oligurie d’emblée",
                         "V La déshydratation aggrave l’hypercalcémie | La déshydratation corrige l’hypercalcémie",
                         "V Elle favorise la lithiase calcique | Elle protège de la lithiase calcique")))
C(Carte("hca-x-si1", "268-04", "signes", "Signes de l’hypercalcémie", "sort", 5,
    "Range chaque signe de l’hypercalcémie selon l’appareil concerné.",
    ["Constipation"],
    ["Digestif", "Neuropsychique"],
    "Sémiologie",
    "Signes de l’hypercalcémie : généraux (asthénie, anorexie), digestifs (constipation, nausées, vomissements, douleurs abdominales, pancréatite), neuropsychiques (confusion, troubles de l’humeur, coma), rénaux (polyurie), cardiaques (QT court). Une hypercalcémie modérée est souvent asymptomatique.",
    CEEDMM, saisie=tri("Digestif", "Neuropsychique", a=("Constipation", "Nausées", "Douleurs abdominales"), b=("Confusion", "Somnolence", "Troubles de l’humeur"))))
C(Carte("hca-x-ca1", "268-04", "medicaments", "Hypercalcémie et cœur", "single", 5,
    "Hypercalcémie : médicament cardiaque dont la toxicité est majorée ?",
    ["Digoxine"],
    ["Rythme", "Glycoside", "Interaction"],
    "Interaction",
    "L’hypercalcémie raccourcit le QT et expose à des troubles du rythme, majorés par les digitaliques (digoxine) : surveillance ECG et prudence.",
    CEEDMM, saisie=unique("+Digoxine", "Amlodipine", "Furosémide", "Atorvastatine")))
C(Carte("hca-x-as1", "268-04", "signes", "Hypercalcémie modérée", "single", 4,
    "Hypercalcémie à 2,70 mmol/L découverte fortuitement : présentation la plus fréquente ?",
    ["Asymptomatique"],
    ["Bilan", "Fortuit", "Modérée"],
    "Forme modérée",
    "Une hypercalcémie modérée est souvent asymptomatique, découverte sur un bilan systématique (hyperparathyroïdie primaire surtout) ; les signes apparaissent surtout au-delà de 3 mmol/L ou en cas d’installation rapide.",
    CEEDMM, saisie=unique("+Asymptomatique", "Coma", "Arrêt cardiaque", "Pancréatite aiguë")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("hca-y-tt1", "268-09", "medicaments", "Traitements de l’hypercalcémie", "truefalse", 5,
    "Traitement de l’hypercalcémie sévère : vrai ou faux ?",
    ["Vrai"],
    ["Volémie", "Thiazidiques", "Ostéoclastes"],
    "Principes",
    "Réhydratation par sérum salé (prudente chez l’insuffisant cardiaque, risque d’œdème pulmonaire) ; le furosémide n’est utilisé qu’après correction de la volémie ; les thiazidiques sont contre-indiqués ; les bisphosphonates inhibent la résorption ostéoclastique (action en 48-72 h) ; la calcitonine a une action rapide mais transitoire.",
    CUEN, saisie=vrai_faux("V Les thiazidiques sont contre-indiqués | Les thiazidiques sont le traitement de choix",
                         "V Les bisphosphonates inhibent les ostéoclastes | Les bisphosphonates stimulent les ostéoclastes",
                         "V La calcitonine agit vite mais brièvement | La calcitonine agit lentement mais durablement")))
C(Carte("hca-y-tt2", "268-09", "medicaments", "Corticoïdes et hypercalcémie", "single", 5,
    "Hypercalcémie par intoxication à la vitamine D : traitement spécifique ?",
    ["Corticoïdes"],
    ["Calcitriol", "Granulomatose", "Absorption"],
    "Cause",
    "Les corticoïdes sont efficaces dans les hypercalcémies liées au calcitriol : intoxication à la vitamine D, granulomatoses (sarcoïdose), certains lymphomes.",
    SFE, saisie=unique("+Corticoïdes", "Thiazidiques", "Calcium oral", "Vitamine D en bolus")))
C(Carte("hca-y-tt3", "268-09", "prises-en-charge", "Hyperparathyroïdie primaire", "multi", 5,
    "Hyperparathyroïdie primaire : indications de la chirurgie ?",
    ["Forme symptomatique", "Âge de moins de 50 ans", "Calcémie > normale + 0,25 mmol/L", "Ostéoporose ou lithiase"],
    ["Âge", "Os", "Rein"],
    "Parathyroïdectomie",
    "La parathyroïdectomie (exérèse de l’adénome) est indiquée si elle est symptomatique, ou chez un sujet de moins de 50 ans, si la calcémie dépasse la normale de plus de 0,25 mmol/L, en cas d’ostéoporose, de lithiase ou d’insuffisance rénale.",
    SFE, saisie=multiple("+Forme symptomatique", "+Âge de moins de 50 ans", "+Calcémie > normale + 0,25 mmol/L", "+Ostéoporose ou lithiase", "Calcémie normale", "Âge de plus de 90 ans isolé")))
C(Carte("hca-y-bi1", "268-06", "biologie", "Calcémie corrigée et ionisée", "truefalse", 4,
    "Confirmation d’une hypercalcémie : vrai ou faux ?",
    ["Vrai"],
    ["Protéines", "Ionisé", "Avant traitement"],
    "Confirmation",
    "Bilan de première intention prélevé avant traitement : calcémie totale avec albumine (calcémie corrigée) ou calcémie ionisée, PTH, phosphatémie, créatinine, 25-OH vitamine D, calciurie des 24 heures. La PTH sépare les causes parathyroïdiennes des autres.",
    CEEDMM, saisie=vrai_faux("V L’albumine est dosée avec la calcémie | L’albumine est inutile pour interpréter la calcémie",
                           "V Le bilan est prélevé avant traitement | Le bilan est prélevé après les bisphosphonates",
                           "V La PTH sépare les causes parathyroïdiennes des autres | La PTH est inutile au diagnostic étiologique")))
C(Carte("hca-y-bi2", "268-06", "biologie", "Hypercalcémie et myélome", "multi", 5,
    "Hypercalcémie à PTH basse, douleurs osseuses : examens orientant vers un myélome ?",
    ["Électrophorèse des protéines", "Immunofixation", "Chaînes légères libres"],
    ["Monoclonal", "Plasmocytes", "Sérum"],
    "Myélome",
    "Hypercalcémie avec douleurs osseuses chez le sujet âgé : électrophorèse et immunofixation des protéines sériques, chaînes légères libres, puis myélogramme.",
    CEEDMM, saisie=multiple("+Électrophorèse des protéines", "+Immunofixation", "+Chaînes légères libres", "Dosage isolé de la TSH", "Sérologie VIH")))
C(Carte("hca-y-bi3", "268-06", "imagerie", "Hypercalcémie du fumeur", "single", 5,
    "Hypercalcémie à PTH basse avec altération de l’état général chez un fumeur : examen ?",
    ["Scanner thoraco-abdomino-pelvien"],
    ["Tabac", "Cancer", "Métastases"],
    "Néoplasie",
    "Altération de l’état général chez un fumeur avec hypercalcémie non parathyroïdienne : rechercher un cancer (PTHrP, métastases osseuses) par scanner thoraco-abdomino-pelvien.",
    SFR, saisie=unique("+Scanner thoraco-abdomino-pelvien", "Scintigraphie parathyroïdienne", "Échographie cervicale et thyroïdienne", "Densitométrie osseuse du rachis et des hanches")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("hca-z-et1", "268-08", "etiologies", "Arbre selon la PTH", "sort", 5,
    "Hypercalcémie : PTH élevée ou inadaptée, ou PTH basse ?",
    ["PTH élevée : hyperparathyroïdie, lithium, HHF ; PTH basse : cancers, vitamine D, granulomatoses"],
    ["Parathyroïde", "Freinée", "Origine"],
    "Arbre",
    "PTH élevée ou normale (inadaptée) : hyperparathyroïdie primaire (première cause en ambulatoire), lithium, hypercalcémie hypocalciurique familiale. PTH basse : cancers (métastases osseuses, PTHrP des carcinomes épidermoïdes, myélome), intoxication à la vitamine D, granulomatoses, immobilisation.",
    CEEDMM, saisie=tri("PTH élevée ou inadaptée", "PTH basse",
                       a=("Adénome parathyroïdien", "Traitement par lithium", "Hypercalcémie hypocalciurique familiale"),
                       b=("Myélome", "Carcinome épidermoïde sécrétant la PTHrP", "Sarcoïdose", "Intoxication à la vitamine D"))))
C(Carte("hca-z-et2", "268-08", "etiologies", "HHF", "single", 6,
    "Hypercalcémie modérée asymptomatique, rapport de clairance calcium/créatinine < 0,01 : diagnostic ?",
    ["Hypercalcémie hypocalciurique familiale"],
    ["CaSR", "Héréditaire", "Calciurie"],
    "Diagnostic",
    "L’hypercalcémie hypocalciurique familiale (mutation du récepteur sensible au calcium CaSR, qui augmente le seuil de sensibilité au calcium des parathyroïdes) donne une hypercalcémie modérée asymptomatique avec rapport de clairance calcium/créatinine < 0,01 ; pas de chirurgie.",
    CEEDMM, saisie=unique("+Hypercalcémie hypocalciurique familiale", "Hyperparathyroïdie primaire", "Métastases osseuses diffuses", "Intoxication à la vitamine D")))
C(Carte("hca-z-et3", "268-08", "mecanismes", "PTHrP", "single", 5,
    "Hypercalcémie avec PTH basse chez un fumeur, sans métastase osseuse : mécanisme ?",
    ["Sécrétion de PTHrP"],
    ["Paranéoplasique", "Épidermoïde", "Peptide"],
    "Mécanisme",
    "Les carcinomes épidermoïdes (poumon, ORL, œsophage) peuvent sécréter de la PTHrP, responsable d’une hypercalcémie humorale paranéoplasique avec PTH freinée.",
    CUEN, saisie=unique("+Sécrétion de PTHrP", "Adénome parathyroïdien", "Excès d’apport calcique", "Insuffisance surrénale")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("hca-u-sig1", "268-04", "signes", "Hypercalcémie", "truefalse", 5,
    "Signes de l’hypercalcémie : vrai ou faux ?",
    ["Surtout > 3 mmol/L, cercle vicieux"],
    ["Polyurie", "Digoxine", "Déshydratation"],
    "Clinique",
    "Les signes de l’hypercalcémie apparaissent surtout au-delà de 3 mmol/L (souvent découverte sur un bilan systématique) : digestifs, neuropsychiques, polyuro-polydipsie ; troubles du rythme majorés par les digitaliques ; la déshydratation baisse l’excrétion du calcium, ce qui aggrave l’hypercalcémie (cercle vicieux).",
    CUEN, saisie=vrai_faux("V Les signes apparaissent surtout au-delà de 3 mmol/L | Les signes apparaissent dès 2,40 mmol/L",
                           "V Les digitaliques majorent le risque rythmique | Les digitaliques protègent du risque rythmique",
                           "V La déshydratation aggrave l’hypercalcémie | La déshydratation corrige l’hypercalcémie")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("hca-q-norm1", "268-01", "mecanismes", "Calcémie corrigée", "single", 5,
    "Hypoalbuminémie : calcul de la calcémie corrigée ?",
    ["Ca + 0,02 × (40 − albumine)"],
    ["Protéines", "Correction", "g/L"],
    "Formule",
    "Calcémie totale normale 2,20-2,60 mmol/L ; calcémie ionisée 1,15-1,30 mmol/L (≈ 50 % du calcium total) ; calcémie corrigée = calcémie mesurée + 0,02 × (40 − albuminémie en g/L) ; l’acidose augmente la fraction ionisée, l’alcalose la diminue.",
    CUEN, saisie=unique("+Ca + 0,02 × (40 − albumine)", "Ca − 0,02 × (40 − albumine)", "Ca × albumine / 40", "Ca + 0,2 × albumine")))
C(Carte("hca-q-norm2", "268-01", "mecanismes", "pH et calcium ionisé", "single", 6,
    "Alcalose respiratoire aiguë : effet sur la calcémie ionisée ?",
    ["Diminution"],
    ["Liaison", "Albumine", "Tétanie"],
    "Mécanisme",
    "L’alcalose augmente la liaison du calcium à l’albumine et diminue la fraction ionisée (paresthésies, tétanie de la crise d’angoisse avec hyperventilation) ; l’acidose l’augmente.",
    SFE, saisie=unique("+Diminution", "Augmentation", "Effet négligeable", "Doublement")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("hca-j-id3", "268-02", "biologie", "Fausse hypercalcémie", "single", 5,
    "Calcémie totale élevée, ionisée normale, myélome connu : explication ?",
    ["Paraprotéine liant le calcium"],
    ["Fraction ionisée", "Pic monoclonal"],
    "Piège",
    "Une hyperprotidémie (paraprotéine, hémoconcentration) peut élever la calcémie totale sans hypercalcémie vraie ; la calcémie ionisée tranche. À l’inverse l’hypoalbuminémie masque une hypercalcémie (calcémie corrigée).",
    CUEN, saisie=unique("+Paraprotéine liant le calcium", "Hyperparathyroïdie primaire", "Ostéolyse diffuse des métastases", "Hypoalbuminémie sévère associée")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("hca-n-mec1", "268-03", "mecanismes", "Mécanismes des hypercalcémies", "match", 5,
    "Associer cause d’hypercalcémie et mécanisme",
    ["Associer"],
    ["Os", "Rein"],
    "Mécanismes",
    "Trois mécanismes : résorption osseuse accrue (hyperparathyroïdie, métastases, myélome, PTHrP), absorption digestive accrue (intoxication à la vitamine D, production de calcitriol par les granulomatoses), diminution de l’excrétion rénale (thiazidiques, hypercalcémie hypocalciurique familiale). La déshydratation entretient le cercle vicieux.",
    CUEN, saisie=appariement(("Métastases osseuses", "Résorption osseuse"), ("Sarcoïdose", "Calcitriol"), ("Thiazidiques", "Réabsorption rénale"))))
C(Carte("hca-n-mec2", "268-03", "mecanismes", "Hypercalcémie et déshydratation", "single", 5,
    "Hypercalcémie : pourquoi la déshydratation l’aggrave ?",
    ["Moins d’excrétion rénale"],
    ["Polyurie", "Cercle vicieux"],
    "Mécanisme",
    "L’hypercalcémie entraîne une polyurie (diabète insipide néphrogénique) et une déshydratation, qui diminue l’excrétion rénale du calcium : cercle vicieux, d’où l’hydratation en premier.",
    CUEN, saisie=unique("+Moins d’excrétion rénale", "Plus d’absorption digestive", "Plus de PTH", "Plus de calcitriol")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("hca-t-ecg1", "268-05", "medicaments", "Hypercalcémie et digitaliques", "single", 4,
    "Hypercalcémie : médicament contre-indiqué ?",
    ["Digitaliques"],
    ["Toxicité", "Rythme"],
    "ECG",
    "ECG de l’hypercalcémie : QT raccourci, troubles du rythme ; les digitaliques sont contre-indiqués (toxicité majorée). L’hypocalcémie, l’hypokaliémie et l’hypomagnésémie allongent aussi le QT.",
    CUEN, saisie=unique("+Digitaliques", "Paracétamol", "Héparine calcique", "Amoxicilline")))
C(Carte("hca-t-ecg2", "268-05", "signes", "QT et ions", "match", 4,
    "Effet sur le QT ?",
    ["Appariement"],
    ["Électrolytes", "Repolarisation"],
    "ECG",
    "Hypercalcémie : QT court. Hypocalcémie, hypokaliémie et hypomagnésémie : QT allongé ; hyperkaliémie : ondes T amples et pointues.",
    CUEN, saisie=appariement(("Hypercalcémie", "QT court"), ("Hypocalcémie", "QT long"), ("Hyperkaliémie", "Ondes T pointues"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("hca-o-bil1", "268-07", "biologie", "Hypercalcémie à PTH basse : bilan", "multiple", 4,
    "Hypercalcémie avec PTH basse : examens ?",
    ["Électrophorèse et chaînes légères", "Scanner thoraco-abdomino-pelvien", "Enzyme de conversion", "PTHrp"],
    ["Néoplasie", "Granulomatose"],
    "Bilan",
    "PTH basse (hypercalcémie non parathyroïdienne) : électrophorèse des protides et chaînes légères libres (myélome), scanner thoraco-abdomino-pelvien (métastases), PTHrp, calcitriol, enzyme de conversion (sarcoïdose), TSH. PTH normale ou élevée, donc inadaptée : hyperparathyroïdie primaire (adénome, rarement carcinome), échographie cervicale et scintigraphie.",
    SFE, saisie=multiple("+Électrophorèse et chaînes légères", "+Scanner thoraco-abdomino-pelvien", "+Enzyme de conversion", "+PTHrp", "Échographie cervicale en premier", "Scintigraphie au sestamibi")))
C(Carte("hca-o-bil2", "268-07", "imagerie", "Hyperparathyroïdie primaire : imagerie", "unique", 3,
    "Hyperparathyroïdie primaire : but de l’échographie cervicale ?",
    ["Localiser avant chirurgie"],
    ["Adénome", "Parathyroïde"],
    "Localisation",
    "Le diagnostic d’hyperparathyroïdie est biologique (PTH inadaptée) ; échographie cervicale et scintigraphie (sestamibi, TEP-choline) servent à localiser la lésion avant la chirurgie, pas au diagnostic.",
    CEEDMM, saisie=unique("+Localiser avant chirurgie", "Poser le diagnostic", "Dépister un myélome à chaînes légères", "Mesurer la calcémie")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("hca-c-nor1", "268-01", "seuils", "Normes de la calcémie", "match", 2,
    "Paramètre calcique et norme : appariez.",
    ["Appariement"],
    ["Calcium", "Biologie"],
    "Normes",
    "Calcémie totale normale : 2,20-2,60 mmol/L. Calcium ionisé : 1,15-1,30 mmol/L, ≈ 50 % du calcium total, à préférer en cas d’hypo- ou d’hyperalbuminémie ou de trouble acido-basique.",
    CUEN, saisie=appariement(("Calcémie totale", "2,20 à 2,60 mmol/L"), ("Calcium ionisé", "1,15 à 1,30 mmol/L"), ("Fraction ionisée", "≈ 50 % du total"))))
C(Carte("hca-c-nor2", "268-01", "mecanismes", "pH et calcium ionisé", "truefalse", 3,
    "Calcium ionisé et équilibre acido-basique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["pH", "Albumine"],
    "Physiologie",
    "L’alcalose augmente la liaison du calcium à l’albumine et diminue le calcium ionisé (tétanie de la crise d’angoisse avec hyperventilation) ; l’acidose augmente la fraction ionisée.",
    CUEN, saisie=vrai_faux("V Alcalose : calcium ionisé abaissé | Alcalose : calcium ionisé augmenté", "V Acidose : fraction ionisée augmentée | Acidose : fraction ionisée abaissée", "V Hyperventilation : tétanie possible | Hyperventilation : hypercalcémie")))
C(Carte("hca-c-nor3", "268-01", "biologie", "Calcium ionisé ou total", "unique", 3,
    "Hypoalbuminémie sévère : dosage calcique à privilégier ?",
    ["Calcium ionisé"],
    ["Albumine", "Correction"],
    "Choix",
    "Le calcium ionisé doit être préféré en cas d’hypo- ou d’hyperalbuminémie ou de trouble acido-basique ; à défaut, calcémie corrigée.",
    CUEN, saisie=unique("+Calcium ionisé", "Calciurie des 24 h", "Phosphatémie", "PTH")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("hca-p-eti1", "268-08", "etiologies", "Causes d’hypercalcémie", "match", 3,
    "Profil biologique et cause d’hypercalcémie : appariez.",
    ["Appariement"],
    ["Calcium", "Parathormone"],
    "Arbre diagnostique",
    "PTH élevée ou inadaptée : hyperparathyroïdie primaire, première cause en ambulatoire. PTH freinée et PTHrp élevée : hypercalcémie humorale paranéoplasique. PTH freinée avec lésions osseuses : métastases osseuses (sein, poumon, rein) ou myélome. Calciurie basse, PTH normale : hypercalcémie hypocalciurique familiale (mutation du CaSR qui augmente le seuil de sensibilité au calcium). Ces causes représentent environ 90 % des hypercalcémies (hyperparathyroïdie et cancers).",
    CEEDMM, saisie=appariement(("PTH élevée", "Hyperparathyroïdie primaire"), ("PTHrp élevée", "Hypercalcémie paranéoplasique"), ("Calciurie effondrée familiale", "Mutation du CaSR"))))
C(Carte("hca-p-eti2", "268-08", "etiologies", "Hypercalcémie hypocalciurique familiale", "unique", 4,
    "Hypercalcémie hypocalciurique familiale : mécanisme ?",
    ["Mutation du récepteur sensible au calcium"],
    ["Parathyroïdes", "Génétique"],
    "Mécanisme",
    "La mutation inactivatrice du récepteur sensible au calcium (CaSR) augmente le seuil de sensibilité au calcium des parathyroïdes : hypercalcémie modérée, calciurie basse, PTH normale ; pas de chirurgie.",
    SFE, saisie=unique("+Mutation du récepteur sensible au calcium", "Sécrétion de PTHrp", "Excès de vitamine D", "Adénome parathyroïdien unique")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("hca-z2-sev1", "268-06", "seuils", "Hypercalcémie sévère", "unique", 2,
    "Hypercalcémie sévère : seuil de calcémie ?",
    ["Plus de 3,5 mmol/L"],
    ["Calcium", "Urgence"],
    "Seuil",
    "Une hypercalcémie sévère (plus de 3,5 mmol/L) ou symptomatique impose hospitalisation, ECG et surveillance scopée ; bilan : PTH, phosphatémie, créatinine, 25-OH D, électrophorèse des protéines si sujet âgé avec douleurs osseuses, scanner si altération de l’état général chez un fumeur ; calciurie des 24 heures.",
    CUEN, saisie=unique("+Plus de 3,5 mmol/L", "Plus de 2,2 mmol/L", "Plus de 2,6 mmol/L", "Plus de 1,5 mmol/L")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("hca-r3-ion1", "268-02", "seuils", "Hypercalcémie : calcium ionisé", "unique", 2,
    "Hypercalcémie : seuil de calcium ionisé ?",
    ["> 1,32 mmol/L"],
    ["Calcium", "Biologie"],
    "Seuil",
    "Hypercalcémie : calcémie totale > 2,60 mmol/L ou calcium ionisé > 1,32 mmol/L ; corriger selon l’albumine ; une hyperprotidémie (myélome) peut élever la calcémie totale sans hypercalcémie vraie ; toujours contrôler un résultat isolé ; retentissement : déshydratation, insuffisance rénale, troubles du rythme.",
    CUEN, saisie=unique("+> 1,32 mmol/L", "> 2,60 mmol/L", "> 1,00 mmol/L", "> 3,50 mmol/L")))
C(Carte("hca-r3-pthrp1", "268-06", "biologie", "Hypercalcémie du fumeur", "unique", 2,
    "Hypercalcémie à PTH basse chez un fumeur amaigri : dosage orientant ?",
    ["PTHrp"],
    ["Calcium", "Cancer"],
    "Dosage",
    "Examens de première intention devant une hypercalcémie : PTH, phosphatémie, créatininémie, 25-OH vitamine D, électrophorèse des protéines, calciurie des 24 heures ; altération de l’état général chez un fumeur avec hypercalcémie non parathyroïdienne : PTHrp (cancer bronchique épidermoïde) ; une hypercalcémie sévère ou symptomatique impose hospitalisation.",
    CUEN, saisie=unique("+PTHrp", "Calcitonine", "Rénine", "Cortisol libre urinaire")))
C(Carte("hca-r3-amb1", "268-08", "etiologies", "Hypercalcémie : cause ambulatoire", "unique", 2,
    "Hypercalcémie : première cause en ambulatoire ?",
    ["Hyperparathyroïdie primaire"],
    ["Calcium", "Parathyroïde"],
    "Cause",
    "Étiologies des hypercalcémies : hyperparathyroïdie primaire (première cause en ambulatoire, PTH élevée ou inadaptée), cancers (première cause à l’hôpital : métastases osseuses de sein, prostate, poumon, rein ; myélome ; PTHrp responsable d’une hypercalcémie humorale paranéoplasique avec PTH freinée), granulomatoses, vitamine D, thiazidiques (réabsorption tubulaire du calcium), immobilisation.",
    CUEN, saisie=unique("+Hyperparathyroïdie primaire", "Myélome", "Sarcoïdose", "Intoxication à la vitamine D")))
C(Carte("hca-r3-alc1", "268-01", "mecanismes", "Alcalose et calcium ionisé", "unique", 2,
    "Alcalose : effet sur le calcium ionisé ?",
    ["Diminution"],
    ["Calcium", "pH"],
    "Mécanisme",
    "Calcémie totale normale 2,20-2,60 mmol/L, calcium ionisé 1,15-1,32 mmol/L ; le calcium ionisé doit être préféré en cas d’hypo- ou d’hyperalbuminémie et de trouble acido-basique : l’alcalose diminue le calcium ionisé (liaison accrue à l’albumine, d’où tétanie lors de l’hyperventilation), l’acidose l’augmente.",
    CUEN, saisie=unique("+Diminution", "Augmentation par libération du calcium osseux", "Aucun effet", "Effondrement de la calcémie totale")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("hca-s3-fur1", "268-09", "medicaments", "Hypercalcémie : furosémide", "unique", 2,
    "Hypercalcémie sévère : place du furosémide ?",
    ["Seulement après correction de la volémie"],
    ["Calcium", "Diurétique"],
    "Furosémide",
    "Hypercalcémie sévère : réhydratation par sérum salé isotonique (une réhydratation trop rapide expose à l’œdème pulmonaire chez l’insuffisant cardiaque), bisphosphonate IV (action en 48-72 h), la calcitonine a une action rapide mais transitoire ; le furosémide n’est utilisé qu’après correction de la volémie, en cas de surcharge ; dialyse si insuffisance rénale sévère.",
    CUEN, saisie=unique("+Seulement après correction de la volémie", "À forte dose d’emblée avant toute réhydratation", "En première intention", "Jamais")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("hca-ov4-hpt1", "268-08", "maladies", "Hypercalcémie, PTH normale et phosphatémie basse : hyperparathyroïdie primaire", "unique", 5,
    "Calcémie à {2,68-2,85} mmol/L, PTH normale, phosphatémie basse : diagnostic ?",
    ["Hyperparathyroïdie primaire probable"],
    ["PTH inadaptée à la calcémie", "Hypophosphatémie"],
    "PTH non freinée",
    "Face à une hypercalcémie, une PTH normale est inadaptée, car elle devrait être freinée : avec une phosphatémie basse, c’est le profil de l’hyperparathyroïdie primaire, première cause d’hypercalcémie en ambulatoire, due le plus souvent à un adénome. Doser la calciurie pour écarter une hypercalcémie hypocalciurique familiale (calciurie basse), puis localiser l’adénome (échographie cervicale, scintigraphie ou TEP) si une chirurgie est envisagée.",
    CEEDMM, saisie=unique("+Hyperparathyroïdie primaire probable", "Hyperparathyroïdie secondaire à une carence", "Intoxication à la vitamine D", "Myélome multiple")))
C(Carte("hca-ov4-lith1", "268-08", "etiologies", "Hypercalcémie à PTH élevée sous lithium", "unique", 5,
    "Trouble bipolaire stabilisé depuis {5-15} ans, hypercalcémie, PTH élevée : cause ?",
    ["Lithium au long cours"],
    ["Normothymique ancien", "Seuil de freinage de la PTH déplacé"],
    "Médicament ancien du trouble bipolaire",
    "Le lithium déplace le seuil de sensibilité du récepteur sensible au calcium des parathyroïdes : hypercalcémie avec PTH élevée ou inadaptée, qui mime une hyperparathyroïdie primaire, chez un patient traité au long cours. Le lithium donne aussi une polyurie par diabète insipide néphrogénique et des hypothyroïdies. Discuter son arrêt avec le psychiatre ; si l’hypercalcémie persiste, rechercher un adénome parathyroïdien.",
    CEEDMM, saisie=unique("+Lithium au long cours", "Valproate au long cours", "Lamotrigine au long cours", "Olanzapine au long cours")))
C(Carte("hca-ov4-sarc1", "268-03", "mecanismes", "Hypercalcémie des granulomatoses : calcitriol produit par les granulomes", "unique", 7,
    "Adénopathies hilaires bilatérales, uvéite, hypercalcémie à PTH basse : mécanisme ?",
    ["Calcitriol produit par les granulomes"],
    ["Sarcoïdose", "Hydroxylation extrarénale de la vitamine D"],
    "1,25-OH vitamine D élevée",
    "Dans la sarcoïdose, les macrophages des granulomes expriment une 1-alpha-hydroxylase non régulée qui transforme la 25-OH vitamine D en calcitriol : hyperabsorption digestive du calcium, hypercalciurie puis hypercalcémie à PTH basse, avec 1,25-OH vitamine D élevée. Même mécanisme dans certains lymphomes et la tuberculose. Traitement : corticoïdes, arrêt des apports de vitamine D, éviction solaire.",
    CEEDMM, saisie=unique("+Calcitriol produit par les granulomes", "Sécrétion tumorale de PTHrp", "Résorption osseuse par métastases lytiques", "Réabsorption tubulaire accrue du calcium")))
C(Carte("hca-ov4-immo1", "268-08", "etiologies", "Hypercalcémie à PTH basse du sujet jeune immobilisé", "unique", 5,
    "Sujet jeune alité depuis {3-6} semaines, hypercalcémie, PTH basse : cause ?",
    ["Immobilisation prolongée"],
    ["Résorption osseuse accrue", "Sujet jeune à fort remodelage osseux"],
    "Alitement",
    "L’immobilisation prolongée augmente la résorption osseuse, surtout chez le sujet jeune à fort remodelage ou en cas de maladie de Paget : hypercalcémie à PTH basse avec hypercalciurie. Elle se corrige à la reprise de l’appui ; hydratation, voire bisphosphonate si elle est sévère. C’est un diagnostic à retenir après avoir écarté les causes fréquentes.",
    CEEDMM, saisie=unique("+Immobilisation prolongée", "Hyperparathyroïdie primaire", "Intoxication à la vitamine D", "Sécrétion de PTHrp")))
C(Carte("hca-ov4-corr1", "268-02", "biologie", "Hypoalbuminémie : calcémie totale normale masquant une hypercalcémie", "unique", 7,
    "Albumine {22-28} g/L, calcémie {2,55-2,60} mmol/L : interprétation ?",
    ["Hypercalcémie après correction"],
    ["Calcémie corrigée par l’albumine", "Calcium ionisé à doser"],
    "Hypoalbuminémie",
    "Le calcium total est lié pour moitié à l’albumine : une hypoalbuminémie abaisse la calcémie totale et peut masquer une hypercalcémie. Calcémie corrigée = calcémie + 0,02 × (40 − albumine en g/L) : ici, plus de 2,60 mmol/L, donc hypercalcémie. Le calcium ionisé (normale de 1,15 à 1,30 mmol/L) confirme, avant l’enquête étiologique par la PTH.",
    CUEN, saisie=unique("+Hypercalcémie après correction", "Normale, contrôle non nécessaire", "Hypocalcémie après correction", "Pseudo-hypercalcémie")))
C(Carte("hca-ov4-bisph1", "268-09", "medicaments", "Hypercalcémie maligne sévère après réhydratation : bisphosphonate intraveineux", "unique", 6,
    "Métastases osseuses, calcémie à {3,3-3,8} mmol/L, réhydratée : traitement ?",
    ["Bisphosphonate intraveineux"],
    ["Inhibe la résorption osseuse", "Effet en 48 à 72 heures"],
    "Ostéolyse",
    "Hypercalcémie sévère d’origine maligne : après la réhydratation par sérum salé isotonique, un bisphosphonate intraveineux (zolédronate, pamidronate) bloque la résorption osseuse, avec un effet en 48 à 72 heures, à dose adaptée à la fonction rénale ; dénosumab si insuffisance rénale sévère ou échec. Le furosémide n’est utile qu’en cas de surcharge. Les corticoïdes sont réservés aux hypercalcémies par excès de calcitriol (granulomatoses, lymphomes) et au myélome.",
    CEEDMM, saisie=unique("+Bisphosphonate intraveineux", "Furosémide intraveineux à forte dose", "Cinacalcet", "Corticoïdes")))
C(Carte("hca-ov4-dial1", "268-09", "prises-en-charge", "Hypercalcémie menaçante avec anurie : hémodialyse", "unique", 6,
    "Calcémie à {4,0-4,5} mmol/L, anurie, œdème pulmonaire : traitement ?",
    ["Hémodialyse"],
    ["Hypercalcémie menaçante", "Remplissage impossible"],
    "Insuffisance rénale anurique",
    "Hypercalcémie menaçante (au-delà de 4 mmol/L, troubles de conscience, troubles du rythme) avec insuffisance rénale anurique et surcharge : la réhydratation massive est impossible ; l’hémodialyse avec un dialysat pauvre en calcium abaisse rapidement la calcémie, en attendant l’effet d’un traitement antirésorptif (bisphosphonate ou dénosumab) et le traitement de la cause.",
    CUEN, saisie=unique("+Hémodialyse", "Réhydratation par sérum salé", "Bisphosphonate intraveineux", "Furosémide à forte dose")))
C(Carte("hca-ov4-ecg1", "268-06", "prises-en-charge", "Hypercalcémie symptomatique : électrocardiogramme en urgence", "unique", 5,
    "Confusion, calcémie à {3,2-3,6} mmol/L : examen urgent ?",
    ["Électrocardiogramme"],
    ["Risque de trouble du rythme", "QT court"],
    "Retentissement cardiaque",
    "Toute hypercalcémie sévère (au-delà de 3,5 mmol/L) ou symptomatique impose un électrocardiogramme en urgence : QT raccourci, troubles de conduction, troubles du rythme ventriculaire, majorés par la digoxine. Avec la créatinine, la kaliémie et la magnésémie, il guide l’urgence du traitement : hospitalisation, réhydratation par sérum salé isotonique puis bisphosphonate.",
    CUEN, saisie=unique("+Électrocardiogramme", "Radiographie thoracique", "Électroencéphalogramme", "Scintigraphie osseuse")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-268-01", "268-02", "biologie", "Hypercalcémie", "unique", 4,
    "Hypercalcémie : à partir de quelle valeur est-ce une urgence ?",
    ["> 3,5 mmol/L"],
    ["Réanimation", "ECG"],
    "Seuil",
    "Hypercalcémie aiguë majeure : risque vital par troubles du rythme et déshydratation.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+> 3,5 mmol/L", "> 2,2 mmol/L", "> 2,65 mmol/L", "> 2,4 mmol/L")))
C(Carte("v70-268-02", "268-02", "biologie", "Hypercalcémie", "unique", 5,
    "Acidose et calcium : que devient la fraction ionisée ?",
    ["Elle augmente"],
    ["Liaison à l’albumine", "pH"],
    "Biologie",
    "Les protons chassent le calcium de l’albumine ; l’alcalose fait l’inverse.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Elle augmente", "Elle s’effondre", "Elle ne varie pas", "Elle précipite dans l’os")))
C(Carte("v70-268-03", "268-02", "biologie", "Hypercalcémie", "unique", 4,
    "Quelle proportion du calcium plasmatique est liée à l’albumine ?",
    ["Environ 40 %"],
    ["Correction nécessaire", "Reste ionisé"],
    "Fréquence",
    "≈ 40 % lié aux protéines, 10 % complexé, 50 % ionisé.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Environ 40 %", "Environ 1 %", "Environ 5 %", "Environ 99 %")))
C(Carte("v70-268-04", "268-02", "etiologies", "Hypercalcémie", "unique", 4,
    "Hypercalcémie à l’hôpital : première cause ?",
    ["Cancer"],
    ["Métastases osseuses", "PTHrp"],
    "Étiologie",
    "Métastases, myélome ou sécrétion de PTHrp.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Cancer", "Hyperthyroïdie sévère", "Tuberculose", "Déshydratation simple")))
C(Carte("v70-268-05", "268-02", "etiologies", "Hypercalcémie", "unique", 5,
    "Quel diurétique peut augmenter la calcémie ?",
    ["Thiazidique"],
    ["Hydrochlorothiazide", "Calciurie basse"],
    "Étiologie",
    "Les thiazidiques diminuent la calciurie ; le furosémide l’augmente.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Thiazidique", "Diurétique de l’anse", "Anti-aldostérone", "Spironolactone")))
C(Carte("v70-268-06", "268-04", "signes", "Hypercalcémie", "unique", 4,
    "Hypercalcémie : quel effet sur la diurèse ?",
    ["Polyurie"],
    ["Soif", "Résistance à l’ADH"],
    "Sémiologie",
    "Diabète insipide néphrogénique : polyurie, polydipsie, puis déshydratation.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Polyurie", "Anurie immédiate", "Oligurie obligatoire", "Hématurie")))
C(Carte("v70-268-07", "268-04", "signes", "Hypercalcémie", "unique", 5,
    "Hypercalcémie : quel signe psychique peut dominer ?",
    ["Syndrome dépressif"],
    ["Asthénie", "Apathie, confusion"],
    "Sémiologie",
    "Asthénie, apathie, dépression, confusion : troubles neuropsychiques de l’hypercalcémie.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Syndrome dépressif", "Accès maniaque pur", "Phobie sociale", "Attaque de panique")))
C(Carte("v70-268-08", "268-04", "complications", "Hypercalcémie", "unique", 5,
    "Hyperparathyroïdie ancienne : quelle atteinte rénale chercher ?",
    ["Lithiase calcique"],
    ["Échographie", "Néphrocalcinose"],
    "Complication",
    "L’hypercalciurie expose aux calculs et à la néphrocalcinose.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Lithiase calcique", "Glomérulonéphrite rapidement progressive", "Polykystose", "Amylose")))
C(Carte("v70-268-09", "268-05", "signes", "Hypercalcémie", "unique", 5,
    "Hypercalcémie : quel segment de l’ECG se raccourcit ?",
    ["ST"],
    ["QT court", "Phase 2 du potentiel"],
    "Anatomie",
    "Le QT court vient du raccourcissement du segment ST.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+ST", "PQ et onde P", "Segment TP", "Intervalle RR")))
C(Carte("v70-268-10", "268-06", "biologie", "Hypercalcémie", "unique", 5,
    "PTH élevée, urines pauvres en calcium, parents atteints : quel diagnostic ?",
    ["Hypercalcémie familiale bénigne"],
    ["Récepteur sensible au calcium", "Pas de chirurgie"],
    "Biologie",
    "Mutation inactivatrice du CaSR : hypocalciurie, évolution bénigne, chirurgie inutile.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Hypercalcémie familiale bénigne", "Néoplasie endocrinienne de type 1", "Myélome multiple", "Sarcoïdose familiale")))
C(Carte("v70-268-11", "268-06", "biologie", "Hypercalcémie", "unique", 4,
    "Hyperparathyroïdie primaire : comment est la phosphatémie ?",
    ["Basse"],
    ["Fuite rénale", "PTH phosphaturiante"],
    "Biologie",
    "La PTH diminue la réabsorption rénale du phosphore.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Basse", "Très élevée", "Normale obligatoirement", "Indosable")))
C(Carte("v70-268-12", "268-09", "medicaments", "Hypercalcémie", "unique", 5,
    "Hypercalcémie maligne résistante aux bisphosphonates : quel traitement ?",
    ["Dénosumab"],
    ["Anti-RANKL", "Insuffisance rénale possible"],
    "Repère",
    "Le dénosumab agit même en insuffisance rénale ; surveiller l’hypocalcémie.",
    ("SFR-SFEndo · Prise en charge de l’hypercalcémie", "https://www.sfendocrino.org"), saisie=unique("+Dénosumab", "Tériparatide", "Raloxifène", "Vitamine D active")))
C(Carte("v70-268-13", "268-09", "medicaments", "Hypercalcémie", "unique", 5,
    "Hypercalcémie : effet indésirable dentaire des bisphosphonates IV ?",
    ["Ostéonécrose de la mâchoire"],
    ["Bilan dentaire avant", "Extraction"],
    "Pharmacologie",
    "Bilan bucco-dentaire avant ou dès que possible après la première perfusion.",
    ("SFR-SFEndo · Prise en charge de l’hypercalcémie", "https://www.sfendocrino.org"), saisie=unique("+Ostéonécrose de la mâchoire", "Dents colorées en gris", "Hypertrophie gingivale", "Déchaussement brutal")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-268-14", "268-04", "signes", "Hypercalcémie", "unique", 5,
    "Hyperparathyroïdie primaire : quel organe se charge de calculs ?",
    ["Rein"],
    ["Hypercalciurie", "Ostéoporose associée"],
    "Anatomie",
    "Lithiase, ostéoporose et calcémie > 2,85 font opérer.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Rein", "Vésicule", "Glande salivaire", "Vessie seule")))
C(Carte("v70-268-15", "268-06", "etiologies", "Hypercalcémie", "unique", 6,
    "Hypercalcémie, PTH normale-haute, rapport calcium/créatinine urinaire très bas : quel gène ?",
    ["CASR"],
    ["Bénin", "Ne pas opérer"],
    "Génétique",
    "Récepteur sensible au calcium, hypercalcémie hypocalciurique familiale : excrétion fractionnelle du calcium < 1 %.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+CASR", "CFTR", "RET", "MEN1")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-268-16", "268-01", "mecanismes", "Calcémie", "unique", 7,
    "Quelle hormone fait monter le calcium en réabsorbant l’os et au tubule ?",
    ["PTH"],
    ["Quatre petites glandes", "Phosphate abaissé"],
    "Biologie",
    "Elle stimule aussi la 1-alpha-hydroxylase rénale.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+PTH", "Calcitonine", "Insuline", "Aldostérone")))
C(Carte("v70-268-17", "268-01", "biologie", "Calcémie", "unique", 6,
    "Calcémie à 2,30 mmol/L, albumine à 20 g/L : quelle calcémie corrigée ?",
    ["2,70 mmol/L"],
    ["+ 0,02 par gramme manquant", "Référence 40 g/L"],
    "Seuil",
    "Une hypercalcémie était donc masquée.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+2,70 mmol/L", "1,90 mmol/L", "2,30 mmol/L", "3,10 mmol/L")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-268-18", "268-05", "imagerie", "Hypercalcémie", "unique", 7,
    "Hypercalcémie : que devient l’intervalle PR ?",
    ["Allongé"],
    ["Comme un ralentissement nodal", "QT raccourci"],
    "Imagerie",
    "Un BAV est possible quand elle est majeure.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Allongé", "Raccourci", "Variable", "Inversé")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-268-19", "268-02", "biologie", "Hypercalcémie", "unique", 7,
    "Hypercalcémie : quelle erreur de prélèvement la simule ?",
    ["Garrot trop serré"],
    ["Hémoconcentration", "Répéter le dosage"],
    "Exploration",
    "Préférer un tube hépariné pour le calcium ionisé.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Garrot trop serré", "Tube trop rempli", "Jeûne de 12 heures", "Prélèvement au réveil")))
C(Carte("v70-268-20", "268-06", "imagerie", "Hypercalcémie", "unique", 7,
    "Hypercalcémie : quel aspect ECG chercher ?",
    ["QT court"],
    ["Aux dépens du ST", "Digitaliques interdits"],
    "Imagerie",
    "Risque de BAV et d’arythmie ventriculaire.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+QT court", "QT long", "Onde U", "ST sus-décalé diffus")))
C(Carte("v70-268-21", "268-06", "biologie", "Hypercalcémie", "unique", 7,
    "Hyperparathyroïdie primaire confirmée : quelle vitamine doser ?",
    ["Vitamine D"],
    ["Carence fréquente", "Correction prudente avant chirurgie"],
    "Nutrition",
    "La carence élève encore la PTH.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Vitamine D", "Vitamine B12", "Folates", "Vitamine C")))
C(Carte("v70-268-22", "268-08", "etiologies", "Hypercalcémie", "unique", 7,
    "Hypercalcémie avec adénopathies médiastinales : quel mécanisme hormonal ?",
    ["Calcitriol des granulomes"],
    ["Sarcoïdose, tuberculose", "PTH basse"],
    "Étiologie",
    "Sensible aux corticoïdes.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel", "https://www.sfendocrino.org"), saisie=unique("+Calcitriol des granulomes", "PTH ectopique", "Excès de calcitonine", "Excès de cortisol")))
C(Carte("v70-268-23", "268-09", "medicaments", "Hypercalcémie", "unique", 7,
    "Hypercalcémie maligne : quel bisphosphonate IV utilise-t-on le plus ?",
    ["Acide zolédronique"],
    ["4 mg en 15 minutes", "Fonction rénale à vérifier"],
    "Traitement",
    "Bilan dentaire si possible avant.",
    ("SFR-SFEndo · Prise en charge de l’hypercalcémie", "https://www.sfendocrino.org"), saisie=unique("+Acide zolédronique", "Alendronate", "Risédronate", "Raloxifène")))
C(Carte("v70-268-24", "268-09", "medicaments", "Hypercalcémie", "unique", 7,
    "Hypercalcémie sévère : quel traitement agit en quelques heures mais s’épuise ?",
    ["Calcitonine"],
    ["Tachyphylaxie en 48 heures", "Sous-cutanée"],
    "Repère",
    "Attente de l’effet des bisphosphonates.",
    ("SFR-SFEndo · Prise en charge de l’hypercalcémie", "https://www.sfendocrino.org"), saisie=unique("+Calcitonine", "Vitamine D", "Magnésium", "Cinacalcet")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-268-25", "268-02", "mecanismes", "Hypercalcémie", "unique", 7,
    "Sarcoïdose et hypercalcémie : quel mécanisme ?",
    ["Excès de calcitriol"],
    ["1-alpha-hydroxylase des macrophages", "Aggravation au soleil"],
    "Repère",
    "Répond aux corticoïdes.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Excès de calcitriol", "Carence en magnésium", "Excès de PTH", "Ostéolyse")))
C(Carte("v70-268-26", "268-02", "etiologies", "Hypercalcémie", "unique", 7,
    "Hypercalcémie familiale bénigne : quelle calciurie ?",
    ["Basse"],
    ["Récepteur sensible au calcium", "Pas de chirurgie"],
    "Étiologie",
    "Rapport de clairance inférieur à 0,01.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Basse", "Élevée la nuit", "Variable avec l’âge", "Indétectable sous diurétique seulement")))
C(Carte("v70-268-27", "268-09", "mecanismes", "Hypercalcémie", "unique", 7,
    "Bisphosphonate dans l’hypercalcémie : quelle cellule osseuse bloque-t-il ?",
    ["Ostéoclaste"],
    ["Résorption freinée", "Fonction rénale à vérifier"],
    "Mécanisme",
    "Adapter la dose à la clairance.",
    ("SFR-SFEndo · Prise en charge de l’hypercalcémie", "https://www.sfendocrino.org"), saisie=unique("+Ostéoclaste", "Ostéoblaste", "Chondrocyte", "Mégacaryocyte")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-268-28", "268-01", "mecanismes", "Calcium", "unique", 7,
    "Quel organe contient 99 % du calcium de l’organisme ?",
    ["Squelette"],
    ["Hydroxyapatite", "≈ 1 kg chez l’adulte"],
    "Anatomie",
    "Réserve mobilisée par la PTH.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Squelette", "Foie", "Rein", "Muscle")))
C(Carte("v70-268-29", "268-01", "mecanismes", "Calcium", "unique", 7,
    "Quelle hormone augmente l’absorption digestive du calcium ?",
    ["Calcitriol"],
    ["Vitamine D active", "Hydroxylée dans le rein"],
    "Biologie",
    "Synthèse stimulée par la PTH.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Calcitriol", "Calcitonine", "Cortisol", "Glucagon")))
C(Carte("v70-268-30", "268-01", "mecanismes", "Calcium", "unique", 7,
    "Un garrot prolongé : quel effet sur la calcémie totale ?",
    ["Il l’augmente"],
    ["Hémoconcentration", "Protéines du plasma"],
    "Mécanisme",
    "Recontrôler sans garrot, à jeun.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Il l’augmente", "Il la diminue", "Il ne la modifie pas", "Il n’agit que sur l’ionisée")))
C(Carte("v70-268-31", "268-05", "complications", "Hypercalcémie", "unique", 7,
    "Hypercalcémie aiguë grave : quelle conséquence sur le volume sanguin ?",
    ["Hypovolémie"],
    ["Polyurie, vomissements", "Sérum salé d’abord"],
    "Complication",
    "Diabète insipide néphrogénique.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Hypovolémie", "Hypervolémie", "Aucune", "Anasarque")))
C(Carte("v70-268-32", "268-07", "biologie", "Hypercalcémie", "unique", 7,
    "Hypercalcémie avec PTH effondrée : que chercher d’abord ?",
    ["Cancer"],
    ["Métastases, myélome, PTHrp", "Électrophorèse"],
    "Biologie",
    "Puis sarcoïdose, vitamine D.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel", "https://www.sfendocrino.org"), saisie=unique("+Cancer", "Adénome parathyroïdien", "Carence en vitamine D", "Insuffisance rénale")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-268-33", "268-03", "mecanismes", "Hypercalcémie", "unique", 7,
    "Myélome : quel mécanisme élève la calcémie ?",
    ["Ostéolyse par ostéoclastes"],
    ["RANKL", "PTH basse"],
    "Repère",
    "Bisphosphonates.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel", "https://www.sfendocrino.org"), saisie=unique("+Ostéolyse par ostéoclastes", "Absorption digestive", "Excès de PTH", "Perte rénale")))
C(Carte("v70-268-34", "268-03", "etiologies", "Hypercalcémie", "unique", 7,
    "Hypercalcémie avec PTH basse et PTHrp élevée : quelle origine ?",
    ["Paranéoplasique"],
    ["Carcinome épidermoïde", "Phosphore bas"],
    "Étiologie",
    "Bronche, rein, ORL.",
    ("Collège des enseignants d’endocrinologie (CEEDMM) · Référentiel", "https://www.sfendocrino.org"), saisie=unique("+Paranéoplasique", "Adénome parathyroïdien", "Immobilisation", "Sarcoïdose")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-268-35", "268-02", "biologie", "Hypercalcémie", "unique", 8,
    "Hypercalcémie, PTH normale-haute : quel dosage urinaire écarte la forme familiale ?",
    ["Calciurie"],
    ["Ratio de clairance < 0,01", "Mutation du récepteur CaSR"],
    "Biologie",
    "L’hypercalcémie hypocalciurique ne s’opère pas.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Calciurie", "Protéinurie", "Cortisolurie", "Natriurèse")))
C(Carte("v70-268-36", "268-04", "signes", "Hypercalcémie", "unique", 7,
    "Hypercalcémie : quel trouble osseux radiologique signe l’hyperparathyroïdie ancienne ?",
    ["Résorption des phalanges"],
    ["Houppes, bord radial", "Tumeurs brunes"],
    "Sémiologie",
    "Aspect d’ostéite fibrokystique.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Résorption des phalanges", "Ostéocondensation diffuse", "Fractures en motte", "Corps étranger")))
C(Carte("v71-268-01", "268-02", "biologie", "Albumine trop haute", "unique", 5,
    "Calcium total trompeur : quel dosage dit la vérité ?",
    ["Calcémie ionisée"],
    ["Tube hépariné", "Sans garrot"],
    "Dosage",
    "C’est la fraction active, indépendante de l’albumine.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Calcémie ionisée", "Calciurie des 24 heures", "Phosphatémie", "Vitamine D")))
C(Carte("v71-268-02", "268-02", "etiologies", "À l’hôpital, pensez-y", "unique", 3,
    "Calcium à 3,4 chez un hospitalisé : quelle cause d’abord ?",
    ["Cancer"],
    ["PTH basse", "Métastases ou PTHrp"],
    "Cause",
    "En ville, c’est l’hyperparathyroïdie.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Cancer", "Hyperparathyroïdie", "Sarcoïdose", "Lithium")))
C(Carte("v71-268-03", "268-02", "medicaments", "Diurétique et calcium", "unique", 4,
    "Quelle classe de diurétiques diminue la calciurie et peut élever le calcium ?",
    ["Thiazidiques"],
    ["Utiles contre les calculs", "Hyponatrémie"],
    "Classe",
    "Ils peuvent révéler une hyperparathyroïdie.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Thiazidiques", "Diurétiques de l’anse", "Antialdostérones", "Inhibiteurs de l’anhydrase carbonique")))
C(Carte("v71-268-04", "268-02", "biologie", "Garder ou perdre", "unique", 6,
    "Hypercalcémie familiale bénigne : que montre le recueil de 24 heures ?",
    ["Calciurie basse"],
    ["Récepteur sensible au calcium", "Pas de chirurgie"],
    "Résultat",
    "Opérer ces patients ne sert à rien.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Calciurie basse", "Calciurie très haute", "Protéinurie massive", "Glycosurie")))
C(Carte("v71-268-05", "268-02", "mecanismes", "Granulomes et vitamine D", "unique", 6,
    "Granulomes et calcium haut : quelle hormone est produite en excès ?",
    ["Calcitriol"],
    ["1-alpha-hydroxylase des macrophages", "Pas de vitamine D"],
    "Hormone",
    "Les corticoïdes freinent cette production.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://www.cuen.fr"), saisie=unique("+Calcitriol", "Parathormone", "Calcitonine", "Aldostérone")))
