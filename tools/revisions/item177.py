"""Item 177 · Prescription et surveillance des anti-infectieux chez l’adulte et l’enfant."""

from outils import Carte, Lot, appariement, curseur, intervalle, multiple, ordre, precision as P, tri, unique, vrai_faux

PILLY = ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com")
ANSM = ("ANSM · Liste des antibiotiques critiques, 2015", "https://ansm.sante.fr")
ANSMFQ = ("ANSM · Fluoroquinolones : restrictions d’utilisation, 2019", "https://ansm.sante.fr")
SPILF = ("SPILF-SFP-GPIP · Choix et durées d’antibiothérapie, 2021", "https://www.infectiologie.com")
CASFM = ("CA-SFM / EUCAST · Comité de l’antibiogramme de la Société française de microbiologie", "https://www.sfm-microbiologie.org")
CNR = ("CNS · Recommandations de prise en charge des personnes vivant avec le VIH", "https://cns.sante.fr")
GPIP = ("GPIP · Antibiothérapie de l’enfant", "https://www.gpip.fr")

LOT = Lot(items=[177], theme={177: "infectio"}, icone={177: "drug"}, etiquette={177: "Anti-infectieux"})
C = LOT.cartes.append

C(Carte("ainf-def", "177-01", "medicaments", "Définition d’un antibiotique", "truefalse", 1,
    "Antibiotique : vrai ou faux ?",
    ["Substance active sur les bactéries, bactéricide ou bactériostatique, sans effet antiviral"],
    ["Naturelle ou synthétique", "Toxicité sélective"],
    "Bactéries",
    "Un antibiotique est une substance d’origine naturelle ou synthétique qui détruit les bactéries (effet bactéricide) ou bloque leur multiplication (effet bactériostatique), en agissant sur une cible propre aux bactéries. Il n’a aucune activité sur les virus.",
    PILLY, saisie=vrai_faux("V Il peut être bactéricide ou bactériostatique | Il est bactéricide par définition", "F Il est actif sur les virus | Il est inactif sur les virus", "V Il peut être d’origine synthétique | Il est d’origine naturelle par définition", "V Il agit sur une cible bactérienne | Il agit sur une cible humaine")))
C(Carte("ainf-spectre", "177-02", "medicaments", "Spectre antibactérien", "multi", 2,
    "Spectre antibactérien : vrai pour quels éléments ?",
    ["Ensemble des espèces sensibles ; naturel ou acquis ; étroit ou large"],
    ["Intrinsèque", "Antibiogramme"],
    "Bactéries cibles",
    "Le spectre d’un antibiotique est l’ensemble des espèces bactériennes sur lesquelles il est actif. Le spectre naturel exclut les espèces naturellement résistantes (par exemple les entérocoques et Listeria pour les céphalosporines) ; les résistances acquises, variables selon les souches, imposent l’antibiogramme. Un spectre étroit limite l’impact sur le microbiote.",
    PILLY, saisie=multiple("+Ensemble des espèces bactériennes sensibles", "Indépendant des résistances acquises", "+Étroit ou large", "+Un spectre étroit épargne le microbiote", "Ensemble des effets indésirables", "Identique d’une souche à l’autre")))
C(Carte("ainf-classes", "177-03", "medicaments", "Classes d’antibiotiques", "match", 1,
    "Associe chaque molécule à sa classe.",
    ["Amoxicilline bêta-lactamine, gentamicine aminoside, ciprofloxacine fluoroquinolone, vancomycine glycopeptide"],
    ["Familles", "Mécanisme"],
    "Classe",
    "Principales classes : bêta-lactamines (pénicillines, céphalosporines, carbapénèmes, monobactames), aminosides, fluoroquinolones, macrolides, lincosamides, glycopeptides, sulfamides (cotrimoxazole), nitro-imidazolés, tétracyclines, oxazolidinones, polymyxines, fosfomycine, rifamycines.",
    PILLY, saisie=appariement(("Amoxicilline", "Bêta-lactamine"), ("Gentamicine", "Aminoside"), ("Ciprofloxacine", "Fluoroquinolone"), ("Vancomycine", "Glycopeptide"), ("Azithromycine", "Macrolide"))))
C(Carte("ainf-cibles", "177-04", "mecanismes", "Modes d’action", "match", 2,
    "Associe chaque classe à sa cible principale.",
    ["Bêta-lactamines : paroi ; aminosides : ribosome ; fluoroquinolones : ADN gyrase ; sulfamides : folates"],
    ["Toxicité sélective", "Bactéricidie"],
    "Cible",
    "Paroi (synthèse du peptidoglycane) : bêta-lactamines (protéines liant les pénicillines), glycopeptides, fosfomycine. Synthèse protéique (ribosome) : aminosides et tétracyclines (30S), macrolides, lincosamides et oxazolidinones (50S). ADN : fluoroquinolones (ADN gyrase et topoisomérase IV), nitro-imidazolés. Métabolisme des folates : sulfamides et triméthoprime. Membrane : polymyxines.",
    PILLY, saisie=appariement(("Bêta-lactamines", "Synthèse du peptidoglycane"), ("Aminosides", "Sous-unité 30S du ribosome"), ("Fluoroquinolones", "ADN gyrase"), ("Cotrimoxazole", "Synthèse des folates"))))
C(Carte("ainf-penicillines", "177-05", "medicaments", "Pénicillines", "match", 2,
    "Associe chaque pénicilline à son indication typique.",
    ["Péni G : syphilis ; péni M : staphylocoque méti-S ; amoxicilline : pneumocoque ; pipéracilline : Pseudomonas"],
    ["Inhibiteurs de bêta-lactamases", "Allergie"],
    "Pénicilline",
    "Pénicilline G ou V : streptocoques, syphilis (benzathine-pénicilline). Amoxicilline : streptocoques, pneumocoque, entérocoque, Listeria, E. coli sauvage. Pénicilline M (oxacilline, cloxacilline) : staphylocoque sensible à la méticilline. Amoxicilline-acide clavulanique : ajoute les producteurs de pénicillinase (staphylocoque méti-S, Haemophilus, Moraxella, anaérobies, entérobactéries). Pipéracilline-tazobactam : Pseudomonas aeruginosa. Effets indésirables : allergie (éruption sous amoxicilline au cours d’une mononucléose), diarrhée, colite à Clostridioides difficile, convulsions à forte dose.",
    PILLY, saisie=appariement(("Benzathine-pénicilline", "Syphilis précoce"), ("Cloxacilline", "Staphylocoque sensible à la méticilline"), ("Amoxicilline", "Pneumopathie à pneumocoque"), ("Pipéracilline-tazobactam", "Infection à Pseudomonas"))))
C(Carte("ainf-amox-ei", "177-05", "medicaments", "Effets indésirables de l’amoxicilline", "multi", 2,
    "Effets indésirables et interactions de l’amoxicilline ?",
    ["Allergie, éruption au cours d’une MNI, diarrhée, C. difficile, méthotrexate"],
    ["Allopurinol", "INR"],
    "Tolérance",
    "Amoxicilline : allergie immédiate (urticaire, anaphylaxie) ou retardée, éruption maculopapuleuse non allergique au cours d’une mononucléose infectieuse, diarrhée, colite à Clostridioides difficile (surtout avec l’acide clavulanique), hépatite cholestatique (amoxicilline-acide clavulanique), convulsions à forte dose. Interactions : méthotrexate (toxicité accrue), allopurinol (éruptions), anticoagulants oraux (hausse de l’INR).",
    PILLY, saisie=multiple("+Éruption au cours d’une mononucléose", "+Colite à Clostridioides difficile", "Baisse de l’INR sous AVK", "+Toxicité accrue du méthotrexate", "Rupture tendineuse", "Effet antabuse")))
C(Carte("ainf-c2g", "177-06", "medicaments", "Céphalosporines de 2e génération", "truefalse", 3,
    "Céfuroxime : vrai ou faux ?",
    ["C2G orale ou injectable, antibioprophylaxie, inactive sur entérocoques et Listeria"],
    ["Allergie croisée faible", "Spectre intermédiaire"],
    "C2G",
    "Le céfuroxime, céphalosporine de 2e génération (axétil per os, injectable), est actif sur streptocoques, staphylocoque méti-S, Haemophilus, Moraxella et certaines entérobactéries. Il est utilisé en antibioprophylaxie chirurgicale (avec la céfazoline, C1G) et en alternative dans certaines infections ORL. Comme toutes les céphalosporines, il est inactif sur les entérocoques et Listeria. Contre-indication : allergie grave aux céphalosporines.",
    PILLY, saisie=vrai_faux("V Il est utilisé en antibioprophylaxie chirurgicale | Il est contre-indiqué en antibioprophylaxie chirurgicale", "F Il est actif sur Listeria | Il est inactif sur Listeria", "F Il est actif sur les entérocoques | Il est inactif sur les entérocoques", "V Il existe sous forme orale | Il n’existe que sous forme injectable")))
C(Carte("ainf-c3g-orales", "177-07", "medicaments", "C3G orales", "multi", 3,
    "Céphalosporines de 3e génération orales : vrai pour quels éléments ?",
    ["Céfixime, cefpodoxime ; faible biodisponibilité, fort impact écologique, alternatives"],
    ["Spectre limité", "Antibiotique critique"],
    "C3G orale",
    "Céfixime et cefpodoxime : biodisponibilité faible, fort impact sur le microbiote (sélection d’entérobactéries productrices de BLSE). Le céfixime est peu actif sur le pneumocoque et le staphylocoque (utilisé dans certaines infections urinaires) ; le cefpodoxime est utilisable dans certaines infections ORL et respiratoires en cas d’allergie non grave à la pénicilline. Ce sont des antibiotiques critiques à réserver aux situations sans alternative.",
    ANSM, saisie=multiple("+Céfixime", "+Cefpodoxime", "Faible impact sur le microbiote", "+Faible biodisponibilité", "Actives sur Listeria", "Premier choix des angines")))
C(Carte("ainf-c3g-inj", "177-08", "medicaments", "C3G injectables", "match", 2,
    "Associe chaque C3G injectable à sa caractéristique.",
    ["Ceftriaxone : 1 fois par jour, méningite ; céfotaxime : 3 fois par jour ; ceftazidime : Pseudomonas"],
    ["Lithiase biliaire", "Calcium chez le nouveau-né"],
    "C3G",
    "Ceftriaxone : une injection par jour IV ou IM, longue demi-vie, méningites, pyélonéphrites, gonococcies, pneumonies graves, purpura fulminans ; effets : lithiase biliaire, encéphalopathie à forte dose ; contre-indiquée en association au calcium IV chez le nouveau-né. Céfotaxime : plusieurs injections quotidiennes, utilisé chez le nouveau-né. Ceftazidime (et céfépime, C4G) : actives sur Pseudomonas aeruginosa. Toutes favorisent la sélection de BLSE et la colite à C. difficile.",
    PILLY, saisie=appariement(("Ceftriaxone", "Une injection par jour"), ("Ceftazidime", "Pseudomonas aeruginosa"), ("Céfotaxime", "Plusieurs injections par jour"))))
C(Carte("ainf-aminosides", "177-09", "medicaments", "Aminosides", "multi", 2,
    "Aminosides : vrai pour quels éléments ?",
    ["Bactéricides concentration-dépendants, dose unique journalière, néphro et ototoxiques, courte durée"],
    ["Synergie avec les bêta-lactamines", "Myasthénie"],
    "Toxicité",
    "Gentamicine, amikacine, tobramycine : bactéricidie rapide concentration-dépendante, synergie avec les bêta-lactamines, inactifs sur les anaérobies. Indications : sepsis grave et choc septique, endocardite, pyélonéphrite grave, neutropénie fébrile, en association et pour une durée courte (1 à 3 jours, rarement plus de 5). Dose unique journalière. Toxicité rénale et cochléo-vestibulaire (irréversible) ; dosage du pic (efficacité) et de la résiduelle (toxicité). Prudence avec la myasthénie et les autres néphrotoxiques.",
    PILLY, saisie=multiple("+Néphrotoxicité", "+Ototoxicité", "+Dose unique journalière", "Durée prolongée", "Actifs sur les anaérobies", "Traitement prolongé de plusieurs semaines en monothérapie")))
C(Carte("ainf-fq-ei", "177-10", "medicaments", "Effets indésirables des fluoroquinolones", "multi", 1,
    "Effets indésirables des fluoroquinolones ?",
    ["Tendinopathie, photosensibilisation, QT long, confusion, neuropathie, anévrisme aortique"],
    ["Sujet âgé sous corticoïdes", "ANSM 2019"],
    "Tendinopathie",
    "Fluoroquinolones (ofloxacine, ciprofloxacine, lévofloxacine, moxifloxacine) : tendinopathies et ruptures (tendon d’Achille, risque majoré après 60 ans et sous corticoïdes), photosensibilisation, allongement du QT, troubles neuropsychiques (confusion, convulsions), neuropathies périphériques, dysglycémies, anévrisme et dissection aortiques, effets parfois persistants et invalidants. Contre-indications : enfant en croissance, grossesse, antécédent de tendinopathie sous fluoroquinolone. Interactions : sels de fer, calcium, magnésium, aluminium (absorption diminuée), autres médicaments allongeant le QT, AVK.",
    ANSMFQ, saisie=multiple("+Rupture du tendon d’Achille", "+Photosensibilisation", "+Allongement du QT", "Hyperthyroïdie", "Ototoxicité", "Hyperkaliémie")))
C(Carte("ainf-fq-ancien", "177-10", "medicaments", "Restrictions des fluoroquinolones", "sort", 3,
    "Fluoroquinolones : usage abandonné ou indication actuelle ?",
    ["Abandonné : cystite simple, bronchite ; actuel : infection urinaire masculine, PNA"],
    ["ANSM 2019", "Effets persistants"],
    "Restriction",
    "Depuis 2019 (ANSM, EMA), les fluoroquinolones ne doivent plus être utilisées dans les infections bénignes ou spontanément résolutives (cystite simple, exacerbation de BPCO légère, sinusite non compliquée, prévention de la turista), ni en cas d’antécédent d’effet grave. Elles restent indiquées dans l’infection urinaire masculine, la pyélonéphrite, certaines pneumonies (lévofloxacine en cas d’allergie) et infections ostéoarticulaires.",
    ANSMFQ, saisie=tri("Usage abandonné", "Indication actuelle", a=["Cystite simple de la femme", "Prévention de la diarrhée du voyageur", "Bronchite aiguë"], b=["Infection urinaire masculine", "Pyélonéphrite aiguë", "Pneumonie chez l’allergique à la pénicilline"])))
C(Carte("ainf-cotrimoxazole", "177-11", "medicaments", "Cotrimoxazole", "multi", 2,
    "Cotrimoxazole : vrai pour quels éléments ?",
    ["Pneumocystose, IU ; toxidermies graves, cytopénies, hyperkaliémie, interaction méthotrexate"],
    ["Déficit en G6PD", "Prophylaxie VIH"],
    "Sulfamide",
    "Sulfaméthoxazole-triméthoprime : infections urinaires et prostatites, traitement et prophylaxie de la pneumocystose et de la toxoplasmose (VIH, immunodéprimés). Effets : toxidermies graves (Stevens-Johnson, Lyell), cytopénies (anti-folates), hyperkaliémie, insuffisance rénale, hépatite. Contre-indications : allergie aux sulfamides, déficit en G6PD, nouveau-né (ictère nucléaire). Interactions : méthotrexate (toxicité médullaire), AVK, IEC ou sartans (hyperkaliémie).",
    PILLY, saisie=multiple("+Pneumocystose", "+Toxidermie grave", "Hypokaliémie", "+Interaction avec le méthotrexate", "Ototoxicité", "Effet antabuse")))
C(Carte("ainf-macrolides", "177-12", "medicaments", "Macrolides", "multi", 2,
    "Macrolides : vrai pour quels éléments ?",
    ["Intracellulaires, coqueluche, H. pylori ; QT long, inhibition du CYP3A4"],
    ["Inhibiteur du CYP3A4", "Ergotamine"],
    "Cytochrome",
    "Macrolides (érythromycine, clarithromycine, azithromycine, spiramycine) : bactéries intracellulaires (Legionella, Mycoplasma, Chlamydia), coqueluche, Campylobacter, Helicobacter pylori (clarithromycine), toxoplasmose de la femme enceinte (spiramycine), streptocoques en cas d’allergie (résistance fréquente du pneumocoque). Effets : digestifs, allongement du QT. L’érythromycine et la clarithromycine inhibent le CYP3A4 : contre-indication avec ergotés, colchicine, certaines statines ; prudence avec AVK, ciclosporine, tacrolimus.",
    PILLY, saisie=multiple("+Légionellose", "+Allongement du QT", "+Interaction avec la colchicine", "Éradication de Candida", "Néphrotoxicité majeure", "Activité sur Pseudomonas")))
C(Carte("ainf-clindamycine", "177-13", "medicaments", "Clindamycine", "multi", 2,
    "Clindamycine : vrai pour quels éléments ?",
    ["Gram positif et anaérobies, effet anti-toxinique, alternative à la pénicilline, C. difficile"],
    ["Fasciite nécrosante", "Choc toxique"],
    "Inhibition de la synthèse protéique",
    "La clindamycine (lincosamide) est active sur les cocci à Gram positif (staphylocoques, streptocoques) et les anaérobies, avec une bonne diffusion osseuse et tissulaire. Elle inhibe la production de toxines : association dans les fasciites nécrosantes et les chocs toxiques. Alternative en cas d’allergie à la pénicilline (érysipèle, infections cutanées). Effet indésirable classique : diarrhée et colite à Clostridioides difficile.",
    PILLY, saisie=multiple("+Effet anti-toxinique", "Inactive sur les anaérobies", "+Colite à Clostridioides difficile", "+Alternative en cas d’allergie à la pénicilline", "Active sur les entérobactéries", "Traitement des méningites")))
C(Carte("ainf-metronidazole", "177-14", "medicaments", "Métronidazole", "multi", 2,
    "Métronidazole : vrai pour quels éléments ?",
    ["Anaérobies, C. difficile, parasites ; effet antabuse, neuropathie, goût métallique, AVK"],
    ["Nitro-imidazolé", "Alcool"],
    "Spectre",
    "Le métronidazole (nitro-imidazolé) est actif sur les bactéries anaérobies (Bacteroides, Clostridium, Clostridioides difficile) et des parasites (Giardia, amibes, Trichomonas) ; il traite la vaginose bactérienne. Effets : goût métallique, troubles digestifs, effet antabuse avec l’alcool, neuropathie périphérique et encéphalopathie en cas de traitement prolongé. Interaction : potentialisation des AVK.",
    PILLY, saisie=multiple("+Effet antabuse", "+Activité sur les anaérobies", "+Amibiase", "Baisse de l’effet des AVK", "Activité sur Pseudomonas", "Rupture tendineuse")))
C(Carte("ainf-vanco", "177-15", "medicaments", "Glycopeptides", "truefalse", 2,
    "Vancomycine : vrai ou faux ?",
    ["Gram positif dont SARM, IV ; per os pour C. difficile ; néphrotoxique, red man"],
    ["Dosage plasmatique", "Teicoplanine"],
    "Gram positif",
    "Glycopeptides (vancomycine, teicoplanine) : actifs uniquement sur les bactéries à Gram positif, dont le staphylocoque résistant à la méticilline et les entérocoques. Voie IV (concentration plasmatique surveillée), voie orale non absorbée réservée à la colite à Clostridioides difficile. Effets : néphrotoxicité (majorée par les aminosides), syndrome de l’homme rouge en cas de perfusion trop rapide, ototoxicité.",
    PILLY, saisie=vrai_faux("V Elle est active sur le SARM | Elle est inactive sur le SARM", "F Elle est active sur les bacilles à Gram négatif | Elle est inactive sur les bacilles à Gram négatif", "V La forme orale traite la colite à C. difficile | La forme orale traite les bactériémies", "V Une perfusion rapide donne un érythème du haut du corps | Une perfusion rapide est sans effet indésirable")))
C(Carte("ainf-antiviraux", "177-16", "medicaments", "Virus traitables", "multi", 1,
    "Virus pour lesquels il existe un traitement antiviral ?",
    ["HSV, VZV, CMV, grippe, VIH, VHB, VHC, SARS-CoV-2"],
    ["Pas pour la plupart des viroses", "Hépatites"],
    "Antiviraux",
    "Des antiviraux existent pour : HSV et VZV (aciclovir, valaciclovir), CMV (ganciclovir, valganciclovir, foscarnet, letermovir en prophylaxie), virus grippaux (oseltamivir), VIH (antirétroviraux), VHB (ténofovir, entécavir), VHC (antiviraux à action directe, guérison de plus de 95 %), SARS-CoV-2 chez les patients à risque (nirmatrelvir-ritonavir). Pas de traitement spécifique pour la plupart des viroses courantes (rhinovirus, EBV, entérovirus, HPV).",
    PILLY, saisie=multiple("+Virus de l’hépatite C", "+Cytomégalovirus", "Virus de la rougeole", "+Virus varicelle-zona", "Rhinovirus", "Virus d’Epstein-Barr de la mononucléose")))
C(Carte("ainf-carbapenemes", "177-17", "medicaments", "Carbapénèmes", "multi", 2,
    "Règles d’utilisation des carbapénèmes ?",
    ["Réservés aux infections graves à BLSE ou nosocomiales, réévaluation et désescalade"],
    ["Imipénème, méropénème, ertapénème", "Carbapénémases"],
    "Réserve",
    "Les carbapénèmes (imipénème, méropénème, ertapénème inactif sur Pseudomonas) ont le spectre le plus large des bêta-lactamines. Ils sont réservés aux infections graves documentées ou fortement suspectes à entérobactéries productrices de BLSE ou à bactéries multirésistantes, avec avis infectiologique, réévaluation à 48-72 h et désescalade dès que possible, pour limiter l’émergence d’entérobactéries productrices de carbapénémases.",
    ANSM, saisie=multiple("+Infections graves à BLSE", "+Réévaluation à 48-72 heures", "+Désescalade dès que possible", "Prescription sans réévaluation", "Cystite simple", "Première intention de l’angine")))
C(Carte("ainf-herpes", "177-18", "medicaments", "Antiviraux anti-herpès", "match", 2,
    "Associe chaque situation à l’antiviral adapté.",
    ["Encéphalite herpétique : aciclovir IV ; zona : valaciclovir ; HSV résistant : foscarnet"],
    ["Adaptation rénale", "Hydratation"],
    "HSV et VZV",
    "Molécules actives sur HSV et VZV : aciclovir (IV pour l’encéphalite herpétique, la varicelle grave ou de l’immunodéprimé), valaciclovir et famciclovir per os (zona, herpès récurrent). En cas de résistance : foscarnet. Adapter la posologie à la fonction rénale ; hydrater lors de l’aciclovir IV (néphropathie cristalline).",
    PILLY, saisie=appariement(("Encéphalite herpétique", "Aciclovir intraveineux"), ("Zona ophtalmique de l’adulte", "Valaciclovir oral"), ("Herpès résistant à l’aciclovir", "Foscarnet"))))
C(Carte("ainf-arv", "177-19", "prises-en-charge", "Principes du traitement antirétroviral", "truefalse", 2,
    "Traitement antirétroviral, début et arrêt : vrai ou faux ?",
    ["Trithérapie, dès le diagnostic quels que soient les CD4, à vie, charge virale indétectable"],
    ["I = I", "Interactions"],
    "Trithérapie",
    "Le traitement antirétroviral associe en général 3 molécules de 2 classes (2 inhibiteurs nucléosidiques de la transcriptase inverse et 1 inhibiteur d’intégrase), débuté dès le diagnostic quel que soit le taux de CD4, poursuivi à vie, avec l’objectif d’une charge virale indétectable en moins de 6 mois. Une charge virale indétectable rend la transmission sexuelle nulle (indétectable = intransmissible). Observance et interactions (boosters inhibiteurs du CYP3A4) sont essentielles.",
    CNR, saisie=vrai_faux("V Il est débuté quel que soit le taux de CD4 | Il attend que les CD4 passent sous 200/mm³", "F Il peut s’arrêter quand la charge virale est indétectable | Il est poursuivi à vie", "V Il associe en général trois molécules | Il repose en général sur une molécule", "V Une charge virale indétectable empêche la transmission sexuelle | Une charge virale indétectable n’empêche pas la transmission sexuelle")))
C(Carte("ainf-resistance-csq", "177-20", "sante-publique", "Conséquences de la résistance", "multi", 1,
    "Conséquences de la résistance bactérienne aux antibiotiques ?",
    ["Échecs thérapeutiques, surmortalité, impasses, coûts, recours à des antibiotiques plus larges"],
    ["Cercle vicieux", "Une seule santé"],
    "Résistance",
    "Conséquences : échecs thérapeutiques, augmentation de la morbidité et de la mortalité (plusieurs milliers de décès par an en France), allongement des hospitalisations, coûts, recours à des antibiotiques à spectre plus large qui sélectionnent d’autres résistances (cercle vicieux), impasses thérapeutiques (bactéries hautement résistantes émergentes), menace pour la chirurgie, la chimiothérapie et la transplantation.",
    PILLY, saisie=multiple("+Échecs thérapeutiques", "+Surmortalité", "+Impasses thérapeutiques", "Recours à des spectres plus étroits", "Diminution des coûts", "Meilleure efficacité des vaccins")))
C(Carte("ainf-critiques", "177-21", "medicaments", "Antibiotiques générateurs de résistance", "sort", 2,
    "Antibiotique particulièrement générateur de résistance ou non ?",
    ["Générateurs : amoxicilline-clavulanate, C3G, fluoroquinolones"],
    ["ANSM 2015", "Microbiote"],
    "Pression de sélection",
    "Un antibiotique générateur de résistance exerce une forte pression de sélection sur le microbiote (spectre large, élimination digestive). L’ANSM désigne comme particulièrement générateurs de résistances l’amoxicilline-acide clavulanique, les céphalosporines (surtout de 3e génération, en particulier orales) et les fluoroquinolones ; les carbapénèmes sont des antibiotiques de dernier recours. Il faut les réserver aux situations sans alternative.",
    ANSM, saisie=tri("Fort pouvoir de sélection", "Pouvoir de sélection moindre", a=["Amoxicilline-acide clavulanique", "Céfixime", "Ciprofloxacine"], b=["Amoxicilline", "Pénicilline V", "Fosfomycine-trométamol"])))
C(Carte("ainf-grippe", "177-22", "medicaments", "Antiviraux de la grippe", "single", 2,
    "Antiviral de référence de la grippe en France ?",
    ["Oseltamivir"],
    ["Inhibiteur de neuraminidase", "Dans les 48 h"],
    "Neuraminidase",
    "L’oseltamivir (inhibiteur de la neuraminidase, per os) est indiqué chez les patients à risque de complications ou atteints de grippe grave, idéalement dans les 48 heures suivant le début des symptômes (sans limite de délai pour les formes graves hospitalisées), et en prophylaxie post-exposition chez les sujets à risque. Le zanamivir est une alternative inhalée.",
    PILLY, saisie=unique("+Oseltamivir", "Aciclovir", "Ribavirine", "Amantadine")))
C(Carte("ainf-cmi", "177-23", "methodologie", "CMI et antibiogramme", "truefalse", 3,
    "Évaluation de l’activité antibactérienne : vrai ou faux ?",
    ["CMI = plus faible concentration inhibant la croissance visible ; catégorisation S, R"],
    ["Concentration-dépendant", "Temps-dépendant"],
    "CMI",
    "La concentration minimale inhibitrice (CMI) est la plus faible concentration d’antibiotique inhibant la croissance bactérienne visible in vitro ; la CMB est la concentration bactéricide. L’antibiogramme (diffusion en gélose ou dilution) catégorise la souche en sensible, sensible à forte posologie ou résistante selon des seuils (CA-SFM, EUCAST). Pharmacodynamie : aminosides et fluoroquinolones sont concentration-dépendants (pic élevé), les bêta-lactamines temps-dépendantes (temps au-dessus de la CMI, administrations fractionnées ou continues).",
    CASFM, saisie=vrai_faux("V La CMI inhibe la croissance visible | La CMI tue 100 % des bactéries", "V Les bêta-lactamines sont temps-dépendantes | Les bêta-lactamines sont concentration-dépendantes", "F Les aminosides sont temps-dépendants | Les aminosides sont concentration-dépendants", "V L’antibiogramme catégorise la souche selon des seuils | L’antibiogramme catégorise la souche sans seuil")))
C(Carte("ainf-mecanismes-r", "177-24", "mecanismes", "Mécanismes de résistance", "match", 2,
    "Associe chaque résistance à son mécanisme.",
    ["BLSE : enzyme ; SARM : PLP modifiée ; perte de porine : imperméabilité ; pompe : efflux"],
    ["Naturelle ou acquise", "Plasmide"],
    "Mécanisme",
    "Quatre mécanismes : inactivation enzymatique (bêta-lactamases, BLSE, carbapénémases, enzymes modifiant les aminosides), modification de la cible (PLP2a codée par mecA chez le SARM, PLP modifiées du pneumocoque de sensibilité diminuée, méthylation ribosomale, mutation de la gyrase), diminution de la perméabilité (perte de porines), efflux actif. La résistance acquise résulte de mutations chromosomiques ou de l’acquisition de gènes mobiles (plasmides, transposons), transmissibles entre bactéries.",
    PILLY, saisie=appariement(("Entérobactérie productrice de BLSE", "Inactivation enzymatique"), ("Staphylocoque résistant à la méticilline", "Modification de la cible"), ("Perte de porines", "Imperméabilité"), ("Pompe d’efflux", "Excrétion active de l’antibiotique"))))
C(Carte("ainf-bon-usage", "177-25", "prises-en-charge", "Bon usage chez l’adulte", "multi", 1,
    "Règles de bon usage des antibiotiques chez l’adulte ?",
    ["Indication bactérienne, prélèvements avant, spectre étroit, réévaluation 48-72 h, durée courte"],
    ["Désescalade", "Pas de traitement des colonisations"],
    "Bon usage",
    "Bon usage : ne traiter que les infections bactériennes documentées ou probables (pas les viroses, ni les colonisations comme la bactériurie asymptomatique hors grossesse), prélèvements microbiologiques avant l’antibiotique si possible (sans retarder un sepsis grave), choix du spectre efficace le plus étroit, posologie et voie adaptées, réévaluation à 48-72 h avec désescalade et relais oral, durée la plus courte efficace, traçabilité de l’indication et de la durée.",
    SPILF, saisie=multiple("+Réévaluation à 48-72 heures", "+Spectre le plus étroit possible", "Durée la plus longue possible", "+Prélèvements avant traitement", "Traitement des bactériuries asymptomatiques", "Association de deux antibiotiques")))
C(Carte("ainf-durees", "177-25", "seuils", "Durées courtes", "match", 3,
    "Associe chaque infection à la durée d’antibiothérapie recommandée.",
    ["Cystite simple : dose unique ou 3-5 j ; PAC stable : 3 j ; PNA simple : 7 j"],
    ["SPILF 2021", "Moins c’est mieux"],
    "Durée",
    "Exemples de durées courtes (SPILF 2021, 2025 et 2026) : cystite simple, fosfomycine dose unique ou pivmécillinam 3 jours ; pneumonie communautaire non grave, 3 jours si le patient est stable à J3, 5 à 7 jours sinon ; pyélonéphrite simple, 7 jours (fluoroquinolone ou bêta-lactamine parentérale) à 10 jours ; érysipèle, 7 jours ; angine streptococcique, 6 jours d’amoxicilline ; prostatite aiguë, 14 jours.",
    SPILF, saisie=appariement(("Angine streptococcique sous amoxicilline", "6 jours"), ("Pneumonie non grave, stable à J3", "3 jours"), ("Érysipèle", "7 jours"), ("Prostatite aiguë", "14 jours"))))
C(Carte("ainf-antifongiques", "177-26", "medicaments", "Antifongiques des mycoses superficielles", "match", 2,
    "Associe chaque mycose superficielle au traitement adapté.",
    ["Onychomycose à dermatophyte : terbinafine ; muguet : amphotéricine B locale ; pityriasis versicolor : azolé local"],
    ["Teigne de l’enfant : griséofulvine", "Interactions des azolés"],
    "Antifongique",
    "Candidose buccale : antifongique local (amphotéricine B, miconazole), fluconazole oral si étendue ou œsophagienne. Candidose et dermatophytie de la peau glabre, pityriasis versicolor : azolés topiques (éconazole, kétoconazole). Onychomycose à dermatophyte avec atteinte matricielle : terbinafine orale (hépatotoxicité, troubles du goût), sinon vernis (amorolfine, ciclopirox). Teigne du cuir chevelu de l’enfant : griséofulvine (contre-indiquée pendant la grossesse, photosensibilisante) ou terbinafine. Les azolés systémiques inhibent le CYP3A4.",
    PILLY, saisie=appariement(("Onychomycose à dermatophyte avec atteinte matricielle", "Terbinafine orale"), ("Muguet du nourrisson", "Antifongique local"), ("Pityriasis versicolor", "Kétoconazole local"), ("Teigne microsporique de l’enfant", "Griséofulvine orale"))))
C(Carte("ainf-antiparasitaires", "177-27", "medicaments", "Antiparasitaires", "match", 2,
    "Associe chaque parasitose à son traitement.",
    ["Gale : ivermectine ; oxyurose : flubendazole ; bilharziose : praziquantel ; giardiose : métronidazole"],
    ["Paludisme", "Toxoplasmose"],
    "Parasite",
    "Ivermectine : gale (avec la perméthrine topique), anguillulose. Albendazole ou flubendazole : oxyurose, ascaridiose. Praziquantel : schistosomoses (bilharziose), téniasis. Métronidazole : giardiose, amibiase, trichomonose. Paludisme : artéméther-luméfantrine ou atovaquone-proguanil per os, artésunate IV dans les formes graves. Toxoplasmose : pyriméthamine-sulfadiazine.",
    PILLY, saisie=appariement(("Gale", "Ivermectine"), ("Oxyurose", "Flubendazole"), ("Bilharziose", "Praziquantel"), ("Giardiose", "Métronidazole"), ("Paludisme grave", "Artésunate IV"))))
C(Carte("ainf-enfant-germes", "177-28", "germes", "Bactéries de l’enfant", "match", 2,
    "Associe chaque infection de l’enfant à la bactérie la plus fréquente.",
    ["OMA : pneumocoque, Haemophilus ; angine : streptocoque A ; IU : E. coli ; ostéoarthrite < 4 ans : Kingella"],
    ["Vaccination", "Âge"],
    "Germe",
    "Bactéries les plus fréquentes chez l’enfant : pneumocoque et Haemophilus influenzae non typable (otite moyenne aiguë, sinusite, pneumonie), streptocoque du groupe A (angine, infections cutanées), Staphylococcus aureus (infections cutanées et ostéoarticulaires), Kingella kingae (infections ostéoarticulaires avant 4 ans), Escherichia coli (infections urinaires), méningocoque et pneumocoque (méningites). Chez le nouveau-né : streptocoque du groupe B, E. coli, Listeria.",
    GPIP, saisie=appariement(("Otite moyenne aiguë purulente", "Pneumocoque"), ("Angine érythémato-pultacée de 7 ans", "Streptocoque du groupe A"), ("Pyélonéphrite de la fillette", "Escherichia coli"), ("Arthrite septique à 18 mois", "Kingella kingae"))))
C(Carte("ainf-enfant-prescription", "177-29", "prises-en-charge", "Prescription chez l’enfant", "multi", 2,
    "Règles de prescription d’un antibiotique chez l’enfant ?",
    ["Dose en mg/kg selon le poids, sans dépasser la dose adulte, forme orale adaptée"],
    ["Pipette graduée en poids", "Molécules contre-indiquées"],
    "Poids",
    "Chez l’enfant : posologie en mg/kg/jour selon le poids, sans dépasser la dose adulte, nombre de prises adapté, forme galénique adaptée (suspension buvable avec pipette graduée en kg), goût et observance. Éviter les fluoroquinolones (cartilage de croissance, sauf exceptions), les tétracyclines avant 8 ans (coloration dentaire), le cotrimoxazole chez le nouveau-né.",
    GPIP, saisie=multiple("+Posologie en mg/kg", "+Pas plus que la dose adulte", "+Suspension buvable", "Tétracyclines dès 2 ans", "Posologie fixe quel que soit le poids", "Fluoroquinolones en première intention")))
C(Carte("ainf-nouveau-ne", "177-30", "prises-en-charge", "Antibiotiques chez le nouveau-né", "truefalse", 3,
    "Antibiothérapie du nouveau-né : vrai ou faux ?",
    ["Posologie selon âge gestationnel et postnatal ; voie IV ; amoxicilline, céfotaxime, gentamicine"],
    ["Immaturité rénale", "Ceftriaxone et calcium"],
    "Immaturité",
    "Chez le nouveau-né, la posologie dépend de l’âge gestationnel et de l’âge postnatal (immaturité rénale et hépatique), la voie IV est la règle. Infection néonatale bactérienne précoce : amoxicilline (streptocoque B, Listeria), céfotaxime, éventuellement gentamicine. La ceftriaxone est évitée en cas d’hyperbilirubinémie et contre-indiquée avec le calcium IV ; le cotrimoxazole est contre-indiqué (ictère nucléaire).",
    GPIP, saisie=vrai_faux("V La posologie dépend de l’âge gestationnel | La posologie est identique à celle de l’adulte", "V L’amoxicilline couvre Listeria | L’amoxicilline ne couvre pas Listeria", "F La ceftriaxone s’associe sans risque au calcium IV | La ceftriaxone est contre-indiquée avec le calcium IV", "F Le cotrimoxazole est recommandé | Le cotrimoxazole est contre-indiqué")))
C(Carte("ainf-enfant-bon-usage", "177-31", "prises-en-charge", "Bon usage chez l’enfant", "sort", 1,
    "Antibiotique indiqué ou non chez l’enfant ?",
    ["Pas d’antibiotique : rhinopharyngite, bronchiolite, OMA congestive, angine TDR négatif"],
    ["Viroses", "TDR angine"],
    "Virose",
    "Pas d’antibiotique pour les infections virales : rhinopharyngite (même avec rhinorrhée purulente), bronchiolite, bronchite, otite congestive ou séreuse, angine avec TDR négatif. Antibiotique (amoxicilline en première intention) pour : angine à TDR positif, OMA purulente avant 2 ans ou symptomatique après 2 ans, pneumonie bactérienne, infection urinaire fébrile. Durées courtes, vaccination pneumococcique et contre Haemophilus.",
    GPIP, saisie=tri("Antibiotique indiqué", "Pas d’antibiotique", a=["Angine à TDR positif", "OMA purulente à 14 mois", "Pyélonéphrite"], b=["Rhinopharyngite purulente", "Bronchiolite", "Otite congestive"])))
C(Carte("ainf-enfant-surveillance", "177-32", "prises-en-charge", "Surveillance sous antibiotique", "multi", 2,
    "Surveillance d’un enfant sous antibiothérapie ?",
    ["Réévaluation clinique à 48-72 h, tolérance, observance, adaptation aux prélèvements"],
    ["Fièvre persistante", "Pas de bilan systématique"],
    "48-72 h",
    "Surveillance : évolution clinique (apyrexie attendue en 48 à 72 heures, reconsultation si fièvre persistante ou aggravation), tolérance (troubles digestifs, éruption, allergie), observance et bonne administration, adaptation à l’antibiogramme si prélèvement. Pas de contrôle biologique systématique en ambulatoire.",
    GPIP, saisie=multiple("+Réévaluation à 48-72 heures", "+Tolérance digestive", "Arrêt dès l’apyrexie", "+Adaptation à l’antibiogramme", "NFS à J3", "ECBU de contrôle")))

# Reprise de l’historique des anciennes cartes de l’item.
HISTORIQUE = {
    "ainf-def": "edn-177-01-v58",
    "ainf-spectre": "edn-177-02-v58",
    "ainf-classes": "lot-177-03",
    "ainf-cibles": "lot-177-04",
    "ainf-penicillines": "lot-177-05",
    "ainf-c2g": "lot-177-06",
    "ainf-c3g-orales": "lot-177-07",
    "ainf-c3g-inj": "lot-177-08",
    "ainf-aminosides": "lot-177-09",
    "ainf-fq-ei": "lot-177-10",
    "ainf-cotrimoxazole": "lot-177-11",
    "ainf-macrolides": "lot-177-12",
    "ainf-clindamycine": "lot-177-13",
    "ainf-metronidazole": "lot-177-14",
    "ainf-vanco": "lot-177-15",
    "ainf-antiviraux": "lot-177-16",
    "ainf-carbapenemes": "lot-177-17",
    "ainf-herpes": "lot-177-18",
    "ainf-arv": "lot-177-19",
    "ainf-resistance-csq": "lot-177-20",
    "ainf-critiques": "lot-177-21",
    "ainf-grippe": "lot-177-22",
    "ainf-cmi": "lot-177-23",
    "ainf-mecanismes-r": "lot-177-24",
    "ainf-bon-usage": "lot-177-25",
    "ainf-antifongiques": "lot-177-26",
    "ainf-antiparasitaires": "lot-177-27",
    "ainf-enfant-germes": "lot-177-28",
    "ainf-enfant-prescription": "lot-177-29",
    "ainf-nouveau-ne": "lot-177-30",
    "ainf-enfant-bon-usage": "lot-177-31",
    "ainf-enfant-surveillance": "lot-177-32"
}
for carte in LOT.cartes:
    carte.historique = HISTORIQUE.get(carte.id, carte.historique)

# --- variantes 2026-12 ---
C(Carte("ainf-w-afong", "177-26", "medicaments", "Antifongiques", "single", 6,
    "Candidémie chez un patient instable : antifongique de première intention ?",
    ["Échinocandine"],
    ["Caspofungine", "IV", "Candida"],
    "Classe",
    "Candidémie : échinocandine (caspofungine, micafungine) en première intention, relais par fluconazole si souche sensible et patient stable ; ablation du cathéter, fond d’œil, échographie cardiaque. Aspergillose : voriconazole.",
    PILLY, saisie=unique("+Échinocandine", "Fluconazole oral", "Nystatine", "Terbinafine")))
C(Carte("ainf-w-enf1", "177-29", "medicaments", "Antibiothérapie de l’enfant", "single", 6,
    "Antibiotique oral chez l’enfant : mode de calcul de la dose ?",
    ["Selon le poids"],
    ["mg/kg/j", "Pipette", "Croissance"],
    "Posologie",
    "Enfant : posologie en mg/kg/j, sans dépasser la dose adulte ; formes galéniques adaptées (suspension, pipette graduée en kg) ; durée la plus courte efficace.",
    GPIP, saisie=unique("+Selon le poids", "Selon l’âge", "Dose adulte divisée par deux", "Selon la taille")))
C(Carte("ainf-w-enf2", "177-31", "medicaments", "Bon usage chez l’enfant", "single", 6,
    "Rhinopharyngite de l’enfant : antibiothérapie ?",
    ["Non indiquée"],
    ["Virale", "Résistance", "Spontanément résolutive"],
    "Bon usage",
    "Infections virales (rhinopharyngite, bronchiolite, angine à TDR négatif, OMA congestive) : pas d’antibiotique. Antibiotique ciblé, durée courte, réévaluation à 48-72 h.",
    SPILF, saisie=unique("+Non indiquée", "Amoxicilline 6 jours", "Céfixime", "Josamycine")))
C(Carte("ainf-w-def", "177-01", "medicaments", "Définition d’un antibiotique", "single", 6,
    "Antibiotique bactéricide : définition ?",
    ["Tue les bactéries"],
    ["Bactériostatique", "CMB", "Lyse"],
    "Activité",
    "Antibiotique : substance qui inhibe la croissance (bactériostatique) ou tue (bactéricide) les bactéries, à des concentrations compatibles avec l’usage chez l’homme ; CMI et CMB mesurent ces activités.",
    PILLY, saisie=unique("+Tue les bactéries", "Inhibe la croissance", "Stimule l’immunité", "Neutralise les toxines")))
C(Carte("ainf-w-spectre", "177-02", "medicaments", "Spectre antibactérien", "single", 6,
    "Vancomycine : spectre ?",
    ["Cocci à Gram positif"],
    ["Glycopeptide", "SARM", "Entérocoque"],
    "Bactéries cibles",
    "Spectre : ensemble des espèces naturellement sensibles. Vancomycine : Gram positif uniquement (SARM, entérocoques, C. difficile par voie orale), inactive sur les Gram négatifs.",
    PILLY, saisie=unique("+Cocci à Gram positif", "Bacilles à Gram négatif", "Anaérobies stricts à Gram négatif", "Bactéries intracellulaires")))
C(Carte("ainf-w-classes", "177-03", "medicaments", "Classes d’antibiotiques", "single", 6,
    "Ceftriaxone : classe d’antibiotiques ?",
    ["Céphalosporine de 3e génération"],
    ["Bêtalactamine", "Paroi", "Injectable"],
    "Famille",
    "Classes : bêtalactamines (pénicillines, céphalosporines, carbapénèmes), aminosides, fluoroquinolones, macrolides, glycopeptides, sulfamides, cyclines, nitro-imidazolés, oxazolidinones.",
    PILLY, saisie=unique("+Céphalosporine de 3e génération", "Carbapénème", "Aminoside", "Fluoroquinolone de deuxième génération")))
C(Carte("ainf-w-av", "177-16", "medicaments", "Antiviraux", "single", 6,
    "Virus disposant d’un traitement antiviral curatif ?",
    ["Hépatite C"],
    ["Guérison", "Antiviraux directs", "8-12 semaines"],
    "Infection guérissable",
    "Antiviraux disponibles : VIH, VHB, VHC (guérison avec les antiviraux directs), herpès (HSV, VZV), CMV, grippe, VRS (anticorps), SARS-CoV-2. Pas d’antiviral spécifique pour la rougeole ou l’EBV courant.",
    PILLY, saisie=unique("+Hépatite C", "Rougeole", "Rhinovirus", "Norovirus")))
C(Carte("ainf-w-resist", "177-20", "complications", "Conséquences de la résistance", "single", 6,
    "Résistance bactérienne aux antibiotiques : conséquence pour les patients ?",
    ["Impasses thérapeutiques"],
    ["Mortalité", "BMR", "Échec"],
    "Enjeu",
    "Résistance : échecs thérapeutiques, impasses (BHRe), recours à des antibiotiques plus toxiques ou coûteux, allongement des hospitalisations, surmortalité ; enjeu de santé publique mondial.",
    PILLY, saisie=unique("+Impasses thérapeutiques", "Baisse des coûts", "Allergies plus rares", "Diminution de la durée de séjour")))
C(Carte("ainf-w-risque", "177-21", "medicaments", "Antibiotiques générateurs de résistance", "single", 6,
    "Antibiotique à fort risque de résistance à éviter en première intention ?",
    ["Amoxicilline-acide clavulanique"],
    ["Spectre large", "Pression de sélection", "Critique"],
    "Pression de sélection",
    "Antibiotiques particulièrement générateurs de résistances (ANSM) : amoxicilline-acide clavulanique, C3G (surtout orales), fluoroquinolones ; à réserver aux situations où ils sont indispensables.",
    ANSM, saisie=unique("+Amoxicilline-acide clavulanique", "Amoxicilline", "Pénicilline V", "Fosfomycine trométamol en dose unique")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("ainf-z-af1", "177-26", "medicaments", "Antifongiques azolés", "truefalse", 5,
    "Antifongiques azolés systémiques : vrai ou faux ?",
    ["Vrai"],
    ["Cytochrome", "Interactions", "Grossesse"],
    "Pharmacologie",
    "Les azolés systémiques inhibent le CYP3A4 (nombreuses interactions : statines, anticalcineurines, anticoagulants oraux) ; le fluconazole est contre-indiqué pendant la grossesse ; relais par fluconazole d’une candidémie si souche sensible.",
    PILLY, saisie=vrai_faux("V Ils inhibent le CYP3A4 | Ils induisent fortement le CYP3A4",
                            "V Le fluconazole est évité pendant la grossesse | Le fluconazole est le traitement préféré pendant la grossesse",
                            "V Le fluconazole sert de relais si la souche est sensible | Le fluconazole est inactif sur Candida albicans")))
C(Carte("ainf-z-af2", "177-26", "medicaments", "Mycoses superficielles", "match", 5,
    "Associez la mycose au traitement de première intention.",
    ["Candidose buccale : antifongique local", "Dermatophytie de la peau glabre : azolé local", "Onychomycose à dermatophyte : terbinafine"],
    ["Muguet", "Tronc", "Ongle"],
    "Traitement",
    "Candidose buccale : traitement local (miconazole, amphotéricine B orale), fluconazole oral si étendue ; dermatophytie de la peau glabre : azolé ou ciclopirox local ; onychomycose à dermatophyte avec atteinte matricielle : terbinafine orale.",
    PILLY, saisie=appariement(("Candidose buccale peu étendue", "Antifongique local"), ("Dermatophytie de la peau glabre", "Azolé en crème"), ("Onychomycose matricielle à dermatophyte", "Terbinafine orale"))))
C(Carte("ainf-z-af3", "177-26", "medicaments", "Candidémie", "single", 5,
    "Candidémie à C. albicans, patient stabilisé, hémocultures négativées : relais oral ?",
    ["Fluconazole"],
    ["Désescalade", "Oral", "Azolé"],
    "Relais",
    "La candidémie se traite d’abord par échinocandine chez le patient instable, avec relais par fluconazole si souche sensible et état stabilisé ; retrait du cathéter et fond d’œil.",
    SPILF, saisie=unique("+Fluconazole", "Terbinafine", "Griséofulvine", "Nystatine orale")))

# --- couverture 2026-12 (vague 5) ---
C(Carte("ainf-s-enf1", "177-29", "medicaments", "Fluoroquinolones chez l’enfant", "single", 5,
    "Fluoroquinolones chez l’enfant : raison de les éviter ?",
    ["Toxicité sur le cartilage de croissance"],
    ["Arthropathie", "Tendons", "Exceptions"],
    "Contre-indication",
    "Antibiotique chez l’enfant : dose en mg/kg selon le poids sans dépasser la dose adulte, nombre de prises adapté, forme galénique adaptée (suspension), durée la plus courte efficace ; fluoroquinolones évitées (cartilage de croissance) et tétracyclines avant 8 ans (dents), sauf exceptions.",
    ANSM, saisie=unique("+Toxicité sur le cartilage de croissance", "Coloration définitive et irréversible des dents", "Néphrotoxicité tubulaire cumulative", "Ototoxicité cochléaire irréversible")))
C(Carte("ainf-s-enf2", "177-29", "medicaments", "Tétracyclines chez l’enfant", "single", 5,
    "Tétracyclines : âge avant lequel elles sont évitées ?",
    ["8 ans"],
    ["Dents", "Coloration", "Émail"],
    "Contre-indication",
    "Les tétracyclines sont évitées avant 8 ans (coloration définitive des dents, hypoplasie de l’émail), sauf exceptions : rickettsioses graves, et maladie de Lyme, où la HAS admet la doxycycline avant 8 ans depuis 2025.",
    ANSM, saisie=unique("+8 ans", "6 mois", "2 ans", "16 ans")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("ainf-q-enf1", "177-31", "medicaments", "OMA purulente", "single", 4,
    "OMA purulente de l’enfant : antibiotique de première intention ?",
    ["Amoxicilline"],
    ["Pénicilline", "Pneumocoque", "Première ligne"],
    "Traitement",
    "Pas d’antibiotique pour les infections virales (rhinopharyngite même avec rhinorrhée purulente, bronchiolite, OMA congestive, angine à TDR négatif) ; si indiqué, amoxicilline en première intention (OMA purulente, angine à TDR positif, pneumonie).",
    GPIP, saisie=unique("+Amoxicilline", "Ceftriaxone", "Azithromycine", "Ciprofloxacine")))
C(Carte("ainf-q-enf2", "177-31", "medicaments", "Fluoroquinolones enfant", "single", 6,
    "Classe antibiotique à éviter chez l’enfant en croissance ?",
    ["Fluoroquinolones"],
    ["Cartilage", "Tendons", "Croissance"],
    "Contre-indication",
    "Les fluoroquinolones sont évitées chez l’enfant (toxicité sur le cartilage de croissance) ; les cyclines sont en règle évitées avant 8 ans (coloration dentaire), sauf rickettsiose grave ou maladie de Lyme.",
    ANSM, saisie=unique("+Fluoroquinolones", "Pénicillines", "Céphalosporines de 3e génération", "Macrolides")))
C(Carte("ainf-q-enf3", "177-31", "medicaments", "Cyclines enfant", "single", 5,
    "Cyclines : âge avant lequel elles sont en règle évitées ?",
    ["8 ans"],
    ["Dents", "Coloration", "Émail"],
    "Âge",
    "Les cyclines sont en règle évitées avant 8 ans en raison de la coloration définitive des dents. Exceptions : rickettsioses graves, et maladie de Lyme (HAS 2025, doxycycline possible à tout âge dans l’érythème migrant).",
    ANSM, saisie=unique("+8 ans", "6 mois", "2 ans", "15 ans")))

# --- couverture 2026-12 (vague 8) ---
C(Carte("ainf-h-bu1", "177-25", "medicaments", "Antibiotiques : colonisation", "truefalse", 5,
    "Bon usage des antibiotiques chez l’adulte : vrai ou faux ?",
    ["Réévaluation à 48-72 h"],
    ["Désescalade", "Spectre"],
    "Bon usage",
    "Antibiotique seulement pour une infection bactérienne (pas les colonisations comme la bactériurie asymptomatique hors grossesse), prélèvements avant sans retarder un sepsis grave, spectre le plus étroit, réévaluation à 48-72 h avec désescalade, durée la plus courte validée.",
    SPILF, saisie=vrai_faux("V La bactériurie asymptomatique de la femme enceinte se traite | La bactériurie asymptomatique de la femme enceinte ne se traite pas",
                          "V Les prélèvements ne doivent pas retarder un sepsis grave | Les prélèvements priment sur l’antibiothérapie d’un choc septique",
                          "F Une colonisation de sonde urinaire impose un antibiotique | Une colonisation de sonde urinaire ne se traite pas")))

# --- couverture 2026-12 (vague 10) ---
C(Carte("ainf-f-av1", "177-16", "medicaments", "Antiviral : rougeole", "single", 5,
    "Infection virale sans antiviral spécifique en pratique courante ?",
    ["Rougeole"],
    ["Symptomatique", "Vaccin"],
    "Absence",
    "Antiviraux disponibles : HSV et VZV (aciclovir, valaciclovir), CMV (ganciclovir), grippe (oseltamivir), VIH, VHB, VHC (antiviraux à action directe, curatifs), SARS-CoV-2 ; pas de traitement spécifique pour la plupart des viroses courantes (rougeole, entérovirus, adénovirus).",
    PILLY, saisie=unique("+Rougeole", "Grippe", "Varicelle", "Herpès")))
C(Carte("ainf-f-cl1", "177-03", "medicaments", "Classe : métronidazole", "single", 5,
    "Métronidazole : classe d’antibiotiques ?",
    ["Nitro-imidazolés"],
    ["Anaérobies", "Famille"],
    "Classe",
    "Principales classes : bêtalactamines (pénicillines, céphalosporines, carbapénèmes), aminosides, fluoroquinolones, macrolides, glycopeptides, cyclines, sulfamides, nitro-imidazolés (métronidazole), oxazolidinones, polymyxines.",
    PILLY, saisie=unique("+Nitro-imidazolés", "Macrolides", "Glycopeptides", "Fluoroquinolones")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("ainf-e-vanc1", "177-02", "medicaments", "Vancomycine : Gram négatif", "single", 4,
    "Vancomycine : activité sur les bacilles à Gram négatif ?",
    ["Inactive"],
    ["Glycopeptide", "Paroi", "Taille"],
    "Activité",
    "Vancomycine (glycopeptide) : cocci à Gram positif (dont SARM, entérocoques) ; inactive sur les Gram négatifs (molécule trop grosse pour la membrane externe) ; absorption digestive nulle (voie orale réservée à C. difficile).",
    PILLY, saisie=unique("+Inactive", "Excellente", "Bactéricide", "Synergique")))
C(Carte("ainf-e-nat1", "177-02", "mecanismes", "Résistance naturelle", "single", 5,
    "Céphalosporines et entérocoques : type de résistance ?",
    ["Naturelle"],
    ["Spectre", "Espèce", "Intrinsèque"],
    "Type",
    "Le spectre d’un antibiotique est l’ensemble des espèces sensibles ; la résistance naturelle concerne toutes les souches d’une espèce (ex. entérocoques et céphalosporines), la résistance acquise une partie des souches.",
    CASFM, saisie=unique("+Naturelle", "Acquise", "Plasmidique", "Induite")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("ainf-n-ris1", "177-21", "medicaments", "Antibiotiques générateurs de résistance", "multiple", 5,
    "Antibiotiques à fort risque de résistance ?",
    ["Amoxicilline-clavulanate", "C3G", "Fluoroquinolones", "Carbapénèmes"],
    ["Spectre", "Digestif"],
    "Classes",
    "Fort pouvoir de sélection : spectre large et élimination digestive (amoxicilline-acide clavulanique, céphalosporines surtout orales et de 3e génération, fluoroquinolones) ; carbapénèmes = dernier recours, à réserver aux situations sans alternative.",
    ANSM, saisie=multiple("+Amoxicilline-clavulanate", "+C3G", "+Fluoroquinolones", "+Carbapénèmes", "Amoxicilline", "Fosfomycine-trométamol")))
C(Carte("ainf-n-ris2", "177-21", "medicaments", "Carbapénèmes", "single", 5,
    "Carbapénèmes : place ?",
    ["Dernier recours"],
    ["BLSE", "Épargne"],
    "Place",
    "Les carbapénèmes sont des antibiotiques de dernier recours, réservés aux situations sans alternative (épargne des carbapénèmes).",
    ANSM, saisie=unique("+Dernier recours", "Probabiliste des cystites", "Prophylaxie chirurgicale courante", "Relais oral habituel")))

# --- couverture 2026-12 (vague 15) ---
C(Carte("ainf-m-mec1", "177-04", "mecanismes", "Cibles des antibiotiques", "match", 5,
    "Associer antibiotique et cible",
    ["Associer"],
    ["Paroi", "Synthèse"],
    "Mécanismes",
    "Bêtalactamines : protéines liant les pénicillines (paroi) ; glycopeptides : précurseurs du peptidoglycane ; fosfomycine : synthèse précoce du peptidoglycane ; fluoroquinolones : ADN gyrase et topoisomérase IV ; aminosides, macrolides, tétracyclines : ribosome ; nitro-imidazolés : ADN (anaérobies) ; sulfamides : synthèse des folates.",
    PILLY, saisie=appariement(("Bêtalactamines", "PLP"), ("Fluoroquinolones", "ADN gyrase"), ("Tétracyclines", "Ribosome"), ("Nitro-imidazolés", "ADN des anaérobies"))))
C(Carte("ainf-m-mec2", "177-04", "mecanismes", "Antibiotiques de la paroi", "multiple", 5,
    "Antibiotiques agissant sur la paroi bactérienne ?",
    ["Bêtalactamines", "Glycopeptides", "Fosfomycine"],
    ["Peptidoglycane", "Synthèse"],
    "Paroi",
    "Agissent sur la synthèse de la paroi (peptidoglycane) : bêtalactamines, glycopeptides, fosfomycine.",
    PILLY, saisie=multiple("+Bêtalactamines", "+Glycopeptides", "+Fosfomycine", "Aminosides", "Macrolides")))

# --- couverture 2026-12 (vague 16) ---
C(Carte("ainf-r-def1", "177-01", "medicaments", "Définition d’un antibiotique", "match", 4,
    "Associer notion et définition",
    ["Associer"],
    ["Bactéries", "Concentration"],
    "Définitions",
    "Antibiotique : substance qui inhibe la croissance des bactéries (bactériostatique) ou les tue (bactéricide), à des concentrations compatibles avec l’usage chez l’homme ; la CMI et la CMB mesurent ces activités.",
    PILLY, saisie=appariement(("CMI", "Inhibe la croissance"), ("CMB", "Tue 99,9 %"), ("Bactériostatique", "Bloque la multiplication"))))

# --- couverture 2026-12 (vague 18) ---
C(Carte("ainf-o-ami1", "177-09", "medicaments", "Aminosides : indications", "multiple", 4,
    "Aminosides : indications en association ?",
    ["Choc septique", "Pyélonéphrite grave", "Neutropénie fébrile grave", "Endocardite"],
    ["Synergie", "Bêta-lactamines"],
    "Indications",
    "Aminosides : bactéricidie rapide, synergie avec les bêta-lactamines ; inactifs sur les anaérobies ; en association courte (≤ 3 jours, sauf endocardite) dans le sepsis grave et le choc septique, la pyélonéphrite grave, la neutropénie fébrile grave, l’endocardite. Toxicité rénale et cochléovestibulaire.",
    PILLY, saisie=multiple("+Choc septique", "+Pyélonéphrite grave", "+Neutropénie fébrile grave", "+Endocardite", "Abcès cérébral à anaérobies", "Cystite simple")))
C(Carte("ainf-o-ami2", "177-09", "germes", "Aminosides : spectre", "truefalse", 4,
    "Aminosides : vrai ou faux ?",
    ["Évaluer"],
    ["Bactéricide", "Oto-néphrotoxicité"],
    "Spectre",
    "Aminosides : bactéricides concentration-dépendants, synergiques avec les bêta-lactamines, inactifs sur les anaérobies et les germes intracellulaires ; injection unique journalière ; néphrotoxicité et ototoxicité.",
    PILLY, saisie=vrai_faux("V Inactifs sur les anaérobies | Actifs sur les anaérobies", "V Synergie avec les bêta-lactamines | Antagonisme avec les bêta-lactamines", "V Injection unique journalière | Trois injections par jour")))
C(Carte("ainf-o-ped1", "177-28", "germes", "Bactéries fréquentes chez l’enfant", "match", 3,
    "Infection de l’enfant et bactérie fréquente : appariez.",
    ["Appariement"],
    ["Pédiatrie", "Fréquence"],
    "Germes",
    "Enfant : pneumocoque et Haemophilus influenzae non typable (otite, sinusite, pneumonie), Streptococcus pyogenes (angine), Staphylococcus aureus (infections cutanées, ostéoarticulaires avec Kingella kingae), Escherichia coli (infections urinaires), méningocoque (méningite).",
    GPIP, saisie=appariement(("Infection urinaire", "Escherichia coli"), ("Angine", "Streptococcus pyogenes"), ("Impétigo", "Staphylococcus aureus"), ("Otite moyenne aiguë", "Pneumocoque"))))
C(Carte("ainf-o-c3g1", "177-07", "medicaments", "C3G orales", "truefalse", 4,
    "Céphalosporines de 3e génération orales : vrai ou faux ?",
    ["Évaluer"],
    ["BLSE", "Critiques"],
    "C3G orales",
    "C3G orales (céfixime, cefpodoxime) : antibiotiques critiques à réserver aux situations sans alternative (sélection d’entérobactéries productrices de BLSE) ; céfixime utilisé dans certaines infections urinaires, peu actif sur le pneumocoque et inactif sur le staphylocoque ; cefpodoxime dans les infections respiratoires en cas d’allergie non grave à la pénicilline.",
    ANSM, saisie=vrai_faux("V Céfixime peu actif sur le pneumocoque | Céfixime très actif sur le pneumocoque", "V Sélection d’entérobactéries BLSE | Pression de sélection négligeable", "V Inactives sur le staphylocoque | Référence contre le staphylocoque")))

# --- couverture 2026-12 (vague 19) ---
C(Carte("ainf-i-fq1", "177-10", "medicaments", "Fluoroquinolones : restrictions", "multiple", 5,
    "Fluoroquinolones : restrictions d’usage ?",
    ["Infections bénignes", "Exacerbation de BPCO légère", "Antécédent d’effet grave sous quinolone", "Enfant en croissance"],
    ["Tendinopathie", "Persistant"],
    "ANSM",
    "Les fluoroquinolones ne doivent plus être utilisées dans les infections bénignes ou non bactériennes (cystite simple de 1re intention, exacerbation de BPCO légère, sinusite non compliquée) ni en cas d’antécédent d’effet grave. Contre-indiquées chez l’enfant en croissance et la femme enceinte. Tendinopathies (risque majoré après 60 ans et sous corticoïdes), effets parfois persistants et invalidants, anévrysme aortique, QT long.",
    ANSMFQ, saisie=multiple("+Infections bénignes", "+Exacerbation de BPCO légère", "+Antécédent d’effet grave sous quinolone", "+Enfant en croissance", "PNA de l’adulte", "Prostatite aiguë")))
C(Carte("ainf-i-fq2", "177-10", "medicaments", "Fluoroquinolones : tendons", "vrai_faux", 5,
    "Fluoroquinolones : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Tendinopathie", "Corticoïdes"],
    "Effets",
    "Tendinopathies et ruptures tendineuses, risque majoré après 60 ans et sous corticoïdes ; effets parfois persistants et invalidants ; à éviter dans les infections bénignes.",
    ANSMFQ, saisie=vrai_faux("V Risque tendineux majoré après 60 ans | Risque tendineux réduit après 60 ans", "V Effets indésirables parfois persistants | Effets indésirables réversibles en 24 heures", "V Corticoïdes majorant le risque tendineux | Corticoïdes réduisant le risque tendineux")))
C(Carte("ainf-i-c3g1", "177-08", "medicaments", "C3G injectables", "multiple", 5,
    "Ceftriaxone : caractéristiques ?",
    ["Longue demi-vie", "Sélection de BLSE", "Encéphalopathie à forte dose", "Interdite avec calcium IV chez le nouveau-né"],
    ["Purpura fulminans", "Méningite"],
    "C3G",
    "C3G injectables (ceftriaxone, céfotaxime) : méningites, purpura fulminans, pneumonies graves, PNA. Ceftriaxone : longue demi-vie (1 injection/jour), contre-indiquée en association au calcium IV chez le nouveau-né, lithiase biliaire, encéphalopathie à forte dose. Toutes favorisent la sélection de BLSE.",
    PILLY, saisie=multiple("+Longue demi-vie", "+Sélection de BLSE", "+Encéphalopathie à forte dose", "+Interdite avec calcium IV chez le nouveau-né", "Activité sur Listeria", "Activité sur les entérocoques")))
C(Carte("ainf-i-c3g2", "177-08", "medicaments", "C3G : indications", "unique", 4,
    "Purpura fulminans au domicile : antibiotique ?",
    ["Ceftriaxone"],
    ["Injection", "Immédiat"],
    "Urgence",
    "Purpura fulminans : C3G injectable immédiate, ceftriaxone (IM ou IV) ou céfotaxime, avant tout transfert.",
    PILLY, saisie=unique("+Ceftriaxone", "Amoxicilline per os", "Ciprofloxacine", "Vancomycine")))
C(Carte("ainf-i-sxt1", "177-11", "medicaments", "Cotrimoxazole", "multiple", 5,
    "Sulfaméthoxazole-triméthoprime : points clés ?",
    ["Anti-folates", "Prophylaxie de la pneumocystose", "Syndrome de Stevens-Johnson", "Hyperkaliémie"],
    ["Insuffisance rénale", "Urinaire"],
    "Cotrimoxazole",
    "Cotrimoxazole : association d’anti-folates ; infections urinaires, prophylaxie et traitement de la pneumocystose et de la toxoplasmose. Effets : toxidermies graves (Stevens-Johnson, Lyell), cytopénies, hyperkaliémie, insuffisance rénale. Contre-indications : allergie aux sulfamides, déficit en G6PD, 1er trimestre de grossesse, nouveau-né.",
    PILLY, saisie=multiple("+Anti-folates", "+Prophylaxie de la pneumocystose", "+Syndrome de Stevens-Johnson", "+Hyperkaliémie", "Tendinopathie", "Ototoxicité")))
C(Carte("ainf-i-mac1", "177-12", "medicaments", "Macrolides", "multiple", 5,
    "Macrolides : points clés ?",
    ["Inhibition du CYP3A4", "Contre-indication avec ergotés", "Allongement du QT", "Résistance fréquente du pneumocoque"],
    ["Clarithromycine", "Statines"],
    "Macrolides",
    "Macrolides : infections à streptocoques en cas d’allergie, germes intracellulaires, coqueluche, toxoplasmose de la femme enceinte (spiramycine). Résistance fréquente du pneumocoque. L’érythromycine et la clarithromycine inhibent le CYP3A4 : contre-indication avec ergotés, certaines statines (simvastatine) ; allongement du QT.",
    PILLY, saisie=multiple("+Inhibition du CYP3A4", "+Contre-indication avec ergotés", "+Allongement du QT", "+Résistance fréquente du pneumocoque", "Néphrotoxicité majeure", "Activité sur Pseudomonas")))
C(Carte("ainf-i-gri1", "177-22", "medicaments", "Antiviraux grippaux", "multiple", 4,
    "Oseltamivir : indications ?",
    ["Patient à risque de complications", "Grippe grave hospitalisée", "Prophylaxie post-exposition des sujets à risque", "Traitement dans les 48 heures"],
    ["Neuraminidase", "Inhalé"],
    "Influenza",
    "Inhibiteurs de la neuraminidase : oseltamivir per os, indiqué chez les patients à risque de complications, idéalement dans les 48 heures suivant le début des symptômes ; sans limite de délai pour les formes graves hospitalisées ; prophylaxie post-exposition chez les sujets à risque. Le zanamivir est une alternative inhalée.",
    PILLY, saisie=multiple("+Patient à risque de complications", "+Grippe grave hospitalisée", "+Prophylaxie post-exposition des sujets à risque", "+Traitement dans les 48 heures", "Adulte sain au 5e jour", "Rhinopharyngite non grippale")))
C(Carte("ainf-i-gri2", "177-22", "medicaments", "Grippe grave : délai", "unique", 5,
    "Grippe grave hospitalisée au 5e jour : oseltamivir ?",
    ["Oui, sans limite de délai"],
    ["Neuraminidase", "Réanimation"],
    "Délai",
    "Le traitement est idéalement débuté dans les 48 heures, mais pour les formes graves hospitalisées, il est indiqué sans limite de délai.",
    PILLY, saisie=unique("+Oui, sans limite de délai", "Non, délai de 48 heures dépassé", "Non, seulement en prophylaxie", "Oui, par voie inhalée")))
C(Carte("ainf-i-par1", "177-27", "medicaments", "Antiparasitaires", "match", 4,
    "Antiparasitaire et indication : appariez.",
    ["Appariement"],
    ["Parasite", "Indication"],
    "Antiparasitaires",
    "Ivermectine : anguillulose, gale (avec la perméthrine topique). Artéméther-luméfantrine : paludisme simple à falciparum. Atovaquone-proguanil per os : paludisme simple, prophylaxie. Pyriméthamine-sulfadiazine : toxoplasmose cérébrale. Albendazole : helminthoses (oxyurose, ascaridiose).",
    PILLY, saisie=appariement(("Ivermectine", "Anguillulose"), ("Artéméther-luméfantrine", "Paludisme simple"), ("Pyriméthamine-sulfadiazine", "Toxoplasmose cérébrale"), ("Albendazole", "Oxyurose"))))
C(Carte("ainf-i-pen1", "177-05", "medicaments", "Pénicillines : spectre", "match", 5,
    "Pénicilline et spectre : appariez.",
    ["Appariement"],
    ["Bêta-lactamine", "Inhibiteur"],
    "Spectre",
    "Amoxicilline : streptocoques, pneumocoque, entérocoque, Listeria, E. coli sauvage. Amoxicilline-acide clavulanique : ajoute les producteurs de pénicillinase (staphylocoque méti-S, H. influenzae, anaérobies). Oxacilline : staphylocoque méti-S. Pipéracilline-tazobactam : Pseudomonas.",
    PILLY, saisie=appariement(("Amoxicilline", "Listeria"), ("Amoxicilline-acide clavulanique", "Producteurs de pénicillinase"), ("Oxacilline", "Staphylocoque méti-S"), ("Pipéracilline-tazobactam", "Pseudomonas"))))
C(Carte("ainf-i-pen2", "177-05", "medicaments", "Pénicillines : effets indésirables", "multiple", 4,
    "Pénicillines : effets indésirables ?",
    ["Allergie", "Convulsions à forte dose", "Hépatite cholestatique sous clavulanate", "Diarrhée"],
    ["Bêta-lactamine", "Rash"],
    "Tolérance",
    "Effets indésirables : allergies (urticaire à anaphylaxie), rash à l’amoxicilline au cours d’une MNI, troubles digestifs (diarrhée, colite à C. difficile), hépatite cholestatique (amoxicilline-acide clavulanique), convulsions à forte dose (surtout en insuffisance rénale).",
    PILLY, saisie=multiple("+Allergie", "+Convulsions à forte dose", "+Hépatite cholestatique sous clavulanate", "+Diarrhée", "Tendinopathie", "Ototoxicité")))
C(Carte("ainf-i-lin1", "177-13", "medicaments", "Clindamycine", "multiple", 4,
    "Clindamycine : caractéristiques ?",
    ["Bonne diffusion osseuse", "Inhibition de la production de toxines", "Association dans les fasciites nécrosantes", "Colite à Clostridioides difficile"],
    ["Lincosamide", "Choc toxique"],
    "Lincosamides",
    "Clindamycine : staphylocoques, streptocoques, anaérobies ; infections cutanées, ostéo-articulaires (bonne diffusion osseuse) ; elle inhibe la production de toxines (association dans les fasciites nécrosantes et chocs toxiques). Effet indésirable classique : colite à C. difficile.",
    PILLY, saisie=multiple("+Bonne diffusion osseuse", "+Inhibition de la production de toxines", "+Association dans les fasciites nécrosantes", "+Colite à Clostridioides difficile", "Activité sur les entérobactéries", "Hyperkaliémie fréquente")))
C(Carte("ainf-i-imi1", "177-14", "medicaments", "Métronidazole", "multiple", 4,
    "Métronidazole : points clés ?",
    ["Actif sur les anaérobies", "Vaginose bactérienne", "Neuropathie si traitement prolongé", "Effet antabuse"],
    ["Nitro-imidazolé", "Amoebose"],
    "Imidazolés",
    "Le métronidazole (nitro-imidazolé) est actif sur les bactéries anaérobies et des parasites (Trichomonas, Giardia, amibes) ; il traite la vaginose bactérienne, la colite à C. difficile. Effets : troubles digestifs, goût métallique, effet antabuse, neuropathie et encéphalopathie en cas de traitement prolongé.",
    PILLY, saisie=multiple("+Actif sur les anaérobies", "+Vaginose bactérienne", "+Neuropathie si traitement prolongé", "+Effet antabuse", "Actif sur les germes intracellulaires", "Néphrotoxicité")))
C(Carte("ainf-i-car1", "177-17", "medicaments", "Carbapénèmes : restrictions", "multiple", 5,
    "Carbapénèmes : principes d’usage ?",
    ["Infections graves à BLSE suspectée", "Épargne pour limiter les carbapénémases", "Ertapénème inactif sur Pseudomonas", "Réévaluation à 48-72 heures"],
    ["Spectre large", "Multirésistance"],
    "Carbapénèmes",
    "Carbapénèmes (imipénème, méropénème, ertapénème) : spectre le plus large des bêta-lactamines ; réservés aux infections graves documentées ou fortement suspectes à entérobactéries productrices de BLSE ou à bactéries multirésistantes, pour limiter l’émergence d’entérobactéries productrices de carbapénémases. Ertapénème inactif sur Pseudomonas.",
    SPILF, saisie=multiple("+Infections graves à BLSE suspectée", "+Épargne pour limiter les carbapénémases", "+Ertapénème inactif sur Pseudomonas", "+Réévaluation à 48-72 heures", "Cystite simple", "Angine bactérienne")))
C(Carte("ainf-i-hsv1", "177-18", "medicaments", "Antiviraux HSV et VZV", "multiple", 4,
    "Antiviraux actifs sur HSV et VZV ?",
    ["Aciclovir", "Valaciclovir", "Famciclovir", "Foscarnet"],
    ["Rein", "Cristaux"],
    "Herpès",
    "Molécules actives sur HSV et VZV : aciclovir IV (encéphalite, varicelle grave, zona de l’immunodéprimé), valaciclovir et famciclovir per os, foscarnet en cas de résistance. Adapter la posologie à la fonction rénale (néphropathie cristalline, encéphalopathie).",
    PILLY, saisie=multiple("+Aciclovir", "+Valaciclovir", "+Famciclovir", "+Foscarnet", "Oseltamivir", "Ribavirine")))

# --- couverture 2026-12 (vague 20) ---
C(Carte("ainf-l-gly1", "177-15", "medicaments", "Glycopeptides", "truefalse", 3,
    "Glycopeptides : spectre et voie orale, vrai ou faux ?",
    ["Évaluer"],
    ["Gram positif", "Néphrotoxicité"],
    "Profil",
    "Glycopeptides (vancomycine, teicoplanine) : bactéricides sur les Gram positifs dont le staphylocoque résistant à la méticilline ; néphrotoxicité majorée par les aminosides, concentration plasmatique surveillée ; syndrome de l’homme rouge en cas de perfusion trop rapide ; voie orale non absorbée réservée à la colite à Clostridioides difficile.",
    PILLY, saisie=vrai_faux("V Actif sur le SARM | Inactif sur le SARM", "V Voie orale pour C. difficile | Voie orale pour une bactériémie", "V Homme rouge si perfusion rapide | Homme rouge si perfusion lente")))
C(Carte("ainf-l-gly2", "177-15", "medicaments", "Toxicité des glycopeptides", "multiple", 3,
    "Glycopeptides : précautions ?",
    ["Dosage de la concentration plasmatique", "Perfusion lente", "Prudence avec les aminosides"],
    ["Rein", "Vancomycine"],
    "Précautions",
    "Vancomycine : perfusion lente (syndrome de l’homme rouge), surveillance de la concentration plasmatique et de la créatinine, néphrotoxicité majorée par les aminosides.",
    ANSM, saisie=multiple("+Dosage de la concentration plasmatique", "+Perfusion lente", "+Prudence avec les aminosides", "Prise au cours du repas", "Éviction solaire")))
C(Carte("ainf-l-sur1", "177-32", "prises-en-charge", "Surveillance de l’enfant sous antibiotique", "truefalse", 3,
    "Enfant sous antibiothérapie ambulatoire : vrai ou faux ?",
    ["Évaluer"],
    ["Pédiatrie", "Ville"],
    "Surveillance",
    "Surveillance clinique : bonne administration (dose, durée), tolérance (diarrhée, éruption), efficacité ; reconsultation si fièvre persistante au-delà de 48-72 h ou aggravation. Pas de contrôle biologique systématique en ambulatoire.",
    GPIP, saisie=vrai_faux("V Pas de biologie de routine | Biologie de contrôle à chaque fois", "V Revoir si fièvre au-delà de 48-72 h | Revoir si fièvre au-delà de 10 jours", "V Éruption à signaler | Éruption sans importance")))
C(Carte("ainf-l-res1", "177-24", "mecanismes", "Mécanismes de résistance", "match", 3,
    "Mécanisme et exemple : appariez.",
    ["Appariement"],
    ["Bactéries", "Gènes"],
    "Mécanismes",
    "Quatre mécanismes : inactivation enzymatique (bêta-lactamases), modification de la cible (PLP2a codée par mecA chez le SARM, PLP modifiées du pneumocoque de sensibilité diminuée), imperméabilité (porines), efflux. La résistance acquise résulte de mutations chromosomiques ou de l’acquisition de gènes mobiles (plasmides, transposons).",
    CASFM, saisie=appariement(("Inactivation enzymatique", "Bêta-lactamases"), ("Modification de cible", "PLP2a du SARM"), ("Imperméabilité", "Perte de porines"), ("Efflux", "Pompes d’expulsion"))))
C(Carte("ainf-l-res2", "177-24", "mecanismes", "Résistance du pneumocoque", "unique", 3,
    "Pneumocoque de sensibilité diminuée à la pénicilline : mécanisme ?",
    ["PLP modifiées"],
    ["Bêta-lactamines", "Cible"],
    "Mécanisme",
    "Le pneumocoque de sensibilité diminuée à la pénicilline possède des PLP modifiées (mosaïques) : pas de bêta-lactamase, d’où l’inefficacité de l’acide clavulanique et l’intérêt d’augmenter les doses d’amoxicilline.",
    CNR, saisie=unique("+PLP modifiées", "Bêta-lactamase", "Efflux actif", "Perte de porines")))

# --- couverture 2026-12 (vague 21) ---
C(Carte("ainf-a-arv1", "177-19", "medicaments", "Traitement antirétroviral", "truefalse", 2,
    "Trithérapie anti-VIH : principes, vrai ou faux ?",
    ["Évaluer"],
    ["Trithérapie", "Charge virale"],
    "Principes",
    "Le traitement de première ligne associe classiquement 2 inhibiteurs nucléosidiques de la transcriptase inverse et 1 inhibiteur d’intégrase ; observance et gestion des interactions (boosters inhibiteurs du CYP3A4 comme ritonavir et cobicistat) sont essentielles. Objectif : charge virale indétectable.",
    PILLY, saisie=vrai_faux("V Deux nucléosidiques et un anti-intégrase | Monothérapie de première ligne", "V Boosters inhibiteurs du CYP3A4 | Boosters inducteurs du CYP3A4", "V Objectif charge virale indétectable | Objectif CD4 inférieurs à 200")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("ainf-n2-cy1", "177-29", "medicaments", "Antibiotiques à éviter chez l’enfant", "match", 3,
    "Antibiotique et effet redouté chez l’enfant : appariez.",
    ["Appariement"],
    ["Enfant", "Toxicité"],
    "Effet",
    "Cyclines : coloration définitive des dents (éviter avant 8 ans). Fluoroquinolones : toxicité sur le cartilage de croissance (éviter sauf exceptions). Ceftriaxone : précipitation avec le calcium chez le nouveau-né. Choisir la durée la plus courte efficace et un nombre de prises adapté.",
    GPIP, saisie=appariement(("Cyclines", "Coloration des dents"), ("Fluoroquinolones", "Cartilage de croissance"), ("Ceftriaxone", "Précipité calcique néonatal"))))
C(Carte("ainf-n2-bu1", "177-31", "prises-en-charge", "Bon usage chez l’enfant", "truefalse", 2,
    "Antibiotiques chez l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Résistance"],
    "Bon usage",
    "Pas d’antibiotique pour les infections virales (rhinopharyngite, bronchiolite, la plupart des angines avant 3 ans). Otite moyenne aiguë : traitement symptomatique possible après 2 ans si peu symptomatique. Réévaluation à 48-72 h de toute antibiothérapie.",
    GPIP, saisie=vrai_faux("V Réévaluation à 48-72 h | Réévaluation au 10e jour", "V Rhinopharyngite : sans antibiotique | Rhinopharyngite purulente : amoxicilline", "V OMA peu bruyante après 2 ans : symptomatique | OMA à tout âge : antibiotique immédiat")))

# --- couverture 2026-12 (vague 25) ---
C(Carte("ainf-q2-av1", "177-16", "medicaments", "Virus et antiviraux", "match", 3,
    "Virus et antiviral : appariez.",
    ["Appariement"],
    ["Virus", "Traitement"],
    "Arsenal",
    "Pas de traitement spécifique pour la plupart des viroses courantes. Des antiviraux existent pour : HSV et VZV (aciclovir, valaciclovir), CMV (ganciclovir ; letermovir en prophylaxie), grippe (oseltamivir), VHC (antiviraux à action directe, guérison de plus de 95 %), VHB (ténofovir, entécavir), VIH, SARS-CoV-2 (nirmatrelvir-ritonavir).",
    PILLY, saisie=appariement(("Herpès", "Valaciclovir"), ("Grippe", "Oseltamivir"), ("Cytomégalovirus", "Ganciclovir"), ("Hépatite C", "Antiviraux à action directe"))))

# --- couverture 2026-12 (vague 26) ---
C(Carte("ainf-r2-cls1", "177-03", "medicaments", "Classes d’antibiotiques", "match", 2,
    "Associer chaque molécule à sa classe d’antibiotiques.",
    ["Appariement"],
    ["Antibiotique", "Famille"],
    "Principales classes",
    "Principales classes : bêtalactamines (pénicillines, céphalosporines, carbapénèmes, monobactames), aminosides, macrolides et apparentés (lincosamides), fluoroquinolones, glycopeptides, sulfamides (cotrimoxazole), cyclines, nitro-imidazolés, oxazolidinones.",
    PILLY, saisie=appariement(("Clindamycine", "Lincosamides"), ("Aztréonam", "Monobactames"), ("Méropénème", "Carbapénèmes"), ("Cotrimoxazole", "Sulfamides"))))

# --- couverture 2026-12 (vague 27) ---
C(Carte("ainf-s2-spc1", "177-02", "mecanismes", "Spectre et résistances", "match", 3,
    "Associer chaque notion de spectre à son exemple.",
    ["Appariement"],
    ["Antibiotique", "Bactérie"],
    "Spectre",
    "Le spectre d’un antibiotique est l’ensemble des espèces sensibles. La résistance naturelle concerne toutes les souches d’une espèce (vancomycine sur les bacilles à Gram négatif : molécule trop grosse pour la membrane externe ; céphalosporines sur les entérocoques) ; la résistance acquise une partie des souches (pneumocoque de sensibilité diminuée à la pénicilline).",
    PILLY, saisie=appariement(("Vancomycine et Gram négatif", "Résistance naturelle"), ("Céphalosporines et entérocoque", "Résistance d’espèce"), ("Pneumocoque de sensibilité diminuée", "Résistance acquise"))))

# --- couverture 2026-12 (vague 28) ---

# --- couverture 2026-12 (vague 31) ---
C(Carte("ainf-y2-mac1", "177-12", "medicaments", "Macrolides : interactions", "multiple", 2,
    "Clarithromycine : interactions à risque ?",
    ["Simvastatine", "Colchicine", "Dérivés de l’ergot"],
    ["Antibiotique", "Cytochrome"],
    "Inhibition",
    "Érythromycine et clarithromycine inhibent le CYP3A4 : interactions avec certaines statines (simvastatine), colchicine, ergotés, immunosuppresseurs ; allongement du QT. Indications : infections à streptocoques en cas d’allergie aux bêta-lactamines, germes intracellulaires, toxoplasmose de la femme enceinte (spiramycine).",
    PILLY, saisie=multiple("+Simvastatine", "+Colchicine", "+Dérivés de l’ergot", "Paracétamol", "Amoxicilline")))
C(Carte("ainf-y2-mac2", "177-12", "medicaments", "Macrolide de la toxoplasmose gravidique", "unique", 2,
    "Toxoplasmose maternelle : macrolide utilisé ?",
    ["Spiramycine"],
    ["Grossesse", "Parasite"],
    "Molécule",
    "Spiramycine : macrolide utilisé en cas de séroconversion toxoplasmique maternelle pour réduire la transmission ; si infection fœtale prouvée, association pyriméthamine-sulfadiazine.",
    PILLY, saisie=unique("+Spiramycine", "Azithromycine", "Clarithromycine", "Érythromycine")))

# --- couverture 2026-12 (vague 33) ---
C(Carte("ainf-a3-sars1", "177-16", "medicaments", "Antiviral du SARS-CoV-2", "unique", 2,
    "Antiviral oral du Covid-19 chez un patient à risque ?",
    ["Nirmatrelvir-ritonavir"],
    ["Coronavirus", "Oral"],
    "Antiviral",
    "Traitements antiviraux : HSV et VZV (aciclovir, valaciclovir), CMV (ganciclovir, valganciclovir, letermovir en prophylaxie), grippe (oseltamivir), VIH, VHB, VHC (guérison de plus de 95 %), SARS-CoV-2 (nirmatrelvir-ritonavir). Pas de traitement spécifique pour la plupart des viroses courantes.",
    PILLY, saisie=unique("+Nirmatrelvir-ritonavir", "Valganciclovir par voie orale", "Oseltamivir", "Ribavirine")))

# --- couverture 2026-12 (vague 34) ---
C(Carte("ainf-b3-cand1", "177-26", "prises-en-charge", "Candidémie : mesures associées", "multiple", 2,
    "Candidémie sur cathéter : mesures associées à l’antifongique ?",
    ["Ablation du cathéter", "Échographie cardiaque", "Fond d’œil"],
    ["Candida", "Cathéter"],
    "Mesures",
    "Candidémie : échinocandine en première intention si instabilité, relais fluconazole si souche sensible et patient stabilisé ; ablation du cathéter, fond d’œil et échographie cardiaque (recherche d’endocardite) ; durée 14 jours après la première hémoculture négative. Azolés : interactions (CYP3A4), hépatotoxicité, troubles du goût.",
    SPILF, saisie=multiple("+Ablation du cathéter", "+Échographie cardiaque", "+Fond d’œil", "Arrêt de la nutrition orale", "Antibiothérapie anti-staphylococcique seule")))
C(Carte("ainf-b3-azo1", "177-26", "medicaments", "Azolés : interactions", "unique", 2,
    "Antifongiques azolés systémiques : mécanisme des interactions ?",
    ["Inhibition du CYP3A4"],
    ["Antifongique", "Interaction"],
    "Interactions",
    "Azolés systémiques (fluconazole, voriconazole, posaconazole) : inhibiteurs du cytochrome P450 3A4, d’où de nombreuses interactions (immunosuppresseurs, AVK, statines) ; hépatotoxicité, allongement du QT, troubles du goût ; azolés topiques pour les mycoses superficielles.",
    PILLY, saisie=unique("+Inhibition du CYP3A4", "Induction enzymatique", "Chélation digestive", "Compétition rénale")))
C(Carte("ainf-b3-ped1", "177-29", "medicaments", "Ceftriaxone chez le nouveau-né", "unique", 2,
    "Ceftriaxone chez le nouveau-né : précaution ?",
    ["Pas de perfusion de calcium simultanée"],
    ["Nouveau-né", "Antibiotique"],
    "Précaution",
    "Antibiotiques chez l’enfant : dose en mg/kg selon le poids, nombre de prises adapté, forme galénique adaptée, durée la plus courte efficace ; fluoroquinolones à éviter sauf exceptions (cartilage), tétracyclines avant 8 ans (dents) ; ceftriaxone : précipitation avec le calcium chez le nouveau-né ; éviter le cotrimoxazole chez le nouveau-né (ictère nucléaire).",
    GPIP, saisie=unique("+Pas de perfusion de calcium simultanée", "Contre-indiquée avant 2 ans", "Par voie orale exclusive", "Dose fixe de 1 g quel que soit le poids")))
C(Carte("ainf-b3-ped2", "177-29", "medicaments", "Cotrimoxazole et nouveau-né", "unique", 3,
    "Cotrimoxazole chez le nouveau-né : risque justifiant de l’éviter ?",
    ["Ictère nucléaire"],
    ["Nouveau-né", "Sulfamide"],
    "Risque",
    "Sulfamides (cotrimoxazole) chez le nouveau-né : déplacement de la bilirubine de l’albumine et risque d’ictère nucléaire ; à éviter. Tétracyclines : coloration dentaire avant 8 ans ; fluoroquinolones : atteinte du cartilage de croissance.",
    GPIP, saisie=unique("+Ictère nucléaire", "Coloration dentaire", "Atteinte du cartilage", "Syndrome de l’homme rouge")))
C(Carte("ainf-b3-cls1", "177-03", "medicaments", "Linézolide : classe", "unique", 2,
    "Linézolide : classe d’antibiotiques ?",
    ["Oxazolidinones"],
    ["Antibiotique", "Classe"],
    "Classe",
    "Principales classes : bêta-lactamines (pénicillines, céphalosporines, carbapénèmes), aminosides, fluoroquinolones, macrolides et apparentés, glycopeptides, tétracyclines, oxazolidinones (linézolide), nitro-imidazolés, sulfamides, polymyxines.",
    PILLY, saisie=unique("+Oxazolidinones", "Glycopeptides", "Lincosamides", "Aminosides injectables")))
C(Carte("ainf-b3-cls2", "177-03", "medicaments", "Doxycycline : classe", "unique", 1,
    "Doxycycline : classe d’antibiotiques ?",
    ["Tétracyclines"],
    ["Antibiotique", "Classe"],
    "Molécule",
    "Tétracyclines (doxycycline) : bactériostatiques, actives sur intracellulaires (Chlamydia, Rickettsia, Borrelia) ; photosensibilisation, coloration dentaire avant 8 ans. Autres classes : bêta-lactamines, macrolides, fluoroquinolones, aminosides, glycopeptides, oxazolidinones.",
    PILLY, saisie=unique("+Tétracyclines", "Macrolides", "Fluoroquinolones", "Bêta-lactamines")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("ainf-c3-cons1", "177-20", "sante-publique", "Antibiorésistance : conséquences", "multiple", 2,
    "Antibiorésistance : conséquences ?",
    ["Allongement des hospitalisations", "Surcoûts", "Surmortalité"],
    ["Résistance", "Santé publique"],
    "Conséquences",
    "Conséquences de la résistance bactérienne : échecs thérapeutiques, augmentation de la morbidité et de la mortalité (plusieurs milliers de décès par an en France), allongement des hospitalisations, surcoûts, recours à des antibiotiques plus larges (cercle vicieux), bactéries hautement résistantes émergentes ; enjeu de santé publique mondial.",
    ANSM, saisie=multiple("+Allongement des hospitalisations", "+Surcoûts", "+Surmortalité", "Baisse des infections nosocomiales", "Baisse des coûts")))
C(Carte("ainf-c3-bhre1", "177-20", "germes", "BHRe : exemples", "multiple", 3,
    "Bactéries hautement résistantes émergentes ?",
    ["Entérobactéries productrices de carbapénémases", "Entérocoques résistants aux glycopeptides"],
    ["Résistance", "Hôpital"],
    "Exemples",
    "BHRe (bactéries hautement résistantes émergentes) : entérobactéries productrices de carbapénémases (EPC) et Enterococcus faecium résistant aux glycopeptides (ERG) ; risque de diffusion épidémique, mesures complémentaires (dépistage des contacts, personnel dédié) ; distinctes des BMR (SARM, entérobactéries BLSE).",
    SPILF, saisie=multiple("+Entérobactéries productrices de carbapénémases", "+Entérocoques résistants aux glycopeptides", "Staphylocoque doré sensible à la méticilline", "Streptocoque A")))
C(Carte("ainf-c3-enf1", "177-31", "prises-en-charge", "Enfant : antibiotique indiqué", "multiple", 2,
    "Enfant : infections relevant d’une antibiothérapie ?",
    ["Infection urinaire fébrile", "Pneumonie bactérienne", "Angine à TDR positif"],
    ["Enfant", "Bon usage"],
    "Infections",
    "Bon usage chez l’enfant : pas d’antibiotique pour les infections virales (rhinopharyngite, bronchiolite, la plupart des angines avant 3 ans, OMA congestive) ; antibiotique pour l’infection urinaire fébrile, l’otite moyenne aiguë purulente, la pneumonie bactérienne, l’angine à TDR positif ; éviter fluoroquinolones (toxicité sur le cartilage de croissance) et cyclines avant 8 ans.",
    GPIP, saisie=multiple("+Infection urinaire fébrile", "+Pneumonie bactérienne", "+Angine à TDR positif", "Bronchiolite", "Rhinopharyngite")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("ainf-d3-dur1", "177-25", "medicaments", "Durées d’antibiothérapie", "match", 2,
    "Infection et durée d’antibiothérapie : appariez.",
    ["Appariement"],
    ["Antibiotique", "Durée"],
    "Durées",
    "Bon usage des antibiotiques : indication bactérienne prouvée ou probable, prélèvements avant, spectre le plus étroit, réévaluation à 48-72 h, durée la plus courte : cystite simple (fosfomycine dose unique), pneumonie communautaire (3 à 7 jours selon la date de stabilité clinique, SPILF 2025), pyélonéphrite simple (7 jours si fluoroquinolone ou bêtalactamine IV, 10 jours sinon), érysipèle (7 jours).",
    SPILF, saisie=appariement(("Cystite simple", "Dose unique"), ("Pneumonie communautaire", "3 à 7 jours"), ("Érysipèle", "7 jours"), ("Endocardite sur valve native", "4 à 6 semaines"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("ainf-e3-grip1", "177-22", "medicaments", "Antiviraux de la grippe", "multiple", 2,
    "Médicaments actifs sur les virus grippaux ?",
    ["Oseltamivir", "Zanamivir", "Baloxavir"],
    ["Grippe", "Antiviral"],
    "Molécules",
    "Antiviraux actifs sur la grippe : inhibiteurs de la neuraminidase (oseltamivir oral, zanamivir inhalé), baloxavir (inhibiteur d’endonucléase) ; l’amantadine n’est plus utilisée (résistances, inactive sur la grippe B) ; aciclovir inactif.",
    ANSM, saisie=multiple("+Oseltamivir", "+Zanamivir", "+Baloxavir", "Aciclovir", "Amoxicilline")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("ainf-f3-cla1", "177-03", "medicaments", "Antibiotiques : cibles", "match", 2,
    "Classe d’antibiotique et cible bactérienne : appariez.",
    ["Appariement"],
    ["Bactérie", "Médicament"],
    "Cibles",
    "Classes d’antibiotiques et mécanismes : bêta-lactamines et glycopeptides (paroi : synthèse du peptidoglycane), aminosides, macrolides, tétracyclines, oxazolidinones (ribosome : synthèse protéique), fluoroquinolones (ADN gyrase/topo-isomérase IV), sulfamides et triméthoprime (synthèse des folates), rifampicine (ARN polymérase), métronidazole (ADN, anaérobies).",
    PILLY, saisie=appariement(("Fluoroquinolones", "ADN gyrase"), ("Vancomycine", "Peptidoglycane"), ("Rifampicine", "ARN polymérase"), ("Gentamicine", "Ribosome"))))
C(Carte("ainf-f3-terb1", "177-26", "medicaments", "Terbinafine : surveillance", "unique", 3,
    "Terbinafine orale prolongée : surveillance biologique ?",
    ["Bilan hépatique"],
    ["Champignon", "Foie"],
    "Surveillance",
    "Antifongiques : azolés (fluconazole : Candida sauf krusei et glabrata parfois ; inhibiteurs du CYP3A4 : interactions), échinocandines (candidémie du patient instable), amphotéricine B (néphrotoxique), terbinafine (dermatophytes : onychomycose, teigne ; hépatotoxicité : bilan hépatique avant et pendant), griséofulvine (teigne de l’enfant) ; topiques pour les mycoses superficielles limitées.",
    ANSM, saisie=unique("+Bilan hépatique", "Kaliémie hebdomadaire", "Audiogramme", "Électrocardiogramme quotidien")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("ainf-g3-enf1", "177-29", "medicaments", "Antibiotiques et enfant : formes", "truefalse", 2,
    "Antibiotique chez l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Antibiotique"],
    "Prescription",
    "Antibiothérapie de l’enfant : dose en mg/kg/j selon le poids (sans dépasser la dose adulte), formes galéniques adaptées (suspension buvable avec pipette graduée en kg), fluoroquinolones évitées (cartilage), tétracyclines évitées avant 8 ans (dents), ceftriaxone et calcium chez le nouveau-né : précipités.",
    GPIP, saisie=vrai_faux("V Dose calculée selon le poids | Dose identique quel que soit le poids", "V Pipette graduée selon le poids | Cuillère à soupe recommandée", "F Doxycycline sans risque à 4 ans | Doxycycline évitée à 4 ans")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("ainf-h3-res1", "177-20", "sante-publique", "Antibiorésistance : conséquences", "multiple", 2,
    "Résistance bactérienne : conséquences ?",
    ["Plusieurs milliers de décès par an", "Antibiotiques à spectre plus large", "Menace pour la chirurgie"],
    ["Bactérie", "Santé publique"],
    "Conséquences",
    "Résistance bactérienne : augmentation de la morbidité et de la mortalité (plusieurs milliers de décès par an en France), recours à des antibiotiques à spectre plus large qui sélectionnent d’autres résistances (cercle vicieux), bactéries hautement résistantes émergentes, risque de diffusion épidémique, menace pour la chirurgie ; enjeu de santé publique mondial.",
    ANSM, saisie=multiple("+Plusieurs milliers de décès par an", "+Antibiotiques à spectre plus large", "+Menace pour la chirurgie", "Baisse des infections nosocomiales", "Disparition des bactéries multirésistantes")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("ainf-k3-par1", "177-27", "medicaments", "Antiparasitaires", "match", 3,
    "Associer chaque antiparasitaire à son indication",
    ["Appariement"],
    ["Parasite", "Traitement"],
    "Molécules",
    "Artésunate IV dans les formes graves de paludisme, atovaquone-proguanil per os ou artéméther-luméfantrine dans le paludisme simple à falciparum ; praziquantel : schistosomoses, téniasis ; albendazole : ascaridiose, oxyurose ; ivermectine : anguillulose, gale (avec la perméthrine topique) ; métronidazole : amibiase, giardiose.",
    PILLY, saisie=appariement(("Artésunate IV", "Paludisme grave"), ("Praziquantel", "Schistosomose"), ("Ivermectine", "Anguillulose"), ("Métronidazole", "Amibiase"))))

# --- couverture 2026-12 (vague 44) ---
C(Carte("ainf-l3-cls1", "177-03", "medicaments", "Antibiotiques : classes", "match", 2,
    "Associer chaque classe d’antibiotiques à sa cible",
    ["Appariement"],
    ["Antibiotique", "Cible"],
    "Classes",
    "Bêta-lactamines : synthèse de la paroi (PLP) ; fluoroquinolones : ADN gyrase/topo-isomérase IV, actives sur intracellulaires ; aminosides, macrolides, cyclines, lincosamides : synthèse protéique (ribosome) ; cyclines : coloration dentaire avant 8 ans ; nitro-imidazolés (métronidazole) : anaérobies ; glycopeptides : paroi des Gram positifs ; sulfamides + triméthoprime : synthèse des folates.",
    PILLY, saisie=appariement(("Bêta-lactamines", "Paroi bactérienne"), ("Fluoroquinolones", "ADN gyrase"), ("Macrolides", "Ribosome"), ("Triméthoprime", "Folates"))))
C(Carte("ainf-l3-af1", "177-26", "medicaments", "Antifongiques", "truefalse", 2,
    "Antifongiques : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Champignon", "Candida"],
    "Antifongiques",
    "Fluconazole : actif sur Candida sauf krusei (et glabrata souvent résistant), inhibiteur du cytochrome P450 3A4 (interactions) ; la candidémie se traite d’abord par échinocandine chez le patient instable, durée 14 jours après la première hémoculture négative, retrait du cathéter, fond d’œil ; azolés topiques pour les mycoses superficielles ; teigne du cuir chevelu de l’enfant : griséofulvine per os ; onychomycose : terbinafine (troubles du goût) sinon vernis.",
    PILLY, saisie=vrai_faux("V Fluconazole inactif sur C. krusei | Fluconazole actif sur C. krusei", "V Candidémie : 14 jours après la 1re hémoculture négative | Candidémie : 5 jours", "F Azolés inducteurs du CYP3A4 | Azolés inhibiteurs du CYP3A4")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("ainf-m3-av1", "177-16", "medicaments", "Antiviraux", "match", 2,
    "Associer chaque virus à son antiviral",
    ["Appariement"],
    ["Virus", "Traitement"],
    "Antiviraux",
    "Virus avec traitement antiviral : HSV et VZV (aciclovir, valaciclovir), CMV (ganciclovir, valganciclovir, foscarnet ; letermovir en prophylaxie), grippe (oseltamivir), VHC (antiviraux à action directe, guérison de plus de 95 %), VHB (ténofovir, entécavir), VIH (trithérapie), SARS-CoV-2 chez les patients à risque (nirmatrelvir-ritonavir) ; pas de traitement spécifique pour la plupart des viroses courantes.",
    PILLY, saisie=appariement(("CMV", "Valganciclovir"), ("Grippe", "Oseltamivir"), ("VHB", "Entécavir"), ("HSV", "Aciclovir"))))

# --- couverture 2026-12 (vague 46) ---
C(Carte("ainf-n3-enf1", "177-29", "medicaments", "Antibiotiques chez l’enfant", "match", 2,
    "Associer chaque antibiotique à sa précaution chez l’enfant",
    ["Appariement"],
    ["Enfant", "Antibiotique"],
    "Précautions",
    "Antibiotique chez l’enfant : posologie en mg/kg, forme galénique et nombre de prises adapté, choisir la durée la plus courte efficace ; les tétracyclines sont évitées avant 8 ans (coloration définitive des dents) ; fluoroquinolones à éviter sauf exceptions (cartilage de croissance) ; éviter le cotrimoxazole et la ceftriaxone chez le nouveau-né (déplacement de la bilirubine de l’albumine, ictère nucléaire).",
    GPIP, saisie=appariement(("Doxycycline", "Coloration des dents"), ("Ciprofloxacine", "Cartilage de croissance"), ("Cotrimoxazole chez le nouveau-né", "Ictère nucléaire"), ("Amoxicilline", "Dose en mg/kg"))))
C(Carte("ainf-n3-res1", "177-20", "sante-publique", "Résistance bactérienne : conséquences", "multiple", 2,
    "Résistance bactérienne aux antibiotiques : conséquences ?",
    ["Échecs thérapeutiques", "Surmortalité", "Recours à des antibiotiques plus larges", "Diffusion épidémique"],
    ["Bactéries", "Santé publique"],
    "Conséquences",
    "La résistance bactérienne est un enjeu de santé publique mondial : échecs thérapeutiques, augmentation de la morbidité et de la mortalité (plusieurs milliers de décès par an en France), recours à des antibiotiques à plus large spectre (cercle vicieux), risque de diffusion épidémique (bactéries hautement résistantes émergentes) imposant mesures complémentaires et dépistage des contacts, surcoûts.",
    SPILF, saisie=multiple("+Échecs thérapeutiques", "+Surmortalité", "+Recours à des antibiotiques plus larges", "+Diffusion épidémique", "Baisse des durées d’hospitalisation", "Baisse des coûts de santé")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("ainf-o3-cls1", "177-03", "medicaments", "Antibiotiques : mécanismes d’action", "match", 2,
    "Associer chaque classe d’antibiotique à sa cible",
    ["Appariement"],
    ["Bactéries", "Cible"],
    "Classes",
    "Principales classes : bêtalactamines et glycopeptides (inhibent la synthèse du peptidoglycane de la paroi ; glycopeptides actifs sur la paroi des Gram positifs), aminosides, macrolides, tétracyclines (ribosome ; macrolides et tétracyclines actives sur intracellulaires ; tétracyclines : coloration dentaire avant 8 ans), fluoroquinolones (ADN gyrase/topo-isomérase IV), sulfamides-triméthoprime (synthèse des folates), nitro-imidazolés (anaérobies, ADN).",
    PILLY, saisie=appariement(("Amoxicilline", "Synthèse du peptidoglycane"), ("Ciprofloxacine", "ADN gyrase"), ("Cotrimoxazole", "Synthèse des folates"), ("Clarithromycine", "Ribosome"))))
C(Carte("ainf-o3-av1", "177-16", "medicaments", "Antiviraux : indications", "match", 2,
    "Relier chaque infection virale au traitement antiviral de référence",
    ["Appariement"],
    ["Virus", "Traitement"],
    "Molécules",
    "Pas de traitement spécifique pour la plupart des viroses courantes ; antiviraux disponibles : herpès simplex et VZV (aciclovir, valaciclovir), CMV (ganciclovir, valganciclovir ; letermovir en prophylaxie), grippe (oseltamivir), VIH (antirétroviraux), VHB (ténofovir, entécavir), VHC (antiviraux à action directe, guérison de plus de 95 %), SARS-CoV-2 chez les patients à risque (nirmatrelvir-ritonavir).",
    PILLY, saisie=appariement(("Grippe", "Oseltamivir"), ("Zona", "Valaciclovir"), ("CMV", "Ganciclovir"), ("Hépatite C", "Antiviraux à action directe"))))
C(Carte("ainf-o3-af1", "177-26", "medicaments", "Antifongiques : indications et interactions", "match", 2,
    "Associer chaque antifongique à son indication ou sa précaution",
    ["Appariement"],
    ["Champignons", "Traitement"],
    "Antifongiques",
    "Antifongiques : azolés topiques pour les mycoses superficielles ; fluconazole (candidoses), voriconazole (aspergillose invasive), azolés inhibiteurs du cytochrome P450 3A4 avec nombreuses interactions (anticoagulants oraux, statines, immunosuppresseurs) ; la candidémie se traite d’abord par échinocandine chez le patient instable ; teigne du cuir chevelu de l’enfant : griséofulvine ou terbinafine per os ; amphotéricine B (néphrotoxique) ; terbinafine : troubles du goût.",
    PILLY, saisie=appariement(("Candidémie, patient instable", "Échinocandine"), ("Aspergillose invasive", "Voriconazole"), ("Teigne du cuir chevelu de l’enfant", "Griséofulvine"), ("Néphrotoxicité", "Amphotéricine B"))))

# --- couverture 2026-12 (vague 49) ---
C(Carte("ainf-q3-tet1", "177-03", "medicaments", "Tétracyclines : âge", "unique", 2,
    "Tétracyclines : contre-indication liée à l’âge ?",
    ["Enfant de moins de 8 ans"],
    ["Antibiotique", "Pédiatrie"],
    "Contre-indication",
    "Classes d’antibiotiques : bêtalactamines et glycopeptides actifs sur la paroi (glycopeptides sur les Gram positifs), fluoroquinolones (ADN gyrase/topo-isomérase IV), aminosides et macrolides (ribosome), tétracyclines actives sur les intracellulaires, contre-indiquées avant 8 ans (coloration dentaire) et pendant la grossesse.",
    PILLY, saisie=unique("+Enfant de moins de 8 ans", "Sujet de plus de 75 ans", "Nourrisson de moins de 1 mois seulement", "Adolescent sportif")))

# --- couverture 2026-12 (vague 50) ---
C(Carte("ainf-r3-fq1", "177-03", "mecanismes", "Fluoroquinolones : cible", "unique", 2,
    "Fluoroquinolones : cible bactérienne ?",
    ["ADN gyrase et topo-isomérase IV"],
    ["Antibiotique", "ADN"],
    "Cible",
    "Classes d’antibiotiques et cibles : bêtalactamines (paroi, protéines de liaison à la pénicilline), glycopeptides actifs sur la paroi des Gram positifs, aminosides et tétracyclines (ribosome 30S), macrolides (50S), fluoroquinolones (ADN gyrase/topo-isomérase IV) ; tétracyclines actives sur intracellulaires, coloration dentaire avant 8 ans.",
    PILLY, saisie=unique("+ADN gyrase et topo-isomérase IV", "Protéines de liaison à la pénicilline (paroi)", "Ribosome 30S", "Membrane externe")))

# --- couverture 2026-12 (vague 53) ---
C(Carte("ainf-u3-c2g1", "177-06", "medicaments", "Céfuroxime : indication type", "unique", 2,
    "Céfuroxime : indication principale en pratique hospitalière ?",
    ["Antibioprophylaxie chirurgicale"],
    ["Céphalosporine", "Chirurgie"],
    "Indication",
    "Céphalosporines de 2e génération (céfuroxime) : actives sur streptocoques, staphylocoques méti-S et certaines entérobactéries ; inactives sur Listeria et entérocoques (comme toutes les céphalosporines) ; utilisées surtout en antibioprophylaxie chirurgicale ; allergie croisée rare avec les pénicillines.",
    PILLY, saisie=unique("+Antibioprophylaxie chirurgicale", "Méningite à Listeria", "Endocardite à entérocoque", "Infection à Pseudomonas aeruginosa nosocomiale")))
C(Carte("ainf-u3-pkd1", "177-23", "mecanismes", "Aminosides : mode d’action", "unique", 2,
    "Aminosides : modalité d’administration découlant de leur activité concentration-dépendante ?",
    ["Dose unique journalière"],
    ["Aminoside", "Rythme"],
    "Schéma",
    "Évaluation de l’activité antibactérienne : CMI (plus faible concentration inhibant la croissance visible), CMB ; bactéricidie temps-dépendante (bêta-lactamines : maintenir la concentration au-dessus de la CMI, perfusions répétées ou continues) ou concentration-dépendante (aminosides, fluoroquinolones : pic élevé, d’où une injection unique journalière des aminosides).",
    PILLY, saisie=unique("+Dose unique journalière", "Perfusion continue sur 24 heures", "Quatre injections quotidiennes", "Doses faibles répétées")))
C(Carte("ainf-u3-nn1", "177-30", "medicaments", "Nouveau-né : infection précoce", "multiple", 2,
    "Infection bactérienne néonatale précoce : antibiothérapie probabiliste ?",
    ["Amoxicilline", "Gentamicine"],
    ["Nouveau-né", "Sepsis"],
    "Antibiotiques",
    "Antibiothérapie du nouveau-né : posologies selon l’âge gestationnel et postnatal ; infection néonatale précoce (streptocoque B, E. coli) : amoxicilline + aminoside (gentamicine), céfotaxime si méningite ou signes de gravité ; la ceftriaxone est évitée chez le nouveau-né (hyperbilirubinémie, précipitation avec le calcium).",
    PILLY, saisie=multiple("+Amoxicilline", "+Gentamicine", "Ceftriaxone", "Fluoroquinolone")))

# --- questions nouvelles v70, lot 2 ---
C(Carte("v70-177-01", "177-01", "mecanismes", "Antibiotiques", "unique", 5,
    "Antibiotique concentration-dépendant : comment l’administrer ?",
    ["Dose unique élevée"],
    ["Aminosides", "Pic"],
    "Antibiothérapie",
    "Aminosides : une injection par jour, pic élevé ; bêtalactamines : temps au-dessus de la CMI.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Dose unique élevée", "Perfusion continue", "Petites doses fréquentes", "Voie locale")))
C(Carte("v70-177-02", "177-25", "medicaments", "Bon usage des antibiotiques", "unique", 5,
    "Antibiotiques « critiques » à épargner en ville : quelles familles ?",
    ["C3G et fluoroquinolones"],
    ["Résistances", "Alternatives d’abord"],
    "Antibiothérapie",
    "C3G, fluoroquinolones, amoxicilline-acide clavulanique sélectionnent le plus de résistances.",
    ("SPILF-SFP-GPIP · Choix et durées d’antibiothérapie, 2021", "https://www.infectiologie.com"), saisie=unique("+C3G et fluoroquinolones", "Pénicillines", "Macrolides et cyclines", "Pénicilline V et G")))
C(Carte("v70-177-03", "177-25", "sante-publique", "Bon usage des antibiotiques", "unique", 5,
    "Antibiothérapie : à quel moment la réévaluer systématiquement ?",
    ["48 à 72 heures"],
    ["Trace dans le dossier", "Désescalade"],
    "Durée",
    "Réévaluer indication, spectre, voie et durée à 48-72 h avec la microbiologie.",
    ("SPILF-SFP-GPIP · Choix et durées d’antibiothérapie, 2021", "https://www.infectiologie.com"), saisie=unique("+48 à 72 heures", "1 heure", "10 jours", "Fin de la boîte")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-177-04", "177-01", "mecanismes", "Antibiotiques", "unique", 7,
    "Bêtalactamines : quel paramètre prédit l’efficacité ?",
    ["Temps au-dessus de la CMI"],
    ["Prises rapprochées", "Perfusion prolongée"],
    "Antibiothérapie",
    "Les aminosides dépendent du pic.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Temps au-dessus de la CMI", "Pic de concentration", "Volume de distribution", "pH urinaire")))
C(Carte("v70-177-05", "177-21", "sante-publique", "Résistance bactérienne", "unique", 6,
    "Antibiotiques en France : quelle part est prescrite en ville ?",
    ["≈ 80 %"],
    ["Médecins généralistes surtout", "Pays gros consommateur"],
    "Antibiothérapie",
    "Le reste est prescrit à l’hôpital.",
    ("ANSM · Liste des antibiotiques critiques, 2015", "https://ansm.sante.fr"), saisie=unique("+≈ 80 %", "≈ 5 %", "≈ 25 %", "≈ 45 %")))
C(Carte("v70-177-06", "177-28", "germes", "Infections de l’enfant", "unique", 6,
    "Laryngite aiguë de l’enfant : quel virus domine ?",
    ["Parainfluenza"],
    ["Automne", "Toux aboyante"],
    "Microbiologie",
    "Le corticoïde oral soulage en quelques heures.",
    ("GPIP · Antibiothérapie de l’enfant", "https://www.gpip.fr"), saisie=unique("+Parainfluenza", "Rotavirus", "Parvovirus", "Coronavirus digestif")))
C(Carte("v70-177-07", "177-28", "germes", "Infections de l’enfant", "unique", 6,
    "Pneumonie de l’enfant de plus de 3 ans, début progressif : quel germe ?",
    ["Mycoplasme"],
    ["Toux sèche tenace", "Bon état général"],
    "Microbiologie",
    "Macrolide en première intention.",
    ("GPIP · Antibiothérapie de l’enfant", "https://www.gpip.fr"), saisie=unique("+Mycoplasme", "Streptocoque B", "Pseudomonas", "Legionella")))
C(Carte("v70-177-08", "177-30", "mecanismes", "Antibiotiques du nouveau-né", "unique", 7,
    "Nouveau-né : pourquoi espacer les doses d’aminoside ?",
    ["Rein immature"],
    ["Demi-vie longue", "Dosages sanguins"],
    "Mécanisme",
    "Filtration glomérulaire basse, surtout chez le prématuré.",
    ("GPIP · Antibiothérapie de l’enfant", "https://www.gpip.fr"), saisie=unique("+Rein immature", "Foie trop actif", "Peau fine", "Estomac acide")))
C(Carte("v70-177-09", "177-30", "medicaments", "Antibiotiques du nouveau-né", "unique", 7,
    "Nouveau-né ictérique : quelle céphalosporine éviter ?",
    ["Ceftriaxone"],
    ["Déplace la bilirubine", "Précipite avec le calcium"],
    "Traitement",
    "Le céfotaxime la remplace.",
    ("GPIP · Antibiothérapie de l’enfant", "https://www.gpip.fr"), saisie=unique("+Ceftriaxone", "Céfotaxime", "Céfazoline", "Ceftazidime")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-177-10", "177-25", "sante-publique", "Bon usage des antibiotiques", "unique", 7,
    "Classification AWaRe de l’OMS : quel groupe privilégier ?",
    ["Access"],
    ["Spectre étroit", "Amoxicilline"],
    "Évaluation",
    "Objectif : au moins 60 à 70 % des prescriptions.",
    ("SPILF-SFP-GPIP · Choix et durées d’antibiothérapie, 2021", "https://www.infectiologie.com"), saisie=unique("+Access", "Watch", "Reserve", "Alert")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-177-11", "177-04", "mecanismes", "Antibiotiques", "unique", 7,
    "Macrolides : quelle sous-unité du ribosome ciblent-ils ?",
    ["50S"],
    ["Synthèse protéique", "Bactériostatiques"],
    "Seuil",
    "Aminosides : 30S.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+50S", "30S", "60S", "80S")))
C(Carte("v70-177-12", "177-04", "mecanismes", "Antibiotiques", "unique", 7,
    "Vancomycine : quel composant de la paroi bloque-t-elle ?",
    ["D-Ala-D-Ala"],
    ["Gros peptide", "Inactive sur Gram négatif"],
    "Mécanisme",
    "D-Ala-D-Lac : résistance des entérocoques.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+D-Ala-D-Ala", "PLP", "ADN gyrase", "Acide mycolique")))
C(Carte("v70-177-13", "177-04", "mecanismes", "Antibiotiques", "unique", 7,
    "Bactéricide temps-dépendant : quelle famille ?",
    ["Bêtalactamines"],
    ["Perfusion prolongée ou continue", "Temps au-dessus de la CMI"],
    "Mécanisme",
    "Aminosides : dose unique élevée.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Bêtalactamines", "Aminosides", "Fluoroquinolones", "Colistine")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-177-14", "177-01", "mecanismes", "Antibiotiques", "unique", 7,
    "Aminosides : quel mode bactéricide ?",
    ["Concentration-dépendant"],
    ["Pic élevé", "Injection unique quotidienne"],
    "Mécanisme",
    "Effet post-antibiotique prolongé.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Concentration-dépendant", "Temps-dépendant", "Bactériostatique", "Fongicide")))
C(Carte("v70-177-15", "177-01", "mecanismes", "Antibiotiques", "unique", 7,
    "Bêtalactamines : sur quelle structure bactérienne agissent-elles ?",
    ["Paroi"],
    ["Protéines liant la pénicilline", "Peptidoglycane"],
    "Antibiothérapie",
    "Inactives sur mycoplasmes.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Paroi", "Ribosome", "ADN gyrase", "Membrane externe")))
C(Carte("v70-177-16", "177-02", "mecanismes", "Antibiotiques", "unique", 7,
    "Métronidazole : quel spectre ?",
    ["Anaérobies"],
    ["Certains parasites aussi", "Effet antabuse"],
    "Mécanisme",
    "Giardia, amibes, Trichomonas.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Anaérobies", "Cocci à Gram positif aérobies", "Mycobactéries", "Pseudomonas")))
C(Carte("v70-177-17", "177-02", "mecanismes", "Antibiotiques", "unique", 7,
    "Aztréonam : quelles bactéries ne couvre-t-il jamais ?",
    ["Gram positif"],
    ["Monobactame", "Allergie à la pénicilline"],
    "Microbiologie",
    "Anaérobies non couverts non plus.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Gram positif", "Entérobactéries", "Pseudomonas", "Gram négatif aérobies")))
C(Carte("v70-177-18", "177-05", "medicaments", "Antibiotiques", "unique", 7,
    "Homme âgé sous amoxicilline-acide clavulanique : quelle complication retardée redouter ?",
    ["Hépatite cholestatique"],
    ["Homme âgé", "Jusqu’à 6 semaines après l’arrêt"],
    "Traitement",
    "Préférer l’amoxicilline seule.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Hépatite cholestatique", "Stéatose", "Cirrhose", "Hémangiome")))
C(Carte("v70-177-19", "177-08", "medicaments", "Antibiotiques", "unique", 7,
    "Quelle céphalosporine agit sur Pseudomonas ?",
    ["Ceftazidime"],
    ["Céfépime aussi", "Aminoside associé si grave"],
    "Traitement",
    "Ceftolozane en recours.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Ceftazidime", "Ceftriaxone", "Céfazoline", "Cefpodoxime")))
C(Carte("v70-177-20", "177-09", "medicaments", "Antibiotiques", "unique", 7,
    "Amikacine : quel dosage vérifie l’efficacité ?",
    ["Pic, 30 min après la perfusion"],
    ["Concentration-dépendant", "8 fois la CMI"],
    "Biologie",
    "Résiduelle : toxicité.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Pic, 30 min après la perfusion", "Résiduelle avant la 5e dose", "Dosage urinaire", "Aire à 24 heures")))
C(Carte("v70-177-21", "177-10", "complications", "Antibiotiques", "unique", 7,
    "Fluoroquinolone : quel tendon est le plus menacé ?",
    ["Achille"],
    ["Corticoïdes, sujet âgé", "Arrêt immédiat"],
    "Anatomie",
    "Anévrisme aortique aussi.",
    ("ANSM · Fluoroquinolones : restrictions d’utilisation, 2019", "https://ansm.sante.fr"), saisie=unique("+Achille", "Quadriceps", "Biceps", "Rotulien")))
C(Carte("v70-177-22", "177-11", "medicaments", "Antibiotiques", "unique", 7,
    "Cotrimoxazole : quel anticancéreux ne jamais lui associer ?",
    ["Méthotrexate"],
    ["Pancytopénie", "Deux anti-folates"],
    "Traitement",
    "Folinate en antidote.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Méthotrexate", "Doxorubicine", "Vincristine", "Tamoxifène")))
C(Carte("v70-177-23", "177-14", "medicaments", "Antibiotiques", "unique", 7,
    "Métronidazole : quel trouble du goût signale-t-il ?",
    ["Goût métallique"],
    ["Alcool interdit", "Nausées"],
    "Traitement",
    "Neuropathie si traitement long.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Goût métallique", "Perte totale définitive", "Goût sucré", "Goût salé")))
C(Carte("v70-177-24", "177-15", "medicaments", "Antibiotiques", "unique", 7,
    "Vancomycine : quelle concentration résiduelle viser en perfusion discontinue ?",
    ["15 à 20 mg/L"],
    ["Infection grave", "Prélèvement avant l’injection"],
    "Seuil",
    "Créatinine tous les 2-3 jours.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+15 à 20 mg/L", "1 à 2 mg/L", "60 à 80 mg/L", "100 mg/L")))
C(Carte("v70-177-25", "177-17", "medicaments", "Antibiotiques", "unique", 7,
    "Quel antiépileptique perd son efficacité sous carbapénème ?",
    ["Valproate"],
    ["Chute du taux en 24 heures", "Association déconseillée"],
    "Traitement",
    "Changer d’antibiotique ou d’antiépileptique.",
    ("ANSM · Liste des antibiotiques critiques, 2015", "https://ansm.sante.fr"), saisie=unique("+Valproate", "Topiramate", "Lamotrigine", "Prégabaline")))
C(Carte("v70-177-26", "177-19", "medicaments", "Antirétroviraux", "unique", 7,
    "Ténofovir disoproxil : quel organe surveiller ?",
    ["Rein"],
    ["Tubulopathie proximale", "Os aussi"],
    "Anatomie",
    "Créatinine, phosphore, protéinurie.",
    ("CNS · Recommandations de prise en charge des personnes vivant avec le VIH", "https://cns.sante.fr"), saisie=unique("+Rein", "Œil", "Thyroïde", "Oreille")))
C(Carte("v70-177-27", "177-20", "sante-publique", "Résistance bactérienne", "unique", 7,
    "Résistance aux antibiotiques : combien de décès par an en France ?",
    ["≈ 5 000"],
    ["Morts associées ou attribuables", "Un euro sur consommation"],
    "Antibiothérapie",
    "Ordre de grandeur, Santé publique France.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+≈ 5 000", "≈ 50", "≈ 500 000", "≈ 60 000")))
C(Carte("v70-177-28", "177-21", "mecanismes", "Résistance bactérienne", "unique", 7,
    "SARM : quel gène de résistance ?",
    ["mecA"],
    ["PLP2a modifiée", "Toutes bêtalactamines ou presque"],
    "Génétique",
    "vanA : entérocoques.",
    ("ANSM · Liste des antibiotiques critiques, 2015", "https://ansm.sante.fr"), saisie=unique("+mecA", "vanA", "KRAS", "OXA-48")))
C(Carte("v70-177-29", "177-27", "medicaments", "Antiparasitaires", "unique", 7,
    "Avant ivermectine en Afrique centrale : quelle filariose exclure ?",
    ["Loase"],
    ["Microfilarémie massive", "Encéphalopathie"],
    "Traitement",
    "Loa loa.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Loase", "Onchocercose", "Filariose lymphatique", "Dracunculose")))
C(Carte("v70-177-30", "177-30", "medicaments", "Antibiotiques", "unique", 7,
    "Nouveau-né infecté dans les 72 premières heures : quelle association ?",
    ["Amoxicilline-gentamicine"],
    ["Streptocoque B, E. coli, Listeria", "Hémoculture"],
    "Traitement",
    "Céfotaxime si méningite ou gravité.",
    ("GPIP · Antibiothérapie de l’enfant", "https://www.gpip.fr"), saisie=unique("+Amoxicilline-gentamicine", "Vancomycine-imipénème", "Ceftriaxone-métronidazole", "Azithromycine-rifampicine")))
C(Carte("v70-177-31", "177-32", "signes", "Antibiotiques de l’enfant", "unique", 7,
    "Amoxicilline chez l’enfant : éruption au 7e jour sans prurit ni signe grave, conduite ?",
    ["Avis allergologique à distance"],
    ["Souvent virale", "Test de réintroduction"],
    "Sémiologie",
    "Moins de 10 % sont allergiques.",
    ("GPIP · Antibiothérapie de l’enfant", "https://www.gpip.fr"), saisie=unique("+Avis allergologique à distance", "Éviction à vie d’emblée", "Adrénaline", "Hospitalisation")))

# --- questions nouvelles v70, lot 11 ---
C(Carte("v70-177-32", "177-23", "mecanismes", "Antibiotiques", "unique", 7,
    "CMB : que mesure-t-elle ?",
    ["Concentration qui tue 99,99 %"],
    ["Bactéricide si proche de la CMI", "Rapport ≤ 4"],
    "Mécanisme",
    "CMI : inhibition visible.",
    ("CA-SFM / EUCAST · Comité de l’antibiogramme de la Société française de microbiologie", "https://www.sfm-microbiologie.org"), saisie=unique("+Concentration qui tue 99,99 %", "Concentration inhibant la croissance", "Temps d’action", "Volume de diffusion")))
C(Carte("v71-177-01", "177-14", "medicaments", "Métronidazole", "unique", 7,
    "Métronidazole ajouté à la warfarine : quel effet sur l’INR ?",
    ["Il augmente"],
    ["Interaction", "Risque hémorragique"],
    "Effet",
    "Il inhibe le métabolisme de la warfarine. On contrôle l’INR dans les jours qui suivent.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Il augmente", "Il baisse", "Il reste stable", "Il devient indosable")))
C(Carte("v71-177-02", "177-14", "germes", "Métronidazole", "unique", 10,
    "Quelle bactérie anaérobie résiste naturellement au métronidazole ?",
    ["Cutibacterium acnes"],
    ["Bacille à Gram positif", "Infection de prothèse"],
    "Bactérie",
    "Les bacilles à Gram positif non sporulés, dont Cutibacterium et Actinomyces, échappent au métronidazole.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Cutibacterium acnes", "Bacteroides fragilis", "Clostridioides difficile", "Clostridium perfringens")))
C(Carte("v71-177-03", "177-01", "mecanismes", "Histoire des antibiotiques", "unique", 2,
    "D’où vient la pénicilline découverte par Fleming ?",
    ["D’une moisissure"],
    ["Boîte de culture oubliée", "1928"],
    "Origine",
    "Penicillium empêchait les staphylocoques de pousser autour de lui. C’est l’idée même d’antibiose.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+D’une moisissure", "D’une algue", "D’une plante", "D’un virus")))
C(Carte("v71-177-04", "177-01", "mecanismes", "Tolérance et résistance", "unique", 8,
    "Quelle bactérie n’a aucune paroi, donc ignore les bêtalactamines ?",
    ["Mycoplasme"],
    ["Résistance naturelle", "Macrolides"],
    "Bactérie",
    "Sans peptidoglycane, il n’y a pas de cible. On choisit un macrolide, une cycline ou une fluoroquinolone.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Mycoplasme", "Pneumocoque", "Entérocoque", "Méningocoque")))
C(Carte("v71-177-05", "177-10", "medicaments", "Fluoroquinolones", "unique", 7,
    "Fluoroquinolones : quel supplément réduit leur absorption ?",
    ["Fer"],
    ["Chélation", "Calcium et magnésium aussi"],
    "Supplément",
    "Il faut espacer les prises de plus de deux heures. L’échec du traitement est sinon possible.",
    ("ANSM · Fluoroquinolones : restrictions d’utilisation, 2019", "https://ansm.sante.fr"), saisie=unique("+Fer", "Vitamine C", "Vitamine D", "Acide folique")))
C(Carte("v71-177-06", "177-10", "complications", "Fluoroquinolones", "unique", 8,
    "Fluoroquinolones : quelle complication vasculaire grave est signalée ?",
    ["Dissection de l’aorte"],
    ["Anévrisme connu", "Sujet âgé"],
    "Complication",
    "Elles fragilisent le collagène, comme pour les tendons. On les évite en cas d’anévrisme ou de syndrome de Marfan.",
    ("ANSM · Fluoroquinolones : restrictions d’utilisation, 2019", "https://ansm.sante.fr"), saisie=unique("+Dissection de l’aorte", "Embolie gazeuse", "Maladie de Horton", "Phlébite du bras")))
C(Carte("v71-177-07", "177-25", "medicaments", "Épargne antibiotique", "unique", 6,
    "Deux familles très pourvoyeuses de résistances en ville : lesquelles ?",
    ["C3G et fluoroquinolones"],
    ["Dernier recours", "BLSE"],
    "Familles",
    "Elles sélectionnent des entérobactéries productrices de BLSE et exposent à Clostridioides difficile.",
    ("SPILF-SFP-GPIP · Choix et durées d’antibiothérapie, 2021", "https://www.infectiologie.com"), saisie=unique("+C3G et fluoroquinolones", "Pénicillines M et macrolides", "Tétracyclines et fosfomycine", "Pénicilline G et cotrimoxazole")))
C(Carte("v71-177-08", "177-25", "sante-publique", "Classement de l’OMS", "unique", 7,
    "Amoxicilline dans le classement AWaRe : quel groupe ?",
    ["Access"],
    ["Première intention", "Spectre étroit"],
    "Groupe",
    "L’OMS veut que la majorité des consommations vienne de ce groupe, moins pourvoyeur de résistances.",
    ("SPILF-SFP-GPIP · Choix et durées d’antibiothérapie, 2021", "https://www.infectiologie.com"), saisie=unique("+Access", "Watch", "Reserve", "Avoid")))
C(Carte("v71-177-09", "177-14", "medicaments", "Effet gustatif", "unique", 4,
    "« Tout a un goût de fer » pendant un traitement : quel antibiotique ?",
    ["Métronidazole"],
    ["Imidazolé", "Alcool à éviter"],
    "Antibiotique",
    "L’effet disparaît à l’arrêt. Prévenir le patient évite un arrêt prématuré.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Métronidazole", "Amoxicilline", "Pristinamycine", "Doxycycline")))
C(Carte("v71-177-10", "177-14", "medicaments", "Interaction avec les AVK", "unique", 6,
    "INR à 5,8 après une cure pour amibiase : quelle interaction ?",
    ["INR augmenté par métronidazole"],
    ["CYP2C9", "Saignement"],
    "Interaction",
    "Il freine la dégradation de la warfarine. On contrôle l’INR dès le troisième jour.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+INR augmenté par métronidazole", "INR abaissé par métronidazole", "Absorption d’AVK diminuée", "Vitamine K en excès")))
C(Carte("v71-177-11", "177-14", "germes", "Résistance naturelle", "unique", 8,
    "Infection de prothèse d’épaule à anaérobie résistant au métronidazole : quel germe ?",
    ["Cutibacterium acnes"],
    ["Bacille à Gram positif", "Peau sébacée"],
    "Germe",
    "Les anaérobies à Gram positif non sporulés échappent souvent aux imidazolés. Il reste sensible aux bêtalactamines.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Cutibacterium acnes", "Bacteroides fragilis", "Clostridioides difficile", "Fusobacterium")))
C(Carte("v71-177-12", "177-01", "mecanismes", "Deux modes d’action", "unique", 3,
    "Endocardite ou neutropénie : quel mode d’action antibiotique préférer ?",
    ["Bactéricide"],
    ["Défenses absentes", "Détruit la bactérie"],
    "Mode",
    "Un bactériostatique arrête la multiplication et laisse finir les défenses de l’hôte.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Bactéricide", "Bactériostatique", "Antiseptique", "Virucide")))
C(Carte("v71-177-13", "177-01", "medicaments", "Schéma des aminosides", "unique", 6,
    "Gentamicine : comment atteindre un pic élevé ?",
    ["Dose unique élevée"],
    ["Pic sur CMI", "Toxicité moindre"],
    "Schéma",
    "Une grosse dose par jour tue mieux et laisse au rein le temps de l’éliminer.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Dose unique élevée", "Perfusion continue", "Quatre petites doses", "Voie orale fractionnée")))
C(Carte("v71-177-14", "177-01", "mecanismes", "Perfusion continue", "unique", 7,
    "Pipéracilline en perfusion prolongée : quel paramètre améliore-t-on ?",
    ["Temps au-dessus de la CMI"],
    ["Bêtalactamine", "Réanimation"],
    "Paramètre",
    "Ces antibiotiques agissent selon la durée d’exposition. D’où les perfusions prolongées en réanimation.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Temps au-dessus de la CMI", "Pic plasmatique", "Volume de distribution", "Liaison protéique")))
C(Carte("v71-177-15", "177-01", "mecanismes", "Mur bactérien", "unique", 4,
    "Glycopeptides et pénicillines : quelle cible bactérienne partagent-ils ?",
    ["La paroi"],
    ["Peptidoglycane", "Lyse"],
    "Cible",
    "La paroi se fragilise et la bactérie éclate. Les cellules humaines n’en ont pas.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+La paroi", "Le ribosome", "L’ADN gyrase", "La membrane")))
C(Carte("v71-177-16", "177-01", "sante-publique", "Histoire", "unique", 3,
    "Penicillium notatum, 1928 : de quel type d’organisme vient la pénicilline ?",
    ["D’une moisissure"],
    ["Alexander Fleming", "Boîte contaminée"],
    "Origine",
    "Une spore a contaminé une culture de staphylocoques et arrêté leur croissance autour d’elle.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+D’une moisissure", "D’une algue", "D’un virus", "D’une fougère")))
C(Carte("v71-177-17", "177-01", "germes", "Bactérie sans paroi", "unique", 6,
    "Pneumonie de l’adolescent insensible à l’amoxicilline : quelle bactérie sans paroi ?",
    ["Mycoplasme"],
    ["Toux traînante", "Macrolide"],
    "Bactérie",
    "Sans peptidoglycane, les bêtalactamines n’ont pas de cible. Macrolides et doxycycline agissent.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Mycoplasme", "Pneumocoque", "Haemophilus", "Klebsiella")))
C(Carte("v71-177-18", "177-23", "medicaments", "Rythme des aminosides", "unique", 5,
    "Pyélonéphrite grave, gentamicine à 6 mg/kg : quel schéma sur 24 heures ?",
    ["Dose unique journalière"],
    ["Pic élevé", "Oreille et rein protégés"],
    "Rythme",
    "Un pic élevé tue mieux et l’intervalle long protège le rein et l’oreille.",
    ("CA-SFM / EUCAST · Comité de l’antibiogramme de la Société française de microbiologie", "https://www.sfm-microbiologie.org"), saisie=unique("+Dose unique journalière", "Deux prises par jour", "Trois prises par jour", "Perfusion continue")))
C(Carte("v71-177-19", "177-23", "mecanismes", "Tuer ou arrêter", "unique", 7,
    "99,99 % des bactéries tuées en 24 heures : quelle concentration définit-on ?",
    ["CMB"],
    ["Bactéricide", "Endocardite"],
    "Concentration",
    "La CMI arrête seulement la croissance visible. Pour un bactéricide, les deux sont proches.",
    ("CA-SFM / EUCAST · Comité de l’antibiogramme de la Société française de microbiologie", "https://www.sfm-microbiologie.org"), saisie=unique("+CMB", "CMI", "CI50", "Pic plasmatique")))
C(Carte("v71-177-20", "177-10", "medicaments", "Interaction minérale", "unique", 4,
    "Lévofloxacine : quel complément prendre à distance ?",
    ["Fer"],
    ["Chélation", "Deux heures avant"],
    "Complément",
    "Magnésium, calcium et pansements gastriques ont le même effet.",
    ("ANSM · Fluoroquinolones : restrictions d’utilisation, 2019", "https://ansm.sante.fr"), saisie=unique("+Fer", "Vitamine C", "Vitamine D", "Iode")))
C(Carte("v71-177-21", "177-10", "complications", "Aorte et antibiotique", "unique", 7,
    "Anévrisme aortique connu : pourquoi éviter une fluoroquinolone ?",
    ["Risque de dissection"],
    ["Collagène", "Alerte européenne de 2018"],
    "Risque",
    "Le risque concerne aussi le syndrome de Marfan. Les tendons souffrent du même mécanisme.",
    ("ANSM · Fluoroquinolones : restrictions d’utilisation, 2019", "https://ansm.sante.fr"), saisie=unique("+Risque de dissection", "Risque de cataracte", "Risque de lithiase", "Risque de surdité")))
C(Carte("v71-177-22", "177-14", "medicaments", "Bouche de métal", "unique", 3,
    "Quel antibiotique laisse un goût de métal dans la bouche ?",
    ["Métronidazole"],
    ["Alcool déconseillé", "Anaérobies"],
    "Antibiotique",
    "Une neuropathie apparaît si le traitement se prolonge.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Métronidazole", "Amoxicilline", "Azithromycine", "Céfixime")))
C(Carte("v71-177-23", "177-01", "mecanismes", "Tuer ou freiner", "unique", 3,
    "Que fait un antibiotique bactériostatique ?",
    ["Freine la multiplication"],
    ["Macrolides, cyclines", "Défenses nécessaires"],
    "Effet",
    "Dans l’endocardite, on choisit un bactéricide.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Freine la multiplication", "Tue les bactéries", "Détruit les spores", "Neutralise les toxines")))
C(Carte("v71-177-24", "177-01", "mecanismes", "Pic de l’aminoside", "unique", 6,
    "Pourquoi donne-t-on la gentamicine en une seule injection par jour ?",
    ["Effet concentration-dépendant"],
    ["Pic élevé", "Vallée basse"],
    "Raison",
    "Le pic fait l’efficacité, la vallée fait la toxicité.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Effet concentration-dépendant", "Effet temps-dépendant", "Prix élevé", "Veines fragiles")))
C(Carte("v71-177-25", "177-14", "medicaments", "Macrolide et bouche", "unique", 5,
    "Clarithromycine : quel désagrément buccal est classique ?",
    ["Goût métallique"],
    ["Dès les premières prises", "Réversible"],
    "Désagrément",
    "Le métronidazole donne la même plainte.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Goût métallique", "Gencives gonflées", "Dents brunes", "Hypersalivation")))
C(Carte("v71-177-26", "177-01", "mecanismes", "Paroi détruite", "unique", 4,
    "Comment qualifie-t-on l’action des bêta-lactamines ?",
    ["Bactéricide"],
    ["Paroi bactérienne", "Temps au-dessus de la CMI"],
    "Action",
    "Les tétracyclines, elles, freinent seulement la croissance.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Bactéricide", "Bactériostatique", "Fongicide", "Virostatique")))
C(Carte("v71-177-27", "177-16", "medicaments", "On en guérit", "unique", 3,
    "Contre quel virus chronique une cure orale de 8 à 12 semaines suffit-elle ?",
    ["Hépatite C"],
    ["Antiviraux à action directe", "Plus de 95 % de succès"],
    "Virus",
    "La guérison n’empêche pas une réinfection.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Hépatite C", "Hépatite B", "VIH", "Herpès")))
C(Carte("v71-177-28", "177-16", "medicaments", "Rien à prescrire contre le virus", "unique", 3,
    "Quel exanthème viral se traite sans aucun antiviral en ville ?",
    ["Rougeole"],
    ["Vitamine A chez certains", "Isolement et déclaration"],
    "Maladie",
    "La prévention repose sur deux doses de ROR.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Rougeole", "Varicelle de l’adulte", "Zona", "Herpès génital")))
C(Carte("v71-177-29", "177-16", "medicaments", "Dans les cinq premiers jours", "unique", 4,
    "Sujet à risque, test SARS-CoV-2 positif : quelle association orale prescrire ?",
    ["Nirmatrelvir-ritonavir"],
    ["Interactions médicamenteuses", "Cinq jours"],
    "Association",
    "Le ritonavir bloque le CYP3A4.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Nirmatrelvir-ritonavir", "Sofosbuvir-velpatasvir", "Lopinavir-ribavirine", "Ténofovir-emtricitabine")))
C(Carte("v71-177-30", "177-19", "complications", "Une filtration à surveiller", "unique", 1,
    "Prophylaxie ou traitement par ténofovir disoproxil : quelle toxicité dépister par la prise de sang ?",
    ["Rein"],
    ["Tubulopathie de Fanconi", "Créatinine et phosphore"],
    "Organe",
    "On dose la créatinine et le phosphore.",
    ("CNS · Recommandations de prise en charge des personnes vivant avec le VIH", "https://cns.sante.fr"), saisie=unique("+Rein", "Moelle osseuse", "Muscle", "Thyroïde")))
C(Carte("v71-177-31", "177-32", "prises-en-charge", "Pas d’étiquette à vie", "unique", 2,
    "Petit garçon au septième jour d’amoxicilline, macules sans fièvre ni œdème : quelle suite donner ?",
    ["Avis allergologique à distance"],
    ["Test de réintroduction", "Neuf enfants sur dix tolèrent la reprise"],
    "Suite",
    "Neuf fois sur dix, l’allergie n’est pas confirmée.",
    ("GPIP · Antibiothérapie de l’enfant", "https://www.gpip.fr"), saisie=unique("+Avis allergologique à distance", "Interdiction définitive des pénicillines", "Adrénaline en urgence", "Biopsie cutanée immédiate")))
C(Carte("v71-177-32", "177-08", "medicaments", "Une ampoule sans attendre", "unique", 1,
    "Visite à domicile, fièvre et taches nécrotiques qui s’étendent : quel antibiotique injecter ?",
    ["Ceftriaxone"],
    ["IV, sinon IM", "Appel du 15"],
    "Antibiotique",
    "On l’injecte en IM si la voie veineuse échoue.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Ceftriaxone", "Azithromycine", "Gentamicine seule", "Ciprofloxacine")))
C(Carte("v71-177-33", "177-30", "mecanismes", "Une dose, puis on attend", "unique", 2,
    "Prématuré sous gentamicine : qu’est-ce qui prolonge la demi-vie du produit ?",
    ["Rein immature"],
    ["Filtration glomérulaire basse", "Dosage résiduel"],
    "Explication",
    "La filtration mûrit au fil des semaines.",
    ("GPIP · Antibiothérapie de l’enfant", "https://www.gpip.fr"), saisie=unique("+Rein immature", "Foie hypertrophié", "Peau trop fine", "Digestion accélérée")))
C(Carte("v71-177-34", "177-30", "medicaments", "La bilirubine délogée", "unique", 2,
    "Ictère néonatal : quel antibiotique déplace la bilirubine de l’albumine ?",
    ["Ceftriaxone"],
    ["Incompatible avec le calcium IV", "Céfotaxime préféré"],
    "Antibiotique",
    "Le risque est l’ictère nucléaire.",
    ("GPIP · Antibiothérapie de l’enfant", "https://www.gpip.fr"), saisie=unique("+Ceftriaxone", "Amoxicilline", "Céfotaxime", "Gentamicine")))
C(Carte("v71-177-35", "177-04", "mecanismes", "Une usine à protéines bloquée", "unique", 3,
    "Azithromycine et clindamycine : sur quelle partie du ribosome bactérien se fixent-elles ?",
    ["50S"],
    ["ARNr 23S méthylé si résistance", "Bactériostatiques"],
    "Sous-unité",
    "La méthylation de l’ARNr 23S confère la résistance.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+50S", "30S", "40S", "60S")))
C(Carte("v71-177-36", "177-04", "medicaments", "Rester longtemps au-dessus de la CMI", "unique", 2,
    "Perfusion prolongée ou prises rapprochées : pour quels antibiotiques tueurs est-ce utile ?",
    ["Bêtalactamines"],
    ["Temps au-dessus de la CMI", "Paroi bactérienne"],
    "Famille",
    "Les aminosides, eux, dépendent de la concentration.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+Bêtalactamines", "Aminosides", "Quinolones", "Polymyxines")))
C(Carte("v71-177-37", "177-20", "sante-publique", "Des morts évitables", "unique", 3,
    "Bactéries résistantes : quelle mortalité annuelle leur attribue-t-on en France ?",
    ["≈ 5 000"],
    ["Plus que la route", "Environ 125 000 infections"],
    "Mortalité",
    "Environ 125 000 infections à germe résistant surviennent par an.",
    ("CMIT · ECN.Pilly, Maladies infectieuses et tropicales, item 177", "https://www.infectiologie.com"), saisie=unique("+≈ 5 000", "≈ 50", "≈ 300", "≈ 100 000")))
