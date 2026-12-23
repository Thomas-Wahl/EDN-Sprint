"""Item 298 · Tumeurs de la cavité buccale, naso-sinusiennes, du cavum et des VADS."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

ORL = ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org")
INCA = ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr")
HAS_HPV = ("HAS 2019 · Vaccination contre les papillomavirus chez les garçons", "https://www.has-sante.fr")
INRS = ("INRS · Tableau 47 du régime général (poussières de bois)", "https://www.inrs.fr")
SFORL = ("SFORL · Bilan préthérapeutique des carcinomes épidermoïdes des VADS", "https://www.orlfrance.org")

LOT = Lot(items=[298], theme={298: "orl"}, icone={298: "speech"}, etiquette={298: "Cancers des VADS"})
C = LOT.cartes.append

# Anatomie
C(Carte("vads-anat", "298-01", "maladies", "Subdivisions des VADS", "match", 1,
    "Associe chaque sous-site à sa région des VADS.",
    ["Cavité buccale, oropharynx, hypopharynx, larynx"],
    ["Langue mobile ou base de langue", "Sinus piriforme"],
    "Région anatomique",
    "Cavité buccale : lèvres, langue mobile (2/3 antérieurs), plancher, gencives, joues, palais dur, trigone rétromolaire. Oropharynx : base de langue, amygdales palatines, voile du palais, paroi postérieure. Hypopharynx : sinus piriformes, région rétrocricoïdienne, paroi pharyngée postérieure. Larynx : étages sus-glottique, glottique (cordes vocales), sous-glottique. Nasopharynx : cavum.",
    ORL, saisie=appariement(("Bord latéral de la langue mobile", "Cavité buccale"), ("Amygdale palatine", "Oropharynx"),
                            ("Sinus piriforme", "Hypopharynx"), ("Corde vocale", "Larynx"))))
C(Carte("vads-anat-base", "298-01", "maladies", "Langue mobile et base de langue", "sort", 2,
    "Range chaque structure : cavité buccale ou oropharynx ?",
    ["Cavité buccale : palais dur ; oropharynx : voile"],
    ["Limite : V lingual", "Pronostic et HPV différents"],
    "V lingual",
    "Le V lingual sépare la langue mobile (cavité buccale) de la base de langue (oropharynx). Le palais dur appartient à la cavité buccale, le voile du palais à l’oropharynx. Le trigone rétromolaire est rattaché à la cavité buccale. Les cancers de l’oropharynx sont plus souvent liés à HPV 16.",
    ORL, saisie=tri("Cavité buccale", "Oropharynx", a=["Palais dur", "Plancher buccal", "Trigone rétromolaire"],
                    b=["Voile du palais", "Base de langue", "Amygdale palatine"])))
C(Carte("vads-lympho", "298-01", "mecanismes", "Drainage lymphatique", "truefalse", 2,
    "Drainage lymphatique des VADS : vrai ou faux ?",
    ["Riche sauf la glotte, aires cervicales I à VI"],
    ["Aires ganglionnaires cervicales", "Cavum : adénopathie haute"],
    "Particularité de l’étage glottique",
    "Les VADS ont un drainage lymphatique riche vers les aires ganglionnaires cervicales (I à VI), sauf la glotte (cordes vocales), pauvre en lymphatiques : le cancer glottique donne rarement des adénopathies et se révèle tôt par une dysphonie. Une adénopathie cervicale peut être le premier signe, surtout pour l’oropharynx, l’hypopharynx et le cavum.",
    ORL, saisie=vrai_faux("V La glotte est pauvre en lymphatiques | La glotte est riche en lymphatiques", "V Une adénopathie peut révéler le cancer | Une adénopathie ne révèle pas le cancer", "F Le cancer de la corde vocale donne tôt des adénopathies | Le cancer de la corde vocale donne tardivement des adénopathies",
                          "V Le drainage se fait vers les aires cervicales | Le drainage se fait vers les aires axillaires")))

# Histologie
C(Carte("vads-histo", "298-02", "maladies", "Histologie par localisation", "match", 2,
    "Associe chaque localisation à son type histologique principal.",
    ["Épidermoïde, UCNT, adénocarcinome"],
    ["Plus de 90 % d’épidermoïdes", "Bois et ethmoïde"],
    "Localisation",
    "Le carcinome épidermoïde représente plus de 90 % des cancers des VADS (cavité buccale, oropharynx, hypopharynx, larynx). Cavum : carcinome indifférencié de type nasopharyngé (UCNT), lié à l’EBV. Ethmoïde : adénocarcinome (poussières de bois). Amygdale et cavum : lymphomes possibles. Tumeur bénigne des fosses nasales : papillome inversé (risque de transformation).",
    ORL, saisie=appariement(("Larynx", "Carcinome épidermoïde"), ("Cavum", "Carcinome indifférencié nasopharyngé"),
                            ("Ethmoïde", "Adénocarcinome"), ("Fosse nasale, tumeur bénigne", "Papillome inversé"))))

# FDR et histoire naturelle
C(Carte("vads-fdr", "298-03", "etiologies", "Facteurs de risque des cancers VADS", "match", 1,
    "Associe chaque facteur de risque au cancer correspondant.",
    ["Tabac-alcool, HPV 16, EBV, bois"],
    ["Synergie tabac-alcool", "Maladie professionnelle"],
    "Facteur",
    "Tabac et alcool, à effet multiplicatif, causent la majorité des carcinomes épidermoïdes des VADS. HPV 16 : oropharynx (amygdale, base de langue), sujet plus jeune, meilleur pronostic. EBV : cavum (origine Maghreb, Asie du Sud-Est). Poussières de bois : adénocarcinome de l’ethmoïde. Autres : nickel, mauvaise hygiène bucco-dentaire.",
    ORL, saisie=appariement(("Tabac et alcool", "Carcinome épidermoïde de l’hypopharynx"), ("HPV 16", "Carcinome de l’amygdale"),
                            ("EBV", "Cancer du cavum"), ("Poussières de bois", "Adénocarcinome de l’ethmoïde"))))
C(Carte("vads-champ", "298-03", "complications", "Champ de cancérisation", "truefalse", 2,
    "Histoire naturelle des cancers VADS : vrai ou faux ?",
    ["Lésions précancéreuses, second cancer, panendoscopie"],
    ["Second cancer synchrone ou métachrone", "Poumon, œsophage"],
    "Second cancer",
    "Tabac et alcool exposent toute la muqueuse des VADS, des bronches et de l’œsophage (champ de cancérisation) : risque de second cancer synchrone ou métachrone (VADS, poumon, œsophage), d’où la panendoscopie au diagnostic et la surveillance prolongée. Évolution : lésion précancéreuse (leucoplasie, érythroplasie), carcinome in situ, invasif, extension ganglionnaire, puis métastases (poumon surtout).",
    ORL, saisie=vrai_faux("V Un second cancer est recherché au diagnostic | Un second cancer n’est pas recherché au diagnostic", "V Le poumon est le site métastatique le plus fréquent | Le foie est le site métastatique le plus fréquent", "F Le risque de second cancer disparaît après 1 an | Le risque de second cancer persiste toute la vie",
                          "V L’érythroplasie est une lésion précancéreuse | L’érythroplasie est une lésion bénigne sans risque")))
C(Carte("vads-precancer", "298-03", "maladies", "Lésions précancéreuses buccales", "multi", 2,
    "Lésions buccales potentiellement malignes ?",
    ["Leucoplasie, érythroplasie, lichen plan érosif"],
    ["Biopsie si persistante", "Lésion rouge"],
    "Risque de transformation",
    "Lésions potentiellement malignes : leucoplasie (plaque blanche ne se détachant pas au grattage), érythroplasie (plaque rouge, risque de transformation le plus élevé), lichen plan buccal érosif. Toute lésion persistante au-delà de 2 à 3 semaines est biopsiée. Le muguet se détache au grattage et n’est pas précancéreux.",
    ORL, saisie=multiple("+Leucoplasie", "+Érythroplasie", "+Lichen plan érosif", "Muguet", "Aphte")))

# Épidémiologie
C(Carte("vads-epid", "298-04", "sante-publique", "Épidémiologie des cancers VADS", "truefalse", 3,
    "Épidémiologie des cancers des VADS en France : vrai ou faux ?",
    ["Fréquents, homme 50-70 ans, HPV en hausse"],
    ["Incidence en baisse chez l’homme", "Hausse chez la femme"],
    "Homme de 50 à 70 ans",
    "Les cancers des VADS (lèvre, cavité buccale, pharynx, larynx) touchent environ 15 000 personnes par an en France, surtout des hommes de 50 à 70 ans fumeurs et buveurs. L’incidence baisse chez l’homme et augmente chez la femme. Les cancers de l’oropharynx liés à HPV augmentent. Le diagnostic est souvent tardif, à un stade avancé.",
    INCA, saisie=vrai_faux("V Ils touchent surtout l’homme de 50 à 70 ans | Ils touchent surtout la femme jeune", "V Les cancers de l’oropharynx liés à HPV augmentent | Les cancers de l’oropharynx liés à HPV diminuent", "F Le diagnostic est le plus souvent précoce | Le diagnostic est le plus souvent tardif",
                           "V L’incidence augmente chez la femme | L’incidence diminue chez la femme")))

# Signes cliniques
C(Carte("vads-alarme", "298-05", "signes", "Signes d’alerte ORL", "multi", 1,
    "Signes devant faire examiner les VADS chez un fumeur ?",
    ["Dysphonie, dysphagie, otalgie, adénopathie, ulcération persistantes"],
    ["Plus de 3 semaines", "Asymétrie"],
    "Persistance et unilatéralité",
    "Chez un fumeur ou buveur, tout symptôme ORL unilatéral persistant plus de 3 semaines impose un examen ORL avec nasofibroscopie : dysphonie, dysphagie ou odynophagie, otalgie réflexe (tympan normal), adénopathie cervicale dure, ulcération buccale, saignement, obstruction nasale ou épistaxis unilatérale.",
    ORL, saisie=multiple("+Dysphonie persistante", "+Otalgie avec tympan normal", "+Adénopathie cervicale dure", "+Odynophagie unilatérale",
                         "Rhinorrhée claire bilatérale saisonnière", "Angine fébrile de 3 jours"),
    precisions=[P("Durée au-delà de laquelle une dysphonie impose un examen laryngé ?", ["3 semaines", "trois semaines", "21 jours"])]))
C(Carte("vads-localisation", "298-05", "signes", "Signe selon la localisation", "match", 2,
    "Associe chaque cancer à son signe révélateur typique.",
    ["Larynx : dysphonie ; hypopharynx : dysphagie ; cavum : otite séromuqueuse"],
    ["Topographie", "Otalgie réflexe"],
    "Localisation",
    "Corde vocale : dysphonie précoce. Hypopharynx : dysphagie, otalgie réflexe, adénopathie. Oropharynx : odynophagie unilatérale, otalgie. Cavité buccale : ulcération indurée qui saigne. Cavum : adénopathie cervicale haute, otite séromuqueuse unilatérale de l’adulte, obstruction nasale, atteinte de nerfs crâniens.",
    ORL, saisie=appariement(("Cancer de la corde vocale", "Dysphonie"), ("Cancer du sinus piriforme", "Dysphagie et otalgie"),
                            ("Cancer du cavum", "Otite séromuqueuse unilatérale"), ("Cancer de la langue mobile", "Ulcération indurée"))))
C(Carte("vads-cavum", "298-05", "signes", "Cancer du cavum", "multi", 2,
    "Signes évocateurs d’un cancer du cavum ?",
    ["Adénopathie haute, otite séromuqueuse, épistaxis, nerfs crâniens"],
    ["Patient originaire du Maghreb ou d’Asie", "Sérologie EBV"],
    "Oreille",
    "Cancer du cavum (UCNT) : adénopathie cervicale haute (souvent révélatrice), otite séromuqueuse unilatérale de l’adulte, obstruction nasale, épistaxis, atteinte de nerfs crâniens (diplopie par atteinte du VI, névralgie). Terrain : patient originaire du Maghreb ou d’Asie du Sud-Est, lien avec l’EBV. Toute otite séromuqueuse unilatérale de l’adulte impose une nasofibroscopie.",
    ORL, saisie=multiple("+Otite séromuqueuse unilatérale de l’adulte", "+Adénopathie cervicale haute", "+Diplopie", "+Épistaxis",
                         "Dysphonie isolée", "Ulcération de la langue")))
C(Carte("vads-sinus", "298-05", "signes", "Cancer naso-sinusien", "multi", 2,
    "Signes évocateurs d’un cancer naso-sinusien ?",
    ["Obstruction nasale, épistaxis, rhinorrhée unilatérales"],
    ["Signes orbitaires", "Nerf V2"],
    "Unilatéralité",
    "Cancer naso-sinusien : obstruction nasale unilatérale, épistaxis unilatérales répétées, rhinorrhée purulente ou sanglante unilatérale, puis signes d’extension : exophtalmie, diplopie, hypoesthésie du nerf sous-orbitaire (V2), tuméfaction de la joue, mobilité dentaire. Chez un travailleur du bois, penser à l’adénocarcinome de l’ethmoïde.",
    ORL, saisie=multiple("+Obstruction nasale unilatérale", "+Épistaxis unilatérales répétées", "+Hypoesthésie de la joue", "Rhinite allergique saisonnière",
                         "Obstruction nasale bilatérale à bascule")))
C(Carte("vads-larynx", "298-05", "signes", "Cancer du larynx", "truefalse", 2,
    "Cancer du larynx : vrai ou faux ?",
    ["Dysphonie précoce si glottique, dyspnée laryngée tardive"],
    ["Bradypnée inspiratoire", "Laryngoscopie"],
    "Dysphonie",
    "Le cancer glottique se révèle tôt par une dysphonie persistante, d’où un meilleur pronostic. Les formes sus-glottiques donnent une gêne pharyngée, une otalgie et des adénopathies. Une dyspnée laryngée (bradypnée inspiratoire, cornage, tirage) traduit une forme évoluée et peut nécessiter une trachéotomie en urgence.",
    ORL, saisie=vrai_faux("V Le cancer glottique se révèle par une dysphonie | Le cancer glottique se révèle par une dysphagie", "V La dyspnée laryngée est inspiratoire | La dyspnée laryngée est expiratoire", "F La dysphonie est un signe tardif du cancer glottique | La dysphonie est un signe précoce du cancer glottique",
                          "V Une trachéotomie peut être nécessaire | Une trachéotomie n’est pas nécessaire")))
C(Carte("vads-buccal", "298-05", "signes", "Cancer de la cavité buccale", "multi", 1,
    "Aspect typique d’un carcinome de la cavité buccale ?",
    ["Ulcération indurée, saignant au contact, persistante"],
    ["Consistance", "Palper"],
    "Induration",
    "Carcinome épidermoïde de la cavité buccale : ulcération ou bourgeon, à base indurée à la palpation (l’induration dépasse la lésion visible), saignant au contact, persistant, d’abord indolore puis douloureux avec otalgie réflexe. Autres signes : mobilité dentaire, prothèse qui ne tient plus, trismus, adénopathie sous-digastrique ou sous-mandibulaire.",
    ORL, saisie=multiple("+Base indurée à la palpation", "+Saignement au contact", "+Persistance au-delà de 3 semaines", "Guérison spontanée en 8 jours",
                         "Lésion souple qui se détache au grattage")))
C(Carte("vads-otalgie", "298-05", "signes", "Otalgie réflexe", "single", 2,
    "Otalgie chez un fumeur, tympan normal : examen à faire ?",
    ["Examen ORL complet avec nasofibroscopie"],
    ["Otalgie réflexe", "Pharynx et larynx"],
    "Otoscopie normale",
    "Une otalgie avec otoscopie normale est une otalgie réflexe : chez un fumeur ou buveur, chercher un cancer de l’oropharynx, de l’hypopharynx ou du larynx par un examen ORL complet avec nasofibroscopie et palpation cervicale. Ne pas traiter comme une otite.",
    ORL, saisie=unique("+Examen ORL complet avec nasofibroscopie", "Gouttes auriculaires antibiotiques", "Audiogramme", "Antibiothérapie par amoxicilline")))

# Iconographie
C(Carte("vads-amygdale", "298-06", "maladies", "Carcinome de l’amygdale", "multi", 2,
    "Aspect d’un carcinome épidermoïde de l’amygdale palatine ?",
    ["Ulcération bourgeonnante unilatérale, indurée, saignante"],
    ["Diagnostic différentiel : lymphome", "HPV 16 fréquent"],
    "Asymétrie",
    "Carcinome épidermoïde de l’amygdale : lésion unilatérale ulcéro-bourgeonnante, à base indurée, saignant au contact, avec odynophagie et otalgie réflexe homolatérales, souvent adénopathie sous-digastrique. Une hypertrophie amygdalienne unilatérale lisse et non ulcérée évoque plutôt un lymphome. Le diagnostic repose sur la biopsie.",
    ORL, saisie=multiple("+Lésion unilatérale", "+Ulcération bourgeonnante", "+Base indurée", "Exsudat blanc bilatéral", "Vésicules du voile")))
C(Carte("vads-langue", "298-07", "maladies", "Carcinome de la langue", "multi", 1,
    "Aspect typique d’un carcinome épidermoïde de la langue ?",
    ["Ulcération du bord latéral, indurée, saignante"],
    ["Topographie", "Biopsie"],
    "Siège et consistance",
    "Carcinome de la langue mobile : siège typique sur le bord latéral, ulcération ou lésion ulcéro-bourgeonnante, à base indurée débordant la lésion, saignant au contact, parfois sur une leucoplasie. Une ulcération linguale persistante plus de 2 à 3 semaines chez un fumeur doit être biopsiée.",
    ORL, saisie=multiple("+Bord latéral de la langue", "+Base indurée", "+Saignement au contact", "Pointe de langue lisse et souple", "Papilles hypertrophiées en V")))
C(Carte("vads-langue-ddx", "298-07", "maladies", "Ulcération de langue", "sort", 2,
    "Range chaque ulcération linguale : bénigne probable ou cancer suspect ?",
    ["Cancer : induré, persistant ; aphte : douloureux, bref"],
    ["Durée", "Palpation"],
    "Induration et durée",
    "Un aphte est douloureux, à bords nets entourés d’un halo rouge, souple, et guérit en 1 à 2 semaines. Une ulcération traumatique (dent cassée) guérit après suppression de la cause. Un carcinome est induré, saigne au contact et persiste. Toute ulcération persistante plus de 2 à 3 semaines est biopsiée.",
    ORL, saisie=tri("Bénigne probable", "Cancer suspect", a=["Ulcération souple guérie en 10 jours", "Halo rouge, très douloureuse dès le début"],
                    b=["Base indurée", "Persistante depuis 6 semaines", "Saignement au contact"])))
C(Carte("vads-langue-bilan", "298-07", "prises-en-charge", "Confirmer le diagnostic", "single", 1,
    "Examen qui confirme un cancer de la langue ?",
    ["Biopsie"],
    ["Histologie obligatoire", "Avant tout traitement"],
    "Preuve anatomopathologique",
    "Le diagnostic de cancer repose sur la biopsie avec examen histologique, faite en consultation pour la cavité buccale ou lors de la panendoscopie sous anesthésie générale. Aucun traitement n’est entrepris sans preuve histologique.",
    ORL, saisie=unique("+Biopsie", "IRM", "Scanner cervical", "TEP-scanner", "Marqueurs tumoraux sanguins")))
C(Carte("vads-leucoplasie", "298-08", "maladies", "Leucoplasie de joue", "truefalse", 2,
    "Leucoplasie de la face interne de joue : vrai ou faux ?",
    ["Plaque blanche fixe, précancéreuse, biopsie"],
    ["Différencier du muguet", "Arrêt du tabac"],
    "Lésion blanche",
    "La leucoplasie est une plaque blanche de la muqueuse buccale qui ne se détache pas au grattage et ne correspond à aucune autre lésion définie. Elle est potentiellement maligne (risque augmenté si hétérogène, verruqueuse ou du plancher). Prise en charge : biopsie, arrêt du tabac et de l’alcool, surveillance ou exérèse.",
    ORL, saisie=vrai_faux("V Elle ne se détache pas au grattage | Elle se détache facilement au grattage", "V Elle est potentiellement maligne | Elle est bénigne par nature", "F Elle se traite par antifongique | Elle ne relève pas d’un antifongique",
                          "V Elle justifie une biopsie | Elle se surveille sans biopsie")))

# Imagerie et bilan
C(Carte("vads-bilan", "298-09", "imagerie", "Bilan d’un cancer des VADS", "multi", 2,
    "Examens du bilan d’un carcinome épidermoïde des VADS ?",
    ["Panendoscopie, scanner cervico-thoracique, IRM, panoramique dentaire"],
    ["Recherche d’un second cancer", "TEP si stade avancé"],
    "Extension locorégionale",
    "Bilan : panendoscopie sous anesthésie générale avec biopsies (extension et second cancer), scanner cervico-thoracique injecté (extension locale, ganglionnaire, pulmonaire), IRM pour la cavité buccale, l’oropharynx, le cavum et les sinus, TEP-scanner si stade avancé ou adénopathie sans primitif retrouvé, panoramique dentaire avant radiothérapie, recherche de HPV (p16) pour l’oropharynx, bilan nutritionnel.",
    SFORL, saisie=multiple("+Panendoscopie sous anesthésie générale", "+Scanner cervico-thoracique injecté", "+Panoramique dentaire", "+IRM pour la cavité buccale",
                           "Scintigraphie osseuse", "Dosage de l’ACE")))
C(Carte("vads-irm", "298-09", "imagerie", "Scanner ou IRM ?", "sort", 3,
    "Range chaque indication : scanner ou IRM en priorité ?",
    ["Scanner : thorax, larynx ; IRM : cavum, cavité buccale"],
    ["Os ou parties molles", "Extension périnerveuse"],
    "Parties molles",
    "Le scanner cervico-thoracique injecté explore l’extension ganglionnaire, le larynx et le thorax (métastases, second cancer). L’IRM est meilleure pour les parties molles : cavité buccale, oropharynx, cavum, sinus et base du crâne, extension périnerveuse.",
    SFORL, saisie=tri("Scanner", "IRM", a=["Recherche de métastases pulmonaires", "Extension du cancer du larynx"],
                      b=["Extension d’un cancer du cavum", "Extension d’un cancer de la langue"])))
C(Carte("vads-dents", "298-09", "prises-en-charge", "Remise en état dentaire", "truefalse", 2,
    "Avant une radiothérapie des VADS : vrai ou faux ?",
    ["Panoramique, extractions, gouttières fluorées à vie"],
    ["Ostéoradionécrose", "Hyposialie"],
    "Fluor",
    "Avant radiothérapie : panoramique dentaire et remise en état bucco-dentaire (soins, extractions des dents non conservables) pour prévenir l’ostéoradionécrose, puis fluoration quotidienne par gouttières à vie à cause de l’hyposialie. Toute extraction en territoire irradié se fait sous antibiotiques par un praticien informé.",
    ORL, saisie=vrai_faux("V Les dents non conservables sont extraites avant | Les extractions sont faites après la radiothérapie", "V Les gouttières fluorées sont à vie | Les gouttières fluorées sont portées 1 mois", "F L’hyposialie disparaît en 1 mois | L’hyposialie est souvent définitive",
                          "V L’ostéoradionécrose est le risque principal | L’ostéoradionécrose est un risque négligeable")))

# Prévention
C(Carte("vads-prev-prim", "298-10", "prises-en-charge", "Prévention primaire", "multi", 1,
    "Mesures de prévention primaire des cancers des VADS ?",
    ["Arrêt tabac et alcool, vaccination HPV, protection au bois"],
    ["Vaccin", "Exposition professionnelle"],
    "Facteurs majeurs",
    "Prévention primaire : lutte contre le tabac et l’alcool (cause majeure), vaccination contre les HPV des filles et des garçons de 11 à 14 ans avec rattrapage jusqu’à 26 ans révolus, protection contre les poussières de bois (aspiration, masque), hygiène bucco-dentaire.",
    HAS_HPV, saisie=multiple("+Arrêt du tabac", "+Réduction de l’alcool", "+Vaccination HPV des garçons", "+Aspiration des poussières de bois",
                             "Bains de bouche antiseptiques quotidiens", "Panendoscopie de dépistage annuelle")))
C(Carte("vads-hpv", "298-10", "seuils", "Vaccination HPV", "interval", 2,
    "Âges de la vaccination HPV recommandée en primovaccination ?",
    ["11 à 14 ans"],
    ["Rattrapage ensuite", "Filles et garçons"],
    "Schéma à 2 doses",
    "Vaccination HPV (vaccin nonavalent) recommandée chez les filles et les garçons de 11 à 14 ans (2 doses), avec rattrapage de 15 à 26 ans révolus (3 doses), filles et garçons, depuis 2025. Elle prévient les cancers de l’oropharynx liés à HPV, du col et de l’anus.",
    HAS_HPV, saisie=intervalle("Âge", 11, 14, 5, 30, 1, "ans"),
    precisions=[P("Âge limite du rattrapage HPV en population générale ?", ["26 ans", "26"])]))
C(Carte("vads-prev-sec", "298-10", "prises-en-charge", "Dépistage et diagnostic précoce", "truefalse", 2,
    "Dépistage des cancers des VADS : vrai ou faux ?",
    ["Pas de dépistage organisé, examen buccal opportuniste"],
    ["Médecin traitant et dentiste", "Biopsie de toute lésion persistante"],
    "Opportuniste",
    "Il n’y a pas de dépistage organisé des cancers des VADS en France. Le diagnostic précoce repose sur l’examen de la cavité buccale et la palpation cervicale par le médecin et le dentiste chez les fumeurs et buveurs, et sur l’orientation rapide en ORL devant tout symptôme persistant plus de 3 semaines.",
    INCA, saisie=vrai_faux("V Il n’existe pas de dépistage organisé | Il existe un dépistage organisé", "V Le dentiste participe au diagnostic précoce | Le dentiste ne participe pas au diagnostic précoce", "F Une nasofibroscopie annuelle est recommandée à tous | Une nasofibroscopie annuelle n’est pas recommandée à tous",
                           "V L’examen buccal est utile chez le fumeur | L’examen buccal est inutile chez le fumeur")))
C(Carte("vads-prev-tert", "298-10", "prises-en-charge", "Après le cancer", "multi", 2,
    "Mesures de suivi après traitement d’un cancer des VADS ?",
    ["Arrêt tabac, surveillance prolongée, TSH, soins dentaires"],
    ["Champ de cancérisation", "Hypothyroïdie après irradiation"],
    "Facteurs de risque à éliminer",
    "Après traitement : arrêt du tabac et de l’alcool (réduit les récidives et les seconds cancers), surveillance clinique prolongée (au moins 5 ans) pour récidive et second cancer, TSH régulière après irradiation cervicale (hypothyroïdie), fluoration dentaire à vie, prise en charge nutritionnelle, de la déglutition et de la voix, reconnaissance en maladie professionnelle si exposition au bois.",
    INCA, saisie=multiple("+Arrêt du tabac", "+Dosage régulier de la TSH", "+Fluoration dentaire", "+Surveillance d’un second cancer",
                          "Arrêt de la surveillance après 1 an", "Scanner cérébral annuel")))
C(Carte("vads-bois", "298-10", "sante-publique", "Cancer professionnel", "truefalse", 2,
    "Adénocarcinome de l’ethmoïde chez un menuisier : vrai ou faux ?",
    ["Maladie professionnelle reconnue, tableau 47"],
    ["Longue latence", "Déclaration par le patient"],
    "Maladie professionnelle",
    "L’adénocarcinome des fosses nasales et de l’ethmoïde lié aux poussières de bois est reconnu au tableau 47 du régime général, avec une longue latence (plusieurs décennies). Le médecin rédige le certificat médical initial et le patient fait la déclaration à sa caisse. Les travailleurs exposés bénéficient d’un suivi post-professionnel.",
    INRS, saisie=vrai_faux("V Il relève d’un tableau de maladie professionnelle | Il ne peut pas être reconnu en maladie professionnelle", "V Le délai entre exposition et cancer est long | Le cancer survient dans l’année suivant l’exposition", "F Une exposition de moins de 5 ans est la seule à compter | Une exposition ancienne compte aussi",
                           "V Un suivi post-professionnel existe | Le suivi s’arrête à la fin de l’exposition")))

LOT.combos += [("Cancers des VADS : où et comment", ["vads-anat", "vads-localisation", "vads-cavum", "vads-sinus", "vads-buccal"]),
               ("Bilan et prévention", ["vads-bilan", "vads-irm", "vads-dents", "vads-prev-prim", "vads-prev-tert"])]

# --- variantes 2026-12 ---
C(Carte("vads-w-anat1", "298-01", "maladies", "Anatomie des VADS", "single", 6,
    "Amygdale palatine : étage anatomique des VADS ?",
    ["Oropharynx"],
    ["Pharynx", "Étage moyen", "Voile"],
    "Localisation",
    "Pharynx : nasopharynx (cavum), oropharynx (amygdales, base de langue, voile, paroi postérieure), hypopharynx (sinus piriformes, région rétrocricoïdienne). Cavité buccale : langue mobile, plancher, gencives, joues.",
    ORL, saisie=unique("+Oropharynx", "Cavité buccale", "Hypopharynx", "Nasopharynx")))
C(Carte("vads-w-anat2", "298-01", "maladies", "Anatomie des VADS", "single", 6,
    "Sinus piriforme : étage anatomique ?",
    ["Hypopharynx"],
    ["Carrefour", "Larynx", "Dysphagie"],
    "Localisation",
    "Hypopharynx : sinus piriformes, région rétrocricoïdienne, paroi pharyngée postérieure ; cancers révélés par une dysphagie, une otalgie réflexe, une adénopathie cervicale.",
    ORL, saisie=unique("+Hypopharynx", "Oropharynx", "Cavum", "Cavité buccale")))
C(Carte("vads-w-langue1", "298-07", "signes", "Carcinome de la langue", "single", 6,
    "Ulcération de la langue : signe de malignité à la palpation ?",
    ["Induration"],
    ["Infiltration", "Saignement", "Bords"],
    "Palpation",
    "Carcinome épidermoïde de la langue : ulcération ou bourgeon infiltrant, induré à la palpation, saignant au contact, sur le bord latéral, souvent chez un fumeur-buveur ; biopsie systématique.",
    ORL, saisie=unique("+Induration", "Mobilité", "Pétéchies", "Disparition à la vitropression")))
C(Carte("vads-w-langue2", "298-07", "biologie", "Carcinome de la langue", "single", 6,
    "Ulcération linguale suspecte persistant 3 semaines : examen de confirmation ?",
    ["Biopsie"],
    ["Histologie", "Anatomopathologie", "Prélèvement"],
    "Preuve",
    "Toute ulcération buccale persistant plus de 2-3 semaines doit être biopsiée. Bilan : panendoscopie, scanner cervicothoracique, IRM, TEP selon le cas, bilan dentaire.",
    SFORL, saisie=unique("+Biopsie", "Scanner", "Frottis", "Culture fongique")))
C(Carte("vads-w-histo", "298-02", "maladies", "Histologie des tumeurs ORL", "single", 6,
    "Cancers des VADS : type histologique le plus fréquent ?",
    ["Carcinome épidermoïde"],
    ["Muqueuse malpighienne", "Tabac", "Alcool"],
    "Histologie",
    "VADS : carcinome épidermoïde (> 90 %) ; adénocarcinome de l’ethmoïde (bois) ; carcinome indifférencié du cavum (EBV) ; lymphomes de l’amygdale.",
    ORL, saisie=unique("+Carcinome épidermoïde", "Adénocarcinome", "Lymphome", "Mélanome muqueux de la cavité nasale")))
C(Carte("vads-w-amyg", "298-06", "signes", "Carcinome de l’amygdale", "single", 6,
    "Carcinome de l’amygdale palatine : symptôme révélateur fréquent ?",
    ["Odynophagie unilatérale"],
    ["Gorge", "Otalgie", "Persistante"],
    "Douleur",
    "Carcinome de l’amygdale : odynophagie ou gêne pharyngée unilatérale persistante, otalgie réflexe, adénopathie cervicale ; ulcération ou bourgeon induré. Formes HPV+ chez des sujets plus jeunes non fumeurs.",
    ORL, saisie=unique("+Odynophagie unilatérale", "Rhinorrhée", "Hypoacousie", "Épistaxis bilatérale récidivante")))
C(Carte("vads-w-leuco", "298-08", "maladies", "Leucoplasie", "single", 6,
    "Leucoplasie buccale : conduite ?",
    ["Biopsie et surveillance"],
    ["Plaque blanche", "Dysplasie", "Précancéreuse"],
    "Lésion potentiellement maligne",
    "Leucoplasie : plaque blanche ne se détachant pas au grattage, lésion potentiellement maligne ; arrêt tabac-alcool, biopsie (dysplasie ?), surveillance prolongée.",
    ORL, saisie=unique("+Biopsie et surveillance", "Antifongique local", "Abstention de suivi", "Corticoïdes locaux prolongés")))
C(Carte("vads-w-prev1", "298-10", "sante-publique", "Prévention des cancers des VADS", "single", 6,
    "Cancers des VADS : facteurs de risque principaux ?",
    ["Tabac et alcool"],
    ["Synergie", "Multiplicatif", "Prévention primaire"],
    "Facteurs",
    "VADS : tabac et alcool (effet synergique multiplicatif), HPV (oropharynx), EBV (cavum), poussières de bois (ethmoïde), mauvaise hygiène buccodentaire ; prévention : arrêt, vaccination HPV.",
    INCA, saisie=unique("+Tabac et alcool", "Café et thé", "Pollens", "Exposition au bruit")))
C(Carte("vads-w-prev2", "298-10", "sante-publique", "Prévention des cancers des VADS", "single", 6,
    "Cancer des VADS traité : risque à surveiller à long terme ?",
    ["Second cancer"],
    ["Poumon", "Œsophage", "Champ de cancérisation"],
    "Surveillance",
    "Après un cancer des VADS : risque de second cancer (VADS, poumon, œsophage) lié au champ de cancérisation ; surveillance clinique prolongée, arrêt tabac-alcool, suivi dentaire, TSH après radiothérapie.",
    INCA, saisie=unique("+Second cancer", "Diabète", "Ostéoporose", "Hypercholestérolémie")))

# --- couverture 2026-12 (vague 2) ---
C(Carte("vads-y-pv1", "298-10", "sante-publique", "Prévention des cancers des VADS", "sort", 5,
    "Cancers des VADS : prévention primaire, secondaire ou tertiaire ?",
    ["Primaire : tabac, alcool, HPV ; secondaire : examen buccal, ORL si symptôme ; tertiaire : sevrage après traitement"],
    ["Avant", "Tôt", "Suivi"],
    "Niveaux",
    "Primaire : lutte contre le tabac et l’alcool, vaccination HPV, protection contre les poussières de bois. Secondaire : examen buccal opportuniste, orientation ORL de tout symptôme persistant > 3 semaines. Tertiaire : sevrage, surveillance prolongée, hygiène bucco-dentaire.",
    INCA, saisie=tri("Avant la maladie", "Dépistage ou après traitement",
                     a=("Lutte contre le tabac", "Vaccination HPV", "Protection contre les poussières de bois"),
                     b=("Examen buccal opportuniste", "Avis ORL si symptôme persistant", "Surveillance d’un second cancer"))))
C(Carte("vads-y-pv2", "298-10", "sante-publique", "Symptôme persistant", "single", 4,
    "Dysphonie ou douleur pharyngée chez un fumeur : durée imposant un avis ORL ?",
    ["Plus de 3 semaines"],
    ["Persistance", "Délai", "Fumeur"],
    "Orientation",
    "Tout symptôme ORL persistant plus de 3 semaines (dysphonie, odynophagie, otalgie, ulcération buccale, adénopathie) chez un patient à risque impose un examen ORL rapide.",
    SFORL, saisie=unique("+Plus de 3 semaines", "Plus de 6 mois", "Plus de 2 ans", "Plus de 48 heures d’évolution")))
C(Carte("vads-y-pv3", "298-10", "sante-publique", "Maladie professionnelle", "truefalse", 5,
    "Cancer nasosinusien et poussières de bois : vrai ou faux ?",
    ["Vrai"],
    ["Certificat", "Tableau", "Exposition"],
    "Réparation",
    "L’adénocarcinome des cavités nasosinusiennes après exposition aux poussières de bois relève du tableau 47 du régime général : le médecin rédige le certificat médical initial, le patient fait la déclaration.",
    INRS, saisie=vrai_faux("V Le médecin rédige le certificat médical initial | Le médecin déclare lui-même à l’employeur",
                           "V Les poussières de bois sont en cause | Les poussières de bois sont hors de cause",
                           "V Le tableau 47 peut s’appliquer | Le cancer de l’ethmoïde est hors tableau")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("vads-j-his1", "298-02", "maladies", "Nasopharynx : histologie", "single", 5,
    "Cancer du nasopharynx : type histologique typique ?",
    ["UCNT"],
    ["EBV", "Asie du Sud-Est"],
    "Histologie",
    "VADS : carcinome épidermoïde dans la grande majorité (tabac, alcool, HPV pour l’oropharynx). Nasopharynx : UCNT (carcinome indifférencié, EBV, Maghreb, Asie du Sud-Est). Ethmoïde : adénocarcinome (poussières de bois).",
    ORL, saisie=unique("+UCNT", "Adénocarcinome", "Lymphome", "Mélanome")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("vads-f-amyg1", "298-06", "maladies", "Amygdale : lymphome", "single", 6,
    "Amygdale unilatérale très augmentée de volume, lisse, non ulcérée : diagnostic à évoquer ?",
    ["Lymphome"],
    ["Hypertrophie", "Ferme"],
    "Diagnostic différentiel",
    "Carcinome épidermoïde de l’amygdale : ulcération bourgeonnante, indurée, saignante, gêne pharyngée unilatérale persistante, otalgie réflexe, adénopathie ; une hypertrophie amygdalienne unilatérale non ulcérée évoque plutôt un lymphome.",
    ORL, saisie=unique("+Lymphome", "Carcinome épidermoïde", "Phlegmon péri-amygdalien", "Angine de Vincent")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("vads-e-sg1", "298-05", "signes", "Cancer sus-glottique", "single", 5,
    "Cancer du larynx sus-glottique : signe révélateur fréquent ?",
    ["Gêne pharyngée"],
    ["Dysphagie", "Tardive", "Adénopathie"],
    "Signe",
    "Les cancers glottiques donnent une dysphonie précoce ; les formes sus-glottiques donnent une gêne pharyngée, une dysphagie, une otalgie réflexe ou une adénopathie, la dysphonie étant tardive.",
    SFORL, saisie=unique("+Gêne pharyngée", "Dysphonie précoce", "Épistaxis", "Surdité")))
C(Carte("vads-e-bucc1", "298-05", "signes", "Carcinome buccal : palpation", "single", 4,
    "Carcinome de la cavité buccale : intérêt de la palpation ?",
    ["Induration dépassant la lésion"],
    ["Ulcération", "Saignement", "Infiltration"],
    "Intérêt",
    "Carcinome épidermoïde de la cavité buccale : ulcération ou bourgeon persistant, saignant au contact ; à la palpation, l’induration dépasse la lésion visible.",
    SFORL, saisie=unique("+Induration dépassant la lésion", "Fluctuation", "Lésion molle", "Crépitation")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("vads-d-leu1", "298-08", "maladies", "Leucoplasie", "single", 4,
    "Leucoplasie buccale : définition ?",
    ["Plaque blanche non détachable inclassable"],
    ["Diagnostic d’exclusion", "Muqueuse"],
    "Définition",
    "Leucoplasie : plaque blanche de la muqueuse buccale, non détachable au grattage, qui ne correspond à aucune autre lésion définie ; lésion potentiellement maligne, risque augmenté si hétérogène, verruqueuse ou siégeant sur le plancher buccal ou la langue. Prise en charge : arrêt tabac-alcool, biopsie, surveillance.",
    ORL, saisie=unique("+Plaque blanche non détachable inclassable", "Dépôt blanc détachable", "Ulcération à bords décollés", "Tache pigmentée")))
C(Carte("vads-d-leu2", "298-08", "maladies", "Leucoplasie à risque", "multi", 5,
    "Leucoplasie : éléments de risque de transformation ?",
    ["Hétérogène, verruqueuse, plancher ou langue"],
    ["Dysplasie", "Biopsie"],
    "Risque",
    "Risque accru si aspect hétérogène (érythroleucoplasie), verruqueux, ou siège sur le plancher buccal ou la face ventrale de la langue.",
    ORL, saisie=multiple("+Aspect hétérogène", "+Aspect verruqueux", "+Siège au plancher buccal", "Aspect homogène lisse", "Disparition au grattage")))
C(Carte("vads-d-leu3", "298-08", "prises-en-charge", "Leucoplasie : prise en charge", "single", 5,
    "Leucoplasie jugale : prise en charge ?",
    ["Biopsie, arrêt tabac-alcool, surveillance"],
    ["Dysplasie", "Toxiques"],
    "Conduite",
    "Biopsie pour rechercher une dysplasie, sevrage tabac-alcool, surveillance prolongée.",
    ORL, saisie=unique("+Biopsie, arrêt tabac-alcool, surveillance", "Antifongique local", "Bain de bouche antiseptique", "Abstention")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("vads-b-ulc1", "298-07", "signes", "Aphte ou carcinome", "single", 4,
    "Ulcération linguale à bords nets, halo rouge, guérie en 10 jours : diagnostic ?",
    ["Aphte"],
    ["Bénin", "Douloureux"],
    "Diagnostic",
    "L’aphte est à bords nets entourés d’un halo rouge et guérit en 1 à 2 semaines ; l’ulcération traumatique guérit après suppression de la cause. Le carcinome épidermoïde est une lésion ulcéro-bourgeonnante, indurée, saignant au contact, persistante : biopsie faite en consultation pour la cavité buccale. Aucun traitement n’est entrepris sans preuve histologique.",
    ORL, saisie=unique("+Aphte", "Carcinome épidermoïde", "Chancre syphilitique", "Leucoplasie")))
C(Carte("vads-b-ulc2", "298-07", "signes", "Carcinome de langue", "multiple", 4,
    "Ulcération linguale évocatrice de carcinome ?",
    ["Induration", "Saignement au contact", "Persistance après 2-3 semaines"],
    ["Alcool-tabac", "Biopsie"],
    "Signes",
    "Signes de malignité : lésion ulcéro-bourgeonnante, indurée, saignant au contact, persistante plus de 2-3 semaines, otalgie réflexe, adénopathie cervicale. Biopsie en consultation.",
    SFORL, saisie=multiple("+Induration", "+Saignement au contact", "+Persistance après 2-3 semaines", "Guérison en 7 jours", "Halo rouge et bords nets")))
C(Carte("vads-b-img1", "298-09", "imagerie", "Imagerie des cancers VADS", "single", 4,
    "Cancer de la cavité buccale : imagerie la meilleure pour les parties molles ?",
    ["IRM"],
    ["Extension locale", "Muscles"],
    "Imagerie",
    "Bilan : scanner cervico-thoracique injecté ; l’IRM est meilleure pour les parties molles (cavité buccale, oropharynx) ; TEP-scanner si stade avancé ou adénopathie sans primitif retrouvé. Avant radiothérapie : remise en état bucco-dentaire puis fluoration quotidienne par gouttières à vie à cause de l’hyposialie ; toute extraction en territoire irradié se fait sous antibiotiques par un praticien informé (ostéoradionécrose).",
    ORL, saisie=unique("+IRM", "Échographie cervicale", "Panoramique dentaire", "Radiographie du crâne")))
C(Carte("vads-b-img2", "298-09", "prises-en-charge", "Fluoration après radiothérapie", "single", 5,
    "Après radiothérapie cervicale : durée de la fluoration par gouttières ?",
    ["À vie"],
    ["Hyposialie", "Caries"],
    "Durée",
    "La radiothérapie entraîne une hyposialie définitive : fluoration quotidienne par gouttières à vie pour prévenir les caries.",
    ORL, saisie=unique("+À vie", "Pendant la radiothérapie", "6 mois", "1 an")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("vads-r-his1", "298-03", "etiologies", "Cancers des VADS", "truefalse", 4,
    "Leucoplasie et biopsie des VADS : vrai ou faux ?",
    ["Évaluer"],
    ["Leucoplasie", "HPV"],
    "Facteurs",
    "Tabac et alcool, en synergie, causent la majorité des carcinomes épidermoïdes des VADS et exposent toute la muqueuse (cancers multiples) ; HPV 16 pour l’oropharynx ; mauvaise hygiène bucco-dentaire ; lésions potentiellement malignes : leucoplasie (plaque blanche ne se détachant pas au grattage), érythroplasie ; toute lésion persistante au-delà de 2 à 3 semaines est biopsiée.",
    ORL, saisie=vrai_faux("V Leucoplasie : ne se détache pas au grattage | Leucoplasie : se détache au grattage", "V Lésion persistante > 2-3 semaines : biopsie | Lésion persistante : surveillance 6 mois", "V Tabac et alcool en synergie | Tabac et alcool sans interaction")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("vads-c-epi1", "298-04", "sante-publique", "Cancers VADS en chiffres", "truefalse", 3,
    "Cancers des voies aérodigestives supérieures : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Alcool", "Tabac"],
    "Épidémiologie",
    "Ils touchent environ 15 000 personnes par an en France (cavité buccale, oropharynx, larynx, hypopharynx), surtout des hommes alcoolo-tabagiques, souvent diagnostiqués à un stade avancé ; carcinomes épidermoïdes ; part croissante des cancers de l’oropharynx liés à HPV.",
    INCA, saisie=vrai_faux("V ≈ 15 000 cas par an | ≈ 1 500 cas par an", "V Souvent diagnostiqués tardivement | Souvent diagnostiqués au stade in situ", "V Oropharynx HPV en hausse | Oropharynx HPV en baisse")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("vads-r2-his1", "298-02", "maladies", "Tumeurs ORL : histologie", "match", 3,
    "Associer chaque localisation ORL à son type histologique typique.",
    ["Appariement"],
    ["Cancer", "Tête et cou"],
    "Histologie",
    "Cavité buccale, oropharynx, larynx, hypopharynx : carcinome épidermoïde (> 90 %). Ethmoïde : adénocarcinome (poussières de bois, maladie professionnelle). Cavum : carcinome indifférencié (UCNT, EBV). Amygdale et cavum : lymphomes possibles. Papillome inversé des fosses nasales bénin avec risque de transformation.",
    ORL, saisie=appariement(("Ethmoïde", "Adénocarcinome"), ("Larynx", "Carcinome épidermoïde"), ("Cavum", "Carcinome indifférencié"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("vads-u2-amy1", "298-06", "signes", "Carcinome de l’amygdale", "multiple", 3,
    "Carcinome épidermoïde de l’amygdale : signes évocateurs ?",
    ["Gêne pharyngée unilatérale persistante", "Otalgie réflexe homolatérale", "Adénopathie sous-digastrique", "Ulcération indurée saignant au contact", "Angine bilatérale fébrile"],
    ["Oropharynx", "Tabac"],
    "Unilatéral",
    "Carcinome épidermoïde de l’amygdale : gêne pharyngée unilatérale persistante, otalgie réflexe homolatérale, ulcération ou bourgeon induré saignant au contact, souvent adénopathie sous-digastrique révélatrice. Le diagnostic repose sur la biopsie. Formes HPV+ chez des sujets plus jeunes non fumeurs, de meilleur pronostic.",
    SFORL, saisie=multiple("+Gêne pharyngée unilatérale persistante", "+Otalgie réflexe homolatérale", "+Adénopathie sous-digastrique", "+Ulcération indurée saignant au contact", "Angine bilatérale fébrile", "Rhinorrhée bilatérale")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("vads-a3-bois1", "298-02", "etiologies", "Adénocarcinome de l’ethmoïde", "unique", 2,
    "Adénocarcinome de l’ethmoïde : exposition professionnelle ?",
    ["Poussières de bois"],
    ["Ethmoïde", "Travail"],
    "Exposition",
    "VADS : carcinome épidermoïde le plus fréquent ; nasopharynx : UCNT ; ethmoïde : adénocarcinome lié aux poussières de bois (maladie professionnelle) ; lymphomes possibles (lymphomes de l’amygdale) ; papillome inversé des fosses nasales bénin avec risque de transformation.",
    INRS, saisie=unique("+Poussières de bois", "Amiante", "Benzène", "Silice cristalline")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("vads-d3-leu1", "298-08", "complications", "Leucoplasie : risque", "multiple", 2,
    "Leucoplasie buccale : facteurs de risque de transformation ?",
    ["Aspect hétérogène", "Plancher buccal", "Dysplasie à la biopsie"],
    ["Bouche", "Lésion blanche"],
    "Risque",
    "Leucoplasie : plaque blanche non détachable au grattage, ne pouvant être rattachée à une autre lésion, précancéreuse ; risque de transformation : aspect hétérogène (érythroleucoplasie, verruqueuse, nodulaire), siège sur le plancher buccal ou le bord de langue, dysplasie histologique, femme, non-fumeur, taille ; biopsie, arrêt tabac-alcool, surveillance.",
    ORL, saisie=multiple("+Aspect hétérogène", "+Plancher buccal", "+Dysplasie à la biopsie", "Aspect homogène lisse", "Absence de tabac")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("vads-h3-his1", "298-02", "maladies", "Tumeurs ORL : histologie", "match", 3,
    "Localisation ORL et tumeur caractéristique : appariez.",
    ["Appariement"],
    ["ORL", "Histologie"],
    "Histologie",
    "Tumeurs ORL : le carcinome épidermoïde représente plus de 90 % des cancers des VADS (cavité buccale, oropharynx, larynx) ; lymphomes possibles (lymphomes de l’amygdale) ; fosses nasales : papillome inversé (bénin avec risque de transformation), adénocarcinome de l’ethmoïde (maladie professionnelle, bois) ; cavum : carcinome indifférencié (EBV).",
    SFORL, saisie=appariement(("Ethmoïde", "Adénocarcinome du travailleur du bois"), ("Fosses nasales", "Papillome inversé"), ("Cavum", "Carcinome indifférencié"), ("Amygdale", "Carcinome épidermoïde ou lymphome"))))

# --- couverture 2026-12 (vague 43) ---
C(Carte("vads-k3-lang1", "298-07", "signes", "Carcinome de la langue", "truefalse", 2,
    "Carcinome épidermoïde de la langue : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Bouche", "Ulcération"],
    "Biopsie",
    "Le carcinome épidermoïde est une lésion ulcéro-bourgeonnante, indurée, saignant au contact, de siège typique sur le bord latéral ; l’ulcération traumatique (dent cassée) guérit après suppression de la cause ; le diagnostic de cancer repose sur la biopsie avec examen histologique (faite en consultation pour la cavité buccale ou lors de la panendoscopie sous anesthésie générale) ; aucun traitement n’est entrepris sans preuve histologique.",
    ORL, saisie=vrai_faux("V Siège typique sur le bord latéral | Siège typique sur la pointe du palais", "V Ulcération traumatique guérissant après suppression de la cause | Ulcération traumatique persistante malgré l’extraction", "F Traitement possible sans biopsie | Traitement après preuve histologique")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("vads-r3-pan1", "298-07", "imagerie", "Cancer des VADS : panendoscopie", "unique", 2,
    "Cancer des VADS : examen sous anesthésie générale du bilan initial ?",
    ["Panendoscopie"],
    ["Gorge", "Tabac"],
    "Bilan",
    "Le carcinome épidermoïde des VADS est une lésion ulcéro-bourgeonnante, indurée, saignant au contact ; biopsie faite en consultation pour la cavité buccale, ou lors de la panendoscopie sous anesthésie générale (bilan d’extension locale et recherche d’un second cancer synchrone) ; scanner cervico-thoracique, bilan dentaire.",
    ORL, saisie=unique("+Panendoscopie", "Coloscopie", "Bronchoscopie souple seule", "Fibroscopie gastrique seule")))

# --- questions nouvelles v69 ---
C(Carte("v69-298-01", "298-01", "signes", "Relais ganglionnaire", "unique", 7,
    "Cancer de l’amygdale : quel premier relais ganglionnaire ?",
    ["Sous-digastrique"],
    ["Secteur II du cou", "Angle de la mâchoire"],
    "Jugulo-carotidien haut",
    "L’oropharynx se draine d’abord vers le secteur II, sous le muscle digastrique, à l’angle de la mandibule : siège typique de l’adénopathie révélatrice.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Sous-digastrique", "Sus-claviculaire", "Occipital", "Axillaire")))
C(Carte("v69-298-02", "298-01", "signes", "Autre nom du cavum", "unique", 2,
    "Quel autre nom porte le cavum ?",
    ["Nasopharynx"],
    ["Derrière les fosses nasales", "Trompe d’Eustache"],
    "Étage supérieur",
    "Le cavum est la partie haute du pharynx, derrière les choanes : une tumeur y bouche la trompe et donne une otite séreuse d’un seul côté.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Nasopharynx", "Oropharynx", "Hypopharynx", "Sinus sphénoïdal")))
C(Carte("v69-298-03", "298-01", "signes", "Base de langue", "unique", 5,
    "Base de langue : quelle région anatomique ?",
    ["Oropharynx"],
    ["En arrière du V lingual", "HPV fréquent"],
    "Pas la partie mobile",
    "En arrière du V lingual, la langue appartient à l’oropharynx ; en avant (langue mobile), à la cavité buccale : drainage et causes diffèrent.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Oropharynx", "Cavité buccale", "Larynx", "Nasopharynx")))
C(Carte("v69-298-04", "298-05", "signes", "Trismus", "unique", 6,
    "Cancer de l’amygdale avec trismus : que traduit-il ?",
    ["Envahissement des muscles masticateurs"],
    ["Bouche qui s’ouvre mal", "Stade avancé"],
    "Ptérygoïdiens",
    "Le trismus signe l’extension aux muscles ptérygoïdiens : tumeur classée T4, pronostic plus réservé.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Envahissement des muscles masticateurs", "Tétanos", "Paralysie faciale", "Fracture de la mandibule")))
C(Carte("v69-298-05", "298-05", "signes", "Plaque blanche", "unique", 4,
    "Plaque blanche de la bouche, indélébile au grattage : quel nom ?",
    ["Leucoplasie"],
    ["Fumeur", "À surveiller, parfois à biopsier"],
    "Lésion précancéreuse",
    "La leucoplasie ne se détache pas, contrairement au muguet : c’est une lésion à potentiel malin, l’arrêt du tabac et l’avis spécialisé s’imposent.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Leucoplasie", "Muguet", "Aphte", "Herpès")))
C(Carte("v69-298-06", "298-10", "sante-publique", "Vaccin et gorge", "unique", 4,
    "Vaccin contre le HPV : quel cancer ORL prévient-il ?",
    ["Oropharynx"],
    ["HPV 16", "Amygdale et base de langue"],
    "Le plus lié au virus",
    "HPV 16 cause une part croissante des cancers de l’amygdale et de la base de langue : la vaccination des filles et des garçons vise à les réduire.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Oropharynx", "Glotte", "Ethmoïde", "Glande parotide")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-298-01", "298-01", "mecanismes", "Cancers ORL", "unique", 4,
    "Épiglotte : à quel étage appartient-elle ?",
    ["Larynx sus-glottique"],
    ["Au-dessus des cordes", "Déglutition"],
    "Mécanisme",
    "Le larynx compte trois étages : sus-glottique, glottique, sous-glottique.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Larynx sus-glottique", "Hypopharynx postérieur", "Oropharynx latéral", "Nasopharynx")))
C(Carte("v70-298-02", "298-01", "mecanismes", "Cancers ORL", "unique", 5,
    "Glotte : pourquoi un cancer y métastase-t-il tardivement ?",
    ["Peu de lymphatiques"],
    ["Bon pronostic", "Dysphonie précoce"],
    "Mécanisme",
    "Pauvreté lymphatique et dysphonie précoce : bon pronostic du cancer glottique.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Peu de lymphatiques", "Beaucoup de cartilage", "Muqueuse très épaisse", "Absence de muscle")))
C(Carte("v70-298-03", "298-01", "mecanismes", "Cancers ORL", "unique", 5,
    "Cancer du cavum : quel premier relais ganglionnaire ?",
    ["Spinal haut"],
    ["Zone II-V", "Souvent bilatéral"],
    "Mécanisme",
    "Adénopathie cervicale haute et postérieure, sous la mastoïde.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Spinal haut", "Sous-mental", "Prélaryngé", "Axillaire")))
C(Carte("v70-298-04", "298-01", "mecanismes", "Cancers ORL", "unique", 4,
    "Cancer de la pointe de langue : quel relais ganglionnaire ?",
    ["Sous-mental"],
    ["Zone I", "Drainage antérieur"],
    "Mécanisme",
    "La partie antérieure de la cavité buccale draine vers la zone I.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Sous-mental", "Occipital", "Rétro-auriculaire", "Récurrentiel")))
C(Carte("v70-298-05", "298-01", "mecanismes", "Cancers des VADS", "unique", 4,
    "Quel cancer laryngé se révèle tôt par une voix rauque ?",
    ["Glotte"],
    ["Bon pronostic", "Voix enrouée"],
    "Mécanisme",
    "Dysphonie précoce : diagnostic à un stade limité, bon pronostic.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Glotte", "Hypopharynx", "Cavum", "Oropharynx")))
C(Carte("v70-298-06", "298-04", "sante-publique", "Cancers ORL", "unique", 4,
    "Cancers ORL liés au HPV : pronostic comparé à ceux du tabac ?",
    ["Meilleur"],
    ["Oropharynx", "Radiosensibilité"],
    "Santé publique",
    "Les cancers p16 positifs répondent mieux aux traitements.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Meilleur", "Bien plus mauvais", "Toujours fatal", "Imprévisible")))
C(Carte("v70-298-07", "298-05", "signes", "Cancers ORL", "unique", 4,
    "Dysphonie chez un fumeur : après combien de temps faire une laryngoscopie ?",
    ["3 semaines"],
    ["Sans attendre", "Cordes vocales"],
    "Délai",
    "Toute dysphonie de plus de 3 semaines impose l’examen des cordes vocales.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+3 semaines", "6 mois", "24 heures", "9 semaines")))
C(Carte("v70-298-08", "298-05", "signes", "Cancers ORL", "unique", 4,
    "Épistaxis et obstruction nasale d’un seul côté : quel cancer ?",
    ["Cancer nasosinusien"],
    ["Unilatéralité", "Menuisier"],
    "Diagnostic",
    "Unilatéralité et chronicité : nasofibroscopie.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Cancer nasosinusien", "Cancer du larynx", "Cancer de la langue", "Lymphome du médiastin")))
C(Carte("v70-298-09", "298-05", "signes", "Cancers ORL", "unique", 5,
    "Otite séreuse unilatérale de l’adulte : quel cancer éliminer ?",
    ["Cavum"],
    ["Trompe d’Eustache obstruée", "Nasofibroscopie"],
    "Sémiologie",
    "La tumeur obstrue l’orifice de la trompe d’Eustache.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Cavum", "Plancher buccal", "Corde vocale", "Sinus piriforme")))
C(Carte("v70-298-10", "298-05", "signes", "Cancers ORL", "unique", 5,
    "Cancer de l’hypopharynx : pourquoi un diagnostic tardif ?",
    ["Symptômes longtemps discrets"],
    ["Sinus piriforme", "Adénopathie révélatrice"],
    "Sémiologie",
    "Gêne vague, otalgie : l’adénopathie révèle souvent la tumeur.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Symptômes longtemps discrets", "Tumeur toujours bénigne au début", "Examen impossible", "Absence de facteur de risque")))
C(Carte("v70-298-11", "298-05", "signes", "Cancers ORL", "unique", 4,
    "Dent mobile sans parodontite chez un fumeur : que craindre ?",
    ["Cancer gingival"],
    ["Ulcération", "Biopsie"],
    "Sémiologie",
    "Mobilité dentaire inexpliquée, trou d’extraction qui ne cicatrise pas : tumeur.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Cancer gingival", "Carie débutante", "Bruxisme", "Poussée de sagesse")))
C(Carte("v70-298-12", "298-05", "signes", "Cancers ORL", "unique", 5,
    "Plaque rouge veloutée de la bouche : risque de cancer par rapport à une plaque blanche ?",
    ["Plus élevé"],
    ["Érythroplasie", "Biopsie systématique"],
    "Sémiologie",
    "L’érythroplasie est dysplasique ou carcinomateuse dans plus de 80 % des cas.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Plus élevé", "Identique dans tous les cas", "Dépend de la salive", "Plus faible")))
C(Carte("v70-298-13", "298-05", "signes", "Cancers ORL", "unique", 4,
    "Dyspnée aux deux temps avec cornage chez un fumeur dysphonique : où est l’obstacle ?",
    ["Larynx"],
    ["Inspiratoire surtout", "Trachéotomie parfois"],
    "Sémiologie",
    "La dyspnée laryngée est une bradypnée inspiratoire avec tirage.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Larynx", "Bronches distales", "Alvéoles", "Sinus maxillaire")))
C(Carte("v70-298-14", "298-06", "imagerie", "Cancers ORL", "unique", 4,
    "Photographie : amygdale ulcérée et dure : quel geste ensuite ?",
    ["Biopsie"],
    ["Histologie", "Anesthésie locale"],
    "Imagerie",
    "L’histologie affirme le carcinome, avec recherche de p16.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Biopsie", "Amygdalectomie de routine", "Antibiotique un mois", "Bain de bouche")))
C(Carte("v70-298-15", "298-07", "imagerie", "Cancers ORL", "unique", 4,
    "Photographie : ulcère du bord de langue près d’une dent cassée : quel délai de surveillance ?",
    ["15 jours"],
    ["Supprimer l’épine irritative", "Biopsie sinon"],
    "Échéance",
    "Sans cicatrisation 15 jours après suppression de la cause : biopsie.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+15 jours", "6 mois", "2 heures", "1 an")))
C(Carte("v70-298-16", "298-07", "imagerie", "Cancers ORL", "unique", 4,
    "Quelle partie de la langue est touchée le plus souvent par un carcinome ?",
    ["Bord latéral"],
    ["Contact dentaire", "Portion mobile"],
    "Imagerie",
    "Bord latéral de la langue mobile, tiers moyen.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Bord latéral", "Dos médian", "Papilles du V", "Frein")))
C(Carte("v70-298-17", "298-07", "imagerie", "Cancers ORL", "unique", 5,
    "Photographie : plaque blanche qui part au grattage : quel diagnostic ?",
    ["Candidose"],
    ["Prothèse, antibiotique", "Antifongique"],
    "Imagerie",
    "Les dépôts du muguet se détachent, pas la leucoplasie.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Candidose", "Leucoplasie homogène", "Lichen réticulé", "Carcinome verruqueux")))
C(Carte("v70-298-18", "298-07", "imagerie", "Cancers ORL", "unique", 5,
    "Réseau blanc en dentelle de la face interne des joues : quel diagnostic ?",
    ["Lichen plan"],
    ["Bilatéral", "Surveillance à vie"],
    "Imagerie",
    "Le lichen buccal peut dégénérer (≈ 1 %) : surveillance.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Lichen plan", "Leucoplasie tabagique", "Muguet", "Maladie de Kaposi")))
C(Carte("v70-298-19", "298-09", "imagerie", "Cancers ORL", "unique", 5,
    "Cancer ORL avancé : quel examen cherche des métastases et un second cancer ?",
    ["TEP-scanner"],
    ["FDG", "Stades III et IV"],
    "Exploration",
    "TEP au FDG pour les tumeurs avancées et les adénopathies sans porte d’entrée.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+TEP-scanner", "Échographie du foie", "IRM du genou", "Scintigraphie thyroïdienne")))
C(Carte("v70-298-20", "298-10", "sante-publique", "Cancers ORL", "unique", 4,
    "Tabac et alcool ensemble : comment leurs risques se combinent-ils ?",
    ["Ils se multiplient"],
    ["Synergie", "Oropharynx"],
    "Santé publique",
    "L’effet est multiplicatif : risque multiplié par plus de 30.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Ils se multiplient", "Ils s’annulent", "Ils s’additionnent à moitié", "Ils restent indépendants")))
C(Carte("v70-298-21", "298-10", "prises-en-charge", "Cancers ORL", "unique", 4,
    "Avant une radiothérapie cervicale : quel professionnel voir ?",
    ["Dentiste"],
    ["Extractions", "Gouttières fluorées"],
    "Acteur",
    "Remise en état bucco-dentaire avant irradiation : prévention de l’ostéoradionécrose.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Dentiste", "Ophtalmologiste", "Podologue", "Allergologue")))
C(Carte("v70-298-22", "298-10", "complications", "Cancers ORL", "unique", 4,
    "Irradiation cervicale : quelle hormone contrôler chaque année ?",
    ["TSH"],
    ["Fatigue, frilosité", "À vie"],
    "Biologie",
    "L’hypothyroïdie post-radique touche un tiers des patients.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+TSH", "Cortisol", "Prolactine", "Insuline")))
C(Carte("v70-298-23", "298-10", "complications", "Cancers ORL", "unique", 4,
    "Irradiation des glandes salivaires : quelle séquelle ?",
    ["Bouche sèche"],
    ["Caries", "Substituts salivaires"],
    "Complication",
    "La xérostomie favorise caries et mycoses.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Bouche sèche", "Hypersalivation", "Langue géante", "Gencives pigmentées")))
C(Carte("v70-298-24", "298-10", "sante-publique", "Cancers ORL", "unique", 5,
    "Quel cancer ORL n’est pas lié au tabac mais au virus d’Epstein-Barr ?",
    ["Cancer du nasopharynx"],
    ["Asie du Sud-Est, Maghreb", "UCNT"],
    "Microbiologie",
    "Carcinome indifférencié du cavum : EBV, poissons et viandes séchés salés.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Cancer du nasopharynx", "Cancer du plancher buccal", "Cancer du larynx", "Cancer de la lèvre")))
C(Carte("v70-298-25", "298-10", "sante-publique", "Cancers ORL", "unique", 5,
    "Cancer de la lèvre inférieure : quel facteur de risque ?",
    ["Soleil"],
    ["Agriculteur, marin", "Pipe aussi"],
    "Santé publique",
    "Exposition solaire chronique et tabac.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Soleil", "Radon", "Poussières de bois", "Nickel")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-298-26", "298-01", "sante-publique", "Cancer des VADS", "unique", 5,
    "Cancer de l’oropharynx : quel virus en cause ?",
    ["HPV 16"],
    ["Non-fumeur jeune", "Marqueur p16"],
    "Microbiologie",
    "Meilleur pronostic que les formes liées au tabac.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+HPV 16", "EBV", "HSV-1", "HTLV-1")))
C(Carte("v70-298-27", "298-01", "sante-publique", "Cancer du cavum", "unique", 5,
    "Cancer du cavum : quel virus est associé ?",
    ["EBV"],
    ["Asie du Sud-Est, Maghreb", "Otite séreuse unilatérale"],
    "Microbiologie",
    "La charge virale sert au suivi.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+EBV", "HPV 6", "VHC", "VIH")))
C(Carte("v70-298-28", "298-07", "signes", "Cancer des VADS", "unique", 5,
    "Ulcération buccale : au bout de combien de temps biopsier ?",
    ["15 jours"],
    ["Persistance malgré suppression de l’épine", "Fumeur"],
    "Délai",
    "Toute ulcération indurée impose une biopsie sans délai.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+15 jours", "24 heures", "3 jours", "6 mois")))
C(Carte("v70-298-29", "298-09", "complications", "Radiothérapie ORL", "unique", 5,
    "Radiothérapie ORL : pourquoi la bouche devient-elle sèche ?",
    ["Glandes salivaires irradiées"],
    ["Hyposialie", "Caries"],
    "Complication",
    "D’où gouttières fluorées à vie et soins dentaires avant.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Glandes salivaires irradiées", "Déshydratation", "Nerf facial coupé", "Candidose")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-298-30", "298-06", "signes", "Cancer de l’oropharynx", "unique", 7,
    "Cancer de l’amygdale HPV+ : quel signe révélateur habituel ?",
    ["Adénopathie cervicale"],
    ["Souvent kystique", "Peu ou pas de tabac"],
    "Sémiologie",
    "La tumeur primitive est parfois minuscule.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Adénopathie cervicale", "Dysphonie", "Épistaxis", "Hypoacousie bilatérale")))
C(Carte("v70-298-31", "298-06", "imagerie", "Cancer de l’oropharynx", "unique", 6,
    "Photographie : quel aspect distingue la leucoplasie d’un muguet ?",
    ["Ne se détache pas"],
    ["Plaque blanche", "Raclage à l’abaisse-langue"],
    "Imagerie",
    "Le raclage enlève l’enduit du muguet.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Ne se détache pas", "Saigne toujours", "Disparaît en une nuit", "Démange beaucoup")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-298-32", "298-04", "etiologies", "Cancer des VADS", "unique", 7,
    "Cancer du cavum : quel virus est en cause ?",
    ["Epstein-Barr"],
    ["Asie du Sud-Est, Maghreb", "Otite séreuse unilatérale"],
    "Microbiologie",
    "L’ADN viral plasmatique sert au suivi.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Epstein-Barr", "Papillomavirus 16", "Hépatite C", "Herpès simplex")))
C(Carte("v70-298-33", "298-07", "signes", "Cancer des VADS", "unique", 7,
    "Quelle lésion rouge veloutée de la bouche est la plus dangereuse ?",
    ["Érythroplasie"],
    ["Carcinome souvent déjà présent", "Biopsie d’emblée"],
    "Sémiologie",
    "Risque bien supérieur à la leucoplasie.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Érythroplasie", "Purpura buccal", "Perlèche", "Glossite carentielle")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-298-34", "298-05", "signes", "Cancers des VADS", "unique", 7,
    "Cancer du sinus maxillaire : quel signe orbitaire ?",
    ["Exophtalmie"],
    ["Diplopie, larmoiement", "Rhinorrhée sanglante d’un seul côté"],
    "Sémiologie",
    "Hypoesthésie de la joue aussi.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Exophtalmie", "Énophtalmie", "Myosis", "Cataracte")))
C(Carte("v70-298-35", "298-05", "signes", "Cancers des VADS", "unique", 7,
    "Cancer du cavum : quelle paire crânienne est souvent touchée en premier ?",
    ["VI"],
    ["Diplopie horizontale", "Passage dans la pointe du rocher"],
    "Sémiologie",
    "V touché aussi : douleurs faciales.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+VI", "VIII", "VII", "XII")))
C(Carte("v70-298-36", "298-05", "signes", "Cancers des VADS", "unique", 7,
    "Cancer du plancher buccal : quel trouble de la parole ?",
    ["Voix empâtée"],
    ["Langue fixée", "Hypersalivation"],
    "Sémiologie",
    "Protraction linguale limitée.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Voix empâtée", "Bégaiement", "Voix de fausset", "Écholalie")))
C(Carte("v70-298-37", "298-10", "sante-publique", "Cancers des VADS", "unique", 7,
    "Cancer nasosinusien professionnel : quelle poussière en cause ?",
    ["Bois"],
    ["Menuisier, ébéniste", "Adénocarcinome de l’ethmoïde"],
    "Santé publique",
    "Tableau 47 du régime général.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Bois", "Farine", "Ciment", "Coton")))
C(Carte("v70-298-38", "298-10", "sante-publique", "Cancers des VADS", "unique", 7,
    "Suivi des ébénistes exposés aux bois : quel examen proposer régulièrement ?",
    ["Nasofibroscopie"],
    ["Dès 30 ans après le début", "Tous les deux ans"],
    "Exploration",
    "Label SFMT-HAS.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Nasofibroscopie", "Audiogramme", "Spirométrie seule", "Radiographie des dents")))
C(Carte("v70-298-39", "298-10", "sante-publique", "Cancers des VADS", "unique", 7,
    "Chique de bétel : quel cancer favorise-t-elle ?",
    ["Cavité buccale"],
    ["Asie du Sud, La Réunion", "Joue et gencive"],
    "Santé publique",
    "Fibrose sous-muqueuse précancéreuse.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Cavité buccale", "Thyroïde", "Larynx", "Fosses nasales")))
C(Carte("v70-298-40", "298-10", "sante-publique", "Cancers des VADS", "unique", 7,
    "Tabagisme et bouche : quel professionnel voit le plus tôt les lésions précancéreuses ?",
    ["Chirurgien-dentiste"],
    ["Examen annuel des muqueuses", "Biopsie si doute"],
    "Acteur",
    "Toute lésion de plus de 15 jours.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Chirurgien-dentiste", "Audioprothésiste", "Ophtalmologiste", "Podologue")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-298-41", "298-08", "signes", "Cancers ORL", "unique", 7,
    "Plaque blanche buccale : quel geste la distingue d’une candidose ?",
    ["Racler à l’abaisse-langue"],
    ["Muguet : se détache", "Leucoplasie : adhère"],
    "Sémiologie",
    "Lichen : réseau en fougère.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Racler à l’abaisse-langue", "Éclairer en bleu", "Refroidir", "Rincer au bicarbonate")))
C(Carte("v70-298-42", "298-09", "imagerie", "Cancer des VADS", "unique", 7,
    "Cancer du larynx : quelle imagerie de l’extension locale ?",
    ["Scanner cervicothoracique injecté"],
    ["Cartilage, ganglions, poumon", "Sans apnée prolongée"],
    "Repère",
    "IRM pour l’oropharynx et la langue.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Scanner cervicothoracique injecté", "Orthopantomogramme", "Scintigraphie", "Échographie abdominale")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-298-43", "298-03", "sante-publique", "Cancers ORL", "unique", 7,
    "Cancer des VADS : quelle fréquence d’un second cancer à terme ?",
    ["≈ 1 sur 5"],
    ["Œsophage, bronche", "Panendoscopie"],
    "Santé publique",
    "Champ de cancérisation.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+≈ 1 sur 5", "≈ 1 sur 1 000", "≈ 9 sur 10", "≈ 1 sur 200")))
C(Carte("v70-298-44", "298-04", "sante-publique", "Cancers ORL", "unique", 7,
    "Second cancer après un cancer ORL : quel organe surveiller surtout ?",
    ["Poumon et œsophage"],
    ["Même terrain alcool-tabac", "Lésions synchrones"],
    "Anatomie",
    "Panendoscopie, scanner.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Poumon et œsophage", "Côlon et rectum", "Prostate et testicule", "Thyroïde et peau")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-298-45", "298-01", "germes", "Cancers des VADS", "unique", 7,
    "Cancer du cavum : quelle origine géographique est la plus touchée ?",
    ["Asie du Sud-Est"],
    ["Pourtour méditerranéen aussi", "Virus d’Epstein-Barr"],
    "Santé publique",
    "Poissons salés et nitrosamines y contribuent.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Asie du Sud-Est", "Scandinavie", "Amérique du Nord", "Australie")))
C(Carte("v70-298-46", "298-07", "signes", "Cancer de la cavité buccale", "unique", 6,
    "Cancer buccal : quelle douleur projetée l’accompagne souvent ?",
    ["Otalgie réflexe"],
    ["Tympan normal", "Même côté"],
    "Sémiologie",
    "Nerfs V, IX et X.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Otalgie réflexe", "Sciatique", "Douleur scapulaire", "Migraine avec aura")))
C(Carte("v70-298-47", "298-07", "signes", "Cancer de la cavité buccale", "unique", 7,
    "Ulcère de langue, organe tiré avec peine hors de la bouche : que craindre ?",
    ["Infiltration musculaire profonde"],
    ["Limite de mobilité", "Stade T avancé"],
    "Sémiologie",
    "L’IRM évalue la profondeur.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Infiltration musculaire profonde", "Simple aphte", "Glossite de carence", "Sécheresse buccale")))
C(Carte("v71-298-01", "298-01", "signes", "Cancer du pharynx", "unique", 6,
    "Gêne à avaler, otalgie réflexe et ganglion chez un buveur : quel étage ?",
    ["Hypopharynx"],
    ["Sinus piriforme", "Diagnostic tardif"],
    "Étage",
    "L’examen de la gorge paraît souvent normal : il faut une nasofibroscopie. La panendoscopie complète le bilan.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Hypopharynx", "Nasopharynx", "Glotte", "Cavité buccale")))
C(Carte("v71-298-02", "298-01", "signes", "Ganglion cervical", "unique", 7,
    "Ganglion dur sous l’angle de la mâchoire : quel groupe, relais de l’oropharynx ?",
    ["Sous-digastrique"],
    ["Secteur II", "Amygdale, base de langue"],
    "Groupe",
    "Il se situe au croisement de la jugulaire et du muscle digastrique. C’est l’adénopathie la plus fréquente des VADS.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Sous-digastrique", "Sus-claviculaire", "Prétrachéal", "Occipital")))
C(Carte("v71-298-03", "298-01", "signes", "Otite unilatérale de l’adulte", "unique", 5,
    "Otite séreuse unilatérale de l’adulte : quel étage du pharynx examiner ?",
    ["Nasopharynx"],
    ["Trompe d’Eustache", "Nasofibroscopie"],
    "Étage",
    "Une tumeur obstrue l’orifice de la trompe. Tout adulte avec un épanchement d’un seul côté passe au nasofibroscope.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Nasopharynx", "Oropharynx", "Hypopharynx", "Laryngopharynx")))
C(Carte("v71-298-04", "298-01", "signes", "Étages du larynx", "unique", 6,
    "Bandes ventriculaires et vestibule : quel étage ?",
    ["Larynx sus-glottique"],
    ["Riche en lymphatiques", "Voix conservée"],
    "Étage",
    "Un cancer y donne une gêne pharyngée et des ganglions précoces, la voix ne change que tard.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Larynx sus-glottique", "Glotte", "Sous-glotte", "Oropharynx")))
C(Carte("v71-298-05", "298-01", "mecanismes", "Drainage de la glotte", "unique", 7,
    "Petit cancer d’une corde vocale : pourquoi ne pas curer le cou ?",
    ["Peu de lymphatiques"],
    ["Métastase ganglionnaire rare", "T1"],
    "Raison",
    "Le risque ganglionnaire est inférieur à 5 %. Laser ou radiothérapie suffisent.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Peu de lymphatiques", "Cou inaccessible", "Tumeur bénigne", "Ganglions radiorésistants")))
C(Carte("v71-298-06", "298-01", "signes", "Drainage du cavum", "unique", 9,
    "Ganglion postérieur sous la mastoïde, tumeur du cavum : quelle chaîne ?",
    ["Spinale haute"],
    ["Triangle postérieur du cou", "Nerf XI"],
    "Chaîne",
    "Les adénopathies sont souvent bilatérales et révèlent la maladie dans plus de la moitié des cas.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Spinale haute", "Récurrentielle", "Sous-mentale", "Sus-claviculaire")))
C(Carte("v71-298-07", "298-01", "signes", "Ganglion du menton", "unique", 6,
    "Ganglion médian sous le menton : quel groupe draine la lèvre inférieure ?",
    ["Sous-mental"],
    ["Secteur Ia", "Plancher antérieur"],
    "Groupe",
    "Lèvre inférieure, pointe de langue et plancher antérieur s’y drainent.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Sous-mental", "Sous-digastrique", "Occipital", "Rétropharyngé")))
C(Carte("v71-298-08", "298-01", "signes", "Dysphonie du fumeur", "unique", 3,
    "Dysphonie de plus de trois semaines chez un fumeur : quel étage du larynx inspecter ?",
    ["Glotte"],
    ["Cordes vocales", "Nasofibroscopie"],
    "Étage",
    "La moindre lésion d’une corde vocale change la voix : c’est une chance de diagnostic précoce.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Glotte", "Épiglotte", "Sous-glotte", "Trachée")))
C(Carte("v71-298-09", "298-01", "germes", "Virus de l’oropharynx", "unique", 5,
    "Cancer de l’amygdale du non-fumeur, de meilleur pronostic : quel virus ?",
    ["HPV 16"],
    ["Vaccination des garçons", "Oropharynx"],
    "Virus",
    "Souvent révélé par un ganglion kystique. Le vaccin de l’adolescence le prévient.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+HPV 16", "HPV 6", "HPV 11", "HSV-1")))
C(Carte("v71-298-10", "298-01", "sante-publique", "Terrain du cancer du cavum", "unique", 5,
    "Poisson salé dès l’enfance, cancer du cavum : quelle région du monde ?",
    ["Asie du Sud-Est"],
    ["EBV", "Nitrosamines"],
    "Région",
    "Sud de la Chine surtout ; le Maghreb est une zone de risque intermédiaire.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Asie du Sud-Est", "Europe du Nord", "Amérique du Sud", "Australie")))
C(Carte("v71-298-11", "298-07", "maladies", "Plaie de langue banale", "unique", 3,
    "Petit ulcère buccal douloureux, guéri en dix jours : quel diagnostic ?",
    ["Aphte"],
    ["Fond beurre frais", "Halo rouge"],
    "Diagnostic",
    "Au-delà de trois semaines, on biopsie.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Aphte", "Carcinome", "Syphilis", "Lichen")))
C(Carte("v71-298-12", "298-07", "imagerie", "Endoscopie des VADS", "unique", 4,
    "Quel examen sous anesthésie explore toute la gorge d’un fumeur atteint de cancer ?",
    ["Panendoscopie"],
    ["Biopsies, second cancer", "Œsophage compris"],
    "Examen",
    "Une localisation double est trouvée chez environ un patient sur dix.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Panendoscopie", "Coloscopie", "Nasofibroscopie", "Laparoscopie")))
C(Carte("v71-298-13", "298-07", "maladies", "Blanc qui se détache", "unique", 2,
    "Quelle lésion blanche de la bouche se retire avec une compresse ?",
    ["Candidose"],
    ["Muguet", "Antibiotique, corticoïde inhalé"],
    "Lésion",
    "La leucoplasie, elle, ne se détache pas : on la surveille et on la biopsie.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Candidose", "Leucoplasie", "Lichen plan", "Carcinome")))
C(Carte("v71-298-14", "298-07", "maladies", "Dentelle des joues", "unique", 5,
    "Quelle dermatose dessine des stries de Wickham dans la bouche ?",
    ["Lichen plan"],
    ["Ne se détache pas", "Poignets, papules violettes"],
    "Diagnostic",
    "Les formes érosives se surveillent à cause d’un risque de cancer.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Lichen plan", "Candidose", "Leucoplasie", "Aphte")))
C(Carte("v71-298-15", "298-07", "signes", "Tache rouge veloutée", "unique", 6,
    "Quelle lésion précancéreuse rouge de la bouche dégénère le plus ?",
    ["Érythroplasie"],
    ["Veloutée, indolore", "Biopsie immédiate"],
    "Lésion",
    "Elle contient souvent déjà un cancer in situ.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Érythroplasie", "Leucoplasie homogène", "Lichen réticulé", "Fibrome")))
C(Carte("v71-298-16", "298-07", "signes", "Oreille et langue", "unique", 5,
    "Quelle douleur à distance signale un cancer de la langue ?",
    ["Otalgie"],
    ["Tympan normal", "Nerf commun"],
    "Douleur",
    "Une oreille douloureuse à tympan normal impose d’examiner la bouche et la gorge.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Otalgie", "Céphalée", "Cervicalgie", "Douleur oculaire")))
C(Carte("v71-298-17", "298-07", "complications", "Langue fixée", "unique", 7,
    "Que signifie une langue tumorale qui ne se tire plus ?",
    ["Infiltration musculaire"],
    ["Tumeur évoluée", "IRM"],
    "Signification",
    "Les muscles extrinsèques atteints classent la tumeur en T4.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Infiltration musculaire", "Simple douleur", "Infection", "Sécheresse")))
C(Carte("v71-298-18", "298-10", "seuils", "Avant l’adolescence", "unique", 2,
    "HPV : à quel âge le vaccin est-il proposé aux filles et aux garçons ?",
    ["11 à 14 ans"],
    ["Deux doses", "Campagne au collège"],
    "Âge",
    "Le rattrapage va maintenant jusqu’à 26 ans.",
    ("HAS, 2025", "https://www.has-sante.fr/jcms/p_3605077/fr/papillomavirus-hpv-le-rattrapage-vaccinal-recommande-chez-les-femmes-et-les-hommes-jusqu-a-26-ans-revolus"), saisie=unique("+11 à 14 ans", "2 à 4 ans", "6 à 8 ans", "20 à 24 ans")))
C(Carte("v71-298-19", "298-10", "etiologies", "Deux poisons associés", "unique", 2,
    "Carcinome de la langue ou du larynx : quelles expositions en sont responsables ?",
    ["Tabac et alcool"],
    ["Effet synergique", "HPV pour l’oropharynx"],
    "Expositions",
    "Le sevrage des deux réduit le risque de récidive.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Tabac et alcool", "Radon et amiante", "Soleil et arsenic", "Benzène et plomb")))
C(Carte("v71-298-20", "298-10", "complications", "Un cancer peut en cacher un autre", "unique", 3,
    "Malade guéri d’un carcinome ORL : que surveiller pendant des années ?",
    ["Second cancer"],
    ["Poumon, œsophage, ORL", "Sevrage tabagique"],
    "Événement",
    "Le risque est de l’ordre de 2 à 4 % par an.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Second cancer", "Diabète de type 1", "Infarctus rénal", "Maladie de Parkinson")))
C(Carte("v71-298-21", "298-10", "seuils", "Une voix qui reste rauque", "unique", 2,
    "Voix rauque d’un fumeur : au bout de combien de temps voir un ORL ?",
    ["Plus de 3 semaines"],
    ["Nasofibroscopie", "Odynophagie ou otalgie aussi"],
    "Durée",
    "La règle vaut pour tout symptôme ORL unilatéral.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Plus de 3 semaines", "Plus de 3 mois", "Plus de 6 mois", "Plus d’un an")))
C(Carte("v71-298-22", "298-10", "germes", "Une amygdale trop grosse", "unique", 3,
    "Papillomavirus 16 : quel siège ORL touche-t-il surtout ?",
    ["Oropharynx"],
    ["Amygdale, base de langue", "p16 positif"],
    "Siège",
    "Le pronostic est meilleur que sans HPV.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Oropharynx", "Larynx", "Hypopharynx", "Fosses nasales")))
C(Carte("v71-298-23", "298-10", "mecanismes", "Un plus un font bien plus que deux", "unique", 4,
    "Fumer et boire : quel effet sur le risque de cancer ORL ?",
    ["Ils se multiplient"],
    ["Synergie", "Alcool solvant des carcinogènes"],
    "Effet",
    "On propose le double sevrage.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Ils se multiplient", "Ils s’additionnent", "Ils s’annulent", "Ils se neutralisent en partie")))
C(Carte("v71-298-24", "298-10", "etiologies", "Asie du Sud-Est, Maghreb", "unique", 4,
    "EBV et tumeurs ORL : quel cancer lui est associé ?",
    ["Cancer du nasopharynx"],
    ["Otite séreuse unilatérale", "Ganglion haut du cou"],
    "Cancer",
    "Il est très radiosensible.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Cancer du nasopharynx", "Cancer du larynx", "Cancer de la parotide", "Cancer de la langue")))
C(Carte("v71-298-25", "298-10", "etiologies", "Métiers de plein air", "unique", 3,
    "Agriculteurs et marins : quelle exposition abîme leur lèvre inférieure ?",
    ["Soleil"],
    ["Chéilite actinique", "Pipe aussi"],
    "Exposition",
    "Un stick protecteur est conseillé.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Soleil", "Froid", "Sel", "Iode")))
C(Carte("v71-298-26", "298-10", "prises-en-charge", "Bois et ethmoïde", "unique", 5,
    "Travailleurs du bois : comment dépister un adénocarcinome de l’ethmoïde ?",
    ["Nasofibroscopie"],
    ["Tous les deux ans après trente ans d’exposition", "Maladie professionnelle"],
    "Examen",
    "L’obstruction nasale unilatérale doit alerter.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Nasofibroscopie", "Radiographie des sinus", "Dosage du CEA", "Audiogramme")))
C(Carte("v71-298-27", "298-10", "etiologies", "Mâcher à longueur de journée", "unique", 4,
    "Noix d’arec mâchée en Asie du Sud : quel siège de cancer ?",
    ["Cavité buccale"],
    ["Fibrose sous-muqueuse", "Joue et gencive"],
    "Siège",
    "Le tabac ajouté à la chique aggrave le risque.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Cavité buccale", "Nasopharynx", "Œsophage bas", "Glande parotide")))
C(Carte("v71-298-28", "298-08", "signes", "Un abaisse-langue suffit", "unique", 2,
    "Tache blanche de la joue : comment savoir en dix secondes si c’est du muguet ?",
    ["Racler à l’abaisse-langue"],
    ["Candidose : la plaque part", "Leucoplasie : elle reste"],
    "Geste",
    "Un prélèvement confirme si besoin.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Racler à l’abaisse-langue", "Presser avec un verre", "Percuter la joue", "Refroidir avec un glaçon")))
C(Carte("v71-298-29", "298-10", "complications", "Après les rayons", "unique", 3,
    "Radiothérapie cervicale : quelle gêne chronique décrivent les patients à table ?",
    ["Bouche sèche"],
    ["Caries rapides", "Fluor à vie"],
    "Gêne",
    "L’IMRT épargne mieux la parotide.",
    ("INCa · Cancers des voies aérodigestives supérieures", "https://www.e-cancer.fr"), saisie=unique("+Bouche sèche", "Langue poilue", "Faim excessive", "Salive trop abondante")))
C(Carte("v71-298-30", "298-08", "signes", "Ni lichen, ni muguet", "unique", 3,
    "Leucoplasie d’un fumeur : comment la décrit-on par exclusion ?",
    ["Plaque blanche non détachable inclassable"],
    ["Tabac", "Biopsie"],
    "Définition",
    "Le tabac est la première cause.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Plaque blanche non détachable inclassable", "Dépôt crémeux facile à enlever", "Réseau blanc en feuille de fougère", "Ulcération à fond jaunâtre")))
C(Carte("v71-298-31", "298-02", "maladies", "Le virus d’Epstein-Barr", "unique", 2,
    "Quel carcinome du cavum naît chez des patients du bassin méditerranéen ?",
    ["UCNT"],
    ["Adénopathie cervicale révélatrice", "Très radiosensible"],
    "Type",
    "La radiothérapie en est la base.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+UCNT", "Mélanome muqueux", "Adénocarcinome tubuleux", "Sarcome")))
C(Carte("v71-298-32", "298-02", "sante-publique", "Le cancer de l’ébéniste", "unique", 1,
    "Cancer de l’ébéniste : quelle exposition est en cause ?",
    ["Poussières de bois"],
    ["Tableau 47", "Latence de 30 ans"],
    "Exposition",
    "Il relève du tableau 47 des maladies professionnelles.",
    ("Collège français d’ORL et de chirurgie cervico-faciale · Référentiel", "https://www.orlfrance.org"), saisie=unique("+Poussières de bois", "Vapeurs de solvants", "Fumées de soudage", "Fibres d’amiante")))
