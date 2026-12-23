"""Item 71 · Troubles des conduites alimentaires chez l’adolescent et l’adulte."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

HAS = ("HAS · Anorexie mentale : prise en charge (2010)", "https://www.has-sante.fr")
HASB = ("HAS · Boulimie et hyperphagie boulimique (2019)", "https://www.has-sante.fr")
DSM = ("APA · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm")
AESP = ("AESP · Référentiel de psychiatrie et addictologie", "https://www.asso-aesp.fr")

LOT = Lot(items=[71], theme={71: "psy"}, icone={71: "mind"}, etiquette={71: "Troubles des conduites alimentaires"})
C = LOT.cartes.append

C(Carte("tca-def", "71-01", "maladies", "Troubles des conduites alimentaires", "sort", 2,
    "Range chaque trouble : avec restriction ou avec crises de boulimie ?",
    ["Restriction : anorexie mentale ; crises : boulimie, hyperphagie boulimique"],
    ["Préoccupation pour le poids", "Multifactoriels"],
    "Trois TCA",
    "Les TCA sont des perturbations durables du comportement alimentaire avec préoccupations excessives pour le poids et la forme ; leur origine est multifactorielle (biologique, psychologique, socioculturelle).",
    DSM, saisie=tri("Restriction", "Crises de boulimie", a=["Anorexie mentale de type restrictif", "ARFID"],
                    b=["Boulimie", "Hyperphagie boulimique"])))
C(Carte("tca-physio", "71-02", "mecanismes", "Physiopathologie des TCA", "recall", 4,
    "Modèle étiopathogénique des troubles des conduites alimentaires ?",
    ["Multifactoriel", "Biopsychosocial", "Modèle biopsychosocial"],
    ["Prédisposition génétique", "Facteurs déclenchants", "Facteurs de maintien : dénutrition"],
    "Plurifactoriel",
    "Modèle biopsychosocial : vulnérabilité génétique et neurobiologique, traits de personnalité (perfectionnisme), facteurs déclenchants (régime, puberté) et facteurs d’entretien (effets de la dénutrition).",
    AESP))
C(Carte("am-epid", "71-03", "sante-publique", "Épidémiologie de l’anorexie mentale", "truefalse", 3,
    "Anorexie mentale : vrai ou faux ?",
    ["Femme jeune, début à l’adolescence, mortalité la plus élevée des troubles psychiatriques"],
    ["Prévalence ≈ 1 %", "Sex-ratio ≈ 1 homme pour 8 femmes"],
    "Épidémiologie",
    "Prévalence ≈ 1 % chez les jeunes femmes, sex-ratio ≈ 1/8, début vers 14-17 ans ; mortalité la plus élevée des troubles psychiatriques (dénutrition, suicide).",
    HAS, saisie=vrai_faux("V Elle débute le plus souvent à l’adolescence | Elle débute le plus souvent après 50 ans", "F Elle touche autant les hommes que les femmes | Elle touche bien plus les femmes que les hommes",
                          "V Sa mortalité est la plus élevée des troubles psychiatriques | Sa mortalité est faible parmi les troubles psychiatriques", "F Le suicide n’en est pas une cause de décès | Le suicide en est une cause de décès")))
C(Carte("am-diag", "71-04", "maladies", "Anorexie mentale", "diagnosis", 1,
    "Adolescente, restriction alimentaire, IMC à 15, peur intense de grossir, dysmorphophobie ?",
    ["Anorexie mentale"],
    ["Restriction des apports", "Peur de prendre du poids", "Perturbation de l’image du corps"],
    "Image du corps",
    "DSM-5 : restriction des apports conduisant à un poids bas, peur intense de grossir, altération de la perception du poids ou de la forme du corps ; l’aménorrhée n’est plus requise.",
    DSM, precisions=[P("Seuil d’IMC d’une anorexie extrême chez l’adulte ?", saisie=unique("+< 15 kg/m²", "< 18,5 kg/m²", "< 10 kg/m²"))]))
C(Carte("am-sous-types", "71-04", "maladies", "Formes d’anorexie mentale", "sort", 3,
    "Range chaque comportement : anorexie restrictive ou avec crises-purges ?",
    ["Restrictive : jeûne, hyperactivité ; avec purges : vomissements, laxatifs"],
    ["Deux sous-types", "Hypokaliémie si purges"],
    "Sous-types",
    "Type restrictif (restriction, jeûne, hyperactivité physique) ou avec crises de boulimie et conduites de purge (vomissements provoqués, laxatifs, diurétiques).",
    DSM, saisie=tri("Restrictive", "Avec purges", a=["Jeûne prolongé", "Hyperactivité physique", "Comptage des calories"],
                    b=["Vomissements provoqués", "Abus de laxatifs", "Prise de diurétiques"])))
C(Carte("am-clinique", "71-05", "signes", "Signes associés à l’anorexie mentale", "multi", 2,
    "Signes physiques de la dénutrition anorexique ?",
    ["Aménorrhée, bradycardie, hypotension, hypothermie, lanugo, acrocyanose"],
    ["Adaptation à la dénutrition", "Hyperactivité"],
    "Dénutrition",
    "Aménorrhée, bradycardie, hypotension, hypothermie, acrocyanose, lanugo, peau sèche, cheveux cassants, hypertrophie parotidienne si vomissements.",
    HAS, saisie=multiple("+Bradycardie", "+Aménorrhée", "+Lanugo", "+Hypothermie", "Tachycardie de repos", "Hirsutisme androgénique")))
C(Carte("am-ddx", "71-06", "maladies", "Diagnostics différentiels de l’anorexie", "multi", 3,
    "Causes organiques à éliminer devant un amaigrissement d’une adolescente ?",
    ["Maladie de Crohn, maladie cœliaque, hyperthyroïdie, diabète de type 1, tumeur cérébrale"],
    ["Absence de peur de grossir", "Bilan orienté"],
    "Organique",
    "Éliminer une MICI, une maladie cœliaque, une hyperthyroïdie, un diabète de type 1, une insuffisance surrénale, une tumeur (craniopharyngiome), une dépression ou une psychose.",
    HAS, saisie=multiple("+Maladie de Crohn", "+Hyperthyroïdie", "+Maladie cœliaque", "+Diabète de type 1", "Syndrome de Cushing", "Hypothyroïdie")))
C(Carte("am-comorb", "71-07", "maladies", "Comorbidités de l’anorexie", "multi", 3,
    "Troubles psychiatriques fréquemment associés à l’anorexie mentale ?",
    ["Dépression, troubles anxieux, TOC, risque suicidaire, addictions"],
    ["À rechercher systématiquement", "Personnalité perfectionniste"],
    "Comorbidités",
    "Dépression, troubles anxieux, TOC, troubles de la personnalité, conduites suicidaires et addictions sont fréquents et à dépister.",
    AESP, saisie=multiple("+Épisode dépressif caractérisé", "+Trouble obsessionnel compulsif", "+Trouble anxieux", "+Idées suicidaires",
                          "Trouble bipolaire de type 1 constant", "Schizophrénie constante")))
C(Carte("am-evol", "71-08", "complications", "Évolution de l’anorexie mentale", "recall", 4,
    "Proportion approximative de guérison d’une anorexie mentale à long terme ?",
    ["Environ la moitié", "50 %", "Un sur deux"],
    ["Un tiers d’améliorations partielles", "20 % de chronicisation", "Mortalité ≈ 5 % à 10 ans"],
    "Pronostic",
    "≈ 50 % de guérison, 30 % d’améliorations partielles, 20 % de formes chroniques ; la prise en charge précoce améliore le pronostic.",
    HAS))
C(Carte("am-bilan", "71-09", "biologie", "Bilan de l’anorexie mentale", "multi", 3,
    "Examens complémentaires du bilan d’une anorexie mentale ?",
    ["Ionogramme, phosphore, glycémie, NFS, bilan hépatique, ECG, ostéodensitométrie"],
    ["Complications", "Complications des purges"],
    "Retentissement",
    "Ionogramme (hypokaliémie si purges), phosphorémie, magnésémie, glycémie, NFS, albumine, bilan hépatique et rénal, ECG (bradycardie, QT), ostéodensitométrie si aménorrhée > 6 mois.",
    HAS, saisie=multiple("+Kaliémie", "+Phosphorémie", "+ECG", "+Ostéodensitométrie", "IRM cérébrale", "Coloscopie")))
C(Carte("am-pec", "71-10", "prises-en-charge", "Principes de prise en charge de l’anorexie", "multi", 2,
    "Principes de la prise en charge d’une anorexie mentale ?",
    ["Pluridisciplinaire, ambulatoire en première intention, renutrition, psychothérapie, famille"],
    ["Somatique, nutritionnel, psychiatrique", "Alliance thérapeutique"],
    "Équipe",
    "Prise en charge précoce, pluridisciplinaire (somatique, nutritionnelle, psychiatrique), ambulatoire le plus souvent, impliquant la famille chez l’adolescent.",
    HAS, saisie=multiple("+Prise en charge pluridisciplinaire", "+Implication de la famille", "+Renutrition progressive", "+Psychothérapie",
                         "Antidépresseur", "Hospitalisation systématique")))
C(Carte("am-hospit", "71-11", "prises-en-charge", "Critères d’hospitalisation dans l’anorexie", "multi", 3,
    "Critères somatiques d’hospitalisation d’une anorexie mentale chez l’adulte ?",
    ["IMC < 14, perte rapide, bradycardie < 40, hypokaliémie, hypophosphorémie, malaise"],
    ["Critères somatiques et psychiatriques", "Psychiatrie"],
    "Hospitalisation",
    "Hospitalisation si IMC < 14 kg/m², perte de poids rapide, FC < 40/min, PAS < 80 mmHg, hypokaliémie < 3 mmol/L, hypophosphorémie, hypoglycémie, malaise, risque suicidaire.",
    HAS, saisie=multiple("+IMC à 13 kg/m²", "+Fréquence cardiaque à 38/min", "+Kaliémie à 2,6 mmol/L", "+Risque suicidaire élevé",
                         "IMC à 17,5 kg/m²", "Aménorrhée isolée")))
C(Carte("am-psy", "71-12", "prises-en-charge", "Thérapie familiale", "treatment", 4,
    "Psychothérapie de référence de l’anorexie mentale de l’adolescent ?",
    ["Thérapie familiale", "Thérapie familiale centrée sur l’anorexie", "Family-based treatment"],
    ["Parents impliqués dans la renutrition", "TCC chez l’adulte", "Long cours"],
    "Famille",
    "Chez l’adolescent, la thérapie familiale centrée sur le trouble est la plus validée ; chez l’adulte, TCC et psychothérapies spécifiques.",
    HAS))
C(Carte("am-medic", "71-13", "medicaments", "Pharmacothérapie de l’anorexie", "truefalse", 3,
    "Médicaments et anorexie mentale : vrai ou faux ?",
    ["Aucun médicament ne traite l’anorexie ; traiter les comorbidités"],
    ["Antidépresseur si dépression persistante", "Prudence : QT"],
    "Pas de traitement spécifique",
    "Aucun médicament n’a d’efficacité sur l’anorexie elle-même ; un traitement se discute pour les comorbidités, avec prudence (QT long, hypokaliémie).",
    HAS, saisie=vrai_faux("F Les ISRS sont le traitement de référence de l’anorexie | Aucun ISRS n’est un traitement de référence de l’anorexie", "V Aucun médicament ne corrige le trouble lui-même | Un médicament corrige le trouble lui-même",
                          "V Le risque d’allongement du QT impose la prudence | L’allongement du QT n’est pas un risque", "F Les orexigènes sont recommandés | Les orexigènes ne sont pas recommandés")))
C(Carte("am-sri", "71-14", "complications", "Syndrome de renutrition inappropriée", "diagnosis", 3,
    "Œdèmes, insuffisance cardiaque et hypophosphorémie à J3 d’une renutrition rapide ?",
    ["Syndrome de renutrition inappropriée", "Refeeding syndrome", "Syndrome de renutrition"],
    ["Hypophosphorémie", "Hypokaliémie, hypomagnésémie", "Vitamine B1 avant"],
    "Phosphore",
    "Le syndrome de renutrition inappropriée (hypophosphorémie, hypokaliémie, rétention hydrosodée, arythmies) se prévient par une renutrition progressive, du phosphore et de la thiamine.",
    HAS, precisions=[P("Vitamine à donner avant la renutrition ?", ["Thiamine", "Vitamine B1"])]))
C(Carte("bou-epid", "71-15", "sante-publique", "Épidémiologie de la boulimie", "recall", 3,
    "Âge habituel de début de la boulimie ?",
    ["Fin de l’adolescence", "18-20 ans", "Adulte jeune"],
    ["Prévalence ≈ 1,5 %", "Femmes surtout", "Poids normal le plus souvent"],
    "Début",
    "La boulimie touche ≈ 1,5 % des femmes, débute à la fin de l’adolescence ou chez l’adulte jeune, souvent après une période de restriction.",
    HASB))
C(Carte("bou-diag", "71-16", "maladies", "Boulimie", "diagnosis", 2,
    "Crises d’hyperphagie avec perte de contrôle suivies de vomissements provoqués, poids normal ?",
    ["Boulimie", "Boulimie nerveuse"],
    ["Comportements compensatoires", "Au moins 1 fois par semaine pendant 3 mois", "Estime de soi liée au poids"],
    "Compensation",
    "Boulimie : crises de boulimie avec perte de contrôle et comportements compensatoires (vomissements, laxatifs, jeûne, sport) au moins une fois par semaine pendant 3 mois.",
    DSM, precisions=[P("Fréquence minimale des crises ?", saisie=unique("+1 par semaine pendant 3 mois", "1 par mois pendant 6 mois", "1 par jour pendant 1 mois"))]))
C(Carte("bou-clinique", "71-17", "signes", "Signes physiques des vomissements provoqués", "multi", 2,
    "Signes évocateurs de vomissements provoqués répétés ?",
    ["Hypertrophie parotidienne, érosions dentaires, signe de Russell, hypokaliémie"],
    ["Signe de Russell", "Perte d’acide"],
    "Vomissements",
    "Hypertrophie des parotides, érosions de l’émail dentaire, signe de Russell (callosités du dos de la main), alcalose hypokaliémique, œsophagite.",
    HASB, saisie=multiple("+Hypertrophie parotidienne", "+Érosion de l’émail dentaire", "+Callosités du dos de la main", "+Hypokaliémie",
                          "Exophtalmie", "Hépatomégalie")))
C(Carte("bou-ddx", "71-18", "maladies", "Diagnostics différentiels de la boulimie", "multi", 4,
    "Diagnostics à évoquer devant des accès hyperphagiques ?",
    ["Hyperphagie boulimique, anorexie avec purges, épisode dépressif, tumeur hypothalamique, Kleine-Levin"],
    ["Poids", "Comportements compensatoires"],
    "Différentiel",
    "Hyperphagie boulimique (sans compensation), anorexie avec crises (poids bas), hyperphagie de la dépression, causes neurologiques (tumeur hypothalamique, Kleine-Levin), médicaments.",
    HASB, saisie=multiple("+Hyperphagie boulimique", "+Anorexie mentale avec crises et purges", "+Tumeur hypothalamique", "Hyperthyroïdie fruste", "Insuffisance rénale")))
C(Carte("bou-comorb", "71-19", "maladies", "Comorbidités de la boulimie", "multi", 3,
    "Troubles fréquemment associés à la boulimie ?",
    ["Dépression, anxiété, addictions, personnalité borderline, conduites suicidaires"],
    ["Impulsivité", "Dépister"],
    "Comorbidités",
    "Dépression, troubles anxieux, addictions (alcool, cannabis), personnalité borderline, automutilations et conduites suicidaires accompagnent souvent la boulimie.",
    AESP, saisie=multiple("+Trouble de l’usage de l’alcool", "+Trouble de personnalité borderline", "+Dépression", "+Automutilations", "Démence", "Autisme")))
C(Carte("bou-evol", "71-20", "complications", "Évolution de la boulimie", "truefalse", 4,
    "Évolution de la boulimie : vrai ou faux ?",
    ["Évolution chronique fluctuante ; la TCC améliore la majorité"],
    ["Rémission ≈ 50 % à 5 ans", "Passages entre TCA"],
    "Évolution",
    "La boulimie évolue souvent sur un mode chronique fluctuant ; la TCC permet une rémission chez environ la moitié ; les passages d’un TCA à l’autre sont fréquents.",
    HASB, saisie=vrai_faux("V Les passages d’un TCA à un autre sont fréquents | Les passages d’un TCA à un autre sont exceptionnels", "F La guérison spontanée est la règle | La guérison spontanée n’est pas la règle", "V La TCC améliore la majorité des patients | La TCC est inefficace",
                           "F Le risque suicidaire est nul | Le risque suicidaire est réel")))
C(Carte("bou-bilan", "71-21", "biologie", "Bilan de la boulimie", "exam", 2,
    "Examen biologique prioritaire chez une patiente boulimique qui vomit tous les jours ?",
    ["Kaliémie", "Ionogramme sanguin", "Ionogramme"],
    ["Hypokaliémie", "Alcalose métabolique", "ECG si anomalie"],
    "Potassium",
    "Vomissements répétés : ionogramme (hypokaliémie, hypochlorémie, alcalose), fonction rénale, ECG ; examen dentaire.",
    HASB, precisions=[P("Trouble acido-basique attendu ?", ["Alcalose métabolique", "Alcalose hypochlorémique"])]))
C(Carte("bou-pec", "71-22", "prises-en-charge", "Prise en charge de la boulimie", "treatment", 3,
    "Traitement de première intention de la boulimie ?",
    ["Thérapie cognitivo-comportementale", "TCC", "TCC spécifique des TCA"],
    ["Ambulatoire", "Restructuration alimentaire", "Antidépresseur ISRS en complément"],
    "Psychothérapie structurée",
    "La boulimie se traite en ambulatoire par TCC spécifique (TCC-E), avec suivi somatique ; la fluoxétine peut compléter.",
    HASB))
C(Carte("bou-hospit", "71-23", "prises-en-charge", "Hospitalisation dans la boulimie", "multi", 4,
    "Indications d’hospitalisation d’une patiente boulimique ?",
    ["Risque suicidaire, troubles hydroélectrolytiques graves, échec ambulatoire, comorbidité grave"],
    ["Rare", "Urgence somatique"],
    "Hospitalisation",
    "Hospitalisation si risque suicidaire, hypokaliémie sévère ou troubles du rythme, complications somatiques, échec de l’ambulatoire, addiction sévère associée.",
    HASB, saisie=multiple("+Risque suicidaire élevé", "+Kaliémie à 2,4 mmol/L", "+Échec des soins ambulatoires", "Poids normal", "Une crise par semaine")))
C(Carte("bou-psy", "71-24", "prises-en-charge", "Psychothérapie de la boulimie", "order", 4,
    "Ordonne les étapes d’une TCC de la boulimie",
    ["Psychoéducation, régularisation des repas, travail sur les déclencheurs, prévention de la rechute"],
    ["Carnet alimentaire", "Structurée"],
    "Étapes",
    "TCC : psychoéducation, carnet alimentaire, régularisation des repas, identification des déclencheurs et des pensées, gestion des émotions, prévention des rechutes.",
    HASB, saisie=ordre("Psychoéducation et carnet alimentaire", "Régularisation des repas", "Travail sur les déclencheurs et les pensées", "Prévention de la rechute")))
C(Carte("bou-medic", "71-25", "medicaments", "Fluoxétine dans la boulimie", "treatment", 4,
    "Antidépresseur ayant une indication dans la boulimie, à forte dose ?",
    ["Fluoxétine", "ISRS"],
    ["60 mg/j", "En complément de la psychothérapie", "Réduit les crises"],
    "Sérotoninergique",
    "La fluoxétine (60 mg/j) réduit la fréquence des crises de boulimie, en complément de la psychothérapie ; le bupropion est contre-indiqué (crises convulsives).",
    HASB))
C(Carte("bou-nutri", "71-26", "prises-en-charge", "Principes nutritionnels de la boulimie", "recall", 3,
    "Principe nutritionnel central de la prise en charge de la boulimie ?",
    ["Régularisation des repas", "Trois repas et collations", "Rythme alimentaire régulier"],
    ["Arrêter la restriction", "La restriction entretient les crises", "Diététicien"],
    "Structure",
    "La restriction entretient les crises : rétablir trois repas et des collations réguliers, sans aliments interdits, avec un diététicien.",
    HASB))
C(Carte("hb-epid", "71-27", "sante-publique", "Épidémiologie de l’hyperphagie boulimique", "recall", 3,
    "TCA le plus fréquent dans la population générale ?",
    ["Hyperphagie boulimique", "Binge eating disorder"],
    ["≈ 2-3 %", "Sex-ratio plus équilibré", "Obésité fréquente"],
    "Fréquence",
    "L’hyperphagie boulimique est le TCA le plus fréquent (≈ 2-3 %), avec un sex-ratio plus équilibré ; elle est fréquente chez les obèses demandeurs de chirurgie.",
    HASB))
C(Carte("hb-diag", "71-28", "maladies", "Hyperphagie boulimique", "diagnosis", 2,
    "Crises de boulimie avec culpabilité, sans comportement compensatoire, chez un obèse ?",
    ["Hyperphagie boulimique", "Binge eating disorder", "Accès hyperphagiques"],
    ["Pas de vomissements", "Manger seul, vite, sans faim", "Détresse"],
    "Sans compensation",
    "L’hyperphagie boulimique associe des crises (manger vite, sans faim, seul, jusqu’à inconfort, culpabilité) sans comportements compensatoires, au moins une fois par semaine depuis 3 mois.",
    DSM))
C(Carte("hb-clinique", "71-29", "complications", "Complications de l’hyperphagie boulimique", "multi", 3,
    "Complications somatiques associées à l’hyperphagie boulimique ?",
    ["Obésité, diabète de type 2, HTA, dyslipidémie, SAOS"],
    ["Liées au surpoids", "Cardiovasculaire"],
    "Surpoids",
    "Obésité et ses complications : diabète de type 2, HTA, dyslipidémie, stéatopathie, SAOS, arthrose.",
    HASB, saisie=multiple("+Obésité", "+Diabète de type 2", "+Syndrome d’apnées obstructives du sommeil", "+Stéatopathie métabolique", "Hypokaliémie constante", "Ostéoporose")))
C(Carte("hb-ddx", "71-30", "maladies", "Différentiel de l’hyperphagie", "sort", 3,
    "Range chaque tableau : hyperphagie boulimique ou boulimie ?",
    ["Hyperphagie : pas de compensation, obésité ; boulimie : purges, poids normal"],
    ["Comportements compensatoires", "Poids"],
    "Compensation",
    "La boulimie comporte des comportements compensatoires (poids souvent normal) ; l’hyperphagie boulimique n’en comporte pas (surpoids fréquent).",
    HASB, saisie=tri("Hyperphagie boulimique", "Boulimie", a=["Absence de vomissements", "Obésité fréquente"],
                     b=["Vomissements provoqués", "Poids normal le plus souvent"])))
C(Carte("hb-comorb", "71-31", "maladies", "Comorbidités psychiatriques de l’hyperphagie", "recall", 4,
    "Trouble psychiatrique le plus souvent associé à l’hyperphagie boulimique ?",
    ["Dépression", "Épisode dépressif", "Troubles anxio-dépressifs"],
    ["Anxiété", "TDAH", "Mauvaise estime de soi"],
    "Comorbidité",
    "L’hyperphagie boulimique est souvent associée à la dépression, aux troubles anxieux, au TDAH et à une faible estime de soi.",
    AESP))
C(Carte("hb-pec", "71-32", "prises-en-charge", "Prise en charge de l’hyperphagie boulimique", "truefalse", 3,
    "Hyperphagie boulimique : vrai ou faux ?",
    ["TCC en première intention ; un régime restrictif aggrave les crises"],
    ["Traiter les crises avant le poids", "Complications métaboliques"],
    "Ordre des priorités",
    "TCC et prise en charge nutritionnelle non restrictive en première intention ; un régime hypocalorique strict entretient les crises ; dépister les complications de l’obésité.",
    HASB, saisie=vrai_faux("V La TCC est le traitement de première intention | Les médicaments sont le traitement de première intention", "F Un régime très restrictif est recommandé d’emblée | Un régime très restrictif est à éviter",
                           "V Il faut dépister diabète et HTA | Le dépistage du diabète et de l’HTA est inutile", "F La chirurgie bariatrique est contre-indiquée à vie | La chirurgie bariatrique peut se discuter")))
C(Carte("tca-pica", "71-33", "maladies", "Pica", "diagnosis", 2,
    "Ingestion répétée de substances non nutritives (terre, craie) depuis plus d’un mois ?",
    ["Pica"],
    ["Carence martiale", "Grossesse, déficience intellectuelle", "Saturnisme si peinture"],
    "Non comestible",
    "Le pica est l’ingestion persistante de substances non nutritives ; rechercher une carence martiale, une déficience intellectuelle, et un saturnisme (écailles de peinture).",
    DSM, precisions=[P("Carence à rechercher ?", ["Carence martiale", "Fer", "Ferritine"])]))
C(Carte("tca-merycisme", "71-34", "maladies", "Mérycisme", "diagnosis", 3,
    "Régurgitations répétées d’aliments remâchés puis ravalés, sans cause digestive ?",
    ["Mérycisme", "Rumination"],
    ["Nourrisson ou déficience intellectuelle", "Volontaire, sans nausée", "Dénutrition"],
    "Remontée volontaire sans nausée",
    "Le mérycisme est la régurgitation répétée d’aliments, remâchés puis ravalés ou recrachés, sans cause organique ; il expose à la dénutrition.",
    DSM))

LOT.combos += [
    ("Anorexie mentale", ["am-diag", "am-clinique", "am-ddx", "am-bilan", "am-hospit", "am-sri"]),
    ("Boulimie", ["bou-diag", "bou-clinique", "bou-bilan", "bou-pec", "bou-medic"]),
    ("Les trois TCA", ["tca-def", "hb-diag", "hb-ddx", "tca-pica", "tca-merycisme"]),
]

# --- variantes 2026-12 ---
C(Carte("am-w-pec", "71-10", "prises-en-charge", "Prise en charge de l’anorexie mentale", "single", 6,
    "Anorexie mentale : cadre de soins de première intention ?",
    ["Ambulatoire pluridisciplinaire"],
    ["Psychiatre", "Somaticien", "Diététicien"],
    "Organisation",
    "Anorexie mentale : prise en charge ambulatoire pluridisciplinaire (psychiatrique, somatique, nutritionnelle), précoce et prolongée, avec implication de la famille ; hospitalisation selon des critères somatiques ou psychiatriques.",
    HAS, saisie=unique("+Ambulatoire pluridisciplinaire", "Hospitalisation sous contrainte", "Antidépresseur d’emblée", "Isolement familial complet prolongé")))
C(Carte("bou-w-bilan", "71-21", "biologie", "Bilan de la boulimie", "single", 6,
    "Boulimie avec vomissements fréquents : anomalie ionique à rechercher ?",
    ["Hypokaliémie"],
    ["Ionogramme", "Pertes digestives", "Arythmie"],
    "Risque cardiaque",
    "Bilan de la boulimie : ionogramme (hypokaliémie, alcalose métabolique), créatinine, ECG si hypokaliémie, examen dentaire (érosions), parotides ; poids, IMC.",
    HASB, saisie=unique("+Hypokaliémie", "Hyperkaliémie", "Hypercalcémie", "Hypernatrémie par diabète insipide")))
C(Carte("bou-w-pec", "71-22", "prises-en-charge", "Prise en charge de la boulimie", "single", 6,
    "Boulimie : psychothérapie de première intention chez l’adulte ?",
    ["Thérapie cognitivo-comportementale"],
    ["TCC-E", "Restructuration", "Crises"],
    "Psychothérapie validée",
    "Boulimie de l’adulte : TCC spécifique (TCC-E) en première intention, guidée ou individuelle ; régularisation de l’alimentation (3 repas, 2 collations) ; ISRS (fluoxétine) en complément si besoin.",
    HASB, saisie=unique("+Thérapie cognitivo-comportementale", "Psychanalyse", "Hypnose", "Sismothérapie")))
C(Carte("hb-w-pec", "71-32", "prises-en-charge", "Prise en charge de l’hyperphagie boulimique", "single", 6,
    "Hyperphagie boulimique : objectif prioritaire avant la perte de poids ?",
    ["Réduction des crises"],
    ["TCC", "Régime restrictif", "Cercle vicieux"],
    "Priorité",
    "Hyperphagie boulimique : TCC en première intention, réduire les crises avant tout objectif de poids (la restriction entretient les crises), prise en charge des comorbidités (obésité, dépression).",
    HASB, saisie=unique("+Réduction des crises", "Régime hypocalorique strict", "Chirurgie bariatrique", "Jeûne intermittent prolongé")))
C(Carte("am-w-clin", "71-05", "signes", "Clinique de l’anorexie mentale", "single", 6,
    "Anorexie mentale : signe cutané lié à la dénutrition ?",
    ["Lanugo"],
    ["Duvet", "Dos", "Avant-bras"],
    "Pilosité",
    "Anorexie mentale : amaigrissement, lanugo, acrocyanose, peau sèche, cheveux cassants, bradycardie, hypotension, hypothermie, aménorrhée, hyperactivité physique.",
    HAS, saisie=unique("+Lanugo", "Hirsutisme", "Vergetures pourpres", "Acanthosis nigricans")))
C(Carte("am-w-ddx", "71-06", "maladies", "Diagnostics différentiels de l’anorexie mentale", "single", 6,
    "Amaigrissement de l’adolescente avec diarrhée chronique : diagnostic différentiel à éliminer ?",
    ["Maladie de Crohn"],
    ["MICI", "Calprotectine", "Inflammation"],
    "Cause digestive",
    "Différentiels de l’anorexie mentale : MICI, maladie cœliaque, hyperthyroïdie, diabète de type 1, tumeur cérébrale, cancer ; dépression, schizophrénie, trouble obsessionnel compulsif.",
    HAS, saisie=unique("+Maladie de Crohn", "Syndrome de l’intestin irritable", "Gastroentérite", "Constipation fonctionnelle de l’adolescent")))
C(Carte("am-w-asso", "71-07", "maladies", "Troubles associés à l’anorexie mentale", "single", 6,
    "Anorexie mentale : trouble psychiatrique associé le plus fréquent ?",
    ["Épisode dépressif"],
    ["Thymie", "Suicide", "Comorbidité"],
    "Comorbidité",
    "Anorexie mentale : comorbidités fréquentes : troubles dépressifs, troubles anxieux, TOC, troubles de la personnalité, usage de substances ; risque suicidaire élevé.",
    HAS, saisie=unique("+Épisode dépressif", "Schizophrénie", "Trouble bipolaire de type 1", "Trouble du déficit de l’attention")))
C(Carte("bou-w-dg", "71-16", "maladies", "Diagnostic de la boulimie", "single", 6,
    "Boulimie (DSM-5) : fréquence minimale des crises et compensations ?",
    ["1 fois par semaine pendant 3 mois"],
    ["Fréquence", "Durée", "Critère"],
    "Seuil",
    "Boulimie (DSM-5) : crises de boulimie avec perte de contrôle, comportements compensatoires inappropriés, au moins 1 fois par semaine pendant 3 mois, estime de soi influencée par le poids, hors anorexie.",
    DSM, saisie=unique("+1 fois par semaine pendant 3 mois", "1 fois par mois pendant 1 an", "Chaque jour pendant un mois entier", "2 fois par semaine pendant six mois")))
C(Carte("bou-w-clin", "71-17", "signes", "Clinique de la boulimie", "single", 6,
    "Boulimie avec vomissements provoqués : signe de Russell ?",
    ["Callosités du dos de la main"],
    ["Doigts", "Incisives", "Frottement"],
    "Signe cutané",
    "Vomissements provoqués : signe de Russell (callosités du dos de la main), hypertrophie parotidienne, érosions dentaires, hypokaliémie, œsophagite. Poids le plus souvent normal.",
    HASB, saisie=unique("+Callosités du dos de la main", "Ongles bombés", "Érythème palmaire", "Ecchymoses")))
C(Carte("bou-w-ddx", "71-18", "maladies", "Diagnostics différentiels de la boulimie", "single", 6,
    "Accès hyperphagiques, hypersomnie, adolescent masculin : diagnostic différentiel rare ?",
    ["Syndrome de Kleine-Levin"],
    ["Hypersomnie récurrente", "Épisodes", "Hypothalamus"],
    "Cause neurologique",
    "Différentiels de la boulimie : anorexie avec crises-purges, hyperphagie boulimique, syndrome de Kleine-Levin, tumeur hypothalamique, épilepsie, troubles dépressifs avec hyperphagie, trouble bipolaire.",
    AESP, saisie=unique("+Syndrome de Kleine-Levin", "Narcolepsie", "Syndrome de Gilles de la Tourette", "Syndrome d’apnées obstructives du sommeil")))
C(Carte("bou-w-asso", "71-19", "maladies", "Troubles associés à la boulimie", "single", 6,
    "Boulimie : comorbidité addictive fréquente ?",
    ["Trouble de l’usage de l’alcool"],
    ["Impulsivité", "Substances", "Addiction"],
    "Addiction",
    "Boulimie : comorbidités : troubles dépressifs et anxieux, troubles de l’usage de substances (alcool), trouble de la personnalité borderline, automutilations, tentatives de suicide.",
    HASB, saisie=unique("+Trouble de l’usage de l’alcool", "Schizophrénie", "Démence", "Autisme")))
C(Carte("hb-w-dg", "71-28", "maladies", "Diagnostic de l’hyperphagie boulimique", "single", 6,
    "Hyperphagie boulimique : critère qui la distingue de la boulimie ?",
    ["Absence de compensation"],
    ["Vomissements", "Laxatifs", "Restriction"],
    "Comportement après la crise",
    "Hyperphagie boulimique : crises de boulimie avec perte de contrôle et détresse, ≥ 1/semaine pendant 3 mois, sans comportements compensatoires réguliers ; souvent associée à un surpoids.",
    DSM, saisie=unique("+Absence de compensation", "Vomissements provoqués réguliers", "Usage de laxatifs", "Restriction calorique sévère entre les crises")))
C(Carte("hb-w-clin", "71-29", "signes", "Clinique de l’hyperphagie boulimique", "single", 6,
    "Hyperphagie boulimique : caractéristique des crises ?",
    ["Manger seul, par honte"],
    ["Culpabilité", "Rapidité", "Sans faim"],
    "Contexte",
    "Crises d’hyperphagie : manger plus vite que la normale, jusqu’à inconfort, sans faim, seul par gêne, avec dégoût de soi, culpabilité ou tristesse après la crise.",
    DSM, saisie=unique("+Manger seul, par honte", "Repas pris en groupe", "Sensation de satiété précoce", "Plaisir sans culpabilité après la crise")))
C(Carte("hb-w-ddx", "71-30", "maladies", "Diagnostics différentiels de l’hyperphagie boulimique", "single", 6,
    "Hyperphagie, prise de poids sous olanzapine : diagnostic différentiel ?",
    ["Hyperphagie médicamenteuse"],
    ["Antipsychotique", "Appétit", "Iatrogénie"],
    "Cause iatrogène",
    "Différentiels de l’hyperphagie boulimique : boulimie, grignotage, hyperphagie médicamenteuse (antipsychotiques, corticoïdes), syndrome de Prader-Willi, épisode dépressif atypique, causes endocriniennes.",
    HASB, saisie=unique("+Hyperphagie médicamenteuse", "Anorexie mentale", "Mérycisme", "Pica")))
C(Carte("hb-w-asso", "71-31", "complications", "Troubles associés à l’hyperphagie boulimique", "single", 6,
    "Hyperphagie boulimique : complication somatique la plus fréquente ?",
    ["Obésité"],
    ["Poids", "IMC", "Syndrome métabolique"],
    "Conséquence pondérale",
    "Hyperphagie boulimique : obésité et ses complications (diabète de type 2, HTA, syndrome d’apnées du sommeil), dépression, anxiété ; TCA le plus fréquent en population générale.",
    HASB, saisie=unique("+Obésité", "Hypokaliémie", "Ostéoporose", "Aménorrhée hypothalamique")))
C(Carte("tca-w-def", "71-01", "mecanismes", "Physiopathologie des TCA", "single", 6,
    "TCA : modèle étiopathogénique retenu ?",
    ["Plurifactoriel"],
    ["Biologique", "Psychologique", "Socioculturel"],
    "Modèle",
    "TCA : modèle bio-psycho-social plurifactoriel : vulnérabilité génétique, facteurs psychologiques (perfectionnisme, faible estime de soi), familiaux, socioculturels (idéal de minceur), facteurs déclenchants (régime) et d’entretien (dénutrition).",
    AESP, saisie=unique("+Plurifactoriel", "Génétique pur", "Psychanalytique", "Socioculturel isolé")))
C(Carte("tca-w-pica", "71-33", "maladies", "Pica", "single", 6,
    "Pica chez l’enfant : carence à rechercher ?",
    ["Carence martiale"],
    ["Fer", "Ferritine", "Géophagie"],
    "Bilan biologique",
    "Pica : ingestion répétée de substances non nutritives (terre, craie, glace) pendant ≥ 1 mois, inappropriée au développement ; rechercher une carence martiale et une intoxication au plomb (saturnisme).",
    DSM, saisie=unique("+Carence martiale", "Carence en vitamine C", "Hypercalcémie", "Hyperthyroïdie congénitale")))
C(Carte("tca-w-mery", "71-34", "maladies", "Mérycisme", "single", 6,
    "Mérycisme : définition ?",
    ["Régurgitation et remastication répétées"],
    ["Ruminer", "Aliments", "Ravaler"],
    "Comportement alimentaire",
    "Mérycisme (rumination) : régurgitations répétées d’aliments, remâchés, ravalés ou recrachés, pendant ≥ 1 mois, sans cause digestive ; nourrisson, déficience intellectuelle.",
    DSM, saisie=unique("+Régurgitation et remastication répétées", "Ingestion de terre", "Refus alimentaire", "Vomissements provoqués")))
C(Carte("am-w-evol", "71-08", "complications", "Évolution de l’anorexie mentale", "single", 6,
    "Anorexie mentale : cause principale de décès ?",
    ["Complications somatiques et suicide"],
    ["Mortalité", "Dénutrition", "Arythmie"],
    "Pronostic",
    "Anorexie mentale : mortalité la plus élevée des troubles psychiatriques (≈ 5 %/10 ans), par complications somatiques (troubles du rythme, infections) et suicide ; guérison ≈ 50 % à long terme, chronicisation 20 %.",
    HAS, saisie=unique("+Complications somatiques et suicide", "Cancer", "Accident vasculaire cérébral ischémique", "Infection opportuniste par immunodépression")))
C(Carte("bou-w-evol", "71-20", "complications", "Évolution de la boulimie", "single", 6,
    "Boulimie traitée : évolution la plus fréquente ?",
    ["Rémission avec rechutes possibles"],
    ["Pronostic", "Chronicité", "Suivi"],
    "Évolution",
    "Boulimie : évolution souvent fluctuante ; rémission chez environ la moitié des patients à long terme, rechutes fréquentes (stress) ; passages entre types de TCA possibles ; suivi prolongé.",
    HASB, saisie=unique("+Rémission avec rechutes possibles", "Décès précoce", "Guérison en 1 mois", "Schizophrénie")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("am-s-cli1", "071-05", "signes", "Vomissements provoqués", "single", 5,
    "Anorexie avec vomissements provoqués : signe facial évocateur ?",
    ["Hypertrophie parotidienne"],
    ["Glandes salivaires", "Joues", "Purge"],
    "Clinique",
    "Anorexie mentale : aménorrhée, bradycardie, hypotension, hypothermie, acrocyanose, lanugo, peau sèche, cheveux cassants ; en cas de vomissements : hypertrophie parotidienne, érosions dentaires, signe de Russell, hypokaliémie.",
    HAS, saisie=unique("+Hypertrophie parotidienne", "Exophtalmie bilatérale et symétrique", "Paralysie faciale périphérique", "Aphtes géants")))
C(Carte("am-s-cli2", "071-05", "biologie", "Hypokaliémie", "single", 5,
    "Anorexie avec vomissements : trouble ionique à risque cardiaque ?",
    ["Hypokaliémie"],
    ["Purge", "Alcalose", "ECG"],
    "Complication",
    "Les vomissements provoqués et l’abus de laxatifs ou de diurétiques entraînent une hypokaliémie (avec alcalose si vomissements), à risque de troubles du rythme : ionogramme et ECG.",
    HAS, saisie=unique("+Hypokaliémie", "Hyperkaliémie", "Hypercalcémie", "Hypernatrémie")))
C(Carte("am-s-cli3", "071-05", "signes", "Signes physiques", "truefalse", 5,
    "Anorexie mentale : vrai ou faux ?",
    ["Bradycardie, hypothermie, acrocyanose"],
    ["Adaptation", "Extrémités", "Température"],
    "Clinique",
    "La dénutrition de l’anorexie mentale entraîne des signes d’adaptation : bradycardie, hypotension, hypothermie, acrocyanose, lanugo, peau sèche, cheveux cassants, aménorrhée.",
    HAS, saisie=vrai_faux("V Une bradycardie est fréquente | Une tachycardie de repos est la règle",
                          "V Une hypothermie est possible | Une fièvre est habituelle",
                          "V Les cheveux deviennent cassants | Les cheveux deviennent plus épais")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("tca-q-am1", "071-04", "signes", "Anorexie : critères", "multi", 4,
    "Anorexie mentale (DSM-5) : critères diagnostiques ?",
    ["Restriction avec poids bas", "Peur intense de grossir", "Perception du poids altérée"],
    ["DSM-5", "Trois critères", "Image corporelle"],
    "Critères",
    "Anorexie mentale (DSM-5) : restriction des apports conduisant à un poids significativement bas, peur intense de grossir, altération de la perception du poids ou de la forme ; l’aménorrhée n’est plus un critère ; sous-types restrictif ou avec crises-purges.",
    DSM, saisie=multiple("+Restriction avec poids bas", "+Peur intense de grossir", "+Perception du poids altérée", "Aménorrhée de 3 mois", "Vomissements provoqués")))
C(Carte("tca-q-am2", "071-04", "biologie", "Anorexie : bilan", "single", 5,
    "Anorexie mentale avec vomissements : anomalie ionique à rechercher ?",
    ["Hypokaliémie"],
    ["Purges", "Ionogramme", "Arythmie"],
    "Biologie",
    "Le bilan d’une anorexie mentale comprend ionogramme (hypokaliémie si vomissements ou laxatifs), phosphorémie, glycémie, NFS, bilan hépatique, ECG ; il est souvent normal malgré la dénutrition.",
    HAS, saisie=unique("+Hypokaliémie", "Hyperkaliémie", "Hypernatrémie", "Hypercalcémie")))
C(Carte("tca-q-bou1", "071-16", "signes", "Boulimie : critères", "multi", 5,
    "Boulimie (DSM-5) : éléments du diagnostic ?",
    ["Crises avec perte de contrôle", "Comportements compensatoires", "Estime de soi liée au poids"],
    ["DSM-5", "Hebdomadaire", "Trois mois"],
    "Critères",
    "Boulimie : crises de boulimie avec perte de contrôle, comportements compensatoires inappropriés (vomissements, laxatifs, jeûne, sport), au moins une fois par semaine pendant 3 mois, estime de soi influencée par le poids, hors épisode d’anorexie.",
    DSM, saisie=multiple("+Crises avec perte de contrôle", "+Comportements compensatoires", "+Estime de soi liée au poids", "IMC inférieur à 17,5", "Début après 40 ans")))
C(Carte("tca-q-bou2", "071-16", "signes", "Signe de Russell", "single", 5,
    "Boulimie : callosités du dos de la main, nom du signe ?",
    ["Signe de Russell"],
    ["Vomissements", "Doigts", "Incisives"],
    "Examen",
    "Signes physiques de boulimie : callosités sur le dos des doigts (signe de Russell), hypertrophie parotidienne, érosion de l’émail dentaire liées aux vomissements provoqués.",
    HAS, saisie=unique("+Signe de Russell", "Signe de Lasègue", "Signe de Chvostek", "Signe de Murphy positif")))
C(Carte("tca-q-hb1", "071-28", "seuils", "Hyperphagie : fréquence", "single", 5,
    "Hyperphagie boulimique : fréquence minimale des crises ?",
    ["1 fois par semaine, 3 mois"],
    ["DSM-5", "Durée", "Rythme"],
    "Critère",
    "Hyperphagie boulimique : crises de boulimie au moins une fois par semaine depuis 3 mois, avec détresse marquée, sans comportements compensatoires réguliers ; c’est le TCA le plus fréquent en population générale.",
    DSM, saisie=unique("+1 fois par semaine, 3 mois", "1 fois par jour, pendant un mois", "2 fois par mois, 1 an", "1 fois par semaine, 2 semaines")))
C(Carte("tca-q-hb2", "071-28", "signes", "Hyperphagie : épidémiologie", "single", 4,
    "TCA le plus fréquent en population générale ?",
    ["Hyperphagie boulimique"],
    ["Prévalence", "Adulte", "Obésité"],
    "Épidémiologie",
    "L’hyperphagie boulimique est le trouble du comportement alimentaire le plus fréquent en population générale, devant la boulimie et l’anorexie mentale.",
    DSM, saisie=unique("+Hyperphagie boulimique", "Anorexie mentale restrictive", "Boulimie avec vomissements", "Pica")))
C(Carte("tca-q-hbc1", "071-31", "complications", "Hyperphagie : complications", "multi", 5,
    "Hyperphagie boulimique : complications somatiques associées ?",
    ["Obésité", "Diabète de type 2", "Apnées du sommeil"],
    ["Métabolique", "Poids", "Somatique"],
    "Comorbidités",
    "Hyperphagie boulimique : obésité et ses complications (diabète de type 2, syndrome d’apnées du sommeil, HTA) ; comorbidités psychiatriques : dépression, troubles anxieux, faible estime de soi, addictions.",
    HASB, saisie=multiple("+Obésité", "+Diabète de type 2", "+Apnées du sommeil", "Hypokaliémie sévère", "Ostéoporose précoce")))
C(Carte("tca-q-hbc2", "071-31", "signes", "Hyperphagie : estime de soi", "truefalse", 4,
    "Hyperphagie boulimique : vrai ou faux ?",
    ["Comorbidités fréquentes"],
    ["Psychiatrie", "Association"],
    "Terrain",
    "L’hyperphagie boulimique est fréquemment associée à la dépression, aux troubles anxieux et à une faible estime de soi.",
    HASB, saisie=vrai_faux("V Elle est souvent associée à une dépression | Elle est rarement associée à une dépression",
                           "V Elle s’associe à une faible estime de soi | Elle s’associe à une estime de soi élevée",
                           "F Elle comporte des vomissements réguliers | Elle ne comporte pas de vomissements réguliers")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("am-j-asso1", "071-07", "signes", "Anorexie : TOC", "single", 5,
    "Anorexie mentale : trouble anxieux souvent associé, avec rituels alimentaires ?",
    ["Trouble obsessionnel compulsif"],
    ["Rituels", "Vérifications", "Comorbidité"],
    "Comorbidité",
    "Comorbidités fréquentes de l’anorexie mentale : épisode dépressif, troubles anxieux, TOC, usage de substances, risque suicidaire ; elles sont à rechercher systématiquement.",
    HAS, saisie=unique("+Trouble obsessionnel compulsif", "Schizophrénie", "Trouble bipolaire de type 1", "Démence frontotemporale")))
C(Carte("am-j-asso2", "071-07", "complications", "Anorexie : suicide", "truefalse", 5,
    "Anorexie mentale : vrai ou faux ?",
    ["Risque vital psychiatrique"],
    ["Mortalité", "Évaluation"],
    "Pronostic",
    "L’anorexie mentale a l’une des mortalités les plus élevées des troubles psychiatriques, liée aux complications somatiques et au suicide ; le risque suicidaire doit être évalué à chaque consultation.",
    HAS, saisie=vrai_faux("V Le risque suicidaire est accru | Le risque suicidaire est diminué",
                          "V L’usage de substances est une comorbidité possible | L’usage de substances protège de l’anorexie",
                          "F La dépression associée est rare | La dépression associée est fréquente")))
C(Carte("bou-j-dd1", "071-18", "etiologies", "Boulimie et bipolarité", "single", 6,
    "Accès hyperphagiques uniquement pendant des phases d’euphorie et d’insomnie : diagnostic ?",
    ["Trouble bipolaire"],
    ["Humeur", "Épisodes", "Cyclicité"],
    "Différentiel",
    "Diagnostics différentiels de la boulimie : hyperphagie boulimique (sans compensation), anorexie avec crises-purges, épisode dépressif atypique, trouble bipolaire, causes neurologiques (tumeur hypothalamique, Kleine-Levin), causes digestives de vomissements.",
    DSM, saisie=unique("+Trouble bipolaire", "Boulimie", "Anorexie restrictive", "Trouble panique avec agoraphobie")))
C(Carte("bou-j-dd2", "071-18", "etiologies", "Boulimie : neurologique", "single", 6,
    "Hyperphagie récente avec céphalées et troubles visuels : cause à éliminer ?",
    ["Tumeur hypothalamique"],
    ["Imagerie", "Centre de la satiété", "Neurologique"],
    "Différentiel",
    "Une hyperphagie d’apparition récente avec signes neurologiques (céphalées, troubles visuels, endocriniens) fait rechercher une lésion hypothalamique par IRM.",
    DSM, saisie=unique("+Tumeur hypothalamique", "Migraine", "Sclérose en plaques", "Épilepsie")))
C(Carte("bou-j-pec1", "071-22", "medicaments", "Fluoxétine", "single", 5,
    "Boulimie de l’adulte : médicament pouvant compléter la psychothérapie ?",
    ["Fluoxétine"],
    ["ISRS", "Complément", "Dose élevée"],
    "Traitement",
    "Prise en charge de la boulimie : TCC en première intention, avec suivi somatique (kaliémie, dents) et nutritionnel ; la fluoxétine peut compléter ; prise en charge des comorbidités ; hospitalisation si complications.",
    HASB, saisie=unique("+Fluoxétine", "Olanzapine", "Méthylphénidate", "Lithium au long cours")))
C(Carte("bou-j-pec2", "071-22", "biologie", "Boulimie : suivi somatique", "multi", 4,
    "Boulimie avec vomissements : surveillance somatique ?",
    ["Kaliémie", "Examen dentaire", "ECG si hypokaliémie"],
    ["Purges", "Dents", "Ionogramme"],
    "Suivi",
    "Le suivi somatique de la boulimie comprend la kaliémie, l’état dentaire et un ECG en cas d’hypokaliémie ; il accompagne la TCC.",
    HASB, saisie=multiple("+Kaliémie", "+Examen dentaire", "+ECG si hypokaliémie", "Densitométrie trimestrielle", "IRM cérébrale")))
C(Carte("am-j-dd1", "071-06", "etiologies", "Anorexie : différentiels", "multi", 5,
    "Amaigrissement de l’adolescente : causes organiques à éliminer ?",
    ["Hyperthyroïdie", "Maladie cœliaque", "Diabète de type 1"],
    ["Organique", "Bilan", "Endocrinien"],
    "Différentiels",
    "Avant de retenir une anorexie mentale : éliminer MICI (Crohn), maladie cœliaque, hyperthyroïdie, diabète de type 1, tumeur cérébrale, cancer ; différentiels psychiatriques : dépression, TOC, psychose.",
    HAS, saisie=multiple("+Hyperthyroïdie", "+Maladie cœliaque", "+Diabète de type 1", "Hypothyroïdie", "Syndrome de Cushing")))
C(Carte("bou-j-cl1", "071-17", "signes", "Boulimie : poids", "single", 4,
    "Boulimie : poids habituel des patientes ?",
    ["Le plus souvent normal"],
    ["IMC", "Discret", "Caché"],
    "Clinique",
    "Dans la boulimie, le poids est le plus souvent normal, ce qui rend le trouble discret ; signes de vomissements : hypertrophie parotidienne, érosions dentaires, signe de Russell, œsophagite, hypokaliémie.",
    HASB, saisie=unique("+Le plus souvent normal", "Effondré", "Obésité morbide", "Très variable")))
C(Carte("hb-j-cl1", "071-29", "signes", "Crises d’hyperphagie", "multi", 5,
    "Hyperphagie boulimique : caractéristiques des crises (DSM-5) ?",
    ["Manger plus vite", "Manger sans faim", "Culpabilité après la crise"],
    ["DSM-5", "Honte", "Perte de contrôle"],
    "Critères",
    "Crises d’hyperphagie : manger plus vite que la normale, jusqu’à une sensation de distension, sans faim, seul par honte, avec dégoût, culpabilité ou tristesse après la crise.",
    DSM, saisie=multiple("+Manger plus vite", "+Manger sans faim", "+Culpabilité après la crise", "Vomissements provoqués", "Jeûne compensatoire")))
C(Carte("hb-j-dd1", "071-30", "etiologies", "Prader-Willi", "single", 6,
    "Hyperphagie depuis l’enfance, hypotonie néonatale, petite taille : diagnostic ?",
    ["Syndrome de Prader-Willi"],
    ["Génétique", "Chromosome 15", "Obésité"],
    "Différentiel",
    "Différentiels de l’hyperphagie boulimique : boulimie (compensations), épisode dépressif atypique, hyperphagie médicamenteuse (antipsychotiques), causes endocriniennes, syndrome de Prader-Willi.",
    DSM, saisie=unique("+Syndrome de Prader-Willi", "Syndrome de Turner", "Syndrome de Klinefelter", "Trisomie 18")))
C(Carte("hb-j-dd2", "071-30", "signes", "Dépression atypique", "single", 5,
    "Dépression avec hyperphagie et hypersomnie : forme ?",
    ["Caractéristiques atypiques"],
    ["Réactivité", "Appétit", "Sommeil"],
    "Forme",
    "L’épisode dépressif à caractéristiques atypiques associe réactivité de l’humeur, hyperphagie, hypersomnie et sensibilité au rejet : diagnostic différentiel de l’hyperphagie boulimique.",
    DSM, saisie=unique("+Caractéristiques atypiques", "Caractéristiques mélancoliques", "Caractéristiques psychotiques", "Caractéristiques catatoniques")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("am-h-pec1", "071-10", "methodologie", "Anorexie : hospitalisation", "multi", 5,
    "Anorexie mentale : critères somatiques d’hospitalisation ?",
    ["IMC < 14", "Bradycardie < 40/min", "Hypokaliémie < 3 mmol/L"],
    ["Renutrition", "Critères"],
    "Prise en charge",
    "Prise en charge pluridisciplinaire, ambulatoire en première intention, impliquant la famille chez l’adolescent ; hospitalisation selon des critères somatiques (IMC < 14, perte rapide, bradycardie < 40, hypotension, hypokaliémie < 3, hypoglycémie) ou psychiatriques. Risque de syndrome de renutrition inappropriée.",
    HAS, saisie=multiple("+IMC < 14", "+Bradycardie < 40/min", "+Hypokaliémie < 3 mmol/L", "Aménorrhée secondaire", "Hyperactivité physique modérée")))
C(Carte("bou-h-bil1", "071-21", "biologie", "Boulimie : bilan", "truefalse", 5,
    "Boulimie avec vomissements : vrai ou faux ?",
    ["Alcalose hypokaliémique attendue"],
    ["Vomissements", "Ionogramme"],
    "Bilan",
    "Bilan : poids et IMC, examen dentaire (érosions), glandes parotides, ionogramme (hypokaliémie, alcalose métabolique hypochlorémique), fonction rénale, ECG si hypokaliémie.",
    HAS, saisie=vrai_faux("V Les vomissements répétés donnent une alcalose métabolique | Les vomissements répétés donnent une acidose métabolique",
                          "V Une hypertrophie parotidienne est possible | Une hypertrophie parotidienne écarte une boulimie",
                          "F L’ECG est inutile en cas d’hypokaliémie | L’ECG s’impose en cas d’hypokaliémie")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("bou-g-com1", "071-19", "signes", "Boulimie : risque suicidaire", "truefalse", 5,
    "Boulimie et comorbidités : vrai ou faux ?",
    ["Risque suicidaire à évaluer"],
    ["Impulsivité", "Addictions"],
    "Comorbidités",
    "Comorbidités fréquentes : dépression, troubles anxieux, addictions (alcool, cannabis), personnalité borderline, automutilations et conduites suicidaires ; évaluation systématique du risque suicidaire.",
    HAS, saisie=vrai_faux("V La dépression est une comorbidité fréquente | La dépression est rare dans la boulimie",
                          "V Les automutilations sont plus fréquentes | Les automutilations sont exceptionnelles",
                          "F Les addictions sont rares dans la boulimie | Les addictions sont fréquentes dans la boulimie")))
C(Carte("hb-g-pec1", "071-32", "methodologie", "Hyperphagie boulimique : régime", "single", 5,
    "Hyperphagie boulimique avec obésité : place d’un régime hypocalorique strict ?",
    ["À éviter, il entretient les crises"],
    ["TCC", "Restriction"],
    "Principes",
    "Hyperphagie boulimique : TCC en première intention, objectif prioritaire de réduction des crises avant la perte de poids ; un régime hypocalorique strict entretient les crises ; dépister les complications de l’obésité et les comorbidités psychiatriques.",
    HAS, saisie=unique("+À éviter, il entretient les crises", "Première intention avant la TCC", "Indiqué dès le diagnostic", "Remplace la psychothérapie")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("tca-d-pica1", "071-33", "maladies", "Pica et saturnisme", "single", 4,
    "Pica avec ingestion d’écailles de peinture : complication à rechercher ?",
    ["Saturnisme"],
    ["Plomb", "Logement ancien"],
    "Toxique",
    "Pica : ingestion répétée de substances non nutritives (terre, craie, écailles de peinture) pendant au moins 1 mois, inappropriée au développement. Rechercher une carence martiale, une déficience intellectuelle, une intoxication au plomb (saturnisme).",
    DSM, saisie=unique("+Saturnisme", "Hypothyroïdie", "Diabète", "Hémochromatose")))
C(Carte("tca-d-pica2", "071-33", "maladies", "Durée du pica", "single", 5,
    "Pica (DSM-5) : durée minimale des ingestions ?",
    ["1 mois"],
    ["Non nutritif", "Répété"],
    "Durée",
    "Pica : ingestions répétées pendant au moins 1 mois, inappropriées au niveau de développement et non intégrées à une pratique culturelle.",
    DSM, saisie=unique("+1 mois", "1 semaine", "6 mois", "1 an")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("am-b-evo1", "071-08", "complications", "Anorexie : mortalité", "single", 4,
    "Anorexie mentale : particularité de la mortalité ?",
    ["La plus élevée des troubles psychiatriques"],
    ["Dénutrition", "Suicide"],
    "Pronostic",
    "Anorexie mentale : environ 50 % de guérisons, 30 % d’améliorations partielles, 20 % de formes chroniques ; mortalité la plus élevée des troubles psychiatriques (≈ 5 %/10 ans, dénutrition et suicide) ; la prise en charge précoce améliore le pronostic.",
    HAS, saisie=unique("+La plus élevée des troubles psychiatriques", "Nulle chez l’adolescente", "Inférieure à la population générale", "Liée aux traitements")))
C(Carte("am-b-evo2", "071-08", "complications", "Anorexie : chronicité", "single", 5,
    "Anorexie mentale : part de formes chroniques ?",
    ["≈ 20 %"],
    ["Évolution", "Rémission"],
    "Proportion",
    "≈ 50 % de guérisons, 30 % d’améliorations partielles, 20 % de formes chroniques.",
    HAS, saisie=unique("+≈ 20 %", "≈ 1 %", "≈ 70 %", "≈ 50 %")))
C(Carte("am-b-evo3", "071-08", "complications", "Mortalité à 10 ans", "single", 5,
    "Anorexie mentale : mortalité à 10 ans ?",
    ["≈ 5 %"],
    ["Suicide", "Cachexie"],
    "Taux",
    "Mortalité ≈ 5 % à 10 ans, par complications de la dénutrition et suicide.",
    HAS, saisie=unique("+≈ 5 %", "≈ 50 %", "≈ 0,05 %", "≈ 25 %")))
C(Carte("tca-b-def1", "071-01", "maladies", "TCA : définition", "single", 4,
    "Troubles des conduites alimentaires : définition ?",
    ["Comportement alimentaire perturbé, préoccupation du poids"],
    ["Durable", "Image du corps"],
    "Définition",
    "Les TCA sont des perturbations durables du comportement alimentaire avec préoccupations excessives pour le poids et la silhouette ; leur origine est multifactorielle : vulnérabilité génétique, facteurs psychologiques (perfectionnisme, faible estime de soi), familiaux, socioculturels (idéal de minceur), événements de vie.",
    HAS, saisie=unique("+Comportement alimentaire perturbé, préoccupation du poids", "Allergie alimentaire multiple", "Malabsorption intestinale", "Régime végétarien")))
C(Carte("tca-b-def2", "071-01", "etiologies", "TCA : facteurs", "multi", 5,
    "TCA : facteurs étiologiques ?",
    ["Génétique, perfectionnisme, faible estime de soi, idéal de minceur"],
    ["Multifactoriel", "Culture"],
    "Origine",
    "Origine multifactorielle : vulnérabilité génétique, facteurs psychologiques (perfectionnisme, faible estime de soi), familiaux, socioculturels (idéal de minceur), événements de vie.",
    HAS, saisie=multiple("+Vulnérabilité génétique", "+Faible estime de soi", "+Idéal de minceur", "Carence en fer", "Infection virale")))
C(Carte("tca-b-mer2", "071-34", "complications", "Mérycisme : risque", "single", 5,
    "Mérycisme : complication principale ?",
    ["Dénutrition"],
    ["Pertes", "Nourrisson"],
    "Risque",
    "Les régurgitations répétées exposent à la dénutrition et aux troubles hydroélectrolytiques.",
    DSM, saisie=unique("+Dénutrition", "Obésité", "Hypercalcémie", "Diabète")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("am-r-bou1", "071-23", "prises-en-charge", "Boulimie : hospitalisation", "multiple", 5,
    "Boulimie : indications d’hospitalisation ?",
    ["Hypokaliémie sévère", "Risque suicidaire", "Addiction sévère associée", "Échec de l’ambulatoire"],
    ["Vomissements", "Somatique"],
    "Hospitalisation",
    "Hospitaliser si complications somatiques (hypokaliémie sévère, troubles du rythme), risque suicidaire, addiction sévère associée, échec de la prise en charge ambulatoire.",
    HASB, saisie=multiple("+Hypokaliémie sévère", "+Risque suicidaire", "+Addiction sévère associée", "+Échec de l’ambulatoire", "IMC normal", "Première consultation")))
C(Carte("am-r-bou2", "071-26", "prises-en-charge", "Boulimie : nutrition", "single", 5,
    "Boulimie : principe nutritionnel clé ?",
    ["Repas réguliers sans restriction"],
    ["Crises", "Diététicien"],
    "Nutrition",
    "La restriction entretient les crises : 3 repas et collations réguliers, sans aliment interdit, avec un diététicien ; psychothérapie (TCC) centrée sur les crises et la gestion des émotions.",
    HASB, saisie=unique("+Repas réguliers sans restriction", "Jeûne entre les crises", "Régime hypocalorique strict", "Supprimer les sucres")))
C(Carte("am-r-bou3", "071-24", "prises-en-charge", "Boulimie : psychothérapie", "multiple", 5,
    "Boulimie : axes de la TCC ?",
    ["Régulariser l’alimentation", "Gestion des émotions", "Prévention des crises"],
    ["Cognitive", "Comportementale"],
    "Psychothérapie",
    "TCC spécifique : régularisation de l’alimentation, analyse et prévention des crises et des comportements compensatoires, travail sur l’image du corps, gestion des émotions ; thérapie familiale chez l’adolescent.",
    HASB, saisie=multiple("+Régulariser l’alimentation", "+Gestion des émotions", "+Prévention des crises", "Restriction calorique", "Pesées pluriquotidiennes")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("am-t-ren1", "071-14", "complications", "Syndrome de renutrition inappropriée", "multiple", 4,
    "Syndrome de renutrition inappropriée : anomalies ?",
    ["Hypophosphorémie", "Hypokaliémie", "Rétention hydrosodée", "Arythmies"],
    ["Progressive", "Thiamine"],
    "Nutrition",
    "Le syndrome de renutrition inappropriée (hypophosphorémie, hypokaliémie, hypomagnésémie, rétention hydrosodée, arythmies, insuffisance cardiaque) se prévient par une renutrition progressive, la supplémentation en phosphore et l’apport de la thiamine.",
    HASB, saisie=multiple("+Hypophosphorémie", "+Hypokaliémie", "+Rétention hydrosodée", "+Arythmies", "Hyperphosphorémie", "Hypercalcémie")))
C(Carte("am-t-ren2", "071-14", "prises-en-charge", "Renutrition dans l’anorexie", "truefalse", 4,
    "Renutrition dans l’anorexie : vrai ou faux ?",
    ["Évaluer"],
    ["Phosphore", "Vitamine B1"],
    "Nutrition",
    "Renutrition orale de préférence, progressive, avec surveillance du phosphore et supplémentation en thiamine ; nutrition entérale si échec ou dénutrition sévère.",
    HASB, saisie=vrai_faux("V Renutrition progressive | Renutrition rapide d’emblée", "V Voie orale privilégiée | Voie parentérale privilégiée", "V Thiamine en début de renutrition | Thiamine contre-indiquée")))
C(Carte("am-t-boul1", "071-25", "medicaments", "Pharmacothérapie de la boulimie", "truefalse", 4,
    "Boulimie : vrai ou faux ?",
    ["Évaluer"],
    ["Crises", "Psychothérapie"],
    "Médicaments",
    "La fluoxétine à 60 mg/j réduit la fréquence des crises de boulimie, en complément de la psychothérapie ; le bupropion est contre-indiqué (crises convulsives).",
    HAS, saisie=vrai_faux("V Fluoxétine à 60 mg/j | Fluoxétine à 5 mg/j", "V Bupropion contre-indiqué | Bupropion en première intention", "V En complément de la psychothérapie | En remplacement de la psychothérapie")))
C(Carte("am-t-boul2", "071-25", "medicaments", "Bupropion et boulimie", "single", 4,
    "Bupropion dans la boulimie : risque ?",
    ["Crises convulsives"],
    ["Contre-indiqué", "Purges"],
    "Médicaments",
    "Le bupropion abaisse le seuil épileptogène : contre-indiqué dans la boulimie (crises convulsives favorisées par les troubles ioniques).",
    HAS, saisie=unique("+Crises convulsives", "Hépatite", "Agranulocytose", "Hypothyroïdie")))
C(Carte("am-t-boul3", "071-20", "maladies", "Évolution de la boulimie", "truefalse", 4,
    "Boulimie : rémission, rechutes et durée du suivi ?",
    ["Évaluer"],
    ["Long terme", "Rechutes"],
    "Pronostic",
    "Rémission chez environ la moitié des patients à long terme, rechutes fréquentes, chronicisation pour une partie ; comorbidités (dépression, addictions) ; nécessite un suivi prolongé.",
    HAS, saisie=vrai_faux("V Rémission chez environ la moitié | Rémission chez moins de 5 %", "V Rechutes fréquentes | Rechutes rares", "V Suivi prolongé | Suivi de quelques semaines")))
C(Carte("am-t-bil1", "071-09", "biologie", "Bilan de l’anorexie", "multiple", 4,
    "Anorexie mentale : bilan initial ?",
    ["Kaliémie", "Phosphorémie", "ECG", "Albumine"],
    ["Purges", "Bradycardie"],
    "Examens",
    "Bilan : poids, IMC, PA, fréquence cardiaque (bradycardie), température ; ionogramme (hypokaliémie si purges), phosphorémie, magnésémie, albumine, glycémie, NFS, bilan hépatique, ECG ; ostéodensitométrie si aménorrhée > 6 mois.",
    HAS, saisie=multiple("+Kaliémie", "+Phosphorémie", "+ECG", "+Albumine", "IRM cérébrale", "Coloscopie")))
C(Carte("am-t-bil2", "071-09", "imagerie", "Ostéodensitométrie", "single", 4,
    "Anorexie : ostéodensitométrie si aménorrhée de plus de ?",
    ["6 mois"],
    ["Ostéoporose", "Densité"],
    "Examens",
    "Ostéodensitométrie si aménorrhée > 6 mois (risque d’ostéopénie et d’ostéoporose).",
    HAS, saisie=unique("+6 mois", "1 mois", "3 ans", "10 ans")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("am-o-hos2", "071-11", "seuils", "Anorexie : fréquence cardiaque", "unique", 4,
    "Anorexie mentale : bradycardie imposant l’hospitalisation ?",
    ["< 40/min"],
    ["Dénutrition", "HAS"],
    "Seuil",
    "Bradycardie < 40/min (adulte) : critère d’hospitalisation, avec PAS < 80 mmHg, hypokaliémie < 3 mmol/L, hypoglycémie < 0,6 g/L, IMC < 14.",
    HAS, saisie=unique("+< 40/min", "< 60/min", "< 70/min", "< 25/min")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("am-i-med1", "071-13", "medicaments", "Anorexie mentale : médicaments", "truefalse", 4,
    "Anorexie mentale : place des psychotropes, vrai ou faux ?",
    ["Évaluer"],
    ["QT", "Comorbidité"],
    "Médicaments",
    "Aucun médicament ne traite l’anorexie mentale elle-même ; les psychotropes visent les comorbidités (dépression, anxiété) avec prudence ; vigilance cardiaque : allongement du QT majoré par l’hypokaliémie et la dénutrition.",
    HASB, saisie=vrai_faux("V Médicaments pour les comorbidités | Médicament spécifique de l’anorexie", "V QT allongé par l’hypokaliémie | QT raccourci par l’hypokaliémie", "V Prudence chez la patiente dénutrie | Doses majorées chez la patiente dénutrie")))
C(Carte("am-i-med2", "071-13", "complications", "Anorexie et risque cardiaque des psychotropes", "unique", 4,
    "Anorexie mentale : désordre aggravant le risque de torsade sous psychotrope ?",
    ["Hypokaliémie"],
    ["QT", "Vomissements"],
    "Risque",
    "L’hypokaliémie (vomissements, laxatifs) et la dénutrition allongent le QT : risque de torsade de pointes sous psychotropes ; ECG et kaliémie avant prescription.",
    HAS, saisie=unique("+Hypokaliémie", "Hyperkaliémie", "Hypernatrémie", "Hyperglycémie")))
C(Carte("am-i-phy1", "071-02", "etiologies", "TCA : modèle physiopathologique", "match", 4,
    "Facteur et rôle dans les TCA : appariez.",
    ["Appariement"],
    ["Multifactoriel", "Cognition"],
    "Physiopathologie",
    "Modèle multifactoriel : facteurs prédisposants (vulnérabilité génétique, neurobiologique, traits de personnalité perfectionnistes), facteurs déclenchants (régime, événement de vie, puberté), facteurs d’entretien (effets de la dénutrition sur la cognition et l’humeur, renforcement social).",
    HAS, saisie=appariement(("Vulnérabilité génétique", "Prédisposant"), ("Régime amaigrissant", "Déclenchant"), ("Effets de la dénutrition", "Entretien"))))
C(Carte("am-i-phy2", "071-02", "mecanismes", "Dénutrition et entretien du TCA", "unique", 4,
    "Anorexie mentale : rôle de la dénutrition ?",
    ["Entretient le trouble"],
    ["Cercle vicieux", "Cognition"],
    "Entretien",
    "La dénutrition modifie la cognition (rigidité, obsessions alimentaires), l’humeur et la satiété : elle entretient le trouble, d’où la priorité de la renutrition.",
    HAS, saisie=unique("+Entretient le trouble", "Guérit le trouble", "Sans effet psychique", "Protège de la dépression")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("am-l-hb1", "071-27", "seuils", "Hyperphagie boulimique : épidémiologie", "truefalse", 3,
    "Hyperphagie boulimique : vrai ou faux ?",
    ["Évaluer"],
    ["Compulsions", "Obésité"],
    "Épidémiologie",
    "L’hyperphagie boulimique est le TCA le plus fréquent (≈ 2-3 %), avec un sex-ratio plus équilibré que l’anorexie et la boulimie ; elle est fréquente chez les obèses demandeurs de chirurgie bariatrique.",
    DSM, saisie=vrai_faux("V TCA le plus fréquent | TCA le plus rare", "V Sex-ratio plus équilibré | Quasi-exclusivité féminine", "V Fréquente avant chirurgie bariatrique | Rare avant chirurgie bariatrique")))
C(Carte("am-l-hb2", "071-27", "seuils", "Prévalence de l’hyperphagie", "unique", 3,
    "Hyperphagie boulimique : prévalence ?",
    ["≈ 2-3 %"],
    ["Compulsions", "Obésité"],
    "Prévalence",
    "Prévalence de l’hyperphagie boulimique ≈ 2-3 % (vie entière), supérieure à celle de la boulimie (≈ 1-1,5 %) et de l’anorexie (≈ 0,5-1 %).",
    AESP, saisie=unique("+≈ 2-3 %", "≈ 0,1 %", "≈ 15 %", "≈ 30 %")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("am-a-epi1", "071-03", "sante-publique", "Anorexie mentale : épidémiologie", "truefalse", 2,
    "Anorexie mentale en chiffres : vrai ou faux ?",
    ["Évaluer"],
    ["Adolescente", "Mortalité"],
    "Épidémiologie",
    "Prévalence ≈ 1 % chez les jeunes femmes, sex-ratio ≈ 1 homme pour 8 femmes, début vers 14-17 ans. Mortalité la plus élevée des troubles psychiatriques (dénutrition, suicide).",
    HAS, saisie=vrai_faux("V Sex-ratio d’environ 1 homme pour 8 | Sex-ratio équilibré", "V Début vers 14-17 ans | Début vers 40 ans", "V Prévalence ≈ 1 % des jeunes femmes | Prévalence ≈ 15 % des jeunes femmes")))
C(Carte("am-a-epi2", "071-03", "seuils", "Âge de début de l’anorexie", "unique", 2,
    "Anorexie mentale : âge de début typique ?",
    ["14-17 ans"],
    ["Adolescence", "Pic"],
    "Épidémiologie",
    "L’anorexie mentale débute typiquement vers 14-17 ans ; formes prépubères et tardives possibles.",
    HAS, saisie=unique("+14-17 ans", "6-8 ans", "25-30 ans", "45-50 ans")))
C(Carte("am-a-epi3", "071-03", "complications", "Mortalité de l’anorexie", "unique", 3,
    "Anorexie mentale : causes principales de décès ?",
    ["Dénutrition et suicide"],
    ["Mortalité", "Psychiatrie"],
    "Pronostic",
    "L’anorexie mentale a la mortalité la plus élevée des troubles psychiatriques : complications de la dénutrition (troubles du rythme, hypokaliémie) et suicide.",
    HAS, saisie=unique("+Dénutrition et suicide", "Infections nosocomiales", "Cancers digestifs", "Accidents de la route")))
C(Carte("am-a-bou1", "071-15", "sante-publique", "Boulimie : épidémiologie", "truefalse", 3,
    "Boulimie : vrai ou faux ?",
    ["Évaluer"],
    ["Crises", "Restriction"],
    "Épidémiologie",
    "La boulimie touche ≈ 1,5 % des femmes, débute souvent en fin d’adolescence, souvent après une période de restriction ; le poids est habituellement normal.",
    HAS, saisie=vrai_faux("V Début après une période de restriction | Début sans restriction préalable", "V Poids habituellement normal | Poids habituellement très bas", "V Environ 1,5 % des femmes | Environ 15 % des femmes")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("am-p-hyp1", "071-29", "signes", "Hyperphagie boulimique", "multiple", 3,
    "Hyperphagie boulimique : éléments cliniques associés ?",
    ["Manger jusqu’à l’inconfort", "Manger sans faim", "Honte après la crise"],
    ["Comportement alimentaire", "Crises"],
    "Sémiologie",
    "Crises d’hyperphagie avec perte de contrôle, manger rapidement, jusqu’à une sensation de distension ou d’inconfort, sans faim, seul par gêne, avec honte ou culpabilité ensuite ; sans comportement compensatoire ; complications de l’obésité (diabète, HTA, arthrose).",
    DSM, saisie=multiple("+Manger jusqu’à l’inconfort", "+Manger sans faim", "+Honte après la crise", "Vomissements provoqués réguliers", "Restriction avec IMC très bas")))
C(Carte("am-p-hyp2", "071-29", "complications", "Complications de l’hyperphagie boulimique", "unique", 3,
    "Hyperphagie boulimique : complication somatique principale ?",
    ["Obésité et ses complications"],
    ["Comportement alimentaire", "Poids"],
    "Somatique",
    "Sans comportement compensatoire, l’hyperphagie boulimique conduit à l’obésité et à ses complications : diabète, HTA, SAOS, arthrose.",
    DSM, saisie=unique("+Obésité et ses complications", "Hypokaliémie par vomissements", "Aménorrhée par dénutrition", "Hypertrophie parotidienne isolée")))
C(Carte("am-p-bou2", "071-22", "prises-en-charge", "Régulariser l’alimentation", "unique", 3,
    "Boulimie : rythme alimentaire recommandé ?",
    ["3 repas et 2 collations"],
    ["Comportement alimentaire", "Rythme"],
    "Alimentation",
    "La régularisation de l’alimentation (3 repas et 2 collations, sans restriction) réduit les crises de boulimie en cassant le cycle restriction-crise.",
    HASB, saisie=unique("+3 repas et 2 collations", "1 repas unique le soir", "Jeûne intermittent de 16 h", "Régime hypocalorique strict")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("am-n2-bou1", "071-16", "signes", "Signes physiques de boulimie", "multiple", 3,
    "Boulimie avec vomissements provoqués : signes physiques ?",
    ["Érosion de l’émail dentaire", "Callosités sur le dos des doigts", "Hypertrophie parotidienne"],
    ["Comportement alimentaire", "Examen"],
    "Examen",
    "Érosion de l’émail dentaire liée aux vomissements provoqués, callosités sur le dos des doigts (signe de Russell), hypertrophie parotidienne ; usage de laxatifs, diurétiques ; poids souvent normal, ce qui rend le trouble discret ; complications : hypokaliémie, œsophagite.",
    DSM, saisie=multiple("+Érosion de l’émail dentaire", "+Callosités sur le dos des doigts", "+Hypertrophie parotidienne", "Lanugo abondant", "Bradycardie à 30/min")))
C(Carte("am-n2-hyp1", "071-30", "maladies", "Hyperphagie : différentiels", "multiple", 4,
    "Hyperphagie : diagnostics différentiels ?",
    ["Dépression à caractéristiques atypiques", "Prise d’antipsychotiques", "Causes endocriniennes"],
    ["Comportement alimentaire", "Poids"],
    "Différentiels",
    "L’épisode dépressif à caractéristiques atypiques associe réactivité de l’humeur, hyperphagie, hypersomnie, sensibilité au rejet ; médicaments (antipsychotiques, corticoïdes) ; causes endocriniennes ; grignotage sans perte de contrôle.",
    DSM, saisie=multiple("+Dépression à caractéristiques atypiques", "+Prise d’antipsychotiques", "+Causes endocriniennes", "Anorexie restrictive", "Hyperthyroïdie amaigrissante")))
C(Carte("am-n2-ano1", "071-04", "maladies", "Critères de l’anorexie mentale (DSM-5)", "truefalse", 3,
    "Anorexie mentale selon le DSM-5 : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Comportement alimentaire", "Critères"],
    "Diagnostic",
    "Restriction des apports conduisant à un poids significativement bas, peur intense de grossir, perturbation de l’image du corps ; l’aménorrhée n’est plus requise ; type restrictif ou avec crises de boulimie et conduites de purge ; le bilan (ionogramme…) est souvent normal malgré la dénutrition.",
    DSM, saisie=vrai_faux("V Aménorrhée non requise | Aménorrhée requise", "V Bilan souvent normal | Bilan constamment perturbé", "V Forme avec purge possible | Purge exclut l’anorexie")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("am-q2-dd1", "071-06", "maladies", "Anorexie mentale : différentiels", "multiple", 3,
    "Amaigrissement de l’adolescente : diagnostics différentiels de l’anorexie mentale ?",
    ["MICI", "Hyperthyroïdie", "Insuffisance surrénale", "Craniopharyngiome"],
    ["Poids", "Adolescente"],
    "Différentiels",
    "Somatiques : MICI, maladie cœliaque, diabète de type 1, hyperthyroïdie, insuffisance surrénale, tumeur cérébrale (craniopharyngiome), cancer. Psychiatriques : dépression, trouble obsessionnel compulsif, psychose, phobie alimentaire (ARFID).",
    HAS, saisie=multiple("+MICI", "+Hyperthyroïdie", "+Insuffisance surrénale", "+Craniopharyngiome", "Syndrome de Cushing", "Hypothyroïdie")))
C(Carte("am-q2-bou1", "071-18", "maladies", "Boulimie : différentiels", "truefalse", 3,
    "Boulimie et diagnostics différentiels : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Crises", "Neurologie"],
    "Différentiels",
    "Une hyperphagie d’apparition récente avec signes neurologiques fait rechercher une lésion hypothalamique par IRM (Klüver-Bucy, Kleine-Levin). Éliminer les causes digestives de vomissements, les médicaments orexigènes. Hyperphagie boulimique : crises sans compensation, TCA le plus fréquent, associé à l’obésité et aux addictions.",
    DSM, saisie=vrai_faux("V Signes neurologiques : IRM | Signes neurologiques : sans examen", "V Hyperphagie boulimique sans compensation | Hyperphagie boulimique avec vomissements", "V Obésité associée fréquente | Maigreur associée habituelle")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("am-r2-cli1", "071-05", "signes", "Anorexie mentale : signes somatiques", "multiple", 2,
    "Anorexie mentale : signes cliniques et biologiques associés ?",
    ["Bradycardie", "Hypothermie", "Lanugo", "Hypokaliémie si vomissements"],
    ["Dénutrition", "Adaptation"],
    "Somatique",
    "Signes d’adaptation à la dénutrition : bradycardie, hypotension, hypothermie, acrocyanose, peau sèche, lanugo, aménorrhée. Vomissements ou prise de laxatifs ou de diurétiques : hypokaliémie à risque de troubles du rythme. Ostéoporose, hypoglycémies.",
    HAS, saisie=multiple("+Bradycardie", "+Hypothermie", "+Lanugo", "+Hypokaliémie si vomissements", "Tachycardie de repos", "Hyperthermie")))
C(Carte("am-r2-pec1", "071-10", "prises-en-charge", "Anorexie mentale : prise en charge", "truefalse", 3,
    "Prise en charge de l’anorexie mentale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Dénutrition", "Famille"],
    "Prise en charge",
    "Prise en charge pluridisciplinaire ambulatoire (somatique, nutritionnelle, psychologique), thérapie impliquant la famille chez l’adolescent, hospitalisation selon des critères somatiques (IMC très bas, bradycardie, hypokaliémie) ou psychiatriques. Renutrition progressive : risque de syndrome de renutrition inappropriée (hypophosphatémie).",
    HAS, saisie=vrai_faux("V Renutrition progressive | Renutrition rapide à 3 000 kcal", "V Famille impliquée chez l’adolescent | Famille tenue à l’écart", "V Hypophosphatémie de renutrition | Hyperphosphatémie de renutrition")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("am-s2-pic1", "071-33", "maladies", "Pica et mérycisme", "match", 3,
    "Associer chaque trouble alimentaire à sa définition.",
    ["Appariement"],
    ["Alimentation", "Enfant"],
    "Définitions",
    "Pica : ingestion répétée de substances non nutritives (terre, écailles de peinture) pendant ≥ 1 mois, inappropriée au niveau de développement et non intégrée à une pratique culturelle ; associée à une déficience intellectuelle, risque d’intoxication au plomb. Mérycisme : régurgitations répétées remâchées, réavalées ou recrachées pendant ≥ 1 mois, sans cause digestive.",
    DSM, saisie=appariement(("Pica", "Substances non nutritives"), ("Mérycisme", "Aliments régurgités puis remâchés"), ("Boulimie", "Crises avec compensation"))))
C(Carte("am-s2-bou1", "071-21", "biologie", "Boulimie : bilan", "multiple", 2,
    "Boulimie avec vomissements : bilan paraclinique utile ?",
    ["Kaliémie", "Créatinine", "ECG", "Examen dentaire"],
    ["Purge", "Bilan"],
    "Retentissement",
    "Boulimie : bilan clinique (poids, IMC, parotidomégalie, érosions dentaires, signe de Russell) et paraclinique : ionogramme (hypokaliémie, alcalose), fonction rénale (créatinine), ECG si hypokaliémie, examen dentaire.",
    HAS, saisie=multiple("+Kaliémie", "+Créatinine", "+ECG", "+Examen dentaire", "Scanner cérébral", "Coloscopie")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("am-u2-evo1", "071-08", "complications", "Évolution de l’anorexie mentale", "truefalse", 3,
    "Évolution de l’anorexie mentale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Restriction", "Pronostic"],
    "Évolution",
    "Anorexie mentale : environ 50 % de guérisons, 30 % d’améliorations partielles, 20 % de formes chroniques ; mortalité la plus élevée des troubles psychiatriques (dénutrition, infections, troubles du rythme, suicide). La prise en charge précoce améliore le pronostic.",
    HAS, saisie=vrai_faux("V Prise en charge précoce : meilleur pronostic | Délai de prise en charge sans effet", "V Environ la moitié guérit | Environ 10 % guérissent", "V Décès possible par infection | Mortalité inférieure à la population générale")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("am-x2-hos1", "071-11", "seuils", "Critères d’hospitalisation de l’anorexie mentale", "multiple", 2,
    "Anorexie mentale : critères d’hospitalisation ?",
    ["PAS < 80 mmHg", "Hypoglycémie < 0,6 g/L", "Bradycardie < 40/min"],
    ["Poids", "Adolescent"],
    "Gravité",
    "Critères somatiques d’hospitalisation : IMC < 14 kg/m² chez l’adulte, perte de poids rapide, bradycardie < 40/min, PAS < 80 mmHg, hypoglycémie < 0,6 g/L, hypokaliémie < 3 mmol/L, hypothermie < 35 °C, troubles de conscience.",
    HAS, saisie=multiple("+PAS < 80 mmHg", "+Hypoglycémie < 0,6 g/L", "+Bradycardie < 40/min", "Fréquence cardiaque à 70/min", "Kaliémie à 4 mmol/L")))
C(Carte("am-x2-bou1", "071-26", "prises-en-charge", "Prise en charge nutritionnelle de la boulimie", "truefalse", 2,
    "Boulimie, nutrition : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Crises", "Alimentation"],
    "Restriction",
    "Prise en charge centrée sur les crises : régularisation des repas (3 repas + collations) avec un diététicien, car la restriction entretient les crises ; psychothérapie (TCC), travail sur la gestion des émotions.",
    HASB, saisie=vrai_faux("V La restriction entretient les crises | La restriction prévient les crises", "V Repas réguliers | Jeûne entre les crises", "V Diététicien associé | Diététicien inutile")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("am-z2-bou1", "071-22", "prises-en-charge", "Mécanisme de la régularisation alimentaire", "unique", 2,
    "Boulimie : pourquoi régulariser les repas ?",
    ["Casser le cycle restriction-crise"],
    ["Crises", "Alimentation"],
    "Rythme",
    "Régularisation de l’alimentation (3 repas et 2 collations) : réduit les crises de boulimie en cassant le cycle restriction-crise. Prise en charge : TCC en première intention, fluoxétine en complément si besoin, surveillance de la kaliémie si vomissements.",
    HAS, saisie=unique("+Casser le cycle restriction-crise", "Perdre du poids rapidement", "Réduire la kaliémie", "Augmenter la satiété par le jeûne")))
C(Carte("am-z2-bou2", "071-17", "signes", "Poids dans la boulimie", "unique", 2,
    "Boulimie : pourquoi le trouble reste-t-il souvent caché ?",
    ["Poids habituellement normal"],
    ["Crises", "Vomissements"],
    "Discrétion",
    "Dans la boulimie, le poids est le plus souvent normal, ce qui rend le trouble discret ; crises cachées, honte. Signes de vomissements provoqués : hypertrophie parotidienne, érosions dentaires, signe de Russell, hypokaliémie.",
    HAS, saisie=unique("+Poids habituellement normal", "Maigreur extrême visible", "Obésité morbide", "Ictère cutanéo-muqueux franc")))
C(Carte("am-z2-hb1", "071-28", "maladies", "Hyperphagie boulimique et anorexie", "truefalse", 2,
    "Hyperphagie boulimique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Crises", "Poids"],
    "Diagnostic",
    "Hyperphagie boulimique : crises au moins une fois par semaine pendant 3 mois, avec détresse marquée, sans comportements compensatoires réguliers, en dehors de l’anorexie mentale ; souvent associée à un surpoids ; TCA le plus fréquent en population générale.",
    DSM, saisie=vrai_faux("V Détresse marquée | Absence de détresse", "V Souvent associée au surpoids | Souvent associée à la maigreur", "V Plus fréquent des TCA | Plus rare des TCA")))
C(Carte("am-z2-bo3", "071-16", "maladies", "Boulimie et anorexie", "unique", 3,
    "Boulimie (DSM-5) : condition vis-à-vis de l’anorexie ?",
    ["Hors épisode d’anorexie"],
    ["Crises", "Vomissements"],
    "Exclusion",
    "Boulimie : crises avec perte de contrôle et comportements compensatoires (vomissements, usage de laxatifs, jeûne, exercice) au moins une fois par semaine pendant 3 mois ; estime de soi influencée par le poids ; survenant hors épisode d’anorexie mentale.",
    DSM, saisie=unique("+Hors épisode d’anorexie", "Pendant une anorexie", "Après 3 ans d’anorexie", "Associée à une anorexie de type restrictif")))
C(Carte("am-z2-hb2", "071-32", "prises-en-charge", "Suivi somatique de l’hyperphagie boulimique", "multiple", 2,
    "Hyperphagie boulimique : volets de la prise en charge ?",
    ["Dépister les complications de l’obésité", "Traiter les comorbidités psychiatriques", "TCC"],
    ["Crises", "Poids"],
    "Volets",
    "Prise en charge : TCC en première intention, réduction des crises avant la perte de poids, éviter les régimes restrictifs, prise en charge des comorbidités psychiatriques (dépression), dépister les complications de l’obésité (diabète, HTA, apnées).",
    HAS, saisie=multiple("+Dépister les complications de l’obésité", "+Traiter les comorbidités psychiatriques", "+TCC", "Régime hypocalorique strict", "Coupe-faim")))
C(Carte("am-z2-an1", "071-06", "maladies", "Différentiels psychiatriques de l’anorexie", "multiple", 2,
    "Anorexie mentale : diagnostics différentiels psychiatriques ?",
    ["Dépression", "Phobie alimentaire", "Psychose"],
    ["Amaigrissement", "Adolescente"],
    "Psychiatrie",
    "Différentiels psychiatriques de l’anorexie mentale : dépression (perte d’appétit sans peur de grossir), trouble obsessionnel compulsif, phobie alimentaire (peur d’avaler, de vomir), psychose (délire d’empoisonnement), ARFID.",
    HAS, saisie=multiple("+Dépression", "+Phobie alimentaire", "+Psychose", "Hyperphagie boulimique", "Trouble bipolaire de type I")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("am-a3-atyp1", "071-30", "maladies", "Dépression à caractéristiques atypiques", "multiple", 2,
    "Épisode dépressif à caractéristiques atypiques : éléments ?",
    ["Réactivité de l’humeur", "Sensibilité au rejet", "Hypersomnie"],
    ["Thymie", "Atypique"],
    "Tableau",
    "Épisode dépressif à caractéristiques atypiques : réactivité de l’humeur, hyperphagie ou prise de poids, hypersomnie, sensation de membres lourds (paralysie de plomb), sensibilité au rejet. Hyperphagie boulimique : crises avec perte de contrôle sans compensation, à distinguer du grignotage sans perte de contrôle.",
    DSM, saisie=multiple("+Réactivité de l’humeur", "+Sensibilité au rejet", "+Hypersomnie", "Réveil précoce matinal", "Anorexie avec amaigrissement")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("am-b3-sig1", "071-05", "signes", "Anorexie : signes de purge", "multiple", 2,
    "Anorexie avec purges : signes associés ?",
    ["Érosions dentaires", "Hypertrophie parotidienne", "Hypokaliémie"],
    ["Vomissements", "Laxatifs"],
    "Purges",
    "La dénutrition de l’anorexie mentale entraîne des signes d’adaptation (bradycardie, hypotension, hypothermie, acrocyanose, lanugo, aménorrhée) ; hyperactivité physique ; vomissements provoqués : hypertrophie parotidienne, érosions dentaires, signe de Russell ; vomissements, abus de laxatifs ou de diurétiques entraînent une hypokaliémie.",
    HAS, saisie=multiple("+Érosions dentaires", "+Hypertrophie parotidienne", "+Hypokaliémie", "Tachycardie de repos", "Hyperthermie")))
C(Carte("am-b3-hb1", "071-29", "maladies", "Hyperphagie boulimique : absence de compensation", "unique", 2,
    "Crises de boulimie sans vomissements ni jeûne compensatoire : trouble ?",
    ["Hyperphagie boulimique"],
    ["Crises", "Contrôle"],
    "Diagnostic",
    "Hyperphagie boulimique : crises d’hyperphagie avec perte de contrôle, manger plus vite, jusqu’à une sensation de distension, sans faim, seul par honte, culpabilité, sans comportement compensatoire ; complications : obésité, diabète.",
    DSM, saisie=unique("+Hyperphagie boulimique", "Boulimie avec vomissements", "Anorexie mentale restrictive", "Mérycisme")))
C(Carte("am-b3-tca1", "071-01", "etiologies", "TCA : facteurs étiologiques", "multiple", 2,
    "Troubles des conduites alimentaires : facteurs étiologiques ?",
    ["Perfectionnisme", "Idéal de minceur", "Régime restrictif"],
    ["Comportement", "Alimentation"],
    "Facteurs",
    "Troubles des conduites alimentaires : comportement alimentaire perturbé durablement retentissant sur la santé ; leur origine est multifactorielle : génétique, facteurs psychologiques (perfectionnisme, faible estime de soi), familiaux, socioculturelle (idéal de minceur), et facteurs déclenchants (régime, puberté, événement de vie).",
    HAS, saisie=multiple("+Perfectionnisme", "+Idéal de minceur", "+Régime restrictif", "Hyperthyroïdie", "Carence martiale")))
C(Carte("am-b3-mery1", "071-34", "maladies", "Mérycisme : terrain", "unique", 2,
    "Mérycisme : terrain fréquemment associé ?",
    ["Déficience intellectuelle"],
    ["Régurgitation", "Rumination"],
    "Terrain",
    "Mérycisme : régurgitations répétées d’aliments remâchés puis ravalés ou recrachés pendant ≥ 1 mois, sans cause digestive ni organique ; fréquent en cas de déficience intellectuelle ; complications : dénutrition, troubles hydroélectrolytiques.",
    DSM, saisie=unique("+Déficience intellectuelle", "Diabète de type 1", "Grossesse", "Sujet âgé dément en institution")))
C(Carte("am-b3-pica1", "071-33", "complications", "Pica : complications", "multiple", 2,
    "Pica : complications possibles ?",
    ["Saturnisme", "Occlusion intestinale", "Parasitose"],
    ["Ingestion", "Enfant"],
    "Complications",
    "Pica : ingestion répétée de substances non nutritives (terre, craie, écailles de peinture) pendant ≥ 1 mois, inappropriées au niveau de développement et non intégrées à une pratique culturelle ; souvent associée à une déficience intellectuelle ou une carence martiale ; risque d’intoxication au plomb, d’occlusion, de parasitoses.",
    DSM, saisie=multiple("+Saturnisme", "+Occlusion intestinale", "+Parasitose", "Hypercalcémie", "Diabète")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("am-c3-boul1", "071-21", "biologie", "Boulimie : bilan", "multiple", 2,
    "Boulimie avec vomissements : examens paracliniques ?",
    ["Ionogramme sanguin", "ECG", "Fonction rénale"],
    ["Boulimie", "Bilan"],
    "Bilan",
    "Boulimie : bilan clinique (poids, IMC, PA, examen dentaire, hypertrophie parotidienne, signe de Russell) et paraclinique : ionogramme (hypokaliémie, alcalose métabolique), fonction rénale, ECG (troubles du rythme), phosphorémie.",
    HAS, saisie=multiple("+Ionogramme sanguin", "+ECG", "+Fonction rénale", "Scanner cérébral", "Électroencéphalogramme")))
C(Carte("am-c3-bcom1", "071-19", "maladies", "Boulimie : comorbidités", "multiple", 2,
    "Boulimie : comorbidités fréquentes ?",
    ["Trouble de l’usage de l’alcool", "Personnalité borderline", "Automutilations"],
    ["Boulimie", "Comorbidité"],
    "Associés",
    "Boulimie : comorbidités fréquentes : dépression, troubles anxieux, trouble de l’usage de l’alcool et autres addictions, troubles de la personnalité (borderline), automutilations ; risque suicidaire à évaluer.",
    DSM, saisie=multiple("+Trouble de l’usage de l’alcool", "+Personnalité borderline", "+Automutilations", "Démence précoce", "Schizophrénie")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("am-d3-bup1", "071-25", "medicaments", "Boulimie : bupropion", "unique", 3,
    "Boulimie : pourquoi le bupropion est-il contre-indiqué ?",
    ["Risque de crises convulsives"],
    ["Boulimie", "Antidépresseur"],
    "Raison",
    "Boulimie : fluoxétine à forte dose (60 mg) possible en association à la psychothérapie (TCC) ; le bupropion abaisse le seuil épileptogène : crises convulsives favorisées par les troubles ioniques, d’où sa contre-indication.",
    HAS, saisie=unique("+Risque de crises convulsives", "Allongement du QT", "Prise de poids majeure", "Hypoglycémies sévères à distance des crises alimentaires")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("am-e3-evo1", "071-08", "sante-publique", "Anorexie mentale : pronostic", "truefalse", 2,
    "Anorexie mentale : pronostic à long terme, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Anorexie", "Pronostic"],
    "Évolution",
    "Évolution de l’anorexie mentale : guérison d’environ la moitié des patientes à long terme, amélioration partielle d’environ 30 %, forme chronique ≈ 20 % ; mortalité ≈ 5 % à 10 ans (complications somatiques et suicide), la plus élevée des troubles psychiatriques ; facteurs de mauvais pronostic : durée d’évolution, IMC très bas, vomissements, comorbidités.",
    HAS, saisie=vrai_faux("V Guérison d’environ la moitié | Guérison chez 95 %", "V Forme chronique ≈ 20 % | Forme chronique ≈ 80 %", "F Mortalité nulle | Mortalité la plus élevée des troubles psychiatriques")))
C(Carte("am-e3-hosp1", "071-11", "seuils", "Anorexie mentale : hospitalisation", "match", 3,
    "Critère somatique d’hospitalisation d’une anorexie et seuil adulte : appariez.",
    ["Appariement"],
    ["Anorexie", "Hospitalisation"],
    "Seuils",
    "Critères somatiques d’hospitalisation d’une anorexie mentale chez l’adulte (HAS) : IMC < 14 kg/m², perte de poids rapide (> 2 kg par semaine), bradycardie < 40/min, PAS < 80 mmHg, hypokaliémie < 3 mmol/L, hypophosphorémie < 0,5 mmol/L, température < 35,5 °C, troubles de conscience ; critères psychiatriques : risque suicidaire, échec ambulatoire.",
    HAS, saisie=appariement(("IMC", "< 14 kg/m²"), ("Fréquence cardiaque", "< 40/min"), ("PAS", "< 80 mmHg"), ("Kaliémie", "< 3 mmol/L"))))

# --- couverture 2026-12 (vague 38) ---
C(Carte("am-f3-bou1", "071-22", "prises-en-charge", "Boulimie : surveillance", "multiple", 2,
    "Boulimie avec vomissements : complications à surveiller ?",
    ["Hypokaliémie", "Érosions dentaires", "Alcalose métabolique"],
    ["Alimentation", "Vomissements"],
    "Surveillance",
    "Prise en charge de la boulimie : TCC (première intention), régularisation des repas, prise en charge des comorbidités (dépression, addictions, troubles de la personnalité), fluoxétine possible chez l’adulte ; surveillance somatique : hypokaliémie (vomissements, laxatifs, diurétiques : risque d’arythmie), alcalose métabolique, érosions dentaires (suivi dentaire), œsophagite.",
    HAS, saisie=multiple("+Hypokaliémie", "+Érosions dentaires", "+Alcalose métabolique", "Hypercalcémie", "Hyperkaliémie")))
C(Carte("am-f3-bou2", "071-17", "signes", "Boulimie : hypertrophie salivaire", "unique", 2,
    "Vomissements provoqués répétés : glande salivaire hypertrophiée ?",
    ["Parotide"],
    ["Alimentation", "Visage"],
    "Glande",
    "Éléments cliniques associés à la boulimie : poids souvent normal, hypertrophie bilatérale des parotides, érosion de l’émail dentaire, signe de Russell (callosités du dos de la main), œsophagite, troubles du cycle ; comorbidités : dépression, anxiété, addictions, automutilations, troubles de la personnalité borderline.",
    DSM, saisie=unique("+Parotide", "Glande lacrymale", "Glande sublinguale isolée", "Thyroïde")))
C(Carte("am-f3-bou3", "071-16", "methodologie", "Boulimie : sévérité DSM-5", "unique", 3,
    "Boulimie (DSM-5) : critère de gradation de la sévérité ?",
    ["Fréquence des compensations"],
    ["Alimentation", "Classification"],
    "Sévérité",
    "Boulimie (DSM-5) : crises récurrentes avec perte de contrôle, comportements compensatoires inappropriés (vomissements, laxatifs, jeûne, exercice excessif), au moins 1 fois par semaine pendant 3 mois, estime de soi influencée par le poids, hors épisode d’anorexie ; sévérité selon la fréquence hebdomadaire des comportements compensatoires (légère 1-3, moyenne 4-7, grave 8-13, extrême ≥ 14).",
    DSM, saisie=unique("+Fréquence des compensations", "Indice de masse corporelle", "Durée d’évolution", "Kaliémie la plus basse observée")))
C(Carte("am-f3-hb1", "071-28", "maladies", "Hyperphagie boulimique : crise", "multiple", 2,
    "Hyperphagie boulimique : caractéristiques des crises ?",
    ["Manger seul par gêne", "Manger sans faim", "Culpabilité après la crise"],
    ["Alimentation", "Comportement"],
    "Repères",
    "Hyperphagie boulimique (DSM-5) : crises de boulimie récurrentes (≥ 1 fois par semaine pendant 3 mois) avec au moins 3 éléments : manger plus vite que la normale, jusqu’à une sensation de distension, en grande quantité sans faim, seul par gêne, avec dégoût de soi, culpabilité ; détresse marquée ; absence de comportements compensatoires réguliers.",
    HASB, saisie=multiple("+Manger seul par gêne", "+Manger sans faim", "+Culpabilité après la crise", "Vomissements provoqués réguliers", "Restriction alimentaire stricte entre les crises")))
C(Carte("am-f3-hb2", "071-31", "maladies", "Hyperphagie boulimique : comorbidités psychiatriques", "multiple", 2,
    "Hyperphagie boulimique : comorbidités psychiatriques fréquentes ?",
    ["Dépression", "Troubles anxieux", "TDAH"],
    ["Alimentation", "Psychiatrie"],
    "Comorbidités",
    "Hyperphagie boulimique : trouble des conduites alimentaires le plus fréquent ; comorbidités psychiatriques : dépression, troubles anxieux, TDAH, addictions, troubles bipolaires ; somatiques : obésité et ses complications (diabète, HTA, SAOS, dyslipidémie), douleurs chroniques.",
    HAS, saisie=multiple("+Dépression", "+Troubles anxieux", "+TDAH", "Schizophrénie dans la majorité des cas", "Démence")))
C(Carte("am-f3-dd1", "071-06", "maladies", "Anorexie : différentiels endocriniens", "match", 2,
    "Indice et diagnostic différentiel de l’anorexie mentale : appariez.",
    ["Appariement"],
    ["Adolescence", "Poids"],
    "Différentiels",
    "Diagnostics différentiels de l’anorexie mentale : somatiques (MICI : diarrhée, douleurs ; maladie cœliaque ; hyperthyroïdie : appétit conservé, tachycardie ; diabète de type 1 : polyurie ; insuffisance surrénale : mélanodermie ; tumeur cérébrale : céphalées, troubles visuels ; cancer), psychiatriques (dépression, schizophrénie, TOC, phobie de la déglutition).",
    AESP, saisie=appariement(("Polyurie et polydipsie", "Diabète de type 1"), ("Mélanodermie et hypotension", "Insuffisance surrénale"), ("Céphalées et hémianopsie", "Tumeur cérébrale"), ("Appétit conservé et tremblement", "Hyperthyroïdie"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("am-g3-mer1", "071-34", "signes", "Mérycisme : différentiel", "truefalse", 3,
    "Mérycisme : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Alimentation", "Régurgitation"],
    "Distinction",
    "Mérycisme (rumination) : régurgitations répétées, sans effort ni nausée, d’aliments récemment ingérés, remâchés puis ravalés ou recrachés, depuis au moins 1 mois ; non expliqué par une cause digestive (RGO, sténose) ni un autre TCA ; complications : dénutrition, troubles hydroélectrolytiques ; terrain : nourrisson, déficience intellectuelle.",
    DSM, saisie=vrai_faux("V Régurgitations sans effort ni nausée | Vomissements avec effort et nausée", "V Peut entraîner une dénutrition | Sans retentissement nutritionnel", "F Expliqué par un reflux gastro-œsophagien | Non expliqué par un reflux")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("am-h3-hb4", "071-29", "maladies", "Hyperphagie boulimique : critères", "multiple", 2,
    "Hyperphagie boulimique : caractéristiques des crises ?",
    ["Perte de contrôle", "Jusqu’à une sensation de distension", "Sans comportement compensatoire"],
    ["Alimentation", "Crises"],
    "Critères",
    "Hyperphagie boulimique : crises d’hyperphagie avec perte de contrôle, manger plus vite que la normale, jusqu’à une sensation de distension, sans faim, seul par gêne, avec culpabilité, sans comportement compensatoire (≠ boulimie) ; complications : obésité, diabète, arthrose.",
    DSM, saisie=multiple("+Perte de contrôle", "+Jusqu’à une sensation de distension", "+Sans comportement compensatoire", "Vomissements provoqués réguliers", "Jeûne compensatoire systématique")))
C(Carte("am-h3-cli1", "071-05", "complications", "Anorexie : purges", "multiple", 2,
    "Anorexie mentale avec purges : complications ?",
    ["Hypokaliémie", "Érosions dentaires", "Hypertrophie parotidienne"],
    ["Poids", "Purges"],
    "Purges",
    "Anorexie mentale : la dénutrition entraîne des signes d’adaptation (bradycardie, hypotension, hypothermie, peau sèche, lanugo, acrocyanose, aménorrhée), hyperactivité physique ; vomissements, abus de laxatifs ou de diurétiques entraînent une hypokaliémie à risque de troubles du rythme, érosions dentaires, hypertrophie parotidienne.",
    HAS, saisie=multiple("+Hypokaliémie", "+Érosions dentaires", "+Hypertrophie parotidienne", "Hyperthermie", "Polyglobulie")))
C(Carte("am-h3-hb1", "071-30", "maladies", "Hyperphagie boulimique : diagnostics différentiels", "match", 3,
    "Associer chaque trouble à sa caractéristique distinctive",
    ["Appariement"],
    ["Alimentation", "Crise"],
    "Différentiel",
    "Hyperphagie boulimique : crises avec perte de contrôle sans compensation ; boulimie : comportements compensatoires (vomissements, laxatifs) ; grignotage : sans perte de contrôle ; épisode dépressif atypique : réactivité de l’humeur, hyperphagie, sensation de membres lourds (paralysie de plomb) ; corticoïdes.",
    DSM, saisie=appariement(("Hyperphagie boulimique", "Crises sans compensation"), ("Boulimie", "Comportements compensatoires"), ("Grignotage", "Sans perte de contrôle"), ("Dépression atypique", "Paralysie de plomb"))))
C(Carte("am-h3-ass1", "071-07", "maladies", "Anorexie mentale : comorbidités", "multiple", 2,
    "Anorexie mentale : diagnostics associés à rechercher ?",
    ["Épisode dépressif", "Trouble obsessionnel compulsif", "Risque suicidaire"],
    ["Alimentation", "Psychiatrie"],
    "Comorbidités",
    "Anorexie mentale : comorbidités à rechercher systématiquement : dépression, troubles anxieux, TOC, troubles de la personnalité, addictions ; le risque suicidaire doit être évalué à chaque consultation ; mortalité liée aux complications somatiques et au suicide.",
    HAS, saisie=multiple("+Épisode dépressif", "+Trouble obsessionnel compulsif", "+Risque suicidaire", "Trouble du spectre de l’autisme sévère d’emblée", "Démence")))
C(Carte("am-h3-ass2", "071-19", "maladies", "Boulimie : comorbidités", "multiple", 2,
    "Boulimie : diagnostics associés à rechercher ?",
    ["Usage de cannabis", "Trouble anxieux", "Personnalité borderline"],
    ["Alimentation", "Addiction"],
    "Comorbidités",
    "Boulimie : comorbidités fréquentes : dépression, troubles anxieux, trouble de personnalité borderline, addictions (alcool, cannabis), risque suicidaire.",
    HAS, saisie=multiple("+Usage de cannabis", "+Trouble anxieux", "+Personnalité borderline", "Démence frontotemporale", "Maladie d’Alzheimer")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("am-i3-tca1", "071-01", "maladies", "TCA : étiopathogénie", "truefalse", 2,
    "Troubles des conduites alimentaires : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Alimentation", "Psychiatrie"],
    "Origine",
    "Les TCA sont des perturbations durables du comportement alimentaire avec préoccupations excessives pour le poids, retentissant sur la santé ; leur origine est multifactorielle : facteurs biologiques (génétiques), psychologiques, familiaux, socioculturels, et facteurs déclenchants (régime, événement de vie).",
    HAS, saisie=vrai_faux("V Origine multifactorielle | Origine purement familiale", "V Préoccupations excessives pour le poids | Absence de préoccupation pour le poids", "F Perturbation transitoire de quelques jours | Perturbation durable")))
C(Carte("am-i3-pica1", "071-33", "maladies", "Pica : définition", "multiple", 2,
    "Pica : éléments de définition et de prise en charge ?",
    ["Durée d’au moins 1 mois", "Rechercher une carence martiale", "Risque d’intoxication au plomb"],
    ["Alimentation", "Enfant"],
    "Pica",
    "Pica : ingestions répétées pendant au moins 1 mois de substances non nutritives, inappropriées au niveau de développement et non intégrées à une pratique culturelle ; souvent associée à une déficience intellectuelle ou à la grossesse ; risques : intoxication au plomb (écailles de peinture), occlusion ; rechercher une carence martiale.",
    DSM, saisie=multiple("+Durée d’au moins 1 mois", "+Rechercher une carence martiale", "+Risque d’intoxication au plomb", "Ingestion unique accidentelle", "Goût pour les aliments épicés")))
C(Carte("am-ov2-psy1", "071-12", "prises-en-charge", "Thérapie familiale : indication de référence", "unique", 3,
    "Thérapie familiale : indication de référence parmi les troubles des conduites alimentaires ?",
    ["Anorexie mentale de l’adolescent"],
    ["Parents", "Psychothérapie"],
    "Indication",
    "La thérapie familiale est la psychothérapie la plus validée de l’anorexie mentale de l’adolescent ; chez l’adulte, on privilégie des psychothérapies individuelles spécifiques (TCC, MANTRA, thérapies psychodynamiques), en impliquant l’entourage ; la boulimie et l’hyperphagie boulimique relèvent d’abord de la TCC.",
    HAS, saisie=unique("+Anorexie mentale de l’adolescent", "Boulimie de l’adulte", "Hyperphagie boulimique de l’adulte", "Anorexie mentale de l’adulte")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("am-j3-bou1", "071-23", "prises-en-charge", "Boulimie : hospitalisation", "multiple", 2,
    "Crises boulimiques avec purges : quand hospitaliser ?",
    ["Hypokaliémie sévère", "Risque suicidaire", "Addiction sévère associée"],
    ["Alimentation", "Vomissements"],
    "Hospitalisation",
    "Hospitaliser si complications somatiques (hypokaliémie sévère, troubles du rythme, déshydratation), risque suicidaire, addiction sévère associée, échec des soins ambulatoires, crises incontrôlables.",
    HAS, saisie=multiple("+Hypokaliémie sévère", "+Risque suicidaire", "+Addiction sévère associée", "Indice de masse corporelle normal", "Prise de poids modérée")))
C(Carte("am-j3-boupharm1", "071-25", "medicaments", "Boulimie : pharmacothérapie", "truefalse", 2,
    "Boulimie : traitement médicamenteux, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Alimentation", "Antidépresseur"],
    "Pharmacothérapie",
    "Pharmacothérapie possible en association à la psychothérapie : fluoxétine à forte dose (60 mg) ; le bupropion est contre-indiqué car il abaisse le seuil épileptogène, avec des crises convulsives favorisées par les troubles ioniques.",
    HAS, saisie=vrai_faux("V Fluoxétine à forte dose | Fluoxétine à faible dose seulement", "V En association à la psychothérapie | En remplacement de la psychothérapie", "F Bupropion recommandé | Bupropion contre-indiqué")))
C(Carte("am-j3-bil1", "071-09", "biologie", "Anorexie mentale : bilan", "multiple", 2,
    "Anorexie mentale : éléments du bilan ?",
    ["Kaliémie", "ECG", "Ostéodensitométrie si aménorrhée prolongée"],
    ["Poids", "Adolescente"],
    "Bilan",
    "Bilan clinique : poids, IMC, fréquence cardiaque (bradycardie), PA, température ; paraclinique : ionogramme (hypokaliémie si purges), magnésémie, phosphorémie, glycémie, bilan hépatique, NFS, ECG ; ostéodensitométrie si aménorrhée > 6 mois (risque d’ostéopénie).",
    HAS, saisie=multiple("+Kaliémie", "+ECG", "+Ostéodensitométrie si aménorrhée prolongée", "Coloscopie", "Scanner cérébral systématique")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("am-l3-bou1", "071-17", "signes", "Boulimie : clinique associée", "multiple", 2,
    "Boulimie : éléments cliniques associés ?",
    ["Hypertrophie parotidienne", "Érosions de l’émail dentaire", "Alcalose hypokaliémique"],
    ["Crise", "Vomir"],
    "Boulimie",
    "Boulimie : crises cachées de consommation alimentaire avec perte de contrôle, suivies de comportements compensatoires (vomissements provoqués, laxatifs, diurétiques, hyperactivité), poids souvent normal ce qui rend le trouble discret ; signes : hypertrophie parotidienne, érosions de l’émail dentaire, signe de Russell, alcalose hypokaliémique, troubles du cycle ; comorbidités : dépression, addictions, troubles de la personnalité borderline.",
    HAS, saisie=multiple("+Hypertrophie parotidienne", "+Érosions de l’émail dentaire", "+Alcalose hypokaliémique", "IMC < 15 kg/m²", "Lanugo constant")))
C(Carte("am-l3-bpc1", "071-22", "prises-en-charge", "Boulimie : prise en charge", "truefalse", 2,
    "Prise en charge de la boulimie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Crise", "Thérapie"],
    "Prise en charge",
    "Boulimie de l’adulte : TCC en première intention (régularisation de l’alimentation qui réduit les crises en cassant le cycle restriction-crise), antidépresseur ISRS (fluoxétine) en complément ; suivi somatique : kaliémie, dents ; prise en charge des comorbidités (dépression, addictions, troubles de la personnalité) ; hospitalisation si complications ou risque suicidaire.",
    HAS, saisie=vrai_faux("V TCC en première intention | Psychanalyse en première intention", "V Fluoxétine possible | Neuroleptique de première intention", "F Restriction alimentaire stricte | Régularisation de l’alimentation")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("am-m3-sev1", "071-16", "scores", "Boulimie : sévérité", "match", 2,
    "Associer chaque sévérité de boulimie au nombre de comportements compensatoires",
    ["Appariement"],
    ["Crise", "Sévérité"],
    "Sévérité",
    "Boulimie (DSM-5) : crises et comportements compensatoires (vomissements, usage de laxatifs, jeûne, exercice excessif) au moins 1 fois par semaine pendant 3 mois ; sévérité selon le nombre de comportements compensatoires par semaine : légère 1-3, moyenne 4-7, grave 8-13, extrême ≥ 14 ; poids souvent normal ce qui rend le trouble discret ; érosion de l’émail dentaire liée aux vomissements provoqués.",
    DSM, saisie=appariement(("Légère", "1-3 par semaine"), ("Moyenne", "4-7 par semaine"), ("Grave", "8-13 par semaine"), ("Extrême", "≥ 14 par semaine"))))
C(Carte("am-m3-hb1", "071-32", "prises-en-charge", "Hyperphagie boulimique : prise en charge", "truefalse", 2,
    "Prise en charge de l’hyperphagie boulimique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Crise", "Poids"],
    "Hyperphagie",
    "Hyperphagie boulimique : objectif prioritaire de réduction des crises avant la perte de poids ; TCC en première intention, régularisation des repas ; un régime hypocalorique strict entretient les crises ; prise en charge des comorbidités (obésité, dépression, anxiété) ; antidépresseurs possibles.",
    HAS, saisie=vrai_faux("V Réduire les crises avant la perte de poids | Perte de poids avant les crises", "V TCC en première intention | Chirurgie bariatrique en première intention", "F Régime hypocalorique strict | Repas réguliers")))
C(Carte("am-m3-hbd1", "071-28", "maladies", "Hyperphagie boulimique : diagnostic", "truefalse", 2,
    "Diagnostic de l’hyperphagie boulimique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Crise", "Alimentation"],
    "Hyperphagie",
    "L’hyperphagie boulimique est le trouble du comportement alimentaire le plus fréquent en population générale : crises de boulimie au moins une fois par semaine depuis 3 mois, sans comportement compensatoire, en dehors de l’anorexie mentale ; au moins 3 caractéristiques : manger plus vite que la normale, jusqu’à une sensation de distension ou d’inconfort, en grande quantité sans faim, seul par gêne, avec dégoût ou culpabilité après.",
    DSM, saisie=vrai_faux("V TCA le plus fréquent | TCA le plus rare", "V Sans comportement compensatoire | Avec vomissements provoqués", "F Manger lentement en petite quantité | Manger plus vite que la normale")))
C(Carte("am-m3-hba1", "071-31", "complications", "Hyperphagie boulimique : associations", "multiple", 2,
    "Hyperphagie boulimique : diagnostics associés ?",
    ["Diabète de type 2", "Syndrome d’apnées du sommeil", "Dépression"],
    ["Crise", "Poids"],
    "Comorbidités",
    "Hyperphagie boulimique (TCA le plus fréquent en population générale) : comorbidités somatiques (obésité et ses complications : diabète de type 2, HTA, dyslipidémie, syndrome d’apnées du sommeil, douleurs chroniques) et psychiatriques (dépression, anxiété, addictions, trouble déficitaire de l’attention).",
    HAS, saisie=multiple("+Diabète de type 2", "+Syndrome d’apnées du sommeil", "+Dépression", "Hypokaliémie par vomissements", "Lanugo")))
C(Carte("am-m3-dd1", "071-06", "maladies", "Anorexie mentale : différentiels", "match", 2,
    "Associer chaque diagnostic différentiel de l’anorexie mentale à son trait",
    ["Appariement"],
    ["Poids", "Alimentation"],
    "Différentiels",
    "Avant de retenir une anorexie mentale, éliminer une cause organique (MICI, maladie cœliaque, hyperthyroïdie, diabète, tumeur cérébrale) ; différentiels psychiatriques : dépression (perte d’appétit sans peur de grossir), phobie alimentaire (peur d’avaler, de s’étouffer), délire d’empoisonnement (psychose), trouble obsessionnel compulsif, ARFID.",
    HAS, saisie=appariement(("Dépression", "Perte d’appétit sans peur de grossir"), ("Phobie alimentaire", "Peur d’avaler"), ("Psychose", "Délire d’empoisonnement"), ("Cause organique", "MICI"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("am-n3-cli1", "071-05", "signes", "Anorexie mentale : signes d’adaptation", "multiple", 2,
    "Anorexie mentale : signes cliniques associés à la dénutrition ?",
    ["Bradycardie", "Lanugo", "Acrocyanose", "Hyperactivité physique"],
    ["Dénutrition", "Adolescente"],
    "Clinique",
    "La dénutrition de l’anorexie mentale entraîne des signes d’adaptation : bradycardie, hypotension, hypothermie, acrocyanose, peau sèche, lanugo, chute des cheveux, aménorrhée, constipation ; hyperactivité physique fréquente ; les vomissements provoqués et la prise de laxatifs ou de diurétiques entraînent une hypokaliémie à risque de troubles du rythme ; hypertrophie parotidienne si vomissements.",
    HAS, saisie=multiple("+Bradycardie", "+Lanugo", "+Acrocyanose", "+Hyperactivité physique", "Hyperthermie", "Tachycardie au repos")))
C(Carte("am-n3-com1", "071-07", "complications", "Anorexie mentale : comorbidités", "multiple", 2,
    "Anorexie mentale : troubles associés à dépister ?",
    ["Épisode dépressif", "Trouble obsessionnel compulsif", "Risque suicidaire", "Troubles anxieux"],
    ["Psychiatrie", "Comorbidités"],
    "Comorbidités",
    "Comorbidités à rechercher systématiquement dans l’anorexie mentale : troubles dépressifs, troubles anxieux, TOC, usage de substances, troubles de la personnalité ; le risque suicidaire doit être évalué à chaque consultation ; la mortalité est liée aux complications somatiques et au suicide (parmi les plus élevées en psychiatrie).",
    HAS, saisie=multiple("+Épisode dépressif", "+Trouble obsessionnel compulsif", "+Risque suicidaire", "+Troubles anxieux", "Schizophrénie fréquente", "Trouble bipolaire de type I systématique")))
C(Carte("am-n3-mer1", "071-34", "maladies", "Mérycisme", "unique", 2,
    "Mérycisme : de quoi s’agit-il ?",
    ["Régurgitations répétées d’aliments remâchés"],
    ["Alimentation", "Enfant"],
    "Définition",
    "Mérycisme (rumination) : régurgitations répétées d’aliments récemment ingérés, remâchés, ravalés ou recrachés pendant ≥ 1 mois, sans cause digestive ni organique et hors autre trouble alimentaire ; fréquent en cas de déficience intellectuelle ; risque de dénutrition et de troubles hydroélectrolytiques.",
    DSM, saisie=unique("+Régurgitations répétées d’aliments remâchés", "Ingestion de substances non nutritives", "Restriction alimentaire avec peur de grossir", "Crises de boulimie suivies de vomissements")))
C(Carte("am-n3-hyp1", "071-29", "signes", "Hyperphagie boulimique", "multiple", 2,
    "Hyperphagie boulimique : caractéristiques des crises et complications ?",
    ["Manger plus vite que la normale", "Culpabilité après la crise", "Diabète de type 2"],
    ["Crises", "Poids"],
    "Clinique",
    "Hyperphagie boulimique : crises récurrentes avec perte de contrôle, sans comportements compensatoires réguliers ; associées à manger plus vite que la normale, jusqu’à une sensation de distension, sans faim, seul par gêne, avec culpabilité ; complications liées à l’obésité : diabète de type 2, HTA, dyslipidémie, SAOS, arthrose.",
    DSM, saisie=multiple("+Manger plus vite que la normale", "+Culpabilité après la crise", "+Diabète de type 2", "Vomissements provoqués réguliers", "Indice de masse corporelle bas")))
C(Carte("am-ov2-psy2", "071-12", "prises-en-charge", "Anorexie : préalable à la psychothérapie", "unique", 3,
    "Anorexie mentale, IMC à 13 : préalable au travail psychothérapeutique ?",
    ["Renutrition"],
    ["Poids", "Cognition"],
    "Préalable",
    "La dénutrition sévère altère les capacités cognitives et émotionnelles : la renutrition (hospitalière si IMC < 14) est un préalable au travail psychothérapeutique ; ensuite, thérapie familiale chez l’adolescent, psychothérapies spécifiques chez l’adulte, avec un suivi pluridisciplinaire somatique, nutritionnel et psychiatrique au long cours.",
    HAS, saisie=unique("+Renutrition", "Thérapie familiale", "Antidépresseur ISRS", "Hypnose")))
C(Carte("am-n3-bil1", "071-09", "biologie", "Anorexie mentale : bilan", "multiple", 2,
    "Anorexie mentale : éléments du bilan clinique et paraclinique ?",
    ["Kaliémie", "Phosphorémie", "ECG", "Ostéodensitométrie si aménorrhée prolongée"],
    ["Dénutrition", "Bilan"],
    "Bilan",
    "Bilan clinique : poids, IMC, courbe de croissance, fréquence cardiaque, pression artérielle couchée-debout, température ; paraclinique : ionogramme (hypokaliémie si purges, hyponatrémie), phosphorémie, glycémie, bilan hépatique, NFS, ECG (bradycardie, QT long), ostéodensitométrie si aménorrhée prolongée (risque d’ostéopénie).",
    HAS, saisie=multiple("+Kaliémie", "+Phosphorémie", "+ECG", "+Ostéodensitométrie si aménorrhée prolongée", "IRM cérébrale d’emblée", "Ponction lombaire")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("am-o3-boul1", "071-17", "signes", "Boulimie : clinique", "multiple", 2,
    "Boulimie : signes cliniques retrouvés autour des crises ?",
    ["Hypertrophie parotidienne", "Érosions dentaires", "Poids souvent normal", "Callosités du dos de la main"],
    ["Crises", "Vomissements"],
    "Boulimie",
    "Boulimie : crises cachées de consommation alimentaire avec perte de contrôle, suivies de comportements compensatoires inappropriés (vomissements provoqués, laxatifs, diurétiques, jeûne, hyperactivité), au moins une fois par semaine pendant 3 mois ; poids souvent normal ce qui rend le trouble discret ; signe de Russell, hypertrophie parotidienne, érosions dentaires, hypokaliémie, troubles du cycle ; comorbidités : dépression, addictions, troubles de la personnalité borderline.",
    DSM, saisie=multiple("+Hypertrophie parotidienne", "+Érosions dentaires", "+Poids souvent normal", "+Callosités du dos de la main", "Lanugo", "Amaigrissement massif constant")))
C(Carte("am-o3-bpec1", "071-22", "prises-en-charge", "Boulimie : prise en charge", "truefalse", 2,
    "Boulimie de l’adulte : prise en charge, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Boulimie", "Psychothérapie"],
    "Prise en charge",
    "Prise en charge de la boulimie : ambulatoire, TCC spécifique en première intention, régularisation de l’alimentation qui réduit les crises en cassant le cycle restriction-crise, ISRS (fluoxétine à forte dose) en complément ; le suivi somatique de la boulimie comprend la kaliémie (risque d’arythmie si vomissements), l’état dentaire ; prise en charge des comorbidités (dépression, addictions, troubles de la personnalité) ; hospitalisation si complications.",
    HAS, saisie=vrai_faux("V TCC en première intention | Hospitalisation en première intention", "V Fluoxétine possible | Fluoxétine contre-indiquée", "F Restriction alimentaire conseillée | Repas réguliers conseillés")))
C(Carte("am-o3-hpec1", "071-32", "prises-en-charge", "Hyperphagie boulimique : prise en charge", "multiple", 2,
    "Hyperphagie boulimique : grands principes de prise en charge ?",
    ["TCC spécifique", "Repas réguliers", "Traitement des comorbidités psychiatriques", "Dépistage du diabète"],
    ["Crises", "Obésité"],
    "Prise en charge",
    "Hyperphagie boulimique : TCC spécifique en première intention, régularisation des repas, prise en charge des comorbidités psychiatriques (dépression, anxiété), antidépresseurs possibles, dépister les complications de l’obésité (diabète, HTA, SAOS) ; la perte de poids n’est pas l’objectif premier ; chirurgie bariatrique seulement après stabilisation du trouble.",
    HAS, saisie=multiple("+TCC spécifique", "+Repas réguliers", "+Traitement des comorbidités psychiatriques", "+Dépistage du diabète", "Régime hypocalorique strict d’emblée", "Coupe-faim amphétaminique")))
C(Carte("am-o3-mort1", "071-07", "complications", "Anorexie mentale : mortalité", "truefalse", 2,
    "Anorexie mentale : risque vital, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Mortalité", "Psychiatrie"],
    "Pronostic",
    "Le taux de mortalité de l’anorexie mentale est parmi les plus élevés en psychiatrie : mortalité liée aux complications somatiques (troubles du rythme, hypokaliémie, infections, syndrome de renutrition) et au suicide ; le risque suicidaire doit être évalué à chaque consultation ; comorbidités dépressives et anxieuses fréquentes.",
    HAS, saisie=vrai_faux("V Mortalité parmi les plus élevées en psychiatrie | Mortalité nulle", "V Suicide parmi les causes de décès | Suicide exceptionnel", "F Risque suicidaire évalué une fois | Risque suicidaire évalué à chaque consultation")))
C(Carte("am-o3-hdx1", "071-31", "maladies", "Hyperphagie boulimique : diagnostics associés", "truefalse", 2,
    "Hyperphagie boulimique : épidémiologie et comorbidités, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Crises", "Comorbidités"],
    "Associés",
    "L’hyperphagie boulimique est le trouble des conduites alimentaires le plus fréquent en population générale ; comorbidités : obésité et ses complications (diabète de type 2, dyslipidémie, HTA, SAOS), dépression, troubles anxieux, trouble déficitaire de l’attention, addictions, douleurs chroniques.",
    DSM, saisie=vrai_faux("V TCA le plus fréquent | TCA le plus rare", "V TDAH associé possible | TDAH exclu", "F Pas de lien avec l’obésité | Lien fréquent avec l’obésité")))
C(Carte("am-o3-bdia1", "071-16", "signes", "Boulimie : démarche diagnostique", "multiple", 2,
    "Boulimie : éléments de la démarche diagnostique ?",
    ["Recherche de vomissements provoqués", "Recherche de laxatifs", "Examen dentaire", "Kaliémie"],
    ["Digestif", "Crises"],
    "Diagnostic",
    "Démarche : rechercher activement les crises et les comportements compensatoires (vomissements provoqués, usage de laxatifs ou de diurétiques, jeûne, exercice excessif), survenant hors épisode d’anorexie mentale ; poids souvent normal ce qui rend le trouble discret ; examen : érosion de l’émail dentaire liées aux vomissements provoqués, signe de Russell, parotides ; bilan des complications : kaliémie, ECG.",
    DSM, saisie=multiple("+Recherche de vomissements provoqués", "+Recherche de laxatifs", "+Examen dentaire", "+Kaliémie", "IRM hypophysaire systématique", "Scanner abdominal systématique")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("am-p3-mer1", "071-34", "seuils", "Mérycisme : durée", "unique", 2,
    "Mérycisme : durée minimale des régurgitations pour retenir le diagnostic ?",
    ["1 mois"],
    ["Alimentation", "Critères"],
    "Durée",
    "Mérycisme : régurgitations répétées d’aliments récemment ingérés, remâchés, ravalés ou recrachés pendant au moins 1 mois, sans cause digestive ni organique, hors autre trouble alimentaire ; fréquent chez le nourrisson et en cas de déficience intellectuelle ; expose à la dénutrition et aux troubles hydroélectrolytiques.",
    DSM, saisie=unique("+1 mois", "1 semaine", "3 mois", "6 mois")))
C(Carte("am-p3-psy1", "071-12", "prises-en-charge", "Anorexie mentale : psychothérapie de l’adulte", "truefalse", 2,
    "Anorexie mentale de l’adulte : organisation du suivi psychothérapeutique, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Alimentation", "Soins"],
    "Psychothérapie",
    "Anorexie mentale : prise en charge pluridisciplinaire au long cours associant suivi somatique, nutritionnel et psychiatrique ; chez l’adolescent, thérapie familiale en priorité ; chez l’adulte, psychothérapies spécifiques (TCC, psychodynamique, thérapies centrées sur le TCA) ; prise en charge ambulatoire possible en l’absence de critère d’hospitalisation.",
    HAS, saisie=vrai_faux("V Suivi pluridisciplinaire au long cours | Suivi psychiatrique seul et bref", "V Psychothérapies spécifiques chez l’adulte | Aucune psychothérapie validée chez l’adulte", "F Hospitalisation d’emblée pour tous | Ambulatoire possible sans critère de gravité")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("am-q3-bfr1", "071-17", "seuils", "Boulimie : fréquence des crises", "unique", 2,
    "Boulimie : fréquence et durée minimales des crises selon le DSM-5 ?",
    ["1/semaine pendant 3 mois"],
    ["Alimentation", "Critères"],
    "Seuils",
    "Boulimie : crises de consommation alimentaire avec perte de contrôle, souvent cachées, suivies de comportements compensatoires inappropriés (vomissements provoqués, laxatifs, jeûne, exercice), au moins une fois par semaine pendant 3 mois ; poids habituellement normal ; comorbidités : dépression, addictions, troubles de la personnalité borderline.",
    DSM, saisie=unique("+1/semaine pendant 3 mois", "1/mois pendant 6 mois", "1/jour pendant 1 mois", "2/semaine pendant 12 mois")))
C(Carte("am-q3-hcp1", "071-31", "maladies", "Hyperphagie boulimique vs boulimie", "unique", 2,
    "Hyperphagie boulimique : ce qui la distingue de la boulimie ?",
    ["Pas de compensation"],
    ["Alimentation", "Crises"],
    "Différence",
    "Hyperphagie boulimique : crises de consommation alimentaire avec perte de contrôle, au moins une fois par semaine pendant 3 mois, sans comportements compensatoires (contrairement à la boulimie) ; TCA le plus fréquent en population générale ; comorbidités : obésité et ses complications, dépression, anxiété, trouble déficitaire de l’attention, douleurs chroniques.",
    DSM, saisie=unique("+Pas de compensation", "Crises plus rares", "Poids habituellement normal", "Début plus tardif")))
C(Carte("am-q3-kal1", "071-16", "biologie", "Boulimie : bilan des complications", "unique", 2,
    "Boulimie avec vomissements : dosage biologique prioritaire pour les complications ?",
    ["Kaliémie"],
    ["Alimentation", "Sang"],
    "Bilan",
    "Démarche diagnostique de la boulimie (DSM-5) : crises et comportements compensatoires (vomissements, laxatifs, diurétiques, exercice excessif) ; poids souvent normal, ce qui rend le trouble discret ; signes physiques (hypertrophie parotidienne, érosions dentaires, signe de Russell) ; bilan des complications : ionogramme (hypokaliémie, alcalose), ECG.",
    HAS, saisie=unique("+Kaliémie", "TSH", "Ferritinémie", "Lipasémie")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("am-r3-com1", "071-17", "maladies", "Boulimie : comorbidités", "multiple", 2,
    "Boulimie : comorbidités psychiatriques fréquentes ?",
    ["Dépression", "Troubles anxieux", "Addictions", "Personnalité borderline"],
    ["Alimentation", "Psychiatrie"],
    "Comorbidités",
    "Boulimie : crises cachées de consommation alimentaire avec perte de contrôle, suivies de comportements compensatoires inappropriés (vomissements, laxatifs, jeûne, sport) ; poids souvent normal ; comorbidités : dépression, troubles anxieux, addictions, troubles de la personnalité borderline ; complications : hypokaliémie, hypertrophie parotidienne, érosions dentaires.",
    HAS, saisie=multiple("+Dépression", "+Troubles anxieux", "+Addictions", "+Personnalité borderline", "Schizophrénie", "Démence précoce")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("am-s3-hyp1", "071-31", "seuils", "Hyperphagie boulimique : critères DSM-5", "unique", 2,
    "Hyperphagie boulimique : fréquence et durée minimales des crises (DSM-5) ?",
    ["1 fois par semaine pendant 3 mois"],
    ["Alimentation", "DSM-5"],
    "Critères",
    "Hyperphagie boulimique (DSM-5) : crises de consommation alimentaire avec perte de contrôle, au moins une fois par semaine pendant 3 mois, sans comportements compensatoires ; TCA le plus fréquent en population générale ; associée à l’obésité, à la dépression, aux troubles anxieux et au trouble déficitaire de l’attention.",
    DSM, saisie=unique("+1 fois par semaine pendant 3 mois", "Une fois par jour pendant au moins 1 semaine", "1 fois par mois pendant 1 an", "2 fois par an")))

# --- surapprentissage 2026-12 (S3) ---
C(Carte("tca-ov3-am1", "071-04", "maladies", "Reconnaître une anorexie mentale", "unique", 5,
    "IMC {13-16}, aménorrhée, se trouve trop grosse : diagnostic ?",
    ["Anorexie mentale"],
    ["Restriction alimentaire", "Peur de grossir"],
    "Perception du corps altérée",
    "Anorexie mentale (DSM-5) : restriction des apports conduisant à un poids significativement bas, peur intense de prendre du poids, altération de la perception du poids ou de la forme du corps ; l’aménorrhée n’est plus un critère mais reste fréquente ; éliminer une cause organique d’amaigrissement.",
    DSM, saisie=unique("+Anorexie mentale", "Boulimie", "Hyperthyroïdie", "Maladie cœliaque")))
C(Carte("tca-ov3-sri1", "071-14", "biologie", "Renutrition : surveiller le phosphore", "unique", 6,
    "Anorexie, IMC {11-13}, renutrition débutée, œdèmes à J{2-4} : dosage ?",
    ["Phosphorémie"],
    ["Syndrome de renutrition inappropriée", "Insuffisance cardiaque"],
    "Renutrition trop rapide",
    "Syndrome de renutrition inappropriée (J2-J5 d’une renutrition chez un patient très dénutri) : hypophosphorémie (avec hypokaliémie, hypomagnésémie), œdèmes, insuffisance cardiaque, troubles du rythme, confusion → renutrition progressive, phosphore, vitamine B1, surveillance quotidienne du ionogramme et du phosphore.",
    HAS, saisie=unique("+Phosphorémie", "Albuminémie", "TSH", "Ferritine")))
C(Carte("tca-ov3-hosp1", "071-11", "prises-en-charge", "Hospitaliser une anorexie mentale", "unique", 5,
    "Anorexie, FC {32-39}/min, kaliémie {2,4-2,9} mmol/L : orientation ?",
    ["Hospitalisation à temps plein"],
    ["Bradycardie < 40/min", "Hypokaliémie < 3 mmol/L"],
    "Critères somatiques",
    "Critères somatiques d’hospitalisation de l’anorexie mentale (adulte) : IMC < 14, perte de poids rapide, bradycardie < 40/min, PAS < 80 mmHg, hypokaliémie < 3 mmol/L, hypophosphorémie, hypoglycémie, troubles de conscience ; critères psychiatriques : risque suicidaire, échec des soins ambulatoires.",
    HAS, saisie=unique("+Hospitalisation à temps plein", "Hôpital de jour", "Suivi ambulatoire", "Consultation ambulatoire renforcée")))
C(Carte("tca-ov3-bou1", "071-16", "maladies", "Reconnaître une boulimie", "unique", 5,
    "IMC {20-24}, crises alimentaires puis vomissements, {2-3} fois par semaine : diagnostic ?",
    ["Boulimie"],
    ["Perte de contrôle", "Comportements compensatoires"],
    "Poids normal",
    "Boulimie (DSM-5) : crises de frénésie alimentaire avec perte de contrôle et comportements compensatoires inappropriés (vomissements, laxatifs, jeûne, sport), au moins une fois par semaine pendant 3 mois, estime de soi influencée par le poids ; poids souvent normal, ce qui la distingue de l’anorexie avec crises et purges.",
    HASB, saisie=unique("+Boulimie", "Anorexie mentale avec crises et purges", "Hyperphagie boulimique", "Mérycisme")))
C(Carte("tca-ov3-hb1", "071-28", "maladies", "Reconnaître une hyperphagie boulimique", "unique", 4,
    "Obésité, crises avec perte de contrôle, sans vomissements : diagnostic ?",
    ["Hyperphagie boulimique"],
    ["Détresse après les crises", "Pas de compensation"],
    "Crises sans purge",
    "Hyperphagie boulimique : crises de frénésie alimentaire avec perte de contrôle, au moins une fois par semaine pendant 3 mois, avec détresse marquée, sans comportement compensatoire (≠ boulimie) ; souvent associée à l’obésité et à la dépression ; TCC en première intention.",
    HASB, saisie=unique("+Hyperphagie boulimique", "Boulimie", "Grignotage", "Syndrome de Prader-Willi")))
C(Carte("tca-ov3-hb2", "071-29", "complications", "Hyperphagie boulimique et obésité", "unique", 5,
    "Hyperphagie boulimique, IMC {34-42} : complication à dépister ?",
    ["Diabète de type 2"],
    ["Glycémie à jeun", "Syndrome métabolique"],
    "Obésité",
    "Hyperphagie boulimique : complications liées à l’obésité (diabète de type 2, HTA, dyslipidémie, SAOS, stéatopathie) et comorbidités psychiatriques (dépression, anxiété) ; sans vomissements ni purges, les complications de la boulimie (hypokaliémie, érosions dentaires, hypertrophie parotidienne) sont absentes.",
    HASB, saisie=unique("+Diabète de type 2", "Hypokaliémie", "Érosions dentaires", "Hypertrophie parotidienne")))
C(Carte("tca-ov3-ddx1", "071-06", "maladies", "Amaigrissement : diabète de type 1", "unique", 5,
    "Amaigrissement, polyurie, polydipsie, mange normalement : diagnostic ?",
    ["Diabète de type 1"],
    ["Glycémie élevée", "Cétose"],
    "Syndrome polyuro-polydipsique",
    "Amaigrissement de l’adolescente : éliminer une cause organique avant de retenir une anorexie mentale (diabète de type 1 avec syndrome polyuro-polydipsique, hyperthyroïdie, maladie cœliaque, MICI, tumeur cérébrale) ; dans l’anorexie, la restriction des apports est volontaire.",
    AESP, saisie=unique("+Diabète de type 1", "Anorexie mentale", "Potomanie", "Hyperthyroïdie")))
C(Carte("tca-ov3-mer1", "071-34", "maladies", "Mérycisme du nourrisson", "unique", 5,
    "Nourrisson, régurgite puis remâche ses aliments avec plaisir, sans nausée : diagnostic ?",
    ["Mérycisme"],
    ["Régurgitations volontaires", "Au moins 1 mois"],
    "Remastication",
    "Mérycisme : régurgitations répétées d’aliments, remâchés puis ravalés ou recrachés, pendant au moins 1 mois, sans cause digestive (≠ RGO) ; nourrisson (carence affective), personne avec déficience intellectuelle ; risque de dénutrition.",
    DSM, saisie=unique("+Mérycisme", "Reflux gastro-œsophagien", "Pica", "Sténose du pylore")))
C(Carte("tca-ov3-pica1", "071-33", "etiologies", "Pica de la grossesse", "unique", 5,
    "Grossesse, mange {de la terre|des glaçons|de la craie}, anémie : carence à rechercher ?",
    ["Carence martiale"],
    ["Géophagie", "Ferritine"],
    "Anémie microcytaire",
    "Pica : ingestion répétée de substances non nutritives (terre, craie, glace) depuis au moins 1 mois ; associé à la carence martiale (enfant, grossesse) ; complications : saturnisme (peinture), occlusion, parasitoses ; doser la ferritine et supplémenter.",
    DSM, saisie=unique("+Carence martiale", "Carence en folates", "Carence en vitamine B12", "Hypothyroïdie")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-071-01", "071-10", "complications", "Anorexie mentale", "unique", 5,
    "Anorexique renourrie trop vite, confusion et faiblesse : quel ion chute ?",
    ["Phosphore"],
    ["Insuline relancée", "Risque de décès"],
    "Complication",
    "Le syndrome de renutrition associe hypophosphatémie, hypokaliémie et hypomagnésémie : renutrition progressive avec phosphore et thiamine.",
    ("HAS · Anorexie mentale : prise en charge (2010)", "https://www.has-sante.fr"), saisie=unique("+Phosphore", "Bicarbonate", "Calcium", "Chlore")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-071-02", "071-10", "seuils", "Anorexie mentale", "unique", 6,
    "Anorexie mentale en ambulatoire : quelle reprise de poids viser ?",
    ["1 kg par mois"],
    ["Progression lente", "Contrat de soins"],
    "Durée",
    "Trop rapide, la renutrition expose au syndrome de renutrition et à la rupture des soins.",
    ("HAS · Anorexie mentale : prise en charge (2010)", "https://www.has-sante.fr"), saisie=unique("+1 kg par mois", "1 kg par jour", "3 kg par semaine", "5 kg par semaine")))
C(Carte("v70-071-03", "071-20", "complications", "Boulimie", "unique", 5,
    "Boulimie : quelle comorbidité assombrit le plus le pronostic ?",
    ["Personnalité borderline"],
    ["Impulsivité", "Abandons de suivi"],
    "Complication",
    "Impulsivité, ruptures de suivi et risque suicidaire s’y ajoutent.",
    ("HAS · Boulimie et hyperphagie boulimique (2019)", "https://www.has-sante.fr"), saisie=unique("+Personnalité borderline", "Phobie spécifique", "Dyslexie", "Tabagisme")))
C(Carte("v70-071-04", "071-21", "biologie", "Boulimie", "unique", 6,
    "Boulimie, amylasémie élevée, lipase normale : quelle origine ?",
    ["Salivaire"],
    ["Vomissements provoqués", "Hypertrophie des parotides"],
    "Biologie",
    "Les parotides gonflées par les vomissements libèrent l’amylase ; la lipase reste normale.",
    ("HAS · Anorexie mentale : prise en charge (2010)", "https://www.has-sante.fr"), saisie=unique("+Salivaire", "Pancréatique", "Hépatique", "Rénale")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-071-05", "071-18", "etiologies", "Hyperphagie", "unique", 8,
    "Enfant hypotonique bébé, puis faim insatiable et obésité : quelle maladie ?",
    ["Prader-Willi"],
    ["Empreinte parentale", "Chromosome 15"],
    "Étiologie",
    "Diagnostic différentiel des accès hyperphagiques.",
    ("APA · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Prader-Willi", "Marfan", "Angelman", "Klinefelter")))
C(Carte("v70-071-06", "071-19", "complications", "Boulimie", "unique", 7,
    "Boulimique qui vole ou dépense par à-coups : quel trait associé ?",
    ["Impulsivité"],
    ["Personnalité borderline", "Addictions"],
    "Complication",
    "L’anorexie restrictive est plutôt du côté du contrôle.",
    ("HAS · Anorexie mentale : prise en charge (2010)", "https://www.has-sante.fr"), saisie=unique("+Impulsivité", "Rigidité", "Perfectionnisme", "Apathie")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-071-07", "071-24", "medicaments", "Boulimie", "unique", 6,
    "Boulimie : quel cahier tient-on en thérapie ?",
    ["Carnet alimentaire"],
    ["Circonstances des crises", "Émotions"],
    "Traitement",
    "La TCC est le traitement psychologique de référence.",
    ("HAS · Boulimie et hyperphagie boulimique (2019)", "https://www.has-sante.fr"), saisie=unique("+Carnet alimentaire", "Registre de poids horaire", "Journal de lecture", "Agenda du sommeil")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-071-08", "071-10", "prises-en-charge", "Anorexie mentale", "unique", 7,
    "Renutrition d’une anorexique sévère : quelle vitamine donner avant le glucose ?",
    ["Vitamine B1"],
    ["Éviter Gayet-Wernicke", "Apports lentement croissants"],
    "Prise en charge",
    "Phosphore, potassium et magnésium à surveiller chaque jour.",
    ("HAS · Anorexie mentale : prise en charge (2010)", "https://www.has-sante.fr"), saisie=unique("+Vitamine B1", "Vitamine K", "Vitamine D", "Vitamine B12")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-071-09", "071-04", "signes", "Anorexie mentale", "unique", 7,
    "Anorexie mentale : comment nomme-t-on la rumination volontaire des repas ?",
    ["Mérycisme"],
    ["Régurgitation et remastication", "Signe de gravité"],
    "Sémiologie",
    "Dentition et œsophage abîmés.",
    ("APA · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Mérycisme", "Pica", "Dysphagie", "Trichophagie")))
C(Carte("v70-071-10", "071-21", "biologie", "Boulimie", "unique", 7,
    "Vomissements répétés : quel trouble acide-base ?",
    ["Alcalose métabolique"],
    ["Perte d’acide gastrique", "Chlore bas"],
    "Biologie",
    "Acidose plutôt si laxatifs.",
    ("HAS · Anorexie mentale : prise en charge (2010)", "https://www.has-sante.fr"), saisie=unique("+Alcalose métabolique", "Acidose métabolique", "Acidose respiratoire", "Acidose mixte")))
C(Carte("v70-071-11", "071-21", "signes", "Boulimie", "unique", 7,
    "Boulimie : que chercher à l’examen des dents ?",
    ["Érosion de l’émail"],
    ["Face interne des incisives", "Acidité gastrique"],
    "Exploration",
    "Rincer à l’eau, brossage différé.",
    ("HAS · Anorexie mentale : prise en charge (2010)", "https://www.has-sante.fr"), saisie=unique("+Érosion de l’émail", "Dents surnuméraires", "Tétracyclines", "Malposition")))
C(Carte("v70-071-12", "071-32", "medicaments", "Hyperphagie boulimique", "unique", 7,
    "Hyperphagie boulimique : quel traitement a la meilleure preuve ?",
    ["Thérapie comportementale et cognitive"],
    ["Auto-observation des repas", "Groupe ou individuel"],
    "Repère",
    "La perte de poids est un objectif secondaire.",
    ("HAS · Anorexie mentale : prise en charge (2010)", "https://www.has-sante.fr"), saisie=unique("+Thérapie comportementale et cognitive", "Chirurgie bariatrique", "Hypnotique", "Jeûne intermittent")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-071-13", "071-09", "biologie", "Anorexie mentale", "unique", 7,
    "Anorexie : quelle anomalie de la NFS est classique ?",
    ["Leuconeutropénie"],
    ["Transformation gélatineuse de la moelle", "Réversible"],
    "Biologie",
    "CRP normale même si infection.",
    ("HAS · Anorexie mentale : prise en charge (2010)", "https://www.has-sante.fr"), saisie=unique("+Leuconeutropénie", "Polyglobulie", "Myélémie", "Thrombocytose")))
C(Carte("v70-071-14", "071-09", "signes", "Anorexie mentale", "unique", 7,
    "Duvet fin sur le dos et les joues : quel nom ?",
    ["Lanugo"],
    ["Dénutrition", "Acrocyanose"],
    "Sémiologie",
    "Signe de Russell : vomissements.",
    ("HAS · Anorexie mentale : prise en charge (2010)", "https://www.has-sante.fr"), saisie=unique("+Lanugo", "Trichotillomanie", "Hypertrichose tumorale", "Vellus androgénique")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-071-15", "071-03", "sante-publique", "Anorexie mentale", "unique", 7,
    "Anorexie mentale : quelle proportion guérit à long terme ?",
    ["≈ 50 à 60 %"],
    ["Un cinquième chronique", "≈ 5 % de décès par décennie"],
    "Santé publique",
    "Meilleur si prise en charge précoce.",
    ("HAS · Anorexie mentale : prise en charge (2010)", "https://www.has-sante.fr"), saisie=unique("+≈ 50 à 60 %", "≈ 5 %", "≈ 25 %", "≈ 15 %")))
C(Carte("v71-071-01", "071-18", "maladies", "Dormir et manger", "unique", 9,
    "Quel syndrome récurrent associe hypersomnie et hyperphagie chez l’adolescent ?",
    ["Kleine-Levin"],
    ["Épisodes de une à trois semaines", "Désinhibition"],
    "Syndrome",
    "Entre les épisodes, tout est normal. Il disparaît en général avec l’âge.",
    ("APA · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Kleine-Levin", "Prader-Willi", "Pickwick", "Cushing")))
C(Carte("v71-071-02", "071-18", "maladies", "Hyperphagie et humeur", "unique", 6,
    "Quel trouble chercher quand les accès alimentaires suivent l’humeur ?",
    ["Trouble bipolaire"],
    ["Phases délimitées", "Avant tout antidépresseur"],
    "Trouble",
    "Donner un antidépresseur seul risquerait d’aggraver l’accès.",
    ("APA · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Trouble bipolaire", "Boulimie nerveuse", "Trouble borderline", "Dépression simple")))
C(Carte("v71-071-03", "071-18", "maladies", "Faim sans fin", "unique", 7,
    "Quelle maladie génétique donne une faim impossible à calmer ?",
    ["Prader-Willi"],
    ["Chromosome 15 paternel", "Hormone de croissance"],
    "Maladie",
    "La région 15q11 d’origine paternelle est absente. L’accès à la nourriture doit être surveillé.",
    ("APA · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Prader-Willi", "Turner", "X fragile", "Marfan")))
C(Carte("v71-071-04", "071-30", "maladies", "Faim sans fin", "unique", 6,
    "Quel syndrome génétique donne une faim incontrôlable dès l’enfance ?",
    ["Syndrome de Prader-Willi"],
    ["Bébé très mou", "Chromosome 15"],
    "Syndrome",
    "L’hormone de croissance améliore la composition du corps.",
    ("APA · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Syndrome de Prader-Willi", "Syndrome de Marfan", "Syndrome de Turner", "Syndrome de l’X fragile")))
C(Carte("v71-071-05", "071-30", "medicaments", "Appétit et olanzapine", "unique", 4,
    "Quel effet a l’olanzapine sur le comportement alimentaire ?",
    ["Hyperphagie"],
    ["Prise de poids", "Bilan métabolique"],
    "Effet",
    "Poids, glycémie et lipides sont suivis dès le premier mois.",
    ("APA · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Hyperphagie", "Anorexie", "Dysphagie", "Dégoût du sucré")))
C(Carte("v71-071-06", "071-30", "maladies", "Dépression atypique", "unique", 7,
    "Quelle dépression s’accompagne de sommeil excessif et de fringales ?",
    ["Dépression atypique"],
    ["Humeur réactive", "Rejet mal supporté"],
    "Forme",
    "Elle doit faire chercher un trouble bipolaire.",
    ("APA · DSM-5-TR", "https://www.psychiatry.org/psychiatrists/practice/dsm"), saisie=unique("+Dépression atypique", "Dépression mélancolique", "Dépression saisonnière passée", "Dépression agitée")))
