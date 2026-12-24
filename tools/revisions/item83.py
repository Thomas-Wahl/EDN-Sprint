"""Item 83 · Infections et inflammations oculaires."""

from outils import Carte, Lot, appariement, multiple, ordre, tri, unique, vrai_faux

COUF = ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr")
ANSM = ("ANSM · Collyres antibiotiques et corticoïdes, bon usage", "https://ansm.sante.fr")

LOT = Lot(items=[83], theme={83: "ophtalmo"}, icone={83: "eye"}, etiquette={83: "Œil rouge"})
C = LOT.cartes.append

C(Carte("oeil-examen", "83-01", "signes", "Examen d’un œil rouge", "multi", 1,
    "Éléments clés de l’examen d’un œil rouge ?",
    ["Acuité visuelle, douleur, type de rougeur, pupille, fluorescéine, tonus"],
    ["Baisse d’acuité", "Topographie de la rougeur"],
    "Examen",
    "Interrogatoire : baisse d’acuité visuelle, douleur (superficielle à type de sable ou profonde), photophobie, sécrétions, prurit, port de lentilles, traumatisme, antécédents. Examen : acuité visuelle de chaque œil, type de rougeur (diffuse prédominant aux culs-de-sac ou cercle périkératique), pupille (taille, réflexe), test à la fluorescéine, tonus oculaire, lampe à fente et fond d’œil chez l’ophtalmologiste.",
    COUF, saisie=multiple("+Mesure de l’acuité visuelle", "+Recherche d’un cercle périkératique", "+Examen de la pupille", "+Test à la fluorescéine", "Audiogramme", "Mesure du champ visuel")))
C(Carte("oeil-sans-bav", "83-02", "maladies", "Œil rouge sans baisse d’acuité", "sort", 1,
    "Œil rouge avec ou sans baisse d’acuité visuelle ?",
    ["Sans : conjonctivite, hémorragie sous-conjonctivale, épisclérite ; avec : kératite, uvéite, glaucome aigu"],
    ["Urgence ophtalmologique", "Gravité"],
    "Acuité",
    "Œil rouge sans baisse d’acuité : conjonctivite, hémorragie sous-conjonctivale, épisclérite, sclérite (douloureuse), pris en charge par le généraliste sauf sclérite. Œil rouge avec baisse d’acuité : kératite, uvéite antérieure, glaucome aigu par fermeture de l’angle, endophtalmie : urgence ophtalmologique.",
    COUF, saisie=tri("Sans baisse d’acuité", "Avec baisse d’acuité", a=["Conjonctivite virale", "Hémorragie sous-conjonctivale", "Épisclérite"], b=["Kératite sur lentilles", "Uvéite antérieure aiguë", "Glaucome aigu par fermeture de l’angle"])))
C(Carte("oeil-hsc", "83-03", "maladies", "Hémorragie sous-conjonctivale", "multi", 1,
    "Hémorragie sous-conjonctivale spontanée : conduite ?",
    ["Nappe rouge indolore sans baisse visuelle ; mesurer la PA, vérifier l’INR"],
    ["Bénigne", "Contexte"],
    "Hémorragie",
    "Hémorragie sous-conjonctivale : nappe rouge sombre homogène, bien limitée, indolore, sans baisse d’acuité, souvent après un effort ou spontanée ; résorption en 2 à 3 semaines. Mesurer la pression artérielle, vérifier un traitement anticoagulant (INR) ; bilan d’hémostase si récidives. Après un traumatisme : éliminer une plaie du globe.",
    COUF, saisie=multiple("+Mesure de la pression artérielle", "+Contrôle de l’INR sous AVK", "+Résorption spontanée", "+Éliminer une plaie du globe si traumatisme", "Collyre corticoïde", "Antibiotique local")))
C(Carte("oeil-conj", "83-04", "maladies", "Types de conjonctivite", "match", 1,
    "Associe chaque conjonctivite à son signe évocateur.",
    ["Virale : larmoiement, adénopathie prétragienne ; bactérienne : sécrétions purulentes ; allergique : prurit"],
    ["Pas de baisse d’acuité", "Contagiosité"],
    "Conjonctivite",
    "Conjonctivite : rougeur diffuse prédominant aux culs-de-sac, sensation de grains de sable, sécrétions, sans baisse d’acuité, pupille normale. Virale (adénovirus) : larmoiement, follicules, adénopathie prétragienne, bilatéralisation, très contagieuse. Bactérienne : sécrétions purulentes, paupières collées le matin. Allergique : prurit, chémosis, papilles, bilatérale, saisonnière.",
    COUF, saisie=appariement(("Larmoiement et adénopathie prétragienne", "Conjonctivite virale"), ("Sécrétions purulentes et paupières collées", "Conjonctivite bactérienne"), ("Prurit intense et chémosis", "Conjonctivite allergique"))))
C(Carte("oeil-conj-ttt", "83-04", "prises-en-charge", "Traitement de la conjonctivite", "truefalse", 2,
    "Traitement d’une conjonctivite : vrai ou faux ?",
    ["Lavages au sérum physiologique, hygiène ; antibiotique si bactérienne avec facteur de gravité"],
    ["Contagion", "Pas de corticoïde"],
    "Traitement",
    "Conjonctivite virale : lavages au sérum physiologique, antiseptique, hygiène stricte (lavage des mains, linge personnel), éviction selon le contexte ; pas d’antibiotique. Bactérienne : lavages et antiseptique, collyre antibiotique en cas de facteur de gravité (sécrétions abondantes, chémosis, kératite, terrain). Allergique : éviction, antihistaminique ou antidégranulant local. Pas de corticoïde sans examen ophtalmologique.",
    ANSM, saisie=vrai_faux("V Les lavages au sérum physiologique sont la base | Les lavages au sérum physiologique sont inutiles", "F Toute conjonctivite justifie un antibiotique | Toute conjonctivite ne justifie pas un antibiotique", "V Le lavage des mains limite la contagion | Le lavage des mains est inutile", "F Un collyre corticoïde est prescrit d’emblée | Un collyre corticoïde n’est pas prescrit d’emblée")))
C(Carte("oeil-episclerite", "83-05", "maladies", "Épisclérite ou sclérite", "sort", 2,
    "Épisclérite ou sclérite ?",
    ["Épisclérite : rougeur en secteur, peu douloureuse, blanchit ; sclérite : douleur intense, violacée, maladie systémique"],
    ["Néosynéphrine", "Polyarthrite rhumatoïde"],
    "Profondeur",
    "Épisclérite : rougeur localisée en secteur, gêne modérée, vaisseaux mobiles qui blanchissent après néosynéphrine, bénigne. Sclérite : douleur profonde intense irradiant, réveillant la nuit, rougeur violacée qui ne blanchit pas, risque de complication (amincissement scléral) ; elle impose un bilan de maladie systémique (polyarthrite rhumatoïde, vascularites à ANCA, MICI, lupus).",
    COUF, saisie=tri("Épisclérite", "Sclérite", a=["Rougeur en secteur peu douloureuse", "Blanchit après néosynéphrine", "Évolution bénigne"], b=["Douleur profonde nocturne", "Rougeur violacée", "Bilan de vascularite"])))
C(Carte("oeil-avec-bav", "83-06", "prises-en-charge", "Œil rouge avec baisse d’acuité", "single", 1,
    "Œil rouge douloureux avec baisse d’acuité : conduite ?",
    ["Avis ophtalmologique en urgence"],
    ["Pas de collyre corticoïde", "Kératite, uvéite, glaucome"],
    "Œil menacé",
    "Un œil rouge douloureux avec baisse d’acuité visuelle relève d’un examen ophtalmologique en urgence (kératite, uvéite, glaucome aigu par fermeture de l’angle, endophtalmie). Ne pas prescrire de collyre corticoïde ni anesthésique ; retirer les lentilles.",
    COUF, saisie=unique("+Avis ophtalmologique en urgence", "Collyre antibiotique", "Collyre corticoïde", "Larmes artificielles")))
C(Carte("oeil-keratite", "83-07", "maladies", "Kératite", "multi", 1,
    "Signes d’une kératite ?",
    ["Douleur, photophobie, larmoiement, blépharospasme, cercle périkératique, fluorescéine positive"],
    ["Lentilles", "Ulcère"],
    "Kératite",
    "Kératite : douleur superficielle vive, photophobie, larmoiement, blépharospasme, cercle périkératique, baisse d’acuité variable, prise de fluorescéine (ponctuée ou ulcère). Causes : abcès bactérien sur lentilles (Pseudomonas) ou amibien, herpès (ulcère dendritique), zona, sécheresse, ultraviolets, corps étranger. Urgence : arrêt des lentilles, prélèvement par l’ophtalmologiste, traitement anti-infectieux, jamais de corticoïde d’emblée.",
    COUF, saisie=multiple("+Photophobie", "+Larmoiement", "+Cercle périkératique", "+Prise de fluorescéine", "Prurit isolé", "Pupille en mydriase aréactive")))
C(Carte("oeil-lentilles", "83-07", "maladies", "Kératite sur lentilles", "single", 2,
    "Porteur de lentilles, œil très douloureux, tache blanche cornéenne : diagnostic ?",
    ["Abcès de cornée"],
    ["Pseudomonas, amibes", "Urgence"],
    "Kératite infectieuse",
    "Une tache blanche cornéenne avec douleur intense et cercle périkératique chez un porteur de lentilles est un abcès de cornée (Pseudomonas, amibes) : urgence ophtalmologique, retrait des lentilles (conservées pour analyse), grattage cornéen pour culture, collyres antibiotiques renforcés.",
    COUF, saisie=unique("+Abcès de cornée", "Conjonctivite allergique", "Hémorragie sous-conjonctivale", "Épisclérite")))
C(Carte("oeil-uveite", "83-08", "maladies", "Uvéites", "match", 2,
    "Associe chaque forme d’uvéite à ses signes.",
    ["Antérieure : œil rouge, douleur, myosis, Tyndall ; postérieure : myodésopsies, BAV, œil blanc"],
    ["Lampe à fente", "Synéchies"],
    "Uvéite",
    "Uvéite antérieure : œil rouge douloureux, cercle périkératique, photophobie, baisse d’acuité modérée, myosis, effet Tyndall de chambre antérieure, précipités rétrocornéens, synéchies irido-cristalliniennes (pupille irrégulière). Uvéite postérieure : œil souvent blanc et indolore, myodésopsies, baisse d’acuité, hyalite, foyers choriorétiniens. Panuvéite : atteinte de tous les segments. Causes : HLA-B27, sarcoïdose, Behçet, herpès, toxoplasmose, tuberculose, syphilis.",
    COUF, saisie=appariement(("Œil rouge, myosis, Tyndall", "Uvéite antérieure"), ("Myodésopsies et foyers choriorétiniens", "Uvéite postérieure"), ("Atteinte de tous les segments", "Panuvéite"))))
C(Carte("oeil-uveite-cause", "83-08", "etiologies", "Causes d’uvéite antérieure aiguë", "single", 2,
    "Homme jeune, lombalgies nocturnes, uvéite antérieure aiguë unilatérale : cause ?",
    ["Spondyloarthrite HLA-B27"],
    ["À bascule", "Récidivante"],
    "Cause",
    "L’uvéite antérieure aiguë unilatérale, récidivante, à bascule, est très évocatrice d’une spondyloarthrite liée au HLA-B27. Traitement : corticoïdes locaux et collyres mydriatiques (prévention des synéchies) prescrits par l’ophtalmologiste, et prise en charge rhumatologique.",
    COUF, saisie=unique("+Spondyloarthrite HLA-B27", "Toxoplasmose", "Diabète", "Sclérose en plaques")))
C(Carte("oeil-prelevement", "83-09", "biologie", "Prélèvement conjonctival", "multi", 3,
    "Prélèvement conjonctival : modalités ?",
    ["Avant tout collyre, écouvillon du cul-de-sac inférieur, culture et PCR"],
    ["Indications", "Âge du patient"],
    "Prélèvement",
    "Le prélèvement conjonctival se fait avant tout traitement anti-infectieux local, par écouvillonnage du cul-de-sac conjonctival inférieur (paupière inférieure éversée), sans toucher les cils, pour examen direct, culture et PCR (Chlamydia, adénovirus, herpès). Indications : conjonctivite néonatale, sévère, résistante au traitement, chronique ou atypique.",
    COUF, saisie=multiple("+Avant tout collyre anti-infectieux", "+Écouvillonnage du cul-de-sac inférieur", "+Conjonctivite du nouveau-né", "+PCR Chlamydia possible", "Après une semaine d’antibiotique", "Prélèvement sur les cils")))
C(Carte("oeil-secheresse", "83-10", "etiologies", "Sécheresse oculaire", "multi", 2,
    "Facteurs aggravants de la sécheresse oculaire ?",
    ["Âge, femme ménopausée, écrans, climatisation, lentilles, médicaments, Sjögren"],
    ["Fréquente", "Collyres avec conservateurs"],
    "Sécheresse",
    "La sécheresse oculaire est très fréquente (jusqu’à un tiers des plus de 50 ans), surtout chez la femme ménopausée. Facteurs aggravants : âge, travail sur écran (clignement réduit), climatisation, pollution, lentilles, chirurgie réfractive, médicaments (anticholinergiques, antidépresseurs, antihistaminiques, isotrétinoïne, collyres avec conservateurs), syndrome de Gougerot-Sjögren, dysfonction meibomienne.",
    COUF, saisie=multiple("+Travail prolongé sur écran", "+Climatisation", "+Port de lentilles", "+Médicaments anticholinergiques", "+Syndrome de Gougerot-Sjögren", "Grossesse en cours", "Myopie")))
C(Carte("oeil-secheresse-ttt", "83-11", "medicaments", "Traitement de la sécheresse oculaire", "multi", 1,
    "Traitements de la sécheresse oculaire ?",
    ["Larmes artificielles sans conservateur, gels, hygiène palpébrale, mesures d’environnement"],
    ["Immunomodulateur local", "Bouchons méatiques"],
    "Sécheresse",
    "Traitement : substituts lacrymaux sans conservateur (larmes artificielles, gels, acide hyaluronique), hygiène palpébrale (compresses chaudes, massages) si dysfonction meibomienne, mesures d’environnement (pauses sur écran, humidification), revue des médicaments ; formes sévères : ciclosporine en collyre, bouchons méatiques, sérum autologue.",
    COUF, saisie=multiple("+Larmes artificielles sans conservateur", "+Hygiène palpébrale", "+Pauses lors du travail sur écran", "+Ciclosporine en collyre si forme sévère", "Collyre anesthésique au long cours", "Collyre corticoïde au long cours")))
C(Carte("oeil-collyres", "83-12", "medicaments", "Collyres à risque", "match", 1,
    "Associe chaque collyre à sa règle de prescription.",
    ["Anesthésique : jamais prescrit ; corticoïde : seulement après examen ophtalmologique ; antibiotique : conjonctivite bactérienne grave"],
    ["Herpès", "Kératite toxique"],
    "Collyre",
    "Collyre anesthésique : réservé à l’examen, jamais prescrit au patient (masque la douleur, retarde la cicatrisation, kératite toxique, ulcère). Collyre corticoïde : uniquement après examen à la lampe à fente, contre-indiqué dans la kératite herpétique épithéliale et les infections non contrôlées ; risques au long cours : hypertonie oculaire (glaucome cortisonique) et cataracte. Collyre antibiotique : conjonctivite bactérienne avec facteur de gravité, kératite bactérienne (sur avis spécialisé).",
    ANSM, saisie=appariement(("Collyre anesthésique", "Jamais prescrit au patient"), ("Collyre corticoïde", "Après examen à la lampe à fente"), ("Collyre antibiotique", "Conjonctivite bactérienne avec gravité"))))
C(Carte("oeil-corticoides-ci", "83-12", "medicaments", "Risques des collyres corticoïdes", "multi", 2,
    "Risques des collyres corticoïdes ?",
    ["Aggravation d’une kératite herpétique, glaucome cortisonique, cataracte, surinfection"],
    ["Ophtalmologiste", "Fond d’œil et tonus"],
    "Corticoïdes",
    "Les collyres corticoïdes exposent à l’aggravation dramatique d’une kératite herpétique ou fongique (perforation), à l’hypertonie oculaire et au glaucome cortisonique, à la cataracte sous-capsulaire postérieure et aux surinfections. Ils ne sont jamais prescrits devant un œil rouge sans diagnostic ophtalmologique.",
    ANSM, saisie=multiple("+Aggravation d’une kératite herpétique", "+Glaucome cortisonique", "+Cataracte", "+Surinfection fongique", "Myopie", "Décollement de rétine immédiat")))

# --- variantes 2026-12 ---
C(Carte("oeil-v-conj", "083-02", "maladies", "Œil rouge sans baisse d’acuité", "single", 6,
    "Œil rouge, sécrétions purulentes, acuité normale, peu de douleur. Diagnostic ?",
    ["Conjonctivite bactérienne"],
    ["Paupières collées", "Culs-de-sac", "Contagion"],
    "Sans baisse d’acuité",
    "Œil rouge sans baisse d’acuité : conjonctivite (bactérienne : sécrétions purulentes ; virale : larmoiement, adénopathie prétragienne ; allergique : prurit), hémorragie sous-conjonctivale, épisclérite. Avec baisse d’acuité : kératite, uvéite, glaucome aigu, endophtalmie.",
    COUF, saisie=unique("+Conjonctivite bactérienne", "Uvéite antérieure granulomateuse", "Kératite herpétique dendritique", "Glaucome aigu")))
C(Carte("oeil-v-exam", "083-01", "signes", "Examen d’un œil rouge", "truefalse", 6,
    "Examen d’un œil rouge : vrai ou faux ?",
    ["Acuité, douleur, rougeur, pupille, fluorescéine"],
    ["Vision", "Limbe", "Corticoïdes"],
    "Démarche",
    "Interrogatoire et examen : acuité visuelle (en premier), douleur, photophobie, type de rougeur (diffuse, cercle périkératique, en secteur), sécrétions, pupille, test à la fluorescéine, tonus oculaire. Pas de collyre corticoïde sans diagnostic (kératite herpétique).",
    COUF, saisie=vrai_faux("V L’acuité visuelle se mesure en premier | L’acuité visuelle se mesure en dernier",
                           "V Un cercle périkératique évoque une atteinte sévère | Un cercle périkératique évoque une conjonctivite",
                           "F Un collyre corticoïde est utile sans diagnostic | Un collyre corticoïde est dangereux sans diagnostic")))
C(Carte("oeil-v-hsc", "083-03", "biologie", "Hémorragie sous-conjonctivale", "single", 6,
    "Hémorragie sous-conjonctivale spontanée chez un patient sous AVK. À vérifier ?",
    ["INR"],
    ["Anticoagulant", "Surdosage", "Pression artérielle"],
    "Cause favorisante",
    "Hémorragie sous-conjonctivale : nappe rouge sombre indolore, acuité normale, bénigne et spontanément résolutive. Rechercher une HTA, un surdosage en anticoagulant (INR), un trouble de l’hémostase si récidives, un traumatisme (plaie oculaire).",
    COUF, saisie=unique("+INR", "Glycémie", "Troponine", "CRP")))
C(Carte("oeil-v-scler", "083-05", "maladies", "Sclérite", "single", 6,
    "Œil rouge très douloureux, rougeur violacée, polyarthrite rhumatoïde. Diagnostic ?",
    ["Sclérite"],
    ["Profond", "Maladie systémique", "Collyre vasoconstricteur"],
    "Douleur intense",
    "Épisclérite : rougeur en secteur, peu douloureuse, qui blanchit au vasoconstricteur, bénigne. Sclérite : douleur intense irradiant, rougeur violacée qui ne blanchit pas, risque de perforation, associée à une maladie systémique (polyarthrite rhumatoïde, vascularite) : avis spécialisé.",
    COUF, saisie=unique("+Sclérite", "Épisclérite", "Conjonctivite", "Hémorragie sous-conjonctivale")))
C(Carte("oeil-w-sans-bav", "083-02", "prises-en-charge", "Œil rouge sans baisse d’acuité", "single", 6,
    "Œil rouge sans baisse d’acuité, douleur modérée : diagnostic le plus fréquent ?",
    ["Conjonctivite"],
    ["Sécrétions", "Bénin", "Rougeur diffuse"],
    "Cause bénigne",
    "Œil rouge sans baisse d’acuité : conjonctivite, hémorragie sous-conjonctivale, épisclérite, sclérite. Avec baisse d’acuité : kératite, uvéite, glaucome aigu, endophtalmie (avis ophtalmologique urgent).",
    COUF, saisie=unique("+Conjonctivite", "Glaucome aigu", "Uvéite antérieure", "Kératite bactérienne sur lentille de contact")))
C(Carte("oeil-w-exam", "083-01", "signes", "Examen d’un œil rouge", "single", 6,
    "Œil rouge : premier élément de l’examen à recueillir ?",
    ["Acuité visuelle"],
    ["Mesure", "Orientation", "Urgence"],
    "Élément d’orientation",
    "Examen d’un œil rouge : acuité visuelle (oriente), topographie de la rougeur (diffuse ou cercle périkératique), douleur, sécrétions, aspect de la cornée (fluorescéine), pupille, tonus oculaire.",
    COUF, saisie=unique("+Acuité visuelle", "Fond d’œil dilaté", "Champ visuel", "Tomographie en cohérence optique maculaire")))
C(Carte("oeil-w-hsc", "083-03", "signes", "Hémorragie sous-conjonctivale", "single", 6,
    "Hémorragie sous-conjonctivale récidivante : chiffre à mesurer ?",
    ["Pression artérielle"],
    ["Tension", "Hypertension", "Récidive"],
    "Cause générale",
    "Hémorragie sous-conjonctivale : rouge vif en nappe, indolore, acuité normale. Spontanée et isolée : bénigne. Rechercher hypertension artérielle, surdosage en anticoagulant (INR) ou trouble de l’hémostase si récidive ; traumatisme : éliminer une plaie du globe.",
    COUF, saisie=unique("+Pression artérielle", "Glycémie", "Pression intraoculaire", "Fréquence cardiaque au repos et à l’effort")))
C(Carte("oeil-w-scler", "083-05", "signes", "Épisclérite et sclérite", "single", 6,
    "Sclérite : caractère qui la distingue de l’épisclérite ?",
    ["Douleur intense"],
    ["Rougeur violacée", "Profond", "Maladie systémique"],
    "Intensité",
    "Épisclérite : rougeur localisée, gêne modérée, bénigne. Sclérite : rougeur violacée, douleur intense irradiant, non blanchie par la phényléphrine ; rechercher une maladie systémique (polyarthrite rhumatoïde, vascularite).",
    COUF, saisie=unique("+Douleur intense", "Sécrétions purulentes", "Prurit", "Rougeur bilatérale avec larmoiement clair")))
C(Carte("oeil-w-anesth", "083-12", "medicaments", "Collyres", "single", 6,
    "Collyre anesthésique : contre-indication ?",
    ["Prescription au patient"],
    ["Usage répété", "Kératite", "Cabinet"],
    "Usage réservé à l’examen",
    "Collyres anesthésiques : réservés à l’examen (jamais prescrits au patient : retard de cicatrisation, kératite, ulcère). Corticoïdes : contre-indiqués sans diagnostic (kératite herpétique, ulcère), risque de glaucome et de cataracte. Antibiotiques : conjonctivite bactérienne avec facteurs de gravité.",
    ANSM, saisie=unique("+Prescription au patient", "Examen à la lampe à fente", "Retrait d’un corps étranger", "Mesure du tonus oculaire au cabinet")))
C(Carte("oeil-w-conj", "083-04", "signes", "Conjonctivite", "single", 6,
    "Conjonctivite avec prurit et larmoiement bilatéral : origine ?",
    ["Allergique"],
    ["Saison", "Atopie", "Démangeaison"],
    "Contexte",
    "Conjonctivites : bactérienne (sécrétions purulentes, paupières collées), virale (larmoiement, follicules, adénopathie prétragienne, contagieuse), allergique (prurit, chémosis, bilatérale, saisonnière).",
    COUF, saisie=unique("+Allergique", "Bactérienne", "Virale", "Gonococcique du nouveau-né")))
C(Carte("oeil-w-kerat", "083-07", "signes", "Kératite", "single", 6,
    "Kératite : test qui révèle les lésions cornéennes ?",
    ["Fluorescéine"],
    ["Colorant", "Lumière bleue", "Ulcération"],
    "Coloration",
    "Kératite : douleur, photophobie, larmoiement, baisse d’acuité, cercle périkératique ; lésions cornéennes prenant la fluorescéine (ulcère dendritique herpétique). Porteur de lentilles : abcès bactérien ou amibien.",
    COUF, saisie=unique("+Fluorescéine", "Phényléphrine", "Atropine", "Mesure du tonus par aplanation")))
C(Carte("oeil-w-uv", "083-08", "signes", "Uvéite", "single", 6,
    "Uvéite antérieure : signe visible à la lampe à fente ?",
    ["Effet Tyndall"],
    ["Chambre antérieure", "Cellules", "Inflammation"],
    "Signe biomicroscopique",
    "Uvéite antérieure : œil rouge douloureux, cercle périkératique, baisse d’acuité, photophobie, myosis, Tyndall de chambre antérieure, précipités rétrocornéens, synéchies. Uvéite postérieure : baisse d’acuité, myodésopsies, hyalite.",
    COUF, saisie=unique("+Effet Tyndall", "Œdème papillaire", "Pinguécula", "Hémorragie sous-conjonctivale en nappe")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("oeil-z-herpes", "083-07", "germes", "Kératite herpétique", "single", 4,
    "Kératite : ulcère en arbre ramifié à la fluorescéine, cause ?",
    ["Herpès (HSV)"],
    ["Dendrite", "Coloration", "Virus"],
    "Aspect typique",
    "L’ulcère dendritique (en arbre ramifié) coloré par la fluorescéine est typique de la kératite herpétique ; les corticoïdes locaux sont contre-indiqués, le traitement est antiviral.",
    COUF, saisie=unique("+Herpès (HSV)", "Pseudomonas sur lentilles de contact", "Acanthamoeba chez un porteur de lentilles", "Kératite d’exposition par lagophtalmie")))
C(Carte("oeil-z-abces", "083-07", "prises-en-charge", "Abcès de cornée", "multi", 5,
    "Abcès de cornée chez un porteur de lentilles : prise en charge initiale ?",
    ["Grattage cornéen pour culture", "Collyres antibiotiques renforcés", "Retrait des lentilles"],
    ["Prélèvement", "Urgence", "Ophtalmologiste"],
    "Abcès",
    "Abcès de cornée : urgence ophtalmologique, retrait et mise en culture des lentilles et de l’étui, grattage cornéen pour examen microbiologique, puis collyres antibiotiques renforcés fréquents ; pas de corticoïde d’emblée ni d’occlusion.",
    COUF, saisie=multiple("+Grattage cornéen pour culture", "+Collyres antibiotiques renforcés", "+Retrait des lentilles", "Corticoïde en collyre d’emblée", "Occlusion de l’œil sous pansement")))
C(Carte("oeil-z-kdouleur", "083-07", "signes", "Douleur de la kératite", "single", 5,
    "Œil rouge : douleur superficielle vive, photophobie, larmoiement, cercle périkératique ?",
    ["Kératite"],
    ["Cornée", "Blépharospasme", "Fluorescéine"],
    "Atteinte superficielle",
    "La kératite donne une douleur superficielle vive (sensation de corps étranger), photophobie, larmoiement, blépharospasme, cercle périkératique et une baisse d’acuité variable selon la localisation ; la fluorescéine révèle les lésions.",
    COUF, saisie=unique("+Kératite", "Conjonctivite bactérienne", "Glaucome aigu par fermeture de l’angle", "Hémorragie sous-conjonctivale spontanée")))
C(Carte("oeil-z-synech", "083-08", "signes", "Uvéite antérieure", "multi", 5,
    "Uvéite antérieure : signes à la lampe à fente ?",
    ["Effet Tyndall", "Précipités rétrocornéens", "Synéchies irido-cristalliniennes"],
    ["Chambre antérieure", "Inflammation", "Iris"],
    "Biomicroscopie",
    "Uvéite antérieure : œil rouge douloureux, cercle périkératique, baisse d’acuité modérée, myosis ; à la lampe à fente, effet Tyndall, précipités rétrocornéens et synéchies irido-cristalliniennes (pupille irrégulière).",
    COUF, saisie=multiple("+Effet Tyndall", "+Précipités rétrocornéens", "+Synéchies irido-cristalliniennes", "Ulcère dendritique à la fluorescéine", "Papille excavée")))
C(Carte("oeil-z-uvpost", "083-08", "signes", "Uvéite postérieure", "single", 5,
    "Myodésopsies, baisse d’acuité, œil blanc indolore : uvéite de quel type ?",
    ["Uvéite postérieure"],
    ["Vitré", "Fond d’œil", "Rétine"],
    "Localisation",
    "L’uvéite postérieure (vitré, rétine, choroïde) donne des myodésopsies et une baisse d’acuité sur un œil souvent blanc et indolore ; le diagnostic se fait au fond d’œil.",
    COUF, saisie=unique("+Uvéite postérieure", "Uvéite antérieure aiguë", "Kératite superficielle", "Conjonctivite allergique saisonnière")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("oeil-u-hsc1", "083-03", "maladies", "Hémorragie sous-conjonctivale", "single", 5,
    "Hémorragie sous-conjonctivale spontanée isolée : évolution attendue ?",
    ["Résorption en 2 à 3 semaines"],
    ["Bénigne", "Couleur", "Spontanée"],
    "Évolution",
    "L’hémorragie sous-conjonctivale est une nappe rouge bien limitée, indolore, sans baisse d’acuité ; elle se résorbe en 2 à 3 semaines. Rechercher une HTA, vérifier un traitement anticoagulant ; bilan d’hémostase si récidives.",
    COUF, saisie=unique("+Résorption en 2 à 3 semaines", "Cicatrice conjonctivale définitive", "Évolution vers un glaucome aigu", "Baisse d’acuité secondaire durable")))
C(Carte("oeil-u-hsc2", "083-03", "signes", "Hémorragie sous-conjonctivale", "truefalse", 5,
    "Hémorragie sous-conjonctivale : vrai ou faux ?",
    ["Indolore, acuité normale, bilan si récidive"],
    ["Hypertension", "Anticoagulant", "Hémostase"],
    "Diagnostic",
    "Nappe rouge bien limitée, indolore, sans baisse visuelle ; mesurer la PA, vérifier un anticoagulant (INR sous AVK), bilan d’hémostase si récidives.",
    COUF, saisie=vrai_faux("V Elle est indolore | Elle est très douloureuse",
                           "V L’acuité visuelle est normale | L’acuité visuelle est effondrée",
                           "V Les récidives justifient un bilan d’hémostase | Les récidives sont sans intérêt diagnostique")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("oeil-s-sbav1", "083-02", "maladies", "Sclérite", "single", 6,
    "Œil rouge très douloureux, acuité normale, rougeur profonde violacée : conduite ?",
    ["Avis ophtalmologique urgent"],
    ["Sclérite", "Maladie systémique", "Profond"],
    "Conduite",
    "Œil rouge douloureux sans baisse d’acuité : conjonctivite, épisclérite, hémorragie sous-conjonctivale pris en charge par le généraliste, sauf sclérite (douleur intense, rougeur profonde violacée, maladie systémique associée) qui impose un avis ophtalmologique urgent.",
    COUF, saisie=unique("+Avis ophtalmologique urgent", "Collyre antibiotique et revoir à 1 mois", "Lavage au sérum physiologique", "Abstention")))
C(Carte("oeil-s-sbav2", "083-02", "medicaments", "Collyres interdits", "single", 5,
    "Œil rouge en médecine générale : collyre à ne pas prescrire sans avis ophtalmologique ?",
    ["Corticoïde"],
    ["Herpès", "Kératite", "Glaucome"],
    "Prescription",
    "Le généraliste ne prescrit pas de collyre corticoïde ni anesthésiant sans avis ophtalmologique (risque de kératite herpétique aggravée, glaucome, ulcère).",
    ANSM, saisie=unique("+Corticoïde", "Sérum physiologique", "Larmes artificielles", "Antiseptique")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("oeil-j-ex1", "083-01", "signes", "Cercle périkératique", "single", 5,
    "Œil rouge : rougeur prédominant autour de la cornée, nom ?",
    ["Cercle périkératique"],
    ["Limbe", "Gravité", "Uvéite"],
    "Sémiologie",
    "Examen d’un œil rouge : acuité visuelle, douleur (superficielle à type de sable ou profonde), type de rougeur (diffuse prédominant aux culs-de-sac dans la conjonctivite, cercle périkératique dans la kératite, l’uvéite, le glaucome aigu), pupille, test à la fluorescéine, tonus oculaire.",
    COUF, saisie=unique("+Cercle périkératique", "Hémorragie", "Chémosis", "Ptérygion")))
C(Carte("oeil-j-col1", "083-12", "medicaments", "Collyre corticoïde : herpès", "single", 5,
    "Collyre corticoïde : contre-indication majeure ?",
    ["Kératite herpétique épithéliale"],
    ["Dendrite", "Virus", "Fluorescéine"],
    "Contre-indication",
    "Collyres : anesthésiques jamais prescrits (kératite toxique) ; corticoïdes seulement après examen ophtalmologique, contre-indiqués dans la kératite herpétique épithéliale (risque de glaucome et cataracte cortisonés) ; antibiotiques pour les conjonctivites bactériennes.",
    ANSM, saisie=unique("+Kératite herpétique épithéliale", "Conjonctivite allergique", "Uvéite antérieure", "Sclérite antérieure")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("oeil-g-scl1", "083-05", "signes", "Épisclérite : test", "single", 5,
    "Rougeur oculaire en secteur qui blanchit après collyre vasoconstricteur : diagnostic ?",
    ["Épisclérite"],
    ["Superficiel", "Bénin"],
    "Test",
    "Épisclérite : rougeur sectorielle, gêne modérée, vaisseaux superficiels mobiles qui blanchissent sous vasoconstricteur, évolution favorable ; sclérite : douleur intense insomniante, rougeur violacée qui ne blanchit pas, contexte de maladie systémique.",
    COUF, saisie=unique("+Épisclérite", "Sclérite nodulaire", "Glaucome aigu par fermeture", "Uvéite antérieure aiguë")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("oeil-b-conj1", "083-04", "signes", "Conjonctivite : clinique", "multi", 4,
    "Conjonctivite : signes ?",
    ["Rougeur des culs-de-sac, grains de sable, sans BAV, pupille normale"],
    ["Sécrétions", "Bénin"],
    "Sémiologie",
    "Conjonctivite : rougeur diffuse prédominant aux culs-de-sac, sensation de grains de sable, sécrétions, sans baisse d’acuité ni douleur vraie, pupille normale. Mesures d’hygiène (lavage des mains, linge personnel) ; pas de corticoïde sans examen ophtalmologique.",
    COUF, saisie=multiple("+Rougeur prédominant aux culs-de-sac", "+Sensation de grains de sable", "+Pupille normale", "Baisse d’acuité visuelle majeure", "Cercle périkératique")))
C(Carte("oeil-b-conj2", "083-04", "prises-en-charge", "Corticoïdes et œil rouge", "single", 5,
    "Œil rouge : condition avant un collyre corticoïde ?",
    ["Examen ophtalmologique"],
    ["Kératite herpétique", "Lampe à fente"],
    "Prudence",
    "Pas de corticoïde sans examen ophtalmologique (risque d’aggraver une kératite herpétique).",
    ANSM, saisie=unique("+Examen ophtalmologique", "Avis du pharmacien", "Prélèvement conjonctival", "Mesure de la tension artérielle")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("oeil-n-bav1", "083-06", "prises-en-charge", "Œil rouge douloureux avec BAV", "single", 4,
    "Œil rouge douloureux avec BAV : collyre à ne pas prescrire ?",
    ["Corticoïde"],
    ["Herpès", "Avis"],
    "Interdit",
    "Œil rouge douloureux avec BAV : avis ophtalmologique urgent (glaucome aigu par fermeture de l’angle, kératite, uvéite, endophtalmie). Ne pas prescrire de collyre corticoïde ni anesthésique avant l’examen ; retirer les lentilles.",
    COUF, saisie=unique("+Corticoïde", "Larmes artificielles en unidoses", "Sérum physiologique pour lavage", "Antiseptique local sans conservateur")))
C(Carte("oeil-n-bav2", "083-06", "prises-en-charge", "Lentilles et œil rouge", "single", 4,
    "Porteur de lentilles, œil rouge douloureux : premier geste ?",
    ["Retirer les lentilles"],
    ["Kératite", "Amibe"],
    "Geste",
    "Chez le porteur de lentilles, retirer les lentilles et adresser en urgence : risque de kératite bactérienne ou amibienne.",
    COUF, saisie=unique("+Retirer les lentilles", "Garder les lentilles pour protéger la cornée", "Collyre anesthésique répété", "Pansement occlusif sans examen")))
C(Carte("oeil-n-bav3", "083-06", "maladies", "Glaucome aigu", "single", 5,
    "Œil rouge, douleur intense, mydriase aréactive, vomissements : diagnostic ?",
    ["Glaucome aigu"],
    ["Angle", "Tension oculaire"],
    "Diagnostic",
    "Le glaucome aigu par fermeture de l’angle : douleur intense, BAV, mydriase aréactive, œil dur, nausées et vomissements ; urgence.",
    COUF, saisie=unique("+Glaucome aigu", "Conjonctivite", "Hémorragie sous-conjonctivale", "Migraine ophtalmique")))
C(Carte("oeil-n-sec1", "083-11", "prises-en-charge", "Sécheresse oculaire", "single", 4,
    "Sécheresse oculaire : substitut lacrymal préféré ?",
    ["Sans conservateur"],
    ["Toxicité", "Unidose"],
    "Choix",
    "Traitement de la sécheresse : substituts lacrymaux sans conservateur (acide hyaluronique, carbomères), compresses chaudes et massages palpébraux si dysfonction meibomienne, revue des médicaments asséchants, humidification ; bouchons méatiques ou ciclosporine en collyre dans les formes sévères.",
    COUF, saisie=unique("+Sans conservateur", "Collyre corticoïde au long cours", "Collyre vasoconstricteur", "Anesthésique local")))
C(Carte("oeil-n-sec2", "083-11", "prises-en-charge", "Dysfonction meibomienne", "single", 5,
    "Sécheresse par dysfonction meibomienne : mesure locale ?",
    ["Compresses chaudes"],
    ["Paupières", "Massage"],
    "Mesure",
    "Dans la dysfonction meibomienne (blépharite postérieure), compresses chaudes et massages des paupières fluidifient les sécrétions lipidiques.",
    COUF, saisie=unique("+Compresses chaudes", "Glace", "Collyre antibiotique", "Occlusion")))
C(Carte("oeil-n-sec3", "083-11", "prises-en-charge", "Bouchons méatiques", "single", 5,
    "Sécheresse sévère malgré les larmes artificielles : geste ?",
    ["Bouchons méatiques"],
    ["Points lacrymaux", "Rétention"],
    "Geste",
    "Les bouchons méatiques obturent les points lacrymaux pour retenir les larmes dans les formes sévères.",
    ANSM, saisie=unique("+Bouchons méatiques", "Cataracte", "Laser rétinien", "Iridotomie")))

# --- couverture 2026-12 (vague 16) ---

# --- couverture 2026-12 (vague 21) ---
C(Carte("oeil-a-sec1", "083-10", "etiologies", "Sécheresse oculaire", "multiple", 3,
    "Œil sec : facteurs d’aggravation du quotidien ?",
    ["Écrans avec clignement réduit", "Collyres avec conservateurs", "Chirurgie réfractive"],
    ["Fréquence", "Larmes"],
    "Facteurs",
    "La sécheresse oculaire est très fréquente (jusqu’à un tiers des plus de 50 ans). Facteurs aggravants : âge, sexe féminin, ménopause, écrans (clignement réduit), climatisation, lentilles, collyres avec conservateurs, chirurgie réfractive, médicaments anticholinergiques.",
    COUF, saisie=multiple("+Écrans avec clignement réduit", "+Collyres avec conservateurs", "+Chirurgie réfractive", "Air humide", "Larmes artificielles sans conservateur")))
C(Carte("oeil-a-sec2", "083-10", "sante-publique", "Fréquence de la sécheresse", "unique", 3,
    "Sécheresse oculaire après 50 ans : fréquence ?",
    ["Jusqu’à un tiers"],
    ["Âge", "Prévalence"],
    "Épidémiologie",
    "La sécheresse oculaire touche jusqu’à un tiers des plus de 50 ans, plus souvent les femmes.",
    COUF, saisie=unique("+Jusqu’à un tiers", "Moins de 1 %", "Plus de 90 %", "Environ 5 %")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("oeil-c-uve1", "083-08", "signes", "Uvéite antérieure", "multiple", 3,
    "Uvéite antérieure aiguë : signes ?",
    ["Cercle périkératique", "Pupille irrégulière", "Baisse d’acuité modérée"],
    ["Œil rouge", "Inflammation"],
    "Sémiologie",
    "Œil rouge douloureux avec cercle périkératique, baisse d’acuité modérée, photophobie, myosis ou pupille irrégulière (synéchies), Tyndall ; traitement par corticoïdes locaux et mydriatiques ; une uvéite antérieure aiguë unilatérale récidivante est très évocatrice d’une spondyloarthrite liée au HLA-B27.",
    COUF, saisie=multiple("+Cercle périkératique", "+Pupille irrégulière", "+Baisse d’acuité modérée", "Sécrétions purulentes", "Mydriase aréactive")))
C(Carte("oeil-c-uve2", "083-08", "maladies", "Uvéite et HLA-B27", "unique", 3,
    "Uvéite antérieure aiguë unilatérale récidivante : maladie à évoquer ?",
    ["Spondyloarthrite"],
    ["HLA-B27", "Rhumatologie"],
    "Étiologie",
    "Elle est très évocatrice d’une spondyloarthrite liée au HLA-B27, justifiant une prise en charge rhumatologique.",
    COUF, saisie=unique("+Spondyloarthrite", "Sarcoïdose", "Toxoplasmose", "Maladie de Behçet")))
C(Carte("oeil-c-uve3", "083-08", "prises-en-charge", "Traitement de l’uvéite antérieure", "multiple", 3,
    "Uvéite antérieure aiguë : traitement local ?",
    ["Corticoïdes locaux", "Mydriatiques"],
    ["Collyres", "Inflammation"],
    "Traitement",
    "Corticoïdes locaux et collyres mydriatiques (prévention des synéchies), après élimination d’une kératite herpétique ; bilan étiologique et prise en charge rhumatologique si HLA-B27.",
    COUF, saisie=multiple("+Corticoïdes locaux", "+Mydriatiques", "Myotiques", "Bêtabloquants locaux")))
C(Carte("oeil-c-ord1", "083-02", "prises-en-charge", "Œil rouge sans baisse d’acuité", "match", 3,
    "Œil rouge sans baisse d’acuité et conduite : appariez.",
    ["Appariement"],
    ["Rougeur", "Orientation"],
    "Orientation",
    "Conjonctivite et hémorragie sous-conjonctivale : prises en charge par le généraliste. Épisclérite : généraliste. Sclérite (rougeur profonde violacée, très douloureuse, maladie systémique associée) : ophtalmologiste.",
    COUF, saisie=appariement(("Hémorragie sous-conjonctivale", "Surveillance et tension artérielle"), ("Conjonctivite purulente", "Collyre antibiotique"), ("Sclérite", "Avis ophtalmologique"))))
C(Carte("oeil-c-ord2", "083-02", "medicaments", "Corticoïdes et œil rouge", "unique", 3,
    "Œil rouge : risque d’un collyre corticoïde sans examen ?",
    ["Kératite herpétique aggravée"],
    ["Collyre", "Iatrogénie"],
    "Risque",
    "Ne jamais prescrire de collyre corticoïde sans examen à la lampe à fente : risque de kératite herpétique aggravée et d’hypertonie oculaire.",
    ANSM, saisie=unique("+Kératite herpétique aggravée", "Hémorragie sous-conjonctivale", "Myopie", "Cataracte immédiate")))
C(Carte("oeil-c-ord3", "083-02", "signes", "Sclérite", "multiple", 4,
    "Sclérite : arguments ?",
    ["Rougeur profonde violacée", "Douleur intense", "Maladie systémique associée"],
    ["Œil rouge", "Sclère"],
    "Sémiologie",
    "Sclérite : rougeur profonde violacée, douleur intense, souvent associée à une maladie systémique (polyarthrite rhumatoïde, vascularite) ; avis ophtalmologique.",
    COUF, saisie=multiple("+Rougeur profonde violacée", "+Douleur intense", "+Maladie systémique associée", "Sécrétions purulentes", "Prurit")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("oeil-p-ker1", "083-07", "signes", "Kératite herpétique", "unique", 3,
    "Ulcère cornéen ramifié coloré par la fluorescéine : diagnostic ?",
    ["Kératite herpétique"],
    ["Cornée", "Virus"],
    "Diagnostic",
    "L’ulcère dendritique coloré par la fluorescéine est typique de la kératite herpétique ; les corticoïdes locaux sont contre-indiqués ; traitement antiviral.",
    COUF, saisie=unique("+Kératite herpétique", "Kératite à Acanthamoeba", "Kératoconjonctivite sèche", "Abcès bactérien de cornée")))
C(Carte("oeil-p-ker2", "083-07", "prises-en-charge", "Kératite : à ne pas faire", "truefalse", 3,
    "Kératite aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cornée", "Traitement"],
    "Pièges",
    "Kératite : baisse d’acuité variable selon la localisation ; pas de corticoïde d’emblée ni d’occlusion (risque infectieux), traitement anti-infectieux adapté, examen à la lampe à fente avec fluorescéine.",
    ANSM, saisie=vrai_faux("V Pas de corticoïde local d’emblée | Corticoïde local d’emblée", "V Pas d’occlusion | Occlusion recommandée", "V Baisse d’acuité selon la localisation | Acuité préservée quelle que soit la lésion")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("oeil-n2-cli1", "083-01", "signes", "Rougeur conjonctivale", "match", 3,
    "Signe et orientation devant un œil rouge : appariez.",
    ["Appariement"],
    ["Œil", "Examen"],
    "Sémiologie",
    "Rougeur diffuse prédominant aux culs-de-sac : conjonctivite. Douleur superficielle à type de sable avec photophobie chez un porteur de lentilles : kératite. Cercle périkératique avec myosis : uvéite antérieure. Examen à la lampe à fente et fond d’œil chez l’ophtalmologiste.",
    COUF, saisie=appariement(("Rougeur des culs-de-sac", "Conjonctivite"), ("Sensation de sable sous lentilles", "Kératite"), ("Cercle périkératique et myosis", "Uvéite antérieure"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("oeil-s2-col1", "083-12", "medicaments", "Collyres : risques", "match", 3,
    "Associer chaque collyre à son risque principal en usage non encadré.",
    ["Appariement"],
    ["Œil rouge", "Automédication"],
    "Collyres",
    "Collyres anesthésiques : jamais en traitement, ils masquent la douleur et retardent la cicatrisation (kératite). Collyres corticoïdes : contre-indiqués sans diagnostic ophtalmologique (aggravation d’une kératite herpétique) ; au long cours, glaucome cortisonique et cataracte sous-capsulaire postérieure. Collyres antibiotiques : conjonctivite bactérienne.",
    COUF, saisie=appariement(("Anesthésique", "Retard de cicatrisation cornéenne"), ("Corticoïde", "Aggravation d’une kératite herpétique"), ("Corticoïde au long cours", "Cataracte sous-capsulaire"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("oeil-w2-or1", "083-06", "maladies", "Œil rouge douloureux avec BAV", "match", 3,
    "Associer chaque œil rouge douloureux à son argument.",
    ["Appariement"],
    ["Œil rouge", "Acuité"],
    "Urgences",
    "Œil rouge douloureux avec BAV : glaucome aigu (douleur intense, vomissements, mydriase aréactive, œil dur), kératite (risque de kératite bactérienne ou amibienne chez le porteur de lentilles), uvéite antérieure (cercle périkératique, myosis), endophtalmie (après chirurgie). Avis ophtalmologique en urgence.",
    COUF, saisie=appariement(("Glaucome aigu", "Mydriase aréactive"), ("Kératite amibienne", "Lentilles de contact"), ("Uvéite antérieure", "Myosis"), ("Endophtalmie", "Après chirurgie oculaire"))))
C(Carte("oeil-w2-pre1", "083-09", "germes", "Prélèvement conjonctival", "truefalse", 3,
    "Prélèvement conjonctival : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Conjonctivite", "Écouvillon"],
    "Technique",
    "Indications : conjonctivite néonatale, sévère, résistante au traitement, récidivante, suspicion de chlamydia ou d’adénovirus (épidémie). Technique : avant tout collyre, paupière inférieure éversée, écouvillonnage du cul-de-sac inférieur sans toucher les cils ; pour examen direct, culture, PCR.",
    COUF, saisie=vrai_faux("V Paupière inférieure éversée | Paupière supérieure éversée", "V Sans toucher les cils | Écouvillonnage des cils", "V Avant tout collyre | Après 48 h de collyre antibiotique")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("oeil-z2-epi1", "083-02", "prises-en-charge", "Épisclérite et sclérite", "match", 2,
    "Associer chaque œil rouge sans baisse d’acuité à sa conduite.",
    ["Appariement"],
    ["Œil", "Rougeur"],
    "Orientation",
    "Œil rouge sans baisse d’acuité : conjonctivite (adénopathie prétragienne si virale), hémorragie sous-conjonctivale (contrôle de la PA) et épisclérite pris en charge par le généraliste ; sclérite (très douloureuse, rougeur violacée) : avis ophtalmologique. Pas de collyre corticoïde sans avis (kératite herpétique, hypertonie oculaire).",
    COUF, saisie=appariement(("Hémorragie sous-conjonctivale", "Contrôle de la pression artérielle"), ("Sclérite", "Avis ophtalmologique"), ("Conjonctivite virale", "Lavages et hygiène"), ("Épisclérite", "Médecin généraliste"))))
C(Carte("oeil-z2-ker1", "083-07", "prises-en-charge", "Kératite : corticoïdes", "unique", 2,
    "Kératite infectieuse : place des corticoïdes locaux ?",
    ["Contre-indiqués"],
    ["Œil", "Cornée"],
    "Stéroïdes",
    "Kératite : urgence ophtalmologique ; douleur, photophobie, sensation de corps étranger ; examen à la lampe à fente avec fluorescéine ; prélèvement par l’ophtalmologiste si abcès ; traitement anti-infectieux adapté ; les corticoïdes locaux sont contre-indiqués.",
    COUF, saisie=unique("+Contre-indiqués", "Première intention", "Associés de routine aux antibiotiques", "Indiqués si photophobie")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("oeil-c3-lent1", "083-01", "etiologies", "Œil rouge du porteur de lentilles", "unique", 2,
    "Porteur de lentilles, œil rouge douloureux, photophobie : diagnostic à évoquer ?",
    ["Kératite infectieuse"],
    ["Lentilles", "Cornée"],
    "Lentilles",
    "Examen d’un œil rouge : interrogatoire (lentilles, traumatisme), acuité visuelle, douleur, type de rougeur (cercle périkératique), pupille, aspect de la cornée, test à la fluorescéine ; douleur superficielle à type de sable avec photophobie chez un porteur de lentilles : kératite (amibienne, bactérienne) ; urgences : kératite, uvéite, le glaucome aigu ; examen à la lampe à fente et fond d’œil chez l’ophtalmologiste.",
    COUF, saisie=unique("+Kératite infectieuse", "Conjonctivite allergique", "Hémorragie sous-conjonctivale", "Chalazion")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("oeil-d3-scl1", "083-05", "signes", "Sclérite : signes", "multiple", 2,
    "Sclérite : signes évocateurs ?",
    ["Douleur réveillant la nuit", "Rougeur violacée", "Amincissement scléral"],
    ["Œil rouge", "Sclère"],
    "Signes",
    "Épisclérite : rougeur en secteur, peu douloureuse, vaisseaux superficiels mobiles qui blanchissent sous vasoconstricteur ; sclérite : douleur intense réveillant la nuit, rougeur violacée ne blanchissant pas, amincissement scléral, risque de complication (perforation), contexte de maladie systémique (polyarthrite rhumatoïde, vascularite).",
    COUF, saisie=multiple("+Douleur réveillant la nuit", "+Rougeur violacée", "+Amincissement scléral", "Blanchiment sous vasoconstricteur", "Indolore")))

# --- couverture 2026-12 (vague 37) ---

# --- couverture 2026-12 (vague 38) ---
C(Carte("oeil-f3-uv1", "083-08", "complications", "Uvéite antérieure : complications", "multiple", 2,
    "Uvéite antérieure : complications ?",
    ["Synéchies iridocristalliniennes", "Hypertonie oculaire", "Cataracte"],
    ["Œil", "Inflammation"],
    "Complications",
    "Uvéite antérieure : œil rouge douloureux, cercle périkératique, myosis, Tyndall de chambre antérieure, précipités rétrocornéens ; complications : synéchies iridocristalliniennes (pupille irrégulière), hypertonie oculaire et glaucome, cataracte (inflammation et corticoïdes), œdème maculaire ; traitement : corticoïdes locaux et mydriatiques (prévention des synéchies).",
    COUF, saisie=multiple("+Synéchies iridocristalliniennes", "+Hypertonie oculaire", "+Cataracte", "Décollement postérieur du vitré isolé", "Kératocône")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("oeil-g3-ker1", "083-07", "prises-en-charge", "Kératite : lentilles", "multiple", 2,
    "Kératite chez un porteur de lentilles : conduite ?",
    ["Retrait des lentilles", "Avis ophtalmologique urgent", "Culture des lentilles et de l’étui"],
    ["Œil", "Lentilles"],
    "Conduite",
    "Kératite chez un porteur de lentilles : retrait des lentilles, avis ophtalmologique en urgence, grattage cornéen pour examen direct et cultures (bactéries, amibes, champignons), lentilles et étui envoyés en culture, collyres antibiotiques renforcés ; corticoïdes locaux contre-indiqués initialement.",
    COUF, saisie=multiple("+Retrait des lentilles", "+Avis ophtalmologique urgent", "+Culture des lentilles et de l’étui", "Collyre corticoïde d’emblée", "Port des lentilles poursuivi")))
C(Carte("oeil-g3-ex1", "083-01", "signes", "Œil rouge : signes de gravité", "multiple", 2,
    "Œil rouge : signes de gravité imposant un avis urgent ?",
    ["Baisse d’acuité visuelle", "Anomalie pupillaire", "Cercle périkératique"],
    ["Œil", "Gravité"],
    "Gravité",
    "Œil rouge : signes de gravité : baisse d’acuité visuelle, douleur profonde, photophobie, cercle périkératique, anomalie pupillaire (mydriase aréactive : glaucome aigu ; myosis : uvéite), hypertonie, ulcération cornéenne (fluorescéine), traumatisme ou corps étranger, porteur de lentilles.",
    COUF, saisie=multiple("+Baisse d’acuité visuelle", "+Anomalie pupillaire", "+Cercle périkératique", "Sécrétions claires bilatérales", "Hémorragie sous-conjonctivale isolée")))
C(Carte("oeil-g3-hsc1", "083-02", "maladies", "Hémorragie sous-conjonctivale", "truefalse", 2,
    "Hémorragie sous-conjonctivale isolée : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Rougeur"],
    "Hémorragie",
    "Hémorragie sous-conjonctivale spontanée : rougeur en nappe rouge vif, indolore, sans baisse d’acuité ; bénigne, régression en 1 à 3 semaines ; mesurer la pression artérielle, vérifier les anticoagulants (INR) ; récidivante : bilan d’hémostase ; post-traumatique : éliminer une plaie du globe.",
    COUF, saisie=vrai_faux("V Indolore sans baisse d’acuité | Douloureuse avec baisse d’acuité", "V Mesurer la pression artérielle | Mesure clinique inutile", "F Collyre antibiotique indispensable | Pas de collyre antibiotique utile")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("oeil-i3-sech1", "083-11", "prises-en-charge", "Sécheresse oculaire : traitement", "multiple", 2,
    "Yeux secs et dysfonction meibomienne : mesures et dispositifs ?",
    ["Substituts sans conservateur", "Massages palpébraux", "Bouchons méatiques si forme sévère"],
    ["Œil", "Larmes"],
    "Traitement",
    "Traitement de la sécheresse : substituts lacrymaux sans conservateur (acide hyaluronique), revue des médicaments asséchants, massages des paupières et chaleur en cas de dysfonction meibomienne (fluidifient les sécrétions lipidiques) ; formes sévères : bouchons méatiques (obturent les points lacrymaux), ciclosporine, sérum autologue.",
    COUF, saisie=multiple("+Substituts sans conservateur", "+Massages palpébraux", "+Bouchons méatiques si forme sévère", "Collyre corticoïde au long cours", "Antibiotique au long cours")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("oeil-k3-sec1", "083-10", "etiologies", "Sécheresse oculaire", "truefalse", 2,
    "Sécheresse oculaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Larmes"],
    "Fréquence",
    "La sécheresse oculaire est très fréquente : elle touche jusqu’à un tiers des plus de 50 ans ; facteurs aggravants : âge, sexe féminin, ménopause, écrans, climatisation, pollution, lentilles, médicaments (antidépresseurs, antihistaminiques, collyres conservés), dysfonction meibomienne, syndrome de Gougerot-Sjögren.",
    COUF, saisie=vrai_faux("V Jusqu’à un tiers des plus de 50 ans | Moins de 1 % des plus de 50 ans", "V Antidépresseurs aggravants | Antidépresseurs protecteurs", "F Prédominance masculine | Prédominance féminine")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("oeil-l3-uv1", "083-08", "signes", "Uvéite : diagnostic", "multiple", 2,
    "Uvéite : éléments diagnostiques exacts ?",
    ["Lampe à fente pour l’uvéite antérieure", "Fond d’œil pour l’uvéite postérieure", "Uvéite antérieure aiguë unilatérale : HLA-B27"],
    ["Œil", "Inflammation"],
    "Uvéite",
    "Uvéite antérieure : œil rouge douloureux avec cercle périkératique, baisse visuelle modérée, diagnostic à la lampe à fente (Tyndall, précipités) ; l’uvéite antérieure aiguë unilatérale récidivante est très évocatrice d’une spondyloarthrite liée au HLA-B27, justifiant une prise en charge rhumatologique ; uvéite postérieure : diagnostic au fond d’œil ; collyres corticoïdes et mydriatiques prescrits par l’ophtalmologiste après élimination d’une kératite herpétique.",
    COUF, saisie=multiple("+Lampe à fente pour l’uvéite antérieure", "+Fond d’œil pour l’uvéite postérieure", "+Uvéite antérieure aiguë unilatérale : HLA-B27", "Corticoïde avant d’éliminer une kératite herpétique", "Uvéite postérieure vue à la lampe à fente seule")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("oeil-m3-exa1", "083-01", "signes", "Œil rouge : examen", "match", 2,
    "Associer chaque élément d’un œil rouge à son orientation",
    ["Appariement"],
    ["Œil", "Rouge"],
    "Examen",
    "Interrogatoire : douleur, baisse d’acuité, port de lentilles ; douleur superficielle à type de sable avec photophobie chez un porteur de lentilles : kératite (abcès amibien ou bactérien) ; hyperhémie diffuse prédominant aux culs-de-sac dans la conjonctivite ; cercle périkératique : kératite, uvéite, glaucome aigu ; mydriase aréactive avec œil dur douloureux : glaucome aigu par fermeture de l’angle ; examen à la lampe à fente, fluorescéine, fond d’œil chez l’ophtalmologiste.",
    COUF, saisie=appariement(("Porteur de lentilles avec photophobie", "Kératite"), ("Rougeur aux culs-de-sac", "Conjonctivite"), ("Mydriase aréactive douloureuse", "Glaucome aigu"), ("Cercle périkératique avec Tyndall", "Uvéite"))))
C(Carte("oeil-m3-rsb1", "083-02", "prises-en-charge", "Œil rouge sans baisse d’acuité", "truefalse", 2,
    "Œil rouge douloureux sans baisse d’acuité : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil", "Rouge"],
    "Généraliste",
    "Œil rouge sans baisse d’acuité : conjonctivite (adénopathie prétragienne si virale, régression en 1 à 3 semaines), hémorragie sous-conjonctivale (rougeur en nappe rouge vif, éliminer une plaie du globe), épisclérite : prises en charge par le généraliste sauf sclérite ; le généraliste ne prescrit pas de collyre corticoïde ni anesthésiant sans avis ophtalmologique (examen à la lampe à fente).",
    COUF, saisie=vrai_faux("V Conjonctivite virale : adénopathie prétragienne | Conjonctivite virale : adénopathie cervicale postérieure", "V Sclérite : avis ophtalmologique | Sclérite : suivi par le généraliste", "F Collyre anesthésiant prescrit par le généraliste | Collyre anesthésiant non prescrit sans avis")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("oeil-n3-sec1", "083-11", "prises-en-charge", "Sécheresse oculaire : traitements", "match", 2,
    "Associer chaque traitement de sécheresse oculaire à son indication",
    ["Appariement"],
    ["Œil", "Larmes"],
    "Traitements",
    "Sécheresse oculaire : revue des médicaments asséchants, larmes artificielles sans conservateur (acide hyaluronique), gels ; chaleur et massages palpébraux en cas de dysfonction meibomienne (fluidifient les sécrétions lipidiques) ; les bouchons méatiques obturent les points lacrymaux pour retenir les larmes dans les formes sévères ; ciclosporine collyre, sérum autologue dans les formes sévères.",
    COUF, saisie=appariement(("Dysfonction meibomienne", "Chaleur et massages des paupières"), ("Forme sévère, larmes insuffisantes", "Bouchons méatiques"), ("Sécheresse légère", "Larmes artificielles sans conservateur"), ("Antidépresseur anticholinergique", "Revue des médicaments"))))

# --- couverture 2026-12 (vague 47) ---
C(Carte("oeil-o3-uve1", "083-08", "signes", "Uvéite antérieure : diagnostic", "truefalse", 2,
    "Uvéite antérieure aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Œil rouge", "Inflammation"],
    "Uvéite",
    "Uvéite antérieure : œil rouge douloureux avec cercle périkératique, baisse d’acuité modérée, photophobie, myosis, Tyndall de chambre antérieure, précipités rétrocornéens, synéchies ; l’uvéite antérieure aiguë unilatérale récidivante à bascule est très évocatrice d’une spondyloarthrite liée au HLA-B27, justifiant une prise en charge rhumatologique ; complications : œdème maculaire, glaucome, cataracte ; mydriatiques et corticoïdes locaux prescrits par l’ophtalmologiste après élimination d’une kératite herpétique.",
    COUF, saisie=vrai_faux("V Cercle périkératique | Cercle périkératique absent", "V HLA-B27 fréquent | HLA-B27 exceptionnel", "F Mydriase réactive | Myosis réactif")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("oeil-q3-her1", "083-08", "prises-en-charge", "Uvéite antérieure : avant les corticoïdes", "unique", 2,
    "Uvéite antérieure : condition avant de prescrire des corticoïdes locaux ?",
    ["Exclure une kératite herpétique"],
    ["Œil", "Inflammation"],
    "Précaution",
    "Uvéite antérieure aiguë : œil rouge douloureux, cercle périkératique, baisse d’acuité, Tyndall et précipités rétrocornéens à la lampe à fente ; corticoïdes locaux et cycloplégiques prescrits par l’ophtalmologiste après élimination d’une kératite herpétique ; la forme unilatérale récidivante est très évocatrice d’une spondyloarthrite liée au HLA-B27, justifiant une prise en charge rhumatologique ; bilan étiologique orienté.",
    COUF, saisie=unique("+Exclure une kératite herpétique", "Obtenir le typage HLA-B27", "Réaliser une IRM des orbites", "Attendre la sérologie de la syphilis")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("oeil-t3-hsc1", "083-02", "maladies", "Hémorragie sous-conjonctivale : évolution", "unique", 2,
    "Hémorragie sous-conjonctivale isolée : délai de régression ?",
    ["1 à 3 semaines"],
    ["Œil", "Sang"],
    "Délai",
    "Œil rouge douloureux ou non sans baisse d’acuité : conjonctivite, hémorragie sous-conjonctivale (rougeur en nappe rouge vif, régression en 1 à 3 semaines, contrôler la PA), épisclérite, sclérite ; prises en charge par le généraliste sauf sclérite (ophtalmologiste) ; jamais de collyre corticoïde sans examen.",
    COUF, saisie=unique("+1 à 3 semaines", "24 heures", "6 mois", "Plus d’un an, parfois jamais")))
C(Carte("oeil-t3-cds1", "083-01", "signes", "Conjonctivite : rougeur", "unique", 2,
    "Conjonctivite : topographie de la rougeur ?",
    ["Prédominant aux culs-de-sac"],
    ["Œil", "Rougeur"],
    "Topographie",
    "Interrogatoire et examen d’un œil rouge : acuité visuelle, douleur, photophobie, sécrétions ; hyperhémie diffuse prédominant aux culs-de-sac dans la conjonctivite, cercle périkératique dans les atteintes graves (kératite, uvéite, glaucome aigu) ; aspect de la cornée à la fluorescéine ; examen à la lampe à fente et fond d’œil chez l’ophtalmologiste.",
    COUF, saisie=unique("+Prédominant aux culs-de-sac", "Cercle périkératique autour de la cornée", "Nappe rouge vif localisée", "Rougeur sectorielle violacée")))
C(Carte("oeil-t3-hscx1", "083-03", "prises-en-charge", "Hémorragie sous-conjonctivale : bilan", "multiple", 2,
    "Hémorragie sous-conjonctivale spontanée : vérifications simples ?",
    ["Pression artérielle", "INR si sous AVK"],
    ["Œil", "Sang"],
    "Vérifications",
    "Hémorragie sous-conjonctivale : nappe rouge vif, indolore, sans baisse d’acuité, souvent après un effort (toux, vomissements) ; rechercher hypertension artérielle, vérifier un traitement anticoagulant (INR : un surdosage en anticoagulant) ; bilan d’hémostase si récidives ; régression spontanée en 1 à 3 semaines.",
    COUF, saisie=multiple("+Pression artérielle", "+INR si sous AVK", "Angiographie rétinienne", "Scanner orbitaire")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-083-01", "083-03", "prises-en-charge", "Œil rouge", "unique", 4,
    "Hémorragie sous-conjonctivale après traumatisme : que faut-il éliminer ?",
    ["Plaie du globe"],
    ["Corps étranger intraoculaire", "Scanner d’orbite"],
    "Prise en charge",
    "Après un choc ou un éclat, l’hémorragie peut masquer une plaie sclérale ou un corps étranger.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Plaie du globe", "Conjonctivite", "Glaucome chronique", "Cataracte sénile")))
C(Carte("v70-083-02", "083-04", "germes", "Œil rouge", "unique", 4,
    "Conjonctivite contagieuse avec ganglion prétragien : germe habituel ?",
    ["Adénovirus"],
    ["Sécrétions claires", "Épidémie familiale"],
    "Microbiologie",
    "Très contagieuse, elle guérit en 10 à 15 jours ; des infiltrats cornéens peuvent gêner la vision ensuite.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Adénovirus", "Staphylocoque", "Gonocoque", "Candida")))
C(Carte("v70-083-03", "083-04", "germes", "Œil rouge", "unique", 5,
    "Porteur de lentilles, œil rouge douloureux, infiltrat blanc : complication ?",
    ["Kératite bactérienne"],
    ["Pseudomonas", "Grattage à visée microbiologique"],
    "Microbiologie",
    "Lentilles et douleur : kératite bactérienne (pyocyanique) ou amibienne, urgence avec grattage cornéen et collyres renforcés.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Kératite bactérienne", "Conjonctivite virale", "Épisclérite", "Chalazion")))
C(Carte("v70-083-04", "083-05", "signes", "Œil rouge", "unique", 5,
    "Test au collyre néosynéphrine : que devient une épisclérite ?",
    ["Elle blanchit"],
    ["Vaisseaux superficiels", "Contraste avec la sclérite"],
    "Exploration",
    "La phényléphrine efface la rougeur d’une épisclérite, pas celle d’une sclérite, plus profonde.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Elle blanchit", "Elle s’étend", "Elle devient bleue", "Elle reste inchangée")))
C(Carte("v70-083-05", "083-05", "etiologies", "Œil rouge", "unique", 5,
    "Sclérite : maladie générale à rechercher en premier ?",
    ["Polyarthrite"],
    ["Vascularites aussi", "Bilan systémique"],
    "Étiologie",
    "La moitié des sclérites s’associent à une maladie systémique : PR, vascularite à ANCA, polychondrite.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Polyarthrite", "Asthme", "Psoriasis isolé", "Gastrite")))
C(Carte("v70-083-06", "083-09", "biologie", "Œil rouge", "unique", 5,
    "Conjonctivite purulente du nouveau-né à J3 : quel germe urgent rechercher ?",
    ["Gonocoque"],
    ["Risque de perforation cornéenne", "Filière génitale"],
    "Microbiologie",
    "La conjonctivite gonococcique débute vers J2-J5, celle à Chlamydia entre J5 et J14.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Gonocoque", "Adénovirus", "Candida", "Rhinovirus")))
C(Carte("v70-083-07", "083-12", "medicaments", "Collyres", "unique", 5,
    "Collyre corticoïde prolongé : que mesurer régulièrement ?",
    ["Tension oculaire"],
    ["Hypertonie cortisonique", "Glaucome"],
    "Traitement",
    "Un tiers des patients élèvent leur PIO sous corticoïde local prolongé.",
    ("ANSM · Collyres antibiotiques et corticoïdes, bon usage", "https://ansm.sante.fr"), saisie=unique("+Tension oculaire", "Kaliémie", "Acuité auditive", "Pression artérielle")))
C(Carte("v70-083-08", "083-12", "complications", "Collyres", "unique", 5,
    "Usage répété d’un collyre anesthésique : quel dommage ?",
    ["Ulcère de cornée"],
    ["Cicatrisation bloquée", "Perte du clignement"],
    "Complication",
    "Les anesthésiques locaux retardent la cicatrisation et masquent l’aggravation : jamais prescrits.",
    ("ANSM · Collyres antibiotiques et corticoïdes, bon usage", "https://ansm.sante.fr"), saisie=unique("+Ulcère de cornée", "Cataracte", "Glaucome chronique", "DMLA")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-083-09", "083-03", "signes", "Traumatisme oculaire", "unique", 6,
    "Hémorragie sous-conjonctivale sans limite postérieure après un choc : que craindre ?",
    ["Fracture de l’orbite"],
    ["Scanner", "Diplopie possible"],
    "Sémiologie",
    "Le sang vient de l’arrière : fracture de l’orbite ou de la base du crâne.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Fracture de l’orbite", "Conjonctivite", "Hypertension artérielle", "Glaucome aigu")))
C(Carte("v70-083-10", "083-04", "germes", "Conjonctivite", "unique", 5,
    "Conjonctivite chronique cécitante des pays pauvres, cils retournés : quel germe ?",
    ["Chlamydia trachomatis"],
    ["Cils frottant la cornée", "Transmission par mouches et mains"],
    "Microbiologie",
    "Première cause infectieuse de cécité dans le monde ; azithromycine en dose unique.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Chlamydia trachomatis", "Adénovirus", "Staphylococcus aureus", "Onchocerca volvulus")))
C(Carte("v70-083-11", "083-05", "prises-en-charge", "Épisclérite", "unique", 4,
    "Épisclérite simple : quelle est l’évolution habituelle ?",
    ["Guérison spontanée"],
    ["Gêne modérée", "Une à deux semaines"],
    "Prise en charge",
    "Un AINS en collyre suffit ; seules les récidives font chercher une maladie générale.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Guérison spontanée", "Perforation du globe", "Perte de vision", "Passage à l’autre œil")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-083-12", "083-12", "medicaments", "Collyres", "unique", 6,
    "Collyre antibiotique dans la conjonctivite bactérienne : quel usage ?",
    ["Formes sévères seulement"],
    ["Lavages d’abord", "Sécrétions purulentes abondantes"],
    "Antibiothérapie",
    "Le lavage au sérum physiologique suffit le plus souvent.",
    ("ANSM · Collyres antibiotiques et corticoïdes, bon usage", "https://ansm.sante.fr"), saisie=unique("+Formes sévères seulement", "Systématique", "Jamais", "Préventif chez l’entourage")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-083-13", "083-12", "medicaments", "Œil rouge", "unique", 6,
    "Atropine en collyre : dans quelle situation est-elle dangereuse ?",
    ["Angle étroit"],
    ["Mydriase prolongée", "Glaucome aigu"],
    "Traitement",
    "Utile dans l’uvéite contre les synéchies.",
    ("ANSM · Collyres antibiotiques et corticoïdes, bon usage", "https://ansm.sante.fr"), saisie=unique("+Angle étroit", "Uvéite", "Myopie", "Conjonctivite")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-083-14", "083-03", "etiologies", "Hémorragie sous-conjonctivale", "unique", 7,
    "Hémorragie sous-conjonctivale : quel effort peut la déclencher ?",
    ["Toux ou vomissements"],
    ["Manœuvre de Valsalva", "Rupture d’un petit vaisseau"],
    "Étiologie",
    "Régresse spontanément.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Toux ou vomissements", "Port de chapeau", "Marche lente", "Écran")))
C(Carte("v70-083-15", "083-03", "signes", "Hémorragie sous-conjonctivale", "unique", 7,
    "Hémorragie sous-conjonctivale : comment est l’acuité visuelle ?",
    ["Conservée"],
    ["Ni douleur ni sécrétion", "Nappe rouge localisée"],
    "Sémiologie",
    "Une baisse impose un autre diagnostic.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Conservée", "Effondrée", "Limitée à la lumière", "Double")))
C(Carte("v70-083-16", "083-04", "signes", "Conjonctivite", "unique", 7,
    "Paupières collées le matin, sécrétions jaunes : quelle conjonctivite ?",
    ["Bactérienne"],
    ["Purulente", "Souvent l’autre œil ensuite"],
    "Sémiologie",
    "Lavages au sérum physiologique.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Bactérienne", "Allergique", "Virale", "Auto-immune")))
C(Carte("v70-083-17", "083-05", "medicaments", "Sclérite", "unique", 7,
    "Sclérite : quel traitement général en première intention ?",
    ["AINS"],
    ["Collyres insuffisants", "Corticoïdes si forme sévère"],
    "Repère",
    "Hors forme nécrosante.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+AINS", "Antiviraux", "Bêtabloquants", "Anti-VEGF")))
C(Carte("v70-083-18", "083-05", "signes", "Sclérite", "unique", 7,
    "Sclère amincie : quelle couleur prend l’œil ?",
    ["Bleutée"],
    ["Choroïde visible par transparence", "Séquelle de sclérite"],
    "Sémiologie",
    "Risque de perforation.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Bleutée", "Orangée", "Verte", "Rouge vif")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-083-19", "083-06", "signes", "Œil rouge", "unique", 7,
    "Œil rouge et cercle périkératique : quelle structure est touchée ?",
    ["Segment antérieur"],
    ["Kératite, uvéite, glaucome", "Rougeur autour de la cornée"],
    "Anatomie",
    "Culs-de-sac : conjonctivite.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Segment antérieur", "Conjonctive seule", "Rétine", "Paupière")))
C(Carte("v70-083-20", "083-10", "signes", "Sécheresse oculaire", "unique", 7,
    "Test de Schirmer : quelle longueur mouillée est anormale ?",
    ["≤ 5 mm"],
    ["Papier dans le cul-de-sac", "Sans anesthésie"],
    "Seuil",
    "Rupture du film < 10 s.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+≤ 5 mm", "≤ 50 mm", "> 15 mm", "≤ 30 mm")))
C(Carte("v71-083-01", "083-07", "germes", "Kératite des lentilles", "unique", 8,
    "Kératite traînante et très douloureuse chez un porteur de lentilles : quel parasite chercher ?",
    ["Acanthamoeba"],
    ["Lentilles rincées à l’eau du robinet", "Douleur disproportionnée"],
    "Parasite",
    "Cette amibe libre vit dans l’eau. Il faut gratter la cornée et analyser les lentilles, le boîtier et le liquide.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Acanthamoeba", "Toxoplasma gondii", "Toxocara canis", "Onchocerca volvulus")))
C(Carte("v71-083-02", "083-06", "medicaments", "Herpès de la cornée", "unique", 3,
    "Quel collyre aggrave un herpès de la cornée ?",
    ["Corticoïde"],
    ["Ulcère en branche", "Avis spécialisé avant"],
    "Collyre",
    "Il peut aussi déclencher un glaucome ou une cataracte.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Corticoïde", "Larmes artificielles", "Antibiotique", "Antihistaminique")))
C(Carte("v71-083-03", "083-06", "maladies", "Œil court", "unique", 4,
    "Quelle urgence guette l’hypermétrope dont la pupille se dilate ?",
    ["Glaucome aigu"],
    ["Angle fermé", "Œil dur comme une bille"],
    "Urgence",
    "Collyres et médicaments anticholinergiques peuvent la déclencher.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Glaucome aigu", "Uvéite", "Kératite", "Décollement de rétine")))
C(Carte("v71-083-04", "083-07", "maladies", "Une tache blanche sur la cornée", "unique", 1,
    "Infiltrat blanc et hypopion sous lentilles : quel diagnostic ?",
    ["Abcès de cornée"],
    ["Grattage", "Collyres renforcés"],
    "Diagnostic",
    "On arrête les lentilles et on les envoie en culture.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Abcès de cornée", "Conjonctivite allergique géante", "Cataracte", "Épisclérite")))
C(Carte("v71-083-05", "083-07", "germes", "Des lentilles rincées au robinet", "unique", 2,
    "Eau du robinet, piscine et lentilles : quelle amibe menace la cornée ?",
    ["Acanthamoeba"],
    ["Douleur disproportionnée", "Anneau tardif"],
    "Parasite",
    "Le traitement dure plusieurs mois.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Acanthamoeba", "Entamoeba histolytica", "Naegleria", "Giardia")))
C(Carte("v71-083-06", "083-07", "etiologies", "La branche d’arbre", "unique", 1,
    "Ulcération dendritique de la cornée : quel virus ?",
    ["Herpès (HSV)"],
    ["Aciclovir", "Récidives"],
    "Virus",
    "Les récidives peuvent opacifier la cornée.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Herpès (HSV)", "Adénovirus de type 8", "Virus de la varicelle", "Entérovirus")))
C(Carte("v71-083-07", "083-12", "medicaments", "Un flacon à garder au cabinet", "unique", 1,
    "Oxybuprocaïne en gouttes : quelle erreur ne pas commettre ?",
    ["Prescription au patient"],
    ["Cornée insensible", "Examen seulement"],
    "Erreur",
    "Elle retarde la cicatrisation et masque l’aggravation.",
    ("ANSM · Collyres antibiotiques et corticoïdes, bon usage", "https://ansm.sante.fr"), saisie=unique("+Prescription au patient", "Usage pour l’examen", "Instillation avant un retrait de corps étranger", "Conservation au cabinet")))
C(Carte("v71-083-08", "083-12", "complications", "Un ulcère en forme de fougère", "unique", 1,
    "Ulcère dendritique : quelle infection s’aggrave avec un corticoïde local ?",
    ["Kératite herpétique épithéliale"],
    ["Fluorescéine", "Risque de perforation"],
    "Infection",
    "Il favorise la multiplication du virus et la perforation.",
    ("ANSM · Collyres antibiotiques et corticoïdes, bon usage", "https://ansm.sante.fr"), saisie=unique("+Kératite herpétique épithéliale", "Conjonctivite allergique", "Blépharite", "Endophtalmie")))
C(Carte("v71-083-09", "083-12", "prises-en-charge", "Un traitement à surveiller", "unique", 1,
    "Dexaméthasone en gouttes depuis deux mois : quelle surveillance ?",
    ["Tension oculaire"],
    ["Risque de glaucome", "Cataracte aussi"],
    "Surveillance",
    "Une hausse peut survenir en quelques semaines.",
    ("ANSM · Collyres antibiotiques et corticoïdes, bon usage", "https://ansm.sante.fr"), saisie=unique("+Tension oculaire", "Pupille au laser", "Longueur de l’œil", "Couleur de l’iris")))
C(Carte("v71-083-10", "083-12", "complications", "Trop d’anesthésique", "unique", 1,
    "Soudeur qui s’instille un anesthésique pendant une semaine : que montrera la lampe à fente ?",
    ["Ulcère de cornée"],
    ["Cicatrisation bloquée", "Perte de sensibilité"],
    "Lésion",
    "L’épithélium ne se renouvelle plus et le clignement diminue.",
    ("ANSM · Collyres antibiotiques et corticoïdes, bon usage", "https://ansm.sante.fr"), saisie=unique("+Ulcère de cornée", "Cataracte", "Décollement de rétine", "Ptosis")))
C(Carte("v71-083-11", "083-12", "medicaments", "Des gouttes pas pour tous", "unique", 1,
    "Conjonctivite purulente de l’adulte : quand ajouter des gouttes antibiotiques ?",
    ["Formes sévères seulement"],
    ["Lavages suffisants sinon", "Terrain fragile"],
    "Usage",
    "Les lavages au sérum physiologique suffisent en général.",
    ("ANSM · Collyres antibiotiques et corticoïdes, bon usage", "https://ansm.sante.fr"), saisie=unique("+Formes sévères seulement", "Dès le premier clignement gênant", "Après chaque baignade", "En prévention chez l’entourage")))
C(Carte("v71-083-12", "083-12", "complications", "Une pupille à ne pas dilater", "unique", 1,
    "Mydriatique et crise de glaucome : quelle particularité anatomique expose ?",
    ["Angle étroit"],
    ["Hypermétropie", "Chambre antérieure peu profonde"],
    "Particularité",
    "La pupille dilatée bloque l’écoulement de l’humeur aqueuse.",
    ("ANSM · Collyres antibiotiques et corticoïdes, bon usage", "https://ansm.sante.fr"), saisie=unique("+Angle étroit", "Cornée épaisse", "Myopie forte", "Iris clair")))
C(Carte("v71-083-13", "083-02", "prises-en-charge", "Le violet sous la conjonctive", "unique", 2,
    "Douleur insomniante de l’œil, réveil à 4 heures, PR connue : que décider ?",
    ["Avis ophtalmologique urgent"],
    ["Sclérite", "Ne blanchit pas à la néosynéphrine"],
    "Conduite",
    "Une sclérite ne blanchit pas à la néosynéphrine.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Avis ophtalmologique urgent", "Larmes artificielles et retour à domicile", "Antihistaminique", "Verres correcteurs")))
C(Carte("v71-083-14", "083-02", "complications", "Une dendrite qui s’étale", "unique", 2,
    "Collyre à la dexaméthasone sur un œil qui gratte : quelle infection peut flamber ?",
    ["Kératite herpétique aggravée"],
    ["Ulcère en carte de géographie", "Fluorescéine avant"],
    "Risque",
    "L’ulcère s’étend en carte de géographie.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Kératite herpétique aggravée", "Blépharite séborrhéique", "Conjonctivite allergique", "Orgelet")))
C(Carte("v71-083-15", "083-02", "medicaments", "Un flacon à laisser fermé", "unique", 1,
    "Généraliste sans lampe à fente devant une rougeur oculaire : quel collyre refuser ?",
    ["Corticoïde"],
    ["Herpès aggravé", "Glaucome et cataracte à terme"],
    "Collyre",
    "Au long cours, il expose aussi au glaucome et à la cataracte.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Corticoïde", "Larme artificielle", "Sérum physiologique", "Antiseptique")))
C(Carte("v71-083-16", "083-02", "signes", "Un œil spectaculaire mais calme", "unique", 1,
    "Nappe rouge vif du blanc de l’œil après une quinte de toux : quand disparaît-elle ?",
    ["1 à 3 semaines"],
    ["Indolore, vision normale", "Tension artérielle à vérifier"],
    "Délai",
    "On vérifie la tension artérielle et l’INR éventuel.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+1 à 3 semaines", "1 à 3 heures", "4 à 6 mois", "1 à 2 ans")))
C(Carte("v71-083-17", "083-03", "sante-publique", "Le blanc redeviendra blanc", "unique", 1,
    "Tache rouge vif du blanc de l’œil, sans douleur : que prévoir sans traitement ?",
    ["Résorption en 2 à 3 semaines"],
    ["Vision normale", "Contrôle de la tension artérielle"],
    "Évolution",
    "Elle jaunit comme un hématome cutané.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Résorption en 2 à 3 semaines", "Extension à la cornée", "Séquelle pigmentée définitive", "Résorption en 6 mois")))
C(Carte("v71-083-18", "083-03", "complications", "On ne voit pas la fin de la tache", "unique", 3,
    "Coup de poing, sang sous-conjonctival s’étendant vers l’arrière sans bord visible : quelle lésion osseuse ?",
    ["Fracture de l’orbite"],
    ["Limite postérieure invisible", "Scanner du massif facial"],
    "Lésion",
    "Le sang vient alors de l’arrière.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Fracture de l’orbite", "Fracture de la mandibule", "Fracture du rocher", "Luxation du cristallin")))
C(Carte("v71-083-19", "083-03", "etiologies", "Un coup de pression dans les petites veines", "unique", 1,
    "Œil rouge au lendemain d’une coqueluche ou d’une gastro : quels efforts l’expliquent ?",
    ["Toux ou vomissements"],
    ["Manœuvre de Valsalva", "Hypertension artérielle à vérifier"],
    "Effort",
    "La pression veineuse monte brutalement.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Toux ou vomissements", "Lecture ou écran", "Marche ou vélo léger", "Bain ou douche")))
C(Carte("v71-083-20", "083-03", "signes", "Impressionnant, mais il voit bien", "unique", 1,
    "Ecchymose du blanc de l’œil sans traumatisme : comment est la vision ?",
    ["Conservée"],
    ["Cornée claire", "Aucune douleur"],
    "Vision",
    "Une baisse ferait chercher une autre cause.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Conservée", "Floue", "Dédoublée", "Abolie")))
C(Carte("v71-083-21", "083-05", "signes", "Un œil violacé", "unique", 1,
    "Rhumatisme déformant, œil violet qui réveille la nuit : quel diagnostic ?",
    ["Sclérite"],
    ["Pas de blanchiment au vasoconstricteur", "Risque de perforation"],
    "Diagnostic",
    "Un avis ophtalmologique se prend le jour même.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Sclérite", "Conjonctivite", "Épisclérite", "Orgelet")))
C(Carte("v71-083-22", "083-05", "signes", "Une plainte qui oriente", "unique", 1,
    "Rougeur en secteur : quel symptôme fait craindre la forme profonde ?",
    ["Douleur intense"],
    ["Irradie à la tempe", "Réveille la nuit"],
    "Symptôme",
    "L’épisclérite, elle, gêne à peine.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Douleur intense", "Démangeaison", "Larmoiement clair", "Sensation de sable")))
C(Carte("v71-083-23", "083-05", "signes", "Une rougeur sans gravité", "unique", 1,
    "Quartier d’œil rouge, vaisseaux mobiles, vision intacte : quel diagnostic ?",
    ["Épisclérite"],
    ["Gêne modérée", "Blanchit sous phényléphrine"],
    "Diagnostic",
    "Elle récidive souvent, sans menacer la vue.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Épisclérite", "Glaucome aigu", "Uvéite", "Kératite")))
C(Carte("v71-083-24", "083-05", "signes", "Une goutte qui répond", "unique", 2,
    "Phényléphrine sur une rougeur sectorielle bénigne : que devient-elle ?",
    ["Elle blanchit"],
    ["Vaisseaux superficiels", "Lecture à dix minutes"],
    "Réponse",
    "Les vaisseaux profonds de la sclère ne répondent pas.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Elle blanchit", "Elle s’étend", "Elle saigne", "Elle devient bleue")))
C(Carte("v71-083-25", "083-05", "etiologies", "Derrière l’œil, les articulations", "unique", 1,
    "Sclérite sévère : quel rhumatisme chercher avant tout ?",
    ["Polyarthrite"],
    ["Anti-CCP, facteur rhumatoïde", "ANCA aussi"],
    "Maladie",
    "Dans un cas sur deux, une maladie générale est retrouvée.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Polyarthrite", "Goutte", "Arthrose digitale", "Chondrocalcinose")))
C(Carte("v71-083-26", "083-05", "complications", "Il suffit d’attendre", "unique", 2,
    "Rougeur sectorielle peu gênante : que dire au patient de la suite ?",
    ["Guérison spontanée"],
    ["Une à deux semaines", "Larmes artificielles"],
    "Évolution",
    "Un AINS en collyre peut soulager.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Guérison spontanée", "Perforation fréquente", "Cécité en un mois", "Passage à la chronicité")))
C(Carte("v71-083-27", "083-05", "medicaments", "Soulager vite", "unique", 2,
    "Sclérite antérieure non nécrosante : quelle classe par la bouche en premier ?",
    ["AINS"],
    ["Protection gastrique", "Corticoïdes si échec"],
    "Classe",
    "Les formes nécrosantes relèvent d’emblée d’un immunosuppresseur.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+AINS", "Antibiotiques", "Antiviraux", "Antihistaminiques")))
C(Carte("v71-083-28", "083-05", "signes", "On voit au travers", "unique", 2,
    "Sclérites répétées : quelle teinte a la paroi de l’œil devenue fine ?",
    ["Bleutée"],
    ["Choroïde visible", "Fragile aux chocs"],
    "Couleur",
    "Une teinte semblable se voit dans l’ostéogenèse imparfaite.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Bleutée", "Jaune citron", "Vert pomme", "Brun foncé")))
C(Carte("v71-083-29", "083-04", "etiologies", "Des pavés sous la paupière", "unique", 6,
    "Papilles géantes sous la paupière et atopie : quelle origine de conjonctivite ?",
    ["Allergique"],
    ["Enfant", "Printemps"],
    "Origine",
    "La forme printanière touche surtout le garçon.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Allergique", "Bactérienne", "Virale", "Traumatique")))
C(Carte("v71-083-30", "083-09", "germes", "Trois jours après la naissance", "unique", 5,
    "Paupières gonflées et pus abondant à J3 de vie : quel germe menace la cornée ?",
    ["Gonocoque"],
    ["Diplocoque à Gram négatif", "Ceftriaxone"],
    "Germe",
    "Chlamydia donne une forme plus tardive, vers J5 à J14.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Gonocoque", "Pneumocoque", "Staphylocoque blanc", "Adénovirus")))
C(Carte("v71-083-31", "083-04", "signes", "Une gêne plus qu’une douleur", "unique", 4,
    "Conjonctivite : que décrit le patient plutôt qu’une vraie douleur ?",
    ["Sensation de grains de sable"],
    ["Paupières collées", "Vision normale"],
    "Plainte",
    "Une douleur vive fait chercher une autre cause.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Sensation de grains de sable", "Sensation de voile noir", "Sensation d’éclairs", "Sensation d’œil dur")))
C(Carte("v71-083-32", "083-04", "germes", "Des mains et un tonomètre", "unique", 4,
    "Série de kératoconjonctivites en cabinet : quel virus se transmet par les mains ?",
    ["Adénovirus"],
    ["Ganglion prétragien", "Très contagieux"],
    "Virus",
    "Quelques jours d’éviction limitent la diffusion.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Adénovirus", "Virus herpès simplex", "Virus varicelle-zona", "Cytomégalovirus")))
C(Carte("v71-083-33", "083-04", "prises-en-charge", "Avant la goutte", "unique", 5,
    "Œil rouge douloureux à vision trouble : quelle étape avant tout collyre ?",
    ["Examen ophtalmologique"],
    ["Lampe à fente", "Fluorescéine"],
    "Étape",
    "Un corticoïde sur un herpès peut faire perdre l’œil.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Examen ophtalmologique", "Prélèvement bactériologique", "Test allergologique", "Bilan sanguin")))
C(Carte("v71-083-34", "083-04", "germes", "Des cils qui rentrent", "unique", 5,
    "Kératoconjonctivite granuleuse des zones arides : quelle bactérie ?",
    ["Chlamydia trachomatis"],
    ["Azithromycine", "Cils retournés"],
    "Bactérie",
    "C’est une cause infectieuse majeure de cécité évitable.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Chlamydia trachomatis", "Neisseria gonorrhoeae", "Haemophilus influenzae", "Moraxella lacunata")))
C(Carte("v71-083-35", "083-01", "maladies", "Une nuit de trop", "unique", 4,
    "Nuit passée avec ses lentilles, tache blanche cornéenne : quel diagnostic ?",
    ["Kératite infectieuse"],
    ["Prélèvement et boîtier", "Baisse de vision"],
    "Diagnostic",
    "C’est une urgence : la cornée peut se perforer.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Kératite infectieuse", "Conjonctivite allergique", "Uvéite antérieure", "Ptérygion")))
C(Carte("v71-083-36", "083-01", "signes", "Loin de la cornée", "unique", 2,
    "Rougeur prédominant aux culs-de-sac, vision conservée : quel diagnostic ?",
    ["Une conjonctivite"],
    ["Sécrétions", "Pas de douleur vraie"],
    "Diagnostic",
    "Un cercle périkératique oriente vers la kératite ou l’uvéite.",
    ("Collège des ophtalmologistes universitaires de France · Référentiel d’ophtalmologie, item 83", "https://www.sfo-online.fr"), saisie=unique("+Une conjonctivite", "Une kératite", "Une uvéite", "Un glaucome aigu")))
