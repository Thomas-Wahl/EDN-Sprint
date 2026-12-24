"""Item 274 · Vomissements du nourrisson, de l’enfant et de l’adulte."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

PED = ("Collège national des pédiatres universitaires · Pédiatrie, item 274 Vomissements de l’enfant", "https://www.sfpediatrie.com")
CDU = ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 274 Vomissements de l’adulte", "https://www.snfge.org")
ANSM = ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr")

LOT = Lot(items=[274], theme={274: "ped"}, icone={274: "stomach"}, etiquette={274: "Vomissements"})
C = LOT.cartes.append

C(Carte("vomi-demarche-enfant", "274-01", "signes", "Démarche diagnostique chez l’enfant", "multi", 1,
    "Signes de gravité devant des vomissements de l’enfant ?",
    ["Vomissements bilieux, déshydratation, troubles neurologiques"],
    ["Couleur", "Déshydratation"],
    "Démarche",
    "Démarche : âge, caractère aigu ou chronique, aspect (alimentaire, bilieux, sanglant), fièvre, signes associés (diarrhée, douleur, céphalées), courbe de poids et de croissance, contexte. Signes de gravité : vomissements bilieux (occlusion, volvulus sur malrotation : urgence chirurgicale), déshydratation (perte de poids > 5-10 %), troubles de conscience ou signes d’hypertension intracrânienne, altération de l’état général, purpura, abdomen chirurgical, hématémèse.",
    PED, saisie=multiple("+Vomissements bilieux", "+Perte de poids supérieure à 5 %", "+Troubles de la conscience", "+Abdomen douloureux à la palpation", "Régurgitations sans retentissement", "Bon état général avec croissance normale")))
C(Carte("vomi-causes-enfant", "274-02", "etiologies", "Causes de vomissements chez l’enfant", "match", 1,
    "Associez chaque cause de vomissements à son âge ou contexte typique.",
    ["Sténose du pylore → nourrisson de 3 à 6 semaines"],
    ["Âge", "Chirurgie"],
    "Causes pédiatriques",
    "Nourrisson : reflux gastro-œsophagien, sténose hypertrophique du pylore (garçon de 3 à 6 semaines, vomissements en jet après un intervalle libre), invagination intestinale aiguë (3 mois à 3 ans, crises de pleurs et pâleur), volvulus sur malrotation (vomissements bilieux), allergie aux protéines du lait de vache, infections (gastro-entérite, pyélonéphrite, méningite, otite), hématome sous-dural (maltraitance), insuffisance surrénale (hyperplasie congénitale). Enfant : gastro-entérite, appendicite, intoxication, migraine et vomissements cycliques, tumeur de la fosse postérieure (vomissements matinaux), acidocétose diabétique.",
    PED, saisie=appariement(("Sténose hypertrophique du pylore", "Nourrisson de 3 à 6 semaines"), ("Invagination intestinale aiguë", "Crises de pleurs avec pâleur"), ("Volvulus sur malrotation", "Vomissements bilieux du nourrisson"), ("Tumeur de la fosse postérieure", "Vomissements matinaux avec céphalées"))))
C(Carte("vomi-examens", "274-03", "imagerie", "Examens si cause secondaire", "match", 3,
    "Associez chaque suspicion à l’examen de première intention.",
    ["Sténose du pylore → échographie abdominale"],
    ["Cocarde", "IRM"],
    "Examens",
    "Sténose du pylore : échographie (olive pylorique épaissie et allongée) ; ionogramme (alcalose métabolique hypochlorémique hypokaliémique). Invagination intestinale aiguë : échographie (image en cocarde ou en sandwich). Volvulus sur malrotation : échographie Doppler (inversion des vaisseaux mésentériques) et opacification digestive haute. Tumeur cérébrale ou hypertension intracrânienne : IRM cérébrale (scanner en urgence si IRM indisponible). Acidocétose : glycémie et cétonémie. Infection : ECBU, ponction lombaire selon la clinique.",
    PED, saisie=appariement(("Sténose du pylore", "Échographie abdominale"), ("Suspicion de tumeur de la fosse postérieure", "IRM cérébrale"), ("Suspicion d’acidocétose", "Glycémie et cétonémie"), ("Suspicion de malrotation", "Opacification digestive haute"))))
C(Carte("vomi-ttt-etio", "274-04", "prises-en-charge", "Traitement étiologique chez l’enfant", "match", 2,
    "Associez chaque cause au traitement étiologique.",
    ["Invagination intestinale → réduction par lavement"],
    ["Chirurgie", "Lavement"],
    "Étiologique",
    "Sténose du pylore : pylorotomie extramuqueuse (Fredet-Ramstedt) après correction de la déshydratation et de l’alcalose. Invagination intestinale aiguë : réduction par lavement hydrostatique ou pneumatique sous contrôle échographique ou radiologique, chirurgie en cas d’échec ou de perforation. Volvulus : chirurgie en urgence. Gastro-entérite : réhydratation orale. Reflux non compliqué : réassurance, épaississement du lait, pas d’IPP sans œsophagite.",
    PED, saisie=appariement(("Invagination intestinale aiguë", "Réduction par lavement"), ("Sténose du pylore", "Pylorotomie extramuqueuse"), ("Volvulus sur malrotation", "Chirurgie en urgence"), ("Gastro-entérite aiguë", "Solution de réhydratation orale"))))
C(Carte("vomi-ttt-sympto-enfant", "274-05", "medicaments", "Traitement symptomatique chez l’enfant", "multi", 2,
    "Traitement symptomatique des vomissements de l’enfant ?",
    ["Réhydratation orale fractionnée, ondansétron ponctuel"],
    ["SRO", "Antiémétiques"],
    "Symptomatique",
    "Réhydratation par solution de réhydratation orale en petites quantités fractionnées et fréquentes, réalimentation précoce ; réhydratation intraveineuse si déshydratation sévère ou échec. Ondansétron en dose unique orale possible aux urgences dans la gastro-entérite (après 6 mois) pour faciliter la réhydratation orale. Le métoclopramide est contre-indiqué avant 1 an et déconseillé chez l’enfant (syndromes extrapyramidaux), la dompéridone n’est pas recommandée (risque cardiaque, efficacité non démontrée).",
    ANSM, saisie=multiple("+Réhydratation orale fractionnée", "+Ondansétron en dose unique aux urgences", "+Réalimentation précoce", "+Perfusion si déshydratation sévère", "Métoclopramide chez le nourrisson", "Jeûne prolongé de 48 h")))
C(Carte("vomi-aigu-chronique", "274-06", "signes", "Symptômes orientant le diagnostic", "sort", 2,
    "Vomissements : orientation aiguë ou chronique ?",
    ["Gastroparésie diabétique : chronique"],
    ["Durée", "Aspect"],
    "Orientation",
    "Aigus (quelques jours) : gastro-entérite, intoxication alimentaire, occlusion, pancréatite, cholécystite, appendicite, infarctus inférieur, méningite, hypertension intracrânienne, colique néphrétique, médicaments, acidocétose. Chroniques (> 1 mois) : gastroparésie (diabète), sténose pyloro-duodénale (ulcère, cancer), grossesse, syndrome d’hyperémèse cannabinoïde, vomissements provoqués (troubles des conduites alimentaires), insuffisance surrénale, insuffisance rénale. Aspect : alimentaires tardifs (sténose gastrique), bilieux (obstacle sous-vatérien), fécaloïdes (occlusion basse).",
    CDU, saisie=tri("Aiguë", "Chronique", a=["Occlusion intestinale", "Pancréatite aiguë", "Méningite"], b=["Gastroparésie diabétique", "Hyperémèse cannabinoïde", "Sténose pyloro-duodénale ulcéreuse"])))
C(Carte("vomi-causes-adulte", "274-07", "etiologies", "Causes digestives et extradigestives", "sort", 1,
    "Cause digestive ou extradigestive de vomissements ?",
    ["Hypercalcémie : extradigestive"],
    ["Métabolique", "Neurologique"],
    "Causes",
    "Digestives : occlusion, gastro-entérite, pancréatite, cholécystite, hépatite aiguë, appendicite, sténose ulcéreuse, gastroparésie. Extradigestives : neurologiques (hypertension intracrânienne, méningite, migraine, vertige), métaboliques et endocriniennes (acidocétose, hypercalcémie, hyponatrémie, insuffisance surrénale, urémie), médicaments (chimiothérapie, opioïdes, digoxine, AINS, metformine), toxiques (alcool, cannabis, monoxyde de carbone), grossesse, infarctus inférieur, colique néphrétique, glaucome aigu, causes psychiatriques.",
    CDU, saisie=tri("Digestive", "Extradigestive", a=["Pancréatite aiguë", "Occlusion du grêle", "Hépatite aiguë"], b=["Hypercalcémie", "Hypertension intracrânienne", "Infarctus inférieur", "Intoxication au monoxyde de carbone"])))
C(Carte("vomi-pec-adulte", "274-08", "medicaments", "Prise en charge des vomissements de l’adulte", "multi", 2,
    "Principes de prise en charge des vomissements de l’adulte ?",
    ["Traiter la cause, réhydrater, antiémétique si besoin"],
    ["Occlusion", "Métoclopramide"],
    "Prise en charge",
    "Traiter la cause, corriger la déshydratation et les troubles hydroélectrolytiques (hypokaliémie, alcalose métabolique), sonde nasogastrique en aspiration en cas d’occlusion. Antiémétiques sur une courte durée : métoclopramide (5 jours maximum, risque de syndrome extrapyramidal et de dyskinésies tardives, contre-indiqué dans la maladie de Parkinson), dompéridone (risque d’allongement du QT), sétrons (chimiothérapie). Les prokinétiques sont contre-indiqués en cas d’occlusion mécanique. Mesures non médicamenteuses : fractionnement des repas, arrêt des médicaments en cause.",
    ANSM, saisie=multiple("+Corriger l’hypokaliémie", "+Sonde nasogastrique en cas d’occlusion", "+Métoclopramide sur 5 jours maximum", "+Arrêt d’un médicament responsable", "Prokinétique dans une occlusion mécanique", "Métoclopramide dans la maladie de Parkinson")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "vomi-demarche-enfant": "edn-274-01-v58",
    "vomi-causes-enfant": "edn-274-02-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("vomi-w-pec", "274-08", "medicaments", "Traitement des vomissements de l’enfant", "single", 6,
    "Gastroentérite de l’enfant avec vomissements : antiémétique recommandé ?",
    ["Aucun en routine"],
    ["SRO", "Petites quantités", "Réhydratation"],
    "Priorité hydratation",
    "Gastroentérite de l’enfant : réhydratation orale fractionnée par SRO ; pas d’antiémétique en routine (métopimazine et dompéridone non recommandées, métoclopramide contre-indiqué avant 18 ans).",
    ANSM, saisie=unique("+Aucun en routine", "Métoclopramide", "Dompéridone", "Ondansétron intraveineux de première intention")))
C(Carte("vomi-w-dem", "274-01", "signes", "Démarche diagnostique", "single", 6,
    "Nourrisson, vomissements verts (bilieux) : diagnostic à évoquer en urgence ?",
    ["Occlusion par volvulus"],
    ["Bile", "Malrotation", "Urgence chirurgicale"],
    "Couleur",
    "Vomissements bilieux du nourrisson = occlusion jusqu’à preuve du contraire (volvulus sur malrotation) : avis chirurgical et échographie en urgence. Autres signes d’alerte : déshydratation, fontanelle bombée.",
    PED, saisie=unique("+Occlusion par volvulus", "Reflux gastro-œsophagien", "Allergie au lait", "Erreur diététique liée à des biberons trop volumineux")))
C(Carte("vomi-w-sympt", "274-06", "signes", "Vomissements aigus ou chroniques", "single", 6,
    "Vomissements matinaux à jeun et céphalées depuis 3 semaines : orientation ?",
    ["Hypertension intracrânienne"],
    ["Fond d’œil", "Tumeur cérébrale", "Céphalées"],
    "Cause neurologique",
    "Vomissements chroniques avec céphalées matinales, troubles visuels ou du comportement : HTIC (tumeur de fosse postérieure), imagerie cérébrale urgente. Aigu fébrile : infection, méningite.",
    PED, saisie=unique("+Hypertension intracrânienne", "Gastroentérite", "Migraine", "Reflux gastro-œsophagien de l’enfant d’âge scolaire")))
C(Carte("vomi-w-causes", "274-02", "etiologies", "Causes de vomissements de l’enfant", "single", 6,
    "Nourrisson de 5 semaines, vomissements en jet, faim persistante : diagnostic ?",
    ["Sténose du pylore"],
    ["Olive", "Alcalose", "Garçon"],
    "Obstacle gastrique",
    "Sténose hypertrophique du pylore : 3-6 semaines, vomissements en jet après un intervalle libre, faim, alcalose hypochlorémique ; échographie ; pylorotomie après correction métabolique.",
    PED, saisie=unique("+Sténose du pylore", "Invagination", "Méningite", "Reflux gastro-œsophagien physiologique du nourrisson")))
C(Carte("vomi-w-extra", "274-07", "etiologies", "Causes extradigestives", "single", 6,
    "Enfant diabétique connu, vomissements, polypnée : cause métabolique à éliminer ?",
    ["Acidocétose diabétique"],
    ["Glycémie capillaire", "Cétonurie", "Kussmaul"],
    "Décompensation métabolique",
    "Causes extradigestives : infections (ORL, urinaire, méningite), neurologiques (HTIC), métaboliques (acidocétose, insuffisance surrénale), toxiques et médicamenteuses, psychogènes.",
    PED, saisie=unique("+Acidocétose diabétique", "Hypothyroïdie", "Hypocalcémie", "Hypoglycémie isolée sans cétose chez un enfant sain")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("vomi-q-ch1", "274-06", "etiologies", "Vomissements chroniques : causes", "multi", 5,
    "Vomissements chroniques : causes à évoquer ?",
    ["Gastroparésie diabétique", "Grossesse", "Troubles des conduites alimentaires"],
    ["Durée", "Récurrence", "Non digestif"],
    "Causes",
    "Vomissements aigus : gastroentérite, occlusion, pancréatite, toxiques, méningite ; chroniques : gastroparésie, grossesse, troubles des conduites alimentaires, cannabis, hypertension intracrânienne (tumeur de fosse postérieure : vomissements matinaux en jet, céphalées → imagerie cérébrale urgente).",
    CDU, saisie=multiple("+Gastroparésie diabétique", "+Grossesse", "+Troubles des conduites alimentaires", "Appendicite aiguë", "Intoxication au monoxyde de carbone")))
C(Carte("vomi-q-ch2", "274-06", "etiologies", "Cannabis", "single", 6,
    "Vomissements cycliques soulagés par les douches chaudes : cause ?",
    ["Cannabis"],
    ["Hyperémèse", "Consommation", "Bain"],
    "Cause",
    "Le syndrome d’hyperémèse cannabinoïde associe vomissements cycliques chez un consommateur chronique de cannabis, soulagés par les douches ou bains chauds.",
    CDU, saisie=unique("+Cannabis", "Alcool", "Tabac", "Caféine à forte dose")))
C(Carte("vomi-q-ch3", "274-06", "signes", "Fosse postérieure", "single", 5,
    "Enfant, vomissements matinaux et ataxie progressive : examen urgent ?",
    ["IRM cérébrale"],
    ["Fosse postérieure", "Tumeur", "Cervelet"],
    "Examen",
    "Des vomissements matinaux avec céphalées ou ataxie chez l’enfant évoquent une tumeur de fosse postérieure : imagerie cérébrale urgente.",
    PED, saisie=unique("+IRM cérébrale", "Échographie abdominale", "Fibroscopie œsogastrique", "Bilan hépatique")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("vomi-j-dem1", "274-01", "signes", "Vomissements de l’enfant : HTIC", "single", 5,
    "Enfant, vomissements matinaux en jet sans nausée, céphalées : cause à évoquer ?",
    ["Hypertension intracrânienne"],
    ["Imagerie cérébrale", "Fond d’œil"],
    "Orientation",
    "Démarche : caractère aigu ou chronique, aspect (bilieux, sanglant), signes de gravité (déshydratation, troubles neurologiques, altération de l’état général). Vomissements matinaux en jet avec céphalées : HTIC (tumeur cérébrale), imagerie en urgence.",
    PED, saisie=unique("+Hypertension intracrânienne", "Reflux gastro-œsophagien", "Gastroentérite virale", "Sténose hypertrophique du pylore")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("vomi-g-cau1", "274-07", "etiologies", "Vomissements : causes extradigestives", "multi", 5,
    "Causes extradigestives de vomissements ?",
    ["Hypercalcémie", "Hypertension intracrânienne", "Grossesse"],
    ["Métabolique", "Neurologique"],
    "Étiologie",
    "Digestives : gastro-entérite, occlusion, sténose ulcéreuse, pancréatite, cholécystite. Extradigestives : médicaments (opioïdes, chimiothérapie, digitaliques), métaboliques (acidocétose, hypercalcémie, insuffisance rénale), neurologiques (HTIC, migraine, vertige), grossesse, infarctus inférieur.",
    CDU, saisie=multiple("+Hypercalcémie", "+Hypertension intracrânienne", "+Grossesse", "Hypokaliémie isolée", "Hyperthyroïdie infraclinique")))
C(Carte("vomi-g-pec1", "274-08", "medicaments", "Métoclopramide : contre-indications", "truefalse", 5,
    "Antiémétiques : vrai ou faux ?",
    ["Prokinétique contre-indiqué si occlusion"],
    ["Dopamine", "Parkinson"],
    "Prescription",
    "Traiter la cause et réhydrater ; antiémétique seulement si besoin, en cure courte. Métoclopramide : contre-indiqué en cas d’occlusion mécanique, dans la maladie de Parkinson, chez l’enfant (syndrome extrapyramidal). Dompéridone : risque d’allongement du QT.",
    ANSM, saisie=vrai_faux("V Le métoclopramide expose à un syndrome extrapyramidal | Le métoclopramide protège du syndrome extrapyramidal",
                          "V La dompéridone peut allonger le QT | La dompéridone raccourcit le QT",
                          "F Le métoclopramide convient à un parkinsonien | Le métoclopramide est contre-indiqué chez un parkinsonien")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("vomi-e-pyl1", "274-02", "prises-en-charge", "Sténose du pylore : traitement", "single", 4,
    "Sténose du pylore : traitement ?",
    ["Pylorotomie après correction"],
    ["Alcalose", "Hypochlorémie", "Chirurgie"],
    "Traitement",
    "Sténose hypertrophique du pylore (nourrisson de 3 à 6 semaines, vomissements en jet après un intervalle libre) : pylorotomie après correction des troubles métaboliques (alcalose hypochlorémique, hypokaliémie).",
    PED, saisie=unique("+Pylorotomie après correction", "Pylorotomie immédiate", "Épaississement du lait", "IPP")))
C(Carte("vomi-e-aplv1", "274-02", "etiologies", "Vomissements et APLV", "single", 5,
    "Nourrisson, vomissements, eczéma et diarrhée glaireuse depuis l’introduction du lait infantile : cause ?",
    ["Allergie aux protéines du lait de vache"],
    ["Éviction", "Hydrolysat", "Atopie"],
    "Cause",
    "L’allergie aux protéines du lait de vache donne vomissements, diarrhée, rectorragies, eczéma, cassure pondérale ; éviction avec hydrolysat poussé.",
    PED, saisie=unique("+Allergie aux protéines du lait de vache", "Sténose du pylore", "RGO physiologique", "Invagination")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("vomi-t-ped1", "274-05", "medicaments", "Antiémétiques chez l’enfant", "truefalse", 4,
    "Vomissements de l’enfant : vrai ou faux ?",
    ["Évaluer"],
    ["Extrapyramidal", "Réhydratation"],
    "Traitement",
    "Le traitement repose sur la réhydratation orale ; le métoclopramide est contre-indiqué avant 1 an et déconseillé chez l’enfant (syndromes extrapyramidaux) ; la dompéridone n’est pas recommandée (risque cardiaque) ; l’ondansétron peut se discuter après 6 mois aux urgences en cas de gastroentérite.",
    ANSM, saisie=vrai_faux("V Métoclopramide contre-indiqué avant 1 an | Métoclopramide en première intention avant 1 an", "V Dompéridone non recommandée | Dompéridone en première intention", "V Réhydratation orale d’abord | Antiémétique avant la réhydratation")))
C(Carte("vomi-t-ped2", "274-05", "medicaments", "Risque du métoclopramide", "single", 4,
    "Métoclopramide chez l’enfant : effet indésirable redouté ?",
    ["Syndrome extrapyramidal"],
    ["Dyskinésie", "Dopamine"],
    "Effets indésirables",
    "Métoclopramide : syndromes extrapyramidaux (dyskinésies aiguës), d’où sa contre-indication avant 1 an.",
    ANSM, saisie=unique("+Syndrome extrapyramidal", "Hépatite", "Agranulocytose", "Hypoglycémie")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("vomi-i-tre1", "274-04", "prises-en-charge", "Vomissements de l’enfant : traitement étiologique", "match", 4,
    "Cause de vomissements et traitement : appariez.",
    ["Appariement"],
    ["Nourrisson", "Étiologie"],
    "Traitement",
    "Sténose du pylore : pylorotomie extramuqueuse (Fredet-Ramstedt) après correction de la déshydratation et de l’alcalose. Invagination intestinale aiguë : désinvagination pneumatique sous contrôle échographique ou radiologique. Reflux non compliqué : épaississement du lait, réassurance. Allergie aux protéines du lait de vache : hydrolysat poussé.",
    PED, saisie=appariement(("Sténose du pylore", "Pylorotomie extramuqueuse"), ("Invagination intestinale aiguë", "Désinvagination pneumatique"), ("Reflux non compliqué", "Épaississement du lait"), ("Allergie au lait de vache", "Hydrolysat poussé"))))
C(Carte("vomi-i-tre2", "274-04", "prises-en-charge", "Sténose du pylore : préopératoire", "order", 4,
    "Sténose hypertrophique du pylore : séquence ?",
    ["Correction de la déshydratation et de l’alcalose", "Pylorotomie extramuqueuse", "Réalimentation progressive"],
    ["Fredet-Ramstedt", "Hypochlorémie"],
    "Pylore",
    "La sténose du pylore n’est pas une urgence chirurgicale : correction préalable de la déshydratation et de l’alcalose hypochlorémique, puis pylorotomie extramuqueuse (Fredet-Ramstedt), puis réalimentation progressive.",
    PED, saisie=ordre("Correction de la déshydratation et de l’alcalose", "Pylorotomie extramuqueuse", "Réalimentation progressive")))
C(Carte("vomi-i-tre3", "274-04", "prises-en-charge", "Reflux du nourrisson", "unique", 3,
    "Reflux non compliqué du nourrisson : traitement ?",
    ["Épaississement du lait"],
    ["Régurgitations", "Réassurance"],
    "Reflux",
    "Le reflux non compliqué du nourrisson (régurgitations, croissance normale) se traite par réassurance et épaississement du lait ; pas d’IPP en l’absence de complication.",
    PED, saisie=unique("+Épaississement du lait", "IPP au long cours", "Dompéridone", "Fundoplicature")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("vomi-l-exa1", "274-03", "imagerie", "Vomissements de cause chirurgicale chez l’enfant", "match", 3,
    "Cause et signe d’imagerie : appariez.",
    ["Appariement"],
    ["Enfant", "Échographie"],
    "Imagerie",
    "Sténose du pylore : olive pylorique épaissie à l’échographie, alcalose métabolique hypochlorémique hypokaliémique. Invagination intestinale aiguë : image en cocarde ou en sandwich. Volvulus sur malrotation : inversion des vaisseaux mésentériques. Hypertension intracrânienne (tumeur cérébrale) : IRM, scanner en urgence si IRM indisponible ; ponction lombaire selon la clinique.",
    PED, saisie=appariement(("Sténose du pylore", "Olive pylorique épaissie"), ("Invagination intestinale aiguë", "Image en cocarde"), ("Volvulus sur malrotation", "Inversion des vaisseaux mésentériques"), ("Tumeur cérébrale", "IRM encéphalique"))))
C(Carte("vomi-l-exa2", "274-03", "biologie", "Biologie de la sténose du pylore", "unique", 3,
    "Sténose du pylore : trouble acido-basique ?",
    ["Alcalose hypochlorémique hypokaliémique"],
    ["Nourrisson", "Vomissements"],
    "Biologie",
    "Les vomissements répétés de liquide gastrique entraînent une alcalose métabolique hypochlorémique et hypokaliémique, à corriger avant la pylorotomie.",
    PED, saisie=unique("+Alcalose hypochlorémique hypokaliémique", "Acidose métabolique hyperchlorémique et hyperkaliémique", "Acidose lactique", "Alcalose respiratoire")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("vomi-p-enf1", "274-01", "signes", "Vomissements de l’enfant : alarme", "multiple", 3,
    "Vomissements de l’enfant : signes d’alarme ?",
    ["Vomissements bilieux", "Vomissements matinaux en jet avec céphalées", "Altération de l’état général"],
    ["Enfant", "Gravité"],
    "Démarche",
    "Caractère aigu ou chronique, signes de déshydratation ; alarme : vomissements bilieux (urgence chirurgicale, avis chirurgical, échographie en urgence), vomissements matinaux en jet avec céphalées (hypertension intracrânienne), altération de l’état général, signes méningés.",
    PED, saisie=multiple("+Vomissements bilieux", "+Vomissements matinaux en jet avec céphalées", "+Altération de l’état général", "Régurgitations après le biberon", "Prise de poids régulière")))
C(Carte("vomi-p-enf2", "274-01", "prises-en-charge", "Vomissements bilieux du nourrisson", "unique", 3,
    "Nourrisson, vomissements verts : conduite ?",
    ["Avis chirurgical urgent"],
    ["Nourrisson", "Intestin"],
    "Urgence",
    "Des vomissements bilieux du nourrisson sont une urgence chirurgicale (volvulus sur malrotation) : avis chirurgical et échographie en urgence.",
    PED, saisie=unique("+Avis chirurgical urgent", "Épaississement des biberons", "Réhydratation orale et retour à domicile", "IPP et contrôle à 15 jours")))
C(Carte("vomi-p-ori1", "274-06", "etiologies", "Vomissements : causes extradigestives", "match", 3,
    "Contexte et cause extradigestive de vomissements : appariez.",
    ["Appariement"],
    ["Nausées", "Orientation"],
    "Orientation",
    "Douleur épigastrique avec sueurs chez un coronarien : infarctus inférieur. Douleur lombaire brutale : colique néphrétique. Céphalées matinales et ataxie chez l’enfant : tumeur de fosse postérieure. Asthénie, hypotension, mélanodermie : insuffisance surrénale. Vomissements chroniques (> 1 mois) provoqués : trouble du comportement alimentaire.",
    CDU, saisie=appariement(("Épigastralgie avec sueurs", "Infarctus inférieur"), ("Douleur lombaire brutale", "Colique néphrétique"), ("Ataxie et céphalées matinales", "Tumeur de fosse postérieure"), ("Mélanodermie et hypotension", "Insuffisance surrénale"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("vomi-q2-ext1", "274-07", "etiologies", "Vomissements extradigestifs", "multiple", 2,
    "Vomissements : causes hors du tube digestif ?",
    ["Hypertension intracrânienne", "Insuffisance surrénale", "Glaucome aigu", "Colique néphrétique"],
    ["Nausées", "Cause"],
    "Extradigestives",
    "Digestives : gastro-entérite, occlusion, sténose ulcéreuse, pancréatite, cholécystite. Extradigestives : HTIC, méningite, migraine, vertige, infarctus inférieur, colique néphrétique, glaucome aigu, grossesse, acidocétose, insuffisance surrénale, hypercalcémie, médicaments (opioïdes, digoxine), causes psychiatriques.",
    CDU, saisie=multiple("+Hypertension intracrânienne", "+Insuffisance surrénale", "+Glaucome aigu", "+Colique néphrétique", "Gastro-entérite virale", "Sténose pylorique")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("vomi-r2-enf1", "274-02", "etiologies", "Vomissements de l’enfant : causes", "match", 3,
    "Associer le tableau de l’enfant à la cause de vomissements.",
    ["Appariement"],
    ["Enfant", "Orientation"],
    "Étiologies",
    "Causes de vomissements chez l’enfant : gastro-entérite, reflux gastro-œsophagien, sténose du pylore (vomissements en jet après un intervalle libre vers 3-6 semaines), APLV (éviction avec hydrolysat poussé), invagination, hypertension intracrânienne (hématome sous-dural, tumeur), insuffisance surrénale, acidocétose.",
    PED, saisie=appariement(("Jet vers 4 semaines", "Sténose du pylore"), ("Fontanelle bombée", "Hypertension intracrânienne"), ("Diarrhée fébrile en épidémie", "Gastro-entérite"))))

# --- couverture 2026-12 (vague 33) ---
C(Carte("vomi-a3-htic1", "274-01", "signes", "Vomissements de l’enfant : HTIC", "multiple", 2,
    "Vomissements de l’enfant : signes orientant vers une HTIC ?",
    ["Fontanelle bombée", "Vomissements matinaux en jet", "Macrocrânie"],
    ["Enfant", "Crâne"],
    "HTIC",
    "Vomissements de l’enfant : préciser le caractère aigu ou chronique ; gravité : vomissements bilieux (occlusion, avis chirurgical, échographie en urgence), déshydratation, altération de conscience. HTIC (tumeur cérébrale) : vomissements matinaux en jet, céphalées, fontanelle bombée, macrocrânie, imagerie en urgence.",
    PED, saisie=multiple("+Fontanelle bombée", "+Vomissements matinaux en jet", "+Macrocrânie", "Diarrhée fébrile", "Douleur de fosse iliaque droite")))
C(Carte("vomi-a3-cau1", "274-07", "etiologies", "Vomissements : causes digestives", "multiple", 2,
    "Vomissements de l’enfant : causes digestives ?",
    ["Sténose du pylore", "Invagination intestinale", "Gastro-entérite"],
    ["Digestif", "Enfant"],
    "Causes",
    "Causes digestives : gastro-entérite, sténose du pylore, invagination, appendicite, occlusion, reflux, sténose ulcéreuse ; extradigestives : infectieuses (méningite, pyélonéphrite), neurologiques (HTIC), métaboliques (acidocétose, hypercalcémie, insuffisance surrénale), médicamenteuses, causes psychiatriques.",
    PED, saisie=multiple("+Sténose du pylore", "+Invagination intestinale", "+Gastro-entérite", "Hypercalcémie", "Acidocétose diabétique")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("vomi-b3-enf1", "274-02", "etiologies", "Vomissements de l’enfant : causes graves", "multiple", 2,
    "Vomissements du nourrisson : causes extradigestives graves ?",
    ["Hématome sous-dural", "Insuffisance surrénale", "Méningite"],
    ["Nourrisson", "Urgence"],
    "Graves",
    "Causes de vomissements chez l’enfant : reflux gastro-œsophagien, sténose du pylore, allergie aux protéines du lait de vache (éviction avec hydrolysat poussé), invagination, infections (méningite, pyélonéphrite), hématome sous-dural (maltraitance), insuffisance surrénale (hyperplasie congénitale), erreurs innées du métabolisme.",
    PED, saisie=multiple("+Hématome sous-dural", "+Insuffisance surrénale", "+Méningite", "Reflux gastro-œsophagien simple", "Gastro-entérite virale")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("vomi-g3-hyp1", "274-06", "biologie", "Vomissements : bilan biologique", "multiple", 2,
    "Vomissements prolongés : anomalies biologiques attendues ?",
    ["Alcalose métabolique", "Hypokaliémie", "Hypochlorémie"],
    ["Vomissements", "Électrolytes"],
    "Bilan",
    "Vomissements abondants : déshydratation extracellulaire, alcalose métabolique hypochlorémique, hypokaliémie, insuffisance rénale fonctionnelle ; bilan : ionogramme, créatinine, glycémie, calcémie, β-hCG chez la femme, lipase, bilan hépatique selon le contexte.",
    CDU, saisie=multiple("+Alcalose métabolique", "+Hypokaliémie", "+Hypochlorémie", "Acidose hyperchlorémique", "Hyperkaliémie")))
C(Carte("vomi-g3-med1", "274-07", "etiologies", "Vomissements : causes médicamenteuses", "multiple", 2,
    "Médicaments fréquemment responsables de vomissements ?",
    ["Opioïdes", "Digoxine en surdosage", "Agonistes du GLP-1"],
    ["Vomissements", "Iatrogénie"],
    "Médicaments",
    "Vomissements d’origine médicamenteuse ou toxique : chimiothérapies, opioïdes, digoxine (surdosage), antibiotiques (macrolides), metformine, agonistes du GLP-1, théophylline, lithium (surdosage), alcool, cannabis (hyperémèse cannabinoïde) ; causes extradigestives : grossesse, HTIC, hypercalcémie, acidocétose, insuffisance surrénale, IDM inférieur.",
    ANSM, saisie=multiple("+Opioïdes", "+Digoxine en surdosage", "+Agonistes du GLP-1", "Inhibiteurs de la pompe à protons", "Paracétamol")))
C(Carte("vomi-g3-enf1", "274-01", "signes", "Vomissements de l’enfant : déshydratation", "multiple", 2,
    "Nourrisson qui vomit : signes de déshydratation grave ?",
    ["Perte de poids d’au moins 10 %", "Temps de recoloration allongé", "Hypotonie"],
    ["Nourrisson", "Déshydratation"],
    "Gravité",
    "Vomissements de l’enfant : gravité : déshydratation (perte de poids ≥ 10 %, temps de recoloration > 3 s, hypotonie, troubles de conscience, oligurie, fontanelle déprimée), vomissements bilieux (occlusion), fièvre mal tolérée, signes d’HTIC, contexte traumatique ; pesée indispensable.",
    PED, saisie=multiple("+Perte de poids d’au moins 10 %", "+Temps de recoloration allongé", "+Hypotonie", "Régurgitations après le biberon", "Hoquet")))
C(Carte("vomi-g3-inv1", "274-02", "maladies", "Invagination intestinale aiguë", "multiple", 2,
    "Invagination intestinale aiguë du nourrisson : signes ?",
    ["Crises de pleurs paroxystiques", "Pâleur pendant les crises", "Rectorragies"],
    ["Nourrisson", "Intestin"],
    "Signes",
    "Invagination intestinale aiguë (nourrisson 3 mois-3 ans) : crises de pleurs paroxystiques avec pâleur, refus du biberon, vomissements, intervalles libres, rectorragies (tardives), boudin palpable ; échographie diagnostique ; réduction par lavement sous contrôle radiologique, chirurgie si échec ou péritonite.",
    PED, saisie=multiple("+Crises de pleurs paroxystiques", "+Pâleur pendant les crises", "+Rectorragies", "Vomissements en jet après chaque tétée", "Fièvre élevée constante")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("vomi-l3-ori1", "274-06", "signes", "Vomissements : orientation", "match", 2,
    "Associer chaque situation de vomissements à l’orientation",
    ["Appariement"],
    ["Vomir", "Estomac"],
    "Orientation",
    "Vomissements aigus (fébriles : infection ; avec douleur : abdomen chirurgical) ou chroniques (> 1 mois) ; vomissements bilieux : obstacle sous-vatérien ; vomissements cycliques chez un consommateur chronique de cannabis : hyperémèse cannabinoïde ; céphalées matinales et ataxie chez l’enfant : tumeur de fosse postérieure ; vomissements provoqués : trouble des conduites alimentaires ; retentissement : insuffisance rénale fonctionnelle, hypokaliémie, alcalose.",
    CDU, saisie=appariement(("Vomissements bilieux", "Obstacle sous-vatérien"), ("Cannabis chronique", "Hyperémèse cannabinoïde"), ("Ataxie chez l’enfant", "Fosse postérieure"), ("Vomissements provoqués", "Trouble des conduites alimentaires"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("vomi-m3-enf1", "274-02", "etiologies", "Vomissements de l’enfant : causes", "match", 2,
    "Associer chaque cause de vomissements de l’enfant à son trait",
    ["Appariement"],
    ["Enfant", "Vomir"],
    "Causes",
    "Causes de vomissements chez l’enfant : sténose du pylore (vomissements en jet après un intervalle libre vers 3-6 semaines) ; invagination intestinale (réduction par lavement sous contrôle radiologique) ; allergie aux protéines du lait de vache (éviction avec hydrolysat poussé) ; reflux gastro-œsophagien ; erreurs innées du métabolisme ; hyperplasie congénitale des surrénales (perte de sel).",
    PED, saisie=appariement(("Sténose du pylore", "En jet vers 3-6 semaines"), ("Allergie au lait de vache", "Hydrolysat poussé"), ("Invagination intestinale", "Lavement de réduction"), ("Hyperplasie des surrénales", "Perte de sel"))))
C(Carte("vomi-m3-cau1", "274-07", "etiologies", "Vomissements : causes", "multiple", 2,
    "Vomissements : causes extradigestives ?",
    ["Hypercalcémie", "Infarctus inférieur", "Hypertension intracrânienne"],
    ["Vomir", "Cause"],
    "Extradigestives",
    "Causes digestives : gastro-entérite, occlusion, appendicite, cholécystite, pancréatite, hépatite aiguë ; extradigestives : médicaments (opioïdes, chimiothérapie, digitaliques, antibiotiques), métaboliques (acidocétose, hypercalcémie, insuffisance rénale, grossesse, insuffisance surrénale), neurologiques (hypertension intracrânienne, méningite, migraine), vestibulaires, cardiaques (infarctus inférieur), toxiques (hyperémèse cannabinoïde), causes psychiatriques.",
    CDU, saisie=multiple("+Hypercalcémie", "+Infarctus inférieur", "+Hypertension intracrânienne", "Hépatite aiguë", "Gastrite")))
C(Carte("vomi-m3-dem1", "274-01", "signes", "Vomissements de l’enfant : démarche", "truefalse", 2,
    "Démarche devant des vomissements de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Vomir"],
    "Démarche",
    "Démarche : préciser le caractère aigu ou chronique, rechercher une déshydratation, une fièvre mal tolérée, un contexte traumatique, des signes neurologiques (tumeur cérébrale : imagerie en urgence) ; vomissements bilieux du nourrisson = occlusion jusqu’à preuve du contraire (volvulus sur mésentère commun), urgence chirurgicale : échographie en urgence.",
    PED, saisie=vrai_faux("V Vomissements bilieux : urgence chirurgicale | Vomissements bilieux : reflux banal", "V Signes neurologiques : imagerie urgente | Signes neurologiques : surveillance simple", "F Échographie différée si bilieux | Échographie en urgence si bilieux")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("vomi-o3-cau1", "274-07", "etiologies", "Vomissements : causes extradigestives", "match", 2,
    "Associer chaque contexte de vomissements à sa cause",
    ["Appariement"],
    ["Vomissements", "Causes"],
    "Causes",
    "Causes digestives : gastro-entérite, occlusion, hépatite aiguë, pancréatite ; extradigestives : vomissements d’origine médicamenteuse (opioïdes, chimiothérapie, digitaliques), métaboliques et endocriniennes (acidocétose, hypercalcémie, insuffisance surrénale, grossesse), neurologiques (hypertension intracrânienne : vomissements en jet, méningite, migraine), hyperémèse cannabinoïde (soulagée par les douches chaudes), causes psychiatriques.",
    CDU, saisie=appariement(("Soulagés par des douches chaudes", "Hyperémèse cannabinoïde"), ("Céphalées matinales, vomissements en jet", "Hypertension intracrânienne"), ("Polyurie, haleine cétonique", "Acidocétose diabétique"), ("Sous digoxine, troubles visuels", "Surdosage digitalique"))))

# --- couverture 2026-12 (vague 48) ---
C(Carte("vomi-p3-dur1", "274-06", "seuils", "Vomissements chroniques : durée", "unique", 2,
    "Vomissements : au-delà de quelle durée parle-t-on de forme chronique ?",
    ["1 mois"],
    ["Digestif", "Durée"],
    "Seuil",
    "Vomissements : aigus (aigu fébrile = cause infectieuse, chirurgicale, ou extradigestive comme une méningite) ou chroniques (> 1 mois : gastroparésie, cause médicamenteuse, hypertension intracrânienne, cannabis avec vomissements soulagés par les douches ou bains chauds, grossesse) ; complications : déshydratation, insuffisance rénale fonctionnelle, alcalose hypochlorémique ; céphalées → imagerie cérébrale urgente.",
    CDU, saisie=unique("+1 mois", "48 heures", "1 semaine", "6 mois")))
C(Carte("vomi-p3-met1", "274-02", "etiologies", "Vomissements de l’enfant : causes métaboliques", "multiple", 2,
    "Enfant qui vomit : causes métaboliques ou endocriniennes à évoquer ?",
    ["Acidocétose diabétique", "Erreur innée du métabolisme", "Insuffisance surrénale aiguë"],
    ["Enfant", "Digestif"],
    "Causes",
    "Causes de vomissements chez l’enfant : digestives (reflux gastro-œsophagien, sténose du pylore avec alcalose hypochlorémique, invagination, gastro-entérite, allergie aux protéines du lait de vache), extradigestives (infections, hypertension intracrânienne, hématome sous-dural), métaboliques et endocriniennes (acidocétose diabétique, insuffisance surrénale aiguë, erreurs innées du métabolisme) ; une cassure pondérale doit alerter.",
    PED, saisie=multiple("+Acidocétose diabétique", "+Erreur innée du métabolisme", "+Insuffisance surrénale aiguë", "Hyperthyroïdie", "Carence martiale")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("vomi-q3-cho1", "274-07", "etiologies", "Vomissements fébriles de l’hypochondre droit", "unique", 2,
    "Vomissements, fièvre et douleur de l’hypochondre droit : cause ?",
    ["Cholécystite aiguë"],
    ["Digestif", "Fièvre"],
    "Cause",
    "Causes de vomissements : digestives (occlusion, appendicite, cholécystite, pancréatite, gastro-entérite, ulcère, gastroparésie), extradigestives (neurologiques, endocriniennes, grossesse, infarctus inférieur, colique néphrétique), médicamenteuses (opioïdes, chimiothérapie, digitaliques), causes psychiatriques.",
    CDU, saisie=unique("+Cholécystite aiguë", "Gastroparésie diabétique", "Mérycisme", "Achalasie")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-274-01", "274-08", "medicaments", "Vomissements", "unique", 4,
    "Chimiothérapie très émétisante : quelle classe associer au sétron et au corticoïde ?",
    ["Anti-NK1"],
    ["Aprépitant", "Vomissements retardés"],
    "Traitement",
    "Trithérapie : anti-NK1, anti-5HT3, dexaméthasone (± olanzapine).",
    ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr"), saisie=unique("+Anti-NK1", "Antihistaminique H2", "Benzamide seul", "Inhibiteur de la pompe à protons")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-274-02", "274-08", "medicaments", "Vomissements", "unique", 6,
    "Vomissements de la grossesse : quel antiémétique en premier choix ?",
    ["Doxylamine"],
    ["Antihistaminique", "Avec pyridoxine"],
    "Traitement",
    "Ondansétron seulement en cas d’échec, à cause d’un risque de fente discuté.",
    ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr"), saisie=unique("+Doxylamine", "Ondansétron", "Aprépitant", "Halopéridol")))
C(Carte("v70-274-03", "274-08", "complications", "Vomissements", "unique", 5,
    "Vomissements prolongés : quel désordre acido-basique ?",
    ["Alcalose métabolique"],
    ["Hypochlorémie", "Hypokaliémie"],
    "Complication",
    "La perte d’acide chlorhydrique et l’hypovolémie l’entretiennent.",
    ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr"), saisie=unique("+Alcalose métabolique", "Acidose métabolique", "Acidose respiratoire", "pH normal avec hyperkaliémie")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-274-04", "274-08", "medicaments", "Vomissements", "unique", 7,
    "Ondansétron : quel récepteur bloque-t-il ?",
    ["5-HT3"],
    ["Chimiothérapie, postopératoire", "Constipation, QT"],
    "Seuil",
    "Aprépitant : NK1.",
    ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr"), saisie=unique("+5-HT3", "GABA-A", "H1", "NK1")))
C(Carte("v70-274-05", "274-08", "medicaments", "Vomissements", "unique", 7,
    "Métoclopramide : quel âge minimal ?",
    ["1 an"],
    ["Dystonie aiguë", "Cinq jours au plus"],
    "Repère",
    "Adolescents : effets extrapyramidaux fréquents.",
    ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr"), saisie=unique("+1 an", "6 mois", "6 ans", "18 ans")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-274-06", "274-03", "signes", "Vomissements", "unique", 7,
    "Enfant de 5 ans qui vomit au réveil : quel examen neurologique ne pas oublier ?",
    ["Fond d’œil"],
    ["Œdème papillaire", "Tumeur de fosse postérieure"],
    "Exploration",
    "Puis IRM.",
    ("Collège national des pédiatres universitaires · Pédiatrie, item 274 Vomissements de l’enfant", "https://www.sfpediatrie.com"), saisie=unique("+Fond d’œil", "Audiogramme", "Test de latéralité", "Tympans")))
C(Carte("v71-274-01", "274-08", "medicaments", "Durée du métoclopramide", "unique", 5,
    "Métoclopramide : durée maximale de prescription ?",
    ["5 jours"],
    ["Syndrome extrapyramidal", "Agence européenne"],
    "Durée",
    "5 jours au plus : au-delà, le risque de dyskinésies tardives augmente.",
    ("EMA, 2013", "https://www.ema.europa.eu/en/medicines/human/referrals/metoclopramide-containing-medicines"), saisie=unique("+5 jours", "1 jour", "1 mois", "3 mois")))
C(Carte("v71-274-02", "274-08", "medicaments", "Dose de métoclopramide", "unique", 6,
    "Métoclopramide de l’adulte : dose maximale par jour ?",
    ["30 mg"],
    ["10 mg par prise", "0,5 mg/kg"],
    "Dose",
    "10 mg jusqu’à 3 fois par jour, soit 30 mg ou 0,5 mg/kg par jour au maximum, avec 6 heures entre deux prises.",
    ("EMA, 2013", "https://www.ema.europa.eu/en/medicines/human/referrals/metoclopramide-containing-medicines"), saisie=unique("+30 mg", "5 mg", "120 mg", "300 mg")))
C(Carte("v71-274-03", "274-08", "complications", "Dompéridone et cœur", "unique", 5,
    "Dompéridone : quel risque cardiaque limite sa prescription ?",
    ["Allongement du QT"],
    ["Torsades de pointes", "7 jours au plus"],
    "Sécurité",
    "Contre-indiquée avec un autre médicament qui allonge le QT ou un inhibiteur puissant du CYP3A4. Dose et durée les plus courtes.",
    ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr"), saisie=unique("+Allongement du QT", "Bloc de branche droit", "Péricardite", "Valvulopathie")))
C(Carte("v71-274-04", "274-08", "medicaments", "Sétrons", "unique", 5,
    "Ondansétron : quel effet indésirable digestif est le plus fréquent ?",
    ["Constipation"],
    ["Antagoniste 5-HT3", "Céphalées"],
    "Effet indésirable",
    "Constipation et céphalées sont classiques ; l’ECG se surveille en cas de facteur de QT long.",
    ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr"), saisie=unique("+Constipation", "Diarrhée", "Hémorragie digestive", "Dysphagie")))
C(Carte("v71-274-05", "274-07", "mecanismes", "Zone gâchette", "unique", 7,
    "Vomissements par médicament ou toxique : quelle zone du tronc cérébral les déclenche ?",
    ["Area postrema"],
    ["Hors barrière hémato-encéphalique", "4e ventricule"],
    "Physiologie",
    "L’area postrema, au plancher du 4e ventricule, échappe à la barrière hémato-encéphalique : récepteurs D2 et 5-HT3, cible des antiémétiques.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 274 Vomissements de l’adulte", "https://www.snfge.org"), saisie=unique("+Area postrema", "Locus niger", "Noyau rouge", "Noyau caudé")))
C(Carte("v71-274-06", "274-03", "imagerie", "Échographie du pylore", "unique", 8,
    "Sténose du pylore : quelle épaisseur du muscle à l’échographie ?",
    ["Au moins 3 mm"],
    ["Canal allongé", "Aspect en cocarde"],
    "Mesure",
    "Épaisseur musculaire de 3 à 4 mm ou plus et canal pylorique d’au moins 15 mm de long.",
    ("Collège national des pédiatres universitaires · Pédiatrie, item 274 Vomissements de l’enfant", "https://www.sfpediatrie.com"), saisie=unique("+Au moins 3 mm", "Au moins 10 mm", "Au moins 0,5 mm", "Au moins 15 mm")))
C(Carte("v71-274-07", "274-01", "maladies", "Du vert dans le biberon", "unique", 1,
    "Cinq semaines, vomit vert brutalement, pleure : quel accident digestif ?",
    ["Occlusion par volvulus"],
    ["Mésentère commun", "Vaisseaux tordus"],
    "Diagnostic",
    "Les vaisseaux du mésentère sont tordus.",
    ("Collège national des pédiatres universitaires · Pédiatrie, item 274 Vomissements de l’enfant", "https://www.sfpediatrie.com"), saisie=unique("+Occlusion par volvulus", "Sténose du pylore", "Reflux acide", "Gastro-entérite virale")))
C(Carte("v71-274-08", "274-01", "maladies", "Le matin, sans prévenir", "unique", 1,
    "Vomit au lever depuis un mois, tête penchée : quelle cause neurologique ?",
    ["Hypertension intracrânienne"],
    ["Fosse postérieure", "IRM le jour même"],
    "Cause",
    "Une tumeur de la fosse postérieure est fréquente.",
    ("Collège national des pédiatres universitaires · Pédiatrie, item 274 Vomissements de l’enfant", "https://www.sfpediatrie.com"), saisie=unique("+Hypertension intracrânienne", "Migraine ophtalmique", "Vertige bénin", "Épilepsie absence")))
C(Carte("v71-274-09", "274-01", "prises-en-charge", "Ne pas attendre le matin", "unique", 1,
    "Bébé de trois semaines, vomissement vert unique : quelle conduite cette nuit ?",
    ["Avis chirurgical urgent"],
    ["À jeun", "Échographie sans retard"],
    "Conduite",
    "L’examen ne doit pas retarder l’opération.",
    ("Collège national des pédiatres universitaires · Pédiatrie, item 274 Vomissements de l’enfant", "https://www.sfpediatrie.com"), saisie=unique("+Avis chirurgical urgent", "Réhydratation orale à domicile", "Changement de lait", "Rendez-vous dans la semaine")))
C(Carte("v71-274-10", "274-08", "medicaments", "Rien, sinon le soluté", "unique", 1,
    "Bébé qui vomit une gastro-entérite virale : quel antiémétique prescrire ?",
    ["Aucun en routine"],
    ["SRO en petites quantités", "Pesée"],
    "Prescription",
    "Le soluté de réhydratation suffit, par petites gorgées.",
    ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr"), saisie=unique("+Aucun en routine", "Métoclopramide", "Dompéridone", "Métopimazine en gouttes")))
C(Carte("v71-274-11", "274-08", "medicaments", "Le troisième larron", "unique", 2,
    "Cisplatine : quelle classe complète dexaméthasone et ondansétron ?",
    ["Anti-NK1"],
    ["Aprépitant", "Vomissements retardés"],
    "Classe",
    "Ils agissent surtout sur les vomissements retardés.",
    ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr"), saisie=unique("+Anti-NK1", "Anti-H1", "Antiacides", "Anti-TNF")))
C(Carte("v71-274-12", "274-08", "medicaments", "Au premier trimestre", "unique", 1,
    "Nausées à 8 SA malgré les conseils alimentaires : quelle molécule d’abord ?",
    ["Doxylamine"],
    ["Antihistaminique", "Seule ou avec vitamine B6"],
    "Molécule",
    "On l’associe parfois à la vitamine B6.",
    ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr"), saisie=unique("+Doxylamine", "Ondansétron", "Dompéridone", "Aprépitant")))
C(Carte("v71-274-13", "274-08", "mecanismes", "Une cible de la sérotonine", "unique", 2,
    "Sétrons : quelle cible bloquent-ils sur les afférences vagales ?",
    ["5-HT3"],
    ["Sérotonine", "Tube digestif et zone gâchette"],
    "Récepteur",
    "La sérotonine libérée par l’intestin ne l’active plus.",
    ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr"), saisie=unique("+5-HT3", "D2", "NK1", "H1")))
C(Carte("v71-274-14", "274-08", "seuils", "Interdit aux tout-petits", "unique", 2,
    "Primpéran en pédiatrie : à partir de quel anniversaire l’AMM l’autorise-t-elle ?",
    ["1 an"],
    ["Dystonies aiguës", "Seconde intention seulement"],
    "Âge",
    "Le danger est la dystonie aiguë.",
    ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr"), saisie=unique("+1 an", "6 ans", "3 mois", "15 ans")))
C(Carte("v71-274-15", "274-08", "seuils", "Pas plus d’une semaine de travail", "unique", 1,
    "Primpéran : au bout de combien de temps arrêter la cure ?",
    ["5 jours"],
    ["Dyskinésies tardives", "Avis de l’EMA"],
    "Durée",
    "Les cures longues exposent aux dyskinésies tardives.",
    ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr"), saisie=unique("+5 jours", "1 jour", "21 jours", "3 mois")))
C(Carte("v71-274-16", "274-08", "seuils", "Trois comprimés, pas un de plus", "unique", 2,
    "Métoclopramide 10 mg de l’adulte : quel total quotidien ne pas dépasser ?",
    ["30 mg"],
    ["Trois prises espacées de six heures", "Moitié si DFG < 60"],
    "Dose",
    "On la réduit de moitié dans l’insuffisance rénale.",
    ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr"), saisie=unique("+30 mg", "300 mg", "5 mg", "120 mg")))
C(Carte("v71-274-17", "274-08", "complications", "Un effet sur l’ECG", "unique", 2,
    "Motilium chez un patient sous macrolide : quelle anomalie électrique craindre ?",
    ["Allongement du QT"],
    ["Torsades de pointes", "Inhibiteurs du CYP3A4 à éviter"],
    "Risque",
    "Les inhibiteurs du CYP3A4 l’aggravent.",
    ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr"), saisie=unique("+Allongement du QT", "Bloc de branche droit", "Sus-décalage du ST", "Onde Q")))
C(Carte("v71-274-18", "274-08", "complications", "L’envers du sétron", "unique", 2,
    "Zophren pendant trois jours : quel trouble du transit prévenir ?",
    ["Constipation"],
    ["Laxatif préventif", "Céphalées aussi"],
    "Effet",
    "Les céphalées sont l’autre effet courant.",
    ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr"), saisie=unique("+Constipation", "Diarrhée sanglante", "Stéatorrhée", "Incontinence anale")))
C(Carte("v71-274-19", "274-08", "biologie", "Du chlore perdu", "unique", 1,
    "pH à 7,52, bicarbonates à 36, cinq jours de vomissements : quel trouble ?",
    ["Alcalose métabolique"],
    ["Hypochlorémie et hypokaliémie", "Chlorure urinaire bas"],
    "Trouble",
    "L’acide chlorhydrique perdu l’explique.",
    ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr"), saisie=unique("+Alcalose métabolique", "Acidose métabolique", "Alcalose respiratoire", "Acidose respiratoire")))
C(Carte("v71-274-20", "274-05", "complications", "Le cou qui se tord", "unique", 1,
    "Vomissements de l’enfant, un antiémétique, puis yeux révulsés et mâchoire crispée : quel accident ?",
    ["Syndrome extrapyramidal"],
    ["Antagoniste dopaminergique", "Contre-indiqué avant 1 an"],
    "Effet",
    "Le métoclopramide bloque la dopamine.",
    ("ANSM · Métoclopramide : restriction d’utilisation (2014) ; dompéridone : réévaluation du rapport bénéfice/risque (2014)", "https://ansm.sante.fr"), saisie=unique("+Syndrome extrapyramidal", "Syndrome sérotoninergique", "Choc anaphylactique", "Hépatite fulminante")))
C(Carte("v71-274-21", "274-04", "prises-en-charge", "Plus épais, moins de rejets", "unique", 1,
    "Bébé souriant qui régurgite après chaque biberon, bon poids : quelle mesure simple ?",
    ["Épaississement du lait"],
    ["Parents rassurés", "Pas de médicament"],
    "Mesure",
    "On rassure les parents sans médicament.",
    ("Collège national des pédiatres universitaires · Pédiatrie, item 274 Vomissements de l’enfant", "https://www.sfpediatrie.com"), saisie=unique("+Épaississement du lait", "Inhibiteur de la pompe à protons", "Fibroscopie", "Chirurgie antireflux")))
C(Carte("v71-274-22", "274-07", "maladies", "Il vomit, il respire trop fort", "unique", 2,
    "Vomissements, haleine de pomme et respiration ample chez un enfant : quelle maladie ?",
    ["Acidocétose diabétique"],
    ["Glycémie capillaire immédiate", "Cétonémie"],
    "Maladie",
    "Une glycémie capillaire suffit à y penser.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 274 Vomissements de l’adulte", "https://www.snfge.org"), saisie=unique("+Acidocétose diabétique", "Sténose du pylore", "Migraine abdominale", "Reflux simple")))
C(Carte("v71-274-23", "274-07", "maladies", "Une inspiration bloquée", "unique", 2,
    "Inspiration coupée par la palpation sous-costale droite, fièvre, vomissements : quelle cause ?",
    ["Cholécystite aiguë"],
    ["Signe de Murphy", "Calcul enclavé"],
    "Cause",
    "L’échographie montre une paroi épaissie.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 274 Vomissements de l’adulte", "https://www.snfge.org"), saisie=unique("+Cholécystite aiguë", "Gastro-entérite virale", "Colique néphrétique", "Pancréatite chronique")))
C(Carte("v71-274-24", "274-07", "mecanismes", "Hors de la barrière", "unique", 3,
    "Opioïdes, digoxine, chimiothérapie : quelle région du quatrième ventricule détecte ces émétisants ?",
    ["Area postrema"],
    ["Hors barrière hémato-encéphalique", "Récepteurs D2 et 5-HT3"],
    "Région",
    "Elle capte directement les substances du sang.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 274 Vomissements de l’adulte", "https://www.snfge.org"), saisie=unique("+Area postrema", "Substance noire", "Noyau caudé", "Vermis cérébelleux")))
C(Carte("v71-274-25", "274-03", "imagerie", "Une olive mesurée", "unique", 8,
    "Vomissements en jet à cinq semaines : quelle mesure du muscle pylorique est anormale ?",
    ["Au moins 3 mm"],
    ["Canal long de 15 mm ou plus", "Alcalose hypochlorémique"],
    "Mesure",
    "L’épaisseur prime sur la longueur.",
    ("Collège national des pédiatres universitaires · Pédiatrie, item 274 Vomissements de l’enfant", "https://www.sfpediatrie.com"), saisie=unique("+Au moins 3 mm", "Au moins 1 mm", "Au moins 10 mm", "Au moins 15 mm")))
C(Carte("v71-274-26", "274-06", "etiologies", "Un ballon d’eau vidé", "unique", 6,
    "Vomissements cycliques du jeune adulte : quel geste du patient oriente vers le cannabis ?",
    ["Les douches chaudes"],
    ["Soulagement transitoire", "Consommation quotidienne"],
    "Geste",
    "Seul l’arrêt du produit guérit.",
    ("CDU-HGE · Référentiel d’hépato-gastro-entérologie, item 274 Vomissements de l’adulte", "https://www.snfge.org"), saisie=unique("+Les douches chaudes", "Le jeûne", "Le sport intense", "La lecture allongée")))
