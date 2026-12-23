"""Item 215 · Purpuras chez l’adulte et l’enfant."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

HEMA = ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5")
DGS = ("DGS · Instruction relative à la prophylaxie des infections invasives à méningocoque, 2018", "https://solidarites.gouv.fr")
PNDS = ("HAS · PNDS Purpura thrombopénique immunologique de l’enfant et de l’adulte", "https://www.has-sante.fr")
PED = ("Collège national des pédiatres universitaires · Référentiel de pédiatrie", "https://www.cnpu.fr")

LOT = Lot(items=[215], theme={215: "hemato"}, icone={215: "droplet"}, etiquette={215: "Purpura"})
C = LOT.cartes.append

C(Carte("purp-def", "215-01", "signes", "Définition du purpura", "multi", 1,
    "Caractéristiques sémiologiques d’un purpura ?",
    ["Tache rouge pourpre ne s’effaçant pas à la vitropression"],
    ["Extravasation d’hématies", "Dégradation de l’hème"],
    "Vitropression",
    "Le purpura est une tache rouge pourpre, due à l’extravasation d’hématies dans le derme, qui ne s’efface pas à la vitropression (contrairement à un érythème ou un angiome). Il évolue selon la biligénie locale (rouge, bleu, vert, jaune). Formes : pétéchies (points), ecchymoses (nappes), vibices (stries).",
    HEMA, saisie=multiple("+Ne s’efface pas à la vitropression", "+Évolution vers le vert puis le jaune", "+Pétéchies, ecchymoses ou vibices", "S’efface à la vitropression", "Prurigineux", "Surélevé")))
C(Carte("purp-formes", "215-01", "signes", "Formes élémentaires", "match", 2,
    "Associe chaque terme à la lésion purpurique correspondante.",
    ["Pétéchie, ecchymose, vibice"],
    ["Points, nappes, stries", "Plis de flexion"],
    "Forme",
    "Pétéchies : petites taches punctiformes de 1 à 3 mm ; ecchymoses : nappes de plus grande taille à contours irréguliers ; vibices : stries linéaires dans les plis ou sur les zones de frottement. Un purpura ecchymotique ou nécrotique étendu chez un patient fébrile fait craindre un purpura fulminans.",
    HEMA, saisie=appariement(("Taches punctiformes de 1 à 3 mm", "Pétéchies"), ("Nappes à contours irréguliers", "Ecchymoses"), ("Stries linéaires dans les plis", "Vibices"))))
C(Carte("purp-vasc-thrombo", "215-02", "signes", "Vasculaire ou thrombopénique", "sort", 2,
    "Purpura vasculaire ou purpura thrombopénique ?",
    ["Vasculaire : infiltré, déclive, polymorphe ; thrombopénique : plan, muqueux, ecchymotique"],
    ["Palper la lésion", "Bulles hémorragiques buccales"],
    "Infiltré",
    "Purpura vasculaire : infiltré (palpable), déclive, prédominant aux membres inférieurs, polymorphe (papules, nécrose, livedo), sans saignement muqueux, avec signes extracutanés possibles (arthralgies, douleurs abdominales, atteinte rénale). Purpura thrombopénique : plan, non infiltré, pétéchial et ecchymotique, diffus, associé à des saignements muqueux (gingivorragies, épistaxis, bulles hémorragiques endobuccales).",
    HEMA, saisie=tri("Vasculaire", "Thrombopénique", a=["Purpura infiltré palpable", "Lésions nécrotiques", "Arthralgies et douleurs abdominales"], b=["Bulles hémorragiques endobuccales", "Gingivorragies", "Purpura plan non palpable"])))
C(Carte("purp-plaquettes", "215-02", "biologie", "Plaquettes et purpura", "slider", 2,
    "Seuil plaquettaire en dessous duquel apparaît habituellement un purpura thrombopénique ?",
    ["30 G/L"],
    ["Risque hémorragique", "Thrombopathie possible au-dessus"],
    "Seuil",
    "Un purpura thrombopénique apparaît habituellement en dessous de 30 G/L de plaquettes ; le risque hémorragique grave augmente en dessous de 10 à 20 G/L. Un purpura avec un chiffre de plaquettes normal oriente vers un purpura vasculaire ou une thrombopathie (aspirine, maladie de Willebrand, insuffisance rénale).",
    HEMA, saisie=curseur("Plaquettes (G/L)", 30, 0, 150, 10, "G/L")))
C(Carte("purp-gravite", "215-03", "signes", "Signes de gravité", "multi", 1,
    "Signes de gravité devant un purpura ?",
    ["Fièvre, extension rapide, nécrose, bulles endobuccales, choc, signes neurologiques"],
    ["Fulminans", "Hémorragie grave"],
    "Gravité",
    "Gravité infectieuse : fièvre, purpura extensif, nécrotique ou ecchymotique, signes de choc (purpura fulminans). Gravité hémorragique : bulles hémorragiques endobuccales, saignements muqueux actifs, hémorragie au fond d’œil, céphalées ou signes neurologiques (hémorragie intracrânienne), hématurie, ménorragies abondantes, plaquettes inférieures à 20 G/L. Gravité viscérale des vascularites : insuffisance rénale, douleurs abdominales.",
    HEMA, saisie=multiple("+Fièvre avec purpura extensif", "+Bulles hémorragiques endobuccales", "Céphalées anciennes connues", "+Signes de choc", "Pétéchies isolées des chevilles sous contention", "Ecchymose post-traumatique isolée")))
C(Carte("purp-scores", "215-03", "scores", "Score hémorragique du PTI", "truefalse", 3,
    "Gravité d’un purpura thrombopénique : vrai ou faux ?",
    ["Le score hémorragique clinique guide le traitement plus que le chiffre seul"],
    ["Score de Khellaf adulte", "Score de Buchanan enfant"],
    "Clinique",
    "Dans le PTI, la décision thérapeutique repose surtout sur le syndrome hémorragique (score de Khellaf chez l’adulte, score de Buchanan chez l’enfant) plus que sur le seul chiffre de plaquettes. Les bulles hémorragiques endobuccales, l’hématurie macroscopique, l’hémorragie digestive ou intracrânienne témoignent d’un risque grave.",
    PNDS, saisie=vrai_faux("V Les bulles endobuccales sont un signe de gravité | Les bulles endobuccales sont banales", "F Le chiffre de plaquettes suffit à juger la gravité | Le chiffre de plaquettes ne suffit pas à juger la gravité", "V Les signes neurologiques imposent un scanner en urgence | Les signes neurologiques permettent d’attendre", "V L’enfant sans saignement muqueux peut être surveillé | L’enfant sans saignement muqueux doit être transfusé")))
C(Carte("purp-fulminans", "215-04", "maladies", "Purpura fulminans", "multi", 1,
    "Critères du purpura fulminans en ville ?",
    ["Fièvre et purpura avec un élément nécrotique ou ecchymotique ≥ 3 mm"],
    ["Méningocoque", "Ne s’efface pas"],
    "Urgence absolue",
    "Tout patient présentant des signes infectieux et un purpura comportant au moins un élément nécrotique ou ecchymotique de diamètre supérieur ou égal à 3 mm, qui ne s’efface pas à la vitropression, doit être considéré comme un purpura fulminans (méningocoque le plus souvent, parfois pneumocoque) et recevoir immédiatement un antibiotique.",
    DGS, saisie=multiple("+Fièvre", "+Élément ecchymotique ou nécrotique", "Taille d’au moins 3 cm", "+Purpura ne s’effaçant pas", "Raideur de nuque", "Thrombopénie confirmée")))
C(Carte("purp-fulminans-ttt", "215-04", "medicaments", "Antibiothérapie du purpura fulminans", "single", 1,
    "Premier geste devant un purpura fulminans au domicile ?",
    ["Ceftriaxone IV ou IM immédiate"],
    ["Avant tout transfert", "Appeler le SAMU"],
    "Sans délai",
    "Devant un purpura fulminans, le premier geste est d’injecter immédiatement une C3G, au domicile, avant le transfert et sans attendre de prélèvement : ceftriaxone 1 à 2 g chez l’adulte, 50 à 100 mg/kg chez l’enfant (sans dépasser 1 g), par voie IV ou à défaut IM. Puis appel du SAMU et transfert médicalisé en réanimation, idéalement après hémocultures si elles ne retardent pas l’antibiotique.",
    DGS, saisie=unique("+Ceftriaxone IV ou IM immédiate", "Hémocultures puis antibiotique à l’hôpital", "Ponction lombaire d’abord", "Amoxicilline orale"),
    precisions=[P("Dose", "Ceftriaxone 1 à 2 g chez l’adulte ; 50 à 100 mg/kg chez l’enfant sans dépasser 1 g ; céfotaxime possible.")]))
C(Carte("purp-fulminans-suite", "215-04", "prises-en-charge", "Suite d’un purpura fulminans", "order", 2,
    "Ordonne la prise en charge d’un purpura fulminans.",
    ["C3G, SAMU, réanimation, déclaration ARS, prophylaxie des contacts"],
    ["Maladie à déclaration obligatoire", "Contacts proches"],
    "Chaîne",
    "Ordre : antibiotique immédiat sur place, appel du SAMU et transfert médicalisé, remplissage et réanimation (choc), signalement sans délai à l’ARS (infection invasive à méningocoque), antibioprophylaxie (rifampicine 2 jours, ou ciprofloxacine dose unique) et éventuelle vaccination des sujets contacts.",
    DGS, saisie=ordre("Injection de ceftriaxone", "Appel du SAMU", "Réanimation", "Signalement à l’ARS", "Prophylaxie des contacts")))
C(Carte("purp-examen", "215-05", "signes", "Examen d’un patient avec purpura", "multi", 2,
    "Éléments à rechercher à l’examen d’un purpura ?",
    ["Température, hémodynamique, muqueuses buccales, fond d’œil, adénopathies, splénomégalie"],
    ["Bulles endobuccales", "Syndrome tumoral"],
    "Complet",
    "Examen : constantes (température, pression artérielle, fréquence cardiaque, marbrures), caractéristiques du purpura (infiltré ou non, topographie, nécrose), examen de la cavité buccale (bulles hémorragiques), autres saignements, examen neurologique, syndrome tumoral (adénopathies, splénomégalie, hépatomégalie : hémopathie), signes extracutanés de vascularite (arthralgies, douleurs abdominales, bandelette urinaire), fond d’œil si thrombopénie profonde.",
    HEMA, saisie=multiple("+Examen de la cavité buccale", "+Recherche d’une splénomégalie", "Fond d’œil d’office", "+Température et pression artérielle", "Toucher rectal", "Biopsie cutanée au lit")))
C(Carte("purp-interrog", "215-05", "etiologies", "Interrogatoire", "multi", 2,
    "Éléments d’interrogatoire utiles devant un purpura ?",
    ["Médicaments récents, infection récente, voyage, antécédents hémorragiques"],
    ["Héparine", "Exposition tropicale"],
    "Contexte",
    "Interrogatoire : médicaments (héparine, antiagrégants, anticoagulants, nouveaux médicaments sur les 3 dernières semaines), infection virale récente (PTI de l’enfant), vaccination récente, voyage en zone d’endémie (paludisme, dengue), alcool, antécédents personnels et familiaux de saignements, grossesse, signes généraux.",
    HEMA, saisie=multiple("+Prise d’héparine", "+Infection virale récente", "Voyage en Bretagne", "+Antécédents familiaux de saignement", "Groupe sanguin des parents", "Profession du conjoint")))
C(Carte("purp-bio-urgence", "215-06", "biologie", "Examens en urgence", "multi", 1,
    "Examens biologiques urgents devant un purpura ?",
    ["NFS-plaquettes, frottis, hémostase, fibrinogène, groupe-RAI, créatinine"],
    ["Pseudothrombopénie", "CIVD"],
    "Urgence",
    "En urgence : NFS avec plaquettes (sur tube citraté si suspicion de pseudothrombopénie à l’EDTA), frottis sanguin (schizocytes, blastes), TP, TCA, fibrinogène, D-dimères (CIVD), groupe sanguin et RAI, créatinine et bandelette urinaire, hémocultures si fièvre (sans retarder l’antibiotique), bilan hépatique, LDH.",
    HEMA, saisie=multiple("+NFS-plaquettes", "+Frottis sanguin", "+TP, TCA, fibrinogène", "Dosage de la troponine", "Myélogramme systématique", "Biopsie cutanée en urgence")))
C(Carte("purp-pseudo", "215-06", "biologie", "Pseudothrombopénie", "single", 2,
    "Thrombopénie sans aucun saignement, amas plaquettaires au frottis : à faire ?",
    ["Contrôler sur tube citraté"],
    ["Agglutination à l’EDTA", "Faux résultat"],
    "Artefact",
    "Une thrombopénie sans syndrome hémorragique doit faire éliminer une fausse thrombopénie par agrégation des plaquettes au contact de l’EDTA : présence d’amas au frottis, contrôle de la numération sur tube citraté (ou héparinés), qui retrouve un chiffre normal.",
    HEMA, saisie=unique("+Contrôler sur tube citraté", "Transfuser des plaquettes", "Myélogramme", "Corticoïdes")))
C(Carte("purp-bio-orientation", "215-07", "biologie", "Bilan selon l’orientation", "match", 2,
    "Associe chaque orientation au bilan de première intention.",
    ["Vasculaire : BU, créatinine ; PTI : sérologies ; MAT : schizocytes"],
    ["Orientation clinique", "Biologie ciblée"],
    "Orientation",
    "Purpura vasculaire : bandelette urinaire, protéinurie, créatinine, cryoglobulinémie, complément, ANCA, facteurs antinucléaires, sérologies VHB et VHC, biopsie cutanée (IgA en immunofluorescence). Thrombopénie isolée évoquant un PTI : sérologies VIH, VHC, VHB, électrophorèse des protéines, anticorps antinucléaires. Microangiopathie thrombotique : schizocytes, haptoglobine, LDH, bilirubine libre, activité ADAMTS13.",
    HEMA, saisie=appariement(("Purpura vasculaire", "Bandelette urinaire et créatinine"), ("PTI de l’adulte", "Sérologies VIH, VHC, VHB"), ("Suspicion de MAT", "Schizocytes et haptoglobine"), ("Suspicion de CIVD", "Fibrinogène et D-dimères"))))
C(Carte("purp-myelo-ancien", "215-07", "biologie", "Myélogramme et PTI", "sort", 3,
    "PTI : ancienne règle ou règle actuelle ?",
    ["Actuel : pas de myélogramme systématique si tableau typique"],
    ["PNDS PTI", "Corticoïdes chez l’enfant"],
    "Myélogramme",
    "Ancienne pratique : myélogramme systématique avant toute corticothérapie chez l’enfant, et devant tout PTI de l’adulte. Recommandations actuelles (PNDS) : le myélogramme n’est pas indispensable si le tableau est typique (thrombopénie isolée, frottis normal, pas de syndrome tumoral) ; il reste indiqué si atypie, après 60 ans (myélodysplasie), en cas de cytopénie associée ou d’échec du traitement de première ligne.",
    PNDS, saisie=tri("Ancienne règle", "Règle actuelle", a=["Myélogramme avant toute corticothérapie de l’enfant", "Myélogramme systématique de l’adulte"], b=["Pas de myélogramme si tableau typique", "Myélogramme après 60 ans", "Myélogramme si autre cytopénie"])))
C(Carte("purp-etiologies", "215-08", "etiologies", "Grandes causes", "sort", 2,
    "Cause de purpura vasculaire ou thrombopénique ?",
    ["Vasculaire : IgA, cryoglobulinémie, Bateman ; thrombopénique : PTI, leucémie, CIVD"],
    ["Plaquettes normales", "Plaquettes basses"],
    "Mécanisme",
    "Purpuras vasculaires : infections (méningocoque, endocardite), vascularites (vascularite à IgA, cryoglobulinémie, vascularites à ANCA), purpura de Bateman (sénile), corticothérapie, scorbut, purpura mécanique. Purpuras thrombopéniques : périphériques (PTI, CIVD, MAT, thrombopénie induite par l’héparine, hypersplénisme, médicaments) et centraux (leucémie aiguë, aplasie, envahissement médullaire).",
    HEMA, saisie=tri("Vasculaire", "Thrombopénique", a=["Vascularite à IgA", "Cryoglobulinémie", "Purpura de Bateman"], b=["PTI", "Leucémie aiguë", "CIVD"])))
C(Carte("purp-infections", "215-08", "germes", "Causes infectieuses", "multi", 2,
    "Infections pouvant donner un purpura ?",
    ["Méningocoque, endocardite, paludisme, dengue, CMV, EBV, VIH"],
    ["Fièvre", "Voyage"],
    "Infectieux",
    "Causes infectieuses : bactériennes (méningocoque, pneumocoque, endocardite infectieuse, sepsis à Gram négatif avec CIVD, rickettsioses), parasitaires (paludisme à Plasmodium falciparum), virales (dengue et fièvres hémorragiques, CMV, EBV, VIH, parvovirus B19, VHC avec cryoglobulinémie). Chez l’enfant, le PTI suit souvent une infection virale.",
    HEMA, saisie=multiple("+Méningocoque", "+Endocardite infectieuse", "+Paludisme", "Grippe", "Gastro-entérite à rotavirus isolée", "Teigne")))
C(Carte("purp-iga", "215-08", "maladies", "Vascularite à IgA de l’enfant", "single", 2,
    "Enfant, purpura des jambes, arthralgies, douleurs abdominales, plaquettes normales : diagnostic ?",
    ["Vascularite à IgA"],
    ["Ex-purpura rhumatoïde", "Surveiller les urines"],
    "IgA",
    "La vascularite à IgA (anciennement purpura rhumatoïde, Henoch-Schönlein) est la vascularite la plus fréquente de l’enfant : purpura vasculaire infiltré déclive, arthralgies, douleurs abdominales (risque d’invagination), atteinte rénale (néphropathie à IgA) à dépister par bandelettes urinaires répétées pendant au moins 6 mois. Plaquettes normales.",
    PED, saisie=unique("+Vascularite à IgA", "PTI", "Leucémie aiguë", "Purpura fulminans")))
C(Carte("purp-urgence", "215-09", "prises-en-charge", "Mesures d’urgence", "multi", 2,
    "Mesures d’urgence devant un purpura thrombopénique grave ?",
    ["Arrêt des antiagrégants, pas d’IM, transfusion plaquettaire selon cause, IgIV et corticoïdes si PTI"],
    ["Hématome", "Transfusion inefficace dans le PTI"],
    "Hémorragie",
    "Mesures générales : hospitalisation si gravité, arrêt des médicaments favorisants (antiagrégants, AINS, anticoagulants), éviter les injections intramusculaires et les gestes invasifs, contraception ou traitement hormonal si ménorragies. Traitement selon la cause : PTI avec saignement grave, corticoïdes et immunoglobulines IV (transfusion plaquettaire seulement si hémorragie vitale) ; thrombopénie centrale, transfusion de plaquettes ; MAT, échanges plasmatiques ; TIH, arrêt de l’héparine et relais par un autre anticoagulant.",
    HEMA, saisie=multiple("+Arrêt des antiagrégants", "+Éviter les injections intramusculaires", "Corticothérapie inutile", "+Transfusion plaquettaire si thrombopénie centrale hémorragique", "Transfusion plaquettaire dans le PTI", "Héparine préventive")))
C(Carte("purp-pti-enfant", "215-09", "prises-en-charge", "PTI de l’enfant", "truefalse", 2,
    "PTI aigu de l’enfant après virose : vrai ou faux ?",
    ["Guérison spontanée fréquente ; traitement seulement si saignement muqueux"],
    ["Score de Buchanan", "Abstention fréquente"],
    "Bénin",
    "Le PTI de l’enfant survient souvent 2 à 3 semaines après une infection virale, avec une thrombopénie isolée parfois profonde. Il guérit spontanément en quelques semaines dans environ 80 % des cas. Abstention si pas de saignement muqueux ; corticoïdes ou immunoglobulines IV en cas de syndrome hémorragique muqueux. Éviter aspirine, AINS, injections IM et sports de contact.",
    PNDS, saisie=vrai_faux("V La guérison spontanée est la règle | Le passage à la chronicité est la règle", "F Une thrombopénie inférieure à 20 G/L impose une transfusion | Une thrombopénie inférieure à 20 G/L n’impose pas de transfusion", "V Les AINS et l’aspirine sont contre-indiqués | L’aspirine est recommandée", "V Les immunoglobulines IV sont utilisées si saignement muqueux | Les immunoglobulines IV sont contre-indiquées")))

# Reprise de l’historique de l’ancienne carte de l’item.
for carte in LOT.cartes:
    if carte.id == "purp-etiologies":
        carte.historique = "edn-215-08-v58"

# --- variantes 2026-12 ---
C(Carte("purp-v-fulm", "215-03", "prises-en-charge", "Gravité d’un purpura", "single", 5,
    "Enfant fébrile, purpura avec un élément nécrotique de 4 mm : premier geste ?",
    ["Ceftriaxone immédiate"],
    ["Fulminans", "Méningocoque", "Domicile"],
    "Sans attendre",
    "Purpura fébrile avec au moins un élément nécrotique ou ecchymotique ≥ 3 mm : purpura fulminans jusqu’à preuve du contraire. Injecter immédiatement une C3G (ceftriaxone IV ou IM), avant tout examen, puis transfert médicalisé en réanimation. Autres signes de gravité : extension rapide, choc, troubles de conscience.",
    DGS, saisie=unique("+Ceftriaxone immédiate", "Ponction lombaire première", "Numération plaquettaire avant décision", "Surveillance à domicile 24 h")))
C(Carte("purp-w-grav", "215-03", "signes", "Gravité d’un purpura", "single", 6,
    "Purpura thrombopénique : signe de gravité muqueux ?",
    ["Bulles hémorragiques buccales"],
    ["Bouche", "Muqueuses", "Risque cérébral"],
    "Saignement muqueux",
    "Gravité d’un purpura thrombopénique : bulles hémorragiques buccales, saignements muqueux (épistaxis, gingivorragies), hémorragie au fond d’œil, céphalées, plaquettes < 20 G/L.",
    HEMA, saisie=unique("+Bulles hémorragiques buccales", "Pétéchies des jambes", "Ecchymoses du tibia", "Purpura localisé aux points de pression")))
C(Carte("purp-w-urg1", "215-09", "medicaments", "Mesures d’urgence devant un purpura", "single", 6,
    "Purpura fulminans au domicile : antibiotique à injecter immédiatement ?",
    ["Ceftriaxone"],
    ["Céphalosporine", "IM ou IV", "Méningocoque"],
    "Antibiotique",
    "Purpura fulminans : ceftriaxone 1 g (adulte) ou 50 mg/kg (enfant) IV ou IM dès le domicile, ou céfotaxime, puis transfert médicalisé (SAMU) en réanimation.",
    DGS, saisie=unique("+Ceftriaxone", "Amoxicilline orale", "Vancomycine", "Ciprofloxacine par voie orale")))
C(Carte("purp-w-urg2", "215-09", "prises-en-charge", "Mesures d’urgence devant un purpura", "single", 6,
    "PTI avec hémorragie grave : traitement d’urgence associé aux corticoïdes ?",
    ["Immunoglobulines IV"],
    ["Polyvalentes", "Remontée rapide", "1 g/kg"],
    "Traitement rapide",
    "PTI avec syndrome hémorragique grave : immunoglobulines IV (1 g/kg J1 ± J2) + corticoïdes ; transfusion plaquettaire si hémorragie menaçante ; arrêt des antiagrégants.",
    PNDS, saisie=unique("+Immunoglobulines IV", "Héparine", "Vitamine K", "Splénectomie en urgence d’emblée")))
C(Carte("purp-w-diff1", "215-02", "signes", "Purpura vasculaire ou thrombopénique", "single", 6,
    "Purpura plan, pétéchial, avec gingivorragies : mécanisme le plus probable ?",
    ["Thrombopénie"],
    ["Muqueuses", "Non infiltré", "Plaquettes"],
    "Saignement muqueux",
    "Purpura thrombopénique : plan, non infiltré, pétéchial et ecchymotique, avec saignements muqueux. Purpura vasculaire : infiltré, déclive, sans saignement muqueux, plaquettes normales.",
    HEMA, saisie=unique("+Thrombopénie", "Vascularite", "Fragilité capillaire sénile", "Hypergammaglobulinémie de Waldenström")))
C(Carte("purp-w-diff2", "215-02", "signes", "Purpura vasculaire ou thrombopénique", "single", 6,
    "Purpura infiltré des membres inférieurs, plaquettes normales : mécanisme ?",
    ["Vasculaire"],
    ["Palpable", "Déclive", "Paroi"],
    "Lésion de la paroi",
    "Purpura vasculaire : lésion de la paroi des vaisseaux (vascularite, infection, cryoglobulinémie), infiltré, déclive, polymorphe, plaquettes normales.",
    HEMA, saisie=unique("+Vasculaire", "Thrombopénique", "Thrombopathique", "Lié à un déficit en facteurs de coagulation")))
C(Carte("purp-w-ex1", "215-05", "signes", "Examen d’un purpura", "single", 6,
    "Purpura : geste distinguant un purpura d’un érythème ?",
    ["Vitropression"],
    ["Ne s’efface pas", "Verre", "Pression"],
    "Manœuvre simple",
    "Purpura : tache rouge violacée qui ne s’efface pas à la vitropression (extravasation d’hématies). Un érythème s’efface.",
    HEMA, saisie=unique("+Vitropression", "Signe de Nikolsky", "Signe de Darier", "Dermographisme par grattage léger")))
C(Carte("purp-w-ex2", "215-05", "signes", "Examen d’un purpura", "single", 6,
    "Enfant fébrile avec purpura : geste d’examen indispensable ?",
    ["Déshabillage complet"],
    ["Peau entière", "Nécrose", "Diamètre"],
    "Inspection",
    "Tout enfant fébrile doit être entièrement déshabillé pour rechercher un purpura ; un élément nécrotique ou ecchymotique ≥ 3 mm définit le purpura fulminans.",
    DGS, saisie=unique("+Déshabillage complet", "Toucher rectal", "Otoscopie", "Mesure du périmètre crânien")))
C(Carte("purp-w-bio1", "215-06", "biologie", "Examens urgents devant un purpura", "single", 6,
    "Purpura : premier examen biologique urgent ?",
    ["NFS avec plaquettes"],
    ["Numération", "Hémogramme", "Frottis"],
    "Examen clé",
    "Purpura : NFS-plaquettes en urgence (et frottis), TP, TCA, fibrinogène (CIVD), hémocultures si fièvre ; ne doit pas retarder l’antibiotique en cas de purpura fulminans.",
    HEMA, saisie=unique("+NFS avec plaquettes", "Électrophorèse des protéines", "Sérologie VIH", "Recherche d’anticorps antinucléaires")))
C(Carte("purp-w-bio2", "215-06", "biologie", "Examens urgents devant un purpura", "single", 6,
    "Thrombopénie isolée découverte : examen à faire pour éliminer une fausse thrombopénie ?",
    ["Contrôle sur tube citraté"],
    ["EDTA", "Agrégats", "Artefact"],
    "Pseudo-thrombopénie",
    "Fausse thrombopénie à l’EDTA (agrégation in vitro) : vérifier au frottis (amas plaquettaires) et contrôler sur tube citraté.",
    HEMA, saisie=unique("+Contrôle sur tube citraté", "Myélogramme", "Biopsie ostéomédullaire", "Dosage du facteur Willebrand")))
C(Carte("purp-w-fulm", "215-04", "maladies", "Purpura fulminans", "single", 6,
    "Fièvre, purpura extensif avec élément nécrotique : diagnostic à évoquer ?",
    ["Purpura fulminans"],
    ["Méningocoque", "Choc", "Extension rapide"],
    "Urgence vitale",
    "Purpura fulminans : purpura fébrile extensif, nécrotique ou ecchymotique ≥ 3 mm, souvent méningococcique ; antibiotique immédiat puis transfert médicalisé.",
    DGS, saisie=unique("+Purpura fulminans", "Vascularite à IgA", "PTI aigu", "Purpura sénile de Bateman des avant-bras")))
C(Carte("purp-w-def", "215-01", "signes", "Définition du purpura", "single", 6,
    "Purpura : mécanisme de la lésion ?",
    ["Extravasation d’hématies dans le derme"],
    ["Vitropression", "Rouge", "Peau"],
    "Origine",
    "Purpura : tache rouge ou violacée ne s’effaçant pas à la vitropression, due à l’extravasation d’hématies dans le derme ; pétéchies, ecchymoses, vibices.",
    HEMA, saisie=unique("+Extravasation d’hématies dans le derme", "Vasodilatation capillaire", "Dépôt de mélanine", "Infiltration lymphocytaire de l’épiderme superficiel")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("purp-x-df1", "215-05", "signes", "Définition du purpura", "truefalse", 4,
    "Purpura : vrai ou faux ?",
    ["Vrai"],
    ["Hématies", "Pression", "Érythème"],
    "Définition",
    "Le purpura est une tache rouge violacée due à une extravasation d’hématies dans le derme ; elle ne s’efface pas à la vitropression. Un érythème s’efface.",
    HEMA, saisie=vrai_faux("V Il ne s’efface pas à la vitropression | Il s’efface à la vitropression",
                         "V Il traduit une extravasation d’hématies | Il traduit une vasodilatation simple",
                         "V Un érythème s’efface à la vitropression | Un érythème persiste à la vitropression")))
C(Carte("purp-x-pf1", "215-05", "signes", "Purpura fulminans", "single", 4,
    "Purpura fébrile : critère définissant un purpura fulminans ?",
    ["Élément nécrotique ou ecchymotique ≥ 3 mm"],
    ["Taille", "Nécrose", "Extension"],
    "Définition",
    "Purpura fulminans : purpura fébrile extensif comportant au moins un élément nécrotique ou ecchymotique ≥ 3 mm ; injection immédiate de ceftriaxone (ou céfotaxime) et appel du SAMU.",
    DGS, saisie=unique("+Élément nécrotique ou ecchymotique ≥ 3 mm", "Pétéchies isolées", "Purpura pétéchial limité aux membres inférieurs sans fièvre", "Érythème")))
C(Carte("purp-x-ex1", "215-05", "signes", "Examen d’un purpura", "multi", 5,
    "Purpura : éléments de l’examen clinique ?",
    ["Fréquence cardiaque", "Syndrome tumoral", "Signes extracutanés de vascularite", "Bulles hémorragiques buccales"],
    ["Hémodynamique", "Ganglions", "Articulations", "Muqueuses"],
    "Examen",
    "Examen d’un purpura : caractéristiques du purpura (pétéchial, ecchymotique, infiltré, nécrotique), température, fréquence cardiaque et pression artérielle, muqueuses (bulles hémorragiques), syndrome tumoral (adénopathies, splénomégalie), signes extracutanés de vascularite (arthralgies, douleurs abdominales, atteinte rénale), fond d’œil si thrombopénie profonde.",
    HEMA, saisie=multiple("+Fréquence cardiaque", "+Syndrome tumoral", "Signes de dysthyroïdie", "+Bulles hémorragiques buccales", "Réflexes ostéotendineux", "Périmètre crânien")))
C(Carte("purp-x-ex2", "215-05", "signes", "Purpura thrombopénique", "single", 5,
    "Thrombopénie profonde avec purpura : examen à la recherche d’un saignement grave ?",
    ["Fond d’œil"],
    ["Rétine", "Hémorragie", "Gravité"],
    "Gravité",
    "En cas de thrombopénie profonde, rechercher des signes de gravité hémorragique : bulles hémorragiques buccales, hémorragies au fond d’œil, céphalées (hémorragie intracrânienne), saignements viscéraux.",
    HEMA, saisie=unique("+Fond d’œil", "Électromyogramme", "Échographie cardiaque", "Ponction lombaire")))
C(Carte("purp-x-ex3", "215-05", "signes", "Purpura", "sort", 5,
    "Range chaque caractère de purpura selon son orientation habituelle.",
    ["Purpura infiltré, déclive"],
    ["Vaisseaux", "Plaquettes"],
    "Orientation",
    "Purpura vasculaire : infiltré, palpable, déclive, polymorphe, parfois nécrotique, avec signes extracutanés de vascularite. Purpura thrombopénique : pétéchial et ecchymotique, plan, non infiltré, avec bulles hémorragiques buccales possibles.",
    HEMA, saisie=tri("Vasculaire", "Thrombopénique", a=("Purpura infiltré, déclive", "Éléments nécrotiques", "Arthralgies associées"), b=("Pétéchies planes", "Bulles hémorragiques buccales", "Ecchymoses spontanées"))))
C(Carte("purp-x-in1", "215-05", "signes", "Interrogatoire d’un purpura", "single", 5,
    "Purpura : période d’introduction médicamenteuse à explorer ?",
    ["3 dernières semaines"],
    ["Iatrogénie", "Ordonnance", "Chronologie"],
    "Interrogatoire",
    "Interrogatoire d’un purpura : nouveaux médicaments sur les 3 dernières semaines (thrombopénie ou vascularite médicamenteuse), infection récente, vaccination, voyage, antécédents hémorragiques personnels et familiaux.",
    HEMA, saisie=unique("+3 dernières semaines", "Dernières 24 heures", "Dernières 10 années", "Période néonatale et petite enfance")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("purp-y-pf1", "215-04", "medicaments", "Purpura fulminans : antibiotique", "match", 5,
    "Associez le patient à la dose de ceftriaxone du purpura fulminans.",
    ["Adulte : 1 à 2 g", "Enfant : 50 à 100 mg/kg"],
    ["Poids", "Âge", "IM ou IV"],
    "Posologie",
    "Purpura fulminans : ceftriaxone immédiate, 1 à 2 g chez l’adulte, 50 à 100 mg/kg chez l’enfant (sans dépasser 1 g en extrahospitalier chez l’enfant selon les recommandations), IV ou IM, puis transfert médicalisé en réanimation.",
    DGS, saisie=appariement(("Adulte", "1 à 2 g"), ("Enfant", "50 à 100 mg/kg"), ("Voie", "IV ou IM"))))
C(Carte("purp-y-pf2", "215-04", "prises-en-charge", "Purpura fulminans : hémocultures", "truefalse", 5,
    "Purpura fulminans et prélèvements : vrai ou faux ?",
    ["Vrai"],
    ["Délai", "Prélèvement", "Antibiotique"],
    "Priorité",
    "Antibiotique immédiat, idéalement après hémocultures si elles ne retardent pas l’antibiotique ; la ponction lombaire n’est pas faite en urgence dans le purpura fulminans.",
    DGS, saisie=vrai_faux("V Les hémocultures ne retardent pas l’antibiotique | L’antibiotique attend le résultat des hémocultures",
                         "V L’antibiotique se donne au domicile | L’antibiotique se donne à l’arrivée en réanimation",
                         "V La ponction lombaire n’est pas urgente | La ponction lombaire précède l’antibiotique")))
C(Carte("purp-y-pf3", "215-04", "sante-publique", "Prophylaxie des contacts", "multi", 5,
    "Infection invasive à méningocoque : mesures autour du cas ?",
    ["Déclaration obligatoire", "Antibioprophylaxie des contacts", "Vaccination éventuelle des contacts"],
    ["ARS", "Entourage", "Rifampicine"],
    "Santé publique",
    "Infection invasive à méningocoque : déclaration obligatoire à l’ARS, antibioprophylaxie des sujets contacts (rifampicine 2 jours, ou ceftriaxone ou ciprofloxacine dose unique) et éventuelle vaccination des sujets contacts selon le sérogroupe.",
    DGS, saisie=multiple("+Déclaration obligatoire", "+Antibioprophylaxie des contacts", "+Vaccination éventuelle des contacts", "Éviction scolaire de la fratrie pendant un mois", "Désinfection du domicile")))
C(Carte("purp-y-pf4", "215-04", "medicaments", "Antibioprophylaxie méningocoque", "single", 5,
    "Sujet contact d’un méningocoque : alternative en dose unique à la rifampicine ?",
    ["Ciprofloxacine"],
    ["Oral", "Prophylaxie", "Contact"],
    "Prophylaxie",
    "Antibioprophylaxie des contacts : rifampicine pendant 2 jours, ou ciprofloxacine orale ou ceftriaxone en dose unique.",
    DGS, saisie=unique("+Ciprofloxacine", "Amoxicilline", "Doxycycline", "Métronidazole oral")))
C(Carte("purp-y-et1", "215-08", "etiologies", "Purpura infectieux", "multi", 5,
    "Infections à évoquer devant un purpura fébrile ?",
    ["Méningocoque", "Paludisme à P. falciparum", "Sepsis à Gram négatif avec CIVD", "Fièvres hémorragiques"],
    ["Voyage", "Coagulation", "Bactérie"],
    "Infections",
    "Purpura infectieux : méningocoque, sepsis à Gram négatif avec CIVD, endocardite, paludisme à Plasmodium falciparum, fièvres hémorragiques virales, viroses (EBV, CMV, VIH, dengue).",
    HEMA, saisie=multiple("+Méningocoque", "+Paludisme à P. falciparum", "+Sepsis à Gram négatif avec CIVD", "Rhinovirus", "Gale", "Teigne")))
C(Carte("purp-y-et2", "215-08", "maladies", "Vascularite à IgA", "truefalse", 5,
    "Vascularite à IgA de l’enfant : vrai ou faux ?",
    ["Vrai"],
    ["Rein", "Abdomen", "Suivi"],
    "Henoch-Schönlein",
    "Vascularite à IgA (anciennement purpura rhumatoïde, Henoch-Schönlein) : purpura déclive, arthralgies, douleurs abdominales (risque d’invagination), atteinte rénale à dépister par bandelettes urinaires répétées pendant au moins 6 mois.",
    PED, saisie=vrai_faux("V Les bandelettes urinaires sont répétées au moins 6 mois | Une bandelette urinaire unique suffit",
                         "V Une invagination intestinale est possible | Les douleurs abdominales sont sans risque",
                         "V Les plaquettes sont normales | Les plaquettes sont effondrées")))
C(Carte("purp-y-et3", "215-08", "etiologies", "Purpura thrombopénique", "multi", 5,
    "Causes de purpura thrombopénique ?",
    ["PTI post-viral", "Envahissement médullaire", "Thrombopénie induite par l’héparine", "CIVD"],
    ["Moelle", "Anticoagulant", "Virus"],
    "Plaquettes",
    "Thrombopénies : périphériques (PTI, souvent après une infection virale ; TIH ; CIVD ; hypersplénisme) ou centrales (envahissement médullaire, leucémie, aplasie).",
    HEMA, saisie=multiple("+PTI post-viral", "Carence en fer", "+Thrombopénie induite par l’héparine", "+CIVD", "Scorbut", "Purpura sénile de Bateman")))
C(Carte("purp-y-vt1", "215-02", "signes", "Purpura vasculaire ou thrombopénique", "truefalse", 4,
    "Distinguer les deux grands purpuras : vrai ou faux ?",
    ["Vrai"],
    ["Paroi", "Muqueuses", "Relief"],
    "Mécanisme",
    "Purpura vasculaire (lésion de la paroi des vaisseaux) : infiltré, prédominant aux membres inférieurs, polymorphe, avec signes extracutanés possibles (atteinte rénale, arthralgies). Purpura thrombopénique : plan, pétéchial, associé à des saignements muqueux (épistaxis, gingivorragies).",
    HEMA, saisie=vrai_faux("V Le purpura vasculaire est infiltré | Le purpura vasculaire est plan",
                          "V Le purpura thrombopénique s’associe à des saignements muqueux | Le purpura vasculaire s’associe à des bulles hémorragiques buccales",
                          "V Le purpura vasculaire prédomine aux membres inférieurs | Le purpura vasculaire prédomine au visage")))
C(Carte("purp-y-vt2", "215-02", "seuils", "Risque hémorragique grave", "range", 5,
    "Plaquettes sous lesquelles le risque hémorragique grave augmente (G/L) ?",
    ["10 à 20"],
    ["Thrombopénie", "Cérébral", "Muqueuses"],
    "Seuil",
    "Le purpura thrombopénique apparaît habituellement sous 30 G/L ; le risque hémorragique grave augmente en dessous de 10 à 20 G/L.",
    HEMA, saisie=intervalle("Plaquettes (G/L)", 10, 20, 0, 100, 5, "G/L")))
C(Carte("purp-y-vt3", "215-02", "etiologies", "Purpura sans thrombopénie", "single", 5,
    "Purpura plan, saignements muqueux, plaquettes normales : anomalie à rechercher ?",
    ["Thrombopathie"],
    ["Fonction plaquettaire", "Willebrand", "Aspirine"],
    "Plaquettes normales",
    "Purpura plan avec saignements muqueux mais plaquettes normales : thrombopathie (aspirine, insuffisance rénale, maladie de Willebrand).",
    HEMA, saisie=unique("+Thrombopathie", "Vascularite à IgA", "Déficit en facteur VIII", "Cryoglobulinémie")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("purp-u-edta1", "215-06", "biologie", "Fausse thrombopénie", "single", 5,
    "Thrombopénie à 30 G/L sans aucun saignement : vérification à faire ?",
    ["Recontrôle sur tube citraté"],
    ["EDTA", "Amas", "Frottis"],
    "Fausse thrombopénie",
    "Une thrombopénie sans syndrome hémorragique doit faire éliminer une fausse thrombopénie par agrégation des plaquettes au contact de l’EDTA : présence d’amas au frottis et recontrôle sur tube citraté qui retrouve un chiffre normal.",
    HEMA, saisie=unique("+Recontrôle sur tube citraté", "Transfusion plaquettaire immédiate", "Myélogramme en urgence", "Corticothérapie d’emblée")))
C(Carte("purp-u-edta2", "215-06", "biologie", "Purpura fébrile", "truefalse", 5,
    "Purpura en urgence et biologie : vrai ou faux ?",
    ["Hémogramme vite, sans retarder l’antibiotique"],
    ["Fulminans", "Plaquettes", "Hémostase"],
    "Priorité",
    "Devant un purpura : hémogramme avec frottis et hémostase en urgence ; ces examens ne doivent pas retarder l’antibiotique en cas de purpura fulminans ; une thrombopénie isolée asymptomatique fait éliminer une fausse thrombopénie à l’EDTA.",
    DGS, saisie=vrai_faux("V Les examens ne retardent pas la ceftriaxone d’un purpura fulminans | La ceftriaxone attend le résultat de l’hémogramme",
                          "V Des amas plaquettaires au frottis évoquent une fausse thrombopénie | Des amas plaquettaires confirment un PTI",
                          "V Un tube citraté permet de corriger le chiffre | Le tube citraté fausse le chiffre des plaquettes")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("purp-s-urg1", "215-09", "maladies", "PTI de l’enfant", "single", 5,
    "PTI aigu de l’enfant : évolution habituelle ?",
    ["Guérison spontanée en quelques semaines"],
    ["Post-viral", "80 %", "Bénin"],
    "Évolution",
    "Le PTI de l’enfant survient souvent 2 à 3 semaines après une infection virale ; il guérit spontanément en quelques semaines dans environ 80 % des cas ; traitement (corticoïdes, immunoglobulines IV) seulement si syndrome hémorragique muqueux ; arrêt des médicaments favorisants, pas d’injection IM.",
    PNDS, saisie=unique("+Guérison spontanée en quelques semaines", "Évolution vers une leucémie", "Splénectomie nécessaire", "Passage à la chronicité dans la majorité des cas")))
C(Carte("purp-s-urg2", "215-09", "prises-en-charge", "Gestes interdits", "single", 5,
    "Purpura thrombopénique : voie d’injection à proscrire ?",
    ["Intramusculaire"],
    ["Hématome", "Hémostase", "Saignement"],
    "Précautions",
    "Devant un purpura thrombopénique : pas d’injection intramusculaire, arrêt des antiagrégants et AINS, transfusion plaquettaire selon la cause (contre-indiquée dans le PTT, inefficace dans le PTI hors urgence vitale).",
    HEMA, saisie=unique("+Intramusculaire", "Intraveineuse", "Orale", "Sous-cutanée d’insuline")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("purp-g-gr1", "215-03", "seuils", "Purpura : plaquettes", "single", 6,
    "Purpura thrombopénique : seuil plaquettaire en dessous duquel le risque hémorragique grave augmente ?",
    ["20 G/L"],
    ["Seuil", "Hémorragie"],
    "Gravité",
    "Gravité d’un purpura : fièvre (purpura fulminans), extension rapide, nécrose, bulles hémorragiques buccales, hémorragie rétinienne ou neurologique ; thrombopénie < 20 G/L : risque grave, mais le score hémorragique clinique guide le traitement.",
    HEMA, saisie=unique("+20 G/L", "100 G/L", "150 G/L", "70 G/L")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("purp-f-def1", "215-01", "signes", "Purpura : évolution des couleurs", "single", 5,
    "Ecchymose qui passe du violet au vert puis au jaune : mécanisme ?",
    ["Biligénie locale"],
    ["Hémoglobine", "Dégradation"],
    "Évolution",
    "Purpura : tache rouge pourpre ne s’effaçant pas à la vitropression (extravasation d’hématies, contrairement à un érythème), évoluant selon la biligénie locale ; pétéchies, ecchymoses, vibices ; purpura nécrotique étendu fébrile : craindre un purpura fulminans.",
    HEMA, saisie=unique("+Biligénie locale", "Surinfection", "Vasodilatation", "Nécrose")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("purp-d-bio1", "215-07", "biologie", "Purpura vasculaire : bilan", "multi", 4,
    "Purpura vasculaire de l’adulte : examens de première intention ?",
    ["Créatinine, protéinurie, FAN, cryoglobulinémie, biopsie cutanée"],
    ["Vascularite", "Rein"],
    "Orientation",
    "Purpura vasculaire : hémogramme, créatinine, protéinurie, hématurie, électrophorèse des protéines, facteurs antinucléaires, ANCA, cryoglobulinémie, complément, sérologies VHB/VHC, biopsie cutanée. Thrombopénie isolée évoquant un PTI chez l’adulte : myélogramme non systématique, il reste indiqué si atypie, après 60 ans ou en cas d’échec du traitement de première ligne.",
    HEMA, saisie=multiple("+Protéinurie", "+Facteurs antinucléaires", "+Biopsie cutanée", "Myélogramme en première intention", "Dosage de la troponine")))
C(Carte("purp-d-bio2", "215-07", "biologie", "Myélogramme dans le PTI", "single", 5,
    "PTI de l’adulte : indication du myélogramme ?",
    ["Atypie, âge > 60 ans, échec du traitement"],
    ["Moelle", "Centrale"],
    "Indication",
    "Le myélogramme n’est pas systématique dans le PTI ; il est indiqué en cas d’anomalie d’une autre lignée, après 60 ans ou en cas d’échec de la première ligne.",
    HEMA, saisie=unique("+Atypie, âge > 60 ans, échec du traitement", "Dès le diagnostic, quel que soit l’âge", "Plaquettes à 100 G/L", "Purpura cutané isolé")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("purp-q2-ex1", "215-05", "signes", "Examen d’un purpura", "truefalse", 2,
    "Examen d’un patient porteur d’un purpura : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Vitropression"],
    "Examen",
    "Purpura : tache rouge violacée due à une extravasation d’hématies dans le derme, qui ne s’efface pas à la vitropression. Rechercher fièvre et signes de choc (purpura fulminans : injection immédiate de ceftriaxone), saignement muqueux, douleurs abdominales, arthralgies, bandelette urinaire, voyage en zone d’endémie.",
    PNDS, saisie=vrai_faux("V Ne s’efface pas à la vitropression | S’efface à la vitropression", "V Bandelette urinaire à faire | Bandelette sans intérêt", "V Fièvre + purpura : ceftriaxone immédiate | Fièvre + purpura : attendre la PL")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("purp-r2-def1", "215-01", "signes", "Purpura : reconnaître", "truefalse", 2,
    "Purpura : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Peau", "Vitropression"],
    "Définition",
    "Purpura : tache rouge pourpre due à l’extravasation d’hématies dans le derme, qui ne s’efface pas à la vitropression, contrairement à un érythème ; prédomine aux membres inférieurs et sur les zones de frottement. Un purpura nécrotique étendu chez un patient fébrile fait craindre un purpura fulminans (ceftriaxone immédiate).",
    HEMA, saisie=vrai_faux("V Ne s’efface pas à la vitropression | S’efface à la vitropression", "V Fièvre et nécrose : purpura fulminans | Fièvre et nécrose : simple virose", "V Zones déclives et de frottement | Visage en priorité")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("purp-w2-bio1", "215-07", "biologie", "Purpura : bilan orienté", "match", 3,
    "Associer chaque orientation de purpura thrombopénique au bilan de première intention.",
    ["Appariement"],
    ["Plaquettes", "Hémogramme"],
    "Orientation",
    "Thrombopénie isolée évoquant un PTI chez l’adulte : frottis, sérologies (VIH, VHC, VHB), bilan d’auto-immunité ; myélogramme non systématique : il reste indiqué si atypie (âge > 60 ans, anomalie d’une autre lignée, échec des corticoïdes). Microangiopathie thrombotique : schizocytes, LDH, bilirubine libre, haptoglobine, activité ADAMTS13. Bicytopénie ou pancytopénie : myélogramme, il est indiqué en cas d’anomalie d’une autre lignée.",
    PNDS, saisie=appariement(("Microangiopathie thrombotique", "Activité ADAMTS13"), ("PTI typique de l’adulte", "Sérologies virales"), ("Anomalie d’une autre lignée", "Myélogramme"))))

# --- couverture 2026-12 (vague 33) ---
C(Carte("purp-a3-pti1", "215-09", "prises-en-charge", "PTI de l’enfant : mesures", "multiple", 2,
    "PTI de l’enfant : mesures générales ?",
    ["Pas d’injection intramusculaire", "Pas d’aspirine ni d’AINS", "Éviter les sports de contact"],
    ["Plaquettes", "Virose"],
    "Mesures",
    "Le PTI de l’enfant survient souvent 2 à 3 semaines après une infection virale avec une thrombopénie isolée parfois profonde ; guérison spontanée fréquente ; mesures : pas d’injection IM, pas d’aspirine ni AINS, arrêt des médicaments favorisants, éviter les sports à risque, traitement hormonal si ménorragies ; corticoïdes ou immunoglobulines si saignement ; transfusion de plaquettes inefficace hors urgence vitale.",
    HEMA, saisie=multiple("+Pas d’injection intramusculaire", "+Pas d’aspirine ni d’AINS", "+Éviter les sports de contact", "Transfusion de plaquettes préventive", "Splénectomie d’emblée")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("purp-b3-will1", "215-02", "etiologies", "Purpura sans thrombopénie", "multiple", 2,
    "Purpura avec saignements muqueux et plaquettes normales : causes à évoquer ?",
    ["Maladie de Willebrand", "Prise d’antiagrégants", "Insuffisance rénale"],
    ["Purpura", "Hémostase"],
    "Plaquettes",
    "Purpura vasculaire : lésion de la paroi des vaisseaux, infiltré, avec signes extracutanés possibles (atteinte rénale, articulaire). Purpura plaquettaire : thrombopénie ou thrombopathie (maladie de Willebrand, antiagrégants, insuffisance rénale) : pétéchial, plan, saignements muqueux.",
    HEMA, saisie=multiple("+Maladie de Willebrand", "+Prise d’antiagrégants", "+Insuffisance rénale", "Vascularite à IgA", "Thrombopénie immunologique")))
C(Carte("purp-b3-iga1", "215-02", "complications", "Purpura vasculaire : atteintes", "multiple", 2,
    "Purpura vasculaire de l’enfant : atteintes extracutanées à rechercher ?",
    ["Atteinte rénale", "Douleurs abdominales", "Arthralgies"],
    ["Purpura", "Enfant"],
    "Extracutané",
    "Purpura vasculaire (vascularite à IgA de l’enfant) : purpura infiltré déclive avec signes extracutanés possibles : arthralgies, douleurs abdominales (invagination), atteinte rénale (hématurie, protéinurie à surveiller par bandelette urinaire).",
    PED, saisie=multiple("+Atteinte rénale", "+Douleurs abdominales", "+Arthralgies", "Gingivorragies profuses", "Hémoptysie massive")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("purp-e3-fv1", "215-07", "biologie", "Purpura fébrile : bilan", "multiple", 2,
    "Purpura fébrile aux urgences : bilan de première intention ?",
    ["Hémocultures", "Bilan de coagulation", "Hémogramme"],
    ["Peau", "Fièvre"],
    "Bilan",
    "Purpura : NFS-plaquettes et frottis d’emblée ; purpura fébrile : rechercher un purpura fulminans (antibiothérapie immédiate), hémocultures, bilan d’hémostase (CIVD), CRP, lactates ; purpura vasculaire : BU, protéinurie, créatinine, FAN, ANCA, cryoglobulinémie, complément ; PTI : sérologies VIH, VHC, VHB.",
    HEMA, saisie=multiple("+Hémocultures", "+Bilan de coagulation", "+Hémogramme", "Myélogramme en première intention", "Électromyogramme")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("purp-i3-bio1", "215-07", "biologie", "Purpura : bilan selon l’orientation", "multiple", 3,
    "Purpura thrombopénique de l’enfant : bilan de première intention ?",
    ["NFS avec frottis", "Myélogramme si atypie", "Recherche d’un purpura fulminans si fièvre"],
    ["Enfant", "Plaquettes"],
    "Bilan",
    "Purpura : NFS avec frottis, hémostase ; rechercher d’abord un purpura fulminans (fièvre) ; PTI de l’enfant typique (frottis normal, pas de syndrome tumoral) : myélogramme non systématique, il reste indiqué si atypie ou d’échec du traitement de première ligne ; bilan d’hémolyse (bilirubine libre) si anémie ; bilan d’auto-immunité selon le contexte.",
    HEMA, saisie=multiple("+NFS avec frottis", "+Myélogramme si atypie", "+Recherche d’un purpura fulminans si fièvre", "Myélogramme avant chaque corticothérapie", "Biopsie cutanée")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("purp-r3-dec1", "215-03", "prises-en-charge", "PTI : critère de décision thérapeutique", "unique", 2,
    "Purpura thrombopénique immunologique : critère principal pour décider de traiter ?",
    ["Syndrome hémorragique"],
    ["Plaquettes", "Saignement"],
    "Décision",
    "Gravité d’un purpura : purpura fébrile avec élément nécrotique = purpura fulminans (urgence) ; dans le PTI, la décision thérapeutique repose surtout sur le syndrome hémorragique (score hémorragique, bulles buccales, saignements muqueux) plus que sur le seul chiffre de plaquettes ; les hémorragies viscérales ou intracrâniennes témoignent d’un risque grave.",
    PNDS, saisie=unique("+Syndrome hémorragique", "Chiffre de plaquettes seul", "Âge du patient", "Taille de la rate")))
C(Carte("purp-r3-hor1", "215-09", "prises-en-charge", "PTI et ménorragies", "unique", 2,
    "PTI avec ménorragies : mesure associée ?",
    ["Traitement hormonal"],
    ["Plaquettes", "Règles"],
    "Mesures",
    "Mesures d’urgence devant un purpura thrombopénique : éviter les injections IM et les gestes invasifs, arrêt des médicaments favorisants (aspirine, AINS, anticoagulants), traitement hormonal si ménorragies ; le PTI de l’enfant survient souvent 2 à 3 semaines après une infection virale avec une thrombopénie isolée parfois profonde ; corticoïdes ou IgIV selon le syndrome hémorragique.",
    PNDS, saisie=unique("+Traitement hormonal", "Hystérectomie", "Anti-inflammatoires", "Aspirine")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("purp-s3-bio1", "215-06", "biologie", "Purpura : biologie urgente", "multiple", 2,
    "Purpura : examens biologiques à prescrire en urgence ?",
    ["NFS-plaquettes", "Frottis sanguin", "TP, TCA, fibrinogène", "Hémocultures si fièvre"],
    ["Purpura", "Bilan"],
    "Bilan",
    "Purpura : NFS-plaquettes en urgence avec frottis, hémostase (TP, TCA, fibrinogène), bandelette urinaire, hémocultures si fièvre ; une thrombopénie isolée asymptomatique fait éliminer une fausse thrombopénie à l’EDTA (contrôle sur citrate) ; le myélogramme n’est pas systématique.",
    HEMA, saisie=multiple("+NFS-plaquettes", "+Frottis sanguin", "+TP, TCA, fibrinogène", "+Hémocultures si fièvre", "Myélogramme systématique", "Électrophorèse de l’hémoglobine en urgence")))
C(Carte("purp-s3-pti1", "215-08", "etiologies", "Purpura post-viral de l’enfant", "unique", 2,
    "Enfant, purpura avec thrombopénie isolée trois semaines après une virose : diagnostic ?",
    ["Thrombopénie immunologique"],
    ["Enfant", "Plaquettes"],
    "Diagnostic",
    "Étiologies de purpura : thrombopénique (le PTI suit souvent une infection virale chez l’enfant, leucémie aiguë à éliminer si autre anomalie) ou vasculaire (vascularite à IgA, anciennement purpura rhumatoïde de Henoch-Schönlein, infections dont purpura fulminans) ; corticothérapie ou immunoglobulines selon la gravité du PTI.",
    PNDS, saisie=unique("+Thrombopénie immunologique", "Leucémie aiguë lymphoblastique", "Vascularite à IgA (Henoch-Schönlein)", "Purpura fulminans")))

# --- questions nouvelles v69 ---
C(Carte("v69-215-01", "215-03", "prises-en-charge", "Entourer les taches", "unique", 3,
    "Purpura fébrile : pourquoi entourer les taches au stylo ?",
    ["Suivre leur extension"],
    ["Enfant déshabillé", "Toutes les quelques minutes"],
    "Évolution rapide",
    "Un purpura qui s’étend en quelques dizaines de minutes signe la gravité : on déshabille, on trace le contour, on note l’heure et on n’attend pas pour traiter.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Suivre leur extension", "Mesurer la douleur", "Marquer une allergie", "Préparer une biopsie")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-215-01", "215-01", "signes", "Purpura", "unique", 5,
    "Purpura pigmentaire ancien : couleur laissée ?",
    ["Ocre"],
    ["Hémosidérine", "Jambes"],
    "Sémiologie",
    "L’hémosidérine déposée colore durablement la peau en brun ocre.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Ocre", "Blanche", "Bleu vif", "Noire")))
C(Carte("v70-215-02", "215-02", "signes", "Purpura", "unique", 5,
    "Purpura vasculaire : quel élément sémiologique le rend très probable ?",
    ["Relief palpable"],
    ["Polymorphe", "Orthostatisme"],
    "Sémiologie",
    "Infiltré, polymorphe (macules, papules, nécrose), déclive, orthostatique.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Relief palpable", "Localisation au visage", "Effacement au verre", "Plaquettes basses")))
C(Carte("v70-215-03", "215-03", "signes", "Purpura", "unique", 5,
    "Purpura fébrile : diamètre qui impose l’antibiotique immédiat ?",
    ["> 3 mm"],
    ["Un seul élément nécrotique ou ecchymotique", "Domicile"],
    "Seuil",
    "Un élément nécrotique ou ecchymotique ≥ 3 mm avec fièvre suffit.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+> 3 mm", "> 3 cm", "> 1 m", "> 10 cm")))
C(Carte("v70-215-04", "215-03", "prises-en-charge", "Purpura", "unique", 5,
    "Purpura aigu : que faire retirer au patient pour l’examiner ?",
    ["Tous ses vêtements"],
    ["Extension", "Entourer les lésions"],
    "Prise en charge",
    "Déshabiller entièrement : sièges, extension, éléments nécrotiques.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Tous ses vêtements", "Ses lunettes", "Sa montre", "Ses chaussures seulement")))
C(Carte("v70-215-05", "215-03", "signes", "Purpura", "unique", 5,
    "Purpura : quel signe hémodynamique précoce chez l’enfant en sepsis ?",
    ["Temps de recoloration allongé"],
    ["≥ 3 secondes", "Extrémités froides"],
    "Sémiologie",
    "TRC ≥ 3 s et tachycardie précèdent l’hypotension.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Temps de recoloration allongé", "Hypertension", "Hippocratisme", "Élargissement de la différentielle")))
C(Carte("v70-215-06", "215-03", "biologie", "Purpura", "unique", 5,
    "Purpura avec TP bas, D-dimères hauts, plaquettes basses : complication ?",
    ["CIVD"],
    ["Fibrinogène bas", "Sepsis"],
    "Biologie",
    "La CIVD est un marqueur de gravité d’un sepsis ou d’une leucémie promyélocytaire.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+CIVD", "Hémophilie", "Carence en vitamine K", "PTI")))
C(Carte("v70-215-07", "215-04", "complications", "Purpura fulminans", "unique", 5,
    "Purpura fulminans : complication endocrinienne hémorragique ?",
    ["Nécrose des surrénales"],
    ["Waterhouse-Friderichsen", "Collapsus"],
    "Repère",
    "Le syndrome de Waterhouse-Friderichsen est une hémorragie bilatérale des surrénales.",
    ("DGS · Instruction relative à la prophylaxie des infections invasives à méningocoque, 2018", "https://solidarites.gouv.fr"), saisie=unique("+Nécrose des surrénales", "Thyrotoxicose", "Hypothyroïdie", "Apoplexie hypophysaire")))
C(Carte("v70-215-08", "215-04", "prises-en-charge", "Purpura fulminans", "unique", 5,
    "Ceftriaxone indisponible devant un purpura fulminans : alternative ?",
    ["Amoxicilline"],
    ["Voie IV ou IM", "Sans attendre"],
    "Prise en charge",
    "Céfotaxime ou, à défaut, amoxicilline ; transport médicalisé vers la réanimation.",
    ("DGS · Instruction relative à la prophylaxie des infections invasives à méningocoque, 2018", "https://solidarites.gouv.fr"), saisie=unique("+Amoxicilline", "Azithromycine", "Vancomycine", "Doxycycline")))
C(Carte("v70-215-09", "215-06", "biologie", "Purpura", "unique", 5,
    "Purpura avec TCA allongé et TP normal : piste ?",
    ["Willebrand ou hémophilie"],
    ["Facteurs VIII, IX, XI", "Voie intrinsèque"],
    "Biologie",
    "TCA isolé : facteurs VIII, IX, XI, Willebrand, anticoagulant circulant.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Willebrand ou hémophilie", "Carence en vitamine K", "Cirrhose", "AVK")))
C(Carte("v70-215-10", "215-06", "biologie", "Purpura", "unique", 5,
    "Purpura vasculaire : analyse simple à répéter pendant 6 mois ?",
    ["Bandelette urinaire"],
    ["Protéinurie, hématurie", "Vascularite à IgA"],
    "Biologie",
    "L’atteinte rénale peut être retardée : bandelette régulière 6 mois à 1 an.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Bandelette urinaire", "Hémogramme complet", "Radio de thorax", "TSH")))
C(Carte("v70-215-11", "215-06", "biologie", "Purpura", "unique", 5,
    "Purpura avec pancytopénie au bilan : examen suivant ?",
    ["Myélogramme"],
    ["Blastes", "Aplasie"],
    "Exploration",
    "Deux ou trois lignées basses : analyse de moelle sans délai.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Myélogramme", "Coloscopie", "Écho-Doppler", "Test de Coombs")))
C(Carte("v70-215-12", "215-08", "germes", "Purpura", "unique", 5,
    "Purpura fébrile au retour d’Asie, douleurs rétro-orbitaires : virus ?",
    ["Dengue"],
    ["Aedes", "Thrombopénie"],
    "Microbiologie",
    "Dengue : fièvre, myalgies, thrombopénie, formes hémorragiques.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Dengue", "Zika néonatal", "Hépatite A", "Polio")))
C(Carte("v70-215-13", "215-09", "prises-en-charge", "Purpura", "unique", 5,
    "Thrombopénie sévère : quel soin d’hygiène adapter ?",
    ["Brossage de dents doux"],
    ["Gencives", "Rasoir électrique"],
    "Prise en charge",
    "Brosse souple, rasoir électrique, pas de prise rectale de température, laxatifs.",
    ("HAS · PNDS Purpura thrombopénique immunologique de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Brossage de dents doux", "Shampoing antifongique", "Coiffage quotidien", "Crème solaire")))
C(Carte("v70-215-14", "215-09", "prises-en-charge", "Purpura", "unique", 5,
    "Purpura fulminans : précaution d’hygiène pour les soignants ?",
    ["Masque chirurgical"],
    ["Gouttelettes", "24 h d’antibiotique"],
    "Prise en charge",
    "Précautions gouttelettes jusqu’à 24 h de traitement efficace.",
    ("HAS · PNDS Purpura thrombopénique immunologique de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Masque chirurgical", "Isolement strict 1 mois", "Aucune", "Combinaison étanche")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-215-15", "215-04", "signes", "Purpura fulminans", "unique", 4,
    "Purpura fulminans : que tracer sur la peau pour suivre l’extension ?",
    ["Contour des lésions"],
    ["Stylo", "Heure notée"],
    "Sémiologie",
    "Entourer les lésions pour juger de l’extension.",
    ("DGS · Instruction relative à la prophylaxie des infections invasives à méningocoque, 2018", "https://solidarites.gouv.fr"), saisie=unique("+Contour des lésions", "Trajet des veines", "Zone d’injection", "Lignes de Blaschko")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-215-16", "215-01", "signes", "Purpura", "unique", 3,
    "Vitropression d’un purpura : que se passe-t-il ?",
    ["Il persiste"],
    ["Verre transparent", "Sang hors des vaisseaux"],
    "Sémiologie",
    "Un érythème ou un angiome s’efface à la pression.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Il persiste", "Il blanchit", "Il s’étend", "Il gonfle")))
C(Carte("v70-215-17", "215-01", "signes", "Purpura", "unique", 4,
    "Plaque purpurique bleutée, mal limitée, qui change de couleur : quel nom ?",
    ["Ecchymose"],
    ["Biligénie", "Plusieurs centimètres"],
    "Sémiologie",
    "Pétéchies : points ; vibices : stries ; ecchymoses : nappes.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Ecchymose", "Pétéchie", "Télangiectasie", "Angiome")))
C(Carte("v70-215-18", "215-02", "etiologies", "Purpura", "unique", 6,
    "Purpura ecchymotique du dos des mains du sujet âgé : quelle cause ?",
    ["Fragilité cutanée"],
    ["Purpura de Bateman", "Dermatoporose"],
    "Étiologie",
    "Exposition solaire et corticoïdes l’aggravent ; bilan inutile si isolé.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Fragilité cutanée", "Thrombopénie", "Méningococcémie", "Carence en vitamine K")))
C(Carte("v70-215-19", "215-02", "etiologies", "Purpura", "unique", 6,
    "Purpura avec saignement gingival et poils en tire-bouchon : quelle carence ?",
    ["Vitamine C"],
    ["Périfolliculaire", "Dénutrition"],
    "Nutrition",
    "Le scorbut touche sujets isolés, alcooliques et anorexiques.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Vitamine C", "Vitamine B12", "Vitamine B1", "Zinc")))
C(Carte("v70-215-20", "215-08", "etiologies", "Vascularite à IgA", "unique", 6,
    "Vascularite à IgA de l’enfant : quelle urgence abdominale craindre ?",
    ["Invagination intestinale"],
    ["Hématome pariétal", "Échographie"],
    "Étiologie",
    "Elle est souvent iléo-iléale dans ce contexte.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Invagination intestinale", "Appendicite", "Sténose du pylore", "Volvulus sur bride")))
C(Carte("v70-215-21", "215-08", "complications", "Vascularite à IgA", "unique", 5,
    "Vascularite à IgA guérie : quelle surveillance prolonger ?",
    ["Bandelette urinaire"],
    ["Néphropathie retardée", "Au moins 6 mois"],
    "Complication",
    "L’atteinte rénale fait le pronostic.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Bandelette urinaire", "Numération plaquettaire", "Échographie cardiaque", "Radiographie des genoux")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-215-22", "215-03", "signes", "Purpura", "unique", 7,
    "Purpura et insuffisance rénale fébrile, confusion : quelle maladie ?",
    ["PTT"],
    ["ADAMTS13 effondré", "Schizocytes"],
    "Sémiologie",
    "Échanges plasmatiques en urgence.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+PTT", "PTI", "Hémophilie", "Scorbut")))
C(Carte("v70-215-23", "215-04", "sante-publique", "Purpura fulminans", "unique", 6,
    "Infections invasives à méningocoque : quelle saison en France ?",
    ["Hiver"],
    ["Pic de janvier à mars", "Suit la grippe"],
    "Santé publique",
    "Les sérogroupes B, W et Y dominent.",
    ("DGS · Instruction relative à la prophylaxie des infections invasives à méningocoque, 2018", "https://solidarites.gouv.fr"), saisie=unique("+Hiver", "Été", "Automne", "Printemps tardif")))
C(Carte("v70-215-24", "215-04", "mecanismes", "Purpura fulminans", "unique", 7,
    "Déficit de quel système expose aux méningococcies répétées ?",
    ["Complément terminal"],
    ["C5 à C9", "CH50 effondré"],
    "Mécanisme",
    "L’éculizumab crée le même risque.",
    ("DGS · Instruction relative à la prophylaxie des infections invasives à méningocoque, 2018", "https://solidarites.gouv.fr"), saisie=unique("+Complément terminal", "Facteurs de coagulation", "Surrénale", "Plaquettes")))
C(Carte("v70-215-25", "215-06", "biologie", "Purpura", "unique", 6,
    "Purpura vasculaire de l’adulte : quel dosage complète la bandelette urinaire ?",
    ["Créatininémie"],
    ["Glomérulonéphrite", "Protéinurie"],
    "Biologie",
    "Cryoglobuline et ANCA suivent selon le contexte.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Créatininémie", "Bilirubine", "Cystatine urinaire", "Rénine")))
C(Carte("v70-215-26", "215-09", "medicaments", "Purpura thrombopénique", "unique", 6,
    "Transfuser des plaquettes : pour quel purpura est-ce surtout inefficace ?",
    ["PTI"],
    ["Destruction immédiate", "Seulement si danger vital"],
    "Traitement",
    "On y associe alors immunoglobulines et corticoïdes.",
    ("HAS · PNDS Purpura thrombopénique immunologique de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+PTI", "Aplasie", "Chimiothérapie", "Myélodysplasie")))
C(Carte("v70-215-27", "215-09", "prises-en-charge", "Purpura", "unique", 6,
    "Purpura thrombopénique : quel sport interdire temporairement ?",
    ["Rugby"],
    ["Choc crânien", "Plaquettes < 50 G/L"],
    "Prise en charge",
    "Certificat de dispense à fournir.",
    ("HAS · PNDS Purpura thrombopénique immunologique de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+Rugby", "Marche", "Natation calme", "Yoga")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-215-28", "215-01", "signes", "Purpura", "unique", 6,
    "Purpura d’un patient alité : où regarder ?",
    ["Le dos"],
    ["Zones déclives", "Lombes et fesses"],
    "Sémiologie",
    "Chez le patient debout, ce sont les jambes.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Le dos", "Les paumes", "Le visage", "Le cuir chevelu")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-215-29", "215-03", "signes", "Purpura", "unique", 7,
    "Purpura vasculaire de l’enfant : quelle douleur doit faire consulter en urgence ?",
    ["Douleur abdominale intense"],
    ["Invagination ou hématome digestif", "Méléna"],
    "Sémiologie",
    "Échographie abdominale rapide.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Douleur abdominale intense", "Douleur dentaire", "Douleur du coude", "Douleur du talon")))
C(Carte("v70-215-30", "215-03", "etiologies", "Purpura", "unique", 7,
    "Purpura nécrotique des jambes avec livedo après une angiographie : quelle cause ?",
    ["Emboles de cholestérol"],
    ["Orteils pourpres, pouls présents", "Insuffisance rénale"],
    "Étiologie",
    "Éosinophilie fréquente.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Emboles de cholestérol", "Purpura de Bateman", "Scorbut", "Gale")))
C(Carte("v70-215-31", "215-05", "signes", "Purpura", "unique", 7,
    "Purpura : que rechercher en palpant l’abdomen ?",
    ["Splénomégalie"],
    ["Hémopathie ou hypertension portale", "Avec les ganglions"],
    "Sémiologie",
    "Absente dans le PTI.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Splénomégalie", "Globe vésical", "Hernie ombilicale", "Rein droit")))
C(Carte("v70-215-32", "215-06", "biologie", "Purpura", "unique", 6,
    "Purpura fébrile : quel prélèvement sanguin microbiologique faire sans retarder l’antibiotique ?",
    ["Hémoculture"],
    ["Avant ou juste après la dose", "PCR méningocoque aussi"],
    "Microbiologie",
    "La biopsie cutanée aide aussi.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Hémoculture", "Test à la tuberculine", "Sérologie de Lyme", "Dosage des ASLO")))
C(Carte("v70-215-33", "215-09", "prises-en-charge", "Purpura", "unique", 7,
    "Purpura fulminans en ville : à qui téléphoner juste après l’injection ?",
    ["SAMU (15)"],
    ["Transport médicalisé", "Réanimation prévenue"],
    "Acteur",
    "L’ARS est prévenue ensuite pour les contacts.",
    ("HAS · PNDS Purpura thrombopénique immunologique de l’enfant et de l’adulte", "https://www.has-sante.fr"), saisie=unique("+SAMU (15)", "ARS", "Médecin du travail", "Pharmacien de garde")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-215-34", "215-04", "prises-en-charge", "Purpura fulminans", "unique", 7,
    "Comment rechercher un purpura chez un enfant fébrile ?",
    ["Le déshabiller entièrement"],
    ["Répéter l’examen", "Vérifier la vitropression"],
    "Prise en charge",
    "Ombilic, plis et conjonctives inclus.",
    ("DGS · Instruction relative à la prophylaxie des infections invasives à méningocoque, 2018", "https://solidarites.gouv.fr"), saisie=unique("+Le déshabiller entièrement", "Regarder les mains", "Interroger les parents", "Doser les plaquettes")))
C(Carte("v71-215-01", "215-04", "medicaments", "Injection avant l’hôpital", "unique", 4,
    "Fièvre et taches violettes extensives au cabinet : quel geste avant le SAMU ?",
    ["Ceftriaxone immédiate"],
    ["Sans attendre la biologie", "IV ou IM"],
    "Geste",
    "1 à 2 g chez l’adulte, 50 à 100 mg/kg chez l’enfant. On appelle le 15 en même temps.",
    ("DGS · Instruction relative à la prophylaxie des infections invasives à méningocoque, 2018", "https://solidarites.gouv.fr"), saisie=unique("+Ceftriaxone immédiate", "Ponction lombaire", "Scanner", "Corticoïdes oraux")))
C(Carte("v71-215-02", "215-04", "maladies", "Purpura qui s’étend", "unique", 4,
    "Quelle forme foudroyante d’infection à méningocoque nécrose la peau ?",
    ["Purpura fulminans"],
    ["Choc septique", "Méningocoque"],
    "Urgence",
    "La mort peut survenir en quelques heures. Une seule tache de plus de 3 mm suffit.",
    ("DGS · Instruction relative à la prophylaxie des infections invasives à méningocoque, 2018", "https://solidarites.gouv.fr"), saisie=unique("+Purpura fulminans", "Purpura rhumatoïde", "Thrombopénie immune", "Scorbut")))
C(Carte("v71-215-03", "215-04", "medicaments", "Prophylaxie des proches", "unique", 6,
    "Contact d’un méningocoque, rifampicine contre-indiquée : quel comprimé unique ?",
    ["Ciprofloxacine"],
    ["500 mg chez l’adulte", "Dans les 24 heures"],
    "Médicament",
    "La ceftriaxone en une injection est l’autre solution, notamment chez la femme enceinte.",
    ("DGS · Instruction relative à la prophylaxie des infections invasives à méningocoque, 2018", "https://solidarites.gouv.fr"), saisie=unique("+Ciprofloxacine", "Amoxicilline", "Azithromycine", "Cotrimoxazole")))
C(Carte("v71-215-04", "215-04", "complications", "Glandes détruites", "unique", 8,
    "Quelles glandes nécrose le syndrome de Waterhouse-Friderichsen ?",
    ["Surrénales"],
    ["Syndrome de Waterhouse-Friderichsen", "Hydrocortisone"],
    "Glandes",
    "La nécrose hémorragique prive l’organisme de cortisol. On donne de l’hydrocortisone.",
    ("DGS · Instruction relative à la prophylaxie des infections invasives à méningocoque, 2018", "https://solidarites.gouv.fr"), saisie=unique("+Surrénales", "Parathyroïdes", "Thyroïde", "Hypophyse")))
C(Carte("v71-215-05", "215-04", "signes", "Entourer les taches", "unique", 4,
    "Purpura fébrile dans l’ambulance : que dessiner au stylo ?",
    ["Contour des lésions"],
    ["Heure notée", "Extension"],
    "Dessin",
    "Une tache qui déborde le trait en quelques minutes signe la gravité.",
    ("DGS · Instruction relative à la prophylaxie des infections invasives à méningocoque, 2018", "https://solidarites.gouv.fr"), saisie=unique("+Contour des lésions", "Trajet des veines", "Limites du foie", "Points d’injection")))
C(Carte("v71-215-06", "215-04", "sante-publique", "Saisonnalité", "unique", 3,
    "Méningococcies : quel moment de l’année en France concentre les cas ?",
    ["Hiver"],
    ["Avec la grippe", "Pic en janvier-mars"],
    "Saison",
    "L’épidémie de grippe favorise les infections invasives qui la suivent.",
    ("DGS · Instruction relative à la prophylaxie des infections invasives à méningocoque, 2018", "https://solidarites.gouv.fr"), saisie=unique("+Hiver", "Été", "Automne", "Mai et juin")))
C(Carte("v71-215-07", "215-04", "mecanismes", "Terrain immunitaire", "unique", 8,
    "Deux méningites à méningocoque chez un même adolescent : quel déficit chercher ?",
    ["Complément terminal"],
    ["C5 à C9", "Dosage du CH50"],
    "Déficit",
    "Sans complexe d’attaque membranaire, Neisseria survit. On vaccine largement ces patients.",
    ("DGS · Instruction relative à la prophylaxie des infections invasives à méningocoque, 2018", "https://solidarites.gouv.fr"), saisie=unique("+Complément terminal", "Déficit en IgE", "Agranulocytose", "Déficit en lymphocytes B isolé")))
C(Carte("v71-215-08", "215-04", "signes", "Examen de la peau", "unique", 2,
    "Que faire systématiquement avant de rassurer sur une fièvre d’enfant ?",
    ["Déshabiller entièrement"],
    ["Plis, fesses, plantes", "Lumière du jour"],
    "Geste",
    "On regarde aussi les conjonctives et la paume des mains, surtout sur peau foncée.",
    ("DGS · Instruction relative à la prophylaxie des infections invasives à méningocoque, 2018", "https://solidarites.gouv.fr"), saisie=unique("+Déshabiller entièrement", "Prendre la tension", "Regarder les tympans", "Peser")))
C(Carte("v71-215-09", "215-02", "seuils", "Plaquettes et peau", "unique", 4,
    "En dessous de quel taux de plaquettes la peau saigne-t-elle seule ?",
    ["30 G/L"],
    ["Pétéchies", "Bulles buccales plus bas"],
    "Seuil",
    "Un taux de 90 n’explique pas un purpura.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+30 G/L", "100 G/L", "150 G/L", "80 G/L")))
C(Carte("v71-215-10", "215-02", "etiologies", "Mains violettes de l’aîné", "unique", 2,
    "Taches violettes des avant-bras d’un aîné en bonne santé : quelle cause ?",
    ["Fragilité cutanée"],
    ["Purpura de Bateman", "Soleil et corticoïdes"],
    "Cause",
    "Aucun bilan n’est nécessaire si tout est typique.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Fragilité cutanée", "Leucémie", "Vascularite", "Maladie de Willebrand")))
C(Carte("v71-215-11", "215-02", "etiologies", "Gencives et ortolans", "unique", 4,
    "Purpura autour des poils et gencives gonflées : quel manque ?",
    ["Vitamine C"],
    ["Poils en tire-bouchon", "Régime pauvre en fruits"],
    "Carence",
    "Il touche des personnes isolées ou dénutries.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Vitamine C", "Vitamine A", "Vitamine B1", "Vitamine D")))
C(Carte("v71-215-12", "215-02", "mecanismes", "Plaquettes qui collent mal", "unique", 5,
    "Muqueuses qui saignent, plaquettes en nombre normal : quel mécanisme ?",
    ["Thrombopathie"],
    ["Aspirine ou insuffisance rénale", "Fonction altérée"],
    "Mécanisme",
    "Le nombre est bon, la qualité non.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Thrombopathie", "Déficit en facteur VIII", "Vascularite", "Excès de vitamine K")))
C(Carte("v71-215-13", "215-02", "signes", "Taches que l’on sent", "unique", 3,
    "Purpura des jambes : quel caractère oriente vers une vascularite ?",
    ["Relief palpable"],
    ["Aggravé debout", "Plaquettes normales"],
    "Caractère",
    "Un purpura plan oriente vers les plaquettes.",
    ("Collège français des enseignants d’hématologie · Référentiel, item 215", "https://doi.org/10.1016/B978-2-294-77587-5"), saisie=unique("+Relief palpable", "Disparition à la pression", "Couleur jaune", "Prurit isolé")))
