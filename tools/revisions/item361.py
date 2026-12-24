"""Item 361 · Lésions péri-articulaires et ligamentaires du genou, de la cheville et de l’épaule."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

COFER = ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr")
SOFCOT = ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr")
HAS_EP = ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr")
OTTAWA = ("Règles d’Ottawa de la cheville (Stiell, 1992)", "https://doi.org/10.1016/S0196-0644(05)82656-3")
SFMU = ("SFMU · Entorse de cheville au service d’urgences", "https://www.sfmu.org")

LOT = Lot(items=[361], theme={361: "rhumato"}, icone={361: "joint"}, etiquette={361: "Péri-articulaire"})
C = LOT.cartes.append

C(Carte("pa-def", "361-01", "maladies", "Tendinopathie, bursopathie, enthésopathie", "match", 2,
    "Associe chaque terme à la structure atteinte",
    ["Enthésopathie : insertion osseuse du tendon"],
    ["Pathologie péri-articulaire", "Pas d’atteinte articulaire"],
    "Structure",
    "Tendinopathie : atteinte du corps du tendon (souvent dégénérative, mécanique). Bursopathie : atteinte d’une bourse séreuse (bursite). Enthésopathie : atteinte de l’enthèse, zone d’insertion osseuse d’un tendon, ligament ou capsule.",
    COFER, saisie=appariement(("Corps du tendon", "Tendinopathie"), ("Bourse séreuse", "Bursopathie"), ("Insertion osseuse du tendon", "Enthésopathie"))))
C(Carte("pa-fdr-tendon", "361-02", "etiologies", "Facteurs favorisant les tendinopathies", "multi", 2,
    "Facteurs favorisant une tendinopathie ?",
    ["Hypersollicitation, âge, fluoroquinolones, spondyloarthrite"],
    ["Iatrogénie antibiotique", "Hypersollicitation"],
    "Favorisants",
    "Facteurs : hypersollicitation (sport, gestes professionnels répétitifs), âge, erreurs d’entraînement, fluoroquinolones (tendon d’Achille), corticoïdes, hyperuricémie, diabète, rhumatismes inflammatoires (enthésites des spondyloarthrites).",
    COFER, saisie=multiple("+Fluoroquinolones", "+Gestes répétitifs", "+Âge", "+Spondyloarthrite", "Amoxicilline", "Paracétamol")))
C(Carte("pa-fdr-bourse", "361-03", "etiologies", "Facteurs favorisant une bursopathie", "multi", 3,
    "Causes ou facteurs favorisant une bursite ?",
    ["Appuis répétés, plaie, microcristaux, polyarthrite"],
    ["Hygroma du carreleur", "Olécrâne"],
    "Bourse",
    "Bursites : microtraumatismes par appuis répétés (genou du carreleur, coude), plaie ou excoriation (infection), microcristaux (goutte), rhumatismes inflammatoires (polyarthrite rhumatoïde).",
    COFER, saisie=multiple("+Appui prolongé à genoux", "+Plaie du coude", "+Goutte", "+Polyarthrite rhumatoïde", "Ostéoporose", "Hypothyroïdie")))
C(Carte("pa-bursite-sept", "361-04", "maladies", "Bursite septique", "multi", 2,
    "Signes évocateurs d’une bursite septique ?",
    ["Rougeur, chaleur, douleur, porte d’entrée, fièvre"],
    ["Staphylococcus aureus", "Ponction de la bourse"],
    "Septique",
    "Bursite septique (olécrânienne ou prépatellaire) : tuméfaction rouge, chaude, très douloureuse, avec porte d’entrée cutanée, parfois fièvre et dermohypodermite. Germe habituel : Staphylococcus aureus. Ponction pour examen bactériologique.",
    COFER, saisie=multiple("+Rougeur et chaleur", "+Porte d’entrée cutanée", "+Fièvre", "+Douleur vive", "Tuméfaction indolore ancienne", "Absence totale de douleur")))
C(Carte("pa-bursite-ttt", "361-04", "prises-en-charge", "Prise en charge d’une bursite septique", "order", 3,
    "Ordonne la prise en charge d’une bursite septique",
    ["Ponction, antibiothérapie antistaphylococcique, chirurgie si échec"],
    ["Infection", "Pas d’infiltration"],
    "Urgence",
    "Ponction de la bourse (examen direct, culture, cristaux), antibiothérapie antistaphylococcique, immobilisation relative ; chirurgie (bursectomie, drainage) si collection, échec ou gravité. L’infiltration de corticoïde est contre-indiquée.",
    COFER, saisie=ordre("Ponction de la bourse", "Antibiothérapie antistaphylococcique", "Réévaluation à 48-72 heures", "Chirurgie si échec ou collection")))
C(Carte("pa-tendon-clin", "361-05", "signes", "Signes d’une tendinopathie", "multi", 1,
    "Signes cliniques d’une tendinopathie ?",
    ["Douleur à l’étirement passif, à la contraction contrariée, à la palpation"],
    ["Trois manœuvres", "Mobilité passive conservée"],
    "Triade",
    "Triade de la tendinopathie : douleur à l’étirement passif du tendon, à la contraction contre résistance et à la palpation, avec mobilité passive de l’articulation conservée.",
    COFER, saisie=multiple("+Douleur à l’étirement passif", "+Douleur à la contraction contrariée", "+Douleur à la palpation", "Limitation des amplitudes passives", "Épanchement articulaire")))
C(Carte("pa-luxation", "361-06", "signes", "Luxation antéro-interne de l’épaule", "multi", 1,
    "Signes d’une luxation antéro-interne de l’épaule ?",
    ["Signe de l’épaulette, bras en abduction-rotation externe"],
    ["Mécanisme indirect", "Nerf axillaire avant réduction"],
    "Épaulette",
    "Après une chute bras en abduction-rotation externe : douleur, impotence, bras fixé en abduction et rotation externe, signe de l’épaulette (saillie de l’acromion), coup de hache externe, tête palpable sous la coracoïde.",
    SOFCOT, saisie=multiple("+Signe de l’épaulette", "+Bras en abduction et rotation externe", "+Comblement du sillon delto-pectoral", "Bras en rotation interne bloquée", "Bras en adduction contre le thorax sans déformation")))
C(Carte("pa-luxation-compl", "361-06", "complications", "Complications de la luxation d’épaule", "multi", 2,
    "Complications à rechercher dans une luxation de l’épaule ?",
    ["Atteinte du nerf axillaire, fracture, rupture de coiffe, récidive"],
    ["Examiner avant et après réduction", "Âge"],
    "Complications",
    "Atteinte du nerf axillaire (hypoesthésie du moignon de l’épaule, déficit du deltoïde), lésion vasculaire, fractures (tubercule majeur, encoche de Hill-Sachs, Bankart osseux), rupture de coiffe (sujet âgé), récidive (sujet jeune). Acromio-claviculaire : saillie en touche de piano, stades de gravité.",
    SOFCOT, saisie=multiple("+Hypoesthésie du moignon de l’épaule", "+Fracture du tubercule majeur", "+Rupture de coiffe chez le sujet âgé", "+Récidive chez le sujet jeune", "Paralysie du nerf facial", "Lésion du nerf sciatique")))
C(Carte("pa-coiffe-urg", "361-07", "prises-en-charge", "Urgences de la coiffe des rotateurs", "multi", 3,
    "Situations urgentes devant une épaule douloureuse ?",
    ["Rupture traumatique du sujet actif, épaule hyperalgique"],
    ["Épaule pseudo-paralytique", "Imagerie rapide"],
    "Urgence",
    "Rupture traumatique aiguë de la coiffe chez un sujet actif (épaule pseudo-paralytique après traumatisme) : imagerie rapide (échographie ou IRM) et avis chirurgical précoce. Épaule hyperalgique par migration d’une calcification : soulager vite (AINS, infiltration, ponction-lavage).",
    HAS_EP, saisie=multiple("+Rupture traumatique chez un sujet de 45 ans", "+Épaule hyperalgique sur calcification", "+Impossibilité d’élever le bras après une chute", "Tendinopathie chronique stable", "Douleur mécanique ancienne stable")))
C(Carte("pa-coiffe-urg2", "361-07", "signes", "Épaule pseudo-paralytique", "single", 3,
    "Élévation active impossible, passive normale après une chute : diagnostic ?",
    ["Rupture de la coiffe"],
    ["Pseudo-paralytique", "Avis chirurgical rapide si actif"],
    "Actif ou passif",
    "Une impossibilité d’élévation active avec amplitude passive conservée (épaule pseudo-paralytique) traduit une rupture de la coiffe ; une limitation active et passive évoque une capsulite rétractile ou une arthrose.",
    HAS_EP, saisie=unique("+Rupture de la coiffe", "Capsulite rétractile", "Omarthrose", "Bursite sous-acromiale aiguë")))
C(Carte("pa-coiffe-diag", "361-08", "signes", "Manœuvres de la coiffe", "match", 3,
    "Associe chaque manœuvre au tendon testé",
    ["Jobe : supra-épineux"],
    ["Testing contre résistance", "Conflit : Neer, Hawkins"],
    "Tendons",
    "Jobe : supra-épineux. Patte : infra-épineux. Lift-off ou belly-press : sub-scapulaire. Palm-up : long biceps. Neer et Hawkins : conflit sous-acromial. Douleur nocturne, arc douloureux.",
    COFER, saisie=appariement(("Manœuvre de Jobe", "Supra-épineux"), ("Manœuvre de Patte", "Infra-épineux"), ("Lift-off test", "Sub-scapulaire"), ("Palm-up test", "Long biceps"))))
C(Carte("pa-epaule-4", "361-09", "maladies", "Quatre présentations de l’épaule", "match", 3,
    "Associe chaque présentation de l’épaule à sa cause",
    ["Épaule gelée : capsulite rétractile"],
    ["Mobilité active et passive", "Douleur"],
    "Présentations",
    "Épaule douloureuse simple : tendinopathie de la coiffe. Épaule hyperalgique : migration d’une calcification (bursite microcristalline). Épaule pseudo-paralytique : rupture de coiffe. Épaule gelée (raide) : capsulite rétractile, limitation active et passive, rotation externe surtout.",
    COFER, saisie=appariement(("Épaule douloureuse simple", "Tendinopathie de la coiffe"), ("Épaule hyperalgique", "Calcification migrante"),
                              ("Épaule pseudo-paralytique", "Rupture de coiffe"), ("Épaule gelée", "Capsulite rétractile"))))
C(Carte("pa-genou-lca", "361-10", "signes", "Rupture du ligament croisé antérieur", "multi", 1,
    "Éléments évocateurs d’une rupture du LCA ?",
    ["Torsion, craquement, hémarthrose rapide, Lachman positif"],
    ["Sport en pivot", "Instabilité"],
    "Tiroir en légère flexion",
    "Rupture du LCA : traumatisme en torsion (ski, football), craquement, gonflement rapide (hémarthrose), dérobements ultérieurs ; signe de Lachman (tiroir antérieur à 20° de flexion), ressaut rotatoire. Lésions méniscales associées fréquentes.",
    SOFCOT, saisie=multiple("+Craquement", "+Hémarthrose rapide", "+Signe de Lachman", "+Dérobements", "Blocage en extension isolé sans traumatisme", "Tiroir postérieur")))
C(Carte("pa-menisque", "361-10", "signes", "Lésion méniscale", "multi", 2,
    "Signes d’une lésion méniscale ?",
    ["Douleur de l’interligne, blocage, épanchement, McMurray"],
    ["Flexion-rotation", "Dégénérative ou traumatique"],
    "Ménisque",
    "Lésion méniscale : douleur de l’interligne articulaire, épanchement, blocage (flessum non réductible), accrochages, manœuvres méniscales positives (McMurray, grinding test). Dégénérative chez le sujet de plus de 40 ans.",
    SOFCOT, saisie=multiple("+Douleur de l’interligne", "+Blocage du genou", "+Manœuvre de McMurray positive", "+Épanchement", "Tiroir postérieur", "Signe de Lasègue")))
C(Carte("pa-genou-5", "361-11", "maladies", "Lésions péri-articulaires du genou", "match", 3,
    "Associe chaque localisation de douleur à la lésion",
    ["Pointe de la rotule : tendinopathie rotulienne"],
    ["Coureur, sauteur", "Face médiale : patte d’oie"],
    "Genou",
    "Tendinopathie rotulienne (pointe de la rotule, sauteur), tendinopathie quadricipitale, tendinopathie de la patte d’oie (face médiale du tibia proximal), syndrome de la bandelette ilio-tibiale (face latérale, coureur), bursite prépatellaire (hygroma).",
    COFER, saisie=appariement(("Pointe de la rotule chez un basketteur", "Tendinopathie rotulienne"), ("Face médiale du tibia proximal", "Tendinopathie de la patte d’oie"),
                              ("Face latérale chez un coureur", "Syndrome de la bandelette ilio-tibiale"), ("Tuméfaction devant la rotule", "Bursite prépatellaire"))))
C(Carte("pa-cheville", "361-12", "maladies", "Lésions de la cheville", "multi", 2,
    "Signes de gravité d’une entorse latérale de cheville ?",
    ["Craquement, gonflement immédiat, ecchymose, impossibilité d’appui"],
    ["Ligament talo-fibulaire antérieur", "Tendon d’Achille en diagnostic différentiel"],
    "Gravité",
    "Deux présentations principales : entorse latérale (ligament talo-fibulaire antérieur puis calcanéo-fibulaire) et tendinopathie ou rupture du tendon d’Achille. Gravité d’une entorse : craquement, sensation de déboîtement, gonflement immédiat en œuf de pigeon, ecchymose, appui impossible, laxité.",
    SFMU, saisie=multiple("+Craquement", "+Œdème immédiat en œuf de pigeon", "+Ecchymose", "+Appui impossible", "Douleur apparue progressivement sans traumatisme", "Absence d’œdème")))
C(Carte("pa-achille", "361-12", "signes", "Rupture du tendon d’Achille", "single", 2,
    "Test confirmant cliniquement une rupture du tendon d’Achille ?",
    ["Test de Thompson"],
    ["Pas de flexion plantaire à la pression du mollet", "Coup de fouet"],
    "Manœuvre du mollet",
    "Rupture du tendon d’Achille : sensation de coup de fouet, encoche palpable, test de Thompson positif (absence de flexion plantaire à la compression du mollet) ; la flexion plantaire active reste parfois possible (fléchisseurs accessoires).",
    SFMU, saisie=unique("+Test de Thompson", "Signe de Lachman", "Manœuvre de Jobe", "Tiroir antérieur de cheville")))
C(Carte("pa-coiffe-img", "361-13", "imagerie", "Imagerie d’une tendinopathie de la coiffe", "multi", 2,
    "Imagerie de première intention d’une épaule douloureuse chronique ?",
    ["Radiographies standard, puis échographie"],
    ["Calcifications, signes indirects de rupture", "Bilan préopératoire"],
    "Premier examen",
    "Première intention : radiographies de l’épaule (face en 3 rotations, profil de coiffe) pour rechercher calcifications, arthrose et signes indirects de rupture (ascension de la tête humérale, pincement sous-acromial) ; échographie pour les tendons. IRM ou arthroscanner si chirurgie envisagée.",
    HAS_EP, saisie=multiple("+Radiographies de face en trois rotations", "+Échographie", "+IRM si chirurgie envisagée", "IRM d’emblée", "Scintigraphie osseuse")))
C(Carte("pa-capsulite", "361-14", "imagerie", "Imagerie de la capsulite rétractile", "truefalse", 3,
    "Vrai ou faux sur la capsulite rétractile",
    ["Diagnostic clinique ; radiographies normales"],
    ["Raideur globale", "Diabète, hyperthyroïdie"],
    "Clinique",
    "Capsulite rétractile : limitation active et passive des amplitudes, surtout de la rotation externe ; diagnostic clinique. Les radiographies, normales, servent à éliminer une arthrose ou une luxation postérieure méconnue. Terrain : diabète, dysthyroïdie, post-traumatique, SDRC.",
    COFER, saisie=vrai_faux("V Les radiographies sont normales | Les radiographies montrent une rupture de coiffe", "V La rotation externe passive est limitée | La rotation externe passive est conservée", "F L’IRM est indispensable au diagnostic | L’IRM n’est pas nécessaire au diagnostic",
                            "V Le diabète est un facteur favorisant | Le diabète est un facteur protecteur")))
C(Carte("pa-genou-img", "361-15", "imagerie", "Imagerie d’un genou traumatique", "multi", 3,
    "Imagerie d’un traumatisme du genou : éléments justes ?",
    ["Radiographies si critères d’Ottawa, IRM si lésion ligamentaire ou méniscale"],
    ["Arrachement latéral", "Pas d’IRM systématique"],
    "Genou",
    "Radiographies (face, profil, défilé fémoro-patellaire) selon les critères d’Ottawa du genou pour éliminer une fracture ; une fracture de Segond (arrachement du plateau tibial latéral) signe une rupture du LCA. IRM si suspicion de lésion ligamentaire ou méniscale avec décision thérapeutique en jeu.",
    SOFCOT, saisie=multiple("+Radiographies selon les critères d’Ottawa", "+IRM si suspicion de rupture du LCA", "+Fracture de Segond évocatrice du LCA", "Scanner systématique", "IRM avant l’examen clinique")))
C(Carte("pa-ottawa", "361-16", "imagerie", "Règles d’Ottawa de la cheville", "multi", 1,
    "Critères d’Ottawa imposant une radiographie de cheville ?",
    ["Appui impossible, douleur osseuse malléolaire postérieure, base du 5e métatarsien, naviculaire"],
    ["Éviter les radiographies inutiles", "Avant 55 ans"],
    "Ottawa",
    "Radiographie si : appui impossible (4 pas) immédiatement et aux urgences, ou douleur à la palpation du bord postérieur ou de la pointe d’une malléole (6 derniers cm), de la base du 5e métatarsien ou du naviculaire.",
    OTTAWA, saisie=multiple("+Appui impossible sur quatre pas", "+Douleur à la pointe de la malléole latérale", "+Douleur de la base du 5e métatarsien", "+Douleur du naviculaire", "Ecchymose isolée", "Âge supérieur à 35 ans")))
C(Carte("pa-entorse-radio", "361-17", "imagerie", "Radiographie d’une entorse grave", "multi", 3,
    "Signes radiographiques d’une entorse grave de cheville ?",
    ["Arrachement osseux malléolaire, bâillement tibio-talien"],
    ["Radiographie de face et profil", "Syndesmose"],
    "Os",
    "Une entorse grave peut montrer un arrachement osseux (pointe de la malléole latérale, talus), un bâillement tibio-talien latéral ou un diastasis tibio-fibulaire ; l’absence de fracture malléolaire doit être vérifiée.",
    SFMU, saisie=multiple("+Arrachement de la pointe de la malléole latérale", "+Bâillement tibio-talien", "+Diastasis tibio-fibulaire", "Ostéolyse en carte de géographie", "Fracture du calcanéus systématique")))
C(Carte("pa-luxation-img", "361-18", "imagerie", "Imagerie d’une luxation de l’épaule", "truefalse", 2,
    "Vrai ou faux sur l’imagerie d’une luxation antérieure de l’épaule",
    ["Radiographie avant et après réduction"],
    ["Face et profil de Lamy", "Fracture du col huméral"],
    "Avant réduction",
    "Radiographies de face et de profil (Lamy) avant réduction, pour confirmer la luxation et éliminer une fracture (notamment du col huméral qui contre-indique la réduction simple), puis après réduction pour vérifier le résultat. Scanner ou IRM à distance si récidive.",
    SOFCOT, saisie=vrai_faux("V Une radiographie précède la réduction | La réduction se fait sans radiographie préalable", "V Une radiographie de contrôle suit la réduction | La réduction n’est pas suivie d’une radiographie", "F Le scanner est l’examen de première intention | La radiographie est l’examen de première intention",
                             "V Une fracture du col huméral modifie la prise en charge | Une fracture du col huméral ne change rien à la prise en charge")))
C(Carte("pa-luxation-radio", "361-19", "imagerie", "Radiographie de luxation antéro-interne", "single", 3,
    "Position de la tête humérale sur la radiographie d’une luxation antéro-interne ?",
    ["En dedans et en bas, sous la coracoïde"],
    ["Glène vide", "Encoche de Hill-Sachs"],
    "Sous-coracoïdienne",
    "Sur la radiographie de face, la tête humérale est déplacée en dedans et en bas de la glène, en position sous-coracoïdienne ; la glène est vide. Rechercher une encoche de Hill-Sachs ou une fracture associée.",
    SOFCOT, saisie=unique("+En dedans et en bas, sous la coracoïde", "En dehors de la glène", "En arrière, signe de la glène vide en rotation interne", "En haut, sous l’acromion")))

LOT.combos += [
    ("Épaule", ["pa-epaule-4", "pa-coiffe-diag", "pa-coiffe-img", "pa-luxation", "pa-luxation-compl"]),
    ("Genou et cheville", ["pa-genou-lca", "pa-menisque", "pa-ottawa", "pa-cheville", "pa-achille"]),
]

# --- variantes 2026-12 ---
C(Carte("pa-v-tendon", "361-05", "signes", "Clinique d’une tendinopathie", "truefalse", 5,
    "Examen d’une tendinopathie : vrai ou faux ?",
    ["Douleur contrariée, étirement, palpation"],
    ["Résistance", "Allongement", "Doigt"],
    "Triade",
    "Tendinopathie : douleur à la contraction contrariée, à l’étirement passif et à la palpation du tendon ; amplitudes passives conservées (contrairement à la capsulite rétractile de l’épaule).",
    COFER, saisie=vrai_faux("V La contraction contrariée réveille la douleur | La contraction contrariée soulage la douleur",
                            "V L’étirement passif est douloureux | L’étirement passif est indolore",
                            "F L’amplitude passive est réduite dans une tendinopathie | L’amplitude passive est conservée dans une tendinopathie")))
C(Carte("pa-v-echo", "361-13", "imagerie", "Imagerie d’une tendinopathie", "single", 6,
    "Épaule douloureuse chronique, radiographies normales. Imagerie suivante ?",
    ["Échographie"],
    ["Coiffe", "Dynamique", "Opérateur"],
    "Deuxième temps",
    "Tendinopathie de la coiffe : radiographies standard (calcifications, ascension de la tête humérale, arthrose) puis échographie (rupture, tendinopathie, bursite) si persistance ou suspicion de rupture ; IRM ou arthroscanner en bilan préchirurgical.",
    HAS_EP, saisie=unique("+Échographie", "IRM injectée d’emblée", "Scanner", "Scintigraphie")))
C(Carte("pa-v-ottawa", "361-16", "imagerie", "Règles d’Ottawa", "single", 6,
    "Entorse de cheville, appui possible, aucune douleur osseuse. Radiographie ?",
    ["Non indiquée"],
    ["Règles", "Malléoles", "Quatre pas"],
    "Critères négatifs",
    "Radiographie de cheville selon les règles d’Ottawa : impossibilité de faire 4 pas, douleur à la palpation du bord postérieur ou de la pointe d’une malléole, de la base du 5e métatarsien ou de l’os naviculaire, âge > 55 ans selon certaines versions. En leur absence : pas de radiographie.",
    OTTAWA, saisie=unique("+Non indiquée", "Indiquée de face et profil", "Scanner d’emblée", "IRM à J2")))
C(Carte("pa-v-def", "361-01", "maladies", "Définitions péri-articulaires", "single", 6,
    "Atteinte de l’insertion osseuse d’un tendon ou d’un ligament ?",
    ["Enthésopathie"],
    ["Insertion", "Os", "Jonction"],
    "Point d’ancrage",
    "Tendinopathie : atteinte du corps du tendon. Ténosynovite : atteinte de la gaine synoviale. Bursopathie : atteinte d’une bourse séreuse. Enthésopathie : atteinte de l’insertion osseuse du tendon, du ligament ou de la capsule (enthèse).",
    COFER, saisie=unique("+Enthésopathie", "Bursopathie", "Ténosynovite", "Tendinopathie")))
C(Carte("pa-w-tend-sig", "361-05", "signes", "Tendinopathie", "single", 6,
    "Triade clinique d’une tendinopathie ?",
    ["Douleur palpation, étirement, contraction contrariée"],
    ["Tendon", "Examen", "Trois manœuvres"],
    "Sémiologie",
    "Tendinopathie : douleur reproduite par la palpation du tendon, l’étirement passif et la contraction contre résistance. Mobilité passive conservée (≠ atteinte articulaire).",
    COFER, saisie=unique("+Douleur palpation, étirement, contraction contrariée", "Raideur passive globale", "Épanchement articulaire", "Raideur articulaire passive dans les trois plans de l’espace")))
C(Carte("pa-w-tend-img", "361-13", "imagerie", "Imagerie d’une tendinopathie", "single", 6,
    "Tendinopathie de coiffe récente : intérêt de la radiographie standard ?",
    ["Rechercher une calcification"],
    ["Face", "Épaule", "Première intention"],
    "But du cliché",
    "Épaule douloureuse : radiographies standard (face en 3 rotations, profil) en première intention pour rechercher calcifications, arthrose, ascension de la tête humérale ; échographie si doute sur une rupture ; IRM ou arthroscanner avant chirurgie.",
    HAS_EP, saisie=unique("+Rechercher une calcification", "Voir le tendon rompu", "Mesurer l’épanchement", "Affirmer l’inflammation tendineuse")))
C(Carte("pa-w-chev-img", "361-16", "imagerie", "Imagerie de la cheville", "single", 6,
    "Entorse de cheville : critère d’Ottawa imposant une radiographie ?",
    ["Appui impossible 4 pas"],
    ["Marche", "Urgences", "Malléole"],
    "Critère fonctionnel",
    "Règles d’Ottawa : radiographie si âge > 55 ans, impossibilité de faire 4 pas en appui, douleur à la palpation du bord postérieur ou de la pointe d’une malléole (6 cm distaux), de la base du 5e métatarsien ou de l’os naviculaire.",
    OTTAWA, saisie=unique("+Appui impossible 4 pas", "Œdème latéral", "Ecchymose", "Douleur de la face antérieure du ligament talo-fibulaire")))
C(Carte("pa-w-def-burs", "361-01", "maladies", "Définitions", "single", 6,
    "Bursopathie : définition ?",
    ["Atteinte d’une bourse séreuse"],
    ["Coussinet", "Glissement", "Olécrane"],
    "Structure de glissement",
    "Tendinopathie : atteinte du tendon. Bursopathie : atteinte d’une bourse séreuse (structure de glissement, par exemple prérotulienne, olécranienne). Enthésopathie : atteinte de l’insertion osseuse d’un tendon ou d’un ligament.",
    COFER, saisie=unique("+Atteinte d’une bourse séreuse", "Atteinte de la synoviale", "Atteinte du cartilage", "Atteinte de l’insertion osseuse d’un tendon")))
C(Carte("pa-w-burs-urg", "361-04", "prises-en-charge", "Bursite", "single", 6,
    "Bursite olécranienne rouge fébrile : geste diagnostique urgent ?",
    ["Ponction de la bourse"],
    ["Liquide", "Culture", "Staphylocoque"],
    "Éliminer une infection",
    "Bursite septique (olécrane, prérotulienne) : urgence ; ponction pour examen direct et culture (Staphylococcus aureus le plus souvent), antibiothérapie antistaphylococcique, drainage chirurgical si abcès.",
    COFER, saisie=unique("+Ponction de la bourse", "IRM du coude", "Infiltration de corticoïde", "Radiographie du coude puis réévaluation à J7")))
C(Carte("pa-w-burs-germ", "361-04", "germes", "Bursite", "single", 6,
    "Germe le plus fréquent d’une bursite septique ?",
    ["Staphylococcus aureus"],
    ["Peau", "Cocci Gram positif", "Plaie"],
    "Porte d’entrée cutanée",
    "Bursite septique : inoculation cutanée (plaie, microtraumatismes) ; Staphylococcus aureus dans ≈ 80 % des cas, puis streptocoques. Traitement antistaphylococcique et évacuation.",
    COFER, saisie=unique("+Staphylococcus aureus", "Escherichia coli", "Pseudomonas", "Mycobacterium tuberculosis")))
C(Carte("pa-w-coiffe-urg", "361-07", "prises-en-charge", "Coiffe des rotateurs", "single", 6,
    "Sujet jeune, chute, élévation active impossible : conduite ?",
    ["Imagerie rapide pour réparation"],
    ["Rupture aiguë", "Chirurgie", "Délai"],
    "Urgence relative",
    "Épaule pseudo-paralytique après traumatisme chez le sujet jeune : rupture aiguë de la coiffe, imagerie rapide (échographie ou IRM) pour réparation chirurgicale précoce. Épaule hyperalgique : calcification en migration (bursite microcristalline).",
    HAS_EP, saisie=unique("+Imagerie rapide pour réparation", "Repos et réévaluation à 3 mois", "Infiltration", "Kinésithérapie isolée pendant six mois")))
C(Carte("pa-w-coiffe-hyp", "361-07", "signes", "Coiffe des rotateurs", "single", 6,
    "Épaule hyperalgique brutale, insomniante : cause la plus fréquente ?",
    ["Migration d’une calcification"],
    ["Bursite", "Microcristaux", "Radiographie"],
    "Urgence douloureuse",
    "Épaule hyperalgique : douleur brutale, intense, insomniante, mobilité impossible ; souvent migration d’une calcification tendineuse dans la bourse sous-acromiale. Traitement : antalgiques, AINS, glace, ± infiltration ; éliminer une arthrite septique.",
    COFER, saisie=unique("+Migration d’une calcification", "Rupture transfixiante", "Capsulite rétractile", "Arthrose gléno-humérale centrée")))
C(Carte("pa-w-lux-ac", "361-06", "signes", "Luxation acromio-claviculaire", "single", 6,
    "Signe clinique d’une luxation acromio-claviculaire ?",
    ["Touche de piano"],
    ["Clavicule", "Saillie", "Chute sur le moignon"],
    "Signe pathognomonique",
    "Luxation acromio-claviculaire (chute sur le moignon de l’épaule) : saillie de l’extrémité latérale de la clavicule, signe de la touche de piano. Luxation gléno-humérale antérieure : signe de l’épaulette, coup de hache externe, rechercher une atteinte du nerf axillaire.",
    SOFCOT, saisie=unique("+Touche de piano", "Épaulette", "Coup de hache", "Signe de la gouttière sur le bord latéral")))
C(Carte("pa-w-genou-lca", "361-10", "signes", "Genou", "single", 6,
    "Test clinique de référence d’une rupture du LCA ?",
    ["Test de Lachman"],
    ["Tiroir antérieur", "Flexion à 20°", "Arrêt dur"],
    "Laxité antérieure",
    "Rupture du ligament croisé antérieur : craquement, hémarthrose précoce, test de Lachman (tiroir antérieur à 20° de flexion) avec arrêt mou, ressaut rotatoire. Lésion méniscale : blocage, douleur de l’interligne, test de McMurray.",
    SOFCOT, saisie=unique("+Test de Lachman", "Test de McMurray", "Signe du glaçon", "Test de Thompson au niveau du mollet")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("pa-y-co1", "361-07", "signes", "Épaule pseudo-paralytique", "match", 5,
    "Associez le tableau d’épaule à son diagnostic.",
    ["Actif impossible, passif normal : rupture de coiffe", "Actif et passif limités : capsulite rétractile", "Hyperalgie brutale : calcification migrée"],
    ["Mobilité", "Passive", "Calcium"],
    "Examen",
    "Une impossibilité d’élévation active avec amplitude passive conservée (épaule pseudo-paralytique) évoque une rupture de coiffe ; une limitation active et passive évoque une capsulite rétractile ; une épaule hyperalgique est souvent due à la migration d’une calcification dans la bourse sous-acromiale.",
    COFER, saisie=appariement(("Élévation active impossible, passive normale", "Rupture de coiffe"), ("Limitation active et passive", "Capsulite rétractile"), ("Douleur brutale insomniante", "Migration d’une calcification"))))
C(Carte("pa-y-co2", "361-07", "prises-en-charge", "Épaule hyperalgique", "truefalse", 5,
    "Épaule hyperalgique : vrai ou faux ?",
    ["Vrai"],
    ["Fièvre", "Ponction", "Antalgie"],
    "Urgence",
    "Épaule hyperalgique : soulager vite (antalgiques, AINS, ponction-lavage ou infiltration), et éliminer une arthrite septique devant une fièvre ou un terrain à risque.",
    COFER, saisie=vrai_faux("V Une arthrite septique doit être éliminée | Une arthrite septique ne touche pas l’épaule",
                         "V Une ponction-lavage peut soulager | La ponction est contre-indiquée",
                         "V L’objectif est de soulager vite | L’objectif est d’attendre la résolution spontanée")))
C(Carte("pa-y-co3", "361-07", "prises-en-charge", "Rupture traumatique de coiffe", "single", 5,
    "Rupture traumatique de coiffe chez un sujet actif : délai de l’avis chirurgical ?",
    ["Précoce"],
    ["Réparation", "Rétraction", "Imagerie"],
    "Réparation",
    "Rupture traumatique de coiffe chez le sujet actif : imagerie rapide et avis chirurgical précoce, avant rétraction et dégénérescence musculaire.",
    SOFCOT, saisie=unique("+Précoce", "Après 1 an de rééducation", "Seulement si récidive", "Après 6 mois d’infiltrations")))
C(Carte("pa-y-bu1", "361-04", "prises-en-charge", "Bursite septique", "truefalse", 4,
    "Bursite septique : vrai ou faux ?",
    ["Vrai"],
    ["Infiltration", "Chirurgie", "Ponction"],
    "Traitement",
    "Bursite septique : tuméfaction rouge, très douloureuse ; ponction pour examen bactériologique (examen direct, culture) ; antibiothérapie antistaphylococcique, immobilisation relative, drainage chirurgical si abcès. L’infiltration de corticoïde est contre-indiquée.",
    COFER, saisie=vrai_faux("V L’infiltration de corticoïde est contre-indiquée | L’infiltration de corticoïde est le traitement de choix",
                         "V Un drainage chirurgical se discute si abcès | Le drainage chirurgical est inutile en cas d’abcès",
                         "V La ponction permet l’examen bactériologique | La ponction est contre-indiquée")))
C(Carte("pa-y-bu2", "361-04", "germes", "Germes des bursites", "order", 5,
    "Bursite septique : germes par fréquence décroissante ?",
    ["Staphylococcus aureus", "Streptocoques", "Autres germes"],
    ["Peau", "Fréquence", "Porte d’entrée"],
    "Germes",
    "Germe habituel : Staphylococcus aureus, puis streptocoques ; la porte d’entrée est souvent cutanée.",
    COFER, saisie=ordre("Staphylococcus aureus", "Streptocoques", "Autres germes")))
C(Carte("pa-y-bu3", "361-04", "maladies", "Bursite microcristalline", "single", 5,
    "Bursite olécranienne inflammatoire chez un goutteux, ponction stérile : diagnostic ?",
    ["Bursite microcristalline"],
    ["Urate", "Cristaux", "Stérile"],
    "Différentiel",
    "Diagnostics différentiels de la bursite septique : bursite microcristalline (goutte), bursite mécanique ; la ponction tranche (cristaux, culture).",
    COFER, saisie=unique("+Bursite microcristalline", "Bursite septique décapitée", "Arthrite septique du coude", "Épicondylite latérale")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("pa-z-lu1", "361-06", "signes", "Luxation antérieure", "match", 5,
    "Associez le signe à la luxation correspondante.",
    ["Épaulette et coup de hache externe : gléno-humérale antérieure", "Touche de piano : acromio-claviculaire"],
    ["Deltoïde", "Clavicule", "Saillie"],
    "Sémiologie",
    "Luxation gléno-humérale antérieure : bras en abduction-rotation externe, signe de l’épaulette, coup de hache externe, tête palpable sous la coracoïde. Luxation acromio-claviculaire : saillie de l’extrémité latérale de la clavicule, touche de piano.",
    SOFCOT, saisie=appariement(("Signe de l’épaulette", "Luxation gléno-humérale antérieure"), ("Touche de piano", "Luxation acromio-claviculaire"), ("Tête humérale sous la coracoïde", "Luxation antéro-interne"))))
C(Carte("pa-z-lu2", "361-06", "imagerie", "Lésion associée", "single", 6,
    "Luxation antérieure de l’épaule : encoche de la tête humérale à la radiographie ?",
    ["Encoche de Hill-Sachs"],
    ["Tête", "Postérolatérale", "Impaction"],
    "Radiographie",
    "L’encoche de Hill-Sachs est une impaction postérolatérale de la tête humérale contre le rebord glénoïdien antérieur, fréquente après luxation antérieure ; la lésion de Bankart touche le bourrelet glénoïdien.",
    SOFCOT, saisie=unique("+Encoche de Hill-Sachs", "Fracture de Monteggia", "Fracture de Pouteau-Colles", "Fracture de Maisonneuve")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("pa-u-lca1", "361-10", "signes", "Rupture du LCA", "single", 5,
    "Entorse du genou, ressaut rotatoire positif : lésion ligamentaire ?",
    ["Rupture du LCA"],
    ["Pivot", "Instabilité", "Dérobement"],
    "Pivot central",
    "Rupture du ligament croisé antérieur : craquement, gonflement rapide (hémarthrose), dérobement ; test de Lachman (tiroir antérieur à 20° de flexion) le plus sensible, ressaut rotatoire ; lésions méniscales associées fréquentes.",
    COFER, saisie=unique("+Rupture du LCA", "Rupture du LCP", "Lésion isolée du LLI", "Fissure méniscale externe")))
C(Carte("pa-u-men", "361-10", "maladies", "Lésion méniscale", "truefalse", 5,
    "Lésions méniscales : vrai ou faux ?",
    ["Traumatique jeune, dégénérative après 40 ans"],
    ["Âge", "Blocage", "Interligne"],
    "Ménisques",
    "Les lésions méniscales sont traumatiques chez le sujet jeune (souvent associées à une rupture du LCA) et dégénératives chez le sujet de plus de 40 ans ; douleur de l’interligne, blocage, hydarthrose.",
    COFER, saisie=vrai_faux("V Elles sont souvent dégénératives après 40 ans | Elles sont exceptionnelles après 40 ans",
                           "V Elles s’associent souvent à une rupture du LCA | Elles ne s’associent pas aux ruptures du LCA",
                           "V Un blocage du genou est évocateur | Un blocage du genou écarte une lésion méniscale")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("pa-s-img1", "361-16", "imagerie", "Ottawa : zone osseuse", "single", 5,
    "Règles d’Ottawa : zone de palpation malléolaire ?",
    ["6 derniers cm du bord postérieur"],
    ["Malléole", "Pointe", "Palpation"],
    "Ottawa",
    "Radiographie de cheville selon les règles d’Ottawa : impossibilité de faire 4 pas, douleur à la palpation du bord postérieur ou de la pointe des malléoles sur les 6 derniers cm, de la base du 5e métatarsien ou du naviculaire ; âge > 55 ans selon certaines versions.",
    OTTAWA, saisie=unique("+6 derniers cm du bord postérieur", "Face antérieure du tibia", "Talon", "Insertion du tendon d’Achille sur le calcanéus")))
C(Carte("pa-s-img2", "361-16", "imagerie", "Ottawa : pied", "single", 5,
    "Entorse de cheville : point osseux du pied imposant une radiographie ?",
    ["Base du 5e métatarsien"],
    ["Ottawa", "Pied", "Palpation"],
    "Ottawa",
    "Règles d’Ottawa du pied : douleur à la palpation de la base du 5e métatarsien ou du naviculaire, ou appui impossible.",
    OTTAWA, saisie=unique("+Base du 5e métatarsien", "Talon", "Gros orteil", "Face plantaire de l’avant-pied")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("pa-j-img1", "361-13", "imagerie", "Ascension humérale", "single", 6,
    "Radiographie d’épaule : signe indirect de rupture massive de coiffe ?",
    ["Ascension de la tête humérale"],
    ["Pincement", "Sous-acromial", "Espace"],
    "Signe",
    "Épaule douloureuse : radiographies standard en première intention (calcifications, arthrose, ascension de la tête humérale témoignant d’une rupture massive de la coiffe), échographie si doute sur une rupture ; arthroscanner ou IRM en vue d’une chirurgie.",
    COFER, saisie=unique("+Ascension de la tête humérale", "Calcification du sus-épineux", "Luxation antérieure", "Fracture du trochiter déplacée")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("pa-h-ten1", "361-05", "signes", "Tendinopathie vs capsulite", "single", 5,
    "Épaule douloureuse avec mobilité passive conservée, douleur à l’abduction contrariée : diagnostic ?",
    ["Tendinopathie de la coiffe"],
    ["Passif", "Contre résistance"],
    "Diagnostic",
    "Tendinopathie : douleur à la palpation, à l’étirement passif et à la contraction contre résistance, mobilité passive conservée, contrairement à la capsulite rétractile de l’épaule (raideur passive globale).",
    COFER, saisie=unique("+Tendinopathie de la coiffe", "Capsulite rétractile", "Omarthrose évoluée", "Luxation postérieure méconnue de l’épaule")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("pa-g-def1", "361-01", "maladies", "Tendinopathie : définition", "single", 5,
    "Douleur à la mise en tension contrariée d’un tendon : définition ?",
    ["Tendinopathie"],
    ["Contraction", "Étirement"],
    "Terme",
    "Tendinopathie : atteinte du tendon (douleur à la palpation, à la contraction contrariée et à l’étirement) ; bursopathie : bourse séreuse ; enthésopathie : insertion osseuse du tendon ou du ligament.",
    COFER, saisie=unique("+Tendinopathie", "Bursopathie", "Arthropathie", "Enthésopathie")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("pa-e-ach1", "361-12", "signes", "Thompson positif", "single", 4,
    "Test de Thompson positif : signe observé ?",
    ["Absence de flexion plantaire"],
    ["Mollet", "Compression", "Achille"],
    "Signe",
    "Rupture du tendon d’Achille : absence de flexion plantaire à la compression du mollet (Thompson) ; la flexion plantaire active reste parfois possible (fléchisseurs accessoires). Entorse latérale : ligament talo-fibulaire antérieur.",
    SOFCOT, saisie=unique("+Absence de flexion plantaire", "Flexion dorsale", "Douleur malléolaire", "Inversion du pied")))
C(Carte("pa-e-ach2", "361-12", "signes", "Rupture d’Achille : piège", "single", 5,
    "Suspicion de rupture d’Achille, flexion plantaire active conservée : conclusion ?",
    ["Rupture non éliminée"],
    ["Fléchisseurs", "Thompson", "Accessoires"],
    "Conclusion",
    "La flexion plantaire active peut rester possible grâce aux fléchisseurs accessoires : seul le test de Thompson tranche cliniquement.",
    SOFCOT, saisie=unique("+Rupture non éliminée", "Tendon intact", "Entorse certaine", "Fracture probable")))
C(Carte("pa-e-ltfa1", "361-12", "mecanismes", "Entorse latérale : ligament", "single", 3,
    "Entorse latérale de cheville : premier faisceau lésé ?",
    ["Talo-fibulaire antérieur"],
    ["Inversion", "Collatéral", "Malléole"],
    "Faisceau",
    "L’entorse latérale par inversion lèse d’abord le faisceau talo-fibulaire antérieur du ligament collatéral latéral, puis le calcanéo-fibulaire.",
    HAS_EP, saisie=unique("+Talo-fibulaire antérieur", "Deltoïde", "Talo-fibulaire postérieur", "Tibio-fibulaire")))

# --- couverture 2026-12 (vague 12) ---
C(Carte("pa-d-coif1", "361-08", "signes", "Conflit sous-acromial", "single", 4,
    "Tendinopathie de la coiffe : signe d’examen typique ?",
    ["Arc douloureux"],
    ["Abduction", "Sous-acromial"],
    "Signe",
    "Tendinopathie de la coiffe des rotateurs : douleur de l’épaule à l’élévation, douleur nocturne, arc douloureux entre 60 et 120° d’abduction ; manœuvres de conflit sous-acromial (Neer, Hawkins) ; testing : Jobe (sus-épineux), Patte (sous-épineux), Gerber, belly-press (sous-scapulaire). Imagerie : radiographies (calcifications), échographie.",
    COFER, saisie=unique("+Arc douloureux", "Signe de Lasègue positif", "Signe de Tinel au coude", "Abduction totale indolore")))
C(Carte("pa-d-coif2", "361-08", "signes", "Sous-scapulaire", "single", 5,
    "Manœuvre testant le sous-scapulaire ?",
    ["Belly-press"],
    ["Rotation interne", "Gerber"],
    "Testing",
    "Sous-scapulaire : belly-press et lift-off de Gerber ; sus-épineux : Jobe ; sous-épineux : Patte.",
    COFER, saisie=unique("+Belly-press", "Manœuvre de Jobe", "Manœuvre de Patte", "Test de Hawkins")))
C(Carte("pa-d-coif3", "361-08", "signes", "Douleur nocturne", "single", 5,
    "Tendinopathie de la coiffe : horaire douloureux fréquent ?",
    ["Nocturne"],
    ["Décubitus", "Réveil"],
    "Horaire",
    "Douleur nocturne au décubitus sur l’épaule atteinte, fréquente dans la tendinopathie de la coiffe.",
    COFER, saisie=unique("+Nocturne", "Matinale avec dérouillage d’une heure", "Survient surtout à l’effort intense", "Survient au repos en position assise")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("pa-b-ep1", "361-09", "signes", "Épaule gelée", "single", 4,
    "Épaule enraidie en actif et passif, rotation externe surtout : diagnostic ?",
    ["Capsulite rétractile"],
    ["Gelée", "Passive"],
    "Diagnostic",
    "Quatre présentations : épaule douloureuse simple (tendinopathie de la coiffe, mobilités conservées), épaule aiguë hyperalgique (bursite microcristalline, migration de calcification), épaule pseudo-paralytique (rupture transfixiante : limitation active, passif conservé), épaule gelée (capsulite rétractile : limitation active et passive, rotation externe surtout).",
    COFER, saisie=unique("+Capsulite rétractile", "Rupture de la coiffe", "Tendinopathie simple", "Luxation antérieure")))
C(Carte("pa-b-ep2", "361-09", "signes", "Épaule pseudo-paralytique", "single", 4,
    "Élévation active impossible, passive normale : diagnostic ?",
    ["Rupture de coiffe"],
    ["Transfixiante", "Active"],
    "Diagnostic",
    "L’épaule pseudo-paralytique (limitation active avec passif conservé) traduit une rupture transfixiante de la coiffe des rotateurs.",
    COFER, saisie=unique("+Rupture de coiffe", "Capsulite rétractile", "Arthrose gléno-humérale évoluée", "Bursite aiguë")))
C(Carte("pa-b-ep3", "361-09", "signes", "Épaule hyperalgique", "single", 5,
    "Épaule aiguë hyperalgique : cause typique ?",
    ["Bursite microcristalline"],
    ["Calcification", "Hydroxyapatite"],
    "Cause",
    "L’épaule aiguë hyperalgique est liée à une bursite microcristalline par migration d’une calcification (hydroxyapatite) dans la bourse sous-acromiale.",
    SOFCOT, saisie=unique("+Bursite microcristalline", "Rupture de coiffe", "Capsulite rétractile", "Arthrose")))
C(Carte("pa-b-gen1", "361-11", "signes", "Lésions périarticulaires du genou", "multiple", 4,
    "Lésions périarticulaires du genou ?",
    ["Tendinopathie de la patte d’oie", "Syndrome de la bandelette ilio-tibiale", "Bursite prépatellaire", "Kyste poplité"],
    ["Course", "Bourse"],
    "Présentations",
    "Cinq présentations : tendinopathie quadricipitale ou rotulienne (sauteur), tendinopathie de la patte d’oie (face interne), syndrome de la bandelette ilio-tibiale (face externe, coureur, « essuie-glace »), bursite prépatellaire (agenouillement), kyste poplité (Baker).",
    COFER, saisie=multiple("+Tendinopathie de la patte d’oie", "+Syndrome de la bandelette ilio-tibiale", "+Bursite prépatellaire", "+Kyste poplité", "Rupture du LCA", "Fracture de rotule")))
C(Carte("pa-b-gen2", "361-11", "signes", "Bandelette ilio-tibiale", "single", 4,
    "Coureur, douleur externe du genou à la descente : diagnostic ?",
    ["Bandelette ilio-tibiale"],
    ["Essuie-glace", "Course"],
    "Diagnostic",
    "Le syndrome de la bandelette ilio-tibiale (« essuie-glace ») donne une douleur externe du genou chez le coureur, surtout en descente.",
    SOFCOT, saisie=unique("+Bandelette ilio-tibiale", "Patte d’oie", "Tendon rotulien", "Ménisque interne")))
C(Carte("pa-b-gen3", "361-11", "signes", "Bursite prépatellaire", "single", 5,
    "Tuméfaction en avant de la rotule chez un carreleur : diagnostic ?",
    ["Bursite prépatellaire"],
    ["Agenouillement", "Hygroma"],
    "Diagnostic",
    "La bursite prépatellaire (hygroma) est favorisée par l’agenouillement prolongé ; si elle est rouge et chaude, rechercher une infection.",
    COFER, saisie=unique("+Bursite prépatellaire", "Kyste poplité", "Épanchement articulaire", "Tendinopathie quadricipitale")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("pa-m-gen1", "361-15", "imagerie", "Genou : imagerie", "match", 5,
    "Associer lésion du genou et imagerie",
    ["Associer"],
    ["Ottawa", "Ménisque"],
    "Imagerie",
    "Radiographies (face, profil, défilé fémoro-patellaire) selon Ottawa ; fracture de Segond (arrachement du plateau tibial latéral) : rupture du LCA ; IRM si lésion ligamentaire ou méniscale avec décision thérapeutique en jeu ; défilé : luxation de rotule.",
    COFER, saisie=appariement(("Arrachement du plateau tibial latéral", "Fracture de Segond"), ("Instabilité rotulienne", "Défilé fémoro-patellaire"), ("Blocage méniscal", "IRM"))))

# --- couverture 2026-12 (vague 16) ---
C(Carte("pa-r-lux1", "361-18", "imagerie", "Luxation d’épaule : imagerie", "multiple", 4,
    "Luxation antéro-inférieure d’épaule : rôle des radiographies ?",
    ["Confirmer la luxation", "Rechercher une fracture associée", "Contrôler après réduction"],
    ["Col huméral", "Récidive"],
    "Imagerie",
    "Radiographies avant réduction pour confirmer la luxation et rechercher une fracture associée, notamment du col huméral qui contre-indique la réduction simple ; puis après réduction pour vérifier le résultat ; IRM ou arthroscanner à distance si récidive.",
    SOFCOT, saisie=multiple("+Confirmer la luxation", "+Rechercher une fracture associée", "+Contrôler après réduction", "IRM en urgence avant réduction", "Retarder la réduction de 48 h")))
C(Carte("pa-r-lux2", "361-19", "imagerie", "Radiographie de luxation d’épaule", "multiple", 5,
    "Luxation antéro-inférieure : signes radiographiques ?",
    ["Glène vide", "Tête sous la coracoïde", "Encoche de Hill-Sachs"],
    ["Face", "Profil"],
    "Radiographie",
    "Sur la radiographie de face : glène vide, tête humérale en position antéro-inférieure sous la coracoïde ; profil de Lamy ; rechercher une encoche de Hill-Sachs (tête humérale) et une fracture associée (trochiter, col).",
    SOFCOT, saisie=multiple("+Glène vide", "+Tête sous la coracoïde", "+Encoche de Hill-Sachs", "Signe de l’ampoule électrique", "Tête au-dessus de l’acromion")))
C(Carte("pa-r-che1", "361-17", "imagerie", "Entorse grave de cheville : radiographie", "single", 4,
    "Entorse grave de cheville : objectif de la radiographie ?",
    ["Éliminer une fracture"],
    ["Ottawa", "Malléole"],
    "Radiographie",
    "Radiographie selon les critères d’Ottawa : l’absence de fracture malléolaire doit être vérifiée ; un arrachement osseux est possible ; la radiographie ne visualise pas les ligaments.",
    OTTAWA, saisie=unique("+Éliminer une fracture", "Voir la rupture ligamentaire", "Mesurer l’œdème", "Classer l’entorse")))

# --- couverture 2026-12 (vague 17) ---
C(Carte("pa-t-cap1", "361-14", "imagerie", "Imagerie de la capsulite", "truefalse", 4,
    "Capsulite : radiographies et type de limitation ?",
    ["Évaluer"],
    ["Clinique", "Radiographies"],
    "Imagerie",
    "Capsulite rétractile : diagnostic clinique (limitation active et passive, surtout rotation externe) ; terrain : diabète, dysthyroïdie, post-traumatique ou postopératoire. Radiographies standard normales : elles servent à éliminer une arthrose, une calcification ou une luxation postérieure méconnue. Arthrographie non nécessaire.",
    COFER, saisie=vrai_faux("V Radiographies normales | Radiographies montrant un pincement", "V Limitation active et passive | Limitation active, passive libre", "V Éliminer une luxation postérieure | Luxation postérieure sans intérêt")))
C(Carte("pa-t-cap2", "361-14", "etiologies", "Terrain de la capsulite", "multiple", 4,
    "Capsulite rétractile : terrain favorisant ?",
    ["Diabète", "Dysthyroïdie", "Post-traumatique"],
    ["Algodystrophie", "Rotation"],
    "Terrain",
    "Terrain : diabète, dysthyroïdie, traumatisme ou chirurgie de l’épaule, immobilisation, certains médicaments.",
    COFER, saisie=multiple("+Diabète", "+Dysthyroïdie", "+Post-traumatique", "Asthme", "Psoriasis")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("pa-o-ten1", "361-02", "etiologies", "Tendinopathies : facteurs favorisants", "multiple", 3,
    "Tendinopathies : facteurs favorisants ?",
    ["Erreurs d’entraînement", "Fluoroquinolones", "Corticoïdes", "Hyperuricémie"],
    ["Surcharge", "Médicaments"],
    "Facteurs",
    "Facteurs : surcharge mécanique et erreurs d’entraînement, matériel inadapté, âge, médicaments (fluoroquinolones, surtout au tendon d’Achille ; corticoïdes ; statines), maladies métaboliques (hyperuricémie, diabète, hypercholestérolémie familiale), rhumatismes inflammatoires.",
    COFER, saisie=multiple("+Erreurs d’entraînement", "+Fluoroquinolones", "+Corticoïdes", "+Hyperuricémie", "Vitamine C", "Paracétamol")))
C(Carte("pa-o-bur1", "361-03", "etiologies", "Bursites : facteurs", "multiple", 3,
    "Bursite : facteurs favorisants ?",
    ["Appui prolongé", "Excoriation cutanée", "Goutte", "Polyarthrite rhumatoïde"],
    ["Bourse", "Infection"],
    "Bursopathie",
    "Bursites mécaniques par appui ou frottement répété (genou du carreleur : bursite prérotulienne ; olécrâne) ; infection après excoriation cutanée (staphylocoque doré) ; microcristaux (goutte) ; rhumatismes inflammatoires.",
    SOFCOT, saisie=multiple("+Appui prolongé", "+Excoriation cutanée", "+Goutte", "+Polyarthrite rhumatoïde", "Hypothyroïdie", "Asthme")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("pa-p-lux1", "361-06", "complications", "Luxation antérieure de l’épaule", "multiple", 3,
    "Luxation gléno-humérale antérieure : complications à rechercher ?",
    ["Atteinte du nerf axillaire", "Lésion vasculaire", "Fracture associée", "Lésion de Bankart"],
    ["Épaule", "Traumatisme"],
    "Complications",
    "Rechercher avant réduction : atteinte du nerf axillaire (déficit du deltoïde, hypoesthésie du moignon), lésion vasculaire, fracture associée (trochiter, Bankart osseux) ; la lésion de Bankart touche le bourrelet glénoïdien et favorise les récidives.",
    SOFCOT, saisie=multiple("+Atteinte du nerf axillaire", "+Lésion vasculaire", "+Fracture associée", "+Lésion de Bankart", "Rupture du tendon d’Achille", "Syndrome du canal carpien")))
C(Carte("pa-p-lux2", "361-06", "signes", "Disjonction acromio-claviculaire", "unique", 3,
    "Chute sur le moignon, saillie de l’extrémité latérale de la clavicule : diagnostic ?",
    ["Disjonction acromio-claviculaire"],
    ["Épaule", "Clavicule"],
    "Diagnostic",
    "La disjonction acromio-claviculaire donne une saillie de l’extrémité latérale de la clavicule (touche de piano) ; classée en stades de gravité selon le déplacement.",
    COFER, saisie=unique("+Disjonction acromio-claviculaire", "Luxation postérieure de l’épaule", "Fracture du col huméral", "Rupture de la coiffe")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("pa-n2-ten1", "361-05", "signes", "Tendinopathie ou capsulite", "match", 3,
    "Signe d’examen de l’épaule et diagnostic : appariez.",
    ["Appariement"],
    ["Épaule", "Mobilité"],
    "Examen",
    "Tendinopathie : douleur à la contraction contre résistance et à l’étirement, mobilité passive conservée. Capsulite rétractile : raideur passive globale (rotation externe surtout). Arthrose ou arthrite : atteinte articulaire avec limitation passive et douleur à la mobilisation.",
    COFER, saisie=appariement(("Douleur contre résistance", "Tendinopathie"), ("Raideur passive globale", "Capsulite rétractile"), ("Craquements et limitation passive", "Omarthrose"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("pa-q2-img1", "361-13", "imagerie", "Imagerie de l’épaule douloureuse", "truefalse", 3,
    "Épaule douloureuse : imagerie de première intention, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Épaule", "Imagerie"],
    "Première intention",
    "Radiographies de l’épaule de face (rotations) et profil de coiffe : calcifications, arthrose, signes indirects de rupture (pincement sous-acromial, ascension de la tête humérale). Échographie si doute sur une rupture de coiffe ou tendinopathie résistante ; IRM ou arthroscanner en préopératoire.",
    COFER, saisie=vrai_faux("V Radiographies en premier | IRM en premier", "V Pincement sous-acromial : rupture probable | Pincement sous-acromial : capsulite", "V Échographie si doute sur une rupture | Échographie inutile pour la coiffe")))

# --- couverture 2026-12 (vague 26) ---

# --- couverture 2026-12 (vague 28) ---
C(Carte("pa-u2-coi1", "361-08", "signes", "Tendinopathie de la coiffe", "multiple", 2,
    "Tendinopathie de la coiffe des rotateurs : éléments du diagnostic ?",
    ["Douleur nocturne au décubitus sur l’épaule atteinte", "Arc douloureux entre 60° et 120° d’abduction", "Manœuvres de conflit sous-acromial positives", "Échographie ou radiographies si imagerie", "Limitation passive globale de l’épaule"],
    ["Épaule", "Rotateurs"],
    "Examen",
    "Tendinopathie de la coiffe des rotateurs : douleur de l’épaule à l’élévation, arc douloureux entre 60° et 120° d’abduction, douleur nocturne au décubitus sur l’épaule atteinte, manœuvres de conflit sous-acromial (Neer, Hawkins) et testing des tendons (Jobe). Mobilité passive conservée (une raideur passive évoque une capsulite). Imagerie : radiographies, échographie.",
    COFER, saisie=multiple("+Douleur nocturne au décubitus sur l’épaule atteinte", "+Arc douloureux entre 60° et 120° d’abduction", "+Manœuvres de conflit sous-acromial positives", "+Échographie ou radiographies si imagerie", "Limitation passive globale de l’épaule", "Ponction articulaire systématique")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("pa-w2-ach1", "361-12", "signes", "Rupture du tendon d’Achille", "unique", 2,
    "Rupture du tendon d’Achille : signe clé ?",
    ["Test de Thompson positif"],
    ["Cheville", "Mollet"],
    "Coup de fouet",
    "Rupture du tendon d’Achille : sensation de coup de fouet, test de Thompson positif (absence de flexion plantaire à la pression du mollet), encoche palpable. La flexion plantaire active peut rester possible grâce aux fléchisseurs accessoires.",
    SOFCOT, saisie=unique("+Test de Thompson positif", "Tiroir antérieur", "Signe de Lasègue", "Douleur au bord postérieur de la malléole")))
C(Carte("pa-w2-epa1", "361-09", "maladies", "Présentations périarticulaires de l’épaule", "multiple", 2,
    "Épaule : présentations périarticulaires ?",
    ["Rupture de la coiffe", "Capsulite rétractile", "Tendinopathie calcifiante"],
    ["Épaule", "Mobilité"],
    "Tableaux",
    "Quatre présentations : tendinopathie simple (mobilités conservées, douleur), rupture transfixiante de la coiffe des rotateurs (limitation active avec passif conservé), capsulite rétractile (limitation active et passive, rotation externe surtout), bursite ou tendinopathie calcifiante (calcification dans la bourse sous-acromiale).",
    SOFCOT, saisie=multiple("+Rupture de la coiffe", "+Capsulite rétractile", "+Tendinopathie calcifiante", "Arthrite septique", "Fracture du col huméral")))
C(Carte("pa-w2-epa2", "361-09", "signes", "Examen de l’épaule douloureuse", "truefalse", 3,
    "Épaule douloureuse : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Épaule", "Mobilité"],
    "Passif",
    "Rupture de coiffe : limitation active avec passif conservé. Capsulite rétractile : limitation active et passive, rotation externe surtout. Tendinopathie simple : mobilités conservées, douleur à la contraction contrariée.",
    SOFCOT, saisie=vrai_faux("V Capsulite : passif limité | Capsulite : passif conservé", "V Rupture de coiffe : passif conservé | Rupture de coiffe : passif bloqué", "V Capsulite : rotation externe surtout | Capsulite : rotation interne surtout")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("pa-x2-lux1", "361-19", "imagerie", "Luxation antéro-interne de l’épaule", "truefalse", 2,
    "Luxation antérieure de l’épaule, radiographie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Épaule", "Traumatisme"],
    "Incidences",
    "Luxation antéro-interne : sur la radiographie de face, tête humérale sous la coracoïde ; profil de Lamy (ou de Neer) : tête en avant de la glène. Radiographie avant réduction pour rechercher une fracture associée (trochiter, col), puis contrôle après réduction.",
    SOFCOT, saisie=vrai_faux("V Tête sous la coracoïde | Tête sous l’acromion en arrière", "V Profil de Lamy | Incidence de Blondeau", "V Radiographie avant réduction | Réduction sans radiographie de principe")))
C(Carte("pa-x2-ent1", "361-17", "imagerie", "Radiographie d’une entorse de cheville", "truefalse", 2,
    "Entorse de cheville, radiographie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cheville", "Ligament"],
    "Ottawa",
    "Radiographie selon les critères d’Ottawa : elle recherche une fracture malléolaire ou du 5e métatarsien ; elle ne visualise pas les ligaments. Entorse grave : radiographie normale possible, l’absence de fracture malléolaire doit être vérifiée.",
    OTTAWA, saisie=vrai_faux("V Ne visualise pas les ligaments | Visualise la rupture ligamentaire", "V Critères d’Ottawa | Critères de Centor", "V Recherche une fracture du 5e métatarsien | Recherche une fracture du calcanéum en priorité")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("pa-b3-coif1", "361-05", "signes", "Tendinopathie : rotation externe", "unique", 3,
    "Douleur à la rotation externe contrariée : tendon atteint ?",
    ["Infra-épineux"],
    ["Épaule", "Tendon"],
    "Rotation",
    "Tendinopathie : douleur à la palpation, à l’étirement passif et à la contraction contrariée ; épaule : supra-épineux (abduction contrariée, Jobe), infra-épineux (rotation externe surtout, Patte), subscapulaire (rotation interne, lift-off) ; mobilité passive conservée.",
    COFER, saisie=unique("+Infra-épineux", "Subscapulaire", "Long biceps", "Deltoïde")))
C(Carte("pa-b3-acr1", "361-06", "signes", "Disjonction acromio-claviculaire", "unique", 2,
    "Disjonction acromio-claviculaire : classification ?",
    ["Stades selon le déplacement"],
    ["Épaule", "Clavicule"],
    "Gravité",
    "Luxation gléno-humérale antérieure : signe de l’épaulette, bras en abduction-rotation externe ; rechercher avant réduction une atteinte du nerf axillaire (déficit du deltoïde, hypoesthésie du moignon) et une fracture. Disjonction acromio-claviculaire : chute sur le moignon, touche de piano, classée en stades de gravité selon le déplacement.",
    SOFCOT, saisie=unique("+Stades selon le déplacement", "Selon l’âge du patient", "Selon l’intensité de la douleur", "Selon la durée d’évolution")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("pa-d3-ach1", "361-12", "signes", "Rupture du tendon d’Achille", "multiple", 2,
    "Rupture du tendon d’Achille : signes cliniques ?",
    ["Sensation de coup de fouet", "Encoche palpable", "Test de Thompson positif"],
    ["Cheville", "Tendon"],
    "Signes",
    "Rupture du tendon d’Achille : sensation de coup de fouet ou de coup de pied au mollet lors d’une impulsion, impotence partielle (flexion plantaire active possible grâce aux autres fléchisseurs : n’élimine pas la rupture), encoche palpable, test de Thompson positif (absence de flexion plantaire à la pression du mollet), impossibilité de se tenir sur la pointe du pied.",
    SOFCOT, saisie=multiple("+Sensation de coup de fouet", "+Encoche palpable", "+Test de Thompson positif", "Flexion plantaire active abolie", "Craquement du genou")))
C(Carte("pa-d3-lux1", "361-18", "imagerie", "Luxation d’épaule : imagerie", "truefalse", 2,
    "Luxation antéro-inférieure d’épaule, imagerie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Épaule", "Radiographie"],
    "Imagerie",
    "Luxation antéro-inférieure de l’épaule : radiographies (face et profil de Lamy) avant la réduction (confirmer, rechercher une fracture associée du tubercule majeur ou du col) et après la réduction (contrôle) ; scanner ou arthroscanner à distance si récidives (lésion de Bankart, encoche de Hill-Sachs).",
    SOFCOT, saisie=vrai_faux("V Radiographie avant réduction | Réduction sans radiographie préalable", "V Radiographie après réduction | Contrôle radiographique inutile", "F Arthroscanner en urgence | Arthroscanner à distance si récidive")))
C(Carte("pa-d3-coif1", "361-08", "signes", "Coiffe des rotateurs : manœuvres", "match", 2,
    "Manœuvre et tendon testé : appariez.",
    ["Appariement"],
    ["Épaule", "Tendon"],
    "Manœuvres",
    "Tendinopathie de la coiffe : douleur de l’épaule, souvent nocturne (décubitus sur l’épaule atteinte), arc douloureux entre 60 et 120° d’abduction ; manœuvres : Jobe (supra-épineux), Patte et rotation externe contrariée (infra-épineux), lift-off de Gerber et belly-press (sous-scapulaire), palm-up (long biceps) ; conflit : Neer, Hawkins.",
    COFER, saisie=appariement(("Jobe", "Supra-épineux"), ("Patte", "Infra-épineux"), ("Belly-press", "Sous-scapulaire"), ("Palm-up", "Long biceps"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("pa-e3-gen1", "361-15", "imagerie", "Genou : critères d’Ottawa", "multiple", 2,
    "Critères d’Ottawa du genou : radiographie si ?",
    ["Âge de 55 ans ou plus", "Flexion inférieure à 90°", "Impossibilité de faire 4 pas"],
    ["Genou", "Trauma"],
    "Critères",
    "Imagerie d’un traumatisme du genou : radiographies si critères d’Ottawa (âge ≥ 55 ans, douleur isolée de la rotule, de la tête de la fibula, flexion < 90°, impossibilité de faire 4 pas en charge) ; IRM secondairement si suspicion de lésion ligamentaire ou méniscale (tiroir, Lachman, blocage) ; hémarthrose : rupture du LCA fréquente.",
    OTTAWA, saisie=multiple("+Âge de 55 ans ou plus", "+Flexion inférieure à 90°", "+Impossibilité de faire 4 pas", "Épanchement de faible abondance", "Âge de 30 ans")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("pa-f3-ten1", "361-01", "maladies", "Tendinopathie : vocabulaire", "match", 2,
    "Atteinte et définition en pathologie tendineuse : appariez.",
    ["Appariement"],
    ["Tendon", "Vocabulaire"],
    "Définitions",
    "Pathologie tendineuse : tendinopathie (atteinte du tendon, douleur à la palpation, à l’étirement et à la contraction résistée), ténosynovite (gaine synoviale), enthésopathie (insertion osseuse du tendon), rupture (complète ou partielle) ; bursite : bourse séreuse.",
    COFER, saisie=appariement(("Ténosynovite", "Gaine synoviale"), ("Enthésopathie", "Insertion osseuse"), ("Bursite", "Bourse séreuse"))))

# --- couverture 2026-12 (vague 39) ---
C(Carte("pa-g3-lux1", "361-06", "prises-en-charge", "Luxation de l’épaule : réduction", "multiple", 2,
    "Luxation antérieure de l’épaule : conduite ?",
    ["Examen du nerf axillaire", "Radiographies avant réduction", "Contrôle radiographique après réduction"],
    ["Épaule", "Réduction"],
    "Conduite",
    "Luxation antéro-interne de l’épaule : examen vasculo-nerveux (nerf axillaire : hypoesthésie du moignon), radiographies avant réduction (fracture associée), réduction douce (méthodes de Milch, Kocher, traction), radiographies de contrôle, immobilisation coude au corps 3 semaines ; récidive fréquente chez le jeune.",
    SOFCOT, saisie=multiple("+Examen du nerf axillaire", "+Radiographies avant réduction", "+Contrôle radiographique après réduction", "Réduction sans examen nerveux préalable", "Réduction en force sans antalgie")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("pa-j3-ach1", "361-12", "signes", "Rupture du tendon calcanéen", "truefalse", 2,
    "Rupture du tendon d’Achille : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cheville", "Mollet"],
    "Tendon",
    "Rupture du tendon calcanéen : sensation de coup de pied au mollet lors d’une impulsion, impossibilité de se tenir sur la pointe du pied, encoche palpable ; test de Thompson : absence de flexion plantaire à la compression du mollet ; la flexion plantaire active reste parfois possible grâce aux fléchisseurs accessoires (piège).",
    SOFCOT, saisie=vrai_faux("V Sensation de coup de pied au mollet | Sensation de craquement du genou", "V Flexion plantaire active parfois conservée | Flexion plantaire active abolie par définition", "F Thompson : flexion plantaire conservée en cas de rupture | Thompson : flexion plantaire absente en cas de rupture")))
C(Carte("pa-j3-gen1", "361-15", "imagerie", "Traumatisme du genou : imagerie", "truefalse", 2,
    "Imagerie d’un traumatisme du genou : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Genou", "Entorse"],
    "Ottawa",
    "Radiographies selon les critères d’Ottawa du genou pour éliminer une fracture (âge ≥ 55 ans, douleur isolée de la rotule ou de la tête de la fibula, flexion < 90°, appui impossible) ; IRM secondairement si suspicion de lésion ligamentaire ou méniscale avec décision thérapeutique en jeu ; hémarthrose, luxation de rotule.",
    OTTAWA, saisie=vrai_faux("V Douleur isolée de la rotule : radiographie | Douleur isolée de la rotule : pas de radiographie", "V IRM secondaire si décision thérapeutique en jeu | IRM en urgence pour une entorse simple", "F IRM en première intention pour éliminer une fracture | Radiographie en première intention pour éliminer une fracture")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("pa-m3-ott1", "361-16", "imagerie", "Règles d’Ottawa", "truefalse", 2,
    "Règles d’Ottawa de la cheville et du pied : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Cheville", "Radio"],
    "Ottawa",
    "Radiographie de cheville selon les règles d’Ottawa si douleur malléolaire et : sensibilité osseuse des 6 cm distaux du bord postérieur ou de la pointe d’une malléole, ou impossibilité de faire 4 pas immédiatement et aux urgences ; âge > 55 ans selon certaines versions ; règles d’Ottawa du pied : douleur médiotarsienne et sensibilité de la base du 5e métatarsien ou du naviculaire, ou impossibilité de 4 pas.",
    OTTAWA, saisie=vrai_faux("V Sensibilité des 6 cm distaux d’une malléole | Sensibilité des 15 cm distaux d’une malléole", "V Base du 5e métatarsien | Tête du 1er métatarsien", "F Impossibilité de faire 20 pas | Impossibilité de faire 4 pas")))
C(Carte("pa-m3-def1", "361-01", "maladies", "Pathologie péri-articulaire : définitions", "match", 2,
    "Associer chaque pathologie péri-articulaire à sa définition",
    ["Appariement"],
    ["Épaule", "Articulation"],
    "Définitions",
    "Tendinopathie : atteinte du corps du tendon, souvent dégénérative, douleur à la palpation et à la contraction résistée et à l’étirement ; ténosynovite : atteinte de la gaine synoviale ; bursopathie : atteinte d’une bourse séreuse (structure de glissement, par exemple prérotulienne ou olécrânienne) ; enthésopathie : atteinte de l’insertion osseuse du tendon (enthèse), mécanique ou inflammatoire (spondyloarthrite).",
    COFER, saisie=appariement(("Tendinopathie", "Corps du tendon"), ("Ténosynovite", "Gaine synoviale"), ("Bursite", "Bourse séreuse"), ("Enthésopathie", "Insertion osseuse"))))
C(Carte("pa-m3-lux1", "361-06", "signes", "Luxation de l’épaule", "truefalse", 2,
    "Luxation antéro-interne de l’épaule : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Épaule", "Luxation"],
    "Diagnostic",
    "Luxation antéro-interne gléno-humérale : impotence, attitude du traumatisé du membre supérieur, signe de l’épaulette, coup de hache externe ; rechercher un déficit du deltoïde (nerf axillaire) avant et après réduction ; radiographies avant réduction (fracture du trochiter associée) ; l’encoche de Hill-Sachs est une impaction postérolatérale de la tête humérale contre le rebord glénoïdien antérieur ; réduction par traction ou méthodes de Milch, puis immobilisation coude au corps 3 semaines.",
    SOFCOT, saisie=vrai_faux("V Déficit du deltoïde par lésion axillaire | Déficit du biceps par lésion axillaire", "V Hill-Sachs : impaction postérolatérale | Hill-Sachs : impaction antéro-médiale", "F Réduction sans radiographie préalable | Radiographie avant réduction")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("pa-o3-def1", "361-01", "maladies", "Tendinopathie, bursopathie, enthésopathie", "match", 2,
    "Associer chaque atteinte périarticulaire à sa définition",
    ["Appariement"],
    ["Tendon", "Articulation"],
    "Définitions",
    "Tendinopathie : atteinte du tendon, souvent dégénérative, douleur à la palpation, à la contraction résistée et à l’étirement ; bursopathie : inflammation d’une bourse séreuse, structure de glissement (par exemple prérotulienne, olécranienne) ; enthésopathie : atteinte de l’insertion osseuse d’un tendon ou d’un ligament (enthèse), évocatrice de spondyloarthrite si inflammatoire ; ténosynovite : atteinte de la gaine synoviale.",
    COFER, saisie=appariement(("Insertion osseuse du tendon", "Enthésopathie"), ("Bourse séreuse prérotulienne", "Bursopathie"), ("Gaine synoviale", "Ténosynovite"), ("Corps du tendon, souvent dégénératif", "Tendinopathie"))))

# --- couverture 2026-12 (vague 51) ---
C(Carte("pa-s3-bur1", "361-04", "prises-en-charge", "Bursite septique : traitement", "unique", 2,
    "Bursite olécranienne septique : traitement ?",
    ["Antistaphylococcique, ± drainage"],
    ["Coude", "Staphylocoque"],
    "Traitement",
    "Bursite septique : tuméfaction rouge, chaude, très douloureuse, souvent après une plaie ; ponction pour analyse (germe habituel : Staphylococcus aureus) ; antibiothérapie antistaphylococcique, avec drainage ou bursectomie si collection, immobilisation relative ; diagnostic différentiel : bursite microcristalline.",
    COFER, saisie=unique("+Antistaphylococcique, ± drainage", "Immobilisation plâtrée 6 semaines", "Corticoïde intrabursal", "AINS seuls")))
C(Carte("pa-s3-coi1", "361-07", "imagerie", "Rupture de coiffe : imagerie", "unique", 2,
    "Suspicion de rupture traumatique de coiffe du sujet actif : imagerie ?",
    ["Échographie ou IRM"],
    ["Épaule", "Tendon"],
    "Imagerie",
    "Épaule pseudo-paralytique (élévation active impossible, passive conservée) après traumatisme chez un sujet actif : rupture de coiffe à confirmer rapidement par échographie ou IRM pour une réparation précoce (avant rétraction tendineuse et dégénérescence musculaire) ; épaule hyperalgique : bursite microcristalline (calcification) ; terrain à risque.",
    SOFCOT, saisie=unique("+Échographie ou IRM", "Scintigraphie osseuse", "Scanner cérébral", "Aucune")))
C(Carte("pa-s3-sub1", "361-05", "signes", "Rotation interne contrariée", "unique", 2,
    "Douleur à la rotation interne contrariée de l’épaule : tendon atteint ?",
    ["Subscapulaire"],
    ["Épaule", "Tendon"],
    "Tendon",
    "Tendinopathie : douleur à la palpation, à la mise en tension passive et à la contraction contrariée ; épaule : supra-épineux (abduction, Jobe), infra-épineux (rotation externe surtout), subscapulaire (rotation interne, lift-off, belly-press) ; diagnostics différentiels : arthrose, arthrite, capsulite.",
    COFER, saisie=unique("+Subscapulaire", "Supra-épineux", "Infra-épineux", "Long chef du biceps")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("pa-t3-ott1", "361-16", "seuils", "Ottawa : critère d’âge", "unique", 2,
    "Règles d’Ottawa de la cheville : âge imposant la radiographie selon certaines versions ?",
    ["Plus de 55 ans"],
    ["Cheville", "Âge"],
    "Seuil",
    "Règles d’Ottawa du pied et de la cheville : radiographie si impossibilité de faire 4 pas immédiatement et aux urgences, douleur à la palpation du bord postérieur ou de la pointe d’une malléole, de la base du 5e métatarsien ou de l’os naviculaire ; radiographie si âge > 55 ans selon certaines versions.",
    OTTAWA, saisie=unique("+Plus de 55 ans", "Plus de 30 ans", "Plus de 75 ans", "Moins de 18 ans")))

# --- surapprentissage 2026-12 (S1) ---
C(Carte("pa-ov1-ent", "361-12", "maladies", "Traumatisme en varus, Ottawa négatif", "unique", 3,
    "Traumatisme en varus, douleur sous-malléolaire latérale, règles d’Ottawa négatives : diagnostic ?",
    ["Entorse de cheville"],
    ["Ligament latéral", "Talo-fibulaire antérieur"],
    "Ottawa",
    "Entorse de la cheville : traumatisme en varus équin, douleur et œdème sous et pré-malléolaires latéraux (ligament talo-fibulaire antérieur) ; règles d’Ottawa négatives (pas de douleur osseuse au bord postérieur ou à la pointe des malléoles, à la base du 5e métatarsien ou au naviculaire, appui possible) : pas de radiographie ; traitement fonctionnel.",
    OTTAWA, saisie=unique("+Entorse de cheville", "Fracture de la malléole latérale", "Fracture de la base du 5e métatarsien", "Rupture du tendon calcanéen")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("pa-ov4-fq1", "361-02", "medicaments", "Tendinopathie achilléenne sous fluoroquinolone : arrêter la molécule", "unique", 4,
    "Sous ofloxacine, douleur brutale du tendon d’Achille : conduite ?",
    ["Arrêter la fluoroquinolone"],
    ["Toxicité tendineuse", "Risque de rupture"],
    "Effet indésirable de classe",
    "Les fluoroquinolones exposent aux tendinopathies et ruptures tendineuses, surtout achilléennes, favorisées par l’âge, la corticothérapie et l’insuffisance rénale, parfois dès les premiers jours. Toute douleur tendineuse impose l’arrêt de la fluoroquinolone, la mise au repos du tendon et la recherche d’une rupture ; une infiltration de corticoïdes est à proscrire.",
    COFER, saisie=unique("+Arrêter la fluoroquinolone", "Infiltration de corticoïdes", "Poursuivre avec antalgiques", "Étirements intensifs du mollet")))
C(Carte("pa-ov4-lux1", "361-06", "maladies", "Épaulette, bras en abduction et rotation externe : luxation antérieure", "unique", 4,
    "Chute, signe de l’épaulette, bras en abduction et rotation externe : diagnostic ?",
    ["Luxation gléno-humérale antérieure"],
    ["Impotence douloureuse", "Comblement du sillon delto-pectoral"],
    "Bras bloqué en rotation externe",
    "Après une chute sur le bras en abduction-rotation externe, la luxation antéro-interne de l’épaule associe une impotence douloureuse, un bras bloqué en abduction et rotation externe, un signe de l’épaulette (saillie de l’acromion) et un comblement du sillon delto-pectoral. Avant réduction : examen du nerf axillaire et radiographies (fracture associée) ; contrôle radiographique après réduction.",
    SOFCOT, saisie=unique("+Luxation gléno-humérale antérieure", "Luxation gléno-humérale postérieure", "Disjonction acromio-claviculaire", "Fracture de la clavicule")))
C(Carte("pa-ov4-axil1", "361-06", "complications", "Luxation d’épaule et hypoesthésie du moignon : atteinte du nerf axillaire", "unique", 4,
    "Luxation antérieure d’épaule, hypoesthésie du moignon de l’épaule : complication associée ?",
    ["Lésion du nerf axillaire"],
    ["Territoire cutané du moignon", "Complication neurologique"],
    "Sensibilité du moignon",
    "Le nerf axillaire (circonflexe) est la complication neurologique la plus fréquente de la luxation antéro-interne de l’épaule : hypoesthésie du moignon de l’épaule (en galon de sergent) et déficit du deltoïde. Il est examiné et noté avant toute réduction, avec les pouls et la recherche d’une fracture associée.",
    SOFCOT, saisie=unique("+Lésion du nerf axillaire", "Lésion du nerf radial", "Lésion du nerf musculo-cutané", "Fracture de la glène")))
C(Carte("pa-ov4-men1", "361-10", "maladies", "Douleur de l’interligne et blocage après un relevé d’accroupissement : lésion méniscale", "unique", 7,
    "Relevé d’accroupissement, douleur de l’interligne interne, blocage du genou : diagnostic ?",
    ["Lésion du ménisque médial"],
    ["Blocage", "Douleur de l’interligne"],
    "Mécanisme en flexion et rotation",
    "Une lésion méniscale est évoquée devant une douleur de l’interligne articulaire, des blocages (anse de seau) ou dérobements, un épanchement et des manœuvres méniscales positives (McMurray), après un mécanisme en flexion-rotation comme le relevé d’accroupissement. L’IRM confirme la lésion ; une rupture du LCA est évoquée devant un craquement, une hémarthrose rapide et un Lachman positif.",
    COFER, saisie=unique("+Lésion du ménisque médial", "Rupture du ligament croisé antérieur", "Tendinopathie de la patte d’oie", "Syndrome de la bandelette ilio-tibiale")))
C(Carte("pa-ov4-patte1", "361-11", "maladies", "Douleur interne sous l’interligne aux escaliers : tendinobursite de la patte d’oie", "unique", 6,
    "Douleur interne sous l’interligne du genou, aux escaliers : diagnostic ?",
    ["Tendinopathie de la patte d’oie"],
    ["Douleur sous l’interligne", "Insertion tendineuse tibiale"],
    "Siège sous-articulaire",
    "La tendinobursite de la patte d’oie donne une douleur de la face interne du genou, quelques centimètres sous l’interligne, à l’insertion tibiale des tendons sartorius, gracile et semi-tendineux, majorée par la montée des escaliers ; terrain fréquent : femme en surpoids, gonarthrose. Une lésion méniscale donne une douleur de l’interligne lui-même, avec blocages.",
    COFER, saisie=unique("+Tendinopathie de la patte d’oie", "Lésion du ménisque médial", "Bursite prépatellaire", "Gonarthrose fémoro-patellaire évoluée")))
C(Carte("pa-ov4-caps1", "361-14", "imagerie", "Capsulite rétractile : radiographies normales", "unique", 6,
    "Épaule enraidie en actif et passif depuis {2-4} mois : radiographies attendues ?",
    ["Normales"],
    ["Diagnostic clinique", "Raideur globale"],
    "Radiographie pour éliminer une autre cause",
    "La capsulite rétractile (épaule gelée) se reconnaît à une raideur globale, active et passive, prédominant sur la rotation externe, souvent chez une femme de 40 à 60 ans, diabétique ou dysthyroïdienne. Les radiographies sont normales : elles servent à éliminer une omarthrose, une luxation postérieure ou une calcification. L’arthrographie, rarement utile, montre une capsule rétractée de faible volume.",
    COFER, saisie=unique("+Normales", "Pincement gléno-huméral", "Calcification du sus-épineux", "Ascension de la tête humérale")))
C(Carte("pa-ov4-pied1", "361-16", "imagerie", "Entorse en varus, base du 5e métatarsien douloureuse : radiographie du pied", "unique", 7,
    "Entorse en varus, base du 5e métatarsien douloureuse : imagerie ?",
    ["Radiographie du pied"],
    ["Règles d’Ottawa", "Fracture de la styloïde possible"],
    "Palpation osseuse positive",
    "Les règles d’Ottawa imposent une radiographie du pied en cas de douleur à la palpation de la base du 5e métatarsien ou de l’os naviculaire, ou d’appui impossible sur 4 pas ; une radiographie de cheville en cas de douleur des 6 derniers centimètres du bord postérieur ou de la pointe d’une malléole. Elles recherchent ici une fracture de la base du 5e métatarsien, fréquente lors d’une entorse en varus.",
    OTTAWA, saisie=unique("+Radiographie du pied", "Échographie ligamentaire", "IRM de cheville", "Pas d’imagerie")))
C(Carte("pa-ov4-irm1", "361-15", "imagerie", "Suspicion clinique de rupture du LCA, radiographies normales : IRM", "unique", 4,
    "Torsion au ski, Lachman positif, radiographies normales : imagerie ?",
    ["IRM du genou"],
    ["Rupture du LCA suspectée", "Bilan des lésions associées"],
    "Ligament et ménisques visibles",
    "Devant une suspicion clinique de rupture du ligament croisé antérieur (craquement, hémarthrose, Lachman positif), les radiographies (selon les critères d’Ottawa) éliminent une fracture, notamment un arrachement de Segond ; l’IRM confirme la rupture et recherche des lésions méniscales ou cartilagineuses associées. L’arthroscopie n’est plus un examen diagnostique.",
    COFER, saisie=unique("+IRM du genou", "Échographie articulaire", "Arthroscopie diagnostique", "Scintigraphie osseuse")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-361-01", "361-04", "signes", "Bursite", "unique", 4,
    "Bursite ou arthrite du coude : quel mouvement reste libre dans la bursite ?",
    ["Extension complète"],
    ["Pronosupination", "Articulation saine"],
    "Sémiologie",
    "Bursite : mobilité passive conservée ; arthrite : limitée dans tous les plans.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Extension complète", "Aucun mouvement", "Écartement des doigts", "Torsion du cou")))
C(Carte("v70-361-02", "361-05", "signes", "Tendinopathie", "unique", 4,
    "Épicondylite latérale : quel mouvement contrarié fait mal ?",
    ["Extension du poignet"],
    ["Tennis elbow", "Tendon commun"],
    "Sémiologie",
    "Épicondylite latérale : extension contrariée du poignet et des doigts.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Extension du poignet", "Flexion du poignet", "Abduction du pouce", "Adduction de l’épaule")))
C(Carte("v70-361-03", "361-07", "signes", "Tendinopathie", "unique", 5,
    "Épaule hyperalgique avec fièvre et CRP élevée : que faire avant tout ?",
    ["Ponction articulaire"],
    ["Arthrite septique", "Avant antibiotique"],
    "Sémiologie",
    "Éliminer une arthrite septique avant toute infiltration.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+Ponction articulaire", "Infiltration de corticoïde", "Kinésithérapie", "IRM différée")))
C(Carte("v70-361-04", "361-10", "signes", "Entorse du genou", "unique", 4,
    "Genou bloqué en flexion après une torsion : quelle lésion ?",
    ["Anse de seau méniscale"],
    ["Extension impossible", "Arthroscopie"],
    "Sémiologie",
    "Languette méniscale luxée dans l’échancrure : urgence relative.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Anse de seau méniscale", "Rupture du quadriceps", "Fracture de rotule", "Kyste poplité")))
C(Carte("v70-361-05", "361-10", "signes", "Entorse du genou", "unique", 5,
    "Choc antérieur du tibia, genou fléchi : quel ligament se rompt ?",
    ["Croisé postérieur"],
    ["Tableau de bord", "Avalement du tibia"],
    "Anatomie",
    "LCP : choc direct sur tibia fléchi ; tiroir postérieur à 90°.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Croisé postérieur", "Croisé antérieur", "Collatéral latéral", "Rotulien")))
C(Carte("v70-361-06", "361-13", "imagerie", "Tendinopathie", "unique", 4,
    "Tendinopathie d’Achille : quelle première imagerie ?",
    ["Radiographie et échographie"],
    ["Dépistage de calcification", "IRM si doute"],
    "Repère",
    "Radiographies, échographie ; IRM en deuxième intention.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+Radiographie et échographie", "Scanner injecté", "Arthroscopie", "Scintigraphie et tomodensitométrie")))
C(Carte("v70-361-07", "361-13", "imagerie", "Tendinopathie", "unique", 4,
    "Ligament croisé antérieur : quel examen confirme la rupture ?",
    ["IRM"],
    ["Lésions méniscales associées", "Non urgente"],
    "Exploration",
    "IRM : ligament, ménisques, contusions osseuses.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+IRM", "Téléradiographie", "Doppler", "Scintigraphie")))
C(Carte("v70-361-08", "361-13", "imagerie", "Tendinopathie", "unique", 5,
    "Radiographie du genou après torsion : quelle avulsion signe une rupture du LCA ?",
    ["Fracture de Segond"],
    ["Plateau tibial latéral", "Arrachement"],
    "Imagerie",
    "Arrachement capsulaire du rebord tibial latéral : quasi pathognomonique.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+Fracture de Segond", "Fracture de Jones", "Fracture de Pott", "Fracture de Bennett")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-361-09", "361-04", "maladies", "Bursite", "unique", 5,
    "Carreleur, tuméfaction devant la rotule : quelle bursite ?",
    ["Prérotulienne"],
    ["Travail à genoux", "Maladie professionnelle"],
    "Diagnostic",
    "Aussi appelée genou de la servante.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Prérotulienne", "Olécranienne", "Trochantérienne", "Rétrocalcanéenne")))
C(Carte("v70-361-10", "361-05", "signes", "Épicondylite médiale", "unique", 6,
    "Épicondylite médiale : quel mouvement contrarié fait mal ?",
    ["Flexion du poignet"],
    ["Golfeur", "Bord interne du coude"],
    "Sémiologie",
    "L’extension contrariée évoque l’épicondylite latérale.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Flexion du poignet", "Extension du poignet", "Extension du coude", "Abduction du pouce")))
C(Carte("v70-361-11", "361-05", "signes", "Tendinopathie", "unique", 7,
    "Bras tendu, paume en l’air, élévation contrariée douloureuse : quel tendon ?",
    ["Long biceps"],
    ["Palm-up test", "Gouttière bicipitale"],
    "Anatomie",
    "Douleur antérieure de l’épaule.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Long biceps", "Subscapulaire", "Infra-épineux", "Triceps")))
C(Carte("v70-361-12", "361-05", "maladies", "Ténosynovite de De Quervain", "unique", 6,
    "Douleur du poignet, pouce serré et inclinaison ulnaire : quelle ténosynovite ?",
    ["De Quervain"],
    ["Finkelstein", "Bord radial"],
    "Diagnostic",
    "Long abducteur et court extenseur du pouce.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+De Quervain", "Canal carpien", "Doigt à ressaut", "Dupuytren")))
C(Carte("v70-361-13", "361-07", "signes", "Rupture tendineuse", "unique", 5,
    "Boule au bas du bras après un craquement : quelle rupture ?",
    ["Long biceps"],
    ["Signe de Popeye", "Sujet mûr"],
    "Sémiologie",
    "Traitement souvent médical chez le sujet âgé.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+Long biceps", "Triceps", "Supra-épineux", "Grand pectoral")))
C(Carte("v70-361-14", "361-07", "imagerie", "Rupture de coiffe", "unique", 8,
    "Quel aspect musculaire à l’IRM rend la réparation de coiffe illusoire ?",
    ["Dégénérescence graisseuse"],
    ["Classification de Goutallier", "Rupture ancienne"],
    "Imagerie",
    "La rétraction du tendon compte aussi.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+Dégénérescence graisseuse", "Œdème du tendon", "Épanchement", "Bursite")))
C(Carte("v70-361-15", "361-10", "imagerie", "Entorse du genou", "unique", 7,
    "Fracture de Segond à la radiographie : quelle lésion ligamentaire ?",
    ["Croisé antérieur"],
    ["Arrachement du plateau latéral", "Pivot"],
    "Imagerie",
    "Petit fragment osseux au bord externe du tibia.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Croisé antérieur", "Croisé postérieur", "Collatéral médial", "Tendon rotulien")))
C(Carte("v70-361-16", "361-10", "maladies", "Traumatisme du genou de l’enfant", "unique", 8,
    "Hémarthrose du genou chez l’enfant : quel arrachement osseux chercher ?",
    ["Épine tibiale"],
    ["Équivalent du ligament croisé", "Profil"],
    "Diagnostic",
    "L’os cède avant le ligament à cet âge.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Épine tibiale", "Tubérosité ischiatique", "Malléole", "Fibula")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-361-17", "361-04", "medicaments", "Bursite", "unique", 6,
    "Bursite septique non compliquée : quel antibiotique oral actif sur le germe habituel ?",
    ["Amoxicilline-acide clavulanique"],
    ["Après ponction", "Immobilisation courte"],
    "Antibiothérapie",
    "Durée d’une à deux semaines, à adapter à la culture.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Amoxicilline-acide clavulanique", "Métronidazole", "Norfloxacine", "Pénicilline V")))
C(Carte("v70-361-18", "361-04", "signes", "Bursite", "unique", 6,
    "Bursite prérotulienne : quel métier typique ?",
    ["Carreleur"],
    ["Appui à genoux", "Tableau 57"],
    "Sémiologie",
    "Genouillères en prévention.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Carreleur", "Pianiste", "Coiffeur", "Chauffeur")))
C(Carte("v70-361-19", "361-13", "imagerie", "Pathologie de l’épaule", "unique", 7,
    "Rupture de la coiffe : quel examen avant la chirurgie ?",
    ["IRM ou arthroscanner"],
    ["Rétraction du tendon", "Dégénérescence graisseuse"],
    "Exploration",
    "Infiltration graisseuse élevée : réparation compromise.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+IRM ou arthroscanner", "Scintigraphie", "Radiographie seule", "Électromyogramme")))
C(Carte("v70-361-20", "361-13", "imagerie", "Pathologie de l’épaule", "unique", 7,
    "Calcification de la coiffe devenue floue avec douleur aiguë : que signifie ?",
    ["Résorption en cours"],
    ["Crise hyperalgique", "Bursite microcristalline"],
    "Imagerie",
    "Souvent résolution spontanée en deux semaines.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+Résorption en cours", "Rupture tendineuse", "Infection à pyogènes", "Fracture")))
C(Carte("v70-361-21", "361-16", "signes", "Entorse de cheville", "unique", 6,
    "Entorse latérale grave de cheville : quel signe précoce de rupture ?",
    ["Craquement avec impotence"],
    ["Œuf de pigeon", "Ecchymose précoce"],
    "Sémiologie",
    "Le tiroir antérieur s’évalue vers le 5e jour.",
    ("Règles d’Ottawa de la cheville (Stiell, 1992)", "https://doi.org/10.1016/S0196-0644(05)82656-3"), saisie=unique("+Craquement avec impotence", "Prurit", "Rougeur diffuse", "Fourmillements")))
C(Carte("v70-361-22", "361-16", "sante-publique", "Entorse de cheville", "unique", 7,
    "Entorse de cheville bénigne : quel traitement fonctionnel préférer ?",
    ["Attelle amovible"],
    ["Appui selon la douleur", "Proprioception"],
    "Santé publique",
    "Rééducation proprioceptive pour limiter les récidives.",
    ("Règles d’Ottawa de la cheville (Stiell, 1992)", "https://doi.org/10.1016/S0196-0644(05)82656-3"), saisie=unique("+Attelle amovible", "Plâtre 6 semaines", "Repos au lit", "Chirurgie")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-361-23", "361-01", "mecanismes", "Tendinopathie", "unique", 6,
    "Tendinopathie chronique : que montre l’histologie du tendon ?",
    ["Dégénérescence du collagène"],
    ["Néovaisseaux", "Peu de cellules inflammatoires"],
    "Mécanisme",
    "Le travail excentrique stimule la réparation.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Dégénérescence du collagène", "Pus", "Cartilage hyalin", "Granulome caséeux")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-361-24", "361-07", "sante-publique", "Coiffe des rotateurs", "unique", 7,
    "Coiffe des rotateurs : quel test explore le supraépineux ?",
    ["Jobe"],
    ["Pouces vers le bas", "Résistance à l’élévation"],
    "Exploration",
    "Lift-off de Gerber : subscapulaire.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+Jobe", "Gerber", "Patte", "Yocum")))
C(Carte("v70-361-25", "361-18", "imagerie", "Luxation d’épaule", "unique", 7,
    "Luxation antéro-interne : quelle encoche humérale voit-on ?",
    ["Malgaigne"],
    ["Postéro-supérieure", "Choc contre la glène"],
    "Imagerie",
    "Aussi appelée Hill-Sachs.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Malgaigne", "Bankart", "Monteggia", "Colles")))
C(Carte("v70-361-26", "361-18", "imagerie", "Luxation d’épaule", "unique", 7,
    "Luxation d’épaule : quelle incidence en plus de la face ?",
    ["Profil de Lamy"],
    ["Tête en avant de la glène", "Sans mobiliser"],
    "Imagerie",
    "Ou incidence axillaire.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Profil de Lamy", "Incidence de Schuss", "Profil du rachis", "Incidence de Hirtz")))
C(Carte("v70-361-27", "361-18", "imagerie", "Luxation d’épaule", "unique", 7,
    "Récidive de luxation : quel examen avant une butée osseuse ?",
    ["Scanner de la glène"],
    ["Perte osseuse glénoïdienne", "Mesure en 3D"],
    "Exploration",
    "Arthroscanner ou arthro-IRM du bourrelet.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Scanner de la glène", "Scintigraphie", "Densitométrie", "Radiographie du coude")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-361-28", "361-03", "medicaments", "Bursopathies", "unique", 7,
    "Bursite septique du coude : quel germe viser ?",
    ["Staphylocoque doré"],
    ["Plaie cutanée", "Ponction avant antibiotique"],
    "Microbiologie",
    "Goutte : autre cause.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Staphylocoque doré", "Gonocoque", "Pneumocoque", "E. coli")))
C(Carte("v70-361-29", "361-11", "signes", "Lésions du genou", "unique", 7,
    "Boule molle derrière le genou, augmentant avec l’épanchement : quel diagnostic ?",
    ["Kyste poplité"],
    ["Baker", "Échographie"],
    "Sémiologie",
    "Rompu : pseudo-phlébite.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Kyste poplité", "Phlébite toujours", "Hématome", "Bursite prépatellaire")))
C(Carte("v70-361-30", "361-14", "signes", "Capsulite", "unique", 7,
    "Capsulite rétractile : quel mouvement passif est limité en premier ?",
    ["Rotation externe"],
    ["Coude au corps", "Diabète"],
    "Sémiologie",
    "Guérison en 1 à 3 ans.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Rotation externe", "Élévation du coude", "Rotation interne isolée", "Aucun")))
C(Carte("v70-361-31", "361-15", "imagerie", "Lésions du genou", "unique", 7,
    "Genou traumatique : quel âge impose une radio selon Ottawa ?",
    ["≥ 55 ans"],
    ["Tête fibulaire, rotule", "Impossibilité de 4 pas"],
    "Seuil",
    "Et flexion < 90°.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+≥ 55 ans", "≥ 18 ans", "≥ 30 ans", "≥ 80 ans")))
C(Carte("v70-361-32", "361-15", "imagerie", "Lésions du genou", "unique", 7,
    "Entorse du genou, petit arrachement du plateau latéral : quelle lésion ?",
    ["Rupture du croisé antérieur"],
    ["Fracture de Segond", "IRM"],
    "Imagerie",
    "Quasi pathognomonique.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Rupture du croisé antérieur", "Ménisque interne seul", "Rupture du LCP", "Rotule bipartite")))
C(Carte("v70-361-33", "361-17", "signes", "Entorse de cheville", "unique", 7,
    "Cheville : quel ligament est lésé le premier ?",
    ["Talofibulaire antérieur"],
    ["Inversion forcée", "Tiroir positif"],
    "Anatomie",
    "Puis calcanéofibulaire.",
    ("Règles d’Ottawa de la cheville (Stiell, 1992)", "https://doi.org/10.1016/S0196-0644(05)82656-3"), saisie=unique("+Talofibulaire antérieur", "Deltoïde", "Calcanéofibulaire", "Tibiofibulaire")))
C(Carte("v70-361-34", "361-17", "signes", "Entorse de cheville", "unique", 7,
    "Cheville : quel élément palper pour les critères d’Ottawa du médiopied ?",
    ["Naviculaire et base du 5e métatarsien"],
    ["Aussi bord postérieur des malléoles", "4 pas"],
    "Sémiologie",
    "Âge limite 18-55 ans.",
    ("Règles d’Ottawa de la cheville (Stiell, 1992)", "https://doi.org/10.1016/S0196-0644(05)82656-3"), saisie=unique("+Naviculaire et base du 5e métatarsien", "Cuboïde et 1er orteil", "Calcanéus et sésamoïdes", "Talus et 3e orteil")))
C(Carte("v70-361-35", "361-19", "complications", "Luxation de l’épaule", "unique", 7,
    "Luxation gléno-humérale : quel territoire sensitif tester ?",
    ["Moignon de l’épaule"],
    ["Nerf axillaire", "Avant réduction"],
    "Complication",
    "Noter au dossier.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Moignon de l’épaule", "Paume", "Pouce", "Bord interne du bras")))
C(Carte("v70-361-36", "361-19", "sante-publique", "Luxation de l’épaule", "unique", 7,
    "Première luxation à 18 ans : quel risque de récidive ?",
    ["Très élevé (> 50 %)"],
    ["Sport de contact", "Lésion de Bankart"],
    "Santé publique",
    "Après 40 ans : coiffe.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Très élevé (> 50 %)", "Nul", "≈ 1 %", "≈ 5 %")))
C(Carte("v71-361-01", "361-06", "signes", "Bosse de l’épaule", "unique", 4,
    "Chute sur le moignon : que signifie le signe de la « touche de piano » ?",
    ["Disjonction acromio-claviculaire"],
    ["Mobile à la pression", "Cycliste, rugbyman"],
    "Lésion",
    "Radiographie des deux côtés, écharpe dans les formes peu déplacées.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Disjonction acromio-claviculaire", "Luxation de l’épaule", "Fracture de l’humérus", "Rupture de coiffe")))
C(Carte("v71-361-02", "361-12", "mecanismes", "Frein du tiroir", "unique", 6,
    "Quel faisceau du ligament latéral freine le tiroir de la cheville ?",
    ["Talo-fibulaire antérieur"],
    ["Premier rompu", "Torsion en inversion"],
    "Faisceau",
    "Un tiroir ample traduit sa rupture.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Talo-fibulaire antérieur", "Calcanéo-fibulaire", "Talo-fibulaire postérieur", "Deltoïde")))
C(Carte("v71-361-03", "361-12", "sante-publique", "Blessure du sport", "unique", 3,
    "Quelle est la blessure la plus fréquente en traumatologie du sport ?",
    ["Entorse de cheville"],
    ["Mécanisme en inversion", "Règles d’Ottawa"],
    "Blessure",
    "Elle représente environ un traumatisme sportif sur cinq.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Entorse de cheville", "Rupture du tendon d’Achille", "Fracture de fatigue", "Luxation d’épaule")))
C(Carte("v71-361-04", "361-04", "prises-en-charge", "Bourse infectée ?", "unique", 4,
    "Comment savoir si une bursite du genou est infectée ?",
    ["Ponction de la bourse"],
    ["À distance de la porte d’entrée", "Cellules, cristaux, culture"],
    "Geste",
    "Le liquide trouble part en bactériologie avant l’antibiotique.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Ponction de la bourse", "Radiographie", "Dosage de l’uricémie", "Scintigraphie")))
C(Carte("v71-361-05", "361-04", "maladies", "À genoux toute la journée", "unique", 4,
    "Quelle bourse séreuse s’enflamme à force de s’agenouiller ?",
    ["Prérotulienne"],
    ["Devant la patella", "Tableau 57"],
    "Bourse",
    "On parle aussi d’hygroma du genou.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Prérotulienne", "Olécranienne", "Sous-acromiale", "Trochantérienne")))
C(Carte("v71-361-06", "361-04", "medicaments", "Morsure de chat", "unique", 4,
    "Quelle association couvre staphylocoque, pasteurelle et anaérobies ?",
    ["Amoxicilline-acide clavulanique"],
    ["Pasteurella", "Anaérobies de la gueule"],
    "Antibiotique",
    "Il couvre aussi le staphylocoque sensible à la méticilline.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Amoxicilline-acide clavulanique", "Azithromycine", "Ciprofloxacine", "Métronidazole")))
C(Carte("v71-361-07", "361-01", "maladies", "Travail excentrique", "unique", 4,
    "Quelle maladie soigne-t-on par renforcement excentrique ?",
    ["Tendinopathie"],
    ["Douleur à la contraction contre résistance", "Gestes répétés"],
    "Maladie",
    "La fibre s’étire pendant qu’elle freine la charge.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Tendinopathie", "Entorse", "Arthrite goutteuse", "Fracture de fatigue")))
C(Carte("v71-361-08", "361-09", "maladies", "Épaule pseudo-paralytique", "unique", 1,
    "Épaule pseudo-paralytique après une chute à 68 ans : quelle cause ?",
    ["Rupture de coiffe"],
    ["Mobilité passive conservée", "Chute"],
    "Cause",
    "La mobilité passive reste entière.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Rupture de coiffe", "Capsulite rétractile", "Arthrose acromio-claviculaire", "Bursite calcifiante")))
C(Carte("v71-361-09", "361-09", "maladies", "La calcification fond", "unique", 3,
    "Calcification de l’épaule qui se résorbe : quelle crise douloureuse ?",
    ["Bursite microcristalline"],
    ["Apatite", "Glace et infiltration"],
    "Crise",
    "Les cristaux d’apatite migrent dans la bourse.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Bursite microcristalline", "Capsulite rétractile", "Arthrite septique", "Rupture du long biceps")))
C(Carte("v71-361-10", "361-10", "signes", "Un genou qui se dérobe", "unique", 1,
    "Ressaut au pivot shift : quelle lésion affirme-t-il ?",
    ["Rupture du LCA"],
    ["Lachman à arrêt mou", "Pivot"],
    "Lésion",
    "Le Lachman retrouve un arrêt mou.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Rupture du LCA", "Rupture du ligament patellaire", "Fracture de la rotule", "Lésion du LCM")))
C(Carte("v71-361-11", "361-10", "signes", "Le coussinet du dedans", "unique", 2,
    "Grinding test douloureux en rotation externe : quelle structure est lésée ?",
    ["Ménisque médial"],
    ["IRM", "Interligne interne"],
    "Structure",
    "Il est moins mobile que son homologue externe.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Ménisque médial", "Ménisque latéral", "Tendon rotulien", "Ligament collatéral latéral")))
C(Carte("v71-361-12", "361-10", "signes", "Impossible de tendre la jambe", "unique", 2,
    "Flessum irréductible soudain du genou : quelle lésion suspecter ?",
    ["Anse de seau méniscale"],
    ["Arthroscopie rapide", "Fragment luxé dans l’échancrure"],
    "Lésion",
    "Le fragment se luxe dans l’échancrure.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Anse de seau méniscale", "Languette stable", "Kyste du ménisque", "Méniscose calcifiée")))
C(Carte("v71-361-13", "361-10", "imagerie", "L’os cède avant le ligament", "unique", 2,
    "Enfant de 10 ans, genou plein de sang : quel relief osseux s’arrache ?",
    ["Épine tibiale"],
    ["Insertion du LCA", "Radiographie de profil"],
    "Relief",
    "Le ligament est plus solide que l’os de l’enfant.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Épine tibiale", "Tubérosité ischiatique", "Malléole", "Trochanter")))
C(Carte("v71-361-14", "361-07", "prises-en-charge", "Un bras qui ne se lève plus", "unique", 1,
    "Traumatisme d’épaule du sujet jeune, bras pseudo-paralytique : pourquoi ne pas temporiser ?",
    ["Imagerie rapide pour réparation"],
    ["Rétraction du tendon", "Quelques semaines"],
    "Conduite",
    "Le tendon se rétracte en quelques semaines.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+Imagerie rapide pour réparation", "Repos de trois mois", "Infiltration première", "Kinésithérapie seule")))
C(Carte("v71-361-15", "361-07", "prises-en-charge", "Le temps du chirurgien", "unique", 2,
    "Tendon du supraépineux rompu lors d’une chute à 45 ans : quel délai pour l’orthopédiste ?",
    ["Précoce"],
    ["Moins de trois mois", "Muscle encore souple"],
    "Délai",
    "Le muscle s’infiltre de graisse avec le temps.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+Précoce", "Tardif, après un an", "Facultatif", "Reporté à la retraite")))
C(Carte("v71-361-16", "361-07", "imagerie", "Voir le tendon", "unique", 1,
    "Déficit de l’épaule après un choc, radiographies normales : quelle imagerie du tendon ?",
    ["Échographie ou IRM"],
    ["Opérateur entraîné", "Taille et rétraction"],
    "Imagerie",
    "On décrit la taille et la rétraction.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+Échographie ou IRM", "Scintigraphie", "Artériographie", "Densitométrie")))
C(Carte("v71-361-17", "361-07", "signes", "Le bras de Popeye", "unique", 1,
    "Signe de Popeye : quel tendon a cédé ?",
    ["Long biceps"],
    ["Force peu diminuée", "Traitement le plus souvent médical"],
    "Tendon",
    "La gêne reste modérée chez le sujet âgé.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+Long biceps", "Triceps", "Coracobrachial", "Grand pectoral")))
C(Carte("v71-361-18", "361-07", "imagerie", "Un muscle devenu gras", "unique", 3,
    "Stade 3 ou 4 de Goutallier : que signale cette classification ?",
    ["Dégénérescence graisseuse"],
    ["Irréversible", "Mauvais résultat de la suture"],
    "Lésion",
    "Elle ne régresse pas après suture.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+Dégénérescence graisseuse", "Calcification du tendon", "Œdème osseux", "Kyste méniscal")))
C(Carte("v71-361-19", "361-07", "prises-en-charge", "L’aiguille avant l’antalgique", "unique", 1,
    "Épaule très douloureuse et chaude à 39 °C : quel geste diagnostique immédiat ?",
    ["Ponction articulaire"],
    ["Avant l’antibiotique", "Arthrite septique"],
    "Geste",
    "On la fait avant tout antibiotique.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+Ponction articulaire", "Infiltration de corticoïde", "Mobilisation sous anesthésie", "Bilan auto-immun")))
C(Carte("v71-361-20", "361-07", "signes", "Le pouce vers le bas", "unique", 1,
    "Bras à 90°, pouce en bas, contre résistance : quel test d’épaule ?",
    ["Jobe"],
    ["Supraépineux", "Faiblesse ou douleur"],
    "Éponyme",
    "La faiblesse compte plus que la douleur.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+Jobe", "Neer", "Hawkins", "Gerber")))
C(Carte("v71-361-21", "361-05", "maladies", "Un arc douloureux", "unique", 1,
    "Arc douloureux entre 60 et 120 degrés : quelle affection de l’épaule ?",
    ["Tendinopathie de la coiffe"],
    ["Supra-épineux", "Mobilité passive libre"],
    "Affection",
    "Le supra-épineux est le plus touché.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Tendinopathie de la coiffe", "Capsulite rétractile débutante", "Omarthrose", "Arthrite septique")))
C(Carte("v71-361-22", "361-05", "signes", "Coude au corps ou levé", "unique", 2,
    "Manœuvre de Patte : quel tendon teste-t-elle ?",
    ["Infra-épineux"],
    ["Bras à 90 degrés", "Rotation vers l’extérieur"],
    "Tendon",
    "Un déficit donne le signe du clairon.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Infra-épineux", "Supra-épineux", "Subscapulaire", "Long biceps")))
C(Carte("v71-361-23", "361-05", "signes", "La main dans le dos", "unique", 2,
    "Décoller la main du bas du dos : quel tendon le permet ?",
    ["Subscapulaire"],
    ["Test de Gerber", "Rotation vers l’intérieur"],
    "Tendon",
    "Le test porte le nom de Gerber.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Subscapulaire", "Supra-épineux", "Infra-épineux", "Long biceps")))
C(Carte("v71-361-24", "361-05", "signes", "Paume vers le ciel", "unique", 2,
    "Palm-up test douloureux : quel tendon est atteint ?",
    ["Long biceps"],
    ["Gouttière de l’humérus", "Signe de Popeye"],
    "Tendon",
    "Sa rupture fait descendre une boule au bras.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Long biceps", "Supra-épineux", "Subscapulaire", "Infra-épineux")))
C(Carte("v71-361-25", "361-05", "maladies", "Le pouce des jeunes mères", "unique", 1,
    "Court extenseur et long abducteur du pouce : quelle ténosynovite les touche ?",
    ["De Quervain"],
    ["Bord radial du poignet", "Test de Finkelstein"],
    "Éponyme",
    "Le test de Finkelstein la réveille.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+De Quervain", "Dupuytren", "Doigt à ressaut", "Kienböck")))
C(Carte("v71-361-26", "361-18", "imagerie", "Une empreinte dans l’os", "unique", 2,
    "Tête humérale enfoncée par le rebord de la glène : quel nom a l’encoche ?",
    ["Malgaigne"],
    ["Bord postéro-supérieur", "Facteur de récidive"],
    "Éponyme",
    "On la nomme aussi Hill-Sachs.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Malgaigne", "Bankart", "Monteggia", "Pouteau")))
C(Carte("v71-361-27", "361-18", "imagerie", "Vue par la tranche", "unique", 1,
    "Épaule déformée après une chute à ski : quel cliché ajouter à celui de face ?",
    ["Profil de Lamy"],
    ["Recherche une fracture associée", "Avant réduction"],
    "Incidence",
    "Elle montre si la tête est en avant ou en arrière.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Profil de Lamy", "Incidence de Schuss", "Cliché panoramique", "Profil du coude")))
C(Carte("v71-361-28", "361-18", "imagerie", "Compter l’os perdu", "unique", 3,
    "Épaule instable à opérer : comment mesurer la perte osseuse de la cavité ?",
    ["Scanner de la glène"],
    ["Avec ou sans arthrographie", "Butée de Latarjet"],
    "Examen",
    "Il oriente vers une butée ou une réparation du bourrelet.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Scanner de la glène", "Échographie de la coiffe", "Scintigraphie osseuse", "Cliché du rachis")))
C(Carte("v71-361-29", "361-04", "medicaments", "Un coude rouge et chaud", "unique", 2,
    "Hygroma infecté du coude : quel traitement de première intention ?",
    ["Antistaphylococcique, ± drainage"],
    ["Porte d’entrée cutanée", "Mobilité articulaire conservée"],
    "Traitement",
    "Le staphylocoque doré domine et la ponction guide le choix.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Antistaphylococcique, ± drainage", "Colchicine, ± glaçage", "Corticoïde local, ± attelle", "Antifongique, ± lavage")))
C(Carte("v71-361-30", "361-11", "signes", "Un creux qui se remplit", "unique", 1,
    "Gonarthrose, tuméfaction rénitente du creux du genou, plus nette en extension : quel diagnostic ?",
    ["Kyste poplité"],
    ["Communique avec l’articulation", "Rupture simulant une phlébite"],
    "Diagnostic",
    "Sa rupture peut simuler une phlébite.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Kyste poplité", "Anévrisme fémoral", "Lipome du mollet", "Bursite prérotulienne")))
C(Carte("v71-361-31", "361-13", "imagerie", "Un dépôt blanc sous l’acromion", "unique", 1,
    "Épaule douloureuse la nuit, coiffe suspecte : que cherche-t-on sur les clichés simples ?",
    ["Rechercher une calcification"],
    ["Interligne et acromion aussi", "Examen peu coûteux"],
    "Intérêt",
    "On regarde aussi l’acromion et l’interligne.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+Rechercher une calcification", "Mesurer le cartilage", "Voir le nerf axillaire", "Dater la rupture")))
C(Carte("v71-361-32", "361-13", "imagerie", "Un petit éclat latéral", "unique", 2,
    "Ski, craquement, genou gonflé : quel arrachement du plateau tibial latéral chercher sur la radio ?",
    ["Fracture de Segond"],
    ["Rupture ligamentaire associée", "Confirmation en IRM"],
    "Lésion",
    "L’IRM confirme la rupture ligamentaire.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+Fracture de Segond", "Fracture de Maisonneuve", "Fracture de Pouteau-Colles", "Fracture de Jones")))
C(Carte("v71-361-33", "361-13", "imagerie", "Voir le tendon avant d’opérer", "unique", 2,
    "Rupture du supra-épineux chez un actif, réparation envisagée : quelle imagerie préciser les muscles ?",
    ["IRM ou arthroscanner"],
    ["Rétraction et infiltration graisseuse", "Extension en trois plans"],
    "Imagerie",
    "Elle montre rétraction et infiltration graisseuse.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+IRM ou arthroscanner", "Scintigraphie osseuse", "Radiographie du rachis", "Doppler artériel")))
C(Carte("v71-361-34", "361-13", "mecanismes", "Plus ça fait mal, mieux ça part", "unique", 3,
    "Épaule hyperalgique, dépôt calcique flou et migré dans la bourse : quelle évolution annoncer ?",
    ["Résorption en cours"],
    ["Guérison en quelques jours", "Anti-inflammatoire, glace"],
    "Signification",
    "La guérison se fait en quelques jours.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+Résorption en cours", "Rupture complète", "Tumeur osseuse", "Infection à pyogènes")))
C(Carte("v71-361-35", "361-13", "imagerie", "L’os monte vers l’acromion", "unique", 2,
    "Omarthrose excentrée débutante, espace sous-acromial de 4 mm : quel déplacement osseux voit-on ?",
    ["Ascension de la tête humérale"],
    ["Coiffe qui ne centre plus", "Réparation souvent impossible"],
    "Déplacement",
    "La réparation est alors souvent impossible.",
    ("HAS · Prise en charge des tendinopathies de la coiffe des rotateurs", "https://www.has-sante.fr"), saisie=unique("+Ascension de la tête humérale", "Chute de la clavicule", "Bascule du coude", "Luxation postérieure")))
C(Carte("v71-361-36", "361-15", "mecanismes", "Un éclat qui en dit long", "unique", 2,
    "Fracture de Segond sur une radiographie de genou : quel ligament est presque toujours rompu ?",
    ["Rupture du croisé antérieur"],
    ["Avulsion capsulaire latérale", "Lachman mou"],
    "Lésion associée",
    "Le Lachman est à arrêt mou.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+Rupture du croisé antérieur", "Rupture du collatéral médial", "Rupture du tendon rotulien", "Rupture du croisé postérieur")))
C(Carte("v71-361-37", "361-15", "imagerie", "Un tiroir dans le genou", "unique", 1,
    "Pivot, craquement, tiroir antérieur sans arrêt dur : quelle imagerie confirmer la rupture ?",
    ["IRM du genou"],
    ["Ménisques vus aussi", "Radiographies d’abord"],
    "Imagerie",
    "Elle montre aussi les ménisques.",
    ("COFER · Collège français des enseignants en rhumatologie, référentiel", "https://www.rhumatologie.asso.fr"), saisie=unique("+IRM du genou", "Scintigraphie osseuse", "Doppler poplité", "Arthrographie simple")))
C(Carte("v71-361-38", "361-19", "sante-publique", "L’épaule du jeune sportif", "unique", 2,
    "Âge jeune, lésion de Bankart : quel risque de récidive après une luxation ?",
    ["Très élevé (> 50 %)"],
    ["Âge jeune", "Lésion de Bankart"],
    "Risque",
    "Après 40 ans, on craint plutôt la rupture de coiffe.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Très élevé (> 50 %)", "Très faible (< 1 %)", "Modéré (≈ 5 %)", "Nul après réduction")))
C(Carte("v71-361-39", "361-19", "signes", "Un coton avant la réduction", "unique", 1,
    "Luxation gléno-humérale et nerf axillaire : quelle zone cutanée tester ?",
    ["Moignon de l’épaule"],
    ["Avant la réduction", "Paralysie du deltoïde"],
    "Zone",
    "Le résultat est noté avant et après la réduction.",
    ("SOFCOT · Société française de chirurgie orthopédique et traumatologique", "https://www.sofcot.fr"), saisie=unique("+Moignon de l’épaule", "Pulpe de l’index", "Bord interne du bras", "Dos de la main")))
