"""Item 162 · Infections sexuellement transmissibles : gonococcies, chlamydioses, syphilis, HPV, trichomonose."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

PILLY = ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com")
CNS = ("HAS-CNS · Recommandations de prise en charge des IST (2024)", "https://www.has-sante.fr")
HAS_CT = ("HAS · Dépistage des infections à Chlamydia trachomatis (2018)", "https://www.has-sante.fr")
HAS_COL = ("HAS · Dépistage du cancer du col par test HPV (2019)", "https://www.has-sante.fr")
HAS_HPV = ("HAS · Vaccination HPV, rattrapage jusqu’à 26 ans (2025)", "https://www.has-sante.fr")
CEDEF = ("CEDEF · Collège des enseignants de dermatologie, référentiel", "https://www.sfdermato.org")
CNGOF = ("CNGOF-SPILF 2019 · Infections génitales hautes", "https://www.cngof.fr")
SPF = ("Santé publique France · Surveillance des IST", "https://www.santepubliquefrance.fr")

LOT = Lot(items=[162], theme={162: "infectio"}, icone={162: "microbe"}, etiquette={162: "IST"})
C = LOT.cartes.append

C(Carte("ist-causes", "162-01", "germes", "IST selon leur expression clinique", "match", 2,
    "Associe chaque présentation aux agents en cause",
    ["Urétrite : gonocoque, Chlamydia"],
    ["Syndromique", "Co-infections fréquentes"],
    "Syndromes",
    "Urétrite ou cervicite : gonocoque, Chlamydia trachomatis, Mycoplasma genitalium, Trichomonas. Ulcération génitale : syphilis, herpès, lymphogranulomatose vénérienne. Végétations : HPV (condylomes). Infection génitale haute : Chlamydia, gonocoque, anaérobies.",
    PILLY, saisie=appariement(("Écoulement urétral purulent", "Gonocoque"), ("Ulcération unique indolore indurée", "Tréponème pâle"),
                              ("Vésicules douloureuses en bouquet", "Herpès simplex"), ("Végétations en crête de coq", "Papillomavirus 6 et 11"))))
C(Carte("ist-epid", "162-02", "sante-publique", "Épidémiologie des IST", "truefalse", 4,
    "Vrai ou faux sur l’épidémiologie des IST en France",
    ["Chlamydia : IST bactérienne la plus fréquente"],
    ["Jeunes femmes", "Gonocoque et syphilis en hausse"],
    "Fréquence",
    "Chlamydia trachomatis est l’IST bactérienne la plus fréquente, surtout chez les femmes de moins de 25 ans, souvent asymptomatique. Gonococcies et syphilis augmentent, surtout chez les HSH. Facteurs de risque : jeune âge, partenaires multiples, rapports sans préservatif, antécédent d’IST, HSH, travail du sexe, chemsex.",
    SPF, saisie=vrai_faux("V Chlamydia est l’IST bactérienne la plus fréquente | La syphilis est l’IST bactérienne la plus fréquente", "V Les infections à Chlamydia sont souvent asymptomatiques | Les infections à Chlamydia sont habituellement symptomatiques",
                          "F La syphilis a disparu en France | La syphilis est en recrudescence en France", "V Un antécédent d’IST est un facteur de risque | Un antécédent d’IST est un facteur protecteur")))
C(Carte("ist-prev", "162-03", "prises-en-charge", "Prévention des IST", "multi", 1,
    "Mesures de prévention des IST ?",
    ["Préservatif, dépistage, vaccins HPV et VHB, PrEP"],
    ["Plusieurs outils associés", "CeGIDD gratuits"],
    "Prévention combinée",
    "Prévention combinée : préservatif, dépistage régulier (et des partenaires), vaccination HPV, hépatite B et hépatite A (HSH), PrEP et traitement post-exposition pour le VIH, information, CeGIDD gratuits.",
    CNS, saisie=multiple("+Préservatif", "+Vaccination contre l’hépatite B", "+Vaccination HPV", "+PrEP du VIH", "Antibiothérapie préventive mensuelle", "Contraception orale")))
C(Carte("ist-partenaires", "162-04", "prises-en-charge", "Prise en charge des partenaires", "truefalse", 2,
    "Vrai ou faux sur la prise en charge des partenaires",
    ["Informer, dépister et traiter les partenaires"],
    ["Notification", "Préservatif 7 jours"],
    "Partenaires",
    "Les partenaires récents sont informés (par le patient ou avec l’aide des soignants), dépistés et traités ; un traitement épidémiologique est possible pour gonocoque ou Chlamydia. Rapports protégés jusqu’à 7 jours après la fin du traitement des deux partenaires.",
    CNS, saisie=vrai_faux("V Les partenaires sont dépistés et traités | Les partenaires ne sont ni dépistés ni traités", "V Les rapports sont protégés 7 jours après le traitement | Les rapports non protégés sont autorisés dès la prise du traitement",
                          "F Le partenaire est traité s’il est symptomatique | Les partenaires sont traités même asymptomatiques", "V Le soignant peut aider à la notification | Le soignant n’intervient pas dans la notification")))
C(Carte("ist-ulc-causes", "162-05", "etiologies", "Causes d’ulcération génitale", "sort", 2,
    "Range chaque cause d’ulcération génitale : infectieuse ou non ?",
    ["Infectieuses : herpès, syphilis ; non : aphtose, toxidermie"],
    ["Herpès : première cause", "Toujours une sérologie syphilitique"],
    "Ulcération",
    "Infectieuses : herpès (première cause), syphilis, lymphogranulomatose vénérienne, chancre mou, donovanose. Non infectieuses : aphtose (Behçet), traumatisme, érythème pigmenté fixe médicamenteux, maladie de Crohn, carcinome épidermoïde.",
    CEDEF, saisie=tri("Infectieuse", "Non infectieuse", a=["Herpès génital", "Syphilis primaire", "Lymphogranulomatose vénérienne"],
                      b=["Aphtose bipolaire", "Érythème pigmenté fixe", "Carcinome épidermoïde"])))
C(Carte("ist-herpes", "162-06", "signes", "Herpès génital", "multi", 1,
    "Aspect d’un herpès génital ?",
    ["Vésicules en bouquet puis érosions douloureuses"],
    ["HSV-2 ou HSV-1", "Récurrences"],
    "Groupées",
    "Herpès génital : vésicules groupées en bouquet sur fond érythémateux, rapidement remplacées par des érosions polycycliques douloureuses ; primo-infection souvent bruyante (fièvre, adénopathies, dysurie), récurrences plus discrètes précédées de prodromes. Diagnostic par PCR.",
    CEDEF, saisie=multiple("+Vésicules en bouquet", "+Érosions polycycliques", "+Douleur", "Ulcération unique indolore indurée", "Végétation papillomateuse")))
C(Carte("ist-chancre", "162-07", "signes", "Chancre syphilitique", "multi", 1,
    "Caractéristiques du chancre syphilitique ?",
    ["Unique, indolore, propre, induré, adénopathie"],
    ["Environ 3 semaines après le contact", "Contagieux"],
    "Palpation",
    "Chancre de la syphilis primaire : ulcération le plus souvent unique, indolore, à fond propre, à base indurée, avec adénopathie satellite indolore ; apparaît environ 3 semaines après le contact et guérit spontanément en quelques semaines.",
    CEDEF, saisie=multiple("+Indolore", "+Base indurée", "+Fond propre", "+Adénopathie satellite", "Vésicules préalables", "Douleur intense")))
C(Carte("ist-uretrite", "162-08", "signes", "Urétrite masculine", "sort", 2,
    "Range chaque signe : plutôt gonocoque ou plutôt Chlamydia ?",
    ["Gonocoque : écoulement purulent, incubation courte"],
    ["Co-infections", "Traiter les deux"],
    "Écoulement",
    "Urétrite : brûlures mictionnelles, écoulement méatal, prurit canalaire. Gonocoque : incubation de 2 à 7 jours, écoulement purulent abondant, dysurie franche. Chlamydia ou M. genitalium : incubation plus longue, écoulement discret ou absent, souvent asymptomatique. Les co-infections imposent de traiter les deux.",
    PILLY, saisie=tri("Plutôt gonocoque", "Plutôt Chlamydia", a=["Écoulement purulent abondant", "Incubation de 3 jours"],
                      b=["Écoulement clair discret", "Forme asymptomatique", "Incubation de 2 semaines"])))
C(Carte("ist-uretrite-causes", "162-09", "germes", "Causes des urétrites", "multi", 3,
    "Agents responsables d’urétrites chez l’homme ?",
    ["Gonocoque, Chlamydia, Mycoplasma genitalium, Trichomonas"],
    ["Recherche par TAAN", "Échec du traitement"],
    "Agents",
    "Causes : Neisseria gonorrhoeae, Chlamydia trachomatis, Mycoplasma genitalium, Trichomonas vaginalis ; plus rarement herpès, adénovirus.",
    PILLY, saisie=multiple("+Neisseria gonorrhoeae", "+Chlamydia trachomatis", "+Mycoplasma genitalium", "Streptocoque A", "Candida albicans", "Escherichia coli")))
C(Carte("ist-basse", "162-10", "signes", "Infection génitale basse de la femme", "multi", 2,
    "Signes d’une cervicite chez la femme ?",
    ["Leucorrhées, métrorragies post-coïtales, col inflammatoire"],
    ["Paucisymptomatique", "Dépistage"],
    "Cervicite",
    "Cervicite : souvent asymptomatique ; sinon leucorrhées anormales, métrorragies (post-coïtales), dyspareunie, brûlures mictionnelles ; col inflammatoire saignant au contact.",
    PILLY, saisie=multiple("+Métrorragies post-coïtales", "+Leucorrhées anormales", "+Col saignant au contact", "+Forme asymptomatique fréquente", "Fièvre élevée constante", "Paralysie faciale")))
C(Carte("ist-haute", "162-11", "signes", "Infection génitale haute", "multi", 2,
    "Signes d’une infection génitale haute (salpingite) ?",
    ["Douleur pelvienne, douleur à la mobilisation utérine, fièvre inconstante"],
    ["Toucher vaginal", "Écoulement vaginal"],
    "Salpingite",
    "Infection génitale haute : douleurs pelviennes, fièvre inconstante, leucorrhées, métrorragies, douleur à la mobilisation utérine et douleur annexielle au toucher vaginal ; parfois périhépatite (Fitz-Hugh-Curtis).",
    CNGOF, saisie=multiple("+Douleur à la mobilisation utérine", "+Douleur annexielle", "+Leucorrhées", "+Fièvre inconstante", "Ictère cutanéo-muqueux", "Hématurie macroscopique")))
C(Carte("ist-basse-causes", "162-12", "germes", "Causes d’infection génitale basse", "match", 2,
    "Associe chaque leucorrhée à sa cause",
    ["Spumeuses verdâtres : Trichomonas"],
    ["Vaginite ou cervicite", "IST ou non"],
    "Leucorrhées",
    "Cervicite : Chlamydia, gonocoque, M. genitalium. Vaginite : Trichomonas (leucorrhées verdâtres spumeuses malodorantes, prurit). Non IST : candidose (leucorrhées blanches caillebottées, prurit), vaginose bactérienne (leucorrhées grisâtres à odeur de poisson).",
    PILLY, saisie=appariement(("Leucorrhées verdâtres spumeuses", "Trichomonas vaginalis"), ("Leucorrhées blanches caillebottées", "Candida albicans"),
                              ("Odeur de poisson, leucorrhées grises", "Vaginose bactérienne"), ("Col inflammatoire, métrorragies", "Chlamydia trachomatis"))))
C(Carte("ist-haute-causes", "162-13", "germes", "Causes d’infection génitale haute", "multi", 3,
    "Germes responsables d’infections génitales hautes ?",
    ["Chlamydia, gonocoque, M. genitalium, anaérobies"],
    ["Plusieurs germes", "Après geste endo-utérin"],
    "Polymicrobien",
    "Infection génitale haute : Chlamydia trachomatis, gonocoque, Mycoplasma genitalium, germes de la flore vaginale et anaérobies ; favorisée par un geste endo-utérin (pose de DIU, IVG, hystéroscopie).",
    CNGOF, saisie=multiple("+Chlamydia trachomatis", "+Neisseria gonorrhoeae", "+Anaérobies", "+Mycoplasma genitalium", "Treponema pallidum", "Candida albicans")))
C(Carte("ist-extra", "162-14", "complications", "Manifestations extragénitales des IST", "match", 3,
    "Associe chaque manifestation extragénitale à l’agent",
    ["Arthrite et pustules : gonococcémie"],
    ["Sites pharyngé et anal", "Réactionnel"],
    "Extragénital",
    "Gonocoque : pharyngite, anorectite, gonococcémie (arthrite septique, ténosynovite, pustules acrales), conjonctivite néonatale. Chlamydia : arthrite réactionnelle, périhépatite, conjonctivite. LGV : anorectite. Syphilis : manifestations multisystémiques.",
    PILLY, saisie=appariement(("Arthrite et pustules acrales", "Gonococcémie"), ("Arthrite réactionnelle et conjonctivite", "Chlamydia trachomatis"),
                              ("Anorectite sévère chez un HSH", "Lymphogranulomatose vénérienne"), ("Périhépatite", "Syndrome de Fitz-Hugh-Curtis"))))
C(Carte("ist-exam", "162-15", "biologie", "Examens devant une urétrite", "multi", 2,
    "Examens devant une urétrite masculine ?",
    ["TAAN gonocoque et Chlamydia, culture, sérologies"],
    ["Premier jet d’urine", "Résistances"],
    "Prélèvements",
    "TAAN (PCR) gonocoque et Chlamydia sur le premier jet d’urine (homme) ou auto-prélèvement vaginal (femme), prélèvement urétral avec culture et antibiogramme du gonocoque avant traitement, M. genitalium si persistance, et sérologies VIH, syphilis, VHB, VHC. Ulcération : PCR HSV et tréponème, sérologie syphilitique.",
    CNS, saisie=multiple("+PCR gonocoque et Chlamydia sur le premier jet", "+Culture avec antibiogramme du gonocoque", "+Sérologie VIH", "+Sérologie syphilitique", "ECBU", "Échographie rénale")))
C(Carte("ist-mesures", "162-16", "prises-en-charge", "Mesures générales devant une IST", "multi", 2,
    "Mesures générales devant toute IST diagnostiquée ?",
    ["Dépister les autres IST, traiter les partenaires, prévention"],
    ["Une IST en cache une autre", "Prévention associée"],
    "Global",
    "Devant toute IST : dépister les autres (VIH, syphilis, VHB, VHC, gonocoque, Chlamydia), traiter vite (si possible sur place), notifier et traiter les partenaires, rapports protégés, vacciner (VHB, HPV, VHA si HSH), proposer la PrEP si indiquée, contrôler l’efficacité si besoin.",
    CNS, saisie=multiple("+Dépister le VIH", "+Traiter les partenaires", "+Proposer la vaccination contre l’hépatite B", "+Rapports protégés", "Attendre les résultats avant le traitement symptomatique", "Ne rien dire au partenaire")))
C(Carte("ist-haute-exam", "162-17", "imagerie", "Explorations d’une infection génitale haute", "multi", 3,
    "Examens devant une suspicion d’infection génitale haute ?",
    ["hCG, échographie pelvienne, PCR, NFS et CRP"],
    ["Éliminer une GEU", "Abcès tubo-ovarien"],
    "Bilan",
    "Bilan : hCG (éliminer une GEU), échographie pelvienne endovaginale (abcès tubo-ovarien, pyosalpinx), PCR Chlamydia, gonocoque, M. genitalium sur prélèvement vaginal, NFS, CRP. Cœlioscopie seulement en cas de doute diagnostique ou d’échec.",
    CNGOF, saisie=multiple("+Dosage de hCG", "+Échographie pelvienne", "+PCR Chlamydia et gonocoque", "+CRP", "Cœlioscopie systématique", "Scanner cérébral")))
C(Carte("ist-proba", "162-18", "medicaments", "Traitement probabiliste d’une urétrite", "multi", 2,
    "Traitement probabiliste d’une urétrite ou cervicite non compliquée ?",
    ["Ceftriaxone dose unique et doxycycline 7 jours"],
    ["Couvrir gonocoque et Chlamydia", "Après les prélèvements"],
    "Double",
    "Après prélèvements : ceftriaxone 1 g IM ou IV dose unique (gonocoque) et doxycycline 100 mg deux fois par jour pendant 7 jours (Chlamydia). L’azithromycine n’est plus le choix habituel pour Chlamydia (résistance de M. genitalium).",
    CNS, saisie=multiple("+Ceftriaxone en dose unique", "+Doxycycline 7 jours", "Ciprofloxacine en dose unique", "Amoxicilline 7 jours")))
C(Carte("ist-col", "162-19", "prises-en-charge", "Dépistage du cancer du col", "match", 2,
    "Associe chaque âge au test de dépistage du col",
    ["30 à 65 ans : test HPV tous les 5 ans"],
    ["HAS 2019", "Programme organisé"],
    "Selon l’âge",
    "25 à 29 ans : cytologie (deux examens à 1 an d’intervalle puis tous les 3 ans). 30 à 65 ans : test HPV à haut risque tous les 5 ans ; l’auto-prélèvement vaginal est possible pour les non-participantes. Ancienne règle : frottis tous les 3 ans de 25 à 65 ans.",
    HAS_COL, saisie=appariement(("25 à 29 ans", "Cytologie tous les 3 ans"), ("30 à 65 ans", "Test HPV tous les 5 ans"), ("Après 65 ans, dépistage antérieur normal", "Arrêt du dépistage"))))
C(Carte("ist-doc", "162-20", "medicaments", "Antibiotique après documentation", "match", 3,
    "Associe chaque IST documentée à son traitement",
    ["Trichomonas : métronidazole"],
    ["Antibiogramme du gonocoque", "Macrolides si sensible"],
    "Ciblé",
    "Gonocoque : ceftriaxone 1 g dose unique. Chlamydia : doxycycline 7 jours (azithromycine si grossesse ou observance douteuse). M. genitalium : azithromycine 5 jours si souche sensible, moxifloxacine sinon. Trichomonas : métronidazole ou secnidazole.",
    CNS, saisie=appariement(("Gonocoque", "Ceftriaxone"), ("Chlamydia trachomatis", "Doxycycline"), ("Mycoplasma genitalium résistant aux macrolides", "Moxifloxacine"), ("Trichomonas vaginalis", "Métronidazole"))))
C(Carte("ist-haute-ttt", "162-21", "medicaments", "Traitement d’une infection génitale haute", "multi", 3,
    "Traitement d’une infection génitale haute non compliquée ?",
    ["Ceftriaxone, doxycycline et métronidazole"],
    ["Ambulatoire", "Collection"],
    "Trithérapie",
    "IGH non compliquée : ceftriaxone 1 g dose unique, puis doxycycline et métronidazole pendant 10 jours (CNGOF-SPILF) ; hospitalisation et drainage en cas d’abcès tubo-ovarien ou de pelvipéritonite ; retrait du DIU non systématique ; traitement des partenaires.",
    CNGOF, saisie=multiple("+Ceftriaxone", "+Doxycycline", "+Métronidazole", "+Drainage en cas d’abcès", "Retrait systématique du DIU", "Fluconazole seul")))
C(Carte("ist-prev2", "162-22", "prises-en-charge", "Vaccination HPV", "truefalse", 2,
    "Vrai ou faux sur la vaccination HPV en France",
    ["Garçons et filles dès 11 ans"],
    ["Rattrapage jusqu’à 26 ans", "Vaccin nonavalent"],
    "Vaccin",
    "Vaccination HPV recommandée pour filles et garçons de 11 à 14 ans (2 doses), rattrapage jusqu’à 26 ans révolus pour tous depuis 2025 (3 doses après 15 ans) ; ancienne règle : rattrapage jusqu’à 19 ans, 26 ans seulement chez les HSH. Le dépistage du col reste nécessaire chez les vaccinées.",
    HAS_HPV, saisie=vrai_faux("V Les garçons sont vaccinés | Les filles sont vaccinées, pas les garçons", "V Le rattrapage va jusqu’à 26 ans pour tous | Le rattrapage s’arrête à 15 ans", "F La vaccination dispense du dépistage du col | La vaccination ne dispense pas du dépistage du col",
                              "V Deux doses suffisent avant 15 ans | Trois doses sont nécessaires avant 15 ans")))
C(Carte("ist-syph-prec", "162-23", "maladies", "Syphilis précoce", "match", 2,
    "Associe chaque stade de syphilis précoce à sa manifestation",
    ["Primaire : chancre"],
    ["Moins d’un an d’évolution", "Contagieuse"],
    "Précoce",
    "Syphilis précoce (moins d’1 an) : primaire (chancre), secondaire (roséole, syphilides papuleuses palmoplantaires, plaques muqueuses, alopécie, adénopathies, signes généraux), latente précoce (sérologie positive sans signe).",
    CEDEF, saisie=appariement(("Primaire", "Chancre induré"), ("Secondaire", "Syphilides palmoplantaires"), ("Latente précoce", "Sérologie positive isolée"))))
C(Carte("ist-syph-tard", "162-24", "maladies", "Syphilis tardive", "multi", 4,
    "Manifestations de la syphilis tardive ?",
    ["Gommes, aortite, neurosyphilis tardive"],
    ["Plus d’un an", "Années après le chancre"],
    "Tertiaire",
    "Syphilis tardive (plus d’1 an) : latente tardive, ou tertiaire avec gommes, aortite (anévrysme de l’aorte ascendante, insuffisance aortique), neurosyphilis tardive (tabès, paralysie générale).",
    CEDEF, saisie=multiple("+Gomme syphilitique", "+Aortite", "+Tabès", "Chancre", "Roséole")))
C(Carte("ist-syph-neuro", "162-25", "complications", "Atteintes neurologiques de la syphilis secondaire", "multi", 3,
    "Atteintes neurologiques ou sensorielles possibles au stade secondaire ?",
    ["Méningite, uvéite, atteinte auditive, paralysie faciale"],
    ["Ponction lombaire", "Pénicilline G IV"],
    "Neuro précoce",
    "La neurosyphilis précoce associe méningite, atteintes oculaires (uvéite, rétinite, névrite optique), auditives (surdité, acouphènes), paires crâniennes (paralysie faciale). Elle impose un examen ophtalmologique, une ponction lombaire et un traitement par pénicilline G IV pendant 14 jours.",
    PILLY, saisie=multiple("+Uvéite", "+Surdité brutale", "+Méningite", "+Paralysie faciale", "Tabès", "Cataracte")))
C(Carte("ist-syph-photo", "162-26", "signes", "Éruption de syphilis secondaire", "multi", 3,
    "Lésions cutanées de la syphilis secondaire ?",
    ["Roséole, syphilides papuleuses cuivrées palmoplantaires"],
    ["Lésions très contagieuses", "Non prurigineuses"],
    "Secondaire",
    "Roséole (macules rosées du tronc, discrètes), puis syphilides papuleuses cuivrées, notamment palmoplantaires avec collerette desquamative, plaques muqueuses, alopécie en clairières ; lésions non prurigineuses et contagieuses.",
    CEDEF, saisie=multiple("+Roséole du tronc", "+Papules palmoplantaires cuivrées", "+Collerette desquamative", "+Alopécie en clairières", "Vésicules en bouquet", "Comédons")))
C(Carte("ist-syph-sero", "162-27", "biologie", "Sérologie de la syphilis", "truefalse", 2,
    "Vrai ou faux sur la sérologie de la syphilis",
    ["Test tréponémique puis VDRL quantitatif"],
    ["VDRL : activité et suivi", "Cicatrice sérologique"],
    "Deux tests",
    "Dépistage par un test tréponémique (EIA) ; s’il est positif, test non tréponémique quantitatif (VDRL ou RPR), reflet de l’activité, qui sert au suivi (baisse d’au moins 4 fois à 6 mois si traitement efficace). Le test tréponémique reste positif à vie.",
    PILLY, saisie=vrai_faux("V Le test tréponémique reste positif après guérison | Le test tréponémique se négative après guérison", "V Le VDRL quantitatif sert au suivi | Le test tréponémique quantitatif sert au suivi", "F Le VDRL est spécifique du tréponème | Le VDRL n’est pas spécifique du tréponème",
                            "V Une baisse de 4 fois du VDRL signe l’efficacité | Une baisse de 4 fois du VDRL signe l’échec")))
C(Carte("ist-syph-ttt", "162-28", "medicaments", "Traitement de la syphilis précoce", "multi", 1,
    "Traitement d’une syphilis primaire ?",
    ["Benzathine-pénicilline G 2,4 MUI IM dose unique"],
    ["Allergie : doxycycline 14 jours", "Réaction d’Herxheimer"],
    "Dose unique retard",
    "Syphilis précoce (primaire, secondaire, latente précoce) : benzathine-pénicilline G 2,4 MUI en une injection IM. Allergie : doxycycline 14 jours (désensibilisation chez la femme enceinte). Prévenir la réaction de Jarisch-Herxheimer (fièvre transitoire).",
    PILLY, saisie=multiple("+Benzathine-pénicilline G", "+Une injection intramusculaire", "+2,4 MUI", "Amoxicilline orale 7 jours", "Ceftriaxone dose unique"),
    precisions=[P("Réaction fébrile possible après la première injection ?", ["Jarisch-Herxheimer", "Réaction de Jarisch-Herxheimer", "Herxheimer"])]))
C(Carte("ist-syph-ttt2", "162-29", "medicaments", "Traitement selon le stade de syphilis", "match", 4,
    "Associe chaque forme de syphilis à son traitement",
    ["Neurosyphilis : pénicilline G IV 14 jours"],
    ["Durée selon le stade", "Suivi par VDRL"],
    "Stade",
    "Précoce (dont secondaire sans atteinte neurologique) : benzathine-pénicilline 2,4 MUI une fois. Tardive : 3 injections à une semaine d’intervalle. Neurosyphilis ou atteinte oculaire : pénicilline G IV 14 jours.",
    PILLY, saisie=appariement(("Syphilis secondaire cutanée", "Une injection de benzathine-pénicilline"), ("Syphilis latente tardive", "Trois injections hebdomadaires"),
                              ("Uvéite syphilitique", "Pénicilline G IV 14 jours"))))
C(Carte("ist-hpv", "162-30", "maladies", "Manifestations liées aux HPV", "match", 2,
    "Associe chaque type d’HPV à sa manifestation",
    ["HPV 6 et 11 : condylomes"],
    ["Bas ou haut risque", "Cancers"],
    "Types",
    "HPV à bas risque (6, 11) : condylomes acuminés. HPV à haut risque (16, 18…) : lésions intraépithéliales et cancers du col, de l’anus, de la vulve, du pénis et de l’oropharynx.",
    CEDEF, saisie=appariement(("HPV 6 et 11", "Condylomes acuminés"), ("HPV 16 et 18", "Cancer du col"), ("HPV 16, chez un non-fumeur", "Cancer de l’oropharynx"))))
C(Carte("ist-hpv-ttt", "162-31", "medicaments", "Traitement des lésions HPV", "multi", 3,
    "Traitements des condylomes génitaux ?",
    ["Cryothérapie, imiquimod, podophyllotoxine, laser"],
    ["Récidives fréquentes", "Examen des partenaires"],
    "Destruction",
    "Condylomes : destruction (cryothérapie, électrocoagulation, laser) ou traitements locaux (imiquimod, podophyllotoxine) ; récidives fréquentes. Lésions intraépithéliales du col : surveillance ou exérèse (conisation) selon le grade.",
    CEDEF, saisie=multiple("+Cryothérapie", "+Imiquimod", "+Podophyllotoxine", "+Laser", "Antibiothérapie par doxycycline", "Aciclovir oral")))
C(Carte("ist-parasit", "162-32", "germes", "IST parasitaires", "multi", 3,
    "Agents parasitaires transmis sexuellement ?",
    ["Trichomonas, poux du pubis, gale"],
    ["Ectoparasites", "Protozoaire"],
    "Parasites",
    "IST parasitaires : Trichomonas vaginalis (protozoaire), Pthirus pubis (phtiriase), Sarcoptes scabiei (gale).",
    PILLY, saisie=multiple("+Trichomonas vaginalis", "+Pthirus pubis", "+Sarcoptes scabiei", "Candida albicans", "Toxoplasma gondii")))
C(Carte("ist-diag-agents", "162-33", "biologie", "Diagnostic de Trichomonas, Chlamydia et gonocoque", "match", 3,
    "Associe chaque agent à son examen diagnostique",
    ["Chlamydia : TAAN"],
    ["PCR multiplex", "Culture du gonocoque"],
    "Examens",
    "Chlamydia : TAAN (PCR) sur premier jet d’urine ou auto-prélèvement vaginal. Gonocoque : TAAN et culture avec antibiogramme. Trichomonas : examen direct à l’état frais (parasite mobile) ou TAAN.",
    CNS, saisie=appariement(("Chlamydia trachomatis", "TAAN sur premier jet d’urine"), ("Résistance du gonocoque", "Culture avec antibiogramme"), ("Trichomonas vaginalis", "Examen direct à l’état frais"))))
C(Carte("ist-ttt-agents", "162-34", "medicaments", "Traitement de la trichomonose", "single", 3,
    "Traitement d’une trichomonose vaginale ?",
    ["Métronidazole"],
    ["Traiter le partenaire", "Pas d’alcool"],
    "Nitro-imidazolé",
    "Trichomonose : métronidazole (2 g dose unique ou 500 mg deux fois par jour pendant 7 jours) ou secnidazole, avec traitement du partenaire et éviction de l’alcool (effet antabuse).",
    CNS, saisie=unique("+Métronidazole", "Fluconazole", "Doxycycline", "Ceftriaxone")))
C(Carte("ist-sequelles", "162-35", "complications", "Séquelles des infections génitales hautes", "multi", 1,
    "Conséquences à long terme des infections génitales hautes ?",
    ["Infertilité tubaire, GEU, douleurs pelviennes chroniques"],
    ["Prévention par dépistage de Chlamydia", "Récidives"],
    "Séquelles",
    "Séquelles : infertilité tubaire, grossesse extra-utérine, douleurs pelviennes chroniques, récidives. Le dépistage de Chlamydia chez la femme jeune les prévient.",
    CNGOF, saisie=multiple("+Infertilité tubaire", "+Grossesse extra-utérine", "+Douleurs pelviennes chroniques", "Ménopause précoce", "Cancer de l’ovaire")))
C(Carte("ist-age", "162-36", "prises-en-charge", "IST selon l’âge", "truefalse", 3,
    "Vrai ou faux sur les particularités des IST selon l’âge",
    ["IST chez l’enfant : évoquer des violences sexuelles"],
    ["Dépistage Chlamydia des femmes de 15 à 25 ans", "Transmission materno-fœtale"],
    "Âge",
    "Enfant : une IST évoque des violences sexuelles (signalement) en dehors d’une transmission périnatale. Adolescents et jeunes adultes : dépistage systématique de Chlamydia chez les femmes de 15 à 25 ans sexuellement actives, CeGIDD gratuits et confidentiels. Grossesse : sérologie syphilitique obligatoire, risque de syphilis congénitale, d’herpès néonatal et de conjonctivite néonatale.",
    HAS_CT, saisie=vrai_faux("V Une gonococcie chez un enfant de 8 ans impose de rechercher des violences sexuelles | Une gonococcie chez un enfant de 8 ans est banale", "V Le dépistage de Chlamydia vise les femmes de 15 à 25 ans | Le dépistage de Chlamydia vise les femmes après 40 ans",
                             "F Une mineure doit avoir l’accord parental pour un dépistage | Une mineure peut se faire dépister sans accord parental", "V La sérologie syphilitique est obligatoire pendant la grossesse | La sérologie syphilitique est facultative pendant la grossesse")))
C(Carte("ist-condylome", "162-37", "signes", "Condylomes acuminés", "multi", 1,
    "Aspect des condylomes acuminés ?",
    ["Végétations papillomateuses en crête de coq"],
    ["HPV 6 et 11", "Gêne surtout esthétique"],
    "Lésion bénigne",
    "Condylomes acuminés : végétations exophytiques, papillomateuses, en crête de coq ou en chou-fleur, rosées ou grisâtres, indolores, génitales ou anales.",
    CEDEF, saisie=multiple("+Végétations exophytiques", "+Aspect en crête de coq", "+Indolores", "Ulcération unique indurée", "Vésicules en bouquet")))

LOT.combos += [
    ("Urétrites et cervicites", ["ist-uretrite", "ist-basse", "ist-exam", "ist-proba", "ist-doc"]),
    ("Syphilis", ["ist-chancre", "ist-syph-prec", "ist-syph-sero", "ist-syph-ttt", "ist-syph-neuro"]),
    ("HPV", ["ist-hpv", "ist-condylome", "ist-col", "ist-prev2"]),
]

# --- variantes 2026-12 ---
C(Carte("ist-w-prev1", "162-03", "prises-en-charge", "Prévention des IST", "single", 6,
    "Prévention des IST : moyen le plus efficace lors des rapports ?",
    ["Préservatif"],
    ["Barrière", "Masculin ou interne", "Chaque rapport"],
    "Moyen mécanique",
    "Prévention : préservatif masculin ou interne, dépistage régulier selon l’exposition, vaccinations (VHB, HPV, VHA si exposition), PrEP du VIH, traitement post-exposition, notification aux partenaires.",
    CNS, saisie=unique("+Préservatif", "Contraception orale", "Toilette vaginale après le rapport", "Antibioprophylaxie continue au long cours")))
C(Carte("ist-w-part", "162-04", "prises-en-charge", "Partenaires", "single", 6,
    "Urétrite à gonocoque : conduite vis-à-vis des partenaires récents ?",
    ["Dépister et traiter"],
    ["Notification", "Contact", "Réinfection"],
    "Partenaires",
    "Toute IST : informer, dépister et traiter les partenaires (notification, éventuellement traitement épidémiologique), rapports protégés jusqu’à guérison, dépistage des autres IST (VIH, VHB, syphilis).",
    CNS, saisie=unique("+Dépister et traiter", "Simple information orale", "Traiter si symptômes", "Attendre le résultat du contrôle du patient")))
C(Carte("ist-w-prob", "162-18", "medicaments", "Traitement probabiliste des IST", "single", 6,
    "Urétrite masculine non compliquée : traitement probabiliste antigonococcique ?",
    ["Ceftriaxone 1 g IM"],
    ["Dose unique", "Céphalosporine", "Intramusculaire"],
    "Couverture du gonocoque",
    "Urétrite : ceftriaxone 1 g IM dose unique (gonocoque) associée à la doxycycline 100 mg × 2/j 7 jours (Chlamydia) ; contrôle selon l’évolution ; dépistage des autres IST.",
    CNS, saisie=unique("+Ceftriaxone 1 g IM", "Amoxicilline orale", "Ciprofloxacine orale", "Fosfomycine trométamol en dose unique")))
C(Carte("ist-w-hpvdep", "162-19", "biologie", "Dépistage HPV", "single", 6,
    "Dépistage du cancer du col entre 30 et 65 ans : test et rythme ?",
    ["Test HPV tous les 5 ans"],
    ["Papillomavirus", "Primaire", "Frottis"],
    "Modalité",
    "Dépistage du col : 25-29 ans examen cytologique (2 à 1 an d’intervalle puis à 3 ans) ; 30-65 ans test HPV-HR tous les 5 ans (cytologie réflexe si positif). Autoprélèvement possible.",
    HAS_COL, saisie=unique("+Test HPV tous les 5 ans", "Frottis annuel", "Colposcopie biennale", "Sérologie HPV décennale par prise de sang")))
C(Carte("ist-w-doc", "162-20", "medicaments", "Antibiotique après documentation", "single", 6,
    "Infection à Chlamydia trachomatis documentée : traitement de première intention ?",
    ["Doxycycline 7 jours"],
    ["Cycline", "Intracellulaire", "Per os"],
    "Bactérie intracellulaire",
    "Chlamydia trachomatis : doxycycline 100 mg × 2/j pendant 7 jours (azithromycine en alternative, notamment pendant la grossesse). Gonocoque : ceftriaxone 1 g IM. Mycoplasma genitalium : azithromycine ou moxifloxacine selon résistance.",
    CNS, saisie=unique("+Doxycycline 7 jours", "Amoxicilline 7 jours", "Ceftriaxone IM", "Métronidazole en dose unique")))
C(Carte("ist-w-prev2", "162-22", "medicaments", "Prévention des IST", "single", 6,
    "Vaccination HPV : population ciblée en France ?",
    ["Filles et garçons de 11 à 14 ans"],
    ["Schéma à 2 doses", "Rattrapage", "Neuf valences"],
    "Âge recommandé",
    "Vaccination HPV (Gardasil 9) : filles et garçons de 11 à 14 ans (2 doses), rattrapage jusqu’à 26 ans révolus (3 doses à partir de 15 ans) ; ne dispense pas du dépistage du col.",
    HAS_HPV, saisie=unique("+Filles et garçons de 11 à 14 ans", "Femmes de plus de 30 ans", "Filles à la naissance", "Adultes de plus de 65 ans immunodéprimés")))
C(Carte("ist-w-syph", "162-28", "medicaments", "Traitement de la syphilis primaire", "single", 6,
    "Syphilis primaire, allergie vraie à la pénicilline : alternative ?",
    ["Doxycycline 14 jours"],
    ["Cycline", "Per os", "Deux semaines"],
    "Alternative",
    "Syphilis précoce : benzathine-pénicilline G 2,4 MUI IM dose unique ; si allergie : doxycycline 100 mg × 2/j 14 jours (sauf grossesse : désensibilisation). Réaction d’Herxheimer possible.",
    CNS, saisie=unique("+Doxycycline 14 jours", "Ceftriaxone dose unique", "Amoxicilline orale", "Métronidazole pendant sept jours")))
C(Carte("ist-w-ure", "162-08", "signes", "Urétrite masculine", "single", 6,
    "Urétrite à gonocoque : écoulement typique ?",
    ["Purulent abondant"],
    ["Brûlures", "Méat", "Incubation courte"],
    "Aspect",
    "Urétrite gonococcique : incubation courte (2-7 jours), écoulement purulent abondant, brûlures mictionnelles intenses. Chlamydia : incubation plus longue, écoulement clair, discret, souvent asymptomatique.",
    PILLY, saisie=unique("+Purulent abondant", "Clair et discret", "Sanglant", "Absent avec hématurie macroscopique")))
C(Carte("ist-w-vag", "162-10", "signes", "Infection génitale basse de la femme", "single", 6,
    "Leucorrhées grisâtres malodorantes, odeur de poisson pourri : diagnostic ?",
    ["Vaginose bactérienne"],
    ["Gardnerella", "Test à la potasse", "Clue cells"],
    "Déséquilibre de flore",
    "Vaginose bactérienne : leucorrhées grisâtres, fluides, odeur de poisson (test à la potasse), pH > 4,5, clue cells ; métronidazole. Candidose : leucorrhées blanches caillebottées, prurit. Trichomonose : leucorrhées verdâtres, mousseuses.",
    PILLY, saisie=unique("+Vaginose bactérienne", "Candidose vulvovaginale", "Cervicite à gonocoque", "Herpès génital récurrent")))
C(Carte("ist-w-syphpre", "162-23", "signes", "Syphilis précoce", "single", 6,
    "Syphilis secondaire : lésion palmoplantaire typique ?",
    ["Syphilides papuleuses"],
    ["Cuivrées", "Paumes", "Plantes"],
    "Lésion cutanée",
    "Syphilis secondaire : roséole (macules rosées du tronc), syphilides papuleuses cuivrées palmoplantaires, plaques muqueuses, alopécie, polyadénopathie, atteintes neurologiques ou oculaires possibles.",
    CEDEF, saisie=unique("+Syphilides papuleuses", "Vésicules en bouquet", "Pustules folliculaires", "Plaques érythématosquameuses du cuir chevelu")))
C(Carte("ist-w-hpvclin", "162-30", "signes", "Manifestations liées au HPV", "single", 6,
    "HPV 6 et 11 : manifestation clinique ?",
    ["Condylomes acuminés"],
    ["Bas risque", "Verrues génitales", "Crêtes de coq"],
    "Lésion bénigne",
    "HPV à bas risque (6, 11) : condylomes acuminés (crêtes de coq), papillomatose laryngée. HPV à haut risque (16, 18…) : lésions précancéreuses et cancers du col, de l’anus, de l’oropharynx, de la vulve, du pénis.",
    CEDEF, saisie=unique("+Condylomes acuminés", "Cancer du col", "Molluscum contagiosum", "Ulcération génitale douloureuse aiguë")))
C(Carte("ist-w-exam", "162-15", "biologie", "Examens complémentaires des IST", "single", 6,
    "Urétrite masculine : prélèvement de référence pour Chlamydia et gonocoque ?",
    ["PCR sur 1er jet urinaire"],
    ["Amplification", "Urines", "Premier jet"],
    "Biologie moléculaire",
    "Urétrite : PCR (TAAN) Chlamydia, gonocoque (± Mycoplasma genitalium) sur premier jet d’urine ; prélèvement urétral pour culture et antibiogramme du gonocoque si écoulement ; sérologies VIH, syphilis, VHB.",
    CNS, saisie=unique("+PCR sur 1er jet urinaire", "Hémocultures", "ECBU standard", "Sérologie Chlamydia sur prélèvement sanguin")))
C(Carte("ist-w-sero", "162-27", "biologie", "Sérologie de la syphilis", "single", 6,
    "Syphilis : test sérologique de suivi de l’efficacité du traitement ?",
    ["VDRL quantitatif"],
    ["Non tréponémique", "Titre", "Décroissance"],
    "Titrage",
    "Dépistage : test tréponémique (ELISA, TPHA) puis, si positif, VDRL quantitatif. Le VDRL suit l’efficacité (baisse d’un facteur 4 à 6 mois) ; le test tréponémique reste positif (cicatrice sérologique).",
    CNS, saisie=unique("+VDRL quantitatif", "TPHA qualitatif", "ELISA tréponémique", "PCR sur sang total à six mois")))
C(Carte("ist-w-cause", "162-01", "germes", "Causes des IST", "single", 6,
    "IST responsable d’un ulcère génital avec adénopathie inguinale fistulisée ?",
    ["Lymphogranulomatose vénérienne"],
    ["Chlamydia L1-L3", "Bubon", "HSH"],
    "Germe intracellulaire",
    "Lymphogranulomatose vénérienne (Chlamydia trachomatis L1-L3) : ulcération fugace puis adénopathie inguinale volumineuse (bubon) fistulisée, ou anorectite chez les HSH ; doxycycline 21 jours.",
    PILLY, saisie=unique("+Lymphogranulomatose vénérienne", "Herpès génital", "Condylomes", "Candidose génitale balanopréputiale")))
C(Carte("ist-w-ulc", "162-05", "etiologies", "Causes des ulcérations génitales", "single", 6,
    "Ulcérations buccales et génitales récurrentes, pseudofolliculite, uvéite : diagnostic ?",
    ["Maladie de Behçet"],
    ["Aphtose", "Bipolaire", "Pathergie"],
    "Cause non infectieuse",
    "Ulcérations génitales non infectieuses : maladie de Behçet (aphtose bipolaire), toxidermie, traumatisme, carcinome épidermoïde, maladie de Crohn. Infectieuses : herpès, syphilis, chancre mou, LGV.",
    CEDEF, saisie=unique("+Maladie de Behçet", "Syphilis primaire", "Herpès génital", "Chancre mou à Haemophilus ducreyi")))
C(Carte("ist-w-cerv", "162-12", "germes", "Infections génitales basses de la femme", "single", 6,
    "Cervicite chez une femme jeune : germe le plus fréquent ?",
    ["Chlamydia trachomatis"],
    ["Intracellulaire", "Asymptomatique", "Dépistage"],
    "Agent bactérien",
    "Infections génitales basses : cervicites (Chlamydia, gonocoque, Mycoplasma genitalium), vaginites (Trichomonas, Candida), vaginose bactérienne. Dépistage Chlamydia : femmes de 15 à 25 ans sexuellement actives.",
    HAS_CT, saisie=unique("+Chlamydia trachomatis", "Candida albicans", "Streptocoque B", "Escherichia coli uropathogène")))
C(Carte("ist-w-herpes", "162-06", "signes", "Herpès génital", "single", 6,
    "Herpès génital : aspect évolutif des lésions ?",
    ["Vésicules puis érosions"],
    ["Bouquet", "Douloureux", "Croûtes"],
    "Évolution",
    "Herpès génital : vésicules groupées en bouquet sur base érythémateuse, puis érosions post-vésiculeuses polycycliques douloureuses, puis croûtes ; primo-infection plus intense (fièvre, adénopathies).",
    CEDEF, saisie=unique("+Vésicules puis érosions", "Ulcération indolore indurée", "Papules verruqueuses", "Plaque blanchâtre adhérente au grattage")))
C(Carte("ist-w-chancre", "162-07", "signes", "Chancre syphilitique", "single", 6,
    "Chancre syphilitique : caractéristique à la palpation ?",
    ["Induré et indolore"],
    ["Base", "Carton", "Unique"],
    "Consistance",
    "Chancre syphilitique : ulcération unique, propre, à bords nets, indolore, à base indurée (en carton), avec adénopathie satellite indolore ; apparaît ≈ 3 semaines après le contage.",
    CEDEF, saisie=unique("+Induré et indolore", "Mou et douloureux", "Vésiculeux en bouquet", "Purulent avec fond nécrotique saignant")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("ist-h-hpv1", "162-30", "maladies", "HPV haut risque", "single", 5,
    "HPV 16 et 18 : lésions associées ?",
    ["Lésions intraépithéliales et cancers"],
    ["Col", "Oncogène"],
    "HPV",
    "HPV 6 et 11 (bas risque) : condylomes acuminés. HPV à haut risque (16, 18…) : lésions intraépithéliales et cancers du col, de l’anus, de la vulve, du pénis et de l’oropharynx. Vaccination de 11 à 14 ans pour tous.",
    HAS_HPV, saisie=unique("+Lésions intraépithéliales et cancers", "Condylomes acuminés", "Verrues plantaires", "Molluscum contagiosum génitaux de l’adulte")))
C(Carte("ist-h-doc1", "162-20", "medicaments", "Gonocoque : traitement", "single", 5,
    "Urétrite à gonocoque documentée : traitement ?",
    ["Ceftriaxone 1 g dose unique"],
    ["Céphalosporine", "Injection"],
    "Traitement",
    "Gonocoque : ceftriaxone 1 g IM dose unique. Chlamydia trachomatis : doxycycline 100 mg × 2/j pendant 7 jours. Trichomonas : métronidazole. Syphilis précoce : benzathine-pénicilline G. Dépister et traiter les partenaires.",
    PILLY, saisie=unique("+Ceftriaxone 1 g dose unique", "Amoxicilline 3 g/j 7 jours", "Ciprofloxacine 500 mg 3 jours", "Azithromycine 1 g répétée")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("ist-g-cand1", "162-10", "maladies", "Candidose vulvovaginale", "single", 5,
    "Leucorrhées blanches caillebottées, prurit vulvaire intense : diagnostic ?",
    ["Candidose vulvovaginale"],
    ["Levure", "Prurit"],
    "Diagnostic",
    "Vaginite à Candida : leucorrhées blanches caillebottées, prurit, brûlures. Vaginose bactérienne : leucorrhées grisâtres malodorantes (poisson pourri). Trichomonase : leucorrhées verdâtres spumeuses. Cervicite : leucorrhées, métrorragies post-coïtales, brûlures mictionnelles.",
    CNGOF, saisie=unique("+Candidose vulvovaginale", "Vaginose bactérienne", "Trichomonase", "Cervicite à Chlamydia trachomatis")))
C(Carte("ist-g-prv1", "162-03", "methodologie", "IST : PrEP", "truefalse", 5,
    "Prévention des IST : vrai ou faux ?",
    ["La PrEP ne protège que du VIH"],
    ["Préservatif", "Dépistage"],
    "Prévention",
    "Préservatif (le plus efficace contre l’ensemble des IST), dépistage régulier selon l’exposition, vaccins HPV et VHB, PrEP et traitement post-exposition pour le VIH, traitement des partenaires, doxy-PEP discutée.",
    CNS, saisie=vrai_faux("V Le vaccin VHB fait partie de la prévention des IST | Le vaccin VHB n’a pas de rôle dans les IST",
                          "V Les partenaires sont dépistés et traités | Les partenaires ne sont pas concernés",
                          "F La PrEP protège de la syphilis | La PrEP ne protège pas de la syphilis")))
C(Carte("ist-g-syp1", "162-28", "complications", "Jarisch-Herxheimer", "single", 5,
    "Fièvre et frissons quelques heures après benzathine-pénicilline pour syphilis : explication ?",
    ["Réaction de Jarisch-Herxheimer"],
    ["Lyse", "Tréponème"],
    "Traitement",
    "Syphilis primaire : benzathine-pénicilline G 2,4 MUI IM dose unique ; allergie : doxycycline 14 jours (désensibilisation chez la femme enceinte). Réaction de Jarisch-Herxheimer (lyse tréponémique) dans les heures suivantes : fièvre, frissons, sans allergie.",
    PILLY, saisie=unique("+Réaction de Jarisch-Herxheimer", "Allergie à la pénicilline", "Échec du traitement", "Abcès au point d’injection intramusculaire")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("ist-f-ure1", "162-08", "signes", "Urétrite à Chlamydia", "single", 6,
    "Urétrite avec prurit canalaire et écoulement clair discret : germe probable ?",
    ["Chlamydia trachomatis"],
    ["Incubation longue", "Pauci-symptomatique"],
    "Germe",
    "Urétrite masculine : gonocoque (incubation courte, écoulement purulent abondant, brûlures mictionnelles intenses) ; Chlamydia (incubation plus longue, écoulement clair, prurit canalaire, souvent pauci-symptomatique) ; les co-infections imposent de traiter les deux.",
    PILLY, saisie=unique("+Chlamydia trachomatis", "Neisseria gonorrhoeae", "Treponema pallidum", "Escherichia coli")))
C(Carte("ist-f-hpv1", "162-19", "methodologie", "Dépistage du col : auto-prélèvement", "single", 6,
    "Femme de {35-60} ans ne venant jamais au frottis : alternative de dépistage ?",
    ["Auto-prélèvement vaginal HPV"],
    ["Domicile", "Participation"],
    "Dépistage",
    "Dépistage du cancer du col : 25-29 ans, cytologie (deux examens à 1 an d’intervalle puis à 3 ans) ; 30-65 ans, test HPV tous les 5 ans ; l’auto-prélèvement vaginal est possible pour les non-participantes.",
    HAS_HPV, saisie=unique("+Auto-prélèvement vaginal HPV", "Colposcopie annuelle", "Échographie pelvienne", "Dosage du CA 125")))
C(Carte("ist-f-syp1", "162-23", "signes", "Syphilis secondaire : muqueuses", "single", 6,
    "Syphilis secondaire : lésion buccale contagieuse typique ?",
    ["Plaques muqueuses"],
    ["Bouche", "Contagieux"],
    "Secondaire",
    "Syphilis précoce : primaire (chancre induré indolore, adénopathie) ; secondaire (roséole : macules rosées du tronc, syphilides papuleuses palmoplantaires, plaques muqueuses, alopécie, signes généraux, atteintes neurologiques ou oculaires possibles à tout stade).",
    PILLY, saisie=unique("+Plaques muqueuses", "Leucoplasie chevelue", "Aphtes géants", "Muguet")))
C(Carte("ist-f-prob1", "162-18", "medicaments", "IST : Chlamydia", "single", 6,
    "Urétrite : traitement probabiliste anti-Chlamydia associé à la ceftriaxone ?",
    ["Doxycycline 7 jours"],
    ["Cycline", "Semaine"],
    "Chlamydia",
    "Urétrite ou cervicite non compliquée : ceftriaxone 1 g IM dose unique (gonocoque) associée à la doxycycline 100 mg deux fois par jour pendant 7 jours (Chlamydia) ; l’azithromycine n’est plus le choix habituel pour Chlamydia (résistances de Mycoplasma genitalium).",
    PILLY, saisie=unique("+Doxycycline 7 jours", "Azithromycine 1 g dose unique", "Amoxicilline 10 jours", "Métronidazole 7 jours")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("ist-e-apv1", "162-15", "biologie", "Femme : prélèvement IST", "single", 4,
    "Dépistage de Chlamydia chez la femme : prélèvement ?",
    ["Auto-prélèvement vaginal"],
    ["PCR", "TAAN", "Asymptomatique"],
    "Prélèvement",
    "Chlamydia/gonocoque : TAAN (PCR) sur 1er jet urinaire chez l’homme, auto-prélèvement vaginal chez la femme ; prélèvement urétral avec culture pour l’antibiogramme du gonocoque ; recherche de M. genitalium si persistance.",
    HAS_CT, saisie=unique("+Auto-prélèvement vaginal", "Sérologie", "Hémoculture", "Frottis cervical")))
C(Carte("ist-e-gono1", "162-15", "biologie", "Gonocoque : culture", "single", 5,
    "Urétrite à gonocoque : intérêt de la culture du prélèvement urétral ?",
    ["Antibiogramme"],
    ["Résistances", "Ceftriaxone", "Écoulement"],
    "Intérêt",
    "La culture du prélèvement urétral permet l’antibiogramme du gonocoque (résistances croissantes) ; la PCR est plus sensible pour le diagnostic.",
    PILLY, saisie=unique("+Antibiogramme", "Diagnostic de syphilis", "Typage HPV", "Charge virale")))
C(Carte("ist-e-mg1", "162-01", "germes", "Urétrite persistante", "single", 5,
    "Urétrite persistante malgré traitement du gonocoque et de Chlamydia : germe ?",
    ["Mycoplasma genitalium"],
    ["PCR", "Résistance", "Azithromycine"],
    "Germe",
    "Causes d’urétrite : gonocoque, Chlamydia trachomatis, Mycoplasma genitalium (urétrite persistante), Trichomonas ; infection génitale haute chez la femme.",
    PILLY, saisie=unique("+Mycoplasma genitalium", "Candida albicans", "Escherichia coli", "Treponema pallidum")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("ist-d-igb1", "162-12", "etiologies", "Cervicite", "multi", 4,
    "Cervicite : germes en cause ?",
    ["Chlamydia, gonocoque, Mycoplasma genitalium"],
    ["IST", "Col"],
    "Germes",
    "Infections génitales basses : vaginite (Candida, Trichomonas, vaginose bactérienne) et cervicite (Chlamydia trachomatis, gonocoque, Mycoplasma genitalium). Dépistage de Chlamydia chez les femmes de 15 à 25 ans sexuellement actives.",
    PILLY, saisie=multiple("+Chlamydia trachomatis", "+Gonocoque", "+Mycoplasma genitalium", "Candida albicans", "Lactobacilles")))
C(Carte("ist-d-igb2", "162-12", "etiologies", "Vaginite", "single", 5,
    "Vaginite à leucorrhées blanches grumeleuses et prurit : cause ?",
    ["Candida"],
    ["Levure", "Lait caillé"],
    "Agent",
    "Vaginite candidosique : leucorrhées blanches en lait caillé, prurit, brûlures ; Trichomonas : leucorrhées verdâtres spumeuses ; vaginose : odeur de poisson.",
    PILLY, saisie=unique("+Candida", "Trichomonas vaginalis", "Gardnerella vaginalis", "Chlamydia trachomatis")))
C(Carte("ist-d-igb3", "162-12", "sante-publique", "Dépistage de Chlamydia", "single", 5,
    "Dépistage de Chlamydia chez la femme : population ciblée ?",
    ["15 à 25 ans sexuellement actives"],
    ["Asymptomatique", "Jeunes"],
    "Âge",
    "HAS : dépistage systématique des femmes sexuellement actives de 15 à 25 ans, par PCR sur autoprélèvement vaginal.",
    HAS_CT, saisie=unique("+15 à 25 ans sexuellement actives", "Femmes ménopausées", "Femmes de plus de 40 ans", "Femmes enceintes au 3e trimestre")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("ist-b-ulc1", "162-05", "etiologies", "Ulcération génitale : première cause", "single", 4,
    "Ulcération génitale en France : première cause ?",
    ["Herpès"],
    ["Vésicules", "Récurrence"],
    "Fréquence",
    "Ulcérations génitales infectieuses : herpès (première cause), syphilis, chancre mou, LGV, donovanose ; non infectieuses : traumatisme, aphtose (Behçet), toxidermie (érythème pigmenté fixe), cancer.",
    CNS, saisie=unique("+Herpès", "Syphilis primaire", "Chancre mou", "Donovanose")))
C(Carte("ist-b-ulc2", "162-05", "etiologies", "Ulcérations non infectieuses", "multiple", 5,
    "Causes non infectieuses d’ulcération génitale ?",
    ["Traumatisme", "Aphtose", "Toxidermie", "Carcinome"],
    ["Behçet", "Pigmenté fixe"],
    "Causes",
    "Causes non infectieuses : traumatisme, aphtose (maladie de Behçet), toxidermie (érythème pigmenté fixe), carcinome épidermoïde.",
    CEDEF, saisie=multiple("+Traumatisme", "+Aphtose", "+Toxidermie", "+Carcinome", "Donovanose", "Chancre mou")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("ist-m-seq1", "162-35", "complications", "Séquelles des infections génitales hautes", "multiple", 5,
    "Salpingite : séquelles à long terme ?",
    ["Infertilité tubaire", "Grossesse extra-utérine", "Douleurs pelviennes chroniques", "Récidives"],
    ["Chlamydia", "Trompes"],
    "Séquelles",
    "Séquelles des IGH : infertilité tubaire, grossesse extra-utérine, douleurs pelviennes chroniques, récidives. Le dépistage de Chlamydia chez la femme jeune les prévient.",
    CNGOF, saisie=multiple("+Infertilité tubaire", "+Grossesse extra-utérine", "+Douleurs pelviennes chroniques", "+Récidives", "Cancer de l’ovaire", "Ménopause précoce")))
C(Carte("ist-m-chan1", "162-07", "signes", "Chancre syphilitique", "multiple", 5,
    "Chancre de la syphilis primaire : caractéristiques ?",
    ["Indolore", "Induré", "Bords nets", "Guérit spontanément"],
    ["Tréponème", "Adénopathie"],
    "Aspect",
    "Chancre de la syphilis primaire : apparaît environ 3 semaines après le contact, ulcération unique, indolore, propre, à bords nets, à base indurée, avec adénopathie satellite ; guérit spontanément en quelques semaines.",
    CEDEF, saisie=multiple("+Indolore", "+Induré", "+Bords nets", "+Guérit spontanément", "Vésicules en bouquet", "Très douloureux")))
C(Carte("ist-m-chan2", "162-07", "seuils", "Incubation de la syphilis", "single", 5,
    "Chancre syphilitique : délai après le contact ?",
    ["Environ 3 semaines"],
    ["Incubation", "Primaire"],
    "Délai",
    "Le chancre apparaît environ 3 semaines (10 à 90 jours) après le contact.",
    CEDEF, saisie=unique("+Environ 3 semaines", "24 heures", "6 mois", "2 ans")))
C(Carte("ist-m-part1", "162-04", "prises-en-charge", "Partenaires d’une IST", "multiple", 5,
    "IST : prise en charge du partenaire ?",
    ["Informer et dépister", "Traitement épidémiologique", "Préservatif jusqu’à guérison"],
    ["Notification", "Contact"],
    "Mesures",
    "Partenaires : information (notification), dépistage, éventuellement traitement épidémiologique sans attendre les résultats (gonocoque, Chlamydia, syphilis), préservatif jusqu’à la guérison des deux partenaires.",
    CNS, saisie=multiple("+Informer et dépister", "+Traitement épidémiologique", "+Préservatif jusqu’à guérison", "Attendre des symptômes", "Abstention de dépistage")))
C(Carte("ist-m-hpv1", "162-22", "prises-en-charge", "Vaccination HPV", "single", 5,
    "Vaccin HPV : rattrapage jusqu’à quel âge depuis 2025 ?",
    ["26 ans"],
    ["Gardasil", "Garçons"],
    "Âge",
    "Vaccination HPV (Gardasil 9) des filles et garçons à 11-14 ans (2 doses) ; rattrapage jusqu’à 26 ans révolus pour tous depuis 2025 (ancienne règle : 19 ans, 26 ans chez les HSH). Prévention des IST : préservatif, dépistage, PrEP, vaccins VHB et HPV.",
    HAS_HPV, saisie=unique("+26 ans", "14 ans", "45 ans", "19 ans")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("ist-r-hsv1", "162-06", "signes", "Herpès génital", "multiple", 4,
    "Herpès génital : éléments typiques ?",
    ["Vésicules en bouquet", "Prodromes avant récurrence", "Primo-infection bruyante", "Adénopathies"],
    ["PCR", "Érythémateux"],
    "Clinique",
    "Vésicules groupées en bouquet sur fond érythémateux, puis érosions ; primo-infection souvent bruyante (fièvre, adénopathies) ; récurrences plus discrètes précédées de prodromes ; diagnostic par PCR.",
    CEDEF, saisie=multiple("+Vésicules en bouquet", "+Prodromes avant récurrence", "+Primo-infection bruyante", "+Adénopathies", "Chancre induré", "Indolore")))
C(Carte("ist-r-syp1", "162-27", "biologie", "Sérologie syphilitique", "match", 5,
    "Associer test syphilitique et intérêt",
    ["Associer"],
    ["Tréponème", "Dépistage"],
    "Sérologie",
    "Test tréponémique (EIA, TPHA) : dépistage, reste positif après traitement (cicatrice sérologique) ; test non tréponémique (VDRL, RPR) : reflet de l’activité, suivi du traitement (baisse de 4 fois du titre).",
    PILLY, saisie=appariement(("Test tréponémique", "Cicatrice sérologique"), ("VDRL", "Reflet de l’activité"), ("Suivi après traitement", "Baisse du titre"))))
C(Carte("ist-r-neu1", "162-25", "medicaments", "Neurosyphilis", "truefalse", 5,
    "Neurosyphilis précoce : vrai ou faux ?",
    ["Évaluer"],
    ["Ophtalmologie", "Ponction"],
    "Formes neurologiques",
    "La neurosyphilis précoce associe méningite, atteinte des paires crâniennes, atteintes oculaires (uvéite, névrite optique) ; elle impose un examen ophtalmologique, une ponction lombaire et un traitement par pénicilline G IV pendant 14 jours.",
    CNS, saisie=vrai_faux("V Pénicilline G IV 14 jours | Benzathine-pénicilline 1 injection", "V Examen ophtalmologique | Pas d’examen ophtalmologique", "V Paires crâniennes atteintes possibles | Paires crâniennes épargnées")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("ist-t-igh1", "162-21", "medicaments", "Traitement de l’IGH", "multiple", 4,
    "IGH non compliquée : antibiothérapie ?",
    ["Ceftriaxone 1 g dose unique", "Doxycycline", "Métronidazole"],
    ["CNGOF-SPILF", "10 jours"],
    "Traitement",
    "IGH non compliquée (CNGOF-SPILF) : ceftriaxone 1 g dose unique + doxycycline + métronidazole pendant 10 jours ; retrait du DIU non systématique ; traitement des partenaires.",
    PILLY, saisie=multiple("+Ceftriaxone 1 g dose unique", "+Doxycycline", "+Métronidazole", "Amoxicilline", "Fluconazole")))
C(Carte("ist-t-igh2", "162-21", "prises-en-charge", "IGH : mesures associées", "truefalse", 4,
    "IGH : vrai ou faux ?",
    ["Évaluer"],
    ["Partenaires", "DIU"],
    "Traitement",
    "Retrait du DIU non systématique ; traitement des partenaires ; dépistage des autres IST.",
    PILLY, saisie=vrai_faux("V Retrait du DIU non systématique | Retrait du DIU indispensable", "V Partenaires traités | Partenaires non concernés", "V Dépistage des autres IST | Pas de dépistage associé")))
C(Carte("ist-t-syp1", "162-29", "medicaments", "Traitement de la syphilis", "match", 4,
    "Syphilis : schéma de benzathine-pénicilline ?",
    ["Appariement"],
    ["2,4 MUI", "Neurologique"],
    "Traitement",
    "Syphilis précoce (primaire, secondaire sans atteinte neurologique, latente précoce) : benzathine-pénicilline 2,4 MUI une fois. Syphilis tardive : 3 injections à une semaine d’intervalle. Neurosyphilis ou atteinte oculaire : pénicilline G IV 14 jours.",
    PILLY, saisie=appariement(("Secondaire sans atteinte neurologique", "Une injection"), ("Latente tardive", "Trois injections"), ("Atteinte oculaire", "Pénicilline G IV"))))
C(Carte("ist-t-mes1", "162-16", "prises-en-charge", "Mesures générales des IST", "multiple", 4,
    "IST : mesures générales ?",
    ["Dépistage des autres IST", "Traitement des partenaires", "Proposer la PrEP"],
    ["Préservatif", "Sur place"],
    "Prise en charge",
    "Traitement si possible sur place (dose unique), dépistage des autres IST (VIH, syphilis, hépatites, gonocoque, Chlamydia), information et traitement des partenaires, préservatif, vaccinations (VHB, HPV), proposer la PrEP si indiquée, contrôler l’efficacité si besoin.",
    PILLY, saisie=multiple("+Dépistage des autres IST", "+Traitement des partenaires", "+Proposer la PrEP", "Abstinence définitive", "Déclaration à l’employeur")))
C(Carte("ist-t-hpv1", "162-31", "prises-en-charge", "Traitement des lésions HPV", "match", 4,
    "Lésion HPV : traitement ?",
    ["Appariement"],
    ["Récidives", "Col"],
    "Traitement",
    "Condylomes : destruction (cryothérapie, électrocoagulation, laser) ou traitements locaux (imiquimod, podophyllotoxine) ; récidives fréquentes. Lésions intraépithéliales du col : surveillance (bas grade) ou conisation (haut grade).",
    HAS_HPV, saisie=appariement(("Condylomes", "Cryothérapie"), ("Lésion de haut grade du col", "Conisation"), ("Lésion de bas grade", "Surveillance"))))
C(Carte("ist-t-ighc2", "162-11", "signes", "Fitz-Hugh-Curtis", "single", 5,
    "Syndrome de Fitz-Hugh-Curtis : de quoi s’agit-il ?",
    ["Périhépatite"],
    ["Chlamydia", "Hypochondre"],
    "Clinique",
    "Syndrome de Fitz-Hugh-Curtis : périhépatite (douleur de l’hypochondre droit) compliquant une infection génitale haute à Chlamydia ou gonocoque.",
    CNGOF, saisie=unique("+Périhépatite", "Cholécystite", "Pyélonéphrite", "Appendicite rétrocæcale")))
C(Carte("ist-t-syt1", "162-24", "signes", "Syphilis tardive", "multiple", 5,
    "Syphilis tertiaire : atteintes ?",
    ["Anévrysme de l’aorte ascendante", "Insuffisance aortique", "Paralysie générale", "Tabès"],
    ["1 an", "Gommes"],
    "Clinique",
    "Syphilis tardive (plus d’1 an) : gommes, atteinte cardiovasculaire (aortite, anévrysme de l’aorte ascendante, insuffisance aortique), neurosyphilis (tabès, paralysie générale).",
    PILLY, saisie=multiple("+Anévrysme de l’aorte ascendante", "+Insuffisance aortique", "+Paralysie générale", "+Tabès", "Chancre induré", "Roséole")))
C(Carte("ist-t-dia1", "162-33", "biologie", "Diagnostic des IST", "match", 4,
    "IST : examen diagnostique ?",
    ["Appariement"],
    ["Prélèvement", "Vaginal"],
    "Examens",
    "Chlamydia trachomatis et gonocoque : PCR (TAAN) sur premier jet d’urine chez l’homme, auto-prélèvement vaginal chez la femme ; gonocoque : culture pour antibiogramme. Trichomonose : examen direct (parasite mobile) ou PCR.",
    PILLY, saisie=appariement(("Chlamydia", "PCR"), ("Gonocoque résistant", "Culture"), ("Trichomonas", "Examen direct"))))
C(Carte("ist-t-tri1", "162-34", "medicaments", "Traitement de la trichomonose", "truefalse", 4,
    "Trichomonose : vrai ou faux ?",
    ["Évaluer"],
    ["Partenaire", "Antabuse"],
    "Traitement",
    "Trichomonose : métronidazole 2 g dose unique ou 500 mg deux fois par jour pendant 7 jours, avec traitement du partenaire ; éviction de l’alcool (effet antabuse).",
    PILLY, saisie=vrai_faux("V Métronidazole 2 g dose unique | Métronidazole 250 mg dose unique", "V Éviter l’alcool | Alcool sans interaction", "V Partenaire traité | Partenaire non traité")))
C(Carte("ist-t-gon1", "162-34", "medicaments", "Traitement de l’urétrite", "match", 4,
    "IST : traitement de référence ?",
    ["Appariement"],
    ["Dose", "Partenaire"],
    "Traitement",
    "Gonocoque : ceftriaxone 1 g IM ou IV dose unique. Chlamydia trachomatis : doxycycline 100 mg × 2/j 7 jours. Trichomonose : métronidazole 2 g dose unique.",
    PILLY, saisie=appariement(("Gonocoque", "Ceftriaxone"), ("Chlamydia", "Doxycycline"), ("Trichomonas", "Métronidazole"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("ist-o-uh1", "162-09", "germes", "Urétrites masculines : germes", "multiple", 3,
    "Urétrite de l’homme : agents en cause ?",
    ["Neisseria gonorrhoeae", "Chlamydia trachomatis", "Mycoplasma genitalium", "Trichomonas vaginalis"],
    ["Écoulement", "IST"],
    "Germes",
    "Urétrites : gonocoque, Chlamydia trachomatis, Mycoplasma genitalium, Trichomonas vaginalis ; plus rarement herpès, adénovirus.",
    PILLY, saisie=multiple("+Neisseria gonorrhoeae", "+Chlamydia trachomatis", "+Mycoplasma genitalium", "+Trichomonas vaginalis", "Candida albicans", "Treponema pallidum")))
C(Carte("ist-o-igh1", "162-13", "etiologies", "Infections génitales hautes : causes", "multiple", 4,
    "Infection génitale haute : agents et circonstances ?",
    ["Chlamydia trachomatis", "Gonocoque", "Germes de la flore vaginale", "Geste endo-utérin"],
    ["Salpingite", "Ascension"],
    "Étiologies",
    "IGH : IST (Chlamydia trachomatis, gonocoque, Mycoplasma genitalium) ou germes de la flore vaginale (anaérobies, entérobactéries, streptocoques), souvent favorisée par un geste endo-utérin (pose de DIU, hystéroscopie, IVG, hystérosalpingographie).",
    CNGOF, saisie=multiple("+Chlamydia trachomatis", "+Gonocoque", "+Germes de la flore vaginale", "+Geste endo-utérin", "Candida", "Herpès virus")))
C(Carte("ist-o-par1", "162-32", "germes", "IST parasitaires", "multiple", 3,
    "IST parasitaires ?",
    ["Trichomonase", "Phtiriase", "Gale"],
    ["Protozoaire", "Ectoparasite"],
    "Parasites",
    "IST parasitaires : trichomonase (protozoaire Trichomonas vaginalis), phtiriase (pou du pubis), gale (transmission sexuelle possible).",
    PILLY, saisie=multiple("+Trichomonase", "+Phtiriase", "+Gale", "Toxoplasmose", "Paludisme")))
C(Carte("ist-o-igh3", "162-17", "imagerie", "Cœlioscopie et IGH", "unique", 4,
    "Infection génitale haute : place de la cœlioscopie ?",
    ["En cas de doute diagnostique"],
    ["Salpingite", "Chirurgie"],
    "Cœlioscopie",
    "La cœlioscopie n’est plus systématique : réservée au doute diagnostique (appendicite, torsion) ou à l’échec du traitement ; abcès tubo-ovarien : drainage (radiologique ou cœlioscopique) si volumineux ou échec.",
    CNGOF, saisie=unique("+En cas de doute diagnostique", "Chez chaque patiente", "Avant l’antibiothérapie", "Contre-indiquée")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("ist-i-ext1", "162-14", "signes", "IST : atteintes extragénitales", "match", 5,
    "IST et manifestation extragénitale : appariez.",
    ["Appariement"],
    ["Disséminée", "Systémique"],
    "Extragénital",
    "Gonococcie disséminée : ténosynovite, arthrite, pustules acrales. Chlamydia trachomatis : arthrite réactionnelle, périhépatite (Fitz-Hugh-Curtis). Syphilis secondaire : manifestations multisystémiques (roséole, hépatite, méningite). Pharyngite gonococcique après rapport orogénital.",
    PILLY, saisie=appariement(("Gonococcie disséminée", "Ténosynovite"), ("Chlamydia", "Périhépatite"), ("Syphilis secondaire", "Atteinte multisystémique"), ("Rapport orogénital", "Pharyngite"))))
C(Carte("ist-i-ext2", "162-14", "signes", "Gonococcie disséminée", "unique", 5,
    "Ténosynovite et pustules acrales chez un jeune adulte : IST ?",
    ["Gonococcie disséminée"],
    ["Arthrite", "Hémocultures"],
    "Systémique",
    "La gonococcie disséminée associe fièvre, polyarthralgies, ténosynovites et pustules acrales ; hémocultures, prélèvements génitaux, pharyngés et anaux ; ceftriaxone.",
    PILLY, saisie=unique("+Gonococcie disséminée", "Herpès génital", "Trichomonose", "Mycoplasma genitalium")))
C(Carte("ist-i-age1", "162-36", "maladies", "IST et âge", "match", 5,
    "Situation et risque d’IST : appariez.",
    ["Appariement"],
    ["Néonatal", "Âge"],
    "Âges",
    "Grossesse : risque de syphilis congénitale, d’herpès néonatal, de conjonctivite néonatale (gonocoque, Chlamydia). Jeunes adultes : incidence maximale, dépistage Chlamydia. Enfant prépubère, en dehors d’une transmission périnatale : évoquer des violences sexuelles.",
    CNS, saisie=appariement(("Syphilis maternelle", "Syphilis congénitale"), ("Gonocoque maternel", "Conjonctivite néonatale"), ("IST chez l’enfant prépubère", "Violences sexuelles"), ("Jeunes adultes", "Incidence maximale"))))
C(Carte("ist-i-age2", "162-36", "sante-publique", "IST chez l’enfant", "unique", 5,
    "Gonococcie chez une fillette : à évoquer ?",
    ["Violences sexuelles"],
    ["Signalement", "Périnatal"],
    "Enfant",
    "Une IST chez l’enfant, en dehors d’une transmission périnatale, doit faire évoquer des violences sexuelles : protection de l’enfant, signalement. Les jeunes adultes ont accès aux CeGIDD gratuits.",
    CNS, saisie=unique("+Violences sexuelles", "Contamination par le linge", "Transmission périnatale tardive", "Contamination en piscine")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("ist-l-syp1", "162-26", "signes", "Syphilis secondaire", "multiple", 3,
    "Syphilis secondaire : quelles lésions muqueuses et cutanées ?",
    ["Macules rosées du tronc", "Plaques muqueuses", "Papules palmo-plantaires"],
    ["Tréponème", "Éruption"],
    "Lésions",
    "Syphilis secondaire : roséole (macules rosées du tronc, discrètes, non prurigineuses), syphilides papuleuses palmo-plantaires, plaques muqueuses, alopécie ; lésions contagieuses. Sérologie positive.",
    CNS, saisie=multiple("+Macules rosées du tronc", "+Plaques muqueuses", "+Papules palmo-plantaires", "Vésicules en bouquet", "Chancre induré indolore")))
C(Carte("ist-l-con1", "162-37", "signes", "Condylomes", "truefalse", 3,
    "Condylomes acuminés : vrai ou faux ?",
    ["Évaluer"],
    ["HPV", "Verrues"],
    "Aspect",
    "Condylomes acuminés : lésions exophytiques en chou-fleur, rosées ou grisâtres, génitales et anales, dues aux HPV 6 et 11 (bas risque) ; prévention par la vaccination HPV.",
    HAS_HPV, saisie=vrai_faux("V Aspect en chou-fleur | Aspect ulcéré creusant", "V HPV 6 et 11 | HPV 16 et 18 principalement", "V Prévenus par la vaccination | Sans effet de la vaccination")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("ist-n2-leu1", "162-10", "signes", "Leucorrhées : orientation", "match", 2,
    "Aspect des leucorrhées et cause : appariez.",
    ["Appariement"],
    ["Vulve", "Pertes"],
    "Aspect",
    "Candidose : leucorrhées blanches caillebottées, prurit, brûlures. Vaginose bactérienne : leucorrhées grisâtres malodorantes (odeur de poisson, test à la potasse positif). Trichomonase : leucorrhées verdâtres spumeuses. Cervicite à chlamydia ou gonocoque : souvent asymptomatique.",
    CNGOF, saisie=appariement(("Blanches caillebottées", "Candidose"), ("Grisâtres, odeur de poisson", "Vaginose bactérienne"), ("Verdâtres spumeuses", "Trichomonase"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("ist-q2-syp1", "162-28", "medicaments", "Traitement de la syphilis précoce", "truefalse", 3,
    "Syphilis précoce : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tréponème", "Pénicilline"],
    "Traitement",
    "Syphilis précoce (primaire, secondaire, latente précoce) : benzathine-pénicilline G 2,4 MUI IM en injection unique. Allergie : doxycycline 14 jours, sauf grossesse (désensibilisation chez la femme enceinte). Réaction d’Herxheimer : fièvre transitoire. Dépistage des autres IST, partenaires.",
    CNS, saisie=vrai_faux("V Injection IM unique | Trois injections hebdomadaires", "V Désensibilisation si grossesse | Doxycycline si grossesse", "V Fièvre transitoire possible | Fièvre : arrêt définitif")))
C(Carte("ist-q2-chl1", "162-20", "medicaments", "Chlamydia : antibiotique", "unique", 3,
    "Infection génitale à Chlamydia trachomatis non compliquée : traitement de référence ?",
    ["Doxycycline 7 jours"],
    ["Urètre", "IST"],
    "Antibiotique",
    "Chlamydia trachomatis : doxycycline 100 mg × 2/j pendant 7 jours ; azithromycine en alternative (grossesse, observance douteuse). Gonocoque : ceftriaxone 1 g IM. Mycoplasma genitalium : azithromycine 5 jours si souche sensible.",
    CNS, saisie=unique("+Doxycycline 7 jours", "Ceftriaxone IM", "Amoxicilline 10 jours", "Métronidazole 7 jours")))

# --- couverture 2026-12 (vague 26) ---

# --- couverture 2026-12 (vague 27) ---
C(Carte("ist-s2-hpv1", "162-19", "sante-publique", "Dépistage du cancer du col", "match", 3,
    "Associer chaque tranche d’âge au test de dépistage du col.",
    ["Appariement"],
    ["Col", "Frottis"],
    "Dépistage",
    "25-29 ans : cytologie, deux examens à 1 an d’intervalle puis à 3 ans si normaux. 30-65 ans : test HPV-HR tous les 5 ans (cytologie réflexe si positif) ; autoprélèvement possible chez les femmes non dépistées. Ancienne règle : cytologie tous les 3 ans quel que soit l’âge.",
    HAS_COL, saisie=appariement(("25-29 ans", "Cytologie"), ("30-65 ans", "Test HPV-HR"), ("Test HPV positif", "Cytologie réflexe"))))

# --- couverture 2026-12 (vague 28) ---
C(Carte("ist-u2-ure1", "162-08", "signes", "Urétrite masculine", "match", 2,
    "Associer chaque germe d’urétrite à son tableau typique.",
    ["Appariement"],
    ["Écoulement", "Méat"],
    "Germe",
    "Gonocoque : écoulement purulent abondant, brûlures mictionnelles intenses, dysurie franche, incubation courte. Chlamydia trachomatis : souvent pauci-symptomatique, écoulement clair, prurit canalaire. Mycoplasma genitalium : urétrite persistante. Les co-infections imposent de traiter les deux (ceftriaxone + doxycycline).",
    PILLY, saisie=appariement(("Gonocoque", "Pus abondant"), ("Chlamydia", "Pauci-symptomatique"), ("Mycoplasma genitalium", "Urétrite persistante"))))
C(Carte("ist-u2-cau1", "162-01", "germes", "IST selon l’expression clinique", "match", 3,
    "Associer chaque présentation d’IST à son germe.",
    ["Appariement"],
    ["Sexuel", "Génital"],
    "Expression",
    "Ulcérations génitales : syphilis, herpès, lymphogranulomatose vénérienne (adénopathie inguinale volumineuse, doxycycline 21 jours). Écoulement urétral : gonocoque, chlamydia. Cervicite et infection génitale haute chez la femme : chlamydia, gonocoque. Vaginite : Trichomonas.",
    PILLY, saisie=appariement(("Chancre induré indolore", "Treponema pallidum"), ("Vaginite à leucorrhées verdâtres", "Trichomonas"), ("Grosse adénopathie inguinale", "Chlamydia L1-L3"))))

# --- couverture 2026-12 (vague 29) ---
C(Carte("ist-w2-igb1", "162-12", "germes", "Infections génitales basses de la femme", "match", 2,
    "Associer chaque infection génitale basse à sa cause.",
    ["Appariement"],
    ["Leucorrhées", "Vagin"],
    "Étiologies",
    "Infections génitales basses : vaginose bactérienne (Gardnerella, odeur de poisson), candidose (leucorrhées blanches grumeleuses, prurit, brûlures), trichomonose (leucorrhées verdâtres spumeuses). Cervicite : chlamydia, gonocoque.",
    PILLY, saisie=appariement(("Vaginose", "Gardnerella"), ("Leucorrhées grumeleuses", "Candida"), ("Leucorrhées spumeuses verdâtres", "Trichomonas"), ("Cervicite", "Chlamydia"))))
C(Carte("ist-w2-exa1", "162-15", "biologie", "Examens dans les IST", "match", 3,
    "Associer chaque IST à l’examen diagnostique adapté.",
    ["Appariement"],
    ["Prélèvement", "IST"],
    "Diagnostic",
    "Urétrite : PCR gonocoque et chlamydia sur premier jet d’urine, culture avec antibiogramme du gonocoque (résistances croissantes) ; ± Mycoplasma genitalium si persistance. Ulcération : PCR HSV, sérologie syphilis (TPHA/VDRL), recherche directe du tréponème. Infection haute : PCR sur prélèvement vaginal. La PCR est plus sensible pour le diagnostic.",
    PILLY, saisie=appariement(("Urétrite", "PCR sur premier jet d’urine"), ("Gonocoque", "Culture avec antibiogramme"), ("Chancre", "Sérologie tréponémique"))))
C(Carte("ist-w2-ulc1", "162-05", "etiologies", "Ulcérations génitales", "multiple", 3,
    "Causes d’ulcération génitale ?",
    ["Herpès", "Syphilis", "Lymphogranulomatose vénérienne", "Maladie de Behçet"],
    ["Organes génitaux", "IST"],
    "Étiologies",
    "Ulcérations génitales infectieuses : herpès (première cause, vésicules douloureuses), syphilis (chancre induré indolore), lymphogranulomatose vénérienne, chancre mou, donovanose. Non infectieuses : maladie de Behçet, aphtose, toxidermie (érythème pigmenté fixe), traumatisme, cancer.",
    PILLY, saisie=multiple("+Herpès", "+Syphilis", "+Lymphogranulomatose vénérienne", "+Maladie de Behçet", "Vaginose bactérienne", "Candidose vulvo-vaginale")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("ist-x2-cha1", "162-07", "maladies", "Chancre syphilitique", "truefalse", 2,
    "Chancre de la syphilis primaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Génital", "Ulcération"],
    "Chancre",
    "Chancre de la syphilis primaire : ulcération unique, indolore, propre, à base indurée, avec adénopathie satellite ; incubation de 10 à 90 jours (≈ 3 semaines) ; guérit spontanément en quelques semaines.",
    PILLY, saisie=vrai_faux("V Indolore | Très douloureux", "V Base indurée | Base molle", "V Incubation 10 à 90 jours | Incubation 24 heures")))
C(Carte("ist-x2-fhc1", "162-11", "complications", "Syndrome de Fitz-Hugh-Curtis", "unique", 3,
    "Salpingite et douleur de l’hypochondre droit : diagnostic ?",
    ["Fitz-Hugh-Curtis"],
    ["Génital", "Femme"],
    "Périhépatite",
    "Syndrome de Fitz-Hugh-Curtis : périhépatite compliquant une infection génitale haute à Chlamydia (ou gonocoque), avec douleur de l’hypochondre droit, adhérences en « cordes de violon ».",
    CNGOF, saisie=unique("+Fitz-Hugh-Curtis", "Cholécystite aiguë", "Syndrome de Budd-Chiari", "Abcès hépatique amibien")))
C(Carte("ist-x2-tar1", "162-24", "signes", "Syphilis tertiaire", "multiple", 2,
    "Syphilis tardive : atteintes ?",
    ["Aortite", "Gommes", "Tabès"],
    ["Tréponème", "Évolution"],
    "Tertiaire",
    "Syphilis tertiaire : neurosyphilis (tabès, paralysie générale), atteinte cardiovasculaire (aortite, anévrisme, insuffisance aortique), gommes cutanées et osseuses.",
    PILLY, saisie=multiple("+Aortite", "+Gommes", "+Tabès", "Chancre génital", "Roséole")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("ist-y2-hpt1", "162-31", "prises-en-charge", "Traitement des condylomes", "multiple", 2,
    "Condylomes anogénitaux : traitements possibles ?",
    ["Cryothérapie", "Imiquimod", "Électrocoagulation"],
    ["Verrues", "Papillomavirus"],
    "Destruction",
    "Condylomes : traitements locaux (podophyllotoxine, imiquimod) ou destructeurs (cryothérapie à l’azote liquide, électrocoagulation, laser CO2, exérèse chirurgicale). Récidives fréquentes ; examen du partenaire, dépistage des autres IST, vaccination HPV préventive.",
    CEDEF, saisie=multiple("+Cryothérapie", "+Imiquimod", "+Électrocoagulation", "Antiviral oral au long cours", "Antibiothérapie")))
C(Carte("ist-y2-igh1", "162-17", "imagerie", "Explorations de l’infection génitale haute", "truefalse", 2,
    "Infection génitale haute : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pelvis", "Femme"],
    "Explorations",
    "Infection génitale haute : β-hCG pour éliminer une GEU, prélèvement vaginal (PCR Chlamydia, gonocoque, M. genitalium), échographie pelvienne pour rechercher un abcès tubo-ovarien. La cœlioscopie n’est plus systématique : réservée au doute diagnostique ou à l’échec du traitement.",
    CNGOF, saisie=vrai_faux("V β-hCG pour éliminer une GEU | β-hCG inutile chez la femme jeune", "V Échographie : abcès tubo-ovarien | Échographie : sans intérêt", "V Cœlioscopie si doute ou échec | Cœlioscopie d’emblée en routine")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("ist-a3-ct1", "162-20", "medicaments", "Chlamydia : traitement chez la femme enceinte", "unique", 2,
    "Chlamydia trachomatis chez une femme enceinte : traitement ?",
    ["Azithromycine"],
    ["Grossesse", "Chlamydia"],
    "Traitement",
    "Chlamydia trachomatis : doxycycline 100 mg × 2/j pendant 7 jours ; azithromycine en alternative, notamment pendant la grossesse ou si observance douteuse. Gonocoque : ceftriaxone 1 g dose unique. Mycoplasma genitalium : azithromycine 5 jours si souche sensible.",
    CNS, saisie=unique("+Azithromycine", "Doxycycline 7 jours", "Ciprofloxacine", "Métronidazole")))
C(Carte("ist-a3-mg1", "162-18", "germes", "IST : germe résistant à l’azithromycine", "unique", 3,
    "Urétrite persistante après traitement probabiliste : germe résistant à évoquer ?",
    ["Mycoplasma genitalium"],
    ["Urétrite", "Échec"],
    "Germe",
    "Traitement probabiliste après prélèvements d’une urétrite ou cervicite non compliquée : ceftriaxone 1 g dose unique associée à la doxycycline 100 mg × 2/j pendant 7 jours ; l’azithromycine n’est plus le choix habituel pour Chlamydia (résistances de Mycoplasma genitalium) ; contrôle selon l’évolution.",
    CNS, saisie=unique("+Mycoplasma genitalium", "Treponema pallidum", "Candida albicans", "Gardnerella vaginalis")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("ist-b3-hpv1", "162-30", "sante-publique", "HPV : vaccination", "unique", 1,
    "Vaccination contre les HPV en France : population cible ?",
    ["Filles et garçons de 11 à 14 ans"],
    ["Papillomavirus", "Prévention"],
    "Cible",
    "HPV 6 et 11 : condylomes acuminés, papillomatose laryngée ; HPV à haut risque (16, 18) : lésions intraépithéliales et cancers (col, anus, oropharynx). Vaccination de 11 à 14 ans pour tous (filles et garçons), rattrapage jusqu’à 26 ans révolus.",
    HAS_HPV, saisie=unique("+Filles et garçons de 11 à 14 ans", "Filles de 18 ans", "Femmes de 25 à 65 ans après un dépistage", "Garçons de 16 ans")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("ist-c3-sec1", "162-23", "signes", "Syphilis secondaire : manifestations", "multiple", 2,
    "Syphilis secondaire : manifestations possibles ?",
    ["Roséole du tronc", "Alopécie en clairières", "Uvéite"],
    ["Tréponème", "Éruption"],
    "Manifestations",
    "Syphilis secondaire (semaines à mois après le chancre) : roséole (macules rosées du tronc), syphilides papuleuses palmoplantaires, plaques muqueuses, alopécie en clairières, adénopathies, fébricule ; atteintes neurologiques (méningite, atteinte des nerfs crâniens) et oculaires (uvéite) possibles à tout stade : ponction lombaire et avis ophtalmologique si signes.",
    CNS, saisie=multiple("+Roséole du tronc", "+Alopécie en clairières", "+Uvéite", "Chancre douloureux induré", "Tabès")))
C(Carte("ist-c3-neur1", "162-23", "signes", "Syphilis : atteinte oculaire", "vrai_faux", 2,
    "Syphilis précoce et atteintes neurologiques ou oculaires : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tréponème", "Œil"],
    "Atteintes",
    "Neurosyphilis et syphilis oculaire peuvent survenir à tout stade, y compris précoce (méningite, paralysie des nerfs crâniens, uvéite, rétinite) ; tout signe neurologique ou oculaire impose ponction lombaire et examen ophtalmologique ; le traitement est alors la pénicilline G IV 14 jours.",
    CNS, saisie=vrai_faux("V Possibles dès la syphilis précoce | Réservées à la syphilis tertiaire", "V Uvéite possible | Œil respecté à ce stade", "F Traitement par une injection de benzathine | Traitement par pénicilline G IV")))
C(Carte("ist-c3-tpe1", "162-03", "prises-en-charge", "IST : traitement post-exposition", "unique", 2,
    "Rapport à risque de VIH il y a 24 h : mesure de prévention ?",
    ["Traitement post-exposition antirétroviral"],
    ["Rapport", "Urgence"],
    "Mesure",
    "Prévention des IST : préservatif (le plus efficace contre l’ensemble des IST), dépistage régulier selon l’exposition (CeGIDD gratuits), vaccinations (VHB, HPV, VHA selon exposition), PrEP (protège du VIH seulement), traitement post-exposition pour le VIH dans les 48 h (idéalement < 4 h) après évaluation aux urgences ou en CeGIDD ; doxy-PEP discutée chez certains HSH.",
    CNS, saisie=unique("+Traitement post-exposition antirétroviral", "Sérologie VIH à 6 mois puis attente", "Injection de benzathine-pénicilline", "Vaccination anti-VIH en urgence dans les 72 heures")))
C(Carte("ist-c3-cegidd1", "162-03", "sante-publique", "CeGIDD : missions", "multiple", 1,
    "CeGIDD : missions ?",
    ["Dépistage gratuit", "Vaccinations", "Prescription de PrEP"],
    ["Centre", "IST"],
    "Missions",
    "CeGIDD (centres gratuits d’information, de dépistage et de diagnostic) : dépistage gratuit et anonyme possible du VIH, des hépatites et des IST, traitement de certaines IST, vaccinations, prescription de PrEP et de TPE, contraception d’urgence ; ils participent à la prévention et à l’information.",
    CNS, saisie=multiple("+Dépistage gratuit", "+Vaccinations", "+Prescription de PrEP", "Chirurgie des condylomes géants", "Interruption volontaire de grossesse chirurgicale")))
C(Carte("ist-c3-koh1", "162-10", "biologie", "Vaginose : test à la potasse", "unique", 2,
    "Leucorrhées malodorantes, odeur accentuée par la potasse : diagnostic ?",
    ["Vaginose bactérienne"],
    ["Leucorrhées", "Odeur"],
    "Test",
    "Vaginose bactérienne : leucorrhées grisâtres, fluides, adhérentes, odeur de poisson pourri, test à la potasse (sniff test) positif, pH vaginal > 4,5, clue cells ; candidose : leucorrhées blanches caillebottées, prurit, brûlures ; trichomonase : leucorrhées verdâtres spumeuses ; cervicite à chlamydia ou gonocoque : col inflammatoire, saignant au contact, brûlures mictionnelles.",
    CNGOF, saisie=unique("+Vaginose bactérienne", "Candidose vulvovaginale", "Cervicite à chlamydia isolée", "Herpès génital récurrent")))
C(Carte("ist-c3-cerv1", "162-10", "signes", "Cervicite à chlamydia : signes", "multiple", 2,
    "Cervicite à chlamydia : signes possibles ?",
    ["Col saignant au contact", "Brûlures mictionnelles", "Forme asymptomatique"],
    ["Col", "Femme jeune"],
    "Signes",
    "Cervicite à Chlamydia trachomatis : souvent asymptomatique ; sinon leucorrhées, col inflammatoire saignant au contact, métrorragies post-coïtales, brûlures mictionnelles ; risque d’infection génitale haute et d’infertilité tubaire ; diagnostic par PCR sur auto-prélèvement vaginal.",
    CNGOF, saisie=multiple("+Col saignant au contact", "+Brûlures mictionnelles", "+Forme asymptomatique", "Leucorrhées caillebottées", "Fièvre élevée constante")))
C(Carte("ist-c3-cotest1", "162-19", "prises-en-charge", "Col 25-29 ans : rythme", "unique", 2,
    "Dépistage du col entre 25 et 29 ans : modalités ?",
    ["Cytologie, 2 à 1 an d’intervalle puis à 3 ans"],
    ["Col", "Cytologie"],
    "Modalités",
    "Dépistage du cancer du col (HAS) : de 25 à 29 ans, examen cytologique, les deux premiers à 1 an d’intervalle puis à 3 ans si normaux ; de 30 à 65 ans, test HPV-HR tous les 5 ans (3 ans après le dernier frottis normal) ; autoprélèvement vaginal possible chez les femmes non dépistées ; l’ancienne règle (frottis tous les 3 ans jusqu’à 65 ans) est abandonnée.",
    HAS_COL, saisie=unique("+Cytologie, 2 à 1 an d’intervalle puis à 3 ans", "Test HPV tous les 5 ans dès le premier examen", "Cytologie annuelle jusqu’à 30 ans", "Colposcopie tous les 3 ans dès 25 ans")))
C(Carte("ist-c3-auto1", "162-19", "prises-en-charge", "Col : autoprélèvement", "vrai_faux", 2,
    "Autoprélèvement vaginal dans le dépistage du col : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Col", "Dépistage"],
    "Autoprélèvement",
    "Autoprélèvement vaginal pour test HPV : proposé aux femmes de 30 à 65 ans non dépistées ou insuffisamment dépistées (relance par l’Assurance maladie) ; un test positif impose une cytologie réflexe sur prélèvement fait par un professionnel ; il n’est pas recommandé avant 30 ans.",
    HAS_COL, saisie=vrai_faux("V Proposé aux femmes non dépistées | Réservé aux femmes déjà bien suivies", "V Recherche d’HPV | Recherche de cellules anormales", "F Recommandé dès 25 ans | Non recommandé avant 30 ans")))
C(Carte("ist-c3-part1", "162-04", "prises-en-charge", "Partenaire : traitement épidémiologique", "unique", 2,
    "Partenaire récent d’un patient atteint de gonococcie : quand traiter ?",
    ["Sans attendre les résultats"],
    ["Partenaire", "Gonocoque"],
    "Moment",
    "Prise en charge des partenaires : informer le patient, notification aux partenaires récents (selon la période d’incubation), dépistage (PCR, sérologies) et traitement épidémiologique sans attendre les résultats pour gonocoque, chlamydia et syphilis précoce ; rapports protégés jusqu’à guérison des deux.",
    CNS, saisie=unique("+Sans attendre les résultats", "Seulement si les symptômes apparaissent", "Seulement si la PCR revient positive", "Après une sérologie à 3 mois")))
C(Carte("ist-c3-vhpv1", "162-22", "prises-en-charge", "HPV : rattrapage", "unique", 2,
    "Vaccination HPV de rattrapage : âge limite depuis 2025 ?",
    ["26 ans"],
    ["HPV", "Vaccin"],
    "Limite",
    "Vaccination HPV en France : filles et garçons de 11 à 14 ans (2 doses), rattrapage étendu jusqu’à 26 ans révolus (3 doses à partir de 15 ans), quel que soit le sexe ; ancienne règle : rattrapage jusqu’à 19 ans, et jusqu’à 26 ans chez les HSH ; campagne vaccinale en collège en 5e.",
    HAS_HPV, saisie=unique("+26 ans", "19 ans pour les filles et les garçons", "45 ans", "14 ans")))
C(Carte("ist-c3-coll1", "162-22", "sante-publique", "HPV : vaccination au collège", "vrai_faux", 1,
    "Vaccination HPV au collège : vrai ou faux ?",
    ["Vrai/Faux"],
    ["HPV", "Collège"],
    "Campagne",
    "Campagne de vaccination HPV au collège (depuis 2023, en 5e) : gratuite, filles et garçons, avec autorisation parentale ; vaccin nonavalent (Gardasil 9) ; deux doses espacées de 6 à 13 mois entre 11 et 14 ans.",
    HAS_HPV, saisie=vrai_faux("V Filles et garçons | Filles seulement", "V Gratuite | Payante en collège", "F Une dose unique | Deux doses espacées")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("ist-d3-mg1", "162-01", "germes", "Mycoplasma genitalium", "unique", 2,
    "Urétrite persistante après traitement probabiliste : germe à rechercher ?",
    ["Mycoplasma genitalium"],
    ["Urètre", "IST"],
    "Germe",
    "Causes des IST selon l’expression : urétrite et cervicite (gonocoque, Chlamydia trachomatis, Mycoplasma genitalium, Trichomonas) ; ulcérations génitales (herpès, syphilis, lymphogranulomatose vénérienne, chancre mou) ; infection génitale haute chez la femme ; Mycoplasma genitalium à rechercher en cas d’urétrite persistante, traité par azithromycine ou moxifloxacine ; LGV traitée par doxycycline 21 jours.",
    PILLY, saisie=unique("+Mycoplasma genitalium", "Neisseria gonorrhoeae résistant à la ceftriaxone", "Treponema pallidum", "Gardnerella vaginalis")))
C(Carte("ist-d3-igh1", "162-35", "complications", "IGH : séquelles", "multiple", 1,
    "Infection génitale haute : séquelles à long terme ?",
    ["Infertilité tubaire", "Grossesse extra-utérine", "Douleurs pelviennes chroniques"],
    ["Trompe", "Femme"],
    "Séquelles",
    "Conséquences à long terme des infections génitales hautes : infertilité tubaire, grossesse extra-utérine, douleurs pelviennes chroniques, récidives ; le dépistage de Chlamydia chez la femme jeune les prévient.",
    CNGOF, saisie=multiple("+Infertilité tubaire", "+Grossesse extra-utérine", "+Douleurs pelviennes chroniques", "Cancer de l’ovaire", "Cancer du col utérin")))
C(Carte("ist-d3-ure1", "162-08", "germes", "Urétrite : germes", "match", 1,
    "Tableau d’urétrite et germe probable : appariez.",
    ["Appariement"],
    ["Urètre", "Homme"],
    "Germes",
    "Urétrite à gonocoque : incubation courte (2-5 jours), écoulement purulent abondant, brûlures mictionnelles intenses, dysurie franche ; Chlamydia : incubation plus longue, écoulement clair discret, prurit canalaire, souvent asymptomatique ; Trichomonas : écoulement discret ; les co-infections imposent de traiter les deux : ceftriaxone + doxycycline.",
    PILLY, saisie=appariement(("Écoulement purulent abondant", "Gonocoque"), ("Prurit canalaire, écoulement clair", "Chlamydia"), ("Persistance après traitement", "Mycoplasma genitalium"))))
C(Carte("ist-d3-par1", "162-32", "germes", "IST parasitaires", "multiple", 1,
    "IST d’origine parasitaire ?",
    ["Trichomonase", "Phtiriase pubienne", "Gale"],
    ["IST", "Parasites"],
    "Parasites",
    "IST parasitaires : trichomonase (Trichomonas vaginalis : vaginite à leucorrhées verdâtres spumeuses, traitement par métronidazole du couple), phtiriase (poux du pubis), gale (Sarcoptes scabiei, transmission sexuelle possible).",
    PILLY, saisie=multiple("+Trichomonase", "+Phtiriase pubienne", "+Gale", "Candidose vulvovaginale", "Herpès génital")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("ist-e3-igh1", "162-11", "signes", "Infection génitale haute : signes", "multiple", 2,
    "Infection génitale haute : signes à l’examen gynécologique ?",
    ["Douleur à la mobilisation utérine", "Douleur annexielle provoquée", "Leucorrhées"],
    ["Pelvis", "Femme"],
    "Examen",
    "Infection génitale haute : douleurs pelviennes, fièvre inconstante, leucorrhées, métrorragies ; à l’examen : douleur à la mobilisation utérine, douleur annexielle provoquée, cervicite (glaire louche) ; formes compliquées : abcès tubo-ovarien, pelvipéritonite ; périhépatite (Fitz-Hugh-Curtis).",
    CNGOF, saisie=multiple("+Douleur à la mobilisation utérine", "+Douleur annexielle provoquée", "+Leucorrhées", "Utérus gravide de 20 SA", "Col normal sans douleur")))
C(Carte("ist-e3-syph2", "162-25", "signes", "Syphilis secondaire : peau", "multiple", 2,
    "Syphilis secondaire : manifestations cutanéo-muqueuses ?",
    ["Roséole", "Syphilides palmoplantaires", "Alopécie en clairières"],
    ["Peau", "Tréponème"],
    "Peau",
    "Syphilis secondaire : roséole (macules rosées du tronc), syphilides papuleuses (palmoplantaires, cuivrées, collerette de Biett), plaques muqueuses, alopécie en clairières ; signes généraux ; atteintes neurologiques précoces possibles (méningite, paralysie faciale, uvéite, surdité) : ponction lombaire si signes neurologiques.",
    CNS, saisie=multiple("+Roséole", "+Syphilides palmoplantaires", "+Alopécie en clairières", "Chancre induré unique", "Vésicules en bouquet")))
C(Carte("ist-e3-tric1", "162-33", "biologie", "Trichomonose : diagnostic", "unique", 2,
    "Trichomonas vaginalis : examen diagnostique de référence ?",
    ["Examen direct à l’état frais ou TAAN"],
    ["Vagin", "Parasite"],
    "Examen",
    "Diagnostic des IST : Chlamydia trachomatis et gonocoque : TAAN (PCR) sur 1er jet d’urine (homme) ou auto-prélèvement vaginal ; gonocoque : culture avec antibiogramme ; Trichomonas vaginalis : examen direct à l’état frais et TAAN ; Mycoplasma genitalium : TAAN avec recherche de résistance aux macrolides.",
    CNS, saisie=unique("+Examen direct à l’état frais ou TAAN", "Sérologie spécifique", "Hémocultures sur milieu enrichi", "Biopsie cervicale sous colposcopie en première intention")))
C(Carte("ist-e3-syt1", "162-24", "signes", "Syphilis tardive : neurologie", "multiple", 3,
    "Neurosyphilis tardive : formes cliniques ?",
    ["Tabès", "Paralysie générale", "Signe d’Argyll-Robertson"],
    ["Système nerveux", "Tréponème"],
    "Formes",
    "Syphilis tardive (tertiaire) : gommes (peau, os, muqueuses), aortite (anévrisme de l’aorte ascendante, insuffisance aortique), neurosyphilis tardive : tabès (ataxie, douleurs fulgurantes, signe d’Argyll-Robertson), paralysie générale (démence), atteintes méningovasculaires (AVC).",
    CNS, saisie=multiple("+Tabès", "+Paralysie générale", "+Signe d’Argyll-Robertson", "Roséole du tronc", "Chancre")))
C(Carte("ist-e3-uret1", "162-09", "signes", "Urétrite : écoulement", "match", 2,
    "Type d’urétrite et clinique : appariez.",
    ["Appariement"],
    ["Homme", "Urètre"],
    "Clinique",
    "Urétrites de l’homme : gonocoque (incubation courte 2-5 jours, écoulement purulent abondant, brûlures intenses), Chlamydia trachomatis (incubation plus longue, écoulement clair, souvent pauci- ou asymptomatique), Mycoplasma genitalium, Trichomonas vaginalis ; traitement probabiliste des deux principaux agents.",
    CNS, saisie=appariement(("Écoulement purulent abondant après 3 jours", "Gonocoque"), ("Écoulement clair discret", "Chlamydia trachomatis"), ("Résistance fréquente aux macrolides", "Mycoplasma genitalium"))))
C(Carte("ist-e3-igh2", "162-13", "etiologies", "Infection génitale haute : circonstances", "multiple", 2,
    "Infection génitale haute : circonstances favorisantes ?",
    ["Pose récente de DIU", "Post-partum", "IVG récente"],
    ["Pelvis", "Femme"],
    "Circonstances",
    "Infections génitales hautes : agents des IST (Chlamydia trachomatis, gonocoque, Mycoplasma genitalium) chez la femme jeune ; flore polymicrobienne (entérobactéries, anaérobies, streptocoques) après geste endo-utérin (pose de DIU, IVG, hystéroscopie), post-partum ou post-abortum.",
    CNGOF, saisie=multiple("+Pose récente de DIU", "+Post-partum", "+IVG récente", "Ménopause sans geste", "Ménopause")))
C(Carte("ist-e3-hpv1", "162-31", "prises-en-charge", "Condylomes : grossesse", "unique", 3,
    "Condylomes pendant la grossesse : traitement contre-indiqué ?",
    ["Podophyllotoxine"],
    ["Grossesse", "Papillomavirus"],
    "Contre-indication",
    "Traitement des condylomes : destruction (cryothérapie, électrocoagulation, laser), chirurgie, traitements locaux (imiquimod, podophyllotoxine, auto-appliqués) ; podophyllotoxine et imiquimod contre-indiqués pendant la grossesse (cryothérapie possible) ; récidives fréquentes ; examen du partenaire ; prévention par vaccination HPV.",
    CEDEF, saisie=unique("+Podophyllotoxine", "Cryothérapie", "Laser CO2", "Exérèse chirurgicale")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("ist-f3-gon1", "162-18", "prises-en-charge", "Gonococcie : dose de ceftriaxone", "unique", 2,
    "Urétrite gonococcique non compliquée : dose de ceftriaxone ?",
    ["1 g en dose unique"],
    ["IST", "Urètre"],
    "Dose",
    "Traitement probabiliste d’une urétrite ou cervicite non compliquée : ceftriaxone 1 g IM ou IV dose unique (gonocoque) + doxycycline 100 mg × 2/j pendant 7 jours (Chlamydia) ; dépistage VIH, syphilis, hépatites ; traitement des partenaires ; rapports protégés 7 jours ; échec : rechercher Mycoplasma genitalium (azithromycine ou moxifloxacine selon résistance).",
    CNS, saisie=unique("+1 g en dose unique", "250 mg pendant 10 jours", "2 g par jour pendant 14 jours", "500 mg un jour sur deux")))
C(Carte("ist-f3-syph1", "162-28", "biologie", "Syphilis : suivi sérologique", "unique", 3,
    "Syphilis traitée : marqueur de suivi de l’efficacité ?",
    ["VDRL quantitatif"],
    ["IST", "Tréponème"],
    "Suivi",
    "Syphilis primaire : benzathine-pénicilline G 2,4 MUI IM dose unique (doxycycline 14 jours si allergie) ; réaction d’Herxheimer possible ; suivi : test non tréponémique quantitatif (VDRL/RPR) à 3, 6, 12 mois : décroissance d’au moins 4 fois (2 dilutions) à 6 mois attendue ; le test tréponémique reste positif ; traitement et dépistage des partenaires.",
    CNS, saisie=unique("+VDRL quantitatif", "TPHA", "Sérologie VIH", "Recherche directe au microscope")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("ist-g3-hpv1", "162-30", "prises-en-charge", "Condylomes : traitement", "multiple", 2,
    "Condylomes anogénitaux : traitements possibles ?",
    ["Cryothérapie", "Imiquimod", "Podophyllotoxine"],
    ["HPV", "Peau"],
    "Traitement",
    "Condylomes (HPV 6 et 11) : traitements locaux : cryothérapie, imiquimod, podophyllotoxine, électrocoagulation ou laser ; récidives fréquentes ; dépister les autres IST, examiner le partenaire ; prévention : vaccination HPV (filles et garçons 11-14 ans, rattrapage jusqu’à 26 ans) ; HPV 16 et 18 : cancers.",
    CEDEF, saisie=multiple("+Cryothérapie", "+Imiquimod", "+Podophyllotoxine", "Aciclovir oral", "Fluconazole")))
C(Carte("ist-g3-syph1", "162-20", "prises-en-charge", "Syphilis précoce : traitement", "unique", 2,
    "Syphilis précoce : traitement de référence ?",
    ["Benzathine benzylpénicilline IM unique"],
    ["IST", "Syphilis"],
    "Traitement",
    "Syphilis précoce (primaire, secondaire, latente < 1 an) : benzathine benzylpénicilline 2,4 MUI en une injection IM ; tardive : 3 injections hebdomadaires ; neurosyphilis : pénicilline G IV ; allergie : doxycycline 14 jours (sauf grossesse) ; réaction d’Herxheimer possible.",
    CNS, saisie=unique("+Benzathine benzylpénicilline IM unique", "Ceftriaxone 1 g en dose unique", "Azithromycine 1 g dose unique", "Doxycycline 7 jours d’emblée en première intention")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("ist-i3-vag1", "162-10", "maladies", "Infections vaginales : orientation", "match", 2,
    "Associer chaque infection génitale basse à son signe",
    ["Appariement"],
    ["Vagin", "Pertes"],
    "Orientation",
    "Vaginose bactérienne : leucorrhées grisâtres malodorantes, test à la potasse positif, pH vaginal > 4,5, clue cells ; candidose : leucorrhées blanches caillebottées, prurit ; trichomonase : leucorrhées verdâtres spumeuses ; cervicite à Chlamydia trachomatis : souvent asymptomatique, sinon leucorrhées anormales, risque d’infection génitale haute, diagnostic par PCR sur auto-prélèvement vaginal.",
    CNGOF, saisie=appariement(("Vaginose bactérienne", "Test à la potasse positif"), ("Candidose", "Leucorrhées blanches caillebottées"), ("Trichomonase", "Leucorrhées verdâtres spumeuses"), ("Chlamydia", "PCR sur auto-prélèvement"))))

# --- couverture 2026-12 (vague 42) ---
C(Carte("ist-ov2-igh1", "162-35", "complications", "IGH : séquelle à éliminer en urgence", "unique", 3,
    "Antécédent de salpingite, retard de règles, douleur pelvienne : diagnostic à éliminer ?",
    ["Grossesse extra-utérine"],
    ["Trompe", "Urgence"],
    "Séquelle",
    "Une infection génitale haute expose à long terme à l’infertilité tubaire, à la grossesse extra-utérine (risque multiplié), aux douleurs pelviennes chroniques et aux récidives ; devant un retard de règles avec douleur pelvienne, doser les β-hCG et faire une échographie pelvienne.",
    CNGOF, saisie=unique("+Grossesse extra-utérine", "Endométriose", "Kyste ovarien fonctionnel", "Torsion d’annexe")))
C(Carte("ist-j3-hsv1", "162-06", "signes", "Herpès génital : aspect", "truefalse", 1,
    "Herpès génital : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Muqueuse", "Vésicule"],
    "Herpès",
    "Herpès génital : vésicules groupées en bouquet sur fond érythémateux, rapidement remplacées par des érosions polycycliques douloureuses ; récurrences plus discrètes précédées de prodromes ; diagnostic par PCR.",
    PILLY, saisie=vrai_faux("V Vésicules groupées en bouquet | Vésicule unique indolore", "V Érosions polycycliques douloureuses | Ulcération indolore à base indurée", "F Diagnostic par sérologie de première intention | Diagnostic par PCR")))
C(Carte("ist-j3-chan1", "162-07", "signes", "Chancre syphilitique", "truefalse", 1,
    "Ulcération génitale de la syphilis primaire, délai et évolution : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Muqueuse", "Ulcération"],
    "Chancre",
    "Chancre de la syphilis primaire : ulcération unique, indolore, propre, à base indurée, avec adénopathie satellite ; apparaît environ 3 semaines après le contact ; guérit spontanément en quelques semaines.",
    PILLY, saisie=vrai_faux("V Apparaît environ 3 semaines après le contact | Apparaît 2 jours après le contact", "V Guérit spontanément en quelques semaines | Persiste des années sans traitement", "F Ulcération très douloureuse | Ulcération indolore")))
C(Carte("ist-j3-exp1", "162-01", "etiologies", "IST selon l’expression clinique", "match", 3,
    "Associer chaque présentation à l’IST en cause",
    ["Appariement"],
    ["Sexe", "Infection"],
    "IST",
    "Ulcérations génitales : syphilis, herpès, lymphogranulomatose vénérienne (adénopathie inguinale volumineuse, LGV traitée par doxycycline 21 jours) ; urétrite et cervicite : gonocoque (traité par ceftriaxone), Chlamydia (traité par doxycycline ou azithromycine), Mycoplasma genitalium ; infection génitale haute chez la femme.",
    PILLY, saisie=appariement(("Adénopathie inguinale volumineuse", "Lymphogranulomatose vénérienne"), ("Chancre induré indolore", "Syphilis"), ("Urétrite purulente", "Gonocoque"), ("Vésicules douloureuses en bouquet", "Herpès"))))
C(Carte("ist-j3-par1", "162-32", "germes", "IST parasitaires", "match", 2,
    "Associer chaque parasite à son expression ou son traitement",
    ["Appariement"],
    ["Sexe", "Parasite"],
    "Parasites",
    "IST parasitaires : protozoaire Trichomonas vaginalis (vaginite à leucorrhées verdâtres spumeuses, traitement par métronidazole du couple) ; Pthirus pubis (phtiriase pubienne, prurit, lentes) ; gale (transmission sexuelle possible, sillons, prurit nocturne).",
    PILLY, saisie=appariement(("Trichomonas vaginalis", "Leucorrhées verdâtres spumeuses"), ("Pthirus pubis", "Lentes sur les poils pubiens"), ("Sarcoptes scabiei", "Sillons et prurit nocturne"))))

# --- couverture 2026-12 (vague 44) ---
C(Carte("ist-l3-atb1", "162-20", "medicaments", "IST : antibiotiques", "match", 2,
    "Associer chaque IST documentée à son traitement",
    ["Appariement"],
    ["IST", "Antibiotique"],
    "Traitement",
    "Gonocoque : ceftriaxone 1 g dose unique ; Chlamydia trachomatis : doxycycline 100 mg × 2/j pendant 7 jours (azithromycine si grossesse ou observance douteuse) ; Mycoplasma genitalium : azithromycine 5 jours si souche sensible ; syphilis précoce : benzathine benzylpénicilline 2,4 MUI en une injection IM (tardive : 3 injections hebdomadaires), réaction d’Herxheimer possible.",
    PILLY, saisie=appariement(("Gonocoque", "Ceftriaxone dose unique"), ("Chlamydia", "Doxycycline 7 jours"), ("Mycoplasma genitalium sensible", "Azithromycine 5 jours"), ("Syphilis tardive", "3 injections hebdomadaires"))))
C(Carte("ist-l3-syp1", "162-28", "prises-en-charge", "Syphilis primaire : traitement et suivi", "truefalse", 2,
    "Traitement et suivi de la syphilis primaire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Chancre", "Pénicilline"],
    "Suivi",
    "Syphilis précoce : benzathine-pénicilline G 2,4 MUI IM dose unique (désensibilisation chez la femme enceinte allergique) ; prévenir la réaction de Jarisch-Herxheimer ; suivi par test non tréponémique quantitatif (VDRL/RPR) : décroissance d’au moins 4 fois (2 dilutions) à 6 mois attendue ; le test tréponémique reste positif (cicatrice sérologique).",
    PILLY, saisie=vrai_faux("V Suivi par test non tréponémique quantitatif | Suivi par test tréponémique", "V Décroissance d’au moins 4 fois à 6 mois | Négativation à 1 mois", "F Test tréponémique négativé après traitement | Test tréponémique positif après traitement")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("ist-m3-pro1", "162-18", "medicaments", "IST : traitement probabiliste", "truefalse", 2,
    "Traitement probabiliste d’une urétrite : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Urètre", "IST"],
    "Probabiliste",
    "Traitement probabiliste après prélèvements d’une urétrite ou d’une cervicite non compliquée : ceftriaxone 1 g dose unique (gonocoque) associée à la doxycycline 100 mg deux fois par jour pendant 7 jours (Chlamydia) ; l’azithromycine n’est plus le choix habituel pour Chlamydia (résistances de Mycoplasma genitalium) ; rapports protégés 7 jours, dépistage des autres IST, traitement des partenaires, contrôle selon l’évolution.",
    PILLY, saisie=vrai_faux("V Ceftriaxone et doxycycline | Amoxicilline et métronidazole", "V Doxycycline 7 jours | Doxycycline 1 jour", "F Azithromycine de choix pour Chlamydia | Azithromycine n’est plus le choix habituel")))
C(Carte("ist-m3-hpv1", "162-30", "maladies", "HPV : manifestations", "truefalse", 2,
    "Infections à HPV : vrai ou faux ?",
    ["Vrai/Faux"],
    ["HPV", "Verrues"],
    "HPV",
    "Manifestations liées au HPV : condylomes anogénitaux (HPV à bas risque 6 et 11 ; traitements locaux, récidives fréquentes, examiner le partenaire), lésions intraépithéliales et cancers du col, de l’anus, de l’oropharynx (HPV à haut risque 16 et 18), papillomatose laryngée ; vaccination de 11 à 14 ans pour tous (filles et garçons), rattrapage jusqu’à 26 ans.",
    HAS_HPV, saisie=vrai_faux("V Vaccination de 11 à 14 ans, filles et garçons | Vaccination des filles seulement", "V Condylomes : récidives fréquentes | Condylomes : guérison définitive après un traitement", "F Condylomes liés aux HPV 16 et 18 | Condylomes liés aux HPV 6 et 11")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("ist-ov2-igh2", "162-35", "complications", "IGH : risque d’infertilité tubaire", "unique", 3,
    "Infection génitale haute : facteur majorant le risque d’infertilité tubaire ?",
    ["Répétition des épisodes"],
    ["Trompe", "Fertilité"],
    "Risque",
    "Le risque d’infertilité tubaire augmente avec le nombre d’épisodes d’infection génitale haute (environ 10 % après un épisode, 40 % après trois) et avec le retard thérapeutique ; d’où le dépistage de Chlamydia chez la femme jeune, le traitement du partenaire et le préservatif.",
    CNGOF, saisie=unique("+Répétition des épisodes", "Contraception orale", "Utilisation du préservatif", "Antécédent de césarienne")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("ist-o3-prob1", "162-18", "medicaments", "IST : traitement probabiliste", "truefalse", 2,
    "Urétrite ou cervicite : traitement probabiliste, vrai ou faux ?",
    ["Vrai/Faux"],
    ["IST", "Antibiotiques"],
    "Probabiliste",
    "Traitement probabiliste après prélèvements d’une urétrite ou d’une cervicite non compliquée : ceftriaxone 1 g dose unique (gonocoque) associée à la doxycycline 100 mg deux fois par jour pendant 7 jours (Chlamydia) ; traitement des partenaires, rapports protégés 7 jours, dépistage VIH, VHB, syphilis ; contrôle selon l’évolution ; résistances de Mycoplasma genitalium aux macrolides.",
    PILLY, saisie=vrai_faux("V Ceftriaxone 1 g dose unique | Ceftriaxone 7 jours", "V Doxycycline 7 jours | Doxycycline dose unique", "F Partenaires non traités | Partenaires traités")))

# --- couverture 2026-12 (vague 48) ---
C(Carte("ist-p3-seq1", "162-35", "complications", "IGH : séquelles et prévention", "truefalse", 2,
    "Infections génitales hautes : séquelles et prévention, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pelvis", "Fertilité"],
    "Séquelles",
    "Conséquences à long terme des infections génitales hautes : infertilité tubaire, grossesse extra-utérine, douleurs pelviennes chroniques, récidives ; le risque augmente avec le nombre d’épisodes ; le dépistage de Chlamydia trachomatis chez la femme jeune les prévient.",
    HAS_CT, saisie=vrai_faux("V Risque majoré par le nombre d’épisodes | Risque indépendant du nombre d’épisodes", "V Dépistage de Chlamydia chez la femme jeune préventif | Dépistage de Chlamydia sans intérêt préventif", "V Grossesse extra-utérine possible | Aucun risque de grossesse extra-utérine")))

# --- couverture 2026-12 (vague 49) ---
C(Carte("ist-q3-rap1", "162-18", "prises-en-charge", "Urétrite : rapports protégés", "unique", 2,
    "Urétrite ou cervicite traitée : durée des rapports protégés ?",
    ["7 jours"],
    ["Sexualité", "Prévention"],
    "Prévention",
    "Urétrite ou cervicite non compliquée : traitement probabiliste par ceftriaxone 1 g IM associée à la doxycycline 100 mg deux fois par jour pendant 7 jours ; rapports protégés 7 jours ; traitement et dépistage du ou des partenaires ; dépistage des autres IST ; contrôle selon l’évolution.",
    CNS, saisie=unique("+7 jours", "48 heures", "1 mois", "3 mois")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("ist-u3-syp1", "162-02", "sante-publique", "IST : population exposée", "unique", 2,
    "Syphilis en France : population la plus touchée ?",
    ["Hommes ayant des rapports avec des hommes"],
    ["IST", "Épidémiologie"],
    "Population",
    "Épidémiologie des IST : Chlamydia, IST bactérienne la plus fréquente (jeunes femmes, souvent asymptomatique) ; gonococcie et syphilis en hausse, surtout chez les hommes ayant des rapports sexuels avec des hommes ; facteurs de risque : partenaires multiples, rapports non protégés, antécédent d’IST.",
    SPF, saisie=unique("+Hommes ayant des rapports avec des hommes", "Femmes de plus de 60 ans", "Nourrissons", "Personnes sans aucune activité sexuelle déclarée")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("ist-ov1-tp", "162-05", "germes", "Ulcération génitale indolore", "unique", 3,
    "Ulcération génitale unique, indolore, à base indurée, adénopathie satellite : germe ?",
    ["Treponema pallidum"],
    ["Chancre", "VDRL"],
    "Indolore",
    "Syphilis primaire : chancre unique, indolore, induré, propre, avec adénopathie satellite, environ 3 semaines après le contact ; diagnostic par PCR ou examen direct du chancre et sérologie (test tréponémique confirmé par VDRL quantitatif) ; traitement par benzathine-benzylpénicilline 2,4 MUI en une injection IM ; l’herpès donne des ulcérations multiples douloureuses précédées de vésicules.",
    PILLY, saisie=unique("+Treponema pallidum", "Herpès simplex virus 2", "Haemophilus ducreyi", "Chlamydia trachomatis")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("ist-ov4-gono1", "162-09", "germes", "Urétrite purulente : gonocoque", "unique", 5,
    "Écoulement urétral purulent abondant {2-5} jours après un rapport : germe ?",
    ["Gonocoque"],
    ["Incubation", "Écoulement"],
    "Incubation courte",
    "Urétrite à gonocoque : incubation courte (2 à 7 jours), écoulement purulent abondant, brûlures mictionnelles ; Chlamydia trachomatis : incubation plus longue, écoulement clair discret ou absent, prurit canalaire. Diagnostic : PCR gonocoque et Chlamydia sur le premier jet urinaire, culture avec antibiogramme du prélèvement urétral ; traitement probabiliste : ceftriaxone 1 g en dose unique et doxycycline 7 jours.",
    PILLY, saisie=unique("+Gonocoque", "Chlamydia trachomatis", "Mycoplasma genitalium", "Trichomonas vaginalis")))
C(Carte("ist-ov4-cerv1", "162-10", "signes", "Cervicite : reconnaissance", "unique", 5,
    "Métrorragies post-coïtales, col saignant au contact, leucorrhées : diagnostic ?",
    ["Cervicite"],
    ["Col", "Saignement"],
    "Col inflammatoire",
    "Cervicite (infection génitale basse du col) : leucorrhées, col inflammatoire saignant au contact, métrorragies post-coïtales, souvent asymptomatique ; surtout Chlamydia trachomatis, gonocoque, Mycoplasma genitalium. Fièvre, douleur à la mobilisation utérine ou annexielle : infection génitale haute. Vaginose : leucorrhées grisâtres malodorantes avec col normal.",
    CNGOF, saisie=unique("+Cervicite", "Vaginose bactérienne", "Candidose vulvovaginale", "Infection génitale haute")))
C(Carte("ist-ov4-dep1", "162-33", "biologie", "Dépistage de Chlamydia chez la jeune femme", "unique", 5,
    "Femme de {15-25} ans, sexuellement active : dépistage d’IST à proposer ?",
    ["PCR sur auto-prélèvement vaginal"],
    ["Chlamydia", "15-25 ans"],
    "Jeune femme",
    "HAS 2018 : dépistage systématique de Chlamydia trachomatis (avec le gonocoque en PCR duplex) chez les femmes sexuellement actives de 15 à 25 ans, par PCR sur auto-prélèvement vaginal, à refaire chaque année si rapports non protégés avec un nouveau partenaire. La sérologie n’a pas de place ; le dépistage du cancer du col commence à 25 ans.",
    HAS_CT, saisie=unique("+PCR sur auto-prélèvement vaginal", "Sérologie Chlamydia", "Frottis cervico-utérin de dépistage", "Test HPV")))
C(Carte("ist-ov4-syp2", "162-23", "maladies", "Syphilis secondaire : reconnaissance", "unique", 4,
    "Papules palmoplantaires cuivrées, plaques buccales, chancre récent : stade ?",
    ["Stade secondaire"],
    ["Peau", "Muqueuses"],
    "Lésions palmoplantaires",
    "Syphilis secondaire (semaines à mois après le chancre) : roséole du tronc, syphilides papuleuses palmoplantaires cuivrées à collerette, plaques muqueuses contagieuses, alopécie en clairières, polyadénopathies, atteintes neurologiques ou oculaires possibles. Tests tréponémique et VDRL positifs. Traitement : benzathine-pénicilline G 2,4 MUI IM en une injection (syphilis précoce).",
    PILLY, saisie=unique("+Stade secondaire", "Stade primaire", "Stade tertiaire", "Syphilis latente précoce")))
C(Carte("ist-ov4-hsv1", "162-06", "maladies", "Herpès génital : reconnaissance", "unique", 4,
    "Vésicules {péniennes|vulvaires} douloureuses en bouquet, puis érosions : diagnostic ?",
    ["Herpès génital"],
    ["Vésicules", "Douleur"],
    "Bouquet",
    "Herpès génital (HSV-2 surtout, HSV-1 de plus en plus) : vésicules en bouquet sur base érythémateuse, douloureuses, évoluant en érosions polycycliques puis croûtes ; primo-infection bruyante (fièvre, adénopathies), récurrences précédées de prodromes. Première cause d’ulcération génitale en France ; PCR sur écouvillonnage ; traitement : valaciclovir.",
    PILLY, saisie=unique("+Herpès génital", "Syphilis primaire", "Maladie de Behçet", "Candidose génitale")))
C(Carte("ist-ov4-sero1", "162-27", "biologie", "Cicatrice sérologique de syphilis", "unique", 7,
    "Syphilis ancienne traitée, test tréponémique positif, VDRL négatif : interprétation ?",
    ["Cicatrice sérologique"],
    ["Tréponème", "Suivi"],
    "VDRL négatif",
    "Le test tréponémique (TPHA, EIA) reste positif à vie après une syphilis, même traitée ; seul le VDRL quantitatif, qui baisse d’au moins 4 fois ou se négative après un traitement efficace, sert au suivi. Test tréponémique positif et VDRL négatif chez un patient traité : cicatrice sérologique ; une remontée du VDRL fait évoquer une réinfection.",
    PILLY, saisie=unique("+Cicatrice sérologique", "Réinfection récente", "Faux positif biologique", "Échec du traitement")))
C(Carte("ist-ov4-igh1", "162-11", "maladies", "Infection génitale haute : reconnaissance", "unique", 4,
    "DIU récent, fièvre, douleur à la mobilisation utérine : diagnostic ?",
    ["Infection génitale haute"],
    ["Geste endo-utérin", "Pelvis"],
    "Mobilisation utérine",
    "Infection génitale haute (endométrite, salpingite) : douleurs pelviennes, douleur à la mobilisation utérine ou annexielle, leucorrhées, fièvre inconstante ; favorisée par un geste endo-utérin (pose de DIU, IVG, hystéroscopie), le post-partum et les IST. Toujours doser les hCG (grossesse extra-utérine) ; PCR Chlamydia et gonocoque, échographie pelvienne ; traitement : ceftriaxone, doxycycline et métronidazole.",
    CNGOF, saisie=unique("+Infection génitale haute", "Grossesse extra-utérine", "Appendicite aiguë", "Pyélonéphrite aiguë")))
C(Carte("ist-ov4-prep1", "162-03", "prises-en-charge", "PrEP du VIH : indication", "unique", 5,
    "Rapports sans préservatif, partenaires multiples, VIH négatif : prévention à proposer ?",
    ["PrEP du VIH"],
    ["Pré-exposition", "Suivi trimestriel"],
    "Avant l’exposition",
    "PrEP (prophylaxie pré-exposition par ténofovir disoproxil et emtricitabine, en continu ou à la demande) : proposée aux personnes à haut risque d’acquisition du VIH (rapports sans préservatif, partenaires multiples, IST récente), avec dépistage du VIH et des IST tous les 3 mois et surveillance rénale. Le traitement post-exposition concerne un rapport à risque datant de moins de 48 heures.",
    CNS, saisie=unique("+PrEP du VIH", "Traitement post-exposition au VIH", "Dépistage VIH annuel", "Sérologie VIH si symptômes")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-162-01", "162-04", "sante-publique", "Partenaires et IST", "unique", 6,
    "Que désigne le traitement accéléré du partenaire d’IST ?",
    ["Remis par le patient"],
    ["Sans consultation préalable", "Chlamydia"],
    "Santé publique",
    "Autorisé en France pour certaines IST bactériennes.",
    ("HAS-CNS · Recommandations de prise en charge des IST (2024)", "https://www.has-sante.fr"), saisie=unique("+Remis par le patient", "Dose doublée", "Perfusion rapide", "Vaccin d’urgence")))
C(Carte("v70-162-02", "162-27", "biologie", "Syphilis", "unique", 7,
    "Chancre d’une semaine, sérologies négatives : comment prouver la syphilis ?",
    ["PCR de la lésion"],
    ["Fenêtre sérologique", "Prélèvement local"],
    "Biologie",
    "Tréponémique positif vers J7-J10 du chancre.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+PCR de la lésion", "Myéloculture", "Coproculture", "Test à la tuberculine")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-162-03", "162-04", "prises-en-charge", "IST", "unique", 6,
    "Chlamydia : jusqu’où remonter pour prévenir les partenaires ?",
    ["6 mois"],
    ["Notification", "Souvent asymptomatique"],
    "Délai",
    "Gonocoque symptomatique : 2 mois.",
    ("HAS-CNS · Recommandations de prise en charge des IST (2024)", "https://www.has-sante.fr"), saisie=unique("+6 mois", "48 heures", "10 ans", "7 jours")))
C(Carte("v70-162-04", "162-22", "medicaments", "IST", "unique", 7,
    "Prévention de la syphilis après un rapport à risque : quel antibiotique est proposé ?",
    ["Doxycycline"],
    ["200 mg dans les 72 heures", "HSH à haut risque"],
    "Antibiothérapie",
    "Peu efficace sur le gonocoque, à réserver aux cas ciblés.",
    ("HAS · Vaccination HPV, rattrapage jusqu’à 26 ans (2025)", "https://www.has-sante.fr"), saisie=unique("+Doxycycline", "Amoxicilline", "Ciprofloxacine", "Azithromycine")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-162-05", "162-04", "sante-publique", "IST", "unique", 7,
    "Syphilis primaire : jusqu’où remonter pour prévenir les partenaires ?",
    ["3 mois"],
    ["Incubation de trois semaines environ", "Dépister et traiter"],
    "Délai",
    "Secondaire : 6 mois ; latente précoce : 1 an.",
    ("HAS-CNS · Recommandations de prise en charge des IST (2024)", "https://www.has-sante.fr"), saisie=unique("+3 mois", "24 heures", "2 ans", "10 ans")))
C(Carte("v70-162-06", "162-08", "signes", "IST", "unique", 7,
    "Urétrite gonococcique : quelle durée d’incubation ?",
    ["2 à 7 jours"],
    ["Après rapport non protégé", "Brûlures vives"],
    "Repère",
    "Chlamydia : 1 à 3 semaines.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+2 à 7 jours", "1 heure", "3 mois", "20 à 30 jours")))
C(Carte("v70-162-07", "162-08", "complications", "IST", "unique", 7,
    "Urétrite non traitée de l’homme : quelle complication génitale ?",
    ["Orchi-épididymite"],
    ["Bourse chaude et douloureuse", "Fièvre"],
    "Repère",
    "Sténose urétrale à distance.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Orchi-épididymite", "Varicocèle", "Hydrocèle congénitale", "Cryptorchidie")))
C(Carte("v70-162-08", "162-08", "sante-publique", "IST", "unique", 7,
    "Urétrite : que prélever pour l’amplification génique ?",
    ["Premier jet d’urine"],
    ["Vessie pleine depuis deux heures", "PCR"],
    "Santé publique",
    "Ajouter prélèvement anal et pharyngé selon les pratiques.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Premier jet d’urine", "Milieu de jet", "Sang veineux", "Recueil de 24 heures")))
C(Carte("v70-162-09", "162-23", "signes", "IST", "unique", 7,
    "Syphilis secondaire : quel aspect des cheveux ?",
    ["Clairières irrégulières"],
    ["Alopécie en mottes", "Aussi les sourcils"],
    "Sémiologie",
    "Repousse après traitement.",
    ("CEDEF · Collège des enseignants de dermatologie, référentiel", "https://www.sfdermato.org"), saisie=unique("+Clairières irrégulières", "Plaque lisse unique", "Chute totale", "Cheveux blanchis")))
C(Carte("v70-162-10", "162-28", "medicaments", "IST", "unique", 7,
    "Pénicilline G retard : combien d’injections pour une syphilis tardive ?",
    ["3"],
    ["Une par semaine", "Plus d’un an ou date inconnue"],
    "Nombre",
    "Syphilis précoce : une seule.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+3", "1", "6", "10")))
C(Carte("v70-162-11", "162-28", "medicaments", "IST", "unique", 7,
    "Réaction de Jarisch-Herxheimer : quel traitement ?",
    ["Paracétamol"],
    ["Lyse des tréponèmes", "Dure moins de 24 heures"],
    "Repère",
    "N’est pas une allergie.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Paracétamol", "Adrénaline", "Arrêt de la pénicilline", "Vancomycine")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-162-12", "162-01", "signes", "IST", "unique", 7,
    "IST : quel germe donne des adénopathies inguinales fistulisées en pomme d’arrosoir ?",
    ["Chlamydia trachomatis L"],
    ["Homme ayant des relations masculines", "Rectite"],
    "Microbiologie",
    "Doxycycline 21 jours.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Chlamydia trachomatis L", "Gonocoque", "HPV", "Trichomonas")))
C(Carte("v70-162-13", "162-05", "maladies", "IST", "unique", 7,
    "Ulcération génitale unique et chronique à 70 ans : quel diagnostic écarter ?",
    ["Carcinome épidermoïde"],
    ["Biopsie", "Lichen scléreux préexistant"],
    "Repère",
    "Base indurée, saignement au contact.",
    ("CEDEF · Collège des enseignants de dermatologie, référentiel", "https://www.sfdermato.org"), saisie=unique("+Carcinome épidermoïde", "Herpès", "Gale", "Folliculite")))
C(Carte("v70-162-14", "162-07", "signes", "IST", "unique", 7,
    "Chancre syphilitique non traité : en combien de temps disparaît-il ?",
    ["3 à 6 semaines"],
    ["Spontanément", "Fausse guérison"],
    "Durée",
    "Phase secondaire ensuite.",
    ("CEDEF · Collège des enseignants de dermatologie, référentiel", "https://www.sfdermato.org"), saisie=unique("+3 à 6 semaines", "2 jours", "1 an", "6 mois")))
C(Carte("v70-162-15", "162-12", "biologie", "IST", "unique", 7,
    "Vaginose bactérienne : quels quatre critères ?",
    ["Amsel"],
    ["pH > 4,5", "Clue cells"],
    "Évaluation",
    "Test à la potasse : odeur de poisson.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Amsel", "Duke", "Jones", "Light")))
C(Carte("v70-162-16", "162-15", "biologie", "IST", "unique", 7,
    "Ulcération génitale douloureuse avec vésicules : quel examen ?",
    ["PCR herpès"],
    ["Bouquet, érosions", "Écouvillon de lésion fraîche"],
    "Exploration",
    "Sérologie syphilis associée.",
    ("HAS-CNS · Recommandations de prise en charge des IST (2024)", "https://www.has-sante.fr"), saisie=unique("+PCR herpès", "Culture de champignon", "Sérologie HSV seule", "Prick-test")))
C(Carte("v70-162-17", "162-24", "signes", "Syphilis", "unique", 7,
    "Pupille qui accommode sans réagir à la lumière : quel signe ?",
    ["Argyll-Robertson"],
    ["Myosis bilatéral", "Neurosyphilis tardive"],
    "Sémiologie",
    "Ponction lombaire.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Argyll-Robertson", "Marcus Gunn", "Horner", "Adie")))
C(Carte("v70-162-18", "162-25", "signes", "Syphilis", "unique", 7,
    "Syphilides papuleuses : quelle zone, si atteinte, oriente fortement ?",
    ["Paumes et plantes"],
    ["Collerette de Biett", "Pas de prurit"],
    "Sémiologie",
    "VDRL et TPHA très positifs.",
    ("HAS-CNS · Recommandations de prise en charge des IST (2024)", "https://www.has-sante.fr"), saisie=unique("+Paumes et plantes", "Cuir chevelu", "Genoux", "Nuque")))
C(Carte("v70-162-19", "162-27", "biologie", "IST", "unique", 7,
    "Syphilis : quelle baisse du VDRL signe le succès du traitement ?",
    ["Division par 4"],
    ["Deux dilutions", "À 6 mois"],
    "Biologie",
    "Remontée par 4 : recontamination.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Division par 4", "Division par 1,5", "Aucune", "Division par 100")))
C(Carte("v70-162-20", "162-31", "medicaments", "HPV", "unique", 7,
    "Condylomes : quel traitement le patient applique-t-il lui-même ?",
    ["Imiquimod"],
    ["Trois fois par semaine", "Irritation"],
    "Repère",
    "Hors grossesse.",
    ("CEDEF · Collège des enseignants de dermatologie, référentiel", "https://www.sfdermato.org"), saisie=unique("+Imiquimod", "Cryothérapie", "Aciclovir", "Électrocoagulation")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-162-21", "162-13", "sante-publique", "Infections génitales hautes", "unique", 7,
    "IGH : après combien de temps une infection à Chlamydia peut-elle monter ?",
    ["Semaines à mois"],
    ["Souvent silencieuse", "Dépister avant 25 ans"],
    "Santé publique",
    "10 à 15 % sans traitement.",
    ("CNGOF-SPILF 2019 · Infections génitales hautes", "https://www.cngof.fr"), saisie=unique("+Semaines à mois", "Quelques minutes", "24 heures", "20 ans")))
C(Carte("v70-162-22", "162-32", "medicaments", "Phtiriase pubienne", "unique", 7,
    "Morpions des cils : quel traitement ?",
    ["Vaseline et retrait à la pince"],
    ["Deux fois par jour, 8 jours", "Lentes collées"],
    "Repère",
    "Dépister les IST.",
    ("CMIT · E. Pilly, référentiel ECN", "https://www.infectiologie.com"), saisie=unique("+Vaseline et retrait à la pince", "Perméthrine sur l’œil", "Rasage du crâne", "Aciclovir")))
C(Carte("v71-162-01", "162-10", "scores", "Score de Nugent", "unique", 7,
    "Vaginose bactérienne : quel score lit-on sur le frottis coloré au Gram ?",
    ["Score de Nugent"],
    ["0 à 10", "Lactobacilles raréfiés"],
    "Score",
    "De 7 à 10 : vaginose. Cliniquement, critères d’Amsel : leucorrhées grises, pH > 4,5, odeur de poisson, clue-cells.",
    ("CNGOF-SPILF 2019 · Infections génitales hautes", "https://www.cngof.fr"), saisie=unique("+Score de Nugent", "Score de Bishop", "Score de Gleason", "Score de Manning")))
C(Carte("v71-162-02", "162-19", "prises-en-charge", "Vaccination et dépistage", "unique", 5,
    "Femme vaccinée contre l’HPV : quel dépistage du cancer du col ?",
    ["Le même que les autres"],
    ["Vaccin non exhaustif", "25 à 65 ans"],
    "Dépistage",
    "Le vaccin ne couvre pas tous les génotypes à haut risque. Le rythme et les tests ne changent pas.",
    ("HAS · Dépistage du cancer du col par test HPV (2019)", "https://www.has-sante.fr"), saisie=unique("+Le même que les autres", "Aucun", "Un seul test à 40 ans", "Une colposcopie annuelle")))
C(Carte("v71-162-03", "162-19", "prises-en-charge", "Autoprélèvement", "unique", 6,
    "Autoprélèvement vaginal HPV positif : quel examen ensuite ?",
    ["Cytologie"],
    ["Prélèvement par un professionnel", "Triage"],
    "Examen",
    "L’autoprélèvement ne permet pas d’étudier les cellules du col. Il faut un prélèvement cervical, puis une colposcopie si besoin.",
    ("HAS · Dépistage du cancer du col par test HPV (2019)", "https://www.has-sante.fr"), saisie=unique("+Cytologie", "Hystérectomie", "Échographie pelvienne", "Sérologie HPV")))
C(Carte("v71-162-04", "162-19", "germes", "Dépistage du cancer de l’anus", "unique", 10,
    "Dépistage du cancer de l’anus : quel génotype HPV cherche-t-on ?",
    ["HPV 16"],
    ["Homme séropositif, antécédent vulvaire, greffé", "Écouvillon"],
    "Génotype",
    "Il cause la grande majorité des cancers de l’anus. Un test positif conduit à une cytologie puis à une anuscopie haute résolution.",
    ("HAS · Dépistage du cancer du col par test HPV (2019)", "https://www.has-sante.fr"), saisie=unique("+HPV 16", "HPV 6", "HPV 11", "HPV 18")))
C(Carte("v71-162-05", "162-19", "prises-en-charge", "Non-participantes", "unique", 5,
    "Femme relancée deux fois sans frottis fait : quel examen recevoir chez elle ?",
    ["Auto-prélèvement vaginal"],
    ["HPV", "Kit postal"],
    "Examen",
    "L’envoi d’un kit augmente la participation. Un résultat positif impose un prélèvement au cabinet.",
    ("HAS · Dépistage du cancer du col par test HPV (2019)", "https://www.has-sante.fr"), saisie=unique("+Auto-prélèvement vaginal", "Test urinaire de grossesse", "Test salivaire", "Échographie portable")))
C(Carte("v71-162-06", "162-19", "germes", "Génotypes à risque", "unique", 4,
    "Quel génotype cause à lui seul la moitié des cancers du col ?",
    ["HPV 16"],
    ["Haut risque oncogène", "Vaccin"],
    "Génotype",
    "Avec le 18, il cause environ 70 % des cancers du col. Les types 6 et 11 donnent des condylomes.",
    ("HAS · Dépistage du cancer du col par test HPV (2019)", "https://www.has-sante.fr"), saisie=unique("+HPV 16", "HPV 6", "HPV 11", "HPV 1")))
C(Carte("v71-162-07", "162-19", "prises-en-charge", "Vaccinée et dépistée", "unique", 3,
    "Vaccin contre l’HPV fait à 14 ans : quel suivi du col à 25 ans ?",
    ["Le même que les autres"],
    ["Types non couverts", "Vaccin préventif"],
    "Suivi",
    "Le vaccin ne couvre pas tous les types à risque et ne traite pas une infection acquise.",
    ("HAS · Dépistage du cancer du col par test HPV (2019)", "https://www.has-sante.fr"), saisie=unique("+Le même que les autres", "Aucun dépistage", "Un frottis tous les six mois", "Un dépistage à 40 ans")))
C(Carte("v71-162-08", "162-13", "germes", "Germe de la salpingite", "unique", 3,
    "Quelle bactérie est la première cause d’infection génitale haute ?",
    ["Chlamydia trachomatis"],
    ["Souvent muette", "PCR"],
    "Bactérie",
    "Gonocoque et anaérobies viennent ensuite, souvent mêlés.",
    ("CNGOF-SPILF 2019 · Infections génitales hautes", "https://www.cngof.fr"), saisie=unique("+Chlamydia trachomatis", "Candida albicans", "Treponema pallidum", "Trichomonas vaginalis")))
C(Carte("v71-162-09", "162-13", "etiologies", "Geste et infection", "unique", 4,
    "Quel geste gynécologique peut faire monter des germes dans l’utérus ?",
    ["Pose de DIU"],
    ["Trois premières semaines", "PCR avant"],
    "Geste",
    "Le risque ne dure que les trois premières semaines.",
    ("CNGOF-SPILF 2019 · Infections génitales hautes", "https://www.cngof.fr"), saisie=unique("+Pose de DIU", "Frottis", "Échographie abdominale", "Pose d’implant")))
C(Carte("v71-162-10", "162-06", "maladies", "Récidives annoncées", "unique", 4,
    "Quelle IST récidive après des picotements au même endroit ?",
    ["Herpès génital"],
    ["Vésicules groupées", "Aciclovir ou valaciclovir"],
    "IST",
    "Le virus reste latent dans les ganglions sacrés.",
    ("CEDEF · Collège des enseignants de dermatologie, référentiel", "https://www.sfdermato.org"), saisie=unique("+Herpès génital", "Syphilis primaire", "Gonococcie", "Chancre mou")))
C(Carte("v71-162-11", "162-10", "maladies", "Après l’antibiotique", "unique", 3,
    "Quelle infection génitale suit souvent une cure d’amoxicilline ?",
    ["Candidose vulvovaginale"],
    ["pH normal", "Imidazolé en ovule"],
    "Infection",
    "Elle n’est pas une IST et le partenaire sans symptôme n’est pas traité.",
    ("CNGOF-SPILF 2019 · Infections génitales hautes", "https://www.cngof.fr"), saisie=unique("+Candidose vulvovaginale", "Trichomonose", "Gonococcie", "Vaginose")))
C(Carte("v71-162-12", "162-10", "maladies", "Col et Chlamydia", "unique", 4,
    "Quelle inflammation du col donne Chlamydia trachomatis ?",
    ["Cervicite"],
    ["Souvent muette", "Saignement après un rapport"],
    "Inflammation",
    "Non traitée, elle peut remonter jusqu’aux trompes.",
    ("CNGOF-SPILF 2019 · Infections génitales hautes", "https://www.cngof.fr"), saisie=unique("+Cervicite", "Vulvite", "Endométriose", "Dysplasie")))
C(Carte("v71-162-13", "162-04", "prises-en-charge", "Contact d’un gonocoque", "unique", 3,
    "Rapport récent avec un porteur de gonocoque : quelle conduite ?",
    ["Dépister et traiter"],
    ["Rapports des 60 derniers jours", "VIH et syphilis aussi"],
    "Conduite",
    "Sans cela, le couple se réinfecte.",
    ("HAS-CNS · Recommandations de prise en charge des IST (2024)", "https://www.has-sante.fr"), saisie=unique("+Dépister et traiter", "Attendre des symptômes", "Vacciner", "Isoler à domicile")))
C(Carte("v71-162-14", "162-04", "sante-publique", "Ordonnance pour l’autre", "unique", 5,
    "Traitement accéléré du partenaire : comment reçoit-il ses comprimés ?",
    ["Remis par le patient"],
    ["Partenaire non examiné", "Chlamydia surtout"],
    "Voie",
    "Une information écrite accompagne les comprimés.",
    ("HAS-CNS · Recommandations de prise en charge des IST (2024)", "https://www.has-sante.fr"), saisie=unique("+Remis par le patient", "Envoyés par la mairie", "Achetés sans ordonnance", "Livrés par l’hôpital")))
C(Carte("v71-162-15", "162-20", "medicaments", "Pus au réveil", "unique", 2,
    "Écoulement jaune du méat, diplocoques intracellulaires à Gram négatif : que prescrire ?",
    ["Ceftriaxone 1 g dose unique"],
    ["Doxycycline associée", "Voie intramusculaire"],
    "Traitement",
    "On y ajoute la doxycycline si Chlamydia n’est pas exclu.",
    ("HAS-CNS · Recommandations de prise en charge des IST (2024)", "https://www.has-sante.fr"), saisie=unique("+Ceftriaxone 1 g dose unique", "Azithromycine 1 g en monothérapie", "Ciprofloxacine 500 mg dose unique", "Benzathine pénicilline en trois injections")))
C(Carte("v71-162-16", "162-20", "medicaments", "Enceinte et infectée", "unique", 3,
    "TAAN positif à Chlamydia à 14 SA : quel antibiotique remplace la doxycycline ?",
    ["Azithromycine"],
    ["Prise unique", "Partenaire traité"],
    "Antibiotique",
    "La doxycycline est évitée aux 2e et 3e trimestres.",
    ("HAS-CNS · Recommandations de prise en charge des IST (2024)", "https://www.has-sante.fr"), saisie=unique("+Azithromycine", "Ofloxacine pendant sept jours", "Minocycline", "Métronidazole")))
C(Carte("v71-162-17", "162-20", "medicaments", "Une seule piqûre", "unique", 2,
    "Chancre indolore, TPHA et VDRL positifs : quel traitement ?",
    ["Benzathine benzylpénicilline IM unique"],
    ["2,4 millions d’unités", "Contrôle du VDRL"],
    "Traitement",
    "La forme tardive en demande trois.",
    ("HAS-CNS · Recommandations de prise en charge des IST (2024)", "https://www.has-sante.fr"), saisie=unique("+Benzathine benzylpénicilline IM unique", "Pénicilline G intraveineuse pendant 14 jours", "Aciclovir par voie orale", "Trois injections hebdomadaires")))
