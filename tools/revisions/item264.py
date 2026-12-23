"""Item 264 · Insuffisance rénale chronique chez l’adulte et l’enfant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

KDIGO = ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018")
CUEN = ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr")
HAS = ("HAS · Guide du parcours de soins maladie rénale chronique de l’adulte", "https://www.has-sante.fr")
REIN = ("Agence de la biomédecine · Rapport REIN", "https://www.agence-biomedecine.fr")
KDIGO_MBD = ("KDIGO 2017 · Troubles minéraux et osseux de la MRC", "https://doi.org/10.1016/j.kisu.2017.04.001")

LOT = Lot(items=[264], theme={264: "nephro"}, icone={264: "kidney"}, etiquette={264: "IRC"})
C = LOT.cartes.append

C(Carte("irc-def", "264-01", "maladies", "Définition de la maladie rénale chronique", "multi", 1,
    "Critères définissant une maladie rénale chronique ?",
    ["DFG < 60 ou marqueur d’atteinte rénale, plus de 3 mois"],
    ["Persistance dans le temps", "Marqueurs d’atteinte rénale"],
    "Trois mois",
    "MRC : DFG < 60 mL/min/1,73 m² et/ou marqueur d’atteinte rénale (albuminurie, hématurie, anomalie morphologique ou histologique, troubles tubulaires) persistant plus de 3 mois.",
    KDIGO, saisie=multiple("+DFG inférieur à 60 mL/min/1,73 m²", "+Albuminurie persistante", "+Durée de plus de 3 mois", "Créatinine élevée une fois", "Hématurie lors d’une cystite"),
    precisions=[P("Durée minimale des anomalies ?", ["3 mois", "Trois mois"])]))
C(Carte("irc-risque", "264-02", "complications", "Risque évolutif de la MRC", "truefalse", 2,
    "Vrai ou faux sur l’évolution de la MRC",
    ["Risque cardiovasculaire supérieur au risque de dialyse"],
    ["Mort cardiovasculaire avant dialyse", "Albuminurie : facteur pronostique"],
    "Double risque",
    "La MRC expose à l’insuffisance rénale terminale et surtout à un risque cardiovasculaire majeur : la plupart des patients meurent d’une cause cardiovasculaire avant d’atteindre la dialyse. Le risque augmente avec la baisse du DFG et l’albuminurie.",
    KDIGO, saisie=vrai_faux("V Le décès cardiovasculaire précède souvent la dialyse | La dialyse précède habituellement le décès cardiovasculaire", "V L’albuminurie aggrave le pronostic | L’albuminurie est sans valeur pronostique",
                            "F Le DFG suffit à estimer le risque | Le DFG et l’albuminurie estiment ensemble le risque", "V Le risque augmente à chaque stade | Le risque est identique à chaque stade")))
C(Carte("irc-prot", "264-03", "biologie", "Quantification de la protéinurie", "multi", 2,
    "Mesures validées pour quantifier une protéinurie ?",
    ["Rapport protéinurie ou albuminurie sur créatininurie"],
    ["Échantillon d’urine du matin", "Bandelette : dépistage seulement"],
    "Correction de la concentration",
    "Quantification : rapport albuminurie/créatininurie (diabétique, hypertendu) ou protéinurie/créatininurie sur échantillon, ou protéinurie des 24 h. Albuminurie pathologique au-delà de 30 mg/g de créatinine. La bandelette ne sert qu’au dépistage.",
    KDIGO, saisie=multiple("+Rapport albuminurie sur créatininurie", "+Rapport protéinurie sur créatininurie", "+Protéinurie des 24 heures", "Bandelette urinaire", "Électrophorèse des protéines sériques")))
C(Carte("irc-albu", "264-03", "seuils", "Catégories d’albuminurie", "match", 3,
    "Associe chaque rapport albuminurie/créatininurie à sa catégorie",
    ["30 à 300 mg/g : A2"],
    ["Classification KDIGO", "Néphroprotection dès A2"],
    "A1-A3",
    "A1 : < 30 mg/g (< 3 mg/mmol). A2 : 30 à 300 mg/g (3 à 30 mg/mmol), autrefois microalbuminurie. A3 : > 300 mg/g (> 30 mg/mmol).",
    KDIGO, saisie=appariement(("Moins de 30 mg/g", "A1"), ("30 à 300 mg/g", "A2"), ("Plus de 300 mg/g", "A3"))))
C(Carte("irc-epid", "264-04", "sante-publique", "Épidémiologie de l’IRC terminale", "truefalse", 4,
    "Vrai ou faux sur l’insuffisance rénale terminale en France",
    ["Plus de 90 000 patients traités"],
    ["Registre REIN", "Dialyse et greffe"],
    "REIN",
    "Environ 170 nouveaux patients par million d’habitants et par an débutent un traitement de suppléance ; plus de 90 000 patients sont traités, un peu plus de la moitié en dialyse, les autres greffés. L’incidence augmente avec l’âge.",
    REIN, saisie=vrai_faux("V Plus de la moitié des patients sont dialysés | Plus de la moitié des patients sont greffés", "V L’incidence augmente avec l’âge | L’incidence diminue avec l’âge",
                           "F La greffe concerne moins de 10 % des patients | La greffe concerne plus d’un tiers des patients", "V Environ 170 nouveaux patients par million et par an | Environ 1 700 nouveaux patients par million et par an")))
C(Carte("irc-causes", "264-05", "etiologies", "Causes d’IRC terminale", "order", 3,
    "Ordonne les causes d’IRC terminale de la plus à la moins fréquente",
    ["Vasculaire et hypertensive, diabète, glomérulopathies, polykystose"],
    ["Registre REIN", "Néphropathies interstitielles"],
    "Fréquence",
    "Causes principales : néphropathies hypertensives et vasculaires (≈ 25 %) et diabétiques (≈ 23 %), puis glomérulonéphrites (≈ 11 %), polykystose (≈ 6 %), néphropathies interstitielles chroniques (uropathies, lithium, plomb…).",
    REIN, saisie=ordre("Hypertensive et vasculaire", "Diabétique", "Glomérulonéphrite", "Polykystose rénale")))
C(Carte("irc-nic", "264-05", "etiologies", "Néphropathies interstitielles chroniques", "multi", 4,
    "Causes de néphropathie interstitielle chronique ?",
    ["Uropathie, lithium, plomb, sarcoïdose"],
    ["Protéinurie faible, leucocyturie", "Acidose précoce"],
    "Interstitielle",
    "Néphropathies interstitielles chroniques : uropathies obstructives ou reflux, lithium, analgésiques, plomb, inhibiteurs de calcineurine, sarcoïdose, Sjögren, hypercalcémie, hyperuricémie, néphropathies héréditaires.",
    CUEN, saisie=multiple("+Reflux vésico-urétéral", "+Lithium", "+Intoxication au plomb", "+Sarcoïdose", "Diabète de type 1", "Lupus classe IV")))
C(Carte("irc-clin", "264-06", "signes", "Retentissement clinique de l’IRC", "multi", 2,
    "Manifestations cliniques de l’IRC avancée ?",
    ["HTA, asthénie anémique, prurit, nausées, crampes"],
    ["Souvent asymptomatique jusqu’au stade 4", "Syndrome urémique terminal"],
    "Tardif",
    "L’IRC reste longtemps asymptomatique. Au stade avancé : HTA, asthénie (anémie), prurit, crampes, nausées, dénutrition, troubles du sommeil, polynévrite ; au stade terminal : péricardite urémique, encéphalopathie, surcharge.",
    CUEN, saisie=multiple("+HTA", "+Prurit", "+Nausées", "+Asthénie anémique", "Polyglobulie", "Hypotension constante")))
C(Carte("irc-anemie", "264-06", "biologie", "Anémie de l’IRC", "multi", 3,
    "Caractéristiques de l’anémie de l’IRC ?",
    ["Normocytaire, arégénérative, défaut d’EPO"],
    ["Corriger d’abord une carence martiale", "Agents stimulant l’érythropoïèse"],
    "EPO",
    "Anémie normochrome normocytaire arégénérative par défaut de production d’érythropoïétine. Corriger d’abord une carence martiale (fer IV souvent), puis agents stimulant l’érythropoïèse, cible d’hémoglobine 10 à 12 g/dL.",
    KDIGO, saisie=multiple("+Normocytaire", "+Arégénérative", "+Défaut d’érythropoïétine", "Hémolytique", "Macrocytaire régénérative")))
C(Carte("irc-stades", "264-07", "scores", "Stades de la MRC", "match", 2,
    "Associe chaque DFG au stade de MRC",
    ["DFG 30-44 : stade 3b"],
    ["mL/min/1,73 m²", "Plus albuminurie"],
    "Stades G",
    "G1 ≥ 90 (avec marqueur), G2 60-89 (avec marqueur), G3a 45-59, G3b 30-44, G4 15-29, G5 < 15 mL/min/1,73 m². La classification croise le stade G et la catégorie d’albuminurie A.",
    KDIGO, saisie=appariement(("DFG 45 à 59", "G3a"), ("DFG 30 à 44", "G3b"), ("DFG 15 à 29", "G4"), ("DFG inférieur à 15", "G5"))))
C(Carte("irc-progres", "264-08", "seuils", "Progression de la MRC", "range", 4,
    "Déclin annuel du DFG définissant une progression rapide ?",
    ["5 mL/min/1,73 m²"],
    ["Avis néphrologique", "Au moins 3 mesures"],
    "Déclin",
    "Le déclin physiologique est d’environ 1 mL/min/an après 40 ans. Un déclin de plus de 5 mL/min/1,73 m² par an définit une progression rapide qui justifie un avis néphrologique. Des équations (KFRE) estiment le risque d’IRC terminale.",
    HAS, saisie=curseur("Déclin", 5, 1, 15, 1, "mL/min/an")))
C(Carte("irc-aggrav", "264-09", "etiologies", "Causes d’aggravation aiguë", "multi", 2,
    "Causes d’aggravation aiguë d’une MRC ?",
    ["Déshydratation, AINS, produits iodés, obstacle"],
    ["Facteurs réversibles", "Rechercher systématiquement"],
    "Réversible",
    "Aggravations : déshydratation (diarrhée, diurétiques), AINS, produits de contraste iodés, aminosides, IEC/ARA2 en situation d’hypovolémie, obstacle sur les voies urinaires, HTA non contrôlée, infection, sténose de l’artère rénale.",
    CUEN, saisie=multiple("+Gastro-entérite avec déshydratation", "+AINS", "+Produit de contraste iodé", "+Obstacle urinaire", "Paracétamol à dose usuelle", "Régime pauvre en sel bien suivi")))
C(Carte("irc-cause-orient", "264-10", "signes", "Orientation étiologique de la MRC", "match", 3,
    "Associe chaque tableau à l’atteinte rénale",
    ["Protéinurie > 1 g/j, hématurie : glomérulaire"],
    ["Échographie rénale", "Protéinurie et sédiment"],
    "Glomérulaire, interstitielle, vasculaire, obstructive",
    "Glomérulaire : protéinurie > 1 g/j à albumine, hématurie, HTA, œdèmes. Tubulo-interstitielle : protéinurie < 1 g/j, leucocyturie aseptique, acidose précoce. Vasculaire : HTA ancienne, protéinurie faible. Obstructive : dilatation des cavités à l’échographie, troubles mictionnels.",
    CUEN, saisie=appariement(("Protéinurie 3 g/j et hématurie", "Glomérulaire"), ("Leucocyturie aseptique, protéinurie faible", "Tubulo-interstitielle"),
                             ("Dilatation des cavités pyélocalicielles", "Obstructive"), ("HTA ancienne, reins asymétriques", "Vasculaire"))))
C(Carte("irc-obst", "264-10", "imagerie", "Origine obstructive", "multi", 2,
    "Arguments pour une origine obstructive d’une MRC ?",
    ["Dilatation des cavités, troubles mictionnels, uropathie"],
    ["Échographie rénale et vésicale", "Vidange vésicale"],
    "Cavités",
    "Origine obstructive : antécédents d’uropathie, de lithiase ou de chirurgie pelvienne, troubles mictionnels, globe ou résidu post-mictionnel, dilatation pyélocalicielle à l’échographie.",
    CUEN, saisie=multiple("+Dilatation pyélocalicielle", "+Résidu post-mictionnel élevé", "+Hypertrophie prostatique", "Protéinurie néphrotique", "Œdèmes des membres inférieurs")))
C(Carte("irc-parench", "264-11", "imagerie", "Origine parenchymateuse", "single", 2,
    "Taille des reins dans une MRC parenchymateuse évoluée ?",
    ["Petits reins"],
    ["Moins de 10 cm", "Sauf diabète, polykystose, amylose"],
    "Atrophie",
    "Une MRC parenchymateuse évoluée donne des reins de petite taille (< 10 cm), dédifférenciés. Les reins restent de taille normale ou augmentée dans le diabète, la polykystose, l’amylose et le VIH.",
    CUEN, saisie=unique("+Petits reins", "Gros reins", "Reins asymétriques", "Taille normale"),
    precisions=[P("Causes de MRC avec reins de taille conservée ?", ["Diabète, polykystose, amylose", "Diabète", "Polykystose", "Amylose"])]))
C(Carte("irc-hered", "264-12", "maladies", "Néphropathies héréditaires", "match", 3,
    "Associe chaque néphropathie héréditaire à son indice",
    ["Gros reins kystiques : polykystose"],
    ["Antécédents familiaux", "Enquête génétique"],
    "Famille",
    "Polykystose autosomique dominante : gros reins kystiques, kystes hépatiques, anévrysmes intracrâniens. Syndrome d’Alport : hématurie, surdité, lenticône. Maladie de Fabry : angiokératomes, acroparesthésies, cardiomyopathie.",
    CUEN, saisie=appariement(("Gros reins kystiques et kystes hépatiques", "Polykystose rénale"), ("Hématurie et surdité", "Syndrome d’Alport"),
                             ("Angiokératomes et acroparesthésies", "Maladie de Fabry"))))
C(Carte("irc-cat", "264-13", "prises-en-charge", "Conduite selon le stade", "match", 3,
    "Associe chaque stade à l’action prioritaire",
    ["Stade 4 : préparer la suppléance"],
    ["Spécialiste quand le DFG baisse", "Information précoce"],
    "Stade",
    "Stades 1-3a : néphroprotection, traitement de la cause, suivi par le médecin traitant. Stade 3b : avis néphrologique. Stade 4 : préparation à la suppléance (information, préservation du capital veineux, vaccination VHB, fistule, bilan prégreffe). Stade 5 : dialyse, greffe ou traitement conservateur.",
    HAS, saisie=appariement(("Stade 3a", "Néphroprotection en soins primaires"), ("Stade 3b", "Avis néphrologique"), ("Stade 4", "Préparation à la suppléance"), ("Stade 5", "Dialyse, greffe ou soins conservateurs"))))
C(Carte("irc-vein", "264-13", "prises-en-charge", "Préparation à la suppléance", "multi", 3,
    "Mesures de préparation à la suppléance au stade 4 ?",
    ["Préserver les veines, vacciner contre l’hépatite B, informer"],
    ["Capital veineux", "Inscription sur liste de greffe"],
    "Anticiper",
    "Au stade 4 : information sur les techniques, préservation du capital veineux (pas de prélèvement ni de perfusion au bras non dominant), vaccination contre l’hépatite B, création de fistule artérioveineuse, bilan et inscription précoce en greffe.",
    HAS, saisie=multiple("+Préserver les veines du bras non dominant", "+Vacciner contre l’hépatite B", "+Bilan prégreffe", "Pose de PICC line", "Prélèvements répétés au bras non dominant")))
C(Carte("irc-progf", "264-14", "etiologies", "Facteurs de progression de la MRC", "multi", 2,
    "Facteurs de progression de la maladie rénale chronique ?",
    ["HTA, protéinurie, tabac, diabète déséquilibré"],
    ["Cibles de la néphroprotection", "Facteurs modifiables"],
    "Modifiables",
    "Facteurs de progression : HTA, protéinurie, diabète déséquilibré, tabac, apports sodés et protidiques excessifs, obésité, néphrotoxiques, épisodes d’insuffisance rénale aiguë.",
    KDIGO, saisie=multiple("+HTA", "+Protéinurie", "+Tabagisme", "+Épisodes d’insuffisance rénale aiguë", "Activité physique régulière", "Contrôle tensionnel strict")))
C(Carte("irc-nephroprot", "264-15", "prises-en-charge", "Néphroprotection", "multi", 1,
    "Moyens de néphroprotection ?",
    ["IEC ou ARA2, iSGLT2, sel < 6 g, contrôle tensionnel"],
    ["PA < 130/80 si albuminurie", "Protéinurie < 0,5 g/j"],
    "Objectifs",
    "Néphroprotection : PA < 130/80 si albuminurie, protéinurie < 0,5 g/j, IEC ou ARA2 à dose maximale tolérée, inhibiteur de SGLT2, finérénone chez le diabétique albuminurique, sel < 6 g/j, apports protidiques modérés, arrêt du tabac, éviction des néphrotoxiques.",
    KDIGO, saisie=multiple("+IEC ou ARA2", "+Inhibiteur de SGLT2", "+Restriction sodée", "+Arrêt du tabac", "Association IEC et ARA2", "AINS au long cours"),
    precisions=[P("Objectif de protéinurie ?", ["< 0,5 g/j", "Moins de 0,5 g/j", "0,5 g/j"])]))
C(Carte("irc-iec", "264-16", "medicaments", "Surveillance des bloqueurs du SRA", "truefalse", 3,
    "Vrai ou faux sur l’introduction d’un IEC dans la MRC",
    ["Créatinine et kaliémie à 1-2 semaines"],
    ["Hausse de créatinine < 30 % tolérée", "Suspendre si déshydratation"],
    "Surveillance",
    "Contrôler créatinine et kaliémie 1 à 2 semaines après l’introduction ou l’augmentation de dose. Une hausse de créatinine < 30 % est attendue ; au-delà, rechercher une sténose artérielle ou une hypovolémie. Suspendre en cas de déshydratation ou de chirurgie.",
    KDIGO, saisie=vrai_faux("V Une hausse de créatinine de 15 % est acceptable | Une hausse de créatinine de 5 % impose l’arrêt", "V La kaliémie est contrôlée après introduction | La kaliémie n’a pas à être contrôlée",
                            "F L’association IEC et ARA2 est recommandée | L’association IEC et ARA2 n’est pas recommandée", "V L’IEC est suspendu en cas de gastro-entérite sévère | L’IEC est maintenu en cas de gastro-entérite sévère")))
C(Carte("irc-protid", "264-17", "seuils", "Restriction protidique", "range", 3,
    "Apport protidique recommandé dans la MRC non dialysée ?",
    ["0,8 g/kg/j"],
    ["Diététicien", "Risque de dénutrition"],
    "Ni restriction sévère ni excès",
    "Apport protidique d’environ 0,8 g/kg/j (sans descendre sous 0,6 g/kg/j sauf encadrement), avec suivi diététique et surveillance de la dénutrition. En dialyse, les besoins remontent à 1 à 1,2 g/kg/j.",
    KDIGO, saisie=curseur("Protéines", 0.8, 0.4, 1.6, 0.1, "g/kg/j")))
C(Carte("irc-cv", "264-18", "complications", "Complications cardiovasculaires de l’IRC", "multi", 2,
    "Complications cardiovasculaires de l’IRC ?",
    ["HVG, athérosclérose, calcifications, insuffisance cardiaque"],
    ["Première cause de décès", "HTA et surcharge"],
    "Cardiovasculaire",
    "Complications : HTA, hypertrophie ventriculaire gauche, athérosclérose accélérée, calcifications vasculaires et valvulaires, insuffisance cardiaque, troubles du rythme, péricardite urémique. Première cause de décès.",
    KDIGO, saisie=multiple("+Hypertrophie ventriculaire gauche", "+Calcifications vasculaires", "+Athérosclérose accélérée", "Cardiomyopathie dilatée virale", "Hypotension constante")))
C(Carte("irc-pca", "264-19", "biologie", "Troubles phosphocalciques de l’IRC", "multi", 3,
    "Anomalies phosphocalciques de l’IRC ?",
    ["Hyperparathyroïdie secondaire, hypocalcémie, hyperphosphatémie, déficit en calcitriol"],
    ["Anomalie la plus précoce", "Ostéodystrophie rénale"],
    "PTH",
    "Baisse de la synthèse de calcitriol, hausse précoce du FGF23, hyperphosphatémie tardive, hypocalcémie, hyperparathyroïdie secondaire, ostéodystrophie rénale et calcifications. Traitement : vitamine D, chélateurs du phosphore, calcimimétiques.",
    KDIGO_MBD, saisie=multiple("+Hyperparathyroïdie secondaire", "+Hyperphosphatémie", "+Déficit en calcitriol", "+FGF23 élevé", "Hypercalcémie avec PTH basse", "Hypophosphatémie profonde")))
C(Carte("irc-acid", "264-20", "mecanismes", "Acidose métabolique de l’IRC", "single", 4,
    "Mécanisme principal de l’acidose métabolique de l’IRC ?",
    ["Baisse de l’excrétion d’ammonium"],
    ["Rétention d’acides", "Bicarbonate de sodium"],
    "Ammonium",
    "L’acidose de l’IRC résulte d’une baisse de l’ammoniogenèse et de l’excrétion d’acide (NH4+), avec rétention d’anions ; trou anionique d’abord normal puis augmenté. Prévention : bicarbonate de sodium, cible de bicarbonates > 22 mmol/L.",
    CUEN, saisie=unique("+Baisse de l’excrétion d’ammonium", "Pertes digestives de bicarbonates", "Hyperventilation", "Excès de chlore alimentaire"),
    precisions=[P("Cible de bicarbonatémie ?", ["> 22 mmol/L", "22 mmol/L", "Plus de 22"])]))
C(Carte("irc-acid2", "264-21", "complications", "Conséquences de l’acidose", "multi", 4,
    "Conséquences de l’acidose métabolique chronique de l’IRC ?",
    ["Dénutrition, hyperkaliémie, atteinte osseuse, progression"],
    ["Catabolisme protéique", "Bicarbonate de sodium"],
    "Catabolisme",
    "L’acidose chronique favorise catabolisme protéique et fonte musculaire, hyperkaliémie, ostéopathie (tampon osseux), résistance à l’insuline et progression de la MRC.",
    CUEN, saisie=multiple("+Fonte musculaire", "+Hyperkaliémie", "+Déminéralisation osseuse", "+Progression de la MRC", "Hypercalcémie", "Prise de masse musculaire")))
C(Carte("irc-dialyse", "264-22", "prises-en-charge", "Principes de la dialyse", "sort", 3,
    "Range chaque élément : hémodialyse ou dialyse péritonéale ?",
    ["HD : fistule, dialyseur ; DP : péritoine, cathéter"],
    ["Diffusion et convection", "Ultrafiltration"],
    "Membrane",
    "Hémodialyse : membrane synthétique (dialyseur), accès par fistule artérioveineuse, 3 séances de 4 h par semaine. Dialyse péritonéale : membrane péritonéale, cathéter abdominal, dialysat hypertonique (glucose), à domicile. Échanges par diffusion (gradient) et convection (ultrafiltration).",
    CUEN, saisie=tri("Hémodialyse", "Dialyse péritonéale", a=["Fistule artérioveineuse", "Dialyseur à membrane synthétique", "Trois séances par semaine"],
                     b=["Membrane péritonéale", "Cathéter abdominal", "Dialysat glucosé hypertonique"])))

LOT.combos += [
    ("Définir et classer", ["irc-def", "irc-albu", "irc-stades", "irc-prot"]),
    ("Néphroprotection", ["irc-nephroprot", "irc-iec", "irc-protid", "irc-progf"]),
    ("Complications", ["irc-anemie", "irc-pca", "irc-acid", "irc-cv"]),
]

# --- variantes 2026-12 ---
C(Carte("irc-v2-prog", "264-14", "etiologies", "Facteurs de progression de la MRC", "truefalse", 5,
    "Progression de la maladie rénale chronique : vrai ou faux ?",
    ["Protéinurie, HTA, tabac, diabète"],
    ["Albumine urinaire", "Tension", "Cigarette"],
    "Accélérateurs",
    "Facteurs de progression : protéinurie ou albuminurie (le plus puissant), HTA, diabète déséquilibré, tabac, obésité, apports protéiques excessifs, néphrotoxiques, épisodes d’insuffisance rénale aiguë. Leur contrôle est l’objectif de la néphroprotection.",
    CUEN, saisie=vrai_faux("V La protéinurie accélère la perte de DFG | La protéinurie ralentit la perte de DFG",
                           "V Le tabac est un facteur de progression | Le tabac protège la fonction rénale",
                           "F Un régime hyperprotidique ralentit la progression | Un excès de protéines accélère la progression")))
C(Carte("irc-v2-isglt2", "264-15", "medicaments", "Néphroprotection médicamenteuse", "single", 6,
    "MRC avec albuminurie sous IEC à dose maximale. Traitement à ajouter ?",
    ["Inhibiteur de SGLT2"],
    ["Gliflozine", "Glycosurie", "Cardio-rénal"],
    "Néphroprotection",
    "Néphroprotection : bloqueur du système rénine-angiotensine (IEC ou ARA2) à dose maximale tolérée si albuminurie, inhibiteur de SGLT2 (dapagliflozine, empagliflozine) diabétique ou non, finérénone dans la néphropathie diabétique, sel < 6 g/j, apports protéiques ≈ 0,8 g/kg/j, contrôle tensionnel, arrêt du tabac. Pas de double blocage IEC + ARA2.",
    KDIGO, saisie=unique("+Inhibiteur de SGLT2", "Double blocage IEC et ARA2", "Supplément protéique oral", "Anti-inflammatoire non stéroïdien")))
C(Carte("irc-v2-aggrav", "264-09", "etiologies", "Aggravation aiguë d’une MRC", "single", 5,
    "MRC stade 3, gastro-entérite, créatinine qui double. Cause probable ?",
    ["Déshydratation extracellulaire"],
    ["Diarrhée", "Pli cutané", "Fonctionnel"],
    "Réversible",
    "Causes d’aggravation aiguë d’une MRC : déshydratation (diarrhée, diurétiques), médicaments néphrotoxiques (AINS, IEC-ARA2 en situation de déshydratation, aminosides), produits de contraste iodés, obstacle sur les voies urinaires, poussée de la néphropathie, HTA mal contrôlée, insuffisance cardiaque.",
    CUEN, saisie=unique("+Déshydratation extracellulaire", "Progression de la néphropathie initiale", "Glomérulonéphrite rapidement progressive", "Hypercalcémie")))
C(Carte("irc-v2-chron", "264-11", "signes", "Arguments pour une MRC", "multi", 6,
    "Arguments en faveur d’une atteinte rénale chronique plutôt qu’aiguë ?",
    ["Petits reins, anémie, hypocalcémie"],
    ["Échographie", "Érythropoïétine", "Phosphocalcique"],
    "Ancienneté",
    "Arguments de chronicité : créatinine antérieure élevée, reins de petite taille (< 10 cm) mal différenciés à l’échographie, anémie normocytaire arégénérative, hypocalcémie et hyperphosphatémie. Exceptions avec reins de taille normale ou augmentée : diabète, polykystose, amylose, VIH.",
    CUEN, saisie=multiple("+Petits reins", "+Anémie normocytaire arégénérative", "+Hypocalcémie", "Reins de taille augmentée", "Créatinine normale 3 mois avant")))
C(Carte("irc-v2-duree", "264-01", "seuils", "Définition de la MRC", "single", 5,
    "Durée minimale des anomalies pour définir une maladie rénale chronique ?",
    ["3 mois"],
    ["Chronicité", "Persistance", "Deux dosages"],
    "Durée",
    "Maladie rénale chronique : DFG < 60 mL/min/1,73 m² ou marqueur d’atteinte rénale (albuminurie, hématurie, anomalie morphologique ou histologique) persistant plus de 3 mois. Insuffisance rénale chronique terminale : DFG < 15.",
    KDIGO, saisie=unique("+3 mois", "1 mois", "6 mois", "12 mois")))
C(Carte("irc-v2-deces", "264-02", "complications", "Risque évolutif de la MRC", "single", 6,
    "MRC stade 3 : première cause de décès ?",
    ["Maladie cardiovasculaire"],
    ["Athérome", "Cœur", "Vaisseaux"],
    "Avant le stade terminal",
    "Le risque cardiovasculaire augmente dès les premiers stades de MRC : la plupart des patients meurent d’une cause cardiovasculaire avant d’atteindre le stade de suppléance. Le risque évolutif dépend du DFG et de l’albuminurie (classification KDIGO).",
    KDIGO, saisie=unique("+Maladie cardiovasculaire", "Insuffisance rénale terminale", "Hyperkaliémie aiguë", "Infections")))
C(Carte("irc-w-prog-prot", "264-14", "seuils", "Progression de la MRC", "single", 6,
    "Facteur de progression de la MRC le plus prédictif de déclin du DFG ?",
    ["Albuminurie"],
    ["Urines", "Rapport", "Filtre glomérulaire"],
    "Marqueur de pronostic",
    "Facteurs de progression : albuminurie ou protéinurie (le plus puissant), HTA, diabète déséquilibré, tabac, obésité, épisodes d’insuffisance rénale aiguë, néphrotoxiques.",
    KDIGO, saisie=unique("+Albuminurie", "Hyperuricémie", "Âge jeune", "Anémie modérée bien tolérée")))
C(Carte("irc-w-nephro-sel", "264-15", "prises-en-charge", "Néphroprotection", "single", 6,
    "MRC avec HTA : apport sodé conseillé ?",
    ["Moins de 6 g de sel par jour"],
    ["Régime", "Sodium", "Hygiène de vie"],
    "Restriction modérée",
    "La néphroprotection associe contrôle tensionnel (cible PAS < 120-130 selon tolérance), IEC ou ARA2 si albuminurie, iSGLT2, réduction sodée (< 6 g de sel/j), arrêt du tabac, éviction des néphrotoxiques.",
    HAS, saisie=unique("+Moins de 6 g de sel par jour", "Sans sel strict", "Plus de 12 g par jour", "Pas de recommandation particulière sur le sel")))
C(Carte("irc-w-aggrav-ains", "264-09", "medicaments", "Aggravation de la MRC", "single", 6,
    "MRC stade 3 sous IEC, lombalgie traitée par ibuprofène : risque ?",
    ["Insuffisance rénale aiguë"],
    ["Hémodynamique", "Association", "Prostaglandines"],
    "Néphrotoxicité fonctionnelle",
    "Les AINS, surtout associés à un IEC ou un ARA2 et un diurétique, provoquent une insuffisance rénale aiguë fonctionnelle chez l’insuffisant rénal : à éviter.",
    CUEN, saisie=unique("+Insuffisance rénale aiguë", "Hypokaliémie", "Polyglobulie", "Hypotension orthostatique isolée")))
C(Carte("irc-w-parench-echo", "264-11", "imagerie", "Atteinte parenchymateuse", "single", 6,
    "Échographie d’une MRC parenchymateuse évoluée : aspect des reins ?",
    ["Petits et dédifférenciés"],
    ["Taille", "Cortex", "Échogénicité"],
    "Atrophie",
    "Une MRC parenchymateuse évoluée donne de petits reins (< 10 cm), dédifférenciés, hyperéchogènes. Exceptions avec reins normaux ou gros : diabète, amylose, polykystose, VIH.",
    CUEN, saisie=unique("+Petits et dédifférenciés", "Gros et dilatés", "Asymétriques", "Normaux avec dilatation pyélocalicielle")))
C(Carte("irc-w-def-albu", "264-01", "seuils", "Définition de la MRC", "single", 6,
    "DFG à 75 mL/min, albuminurie à 50 mg/mmol depuis 6 mois : MRC ?",
    ["Oui"],
    ["Marqueur", "Durée", "Atteinte"],
    "Lésion rénale",
    "La MRC est définie par un DFG < 60 mL/min/1,73 m² ou un marqueur d’atteinte rénale (albuminurie, hématurie, anomalie morphologique ou histologique) persistant plus de 3 mois.",
    KDIGO, saisie=unique("+Oui", "Non, le DFG est normal", "Non, il faut 12 mois", "Oui, à condition d’être diabétique")))
C(Carte("irc-w-risque-irct", "264-02", "sante-publique", "Évolution de la MRC", "single", 6,
    "DFG inférieur à 15 mL/min/1,73 m² : stade ?",
    ["Stade 5"],
    ["Terminal", "Suppléance", "Classification"],
    "Insuffisance rénale terminale",
    "Stades : G1 ≥ 90, G2 60-89, G3a 45-59, G3b 30-44, G4 15-29, G5 < 15 mL/min/1,73 m² (insuffisance rénale terminale, discussion de la suppléance).",
    KDIGO, saisie=unique("+Stade 5", "Stade 3b", "Stade 4", "Stade 2 avec albuminurie")))
C(Carte("irc-w-cv-hvg", "264-18", "complications", "Complications cardiovasculaires", "single", 6,
    "Atteinte cardiaque la plus fréquente au cours de l’IRC ?",
    ["Hypertrophie ventriculaire gauche"],
    ["HTA", "Anémie", "Échocardiographie"],
    "Remodelage",
    "Complications cardiovasculaires de l’IRC : HVG (HTA, anémie, surcharge), athérosclérose accélérée, calcifications vasculaires et valvulaires, insuffisance cardiaque, péricardite urémique.",
    CUEN, saisie=unique("+Hypertrophie ventriculaire gauche", "Myocardite", "Endocardite", "Cardiomyopathie dilatée d’origine virale chronique")))
C(Carte("irc-w-pca-pth", "264-19", "biologie", "Troubles phosphocalciques", "single", 6,
    "IRC stade 4 : évolution habituelle de la PTH ?",
    ["Augmentée"],
    ["Parathyroïdes", "Calcitriol", "Phosphore"],
    "Hyperparathyroïdie secondaire",
    "Au cours de l’IRC, l’hyperphosphatémie, la baisse du calcitriol et l’hypocalcémie stimulent la PTH (hyperparathyroïdie secondaire), avec FGF23 élevé.",
    KDIGO_MBD, saisie=unique("+Augmentée", "Effondrée", "Normale", "Indosable dans le sérum")))
C(Carte("irc-w-clin-anemie", "264-06", "biologie", "Anémie de l’IRC", "single", 6,
    "Anémie de l’IRC : mécanisme principal ?",
    ["Défaut d’EPO"],
    ["Hormone", "Rein", "Production"],
    "Arégénérative",
    "L’anémie de l’IRC est normocytaire, normochrome, arégénérative, par défaut de production d’érythropoïétine ; corriger d’abord une carence martiale avant un agent stimulant l’érythropoïèse.",
    CUEN, saisie=unique("+Défaut d’EPO", "Hémolyse", "Carence en vitamine B12", "Saignement digestif occulte chronique")))
C(Carte("irc-w-obst-echo", "264-10", "imagerie", "MRC obstructive", "single", 6,
    "Homme âgé, MRC, dysurie : examen pour une cause obstructive ?",
    ["Échographie rénale et vésicale"],
    ["Dilatation", "Résidu", "Prostate"],
    "Obstacle",
    "Une MRC d’origine obstructive est suggérée par des troubles mictionnels, un résidu post-mictionnel et une dilatation des cavités pyélocalicielles à l’échographie ; protéinurie faible.",
    CUEN, saisie=unique("+Échographie rénale et vésicale", "Biopsie rénale", "Scintigraphie", "Artériographie rénale bilatérale sélective")))
C(Carte("irc-w-prot-rac", "264-03", "biologie", "Quantification de la protéinurie", "single", 6,
    "Rapport albuminurie/créatininurie entre 3 et 30 mg/mmol : catégorie ?",
    ["A2"],
    ["Microalbuminurie", "KDIGO", "Seuil"],
    "Atteinte modérée",
    "Catégories d’albuminurie (RAC) : A1 < 3 mg/mmol ; A2 3 à 30 mg/mmol ; A3 > 30 mg/mmol. Sur échantillon d’urine du matin, à confirmer.",
    KDIGO, saisie=unique("+A2", "A1", "A3", "Non classée")))
C(Carte("irc-w-iec-kali", "264-16", "medicaments", "Bloqueurs du SRA", "single", 6,
    "Après introduction d’un IEC dans une MRC : hausse de créatinine tolérée ?",
    ["Moins de 30 %"],
    ["Hémodynamique", "Surveillance", "Seuil"],
    "Effet attendu",
    "Après introduction d’un IEC ou ARA2, contrôler créatinine et kaliémie à 1-2 semaines : une hausse de créatinine < 30 % est attendue et tolérée ; au-delà, rechercher une sténose artérielle rénale ou une hypovolémie.",
    KDIGO, saisie=unique("+Moins de 30 %", "Moins de 5 %", "Plus de 100 %", "La moindre hausse impose l’arrêt")))
C(Carte("irc-w-protid-risque", "264-17", "prises-en-charge", "Restriction protidique", "single", 6,
    "Risque d’une restriction protidique trop stricte dans la MRC ?",
    ["Dénutrition"],
    ["Albumine", "Muscle", "Diététicien"],
    "Équilibre",
    "La restriction protidique modérée (0,8 g/kg/j) ralentit la progression ; plus stricte, elle expose à la dénutrition et nécessite un suivi diététique.",
    HAS, saisie=unique("+Dénutrition", "Hyperkaliémie", "Hypercalcémie", "Prise de poids rapide")))
C(Carte("irc-w-dialyse-hd", "264-22", "prises-en-charge", "Dialyse", "single", 6,
    "Abord vasculaire de référence pour l’hémodialyse chronique ?",
    ["Fistule artérioveineuse"],
    ["Bras", "Anastomose", "Préserver les veines"],
    "Accès durable",
    "L’abord de référence de l’hémodialyse chronique est la fistule artérioveineuse, créée plusieurs mois avant : préserver le capital veineux des membres supérieurs dès le stade 3. La dialyse péritonéale utilise un cathéter péritonéal.",
    CUEN, saisie=unique("+Fistule artérioveineuse", "Cathéter fémoral", "Voie veineuse périphérique", "Chambre implantable")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("irc-z-pa1", "264-11", "imagerie", "Reins de taille normale", "multi", 6,
    "MRC avec reins de taille normale ou augmentée : causes ?",
    ["Néphropathie diabétique", "Polykystose rénale", "Amylose"],
    ["Glycémie", "Kystes", "Dépôts"],
    "Exceptions",
    "Les reins d’une MRC évoluée sont petits (< 10 cm) et mal différenciés ; exceptions avec reins normaux ou augmentés : néphropathie diabétique, polykystose, amylose, VIH.",
    CUEN, saisie=multiple("+Néphropathie diabétique", "+Polykystose rénale", "+Amylose", "Néphroangiosclérose", "Pyélonéphrite chronique")))
C(Carte("irc-z-pa2", "264-11", "biologie", "Arguments de chronicité", "truefalse", 5,
    "Arguments en faveur d’une maladie rénale chronique : vrai ou faux ?",
    ["Vrai"],
    ["Antériorité", "Taille", "Phosphocalcique"],
    "Chronicité",
    "Arguments de chronicité : créatinine antérieure élevée, reins de petite taille (< 10 cm) mal différenciés, anémie normocytaire arégénérative, hypocalcémie avec hyperparathyroïdie secondaire.",
    CUEN, saisie=vrai_faux("V Une créatinine antérieure élevée oriente vers la chronicité | Une créatinine antérieure élevée oriente vers l’aigu",
                           "V Des reins < 10 cm orientent vers la chronicité | Des reins < 10 cm orientent vers l’aigu",
                           "V L’anémie arégénérative oriente vers la chronicité | L’anémie oriente vers une insuffisance rénale aiguë fonctionnelle")))
C(Carte("irc-z-rc1", "264-06", "biologie", "Traiter l’anémie de l’IRC", "order", 5,
    "Anémie de l’IRC : ordre de la prise en charge ?",
    ["Corriger la carence martiale", "Agent stimulant l’érythropoïèse", "Cible 10 à 12 g/dL"],
    ["Fer", "EPO", "Objectif"],
    "Séquence",
    "On corrige d’abord une carence martiale avant un agent stimulant l’érythropoïèse, avec une cible d’hémoglobine de 10 à 12 g/dL (pas de normalisation).",
    KDIGO, saisie=ordre("Corriger une carence martiale", "Débuter un agent stimulant l’érythropoïèse", "Maintenir l’hémoglobine entre 10 et 12 g/dL")))
C(Carte("irc-z-rc2", "264-06", "signes", "Manifestations tardives", "truefalse", 5,
    "Retentissement clinique de l’IRC : vrai ou faux ?",
    ["Vrai"],
    ["Silence", "Démangeaisons", "Nuit"],
    "Clinique",
    "L’IRC reste longtemps asymptomatique ; au stade avancé : asthénie, HTA, prurit, nausées, crampes, troubles du sommeil, signes de surcharge.",
    CUEN, saisie=vrai_faux("V Elle reste longtemps asymptomatique | Elle est symptomatique dès le stade 1",
                           "V Le prurit apparaît au stade avancé | Le prurit est le premier signe de la maladie",
                           "V Les troubles du sommeil sont possibles | Les troubles du sommeil excluent une IRC")))
C(Carte("irc-z-rc3", "264-06", "biologie", "Cible d’hémoglobine", "range", 5,
    "Anémie de l’IRC traitée par EPO : borne haute de la cible d’hémoglobine ?",
    ["12"],
    ["Plafond", "Risque", "Normalisation"],
    "Seuil",
    "Sous agent stimulant l’érythropoïèse, la cible d’hémoglobine est de 10 à 12 g/dL : une normalisation complète augmente le risque d’événements cardiovasculaires.",
    KDIGO, saisie=curseur("Hémoglobine cible maximale", 12, 8, 16, 0.5, "g/dL")))
C(Carte("irc-z-ag1", "264-09", "etiologies", "Causes d’aggravation", "sort", 5,
    "MRC : cause d’aggravation aiguë réversible ou évolution propre ?",
    ["Aiguë : déshydratation, AINS, iode, obstacle, IEC si hypovolémie ; propre : poussée de la néphropathie"],
    ["Facteur", "Évitable", "Maladie"],
    "Tri",
    "Causes d’aggravation aiguë d’une MRC : déshydratation, médicaments néphrotoxiques (AINS, produits iodés, aminosides), IEC/ARA2 en situation d’hypovolémie, obstacle, sténose de l’artère rénale, poussée de la néphropathie ; à rechercher systématiquement car souvent réversibles.",
    CUEN, saisie=tri("Facteur extérieur réversible", "Atteinte rénale elle-même",
                     a=("Gastro-entérite avec déshydratation", "Prise d’ibuprofène", "Scanner injecté", "Rétention aiguë d’urine"),
                     b=("Poussée de glomérulonéphrite", "Progression de la néphropathie diabétique"))))
C(Carte("irc-z-ag2", "264-09", "medicaments", "IEC et hypovolémie", "single", 5,
    "MRC sous IEC, diarrhée profuse : conduite vis-à-vis de l’IEC ?",
    ["Suspension temporaire"],
    ["Volume", "Filtration", "Reprise"],
    "Adaptation",
    "Les IEC/ARA2 en situation d’hypovolémie provoquent une insuffisance rénale aiguë fonctionnelle chez l’insuffisant rénal : on les suspend temporairement le temps de la déshydratation.",
    HAS, saisie=unique("+Suspension temporaire", "Doublement de la dose", "Ajout d’un AINS", "Ajout d’un diurétique de l’anse")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("irc-u-ag1", "264-09", "etiologies", "Aggravation de la MRC", "truefalse", 5,
    "Causes d’aggravation d’une MRC : vrai ou faux ?",
    ["Fréquentes, souvent réversibles"],
    ["Hypovolémie", "Médicaments", "Recherche"],
    "Facteurs aggravants",
    "Causes d’aggravation à rechercher systématiquement car souvent réversibles : hypovolémie (diarrhée, diurétiques), IEC/ARA2 en situation d’hypovolémie, AINS, produits de contraste iodés, obstacle, insuffisance cardiaque, sténose de l’artère rénale, HTA non contrôlée.",
    CUEN, saisie=vrai_faux("V Une insuffisance cardiaque décompensée peut aggraver la MRC | L’insuffisance cardiaque est sans effet sur la fonction rénale",
                           "V Une sténose de l’artère rénale peut aggraver la MRC sous IEC | Une sténose de l’artère rénale protège le rein sous IEC",
                           "V Ces causes sont souvent réversibles | Ces causes sont irréversibles par nature")))
C(Carte("irc-u-ag2", "264-09", "etiologies", "IEC et hypovolémie", "single", 5,
    "MRC sous ARA2 et diurétique, vomissements : mécanisme de l’insuffisance rénale aiguë ?",
    ["Fonctionnel, par hypovolémie"],
    ["Perfusion", "Artériole efférente", "Filtration"],
    "Mécanisme",
    "En situation d’hypovolémie, les IEC/ARA2 suppriment la vasoconstriction de l’artériole efférente qui maintient la filtration : insuffisance rénale aiguë fonctionnelle, réversible après réhydratation et suspension temporaire.",
    CUEN, saisie=unique("+Fonctionnel, par hypovolémie", "Nécrose tubulaire aiguë toxique d’emblée", "Néphropathie interstitielle immunoallergique", "Glomérulonéphrite rapidement progressive")))
C(Carte("irc-u-obst", "264-10", "signes", "MRC obstructive", "multi", 5,
    "MRC : arguments pour une origine obstructive ?",
    ["Résidu post-mictionnel", "Antécédent de lithiase", "Chirurgie pelvienne", "Dilatation des cavités"],
    ["Vessie", "Uretères", "Échographie"],
    "Obstacle",
    "Origine obstructive suggérée par des troubles mictionnels, un résidu post-mictionnel, des antécédents de lithiase, de chirurgie ou de radiothérapie pelvienne, une dilatation des cavités pyélocalicielles, une acidose précoce ; la protéinurie est faible.",
    CUEN, saisie=multiple("+Résidu post-mictionnel", "+Antécédent de lithiase", "+Chirurgie pelvienne", "+Dilatation des cavités", "Protéinurie > 3 g/j", "Hématurie avec cylindres")))
C(Carte("irc-u-np1", "264-15", "seuils", "Objectifs de néphroprotection", "truefalse", 5,
    "Néphroprotection : vrai ou faux ?",
    ["PA < 130/80, protéinurie < 0,5 g/j"],
    ["Cibles", "Albuminurie", "Bloqueur"],
    "Objectifs",
    "Néphroprotection : bloqueur du système rénine-angiotensine (IEC ou ARA2) à dose maximale tolérée si albuminurie, iSGLT2, PA < 130/80 (PAS < 120-130 selon tolérance), protéinurie < 0,5 g/j, sel < 6 g/j, protéines ≈ 0,8 g/kg/j, arrêt du tabac.",
    KDIGO, saisie=vrai_faux("V La cible tensionnelle est < 130/80 si albuminurie | La cible tensionnelle est < 160/100 si albuminurie",
                            "V L’objectif de protéinurie est < 0,5 g/j | L’objectif de protéinurie est < 3 g/j",
                            "V L’IEC ou l’ARA2 est poussé à la dose maximale tolérée | L’IEC ou l’ARA2 est gardé à la dose minimale")))
C(Carte("irc-u-np2", "264-15", "seuils", "Apports protéiques", "value", 5,
    "MRC : apport protéique conseillé (g/kg/j) ?",
    ["0,8 g/kg/j"],
    ["Régime", "Diététicienne", "Normoprotidique"],
    "Diététique",
    "Dans la MRC, on conseille un apport protéique d’environ 0,8 g/kg/j (éviter l’excès sans dénutrir) et moins de 6 g de sel par jour.",
    KDIGO, saisie=curseur("Protéines (g/kg/j)", 0.8, 0.2, 2, 0.1, "g/kg/j")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("irc-s-prog1", "264-14", "prises-en-charge", "Apports", "single", 5,
    "MRC : apports alimentaires favorisant la progression ?",
    ["Protéines et sel en excès"],
    ["Néphroprotection", "Diététique", "Hyperfiltration"],
    "Facteurs",
    "Facteurs de progression de la MRC : HTA, protéinurie, diabète déséquilibré, tabac, apports protéiques et sodés excessifs, néphrotoxiques ; leur contrôle est l’objectif de la néphroprotection (IEC ou ARA2, iSGLT2, objectifs tensionnels).",
    KDIGO, saisie=unique("+Protéines et sel en excès", "Fibres alimentaires", "Eau en quantité normale", "Fruits et légumes frais de saison")))
C(Carte("irc-s-prog2", "264-14", "medicaments", "iSGLT2", "single", 6,
    "MRC albuminurique sous IEC : classe ajoutée pour ralentir la progression ?",
    ["iSGLT2"],
    ["Gliflozine", "Néphroprotection", "Albuminurie"],
    "Néphroprotection",
    "Les iSGLT2 (gliflozines) ralentissent la progression de la MRC, avec ou sans diabète, en complément du blocage du système rénine-angiotensine.",
    KDIGO, saisie=unique("+iSGLT2", "AINS", "Sulfamide hypoglycémiant", "Diurétique épargneur de potassium")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("irc-j-def1", "264-01", "signes", "Marqueurs d’atteinte rénale", "multi", 5,
    "Marqueurs d’atteinte rénale définissant une MRC malgré un DFG normal ?",
    ["Albuminurie", "Hématurie d’origine rénale", "Anomalie morphologique"],
    ["Plus de 3 mois", "Lésion", "Structure"],
    "Critères",
    "MRC : DFG < 60 mL/min/1,73 m² et/ou marqueur d’atteinte rénale (albuminurie, hématurie d’origine rénale, troubles tubulaires, anomalie morphologique ou histologique) persistant plus de 3 mois.",
    KDIGO, saisie=multiple("+Albuminurie", "+Hématurie d’origine rénale", "+Anomalie morphologique", "Hyperuricémie isolée", "Créatinine à la limite haute")))
C(Carte("irc-j-prot1", "264-03", "biologie", "Bandelette : rôle", "single", 4,
    "Bandelette urinaire positive pour les protéines : étape suivante ?",
    ["Rapport protéinurie/créatininurie"],
    ["Quantification", "Échantillon", "Dépistage"],
    "Quantification",
    "La bandelette ne sert qu’au dépistage ; la protéinurie se quantifie par le rapport protéinurie (ou albuminurie) sur créatininurie sur échantillon : A1 < 3, A2 3 à 30, A3 > 30 mg/mmol.",
    KDIGO, saisie=unique("+Rapport protéinurie/créatininurie", "Nouvelle bandelette", "Échographie rénale", "Biopsie rénale percutanée d’emblée")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("irc-h-pca1", "264-19", "biologie", "IRC : FGF23", "single", 6,
    "IRC : première anomalie du métabolisme phosphocalcique ?",
    ["Hausse du FGF23"],
    ["Phosphate", "Calcitriol"],
    "Physiopathologie",
    "La hausse du FGF23 est précoce (maintien de la phosphatémie), puis baisse de la synthèse de calcitriol, hypocalcémie, hyperphosphatémie tardive et hyperparathyroïdie secondaire.",
    KDIGO_MBD, saisie=unique("+Hausse du FGF23", "Hyperphosphatémie", "Hypercalcémie", "Baisse de la PTH")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("irc-f-cv1", "264-18", "complications", "IRC : mortalité", "single", 5,
    "Insuffisance rénale chronique : première cause de décès ?",
    ["Cardiovasculaire"],
    ["Mortalité", "Athérome"],
    "Pronostic",
    "Complications cardiovasculaires de l’IRC : première cause de décès ; HVG, athérosclérose accélérée, calcifications vasculaires et valvulaires, insuffisance cardiaque, troubles du rythme (hyperkaliémie), péricardite urémique.",
    HAS, saisie=unique("+Cardiovasculaire", "Infectieuse", "Néoplasique", "Hyperkaliémie isolée")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("irc-d-prot1", "264-17", "prises-en-charge", "Restriction protidique", "single", 4,
    "MRC stade 4 : apport protidique recommandé ?",
    ["0,6 à 0,8 g/kg/j"],
    ["Diététique", "Progression"],
    "Apport",
    "La restriction protidique modérée (0,6-0,8 g/kg/j) ralentit la progression de la MRC et réduit l’acidose, sans descendre sous 0,6 g/kg/j sauf encadrement, à cause du risque de dénutrition ; elle nécessite un suivi diététique. En dialyse, les besoins remontent à 1 à 1,2 g/kg/j.",
    KDIGO, saisie=unique("+0,6 à 0,8 g/kg/j", "2 à 3 g/kg/j", "0,1 à 0,2 g/kg/j", "1,5 à 2 g/kg/j")))
C(Carte("irc-d-prot2", "264-17", "prises-en-charge", "Protéines en dialyse", "single", 5,
    "Patient hémodialysé : besoins protidiques ?",
    ["1 à 1,2 g/kg/j"],
    ["Pertes", "Dénutrition"],
    "Apport",
    "En dialyse, les pertes et le catabolisme imposent d’augmenter les apports à 1-1,2 g/kg/j.",
    KDIGO, saisie=unique("+1 à 1,2 g/kg/j", "0,3 g/kg/j", "0,6 g/kg/j", "3 g/kg/j")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("irc-b-stg1", "264-07", "maladies", "Stades G de la MRC", "single", 4,
    "DFG à 25 mL/min/1,73 m² : stade ?",
    ["G4"],
    ["KDIGO", "Sévère"],
    "Stade",
    "Stades G : G1 ≥ 90 (avec marqueur d’atteinte rénale), G2 60-89, G3a 45-59, G3b 30-44, G4 15-29, G5 < 15 mL/min/1,73 m². La classification croise le stade G et la catégorie d’albuminurie A (A1 < 30, A2 30-300, A3 > 300 mg/g).",
    KDIGO, saisie=unique("+G4", "G3a", "G3b", "G5")))
C(Carte("irc-b-stg2", "264-07", "maladies", "Stade G5", "single", 4,
    "Stade G5 de la MRC : seuil de DFG ?",
    ["< 15"],
    ["Terminale", "Suppléance"],
    "Seuil",
    "Le stade G5 (insuffisance rénale terminale) correspond à un DFG < 15 mL/min/1,73 m².",
    KDIGO, saisie=unique("+< 15", "< 30", "< 45", "< 60")))
C(Carte("irc-b-stg3", "264-07", "maladies", "Stade G1", "single", 5,
    "DFG à 95 : condition pour parler de MRC ?",
    ["Marqueur d’atteinte rénale"],
    ["Albuminurie", "3 mois"],
    "Critère",
    "Aux stades G1-G2, la MRC suppose un marqueur d’atteinte rénale (albuminurie, hématurie, anomalie morphologique) persistant plus de 3 mois.",
    CUEN, saisie=unique("+Marqueur d’atteinte rénale", "Âge > 65 ans", "Diabète", "Hypertension artérielle traitée")))
C(Carte("irc-b-prg1", "264-08", "maladies", "Déclin physiologique", "single", 4,
    "Déclin physiologique du DFG après 40 ans ?",
    ["≈ 1 mL/min/an"],
    ["Âge", "Normal"],
    "Rythme",
    "Le déclin physiologique est d’environ 1 mL/min/an après 40 ans ; un déclin rapide (> 5 mL/min/an) impose un avis néphrologique. Des équations (KFRE, à partir de l’âge, du sexe, du DFG et de l’albuminurie) estiment le risque d’IRC terminale.",
    CUEN, saisie=unique("+≈ 1 mL/min/an", "≈ 10 mL/min/an", "≈ 0,1 mL/min/an", "≈ 5 mL/min/mois")))
C(Carte("irc-b-prg2", "264-08", "maladies", "Déclin rapide", "single", 5,
    "MRC : déclin du DFG imposant un avis néphrologique ?",
    ["> 5 mL/min/an"],
    ["Progression", "Rapide"],
    "Seuil",
    "Un déclin > 5 mL/min/1,73 m² par an est un déclin rapide justifiant un avis néphrologique.",
    HAS, saisie=unique("+> 5 mL/min/an", "> 0,5 mL/min/an", "> 1 mL/min/an", "> 50 mL/min/an")))
C(Carte("irc-b-prg3", "264-08", "scores", "KFRE", "single", 5,
    "Équation KFRE : ce qu’elle estime ?",
    ["Risque d’IRC terminale"],
    ["2 à 5 ans", "Albuminurie"],
    "Score",
    "La Kidney Failure Risk Equation estime le risque d’IRC terminale à 2 et 5 ans à partir de l’âge, du sexe, du DFG et de l’albuminurie.",
    KDIGO, saisie=unique("+Risque d’IRC terminale", "DFG mesuré", "Risque d’infarctus", "Mortalité à 10 ans")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("irc-n-evo1", "264-02", "complications", "Évolution de la MRC", "single", 5,
    "MRC : devenir le plus fréquent des patients ?",
    ["Décès cardiovasculaire"],
    ["Suppléance", "Athérome"],
    "Pronostic",
    "La MRC expose à l’insuffisance rénale terminale, mais la plupart des patients meurent d’une cause cardiovasculaire avant d’atteindre le stade de suppléance. Classification KDIGO : G1 ≥ 90, G2 60-89, G3a 45-59, G3b 30-44, G4 15-29, G5 < 15 mL/min/1,73 m².",
    KDIGO, saisie=unique("+Décès cardiovasculaire", "Dialyse avant 5 ans", "Greffe rénale", "Guérison spontanée")))
C(Carte("irc-n-evo2", "264-02", "scores", "Stades KDIGO", "match", 5,
    "Associer stade KDIGO et DFG (mL/min/1,73 m²)",
    ["Associer"],
    ["Filtration", "Classification"],
    "Stades",
    "G2 60-89 ; G3a 45-59 ; G3b 30-44 ; G4 15-29 ; G5 < 15 mL/min/1,73 m².",
    KDIGO, saisie=appariement(("G2", "60-89"), ("G3a", "45-59"), ("G4", "15-29"), ("G5", "< 15"))))

# --- couverture 2026-12 (vague 15) ---
C(Carte("irc-m-st1", "264-13", "prises-en-charge", "MRC : conduite selon le stade", "match", 5,
    "Associer stade de MRC et mesure",
    ["Associer"],
    ["DFG", "Stade"],
    "Stades",
    "Stades 1-3a : suivi par le médecin traitant, traitement de la cause, néphroprotection ; 3b : avis néphrologique, complications ; 4 : préparation à la suppléance (information, préservation du capital veineux, vaccination VHB), création de fistule artérioveineuse ; 5 : dialyse ou greffe, inscription précoce en greffe.",
    HAS, saisie=appariement(("Stade 3a", "Suivi par le médecin traitant"), ("Stade 4", "Information sur la suppléance"), ("DFG < 20 avant dialyse", "Fistule artérioveineuse"), ("Stade 5", "Dialyse ou greffe"))))
C(Carte("irc-m-st2", "264-13", "prises-en-charge", "Capital veineux", "single", 4,
    "MRC stade 4 : bras à préserver ?",
    ["Le non dominant"],
    ["Ponction", "Fistule"],
    "Préparation",
    "Préservation du capital veineux : pas de ponction ni de perfusion au bras non dominant (future fistule artérioveineuse) ; prélèvements sur le dos de la main.",
    REIN, saisie=unique("+Le non dominant", "Le dominant", "Les deux bras sauf pour perfusion", "Le bras gauche")))

# --- couverture 2026-12 (vague 16) ---

# --- couverture 2026-12 (vague 17) ---
C(Carte("irc-t-dia1", "264-22", "prises-en-charge", "Principes de la dialyse", "truefalse", 4,
    "Dialyse : vrai ou faux ?",
    ["Évaluer"],
    ["Membrane", "Fistule"],
    "Principes",
    "Échanges par diffusion (gradient de concentration) et convection (ultrafiltration) au travers d’une membrane synthétique (hémodialyse) ou du péritoine (dialyse péritonéale, à domicile). Fistule artérioveineuse créée plusieurs mois avant ; préserver le capital veineux des membres supérieurs dès le stade 3.",
    CUEN, saisie=vrai_faux("V Diffusion selon un gradient | Diffusion contre le gradient", "V Préserver les veines des bras dès le stade 3 | Ponctionner librement les veines des bras", "V Péritonéale possible à domicile | Péritonéale réservée à l’hôpital")))
C(Carte("irc-t-sra1", "264-16", "medicaments", "Bloqueurs du SRA dans l’IRC", "truefalse", 4,
    "IEC dans l’IRC : hausse tolérée de créatinine et suspension ?",
    ["Évaluer"],
    ["Créatinine", "Kaliémie"],
    "Surveillance",
    "Introduction à faible dose, contrôle de la créatinine et de la kaliémie 1 à 2 semaines après l’introduction et l’augmentation de dose ; une hausse de créatinine ≤ 30 % est tolérée ; au-delà, rechercher une sténose artérielle rénale ou une hypovolémie ; suspendre en cas de déshydratation, d’injection de produit iodé ou de chirurgie.",
    KDIGO, saisie=vrai_faux("V Hausse de créatinine ≤ 30 % tolérée | Arrêt dès 5 % de hausse", "V Suspendre si déshydratation | Doubler la dose si déshydratation", "V Contrôle après chaque augmentation de dose | Contrôle annuel seulement")))
C(Carte("irc-t-sra2", "264-16", "medicaments", "Hausse de créatinine sous IEC", "multiple", 4,
    "Créatinine + 40 % sous IEC : rechercher ?",
    ["Sténose artérielle rénale", "Hypovolémie", "AINS associés"],
    ["Hémodynamique", "Filtration"],
    "Surveillance",
    "Hausse > 30 % : rechercher une sténose artérielle rénale bilatérale, une hypovolémie, un AINS associé.",
    KDIGO, saisie=multiple("+Sténose artérielle rénale", "+Hypovolémie", "+AINS associés", "Hypercalcémie familiale", "Hyperthyroïdie")))
C(Carte("irc-t-aci1", "264-20", "mecanismes", "Acidose de l’IRC", "truefalse", 4,
    "Acidose métabolique de l’IRC : vrai ou faux ?",
    ["Évaluer"],
    ["Ammoniogenèse", "Anions"],
    "Mécanismes",
    "Défaut d’excrétion des ions H+ (baisse de l’ammoniogenèse) : trou anionique d’abord normal, puis augmenté avec rétention d’anions (phosphates, sulfates) aux stades avancés. Prévention : bicarbonate de sodium, cible de bicarbonates > 22 mmol/L.",
    KDIGO, saisie=vrai_faux("V Trou anionique d’abord normal | Trou anionique d’emblée très élevé", "V Bicarbonate de sodium oral | Chlorure de potassium IV", "V Cible > 22 mmol/L | Cible > 35 mmol/L")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("irc-l-her1", "264-12", "maladies", "Néphropathies héréditaires", "match", 3,
    "Néphropathie héréditaire et signe associé : appariez.",
    ["Appariement"],
    ["Famille", "Gènes"],
    "Indices",
    "Polykystose autosomique dominante : gros reins kystiques, kystes hépatiques, anévrysmes intracrâniens. Syndrome d’Alport : hématurie, surdité, lenticône. Maladie de Fabry : angiokératomes, cardiomyopathie, douleurs des extrémités.",
    KDIGO, saisie=appariement(("Polykystose autosomique dominante", "Anévrysmes intracrâniens"), ("Syndrome d’Alport", "Lenticône"), ("Maladie de Fabry", "Cardiomyopathie"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("irc-a-cau1", "264-05", "etiologies", "Causes d’IRC terminale", "match", 3,
    "Cause et part des IRC terminales : appariez.",
    ["Appariement"],
    ["REIN", "Dialyse"],
    "Causes",
    "Causes principales d’IRC terminale (REIN) : néphropathie hypertensive et vasculaire ≈ 25 %, néphropathie diabétique ≈ 23 %, glomérulonéphrites, polykystose et néphropathies héréditaires, néphropathies interstitielles chroniques.",
    REIN, saisie=appariement(("Néphropathie vasculaire", "≈ 25 %"), ("Néphropathie diabétique", "≈ 23 %"), ("Polykystose", "Néphropathie héréditaire"))))
C(Carte("irc-a-cau2", "264-05", "etiologies", "Néphropathies interstitielles chroniques", "multiple", 3,
    "Atteinte tubulo-interstitielle chronique : étiologies ?",
    ["Inhibiteurs de calcineurine", "Lithium", "Uropathie obstructive"],
    ["Tubule", "Toxique"],
    "Causes",
    "Causes de NIC : uropathies obstructives et reflux, médicaments (inhibiteurs de calcineurine, lithium, AINS au long cours), métaboliques (hypercalcémie, hyperuricémie), sarcoïdose, néphropathies héréditaires.",
    REIN, saisie=multiple("+Inhibiteurs de calcineurine", "+Lithium", "+Uropathie obstructive", "Néphropathie à IgA", "Lésions glomérulaires minimes")))
C(Carte("irc-a-inc1", "264-04", "sante-publique", "IRC terminale : incidence", "unique", 3,
    "Nouveaux patients débutant une suppléance rénale chaque année en France ?",
    ["Environ 11 000"],
    ["Dialyse", "Greffe"],
    "Épidémiologie",
    "Environ 11 000 patients par an débutent un traitement de suppléance (registre REIN) ; environ 95 000 personnes sont traitées, un peu plus de la moitié par dialyse.",
    REIN, saisie=unique("+Environ 11 000", "Environ 500", "Environ 100 000", "Environ 1 million")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("irc-p-cv1", "264-18", "complications", "Complications cardiovasculaires de la MRC", "multiple", 3,
    "Maladie rénale chronique : complications cardiovasculaires ?",
    ["Hypertrophie ventriculaire gauche", "Péricardite urémique", "Calcifications valvulaires", "Troubles du rythme"],
    ["Rein", "Cœur"],
    "Complications",
    "Première cause de décès des patients atteints de MRC : athérosclérose accélérée, HVG, insuffisance cardiaque par surcharge, calcifications vasculaires et valvulaires, troubles du rythme (hyperkaliémie), péricardite urémique.",
    KDIGO, saisie=multiple("+Hypertrophie ventriculaire gauche", "+Péricardite urémique", "+Calcifications valvulaires", "+Troubles du rythme", "Cardiomyopathie hypertrophique familiale", "Myocardite virale")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("irc-q2-pca1", "264-19", "mecanismes", "Troubles phosphocalciques de l’IRC", "order", 4,
    "Maladie rénale chronique : ordonnez la cascade phosphocalcique.",
    ["Ordre"],
    ["Rein", "Os"],
    "Mécanisme",
    "Au cours de l’IRC : hausse du FGF23 et rétention de phosphate, puis baisse de la synthèse de calcitriol, hypocalcémie, hyperparathyroïdie secondaire, ostéodystrophie rénale et calcifications vasculaires. Traitement : restriction en phosphore, chélateurs, vitamine D native, calcimimétiques.",
    KDIGO, saisie=ordre("Hausse du FGF23", "Baisse du calcitriol", "Hypocalcémie", "Hyperparathyroïdie secondaire")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("irc-r2-agg1", "264-09", "etiologies", "MRC : causes d’aggravation", "multiple", 2,
    "Facteurs d’aggravation aiguë d’une maladie rénale chronique ?",
    ["Déshydratation", "AINS", "Produit de contraste iodé", "HTA non contrôlée"],
    ["Rein", "Déclin"],
    "Aggravation",
    "Causes d’aggravation : déshydratation (diarrhée, diurétiques ; réversible après réhydratation), néphrotoxiques (AINS, aminosides, produits de contraste iodés), IEC/ARA2 en situation d’hypovolémie (suppression de la vasoconstriction de l’artériole efférente qui maintient la filtration), obstacle, HTA non contrôlée, infection.",
    KDIGO, saisie=multiple("+Déshydratation", "+AINS", "+Produit de contraste iodé", "+HTA non contrôlée", "Paracétamol à dose usuelle", "Activité physique adaptée")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("irc-s2-prt1", "264-03", "seuils", "Quantifier une protéinurie", "truefalse", 3,
    "Quantification de la protéinurie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Urine", "Rein"],
    "Ratio",
    "La bandelette ne sert qu’au dépistage. Quantification sur échantillon d’urine du matin : rapport albuminurie/créatininurie (A2 de 3 à 30 mg/mmol, autrefois microalbuminurie ; A3 > 30) chez le diabétique et l’hypertendu, ou rapport protéinurie/créatininurie ; protéinurie des 24 h possible.",
    KDIGO, saisie=vrai_faux("V Bandelette : dépistage | Bandelette : quantification", "V A2 de 3 à 30 mg/mmol | A2 de 300 à 3 000 mg/mmol", "V Diabétique : albuminurie | Diabétique : protéinurie des 24 h d’abord")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("irc-u2-sta1", "264-07", "seuils", "Stades de la MRC", "match", 2,
    "Associer chaque stade de MRC à son DFG (mL/min/1,73 m²).",
    ["Appariement"],
    ["Rein", "Filtration"],
    "Stades G",
    "MRC : anomalie rénale ou DFG < 60 persistant plus de 3 mois. La classification croise le stade G (G1 ≥ 90, G2 60-89, G3a 45-59, G3b 30-44, G4 15-29, G5 < 15 mL/min/1,73 m², insuffisance rénale terminale) et la catégorie d’albuminurie A (A1 < 30, A2 30-300, A3 > 300 mg/g).",
    KDIGO, saisie=appariement(("G2", "60-89"), ("G3b", "30-44"), ("G4", "15-29"), ("G5", "< 15"))))
C(Carte("irc-u2-pro1", "264-08", "seuils", "Progression de la MRC", "truefalse", 3,
    "Progression de la maladie rénale chronique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["DFG", "Néphrologue"],
    "Déclin",
    "La progression s’estime par la pente du DFG et l’évolution de l’albuminurie. Déclin rapide : perte > 5 mL/min/1,73 m² par an (ou > 25 % avec changement de stade), ce qui impose un avis néphrologique. Facteurs de progression : HTA, albuminurie, diabète, tabac, néphrotoxiques.",
    KDIGO, saisie=vrai_faux("V Déclin rapide > 5 mL/min par an | Déclin rapide > 20 mL/min par an", "V Albuminurie : facteur de progression | Albuminurie sans valeur pronostique", "V Avis néphrologique si déclin rapide | Avis néphrologique au stade G5 seulement")))

# --- couverture 2026-12 (vague 29) ---

# --- couverture 2026-12 (vague 30) ---

# --- couverture 2026-12 (vague 32) ---
C(Carte("irc-z2-np1", "264-14", "prises-en-charge", "Néphroprotection", "multiple", 2,
    "Maladie rénale chronique : mesures de néphroprotection ?",
    ["Restriction sodée", "iSGLT2", "Arrêt du tabac"],
    ["Rein", "Progression"],
    "Ralentir",
    "Facteurs de progression : protéinurie (le plus puissant), HTA, diabète déséquilibré, tabac, apports protéiques et sodés excessifs, néphrotoxiques. Leur contrôle est l’objectif de la néphroprotection : IEC ou ARA2, iSGLT2 en complément du blocage du système rénine-angiotensine, objectifs tensionnels, réduction du sel, arrêt du tabac.",
    KDIGO, saisie=multiple("+Restriction sodée", "+iSGLT2", "+Arrêt du tabac", "Régime hyperprotidique", "AINS")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("irc-a3-ter1", "264-01", "seuils", "Insuffisance rénale terminale", "unique", 1,
    "Maladie rénale chronique : DFG définissant le stade terminal ?",
    ["< 15 mL/min/1,73 m²"],
    ["Rein", "Débit"],
    "Stade",
    "MRC : DFG < 60 mL/min/1,73 m² ou marqueur d’atteinte rénale (albuminurie, hématurie, troubles tubulaires, anomalies morphologiques ou histologiques) depuis plus de 3 mois. Insuffisance rénale chronique terminale : DFG < 15 (stade 5).",
    KDIGO, saisie=unique("+< 15 mL/min/1,73 m²", "< 30 mL/min/1,73 m²", "< 45 mL/min/1,73 m²", "< 60 mL/min/1,73 m²")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("irc-b3-cv1", "264-18", "complications", "MRC : risque cardiovasculaire", "multiple", 2,
    "Maladie rénale chronique : facteurs du risque cardiovasculaire ?",
    ["Calcifications vasculaires", "Hypertrophie ventriculaire gauche", "Athérosclérose accélérée"],
    ["Rein", "Cœur"],
    "Risque",
    "Complications cardiovasculaires de la MRC : HVG (atteinte la plus fréquente), athérosclérose accélérée, calcifications vasculaires et valvulaires (troubles phosphocalciques), insuffisance cardiaque, troubles du rythme (hyperkaliémie) ; première cause de décès des patients atteints de MRC.",
    KDIGO, saisie=multiple("+Calcifications vasculaires", "+Hypertrophie ventriculaire gauche", "+Athérosclérose accélérée", "Cardiomyopathie hypertrophique familiale", "Hypotension chronique")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("irc-c3-hb1", "264-06", "seuils", "Anémie de l’IRC : normalisation", "vrai_faux", 2,
    "Anémie de l’IRC sous EPO : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "EPO"],
    "Cible",
    "Anémie de l’IRC : normocytaire arégénérative (défaut d’EPO) ; corriger d’abord une carence martiale ; EPO si Hb < 10 g/dL, cible 10-12 g/dL ; une normalisation complète augmente le risque d’événements cardiovasculaires ; autres manifestations : HTA, prurit, nausées, péricardite urémique, encéphalopathie.",
    KDIGO, saisie=vrai_faux("V Cible 10 à 12 g/dL | Cible 14 à 16 g/dL", "V Corriger d’abord la carence martiale | Corriger la carence après l’EPO", "F Normaliser l’hémoglobine | Ne pas normaliser l’hémoglobine")))
C(Carte("irc-c3-iec1", "264-09", "mecanismes", "IEC et déshydratation", "unique", 3,
    "MRC sous IEC déshydratée : mécanisme de l’insuffisance rénale aiguë ?",
    ["Perte de la vasoconstriction efférente"],
    ["Rein", "Artériole"],
    "Mécanisme",
    "Causes d’aggravation aiguë d’une MRC : déshydratation (réversible après réhydratation), AINS, produits iodés, obstacle, infections, IEC/ARA2 en situation d’hypovolémie : les IEC/ARA2 suppriment la vasoconstriction de l’artériole efférente qui maintient la filtration glomérulaire quand la perfusion rénale baisse.",
    CUEN, saisie=unique("+Perte de la vasoconstriction efférente", "Vasoconstriction de l’artériole afférente", "Nécrose papillaire", "Obstruction tubulaire par cristaux")))
C(Carte("irc-c3-echo1", "264-11", "imagerie", "MRC : échographie", "multiple", 2,
    "MRC parenchymateuse évoluée : aspect échographique ?",
    ["Petits reins", "Hyperéchogènes", "Mal différenciés"],
    ["Rein", "Échographie"],
    "Aspect",
    "Arguments pour une MRC parenchymateuse : petits reins hyperéchogènes, mal différenciés à l’échographie ; exceptions avec reins normaux ou gros : diabète, amylose, polykystose, VIH ; biologie : anémie arégénérative, hypocalcémie avec hyperparathyroïdie secondaire, hyperphosphatémie.",
    CUEN, saisie=multiple("+Petits reins", "+Hyperéchogènes", "+Mal différenciés", "Cavités pyélocalicielles dilatées", "Gros reins polykystiques")))
C(Carte("irc-c3-prot1", "264-17", "prises-en-charge", "MRC : restriction protidique", "multiple", 2,
    "Restriction protidique dans la MRC : principes ?",
    ["Suivi diététique", "Réduit l’acidose", "Ralentit la progression"],
    ["Rein", "Nutrition"],
    "Principes",
    "La restriction protidique modérée (0,8 g/kg/j en MRC non dialysée, 0,6-0,8 stade 4-5) ralentit la progression, réduit l’acidose et l’hyperphosphatémie ; sans descendre sous 0,6 g/kg/j sauf encadrement, car risque de dénutrition ; nécessite un suivi diététique ; en dialyse, le catabolisme imposent d’augmenter les apports à 1-1,2 g/kg/j.",
    KDIGO, saisie=multiple("+Suivi diététique", "+Réduit l’acidose", "+Ralentit la progression", "Moins de 0,3 g/kg/j", "Régime hyperprotidique")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("irc-d3-pca1", "264-19", "biologie", "MRC : troubles phosphocalciques", "multiple", 2,
    "MRC avancée : anomalies phosphocalciques ?",
    ["Hyperphosphatémie", "PTH élevée", "Calcitriol abaissé"],
    ["Rein", "Os"],
    "Anomalies",
    "Troubles du métabolisme phosphocalcique de la MRC : hausse précoce du FGF23, baisse du calcitriol, hypocalcémie, hyperphosphatémie (stades avancés), hyperparathyroïdie secondaire (PTH augmentée), ostéodystrophie rénale, calcifications vasculaires ; traitement : apports calciques et vitamine D native, chélateurs du phosphore, analogues actifs de la vitamine D, calcimimétiques.",
    KDIGO, saisie=multiple("+Hyperphosphatémie", "+PTH élevée", "+Calcitriol abaissé", "FGF23 effondré", "Hypophosphatémie")))
C(Carte("irc-d3-stad1", "264-07", "maladies", "MRC : définition", "truefalse", 2,
    "Définition de la maladie rénale chronique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Stades"],
    "Définition",
    "Maladie rénale chronique : DFG < 60 mL/min/1,73 m² et/ou marqueur d’atteinte rénale (albuminurie, hématurie, anomalie morphologique ou histologique) persistant plus de 3 mois ; stades G1 (≥ 90 avec marqueur), G2 (60-89 avec marqueur), G3a (45-59), G3b (30-44), G4 (15-29), G5 (< 15, insuffisance rénale terminale).",
    KDIGO, saisie=vrai_faux("V Anomalie durable plus de 3 mois | Anomalie durable plus de 3 semaines", "V Stade G4 : DFG 15-29 | Stade G4 : DFG 30-44", "F DFG à 95 suffit sans marqueur | DFG à 95 exige un marqueur rénal")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("irc-f3-prog1", "264-14", "prises-en-charge", "MRC : néphrotoxiques", "multiple", 2,
    "Maladie rénale chronique : médicaments à éviter ?",
    ["AINS", "Aminosides", "Produits de contraste non indispensables"],
    ["Rein", "Médicament"],
    "Néphrotoxiques",
    "Facteurs de progression de la MRC : HTA, protéinurie (albuminurie : facteur le plus prédictif), diabète, tabac, excès de protéines et de sel, épisodes d’IRA, néphrotoxiques ; néphroprotection : IEC/ARA2, iSGLT2, objectif tensionnel, restriction sodée, éviter AINS, produits de contraste non nécessaires, aminosides, adapter les posologies au DFG.",
    KDIGO, saisie=multiple("+AINS", "+Aminosides", "+Produits de contraste non indispensables", "Paracétamol à dose adaptée", "Insuline")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("irc-g3-agg1", "264-09", "medicaments", "MRC : médicaments à adapter", "multiple", 2,
    "Maladie rénale chronique : médicaments à éviter ou adapter ?",
    ["AINS", "Metformine selon le DFG", "Produits de contraste iodés"],
    ["Rein", "Médicaments"],
    "Adaptation",
    "MRC : causes d’aggravation : déshydratation, AINS, produits de contraste iodés, IEC/ARA2 en situation de déshydratation, obstacle, infection, HTA non contrôlée ; adapter les doses à la fonction rénale (metformine, AOD, antibiotiques), éviter les néphrotoxiques ; vaccinations ; préserver le capital veineux.",
    KDIGO, saisie=multiple("+AINS", "+Metformine selon le DFG", "+Produits de contraste iodés", "Paracétamol à dose usuelle", "Amlodipine")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("irc-h3-ret1", "264-06", "complications", "IRC : retentissement clinique", "multiple", 2,
    "Insuffisance rénale chronique évoluée : retentissement clinique ?",
    ["Péricardite urémique", "Polynévrite", "Dénutrition"],
    ["Rein", "Urémie"],
    "Retentissement",
    "IRC : retentissement : HTA, surcharge, anémie normocytaire arégénérative (défaut d’érythropoïétine), troubles phosphocalciques, dénutrition, acidose ; stade terminal : péricardite urémique, polynévrite, encéphalopathie, prurit ; pour l’anémie, une normalisation complète de l’hémoglobine augmente le risque d’événements cardiovasculaires.",
    CUEN, saisie=multiple("+Péricardite urémique", "+Polynévrite", "+Dénutrition", "Polyglobulie", "Hypertrichose")))
C(Carte("irc-h3-cv1", "264-18", "complications", "IRC : complications cardiovasculaires", "truefalse", 2,
    "Complications cardiovasculaires de l’IRC : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Cœur"],
    "Cardiovasculaire",
    "Les complications cardiovasculaires sont la première cause de décès des patients atteints de MRC : athérome, HTA, insuffisance cardiaque par surcharge, calcifications vasculaires, troubles du rythme (hyperkaliémie).",
    KDIGO, saisie=vrai_faux("V Première cause de décès en MRC | Deuxième cause de décès en MRC", "V Insuffisance cardiaque par surcharge | Insuffisance cardiaque par déshydratation", "F Hypokaliémie trouble rythmique principal | Hyperkaliémie trouble rythmique principal")))
C(Carte("irc-h3-tub1", "264-10", "maladies", "MRC : origine tubulo-interstitielle", "match", 3,
    "Associer chaque profil de MRC à son orientation",
    ["Appariement"],
    ["Rein", "Urines"],
    "Orientation",
    "Néphropathie tubulo-interstitielle (dont obstructive) : protéinurie < 1 g/j de bas poids moléculaire, leucocyturie, acidose précoce ; glomérulaire : protéinurie > 1 g/j à albumine, hématurie ; vasculaire : HTA, protéinurie faible.",
    KDIGO, saisie=appariement(("Tubulo-interstitielle", "Acidose précoce, leucocyturie"), ("Glomérulaire", "Protéinurie > 1 g/j à albumine"), ("Vasculaire", "HTA avec protéinurie faible"))))
C(Carte("irc-h3-mrc1", "264-01", "maladies", "MRC : critères", "multiple", 2,
    "Maladie rénale chronique : critères de définition ?",
    ["Durée > 3 mois", "Hématurie d’origine rénale", "Anomalie histologique"],
    ["Rein", "Chronique"],
    "Critères",
    "Maladie rénale chronique : DFG < 60 mL/min/1,73 m² et/ou marqueur d’atteinte rénale (albuminurie, hématurie d’origine rénale, troubles tubulaires, anomalie histologique ou morphologique) persistant plus de 3 mois ; insuffisance rénale chronique terminale = stade 5 (DFG < 15).",
    KDIGO, saisie=multiple("+Durée > 3 mois", "+Hématurie d’origine rénale", "+Anomalie histologique", "Créatinine élevée sur un dosage", "Durée inférieure à 1 mois")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("irc-i3-acid1", "264-21", "complications", "Acidose métabolique chronique : conséquences", "multiple", 3,
    "Bicarbonates bas chez un insuffisant rénal : effets à long terme ?",
    ["Fonte musculaire", "Ostéopathie", "Hyperkaliémie"],
    ["Rein", "Acidose"],
    "Acidose",
    "L’acidose chronique favorise le catabolisme protéique (fonte musculaire), la mobilisation du tampon osseux (ostéopathie), la résistance à l’insuline, l’hyperkaliémie et la progression de l’IRC.",
    KDIGO, saisie=multiple("+Fonte musculaire", "+Ostéopathie", "+Hyperkaliémie", "Polyglobulie", "Hypertension intracrânienne")))
C(Carte("irc-i3-prot1", "264-17", "prises-en-charge", "IRC : apports protidiques", "truefalse", 3,
    "Restriction protidique dans l’IRC : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Protéines"],
    "Protéines",
    "Restriction protidique modérée dans l’IRC : 0,8 g/kg/j au stade 3, 0,6-0,8 stade 4-5, sans descendre sous 0,6 g/kg/j sauf encadrement (dénutrition) ; elle limite l’acidose, l’hyperphosphatémie et la progression ; en dialyse, les pertes et le catabolisme imposent d’augmenter les apports à 1-1,2 g/kg/j.",
    KDIGO, saisie=vrai_faux("V Dialyse : apports à 1-1,2 g/kg/j | Dialyse : apports à 0,4 g/kg/j", "V Stade 4-5 : 0,6-0,8 g/kg/j | Stade 4-5 : 1,5 g/kg/j", "F Restriction sévère sous 0,4 g/kg/j en règle | Pas sous 0,6 g/kg/j sans encadrement")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("irc-m3-agg1", "264-09", "etiologies", "MRC : causes d’aggravation", "truefalse", 2,
    "Causes d’aggravation d’une maladie rénale chronique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Aggravation"],
    "Aggravation",
    "Causes d’aggravation : déshydratation (diarrhée, vomissements, diurétiques), IEC/ARA2 en situation d’hypovolémie (ils suppriment la vasoconstriction de l’artériole efférente qui maintient la filtration glomérulaire : insuffisance rénale fonctionnelle réversible après réhydratation ; on les suspend temporairement), AINS, produits de contraste iodés, néphrotoxiques, obstacle, HTA non contrôlée, infection ; préserver le capital veineux (pas de ponction au bras non dominant).",
    KDIGO, saisie=vrai_faux("V IEC suspendus pendant une déshydratation | IEC augmentés pendant une déshydratation", "V Artériole efférente | Artériole afférente", "F Insuffisance fonctionnelle irréversible | Insuffisance fonctionnelle réversible après réhydratation")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("irc-n3-aci1", "264-21", "complications", "IRC : acidose métabolique", "multiple", 2,
    "Acidose métabolique de l’IRC : conséquences ?",
    ["Fonte musculaire", "Déminéralisation osseuse", "Résistance à l’insuline", "Progression de l’IRC"],
    ["Rein", "Bicarbonates"],
    "Conséquences",
    "L’acidose chronique de l’IRC favorise catabolisme protéique (dénutrition, fonte musculaire), la mobilisation du tampon osseux (déminéralisation), la résistance à l’insuline, l’hyperkaliémie et la progression de l’IRC ; corriger par bicarbonate de sodium si bicarbonates < 22 mmol/L.",
    KDIGO, saisie=multiple("+Fonte musculaire", "+Déminéralisation osseuse", "+Résistance à l’insuline", "+Progression de l’IRC", "Hypokaliémie", "Hypercalcémie")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("irc-s3-pro1", "264-14", "etiologies", "MRC : facteurs modifiables", "multiple", 2,
    "Maladie rénale chronique : facteurs de progression modifiables ?",
    ["HTA non contrôlée", "Protéinurie", "Apports sodés excessifs"],
    ["Rein", "Progression"],
    "Facteurs",
    "Facteurs de progression de la MRC : protéinurie (le plus prédictif), HTA non contrôlée, apports sodés et protidiques excessifs, tabagisme, diabète déséquilibré ; leur contrôle est l’objectif de la néphroprotection (bloqueur du SRA, iSGLT2 en complément) ; âge et sexe masculin sont des facteurs non modifiables.",
    KDIGO, saisie=multiple("+HTA non contrôlée", "+Protéinurie", "+Apports sodés excessifs", "Âge avancé", "Sexe masculin")))
C(Carte("irc-s3-np1", "264-15", "medicaments", "Néphroprotection : associations", "truefalse", 2,
    "Néphroprotection : associations médicamenteuses, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Médicaments"],
    "Associations",
    "Néphroprotection : bloqueur du système rénine-angiotensine à dose maximale tolérée, iSGLT2 associé, finérénone chez le diabétique albuminurique ; pas de double blocage IEC + ARA2 ; apports protidiques modérés (0,8 g/kg/j), sel < 6 g/j, arrêt du tabac.",
    KDIGO, saisie=vrai_faux("V Finérénone possible chez le diabétique albuminurique | Finérénone contre-indiquée chez le diabétique", "V Double blocage IEC + ARA2 proscrit | Double blocage IEC + ARA2 recommandé", "V iSGLT2 associé au bloqueur du SRA | iSGLT2 remplace le bloqueur du SRA")))
C(Carte("irc-s3-ven1", "264-09", "prises-en-charge", "MRC : capital veineux", "unique", 2,
    "Maladie rénale chronique : bras à épargner des ponctions veineuses ?",
    ["Bras non dominant"],
    ["Rein", "Veines"],
    "Bras",
    "Causes d’aggravation de la MRC : déshydratation (les IEC/ARA2 suppriment la vasoconstriction de l’artériole efférente qui maintient la filtration), néphrotoxiques (AINS, produits iodés), obstacle, HTA ; préserver le capital veineux en vue d’une fistule : pas de ponction au bras non dominant.",
    HAS, saisie=unique("+Bras non dominant", "Bras dominant uniquement", "Aucun, ponctions indifférentes", "Les deux bras en alternance")))
C(Carte("irc-s3-pca1", "264-11", "biologie", "MRC : anomalies phosphocalciques", "multiple", 2,
    "Arguments biologiques phosphocalciques en faveur d’une maladie rénale chronique ?",
    ["Hypocalcémie", "Hyperparathyroïdie secondaire", "Hyperphosphatémie"],
    ["Rein", "Biologie"],
    "Arguments",
    "Arguments pour une MRC parenchymateuse : antécédents, créatinine ancienne élevée, petits reins à l’échographie, anémie normochrome normocytaire arégénérative, hypocalcémie avec hyperparathyroïdie secondaire, hyperphosphatémie ; exceptions avec reins normaux ou gros : diabète, amylose, polykystose.",
    KDIGO, saisie=multiple("+Hypocalcémie", "+Hyperparathyroïdie secondaire", "+Hyperphosphatémie", "Hypercalcémie", "Hypophosphatémie")))

# --- surapprentissage 2026-12 (S3) ---
C(Carte("irc-ov3-sglt1", "264-14", "medicaments", "MRC albuminurique : ajouter un iSGLT2", "unique", 6,
    "MRC, albuminurie persistante sous {ramipril|losartan} à dose maximale : ajout ?",
    ["iSGLT2"],
    ["Néphroprotection", "Diabétique ou non"],
    "Ralentir le déclin du DFG",
    "MRC albuminurique : IEC ou ARA2 à dose maximale tolérée + inhibiteur de SGLT2 (dapagliflozine, empagliflozine), diabétique ou non, si DFG ≥ 20 ; ± finérénone chez le diabétique ; double blocage IEC + ARA2 proscrit (hyperkaliémie, IRA) ; la spironolactone n’est pas recommandée pour la néphroprotection (hyperkaliémie) ; restriction sodée, arrêt du tabac.",
    KDIGO, saisie=unique("+iSGLT2", "ARA2 en association", "Spironolactone", "Inhibiteur calcique")))
C(Carte("irc-ov3-iec1", "264-15", "medicaments", "HTA de la MRC albuminurique : IEC ou ARA2", "unique", 7,
    "MRC albuminurique, PA {140-160}/{85-95} : antihypertenseur de 1re intention ?",
    ["IEC ou ARA2"],
    ["Effet antiprotéinurique", "Cible < 130/80"],
    "Blocage du système rénine-angiotensine",
    "HTA de la MRC albuminurique : IEC ou ARA2 (blocage du système rénine-angiotensine, effet antiprotéinurique) jusqu’à la dose maximale tolérée, cible PA < 130/80 mmHg ; surveiller créatinine et kaliémie (hausse de créatinine ≤ 30 % acceptable) ; inhibiteur calcique ou diurétique en 2e intention.",
    KDIGO, saisie=unique("+IEC ou ARA2", "Inhibiteur calcique", "Bêtabloquant", "Diurétique thiazidique")))
C(Carte("irc-ov3-epo1", "264-06", "mecanismes", "Anémie de la MRC : défaut d’EPO", "unique", 6,
    "MRC stade {4|5}, anémie normocytaire arégénérative, bilan martial normal : mécanisme ?",
    ["Défaut d’EPO"],
    ["Production rénale insuffisante", "Hormone du cortex rénal"],
    "Érythropoïèse non stimulée",
    "Anémie de la MRC (surtout DFG < 30) : normocytaire, normochrome, arégénérative, par défaut de production d’érythropoïétine (EPO) ; corriger d’abord une carence martiale, puis agent stimulant l’érythropoïèse si Hb < 10 g/dL, cible 10-12 g/dL (pas au-delà : risque cardiovasculaire).",
    CUEN, saisie=unique("+Défaut d’EPO", "Carence martiale", "Hémolyse", "Carence en folates")))
C(Carte("irc-ov3-ram1", "264-09", "prises-en-charge", "MRC sous IEC et déshydratation", "unique", 6,
    "MRC sous ramipril, {canicule|gastroentérite}, oligurie : conduite pour le ramipril ?",
    ["Suspension temporaire"],
    ["Hypovolémie", "Reprise après réhydratation"],
    "Risque d’insuffisance rénale aiguë",
    "MRC sous IEC ou ARA2, diurétique ou metformine : suspendre temporairement ces traitements en cas de déshydratation (gastro-entérite, canicule, fièvre), car ils aggravent l’IRA fonctionnelle et l’hyperkaliémie ; réhydratation, contrôle de la créatinine, reprise après récupération ; pas d’arrêt définitif.",
    HAS, saisie=unique("+Suspension temporaire", "Poursuivre", "Arrêt définitif", "Remplacer par un ARA2")))
C(Carte("irc-ov3-obs1", "264-10", "etiologies", "Aggravation d’une MRC : obstacle", "unique", 5,
    "MRC aggravée, dysurie, résidu post-mictionnel {300-600} mL : cause ?",
    ["Obstacle urinaire"],
    ["Rétention chronique", "Échographie rénale et vésicale"],
    "Hypertrophie prostatique",
    "Aggravation d’une MRC chez l’homme âgé dysurique : chercher un obstacle (hypertrophie ou cancer de prostate) → échographie rénale et vésicale (résidu post-mictionnel, dilatation des cavités), sondage si rétention ; autres causes d’aggravation : déshydratation, AINS, iode, IEC en hypovolémie, poussée de la néphropathie.",
    CUEN, saisie=unique("+Obstacle urinaire", "Néphroangiosclérose", "Néphropathie diabétique", "Déshydratation extracellulaire")))
C(Carte("irc-ov3-pkd1", "264-11", "maladies", "Gros reins kystiques familiaux", "unique", 7,
    "MRC, gros reins bosselés, {père dialysé|mère dialysée} : cause ?",
    ["Polykystose rénale"],
    ["Transmission autosomique dominante", "Kystes hépatiques"],
    "Néphropathie héréditaire",
    "Polykystose rénale autosomique dominante (PKD1, PKD2) : gros reins bosselés multikystiques, antécédents familiaux, HTA, hématurie, kystes hépatiques, anévrismes intracrâniens ; MRC à reins de taille normale ou augmentée : polykystose, diabète, amylose, VIH ; la néphroangiosclérose donne de petits reins.",
    CUEN, saisie=unique("+Polykystose rénale", "Néphroangiosclérose", "Amylose rénale", "Néphropathie à IgA")))
C(Carte("irc-ov3-mor1", "264-01", "maladies", "MRC à DFG normal : anomalie morphologique", "unique", 6,
    "Polykystose rénale, DFG {90-110}, depuis {2-6} ans : MRC ?",
    ["Oui"],
    ["Anomalie morphologique", "Plus de 3 mois"],
    "Marqueur d’atteinte rénale",
    "MRC (KDIGO) : DFG < 60 mL/min/1,73 m² ou marqueur d’atteinte rénale (albuminurie, hématurie d’origine rénale, anomalie morphologique ou histologique, anomalie tubulaire) persistant plus de 3 mois ; une polykystose à DFG normal est donc une MRC (stade G1).",
    KDIGO, saisie=unique("+Oui", "Non", "Oui, seulement si hypertension", "Non, sans albuminurie")))
C(Carte("irc-ov3-rac1", "264-03", "biologie", "Diabétique : dépister l’albuminurie", "unique", 5,
    "Diabète de type 2, dépistage de néphropathie : examen urinaire ?",
    ["Rapport albuminurie sur créatininurie"],
    ["Échantillon d’urine", "Chaque année"],
    "Marqueur précoce",
    "Dépistage annuel de la néphropathie diabétique (et de la MRC chez l’hypertendu) : rapport albuminurie/créatininurie sur un échantillon d’urine (A2 = 3-30 mg/mmol, A3 > 30 mg/mmol) avec créatinine et DFG ; la bandelette urinaire ne détecte pas l’albuminurie modérée ; la protéinurie des 24 h est moins pratique.",
    HAS, saisie=unique("+Rapport albuminurie sur créatininurie", "Bandelette urinaire", "Protéinurie des 24 heures", "ECBU")))
C(Carte("irc-ov3-vhb1", "264-13", "prises-en-charge", "Avant la dialyse : vaccin hépatite B", "unique", 6,
    "MRC stade 4, préparation à la dialyse : mesure préventive ?",
    ["Vacciner contre l’hépatite B"],
    ["Réponse vaccinale diminuée", "Risque en hémodialyse"],
    "Prévention infectieuse",
    "Stade 4 : préparer la suppléance : information, vaccination contre l’hépatite B (réponse moindre, contrôle des anticorps), préservation du capital veineux du bras non dominant (pas de ponction ni de cathéter), fistule artérioveineuse vers un DFG de 15-20, bilan prégreffe ; restriction protéique modérée.",
    REIN, saisie=unique("+Vacciner contre l’hépatite B", "Fistule dès le stade 3a", "Prélèvements au bras non dominant", "Régime hyperprotidique")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-264-01", "264-02", "seuils", "Insuffisance rénale chronique", "unique", 5,
    "MRC : déclin annuel du DFG considéré comme rapide ?",
    ["≥ 5 mL/min/1,73 m²"],
    ["Avis néphrologique", "Progression"],
    "Seuil",
    "Déclin physiologique ≈ 1 mL/min par an après 40 ans ; rapide si ≥ 5.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+≥ 5 mL/min/1,73 m²", "≥ 1 mL/min/1,73 m²", "≥ 0,5 mL/min/1,73 m²", "≥ 30 mL/min/1,73 m²")))
C(Carte("v70-264-02", "264-10", "signes", "Insuffisance rénale chronique", "unique", 5,
    "MRC obstructive : quel phénomène vésical fait croire à une bonne diurèse ?",
    ["Miction par regorgement"],
    ["Globe chronique", "Diurèse trompeuse"],
    "Sémiologie",
    "Rétention chronique : le trop-plein s’écoule, la diurèse est conservée ou augmentée.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Miction par regorgement", "Pollakiurie nocturne isolée", "Incontinence d’effort", "Énurésie primaire")))
C(Carte("v70-264-03", "264-10", "etiologies", "Insuffisance rénale chronique", "unique", 5,
    "MRC obstructive de la femme : quelle cause gynécologique chercher ?",
    ["Cancer du col"],
    ["Envahissement des uretères", "Hydronéphrose bilatérale"],
    "Étiologie",
    "Le cancer du col envahit les paramètres et enserre les uretères.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Cancer du col", "Fibrome sous-séreux", "Kyste fonctionnel", "Bartholinite")))
C(Carte("v70-264-04", "264-15", "medicaments", "Néphroprotection", "unique", 5,
    "MRC : classe à arrêter temporairement en cas de déshydratation ?",
    ["IEC ou ARA2"],
    ["Fièvre, vomissements", "Jours de maladie"],
    "Traitement",
    "Diarrhée, fièvre : suspendre bloqueurs du SRAA, SGLT2, metformine et diurétiques.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+IEC ou ARA2", "Statines et fibrates", "Chélateurs du phosphore", "Vitamine D")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-264-05", "264-10", "prises-en-charge", "MRC obstructive", "unique", 5,
    "Obstacle bas avec insuffisance rénale : quel geste en urgence ?",
    ["Sonde vésicale"],
    ["Globe", "Dilatation bilatérale"],
    "Prise en charge",
    "Surveiller ensuite le syndrome de levée d’obstacle.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Sonde vésicale", "Dialyse d’emblée", "Néphrectomie", "Diurétiques")))
C(Carte("v70-264-06", "264-10", "complications", "Levée d’obstacle", "unique", 6,
    "Après levée d’un obstacle urinaire bilatéral : quel risque immédiat ?",
    ["Polyurie massive"],
    ["Compensation hydrosodée", "Surveillance horaire"],
    "Complication",
    "Compenser partiellement la diurèse puis réduire.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Polyurie massive", "Anurie définitive", "Hypertension maligne", "Hyperkaliémie croissante")))
C(Carte("v70-264-07", "264-19", "medicaments", "Troubles phosphocalciques", "unique", 6,
    "MRC, phosphatémie haute malgré le régime : quel médicament ?",
    ["Sévélamer"],
    ["Pris pendant les repas", "Agit dans l’intestin"],
    "Traitement",
    "Chélateur du phosphore, comme le carbonate de calcium et le lanthane.",
    ("KDIGO 2017 · Troubles minéraux et osseux de la MRC", "https://doi.org/10.1016/j.kisu.2017.04.001"), saisie=unique("+Sévélamer", "Allopurinol", "Furosémide", "Spironolactone")))
C(Carte("v70-264-08", "264-19", "complications", "Troubles phosphocalciques", "unique", 7,
    "IRC : quel traitement baisse directement la PTH par le récepteur du calcium ?",
    ["Cinacalcet"],
    ["Calcimimétique", "Dialyse"],
    "Complication",
    "Hypocalcémie et nausées en sont les effets indésirables.",
    ("KDIGO 2017 · Troubles minéraux et osseux de la MRC", "https://doi.org/10.1016/j.kisu.2017.04.001"), saisie=unique("+Cinacalcet", "Dénosumab", "Alendronate", "Lanthane")))
C(Carte("v70-264-09", "264-22", "prises-en-charge", "Dialyse", "unique", 5,
    "Hémodialyse : quel rythme standard en centre ?",
    ["3 fois 4 heures par semaine"],
    ["Séances", "Fistule"],
    "Durée",
    "La dialyse péritonéale se fait tous les jours à domicile.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+3 fois 4 heures par semaine", "7 fois 8 heures par semaine", "Tous les jours 12 heures", "1 heure par semaine")))
C(Carte("v70-264-10", "264-22", "complications", "Dialyse", "unique", 6,
    "Poche de drainage trouble chez un dialysé à domicile : quelle infection ?",
    ["Péritonite"],
    ["> 100 leucocytes/mm³", "Antibiotiques intrapéritonéaux"],
    "Complication",
    "Staphylocoque le plus souvent ; prélever avant de traiter.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Péritonite", "Appendicite", "Colite", "Endocardite")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-264-11", "264-02", "scores", "Maladie rénale chronique", "unique", 8,
    "MRC : quelle équation prédit la suppléance à 5 ans ?",
    ["KFRE"],
    ["Âge, sexe, DFG, albuminurie", "Score de risque"],
    "Évaluation",
    "Risque > 3 à 5 % : avis du néphrologue.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+KFRE", "FINDRISC", "CHA2DS2-VA", "MELD")))
C(Carte("v70-264-12", "264-03", "biologie", "Protéinurie", "unique", 6,
    "Albuminurie élevée la veille : quel événement a pu la fausser ?",
    ["Effort intense"],
    ["Fièvre aussi", "À recontrôler"],
    "Biologie",
    "Deux résultats positifs sur trois sont requis.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+Effort intense", "Repas végétarien", "Sieste", "Lecture prolongée")))
C(Carte("v70-264-13", "264-06", "signes", "Maladie rénale chronique", "unique", 6,
    "IRC avancée : quelle plainte cutanée ?",
    ["Prurit"],
    ["Peau sèche", "Phosphore élevé"],
    "Sémiologie",
    "La difélikéfaline peut aider en hémodialyse.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Prurit", "Hyperhidrose", "Alopécie", "Vitiligo")))
C(Carte("v70-264-14", "264-11", "imagerie", "Maladie rénale chronique", "unique", 5,
    "Échographie : quel grand axe normal pour un rein adulte ?",
    ["10 à 12 cm"],
    ["Trois vertèbres environ", "Bipolaire"],
    "Seuil",
    "Moins de 10 cm : atrophie, donc chronicité.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+10 à 12 cm", "5 à 6 cm", "16 à 18 cm", "20 à 22 cm")))
C(Carte("v70-264-15", "264-14", "medicaments", "Maladie rénale chronique", "unique", 7,
    "MRC : quelle cible de bicarbonates ?",
    ["Plus de 22 mmol/L"],
    ["Acidose métabolique", "Gélules de bicarbonate"],
    "Seuil",
    "L’acidose favorise la fonte musculaire et osseuse.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+Plus de 22 mmol/L", "Plus de 35 mmol/L", "Moins de 15 mmol/L", "Plus de 45 mmol/L")))
C(Carte("v70-264-16", "264-15", "medicaments", "Néphroprotection", "unique", 7,
    "Finérénone : quelle surveillance biologique prioritaire ?",
    ["Kaliémie"],
    ["Antagoniste minéralocorticoïde", "Diabète et albuminurie"],
    "Traitement",
    "Contrôle à 4 semaines, arrêt si > 5,5 mmol/L.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+Kaliémie", "Natrémie", "Calcémie", "Bilirubine")))
C(Carte("v70-264-17", "264-15", "medicaments", "Néphroprotection", "unique", 8,
    "iSGLT2 débuté, DFG en baisse de 8 % : que faire ?",
    ["Poursuivre"],
    ["Effet hémodynamique", "Pression glomérulaire réduite"],
    "Traitement",
    "Baisse initiale attendue, puis pente ralentie.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+Poursuivre", "Arrêter", "Remplacer par la metformine", "Faire une biopsie")))
C(Carte("v70-264-18", "264-20", "complications", "Acidose de l’IRC", "unique", 7,
    "Acidose chronique de l’IRC : quel tissu la tamponne et se fragilise ?",
    ["Os"],
    ["Carbonates libérés", "Déminéralisation"],
    "Complication",
    "Le muscle fond aussi, par protéolyse.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Os", "Foie", "Peau", "Rate")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-264-19", "264-11", "biologie", "Maladie rénale chronique", "unique", 7,
    "Insuffisance rénale : quel dosage ancien prouve le mieux la chronicité ?",
    ["Créatininémie de plus de 3 mois"],
    ["Demander au laboratoire de ville", "Comparer le DFG"],
    "Biologie",
    "Anémie et hypocalcémie orientent sans prouver.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Créatininémie de plus de 3 mois", "Kaliémie du jour", "Protéinurie récente", "Glycémie d’il y a un an")))
C(Carte("v70-264-20", "264-18", "complications", "Maladie rénale chronique", "unique", 8,
    "Dialysé : quelle nécrose cutanée douloureuse par calcification des artérioles ?",
    ["Calciphylaxie"],
    ["AVK favorisants", "Cuisses, abdomen"],
    "Complication",
    "Thiosulfate de sodium et arrêt des AVK.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+Calciphylaxie", "Érysipèle", "Pyoderma gangrenosum", "Panniculite lupique")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-264-21", "264-01", "signes", "Maladie rénale chronique", "unique", 7,
    "MRC : quelle taille des reins à l’échographie en faveur de l’ancienneté ?",
    ["Moins de 10 cm"],
    ["Dédifférenciation corticomédullaire", "Exceptions : diabète, amylose"],
    "Seuil",
    "Polykystose : gros reins.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+Moins de 10 cm", "Plus de 13 cm", "12 cm", "15 cm")))
C(Carte("v70-264-22", "264-01", "biologie", "Maladie rénale chronique", "unique", 7,
    "Quelle anomalie biologique oriente vers une MRC plutôt qu’une IRA ?",
    ["Anémie normocytaire"],
    ["Arégénérative", "Hypocalcémie aussi"],
    "Biologie",
    "Petits reins aussi.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+Anémie normocytaire", "Hyperkaliémie", "Acidose", "Créatinine élevée")))
C(Carte("v70-264-23", "264-02", "etiologies", "Maladie rénale chronique", "unique", 7,
    "MRC : à quel stade préparer la suppléance ?",
    ["G4"],
    ["DFG sous 30", "Fistule, greffe préemptive"],
    "Seuil",
    "Information au moins un an avant.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+G4", "G1", "G2", "G3a")))
C(Carte("v70-264-24", "264-03", "biologie", "Protéinurie", "unique", 7,
    "Rapport albuminurie sur créatininurie : quelle urine préférer ?",
    ["Matin"],
    ["Échantillon simple", "Pas de recueil de 24 h"],
    "Biologie",
    "Hors infection et règles.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+Matin", "Après l’effort", "Après un repas", "Fin de soirée")))
C(Carte("v70-264-25", "264-14", "medicaments", "Maladie rénale chronique", "unique", 7,
    "MRC et albuminurie : quelle pression systolique viser selon KDIGO ?",
    ["< 120 mmHg"],
    ["Mesure standardisée", "Si tolérée"],
    "Seuil",
    "HAS : moins de 130/80.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+< 120 mmHg", "< 160 mmHg", "< 150 mmHg", "< 180 mmHg")))
C(Carte("v70-264-26", "264-15", "sante-publique", "Néphroprotection", "unique", 7,
    "Jour de vomissements ou de diarrhée : que faire de l’IEC ?",
    ["Le suspendre"],
    ["Risque d’insuffisance rénale fonctionnelle", "Reprise dès l’hydratation"],
    "Santé publique",
    "Même règle pour iSGLT2, metformine, diurétiques.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+Le suspendre", "Le prendre au coucher", "Le poursuivre", "Le remplacer par un AINS")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-264-27", "264-08", "sante-publique", "Maladie rénale chronique", "unique", 7,
    "MRC : sur quelle durée minimale estimer la pente du DFG ?",
    ["1 an"],
    ["Au moins trois mesures", "Même laboratoire"],
    "Repère",
    "Rapide : > 5 mL/min/an.",
    ("HAS · Guide du parcours de soins maladie rénale chronique de l’adulte", "https://www.has-sante.fr"), saisie=unique("+1 an", "15 jours", "5 ans", "10 ans")))
C(Carte("v70-264-28", "264-12", "signes", "Néphropathies héréditaires", "unique", 7,
    "Maladie de Fabry : quelle douleur commence dans l’enfance ?",
    ["Acroparesthésies"],
    ["Brûlures des mains et pieds", "Aggravées par la chaleur"],
    "Sémiologie",
    "Alpha-galactosidase A.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Acroparesthésies", "Migraine", "Colique néphrétique", "Lombalgie")))
C(Carte("v70-264-29", "264-12", "biologie", "Néphropathies héréditaires", "unique", 7,
    "Néphronophtise de l’enfant : quel signe urinaire précoce ?",
    ["Polyurie"],
    ["Énurésie secondaire", "Soif, retard de croissance"],
    "Biologie",
    "Kystes corticomédullaires.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Polyurie", "Oligurie", "Pyurie", "Protéinurie massive")))
C(Carte("v70-264-30", "264-21", "complications", "Maladie rénale chronique", "unique", 7,
    "MRC : sous quelle bicarbonatémie débuter la correction ?",
    ["< 22 mmol/L"],
    ["Muscle et os préservés", "Ralentit la progression"],
    "Seuil",
    "Contrôle mensuel au début.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+< 22 mmol/L", "< 30 mmol/L", "< 10 mmol/L", "< 5 mmol/L")))
C(Carte("v70-264-31", "264-22", "medicaments", "Dialyse", "unique", 7,
    "Dialyse péritonéale : quel soluté crée l’ultrafiltration ?",
    ["Glucose"],
    ["Gradient osmotique", "Icodextrine la nuit"],
    "Traitement",
    "Prise de poids possible.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Glucose", "Urée", "Bicarbonate seul", "Potassium")))
C(Carte("v70-264-32", "264-22", "signes", "Dialyse", "unique", 7,
    "Fistule artérioveineuse : que perçoit-on à la palpation si elle fonctionne ?",
    ["Frémissement"],
    ["Thrill, souffle continu", "Contrôle quotidien"],
    "Sémiologie",
    "Disparition : appel en urgence.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Frémissement", "Pouls absent", "Crépitation", "Cordon dur")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-264-33", "264-04", "sante-publique", "IRC terminale", "unique", 7,
    "France : combien de patients vivent avec dialyse ou greffe rénale ?",
    ["≈ 95 000"],
    ["45 % greffés environ", "Registre REIN"],
    "Santé publique",
    "≈ 11 000 nouveaux par an.",
    ("Agence de la biomédecine · Rapport REIN", "https://www.agence-biomedecine.fr"), saisie=unique("+≈ 95 000", "≈ 5 000", "≈ 1 million", "≈ 600 000")))
C(Carte("v71-264-01", "264-12", "mecanismes", "Maladie de Fabry", "unique", 8,
    "Maladie de Fabry : quelle enzyme manque ?",
    ["Alpha-galactosidase A"],
    ["Maladie lysosomale", "Liée à l’X"],
    "Enzyme",
    "Le déficit fait s’accumuler des glycolipides dans le rein, le cœur et les nerfs. Une enzymothérapie existe.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Alpha-galactosidase A", "Glucocérébrosidase", "Sphingomyélinase", "Phénylalanine hydroxylase")))
C(Carte("v71-264-02", "264-12", "maladies", "Lithiases familiales", "unique", 7,
    "Lithiases dès l’enfance, cristaux urinaires hexagonaux : quelle maladie ?",
    ["Cystinurie"],
    ["Autosomique récessive", "Calculs récidivants"],
    "Maladie",
    "Le tubule ne réabsorbe pas la cystine, peu soluble. On fait boire beaucoup et on alcalinise les urines.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Cystinurie", "Hyperoxalurie primaire", "Goutte juvénile", "Acidose tubulaire")))
C(Carte("v71-264-03", "264-12", "mecanismes", "Syndrome d’Alport", "unique", 6,
    "Syndrome d’Alport : quelle protéine est anormale ?",
    ["Collagène de type IV"],
    ["Membrane basale", "Rein, oreille, œil"],
    "Protéine",
    "Ce collagène compose les membranes basales du glomérule, de la cochlée et du cristallin.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Collagène de type IV", "Fibrilline", "Néphrine", "Uromoduline")))
C(Carte("v71-264-04", "264-12", "etiologies", "Goutte familiale", "unique", 12,
    "Goutte à 25 ans, père dialysé, protéinurie nulle : quel gène suspecter ?",
    ["UMOD"],
    ["Uromoduline", "Néphropathie tubulo-interstitielle dominante"],
    "Gène",
    "La maladie touche le tubule : urines pauvres, petits reins, hyperuricémie précoce. Elle est autosomique dominante.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+UMOD", "PKD1", "COL4A5", "GLA")))
C(Carte("v71-264-05", "264-20", "seuils", "Acidose de la maladie rénale", "unique", 8,
    "Acidose métabolique de la maladie rénale chronique : à partir de quel DFG ?",
    ["Moins de 30 mL/min"],
    ["Stade 4", "Bicarbonates veineux"],
    "Seuil",
    "Les néphrons restants ne produisent plus assez d’ammonium. On surveille les bicarbonates dès le stade 3B.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Moins de 30 mL/min", "Moins de 90 mL/min", "Moins de 70 mL/min", "Moins de 60 mL/min")))
C(Carte("v71-264-06", "264-20", "prises-en-charge", "Acidose de la maladie rénale", "unique", 9,
    "Acidose de la maladie rénale chronique : quels aliments la réduisent ?",
    ["Fruits et légumes"],
    ["Charge acide", "Kaliémie à surveiller"],
    "Aliments",
    "Ils apportent des bases, alors que les protéines animales apportent des acides. Une hyperkaliémie limite ce conseil.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Fruits et légumes", "Fromages affinés", "Charcuterie", "Œufs")))
C(Carte("v71-264-07", "264-16", "seuils", "Créatinine sous IEC", "unique", 6,
    "Créatinine de 100 à 120 µmol/L sous ramipril : faut-il l’arrêter ?",
    ["Non, hausse sous 30 %"],
    ["Contrôle à une ou deux semaines", "Potassium"],
    "Réponse",
    "Au-delà de 30 %, on arrête et on cherche une sténose des artères rénales ou une hypovolémie.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+Non, hausse sous 30 %", "Oui, toute hausse compte", "Oui, dès 10 %", "Non, aucune limite")))
C(Carte("v71-264-08", "264-12", "signes", "Mains brûlantes", "unique", 7,
    "Quel symptôme des mains et des pieds ouvre la maladie de Fabry chez l’enfant ?",
    ["Acroparesthésies"],
    ["Brûlures à la chaleur ou à l’effort", "Peu de sueur"],
    "Symptôme",
    "On les prend souvent pour des douleurs de croissance. Angiokératomes et opacités cornéennes suivent.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Acroparesthésies", "Œdèmes des doigts", "Hippocratisme", "Arthrite des poignets")))
C(Carte("v71-264-09", "264-12", "biologie", "Enzyme absente", "unique", 8,
    "Quel dosage enzymatique confirme une maladie de Fabry chez l’homme ?",
    ["Alpha-galactosidase A"],
    ["Lysosome", "Liée à l’X"],
    "Enzyme",
    "Chez la femme, l’activité peut être normale : on séquence le gène GLA.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Alpha-galactosidase A", "Glucocérébrosidase", "Alpha-glucosidase acide", "Hexosaminidase A")))
C(Carte("v71-264-10", "264-12", "maladies", "Cristaux à six côtés", "unique", 7,
    "Quelle maladie héréditaire donne des calculs hexagonaux ?",
    ["Cystinurie"],
    ["Autosomique récessive", "Boire et alcaliniser"],
    "Maladie",
    "La cystine cristallise en urines acides. On vise plus de 3 litres d’urine par jour.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Cystinurie", "Hyperoxalurie primaire", "Goutte", "Acidose tubulaire")))
C(Carte("v71-264-11", "264-12", "mecanismes", "Membrane basale", "unique", 7,
    "Dans le syndrome d’Alport, quel constituant de la membrane glomérulaire est défectueux ?",
    ["Collagène IV"],
    ["Rein, oreille, œil", "Hématurie"],
    "Constituant",
    "Il est présent aussi dans la cochlée et le cristallin, d’où la surdité et le lenticône.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Collagène IV", "Collagène I", "Fibrilline", "Laminine")))
C(Carte("v71-264-12", "264-12", "mecanismes", "Gène de la goutte", "unique", 10,
    "Quel gène relie goutte précoce et insuffisance rénale familiale ?",
    ["UMOD"],
    ["Uromoduline", "Transmission dominante"],
    "Gène",
    "C’est une maladie tubulo-interstitielle : peu ou pas de protéinurie.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+UMOD", "PKD1", "COL4A5", "HNF4A")))
C(Carte("v71-264-13", "264-16", "medicaments", "Créatinine et sartan", "unique", 4,
    "Sous IEC, jusqu’à quelle hausse de créatinine continue-t-on ?",
    ["30 %"],
    ["Contrôle à une ou deux semaines", "Potassium aussi"],
    "Hausse",
    "Au-delà, on arrête et l’on cherche une sténose des artères rénales.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+30 %", "5 %", "100 %", "200 %")))
C(Carte("v71-264-14", "264-16", "medicaments", "Hausse banale", "unique", 4,
    "Créatinine de 90 à 105 deux semaines après un sartan : arrête-t-on ?",
    ["Non, hausse sous 30 %"],
    ["Effet sur la pression du glomérule", "Contrôle"],
    "Réponse",
    "Cette petite baisse du DFG annonce même une meilleure protection.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+Non, hausse sous 30 %", "Oui, tout de suite", "Oui, pour un mois", "Oui, avec diurétique")))
C(Carte("v71-264-15", "264-20", "mecanismes", "Ammoniac du rein", "unique", 7,
    "Quelle substance le rein malade n’excrète-t-il plus assez pour éliminer les acides ?",
    ["Ammonium"],
    ["Fabriqué par le tubule", "Bicarbonates bas"],
    "Substance",
    "Moins de néphrons : moins d’ammoniogenèse.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Ammonium", "Glucose", "Calcium", "Urate")))
C(Carte("v71-264-16", "264-20", "complications", "Muscle et acides", "unique", 7,
    "Quel effet a l’acidose chronique du rein sur les muscles ?",
    ["Fonte protéique"],
    ["Os aussi touché", "Dénutrition"],
    "Effet",
    "Corriger les bicarbonates ralentit aussi la perte de fonction rénale.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Fonte protéique", "Crampes de chaleur", "Hypertrophie", "Paralysie flasque")))
C(Carte("v71-264-17", "264-20", "biologie", "Trou anionique du rein", "unique", 8,
    "Quel trou anionique a l’acidose d’une insuffisance rénale terminale ?",
    ["Augmenté"],
    ["Sulfates, phosphates retenus", "Stade précoce différent"],
    "Valeur",
    "Au début, l’acidose est souvent hyperchlorémique.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Augmenté", "Normal", "Négatif", "Nul")))
C(Carte("v71-264-18", "264-12", "signes", "Rein qui dilue", "unique", 4,
    "Quel signe trahit un défaut de concentration des urines ?",
    ["Polyurie"],
    ["Soif", "Réveils nocturnes"],
    "Signe",
    "Énurésie secondaire et retard de croissance orientent vers le rein chez l’enfant.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Polyurie", "Hématurie", "Leucocyturie", "Dysurie")))
C(Carte("v71-264-19", "264-20", "seuils", "Quand les bicarbonates chutent", "unique", 3,
    "Bicarbonates bas d’origine rénale : quel DFG habituel ?",
    ["Moins de 30 mL/min"],
    ["Ammoniogenèse réduite", "Stade 4"],
    "DFG",
    "Un traitement alcalin est proposé sous 22 mmol/L.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Moins de 30 mL/min", "Entre 60 et 90 mL/min", "Plus de 90 mL/min", "Entre 45 et 60 mL/min")))
C(Carte("v71-264-20", "264-20", "prises-en-charge", "Des bases dans l’assiette", "unique", 4,
    "Quelle alimentation apporte des bases au patient insuffisant rénal ?",
    ["Fruits et légumes"],
    ["Kaliémie à surveiller", "Charge acide moindre"],
    "Aliments",
    "Les protéines animales augmentent au contraire la charge acide.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Fruits et légumes", "Viandes et fromages", "Œufs et poissons", "Céréales raffinées et charcuterie")))
C(Carte("v71-264-21", "264-20", "complications", "La masse maigre s’en va", "unique", 4,
    "Bicarbonates durablement bas : quelle conséquence nutritionnelle ?",
    ["Fonte protéique"],
    ["Muscles", "Résistance à l’insuline"],
    "Conséquence",
    "La correction de l’acidose préserve la masse musculaire.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Fonte protéique", "Prise de masse grasse", "Carence en fer", "Hypertrophie musculaire paradoxale")))
C(Carte("v71-264-22", "264-20", "biologie", "Sulfates et phosphates retenus", "unique", 4,
    "Sulfates et phosphates retenus : que devient le trou anionique ?",
    ["Augmenté"],
    ["DFG < 15 mL/min", "Anions non dosés"],
    "Trou anionique",
    "Au stade 3, il est souvent encore normal.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Augmenté", "Normal", "Abaissé", "Négatif, par excès de chlore")))
C(Carte("v71-264-23", "264-03", "etiologies", "Le marathon de dimanche", "unique", 2,
    "Albumine urinaire positive un lundi chez un coureur : quel facteur l’explique ?",
    ["Effort intense"],
    ["Fièvre aussi", "Contrôle à distance"],
    "Facteur",
    "La fièvre et l’infection urinaire la faussent également.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+Effort intense", "Repas riche en fruits", "Prise de paracétamol", "Nuit courte")))
C(Carte("v71-264-24", "264-03", "prises-en-charge", "Le premier flacon du jour", "unique", 2,
    "RAC sur échantillon : à quel moment de la journée recueillir ?",
    ["Matin"],
    ["Première miction", "Protéinurie orthostatique"],
    "Moment",
    "Elle évite la protéinurie due à la station debout.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+Matin", "Après le sport", "Soirée", "Après le déjeuner")))
C(Carte("v71-264-25", "264-11", "seuils", "La taille d’un rein", "unique", 1,
    "Échographie rénale d’un adulte sain : quelle longueur lire sur le compte rendu ?",
    ["10 à 12 cm"],
    ["Moins de 9 cm si atrophie", "Reins gros du diabète"],
    "Longueur",
    "Un petit rein parle en faveur d’une maladie ancienne.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+10 à 12 cm", "5 à 7 cm", "15 à 18 cm", "20 à 22 cm")))
C(Carte("v71-264-26", "264-11", "biologie", "Fouiller le vieux dossier", "unique", 1,
    "Aigu ou chronique : quel résultat retrouver dans les archives du laboratoire ?",
    ["Créatininémie de plus de 3 mois"],
    ["Antériorité", "Médecin traitant"],
    "Résultat",
    "Un appel au laboratoire évite parfois une biopsie.",
    ("Collège universitaire des enseignants de néphrologie · Référentiel", "https://cuen.fr"), saisie=unique("+Créatininémie de plus de 3 mois", "Cholestérol de l’an dernier", "Groupe sanguin", "Glycémie de la veille")))
C(Carte("v71-264-27", "264-15", "biologie", "ARA2 plus spironolactone", "unique", 1,
    "MRC sous ARA2 et spironolactone : quel dosage surveiller surtout ?",
    ["Kaliémie"],
    ["Risque de trouble du rythme", "Une semaine après chaque changement"],
    "Dosage",
    "Un ECG s’impose si elle dépasse 6 mmol/L.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+Kaliémie", "Uricémie", "Phosphorémie", "Calcémie")))
C(Carte("v71-264-28", "264-15", "prises-en-charge", "Règle des jours de maladie", "unique", 2,
    "Gastro-entérite sévère : que faire d’un ARA2 chez un insuffisant rénal ?",
    ["Le suspendre"],
    ["Reprise après 48 heures d’alimentation", "Éviter l’IRA"],
    "Conduite",
    "On le reprend quand il boit et mange normalement.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+Le suspendre", "Le doubler", "Le remplacer par un AINS", "Le prendre à jeun")))
C(Carte("v71-264-29", "264-15", "prises-en-charge", "Une petite hausse attendue", "unique", 2,
    "IEC débuté, créatinine en hausse de 15 % : que faire ?",
    ["Poursuivre"],
    ["Jusqu’à 30 % toléré", "Contrôle biologique"],
    "Conduite",
    "Au-delà de 30 %, on cherche une sténose artérielle.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+Poursuivre", "Arrêter définitivement", "Ajouter un AINS", "Réduire l’eau")))
C(Carte("v71-264-30", "264-01", "imagerie", "Une mesure de face", "unique", 1,
    "Créatinine élevée sans antériorité : quelle longueur rénale signe la chronicité ?",
    ["Moins de 10 cm"],
    ["Cortex aminci", "Diabète et amylose exceptés"],
    "Mesure",
    "Le diabète et l’amylose font exception.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+Moins de 10 cm", "Moins de 14 cm", "Moins de 4 cm", "Plus de 12 cm")))
C(Carte("v71-264-31", "264-01", "biologie", "Un manque d’EPO", "unique", 1,
    "Rein malade depuis des années : quelle anomalie de la NFS y conduit ?",
    ["Anémie normocytaire"],
    ["Arégénérative", "Déficit en EPO"],
    "Anomalie",
    "Le déficit en EPO l’explique.",
    ("KDIGO 2024 · Évaluation et prise en charge de la maladie rénale chronique", "https://doi.org/10.1016/j.kint.2023.10.018"), saisie=unique("+Anémie normocytaire", "Thrombopénie périphérique isolée", "Polyglobulie", "Hyperéosinophilie")))
