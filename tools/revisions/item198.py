"""Item 198 · Arthropathies microcristallines."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, tri, unique, vrai_faux

COFER = ("Collège français des enseignants en rhumatologie (COFER) · Item 198, arthropathies microcristallines", "https://www.rhumatologie.asso.fr")
SFR = ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002")
EULAR = ("EULAR · Recommendations for the management of calcium pyrophosphate deposition, 2023 ; gout 2016", "https://www.eular.org")

LOT = Lot(items=[198], theme={198: "rhumato"}, icone={198: "joint"}, etiquette={198: "Microcristaux"})
C = LOT.cartes.append

C(Carte("crist-trois", "198-01", "maladies", "Trois microcristaux", "match", 1,
    "Associe chaque microcristal à la maladie qu’il provoque.",
    ["Urate de sodium : goutte ; pyrophosphate de calcium : chondrocalcinose ; apatite : tendinopathie calcifiante"],
    ["Biréfringence", "Calcifications"],
    "Microcristaux",
    "Trois microcristaux sont impliqués en pathologie articulaire : l’urate de sodium (goutte), le pyrophosphate de calcium (rhumatisme à pyrophosphate de calcium, ou chondrocalcinose) et les phosphates de calcium basiques, principalement l’hydroxyapatite (tendinopathies calcifiantes, périarthrites aiguës, arthropathies destructrices).",
    COFER, saisie=appariement(("Urate de sodium", "Goutte"), ("Pyrophosphate de calcium", "Chondrocalcinose"), ("Hydroxyapatite", "Tendinopathie calcifiante"))))
C(Carte("crist-uricemie", "198-02", "seuils", "Seuil d’hyperuricémie", "slider", 1,
    "Seuil d’hyperuricémie, en µmol/L ?",
    ["360 µmol/L"],
    ["60 mg/L", "Saturation"],
    "Hyperuricémie",
    "On parle d’hyperuricémie au-delà de 360 µmol/L (60 mg/L), valeur proche du seuil de saturation de l’urate de sodium dans le plasma (environ 400 µmol/L) au-delà duquel les cristaux peuvent se former. La plupart des hyperuricémies restent asymptomatiques et ne sont pas traitées ; l’objectif d’uricémie sous traitement est inférieur à 360 µmol/L.",
    SFR, saisie=curseur("Seuil", 360, 200, 600, 10, "µmol/L")))
C(Carte("crist-inflammation", "198-03", "mecanismes", "Cristallisation et inflammation", "order", 3,
    "Classe les étapes de la crise microcristalline.",
    ["Sursaturation, cristallisation, phagocytose, inflammasome NLRP3, IL-1β, afflux de polynucléaires"],
    ["IL-1", "Colchicine"],
    "Physiopathologie",
    "Une sursaturation (urate au-delà du seuil de solubilité, favorisée par le froid, l’acidité, les traumatismes) entraîne la formation de cristaux ; leur libération dans la cavité articulaire est captée par les macrophages et les synoviocytes, qui activent l’inflammasome NLRP3 et libèrent de l’interleukine 1β ; celle-ci recrute massivement des polynucléaires neutrophiles, responsables de l’arthrite aiguë. D’où l’efficacité de la colchicine (inhibe les polynucléaires) et des anti-IL-1.",
    COFER, saisie=ordre("Sursaturation", "Formation de cristaux", "Phagocytose par les macrophages", "Activation de l’inflammasome et IL-1β", "Afflux de polynucléaires neutrophiles")))
C(Carte("crist-radio-poignet", "198-04", "imagerie", "Calcification du ligament triangulaire", "single", 2,
    "Liseré calcique sous la styloïde ulnaire sur la radiographie de poignet : diagnostic ?",
    ["Chondrocalcinose"],
    ["Ligament triangulaire", "Pyrophosphate"],
    "Poignet",
    "La calcification linéaire ou triangulaire du ligament triangulaire du carpe (fibrocartilage triangulaire, sous la styloïde ulnaire) est l’une des localisations les plus évocatrices de chondrocalcinose (dépôts de pyrophosphate de calcium). On recherche la chondrocalcinose sur les radiographies des poignets, des genoux et du bassin.",
    COFER, saisie=unique("+Chondrocalcinose", "Goutte", "Polyarthrite rhumatoïde", "Arthrose digitale")))
C(Carte("crist-radio-genou", "198-05", "imagerie", "Calcifications du genou", "multi", 2,
    "Signes radiographiques de chondrocalcinose au genou ?",
    ["Calcification des ménisques, liseré calcique du cartilage parallèle à l’os"],
    ["Double contour échographique", "Compartiment inhabituel"],
    "Genou",
    "Au genou, la chondrocalcinose donne des calcifications des ménisques (opacités triangulaires dans l’interligne fémorotibial) et un liseré calcique fin du cartilage hyalin, parallèle à la surface osseuse ; l’arthropathie associée touche volontiers le compartiment fémoropatellaire. À l’échographie, les dépôts sont dans l’épaisseur du cartilage, alors que les urates forment un double contour à sa surface.",
    COFER, saisie=multiple("+Calcification méniscale", "+Liseré du cartilage parallèle à l’os", "+Arthropathie fémoropatellaire", "Érosions en pince de homard", "Ostéolyse épiphysaire", "Ossification sous-périostée")))
C(Carte("crist-radio-bassin", "198-06", "imagerie", "Calcifications du bassin", "single", 3,
    "Calcification linéaire de la symphyse pubienne chez un sujet âgé : diagnostic ?",
    ["Chondrocalcinose"],
    ["Cartilage coxofémoral", "Sujet âgé"],
    "Bassin",
    "Sur la radiographie du bassin, la chondrocalcinose donne une calcification linéaire du fibrocartilage de la symphyse pubienne et un liseré calcique du cartilage des articulations coxofémorales. Ces calcifications sont fréquentes et souvent asymptomatiques après 80 ans.",
    COFER, saisie=unique("+Chondrocalcinose", "Spondylarthrite ankylosante", "Maladie de Paget", "Métastase osseuse")))
C(Carte("crist-goutte-prev", "198-07", "sante-publique", "Prévalence de la goutte", "single", 3,
    "Prévalence de la goutte chez l’adulte en France ?",
    ["Environ 1 %"],
    ["Homme", "En augmentation"],
    "Prévalence",
    "La goutte touche environ 0,9 à 1 % des adultes en France, nettement plus d’hommes que de femmes (avant la ménopause, les œstrogènes favorisent l’élimination de l’acide urique). Sa prévalence augmente avec l’âge, l’obésité, le syndrome métabolique et l’insuffisance rénale.",
    SFR, saisie=unique("+Environ 1 %", "Environ 10 %", "Moins de 0,01 %", "Environ 25 %")))
C(Carte("crist-acces", "198-08", "signes", "Accès aigu microcristallin", "multi", 1,
    "Caractéristiques d’un accès aigu de goutte ?",
    ["Début brutal souvent nocturne, maximum en moins de 24 h, inflammation intense, gros orteil"],
    ["Podagre", "Résolution spontanée"],
    "Accès aigu",
    "L’accès aigu microcristallin est une monoarthrite d’installation brutale, souvent nocturne, atteignant son maximum en moins de 24 heures, avec douleur intense (le contact du drap est insupportable), rougeur, chaleur, œdème et parfois fièvre ; il régresse spontanément en une à deux semaines et répond rapidement à la colchicine. Dans la goutte, la première métatarsophalangienne est touchée dans la majorité des premières crises (podagre), puis cheville, genou, médiotarse.",
    COFER, saisie=multiple("+Début brutal et nocturne", "Maximum après 10 jours", "+Rougeur et chaleur intenses", "+Atteinte de la première métatarsophalangienne", "Installation progressive sur 3 mois", "Raideur matinale isolée sans inflammation locale")))
C(Carte("crist-terrain", "198-09", "etiologies", "Terrain et facteurs déclenchants de la goutte", "sort", 2,
    "Range chaque élément : terrain favorisant ou facteur déclenchant d’une crise ?",
    ["Terrain : homme, syndrome métabolique, IRC ; déclenchants : excès alimentaire, alcool, diurétique, début d’hypouricémiant"],
    ["Bière", "Fructose"],
    "Terrain",
    "Terrain : homme de plus de 40 ans, femme après la ménopause, surpoids et syndrome métabolique, HTA, diabète, insuffisance rénale chronique, maladie cardiovasculaire, antécédents familiaux. Facteurs déclenchants d’une crise : excès alimentaire (viandes, abats, fruits de mer), alcool (surtout bière), boissons sucrées au fructose, introduction d’un diurétique (thiazidique, de l’anse) ou d’aspirine à faible dose, ciclosporine, traumatisme, chirurgie, déshydratation, début d’un traitement hypouricémiant.",
    SFR, saisie=tri("Terrain favorisant", "Facteur déclenchant", a=["Syndrome métabolique", "Insuffisance rénale chronique", "Homme de 55 ans"], b=["Repas de fruits de mer arrosé de bière", "Introduction d’un thiazidique", "Début de l’allopurinol"])))
C(Carte("crist-diag", "198-10", "prises-en-charge", "Diagnostic de goutte et avis spécialisé", "multi", 2,
    "Situations de goutte nécessitant un avis spécialisé ?",
    ["Diagnostic incertain, forme atypique, échec du traitement, goutte tophacée, IRC sévère, sujet jeune"],
    ["Cristaux d’urate", "Clinique typique"],
    "Diagnostic",
    "Le diagnostic de certitude repose sur la mise en évidence de cristaux d’urate de sodium (aiguilles fortement biréfringentes) dans le liquide articulaire ou un tophus. Devant une podagre typique chez un patient au terrain évocateur, le diagnostic clinique est admis. L’échographie (double contour) et le scanner double énergie aident. Avis spécialisé : diagnostic incertain, forme atypique ou polyarticulaire, goutte avant 30 ans ou chez une femme non ménopausée (cause enzymatique), échec du traitement hypouricémiant, goutte tophacée, insuffisance rénale sévère, lithiase urique.",
    SFR, saisie=multiple("+Goutte avant 30 ans", "+Échec d’un traitement hypouricémiant bien conduit", "Insuffisance rénale légère stable", "+Doute diagnostique", "Première podagre typique d’un homme de 55 ans", "Hyperuricémie asymptomatique isolée")))
C(Carte("crist-septique", "198-11", "prises-en-charge", "Exclure une arthrite septique", "truefalse", 1,
    "Exclure une arthrite septique devant une monoarthrite aiguë : vrai ou faux ?",
    ["Ponction articulaire avec culture ; des cristaux n’excluent pas une infection"],
    ["Hémocultures", "Urgence"],
    "Arthrite septique",
    "Toute monoarthrite aiguë doit faire éliminer une arthrite septique, urgence fonctionnelle et vitale : ponction articulaire avant toute antibiothérapie, avec examen direct, culture (flacons d’hémoculture) et recherche de cristaux ; hémocultures si fièvre. La présence de cristaux n’exclut pas une infection associée, et une fièvre ou un syndrome inflammatoire n’excluent pas une crise microcristalline. En cas de doute (terrain, porte d’entrée, liquide très riche en polynucléaires altérés), traiter comme une arthrite septique jusqu’au résultat de la culture.",
    COFER, saisie=vrai_faux("V La ponction se fait avant toute antibiothérapie | La ponction se fait après le début des antibiotiques", "V Des cristaux n’excluent pas une infection associée | Des cristaux excluent une infection associée", "F La fièvre exclut une crise de goutte | La fièvre n’exclut pas une crise de goutte", "F Une ponction est inutile si l’uricémie est élevée | Une ponction reste indiquée même si l’uricémie est élevée")))
C(Carte("crist-poly", "198-12", "maladies", "Formes poly ou oligoarticulaires", "match", 3,
    "Associe chaque forme oligo ou polyarticulaire à sa cause microcristalline.",
    ["Polyarthrite des poignets du sujet âgé : PPCa ; goutte ancienne non traitée : polyarthrite goutteuse"],
    ["Pseudo-polyarthrite rhumatoïde", "Fièvre"],
    "Formes multiples",
    "Les arthropathies microcristallines peuvent être oligo- ou polyarticulaires : goutte ancienne et mal traitée (atteintes multiples des pieds, chevilles, genoux, mains, tophus), rhumatisme à pyrophosphate de calcium du sujet âgé (pseudo-polyarthrite rhumatoïde touchant poignets et métacarpophalangiennes, ou polyarthrite aiguë fébrile pouvant mimer un sepsis ou une pseudo-polyarthrite rhizomélique), plus rarement crises apatitiques multiples. Un syndrome inflammatoire important et une fièvre sont possibles.",
    COFER, saisie=appariement(("Femme de 82 ans, polyarthrite des poignets, ménisques calcifiés", "Rhumatisme à pyrophosphate de calcium"), ("Homme de 60 ans, tophus et arthrites des pieds et mains", "Goutte polyarticulaire"), ("Fièvre et polyarthrite aiguë du sujet âgé avec liseré méniscal", "Chondrocalcinose aiguë polyarticulaire"))))
C(Carte("crist-liquide", "198-13", "biologie", "Liquide articulaire inflammatoire", "multi", 1,
    "Caractéristiques d’un liquide articulaire inflammatoire ?",
    ["Plus de 2 000 éléments/mm³, plus de 50 % de polynucléaires, trouble, peu visqueux"],
    ["Mécanique", "Septique"],
    "Liquide inflammatoire",
    "Un liquide articulaire inflammatoire est jaune trouble, peu visqueux, contient plus de 2 000 éléments/mm³ avec plus de 50 % de polynucléaires neutrophiles ; un liquide très riche (plus de 50 000/mm³, polynucléaires altérés) fait craindre une arthrite septique. On y recherche des cristaux au microscope en lumière polarisée et des germes (examen direct, culture). Un liquide mécanique contient moins de 2 000 éléments avec peu de polynucléaires.",
    COFER, saisie=multiple("+Plus de 2 000 éléments par mm³", "+Plus de 50 % de polynucléaires", "+Aspect trouble", "Forte viscosité", "Moins de 500 éléments par mm³", "Lymphocytes exclusifs")))
C(Carte("crist-tophus", "198-14", "signes", "Tophus goutteux", "single", 1,
    "Nodule sous-cutané blanc-jaunâtre de l’hélix chez un goutteux : diagnostic ?",
    ["Tophus"],
    ["Contenu crayeux", "Coude, doigts, tendon d’Achille"],
    "Dépôts d’urate",
    "Le tophus est un dépôt sous-cutané d’urate de sodium : nodule ferme, indolore, blanc-jaunâtre visible sous une peau fine, siégeant au pavillon de l’oreille (hélix), aux coudes (bursite olécranienne), aux doigts, aux pieds, au tendon d’Achille ; il peut s’ulcérer et laisser sourdre une substance crayeuse. Il témoigne d’une goutte ancienne et non contrôlée et constitue une indication au traitement hypouricémiant.",
    COFER, saisie=unique("+Tophus", "Nodule rhumatoïde", "Kyste sébacé", "Chondrodermatite nodulaire de l’hélix")))
C(Carte("crist-deux-examens", "198-15", "biologie", "Deux examens biologiques de la goutte", "multi", 1,
    "Deux examens biologiques indispensables au diagnostic de goutte ?",
    ["Recherche de cristaux d’urate dans le liquide articulaire, uricémie"],
    ["Contrôle à distance de la crise", "Microscope polarisé"],
    "Examens",
    "Les deux examens biologiques indispensables sont la recherche de cristaux d’urate de sodium dans le liquide articulaire (ou un tophus) au microscope en lumière polarisée, et l’uricémie (qui peut être normale pendant la crise : la recontrôler à distance, 2 à 4 semaines après). On complète par la créatininémie et le bilan du syndrome métabolique (glycémie, lipides).",
    SFR, saisie=multiple("+Recherche de cristaux dans le liquide articulaire", "+Uricémie", "Facteur rhumatoïde", "Anticorps antinucléaires", "Électrophorèse des protéines", "Ferritine")))
C(Carte("crist-surmortalite", "198-16", "complications", "Surmortalité de la goutte", "truefalse", 3,
    "Goutte et pronostic : vrai ou faux ?",
    ["Surmortalité cardiovasculaire et rénale si non traitée ; marqueur de risque cardiovasculaire"],
    ["Syndrome métabolique", "Prise en charge globale"],
    "Surmortalité",
    "La goutte est associée à une surmortalité, surtout cardiovasculaire (infarctus, insuffisance cardiaque, AVC) et rénale, en lien avec les comorbidités (syndrome métabolique, HTA, insuffisance rénale) et probablement l’inflammation et l’hyperuricémie elles-mêmes. Sa prise en charge inclut le dépistage et le traitement des facteurs de risque cardiovasculaire.",
    SFR, saisie=vrai_faux("V La goutte non traitée est associée à une surmortalité cardiovasculaire | La goutte non traitée n’est pas liée au risque cardiovasculaire", "V Elle impose de dépister les facteurs de risque cardiovasculaire | Les facteurs de risque cardiovasculaire n’ont pas à être recherchés", "F La goutte est une maladie purement articulaire sans conséquence générale | La goutte est associée à des comorbidités générales", "V L’insuffisance rénale est une comorbidité fréquente | L’insuffisance rénale est une comorbidité rare")))
C(Carte("crist-terrains-diff", "198-17", "maladies", "Terrains selon le microcristal", "match", 2,
    "Associe chaque microcristal à son terrain typique.",
    ["Urate : homme 40-60 ans, syndrome métabolique ; PPCa : sujet âgé ; apatite : femme 40-60 ans, épaule"],
    ["Âge", "Localisation"],
    "Terrains",
    "Goutte : homme d’âge moyen (40 à 60 ans) avec syndrome métabolique, femme après la ménopause sous diurétiques. Rhumatisme à pyrophosphate de calcium : sujet âgé (le plus souvent après 65 ans, fréquence croissante avec l’âge), genou et poignet ; avant 60 ans, chercher une cause métabolique. Hydroxyapatite : femme de 40 à 60 ans, tendinopathie calcifiante de l’épaule (coiffe des rotateurs), plus rarement hanche ou doigts.",
    COFER, saisie=appariement(("Urate de sodium", "Homme de 50 ans avec syndrome métabolique"), ("Pyrophosphate de calcium", "Sujet de plus de 65 ans"), ("Hydroxyapatite", "Femme de 45 ans, épaule"))))
C(Carte("crist-crise-goutte", "198-18", "medicaments", "Traitement de la crise de goutte", "truefalse", 1,
    "Traitement d’une crise de goutte : vrai ou faux ?",
    ["Colchicine précoce à faible dose, ou AINS, ou corticoïdes ; glaçage ; ne pas arrêter un hypouricémiant en cours"],
    ["1 mg puis 0,5 mg", "Diarrhée"],
    "Crise de goutte",
    "Crise de goutte : traitement le plus précoce possible par colchicine à faible dose (1 mg puis 0,5 mg une heure plus tard le premier jour, puis 0,5 mg 2 à 3 fois par jour), adaptée à la fonction rénale et aux interactions (macrolides, ciclosporine), arrêt si diarrhée ; ou AINS ; ou corticoïdes oraux ou en infiltration si contre-indication ; anti-IL-1 dans les formes réfractaires. Mesures associées : repos, glaçage. Un traitement hypouricémiant déjà en cours n’est pas interrompu ; il n’est pas débuté en pleine crise classiquement (certaines recommandations l’autorisent sous colchicine).",
    SFR, saisie=vrai_faux("V La colchicine est plus efficace si elle est donnée tôt | La colchicine est plus efficace si elle est donnée tard", "V La diarrhée est un signe de surdosage en colchicine | La diarrhée est un signe d’efficacité de la colchicine", "F Il faut arrêter l’allopurinol en cours pendant une crise | L’allopurinol en cours est poursuivi pendant une crise", "F La colchicine se donne à 4 mg le premier jour | La dose de colchicine du premier jour ne dépasse pas 1,5 mg")))
C(Carte("crist-hypouricemiant", "198-19", "medicaments", "Règles et traitement hypouricémiant", "multi", 2,
    "Principes du traitement hypouricémiant de la goutte ?",
    ["Allopurinol titré, objectif uricémie < 360 µmol/L, colchicine préventive 6 mois, règles hygiénodiététiques"],
    ["Treat to target", "Fébuxostat"],
    "Hypouricémiants",
    "Règles hygiénodiététiques : perte de poids, réduction de l’alcool (surtout bière) et des sodas sucrés, limitation des viandes, abats et fruits de mer, hydratation, arrêt d’un diurétique non indispensable. Traitement hypouricémiant indiqué dès le diagnostic de goutte (recommandations françaises 2020), en particulier si crises répétées, tophus, arthropathie, lithiase ou insuffisance rénale : allopurinol en première intention, débuté à faible dose (100 mg/j, moins si insuffisance rénale) et augmenté par paliers jusqu’à atteindre l’uricémie cible < 360 µmol/L (< 300 en cas de tophus) ; fébuxostat en seconde intention ; prophylaxie des crises par colchicine 0,5 à 1 mg/j pendant 6 mois.",
    SFR, saisie=multiple("+Allopurinol augmenté par paliers", "Uricémie cible supérieure à 500 µmol/L", "+Colchicine préventive pendant 6 mois", "+Réduction de la bière et des sodas", "Allopurinol à dose fixe sans contrôle de l’uricémie", "Arrêt dès normalisation de l’uricémie")))
C(Carte("crist-severe", "198-20", "complications", "Formes sévères de goutte", "multi", 2,
    "Formes sévères de goutte ?",
    ["Goutte tophacée, polyarticulaire, arthropathie destructrice, lithiase urique, néphropathie"],
    ["Tophus", "Rein"],
    "Formes sévères",
    "Formes sévères : goutte tophacée (tophus multiples, parfois ulcérés), goutte polyarticulaire chronique, arthropathie uratique destructrice (érosions en pince de homard, géodes), atteintes rénales (lithiase urique, néphropathie uratique chronique, insuffisance rénale aiguë du syndrome de lyse), goutte du transplanté sous ciclosporine. Elles relèvent d’un traitement hypouricémiant intensif et d’un suivi spécialisé.",
    COFER, saisie=multiple("+Goutte tophacée", "+Arthropathie destructrice", "Lithiase calcique", "+Goutte polyarticulaire chronique", "Podagre unique résolutive", "Hyperuricémie asymptomatique")))
C(Carte("crist-ppca-causes", "198-21", "etiologies", "Affections associées à la chondrocalcinose", "multi", 2,
    "Deux principales affections associées aux dépôts de PPCa à rechercher ?",
    ["Hyperparathyroïdie primaire, hémochromatose"],
    ["Avant 60 ans", "Calcémie, ferritine"],
    "Causes",
    "Le rhumatisme à pyrophosphate de calcium est le plus souvent lié à l’âge (et à l’arthrose). Les deux principales affections associées à rechercher, surtout avant 60 ans ou en cas de forme diffuse, sont l’hyperparathyroïdie primaire (calcémie, PTH) et l’hémochromatose (coefficient de saturation de la transferrine, ferritine). Plus rarement : hypomagnésémie (syndrome de Gitelman), hypophosphatasie, formes familiales.",
    COFER, saisie=multiple("+Hyperparathyroïdie primaire", "+Hémochromatose", "Hypothyroïdie", "Diabète de type 1", "Insuffisance surrénale", "Polyarthrite rhumatoïde")))
C(Carte("crist-ppca-ttt", "198-22", "medicaments", "Traitement d’un accès de chondrocalcinose", "multi", 2,
    "Traitements d’un accès aigu à pyrophosphate de calcium du genou ?",
    ["Ponction évacuatrice, infiltration de corticoïde, colchicine ou AINS prudents, glaçage, repos"],
    ["Sujet âgé", "Pas d’hypouricémiant"],
    "Traitement PPCa",
    "Accès aigu à pyrophosphate de calcium : repos, glaçage, ponction évacuatrice (qui soulage et permet le diagnostic) suivie d’une infiltration de corticoïde une fois l’infection écartée, colchicine à faible dose (prudence chez le sujet âgé et l’insuffisant rénal) ou AINS sur une courte durée, corticoïdes oraux de courte durée en cas de forme polyarticulaire. Il n’existe pas de traitement permettant de dissoudre les dépôts ; les hypouricémiants n’ont aucune place. Traiter la cause associée (hyperparathyroïdie, hémochromatose).",
    EULAR, saisie=multiple("+Ponction évacuatrice", "+Infiltration de corticoïde après exclusion d’une infection", "Allopurinol d’emblée", "+Glaçage", "Allopurinol", "Fébuxostat")))
C(Carte("crist-apatite-ttt", "198-23", "medicaments", "Traitement d’un accès à hydroxyapatite", "multi", 3,
    "Traitements d’une épaule aiguë hyperalgique calcifiante ?",
    ["AINS, glaçage, repos, infiltration de corticoïde ; ponction-lavage si calcification persistante"],
    ["Bursite", "Résorption"],
    "Traitement apatite",
    "Crise aiguë à hydroxyapatite (souvent épaule aiguë hyperalgique par migration d’une calcification dans la bourse sous-acromiale) : repos et immobilisation antalgique courte, glaçage, AINS, antalgiques, infiltration de corticoïde dans la bourse ; la colchicine peut être utile. La crise s’accompagne souvent de la résorption spontanée de la calcification. Pour une tendinopathie calcifiante chronique et symptomatique : ponction-lavage (trituration) radioguidée, ondes de choc, voire chirurgie.",
    COFER, saisie=multiple("+AINS", "+Glaçage", "+Infiltration de corticoïde", "Infiltration d’allopurinol", "Allopurinol", "Antibiothérapie")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "crist-diag": "goutte-podagre",
    "crist-trois": "edn-198-urate",
    "crist-uricemie": "edn-198-seuil",
    "crist-inflammation": "edn-198-il1",
    "crist-goutte-prev": "edn-198-prevalence",
    "crist-acces": "edn-198-debut",
    "crist-terrain": "edn-198-diuretiques",
    "crist-septique": "edn-198-culture",
    "crist-poly": "edn-198-polyarticulaire",
    "crist-liquide": "edn-198-neutrophiles",
    "crist-deux-examens": "edn-198-microscopie",
    "crist-surmortalite": "edn-198-mortalite",
    "crist-terrains-diff": "edn-198-age",
    "crist-crise-goutte": "edn-198-colchicine",
    "crist-hypouricemiant": "edn-198-allopurinol",
    "crist-severe": "edn-198-tophacee",
    "crist-ppca-causes": "edn-198-hemochromatose",
    "crist-ppca-ttt": "edn-198-infiltration",
    "crist-apatite-ttt": "edn-198-apatite"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("crist-w-sept", "198-11", "biologie", "Exclusion de l’arthrite septique", "single", 6,
    "Monoarthrite aiguë avec cristaux d’urate : arthrite septique exclue ?",
    ["Non, culture nécessaire"],
    ["Association possible", "Gram", "Bactériologie"],
    "Prudence",
    "La présence de cristaux n’exclut pas une infection (association possible) : analyse bactériologique (Gram, culture) systématique du liquide articulaire devant une monoarthrite aiguë.",
    COFER, saisie=unique("+Non, culture nécessaire", "Oui, avec certitude", "Oui si la fièvre est absente", "Non, sauf si le genou est atteint")))
C(Carte("crist-w-crise", "198-18", "medicaments", "Crise aiguë de goutte", "single", 6,
    "Crise de goutte : posologie de colchicine recommandée le premier jour ?",
    ["1 mg puis 0,5 mg une heure après"],
    ["Faible dose", "Précoce", "Diarrhée"],
    "Posologie",
    "Crise de goutte : colchicine faible dose (1 mg puis 0,5 mg 1 h après, puis 0,5 mg × 2-3/j), AINS ou corticoïdes ; glace, repos ; ne pas arrêter un hypo-uricémiant en cours.",
    SFR, saisie=unique("+1 mg puis 0,5 mg une heure après", "4 mg en une prise", "0,5 mg par semaine", "1 mg par heure jusqu’à l’apparition d’une diarrhée")))
C(Carte("crist-w-hypou", "198-19", "medicaments", "Traitement hypo-uricémiant", "single", 6,
    "Goutte sous allopurinol : cible d’uricémie ?",
    ["< 360 µmol/L"],
    ["60 mg/L", "Dissolution", "Titration"],
    "Objectif",
    "Hypo-uricémiant (allopurinol en première intention, titré ; fébuxostat en 2e) : uricémie < 360 µmol/L (< 300 si tophus), prophylaxie par colchicine les 6 premiers mois ; régime, perte de poids, alcool limité.",
    SFR, saisie=unique("+< 360 µmol/L", "< 600 µmol/L", "< 100 µmol/L", "< 500 µmol/L")))
C(Carte("crist-w-ppca", "198-22", "prises-en-charge", "Accès aigu à pyrophosphate de calcium", "single", 6,
    "Accès aigu de chondrocalcinose du genou : traitement local ?",
    ["Ponction évacuatrice et infiltration"],
    ["Corticoïde intra-articulaire", "Glace", "Repos"],
    "Geste local",
    "Accès aigu à PPCa : ponction évacuatrice (diagnostique et antalgique), infiltration de corticoïde après exclusion d’une infection, glace, repos ; colchicine, AINS ou corticoïdes oraux.",
    EULAR, saisie=unique("+Ponction évacuatrice et infiltration", "Arthroscopie de lavage", "Synovectomie", "Allopurinol au long cours à dose progressive")))
C(Carte("crist-w-acces", "198-08", "signes", "Accès aigu microcristallin", "single", 6,
    "Accès aigu microcristallin : mode d’installation ?",
    ["Brutal, maximal en quelques heures"],
    ["Nocturne", "Inflammation", "Intensité"],
    "Chronologie",
    "Accès microcristallin : début brutal, souvent nocturne, douleur maximale en quelques heures, signes inflammatoires locaux intenses, fébricule possible, résolution spontanée en 1 à 2 semaines.",
    COFER, saisie=unique("+Brutal, maximal en quelques heures", "Progressif sur des mois", "Insidieux sans inflammation", "Douleur permanente depuis l’enfance")))
C(Carte("crist-w-avis", "198-10", "signes", "Diagnostic de la goutte", "single", 6,
    "Goutte : situation nécessitant un avis spécialisé ?",
    ["Goutte tophacée"],
    ["Tophus", "Sévère", "Échec"],
    "Forme sévère",
    "Avis spécialisé : goutte tophacée, polyarticulaire, récidivante malgré le traitement, insuffisance rénale sévère, intolérance ou échec des hypo-uricémiants, doute diagnostique, sujet jeune (cause génétique).",
    SFR, saisie=unique("+Goutte tophacée", "Première crise typique", "Hyperuricémie isolée", "Crise résolutive sous colchicine")))
C(Carte("crist-w-bio", "198-15", "biologie", "Examens biologiques de la goutte", "single", 6,
    "Goutte : examen biologique de certitude du diagnostic ?",
    ["Cristaux d’urate dans le liquide"],
    ["Ponction", "Microscope polarisé", "Aiguilles"],
    "Preuve",
    "Goutte : deux examens indispensables : recherche de cristaux d’urate de sodium dans le liquide articulaire (preuve) et uricémie (à distance de la crise, peut être normale pendant l’accès).",
    SFR, saisie=unique("+Cristaux d’urate dans le liquide", "CRP", "Facteur rhumatoïde", "Calcémie et phosphorémie couplées")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("crist-g-ppc1", "198-22", "medicaments", "Chondrocalcinose : colchicine", "single", 5,
    "Accès de chondrocalcinose polyarticulaire, sujet âgé : traitement général possible ?",
    ["Colchicine à faible dose"],
    ["Anti-inflammatoire", "Terrain"],
    "Traitement systémique",
    "Accès aigu à pyrophosphate : repos, glaçage, ponction évacuatrice ± infiltration cortisonée si mono-articulaire ; colchicine à faible dose, AINS courts si tolérés ou corticoïdes oraux courts si polyarticulaire ; aucun traitement ne dissout les dépôts.",
    EULAR, saisie=unique("+Colchicine à faible dose", "Allopurinol en traitement d’attaque", "Antibiothérapie probabiliste IV", "Méthotrexate hebdomadaire oral")))
C(Carte("crist-g-acc1", "198-08", "signes", "Accès microcristallin : évolution", "single", 5,
    "Accès goutteux non traité : évolution habituelle ?",
    ["Résolution spontanée en 1-2 semaines"],
    ["Durée", "Crise"],
    "Évolution",
    "Accès microcristallin : début brutal souvent nocturne, maximum en moins de 24 h, inflammation intense (peau rouge, luisante), fébricule possible, résolution spontanée en 1 à 2 semaines, récidives fréquentes.",
    COFER, saisie=unique("+Résolution spontanée en 1-2 semaines", "Destruction articulaire en 48 h", "Passage à la chronicité en 3 jours", "Ankylose définitive de l’articulation")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("crist-f-hyp1", "198-19", "medicaments", "Goutte : prophylaxie des crises", "single", 5,
    "Début d’allopurinol : prévention des crises pendant les premiers mois ?",
    ["Colchicine 0,5 à 1 mg/j pendant 6 mois"],
    ["Mobilisation", "Initiation"],
    "Prophylaxie",
    "Traitement hypouricémiant : allopurinol titré jusqu’à uricémie < 360 µmol/L (< 300 si tophus), prophylaxie des crises par colchicine 0,5 à 1 mg/j pendant 6 mois, arrêt d’un diurétique non indispensable, réduction de l’alcool, des sodas et des viandes.",
    COFER, saisie=unique("+Colchicine 0,5 à 1 mg/j pendant 6 mois", "Prednisone 30 mg/j", "Ibuprofène continu 1 an", "Allopurinol à dose pleine d’emblée")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("crist-e-cert1", "198-10", "biologie", "Goutte : certitude", "single", 3,
    "Goutte : examen de certitude ?",
    ["Cristaux d’urate dans le liquide"],
    ["Ponction", "Microscope", "Polarisée"],
    "Certitude",
    "Le diagnostic de certitude repose sur la mise en évidence de cristaux d’urate de sodium dans le liquide articulaire ; devant une podagre typique chez un patient au terrain évocateur, le diagnostic peut être clinique ; échographie (double contour) et scanner double énergie aident.",
    EULAR, saisie=unique("+Cristaux d’urate dans le liquide", "Uricémie élevée", "Radiographie du pied", "CRP élevée")))
C(Carte("crist-e-dc1", "198-10", "imagerie", "Goutte : échographie", "single", 5,
    "Goutte : signe échographique évocateur ?",
    ["Double contour"],
    ["Cartilage", "Dépôts", "Urate"],
    "Signe",
    "Échographie : signe du double contour (dépôts d’urate à la surface du cartilage) ; scanner double énergie : dépôts d’urate colorés.",
    EULAR, saisie=unique("+Double contour", "Calcification intrameniscale", "Érosion en carte", "Pincement global")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("crist-b-sep1", "198-11", "biologie", "Exclure une arthrite septique", "single", 4,
    "Monoarthrite aiguë fébrile : examen pour éliminer un sepsis articulaire ?",
    ["Ponction avec culture"],
    ["Examen direct", "Flacons"],
    "Examen",
    "Toute monoarthrite aiguë doit faire éliminer une arthrite septique, urgence fonctionnelle : ponction avec examen direct, culture (dont ensemencement en flacons d’hémoculture), recherche de cristaux. Fièvre et syndrome inflammatoire n’excluent pas une crise microcristalline ; un liquide très riche en polynucléaires altérés oriente vers le sepsis ; cristaux et infection peuvent coexister.",
    COFER, saisie=unique("+Ponction avec culture", "Radiographie standard", "Dosage de l’uricémie", "Scintigraphie")))
C(Carte("crist-b-sep2", "198-11", "biologie", "Fièvre et goutte", "truefalse", 5,
    "Monoarthrite aiguë : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Coexistence", "Urgence"],
    "Pièges",
    "Fièvre et syndrome inflammatoire n’excluent pas une crise microcristalline ; la présence de cristaux n’élimine pas une infection associée ; le liquide septique est très riche en polynucléaires altérés.",
    COFER, saisie=vrai_faux("V La fièvre n’exclut pas une crise de goutte | La fièvre écarte une crise de goutte", "V Des cristaux n’éliminent pas une infection associée | Des cristaux éliminent une infection associée", "V Le liquide septique contient des polynucléaires altérés | Le liquide septique est pauvre en cellules", "V L’arthrite septique est une urgence fonctionnelle | L’arthrite septique peut attendre une semaine")))
C(Carte("crist-b-gou1", "198-15", "biologie", "Uricémie en crise", "single", 4,
    "Crise de goutte, uricémie normale : conduite ?",
    ["Recontrôler à distance"],
    ["Baisse en crise", "Semaines"],
    "Conduite",
    "Deux examens indispensables : recherche de cristaux d’urate au microscope en lumière polarisée dans le liquide articulaire, et uricémie, qui peut être normale pendant la crise (la recontrôler 2 à 4 semaines après). S’y ajoute le bilan du syndrome métabolique et de la fonction rénale.",
    SFR, saisie=unique("+Recontrôler à distance", "Exclure la goutte", "Débuter l’allopurinol", "Doser l’uricurie")))
C(Carte("crist-b-gou2", "198-15", "biologie", "Cristaux d’urate", "single", 4,
    "Cristaux d’urate : examen du liquide articulaire ?",
    ["Lumière polarisée"],
    ["Biréfringence", "Aiguilles"],
    "Technique",
    "Les cristaux d’urate de sodium, en aiguilles fortement biréfringentes, se voient au microscope en lumière polarisée.",
    SFR, saisie=unique("+Lumière polarisée", "Coloration de Gram", "Culture", "Cytométrie de flux")))
C(Carte("crist-b-def1", "198-01", "maladies", "Trois microcristaux", "multiple", 4,
    "Microcristaux de la pathologie articulaire ?",
    ["Urate de sodium", "Pyrophosphate de calcium", "Phosphates de calcium basiques"],
    ["Apatite", "Chondrocalcinose"],
    "Cristaux",
    "Trois microcristaux : urate de sodium (goutte), pyrophosphate de calcium (chondrocalcinose), phosphates de calcium basiques (apatite : périarthrites aiguës calcifiantes, arthropathies destructrices).",
    COFER, saisie=multiple("+Urate de sodium", "+Pyrophosphate de calcium", "+Phosphates de calcium basiques", "Oxalate de magnésium", "Cholestérol")))
C(Carte("crist-b-def2", "198-01", "maladies", "Apatite", "single", 5,
    "Périarthrite aiguë calcifiante de l’épaule : cristal ?",
    ["Phosphates de calcium basiques"],
    ["Hydroxyapatite", "Tendon"],
    "Cristal",
    "Les phosphates de calcium basiques (hydroxyapatite) donnent les périarthrites aiguës (épaule) et des arthropathies destructrices.",
    COFER, saisie=unique("+Phosphates de calcium basiques", "Urate de sodium", "Pyrophosphate de calcium", "Oxalate")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("crist-n-ac2", "198-02", "seuils", "Uricémie cible", "single", 5,
    "Goutte avec tophus : uricémie cible ?",
    ["< 300 µmol/L"],
    ["Hypo-uricémiant", "Dissolution"],
    "Cible",
    "Objectif d’uricémie sous traitement hypo-uricémiant : < 360 µmol/L, et < 300 µmol/L en cas de goutte sévère ou tophacée.",
    EULAR, saisie=unique("+< 300 µmol/L", "< 600 µmol/L", "< 450 µmol/L", "< 500 µmol/L")))
C(Carte("crist-n-ac3", "198-02", "maladies", "Hyperuricémie asymptomatique", "truefalse", 5,
    "Hyperuricémie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cristaux", "Saturation"],
    "Notions",
    "La plupart des hyperuricémies restent asymptomatiques ; on ne traite pas une hyperuricémie asymptomatique par hypo-uricémiant ; le seuil est proche de la saturation de l’urate de sodium.",
    EULAR, saisie=vrai_faux("V La plupart des hyperuricémies restent asymptomatiques | La plupart des hyperuricémies donnent une goutte", "V Le seuil est proche de la saturation de l’urate de sodium | Le seuil est éloigné de la saturation de l’urate de sodium", "F Une hyperuricémie asymptomatique justifie l’allopurinol | Une hyperuricémie asymptomatique ne justifie pas l’allopurinol")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("crist-m-tof1", "198-14", "signes", "Tophus", "multiple", 5,
    "Tophus goutteux : caractéristiques ?",
    ["Blanc-jaunâtre", "Pavillon de l’oreille", "Substance crayeuse", "Goutte ancienne"],
    ["Urate", "Sous-cutané"],
    "Aspect",
    "Le tophus est un dépôt sous-cutané d’urate de sodium, blanc-jaunâtre visible sous une peau fine, siégeant au pavillon de l’oreille, aux coudes, aux doigts, pouvant s’ulcérer et laisser sourdre une substance crayeuse ; il témoigne d’une goutte ancienne et constitue une indication au traitement hypouricémiant.",
    COFER, saisie=multiple("+Blanc-jaunâtre", "+Pavillon de l’oreille", "+Substance crayeuse", "+Goutte ancienne", "Rouge violacé", "Pulsatile")))
C(Carte("crist-m-tof2", "198-14", "prises-en-charge", "Tophus et traitement", "single", 5,
    "Goutte avec tophus : traitement de fond ?",
    ["Hypo-uricémiant"],
    ["Allopurinol", "Cible"],
    "Indication",
    "La présence d’un tophus est une indication au traitement hypo-uricémiant (allopurinol), avec une cible d’uricémie < 300 µmol/L.",
    EULAR, saisie=unique("+Hypo-uricémiant", "Colchicine en monothérapie", "Ablation chirurgicale", "Surveillance")))
C(Carte("crist-m-cri1", "198-18", "medicaments", "Crise de goutte", "multiple", 5,
    "Crise de goutte : traitements ?",
    ["Colchicine à faible dose", "AINS", "Corticoïdes", "Anti-IL-1 si réfractaire"],
    ["Fonction rénale", "Glace"],
    "Traitement",
    "Crise de goutte : colchicine à faible dose adaptée à la fonction rénale, AINS, corticoïdes oraux ou en infiltration si contre-indication, anti-IL-1 dans les formes réfractaires ; mesures associées : repos, glace. L’hypo-uricémiant n’est pas débuté en pleine crise classiquement (certaines recommandations l’autorisent sous colchicine), mais n’est pas arrêté s’il était déjà pris.",
    EULAR, saisie=multiple("+Colchicine à faible dose", "+AINS", "+Corticoïdes", "+Anti-IL-1 si réfractaire", "Aspirine", "Arrêt de l’allopurinol en cours")))
C(Carte("crist-m-cri2", "198-18", "medicaments", "Allopurinol pendant la crise", "single", 5,
    "Patient sous allopurinol, crise de goutte : allopurinol ?",
    ["Poursuivre"],
    ["Fluctuation", "Uricémie"],
    "Conduite",
    "Un traitement hypo-uricémiant déjà en place n’est pas arrêté pendant une crise.",
    EULAR, saisie=unique("+Poursuivre", "Arrêter", "Doubler la dose", "Remplacer par la colchicine")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("crist-t-apa1", "198-23", "prises-en-charge", "Crise d’hydroxyapatite", "truefalse", 4,
    "Crise aiguë à hydroxyapatite : vrai ou faux ?",
    ["Évaluer"],
    ["Résorption", "Calcification"],
    "Traitement",
    "Crise aiguë à hydroxyapatite : AINS, glace, immobilisation antalgique courte, infiltration de corticoïdes possible ; la colchicine peut être utile. La crise s’accompagne souvent de la résorption spontanée de la calcification. Pour une tendinopathie calcifiante chronique : ondes de choc, ponction-lavage (trituration) ou chirurgie.",
    COFER, saisie=vrai_faux("V Résorption spontanée fréquente | Calcification persistante habituelle", "V AINS en première intention | Antibiotiques en première intention", "V Immobilisation courte | Immobilisation plâtrée prolongée")))
C(Carte("crist-t-apa2", "198-23", "prises-en-charge", "Tendinopathie calcifiante chronique", "multiple", 4,
    "Tendinopathie calcifiante chronique de l’épaule : options ?",
    ["Ondes de choc", "Ponction-lavage", "Chirurgie"],
    ["Coiffe", "Résistante"],
    "Traitement",
    "Tendinopathie calcifiante chronique : ondes de choc, ponction-lavage (trituration) sous guidage, chirurgie en dernier recours.",
    COFER, saisie=multiple("+Ondes de choc", "+Ponction-lavage", "+Chirurgie", "Allopurinol", "Antibiothérapie")))
C(Carte("crist-t-poly1", "198-12", "maladies", "Formes polyarticulaires microcristallines", "truefalse", 5,
    "Arthropathies microcristallines : vrai ou faux ?",
    ["Évaluer"],
    ["Sepsis", "Rhizomélique"],
    "Formes cliniques",
    "Les arthropathies microcristallines peuvent être oligo- ou polyarticulaires : goutte avec atteintes multiples des pieds ou polyarthrite aiguë fébrile pouvant mimer un sepsis ; chondrocalcinose mimant une polyarthrite rhumatoïde ou une pseudo-polyarthrite rhizomélique ; plus rarement crises apatitiques multiples. Un syndrome inflammatoire important est possible.",
    COFER, saisie=vrai_faux("V Goutte polyarticulaire fébrile possible | Goutte monoarticulaire par définition", "V Chondrocalcinose mimant une PPR | Chondrocalcinose sans atteinte rhizomélique", "V Syndrome inflammatoire important possible | CRP normale habituelle")))
C(Carte("crist-t-liq1", "198-13", "biologie", "Liquide articulaire inflammatoire", "truefalse", 4,
    "Liquide articulaire : vrai ou faux ?",
    ["Évaluer"],
    ["Polynucléaires", "Polarisée"],
    "Analyse",
    "Liquide inflammatoire : > 2 000 éléments/mm³, polynucléaires majoritaires ; on y recherche des cristaux au microscope en lumière polarisée ; un liquide très riche (> 50 000) fait craindre une arthrite septique : examen direct et culture.",
    COFER, saisie=vrai_faux("V Inflammatoire : > 2 000 éléments/mm³ | Inflammatoire : < 200 éléments/mm³", "V Cristaux en lumière polarisée | Cristaux en lumière ultraviolette", "V Très riche : craindre un sepsis | Très riche : rassurant")))
C(Carte("crist-t-ter1", "198-17", "etiologies", "Terrain des arthropathies microcristallines", "match", 4,
    "Arthropathie microcristalline : terrain ?",
    ["Appariement"],
    ["Âge", "Ménopause"],
    "Terrain",
    "Goutte : homme d’âge moyen, ou femme après la ménopause sous diurétiques. PPCa (chondrocalcinose) : fréquence croissante avec l’âge ; chez le sujet jeune, chercher une cause métabolique (hémochromatose, hyperparathyroïdie, hypomagnésémie). Apatite : femme 30-60 ans, tendinopathie calcifiante de l’épaule (coiffe des rotateurs), plus rarement hanche.",
    COFER, saisie=appariement(("Homme d’âge moyen", "Goutte"), ("Sujet très âgé", "Pyrophosphate de calcium"), ("Femme de 40 ans, épaule", "Hydroxyapatite"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("crist-o-ppc1", "198-21", "etiologies", "Chondrocalcinose : causes à rechercher", "multiple", 4,
    "Chondrocalcinose avant 60 ans : affections à rechercher ?",
    ["Hémochromatose", "Hyperparathyroïdie primaire", "Hypomagnésémie"],
    ["Ferritine", "Calcémie"],
    "Bilan",
    "Le rhumatisme à pyrophosphate de calcium est le plus souvent lié à l’âge et à l’arthrose ; surtout avant 60 ans, rechercher les deux principales affections associées : hémochromatose (coefficient de saturation de la transferrine, ferritine) et hyperparathyroïdie primaire (calcémie, PTH) ; aussi hypomagnésémie (syndrome de Gitelman), hypophosphatasie.",
    COFER, saisie=multiple("+Hémochromatose", "+Hyperparathyroïdie primaire", "+Hypomagnésémie", "Hypothyroïdie", "Ostéoporose")))
C(Carte("crist-o-ppc2", "198-21", "biologie", "Bilan de chondrocalcinose", "multiple", 3,
    "Chondrocalcinose : bilan biologique ?",
    ["Calcémie", "Saturation de la transferrine", "Magnésémie", "Phosphatases alcalines"],
    ["PPCa", "Secondaire"],
    "Biologie",
    "Bilan : calcémie (et PTH), coefficient de saturation de la transferrine et ferritine, magnésémie, phosphatémie, phosphatases alcalines (hypophosphatasie) ; surtout avant 60 ans.",
    SFR, saisie=multiple("+Calcémie", "+Saturation de la transferrine", "+Magnésémie", "+Phosphatases alcalines", "Facteur rhumatoïde", "Uricémie de principe")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("crist-i-cca2", "198-05", "imagerie", "Échographie : PPCD ou urate", "match", 5,
    "Aspect échographique et cristal : appariez.",
    ["Appariement"],
    ["Cartilage", "Échographie"],
    "Cristaux",
    "Urate de sodium : double contour hyperéchogène à la surface du cartilage, tophus. Pyrophosphate de calcium : dépôts hyperéchogènes dans l’épaisseur du cartilage hyalin et dans le fibrocartilage méniscal.",
    EULAR, saisie=appariement(("Double contour", "Urate de sodium"), ("Dépôt intracartilagineux", "Pyrophosphate de calcium"), ("Tophus", "Goutte"))))

# --- couverture 2026-12 (vague 20) ---
C(Carte("crist-l-ccr1", "198-04", "imagerie", "Chondrocalcinose du poignet", "truefalse", 3,
    "Radiographie du poignet et chondrocalcinose : vrai ou faux ?",
    ["Évaluer"],
    ["Pyrophosphate", "Carpe"],
    "Signe",
    "La calcification linéaire du ligament triangulaire du carpe (fibrocartilage triangulaire, sous la styloïde ulnaire) est l’une des localisations les plus évocatrices de chondrocalcinose (dépôts de pyrophosphate de calcium), avec les ménisques du genou et la symphyse pubienne.",
    SFR, saisie=vrai_faux("V Calcification sous la styloïde ulnaire | Calcification sous la styloïde radiale", "V Dépôts de pyrophosphate de calcium | Dépôts d’urate de sodium", "V Localisation très évocatrice | Localisation exceptionnelle")))
C(Carte("crist-l-ccr2", "198-06", "imagerie", "Chondrocalcinose du bassin", "multiple", 3,
    "Radiographie du bassin : signes de chondrocalcinose ?",
    ["Calcification de la symphyse pubienne", "Liseré calcique coxofémoral", "Fréquents après 80 ans"],
    ["Pyrophosphate", "Âge"],
    "Signes",
    "Sur la radiographie du bassin : calcification de la symphyse pubienne et liseré calcique du cartilage des articulations coxofémorales. Ces calcifications sont fréquentes, souvent asymptomatiques après 80 ans.",
    SFR, saisie=multiple("+Calcification de la symphyse pubienne", "+Liseré calcique coxofémoral", "+Fréquents après 80 ans", "Érosions en pince de homard", "Syndesmophytes")))
C(Carte("crist-l-gou1", "198-20", "complications", "Formes sévères de goutte", "multiple", 3,
    "Goutte sévère : situations particulières ?",
    ["Tophus multiples", "Goutte du transplanté sous ciclosporine", "Atteinte rénale"],
    ["Urate", "Gravité"],
    "Formes",
    "Formes sévères : tophus multiples, arthropathie destructrice (érosions en pince de homard), atteintes rénales (lithiase urique, néphropathie), insuffisance rénale aiguë du syndrome de lyse, goutte du transplanté sous ciclosporine. Elles relèvent d’un traitement hypouricémiant intensif (cible < 300 µmol/L).",
    EULAR, saisie=multiple("+Tophus multiples", "+Goutte du transplanté sous ciclosporine", "+Atteinte rénale", "Premier accès du gros orteil", "Uricémie normale en crise")))
C(Carte("crist-l-gou2", "198-20", "imagerie", "Érosions goutteuses", "unique", 3,
    "Goutte chronique : aspect radiographique des érosions ?",
    ["En pince de homard"],
    ["Urate", "Os"],
    "Aspect",
    "Arthropathie goutteuse : érosions à l’emporte-pièce, bords surplombants en pince de homard, tophus des parties molles, interligne longtemps conservé.",
    SFR, saisie=unique("+En pince de homard", "En ailes de mouette", "En crayon dans un pot", "En bambou")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("crist-a-epi1", "198-07", "sante-publique", "Goutte : épidémiologie", "truefalse", 3,
    "Goutte : vrai ou faux ?",
    ["Évaluer"],
    ["Prévalence", "Ménopause"],
    "Épidémiologie",
    "La goutte touche environ 1 % de la population en France, nettement plus d’hommes que de femmes ; elle est rare chez la femme avant la ménopause car les œstrogènes favorisent l’élimination de l’acide urique. Sa prévalence augmente avec l’âge, le syndrome métabolique et l’insuffisance rénale.",
    COFER, saisie=vrai_faux("V Rare chez la femme avant la ménopause | Fréquente chez la femme avant la ménopause", "V Œstrogènes uricosuriques | Œstrogènes réduisant l’élimination urique", "V Prévalence croissante avec l’âge | Prévalence décroissante avec l’âge")))
C(Carte("crist-a-epi3", "198-07", "etiologies", "Comorbidités de la goutte", "multiple", 3,
    "Goutte : comorbidités associées augmentant sa prévalence ?",
    ["Syndrome métabolique", "Insuffisance rénale", "Âge avancé"],
    ["Uricémie", "Terrain"],
    "Terrain",
    "La prévalence augmente avec l’âge, le syndrome métabolique et l’insuffisance rénale chronique.",
    COFER, saisie=multiple("+Syndrome métabolique", "+Insuffisance rénale", "+Âge avancé", "Hypothyroïdie isolée", "Asthme")))
C(Carte("crist-a-mor1", "198-16", "complications", "Goutte et surmortalité", "truefalse", 3,
    "Goutte et risque cardiovasculaire : vrai ou faux ?",
    ["Évaluer"],
    ["Cœur", "Dépistage"],
    "Pronostic",
    "La goutte non traitée est associée à une surmortalité cardiovasculaire (infarctus), liée au syndrome métabolique associé, à l’hyperuricémie elle-même et probablement à l’inflammation. Sa prise en charge inclut le dépistage et le traitement des facteurs de risque cardiovasculaire.",
    EULAR, saisie=vrai_faux("V Surmortalité cardiovasculaire | Mortalité cardiovasculaire réduite", "V Dépister les facteurs de risque | Facteurs de risque sans intérêt", "V Inflammation probablement impliquée | Inflammation sans rôle")))
C(Carte("crist-a-phy1", "198-03", "mecanismes", "Crise de goutte : mécanisme", "order", 3,
    "Crise de goutte : séquence ?",
    ["Urate au-delà du seuil de solubilité", "Cristallisation", "Phagocytose par les macrophages", "Libération d’interleukine 1β"],
    ["Inflammasome", "Colchicine"],
    "Physiopathologie",
    "L’urate au-delà du seuil de solubilité (favorisée par le froid) cristallise ; la libération des cristaux dans la cavité articulaire est captée par les macrophages qui, via l’inflammasome NLRP3, libèrent de l’interleukine 1β, responsable de l’arthrite aiguë avec afflux de polynucléaires. D’où l’efficacité de la colchicine.",
    COFER, saisie=ordre("Urate au-delà du seuil de solubilité", "Cristallisation", "Phagocytose par les macrophages", "Libération d’interleukine 1β")))
C(Carte("crist-a-phy2", "198-03", "mecanismes", "Cytokine de la goutte", "unique", 3,
    "Crise de goutte : cytokine clé ?",
    ["Interleukine 1β"],
    ["Inflammasome", "Macrophages"],
    "Physiopathologie",
    "Les macrophages ayant phagocyté les cristaux d’urate libèrent de l’interleukine 1β via l’inflammasome NLRP3 ; les anti-IL1 sont une option en cas de contre-indication aux traitements usuels.",
    COFER, saisie=unique("+Interleukine 1β", "Interféron gamma", "Interleukine 5", "TNF bêta")))
C(Carte("crist-a-dec1", "198-09", "etiologies", "Déclencheurs de crise de goutte", "multiple", 3,
    "Crise de goutte : facteurs déclenchants ?",
    ["Boissons sucrées au fructose", "Diurétiques", "Aspirine à faible dose"],
    ["Uricémie", "Excès"],
    "Déclencheurs",
    "Déclencheurs : excès alimentaire (viandes, fruits de mer), alcool (bière), boissons sucrées au fructose, diurétiques ou aspirine à faible dose, traumatisme, chirurgie, début d’un hypo-uricémiant. Terrain : homme d’âge mûr, femme après la ménopause, surpoids, antécédents familiaux, maladie cardiovasculaire.",
    COFER, saisie=multiple("+Boissons sucrées au fructose", "+Diurétiques", "+Aspirine à faible dose", "Eau plate", "Café en quantité modérée")))
C(Carte("crist-a-dec2", "198-09", "etiologies", "Terrain de la goutte", "match", 3,
    "Élément et catégorie : appariez.",
    ["Appariement"],
    ["Goutte", "Crise"],
    "Contexte",
    "Terrain : femme après la ménopause, surpoids, antécédents familiaux. Comorbidité : maladie cardiovasculaire, insuffisance rénale. Déclencheur : boissons sucrées au fructose, diurétique, traumatisme.",
    COFER, saisie=appariement(("Femme ménopausée", "Terrain"), ("Maladie cardiovasculaire", "Comorbidité"), ("Soda au fructose", "Déclencheur"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("crist-q2-ppc1", "198-22", "prises-en-charge", "Accès aigu à pyrophosphate de calcium", "truefalse", 3,
    "Accès aigu à pyrophosphate de calcium : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cristaux", "Genou"],
    "Traitement",
    "Repos, glaçage, ponction évacuatrice ± infiltration de corticoïdes ; colchicine à faible dose ou AINS sur une courte durée ; corticoïdes oraux de courte durée en cas de forme polyarticulaire. Il n’existe pas de traitement permettant de dissoudre les dépôts. Traiter la cause associée (hyperparathyroïdie, hémochromatose, hypomagnésémie).",
    EULAR, saisie=vrai_faux("V Pas de traitement dissolvant | Allopurinol dissout les dépôts", "V Colchicine à faible dose | Colchicine contre-indiquée", "V Chercher une hémochromatose | Hémochromatose sans lien")))

# --- couverture 2026-12 (vague 26) ---
C(Carte("crist-r2-gou1", "198-08", "signes", "Crise de goutte", "truefalse", 2,
    "Accès goutteux typique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Pied", "Nuit"],
    "Accès aigu",
    "Accès aigu microcristallin : début nocturne brutal, douleur intense (le contact du drap est insupportable), peau rouge luisante, fébricule possible ; la première métatarsophalangienne est touchée dans la majorité des premières crises, puis cheville, genou. Répond rapidement à la colchicine ; résolution spontanée en 1 à 2 semaines.",
    COFER, saisie=vrai_faux("V Début nocturne brutal | Début progressif sur des semaines", "V Gros orteil le plus souvent | Hanche le plus souvent", "V Fébricule possible | Fièvre exclut la goutte")))

# --- couverture 2026-12 (vague 27) ---
C(Carte("crist-s2-hyp1", "198-19", "medicaments", "Goutte : traitement hypouricémiant", "truefalse", 3,
    "Traitement hypouricémiant de la goutte : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Urate", "Fond"],
    "Hypouricémiant",
    "Recommandations françaises 2020 : traitement hypouricémiant chez tout goutteux, en particulier si crises répétées, tophus ou arthropathie ; allopurinol en première intention, débuté à faible dose puis augmenté jusqu’à uricémie < 360 µmol/L (< 300 si tophus), fébuxostat en seconde intention ; prophylaxie par colchicine pendant 6 mois. Règles hygiénodiététiques : perte de poids, réduire alcool, sodas et viandes, arrêt d’un diurétique non indispensable.",
    SFR, saisie=vrai_faux("V Allopurinol en première intention | Fébuxostat en première intention", "V Débuté à faible dose | Débuté à pleine dose", "V Cible < 360 µmol/L | Cible < 600 µmol/L")))
C(Carte("crist-s2-dgn1", "198-10", "biologie", "Goutte : diagnostic de certitude", "truefalse", 3,
    "Diagnostic d’une crise de goutte : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Ponction", "Cristaux"],
    "Certitude",
    "Le diagnostic de certitude repose sur la mise en évidence de cristaux d’urate de sodium (aiguilles fortement biréfringentes) dans le liquide articulaire. Devant une podagre typique chez un patient au terrain évocateur, le diagnostic clinique est admis. L’échographie (dépôts d’urate à la surface du cartilage : double contour) et le scanner double énergie aident.",
    COFER, saisie=vrai_faux("V Cristaux dans le liquide | Uricémie élevée isolée", "V Podagre typique : clinique admise | Podagre : ponction exigée", "V Signe du double contour | Signe du croissant")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("crist-w2-top1", "198-14", "signes", "Tophus goutteux", "truefalse", 2,
    "Tophus goutteux : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Goutte", "Urate"],
    "Dépôt",
    "Le tophus est un dépôt sous-cutané d’urate de sodium : nodule ferme, blanc-jaunâtre visible sous une peau fine, aux pavillons des oreilles, coudes (bursite olécranienne), doigts, au tendon d’Achille. Il témoigne d’une goutte ancienne et impose un traitement hypo-uricémiant avec une cible d’uricémie < 300 µmol/L.",
    COFER, saisie=vrai_faux("V Dépôt d’urate de sodium | Dépôt de pyrophosphate de calcium", "V Cible d’uricémie < 300 µmol/L | Cible d’uricémie < 600 µmol/L", "V Siège possible au tendon d’Achille | Siège strictement intra-articulaire")))
C(Carte("crist-w2-uri1", "198-02", "seuils", "Seuil d’hyperuricémie", "match", 2,
    "Associer chaque valeur d’uricémie à sa signification.",
    ["Appariement"],
    ["Articulation", "Acide urique"],
    "Seuils",
    "Hyperuricémie : uricémie > 360 µmol/L (60 mg/L), seuil de saturation au-delà duquel les cristaux peuvent se former (environ 400 µmol/L in vivo). Objectif sous traitement hypo-uricémiant : < 360 µmol/L, et < 300 µmol/L en cas de goutte sévère ou tophacée.",
    EULAR, saisie=appariement(("> 360 µmol/L", "Hyperuricémie"), ("< 360 µmol/L sous traitement", "Cible habituelle"), ("< 300 µmol/L", "Cible si goutte tophacée"))))

# --- couverture 2026-12 (vague 35) ---
C(Carte("crist-c3-mtp1", "198-08", "signes", "Goutte : localisation", "unique", 1,
    "Première crise de goutte : localisation la plus fréquente ?",
    ["Première métatarsophalangienne"],
    ["Goutte", "Pied"],
    "Localisation",
    "Accès goutteux : début brutal souvent nocturne, douleur maximale en quelques heures, le contact du drap est insupportable ; peau rouge luisante, tuméfaction ; la première métatarsophalangienne est touchée dans la majorité des premières crises, puis cheville, genou ; répond rapidement à la colchicine ; récidives fréquentes.",
    COFER, saisie=unique("+Première métatarsophalangienne", "Articulation sacro-iliaque", "Interphalangienne distale de la main", "Hanche")))
C(Carte("crist-c3-echo1", "198-10", "imagerie", "Goutte : imagerie", "multiple", 3,
    "Goutte : apports de l’imagerie ?",
    ["Double contour échographique", "Scanner double énergie", "Tophus visible"],
    ["Goutte", "Échographie"],
    "Apports",
    "Diagnostic de la goutte : certitude par cristaux d’urate de sodium dans le liquide articulaire (aiguilles fortement biréfringentes) ou un tophus ; l’échographie (double contour : dépôts d’urate à la surface du cartilage, tophus) et le scanner double énergie aident ; avis spécialisé si doute, goutte tophacée, insuffisance rénale sévère, récidivante malgré le traitement.",
    EULAR, saisie=multiple("+Double contour échographique", "+Scanner double énergie", "+Tophus visible", "Fixation scintigraphique osseuse", "Ostéophytes marginaux")))
C(Carte("crist-c3-sept1", "198-11", "biologie", "Arthrite septique : liquide", "multiple", 2,
    "Monoarthrite aiguë : éléments qui ne permettent pas d’exclure un sepsis ?",
    ["Présence de cristaux", "Examen direct négatif", "Apyrexie"],
    ["Ponction", "Germe"],
    "Éléments",
    "Monoarthrite aiguë : ponction articulaire avant tout antibiotique, analyse bactériologique (examen direct, culture dont ensemencement en flacons d’hémoculture) ; un liquide très riche en polynucléaires altérés oriente vers le sepsis ; la présence de cristaux, la fièvre et un syndrome inflammatoire n’excluent pas une crise microcristalline ni un sepsis associé ; chercher une porte d’entrée.",
    SFR, saisie=multiple("+Présence de cristaux", "+Examen direct négatif", "+Apyrexie", "Culture du liquide stérile", "Culture positive")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("crist-d3-ccp1", "198-22", "prises-en-charge", "Chondrocalcinose aiguë : traitement", "multiple", 2,
    "Accès aigu à pyrophosphate de calcium : traitements ?",
    ["Ponction évacuatrice", "Colchicine à faible dose", "Glaçage"],
    ["Genou", "Cristaux"],
    "Traitements",
    "Accès aigu à cristaux de pyrophosphate de calcium : repos, glaçage, ponction évacuatrice et infiltration de corticoïde (après élimination d’une arthrite septique), colchicine à faible dose, AINS avec prudence chez le sujet âgé (fonction rénale), corticothérapie courte ; pas de traitement hypo-uricémiant (inutile).",
    COFER, saisie=multiple("+Ponction évacuatrice", "+Colchicine à faible dose", "+Glaçage", "Allopurinol", "Fébuxostat")))
C(Carte("crist-d3-gou1", "198-15", "biologie", "Goutte : biologie", "multiple", 1,
    "Goutte : examens biologiques indispensables au diagnostic ?",
    ["Cristaux d’urate dans le liquide articulaire", "Uricémie"],
    ["Articulation", "Podagre"],
    "Examens",
    "Les deux examens biologiques indispensables au diagnostic de goutte : recherche de cristaux d’urate de sodium dans le liquide articulaire (microscope en lumière polarisée : aiguilles fortement biréfringentes) et uricémie (peut être normale pendant la crise : recontrôler à distance) ; créatininémie pour le traitement.",
    COFER, saisie=multiple("+Cristaux d’urate dans le liquide articulaire", "+Uricémie", "Facteur rhumatoïde", "Anticorps anti-CCP")))
C(Carte("crist-d3-mic1", "198-01", "mecanismes", "Microcristaux : aspect", "match", 2,
    "Cristal et aspect en lumière polarisée : appariez.",
    ["Appariement"],
    ["Cristaux", "Microscope"],
    "Aspects",
    "Trois principaux microcristaux : urate de sodium (goutte, aiguilles fortement biréfringentes), pyrophosphate de calcium (chondrocalcinose, rhomboïdes faiblement biréfringents), phosphates de calcium basiques (apatite, tendinopathies calcifiantes, non biréfringents, vus en coloration au rouge alizarine).",
    COFER, saisie=appariement(("Urate de sodium", "Aiguilles fortement biréfringentes"), ("Pyrophosphate de calcium", "Rhomboïdes faiblement biréfringents"), ("Hydroxyapatite", "Non biréfringents"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("crist-e3-rx1", "198-06", "imagerie", "Chondrocalcinose : localisations", "multiple", 2,
    "Chondrocalcinose : localisations radiographiques typiques ?",
    ["Ménisques du genou", "Symphyse pubienne", "Ligament triangulaire du carpe"],
    ["Cristaux", "Radiographie"],
    "Localisations",
    "Chondrocalcinose radiographique : liseré calcique du cartilage hyalin et calcification des fibrocartilages : ménisques du genou, symphyse pubienne, ligament triangulaire du carpe, labrum de hanche ; bilan radiographique (genoux, bassin, poignets) ; arthropathie destructrice possible.",
    SFR, saisie=multiple("+Ménisques du genou", "+Symphyse pubienne", "+Ligament triangulaire du carpe", "Articulations interphalangiennes distales", "Rachis cervical isolé")))
C(Carte("crist-e3-echo1", "198-05", "imagerie", "Cristaux : échographie", "unique", 3,
    "Échographie : liseré hyperéchogène à la surface du cartilage ?",
    ["Double contour de la goutte"],
    ["Cristaux", "Échographie"],
    "Signe",
    "Échographie des arthropathies microcristallines : goutte : signe du double contour (liseré hyperéchogène à la surface du cartilage), tophus ; chondrocalcinose : dépôts hyperéchogènes intracartilagineux (dans l’épaisseur du cartilage hyalin) et dans les ménisques.",
    EULAR, saisie=unique("+Double contour de la goutte", "Chondrocalcinose intracartilagineuse", "Tophus calcifié sous-cutané", "Épanchement anéchogène simple")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("crist-g3-chc1", "198-08", "maladies", "Chondrocalcinose : accès aigu", "multiple", 2,
    "Accès de chondrocalcinose : caractéristiques ?",
    ["Atteinte fréquente du genou", "Liseré calcique méniscal", "Cristaux de pyrophosphate"],
    ["Articulation", "Cristaux"],
    "Chondrocalcinose",
    "Chondrocalcinose (pyrophosphate de calcium) : sujet âgé, accès aigu (pseudo-goutte) souvent du genou ou du poignet, déclenché par une chirurgie, une maladie aiguë ; radiographies : liserés calciques des ménisques, ligament triangulaire du carpe ; liquide : cristaux de pyrophosphate (biréfringence faible) ; causes secondaires : hémochromatose, hyperparathyroïdie, hypomagnésémie.",
    COFER, saisie=multiple("+Atteinte fréquente du genou", "+Liseré calcique méniscal", "+Cristaux de pyrophosphate", "Cristaux d’urate en aiguilles", "Tophus de l’oreille")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("crist-h3-ppc1", "198-22", "prises-en-charge", "Accès de chondrocalcinose : traitement", "multiple", 2,
    "Accès aigu à pyrophosphate de calcium : traitement ?",
    ["Colchicine ou AINS sur une courte durée", "Infiltration après exclusion d’une infection", "Corticoïdes oraux si forme polyarticulaire"],
    ["Genou", "Cristaux"],
    "Traitement",
    "Accès aigu à cristaux de pyrophosphate de calcium : glaçage et repos ; colchicine ou AINS sur une courte durée ; ponction évacuatrice suivie d’une infiltration de corticoïde une fois l’infection écartée ; corticoïdes oraux de courte durée en cas de forme polyarticulaire ; traiter la cause associée (hyperparathyroïdie, hémochromatose).",
    COFER, saisie=multiple("+Colchicine ou AINS sur une courte durée", "+Infiltration après exclusion d’une infection", "+Corticoïdes oraux si forme polyarticulaire", "Allopurinol dès l’accès aigu", "Antibiothérapie probabiliste")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("crist-i3-sept1", "198-11", "biologie", "Arthrite : exclure le sepsis", "truefalse", 2,
    "Exclusion d’une arthrite septique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Articulation", "Ponction"],
    "Septique",
    "Ponction articulaire avant tout antibiotique : analyse bactériologique (Gram, culture dont ensemencement en flacons d’hémoculture) et recherche de cristaux ; un liquide très riche en polynucléaires altérés oriente vers le sepsis ; des cristaux ou un syndrome inflammatoire n’excluent pas une crise microcristalline ni un sepsis associé ; chercher une porte d’entrée.",
    COFER, saisie=vrai_faux("V Ensemencement en flacons d’hémoculture | Culture sur écouvillon sec", "V Cristaux n’excluent pas un sepsis associé | Cristaux excluent un sepsis associé", "F Polynucléaires altérés : crise microcristalline | Polynucléaires altérés : orientent vers le sepsis")))
C(Carte("crist-i3-gout1", "198-15", "biologie", "Goutte : examens indispensables", "truefalse", 2,
    "Diagnostic biologique de la goutte : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Articulation", "Cristaux"],
    "Goutte",
    "Les deux examens biologiques indispensables au diagnostic de goutte : ponction articulaire (cristaux d’urate en aiguilles fortement biréfringentes au microscope en lumière polarisée) et uricémie, qui peut être normale pendant la crise : la recontrôler 2 à 4 semaines après ; on complète par la créatininémie et le bilan du syndrome métabolique.",
    COFER, saisie=vrai_faux("V Uricémie possiblement normale en crise | Uricémie forcément élevée en crise", "V Aiguilles fortement biréfringentes | Cristaux faiblement biréfringents", "F Uricémie interprétée le jour de la crise | Uricémie recontrôlée 2 à 4 semaines après")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("crist-k3-ppca1", "198-21", "etiologies", "Chondrocalcinose : affections associées", "multiple", 3,
    "Rhumatisme à pyrophosphate du sujet jeune : maladies métaboliques à chercher ?",
    ["Hémochromatose", "Hyperparathyroïdie primaire", "Syndrome de Gitelman"],
    ["Cristaux", "Cartilage"],
    "Secondaire",
    "Le rhumatisme à pyrophosphate de calcium est le plus souvent lié à l’âge et à l’arthrose ; surtout avant 60 ans, rechercher les deux principales affections associées : hémochromatose (ferritine, coefficient de saturation de la transferrine) et hyperparathyroïdie primaire (calcémie, phosphatases alcalines, PTH) ; aussi hypomagnésémie (syndrome de Gitelman), hypophosphatasie.",
    COFER, saisie=multiple("+Hémochromatose", "+Hyperparathyroïdie primaire", "+Syndrome de Gitelman", "Hypothyroïdie centrale", "Hyperthyroïdie")))
C(Carte("crist-k3-rx1", "198-05", "imagerie", "Chondrocalcinose : imagerie du genou", "match", 3,
    "Associer chaque image à son arthropathie microcristalline",
    ["Appariement"],
    ["Genou", "Cristaux"],
    "Imagerie",
    "Chondrocalcinose : radiographie : opacités triangulaires dans l’interligne fémorotibial (ménisques), liseré parallèle à la surface osseuse (cartilage) ; échographie : dépôts hyperéchogènes dans l’épaisseur du cartilage hyalin ; goutte : les urates forment un double contour hyperéchogène à la surface du cartilage ; l’arthropathie associée touche volontiers le compartiment fémoropatellaire.",
    COFER, saisie=appariement(("Opacités triangulaires méniscales", "Chondrocalcinose"), ("Double contour à la surface du cartilage", "Goutte"), ("Dépôts dans l’épaisseur du cartilage", "Pyrophosphate de calcium"))))

# --- couverture 2026-12 (vague 45) ---
C(Carte("crist-m3-acc1", "198-08", "signes", "Accès microcristallin", "truefalse", 2,
    "Accès aigu microcristallin : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Articulation", "Cristaux"],
    "Accès",
    "Accès goutteux : début brutal nocturne, douleur intense atteignant son maximum en moins de 24 heures, le contact du drap est insupportable, peau rouge luisante, la première métatarsophalangienne est touchée dans la majorité des premières crises (puis cheville, genou) ; répond rapidement à la colchicine ; résolution spontanée en 1 à 2 semaines ; chondrocalcinose : genou, poignet (ligament triangulaire du carpe), sujet âgé.",
    COFER, saisie=vrai_faux("V Maximum en moins de 24 h | Maximum après 1 semaine", "V Première métatarsophalangienne | Interphalangienne distale de la main", "F Chondrocalcinose : ligament triangulaire épargné | Chondrocalcinose : ligament triangulaire du carpe")))
C(Carte("crist-m3-ppc1", "198-22", "prises-en-charge", "Accès à pyrophosphate : traitement", "truefalse", 2,
    "Traitement d’un accès aigu de chondrocalcinose : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Genou", "Cristaux"],
    "Traitement",
    "Accès aigu à cristaux de pyrophosphate de calcium : glaçage, repos ; colchicine à faible dose ou AINS courts si tolérés ; ponction évacuatrice suivie d’une infiltration de corticoïde une fois l’infection écartée (après élimination d’une arthrite septique) ; corticoïdes oraux de courte durée en cas de forme polyarticulaire ; pas de traitement hypo-uricémiant ; traiter la cause associée (hyperparathyroïdie, hémochromatose, hypomagnésémie).",
    COFER, saisie=vrai_faux("V Infiltration après avoir écarté l’infection | Infiltration avant la ponction", "V Corticoïdes oraux courts si polyarticulaire | Corticoïdes oraux au long cours", "F Allopurinol indiqué | Pas de traitement hypo-uricémiant")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("crist-t3-pe1", "198-11", "signes", "Arthrite septique : porte d’entrée", "unique", 2,
    "Monoarthrite aiguë suspecte d’être septique : élément clinique à rechercher ?",
    ["Porte d’entrée infectieuse"],
    ["Articulation", "Fièvre"],
    "Recherche",
    "Exclusion d’une arthrite septique devant une monoarthrite aiguë : ponction articulaire avec analyse bactériologique (examen direct, culture) même si des cristaux sont trouvés, hémocultures ; chercher une porte d’entrée (cutanée, urinaire, dentaire, geste local).",
    COFER, saisie=unique("+Porte d’entrée infectieuse", "Tophus goutteux", "Antécédent familial de goutte", "Psoriasis unguéal")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-198-01", "198-18", "medicaments", "Crise de goutte", "unique", 6,
    "Colchicine : quel antibiotique interdit son association ?",
    ["Pristinamycine"],
    ["Inhibition du CYP3A4", "Pancytopénie"],
    "Antibiothérapie",
    "Tous les macrolides sont aussi contre-indiqués, sauf la spiramycine.",
    ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002"), saisie=unique("+Pristinamycine", "Amoxicilline", "Pivmécillinam", "Cefalexine")))
C(Carte("v70-198-02", "198-18", "complications", "Crise de goutte", "unique", 5,
    "Premier signe de surdosage en colchicine : lequel ?",
    ["Diarrhée"],
    ["Arrêt immédiat", "Marge étroite"],
    "Pharmacologie",
    "Suivent l’aplasie, l’alopécie et la défaillance multiviscérale.",
    ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002"), saisie=unique("+Diarrhée", "Vertige", "Éruption", "Toux")))
C(Carte("v70-198-03", "198-18", "medicaments", "Crise de goutte", "unique", 5,
    "Crise de goutte et clairance à 20 mL/min : quel traitement ?",
    ["Corticoïde court"],
    ["Rein fragile", "Prednisone 30 mg/j"],
    "Repère",
    "3 à 5 jours suffisent ; anti-IL-1 en dernier recours.",
    ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002"), saisie=unique("+Corticoïde court", "AINS", "Colchicine à dose pleine", "Allopurinol seul")))
C(Carte("v70-198-04", "198-19", "prises-en-charge", "Goutte", "unique", 5,
    "Goutteux hypertendu : quel diurétique arrêter si possible ?",
    ["Thiazidique"],
    ["Uricémie augmentée", "Losartan utile"],
    "Prise en charge",
    "Le losartan abaisse un peu l’uricémie ; les diurétiques l’augmentent.",
    ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002"), saisie=unique("+Thiazidique", "Spironolactone", "Alphabloquant", "Éplérénone")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-198-05", "198-19", "medicaments", "Goutte", "unique", 7,
    "Goutte : quand débuter l’hypouricémiant ?",
    ["Dès la première crise"],
    ["Recommandations SFR 2020", "Diagnostic certain"],
    "Traitement",
    "Uricémie cible à vie.",
    ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002"), saisie=unique("+Dès la première crise", "Après dix crises", "Après 70 ans", "Si échec de la colchicine")))
C(Carte("v70-198-06", "198-19", "sante-publique", "Goutte", "unique", 7,
    "Goutte : quel type de soda faut-il supprimer ?",
    ["Sucré au fructose"],
    ["Boisson industrielle", "Jus de fruits aussi"],
    "Santé publique",
    "Laitages écrémés protecteurs.",
    ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002"), saisie=unique("+Sucré au fructose", "Light", "Eau gazeuse", "Tonic sans sucre")))
C(Carte("v70-198-07", "198-19", "medicaments", "Goutte", "unique", 7,
    "Allopurinol : quel gène de prédisposition au DRESS en Asie ?",
    ["HLA-B*58:01"],
    ["Han, Coréens, Thaïs", "Typage avant traitement"],
    "Génétique",
    "Arrêt si éruption.",
    ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002"), saisie=unique("+HLA-B*58:01", "HLA-B27", "HLA-DQ2", "HLA-DR4")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-198-08", "198-02", "etiologies", "Goutte", "unique", 7,
    "Goutte : quel médicament élève l’uricémie ?",
    ["Diurétique thiazidique"],
    ["Aspirine à faible dose aussi", "Ciclosporine"],
    "Étiologie",
    "Losartan : abaisse.",
    ("EULAR · Recommendations for the management of calcium pyrophosphate deposition, 2023 ; gout 2016", "https://www.eular.org"), saisie=unique("+Diurétique thiazidique", "Losartan", "Fénofibrate", "Vitamine C")))
C(Carte("v70-198-09", "198-10", "imagerie", "Goutte", "unique", 7,
    "Goutte : quelle imagerie colore les dépôts d’urate ?",
    ["Scanner double énergie"],
    ["Volume mesurable", "Suivi du traitement"],
    "Repère",
    "Faux négatif si crise récente.",
    ("EULAR · Recommendations for the management of calcium pyrophosphate deposition, 2023 ; gout 2016", "https://www.eular.org"), saisie=unique("+Scanner double énergie", "IRM fonctionnelle", "Scintigraphie au gallium", "Radiographie standard")))
C(Carte("v70-198-10", "198-12", "signes", "Microcristaux", "unique", 7,
    "Poignet et genou gonflés chez une femme de 84 ans hospitalisée : quel cristal ?",
    ["Pyrophosphate de calcium"],
    ["Liseré du ligament triangulaire", "Stress aigu"],
    "Sémiologie",
    "Pseudo-polyarthrite possible.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 198, arthropathies microcristallines", "https://www.rhumatologie.asso.fr"), saisie=unique("+Pyrophosphate de calcium", "Urate", "Hydroxyapatite", "Oxalate")))
C(Carte("v70-198-11", "198-13", "biologie", "Microcristaux", "unique", 7,
    "Cristaux d’urate : quelle forme au microscope ?",
    ["Aiguilles à bouts pointus"],
    ["Biréfringence négative forte", "Intra ou extracellulaires"],
    "Biologie",
    "Pyrophosphate : courts, carrés.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 198, arthropathies microcristallines", "https://www.rhumatologie.asso.fr"), saisie=unique("+Aiguilles à bouts pointus", "Parallélépipèdes", "Sphères", "Étoiles")))
C(Carte("v70-198-12", "198-15", "signes", "Goutte", "unique", 7,
    "Liquide de crise goutteuse : quelle cellularité ?",
    ["> 2 000, à neutrophiles"],
    ["Trouble, stérile", "Culture systématique"],
    "Seuil",
    "Infection associée possible.",
    ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002"), saisie=unique("+> 2 000, à neutrophiles", "< 200 cellules", "90 % de lymphocytes", "Sang pur")))
C(Carte("v70-198-13", "198-23", "imagerie", "Rhumatisme à hydroxyapatite", "unique", 7,
    "Épaule hyperalgique : que montre la radio lors de la crise de résorption ?",
    ["Calcification floue ou disparue"],
    ["Migration dans la bourse", "Guérison possible"],
    "Imagerie",
    "AINS, infiltration.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 198, arthropathies microcristallines", "https://www.rhumatologie.asso.fr"), saisie=unique("+Calcification floue ou disparue", "Fracture", "Ostéolyse", "Pincement complet")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-198-14", "198-05", "imagerie", "Microcristaux", "unique", 7,
    "Scanner double énergie : quel cristal repère-t-il ?",
    ["Urate"],
    ["Code couleur", "Utile si ponction impossible"],
    "Imagerie",
    "Peu sensible au début.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 198, arthropathies microcristallines", "https://www.rhumatologie.asso.fr"), saisie=unique("+Urate", "Hydroxyapatite", "Oxalate", "Cystine")))
C(Carte("v70-198-15", "198-07", "sante-publique", "Goutte", "unique", 7,
    "Goutte : quelle uricémie cible sous traitement de fond ?",
    ["< 60 mg/L"],
    ["360 µmol/L", "Tophus : < 50"],
    "Seuil",
    "Allopurinol à dose croissante.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 198, arthropathies microcristallines", "https://www.rhumatologie.asso.fr"), saisie=unique("+< 60 mg/L", "< 10 mg/L", "< 90 mg/L", "< 120 mg/L")))
C(Carte("v70-198-16", "198-20", "medicaments", "Goutte", "unique", 7,
    "Goutte réfractaire aux trois traitements habituels : quelle biothérapie ?",
    ["Anti-IL-1"],
    ["Anakinra, canakinumab", "Dépister une infection"],
    "Repère",
    "Colchicine, AINS, corticoïdes d’abord.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 198, arthropathies microcristallines", "https://www.rhumatologie.asso.fr"), saisie=unique("+Anti-IL-1", "Anti-TNF", "Anti-IL-17", "Anti-IgE")))
C(Carte("v71-198-01", "198-19", "medicaments", "Débuter l’allopurinol", "unique", 6,
    "Goutte : à quelle dose débuter l’allopurinol ?",
    ["50 à 100 mg par jour"],
    ["Paliers", "Fonction rénale"],
    "Dose",
    "Débuter à 100 mg (50 mg si DFG < 60), augmenter par paliers de 50 à 100 mg toutes les 2 à 4 semaines jusqu’à la cible, sous colchicine préventive.",
    ("SFR, 2020", "https://sfr.larhumatologie.fr/"), saisie=unique("+50 à 100 mg par jour", "300 à 600 mg par jour", "5 mg par jour", "900 mg par jour")))
C(Carte("v71-198-02", "198-19", "medicaments", "Un comprimé pour la tension", "unique", 1,
    "Uricémie en hausse chez un hypertendu : quelle classe diurétique suspecter ?",
    ["Thiazidique"],
    ["Réabsorption d’urate", "Losartan plutôt uricosurique"],
    "Classe",
    "Le losartan, lui, abaisse un peu l’uricémie.",
    ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002"), saisie=unique("+Thiazidique", "Antialdostérone", "Osmotique", "Inhibiteur de l’anhydrase")))
C(Carte("v71-198-03", "198-19", "mecanismes", "Un test génétique avant l’ordonnance", "unique", 3,
    "Patient d’origine chinoise : quel allèle rechercher avant l’allopurinol ?",
    ["HLA-B*58:01"],
    ["Toxidermie grave", "Han, Coréens, Thaïs"],
    "Allèle",
    "Le test est conseillé dans plusieurs populations d’Asie de l’Est.",
    ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002"), saisie=unique("+HLA-B*58:01", "HLA-B27", "HLA-DQ2", "HLA-DR4")))
C(Carte("v71-198-04", "198-19", "medicaments", "Commencer doucement", "unique", 1,
    "Allopurinol : par quel dosage quotidien commencer ?",
    ["50 à 100 mg par jour"],
    ["Paliers mensuels", "Clairance basse, encore moins"],
    "Dose",
    "On augmente par paliers jusqu’à atteindre la cible d’uricémie.",
    ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002"), saisie=unique("+50 à 100 mg par jour", "600 à 900 mg par jour", "1 à 2 mg par jour", "3 à 4 g par jour")))
C(Carte("v71-198-05", "198-19", "medicaments", "Une dose à ne pas dépasser", "unique", 2,
    "Quelle prophylaxie associer au début d’un traitement hypo-uricémiant ?",
    ["Colchicine pendant 6 mois"],
    ["Variation de l’uricémie", "Adaptation au rein"],
    "Prescription",
    "La baisse de l’uricémie mobilise les dépôts et déclenche des accès.",
    ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002"), saisie=unique("+Colchicine pendant 6 mois", "Prednisone pendant 2 ans", "Aspirine pendant 3 jours", "Rasburicase pendant 1 semaine")))
C(Carte("v71-198-06", "198-19", "prises-en-charge", "Ne plus attendre les tophus", "unique", 2,
    "À quel moment proposer le traitement de fond d’une goutte certaine ?",
    ["Dès la première crise"],
    ["Éducation du patient", "Uricémie cible à vie"],
    "Moment",
    "La discussion s’ouvre aussitôt, avant les tophus et l’atteinte du rein.",
    ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002"), saisie=unique("+Dès la première crise", "Après le quatrième accès", "À l’apparition des tophus", "Après 65 ans")))
C(Carte("v71-198-07", "198-19", "prises-en-charge", "Une bouteille sur la table", "unique", 1,
    "Quel type de boisson sans alcool fait monter l’uricémie ?",
    ["Sucré au fructose"],
    ["Synthèse de purines", "Bière à supprimer aussi"],
    "Type",
    "Son métabolisme hépatique produit de l’acide urique.",
    ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002"), saisie=unique("+Sucré au fructose", "Gazeux et minéral", "Infusé à la menthe", "Lacté et écrémé")))
C(Carte("v71-198-08", "198-12", "biologie", "Un cristal en petit bâton", "unique", 1,
    "Pseudo-goutte d’une octogénaire : quels cristaux cherche le laboratoire dans le liquide articulaire ?",
    ["Pyrophosphate de calcium"],
    ["Parallélépipèdes, biréfringence faible positive", "Calcifications du cartilage"],
    "Cristal",
    "Ils sont faiblement biréfringents.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 198, arthropathies microcristallines", "https://www.rhumatologie.asso.fr"), saisie=unique("+Pyrophosphate de calcium", "Urate de sodium", "Cholestérol", "Oxalate")))
C(Carte("v71-198-09", "198-13", "biologie", "Fin et pointu", "unique", 1,
    "Liquide d’un gros orteil enflammé, lumière polarisée : quelle silhouette ont les cristaux ?",
    ["Aiguilles à bouts pointus"],
    ["Biréfringence négative forte", "Parfois dans les polynucléaires"],
    "Forme",
    "Leur biréfringence est négative et forte.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 198, arthropathies microcristallines", "https://www.rhumatologie.asso.fr"), saisie=unique("+Aiguilles à bouts pointus", "Losanges courts", "Sphères", "Plaques à coins échancrés")))
C(Carte("v71-198-10", "198-06", "imagerie", "Des lignes blanches dans le cartilage", "unique", 1,
    "Liserés calciques des ménisques et du ligament triangulaire du carpe : quelle maladie ?",
    ["Chondrocalcinose"],
    ["Pyrophosphate de calcium", "Après 60 ans"],
    "Diagnostic",
    "Elle est due au pyrophosphate de calcium.",
    ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002"), saisie=unique("+Chondrocalcinose", "Goutte", "Polyarthrite", "Ostéochondromatose")))
C(Carte("v71-198-11", "198-07", "seuils", "Le chiffre à atteindre", "unique", 2,
    "Goutte tophacée sous allopurinol : quelle cible d’uricémie viser ?",
    ["< 50 mg/L"],
    ["Plus stricte que la cible habituelle", "Fonte des tophus"],
    "Cible",
    "La cible habituelle est de 60 mg/L.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 198, arthropathies microcristallines", "https://www.rhumatologie.asso.fr"), saisie=unique("+< 50 mg/L", "< 20 mg/L", "< 70 mg/L", "< 90 mg/L")))
C(Carte("v71-198-12", "198-07", "sante-publique", "Un adulte sur cent", "unique", 2,
    "Sur mille adultes français, combien souffrent de goutte ?",
    ["Environ 10"],
    ["Homme de plus de 50 ans", "En augmentation"],
    "Nombre",
    "Elle augmente avec l’âge et l’obésité.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 198, arthropathies microcristallines", "https://www.rhumatologie.asso.fr"), saisie=unique("+Environ 10", "Environ 1", "Environ 100", "Environ 300")))
C(Carte("v71-198-13", "198-23", "signes", "Une nuit sans sommeil", "unique", 1,
    "Épaule brutalement insupportable, toute mobilité impossible, sans fièvre : quel diagnostic ?",
    ["Crise de résorption calcique"],
    ["Début en quelques heures", "Régression en quelques jours"],
    "Diagnostic",
    "Elle régresse en quelques jours.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 198, arthropathies microcristallines", "https://www.rhumatologie.asso.fr"), saisie=unique("+Crise de résorption calcique", "Capsulite rétractile", "Rupture partielle de coiffe", "Arthrose acromio-claviculaire")))
C(Carte("v71-198-14", "198-23", "imagerie", "Le nuage qui s’efface", "unique", 2,
    "Épaule bloquée de douleur, calcification connue : quel aspect radiologique pendant la crise ?",
    ["Calcification floue ou disparue"],
    ["Résorption en cours", "Clichés antérieurs utiles"],
    "Aspect",
    "On compare aux clichés antérieurs.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 198, arthropathies microcristallines", "https://www.rhumatologie.asso.fr"), saisie=unique("+Calcification floue ou disparue", "Calcification plus dense et nette", "Fracture du trochiter", "Géode de la glène")))
C(Carte("v71-198-15", "198-08", "signes", "Du calme à la tempête", "unique", 1,
    "Goutte ou chondrocalcinose : comment s’installe la crise ?",
    ["Brutal, maximal en quelques heures"],
    ["Réveil nocturne fréquent", "Contact du drap insupportable"],
    "Début",
    "Une arthrite septique peut débuter de la même façon.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 198, arthropathies microcristallines", "https://www.rhumatologie.asso.fr"), saisie=unique("+Brutal, maximal en quelques heures", "Insidieux, sur plusieurs mois", "Progressif, en trois semaines", "Migrateur, sur un an")))
C(Carte("v71-198-16", "198-08", "signes", "Même sans colchicine", "unique", 1,
    "Crise de goutte sans colchicine ni AINS : comment évolue-t-elle ?",
    ["Résolution spontanée en 1-2 semaines"],
    ["Desquamation en fin de crise", "Intervalle libre ensuite"],
    "Évolution",
    "Sans traitement de fond, les crises se rapprochent.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 198, arthropathies microcristallines", "https://www.rhumatologie.asso.fr"), saisie=unique("+Résolution spontanée en 1-2 semaines", "Destruction articulaire en quelques jours", "Passage immédiat à la chronicité", "Fistulisation cutanée")))
C(Carte("v71-198-17", "198-02", "etiologies", "La pilule qui fait uriner", "unique", 6,
    "Hypertendu goutteux : quel antihypertenseur remplacer en premier ?",
    ["Le diurétique thiazidique"],
    ["Hydrochlorothiazide", "Réabsorption d’urate"],
    "Antihypertenseur",
    "Le losartan a au contraire un effet uricosurique modeste.",
    ("EULAR · Recommendations for the management of calcium pyrophosphate deposition, 2023 ; gout 2016", "https://www.eular.org"), saisie=unique("+Le diurétique thiazidique", "Le losartan", "L’amlodipine", "Le périndopril")))
C(Carte("v71-198-18", "198-15", "biologie", "Trouble, mais sans bactérie", "unique", 7,
    "Arthrite microcristalline : quelle formule a le liquide ?",
    ["> 2 000, à neutrophiles"],
    ["Culture stérile", "Cristaux intracellulaires"],
    "Formule",
    "Un liquide mécanique contient moins de 1 000 éléments.",
    ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002"), saisie=unique("+> 2 000, à neutrophiles", "< 500, à lymphocytes", "< 1 000, à monocytes", "< 200, sans cellule")))
C(Carte("v71-198-19", "198-10", "signes", "Des boules blanches", "unique", 6,
    "Dépôts visibles sous la peau de l’oreille : quelle forme de la maladie goutteuse ?",
    ["Goutte tophacée"],
    ["Avis du rhumatologue", "Cible d’uricémie plus basse"],
    "Forme",
    "La cible devient 300 µmol/L.",
    ("EULAR · Recommendations for the management of calcium pyrophosphate deposition, 2023 ; gout 2016", "https://www.eular.org"), saisie=unique("+Goutte tophacée", "Goutte aiguë", "Goutte intercritique", "Goutte saturnine")))
C(Carte("v71-198-20", "198-18", "medicaments", "Deux prises le premier jour", "unique", 6,
    "Accès goutteux vu à la sixième heure : quel schéma de colchicine ?",
    ["1 mg puis 0,5 mg"],
    ["Une heure entre les deux", "Dose réduite si DFG bas"],
    "Schéma",
    "La diarrhée est un signe de surdosage.",
    ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002"), saisie=unique("+1 mg puis 0,5 mg", "3 mg puis 3 mg", "0,1 mg puis 0,1 mg", "6 mg en une prise")))
C(Carte("v71-198-21", "198-18", "medicaments", "Une rencontre fatale", "unique", 6,
    "Pyostacine et accès goutteux : quelle molécule s’oppose à la colchicine ?",
    ["Pristinamycine"],
    ["Pancytopénie", "Comme les macrolides"],
    "Antibiotique",
    "L’association a causé des décès par surdosage.",
    ("SFR · Recommandations pour la prise en charge de la goutte en France, 2020. Joint Bone Spine 2020;87:395-404", "https://doi.org/10.1016/j.jbspin.2020.05.002"), saisie=unique("+Pristinamycine", "Amoxicilline", "Doxycycline", "Fosfomycine")))
C(Carte("v71-198-22", "198-14", "signes", "Une bosse qui s’ouvre", "unique", 5,
    "Tophus goutteux ulcéré : que voit-on sortir ?",
    ["Une substance crayeuse"],
    ["Cristaux d’urate", "Microscope polarisé"],
    "Contenu",
    "Les dépôts siègent au pavillon, au coude, aux doigts.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 198, arthropathies microcristallines", "https://www.rhumatologie.asso.fr"), saisie=unique("+Une substance crayeuse", "Un pus verdâtre", "Un liquide clair", "Un sang noir")))
C(Carte("v71-198-23", "198-14", "medicaments", "Faire fondre les dépôts", "unique", 5,
    "Goutte ancienne : quelle classe fait disparaître les tophus ?",
    ["Hypo-uricémiant"],
    ["Cible sous 50 mg/L", "Colchicine au début"],
    "Classe",
    "L’allopurinol est la première molécule proposée.",
    ("Collège français des enseignants en rhumatologie (COFER) · Item 198, arthropathies microcristallines", "https://www.rhumatologie.asso.fr"), saisie=unique("+Hypo-uricémiant", "Anti-inflammatoire", "Corticoïde", "Immunosuppresseur")))
