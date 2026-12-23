"""Item 156 · Infections ostéo-articulaires de l’enfant et de l’adulte."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

PILLY = ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com")
SPILF = ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com")
SFP = ("GPIP-SFP · Infections ostéo-articulaires de l’enfant", "https://gpip.sfpediatrie.com")
COFER = ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org")
IWGDF = ("IWGDF-IDSA 2023 · Infections du pied diabétique", "https://iwgdfguidelines.org")

LOT = Lot(items=[156], theme={156: "infectio"}, icone={156: "joint"}, etiquette={156: "Infections ostéo-articulaires"})
C = LOT.cartes.append

C(Carte("ioa-entites", "156-01", "maladies", "Entités d’IOA", "match", 1,
    "Associe chaque infection ostéo-articulaire à sa définition.",
    ["Arthrite septique, spondylodiscite, ostéomyélite, ostéite"],
    ["Localisation", "Mode de contamination"],
    "Siège de l’infection",
    "Arthrite septique : infection de la cavité articulaire. Spondylodiscite : infection d’un disque intervertébral et des vertèbres adjacentes. Ostéomyélite : infection osseuse hématogène, typique de la métaphyse de l’enfant. Ostéite : infection osseuse par inoculation (fracture ouverte, chirurgie) ou contiguïté (pied diabétique). IOA sur matériel : prothèse ou ostéosynthèse.",
    PILLY, saisie=appariement(("Arthrite septique", "Cavité articulaire"), ("Spondylodiscite", "Disque et vertèbres adjacentes"),
                              ("Ostéomyélite", "Os, voie hématogène"), ("Ostéite", "Os, inoculation ou contiguïté"))))
C(Carte("ioa-epid", "156-02", "sante-publique", "Épidémiologie des IOA", "truefalse", 3,
    "Épidémiologie des IOA : vrai ou faux ?",
    ["S. aureus en tête, terrain âgé et diabétique"],
    ["Infections sur prothèse en hausse", "Kingella chez le petit enfant"],
    "Terrain",
    "Les IOA sont plus fréquentes aux âges extrêmes, chez le diabétique, l’immunodéprimé, le patient porteur de prothèse articulaire, l’usager de drogue IV et le drépanocytaire. L’arthrite septique touche environ 5 à 10 personnes pour 100 000 par an. Les infections sur matériel augmentent avec le nombre de prothèses posées.",
    PILLY, saisie=vrai_faux("V S. aureus est le premier germe | Le pneumocoque est le premier germe", "V Le diabète est un facteur de risque | Le diabète est un facteur protecteur", "F Les IOA sur prothèse diminuent | Les IOA sur prothèse augmentent", "V L’enfant de moins de 4 ans est exposé à Kingella | L’adulte jeune est le plus exposé à Kingella")))
C(Carte("ioa-meca", "156-03", "mecanismes", "Modes de contamination", "match", 2,
    "Associe chaque situation à son mode de contamination.",
    ["Hématogène, inoculation, contiguïté"],
    ["Biofilm sur matériel", "Porte d’entrée"],
    "Voie",
    "Voie hématogène : bactériémie (spondylodiscite, ostéomyélite de l’enfant, arthrite). Inoculation directe : chirurgie, infiltration, plaie, morsure, fracture ouverte. Contiguïté : à partir d’une plaie chronique (mal perforant plantaire, escarre). Sur un matériel, les bactéries forment un biofilm qui les protège des antibiotiques et impose souvent une chirurgie.",
    PILLY, saisie=appariement(("Spondylodiscite après pyélonéphrite", "Hématogène"), ("Arthrite après infiltration", "Inoculation"),
                              ("Ostéite sous un mal perforant plantaire", "Contiguïté"))))
C(Carte("ioa-germes", "156-04", "germes", "Germes selon le terrain", "match", 2,
    "Associe chaque terrain au germe à évoquer.",
    ["Kingella, gonocoque, Pasteurella, Salmonella, staphylocoque à coagulase négative"],
    ["S. aureus partout", "Contexte"],
    "Terrain",
    "S. aureus domine à tout âge. Enfant de 6 mois à 4 ans : Kingella kingae. Adulte jeune avec pustules et ténosynovite : gonocoque. Morsure : Pasteurella. Drépanocytose : Salmonella. Sujet âgé avec infection urinaire : entérobactéries. Infection sur prothèse : staphylocoques à coagulase négative, S. aureus. Plaie du pied à travers une chaussure : P. aeruginosa. Spondylodiscite d’évolution lente : tuberculose, Brucella.",
    PILLY, saisie=appariement(("Enfant de 2 ans", "Kingella kingae"), ("Femme de 22 ans avec pustules", "Neisseria gonorrhoeae"),
                              ("Morsure de chat", "Pasteurella multocida"), ("Drépanocytose", "Salmonella"), ("Prothèse de hanche", "Staphylocoque à coagulase négative"))))
C(Carte("ioa-local", "156-05", "signes", "Localisations selon l’âge", "multi", 2,
    "Localisations typiques des IOA ?",
    ["Adulte : genou, rachis lombaire ; enfant : métaphyses près du genou"],
    ["Croissance rapide", "Boiterie"],
    "Vascularisation",
    "Adulte : arthrite du genou (la plus fréquente), spondylodiscite lombaire, ostéite du pied diabétique. Enfant : ostéomyélite des métaphyses fertiles (fémur distal, tibia proximal : près du genou, loin du coude), arthrite de hanche ou de genou, révélée par une boiterie, un refus d’appui ou une pseudo-paralysie.",
    SFP, saisie=multiple("+Genou chez l’adulte", "+Métaphyse fémorale distale chez l’enfant", "+Rachis lombaire", "Diaphyse humérale chez l’adulte", "Crâne chez l’enfant")))
C(Carte("ioa-imagerie", "156-06", "imagerie", "Imagerie des IOA", "match", 2,
    "Associe chaque examen d’imagerie à son intérêt ou sa limite.",
    ["Radio retardée, échographie épanchement, IRM précoce"],
    ["Retard radiologique de 2 à 3 semaines", "Scanner pour guider la biopsie"],
    "Délai",
    "Radiographie : normale au début, anomalies après 2 à 3 semaines (déminéralisation, pincement, érosions, géodes) ; utile comme référence. Échographie : épanchement articulaire (hanche de l’enfant), abcès, guide la ponction. IRM : examen le plus sensible et précoce (spondylodiscite, ostéomyélite, épidurite). Scanner : guide la biopsie, séquestres. TEP ou scintigraphie : cas difficiles, matériel.",
    PILLY, saisie=appariement(("Radiographie standard", "Normale les premières semaines"), ("Échographie de hanche", "Épanchement chez l’enfant"),
                              ("IRM", "Diagnostic précoce de spondylodiscite"), ("Scanner", "Guidage de la biopsie"))))
C(Carte("ioa-ponction", "156-07", "biologie", "Ponction articulaire", "truefalse", 1,
    "Ponction articulaire devant une monoarthrite aiguë : vrai ou faux ?",
    ["Systématique, avant antibiotique, cytologie, bactériologie, cristaux"],
    ["Flacons d’hémoculture", "Urgence"],
    "Avant antibiotique",
    "Toute monoarthrite aiguë doit être ponctionnée en urgence, avant tout antibiotique : aspect, cytologie (liquide inflammatoire, souvent > 50 000 éléments/mm³ à polynucléaires dans l’arthrite septique), examen direct, culture (dont ensemencement en flacons d’hémoculture), recherche de cristaux. Des hémocultures sont associées. Les cristaux n’excluent pas une infection associée.",
    PILLY, saisie=vrai_faux("V Elle précède l’antibiothérapie | Elle suit l’antibiothérapie", "V Le liquide est ensemencé en flacons d’hémoculture | Le liquide est jeté en l’absence de pus", "F La présence de cristaux élimine l’infection | La présence de cristaux n’élimine pas l’infection",
                            "F On attend 48 heures sous AINS avant de ponctionner | La ponction est faite sans délai")))
C(Carte("ioa-liquide", "156-07", "biologie", "Liquide articulaire", "sort", 2,
    "Range chaque résultat du liquide articulaire : évocateur d’arthrite septique ou non ?",
    ["Septique : trouble, > 50 000, germe au direct"],
    ["Mécanique : < 2 000 éléments", "Cristaux possibles"],
    "Cellularité",
    "Liquide mécanique : clair, < 2 000 éléments/mm³. Liquide inflammatoire : > 2 000 éléments/mm³. Arthrite septique : liquide trouble ou purulent, souvent > 50 000 éléments/mm³ avec plus de 90 % de polynucléaires, germe à l’examen direct (inconstant) ou en culture.",
    COFER, saisie=tri("Évocateur", "Non évocateur", a=["Liquide purulent", "60 000 éléments, 95 % de polynucléaires", "Cocci Gram positif au direct"],
                      b=["Liquide clair à 800 éléments", "Liquide hémorragique post-traumatique"])))
C(Carte("ioa-non-atb", "156-08", "prises-en-charge", "Mesures non antibiotiques", "multi", 2,
    "Mesures thérapeutiques associées aux antibiotiques dans les IOA ?",
    ["Lavage articulaire, drainage, débridement, antalgie, rééducation"],
    ["Chirurgie selon la forme", "Décharge"],
    "Chirurgie",
    "Associées aux antibiotiques : lavage articulaire (arthroscopique ou chirurgical) ou ponctions évacuatrices répétées dans l’arthrite septique, drainage d’abcès, débridement osseux et ablation de séquestres ou de matériel dans l’ostéite, immobilisation antalgique courte puis rééducation précoce, décharge (pied diabétique), antalgiques, prévention thromboembolique, équilibre glycémique, traitement de la porte d’entrée.",
    PILLY, saisie=multiple("+Lavage articulaire", "+Drainage d’abcès", "Repos articulaire prolongé", "+Traitement de la porte d’entrée", "Infiltration de corticoïdes", "Immobilisation plâtrée de 3 mois")))

C(Carte("ioa-as-urgence", "156-09", "prises-en-charge", "Arthrite septique : urgence", "order", 1,
    "Ordonne la prise en charge d’une monoarthrite aiguë fébrile.",
    ["Ponction, hémocultures, antibiotiques IV, lavage"],
    ["Urgence thérapeutique", "Prélèvements avant antibiotique"],
    "Prélever d’abord",
    "Une monoarthrite aiguë fébrile est une arthrite septique jusqu’à preuve du contraire : urgence thérapeutique. Ponction articulaire et hémocultures, puis antibiothérapie probabiliste IV immédiate, puis lavage articulaire selon l’articulation et l’évolution, et adaptation à l’antibiogramme.",
    PILLY, saisie=ordre("Ponction articulaire", "Hémocultures", "Antibiothérapie IV probabiliste", "Lavage articulaire")))
C(Carte("ioa-as-signes", "156-10", "signes", "Signes d’arthrite septique", "multi", 1,
    "Signes cliniques d’une arthrite septique aiguë ?",
    ["Douleur intense, épanchement, chaleur, impotence, fièvre inconstante"],
    ["Monoarthrite", "Porte d’entrée"],
    "Fonction",
    "Arthrite septique : monoarthrite aiguë très douloureuse, à début brutal, avec épanchement, chaleur, rougeur, attitude antalgique et impotence fonctionnelle majeure ; fièvre et frissons fréquents mais inconstants, surtout chez le sujet âgé ou sous corticoïdes. Chercher une porte d’entrée (cutanée, infiltration, chirurgie) et des localisations secondaires.",
    PILLY, saisie=multiple("+Douleur intense", "+Épanchement articulaire", "Mobilité articulaire conservée", "+Fièvre", "Raideur matinale de 15 minutes", "Atteinte symétrique des mains")))
C(Carte("ioa-as-cx", "156-11", "complications", "Complications de l’arthrite septique", "multi", 2,
    "Complications d’une arthrite septique ?",
    ["Destruction articulaire, ostéite, sepsis, endocardite"],
    ["Chondrolyse rapide", "Troubles de croissance chez l’enfant"],
    "Chondrolyse",
    "Complications : destruction du cartilage (chondrolyse) puis arthrose, raideur ou ankylose, ostéite de contiguïté, sepsis et choc septique, localisations secondaires et endocardite (S. aureus), luxation de hanche et troubles de croissance chez l’enfant. Le pronostic dépend de la rapidité du traitement.",
    PILLY, saisie=multiple("+Destruction cartilagineuse", "+Choc septique", "+Endocardite", "Hyperlaxité articulaire", "Goutte", "Ostéoporose fracturaire immédiate")))
C(Carte("ioa-as-atb", "156-12", "medicaments", "Antibiothérapie de l’arthrite septique", "match", 2,
    "Associe chaque situation à l’antibiothérapie probabiliste adaptée.",
    ["Céfazoline, ceftriaxone, amoxicilline-acide clavulanique"],
    ["Cible S. aureus", "Gonocoque"],
    "Germe probable",
    "Adulte, cocci Gram positif ou germe inconnu : pénicilline M ou céfazoline IV (± gentamicine si sepsis), vancomycine ou daptomycine si risque de SARM. Gonocoque suspecté : ceftriaxone. Enfant : céfazoline ou amoxicilline-acide clavulanique (Kingella). Relais oral précoce après amélioration, durée de plusieurs semaines chez l’adulte, plus courte chez l’enfant.",
    PILLY, saisie=appariement(("Adulte, cocci Gram positif au direct", "Céfazoline IV"), ("Femme de 20 ans, pustules et ténosynovite", "Ceftriaxone"),
                              ("Enfant de 2 ans", "Amoxicilline-acide clavulanique"))))

C(Carte("ioa-sd-urgence", "156-13", "prises-en-charge", "Spondylodiscite : urgence diagnostique", "truefalse", 1,
    "Spondylodiscite sans signe de gravité : vrai ou faux ?",
    ["Documentation microbiologique avant tout antibiotique"],
    ["Hémocultures puis biopsie", "Sauf sepsis ou compression"],
    "Documenter d’abord",
    "La spondylodiscite est une urgence diagnostique : le traitement est long, il faut identifier le germe avant tout antibiotique (hémocultures, puis ponction-biopsie discovertébrale si elles sont négatives). L’antibiothérapie n’est débutée sans attendre qu’en cas de sepsis grave ou de complication neurologique.",
    SPILF, saisie=vrai_faux("V Le germe est identifié avant l’antibiothérapie | L’antibiothérapie précède l’identification du germe", "V Une biopsie discovertébrale suit des hémocultures négatives | Une biopsie discovertébrale est inutile si les hémocultures sont négatives", "F Une antibiothérapie probabiliste est débutée d’emblée | L’antibiothérapie attend l’identification du germe",
                            "V Un sepsis grave justifie un traitement immédiat | Un sepsis grave permet d’attendre la biopsie")))
C(Carte("ioa-sd-signes", "156-14", "signes", "Signes de spondylodiscite", "multi", 1,
    "Signes cliniques d’une spondylodiscite ?",
    ["Rachialgie inflammatoire, raideur segmentaire, fièvre inconstante"],
    ["Voie hématogène", "Radiculalgie"],
    "Douleur inflammatoire",
    "Spondylodiscite : rachialgie d’horaire inflammatoire (nocturne, non soulagée par le repos), raideur rachidienne segmentaire, douleur à la percussion des épineuses, fièvre inconstante, parfois radiculalgie. Contexte : bactériémie, endocardite, geste rachidien, infection urinaire ou cutanée. Siège lombaire le plus souvent.",
    SPILF, saisie=multiple("+Douleur rachidienne nocturne", "Souplesse segmentaire conservée", "+Fièvre", "+Bactériémie récente", "Douleur soulagée par le repos", "Dérouillage de 5 minutes")))
C(Carte("ioa-sd-cx", "156-15", "complications", "Complications de la spondylodiscite", "match", 2,
    "Associe chaque complication de spondylodiscite à son signe.",
    ["Épidurite, abcès du psoas, endocardite"],
    ["Urgence neurochirurgicale", "Échocardiographie"],
    "Signe",
    "Complications : épidurite ou abcès épidural avec compression médullaire ou de la queue de cheval (urgence neurochirurgicale), abcès paravertébral ou du psoas, endocardite associée (à chercher si S. aureus, streptocoque ou entérocoque), séquelles (déformation, instabilité, douleurs chroniques).",
    SPILF, saisie=appariement(("Épidurite", "Déficit des membres inférieurs"), ("Abcès du psoas", "Flessum de hanche"),
                              ("Endocardite associée", "Nouveau souffle cardiaque"))))
C(Carte("ioa-sd-exam", "156-16", "imagerie", "Bilan de spondylodiscite", "multi", 2,
    "Examens à réaliser devant une suspicion de spondylodiscite ?",
    ["Hémocultures, IRM rachidienne, biopsie si besoin, échocardiographie"],
    ["Lésions étagées", "Recherche d’endocardite"],
    "IRM",
    "Bilan : hémocultures répétées, CRP, IRM de tout le rachis avec injection (examen de référence : hyposignal T1, hypersignal T2 du disque et des plateaux, prise de contraste, recherche d’épidurite et d’abcès), ponction-biopsie discovertébrale scannoguidée si hémocultures négatives (bactériologie, mycobactéries, histologie), échocardiographie si germe à tropisme endocardique, recherche de la porte d’entrée, sérologie Brucella selon le contexte.",
    SPILF, saisie=multiple("+Hémocultures", "+IRM du rachis entier", "+Biopsie discovertébrale si hémocultures négatives", "Coloscopie",
                           "Scintigraphie osseuse en première intention", "Électromyogramme")))

C(Carte("ioa-om-enfant", "156-17", "signes", "Ostéomyélite aiguë de l’enfant", "multi", 1,
    "Signes d’une ostéomyélite aiguë de l’enfant ?",
    ["Fièvre, douleur métaphysaire, boiterie ou refus d’appui"],
    ["Près du genou", "Radiographie initiale normale"],
    "Siège osseux près du cartilage de croissance",
    "Ostéomyélite aiguë de l’enfant : fièvre élevée, douleur osseuse intense localisée à une métaphyse (fémur distal, tibia proximal), boiterie, refus d’appui ou pseudo-paralysie, sans épanchement articulaire au début. Les radiographies sont normales au début ; l’IRM fait le diagnostic précoce. Urgence : hémocultures puis antibiothérapie.",
    SFP, saisie=multiple("+Fièvre élevée", "+Douleur métaphysaire", "+Refus d’appui", "Radiographie anormale au début", "Douleur articulaire bilatérale")))
C(Carte("ioa-osteite", "156-17", "signes", "Ostéite de l’adulte", "multi", 2,
    "Signes évoquant une ostéite chronique de l’adulte ?",
    ["Fistule, plaie non cicatrisée, matériel exposé, retard de consolidation"],
    ["Après fracture ouverte ou chirurgie", "Peu de fièvre"],
    "Écoulement",
    "Ostéite de l’adulte (post-traumatique ou postopératoire) : douleur, désunion ou écoulement de cicatrice, fistule, matériel exposé, retard de consolidation ou pseudarthrose ; fièvre souvent absente dans les formes chroniques. Pied diabétique : contact osseux au stylet à travers une plaie.",
    PILLY, saisie=multiple("+Fistule cutanée", "+Retard de consolidation", "+Matériel exposé", "Fièvre constante à 40 °C", "Hypercalcémie")))
C(Carte("ioa-orteil", "156-18", "signes", "Infection de l’orteil", "truefalse", 2,
    "Orteil rouge en saucisse avec plaie chez un diabétique : vrai ou faux ?",
    ["Évoque une ostéite ; contact osseux, imagerie, biopsie"],
    ["Probe-to-bone", "Prélèvement osseux"],
    "Ostéite du pied diabétique",
    "Un orteil rouge, gonflé en saucisse, avec une plaie ou un mal perforant chez un diabétique évoque une ostéite. Arguments : contact osseux au stylet, plaie ancienne ou profonde, radiographie (lyse osseuse, souvent retardée), IRM. Le germe est identifié par une biopsie osseuse et non par un écouvillonnage superficiel.",
    IWGDF, saisie=vrai_faux("V Le contact osseux au stylet oriente vers une ostéite | Le contact osseux au stylet élimine une ostéite", "F Un écouvillonnage de la plaie identifie le germe | Un écouvillonnage de la plaie n’identifie pas le germe de l’ostéite", "V La radiographie peut être normale au début | La radiographie est anormale d’emblée",
                            "V Une biopsie osseuse documente l’infection | Une biopsie osseuse est inutile")))
C(Carte("ioa-om-ttt", "156-19", "prises-en-charge", "Traitement des ostéites et ostéomyélites", "sort", 2,
    "Range chaque mesure : ostéomyélite aiguë de l’enfant ou ostéite chronique de l’adulte ?",
    ["Enfant : antibiotique seul court ; adulte : chirurgie et biopsie"],
    ["Relais oral précoce", "Centre de référence"],
    "Chirurgie",
    "Ostéomyélite aiguë de l’enfant : hémocultures, antibiothérapie IV (céfazoline ou amoxicilline-acide clavulanique) avec relais oral précoce, durée d’environ 3 semaines, chirurgie seulement en cas d’abcès sous-périosté. Ostéite chronique de l’adulte : biopsie osseuse, débridement chirurgical, ablation de matériel ou de séquestres, antibiothérapie prolongée adaptée, avis d’un centre de référence des IOA complexes.",
    PILLY, saisie=tri("Ostéomyélite aiguë de l’enfant", "Ostéite chronique de l’adulte", a=["Relais oral après quelques jours", "Antibiothérapie d’environ 3 semaines"],
                      b=["Débridement chirurgical", "Ablation du matériel", "Avis d’un centre de référence"])))

LOT.combos += [("IOA : les urgences", ["ioa-as-urgence", "ioa-ponction", "ioa-as-atb", "ioa-sd-urgence", "ioa-sd-exam"]),
               ("IOA : terrain et germes", ["ioa-entites", "ioa-germes", "ioa-local", "ioa-om-enfant", "ioa-orteil"])]

# --- variantes 2026-12 ---
C(Carte("ioa-v-as", "156-09", "prises-en-charge", "Urgence de l’arthrite septique", "single", 5,
    "Genou chaud, fièvre, liquide articulaire trouble à 80 000 PNN. Conduite ?",
    ["Antibiotiques IV, lavage"],
    ["Urgence", "Drainage", "Destruction"],
    "Cartilage menacé",
    "Arthrite septique : urgence thérapeutique. Ponction articulaire (cytologie, Gram, culture, cristaux) et hémocultures avant antibiotiques, puis antibiothérapie IV probabiliste active sur le staphylocoque, lavage articulaire (arthroscopique ou chirurgical) ou ponctions répétées, immobilisation antalgique courte puis rééducation.",
    PILLY, saisie=unique("+Antibiotiques IV, lavage", "Infiltration de corticoïdes", "AINS et surveillance", "Colchicine")))
C(Carte("ioa-v-sd", "156-13", "prises-en-charge", "Documenter une spondylodiscite", "single", 6,
    "Spondylodiscite, patient stable, hémocultures négatives. Étape suivante ?",
    ["Biopsie discovertébrale"],
    ["Scanner", "Aiguille", "Germe"],
    "Documenter avant traiter",
    "Spondylodiscite sans signe de gravité : urgence diagnostique. Hémocultures, puis si négatives ponction-biopsie discovertébrale scannoguidée (bactériologie, histologie) avant toute antibiothérapie. Antibiotique probabiliste immédiat seulement en cas de sepsis, de compression neurologique ou d’endocardite.",
    SPILF, saisie=unique("+Biopsie discovertébrale", "Antibiothérapie probabiliste immédiate", "Corset et repos", "Infiltration épidurale")))
C(Carte("ioa-v-enfant", "156-05", "maladies", "IOA de l’enfant", "single", 6,
    "Enfant, fièvre, douleur métaphysaire près du genou, boiterie : diagnostic ?",
    ["Ostéomyélite aiguë"],
    ["Hématogène", "Croissance", "Os long"],
    "Staphylocoque doré",
    "Chez l’enfant, l’ostéomyélite aiguë hématogène touche les métaphyses fertiles « près du genou, loin du coude » (fémur distal, tibia proximal) ; germes : Staphylococcus aureus, Kingella kingae avant 4 ans. Chez l’adulte : arthrite septique du genou, spondylodiscite lombaire, pied diabétique.",
    SFP, saisie=unique("+Ostéomyélite aiguë", "Arthrite juvénile", "Ostéochondrite", "Fracture de fatigue")))
C(Carte("ioa-v-as-sig", "156-10", "signes", "Clinique de l’arthrite septique", "truefalse", 5,
    "Arthrite septique aiguë : vrai ou faux ?",
    ["Douleur, épanchement, impotence, fièvre inconstante"],
    ["Genou", "Liquide", "Mobilité"],
    "Monoarthrite",
    "Arthrite septique : monoarthrite aiguë très douloureuse, épanchement, chaleur, rougeur, impotence fonctionnelle marquée ; fièvre inconstante. Une CRP normale ou l’absence de fièvre n’éliminent pas le diagnostic : toute monoarthrite aiguë doit être ponctionnée.",
    PILLY, saisie=vrai_faux("V La fièvre peut manquer | La fièvre est la règle",
                            "V L’impotence fonctionnelle est marquée | L’impotence fonctionnelle est discrète",
                            "F Une CRP normale élimine le diagnostic | Une CRP normale n’élimine pas le diagnostic")))
C(Carte("ioa-v-sd-sig", "156-14", "signes", "Clinique de la spondylodiscite", "multi", 6,
    "Lombalgie fébrile : signes évocateurs de spondylodiscite ?",
    ["Douleur inflammatoire, raideur, percussion douloureuse"],
    ["Nuit", "Rigidité", "Tapotement"],
    "Rachis infecté",
    "Spondylodiscite : rachialgie d’horaire inflammatoire, raideur segmentaire, douleur à la percussion des épineuses, fièvre inconstante, parfois signes neurologiques (épidurite) imposant une prise en charge urgente. Rechercher une porte d’entrée et une endocardite.",
    SPILF, saisie=multiple("+Douleur nocturne inflammatoire", "+Raideur segmentaire", "+Percussion épineuse douloureuse", "Douleur soulagée par le repos", "Amélioration rapide sous AINS")))
C(Carte("ioa-v-entites", "156-01", "maladies", "Entités d’IOA", "single", 5,
    "Infection du disque intervertébral et des plateaux vertébraux adjacents ?",
    ["Spondylodiscite"],
    ["Rachis", "Pott", "Lombaire"],
    "Discovertébral",
    "Entités : arthrite septique (articulation), spondylodiscite (disque et plateaux vertébraux adjacents), ostéomyélite (os, voie hématogène, surtout l’enfant), ostéite (os, inoculation directe ou contiguïté), infection sur matériel (prothèse, ostéosynthèse).",
    PILLY, saisie=unique("+Spondylodiscite", "Ostéomyélite", "Arthrite septique", "Ostéite chronique")))
C(Carte("ioa-w-as-germe", "156-09", "germes", "Arthrite septique", "single", 6,
    "Premier germe des arthrites septiques de l’adulte ?",
    ["Staphylococcus aureus"],
    ["Peau", "Cocci Gram positif", "Amas"],
    "Germe cutané",
    "Staphylococcus aureus est le premier germe des arthrites septiques de l’adulte, devant les streptocoques ; gonocoque chez l’adulte jeune sexuellement actif ; Kingella kingae chez le petit enfant.",
    PILLY, saisie=unique("+Staphylococcus aureus", "Escherichia coli", "Pseudomonas aeruginosa", "Mycobacterium tuberculosis de l’adulte")))
C(Carte("ioa-w-as-delai", "156-09", "prises-en-charge", "Arthrite septique", "single", 6,
    "Arthrite septique : pourquoi est-ce une urgence thérapeutique ?",
    ["Destruction rapide du cartilage"],
    ["Chondrolyse", "Séquelles", "Heures"],
    "Pronostic fonctionnel",
    "L’arthrite septique détruit le cartilage en quelques jours (chondrolyse) et expose au sepsis : ponction articulaire et hémocultures, puis antibiothérapie IV probabiliste sans attendre, lavage articulaire selon le cas.",
    PILLY, saisie=unique("+Destruction rapide du cartilage", "Contagiosité", "Risque d’embolie pulmonaire", "Risque de rupture tendineuse secondaire à l’infection")))
C(Carte("ioa-w-sd-irm", "156-13", "imagerie", "Spondylodiscite", "single", 6,
    "Lombalgie inflammatoire fébrile : examen d’imagerie de référence ?",
    ["IRM rachidienne"],
    ["Disque", "Épidurite", "Sensibilité"],
    "Précocité",
    "L’IRM rachidienne est l’examen de référence de la spondylodiscite : précoce, elle montre l’atteinte discovertébrale, un abcès paravertébral ou une épidurite. Les radiographies sont normales au début.",
    SPILF, saisie=unique("+IRM rachidienne", "Radiographie standard", "Échographie", "Scintigraphie osseuse au technétium")))
C(Carte("ioa-w-sd-endoc", "156-13", "complications", "Spondylodiscite", "single", 6,
    "Spondylodiscite à streptocoque oral : examen à réaliser ?",
    ["Échocardiographie"],
    ["Valves", "Hémocultures", "Végétations"],
    "Endocardite associée",
    "Une spondylodiscite à streptocoque, entérocoque ou S. aureus doit faire rechercher une endocardite par échocardiographie.",
    SPILF, saisie=unique("+Échocardiographie", "Coloscopie", "EMG", "Fibroscopie bronchique")))
C(Carte("ioa-w-loc-kingella", "156-05", "germes", "IOA de l’enfant", "single", 6,
    "Arthrite septique d’un enfant de {8-30} mois, peu fébrile : germe le plus fréquent ?",
    ["Kingella kingae"],
    ["Oropharynx", "PCR", "Petit enfant"],
    "Germe de la crèche",
    "Chez l’enfant de 6 mois à 4 ans, Kingella kingae est le premier germe des IOA (tableau souvent peu bruyant, diagnostic par PCR) ; S. aureus à tout âge.",
    SFP, saisie=unique("+Kingella kingae", "Salmonella", "Escherichia coli", "Streptococcus pneumoniae de l’adulte")))
C(Carte("ioa-w-as-vf", "156-10", "signes", "Arthrite septique", "truefalse", 6,
    "Clinique d’une arthrite septique : vrai ou faux ?",
    ["Monoarthrite aiguë, douleur intense"],
    ["Genou", "Fièvre", "Impotence"],
    "Articulation unique",
    "Arthrite septique : monoarthrite aiguë très douloureuse, avec épanchement, chaleur, impotence ; la fièvre est inconstante ; porte d’entrée cutanée ou infiltration à rechercher.",
    PILLY, saisie=vrai_faux("V La fièvre peut manquer | La fièvre est indispensable au diagnostic",
                            "V Une infiltration récente est une porte d’entrée | Une infiltration récente écarte le diagnostic",
                            "V Le genou est souvent touché chez l’adulte | Les petites articulations sont surtout touchées chez l’adulte")))
C(Carte("ioa-w-sd-sig", "156-14", "signes", "Spondylodiscite", "single", 6,
    "Signe neurologique imposant une prise en charge urgente d’une spondylodiscite ?",
    ["Déficit neurologique"],
    ["Épidurite", "Compression", "Moelle"],
    "Complication compressive",
    "Une spondylodiscite associée à un déficit neurologique (épidurite, compression médullaire ou radiculaire) impose une IRM et un avis chirurgical en urgence.",
    SPILF, saisie=unique("+Déficit neurologique", "Raideur rachidienne", "Douleur nocturne", "Fièvre à 38 °C pendant deux jours")))
C(Carte("ioa-w-osteite-diab", "156-17", "signes", "Ostéite du pied diabétique", "single", 6,
    "Mal perforant plantaire : contact osseux au stylet. Diagnostic évoqué ?",
    ["Ostéite"],
    ["Os", "Sonde", "Diabète"],
    "Test au stylet",
    "Chez le diabétique, un contact osseux au stylet à travers une plaie (probe-to-bone) est très évocateur d’ostéite ; IRM ou radiographies, biopsie osseuse pour documenter.",
    IWGDF, saisie=unique("+Ostéite", "Cellulite superficielle", "Arthrite goutteuse", "Neuroarthropathie de Charcot isolée")))
C(Carte("ioa-w-ponction-cristaux", "156-07", "biologie", "Ponction articulaire", "single", 6,
    "Liquide articulaire avec cristaux d’urate : arthrite septique écartée ?",
    ["Non"],
    ["Association", "Culture", "Coexistence"],
    "Les deux possibles",
    "La présence de cristaux n’exclut pas une infection associée : la culture du liquide articulaire est indispensable. Liquide septique : trouble, > 50 000 éléments, polynucléaires altérés.",
    COFER, saisie=unique("+Non", "Oui", "Oui si fièvre absente", "Non, sauf si l’uricémie est élevée")))
# --- couverture 2026-12 (vague 2) ---
C(Carte("ioa-y-om1", "156-17", "signes", "Ostéomyélite aiguë de l’enfant", "truefalse", 4,
    "Ostéomyélite aiguë de l’enfant : vrai ou faux ?",
    ["Vrai"],
    ["Métaphyse", "Radiographie", "Genou"],
    "Sémiologie",
    "Ostéomyélite aiguë de l’enfant : fièvre, douleur osseuse intense localisée à une métaphyse (fémur distal, tibia proximal : près du genou, loin du coude), sans épanchement articulaire au début. Radiographies normales au début ; l’IRM fait le diagnostic précoce.",
    SFP, saisie=vrai_faux("V Les radiographies sont normales au début | Les radiographies sont anormales dès le premier jour",
                         "V La douleur est métaphysaire | La douleur est diaphysaire",
                         "V L’IRM fait le diagnostic précoce | La scintigraphie est l’examen de première intention")))
C(Carte("ioa-y-om2", "156-17", "imagerie", "Diagnostic précoce d’ostéomyélite", "single", 5,
    "Suspicion d’ostéomyélite aiguë, radiographie normale : examen de diagnostic précoce ?",
    ["IRM"],
    ["Œdème osseux", "Moelle", "Précoce"],
    "Imagerie",
    "Les radiographies sont normales pendant 10 à 15 jours ; l’IRM montre précocement l’œdème médullaire et les abcès sous-périostés.",
    SFP, saisie=unique("+IRM", "Scanner sans injection", "Radiographie de contrôle à J2", "Densitométrie osseuse")))
C(Carte("ioa-y-os1", "156-17", "signes", "Ostéite chronique", "truefalse", 5,
    "Ostéite chronique de l’adulte : vrai ou faux ?",
    ["Vrai"],
    ["Stylet", "Fistule", "Biopsie"],
    "Chronique",
    "Ostéite chronique : fistule, plaie qui ne cicatrise pas, matériel exposé ; fièvre souvent absente dans les formes chroniques. Un contact osseux au stylet à travers une plaie est très évocateur d’ostéite ; biopsie osseuse pour documenter.",
    PILLY, saisie=vrai_faux("V La fièvre est souvent absente | La fièvre élevée est habituelle",
                           "V Le contact osseux au stylet est très évocateur | Le contact osseux au stylet élimine l’ostéite",
                           "V Une biopsie osseuse documente le germe | Un écouvillon de fistule suffit à documenter le germe")))
C(Carte("ioa-y-as1", "156-09", "germes", "Germes d’arthrite septique", "match", 5,
    "Associez le terrain au germe d’arthrite septique typique.",
    ["Adulte : Staphylococcus aureus", "Adulte jeune actif : gonocoque", "6 mois-4 ans : Kingella kingae"],
    ["Âge", "Sexualité", "Enfant"],
    "Germes",
    "Arthrite septique : Staphylococcus aureus le plus souvent ; gonocoque chez l’adulte jeune sexuellement actif ; Kingella kingae chez le petit enfant (6 mois-4 ans), tableau souvent peu bruyant.",
    PILLY, saisie=appariement(("Adulte, cas général", "Staphylococcus aureus"), ("Adulte jeune sexuellement actif", "Gonocoque"), ("Enfant de 6 mois à 4 ans", "Kingella kingae"))))
C(Carte("ioa-y-as2", "156-09", "biologie", "Liquide articulaire", "multi", 4,
    "Monoarthrite aiguë fébrile : analyses du liquide articulaire ?",
    ["Cytologie", "Examen direct et culture", "Recherche de cristaux"],
    ["Ponction", "Germe", "Goutte"],
    "Ponction",
    "Une monoarthrite aiguë fébrile est une arthrite septique jusqu’à preuve du contraire : ponction avant antibiotique, avec cytologie, examen direct et culture, recherche de cristaux (une goutte peut coexister).",
    COFER, saisie=multiple("+Cytologie", "+Examen direct et culture", "+Recherche de cristaux", "Dosage du facteur rhumatoïde", "Électrophorèse des protéines")))
C(Carte("ioa-y-as3", "156-09", "prises-en-charge", "Traitement de l’arthrite septique", "truefalse", 5,
    "Traitement de l’arthrite septique : vrai ou faux ?",
    ["Vrai"],
    ["Lavage", "Immobilisation", "Antibiogramme"],
    "Urgence thérapeutique",
    "Urgence thérapeutique (destruction du cartilage, sepsis) : antibiothérapie IV après prélèvements, lavage articulaire (arthroscopique ou ponctions), immobilisation antalgique courte, puis adaptation à l’antibiogramme selon l’évolution.",
    COFER, saisie=vrai_faux("V L’immobilisation antalgique est courte | L’immobilisation dure plusieurs mois",
                           "V Un lavage arthroscopique est possible | Le lavage articulaire est contre-indiqué",
                           "V L’antibiothérapie s’adapte à l’antibiogramme | L’antibiothérapie reste probabiliste jusqu’au bout")))
C(Carte("ioa-y-lo1", "156-05", "signes", "IOA du jeune enfant", "multi", 5,
    "Infection ostéoarticulaire du jeune enfant : modes de révélation ?",
    ["Boiterie", "Refus d’appui", "Pseudo-paralysie"],
    ["Marche", "Membre", "Nourrisson"],
    "Révélation",
    "Chez le jeune enfant, une IOA se révèle par une boiterie, un refus d’appui ou une pseudo-paralysie d’un membre ; Kingella kingae entre 6 mois et 4 ans, tableau souvent peu bruyant.",
    SFP, saisie=multiple("+Boiterie", "+Refus d’appui", "+Pseudo-paralysie", "Éruption vésiculeuse", "Toux quinteuse")))
C(Carte("ioa-y-lo2", "156-05", "maladies", "Localisations des IOA", "sort", 5,
    "Range chaque localisation d’IOA selon le terrain typique.",
    ["Enfant : métaphyse près du genou, hanche", "Adulte : genou, rachis, pied diabétique"],
    ["Âge", "Terrain", "Site"],
    "Topographie",
    "Enfant : ostéomyélite métaphysaire (fémur distal, tibia proximal), arthrite de hanche ou de genou. Adulte : arthrite septique du genou, spondylodiscite, ostéite du pied diabétique.",
    PILLY, saisie=tri("Enfant", "Adulte", a=("Ostéomyélite du fémur distal", "Ostéomyélite du tibia proximal"), b=("Spondylodiscite", "Ostéite du pied diabétique"))))
C(Carte("ioa-y-lo3", "156-05", "signes", "Arthrite de hanche de l’enfant", "single", 5,
    "Enfant fébrile, hanche en flexion-rotation externe douloureuse : diagnostic à éliminer ?",
    ["Arthrite septique de hanche"],
    ["Échographie", "Ponction", "Boiterie"],
    "Urgence",
    "Hanche douloureuse et fébrile de l’enfant : arthrite septique jusqu’à preuve du contraire (échographie pour l’épanchement, ponction), à distinguer du rhume de hanche, apyrétique.",
    SFP, saisie=unique("+Arthrite septique de hanche", "Rhume de hanche", "Épiphysiolyse fémorale", "Ostéochondrite primitive de hanche")))

# --- couverture 2026-12 (vague 4) ---
C(Carte("ioa-u-sd1", "156-14", "signes", "Douleur de spondylodiscite", "single", 5,
    "Spondylodiscite : caractère typique de la rachialgie ?",
    ["Inflammatoire, non soulagée par le repos"],
    ["Nuit", "Raideur", "Percussion"],
    "Horaire",
    "La spondylodiscite donne une rachialgie inflammatoire, non soulagée par le repos, avec raideur segmentaire et douleur à la percussion des épineuses ; siège lombaire le plus souvent ; fièvre inconstante.",
    PILLY, saisie=unique("+Inflammatoire, non soulagée par le repos", "Mécanique, calmée par le repos allongé", "Fulgurante en éclair de quelques secondes", "Positionnelle, déclenchée par la flexion du tronc")))
C(Carte("ioa-u-sd2", "156-14", "signes", "Porte d’entrée", "multi", 5,
    "Spondylodiscite : portes d’entrée à rechercher ?",
    ["Infection urinaire", "Endocardite", "Geste rachidien récent", "Infection cutanée"],
    ["Bactériémie", "Valve", "Chirurgie"],
    "Porte d’entrée",
    "Rechercher une porte d’entrée : infection urinaire, cutanée ou dentaire, cathéter, geste rachidien (chirurgie, infiltration) ; une endocardite est à rechercher (échographie cardiaque) ; tout déficit neurologique impose un avis chirurgical en urgence.",
    SPILF, saisie=multiple("+Infection urinaire", "+Endocardite", "Rhinite allergique", "+Infection cutanée", "Migraine", "Hypothyroïdie")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("ioa-q-sd1", "156-13", "germes", "Spondylodiscite : germe", "single", 4,
    "Spondylodiscite : germe le plus fréquent ?",
    ["Staphylococcus aureus"],
    ["Cocci", "Hématogène", "Peau"],
    "Germe",
    "La spondylodiscite est une urgence diagnostique : IRM rachidienne (atteinte discovertébrale), hémocultures puis biopsie discovertébrale si négatives, avant tout antibiotique en l’absence de gravité ; Staphylococcus aureus est le germe le plus fréquent ; un streptocoque oral ou un S. aureus doit faire rechercher une endocardite par échocardiographie.",
    PILLY, saisie=unique("+Staphylococcus aureus", "Escherichia coli", "Mycobacterium tuberculosis", "Brucella melitensis")))
C(Carte("ioa-q-sd2", "156-13", "signes", "Spondylodiscite : clinique", "single", 5,
    "Rachialgie d’horaire inflammatoire, fébrile, avec raideur segmentaire : diagnostic à éliminer ?",
    ["Spondylodiscite"],
    ["Infection", "Disque", "Urgence"],
    "Diagnostic",
    "Une rachialgie inflammatoire, fébrile ou non, avec raideur segmentaire doit faire évoquer une spondylodiscite : IRM en urgence.",
    COFER, saisie=unique("+Spondylodiscite", "Lombalgie commune", "Hernie discale", "Arthrose interapophysaire")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("ioa-h-as1", "156-10", "signes", "Arthrite septique : fièvre", "single", 5,
    "Monoarthrite aiguë très douloureuse sans fièvre : arthrite septique éliminée ?",
    ["Non, la fièvre est inconstante"],
    ["Ponction", "Frissons"],
    "Clinique",
    "Arthrite septique : monoarthrite aiguë, douleur intense, épanchement, chaleur, impotence fonctionnelle majeure ; fièvre et frissons fréquents mais inconstants. Toute monoarthrite aiguë impose une ponction articulaire avant antibiotique.",
    PILLY, saisie=unique("+Non, la fièvre est inconstante", "Oui, sans fièvre c’est exclu", "Oui, si la CRP est normale", "Non, sauf après 65 ans")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("ioa-f-ent1", "156-01", "maladies", "Ostéomyélite : siège", "single", 5,
    "Ostéomyélite aiguë hématogène de l’enfant : siège typique ?",
    ["Métaphyse des os longs"],
    ["Croissance", "Vascularisation"],
    "Définition",
    "Infections ostéo-articulaires : arthrite septique, ostéomyélite (hématogène, typique de la métaphyse de l’enfant), ostéite (inoculation : fracture ouverte, chirurgie, pied diabétique), spondylodiscite, infection sur prothèse.",
    PILLY, saisie=unique("+Métaphyse des os longs", "Diaphyse", "Épiphyse", "Os du crâne")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("ioa-b-nab1", "156-08", "prises-en-charge", "Arthrite septique : geste local", "single", 4,
    "Arthrite septique du genou : geste associé aux antibiotiques ?",
    ["Lavage articulaire"],
    ["Arthroscopie", "Évacuation"],
    "Geste",
    "Mesures associées aux antibiotiques : lavage articulaire (arthroscopique) ou ponctions évacuatrices répétées dans l’arthrite septique ; immobilisation antalgique courte puis rééducation ; dans l’ostéite : ablation de séquestres et de matériel ; décharge et revascularisation dans le pied diabétique.",
    PILLY, saisie=unique("+Lavage articulaire", "Infiltration de corticoïdes", "Synovectomie isotopique", "Plâtre pour 6 semaines")))
C(Carte("ioa-b-nab2", "156-08", "prises-en-charge", "Ostéite chronique : chirurgie", "multiple", 5,
    "Ostéite chronique : gestes chirurgicaux ?",
    ["Ablation des séquestres", "Retrait du matériel", "Prélèvements per-opératoires"],
    ["Débridement", "Os nécrosé"],
    "Chirurgie",
    "Dans l’ostéite, la chirurgie associe débridement, ablation des séquestres (os nécrosé), retrait du matériel infecté si possible et prélèvements per-opératoires multiples.",
    PILLY, saisie=multiple("+Ablation des séquestres", "+Retrait du matériel", "+Prélèvements per-opératoires", "Infiltration intra-osseuse de corticoïdes", "Radiothérapie locale")))
C(Carte("ioa-b-nab3", "156-08", "prises-en-charge", "Pied diabétique infecté", "single", 5,
    "Pied diabétique infecté : mesure non antibiotique majeure ?",
    ["Mise en décharge"],
    ["Appui", "Artériopathie"],
    "Mesure",
    "Pied diabétique infecté : décharge stricte, débridement, bilan et revascularisation de l’artériopathie, équilibre glycémique, en plus des antibiotiques.",
    IWGDF, saisie=unique("+Mise en décharge", "Marche quotidienne prolongée", "Bain de pieds chaud", "Corticothérapie")))
C(Carte("ioa-b-as1", "156-12", "prises-en-charge", "Arthrite septique : 1re intention", "single", 4,
    "Arthrite septique de l’adulte, germe inconnu : antibiothérapie ?",
    ["Céfazoline"],
    ["Staphylocoque", "Probabiliste"],
    "Molécule",
    "Arthrite septique de l’adulte à germe inconnu : céfazoline IV (± gentamicine si sepsis) ; daptomycine si risque de SARM ; ceftriaxone si gonocoque suspecté. Relais oral précoce après amélioration, durée de plusieurs semaines chez l’adulte.",
    PILLY, saisie=unique("+Céfazoline", "Amoxicilline orale", "Ciprofloxacine orale", "Amoxicilline-acide clavulanique")))
C(Carte("ioa-b-as2", "156-12", "prises-en-charge", "Arthrite gonococcique", "single", 4,
    "Arthrite septique, gonocoque suspecté : antibiotique ?",
    ["Ceftriaxone"],
    ["Jeune", "IST"],
    "Molécule",
    "Suspicion d’arthrite gonococcique (adulte jeune, pustules, ténosynovite) : ceftriaxone ; dépistage des autres IST et traitement du partenaire.",
    PILLY, saisie=unique("+Ceftriaxone", "Céfazoline", "Clindamycine", "Pristinamycine")))
C(Carte("ioa-b-as3", "156-12", "prises-en-charge", "Arthrite septique à SARM", "single", 5,
    "Arthrite septique, risque de SARM : antibiotique ?",
    ["Daptomycine"],
    ["Méticilline", "Résistance"],
    "Molécule",
    "Si risque de SARM (portage connu, soins), on utilise la daptomycine (ou vancomycine) en probabiliste.",
    PILLY, saisie=unique("+Daptomycine", "Céfazoline", "Amoxicilline", "Ceftriaxone")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("osa-m-ost1", "156-19", "prises-en-charge", "Ostéomyélite aiguë de l’enfant", "multiple", 5,
    "Ostéomyélite aiguë de l’enfant : prise en charge ?",
    ["Hémocultures", "Antibiothérapie IV", "Relais oral précoce"],
    ["Staphylocoque", "Kingella"],
    "Principes",
    "Ostéomyélite aiguë de l’enfant : hémocultures (± ponction), antibiothérapie IV probabiliste antistaphylococcique (céfazoline ou amoxicilline-acide clavulanique), relais oral précoce, durée totale adaptée ; chirurgie seulement en cas d’abcès sous-périosté ou de séquestres (ostéite chronique).",
    SFP, saisie=multiple("+Hémocultures", "+Antibiothérapie IV", "+Relais oral précoce", "Chirurgie d’emblée", "Immobilisation 3 mois")))
C(Carte("osa-m-ost2", "156-19", "medicaments", "Antibiotique de l’ostéomyélite de l’enfant", "single", 5,
    "Ostéomyélite aiguë de l’enfant : antibiotique probabiliste ?",
    ["Céfazoline"],
    ["Staphylocoque", "Kingella"],
    "Molécule",
    "Probabiliste chez l’enfant : céfazoline (ou amoxicilline-acide clavulanique), actives sur S. aureus et Kingella kingae.",
    SFP, saisie=unique("+Céfazoline", "Vancomycine", "Ciprofloxacine", "Métronidazole")))
C(Carte("osa-m-spd1", "156-16", "imagerie", "Spondylodiscite : bilan", "multiple", 5,
    "Spondylodiscite : examens ?",
    ["IRM rachidienne", "Hémocultures", "Ponction-biopsie discovertébrale", "Échocardiographie"],
    ["Porte d’entrée", "Brucella"],
    "Bilan",
    "Spondylodiscite : IRM, examen de référence (hypersignal T2 du disque, prise de contraste, abcès) ; hémocultures, ponction-biopsie discovertébrale si négatives ; recherche de la porte d’entrée ; échocardiographie si germe à tropisme endocardique (S. aureus, streptocoque) ; sérologie Brucella selon le contexte.",
    SPILF, saisie=multiple("+IRM rachidienne", "+Hémocultures", "+Ponction-biopsie discovertébrale", "+Échocardiographie", "Scintigraphie thyroïdienne", "EMG")))
C(Carte("osa-m-img1", "156-06", "imagerie", "Imagerie des infections ostéoarticulaires", "match", 5,
    "Associer examen et intérêt",
    ["Associer"],
    ["Délai", "Sensibilité"],
    "Imagerie",
    "Radiographie : anomalies après 2 à 3 semaines (déminéralisation, pincement, érosions), utile comme référence ; IRM : examen le plus sensible et précoce ; échographie : épanchement, abcès des parties molles, guide la ponction ; scanner : séquestres, guide la ponction.",
    SPILF, saisie=appariement(("Radiographie", "Retard de 2 à 3 semaines"), ("IRM", "Plus sensible"), ("Échographie", "Guide la ponction"))))

# --- couverture 2026-12 (vague 16) ---
C(Carte("ioa-r-ger1", "156-04", "germes", "IOA : germe selon le terrain", "match", 5,
    "Associer terrain et germe d’infection ostéo-articulaire",
    ["Associer"],
    ["Terrain", "Contamination"],
    "Étiologies",
    "S. aureus domine à tout âge ; enfant de 6 mois à 4 ans : Kingella kingae ; plaie du pied à travers une chaussure : Pseudomonas aeruginosa ; adulte jeune avec pustules : gonocoque ; sujet âgé avec infection urinaire : entérobactéries ; spondylodiscite d’évolution lente : tuberculose ou brucellose.",
    PILLY, saisie=appariement(("Enfant de 2 ans", "Kingella kingae"), ("Clou à travers la chaussure", "Pseudomonas"), ("Arthrite et pustules", "Gonocoque"), ("Spondylodiscite lente", "Tuberculose"))))
C(Carte("ioa-r-spd1", "156-15", "complications", "Spondylodiscite : complications", "multiple", 5,
    "Complications d’une spondylodiscite ?",
    ["Épidurite", "Compression médullaire", "Endocardite associée", "Douleurs chroniques"],
    ["Neurochirurgie", "Queue de cheval"],
    "Complications",
    "Épidurite, abcès paravertébral (psoas), compression médullaire ou de la queue de cheval (urgence neurochirurgicale), endocardite à chercher si S. aureus ou streptocoque, déformation, douleurs chroniques.",
    COFER, saisie=multiple("+Épidurite", "+Compression médullaire", "+Endocardite associée", "+Douleurs chroniques", "Hernie discale", "Spondylarthrite")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("ioa-l-epi1", "156-02", "seuils", "Épidémiologie des IOA", "truefalse", 3,
    "Infections ostéo-articulaires : vrai ou faux ?",
    ["Évaluer"],
    ["Os", "Articulation"],
    "Épidémiologie",
    "L’arthrite septique touche environ 5 à 10 personnes pour 100 000 par an. Les IOA sont plus fréquentes aux âges extrêmes ; terrains à risque : patient porteur de prothèse articulaire, usager de drogue IV, immunodéprimé, diabétique. Les infections sur matériel augmentent avec le nombre de prothèses posées.",
    PILLY, saisie=vrai_faux("V ≈ 5 à 10 arthrites pour 100 000 par an | ≈ 5 à 10 arthrites pour 100 par an", "V Plus fréquentes aux âges extrêmes | Plus fréquentes entre 20 et 40 ans", "V Usage de drogue IV à risque | Usage de drogue IV sans effet")))
C(Carte("ioa-l-mec1", "156-03", "mecanismes", "Mécanismes des IOA", "match", 3,
    "Mécanisme et situation : appariez.",
    ["Appariement"],
    ["Os", "Contamination"],
    "Mécanismes",
    "Hématogène : ostéomyélite de l’enfant, spondylodiscite. Inoculation : fracture ouverte, chirurgie. Contiguïté : à partir d’une plaie chronique (pied diabétique, escarre). Sur un matériel, les bactéries forment un biofilm qui les protège des antibiotiques, ce qui impose souvent une chirurgie.",
    PILLY, saisie=appariement(("Hématogène", "Ostéomyélite de l’enfant"), ("Inoculation", "Fracture ouverte"), ("Contiguïté", "Plaie chronique du pied"))))
C(Carte("ioa-l-mec2", "156-03", "mecanismes", "Biofilm", "unique", 3,
    "Infection sur prothèse : pourquoi la chirurgie ?",
    ["Biofilm protégeant les bactéries"],
    ["Matériel", "Antibiotiques"],
    "Mécanisme",
    "Sur un matériel, les bactéries forment un biofilm qui les protège des antibiotiques et des défenses de l’hôte : l’infection impose souvent une chirurgie (lavage, changement de prothèse).",
    SPILF, saisie=unique("+Biofilm protégeant les bactéries", "Résistance plasmidique acquise", "Absence de vascularisation de l’os", "Toxicité des antibiotiques")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("ioa-n2-sd1", "156-14", "signes", "Spondylodiscite : présentation", "truefalse", 3,
    "Spondylodiscite : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Rachis", "Infection"],
    "Clinique",
    "Rachialgie inflammatoire avec raideur segmentaire, fièvre inconstante ; siège lombaire le plus souvent. IRM en 1re intention, hémocultures, biopsie disco-vertébrale si négatives ; rechercher une porte d’entrée et une endocardite (staphylocoque, streptocoque). Tout déficit neurologique = urgence chirurgicale.",
    PILLY, saisie=vrai_faux("V Siège lombaire le plus fréquent | Siège cervical le plus fréquent", "V IRM en première intention | Radiographie suffisante pour éliminer", "V Fièvre parfois absente | Fièvre élevée indispensable au diagnostic")))

# --- couverture 2026-12 (vague 28) ---
C(Carte("ioa-u2-ent1", "156-01", "maladies", "Entités d’infection ostéo-articulaire", "multiple", 2,
    "Entités cliniques d’infections ostéo-articulaires ?",
    ["Arthrite septique", "Spondylodiscite", "Infection sur prothèse", "Ostéite après fracture ouverte"],
    ["Os", "Articulation"],
    "Classification",
    "IOA : arthrite septique, ostéomyélite (hématogène, enfant), spondylodiscite, ostéite post-traumatique (fracture ouverte, ostéosynthèse), infection sur matériel ou sur prothèse, ostéite du pied diabétique. L’ostéochondrite est non infectieuse.",
    PILLY, saisie=multiple("+Arthrite septique", "+Spondylodiscite", "+Infection sur prothèse", "+Ostéite après fracture ouverte", "Ostéochondrite disséquante", "Maladie de Paget")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("ioa-w2-art1", "156-12", "medicaments", "Arthrite septique : antibiothérapie", "truefalse", 3,
    "Arthrite septique de l’adulte : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Articulation", "Ponction"],
    "Traitement",
    "Arthrite septique de l’adulte à germe inconnu : après ponction et hémocultures, céfazoline ou amoxicilline-acide clavulanique IV (staphylocoque, streptocoque), ± gentamicine si sepsis ; lavage articulaire. Relais oral précoce après amélioration ; durée de plusieurs semaines chez l’adulte (4 à 6). Suspicion d’arthrite gonococcique : ceftriaxone, traitement du partenaire.",
    SPILF, saisie=vrai_faux("V Ponction avant antibiotique | Antibiotique avant ponction", "V Relais oral précoce | Voie IV pendant 6 semaines", "V Gonocoque : ceftriaxone | Gonocoque : amoxicilline")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("ioa-x2-mes1", "156-08", "prises-en-charge", "Mesures associées aux antibiotiques", "truefalse", 2,
    "Infections ostéoarticulaires, mesures associées : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Os", "Infection"],
    "Associées",
    "Mesures associées : lavage articulaire (arthroscopique ou chirurgical) ou ponctions évacuatrices répétées dans l’arthrite septique, immobilisation antalgique courte puis mobilisation, prévention thromboembolique, équilibre glycémique, revascularisation dans le pied diabétique.",
    PILLY, saisie=vrai_faux("V Immobilisation courte | Immobilisation prolongée plusieurs mois", "V Lavage articulaire | Infiltration de corticoïdes", "V Revascularisation du pied diabétique ischémique | Revascularisation inutile chez le diabétique")))
C(Carte("ioa-x2-ost1", "156-19", "prises-en-charge", "Ostéomyélite aiguë de l’enfant", "truefalse", 2,
    "Ostéomyélite aiguë de l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Os", "Enfant"],
    "Traitement",
    "Ostéomyélite aiguë de l’enfant : staphylocoque doré, Kingella kingae avant 4 ans ; antibiothérapie (amoxicilline-acide clavulanique ou céfazoline), relais oral précoce, durée totale adaptée (≈ 3 semaines) ; chirurgie seulement en cas d’abcès sous-périosté ou de séquestres.",
    SFP, saisie=vrai_faux("V Kingella kingae avant 4 ans | Kingella kingae chez l’adolescent", "V Chirurgie si abcès sous-périosté | Chirurgie de principe", "V Relais oral précoce | Voie intraveineuse 3 mois")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("ioa-b3-art1", "156-10", "signes", "Arthrite septique : fièvre inconstante", "truefalse", 2,
    "Arthrite septique : prélèvements et traitement, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Articulation", "Infection"],
    "Clinique",
    "Arthrite septique : monoarthrite à début brutal, douleur intense, épanchement, chaleur, attitude antalgique, impotence ; fièvre et frissons fréquents mais inconstants (sous corticoïdes ou AINS) : une monoarthrite sans fièvre n’élimine pas le diagnostic ; ponction articulaire avant antibiotique, recherche de la porte d’entrée et des localisations secondaires.",
    PILLY, saisie=vrai_faux("V Fièvre inconstante | Fièvre constante", "V Ponction avant antibiotique | Antibiotique avant ponction", "V Rechercher la porte d’entrée | Porte d’entrée sans intérêt")))
C(Carte("ioa-b3-ost1", "156-17", "imagerie", "Ostéomyélite : radiographie retardée", "unique", 2,
    "Ostéomyélite aiguë : délai d’apparition des signes radiographiques ?",
    ["10 à 15 jours"],
    ["Os", "Enfant"],
    "Délai",
    "Ostéomyélite aiguë de l’enfant : fièvre, douleur métaphysaire (fémur distal, tibia proximal), boiterie, sans épanchement articulaire au début ; les radiographies sont normales pendant 10 à 15 jours, l’IRM montre précocement l’œdème médullaire. Ostéite chronique de l’adulte : fistule, plaie non cicatrisée, contact osseux.",
    PILLY, saisie=unique("+10 à 15 jours", "24 heures", "2 mois", "6 mois de traitement prolongé")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("ioa-d3-ent1", "156-01", "maladies", "IOA : définitions", "match", 2,
    "Infection ostéo-articulaire et définition : appariez.",
    ["Appariement"],
    ["Os", "Articulation"],
    "Définitions",
    "Infections ostéo-articulaires : arthrite septique (infection de la cavité articulaire), ostéomyélite (infection hématogène de l’os, métaphyse des os longs chez l’enfant), spondylodiscite (disque et plateaux vertébraux adjacents), ostéite (infection osseuse par contiguïté ou inoculation : post-traumatique, pied diabétique, ostéosynthèse), infection sur prothèse.",
    PILLY, saisie=appariement(("Spondylodiscite", "Disque et plateaux vertébraux"), ("Ostéomyélite", "Os par voie hématogène"), ("Arthrite septique", "Cavité articulaire"), ("Ostéite", "Os par contiguïté ou inoculation"))))
C(Carte("ioa-d3-spo1", "156-16", "imagerie", "Spondylodiscite : IRM", "multiple", 2,
    "Spondylodiscite : signes IRM ?",
    ["Hypersignal T2 du disque", "Prise de contraste", "Abcès paravertébral"],
    ["Rachis", "Infection"],
    "IRM",
    "Spondylodiscite : IRM rachidienne examen de référence : hyposignal T1, hypersignal T2 du disque et des plateaux adjacents, prise de contraste, abcès épiduraux ou paravertébraux ; hémocultures, biopsie discovertébrale si hémocultures négatives, échocardiographie si germe à tropisme endocardique, recherche de la porte d’entrée, sérologie Brucella selon le contexte.",
    PILLY, saisie=multiple("+Hypersignal T2 du disque", "+Prise de contraste", "+Abcès paravertébral", "Pincement discal isolé sans œdème", "Hyposignal T2 du disque normal")))

# --- couverture 2026-12 (vague 37) ---
C(Carte("ioa-e3-mat1", "156-04", "germes", "IOA sur matériel : germes", "multiple", 2,
    "Infection de prothèse articulaire : germes fréquents ?",
    ["Staphylocoques à coagulase négative", "Staphylococcus aureus", "Cutibacterium acnes"],
    ["Prothèse", "Os"],
    "Germes",
    "Agents des IOA : S. aureus (première cause, tous terrains) ; staphylocoques à coagulase négative et Cutibacterium acnes (infections sur matériel, épaule) ; streptocoques, entérobactéries ; Kingella kingae (enfant < 4 ans) ; Salmonella (drépanocytose) ; Pasteurella (morsure) ; gonocoque (arthrite de l’adulte jeune).",
    SPILF, saisie=multiple("+Staphylocoques à coagulase négative", "+Staphylococcus aureus", "+Cutibacterium acnes", "Kingella kingae", "Streptococcus pneumoniae")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("ioa-f3-oste1", "156-17", "imagerie", "Ostéite du pied diabétique : imagerie", "unique", 3,
    "Pied diabétique, suspicion d’ostéite, radiographie normale : examen ?",
    ["IRM du pied"],
    ["Pied", "Os"],
    "Imagerie",
    "Ostéite et ostéomyélite : ostéomyélite aiguë de l’enfant (fièvre, douleur métaphysaire, boiterie, impotence) ; ostéite chronique de l’adulte (fistule, plaie chronique, matériel) ; pied diabétique : contact osseux au stylet, orteil « en saucisse » ; radiographie normale au début (signes à 2-3 semaines) : IRM (examen de référence), biopsie osseuse pour documentation microbiologique.",
    IWGDF, saisie=unique("+IRM du pied", "Échographie", "Scintigraphie thyroïdienne", "Radiographie répétée le lendemain")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("ioa-g3-pon1", "156-10", "biologie", "Arthrite septique : ponction", "multiple", 2,
    "Arthrite septique suspectée : analyses du liquide articulaire ?",
    ["Cytologie", "Culture", "Recherche de microcristaux"],
    ["Articulation", "Infection"],
    "Ponction",
    "Arthrite septique : ponction articulaire avant antibiotique : cytologie (liquide inflammatoire, souvent > 50 000 éléments/mm³ à polynucléaires), examen direct et culture (flacons d’hémoculture), recherche de microcristaux ; hémocultures ; antibiothérapie probabiliste IV, lavage articulaire.",
    PILLY, saisie=multiple("+Cytologie", "+Culture", "+Recherche de microcristaux", "Dosage du facteur rhumatoïde", "Dosage de la TSH")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("ioa-i3-cpl1", "156-11", "complications", "Arthrite septique : complications", "multiple", 2,
    "Arthrite septique traitée tardivement : séquelles possibles ?",
    ["Destruction du cartilage", "Ostéite de contiguïté", "Troubles de croissance chez l’enfant"],
    ["Articulation", "Infection"],
    "Complications",
    "Complications d’une arthrite septique : destruction du cartilage puis arthrose, ostéite de contiguïté, sepsis, localisations secondaires, enraidissement ; chez l’enfant : troubles de croissance, luxation de hanche ; le pronostic dépend de la rapidité du traitement.",
    PILLY, saisie=multiple("+Destruction du cartilage", "+Ostéite de contiguïté", "+Troubles de croissance chez l’enfant", "Psoriasis secondaire", "Hypothyroïdie")))

# --- couverture 2026-12 (vague 42) ---
C(Carte("ioa-j3-spd1", "156-16", "imagerie", "Spondylodiscite : examens", "multiple", 2,
    "Spondylodiscite : examens complémentaires ?",
    ["IRM de tout le rachis avec injection", "Hémocultures", "Échocardiographie si germe à tropisme endocardique"],
    ["Dos", "Infection"],
    "Disque",
    "IRM de tout le rachis avec injection (hypersignal T2 du disque et des plateaux adjacents, recherche d’épidurite), hémocultures répétées, ponction-biopsie discovertébrale si hémocultures négatives (bactériologie, histologie), échocardiographie si germe à tropisme endocardique, recherche de la porte d’entrée, sérologie Brucella selon le contexte.",
    PILLY, saisie=multiple("+IRM de tout le rachis avec injection", "+Hémocultures", "+Échocardiographie si germe à tropisme endocardique", "Scintigraphie thyroïdienne", "Électromyogramme")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("ioa-k3-urg1", "156-13", "imagerie", "Spondylodiscite : urgence diagnostique", "truefalse", 2,
    "Spondylodiscite : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Dos", "Fièvre"],
    "IRM",
    "L’IRM rachidienne est l’examen de référence de la spondylodiscite : elle montre l’atteinte discovertébrale, un abcès paravertébral, une épidurite, un risque de compression neurologique ; les radiographies sont normales au début ; Staphylococcus aureus est le germe le plus fréquent et doit faire rechercher une endocardite par échocardiographie ; urgence en cas de complication neurologique.",
    PILLY, saisie=vrai_faux("V IRM : examen de référence | Radiographie : examen de référence", "V Radiographies normales au début | Radiographies anormales dès le premier jour", "F Streptocoque : germe le plus fréquent | Staphylococcus aureus : germe le plus fréquent")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("ioa-m3-ost1", "156-17", "signes", "Ostéomyélite aiguë de l’enfant", "truefalse", 2,
    "Douleur métaphysaire fébrile de l’enfant, siège et imagerie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Os", "Enfant"],
    "Ostéomyélite",
    "Ostéomyélite aiguë de l’enfant : douleur osseuse intense localisée à une métaphyse (fémur distal, tibia proximal : « près du genou, loin du coude »), fièvre, boiterie ou refus d’appui, sans épanchement articulaire au début ; les radiographies sont normales pendant 10 à 15 jours (signes à 2-3 semaines) ; l’IRM montre précocement l’œdème médullaire ; Staphylococcus aureus, Kingella kingae avant 4 ans.",
    SFP, saisie=vrai_faux("V Siège métaphysaire | Siège diaphysaire", "V Radiographies normales au début | Radiographies anormales au premier jour", "F Épanchement articulaire habituel au début | Pas d’épanchement articulaire au début")))

# --- couverture 2026-12 (vague 46) ---
C(Carte("ioa-n3-as1", "156-11", "complications", "Arthrite septique : complications", "multiple", 2,
    "Arthrite septique aiguë : complications ?",
    ["Destruction cartilagineuse", "Ostéite de contiguïté", "Troubles de croissance chez l’enfant", "Endocardite"],
    ["Articulation", "Infection"],
    "Complications",
    "Complications d’une arthrite septique : sepsis, localisations secondaires (endocardite), destruction cartilagineuse puis arthrose, ankylose, ostéite de contiguïté, luxation de hanche et troubles de croissance chez l’enfant (atteinte du cartilage de croissance) ; le pronostic dépend de la rapidité du traitement (lavage articulaire, antibiothérapie).",
    PILLY, saisie=multiple("+Destruction cartilagineuse", "+Ostéite de contiguïté", "+Troubles de croissance chez l’enfant", "+Endocardite", "Chondrocalcinose secondaire", "Polyglobulie")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("ioa-o3-ost1", "156-17", "signes", "Ostéomyélite aiguë de l’enfant", "truefalse", 2,
    "Ostéomyélite aiguë de l’enfant : germes, siège et imagerie, vrai ou faux ?",
    ["Vrai/Faux"],
    ["Os", "Enfant"],
    "Ostéomyélite",
    "Ostéomyélite aiguë de l’enfant : douleur osseuse intense localisée à une métaphyse (fémur distal, tibia proximal), fièvre, boiterie ou impotence ; Staphylococcus aureus surtout, Kingella kingae avant 4 ans ; les radiographies sont normales pendant 10 à 15 jours (signes à 2-3 semaines), l’IRM montre précocement l’œdème médullaire ; hémocultures avant antibiotiques.",
    SFP, saisie=vrai_faux("V Siège métaphysaire | Siège diaphysaire", "V Kingella kingae avant 4 ans | Kingella kingae après 15 ans", "F Radiographie anormale dès J1 | Radiographie normale les 10 premiers jours")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("ioa-s3-epi1", "156-13", "complications", "Spondylodiscite : complication", "unique", 2,
    "Spondylodiscite : complication neurologique urgente ?",
    ["Épidurite avec compression médullaire"],
    ["Rachis", "Infection"],
    "Complication",
    "Spondylodiscite : rachialgie inflammatoire fébrile avec raideur segmentaire ; IRM, qui montre l’atteinte discovertébrale et les abcès ; hémocultures, ponction-biopsie ; Staphylococcus aureus doit faire rechercher une endocardite par échocardiographie ; épidurite avec un risque de compression neurologique : urgence en cas de complication neurologique.",
    PILLY, saisie=unique("+Épidurite avec compression médullaire", "Polyneuropathie sensitive périphérique distale", "Méningite aseptique", "Migraine")))
C(Carte("ioa-s3-cel1", "156-10", "seuils", "Arthrite septique : liquide", "unique", 2,
    "Arthrite septique : cellularité typique du liquide articulaire ?",
    ["Plus de 50 000/mm³, polynucléaires"],
    ["Articulation", "Ponction"],
    "Cellularité",
    "Arthrite septique aiguë : monoarthrite à début brutal, fébrile, frissons fréquents mais inconstants ; ponction articulaire avant antibiotique : liquide trouble, souvent > 50 000 éléments/mm³ à polynucléaires altérés, examen direct et culture ; hémocultures ; antibiothérapie probabiliste IV et lavage selon les cas.",
    PILLY, saisie=unique("+Plus de 50 000/mm³, polynucléaires", "Moins de 2 000/mm³, liquide mécanique", "Prédominance de lymphocytes, 5 000/mm³", "Liquide hémorragique sans cellule")))
C(Carte("ioa-s3-bdv1", "156-14", "biologie", "Spondylodiscite : documentation", "unique", 2,
    "Spondylodiscite, hémocultures négatives : examen pour documenter le germe ?",
    ["Biopsie disco-vertébrale"],
    ["Rachis", "Germe"],
    "Documentation",
    "Spondylodiscite : rachialgie inflammatoire fébrile, IRM ; documentation par hémocultures, puis biopsie disco-vertébrale si négatives ; rechercher une porte d’entrée (urinaire, cutanée, dentaire, endocardite) ; tout déficit neurologique impose un avis chirurgical en urgence (compression médullaire imposant une prise en charge urgente).",
    SPILF, saisie=unique("+Biopsie disco-vertébrale", "Scintigraphie osseuse au technétium", "Sérologies bactériennes multiples", "ECBU seul")))
C(Carte("ioa-s3-met1", "156-17", "signes", "Ostéomyélite de l’enfant : siège", "unique", 2,
    "Ostéomyélite aiguë de l’enfant : localisation la plus fréquente ?",
    ["Métaphyse du fémur distal"],
    ["Enfant", "Os"],
    "Siège",
    "Ostéomyélite aiguë de l’enfant : douleur métaphysaire fébrile, près du genou, loin du coude (fémur distal, tibia proximal) ; staphylocoque doré, Kingella kingae avant 4 ans ; radiographie normale au début (signes à 2-3 semaines), l’IRM montre précocement l’œdème médullaire.",
    SFP, saisie=unique("+Métaphyse du fémur distal", "Diaphyse de l’humérus", "Rachis cervical supérieur", "Épiphyse du radius distal")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("ioa-u3-pie1", "156-18", "imagerie", "Pied diabétique : ostéite", "unique", 2,
    "Pied diabétique, plaie d’orteil : examen de première intention pour une ostéite ?",
    ["Radiographie standard"],
    ["Os", "Diabète"],
    "Examen",
    "Ostéite du pied diabétique : contact osseux au stylet, orteil « en saucisse » ; radiographie standard en première intention (répétée), IRM si doute ; documentation par biopsie osseuse (pas d’écouvillonnage superficiel) ; antibiothérapie prolongée ; décharge.",
    IWGDF, saisie=unique("+Radiographie standard", "Scintigraphie d’emblée", "Écouvillonnage de la plaie", "Échographie")))

# --- questions nouvelles v69 ---
C(Carte("v69-156-01", "156-07", "prises-en-charge", "Ponction et AVK", "unique", 6,
    "Arthrite aiguë fébrile sous AVK, INR à {2,1-2,9} : ponctionner ?",
    ["Oui, sans arrêter l’AVK"],
    ["Urgence infectieuse", "INR dans la cible"],
    "Risque hémorragique faible",
    "Un anticoagulant dans la cible ne contre-indique pas la ponction : le risque de laisser évoluer une arthrite septique est bien supérieur.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Oui, sans arrêter l’AVK", "Non, attendre 5 jours", "Non, scanner d’abord", "Oui, après vitamine K")))
C(Carte("v69-156-02", "156-07", "imagerie", "Articulation profonde", "unique", 4,
    "Arthrite de hanche suspectée : comment guider la ponction ?",
    ["Échographie"],
    ["Articulation profonde", "Épanchement à voir"],
    "Repérer le liquide",
    "La hanche est trop profonde pour être ponctionnée à l’aveugle : l’échographie (ou la radioscopie) repère l’épanchement et guide l’aiguille.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Échographie", "Palpation seule", "Arthroscopie", "Électromyogramme")))

# --- questions nouvelles v70, lot 1 ---
C(Carte("v70-156-01", "156-01", "maladies", "Infections ostéo-articulaires", "unique", 5,
    "Infection de l’os après fracture ouverte : quel terme ?",
    ["Ostéite"],
    ["Inoculation directe", "Pseudarthrose septique"],
    "Diagnostic",
    "Ostéite : inoculation ou contiguïté ; ostéomyélite : voie hématogène.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Ostéite", "Ostéomyélite hématogène", "Arthrite", "Spondylodiscite")))
C(Carte("v70-156-02", "156-05", "signes", "Infections ostéo-articulaires", "unique", 5,
    "Bébé qui ne bouge plus un bras, fébrile : que craindre ?",
    ["Ostéoarthrite d’épaule"],
    ["Pseudoparalysie", "Échographie"],
    "Sémiologie",
    "La pseudoparalysie fébrile du nourrisson est une infection ostéoarticulaire jusqu’à preuve du contraire.",
    ("GPIP-SFP · Infections ostéo-articulaires de l’enfant", "https://gpip.sfpediatrie.com"), saisie=unique("+Ostéoarthrite d’épaule", "Pronation douloureuse", "Torticolis", "Scoliose")))
C(Carte("v70-156-03", "156-05", "signes", "Infections ostéo-articulaires", "unique", 5,
    "Mal perforant du pied où le stylet touche l’os : quelle complication ?",
    ["Ostéite probable"],
    ["Mal perforant", "Radiographie"],
    "Sémiologie",
    "Un contact osseux rugueux au stylet a une forte valeur prédictive d’ostéite.",
    ("GPIP-SFP · Infections ostéo-articulaires de l’enfant", "https://gpip.sfpediatrie.com"), saisie=unique("+Ostéite probable", "Artérite", "Neuropathie", "Gangrène gazeuse")))
C(Carte("v70-156-04", "156-06", "imagerie", "Infections ostéo-articulaires", "unique", 5,
    "Limite du scanner dans la spondylodiscite débutante ?",
    ["Moelle mal vue"],
    ["IRM préférée", "Épidurite"],
    "Imagerie",
    "Le scanner voit tard les érosions et mal l’épidurite ; il guide la biopsie.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Moelle mal vue", "Trop long", "Irradiation nulle", "Contre-indiqué par la fièvre")))
C(Carte("v70-156-05", "156-07", "biologie", "Ponction articulaire", "unique", 5,
    "Liquide articulaire trouble : que demander hors cytologie et culture ?",
    ["Recherche de cristaux"],
    ["Microscope polarisé", "Goutte possible"],
    "Biologie",
    "Cytologie, bactériologie, cristaux : l’un n’exclut pas l’autre.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Recherche de cristaux", "Dosage de l’urée", "Groupe sanguin", "Bilirubine")))
C(Carte("v70-156-06", "156-07", "prises-en-charge", "Ponction articulaire", "unique", 5,
    "Ponction articulaire à éviter à travers quelle peau ?",
    ["Peau infectée"],
    ["Inoculation", "Autre voie d’abord"],
    "Prise en charge",
    "Traverser une peau infectée inocule l’articulation ; changer de point de ponction.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Peau infectée", "Peau tatouée ancienne", "Peau pileuse", "Peau ridée")))
C(Carte("v70-156-07", "156-09", "etiologies", "Arthrite septique", "unique", 5,
    "Sujet jeune, arthrite, ténosynovites et pustules : germe ?",
    ["Gonocoque"],
    ["Bactériémie", "IST"],
    "Microbiologie",
    "La gonococcie disséminée associe arthrite, ténosynovites, pustules : ceftriaxone.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Gonocoque", "Kingella", "Pneumocoque", "Salmonelle")))
C(Carte("v70-156-08", "156-09", "etiologies", "Arthrite septique", "unique", 5,
    "Arthrite septique : principal facteur de risque articulaire local ?",
    ["Polyarthrite ou infiltration récente"],
    ["Terrain fragilisé", "Diabète, corticoïdes"],
    "Étiologie",
    "Polyarthrite rhumatoïde, prothèse, infiltration récente, diabète, immunodépression.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Polyarthrite ou infiltration récente", "Vitamine D", "Sport", "Grossesse")))
C(Carte("v70-156-09", "156-10", "biologie", "Arthrite septique", "unique", 5,
    "CRP normale à la 6e heure d’une arthrite aiguë : arthrite septique éliminée ?",
    ["Non, dosage trop précoce"],
    ["Ponction décisive", "Retard biologique"],
    "Principe",
    "Seule la ponction tranche ; CRP et leucocytes manquent de sensibilité au début.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Non, dosage trop précoce", "Non, sauf apyrexie", "Oui, dans tous les cas", "Oui, avec radiographie normale")))
C(Carte("v70-156-10", "156-13", "medicaments", "Spondylodiscite", "unique", 5,
    "Spondylodiscite à pyogènes : durée habituelle de l’antibiotique ?",
    ["6 semaines"],
    ["Étude DTS", "Relais oral possible"],
    "Repère",
    "Six semaines suffisent dans les formes à pyogènes sans complication.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+6 semaines", "7 jours", "2 semaines", "12 mois")))
C(Carte("v70-156-11", "156-14", "signes", "Spondylodiscite", "unique", 5,
    "Examen d’une spondylodiscite : mobilité du rachis ?",
    ["Raideur segmentaire"],
    ["Douleur à la percussion", "Contracture"],
    "Exploration",
    "Raideur rachidienne multidirectionnelle et douleur à la pression des épineuses.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+Raideur segmentaire", "Hyperlaxité", "Normale", "Raideur d’une hanche")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-156-12", "156-01", "signes", "Ostéite chronique", "unique", 6,
    "Fragment d’os mort au sein d’une ostéite : quel nom ?",
    ["Séquestre"],
    ["Scanner", "Foyer entretenu"],
    "Sémiologie",
    "Non vascularisé, il abrite le germe : l’antibiotique seul échoue, il faut l’exciser.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Séquestre", "Cal osseux", "Ostéophyte", "Géode")))
C(Carte("v70-156-13", "156-05", "germes", "Sacro-iliite infectieuse", "unique", 6,
    "Sacro-iliite, sueurs nocturnes, lait cru au Maghreb : quelle bactérie ?",
    ["Brucella"],
    ["Fièvre ondulante", "Maladie à déclaration"],
    "Microbiologie",
    "Fièvre de Malte : doxycycline et rifampicine 6 semaines.",
    ("GPIP-SFP · Infections ostéo-articulaires de l’enfant", "https://gpip.sfpediatrie.com"), saisie=unique("+Brucella", "Salmonella", "Listeria", "Yersinia")))
C(Carte("v70-156-14", "156-18", "signes", "Pied diabétique", "unique", 4,
    "Orteil diabétique rouge et gonflé « en saucisse » : que suspecter ?",
    ["Ostéite"],
    ["Plaie traînante", "Radiographie répétée"],
    "Sémiologie",
    "Contact osseux au stylet et érosions radiographiques le confirment.",
    ("IWGDF-IDSA 2023 · Infections du pied diabétique", "https://iwgdfguidelines.org"), saisie=unique("+Ostéite", "Goutte", "Psoriasis", "Gelure")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-156-15", "156-07", "complications", "Ponction articulaire", "unique", 7,
    "Ponction articulaire : quelle fréquence d’infection provoquée ?",
    ["≈ 1 sur 10 000"],
    ["Asepsie stricte", "Geste très sûr"],
    "Complication",
    "Le patient doit reconsulter si la douleur augmente.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+≈ 1 sur 10 000", "≈ 1 sur 10", "≈ 1 sur 50", "≈ 1 sur 100")))
C(Carte("v70-156-16", "156-07", "biologie", "Ponction articulaire", "unique", 7,
    "Culture d’un liquide articulaire : quel support améliore le rendement ?",
    ["Flacon d’hémoculture"],
    ["Ensemencement au lit", "Germe difficile"],
    "Biologie",
    "Un tube hépariné sert à la recherche de cristaux.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Flacon d’hémoculture", "Papier buvard", "Tube citraté", "Lame colorée")))
C(Carte("v70-156-17", "156-10", "signes", "Arthrite septique", "unique", 6,
    "Arthrite septique : quelle position prend le genou ?",
    ["Flessum"],
    ["Position antalgique", "Mobilisation impossible"],
    "Geste",
    "Le volume articulaire est maximal en légère flexion.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Flessum", "Hyperextension", "Rotation interne", "Valgus")))
C(Carte("v70-156-18", "156-13", "etiologies", "Spondylodiscite", "unique", 7,
    "Spondylodiscite lente du migrant, abcès du psoas, cyphose : quel agent ?",
    ["Tuberculose"],
    ["Mal de Pott", "Vertèbres dorsales"],
    "Étiologie",
    "La biopsie montre un granulome caséeux.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+Tuberculose", "Streptocoque B", "Gonocoque", "Candida")))
C(Carte("v70-156-19", "156-14", "signes", "Spondylodiscite", "unique", 6,
    "Spondylodiscite : quel étage du rachis est le plus touché ?",
    ["Lombaire"],
    ["Puis dorsal", "Douleur segmentaire"],
    "Sémiologie",
    "Forme cervicale : penser au toxicomane.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+Lombaire", "Cervical haut", "Sacré", "Coccygien")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-156-20", "156-05", "signes", "Infection ostéoarticulaire", "unique", 7,
    "Pied diabétique : quel aspect d’orteil évoque une ostéite ?",
    ["En saucisse"],
    ["Rouge et gonflé en entier", "Contact osseux"],
    "Sémiologie",
    "Radiographie, puis IRM si doute.",
    ("GPIP-SFP · Infections ostéo-articulaires de l’enfant", "https://gpip.sfpediatrie.com"), saisie=unique("+En saucisse", "En griffe", "En marteau", "Bleu et froid")))
C(Carte("v70-156-21", "156-09", "prises-en-charge", "Arthrite septique", "unique", 7,
    "Arthrite septique de hanche : comment évacuer le pus ?",
    ["Lavage chirurgical"],
    ["Articulation profonde", "Vascularisation de la tête"],
    "Prise en charge",
    "Arthrotomie ou arthroscopie, en urgence.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Lavage chirurgical", "Antibiotique local seul", "Infiltration", "Bandage serré")))
C(Carte("v70-156-22", "156-09", "medicaments", "Arthrite septique", "unique", 7,
    "Arthrite à staphylocoque doré sensible : quel antibiotique intraveineux ?",
    ["Céfazoline"],
    ["Méti-S", "Ou oxacilline"],
    "Antibiothérapie",
    "Vancomycine si méti-R ; relais oral possible ensuite.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Céfazoline", "Ceftazidime", "Colistine", "Doxycycline")))
C(Carte("v70-156-23", "156-10", "imagerie", "Arthrite septique", "unique", 7,
    "Arthrite septique au 2e jour : que montre la radiographie ?",
    ["Une interligne conservée"],
    ["Cliché de référence", "Retard radiologique"],
    "Imagerie",
    "Les érosions n’apparaissent qu’après plusieurs semaines.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Une interligne conservée", "Un pincement diffus", "Une destruction bipolaire", "Une ankylose")))
C(Carte("v70-156-24", "156-14", "imagerie", "Spondylodiscite", "unique", 7,
    "Spondylodiscite : quand la radiographie devient-elle anormale ?",
    ["Après 3 à 4 semaines"],
    ["Pincement discal", "IRM avant"],
    "Délai",
    "L’IRM est positive dès les premiers jours.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+Après 3 à 4 semaines", "Dès le premier jour", "Après 24 heures", "Après 6 mois")))
C(Carte("v70-156-25", "156-15", "complications", "Spondylodiscite", "unique", 7,
    "Spondylodiscite, douleur à l’extension de la cuisse : quelle complication ?",
    ["Abcès du psoas"],
    ["Hanche fléchie", "Scanner abdominal"],
    "Repère",
    "Drainage percutané si la collection est volumineuse.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+Abcès du psoas", "Fracture du col", "Hernie inguinale", "Sciatique")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-156-26", "156-06", "imagerie", "Infection ostéoarticulaire", "unique", 7,
    "Ostéite chronique : que nomme-t-on séquestre ?",
    ["Fragment d’os mort"],
    ["Dense au scanner", "Entretient la suppuration"],
    "Imagerie",
    "Il doit être retiré chirurgicalement.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Fragment d’os mort", "Abcès des parties molles", "Kyste synovial", "Corps étranger")))
C(Carte("v70-156-27", "156-13", "germes", "Spondylodiscite", "unique", 7,
    "Spondylodiscite d’un éleveur de chèvres, sueurs nocturnes : quel germe ?",
    ["Brucella"],
    ["Lait cru", "Fièvre ondulante"],
    "Microbiologie",
    "Doxycycline associée à rifampicine ou gentamicine.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+Brucella", "Kingella kingae", "Bartonella quintana", "Pasteurella multocida")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-156-28", "156-03", "sante-publique", "Infections ostéoarticulaires", "unique", 7,
    "Infection sur prothèse : quel germe à croissance lente donne une forme tardive ?",
    ["Cutibacterium acnes"],
    ["Épaule surtout", "Cultures 14 jours"],
    "Microbiologie",
    "Staphylocoques en tête.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Cutibacterium acnes", "Streptocoque A", "Méningocoque", "E. coli")))
C(Carte("v70-156-29", "156-06", "imagerie", "Infections ostéoarticulaires", "unique", 7,
    "Spondylodiscite : quel aspect du disque en IRM T2 ?",
    ["Hypersignal"],
    ["Pincement, œdème des plateaux", "Abcès épidural"],
    "Imagerie",
    "T1 : hyposignal des vertèbres.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Hypersignal", "Hyposignal", "Signal graisseux", "Aspect normal")))
C(Carte("v70-156-30", "156-11", "complications", "Arthrite septique", "unique", 7,
    "Arthrite septique négligée : en combien de jours le cartilage est-il détruit ?",
    ["Quelques jours"],
    ["Enzymes, pus", "Lavage urgent"],
    "Complication",
    "Pincement radiologique.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Quelques jours", "Quelques minutes", "Un an", "Dix ans")))
C(Carte("v70-156-31", "156-16", "biologie", "Infections ostéoarticulaires", "unique", 7,
    "Spondylodiscite : combien de jours d’hémocultures négatives avant la biopsie ?",
    ["Après 2 à 3 jours"],
    ["Sans antibiotique si possible", "Scanno-guidée"],
    "Délai",
    "Sauf choc ou signe neurologique.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+Après 2 à 3 jours", "Après 6 mois", "Le jour même toujours", "Jamais")))
C(Carte("v70-156-32", "156-18", "signes", "Pied diabétique", "unique", 7,
    "Plaie du pied : quel test au lit du malade évoque une ostéite ?",
    ["Contact osseux au stylet"],
    ["Pointe mousse", "Radio à répéter"],
    "Exploration",
    "Biopsie osseuse ensuite.",
    ("IWGDF-IDSA 2023 · Infections du pied diabétique", "https://iwgdfguidelines.org"), saisie=unique("+Contact osseux au stylet", "Monofilament", "Diapason", "Pression digitale")))
C(Carte("v70-156-33", "156-19", "etiologies", "Infections ostéoarticulaires", "unique", 7,
    "Ostéomyélite de l’enfant drépanocytaire : quelle bactérie particulière ?",
    ["Salmonella"],
    ["Asplénie fonctionnelle", "Diaphyse"],
    "Microbiologie",
    "Staphylocoque doré également.",
    ("GPIP-SFP · Infections ostéo-articulaires de l’enfant", "https://gpip.sfpediatrie.com"), saisie=unique("+Salmonella", "Pseudomonas", "Listeria", "Gonocoque")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-156-34", "156-02", "sante-publique", "Infections ostéoarticulaires", "unique", 7,
    "Arthrite septique de l’adulte : quelle articulation est la plus touchée ?",
    ["Genou"],
    ["Environ une fois sur deux", "Staphylocoque doré"],
    "Santé publique",
    "Mortalité ≈ 10 %.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Genou", "Épaule", "Hanche", "Poignet")))
C(Carte("v71-156-01", "156-09", "mecanismes", "Arthrite septique", "unique", 5,
    "Enzymes des neutrophiles dans l’articulation infectée : quel dégât en quelques jours ?",
    ["Destruction du cartilage"],
    ["Pincement articulaire précoce", "Séquelles"],
    "Dégât",
    "Le cartilage ne se répare pas : chaque jour de retard aggrave la raideur et l’arthrose.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Destruction du cartilage", "Rupture tendineuse", "Fonte musculaire", "Fracture de stress")))
C(Carte("v71-156-02", "156-09", "germes", "Arthrite gonococcique", "unique", 6,
    "Arthrite migratrice, dermatite et urétrite : quel germe ?",
    ["Gonocoque"],
    ["Diplocoque Gram négatif", "Femme jeune"],
    "Germe",
    "Les hémocultures et le liquide sont souvent négatifs : la PCR génitale fait le diagnostic. Ceftriaxone.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Gonocoque", "Streptocoque A", "Chlamydia", "Staphylocoque doré")))
C(Carte("v71-156-03", "156-09", "medicaments", "Arthrite à staphylocoque", "unique", 6,
    "Arthrite à staphylocoque sensible à la méticilline : quelle céphalosporine choisir ?",
    ["Céfazoline"],
    ["C1G injectable", "Alternative à la cloxacilline"],
    "Molécule",
    "C’est une céphalosporine de première génération, bien tolérée à forte dose. On passe ensuite à un relais oral.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Céfazoline", "Ceftazidime", "Céfixime", "Ceftriaxone")))
C(Carte("v71-156-04", "156-05", "maladies", "Os long de l’enfant", "unique", 5,
    "Hémoculture à S. aureus, métaphyse du tibia douloureuse à 7 ans : diagnostic ?",
    ["Ostéomyélite aiguë"],
    ["Près du genou, loin du coude", "IRM"],
    "Diagnostic",
    "La radiographie est normale au début : l’IRM montre l’œdème, parfois un abcès sous-périosté.",
    ("GPIP-SFP · Infections ostéo-articulaires de l’enfant", "https://gpip.sfpediatrie.com"), saisie=unique("+Ostéomyélite aiguë", "Arthrite septique", "Fracture de fatigue", "Ostéosarcome")))
C(Carte("v71-156-05", "156-05", "germes", "Germe du tout-petit", "unique", 6,
    "PCR du liquide articulaire à 14 mois : quelle bactérie trouve-t-on surtout ?",
    ["Kingella kingae"],
    ["6 mois à 4 ans", "Culture difficile"],
    "Bactérie",
    "Portage dans la gorge, tableau peu bruyant. Elle est sensible aux bêtalactamines.",
    ("GPIP-SFP · Infections ostéo-articulaires de l’enfant", "https://gpip.sfpediatrie.com"), saisie=unique("+Kingella kingae", "Staphylocoque doré", "Streptocoque B", "Gonocoque")))
C(Carte("v71-156-06", "156-05", "maladies", "Hanche fébrile", "unique", 5,
    "Hanche fébrile de l’enfant, épanchement à l’échographie : quel diagnostic ponctionner sans attendre ?",
    ["Arthrite septique"],
    ["Critères de Kocher", "Bloc opératoire"],
    "Diagnostic",
    "Une nécrose de la tête fémorale menace en quelques heures. On ponctionne et on lave.",
    ("GPIP-SFP · Infections ostéo-articulaires de l’enfant", "https://gpip.sfpediatrie.com"), saisie=unique("+Arthrite septique", "Synovite transitoire", "Ostéochondrite", "Épiphysiolyse")))
C(Carte("v71-156-07", "156-05", "signes", "Pseudo-paralysie", "unique", 7,
    "Nourrisson fébrile, membre supérieur immobile, Moro asymétrique : quelle infection ?",
    ["Ostéoarthrite d’épaule"],
    ["Passage par l’épiphyse", "Pas de paralysie vraie"],
    "Infection",
    "Avant 18 mois, des vaisseaux traversent le cartilage de croissance : l’os et l’articulation sont atteints ensemble.",
    ("GPIP-SFP · Infections ostéo-articulaires de l’enfant", "https://gpip.sfpediatrie.com"), saisie=unique("+Ostéoarthrite d’épaule", "Méningite", "Otite", "Pneumonie")))
C(Carte("v71-156-08", "156-05", "signes", "Contact osseux", "unique", 5,
    "Ulcère plantaire du diabétique, stylet butant sur l’os : que suspecter ?",
    ["Ostéite"],
    ["Biopsie osseuse", "IRM"],
    "Complication",
    "La radiographie peut être normale les premières semaines. La biopsie osseuse guide l’antibiotique.",
    ("GPIP-SFP · Infections ostéo-articulaires de l’enfant", "https://gpip.sfpediatrie.com"), saisie=unique("+Ostéite", "Phlébite", "Goutte", "Mycose")))
C(Carte("v71-156-09", "156-05", "germes", "Spondylodiscite du voyageur", "unique", 7,
    "Éleveur de chèvres, lombalgie fébrile ondulante : quelle bactérie ?",
    ["Brucella"],
    ["Lait cru, fromage frais", "Sérologie"],
    "Bactérie",
    "Le traitement associe doxycycline et rifampicine ou gentamicine, pendant plusieurs semaines.",
    ("GPIP-SFP · Infections ostéo-articulaires de l’enfant", "https://gpip.sfpediatrie.com"), saisie=unique("+Brucella", "Bartonella", "Borrelia", "Kingella")))
C(Carte("v71-156-10", "156-09", "etiologies", "Porte d’entrée locale", "unique", 5,
    "Arthrite septique du genou quinze jours après un geste : quel geste ?",
    ["Infiltration de corticoïdes"],
    ["Asepsie", "Moins de 1 sur 10 000"],
    "Geste",
    "Toute douleur fébrile après une infiltration impose une ponction. Une articulation déjà malade est plus exposée.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Infiltration de corticoïdes", "Radiographie", "Massage", "Prise de sang")))
C(Carte("v71-156-11", "156-05", "signes", "Orteil boudiné", "unique", 5,
    "À quoi ressemble l’orteil quand l’os infecté gonfle ?",
    ["En saucisse"],
    ["Rouge, gonflé", "Contact osseux"],
    "Aspect",
    "Radiographies répétées à deux semaines, puis IRM.",
    ("GPIP-SFP · Infections ostéo-articulaires de l’enfant", "https://gpip.sfpediatrie.com"), saisie=unique("+En saucisse", "En marteau", "En griffe", "Bleu et fin")))
C(Carte("v71-156-12", "156-18", "imagerie", "Os sous la plaie", "unique", 4,
    "Pied diabétique : que cherche la radiographie ?",
    ["Ostéite"],
    ["Érosion de la corticale", "Refaite à deux semaines"],
    "Lésion",
    "Normale les premiers jours : ne pas s’en contenter.",
    ("IWGDF-IDSA 2023 · Infections du pied diabétique", "https://iwgdfguidelines.org"), saisie=unique("+Ostéite", "Goutte", "Arthrose", "Ostéoporose")))
C(Carte("v71-156-13", "156-14", "sante-publique", "Bas du dos", "unique", 3,
    "Quelle partie du rachis infecte le plus souvent la spondylodiscite ?",
    ["Lombaire"],
    ["Puis thoracique", "Douleur nocturne"],
    "Partie",
    "L’étage cervical est plus rare mais plus dangereux.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+Lombaire", "Cervicale", "Sacrée", "Coccygienne")))
C(Carte("v71-156-14", "156-14", "imagerie", "Radio en retard", "unique", 5,
    "Quel retard a la radiographie sur l’infection du disque ?",
    ["Après 3 à 4 semaines"],
    ["IRM bien avant", "Disque pincé"],
    "Délai",
    "Une radio normale au début ne doit donc pas rassurer.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+Après 3 à 4 semaines", "Dès le premier jour", "Après 48 heures", "Après deux ans")))
C(Carte("v71-156-15", "156-14", "complications", "Jambes qui faiblissent", "unique", 4,
    "Quel signe rend une spondylodiscite chirurgicale en urgence ?",
    ["Déficit neurologique"],
    ["Épidurite", "IRM le jour même"],
    "Signe",
    "Rétention d’urine et anesthésie en selle comptent aussi.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+Déficit neurologique", "Fièvre à 39 °C", "CRP élevée", "Douleur nocturne")))
C(Carte("v71-156-16", "156-14", "imagerie", "Aiguille dans le disque", "unique", 4,
    "Quel prélèvement cherche le germe d’une spondylodiscite sans hémoculture positive ?",
    ["Biopsie disco-vertébrale"],
    ["Sous scanner", "Avant les antibiotiques"],
    "Prélèvement",
    "On en refait une seconde si la première reste stérile.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+Biopsie disco-vertébrale", "Ponction lombaire", "Myélogramme", "ECBU répété")))
C(Carte("v71-156-17", "156-17", "signes", "Stylet au fond de la plaie", "unique", 3,
    "Plaie du pied diabétique : le stylet touche l’os. Que suspecter ?",
    ["Ostéite"],
    ["Radiographie parfois normale au début", "IRM ensuite"],
    "Atteinte",
    "On prélève l’os en passant par la peau saine.",
    ("GPIP-SFP · Infections ostéo-articulaires de l’enfant", "https://gpip.sfpediatrie.com"), saisie=unique("+Ostéite", "Goutte", "Fracture de fatigue", "Phlébite")))
C(Carte("v71-156-18", "156-17", "imagerie", "Radiographie trop précoce", "unique", 5,
    "Enfant fébrile qui boite, radio normale : quand l’os sera-t-il visiblement atteint ?",
    ["10 à 15 jours"],
    ["Appositions périostées", "IRM bien plus tôt"],
    "Délai",
    "Une radio normale n’exclut donc rien.",
    ("GPIP-SFP · Infections ostéo-articulaires de l’enfant", "https://gpip.sfpediatrie.com"), saisie=unique("+10 à 15 jours", "Moins de 24 heures", "2 à 3 jours", "3 à 4 mois")))
C(Carte("v71-156-19", "156-17", "signes", "Près du genou", "unique", 3,
    "Ostéomyélite de l’enfant : quel endroit du squelette vient en tête ?",
    ["Métaphyse du fémur distal"],
    ["« Près du genou, loin du coude »", "Vaisseaux au flux lent"],
    "Siège",
    "On palpe chaque métaphyse chez un enfant fébrile qui boite.",
    ("GPIP-SFP · Infections ostéo-articulaires de l’enfant", "https://gpip.sfpediatrie.com"), saisie=unique("+Métaphyse du fémur distal", "Diaphyse du radius", "Corps vertébral", "Os du crâne")))
C(Carte("v71-156-20", "156-13", "imagerie", "Le disque s’allume", "unique", 1,
    "Quel examen montre l’hypersignal T2 d’un disque infecté ?",
    ["IRM rachidienne"],
    ["Avec gadolinium", "Tout le dos exploré"],
    "Examen",
    "Elle est positive dès les premiers jours.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+IRM rachidienne", "Radiographie de face", "Scintigraphie thyroïdienne", "Échographie des parties molles")))
C(Carte("v71-156-21", "156-13", "imagerie", "Le cœur est peut-être la source", "unique", 1,
    "Spondylodiscite et souffle nouveau : quel examen ?",
    ["Échocardiographie"],
    ["Endocardite associée", "Voie œsophagienne souvent"],
    "Examen",
    "Une endocardite est présente dans 10 à 30 % des cas.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+Échocardiographie", "Épreuve d’effort", "Coronarographie", "Holter tensionnel")))
C(Carte("v71-156-22", "156-13", "germes", "Cathéter de dialyse", "unique", 1,
    "Hémodialysé sur cathéter, disque infecté : quel germe en tête ?",
    ["Staphylococcus aureus"],
    ["Porte d’entrée cutanée", "Cocci en amas"],
    "Germe",
    "La peau et le cathéter sont sa porte d’entrée.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+Staphylococcus aureus", "Neisseria meningitidis", "Legionella pneumophila", "Helicobacter pylori")))
C(Carte("v71-156-23", "156-13", "maladies", "Disque pincé, plateaux rongés", "unique", 1,
    "Disque pincé et plateaux vertébraux érodés avec fièvre : quel diagnostic ?",
    ["Spondylodiscite"],
    ["Hémocultures", "IRM du dos entier"],
    "Diagnostic",
    "Une métastase respecte en général le disque.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+Spondylodiscite", "Discarthrose simple", "Métastase ostéocondensante", "Hémangiome vertébral")))
C(Carte("v71-156-24", "156-13", "complications", "Les jambes faiblissent", "unique", 2,
    "Infection du disque, jambes qui faiblissent : quelle complication ?",
    ["Épidurite avec compression médullaire"],
    ["Chirurgie de décompression", "IRM en urgence"],
    "Complication",
    "L’IRM et le chirurgien sont urgents.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+Épidurite avec compression médullaire", "Thrombose de la veine cave", "Névralgie crurale simple", "Myopathie aux corticoïdes")))
C(Carte("v71-156-25", "156-13", "maladies", "Mal de Pott", "unique", 1,
    "Mal de Pott : quelle maladie infectieuse ?",
    ["Tuberculose"],
    ["Évolution lente", "Abcès froid"],
    "Maladie",
    "L’abcès froid du psoas est évocateur.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+Tuberculose", "Brucellose", "Syphilis", "Lèpre")))
C(Carte("v71-156-26", "156-13", "germes", "Fromage au lait cru", "unique", 2,
    "Spondylodiscite après fromage de chèvre cru au Maghreb : quel germe ?",
    ["Brucella"],
    ["Fièvre ondulante", "Sérologie de Wright"],
    "Germe",
    "La fièvre est ondulante et sudorale.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+Brucella", "Listeria", "Yersinia", "Campylobacter")))
C(Carte("v71-156-27", "156-06", "mecanismes", "Os détaché au milieu du pus", "unique", 2,
    "Ostéomyélite chronique : que retire le chirurgien au centre de l’abcès ?",
    ["Fragment d’os mort"],
    ["Séquestre", "Antibiotique inefficace dedans"],
    "Élément",
    "Non vascularisé, il échappe aux antibiotiques.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Fragment d’os mort", "Cal vicieux", "Corps étranger métallique", "Nodule de cartilage")))
C(Carte("v71-156-28", "156-06", "imagerie", "Séquence STIR", "unique", 2,
    "Os infecté en séquence STIR : quel aspect ?",
    ["Hypersignal"],
    ["Œdème osseux", "Très sensible"],
    "Aspect",
    "L’eau de l’œdème brille.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Hypersignal", "Hyposignal", "Vide de signal", "Isosignal")))
C(Carte("v71-156-29", "156-14", "signes", "Une douleur qui ne dort pas", "unique", 2,
    "Infection discale : en quoi la douleur diffère-t-elle d’un lumbago ?",
    ["Inflammatoire, non soulagée par le repos"],
    ["Raideur rachidienne", "Fièvre inconstante"],
    "Caractère",
    "La fièvre manque dans près de la moitié des cas.",
    ("SPILF 2022 · Spondylodiscites infectieuses", "https://www.infectiologie.com"), saisie=unique("+Inflammatoire, non soulagée par le repos", "Mécanique, calmée par le décubitus", "Fulgurante, déclenchée par la toux", "Brève, limitée à l’effort")))
C(Carte("v71-156-30", "156-17", "imagerie", "Avant que la radio ne change", "unique", 2,
    "Ostéite du diabétique : quelle imagerie la montre avant la radiographie ?",
    ["IRM du pied"],
    ["Contact osseux au stylet", "Radiographie retardée de trois semaines"],
    "Imagerie",
    "Les clichés standards ne changent qu’après deux à trois semaines.",
    ("GPIP-SFP · Infections ostéo-articulaires de l’enfant", "https://gpip.sfpediatrie.com"), saisie=unique("+IRM du pied", "Échographie du pied", "Densitométrie du pied", "Doppler du pied")))
C(Carte("v71-156-31", "156-07", "prises-en-charge", "Un anticoagulant gênant ?", "unique", 2,
    "Genou chaud et fébrile sous warfarine, INR dans la cible : prélever sans attendre ?",
    ["Oui, sans arrêter l’AVK"],
    ["Aiguille fine et compression", "Urgence infectieuse"],
    "Réponse",
    "Le risque d’hémarthrose est faible dans la zone cible.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Oui, sans arrêter l’AVK", "Non, vitamine K d’abord", "Non, attendre un INR à 1", "Non, antibiotique d’épreuve")))
C(Carte("v71-156-32", "156-07", "imagerie", "Une articulation profonde", "unique", 1,
    "Articulation coxo-fémorale fébrile à prélever : quel guidage ?",
    ["Échographie"],
    ["Épanchement visible", "Sans irradiation"],
    "Guidage",
    "Elle montre l’épanchement et guide l’aiguille en temps réel.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Échographie", "Scintigraphie", "Palpation seule", "Endoscopie")))
C(Carte("v71-156-33", "156-07", "biologie", "Un microscope polarisant", "unique", 1,
    "Liquide synovial inflammatoire : quel examen au microscope oriente vers la goutte ?",
    ["Recherche de cristaux"],
    ["Lumière polarisée", "N’exclut pas une infection"],
    "Examen",
    "Leur présence n’élimine pas une arthrite septique associée.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Recherche de cristaux", "Dosage du facteur rhumatoïde", "Caryotype", "Électrophorèse")))
C(Carte("v71-156-34", "156-07", "prises-en-charge", "Où ne pas piquer", "unique", 1,
    "Contre-indication locale à un prélèvement articulaire : quel état des téguments ?",
    ["Peau infectée"],
    ["Risque d’inoculation", "Autre voie d’abord"],
    "Situation",
    "Traverser cette zone inoculerait des germes dans l’articulation.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Peau infectée", "Cicatrice ancienne", "Bronzage", "Varicosités")))
C(Carte("v71-156-35", "156-07", "sante-publique", "Rassurer avant de piquer", "unique", 1,
    "Prélèvement articulaire aseptique : quel risque d’arthrite septique annoncer ?",
    ["≈ 1 sur 10 000"],
    ["Asepsie stricte", "Geste sûr"],
    "Fréquence",
    "Une asepsie simple mais stricte suffit.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+≈ 1 sur 10 000", "≈ 1 sur 20", "≈ 1 sur 100", "≈ 1 sur 5")))
C(Carte("v71-156-36", "156-07", "biologie", "Un milieu plus riche", "unique", 2,
    "Liquide synovial septique : dans quel récipient l’ensemencer au lit du malade ?",
    ["Flacon d’hémoculture"],
    ["Aérobie et anaérobie", "Germes difficiles"],
    "Support",
    "On garde un tube stérile pour l’examen direct.",
    ("COFER · Référentiel de rhumatologie", "https://www.lecofer.org"), saisie=unique("+Flacon d’hémoculture", "Tube citraté", "Pot à urines", "Tube fluoré")))
C(Carte("v71-156-37", "156-01", "signes", "Un os sans vie", "unique", 2,
    "Îlot dense entouré d’un halo clair dans une infection osseuse chronique : quel nom ?",
    ["Séquestre"],
    ["Dévascularisé", "Ablation chirurgicale"],
    "Nom",
    "Les antibiotiques n’y pénètrent pas, il faut l’enlever.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Séquestre", "Cal osseux", "Ostéophyte", "Enchondrome")))
C(Carte("v71-156-38", "156-01", "maladies", "Le dos et la fièvre", "unique", 1,
    "Hypersignal de deux vertèbres et du coussinet qui les sépare, fièvre : quel diagnostic ?",
    ["Spondylodiscite"],
    ["Hémocultures avant antibiotique", "Endocardite à chercher"],
    "Diagnostic",
    "Le staphylocoque doré est le premier germe.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Spondylodiscite", "Hernie discale", "Tassement ostéoporotique", "Métastase vertébrale")))
C(Carte("v71-156-39", "156-01", "signes", "Près du genou", "unique", 1,
    "Infection osseuse aiguë de l’enfant : où le germe se fixe-t-il par le sang ?",
    ["Métaphyse des os longs"],
    ["Près du genou, loin du coude", "Vaisseaux à flux lent"],
    "Siège",
    "Le flux sanguin y est lent, près du cartilage de croissance.",
    ("CMIT · ECN Pilly, infections ostéo-articulaires", "https://www.infectiologie.com"), saisie=unique("+Métaphyse des os longs", "Diaphyse des os courts", "Corps des vertèbres", "Voûte du crâne")))
