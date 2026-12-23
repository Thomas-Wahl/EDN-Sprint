"""Item 344 · Prise en charge d’une patiente atteinte de pré-éclampsie."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

CNGOF_HTA = ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr")
CNGOF = ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr")
ISSHP = ("ISSHP 2021 · Classification des HTA de la grossesse", "https://doi.org/10.1016/j.preghy.2021.09.008")

LOT = Lot(items=[344], theme={344: "gyn"}, icone={344: "child"}, etiquette={344: "Pré-éclampsie"})
C = LOT.cartes.append

C(Carte("pe-def", "344-01", "maladies", "Définition de la pré-éclampsie", "multi", 1,
    "Critères de pré-éclampsie ?",
    ["HTA après 20 SA et protéinurie ≥ 0,3 g/24 h"],
    ["Ou autre atteinte d’organe", "Échantillon urinaire"],
    "Rein",
    "Pré-éclampsie : HTA (PAS ≥ 140 et/ou PAD ≥ 90 mmHg) apparue après 20 SA, avec protéinurie ≥ 0,3 g/24 h (ou rapport protéinurie/créatininurie ≥ 30 mg/mmol). Les définitions internationales (ISSHP) admettent aussi, sans protéinurie, une atteinte d’organe maternelle (rénale, hépatique, neurologique, hématologique) ou une dysfonction placentaire (RCIU).",
    CNGOF_HTA, saisie=multiple("+HTA apparue après 20 SA", "+Protéinurie ≥ 0,3 g/24 h", "HTA connue avant la grossesse", "Œdèmes des membres inférieurs isolés", "Glycosurie"),
    precisions=[P("Seuil du rapport protéinurie/créatininurie ?", ["30 mg/mmol", "30"])]))
C(Carte("pe-def-surajoutee", "344-01", "maladies", "Pré-éclampsie surajoutée", "single", 2,
    "HTA chronique avec protéinurie apparue à 28 SA : diagnostic ?",
    ["Pré-éclampsie surajoutée"],
    ["HTA préexistante", "Risque plus élevé"],
    "Terrain préexistant",
    "Une pré-éclampsie peut se surajouter à une HTA chronique : apparition d’une protéinurie ou d’une atteinte d’organe après 20 SA chez une patiente hypertendue avant la grossesse. Le risque est plus élevé et le pronostic plus sévère.",
    ISSHP, saisie=unique("+Pré-éclampsie surajoutée", "HTA gravidique", "Néphropathie gravidique bénigne", "HTA chronique isolée")))
C(Carte("pe-physio", "344-02", "mecanismes", "Physiopathologie", "order", 3,
    "Ordonne la cascade physiopathologique de la pré-éclampsie.",
    ["Placentation anormale, ischémie, facteurs antiangiogéniques, atteinte endothéliale"],
    ["sFlt-1", "Maladie du placenta"],
    "Placentation",
    "Défaut d’invasion trophoblastique des artères spiralées au 1er trimestre, ischémie placentaire, libération de facteurs antiangiogéniques (sFlt-1, endogline soluble) et baisse du PlGF, dysfonction endothéliale maternelle diffuse (HTA, protéinurie, atteintes d’organes). La seule guérison est la délivrance du placenta.",
    CNGOF_HTA, saisie=ordre("Défaut de remodelage des artères spiralées", "Ischémie placentaire", "Libération de sFlt-1", "Dysfonction endothéliale maternelle")))
C(Carte("pe-evol", "344-02", "complications", "Évolution naturelle", "truefalse", 2,
    "Évolution de la pré-éclampsie : vrai ou faux ?",
    ["Aggravation imprévisible, guérison par la délivrance"],
    ["Possible en post-partum", "Maternelle et fœtale"],
    "Délivrance",
    "La pré-éclampsie évolue de façon imprévisible vers l’aggravation, parfois brutale, avec des complications maternelles et fœtales. La seule guérison est la délivrance, mais des complications peuvent survenir dans les jours suivant l’accouchement (éclampsie, HELLP).",
    CNGOF_HTA, saisie=vrai_faux("V Son aggravation peut être brutale | Son aggravation est progressive par nature", "V La délivrance est le seul traitement curatif | Les antihypertenseurs sont le traitement curatif", "F Elle régresse sous antihypertenseurs | Elle ne régresse pas sous antihypertenseurs",
                                "V Une éclampsie peut survenir en post-partum | Une éclampsie est impossible en post-partum")))
C(Carte("pe-fdr", "344-03", "etiologies", "Facteurs de risque", "multi", 1,
    "Facteurs de risque de pré-éclampsie ?",
    ["Nulliparité, antécédent, obésité, HTA chronique, diabète, grossesse multiple"],
    ["Don d’ovocytes", "Lupus et SAPL"],
    "Histoire obstétricale",
    "Facteurs de risque : antécédent de pré-éclampsie (le plus fort), HTA chronique, diabète, maladie rénale chronique, lupus et syndrome des antiphospholipides, obésité, nulliparité, âge supérieur à 40 ans, grossesse multiple, grossesse par don d’ovocytes, long intervalle entre les grossesses, antécédent familial. Incidence : environ 2 % des grossesses.",
    CNGOF_HTA, saisie=multiple("+Antécédent de pré-éclampsie", "+Syndrome des antiphospholipides", "+Grossesse gémellaire", "+Obésité", "Tabagisme", "Multiparité"),
    precisions=[P("Incidence de la pré-éclampsie ?", ["2 %", "1 à 2 %", "2"])]))
C(Carte("pe-cx-mat", "344-04", "complications", "Complications maternelles", "match", 1,
    "Associe chaque complication maternelle à son signe.",
    ["Éclampsie, HELLP, HRP, OAP, hématome du foie"],
    ["Signes d’alerte", "Urgence"],
    "Signe",
    "Complications maternelles : éclampsie (crise convulsive généralisée), HELLP (hémolyse, cytolyse, thrombopénie), hématome rétroplacentaire (douleur brutale, contracture utérine), OAP (dyspnée, crépitants), insuffisance rénale aiguë (oligurie), hématome sous-capsulaire du foie (douleur de l’hypochondre droit, choc), CIVD, AVC hémorragique.",
    CNGOF_HTA, saisie=appariement(("Éclampsie", "Crise convulsive"), ("Hématome rétroplacentaire", "Contracture utérine douloureuse"),
                                  ("Œdème aigu pulmonaire", "Crépitants bilatéraux"), ("Hématome sous-capsulaire du foie", "Douleur de l’hypochondre droit et choc"))))
C(Carte("pe-cx-foetal", "344-04", "complications", "Complications fœtales", "multi", 1,
    "Complications fœtales de la pré-éclampsie ?",
    ["RCIU, mort fœtale, prématurité induite, hypoxie"],
    ["Placenta", "Oligoamnios"],
    "Insuffisance placentaire",
    "Complications fœtales : retard de croissance intra-utérin (insuffisance placentaire), oligoamnios, anomalies du rythme cardiaque fœtal et hypoxie, mort fœtale in utero (notamment en cas d’hématome rétroplacentaire), prématurité induite par une extraction pour sauvetage maternel ou fœtal.",
    CNGOF_HTA, saisie=multiple("+Retard de croissance intra-utérin", "+Mort fœtale in utero", "+Prématurité induite", "Macrosomie", "Hydramnios")))
C(Carte("pe-eclampsie", "344-04", "complications", "Éclampsie", "truefalse", 2,
    "Éclampsie : vrai ou faux ?",
    ["Convulsions généralisées, prodromes, sulfate de magnésium"],
    ["Céphalées, phosphènes", "Post-partum possible"],
    "Convulsions",
    "L’éclampsie est une crise convulsive généralisée survenant dans un contexte de pré-éclampsie, précédée de prodromes (céphalées, troubles visuels, réflexes vifs, barre épigastrique). Elle peut survenir en post-partum. Traitement : protection des voies aériennes, sulfate de magnésium, contrôle tensionnel, extraction fœtale après stabilisation maternelle.",
    CNGOF_HTA, saisie=vrai_faux("V Des céphalées peuvent la précéder | Elle survient sans prodrome", "V Elle peut survenir après l’accouchement | Elle ne survient qu’avant l’accouchement", "F Elle impose une césarienne pendant la crise | La crise est d’abord traitée avant toute extraction",
                                "V Le sulfate de magnésium la traite | Le sulfate de magnésium est contre-indiqué")))
C(Carte("pe-clin", "344-05", "signes", "Bilan clinique", "multi", 1,
    "Éléments du bilan clinique d’une pré-éclampsie ?",
    ["PA, signes fonctionnels, réflexes, diurèse, hauteur utérine, MAF"],
    ["Signes fonctionnels de gravité", "Bandelette urinaire"],
    "Signes fonctionnels",
    "Examen clinique : PA aux deux bras, au repos, avec un brassard adapté ; signes fonctionnels (céphalées, phosphènes, acouphènes, barre épigastrique, dyspnée) ; réflexes ostéotendineux ; œdèmes et prise de poids rapide ; diurèse ; bandelette urinaire ; hauteur utérine, contractions, métrorragies, mouvements actifs fœtaux.",
    CNGOF_HTA, saisie=multiple("+Recherche de phosphènes", "+Réflexes ostéotendineux", "+Hauteur utérine", "+Diurèse", "Toucher rectal", "Examen des pouls pédieux")))
C(Carte("pe-barre", "344-05", "signes", "Barre épigastrique", "single", 2,
    "Signification d’une douleur épigastrique en barre chez une pré-éclamptique ?",
    ["HELLP ou hématome sous-capsulaire du foie"],
    ["Signe de Chaussier", "Critère de sévérité"],
    "Atteinte hépatique",
    "La douleur épigastrique en barre (signe de Chaussier) traduit une atteinte hépatique : HELLP syndrome, hématome sous-capsulaire du foie. Elle annonce parfois une éclampsie. C’est un critère de sévérité qui impose un bilan biologique et une échographie hépatique en urgence.",
    CNGOF_HTA, saisie=unique("+Atteinte hépatique type HELLP", "Reflux gastro-œsophagien bénin", "Colique hépatique", "Contraction utérine")))
C(Carte("pe-bio", "344-06", "biologie", "Examens de première intention", "multi", 1,
    "Examens biologiques de première intention dans une pré-éclampsie ?",
    ["NFS plaquettes, transaminases, LDH, créatinine, protéinurie"],
    ["Haptoglobine", "Hémostase si sévère"],
    "Rechercher un HELLP",
    "Bilan : NFS et plaquettes, ASAT et ALAT, LDH, haptoglobine et schizocytes (hémolyse), créatinine, uricémie, protéinurie des 24 heures ou rapport protéinurie/créatininurie, groupe-Rhésus et RAI, hémostase (TP, TCA, fibrinogène) si sévère. Fœtal : rythme cardiaque fœtal, échographie et Doppler.",
    CNGOF_HTA, saisie=multiple("+Plaquettes", "+ASAT et ALAT", "+LDH", "+Créatinine", "Troponine", "TSH")))
C(Carte("pe-sflt", "344-06", "biologie", "Rapport sFlt-1/PlGF", "truefalse", 3,
    "Rapport sFlt-1/PlGF : vrai ou faux ?",
    ["Valeur basse : exclut la pré-éclampsie à 1 semaine"],
    ["Seuil 38", "Aide au diagnostic"],
    "Valeur prédictive négative",
    "Le rapport sFlt-1/PlGF, entre 20 et 37 SA, a une excellente valeur prédictive négative : un rapport < 38 écarte la survenue d’une pré-éclampsie dans la semaine suivante. Un rapport élevé oriente vers une pré-éclampsie ou une dysfonction placentaire. Il ne remplace pas la clinique.",
    CNGOF_HTA, saisie=vrai_faux("V Un rapport bas écarte une pré-éclampsie à court terme | Un rapport bas confirme une pré-éclampsie", "F Il suffit seul à décider l’extraction | Il ne suffit pas seul à décider l’extraction", "V Il reflète la dysfonction placentaire | Il reflète la fonction rénale",
                                "V Il est utile en cas de doute diagnostique | Il est inutile en cas de doute diagnostique")))
C(Carte("pe-foetus-anam", "344-07", "signes", "Retentissement fœtal à l’anamnèse", "multi", 1,
    "Éléments de l’anamnèse évoquant un retentissement fœtal ?",
    ["Baisse des mouvements actifs fœtaux, hauteur utérine insuffisante"],
    ["Biométries", "Rythme cardiaque fœtal"],
    "Vitalité",
    "Un retentissement fœtal est évoqué devant une diminution des mouvements actifs fœtaux, une hauteur utérine inférieure au terme, un retard de croissance sur une échographie antérieure, des métrorragies ou des contractions (hématome rétroplacentaire). Il est confirmé par l’échographie (biométrie, liquide amniotique, Doppler) et le rythme cardiaque fœtal.",
    CNGOF, saisie=multiple("+Diminution des mouvements actifs fœtaux", "+Hauteur utérine inférieure au terme", "+Retard de croissance sur l’échographie précédente", "Prise de poids maternelle rapide",
                           "Nausées du premier trimestre")))
C(Carte("pe-foetus-exam", "344-07", "imagerie", "Évaluation du bien-être fœtal", "match", 2,
    "Associe chaque examen fœtal à ce qu’il recherche.",
    ["Biométrie, Doppler ombilical, RCF, liquide amniotique"],
    ["RCIU", "Hypoxie"],
    "Examen",
    "Biométrie échographique : RCIU. Doppler ombilical : résistances placentaires (diastole nulle ou inversée = gravité). Doppler cérébral : redistribution vasculaire. Quantité de liquide amniotique : oligoamnios. Rythme cardiaque fœtal : hypoxie (variabilité réduite, ralentissements).",
    CNGOF, saisie=appariement(("Biométrie fœtale", "Retard de croissance"), ("Doppler ombilical", "Résistances placentaires"),
                              ("Rythme cardiaque fœtal", "Hypoxie fœtale"), ("Index amniotique", "Oligoamnios"))))
C(Carte("pe-ttt", "344-08", "prises-en-charge", "Principes de prise en charge", "truefalse", 1,
    "Prise en charge d’une pré-éclampsie sévère : vrai ou faux ?",
    ["Maternité adaptée, antihypertenseurs, corticoïdes, extraction selon terme"],
    ["Maladie placentaire", "Décision pluridisciplinaire"],
    "Arrêt de la grossesse",
    "Pré-éclampsie sévère : hospitalisation dans une maternité de niveau adapté au terme (transfert in utero), antihypertenseurs IV si PAS ≥ 160 ou PAD ≥ 110 mmHg, sulfate de magnésium si signes neurologiques, corticothérapie anténatale avant 34 SA. Extraction : d’emblée si complication maternelle ou fœtale grave ; après 34 SA ; entre 24 et 34 SA, prolongation surveillée possible si la situation est stable.",
    CNGOF_HTA, saisie=vrai_faux("V La délivrance est le seul traitement curatif | Les antihypertenseurs sont le traitement curatif", "V La corticothérapie est faite avant 34 SA | La corticothérapie est faite après 37 SA", "F Les antihypertenseurs guérissent la maladie | Les antihypertenseurs ne guérissent pas la maladie",
                                "V Un transfert in utero peut être nécessaire | Un transfert in utero est inutile")))
C(Carte("pe-terme", "344-08", "prises-en-charge", "Décision d’extraction", "match", 2,
    "Associe chaque situation à la conduite adaptée.",
    ["Extraction, prolongation, déclenchement"],
    ["Âge gestationnel", "Corticothérapie avant"],
    "Terme et sévérité",
    "Pré-éclampsie non sévère : surveillance et naissance à 37 SA. Pré-éclampsie sévère après 34 SA : naissance. Pré-éclampsie sévère stable entre 24 et 34 SA : prolongation sous surveillance étroite après corticothérapie. Complication grave (éclampsie, HRP, HELLP grave, OAP, anomalies du RCF) : extraction en urgence après stabilisation maternelle, quel que soit le terme.",
    CNGOF_HTA, saisie=appariement(("Pré-éclampsie non sévère à 37 SA", "Déclenchement ou naissance programmée"), ("Pré-éclampsie sévère stable à 30 SA", "Prolongation surveillée après corticoïdes"),
                                  ("Hématome rétroplacentaire à 30 SA", "Extraction en urgence"))))
C(Carte("pe-prev-cx", "344-09", "prises-en-charge", "Prévenir les complications", "match", 2,
    "Associe chaque mesure à la complication qu’elle prévient.",
    ["MgSO₄, antihypertenseur, corticoïdes, restriction des apports"],
    ["Maternelles et néonatales", "Thromboprophylaxie"],
    "Mesure",
    "Sulfate de magnésium : éclampsie (et neuroprotection fœtale avant 32 SA). Antihypertenseurs en cas d’HTA sévère : AVC hémorragique. Corticothérapie anténatale : maladie des membranes hyalines du prématuré. Restriction des apports liquidiens : OAP. Thromboprophylaxie en post-partum : maladie thromboembolique.",
    CNGOF_HTA, saisie=appariement(("Sulfate de magnésium", "Éclampsie"), ("Antihypertenseur IV", "AVC hémorragique"),
                                  ("Bétaméthasone", "Détresse respiratoire du prématuré"), ("Restriction hydrique", "Œdème aigu pulmonaire"))))
C(Carte("pe-ttt-ht", "344-09", "medicaments", "Objectif tensionnel", "multi", 2,
    "Traitement antihypertenseur d’une pré-éclampsie sévère ?",
    ["Nicardipine ou labétalol IV, sans chute brutale"],
    ["Perfusion placentaire", "IEC contre-indiqués"],
    "Prudence",
    "HTA sévère (PAS ≥ 160 ou PAD ≥ 110 mmHg) : nicardipine IV ou labétalol IV, en visant une baisse progressive (PAD autour de 85 à 100 mmHg) pour ne pas compromettre la perfusion placentaire. IEC, ARA2 et diurétiques sont contre-indiqués pendant la grossesse.",
    CNGOF_HTA, saisie=multiple("+Nicardipine IV", "+Labétalol IV", "+Baisse progressive de la PA", "Furosémide IV", "Énalapril", "Normalisation immédiate de la PA")))
C(Carte("pe-surv", "344-10", "prises-en-charge", "Surveillance hospitalière", "multi", 2,
    "Surveillance d’une pré-éclampsie hospitalisée ?",
    ["PA, diurèse, signes neurologiques, biologie, RCF quotidien"],
    ["Pluriquotidienne", "Signes de magnésium"],
    "Fonction rénale",
    "Surveillance maternelle : PA plusieurs fois par jour, diurèse, poids, signes fonctionnels, réflexes, saturation (OAP), biologie (plaquettes, transaminases, créatinine) répétée selon la sévérité ; sous magnésium : réflexes, fréquence respiratoire, diurèse. Surveillance fœtale : rythme cardiaque fœtal quotidien, mouvements actifs, échographie et Doppler réguliers.",
    CNGOF_HTA, saisie=multiple("+Diurèse", "+Plaquettes et transaminases", "+Rythme cardiaque fœtal", "+Réflexes ostéotendineux", "Amniocentèse répétée", "Scanner cérébral quotidien")))
C(Carte("pe-suivante", "344-11", "prises-en-charge", "Grossesse suivante", "multi", 1,
    "Mesures pour la grossesse suivante après pré-éclampsie précoce ?",
    ["Aspirine avant 16 SA, bilan antiphospholipides, consultation préconceptionnelle"],
    ["Récidive 15 à 25 %", "Suivi renforcé"],
    "Antiagrégant",
    "Après une pré-éclampsie, surtout précoce (avant 34 SA) ou sévère : consultation préconceptionnelle, recherche d’anticorps antiphospholipides et d’une néphropathie, aspirine 100 à 160 mg/j le soir débutée avant 16 SA jusqu’à 35-36 SA, surveillance tensionnelle, échographie et Doppler renforcés. Risque de récidive : 15 à 25 %.",
    CNGOF_HTA, saisie=multiple("+Aspirine débutée avant 16 SA", "+Recherche d’anticorps antiphospholipides", "+Consultation préconceptionnelle", "Contre-indication définitive à la grossesse",
                               "Héparine dès le test positif")))

LOT.combos += [("Pré-éclampsie", ["pe-def", "pe-fdr", "pe-cx-mat", "pe-bio", "pe-ttt", "pe-suivante"])]

# --- variantes 2026-12 ---
C(Carte("pe-v-rciu", "344-07", "complications", "Retentissement fœtal de la pré-éclampsie", "single", 6,
    "Pré-éclampsie, hauteur utérine inférieure au terme. Complication fœtale ?",
    ["Retard de croissance"],
    ["Biométrie", "Placenta", "Doppler"],
    "Insuffisance placentaire",
    "Retentissement fœtal : retard de croissance intra-utérin (hauteur utérine insuffisante, biométries), baisse des mouvements actifs, oligoamnios, anomalies du Doppler ombilical et cérébral, anomalies du RCF, mort fœtale ; hématome rétroplacentaire.",
    CNGOF_HTA, saisie=unique("+Retard de croissance", "Macrosomie", "Hydramnios", "Prématurité spontanée")))
C(Carte("pe-v-mafs", "344-07", "signes", "Anamnèse fœtale", "truefalse", 6,
    "Retentissement fœtal de la pré-éclampsie : vrai ou faux ?",
    ["Mouvements, hauteur utérine, Doppler"],
    ["Activité", "Mesure", "Liquide"],
    "Surveiller le fœtus",
    "Rechercher une baisse des mouvements actifs fœtaux, une hauteur utérine insuffisante, puis échographie (biométrie, liquide amniotique, Doppler ombilical) et RCF. Un oligoamnios témoigne d’un retentissement fœtal.",
    CNGOF, saisie=vrai_faux("V Une baisse des mouvements fœtaux est un signe d’alerte | Une baisse des mouvements fœtaux est rassurante",
                            "V Le Doppler ombilical évalue le retentissement | Le Doppler ombilical évalue la maturité pulmonaire",
                            "F Un oligoamnios est rassurant | Un oligoamnios témoigne d’un retentissement fœtal")))
C(Carte("pe-v-eclampsie", "344-05", "signes", "Bilan clinique de la pré-éclampsie", "single", 6,
    "Pré-éclampsie : signes annonçant une éclampsie ?",
    ["Céphalées et phosphènes"],
    ["Neurologique", "Réflexes", "Vision"],
    "Prodromes",
    "Bilan clinique : PA, signes fonctionnels (céphalées, troubles visuels, phosphènes, acouphènes, barre épigastrique), réflexes ostéotendineux, diurèse, œdèmes, prise de poids, hauteur utérine, MAF, métrorragies. Céphalées, phosphènes et ROT vifs annoncent l’éclampsie : sulfate de magnésium.",
    CNGOF_HTA, saisie=unique("+Céphalées et phosphènes", "Œdèmes des chevilles", "Prise de poids modérée", "Nausées du 1er trimestre")))
C(Carte("pe-w-foetus1", "344-07", "complications", "Retentissement fœtal", "single", 6,
    "Pré-éclampsie : mouvements actifs fœtaux diminués. Risque ?",
    ["Souffrance fœtale"],
    ["Hypoxie", "Placenta", "Monitoring"],
    "Signal maternel",
    "Anamnèse du retentissement fœtal : diminution des mouvements actifs, hauteur utérine insuffisante (RCIU), métrorragies ou douleur (hématome rétroplacentaire). Évaluation : rythme cardiaque fœtal, échographie, Doppler ombilical.",
    CNGOF, saisie=unique("+Souffrance fœtale", "Macrosomie", "Hydramnios", "Malformation cardiaque fœtale")))
C(Carte("pe-w-foetus2", "344-07", "complications", "Retentissement fœtal", "single", 6,
    "Pré-éclampsie : complication fœtale la plus fréquente ?",
    ["Retard de croissance intra-utérin"],
    ["Biométrie", "Insuffisance placentaire", "Hauteur utérine"],
    "Atteinte chronique",
    "Complications fœtales de la pré-éclampsie : RCIU (insuffisance placentaire), oligoamnios, anomalies du Doppler, souffrance fœtale, mort fœtale in utero, prématurité induite.",
    CNGOF, saisie=unique("+Retard de croissance intra-utérin", "Macrosomie", "Hydramnios", "Infection materno-fœtale à streptocoque B")))
C(Carte("pe-w-bilan1", "344-05", "signes", "Bilan clinique", "single", 6,
    "Pré-éclampsie : signe neurologique de gravité ?",
    ["Céphalées persistantes"],
    ["Phosphènes", "Acouphènes", "Éclampsie imminente"],
    "Signe fonctionnel",
    "Bilan clinique : pression artérielle répétée, signes fonctionnels (céphalées, phosphènes, acouphènes, douleur épigastrique en barre, nausées), réflexes ostéotendineux vifs, œdèmes, diurèse, poids, hauteur utérine, mouvements fœtaux.",
    CNGOF_HTA, saisie=unique("+Céphalées persistantes", "Lombalgie", "Prurit", "Œdème des chevilles en fin de journée")))
C(Carte("pe-w-bilan2", "344-05", "signes", "Bilan clinique", "single", 6,
    "Pré-éclampsie : signification d’une barre épigastrique ?",
    ["Atteinte hépatique, HELLP possible"],
    ["Capsule de Glisson", "Foie", "Gravité"],
    "Signe de gravité",
    "La douleur épigastrique en barre (signe de Chaussier) traduit une distension de la capsule de Glisson : signe de gravité, évoque un HELLP syndrome ou un hématome sous-capsulaire du foie ; peut précéder une éclampsie.",
    CNGOF_HTA, saisie=unique("+Atteinte hépatique, HELLP possible", "Reflux gastro-œsophagien bénin", "Contraction utérine", "Colique hépatique lithiasique simple")))
C(Carte("pe-w-bilan3", "344-05", "seuils", "Bilan clinique", "single", 6,
    "Pré-éclampsie sévère : pression artérielle systolique ?",
    ["≥ 160 mmHg"],
    ["Sévérité", "Systolique", "Traitement urgent"],
    "Seuil tensionnel",
    "Pré-éclampsie sévère : PAS ≥ 160 et/ou PAD ≥ 110 mmHg, ou atteinte d’organe (neurologique, hépatique, rénale, hématologique, pulmonaire, fœtale). Traitement antihypertenseur urgent (nicardipine, labétalol).",
    CNGOF_HTA, saisie=unique("+≥ 160 mmHg", "≥ 140 mmHg", "≥ 200 mmHg", "≥ 130 mmHg sur une mesure isolée")))
C(Carte("pe-w-comp1", "344-04", "complications", "Complications", "single", 6,
    "HELLP syndrome : trois anomalies biologiques ?",
    ["Hémolyse, cytolyse, thrombopénie"],
    ["Schizocytes", "Transaminases", "Plaquettes"],
    "Acronyme",
    "HELLP : Hemolysis (schizocytes, haptoglobine effondrée, LDH élevées), Elevated Liver enzymes (cytolyse), Low Platelets (thrombopénie). Complication grave de la pré-éclampsie, justifiant le plus souvent l’extraction.",
    CNGOF_HTA, saisie=unique("+Hémolyse, cytolyse, thrombopénie", "Hyperkaliémie, hyponatrémie, acidose", "Anémie, cholestase, hyperleucocytose", "Hypoglycémie, hypocalcémie, polyglobulie")))
C(Carte("pe-w-comp2", "344-04", "complications", "Complications", "single", 6,
    "Pré-éclampsie : complication avec métrorragies noires et utérus de bois ?",
    ["Hématome rétroplacentaire"],
    ["Décollement", "Hypertonie utérine", "Urgence"],
    "Complication obstétricale",
    "Hématome rétroplacentaire : décollement prématuré du placenta normalement inséré ; douleur brutale, métrorragies noirâtres, contracture utérine permanente, souffrance ou mort fœtale, CIVD. Urgence obstétricale.",
    CNGOF, saisie=unique("+Hématome rétroplacentaire", "Placenta prævia", "Rupture prématurée des membranes", "Menace d’accouchement prématuré simple")))
C(Carte("pe-w-comp3", "344-04", "medicaments", "Complications", "single", 6,
    "Éclampsie : traitement de la crise et prévention de la récidive ?",
    ["Sulfate de magnésium"],
    ["Convulsions", "Anticonvulsivant", "Réflexes"],
    "Traitement de référence",
    "Éclampsie (crise convulsive généralisée) : sulfate de magnésium IV (traitement et prévention des récidives ; surveiller réflexes, fréquence respiratoire, diurèse), contrôle tensionnel, extraction fœtale après stabilisation.",
    CNGOF_HTA, saisie=unique("+Sulfate de magnésium", "Phénytoïne", "Diazépam au long cours", "Valproate de sodium intraveineux")))
C(Carte("pe-w-def1", "344-01", "seuils", "Définition", "single", 6,
    "Pré-éclampsie : protéinurie définissant le diagnostic ?",
    ["> 0,3 g/24 h"],
    ["Rapport", "Urines", "Seuil"],
    "Critère rénal",
    "Pré-éclampsie : HTA gravidique (≥ 140/90 mmHg) après 20 SA associée à une protéinurie > 0,3 g/24 h (ou rapport protéinurie/créatininurie > 30 mg/mmol) ou à une atteinte d’organe maternelle ou une dysfonction utéroplacentaire.",
    CNGOF_HTA, saisie=unique("+> 0,3 g/24 h", "> 3 g/24 h", "> 0,03 g/24 h", "Une trace à la bandelette urinaire")))
C(Carte("pe-w-def2", "344-01", "seuils", "Définition", "single", 6,
    "Pré-éclampsie : terme à partir duquel elle peut être diagnostiquée ?",
    ["20 SA"],
    ["Deuxième trimestre", "Placenta", "Chronologie"],
    "Critère temporel",
    "HTA avant 20 SA : HTA chronique (préexistante). Après 20 SA : HTA gravidique, et pré-éclampsie si atteinte d’organe ou protéinurie. Une pré-éclampsie peut se surajouter à une HTA chronique.",
    ISSHP, saisie=unique("+20 SA", "12 SA", "32 SA", "Dès le début de la grossesse")))
C(Carte("pe-w-surv", "344-10", "methodologie", "Surveillance", "single", 6,
    "Pré-éclampsie sous sulfate de magnésium : surveillance clinique clé ?",
    ["Réflexes ostéotendineux"],
    ["Surdosage", "Fréquence respiratoire", "Diurèse"],
    "Toxicité",
    "Surveillance sous sulfate de magnésium : réflexes ostéotendineux (disparition = surdosage), fréquence respiratoire, diurèse, conscience ; antidote : gluconate de calcium. Surveillance maternelle (PA, bilan) et fœtale (RCF, Doppler, biométrie) pluriquotidienne en cas de pré-éclampsie sévère.",
    CNGOF_HTA, saisie=unique("+Réflexes ostéotendineux", "Température", "Glycémie", "Mouvements actifs fœtaux ressentis")))
C(Carte("pe-w-prev", "344-11", "medicaments", "Prévention", "single", 6,
    "Antécédent de pré-éclampsie : traitement préventif pour la grossesse suivante ?",
    ["Aspirine à faible dose"],
    ["Avant 16 SA", "Le soir", "Antiagrégant"],
    "Prévention médicamenteuse",
    "Grossesse suivante après pré-éclampsie : aspirine 100-160 mg/j le soir, débutée avant 16 SA (idéalement 12 SA) jusqu’à 35-36 SA ; surveillance renforcée ; bilan cardiovasculaire et rénal à distance (risque cardiovasculaire accru à long terme).",
    CNGOF_HTA, saisie=unique("+Aspirine à faible dose", "Héparine de bas poids moléculaire", "Supplémentation en calcium", "Antihypertenseur préventif dès la conception")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("pe-x-cl1", "344-05", "signes", "Examen d’une pré-éclampsie", "multi", 5,
    "Pré-éclampsie : modalités de mesure de la pression artérielle ?",
    ["Mesures répétées", "Aux deux bras", "Brassard adapté", "Patiente au repos"],
    ["Technique", "Répétition", "Taille"],
    "Mesure",
    "Examen clinique de la pré-éclampsie : pression artérielle répétée, aux deux bras, avec un brassard adapté, au repos ; recherche de signes fonctionnels (céphalées, troubles visuels, barre épigastrique), ROT, œdèmes et prise de poids rapide, diurèse, bandelette urinaire, hauteur utérine, mouvements actifs fœtaux.",
    CNGOF_HTA, saisie=multiple("+Mesures répétées", "+Aux deux bras", "+Brassard adapté", "+Patiente au repos", "Après un effort", "Mesure unique au bras gauche")))
C(Carte("pe-x-cl2", "344-05", "signes", "Barre épigastrique", "truefalse", 5,
    "Douleur épigastrique en barre au cours d’une pré-éclampsie : vrai ou faux ?",
    ["Vrai"],
    ["Foie", "Capsule", "Imagerie"],
    "Signe de gravité",
    "La douleur épigastrique en barre (signe de Chaussier) traduit une distension de la capsule de Glisson : elle évoque un HELLP syndrome ou un hématome sous-capsulaire du foie. C’est un critère de sévérité qui impose un bilan biologique et une échographie hépatique en urgence.",
    CNGOF_HTA, saisie=vrai_faux("V Elle traduit une distension de la capsule de Glisson | Elle traduit un ulcère gastrique de stress",
                         "V Elle impose une échographie hépatique en urgence | Elle justifie un traitement antiacide simple",
                         "V C’est un critère de sévérité | C’est un signe banal de fin de grossesse")))
C(Carte("pe-x-cl3", "344-05", "signes", "Examen d’une pré-éclampsie", "single", 5,
    "Pré-éclampsie : signe d’examen annonçant une éclampsie ?",
    ["Réflexes ostéotendineux vifs"],
    ["Neurologie", "Marteau", "Hyperexcitabilité"],
    "Prodrome",
    "Des ROT vifs, diffusés, des céphalées et des troubles visuels (phosphènes) annoncent l’éclampsie et imposent un sulfate de magnésium préventif selon la situation.",
    CNGOF_HTA, saisie=unique("+Réflexes ostéotendineux vifs", "Signe de Lasègue", "Abolition du réflexe achilléen", "Myosis bilatéral réactif")))
C(Carte("pe-x-cl4", "344-05", "prises-en-charge", "Pré-éclampsie sévère", "single", 5,
    "Pré-éclampsie, PA à 170/115 mmHg : conduite immédiate ?",
    ["Antihypertenseur IV urgent"],
    ["Seuil 160/110", "AVC", "Nicardipine"],
    "Urgence tensionnelle",
    "Une PA ≥ 160/110 mmHg définit une HTA sévère : traitement antihypertenseur urgent (nicardipine ou labétalol IV) pour prévenir l’AVC maternel, sans faire chuter brutalement la pression (perfusion placentaire).",
    CNGOF_HTA, saisie=unique("+Antihypertenseur IV urgent", "Surveillance à domicile", "Diurétique de l’anse", "IEC per os puis contrôle à une semaine")))
C(Carte("pe-x-co1", "344-04", "complications", "Complications de la pré-éclampsie", "sort", 5,
    "Range chaque complication : maternelle ou fœtale ?",
    ["HELLP syndrome"],
    ["Mère", "Enfant"],
    "Classement",
    "Complications maternelles : éclampsie, HELLP, HRP (décollement prématuré du placenta normalement inséré), OAP, insuffisance rénale, hématome du foie, CIVD, AVC. Complications fœtales : RCIU par insuffisance placentaire, anomalies du rythme cardiaque fœtal, mort fœtale, prématurité induite.",
    CNGOF_HTA, saisie=tri("Maternelle", "Fœtale", a=("HELLP syndrome", "Œdème aigu du poumon", "Hématome du foie"), b=("Retard de croissance intra-utérin", "Anomalies du rythme cardiaque", "Mort fœtale in utero"))))
C(Carte("pe-x-co2", "344-04", "biologie", "HELLP syndrome", "match", 5,
    "HELLP : associe chaque lettre à son anomalie.",
    ["H : hémolyse"],
    ["Acronyme", "Anglais", "Biologie"],
    "Acronyme",
    "HELLP : Hemolysis (haptoglobine effondrée, schizocytes, LDH élevées), Elevated Liver enzymes (cytolyse), Low Platelets (thrombopénie).",
    CNGOF_HTA, saisie=appariement(("Hemolysis", "Haptoglobine effondrée"), ("Elevated Liver enzymes", "Transaminases élevées"), ("Low Platelets", "Thrombopénie"))))
C(Carte("pe-x-co3", "344-04", "complications", "Éclampsie", "truefalse", 5,
    "Éclampsie : vrai ou faux ?",
    ["Vrai"],
    ["Post-partum", "Voies aériennes", "Magnésium"],
    "Particularités",
    "L’éclampsie (crise convulsive généralisée) peut survenir en post-partum. Prise en charge : protection des voies aériennes, sulfate de magnésium, contrôle tensionnel, puis extraction fœtale après stabilisation.",
    CNGOF_HTA, saisie=vrai_faux("V Elle peut survenir en post-partum | Elle s’arrête de survenir après l’accouchement",
                         "V Le sulfate de magnésium traite la crise | Le diazépam au long cours est le traitement de référence",
                         "V Les voies aériennes sont protégées d’abord | L’extraction fœtale précède la protection des voies aériennes")))
C(Carte("pe-x-co4", "344-04", "complications", "Hématome rétroplacentaire", "single", 5,
    "Pré-éclampsie : autre nom de l’hématome rétroplacentaire ?",
    ["Décollement prématuré du placenta"],
    ["Normalement inséré", "Placenta", "Synonyme"],
    "Terminologie",
    "L’hématome rétroplacentaire est le décollement prématuré du placenta normalement inséré (DPPNI) : douleur brutale, contracture utérine, métrorragies noirâtres, souffrance fœtale ; complication classique de la pré-éclampsie.",
    CNGOF_HTA, saisie=unique("+Décollement prématuré du placenta", "Placenta prævia", "Rupture utérine", "Vasa prævia hémorragique au cours du travail")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("pe-y-de1", "344-01", "seuils", "Seuils de la pré-éclampsie", "match", 5,
    "Associez le critère de pré-éclampsie à son seuil.",
    ["PAS : 140 mmHg", "PAD : 90 mmHg", "Protéinurie : 0,3 g/24 h", "Rapport protéinurie/créatininurie : 30 mg/mmol"],
    ["Pression", "Urine", "Terme"],
    "Définition",
    "Pré-éclampsie : HTA gravidique (PAS ≥ 140 et/ou PAD ≥ 90 mmHg) après 20 SA avec protéinurie ≥ 0,3 g/24 h ou rapport protéinurie/créatininurie ≥ 30 mg/mmol.",
    CNGOF_HTA, saisie=appariement(("PAS", "≥ 140 mmHg"), ("PAD", "≥ 90 mmHg"), ("Protéinurie des 24 h", "≥ 0,3 g"), ("Rapport protéinurie/créatininurie", "≥ 30 mg/mmol"))))
C(Carte("pe-y-de2", "344-01", "maladies", "Définition internationale", "truefalse", 6,
    "Définitions internationales de la pré-éclampsie (ISSHP) : vrai ou faux ?",
    ["Vrai"],
    ["International", "Organe", "Placenta"],
    "Définition élargie",
    "Les définitions internationales (ISSHP) retiennent aussi, sans protéinurie, une HTA après 20 SA avec atteinte d’organe maternelle (rein, foie, neurologique, hématologique) ou une dysfonction placentaire (retard de croissance).",
    ISSHP, saisie=vrai_faux("V Une atteinte d’organe peut remplacer la protéinurie | La protéinurie est indispensable au diagnostic",
                            "V Une dysfonction placentaire peut être retenue | Une dysfonction placentaire est hors définition",
                            "V L’HTA doit apparaître après 20 SA | L’HTA doit apparaître avant 12 SA")))
C(Carte("pe-y-de3", "344-01", "maladies", "Pré-éclampsie surajoutée", "single", 5,
    "Hypertendue chronique avec atteinte d’organe nouvelle à 30 SA : diagnostic ?",
    ["Pré-éclampsie surajoutée"],
    ["Antécédent", "Superposition", "Pronostic"],
    "Classification",
    "Chez une patiente hypertendue avant la grossesse, l’apparition d’une protéinurie ou d’une atteinte d’organe après 20 SA définit une pré-éclampsie surajoutée ; le risque est plus élevé et le pronostic plus sévère.",
    CNGOF, saisie=unique("+Pré-éclampsie surajoutée", "HTA gravidique isolée", "HTA chronique simple", "Syndrome néphrotique primitif")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("pe-z-bc1", "344-05", "signes", "Examen de la pré-éclampsie", "truefalse", 5,
    "Examen clinique d’une pré-éclampsie : vrai ou faux ?",
    ["Vrai"],
    ["Poids", "Fœtus", "Magnésium"],
    "Examen",
    "L’examen recherche prise de poids rapide et œdèmes, signes neurologiques, barre épigastrique (HELLP), diurèse, hauteur utérine et mouvements actifs fœtaux ; les signes neurologiques imposent un sulfate de magnésium préventif selon la situation.",
    CNGOF_HTA, saisie=vrai_faux("V Une prise de poids rapide est recherchée | Le poids est sans intérêt",
                                "V Les mouvements actifs fœtaux sont demandés | Le fœtus n’est pas évalué",
                                "V Le sulfate de magnésium prévient l’éclampsie | Le sulfate de magnésium traite l’HTA chronique")))
C(Carte("pe-z-bc2", "344-05", "prises-en-charge", "Baisse tensionnelle", "single", 6,
    "Pré-éclampsie sévère hypertendue : objectif du traitement antihypertenseur ?",
    ["Baisse progressive sans chute brutale"],
    ["Placenta", "Perfusion", "Progressif"],
    "Objectif",
    "On abaisse la pression artérielle sans la faire chuter brutalement, pour préserver la perfusion placentaire (objectif PAS 140-160, PAD 90-105-110 mmHg).",
    CNGOF_HTA, saisie=unique("+Baisse progressive sans chute brutale", "Normalisation immédiate sous 120/80 mmHg en urgence", "Abstention même au-delà de 180", "Baisse de 50 % en 10 minutes")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("pe-h-prv1", "344-09", "medicaments", "Pré-éclampsie : corticoïdes", "single", 5,
    "Pré-éclampsie sévère à 30 SA, extraction prévue : prévention néonatale ?",
    ["Corticothérapie anténatale"],
    ["Poumon", "Prématuré"],
    "Prévention",
    "Prévention des complications : sulfate de magnésium (éclampsie et neuroprotection fœtale avant 32-33 SA), antihypertenseur IV sans chute brutale (nicardipine, labétalol), corticothérapie anténatale avant 34 SA (maladie des membranes hyalines du prématuré) ; diurétiques contre-indiqués sauf OAP.",
    CNGOF, saisie=unique("+Corticothérapie anténatale", "Furosémide IV", "Aspirine à dose antalgique", "Restriction hydrique stricte")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("pe-f-sur1", "344-10", "seuils", "Pré-éclampsie sévère : PA", "single", 5,
    "Pré-éclampsie sévère hospitalisée : fréquence de la mesure de la pression artérielle ?",
    ["Pluriquotidienne"],
    ["Rythme", "Surveillance"],
    "Surveillance maternelle",
    "Surveillance de la pré-éclampsie : PA (pluriquotidienne si sévère), diurèse, poids, signes neurologiques et douloureux, biologie (plaquettes, transaminases, créatinine, protéinurie), RCF ; sous sulfate de magnésium : réflexes ostéotendineux, fréquence respiratoire, conscience, diurèse.",
    CNGOF_HTA, saisie=unique("+Pluriquotidienne", "Hebdomadaire", "Mensuelle", "À l’accouchement")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("pe-e-asp1", "344-11", "medicaments", "Aspirine : modalités", "single", 5,
    "Prévention de la pré-éclampsie : dose et moment de prise de l’aspirine ?",
    ["100 à 160 mg le soir"],
    ["Avant 16 SA", "Faible dose", "Jusqu’à 36 SA"],
    "Modalités",
    "Après une pré-éclampsie : aspirine 100 à 160 mg/j le soir, débutée avant 16 SA, jusqu’à 35-36 SA ; risque cardiovasculaire accru à long terme (suivi tensionnel et métabolique).",
    CNGOF_HTA, saisie=unique("+100 à 160 mg le soir", "500 mg le matin", "1 g trois fois par jour", "75 mg à jeun")))
C(Carte("pe-e-cv1", "344-11", "complications", "Pré-éclampsie : long terme", "single", 4,
    "Antécédent de pré-éclampsie : risque à long terme pour la mère ?",
    ["Cardiovasculaire accru"],
    ["HTA", "Suivi", "Prévention"],
    "Risque",
    "La pré-éclampsie est associée à un risque cardiovasculaire accru à long terme (HTA chronique, maladie coronaire, AVC) : suivi tensionnel et métabolique.",
    ISSHP, saisie=unique("+Cardiovasculaire accru", "Ostéoporose", "Cancer du sein", "Infertilité")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("pe-b-bio1", "344-06", "biologie", "Bilan de prééclampsie", "multiple", 4,
    "Prééclampsie : bilan biologique maternel ?",
    ["Plaquettes", "Haptoglobine", "Transaminases", "Créatinine"],
    ["HELLP", "Hémolyse"],
    "Bilan",
    "Bilan maternel : NFS-plaquettes, haptoglobine, LDH, schizocytes (HELLP), transaminases, créatinine, uricémie, protéinurie (rapport protéinurie/créatininurie ou des 24 heures), groupe-Rhésus, RAI, hémostase. Fœtus : rythme cardiaque fœtal, échographie-Doppler. Le rapport sFlt-1/PlGF a une excellente valeur prédictive négative ; il ne remplace pas la clinique.",
    CNGOF_HTA, saisie=multiple("+Plaquettes", "+Haptoglobine", "+Transaminases", "+Créatinine", "TSH", "Glycémie à jeun")))
C(Carte("pe-b-bio2", "344-06", "biologie", "sFlt-1/PlGF", "single", 4,
    "Rapport sFlt-1/PlGF : principal intérêt ?",
    ["Valeur prédictive négative"],
    ["Angiogenèse", "Exclusion"],
    "Intérêt",
    "Un rapport sFlt-1/PlGF bas (< 38) a une excellente valeur prédictive négative de prééclampsie à court terme ; il ne remplace pas la clinique.",
    ISSHP, saisie=unique("+Valeur prédictive négative", "Diagnostic de HELLP", "Indication de césarienne", "Dépistage au 1er trimestre")))
C(Carte("pe-b-bio3", "344-06", "biologie", "Surveillance fœtale", "single", 5,
    "Prééclampsie : examen fœtal immédiat ?",
    ["Rythme cardiaque fœtal"],
    ["Bien-être", "Doppler"],
    "Fœtus",
    "Évaluation fœtale : rythme cardiaque fœtal, échographie (biométrie, liquide amniotique) et Doppler ombilical.",
    CNGOF, saisie=unique("+Rythme cardiaque fœtal", "Amniocentèse", "IRM fœtale", "Caryotype fœtal")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("pe-n-pec1", "344-08", "prises-en-charge", "Prise en charge de la prééclampsie", "multiple", 5,
    "Prééclampsie sévère : traitements ?",
    ["Antihypertenseur IV", "Sulfate de magnésium", "Corticoïdes si prématurité"],
    ["Neurologique", "Maturation"],
    "Traitements",
    "Prééclampsie sévère : hospitalisation en maternité adaptée, antihypertenseurs IV si PAS ≥ 160 ou PAD ≥ 110 mmHg, sulfate de magnésium si signes neurologiques, corticoïdes avant 34 SA ; seul traitement curatif : naissance, d’emblée si complication maternelle ou fœtale grave, quel que soit le terme.",
    CNGOF_HTA, saisie=multiple("+Antihypertenseur IV", "+Sulfate de magnésium", "+Corticoïdes si prématurité", "Diurétique de l’anse", "Restriction sodée stricte")))
C(Carte("pe-n-pec2", "344-08", "seuils", "Seuil de traitement IV", "single", 5,
    "Prééclampsie : antihypertenseur IV au-delà de ?",
    ["PAS ≥ 160 mmHg"],
    ["Sévère", "Systolique"],
    "Seuil",
    "Antihypertenseurs IV (nicardipine, labétalol) si PAS ≥ 160 ou PAD ≥ 110 mmHg.",
    CNGOF_HTA, saisie=unique("+PAS ≥ 160 mmHg", "PAS ≥ 120 mmHg", "PAS ≥ 200 mmHg", "PAS ≥ 140 mmHg")))
C(Carte("pe-n-pec3", "344-08", "prises-en-charge", "Prééclampsie et naissance", "single", 5,
    "Prééclampsie avec HELLP grave à 28 SA : conduite ?",
    ["Naissance"],
    ["Terme", "Complication"],
    "Décision",
    "La naissance est indiquée d’emblée si complication maternelle ou fœtale grave, quel que soit le terme.",
    CNGOF, saisie=unique("+Naissance", "Repos et surveillance à domicile", "Attendre 34 SA", "Aspirine à forte dose")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("pe-l-fdr1", "344-03", "etiologies", "Facteurs de risque de prééclampsie", "multiple", 3,
    "Prééclampsie : facteurs de risque ?",
    ["Maladie rénale chronique", "Long intervalle entre les grossesses", "Âge supérieur à 40 ans"],
    ["Grossesse", "Placenta"],
    "Facteurs",
    "Incidence de la prééclampsie ≈ 1-2 % des grossesses. Facteurs de risque : antécédent de prééclampsie, primiparité, nouveau partenaire, long intervalle entre les grossesses, âge supérieur à 40 ans, obésité, HTA chronique, maladie rénale chronique, diabète, lupus et SAPL, grossesse multiple, FIV.",
    ISSHP, saisie=multiple("+Maladie rénale chronique", "+Long intervalle entre les grossesses", "+Âge supérieur à 40 ans", "Tabagisme", "Multiparité avec même partenaire")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("pe-a-evo1", "344-02", "mecanismes", "Facteurs angiogéniques de la pré-éclampsie", "unique", 4,
    "Pré-éclampsie : profil angiogénique typique ?",
    ["sFlt-1 élevé, PlGF bas"],
    ["Placenta", "Angiogenèse"],
    "Biomarqueurs",
    "Ischémie placentaire : excès de facteurs anti-angiogéniques (sFlt-1, endogline soluble) et baisse du PlGF, d’où dysfonction endothéliale (HTA, protéinurie) ; des complications peuvent survenir dans les jours suivant l’accouchement.",
    ISSHP, saisie=unique("+sFlt-1 élevé, PlGF bas", "sFlt-1 bas, PlGF élevé", "sFlt-1 et PlGF bas", "sFlt-1 et PlGF élevés")))

# --- couverture 2026-12 (vague 25) ---

# --- couverture 2026-12 (vague 27) ---
C(Carte("pe-s2-prv1", "344-09", "prises-en-charge", "Prééclampsie : prévention des complications", "truefalse", 3,
    "Prévention des complications de la prééclampsie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Tension"],
    "Prévention",
    "Antihypertenseurs pour une PAD autour de 85 à 100 mmHg, sans baisse excessive pour ne pas compromettre la perfusion placentaire ; diurétiques contre-indiqués pendant la grossesse. Sulfate de magnésium (prévention de l’éclampsie, neuroprotection fœtale avant 32-33 SA), corticoïdes avant 34 SA (maladie des membranes hyalines du prématuré). Thromboprophylaxie en post-partum.",
    CNGOF_HTA, saisie=vrai_faux("V Diurétiques contre-indiqués | Diurétiques en première intention", "V Corticoïdes avant 34 SA | Corticoïdes après 37 SA", "V Magnésium : neuroprotection | Magnésium : tocolyse de référence")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("pe-u2-sui1", "344-11", "prises-en-charge", "Grossesse après pré-éclampsie", "truefalse", 3,
    "Grossesse suivante après pré-éclampsie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Prévention", "Placenta"],
    "Récidive",
    "Grossesse suivante après pré-éclampsie : risque de récidive 15 à 25 %. Aspirine 100-160 mg le soir, débutée avant 16 SA (idéalement 12 SA) jusqu’à 36 SA. Surveillance tensionnelle et Doppler renforcés. Bilan de thrombophilie et néphropathie selon la sévérité.",
    CNGOF, saisie=vrai_faux("V Aspirine débutée avant 16 SA | Aspirine débutée au 3e trimestre", "V Récidive 15 à 25 % | Récidive inférieure à 1 %", "V Surveillance tensionnelle renforcée | Surveillance standard suffisante")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("pe-c3-bil1", "344-06", "biologie", "Pré-éclampsie : bilan", "multiple", 2,
    "Pré-éclampsie : examens biologiques maternels ?",
    ["Groupe-Rhésus et RAI", "Haptoglobine", "Protéinurie des 24 heures"],
    ["Grossesse", "HTA"],
    "Examens",
    "Bilan maternel : NFS plaquettes, transaminases, LDH, haptoglobine (HELLP), créatinine, uricémie, protéinurie des 24 heures ou rapport protéinurie/créatininurie, bilan de coagulation, groupe-Rhésus et RAI ; rapport sFlt-1/PlGF (valeur prédictive négative ; il ne remplace pas la clinique) ; évaluation fœtale : RCF, échographie-Doppler.",
    CNGOF, saisie=multiple("+Groupe-Rhésus et RAI", "+Haptoglobine", "+Protéinurie des 24 heures", "Glycémie à jeun", "TSH")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("pe-f3-surv1", "344-10", "biologie", "Prééclampsie : surveillance biologique", "multiple", 2,
    "Prééclampsie : surveillance biologique maternelle ?",
    ["Plaquettes", "Transaminases", "Haptoglobine"],
    ["Grossesse", "HTA"],
    "Surveillance",
    "Surveillance de la prééclampsie : NFS-plaquettes, transaminases, LDH, haptoglobine (HELLP), créatinine, uricémie, protéinurie des 24 h, coagulation si sévère ; fœtale : RCF, échographie avec doppler ; signes de gravité : barre épigastrique, céphalées, troubles visuels.",
    CNGOF_HTA, saisie=multiple("+Plaquettes", "+Transaminases", "+Haptoglobine", "Ferritine", "Vitamine D")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("pe-h3-bil1", "344-06", "biologie", "Prééclampsie : bilan", "multiple", 3,
    "Prééclampsie : examens de première intention ?",
    ["Rapport protéinurie/créatininurie", "Doppler ombilical", "Quantité de liquide amniotique"],
    ["Grossesse", "Tension"],
    "Bilan",
    "Prééclampsie : bilan maternel (NFS-plaquettes, transaminases, créatinine, uricémie, LDH, haptoglobine, rapport protéinurie/créatininurie ou protéinurie des 24 heures) ; évaluation fœtale : échographie (biométrie, liquide amniotique) et Doppler ombilical, rythme cardiaque fœtal ; le bilan ne remplace pas la clinique.",
    CNGOF, saisie=multiple("+Rapport protéinurie/créatininurie", "+Doppler ombilical", "+Quantité de liquide amniotique", "Coronarographie maternelle", "IRM pelvienne")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("pe-l3-sur1", "344-10", "prises-en-charge", "Pré-éclampsie : surveillance", "multiple", 2,
    "Pré-éclampsie : surveillance correcte ?",
    ["Réflexes ostéotendineux sous sulfate de magnésium", "Rythme cardiaque fœtal quotidien", "Plaquettes et transaminases répétées"],
    ["Grossesse", "Tension"],
    "Surveillance",
    "Surveillance maternelle : PA plusieurs fois par jour (pluriquotidienne en cas de pré-éclampsie sévère), signes fonctionnels, diurèse, bilan biologique (plaquettes, transaminases, créatinine, haptoglobine) répété selon la sévérité ; surveillance sous sulfate de magnésium : réflexes ostéotendineux, fréquence respiratoire, diurèse, conscience ; surveillance fœtale : rythme cardiaque fœtal quotidien, biométries, doppler.",
    CNGOF_HTA, saisie=multiple("+Réflexes ostéotendineux sous sulfate de magnésium", "+Rythme cardiaque fœtal quotidien", "+Plaquettes et transaminases répétées", "Glycémie capillaire horaire", "Ferritine quotidienne")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("pe-o3-surv1", "344-10", "prises-en-charge", "Pré-éclampsie : surveillance", "match", 2,
    "Associer chaque élément de surveillance de pré-éclampsie à sa cible",
    ["Appariement"],
    ["Grossesse", "Tension"],
    "Surveillance",
    "Surveillance maternelle : PA plusieurs fois par jour, signes fonctionnels (céphalées, troubles visuels, barre épigastrique), diurèse, poids, protéinurie, bilan biologique (plaquettes, transaminases, créatinine, uricémie, hémolyse) ; surveillance fœtale : mouvements actifs, rythme cardiaque fœtal, croissance et Doppler réguliers, liquide amniotique ; surveillance sous sulfate de magnésium : réflexes ostéotendineux, fréquence respiratoire, diurèse ; pluriquotidienne en cas de pré-éclampsie sévère.",
    CNGOF_HTA, saisie=appariement(("Sulfate de magnésium", "Réflexes ostéotendineux"), ("Bien-être fœtal", "Rythme cardiaque fœtal"), ("Croissance fœtale", "Biométries et Doppler"), ("HELLP", "Plaquettes et transaminases"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("pe-q3-sur1", "344-10", "prises-en-charge", "Pré-éclampsie : rythme de surveillance", "truefalse", 2,
    "Pré-éclampsie hospitalisée : pression artérielle, magnésium, mouvements fœtaux, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Gestation", "Hypertension"],
    "Surveillance",
    "Surveillance de la pré-éclampsie : maternelle (PA plusieurs fois par jour, signes fonctionnels, diurèse, poids, réflexes ostéotendineux et fréquence respiratoire sous sulfate de magnésium, biologie : plaquettes, transaminases, créatinine, protéinurie) et fœtale (mouvements actifs, rythme cardiaque fœtal, échographie de croissance et Doppler).",
    CNGOF_HTA, saisie=vrai_faux("V PA plusieurs fois par jour | PA une fois par semaine", "V Sous magnésium : fréquence respiratoire et réflexes | Sous magnésium : aucune surveillance clinique", "V Mouvements actifs fœtaux surveillés | Mouvements fœtaux sans intérêt")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("pe-r3-sf1", "344-05", "signes", "Pré-éclampsie : signes fonctionnels de sévérité", "multiple", 2,
    "Pré-éclampsie : signes fonctionnels de sévérité à rechercher ?",
    ["Céphalées rebelles", "Phosphènes", "Barre épigastrique", "Oligurie"],
    ["Grossesse", "Hypertension"],
    "Sévérité",
    "Bilan clinique d’une pré-éclampsie : pression artérielle répétée, signes fonctionnels de sévérité (céphalées rebelles, troubles visuels comme les phosphènes, douleur épigastrique en barre, oligurie), réflexes ostéotendineux vifs, œdèmes, protéinurie à la bandelette, hauteur utérine et mouvements fœtaux ; les signes neurologiques imposent un sulfate de magnésium préventif.",
    CNGOF_HTA, saisie=multiple("+Céphalées rebelles", "+Phosphènes", "+Barre épigastrique", "+Oligurie", "Prurit généralisé", "Polyurie")))
C(Carte("pe-r3-hg1", "344-01", "maladies", "Hypertension gravidique : définition", "unique", 2,
    "Hypertension gravidique : définition ?",
    ["HTA isolée apparue après 20 SA"],
    ["Grossesse", "Pression artérielle"],
    "Définition",
    "Hypertension gravidique : HTA (≥ 140/90 mmHg) apparue après 20 SA, isolée, sans protéinurie ni atteinte d’organe ; pré-éclampsie : HTA après 20 SA avec protéinurie ≥ 0,3 g/24 h ou atteinte d’organe ; chez une patiente hypertendue avant la grossesse, la pré-éclampsie est dite surajoutée : le risque est plus élevé et le pronostic plus sévère (retard de croissance).",
    CNGOF_HTA, saisie=unique("+HTA isolée apparue après 20 SA", "HTA connue avant la grossesse", "HTA avec protéinurie ≥ 0,3 g/24 h après 20 SA", "HTA du post-partum uniquement")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("pe-ov4-def1", "344-01", "maladies", "HTA après 20 SA avec protéinurie ≥ 0,3 g/24 h : pré-éclampsie", "unique", 7,
    "À {30-36} SA, PA à {145-155}/{92-100} mmHg, protéinurie à {0,5-1,5} g/j : diagnostic ?",
    ["Pré-éclampsie"],
    ["HTA après 20 SA", "Protéinurie significative"],
    "Protéinurie au-delà de 0,3 g/24 h",
    "Pré-éclampsie : hypertension artérielle (≥ 140/90 mmHg) apparue après 20 SA, associée à une protéinurie ≥ 0,3 g/24 h (ou rapport protéinurie/créatininurie ≥ 30 mg/mmol), ou selon l’ISSHP à une atteinte d’organe maternelle ou à un retentissement fœtal. Sans protéinurie ni atteinte d’organe, il s’agit d’une hypertension gravidique. Rechercher ensuite les critères de sévérité.",
    CNGOF_HTA, saisie=unique("+Pré-éclampsie", "Hypertension gravidique", "HTA chronique", "Pré-éclampsie surajoutée")))
C(Carte("pe-ov4-hg1", "344-01", "maladies", "HTA isolée après 20 SA, sans protéinurie : hypertension gravidique", "unique", 7,
    "À {30-36} SA, PA à {145-155}/{92-100} mmHg, protéinurie négative, bilan normal : diagnostic ?",
    ["Hypertension gravidique"],
    ["HTA isolée après 20 SA", "Sans atteinte d’organe"],
    "Pas de protéinurie",
    "Hypertension apparue après 20 SA, sans protéinurie, sans atteinte d’organe maternelle ni retentissement fœtal : hypertension gravidique. Elle impose une surveillance (pression artérielle, protéinurie, bilan biologique, croissance fœtale), car elle évolue vers une pré-éclampsie dans 15 à 25 % des cas. Une HTA connue avant la grossesse ou découverte avant 20 SA est une HTA chronique.",
    ISSHP, saisie=unique("+Hypertension gravidique", "Pré-éclampsie", "HTA chronique", "Pré-éclampsie surajoutée")))
C(Carte("pe-ov4-hellp1", "344-04", "complications", "Barre épigastrique, hémolyse, cytolyse, thrombopénie : HELLP syndrome", "unique", 7,
    "{32-36} SA, pré-éclampsie, barre épigastrique, hémolyse, cytolyse, plaquettes à {60-90} G/L : complication ?",
    ["HELLP syndrome"],
    ["Atteinte hépatique", "Thrombopénie"],
    "Hémolyse, cytolyse et thrombopénie",
    "Le HELLP syndrome associe hémolyse (LDH élevées, haptoglobine effondrée, schizocytes), cytolyse hépatique et thrombopénie (< 100 G/L) ; la barre épigastrique en est un signe d’appel. Il expose à l’hématome sous-capsulaire du foie, à la CIVD, à l’éclampsie et à l’hématome rétroplacentaire. Il impose une hospitalisation en maternité de niveau adapté et le plus souvent la naissance, après corticothérapie anténatale si l’état le permet avant 34 SA.",
    CNGOF_HTA, saisie=unique("+HELLP syndrome", "Stéatose hépatique aiguë gravidique", "Cholestase gravidique", "Hématome rétroplacentaire")))
C(Carte("pe-ov4-sflt1", "344-06", "biologie", "Rapport sFlt-1/PlGF ≤ 38 : pré-éclampsie très improbable dans la semaine", "unique", 5,
    "{28-34} SA, HTA récente sans protéinurie, rapport sFlt-1/PlGF à {12-30} : interprétation ?",
    ["Pré-éclampsie exclue dans la semaine"],
    ["Seuil de 38", "Valeur prédictive négative"],
    "Rapport bas",
    "Le rapport sFlt-1/PlGF reflète le déséquilibre angiogénique de la pré-éclampsie. Chez une femme suspecte de pré-éclampsie entre 24 et 37 SA, un rapport ≤ 38 a une excellente valeur prédictive négative : la survenue d’une pré-éclampsie dans la semaine suivante est très improbable. Un rapport élevé (au-delà de 85 avant 34 SA) est en faveur du diagnostic ; il ne remplace pas la surveillance clinique.",
    CNGOF_HTA, saisie=unique("+Pré-éclampsie exclue dans la semaine", "Pré-éclampsie confirmée", "Pré-éclampsie sévère probable", "Naissance à programmer dans les 48 heures")))
C(Carte("pe-ov4-ext1", "344-08", "prises-en-charge", "Pré-éclampsie non sévère à partir de 37 SA : naissance programmée", "unique", 7,
    "{37-39} SA, pré-éclampsie sans signe de sévérité : conduite ?",
    ["Déclencher la naissance"],
    ["Terme atteint", "Guérison par la délivrance"],
    "Au-delà de 37 SA",
    "La seule guérison de la pré-éclampsie est la délivrance. Sans signe de sévérité, à partir de 37 SA, la naissance est programmée (déclenchement, voie basse si possible) ; avant 37 SA, une surveillance rapprochée permet de gagner en maturité fœtale. Une pré-éclampsie sévère impose la naissance à partir de 34 SA, et avant 34 SA en cas de complication maternelle ou fœtale grave, après corticothérapie anténatale si possible.",
    CNGOF_HTA, saisie=unique("+Déclencher la naissance", "Surveillance jusqu’à 41 SA", "Corticothérapie anténatale", "Césarienne en urgence")))
C(Carte("pe-ov4-oap1", "344-04", "complications", "Pré-éclampsie sévère et remplissage abondant : œdème aigu du poumon", "unique", 7,
    "{30-34} SA, pré-éclampsie sévère, remplissage abondant, dyspnée, crépitants bilatéraux : complication ?",
    ["Œdème aigu du poumon"],
    ["Fuite capillaire", "Surcharge hydrosodée"],
    "Restriction hydrique recommandée",
    "La pré-éclampsie sévère associe fuite capillaire, hypoalbuminémie et parfois dysfonction cardiaque : un remplissage abondant expose à l’œdème aigu du poumon, d’où la restriction des apports hydriques et la surveillance de la diurèse et de la saturation. Traitement : oxygène, diurétique de l’anse, contrôle tensionnel et discussion de la naissance.",
    CNGOF_HTA, saisie=unique("+Œdème aigu du poumon", "Pneumopathie d’inhalation", "Embolie pulmonaire", "Crise d’asthme")))
C(Carte("pe-ov4-mg1", "344-10", "medicaments", "Surdosage en sulfate de magnésium : gluconate de calcium", "unique", 5,
    "Sous sulfate de magnésium, réflexes abolis, bradypnée : antidote ?",
    ["Gluconate de calcium"],
    ["Surdosage en magnésium", "Arrêt de la perfusion"],
    "Antagoniste du magnésium",
    "Sous sulfate de magnésium, la surveillance clinique repose sur les réflexes ostéotendineux, la fréquence respiratoire, la conscience et la diurèse (élimination rénale). Abolition des réflexes, bradypnée ou troubles de conscience signent un surdosage : arrêt immédiat de la perfusion, magnésémie, et gluconate de calcium intraveineux comme antidote.",
    CNGOF_HTA, saisie=unique("+Gluconate de calcium", "Sulfate de magnésium", "Naloxone", "Flumazénil")))
C(Carte("pe-ov4-rcf1", "344-08", "prises-en-charge", "Pré-éclampsie avec anomalies sévères du rythme cardiaque fœtal : naissance en urgence", "unique", 7,
    "{32-36} SA, pré-éclampsie sévère, décélérations tardives répétées au rythme cardiaque fœtal : conduite ?",
    ["Césarienne en urgence"],
    ["Souffrance fœtale aiguë", "Naissance sans délai"],
    "Anomalies du rythme cardiaque fœtal",
    "Des anomalies sévères du rythme cardiaque fœtal (décélérations tardives répétées, variabilité minime) au cours d’une pré-éclampsie traduisent une hypoxie fœtale : naissance en urgence, le plus souvent par césarienne, sans attendre la fin d’une corticothérapie anténatale. La pré-éclampsie sévère impose aussi la naissance devant une complication maternelle grave (éclampsie, HELLP grave, hématome rétroplacentaire, OAP, HTA incontrôlable).",
    CNGOF, saisie=unique("+Césarienne en urgence", "Corticothérapie anténatale", "Sulfate de magnésium et surveillance", "Déclenchement par ocytocine")))

# --- questions nouvelles v69 ---
C(Carte("v69-344-01", "344-07", "seuils", "Hauteur utérine", "unique", 6,
    "À 28 SA, quelle hauteur utérine attendre ?",
    ["24 cm"],
    ["Mètre ruban", "Terme moins 4"],
    "Croissance fœtale",
    "De 20 à 32 SA environ, la hauteur utérine vaut le terme en SA moins 4 cm ; une valeur plus basse fait chercher un retard de croissance.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+24 cm", "14 cm", "34 cm", "40 cm")))
C(Carte("v69-344-02", "344-07", "prises-en-charge", "Bébé qui bouge moins", "unique", 3,
    "Enceinte de 34 SA, le bébé bouge moins depuis hier : quelle conduite ?",
    ["Consulter le jour même"],
    ["Maternité", "Rythme cardiaque fœtal"],
    "Urgence obstétricale",
    "Une baisse des mouvements impose une consultation sans délai : enregistrement du rythme cardiaque fœtal, tension, bandelette urinaire, échographie.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Consulter le jour même", "Attendre 48 heures", "Boire sucré et dormir", "Attendre le rendez-vous du mois")))
C(Carte("v69-344-03", "344-07", "imagerie", "Mesure qui s’infléchit", "unique", 7,
    "Pré-éclampsie : quelle mesure du fœtus s’infléchit en premier ?",
    ["Périmètre abdominal"],
    ["Réserves du foie", "Retard dysharmonieux"],
    "Tête épargnée",
    "Le fœtus mal nourri épuise le glycogène du foie : le ventre s’amincit d’abord, la tête est protégée par redistribution vers le cerveau.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Périmètre abdominal", "Périmètre crânien", "Longueur du pied", "Clarté nucale")))
C(Carte("v69-344-04", "344-07", "signes", "Peu de liquide", "unique", 6,
    "Pré-éclampsie avec souffrance fœtale chronique : quelle anomalie du liquide amniotique ?",
    ["Oligoamnios"],
    ["Diurèse du fœtus réduite", "Hauteur utérine basse"],
    "Trop peu",
    "Le fœtus redistribue son sang vers le cerveau et urine moins : le liquide diminue, ce qui réduit la hauteur utérine.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Oligoamnios", "Hydramnios", "Liquide sanglant", "Chorioamniotite")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-344-01", "344-01", "biologie", "Pré-éclampsie", "unique", 4,
    "Rapport protéinurie/créatininurie : quel seuil évoque une pré-éclampsie ?",
    ["30 mg/mmol"],
    ["Échantillon urinaire", "Équivaut aux urines de 24 h"],
    "Seuil",
    "≥ 30 mg/mmol équivaut à ≥ 0,3 g/24 h.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+30 mg/mmol", "3 mg/mmol", "100 mg/mmol", "300 mg/mmol")))
C(Carte("v70-344-02", "344-03", "etiologies", "Pré-éclampsie", "unique", 4,
    "Aspirine pendant la grossesse : quel antécédent la justifie surtout ?",
    ["Pré-éclampsie antérieure"],
    ["Risque multiplié par 7", "Avant 16 SA"],
    "Étiologie",
    "Antécédent personnel, SAPL, HTA chronique, diabète, néphropathie.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Pré-éclampsie antérieure", "Césarienne antérieure", "Fausse couche spontanée unique", "Grande multiparité")))
C(Carte("v70-344-03", "344-03", "etiologies", "Pré-éclampsie", "unique", 4,
    "Première grossesse ou suivantes : quel terrain favorise la pré-éclampsie ?",
    ["Primipaternité"],
    ["Exposition au sperme brève", "Nulliparité"],
    "Risque",
    "Nulliparité, nouveau partenaire, courte exposition au sperme.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Primipaternité", "Grossesses rapprochées", "Tabagisme actif", "Groupe O")))
C(Carte("v70-344-04", "344-04", "complications", "Pré-éclampsie", "unique", 4,
    "Femme ayant eu une pré-éclampsie : quel risque à long terme ?",
    ["Maladie cardiovasculaire"],
    ["HTA, coronaropathie", "Suivi à vie"],
    "Complication",
    "Risque doublé d’HTA chronique, d’AVC et de coronaropathie.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Maladie cardiovasculaire", "Cancer du sein", "Hypothyroïdie auto-immune", "Maladie cœliaque")))
C(Carte("v70-344-05", "344-04", "complications", "Pré-éclampsie", "unique", 4,
    "Hématome rétroplacentaire : comment est l’utérus à la palpation ?",
    ["Dur en permanence"],
    ["« De bois »", "Métrorragies noirâtres"],
    "Complication",
    "Contracture permanente, douleur, saignement noir peu abondant.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Dur en permanence", "Mou et indolore", "Contracté par vagues", "Atone")))
C(Carte("v70-344-06", "344-04", "complications", "Pré-éclampsie", "unique", 5,
    "HELLP : quel marqueur prouve l’hémolyse intravasculaire ?",
    ["Schizocytes"],
    ["LDH > 600 UI/L", "Microangiopathie"],
    "Biologie",
    "Schizocytes, haptoglobine basse, LDH élevée.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Schizocytes", "Sphérocytes", "Drépanocytes", "Corps de Heinz")))
C(Carte("v70-344-07", "344-04", "complications", "Pré-éclampsie", "unique", 5,
    "HELLP : quelle complication du foie craindre ?",
    ["Rupture hépatique"],
    ["Hématome sous-capsulaire", "Choc hémorragique"],
    "Repère",
    "Hématome sous-capsulaire rompu : hémopéritoine.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Rupture hépatique", "Cirrhose", "Abcès", "Stéatose simple")))
C(Carte("v70-344-08", "344-05", "signes", "Pré-éclampsie", "unique", 4,
    "Pré-éclampsie : quel signe visuel est un prodrome d’éclampsie ?",
    ["Phosphènes"],
    ["Avec céphalées, acouphènes", "ROT vifs"],
    "Sémiologie",
    "Céphalées, phosphènes, acouphènes, ROT vifs, barre épigastrique.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Phosphènes", "Larmoiement", "Photopsie bleue", "Daltonisme")))
C(Carte("v70-344-09", "344-05", "signes", "Pré-éclampsie", "unique", 5,
    "Pré-éclampsie : sous quelle diurèse parler d’oligurie sévère ?",
    ["20 mL/heure"],
    ["500 mL par 24 h", "Critère de gravité"],
    "Seuil",
    "< 500 mL/24 h ou < 20 mL/h.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+20 mL/heure", "100 mL/heure", "200 mL/heure", "5 mL/heure")))
C(Carte("v70-344-10", "344-07", "imagerie", "Pré-éclampsie", "unique", 5,
    "Doppler ombilical : quelle anomalie traduit une insuffisance placentaire grave ?",
    ["Diastole nulle"],
    ["Résistances", "Reverse flow"],
    "Imagerie",
    "Diastole nulle puis inversée (reverse flow) : risque de mort fœtale.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Diastole nulle", "Systole ample", "Flux continu normal", "Index bas")))
C(Carte("v70-344-11", "344-07", "imagerie", "Pré-éclampsie", "unique", 4,
    "Rythme cardiaque fœtal : quel débit de base est normal ?",
    ["110 à 160/min"],
    ["Variabilité", "Accélérations"],
    "Seuil",
    "Base 110-160, variabilité 6-25, accélérations présentes.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+110 à 160/min", "60 à 100/min", "80 à 110/min", "170 à 200/min")))
C(Carte("v70-344-12", "344-07", "imagerie", "Pré-éclampsie", "unique", 5,
    "Doppler cérébral fœtal vasodilaté : que traduit-il ?",
    ["Redistribution des flux"],
    ["Épargne cérébrale", "Hypoxie"],
    "Imagerie",
    "Le fœtus hypoxique privilégie cerveau, cœur, surrénales.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Redistribution des flux", "Anémie maternelle sévère", "Maturation pulmonaire", "Fin de travail")))
C(Carte("v70-344-13", "344-07", "signes", "Pré-éclampsie", "unique", 4,
    "À partir de quel terme la patiente perçoit-elle les mouvements fœtaux ?",
    ["Vers 20 SA"],
    ["Primipare", "Plus tôt si multipare"],
    "Durée",
    "20-22 SA chez la primipare, 18 SA chez la multipare.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Vers 20 SA", "Vers 8 SA", "Vers 12 SA", "Vers 34 SA")))
C(Carte("v70-344-14", "344-07", "signes", "Pré-éclampsie", "unique", 4,
    "Hauteur utérine : quelle règle de calcul jusqu’à 32 SA ?",
    ["Nombre de semaines moins 4"],
    ["En centimètres", "Mètre ruban"],
    "Sémiologie",
    "HU (cm) = SA − 4 jusqu’à 32 SA, puis + 0,5 cm/semaine.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Nombre de semaines moins 4", "Nombre de semaines plus 4", "Semaines divisées par 2", "Semaines fois 2")))
C(Carte("v70-344-15", "344-07", "complications", "Pré-éclampsie", "unique", 5,
    "Pré-éclampsie : quelle issue fœtale la plus grave ?",
    ["Mort in utero"],
    ["Diminution des mouvements", "Suivi rapproché"],
    "Complication",
    "Mort fœtale, prématurité induite, RCIU.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Mort in utero", "Surdité congénitale", "Polydactylie", "Post-maturité")))
C(Carte("v70-344-16", "344-07", "signes", "Pré-éclampsie", "unique", 4,
    "Retard de croissance fœtal : sous quel percentile le poids estimé est-il petit ?",
    ["10e percentile"],
    ["Sévère sous le 3e", "Biométrie"],
    "Seuil",
    "PAG < 10e percentile ; sévère < 3e.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+10e percentile", "25e percentile", "50e percentile", "90e percentile")))
C(Carte("v70-344-17", "344-09", "medicaments", "Pré-éclampsie", "unique", 4,
    "Aspirine préventive de la pré-éclampsie : avant quel terme débuter ?",
    ["16 SA"],
    ["100 à 160 mg le soir", "Arrêt vers 36 SA"],
    "Délai",
    "Aspirine 100-160 mg/j avant 16 SA chez les femmes à risque.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+16 SA", "24 SA", "30 SA", "34 SA")))
C(Carte("v70-344-18", "344-09", "medicaments", "Pré-éclampsie", "unique", 5,
    "Surdosage en sulfate de magnésium : quel premier signe ?",
    ["Abolition des réflexes"],
    ["Rotuliens", "Gluconate de calcium"],
    "Pharmacologie",
    "ROT abolis, puis dépression respiratoire : gluconate de calcium.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Abolition des réflexes", "Tremblement", "Hypertension artérielle", "Diarrhée")))
C(Carte("v70-344-19", "344-09", "medicaments", "Pré-éclampsie", "unique", 4,
    "Traitement curatif de la pré-éclampsie ?",
    ["Accouchement"],
    ["Placenta en cause", "Selon le terme"],
    "Repère",
    "Seule la délivrance du placenta guérit.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Accouchement", "Repos strict", "Magnésium au long cours", "Aspirine")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-344-20", "344-01", "sante-publique", "Pré-éclampsie", "unique", 5,
    "Quel médicament réduit le risque de pré-éclampsie chez une femme à risque ?",
    ["Aspirine"],
    ["100 à 150 mg le soir", "Avant 16 SA"],
    "Santé publique",
    "Arrêt vers 36 SA ; antécédent vasculaire placentaire surtout.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Aspirine", "Paracétamol", "Fer", "Progestérone")))
C(Carte("v70-344-21", "344-01", "biologie", "Pré-éclampsie", "unique", 7,
    "Quel rapport sanguin aide à écarter une pré-éclampsie imminente ?",
    ["sFlt-1 sur PlGF"],
    ["Facteurs angiogéniques", "Valeur prédictive négative"],
    "Biologie",
    "En dessous de 38, risque faible à une semaine ; il ne remplace pas la clinique.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+sFlt-1 sur PlGF", "ASAT sur ALAT", "Urée sur créatinine", "LDH sur haptoglobine")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-344-22", "344-01", "mecanismes", "Pré-éclampsie", "unique", 7,
    "Pré-éclampsie : quelle anomalie placentaire en est l’origine ?",
    ["Mauvaise invasion des artères spiralées"],
    ["Ischémie puis facteurs anti-angiogéniques", "Dysfonction endothéliale"],
    "Mécanisme",
    "Commence au premier trimestre.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Mauvaise invasion des artères spiralées", "Infection des membranes", "Excès de liquide amniotique", "Insertion vélamenteuse")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-344-23", "344-04", "complications", "Pré-éclampsie", "unique", 7,
    "Pré-éclampsie et céphalées, cécité transitoire et IRM postérieure anormale : quel syndrome ?",
    ["PRES"],
    ["Œdème vasogénique occipital", "Réversible"],
    "Complication",
    "Contrôler la pression.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+PRES", "SCA3", "Névrite optique", "Migraine")))
C(Carte("v70-344-24", "344-04", "complications", "Pré-éclampsie", "unique", 7,
    "Éclampsie : jusqu’à quand peut-elle survenir ?",
    ["Plusieurs jours après l’accouchement"],
    ["Surveillance du post-partum", "Un cas sur trois après la naissance"],
    "Complication",
    "Sulfate de magnésium poursuivi 24 heures.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Plusieurs jours après l’accouchement", "Seulement avant 20 SA", "Uniquement pendant le travail", "Un an après")))
C(Carte("v70-344-25", "344-05", "signes", "Pré-éclampsie", "unique", 7,
    "Pré-éclampsie : quel intervalle respecter pour confirmer une HTA modérée ?",
    ["Deux mesures à 4 heures"],
    ["140/90 ou plus", "Patiente au repos assise"],
    "Sémiologie",
    "160/110 : traiter sans attendre.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Deux mesures à 4 heures", "Une seule mesure", "Deux mesures à un mois", "Trois mesures au même instant")))
C(Carte("v70-344-26", "344-05", "signes", "Pré-éclampsie", "unique", 7,
    "Pré-éclampsie : quel œdème est le plus évocateur ?",
    ["Visage et mains"],
    ["Alliance qui serre", "Apparition brutale"],
    "Sémiologie",
    "Prise de poids supérieure à 1 kg par semaine.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Visage et mains", "Chevilles le soir", "Lombes", "Paupière d’un seul œil")))
C(Carte("v70-344-27", "344-07", "signes", "Pré-éclampsie", "unique", 7,
    "Pré-éclampsie : quel antécédent obstétrical fait craindre un retard de croissance ?",
    ["Petit poids à la naissance"],
    ["Mort fœtale antérieure aussi", "Origine vasculaire"],
    "Sémiologie",
    "Aspirine avant 16 SA.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Petit poids à la naissance", "Jumeaux dizygotes", "Césarienne élective", "Allaitement long")))
C(Carte("v70-344-28", "344-07", "signes", "Pré-éclampsie", "unique", 7,
    "Compter les mouvements fœtaux : quel repère donner à la patiente ?",
    ["Baisse par rapport à l’habitude"],
    ["Consultation sans délai", "Hydratation puis position latérale"],
    "Sémiologie",
    "Aucun seuil universel validé.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Baisse par rapport à l’habitude", "Moins de 100 par heure", "Aucun la nuit", "Un par minute")))
C(Carte("v70-344-29", "344-07", "signes", "Pré-éclampsie", "unique", 7,
    "Pré-éclampsie et métrorragies noirâtres : que craindre pour le fœtus ?",
    ["Hypoxie par décollement"],
    ["Utérus de bois", "Bradycardie au monitoring"],
    "Sémiologie",
    "Césarienne si fœtus vivant viable.",
    ("CNGOF · Référentiel de gynécologie-obstétrique", "https://www.cngof.fr"), saisie=unique("+Hypoxie par décollement", "Infection à streptocoque B", "Post-maturité", "Allo-immunisation D")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-344-30", "344-02", "complications", "Prééclampsie", "unique", 7,
    "Prééclampsie : quel retentissement sur le fœtus ?",
    ["Restriction de croissance"],
    ["Insuffisance placentaire", "Doppler utérin anormal"],
    "Complication",
    "Avec oligoamnios possible.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Restriction de croissance", "Polyhydramnios", "Aucune", "Gémellité")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-344-31", "344-11", "complications", "Prééclampsie", "unique", 7,
    "Prééclampsie avant 34 SA : quel bilan maternel trois mois après ?",
    ["Antiphospholipides et protéinurie"],
    ["Néphropathie à chercher", "Contraception sans estrogène d’abord"],
    "Exploration",
    "Pression artérielle contrôlée.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Antiphospholipides et protéinurie", "Caryotype", "Scanner thoracique", "Sérologies TORCH")))
C(Carte("v71-344-01", "344-08", "medicaments", "Magnésium de l’éclampsie", "unique", 6,
    "Éclampsie : quelle dose de charge de sulfate de magnésium IV ?",
    ["4 g"],
    ["En 20 minutes", "Puis 1 g/h"],
    "Dose",
    "4 g IV en 20 minutes, puis 1 g/h pendant 24 h, sous surveillance des réflexes, de la fréquence respiratoire et de la diurèse.",
    ("SFAR-CNGOF, 2020", "https://sfar.org/prise-en-charge-de-la-patiente-avec-une-pre-eclampsie-severe/"), saisie=unique("+4 g", "400 mg", "20 g", "40 mg")))
C(Carte("v71-344-02", "344-08", "medicaments", "Antihypertenseur de la grossesse", "unique", 5,
    "HTA de la femme enceinte : quels médicaments oraux en première intention ?",
    ["Labétalol ou nifédipine"],
    ["Aussi méthyldopa", "IEC interdits"],
    "Traitement",
    "Labétalol, nifédipine, nicardipine ou alpha-méthyldopa. IEC, ARA2 et aliskirène sont contre-indiqués.",
    ("SFHTA, 2015", "https://www.sfhta.eu/"), saisie=unique("+Labétalol ou nifédipine", "Ramipril ou valsartan", "Aliskirène ou périndopril", "Spironolactone ou furosémide")))
C(Carte("v71-344-03", "344-06", "biologie", "Pré-éclampsie", "unique", 7,
    "Pré-éclampsie, haptoglobine basse : quel examen montre des schizocytes ?",
    ["Frottis sanguin"],
    ["HELLP syndrome", "Hémolyse mécanique"],
    "Examen",
    "Les hématies se fragmentent dans les petits vaisseaux. Leur présence oriente vers un HELLP ou une microangiopathie.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Frottis sanguin", "Myélogramme", "Test de Coombs", "Électrophorèse")))
C(Carte("v71-344-04", "344-06", "biologie", "Pré-éclampsie", "unique", 5,
    "Pré-éclampsie, barre épigastrique : quelles enzymes doser ?",
    ["Transaminases"],
    ["Foie sous tension", "HELLP"],
    "Enzymes",
    "La barre traduit une distension de la capsule hépatique. Avec des plaquettes basses et une hémolyse, c’est un HELLP.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Transaminases", "Phosphatases alcalines", "Amylase", "Aldolase")))
C(Carte("v71-344-05", "344-06", "imagerie", "Doppler utérin", "unique", 7,
    "Pré-éclampsie : quelle anomalie au Doppler des artères utérines ?",
    ["Notch"],
    ["Résistances élevées", "Encoche"],
    "Signe",
    "Cette incisure protodiastolique traduit une mauvaise implantation du placenta. Elle est normale en début de grossesse.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Notch", "Flux inversé permanent", "Anévrisme", "Thrombose")))
C(Carte("v71-344-06", "344-06", "biologie", "Rapport de biomarqueurs", "unique", 8,
    "Rapport sFlt-1/PlGF à 25 : que peut-on affirmer pour la semaine à venir ?",
    ["Prééclampsie exclue"],
    ["Sous 38", "Valeur prédictive négative"],
    "Conclusion",
    "Son atout est de rassurer. Au-dessus de 38, on surveille de près.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Prééclampsie exclue", "Prééclampsie certaine", "Hématome rétroplacentaire", "Accouchement imminent")))
C(Carte("v71-344-07", "344-06", "imagerie", "Bien-être fœtal", "unique", 3,
    "Tension à 170 à 33 SA, protéinurie : quel enregistrement du bébé tout de suite ?",
    ["Rythme cardiaque fœtal"],
    ["Avant le Doppler", "Hématome rétroplacentaire"],
    "Enregistrement",
    "Il cherche une souffrance qui ferait accoucher sans délai.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Rythme cardiaque fœtal", "Échocardiographie fœtale", "Caryotype", "IRM")))
C(Carte("v71-344-08", "344-06", "biologie", "Globules cassés", "unique", 7,
    "HELLP suspecté : quel examen voit les hématies fragmentées ?",
    ["Frottis sanguin"],
    ["Schizocytes", "Microangiopathie"],
    "Examen",
    "Haptoglobine effondrée et LDH élevées complètent l’hémolyse.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Frottis sanguin", "Électrophorèse", "Test de Coombs", "Myélogramme")))
C(Carte("v71-344-09", "344-06", "imagerie", "Artères utérines", "unique", 7,
    "Placentation défectueuse : quelle encoche protodiastolique au Doppler utérin ?",
    ["Notch"],
    ["Résistances élevées", "Deux côtés"],
    "Anomalie",
    "S’il persiste après 24 SA, le risque de prééclampsie et de petit poids augmente.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Notch", "Onde A", "Pic systolique", "Flux porte")))
C(Carte("v71-344-10", "344-06", "biologie", "Rapport angiogénique", "unique", 7,
    "Que permet un rapport sFlt-1/PlGF bas ?",
    ["Écarter une prééclampsie proche"],
    ["Valeur prédictive négative", "Une semaine"],
    "Intérêt",
    "Sous 38, le risque est très faible dans les sept jours.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Écarter une prééclampsie proche", "Confirmer un HELLP", "Dater la grossesse", "Dépister la trisomie")))
C(Carte("v71-344-11", "344-06", "biologie", "Plaquettes et foie", "unique", 5,
    "Quel examen cherche une complication sanguine de la prééclampsie ?",
    ["Plaquettes"],
    ["Avec transaminases et haptoglobine", "HELLP"],
    "Examen",
    "Un taux sous 100 G/L modifie aussi l’anesthésie.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Plaquettes", "Ferritine", "Vitamine B12", "Réticulocytes")))
C(Carte("v71-344-12", "344-06", "imagerie", "Artère du cordon", "unique", 7,
    "Quel aspect de l’artère ombilicale traduit un placenta très malade ?",
    ["Diastole nulle"],
    ["Résistance placentaire", "Retard de croissance"],
    "Anomalie",
    "Le reflux diastolique est plus grave encore.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Diastole nulle", "Diastole élevée", "Pouls rapide", "Veine continue")))
C(Carte("v71-344-13", "344-06", "biologie", "Rapport urinaire", "unique", 4,
    "Quel rapport protéinurie/créatininurie signe une protéinurie en grossesse ?",
    ["30 mg/mmol"],
    ["Équivaut à 0,3 g/24 h", "Sur échantillon"],
    "Seuil",
    "Il dispense du recueil des urines de 24 heures.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+30 mg/mmol", "3 mg/mmol", "10 mg/mmol", "300 mg/mmol")))
C(Carte("v71-344-14", "344-06", "biologie", "HELLP", "unique", 4,
    "HELLP syndrome : quel élément de la NFS s’effondre ?",
    ["Plaquettes"],
    ["Hémolyse", "Cytolyse hépatique"],
    "Élément",
    "Sous 50 G/L, la rachianesthésie est contre-indiquée.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Plaquettes", "Lymphocytes", "Éosinophiles", "Réticulocytes")))
C(Carte("v71-344-15", "344-06", "methodologie", "Test rassurant", "unique", 5,
    "Quel indice dit qu’un test normal écarte vraiment la maladie ?",
    ["Valeur prédictive négative"],
    ["Dépend de la fréquence", "Part de non-malades"],
    "Indice",
    "Le rapport sFlt-1/PlGF bas rassure pour une semaine.",
    ("SFAR-CNGOF 2020 · Prise en charge de la pré-éclampsie", "https://www.cngof.fr"), saisie=unique("+Valeur prédictive négative", "Valeur prédictive positive", "Spécificité", "Prévalence")))
