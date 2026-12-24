"""Item 259 · Protéinurie et syndrome néphrotique de l’adulte et de l’enfant."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CUEN = ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr")
PNDS = ("HAS · PNDS syndrome néphrotique idiopathique de l’enfant (2016) et de l’adulte (2014)", "https://www.has-sante.fr")
KDIGO = ("KDIGO 2021 · Clinical Practice Guideline for the Management of Glomerular Diseases. Kidney Int 2021;100:S1-S276", "https://doi.org/10.1016/j.kint.2021.05.021")

LOT = Lot(items=[259], theme={259: "nephro"}, icone={259: "kidney"}, etiquette={259: "Syndrome néphrotique"})
C = LOT.cartes.append

C(Carte("snep-physio", "259-01", "seuils", "Protéinurie physiologique", "slider", 1,
    "Protéinurie physiologique maximale chez l’adulte, en mg par 24 heures ?",
    ["150 mg/24 h"],
    ["Tamm-Horsfall", "Albuminurie < 30 mg"],
    "Seuil",
    "La protéinurie physiologique est inférieure à 150 mg/24 h chez l’adulte (dont moins de 30 mg d’albumine), essentiellement faite de protéine de Tamm-Horsfall (uromoduline) sécrétée par les tubules. Chez l’enfant, seuil rapporté à la surface ou au poids (< 4 mg/m²/h) ou rapport protéinurie/créatininurie < 0,2 g/g (< 20 mg/mmol).",
    CUEN, saisie=curseur("Protéinurie maximale", 150, 0, 1000, 50, "mg/24 h")))
C(Carte("snep-patho", "259-02", "seuils", "Protéinurie pathologique", "match", 2,
    "Associe chaque type de protéinurie à sa définition.",
    ["Pathologique ≥ 150 mg/24 h ; albuminurie modérée 30-300 mg ; néphrotique ≥ 3 g"],
    ["RAC", "Orthostatique"],
    "Définitions",
    "Protéinurie pathologique : ≥ 150 mg/24 h (ou RPC ≥ 15 mg/mmol), confirmée sur deux prélèvements. Albuminurie modérément augmentée (ex-microalbuminurie) : 30 à 300 mg/24 h ou RAC 3 à 30 mg/mmol, marqueur précoce de néphropathie diabétique et de risque cardiovasculaire. Protéinurie néphrotique : ≥ 3 g/24 h chez l’adulte. Protéinuries intermittentes : fièvre, effort, orthostatique (adolescent, absente en décubitus, bénigne).",
    CUEN, saisie=appariement(("Protéinurie pathologique", "Au moins 150 mg par 24 heures"), ("Albuminurie modérément augmentée", "30 à 300 mg par 24 heures"), ("Protéinurie néphrotique de l’adulte", "Au moins 3 g par 24 heures"), ("Protéinurie orthostatique", "Absente en décubitus"))))
C(Carte("snep-bandelette", "259-03", "biologie", "Limites de la bandelette urinaire", "truefalse", 2,
    "Bandelette urinaire et protéinurie : vrai ou faux ?",
    ["Détecte l’albumine, pas les chaînes légères"],
    ["Seuil 0,3 g/L", "Bence Jones"],
    "Bandelette",
    "La bandelette urinaire détecte surtout l’albumine (seuil environ 0,3 g/L) ; elle ne détecte pas les chaînes légères d’immunoglobulines (protéinurie de Bence Jones) ni l’albuminurie modérément augmentée. Faux positifs : urines très concentrées ou alcalines, antiseptiques ; faux négatifs : urines diluées. Toute bandelette positive doit être quantifiée.",
    CUEN, saisie=vrai_faux("V Elle détecte surtout l’albumine | Elle détecte surtout les globulines", "F Elle détecte les chaînes légères du myélome | Elle ne détecte pas les chaînes légères du myélome", "V Une urine diluée peut donner un faux négatif | Une urine diluée majore le résultat", "F Une bandelette positive suffit au diagnostic sans quantification | Une bandelette positive impose une quantification")))
C(Carte("snep-quanti", "259-03", "biologie", "Quantification et typage de la protéinurie", "match", 2,
    "Associe chaque examen à ce qu’il apporte.",
    ["RPC sur échantillon : quantité ; électrophorèse : type ; immunofixation : chaîne légère"],
    ["Glomérulaire", "Tubulaire"],
    "Analyse",
    "Quantification : rapport protéinurie/créatininurie (RPC) ou albuminurie/créatininurie (RAC) sur échantillon d’urine du matin, ou recueil des urines de 24 heures. Typage : électrophorèse des protéines urinaires, protéinurie glomérulaire (albumine > 50 %, sélective si surtout albumine) ou tubulaire (faible débit, globulines de bas poids moléculaire) ou de surcharge (pic monoclonal) ; immunofixation urinaire pour identifier une chaîne légère monoclonale.",
    CUEN, saisie=appariement(("Rapport protéinurie sur créatininurie", "Quantification sur échantillon"), ("Électrophorèse urinaire", "Origine glomérulaire ou tubulaire"), ("Immunofixation urinaire", "Chaîne légère monoclonale"), ("Bandelette urinaire", "Dépistage de l’albuminurie"))))
C(Carte("snep-def", "259-04", "seuils", "Définition du syndrome néphrotique", "single", 1,
    "Définition biologique du syndrome néphrotique de l’adulte ?",
    ["Protéinurie ≥ 3 g/24 h et albuminémie < 30 g/L"],
    ["Pur ou impur", "Enfant : 50 mg/kg/j"],
    "Définition",
    "Adulte : protéinurie ≥ 3 g/24 h et albuminémie < 30 g/L. Enfant : protéinurie ≥ 50 mg/kg/j ou RPC ≥ 0,2 g/mmol (200 mg/mmol), albuminémie < 30 g/L. Syndrome néphrotique impur si associé à une hématurie, une HTA ou une insuffisance rénale organique ; il est pur sinon (évocateur de lésions glomérulaires minimes).",
    CUEN, saisie=unique("+Protéinurie ≥ 3 g/j, albumine < 30 g/L", "Protéinurie ≥ 1 g/24 h et œdèmes", "Albuminémie < 35 g/L et hématurie", "Protéinurie ≥ 0,5 g/24 h et hypertension")))
C(Carte("snep-meca", "259-05", "mecanismes", "Physiopathologie du syndrome néphrotique", "multi", 3,
    "Mécanismes biologiques du syndrome néphrotique ?",
    ["Lésion podocytaire, fuite d’albumine, hyperlipidémie, hypercoagulabilité"],
    ["Barrière de filtration", "Foie"],
    "Physiopathologie",
    "L’atteinte de la barrière de filtration glomérulaire (podocytes surtout) entraîne une fuite urinaire d’albumine. La baisse de l’albuminémie stimule la synthèse hépatique de protéines, dont les lipoprotéines (hypercholestérolémie, hypertriglycéridémie) et les facteurs de coagulation de haut poids moléculaire (fibrinogène, facteurs V et VIII), alors que l’antithrombine, de petite taille, est perdue dans les urines : état d’hypercoagulabilité. Fuite d’immunoglobulines G et de complément : risque infectieux. Hypocalcémie totale liée à l’hypoalbuminémie.",
    CUEN, saisie=multiple("+Fuite urinaire d’antithrombine", "+Augmentation de la synthèse hépatique des lipoprotéines", "+Lésion des podocytes", "+Hausse du fibrinogène", "Hausse des immunoglobulines G", "Hypocholestérolémie")))
C(Carte("snep-bilan-adulte", "259-06", "biologie", "Bilan initial d’un syndrome néphrotique de l’adulte", "multi", 2,
    "Bilan initial d’un syndrome néphrotique de l’adulte ?",
    ["Protéinurie, albuminémie, créatinine, hématurie, électrophorèse, bilan lipidique, glycémie"],
    ["Impur ?", "Biopsie"],
    "Bilan",
    "Confirmer et caractériser : protéinurie des 24 h ou RPC, albuminémie, protidémie, électrophorèse des protéines sériques, créatininémie et DFG, ECBU ou cytologie urinaire (hématurie), pression artérielle, bilan lipidique, glycémie ou HbA1c ; ionogramme, calcémie. Recherche de complications : poids et œdèmes, signes de thrombose. Orientation étiologique, puis biopsie rénale chez l’adulte dans la plupart des cas.",
    CUEN, saisie=multiple("+Albuminémie", "+Créatininémie", "+Recherche d’hématurie", "+Bilan lipidique", "Dosage de la troponine", "Coloscopie")))
C(Carte("snep-enfant", "259-06", "maladies", "Néphrose de l’enfant", "truefalse", 2,
    "Syndrome néphrotique idiopathique de l’enfant : vrai ou faux ?",
    ["Lésions glomérulaires minimes, corticothérapie d’emblée sans biopsie"],
    ["2 à 10 ans", "Corticosensible"],
    "Néphrose",
    "Chez l’enfant de 1 à 10 ans, un syndrome néphrotique pur est dans plus de 90 % des cas idiopathique (lésions glomérulaires minimes) ; la corticothérapie est débutée sans biopsie (prednisone 60 mg/m²/j). Biopsie si âge < 1 an ou > 10-12 ans, syndrome impur (hématurie macroscopique, HTA, insuffisance rénale persistante, complément bas), signes extrarénaux, ou corticorésistance après 4 semaines (et 3 bolus de méthylprednisolone). Rechutes fréquentes (environ 2 enfants sur 3).",
    PNDS, saisie=vrai_faux("V La corticothérapie est débutée sans biopsie | La corticothérapie attend la biopsie", "V La lésion habituelle est la lésion glomérulaire minime | La lésion habituelle est une glomérulonéphrite proliférative", "F La biopsie est systématique avant tout traitement | La biopsie n’est pas systématique avant traitement", "V Une corticorésistance indique une biopsie | Une corticorésistance ne justifie pas de biopsie")))
C(Carte("snep-complic-aigues", "259-07", "complications", "Complications aiguës du syndrome néphrotique", "multi", 1,
    "Complications aiguës du syndrome néphrotique ?",
    ["Thrombose, infection à pneumocoque, insuffisance rénale aiguë, hypovolémie"],
    ["Hypercoagulabilité", "Infection"],
    "Complications aiguës",
    "Complications aiguës : thromboses veineuses (veines rénales, membres, embolie pulmonaire) et artérielles, d’autant plus que l’albuminémie est basse (< 20 g/L) ; infections (péritonite à pneumocoque chez l’enfant, cellulite, infections à germes encapsulés) ; insuffisance rénale aiguë (fonctionnelle par hypovolémie, nécrose tubulaire, thrombose des veines rénales, médicaments) ; hyponatrémie ; dénutrition ; crise de douleur abdominale à évoquer comme une péritonite.",
    CUEN, saisie=multiple("+Thrombose de la veine rénale", "+Péritonite à pneumocoque", "+Insuffisance rénale aiguë fonctionnelle", "+Embolie pulmonaire", "Hypercalcémie", "Polyglobulie")))
C(Carte("snep-complic-chroniques", "259-07", "complications", "Complications chroniques du syndrome néphrotique", "multi", 2,
    "Complications chroniques d’un syndrome néphrotique prolongé ?",
    ["Athérome, dénutrition, insuffisance rénale chronique, carences hormonales"],
    ["Dyslipidémie", "Fuite de protéines porteuses"],
    "Complications chroniques",
    "Un syndrome néphrotique prolongé expose à : risque cardiovasculaire accru (hyperlipidémie, HTA), dénutrition protidique et fonte musculaire, insuffisance rénale chronique, retard de croissance chez l’enfant (et effets de la corticothérapie), fuites de protéines porteuses : hypothyroïdie biologique (perte de TBG), carence en vitamine D (perte de la protéine porteuse), anémie (perte de transferrine, d’EPO).",
    CUEN, saisie=multiple("+Athérome accéléré", "+Dénutrition protidique", "+Insuffisance rénale chronique", "+Carence en vitamine D", "Hyperthyroïdie", "Hypoglycémie chronique")))
C(Carte("snep-oedemes", "259-08", "mecanismes", "Mécanisme des œdèmes", "order", 3,
    "Classe les étapes de la formation des œdèmes néphrotiques (théorie de l’underfill).",
    ["Hypoalbuminémie, baisse de pression oncotique, fuite interstitielle, hypovolémie, rétention sodée"],
    ["Overfill", "ENaC"],
    "Œdèmes",
    "Deux mécanismes coexistent. Théorie de l’underfill : hypoalbuminémie, baisse de la pression oncotique, passage de l’eau vers l’interstitium, hypovolémie relative, activation du système rénine-angiotensine-aldostérone et rétention de sodium. Théorie de l’overfill (prédominante chez l’adulte) : rétention primitive de sodium par le tubule collecteur (activation du canal ENaC par des protéases filtrées). Œdèmes blancs, mous, indolores, déclives, prenant le godet.",
    CUEN, saisie=ordre("Hypoalbuminémie", "Baisse de la pression oncotique", "Passage d’eau vers l’interstitium", "Hypovolémie relative", "Rétention rénale de sodium")))
C(Carte("snep-symptomatique", "259-09", "prises-en-charge", "Traitement symptomatique du syndrome néphrotique", "multi", 2,
    "Mesures symptomatiques devant un syndrome néphrotique persistant ?",
    ["Régime peu salé, diurétiques, IEC ou ARA2, statine, anticoagulation si albumine très basse"],
    ["Néphroprotection", "Vaccin pneumocoque"],
    "Symptomatique",
    "Traitement symptomatique : restriction sodée (< 6 g/j de sel), diurétiques de l’anse (± thiazidiques ou amiloride) pour les œdèmes avec perte de poids progressive ; néphroprotection par IEC ou ARA2 (baisse de la protéinurie, sauf hypovolémie) ; statine si dyslipidémie persistante ; anticoagulation préventive selon le risque (albuminémie < 20-25 g/L chez l’adulte) ; vaccinations antipneumococcique et antigrippale ; pas de restriction protidique sévère, apports protidiques normaux. Pas de perfusion d’albumine en routine.",
    CUEN, saisie=multiple("+Régime pauvre en sel", "+Diurétique de l’anse", "+IEC ou ARA2", "+Anticoagulation si albuminémie très basse", "Perfusions d’albumine systématiques", "Régime hyperprotidique")))
C(Carte("snep-biopsie", "259-10", "prises-en-charge", "Biopsie rénale et enquête étiologique", "sort", 3,
    "Range chaque situation : biopsie rénale indiquée ou non d’emblée ?",
    ["Adulte : biopsie quasi constante ; diabète typique et enfant pur : pas d’emblée"],
    ["Rétinopathie", "Corticothérapie"],
    "Biopsie",
    "Enquête étiologique : glycémie, électrophorèse et immunofixation sériques et urinaires, chaînes légères libres, sérologies VHB, VHC, VIH, anticorps antinucléaires, complément, anticorps anti-PLA2R, imagerie rénale. Biopsie rénale chez l’adulte pour presque tout syndrome néphrotique, sauf diabète ancien avec rétinopathie et évolution typique, ou amylose prouvée sur un autre site. Chez l’enfant de 1 à 10 ans avec syndrome néphrotique pur : pas de biopsie d’emblée. Contre-indications : rein unique (relative), troubles de l’hémostase, HTA non contrôlée.",
    CUEN, saisie=tri("Biopsie rénale indiquée", "Pas de biopsie d’emblée", a=["Adulte de 45 ans, syndrome néphrotique impur", "Enfant de 5 ans corticorésistant", "Nourrisson de 6 mois"], b=["Enfant de 4 ans, syndrome néphrotique pur", "Diabète ancien avec rétinopathie, protéinurie progressive"])))
C(Carte("snep-causes", "259-11", "etiologies", "Causes de syndrome néphrotique", "match", 2,
    "Associe chaque terrain à la cause de syndrome néphrotique la plus probable.",
    ["Enfant : LGM ; adulte : glomérulonéphrite extramembraneuse ; diabète : néphropathie diabétique"],
    ["Anti-PLA2R", "Amylose AL"],
    "Étiologies",
    "Enfant : lésions glomérulaires minimes (idiopathique). Adulte : glomérulonéphrite extramembraneuse (primitive avec anti-PLA2R, ou secondaire : cancer, lupus, VHB, médicaments), hyalinose segmentaire et focale, lésions glomérulaires minimes (AINS, lymphome de Hodgkin). Secondaires : néphropathie diabétique (première cause de protéinurie néphrotique), amylose AL (gammapathie) ou AA (inflammation chronique), lupus (classe V).",
    CUEN, saisie=appariement(("Enfant de 4 ans, syndrome néphrotique pur", "Lésions glomérulaires minimes"), ("Adulte de 60 ans, anticorps anti-PLA2R", "Glomérulonéphrite extramembraneuse"), ("Myélome, chaîne légère lambda", "Amylose AL"), ("Diabète de type 2 avec rétinopathie", "Néphropathie diabétique"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "snep-physio": "edn-259-physiologique",
    "snep-patho": "edn-259-albuminurie-a2",
    "snep-bandelette": "edn-259-electrophorese",
    "snep-def": "edn-259-definition",
    "snep-meca": "edn-259-permeabilite",
    "snep-bilan-adulte": "edn-259-hematurie",
    "snep-complic-aigues": "edn-259-thrombose",
    "snep-oedemes": "edn-259-oncotique",
    "snep-symptomatique": "edn-259-diuretique",
    "snep-biopsie": "edn-259-biopsie",
    "snep-causes": "edn-259-lesions-minimes"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("snep-v-rpc", "259-01", "seuils", "Protéinurie physiologique", "single", 6,
    "Rapport protéinurie/créatininurie physiologique : valeur maximale ?",
    ["15 mg/mmol"],
    ["Échantillon", "Rapport", "Créatinine"],
    "Physiologique",
    "Protéinurie physiologique : < 150 mg/24 h, soit un rapport protéinurie/créatininurie < 15 mg/mmol (≈ 150 mg/g). Albuminurie normale : rapport albumine/créatinine < 3 mg/mmol.",
    CUEN, saisie=unique("+15 mg/mmol", "150 mg/mmol", "300 mg/mmol", "3 mg/mmol")))
C(Carte("snep-v-patho", "259-02", "seuils", "Protéinurie pathologique", "truefalse", 6,
    "Protéinurie pathologique : vrai ou faux ?",
    ["≥ 150 mg/24 h, albuminurie 3-30"],
    ["Seuil", "Rapport", "Bandelette"],
    "Définitions",
    "Protéinurie pathologique : ≥ 150 mg/24 h (rapport ≥ 15 mg/mmol). Albuminurie modérée (ex-microalbuminurie) : rapport albumine/créatinine 3-30 mg/mmol ; sévère > 30 mg/mmol. La bandelette détecte l’albumine mais mal les chaînes légères.",
    KDIGO, saisie=vrai_faux("V L’albuminurie modérée va de 3 à 30 mg/mmol | L’albuminurie modérée va de 30 à 300 mg/mmol",
                            "V Une protéinurie ≥ 150 mg/24 h est pathologique | Une protéinurie ≥ 1,5 g/24 h est le seuil pathologique",
                            "F La bandelette détecte bien les chaînes légères | La bandelette détecte mal les chaînes légères")))
C(Carte("snep-v-def", "259-04", "maladies", "Définition du syndrome néphrotique", "single", 6,
    "Œdèmes, protéinurie à 5 g/24 h, albuminémie à 22 g/L ?",
    ["Syndrome néphrotique"],
    ["Hypoalbuminémie", "Glomérule", "Fuite"],
    "Seuils adultes",
    "Syndrome néphrotique de l’adulte : protéinurie ≥ 3 g/24 h (rapport ≥ 300 mg/mmol) et albuminémie < 30 g/L. Pur : sans hématurie, HTA ni insuffisance rénale ; impur si l’un d’eux. Enfant : rapport ≥ 200 mg/mmol et albuminémie < 30 g/L.",
    CUEN, saisie=unique("+Syndrome néphrotique", "Syndrome néphritique", "Insuffisance cardiaque", "Cirrhose")))
C(Carte("snep-w-phys", "259-01", "seuils", "Protéinurie physiologique", "single", 6,
    "Albuminurie physiologique chez l’adulte : limite ?",
    ["< 30 mg/24 h"],
    ["Microalbuminurie", "Rapport", "Créatinine"],
    "Seuil physiologique",
    "Protéinurie physiologique < 150 mg/24 h (rapport protéinurie/créatininurie < 15 mg/mmol) ; albuminurie physiologique < 30 mg/24 h (rapport albuminurie/créatininurie < 3 mg/mmol). Au-delà : albuminurie modérée puis protéinurie pathologique.",
    CUEN, saisie=unique("+< 30 mg/24 h", "< 300 mg/24 h", "< 3 g/24 h", "< 1 g par litre d’urine")))
C(Carte("snep-w-path", "259-02", "maladies", "Protéinurie pathologique", "single", 6,
    "Protéinurie à 0,5 g/24 h sur 2 dosages : signification ?",
    ["Protéinurie pathologique"],
    ["Seuil dépassé", "Néphropathie", "Contrôle"],
    "Interprétation",
    "Protéinurie pathologique : > 150 mg/24 h (> 0,15 g/g de créatinine) confirmée sur plusieurs échantillons. Distinguer les protéinuries transitoires (fièvre, effort, insuffisance cardiaque) et orthostatiques de l’adolescent.",
    CUEN, saisie=unique("+Protéinurie pathologique", "Valeur physiologique", "Syndrome néphrotique", "Erreur de dosage à ignorer")))
C(Carte("snep-w-def", "259-04", "seuils", "Syndrome néphrotique", "single", 6,
    "Syndrome néphrotique de l’enfant : définition biologique ?",
    ["Protéinurie ≥ 50 mg/kg/j, albumine < 30 g/L"],
    ["Rapport", "Hypoalbuminémie", "Poids"],
    "Seuils pédiatriques",
    "Syndrome néphrotique : adulte, protéinurie > 3 g/24 h et albuminémie < 30 g/L ; enfant, protéinurie ≥ 50 mg/kg/j (ou rapport ≥ 200 mg/mmol) et albuminémie < 30 g/L. Pur si sans hématurie, HTA ni insuffisance rénale organique.",
    PNDS, saisie=unique("+Protéinurie ≥ 50 mg/kg/j, albumine < 30 g/L", "Protéinurie > 3 g/24 h sans autre critère", "Albumine < 40 g/L", "Œdèmes, hématurie macroscopique et hypertension artérielle")))
C(Carte("snep-w-meth1", "259-03", "biologie", "Analyse d’une protéinurie", "single", 6,
    "Bandelette urinaire : protéine mal détectée ?",
    ["Chaînes légères"],
    ["Myélome", "Bence Jones", "Faux négatif"],
    "Limite de la bandelette",
    "La bandelette détecte surtout l’albumine (seuil ≈ 0,3 g/L) ; elle détecte mal les chaînes légères d’immunoglobulines (myélome) et les protéines tubulaires. Confirmation par dosage quantitatif et électrophorèse des protéines urinaires.",
    CUEN, saisie=unique("+Chaînes légères", "Albumine", "Transferrine", "Albumine glyquée chez le diabétique")))
C(Carte("snep-w-meth2", "259-03", "biologie", "Analyse d’une protéinurie", "single", 6,
    "Protéinurie : examen qui précise sa nature glomérulaire ou tubulaire ?",
    ["Électrophorèse des protéines urinaires"],
    ["Albumine", "Profil", "Sélectivité"],
    "Typage",
    "Électrophorèse des protéines urinaires : protéinurie glomérulaire (albumine > 60 %, sélective ou non), tubulaire (protéines de faible poids moléculaire), de surcharge (chaînes légères monoclonales).",
    CUEN, saisie=unique("+Électrophorèse des protéines urinaires", "Dosage des protéines totales", "ECBU", "Échographie rénale par voie abdominale")))
C(Carte("snep-w-eval1", "259-06", "biologie", "Évaluation initiale", "single", 6,
    "Syndrome néphrotique : anomalie lipidique attendue ?",
    ["Hypercholestérolémie"],
    ["Synthèse hépatique", "Lipoprotéines", "LDL"],
    "Bilan lipidique",
    "Évaluation initiale : protéinurie des 24 h, albuminémie, créatininémie, ionogramme, bilan lipidique (hypercholestérolémie, hypertriglycéridémie), hémostase, hématurie, pression artérielle, poids et œdèmes.",
    CUEN, saisie=unique("+Hypercholestérolémie", "Hypocholestérolémie", "Hypertriglycéridémie isolée basse", "Bilan lipidique normal attendu")))
C(Carte("snep-w-eval2", "259-06", "maladies", "Évaluation initiale", "single", 6,
    "Syndrome néphrotique impur : élément qui le définit ?",
    ["Hématurie"],
    ["Glomérulonéphrite", "Biopsie", "Lésion"],
    "Signe d’impureté",
    "Syndrome néphrotique impur : association à une hématurie, une HTA et/ou une insuffisance rénale organique. Il oriente vers une glomérulonéphrite autre qu’une lésion glomérulaire minime et justifie la biopsie rénale.",
    CUEN, saisie=unique("+Hématurie", "Œdèmes", "Hypercholestérolémie", "Hypoalbuminémie inférieure à 20 g/L")))
C(Carte("snep-w-comp1", "259-07", "complications", "Complications", "single", 6,
    "Syndrome néphrotique : complication thrombotique classique ?",
    ["Thrombose de la veine rénale"],
    ["Hypercoagulabilité", "Lombalgie", "Hématurie"],
    "Complication vasculaire",
    "Complications aiguës : thromboses veineuses (veine rénale, membres, embolie pulmonaire) et artérielles, infections (pneumocoque, péritonite chez l’enfant), insuffisance rénale aiguë fonctionnelle. Chroniques : dénutrition, hyperlipidémie, athérome, insuffisance rénale chronique.",
    CUEN, saisie=unique("+Thrombose de la veine rénale", "Infarctus splénique", "Thrombose porte isolée", "Hémorragie digestive par ulcère gastrique")))
C(Carte("snep-w-comp2", "259-07", "germes", "Complications", "single", 6,
    "Enfant néphrotique, fièvre et douleur abdominale : germe de la péritonite ?",
    ["Pneumocoque"],
    ["Encapsulé", "Hypogammaglobulinémie", "Primitive"],
    "Germe classique",
    "Les pertes urinaires d’IgG et de facteurs du complément favorisent les infections à germes encapsulés, en particulier la péritonite primitive à pneumocoque chez l’enfant. Vaccination antipneumococcique recommandée.",
    PNDS, saisie=unique("+Pneumocoque", "Escherichia coli", "Staphylococcus aureus", "Pseudomonas aeruginosa")))
C(Carte("snep-w-ttt", "259-09", "medicaments", "Traitement symptomatique", "single", 6,
    "Syndrome néphrotique persistant : traitement antiprotéinurique ?",
    ["IEC ou ARA2"],
    ["Rénine-angiotensine", "Pression intraglomérulaire", "Néphroprotection"],
    "Blocage du SRA",
    "Traitement symptomatique : régime peu salé, diurétiques (furosémide) pour les œdèmes, IEC ou ARA2 (antiprotéinurique), statine si hyperlipidémie persistante, anticoagulation préventive si albuminémie très basse, vaccinations.",
    KDIGO, saisie=unique("+IEC ou ARA2", "Bêtabloquant", "Diurétique épargneur potassique", "Inhibiteur calcique dihydropyridinique")))
C(Carte("snep-w-causes", "259-11", "etiologies", "Causes", "single", 6,
    "Syndrome néphrotique de l’adulte : cause glomérulaire primitive fréquente ?",
    ["Glomérulonéphrite extramembraneuse"],
    ["Anti-PLA2R", "Dépôts", "Adulte"],
    "Cause primitive",
    "Causes : enfant, lésions glomérulaires minimes (néphrose). Adulte, glomérulonéphrite extramembraneuse (anticorps anti-PLA2R), hyalinose segmentaire et focale, lésions minimes ; secondaires : diabète, amylose, lupus, médicaments, cancer.",
    CUEN, saisie=unique("+Glomérulonéphrite extramembraneuse", "Néphropathie à IgA", "Pyélonéphrite chronique", "Néphroangiosclérose bénigne du sujet hypertendu")))
C(Carte("snep-w-pbr", "259-10", "methodologie", "Enquête étiologique", "single", 6,
    "Enfant de {2-8} ans, syndrome néphrotique pur : biopsie rénale d’emblée ?",
    ["Non"],
    ["Corticosensibilité", "Néphrose", "Âge"],
    "Indication de la biopsie",
    "Chez l’enfant de 1 à 12 ans avec syndrome néphrotique pur : pas de biopsie d’emblée (lésions glomérulaires minimes probables), corticothérapie. Biopsie si âge atypique, syndrome impur, corticorésistance. Chez l’adulte, biopsie le plus souvent indiquée (sauf diabète typique ou anti-PLA2R+).",
    PNDS, saisie=unique("+Non", "Oui, avant les corticoïdes", "Oui, dans les 24 heures", "Non, sauf si albumine < 25 g/L")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("snep-y-co1", "259-07", "mecanismes", "Infections du syndrome néphrotique", "truefalse", 5,
    "Infections au cours du syndrome néphrotique : vrai ou faux ?",
    ["Vrai"],
    ["Pertes urinaires", "Complément", "Vaccin"],
    "Mécanisme",
    "La fuite urinaire d’immunoglobulines et de facteurs du complément favorise les infections à germes encapsulés (pneumocoque) ; une crise de douleur abdominale fébrile est à évoquer comme une péritonite ; vaccination antipneumococcique recommandée.",
    CUEN, saisie=vrai_faux("V La fuite d’immunoglobulines favorise les infections | Les immunoglobulines sont augmentées",
                         "V La vaccination antipneumococcique est recommandée | La vaccination antipneumococcique est contre-indiquée",
                         "V La péritonite à pneumocoque est classique | La péritonite à pneumocoque est exceptionnelle")))
C(Carte("snep-y-co2", "259-07", "complications", "Thrombose et albuminémie", "single", 5,
    "Syndrome néphrotique : facteur majorant le risque de thrombose ?",
    ["Albuminémie très basse"],
    ["Anticoagulation", "Antithrombine", "Hypercoagulabilité"],
    "Thrombose",
    "Le risque thrombotique (veine rénale, embolie pulmonaire) est d’autant plus élevé que l’albuminémie est basse (< 20-25 g/L), du fait de la fuite d’antithrombine et de l’hémoconcentration.",
    PNDS, saisie=unique("+Albuminémie très basse", "Protéinurie inférieure à 1 g/j", "Hématurie microscopique", "Kaliémie normale")))
C(Carte("snep-y-co3", "259-07", "complications", "Complications chroniques", "multi", 5,
    "Syndrome néphrotique prolongé : conséquences ?",
    ["Risque cardiovasculaire accru", "Dénutrition", "Retard de croissance chez l’enfant", "Fuite de protéines porteuses"],
    ["Lipides", "Taille", "Hormones"],
    "Prolongé",
    "Un syndrome néphrotique prolongé expose à un risque cardiovasculaire accru (dyslipidémie), à la dénutrition, au retard de croissance chez l’enfant, aux fuites de protéines porteuses (hormones thyroïdiennes, vitamine D) et à l’insuffisance rénale chronique.",
    CUEN, saisie=multiple("+Risque cardiovasculaire accru", "+Dénutrition", "+Retard de croissance chez l’enfant", "+Fuite de protéines porteuses", "Polyglobulie", "Hypercalcémie")))
C(Carte("snep-y-ev1", "259-06", "maladies", "Néphrose de l’enfant", "truefalse", 4,
    "Syndrome néphrotique de l’enfant de 1 à 10 ans : vrai ou faux ?",
    ["Vrai"],
    ["Biopsie", "Corticoïdes", "Idiopathique"],
    "Enfant",
    "Chez l’enfant de 1 à 10 ans, un syndrome néphrotique pur est dans plus de 90 % des cas idiopathique (lésions glomérulaires minimes) : corticothérapie d’emblée sans biopsie. Biopsie si syndrome impur ou corticorésistance après 4 semaines (et 3 bolus de méthylprednisolone).",
    PNDS, saisie=vrai_faux("V La biopsie n’est pas faite d’emblée | La biopsie précède la corticothérapie",
                         "V La corticorésistance s’évalue après 4 semaines | La corticorésistance s’évalue après 4 jours",
                         "V Il est idiopathique dans plus de 90 % des cas | Il est secondaire dans plus de 90 % des cas")))
C(Carte("snep-y-ev2", "259-06", "biologie", "Syndrome néphrotique impur", "multi", 5,
    "Syndrome néphrotique impur : critères ?",
    ["Hématurie", "Hypertension artérielle", "Insuffisance rénale persistante"],
    ["Urines", "Pression", "Rein"],
    "Impur",
    "Syndrome néphrotique impur : hématurie, hypertension artérielle et/ou insuffisance rénale organique persistante.",
    CUEN, saisie=multiple("+Hématurie", "+Hypertension artérielle", "+Insuffisance rénale persistante", "Œdèmes déclives", "Hypercholestérolémie")))
C(Carte("snep-y-ev3", "259-06", "biologie", "Bilan de l’adulte", "single", 5,
    "Syndrome néphrotique de l’adulte : examen décisif dans la plupart des cas ?",
    ["Biopsie rénale"],
    ["Histologie", "Glomérule", "Cause"],
    "Adulte",
    "Chez l’adulte : protéinurie, albuminémie, créatinine, sédiment urinaire, électrophorèse, bilan immunologique et infectieux, puis biopsie rénale dans la plupart des cas.",
    CUEN, saisie=unique("+Biopsie rénale", "Scintigraphie rénale", "Urographie intraveineuse", "Cystoscopie")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("snep-j-def1", "259-04", "biologie", "Syndrome néphrotique impur", "multi", 5,
    "Syndrome néphrotique : éléments le rendant impur ?",
    ["Hématurie", "HTA", "Insuffisance rénale organique"],
    ["Protéinurie", "Albuminémie"],
    "Définition",
    "Pur : sans hématurie, HTA ni insuffisance rénale organique, évocateur de lésions glomérulaires minimes chez l’enfant. Impur si au moins un de ces éléments s’y associe.",
    CUEN, saisie=multiple("+Hématurie", "+HTA", "+Insuffisance rénale organique", "Œdèmes des membres inférieurs", "Hypercholestérolémie")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("snep-h-phy1", "259-01", "biologie", "Protéinurie physiologique : nature", "single", 5,
    "Protéinurie physiologique : protéine majoritaire ?",
    ["Uromoduline"],
    ["Tubule", "150 mg"],
    "Définition",
    "La protéinurie physiologique est < 150 mg/24 h (rapport protéinurie/créatininurie < 15 mg/mmol, soit < 0,2 g/g) ; elle est essentiellement faite de protéine de Tamm-Horsfall (uromoduline) sécrétée par le tubule ; albuminurie physiologique < 30 mg/24 h.",
    CUEN, saisie=unique("+Uromoduline", "Albumine", "Chaînes légères", "Bêta-2 microglobuline")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("snep-e-diu1", "259-09", "prises-en-charge", "Œdèmes néphrotiques : objectif", "single", 4,
    "Œdèmes du syndrome néphrotique sous diurétiques : objectif ?",
    ["Perte de poids progressive"],
    ["Hypovolémie", "Sel", "Pesée"],
    "Objectif",
    "Traitements symptomatiques : régime peu salé, diurétiques pour les œdèmes avec perte de poids progressive (risque d’hypovolémie), IEC ou ARA2, statine, anticoagulation préventive selon le risque (albuminémie < 20-25 g/L chez l’adulte).",
    CUEN, saisie=unique("+Perte de poids progressive", "Perte de 5 kg par jour", "Diurèse > 5 L/j", "Natrémie basse")))
C(Carte("snep-e-aco1", "259-09", "seuils", "Syndrome néphrotique : anticoagulation", "single", 6,
    "Syndrome néphrotique de l’adulte : albuminémie faisant discuter une anticoagulation préventive ?",
    ["< 20-25 g/L"],
    ["Thrombose", "Antithrombine", "Veine rénale"],
    "Seuil",
    "Le risque thrombotique augmente quand l’albuminémie baisse : anticoagulation préventive discutée si albuminémie < 20-25 g/L chez l’adulte, selon le risque hémorragique.",
    KDIGO, saisie=unique("+< 20-25 g/L", "< 35 g/L", "< 5 g/L", "< 40 g/L")))
C(Carte("snep-e-hod1", "259-11", "etiologies", "Néphrotique et Hodgkin", "single", 6,
    "Syndrome néphrotique à lésions glomérulaires minimes de l’adulte : hémopathie à rechercher ?",
    ["Lymphome de Hodgkin"],
    ["Paranéoplasique", "Adénopathies", "Secondaire"],
    "Hémopathie",
    "Causes secondaires : lésions glomérulaires minimes et lymphome de Hodgkin, extramembraneuse et cancers solides, amylose AA (inflammation chronique), hyalinose segmentaire et focale (VIH, obésité).",
    CUEN, saisie=unique("+Lymphome de Hodgkin", "Myélome", "Leucémie aiguë", "Polyglobulie")))
C(Carte("snep-e-aa1", "259-11", "etiologies", "Amylose AA", "single", 5,
    "Syndrome néphrotique après 20 ans de polyarthrite rhumatoïde : cause ?",
    ["Amylose AA"],
    ["Inflammation", "Rouge Congo", "SAA"],
    "Cause",
    "L’amylose AA complique les inflammations chroniques (PR, MICI, fièvre méditerranéenne familiale) et donne un syndrome néphrotique.",
    CUEN, saisie=unique("+Amylose AA", "Néphropathie à IgA", "Lésions glomérulaires minimes", "Glomérulonéphrite aiguë")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("snep-b-bio1", "259-10", "biologie", "Anti-PLA2R", "single", 4,
    "Syndrome néphrotique, anti-PLA2R positifs : diagnostic ?",
    ["Glomérulopathie extramembraneuse"],
    ["Podocyte", "Adulte"],
    "Anticorps",
    "Enquête étiologique : électrophorèse et immunofixation sériques, chaînes légères libres (amylose, myélome), anticorps anti-PLA2R (glomérulopathie extramembraneuse primitive), AAN, complément, sérologies VHB, VHC, VIH. Biopsie rénale chez l’adulte sauf diabète typique, amylose prouvée sur un autre site ou GEM avec anti-PLA2R positifs ; chez l’enfant, pas de biopsie si lésions glomérulaires minimes probables (corticosensibilité).",
    KDIGO, saisie=unique("+Glomérulopathie extramembraneuse", "Lésions glomérulaires minimes", "Néphropathie à IgA", "Hyalinose segmentaire et focale")))
C(Carte("snep-b-bio2", "259-10", "biologie", "Biopsie de l’enfant", "single", 4,
    "Syndrome néphrotique pur de l’enfant de {2-8} ans : biopsie ?",
    ["Non, sauf corticorésistance"],
    ["Lésions minimes", "Corticosensible"],
    "Indication",
    "Chez l’enfant, un syndrome néphrotique pur évoque des lésions glomérulaires minimes : corticothérapie sans biopsie ; biopsie si corticorésistance ou atypie.",
    PNDS, saisie=unique("+Non, sauf corticorésistance", "Oui, avant corticoïdes", "Oui, à 1 an", "Non, sauf protéinurie > 1 g")))
C(Carte("snep-b-bio3", "259-10", "biologie", "Amylose et biopsie", "single", 5,
    "Syndrome néphrotique avec amylose AL prouvée sur glandes salivaires : biopsie rénale ?",
    ["Biopsie rénale non nécessaire"],
    ["Autre site", "Preuve"],
    "Indication",
    "Une amylose prouvée sur un autre site dispense souvent de la biopsie rénale ; recherche d’un clone par immunofixation et chaînes légères libres.",
    CUEN, saisie=unique("+Biopsie rénale non nécessaire", "Biopsie rénale urgente", "Biopsie rénale controlatérale", "Biopsie hépatique")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("snep-m-bu1", "259-03", "biologie", "Limites de la bandelette", "multiple", 5,
    "Protéines mal détectées par la bandelette urinaire ?",
    ["Chaînes légères", "Protéines de bas poids moléculaire", "Albuminurie modérée"],
    ["Bence Jones", "Seuil"],
    "Méthodes",
    "La bandelette détecte surtout l’albumine (seuil environ 0,3 g/L) ; elle ne détecte ni la protéinurie de Bence Jones (chaînes légères), ni les protéines de faible poids moléculaire (tubulaires), ni l’albuminurie modérément augmentée ; faux positifs si urines très concentrées ou alcalines. Quantification : rapport protéinurie/créatininurie sur échantillon ou recueil des urines de 24 heures.",
    CUEN, saisie=multiple("+Chaînes légères", "+Protéines de bas poids moléculaire", "+Albuminurie modérée", "Albuminurie à 2 g/L", "Protéinurie glomérulaire abondante")))
C(Carte("snep-m-bu2", "259-03", "biologie", "Quantifier une protéinurie", "single", 4,
    "Quantification simple d’une protéinurie en consultation ?",
    ["Rapport P/C sur échantillon"],
    ["Miction", "Créatininurie"],
    "Méthode",
    "Rapport protéinurie/créatininurie sur échantillon (idéalement urines du matin), alternative au recueil des urines de 24 heures ; électrophorèse des protéines urinaires pour le type.",
    KDIGO, saisie=unique("+Rapport P/C sur échantillon", "Bandelette répétée", "Protidémie", "Électrophorèse sérique isolée")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("snep-r-alb1", "259-02", "seuils", "Albuminurie pathologique", "match", 5,
    "Associer mesure et seuil pathologique",
    ["Associer"],
    ["Créatininurie", "Échantillon"],
    "Seuils",
    "Protéinurie pathologique : > 0,15 g/24 h ou rapport protéinurie/créatininurie > 0,15 g/g de créatinine (≥ 15 mg/mmol) ; albuminurie modérément augmentée (marqueur précoce de néphropathie diabétique) : rapport albumine/créatinine 3 à 30 mg/mmol (30 à 300 mg/g), confirmée sur plusieurs échantillons ; distinguer les protéinuries transitoires (fièvre, effort, orthostatique).",
    KDIGO, saisie=appariement(("Protéinurie de 24 h", "> 0,15 g/24 h"), ("Albuminurie modérée", "3 à 30 mg/mmol"), ("Protéinurie/créatininurie", "≥ 15 mg/mmol"))))

# --- couverture 2026-12 (vague 17) ---
C(Carte("snep-t-oed1", "259-08", "mecanismes", "Œdèmes du syndrome néphrotique", "match", 5,
    "Œdèmes néphrotiques : théorie ?",
    ["Appariement"],
    ["Deux mécanismes", "Volémie"],
    "Physiopathologie",
    "Deux mécanismes coexistent. Théorie de l’underfill : hypoalbuminémie → baisse de la pression oncotique → fuite vers l’interstitium → hypovolémie → activation du système rénine-angiotensine-aldostérone. Théorie de l’overfill : rétention primitive de sodium par le tubule collecteur (activation du canal ENaC par des protéases filtrées, plasmine).",
    CUEN, saisie=appariement(("Baisse de pression oncotique", "Underfill"), ("Rétention primitive de sodium", "Overfill"), ("Plasmine filtrée", "Activation d’ENaC"))))

# --- couverture 2026-12 (vague 20) ---
C(Carte("snep-l-phy1", "259-05", "mecanismes", "Physiopathologie du syndrome néphrotique", "match", 4,
    "Anomalie et mécanisme : appariez.",
    ["Appariement"],
    ["Glomérule", "Protéinurie"],
    "Mécanismes",
    "L’atteinte de la barrière de filtration glomérulaire laisse passer l’albumine, perdue dans les urines : hypoalbuminémie et œdèmes. Hypercoagulabilité : perte urinaire de l’antithrombine (de petite taille) et synthèse hépatique accrue des facteurs de coagulation de haut poids moléculaire (fibrinogène). Risque infectieux par perte des IgG. Hypocalcémie totale liée à l’hypoalbuminémie (calcium ionisé normal).",
    CUEN, saisie=appariement(("Thrombose", "Perte d’antithrombine"), ("Infections", "Perte urinaire d’IgG"), ("Hypocalcémie totale", "Hypoalbuminémie"), ("Hyperfibrinogénémie", "Synthèse hépatique accrue"))))

# --- couverture 2026-12 (vague 22) ---
C(Carte("snep-c-eva1", "259-06", "maladies", "Néphrose de l’enfant", "truefalse", 3,
    "Néphrose de l’enfant : biopsie et rechutes, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Corticoïdes", "Pédiatrie"],
    "Évaluation",
    "Chez l’enfant de 1 à 10 ans, syndrome néphrotique pur : lésions glomérulaires minimes présumées, corticothérapie sans biopsie ; corticorésistance après 4 semaines (et 3 bolus de méthylprednisolone) : biopsie ; rechutes chez environ 2 enfants sur 3.",
    PNDS, saisie=vrai_faux("V Enfant 1-10 ans : pas de biopsie initiale | Enfant 1-10 ans : biopsie avant corticoïdes", "V Rechutes chez ≈ 2 enfants sur 3 | Rechutes chez ≈ 1 enfant sur 50", "V Corticorésistance : biopsie | Corticorésistance : arrêt de tout traitement")))
C(Carte("snep-c-eva3", "259-06", "biologie", "Bilan du syndrome néphrotique de l’adulte", "multiple", 3,
    "Syndrome néphrotique de l’adulte : examens d’orientation étiologique ?",
    ["Électrophorèse des protéines", "Anticorps anti-PLA2R", "Biopsie rénale"],
    ["Glomérule", "Cause"],
    "Bilan",
    "Chez l’adulte : électrophorèse et immunofixation, anticorps anti-PLA2R, sérologies VHB-VHC-VIH, anticorps antinucléaires, glycémie, puis biopsie rénale le plus souvent.",
    KDIGO, saisie=multiple("+Électrophorèse des protéines", "+Anticorps anti-PLA2R", "+Biopsie rénale", "Cytologie urinaire", "Scintigraphie rénale")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("snep-n2-phy1", "259-01", "seuils", "Protéinurie physiologique", "unique", 3,
    "Protéinurie physiologique de l’adulte : seuil ?",
    ["< 150 mg/24 h"],
    ["Urine", "Normal"],
    "Seuil",
    "Protéinurie physiologique < 150 mg/24 h (rapport protéinurie/créatininurie < 0,2 g/g), essentiellement faite de protéine de Tamm-Horsfall sécrétée par les tubules ; albuminurie normale < 30 mg/24 h. Chez l’enfant, seuil rapporté à la surface ou au poids.",
    CUEN, saisie=unique("+< 150 mg/24 h", "< 500 mg/24 h", "< 1 g/24 h", "< 3 g/24 h")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("snep-r2-sym1", "259-09", "prises-en-charge", "Syndrome néphrotique : traitement symptomatique", "truefalse", 3,
    "Traitement symptomatique du syndrome néphrotique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Œdèmes"],
    "Symptomatique",
    "Traitement symptomatique : régime peu salé, diurétiques, IEC ou ARA2 antiprotéinuriques, statine, anticoagulation préventive selon le risque (risque thrombotique accru quand l’albuminémie baisse, < 20-25 g/L), apports protidiques normaux (pas de restriction protidique sévère). Pas de perfusion d’albumine en routine.",
    CUEN, saisie=vrai_faux("V Apports protidiques normaux | Régime hyperprotidique", "V Pas d’albumine en routine | Albumine à chaque bilan", "V Anticoagulation selon l’albuminémie | Anticoagulation exclue")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("snep-s2-eti1", "259-11", "etiologies", "Syndrome néphrotique : causes", "match", 3,
    "Associer chaque glomérulopathie à un contexte évocateur.",
    ["Appariement"],
    ["Rein", "Protéinurie"],
    "Étiologies",
    "Causes primitives : lésions glomérulaires minimes (enfant), hyalinose segmentaire et focale, glomérulonéphrite extramembraneuse (anticorps anti-PLA2R). Causes secondaires : diabète, amylose (AA compliquant les inflammations chroniques et la fièvre méditerranéenne familiale ; AL et myélome), lupus, cancers solides (extramembraneuse), médicaments, infections.",
    CUEN, saisie=appariement(("Enfant de 3 ans", "Lésions glomérulaires minimes"), ("Fièvre méditerranéenne familiale", "Amylose AA"), ("Anticorps anti-PLA2R", "Glomérulonéphrite extramembraneuse"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("snep-u2-bio1", "259-10", "biologie", "Enquête étiologique d’un syndrome néphrotique", "truefalse", 3,
    "Enquête étiologique d’un syndrome néphrotique de l’adulte : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Glomérule", "Protéinurie"],
    "Bilan",
    "Enquête étiologique : électrophorèse, recherche d’un clone par immunofixation et chaînes légères libres sériques, anticorps anti-PLA2R (glomérulopathie extramembraneuse), sérologies VHB, VHC, VIH, AAN, complément. Biopsie rénale chez l’adulte ; pas de biopsie si lésions glomérulaires minimes probables chez l’enfant (corticosensible). Une amylose prouvée sur un autre site dispense souvent de la biopsie rénale.",
    CUEN, saisie=vrai_faux("V Anti-PLA2R pour la glomérulopathie extramembraneuse | Anti-PLA2R pour la néphropathie à IgA", "V Biopsie non faite chez l’enfant corticosensible | Biopsie d’emblée chez l’enfant", "V Chaînes légères libres sériques dosées | Chaînes légères inutiles avant 60 ans")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("snep-z2-pu1", "259-01", "seuils", "Protéinurie physiologique en g/g", "unique", 2,
    "Rapport protéinurie/créatininurie physiologique, en g/g ?",
    ["< 0,15 g/g"],
    ["Urine", "Protéine"],
    "Seuil",
    "Protéinurie physiologique < 150 mg/24 h ou rapport protéinurie/créatininurie < 15 mg/mmol, soit ≈ 0,15 g/g (créatinine : 1 mmol ≈ 113 mg) ; essentiellement faite de protéine de Tamm-Horsfall (uromoduline) sécrétée par les tubules. Albuminurie normale < 30 mg/24 h ; albuminurie modérée 30-300 mg/24 h.",
    CUEN, saisie=unique("+< 0,15 g/g", "< 2 g/g", "< 3 g/g", "< 1,5 g/g")))
C(Carte("snep-z2-sn1", "259-04", "seuils", "Syndrome néphrotique en rapport", "unique", 3,
    "Syndrome néphrotique de l’enfant : rapport protéinurie/créatininurie ?",
    ["≥ 0,2 g/mmol"],
    ["Urine", "Albumine"],
    "Seuil",
    "Syndrome néphrotique : adulte protéinurie ≥ 3 g/24 h (RPC ≥ 0,3 g/mmol) et albuminémie < 30 g/L ; enfant : rapport protéinurie/créatininurie ≥ 0,2 g/mmol (200 mg/mmol) et albuminémie < 30 g/L, pur évocateur de lésions glomérulaires minimes. Impur si au moins un élément s’associe : hématurie, HTA, insuffisance rénale organique.",
    CUEN, saisie=unique("+≥ 0,2 g/mmol", "≥ 2 g/mmol", "≥ 0,02 g/mmol", "≥ 20 g/mmol")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("snep-a3-comp1", "259-07", "complications", "Syndrome néphrotique : complications aiguës", "multiple", 2,
    "Syndrome néphrotique : complications aiguës vasculaires, infectieuses, rénales ?",
    ["Thrombose de la veine rénale", "Péritonite à pneumocoque", "Nécrose tubulaire"],
    ["Protéinurie", "Œdèmes"],
    "Aiguës",
    "Complications aiguës : thromboses (veine rénale, embolie pulmonaire), infections à germes encapsulés (fuite d’IgG et de facteurs du complément ; une crise de douleur abdominale fébrile est à évoquer comme une péritonite à pneumocoque), insuffisance rénale aiguë fonctionnelle ou par nécrose tubulaire. Chroniques : athérome, dénutrition, fonte musculaire et effets de la corticothérapie.",
    CUEN, saisie=multiple("+Thrombose de la veine rénale", "+Péritonite à pneumocoque", "+Nécrose tubulaire", "Hypercalcémie", "Polyglobulie")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("snep-c3-sec1", "259-11", "etiologies", "Syndrome néphrotique : causes secondaires", "multiple", 2,
    "Syndrome néphrotique : causes secondaires ?",
    ["Diabète", "Cancers solides", "Lupus"],
    ["Glomérule", "Œdème"],
    "Causes",
    "Causes primitives : lésions glomérulaires minimes (enfant), hyalinose segmentaire et focale, glomérulonéphrite extramembraneuse idiopathique ; causes secondaires : diabète, amylose (l’amylose AA complique les inflammations chroniques, AL les gammapathies), lupus, cancers solides (extramembraneuse), hémopathies (lymphome de Hodgkin et lésions minimes), infections (VHB, VHC, VIH), médicaments (AINS).",
    CUEN, saisie=multiple("+Diabète", "+Cancers solides", "+Lupus", "Pyélonéphrite aiguë", "Cystite")))
C(Carte("snep-c3-thr1", "259-09", "complications", "Syndrome néphrotique : thrombose", "unique", 2,
    "Syndrome néphrotique : facteur majeur du risque thrombotique ?",
    ["Albuminémie basse"],
    ["Albumine", "Thrombose"],
    "Facteur",
    "Traitement symptomatique : restriction sodée, diurétiques (perte de poids progressive), IEC ou ARA2 (baisse de la protéinurie), statine, pas de restriction protidique sévère ; le risque thrombotique augmente quand l’albuminémie baisse (< 20-25 g/L) : anticoagulation préventive selon le risque.",
    CUEN, saisie=unique("+Albuminémie basse", "Créatinine normale", "Hématurie microscopique", "Natrémie élevée")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("snep-f3-prot1", "259-01", "biologie", "Protéinurie : bandelette", "unique", 2,
    "Bandelette urinaire : protéine principalement détectée ?",
    ["Albumine"],
    ["Rein", "Urines"],
    "Détection",
    "Protéinurie physiologique < 150 mg/24 h (rapport protéinurie/créatininurie < 15 mg/mmol), albuminurie < 30 mg/24 h ; protéine majoritaire : uromoduline (Tamm-Horsfall) ; la bandelette détecte surtout l’albumine (seuil ≈ 0,3 g/L) et pas les chaînes légères : confirmer par dosage quantitatif sur échantillon (rapport) ou sur 24 h, puis électrophorèse.",
    CUEN, saisie=unique("+Albumine", "Chaînes légères libres", "Uromoduline", "Bêta-2-microglobuline")))
C(Carte("snep-f3-cpl1", "259-07", "prises-en-charge", "Syndrome néphrotique : prévention des thromboses", "unique", 3,
    "Syndrome néphrotique : anticoagulation préventive si albuminémie ?",
    ["Inférieure à 20-25 g/L"],
    ["Rein", "Thrombose"],
    "Seuil",
    "Complications du syndrome néphrotique : aiguës (thromboses veineuses et artérielles, dont thrombose de la veine rénale ; infections à pneumocoque : péritonite de l’enfant ; IRA fonctionnelle), chroniques (athérome, dénutrition, hypothyroïdie par fuite) ; prévention : anticoagulation préventive discutée si albuminémie < 20-25 g/L (GEM surtout), vaccination antipneumococcique.",
    PNDS, saisie=unique("+Inférieure à 20-25 g/L", "Inférieure à 40 g/L", "Supérieure à 35 g/L quel que soit le type", "Inférieure à 5 g/L")))
C(Carte("snep-f3-def1", "259-04", "signes", "Syndrome néphrotique : œdèmes", "multiple", 1,
    "Syndrome néphrotique : caractéristiques des œdèmes ?",
    ["Blancs et mous", "Prenant le godet", "Déclives"],
    ["Rein", "Œdème"],
    "Œdèmes",
    "Syndrome néphrotique : protéinurie ≥ 3 g/24 h (enfant ≥ 50 mg/kg/j ou rapport ≥ 0,2 g/mmol) et albuminémie < 30 g/L ; œdèmes blancs, mous, indolores, prenant le godet, déclives (chevilles, lombes chez l’alité), palpébraux le matin, parfois anasarque ; impur si hématurie, HTA, insuffisance rénale organique.",
    CUEN, saisie=multiple("+Blancs et mous", "+Prenant le godet", "+Déclives", "Rouges et douloureux", "Chauds et inflammatoires")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("snep-i3-sym1", "259-09", "prises-en-charge", "Syndrome néphrotique : traitement symptomatique", "truefalse", 2,
    "Œdèmes néphrotiques, sel, protéines et IEC : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Œdèmes"],
    "Symptomatique",
    "Traitement symptomatique du syndrome néphrotique : restriction sodée, diurétiques, IEC ou ARA2 pour la baisse de la protéinurie (sauf hypovolémie), statine, pas de restriction protidique sévère ; anticoagulation préventive discutée si albuminémie < 20-25 g/L chez l’adulte, selon le risque.",
    CUEN, saisie=vrai_faux("V Restriction sodée | Apports sodés augmentés", "V IEC pour baisser la protéinurie | IEC contre-indiqués en règle", "F Restriction protidique sévère | Pas de restriction protidique sévère")))
C(Carte("snep-i3-cau1", "259-11", "etiologies", "Syndrome néphrotique : causes", "match", 3,
    "Associer chaque syndrome néphrotique à son contexte",
    ["Appariement"],
    ["Rein", "Œdèmes"],
    "Causes",
    "Causes primitives : lésions glomérulaires minimes, hyalinose segmentaire et focale, glomérulonéphrite extramembraneuse ; causes secondaires : diabète (première cause de protéinurie néphrotique), amylose AA (inflammations chroniques, fièvre méditerranéenne familiale), amylose AL (gammapathie), lupus, médicaments, infections.",
    CUEN, saisie=appariement(("Amylose AA", "Fièvre méditerranéenne familiale"), ("Amylose AL", "Gammapathie monoclonale"), ("Néphropathie diabétique", "Première cause de protéinurie néphrotique"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("snep-m3-prt1", "259-01", "seuils", "Protéinurie physiologique", "truefalse", 2,
    "Protéinurie physiologique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Urine", "Protéine"],
    "Physiologique",
    "Protéinurie physiologique < 150 mg/24 h, soit un rapport protéinurie/créatininurie < 15 mg/mmol (ou < 0,2 g/g), essentiellement faite de protéine de Tamm-Horsfall sécrétée par les tubules ; seuil de la bandelette ≈ 0,3 g/L (elle détecte l’albumine et pas les chaînes légères) ; confirmer par dosage quantitatif sur échantillon puis électrophorèse ; chez l’enfant, seuil rapporté à la surface.",
    CUEN, saisie=vrai_faux("V Tamm-Horsfall d’origine tubulaire | Tamm-Horsfall d’origine glomérulaire", "V Bandelette insensible aux chaînes légères | Bandelette très sensible aux chaînes légères", "F Rapport < 150 mg/mmol | Rapport < 15 mg/mmol")))
C(Carte("snep-m3-sn1", "259-04", "seuils", "Syndrome néphrotique : définition", "truefalse", 2,
    "Définition du syndrome néphrotique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rein", "Œdème"],
    "Définition",
    "Syndrome néphrotique : protéinurie > 3 g/24 h chez l’adulte (rapport protéinurie/créatininurie ≥ 0,3 g/mmol ; chez l’enfant ≥ 0,2 g/mmol), albuminémie < 30 g/L ; œdèmes blancs, mous, indolores, déclives (chevilles, lombes chez l’alité, palpébraux le matin) ; pur ou impur si associé à une hématurie, une HTA ou une insuffisance rénale organique ; pur chez l’enfant : évocateur de lésions glomérulaires minimes.",
    CUEN, saisie=vrai_faux("V Albuminémie < 30 g/L | Albuminémie < 45 g/L", "V Impur si hématurie | Impur si œdèmes", "F Œdèmes rouges douloureux | Œdèmes blancs indolores")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("snep-s3-def1", "259-06", "seuils", "Syndrome néphrotique : définition", "unique", 2,
    "Syndrome néphrotique de l’adulte : définition biologique ?",
    ["Protéinurie > 3 g/24 h, albumine < 30 g/L"],
    ["Rein", "Protéines"],
    "Définition",
    "Syndrome néphrotique : protéinurie > 3 g/24 h (ou > 300 mg/mmol de créatinine) et albuminémie < 30 g/L ; impur si HTA, hématurie ou insuffisance rénale organique ; orientation étiologique : sérologies, électrophorèse, anticorps anti-PLA2R, cytologie urinaire, puis biopsie rénale chez l’adulte.",
    CUEN, saisie=unique("+Protéinurie > 3 g/24 h, albumine < 30 g/L", "Protéinurie > 0,5 g/24 h avec hématurie microscopique", "Hématurie et HTA", "Créatinine > 150 µmol/L")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-259-01", "259-02", "seuils", "Protéinurie", "unique", 5,
    "Albuminurie sévère (A3) : seuil du rapport à la créatininurie ?",
    ["> 30 mg/mmol"],
    ["KDIGO", "Équivaut à 300 mg/24 h"],
    "Repère",
    "A1 < 3, A2 3 à 30, A3 > 30 mg/mmol.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+> 30 mg/mmol", "> 3 mg/mmol", "> 10 mg/mmol", "> 100 mg/mmol")))
C(Carte("v70-259-02", "259-02", "signes", "Protéinurie", "unique", 4,
    "Protéinurie transitoire de l’adulte jeune : cause bénigne fréquente ?",
    ["Effort intense"],
    ["Fièvre aussi", "Contrôle à distance"],
    "Sémiologie",
    "Effort, fièvre, infection urinaire, orthostatisme : protéinurie intermittente bénigne.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Effort intense", "Jeûne prolongé", "Repos au lit", "Repas gras")))
C(Carte("v70-259-03", "259-03", "biologie", "Protéinurie", "unique", 5,
    "Bandelette négative mais protéinurie à 2 g/24 h : que suspecter ?",
    ["Chaînes légères d’immunoglobuline"],
    ["Myélome", "Colorimétrie"],
    "Biologie",
    "La bandelette ne détecte que l’albumine : pensez au myélome à chaînes légères.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Chaînes légères d’immunoglobuline", "Albuminurie orthostatique", "Erreur de péremption fréquente", "Urines trop concentrées")))
C(Carte("v70-259-04", "259-03", "biologie", "Protéinurie", "unique", 5,
    "Électrophorèse urinaire : plus de 80 % d’albumine, quelle origine ?",
    ["Glomérulaire sélective"],
    ["Lésions minimes", "Charges négatives"],
    "Biologie",
    "Protéinurie sélective : albumine > 80 %, typique des lésions glomérulaires minimes.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Glomérulaire sélective", "Tubulaire proximale", "De surcharge plasmatique", "Vésicale")))
C(Carte("v70-259-05", "259-03", "biologie", "Protéinurie", "unique", 5,
    "Protéines de bas poids moléculaire dans l’urine : quel segment est lésé ?",
    ["Tube proximal"],
    ["β2-microglobuline", "Réabsorption"],
    "Biologie",
    "La β2-microglobuline filtrée n’est plus réabsorbée par le tube proximal.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Tube proximal", "Glomérule et mésangium", "Tube collecteur", "Vessie et uretère")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-259-06", "259-02", "mecanismes", "Protéinurie", "unique", 6,
    "Protéinurie orthostatique : quand disparaît-elle ?",
    ["En position couchée"],
    ["Adolescent", "Urines du matin"],
    "Mécanisme",
    "Elle est bénigne et cède en général avant 20 ans.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+En position couchée", "En position debout", "Pendant l’effort", "La journée")))
C(Carte("v70-259-07", "259-02", "seuils", "Protéinurie", "unique", 5,
    "Protéinurie : au-delà de quel débit évoque-t-elle une origine glomérulaire ?",
    ["1 g/j"],
    ["Albumine majoritaire", "Ponction-biopsie"],
    "Seuil",
    "En dessous, avec peu d’albumine, penser tubulaire.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+1 g/j", "0,05 g/j", "0,1 g/j", "20 g/j")))
C(Carte("v70-259-08", "259-07", "medicaments", "Syndrome néphrotique", "unique", 6,
    "Syndrome néphrotique : quelle classe réduit la protéinurie ?",
    ["IEC"],
    ["Pression intraglomérulaire", "Sartan possible"],
    "Traitement",
    "Associer régime sans sel, diurétique de l’anse et statine si prolongé.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+IEC", "Bêtabloquant", "Inhibiteur calcique", "Diurétique thiazidique")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-259-09", "259-03", "biologie", "Protéinurie", "unique", 6,
    "Protéinurie orthostatique : quel échantillon d’urine est négatif ?",
    ["Celui du lever"],
    ["Adolescent longiligne", "Bénigne"],
    "Biologie",
    "Elle disparaît après 20 ans.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Celui du lever", "Celui du soir", "Celui d’après sport", "Celui de midi")))
C(Carte("v70-259-10", "259-03", "etiologies", "Protéinurie", "unique", 7,
    "Protéinurie transitoire : quelle situation banale en est la cause ?",
    ["Fièvre ou effort"],
    ["À recontrôler à distance", "< 1 g/j"],
    "Étiologie",
    "Une insuffisance cardiaque poussée peut aussi l’expliquer.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Fièvre ou effort", "Lecture prolongée", "Jeûne court", "Régime sans gluten")))
C(Carte("v70-259-11", "259-04", "maladies", "Syndrome néphrotique", "unique", 6,
    "Syndrome néphrotique de l’adulte noir : quelle lésion domine ?",
    ["Hyalinose segmentaire"],
    ["Gène APOL1", "HTA fréquente"],
    "Diagnostic",
    "Forme secondaire possible : obésité, VIH, réduction néphronique.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Hyalinose segmentaire", "Glomérulonéphrite à croissants", "Maladie de Berger", "Néphrite lupique")))
C(Carte("v70-259-12", "259-07", "complications", "Syndrome néphrotique", "unique", 7,
    "Néphrotique, douleur lombaire, hématurie, LDH hautes : quelle complication ?",
    ["Thrombose veineuse rénale"],
    ["Hypercoagulabilité", "Antithrombine urinaire"],
    "Repère",
    "Fuite d’antithrombine et foie stimulé.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Thrombose veineuse rénale", "Colique néphrétique", "Hydronéphrose", "Kyste")))
C(Carte("v70-259-13", "259-07", "mecanismes", "Syndrome néphrotique", "unique", 7,
    "Syndrome néphrotique : contre quel germe vacciner en priorité ?",
    ["Pneumocoque"],
    ["Perte d’IgG", "Péritonite primitive"],
    "Microbiologie",
    "Éviter les vaccins vivants sous corticoïdes forts.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Pneumocoque", "Tétanos", "Fièvre jaune", "Zona")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-259-14", "259-03", "biologie", "Protéinurie", "unique", 7,
    "Rapport protéinurie/créatininurie : à combien de g/24 h équivaut 100 mg/mmol ?",
    ["1 g"],
    ["Créatininurie ≈ 10 mmol/j", "Échantillon unique"],
    "Repère",
    "Normale : moins de 15 mg/mmol.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+1 g", "10 g", "0,1 g", "5 g")))
C(Carte("v70-259-15", "259-06", "biologie", "Syndrome néphrotique", "unique", 7,
    "Glomérulonéphrite extramembraneuse, anti-PLA2R négatifs après 65 ans : que rechercher ?",
    ["Cancer"],
    ["Poumon, côlon, prostate", "Glomérulopathie secondaire"],
    "Biologie",
    "Le lupus et l’hépatite B sont d’autres causes.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Cancer", "Infection urinaire", "Goutte", "Hypothyroïdie")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-259-16", "259-01", "biologie", "Protéinurie", "unique", 7,
    "Adolescent, protéinurie le jour mais absente au réveil : quel nom ?",
    ["Orthostatique"],
    ["Disparaît avant 20 ans", "Allongé : négative"],
    "Biologie",
    "Recueil fractionné nuit et jour.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Orthostatique", "De Bence-Jones", "De surcharge", "Glomérulaire")))
C(Carte("v70-259-17", "259-02", "sante-publique", "Protéinurie", "unique", 7,
    "Protéinurie : combien de fois confirmer avant de conclure ?",
    ["2 fois sur 3 mois"],
    ["Hors fièvre et effort", "Échantillon du matin"],
    "Délai",
    "Rapport sur créatininurie.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+2 fois sur 3 mois", "1 fois", "10 fois", "Chaque semaine d’un an")))
C(Carte("v70-259-18", "259-04", "signes", "Syndrome néphrotique", "unique", 7,
    "Syndrome néphrotique : quel aspect ont les urines ?",
    ["Mousseuses"],
    ["Riches en protéines", "Depuis quelques semaines"],
    "Sémiologie",
    "Signe rapporté spontanément.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Mousseuses", "Fluorescentes", "Laiteuses", "Noires")))
C(Carte("v70-259-19", "259-06", "biologie", "Syndrome néphrotique", "unique", 7,
    "Syndrome néphrotique : quelle protéine perdue favorise la thrombose ?",
    ["Antithrombine"],
    ["Fuite urinaire", "Veine rénale"],
    "Biologie",
    "Risque majeur si albumine < 20 g/L.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Antithrombine", "Fibrinogène", "Facteur VIII", "Prothrombine")))
C(Carte("v70-259-20", "259-06", "imagerie", "Syndrome néphrotique", "unique", 7,
    "Biopsie rénale : quel examen d’imagerie auparavant ?",
    ["Échographie des reins"],
    ["Taille et symétrie", "Hydronéphrose exclue"],
    "Exploration",
    "Coagulation et tension contrôlées aussi.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Échographie des reins", "Doppler des artères du rein", "Scintigraphie osseuse", "Coronarographie")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-259-21", "259-05", "biologie", "Syndrome néphrotique", "unique", 7,
    "Syndrome néphrotique : que devient le cholestérol ?",
    ["Il augmente"],
    ["Synthèse hépatique accrue", "LDL"],
    "Biologie",
    "Statine si durable.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Il augmente", "Il chute de moitié", "Il reste normal", "Il disparaît")))
C(Carte("v70-259-22", "259-08", "signes", "Syndrome néphrotique", "unique", 7,
    "Œdèmes néphrotiques : quel aspect au doigt ?",
    ["Mous, prenant le godet"],
    ["Déclives, bilatéraux", "Matin : paupières"],
    "Sémiologie",
    "Régime sans sel.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Mous, prenant le godet", "Durs, élastiques", "Rouges, chauds", "Bleus, douloureux")))
C(Carte("v71-259-01", "259-01", "mecanismes", "Protéine normale", "unique", 7,
    "Quelle protéine compose surtout la petite protéinurie normale ?",
    ["Uromoduline"],
    ["Tamm-Horsfall", "Sécrétée par le tubule"],
    "Protéine",
    "Moins de 150 mg par jour au total chez l’adulte.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Uromoduline", "Albumine", "Hémoglobine", "Myoglobine")))
C(Carte("v71-259-02", "259-01", "maladies", "Protéinurie du debout", "unique", 5,
    "Comment appelle-t-on la protéinurie qui disparaît en position couchée ?",
    ["Orthostatique"],
    ["Adolescent longiligne", "Bénigne"],
    "Nom",
    "Elle s’efface après 20 ans. On compare urines du lever et du soir.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Orthostatique", "Glomérulaire", "Tubulaire", "De surcharge")))
C(Carte("v71-259-03", "259-01", "biologie", "Fuite du néphrotique", "unique", 3,
    "Quelle protéine du plasma fuit surtout dans un syndrome néphrotique ?",
    ["Albumine"],
    ["Œdèmes", "Barrière glomérulaire perméable"],
    "Protéine",
    "Son taux sanguin tombe sous 30 g/L.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Albumine", "Hémoglobine", "Myoglobine", "Collagène")))
C(Carte("v71-259-04", "259-06", "biologie", "Le foie compense", "unique", 2,
    "Protéinurie massive : que montre le bilan lipidique ?",
    ["Hypercholestérolémie"],
    ["Synthèse hépatique accrue", "Statine si durable"],
    "Anomalie",
    "Elle régresse avec la rémission.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Hypercholestérolémie", "Hypotriglycéridémie", "HDL très élevé seul", "Bilan normal")))
C(Carte("v71-259-05", "259-06", "etiologies", "Les anticorps manquent à l’appel", "unique", 4,
    "GEM à 70 ans sans anti-PLA2R : quelle maladie associée faut-il dépister ?",
    ["Cancer"],
    ["Poumon, côlon, prostate", "Lupus chez la jeune femme"],
    "Maladie",
    "Un scanner et des dépistages adaptés à l’âge sont faits.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Cancer", "Diabète", "Hypertension", "Goutte")))
C(Carte("v71-259-06", "259-06", "mecanismes", "La fuite qui coagule", "unique", 4,
    "Phlébite pendant une néphrose : quel anticoagulant naturel part dans les urines ?",
    ["Antithrombine"],
    ["Cofacteur de l’héparine", "Albumine sous 20 g/L"],
    "Protéine",
    "Son déficit réduit aussi l’effet de l’héparine.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Antithrombine", "Fibrinogène", "Facteur V", "Facteur VIII")))
C(Carte("v71-259-07", "259-06", "imagerie", "Deux reins, bonne taille", "unique", 2,
    "Avant de ponctionner un rein : quelle image demander ?",
    ["Échographie des reins"],
    ["Rein unique", "Kystes"],
    "Imagerie",
    "Elle vérifie la taille et l’absence de rein unique.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Échographie des reins", "Scanner du rein", "Scintigraphie osseuse", "TEP-scanner")))
C(Carte("v71-259-08", "259-05", "biologie", "Les graisses s’envolent", "unique", 2,
    "Hypoalbuminémie par fuite rénale : dans quel sens évolue le LDL ?",
    ["Il augmente"],
    ["Réponse hépatique", "Risque vasculaire"],
    "Sens",
    "Le foie fabrique plus de lipoprotéines.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Il augmente", "Il s’effondre", "Il reste stable", "Il disparaît")))
C(Carte("v71-259-09", "259-06", "seuils", "Deux chiffres pour un nom", "unique", 1,
    "Œdèmes blancs et mous : quel couple biologique affirme une néphrose de l’adulte ?",
    ["Protéinurie > 3 g/24 h, hypoalbuminémie"],
    ["Prise de poids", "Urines mousseuses"],
    "Seuils",
    "Les œdèmes sont fréquents mais n’entrent pas dans la définition.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Protéinurie > 3 g/24 h, hypoalbuminémie", "Protéinurie < 1 g/24 h, hématurie", "Protéinurie > 3 g/24 h, albuminémie normale", "Protéinurie > 0,5 g/24 h, hypertension")))
C(Carte("v71-259-10", "259-11", "etiologies", "Un cancer derrière la protéinurie", "unique", 3,
    "Lésions glomérulaires minimes à 25 ans, prurit, ganglions : quelle maladie associée ?",
    ["Lymphome de Hodgkin"],
    ["Fièvre et sueurs", "Médiastin à l’imagerie"],
    "Maladie",
    "Le syndrome néphrotique peut précéder les ganglions de plusieurs mois.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Lymphome de Hodgkin", "Myélome multiple", "Leucémie myéloïde chronique", "Cancer du rein")))
C(Carte("v71-259-11", "259-11", "etiologies", "Le prix de l’inflammation", "unique", 2,
    "Inflammation chronique de vingt ans, gros reins, protéinurie massive : quelle complication ?",
    ["Amylose AA"],
    ["Dépôts rouge Congo", "Biopsie salivaire possible"],
    "Complication",
    "La protéine SAA s’accumule dans les tissus.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Amylose AA", "Néphropathie à IgA", "Amylose AL", "Glomérulonéphrite aiguë")))
C(Carte("v71-259-12", "259-03", "biologie", "Sans bidon de 24 heures", "unique", 1,
    "Bandelette à deux croix : comment chiffrer sans recueil des 24 heures ?",
    ["Rapport P/C sur échantillon"],
    ["Urines du matin de préférence", "Résultat en g/g ou mg/mmol"],
    "Méthode",
    "Les urines du matin sont préférables.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Rapport P/C sur échantillon", "Densité urinaire", "Clairance de l’inuline", "Ionogramme urinaire")))
C(Carte("v71-259-13", "259-03", "etiologies", "Une fuite presque pure", "unique", 2,
    "Tracé urinaire composé d’albumine à 90 % : à quel type de fuite correspond-il ?",
    ["Glomérulaire sélective"],
    ["Lésions glomérulaires minimes", "Syndrome néphrotique pur"],
    "Type",
    "Les lésions minimes en sont l’exemple.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Glomérulaire sélective", "Tubulaire", "De surcharge", "Glomérulaire non sélective")))
C(Carte("v71-259-14", "259-03", "etiologies", "Réabsorption en panne", "unique", 2,
    "β2-microglobuline urinaire élevée : quelle partie du néphron ne réabsorbe plus ?",
    ["Tube proximal"],
    ["Syndrome de Fanconi possible", "Glycosurie associée"],
    "Segment",
    "Il réabsorbe normalement ces petites protéines filtrées.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Tube proximal", "Anse de Henle", "Tube collecteur", "Glomérule")))
C(Carte("v71-259-15", "259-03", "biologie", "Debout, ça fuit", "unique", 1,
    "Adolescent longiligne, bandelette positive le soir : quelles urines sont indemnes ?",
    ["Le premier du matin"],
    ["Position couchée", "Bénigne, avant 20 ans"],
    "Échantillon",
    "La position couchée fait disparaître l’anomalie.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Le premier du matin", "Le dernier du soir", "Celui de midi", "Celui d’après le sport")))
C(Carte("v71-259-16", "259-03", "etiologies", "Une croix sans lendemain", "unique", 1,
    "Bandelette positive un jour, négative la semaine suivante : quelles causes bénignes ?",
    ["Fièvre ou effort"],
    ["À répéter après guérison", "Rein normal"],
    "Causes",
    "On refait la mesure quinze jours plus tard.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Fièvre ou effort", "Diabète ou amylose", "Myélome ou lupus", "Hypertension ou goutte")))
C(Carte("v71-259-17", "259-03", "seuils", "Convertir sans calculette", "unique", 2,
    "Protéinurie à 100 mg/mmol de créatinine : quelle quantité par jour cela représente-t-il ?",
    ["1 g"],
    ["Équivalence avec le recueil de 24 heures", "Syndrome néphrotique à 300 mg/mmol"],
    "Quantité",
    "Trois fois plus définit le syndrome néphrotique.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+1 g", "100 mg", "10 g", "0,1 g")))
C(Carte("v71-259-18", "259-03", "biologie", "Trier les protéines", "unique", 2,
    "Fuite glomérulaire ou tubulaire à la bandelette positive : quel examen fait la part ?",
    ["Électrophorèse des protéines urinaires"],
    ["Albumine majoritaire ou non", "Seconde étape après la quantification"],
    "Examen",
    "Une prédominance d’albumine oriente vers le glomérule.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Électrophorèse des protéines urinaires", "Bandelette urinaire", "Uroculture", "Créatininurie des 24 heures")))
C(Carte("v71-259-19", "259-04", "maladies", "Des jambes gonflées et un caillot", "unique", 2,
    "Œdèmes blancs, albumine effondrée et thrombose veineuse : quel syndrome évoquer ?",
    ["Syndrome néphrotique"],
    ["Bandelette à quatre croix de protéines", "Cholestérol élevé"],
    "Syndrome",
    "La fuite urinaire d’antithrombine favorise les thromboses.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Syndrome néphrotique", "Syndrome néphritique aigu", "Syndrome hépatorénal", "Syndrome cave supérieur")))
C(Carte("v71-259-20", "259-04", "mecanismes", "Au microscope, une partie seulement", "unique", 3,
    "Protéinurie massive chez un obèse ou un patient VIH : quelle lésion glomérulaire attendre ?",
    ["Hyalinose segmentaire et focale"],
    ["Podocytes atteints", "Corticorésistance fréquente"],
    "Lésion",
    "Seuls certains glomérules, et une partie du floculus, sont touchés.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Hyalinose segmentaire et focale", "Dépôts mésangiaux d’IgA", "Glomérulonéphrite à croissants", "Prolifération endocapillaire aiguë")))
C(Carte("v71-259-21", "259-04", "seuils", "Un simple échantillon suffit", "unique", 3,
    "Enfant bouffi, trois croix à la bandelette : quel rapport protéinurie sur créatininurie confirme ?",
    ["≥ 0,2 g/mmol"],
    ["Recueil de 24 heures évité", "Albuminémie sous 30 g/L"],
    "Seuil",
    "Le recueil de 24 heures est évité chez le petit.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+≥ 0,2 g/mmol", "≥ 0,01 g/mmol", "≥ 0,05 g/mmol", "≥ 1,5 g/mmol")))
C(Carte("v71-259-22", "259-04", "signes", "Dans la cuvette", "unique", 1,
    "Protéinurie abondante : que peut remarquer le patient lui-même ?",
    ["Urines mousseuses"],
    ["Persiste après la chasse", "Sans douleur"],
    "Aspect",
    "L’albumine se comporte comme un savon.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Urines mousseuses", "Urines rouges", "Urines bleutées", "Urines laiteuses")))
C(Carte("v71-259-23", "259-02", "biologie", "Deux recueils concordants", "unique", 2,
    "Débit de protéines urinaires à 0,8 g/24 h, retrouvé deux fois : quelle interprétation ?",
    ["Protéinurie pathologique"],
    ["Au-dessus de 0,15 g/24 h", "Créatininémie à doser"],
    "Conclusion",
    "Un débit normal reste sous 0,15 g/24 h.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Protéinurie pathologique", "Protéinurie physiologique", "Protéinurie orthostatique", "Protéinurie transitoire")))
C(Carte("v71-259-24", "259-02", "signes", "Debout, puis allongé", "unique", 2,
    "Protéinurie de l’adolescent grand et mince : quand se négative-t-elle ?",
    ["En position couchée"],
    ["Urines du premier lever normales", "Hyperlordose fréquente"],
    "Moment",
    "Elle s’arrête après la puberté, sans séquelle.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+En position couchée", "En position debout", "Après un repas salé", "À la fin de la journée")))
C(Carte("v71-259-25", "259-02", "seuils", "Le tubule fuit peu", "unique", 3,
    "Néphropathie tubulo-interstitielle : sous quel débit reste en général la protéinurie ?",
    ["< 1 g/j"],
    ["Petites protéines à l’électrophorèse", "Peu d’albumine"],
    "Débit",
    "Au-delà, le glomérule est suspect.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+< 1 g/j", "< 4 g/j", "< 7 g/j", "< 10 g/j")))
C(Carte("v71-259-26", "259-02", "prises-en-charge", "Un seul bon résultat ne suffit pas", "unique", 2,
    "Albuminurie élevée chez un diabétique : comment la confirmer ?",
    ["2 fois sur 3 mois"],
    ["Variabilité d’un jour à l’autre", "Infection urinaire à écarter"],
    "Répétition",
    "La fièvre et l’hyperglycémie la font varier.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+2 fois sur 3 mois", "1 fois le jour même", "6 fois sur 2 ans", "10 fois sur 1 an")))
C(Carte("v71-259-27", "259-02", "prises-en-charge", "La veille du bocal", "unique", 2,
    "Avant de recontrôler une bandelette positive aux protéines : que faire éviter la veille ?",
    ["Effort intense"],
    ["Fausse alerte fréquente du sportif", "Contrôle à distance"],
    "Consigne",
    "Le marathonien a souvent une bandelette positive.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Effort intense", "Repas sans viande", "Prise de paracétamol", "Douche très chaude")))
C(Carte("v71-259-28", "259-10", "imagerie", "Pas d’aiguille chez l’enfant sage", "unique", 2,
    "Œdèmes et protéinurie à 4 ans, complément normal : faut-il ponctionner le rein ?",
    ["Non, sauf corticorésistance"],
    ["Lésions minimes probables", "Prednisone d’abord"],
    "Réponse",
    "La réponse aux corticoïdes fait le diagnostic.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Non, sauf corticorésistance", "Oui, avant tout corticoïde", "Oui, dès la première rechute", "Non, même après huit semaines d’échec")))
C(Carte("v71-259-29", "259-10", "imagerie", "La preuve est déjà ailleurs", "unique", 3,
    "Dépôts AL déjà typés sur une glande salivaire, néphrose : utilité d’un prélèvement du rein ?",
    ["Pas nécessaire"],
    ["Typage déjà fait", "Risque hémorragique"],
    "Utilité",
    "Le tissu périphérique suffit s’il permet le typage.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Pas nécessaire", "Obligatoire sous scanner", "À répéter chaque mois", "Urgente avant la dialyse")))
C(Carte("v71-259-30", "259-09", "medicaments", "Dilater l’artériole de sortie", "unique", 1,
    "Quels médicaments abaissent la pression intraglomérulaire et la fuite d’albumine ?",
    ["IEC ou ARA2"],
    ["Kaliémie à contrôler", "Dose maximale tolérée"],
    "Classe",
    "Ils dilatent l’artériole efférente du glomérule.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+IEC ou ARA2", "Inhibiteurs calciques ou alphabloquants", "Thiazidiques ou furosémide", "Bêtabloquants ou clonidine")))
C(Carte("v71-259-31", "259-09", "prises-en-charge", "Dégonfler sans vider", "unique", 2,
    "Syndrome néphrotique sous furosémide : quel objectif sur la balance ?",
    ["Perte de poids progressive"],
    ["Environ 0,5 à 1 kg par jour", "Sans hypovolémie"],
    "Objectif",
    "Une déplétion trop rapide favorise thrombose et insuffisance rénale.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Perte de poids progressive", "Retour au poids sec en un jour", "Poids stable", "Fonte de 4 kg par jour")))
C(Carte("v71-259-32", "259-09", "seuils", "Le sang qui caille", "unique", 3,
    "Extramembraneuse et risque de thrombose : sous quelle albuminémie anticoaguler ?",
    ["< 20-25 g/L"],
    ["Fuite d’antithrombine", "Thrombose des veines rénales redoutée"],
    "Albuminémie",
    "Le risque est le plus grand dans la glomérulonéphrite extramembraneuse.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+< 20-25 g/L", "< 40-45 g/L", "< 30-35 g/L", "< 5-10 g/L")))
C(Carte("v71-259-33", "259-07", "complications", "Un sang qui coagule", "unique", 2,
    "Syndrome néphrotique : quelle anomalie du sang annonce la thrombose ?",
    ["Albuminémie très basse"],
    ["Fuite d’antithrombine", "Veine rénale"],
    "Anomalie",
    "La glomérulonéphrite extramembraneuse y expose le plus.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Albuminémie très basse", "Cholestérol modérément haut", "Natrémie normale", "Hémoglobine normale")))
C(Carte("v71-259-34", "259-07", "seuils", "Le seuil de l’anticoagulant", "unique", 3,
    "Néphrotique alité : en dessous de quelle albuminémie prévenir les thromboses ?",
    ["Inférieure à 20-25 g/L"],
    ["HBPM ou AVK", "Selon le risque hémorragique"],
    "Seuil",
    "Mobilisation et correction d’une hypovolémie complètent la prévention.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Inférieure à 20-25 g/L", "Inférieure à 40-45 g/L", "Inférieure à 35-38 g/L", "Inférieure à 5-8 g/L")))
C(Carte("v71-259-35", "259-01", "biologie", "Née dans le tubule", "unique", 3,
    "Protéinurie physiologique : de quelle origine est la protéine de Tamm-Horsfall ?",
    ["Une origine tubulaire"],
    ["Uromoduline", "Cylindres hyalins"],
    "Origine",
    "Elle est la principale protéine urinaire du sujet sain.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Une origine tubulaire", "Une origine glomérulaire", "Une origine plasmatique", "Une origine prostatique")))
C(Carte("v71-259-36", "259-01", "biologie", "La bandelette aveugle", "unique", 2,
    "Protéinurie : à quelles protéines la bandelette est-elle insensible ?",
    ["Les chaînes légères"],
    ["Myélome", "Électrophorèse urinaire"],
    "Protéines",
    "Elle détecte surtout l’albumine.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Les chaînes légères", "L’albumine", "La transferrine", "Les lipoprotéines")))
C(Carte("v71-259-37", "259-08", "signes", "La trace qui reste", "unique", 7,
    "Rétention sodée d’origine rénale : comment sont les œdèmes à la palpation ?",
    ["Mous, prenant le godet"],
    ["Indolores", "Symétriques"],
    "Consistance",
    "Un lymphœdème ancien est au contraire induré.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Mous, prenant le godet", "Durs, sans godet", "Chauds et rouges", "Crépitants et tendus")))
C(Carte("v71-259-38", "259-07", "complications", "Des anticorps dans les urines", "unique", 5,
    "Syndrome néphrotique : quelle fuite urinaire favorise les infections ?",
    ["Celle d’immunoglobulines"],
    ["IgG basses", "Pneumocoque"],
    "Fuite",
    "La corticothérapie ajoute son propre risque.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Celle d’immunoglobulines", "Celle de sodium", "Celle d’antithrombine", "Celle de globules rouges")))
C(Carte("v71-259-39", "259-07", "prises-en-charge", "Une protection bactérienne", "unique", 5,
    "Syndrome néphrotique : quelle vaccination contre une bactérie est recommandée ?",
    ["Antipneumococcique"],
    ["Avec la grippe chaque année", "Germe encapsulé"],
    "Vaccination",
    "Les vaccins vivants sont évités sous immunosuppresseur.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Antipneumococcique", "Anticharbonneuse", "Anticholérique", "Antituberculeuse")))
C(Carte("v71-259-40", "259-07", "mecanismes", "Une thyroïde innocente", "unique", 5,
    "Néphrotique, T4 totale basse, TSH normale : quelle explication ?",
    ["Fuite de protéines porteuses"],
    ["TBG urinaire", "T4 libre normale"],
    "Explication",
    "Vitamine D et fer suivent le même chemin.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Fuite de protéines porteuses", "Atrophie de la thyroïde", "Surcharge en iode", "Panne de l’hypophyse")))
C(Carte("v71-259-41", "259-03", "biologie", "Couché, rien ne passe", "unique", 6,
    "Adolescent, protéinurie de l’après-midi : quel prélèvement négatif affirme l’orthostatisme ?",
    ["Celui du lever"],
    ["Urines formées couché", "Bénin, disparaît à l’âge adulte"],
    "Prélèvement",
    "La bandelette du soir, elle, est positive.",
    ("Collège universitaire des enseignants de néphrologie (CUEN) · Item 259", "https://www.cuen.fr"), saisie=unique("+Celui du lever", "Celui du coucher", "Celui d’après le sport", "Celui de midi")))
