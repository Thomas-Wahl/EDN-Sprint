"""Item 194 · Lupus systémique et syndrome des anti-phospholipides."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

PNDS = ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique")
SFNDT = ("PNDS Lupus 2024", "https://www.sfndt.org/sites/www.sfndt.org/files/medias/documents/2024-03/PNDS%20Lupus%202024.pdf")

LOT = Lot(items=[194], theme={194: "rhumato"}, icone={194: "joint"}, etiquette={194: "Lupus"})
C = LOT.cartes.append

C(Carte("lup-terrain", "194-06", "maladies", "Lupus systémique", "diagnosis", 2,
    "Jeune femme, polyarthrite, érythème malaire et photosensibilité : diagnostic ?",
    ["Lupus systémique", "Lupus érythémateux systémique", "LES"],
    ["9 femmes pour 1 homme", "Maladie auto-immune", "Poussées"],
    "Femme jeune",
    "Le lupus systémique touche surtout la femme jeune ; il associe atteintes cutanées, articulaires, rénales, hématologiques.",
    PNDS, precisions=[P("Examen de dépistage ?", ["Anticorps antinucléaires", "AAN", "Facteurs antinucléaires"])]))
C(Carte("lup-vespertilio", "194-05", "signes", "Vespertilio", "recall", 2,
    "Érythème en ailes de papillon du visage au cours du lupus ?",
    ["Vespertilio", "Érythème malaire", "Loup"],
    ["Respecte les sillons nasogéniens", "Photosensible"],
    "Lupus cutané aigu",
    "Le vespertilio est l’érythème malaire du lupus cutané aigu, photosensible.",
    PNDS))
C(Carte("lup-aan", "194-10", "biologie", "Anticorps antinucléaires", "truefalse", 4,
    "Vrai ou faux : anticorps antinucléaires et lupus.",
    ["Très sensibles, peu spécifiques"],
    ["Dépistage", "Puis anti-ADN natif"],
    "Immunologie",
    "Les AAN sont présents chez presque tous les lupiques (très sensibles) mais peu spécifiques ; les anti-ADN natif et anti-Sm sont spécifiques.",
    PNDS, saisie=vrai_faux("V Des AAN négatifs rendent le lupus très improbable | Des AAN négatifs n’influencent pas la probabilité de lupus", "F Des AAN positifs suffisent au diagnostic | Des AAN positifs ne suffisent pas au diagnostic",
                           "V Les anti-ADN natif sont plus spécifiques | Les anti-ADN natif sont peu spécifiques", "V Les anti-Sm sont très spécifiques | Les anti-Sm sont peu spécifiques")))
C(Carte("lup-anti-adn", "194-10", "biologie", "Anticorps anti-ADN natif", "exam", 3,
    "Anticorps spécifique du lupus, corrélé à l’atteinte rénale ?",
    ["Anti-ADN natif", "Anticorps anti-ADN double brin", "Anti-ADN"],
    ["Évolutifs avec les poussées", "Avec baisse du complément"],
    "Spécificité",
    "Les anti-ADN natif sont spécifiques du lupus et suivent l’activité, surtout rénale, avec la consommation du complément.",
    PNDS, precisions=[P("Autre marqueur d’activité ?", ["Complément bas", "C3 et C4 bas", "Hypocomplémentémie", "Baisse du complément"])]))
C(Carte("lup-rein", "194-06", "complications", "Néphropathie lupique", "recall", 4,
    "Atteinte viscérale grave du lupus à dépister par la bandelette urinaire ?",
    ["Néphropathie lupique", "Atteinte rénale", "Glomérulonéphrite lupique"],
    ["Protéinurie, hématurie", "Classification ISN/RPS"],
    "Pronostic",
    "La néphropathie lupique est dépistée par BU et rapport protéinurie/créatininurie ; la biopsie rénale guide le traitement.",
    SFNDT, precisions=[P("Examen qui classe la néphropathie ?", ["PBR", "Biopsie rénale", "Ponction-biopsie rénale"])]))
C(Carte("lup-hcq", "194-06", "medicaments", "Hydroxychloroquine", "treatment", 2,
    "Traitement de fond prescrit à tous les patients lupiques ?",
    ["Hydroxychloroquine", "Plaquenil"],
    ["Réduit les poussées", "Surveillance ophtalmologique"],
    "Antipaludéen de synthèse",
    "L’hydroxychloroquine est prescrite à tous, sauf contre-indication ; elle impose une surveillance ophtalmologique.",
    PNDS, precisions=[P("Toxicité à surveiller ?", ["Rétinopathie", "Toxicité rétinienne", "Rétine"])]))
C(Carte("lup-photo", "194-06", "prises-en-charge", "Photoprotection", "recall", 3,
    "Mesure préventive simple contre les poussées cutanées du lupus ?",
    ["Photoprotection", "Protection solaire", "Écran solaire"],
    ["UV déclencheurs", "Arrêt du tabac aussi"],
    "Prévention des poussées",
    "La photoprotection (écran total, vêtements) et l’arrêt du tabac réduisent les poussées cutanées.",
    PNDS))
C(Carte("sapl", "194-02", "maladies", "Syndrome des anti-phospholipides", "diagnosis", 3,
    "Thromboses veineuses ou artérielles et fausses couches répétées : quel syndrome ?",
    ['SAPL', 'Syndrome des anti-phospholipides'],
    ["Associé au lupus ou primaire", "Thromboses et morbidité obstétricale"],
    "Thrombose et grossesse",
    "Le SAPL associe thromboses et/ou complications obstétricales et anticorps antiphospholipides persistants à 12 semaines.",
    PNDS, precisions=[P("Délai de confirmation des anticorps ?", saisie=curseur("Délai", 12, 2, 24, 1, "semaines")),
                      P("Anticoagulant de référence ?", ["AVK", "Antivitamine K", "Warfarine"])]))
C(Carte("sapl-ac", "194-02", "biologie", "Anticorps antiphospholipides", "signs", 5,
    "Quels anticorps définissent le SAPL ?",
    ["Anticoagulant circulant lupique, anticardiolipine, anti-β2-glycoprotéine I"],
    ["Persistance à 12 semaines", "Triple positivité : haut risque"],
    "Biologie du SAPL",
    "Anticoagulant circulant de type lupique, anticorps anticardiolipine et anti-β2-glycoprotéine I.",
    PNDS, saisie=multiple("+Anticoagulant circulant lupique", "+Anticardiolipine", "+Anti-β2-glycoprotéine I",
                          "Anti-CCP", "ANCA")))
C(Carte("lup-medicaments", "194-06", "etiologies", "Lupus induit", "recall", 6,
    "Lupus apparu sous traitement, avec anticorps anti-histones : diagnostic ?",
    ["Lupus induit", "Lupus médicamenteux"],
    ["Anti-TNF, isoniazide, minocycline", "Régresse à l’arrêt"],
    "Iatrogène",
    "Le lupus induit (anti-TNF, isoniazide, hydralazine, minocycline) s’accompagne d’anti-histones et régresse à l’arrêt du médicament.",
    PNDS))

CEDEF = ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie")
SAPL = ("Critères de Sydney 2006 · SAPL", "https://doi.org/10.1111/j.1538-7836.2006.01753.x")

C(Carte("lup2-def", "194-01", "maladies", "Lupus systémique", "truefalse", 1,
    "Lupus systémique : vrai ou faux ?",
    ["Maladie auto-immune polymorphe non spécifique d’organe, à AAN"],
    ["Poussées et rémissions", "Systémique"],
    "Polymorphe",
    "Le lupus systémique est une maladie auto-immune polymorphe, non spécifique d’organe, caractérisée par la production d’anticorps antinucléaires (dont anti-ADN natif) et des atteintes cutanées, articulaires, rénales, hématologiques, séreuses, neurologiques, évoluant par poussées entrecoupées de rémissions.",
    PNDS, saisie=vrai_faux("V C’est une maladie auto-immune | C’est une maladie infectieuse", "V Les atteintes sont multiples | L’atteinte est habituellement isolée", "F Il se limite à un organe | Il touche plusieurs organes", "V Il évolue par poussées | Il évolue de façon continue sans poussée")))
C(Carte("lup2-terrain", "194-03", "sante-publique", "Population touchée par le lupus", "multi", 2,
    "Population la plus touchée par le lupus systémique ?",
    ["Femme jeune, 15 à 45 ans, origine africaine ou asiatique"],
    ["Sex-ratio", "Plus sévère selon l’origine"],
    "Rôle des œstrogènes",
    "Le lupus touche surtout la femme en âge de procréer (environ 9 femmes pour 1 homme, pic entre 15 et 45 ans). Il est plus fréquent et plus sévère chez les personnes d’origine africaine, afro-caribéenne et asiatique. Prévalence en France : environ 40 pour 100 000.",
    PNDS, saisie=multiple("+Femme jeune", "+Origine afro-caribéenne", "+Âge de 15 à 45 ans", "Homme de plus de 70 ans", "Enfant de moins de 2 ans")))
C(Carte("lup2-reperage", "194-04", "biologie", "Repérer les atteintes viscérales du lupus", "multi", 2,
    "Examens de repérage systématique des atteintes du lupus ?",
    ["BU, protéinurie, créatininémie, NFS, ECG, pression artérielle"],
    ["Rein silencieux", "À chaque visite"],
    "BU",
    "Le repérage doit être systématique et répété : pression artérielle, bandelette urinaire et rapport protéinurie/créatininurie, créatininémie (atteinte rénale souvent silencieuse), NFS (cytopénies), complément, anti-ADN, ECG et échographie cardiaque si point d’appel (péricardite), radiographie thoracique (pleurésie), examen neurologique.",
    PNDS, saisie=multiple("+Bandelette urinaire", "+Créatininémie", "Dosage de la lipase", "+Pression artérielle", "Coloscopie annuelle", "IRM cérébrale")))
C(Carte("lup2-sapl", "194-07", "scores", "Critères diagnostiques du SAPL", "truefalse", 3,
    "Critères du syndrome des antiphospholipides : vrai ou faux ?",
    ["Thrombose ou morbidité obstétricale + anticorps à 12 semaines d’écart"],
    ["Anticoagulant lupique, anticardiolipine, anti-β2GP1", "Critères ACR/EULAR 2023"],
    "12 semaines",
    "Critères de Sydney : au moins un critère clinique (thrombose artérielle, veineuse ou microvasculaire ; morbidité obstétricale : mort fœtale après 10 SA, naissance prématurée avant 34 SA pour prééclampsie ou insuffisance placentaire, au moins 3 fausses couches précoces) et un critère biologique (anticoagulant circulant lupique, anticardiolipine ou anti-β2GP1 à titre moyen ou élevé) persistant sur deux prélèvements à au moins 12 semaines d’intervalle. Les critères ACR/EULAR 2023, plus stricts et pondérés, sont surtout destinés à la recherche.",
    SAPL, saisie=vrai_faux("V Les anticorps sont contrôlés à 12 semaines | Les anticorps sont contrôlés à 2 semaines", "V Trois fausses couches précoces comptent | Trois fausses couches précoces ne comptent pas", "F Un dosage positif suffit | Deux dosages positifs à 12 semaines sont nécessaires", "V L’anticoagulant lupique est un critère biologique | L’anticoagulant lupique n’est pas un critère biologique")))
C(Carte("lup2-vespertilio", "194-08", "signes", "Reconnaître un vespertilio", "multi", 1,
    "Aspect d’un vespertilio ?",
    ["Érythème des joues et du nez en ailes de papillon"],
    ["Aggravé par le soleil", "Topographie centro-faciale"],
    "Visage",
    "Vespertilio (lupus aigu) : érythème maculeux ou papuleux, parfois squameux, des pommettes et du dos du nez en ailes de papillon, respectant les sillons nasogéniens, photosensible, contemporain des poussées et régressant sans cicatrice.",
    CEDEF, saisie=multiple("+Érythème en ailes de papillon", "+Photosensible", "+Respect des sillons nasogéniens", "Atrophie cicatricielle constante", "Vésicules hémorragiques", "Localisation au tronc")))
C(Carte("lup2-livedo", "194-09", "signes", "Livedo racemosa", "truefalse", 2,
    "Livedo racemosa : vrai ou faux ?",
    ["Mailles ouvertes, irrégulières, permanentes ; évoque un SAPL"],
    ["Syndrome de Sneddon", "Livedo reticularis : physiologique"],
    "Mailles ouvertes",
    "Le livedo racemosa est un réseau violacé à mailles ouvertes, irrégulières et fines, permanent, ne disparaissant pas au réchauffement, prédominant sur les membres et le tronc. Il est pathologique et évoque un SAPL (syndrome de Sneddon : livedo et AVC) ou une vascularite, à la différence du livedo reticularis à mailles fermées, régulières, souvent physiologique.",
    CEDEF, saisie=vrai_faux("V Les mailles sont ouvertes et irrégulières | Les mailles sont fines, fermées et régulières", "V Il évoque un SAPL | Il évoque une simple réaction au froid", "F Il disparaît au réchauffement | Il persiste au réchauffement", "V Il s’associe aux AVC dans le syndrome de Sneddon | Il s’associe aux AVC dans le syndrome de Raynaud")))
C(Carte("lup2-autoac", "194-11", "biologie", "Auto-anticorps du lupus", "match", 2,
    "Associe chaque anomalie biologique à sa signification dans le lupus.",
    ["Anti-ADN natif, anti-Sm, anti-SSA, complément bas"],
    ["Anti-SSA : BAV congénital", "Consommation du complément"],
    "Spécificité",
    "Anti-ADN natif : spécifiques, corrélés à l’activité et à l’atteinte rénale. Anti-Sm : très spécifiques, peu sensibles. Anti-SSA : risque de lupus néonatal et de bloc atrioventriculaire congénital. Anti-RNP : connectivite mixte. Antiphospholipides : thromboses, complications obstétricales. Baisse du complément (C3, C4, CH50) : activité, consommation. Autres : lymphopénie, thrombopénie, anémie hémolytique à Coombs positif, VS élevée avec CRP souvent normale.",
    SFNDT, saisie=appariement(("Anti-ADN natif", "Activité et atteinte rénale"), ("Anti-Sm", "Très spécifique"), ("Anti-SSA", "Bloc atrioventriculaire congénital"), ("C3 et C4 bas", "Consommation du complément"))))
C(Carte("lup2-histo", "194-12", "imagerie", "Biopsie cutanée du lupus", "truefalse", 3,
    "Biopsie cutanée dans le lupus : vrai ou faux ?",
    ["Dermite d’interface ; IFD : bande lupique à la jonction"],
    ["Immunofluorescence directe", "Peau saine en lupus systémique"],
    "Bande lupique",
    "Biopsie cutanée : histologie standard (dermite d’interface ou lichénoïde avec vacuolisation de la basale, infiltrat lymphocytaire périvasculaire et périannexiel) et immunofluorescence directe sur biopsie congelée (bande lupique : dépôts granuleux d’IgG, IgM et C3 à la jonction dermo-épidermique). La bande lupique en peau saine non exposée oriente vers un lupus systémique.",
    CEDEF, saisie=vrai_faux("V L’IFD montre des dépôts à la jonction | L’IFD montre des dépôts intraépidermiques", "V La biopsie pour IFD est congelée | La biopsie pour IFD est fixée dans le formol", "F La bande lupique est un dépôt d’IgE | La bande lupique est un dépôt d’IgG, IgM et complément", "V L’histologie montre une dermite d’interface | L’histologie montre une vascularite leucocytoclasique")))
C(Carte("lup2-pbr", "194-13", "imagerie", "Biopsie rénale dans le lupus", "truefalse", 2,
    "Ponction-biopsie rénale dans le lupus : vrai ou faux ?",
    ["Protéinurie ≥ 0,5 g/j, hématurie, insuffisance rénale ; classes ISN/RPS"],
    ["Classification ISN/RPS", "Guide le traitement"],
    "0,5 g/j",
    "Biopsie rénale indiquée devant une protéinurie ≥ 0,5 g/24 h, une hématurie ou leucocyturie glomérulaire, une insuffisance rénale inexpliquée. Classification ISN/RPS : I et II mésangiales, III (focale) et IV (diffuse) prolifératives, les plus graves, V extramembraneuse, VI sclérose avancée. Elle guide le traitement immunosuppresseur.",
    SFNDT, saisie=vrai_faux("V Une protéinurie ≥ 0,5 g/j l’indique | Une protéinurie ≥ 3 g/j est nécessaire pour l’indiquer", "V Les classes III et IV sont prolifératives | Les classes III et IV sont extramembraneuses", "F Elle est inutile au choix du traitement | Elle guide le choix du traitement", "V La classe V est extramembraneuse | La classe V est proliférative")))
C(Carte("lup2-evol", "194-14", "complications", "Évolution et pronostic du lupus", "multi", 2,
    "Atteintes qui font le pronostic du lupus ?",
    ["Rein, système nerveux central, cardiovasculaire, infections"],
    ["Risque cardiovasculaire", "Survie supérieure à 90 % à 10 ans"],
    "Rein",
    "Le lupus évolue par poussées et rémissions. Le pronostic dépend des atteintes rénale (glomérulonéphrite proliférative), neurologique centrale, hématologique sévère, cardiaque, des infections (maladie et immunosuppresseurs), de l’athérome accéléré et des thromboses (SAPL). Survie supérieure à 90 % à 10 ans.",
    PNDS, saisie=multiple("+Atteinte rénale", "+Atteinte neurologique centrale", "+Infections", "Hypertension portale", "Vespertilio isolé", "Arthralgies")))
C(Carte("lup2-ttt", "194-15", "medicaments", "Traitement du lupus systémique", "truefalse", 2,
    "Traitement du lupus : vrai ou faux ?",
    ["Hydroxychloroquine pour tous, photoprotection ; immunosuppresseur si rein prolifératif"],
    ["Mycophénolate mofétil", "Surveillance ophtalmologique"],
    "Hydroxychloroquine",
    "L’hydroxychloroquine est la pierre angulaire, prescrite à tous sauf contre-indication (réduit poussées, thromboses, mortalité), avec dépistage ophtalmologique de la rétinopathie. Mesures associées : photoprotection, arrêt du tabac, prévention cardiovasculaire. Atteintes articulaires et cutanées : AINS, corticoïdes faibles doses, méthotrexate. Néphropathie proliférative : corticoïdes et mycophénolate mofétil ou cyclophosphamide, belimumab.",
    PNDS, saisie=vrai_faux("V L’hydroxychloroquine est prescrite à tous les patients | L’hydroxychloroquine est réservée aux formes rénales", "V La photoprotection est recommandée | La photoprotection est inutile", "F Les corticoïdes à fortes doses sont prescrits au long cours | Les corticoïdes sont prescrits à la plus faible dose efficace", "V Le mycophénolate traite la néphropathie proliférative | Le mycophénolate est contre-indiqué dans la néphropathie")))
C(Carte("lup2-sapl-ttt", "194-16", "medicaments", "Traitement du SAPL thrombotique", "truefalse", 2,
    "SAPL thrombotique : vrai ou faux ?",
    ["AVK au long cours, souvent à vie ; AOD déconseillés"],
    ["INR 2 à 3", "Triple positivité"],
    "AVK",
    "Le SAPL thrombotique se traite par anticoagulation par AVK (INR cible 2 à 3), le plus souvent à vie. Les anticoagulants oraux directs sont contre-indiqués dans le SAPL triple positif et déconseillés après thrombose artérielle (excès de récidives). Pendant la grossesse : HBPM et aspirine.",
    SAPL, saisie=vrai_faux("V Les AVK sont le traitement de référence | Les AOD sont le traitement de référence", "F Les AOD sont recommandés dans le SAPL triple positif | Les AOD sont contre-indiqués dans le SAPL triple positif", "V Le traitement est souvent à vie | Le traitement dure 3 mois", "V La grossesse impose un relais par HBPM | La grossesse autorise la poursuite des AVK")))

LOT.combos += [
    ("Reconnaître le lupus", ["lup-terrain", "lup-vespertilio", "lup-aan", "lup-anti-adn", "lup-rein"]),
    ("Traiter et prévenir", ["lup-hcq", "lup-photo", "lup-medicaments"]),
    ("SAPL", ["sapl", "sapl-ac"]),
]

# --- variantes 2026-12 ---
C(Carte("lup-v-lesions", "194-05", "signes", "Lésions cutanées du lupus", "match", 5,
    "Relier chaque forme de lupus cutané à son aspect ?",
    ["Aigu, subaigu, chronique"],
    ["Vespertilio", "Annulaire", "Cicatrice atrophique"],
    "Formes cutanées",
    "Lupus aigu : érythème en vespertilio (ailes de papillon) épargnant les sillons nasogéniens, photosensible. Lupus subaigu : lésions annulaires ou psoriasiformes, anticorps anti-SSA. Lupus chronique (discoïde) : plaques érythématosquameuses évoluant vers une cicatrice atrophique, alopécie cicatricielle.",
    CEDEF, saisie=appariement(("Lupus aigu", "Vespertilio du visage"), ("Lupus subaigu", "Lésions annulaires photosensibles"), ("Lupus discoïde", "Cicatrice atrophique"))))
C(Carte("lup-w-cut-disco", "194-05", "signes", "Lésions cutanées du lupus", "single", 6,
    "Plaques érythémato-squameuses du visage évoluant vers une cicatrice atrophique : forme ?",
    ["Lupus discoïde"],
    ["Chronique", "Alopécie", "Cicatrice"],
    "Lupus cutané chronique",
    "Lupus cutané : aigu (vespertilio, photosensible, sans cicatrice), subaigu (annulaire ou psoriasiforme, anti-SSA), chronique (discoïde, cicatrice atrophique, alopécie cicatricielle).",
    CEDEF, saisie=unique("+Lupus discoïde", "Lupus subaigu", "Vespertilio", "Dermatomyosite avec érythème héliotrope")))
C(Carte("lup-w-cut-subaigu", "194-05", "signes", "Lésions cutanées du lupus", "single", 6,
    "Lésions annulaires photosensibles du tronc sans cicatrice, anti-SSA positifs : forme ?",
    ["Lupus cutané subaigu"],
    ["Anneaux", "Soleil", "Anti-Ro"],
    "Forme intermédiaire",
    "Le lupus cutané subaigu donne des lésions annulaires ou psoriasiformes photosensibles du tronc et des bras, sans cicatrice, associées aux anticorps anti-SSA ; parfois médicamenteux.",
    CEDEF, saisie=unique("+Lupus cutané subaigu", "Lupus discoïde", "Psoriasis", "Érythème polymorphe post-herpétique")))
C(Carte("lup-w-cut-non-spe", "194-05", "signes", "Lésions cutanées du lupus", "single", 6,
    "Lésion cutanée vasculaire non spécifique évocatrice de SAPL associé au lupus ?",
    ["Livedo"],
    ["Mailles", "Réseau", "Thrombose"],
    "Atteinte vasculaire",
    "Lésions non spécifiques du lupus : livedo (évocateur de SAPL), phénomène de Raynaud, alopécie diffuse, urticaire, ulcérations buccales, vascularite.",
    PNDS, saisie=unique("+Livedo", "Vitiligo", "Psoriasis", "Acné kystique du visage")))
C(Carte("lup-w-aan-seuil", "194-10", "biologie", "Anticorps antinucléaires", "single", 6,
    "AAN positifs à 1/160 chez une personne sans symptôme : interprétation ?",
    ["Non pathologique en soi"],
    ["Sujet sain", "Âge", "Spécificité"],
    "Faible spécificité",
    "Les AAN sont très sensibles (> 95 % dans le lupus) mais peu spécifiques : ils existent chez des sujets sains, surtout âgés, à titre faible. Leur recherche n’est utile que devant des signes évocateurs.",
    PNDS, saisie=unique("+Non pathologique en soi", "Lupus certain", "Indication de corticoïdes", "Indication d’hydroxychloroquine préventive")))
C(Carte("lup-w-aan-dna", "194-10", "biologie", "Anticorps antinucléaires", "single", 6,
    "AAN positifs : anticorps le plus spécifique du lupus à rechercher ?",
    ["Anti-ADN natif"],
    ["Double brin", "Spécificité", "Activité"],
    "Marqueur d’évolutivité",
    "Si les AAN sont positifs, rechercher les anti-ADN natif (spécifiques, corrélés à l’activité, surtout rénale) et les anti-antigènes nucléaires solubles (anti-Sm très spécifique, anti-SSA, anti-RNP).",
    PNDS, saisie=unique("+Anti-ADN natif", "Anti-CCP", "Facteur rhumatoïde", "Anticorps anti-transglutaminase")))
C(Carte("lup-w-def-terrain", "194-01", "maladies", "Lupus systémique", "single", 6,
    "Terrain le plus typique du lupus systémique ?",
    ["Femme jeune"],
    ["Sex-ratio", "Âge", "Hormones"],
    "Prédominance féminine",
    "Le lupus systémique, maladie auto-immune polymorphe, touche surtout la femme jeune (sex-ratio ≈ 9/1), plus fréquent et plus grave chez les sujets d’origine africaine ou asiatique.",
    PNDS, saisie=unique("+Femme jeune", "Homme âgé", "Nourrisson", "Homme de plus de 70 ans fumeur")))
C(Carte("lup-w-def-arthr", "194-01", "signes", "Lupus systémique", "single", 6,
    "Manifestation articulaire typique du lupus ?",
    ["Polyarthrite non destructrice"],
    ["Mains", "Érosions absentes", "Jaccoud"],
    "Sans érosion",
    "Les atteintes articulaires (arthralgies, polyarthrite symétrique non érosive) sont fréquentes et souvent inaugurales ; une déformation réductible (Jaccoud) est possible.",
    PNDS, saisie=unique("+Polyarthrite non destructrice", "Monoarthrite septique", "Spondylarthrite", "Arthrite érosive des grosses articulations")))
C(Carte("lup-w-vesp-soleil", "194-08", "signes", "Vespertilio", "single", 6,
    "Vespertilio : facteur déclenchant à éviter ?",
    ["Exposition solaire"],
    ["Photoprotection", "Ultraviolets", "Été"],
    "Photosensibilité",
    "Le vespertilio (érythème en ailes de papillon du visage, épargnant les sillons nasogéniens) est photosensible : photoprotection stricte ; il régresse sans cicatrice.",
    CEDEF, saisie=unique("+Exposition solaire", "Froid", "Alimentation riche en fer", "Activité physique d’intensité modérée")))
C(Carte("lup-w-vesp-aspect", "194-08", "signes", "Vespertilio", "single", 6,
    "Érythème du visage épargnant les sillons nasogéniens, en ailes de papillon : nom ?",
    ["Vespertilio"],
    ["Joues", "Nez", "Photosensible"],
    "Lupus cutané aigu",
    "Le vespertilio est la lésion typique du lupus cutané aigu, souvent associé au lupus systémique en poussée ; diagnostic différentiel : rosacée, dermatite séborrhéique.",
    CEDEF, saisie=unique("+Vespertilio", "Rosacée", "Lupus discoïde", "Dermatite séborrhéique du visage")))
C(Carte("lup-w-sapl-secondaire", "194-02", "maladies", "SAPL secondaire", "single", 6,
    "Maladie auto-immune la plus souvent associée à un SAPL secondaire ?",
    ["Lupus systémique"],
    ["Association", "Auto-immunité", "Anticorps"],
    "Contexte",
    "Le SAPL est primaire (isolé) ou secondaire, le plus souvent à un lupus systémique ; la présence d’anticorps antiphospholipides au cours du lupus majore le risque thrombotique.",
    SAPL, saisie=unique("+Lupus systémique", "Polyarthrite rhumatoïde", "Sclérodermie", "Diabète de type 1 de l’enfant")))
C(Carte("lup-w-sapl-obst", "194-02", "complications", "SAPL obstétrical", "single", 6,
    "Manifestation obstétricale évocatrice d’un SAPL ?",
    ["Fausses couches précoces répétées"],
    ["Trois", "Grossesse", "Placenta"],
    "Morbidité obstétricale",
    "Critères obstétricaux du SAPL : ≥ 3 fausses couches précoces inexpliquées, mort fœtale après 10 SA, prématurité < 34 SA par prééclampsie sévère ou insuffisance placentaire.",
    SAPL, saisie=unique("+Fausses couches précoces répétées", "Grossesse gémellaire", "Diabète gestationnel", "Nausées et vomissements du premier trimestre")))
C(Carte("lup-w-ttt-hcq", "194-15", "medicaments", "Traitement du lupus", "single", 6,
    "Hydroxychloroquine au long cours : surveillance spécifique ?",
    ["Ophtalmologique"],
    ["Rétine", "OCT", "Toxicité"],
    "Rétinopathie",
    "L’hydroxychloroquine est la pierre angulaire du traitement du lupus (moins de poussées, de thromboses, meilleure survie) ; surveillance ophtalmologique (OCT, champ visuel) pour dépister une rétinopathie.",
    PNDS, saisie=unique("+Ophtalmologique", "Audiométrique", "Spirométrique", "Dentaire et parodontale")))
C(Carte("lup-w-sapl-avk", "194-16", "medicaments", "Traitement du SAPL", "single", 6,
    "SAPL thrombotique triple positif : anticoagulant recommandé ?",
    ["AVK"],
    ["INR", "Long cours", "AOD déconseillés"],
    "Anticoagulation prolongée",
    "Le SAPL thrombotique est traité par AVK, souvent au long cours (INR 2-3) ; les AOD sont déconseillés, en particulier dans les formes triple positives ou artérielles.",
    PNDS, saisie=unique("+AVK", "Rivaroxaban", "Aspirine", "HBPM pendant 3 mois puis arrêt")))
C(Carte("lup-w-visc-bu", "194-04", "biologie", "Repérage des atteintes viscérales", "single", 6,
    "Lupus : examen simple répété pour dépister une atteinte rénale ?",
    ["Bandelette urinaire"],
    ["Protéinurie", "Hématurie", "Surveillance"],
    "Dépistage",
    "Le dépistage de la néphropathie lupique repose sur la bandelette urinaire, le rapport protéinurie/créatininurie, la créatinine et la PA, à chaque consultation.",
    PNDS, saisie=unique("+Bandelette urinaire", "Échographie rénale", "Biopsie rénale", "Scintigraphie rénale au DMSA")))
C(Carte("lup-w-sapl-crit", "194-07", "biologie", "Critères de SAPL", "single", 6,
    "Critères biologiques de SAPL : délai minimal entre deux dosages positifs ?",
    ["12 semaines"],
    ["Persistance", "Confirmation", "Délai"],
    "Positivité durable",
    "Le SAPL associe un critère clinique (thrombose ou morbidité obstétricale) et des anticorps antiphospholipides (anticoagulant circulant, anticardiolipine, anti-β2GP1) persistants à 12 semaines d’intervalle.",
    SAPL, saisie=unique("+12 semaines", "1 semaine", "1 an", "48 heures après le premier prélèvement")))
C(Carte("lup-w-bio-complement", "194-11", "biologie", "Biologie du lupus", "single", 6,
    "Lupus en poussée rénale : évolution habituelle du complément ?",
    ["Abaissé"],
    ["C3", "C4", "Consommation"],
    "Activité",
    "Au cours des poussées (surtout rénales), le complément (C3, C4, CH50) est abaissé par consommation, avec élévation des anti-ADN ; autres anomalies : cytopénies, test de Coombs, VS élevée, CRP souvent normale.",
    PNDS, saisie=unique("+Abaissé", "Augmenté", "Normal", "Indosable chez la plupart des patients")))
C(Carte("lup-w-histo-ifd", "194-12", "methodologie", "Histologie cutanée", "single", 6,
    "Lupus cutané : technique montrant des dépôts à la jonction dermo-épidermique ?",
    ["Immunofluorescence directe"],
    ["Bande lupique", "Dépôts", "Jonction"],
    "Immunoglobulines",
    "La biopsie cutanée montre une dermatite d’interface ; l’immunofluorescence directe met en évidence des dépôts d’immunoglobulines et de complément à la jonction dermo-épidermique (bande lupique).",
    CEDEF, saisie=unique("+Immunofluorescence directe", "Coloration de Gram", "Culture fongique", "Microscopie électronique de routine")))
C(Carte("lup-w-pbr", "194-13", "methodologie", "Biopsie rénale dans le lupus", "single", 6,
    "Lupus avec protéinurie à 1 g/j : examen à discuter ?",
    ["Biopsie rénale"],
    ["Classe", "Histologie", "Traitement"],
    "Classification ISN/RPS",
    "Une protéinurie ≥ 0,5 g/j, une hématurie ou une insuffisance rénale font discuter une biopsie rénale : la classe histologique (ISN/RPS, classes III-IV prolifératives) guide le traitement.",
    SFNDT, saisie=unique("+Biopsie rénale", "Scintigraphie", "Abstention", "Surveillance simple de la créatinine pendant un an")))
C(Carte("lup-w-livedo", "194-09", "signes", "Livedo racemosa", "single", 6,
    "Livedo à mailles ouvertes, irrégulières, non infiltré : association à rechercher ?",
    ["Anticorps antiphospholipides"],
    ["Thrombose", "Mailles", "Sneddon"],
    "Vasculopathie",
    "Le livedo racemosa (mailles ouvertes, ramifiées, irrégulières) est évocateur d’un SAPL ; associé à des AVC, il définit le syndrome de Sneddon.",
    SAPL, saisie=unique("+Anticorps antiphospholipides", "Facteur rhumatoïde", "Anti-CCP", "Anticorps anti-transglutaminase")))
C(Carte("lup-w-rein-oedemes", "194-06", "signes", "Atteinte rénale du lupus", "single", 6,
    "Lupus avec œdèmes, protéinurie à 5 g/j, albumine à 22 g/L : syndrome ?",
    ["Néphrotique"],
    ["Albumine", "Protéinurie massive", "Œdèmes"],
    "Atteinte glomérulaire",
    "L’atteinte rénale lupique (environ 40 % des patients) se révèle par une protéinurie, une hématurie, une HTA, des œdèmes (syndrome néphrotique) ou une insuffisance rénale.",
    SFNDT, saisie=unique("+Néphrotique", "Néphritique aigu isolé", "Tubulaire", "Insuffisance rénale fonctionnelle")))
C(Carte("lup-w-evol", "194-14", "maladies", "Évolution du lupus", "single", 6,
    "Lupus systémique : mode évolutif habituel ?",
    ["Poussées et rémissions"],
    ["Évolution", "Rechutes", "Chronique"],
    "Alternance",
    "Le lupus évolue par poussées entrecoupées de rémissions ; les atteintes pronostiques sont rénale, neurologique, cardiaque et hématologique ; la mortalité est aussi cardiovasculaire et infectieuse.",
    PNDS, saisie=unique("+Poussées et rémissions", "Aigu et guéri en 1 mois", "Progressif sans rémission", "Stable sans traitement")))
# --- couverture 2026-12 (vague 1) ---
C(Carte("lup-x-re1", "194-06", "maladies", "Néphropathie lupique", "truefalse", 4,
    "Atteinte rénale du lupus : vrai ou faux ?",
    ["Vrai"],
    ["Fréquence", "Bandelette", "Biopsie"],
    "Rein",
    "La néphropathie lupique touche environ un tiers à la moitié des patients, souvent dans les premières années ; elle se révèle par une protéinurie, parfois une hématurie ou une HTA, souvent asymptomatique. La biopsie rénale guide le traitement.",
    PNDS, saisie=vrai_faux("V Elle est souvent asymptomatique au début | Elle est le plus souvent douloureuse au début",
                         "V La biopsie rénale guide le traitement | La biopsie rénale est inutile avant traitement",
                         "V Elle se dépiste par la bandelette urinaire | Elle se dépiste par l’échographie rénale")))
C(Carte("lup-x-re2", "194-06", "biologie", "Surveillance rénale du lupus", "multi", 5,
    "Lupus : examens de dépistage de l’atteinte rénale ?",
    ["Bandelette urinaire", "Rapport protéinurie/créatininurie", "Créatininémie", "Pression artérielle"],
    ["Urines", "Rein", "Suivi"],
    "Dépistage",
    "Dépistage régulier de la néphropathie lupique : bandelette urinaire, rapport protéinurie/créatininurie, créatininémie, sédiment urinaire, pression artérielle. Toute protéinurie significative fait discuter la biopsie rénale.",
    SFNDT, saisie=multiple("+Bandelette urinaire", "+Rapport protéinurie/créatininurie", "Uricémie", "+Pression artérielle", "Scintigraphie rénale", "Urographie intraveineuse")))
C(Carte("lup-x-re3", "194-06", "biologie", "Indication de biopsie rénale", "single", 5,
    "Lupus avec protéinurie à 0,8 g/g de créatinine : examen indiqué ?",
    ["Biopsie rénale"],
    ["Classe", "Histologie", "Traitement"],
    "Classification",
    "Au cours du lupus, une protéinurie ≥ 0,5 g/g (ou 50 mg/mmol), surtout avec hématurie ou insuffisance rénale, impose une biopsie rénale : la classe histologique guide le traitement.",
    SFNDT, saisie=unique("+Biopsie rénale", "Scanner abdominal", "Surveillance à un an", "Arrêt de l’hydroxychloroquine")))
C(Carte("lup-x-hcq", "194-06", "medicaments", "Hydroxychloroquine", "truefalse", 5,
    "Hydroxychloroquine dans le lupus : vrai ou faux ?",
    ["Vrai"],
    ["Rétine", "Poussées", "Grossesse"],
    "Traitement de fond",
    "L’hydroxychloroquine est prescrite à tous les lupiques sauf contre-indication, y compris pendant la grossesse ; elle réduit les poussées et impose une surveillance ophtalmologique (rétinopathie).",
    PNDS, saisie=vrai_faux("V Elle impose une surveillance ophtalmologique | Elle impose une surveillance audiométrique",
                         "V Elle est poursuivie pendant la grossesse | Elle est arrêtée dès le début de la grossesse",
                         "V Elle réduit les poussées | Elle augmente les poussées")))
C(Carte("lup-x-ind", "194-06", "medicaments", "Lupus induit", "truefalse", 6,
    "Lupus induit médicamenteux : vrai ou faux ?",
    ["Vrai"],
    ["Histones", "Arrêt", "Rein"],
    "Iatrogénie",
    "Le lupus induit s’accompagne d’anticorps anti-histones, d’atteintes surtout articulaires et séreuses, rarement rénales, et régresse à l’arrêt du médicament.",
    PNDS, saisie=vrai_faux("V Il régresse à l’arrêt du médicament | Il persiste malgré l’arrêt du médicament",
                         "V L’atteinte rénale y est rare | L’atteinte rénale y est fréquente",
                         "V Il s’accompagne d’anticorps anti-histones | Il s’accompagne d’anticorps anti-Sm")))
C(Carte("lup-x-pre", "194-06", "signes", "Présentation du lupus", "multi", 4,
    "Lupus systémique : atteintes fréquentes ?",
    ["Cutanées", "Articulaires", "Hématologiques", "Rénales"],
    ["Organes", "Systémique", "Femme jeune"],
    "Polymorphisme",
    "Le lupus systémique touche surtout la femme jeune ; il associe atteintes cutanées (érythème malaire, photosensibilité), articulaires, hématologiques (cytopénies), séreuses et rénales. Photoprotection et arrêt du tabac réduisent les poussées cutanées.",
    PNDS, saisie=multiple("+Cutanées", "+Articulaires", "+Hématologiques", "Thyroïdiennes", "Hépatiques cirrhogènes", "Pancréatiques")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("sapl-y-df1", "194-02", "maladies", "SAPL primaire ou secondaire", "truefalse", 4,
    "Syndrome des antiphospholipides : vrai ou faux ?",
    ["Vrai"],
    ["Lupus", "Persistance", "Thrombose"],
    "Définition",
    "Le SAPL associe thromboses et/ou complications obstétricales et anticorps antiphospholipides persistants à 12 semaines ; il est primaire ou secondaire (lupus surtout). Au cours du lupus, la présence d’anticorps antiphospholipides majore le risque thrombotique.",
    SAPL, saisie=vrai_faux("V Les anticorps sont contrôlés à 12 semaines | Un dosage unique suffit",
                         "V Il peut être secondaire au lupus | Il est secondaire au diabète",
                         "V Il peut être primaire | Il est secondaire par définition")))
C(Carte("sapl-y-df2", "194-02", "signes", "Critères obstétricaux du SAPL", "multi", 5,
    "Critères obstétricaux du SAPL ?",
    ["Au moins 3 fausses couches précoces", "Mort fœtale après 10 SA", "Prématurité < 34 SA par prééclampsie sévère"],
    ["Grossesse", "Placenta", "Terme"],
    "Obstétrique",
    "Critères obstétricaux : ≥ 3 fausses couches précoces inexpliquées, mort fœtale après 10 SA, prématurité < 34 SA par prééclampsie sévère ou insuffisance placentaire.",
    SAPL, saisie=multiple("+Au moins 3 fausses couches précoces", "+Mort fœtale après 10 SA", "+Prématurité < 34 SA par prééclampsie sévère", "Diabète gestationnel", "Grossesse gémellaire")))
C(Carte("lup-y-cu1", "194-05", "signes", "Lupus cutané aigu", "truefalse", 4,
    "Lupus cutané aigu : vrai ou faux ?",
    ["Vrai"],
    ["Visage", "Sillons", "Soleil"],
    "Vespertilio",
    "Lupus cutané aigu : érythème en ailes de papillon (vespertilio), épargnant les sillons nasogéniens, photosensible, sans cicatrice ; souvent associé à une poussée systémique.",
    CEDEF, saisie=vrai_faux("V Il épargne les sillons nasogéniens | Il prédomine dans les sillons nasogéniens",
                          "V Il guérit sans cicatrice | Il laisse une cicatrice atrophique",
                          "V Il est photosensible | Il est aggravé par le froid")))
C(Carte("lup-y-cu2", "194-05", "signes", "Lésions non spécifiques du lupus", "multi", 5,
    "Lupus : lésions cutanéomuqueuses non spécifiques ?",
    ["Phénomène de Raynaud", "Alopécie diffuse", "Ulcérations buccales", "Livedo"],
    ["Doigts", "Cheveux", "Bouche"],
    "Non spécifiques",
    "Lésions non spécifiques : phénomène de Raynaud, alopécie diffuse, ulcérations buccales, livedo (évocateur de SAPL), urticaire, vascularite.",
    CEDEF, saisie=multiple("Psoriasis unguéal", "+Alopécie diffuse", "+Ulcérations buccales", "+Livedo", "Psoriasis du cuir chevelu", "Vitiligo")))
C(Carte("lup-y-cu3", "194-05", "signes", "Lupus subaigu", "single", 5,
    "Lupus cutané subaigu : anticorps associés ?",
    ["Anti-SSA"],
    ["Photosensibilité", "Annulaire", "Médicament"],
    "Subaigu",
    "Lupus cutané subaigu : lésions annulaires ou psoriasiformes photosensibles du tronc, sans cicatrice, associées aux anticorps anti-SSA, parfois médicamenteux.",
    CEDEF, saisie=unique("+Anti-SSA", "Anti-centromère", "Anti-Jo1", "Anti-mitochondries")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("lup-z-ve1", "194-08", "signes", "Lupus cutané aigu", "truefalse", 5,
    "Vespertilio : vrai ou faux ?",
    ["Vrai"],
    ["Cicatrice", "Poussée", "Soleil"],
    "Lupus cutané",
    "Le vespertilio est la lésion typique du lupus cutané aigu, souvent associé au lupus systémique en poussée et contemporain des poussées ; il régresse sans cicatrice ; photoprotection stricte.",
    CEDEF, saisie=vrai_faux("V Il régresse sans cicatrice | Il laisse habituellement une cicatrice atrophique",
                            "V Il est contemporain des poussées | Il survient à distance des poussées",
                            "V La photoprotection est stricte | L’exposition solaire est conseillée")))
C(Carte("lup-z-ve2", "194-08", "maladies", "Diagnostic différentiel", "single", 5,
    "Érythème facial centrofacial avec papules, pustules et télangiectasies : diagnostic différentiel du vespertilio ?",
    ["Rosacée"],
    ["Pustules", "Bouffées", "Vaisseaux"],
    "Différentiel",
    "Diagnostics différentiels du vespertilio : rosacée (papulopustules, télangiectasies, bouffées vasomotrices), dermatite séborrhéique, dermatomyosite (érythème héliotrope des paupières).",
    CEDEF, saisie=unique("+Rosacée", "Psoriasis du cuir chevelu", "Pemphigoïde bulleuse", "Vitiligo")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("lup-u-def1", "194-01", "maladies", "Définition du lupus", "truefalse", 5,
    "Lupus systémique : vrai ou faux ?",
    ["Auto-immun, polymorphe, par poussées"],
    ["Femme jeune", "Anticorps", "Évolution"],
    "Définition",
    "Le lupus systémique est une maladie auto-immune polymorphe, caractérisée par la production d’anticorps antinucléaires, évoluant par poussées entrecoupées de rémissions ; sex-ratio ≈ 9 femmes pour 1 homme ; plus grave chez les sujets d’origine africaine ou asiatique.",
    PNDS, saisie=vrai_faux("V Il évolue par poussées entrecoupées de rémissions | Il évolue de façon continue sans rémission",
                           "V Le sex-ratio est d’environ 9 femmes pour 1 homme | Le sex-ratio est d’environ 1 femme pour 9 hommes",
                           "V Il est plus grave chez les sujets d’origine africaine | Il est plus bénin chez les sujets d’origine africaine")))
C(Carte("lup-u-def2", "194-01", "signes", "Arthrite lupique", "single", 5,
    "Lupus : caractère typique de l’atteinte articulaire ?",
    ["Polyarthrite symétrique non érosive"],
    ["Radiographie", "Destruction", "Mains"],
    "Articulations",
    "L’atteinte articulaire du lupus est une polyarthrite symétrique non érosive (radiographies normales), parfois avec déformations réductibles (rhumatisme de Jaccoud).",
    PNDS, saisie=unique("+Polyarthrite symétrique non érosive", "Oligoarthrite asymétrique destructrice des grosses articulations", "Monoarthrite aiguë microcristalline du gros orteil", "Atteinte axiale avec sacro-iliite bilatérale")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("lup-q-rep1", "194-04", "signes", "Néphropathie silencieuse", "single", 5,
    "Lupus : particularité clinique de l’atteinte rénale ?",
    ["Souvent silencieuse"],
    ["Dépistage", "Bandelette", "Répété"],
    "Atteinte rénale",
    "Le repérage des atteintes viscérales doit être systématique : atteinte rénale souvent silencieuse (BU, protéinurie, créatininémie, pression artérielle répétées), NFS, ECG ; échographie cardiaque si point d’appel ; biopsie rénale si protéinurie > 0,5 g/24 h.",
    PNDS, saisie=unique("+Souvent silencieuse", "Douleur lombaire bilatérale", "Hématurie macroscopique", "Colique néphrétique")))
C(Carte("lup-q-rep2", "194-04", "seuils", "Biopsie rénale", "single", 6,
    "Lupus : protéinurie au-delà de laquelle une biopsie rénale se discute ?",
    ["0,5 g/24 h"],
    ["Ponction", "Classe", "Histologie"],
    "Seuil",
    "Une protéinurie > 0,5 g/24 h (ou un sédiment actif, une baisse du DFG) au cours d’un lupus justifie une ponction-biopsie rénale.",
    SFNDT, saisie=unique("+0,5 g/24 h", "3 g/24 h", "10 g/24 h", "0,01 g/24 h")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("lup-j-aan1", "194-10", "biologie", "AAN : aspect", "single", 5,
    "AAN positifs : examen suivant pour préciser la cible ?",
    ["Anti-ADN natif et anti-ENA"],
    ["Immunofluorescence", "Spécificité"],
    "Démarche",
    "Le dépistage des AAN se fait par immunofluorescence indirecte (cellules HEp-2) ; très sensibles mais peu spécifiques (sujets sains, âgés, médicaments). Un titre significatif (≥ 1/160) en contexte évocateur fait rechercher les anti-ADN natif et les anti-ENA (Sm, SSA, SSB, RNP…).",
    PNDS, saisie=unique("+Anti-ADN natif et anti-ENA", "Facteur rhumatoïde isolé", "Dosage du complément total", "Électrophorèse des protides")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("lup-h-bio1", "194-11", "biologie", "Lupus : anti-SSA", "single", 5,
    "Lupus avec anti-SSA chez une femme enceinte : risque fœtal ?",
    ["Lupus néonatal et BAV congénital"],
    ["Passage placentaire", "Grossesse"],
    "Anticorps",
    "Hors AAN : anti-ADN natif (activité, rein), anti-Sm (spécifiques), anti-SSA (lupus néonatal, BAV congénital), antiphospholipides ; complément abaissé en poussée ; cytopénies (anémie hémolytique à Coombs positif, leucopénie, thrombopénie).",
    PNDS, saisie=unique("+Lupus néonatal et BAV congénital", "Thrombopénie fœtale isolée", "Malformation cardiaque", "Retard de croissance intra-utérin sévère")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("lup-e-hcq1", "194-15", "medicaments", "Hydroxychloroquine : bénéfice", "single", 4,
    "Lupus : bénéfice principal de l’hydroxychloroquine ?",
    ["Moins de poussées"],
    ["Survie", "Pierre angulaire", "Observance"],
    "Bénéfice",
    "L’hydroxychloroquine est la pierre angulaire du traitement du lupus : elle réduit les poussées, améliore la survie, avec dépistage ophtalmologique de la rétinopathie. Mesures associées : photoprotection, arrêt du tabac, vaccinations.",
    PNDS, saisie=unique("+Moins de poussées", "Guérison", "Effet antalgique pur", "Baisse de la créatinine")))
C(Carte("lup-e-inr1", "194-16", "seuils", "SAPL : INR cible", "single", 4,
    "SAPL thrombotique veineux sous AVK : INR cible ?",
    ["2 à 3"],
    ["Anticoagulation", "Long cours", "Récidive"],
    "Cible",
    "SAPL thrombotique : AVK au long cours, INR cible 2 à 3 ; les AOD exposent à un excès de récidives (triple positivité) ; aspirine discutée dans certaines formes artérielles ou obstétricales.",
    SAPL, saisie=unique("+2 à 3", "1 à 1,5", "4 à 5", "5 à 6")))
C(Carte("lup-e-aod1", "194-16", "medicaments", "SAPL : AOD", "single", 5,
    "SAPL triple positif : risque des AOD par rapport aux AVK ?",
    ["Excès de récidives"],
    ["Thrombose", "Rivaroxaban", "Essai"],
    "Risque",
    "Dans le SAPL triple positif, les AOD (rivaroxaban) sont associés à un excès de récidives thrombotiques artérielles : AVK recommandés.",
    SAPL, saisie=unique("+Excès de récidives", "Moins de saignements graves", "Efficacité identique", "Hépatotoxicité")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("lup-d-pro1", "194-14", "complications", "Lupus : pronostic", "multi", 4,
    "Lupus systémique : atteintes viscérales pronostiques ?",
    ["Rein, système nerveux central, cœur, hématologique sévère"],
    ["Gravité", "Organe"],
    "Pronostic",
    "Lupus : évolution par poussées ; survie supérieure à 90 % à 10 ans. Atteintes pronostiques : glomérulonéphrite proliférative, neurologique centrale, cardiaque, hématologique sévère ; morbidité tardive : infections (immunosuppresseurs, corticoïdes), athérome accéléré, ostéoporose.",
    PNDS, saisie=multiple("+Glomérulonéphrite proliférative", "+Atteinte neurologique centrale", "+Atteinte cardiaque", "Photosensibilité", "Alopécie")))
C(Carte("lup-d-pro2", "194-14", "complications", "Lupus : morbidité tardive", "single", 5,
    "Lupus ancien bien contrôlé : cause majeure de mortalité tardive ?",
    ["Athérome accéléré"],
    ["Cardiovasculaire", "Corticoïdes"],
    "Tardif",
    "Mortalité bimodale : précoce par poussées et infections, tardive par complications cardiovasculaires de l’athérome accéléré.",
    PNDS, saisie=unique("+Athérome accéléré", "Photosensibilité", "Syndrome sec", "Raynaud")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("sapl-n-cri1", "194-07", "scores", "Critères obstétricaux du SAPL", "multiple", 5,
    "SAPL : critères obstétricaux ?",
    ["Mort fœtale après 10 SA", "Prématurité < 34 SA par prééclampsie", "Fausses couches précoces répétées"],
    ["Placenta", "Grossesse"],
    "Obstétrique",
    "Critères cliniques obstétricaux : mort fœtale ≥ 10 SA, naissance prématurée avant 34 SA pour prééclampsie sévère ou insuffisance placentaire, ≥ 3 fausses couches précoces consécutives. Le SAPL associe un critère clinique et un critère biologique persistant à 12 semaines (anticoagulant lupique, anticardiolipine ou anti-β2GP1 à titre moyen ou élevé). Critères ACR/EULAR 2023.",
    SAPL, saisie=multiple("+Mort fœtale après 10 SA", "+Prématurité < 34 SA par prééclampsie", "+Fausses couches précoces répétées", "Fausse couche unique à 8 SA", "Diabète gestationnel")))
C(Carte("sapl-n-cri2", "194-07", "biologie", "Biologie du SAPL", "multiple", 5,
    "SAPL : anticorps retenus dans les critères ?",
    ["Anticoagulant lupique", "Anticardiolipine", "Anti-β2GP1"],
    ["Persistance", "12 semaines"],
    "Anticorps",
    "Critères biologiques : anticoagulant circulant de type lupique, anticardiolipine, anti-β2GP1 (IgG ou IgM à titre moyen ou élevé), confirmés à 12 semaines.",
    SAPL, saisie=multiple("+Anticoagulant lupique", "+Anticardiolipine", "+Anti-β2GP1", "Anti-ADN natif", "Anti-SSA")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("lup-m-hist1", "194-12", "biologie", "Histologie du lupus cutané", "multiple", 5,
    "Lupus cutané : histologie ?",
    ["Dermite d’interface lichénoïde", "Infiltrat périvasculaire et périannexiel", "Bande lupique"],
    ["Immunofluorescence", "Basale"],
    "Histologie",
    "Lupus cutané : dermite lichénoïde (d’interface) avec vacuolisation de la basale, infiltrat lymphocytaire périvasculaire et périannexiel, épaississement de la membrane basale ; immunofluorescence directe : bande lupique (dépôts à la jonction). La bande lupique en peau saine non exposée oriente vers un lupus systémique.",
    CEDEF, saisie=multiple("+Dermite d’interface lichénoïde", "+Infiltrat périvasculaire et périannexiel", "+Bande lupique", "Acantholyse", "Granulome épithélioïde")))
C(Carte("lup-m-hist2", "194-12", "biologie", "Bande lupique en peau saine", "single", 5,
    "Bande lupique en peau saine non exposée : oriente vers ?",
    ["Lupus systémique"],
    ["Immunofluorescence", "Jonction"],
    "Orientation",
    "La bande lupique en peau saine non exposée oriente vers un lupus systémique plutôt qu’un lupus cutané isolé.",
    CEDEF, saisie=unique("+Lupus systémique", "Lupus discoïde isolé", "Dermatomyosite", "Pemphigoïde")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("lup-o-pbr1", "194-13", "imagerie", "Néphropathie lupique : classes", "match", 4,
    "Classe ISN/RPS et lésion : appariez.",
    ["Appariement"],
    ["Biopsie", "Glomérule"],
    "Classification",
    "Biopsie rénale si protéinurie > 0,5 g/j, hématurie ou leucocyturie glomérulaire, insuffisance rénale. Classification ISN/RPS : I et II mésangiales, III focale (< 50 % des glomérules), IV diffuse (≥ 50 %), V extramembraneuse, VI sclérose avancée (> 90 %).",
    SFNDT, saisie=appariement(("Classe II", "Mésangiale"), ("Classe IV", "Proliférative diffuse"), ("Classe V", "Extramembraneuse"), ("Classe VI", "Sclérose avancée"))))
C(Carte("lup-o-pbr2", "194-13", "prises-en-charge", "Lupus : indications de biopsie rénale", "multiple", 4,
    "Lupus : indications de biopsie rénale ?",
    ["Protéinurie > 0,5 g/j", "Hématurie glomérulaire", "Leucocyturie glomérulaire", "Insuffisance rénale inexpliquée"],
    ["ISN/RPS", "Néphropathie"],
    "Indications",
    "Biopsie rénale au cours du lupus si protéinurie > 0,5 g/j, hématurie ou leucocyturie glomérulaire aseptique, insuffisance rénale ; elle classe la néphropathie (ISN/RPS) et guide le traitement.",
    PNDS, saisie=multiple("+Protéinurie > 0,5 g/j", "+Hématurie glomérulaire", "+Leucocyturie glomérulaire", "+Insuffisance rénale inexpliquée", "Arthralgies isolées", "Photosensibilité")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("lup-l-epi1", "194-03", "seuils", "Épidémiologie du lupus", "truefalse", 3,
    "Lupus systémique : épidémiologie, vrai ou faux ?",
    ["Évaluer"],
    ["Auto-immunité", "Sex-ratio"],
    "Population",
    "Prévalence en France environ 40 pour 100 000 ; environ 9 femmes pour 1 homme, surtout en âge de procréer ; il est plus fréquent et plus sévère chez les sujets d’origine africaine, antillaise ou asiatique.",
    PNDS, saisie=vrai_faux("V ≈ 9 femmes pour 1 homme | ≈ 1 femme pour 1 homme", "V ≈ 40 pour 100 000 | ≈ 4 pour 100", "V Plus fréquent chez les sujets d’origine africaine | Plus rare chez les sujets d’origine africaine")))
C(Carte("lup-l-epi2", "194-03", "seuils", "Sex-ratio du lupus", "unique", 3,
    "Lupus systémique : sex-ratio ?",
    ["≈ 9 femmes pour 1 homme"],
    ["Auto-immunité", "Prévalence"],
    "Sex-ratio",
    "Le lupus systémique touche environ 9 femmes pour 1 homme, surtout entre 15 et 45 ans (rôle des œstrogènes) ; prévalence ≈ 40/100 000 en France.",
    PNDS, saisie=unique("+≈ 9 femmes pour 1 homme", "≈ 1 femme pour 1 homme", "≈ 2 hommes pour 1 femme", "≈ 3 femmes pour 1 homme")))

# --- couverture 2026-12 (vague 22) ---
C(Carte("lup-c-ves1", "194-08", "signes", "Vespertilio", "truefalse", 3,
    "Érythème du lupus aigu : topographie, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Visage", "Photosensibilité"],
    "Sémiologie",
    "Le vespertilio est la lésion typique du lupus cutané aigu : érythème en ailes de papillon des joues et du nez, respectant les sillons nasogéniens, photosensible, souvent associé au lupus systémique en poussée.",
    PNDS, saisie=vrai_faux("V Respecte les sillons nasogéniens | Prédomine dans les sillons nasogéniens", "V Lupus cutané aigu | Lupus cutané chronique discoïde", "V Souvent en poussée systémique | Sans lien avec une poussée")))
C(Carte("lup-c-ves2", "194-08", "maladies", "Diagnostics différentiels du vespertilio", "match", 3,
    "Érythème du visage et diagnostic : appariez.",
    ["Appariement"],
    ["Visage", "Différentiel"],
    "Différentiels",
    "Érythème héliotrope des paupières : dermatomyosite. Squames grasses des sillons nasogéniens : dermatite séborrhéique. Bouffées vasomotrices et papulopustules : rosacée.",
    CEDEF, saisie=appariement(("Érythème héliotrope des paupières", "Dermatomyosite"), ("Squames des sillons nasogéniens", "Dermatite séborrhéique"), ("Bouffées vasomotrices", "Rosacée"))))

# --- couverture 2026-12 (vague 23) ---
C(Carte("lup-p-vis1", "194-04", "biologie", "Atteinte rénale du lupus", "multiple", 3,
    "Lupus : anomalies justifiant une biopsie rénale ?",
    ["Protéinurie significative", "Sédiment urinaire actif", "Créatinine en hausse"],
    ["Rein", "Glomérule"],
    "Repérage",
    "Le repérage des atteintes viscérales doit être systématique : bandelette, protéinurie, sédiment urinaire, créatinine ; une protéinurie significative (≥ 0,5 g/24 h), un sédiment actif ou une insuffisance rénale au cours d’un lupus justifient une ponction-biopsie rénale.",
    SFNDT, saisie=multiple("+Protéinurie significative", "+Sédiment urinaire actif", "+Créatinine en hausse", "Leucopénie isolée", "Photosensibilité")))
C(Carte("lup-p-vis2", "194-04", "imagerie", "Bilan systématique d’un lupus", "multiple", 4,
    "Lupus : examens du repérage viscéral ?",
    ["Bandelette urinaire", "Radiographie thoracique", "Examen neurologique"],
    ["Organes", "Bilan"],
    "Bilan",
    "Repérage systématique : examen clinique dont neurologique, bandelette et protéinurie, NFS, créatinine, radiographie thoracique ; échographie cardiaque si point d’appel (péricardite, valvulopathie).",
    PNDS, saisie=multiple("+Bandelette urinaire", "+Radiographie thoracique", "+Examen neurologique", "Coronarographie de dépistage", "IRM cérébrale de dépistage")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("lup-n2-bio1", "194-11", "biologie", "Biologie du lupus", "multiple", 4,
    "Lupus systémique : anomalies biologiques évocatrices ?",
    ["Anti-ADN natif", "Hypocomplémentémie", "Anémie hémolytique Coombs positif", "Lymphopénie"],
    ["Auto-immunité", "Poussée"],
    "Biologie",
    "Anti-ADN natif (et anti-Sm, spécifiques), consommation du complément au cours des poussées, cytopénies (lymphopénie, thrombopénie, anémie hémolytique à Coombs positif), VS élevée avec CRP souvent normale ; antiphospholipides (complications obstétricales, thromboses). Anti-RNP : connectivite mixte.",
    PNDS, saisie=multiple("+Anti-ADN natif", "+Hypocomplémentémie", "+Anémie hémolytique Coombs positif", "+Lymphopénie", "CRP très élevée en poussée", "Polynucléose neutrophile")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("lup-s2-hcq1", "194-15", "medicaments", "Lupus : hydroxychloroquine", "truefalse", 2,
    "Hydroxychloroquine dans le lupus : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lupus", "Traitement de fond"],
    "Pierre angulaire",
    "L’hydroxychloroquine est la pierre angulaire du traitement du lupus systémique : à prescrire à tous en l’absence de contre-indication, elle réduit les poussées et donne une meilleure survie ; poursuivie pendant la grossesse, avec dépistage ophtalmologique de la rétinopathie (OCT, champ visuel). Mesures associées : photoprotection, arrêt du tabac, prévention cardiovasculaire, vaccinations.",
    PNDS, saisie=vrai_faux("V Poursuivie pendant la grossesse | Arrêtée pendant la grossesse", "V Dépistage de la rétinopathie | Surveillance auditive", "V Arrêt du tabac associé | Tabac sans incidence")))

# --- couverture 2026-12 (vague 32) ---
C(Carte("lup-z2-aan1", "194-10", "biologie", "Technique de dépistage des AAN", "unique", 2,
    "Anticorps antinucléaires : technique de dépistage ?",
    ["Immunofluorescence indirecte"],
    ["Lupus", "Anticorps"],
    "Technique",
    "Le dépistage des AAN se fait par immunofluorescence indirecte sur cellules HEp-2 ; ils sont présents chez presque tous les lupiques mais existent chez des sujets sains : leur recherche n’est utile que devant des signes évocateurs. Les anti-ADN natif suivent l’activité, avec la consommation du complément.",
    PNDS, saisie=unique("+Immunofluorescence indirecte", "Électrophorèse des protéines", "Western blot direct", "Culture cellulaire")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("lup-a3-art1", "194-01", "signes", "Lupus : arthropathie de Jaccoud", "unique", 3,
    "Lupus : nom des déformations articulaires réductibles sans érosion ?",
    ["Rhumatisme de Jaccoud"],
    ["Articulaire", "Mains"],
    "Déformation",
    "Lupus systémique : maladie auto-immune polymorphe non spécifique d’organe, caractérisée par la production d’anticorps antinucléaires dont anti-ADN natif ; atteintes cutanées, articulaires, rénales, hématologiques ; polyarthrite non érosive, radiographies normales, parfois déformation réductible (rhumatisme de Jaccoud).",
    PNDS, saisie=unique("+Rhumatisme de Jaccoud", "Doigts en coup de vent cubital érosifs", "Nodules d’Heberden", "Pied de Charcot")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("lup-b3-rep1", "194-04", "biologie", "Lupus : bilan de repérage", "multiple", 2,
    "Lupus systémique : bilan de repérage des atteintes viscérales ?",
    ["Protéinurie et créatininémie", "Hémogramme", "Bandelette urinaire"],
    ["Lupus", "Bilan"],
    "Repérage",
    "Repérage systématique des atteintes viscérales du lupus : bandelette urinaire, protéinurie, créatininémie, sédiment urinaire, NFS, échographie cardiaque si point d’appel ; une protéinurie ≥ 0,5 g/24 h, une hématurie ou une insuffisance rénale au cours d’un lupus justifient une ponction-biopsie rénale.",
    PNDS, saisie=multiple("+Protéinurie et créatininémie", "+Hémogramme", "+Bandelette urinaire", "IRM cérébrale de principe", "Coloscopie")))
C(Carte("lup-b3-pbr1", "194-04", "prises-en-charge", "Lupus : biopsie rénale", "truefalse", 2,
    "Lupus et biopsie rénale : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Lupus", "Rein"],
    "Biopsie",
    "Lupus : atteinte rénale souvent silencieuse, dépistée par la bandelette urinaire répétée ; protéinurie ≥ 0,5 g/24 h, hématurie ou insuffisance rénale : ponction-biopsie rénale pour classer la néphropathie et guider le traitement.",
    SFNDT, saisie=vrai_faux("V Indiquée si protéinurie ≥ 0,5 g/24 h | Inutile si protéinurie à 1 g/24 h", "V Atteinte rénale souvent silencieuse | Atteinte rénale toujours bruyante", "V Guide le traitement | Sans impact sur le traitement")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("lup-c3-hcq1", "194-15", "medicaments", "Hydroxychloroquine : bénéfices", "multiple", 2,
    "Hydroxychloroquine dans le lupus : bénéfices ?",
    ["Moins de poussées", "Meilleure survie", "Effet antithrombotique"],
    ["Lupus", "Traitement"],
    "Bénéfices",
    "Hydroxychloroquine : pierre angulaire du traitement du lupus, à prescrire à tous en l’absence de contre-indication ; elle réduit les poussées, améliore la survie, a un effet antithrombotique et métabolique ; surveillance ophtalmologique ; associée à la photoprotection, à l’arrêt du tabac, à la prévention cardiovasculaire ; atteintes articulaires : AINS, corticoïdes à faible dose.",
    PNDS, saisie=multiple("+Moins de poussées", "+Meilleure survie", "+Effet antithrombotique", "Guérison de la néphropathie", "Effet anti-hypertenseur")))
C(Carte("lup-c3-cv1", "194-15", "prises-en-charge", "Lupus : mesures associées", "multiple", 2,
    "Lupus : mesures associées au traitement ?",
    ["Photoprotection", "Arrêt du tabac", "Prévention cardiovasculaire"],
    ["Lupus", "Traitement"],
    "Mesures",
    "Lupus : hydroxychloroquine pour tous ; photoprotection, arrêt du tabac (diminue l’efficacité de l’hydroxychloroquine), prévention cardiovasculaire, vaccinations, contraception adaptée (pas d’œstrogènes si antiphospholipides) ; corticoïdes à la plus petite dose possible.",
    PNDS, saisie=multiple("+Photoprotection", "+Arrêt du tabac", "+Prévention cardiovasculaire", "Œstroprogestatif si antiphospholipides", "Exposition solaire sans protection")))
C(Carte("lup-c3-sapl1", "194-16", "medicaments", "SAPL : forme artérielle", "unique", 3,
    "SAPL thrombotique artériel à haut risque : traitement possible ?",
    ["AVK associé à l’aspirine"],
    ["SAPL", "Artère"],
    "Traitement",
    "SAPL thrombotique : AVK au long cours (souvent à vie), INR 2-3 ; les AOD sont déconseillés, surtout si triple positivité, car associés à un excès de récidives thrombotiques artérielles ; aspirine discutée en association dans certaines formes artérielles ; SAPL obstétrical : aspirine et HBPM pendant la grossesse.",
    SAPL, saisie=unique("+AVK associé à l’aspirine", "Rivaroxaban à pleine dose", "Corticoïdes à forte dose", "Clopidogrel en monothérapie")))
C(Carte("lup-c3-ssa1", "194-11", "biologie", "Lupus : VS et CRP", "unique", 2,
    "Poussée de lupus non infectée : profil inflammatoire typique ?",
    ["VS élevée, CRP normale"],
    ["Lupus", "Inflammation"],
    "Profil",
    "Biologie du lupus : VS élevée avec CRP souvent normale (une CRP élevée doit faire chercher une infection ou une sérite) ; anti-ADN natif et anti-Sm spécifiques ; anti-SSA (lupus néonatal), anti-RNP (connectivite mixte), antiphospholipides (thromboses, complications obstétricales) ; complément abaissé dans les poussées rénales ; anticorps anti-histones peu sensibles.",
    PNDS, saisie=unique("+VS élevée, CRP normale", "CRP très élevée, VS normale", "VS et CRP effondrées ensemble", "Procalcitonine très élevée")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("lup-e3-mort1", "194-14", "complications", "Lupus : causes de décès", "multiple", 2,
    "Lupus systémique : principales causes de décès ?",
    ["Infections", "Athérome accéléré", "Atteinte rénale sévère"],
    ["Lupus", "Pronostic"],
    "Mortalité",
    "Lupus systémique : évolution par poussées entrecoupées de rémissions ; pronostic lié à l’atteinte rénale, neurologique centrale, cardiaque et hématologique ; causes de décès : poussées graves (précoces), infections (corticoïdes, immunosuppresseurs), complications cardiovasculaires et athérome accéléré (tardives), insuffisance rénale ; survie à 10 ans > 90 %.",
    PNDS, saisie=multiple("+Infections", "+Athérome accéléré", "+Atteinte rénale sévère", "Arthrite déformante", "Alopécie")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("lup-f3-cut1", "194-01", "signes", "Lupus : atteintes cutanées", "multiple", 2,
    "Lupus systémique : manifestations cutanées ?",
    ["Érythème en vespertilio", "Photosensibilité", "Ulcérations buccales"],
    ["Peau", "Auto-immunité"],
    "Peau",
    "Lupus systémique : maladie auto-immune polymorphe (femme jeune), évolution par poussées ; atteintes : cutanées (vespertilio du visage photosensible, lupus discoïde, alopécie, ulcérations buccales, photosensibilité), articulaires (polyarthrite non érosive, Jaccoud), rénales, hématologiques, séreuses, neurologiques ; anticorps antinucléaires, anti-ADN natif.",
    PNDS, saisie=multiple("+Érythème en vespertilio", "+Photosensibilité", "+Ulcérations buccales", "Sclérodactylie", "Psoriasis")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("lup-l3-pol1", "194-01", "maladies", "Lupus : maladie polymorphe", "match", 2,
    "Associer chaque atteinte du lupus systémique à sa caractéristique",
    ["Appariement"],
    ["Lupus", "Femme"],
    "Polymorphe",
    "Le lupus systémique est une maladie auto-immune polymorphe qui touche surtout la femme jeune, caractérisée par la production d’anticorps antinucléaires dont anti-ADN natif ; atteintes : cutanées (vespertilio du visage photosensible, lupus discoïde), articulaires (polyarthrite non érosive, radiographies normales, rhumatisme de Jaccoud : déformation réductible), séreuses (péricardite, pleurésie), rénales, hématologiques (cytopénies).",
    PNDS, saisie=appariement(("Vespertilio", "Photosensible"), ("Rhumatisme de Jaccoud", "Déformation réductible"), ("Polyarthrite lupique", "Radiographies normales"), ("Anticorps spécifiques", "Anti-ADN natif"))))

# --- couverture 2026-12 (vague 50) ---
C(Carte("lup-r3-com1", "194-10", "biologie", "Lupus : complément", "unique", 2,
    "Lupus en poussée : évolution habituelle du complément ?",
    ["Abaissé par consommation"],
    ["Complément", "Lupus"],
    "Complément",
    "Anticorps antinucléaires : présents chez presque tous les lupiques mais existent chez des sujets sains, souvent à titre faible ; leur recherche n’est utile que devant des signes évocateurs ; préciser ensuite la cible (anti-ADN natif, anti-Sm) ; une poussée lupique s’accompagne d’une baisse du complément (C3, C4, CH50) avec la consommation du complément.",
    PNDS, saisie=unique("+Abaissé par consommation", "Élevé", "Toujours strictement normal", "Non dosable")))
C(Carte("lup-r3-ser1", "194-01", "signes", "Lupus : sérites", "multiple", 2,
    "Lupus systémique : atteintes séreuses possibles ?",
    ["Péricardite", "Pleurésie"],
    ["Lupus", "Séreuses"],
    "Sérites",
    "Le lupus systémique est une maladie auto-immune multisystémique : atteintes cutanées (vespertilio, lupus discoïde), articulaires, rénales, hématologiques, séreuses (péricardite, pleurésie), neurologiques ; prédominance féminine ; anticorps antinucléaires, anti-ADN natif.",
    PNDS, saisie=multiple("+Péricardite", "+Pleurésie", "Endocardite infectieuse", "Pneumothorax")))
C(Carte("lup-r3-apl1", "194-02", "complications", "Antiphospholipides dans le lupus", "unique", 2,
    "Lupique avec anticorps antiphospholipides : conséquence principale ?",
    ["Risque thrombotique accru"],
    ["Lupus", "Thrombose"],
    "Risque",
    "Le SAPL associe thromboses et/ou complications obstétricales (fausses couches précoces répétées, mort fœtale, prématurité par pré-éclampsie ou insuffisance placentaire) et la présence persistante d’anticorps antiphospholipides ; la présence d’anticorps antiphospholipides au cours du lupus majore le risque thrombotique.",
    SAPL, saisie=unique("+Risque thrombotique accru", "Protection vasculaire", "Risque infectieux", "Néphropathie dans tous les cas")))

# --- surapprentissage 2026-12 (S3) ---
C(Carte("lup-ov3-nep1", "194-06", "complications", "Néphropathie lupique", "unique", 6,
    "Lupus, protéinurie {0,8-3,0} g/j, hématurie : atteinte à évoquer ?",
    ["Néphropathie lupique"],
    ["Biopsie rénale", "Anti-ADN natif"],
    "Protéinurie > 0,5 g/j",
    "Néphropathie lupique : atteinte grave fréquente (≈ 40 %), souvent silencieuse au début → bandelette urinaire et rapport protéinurie/créatininurie réguliers ; protéinurie > 0,5 g/j, hématurie ou insuffisance rénale → biopsie rénale (classes ISN/RPS III-IV prolifératives : traitement d’induction).",
    PNDS, saisie=unique("+Néphropathie lupique", "Néphropathie à IgA", "Néphrotoxicité médicamenteuse", "Infection urinaire basse")))
C(Carte("lup-ov3-cl4", "194-13", "scores", "Classe IV de néphropathie lupique", "unique", 6,
    "Néphropathie lupique, biopsie : prolifération endocapillaire diffuse. Classe ?",
    ["Classe IV"],
    ["Plus de 50 % des glomérules", "Pronostic sévère"],
    "Atteinte diffuse",
    "Classification ISN/RPS : I mésangiale minime, II mésangiale proliférative, III proliférative focale (< 50 % des glomérules), IV proliférative diffuse (≥ 50 %), V extramembraneuse, VI scléreuse (> 90 % de glomérules scléreux) ; III et IV imposent un traitement d’induction (corticoïdes + mycophénolate ou cyclophosphamide).",
    SFNDT, saisie=unique("+Classe IV", "Classe III", "Classe V", "Classe II")))
C(Carte("lup-ov3-aan1", "194-10", "biologie", "Dépistage par les AAN", "unique", 6,
    "Vespertilio, arthralgies, lymphopénie : premier examen immunologique ?",
    ["Anticorps antinucléaires"],
    ["Immunofluorescence indirecte", "Cellules HEp-2"],
    "Dépistage",
    "Suspicion de lupus : dépistage par les anticorps antinucléaires (immunofluorescence indirecte sur cellules HEp-2), très sensibles (≥ 1/80 = critère d’entrée EULAR/ACR 2019) ; s’ils sont positifs : anti-ADN natif, anti-Sm, anti-ENA, complément.",
    PNDS, saisie=unique("+Anticorps antinucléaires", "Anti-ADN natif", "Facteur rhumatoïde et anti-CCP", "Anti-SSA et anti-SSB")))
C(Carte("lup-ov3-aan2", "194-10", "biologie", "AAN négatifs", "unique", 6,
    "Polyarthrite, photosensibilité, AAN négatifs : probabilité d’un lupus ?",
    ["Diagnostic très improbable"],
    ["Critère d’entrée EULAR/ACR", "Sensibilité > 95 %"],
    "Valeur prédictive négative",
    "Les AAN sont présents dans plus de 95 % des lupus : négatifs (immunofluorescence sur HEp-2), ils rendent le diagnostic très improbable et sont le critère d’entrée des critères EULAR/ACR 2019 (≥ 1/80) ; chercher une autre cause de polyarthrite.",
    PNDS, saisie=unique("+Diagnostic très improbable", "Probable si anti-ADN positifs", "Non interprétable", "Confirmé si vespertilio")))
C(Carte("lup-ov3-sapl1", "194-02", "maladies", "SAPL primaire", "unique", 7,
    "Aucune maladie auto-immune, TVP récidivantes, anticoagulant lupique persistant : diagnostic ?",
    ["SAPL primaire"],
    ["Thromboses veineuses", "Anticorps persistants à 12 semaines"],
    "Sans maladie associée",
    "SAPL : thromboses et/ou morbidité obstétricale + anticorps antiphospholipides persistants à 12 semaines (anticoagulant lupique, anticardiolipine, anti-β2GP1). Primaire s’il est isolé, secondaire (associé) s’il accompagne une maladie auto-immune, surtout le lupus ; malgré son nom, l’anticoagulant lupique n’implique pas de lupus.",
    SAPL, saisie=unique("+SAPL primaire", "SAPL secondaire", "Lupus systémique", "Thrombophilie héréditaire")))
C(Carte("lup-ov3-gros1", "194-16", "medicaments", "SAPL thrombotique et grossesse", "unique", 6,
    "SAPL thrombotique sous AVK, grossesse de {5-7} SA : traitement ?",
    ["HBPM curative et aspirine"],
    ["AVK tératogènes", "Relais avant 6 SA"],
    "Pas de passage placentaire",
    "SAPL thrombotique et grossesse : AVK tératogènes (embryopathie entre 6 et 12 SA) → relais par HBPM à dose curative dès le test positif, associée à l’aspirine à faible dose ; AOD contre-indiqués ; surveillance rapprochée (prééclampsie, retard de croissance).",
    SFNDT, saisie=unique("+HBPM curative et aspirine", "Poursuite des AVK", "Apixaban", "Aspirine à faible dose")))
C(Carte("lup-ov3-crit1", "194-07", "seuils", "Contrôle des antiphospholipides", "unique", 7,
    "Trois fausses couches précoces, {anticardiolipines positifs|anticoagulant lupique positif} : contrôle à ?",
    ["12 semaines"],
    ["Persistance des anticorps", "Deux dosages positifs"],
    "Éliminer un anticorps transitoire",
    "Critères du SAPL : anticorps antiphospholipides (anticoagulant lupique, anticardiolipine ou anti-β2GP1 à titre moyen ou élevé) positifs à au moins 2 reprises à 12 semaines d’intervalle, pour écarter une positivité transitoire (infection, médicament) ; trois fausses couches précoces consécutives inexpliquées forment un critère obstétrical.",
    SAPL, saisie=unique("+12 semaines", "6 semaines", "6 mois", "4 semaines")))
C(Carte("lup-ov3-pou1", "194-11", "biologie", "Biologie d’une poussée", "unique", 6,
    "Lupus, C3 et C4 bas, anti-ADN en hausse : interprétation ?",
    ["Poussée lupique"],
    ["Consommation du complément", "Complexes immuns"],
    "Activité de la maladie",
    "Baisse du C3/C4 (consommation par les complexes immuns) et ascension des anti-ADN natifs : marqueurs d’activité, notamment rénale → rechercher une poussée (protéinurie, hématurie, cytopénies). Une hypocomplémentémie isolée et ancienne fait évoquer un déficit congénital (C4, C2).",
    PNDS, saisie=unique("+Poussée lupique", "Déficit en C4", "SAPL associé", "Rémission")))
C(Carte("lup-ov3-rpc1", "194-04", "biologie", "Quantifier la protéinurie", "unique", 6,
    "Lupus récent, bandelette urinaire : protéines {++|+++}. Examen suivant ?",
    ["Rapport protéinurie/créatininurie"],
    ["Échantillon urinaire", "Seuil 0,5 g/g"],
    "Quantification",
    "Lupus : dépistage de l’atteinte rénale par bandelette urinaire, pression artérielle et créatininémie ; une protéinurie à la bandelette est quantifiée par le rapport protéinurie/créatininurie sur échantillon (ou protéinurie des 24 h) ; > 0,5 g/g ou g/24 h → biopsie rénale.",
    PNDS, saisie=unique("+Rapport protéinurie/créatininurie", "Biopsie rénale sans quantification", "Échographie rénale", "Scintigraphie rénale")))

# --- questions nouvelles v69 ---
C(Carte("v69-194-01", "194-05", "signes", "Mains lupiques", "unique", 6,
    "Lupus : où siège l’éruption sur le dos des doigts ?",
    ["Entre les articulations"],
    ["Différence avec la dermatomyosite", "Zone photo-exposée"],
    "Phalanges elles-mêmes",
    "Le lupus aigu respecte les articulations des doigts et touche les espaces entre elles ; les papules de Gottron de la dermatomyosite siègent sur les articulations.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Entre les articulations", "Sur les articulations", "Sous les ongles", "Sur les paumes seules")))
C(Carte("v69-194-02", "194-09", "maladies", "Livedo et AVC", "unique", 7,
    "Livedo racemosa et AVC du sujet jeune : quel syndrome ?",
    ["Syndrome de Sneddon"],
    ["Mailles non fermées", "Antiphospholipides parfois présents"],
    "Artères de petit calibre",
    "Le syndrome de Sneddon associe livedo racemosa et AVC ischémiques répétés, avec ou sans anticorps antiphospholipides.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Syndrome de Sneddon", "Syndrome de Susac", "Syndrome de Cogan", "Syndrome de Frey")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-194-01", "194-01", "sante-publique", "Lupus", "unique", 5,
    "Lupus : première cause de décès tardif ?",
    ["Maladie cardiovasculaire"],
    ["Athérome accéléré", "Corticoïdes"],
    "Santé publique",
    "Précoce : poussée ou infection ; tardif : athérome accéléré, infections, cancers.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+Maladie cardiovasculaire", "Suicide", "Insuffisance hépatique", "Cirrhose")))
C(Carte("v70-194-02", "194-01", "signes", "Lupus", "unique", 5,
    "Lupus : atteinte des séreuses la plus typique avec la pleurésie ?",
    ["Péricardite"],
    ["Douleur positionnelle", "Critère de classification"],
    "Sémiologie",
    "La sérite lupique associe pleurésie et péricardite, corticosensibles.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+Péricardite", "Ascite tuberculeuse", "Méningite purulente", "Hydrocèle")))
C(Carte("v70-194-03", "194-02", "biologie", "Syndrome des antiphospholipides", "unique", 5,
    "SAPL : quel test de coagulation est faussement allongé ?",
    ["TCA"],
    ["Anticoagulant lupique", "Risque de thrombose"],
    "Exploration",
    "L’anticoagulant circulant allonge le TCA in vitro mais fait thromboser in vivo.",
    ("Critères de Sydney 2006 · SAPL", "https://doi.org/10.1111/j.1538-7836.2006.01753.x"), saisie=unique("+TCA", "TP", "INR isolé", "D-dimères")))
C(Carte("v70-194-04", "194-02", "medicaments", "Syndrome des antiphospholipides", "unique", 5,
    "SAPL avec thrombose : anticoagulant au long cours ?",
    ["AVK"],
    ["INR 2-3", "Triple positivité"],
    "Traitement",
    "Les AOD sont déconseillés, surtout si triple positivité ou thrombose artérielle.",
    ("Critères de Sydney 2006 · SAPL", "https://doi.org/10.1111/j.1538-7836.2006.01753.x"), saisie=unique("+AVK", "AOD", "Aspirine seule", "Clopidogrel")))
C(Carte("v70-194-05", "194-02", "medicaments", "Syndrome des antiphospholipides", "unique", 5,
    "SAPL obstétrical : traitement pendant la grossesse ?",
    ["Aspirine et héparine"],
    ["HBPM", "Faible dose"],
    "Repère",
    "Aspirine 100 mg et HBPM pendant la grossesse ; AVK tératogènes.",
    ("Critères de Sydney 2006 · SAPL", "https://doi.org/10.1111/j.1538-7836.2006.01753.x"), saisie=unique("+Aspirine et héparine", "AVK", "AOD", "Progestérone")))
C(Carte("v70-194-06", "194-05", "signes", "Lupus", "unique", 5,
    "Lupus discoïde du cuir chevelu : conséquence ?",
    ["Alopécie cicatricielle"],
    ["Atrophie", "Définitive"],
    "Sémiologie",
    "Le lupus discoïde laisse des cicatrices : perte définitive des cheveux.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Alopécie cicatricielle", "Calvitie réversible", "Poux", "Canitie")))
C(Carte("v70-194-07", "194-05", "signes", "Lupus", "unique", 5,
    "Lupus discoïde : quel relief au centre des plaques ?",
    ["Squames épaisses folliculaires"],
    ["Érythème, atrophie", "Clous"],
    "Sémiologie",
    "Triade : érythème, squames folliculaires, atrophie cicatricielle.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Squames épaisses folliculaires", "Pustules", "Vésicules groupées en bouquet", "Nodules durs")))
C(Carte("v70-194-08", "194-05", "signes", "Lupus", "unique", 5,
    "Lupus : lésions violacées des doigts au froid ?",
    ["Engelures"],
    ["Lupus pernio-like", "Doigts, orteils"],
    "Sémiologie",
    "Le lupus engelure donne des papules violacées douloureuses des extrémités.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Engelures", "Panaris", "Verrues", "Mélanomes")))
C(Carte("v70-194-09", "194-05", "signes", "Lupus", "unique", 5,
    "Lupus profond : quelle couche de la peau est enflammée ?",
    ["Hypoderme"],
    ["Nodules profonds", "Cuvette résiduelle"],
    "Sémiologie",
    "La panniculite lupique atteint l’hypoderme et laisse des dépressions cutanées.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Hypoderme", "Épiderme", "Derme superficiel", "Couche cornée")))
C(Carte("v70-194-10", "194-05", "signes", "Lupus", "unique", 5,
    "Ulcération du palais chez une lupique : particularité ?",
    ["Indolore"],
    ["Critère de classification", "À chercher"],
    "Sémiologie",
    "L’ulcération buccale ou nasale du lupus est souvent indolore, donc à rechercher.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Indolore", "Très douloureuse", "Purulente", "Vésiculeuse")))
C(Carte("v70-194-11", "194-06", "complications", "Lupus", "unique", 5,
    "Glomérulonéphrite lupique la plus grave : quelle classe ISN/RPS ?",
    ["IV"],
    ["Proliférative diffuse", "Dépôts sous-endothéliaux"],
    "Complication",
    "Classes III et IV : prolifératives, corticoïdes + immunosuppresseur ; V : extramembraneuse.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+IV", "I", "II", "V")))
C(Carte("v70-194-12", "194-08", "signes", "Lupus", "unique", 5,
    "Vespertilio : quelle forme générale évoque son nom ?",
    ["Chauve-souris"],
    ["Deux joues et nez", "Ailes"],
    "Sémiologie",
    "Vespertilio signifie chauve-souris : érythème des joues et de la racine du nez.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Chauve-souris", "Loup de mer", "Araignée", "Carte")))
C(Carte("v70-194-13", "194-08", "signes", "Lupus", "unique", 5,
    "Érythème du visage touchant les sillons nasogéniens : diagnostic ?",
    ["Dermite séborrhéique"],
    ["Squames grasses", "Sourcils"],
    "Sémiologie",
    "Dermite séborrhéique : sillons, sourcils, lisière du cuir chevelu ; le lupus les épargne.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Dermite séborrhéique", "Lupus aigu", "Rosacée", "Sarcoïdose")))
C(Carte("v70-194-14", "194-08", "signes", "Lupus", "unique", 5,
    "Érythème violine des paupières plutôt qu’en ailes de papillon : maladie ?",
    ["Dermatomyosite"],
    ["Papules de Gottron", "CPK"],
    "Sémiologie",
    "L’érythème liliacé des paupières supérieures signe la dermatomyosite.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Dermatomyosite", "Lupus", "Rosacée", "Eczéma")))
C(Carte("v70-194-15", "194-08", "medicaments", "Lupus", "unique", 5,
    "Lupus cutané aigu localisé : traitement local ?",
    ["Dermocorticoïde"],
    ["Photoprotection", "Hydroxychloroquine aussi"],
    "Repère",
    "Photoprotection, dermocorticoïde ou tacrolimus local, hydroxychloroquine au fond.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Dermocorticoïde", "Huile essentielle", "Rétinoïde", "Peroxyde de benzoyle")))
C(Carte("v70-194-16", "194-09", "signes", "Livedo", "unique", 5,
    "Livedo physiologique : que fait-il au réchauffement ?",
    ["Disparaît"],
    ["Mailles fines fermées", "Jeune femme"],
    "Sémiologie",
    "Livedo réticulé fin, régulier, effacé au chaud : bénin ; racemosa : persistant, suspect.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Disparaît", "S’aggrave", "Devient purpurique", "S’ulcère")))
C(Carte("v70-194-17", "194-10", "biologie", "Lupus", "unique", 5,
    "Anticorps antinucléaires : titre considéré comme significatif ?",
    ["≥ 1/160"],
    ["Cellules HEp-2", "1/80 dans les critères 2019"],
    "Seuil",
    "En pratique ≥ 1/160 ; les critères EULAR/ACR 2019 exigent au moins 1/80.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+≥ 1/160", "≥ 1/10", "≥ 1/40", "Seulement 1/5000")))
C(Carte("v70-194-18", "194-10", "biologie", "Lupus", "unique", 5,
    "Critères EULAR/ACR 2019 du lupus : critère d’entrée obligatoire ?",
    ["AAN ≥ 1/80"],
    ["Au moins une fois", "Puis 10 points"],
    "Biologie",
    "Sans AAN ≥ 1/80, on ne classe pas en lupus ; ensuite score ≥ 10.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+AAN ≥ 1/80", "Vespertilio", "Anti-Sm", "Protéinurie")))
C(Carte("v70-194-19", "194-10", "biologie", "Lupus", "unique", 5,
    "Anti-SSA chez une femme enceinte : risque pour le fœtus ?",
    ["Bloc auriculo-ventriculaire"],
    ["Lupus néonatal", "Échographies dès 16 SA"],
    "Biologie",
    "Risque de BAV congénital ≈ 1-2 % : surveillance du rythme fœtal de 16 à 26 SA.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+Bloc auriculo-ventriculaire", "Spina bifida", "Hémophilie", "Fermeture du tube neural")))
C(Carte("v70-194-20", "194-10", "biologie", "Lupus", "unique", 5,
    "Anticorps anti-histones isolés : quel lupus ?",
    ["Induit par un médicament"],
    ["Minocycline, isoniazide", "Arrêt"],
    "Biologie",
    "Lupus induit : anti-histones, pas d’atteinte rénale, guérison à l’arrêt.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+Induit par un médicament", "Néonatal", "Discoïde", "Rénal")))
C(Carte("v70-194-21", "194-12", "biologie", "Lupus", "unique", 6,
    "Biopsie rénale lupique : aspect en immunofluorescence ?",
    ["Dépôts « full house »"],
    ["IgG, IgA, IgM, C3, C1q", "Granuleux"],
    "Biologie",
    "Dépôts de toutes les classes et du complément : très évocateurs du lupus.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Dépôts « full house »", "Aucun dépôt visible", "IgA isolées", "Dépôts linéaires")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-194-22", "194-01", "medicaments", "Lupus systémique", "unique", 5,
    "Lupus : quel organe surveiller sous hydroxychloroquine ?",
    ["Rétine"],
    ["Dose ≤ 5 mg/kg/j", "Champ visuel et OCT"],
    "Anatomie",
    "Contrôle annuel après 5 ans de traitement, plus tôt si facteur de risque.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+Rétine", "Rein", "Poumon", "Thyroïde")))
C(Carte("v70-194-23", "194-06", "complications", "Lupus systémique", "unique", 6,
    "Nouveau-né d’une mère avec anti-SSA : quel trouble cardiaque ?",
    ["Bloc auriculoventriculaire"],
    ["Dépistage échographique", "16 à 26 SA"],
    "Complication",
    "Il touche 1 à 2 % des fœtus exposés et reste définitif.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+Bloc auriculoventriculaire", "Tétralogie de Fallot", "Fibrillation atriale", "Communication interventriculaire")))
C(Carte("v70-194-24", "194-06", "medicaments", "Lupus systémique", "unique", 6,
    "Lupus : quelle contraception éviter en cas d’antiphospholipides ?",
    ["Œstroprogestative"],
    ["Risque de thrombose", "Aussi si lupus actif"],
    "Traitement",
    "Progestatif seul ou dispositif intra-utérin conviennent.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+Œstroprogestative", "DIU au cuivre", "Microprogestative", "Implant")))
C(Carte("v70-194-25", "194-07", "signes", "SAPL", "unique", 7,
    "SAPL : quelle marque cutanée en mailles non fermées ?",
    ["Livedo racemosa"],
    ["Tronc et cuisses", "Lié aux AVC"],
    "Sémiologie",
    "Avec des AVC répétés, il définit le syndrome de Sneddon.",
    ("Critères de Sydney 2006 · SAPL", "https://doi.org/10.1111/j.1538-7836.2006.01753.x"), saisie=unique("+Livedo racemosa", "Érythème noueux", "Vitiligo", "Lichen plan")))
C(Carte("v70-194-26", "194-13", "biologie", "Néphropathie lupique", "unique", 6,
    "Dépister une néphrite lupique : quel examen à chaque consultation ?",
    ["Protéinurie sur créatininurie"],
    ["Asymptomatique au début", "Hématurie associée"],
    "Exploration",
    "Biopsie dès 0,5 g/g confirmée.",
    ("PNDS Lupus 2024", "https://www.sfndt.org/sites/www.sfndt.org/files/medias/documents/2024-03/PNDS%20Lupus%202024.pdf"), saisie=unique("+Protéinurie sur créatininurie", "Échographie rénale", "Scanner rénal", "Clairance de l’inuline")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-194-27", "194-02", "complications", "Syndrome des antiphospholipides", "unique", 7,
    "Thromboses de trois organes en moins d’une semaine : quelle forme de SAPL ?",
    ["Catastrophique"],
    ["Microthromboses", "Réanimation"],
    "Complication",
    "Anticoagulation, corticoïdes, échanges plasmatiques.",
    ("Critères de Sydney 2006 · SAPL", "https://doi.org/10.1111/j.1538-7836.2006.01753.x"), saisie=unique("+Catastrophique", "Obstétricale", "Séronégative", "Néonatale")))
C(Carte("v70-194-28", "194-02", "seuils", "Syndrome des antiphospholipides", "unique", 7,
    "Antiphospholipides : à quel intervalle confirmer leur présence ?",
    ["12 semaines"],
    ["Deux dosages positifs", "Éviter les anticorps transitoires"],
    "Durée",
    "Une infection peut en faire apparaître passagèrement.",
    ("Critères de Sydney 2006 · SAPL", "https://doi.org/10.1111/j.1538-7836.2006.01753.x"), saisie=unique("+12 semaines", "2 semaines", "4 semaines", "1 an")))
C(Carte("v70-194-29", "194-08", "signes", "Vespertilio", "unique", 5,
    "Vespertilio : quelle zone du nez au menton est épargnée ?",
    ["Sillons nasogéniens"],
    ["Critère contre la dermite séborrhéique", "Masque de loup"],
    "Sémiologie",
    "Les zones photo-exposées sont touchées.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Sillons nasogéniens", "Pommettes", "Racine du nez", "Paupières supérieures")))
C(Carte("v70-194-30", "194-09", "signes", "Livedo", "unique", 7,
    "Livedo physiologique : comment sont les mailles ?",
    ["Fermées et régulières"],
    ["Froid", "Disparaît au réchauffement"],
    "Sémiologie",
    "Il touche surtout la femme jeune.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Fermées et régulières", "Ouvertes et irrégulières", "Pointillées", "En damier noir")))
C(Carte("v70-194-31", "194-12", "imagerie", "Lupus", "unique", 7,
    "Glomérulonéphrite lupique : quelle classe est la plus sévère ?",
    ["Classe IV"],
    ["Diffuse et proliférative", "Biopsie rénale"],
    "Imagerie",
    "Traitement d’attaque par corticoïdes et immunosuppresseur.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Classe IV", "Classe I", "Classe II", "Classe V")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-194-32", "194-07", "seuils", "SAPL", "unique", 8,
    "SAPL : quel taux d’anticardiolipine compte dans les critères ?",
    ["Plus de 40 unités"],
    ["IgG ou IgM", "Deux dosages espacés"],
    "Seuil",
    "Les taux faibles et passagers suivent souvent une infection.",
    ("Critères de Sydney 2006 · SAPL", "https://doi.org/10.1111/j.1538-7836.2006.01753.x"), saisie=unique("+Plus de 40 unités", "Plus de 4 unités", "Plus de 400 unités", "Tout taux détectable")))
C(Carte("v70-194-33", "194-15", "prises-en-charge", "Lupus", "unique", 7,
    "Hydroxychloroquine bien tolérée : à partir de quand le contrôle rétinien annuel ?",
    ["Après 5 ans"],
    ["Examen initial d’abord", "Dose adaptée au poids"],
    "Délai",
    "Dose ≤ 5 mg/kg ; plus tôt en cas d’insuffisance rénale.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+Après 5 ans", "Après 1 mois", "Après 20 ans", "Jamais")))
C(Carte("v70-194-34", "194-16", "medicaments", "SAPL", "unique", 7,
    "SAPL obstétrical sans thrombose : quelle dose d’HBPM pendant la grossesse ?",
    ["Préventive"],
    ["Aspirine associée", "Poursuivre 6 semaines après"],
    "Traitement",
    "Curative si une thrombose a déjà eu lieu.",
    ("Critères de Sydney 2006 · SAPL", "https://doi.org/10.1111/j.1538-7836.2006.01753.x"), saisie=unique("+Préventive", "Curative", "Curative après 28 SA", "Doublée")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-194-35", "194-01", "sante-publique", "Lupus", "unique", 7,
    "Lupus systémique : quelle population a les formes les plus sévères ?",
    ["Personnes à peau noire"],
    ["Prévalence aussi plus élevée", "Atteinte rénale fréquente"],
    "Santé publique",
    "Antilles : prévalence plus forte qu’en métropole.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+Personnes à peau noire", "Hommes scandinaves", "Personnes âgées", "Fumeurs asiatiques")))
C(Carte("v70-194-36", "194-05", "signes", "Lupus", "unique", 7,
    "Lupus : quel signe des ongles se voit à l’œil nu ou au dermatoscope ?",
    ["Hémorragies en flammèches"],
    ["Télangiectasies péri-unguéales", "Lit de l’ongle"],
    "Sémiologie",
    "À distinguer d’une endocardite.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Hémorragies en flammèches", "Lignes de Beau", "Dé à coudre", "Ongles jaunes")))
C(Carte("v70-194-37", "194-05", "signes", "Lupus", "unique", 7,
    "Lupus en poussée : quelle chute de cheveux régresse avec le traitement ?",
    ["Alopécie diffuse non cicatricielle"],
    ["Cheveux courts cassants en lisière", "Réversible"],
    "Sémiologie",
    "Le lupus discoïde, lui, détruit le follicule.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Alopécie diffuse non cicatricielle", "Alopécie cicatricielle", "Pelade décalvante", "Teigne inflammatoire")))
C(Carte("v70-194-38", "194-10", "biologie", "Lupus", "unique", 7,
    "Anticorps anti-nucléaires d’aspect centromérique : quelle maladie évoquer ?",
    ["Sclérodermie limitée"],
    ["Raynaud et télangiectasies", "Hypertension pulmonaire"],
    "Biologie",
    "Ex-CREST.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+Sclérodermie limitée", "Lupus discoïde", "Maladie de Horton", "Polyarthrite rhumatoïde")))

# --- questions nouvelles v70, lot 8 ---
C(Carte("v70-194-39", "194-10", "biologie", "Lupus systémique", "unique", 7,
    "Anti-Sm : quel intérêt dans le lupus ?",
    ["Très spécifique, peu sensible"],
    ["Présent chez un malade sur cinq", "Un des anti-ENA"],
    "Biologie",
    "Compte dans les critères de 2019.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+Très spécifique, peu sensible", "Très sensible, peu spécifique", "Suivi de l’activité", "Dépistage de masse")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-194-40", "194-08", "signes", "Lupus", "unique", 7,
    "Érythème malaire du lupus : quelle trace laisse-t-il après la poussée ?",
    ["Aucune"],
    ["Lupus discoïde : cicatriciel", "Quelques jours"],
    "Sémiologie",
    "À distinguer du lupus chronique.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Aucune", "Cicatrice atrophique", "Tache brune définitive", "Télangiectasies")))
C(Carte("v70-194-41", "194-11", "biologie", "Lupus", "unique", 7,
    "Lupus et thrombopénie sans infection : quel mécanisme ?",
    ["Destruction auto-immune"],
    ["Anticorps antiplaquettes", "Moelle riche"],
    "Biologie",
    "SAPL à chercher.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+Destruction auto-immune", "Défaut de production", "Hypersplénisme alcoolique", "Fuite rénale")))
C(Carte("v70-194-42", "194-12", "imagerie", "Lupus", "unique", 7,
    "Rein lupique : quelles immunoglobulines fixe la biopsie ?",
    ["IgG, IgA et IgM"],
    ["C3 et C1q associés", "Immunofluorescence"],
    "Imagerie",
    "Berger : IgA prédominantes.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+IgG, IgA et IgM", "IgA seules", "IgG4 seules", "Aucune")))
C(Carte("v70-194-43", "194-13", "complications", "Lupus", "unique", 7,
    "Néphropathie lupique de classe V : quel syndrome domine ?",
    ["Néphrotique"],
    ["Extramembraneuse", "Risque de thrombose"],
    "Complication",
    "Classe IV : hématurie, HTA.",
    ("PNDS Lupus 2024", "https://www.sfndt.org/sites/www.sfndt.org/files/medias/documents/2024-03/PNDS%20Lupus%202024.pdf"), saisie=unique("+Néphrotique", "Néphritique aigu", "Tubulaire", "Hépatorénal")))
C(Carte("v70-194-44", "194-13", "medicaments", "Lupus", "unique", 7,
    "Néphrite lupique proliférative : quel immunosuppresseur d’attaque ?",
    ["Mycophénolate"],
    ["Avec corticoïdes", "Ou cyclophosphamide"],
    "Traitement",
    "Hydroxychloroquine toujours associée.",
    ("PNDS Lupus 2024", "https://www.sfndt.org/sites/www.sfndt.org/files/medias/documents/2024-03/PNDS%20Lupus%202024.pdf"), saisie=unique("+Mycophénolate", "Ciclosporine seule", "Léflunomide", "Sulfasalazine")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-194-45", "194-03", "signes", "Lupus", "unique", 7,
    "Lupus induit par un médicament : quel terrain typique ?",
    ["Âgé, sans atteinte rénale"],
    ["Anticorps anti-histones", "Minocycline, isoniazide"],
    "Sémiologie",
    "Guérit à l’arrêt.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+Âgé, sans atteinte rénale", "Jeune, avec néphrite", "Enfant, avec rash", "Jeune homme, avec psychose")))
C(Carte("v70-194-46", "194-09", "signes", "Livedo", "unique", 7,
    "Livedo racemosa : quelle particularité au réchauffement ?",
    ["Il persiste"],
    ["Mailles ouvertes", "Tronc et membres"],
    "Sémiologie",
    "Le livedo physiologique s’efface.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Il persiste", "Il disparaît", "Il devient bulleux", "Il blanchit")))
C(Carte("v70-194-47", "194-14", "complications", "Lupus", "unique", 7,
    "Lupus : quelle première cause de mortalité précoce ?",
    ["Infection"],
    ["Corticoïdes, immunosuppresseurs", "Vacciner"],
    "Complication",
    "Tardive : cardiovasculaire.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+Infection", "Cancer du côlon", "Hémorragie", "Suicide")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-194-48", "194-01", "biologie", "Lupus", "unique", 7,
    "Lupus : quelle anémie est directement immunologique ?",
    ["Hémolytique à Coombs positif"],
    ["Réticulocytes élevés", "IgG et complément"],
    "Biologie",
    "Avec thrombopénie : syndrome d’Evans.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+Hémolytique à Coombs positif", "Microangiopathique héréditaire", "Mégaloblastique", "Sidéroblastique")))
C(Carte("v70-194-49", "194-06", "seuils", "Lupus", "unique", 6,
    "Lupus : à quel âge débute-t-il le plus souvent ?",
    ["15 à 45 ans"],
    ["Neuf femmes pour un homme", "Période d’activité génitale"],
    "Repère",
    "Les formes pédiatriques sont plus graves.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+15 à 45 ans", "60 à 80 ans", "0 à 5 ans", "50 à 70 ans")))
C(Carte("v70-194-50", "194-08", "signes", "Lupus cutané", "unique", 7,
    "Photo de vespertilio : quelle lésion élémentaire absente l’oppose à la rosacée ?",
    ["Pustule"],
    ["Rosacée : papules inflammatoires", "Flushs"],
    "Sémiologie",
    "La rosacée comporte aussi des télangiectasies.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Pustule", "Rougeur", "Squame", "Œdème")))
C(Carte("v70-194-51", "194-10", "biologie", "Anticorps antinucléaires", "unique", 7,
    "AAN d’aspect homogène en immunofluorescence : quelle cible évoquer ?",
    ["ADN natif"],
    ["Tout le noyau brille", "Lupus"],
    "Biologie",
    "Aspect moucheté : antigènes solubles.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+ADN natif", "Centromère", "Mitochondrie", "Muscle lisse")))
C(Carte("v70-194-52", "194-10", "biologie", "Anticorps antinucléaires", "unique", 7,
    "AAN mouchetés : quel test demander pour en préciser la cible ?",
    ["Anti-antigènes nucléaires solubles"],
    ["SSA, Sm, RNP", "Ancien nom : ENA"],
    "Exploration",
    "L’anti-Sm est très spécifique du lupus.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+Anti-antigènes nucléaires solubles", "Anticardiolipides", "Anti-CCP", "Anti-GBM")))
C(Carte("v71-194-01", "194-16", "medicaments", "SAPL thrombotique", "unique", 6,
    "Syndrome des antiphospholipides avec thrombose : quel anticoagulant au long cours ?",
    ["Antivitamine K"],
    ["INR cible 2 à 3", "Anticoagulants directs à éviter"],
    "Traitement",
    "Les anticoagulants oraux directs exposent à plus de récidives artérielles, surtout en cas de triple positivité.",
    ("Critères de Sydney 2006 · SAPL", "https://doi.org/10.1111/j.1538-7836.2006.01753.x"), saisie=unique("+Antivitamine K", "Rivaroxaban", "Dabigatran", "Clopidogrel")))
C(Carte("v71-194-02", "194-09", "signes", "Livedo banal", "unique", 4,
    "Comment un livedo physiologique réagit-il à la chaleur ?",
    ["Il disparaît"],
    ["Mailles fermées", "Femme jeune, froid"],
    "Réaction",
    "Un livedo qui persiste au chaud doit être exploré.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Il disparaît", "Il s’étend", "Il devient purpurique", "Il reste fixe")))
C(Carte("v71-194-03", "194-09", "signes", "Livedo suspect", "unique", 5,
    "Quel comportement au chaud rend un livedo suspect ?",
    ["Il persiste"],
    ["Mailles ouvertes", "AVC, fausses couches"],
    "Comportement",
    "Avec un AVC, on parle de syndrome de Sneddon.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Il persiste", "Il disparaît", "Il pâlit", "Il migre")))
C(Carte("v71-194-04", "194-09", "biologie", "Mailles et caillots", "unique", 6,
    "Quels anticorps chercher devant un livedo aux mailles irrégulières ?",
    ["Antiphospholipides"],
    ["Thromboses", "Trois dosages"],
    "Anticorps",
    "Anticoagulant circulant, anticardiolipine et anti-bêta-2-GP1, à refaire à 12 semaines.",
    ("CEDEF · Référentiel de dermatologie", "https://www.sfdermato.org/page-54-referentiel-de-dermatologie"), saisie=unique("+Antiphospholipides", "Anti-CCP", "Anti-TPO", "Antimitochondries")))
C(Carte("v71-194-05", "194-15", "medicaments", "Rétine à contrôler", "unique", 4,
    "Quel suivi spécialisé impose l’hydroxychloroquine ?",
    ["Suivi ophtalmologique"],
    ["Rétinopathie en œil de bœuf", "OCT et champ visuel"],
    "Suivi",
    "Annuel après cinq ans, plus tôt en cas d’insuffisance rénale.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+Suivi ophtalmologique", "Suivi dentaire", "Suivi auditif", "Suivi pulmonaire")))
C(Carte("v71-194-06", "194-16", "seuils", "Cible d’AVK", "unique", 4,
    "SAPL et phlébite : quelle cible d’INR retenir ?",
    ["INR entre 2 et 3"],
    ["Traitement au long cours", "Warfarine"],
    "Cible",
    "Une cible plus haute n’a pas fait mieux dans les essais.",
    ("Critères de Sydney 2006 · SAPL", "https://doi.org/10.1111/j.1538-7836.2006.01753.x"), saisie=unique("+INR entre 2 et 3", "INR entre 1 et 2", "INR entre 4 et 5", "INR au-dessus de 5")))
C(Carte("v71-194-07", "194-16", "medicaments", "Pas d’AOD ici", "unique", 5,
    "Triple positivité et thrombose : quel anticoagulant choisir ?",
    ["Antivitamine K"],
    ["INR surveillé", "AOD déconseillés"],
    "Classe",
    "Sous rivaroxaban, les accidents artériels étaient plus nombreux.",
    ("Critères de Sydney 2006 · SAPL", "https://doi.org/10.1111/j.1538-7836.2006.01753.x"), saisie=unique("+Antivitamine K", "Rivaroxaban", "Aspirine seule", "Dabigatran")))
C(Carte("v71-194-08", "194-16", "medicaments", "Fausses couches et SAPL", "unique", 6,
    "SAPL avec pertes fœtales mais sans thrombose : quelle dose d’HBPM enceinte ?",
    ["Dose préventive"],
    ["Avec aspirine", "Poursuivie en post-partum"],
    "Dose",
    "Une thrombose antérieure ferait passer à une dose curative.",
    ("Critères de Sydney 2006 · SAPL", "https://doi.org/10.1111/j.1538-7836.2006.01753.x"), saisie=unique("+Dose préventive", "Dose curative", "Dose unique hebdomadaire", "Dose de charge")))
C(Carte("v71-194-09", "194-07", "signes", "Des mailles brisées", "unique", 4,
    "AVC à 35 ans et réseau violacé irrégulier des cuisses : quel signe cutané ?",
    ["Livedo racemosa"],
    ["Mailles ouvertes", "Syndrome de Sneddon"],
    "Signe",
    "Avec un AVC, il évoque le syndrome de Sneddon.",
    ("Critères de Sydney 2006 · SAPL", "https://doi.org/10.1111/j.1538-7836.2006.01753.x"), saisie=unique("+Livedo racemosa", "Erythema ab igne", "Livedo réticulaire du froid", "Purpura rhumatoïde")))
C(Carte("v71-194-10", "194-07", "seuils", "Un anticorps à titre suffisant", "unique", 5,
    "IgG anticardiolipines à 25 unités après une phlébite : quel taux faudrait-il ?",
    ["Plus de 40 unités"],
    ["Contrôle à 12 semaines", "ELISA"],
    "Taux",
    "Le résultat doit être confirmé à 12 semaines.",
    ("Critères de Sydney 2006 · SAPL", "https://doi.org/10.1111/j.1538-7836.2006.01753.x"), saisie=unique("+Plus de 40 unités", "Plus de 5 unités", "Plus de 10 unités", "Plus de 1 000 unités")))
C(Carte("v71-194-11", "194-03", "medicaments", "La minocycline ou l’isoniazide", "unique", 4,
    "Arthralgies et anti-histones sous isoniazide : quel profil de malade ?",
    ["Âgé, sans atteinte rénale"],
    ["Réversible à l’arrêt", "Anti-ADN absents"],
    "Profil",
    "Il guérit en arrêtant le médicament.",
    ("HAS · PNDS lupus systémique", "https://www.has-sante.fr/jcms/c_2751893/fr/pnds-lupus-systemique"), saisie=unique("+Âgé, sans atteinte rénale", "Jeune femme, avec néphrite lupique", "Enfant, avec convulsions", "Femme enceinte, avec thromboses")))
