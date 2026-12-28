"""Item 254 · Besoins nutritionnels de la femme enceinte."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

CNGOF = ("CNGOF · Référentiel de gynécologie-obstétrique, item 254 Besoins nutritionnels de la femme enceinte", "https://www.cngof.fr")
SPF = ("Santé publique France · Alimentation pendant la grossesse, 1 000 premiers jours", "https://www.1000-premiers-jours.fr")
IOM = ("Institute of Medicine · Weight gain during pregnancy: reexamining the guidelines (2009)", "https://nap.nationalacademies.org")

LOT = Lot(items=[254], theme={254: "gyn"}, icone={254: "uterus"}, etiquette={254: "Nutrition de la femme enceinte"})
C = LOT.cartes.append

C(Carte("nfec-besoins", "254-01", "mecanismes", "Besoins nutritionnels de la grossesse", "truefalse", 3,
    "Vrai ou faux sur les besoins nutritionnels de la femme enceinte ?",
    ["Besoins énergétiques peu augmentés"],
    ["Manger pour deux", "Iode"],
    "Pas pour deux",
    "Les besoins énergétiques augmentent peu (environ 100 kcal par jour au deuxième trimestre, 250 à 300 kcal au troisième), largement compensés par une adaptation physiologique : il ne faut pas « manger pour deux ». Besoins accrus en folates, fer, iode (hormones thyroïdiennes fœtales), vitamine D, acides gras oméga-3 (DHA, développement cérébral), protéines. Alimentation variée et équilibrée, 3 repas et une collation, sans régime restrictif.",
    CNGOF, saisie=vrai_faux("V Les besoins en iode augmentent | Les besoins en iode diminuent", "V Les besoins en folates augmentent | Les besoins en folates diminuent", "F La femme enceinte doit manger pour deux", "F Un régime amaigrissant est conseillé si surpoids | Un régime amaigrissant est déconseillé")))
C(Carte("nfec-poids", "254-02", "seuils", "Prise de poids pendant la grossesse", "match", 2,
    "Associez l’IMC de départ à la prise de poids recommandée.",
    ["IMC normal → 11,5 à 16 kg"],
    ["IOM", "Obésité"],
    "Selon l’IMC",
    "Prise de poids recommandée selon l’IMC avant la grossesse (IOM 2009) : maigreur (IMC inférieur à 18,5) 12,5 à 18 kg ; IMC normal (18,5 à 24,9) 11,5 à 16 kg ; surpoids (25 à 29,9) 7 à 11,5 kg ; obésité (30 ou plus) 5 à 9 kg. Une prise excessive expose au diabète gestationnel, à la macrosomie, à la césarienne et à la rétention de poids ; une prise insuffisante au retard de croissance intra-utérin et à la prématurité.",
    IOM, saisie=appariement(("Maigreur", "12,5 à 18 kg"), ("IMC normal", "11,5 à 16 kg"), ("Surpoids", "7 à 11,5 kg"), ("Obésité", "5 à 9 kg"))))
C(Carte("nfec-spina", "254-03", "medicaments", "Prévention du spina bifida", "single", 1,
    "Supplémentation en acide folique pour prévenir les anomalies de fermeture du tube neural ?",
    ["0,4 mg/j dès le projet de grossesse"],
    ["Préconceptionnel", "5 mg"],
    "Avant la conception",
    "Prévention des anomalies de fermeture du tube neural (spina bifida, anencéphalie) : acide folique 0,4 mg par jour, débuté au moins 4 semaines avant la conception (dès l’arrêt de la contraception ou le projet de grossesse) et poursuivi jusqu’à 12 semaines d’aménorrhée. Dose de 5 mg par jour en cas d’antécédent d’anomalie du tube neural, de traitement antiépileptique (valproate, carbamazépine) ou d’obésité selon certaines recommandations. Le tube neural se ferme vers le 28e jour de développement.",
    CNGOF, saisie=unique("+0,4 mg/j dès le projet de grossesse", "0,4 mg/j à partir du deuxième trimestre", "5 mg/j chez la femme sans antécédent", "Pas de supplémentation si alimentation équilibrée")))
C(Carte("nfec-risque", "254-04", "etiologies", "Populations à risque nutritionnel", "multi", 1,
    "Populations à risque nutritionnel pendant la grossesse ?",
    ["Adolescente enceinte"],
    ["Alimentation restrictive", "Intervalle intergénésique"],
    "Terrain",
    "Populations à risque : adolescentes, grossesses rapprochées ou multiples, précarité et isolement, régimes d’exclusion (végétalisme : carences en B12, fer, zinc, calcium, iode, oméga-3), antécédent de chirurgie bariatrique (carences en fer, B12, folates, vitamine D, calcium, protéines), troubles des conduites alimentaires, maigreur ou obésité, vomissements graves (hyperemesis gravidarum : carence en vitamine B1 et encéphalopathie de Gayet-Wernicke), addictions, maladies digestives chroniques (maladie cœliaque, MICI).",
    CNGOF, saisie=multiple("+Adolescente enceinte", "+Régime végétalien", "+Antécédent de chirurgie bariatrique", "+Grossesses rapprochées", "Femme de 30 ans sans antécédent", "Sportive amateur avec IMC normal")))
C(Carte("nfec-fer-vitd", "254-05", "medicaments", "Fer, vitamine D et calcium", "truefalse", 2,
    "Vrai ou faux sur la prévention des carences pendant la grossesse ?",
    ["Fer seulement si carence démontrée"],
    ["Ferritine", "Septième mois"],
    "Pas de fer systématique",
    "Fer : pas de supplémentation systématique ; dépistage de l’anémie (hémogramme au premier trimestre et au sixième mois), supplémentation en cas d’anémie ou de carence martiale (ferritine basse), alimentation riche en fer. Vitamine D : supplémentation recommandée (dose unique de 100 000 UI au début du septième mois, ou supplémentation quotidienne), surtout en l’absence d’exposition solaire. Calcium : apports alimentaires (3 produits laitiers par jour) ; supplément si apports insuffisants. Iode : sel iodé, supplément discuté.",
    CNGOF, saisie=vrai_faux("V La vitamine D est supplémentée au troisième trimestre | La vitamine D est contre-indiquée pendant la grossesse", "V Une anémie est dépistée au sixième mois | L’anémie n’est pas dépistée pendant la grossesse", "F Le fer est prescrit à toute femme enceinte | Le fer n’est prescrit qu’en cas de carence", "F Les produits laitiers sont déconseillés | Les produits laitiers sont conseillés")))
C(Carte("nfec-listeria-toxo", "254-06", "prises-en-charge", "Prévention de la listériose et de la toxoplasmose", "sort", 1,
    "Mesure de prévention de la listériose ou de la toxoplasmose ?",
    ["Éviter les fromages au lait cru : listériose"],
    ["Viande bien cuite", "Lait cru"],
    "Deux préventions",
    "Toxoplasmose (femme non immunisée) : bien cuire la viande (à cœur), laver fruits, légumes et herbes aromatiques, se laver les mains, porter des gants pour jardiner, éviter le contact avec la litière du chat ; sérologie mensuelle. Listériose (toutes les femmes enceintes) : éviter les fromages au lait cru et à croûte fleurie ou lavée (retirer la croûte), la charcuterie à la coupe et les rillettes, les poissons fumés, les graines germées, les coquillages crus ; bien cuire les aliments, réchauffer les restes, nettoyer le réfrigérateur, respecter les dates limites.",
    SPF, saisie=tri("Listériose", "Toxoplasmose", a=["Éviter les fromages au lait cru", "Éviter le saumon fumé", "Éviter la charcuterie à la coupe"], b=["Cuire la viande à cœur", "Porter des gants pour jardiner", "Éviter la litière du chat"])))
C(Carte("nfec-aliments", "254-07", "prises-en-charge", "Aliments à risque pendant la grossesse", "multi", 1,
    "Aliments ou consommations à éviter pendant la grossesse ?",
    ["Alcool"],
    ["Mercure", "Caféine"],
    "Aucune dose sûre",
    "À éviter : alcool (zéro alcool pendant toute la grossesse, syndrome d’alcoolisation fœtale), grands poissons prédateurs riches en mercure (espadon, requin, thon frais en excès), aliments à risque de listériose et de toxoplasmose, foie et produits à base de foie en excès (vitamine A tératogène), phytoestrogènes du soja en excès, caféine au-delà de 200 mg par jour (environ 2 tasses de café), compléments alimentaires non validés, régimes restrictifs. Poissons recommandés 2 fois par semaine (dont un gras), en variant les espèces.",
    SPF, saisie=multiple("+Alcool", "+Espadon et requin", "+Fromages au lait cru", "+Foie en excès", "Poisson gras deux fois par semaine", "Fromage à pâte cuite pasteurisé")))

# --- variantes 2026-12 ---
# --- couverture 2026-12 (vague 14) ---
C(Carte("nfec-n-lt1", "254-06", "prises-en-charge", "Prévention de la toxoplasmose", "multiple", 5,
    "Femme enceinte non immunisée toxoplasmose : conseils ?",
    ["Viande bien cuite", "Laver fruits et légumes", "Gants pour jardiner", "Se laver les mains"],
    ["Chat", "Sérologie"],
    "Mesures",
    "Toxoplasmose : viande bien cuite, laver fruits, légumes et herbes aromatiques, se laver les mains, gants pour jardiner et pour la litière du chat ; sérologie mensuelle chez la femme non immunisée. Listériose : éviter fromages au lait cru, charcuterie, poissons fumés, respecter les dates limites.",
    CNGOF, saisie=multiple("+Viande bien cuite", "+Laver fruits et légumes", "+Gants pour jardiner", "+Se laver les mains", "Éviter le poisson cuit", "Se passer d’œufs cuits")))
C(Carte("nfec-n-lt2", "254-06", "prises-en-charge", "Surveillance de la toxoplasmose", "single", 5,
    "Grossesse, toxoplasmose non immunisée : sérologie ?",
    ["Mensuelle"],
    ["Séroconversion", "Accouchement"],
    "Rythme",
    "Chez la femme non immunisée : sérologie toxoplasmique mensuelle jusqu’à l’accouchement (et à 2-4 semaines après).",
    CNGOF, saisie=unique("+Mensuelle", "Trimestrielle", "Hebdomadaire", "Au 1er trimestre puis arrêt")))
C(Carte("nfec-n-ris2", "254-04", "complications", "Vomissements graves et carence", "single", 5,
    "Vomissements incoercibles : encéphalopathie à prévenir ?",
    ["Gayet-Wernicke"],
    ["Thiamine", "B1"],
    "Complication",
    "Les vomissements graves exposent à une carence en vitamine B1 et à l’encéphalopathie de Gayet-Wernicke : supplémenter avant tout apport glucosé.",
    CNGOF, saisie=unique("+Gayet-Wernicke", "Hépatique", "Hypertensive", "Myélinolyse")))
C(Carte("nfec-n-ali1", "254-07", "prises-en-charge", "Poissons pendant la grossesse", "truefalse", 5,
    "Poissons et grossesse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Mercure", "Oméga-3"],
    "Conseils",
    "Poissons recommandés 2 fois par semaine dont un gras ; limiter les grands poissons prédateurs riches en mercure (espadon, requin, thon frais en excès) ; éviter alcool (syndrome d’alcoolisation fœtale), aliments à risque de listériose, phytoestrogènes du soja en excès.",
    CNGOF, saisie=vrai_faux("V Le poisson est recommandé 2 fois par semaine | Le poisson est à éviter pendant la grossesse", "V L’espadon est à limiter pour le mercure | L’espadon est conseillé pour les oméga-3", "V Le soja en excès est déconseillé | Le soja en excès est recommandé")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("nfec-a-fol1", "254-03", "prises-en-charge", "Acide folique et tube neural", "truefalse", 2,
    "Prévention des anomalies du tube neural : vrai ou faux ?",
    ["Évaluer"],
    ["Folates", "Conception"],
    "Prévention",
    "Supplémentation en acide folique (0,4 mg/j) débutée au moins 4 semaines avant la conception et poursuivie jusqu’à 12 semaines d’aménorrhée ; dose de 5 mg par jour en cas d’antécédent d’anomalie du tube neural, de traitement antiépileptique ou d’obésité selon certaines recommandations. Le tube neural se ferme vers le 28e jour de développement.",
    CNGOF, saisie=vrai_faux("V Début 4 semaines avant la conception | Début au 2e trimestre", "V Poursuite jusqu’à 12 SA | Poursuite jusqu’au terme", "V Fermeture vers le 28e jour | Fermeture vers le 4e mois")))
C(Carte("nfec-a-fol2", "254-03", "seuils", "Dose d’acide folique", "match", 3,
    "Situation et dose d’acide folique : appariez.",
    ["Appariement"],
    ["Grossesse", "Prévention"],
    "Doses",
    "Population générale : 0,4 mg/j. Antécédent d’anomalie du tube neural : 5 mg/j. Traitement antiépileptique : 5 mg/j.",
    CNGOF, saisie=appariement(("Population générale", "0,4 mg par jour"), ("Antécédent d’anomalie du tube neural", "5 mg par jour"), ("Durée", "Jusqu’à 12 SA"))))
C(Carte("nfec-a-fol3", "254-03", "seuils", "Fermeture du tube neural", "unique", 3,
    "Fermeture du tube neural : moment ?",
    ["Vers le 28e jour"],
    ["Embryon", "Folates"],
    "Embryologie",
    "Le tube neural se ferme vers le 28e jour de développement, souvent avant que la grossesse soit connue : d’où une supplémentation débutée avant la conception.",
    CNGOF, saisie=unique("+Vers le 28e jour", "Vers le 7e jour", "Vers la 20e semaine", "À la naissance")))
C(Carte("nfec-a-fol4", "254-03", "prises-en-charge", "Début de la supplémentation", "unique", 2,
    "Acide folique : quand débuter ?",
    ["4 semaines avant la conception"],
    ["Projet", "Tube neural"],
    "Prévention",
    "La supplémentation doit débuter au moins 4 semaines avant la conception, dès le projet de grossesse.",
    CNGOF, saisie=unique("+4 semaines avant la conception", "À la première échographie", "Au 2e trimestre", "Après l’accouchement")))
C(Carte("nfec-a-pds1", "254-02", "seuils", "Prise de poids en grossesse", "match", 3,
    "IMC avant grossesse et prise de poids recommandée : appariez.",
    ["Appariement"],
    ["IOM", "Poids"],
    "Repères",
    "Recommandations IOM 2009 : IMC < 18,5 : 12,5 à 18 kg. 18,5 à 24,9 : 11,5 à 16 kg. 25 à 29,9 : 7 à 11,5 kg. ≥ 30 : 5 à 9 kg. Une prise excessive expose au diabète gestationnel, à la macrosomie et à la rétention de poids ; une prise insuffisante au retard de croissance intra-utérin.",
    IOM, saisie=appariement(("IMC normal", "11,5 à 16 kg"), ("IMC 25 à 29,9", "7 à 11,5 kg"), ("IMC ≥ 30", "5 à 9 kg"), ("Maigreur", "12,5 à 18 kg"))))

# --- couverture 2026-12 (vague 22) ---
C(Carte("nfec-c-bes1", "254-01", "seuils", "Besoins énergétiques de la grossesse", "match", 3,
    "Trimestre et supplément énergétique : appariez.",
    ["Appariement"],
    ["Calories", "Gestation"],
    "Besoins",
    "Besoins supplémentaires faibles au 1er trimestre, environ 100 kcal par jour au deuxième trimestre et 250 à 300 kcal au troisième, largement compensés par une adaptation physiologique ; iode (hormones thyroïdiennes fœtales) et acides gras oméga-3 (développement cérébral).",
    IOM, saisie=appariement(("1er trimestre", "Quasi nul"), ("2e trimestre", "≈ 100 kcal par jour"), ("3e trimestre", "≈ 250 à 300 kcal par jour"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("nfec-u2-ris1", "254-04", "sante-publique", "Risque nutritionnel pendant la grossesse", "multiple", 3,
    "Femmes à risque nutritionnel pendant la grossesse ?",
    ["Adolescentes", "Troubles des conduites alimentaires", "Antécédent de chirurgie bariatrique", "Vomissements graves"],
    ["Carence", "Grossesse"],
    "Populations",
    "Populations à risque : adolescentes, grossesses rapprochées, précarité, régimes restrictifs (végétalien), troubles des conduites alimentaires, chirurgie bariatrique, maladies digestives chroniques, grossesses multiples. Les vomissements graves exposent à une carence en vitamine B1 (Gayet-Wernicke) : supplémenter avant tout apport glucosé. Apports à surveiller : fer, folates, iode, vitamine D, oméga-3.",
    CNGOF, saisie=multiple("+Adolescentes", "+Troubles des conduites alimentaires", "+Antécédent de chirurgie bariatrique", "+Vomissements graves", "Femme de 30 ans à IMC normal", "Multipare de 28 ans sans antécédent")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("nfec-x2-lis1", "254-06", "prises-en-charge", "Prévention de la listériose", "truefalse", 2,
    "Prévention de la listériose pendant la grossesse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Grossesse", "Aliment"],
    "Hygiène",
    "Listériose (toutes les femmes enceintes) : éviter fromages au lait cru et à croûte fleurie (ou retirer la croûte), charcuterie à la coupe, poissons fumés, graines germées ; bien cuire viandes et poissons ; respecter les dates limites, nettoyer le réfrigérateur. Toxoplasmose (non immunisées) : laver fruits, légumes et herbes aromatiques, viande bien cuite.",
    CNGOF, saisie=vrai_faux("V Retirer la croûte des fromages | Consommer la croûte des fromages", "V Respecter les dates limites | Dates limites sans importance", "V Concerne les femmes enceintes en général | Concerne les femmes non immunisées contre la listériose")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("nfec-d3-pop1", "254-04", "sante-publique", "Grossesse : risque nutritionnel", "multiple", 1,
    "Grossesse : populations à risque nutritionnel ?",
    ["Antécédent de chirurgie bariatrique", "Régime végétalien", "Grossesses rapprochées"],
    ["Grossesse", "Nutrition"],
    "Populations",
    "Populations à risque nutritionnel pendant la grossesse : adolescentes, grossesses rapprochées ou multiples, précarité, régimes restrictifs (végétalien), troubles du comportement alimentaire, antécédent de chirurgie bariatrique, vomissements incoercibles (risque de Gayet-Wernicke : vitamine B1), maladies chroniques (MICI, maladie cœliaque), obésité.",
    CNGOF, saisie=multiple("+Antécédent de chirurgie bariatrique", "+Régime végétalien", "+Grossesses rapprochées", "Primiparité après 25 ans", "Femme de 30 ans à IMC normal")))
C(Carte("nfec-d3-ali1", "254-07", "sante-publique", "Grossesse : aliments à éviter", "multiple", 1,
    "Grossesse : aliments à éviter ?",
    ["Fromages au lait cru", "Espadon", "Viande peu cuite"],
    ["Grossesse", "Aliments"],
    "Aliments",
    "Aliments à risque pendant la grossesse : alcool (aucune dose sans risque), fromages au lait cru et charcuteries (listériose), viande crue ou peu cuite et crudités mal lavées si non immunisée (toxoplasmose), poissons crus et coquillages crus, gros poissons prédateurs (mercure : espadon, requin), excès de caféine, foie (excès de vitamine A).",
    SPF, saisie=multiple("+Fromages au lait cru", "+Espadon", "+Viande peu cuite", "Poissons gras cuits deux fois par semaine", "Fromage à pâte cuite")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("nfec-u3-vd1", "254-05", "medicaments", "Grossesse : vitamine D", "unique", 2,
    "Grossesse : modalité habituelle de supplémentation en vitamine D ?",
    ["Dose unique au 3e trimestre"],
    ["Vitamine", "Grossesse"],
    "Modalité",
    "Prévention des carences pendant la grossesse : vitamine D (dose unique de 100 000 UI au début du 3e trimestre, ou apport quotidien) ; fer non systématique, prescrit en cas d’anémie (dépistée au 1er trimestre et au 6e mois) ; calcium par l’alimentation (produits laitiers) ; acide folique en périconceptionnel.",
    CNGOF, saisie=unique("+Dose unique au 3e trimestre", "Aucune supplémentation", "Dose quotidienne dès le 1er mois seulement", "Injection intramusculaire mensuelle")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-254-01", "254-05", "medicaments", "Grossesse", "unique", 4,
    "Vitamine D de la femme enceinte : quelle dose unique donne-t-on ?",
    ["100 000 UI"],
    ["Début du 3e trimestre", "Ampoule"],
    "Quantité",
    "80 000 à 100 000 UI de cholécalciférol au début du 7e mois.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 254 Besoins nutritionnels de la femme enceinte", "https://www.cngof.fr"), saisie=unique("+100 000 UI", "600 000 UI", "5 000 UI", "10 000 UI")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-254-02", "254-05", "seuils", "Nutrition de la grossesse", "unique", 6,
    "Femme enceinte : quel apport de calcium par jour ?",
    ["1 000 mg"],
    ["3 à 4 produits laitiers", "Eaux minérales"],
    "Dose",
    "Supplémenter seulement si les apports sont faibles.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 254 Besoins nutritionnels de la femme enceinte", "https://www.cngof.fr"), saisie=unique("+1 000 mg", "100 mg", "3 500 mg", "300 mg")))
C(Carte("v70-254-03", "254-07", "mecanismes", "Nutrition de la grossesse", "unique", 6,
    "Femme enceinte : pourquoi limiter le foie ?",
    ["Excès de vitamine A"],
    ["Tératogène", "Rétinol"],
    "Mécanisme",
    "Le foie gras cru ajoute un risque infectieux.",
    ("Santé publique France · Alimentation pendant la grossesse, 1 000 premiers jours", "https://www.1000-premiers-jours.fr"), saisie=unique("+Excès de vitamine A", "Excès de vitamine K", "Manque de protéines", "Excès de folates")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-254-04", "254-07", "sante-publique", "Nutrition et grossesse", "unique", 7,
    "Femme enceinte : quelle dose maximale de caféine par jour ?",
    ["200 mg"],
    ["Environ deux tasses", "Thé, sodas compris"],
    "Quantité",
    "Retard de croissance au-delà.",
    ("Santé publique France · Alimentation pendant la grossesse, 1 000 premiers jours", "https://www.1000-premiers-jours.fr"), saisie=unique("+200 mg", "20 mg", "1 g", "600 mg")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-254-05", "254-01", "sante-publique", "Nutrition et grossesse", "unique", 7,
    "Quel oligoélément renforcer dès le début de la grossesse pour la thyroïde fœtale ?",
    ["Iode"],
    ["150 µg par jour", "Produits de la mer"],
    "Santé publique",
    "Sauf maladie thyroïdienne.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 254 Besoins nutritionnels de la femme enceinte", "https://www.cngof.fr"), saisie=unique("+Iode", "Cuivre", "Sélénium", "Chrome")))
C(Carte("v70-254-06", "254-03", "sante-publique", "Nutrition et grossesse", "unique", 7,
    "Antécédent de spina bifida : quelle dose quotidienne de folates ?",
    ["5 mg"],
    ["Aussi sous antiépileptique", "Avant la conception"],
    "Quantité",
    "Jusqu’à 10 SA.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 254 Besoins nutritionnels de la femme enceinte", "https://www.cngof.fr"), saisie=unique("+5 mg", "0,4 mg", "0,1 mg", "0,04 mg")))
C(Carte("v71-254-01", "254-03", "medicaments", "Folates avant la conception", "unique", 5,
    "Acide folique avant la conception, sans antécédent particulier : quelle dose par jour ?",
    ["400 µg"],
    ["Un mois avant, trois mois après", "Fermeture du tube neural"],
    "Dose",
    "Dose portée à 5 mg par jour en cas d’antécédent d’anomalie de fermeture du tube neural ou d’antiépileptique.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 254 Besoins nutritionnels de la femme enceinte", "https://www.cngof.fr"), saisie=unique("+400 µg", "40 µg", "5 mg", "50 mg")))
C(Carte("v71-254-02", "254-04", "complications", "Vitamine avant sucre", "unique", 5,
    "Quelle encéphalopathie prévient la vitamine B1 chez une femme enceinte qui vomit ?",
    ["Encéphalopathie de Gayet-Wernicke"],
    ["Confusion, ataxie, yeux", "Avant le glucose"],
    "Encéphalopathie",
    "On donne la vitamine B1 avant toute perfusion de glucose.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 254 Besoins nutritionnels de la femme enceinte", "https://www.cngof.fr"), saisie=unique("+Encéphalopathie de Gayet-Wernicke", "Encéphalopathie hépatique", "Encéphalite herpétique", "Encéphalopathie de Hashimoto")))
C(Carte("v71-254-03", "254-05", "medicaments", "L’ampoule du septième mois", "unique", 2,
    "Cholécalciférol 100 000 UI chez la femme enceinte : à quel moment ?",
    ["Dose unique au 3e trimestre"],
    ["Début du septième mois", "Prescription systématique"],
    "Moment",
    "Elle est avalée au début du septième mois.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 254 Besoins nutritionnels de la femme enceinte", "https://www.cngof.fr"), saisie=unique("+Dose unique au 3e trimestre", "Une ampoule chaque semaine", "Dose unique avant la conception", "Une ampoule à l’accouchement")))
C(Carte("v71-254-04", "254-03", "prises-en-charge", "Avant le test positif", "unique", 1,
    "Arrêt de la pilule pour avoir un enfant : quelle vitamine B9, et quand ?",
    ["0,4 mg/j dès le projet"],
    ["Poursuivie jusqu’à 12 SA", "Aucun antécédent"],
    "Prescription",
    "Le tube neural se ferme au 28e jour après la conception.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 254 Besoins nutritionnels de la femme enceinte", "https://www.cngof.fr"), saisie=unique("+0,4 mg/j dès le projet", "5 mg/j après l’accouchement", "0,4 mg/j au troisième trimestre", "40 mg/j dès le retard")))
C(Carte("v71-254-05", "254-03", "prises-en-charge", "La dose renforcée", "unique", 1,
    "Enfant précédent atteint d’anencéphalie : quelle dose quotidienne de vitamine B9 ?",
    ["5 mg"],
    ["Un mois avant la conception", "Risque de récidive réduit"],
    "Dose",
    "Un antiépileptique comme le valproate justifie la même vigilance.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 254 Besoins nutritionnels de la femme enceinte", "https://www.cngof.fr"), saisie=unique("+5 mg", "0,4 mg", "50 mg", "0,1 mg")))
C(Carte("v71-254-06", "254-03", "prises-en-charge", "Un tout petit comprimé", "unique", 1,
    "Femme sans antécédent qui veut un enfant : combien de microgrammes de folates ?",
    ["400 µg"],
    ["Un comprimé par jour", "Remboursé sur ordonnance"],
    "Dose",
    "Les légumes verts ne suffisent pas à couvrir ce besoin.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 254 Besoins nutritionnels de la femme enceinte", "https://www.cngof.fr"), saisie=unique("+400 µg", "40 µg", "100 µg", "4 000 µg")))
C(Carte("v71-254-07", "254-07", "seuils", "Tasses comptées", "unique", 7,
    "Caféine et grossesse : quel plafond quotidien retient l’EFSA ?",
    ["200 mg"],
    ["Deux tasses de filtre", "Thé et sodas compris"],
    "Plafond",
    "Un excès est associé à un petit poids de naissance.",
    ("Santé publique France · Alimentation pendant la grossesse, 1 000 premiers jours", "https://www.1000-premiers-jours.fr"), saisie=unique("+200 mg", "20 mg", "600 mg", "1 000 mg")))
C(Carte("v71-254-08", "254-06", "prises-en-charge", "Un saladier au robinet", "unique", 5,
    "Enceinte et séronégative pour le toxoplasme : que faire des crudités ?",
    ["Laver fruits et légumes"],
    ["Terre souillée", "Cuisson de la viande"],
    "Précaution",
    "Les oocystes viennent des déjections de chat.",
    ("CNGOF · Référentiel de gynécologie-obstétrique, item 254 Besoins nutritionnels de la femme enceinte", "https://www.cngof.fr"), saisie=unique("+Laver fruits et légumes", "Congeler les salades", "Peler les œufs", "Rincer à l’eau salée")))
C(Carte("v71-254-09", "254-07", "medicaments", "Une vitamine en excès", "unique", 6,
    "Vitamine A en excès pendant la grossesse : quel danger ?",
    ["Des malformations fœtales"],
    ["Foie et compléments à limiter", "Isotrétinoïne cousine"],
    "Danger",
    "La carence, elle, menace surtout la vue.",
    ("Santé publique France · Alimentation pendant la grossesse, 1 000 premiers jours", "https://www.1000-premiers-jours.fr"), saisie=unique("+Des malformations fœtales", "Un diabète gestationnel", "Une prééclampsie", "Une macrosomie")))
