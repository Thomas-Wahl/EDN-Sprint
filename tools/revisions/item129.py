"""Item 129 · Arthrose."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

COFER = ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr")
OARSI = ("Bannuru RR et al. OARSI guidelines for the non-surgical management of knee, hip, and polyarticular osteoarthritis. Osteoarthritis Cartilage 2019;27:1578-89", "https://doi.org/10.1016/j.joca.2019.06.011")
SFR = ("SFR · Recommandations pour la prise en charge de la gonarthrose et de la coxarthrose, 2020", "https://sfr.larhumatologie.fr")
HAS = ("HAS · Avis de la commission de la transparence : anti-arthrosiques symptomatiques d’action lente (2013) et acide hyaluronique (2017)", "https://www.has-sante.fr")

LOT = Lot(items=[129], theme={129: "rhumato"}, icone={129: "joint"}, etiquette={129: "Arthrose"})
C = LOT.cartes.append

C(Carte("arth-def", "129-01", "maladies", "Définition de l’arthrose", "multi", 1,
    "Composantes de la maladie arthrosique ?",
    ["Dégradation du cartilage, remodelage de l’os sous-chondral, ostéophytes, synovite"],
    ["Maladie de l’articulation entière", "Genou, hanche, mains, rachis"],
    "Définition",
    "L’arthrose est une maladie de toute l’articulation : dégradation progressive du cartilage, remodelage de l’os sous-chondral (condensation, géodes), production d’ostéophytes, inflammation synoviale à bas bruit lors des poussées, atteinte des ménisques et du capsule-ligaments. Principales localisations : genou (gonarthrose), hanche (coxarthrose), mains (interphalangiennes distales et proximales, base du pouce), rachis cervical et lombaire, plus rarement épaule et cheville.",
    COFER, saisie=multiple("+Dégradation du cartilage", "+Ostéophytes", "+Condensation de l’os sous-chondral", "Rétraction capsulaire", "Érosions marginales précoces", "Dépôts d’urate systématiques")))
C(Carte("arth-prevalence", "129-02", "sante-publique", "Prévalence de l’arthrose", "truefalse", 2,
    "Prévalence de l’arthrose : vrai ou faux ?",
    ["Maladie articulaire la plus fréquente, millions de Français, augmente avec l’âge"],
    ["Radiologique ou symptomatique", "Handicap"],
    "Prévalence",
    "L’arthrose est la plus fréquente des maladies articulaires : environ 10 millions de personnes en France, dont une partie symptomatique. Sa prévalence augmente avec l’âge ; l’arthrose radiologique est bien plus fréquente que l’arthrose symptomatique. C’est une cause majeure de douleur chronique et de handicap chez le sujet âgé, et un enjeu de santé publique croissant (vieillissement, obésité).",
    COFER, saisie=vrai_faux("V C’est la maladie articulaire la plus fréquente | C’est une maladie articulaire rare", "V Sa prévalence augmente avec l’âge | Sa prévalence diminue avec l’âge", "F L’arthrose radiologique est habituellement symptomatique | L’arthrose radiologique est souvent asymptomatique", "F Elle touche surtout l’enfant | Elle touche surtout le sujet âgé")))
C(Carte("arth-localisations", "129-03", "sante-publique", "Épidémiologie des localisations", "match", 3,
    "Associe chaque localisation arthrosique à sa caractéristique épidémiologique.",
    ["Mains : la plus fréquente radiologiquement, femme ; genou : plus fréquent que la hanche, femme obèse ; hanche : sex-ratio proche de 1"],
    ["Prédominance féminine", "Obésité"],
    "Localisations",
    "L’arthrose digitale est la plus fréquente sur le plan radiologique, nettement féminine, souvent après la ménopause. La gonarthrose symptomatique est plus fréquente que la coxarthrose et prédomine chez la femme, en lien fort avec l’obésité. La coxarthrose a un sex-ratio proche de 1 et est plus souvent secondaire à une anomalie architecturale (dysplasie). L’omarthrose est rare.",
    COFER, saisie=appariement(("Arthrose digitale", "La plus fréquente radiologiquement"), ("Gonarthrose", "Liée fortement à l’obésité"), ("Coxarthrose", "Sex-ratio proche de 1"), ("Omarthrose", "Localisation rare"))))
C(Carte("arth-physio", "129-04", "mecanismes", "Physiopathologie de l’arthrose", "truefalse", 3,
    "Physiopathologie de l’arthrose : vrai ou faux ?",
    ["Déséquilibre synthèse-dégradation du cartilage, métalloprotéases, cytokines, contraintes mécaniques"],
    ["Chondrocyte", "IL-1"],
    "Physiopathologie",
    "L’arthrose résulte d’un déséquilibre entre synthèse et dégradation de la matrice cartilagineuse par les chondrocytes, sous l’effet de contraintes mécaniques excessives ou d’un cartilage fragile : production d’enzymes protéolytiques (métalloprotéases, agrécanases) et de cytokines pro-inflammatoires (IL-1, TNF-α), fissuration puis disparition du cartilage ; l’os sous-chondral se remodèle (condensation, géodes, ostéophytes) et la synoviale s’inflamme par poussées (épanchement). Ce n’est pas une simple usure passive liée à l’âge.",
    COFER, saisie=vrai_faux("V Les métalloprotéases dégradent la matrice cartilagineuse | Les métalloprotéases protègent la matrice cartilagineuse", "V Les contraintes mécaniques favorisent l’arthrose | Les contraintes mécaniques protègent de l’arthrose", "F L’arthrose est une simple usure sans phénomène biologique | L’arthrose associe des phénomènes mécaniques et biologiques", "V La synoviale peut s’inflammer lors des poussées | La synoviale ne s’inflamme pas")))
C(Carte("arth-fdr", "129-05", "etiologies", "Facteurs de risque de l’arthrose", "multi", 1,
    "Facteurs de risque d’arthrose ?",
    ["Âge, sexe féminin, obésité, troubles architecturaux, traumatisme, ménisectomie, génétique"],
    ["Genou", "Profession"],
    "Facteurs de risque",
    "Facteurs de risque : âge, sexe féminin (genou, mains), obésité (genou surtout, mais aussi mains via le syndrome métabolique), facteurs génétiques, anomalies architecturales (dysplasie de hanche, conflit fémoro-acétabulaire, genu varum ou valgum), antécédents de traumatisme articulaire, de fracture articulaire, de ménisectomie ou de rupture ligamentaire, activités professionnelles ou sportives (port de charges, agenouillement, sports pivots à haut niveau).",
    COFER, saisie=multiple("+Obésité", "+Ménisectomie ancienne", "Genu flexum isolé", "+Dysplasie de hanche", "Ostéoporose", "Tabagisme protecteur")))
C(Carte("arth-secondaire-causes", "129-06", "etiologies", "Arthroses secondaires et génétiques", "match", 3,
    "Associe chaque cause d’arthrose secondaire à sa localisation évocatrice.",
    ["Hémochromatose : MCP 2 et 3 ; chondrocalcinose : poignet, genou ; dysplasie : hanche ; acromégalie"],
    ["Localisation atypique", "Sujet jeune"],
    "Arthroses secondaires",
    "Causes d’arthrose secondaire : anomalies architecturales (dysplasie de hanche, conflit fémoro-acétabulaire, épiphysiolyse), séquelles d’arthrite (septique, PR), ostéonécrose, traumatismes, chondrocalcinose (poignet, genou fémoropatellaire), hémochromatose (2e et 3e métacarpophalangiennes avec crochets), acromégalie, ochronose, hémophilie (hémarthroses), maladie de Paget, maladies génétiques du collagène (dysplasies spondylo-épiphysaires). Y penser devant une arthrose jeune ou de localisation inhabituelle.",
    COFER, saisie=appariement(("Hémochromatose", "Métacarpophalangiennes 2 et 3"), ("Chondrocalcinose", "Poignet et fémoropatellaire"), ("Dysplasie congénitale", "Hanche"), ("Hémophilie", "Hémarthroses répétées"))))
C(Carte("arth-diag-sites", "129-07", "signes", "Diagnostic clinique selon la localisation", "match", 1,
    "Associe chaque tableau à la localisation arthrosique.",
    ["Douleur inguinale et rotation interne limitée : coxarthrose ; nodules d’Heberden : arthrose digitale"],
    ["Douleur mécanique", "Pli de l’aine"],
    "Clinique",
    "Coxarthrose : douleur mécanique du pli de l’aine irradiant à la face antérieure de la cuisse jusqu’au genou, boiterie, limitation précoce de la rotation interne puis de la flexion et de l’abduction. Gonarthrose : douleur mécanique du genou (interne, externe ou antérieure à la descente des escaliers pour l’atteinte fémoropatellaire), épanchement mécanique, craquements, flessum, déformation en varus ou valgus. Arthrose digitale : nodules d’Heberden (interphalangiennes distales), de Bouchard (proximales), rhizarthrose (base du pouce, aspect en M).",
    COFER, saisie=appariement(("Douleur du pli de l’aine, rotation interne limitée", "Coxarthrose"), ("Douleur à la descente des escaliers", "Arthrose fémoropatellaire"), ("Nodules des interphalangiennes distales", "Nodules d’Heberden"), ("Douleur de la base du pouce", "Rhizarthrose"))))
C(Carte("arth-differentiels-sites", "129-08", "maladies", "Diagnostics différentiels par localisation", "match", 2,
    "Associe chaque localisation au diagnostic différentiel à évoquer.",
    ["Hanche : cruralgie, ostéonécrose ; genou : douleur projetée de hanche, ménisque ; doigts : rhumatisme psoriasique, PR"],
    ["Examen de la hanche", "IPD"],
    "Différentiels",
    "Coxarthrose : cruralgie (L3, L4), ostéonécrose de la tête fémorale, fracture de fatigue, tendinopathie du moyen fessier (douleur trochantérienne), coxite inflammatoire. Gonarthrose : douleur projetée d’une atteinte de hanche (toujours examiner la hanche), lésion méniscale, ostéonécrose du condyle, arthrite, algodystrophie. Arthrose digitale : rhumatisme psoriasique (qui touche aussi les IPD, mais inflammatoire et érosif), polyarthrite rhumatoïde (MCP, IPP, inflammatoire, épargne les IPD), goutte, chondrocalcinose.",
    COFER, saisie=appariement(("Douleur de cuisse irradiant de L3", "Cruralgie"), ("Douleur du genou avec hanche raide", "Coxarthrose à douleur projetée"), ("Atteinte inflammatoire des IPD avec psoriasis", "Rhumatisme psoriasique"), ("Synovites des MCP et IPP", "Polyarthrite rhumatoïde"))))
C(Carte("arth-imagerie-indic", "129-09", "imagerie", "Indication de l’imagerie", "truefalse", 1,
    "Imagerie de l’arthrose : vrai ou faux ?",
    ["Radiographies standard suffisent ; pas d’IRM pour le diagnostic ; mains : radiographie non systématique"],
    ["En charge", "IRM si doute"],
    "Imagerie",
    "Le diagnostic d’arthrose de la hanche ou du genou repose sur la clinique et les radiographies standard (genou en charge). L’IRM et le scanner n’ont pas d’indication pour le diagnostic de l’arthrose ; ils sont réservés aux doutes diagnostiques (ostéonécrose, fissure, tumeur) ou au bilan préopératoire. Pour l’arthrose digitale typique, les radiographies ne sont pas indispensables (utiles si doute ou forme érosive). Les clichés ne sont pas répétés systématiquement.",
    COFER, saisie=vrai_faux("V Les radiographies standard suffisent pour une gonarthrose | Une IRM est nécessaire pour une gonarthrose", "F Une IRM est indispensable au diagnostic de coxarthrose | L’IRM n’est pas nécessaire au diagnostic de coxarthrose", "V Les radiographies du genou se font en charge | Les radiographies du genou se font couché", "F Les radiographies sont répétées tous les 6 mois | Les radiographies ne sont pas répétées systématiquement")))
C(Carte("arth-radio", "129-10", "imagerie", "Sémiologie radiographique de l’arthrose", "multi", 1,
    "Quatre signes radiographiques de l’arthrose ?",
    ["Pincement localisé de l’interligne, ostéophytes, condensation sous-chondrale, géodes"],
    ["Pas de déminéralisation", "Pas d’érosion"],
    "Radiographie",
    "Les quatre signes radiographiques élémentaires de l’arthrose sont : le pincement localisé de l’interligne articulaire (zone de contrainte), les ostéophytes (production osseuse marginale), la condensation de l’os sous-chondral et les géodes sous-chondrales. Il n’y a pas de déminéralisation épiphysaire ni d’érosion marginale (qui orientent vers une arthrite), sauf dans l’arthrose digitale érosive.",
    COFER, saisie=multiple("Élargissement de l’interligne", "+Ostéophytes", "+Condensation sous-chondrale", "+Géodes sous-chondrales", "Déminéralisation en bande", "Érosions marginales")))
C(Carte("arth-radio-hanche", "129-11", "imagerie", "Radiographie de coxarthrose", "single", 2,
    "Pincement supéroexterne, ostéophyte et géodes du cotyle : diagnostic ?",
    ["Coxarthrose"],
    ["Bassin de face", "Faux profil de Lequesne"],
    "Maladie dégénérative",
    "Radiographie de coxarthrose (bassin de face debout et faux profil de Lequesne) : pincement de l’interligne coxofémoral, le plus souvent supéroexterne (forme la plus fréquente, souvent sur dysplasie), plus rarement supéro-interne ou global (concentrique), ostéophytes du toit du cotyle et en collerette autour de la tête fémorale, condensation et géodes du toit et de la tête.",
    COFER, saisie=unique("+Coxarthrose", "Ostéonécrose de la tête fémorale", "Coxite inflammatoire", "Fracture du col fémoral")))
C(Carte("arth-radio-genou", "129-12", "imagerie", "Radiographie de gonarthrose", "single", 2,
    "Genou en charge : pincement fémorotibial médial et ostéophytes. Diagnostic ?",
    ["Gonarthrose fémorotibiale médiale"],
    ["Schuss", "Genu varum"],
    "Maladie dégénérative",
    "Radiographies du genou : face en charge bilatérale, incidence en schuss (flexion à 30°, plus sensible pour le pincement fémorotibial postérieur), profil, défilé fémoropatellaire à 30°. La gonarthrose fémorotibiale médiale (souvent sur genu varum) est la plus fréquente ; on décrit aussi l’atteinte fémorotibiale latérale (genu valgum) et fémoropatellaire (pincement et ostéophytes au défilé).",
    COFER, saisie=unique("+Gonarthrose fémorotibiale médiale", "Chondrocalcinose isolée", "Ostéonécrose du condyle médial fémoral", "Arthrite septique")))
C(Carte("arth-radio-mains", "129-13", "imagerie", "Radiographie d’arthrose digitale", "multi", 2,
    "Signes radiographiques d’une arthrose des interphalangiennes distales ?",
    ["Pincement, ostéophytes, condensation des IPD, déminéralisation absente"],
    ["Heberden", "Topographie distale"],
    "Arthrose digitale",
    "Radiographie des mains de face : pincement des interphalangiennes distales (et proximales), ostéophytes marginaux correspondant aux nodules d’Heberden et de Bouchard, condensation sous-chondrale, parfois subluxation ou désaxation ; pas de déminéralisation ni d’érosion marginale ; les métacarpophalangiennes sont habituellement épargnées (leur atteinte doit faire chercher une hémochromatose ou une chondrocalcinose). La rhizarthrose montre un pincement trapézométacarpien avec subluxation.",
    COFER, saisie=multiple("+Pincement des IPD", "+Ostéophytes marginaux", "+Condensation sous-chondrale", "Métacarpophalangiennes érodées", "Déminéralisation en bande", "Érosions des MCP")))
C(Carte("arth-radio-particuliers", "129-14", "imagerie", "Formes radiographiques particulières", "match", 3,
    "Associe chaque aspect radiographique à la forme d’arthrose.",
    ["Ailes de mouette : arthrose digitale érosive ; pincement fémorotibial latéral : genu valgum ; pincement global de hanche : coxarthrose concentrique"],
    ["Topographie", "Dysplasie"],
    "Sémiologie particulière",
    "Hanche : coxarthrose supéroexterne (dysplasie, la plus fréquente), supéro-interne (protrusion), concentrique ou globale (souvent primitive). Genou : fémorotibiale médiale (genu varum), fémorotibiale latérale (genu valgum), fémoropatellaire (subluxation latérale de la rotule). Mains : arthrose érosive avec érosions centrales sous-chondrales donnant l’aspect en ailes de mouette. Chondrocalcinose associée : liseré calcique du cartilage et des ménisques.",
    COFER, saisie=appariement(("Érosions centrales en ailes de mouette", "Arthrose digitale érosive"), ("Pincement fémorotibial latéral", "Gonarthrose sur genu valgum"), ("Pincement global de l’interligne coxofémoral", "Coxarthrose concentrique"), ("Liseré calcique méniscal", "Chondrocalcinose associée"))))
C(Carte("arth-differentiels", "129-15", "maladies", "Arthrose ou arthrite", "sort", 1,
    "Range chaque élément : en faveur d’une arthrose ou d’une arthrite ?",
    ["Arthrose : douleur mécanique, dérouillage bref, CRP normale ; arthrite : douleur nocturne, raideur longue, inflammation"],
    ["Horaire de la douleur", "Liquide articulaire"],
    "Diagnostic différentiel",
    "L’arthrose donne des douleurs mécaniques (à l’effort, calmées par le repos, dérouillage matinal bref < 15-30 minutes), sans syndrome inflammatoire, avec un liquide articulaire mécanique. Une arthrite donne des douleurs inflammatoires (nocturnes, réveils, raideur matinale prolongée), des synovites, un syndrome inflammatoire biologique et un liquide inflammatoire. Autres diagnostics différentiels : chondrocalcinose, ostéonécrose, algodystrophie, fissure, tumeur, douleur projetée.",
    COFER, saisie=tri("En faveur d’une arthrose", "En faveur d’une arthrite", a=["Douleur à l’effort calmée par le repos", "Dérouillage matinal de 10 minutes", "CRP normale"], b=["Réveils nocturnes douloureux", "Raideur matinale de 2 heures", "Liquide articulaire à 20 000 éléments"])))
C(Carte("arth-evaluation", "129-16", "scores", "Évaluer une arthrose", "multi", 2,
    "Outils d’évaluation du retentissement d’une arthrose ?",
    ["Douleur (EVA), indice algofonctionnel de Lequesne, WOMAC, périmètre de marche"],
    ["Kellgren-Lawrence", "Suivi"],
    "Évaluation",
    "L’évaluation porte sur la douleur (échelle visuelle analogique ou numérique), la gêne fonctionnelle (indices algofonctionnels de Lequesne pour la hanche et le genou, WOMAC, périmètre de marche, utilisation d’une canne, escaliers), le retentissement psychologique et social, et l’atteinte radiographique (stades de Kellgren et Lawrence, mesure de l’interligne). Ces éléments guident l’indication chirurgicale (prothèse), qui repose sur la gêne et non sur la radiographie seule.",
    COFER, saisie=multiple("+Indice algofonctionnel de Lequesne", "+Échelle visuelle analogique de douleur", "+WOMAC", "Indice d’Apgar", "Score de Glasgow", "Classification de Child-Pugh")))
C(Carte("arth-liquide", "129-17", "biologie", "Biologie et liquide articulaire", "truefalse", 2,
    "Biologie de l’arthrose : vrai ou faux ?",
    ["VS et CRP normales ; liquide mécanique < 2 000 éléments, sans cristaux, stérile"],
    ["Ponction", "Poussée congestive"],
    "Biologie",
    "Il n’existe pas de syndrome inflammatoire biologique dans l’arthrose (VS et CRP normales), ce qui aide au diagnostic différentiel. Le liquide articulaire est mécanique : clair, visqueux, moins de 1 000 à 2 000 éléments/mm³, moins de 50 % de polynucléaires, sans cristaux (sauf chondrocalcinose associée), stérile. Une ponction est indiquée devant tout épanchement pour éliminer une arthrite (inflammatoire, septique, microcristalline).",
    COFER, saisie=vrai_faux("V La CRP est normale | La CRP est très élevée", "V Le liquide contient moins de 2 000 éléments par mm³ | Le liquide contient plus de 50 000 éléments par mm³", "F Le liquide est riche en polynucléaires | Le liquide est pauvre en cellules", "F Le facteur rhumatoïde est positif dans l’arthrose | Le facteur rhumatoïde est négatif dans l’arthrose")))
C(Carte("arth-adr", "129-18", "maladies", "Arthropathie destructrice rapide", "multi", 3,
    "Éléments de diagnostic d’une coxarthrose destructrice rapide ?",
    ["Douleur intense d’apparition rapide, pincement > 2 mm par an, sujet âgé ; éliminer une arthrite septique"],
    ["Chondrolyse", "Éliminer une infection"],
    "Destructrice rapide",
    "La coxarthrose (ou gonarthrose) destructrice rapide associe une douleur d’apparition rapide, intense, souvent nocturne, à un pincement articulaire rapide (plus de 2 mm par an ou plus de 50 % de l’interligne en un an), voire une lyse de la tête fémorale, chez un sujet âgé, avec parfois un syndrome inflammatoire modéré. Il faut éliminer une arthrite septique, une ostéonécrose, une arthropathie microcristalline : ponction articulaire avec culture et recherche de cristaux. Évolution fréquente vers la prothèse.",
    COFER, saisie=multiple("+Douleur intense d’apparition rapide", "Pincement de 0,5 mm en un an", "+Ponction pour éliminer une arthrite septique", "+Sujet âgé", "Évolution lente sur 20 ans", "Sujet de 20 ans")))
C(Carte("arth-erosive", "129-19", "maladies", "Arthrose digitale érosive", "truefalse", 3,
    "Arthrose digitale érosive : vrai ou faux ?",
    ["Poussées inflammatoires des IPD et IPP, érosions centrales, femme périménopausique"],
    ["Ailes de mouette", "Ankylose"],
    "Arthrose érosive",
    "L’arthrose digitale érosive touche surtout la femme en périménopause : poussées inflammatoires des interphalangiennes distales et proximales (douleur, rougeur, gonflement), érosions centrales sous-chondrales (aspect en ailes de mouette), évoluant vers des déformations et parfois une ankylose. Les MCP sont épargnées, la CRP est normale ou peu élevée, le facteur rhumatoïde et les anticorps anti-CCP sont négatifs. Diagnostic différentiel : rhumatisme psoriasique.",
    COFER, saisie=vrai_faux("V Elle touche surtout la femme en périménopause | Elle touche surtout l’homme jeune", "V Les érosions sont centrales | Les érosions sont marginales", "F Les anticorps anti-CCP sont positifs | Les anticorps anti-CCP sont négatifs", "F Elle touche surtout les métacarpophalangiennes | Elle touche surtout les interphalangiennes")))
C(Carte("arth-secondaire-diag", "129-20", "prises-en-charge", "Diagnostiquer une arthrose secondaire", "multi", 2,
    "Éléments orientant vers une coxarthrose ou une gonarthrose secondaire ?",
    ["Sujet jeune, anomalie architecturale, antécédent traumatique ou d’arthrite, chondrocalcinose, hémochromatose"],
    ["Avant 50 ans", "Bilan"],
    "Arthrose secondaire",
    "Une arthrose de hanche ou de genou survenant avant 50 ans, rapidement évolutive ou de localisation inhabituelle doit faire rechercher une cause : anomalie architecturale (dysplasie de hanche avec coxa valga et défaut de couverture, conflit fémoro-acétabulaire, désaxation du genou), séquelle de fracture articulaire ou de lésion méniscoligamentaire, ostéonécrose, arthrite ancienne, chondrocalcinose (radiographies des poignets et genoux), hémochromatose (coefficient de saturation de la transferrine, ferritine), acromégalie.",
    COFER, saisie=multiple("+Coxarthrose à 38 ans", "+Défaut de couverture de la tête fémorale", "+Antécédent de fracture du plateau tibial", "Ferritine basse", "Arthrose digitale à 75 ans", "Gonarthrose médiale sur genu varum à 80 ans")))
C(Carte("arth-traitement", "129-21", "prises-en-charge", "Principes du traitement de l’arthrose", "multi", 1,
    "Traitements recommandés d’une gonarthrose symptomatique ?",
    ["Activité physique, perte de poids, kinésithérapie, AINS topiques, infiltration lors des poussées, prothèse si échec"],
    ["Non pharmacologique d’abord", "Canne"],
    "Traitement",
    "Traitement non pharmacologique en priorité : éducation, activité physique adaptée régulière, renforcement musculaire (quadriceps), perte de poids, canne du côté opposé, semelles ou orthèses. Pharmacologique : AINS topiques (genou, mains), AINS oraux à la dose minimale et sur une courte durée, antalgiques ; infiltrations de corticoïdes lors des poussées congestives (épanchement). Arthrose digitale : orthèse de repos de la rhizarthrose. Chirurgie si handicap malgré un traitement médical bien conduit : prothèse totale de hanche ou de genou, ostéotomie tibiale de valgisation chez le sujet jeune avec genu varum.",
    OARSI, saisie=multiple("+Activité physique adaptée", "+Perte de poids", "AINS au long cours", "+Infiltration de corticoïde lors d’une poussée", "Corticothérapie orale au long cours", "Repos strict au lit")))
C(Carte("arth-epaule", "129-22", "maladies", "Arthrose de l’épaule", "match", 3,
    "Associe chaque forme d’omarthrose à sa caractéristique.",
    ["Centrée : primitive, coiffe intacte ; excentrée : rupture massive de la coiffe, tête ascensionnée"],
    ["Rare", "Rotation externe"],
    "Omarthrose",
    "L’omarthrose est rare. Diagnostic : douleur mécanique de l’épaule, raideur (perte de rotation externe et d’abduction), craquements ; radiographies de face en trois rotations et profil. Omarthrose centrée : primitive ou secondaire (ostéonécrose, chondrocalcinose, instabilité ancienne), coiffe des rotateurs intacte, pincement glénohuméral et ostéophyte en goutte du col huméral. Omarthrose excentrée : conséquence d’une rupture massive de la coiffe, tête humérale ascensionnée au contact de l’acromion, forme destructrice possible (épaule sénile hémorragique de Milwaukee).",
    COFER, saisie=appariement(("Omarthrose centrée", "Coiffe des rotateurs intacte"), ("Omarthrose excentrée", "Rupture massive de la coiffe"), ("Signe clinique précoce", "Perte de rotation externe"))))
C(Carte("arth-ancien", "129-21", "medicaments", "Arthrose : ancienne règle ou règle actuelle ?", "sort", 3,
    "Ancienne règle ou règle actuelle dans le traitement de l’arthrose ?",
    ["Actuel : AINS topiques, exercice ; ancien : anti-arthrosiques lents et acide hyaluronique remboursés, paracétamol en première ligne systématique"],
    ["Déremboursement", "OARSI 2019"],
    "Ancienne règle",
    "Les anti-arthrosiques symptomatiques d’action lente (glucosamine, chondroïtine, diacéréine, insaponifiables d’avocat et de soja) ont été déremboursés en France en 2015 (service médical rendu insuffisant), l’acide hyaluronique intra-articulaire en 2017. Le paracétamol, longtemps antalgique de première ligne systématique, a une efficacité jugée minime (OARSI 2019 ne le recommande plus en première intention ; certains référentiels français le citent encore pour des durées courtes). Les recommandations actuelles mettent en avant l’exercice, la perte de poids et les AINS topiques.",
    HAS, saisie=tri("Règle actuelle", "Ancienne règle", a=["Activité physique en première ligne", "AINS topique pour la gonarthrose", "Perte de poids si surpoids"], b=["Glucosamine remboursée", "Acide hyaluronique intra-articulaire remboursé", "Paracétamol systématique en première ligne"])))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "arth-prevalence": "edn-129-02-v58",
    "arth-fdr": "edn-129-05-v58"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("arth-w-dg", "129-07", "signes", "Diagnostic d’une arthrose", "single", 6,
    "Coxarthrose : premier mouvement limité à l’examen ?",
    ["Rotation interne"],
    ["Hanche", "Mobilité passive", "Douleur inguinale"],
    "Limitation précoce",
    "Coxarthrose : douleur inguinale mécanique irradiant à la face antérieure de la cuisse, limitation précoce de la rotation interne, boiterie. Gonarthrose : douleur mécanique, épanchement froid, craquements.",
    COFER, saisie=unique("+Rotation interne", "Extension", "Abduction", "Flexion au-delà de 90 degrés")))
C(Carte("arth-w-ddx1", "129-08", "maladies", "Diagnostics différentiels de l’arthrose", "single", 6,
    "Douleur inguinale mécanique, radiographie normale, sujet jeune corticotraité : diagnostic ?",
    ["Ostéonécrose de la tête fémorale"],
    ["IRM", "Liseré", "Corticoïdes"],
    "Différentiel de coxarthrose",
    "Différentiels de coxarthrose : ostéonécrose aseptique (IRM), fracture de fatigue, coxite, cruralgie, tendinopathie du moyen fessier, pathologie viscérale pelvienne.",
    COFER, saisie=unique("+Ostéonécrose de la tête fémorale", "Gonarthrose", "Coxarthrose primitive", "Bursite prérotulienne du genou homolatéral")))
C(Carte("arth-w-ddx2", "129-15", "maladies", "Diagnostics différentiels de l’arthrose", "single", 6,
    "Liquide articulaire d’arthrose : caractéristique ?",
    ["Mécanique, < 1 000 éléments/mm³"],
    ["Ponction", "Cellularité", "Visqueux"],
    "Analyse du liquide",
    "Arthrose : liquide mécanique (< 1 000-2 000 éléments/mm³, peu de polynucléaires), stérile, sans cristaux. Liquide inflammatoire : arthrite (infectieuse, microcristalline, rhumatismale).",
    COFER, saisie=unique("+Mécanique, < 1 000 éléments/mm³", "Inflammatoire, > 2 000 éléments/mm³", "Puriforme", "Hémorragique incoagulable")))
C(Carte("arth-w-epaule", "129-22", "imagerie", "Arthrose de l’épaule", "single", 6,
    "Omarthrose excentrée : lésion associée à rechercher ?",
    ["Rupture de la coiffe des rotateurs"],
    ["Ascension de la tête", "Espace sous-acromial", "Tendons"],
    "Mécanisme",
    "Omarthrose : centrée (primitive, pincement glénohuméral, ostéophyte inférieur) ou excentrée (rupture massive de la coiffe : ascension de la tête humérale, pincement sous-acromial).",
    COFER, saisie=unique("+Rupture de la coiffe des rotateurs", "Capsulite rétractile", "Luxation antérieure", "Fracture du col chirurgical de l’humérus")))
C(Carte("arth-w-ind", "129-09", "imagerie", "Indication de l’imagerie dans l’arthrose", "single", 6,
    "Suspicion de gonarthrose : radiographie recommandée ?",
    ["Genoux en charge de face"],
    ["Debout", "Schuss", "Défilé fémoropatellaire"],
    "Incidence",
    "Gonarthrose : radiographies des deux genoux de face en charge (et en schuss), profil, défilé fémoropatellaire ; pas d’IRM en première intention. Coxarthrose : bassin de face debout et faux profil.",
    SFR, saisie=unique("+Genoux en charge de face", "IRM du genou", "Scanner du genou", "Échographie du genou en décubitus")))
C(Carte("arth-w-semio", "129-10", "imagerie", "Sémiologie radiographique de l’arthrose", "single", 6,
    "Arthrose : caractéristique du pincement articulaire ?",
    ["Localisé, en zone d’appui"],
    ["Interligne", "Asymétrique", "Charge"],
    "Topographie",
    "Arthrose : pincement localisé en zone de contrainte, ostéophytes, condensation sous-chondrale, géodes. Arthrite : pincement global, déminéralisation, érosions.",
    COFER, saisie=unique("+Localisé, en zone d’appui", "Global et diffus", "Associé à une déminéralisation", "Avec érosions marginales en zone nue")))
C(Carte("arth-w-fdr", "129-05", "etiologies", "Facteurs de risque de l’arthrose", "single", 6,
    "Gonarthrose : facteur de risque modifiable principal ?",
    ["Surpoids"],
    ["IMC", "Charge", "Perte de poids"],
    "Facteur mécanique",
    "Facteurs de risque d’arthrose : âge, sexe féminin, surpoids (genou surtout), antécédents traumatiques (ménisque, ligament), troubles statiques (genu varum), activité professionnelle ou sportive, génétique.",
    OARSI, saisie=unique("+Surpoids", "Tabac", "Hypertension artérielle", "Consommation de produits laitiers")))
C(Carte("arth-w-def", "129-01", "maladies", "Définition de l’arthrose", "single", 6,
    "Arthrose : structure atteinte en premier ?",
    ["Cartilage articulaire"],
    ["Dégradation", "Chondrocytes", "Matrice"],
    "Tissu principal",
    "Arthrose : maladie de l’ensemble de l’articulation, centrée sur la dégradation du cartilage, avec remodelage de l’os sous-chondral et synovite modérée. Localisations : genou, hanche, mains, rachis.",
    COFER, saisie=unique("+Cartilage articulaire", "Membrane synoviale", "Tendons", "Capsule articulaire et ligaments")))
C(Carte("arth-w-cox", "129-11", "imagerie", "Radiographie de coxarthrose", "single", 6,
    "Coxarthrose : localisation la plus fréquente du pincement ?",
    ["Supéro-externe"],
    ["Interligne", "Zone portante", "Dysplasie"],
    "Siège",
    "Coxarthrose : pincement supéro-externe (le plus fréquent, souvent sur dysplasie), supéro-interne ou global (concentrique) ; ostéophytes, condensation du toit, géodes.",
    COFER, saisie=unique("+Supéro-externe", "Inféro-interne", "Postérieur", "Strictement global d’emblée")))
C(Carte("arth-w-gon", "129-12", "imagerie", "Radiographie de gonarthrose", "single", 6,
    "Gonarthrose sur genu varum : compartiment pincé ?",
    ["Fémorotibial médial"],
    ["Varus", "Interne", "Charge"],
    "Compartiment",
    "Gonarthrose fémorotibiale médiale (genu varum), latérale (genu valgum), fémoropatellaire (défilé) ; pincement, ostéophytes, condensation sous-chondrale sur clichés en charge.",
    SFR, saisie=unique("+Fémorotibial médial", "Fémorotibial latéral", "Fémoropatellaire", "Tibiofibulaire proximal")))
C(Carte("arth-w-ipd", "129-13", "signes", "Arthrose digitale", "single", 6,
    "Nodosités des interphalangiennes distales : nom ?",
    ["Nodules d’Heberden"],
    ["Ostéophytes", "IPD", "Arthrose digitale"],
    "Déformation",
    "Arthrose digitale : nodules d’Heberden (IPD), de Bouchard (IPP), rhizarthrose ; radiographies : pincement, ostéophytes, condensation ; forme érosive (aspect en ailes de mouette).",
    COFER, saisie=unique("+Nodules d’Heberden", "Nodules de Bouchard", "Tophus goutteux", "Nodules rhumatoïdes sous-cutanés")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("arth-g-ep1", "129-22", "imagerie", "Omarthrose : radiographie", "single", 5,
    "Omarthrose centrée : signe radiographique typique ?",
    ["Ostéophyte inférieur de la tête humérale"],
    ["Pincement", "Coiffe intacte"],
    "Radiographie",
    "Omarthrose centrée : pincement gléno-huméral et ostéophyte de la partie inférieure de la tête humérale (« en battant de cloche »), coiffe intacte ; excentrée : ascension de la tête au contact de l’acromion par rupture de coiffe.",
    SFR, saisie=unique("+Ostéophyte inférieur de la tête humérale", "Ascension de la tête vers l’acromion", "Calcification arrondie du tendon supra-épineux", "Érosion du trochiter à l’emporte-pièce")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("arth-f-cox1", "129-07", "signes", "Coxarthrose : douleur", "single", 5,
    "Coxarthrose : topographie typique de la douleur ?",
    ["Pli de l’aine, face antérieure de cuisse"],
    ["Irradiation", "Genou"],
    "Topographie",
    "Coxarthrose : douleur mécanique du pli de l’aine irradiant à la face antérieure de la cuisse jusqu’au genou, limitation précoce de la rotation interne ; gonarthrose : douleur mécanique du genou, épanchement mécanique ; arthrose digitale : nodules d’Heberden et de Bouchard.",
    COFER, saisie=unique("+Pli de l’aine, face antérieure de cuisse", "Fesse, face postérieure de cuisse", "Face externe de la hanche", "Région lombaire basse")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("arth-e-fai1", "129-05", "etiologies", "Coxarthrose du sujet jeune", "single", 5,
    "Coxarthrose du sujet jeune : anomalie architecturale à rechercher ?",
    ["Conflit fémoro-acétabulaire"],
    ["Hanche", "Came", "Pince"],
    "Anomalie",
    "Facteurs de risque d’arthrose : âge, sexe féminin, obésité (genou, mais aussi mains via le syndrome métabolique), troubles architecturaux (dysplasie, conflit fémoro-acétabulaire, genu varum), traumatisme, sports pivots à haut niveau.",
    COFER, saisie=unique("+Conflit fémoro-acétabulaire", "Ostéoporose", "Hyperlaxité", "Conflit sous-acromial")))
C(Carte("arth-e-mains1", "129-05", "etiologies", "Obésité et arthrose des mains", "single", 6,
    "Obésité et arthrose digitale : mécanisme du lien ?",
    ["Syndrome métabolique"],
    ["Inflammation", "Adipokines", "Non mécanique"],
    "Mécanisme",
    "L’obésité favorise la gonarthrose par la surcharge mécanique et l’arthrose des mains via le syndrome métabolique (inflammation de bas grade, adipokines).",
    OARSI, saisie=unique("+Syndrome métabolique", "Surcharge mécanique", "Carence en vitamine D", "Microtraumatismes")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("arth-d-diff1", "129-15", "maladies", "Arthrose ou arthrite ?", "single", 4,
    "Douleur articulaire avec syndrome inflammatoire biologique : diagnostic à évoquer d’abord ?",
    ["Arthrite"],
    ["CRP élevée", "Réveil nocturne"],
    "Rythme",
    "Diagnostics différentiels de l’arthrose : arthrites (douleur inflammatoire, synovites, syndrome inflammatoire biologique), chondrocalcinose, ostéonécrose, algodystrophie, fracture de fatigue, pathologie périarticulaire (tendinopathie du moyen fessier, lésion méniscale), douleur projetée (pathologie viscérale pelvienne, rachis).",
    COFER, saisie=unique("+Arthrite", "Arthrose fémoro-patellaire", "Gonarthrose fémoro-tibiale interne", "Arthrose digitale nodulaire")))
C(Carte("arth-d-diff2", "129-15", "imagerie", "Chondrocalcinose", "single", 5,
    "Liseré calcique dans le cartilage du genou : diagnostic ?",
    ["Chondrocalcinose"],
    ["Pyrophosphate", "Ménisque"],
    "Cristaux",
    "La chondrocalcinose (pyrophosphate de calcium) donne des calcifications méniscales et cartilagineuses ; elle peut mimer ou compliquer une arthrose.",
    COFER, saisie=unique("+Chondrocalcinose", "Ostéonécrose du condyle", "Algodystrophie du genou", "Arthrite septique")))
C(Carte("arth-d-loc1", "129-08", "maladies", "Coxarthrose : différentiels", "multi", 5,
    "Douleur de hanche d’allure mécanique : diagnostics différentiels de la coxarthrose ?",
    ["Tendinopathie du moyen fessier, fracture de fatigue, ostéonécrose"],
    ["Trochanter", "Douleur projetée"],
    "Hanche",
    "Coxarthrose : différentiels : tendinopathie du moyen fessier, ostéonécrose de la tête fémorale, fracture de fatigue, douleur projetée lombaire ou viscérale pelvienne. Gonarthrose : lésion méniscale, ostéonécrose du condyle. Arthrose digitale : rhumatisme psoriasique, polyarthrite rhumatoïde.",
    COFER, saisie=multiple("+Tendinopathie du moyen fessier", "+Fracture de fatigue du col", "+Ostéonécrose de la tête fémorale", "Syndrome du canal carpien", "Épicondylite latérale")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("arth-b-def1", "129-01", "maladies", "Arthrose : définition", "single", 4,
    "Arthrose : définition ?",
    ["Maladie de toute l’articulation"],
    ["Cartilage", "Synovite"],
    "Définition",
    "Arthrose : maladie de toute l’articulation : dégradation du cartilage, remodelage de l’os sous-chondral (condensation, ostéophytes), atteinte des ménisques, de la capsule et des ligaments, inflammation synoviale à bas bruit lors des poussées. Principales localisations : genou, hanche, mains (interphalangiennes distales et proximales, base du pouce), rachis.",
    COFER, saisie=unique("+Maladie de toute l’articulation", "Usure isolée du cartilage", "Inflammation auto-immune synoviale", "Dépôt de cristaux d’urate")))
C(Carte("arth-b-def2", "129-01", "maladies", "Arthrose digitale", "multi", 5,
    "Arthrose des mains : localisations typiques ?",
    ["IPD, IPP, base du pouce"],
    ["Heberden", "Rhizarthrose"],
    "Mains",
    "Interphalangiennes distales (Heberden), proximales (Bouchard), base du pouce (rhizarthrose).",
    COFER, saisie=multiple("+Interphalangiennes distales", "+Interphalangiennes proximales", "+Trapézométacarpienne", "Métacarpophalangiennes", "Radiocarpienne")))
C(Carte("arth-b-rx1", "129-13", "imagerie", "Arthrose des MCP", "single", 4,
    "Arthrose des métacarpophalangiennes : maladie à rechercher ?",
    ["Hémochromatose"],
    ["Fer", "2e et 3e"],
    "Cause",
    "Arthrose digitale : radiographie des mains de face : pincement, ostéophytes, condensation des IPD et IPP, aspect en ailes de mouette dans la forme érosive. Les métacarpophalangiennes sont habituellement épargnées : leur atteinte doit faire chercher une hémochromatose. La rhizarthrose montre un pincement trapézométacarpien avec subluxation.",
    COFER, saisie=unique("+Hémochromatose", "Polyarthrite rhumatoïde", "Goutte", "Lupus")))
C(Carte("arth-b-rx2", "129-13", "imagerie", "Arthrose érosive", "single", 5,
    "Arthrose digitale érosive : aspect radiographique ?",
    ["Ailes de mouette"],
    ["IPP", "Érosion centrale"],
    "Image",
    "Érosion centrale avec ostéophytes marginaux : aspect en ailes de mouette.",
    COFER, saisie=unique("+Ailes de mouette", "Crayon dans un godet", "Encoche marginale à l’emporte-pièce", "Ankylose fusionnante")))
C(Carte("arth-b-rx4", "129-10", "imagerie", "Arthrite ou arthrose ?", "single", 5,
    "Radiographie : signe orientant vers une arthrite plutôt qu’une arthrose ?",
    ["Déminéralisation épiphysaire"],
    ["Inflammation", "Bande"],
    "Différence",
    "Déminéralisation épiphysaire et érosions marginales orientent vers une arthrite.",
    COFER, saisie=unique("+Déminéralisation épiphysaire", "Ostéophytes marginaux", "Condensation sous-chondrale", "Pincement localisé")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("arth-n-cox1", "129-11", "imagerie", "Bilan radiographique de coxarthrose", "multiple", 4,
    "Coxarthrose : incidences radiographiques demandées ?",
    ["Bassin de face debout", "Faux profil de Lequesne"],
    ["Charge", "Hanche"],
    "Clichés",
    "Bilan de coxarthrose : bassin de face debout et faux profil de Lequesne (pincement antérieur ou postérieur).",
    SFR, saisie=multiple("+Bassin de face debout", "+Faux profil de Lequesne", "Incidence en schuss", "Défilé à 30°", "Scanner du bassin")))
C(Carte("arth-n-cox2", "129-11", "imagerie", "Signes radiographiques de coxarthrose", "multiple", 4,
    "Coxarthrose : signes radiographiques ?",
    ["Pincement", "Ostéophytes", "Condensation", "Géodes"],
    ["Interligne", "Cotyle"],
    "Signes",
    "Coxarthrose : pincement de l’interligne coxofémoral (supéro-externe le plus souvent, plus rarement supéro-interne), ostéophytes du toit du cotyle et en collerette autour de la tête, condensation sous-chondrale, géodes.",
    SFR, saisie=multiple("+Pincement", "+Ostéophytes", "+Condensation", "+Géodes", "Déminéralisation en bande", "Érosions marginales")))
C(Carte("arth-n-gon1", "129-12", "imagerie", "Bilan radiographique de gonarthrose", "multiple", 4,
    "Gonarthrose : incidences radiographiques demandées ?",
    ["Face en charge", "Schuss", "Profil", "Défilé à 30°"],
    ["Bilatéral", "Fémoropatellaire"],
    "Clichés",
    "Radiographies du genou : face en charge bilatérale, incidence en schuss (pincement fémorotibial postérieur), profil, défilé fémoropatellaire à 30°.",
    SFR, saisie=multiple("+Face en charge", "+Schuss", "+Profil", "+Défilé à 30°", "IRM du genou", "Échographie articulaire")))
C(Carte("arth-n-gon2", "129-12", "imagerie", "Incidence en schuss", "single", 4,
    "Incidence en schuss : intérêt ?",
    ["Pincement postérieur"],
    ["Flexion", "Fémorotibial"],
    "Intérêt",
    "L’incidence en schuss (genou fléchi, en charge) démasque un pincement fémorotibial postérieur invisible sur la face.",
    SFR, saisie=unique("+Pincement postérieur", "Analyse de l’articulation fémoropatellaire", "Recherche d’une chondrocalcinose", "Mesure de l’axe des membres")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("arth-t-cdr1", "129-18", "maladies", "Chondrolyse destructrice rapide", "truefalse", 5,
    "Coxarthrose destructrice rapide : vrai ou faux ?",
    ["Évaluer"],
    ["Interligne", "Un an"],
    "Diagnostic",
    "Arthropathie destructrice rapide : pincement de plus de 50 % de l’interligne en un an, voire une lyse de la tête fémorale, avec parfois un syndrome inflammatoire modéré ; éliminer une arthrite septique (ponction articulaire avec culture) et une arthropathie microcristalline ; évolution fréquente vers la prothèse.",
    COFER, saisie=vrai_faux("V Pincement > 50 % en un an | Pincement > 50 % en dix ans", "V Ponction pour éliminer un sepsis | Ponction contre-indiquée", "V Évolution fréquente vers la prothèse | Guérison spontanée habituelle")))
C(Carte("arth-t-cdr2", "129-18", "biologie", "Ponction dans l’arthrose destructrice", "multiple", 5,
    "Arthrose destructrice rapide : la ponction recherche ?",
    ["Germe", "Microcristaux"],
    ["Culture", "Septique"],
    "Examens",
    "Ponction articulaire avec culture (arthrite septique) et recherche de microcristaux (chondrocalcinose, apatite).",
    COFER, saisie=multiple("+Germe", "+Microcristaux", "Cellules tumorales", "Anticorps anti-CCP")))
C(Carte("arth-t-sec1", "129-20", "etiologies", "Arthroses secondaires", "multiple", 4,
    "Coxarthrose secondaire : causes ?",
    ["Dysplasie de hanche", "Conflit fémoro-acétabulaire", "Séquelle de fracture articulaire", "Hémochromatose"],
    ["Inhabituelle", "Jeune"],
    "Diagnostic",
    "Une arthrose précoce (genou survenant avant 50 ans) ou de localisation inhabituelle doit faire rechercher une cause : dysplasie de hanche avec coxa valga, conflit fémoro-acétabulaire, séquelle de fracture articulaire, ostéonécrose, chondrocalcinose, hémochromatose (coefficient de saturation de la transferrine).",
    COFER, saisie=multiple("+Dysplasie de hanche", "+Conflit fémoro-acétabulaire", "+Séquelle de fracture articulaire", "+Hémochromatose", "Hypothyroïdie", "Tabagisme")))
C(Carte("arth-t-sec2", "129-20", "biologie", "Arthrose inhabituelle : biologie", "single", 4,
    "Arthrose des MCP 2 et 3 : dosage utile ?",
    ["Coefficient de saturation de la transferrine"],
    ["Fer", "Localisation"],
    "Examens",
    "Arthrose des 2e et 3e métacarpophalangiennes ou de localisation inhabituelle : rechercher une hémochromatose (coefficient de saturation de la transferrine, ferritine).",
    COFER, saisie=unique("+Coefficient de saturation de la transferrine", "Facteur rhumatoïde", "Uricémie", "Électrophorèse")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("arth-i-img1", "129-09", "imagerie", "Arthrose : imagerie", "multiple", 4,
    "Arthrose : règles d’imagerie ?",
    ["Radiographies standard en charge", "Bassin de face debout pour la hanche", "Pas d’IRM en première intention", "Pas d’imagerie pour l’arthrose digitale typique"],
    ["Clinique", "Préopératoire"],
    "Radiographie",
    "Le diagnostic de gonarthrose repose sur la clinique ; radiographies standard en charge (bassin de face debout, genoux en schuss et fémoro-patellaire) en cas de doute diagnostique ou au bilan préopératoire. Pas d’IRM en première intention. Arthrose digitale typique : pas d’imagerie.",
    COFER, saisie=multiple("+Radiographies standard en charge", "+Bassin de face debout pour la hanche", "+Pas d’IRM en première intention", "+Pas d’imagerie pour l’arthrose digitale typique", "Scanner annuel de suivi", "IRM avant chaque infiltration")))
C(Carte("arth-i-sec1", "129-06", "etiologies", "Arthroses secondaires", "multiple", 5,
    "Arthrose secondaire : causes ?",
    ["Conflit fémoro-acétabulaire", "Dysplasie de hanche", "Hémochromatose", "Chondrocalcinose"],
    ["Sujet jeune", "Architecture"],
    "Secondaire",
    "Causes d’arthrose secondaire : anomalies architecturales (dysplasie de hanche, conflit fémoro-acétabulaire, genu varum), traumatismes, arthrites, maladies métaboliques (hémochromatose, chondrocalcinose, ochronose), maladies génétiques du collagène, dysplasies spondylo-épiphysaires. Y penser devant une arthrose jeune ou de localisation inhabituelle.",
    COFER, saisie=multiple("+Conflit fémoro-acétabulaire", "+Dysplasie de hanche", "+Hémochromatose", "+Chondrocalcinose", "Hypothyroïdie fruste", "Carence en vitamine C")))
C(Carte("arth-i-sec2", "129-06", "etiologies", "Arthrose génétique", "unique", 5,
    "Arthrose précoce et diffuse avec petite taille : cause ?",
    ["Dysplasie spondylo-épiphysaire"],
    ["Collagène", "Sujet jeune"],
    "Génétique",
    "Arthroses génétiques : maladies du collagène (Stickler, Ehlers-Danlos) et dysplasies spondylo-épiphysaires (petite taille, atteinte rachidienne et des épiphyses), à évoquer devant une arthrose jeune et diffuse.",
    COFER, saisie=unique("+Dysplasie spondylo-épiphysaire", "Polyarthrite rhumatoïde séropositive", "Hémochromatose", "Goutte tophacée")))
C(Carte("arth-i-sec3", "129-06", "etiologies", "Arthrose du sujet jeune", "unique", 5,
    "Coxarthrose à 35 ans, sans dysplasie : cause mécanique à rechercher ?",
    ["Conflit fémoro-acétabulaire"],
    ["Came", "Pince"],
    "Hanche",
    "Chez le sujet jeune, rechercher une anomalie architecturale : dysplasie, conflit fémoro-acétabulaire (effet came ou pince), séquelle d’ostéochondrite ou d’épiphysiolyse.",
    COFER, saisie=unique("+Conflit fémoro-acétabulaire", "Coxa profunda isolée sans conflit", "Hyperlaxité ligamentaire", "Ostéoporose précoce")))
C(Carte("arth-i-ero1", "129-19", "imagerie", "Arthrose digitale érosive", "multiple", 5,
    "Arthrose digitale érosive : caractéristiques ?",
    ["Interphalangiennes proximales", "Aspect en ailes de mouette", "Poussées inflammatoires", "Facteur rhumatoïde négatif"],
    ["Psoriasis", "Déformations"],
    "Érosive",
    "Arthrose digitale érosive : atteinte des interphalangiennes proximales et distales, poussées inflammatoires, érosions centrales en ailes de mouette, évoluant vers des déformations, voire ankyloses ; facteur rhumatoïde et anti-CCP négatifs. Diagnostic différentiel : rhumatisme psoriasique, polyarthrite rhumatoïde.",
    COFER, saisie=multiple("+Interphalangiennes proximales", "+Aspect en ailes de mouette", "+Poussées inflammatoires", "+Facteur rhumatoïde négatif", "Érosions marginales en pince de crabe", "Atteinte des métacarpophalangiennes prédominante")))
C(Carte("arth-i-ero2", "129-19", "imagerie", "Ailes de mouette", "unique", 5,
    "Érosions centrales en ailes de mouette des IPP : diagnostic ?",
    ["Arthrose digitale érosive"],
    ["Interphalangiennes", "Radiographie"],
    "Mains",
    "L’aspect en ailes de mouette (érosion centrale sous-chondrale) est typique de l’arthrose digitale érosive ; le rhumatisme psoriasique donne des érosions marginales avec ostéoformation (aspect en oreilles de Mickey) et une périostite.",
    COFER, saisie=unique("+Arthrose digitale érosive", "Rhumatisme psoriasique périphérique", "Goutte", "Polyarthrite rhumatoïde")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("arth-l-trt1", "129-21", "prises-en-charge", "Traitement de l’arthrose", "truefalse", 3,
    "Traitement de l’arthrose des membres : vrai ou faux ?",
    ["Évaluer"],
    ["Cartilage", "Recommandations"],
    "Traitement",
    "Base : activité physique, perte de poids, éducation. AINS oraux à la dose minimale et sur une durée courte ; AINS topiques dans la gonarthrose. Le paracétamol a une efficacité minime : OARSI 2019 ne le recommande plus en première intention (certains référentiels français le citent encore pour des durées courtes). Les anti-arthrosiques symptomatiques d’action lente sont déremboursés. Chirurgie si handicap malgré un traitement médical bien conduit : prothèse ; ostéotomie tibiale de valgisation chez le sujet jeune avec genu varum.",
    OARSI, saisie=vrai_faux("V AINS oraux à dose minimale | AINS oraux au long cours à pleine dose", "V Ostéotomie de valgisation si genu varum jeune | Ostéotomie de valgisation si genu valgum âgé", "V Paracétamol d’efficacité minime | Paracétamol très efficace sur la douleur")))
C(Carte("arth-l-eva1", "129-16", "scores", "Évaluation de l’arthrose", "multiple", 3,
    "Arthrose : éléments d’évaluation guidant la chirurgie ?",
    ["Gêne fonctionnelle", "Utilisation d’une canne", "Stade de Kellgren-Lawrence"],
    ["Cartilage", "Retentissement"],
    "Évaluation",
    "On évalue la douleur, la gêne fonctionnelle (indices de Lequesne, WOMAC), le périmètre de marche, l’utilisation d’une canne, le retentissement psychologique et l’atteinte radiographique (stades de Kellgren et Lawrence). Ces éléments guident l’indication chirurgicale.",
    COFER, saisie=multiple("+Gêne fonctionnelle", "+Utilisation d’une canne", "+Stade de Kellgren-Lawrence", "Vitesse de sédimentation", "Taux d’acide urique")))
C(Carte("arth-l-rx1", "129-14", "imagerie", "Radiographie de l’arthrose selon le site", "match", 4,
    "Forme radiologique et terrain : appariez.",
    ["Appariement"],
    ["Interligne", "Ostéophytes"],
    "Formes",
    "Hanche : coxarthrose supéroexterne (dysplasie, la plus fréquente), supéro-interne (protrusion), concentrique ou globale (souvent primitive). Genou : fémorotibiale médiale (genu varum), latérale (genu valgum), fémoropatellaire (subluxation latérale de la rotule).",
    SFR, saisie=appariement(("Coxarthrose supéroexterne", "Dysplasie"), ("Coxarthrose supéro-interne", "Protrusion acétabulaire"), ("Fémoropatellaire", "Subluxation latérale de la rotule"), ("Fémorotibiale médiale", "Genu varum"))))

# --- couverture 2026-12 (vague 21) ---
C(Carte("arth-a-bio1", "129-17", "biologie", "Liquide articulaire de l’arthrose", "match", 3,
    "Liquide articulaire et cause : appariez.",
    ["Appariement"],
    ["Ponction", "Cellules"],
    "Liquide",
    "Liquide mécanique (moins de 2 000 éléments/mm³, visqueux, clair) : arthrose. Inflammatoire avec cristaux de pyrophosphate : chondrocalcinose associée. Purulent avec germe : arthrite septique. Pas de syndrome inflammatoire biologique dans l’arthrose.",
    COFER, saisie=appariement(("Moins de 2 000 éléments", "Arthrose"), ("Cristaux de pyrophosphate", "Chondrocalcinose"), ("Germe à l’examen direct", "Arthrite septique"))))

# --- couverture 2026-12 (vague 22) ---
C(Carte("arth-c-epi1", "129-03", "sante-publique", "Arthrose selon la localisation", "match", 3,
    "Localisation d’arthrose et caractéristique : appariez.",
    ["Appariement"],
    ["Articulation", "Terrain"],
    "Épidémiologie",
    "Gonarthrose : lien fort avec l’obésité. Coxarthrose : plus souvent secondaire à une anomalie architecturale (dysplasie). Arthrose digitale : nettement féminine, souvent après la ménopause.",
    COFER, saisie=appariement(("Gonarthrose", "Obésité"), ("Coxarthrose", "Dysplasie de hanche"), ("Arthrose digitale", "Femme ménopausée"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("arth-q2-gon1", "129-07", "signes", "Gonarthrose : clinique", "multiple", 2,
    "Gonarthrose : signes cliniques ?",
    ["Douleur mécanique", "Épanchement froid", "Déformation en varus", "Craquements"],
    ["Genou", "Cartilage"],
    "Clinique",
    "Douleur mécanique du genou, dérouillage matinal bref (< 15-30 min), épanchement mécanique (froid), craquements, limitation de flexion, déformation en varus. Coxarthrose : douleur inguinale, boiterie, limitation de la rotation interne et de l’abduction.",
    COFER, saisie=multiple("+Douleur mécanique", "+Épanchement froid", "+Déformation en varus", "+Craquements", "Dérouillage matinal de 2 heures", "Liquide articulaire inflammatoire")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("arth-s2-epa1", "129-22", "imagerie", "Arthrose de l’épaule", "truefalse", 3,
    "Omarthrose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Épaule", "Radiographie"],
    "Diagnostic",
    "Omarthrose : douleur mécanique de l’épaule, raideur ; radiographies de face en trois rotations et profil : pincement gléno-huméral, ostéophytes. Formes : centrée (primitive, ou après instabilité ancienne) ou excentrée (rupture de coiffe, ascension de la tête). Forme destructrice : épaule sénile hémorragique de Milwaukee.",
    COFER, saisie=vrai_faux("V Face en trois rotations | Face unique suffisante", "V Excentrée : rupture de coiffe | Excentrée : instabilité ancienne", "V Pincement gléno-huméral | Élargissement gléno-huméral")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("arth-u2-fdr1", "129-05", "etiologies", "Facteurs de risque d’arthrose", "multiple", 2,
    "Facteurs de risque de gonarthrose ?",
    ["Obésité", "Genu varum", "Antécédent de méniscectomie", "Sports pivots à haut niveau"],
    ["Cartilage", "Genou"],
    "Surcharge",
    "Facteurs de risque d’arthrose : âge, sexe féminin, obésité (surcharge mécanique et facteur métabolique), troubles statiques (genu varum ou valgum), antécédents de traumatisme articulaire, de fracture articulaire ou de méniscectomie, sports pivots à haut niveau, génétique. L’ostéoporose n’en est pas un.",
    COFER, saisie=multiple("+Obésité", "+Genu varum", "+Antécédent de méniscectomie", "+Sports pivots à haut niveau", "Ostéoporose", "Maigreur")))
C(Carte("arth-u2-rx1", "129-10", "imagerie", "Radiographie de l’arthrose", "multiple", 2,
    "Signes radiographiques élémentaires de l’arthrose ?",
    ["Pincement localisé de l’interligne", "Ostéophytes", "Condensation sous-chondrale", "Géodes"],
    ["Radiographie", "Cartilage"],
    "Quatre signes",
    "Les quatre signes radiographiques élémentaires de l’arthrose sont : pincement localisé de l’interligne, ostéophytes (production osseuse marginale), condensation de l’os sous-chondral, géodes. Pas de déminéralisation ni d’érosion, sauf dans l’arthrose digitale érosive ; des érosions marginales orientent vers une arthrite.",
    COFER, saisie=multiple("+Pincement localisé de l’interligne", "+Ostéophytes", "+Condensation sous-chondrale", "+Géodes", "Érosions marginales", "Déminéralisation en bande épiphysaire")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("arth-w2-def1", "129-01", "maladies", "Définition et localisations de l’arthrose", "truefalse", 2,
    "Arthrose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cartilage", "Articulation"],
    "Maladie de l’articulation",
    "L’arthrose est une maladie de toute l’articulation : cartilage, os sous-chondral, synoviale (inflammation synoviale à bas bruit lors des poussées), atteinte des ménisques et du capsule-ligaments. Principales localisations : genou, hanche, mains (IPD, IPP, rhizarthrose), rachis cervical et lombaire ; plus rarement épaule, cheville.",
    COFER, saisie=vrai_faux("V Atteint toute l’articulation | Atteint le cartilage isolément", "V Poussées avec synovite | Synoviale épargnée lors des poussées", "V Épaule plus rarement atteinte | Épaule localisation la plus fréquente")))
C(Carte("arth-w2-dig1", "129-13", "imagerie", "Arthrose digitale radiographique", "truefalse", 3,
    "Arthrose digitale à la radiographie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Main", "Doigts"],
    "Radiographie",
    "Radiographie des mains de face : arthrose des interphalangiennes distales (nodosités d’Heberden) et proximales (Bouchard) ; les métacarpophalangiennes sont habituellement épargnées : leur atteinte doit faire chercher une hémochromatose ou une chondrocalcinose. La rhizarthrose montre un pincement trapézométacarpien avec subluxation.",
    SFR, saisie=vrai_faux("V Métacarpophalangiennes épargnées | Métacarpophalangiennes typiquement atteintes", "V Atteinte des MCP : chercher une hémochromatose | Atteinte des MCP : arthrose banale", "V Rhizarthrose : subluxation trapézométacarpienne | Rhizarthrose : érosions en pointe de crayon")))
C(Carte("arth-w2-dd1", "129-08", "maladies", "Différentiels de l’arthrose", "match", 3,
    "Associer chaque localisation arthrosique à un diagnostic différentiel.",
    ["Appariement"],
    ["Douleur", "Articulation"],
    "Différentiels",
    "Coxarthrose : cruralgie, pathologie viscérale pelvienne, ostéonécrose, tendinopathie glutéale. Gonarthrose : lésion méniscale, algodystrophie, douleur projetée de hanche, chondrocalcinose. Arthrose digitale : rhumatisme psoriasique, polyarthrite rhumatoïde, chondrocalcinose.",
    COFER, saisie=appariement(("Coxarthrose", "Cruralgie"), ("Gonarthrose", "Lésion méniscale"), ("Arthrose digitale", "Rhumatisme psoriasique"))))

# --- couverture 2026-12 (vague 30) ---

# --- couverture 2026-12 (vague 34) ---
C(Carte("arth-b3-dd1", "129-15", "maladies", "Arthrose de hanche : diagnostics différentiels", "multiple", 2,
    "Douleur de hanche : diagnostics différentiels de l’arthrose ?",
    ["Tendinopathie du moyen fessier", "Fracture de fatigue", "Ostéonécrose"],
    ["Hanche", "Douleur"],
    "Différentiels",
    "Diagnostics différentiels de l’arthrose : arthrite (syndrome inflammatoire biologique, liquide inflammatoire), chondrocalcinose (calcifications méniscales), ostéonécrose, fracture de fatigue ; à la hanche : tendinopathie du moyen fessier, cruralgie, pathologie viscérale pelvienne. Liquide arthrosique mécanique < 1 000 éléments/mm³.",
    COFER, saisie=multiple("+Tendinopathie du moyen fessier", "+Fracture de fatigue", "+Ostéonécrose", "Épicondylite", "Syndrome du canal carpien")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("arth-c3-fdr1", "129-05", "etiologies", "Arthrose : facteurs mécaniques", "multiple", 2,
    "Arthrose secondaire : facteurs locaux ?",
    ["Rupture ligamentaire", "Méniscectomie", "Fracture articulaire"],
    ["Arthrose", "Genou"],
    "Locaux",
    "Facteurs de risque d’arthrose : âge, sexe féminin, obésité (surcharge mécanique et syndrome métabolique), génétique ; facteurs locaux : troubles architecturaux (genu varum, dysplasie de hanche, conflit fémoro-acétabulaire), antécédent de fracture articulaire, de rupture ligamentaire ou de méniscectomie, activités professionnelles (port de charges, agenouillement), sport intensif.",
    OARSI, saisie=multiple("+Rupture ligamentaire", "+Méniscectomie", "+Fracture articulaire", "Ostéoporose", "Hypothyroïdie")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("arth-d3-rx1", "129-10", "imagerie", "Arthrose : quatre signes", "multiple", 1,
    "Radiographie : signes élémentaires de l’arthrose ?",
    ["Ostéophytes", "Géodes sous-chondrales", "Ostéocondensation sous-chondrale"],
    ["Articulation", "Radiographie"],
    "Signes",
    "Les quatre signes radiographiques élémentaires de l’arthrose : pincement localisé de l’interligne en zone d’appui, ostéophytes (production osseuse marginale), ostéocondensation sous-chondrale, géodes sous-chondrales ; pas de déminéralisation ni d’érosion, sauf dans l’arthrose digitale érosive ; une déminéralisation épiphysaire et des érosions marginales orientent vers une arthrite.",
    SFR, saisie=multiple("+Ostéophytes", "+Géodes sous-chondrales", "+Ostéocondensation sous-chondrale", "Déminéralisation en bande épiphysaire", "Érosions marginales")))
C(Carte("arth-d3-cox1", "129-11", "imagerie", "Coxarthrose : forme radiologique", "unique", 2,
    "Coxarthrose : forme radiologique la plus fréquente ?",
    ["Supéro-externe"],
    ["Hanche", "Radiographie"],
    "Forme",
    "Coxarthrose : pincement de l’interligne coxofémoral, le plus souvent supéro-externe (forme la plus fréquente, souvent sur dysplasie), plus rarement supéro-interne ou concentrique ; ostéophytes du toit du cotyle et en collerette autour de la tête fémorale, géodes, condensation ; radiographie du bassin de face debout et faux profil de Lequesne.",
    SFR, saisie=unique("+Supéro-externe", "Supéro-interne avec protrusion acétabulaire", "Concentrique", "Inférieure")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("arth-e3-sec1", "129-20", "etiologies", "Arthrose secondaire : causes", "match", 2,
    "Arthrose secondaire et cause : appariez.",
    ["Appariement"],
    ["Arthrose", "Causes"],
    "Causes",
    "Arthrose secondaire (sujet jeune, localisation inhabituelle, évolution rapide) : coxarthrose sur dysplasie de hanche, épiphysiolyse, ostéonécrose ; gonarthrose sur désaxation (genu varum), séquelle de fracture ou méniscectomie ; arthropathies métaboliques (hémochromatose : MCP 2 et 3, coefficient de saturation de la transferrine ; chondrocalcinose) ; arthrite antérieure.",
    COFER, saisie=appariement(("Arthrose des MCP 2 et 3", "Hémochromatose"), ("Coxarthrose du sujet jeune", "Dysplasie de hanche"), ("Gonarthrose fémoro-tibiale médiale", "Genu varum"), ("Gonarthrose après chirurgie du genou", "Méniscectomie"))))

# --- couverture 2026-12 (vague 40) ---
C(Carte("arth-h3-dd1", "129-15", "maladies", "Arthrose : diagnostics différentiels", "match", 3,
    "Indice et diagnostic différentiel de l’arthrose : appariez.",
    ["Appariement"],
    ["Articulation", "Différentiel"],
    "Différentiels",
    "Diagnostics différentiels de l’arthrose : arthrite inflammatoire (raideur matinale prolongée, syndrome inflammatoire biologique), chondrocalcinose (donne des calcifications méniscales), lésion méniscale, pathologie périarticulaire (tendinopathie, bursite), douleur projetée (pathologie viscérale pelvienne pour la hanche) ; arthrose : dérouillage matinal bref < 15-30 minutes.",
    COFER, saisie=appariement(("Raideur matinale prolongée", "Rhumatisme inflammatoire"), ("Calcifications méniscales", "Chondrocalcinose"), ("Blocage du genou", "Lésion méniscale"), ("Douleur pelvienne irradiée", "Pathologie viscérale"))))
C(Carte("arth-h3-fdr1", "129-05", "etiologies", "Arthrose : facteurs de risque", "multiple", 2,
    "Arthrose : facteurs de risque ?",
    ["Port de charges professionnel", "Sports pivots à haut niveau", "Méniscectomie"],
    ["Articulation", "Poids"],
    "Risque",
    "Facteurs de risque d’arthrose : âge, obésité (gonarthrose par surcharge mécanique ; arthrose des mains via le syndrome métabolique et l’inflammation de bas grade), facteurs locaux (dysplasie, traumatisme, méniscectomie), activités professionnelles (port de charges, agenouillement), sports pivots à haut niveau.",
    COFER, saisie=multiple("+Port de charges professionnel", "+Sports pivots à haut niveau", "+Méniscectomie", "Ostéoporose densitométrique", "Maigreur")))
C(Carte("arth-h3-diag1", "129-07", "signes", "Arthrose : clinique selon le site", "match", 2,
    "Associer chaque arthrose à son signe typique",
    ["Appariement"],
    ["Articulation", "Usure"],
    "Clinique",
    "Douleur mécanique avec dérouillage matinal bref (< 15-30 min) ; coxarthrose : douleur du pli de l’aine irradiant à la face antérieure de la cuisse jusqu’au genou, limitation de flexion et de rotation interne, boiterie ; gonarthrose fémoropatellaire : douleur antérieure à la descente des escaliers ; arthrose digitale : nodosités d’Heberden.",
    COFER, saisie=appariement(("Coxarthrose", "Douleur du pli de l’aine"), ("Gonarthrose fémoropatellaire", "Douleur à la descente des escaliers"), ("Arthrose digitale", "Nodosités d’Heberden"))))

# --- couverture 2026-12 (vague 41) ---
C(Carte("arth-i3-rx1", "129-12", "imagerie", "Gonarthrose : radiographies", "truefalse", 2,
    "Radiographies de gonarthrose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Genou", "Radiographie"],
    "Clichés",
    "Radiographies du genou : face en charge bilatérale, profil, incidence en schuss (genou fléchi en charge, qui démasque un pincement fémorotibial postérieur invisible sur la face), défilé fémoropatellaire ; pincement souvent médial sur genu varum, latéral sur genu valgum ; ostéophytes, condensation sous-chondrale.",
    COFER, saisie=vrai_faux("V Clichés en charge | Clichés couchés sans charge", "V Schuss : pincement postérieur démasqué | Schuss : pincement antérieur démasqué", "F Genu varum : pincement latéral | Genu varum : pincement médial")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("arth-j3-cox1", "129-11", "imagerie", "Coxarthrose : radiographie", "truefalse", 2,
    "Radiographie de coxarthrose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Hanche", "Radio"],
    "Coxarthrose",
    "Coxarthrose : radiographie du bassin de face debout et faux profil de Lequesne ; pincement de l’interligne coxofémoral, supéro-externe (forme la plus fréquente, souvent sur dysplasie), plus rarement supéro-interne ; ostéophytes du toit du cotyle et en collerette autour de la tête fémorale ; ostéocondensation, géodes.",
    COFER, saisie=vrai_faux("V Pincement supéro-externe le plus fréquent | Pincement supéro-interne le plus fréquent", "V Faux profil de Lequesne utile | Profil de Lequesne inutile", "F Bassin couché suffisant pour l’interligne | Bassin debout recommandé pour l’interligne")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("arth-k3-eval1", "129-16", "scores", "Évaluer une arthrose", "truefalse", 2,
    "Évaluation d’une arthrose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Articulation", "Douleur"],
    "Lequesne",
    "L’évaluation porte sur la douleur (échelle numérique), le retentissement fonctionnel (périmètre de marche, escaliers ; indices algofonctionnels de Lequesne pour la hanche et le genou, WOMAC), le retentissement psychologique et l’atteinte radiographique (mesure de l’interligne) ; ces éléments guident l’indication chirurgicale.",
    COFER, saisie=vrai_faux("V Indice de Lequesne | Score de Glasgow", "V Échelle numérique de la douleur | Pas d’évaluation de la douleur", "F Indication chirurgicale sur l’aspect radiographique | Indication chirurgicale selon douleur, fonction et radio")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("arth-n3-fdr1", "129-05", "etiologies", "Arthrose : facteurs de risque", "match", 2,
    "Associer chaque facteur de risque à l’arthrose qu’il favorise surtout",
    ["Appariement"],
    ["Articulation", "Risque"],
    "Facteurs",
    "Facteurs de risque d’arthrose : âge, sexe féminin, génétique ; l’obésité favorise la gonarthrose par la surcharge mécanique et l’arthrose des mains via le syndrome métabolique (inflammation de bas grade) ; facteurs locaux : dysplasie de hanche et conflit fémoro-acétabulaire (coxarthrose), séquelles de traumatisme ou de méniscectomie, désaxation (genu varum), sport intensif et activités professionnelles sollicitant l’articulation.",
    COFER, saisie=appariement(("Surcharge pondérale", "Gonarthrose"), ("Syndrome métabolique", "Arthrose digitale"), ("Conflit fémoro-acétabulaire", "Coxarthrose"), ("Méniscectomie ancienne", "Arthrose fémoro-tibiale"))))

# --- couverture 2026-12 (vague 48) ---
C(Carte("arth-p3-loc1", "129-05", "etiologies", "Arthrose : facteurs de risque", "truefalse", 2,
    "Arthrose : traumatismes, sport intensif et inflammation, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Articulation", "Cartilage"],
    "Facteurs",
    "Facteurs de risque d’arthrose : généraux (âge, sexe féminin, obésité par surcharge mécanique et inflammation de bas grade du syndrome métabolique, génétique) et locaux (antécédents de traumatisme articulaire, rupture ligamentaire, méniscectomie, troubles architecturaux, activités professionnelles sollicitant l’articulation : agenouillement, port de charges ; sport intensif).",
    COFER, saisie=vrai_faux("V Antécédent de traumatisme articulaire | Traumatisme articulaire sans rôle", "V Sport intensif facteur local | Sport intensif protecteur", "V Inflammation de bas grade impliquée | Arthrose purement mécanique")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("arth-u3-pre1", "129-02", "sante-publique", "Arthrose : prévalence", "unique", 2,
    "Arthrose : place parmi les maladies articulaires ?",
    ["La plus fréquente"],
    ["Articulation", "Âge"],
    "Prévalence",
    "Prévalence de l’arthrose : maladie articulaire la plus fréquente (≈ 10 millions de personnes en France), augmente avec l’âge ; dissociation radio-clinique : l’arthrose radiologique est plus fréquente que l’arthrose symptomatique ; localisations : genou, hanche, mains, rachis.",
    COFER, saisie=unique("+La plus fréquente", "Rare avant 80 ans", "Moins fréquente que la goutte", "Surtout l’enfant")))
C(Carte("arth-u3-car1", "129-04", "mecanismes", "Arthrose : tissu atteint", "unique", 2,
    "Arthrose : tissu dont la dégradation est centrale ?",
    ["Cartilage articulaire"],
    ["Usure", "Chondrocyte"],
    "Structure",
    "Physiopathologie de l’arthrose : maladie de l’articulation entière centrée sur la dégradation du cartilage (métalloprotéases, chondrocytes activés), remaniement de l’os sous-chondral (ostéophytes, condensation), synovite inflammatoire de bas grade ; facteurs mécaniques et métaboliques.",
    COFER, saisie=unique("+Cartilage articulaire", "Synoviale seule", "Ligaments croisés", "Enthèses et insertions tendineuses")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("arth-ov1-dig", "129-01", "maladies", "Nodosités des IPD", "unique", 3,
    "Nodosités dures des interphalangiennes distales, douleurs mécaniques des doigts : diagnostic ?",
    ["Arthrose digitale"],
    ["Heberden", "Bouchard"],
    "Terrain",
    "Arthrose digitale : femme après la ménopause, nodosités d’Heberden (interphalangiennes distales) et de Bouchard (interphalangiennes proximales), rhizarthrose ; poussées congestives possibles, forme érosive ; la polyarthrite rhumatoïde épargne les interphalangiennes distales ; le rhumatisme psoriasique peut les toucher, avec atteinte unguéale.",
    COFER, saisie=unique("+Arthrose digitale", "Polyarthrite rhumatoïde", "Goutte", "Rhumatisme psoriasique")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-129-01", "129-09", "imagerie", "Arthrose", "unique", 5,
    "Coxarthrose débutante postérieure : quelle incidence la montre ?",
    ["Faux profil de Lequesne"],
    ["Interligne antéro-supérieur aussi", "Debout"],
    "Imagerie",
    "Le faux profil dégage les parties antérieure et postérieure de l’interligne coxofémoral.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Faux profil de Lequesne", "Bassin de face couché", "Schuss", "Fémoro-patellaire")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-129-02", "129-08", "maladies", "Douleur de hanche", "unique", 5,
    "Douleur latérale de hanche, impossible de dormir sur ce côté : quel diagnostic ?",
    ["Tendinopathie du moyen fessier"],
    ["Grand trochanter sensible", "Mobilité normale"],
    "Diagnostic",
    "La coxarthrose fait mal au pli de l’aine, pas sur le côté.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Tendinopathie du moyen fessier", "Sacro-iliite", "Cruralgie", "Hernie inguinale")))
C(Carte("v70-129-03", "129-09", "imagerie", "Gonarthrose", "unique", 6,
    "Genoux en charge fléchis à 30° (Schuss) : quel compartiment est mieux vu ?",
    ["Fémorotibial postérieur"],
    ["Pincement précoce", "Cliché de face"],
    "Imagerie",
    "L’usure débute souvent en arrière et passe inaperçue genou tendu.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Fémorotibial postérieur", "Tubérosité tibiale", "Tibiofibulaire", "Fémorotibial antérieur")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-129-04", "129-22", "signes", "Omarthrose", "unique", 6,
    "Omarthrose : quelle rotation de l’épaule se limite en premier ?",
    ["Externe"],
    ["Mobilité passive", "Coude au corps"],
    "Sémiologie",
    "La capsulite limite aussi surtout la rotation externe.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Externe", "Interne", "Aucune", "Les deux d’emblée")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-129-05", "129-07", "signes", "Arthrose", "unique", 7,
    "Gonarthrose fémoropatellaire : quel signe à l’examen ?",
    ["Rabot"],
    ["Douleur en descendant", "Frottement de la rotule"],
    "Exploration",
    "Signe du cinéma aussi.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Rabot", "Tiroir", "Lachman", "Baker")))
C(Carte("v70-129-06", "129-07", "signes", "Arthrose", "unique", 7,
    "Coxarthrose : quelle démarche compensatrice ?",
    ["Boiterie de Trendelenburg"],
    ["Bassin penché côté opposé", "Moyen fessier faible"],
    "Sémiologie",
    "Ou esquive de l’appui.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Boiterie de Trendelenburg", "Steppage", "Marche talonnante", "Marche ébrieuse")))
C(Carte("v70-129-07", "129-07", "sante-publique", "Arthrose", "unique", 7,
    "Gonarthrose débutante : combien de séances d’activité physique par semaine ?",
    ["3 à 5"],
    ["Vélo, natation, marche", "Renforcement du quadriceps"],
    "Nombre",
    "Perte de poids si excès.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+3 à 5", "10 à 12", "1", "Toute la journée")))
C(Carte("v70-129-08", "129-08", "maladies", "Arthrose", "unique", 7,
    "Gonalgie d’un seul tenant avec radio normale et douleur nocturne : que craindre ?",
    ["Tumeur osseuse"],
    ["Avant 20 ans surtout", "IRM urgente"],
    "Diagnostic",
    "Douleur sourde, non mécanique.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Tumeur osseuse", "Arthrose débutante", "Chondropathie", "Entorse")))
C(Carte("v70-129-09", "129-08", "maladies", "Arthrose", "unique", 7,
    "Douleur de hanche irradiant au genou : pourquoi examiner la hanche ?",
    ["Nerf obturateur commun"],
    ["Douleur projetée", "Gonalgie isolée"],
    "Diagnostic",
    "Règle : tout genou, la hanche.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Nerf obturateur commun", "Même articulation", "Même muscle", "Ligament commun")))
C(Carte("v70-129-10", "129-09", "imagerie", "Arthrose", "unique", 7,
    "Arthrose digitale typique : quelle imagerie ?",
    ["Aucune"],
    ["Nodules d’Heberden", "Diagnostic clinique"],
    "Repère",
    "Radiographie si doute avec un rhumatisme.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Aucune", "IRM", "Échographie systématique", "Scintigraphie")))
C(Carte("v70-129-11", "129-10", "imagerie", "Arthrose", "unique", 7,
    "Arthrose érosive des doigts : quel signe radiographique ?",
    ["Aspect en aile de mouette"],
    ["Interphalangiennes", "Érosions centrales"],
    "Imagerie",
    "Poussées inflammatoires.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Aspect en aile de mouette", "Érosion marginale des MCP", "Géode en hallebarde", "Double contour")))
C(Carte("v70-129-12", "129-15", "signes", "Arthrose", "unique", 7,
    "Genou qui se bloque puis se libère, radiographie normale : quelle cause ?",
    ["Lésion méniscale"],
    ["Torsion", "IRM"],
    "Sémiologie",
    "Corps étranger : visible au cliché.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Lésion méniscale", "Gonarthrose évoluée", "Polyarthrite", "Goutte")))
C(Carte("v70-129-13", "129-15", "signes", "Arthrose", "unique", 7,
    "Douleur latérale de hanche, rotation libre, pression du trochanter douloureuse : quelle cause ?",
    ["Tendinopathie glutéale"],
    ["Femme de 55 ans", "Décubitus latéral pénible"],
    "Sémiologie",
    "Arthrose : douleur inguinale.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Tendinopathie glutéale", "Hernie inguinale", "Fracture du bassin", "Coxite")))
C(Carte("v70-129-14", "129-22", "medicaments", "Arthrose", "unique", 7,
    "Arthrose d’épaule évoluée : quelle prothèse si la coiffe est rompue ?",
    ["Prothèse inversée"],
    ["Deltoïde seul moteur", "Après 65-70 ans"],
    "Traitement",
    "Anatomique si coiffe saine.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Prothèse inversée", "Prothèse anatomique", "Prothèse de hanche", "Arthrodèse")))
C(Carte("v70-129-15", "129-22", "signes", "Arthrose", "unique", 7,
    "Omarthrose centrée : quelle structure est intacte ?",
    ["Coiffe des rotateurs"],
    ["Prothèse anatomique possible", "Testing normal"],
    "Anatomie",
    "Excentrée : ascension de la tête.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Coiffe des rotateurs", "Cartilage glénoïdien", "Tête humérale", "Interligne")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-129-16", "129-11", "imagerie", "Coxarthrose", "unique", 7,
    "Coxarthrose : quelle mesure répétée signe une forme destructrice rapide ?",
    ["Pincement > 2 mm par an"],
    ["Peu d’ostéophytes", "Prothèse rapide"],
    "Imagerie",
    "Infection à éliminer.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Pincement > 2 mm par an", "Pincement > 0,1 mm par an", "Ostéophyte unique", "Angle cervicodiaphysaire")))
C(Carte("v70-129-17", "129-14", "imagerie", "Arthrose", "unique", 7,
    "Genou : quelle radio montre le mieux le pincement fémorotibial ?",
    ["Schuss"],
    ["Debout, genoux fléchis à 30°", "Comparatif"],
    "Imagerie",
    "Défilé : rotule.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Schuss", "Face couché", "Profil strict", "Défilé fémoropatellaire")))
C(Carte("v70-129-18", "129-20", "etiologies", "Arthrose", "unique", 7,
    "Arthrose des chevilles et des épaules à 50 ans : quelle orientation ?",
    ["Arthrose secondaire"],
    ["Sites inhabituels", "Fer, calcium, traumatisme"],
    "Étiologie",
    "Hémochromatose, hémophilie.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Arthrose secondaire", "Arthrose banale", "Vieillissement normal", "Goutte seule")))
C(Carte("v70-129-19", "129-21", "medicaments", "Arthrose", "unique", 7,
    "Gonarthrose interne avec genu varum à 55 ans : quelle chirurgie conservatrice ?",
    ["Ostéotomie tibiale de valgisation"],
    ["Sujet jeune, actif", "Compartiment unique"],
    "Traitement",
    "Retarde la prothèse.",
    ("Bannuru RR et al. OARSI guidelines for the non-surgical management of knee, hip, and polyarticular osteoarthritis. Osteoarthritis Cartilage 2019;27:1578-89", "https://doi.org/10.1016/j.joca.2019.06.011"), saisie=unique("+Ostéotomie tibiale de valgisation", "Arthrodèse", "Prothèse totale d’emblée", "Synovectomie")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-129-20", "129-03", "signes", "Arthrose", "unique", 7,
    "Arthrose de la base du pouce : quel nom ?",
    ["Rhizarthrose"],
    ["Trapézo-métacarpienne", "Orthèse de repos"],
    "Sémiologie",
    "Femme ménopausée.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Rhizarthrose", "Omarthrose", "Hallux rigidus", "Bouchard")))
C(Carte("v70-129-21", "129-04", "mecanismes", "Arthrose", "unique", 7,
    "Arthrose : quel os réagit sous le cartilage ?",
    ["Os sous-chondral"],
    ["Condensation, géodes", "Radiographie"],
    "Anatomie",
    "Ostéophytes en bordure.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Os sous-chondral", "Diaphyse", "Médullaire", "Os spongieux iliaque")))
C(Carte("v70-129-22", "129-16", "signes", "Arthrose", "unique", 7,
    "Indice de Lequesne : à partir de quel score discuter une prothèse ?",
    ["> 10 à 12"],
    ["Sur 24", "Malgré le traitement médical"],
    "Seuil",
    "Hanche ou genou.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+> 10 à 12", "> 1", "> 3", "> 40")))
C(Carte("v71-129-01", "129-16", "scores", "Score de Lequesne", "unique", 7,
    "Indice de Lequesne : que coûte un score supérieur à 12 au patient ?",
    ["Une gêne extrêmement sévère"],
    ["Douleur, marche, vie quotidienne", "Prothèse"],
    "Niveau",
    "Le score évalue douleur, périmètre de marche et activités. Au-delà de 10 à 12, on discute la chirurgie.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Une gêne extrêmement sévère", "Une gêne minime", "Une gêne modérée", "Aucune gêne")))
C(Carte("v71-129-02", "129-13", "signes", "Bosses des doigts", "unique", 2,
    "Quel nom portent les bosses osseuses au bout des doigts dans l’arthrose ?",
    ["Nodules d’Heberden"],
    ["IPD", "Femme, hérédité"],
    "Nom",
    "Ceux de Bouchard siègent aux interphalangiennes proximales.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Nodules d’Heberden", "Nodules de Bouchard", "Tophus", "Nodules rhumatoïdes")))
C(Carte("v71-129-03", "129-13", "etiologies", "Deux jointures suspectes", "unique", 6,
    "Arthrose des 2ᵉ et 3ᵉ métacarpophalangiennes : quelle maladie chercher ?",
    ["Hémochromatose"],
    ["Ferritine, saturation", "Ostéophytes en crochet"],
    "Maladie",
    "Ces articulations ne s’usent presque jamais sans cause.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Hémochromatose", "Goutte", "Lupus", "Maladie de Wilson")))
C(Carte("v71-129-04", "129-13", "imagerie", "Aile d’oiseau", "unique", 7,
    "Quelle image dessine l’arthrose érosive des doigts sur la radiographie ?",
    ["Ailes de mouette"],
    ["Érosion centrale", "Poussées inflammatoires"],
    "Image",
    "Le rhumatisme psoriasique érode, lui, les bords de l’articulation.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Ailes de mouette", "Coup de crayon", "Coquille d’œuf", "Cocarde")))
C(Carte("v71-129-05", "129-05", "etiologies", "Genou et balance", "unique", 2,
    "Sur quel facteur de risque de gonarthrose peut-on agir ?",
    ["Surpoids"],
    ["5 kg en moins", "Douleur réduite"],
    "Facteur",
    "Perdre 10 % du poids réduit la douleur de moitié environ.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Surpoids", "Âge", "Sexe", "Hérédité")))
C(Carte("v71-129-06", "129-05", "mecanismes", "Graisse et mains", "unique", 7,
    "Pourquoi l’obésité use-t-elle aussi les doigts, qui ne portent pas ?",
    ["Syndrome métabolique"],
    ["Adipokines", "Inflammation de bas grade"],
    "Explication",
    "Le tissu adipeux libère des médiateurs qui abîment le cartilage.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Syndrome métabolique", "Excès de marche", "Carence en calcium", "Manque de soleil")))
C(Carte("v71-129-07", "129-08", "maladies", "Genou de l’adolescent", "unique", 3,
    "Masse dure et douloureuse près du genou d’un adolescent : que craindre ?",
    ["Tumeur osseuse"],
    ["Réveils nocturnes", "Radiographie sans attendre"],
    "Crainte",
    "La biopsie se fait dans un centre expert.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Tumeur osseuse", "Maladie d’Osgood-Schlatter", "Kyste poplité", "Tendinite")))
C(Carte("v71-129-08", "129-10", "imagerie", "Usé là où ça porte", "unique", 2,
    "Cliché debout d’une gonarthrose : comment est l’amincissement de l’interligne ?",
    ["Localisé, en zone d’appui"],
    ["Ostéophytes", "Condensation sous-chondrale"],
    "Topographie",
    "L’incidence en schuss le montre mieux.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Localisé, en zone d’appui", "Diffus et régulier", "Absent", "Circonférentiel avec érosions")))
C(Carte("v71-129-09", "129-10", "imagerie", "Os trop transparent", "unique", 3,
    "Articulation gonflée d’allure inflammatoire : quel signe osseux précoce sur le cliché ?",
    ["Déminéralisation épiphysaire"],
    ["Bande claire", "Tuméfaction des parties molles"],
    "Signe",
    "Les érosions apparaissent plus tard.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Déminéralisation épiphysaire", "Ostéophyte", "Condensation sous-chondrale", "Géode d’hyperpression")))
C(Carte("v71-129-10", "129-10", "imagerie", "Un oiseau sur l’interphalangienne", "unique", 4,
    "Doigts d’une femme ménopausée, poussées douloureuses, érosions centrales : quelle image ?",
    ["Aspect en aile de mouette"],
    ["Interphalangiennes distales", "Forme érosive"],
    "Image",
    "Les poussées sont très inflammatoires.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Aspect en aile de mouette", "Aspect en coup d’ongle", "Image en rail", "Aspect en queue de radis")))
C(Carte("v71-129-11", "129-07", "signes", "Il ne croise plus les jambes", "unique", 1,
    "Arthrose de hanche débutante : quelle mobilité se perd d’abord ?",
    ["Rotation interne"],
    ["Enfiler ses chaussettes devient dur", "Examen couché"],
    "Mouvement",
    "On la teste genou et hanche fléchis.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Rotation interne", "Flexion", "Abduction", "Extension du genou")))
C(Carte("v71-129-12", "129-07", "signes", "Le bruit sous la rotule", "unique", 1,
    "Douleur en descendant l’escalier : quel signe en mobilisant la rotule ?",
    ["Rabot"],
    ["Craquement perçu à la main", "Compartiment antérieur"],
    "Signe",
    "La main perçoit un craquement.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Rabot", "Tiroir antérieur", "Choc rotulien isolé", "Lachman")))
C(Carte("v71-129-13", "129-07", "signes", "Le bassin bascule", "unique", 2,
    "Coxarthrose, épaule qui penche du côté malade à chaque pas : quelle démarche ?",
    ["Boiterie de Trendelenburg"],
    ["Moyen fessier faible", "Canne du côté opposé"],
    "Démarche",
    "La canne se tient du côté opposé à la douleur.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Boiterie de Trendelenburg", "Steppage", "Marche en ciseaux", "Marche dandinante du Parkinson")))
C(Carte("v71-129-14", "129-07", "prises-en-charge", "Bouger malgré le genou", "unique", 2,
    "Arthrose du genou : à quelle fréquence hebdomadaire faire marche ou vélo ?",
    ["3 à 5"],
    ["Sans impact", "Douleur tolérée"],
    "Séances",
    "Une douleur légère pendant l’effort est acceptable.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+3 à 5", "0", "1", "14")))
C(Carte("v71-129-15", "129-06", "maladies", "Une petite taille et des hanches usées", "unique", 3,
    "Arthrose des hanches et du rachis à 25 ans chez un sujet petit : quelle maladie ?",
    ["Dysplasie spondylo-épiphysaire"],
    ["Génétique", "Vertèbres aplaties"],
    "Maladie",
    "Les vertèbres y sont aplaties sur la radiographie.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Dysplasie spondylo-épiphysaire", "Maladie de Paget", "Spondyloarthrite axiale débutante", "Goutte")))
C(Carte("v71-129-16", "129-22", "imagerie", "Un éperon sous la tête", "unique", 2,
    "Arthrose glénohumérale, coiffe intacte : que montre la radiographie de face ?",
    ["Ostéophyte inférieur de la tête humérale"],
    ["Interligne pincé", "Coiffe respectée"],
    "Signe",
    "La tête reste centrée car la coiffe est conservée.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Ostéophyte inférieur de la tête humérale", "Ascension avec pincement sous l’acromion", "Géode du trochiter avec calcification", "Luxation postérieure de l’épaule")))
C(Carte("v71-129-17", "129-22", "signes", "Le geste perdu en premier", "unique", 2,
    "Épaule arthrosique débutante : quelle rotation tester d’abord ?",
    ["Externe"],
    ["Coude au corps", "Amplitude passive aussi"],
    "Rotation",
    "La perte touche les mouvements actifs et passifs.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Externe", "Interne", "Cervicale", "Lombaire")))
C(Carte("v71-129-18", "129-22", "prises-en-charge", "Quand la coiffe a lâché", "unique", 2,
    "Omarthrose excentrée sans tendons fonctionnels : quelle prothèse poser ?",
    ["Prothèse inversée"],
    ["Deltoïde utilisé", "Après 70 ans surtout"],
    "Prothèse",
    "Le deltoïde remplace alors les tendons rompus.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Prothèse inversée", "Prothèse anatomique", "Prothèse de resurfaçage", "Prothèse à deux condyles")))
C(Carte("v71-129-19", "129-20", "biologie", "Une poignée de main douloureuse", "unique", 2,
    "Deuxième et troisième métacarpo-phalangiennes usées, diabète, asthénie : quel dosage demander ?",
    ["Coefficient de saturation de la transferrine"],
    ["Au-delà de 45 %", "Mutation C282Y ensuite"],
    "Dosage",
    "Au-delà de 45 %, on cherche la mutation HFE.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Coefficient de saturation de la transferrine", "Facteur rhumatoïde", "Uricémie", "Anticorps anti-CCP")))
C(Carte("v71-129-20", "129-20", "etiologies", "Un siège qui n’est pas banal", "unique", 2,
    "Usure du coude ou de la cheville sans traumatisme : que faut-il évoquer ?",
    ["Arthrose secondaire"],
    ["Chondrocalcinose, hémochromatose, ostéonécrose", "Âge jeune"],
    "Conclusion",
    "La forme primitive épargne ces articulations.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Arthrose secondaire", "Arthrose primitive banale", "Arthrose digitale", "Arthrose érosive des doigts")))
C(Carte("v71-129-21", "129-09", "imagerie", "Debout, pas couché", "unique", 2,
    "Pincement fémorotibial à mesurer : quel cliché fait porter le poids du corps ?",
    ["Genoux en charge de face"],
    ["Comparatif", "Complété par le schuss"],
    "Cliché",
    "Couché, l’interligne paraît faussement normal.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Genoux en charge de face", "Genou couché de profil", "Fémur entier de face", "Genou en décharge oblique")))
C(Carte("v71-129-22", "129-09", "imagerie", "De trois quarts, pour voir l’avant et l’arrière", "unique", 3,
    "Interligne de hanche normal de face mais douleur typique : quelle incidence complémentaire ?",
    ["Faux profil de Lequesne"],
    ["Couverture antérieure du cotyle", "Pincement postérieur"],
    "Incidence",
    "Il dégage les parties antérieure et postérieure.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Faux profil de Lequesne", "Cliché de Schuss", "Incidence de Garth", "Profil de Lamy")))
C(Carte("v71-129-23", "129-09", "imagerie", "En position du skieur", "unique", 3,
    "Cliché en schuss : quelle partie du genou dévoile-t-il ?",
    ["Fémorotibial postérieur"],
    ["Flexion à 30°", "Usure précoce"],
    "Compartiment",
    "C’est là que l’usure commence souvent.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Fémorotibial postérieur", "Fémoropatellaire externe", "Tibiofibulaire supérieur", "Fémorotibial antérieur strict")))
C(Carte("v71-129-24", "129-09", "imagerie", "Le diagnostic est dans la main", "unique", 2,
    "Nodules d’Heberden chez une femme de 65 ans : quel examen d’imagerie prescrire ?",
    ["Aucune"],
    ["Diagnostic clinique", "Radiographie si doute"],
    "Imagerie",
    "La radiographie se discute en cas de doute.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Aucune", "Une IRM des mains", "Un scanner bilatéral", "Une scintigraphie")))
C(Carte("v71-129-25", "129-11", "imagerie", "L’usure par le haut", "unique", 2,
    "Forme radiologique la plus commune d’arthrose de hanche : laquelle ?",
    ["Coxarthrose supéroexterne"],
    ["Interligne pincé", "Condensation du toit"],
    "Forme",
    "Une dysplasie favorise cette localisation.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Coxarthrose supéroexterne", "Coxite rhumatoïde", "Ostéonécrose de la tête", "Coxarthrose postérieure")))
C(Carte("v71-129-26", "129-15", "biologie", "Jaune et visqueux", "unique", 2,
    "Genou arthrosique gonflé : quel liquide ramène la ponction ?",
    ["Mécanique, < 1 000 éléments/mm³"],
    ["Citrin et filant", "Culture stérile"],
    "Liquide",
    "La recherche de cristaux complète l’analyse.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Mécanique, < 1 000 éléments/mm³", "Inflammatoire, > 10 000 éléments/mm³", "Purulent, > 50 000 éléments/mm³", "Hématique, incoagulable")))
C(Carte("v71-129-27", "129-15", "maladies", "Quand la CRP s’élève", "unique", 1,
    "Articulation gonflée, CRP à 60, dérouillage d’une heure : quel type d’atteinte ?",
    ["Arthrite"],
    ["Ponction indispensable", "Liquide riche en polynucléaires"],
    "Atteinte",
    "Une cause infectieuse doit être écartée en premier.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Arthrite", "Tendinite", "Lésion méniscale", "Ostéonécrose")))
C(Carte("v71-129-28", "129-15", "maladies", "Une ligne blanche", "unique", 1,
    "Ménisques calcifiés à la radiographie du genou : quelle maladie à cristaux ?",
    ["Chondrocalcinose"],
    ["Pyrophosphate de calcium", "Après 65 ans"],
    "Maladie",
    "Avant 60 ans, on cherche une hémochromatose ou une hyperparathyroïdie.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Chondrocalcinose", "Goutte", "Maladie de Paget", "Ostéochondromatose")))
C(Carte("v71-129-29", "129-15", "maladies", "Le genou qui se coince", "unique", 2,
    "Genou coincé en flexion après un accroupissement : quelle cause ?",
    ["Lésion méniscale"],
    ["Interligne interne douloureux", "Signe de McMurray"],
    "Cause",
    "L’arthroscopie n’est pas systématique après 50 ans.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Lésion méniscale", "Kyste poplité", "Tendinite rotulienne", "Algodystrophie")))
C(Carte("v71-129-30", "129-15", "maladies", "Impossible de dormir de ce côté", "unique", 2,
    "Hanche mobile, douleur vive à la pression du grand trochanter : quelle cause ?",
    ["Tendinopathie glutéale"],
    ["Appui monopodal douloureux", "Femme après 50 ans"],
    "Cause",
    "La rééducation excentrique est le traitement de fond.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Tendinopathie glutéale", "Coxarthrose", "Fracture du col", "Sciatique S1")))
C(Carte("v71-129-31", "129-01", "mecanismes", "Le tissu qui s’use", "unique", 1,
    "Arthrose débutante : quel tissu se fissure d’abord ?",
    ["Cartilage articulaire"],
    ["Sans vaisseau", "Fibrillation"],
    "Tissu",
    "La douleur vient surtout de l’os et de la synoviale.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Cartilage articulaire", "Muscle périarticulaire", "Tendon", "Nerf")))
C(Carte("v71-129-32", "129-01", "maladies", "Des doigts noueux", "unique", 1,
    "Bosses dures au bout des doigts chez une femme de 65 ans : quel diagnostic ?",
    ["Arthrose digitale"],
    ["Heberden", "Hérédité"],
    "Diagnostic",
    "Le traitement est local avant d’être général.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Arthrose digitale", "Goutte tophacée", "Polyarthrite rhumatoïde", "Rhumatisme psoriasique")))
C(Carte("v71-129-33", "129-19", "imagerie", "Des ailes sur la radio", "unique", 3,
    "IPP douloureuses et gonflées, érosion centrale à la radio : quel diagnostic ?",
    ["Arthrose digitale érosive"],
    ["Poussées inflammatoires", "Anti-CCP absents"],
    "Diagnostic",
    "Les érosions de la PR sont, elles, marginales.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Arthrose digitale érosive", "Rhumatisme psoriasique", "Goutte", "Sarcoïdose osseuse")))
C(Carte("v71-129-34", "129-02", "sante-publique", "Au premier rang", "unique", 1,
    "Dix millions de Français touchés : quel rang pour l’arthrose parmi les rhumatismes ?",
    ["La plus fréquente"],
    ["Âge et obésité", "Première cause de prothèse"],
    "Rang",
    "Elle touche deux personnes sur trois après 65 ans.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+La plus fréquente", "La plus rare", "La deuxième après la goutte", "La plus mortelle")))
C(Carte("v71-129-35", "129-04", "mecanismes", "Des enzymes contre une matrice", "unique", 2,
    "Métalloprotéases de l’arthrose : quel tissu détruisent-elles surtout ?",
    ["Cartilage articulaire"],
    ["Agrécanes", "Collagène de type II"],
    "Tissu",
    "Les chondrocytes les sécrètent sous l’effet du stress mécanique.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Cartilage articulaire", "Capsule graisseuse", "Peau", "Nerf sensitif")))
C(Carte("v71-129-36", "129-04", "imagerie", "L’os se condense", "unique", 2,
    "Condensation et géodes d’un genou arthrosique : quel os est remanié ?",
    ["Os sous-chondral"],
    ["Juste sous le cartilage", "Lésions à l’IRM"],
    "Os",
    "Ses microfissures participent à la douleur.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Os sous-chondral", "Os cortical de la diaphyse", "Os spongieux du bassin", "Os périosté")))
C(Carte("v71-129-37", "129-14", "imagerie", "Plier un peu pour mieux voir", "unique", 2,
    "Gonarthrose débutante, face en extension normale : quelle incidence ajouter ?",
    ["Schuss"],
    ["Genou fléchi à 30 degrés", "En charge"],
    "Incidence",
    "Elle dégage la partie postérieure des condyles.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Schuss", "Bobath", "Judet", "Bernageau")))
C(Carte("v71-129-38", "129-03", "maladies", "Un pouce qui coince", "unique", 1,
    "Trapézométacarpienne, orthèse de repos : quel nom ?",
    ["Rhizarthrose"],
    ["Trapézométacarpienne", "Orthèse de repos"],
    "Nom",
    "Une déformation en Z du pouce est tardive.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Rhizarthrose", "Gonarthrose", "Omarthrose", "Cervicarthrose")))
C(Carte("v71-129-39", "129-16", "scores", "De zéro à quatre", "unique", 2,
    "Radiographie d’arthrose : quel stade consigner avant de discuter la chirurgie ?",
    ["Stade de Kellgren-Lawrence"],
    ["Ostéophytes", "Pincement"],
    "Stade",
    "Il va de 0 à 4 ; la gêne du patient pèse davantage que l’image.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Stade de Kellgren-Lawrence", "Stade de Ficat", "Stade de Risser", "Stade de Larsen")))
C(Carte("v71-129-40", "129-16", "signes", "Trois pattes", "unique", 1,
    "Arthrose de hanche : quelle aide à la marche témoigne d’un retentissement important ?",
    ["L’utilisation d’une canne"],
    ["Périmètre réduit", "Main opposée"],
    "Aide",
    "Elle compte dans l’indice de Lequesne.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+L’utilisation d’une canne", "Le port de semelles souples", "L’usage d’un vélo", "Le port d’une montre podomètre")))
C(Carte("v71-129-41", "129-05", "etiologies", "Un cotyle trop court", "unique", 2,
    "Coxarthrose avant 50 ans : quelle anomalie architecturale en cause ?",
    ["Une dysplasie de hanche"],
    ["Douleur de l’aine", "Jeune femme"],
    "Anomalie",
    "Elle peut dater d’une luxation congénitale.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Une dysplasie de hanche", "Un genu varum", "Un pied creux", "Une scoliose")))
C(Carte("v71-129-42", "129-05", "etiologies", "Le trait touchait le cartilage", "unique", 2,
    "Arthrose secondaire : quel traumatisme osseux ancien y conduit ?",
    ["Une fracture articulaire"],
    ["Marche d’escalier", "Pilon tibial"],
    "Traumatisme",
    "Une réduction parfaite limite ce risque.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Une fracture articulaire", "Une fracture de côte", "Une fracture du nez", "Une fracture diaphysaire")))
C(Carte("v71-129-43", "129-05", "etiologies", "Le genou opéré à vingt ans", "unique", 2,
    "Arthrose du genou : quelle chirurgie ancienne la favorise ?",
    ["Une méniscectomie"],
    ["Footballeur", "Compartiment interne"],
    "Chirurgie",
    "C’est pourquoi on préserve le ménisque.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Une méniscectomie", "Une appendicectomie", "Une amygdalectomie", "Une ponction")))
C(Carte("v71-129-44", "129-05", "etiologies", "Le tiroir jamais réparé", "unique", 2,
    "Arthrose secondaire : quel facteur local après une entorse grave du genou ?",
    ["La rupture ligamentaire"],
    ["Instabilité", "Sport à pivot"],
    "Lésion",
    "Le ménisque souffre ensuite.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+La rupture ligamentaire", "L’entorse bénigne", "La tendinite rotulienne", "La contracture")))
C(Carte("v71-129-45", "129-13", "imagerie", "Des becs sur les bords", "unique", 1,
    "Arthrose des IPD à la radiographie : quel signe osseux périphérique ?",
    ["Des ostéophytes marginaux"],
    ["Nodosités", "Pincement"],
    "Signe",
    "Une condensation sous-chondrale s’y associe.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Des ostéophytes marginaux", "Des érosions marginales", "Des lacunes à l’emporte-pièce", "Des calcifications vasculaires")))
C(Carte("v71-129-46", "129-13", "imagerie", "La base du pouce glisse", "unique", 2,
    "Rhizarthrose évoluée à la radiographie : quel déplacement ?",
    ["Une subluxation trapézométacarpienne"],
    ["Pouce en Z", "Pince douloureuse"],
    "Déplacement",
    "Les métacarpophalangiennes sont en général épargnées.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Une subluxation trapézométacarpienne", "Une luxation du lunatum", "Une ascension du scaphoïde", "Un recul du triquetrum")))
C(Carte("v71-129-47", "129-05", "etiologies", "Trente ans de rugby", "unique", 1,
    "Arthrose : quel loisir est un facteur local ?",
    ["Le sport intensif"],
    ["Microtraumatismes", "Genou"],
    "Facteur",
    "Une activité modérée est au contraire bénéfique.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Le sport intensif", "La marche en plaine", "La natation douce", "Le jardinage occasionnel")))
C(Carte("v71-129-48", "129-08", "mecanismes", "Un nerf pour deux articulations", "unique", 7,
    "Quel nerf innerve à la fois la hanche et la face interne du genou ?",
    ["Nerf obturateur"],
    ["Racines L2 à L4", "Adducteurs"],
    "Nerf",
    "Une gonalgie sans lésion du genou fait examiner la hanche.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Nerf obturateur", "Nerf sural", "Nerf tibial", "Nerf pudendal")))
C(Carte("v71-129-49", "129-12", "imagerie", "Debout, genoux pliés", "unique", 4,
    "Gonarthrose : quelle incidence, genoux fléchis en charge, dévoile un pincement postérieur ?",
    ["Le schuss"],
    ["Flexion de 20 à 30°", "Comparatif des deux côtés"],
    "Incidence",
    "Elle détecte un pincement que la face en extension peut manquer.",
    ("SFR · Recommandations pour la prise en charge de la gonarthrose et de la coxarthrose, 2020", "https://sfr.larhumatologie.fr"), saisie=unique("+Le schuss", "Le profil couché", "Le défilé à 90°", "Le cliché de Lauenstein")))
C(Carte("v71-129-50", "129-17", "biologie", "Peu de cellules", "unique", 3,
    "Liquide articulaire d’arthrose : combien d’éléments par mm³ attend-on ?",
    ["Moins de 2 000"],
    ["Liquide jaune et visqueux", "CRP normale"],
    "Cellularité",
    "Au-delà, on cherche une cause inflammatoire ou infectieuse.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 129, arthrose", "https://www.rhumatologie.asso.fr"), saisie=unique("+Moins de 2 000", "Environ 10 000", "Plus de 50 000", "Aucun")))
