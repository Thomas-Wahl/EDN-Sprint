"""Item 297 · Cancer de l’enfant : particularités épidémiologiques, diagnostiques et thérapeutiques."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

SFCE = ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org")
INCA = ("INCa · Les cancers de l’enfant et de l’adolescent, données épidémiologiques (registres nationaux)", "https://www.e-cancer.fr")
SFIPP = ("Société francophone d’imagerie pédiatrique et prénatale · Imagerie des tumeurs de l’enfant", "https://www.sfip-radiopediatrie.org")

LOT = Lot(items=[297], theme={297: "ped"}, icone={297: "onco"}, etiquette={297: "Cancers de l’enfant"})
C = LOT.cartes.append

C(Carte("kenf-epidemio", "297-01", "sante-publique", "Épidémiologie des cancers de l’enfant", "truefalse", 2,
    "Cancers de l’enfant : vrai ou faux ?",
    ["Rares, leucémies puis tumeurs cérébrales, survie environ 80 %"],
    ["Tumeurs embryonnaires", "Survie"],
    "Épidémiologie",
    "Les cancers de l’enfant sont rares (environ 1 700 nouveaux cas par an avant 15 ans et 800 chez les 15-17 ans en France, soit environ 1 enfant sur 440 avant 15 ans). Ils diffèrent de ceux de l’adulte : leucémies (environ 30 %), tumeurs du système nerveux central (environ 25 %), lymphomes, et tumeurs embryonnaires (neuroblastome, néphroblastome, rétinoblastome, hépatoblastome, médulloblastome) surtout avant 5 ans ; les carcinomes sont exceptionnels. La survie globale à 5 ans atteint environ 80 %, mais le cancer reste la première cause de décès par maladie de l’enfant après 1 an.",
    INCA, saisie=vrai_faux("V Les leucémies sont les cancers les plus fréquents de l’enfant | Les leucémies sont des cancers rares chez l’enfant", "V Les tumeurs cérébrales sont les tumeurs solides les plus fréquentes | Les tumeurs osseuses sont les tumeurs solides les plus fréquentes", "V Les tumeurs embryonnaires surviennent surtout avant 5 ans | Les tumeurs embryonnaires surviennent surtout à l’adolescence", "F Les carcinomes sont les cancers les plus fréquents de l’enfant | Les carcinomes sont rares chez l’enfant", "F La survie à 5 ans est inférieure à 30 % | La survie à 5 ans dépasse 80 %")))
C(Carte("kenf-predisposition", "297-02", "etiologies", "Prédispositions aux cancers de l’enfant", "match", 2,
    "Associe chaque prédisposition au cancer qu’elle favorise.",
    ["Trisomie 21 : leucémie ; NF1 : gliome des voies optiques ; Beckwith-Wiedemann : néphroblastome"],
    ["TP53", "RB1"],
    "Prédispositions",
    "Environ 10 % des cancers de l’enfant surviennent sur une prédisposition : syndrome de Li-Fraumeni (TP53 : sarcomes, tumeurs cérébrales, corticosurrénalomes), rétinoblastome héréditaire (RB1, risque d’ostéosarcome), neurofibromatose de type 1 (gliome des voies optiques), trisomie 21 (leucémies), syndrome de Beckwith-Wiedemann (néphroblastome, hépatoblastome : surveillance échographique), sclérose tubéreuse, ataxie-télangiectasie et anémie de Fanconi. Facteurs environnementaux reconnus : radiations ionisantes, chimiothérapie antérieure, immunodépression, virus (EBV).",
    SFCE, saisie=appariement(("Trisomie 21", "Leucémie aiguë"), ("Neurofibromatose de type 1", "Gliome des voies optiques"), ("Syndrome de Beckwith-Wiedemann", "Néphroblastome"), ("Syndrome de Li-Fraumeni", "Sarcomes et tumeurs cérébrales"), ("Mutation germinale de RB1", "Rétinoblastome bilatéral"))))
C(Carte("kenf-cerveau-htic", "297-03", "signes", "Tumeur cérébrale et hypertension intracrânienne", "multi", 1,
    "Quels signes évoquent une tumeur cérébrale chez l’enfant ?",
    ["Céphalées matinales, vomissements, ataxie, strabisme, macrocrânie"],
    ["Fosse postérieure", "IRM"],
    "Tumeur cérébrale",
    "Signes d’alerte : hypertension intracrânienne (céphalées matinales ou réveillant l’enfant, vomissements en jet, souvent sans nausées, qui soulagent la céphalée, diplopie par atteinte du VI, œdème papillaire), syndrome cérébelleux (ataxie, troubles de l’équilibre : la moitié des tumeurs de l’enfant siègent dans la fosse postérieure), torticolis, crises d’épilepsie, déficit focal, baisse visuelle, troubles endocriniens (diabète insipide, cassure de la croissance, puberté précoce), changement de comportement ou baisse scolaire. Chez le nourrisson : macrocrânie, fontanelle bombée, regard en coucher de soleil, régression psychomotrice.",
    SFCE, saisie=multiple("+Céphalées matinales avec vomissements", "+Ataxie d’apparition récente", "+Strabisme convergent récent", "+Macrocrânie chez le nourrisson", "+Torticolis persistant", "Céphalées en fin de journée scolaire soulagées par le repos")))
C(Carte("kenf-cerveau-cas", "297-03", "imagerie", "Vomissements matinaux répétés", "single", 1,
    "Enfant, vomissements matinaux depuis 3 semaines et démarche instable : examen ?",
    ["IRM cérébrale en urgence"],
    ["Pas de diagnostic digestif", "Fosse postérieure"],
    "Démarche",
    "Des vomissements matinaux répétés, surtout avec céphalées, ataxie ou troubles visuels, doivent faire évoquer une hypertension intracrânienne par tumeur de la fosse postérieure (médulloblastome, épendymome, astrocytome pilocytique) et non une cause digestive. L’examen est l’IRM cérébrale en urgence (scanner si IRM indisponible), avec fond d’œil. Le délai diagnostique des tumeurs cérébrales de l’enfant est souvent long : toute persistance de symptômes doit être réévaluée.",
    SFIPP, saisie=unique("+IRM cérébrale en urgence", "Fibroscopie œsogastrique sous sédation", "Fibroscopie œsogastrique", "Régime anti-reflux et contrôle à 1 mois")))
C(Carte("kenf-abdo", "297-04", "signes", "Masse abdominale de l’enfant", "multi", 1,
    "Quels éléments évoquent une tumeur abdominale maligne chez l’enfant ?",
    ["Masse découverte au bain, distension, HTA, hématurie, ecchymoses périorbitaires"],
    ["Néphroblastome", "Neuroblastome"],
    "Tumeur abdominale",
    "Circonstances : masse découverte par les parents (au bain, à l’habillage) ou lors d’un examen systématique, augmentation du volume de l’abdomen, douleurs, constipation, hématurie, HTA (néphroblastome, neuroblastome), altération de l’état général. Neuroblastome : ecchymoses périorbitaires (métastases orbitaires), syndrome de Claude Bernard-Horner, syndrome opsomyoclonique, compression médullaire, diarrhée, douleurs osseuses. Hépatoblastome : hépatomégalie. Toute masse abdominale de l’enfant est maligne jusqu’à preuve du contraire ; on la palpe doucement et le moins possible (risque de rupture d’un néphroblastome).",
    SFCE, saisie=multiple("+Masse abdominale découverte au bain", "+Hypertension artérielle", "+Hématurie", "+Ecchymoses périorbitaires", "Palpation appuyée et répétée pour la caractériser", "Douleurs abdominales récurrentes avec croissance normale")))
C(Carte("kenf-abdo-bilan", "297-04", "biologie", "Bilan d’une masse abdominale", "match", 2,
    "Associe chaque tumeur abdominale à son marqueur ou examen clé.",
    ["Neuroblastome : catécholamines urinaires ; hépatoblastome : alphafœtoprotéine"],
    ["Catécholamines", "Alphafœtoprotéine"],
    "Bilan",
    "Première intention : échographie abdominale (origine rénale, surrénalienne ou hépatique, vascularisation, thrombus), puis IRM ou scanner. Neuroblastome : dosage des catécholamines urinaires (acide vanillylmandélique, acide homovanillique, dopamine), scintigraphie à la MIBG, myélogramme. Hépatoblastome : alphafœtoprotéine. Néphroblastome typique chez un enfant de 1 à 5 ans : chimiothérapie préopératoire sans biopsie selon le protocole SIOP. Tumeur germinale : alphafœtoprotéine et hCG.",
    SFCE, saisie=appariement(("Neuroblastome", "Catécholamines urinaires"), ("Hépatoblastome", "Alphafœtoprotéine"), ("Néphroblastome typique", "Chimiothérapie préopératoire sans biopsie"), ("Toute masse abdominale", "Échographie en première intention"))))
C(Carte("kenf-thorax", "297-05", "signes", "Tumeur thoracique de l’enfant", "multi", 1,
    "Quels signes doivent faire évoquer une tumeur médiastinale chez l’enfant ?",
    ["Toux, dyspnée, orthopnée, syndrome cave supérieur, stridor"],
    ["Signes de compression", "Anesthésie à risque"],
    "Tumeur thoracique",
    "Les tumeurs thoraciques de l’enfant sont surtout médiastinales : lymphomes (lymphoblastique T, Hodgkin) et tumeurs germinales en avant, neuroblastome en arrière. Signes : toux sèche persistante, dyspnée, orthopnée (l’enfant ne peut pas s’allonger), stridor ou wheezing ne répondant pas aux bronchodilatateurs, syndrome cave supérieur (œdème en pèlerine, circulation collatérale), adénopathies sus-claviculaires, signes généraux. Une masse médiastinale compressive expose à un arrêt respiratoire lors d’une sédation ou d’une anesthésie : décubitus et anesthésie sont évités tant que le risque n’est pas évalué.",
    SFCE, saisie=multiple("+Toux sèche persistante", "+Orthopnée", "+Syndrome cave supérieur", "+Wheezing résistant aux bronchodilatateurs", "Toux productive fébrile de 3 jours", "Rhinorrhée claire")))
C(Carte("kenf-thorax-cas", "297-05", "imagerie", "Orthopnée chez un adolescent", "single", 2,
    "Adolescent avec orthopnée et adénopathie sus-claviculaire : premier examen ?",
    ["Radiographie thoracique"],
    ["Masse médiastinale", "Avant toute sédation"],
    "Démarche",
    "La radiographie thoracique de face, en position assise, est le premier examen : elle montre l’élargissement médiastinal et évalue la compression trachéale. Elle est suivie d’un scanner thoracique injecté réalisé si possible sans sédation, et du diagnostic par le prélèvement le moins invasif (adénopathie périphérique, épanchement pleural, myélogramme) pour éviter une anesthésie générale dangereuse.",
    SFIPP, saisie=unique("+Radiographie thoracique", "IRM cérébrale", "Fibroscopie bronchique sous anesthésie générale", "Épreuves fonctionnelles respiratoires")))
C(Carte("kenf-os", "297-06", "signes", "Tumeur osseuse de l’enfant", "multi", 1,
    "Quels signes doivent faire évoquer une tumeur osseuse maligne chez l’adolescent ?",
    ["Douleur persistante nocturne, tuméfaction, boiterie, fracture pathologique"],
    ["Topographie", "Pas de douleur de croissance"],
    "Tumeur osseuse",
    "Signes d’alerte : douleur osseuse persistante, non mécanique, réveillant la nuit, résistant aux antalgiques simples, tuméfaction, boiterie, limitation articulaire, fracture sur traumatisme minime. L’ostéosarcome atteint l’adolescent, surtout autour du genou (métaphyses du fémur distal et du tibia proximal) ; le sarcome d’Ewing atteint plus souvent la diaphyse et les os plats, avec fièvre possible. Une douleur unilatérale, nocturne et persistante n’est jamais une « douleur de croissance » et impose une radiographie.",
    SFCE, saisie=multiple("+Douleur nocturne persistante du genou", "+Tuméfaction métaphysaire", "+Boiterie inexpliquée", "+Fracture sur traumatisme minime", "Douleurs bilatérales des mollets le soir disparaissant le matin", "Douleur après un entraînement de football")))
C(Carte("kenf-os-imagerie", "297-06", "imagerie", "Ostéosarcome et Ewing", "sort", 2,
    "Signe radiologique évocateur d’ostéosarcome ou de sarcome d’Ewing ?",
    ["Ostéosarcome : métaphyse, spicules ; Ewing : diaphyse, bulbe d’oignon"],
    ["Métaphyse", "Diaphyse"],
    "Imagerie osseuse",
    "Ostéosarcome : lésion métaphysaire mixte (ostéolyse et ostéocondensation), rupture corticale, réaction périostée en spicules (feu d’herbe) et éperon de Codman. Sarcome d’Ewing : lésion diaphysaire ou des os plats, ostéolyse perméative, réaction périostée en bulbe d’oignon, volumineuse masse des parties molles. Bilan : radiographie, puis IRM de tout l’os avant la biopsie, biopsie en centre de référence, scanner thoracique (métastases pulmonaires) et scintigraphie ou TEP.",
    SFIPP, saisie=tri("Ostéosarcome", "Sarcome d’Ewing", a=["Métaphyse fémorale distale", "Spicules en feu d’herbe", "Éperon de Codman"], b=["Diaphyse fémorale", "Réaction en bulbe d’oignon", "Atteinte du bassin avec fièvre"])))
C(Carte("kenf-imagerie", "297-07", "imagerie", "Imagerie des cancers de l’enfant", "match", 2,
    "Associe chaque situation à l’examen d’imagerie de première intention.",
    ["Cerveau : IRM ; abdomen : échographie ; thorax : radiographie ; os : radiographie"],
    ["Moins d’irradiation", "Avant la biopsie"],
    "Indications et objectifs",
    "L’imagerie vise à confirmer la tumeur, préciser son origine et son extension locale, faire le bilan d’extension, guider la biopsie (réalisée après l’imagerie, en centre spécialisé) et évaluer la réponse. On privilégie les examens non irradiants. Tumeur cérébrale : IRM cérébrale (et médullaire). Masse abdominale : échographie puis IRM. Masse thoracique : radiographie puis scanner injecté. Tumeur osseuse : radiographie puis IRM de tout l’os. Rétinoblastome : fond d’œil sous anesthésie, échographie et IRM.",
    SFIPP, saisie=appariement(("Suspicion de tumeur cérébrale", "IRM cérébrale"), ("Masse abdominale", "Échographie abdominale"), ("Suspicion de masse médiastinale", "Radiographie thoracique"), ("Douleur osseuse nocturne persistante", "Radiographie de l’os"))))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "kenf-epidemio": "lot-297-01",
    "kenf-predisposition": "lot-297-02",
    "kenf-cerveau-htic": "lot-297-03",
    "kenf-abdo": "lot-297-04",
    "kenf-thorax": "lot-297-05",
    "kenf-os": "lot-297-06",
    "kenf-imagerie": "lot-297-07"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("kenf-w-cer1", "297-03", "signes", "Tumeur cérébrale de l’enfant", "single", 6,
    "Enfant : céphalées matinales avec vomissements en jet : diagnostic à évoquer ?",
    ["Hypertension intracrânienne"],
    ["Tumeur", "Fosse postérieure", "IRM"],
    "Syndrome",
    "Tumeur cérébrale de l’enfant : HTIC (céphalées matinales, vomissements), troubles de l’équilibre (fosse postérieure), torticolis, baisse de vision, strabisme, régression des acquisitions, macrocrânie chez le nourrisson.",
    SFCE, saisie=unique("+Hypertension intracrânienne", "Migraine", "Gastroentérite", "Sinusite maxillaire")))
C(Carte("kenf-w-cer2", "297-03", "signes", "Tumeur cérébrale de l’enfant", "single", 6,
    "Nourrisson : signe évocateur de tumeur cérébrale ?",
    ["Augmentation rapide du périmètre crânien"],
    ["Macrocrânie", "Fontanelle", "Courbe"],
    "Signe de croissance",
    "Nourrisson : macrocrânie évolutive, fontanelle bombante, regard en coucher de soleil, vomissements, régression psychomotrice. Toute anomalie de la courbe de périmètre crânien doit être explorée.",
    SFCE, saisie=unique("+Augmentation rapide du périmètre crânien", "Fontanelle déprimée", "Hypotonie isolée", "Cassure pondérale")))
C(Carte("kenf-w-abd1", "297-04", "signes", "Tumeur abdominale de l’enfant", "single", 6,
    "Jeune enfant, masse abdominale découverte au bain, bon état général : diagnostic ?",
    ["Néphroblastome"],
    ["Wilms", "Rein", "Masse unilatérale"],
    "Tumeur rénale",
    "Néphroblastome (Wilms) : masse abdominale isolée chez un enfant en bon état général ; ne pas palper de façon répétée (risque de rupture). Neuroblastome : AEG, douleurs osseuses, catécholamines urinaires.",
    SFCE, saisie=unique("+Néphroblastome", "Hépatoblastome", "Lymphome de Burkitt", "Kyste du cholédoque")))
C(Carte("kenf-w-abd2", "297-04", "biologie", "Tumeur abdominale de l’enfant", "single", 6,
    "Masse abdominale, ecchymoses périorbitaires, AEG chez un nourrisson : dosage urinaire ?",
    ["Catécholamines urinaires"],
    ["Neuroblastome", "VMA", "HVA"],
    "Marqueur",
    "Neuroblastome : tumeur du système nerveux sympathique ; dosage urinaire des dérivés des catécholamines (VMA, HVA, dopamine) ; métastases osseuses, médullaires, orbitaires (ecchymoses en lunettes).",
    SFCE, saisie=unique("+Catécholamines urinaires", "Alpha-fœtoprotéine", "β-hCG", "LDH isolée")))
C(Carte("kenf-w-thx1", "297-05", "signes", "Tumeur thoracique de l’enfant", "single", 6,
    "Adolescent, toux, orthopnée, œdème du visage : syndrome à évoquer ?",
    ["Syndrome cave supérieur"],
    ["Médiastin", "Compression", "Lymphome"],
    "Compression veineuse",
    "Tumeur médiastinale (lymphome, LAL T) : toux, dyspnée, orthopnée, syndrome cave supérieur ; risque vital (compression trachéale), prudence pour l’anesthésie générale.",
    SFCE, saisie=unique("+Syndrome cave supérieur", "Asthme aigu grave", "Pneumothorax", "Insuffisance cardiaque")))
C(Carte("kenf-w-thx2", "297-05", "imagerie", "Tumeur thoracique de l’enfant", "single", 6,
    "Masse du médiastin postérieur chez un jeune enfant : diagnostic le plus probable ?",
    ["Neuroblastome"],
    ["Paravertébral", "Système sympathique", "Calcifications"],
    "Origine nerveuse",
    "Médiastin antérieur : lymphomes, LAL T, tumeurs germinales, thymus. Médiastin postérieur : tumeurs neurogènes (neuroblastome chez le jeune enfant), risque de compression médullaire.",
    SFCE, saisie=unique("+Neuroblastome", "Lymphome de Hodgkin", "Thymome", "Tératome mature du médiastin antérieur")))
C(Carte("kenf-w-os1", "297-06", "signes", "Tumeur osseuse de l’enfant", "single", 6,
    "Adolescent, douleur du genou nocturne, persistante, sans traumatisme : examen ?",
    ["Radiographie standard"],
    ["Métaphyse", "Ostéosarcome", "Première intention"],
    "Premier examen",
    "Douleur osseuse inhabituelle, nocturne, persistante, avec tuméfaction : radiographie standard en première intention ; ostéosarcome (métaphyse autour du genou) ou sarcome d’Ewing (diaphyse, bassin).",
    SFIPP, saisie=unique("+Radiographie standard", "IRM du corps entier sans injection", "Scintigraphie osseuse", "Kinésithérapie et antalgiques")))
C(Carte("kenf-w-os2", "297-06", "maladies", "Tumeur osseuse de l’enfant", "single", 6,
    "Tumeur osseuse maligne de l’adolescent, métaphysaire, autour du genou : diagnostic ?",
    ["Ostéosarcome"],
    ["Ostéoformation", "Spicules", "Codman"],
    "Tumeur maligne",
    "Ostéosarcome : adolescent, métaphyse fertile (fémur distal, tibia proximal), lésion mixte, spicules, triangle de Codman. Ewing : diaphyse, bulbe d’oignon, signes généraux.",
    SFCE, saisie=unique("+Ostéosarcome", "Sarcome d’Ewing", "Ostéome ostéoïde", "Kyste osseux essentiel")))
C(Carte("kenf-w-img", "297-07", "imagerie", "Imagerie du cancer de l’enfant", "single", 6,
    "Suspicion de tumeur cérébrale de l’enfant : imagerie de référence ?",
    ["IRM cérébrale"],
    ["Fosse postérieure", "Sans irradiation", "Gadolinium"],
    "Examen de référence",
    "Imagerie pédiatrique : IRM cérébrale (et médullaire) pour les tumeurs cérébrales ; échographie puis IRM pour l’abdomen ; radiographie thoracique pour le médiastin ; radiographie puis IRM pour l’os.",
    SFIPP, saisie=unique("+IRM cérébrale", "Radiographie du crâne", "EEG", "Échographie transfontanellaire")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("kenf-x-cer1", "297-03", "signes", "Tumeur cérébrale de l’enfant", "single", 5,
    "Tumeurs cérébrales de l’enfant : localisation de la moitié d’entre elles ?",
    ["Fosse postérieure"],
    ["Cervelet", "Tronc cérébral", "Sous-tentoriel"],
    "Topographie",
    "Chez l’enfant, environ la moitié des tumeurs cérébrales siègent dans la fosse postérieure (médulloblastome, astrocytome pilocytique, épendymome) : hypertension intracrânienne et syndrome cérébelleux sont les présentations typiques.",
    SFCE, saisie=unique("+Fosse postérieure", "Lobe frontal", "Lobe temporal", "Cortex")))
C(Carte("kenf-x-cer2", "297-03", "signes", "Tumeur cérébrale de l’enfant", "multi", 5,
    "Enfant : signes d’hypertension intracrânienne évoquant une tumeur ?",
    ["Céphalées réveillant l’enfant", "Vomissements matinaux", "Diplopie", "Œdème papillaire"],
    ["Matin", "Nerf VI", "Fond d’œil"],
    "HTIC",
    "Hypertension intracrânienne de l’enfant : céphalées matinales ou réveillant l’enfant, vomissements (souvent en jet, soulageant la céphalée), diplopie par atteinte du VI, œdème papillaire, baisse visuelle, changement de comportement, baisse scolaire.",
    SFCE, saisie=multiple("+Céphalées réveillant l’enfant", "+Vomissements matinaux", "+Diplopie", "+Œdème papillaire", "Fièvre au long cours", "Diarrhée chronique")))
C(Carte("kenf-x-cer3", "297-03", "signes", "Tumeur cérébrale de l’enfant", "match", 5,
    "Associe chaque signe à la localisation tumorale évoquée.",
    ["Ataxie : fosse postérieure"],
    ["Topographie", "Selle turcique", "Hémisphères"],
    "Signes de localisation",
    "Signes de localisation : syndrome cérébelleux et troubles de l’équilibre (fosse postérieure) ; troubles endocriniens, diabète insipide, cassure de la croissance, puberté précoce, baisse visuelle (région suprasellaire : craniopharyngiome, germinome) ; crises d’épilepsie, déficit focal (hémisphères).",
    SFCE, saisie=appariement(("Ataxie cérébelleuse", "Fosse postérieure"), ("Diabète insipide", "Région suprasellaire"), ("Crise d’épilepsie focale", "Hémisphère cérébral"))))
C(Carte("kenf-x-cer4", "297-03", "signes", "Tumeur cérébrale du nourrisson", "multi", 5,
    "Nourrisson : signes faisant suspecter une tumeur cérébrale ?",
    ["Macrocrânie évolutive", "Fontanelle bombée", "Regard en coucher de soleil", "Régression psychomotrice"],
    ["Périmètre crânien", "Sutures ouvertes", "Courbe"],
    "Spécificités du nourrisson",
    "Chez le nourrisson, l’HTIC s’exprime par une augmentation rapide du périmètre crânien, une fontanelle bombée, un regard en coucher de soleil, des vomissements, une régression psychomotrice. Toute anomalie de la courbe de périmètre crânien doit être explorée.",
    SFCE, saisie=multiple("+Macrocrânie évolutive", "+Fontanelle bombée", "+Regard en coucher de soleil", "+Régression psychomotrice", "Fontanelle déprimée", "Ictère cutané")))
C(Carte("kenf-x-cer5", "297-03", "signes", "Tumeur cérébrale de l’enfant", "truefalse", 5,
    "Tumeur cérébrale de l’enfant : vrai ou faux ?",
    ["Vrai"],
    ["Délai", "Réévaluation", "Imagerie"],
    "Pièges diagnostiques",
    "Le délai diagnostique des tumeurs cérébrales de l’enfant est souvent long (symptômes banals : vomissements, céphalées, baisse scolaire). Toute persistance de symptômes doit être réévaluée ; l’IRM cérébrale est l’examen de référence, le scanner si IRM indisponible.",
    SFCE, saisie=vrai_faux("V Le délai diagnostique est souvent long | Le délai diagnostique est le plus souvent court",
                         "V Une baisse scolaire peut être révélatrice | Une baisse scolaire n’a pas de valeur d’alerte",
                         "V L’IRM cérébrale est l’examen de référence | Le scanner cérébral est l’examen de référence")))
C(Carte("kenf-x-cer6", "297-03", "signes", "Tumeur cérébrale de l’enfant", "single", 6,
    "Enfant, cassure de la courbe de taille, polyurie, baisse visuelle : localisation ?",
    ["Région suprasellaire"],
    ["Hypophyse", "Chiasma", "Craniopharyngiome"],
    "Signes endocriniens",
    "L’association de troubles endocriniens (cassure staturale, diabète insipide, puberté précoce ou retardée) et d’une baisse visuelle évoque une tumeur de la région suprasellaire (craniopharyngiome, germinome, gliome des voies optiques).",
    SFCE, saisie=unique("+Région suprasellaire", "Fosse postérieure", "Moelle cervicale", "Lobe occipital")))
C(Carte("kenf-x-abd1", "297-04", "signes", "Tumeur abdominale de l’enfant", "truefalse", 5,
    "Masse abdominale de l’enfant : vrai ou faux ?",
    ["Faux"],
    ["Rupture", "Palpation", "Douceur"],
    "Précaution d’examen",
    "Devant une masse rénale de l’enfant (néphroblastome), on palpe doucement et on évite les palpations répétées en raison du risque de rupture tumorale, qui aggrave le pronostic (stade).",
    SFCE, saisie=vrai_faux("F Il faut la palper fermement et à plusieurs reprises | Il faut la palper doucement et une seule fois",
                         "V La rupture d’un néphroblastome aggrave le pronostic | La rupture d’un néphroblastome est sans conséquence",
                         "V La découverte est souvent fortuite, au bain | La découverte se fait surtout par une hématurie massive")))
C(Carte("kenf-x-abd2", "297-04", "maladies", "Tumeur abdominale de l’enfant", "sort", 5,
    "Range chaque élément selon qu’il évoque un néphroblastome ou un neuroblastome.",
    ["Bon état général"],
    ["Rein", "Système sympathique"],
    "Diagnostic différentiel",
    "Néphroblastome : enfant de 1 à 5 ans, masse rénale en bon état général, parfois HTA ou hématurie. Neuroblastome : tumeur du système nerveux sympathique, plus jeune, altération de l’état général, ecchymoses périorbitaires, syndrome de Claude Bernard-Horner, opsomyoclonies, douleurs osseuses, catécholamines urinaires élevées.",
    SFCE, saisie=tri("Néphroblastome", "Neuroblastome", a=("Bon état général", "Masse d’origine rénale", "Hématurie"), b=("Ecchymoses périorbitaires", "Syndrome opsomyoclonique", "Douleurs osseuses"))))
C(Carte("kenf-x-abd3", "297-04", "signes", "Neuroblastome", "multi", 5,
    "Neuroblastome : manifestations possibles ?",
    ["Claude Bernard-Horner", "Compression médullaire", "Ecchymoses périorbitaires", "Opsomyoclonies"],
    ["Sympathique", "Métastases", "Paranéoplasique"],
    "Présentations",
    "Neuroblastome (tumeur du système nerveux sympathique) : masse abdominale avec AEG, syndrome de Claude Bernard-Horner (forme cervicale), compression médullaire (tumeur en sablier), ecchymoses périorbitaires (métastases orbitaires), douleurs osseuses, syndrome opsomyoclonique.",
    SFCE, saisie=multiple("+Claude Bernard-Horner", "+Compression médullaire", "+Ecchymoses périorbitaires", "+Opsomyoclonies", "Hématurie massive", "Ictère cholestatique")))
C(Carte("kenf-x-abd4", "297-04", "biologie", "Neuroblastome", "multi", 5,
    "Neuroblastome : examens orientant le diagnostic ?",
    ["Acide vanillylmandélique urinaire", "Acide homovanillique urinaire", "Scintigraphie à la MIBG"],
    ["Catécholamines", "Fixation", "Urines"],
    "Bilan spécifique",
    "Neuroblastome : dosage urinaire des métabolites des catécholamines (acide vanillylmandélique, acide homovanillique, dopamine), scintigraphie à la MIBG pour l’extension (os, moelle), échographie puis IRM ou scanner de la masse.",
    SFCE, saisie=multiple("+Acide vanillylmandélique urinaire", "+Acide homovanillique urinaire", "+Scintigraphie à la MIBG", "Alphafœtoprotéine sérique", "Calcitonine")))
C(Carte("kenf-x-abd5", "297-04", "imagerie", "Tumeur abdominale de l’enfant", "order", 5,
    "Ordonne l’imagerie d’une masse abdominale de l’enfant.",
    ["Échographie abdominale"],
    ["Non irradiant", "Organe d’origine", "Extension"],
    "Séquence",
    "Masse abdominale de l’enfant : échographie en première intention (organe d’origine, caractère solide ou kystique), puis IRM (ou scanner) pour le bilan local et d’extension, puis prélèvement selon la tumeur.",
    SFCE, saisie=ordre("Échographie abdominale", "IRM abdominale", "Bilan d’extension")))
C(Carte("kenf-x-abd6", "297-04", "signes", "Tumeur abdominale de l’enfant", "multi", 4,
    "Tumeur abdominale de l’enfant : circonstances de découverte ?",
    ["Masse découverte au bain", "Augmentation du volume abdominal", "Examen systématique", "Douleurs abdominales"],
    ["Parents", "Habillage", "Fortuit"],
    "Circonstances",
    "Circonstances : masse découverte par les parents au bain ou à l’habillage, augmentation du volume de l’abdomen, lors d’un examen systématique, douleurs, AEG, HTA, hématurie, signes de métastases.",
    SFCE, saisie=multiple("+Masse découverte au bain", "+Augmentation du volume abdominal", "+Examen systématique", "+Douleurs abdominales", "Éruption fébrile", "Otite récidivante")))
C(Carte("kenf-x-abd7", "297-04", "maladies", "Tumeur abdominale de l’enfant", "single", 5,
    "Enfant, masse abdominale et alphafœtoprotéine très élevée : tumeurs à évoquer ?",
    ["Hépatoblastome ou tumeur germinale"],
    ["Marqueur", "Foie", "Sécrétion"],
    "Marqueur tumoral",
    "Une alphafœtoprotéine élevée oriente vers un hépatoblastome (masse hépatique du jeune enfant) ou une tumeur germinale maligne (vitelline) ; les β-hCG orientent aussi vers une tumeur germinale.",
    SFCE, saisie=unique("+Hépatoblastome ou tumeur germinale", "Néphroblastome", "Neuroblastome surrénalien", "Lymphome de Burkitt")))
C(Carte("kenf-x-thx1", "297-05", "complications", "Tumeur médiastinale de l’enfant", "single", 5,
    "Masse médiastinale compressive de l’enfant : risque majeur d’une sédation ?",
    ["Arrêt respiratoire"],
    ["Trachée", "Anesthésie", "Décubitus"],
    "Danger",
    "Une masse médiastinale compressive expose à un arrêt respiratoire ou circulatoire lors d’une sédation ou d’une anesthésie générale (perte du tonus, décubitus) : sédation et anesthésie sont évitées tant que la compression trachéale n’est pas évaluée.",
    SFCE, saisie=unique("+Arrêt respiratoire", "Hyperthermie maligne", "Convulsions", "Réaction allergique au produit iodé")))
C(Carte("kenf-x-thx2", "297-05", "maladies", "Tumeur médiastinale de l’enfant", "sort", 5,
    "Range chaque tumeur selon son siège médiastinal habituel.",
    ["Lymphome"],
    ["Avant", "Arrière"],
    "Topographie",
    "Tumeurs thoraciques de l’enfant surtout médiastinales : médiastin antérieur = lymphomes (lymphoblastique T, Hodgkin) et tumeurs germinales ; médiastin postérieur = tumeurs neurogènes (neuroblastome) avec risque de compression médullaire.",
    SFCE, saisie=tri("Médiastin antérieur", "Médiastin postérieur", a=("Lymphome lymphoblastique T", "Tumeur germinale"), b=("Neuroblastome", "Ganglioneurome"))))
C(Carte("kenf-x-thx3", "297-05", "imagerie", "Tumeur médiastinale de l’enfant", "order", 5,
    "Suspicion de masse médiastinale de l’enfant : ordonne la démarche.",
    ["Radiographie thoracique"],
    ["Élargissement", "Compression trachéale", "Moins invasif"],
    "Séquence",
    "Radiographie thoracique en premier (élargissement médiastinal, épanchement), puis scanner thoracique injecté si possible sans sédation (compression trachéale), puis diagnostic par le prélèvement le moins invasif (adénopathie périphérique, épanchement pleural, moelle) pour éviter une anesthésie générale.",
    SFCE, saisie=ordre("Radiographie thoracique", "Scanner thoracique sans sédation", "Prélèvement le moins invasif")))
C(Carte("kenf-x-thx4", "297-05", "prises-en-charge", "Tumeur médiastinale de l’enfant", "single", 6,
    "Lymphome médiastinal compressif de l’enfant : prélèvement diagnostique à privilégier ?",
    ["Adénopathie périphérique ou épanchement"],
    ["Moins invasif", "Sans anesthésie", "Ponction"],
    "Stratégie",
    "Devant une masse médiastinale compressive, le diagnostic repose sur le prélèvement le moins invasif possible (biopsie d’adénopathie périphérique sous anesthésie locale, ponction d’épanchement pleural, myélogramme) pour éviter une anesthésie générale dangereuse.",
    SFCE, saisie=unique("+Adénopathie périphérique ou épanchement", "Médiastinoscopie", "Thoracotomie exploratrice", "Biopsie transbronchique sous anesthésie")))
C(Carte("kenf-x-thx5", "297-05", "signes", "Tumeur médiastinale de l’enfant", "truefalse", 5,
    "Masse médiastinale de l’enfant : vrai ou faux ?",
    ["Vrai"],
    ["Position", "Veines", "Pèlerine"],
    "Signes de compression",
    "Signes de compression : toux, dyspnée, orthopnée (l’enfant ne peut pas s’allonger et reste en position assise), stridor, syndrome cave supérieur (œdème en pèlerine, circulation collatérale), adénopathies sus-claviculaires. C’est une urgence vitale.",
    SFCE, saisie=vrai_faux("V Un enfant qui ne peut pas s’allonger est en danger | Un enfant qui ne peut pas s’allonger est rassurant",
                         "V L’œdème en pèlerine traduit un syndrome cave supérieur | L’œdème en pèlerine traduit une insuffisance cardiaque droite",
                         "V Une adénopathie sus-claviculaire peut être associée | Une adénopathie sus-claviculaire élimine un lymphome")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("kenf-y-os1", "297-06", "signes", "Douleur osseuse suspecte", "truefalse", 5,
    "Douleur osseuse de l’enfant ou l’adolescent évocatrice de tumeur : vrai ou faux ?",
    ["Vrai"],
    ["Nuit", "Antalgiques", "Masse"],
    "Alerte",
    "Une douleur osseuse persistante, réveillant la nuit, résistant aux antalgiques simples, avec tuméfaction ou limitation articulaire, doit faire évoquer une tumeur osseuse : radiographie standard en première intention.",
    SFCE, saisie=vrai_faux("V Une douleur qui réveille la nuit est suspecte | Une douleur qui réveille la nuit est rassurante",
                           "V La résistance aux antalgiques simples est suspecte | La résistance aux antalgiques simples écarte une tumeur",
                           "V Une limitation articulaire peut être associée | Une limitation articulaire écarte une tumeur")))
C(Carte("kenf-y-os2", "297-06", "imagerie", "Bilan avant biopsie", "order", 5,
    "Suspicion de tumeur osseuse maligne de l’adolescent : ordre du bilan ?",
    ["Radiographie standard", "IRM de l’os entier", "Biopsie en centre spécialisé"],
    ["Première intention", "Extension locale", "Preuve"],
    "Séquence",
    "Radiographie standard d’abord, puis IRM de tout l’os (extension locale, skip métastases) avant la biopsie, réalisée en centre de référence pour ne pas compromettre la chirurgie.",
    SFIPP, saisie=ordre("Radiographie standard", "IRM de l’os entier", "Biopsie en centre spécialisé")))
C(Carte("kenf-y-os3", "297-06", "imagerie", "Image d’ostéosarcome", "multi", 5,
    "Signes radiographiques d’une tumeur osseuse maligne ?",
    ["Rupture corticale", "Lésion mal limitée", "Réaction périostée"],
    ["Cortex", "Limites", "Spicules"],
    "Agressivité",
    "Signes d’agressivité : lésion mal limitée (ostéolytique, condensante ou mixte), rupture corticale, réaction périostée (spicules, triangle de Codman), envahissement des parties molles ; l’ostéosarcome touche la métaphyse du fémur distal ou du tibia proximal.",
    SFIPP, saisie=multiple("+Rupture corticale", "+Lésion mal limitée", "+Réaction périostée", "Liseré de condensation net", "Corticale intacte et amincie")))
C(Carte("kenf-y-os4", "297-06", "maladies", "Sarcome d’Ewing", "single", 6,
    "Adolescent, lésion diaphysaire avec volumineuse masse des parties molles : diagnostic ?",
    ["Sarcome d’Ewing"],
    ["Diaphyse", "Parties molles", "Bulbe d’oignon"],
    "Diagnostic",
    "Le sarcome d’Ewing siège volontiers en diaphyse ou sur les os plats, avec réaction périostée en bulbe d’oignon et volumineuse masse des parties molles, parfois fièvre ; l’ostéosarcome est plutôt métaphysaire.",
    SFCE, saisie=unique("+Sarcome d’Ewing", "Ostéome ostéoïde", "Kyste osseux essentiel", "Ostéochondrome")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("kenf-r-img1", "297-07", "imagerie", "Imagerie des cancers de l’enfant", "multiple", 5,
    "Tumeur de l’enfant : objectifs de l’imagerie ?",
    ["Préciser l’origine", "Extension locale", "Bilan d’extension", "Guider la biopsie"],
    ["Irradiation", "IRM"],
    "Objectifs",
    "On privilégie les examens non irradiants (échographie, IRM) : préciser l’origine de la tumeur, son extension locale, faire le bilan d’extension, guider la biopsie, réalisée après l’imagerie.",
    SFIPP, saisie=multiple("+Préciser l’origine", "+Extension locale", "+Bilan d’extension", "+Guider la biopsie", "Remplacer la biopsie", "Scanners répétés pour le suivi")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("kenf-l-pre1", "297-02", "etiologies", "Prédispositions aux cancers de l’enfant", "match", 4,
    "Prédisposition et risque associé : appariez.",
    ["Appariement"],
    ["Génétique", "Enfant"],
    "Prédispositions",
    "Environ 10 % des cancers de l’enfant surviennent sur une prédisposition : rétinoblastome héréditaire (RB1, risque d’ostéosarcome), Li-Fraumeni (TP53), Beckwith-Wiedemann (néphroblastome, hépatoblastome : surveillance échographique), trisomie 21 (leucémies), neurofibromatose 1, sclérose tubéreuse, ataxie-télangiectasie. Facteurs environnementaux reconnus : radiations ionisantes, chimiothérapie antérieure, EBV, immunodépression.",
    SFCE, saisie=appariement(("Rétinoblastome héréditaire", "Ostéosarcome"), ("Beckwith-Wiedemann", "Surveillance échographique abdominale"), ("Trisomie 21", "Leucémie aiguë"), ("Li-Fraumeni", "Mutation de TP53"))))
C(Carte("kenf-l-pre2", "297-02", "seuils", "Part héréditaire des cancers de l’enfant", "unique", 4,
    "Cancers de l’enfant : part liée à une prédisposition ?",
    ["≈ 10 %"],
    ["Génétique", "Enfant"],
    "Ordre de grandeur",
    "Environ 10 % des cancers de l’enfant surviennent sur une prédisposition génétique identifiée ; les facteurs environnementaux reconnus sont peu nombreux (radiations ionisantes, chimiothérapie antérieure, EBV, immunodépression).",
    INCA, saisie=unique("+≈ 10 %", "≈ 0,1 %", "≈ 50 %", "≈ 90 %")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("kenf-a-epi1", "297-01", "sante-publique", "Cancers de l’enfant en France", "multiple", 3,
    "Cancers de l’enfant : données épidémiologiques ?",
    ["≈ 1 700 cas par an avant 15 ans", "1 enfant sur 440", "Leucémies en tête"],
    ["Pédiatrie", "Incidence"],
    "Épidémiologie",
    "≈ 1 700 nouveaux cas par an avant 15 ans (≈ 1 enfant sur 440) et ≈ 800 chez les 15-17 ans ; leucémies puis tumeurs du système nerveux central ; types différents de l’adulte (embryonnaires) ; première cause de décès par maladie après 1 an.",
    SFCE, saisie=multiple("+≈ 1 700 cas par an avant 15 ans", "+1 enfant sur 440", "+Leucémies en tête", "Carcinomes en tête", "≈ 50 000 cas par an")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("kenf-n2-med1", "297-05", "prises-en-charge", "Masse médiastinale de l’enfant", "truefalse", 4,
    "Masse médiastinale : précautions d’anesthésie, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Médiastin", "Enfant"],
    "Précautions",
    "Risque de compression trachéale et cave : sédation, décubitus et anesthésie sont évités tant que le risque n’est pas évalué. Radiographie puis scanner thoracique injecté si possible sans sédation. Diagnostic sur le prélèvement le moins invasif (sang, myélogramme, épanchement, biopsie d’adénopathie périphérique sous anesthésie locale).",
    SFCE, saisie=vrai_faux("V Anesthésie générale à éviter d’emblée | Anesthésie générale pour la biopsie d’emblée", "V Prélèvement le moins invasif | Biopsie médiastinale chirurgicale d’emblée", "V Position allongée à risque | Position allongée recommandée")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("kenf-e3-img1", "297-07", "imagerie", "Tumeurs de l’enfant : irradiation", "truefalse", 2,
    "Imagerie des tumeurs de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Imagerie"],
    "Imagerie",
    "Imagerie devant une suspicion de tumeur de l’enfant : échographie en première intention (abdomen : néphroblastome, neuroblastome), IRM (cerveau, pelvis, tissus mous ; non irradiante) ; scanner thoracique pour les métastases pulmonaires ; limiter l’irradiation (principe ALARA) ; objectifs : préciser l’origine, l’extension, guider la biopsie.",
    SFIPP, saisie=vrai_faux("V Échographie en première intention pour l’abdomen | Scanner en première intention pour l’abdomen", "V IRM pour la fosse postérieure | Radiographie pour la fosse postérieure", "F Irradiation sans importance | Limiter l’irradiation")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("kenf-s3-pc1", "297-03", "signes", "Tumeur cérébrale du nourrisson : PC", "unique", 2,
    "Nourrisson : anomalie du carnet de santé évoquant une tumeur cérébrale ?",
    ["Accélération du périmètre crânien"],
    ["Nourrisson", "Crâne"],
    "Signe",
    "Tumeurs cérébrales de l’enfant : HTIC (céphalées matinales, vomissements), syndrome cérébelleux sont les présentations typiques ; chez le nourrisson, macrocrânie : toute anomalie de la courbe de périmètre crânien doit être explorée ; l’association de troubles endocriniens et visuels évoque un craniopharyngiome ; toute persistance de symptômes doit être réévaluée.",
    SFCE, saisie=unique("+Accélération du périmètre crânien", "Courbe de poids parfaitement régulière au 50e percentile", "Taille au 50e percentile", "Fontanelle normotendue")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-297-01", "297-06", "signes", "Tumeur osseuse", "unique", 4,
    "Tumeur osseuse de l’enfant : quel siège est le plus fréquent ?",
    ["Autour du genou"],
    ["Métaphyse", "Croissance rapide"],
    "Anatomie",
    "Fémur distal et tibia proximal : zones de croissance maximale.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Autour du genou", "Autour du coude", "Os du crâne", "Doigts")))
C(Carte("v70-297-02", "297-06", "signes", "Tumeur osseuse", "unique", 5,
    "Tumeur diaphysaire de l’enfant avec fièvre et CRP élevée : quel diagnostic ?",
    ["Sarcome d’Ewing"],
    ["Mime une ostéomyélite", "Diaphyse"],
    "Sémiologie",
    "L’Ewing mime une infection osseuse : biopsie avec bactériologie et histologie.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Sarcome d’Ewing", "Ostéome ostéoïde", "Chondrosarcome", "Kyste anévrismal")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-297-03", "297-05", "signes", "Tumeur médiastinale de l’enfant", "unique", 6,
    "Enfant, ptosis et myosis du même côté : quelle tumeur chercher au thorax ?",
    ["Neuroblastome"],
    ["Claude Bernard-Horner", "Gouttière paravertébrale"],
    "Diagnostic",
    "Atteinte du ganglion stellaire : faire une radiographie puis un scanner.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Neuroblastome", "Kyste bronchogénique", "Tératome", "Lymphome")))
C(Carte("v70-297-04", "297-06", "medicaments", "Ostéosarcome", "unique", 6,
    "Ostéosarcome : quel traitement avant la chirurgie ?",
    ["Chimiothérapie"],
    ["Néoadjuvante", "Réponse jugée sur la pièce"],
    "Repère",
    "La réponse histologique > 90 % est le premier facteur pronostique.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Chimiothérapie", "Radiothérapie", "Corticothérapie", "Immunothérapie")))
C(Carte("v70-297-05", "297-06", "imagerie", "Tumeur osseuse de l’enfant", "unique", 5,
    "Réaction périostée en « feu d’herbe » : quelle tumeur ?",
    ["Ostéosarcome"],
    ["Métaphyse", "Triangle de Codman"],
    "Imagerie",
    "Le « bulbe d’oignon » évoque plutôt un sarcome d’Ewing.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Ostéosarcome", "Ostéome ostéoïde", "Kyste osseux", "Fibrome non ossifiant")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-297-06", "297-03", "signes", "Tumeurs de l’enfant", "unique", 7,
    "Tumeur du tronc cérébral de l’enfant : quel signe associé à l’ataxie ?",
    ["Paralysie des nerfs crâniens"],
    ["Signes pyramidaux", "Progression en semaines"],
    "Sémiologie",
    "Triade du gliome infiltrant.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Paralysie des nerfs crâniens", "Amaurose nocturne", "Dystonie des mains", "Crampe d’écriture")))
C(Carte("v70-297-07", "297-04", "signes", "Tumeurs de l’enfant", "unique", 7,
    "Enfant avec opsoclonies et myoclonies : quelle tumeur chercher ?",
    ["Neuroblastome"],
    ["Yeux qui dansent", "Syndrome paranéoplasique"],
    "Sémiologie",
    "Bilan : catécholamines et imagerie de l’abdomen au thorax.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Neuroblastome", "Néphroblastome", "Craniopharyngiome", "Ostéosarcome")))
C(Carte("v70-297-08", "297-05", "complications", "Tumeurs de l’enfant", "unique", 7,
    "Lymphome lymphoblastique médiastinal : quelle complication à l’induction ?",
    ["Lyse tumorale"],
    ["Potassium, phosphore, urate hauts", "Calcium bas"],
    "Repère",
    "Hyperhydratation et rasburicase en prévention.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Lyse tumorale", "Hypoglycémie seule", "Purpura fulminans", "Diabète insipide")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-297-09", "297-04", "signes", "Cancers de l’enfant", "unique", 7,
    "Néphroblastome : quel signe tensionnel l’accompagne ?",
    ["Hypertension"],
    ["Sécrétion de rénine", "Un enfant sur deux environ"],
    "Sémiologie",
    "Ne pas palper de façon répétée.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Hypertension", "Hypotension", "Pouls alternant", "Asymétrie tensionnelle")))
C(Carte("v70-297-10", "297-05", "signes", "Cancers de l’enfant", "unique", 7,
    "Adolescent, adénopathie cervicale froide depuis six semaines : quel examen simple ?",
    ["Radiographie du thorax"],
    ["Élargissement médiastinal", "Avant toute anesthésie"],
    "Exploration",
    "Lymphome possible.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Radiographie du thorax", "Coloscopie", "Myélogramme d’emblée", "Scintigraphie osseuse")))
C(Carte("v70-297-11", "297-05", "sante-publique", "Cancers de l’enfant", "unique", 7,
    "Masse médiastinale de l’enfant : quelle position lui laisser ?",
    ["Demi-assise"],
    ["Compression trachéale", "Sédation dangereuse"],
    "Geste",
    "Transfert médicalisé.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Demi-assise", "Décubitus dorsal", "Tête basse", "Ventrale")))
C(Carte("v70-297-12", "297-06", "signes", "Cancers de l’enfant", "unique", 7,
    "« Douleurs de croissance » : quel caractère doit les faire récuser ?",
    ["Siège unilatéral fixe"],
    ["Boiterie", "Radiographie"],
    "Sémiologie",
    "Les vraies sont symétriques, le soir.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Siège unilatéral fixe", "Bilatéralité", "Disparition au réveil", "Examen normal")))
C(Carte("v70-297-13", "297-07", "imagerie", "Cancers de l’enfant", "unique", 7,
    "Neuroblastome : quelle scintigraphie explore l’extension ?",
    ["MIBG"],
    ["Analogue de la noradrénaline", "Os et moelle"],
    "Imagerie",
    "TEP si non fixant.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Imagerie des tumeurs de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+MIBG", "Technétium-MDP seule", "Iode 131", "Thallium")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-297-14", "297-01", "sante-publique", "Cancers de l’enfant", "unique", 7,
    "Neuroblastome : à quel âge surtout ?",
    ["Avant 5 ans"],
    ["Médiane 17 mois", "Catécholamines urinaires"],
    "Repère",
    "Fixe la MIBG.",
    ("INCa · Les cancers de l’enfant et de l’adolescent, données épidémiologiques (registres nationaux)", "https://www.e-cancer.fr"), saisie=unique("+Avant 5 ans", "Entre 12 et 18 ans", "Après 10 ans", "À la naissance seulement")))
C(Carte("v70-297-15", "297-01", "sante-publique", "Cancers de l’enfant", "unique", 7,
    "Cancer de l’enfant : quelle survie à 5 ans ?",
    ["Plus de 80 %"],
    ["Séquelles à long terme", "Suivi prolongé"],
    "Proportion",
    "Deuxième cause de décès après 1 an.",
    ("INCa · Les cancers de l’enfant et de l’adolescent, données épidémiologiques (registres nationaux)", "https://www.e-cancer.fr"), saisie=unique("+Plus de 80 %", "20 %", "40 %", "5 %")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-297-16", "297-03", "signes", "Tumeur cérébrale de l’enfant", "unique", 7,
    "Enfant qui penche la tête de façon durable : quelle lésion craindre ?",
    ["Tumeur de la fosse postérieure"],
    ["Torticolis sans fièvre", "Engagement amygdalien"],
    "Sémiologie",
    "IRM au lieu de séances de kiné.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Tumeur de la fosse postérieure", "Scoliose idiopathique", "Otite", "Myopie")))
C(Carte("v71-297-01", "297-07", "imagerie", "Lymphome de l’enfant", "unique", 7,
    "Enfant suspect de lymphome : quelle radiographie avant toute anesthésie ?",
    ["Thorax"],
    ["Masse médiastinale", "Décubitus dangereux"],
    "Région",
    "Une masse médiastinale peut comprimer la trachée dès l’endormissement. Aucun geste avant cette image.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Imagerie des tumeurs de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+Thorax", "Bassin", "Crâne", "Avant-bras")))
C(Carte("v71-297-02", "297-07", "imagerie", "Tumeur cérébrale de l’enfant", "unique", 4,
    "Enfant qui vomit le matin et marche mal : quel examen d’imagerie ?",
    ["IRM cérébrale"],
    ["Fosse postérieure", "Hypertension intracrânienne"],
    "Examen",
    "Le scanner dépanne en urgence, mais voit moins bien la fosse postérieure. Pas de ponction lombaire avant.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Imagerie des tumeurs de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+IRM cérébrale", "Radiographie du crâne", "Échographie abdominale", "Scintigraphie osseuse")))
C(Carte("v71-297-03", "297-07", "imagerie", "Traceur des tumeurs neurales", "unique", 7,
    "Neuroblastome et phéochromocytome : quel traceur isotopique ont-ils en commun ?",
    ["MIBG"],
    ["Crête neurale", "Catécholamines"],
    "Traceur",
    "Ce proche de la noradrénaline se fixe sur les cellules sécrétrices. Il sert aussi au traitement, marqué à l’iode 131.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Imagerie des tumeurs de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+MIBG", "Technétium-HDP", "Thallium", "Iode 131 seul")))
C(Carte("v71-297-04", "297-07", "imagerie", "Masse médiastinale", "unique", 6,
    "Visage gonflé et toux couchée chez un adolescent : quelle région radiographier d’abord ?",
    ["Thorax"],
    ["Syndrome cave supérieur", "Lymphome"],
    "Région",
    "Une masse médiastinale contre-indique l’anesthésie générale sans préparation. On garde le patient assis.",
    ("Société francophone d’imagerie pédiatrique et prénatale · Imagerie des tumeurs de l’enfant", "https://www.sfip-radiopediatrie.org"), saisie=unique("+Thorax", "Crâne", "Abdomen", "Bassin")))
C(Carte("v71-297-05", "297-03", "imagerie", "Il titube depuis un mois", "unique", 2,
    "5 ans, céphalées du réveil et marche ébrieuse : quelle imagerie demander aujourd’hui ?",
    ["IRM cérébrale en urgence"],
    ["Tumeur de la fosse postérieure", "Fond d’œil"],
    "Imagerie",
    "Le scanner dépanne si l’IRM manque.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+IRM cérébrale en urgence", "Radiographie du crâne", "Échographie abdominale", "Scanner des sinus dans un mois")))
C(Carte("v71-297-06", "297-03", "maladies", "La tête qui serre au réveil", "unique", 2,
    "Fontanelle bombée, regard en coucher de soleil, vomissements : quel syndrome ?",
    ["Hypertension intracrânienne"],
    ["Périmètre crânien", "Pas de ponction lombaire"],
    "Syndrome",
    "La ponction lombaire est interdite avant l’imagerie.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Hypertension intracrânienne", "Méningisme", "Syndrome cérébelleux statique", "Migraine abdominale")))
C(Carte("v71-297-07", "297-03", "signes", "Les paires crâniennes parlent", "unique", 3,
    "Gliome du tronc de l’enfant : quel signe avec les troubles de la marche ?",
    ["Paralysie des nerfs crâniens"],
    ["Diplopie", "Signes pyramidaux"],
    "Signe",
    "Une diplopie par atteinte du VI est fréquente.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Paralysie des nerfs crâniens", "Aphasie de Broca", "Hémianopsie latérale homonyme", "Convulsions fébriles")))
C(Carte("v71-297-08", "297-06", "signes", "Où la jambe grandit vite", "unique", 3,
    "Adolescent, métaphyse douloureuse la nuit : quelle région l’ostéosarcome préfère-t-il ?",
    ["Autour du genou"],
    ["Cartilages les plus fertiles", "Fémur distal, tibia proximal"],
    "Siège",
    "Le fémur distal et le tibia proximal grandissent le plus.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Autour du genou", "Autour du coude", "Base du crâne", "Doigts et orteils")))
C(Carte("v71-297-09", "297-06", "medicaments", "Avant le bistouri", "unique", 3,
    "Ostéosarcome prouvé par biopsie : par quoi débute-t-on ?",
    ["Chimiothérapie"],
    ["Néoadjuvante", "Juge la réponse histologique"],
    "Traitement",
    "La réponse histologique guide la suite.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Chimiothérapie", "Amputation immédiate", "Radiothérapie seule", "Curiethérapie")))
C(Carte("v71-297-10", "297-06", "signes", "Toujours le même côté", "unique", 4,
    "Enfant réveillé par sa jambe gauche chaque nuit : quel détail doit alerter ?",
    ["Siège unilatéral fixe"],
    ["Les bénignes changent de place", "Radiographie"],
    "Détail",
    "Les douleurs de croissance touchent les deux jambes.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Siège unilatéral fixe", "Douleur calmée par un massage", "Examen normal le matin", "Survenue en fin de journée")))
C(Carte("v71-297-11", "297-04", "biologie", "VMA et HVA", "unique", 2,
    "VMA et HVA : à quelle famille de dosages appartiennent-ils ?",
    ["Catécholamines urinaires"],
    ["Neuroblastome", "Recueil sur miction"],
    "Famille",
    "Elles servent au diagnostic et au suivi du neuroblastome.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Catécholamines urinaires", "Stéroïdes surrénaliens libres", "Porphyrines", "Acides organiques")))
C(Carte("v71-297-12", "297-04", "maladies", "La tumeur qui fixe la MIBG", "unique", 2,
    "Quelle tumeur de l’enfant fixe la MIBG en scintigraphie ?",
    ["Neuroblastome"],
    ["Crête neurale", "Calcifications"],
    "Tumeur",
    "Il siège souvent dans la surrénale.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Neuroblastome", "Lymphome de Burkitt", "Rhabdomyosarcome", "Rétinoblastome")))
C(Carte("v71-297-13", "297-04", "complications", "Un rein qui se défend", "unique", 2,
    "Tumeur rénale de l’enfant comprimant l’artère : quel effet sur la tension ?",
    ["Hypertension"],
    ["Rénine", "Mesure au brassard adapté"],
    "Effet",
    "Elle se corrige souvent après la néphrectomie.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Hypertension", "Hypotension orthostatique", "Tension pincée", "Tension variable selon la fièvre")))
C(Carte("v71-297-14", "297-02", "sante-publique", "Une piste familiale", "unique", 1,
    "Cancer pédiatrique : quelle proportion relève d’une mutation constitutionnelle ?",
    ["≈ 10 %"],
    ["TP53, RB1", "Consultation d’oncogénétique"],
    "Proportion",
    "Elle justifie une consultation d’oncogénétique au moindre doute.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+≈ 10 %", "≈ 60 %", "≈ 80 %", "≈ 0,1 %")))
C(Carte("v71-297-15", "297-05", "imagerie", "Avant de le coucher", "unique", 1,
    "Treize ans, ne supporte plus la position allongée, ganglion au-dessus de la clavicule : quel cliché ?",
    ["Radiographie thoracique"],
    ["Masse médiastinale", "Assis"],
    "Examen",
    "Une masse médiastinale est à craindre.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Radiographie thoracique", "Panoramique dentaire", "Radiographie des sinus", "ASP")))
C(Carte("v71-297-16", "297-05", "complications", "Ne l’endormez pas", "unique", 1,
    "Trachée comprimée par une tumeur du thorax, douze ans : que risque-t-on en l’endormant ?",
    ["Arrêt respiratoire"],
    ["Collapsus des voies aériennes", "Demi-assis"],
    "Danger",
    "Le tonus musculaire maintenait les voies ouvertes.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Arrêt respiratoire", "Hémorragie digestive", "Hyperthermie", "Réaction allergique")))
C(Carte("v71-297-17", "297-05", "prises-en-charge", "Le geste le moins dangereux", "unique", 2,
    "Lymphome thoracique de l’enfant, trachée écrasée : où faire le prélèvement ?",
    ["Adénopathie périphérique"],
    ["Anesthésie locale", "Épanchement pleural sinon"],
    "Site",
    "Le liquide pleural ou la moelle conviennent aussi.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Adénopathie périphérique", "Masse par médiastinoscopie", "Foie", "Poumon par thoracotomie")))
C(Carte("v71-297-18", "297-05", "complications", "La tumeur fond trop vite", "unique", 2,
    "LAL-T à gros thymus, premier jour de chimiothérapie : quelle complication métabolique ?",
    ["Lyse tumorale"],
    ["Hyperhydratation, rasburicase", "Hyperkaliémie"],
    "Complication",
    "Hyperhydratation et rasburicase la préviennent.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Lyse tumorale", "Acidocétose", "Hypercalcémie", "Insuffisance surrénale")))
C(Carte("v71-297-19", "297-05", "imagerie", "Un ganglion et rien d’autre", "unique", 1,
    "Ganglion du cou indolore depuis deux mois, 15 ans : quelle imagerie simple d’abord ?",
    ["Radiographie du thorax"],
    ["Élargissement du médiastin", "Avant toute biopsie"],
    "Examen",
    "On cherche un élargissement du médiastin.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Radiographie du thorax", "Scanner cérébral", "Scintigraphie osseuse", "IRM du genou")))
C(Carte("v71-297-20", "297-05", "prises-en-charge", "Le laisser comme il est", "unique", 1,
    "Enfant qui étouffe à plat, masse du thorax : comment l’installer ?",
    ["Demi-assise"],
    ["Position qu’il choisit", "Transport médicalisé"],
    "Position",
    "On respecte la position que l’enfant choisit.",
    ("Société française de lutte contre les cancers et leucémies de l’enfant et de l’adolescent (SFCE) · Référentiel du collège de pédiatrie, item 297", "https://www.sfce.org"), saisie=unique("+Demi-assise", "Couché sur le dos", "Tête en bas", "Jambes surélevées")))
C(Carte("v71-297-21", "297-01", "sante-publique", "Une tumeur de tout-petits", "unique", 2,
    "Masse surrénalienne de l’enfant, catécholamines urinaires : à quel âge est-elle la plus fréquente ?",
    ["Avant 5 ans"],
    ["Crête neurale", "Régression spontanée possible"],
    "Âge",
    "Elle peut régresser seule chez le nourrisson.",
    ("INCa · Les cancers de l’enfant et de l’adolescent, données épidémiologiques (registres nationaux)", "https://www.e-cancer.fr"), saisie=unique("+Avant 5 ans", "Après 15 ans", "Vers 10 ans", "À l’âge adulte")))
C(Carte("v71-297-22", "297-01", "sante-publique", "Un message d’espoir", "unique", 2,
    "Tous cancers de l’enfant confondus : quelle proportion est en vie cinq ans après ?",
    ["Plus de 80 %"],
    ["Centres spécialisés, protocoles", "Séquelles à surveiller"],
    "Survie",
    "Les séquelles tardives sont à surveiller.",
    ("INCa · Les cancers de l’enfant et de l’adolescent, données épidémiologiques (registres nationaux)", "https://www.e-cancer.fr"), saisie=unique("+Plus de 80 %", "Moins de 10 %", "Environ 30 %", "Environ 50 %")))
