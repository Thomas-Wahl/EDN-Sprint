"""Item 224 · Hypertension artérielle de l’adulte et de l’enfant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

ESC = ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178")
SFHTA = ("SFHTA · Recommandations HTA de l’adulte", "https://www.sfhta.eu")
HAS = ("HAS · Prise en charge de l’HTA de l’adulte (2016)", "https://www.has-sante.fr")
PED = ("AAP · Hypertension de l’enfant (2017)", "https://doi.org/10.1542/peds.2017-1904")

LOT = Lot(items=[224], theme={224: "cardio"}, icone={224: "heart"}, etiquette={224: "Hypertension artérielle"})
C = LOT.cartes.append

C(Carte("hta-def", "224-01", "seuils", "Seuils de l’HTA", "match", 2,
    "Associe chaque méthode de mesure à son seuil d’HTA",
    ["Appariement méthodes et seuils d’HTA"],
    ["Consultation : 140/90", "Hors cabinet : 135/85"],
    "Seuils",
    "HTA : ≥ 140/90 mmHg au cabinet ; ≥ 135/85 en automesure ou MAPA diurne ; ≥ 130/80 sur 24 h ; ≥ 120/70 la nuit.",
    ESC, saisie=appariement(("Cabinet", "140/90 mmHg"), ("Automesure", "135/85 mmHg"), ("MAPA des 24 heures", "130/80 mmHg"), ("MAPA nocturne", "120/70 mmHg"))))
C(Carte("hta-epid", "224-02", "sante-publique", "Épidémiologie de l’HTA", "truefalse", 2,
    "Hypertension artérielle : vrai ou faux ?",
    ["Fréquente (≈ 30 % des adultes), souvent méconnue, premier facteur de risque d’AVC"],
    ["Facteur de risque modifiable", "Contrôle insuffisant"],
    "Épidémiologie",
    "L’HTA touche ≈ 30 % des adultes, la moitié l’ignore et la moitié des traités ne sont pas contrôlés ; c’est le premier facteur de risque modifiable d’AVC et un facteur majeur de cardiopathie et de néphropathie.",
    ESC, saisie=vrai_faux("V Près d’un hypertendu sur deux ignore son HTA | La plupart des hypertendus connaissent leur HTA", "V C’est le premier facteur de risque d’AVC | C’est un facteur de risque mineur d’AVC",
                          "F Elle est rare après 65 ans | Elle est fréquente après 65 ans", "F Elle est le plus souvent symptomatique | Elle est le plus souvent asymptomatique")))
C(Carte("hta-physio", "224-03", "mecanismes", "Physiopathologie de l’HTA", "recall", 4,
    "Système hormonal ciblé par les principaux antihypertenseurs ?",
    ["Système rénine-angiotensine-aldostérone", "SRAA", "Système rénine-angiotensine"],
    ["Rétention sodée", "Vasoconstriction", "Rigidité artérielle"],
    "Hormonal",
    "L’HTA essentielle est multifactorielle : activation du SRAA et du système sympathique, rétention sodée, rigidité artérielle (HTA systolique du sujet âgé).",
    ESC))
C(Carte("hta-mesure", "224-04", "signes", "Mesure de la pression artérielle", "multi", 2,
    "Conditions d’une mesure correcte de la PA au cabinet ?",
    ["Assis, 5 minutes de repos, brassard adapté, deux bras, plusieurs mesures, debout aussi"],
    ["Brassard au niveau du cœur", "Hypotension orthostatique"],
    "Mesure",
    "Après 5 minutes de repos assis, brassard adapté au bras et au niveau du cœur, au moins 2 mesures, aux deux bras à la première consultation, puis debout (hypotension orthostatique).",
    HAS, saisie=multiple("+Repos de 5 minutes", "+Brassard adapté au périmètre du bras", "+Mesure aux deux bras la première fois", "Mesure après une montée d’escaliers",
                         "Juste après un café", "Brassard sur les vêtements")))
C(Carte("hta-confirm", "224-04", "imagerie", "Confirmation hors cabinet", "exam", 2,
    "Mesures qui confirment une HTA avant tout traitement ?",
    ["Automesure ou MAPA", "MAPA", "Automesure tensionnelle"],
    ["Effet blouse blanche", "HTA masquée", "Règle des 3"],
    "Hors cabinet",
    "L’HTA se confirme hors du cabinet : automesure (règle des 3 : 3 mesures matin et soir, 3 jours) ou MAPA des 24 h ; elles dépistent l’effet blouse blanche et l’HTA masquée.",
    HAS, precisions=[P("Règle de l’automesure ?", ["Règle des 3", "3 mesures matin et soir 3 jours"])]))
C(Carte("hta-eval", "224-05", "signes", "Évaluation initiale de l’hypertendu", "multi", 2,
    "Objectifs de l’évaluation initiale d’un patient hypertendu ?",
    ["Risque cardiovasculaire global, atteinte des organes cibles, orientation vers une HTA secondaire"],
    ["Interrogatoire, examen, biologie", "Médicaments hypertenseurs"],
    "Bilan",
    "Évaluer le risque cardiovasculaire global (facteurs de risque, SCORE2), rechercher une atteinte d’organe et une maladie cardiovasculaire, et des arguments pour une HTA secondaire.",
    HAS, saisie=multiple("+Évaluer le risque cardiovasculaire global", "+Rechercher une atteinte d’organe", "+Rechercher une HTA secondaire",
                         "Prescrire une coronarographie", "Doser les catécholamines")))
C(Carte("hta-bio", "224-06", "biologie", "Bilan biologique initial de l’HTA", "multi", 2,
    "Examens de première intention chez un hypertendu ?",
    ["Kaliémie, créatinine-DFG, glycémie, bilan lipidique, protéinurie ou albuminurie, ECG"],
    ["HAS", "Rechercher hypokaliémie"],
    "Première intention",
    "Ionogramme (kaliémie), créatinine et DFG, glycémie à jeun, bilan lipidique, protéinurie ou rapport albuminurie/créatininurie, ECG 12 dérivations.",
    HAS, saisie=multiple("+Kaliémie", "+Créatininémie et DFG", "TSH", "+ECG", "Échocardiographie", "Dosage de rénine")))
C(Carte("hta-organes", "224-07", "complications", "Atteinte des organes cibles", "match", 2,
    "Associe chaque organe à son atteinte hypertensive",
    ["Appariement organes cibles"],
    ["Retentissement", "Morbi-mortalité"],
    "Organes cibles",
    "Cœur : HVG, insuffisance cardiaque, coronaropathie, FA ; cerveau : AVC, démence ; rein : néphroangiosclérose ; artères : AOMI, anévrisme ; rétine : rétinopathie.",
    ESC, saisie=appariement(("Cœur", "Hypertrophie ventriculaire gauche"), ("Rein", "Néphroangiosclérose"), ("Cerveau", "Hémorragie intracérébrale"),
                            ("Rétine", "Rétinopathie hypertensive"))))
C(Carte("hta-sec-orient", "224-08", "signes", "Signes d’orientation vers une HTA secondaire", "multi", 2,
    "Éléments qui font rechercher une HTA secondaire ?",
    ["HTA avant 40 ans, sévère ou résistante, hypokaliémie, triade de Ménard, souffle abdominal"],
    ["Contexte", "Biologie"],
    "Secondaire",
    "Rechercher une HTA secondaire si âge < 40 ans, HTA sévère, résistante ou d’aggravation rapide, hypokaliémie, signes d’orientation (triade de Ménard, Cushing, souffle, SAOS), atteinte d’organe disproportionnée.",
    ESC, saisie=multiple("+HTA découverte à 28 ans", "+Hypokaliémie spontanée", "+Céphalées, sueurs, palpitations", "HTA contrôlée par une bithérapie", "HTA à 70 ans bien contrôlée", "Antécédent familial d’HTA")))
C(Carte("hta-sec-causes", "224-09", "etiologies", "Causes d’HTA secondaire", "match", 3,
    "Associe chaque tableau à sa cause d’HTA secondaire",
    ["Appariement causes d’HTA secondaire"],
    ["Hyperaldostéronisme : le plus fréquent", "SAOS"],
    "Causes",
    "Hyperaldostéronisme primaire (hypokaliémie), sténose de l’artère rénale (souffle, OAP flash), phéochromocytome (triade de Ménard), SAOS, néphropathies, médicaments, Cushing, coarctation.",
    ESC, saisie=appariement(("Hypokaliémie avec kaliurèse élevée", "Hyperaldostéronisme primaire"), ("Céphalées, sueurs, palpitations", "Phéochromocytome"),
                            ("Ronflements et somnolence diurne", "SAOS"), ("Pouls fémoraux faibles chez un jeune", "Coarctation de l’aorte"))))
C(Carte("hta-sec-medic", "224-09", "etiologies", "HTA iatrogène", "multi", 3,
    "Médicaments et substances pouvant élever la pression artérielle ?",
    ["AINS, corticoïdes, œstroprogestatifs, vasoconstricteurs nasaux, réglisse, alcool, ciclosporine"],
    ["Interrogatoire", "Toxiques"],
    "Iatrogène",
    "AINS, corticoïdes, contraception œstroprogestative, vasoconstricteurs nasaux, réglisse, alcool, cocaïne, amphétamines, ciclosporine, anti-VEGF, EPO.",
    ESC, saisie=multiple("+AINS", "+Vasoconstricteurs nasaux", "+Réglisse", "Pilule progestative pure", "Paracétamol", "Vitamine D")))
C(Carte("hta-sec-demarche", "224-10", "biologie", "Rapport aldostérone/rénine", "exam", 3,
    "Dosage de dépistage de l’hyperaldostéronisme primaire ?",
    ["Rapport aldostérone/rénine", "Aldostérone et rénine", "RAR"],
    ["Conditions standardisées", "Kaliémie normalisée", "Arrêt des interférences"],
    "Dépistage",
    "Dépistage de l’hyperaldostéronisme : rapport aldostérone/rénine dans des conditions standardisées (matin, kaliémie normale, traitements interférents arrêtés) ; scanner surrénalien si confirmé.",
    SFHTA))
C(Carte("hta-urgence", "224-11", "maladies", "Urgence hypertensive", "sort", 2,
    "Range chaque situation : urgence hypertensive ou HTA sévère sans atteinte aiguë ?",
    ["Urgence : HTA sévère + atteinte aiguë d’organe ; sinon simple poussée"],
    ["Ne pas traiter le chiffre seul", "Organe cible"],
    "Atteinte aiguë",
    "L’urgence hypertensive associe une PA très élevée (≥ 180/110) à une atteinte aiguë d’organe (OAP, SCA, AVC, dissection, encéphalopathie, IRA, éclampsie) ; sans atteinte, baisse progressive en ambulatoire.",
    ESC, saisie=tri("Urgence hypertensive", "HTA sévère sans atteinte aiguë", a=["PA 210/120 et OAP", "PA 200/115 et douleur thoracique transfixiante", "PA 190/120 et confusion"],
                    b=["PA 190/110 asymptomatique", "PA 185/105 après oubli du traitement"])))
C(Carte("hta-maligne", "224-11", "maladies", "HTA maligne", "diagnosis", 3,
    "PA à 230/140, œdème papillaire, hémorragies rétiniennes, IRA et schizocytes ?",
    ["HTA maligne", "Hypertension maligne", "HTA maligne avec microangiopathie"],
    ["Rétinopathie stade 3-4", "Hémolyse mécanique", "Hyperaldostéronisme secondaire"],
    "Fond d’œil",
    "L’HTA maligne associe PA très élevée et rétinopathie sévère (hémorragies, exsudats, œdème papillaire), avec souvent IRA, MAT et hypokaliémie : hospitalisation et baisse progressive IV.",
    ESC))
C(Carte("hta-resistante", "224-12", "maladies", "HTA résistante", "recall", 3,
    "Définition de l’HTA résistante ?",
    ["Échec d’une trithérapie avec diurétique", "Trithérapie avec diurétique", "Échec d’une trithérapie à dose optimale"],
    ["Confirmée en MAPA ou automesure", "Vérifier l’observance", "Ajouter la spironolactone"],
    "Trois classes",
    "HTA non contrôlée malgré une trithérapie à dose optimale incluant un diurétique thiazidique, confirmée hors cabinet, après vérification de l’observance ; rechercher une HTA secondaire, ajouter la spironolactone.",
    ESC, precisions=[P("Quatrième médicament recommandé ?", ["Spironolactone", "Antialdostérone"])]))
C(Carte("hta-annonce", "224-13", "prises-en-charge", "Consultation d’annonce de l’HTA", "multi", 3,
    "Objectifs de la consultation d’annonce de l’HTA ?",
    ["Expliquer la maladie et ses risques, objectifs tensionnels, règles hygiéno-diététiques, automesure, adhésion au traitement"],
    ["Éducation thérapeutique", "Décision partagée"],
    "Annonce",
    "Informer sur l’HTA et ses risques, fixer les objectifs, débuter les mesures hygiéno-diététiques, apprendre l’automesure, expliquer le traitement et favoriser l’observance.",
    HAS, saisie=multiple("+Expliquer les risques de l’HTA", "+Apprendre l’automesure", "Proposer un bilan génétique", "+Proposer des règles hygiéno-diététiques",
                         "Prescrire un bilan génétique", "Imposer un traitement sans explication")))
C(Carte("hta-strategie", "224-14", "medicaments", "Stratégie médicamenteuse", "order", 3,
    "Ordonne l’escalade thérapeutique de l’HTA essentielle",
    ["Bithérapie fixe, puis trithérapie, puis spironolactone"],
    ["IEC ou ARA2 + inhibiteur calcique ou diurétique", "Combinaisons fixes"],
    "Escalade",
    "ESC 2024 : bithérapie d’emblée en association fixe (IEC/ARA2 + inhibiteur calcique ou thiazidique), puis trithérapie, puis spironolactone en 4e ligne ; objectif PAS 120-129 si toléré.",
    ESC, saisie=ordre("Bithérapie fixe à faible dose", "Bithérapie à pleine dose", "Trithérapie IEC/ARA2 + inhibiteur calcique + thiazidique", "Ajout de spironolactone")))
C(Carte("hta-cible", "224-14", "seuils", "Objectif tensionnel", "range", 3,
    "Objectif de PA systolique selon l’ESC 2024, chez l’adulte traité, si toléré ?",
    ["120 à 129 mmHg", "< 130 mmHg", "130 mmHg"],
    ["ESC 2024", "Si toléré", "Moins strict chez le fragile"],
    "Cible",
    "L’ESC 2024 vise une PAS de 120-129 mmHg si elle est tolérée ; un objectif moins strict (< 140) chez le sujet âgé fragile. Divergence : la HAS (2016) vise < 140/90 mmHg au cabinet et < 135/85 en automesure. Toujours repérer la source attendue.",
    ESC, saisie=curseur("PAS cible maximale", 130, 110, 160, 5, "mmHg")))
C(Carte("hta-ei", "224-15", "medicaments", "Effets indésirables des antihypertenseurs", "match", 3,
    "Associe chaque antihypertenseur à son effet indésirable",
    ["Appariement antihypertenseurs et effets indésirables"],
    ["Surveillance", "Contre-indications"],
    "Effets",
    "IEC : toux, angio-œdème, hyperkaliémie ; inhibiteurs calciques : œdèmes ; thiazidiques : hyponatrémie, hypokaliémie, hyperuricémie ; bêtabloquants : bradycardie, asthénie.",
    ESC, saisie=appariement(("Périndopril", "Toux sèche"), ("Amlodipine", "Œdèmes des membres inférieurs"),
                                                ("Hydrochlorothiazide", "Hyponatrémie"), ("Bisoprolol", "Bradycardie"))))
C(Carte("hta-terrain", "224-16", "medicaments", "Choix selon le terrain", "match", 4,
    "Associe chaque terrain à l’antihypertenseur préférentiel",
    ["Appariement terrain et antihypertenseur"],
    ["Indications préférentielles", "Comorbidités"],
    "Terrain",
    "Diabète ou néphropathie protéinurique : IEC/ARA2 ; insuffisance cardiaque : IEC, bêtabloquant, antialdostérone ; post-infarctus : bêtabloquant ; grossesse : labétalol, nicardipine, méthyldopa.",
    ESC, saisie=appariement(("Néphropathie diabétique protéinurique", "IEC ou ARA2"), ("Grossesse", "Labétalol"),
                            ("Post-infarctus", "Bêtabloquant"), ("Hyperaldostéronisme primaire bilatéral", "Spironolactone"))))
C(Carte("hta-age", "224-17", "prises-en-charge", "HTA du sujet de plus de 80 ans", "truefalse", 3,
    "HTA du sujet de plus de 80 ans : vrai ou faux ?",
    ["Traiter est bénéfique ; objectif PAS < 150 si fragile ; attention à l’hypotension orthostatique"],
    ["Pas plus de 3 médicaments", "Fonction cognitive"],
    "Sujet âgé",
    "Après 80 ans, traiter l’HTA réduit AVC et décès ; viser PAS < 140-150 selon la fragilité, éviter l’hypotension orthostatique, limiter le nombre de médicaments, surveiller fonction rénale et natrémie.",
    HAS, saisie=vrai_faux("V Le traitement réduit le risque d’AVC | Le traitement ne réduit pas le risque d’AVC", "V Il faut rechercher une hypotension orthostatique | L’hypotension orthostatique est sans intérêt", "F Il ne faut pas traiter après 80 ans | Il faut traiter même après 80 ans",
                          "F L’objectif est une PAS < 120 mmHg quel que soit l’âge | L’objectif de PAS est adapté à la fragilité")))
C(Carte("hta-urgence-tt", "224-18", "medicaments", "Traitement de l’urgence hypertensive", "truefalse", 4,
    "Urgence hypertensive : vrai ou faux ?",
    ["Baisse progressive IV en milieu spécialisé ; pas de nifédipine sublinguale"],
    ["Nicardipine, labétalol, urapidil", "Dérivés nitrés si OAP"],
    "Progressif",
    "L’urgence hypertensive se traite en milieu spécialisé par voie IV (nicardipine, labétalol, urapidil, nitrés si OAP), avec une baisse progressive (≈ 25 % dans les premières heures) sauf dissection aortique.",
    ESC, saisie=vrai_faux("V La baisse doit être progressive sauf dissection | La baisse doit être immédiate et complète", "F La nifédipine sublinguale est recommandée | La nifédipine sublinguale est contre-indiquée", "V Les nitrés sont indiqués en cas d’OAP | Les nitrés sont contre-indiqués en cas d’OAP",
                          "F Il faut normaliser la PA en 10 minutes | Il ne faut pas normaliser la PA en quelques minutes")))
C(Carte("hta-suivi", "224-19", "prises-en-charge", "Suivi de l’hypertendu", "multi", 4,
    "Éléments du suivi au long cours d’un hypertendu équilibré ?",
    ["Consultation tous les 3 à 6 mois, automesure, kaliémie-créatinine annuelle, observance, facteurs de risque"],
    ["ECG tous les 3-5 ans", "Éducation"],
    "Suivi",
    "Consultation tous les 3 à 6 mois, automesure, observance et tolérance, kaliémie, créatinine et albuminurie au moins annuelles, contrôle des autres facteurs de risque, ECG régulier.",
    HAS, saisie=multiple("+Créatinine et kaliémie au moins annuelles", "Pas d’automesure", "+Vérification de l’observance", "+Contrôle des autres facteurs de risque",
                         "Échocardiographie annuelle", "MAPA mensuelle")))
C(Carte("hta-sec-tt", "224-20", "prises-en-charge", "Traitement d’une HTA secondaire", "match", 4,
    "Associe chaque HTA secondaire à son traitement",
    ["Appariement HTA secondaire et traitement"],
    ["Traitement étiologique", "Guérison possible"],
    "Cause curable",
    "Adénome de Conn : surrénalectomie ; hyperplasie bilatérale : spironolactone ; phéochromocytome : chirurgie après alpha-bloquant ; dysplasie fibromusculaire : angioplastie ; SAOS : PPC.",
    SFHTA, saisie=appariement(("Adénome de Conn", "Surrénalectomie"), ("Phéochromocytome", "Chirurgie après préparation par alpha-bloquant"),
                              ("Dysplasie fibromusculaire de l’artère rénale", "Angioplastie"), ("SAOS sévère", "Pression positive continue"))))
C(Carte("hta-enfant-def", "224-21", "seuils", "HTA de l’enfant", "recall", 3,
    "Définition de l’HTA chez l’enfant de moins de 13 ans ?",
    ["PA ≥ 95e percentile", "95e percentile", "Supérieure au 95e percentile pour l’âge, le sexe et la taille"],
    ["Abaques pédiatriques", "À 3 reprises", "Dès 13 ans : seuils adultes"],
    "Distribution de référence",
    "Chez l’enfant, l’HTA est une PA ≥ 95e percentile pour l’âge, le sexe et la taille, à 3 reprises ; à partir de 13 ans, le seuil adulte de 130/80 s’applique.",
    PED))
C(Carte("hta-enfant-mesure", "224-22", "signes", "Mesure chez l’enfant", "truefalse", 4,
    "Mesure de la PA de l’enfant : vrai ou faux ?",
    ["Brassard adapté (2/3 du bras), au calme, au bras droit, une fois par an dès 3 ans"],
    ["Brassard trop petit = surestimation", "Tables de référence"],
    "Mesure",
    "La PA est mesurée chaque année dès 3 ans, au calme, avec un brassard couvrant 2/3 du bras (trop petit, il surestime), et rapportée aux normes selon l’âge, le sexe et la taille.",
    PED, saisie=vrai_faux("V Un brassard trop petit surestime la PA | Un brassard trop petit sous-estime la PA", "V La PA est mesurée annuellement dès 3 ans | La PA n’est mesurée qu’à partir de 18 ans", "F Les seuils adultes s’appliquent dès 5 ans | Les seuils adultes s’appliquent dès 16 ans",
                          "V Les tables tiennent compte de la taille | Les tables ignorent la taille")))
C(Carte("hta-enfant-causes", "224-23", "etiologies", "Causes d’HTA de l’enfant", "recall", 4,
    "Première cause d’HTA secondaire chez le jeune enfant ?",
    ["Néphropathie", "Cause rénale", "Maladie rénale"],
    ["Uropathie, glomérulopathie", "Coarctation", "Obésité chez l’adolescent"],
    "Rein",
    "Chez le jeune enfant, l’HTA est souvent secondaire (néphropathies, sténose de l’artère rénale, coarctation) ; chez l’adolescent, l’HTA essentielle liée à l’obésité domine.",
    PED))

LOT.combos += [
    ("Diagnostiquer", ["hta-mesure", "hta-def", "hta-confirm", "hta-eval", "hta-bio"]),
    ("HTA secondaire", ["hta-sec-orient", "hta-sec-causes", "hta-sec-medic", "hta-sec-demarche", "hta-sec-tt"]),
    ("Traiter", ["hta-annonce", "hta-strategie", "hta-cible", "hta-ei", "hta-resistante"]),
    ("Urgences", ["hta-urgence", "hta-maligne", "hta-urgence-tt"]),
]

# --- variantes 2026-12 ---
C(Carte("hta-v-annonce", "224-13", "prises-en-charge", "Consultation d’annonce de l’HTA", "truefalse", 5,
    "Consultation d’annonce de l’HTA : vrai ou faux ?",
    ["Expliquer, fixer les objectifs, éduquer"],
    ["Automesure", "Observance", "Risque"],
    "Alliance",
    "La consultation d’annonce de l’HTA (dédiée, après confirmation du diagnostic) explique la maladie et ses risques, présente les objectifs tensionnels, les règles hygiéno-diététiques, les traitements et leurs effets indésirables, apprend l’automesure, favorise l’observance et la décision partagée. Une consultation infirmière peut la compléter.",
    HAS, saisie=vrai_faux("V L’automesure est enseignée | L’automesure est déconseillée",
                          "V Une consultation infirmière peut la compléter | Une consultation infirmière est inutile",
                          "F Elle se fait avant la confirmation du diagnostic | Elle se fait après la confirmation du diagnostic")))
C(Carte("hta-v-ei", "224-15", "medicaments", "Contre-indications des antihypertenseurs", "match", 6,
    "Associe chaque antihypertenseur à une contre-indication.",
    ["IEC : grossesse ; bêtabloquant : asthme ; diurétique : goutte"],
    ["Terrain", "Femme enceinte", "Bronches"],
    "Précautions",
    "IEC et ARA2 : contre-indiqués pendant la grossesse et en cas de sténose bilatérale des artères rénales ; angio-œdème sous IEC. Bêtabloquants : asthme, BAV de haut degré, bradycardie. Diurétiques thiazidiques : goutte, hyponatrémie. Inhibiteurs calciques bradycardisants (vérapamil, diltiazem) : insuffisance cardiaque à FEVG réduite, association aux bêtabloquants.",
    SFHTA, saisie=appariement(("IEC", "Grossesse"), ("Bêtabloquant", "Asthme sévère"), ("Thiazidique", "Goutte"), ("Vérapamil", "Insuffisance cardiaque à FEVG réduite"))))
C(Carte("hta-v-age", "224-17", "prises-en-charge", "HTA après 80 ans", "single", 6,
    "Hypertendu de plus de 80 ans, autonome : précaution principale du traitement ?",
    ["Mesurer la PA debout"],
    ["Chute", "Fragilité", "Progressivité"],
    "Sujet âgé",
    "Après 80 ans, traiter l’HTA reste bénéfique (AVC, insuffisance cardiaque). Objectif de PAS adapté à la fragilité (souvent < 150 mmHg, plus bas chez le sujet robuste), sans hypotension orthostatique : mesure debout systématique, introduction progressive, doses réduites, bithérapie au plus en général, surveillance de la fonction rénale et de la natrémie.",
    ESC, saisie=unique("+Mesurer la PA debout", "Arrêter les antihypertenseurs", "Viser une PAS < 110 mmHg", "Quadrithérapie d’emblée")))
C(Carte("hta-v-eval", "224-05", "prises-en-charge", "Évaluation initiale de l’hypertendu", "truefalse", 5,
    "Évaluation initiale d’une HTA : vrai ou faux ?",
    ["Risque global, organes cibles, cause secondaire"],
    ["Rein", "Cœur", "Fond d’œil"],
    "Trois objectifs",
    "L’évaluation initiale recherche les autres facteurs de risque cardiovasculaire (risque global), le retentissement sur les organes cibles (HVG à l’ECG, albuminurie, DFG, rétinopathie), une maladie cardiovasculaire ou rénale associée, et des arguments pour une HTA secondaire. L’HTA est confirmée par une mesure ambulatoire (automesure ou MAPA).",
    HAS, saisie=vrai_faux("V L’albuminurie est un marqueur d’atteinte d’organe | L’albuminurie est sans intérêt dans l’HTA",
                          "V La confirmation se fait par automesure ou MAPA | La confirmation se fait sur une mesure au cabinet",
                          "F Le risque cardiovasculaire global n’est pas évalué | Le risque cardiovasculaire global est évalué")))
C(Carte("hta-v-sec", "224-08", "maladies", "HTA secondaire", "match", 6,
    "Associe chaque signe d’orientation à l’HTA secondaire évoquée.",
    ["Hypokaliémie : hyperaldostéronisme ; triade : phéochromocytome"],
    ["Surrénale", "Rein", "Ronflement"],
    "Indices",
    "Orientation vers une HTA secondaire : hypokaliémie (hyperaldostéronisme primaire), céphalées-sueurs-palpitations (phéochromocytome), souffle abdominal ou OAP flash (sténose de l’artère rénale), ronflements et somnolence (SAOS), créatinine élevée ou protéinurie (néphropathie), faciès cushingoïde, HTA avant 30 ans (coarctation chez le jeune), HTA résistante.",
    SFHTA, saisie=appariement(("Hypokaliémie spontanée", "Hyperaldostéronisme primaire"), ("Céphalées, sueurs, palpitations", "Phéochromocytome"), ("Ronflements et somnolence", "Apnées du sommeil"), ("OAP flash récidivants", "Sténose de l’artère rénale"))))
C(Carte("hta-v-enfant", "224-22", "biologie", "PA de l’enfant", "truefalse", 6,
    "Mesure de la pression artérielle chez l’enfant : vrai ou faux ?",
    ["Brassard adapté, normes selon âge, sexe, taille"],
    ["Percentiles", "Brassard", "Dès 3 ans"],
    "Pédiatrie",
    "Chez l’enfant, la PA se mesure à partir de 3 ans à chaque consultation (avant en cas de facteur de risque), au calme, au bras droit, avec un brassard adapté (largeur ≈ 40 % du périmètre brachial, couvrant 80-100 % de la circonférence). Les normes dépendent de l’âge, du sexe et de la taille (percentiles) ; HTA ≥ 95e percentile sur 3 mesures. L’HTA de l’enfant est plus souvent secondaire.",
    PED, saisie=vrai_faux("V Les normes tiennent compte de la taille | Les normes sont identiques à celles de l’adulte",
                          "V Un brassard trop petit surestime la PA | Un brassard trop petit sous-estime la PA",
                          "F L’HTA de l’enfant est le plus souvent essentielle avant 6 ans | L’HTA du jeune enfant est souvent secondaire")))
C(Carte("hta-v-bio", "224-06", "biologie", "Bilan initial de l’HTA", "multi", 5,
    "Examens de première intention chez un hypertendu ?",
    ["Kaliémie, créatinine, glycémie, lipides, ECG"],
    ["Rein", "Métabolique", "Cœur"],
    "Bilan OMS",
    "Bilan initial : kaliémie (sans garrot prolongé), créatininémie et DFG, natrémie, glycémie à jeun, bilan lipidique, recherche d’albuminurie ou de protéinurie (rapport albumine/créatinine urinaire), bandelette urinaire (hématurie), ECG de repos (HVG, troubles du rythme). Échocardiographie selon le contexte.",
    HAS, saisie=multiple("+Kaliémie", "+Créatininémie et DFG", "+ECG de repos", "Scanner des surrénales", "Coronarographie", "Scintigraphie myocardique")))
C(Carte("hta-w-annonce-obj", "224-13", "prises-en-charge", "Consultation d’annonce de l’HTA", "single", 6,
    "Consultation d’annonce de l’HTA : élément clé à aborder ?",
    ["Risques et objectifs tensionnels"],
    ["Éducation", "Adhésion", "Explications"],
    "Alliance thérapeutique",
    "La consultation d’annonce explique la maladie et ses risques, fixe les objectifs tensionnels, présente les règles hygiéno-diététiques et le traitement, enseigne l’automesure et favorise l’adhésion.",
    HAS, saisie=unique("+Risques et objectifs tensionnels", "Prescription d’une IRM cérébrale", "Arrêt de travail", "Orientation chez le néphrologue pour chaque patient")))
C(Carte("hta-w-ei-ica", "224-15", "medicaments", "Effets indésirables des antihypertenseurs", "single", 6,
    "Effet indésirable typique des inhibiteurs calciques dihydropyridiniques ?",
    ["Œdèmes des membres inférieurs"],
    ["Vasodilatation", "Chevilles", "Amlodipine"],
    "Vasodilatation artériolaire",
    "Inhibiteurs calciques dihydropyridiniques : œdèmes des chevilles, céphalées, flush. IEC : toux, angio-œdème, hyperkaliémie. Thiazidiques : hypokaliémie, hyponatrémie, hyperuricémie.",
    ESC, saisie=unique("+Œdèmes des membres inférieurs", "Toux sèche", "Hyperkaliémie", "Bradycardie sévère avec bloc atrioventriculaire")))
C(Carte("hta-w-age-hypoto", "224-17", "prises-en-charge", "HTA du sujet âgé", "single", 6,
    "HTA du sujet de plus de 80 ans : principe de traitement ?",
    ["Débuter en monothérapie à faible dose"],
    ["Prudence", "Chute", "Fragilité"],
    "Titration lente",
    "Chez le sujet de plus de 80 ans, le traitement est bénéfique : débuter par une monothérapie à faible dose, augmenter lentement, rechercher l’hypotension orthostatique et adapter l’objectif à la fragilité.",
    ESC, saisie=unique("+Débuter en monothérapie à faible dose", "Pas de traitement", "Trithérapie d’emblée", "Objectif de PAS inférieur à 110 mmHg en quelques jours")))
C(Carte("hta-w-eval-fdr", "224-05", "methodologie", "Évaluation initiale de l’HTA", "single", 6,
    "Évaluation initiale d’une HTA : outil pour estimer le risque cardiovasculaire ?",
    ["SCORE2"],
    ["Risque à 10 ans", "Tables", "Âge"],
    "Score européen",
    "L’évaluation initiale estime le risque cardiovasculaire global (SCORE2, SCORE2-OP après 70 ans), recherche une atteinte des organes cibles et des signes d’HTA secondaire.",
    ESC, saisie=unique("+SCORE2", "CHA2DS2-VASc", "HAS-BLED", "Score de Wells pour l’embolie pulmonaire")))
C(Carte("hta-w-sec-hyperaldo", "224-08", "etiologies", "HTA secondaire", "single", 6,
    "HTA avec hypokaliémie spontanée : cause secondaire à évoquer ?",
    ["Hyperaldostéronisme primaire"],
    ["Rénine", "Kaliurèse", "Surrénale"],
    "Excès minéralocorticoïde",
    "Une hypokaliémie spontanée ou sous faible dose de diurétique fait évoquer un hyperaldostéronisme primaire (dosage aldostérone-rénine). Triade de Ménard : phéochromocytome. Souffle abdominal : sténose de l’artère rénale.",
    SFHTA, saisie=unique("+Hyperaldostéronisme primaire", "Phéochromocytome", "Hypothyroïdie", "Coarctation de l’aorte de l’enfant")))
C(Carte("hta-w-enf-brassard", "224-22", "methodologie", "Mesure de la PA chez l’enfant", "single", 6,
    "Mesure de la PA de l’enfant : taille du brassard ?",
    ["Adaptée au bras"],
    ["Largeur", "Circonférence", "Surestimation"],
    "Erreur de mesure",
    "Chez l’enfant, le brassard doit couvrir environ 2/3 de la longueur du bras et 80 à 100 % de sa circonférence ; un brassard trop petit surestime la PA. Mesure annuelle dès 3 ans.",
    PED, saisie=unique("+Adaptée au bras", "Brassard adulte standard", "Brassard de cuisse", "Brassard le plus petit possible pour plus de précision")))
C(Carte("hta-w-bio-ecg", "224-06", "imagerie", "Examens de l’HTA", "single", 6,
    "Examen de première intention recherchant une hypertrophie ventriculaire gauche ?",
    ["ECG"],
    ["Sokolow", "Repolarisation", "Douze dérivations"],
    "Retentissement cardiaque",
    "Bilan initial de l’HTA : kaliémie, créatinine et DFG, glycémie, bilan lipidique, albuminurie ou protéinurie, ECG (HVG, troubles de repolarisation, fibrillation atriale).",
    HAS, saisie=unique("+ECG", "Coronarographie", "IRM cardiaque", "Échographie transœsophagienne")))
C(Carte("hta-w-def-mapa", "224-01", "seuils", "Définition de l’HTA", "single", 6,
    "Seuil d’HTA en MAPA sur les 24 heures ?",
    ["130/80 mmHg"],
    ["Ambulatoire", "Moyenne", "Nycthémère"],
    "Mesure continue",
    "Seuils d’HTA : cabinet ≥ 140/90 ; automesure ≥ 135/85 ; MAPA diurne ≥ 135/85, nocturne ≥ 120/70, 24 h ≥ 130/80 mmHg.",
    ESC, saisie=unique("+130/80 mmHg", "140/90 mmHg", "160/100 mmHg", "120/70 mmHg en moyenne diurne")))
C(Carte("hta-w-enf-def-ado", "224-21", "seuils", "HTA de l’enfant", "single", 6,
    "Adolescent de {13-17} ans : seuil définissant l’HTA ?",
    ["130/80 mmHg"],
    ["Adulte", "Percentile", "Âge"],
    "Seuil fixe",
    "Avant 13 ans, HTA = PA ≥ 95e percentile pour l’âge, le sexe et la taille. À partir de 13 ans, seuils fixes : ≥ 130/80 mmHg (AAP 2017).",
    PED, saisie=unique("+130/80 mmHg", "95e percentile", "110/70 mmHg", "160/100 mmHg mesurée à deux reprises")))
C(Carte("hta-w-organes-fo", "224-07", "complications", "Organes cibles de l’HTA", "single", 6,
    "Fond d’œil d’une HTA chronique : lésion typique ?",
    ["Signe du croisement"],
    ["Artérioles", "Rétine", "Veines"],
    "Artériosclérose rétinienne",
    "La rétinopathie hypertensive chronique associe rétrécissement artériolaire et signe du croisement ; hémorragies, nodules cotonneux et œdème papillaire signent une HTA maligne.",
    ESC, saisie=unique("+Signe du croisement", "Néovaisseaux prérétiniens", "Drusen", "Décollement de rétine rhegmatogène")))
C(Carte("hta-w-urg-pec", "224-11", "prises-en-charge", "Urgence hypertensive", "single", 6,
    "PA 190/110 sans atteinte aiguë d’organe : conduite ?",
    ["Traitement oral, suivi rapproché"],
    ["Organe", "Ambulatoire", "Contrôle"],
    "Pas d’urgence vraie",
    "Une HTA sévère sans atteinte aiguë d’organe n’est pas une urgence hypertensive : pas de baisse brutale, traitement oral, contrôle en quelques jours. L’urgence hypertensive (atteinte aiguë) justifie un traitement IV en unité de soins.",
    ESC, saisie=unique("+Traitement oral, suivi rapproché", "Nicardipine IV", "Nifédipine sublinguale", "Hospitalisation en réanimation pour baisse rapide")))
C(Carte("hta-w-strat-bi", "224-14", "medicaments", "Stratégie médicamenteuse de l’HTA", "single", 6,
    "HTA confirmée sans fragilité : traitement initial recommandé ?",
    ["Bithérapie fixe à faible dose"],
    ["Association", "Comprimé unique", "Observance"],
    "Combinaison d’emblée",
    "L’ESC recommande d’emblée une bithérapie à faible dose en un comprimé (IEC ou ARA2 + inhibiteur calcique ou diurétique), puis trithérapie, puis spironolactone. Monothérapie si sujet âgé fragile ou PA peu élevée.",
    ESC, saisie=unique("+Bithérapie fixe à faible dose", "Bêtabloquant", "Diurétique de l’anse", "Quadrithérapie d’emblée à forte dose")))
C(Carte("hta-w-mesure-bras", "224-04", "methodologie", "Mesure de la PA", "single", 6,
    "Première consultation : PA différente aux deux bras. Bras de référence ?",
    ["Le bras le plus élevé"],
    ["Comparaison", "Asymétrie", "Suivi"],
    "Mesures ultérieures",
    "Lors de la première mesure, la PA est mesurée aux deux bras ; le bras ayant la valeur la plus élevée sert de référence. Une différence > 15-20 mmHg fait rechercher une sténose sous-clavière.",
    ESC, saisie=unique("+Le bras le plus élevé", "Le bras gauche", "Le bras dominant", "La moyenne des deux bras arrondie à l’unité")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("hta-z-ur1", "224-11", "prises-en-charge", "Urgence hypertensive", "truefalse", 5,
    "Urgence hypertensive : vrai ou faux ?",
    ["Vrai"],
    ["Organe", "Unité", "Rythme"],
    "Définition",
    "L’urgence hypertensive associe une PA très élevée à une atteinte aiguë d’organe cible et justifie un traitement IV en unité de soins, sans baisse brutale ; une HTA sévère sans atteinte aiguë relève d’une baisse progressive en ambulatoire.",
    ESC, saisie=vrai_faux("V Elle associe une atteinte aiguë d’organe | Elle se définit par le chiffre tensionnel isolé",
                          "V Elle justifie un traitement IV en unité de soins | Elle se traite par simple surveillance à domicile",
                          "V La baisse ne doit pas être brutale | La PA doit être normalisée en quelques minutes")))
C(Carte("hta-z-ur2", "224-11", "signes", "Atteintes d’organe", "multi", 5,
    "HTA très élevée : atteintes aiguës d’organe définissant l’urgence hypertensive ?",
    ["Œdème aigu du poumon", "Encéphalopathie hypertensive", "Dissection aortique"],
    ["Alvéoles", "Cerveau", "Aorte"],
    "Organes cibles",
    "Atteintes aiguës d’organe : œdème aigu du poumon, syndrome coronarien aigu, encéphalopathie hypertensive, AVC, dissection aortique, insuffisance rénale aiguë, éclampsie, HTA maligne (rétinopathie avec œdème papillaire).",
    ESC, saisie=multiple("+Œdème aigu du poumon", "+Encéphalopathie hypertensive", "+Dissection aortique", "Céphalée banale isolée", "Épistaxis antérieure contrôlée")))
C(Carte("hta-z-ur3", "224-11", "maladies", "HTA maligne", "single", 5,
    "HTA maligne : atteinte du fond d’œil caractéristique ?",
    ["Œdème papillaire"],
    ["Rétine", "Nerf optique", "Stade"],
    "Fond d’œil",
    "L’HTA maligne associe une PA très élevée à une rétinopathie sévère (hémorragies, exsudats, œdème papillaire), souvent une insuffisance rénale et une microangiopathie thrombotique (schizocytes).",
    SFHTA, saisie=unique("+Œdème papillaire", "Rétinite pigmentaire", "Décollement postérieur du vitré", "Drusen maculaires")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("hta-s-ei1", "224-15", "medicaments", "IEC et sténose", "single", 5,
    "IEC : contre-indication vasculaire rénale ?",
    ["Sténose bilatérale des artères rénales"],
    ["Créatinine", "Filtration", "Angiotensine"],
    "Contre-indication",
    "IEC et ARA2 : contre-indiqués pendant la grossesse et en cas de sténose bilatérale des artères rénales (ou sur rein unique) ; effets indésirables : toux (IEC), angio-œdème, hyperkaliémie, insuffisance rénale fonctionnelle.",
    ESC, saisie=unique("+Sténose bilatérale des artères rénales", "Diabète de type 2", "Insuffisance cardiaque à fraction d’éjection réduite", "Microalbuminurie")))
C(Carte("hta-s-ei2", "224-15", "medicaments", "Inhibiteurs calciques bradycardisants", "single", 5,
    "Vérapamil : contre-indication cardiaque ?",
    ["BAV de haut degré"],
    ["Conduction", "Bradycardie", "Nœud"],
    "Contre-indication",
    "Les inhibiteurs calciques bradycardisants (vérapamil, diltiazem) sont contre-indiqués en cas de BAV de haut degré, de bradycardie sévère et d’insuffisance cardiaque à FE réduite ; les bêtabloquants aussi en cas de BAV de haut degré ; IEC : angio-œdème.",
    ESC, saisie=unique("+BAV de haut degré", "Fibrillation atriale rapide", "Tachycardie sinusale", "HTA systolique isolée")))
C(Carte("hta-s-mes1", "224-04", "signes", "Différence entre bras", "single", 5,
    "PA : différence entre les deux bras faisant rechercher une sténose sous-clavière ?",
    ["> 15 à 20 mmHg"],
    ["Bras", "Artère", "Asymétrie"],
    "Mesure",
    "À la première consultation, la PA est mesurée aux deux bras ; le bras ayant la valeur la plus élevée sert de référence ; une différence > 15-20 mmHg fait rechercher une sténose de l’artère sous-clavière.",
    ESC, saisie=unique("+> 15 à 20 mmHg", "> 2 mmHg", "> 5 mmHg", "Plus de 60 mmHg")))
C(Carte("hta-s-mes2", "224-04", "signes", "Effet blouse blanche", "single", 5,
    "PA élevée au cabinet, normale en automesure : diagnostic ?",
    ["HTA blouse blanche"],
    ["Hors du cabinet", "MAPA", "Stress"],
    "Confirmation",
    "L’HTA se confirme hors du cabinet (automesure ou MAPA), ce qui dépiste l’effet blouse blanche (PA élevée seulement au cabinet) et l’HTA masquée (normale au cabinet, élevée en dehors).",
    SFHTA, saisie=unique("+HTA blouse blanche", "HTA masquée", "HTA résistante au traitement", "HTA maligne")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("hta-q-st1", "224-14", "seuils", "Cible en automesure", "single", 5,
    "HTA traitée : objectif minimal en automesure ?",
    ["< 135/85 mmHg"],
    ["Domicile", "Contrôle", "Seuil"],
    "Cible",
    "Objectif minimal : < 140/90 mmHg au cabinet, < 135/85 mmHg en automesure ou en MAPA diurne ; l’ESC 2024 vise 120-129 mmHg de systolique si toléré ; stratégie : bithérapie fixe à faible dose, puis pleine dose, puis trithérapie (IEC ou ARA2 + inhibiteur calcique + thiazidique), puis spironolactone.",
    SFHTA, saisie=unique("+< 135/85 mmHg", "< 150/95 mmHg", "< 160/100 mmHg", "< 110/70 mmHg en position assise")))
C(Carte("hta-q-st2", "224-14", "medicaments", "Trithérapie", "multi", 5,
    "Trithérapie antihypertensive recommandée : classes associées ?",
    ["IEC ou ARA2", "Inhibiteur calcique", "Diurétique thiazidique"],
    ["Association", "Synergie", "Combinaison"],
    "Classes",
    "La trithérapie de référence associe un bloqueur du système rénine-angiotensine, un inhibiteur calcique et un diurétique thiazidique ; en cas d’HTA résistante, ajouter la spironolactone.",
    ESC, saisie=multiple("+IEC ou ARA2", "+Inhibiteur calcique", "+Diurétique thiazidique", "Alphabloquant", "Antihypertenseur central")))
C(Carte("hta-q-sec1", "224-09", "etiologies", "Phéochromocytome", "single", 5,
    "HTA avec céphalées, sueurs et palpitations : cause à évoquer ?",
    ["Phéochromocytome"],
    ["Triade de Ménard", "Catécholamines", "Paroxysme"],
    "Cause",
    "Causes d’HTA secondaire : hyperaldostéronisme primaire, sténose de l’artère rénale, phéochromocytome (triade de Ménard : céphalées, sueurs, palpitations), syndrome d’apnées du sommeil, maladie rénale, coarctation, médicaments (AINS, corticoïdes, œstroprogestatifs, anti-VEGF).",
    SFHTA, saisie=unique("+Phéochromocytome", "Hyperaldostéronisme primaire", "Coarctation de l’aorte", "Hypothyroïdie")))
C(Carte("hta-q-sec2", "224-09", "medicaments", "Anti-VEGF", "single", 6,
    "Chimiothérapie connue pour induire une HTA ?",
    ["Anti-VEGF"],
    ["Angiogenèse", "Bévacizumab", "Oncologie"],
    "Iatrogénie",
    "Les anti-angiogéniques (anti-VEGF : bévacizumab, inhibiteurs de tyrosine kinase) induisent fréquemment une HTA.",
    SFHTA, saisie=unique("+Anti-VEGF", "Anti-CD20", "Hormonothérapie anti-aromatase", "Méthotrexate")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("hta-j-def1", "224-01", "seuils", "HTA : automesure", "single", 4,
    "Seuil d’HTA en automesure tensionnelle ?",
    ["135/85 mmHg"],
    ["Domicile", "Règle des 3"],
    "Seuil",
    "HTA : ≥ 140/90 mmHg au cabinet ; en automesure ou MAPA diurne ≥ 135/85 ; MAPA des 24 h ≥ 130/80 ; MAPA nocturne ≥ 120/70.",
    SFHTA, saisie=unique("+135/85 mmHg", "140/90 mmHg", "130/80 mmHg", "120/70 mmHg")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("hta-h-enf1", "224-21", "seuils", "HTA de l’enfant : mesures", "truefalse", 5,
    "HTA de l’enfant : vrai ou faux ?",
    ["Seuil de l’adulte à partir de 13 ans"],
    ["Percentile", "Abaques"],
    "Définition",
    "Avant 13 ans : PA ≥ 95e percentile pour l’âge, le sexe et la taille, à 3 reprises, sur des abaques pédiatriques. À partir de 13 ans : seuil de 130/80 mmHg. Brassard adapté au bras.",
    PED, saisie=vrai_faux("V Les normes tiennent compte de la taille | Les normes ignorent la taille de l’enfant",
                          "V Le diagnostic demande 3 mesures élevées | Une mesure élevée suffit au diagnostic",
                          "F Le brassard adulte convient à l’enfant de 6 ans | Le brassard doit être adapté au bras de l’enfant")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("hta-g-sec1", "224-08", "signes", "HTA secondaire : SAOS", "single", 5,
    "HTA résistante, ronflements, somnolence diurne, obésité : cause secondaire à rechercher ?",
    ["Apnées du sommeil"],
    ["Nuit", "Somnolence"],
    "Orientation",
    "Orientent vers une HTA secondaire : âge < 40 ans, HTA sévère ou résistante, hypokaliémie, triade de Ménard, souffle abdominal, ronflements et somnolence (SAOS), insuffisance rénale, prise de toxiques (réglisse, AINS, contraception).",
    ESC, saisie=unique("+Apnées du sommeil", "Coarctation aortique", "Hyperthyroïdie", "Phéochromocytome")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("hta-f-org1", "224-07", "signes", "HTA maligne : fond d’œil", "single", 6,
    "Fond d’œil d’un hypertendu sévère : signe d’HTA maligne ?",
    ["Œdème papillaire"],
    ["Urgence", "Stade"],
    "Rétinopathie",
    "Retentissement de l’HTA : HVG, insuffisance cardiaque, AVC, néphroangiosclérose, artériopathie ; fond d’œil : signe du croisement (chronique), hémorragies, nodules cotonneux, œdème papillaire signant une HTA maligne.",
    ESC, saisie=unique("+Œdème papillaire", "Signe du croisement", "Rétrécissement artériolaire", "Drusen maculaires")))
C(Carte("hta-f-bio1", "224-06", "biologie", "HTA : protéinurie", "single", 5,
    "Bilan initial d’HTA : examen urinaire simple recommandé ?",
    ["Bandelette urinaire"],
    ["Protéines", "Sang"],
    "Urines",
    "Bilan de première intention de l’HTA : kaliémie (sans garrot prolongé), créatininémie et DFG, glycémie, bilan lipidique, protéinurie ou albuminurie (bandelette ou rapport albumine/créatinine), ECG 12 dérivations.",
    HAS, saisie=unique("+Bandelette urinaire", "ECBU", "Calciurie des 24 h", "Cytologie urinaire")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("hta-d-eval1", "224-05", "scores", "SCORE2-OP", "single", 4,
    "HTA après 70 ans : score de risque cardiovasculaire ?",
    ["SCORE2-OP"],
    ["Âge", "Dix ans"],
    "Score",
    "Évaluation initiale d’une HTA : risque cardiovasculaire global (SCORE2, SCORE2-OP après 70 ans), atteinte des organes cibles (ECG, créatinine et DFG, protéinurie, fond d’œil si HTA sévère : rétinopathie), recherche d’une HTA secondaire (rénale associée, hyperaldostéronisme : kaliémie).",
    ESC, saisie=unique("+SCORE2-OP", "CHA2DS2-VASc", "Score de Wells", "HAS-BLED")))
C(Carte("hta-d-eval2", "224-05", "biologie", "Bilan initial de l’HTA", "multi", 5,
    "HTA : examens du bilan initial ?",
    ["Kaliémie, créatinine, protéinurie, ECG, glycémie, lipides"],
    ["Organes cibles", "Secondaire"],
    "Bilan",
    "Bilan : kaliémie, créatinine et DFG, protéinurie (ou albuminurie), glycémie à jeun, bilan lipidique, ECG.",
    ESC, saisie=multiple("+Kaliémie", "+Créatininémie", "+ECG", "Scintigraphie myocardique de dépistage", "Dosage de la CRP")))
C(Carte("hta-d-ped1", "224-22", "signes", "PA de l’enfant : brassard", "single", 4,
    "Mesure de PA chez l’enfant : largeur du brassard ?",
    ["≈ 40 % du périmètre brachial"],
    ["Circonférence", "Taille adaptée"],
    "Brassard",
    "Chez l’enfant : brassard adapté, largeur ≈ 40 % du périmètre brachial, poche couvrant 80-100 % de la circonférence ; mesure annuelle dès 3 ans (avant en cas de facteur de risque) ; interprétation selon les percentiles pour l’âge, le sexe et la taille.",
    PED, saisie=unique("+≈ 40 % du périmètre brachial", "≈ 10 % du périmètre brachial", "≈ 90 % du périmètre brachial", "Brassard adulte standard")))
C(Carte("hta-d-ped2", "224-22", "scores", "HTA de l’enfant", "single", 5,
    "PA de l’enfant : référence d’interprétation ?",
    ["Percentiles selon âge, sexe, taille"],
    ["Courbes", "Normes"],
    "Référence",
    "HTA de l’enfant : PA ≥ 95e percentile pour l’âge, le sexe et la taille, à plusieurs reprises.",
    PED, saisie=unique("+Percentiles selon âge, sexe, taille", "Seuil adulte 140/90", "Poids", "Fréquence cardiaque")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("hta-n-sit1", "224-16", "medicaments", "Antihypertenseur selon le terrain", "match", 5,
    "Associer situation et antihypertenseur",
    ["Associer"],
    ["Terrain", "Grossesse"],
    "Choix",
    "Insuffisance cardiaque : IEC, bêtabloquant, antagoniste minéralocorticoïde ; grossesse : labétalol, nicardipine, méthyldopa ; diabète avec albuminurie : IEC ou ARA2 ; post-infarctus : bêtabloquant et IEC.",
    ESC, saisie=appariement(("Grossesse", "Méthyldopa"), ("Diabète avec albuminurie", "ARA2"), ("Post-infarctus", "Bêtabloquant"), ("Urgence obstétricale", "Nicardipine"))))
C(Carte("hta-n-sec1", "224-20", "prises-en-charge", "Hyperaldostéronisme bilatéral", "single", 5,
    "Hyperaldostéronisme par hyperplasie bilatérale : traitement ?",
    ["Spironolactone"],
    ["Surrénales", "Médical"],
    "Traitement",
    "Hyperaldostéronisme primaire : adénome unilatéral → surrénalectomie ; hyperplasie bilatérale → traitement médical par spironolactone.",
    SFHTA, saisie=unique("+Spironolactone", "Surrénalectomie bilatérale", "Hydrochlorothiazide", "Furosémide")))
C(Carte("hta-n-dem1", "224-10", "prises-en-charge", "Dépistage de l’hyperaldostéronisme", "order", 5,
    "Hyperaldostéronisme : ordre de la démarche",
    ["Ordre"],
    ["Rénine", "Surrénale"],
    "Étapes",
    "Kaliémie normalisée et traitements interférents arrêtés, puis rapport aldostérone/rénine, confirmation, puis scanner surrénalien si confirmé, puis cathétérisme des veines surrénales avant chirurgie.",
    SFHTA, saisie=ordre("Arrêt des traitements interférents", "Rapport aldostérone/rénine", "Confirmation", "Scanner surrénalien", "Cathétérisme surrénalien")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("hta-r-urg1", "224-18", "medicaments", "Urgence hypertensive : traitement", "multiple", 5,
    "Urgence hypertensive : antihypertenseurs IV ?",
    ["Nicardipine", "Labétalol", "Urapidil"],
    ["Seringue", "Paliers"],
    "Traitement",
    "Urgence hypertensive (atteinte d’organe aiguë) : traitement IV à la seringue électrique (nicardipine, labétalol, urapidil, nitroglycérine si OAP), baisse de ≈ 25 % dans les premières heures, sans normaliser brutalement.",
    ESC, saisie=multiple("+Nicardipine", "+Labétalol", "+Urapidil", "Nifédipine sublinguale", "Furosémide en monothérapie")))
C(Carte("hta-r-urg2", "224-18", "seuils", "Baisse tensionnelle en urgence", "single", 5,
    "Urgence hypertensive : baisse de la PA visée dans les premières heures ?",
    ["≈ 25 %"],
    ["Ischémie", "Autorégulation"],
    "Objectif",
    "Baisse de la pression artérielle moyenne de ≈ 25 % dans les premières heures (autorégulation cérébrale), sauf dissection aortique (PAS < 120 rapidement).",
    ESC, saisie=unique("+≈ 25 %", "≈ 75 %", "Normalisation immédiate", "≈ 5 %")))
C(Carte("hta-r-age1", "224-17", "prises-en-charge", "HTA après 80 ans", "multiple", 5,
    "HTA du sujet de plus de 80 ans : particularités ?",
    ["Introduction progressive", "Bithérapie au plus en général", "Rechercher l’hypotension orthostatique", "Surveiller la fonction rénale"],
    ["Robuste", "Fragile"],
    "Sujet âgé",
    "Objectif adapté à la fragilité (plus bas chez le sujet robuste), introduction progressive, limiter le nombre de médicaments (bithérapie au plus en général), rechercher l’hypotension orthostatique, surveiller fonction rénale et ionogramme, prudence si insuffisance cardiaque ou chutes.",
    SFHTA, saisie=multiple("+Introduction progressive", "+Bithérapie au plus en général", "+Rechercher l’hypotension orthostatique", "+Surveiller la fonction rénale", "Quadrithérapie d’emblée", "Pas de traitement après 80 ans")))
C(Carte("hta-r-enf1", "224-23", "etiologies", "HTA de l’enfant", "match", 5,
    "Associer âge et cause d’HTA de l’enfant",
    ["Associer"],
    ["Âge", "Rein"],
    "Étiologies",
    "Chez le jeune enfant, l’HTA est souvent secondaire : néphropathies, sténose de l’artère rénale, coarctation de l’aorte ; chez l’adolescent, l’HTA essentielle liée à l’obésité domine.",
    PED, saisie=appariement(("Adolescent obèse", "HTA essentielle"), ("Pouls fémoraux faibles", "Coarctation"), ("Souffle abdominal", "Sténose de l’artère rénale"), ("Jeune enfant", "HTA secondaire"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("hta-t-res1", "224-12", "maladies", "HTA résistante", "truefalse", 4,
    "HTA résistante : vrai ou faux ?",
    ["Évaluer"],
    ["Trithérapie", "Diurétique"],
    "Définition",
    "HTA résistante : PA non contrôlée malgré une trithérapie à doses optimales incluant un diurétique thiazidique, confirmée hors cabinet (MAPA ou automesure), après vérification de l’observance ; rechercher une HTA secondaire ; ajouter la spironolactone en 4e ligne.",
    SFHTA, saisie=vrai_faux("V Confirmée hors cabinet | Confirmée par une mesure au cabinet", "V Après vérification de l’observance | Observance sans importance", "V Spironolactone en 4e ligne | Bêta-bloquant de première intention en 4e ligne")))
C(Carte("hta-t-res2", "224-12", "medicaments", "4e ligne de l’HTA résistante", "single", 4,
    "HTA résistante confirmée : médicament ajouté ?",
    ["Spironolactone"],
    ["Quadrithérapie", "Kaliémie"],
    "Traitement",
    "En 4e ligne : spironolactone (12,5 à 50 mg/j) sous surveillance de la kaliémie et de la créatinine ; bêta-bloquant ou alpha-bloquant si contre-indication.",
    SFHTA, saisie=unique("+Spironolactone", "Furosémide", "Clonidine d’emblée", "Minoxidil oral")))
C(Carte("hta-t-epi1", "224-02", "sante-publique", "Épidémiologie de l’HTA", "truefalse", 3,
    "HTA en France : vrai ou faux ?",
    ["Évaluer"],
    ["Adultes", "Contrôle"],
    "Épidémiologie",
    "≈ 30 % des adultes hypertendus (≈ 17 millions), dont près de la moitié l’ignorent ; la moitié des traités ne sont pas contrôlés ; l’HTA est un facteur majeur d’AVC, de cardiopathie et de néphropathie.",
    SFHTA, saisie=vrai_faux("V Environ 30 % des adultes | Environ 3 % des adultes", "V La moitié des traités non contrôlés | Plus de 95 % des traités contrôlés", "V Facteur majeur d’AVC | Sans lien avec l’AVC")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("hta-o-sui1", "224-19", "prises-en-charge", "Suivi au long cours de l’HTA", "multiple", 3,
    "HTA équilibrée : suivi au long cours ?",
    ["Automesure tensionnelle", "Créatinine et kaliémie annuelles", "ECG régulier", "Tolérance du traitement"],
    ["Observance", "Organes cibles"],
    "Suivi",
    "Suivi : consultation tous les 3 à 6 mois (observance, tolérance, automesure), créatinine, kaliémie, protéinurie annuelles, bilan lipidique et glycémie selon le risque, ECG régulier (tous les 3 à 5 ans si normal), recherche d’atteinte des organes cibles.",
    SFHTA, saisie=multiple("+Automesure tensionnelle", "+Créatinine et kaliémie annuelles", "+ECG régulier", "+Tolérance du traitement", "Échographie cardiaque mensuelle", "Holter ECG annuel")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("hta-i-phy1", "224-03", "mecanismes", "HTA : mécanismes", "multiple", 4,
    "HTA essentielle : mécanismes ?",
    ["Rétention sodée", "Activation du système rénine-angiotensine", "Hyperactivité sympathique", "Rigidité artérielle"],
    ["Multifactoriel", "Sujet âgé"],
    "Physiopathologie",
    "L’HTA essentielle est multifactorielle : génétique, rétention sodée, activation du système rénine-angiotensine-aldostérone, hyperactivité sympathique, dysfonction endothéliale, rigidité artérielle (HTA systolique du sujet âgé).",
    ESC, saisie=multiple("+Rétention sodée", "+Activation du système rénine-angiotensine", "+Hyperactivité sympathique", "+Rigidité artérielle", "Hypovolémie chronique", "Vasodilatation artériolaire")))
C(Carte("hta-i-phy2", "224-03", "mecanismes", "HTA systolique du sujet âgé", "unique", 4,
    "HTA systolique isolée du sujet âgé : mécanisme principal ?",
    ["Rigidité artérielle"],
    ["Pression pulsée", "Aorte"],
    "Sujet âgé",
    "Avec l’âge, la rigidité des grosses artères augmente la pression systolique et la pression pulsée, avec baisse de la diastolique : HTA systolique isolée.",
    ESC, saisie=unique("+Rigidité artérielle", "Hyperaldostéronisme primaire", "Sténose de l’artère rénale", "Hyperthyroïdie")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("hta-n2-sec1", "224-08", "signes", "HTA secondaire : orientation", "multiple", 3,
    "Éléments orientant vers une HTA secondaire ?",
    ["HTA avant 30 ans", "Hypokaliémie", "HTA résistante", "Aggravation rapide"],
    ["Pression", "Cause"],
    "Orientation",
    "HTA secondaire à évoquer si : sujet jeune (< 30 ans), HTA sévère ou d’aggravation rapide, résistante à une trithérapie, hypokaliémie (dosage aldostérone-rénine), créatinine élevée ou souffle abdominal, signes d’hypercorticisme (faciès cushingoïde), triade céphalées-sueurs-palpitations, atteinte d’organe disproportionnée.",
    SFHTA, saisie=multiple("+HTA avant 30 ans", "+Hypokaliémie", "+HTA résistante", "+Aggravation rapide", "HTA de grade 1 après 65 ans", "Antécédent familial d’HTA essentielle")))
C(Carte("hta-n2-ei1", "224-15", "medicaments", "Effets indésirables des antihypertenseurs", "match", 3,
    "Antihypertenseur et effet indésirable : appariez.",
    ["Appariement"],
    ["Pression", "Tolérance"],
    "Tolérance",
    "IEC : toux, angio-œdème, hyperkaliémie, insuffisance rénale fonctionnelle (sténose bilatérale des artères rénales ou sur rein unique). Thiazidiques : hypokaliémie, hyponatrémie, hyperuricémie. Dihydropyridines : œdèmes des membres inférieurs. Bêtabloquants : bradycardie, asthénie. Inhibiteurs calciques bradycardisants : contre-indiqués avec bêtabloquant.",
    HAS, saisie=appariement(("IEC", "Toux sèche"), ("Thiazidique", "Hyperuricémie"), ("Amlodipine", "Œdèmes des chevilles"), ("Bêtabloquant", "Bradycardie"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("hta-q2-mes1", "224-04", "prises-en-charge", "Mesure de la pression artérielle", "truefalse", 2,
    "Mesure de la PA et diagnostic d’HTA : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pression", "Mesure"],
    "Mesure",
    "Mesure aux deux bras la première fois : le bras ayant la valeur la plus élevée sert de référence. L’HTA se confirme hors du cabinet : automesure (règle des 3 : 3 mesures matin et soir, 3 jours) ou MAPA. Effet blouse blanche : PA élevée seulement au cabinet ; HTA masquée : normale au cabinet.",
    SFHTA, saisie=vrai_faux("V Bras le plus élevé en référence | Bras le plus bas en référence", "V Confirmation hors du cabinet | Confirmation sur une mesure au cabinet", "V HTA masquée : normale au cabinet | HTA masquée : élevée au cabinet")))
C(Carte("hta-q2-ret1", "224-07", "complications", "Retentissement de l’HTA", "match", 3,
    "Organe cible et atteinte liée à l’HTA : appariez.",
    ["Appariement"],
    ["Pression", "Organe"],
    "Organes cibles",
    "Cœur : hypertrophie ventriculaire gauche, insuffisance cardiaque, coronaropathie, FA. Cerveau : AVC, troubles cognitifs. Rein : néphroangiosclérose, albuminurie. Rétine : rétinopathie (nodules cotonneux, hémorragies). Vaisseaux : AOMI, anévrisme, dissection aortique.",
    ESC, saisie=appariement(("Cœur", "Hypertrophie ventriculaire gauche"), ("Rétine", "Nodules cotonneux"), ("Rein", "Néphroangiosclérose"), ("Aorte", "Dissection"))))
C(Carte("hta-q2-eti1", "224-09", "etiologies", "Causes d’HTA secondaire", "match", 3,
    "Cause d’HTA secondaire et indice : appariez.",
    ["Appariement"],
    ["Pression", "Cause"],
    "Étiologies",
    "Hyperaldostéronisme primaire : hypokaliémie. Phéochromocytome : triade de Ménard (céphalées, sueurs, palpitations). Sténose de l’artère rénale : souffle abdominal, OAP flash. Syndrome d’apnées du sommeil : ronflement, somnolence. Médicaments : AINS, corticoïdes, inhibiteurs de tyrosine kinase, anti-VEGF.",
    SFHTA, saisie=appariement(("Hyperaldostéronisme primaire", "Hypokaliémie"), ("Phéochromocytome", "Céphalées, sueurs, palpitations"), ("Apnées du sommeil", "Somnolence diurne"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("hta-s2-enf1", "224-21", "seuils", "HTA de l’enfant", "truefalse", 3,
    "PA de l’enfant : abaques et percentiles, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Tension"],
    "Normes pédiatriques",
    "Chez l’enfant, la PA s’interprète sur des abaques pédiatriques selon l’âge, le sexe et la taille (AAP 2017) : HTA si PA ≥ 95e percentile à 3 reprises ; à partir de 13 ans, seuils fixes proches de l’adulte (≥ 130/80 mmHg). L’HTA de l’enfant est souvent secondaire (rénale) chez le jeune enfant.",
    PED, saisie=vrai_faux("V Abaques selon âge, sexe, taille | Seuil unique de 140/90", "V HTA ≥ 95e percentile | HTA ≥ 50e percentile", "V Petit enfant : souvent secondaire | Petit enfant : essentielle en règle")))
C(Carte("hta-s2-bil1", "224-06", "biologie", "HTA : bilan initial", "multiple", 2,
    "HTA : examens complémentaires de première intention ?",
    ["Kaliémie sans garrot prolongé", "Créatininémie et DFG", "Albuminurie", "ECG 12 dérivations"],
    ["Tension", "Bilan"],
    "Bilan initial",
    "Bilan initial d’une HTA : kaliémie (prélevée sans garrot prolongé), créatininémie avec DFG, natrémie, glycémie à jeun, bilan lipidique, albuminurie (ou protéinurie), ECG 12 dérivations (hypertrophie ventriculaire gauche, troubles de repolarisation, fibrillation atriale). Échocardiographie selon le contexte.",
    HAS, saisie=multiple("+Kaliémie sans garrot prolongé", "+Créatininémie et DFG", "+Albuminurie", "+ECG 12 dérivations", "Dosage de rénine de routine", "Angioscanner rénal")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("hta-w2-hap1", "224-10", "biologie", "Démarche diagnostique de l’hyperaldostéronisme", "order", 3,
    "Hyperaldostéronisme primaire suspecté : ordonner la démarche.",
    ["Ordre"],
    ["Aldostérone", "Surrénale"],
    "Étapes",
    "Suspicion d’HTA secondaire par hyperaldostéronisme (hypokaliémie, mais kaliémie normale possible) : rapport aldostérone/rénine élevé en conditions standardisées, confirmation (test de freinage), scanner des surrénales, puis cathétérisme des veines surrénales avant chirurgie pour latéraliser.",
    ESC, saisie=ordre("Rapport aldostérone sur rénine", "Test de confirmation", "Scanner des surrénales", "Cathétérisme des veines surrénales")))
C(Carte("hta-w2-trs1", "224-20", "prises-en-charge", "Traitement des HTA secondaires", "match", 3,
    "Associer chaque HTA secondaire à son traitement.",
    ["Appariement"],
    ["HTA", "Cause"],
    "Traitement",
    "Hyperaldostéronisme primaire : adénome unilatéral → surrénalectomie ; hyperplasie bilatérale → spironolactone. Phéochromocytome : chirurgie après préparation par alphabloquant. Sténose athéromateuse de l’artère rénale : traitement médical ; dysplasie fibromusculaire : angioplastie. SAOS : PPC.",
    SFHTA, saisie=appariement(("Hyperplasie surrénale bilatérale", "Spironolactone"), ("Phéochromocytome", "Chirurgie après alphabloquant"), ("Dysplasie fibromusculaire", "Angioplastie"), ("Apnées du sommeil", "Pression positive continue"))))
C(Carte("hta-w2-enf1", "224-23", "etiologies", "HTA de l’enfant", "truefalse", 3,
    "HTA de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Pression artérielle"],
    "Étiologies",
    "Chez le jeune enfant, l’HTA est plus souvent secondaire (rénale : néphropathies, uropathies, sténose de l’artère rénale ; coarctation de l’aorte ; endocrinienne). Chez l’adolescent, l’HTA essentielle liée à l’obésité domine. Prendre la PA aux 4 membres (coarctation) ; interpréter selon les abaques.",
    PED, saisie=vrai_faux("V Jeune enfant : HTA souvent secondaire | Jeune enfant : HTA souvent essentielle", "V Adolescent : obésité au premier plan | Adolescent : coarctation au premier plan", "V Pression aux 4 membres | Pression au bras droit et nulle part ailleurs")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("hta-b3-cab1", "224-01", "seuils", "HTA : seuil au cabinet", "unique", 1,
    "Seuil d’HTA en mesure de consultation ?",
    ["140/90 mmHg"],
    ["HTA", "Mesure"],
    "Cabinet",
    "HTA : PA ≥ 140/90 mmHg en consultation, confirmée par mesure hors cabinet : automesure ≥ 135/85 mmHg, MAPA ≥ 130/80 mmHg sur 24 h (≥ 135/85 le jour, ≥ 120/70 la nuit).",
    SFHTA, saisie=unique("+140/90 mmHg", "130/80 mmHg", "160/100 mmHg", "120/70 mmHg")))
C(Carte("hta-b3-nuit1", "224-01", "seuils", "MAPA : seuil nocturne", "unique", 3,
    "MAPA : seuil d’HTA nocturne ?",
    ["120/70 mmHg"],
    ["HTA", "Nuit"],
    "Nuit",
    "MAPA : HTA si moyenne ≥ 130/80 mmHg sur 24 h, ≥ 135/85 mmHg le jour, ≥ 120/70 mmHg la nuit.",
    ESC, saisie=unique("+120/70 mmHg", "135/85 mmHg", "140/90 mmHg", "110/60 mmHg")))
C(Carte("hta-b3-mal1", "224-11", "prises-en-charge", "HTA sévère sans atteinte aiguë", "truefalse", 2,
    "HTA sévère, urgence et HTA maligne : vrai ou faux ?",
    ["Vrai/Faux"],
    ["HTA", "Urgence"],
    "Urgence",
    "Urgence hypertensive : HTA sévère avec atteinte aiguë d’organe (œdème pulmonaire, syndrome coronarien aigu, AVC, dissection, encéphalopathie) ; HTA maligne : PA très élevée avec rétinopathie sévère (œdème papillaire, hémorragies), souvent une insuffisance rénale et une MAT ; une HTA sévère sans atteinte aiguë relève d’une baisse progressive en ambulatoire.",
    ESC, saisie=vrai_faux("V Sans atteinte aiguë : baisse progressive | Sans atteinte aiguë : baisse IV immédiate", "V HTA maligne : souvent atteinte rénale | HTA maligne : rein épargné", "V Œdème pulmonaire : urgence hypertensive | Œdème pulmonaire : simple HTA sévère")))
C(Carte("hta-b3-sec1", "224-08", "etiologies", "HTA secondaire : signes", "match", 2,
    "Signe d’orientation et HTA secondaire : appariez.",
    ["Appariement"],
    ["HTA", "Cause"],
    "Orientation",
    "Orientation vers une HTA secondaire : HTA avant 30 ans, sévère ou résistante, atteinte d’organe disproportionnée ; hypokaliémie (hyperaldostéronisme : dosage aldostérone-rénine), faciès cushingoïde (Cushing), triade céphalées-sueurs-palpitations (phéochromocytome), créatinine élevée (néphropathie), souffle et asymétrie des pouls fémoraux (coarctation chez le jeune), ronflements (apnées du sommeil).",
    SFHTA, saisie=appariement(("Faciès cushingoïde", "Hypercorticisme"), ("Pouls fémoraux faibles", "Coarctation aortique"), ("Céphalées, sueurs, palpitations", "Phéochromocytome"), ("Somnolence diurne", "Apnées du sommeil"))))

# --- couverture 2026-12 (vague 35) ---
C(Carte("hta-c3-abaq1", "224-21", "seuils", "HTA de l’enfant : interprétation", "unique", 2,
    "PA de l’enfant de moins de 13 ans : outil d’interprétation ?",
    ["Abaques selon l’âge, le sexe et la taille"],
    ["Enfant", "Pression"],
    "Outil",
    "HTA de l’enfant : avant 13 ans, la PA s’interprète sur des abaques pédiatriques selon l’âge, le sexe et la taille (HTA si PA ≥ 95e percentile à au moins 3 reprises) ; à partir de 13 ans, seuils fixes proches de l’adulte (≥ 130/80 mmHg) ; brassard adapté à la taille du bras.",
    PED, saisie=unique("+Abaques selon l’âge, le sexe et la taille", "Seuil fixe de 140/90 mmHg", "Seuil fixe de 100/60 mmHg", "Comparaison avec la PA parentale mesurée le même jour au cabinet")))
C(Carte("hta-c3-cog1", "224-07", "complications", "HTA : retentissement", "multiple", 2,
    "HTA chronique : complications ?",
    ["Troubles cognitifs", "Insuffisance cardiaque", "Fibrillation atriale"],
    ["Pression", "Organe cible"],
    "Complications",
    "Retentissement de l’HTA : cœur (hypertrophie ventriculaire gauche, insuffisance cardiaque, coronaropathie, FA), cerveau (AVC ischémique ou hémorragique, troubles cognitifs), rein (néphroangiosclérose, albuminurie), artères (AOMI, anévrisme, dissection), œil (rétinopathie).",
    ESC, saisie=multiple("+Troubles cognitifs", "+Insuffisance cardiaque", "+Fibrillation atriale", "Hypothyroïdie", "Hyperthyroïdie")))
C(Carte("hta-c3-fra1", "224-14", "prises-en-charge", "HTA du sujet âgé fragile", "unique", 2,
    "HTA du sujet âgé fragile : traitement initial ?",
    ["Monothérapie"],
    ["Sujet âgé", "Pression"],
    "Initial",
    "Stratégie médicamenteuse de l’HTA : bithérapie fixe à faible dose d’emblée (bloqueur du SRA + inhibiteur calcique ou diurétique thiazidique), puis trithérapie ; monothérapie si sujet âgé fragile ou PA limite, avec un objectif moins strict ; objectif minimal < 140/90 mmHg au cabinet (< 135/85 en automesure), 120-129 mmHg de systolique si toléré (ESC 2024).",
    ESC, saisie=unique("+Monothérapie", "Trithérapie fixe d’emblée", "Quadrithérapie avec spironolactone", "Abstention définitive")))
C(Carte("hta-c3-ci1", "224-15", "medicaments", "Antihypertenseurs : CI", "match", 2,
    "Antihypertenseur et contre-indication : appariez.",
    ["Appariement"],
    ["Contre-indication", "Pression"],
    "CI",
    "Contre-indications : IEC et ARA2 (grossesse, sténose bilatérale des artères rénales ou sur rein unique, hyperkaliémie, antécédent d’angio-œdème pour les IEC) ; bêtabloquants (asthme, BAV de haut degré non appareillé) ; inhibiteurs calciques bradycardisants (vérapamil, diltiazem : BAV, insuffisance cardiaque à FEVG réduite) ; diurétiques thiazidiques (goutte, hyponatrémie).",
    SFHTA, saisie=appariement(("IEC", "Antécédent d’angio-œdème"), ("Bêtabloquant", "Asthme"), ("Vérapamil", "BAV de haut degré"), ("Thiazidique", "Hyponatrémie"))))

# --- couverture 2026-12 (vague 36) ---
C(Carte("hta-d3-sec1", "224-10", "signes", "HTA secondaire : signes d’appel", "multiple", 2,
    "HTA : éléments faisant rechercher une cause secondaire ?",
    ["HTA avant 30 ans", "Hypokaliémie", "HTA résistante à trois médicaments"],
    ["Pression artérielle", "Bilan"],
    "Éléments",
    "Rechercher une HTA secondaire si : HTA avant 30 ans, HTA sévère (≥ 180/110) ou résistante, hypokaliémie, aggravation rapide, souffle abdominal, OAP flash, signes cliniques d’une cause (triade céphalées-sueurs-palpitations du phéochromocytome, signes d’hypercortisolisme, ronflement et somnolence de l’apnée du sommeil) ; dépistage de l’hyperaldostéronisme par le rapport aldostérone/rénine.",
    ESC, saisie=multiple("+HTA avant 30 ans", "+Hypokaliémie", "+HTA résistante à trois médicaments", "HTA de grade 1 après 70 ans", "HTA familiale chez un sujet âgé")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("hta-g3-mal1", "224-07", "complications", "HTA maligne : définition", "multiple", 3,
    "Urgence hypertensive : atteintes définissant l’atteinte aiguë d’organe ?",
    ["Œdème papillaire", "Encéphalopathie hypertensive", "Œdème aigu pulmonaire"],
    ["HTA", "Urgence"],
    "Organes",
    "Urgence hypertensive : HTA sévère avec atteinte aiguë d’organe cible : HTA maligne (rétinopathie stade III-IV : hémorragies, exsudats, œdème papillaire ; microangiopathie thrombotique ; insuffisance rénale), encéphalopathie hypertensive, AVC, OAP, SCA, dissection aortique, prééclampsie ; poussée hypertensive sans atteinte d’organe : pas d’urgence.",
    ESC, saisie=multiple("+Œdème papillaire", "+Encéphalopathie hypertensive", "+Œdème aigu pulmonaire", "Céphalée isolée sans signe associé", "Épistaxis bénigne")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("hta-h3-ped1", "224-22", "prises-en-charge", "PA de l’enfant : brassard", "multiple", 3,
    "Mesure de la PA chez l’enfant : règles ?",
    ["Poche couvrant 80-100 % du bras", "Mesures à plusieurs reprises", "Percentiles pour l’âge"],
    ["Enfant", "Tension"],
    "Mesure",
    "PA de l’enfant : mesure annuelle à partir de 3 ans (avant en cas de facteur de risque), brassard adapté (largeur ≈ 40 % du périmètre brachial, poche couvrant 80-100 % de la circonférence), au repos, à plusieurs reprises ; interprétation selon les percentiles pour l’âge, le sexe et la taille.",
    PED, saisie=multiple("+Poche couvrant 80-100 % du bras", "+Mesures à plusieurs reprises", "+Percentiles pour l’âge", "Seuil adulte de 140/90", "Mesure unique")))
C(Carte("hta-h3-def1", "224-01", "seuils", "HTA : définition", "truefalse", 1,
    "Définition de l’HTA : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tension", "Mesure"],
    "Seuils",
    "HTA : PA ≥ 140/90 mmHg en consultation, confirmée par mesure hors cabinet : automesure ou MAPA diurne ≥ 135/85, MAPA des 24 h ≥ 130/80.",
    SFHTA, saisie=vrai_faux("V Confirmée par mesure hors cabinet | Confirmée par une seconde mesure au cabinet", "V Automesure : seuil 135/85 | Automesure : seuil 140/90", "F MAPA des 24 h : seuil 140/90 | MAPA des 24 h : seuil 130/80")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("hta-i3-enf1", "224-21", "seuils", "HTA de l’enfant : définition", "truefalse", 3,
    "HTA chez l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Tension"],
    "Normes",
    "Chez l’enfant, l’HTA se définit par rapport à des normes pédiatriques selon l’âge, le sexe et la taille (PA ≥ 95e percentile, AAP 2017) ; à partir de 13 ans, seuils fixes proches de l’adulte : le seuil adulte de 130/80 s’applique.",
    PED, saisie=vrai_faux("V Normes selon l’âge, le sexe et la taille | Normes selon le poids", "V Dès 13 ans : seuil de 130/80 | Dès 13 ans : seuil de 160/100", "F HTA si PA ≥ 50e percentile | HTA si PA ≥ 95e percentile")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("hta-n3-def1", "224-01", "seuils", "HTA : définition et seuils", "truefalse", 2,
    "Définition de l’HTA : seuils de mesure, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tension", "Seuils"],
    "Seuils",
    "HTA : PA ≥ 140/90 mmHg en consultation, confirmée hors du cabinet : automesure ou MAPA de jour ≥ 135/85 mmHg, MAPA des 24 h ≥ 130/80 mmHg, MAPA de nuit ≥ 120/70 mmHg ; l’HTA de consultation isolée (effet blouse blanche) et l’HTA masquée sont dépistées par ces mesures ambulatoires.",
    SFHTA, saisie=vrai_faux("V Automesure : seuil 135/85 mmHg | Automesure : seuil 140/90 mmHg", "V Consultation : seuil 140/90 mmHg | Consultation : seuil 130/80 mmHg", "F MAPA des 24 h : seuil 135/85 mmHg | MAPA des 24 h : seuil 130/80 mmHg")))
C(Carte("hta-n3-ped1", "224-21", "seuils", "HTA de l’enfant", "unique", 2,
    "HTA de l’enfant : comment est-elle définie ?",
    ["PA ≥ 95e percentile pour l’âge à 3 reprises"],
    ["Enfant", "Tension"],
    "Pédiatrie",
    "Chez l’enfant, la pression artérielle s’interprète sur des abaques pédiatriques selon l’âge, le sexe et la taille ; HTA si PA ≥ 95e percentile à au moins 3 reprises ; à partir de 16 ans on applique les seuils de l’adulte ; l’HTA de l’enfant est plus souvent secondaire (rénale, coarctation) que chez l’adulte.",
    PED, saisie=unique("+PA ≥ 95e percentile pour l’âge à 3 reprises", "PA ≥ 140/90 mmHg dès l’âge de 6 ans", "PA ≥ 90e percentile lors d’une mesure isolée", "PA systolique supérieure à 100 + âge en années")))
C(Carte("hta-n3-cpl1", "224-07", "complications", "HTA : atteinte des organes cibles", "match", 2,
    "Associer chaque organe à son atteinte par l’HTA",
    ["Appariement"],
    ["Organes", "Tension"],
    "Retentissement",
    "Retentissement de l’HTA : cœur (hypertrophie ventriculaire gauche, coronaropathie, insuffisance cardiaque, FA), cerveau (AVC ischémique ou hémorragique, démence vasculaire), rein (néphroangiosclérose, albuminurie), artères (AOMI, anévrisme, dissection aortique), rétine (rétinopathie hypertensive chronique associant rétrécissement artériolaire et signes du croisement) ; HTA sévère avec atteinte aiguë d’organe cible : rétinopathie stade III-IV, microangiopathie thrombotique, encéphalopathie.",
    ESC, saisie=appariement(("Cœur", "Hypertrophie ventriculaire gauche"), ("Rein", "Néphroangiosclérose"), ("Rétine", "Rétrécissement artériolaire"), ("Aorte", "Anévrisme"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("hta-o3-bb1", "224-01", "maladies", "Effet blouse blanche et HTA masquée", "match", 2,
    "Associer chaque profil tensionnel à son diagnostic",
    ["Appariement"],
    ["Tension", "Mesure"],
    "Profils",
    "Mesures hors du cabinet (automesure, MAPA) : effet blouse blanche ou HTA de consultation isolée (PA élevée au cabinet, normale en ambulatoire) ; HTA masquée (PA normale au cabinet, élevée en ambulatoire, risque cardiovasculaire proche de l’HTA permanente) ; HTA permanente (élevée aux deux) ; normotension.",
    SFHTA, saisie=appariement(("150/95 au cabinet, 125/78 en automesure", "Effet blouse blanche"), ("130/80 au cabinet, 142/90 en automesure", "HTA masquée"), ("155/98 au cabinet, 145/92 en automesure", "HTA permanente"), ("125/80 au cabinet, 120/75 en automesure", "Normotension"))))
C(Carte("hta-o3-ped2", "224-21", "seuils", "HTA de l’enfant : à quel âge les seuils adultes ?", "unique", 2,
    "À partir de quel âge applique-t-on les seuils tensionnels de l’adulte ?",
    ["16 ans"],
    ["Adolescent", "Tension"],
    "Âge",
    "Chez l’enfant, la pression artérielle s’interprète sur des abaques pédiatriques selon l’âge, le sexe et la taille ; HTA si PA ≥ 95e percentile à 3 reprises ; à partir de 16 ans on applique les seuils de l’adulte (≥ 140/90 mmHg en consultation).",
    PED, saisie=unique("+16 ans", "10 ans", "6 ans", "21 ans")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("hta-t3-ecl1", "224-11", "maladies", "HTA de la grossesse et convulsions", "unique", 2,
    "Grossesse, HTA sévère et convulsions généralisées : diagnostic ?",
    ["Éclampsie"],
    ["Grossesse", "Convulsions"],
    "Diagnostic",
    "Urgence hypertensive : HTA sévère avec atteinte aiguë d’organe (encéphalopathie, AVC, SCA, œdème pulmonaire, dissection aortique, éclampsie, insuffisance rénale aiguë) ; l’HTA maligne associe une PA très élevée à une rétinopathie sévère (hémorragies, exsudats, œdème papillaire).",
    SFHTA, saisie=unique("+Éclampsie", "Épilepsie", "Hypoglycémie", "AVC hémorragique")))
C(Carte("hta-t3-dmp1", "224-13", "sante-publique", "Annonce de l’HTA : choix", "unique", 2,
    "Consultation d’annonce de l’HTA : principe du choix thérapeutique ?",
    ["Décision médicale partagée"],
    ["Tension", "Annonce"],
    "Principe",
    "Consultation d’annonce de l’HTA : informer sur l’HTA et ses risques, sur les traitements et leurs effets indésirables, la décision partagée du traitement, les mesures hygiéno-diététiques, l’automesure, afin de favoriser l’observance.",
    HAS, saisie=unique("+Décision médicale partagée", "Choix imposé par le médecin", "Choix laissé au pharmacien", "Molécule la moins chère")))
C(Carte("hta-t3-fo1", "224-05", "prises-en-charge", "HTA : fond d’œil", "unique", 2,
    "HTA : indication du fond d’œil lors du bilan initial ?",
    ["HTA sévère"],
    ["Tension", "Œil"],
    "Indication",
    "Évaluation initiale de l’HTA : rechercher les autres facteurs de risque (bilan lipidique, glycémie), une atteinte d’organe (créatinine, albuminurie, ECG, fond d’œil si HTA sévère), une maladie cardiovasculaire ou rénale associée, une HTA secondaire ; score SCORE2 (SCORE2-OP après 70 ans).",
    ESC, saisie=unique("+HTA sévère", "Systématique chez tous", "Patient de moins de 30 ans", "Femme enceinte uniquement")))
C(Carte("hta-t3-age1", "224-22", "seuils", "PA de l’enfant : début", "unique", 2,
    "Enfant : âge de début de la mesure annuelle de la pression artérielle ?",
    ["3 ans"],
    ["Enfant", "Tension"],
    "Âge",
    "Pression artérielle de l’enfant : mesure annuelle à partir de 3 ans, avant en cas de facteur de risque (prématurité, cardiopathie, néphropathie) ; brassard adapté (poche couvrant 80-100 % de la circonférence, largeur ≈ 40 % du périmètre brachial) ; interprétation selon des abaques (âge, sexe, taille).",
    PED, saisie=unique("+3 ans", "Naissance", "10 ans", "18 ans")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("hta-ov4-masq1", "224-01", "maladies", "PA normale au cabinet, élevée en automesure : HTA masquée", "unique", 4,
    "PA au cabinet {124-134}/{76-84}, automesure {140-150}/{88-96} mmHg : diagnostic ?",
    ["HTA masquée"],
    ["Automesure au-dessus de 135/85 mmHg", "Mesure au cabinet normale"],
    "Discordance entre cabinet et domicile",
    "L’HTA masquée associe une pression normale au cabinet (< 140/90 mmHg) et élevée hors du cabinet (automesure ou MAPA diurne ≥ 135/85 mmHg). Son risque cardiovasculaire est proche de celui d’une HTA permanente : elle se traite. L’inverse, élevée au cabinet et normale à domicile, est l’HTA blouse blanche.",
    ESC, saisie=unique("+HTA masquée", "HTA blouse blanche", "Pression artérielle normale", "HTA résistante")))
C(Carte("hta-ov4-brass1", "224-04", "methodologie", "Brassard trop petit pour le bras : surestimation de la PA", "unique", 6,
    "Obésité, PA mesurée avec un brassard standard trop petit : effet ?",
    ["Surestimation de la pression"],
    ["Brassard inadapté au bras", "Erreur de mesure"],
    "Brassard trop étroit",
    "Le brassard doit être adapté à la circonférence du bras (poche gonflable couvrant 80 à 100 % du bras). Un brassard trop petit sur un bras large surestime la pression artérielle et peut conduire à un faux diagnostic d’HTA ; un brassard trop grand la sous-estime. La mesure se fait après 5 minutes de repos, aux deux bras à la première consultation.",
    ESC, saisie=unique("+Surestimation de la pression", "Sous-estimation de la pression", "Pression différentielle abaissée", "Fréquence cardiaque faussée")))
C(Carte("hta-ov4-jeune1", "224-08", "prises-en-charge", "HTA découverte avant 30 ans : rechercher une cause secondaire", "unique", 6,
    "{19-28} ans, HTA confirmée à {155-170}/{95-105} mmHg : démarche ?",
    ["Rechercher une cause secondaire"],
    ["HTA avant 30 ans", "Signe d’orientation"],
    "Âge de découverte",
    "Une HTA découverte avant 30 ans doit faire rechercher une cause secondaire, comme une HTA sévère d’emblée (≥ 180/110 mmHg) ou résistante, une hypokaliémie, une aggravation rapide ou des signes évocateurs (phéochromocytome, syndrome de Cushing, apnées du sommeil). Le bilan oriente vers une néphropathie, une sténose artérielle rénale, un hyperaldostéronisme primaire ou une coarctation aortique.",
    ESC, saisie=unique("+Rechercher une cause secondaire", "Bithérapie sans autre bilan", "Contrôle de la pression dans un an", "Bêtabloquant en monothérapie")))
C(Carte("hta-ov4-phe1", "224-10", "biologie", "Céphalées, sueurs, palpitations par crises : dosage des métanéphrines", "unique", 5,
    "HTA, crises de céphalées, sueurs et palpitations : dosage de dépistage ?",
    ["Métanéphrines plasmatiques ou urinaires"],
    ["Triade de Ménard", "Sécrétion de catécholamines"],
    "Crises adrénergiques",
    "Céphalées, sueurs et palpitations par crises (triade de Ménard) chez un hypertendu évoquent un phéochromocytome ou un paragangliome. Le dépistage repose sur le dosage des métanéphrines et normétanéphrines plasmatiques libres ou urinaires des 24 heures ; s’il est positif, l’imagerie (scanner ou IRM) localise la tumeur. Le rapport aldostérone/rénine sert au dépistage de l’hyperaldostéronisme primaire.",
    ESC, saisie=unique("+Métanéphrines plasmatiques ou urinaires", "Acide vanylmandélique urinaire des 24 heures", "Rapport aldostérone sur rénine", "Cortisol libre urinaire")))
C(Carte("hta-ov4-sten1", "224-09", "etiologies", "Créatinine +30 % sous IEC chez un athéromateux : sténose des artères rénales", "unique", 5,
    "Artériopathie, créatinine augmentée de {35-50} % sous IEC : cause à évoquer ?",
    ["Sténose des artères rénales"],
    ["Terrain athéromateux", "Insuffisance rénale fonctionnelle"],
    "Hausse de créatinine au-delà de 30 %",
    "Une hausse de la créatininémie de plus de 30 % après un IEC ou un ARA2, surtout chez un patient athéromateux, doit faire évoquer une sténose bilatérale des artères rénales (ou sur rein unique) : la filtration y dépend de l’angiotensine II. Autres signes d’orientation : œdème pulmonaire flash, HTA résistante, asymétrie de taille des reins, souffle abdominal. Exploration par écho-Doppler, angioscanner ou angio-IRM.",
    ESC, saisie=unique("+Sténose des artères rénales", "Néphropathie diabétique", "Hyperaldostéronisme primaire", "Néphroangiosclérose bénigne")))
C(Carte("hta-ov4-urg1", "224-11", "maladies", "HTA sévère avec confusion et vomissements : urgence hypertensive", "unique", 6,
    "PA {220-240}/{125-140} mmHg, confusion, céphalées, vomissements : diagnostic ?",
    ["Urgence hypertensive"],
    ["Atteinte aiguë d’organe", "Encéphalopathie"],
    "Atteinte neurologique aiguë",
    "L’urgence hypertensive associe une HTA sévère (en général ≥ 180/110 mmHg) et une atteinte aiguë d’organe : encéphalopathie (confusion, céphalées, vomissements, troubles visuels), œdème aigu du poumon, dissection aortique, syndrome coronaire aigu, insuffisance rénale aiguë, HTA maligne au fond d’œil. Elle impose une hospitalisation en soins intensifs, un traitement IV (nicardipine, labétalol, urapidil) et une imagerie cérébrale pour éliminer un AVC.",
    ESC, saisie=unique("+Urgence hypertensive", "Poussée hypertensive simple", "HTA blouse blanche", "Migraine avec aura")))
C(Carte("hta-ov4-toux1", "224-15", "medicaments", "Toux sèche sous IEC : remplacer par un ARA2", "unique", 7,
    "Sous IEC depuis {2-6} mois, toux sèche persistante : conduite ?",
    ["Remplacer par un ARA2"],
    ["Effet de la bradykinine", "Effet de classe"],
    "Toux sans cause pulmonaire",
    "La toux sèche est l’effet indésirable le plus fréquent des IEC (accumulation de bradykinine), sans gravité mais souvent gênante : elle cède à l’arrêt et justifie le passage à un ARA2, qui n’agit pas sur la dégradation de la bradykinine. Un angio-œdème sous IEC impose l’arrêt définitif de la classe.",
    ESC, saisie=unique("+Remplacer par un ARA2", "Poursuivre et ajouter un antitussif", "Augmenter la dose", "Radiographie thoracique et poursuite")))
C(Carte("hta-ov4-diab1", "224-16", "medicaments", "HTA du diabétique avec albuminurie : bloqueur du système rénine-angiotensine", "unique", 6,
    "Diabète de type 2, HTA, albuminurie : classe à privilégier ?",
    ["Bloqueur du système rénine-angiotensine"],
    ["Néphroprotection", "Albuminurie"],
    "Protection rénale",
    "En cas de diabète, de maladie rénale chronique ou d’albuminurie, un bloqueur du système rénine-angiotensine (IEC ou ARA2, jamais associés) est privilégié pour son effet néphroprotecteur, le plus souvent en bithérapie avec un inhibiteur calcique ou un diurétique thiazidique. Contrôle de la kaliémie et de la créatininémie 1 à 2 semaines après l’introduction.",
    ESC, saisie=unique("+Bloqueur du système rénine-angiotensine", "Bêtabloquant", "Diurétique de l’anse", "Antihypertenseur central de type clonidine")))

# --- questions nouvelles v69 ---
C(Carte("v69-224-01", "224-13", "sante-publique", "Durée du traitement", "unique", 3,
    "Annonce d’une HTA : que dire de la durée du traitement ?",
    ["Au long cours"],
    ["Maladie sans symptôme", "Observance"],
    "Même quand la tension est bonne",
    "L’HTA est chronique : le traitement continue même quand les chiffres se normalisent, car c’est lui qui les maintient.",
    ("HAS · Prise en charge de l’HTA de l’adulte (2016)", "https://www.has-sante.fr"), saisie=unique("+Au long cours", "Trois mois", "Jusqu’à une tension normale", "Les jours de maux de tête")))
C(Carte("v69-224-02", "224-17", "complications", "Bénéfice après 80 ans", "unique", 6,
    "Traiter une HTA après 80 ans : quelle maladie du cœur évite-t-on surtout ?",
    ["Insuffisance cardiaque"],
    ["Étude HYVET", "Risque divisé par plus de deux"],
    "Dyspnée et œdèmes",
    "Étude HYVET : après 80 ans, traiter l’HTA réduit de plus de moitié l’insuffisance cardiaque et diminue aussi la mortalité totale ; l’âge seul n’est pas une raison de s’abstenir.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+Insuffisance cardiaque", "Fibrillation atriale", "Rétrécissement aortique", "Embolie pulmonaire")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-224-01", "224-02", "sante-publique", "HTA", "unique", 5,
    "HTA en France : proportion d’hypertendus traités et contrôlés ?",
    ["Environ un sur quatre"],
    ["Contrôle insuffisant", "Dépistage"],
    "Fréquence",
    "Environ la moitié des hypertendus sont traités et la moitié de ceux-ci contrôlés.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+Environ un sur quatre", "Presque tous", "Environ neuf sur dix", "Huit sur dix")))
C(Carte("v70-224-02", "224-05", "biologie", "HTA", "unique", 5,
    "Bilan initial d’HTA : quel ionogramme oriente vers un hyperaldostéronisme ?",
    ["Hypokaliémie"],
    ["Sans diurétique", "Kaliurèse"],
    "Exploration",
    "HTA et kaliémie < 3,5 : chercher un hyperaldostéronisme primaire.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+Hypokaliémie", "Hypercalcémie", "Hyponatrémie", "Hyperkaliémie")))
C(Carte("v70-224-03", "224-06", "biologie", "HTA", "unique", 5,
    "Bilan initial d’HTA : que doser pour le cholestérol ?",
    ["Bilan lipidique complet"],
    ["CT, HDL, TG, LDL calculé", "Glycémie"],
    "Exploration",
    "Créatinine, kaliémie, glycémie à jeun, lipides, bandelette, ECG.",
    ("HAS · Prise en charge de l’HTA de l’adulte (2016)", "https://www.has-sante.fr"), saisie=unique("+Bilan lipidique complet", "Apolipoprotéine E seule", "Triglycérides seuls", "Lipase")))
C(Carte("v70-224-04", "224-13", "sante-publique", "HTA", "unique", 5,
    "Observance dans l’HTA : question à poser sans juger ?",
    ["« Vous arrive-t-il d’oublier ? »"],
    ["Entretien ouvert", "Effets indésirables"],
    "Santé publique",
    "Normaliser l’oubli facilite l’aveu : questionnaire de Girerd.",
    ("HAS · Prise en charge de l’HTA de l’adulte (2016)", "https://www.has-sante.fr"), saisie=unique("+« Vous arrive-t-il d’oublier ? »", "« Pourquoi désobéissez-vous ? »", "« Êtes-vous négligent ? »", "Aucune")))
C(Carte("v70-224-05", "224-13", "sante-publique", "HTA", "unique", 5,
    "Annonce d’une HTA : combien de temps prévoir le contrôle tensionnel ?",
    ["6 mois"],
    ["Plan de soins initial", "Visite mensuelle"],
    "Durée",
    "Objectif atteint dans les 6 premiers mois, avec consultations mensuelles.",
    ("HAS · Prise en charge de l’HTA de l’adulte (2016)", "https://www.has-sante.fr"), saisie=unique("+6 mois", "2 jours", "5 ans", "10 ans")))
C(Carte("v70-224-06", "224-14", "medicaments", "HTA", "unique", 5,
    "Deux antihypertenseurs à ne jamais associer ?",
    ["IEC et ARA2"],
    ["Hyperkaliémie", "Insuffisance rénale"],
    "Traitement",
    "Double blocage du SRA : hyperkaliémie, insuffisance rénale, pas de bénéfice.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+IEC et ARA2", "IEC et thiazidique", "ARA2 et amlodipine", "Bêtabloquant et IEC")))
C(Carte("v70-224-07", "224-17", "seuils", "HTA", "unique", 5,
    "Hypertendu de 85 ans : cible de PAS au cabinet ?",
    ["< 150 mmHg"],
    ["Sans hypotension debout", "HAS"],
    "Seuil",
    "PAS < 150 mmHg sans hypotension orthostatique ; plus bas si bien toléré.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+< 150 mmHg", "< 110 mmHg", "< 120 mmHg", "< 180 mmHg")))
C(Carte("v70-224-08", "224-17", "medicaments", "HTA", "unique", 5,
    "Hypertendu de 85 ans : nombre maximal d’antihypertenseurs ?",
    ["3"],
    ["Chute, hypotension", "HAS"],
    "Quantité",
    "Ne pas dépasser trois antihypertenseurs après 80 ans.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+3", "1", "5", "Aucun")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-224-09", "224-04", "prises-en-charge", "Hypertension artérielle", "unique", 4,
    "Automesure tensionnelle : quelle règle de mesure sur trois jours ?",
    ["3 matin, 3 soir"],
    ["Assis au repos", "Moyenne des mesures"],
    "Seuil",
    "Règle des 3 : trois mesures matin et soir pendant trois jours.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+3 matin, 3 soir", "1 le midi", "10 après l’effort", "1 au coucher seulement")))
C(Carte("v70-224-10", "224-08", "signes", "HTA secondaire", "unique", 6,
    "Phéochromocytome : quelle triade accompagne l’HTA ?",
    ["Céphalées, sueurs, palpitations"],
    ["Accès paroxystiques", "Métanéphrines"],
    "Sémiologie",
    "La triade associée à l’HTA est spécifique à plus de 90 %.",
    ("SFHTA · Recommandations HTA de l’adulte", "https://www.sfhta.eu"), saisie=unique("+Céphalées, sueurs, palpitations", "Vertiges, nausées, surdité", "Prurit, flush, diarrhée", "Asthénie, crampes, polyurie")))
C(Carte("v70-224-11", "224-08", "etiologies", "HTA secondaire", "unique", 5,
    "HTA et consommation de réglisse : quel ion est perturbé ?",
    ["Potassium"],
    ["Pseudo-hyperaldostéronisme", "Rénine basse"],
    "Étiologie",
    "La glycyrrhizine bloque la 11β-HSD2 : le cortisol active le récepteur minéralocorticoïde.",
    ("SFHTA · Recommandations HTA de l’adulte", "https://www.sfhta.eu"), saisie=unique("+Potassium", "Sodium bas", "Calcium", "Magnésium")))
C(Carte("v70-224-12", "224-14", "medicaments", "Hypertension artérielle", "unique", 5,
    "Œdèmes des chevilles sous antihypertenseur : quelle classe ?",
    ["Inhibiteur calcique"],
    ["Amlodipine", "Dose-dépendant"],
    "Traitement",
    "L’ajout d’un IEC ou d’un sartan les réduit ; un diurétique est peu utile.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+Inhibiteur calcique", "Thiazidique", "Diurétique de l’anse", "Bêtabloquant")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-224-13", "224-02", "sante-publique", "HTA", "unique", 6,
    "HTA : quel décès évitable cause-t-elle surtout dans le monde ?",
    ["AVC"],
    ["Première cause de mortalité mondiale", "Relation continue"],
    "Santé publique",
    "Le risque double tous les 20 mmHg de systolique.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+AVC", "Cancer du poumon", "Suicide", "Cirrhose")))
C(Carte("v70-224-14", "224-05", "prises-en-charge", "HTA", "unique", 6,
    "HTA : quand mesurer la pression debout ?",
    ["Âgé ou diabétique"],
    ["Hypotension orthostatique", "1 et 3 minutes"],
    "Prise en charge",
    "La chercher aussi après chaque changement de traitement.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+Âgé ou diabétique", "Jamais", "Seulement chez l’enfant", "Seulement avant 30 ans")))
C(Carte("v70-224-15", "224-06", "imagerie", "HTA", "unique", 6,
    "Quelle anomalie de l’ECG évoque une HTA ancienne ?",
    ["Sokolow > 35 mm"],
    ["Hypertrophie ventriculaire gauche", "SV1 + RV5"],
    "Imagerie",
    "Peu sensible : l’échographie fait mieux.",
    ("HAS · Prise en charge de l’HTA de l’adulte (2016)", "https://www.has-sante.fr"), saisie=unique("+Sokolow > 35 mm", "QT court", "Bloc droit", "Onde Q inférieure")))
C(Carte("v70-224-16", "224-06", "biologie", "HTA", "unique", 7,
    "HTA : quel dosage urinaire précoce traduit un retentissement rénal ?",
    ["Albuminurie"],
    ["Rapport sur créatinine", "Échantillon du matin"],
    "Biologie",
    "Recommandé chez tout hypertendu diabétique.",
    ("HAS · Prise en charge de l’HTA de l’adulte (2016)", "https://www.has-sante.fr"), saisie=unique("+Albuminurie", "Uricosurie", "Natriurèse seule", "Cortisolurie")))
C(Carte("v70-224-17", "224-09", "etiologies", "HTA secondaire", "unique", 6,
    "HTA : quel bonbon peut l’induire avec hypokaliémie ?",
    ["Réglisse"],
    ["Pseudo-hyperaldostéronisme", "Rénine et aldostérone basses"],
    "Étiologie",
    "L’acide glycyrrhizique bloque la 11-β-HSD2.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+Réglisse", "Caramel", "Chocolat noir", "Menthe")))
C(Carte("v70-224-18", "224-13", "sante-publique", "Annonce d’une HTA", "unique", 6,
    "HTA de grade 1 sans gravité : quelle première mesure ?",
    ["Mesures d’hygiène de vie"],
    ["Contrôle à trois mois", "Avant tout médicament"],
    "Santé publique",
    "Alcool, sel, poids, sport.",
    ("HAS · Prise en charge de l’HTA de l’adulte (2016)", "https://www.has-sante.fr"), saisie=unique("+Mesures d’hygiène de vie", "Trithérapie", "Hospitalisation", "Régime sans eau")))
C(Carte("v70-224-19", "224-22", "etiologies", "HTA de l’enfant", "unique", 7,
    "HTA du petit enfant : quelle origine est la plus fréquente ?",
    ["Rénale"],
    ["Bandelette et échographie", "Prise aux quatre membres"],
    "Étiologie",
    "La coarctation est la deuxième cause.",
    ("AAP · Hypertension de l’enfant (2017)", "https://doi.org/10.1542/peds.2017-1904"), saisie=unique("+Rénale", "Essentielle", "Thyroïdienne", "Neurologique")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-224-20", "224-04", "prises-en-charge", "Hypertension", "unique", 5,
    "Mesure de la tension : à quelle hauteur placer le bras ?",
    ["Au niveau du cœur"],
    ["Bras appuyé", "Repos de 5 minutes"],
    "Prise en charge",
    "Bras pendant : la pression est surestimée.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+Au niveau du cœur", "Au-dessus de la tête", "Le long du corps", "Au niveau des genoux")))
C(Carte("v70-224-21", "224-05", "signes", "Hypertension", "unique", 7,
    "HTA du sujet jeune : quel pouls palper pour une coarctation ?",
    ["Fémoral"],
    ["Tension plus basse aux jambes", "Souffle dorsal"],
    "Sémiologie",
    "Le scanner aortique la confirme.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+Fémoral", "Radial", "Carotidien", "Temporal")))
C(Carte("v70-224-22", "224-11", "biologie", "HTA maligne", "unique", 7,
    "HTA maligne : quelle complication hématologique chercher ?",
    ["Microangiopathie thrombotique"],
    ["Schizocytes, haptoglobine basse", "Créatinine élevée"],
    "Biologie",
    "La baisse tensionnelle la corrige.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+Microangiopathie thrombotique", "Polyglobulie", "Maladie de Vaquez", "Hémophilie")))
C(Carte("v70-224-23", "224-13", "sante-publique", "Hypertension", "unique", 6,
    "Hypertendus traités en France : quelle part est contrôlée ?",
    ["Environ la moitié"],
    ["Observance", "Inertie médicale"],
    "Proportion",
    "Un hypertendu sur deux ignore aussi sa maladie.",
    ("HAS · Prise en charge de l’HTA de l’adulte (2016)", "https://www.has-sante.fr"), saisie=unique("+Environ la moitié", "Environ 98 %", "Presque tous", "Environ 10 %")))
C(Carte("v70-224-24", "224-14", "medicaments", "Hypertension", "unique", 7,
    "Hypertendu d’origine africaine : quelle classe est moins efficace seule ?",
    ["IEC"],
    ["Rénine basse", "Angiœdème plus fréquent"],
    "Traitement",
    "Commencer par un calcique ou un thiazidique.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+IEC", "Inhibiteur calcique", "Thiazidique", "Spironolactone")))
C(Carte("v70-224-25", "224-15", "medicaments", "Hypertension", "unique", 7,
    "Thiazidique : quelle anomalie du calcium provoque-t-il ?",
    ["Hypercalcémie"],
    ["Réabsorption tubulaire", "Effet utile en cas de lithiase"],
    "Traitement",
    "Il peut démasquer une hyperparathyroïdie.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+Hypercalcémie", "Hyperphosphorémie", "Hypercalciurie", "Aucune")))
C(Carte("v70-224-26", "224-17", "medicaments", "Hypertension du sujet âgé", "unique", 7,
    "Thiazidique débuté à 84 ans : quel trouble ionique surveiller surtout ?",
    ["Hyponatrémie"],
    ["Femme mince", "Premières semaines"],
    "Traitement",
    "Ionogramme avant, puis 1 à 4 semaines après.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+Hyponatrémie", "Hyperkaliémie", "Hypernatrémie", "Hyperchlorémie")))
C(Carte("v70-224-27", "224-17", "medicaments", "Hypertension du sujet âgé", "unique", 6,
    "HTA après 80 ans : par quelle dose débuter ?",
    ["Demi-dose"],
    ["Paliers d’un mois", "Tension debout"],
    "Traitement",
    "Augmenter seulement si la tension debout le permet.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+Demi-dose", "Dose pleine", "Double dose", "Dose de charge")))
C(Carte("v70-224-28", "224-22", "seuils", "Hypertension de l’enfant", "unique", 7,
    "Enfant : au-delà de quel percentile parle-t-on d’HTA ?",
    ["95e"],
    ["Trois mesures", "Selon taille et âge"],
    "Seuil",
    "Entre 90 et 95 : tension limite.",
    ("AAP · Hypertension de l’enfant (2017)", "https://doi.org/10.1542/peds.2017-1904"), saisie=unique("+95e", "50e", "75e", "99e seulement")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-224-29", "224-16", "medicaments", "Hypertension", "unique", 7,
    "HTA et goutte : quel antihypertenseur baisse l’uricémie ?",
    ["Losartan"],
    ["Effet uricosurique", "Éviter les diurétiques"],
    "Traitement",
    "L’amlodipine la réduit aussi légèrement.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+Losartan", "Indapamide", "Furosémide", "Aténolol")))
C(Carte("v70-224-30", "224-18", "medicaments", "Hypertension", "unique", 7,
    "Crise de phéochromocytome : quel médicament est dangereux seul ?",
    ["Bêtabloquant"],
    ["Vasoconstriction alpha sans frein", "Alpha d’abord"],
    "Traitement",
    "Labétalol déconseillé aussi en première ligne.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+Bêtabloquant", "Nicardipine", "Urapidil", "Phentolamine")))
C(Carte("v70-224-31", "224-20", "prises-en-charge", "Hypertension secondaire", "unique", 7,
    "Sténose athéromateuse d’une artère rénale : quel traitement de base ?",
    ["Traitement médical"],
    ["Statine, aspirine, antihypertenseurs", "Essais CORAL et ASTRAL"],
    "Prise en charge",
    "Stent si OAP flash, HTA réfractaire ou rein unique.",
    ("SFHTA · Recommandations HTA de l’adulte", "https://www.sfhta.eu"), saisie=unique("+Traitement médical", "Angioplastie systématique", "Néphrectomie", "Dénervation rénale")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-224-32", "224-02", "sante-publique", "HTA", "unique", 7,
    "HTA : parmi les patients traités, quelle proportion est contrôlée ?",
    ["Environ 1 sur 2"],
    ["Moins de 140/90", "Observance"],
    "Fréquence",
    "Un hypertendu sur deux s’ignore.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+Environ 1 sur 2", "Presque toutes", "1 sur 20", "1 sur 50")))
C(Carte("v70-224-33", "224-10", "etiologies", "HTA", "unique", 7,
    "HTA et ronflements chez un obèse résistant au traitement : quel examen ?",
    ["Polygraphie ventilatoire"],
    ["SAOS", "Somnolence, nycturie"],
    "Exploration",
    "Première cause associée d’HTA résistante.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+Polygraphie ventilatoire", "Métanéphrines", "Échographie thyroïdienne", "Coronarographie")))
C(Carte("v70-224-34", "224-12", "sante-publique", "HTA", "unique", 7,
    "HTA résistante : quelle classe doit figurer dans la trithérapie ?",
    ["Diurétique thiazidique"],
    ["Avec bloqueur du SRA et inhibiteur calcique", "Doses optimales"],
    "Santé publique",
    "DFG < 30 : furosémide.",
    ("SFHTA · Recommandations HTA de l’adulte", "https://www.sfhta.eu"), saisie=unique("+Diurétique thiazidique", "Bêtabloquant", "Alpha-bloquant", "Clonidine")))
C(Carte("v70-224-35", "224-18", "signes", "HTA", "unique", 7,
    "HTA maligne : quel stade au fond d’œil ?",
    ["III ou IV"],
    ["Hémorragies, exsudats, œdème papillaire", "Kirkendall ou Keith-Wagener"],
    "Sémiologie",
    "Microangiopathie thrombotique associée.",
    ("ESC 2024 · Hypertension artérielle", "https://doi.org/10.1093/eurheartj/ehae178"), saisie=unique("+III ou IV", "II seulement", "0 ou I", "I ou II")))
