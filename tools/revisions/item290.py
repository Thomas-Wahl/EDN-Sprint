"""Item 290 · Épidémiologie, facteurs de risque, prévention et dépistage des cancers."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

INCA = ("INCa · Panorama des cancers en France (2024)", "https://www.e-cancer.fr")
SPF = ("Santé publique France-Francim-HCL · Estimations nationales de l’incidence des cancers (2023)", "https://www.santepubliquefrance.fr")
CIRC = ("CIRC · Cancers attribuables aux modes de vie et à l’environnement en France (2018)", "https://www.iarc.who.int")
HAS_CCR = ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr")
HAS_SEIN = ("HAS · Dépistage du cancer du sein en France", "https://www.has-sante.fr")
HAS_COL = ("HAS · Dépistage du cancer du col par test HPV (2019)", "https://www.has-sante.fr")
HAS_PROST = ("HAS · Dépistage du cancer de la prostate", "https://www.has-sante.fr")
OMS = ("OMS · Principes et pratique du dépistage (Wilson et Jungner, 1968)", "https://www.who.int")
HAS_HPV = ("HAS · Vaccination HPV, rattrapage jusqu’à 26 ans (2025)", "https://www.has-sante.fr")

LOT = Lot(items=[290], theme={290: "prevention"}, icone={290: "study"}, etiquette={290: "Cancers : épidémiologie"})
C = LOT.cartes.append

C(Carte("kepi-methodes", "290-01", "methodologie", "Estimation des indicateurs", "match", 4,
    "Associe chaque indicateur à sa source principale en France",
    ["Mortalité : certificats de décès (CépiDc)"],
    ["Registres et modélisation", "Incidence nationale estimée"],
    "Sources",
    "Mortalité : certificats de décès analysés par le CépiDc-Inserm (exhaustive). Incidence : observée par les registres (environ un cinquième de la population), estimée au niveau national par modélisation. Prévalence : estimée à partir de l’incidence et de la survie.",
    SPF, saisie=appariement(("Mortalité", "Certificats de décès"), ("Incidence nationale", "Registres et modélisation"), ("Prévalence", "Incidence et survie"))))
C(Carte("kepi-registres", "290-02", "sante-publique", "Registres de cancers", "truefalse", 4,
    "Vrai ou faux sur les registres des cancers en France",
    ["Couvrent environ un cinquième de la population"],
    ["Réseau Francim", "Généraux ou spécialisés"],
    "Registres",
    "Les registres (réseau Francim), généraux ou spécialisés, recensent de façon exhaustive les nouveaux cas dans un territoire ; ils couvrent environ 20 à 25 % de la population et servent à estimer l’incidence nationale et la survie.",
    SPF, saisie=vrai_faux("V Les registres couvrent environ un cinquième de la population | Les registres couvrent l’ensemble de la population", "F Un registre national exhaustif couvre toute la France | Les registres ne couvrent qu’une partie du territoire",
                          "V Il existe des registres spécialisés | Il n’existe pas de registre spécialisé", "V Ils permettent d’estimer la survie | Ils ne permettent pas d’estimer la survie")))
C(Carte("kepi-incid", "290-03", "sante-publique", "Incidence et mortalité des cancers", "truefalse", 2,
    "Vrai ou faux sur les cancers en France",
    ["Environ 430 000 nouveaux cas par an"],
    ["Incidence en hausse, mortalité standardisée en baisse", "Première cause de décès chez l’homme"],
    "Tendances",
    "Environ 430 000 nouveaux cas en 2023 (55 % chez l’homme) et environ 157 000 décès par an. Le cancer est la première cause de décès chez l’homme et la deuxième chez la femme. Le nombre de cas augmente (vieillissement, croissance), la mortalité standardisée diminue.",
    SPF, saisie=vrai_faux("V Environ 430 000 nouveaux cas par an | Environ 43 000 nouveaux cas par an", "V Le cancer est la première cause de décès chez l’homme | Le cancer est une cause rare de décès chez l’homme",
                          "F La mortalité standardisée augmente | La mortalité standardisée diminue", "V L’incidence augmente avec le vieillissement | L’incidence diminue avec le vieillissement")))
C(Carte("kepi-freq", "290-04", "sante-publique", "Cancers les plus fréquents", "match", 2,
    "Associe chaque rang au cancer correspondant",
    ["Homme : prostate ; femme : sein"],
    ["Incidence", "Mortalité : poumon en tête"],
    "Classement",
    "Homme : prostate, poumon, côlon-rectum. Femme : sein, côlon-rectum, poumon. Mortalité tous sexes : poumon en tête, puis côlon-rectum, puis sein et pancréas.",
    INCA, saisie=appariement(("Plus fréquent chez l’homme", "Prostate"), ("Plus fréquent chez la femme", "Sein"), ("Première cause de décès par cancer", "Poumon"))))
C(Carte("kepi-freq2", "290-04", "sante-publique", "Mortalité par cancer", "order", 3,
    "Ordonne ces cancers selon leur nombre de décès annuels",
    ["Poumon, côlon-rectum, sein, prostate"],
    ["Tous sexes", "Pancréas en hausse"],
    "Décès",
    "Décès annuels approximatifs : poumon environ 33 000, côlon-rectum environ 17 000, sein environ 12 000, prostate environ 9 000. Le cancer du pancréas progresse et rejoint le sein.",
    INCA, saisie=ordre("Poumon", "Côlon-rectum", "Sein", "Prostate")))
C(Carte("kepi-sein", "290-05", "sante-publique", "Épidémiologie du cancer du sein", "match", 3,
    "Associe chaque indicateur du cancer du sein à sa valeur",
    ["Environ 61 000 cas par an"],
    ["Premier cancer de la femme", "Bon pronostic global"],
    "Sein",
    "Cancer du sein : environ 61 000 nouveaux cas par an, environ 12 000 décès, survie nette à 5 ans de l’ordre de 88 % ; première cause de décès par cancer chez la femme. La prévalence est élevée (bon pronostic).",
    INCA, saisie=appariement(("Nouveaux cas par an", "Environ 61 000"), ("Décès par an", "Environ 12 000"), ("Survie nette à 5 ans", "Environ 88 %"))))
C(Carte("kepi-prostate", "290-06", "sante-publique", "Épidémiologie du cancer de la prostate", "truefalse", 3,
    "Vrai ou faux sur l’épidémiologie du cancer de la prostate",
    ["Cancer le plus fréquent de l’homme, survie élevée"],
    ["Environ 60 000 cas", "Environ 9 000 décès"],
    "Prostate",
    "Cancer de la prostate : environ 60 000 nouveaux cas par an, environ 9 000 décès, survie nette à 5 ans supérieure à 90 % ; l’incidence dépend fortement des pratiques de dosage du PSA. Prévalence élevée.",
    INCA, saisie=vrai_faux("V C’est le cancer le plus fréquent de l’homme | C’est un cancer rare chez l’homme", "V L’incidence dépend des pratiques de dosage du PSA | L’incidence ne dépend pas des pratiques de dosage du PSA",
                           "F C’est la première cause de décès par cancer chez l’homme | Le cancer du poumon est la première cause de décès par cancer chez l’homme", "V La survie à 5 ans dépasse 90 % | La survie à 5 ans est inférieure à 20 %")))
C(Carte("kepi-ccr", "290-07", "sante-publique", "Épidémiologie du cancer colorectal", "truefalse", 3,
    "Vrai ou faux sur l’épidémiologie du cancer colorectal",
    ["Deuxième cause de décès par cancer"],
    ["Environ 47 000 cas", "Survie à 5 ans environ 63 %"],
    "Côlon-rectum",
    "Cancer colorectal : environ 47 000 nouveaux cas par an, environ 17 000 décès (deuxième cause de décès par cancer), survie nette à 5 ans d’environ 63 %, bien meilleure aux stades précoces, d’où le dépistage.",
    INCA, saisie=vrai_faux("V C’est la deuxième cause de décès par cancer | C’est une cause rare de décès par cancer", "V Le pronostic dépend fortement du stade | Le pronostic ne dépend pas du stade", "F Il touche surtout les moins de 40 ans | Il touche surtout les plus de 50 ans",
                           "V Il fait l’objet d’un dépistage organisé | Il n’a pas de dépistage organisé")))
C(Carte("kepi-poumon", "290-08", "sante-publique", "Épidémiologie du cancer du poumon", "truefalse", 2,
    "Vrai ou faux sur l’épidémiologie du cancer du poumon",
    ["Première cause de décès par cancer"],
    ["Hausse chez la femme", "Survie à 5 ans d’environ 20 %"],
    "Poumon",
    "Cancer du poumon : environ 53 000 nouveaux cas par an, environ 33 000 décès (première cause de décès par cancer), survie nette à 5 ans d’environ 20 %. L’incidence baisse chez l’homme et augmente nettement chez la femme (tabagisme).",
    INCA, saisie=vrai_faux("V C’est la première cause de décès par cancer | C’est une cause rare de décès par cancer", "V Son incidence augmente chez la femme | Son incidence diminue chez la femme", "F Sa survie à 5 ans dépasse 60 % | Sa survie à 5 ans est inférieure à 25 %",
                           "V Le tabac en est la cause principale | Le tabac n’en est pas la cause principale")))
C(Carte("kepi-ra", "290-09", "methodologie", "Risque attribuable et niveaux de risque", "match", 3,
    "Risque et dépistage des cancers : associe chaque notion à sa définition",
    ["Fraction attribuable : part des cas due au facteur"],
    ["Trois niveaux de risque", "Moyen, élevé, très élevé"],
    "Risque",
    "Fraction (risque) attribuable : proportion des cas qui seraient évités si le facteur disparaissait. Niveaux de risque : moyen (population générale selon l’âge), élevé (antécédent personnel ou familial, maladie favorisante), très élevé (prédisposition génétique) ; ils déterminent la stratégie de dépistage.",
    HAS_CCR, saisie=appariement(("Part des cas évitables sans le facteur", "Fraction attribuable"), ("Population générale de 50 à 74 ans", "Risque moyen"),
                                ("Parent au premier degré atteint avant 65 ans", "Risque élevé"), ("Syndrome de Lynch", "Risque très élevé"))))
C(Carte("kepi-fdr", "290-10", "etiologies", "Principaux facteurs de risque de cancer", "order", 2,
    "Ordonne les facteurs selon la part des cancers attribuables en France",
    ["Tabac, alcool, alimentation et surpoids"],
    ["Environ 40 % des cancers évitables", "CIRC 2018"],
    "Évitables",
    "Environ 40 % des cancers sont attribuables à des facteurs modifiables : tabac (≈ 20 %), alcool (≈ 8 %), alimentation déséquilibrée et surpoids (≈ 5 % chacun), agents infectieux (≈ 4 %), expositions professionnelles (≈ 4 %), UV (≈ 3 %), sédentarité.",
    CIRC, saisie=ordre("Tabac", "Alcool", "Surpoids et obésité", "Rayonnements UV"),
    precisions=[P("Part des cancers attribuables à des facteurs modifiables ?", ["40 %", "Environ 40 %", "41 %"])]))
C(Carte("kepi-fdr2", "290-11", "etiologies", "Types de facteurs de risque", "sort", 2,
    "Range chaque facteur : comportemental ou environnemental et professionnel ?",
    ["Comportemental : tabac, alcool ; professionnel : amiante"],
    ["Hiérarchiser", "Génétique : 5 à 10 %"],
    "Origine",
    "Comportementaux : tabac, alcool, alimentation, surpoids, sédentarité. Environnementaux et professionnels : amiante, radon, UV, benzène, poussières de bois, pollution. Infectieux : HPV, VHB, VHC, Helicobacter pylori. Génétiques : 5 à 10 % des cancers.",
    CIRC, saisie=tri("Comportemental", "Environnemental ou professionnel", a=["Tabagisme", "Consommation d’alcool", "Sédentarité"],
                     b=["Amiante", "Radon", "Benzène"])))
C(Carte("kepi-gen", "290-12", "etiologies", "Prédispositions génétiques", "match", 3,
    "Associe chaque syndrome à ses cancers",
    ["BRCA : sein et ovaire"],
    ["Consultation d’oncogénétique", "Transmission autosomique dominante"],
    "Génétique",
    "BRCA1 et BRCA2 : sein, ovaire, prostate, pancréas. Syndrome de Lynch (gènes MMR) : côlon, endomètre, ovaire, voies urinaires. Polypose adénomateuse familiale (APC) : polypose colique. Li-Fraumeni (TP53) : sarcomes, sein précoce, tumeurs cérébrales.",
    INCA, saisie=appariement(("BRCA1", "Sein et ovaire"), ("Syndrome de Lynch", "Côlon et endomètre"), ("Gène APC", "Polypose colique"), ("TP53", "Sarcomes et sein très précoce"))))
C(Carte("kepi-gyn", "290-13", "etiologies", "Facteurs de risque des cancers gynécologiques", "match", 3,
    "Associe chaque facteur de risque au cancer gynécologique",
    ["HPV : col ; œstrogènes seuls : endomètre"],
    ["Hormonaux", "Protection par la contraception orale pour l’ovaire"],
    "Gynécologie",
    "Col : HPV oncogènes, tabac, immunodépression. Endomètre : obésité, œstrogènes non opposés, tamoxifène, diabète, nulliparité, syndrome de Lynch. Ovaire : BRCA, Lynch, âge, nulliparité (la contraception orale protège). Sein : âge, BRCA, antécédent, exposition hormonale, alcool.",
    INCA, saisie=appariement(("HPV 16", "Col de l’utérus"), ("Tamoxifène", "Endomètre"), ("BRCA1", "Ovaire"), ("Traitement hormonal de la ménopause combiné", "Sein"))))
C(Carte("kepi-ccr-fdr", "290-14", "etiologies", "Niveaux de risque du cancer colorectal", "match", 2,
    "Associe chaque situation au niveau de risque colorectal",
    ["Lynch : très élevé"],
    ["Stratégie de dépistage", "Coloscopie si élevé"],
    "Niveaux",
    "Risque moyen : 50-74 ans sans antécédent (test immunologique). Risque élevé : antécédent personnel d’adénome ou de cancer, parent au premier degré atteint avant 65 ans, MICI étendue ancienne (coloscopie). Risque très élevé : Lynch, polypose (oncogénétique, coloscopies rapprochées). Autres facteurs : viande rouge, charcuterie, alcool, tabac, obésité, sédentarité.",
    HAS_CCR, saisie=appariement(("55 ans sans antécédent", "Risque moyen"), ("Père opéré d’un cancer du côlon à 58 ans", "Risque élevé"),
                                ("Rectocolite hémorragique étendue depuis 15 ans", "Risque élevé (MICI)"), ("Mutation MLH1", "Risque très élevé"))))
C(Carte("kepi-prost-fdr", "290-15", "etiologies", "Facteurs de risque du cancer de la prostate", "multi", 2,
    "Facteurs de risque du cancer de la prostate ?",
    ["Âge, origine afro-antillaise, antécédents familiaux, BRCA2"],
    ["Peu de facteurs modifiables", "Chlordécone discuté"],
    "Prostate",
    "Facteurs de risque reconnus : âge, origine africaine ou antillaise, antécédents familiaux (au moins deux parents au premier degré ou un parent jeune), mutation BRCA2. Le chlordécone aux Antilles est un facteur discuté.",
    HAS_PROST, saisie=multiple("+Âge", "+Origine antillaise", "+Antécédents familiaux", "+Mutation BRCA2", "Vasectomie", "Activité sexuelle fréquente")))
C(Carte("kepi-sein-fdr", "290-16", "etiologies", "Niveaux de risque du cancer du sein", "match", 3,
    "Associe chaque situation au niveau de risque mammaire",
    ["BRCA1 : très élevé"],
    ["Stratégie de dépistage", "Score d’Eisinger"],
    "Niveaux",
    "Risque moyen : femme de 50 à 74 ans sans antécédent (dépistage organisé). Risque élevé : antécédent personnel de cancer du sein ou de lésion atypique, irradiation thoracique (lymphome), antécédents familiaux sans mutation. Risque très élevé : mutation BRCA1 ou 2 (IRM annuelle dès 30 ans). Autres facteurs : exposition hormonale longue, nulliparité, alcool, obésité après la ménopause.",
    HAS_SEIN, saisie=appariement(("Femme de 55 ans sans antécédent", "Risque moyen"), ("Irradiation thoracique pour lymphome à 20 ans", "Risque élevé"), ("Mutation BRCA2", "Risque très élevé"))))
C(Carte("kepi-poumon-fdr", "290-17", "etiologies", "Facteurs de risque du cancer du poumon", "multi", 1,
    "Facteurs de risque du cancer bronchique ?",
    ["Tabac, amiante, radon, tabagisme passif"],
    ["85 % liés au tabac", "Expositions professionnelles"],
    "Tabac",
    "Le tabac explique environ 85 % des cancers bronchiques (risque lié surtout à la durée). Autres : tabagisme passif, radon (deuxième cause), amiante, silice, HAP, chrome, nickel, arsenic, gaz d’échappement diesel, pollution atmosphérique, antécédent d’irradiation.",
    INCA, saisie=multiple("+Tabagisme actif", "+Radon", "+Amiante", "+Tabagisme passif", "Consommation de café", "Pratique de la natation")))
C(Carte("kepi-pro", "290-18", "etiologies", "Cancers professionnels respiratoires", "match", 3,
    "Associe chaque exposition professionnelle au cancer",
    ["Amiante : mésothéliome"],
    ["Maladie professionnelle", "Tableaux du régime général"],
    "Professionnel",
    "Amiante : mésothéliome (quasi spécifique) et cancer bronchique (tableaux 30 et 30 bis). Poussières de bois : adénocarcinome de l’ethmoïde. Silice cristalline, chrome, nickel, HAP, arsenic, diesel : cancer bronchique. Rechercher systématiquement les expositions pour la déclaration en maladie professionnelle.",
    INCA, saisie=appariement(("Amiante", "Mésothéliome pleural"), ("Poussières de bois", "Adénocarcinome de l’ethmoïde"), ("Silice cristalline", "Cancer bronchique"))))
C(Carte("kepi-mode", "290-19", "etiologies", "Facteurs liés au mode de vie", "match", 2,
    "Associe chaque facteur au cancer dont il augmente le risque",
    ["Alcool : voies aérodigestives, sein, foie"],
    ["Pas de dose sans risque", "Fibres protectrices"],
    "Mode de vie",
    "Alcool (sans seuil sans risque) : bouche, pharynx, larynx, œsophage, foie, côlon-rectum, sein. Surpoids et obésité : endomètre, œsophage (adénocarcinome), rein, côlon, sein après la ménopause. Sédentarité et régime pauvre en fibres, riche en viande rouge et charcuterie : côlon-rectum. Tabac : poumon, ORL, vessie, pancréas, rein.",
    CIRC, saisie=appariement(("Alcool chez la femme", "Cancer du sein"), ("Obésité", "Cancer de l’endomètre"), ("Charcuterie", "Cancer colorectal"), ("Tabac", "Cancer de la vessie"))))
C(Carte("kepi-prev", "290-20", "sante-publique", "Niveaux de prévention", "match", 1,
    "Associe chaque action au niveau de prévention",
    ["Vaccination HPV : primaire"],
    ["Avant, pendant, après la maladie", "OMS"],
    "Prévention",
    "Primaire : éviter l’apparition de la maladie (vaccination, arrêt du tabac) ; réduit l’incidence. Secondaire : détecter tôt (dépistage) ; réduit la prévalence et la gravité. Tertiaire : réduire les complications, rechutes et séquelles (rééducation, suivi).",
    INCA, saisie=appariement(("Vaccination HPV", "Primaire"), ("Mammographie de dépistage", "Secondaire"), ("Rééducation après mastectomie", "Tertiaire"), ("Arrêt du tabac", "Primaire avant la maladie"))))
C(Carte("kepi-hpv", "290-21", "germes", "HPV oncogènes", "multi", 3,
    "Types d’HPV à haut risque oncogène ?",
    ["16 et 18 principalement, aussi 31, 33, 45, 52, 58"],
    ["70 % des cancers du col : 16 et 18", "6 et 11 : condylomes"],
    "Haut risque",
    "HPV à haut risque : 16 et 18 (environ 70 % des cancers du col), puis 31, 33, 45, 52, 58, couverts par le vaccin nonavalent. Les HPV 6 et 11 donnent des condylomes.",
    HAS_HPV, saisie=multiple("+HPV 16", "+HPV 18", "+HPV 31", "HPV 6", "HPV 11")))
C(Carte("kepi-prevpop", "290-22", "sante-publique", "Prévention selon la population", "match", 3,
    "Associe chaque action au type de prévention selon la population",
    ["Toute la population : universelle"],
    ["Gordon", "Ciblée sur des facteurs individuels"],
    "Population",
    "Universelle : toute la population (campagne contre le tabac). Sélective : sous-groupe à risque (femmes de 50 à 74 ans, HSH). Ciblée (indiquée) : personnes ayant des facteurs de risque individuels ou des signes précoces (porteuses BRCA).",
    INCA, saisie=appariement(("Campagne nationale contre le tabac", "Universelle"), ("Dépistage organisé des femmes de 50 à 74 ans", "Sélective"), ("IRM annuelle d’une porteuse BRCA1", "Ciblée"))))
C(Carte("kepi-col-prev", "290-23", "prises-en-charge", "Prévention primaire du cancer du col", "multi", 2,
    "Mesures de prévention primaire du cancer du col ?",
    ["Vaccination HPV, préservatif, arrêt du tabac"],
    ["Avant les premiers rapports", "Rattrapage jusqu’à 26 ans"],
    "Primaire",
    "Prévention primaire : vaccination HPV des filles et garçons de 11 à 14 ans, rattrapage jusqu’à 26 ans révolus (2025) ; préservatif (protection partielle) ; arrêt du tabac. Le dépistage par test HPV est une prévention secondaire.",
    HAS_HPV, saisie=multiple("+Vaccination HPV", "+Préservatif", "+Arrêt du tabac", "Test HPV à 30 ans", "Conisation")))
C(Carte("kepi-depist", "290-24", "sante-publique", "Définition du dépistage", "truefalse", 2,
    "Vrai ou faux sur le dépistage des cancers",
    ["Population asymptomatique ; test non diagnostique"],
    ["Organisé ou individuel", "Faux positifs"],
    "Définition",
    "Dépister : identifier dans une population asymptomatique une maladie à un stade précoce par un test simple ; un test positif doit être confirmé par un examen diagnostique. Le dépistage est organisé (invitation, contrôle qualité) ou individuel (à l’initiative du médecin). Il comporte des risques : faux positifs, surdiagnostic.",
    OMS, saisie=vrai_faux("V Un test de dépistage positif doit être confirmé | Un test de dépistage positif vaut diagnostic", "V Le dépistage s’adresse à des personnes asymptomatiques | Le dépistage s’adresse à des personnes symptomatiques",
                          "F Le dépistage est sans risque | Le dépistage comporte des risques", "V Le surdiagnostic est un effet indésirable du dépistage | Le surdiagnostic est impossible en dépistage")))
C(Carte("kepi-cond", "290-25", "sante-publique", "Conditions d’un dépistage organisé", "multi", 2,
    "Conditions pour organiser un dépistage (Wilson et Jungner) ?",
    ["Maladie fréquente et grave, phase préclinique, test fiable, traitement efficace"],
    ["Rapport coût-efficacité", "Bénéfice supérieur aux risques"],
    "Critères",
    "Critères : problème de santé important, histoire naturelle connue avec phase préclinique détectable, test simple, fiable, acceptable, traitement plus efficace à un stade précoce, structures de prise en charge, coût et rapport bénéfice-risque acceptables.",
    OMS, saisie=multiple("+Maladie fréquente ou grave", "+Phase préclinique détectable", "+Test acceptable et fiable", "+Traitement plus efficace tôt", "Maladie rare sans traitement", "Test invasif et coûteux")))
C(Carte("kepi-sein-dep", "290-26", "prises-en-charge", "Dépistage organisé du cancer du sein", "multi", 1,
    "Modalités du dépistage organisé du cancer du sein ?",
    ["Femmes de 50 à 74 ans, mammographie tous les 2 ans, double lecture"],
    ["Médecin traitant", "Gratuit"],
    "Sein",
    "Femmes de 50 à 74 ans à risque moyen : mammographie bilatérale (deux incidences) et examen clinique des seins tous les 2 ans, double lecture des clichés normaux, prise en charge à 100 %. Risque élevé ou très élevé : suivi individuel adapté (IRM dès 30 ans pour les porteuses BRCA).",
    HAS_SEIN, saisie=multiple("+De 50 à 74 ans", "+Tous les 2 ans", "+Double lecture", "+Examen clinique des seins", "Échographie annuelle", "De 40 à 49 ans")))
C(Carte("kepi-ccr-dep", "290-27", "prises-en-charge", "Dépistage du cancer colorectal", "multi", 1,
    "Modalités du dépistage organisé du cancer colorectal ?",
    ["50 à 74 ans, test immunologique fécal tous les 2 ans"],
    ["Exploration endoscopique ensuite", "Hors population à risque élevé"],
    "Côlon",
    "Risque moyen, 50 à 74 ans : test immunologique fécal tous les 2 ans, coloscopie si positif. Risque élevé : coloscopie (dès 45 ans ou 10 ans avant l’âge du cas index). Risque très élevé : consultation d’oncogénétique et coloscopies rapprochées.",
    HAS_CCR, saisie=multiple("+Test immunologique fécal", "+Tous les 2 ans", "+De 50 à 74 ans", "+Coloscopie si test positif", "Test au gaïac annuel", "De 40 à 60 ans")))
C(Carte("kepi-col-dep", "290-28", "prises-en-charge", "Dépistage du cancer du col", "sort", 2,
    "Dépistage du col : ancienne règle ou règle actuelle ?",
    ["Actuelle : test HPV tous les 5 ans de 30 à 65 ans"],
    ["HAS 2019", "Programme organisé depuis 2018"],
    "Ancienne ou actuelle",
    "Règle actuelle (HAS 2019) : de 25 à 29 ans, cytologie (deux à 1 an d’intervalle puis à 3 ans) ; de 30 à 65 ans, test HPV à haut risque tous les 5 ans, auto-prélèvement possible. Ancienne règle : frottis cytologique tous les 3 ans de 25 à 65 ans. Le dépistage du cancer de la prostate n’est pas organisé (seul point stable entre HAS et AFU).",
    HAS_COL, saisie=tri("Ancienne règle", "Règle actuelle", a=["Frottis tous les 3 ans jusqu’à 65 ans", "Premier frottis à 21 ans"],
                        b=["Test HPV tous les 5 ans dès 30 ans", "Cytologie de 25 à 29 ans", "Auto-prélèvement vaginal possible"])))

LOT.combos += [
    ("Chiffres clés", ["kepi-incid", "kepi-freq", "kepi-freq2", "kepi-sein", "kepi-poumon"]),
    ("Facteurs de risque", ["kepi-fdr", "kepi-fdr2", "kepi-ra", "kepi-gen", "kepi-poumon-fdr"]),
    ("Dépistages", ["kepi-depist", "kepi-sein-dep", "kepi-ccr-dep", "kepi-col-dep", "kepi-prev"]),
]

# --- variantes 2026-12 ---
C(Carte("kepi-w-ra", "290-09", "sante-publique", "Risque attribuable", "single", 6,
    "Fraction de cancers attribuable à un facteur : définition ?",
    ["Part des cas évitables sans ce facteur"],
    ["Population", "Exposition", "Prévention"],
    "Notion épidémiologique",
    "Fraction attribuable : proportion des cas d’une maladie dans la population qui serait évitée si l’exposition au facteur était supprimée ; dépend du risque relatif et de la prévalence de l’exposition.",
    CIRC, saisie=unique("+Part des cas évitables sans ce facteur", "Risque relatif chez les exposés", "Incidence chez les non-exposés", "Nombre total de décès par cancer en un an")))
C(Carte("kepi-w-fdr", "290-10", "etiologies", "Facteurs de risque de cancer", "single", 6,
    "Cancers en France : quel facteur évitable arrive en tête ?",
    ["Tabac"],
    ["≈ 20 % des cancers", "Évitable", "Premier rang"],
    "Facteur principal",
    "Cancers attribuables en France (CIRC 2018) : tabac ≈ 20 %, alcool ≈ 8 %, alimentation ≈ 5 %, surpoids ≈ 5 %, infections ≈ 4 %, UV ≈ 3 %, expositions professionnelles ≈ 3 %, sédentarité.",
    CIRC, saisie=unique("+Tabac", "Alcool", "Pollution atmosphérique", "Exposition aux ultraviolets artificiels")))
C(Carte("kepi-w-hier", "290-11", "etiologies", "Hiérarchie des facteurs de risque", "single", 6,
    "France : deuxième facteur de risque évitable de cancer ?",
    ["Alcool"],
    ["≈ 8 %", "Consommation", "Dose-dépendant"],
    "Rang",
    "Après le tabac, l’alcool est le 2e facteur de cancers évitables (≈ 8 %), sans seuil sans risque ; puis alimentation, surpoids-obésité, infections, UV, expositions professionnelles.",
    CIRC, saisie=unique("+Alcool", "Pesticides", "Ondes électromagnétiques", "Radon domestique dans l’habitat")))
C(Carte("kepi-w-endo", "290-13", "etiologies", "Facteurs de risque des cancers gynécologiques", "single", 6,
    "Cancer de l’endomètre : mécanisme commun aux principaux facteurs de risque ?",
    ["Hyperœstrogénie non compensée"],
    ["Progestérone absente", "Obésité", "Tamoxifène"],
    "Mécanisme hormonal",
    "Endomètre : hyperœstrogénie relative (obésité, THM sans progestatif, tamoxifène, nulliparité, ménopause tardive), diabète, syndrome de Lynch. Col : HPV oncogènes. Ovaire : BRCA, Lynch.",
    INCA, saisie=unique("+Hyperœstrogénie non compensée", "Infection à HPV", "Multiparité", "Contraception œstroprogestative prolongée")))
C(Carte("kepi-w-ccr", "290-14", "etiologies", "Facteurs de risque du cancer colorectal", "single", 6,
    "Cancer colorectal : situation classée à risque très élevé ?",
    ["Syndrome de Lynch"],
    ["Génétique", "Coloscopie tous les 1-2 ans", "Mutation"],
    "Niveau de risque",
    "Niveaux de risque : moyen (50-74 ans, test immunologique), élevé (antécédent personnel ou familial au 1er degré, MICI : coloscopie), très élevé (polypose adénomateuse familiale, syndrome de Lynch : coloscopie rapprochée).",
    HAS_CCR, saisie=unique("+Syndrome de Lynch", "Âge de 60 ans", "Diverticulose", "Antécédent d’appendicectomie dans l’enfance")))
C(Carte("kepi-w-prost", "290-15", "etiologies", "Facteurs de risque du cancer de la prostate", "single", 6,
    "Cancer de la prostate : facteur de risque non modifiable reconnu ?",
    ["Origine afro-caribéenne"],
    ["Ascendance", "Âge", "Antécédent familial"],
    "Facteur ethnique",
    "Cancer de la prostate : âge, antécédents familiaux (BRCA2), origine afro-caribéenne ; exposition au chlordécone (Antilles). Pas de dépistage organisé ; dépistage individuel après information.",
    HAS_PROST, saisie=unique("+Origine afro-caribéenne", "Vasectomie", "Tabagisme passif", "Hypertrophie bénigne de la prostate")))
C(Carte("kepi-w-sein", "290-16", "etiologies", "Facteurs de risque du cancer du sein", "single", 6,
    "Cancer du sein : situation à risque très élevé ?",
    ["Mutation BRCA1"],
    ["Génétique", "IRM annuelle", "Oncogénétique"],
    "Prédisposition",
    "Sein : risque très élevé (BRCA1/2, irradiation thoracique à haute dose), élevé (antécédent personnel, hyperplasie atypique, antécédents familiaux), moyen (femme de 50-74 ans : dépistage organisé).",
    HAS_SEIN, saisie=unique("+Mutation BRCA1", "Première grossesse à 20 ans", "Allaitement prolongé", "Ménopause précoce avant 45 ans")))
C(Carte("kepi-w-poum", "290-17", "etiologies", "Facteurs de risque du cancer du poumon", "single", 6,
    "Cancer bronchique : facteur de risque professionnel principal ?",
    ["Amiante"],
    ["Mésothéliome", "Exposition", "Maladie professionnelle"],
    "Exposition professionnelle",
    "Poumon : tabac (≈ 80 %), tabagisme passif, amiante (synergie avec le tabac), radon, silice, HAP, chrome, nickel, arsenic, pollution atmosphérique.",
    CIRC, saisie=unique("+Amiante", "Benzène", "Poussières de bois", "Bruit au poste de travail")))
C(Carte("kepi-w-mode", "290-19", "etiologies", "Facteurs liés au mode de vie", "single", 6,
    "Cancer colorectal : facteur alimentaire augmentant le risque ?",
    ["Viande rouge et charcuterie"],
    ["Alimentation", "Transformée", "Fibres"],
    "Alimentation",
    "Mode de vie : tabac, alcool, viande rouge et charcuteries (côlon), alimentation pauvre en fibres, surpoids et obésité (sein post-ménopause, côlon, endomètre, rein), sédentarité.",
    CIRC, saisie=unique("+Viande rouge et charcuterie", "Fruits et légumes", "Produits laitiers", "Céréales complètes riches en fibres")))
C(Carte("kepi-w-niv", "290-20", "sante-publique", "Niveaux de prévention", "single", 6,
    "Dépistage d’un cancer à un stade précoce : niveau de prévention ?",
    ["Secondaire"],
    ["Diagnostic précoce", "Maladie infraclinique", "Dépistage"],
    "Niveau",
    "Prévention primaire : éviter l’apparition (tabac, vaccination HPV). Secondaire : dépister tôt (mammographie, test immunologique, test HPV). Tertiaire : limiter complications et récidives.",
    INCA, saisie=unique("+Secondaire", "Primaire", "Tertiaire", "Quaternaire")))
C(Carte("kepi-w-pop", "290-22", "sante-publique", "Prévention selon la population", "single", 6,
    "Coloscopie des apparentés au 1er degré d’un cancer colorectal : type de prévention ?",
    ["Ciblée"],
    ["Risque élevé", "Sous-groupe", "Individus"],
    "Population",
    "Prévention universelle (toute la population), sélective (groupe à risque, ex. 50-74 ans), ciblée (individus à risque élevé identifié, ex. apparentés, porteurs de mutation).",
    INCA, saisie=unique("+Ciblée", "Universelle", "Tertiaire", "Quaternaire")))
C(Carte("kepi-w-col", "290-23", "sante-publique", "Prévention primaire du cancer du col", "single", 6,
    "Cancer épidermoïde du col : mesure de prévention primaire ?",
    ["Vaccination HPV"],
    ["Papillomavirus", "Adolescents", "Gardasil"],
    "Vaccin",
    "Prévention primaire du cancer du col : vaccination HPV (11-14 ans, filles et garçons, rattrapage jusqu’à 26 ans), préservatif, arrêt du tabac. Prévention secondaire : test HPV, cytologie.",
    HAS_HPV, saisie=unique("+Vaccination HPV", "Test HPV", "Frottis cervico-utérin", "Colposcopie de dépistage")))
C(Carte("kepi-w-dep", "290-24", "sante-publique", "Définition du dépistage", "single", 6,
    "Dépistage des cancers : définition ?",
    ["Identifier une maladie méconnue"],
    ["Asymptomatique", "Test simple", "Population"],
    "Principe",
    "Dépistage : identification présomptive d’une maladie méconnue par un test simple chez des sujets asymptomatiques ; un test positif impose un examen de confirmation diagnostique.",
    OMS, saisie=unique("+Identifier une maladie méconnue", "Traiter les malades", "Réduire les rechutes", "Prévenir l’apparition d’une maladie chez l’individu")))
C(Carte("kepi-w-cond", "290-25", "sante-publique", "Conditions d’un dépistage organisé", "single", 6,
    "Critère de Wilson et Jungner portant sur l’histoire naturelle ?",
    ["Phase préclinique détectable"],
    ["Latence", "Asymptomatique", "Évolution"],
    "Histoire naturelle",
    "Wilson et Jungner : problème de santé important, histoire naturelle connue avec phase de latence détectable, test acceptable et fiable, traitement efficace, coût acceptable, dépistage continu.",
    OMS, saisie=unique("+Phase préclinique détectable", "Maladie rare", "Pas de traitement", "Coût sans importance pour la collectivité")))
C(Carte("kepi-w-sein2", "290-26", "imagerie", "Dépistage du cancer du sein", "single", 6,
    "Dépistage organisé du cancer du sein : modalité ?",
    ["Mammographie tous les 2 ans"],
    ["50 à 74 ans", "Double lecture", "Examen clinique"],
    "Examen",
    "Dépistage organisé : femmes de 50 à 74 ans à risque moyen, examen clinique + mammographie bilatérale (2 incidences) tous les 2 ans, double lecture des mammographies normales.",
    HAS_SEIN, saisie=unique("+Mammographie tous les 2 ans", "Échographie annuelle", "IRM mammaire", "Autopalpation mensuelle et échographie annuelle")))
C(Carte("kepi-w-ccr2", "290-27", "biologie", "Dépistage du cancer colorectal", "single", 6,
    "Dépistage organisé du cancer colorectal : test et rythme ?",
    ["Test immunologique tous les 2 ans"],
    ["Selles", "Hémoglobine humaine", "50-74 ans"],
    "Test",
    "Dépistage organisé du cancer colorectal : 50-74 ans à risque moyen, test immunologique fécal (FIT) tous les 2 ans ; coloscopie si positif.",
    HAS_CCR, saisie=unique("+Test immunologique tous les 2 ans", "Coloscopie annuelle", "Coloscanner", "Toucher rectal annuel et dosage de l’ACE")))
C(Carte("kepi-w-col2", "290-28", "biologie", "Dépistage du cancer du col", "single", 6,
    "Dépistage du col entre 25 et 29 ans : examen de première intention ?",
    ["Examen cytologique"],
    ["Frottis", "Cellules", "Intervalle de 3 ans"],
    "Avant 30 ans",
    "Dépistage du col : 25-29 ans cytologie (2 examens à 1 an d’intervalle puis à 3 ans si normaux) ; 30-65 ans test HPV-HR tous les 5 ans ; programme organisé avec invitations.",
    HAS_COL, saisie=unique("+Examen cytologique", "Test HPV", "Colposcopie", "Biopsie du col utérin")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("kepi-j-fdr1", "290-11", "etiologies", "Premier facteur évitable", "single", 3,
    "France : premier facteur de risque évitable de cancer ?",
    ["Tabac"],
    ["Évitable", "Prévention", "Mortalité"],
    "Hiérarchie",
    "Facteurs de risque évitables de cancer en France : tabac (premier), alcool, alimentation déséquilibrée et surpoids, infections (HPV, VHB, VHC, H. pylori), UV, expositions professionnelles (amiante, poussières de bois) ; les facteurs génétiques expliquent 5 à 10 % des cancers.",
    CIRC, saisie=unique("+Tabac", "Alcool", "Pollution atmosphérique", "Ondes électromagnétiques")))
C(Carte("kepi-j-fdr2", "290-11", "etiologies", "Poussières de bois", "single", 5,
    "Menuisier, épistaxis et obstruction nasale unilatérale : cancer professionnel ?",
    ["Adénocarcinome de l’ethmoïde"],
    ["Bois", "Sinus", "Professionnel"],
    "Exposition",
    "Les poussières de bois sont responsables d’adénocarcinomes de l’ethmoïde, reconnus en maladie professionnelle.",
    CIRC, saisie=unique("+Adénocarcinome de l’ethmoïde", "Mésothéliome", "Cancer de la vessie", "Leucémie aiguë myéloïde secondaire")))
C(Carte("kepi-j-gyn1", "290-13", "etiologies", "Ovaire : protection", "single", 5,
    "Facteur protecteur reconnu du cancer de l’ovaire ?",
    ["Contraception orale"],
    ["Ovulation", "Œstroprogestatif", "Protection"],
    "Protecteur",
    "Sein : âge, BRCA, exposition œstrogénique, alcool, obésité post-ménopausique ; col : HPV, tabac ; endomètre : hyperœstrogénie non compensée (obésité, tamoxifène, syndrome de Lynch) ; ovaire : BRCA, Lynch, nulliparité ; la contraception orale protège de l’ovaire et de l’endomètre.",
    INCA, saisie=unique("+Contraception orale", "Nulliparité", "Mutation BRCA1", "Syndrome de Lynch avec antécédent familial")))
C(Carte("kepi-j-gyn2", "290-13", "etiologies", "Lynch : cancers", "multi", 5,
    "Syndrome de Lynch : cancers gynécologiques associés ?",
    ["Endomètre", "Ovaire"],
    ["Réparation", "MMR", "Héréditaire"],
    "Prédisposition",
    "Le syndrome de Lynch (gènes de réparation des mésappariements) expose au cancer colorectal, de l’endomètre et de l’ovaire.",
    INCA, saisie=multiple("+Endomètre", "+Ovaire", "Col utérin", "Vulve", "Vagin")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("kepi-h-pou1", "290-17", "etiologies", "Cancer du poumon : radon", "single", 5,
    "Cancer bronchique : deuxième facteur de risque après le tabac en population ?",
    ["Radon"],
    ["Gaz", "Granit"],
    "Facteurs de risque",
    "Tabac : principal facteur (≈ 80-90 %), risque lié surtout à la durée plus qu’à la quantité. Radon : deuxième cause en population générale. Amiante : principal facteur professionnel, synergie avec le tabac. Tabagisme passif, pollution, silice, chrome.",
    INCA, saisie=unique("+Radon", "Amiante", "Pollution diesel", "Tabagisme passif")))
C(Carte("kepi-h-ccr1", "290-14", "etiologies", "CCR : risque élevé", "single", 5,
    "Père opéré d’un cancer colique à 58 ans : niveau de risque colorectal ?",
    ["Élevé"],
    ["Coloscopie", "Premier degré"],
    "Niveaux",
    "Risque moyen : 50-74 ans sans antécédent (test immunologique tous les 2 ans). Élevé : antécédent personnel d’adénome avancé ou de CCR, parent au premier degré atteint avant 65 ans, MICI étendue (coloscopie). Très élevé : Lynch, polypose adénomateuse familiale (consultation d’oncogénétique).",
    HAS_CCR, saisie=unique("+Élevé", "Moyen", "Très élevé", "Faible")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("kepi-g-mod1", "290-19", "etiologies", "Obésité et cancers", "multi", 5,
    "Cancers favorisés par le surpoids et l’obésité ?",
    ["Sein après la ménopause", "Endomètre", "Côlon"],
    ["IMC", "Sédentarité"],
    "Facteurs de risque",
    "Alcool : VADS, œsophage, foie, sein, côlon. Surpoids, obésité et sédentarité : sein après la ménopause, endomètre, côlon, rein, œsophage (adénocarcinome), pancréas. Régime pauvre en fibres, viande rouge et charcuterie : côlon.",
    CIRC, saisie=multiple("+Sein après la ménopause", "+Endomètre", "+Côlon", "Mélanome", "Testicule")))
C(Carte("kepi-g-pro1", "290-15", "etiologies", "Prostate : risque familial", "single", 5,
    "Cancer de la prostate : définition d’une forme héréditaire ?",
    ["Au moins 3 cas chez des apparentés"],
    ["Premier degré", "BRCA2"],
    "Niveaux",
    "Facteurs de risque : âge, origine afro-caribéenne, antécédents familiaux (risque élevé si au moins deux parents au premier degré ; forme héréditaire si au moins 3 cas ou 2 cas avant 55 ans), mutation BRCA2. Le chlordécone aux Antilles est un facteur discuté.",
    HAS_PROST, saisie=unique("+Au moins 3 cas chez des apparentés", "Un cas chez un oncle", "Un cas après 80 ans", "Un cas chez un cousin germain éloigné")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("kepi-f-sein1", "290-16", "methodologie", "BRCA : surveillance", "single", 6,
    "Femme porteuse d’une mutation BRCA1 : imagerie mammaire de surveillance ?",
    ["IRM annuelle dès 30 ans"],
    ["Haut risque", "Imagerie"],
    "Dépistage",
    "Facteurs de risque du cancer du sein : très élevé (BRCA1/2, irradiation thoracique), élevé (antécédent personnel de cancer du sein, hyperplasie atypique, antécédents familiaux), modéré (exposition hormonale longue, THM, alcool, obésité) ; BRCA : IRM annuelle dès 30 ans + mammographie.",
    HAS_SEIN, saisie=unique("+IRM annuelle dès 30 ans", "Mammographie à 50 ans", "Échographie à 40 ans", "Autopalpation mensuelle")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("kepi-e-cond1", "290-25", "sante-publique", "Wilson et Jungner : structures", "single", 4,
    "Dépistage organisé : condition portant sur l’organisation des soins ?",
    ["Structures de prise en charge disponibles"],
    ["Diagnostic", "Traitement", "Moyens"],
    "Condition",
    "Wilson et Jungner : problème de santé important, histoire naturelle connue avec phase préclinique, test acceptable et fiable, traitement efficace, structures de prise en charge disponibles, coût et rapport bénéfice-risque acceptables.",
    OMS, saisie=unique("+Structures de prise en charge disponibles", "Maladie rare", "Test invasif", "Pas de traitement")))
C(Carte("kepi-e-brca1", "290-26", "imagerie", "Dépistage BRCA", "single", 5,
    "Porteuse d’une mutation BRCA1 : examen de surveillance mammaire dès 30 ans ?",
    ["IRM mammaire"],
    ["Haut risque", "Annuel", "Génétique"],
    "Examen",
    "Dépistage organisé : 50-74 ans, mammographie tous les 2 ans avec double lecture, prise en charge à 100 % ; risque élevé : suivi individuel adapté (porteuses BRCA : IRM annuelle dès 30 ans).",
    HAS_SEIN, saisie=unique("+IRM mammaire", "Échographie", "Scanner thoracique", "Thermographie")))
C(Carte("kepi-e-sein1", "290-26", "sante-publique", "Dépistage organisé : coût", "single", 3,
    "Mammographie du dépistage organisé : prise en charge financière ?",
    ["100 %"],
    ["Invitation", "Assurance maladie", "Avance"],
    "Prise en charge",
    "La mammographie du dépistage organisé est prise en charge à 100 % par l’Assurance maladie, sans avance de frais.",
    HAS_SEIN, saisie=unique("+100 %", "60 %", "30 %", "Non remboursée")))
C(Carte("kepi-e-hpv1", "290-23", "sante-publique", "HPV : garçons", "single", 3,
    "Vaccination HPV des garçons : âge recommandé ?",
    ["11 à 14 ans"],
    ["Schéma", "Deux doses", "Mixte"],
    "Âge",
    "Vaccination HPV recommandée pour les filles et les garçons de 11 à 14 ans (2 doses), rattrapage jusqu’à 26 ans révolus pour tous (3 doses à partir de 15 ans). Le dépistage par test HPV est une prévention secondaire.",
    HAS_HPV, saisie=unique("+11 à 14 ans", "25 à 30 ans", "6 à 8 ans", "Après 18 ans")))
C(Carte("kepi-e-hpv2", "290-23", "sante-publique", "Test HPV : niveau de prévention", "single", 4,
    "Test HPV de dépistage du col : niveau de prévention ?",
    ["Secondaire"],
    ["Lésion précancéreuse", "Détection", "Frottis"],
    "Niveau",
    "La vaccination HPV est une prévention primaire ; le dépistage (cytologie, test HPV) est une prévention secondaire (détection des lésions précancéreuses).",
    HAS_HPV, saisie=unique("+Secondaire", "Primaire", "Tertiaire", "Quaternaire")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("kepi-d-prev1", "290-22", "sante-publique", "Prévention sélective", "single", 4,
    "Prévention ciblant un sous-groupe à risque : nom ?",
    ["Sélective"],
    ["Groupe", "Facteurs"],
    "Type",
    "Prévention selon la population (Gordon) : universelle (toute la population), sélective (sous-groupe à risque), indiquée ou ciblée (individus à risque élevé identifié, ayant des facteurs de risque individuels ou des signes précoces, apparentés de porteurs de mutation).",
    INCA, saisie=unique("+Sélective", "Universelle", "Indiquée", "Tertiaire")))
C(Carte("kepi-d-prev2", "290-22", "sante-publique", "Prévention indiquée", "single", 5,
    "Coloscopie chez un apparenté de patient Lynch : type de prévention ?",
    ["Indiquée (ciblée)"],
    ["Mutation", "Individu"],
    "Type",
    "Prévention indiquée ou ciblée : individus à risque élevé identifié (porteurs de mutation, signes précoces).",
    INCA, saisie=unique("+Indiquée (ciblée)", "Universelle", "Sélective", "Quaternaire")))
C(Carte("kepi-d-ccr1", "290-27", "sante-publique", "Risque très élevé", "single", 4,
    "Syndrome de Lynch : surveillance colique ?",
    ["Coloscopie tous les 1-2 ans dès 20-25 ans"],
    ["Oncogénétique", "Chromoendoscopie"],
    "Rythme",
    "Dépistage organisé du cancer colorectal : test immunologique fécal tous les 2 ans de 50 à 74 ans. Risque élevé (antécédent personnel ou familial au 1er degré < 65 ans) : coloscopie dès 45 ans ou 10 ans avant l’âge du cas index. Risque très élevé (Lynch, PAF) : consultation d’oncogénétique, coloscopie avec chromoendoscopie tous les 1-2 ans dès 20-25 ans (ou 5 ans avant l’âge du cas index).",
    HAS_CCR, saisie=unique("+Coloscopie tous les 1-2 ans dès 20-25 ans", "Test fécal à 50 ans", "Coloscopie unique à 65 ans", "Scanner abdominal annuel")))
C(Carte("kepi-d-ccr2", "290-27", "sante-publique", "Risque élevé", "single", 5,
    "Père opéré d’un cancer colorectal à 55 ans : âge de la 1re coloscopie ?",
    ["45 ans"],
    ["Premier degré", "Cas index"],
    "Âge",
    "Antécédent au 1er degré avant 65 ans : coloscopie dès 45 ans ou 10 ans avant l’âge du cas index.",
    HAS_CCR, saisie=unique("+45 ans", "60 ans", "30 ans", "74 ans")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("kepi-b-niv1", "290-20", "sante-publique", "Prévention primaire", "single", 4,
    "Prévention primaire : effet attendu ?",
    ["Réduire l’incidence"],
    ["Apparition", "Facteurs de risque"],
    "Effet",
    "Primaire : éviter l’apparition de la maladie (vaccination, arrêt du tabac) → réduit l’incidence. Secondaire : dépistage précoce (test immunologique fécal, mammographie) → réduit la prévalence et la gravité. Tertiaire : limiter complications, séquelles et récidives.",
    SPF, saisie=unique("+Réduire l’incidence", "Réduire la prévalence par le dépistage", "Limiter les séquelles", "Améliorer la survie des malades")))
C(Carte("kepi-b-niv2", "290-20", "sante-publique", "Prévention secondaire", "single", 4,
    "Test immunologique fécal : niveau de prévention ?",
    ["Secondaire"],
    ["Dépistage", "Prévalence"],
    "Niveau",
    "Le dépistage (test immunologique, mammographie, test HPV) est une prévention secondaire : il réduit la prévalence et la gravité en détectant tôt.",
    INCA, saisie=unique("+Secondaire", "Primaire", "Tertiaire", "Quaternaire")))
C(Carte("kepi-b-niv3", "290-20", "sante-publique", "Prévention tertiaire", "single", 5,
    "Rééducation après cancer : niveau de prévention ?",
    ["Tertiaire"],
    ["Séquelles", "Récidive"],
    "Niveau",
    "La prévention tertiaire limite complications, séquelles et récidives (rééducation, activité physique adaptée après cancer).",
    SPF, saisie=unique("+Tertiaire", "Primaire", "Secondaire", "Primordiale")))
C(Carte("kepi-b-col1", "290-28", "sante-publique", "Dépistage du col avant 30 ans", "single", 4,
    "Dépistage du col à 25 ans : début du schéma ?",
    ["2 cytologies à 1 an"],
    ["Puis 3 ans", "HAS 2019"],
    "Schéma",
    "Col (HAS 2019) : de 25 à 29 ans, cytologie, deux examens à 1 an d’intervalle puis à 3 ans si normaux ; de 30 à 65 ans, test HPV tous les 5 ans. Programme organisé avec invitations. Le dépistage du cancer de la prostate n’est pas organisé.",
    HAS_COL, saisie=unique("+2 cytologies à 1 an", "Test HPV à 5 ans d’intervalle", "Colposcopie annuelle", "Cytologie à 10 ans d’intervalle")))
C(Carte("kepi-b-col2", "290-28", "sante-publique", "Dépistages organisés", "multiple", 4,
    "Cancers avec dépistage organisé en France ?",
    ["Sein", "Côlon-rectum", "Col de l’utérus"],
    ["Invitations", "Programme"],
    "Dépistage",
    "Trois dépistages organisés avec invitations : sein (mammographie 50-74 ans), côlon-rectum (test immunologique 50-74 ans), col de l’utérus (25-65 ans). Le dépistage du cancer de la prostate n’est pas organisé.",
    INCA, saisie=multiple("+Sein", "+Côlon-rectum", "+Col de l’utérus", "Prostate", "Poumon chez le non-fumeur")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("kepi-m-sein1", "290-05", "sante-publique", "Épidémiologie du cancer du sein", "truefalse", 4,
    "Cancer du sein en France : vrai ou faux ?",
    ["Évaluer"],
    ["Femme", "Incidence"],
    "Épidémiologie",
    "Cancer du sein : premier cancer de la femme en incidence (≈ 61 000 cas/an) et première cause de décès par cancer chez la femme (≈ 12 000/an) ; bon pronostic (survie nette à 5 ans ≈ 88 %), d’où une prévalence élevée.",
    INCA, saisie=vrai_faux("V Première cause de décès par cancer chez la femme | Deuxième cause de décès par cancer chez la femme, après le poumon", "V Survie à 5 ans proche de 90 % | Survie à 5 ans proche de 50 %", "V Prévalence élevée | Prévalence faible")))
C(Carte("kepi-m-sein2", "290-05", "seuils", "Incidence du cancer du sein", "single", 5,
    "Cancer du sein : nouveaux cas par an en France ?",
    ["≈ 60 000"],
    ["Incidence", "Femme"],
    "Chiffres",
    "Environ 61 000 nouveaux cas et 12 000 décès par an en France.",
    INCA, saisie=unique("+≈ 60 000", "≈ 6 000", "≈ 200 000", "≈ 15 000")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("kepi-t-pro1", "290-18", "etiologies", "Cancers respiratoires professionnels", "truefalse", 4,
    "Cancers et expositions au travail : vrai ou faux ?",
    ["Évaluer"],
    ["Tableaux", "Maladie professionnelle"],
    "Facteurs de risque",
    "Cancer bronchique : amiante, silice, radon, diesel, arsenic, chrome, nickel, HAP. Mésothéliome : amiante, quasi spécifique (tableaux 30 et 30 bis du régime général). Rechercher systématiquement les expositions pour la déclaration en maladie professionnelle.",
    INCA, saisie=vrai_faux("V Mésothéliome : amiante quasi spécifique | Mésothéliome : tabac quasi spécifique", "V Expositions recherchées systématiquement | Expositions recherchées si demandé", "V Silice : cancérogène bronchique | Silice : sans risque bronchique")))
C(Carte("kepi-t-pro2", "290-18", "sante-publique", "Tableau de l’amiante", "single", 4,
    "Amiante : tableau de maladie professionnelle ?",
    ["30"],
    ["Mésothéliome", "Régime général"],
    "Reconnaissance",
    "Tableaux 30 (maladies dues à l’amiante, dont mésothéliome) et 30 bis (cancer bronchopulmonaire provoqué par l’amiante) du régime général.",
    INCA, saisie=unique("+30", "57", "98", "42")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("kepi-o-gen1", "290-12", "etiologies", "Prédispositions génétiques aux cancers", "match", 4,
    "Syndrome génétique et cancers associés : appariez.",
    ["Appariement"],
    ["Héréditaire", "Prédisposition"],
    "Génétique",
    "Syndrome de Lynch : côlon, endomètre, ovaire, voies urinaires. BRCA2 : sein (y compris chez l’homme), ovaire, prostate, pancréas. Polypose adénomateuse familiale (APC) : polypes coliques innombrables, cancer colorectal. Li-Fraumeni (TP53) : sarcomes, sein, tumeurs cérébrales.",
    INCA, saisie=appariement(("Syndrome de Lynch", "Côlon et endomètre"), ("BRCA2", "Sein, prostate et pancréas"), ("Polypose adénomateuse familiale", "Polypes coliques innombrables"), ("Li-Fraumeni", "Sarcomes et tumeurs cérébrales"))))

# --- couverture 2026-12 (vague 19) ---
C(Carte("kepi-i-dep1", "290-24", "sante-publique", "Dépistage organisé ou individuel", "match", 4,
    "Type de dépistage et caractéristique : appariez.",
    ["Appariement"],
    ["Cancer", "Santé publique"],
    "Dépistage",
    "Dépistage organisé : invitation de la population cible, gratuité, contrôle qualité (seconde lecture des mammographies), évaluation. Dépistage individuel : à l’initiative du médecin ou du patient, sans invitation ni contrôle qualité organisé.",
    INCA, saisie=appariement(("Dépistage organisé", "Invitation de la population cible"), ("Dépistage individuel", "À l’initiative du médecin"), ("Seconde lecture", "Contrôle qualité"))))

# --- couverture 2026-12 (vague 20) ---
C(Carte("kepi-l-dec1", "290-04", "seuils", "Mortalité par cancer en France", "match", 3,
    "Cancer et décès annuels : appariez.",
    ["Appariement"],
    ["Épidémiologie", "Mortalité"],
    "Décès",
    "Décès annuels approximatifs (France) : poumon environ 33 000, côlon-rectum environ 17 000, sein environ 12 000, pancréas ≈ 12 000 (en progression), prostate environ 9 000. Mortalité tous sexes : le poumon est le premier.",
    INCA, saisie=appariement(("Poumon", "≈ 33 000"), ("Côlon-rectum", "≈ 17 000"), ("Sein", "≈ 12 000"), ("Prostate", "≈ 9 000"))))
C(Carte("kepi-l-pro1", "290-06", "seuils", "Cancer de la prostate en chiffres", "unique", 3,
    "Cancer de la prostate : nouveaux cas par an en France ?",
    ["≈ 60 000"],
    ["Homme", "Incidence"],
    "Incidence",
    "Cancer de la prostate : environ 60 000 nouveaux cas par an (premier cancer de l’homme) et environ 9 000 décès.",
    INCA, saisie=unique("+≈ 60 000", "≈ 6 000", "≈ 200 000", "≈ 20 000")))
C(Carte("kepi-l-ccr1", "290-07", "seuils", "Cancer colorectal en chiffres", "truefalse", 3,
    "Cancer colorectal : incidence et survie, vrai ou faux ?",
    ["Évaluer"],
    ["Côlon", "Survie"],
    "Chiffres",
    "Cancer colorectal : environ 47 000 nouveaux cas par an, environ 17 000 décès ; survie nette à 5 ans d’environ 63 %, bien meilleure aux stades précoces (> 90 % au stade I), d’où le dépistage organisé.",
    INCA, saisie=vrai_faux("V ≈ 47 000 cas par an | ≈ 4 700 cas par an", "V Survie à 5 ans ≈ 63 % | Survie à 5 ans ≈ 10 %", "V Meilleure survie aux stades précoces | Survie indépendante du stade")))
C(Carte("kepi-l-pou1", "290-08", "seuils", "Cancer du poumon en chiffres", "truefalse", 3,
    "Cancer du poumon : incidence par sexe, vrai ou faux ?",
    ["Évaluer"],
    ["Tabac", "Mortalité"],
    "Chiffres",
    "Cancer du poumon : environ 53 000 nouveaux cas par an, environ 33 000 décès (première cause de décès par cancer). L’incidence baisse chez l’homme et augmente chez la femme, reflet de l’évolution du tabagisme.",
    INCA, saisie=vrai_faux("V Incidence en baisse chez l’homme | Incidence en hausse chez l’homme", "V ≈ 33 000 décès par an | ≈ 3 300 décès par an", "V Hausse chez la femme liée au tabac | Hausse chez la femme liée au radon")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("kepi-a-hpv1", "290-21", "germes", "HPV et pathologies", "match", 3,
    "Génotype HPV et pathologie : appariez.",
    ["Appariement"],
    ["Papillomavirus", "Oncogène"],
    "Virologie",
    "HPV 16 et 18 : haut risque, environ 70 % des cancers du col. HPV 6 et 11 : condylomes. Les 9 génotypes du vaccin nonavalent couvrent environ 90 % des cancers du col.",
    INCA, saisie=appariement(("HPV 16 et 18", "Cancer du col"), ("HPV 6 et 11", "Condylomes"), ("Vaccin nonavalent", "Neuf génotypes"))))
C(Carte("kepi-a-hpv2", "290-21", "germes", "Part des HPV 16-18", "unique", 3,
    "HPV 16 et 18 : part des cancers du col ?",
    ["≈ 70 %"],
    ["Col", "Génotypes"],
    "Fréquence",
    "Les HPV 16 et 18 sont responsables d’environ 70 % des cancers du col ; le vaccin nonavalent en couvre environ 90 %.",
    INCA, saisie=unique("+≈ 70 %", "≈ 10 %", "≈ 30 %", "≈ 99 %")))
C(Carte("kepi-a-reg1", "290-02", "sante-publique", "Registres de cancers", "truefalse", 3,
    "Francim et registres : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Recueil", "Territoire"],
    "Registres",
    "Les registres recensent de façon exhaustive les nouveaux cas dans un territoire ; regroupés dans le réseau Francim, ils couvrent environ un cinquième de la population ; registres généraux et spécialisés. L’incidence nationale est estimée par modélisation.",
    INCA, saisie=vrai_faux("V Recueil exhaustif sur un territoire | Recueil par sondage national", "V Environ 20 % de la population couverte | Environ 95 % de la population couverte", "V Réseau Francim | Réseau Sentinelles")))
C(Carte("kepi-a-reg2", "290-01", "sante-publique", "Estimer l’incidence nationale", "unique", 4,
    "Incidence nationale des cancers : méthode d’estimation ?",
    ["Modélisation depuis les registres"],
    ["Couverture", "Extrapolation"],
    "Méthode",
    "L’incidence nationale est estimée par modélisation à partir des registres (environ un cinquième de la population) et de la mortalité (CépiDc, exhaustive) ; la prévalence est estimée à partir de l’incidence et de la survie.",
    INCA, saisie=unique("+Modélisation depuis les registres", "Déclarations des médecins", "Enquête téléphonique", "Recensement INSEE")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("kepi-p-ra1", "290-09", "methodologie", "Risque attribuable", "unique", 3,
    "Risque attribuable dans la population : définition ?",
    ["Part des cas évitables sans l’exposition"],
    ["Épidémiologie", "Facteur"],
    "Définition",
    "Le risque attribuable (fraction étiologique) est la proportion des cas d’une maladie dans la population qui serait évitée si l’exposition au facteur était supprimée ; il dépend du risque relatif et de la prévalence de l’exposition.",
    SPF, saisie=unique("+Part des cas évitables sans l’exposition", "Rapport des incidences exposés/non exposés", "Nombre de nouveaux cas par an", "Probabilité de décès à 5 ans")))
C(Carte("kepi-p-niv1", "290-09", "sante-publique", "Trois niveaux de risque de cancer", "match", 3,
    "Niveau de risque et situation (cancer colorectal) : appariez.",
    ["Appariement"],
    ["Dépistage", "Côlon"],
    "Niveaux",
    "Risque moyen : population générale de 50 à 74 ans, test immunologique. Risque élevé : antécédent personnel d’adénome ou de cancer, antécédent familial au 1er degré, maladie favorisante (MICI) : coloscopie. Risque très élevé : prédisposition génétique (Lynch, PAF) : chromoendoscopie et consultation d’oncogénétique. Ils déterminent la stratégie de dépistage.",
    HAS_CCR, saisie=appariement(("Population de 50 à 74 ans", "Risque moyen"), ("Antécédent familial au 1er degré", "Risque élevé"), ("Syndrome de Lynch", "Risque très élevé"))))

# --- couverture 2026-12 (vague 24) ---
C(Carte("kepi-n2-pou1", "290-17", "etiologies", "Facteurs de risque du cancer du poumon", "multiple", 2,
    "Facteurs de risque reconnus du cancer bronchique ?",
    ["Tabac", "Radon", "Amiante", "Gaz d’échappement diesel"],
    ["Poumon", "Exposition"],
    "Facteurs",
    "Tabac (risque lié surtout à la durée plus qu’à la quantité), radon (2e cause en population générale), amiante (principal facteur professionnel), gaz d’échappement diesel, silice, pollution atmosphérique, antécédent d’irradiation thoracique.",
    CIRC, saisie=multiple("+Tabac", "+Radon", "+Amiante", "+Gaz d’échappement diesel", "Consommation de café", "Téléphone portable")))
C(Carte("kepi-n2-att1", "290-10", "sante-publique", "Cancers évitables en France", "order", 3,
    "Cancers attribuables en France : classez du plus au moins fréquent.",
    ["Ordre"],
    ["Prévention", "Fraction"],
    "Fractions",
    "Environ 40 % des cancers sont attribuables à des facteurs modifiables (CIRC 2018) : tabac ≈ 20 %, alcool ≈ 8 %, alimentation ≈ 5 %, surpoids ≈ 5 %, agents infectieux ≈ 4 %, expositions professionnelles ≈ 3 %, UV ≈ 3 %.",
    CIRC, saisie=ordre("Tabac", "Alcool", "Agents infectieux", "Rayonnements UV")))
C(Carte("kepi-n2-prof1", "290-11", "etiologies", "Cancers professionnels", "match", 3,
    "Exposition professionnelle et cancer : appariez.",
    ["Appariement"],
    ["Travail", "Exposition"],
    "Professionnel",
    "Poussières de bois : adénocarcinome de l’ethmoïde. Amiante : mésothéliome, cancer bronchique. Benzène : leucémies. Amines aromatiques : cancer de la vessie. Chlorure de vinyle : angiosarcome hépatique. Cancers reconnus en maladie professionnelle (tableaux).",
    CIRC, saisie=appariement(("Poussières de bois", "Ethmoïde"), ("Benzène", "Leucémie"), ("Amines aromatiques", "Vessie"), ("Amiante", "Mésothéliome"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("kepi-q2-ccr1", "290-14", "sante-publique", "Risque de cancer colorectal", "match", 3,
    "Cancer colorectal, niveau de risque et dépistage : appariez.",
    ["Appariement"],
    ["Côlon", "Dépistage"],
    "Niveaux de risque",
    "Risque moyen (50-74 ans sans antécédent) : test immunologique tous les 2 ans. Risque élevé (parent au premier degré atteint avant 65 ans, antécédent personnel d’adénome avancé ou de cancer, MICI) : coloscopie. Risque très élevé (Lynch, polypose adénomateuse familiale) : coloscopies rapprochées et consultation d’oncogénétique.",
    HAS_CCR, saisie=appariement(("Risque moyen", "Test immunologique"), ("Risque élevé", "Coloscopie"), ("Risque très élevé", "Coloscopies rapprochées"))))
C(Carte("kepi-q2-mod1", "290-19", "etiologies", "Facteurs de mode de vie et cancer", "match", 3,
    "Facteur de risque et cancer associé : appariez.",
    ["Appariement"],
    ["Prévention", "Mode de vie"],
    "Mode de vie",
    "Alcool : cancers ORL, œsophage (épidermoïde), foie, sein, côlon (sans seuil sans risque). Tabac : poumon, ORL, vessie, pancréas. Surpoids : adénocarcinome de l’œsophage, endomètre, rein, sein après la ménopause. Sédentarité et régime pauvre en fibres, riche en viandes transformées : côlon.",
    CIRC, saisie=appariement(("Régime pauvre en fibres", "Côlon"), ("Obésité", "Endomètre"), ("Tabac", "Vessie"), ("Alcool", "Œsophage épidermoïde"))))

# --- couverture 2026-12 (vague 26) ---
C(Carte("kepi-r2-hpv1", "290-23", "sante-publique", "Prévention primaire du cancer du col", "truefalse", 2,
    "Prévention primaire du cancer du col : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Col", "Vaccin"],
    "Prévention",
    "Prévention primaire du cancer du col : vaccination HPV recommandée pour les filles et les garçons de 11 à 14 ans (2 doses), rattrapage jusqu’à 26 ans révolus pour tous (3 doses à partir de 15 ans) ; préservatif (protection partielle). Le dépistage (prévention secondaire) assure la détection des lésions précancéreuses.",
    HAS_HPV, saisie=vrai_faux("V 2 doses entre 11 et 14 ans | 1 dose entre 11 et 14 ans", "V Préservatif : protection partielle | Préservatif : protection complète", "V Dépistage : prévention secondaire | Dépistage : prévention primaire")))
C(Carte("kepi-r2-sein1", "290-16", "etiologies", "Cancer du sein : facteurs de risque", "multiple", 2,
    "Facteurs de risque du cancer du sein ?",
    ["Antécédent personnel de cancer du sein", "Mutation BRCA", "Obésité après la ménopause", "Puberté précoce"],
    ["Sein", "Risque"],
    "Facteurs",
    "Facteurs de risque : âge, antécédent personnel de cancer du sein ou de lésion atypique, prédisposition génétique (BRCA1/2), irradiation thoracique, exposition hormonale longue (puberté précoce, ménopause tardive, nulliparité, THM), alcool, obésité après la ménopause. Dépistage organisé de 50 à 74 ans.",
    INCA, saisie=multiple("+Antécédent personnel de cancer du sein", "+Mutation BRCA", "+Obésité après la ménopause", "+Puberté précoce", "Allaitement prolongé", "Multiparité précoce")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("kepi-s2-gyn1", "290-13", "etiologies", "Cancers gynécologiques : facteurs de risque", "match", 3,
    "Col, endomètre, ovaire : quel facteur de risque ?",
    ["Appariement"],
    ["Femme", "Risque"],
    "Spécifiques",
    "Sein : âge, BRCA, obésité post-ménopausique, exposition hormonale. Col : HPV oncogènes persistants, tabac, immunodépression. Endomètre : hyperœstrogénie (obésité, tamoxifène, nulliparité), syndrome de Lynch (gènes de réparation des mésappariements, qui expose aussi au cancer colorectal). Ovaire : BRCA, Lynch, nulliparité ; la pilule protège.",
    INCA, saisie=appariement(("Col de l’utérus", "HPV oncogènes"), ("Endomètre", "Tamoxifène"), ("Ovaire", "Mutation BRCA1"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("kepi-u2-dpo1", "290-28", "sante-publique", "Dépistages organisés en France", "match", 2,
    "Associer chaque dépistage organisé à sa modalité.",
    ["Appariement"],
    ["Invitation", "Cancer"],
    "Programmes",
    "Trois dépistages organisés avec invitations : sein (mammographie 50-74 ans, tous les 2 ans), côlon-rectum (test immunologique 50-74 ans, tous les 2 ans), col de l’utérus (25-29 ans : cytologie, deux à 1 an d’intervalle puis à 3 ans ; 30-65 ans : test HPV tous les 5 ans ; programme organisé avec invitations). Le dépistage du cancer de la prostate n’est pas organisé.",
    INCA, saisie=appariement(("Sein", "Mammographie 50-74 ans"), ("Côlon-rectum", "Test immunologique fécal"), ("Col après 30 ans", "Test HPV"), ("Prostate", "Pas de programme organisé"))))
C(Carte("kepi-u2-pop1", "290-22", "sante-publique", "Prévention universelle, sélective, ciblée", "match", 3,
    "Associer chaque type de prévention à sa population cible.",
    ["Appariement"],
    ["Santé publique", "Cible"],
    "Gordon",
    "Prévention universelle : toute la population, sans distinction de risque. Sélective : sous-groupe à risque défini par des facteurs collectifs (âge, sexe, lieu) ou des personnes ayant des facteurs de risque. Ciblée (indiquée) : individus à risque élevé identifié ou présentant des signes précoces (ex. apparentés de porteurs de mutation).",
    OMS, saisie=appariement(("Universelle", "Population générale"), ("Sélective", "Sous-groupe à risque"), ("Ciblée", "Apparentés porteurs d’une mutation"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("kepi-w2-sein1", "290-26", "sante-publique", "Dépistage du cancer du sein", "truefalse", 2,
    "Dépistage organisé du cancer du sein : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Sein", "Invitation"],
    "Programme",
    "Dépistage organisé : femmes de 50 à 74 ans à risque moyen, invitation tous les 2 ans, mammographie avec deux incidences et examen clinique, double lecture des clichés normaux, sans avance de frais. Risque élevé ou très élevé (antécédents personnels, mutation BRCA) : suivi individuel adapté (IRM, début plus précoce).",
    HAS_SEIN, saisie=vrai_faux("V Tous les 2 ans de 50 à 74 ans | Chaque année de 40 à 74 ans", "V Double lecture des clichés normaux | Lecture unique des clichés normaux", "V Risque élevé : suivi individuel | Risque élevé : programme organisé standard")))
C(Carte("kepi-w2-ccr1", "290-27", "sante-publique", "Dépistage du cancer colorectal selon le risque", "match", 3,
    "Associer chaque niveau de risque colorectal à son dépistage.",
    ["Appariement"],
    ["Côlon", "Risque"],
    "Niveaux",
    "Dépistage organisé du cancer colorectal (risque moyen) : test immunologique fécal tous les 2 ans de 50 à 74 ans. Risque élevé (antécédent personnel d’adénome avancé ou de cancer, antécédent familial au 1er degré < 65 ans, MICI) : coloscopie, dès 45 ans ou 10 ans avant l’âge du cas index. Risque très élevé (Lynch, polypose) : consultation d’oncogénétique et chromoendoscopie rapprochée.",
    HAS_CCR, saisie=appariement(("Risque moyen", "Test immunologique fécal"), ("Parent au 1er degré atteint à 55 ans", "Coloscopie"), ("Syndrome de Lynch", "Coloscopie rapprochée et oncogénétique"))))

# --- couverture 2026-12 (vague 32) ---
C(Carte("kepi-z2-gen1", "290-11", "etiologies", "Part génétique des cancers", "unique", 2,
    "Part des cancers expliqués par des facteurs génétiques héréditaires ?",
    ["5 à 10 %"],
    ["Tumeur", "Hérédité"],
    "Proportion",
    "Les facteurs génétiques héréditaires expliquent 5 à 10 % des cancers. Facteurs de risque évitables en France : tabac, puis alcool (sans seuil sans risque), alimentation, surpoids, infections (Helicobacter pylori, HPV, hépatites), expositions professionnelles (cancers reconnus en maladie professionnelle).",
    INCA, saisie=unique("+5 à 10 %", "50 à 60 %", "Moins de 0,1 %", "30 à 40 %")))
C(Carte("kepi-z2-att1", "290-10", "sante-publique", "Cancers attribuables aux facteurs modifiables", "unique", 2,
    "Part des cancers attribuables à des facteurs modifiables en France ?",
    ["Environ 40 %"],
    ["Tumeur", "Prévention"],
    "Proportion",
    "Environ 40 % des cancers sont attribuables à des facteurs modifiables : tabac ≈ 20 %, alcool ≈ 8 %, alimentation et surpoids ≈ 5 % chacun, expositions professionnelles ≈ 3 %, infections, UV, inactivité physique.",
    CIRC, saisie=unique("+Environ 40 %", "Environ 90 %", "Environ 5 %", "Environ 70 %")))
C(Carte("kepi-z2-pro1", "290-15", "etiologies", "Cancer de la prostate familial", "truefalse", 2,
    "Cancer de la prostate : facteurs de risque, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Prostate", "Famille"],
    "Risque",
    "Facteurs de risque reconnus : âge, origine afro-antillaise, antécédents familiaux (risque élevé si au moins deux parents au premier degré ou un parent jeune, forme héréditaire si au moins 3 cas), mutations BRCA2. Le chlordécone aux Antilles est un facteur discuté. Dépistage individuel après information.",
    HAS_PROST, saisie=vrai_faux("V Origine afro-antillaise | Origine asiatique à risque élevé", "V Chlordécone discuté | Chlordécone protecteur", "V Dépistage individuel après information | Dépistage organisé national")))
C(Carte("kepi-z2-pou1", "290-17", "etiologies", "Tabac : durée et quantité", "unique", 2,
    "Cancer bronchique : qu’est-ce qui pèse le plus dans le risque tabagique ?",
    ["La durée du tabagisme"],
    ["Poumon", "Tabac"],
    "Exposition",
    "Le risque de cancer bronchique lié au tabac dépend surtout de la durée plus que de la quantité ; radon deuxième cause en population générale ; amiante principal facteur professionnel ; pollution atmosphérique, antécédent d’irradiation thoracique.",
    CIRC, saisie=unique("+La durée du tabagisme", "Le nombre de cigarettes par jour", "La marque de cigarettes", "L’âge du sevrage du conjoint")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("kepi-a3-ris1", "290-14", "etiologies", "Risque colorectal élevé", "multiple", 2,
    "Cancer colorectal : situations à risque élevé (coloscopie) ?",
    ["Parent au 1er degré atteint avant 65 ans", "Antécédent d’adénome avancé", "MICI colique ancienne"],
    ["Côlon", "Dépistage"],
    "Élevé",
    "Risque moyen : 50-74 ans sans antécédent (test immunologique). Élevé : parent au premier degré atteint avant 65 ans (ou deux parents), antécédent personnel d’adénome avancé ou de cancer colorectal, MICI étendue ancienne : coloscopie. Très élevé : polypose adénomateuse familiale, syndrome de Lynch : consultation d’oncogénétique.",
    HAS_CCR, saisie=multiple("+Parent au 1er degré atteint avant 65 ans", "+Antécédent d’adénome avancé", "+MICI colique ancienne", "Hémorroïdes", "Constipation chronique")))
C(Carte("kepi-a3-wj1", "290-25", "sante-publique", "Wilson et Jungner : coût", "truefalse", 2,
    "Critères d’un dépistage (Wilson et Jungner) : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Dépistage", "Critères"],
    "Conditions",
    "Critères : problème de santé important, histoire naturelle connue avec phase préclinique détectable, test simple, fiable et acceptable, traitement efficace à un stade précoce, structures de prise en charge disponibles, coût et rapport bénéfice-risque acceptables, dépistage continu.",
    OMS, saisie=vrai_faux("V Problème de santé important | Maladie forcément rare", "V Coût acceptable | Coût sans importance", "V Dépistage continu | Dépistage en une seule campagne")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("kepi-b3-alc1", "290-19", "sante-publique", "Alcool : seuil de risque", "unique", 2,
    "Alcool et risque de cancer : relation avec la dose ?",
    ["Risque dès les faibles doses"],
    ["Alcool", "Cancer"],
    "Dose",
    "Facteurs de risque de cancer : tabac, alcool (risque dès la première consommation, sans seuil sans risque : voies aérodigestives, œsophage, foie, sein, côlon), surpoids et obésité (sein après la ménopause, endomètre, côlon, rein), sédentarité, régime pauvre en fibres et riche en viande rouge et charcuterie (côlon).",
    INCA, saisie=unique("+Risque dès les faibles doses", "Risque au-delà de 10 verres par jour", "Protection par le vin rouge", "Risque limité aux spiritueux")))
C(Carte("kepi-b3-lyn1", "290-13", "maladies", "Syndrome de Lynch : gènes", "unique", 2,
    "Syndrome de Lynch : gènes en cause ?",
    ["Gènes de réparation des mésappariements"],
    ["Lynch", "Génétique"],
    "Gènes",
    "Facteurs de risque gynécologiques : HPV (col, avec tabac et immunodépression), hyperœstrogénie (endomètre : obésité post-ménopausique, œstrogènes seuls, tamoxifène), mutations BRCA (ovaire, sein) ; la pilule protège de l’ovaire et de l’endomètre ; syndrome de Lynch : mutation des gènes de réparation des mésappariements (MMR), expose au cancer colorectal et de l’endomètre.",
    HAS_COL, saisie=unique("+Gènes de réparation des mésappariements", "BRCA1 et BRCA2", "APC", "TP53 constitutionnel du syndrome de Li-Fraumeni")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("kepi-c3-fra1", "290-09", "sante-publique", "Fraction attribuable : dépendance", "multiple", 3,
    "Fraction attribuable dans la population : dépend de ?",
    ["Risque relatif", "Prévalence de l’exposition"],
    ["Épidémiologie", "Population"],
    "Dépendance",
    "Fraction attribuable (risque attribuable dans la population) : proportion des cas d’une maladie dans la population qui serait évitée si l’exposition au facteur disparaissait ; elle dépend du risque relatif et de la prévalence de l’exposition ; niveaux de risque de cancer colorectal (moyen, élevé : antécédent personnel d’adénome ou familial, maladie favorisante ; très élevé : syndromes héréditaires) ; ils déterminent la stratégie de dépistage.",
    CIRC, saisie=multiple("+Risque relatif", "+Prévalence de l’exposition", "Gravité de la maladie", "Durée de survie")))
C(Carte("kepi-c3-tert1", "290-20", "sante-publique", "Prévention tertiaire", "multiple", 2,
    "Cancer : exemples de prévention tertiaire ?",
    ["Activité physique adaptée après cancer", "Réhabilitation", "Prévention des récidives"],
    ["Cancer", "Prévention"],
    "Tertiaire",
    "Prévention primaire : éviter l’apparition de la maladie (tabac, vaccination HPV et VHB), réduit l’incidence ; secondaire : réduire la gravité en détectant tôt (dépistage : mammographie, test immunologique fécal, test HPV), réduit la prévalence ; tertiaire : limiter les complications, séquelles et récidives (activité physique adaptée après cancer, réhabilitation).",
    OMS, saisie=multiple("+Activité physique adaptée après cancer", "+Réhabilitation", "+Prévention des récidives", "Test immunologique fécal", "Vaccination HPV")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("kepi-d3-sein1", "290-16", "etiologies", "Cancer du sein : risque modéré", "multiple", 2,
    "Cancer du sein : facteurs de risque hormonaux ?",
    ["Ménopause tardive", "Nulliparité", "Traitement hormonal de la ménopause"],
    ["Sein", "Hormones"],
    "Facteurs",
    "Facteurs de risque du cancer du sein : très élevé (mutations BRCA1/2, irradiation thoracique avant 30 ans), élevé (antécédent personnel, hyperplasie atypique, carcinome lobulaire in situ, antécédent familial au 1er degré), modéré (exposition hormonale : puberté précoce, ménopause tardive, nulliparité, première grossesse tardive, THM, obésité post-ménopausique, alcool, sédentarité) ; allaitement protecteur.",
    INCA, saisie=multiple("+Ménopause tardive", "+Nulliparité", "+Traitement hormonal de la ménopause", "Allaitement prolongé", "Première grossesse avant 20 ans")))
C(Carte("kepi-d3-prev1", "290-22", "sante-publique", "Prévention universelle, sélective, ciblée", "match", 2,
    "Type de prévention (Gordon) et exemple : appariez.",
    ["Appariement"],
    ["Prévention", "Population"],
    "Types",
    "Classification de Gordon : prévention universelle (toute la population : dépistage organisé, campagnes antitabac), sélective (sous-groupe à risque : vaccination des personnes âgées, mammographie des femmes de 50-74 ans), ciblée ou indiquée (sujets présentant un facteur de risque individuel : coloscopie des apparentés d’un patient atteint de syndrome de Lynch).",
    SPF, saisie=appariement(("Universelle", "Campagne antitabac nationale"), ("Sélective", "Vaccination grippale des plus de 65 ans"), ("Ciblée", "Coloscopie chez un apparenté Lynch"))))
C(Carte("kepi-d3-col1", "290-28", "sante-publique", "Dépistage du col : test HPV", "match", 2,
    "Âge et test de dépistage du col : appariez.",
    ["Appariement"],
    ["Col", "Dépistage"],
    "Tests",
    "Dépistage organisé du cancer du col : de 25 à 29 ans, examen cytologique (2 à 1 an d’intervalle puis à 3 ans si normaux) ; de 30 à 65 ans, test HPV-HR tous les 5 ans (3 ans après la dernière cytologie normale), cytologie réflexe si positif ; autoprélèvement vaginal possible pour les non dépistées.",
    HAS_HPV, saisie=appariement(("25-29 ans", "Cytologie"), ("30-65 ans", "Test HPV-HR"), ("Test HPV-HR positif", "Cytologie réflexe"))))

# --- couverture 2026-12 (vague 38) ---
C(Carte("kepi-f3-inf1", "290-10", "etiologies", "Cancers : agents infectieux", "match", 2,
    "Agent infectieux et cancer associé : appariez.",
    ["Appariement"],
    ["Oncologie", "Infection"],
    "Infections",
    "Facteurs de risque de cancer en France : tabac (premier facteur évitable), alcool, alimentation et surpoids, inactivité physique, UV, agents infectieux (≈ 4 %), expositions professionnelles ; environ 40 % des cancers attribuables à des facteurs modifiables ; agents infectieux : HPV (col, oropharynx, anus), VHB et VHC (foie), H. pylori (estomac), EBV (nasopharynx, lymphomes), HHV-8 (Kaposi).",
    CIRC, saisie=appariement(("Papillomavirus", "Cancer du col"), ("Helicobacter pylori", "Cancer gastrique"), ("Virus d’Epstein-Barr", "Cancer du nasopharynx"), ("Virus de l’hépatite B", "Carcinome hépatocellulaire"))))
C(Carte("kepi-f3-gen1", "290-11", "etiologies", "Prédispositions génétiques", "match", 2,
    "Syndrome héréditaire et cancers : appariez.",
    ["Appariement"],
    ["Cancer", "Hérédité"],
    "Hérédité",
    "Facteurs de risque génétiques (5 à 10 % des cancers) : mutations BRCA1/2 (sein, ovaire, prostate, pancréas), syndrome de Lynch (côlon, endomètre, ovaire, voies urinaires), polypose adénomateuse familiale (APC : côlon), Li-Fraumeni (TP53 : sarcomes, sein, cerveau), NEM ; comportementaux (tabac, alcool, alimentation) et environnementaux ou professionnels (amiante, bois, benzène, rayonnements).",
    INCA, saisie=appariement(("BRCA1", "Sein et ovaire"), ("Syndrome de Lynch", "Côlon et endomètre"), ("Mutation APC", "Polypose colique"), ("TP53 constitutionnel", "Sarcomes de l’enfant"))))

# --- couverture 2026-12 (vague 40) ---
C(Carte("kepi-h3-fdr1", "290-17", "sante-publique", "Cancer du poumon : facteurs de risque", "truefalse", 2,
    "Facteurs de risque du cancer du poumon : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poumon", "Tabac"],
    "Risques",
    "Cancer du poumon : tabac responsable d’≈ 80-90 % des cas, risque lié surtout à la durée plus qu’à la quantité ; radon deuxième cause en population générale ; amiante, pollution atmosphérique, antécédent d’irradiation thoracique.",
    INCA, saisie=vrai_faux("V Risque lié surtout à la durée du tabagisme | Risque lié surtout à la quantité quotidienne", "V Radon deuxième cause en population générale | Amiante deuxième cause en population générale", "F Tabac en cause dans ≈ 30 % des cas | Tabac en cause dans ≈ 80-90 % des cas")))
C(Carte("kepi-h3-mode1", "290-19", "sante-publique", "Cancers : facteurs liés au mode de vie", "match", 2,
    "Associer chaque facteur de mode de vie à un cancer lié",
    ["Appariement"],
    ["Cancer", "Mode de vie"],
    "Facteurs",
    "Alcool : risque dès la première consommation (bouche, œsophage, foie, sein, côlon) ; surpoids et obésité : sein après la ménopause, endomètre, rein, pancréas ; régime pauvre en fibres : côlon ; sédentarité : côlon, sein.",
    INCA, saisie=appariement(("Alcool", "Risque dès la première consommation"), ("Obésité", "Sein après la ménopause"), ("Régime pauvre en fibres", "Côlon"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("kepi-i3-sein1", "290-16", "sante-publique", "Cancer du sein : facteurs de risque", "multiple", 2,
    "Histoire gynécologique et lésions mammaires : facteurs majorant le risque ?",
    ["Première grossesse tardive", "Hyperplasie atypique", "Antécédent personnel de cancer du sein"],
    ["Mammographie", "Hormones"],
    "Risques",
    "Facteurs de risque du cancer du sein : âge, mutation BRCA, antécédent personnel de cancer du sein, lésion atypique (hyperplasie atypique, carcinome lobulaire in situ), irradiation thoracique, exposition hormonale longue (puberté précoce, ménopause tardive, première grossesse tardive, nulliparité), THM ; dépistage organisé de 50 à 74 ans chez la femme sans antécédent.",
    INCA, saisie=multiple("+Première grossesse tardive", "+Hyperplasie atypique", "+Antécédent personnel de cancer du sein", "Allaitement prolongé", "Ménarche tardive")))
C(Carte("kepi-i3-gyn1", "290-13", "sante-publique", "Cancers gynécologiques : facteurs", "match", 3,
    "Associer chaque facteur de risque au cancer gynécologique",
    ["Appariement"],
    ["Femme", "Cancer"],
    "Facteurs",
    "Col utérin : HPV, tabac, immunodépression ; endomètre : obésité post-ménopausique, œstrogènes seuls, tamoxifène, syndrome de Lynch (mutation des gènes de réparation des mésappariements, qui expose aussi au cancer colorectal) ; ovaire : BRCA, la contraception orale protège ; sein : BRCA, exposition hormonale.",
    INCA, saisie=appariement(("Col utérin", "Papillomavirus"), ("Endomètre", "Obésité post-ménopausique"), ("Ovaire", "Protection par la pilule"), ("Syndrome de Lynch", "Endomètre et côlon"))))
C(Carte("kepi-i3-ccr1", "290-14", "sante-publique", "Cancer colorectal : niveaux de risque", "match", 3,
    "Associer chaque situation à son niveau de risque colorectal",
    ["Appariement"],
    ["Côlon", "Dépistage"],
    "Niveaux",
    "Risque moyen : 50-74 ans sans antécédent (test immunologique) ; risque élevé : parent au premier degré atteint avant 65 ans, antécédent personnel d’adénome avancé ou de cancer, MICI (coloscopie) ; très élevé : polypose adénomateuse familiale, syndrome de Lynch (consultation d’oncogénétique) ; autres facteurs : viande rouge, charcuterie, alcool, tabac, obésité.",
    HAS_CCR, saisie=appariement(("50-74 ans sans antécédent", "Risque moyen"), ("Parent au premier degré avant 65 ans", "Risque élevé"), ("Polypose adénomateuse familiale", "Risque très élevé"))))

# --- couverture 2026-12 (vague 42) ---
C(Carte("kepi-j3-prev1", "290-20", "sante-publique", "Niveaux de prévention", "match", 1,
    "Associer chaque niveau de prévention à un exemple",
    ["Appariement"],
    ["Prévention", "Tumeur"],
    "Niveaux",
    "Prévention primaire : éviter l’apparition de la maladie, réduit l’incidence (arrêt du tabac, vaccination HPV) ; secondaire : réduire la gravité en détectant tôt, réduit la prévalence (test immunologique fécal) ; tertiaire : limiter rechutes et séquelles (activité physique adaptée après cancer).",
    INCA, saisie=appariement(("Primaire", "Arrêt du tabac"), ("Secondaire", "Test immunologique fécal"), ("Tertiaire", "Activité physique adaptée après cancer"))))

# --- couverture 2026-12 (vague 44) ---
C(Carte("kepi-l3-fdr1", "290-11", "sante-publique", "Cancers : facteurs de risque", "truefalse", 2,
    "Facteurs de risque de cancer : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cancer", "Risque"],
    "Facteurs",
    "Facteurs de risque évitables de cancer en France : tabac (premier), alcool (sans seuil sans risque), alimentation, surpoids, inactivité, infections (HPV, VHB, VHC, Helicobacter pylori), UV, expositions professionnelles (amiante, poussières de bois : adénocarcinome de l’ethmoïde, benzène, reconnus en maladie professionnelle) ; facteurs génétiques héréditaires : 5 à 10 % des cancers (BRCA, syndrome de Lynch, polypose adénomateuse familiale).",
    INCA, saisie=vrai_faux("V Alcool : pas de seuil sans risque | Alcool : sans risque sous 2 verres", "V Helicobacter pylori : cancer gastrique | Helicobacter pylori : cancer du côlon", "F Facteurs héréditaires : la moitié des cancers | Facteurs héréditaires : 5 à 10 % des cancers")))
C(Carte("kepi-l3-att1", "290-10", "sante-publique", "Cancers attribuables", "match", 2,
    "Associer chaque facteur à sa part de cancers attribuables en France",
    ["Appariement"],
    ["Cancer", "Prévention"],
    "Fractions attribuables",
    "Cancers attribuables en France (CIRC 2018) : environ 40 % des cancers sont attribuables à des facteurs modifiables ; tabac ≈ 20 % (premier facteur évitable), alcool ≈ 8 %, alimentation et surpoids ≈ 5 % chacun, agents infectieux ≈ 4 %, expositions professionnelles ≈ 3 %, UV ≈ 3 %.",
    CIRC, saisie=appariement(("Tabac", "≈ 20 %"), ("Alcool", "≈ 8 %"), ("Agents infectieux", "≈ 4 %"), ("Ensemble des facteurs modifiables", "≈ 40 %"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("kepi-n3-poum1", "290-17", "sante-publique", "Cancer du poumon : facteurs de risque", "multiple", 2,
    "Cancer du poumon : facteurs de risque reconnus ?",
    ["Radon", "Amiante", "Gaz d’échappement diesel", "Irradiation thoracique"],
    ["Poumon", "Exposition"],
    "Facteurs",
    "Le tabac (actif et passif) est de loin le premier facteur de risque du cancer du poumon ; autres : amiante, radon, gaz d’échappement diesel, silice, pollution atmosphérique, antécédent d’irradiation thoracique ; les expositions professionnelles ouvrent droit à une reconnaissance en maladie professionnelle ; effet multiplicatif tabac-amiante.",
    CIRC, saisie=multiple("+Radon", "+Amiante", "+Gaz d’échappement diesel", "+Irradiation thoracique", "Consommation de café", "Excès de laitages")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("kepi-ov2-alc1", "290-10", "sante-publique", "Cancers attribuables à l’alcool", "unique", 3,
    "France : part des nouveaux cancers attribuables à l’alcool ?",
    ["Environ 8 %"],
    ["Boisson", "Prévention"],
    "Fraction",
    "Cancers attribuables en France (CIRC 2015) : tabac ≈ 20 %, alcool ≈ 8 % (2e facteur évitable : bouche, pharynx, larynx, œsophage, foie, côlon-rectum, sein), alimentation déséquilibrée et surpoids ≈ 5 % chacun, agents infectieux ≈ 4 % ; environ 40 % des cancers sont attribuables à des facteurs modifiables.",
    CIRC, saisie=unique("+Environ 8 %", "Environ 1 %", "Environ 20 %", "Environ 40 %")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("kepi-q3-ina1", "290-10", "sante-publique", "Cancers attribuables : inactivité physique", "unique", 2,
    "France : part des cancers attribuables à l’inactivité physique ?",
    ["≈ 1 %"],
    ["Épidémiologie", "Prévention"],
    "Part",
    "Cancers attribuables en France (CIRC 2015) : environ 40 % liés à des facteurs modifiables ; tabac premier facteur évitable (≈ 20 %), alcool ≈ 8 %, alimentation ≈ 5 % et surpoids ≈ 5 % chacun, agents infectieux ≈ 4 %, expositions professionnelles ≈ 4 %, UV ≈ 3 %, inactivité physique ≈ 1 %.",
    CIRC, saisie=unique("+≈ 1 %", "≈ 10 %", "≈ 20 %", "≈ 30 %")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("kepi-t3-ade1", "290-09", "sante-publique", "Adénome avancé : niveau de risque", "unique", 2,
    "Cancer colorectal : niveau de risque d’un antécédent personnel d’adénome avancé ?",
    ["Élevé"],
    ["Côlon", "Dépistage"],
    "Niveau",
    "Niveaux de risque du cancer colorectal, ils déterminent la stratégie de dépistage : moyen (population de 50 à 74 ans, test immunologique), élevé (antécédent personnel d’adénome avancé ou de cancer, antécédent familial au premier degré, MICI : coloscopie), très élevé (syndrome de Lynch, polypose adénomateuse familiale : consultation d’oncogénétique).",
    HAS_CCR, saisie=unique("+Élevé", "Moyen", "Très élevé", "Faible")))
C(Carte("kepi-t3-pds1", "290-10", "sante-publique", "Surpoids et cancers en France", "unique", 2,
    "France : part des cancers attribuables au surpoids et à l’obésité ?",
    ["Environ 5 %"],
    ["Poids", "Cancer"],
    "Part",
    "Cancers attribuables en France (CIRC 2018) : environ 40 % liés à des facteurs modifiables ; tabac ≈ 20 %, alcool ≈ 8 %, alimentation et surpoids ≈ 5 % chacun, agents infectieux ≈ 4 %, expositions professionnelles ≈ 4 %, UV ≈ 3 %, inactivité physique ≈ 1 %.",
    CIRC, saisie=unique("+Environ 5 %", "Environ 20 % des cas", "Environ 40 % des cas", "Moins de 0,1 % des cas")))
C(Carte("kepi-t3-pro1", "290-15", "etiologies", "Prostate : risque familial", "truefalse", 2,
    "Cancer de la prostate : facteurs de risque familiaux et ethniques, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Prostate", "Famille"],
    "Risque",
    "Cancer de la prostate : facteurs de risque non modifiables, âge, origine afro-antillaise, antécédents familiaux ; risque élevé si au moins deux parents au premier degré atteints ou un parent jeune (forme héréditaire : 3 cas, ou 2 cas avant 55 ans) ; mutations BRCA2.",
    HAS_PROST, saisie=vrai_faux("V Deux apparentés au premier degré : risque élevé | Un apparenté au second degré : risque élevé", "V Parent atteint jeune : risque accru | Âge du parent atteint sans importance", "V Origine afro-antillaise : risque accru | Origine afro-antillaise : risque diminué")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("kepi-u3-mor1", "290-03", "sante-publique", "Cancer : première cause de mortalité", "unique", 2,
    "France : cancer responsable du plus grand nombre de décès par cancer ?",
    ["Poumon"],
    ["Cancer", "Mortalité"],
    "Cancer",
    "Épidémiologie des cancers en France : ≈ 430 000 nouveaux cas par an ; cancers les plus fréquents : prostate (homme), sein (femme), puis poumon et côlon-rectum ; première cause de décès chez l’homme et première ou deuxième chez la femme ; cancer du poumon : premier en mortalité tous sexes confondus ; mortalité standardisée en baisse.",
    INCA, saisie=unique("+Poumon", "Sein", "Prostate", "Thyroïde")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("kepi-ov1-hpv", "290-28", "seuils", "Col : passage au test HPV", "unique", 3,
    "Dépistage du cancer du col : âge du passage de la cytologie au test HPV ?",
    ["Âge de 30 ans"],
    ["HPV-HR", "5 ans"],
    "Dépistage organisé",
    "Dépistage organisé du cancer du col (HAS 2019) : de 25 à 29 ans, examen cytologique (deux tests à 1 an d’intervalle puis à 3 ans) ; de 30 à 65 ans, test HPV à haut risque tous les 5 ans (3 ans après le dernier examen cytologique normal) ; autoprélèvement vaginal possible pour les femmes non dépistées.",
    HAS_HPV, saisie=unique("+Âge de 30 ans", "Âge de 25 ans", "Âge de 40 ans", "Âge de 50 ans")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-290-01", "290-03", "sante-publique", "Épidémiologie des cancers", "unique", 4,
    "Cancer : quelle proportion est évitable par la prévention ?",
    ["Environ 40 %"],
    ["Tabac, alcool", "Mode de vie"],
    "Fréquence",
    "Tabac, alcool, alimentation, surpoids : près de 4 cancers sur 10.",
    ("Santé publique France-Francim-HCL · Estimations nationales de l’incidence des cancers (2023)", "https://www.santepubliquefrance.fr"), saisie=unique("+Environ 40 %", "Environ 5 %", "Environ 90 %", "Moins de 1 %")))
C(Carte("v70-290-02", "290-06", "sante-publique", "Épidémiologie des cancers", "unique", 4,
    "Cancer de la prostate : quel rang de fréquence chez l’homme ?",
    ["Premier"],
    ["Devant le poumon", "Incidence"],
    "Santé publique",
    "Premier cancer masculin en incidence, troisième en mortalité.",
    ("INCa · Panorama des cancers en France (2024)", "https://www.e-cancer.fr"), saisie=unique("+Premier", "Troisième", "Cinquième", "Dixième")))
C(Carte("v70-290-03", "290-07", "sante-publique", "Épidémiologie des cancers", "unique", 4,
    "Cancer colorectal : âge médian au diagnostic ?",
    ["Environ 70 ans"],
    ["Dépistage dès 50 ans", "Deux sexes"],
    "Repère",
    "Âge médian : 71 ans chez l’homme, 73 ans chez la femme.",
    ("INCa · Panorama des cancers en France (2024)", "https://www.e-cancer.fr"), saisie=unique("+Environ 70 ans", "Environ 40 ans", "Environ 50 ans", "Environ 90 ans")))
C(Carte("v70-290-04", "290-08", "sante-publique", "Épidémiologie des cancers", "unique", 4,
    "Cancer du poumon : survie nette à 5 ans, ordre de grandeur ?",
    ["Environ 20 %"],
    ["Diagnostic tardif", "Mortalité"],
    "Proportion",
    "Survie nette ≈ 20 % : diagnostic souvent métastatique.",
    ("INCa · Panorama des cancers en France (2024)", "https://www.e-cancer.fr"), saisie=unique("+Environ 20 %", "Environ 60 %", "Environ 80 %", "Environ 95 %")))
C(Carte("v70-290-05", "290-24", "sante-publique", "Dépistage des cancers", "unique", 4,
    "Dépistages organisés des cancers en France : combien ?",
    ["3"],
    ["Sein, col, côlon", "Invitation"],
    "Nombre",
    "Sein, colorectal, col de l’utérus.",
    ("OMS · Principes et pratique du dépistage (Wilson et Jungner, 1968)", "https://www.who.int"), saisie=unique("+3", "1", "2", "10")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-290-06", "290-24", "sante-publique", "Dépistage des cancers", "unique", 5,
    "Test immunologique colorectal : quelle fréquence ?",
    ["Tous les 2 ans"],
    ["50 à 74 ans", "Sang dans les selles"],
    "Durée",
    "Positif dans 4 à 5 % des cas : coloscopie.",
    ("OMS · Principes et pratique du dépistage (Wilson et Jungner, 1968)", "https://www.who.int"), saisie=unique("+Tous les 2 ans", "Tous les 6 mois", "Tous les 10 ans", "Une fois dans la vie")))
C(Carte("v70-290-07", "290-25", "mecanismes", "Dépistage", "unique", 6,
    "Dépistage : quel biais allonge la survie sans repousser le décès ?",
    ["Avance au diagnostic"],
    ["Lead time", "Survie trompeuse"],
    "Mécanisme",
    "Seule la baisse de mortalité prouve l’utilité.",
    ("OMS · Principes et pratique du dépistage (Wilson et Jungner, 1968)", "https://www.who.int"), saisie=unique("+Avance au diagnostic", "Biais de mémoire", "Facteur de confusion", "Effet placebo")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-290-08", "290-15", "etiologies", "Cancer de la prostate", "unique", 7,
    "Cancer de la prostate et tabac : quel lien est établi ?",
    ["Mortalité accrue"],
    ["Incidence peu modifiée", "Récidives plus fréquentes"],
    "Étiologie",
    "Un argument de plus pour l’arrêt.",
    ("HAS · Dépistage du cancer de la prostate", "https://www.has-sante.fr"), saisie=unique("+Mortalité accrue", "Effet protecteur", "Dépistage inutile", "Aucun effet du sevrage")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-290-09", "290-14", "etiologies", "Cancer colorectal", "unique", 7,
    "Polypose adénomateuse familiale : dès quel âge l’endoscopie ?",
    ["10 à 12 ans"],
    ["Mutation APC", "Cancer quasi constant avant 40 ans"],
    "Repère",
    "Colectomie prophylactique.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+10 à 12 ans", "2 ans", "25 ans", "40 ans")))
C(Carte("v70-290-10", "290-14", "etiologies", "Cancer colorectal", "unique", 7,
    "Syndrome de Lynch : à quel rythme la coloscopie ?",
    ["Tous les 2 ans"],
    ["Dès 20 à 25 ans", "Chromo-endoscopie"],
    "Durée",
    "Transformation rapide des adénomes.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+Tous les 2 ans", "Tous les 7 ans", "Tous les 5 ans", "Une fois dans la vie")))
C(Carte("v70-290-11", "290-16", "signes", "Cancer du sein", "unique", 7,
    "Densité mammaire très élevée : quelles conséquences ?",
    ["Risque accru, mammographie moins sensible"],
    ["Type D", "Échographie associée"],
    "Sémiologie",
    "Classification ACR de A à D.",
    ("HAS · Dépistage du cancer du sein en France", "https://www.has-sante.fr"), saisie=unique("+Risque accru, mammographie moins sensible", "Risque nul", "Mammographie contre-indiquée", "Cancer certain")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-290-12", "290-18", "sante-publique", "Cancers professionnels", "unique", 7,
    "Mésothéliome : quel délai moyen après l’exposition ?",
    ["30 à 40 ans"],
    ["Amiante", "Déclaration obligatoire"],
    "Échéance",
    "Maladie professionnelle, FIVA.",
    ("INCa · Panorama des cancers en France (2024)", "https://www.e-cancer.fr"), saisie=unique("+30 à 40 ans", "1 an", "5 ans", "10 ans")))
C(Carte("v70-290-13", "290-22", "sante-publique", "Prévention", "unique", 7,
    "Prévention quaternaire : quel but ?",
    ["Éviter la surmédicalisation"],
    ["Actes inutiles ou délétères", "Déprescription"],
    "Santé publique",
    "Primaire, secondaire, tertiaire avant elle.",
    ("INCa · Panorama des cancers en France (2024)", "https://www.e-cancer.fr"), saisie=unique("+Éviter la surmédicalisation", "Vacciner", "Dépister tôt", "Rééduquer")))
C(Carte("v70-290-14", "290-23", "sante-publique", "Prévention", "unique", 7,
    "Cancer du col : quel comportement double le risque chez la femme infectée ?",
    ["Tabagisme"],
    ["Clairance virale diminuée", "Cofacteur"],
    "Santé publique",
    "Immunodépression également.",
    ("HAS · Vaccination HPV, rattrapage jusqu’à 26 ans (2025)", "https://www.has-sante.fr"), saisie=unique("+Tabagisme", "Sport intensif", "Régime végétarien", "Allaitement")))
C(Carte("v70-290-15", "290-24", "sante-publique", "Dépistage", "unique", 7,
    "Dépistage organisé des cancers : quelle population invite-t-on ?",
    ["Risque moyen, sans symptôme"],
    ["Tranche d’âge définie", "Invitation nominative"],
    "Santé publique",
    "Risque élevé : suivi spécifique.",
    ("OMS · Principes et pratique du dépistage (Wilson et Jungner, 1968)", "https://www.who.int"), saisie=unique("+Risque moyen, sans symptôme", "Malades connus", "Sujets symptomatiques", "Porteurs de mutation")))
C(Carte("v70-290-16", "290-25", "sante-publique", "Dépistage", "unique", 7,
    "Dépistage : quel biais surreprésente les cancers peu agressifs ?",
    ["Biais de temps d’évolution"],
    ["Tumeurs indolentes", "Survie faussement meilleure"],
    "Santé publique",
    "Length-time bias.",
    ("OMS · Principes et pratique du dépistage (Wilson et Jungner, 1968)", "https://www.who.int"), saisie=unique("+Biais de temps d’évolution", "Biais d’observance", "Biais de confusion", "Biais de classement")))
C(Carte("v70-290-17", "290-27", "sante-publique", "Dépistage", "unique", 7,
    "Test immunologique fécal positif : quelle part de cancers à la coloscopie ?",
    ["≈ 5 à 8 %"],
    ["Adénomes : un tiers environ", "Coloscopie dans le mois"],
    "Exploration",
    "Environ 4 % de tests positifs.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+≈ 5 à 8 %", "≈ 50 %", "≈ 90 %", "≈ 25 %")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-290-18", "290-02", "sante-publique", "Registres de cancers", "unique", 7,
    "Registre de cancers : quel indicateur produit-il en propre ?",
    ["Incidence"],
    ["Tous les nouveaux cas d’un territoire", "Mortalité : certificats"],
    "Santé publique",
    "Réseau Francim.",
    ("Santé publique France-Francim-HCL · Estimations nationales de l’incidence des cancers (2023)", "https://www.santepubliquefrance.fr"), saisie=unique("+Incidence", "Mortalité", "Coût", "Satisfaction")))
C(Carte("v70-290-19", "290-21", "sante-publique", "HPV", "unique", 7,
    "HPV : combien de types à haut risque retrouve-t-on dans les tests de dépistage ?",
    ["≈ 14"],
    ["16 et 18 en tête", "Test tous les 5 ans"],
    "Santé publique",
    "De 30 à 65 ans.",
    ("INCa · Panorama des cancers en France (2024)", "https://www.e-cancer.fr"), saisie=unique("+≈ 14", "≈ 200", "100", "50")))
C(Carte("v71-290-01", "290-27", "sante-publique", "Dépistage colorectal", "unique", 3,
    "Kit de dépistage colorectal : quel professionnel le remet sans ordonnance, hors cabinet ?",
    ["Pharmacien"],
    ["Test immunologique", "50 à 74 ans"],
    "Professionnel",
    "Depuis 2022, la remise en officine complète celle du médecin. La commande en ligne est aussi possible.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+Pharmacien", "Dentiste", "Orthoptiste", "Ambulancier")))
C(Carte("v71-290-02", "290-27", "sante-publique", "Dépistage colorectal", "unique", 7,
    "Kit de dépistage colorectal : quel professionnel s’ajoute en 2026 ?",
    ["Infirmier"],
    ["Arrêté de mars 2026", "Remise du test"],
    "Professionnel",
    "Les infirmiers diplômés d’État peuvent le remettre, après les médecins et les pharmaciens.",
    ("Programme de dépistage, INCa, 2026", "https://en-www.cancer.fr/content/download/130133/file/PPT%20de%20formation%20du%20programme%20DOCCR%20202605%20v3.pdf?version=4"), saisie=unique("+Infirmier", "Orthophoniste", "Ostéopathe", "Assistant social")))
C(Carte("v71-290-03", "290-27", "seuils", "Dépistage colorectal", "unique", 7,
    "Coloscopie normale : combien d’années avant de reprendre le dépistage organisé ?",
    ["5 ans"],
    ["Risque moyen", "Exclusion temporaire"],
    "Délai",
    "Une coloscopie de qualité protège plusieurs années. Le test immunologique reprend ensuite tous les deux ans.",
    ("Programme de dépistage, INCa, 2026", "https://en-www.cancer.fr/content/download/130133/file/PPT%20de%20formation%20du%20programme%20DOCCR%20202605%20v3.pdf?version=4"), saisie=unique("+5 ans", "1 an", "2 ans", "15 ans")))
C(Carte("v71-290-04", "290-27", "biologie", "Dépistage colorectal", "unique", 4,
    "Test immunologique fécal : que détecte-t-il ?",
    ["Hémoglobine humaine"],
    ["Anticorps", "Saignement occulte"],
    "Cible",
    "Ses anticorps ne reconnaissent que le sang humain : aucun régime n’est nécessaire avant le prélèvement.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+Hémoglobine humaine", "ADN tumoral", "Antigène carcinoembryonnaire", "Calprotectine")))
C(Carte("v71-290-05", "290-27", "biologie", "Dépistage colorectal", "unique", 3,
    "Kit de dépistage colorectal : combien de prélèvements de selles ?",
    ["1"],
    ["Fait à la maison", "Envoi postal"],
    "Nombre",
    "Un seul prélèvement suffit avec le test immunologique. L’ancien test au gaïac en demandait six.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+1", "2", "3", "6")))
C(Carte("v71-290-06", "290-16", "etiologies", "Très haut risque", "unique", 5,
    "Cancer du sein à 34 ans chez la mère et la tante : quelle mutation chercher ?",
    ["BRCA1"],
    ["Oncogénétique", "Ovaire"],
    "Gène",
    "Le risque de cancer du sein atteint environ 70 % à 80 ans. BRCA2 et PALB2 sont aussi testés.",
    ("HAS · Dépistage du cancer du sein en France", "https://www.has-sante.fr"), saisie=unique("+BRCA1", "JAK2", "HFE", "CFTR")))
C(Carte("v71-290-07", "290-16", "prises-en-charge", "Surveillance rapprochée", "unique", 7,
    "Femme de 31 ans porteuse de BRCA2 : quel examen des seins chaque année ?",
    ["IRM mammaire"],
    ["Dès 30 ans", "Avant la mammographie"],
    "Examen",
    "La mammographie s’y ajoute avec une seule incidence avant 35 ans.",
    ("HAS · Dépistage du cancer du sein en France", "https://www.has-sante.fr"), saisie=unique("+IRM mammaire", "Scintigraphie", "Scanner thoracique", "Thermographie")))
C(Carte("v71-290-08", "290-16", "mecanismes", "Seins denses", "unique", 6,
    "Seins de densité D à la mammographie : quel est le défaut de l’examen ?",
    ["Mammographie moins sensible"],
    ["Cancer masqué", "Échographie complémentaire"],
    "Défaut",
    "La glande dense est blanche comme la tumeur. Le risque de cancer est lui aussi plus élevé.",
    ("HAS · Dépistage du cancer du sein en France", "https://www.has-sante.fr"), saisie=unique("+Mammographie moins sensible", "Mammographie plus irradiante", "Mammographie plus douloureuse", "Mammographie moins chère")))
C(Carte("v71-290-09", "290-27", "prises-en-charge", "Lynch et côlon", "unique", 7,
    "Tous les combien d’années surveille-t-on le côlon dans le syndrome de Lynch ?",
    ["1 à 2 ans"],
    ["Dès 20 à 25 ans", "Chromoendoscopie"],
    "Intervalle",
    "L’endomètre se surveille aussi, dès 30 à 35 ans.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+1 à 2 ans", "5 ans", "10 ans", "15 ans")))
C(Carte("v71-290-10", "290-27", "prises-en-charge", "Parent au premier degré", "unique", 5,
    "Parent atteint d’un cancer du côlon avant 65 ans : première coloscopie à quel âge ?",
    ["45 ans"],
    ["Ou dix ans avant le cas familial", "Tous les cinq ans"],
    "Âge",
    "On prend la date la plus précoce des deux.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+45 ans", "25 ans", "60 ans", "74 ans")))
C(Carte("v71-290-11", "290-27", "sante-publique", "Kit sans rendez-vous", "unique", 3,
    "Quel professionnel de ville délivre le test de selles sans consultation ?",
    ["Pharmacien"],
    ["Après quelques questions", "50 à 74 ans"],
    "Professionnel",
    "On peut aussi le commander en ligne après réception de l’invitation.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+Pharmacien", "Dentiste", "Opticien", "Kinésithérapeute")))
C(Carte("v71-290-12", "290-27", "biologie", "Sang dans les selles", "unique", 4,
    "Quelle molécule cherche le test du dépistage colorectal ?",
    ["Hémoglobine humaine"],
    ["Anticorps", "Pas de régime avant"],
    "Molécule",
    "La viande rouge ne fausse plus le résultat, contrairement à l’ancien test au gaïac.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+Hémoglobine humaine", "ADN de la tumeur", "ACE", "Calprotectine")))
C(Carte("v71-290-13", "290-27", "biologie", "Un seul geste", "unique", 2,
    "Combien d’échantillons de selles demande le kit de dépistage ?",
    ["1"],
    ["Tube envoyé par la poste", "Tous les deux ans"],
    "Nombre",
    "Un résultat positif conduit à une coloscopie sous un mois.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+1", "3", "6", "10")))
C(Carte("v71-290-14", "290-23", "medicaments", "Vaccin du collégien", "unique", 3,
    "À quel âge vaccine-t-on les garçons contre les papillomavirus ?",
    ["11 à 14 ans"],
    ["Deux doses", "Comme les filles"],
    "Âge",
    "Le rattrapage est possible au-delà, avec trois doses à partir de 15 ans.",
    ("HAS · Vaccination HPV, rattrapage jusqu’à 26 ans (2025)", "https://www.has-sante.fr"), saisie=unique("+11 à 14 ans", "2 à 4 ans", "18 à 25 ans", "30 à 45 ans")))
C(Carte("v71-290-15", "290-23", "sante-publique", "Niveau de prévention", "unique", 5,
    "Un test HPV chez une femme sans symptôme relève de quelle prévention ?",
    ["Secondaire"],
    ["Lésion présente mais muette", "Vaccin : primaire"],
    "Niveau",
    "On agit avant les symptômes, sur une lésion déjà là.",
    ("HAS · Vaccination HPV, rattrapage jusqu’à 26 ans (2025)", "https://www.has-sante.fr"), saisie=unique("+Secondaire", "Primaire", "Tertiaire", "Quaternaire")))
C(Carte("v71-290-16", "290-23", "etiologies", "Tabac et col", "unique", 4,
    "Quelle habitude aide le papillomavirus à persister dans le col ?",
    ["Tabagisme"],
    ["Risque doublé", "Immunité locale"],
    "Habitude",
    "L’arrêt favorise la disparition des lésions de bas grade.",
    ("HAS · Vaccination HPV, rattrapage jusqu’à 26 ans (2025)", "https://www.has-sante.fr"), saisie=unique("+Tabagisme", "Café", "Sport intensif", "Régime végétarien")))
C(Carte("v71-290-17", "290-16", "imagerie", "Mutation et seins", "unique", 6,
    "Quel examen annuel des seins propose-t-on dès 30 ans en cas de mutation BRCA1 ?",
    ["IRM mammaire"],
    ["Avec examen clinique semestriel", "Seins denses"],
    "Examen",
    "La mastectomie préventive se discute aussi, l’annexectomie dès 35 à 40 ans.",
    ("HAS · Dépistage du cancer du sein en France", "https://www.has-sante.fr"), saisie=unique("+IRM mammaire", "Mammographie seule", "Scanner", "Scintigraphie")))
C(Carte("v71-290-18", "290-13", "mecanismes", "Œstrogène sans frein", "unique", 5,
    "Quel mécanisme relie obésité et cancer de l’endomètre ?",
    ["Hyperœstrogénie"],
    ["Aromatase du tissu gras", "Non compensée"],
    "Mécanisme",
    "La progestérone manque pour s’opposer à la prolifération.",
    ("INCa · Panorama des cancers en France (2024)", "https://www.e-cancer.fr"), saisie=unique("+Hyperœstrogénie", "Hypoglycémie", "Hypoxie", "Hyperandrogénie pure")))
C(Carte("v71-290-19", "290-13", "sante-publique", "Protéger l’ovaire", "unique", 5,
    "Quel traitement réduit le risque de cancer de l’ovaire ?",
    ["Contraception orale"],
    ["Moins d’ovulations", "Cinq ans et plus"],
    "Traitement",
    "L’allaitement et les grossesses protègent aussi.",
    ("INCa · Panorama des cancers en France (2024)", "https://www.e-cancer.fr"), saisie=unique("+Contraception orale", "Traitement hormonal de la ménopause", "Tamoxifène", "Stimulation ovarienne")))
C(Carte("v71-290-20", "290-13", "mecanismes", "Réparation défaillante", "unique", 8,
    "Quelle fonction assurent MLH1 et MSH2 ?",
    ["Réparation des mésappariements"],
    ["Syndrome de Lynch", "Instabilité microsatellitaire"],
    "Fonction",
    "BRCA1 et BRCA2 réparent, eux, les cassures double brin.",
    ("INCa · Panorama des cancers en France (2024)", "https://www.e-cancer.fr"), saisie=unique("+Réparation des mésappariements", "Synthèse du collagène", "Transport du fer", "Réparation des cassures double brin")))
C(Carte("v71-290-21", "290-24", "sante-publique", "Mammographie organisée", "unique", 3,
    "À quelle fréquence une femme de 60 ans est-elle invitée pour ses seins ?",
    ["Tous les 2 ans"],
    ["De 50 à 74 ans", "Double lecture"],
    "Rythme",
    "Le test immunologique colorectal suit le même rythme.",
    ("OMS · Principes et pratique du dépistage (Wilson et Jungner, 1968)", "https://www.who.int"), saisie=unique("+Tous les 2 ans", "Tous les ans", "Tous les 4 ans", "Tous les 6 mois")))
C(Carte("v71-290-22", "290-08", "sante-publique", "Un pronostic sombre", "unique", 3,
    "Cancer bronchique, tous stades confondus : quelle part des malades vit cinq ans après ?",
    ["Environ 20 %"],
    ["Découverte tardive", "Mieux chez la femme"],
    "Proportion",
    "Les formes opérées font beaucoup mieux.",
    ("INCa · Panorama des cancers en France (2024)", "https://www.e-cancer.fr"), saisie=unique("+Environ 20 %", "Environ 1 %", "Environ 50 %", "Environ 85 %")))
C(Carte("v71-290-23", "290-10", "etiologies", "Un cancer sur cinq", "unique", 1,
    "Quel facteur explique à lui seul près de 20 % des cancers français ?",
    ["Tabac"],
    ["Poumon, vessie, VADS", "Devant l’alcool"],
    "Facteur",
    "L’alcool vient ensuite, vers 8 %.",
    ("CIRC · Cancers attribuables aux modes de vie et à l’environnement en France (2018)", "https://www.iarc.who.int"), saisie=unique("+Tabac", "Alcool", "Rayons UV", "Obésité")))
C(Carte("v71-290-24", "290-10", "etiologies", "Bouger compte un peu", "unique", 5,
    "Tabac 20 %, alcool 8 %, et le manque d’exercice : quelle part des cancers ?",
    ["≈ 1 %"],
    ["Faible part, mais modifiable", "Sein, côlon, endomètre"],
    "Part",
    "L’effet concerne surtout côlon, sein et endomètre.",
    ("CIRC · Cancers attribuables aux modes de vie et à l’environnement en France (2018)", "https://www.iarc.who.int"), saisie=unique("+≈ 1 %", "≈ 15 %", "≈ 25 %", "≈ 40 %")))
C(Carte("v71-290-25", "290-15", "etiologies", "Une origine à connaître", "unique", 2,
    "PSA dès 45 ans : quelle population est plus exposée ?",
    ["Origine afro-caribéenne"],
    ["Antilles", "Incidence plus élevée"],
    "Facteur",
    "L’incidence est très élevée aux Antilles.",
    ("HAS · Dépistage du cancer de la prostate", "https://www.has-sante.fr"), saisie=unique("+Origine afro-caribéenne", "Origine scandinave", "Origine japonaise", "Origine alpine")))
C(Carte("v71-290-26", "290-15", "etiologies", "Fumer aggrave le pronostic", "unique", 2,
    "Fumeur atteint d’un cancer de la prostate : quel effet sur le pronostic ?",
    ["Mortalité accrue"],
    ["Sevrage au diagnostic", "Récidives"],
    "Effet",
    "Le sevrage est conseillé dès l’annonce.",
    ("HAS · Dépistage du cancer de la prostate", "https://www.has-sante.fr"), saisie=unique("+Mortalité accrue", "Guérison plus rapide", "Aucune influence", "Tumeur moins agressive")))
C(Carte("v71-290-27", "290-15", "sante-publique", "Une affaire de famille", "unique", 3,
    "Père, frère et oncle atteints à la prostate : quel critère de forme héréditaire ?",
    ["Trois cas chez des apparentés"],
    ["Ou deux avant 55 ans", "BRCA2"],
    "Critère",
    "Deux cas avant 55 ans suffisent aussi.",
    ("HAS · Dépistage du cancer de la prostate", "https://www.has-sante.fr"), saisie=unique("+Trois cas chez des apparentés", "Un seul cas après 80 ans", "Deux cousins par alliance", "Un cas et un PSA élevé")))
C(Carte("v71-290-28", "290-14", "mecanismes", "Côlon et utérus", "unique", 1,
    "Quel syndrome digestif vient d’un défaut de réparation de l’ADN ?",
    ["Syndrome de Lynch"],
    ["Instabilité microsatellitaire", "Gènes MMR"],
    "Prédisposition",
    "Il vient d’un défaut de réparation de l’ADN.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+Syndrome de Lynch", "Syndrome de Peutz-Jeghers", "Syndrome de Li-Fraumeni", "Syndrome de Cowden")))
C(Carte("v71-290-29", "290-14", "seuils", "Une surveillance avant le collège", "unique", 2,
    "Enfant porteur d’une mutation du gène APC : à quel âge débuter l’endoscopie ?",
    ["10 à 12 ans"],
    ["Centaines de polypes", "Colectomie à prévoir"],
    "Âge",
    "Les adénomes apparaissent à l’adolescence.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+10 à 12 ans", "2 à 3 ans", "18 à 20 ans", "30 ans")))
C(Carte("v71-290-30", "290-14", "seuils", "Un suivi serré", "unique", 2,
    "Porteur d’une mutation MSH2 : quel intervalle entre deux coloscopies ?",
    ["Tous les 2 ans"],
    ["Dès le début de l’âge adulte", "Chromoendoscopie"],
    "Rythme",
    "L’adénome y devient cancer très vite.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+Tous les 2 ans", "Tous les 5 ans", "Tous les 10 ans", "Tous les 6 mois")))
C(Carte("v71-290-31", "290-14", "seuils", "Un côlon enflammé dix ans", "unique", 2,
    "Rectocolite étendue depuis dix ans : quel niveau de risque colorectal ?",
    ["Élevé"],
    ["Coloscopies de suivi", "Test fécal inadapté"],
    "Niveau",
    "Des coloscopies avec biopsies remplacent le test fécal.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+Élevé", "Moyen", "Nul", "Identique à la population générale")))
C(Carte("v71-290-32", "290-11", "sante-publique", "Juste derrière le tabac", "unique", 1,
    "Cancers évitables : quel toxique vient au deuxième rang en France ?",
    ["Alcool"],
    ["8 % des cancers environ", "Foie, sein, côlon"],
    "Toxique",
    "Il cause environ 8 % des cancers.",
    ("CIRC · Cancers attribuables aux modes de vie et à l’environnement en France (2018)", "https://www.iarc.who.int"), saisie=unique("+Alcool", "Amiante", "Soleil", "Pollution de l’air")))
C(Carte("v71-290-33", "290-11", "etiologies", "Copeaux et narines", "unique", 2,
    "Tableau 47, obstruction nasale unilatérale : quelle tumeur ?",
    ["Adénocarcinome de l’ethmoïde"],
    ["Tableau 47", "Obstruction nasale d’un seul côté"],
    "Cancer",
    "Il figure au tableau 47.",
    ("CIRC · Cancers attribuables aux modes de vie et à l’environnement en France (2018)", "https://www.iarc.who.int"), saisie=unique("+Adénocarcinome de l’ethmoïde", "Cancer du cavum", "Carcinome de la langue", "Lymphome amygdalien")))
C(Carte("v71-290-34", "290-11", "seuils", "Le poids des gènes", "unique", 2,
    "Sur cent cancers, combien relèvent d’une prédisposition héréditaire ?",
    ["5 à 10 %"],
    ["BRCA, syndrome de Lynch", "Consultation d’oncogénétique"],
    "Proportion",
    "BRCA et le syndrome de Lynch en sont des exemples.",
    ("CIRC · Cancers attribuables aux modes de vie et à l’environnement en France (2018)", "https://www.iarc.who.int"), saisie=unique("+5 à 10 %", "1 pour mille", "30 à 40 %", "60 à 70 %")))
C(Carte("v71-290-35", "290-20", "sante-publique", "Agir en amont", "unique", 1,
    "Vaccin contre l’hépatite B et cancer du foie : quel effet de santé publique ?",
    ["Réduire l’incidence"],
    ["Agit avant la maladie", "Tabac, alcool, vaccins"],
    "Effet",
    "Le dépistage relève, lui, de la prévention secondaire.",
    ("INCa · Panorama des cancers en France (2024)", "https://www.e-cancer.fr"), saisie=unique("+Réduire l’incidence", "Réduire la létalité", "Allonger la survie", "Diagnostiquer plus tôt")))
C(Carte("v71-290-36", "290-17", "etiologies", "Des années ou des paquets", "unique", 2,
    "Tabac et cancer bronchique : quel paramètre d’exposition compte le plus ?",
    ["La durée du tabagisme"],
    ["Commencer jeune aggrave", "Arrêter tôt protège"],
    "Paramètre",
    "Doubler la durée multiplie le risque par environ 20.",
    ("CIRC · Cancers attribuables aux modes de vie et à l’environnement en France (2018)", "https://www.iarc.who.int"), saisie=unique("+La durée du tabagisme", "Le nombre quotidien de cigarettes", "La marque fumée", "Le taux de goudron")))
C(Carte("v71-290-37", "290-16", "etiologies", "Hodgkin guéri", "unique", 3,
    "Quel antécédent de traitement place une femme à haut risque mammaire ?",
    ["Une irradiation thoracique"],
    ["Lymphome", "Avant 30 ans"],
    "Antécédent",
    "IRM et mammographie débutent huit ans après.",
    ("HAS · Dépistage du cancer du sein en France", "https://www.has-sante.fr"), saisie=unique("+Une irradiation thoracique", "Une appendicectomie", "Une cure d’iode 131", "Une amygdalectomie")))
C(Carte("v71-290-38", "290-16", "etiologies", "Après la ménopause, la graisse fabrique", "unique", 2,
    "Cancer du sein : quel facteur de risque modifiable après la ménopause ?",
    ["Une obésité"],
    ["Aromatase", "Tissu adipeux"],
    "Facteur",
    "Alcool et sédentarité comptent aussi.",
    ("HAS · Dépistage du cancer du sein en France", "https://www.has-sante.fr"), saisie=unique("+Une obésité", "Une maigreur", "Un végétarisme", "Une petite taille")))
C(Carte("v71-290-39", "290-16", "etiologies", "Pas de grossesse", "unique", 2,
    "Cancer du sein : quel antécédent obstétrical est un facteur de risque ?",
    ["La nulliparité"],
    ["Puberté précoce", "Cycles nombreux"],
    "Antécédent",
    "Une première grossesse après 30 ans l’augmente aussi.",
    ("HAS · Dépistage du cancer du sein en France", "https://www.has-sante.fr"), saisie=unique("+La nulliparité", "La multiparité", "L’allaitement prolongé", "La grossesse avant 20 ans")))
C(Carte("v71-290-40", "290-16", "etiologies", "Bénin, mais à surveiller", "unique", 3,
    "Biopsie mammaire : quelle lésion bénigne majore nettement le risque de cancer ?",
    ["Une hyperplasie atypique"],
    ["Surveillance annuelle", "Risque multiplié par quatre"],
    "Lésion",
    "Elle justifie une surveillance spécialisée.",
    ("HAS · Dépistage du cancer du sein en France", "https://www.has-sante.fr"), saisie=unique("+Une hyperplasie atypique", "Un kyste simple", "Un adénofibrome", "Un lipome")))
C(Carte("v71-290-41", "290-27", "sante-publique", "Le parent de 55 ans", "unique", 2,
    "Risque colorectal : père atteint à 55 ans, quel dépistage proposer ?",
    ["Une coloscopie"],
    ["Avant 65 ans", "45 ans"],
    "Dépistage",
    "On la débute à 45 ans ou 10 ans avant l’âge du cas index.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+Une coloscopie", "Un test immunologique fécal", "Un scanner annuel", "Un marqueur sanguin")))
C(Carte("v71-290-42", "290-27", "sante-publique", "Le kit dans la boîte aux lettres", "unique", 1,
    "Risque colorectal moyen, 50 à 74 ans : quel dépistage ?",
    ["Un test immunologique fécal"],
    ["Tous les deux ans", "Sans symptôme"],
    "Dépistage",
    "Un résultat positif conduit à la coloscopie.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+Un test immunologique fécal", "Une coloscopie tous les ans", "Un dosage de l’ACE", "Une radiographie")))
C(Carte("v71-290-43", "290-27", "sante-publique", "Tous les deux ans dès 20-25 ans", "unique", 2,
    "Syndrome de Lynch : quel dépistage colorectal, en plus de l’oncogénétique ?",
    ["Une coloscopie rapprochée"],
    ["MLH1, MSH2", "Endomètre"],
    "Dépistage",
    "Elle débute vers 20 à 25 ans.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+Une coloscopie rapprochée", "Un test fécal bisannuel", "Une coloscopie à 60 ans", "Une rectoscopie unique")))
C(Carte("v71-290-44", "290-25", "sante-publique", "Combien ça coûte ?", "unique", 2,
    "Critères d’un dépistage selon Wilson et Jungner : quelle condition économique ?",
    ["Un coût acceptable"],
    ["Dépenses de santé", "Équilibre"],
    "Condition",
    "Le dépistage doit aussi être continu, pas ponctuel.",
    ("OMS · Principes et pratique du dépistage (Wilson et Jungner, 1968)", "https://www.who.int"), saisie=unique("+Un coût acceptable", "Un bénéfice financier", "Une prise en charge privée", "Une gratuité totale du soin")))
C(Carte("v71-290-45", "290-09", "methodologie", "La force du lien compte aussi", "unique", 2,
    "Fraction attribuable dans la population : quelle mesure d’association entre dans le calcul ?",
    ["Le risque relatif"],
    ["Exposés contre non exposés", "Force du lien"],
    "Mesure",
    "La fréquence de l’exposition compte autant.",
    ("HAS · Dépistage du cancer colorectal, niveaux de risque", "https://www.has-sante.fr"), saisie=unique("+Le risque relatif", "Le coefficient kappa", "La valeur prédictive positive", "L’écart-type")))
C(Carte("v71-290-46", "290-23", "prises-en-charge", "Mieux que rien", "unique", 1,
    "Prévention primaire du cancer du col : que vaut le préservatif ?",
    ["Une protection partielle"],
    ["HPV", "Zones non couvertes"],
    "Valeur",
    "La vaccination reste la mesure la plus efficace.",
    ("HAS · Vaccination HPV, rattrapage jusqu’à 26 ans (2025)", "https://www.has-sante.fr"), saisie=unique("+Une protection partielle", "Une efficacité totale", "Une efficacité nulle", "Un risque accru")))
C(Carte("v71-290-47", "290-24", "sante-publique", "Ils vont bien", "unique", 1,
    "Vrai principe du dépistage des cancers : à qui s’adresse-t-il ?",
    ["À des personnes asymptomatiques"],
    ["Population cible", "Âge défini"],
    "Public",
    "Un symptôme impose une démarche diagnostique, pas un dépistage.",
    ("OMS · Principes et pratique du dépistage (Wilson et Jungner, 1968)", "https://www.who.int"), saisie=unique("+À des personnes asymptomatiques", "À des patients en rémission", "À des malades douloureux", "À des personnes hospitalisées")))
C(Carte("v71-290-48", "290-24", "sante-publique", "Un courrier pour tous", "unique", 1,
    "Dépistage organisé : quelle caractéristique manque au dépistage individuel ?",
    ["L’invitation de la population cible"],
    ["Courrier", "Égalité d’accès"],
    "Caractéristique",
    "Il comporte aussi un contrôle qualité.",
    ("OMS · Principes et pratique du dépistage (Wilson et Jungner, 1968)", "https://www.who.int"), saisie=unique("+L’invitation de la population cible", "La prescription médicale", "Le paiement à l’acte", "Le choix du laboratoire")))
C(Carte("v71-290-49", "290-22", "sante-publique", "Savoir s’abstenir", "unique", 6,
    "Refuser une IRM inutile pour une lombalgie simple : quel but de prévention ?",
    ["Éviter la surmédicalisation"],
    ["Primum non nocere", "Quaternaire"],
    "But",
    "Elle protège des examens et traitements sans bénéfice.",
    ("INCa · Panorama des cancers en France (2024)", "https://www.e-cancer.fr"), saisie=unique("+Éviter la surmédicalisation", "Éviter la maladie", "Dépister tôt", "Réduire les séquelles")))
C(Carte("v71-290-50", "290-25", "methodologie", "Les lents se laissent prendre", "unique", 7,
    "Tumeurs indolentes majoritaires parmi les cas dépistés : quel biais ?",
    ["Le biais de temps d’évolution"],
    ["Length bias", "Survie flatteuse"],
    "Biais",
    "Les cancers rapides apparaissent entre deux dépistages.",
    ("OMS · Principes et pratique du dépistage (Wilson et Jungner, 1968)", "https://www.who.int"), saisie=unique("+Le biais de temps d’évolution", "Le biais d’avance au diagnostic", "Le biais de classement", "Le biais de mémorisation")))
C(Carte("v71-290-51", "290-26", "sante-publique", "Tous les deux ans", "unique", 6,
    "Femme de 56 ans sans antécédent : que propose le programme national pour les seins ?",
    ["Une mammographie tous les deux ans"],
    ["50 à 74 ans", "Double lecture"],
    "Proposition",
    "Un examen clinique est fait le même jour.",
    ("HAS · Dépistage du cancer du sein en France", "https://www.has-sante.fr"), saisie=unique("+Une mammographie tous les deux ans", "Une IRM chaque année", "Une échographie tous les six mois", "Un frottis tous les cinq ans")))
C(Carte("v71-290-52", "290-19", "sante-publique", "Classée cancérogène par le CIRC", "unique", 6,
    "Aliments et cancer du côlon : lesquels limiter à 500 g et 150 g ?",
    ["Viande rouge et charcuterie"],
    ["Groupes 2A et 1", "Fer héminique"],
    "Aliments",
    "Les fibres et les laitages sont plutôt protecteurs.",
    ("CIRC · Cancers attribuables aux modes de vie et à l’environnement en France (2018)", "https://www.iarc.who.int"), saisie=unique("+Viande rouge et charcuterie", "Poisson gras et volaille", "Lait et fromage", "Pain et légumes secs")))
C(Carte("v71-290-53", "290-24", "sante-publique", "Pour qui sont ces invitations ?", "unique", 7,
    "Dépistage organisé : à quel niveau de risque s’adresse-t-il ?",
    ["Risque moyen, sans symptôme"],
    ["Invitation par courrier", "Tranche d’âge fixée"],
    "Niveau",
    "Les personnes à risque élevé ont un suivi à part.",
    ("OMS · Principes et pratique du dépistage (Wilson et Jungner, 1968)", "https://www.who.int"), saisie=unique("+Risque moyen, sans symptôme", "Risque élevé, avec symptômes", "Risque nul, toute la vie", "Risque génétique, dès 20 ans")))
C(Carte("v71-290-54", "290-03", "sante-publique", "Ce que l’on pourrait éviter", "unique", 4,
    "Tabac, alcool, poids : quelle part des cancers pourrait ne pas survenir ?",
    ["Environ 40 %"],
    ["Tabac en premier", "Vaccin HPV"],
    "Part",
    "L’alcool vient au deuxième rang des facteurs.",
    ("Santé publique France-Francim-HCL · Estimations nationales de l’incidence des cancers (2023)", "https://www.santepubliquefrance.fr"), saisie=unique("+Environ 40 %", "Environ 5 %", "Environ 90 %", "Environ 15 %")))
C(Carte("v71-290-55", "290-05", "sante-publique", "Un pronostic qui s’améliore", "unique", 4,
    "Cancer du sein en France : quelle survie nette à cinq ans ?",
    ["Proche de 90 %"],
    ["Dépistage", "Traitements ciblés"],
    "Survie",
    "Il reste pourtant la première cause de décès par cancer féminin.",
    ("INCa · Panorama des cancers en France (2024)", "https://www.e-cancer.fr"), saisie=unique("+Proche de 90 %", "Proche de 50 %", "Proche de 25 %", "Proche de 65 %")))
C(Carte("v71-290-56", "290-05", "sante-publique", "Chaque année en France", "unique", 5,
    "Tumeur maligne du sein : combien de femmes l’apprennent chaque année ?",
    ["≈ 60 000"],
    ["Premier cancer féminin", "Registres"],
    "Nombre",
    "Un cas sur cinq survient avant 50 ans.",
    ("INCa · Panorama des cancers en France (2024)", "https://www.e-cancer.fr"), saisie=unique("+≈ 60 000", "≈ 6 000", "≈ 200 000", "≈ 15 000")))
C(Carte("v71-290-57", "290-07", "sante-publique", "Un cancer de l’âge mûr", "unique", 4,
    "Tumeur maligne du côlon : vers quel âge médian la découvre-t-on ?",
    ["Environ 70 ans"],
    ["Test immunologique tous les deux ans", "Polypes lents"],
    "Âge",
    "Neuf cas sur dix surviennent après cinquante ans.",
    ("INCa · Panorama des cancers en France (2024)", "https://www.e-cancer.fr"), saisie=unique("+Environ 70 ans", "Environ 45 ans", "Environ 55 ans", "Environ 85 ans")))
C(Carte("v71-290-58", "290-06", "sante-publique", "Un classement masculin", "unique", 4,
    "PSA et statistiques nationales : à quelle place se situe la prostate ?",
    ["Premier"],
    ["Près de 60 000 cas", "Usage du PSA"],
    "Rang",
    "L’incidence dépend beaucoup de l’usage du PSA.",
    ("INCa · Panorama des cancers en France (2024)", "https://www.e-cancer.fr"), saisie=unique("+Premier", "Deuxième", "Troisième", "Cinquième")))
C(Carte("v71-290-59", "290-25", "methodologie", "Deux ans de plus sur le papier", "unique", 7,
    "Cancer trouvé plus tôt, décès à la même date : quel biais ?",
    ["Biais d’avance au diagnostic"],
    ["Survie allongée", "Mortalité inchangée"],
    "Biais",
    "Seule la mortalité spécifique juge un dépistage.",
    ("OMS · Principes et pratique du dépistage (Wilson et Jungner, 1968)", "https://www.who.int"), saisie=unique("+Biais d’avance au diagnostic", "Biais de mémorisation", "Biais de confusion", "Biais de publication")))
C(Carte("v71-290-60", "290-26", "imagerie", "Des seins denses à 32 ans", "unique", 5,
    "BRCA2, 32 ans : quel examen annuel est le plus sensible ?",
    ["IRM mammaire"],
    ["Dès 30 ans", "Avec injection"],
    "Examen",
    "On la fait avant la mammographie si elles ont lieu ensemble.",
    ("HAS · Dépistage du cancer du sein en France", "https://www.has-sante.fr"), saisie=unique("+IRM mammaire", "Mammographie seule", "Palpation", "Thermographie")))
