"""Item 359 · Détresse et insuffisance respiratoire aiguë du nourrisson, de l’enfant et de l’adulte."""

from outils import Carte, Lot, appariement, curseur, multiple, ordre, precision as P, tri, unique, vrai_faux

SRLF = ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org")
ERC = ("ERC 2021 · Guidelines for Resuscitation", "https://doi.org/10.1016/j.resuscitation.2021.02.003")
SFP = ("Société française de pédiatrie · Détresse respiratoire", "https://www.sfpediatrie.com")
ARDS = ("Définition de Berlin du SDRA", "https://doi.org/10.1001/jama.2012.5669")

LOT = Lot(items=[359], theme={359: "ped"}, icone={359: "breath"}, etiquette={359: "Détresse respiratoire aiguë"})
C = LOT.cartes.append

C(Carte("dra-def", "359-01", "seuils", "Insuffisance respiratoire aiguë", "range", 2,
    "PaO2 en air ambiant définissant l’hypoxémie de l’insuffisance respiratoire aiguë ?",
    ["60 mmHg", "< 60 mmHg"],
    ["SpO2 < 90 %", "Défaillance de l’échangeur ou de la pompe", "Détresse : traduction clinique"],
    "Gazométrie",
    "L’IRA est définie par une PaO2 < 60 mmHg en air ambiant, ± hypercapnie ; la détresse respiratoire en est l’expression clinique.",
    SRLF, saisie=curseur("PaO2", 60, 30, 100, 5, "mmHg")))
C(Carte("dra-fr-age", "359-02", "seuils", "Fréquence respiratoire selon l’âge", "match", 3,
    "Associe chaque âge à la fréquence respiratoire anormale (polypnée)",
    ["Appariement âge et polypnée"],
    ["Seuils OMS", "Compter sur une minute"],
    "Âge",
    "Polypnée (OMS) : > 60/min avant 2 mois, > 50/min de 2 à 12 mois, > 40/min de 1 à 5 ans ; > 25-30/min chez l’adulte.",
    SFP, saisie=appariement(("Nourrisson de 1 mois", "> 60/min"), ("Nourrisson de 6 mois", "> 50/min"), ("Enfant de 3 ans", "> 40/min"),
                            ("Adulte", "> 25/min"))))
C(Carte("dra-shunt", "359-03", "mecanismes", "Mécanismes de l’hypoxémie", "match", 4,
    "Associe chaque mécanisme d’hypoxémie à son exemple",
    ["Appariement mécanismes d’hypoxémie"],
    ["Effet shunt corrigé par l’O2", "Shunt vrai non corrigé"],
    "Mécanismes",
    "Hypoventilation alvéolaire (hypercapnie), anomalies du rapport ventilation/perfusion (BPCO, EP), shunt vrai non corrigé par l’O2 (SDRA, atélectasie), trouble de diffusion (PID).",
    SRLF, saisie=appariement(("Surdosage en morphine", "Hypoventilation alvéolaire"), ("Pneumonie lobaire", "Shunt"),
                             ("Embolie pulmonaire", "Inégalités ventilation-perfusion"), ("Fibrose pulmonaire", "Trouble de diffusion"))))
C(Carte("dra-pompe", "359-04", "mecanismes", "Défaillance de la pompe ventilatoire", "multi", 4,
    "Causes d’insuffisance respiratoire par atteinte de la pompe ventilatoire ?",
    ["Neuromusculaire, dépression centrale, paroi thoracique"],
    ["Hypercapnie", "Poumon normal", "Capacité vitale"],
    "Pompe",
    "Atteinte de la commande (opioïdes, AVC), du nerf ou du muscle (Guillain-Barré, myasthénie, SLA), de la paroi (volet, cyphoscoliose, obésité) : hypoventilation et hypercapnie.",
    SRLF, saisie=multiple("+Syndrome de Guillain-Barré", "+Myasthénie", "+Surdosage en opioïdes", "+Volet costal", "Pneumonie franche", "OAP cardiogénique")))
C(Carte("dra-sdra", "359-05", "maladies", "SDRA", "diagnosis", 4,
    "Hypoxémie sévère, opacités bilatérales, une semaine après une pancréatite, cœur normal ?",
    ["SDRA", "Syndrome de détresse respiratoire aiguë", "Œdème lésionnel"],
    ["PaO2/FiO2 ≤ 300", "Non cardiogénique", "Pneumonie, sepsis, inhalation"],
    "Berlin",
    "Le SDRA (Berlin) : délai < 7 jours, opacités bilatérales non expliquées par une cause cardiaque, PaO2/FiO2 ≤ 300 sous PEP ≥ 5 ; causes : pneumonie, sepsis, inhalation, pancréatite.",
    ARDS, precisions=[P("Seuil de PaO2/FiO2 du SDRA sévère ?", saisie=unique("+≤ 100", "≤ 200", "≤ 300"))]))
C(Carte("dra-mmh", "359-05", "maladies", "Maladie des membranes hyalines", "diagnosis", 4,
    "Prématuré de 30 SA, détresse respiratoire dès la naissance, aspect en verre dépoli ?",
    ["Maladie des membranes hyalines", "MMH", "Déficit en surfactant"],
    ["Prévention par corticothérapie anténatale", "Prématurité", "Traitement intratrachéal"],
    "Immaturité pulmonaire",
    "La maladie des membranes hyalines, par déficit en surfactant du prématuré, donne une détresse précoce ; prévention par corticothérapie anténatale, traitement par surfactant exogène.",
    SFP))
C(Carte("dra-gravite", "359-06", "signes", "Signes de gravité respiratoire", "multi", 2,
    "Signes de gravité d’une détresse respiratoire aiguë ?",
    ["Tirage, respiration paradoxale, cyanose, troubles de conscience, signes de choc"],
    ["Lutte, épuisement, retentissement", "Gazométrie : acidose"],
    "Gravité",
    "Signes de lutte (tirage, battement des ailes du nez, balancement thoraco-abdominal), d’épuisement (bradypnée, pauses), et de retentissement (cyanose, sueurs, troubles de conscience, choc).",
    SRLF, saisie=multiple("+Balancement thoraco-abdominal", "+Cyanose", "+Troubles de la conscience", "+Battement des ailes du nez",
                          "Toux grasse isolée", "Fièvre isolée")))
C(Carte("dra-gaz", "359-06", "biologie", "Gaz du sang de gravité", "truefalse", 3,
    "Gaz du sang d’une détresse respiratoire : vrai ou faux ?",
    ["Acidose hypercapnique et hyperlactatémie sont des signes de gravité"],
    ["pH", "Lactates"],
    "Gazométrie",
    "Une acidose respiratoire (pH < 7,35 avec PaCO2 > 45 mmHg), une hypoxémie profonde ou une hyperlactatémie signent la gravité ; une normocapnie peut traduire l’épuisement chez l’asthmatique.",
    SRLF, saisie=vrai_faux("V Une acidose hypercapnique est un signe de gravité | Une acidose hypercapnique est rassurante", "V Une normocapnie chez un asthmatique en crise est inquiétante | Une normocapnie chez un asthmatique en crise est rassurante",
                           "F Une hypocapnie signe l’épuisement | Une hypocapnie traduit le plus souvent une hyperventilation", "V Une hyperlactatémie traduit une hypoxie tissulaire | Une hyperlactatémie exclut une hypoxie tissulaire")))
C(Carte("dra-ce-enfant", "359-07", "signes", "Syndrome de pénétration", "diagnosis", 2,
    "Accès brutal de suffocation et toux chez un enfant qui jouait avec de petits objets ?",
    ["Syndrome de pénétration", "Inhalation de corps étranger", "Corps étranger des voies aériennes"],
    ["Toux quinteuse brutale", "Cyanose", "Puis intervalle libre"],
    "Brutal",
    "Le syndrome de pénétration (suffocation, toux quinteuse brutale, cyanose) signe l’inhalation d’un corps étranger ; il peut être suivi d’un intervalle libre trompeur.",
    SFP))
C(Carte("dra-orient", "359-08", "signes", "Orientation clinique de l’IRA", "match", 3,
    "Associe chaque tableau à sa cause d’IRA de l’adulte",
    ["Appariement tableaux et causes d’IRA"],
    ["Contexte et auscultation", "Terrain"],
    "Orientation",
    "BPCO avec expectoration purulente : exacerbation ; orthopnée et crépitants : OAP ; fièvre et foyer : pneumonie ; dyspnée brutale, poumon clair : EP.",
    SRLF, saisie=appariement(("BPCO, expectoration purulente, sibilants", "Exacerbation de BPCO"), ("Orthopnée et crépitants bilatéraux", "OAP"),
                             ("Fièvre et souffle tubaire", "Pneumonie"), ("Poumon clair et tachycardie", "Embolie pulmonaire"))))
C(Carte("dra-bilan", "359-09", "imagerie", "Bilan étiologique d’une IRA", "multi", 2,
    "Examens étiologiques de première intention d’une IRA de l’adulte ?",
    ["Gaz du sang, radiographie thoracique, ECG, BNP, NFS, CRP, troponine"],
    ["Selon l’hypothèse : D-dimères, angioscanner", "Échographie au lit"],
    "Première ligne",
    "Gaz du sang, radiographie thoracique, ECG, NFS, CRP, ionogramme, troponine, BNP ; angioscanner si EP suspectée ; échographie pleuropulmonaire et cardiaque au lit.",
    SRLF, saisie=multiple("+Gaz du sang artériel", "+Radiographie thoracique", "+ECG", "+BNP", "EFR en urgence", "IRM thoracique")))
C(Carte("dra-ce-imagerie", "359-10", "imagerie", "Imagerie d’un corps étranger bronchique", "imaging", 4,
    "Imagerie initiale devant une suspicion de corps étranger bronchique ?",
    ["Radiographie thoracique en inspiration et expiration", "Radiographie thoracique", "Radio de thorax inspi-expi"],
    ["Souvent normale", "Piégeage expiratoire", "Endoscopie si doute"],
    "Deux temps respiratoires",
    "Radiographie thoracique en inspiration et expiration (piégeage) ; normale, elle n’élimine pas le diagnostic : l’endoscopie bronchique reste indiquée si l’histoire est évocatrice.",
    SFP))
C(Carte("dra-neonat", "359-11", "imagerie", "Imagerie de la détresse néonatale", "imaging", 5,
    "Imagerie de première intention d’une détresse respiratoire du nouveau-né ?",
    ["Radiographie thoracique", "Radiographie de thorax de face", "Échographie pulmonaire"],
    ["Examen simple au lit du nouveau-né", "Position des sondes", "Hernie diaphragmatique"],
    "Nouveau-né",
    "Chez le nouveau-né : radiographie thoracique de face (MMH, retard de résorption, inhalation méconiale, pneumothorax, hernie diaphragmatique), complétée par l’échographie pulmonaire.",
    SFP))
C(Carte("dra-enfant-imag", "359-12", "imagerie", "Bronchiolite et imagerie", "truefalse", 4,
    "Imagerie de la détresse respiratoire de l’enfant : vrai ou faux ?",
    ["Pas de radiographie dans la bronchiolite typique ; oui si pneumonie ou corps étranger suspectés"],
    ["Indications ciblées", "Irradiation"],
    "Indications",
    "Pas de radiographie systématique dans la bronchiolite ou l’asthme typiques ; radiographie si fièvre élevée, signes en foyer, suspicion de corps étranger ou évolution atypique.",
    SFP, saisie=vrai_faux("F Une bronchiolite typique impose une radiographie | Une bronchiolite typique n’impose pas de radiographie", "V Une suspicion de pneumonie justifie une radiographie | Une suspicion de pneumonie ne justifie pas de radiographie",
                          "V L’échographie pleurale aide en cas d’épanchement | L’échographie pleurale est inutile en cas d’épanchement", "F Le scanner est l’examen de première intention | La radiographie est l’examen de première intention")))
C(Carte("dra-oap-radio", "359-13", "imagerie", "OAP radiographique", "diagnosis", 2,
    "Radiographie : opacités alvéolaires bilatérales péri-hilaires en ailes de papillon, cardiomégalie ?",
    ["Œdème aigu du poumon", "OAP", "OAP cardiogénique"],
    ["Redistribution vasculaire vers les sommets", "Lignes de Kerley B", "Épanchements pleuraux"],
    "Ailes de papillon",
    "L’OAP montre une cardiomégalie, une redistribution vasculaire, des lignes de Kerley, des opacités alvéolaires péri-hilaires bilatérales et des épanchements pleuraux.",
    SRLF))
C(Carte("dra-pneumo-radio", "359-14", "imagerie", "Pneumonie radiographique", "diagnosis", 2,
    "Radiographie : opacité alvéolaire systématisée avec bronchogramme aérique ?",
    ["Pneumonie", "Pneumopathie franche lobaire", "Pneumonie lobaire"],
    ["Bronchogramme aérique", "Limite scissurale", "Pneumocoque"],
    "Bronchogramme",
    "Une opacité alvéolaire systématisée avec bronchogramme aérique, limitée par une scissure, évoque une pneumonie (pneumocoque).",
    SRLF))
C(Carte("dra-causes-enfant", "359-15", "etiologies", "Causes de détresse de l’enfant", "match", 3,
    "Associe chaque tableau pédiatrique à sa cause",
    ["Appariement causes pédiatriques"],
    ["Âge et contexte", "Temps respiratoire"],
    "Enfant",
    "Nourrisson en hiver, sibilants : bronchiolite ; toux aboyante : laryngite ; fièvre, hypersialorrhée, position assise : épiglottite ; syndrome de pénétration : corps étranger.",
    SFP, saisie=appariement(("Nourrisson, hiver, sibilants et crépitants", "Bronchiolite"), ("Toux aboyante nocturne", "Laryngite sous-glottique"),
                            ("Fièvre, hypersialorrhée, assis penché", "Épiglottite"), ("Asthmatique connu, sibilants", "Asthme aigu grave"))))
C(Carte("dra-causes-adulte", "359-16", "etiologies", "Causes fréquentes d’IRA de l’adulte", "multi", 2,
    "Causes les plus fréquentes d’insuffisance respiratoire aiguë de l’adulte ?",
    ["Pneumonie, OAP, exacerbation de BPCO, asthme aigu grave, embolie pulmonaire"],
    ["Souvent intriquées chez l’âgé", "Cœur ou poumon"],
    "Adulte",
    "Pneumonie, OAP cardiogénique, exacerbation de BPCO, asthme aigu grave, embolie pulmonaire, pneumothorax ; causes souvent intriquées chez le sujet âgé.",
    SRLF, saisie=multiple("+Pneumonie", "+OAP cardiogénique", "+Exacerbation de BPCO", "+Embolie pulmonaire", "Ostéoporose", "Hypothyroïdie")))
C(Carte("dra-epiglottite", "359-17", "prises-en-charge", "Gestes dans l’épiglottite", "truefalse", 3,
    "Enfant suspect d’épiglottite : vrai ou faux ?",
    ["Ne pas allonger, ne pas examiner la gorge, oxygène, transfert médicalisé"],
    ["Position assise", "Intubation au bloc"],
    "Ne pas allonger",
    "Épiglottite : laisser l’enfant assis, ne pas abaisser la langue ni l’allonger, oxygène, transport médicalisé vers une équipe capable d’intuber ; C3G IV.",
    SFP, saisie=vrai_faux("F Il faut l’allonger pour l’examiner | Il ne faut pas l’allonger pour l’examiner", "F L’examen de la gorge à l’abaisse-langue est indispensable | L’examen de la gorge à l’abaisse-langue est proscrit", "V L’enfant reste en position assise | L’enfant est allongé à plat",
                          "V Une antibiothérapie par C3G IV est débutée | Une antibiothérapie orale par amoxicilline suffit")))
C(Carte("dra-heimlich", "359-18", "prises-en-charge", "Désobstruction des voies aériennes", "order", 2,
    "Ordonne les gestes devant un adulte conscient qui s’étouffe et ne peut plus tousser",
    ["Claques dans le dos, puis compressions abdominales, puis RCP si inconscient"],
    ["Toux inefficace", "Encourager la toux si partielle"],
    "Obstruction complète",
    "Obstruction complète : 5 claques dans le dos, puis 5 compressions abdominales (Heimlich), en alternance ; si perte de connaissance, RCP.",
    ERC, saisie=ordre("Cinq claques dans le dos", "Cinq compressions abdominales", "Alterner jusqu’à la désobstruction", "RCP si perte de connaissance"),
    precisions=[P("Manœuvre remplaçant Heimlich chez le nourrisson ?", ["Compressions thoraciques", "Manœuvre de Mofenson", "Compressions thoraciques de Mofenson"])]))
C(Carte("dra-o2", "359-19", "prises-en-charge", "Oxygénothérapie initiale", "match", 3,
    "Associe chaque situation à la cible de SpO2",
    ["Appariement cible de SpO2"],
    ["Titrer l’oxygène", "Hypercapnique : cible basse"],
    "Cible",
    "Cible SpO2 92-96 % chez la plupart des patients ; 88-92 % chez l’insuffisant respiratoire chronique hypercapnique ; FiO2 maximale en cas d’intoxication au CO.",
    SRLF, saisie=appariement(("Pneumonie sans antécédent", "92 à 96 %"), ("BPCO hypercapnique", "88 à 92 %"), ("Intoxication au CO", "Oxygène au débit maximal"))))
C(Carte("dra-moyens", "359-20", "prises-en-charge", "Supports ventilatoires", "match", 4,
    "Associe chaque support ventilatoire à son indication principale",
    ["Appariement supports ventilatoires"],
    ["Escalade", "VNI : hypercapnie"],
    "Supports",
    "Lunettes ou masque : hypoxémie modérée ; oxygénothérapie à haut débit nasal : IRA hypoxémique ; VNI : exacerbation de BPCO hypercapnique, OAP ; intubation : échec, coma, choc.",
    SRLF, saisie=appariement(("Exacerbation de BPCO avec pH 7,28", "VNI"), ("Pneumonie hypoxémique sans hypercapnie", "Oxygénothérapie à haut débit"),
                             ("Coma avec Glasgow à 6", "Intubation"), ("Hypoxémie modérée", "Lunettes nasales"))))
C(Carte("dra-orient-urg", "359-21", "prises-en-charge", "Orientation pour un geste spécialisé", "match", 4,
    "Associe chaque situation au geste spécialisé urgent",
    ["Appariement gestes spécialisés"],
    ["Endoscopie, drainage, intubation", "Équipe experte"],
    "Geste",
    "Corps étranger bronchique : bronchoscopie rigide ; pneumothorax compressif : drainage ; épiglottite : intubation au bloc par une équipe ORL-anesthésie ; hémoptysie grave : artériographie.",
    SRLF, saisie=appariement(("Corps étranger bronchique", "Bronchoscopie rigide"), ("Pneumothorax compressif", "Drainage thoracique"),
                             ("Hémoptysie massive", "Artériographie bronchique"), ("Épiglottite", "Intubation au bloc"))))

LOT.combos += [
    ("Reconnaître la détresse", ["dra-def", "dra-fr-age", "dra-gravite", "dra-gaz"]),
    ("Chercher la cause", ["dra-orient", "dra-bilan", "dra-oap-radio", "dra-pneumo-radio", "dra-causes-adulte"]),
    ("Enfant", ["dra-causes-enfant", "dra-epiglottite", "dra-ce-enfant", "dra-ce-imagerie", "dra-heimlich"]),
    ("Traiter", ["dra-o2", "dra-moyens", "dra-orient-urg"]),
]

# --- variantes 2026-12 ---
C(Carte("dra-v-epiglottite-signes", "359-07", "signes", "Épiglottite de l’enfant", "multi", 6,
    "Signes évocateurs d’épiglottite chez l’enfant ?",
    ["Fièvre, hypersialorrhée, position assise penchée"],
    ["Dysphagie", "Voix étouffée", "Toxique"],
    "Supraglottique",
    "L’épiglottite (rare depuis la vaccination anti-Haemophilus influenzae b) associe fièvre élevée d’apparition brutale, dysphagie avec hypersialorrhée (l’enfant bave), voix étouffée, bradypnée inspiratoire, position assise penchée en avant, altération de l’état général. Pas de toux aboyante, contrairement à la laryngite.",
    SFP, saisie=multiple("+Hypersialorrhée", "+Position assise penchée en avant", "+Fièvre élevée", "Toux aboyante", "Début progressif sur une semaine", "Voix rauque après un rhume")))
C(Carte("dra-v-epiglottite-gestes", "359-17", "prises-en-charge", "Premiers gestes : épiglottite", "truefalse", 5,
    "Enfant suspect d’épiglottite : vrai ou faux ?",
    ["Laisser assis, oxygène, transfert médicalisé"],
    ["Position", "SMUR", "Pharynx"],
    "Ne pas aggraver",
    "Devant une suspicion d’épiglottite : laisser l’enfant assis dans les bras de ses parents, ne pas l’allonger, ne pas examiner la gorge à l’abaisse-langue (risque d’arrêt respiratoire), oxygène, transfert médicalisé vers un centre capable d’intuber (bloc, ORL, anesthésiste), antibiothérapie (céphalosporine de 3e génération).",
    SFP, saisie=vrai_faux("V L’enfant reste assis pendant le transport | L’enfant est allongé pour le transport",
                          "V Une céphalosporine de 3e génération est débutée | Les antibiotiques sont inutiles",
                          "F On examine la gorge à l’abaisse-langue | On évite l’examen de la gorge à l’abaisse-langue")))
C(Carte("dra-v-ce-adulte", "359-18", "prises-en-charge", "Inhalation de corps étranger de l’adulte", "truefalse", 5,
    "Adulte qui s’étouffe avec un corps étranger : vrai ou faux ?",
    ["Toux efficace : encourager à tousser"],
    ["Obstruction partielle", "Heimlich", "Dos"],
    "Selon la toux",
    "Obstruction partielle (le patient tousse, parle) : l’encourager à tousser, ne pas taper dans le dos. Obstruction complète chez un conscient : 5 claques dans le dos, puis 5 compressions abdominales, en alternance. Perte de conscience : appeler les secours, débuter la RCP (les compressions thoraciques peuvent désobstruer).",
    ERC, saisie=vrai_faux("V Si la personne perd connaissance, on débute la RCP | Si la personne perd connaissance, on poursuit le Heimlich debout",
                          "V Claques et compressions abdominales alternent par cinq | Les compressions abdominales passent avant les claques",
                          "F Une toux efficace justifie des claques dans le dos | Une toux efficace justifie d’encourager à tousser")))
C(Carte("dra-v-orient-geste", "359-21", "prises-en-charge", "Geste spécialisé urgent", "single", 6,
    "Détresse respiratoire, tympanisme et abolition du murmure unilatéral, hypotension. Geste urgent ?",
    ["Exsufflation"],
    ["Pneumothorax compressif", "Aiguille", "Plèvre"],
    "Décompression",
    "Un pneumothorax compressif (détresse respiratoire, hypotension, turgescence jugulaire, abolition unilatérale du murmure vésiculaire et tympanisme) impose une exsufflation à l’aiguille sans attendre la radiographie, puis un drainage thoracique.",
    SRLF, saisie=unique("+Exsufflation", "Fibroscopie bronchique", "Trachéotomie", "Ponction péricardique")))
C(Carte("dra-v-o2-vf", "359-19", "prises-en-charge", "Oxygénation initiale", "truefalse", 6,
    "Oxygénation initiale d’une détresse respiratoire : vrai ou faux ?",
    ["SpO₂ cible 92-96 %, 88-92 % si BPCO"],
    ["Hypercapnie", "Masque", "Débit"],
    "Cible",
    "Oxygénation initiale : objectif de SpO₂ 92-96 % en général, 88-92 % chez le patient à risque d’hypercapnie (BPCO, obésité morbide, maladie neuromusculaire). Lunettes jusqu’à 4-5 L/min, masque simple, masque à haute concentration (réservoir) jusqu’à 15 L/min, oxygénothérapie à haut débit nasal. Un patient hypoxémique reçoit de l’oxygène, titré si besoin.",
    SRLF, saisie=vrai_faux("V Le masque à réservoir délivre jusqu’à 15 L/min | Le masque à réservoir délivre au plus 2 L/min",
                           "V La cible est plus basse chez le BPCO hypercapnique | La cible est plus haute chez le BPCO hypercapnique",
                           "F Un BPCO hypoxémique doit être privé d’oxygène | Un BPCO hypoxémique reçoit de l’oxygène titré")))
C(Carte("dra-v-orient-anamnese", "359-08", "signes", "Orientation anamnestique d’une IRA", "match", 5,
    "Associe chaque élément d’anamnèse à l’hypothèse qu’il suggère.",
    ["Alitement : EP ; orthopnée : OAP ; fièvre, toux : pneumonie"],
    ["Contexte", "Interrogatoire", "Terrain"],
    "Indices",
    "Orientation : alitement, chirurgie récente, voyage, cancer → embolie pulmonaire ; orthopnée, antécédent cardiaque, crépitants bilatéraux → OAP ; fièvre, toux productive, crépitants localisés → pneumonie ; tabagisme, expectoration chronique → exacerbation de BPCO ; sibilants, antécédent d’asthme → asthme aigu grave.",
    SRLF, saisie=appariement(("Chirurgie récente et alitement", "Embolie pulmonaire"), ("Orthopnée chez un cardiaque", "OAP"), ("Fièvre et crépitants localisés", "Pneumonie"), ("Tabagisme et expectoration chronique", "Exacerbation de BPCO"))))
C(Carte("dra-v-bilan-ordre", "359-09", "biologie", "Stratégie étiologique d’une IRA", "truefalse", 6,
    "Bilan étiologique d’une IRA de l’adulte : vrai ou faux ?",
    ["Gaz du sang, radio, ECG en premier"],
    ["Échographie", "Angioscanner", "BNP"],
    "Première ligne",
    "Bilan initial : gaz du sang, radiographie thoracique, ECG, biologie (NFS, CRP, BNP ou NT-proBNP, troponine), échographie pleuropulmonaire et cardiaque au lit. Ensuite selon l’hypothèse : angioscanner thoracique si EP probable (D-dimères si probabilité faible ou intermédiaire), prélèvements microbiologiques si pneumonie.",
    SRLF, saisie=vrai_faux("V Les D-dimères servent si la probabilité d’EP est faible | Les D-dimères servent si la probabilité d’EP est forte",
                           "V L’échographie au lit aide à distinguer OAP et pneumonie | L’échographie au lit n’apporte rien dans l’IRA",
                           "F L’angioscanner précède la radiographie thoracique | La radiographie thoracique précède l’angioscanner")))
C(Carte("dra-v-causes-enfant", "359-15", "etiologies", "Détresse respiratoire du nourrisson", "single", 5,
    "Nourrisson en hiver, rhinite puis sibilants et crépitants : cause ?",
    ["Bronchiolite"],
    ["VRS", "Épidémie", "Âge"],
    "Virus d’hiver",
    "Chez le nourrisson de moins de 12 mois, une détresse respiratoire en période épidémique après une rhinopharyngite, avec sibilants et/ou crépitants, évoque une bronchiolite (VRS surtout). Autres causes de l’enfant : laryngite, corps étranger, asthme, pneumonie, épiglottite.",
    SFP, saisie=unique("+Bronchiolite", "Épiglottite", "Asthme", "Corps étranger")))
C(Carte("dra-v-causes-adulte", "359-16", "etiologies", "Causes fréquentes d’IRA de l’adulte", "truefalse", 5,
    "Insuffisance respiratoire aiguë de l’adulte : vrai ou faux ?",
    ["Pneumonie, OAP, BPCO, EP : causes fréquentes"],
    ["Cœur", "Infection", "Poumon"],
    "Les plus fréquentes",
    "Causes fréquentes d’IRA de l’adulte : pneumonie, OAP cardiogénique, exacerbation de BPCO, asthme aigu grave, embolie pulmonaire, pneumothorax. Plusieurs causes s’associent souvent (exacerbation de BPCO déclenchée par une pneumonie, OAP sur fibrillation atriale).",
    SRLF, saisie=vrai_faux("V Plusieurs causes s’associent souvent | Une cause unique est en général en jeu",
                           "V Un pneumothorax en fait partie | Un pneumothorax est sans rapport",
                           "F L’OAP est une cause rare d’IRA | L’OAP est une cause fréquente d’IRA")))
C(Carte("dra-v-def-vf", "359-01", "seuils", "Détresse et insuffisance respiratoire", "truefalse", 6,
    "Détresse et insuffisance respiratoire aiguë : vrai ou faux ?",
    ["IRA = gazométrique ; détresse = clinique"],
    ["Hypoxémie", "Signes", "PaO₂"],
    "Deux définitions",
    "L’insuffisance respiratoire aiguë se définit sur les gaz du sang : PaO₂ < 60 mmHg en air ambiant, avec ou sans hypercapnie (PaCO₂ > 45 mmHg). La détresse respiratoire aiguë est clinique : signes de lutte (tirage, polypnée), signes de gravité (cyanose, troubles de conscience, défaillance circulatoire).",
    SRLF, saisie=vrai_faux("V La détresse respiratoire se reconnaît cliniquement | La détresse respiratoire se reconnaît sur les gaz du sang",
                           "V Une hypercapnie se définit par PaCO₂ > 45 mmHg | Une hypercapnie se définit par PaCO₂ < 35 mmHg",
                           "F Une PaO₂ à 80 mmHg définit l’IRA | Une PaO₂ < 60 mmHg définit l’IRA")))
C(Carte("dra-v-age-signes", "359-02", "signes", "Signes de lutte selon l’âge", "multi", 5,
    "Signes de lutte respiratoire chez le nourrisson ?",
    ["Tirage, battement des ailes du nez, geignement"],
    ["Pédiatrie", "Muscles accessoires", "Expiration"],
    "Score de Silverman",
    "Les signes de lutte du nourrisson sont le tirage (sus-sternal, intercostal, sous-costal), le balancement thoraco-abdominal, le battement des ailes du nez, le geignement expiratoire et l’entonnoir xiphoïdien (score de Silverman). Chez lui, l’épuisement se traduit par des apnées ou une bradypnée.",
    SFP, saisie=multiple("+Battement des ailes du nez", "+Geignement expiratoire", "+Balancement thoraco-abdominal", "Hippocratisme digital", "Hépatomégalie isolée", "Myosis")))
C(Carte("dra-v-oap-radio-vf", "359-13", "imagerie", "OAP sur la radiographie", "truefalse", 5,
    "Radiographie d’un OAP cardiogénique : vrai ou faux ?",
    ["Opacités bilatérales péri-hilaires, cardiomégalie"],
    ["Ailes de papillon", "Kerley", "Plèvre"],
    "Bilatéral",
    "Radiographie d’OAP cardiogénique : redistribution vasculaire vers les sommets, lignes de Kerley B, opacités alvéolaires bilatérales péri-hilaires en ailes de papillon, épanchements pleuraux bilatéraux, cardiomégalie (souvent). Un OAP lésionnel (SDRA) donne des opacités bilatérales sans cardiomégalie ni redistribution.",
    SRLF, saisie=vrai_faux("V Des lignes de Kerley B peuvent se voir | Des lignes de Kerley B écartent l’OAP",
                           "V Des épanchements pleuraux bilatéraux sont possibles | Des épanchements pleuraux écartent l’OAP",
                           "F Une opacité unilatérale systématisée est typique | Des opacités bilatérales péri-hilaires sont typiques")))
C(Carte("dra-v-pneumo-radio-vf", "359-14", "imagerie", "Pneumonie sur la radiographie", "truefalse", 5,
    "Radiographie d’une pneumonie franche lobaire : vrai ou faux ?",
    ["Opacité systématisée avec bronchogramme aérique"],
    ["Lobe", "Air dans les bronches", "Limites"],
    "Alvéolaire",
    "Pneumonie franche lobaire aiguë : opacité alvéolaire dense, homogène, systématisée (lobaire ou segmentaire), à limites nettes, avec bronchogramme aérique, sans rétraction. Les images peuvent retarder sur la clinique ; le scanner est utile en cas de doute ou de complication.",
    SRLF, saisie=vrai_faux("V Les images peuvent être en retard sur la clinique | Les images précèdent la clinique",
                           "V L’opacité a des limites nettes | L’opacité a des limites floues et diffuses",
                           "F Une rétraction du lobe est habituelle | L’absence de rétraction est habituelle")))
C(Carte("dra-w-ce-signes", "359-07", "signes", "Inhalation de corps étranger", "multi", 5,
    "Enfant : signes d’un syndrome de pénétration ?",
    ["Suffocation brutale, toux quinteuse, cyanose"],
    ["Début brutal", "Jeu", "Petit objet"],
    "Témoin présent",
    "Le syndrome de pénétration associe un accès brutal de suffocation, une toux quinteuse, parfois un tirage et une cyanose, chez un enfant (souvent 1 à 3 ans) qui jouait ou mangeait. Il peut être suivi d’une phase asymptomatique trompeuse.",
    SFP, saisie=multiple("+Suffocation brutale", "+Toux quinteuse", "+Cyanose transitoire", "Fièvre élevée depuis 3 jours", "Rhinorrhée progressive")))
C(Carte("dra-w-ce-asympto", "359-07", "signes", "Corps étranger inhalé", "truefalse", 6,
    "Inhalation de corps étranger : vrai ou faux ?",
    ["Le syndrome de pénétration impose une endoscopie"],
    ["Bronchoscopie", "Intervalle libre", "Radiographie"],
    "Même si l’enfant va bien",
    "Après un syndrome de pénétration, l’enfant peut redevenir asymptomatique. La radiographie peut être normale (corps étranger radiotransparent). Tout syndrome de pénétration avéré impose une bronchoscopie.",
    SFP, saisie=vrai_faux("V Une radiographie normale n’élimine pas le diagnostic | Une radiographie normale élimine le diagnostic",
                          "V Une phase asymptomatique peut suivre | Les symptômes persistent chez chaque enfant",
                          "V Un emphysème obstructif unilatéral est évocateur | Un emphysème obstructif bilatéral est évocateur")))
C(Carte("dra-w-epi-gestes", "359-17", "prises-en-charge", "Épiglottite de l’enfant", "single", 5,
    "Enfant suspect d’épiglottite : position pour le transport ?",
    ["Assis"],
    ["Couché interdit", "Transport médicalisé", "Oxygène"],
    "Laisser l’enfant choisir",
    "Devant une suspicion d’épiglottite : laisser l’enfant assis (position qu’il adopte), ne pas l’allonger, ne pas examiner la gorge à l’abaisse-langue, oxygène, transport médicalisé vers un bloc pour intubation par un expert.",
    SFP, saisie=unique("+Assis", "Décubitus dorsal strict", "Position latérale de sécurité", "Trendelenburg avec jambes surélevées")))
C(Carte("dra-w-laryngite", "359-17", "prises-en-charge", "Laryngite aiguë de l’enfant", "single", 5,
    "Laryngite sous-glottique avec tirage : traitement de première intention ?",
    ["Corticoïde oral"],
    ["Dexaméthasone", "Bétaméthasone", "Dose unique"],
    "Anti-œdème",
    "La laryngite aiguë sous-glottique se traite par une corticothérapie orale en dose unique (dexaméthasone ou bétaméthasone). Adrénaline en aérosol si détresse importante. Pas d’antibiotique.",
    SFP, saisie=unique("+Corticoïde oral", "Amoxicilline pendant 7 jours", "Salbutamol en aérosol", "Intubation dans le cabinet du médecin")))
C(Carte("dra-w-heimlich-vf", "359-18", "prises-en-charge", "Obstruction des voies aériennes de l’adulte", "truefalse", 5,
    "Adulte qui s’étouffe avec un aliment : vrai ou faux ?",
    ["Toux inefficace : claques puis compressions"],
    ["Dos", "Abdomen", "Cinq"],
    "Désobstruction",
    "Obstruction partielle (toux efficace) : encourager à tousser. Obstruction totale (toux inefficace) : 5 claques dans le dos puis 5 compressions abdominales (Heimlich), en alternance. Inconscience : RCP.",
    ERC, saisie=vrai_faux("V Une toux efficace fait encourager à tousser | Une toux efficace fait débuter les compressions",
                          "V Les claques dans le dos précèdent les compressions | Les compressions précèdent les claques dans le dos",
                          "V L’inconscience fait débuter la RCP | L’inconscience fait poursuivre les claques")))
C(Carte("dra-w-heimlich-incons", "359-18", "prises-en-charge", "Obstruction des voies aériennes de l’adulte", "single", 5,
    "Adulte étouffé qui perd connaissance : geste suivant ?",
    ["Massage cardiaque"],
    ["Appel", "Thorax", "Réanimation"],
    "Après l’alerte",
    "Si la victime d’une obstruction des voies aériennes perd connaissance : l’allonger, alerter, débuter la réanimation cardiopulmonaire (compressions thoraciques) ; regarder dans la bouche avant les insufflations.",
    ERC, saisie=unique("+Massage cardiaque", "Poursuivre les claques dans le dos", "Position latérale de sécurité", "Balayage aveugle de la bouche au doigt")))
C(Carte("dra-w-orient-ce", "359-21", "prises-en-charge", "Orientation pour un geste spécialisé", "match", 6,
    "Associe chaque situation au geste spécialisé urgent.",
    ["Corps étranger : bronchoscopie ; pneumothorax : drainage"],
    ["Endoscopie", "Plèvre", "Bloc"],
    "Le bon spécialiste",
    "Gestes spécialisés urgents : bronchoscopie rigide pour un corps étranger bronchique, drainage pleural pour un pneumothorax mal toléré, intubation au bloc par un ORL ou anesthésiste pour une épiglottite, embolisation pour une hémoptysie grave.",
    SRLF, saisie=appariement(("Corps étranger bronchique", "Bronchoscopie rigide"), ("Pneumothorax mal toléré", "Drainage pleural"), ("Hémoptysie massive", "Embolisation artérielle bronchique"))))
C(Carte("dra-w-orient-hemopt", "359-21", "prises-en-charge", "Hémoptysie grave", "single", 6,
    "Hémoptysie de grande abondance : examen à visée thérapeutique en urgence ?",
    ["Artériographie bronchique"],
    ["Embolisation", "Saignement", "Scanner injecté"],
    "Radiologie interventionnelle",
    "Une hémoptysie grave impose une orientation en réanimation, un angioscanner thoracique puis, le plus souvent, une artériographie bronchique avec embolisation.",
    SRLF, saisie=unique("+Artériographie bronchique", "Échographie cardiaque transthoracique", "Spirométrie avec test de réversibilité", "Fibroscopie œsogastroduodénale")))
C(Carte("dra-w-o2-cible", "359-19", "seuils", "Oxygénation initiale", "match", 6,
    "Associe chaque terrain à la cible de SpO₂.",
    ["Cas général : 92-96 % ; BPCO hypercapnique : 88-92 %"],
    ["Saturation", "Hypercapnie", "Titration"],
    "Cible adaptée",
    "Oxygénothérapie titrée : SpO₂ cible 92-96 % dans le cas général, 88-92 % chez le patient à risque d’hypercapnie (BPCO, obésité hypoventilation, maladie neuromusculaire). L’hyperoxie est délétère.",
    SRLF, saisie=appariement(("Pneumonie sans antécédent", "92 à 96 %"), ("BPCO hypercapnique", "88 à 92 %"), ("Intoxication au CO", "Oxygène à fort débit"))))
C(Carte("dra-w-orient-orthopnee", "359-08", "signes", "Orientation clinique d’une IRA", "single", 5,
    "Dyspnée aiguë, orthopnée, crépitants bilatéraux, turgescence jugulaire : hypothèse ?",
    ["Œdème pulmonaire cardiogénique"],
    ["Couché", "Bases", "Jugulaires"],
    "Origine cardiaque",
    "Orthopnée, crépitants bilatéraux, turgescence jugulaire, reflux hépatojugulaire et œdèmes des membres inférieurs orientent vers un œdème pulmonaire cardiogénique.",
    SRLF, saisie=unique("+Œdème pulmonaire cardiogénique", "Exacerbation d’asthme", "Embolie pulmonaire massive à haut risque", "Pneumothorax spontané")))
C(Carte("dra-w-bilan-vf", "359-09", "biologie", "Bilan d’une insuffisance respiratoire aiguë", "truefalse", 5,
    "Bilan d’une insuffisance respiratoire aiguë de l’adulte : vrai ou faux ?",
    ["Gaz du sang, radiographie, ECG d’emblée"],
    ["Artériel", "Thorax", "Électrocardiogramme"],
    "Première intention",
    "Bilan initial : gaz du sang artériel, radiographie thoracique, ECG, NFS, ionogramme, CRP, BNP ou NT-proBNP et troponine selon le contexte. Angioscanner si suspicion d’embolie pulmonaire.",
    SRLF, saisie=vrai_faux("V Le BNP aide à orienter vers une cause cardiaque | Le BNP oriente vers une pneumonie",
                           "V L’ECG fait partie du bilan initial | L’ECG est réservé aux douleurs thoraciques",
                           "V L’angioscanner se discute si une embolie est suspectée | L’angioscanner remplace la radiographie initiale")))
C(Carte("dra-w-causes-enfant", "359-15", "etiologies", "Détresse respiratoire de l’enfant", "single", 5,
    "Jeune enfant, toux rauque aboyante nocturne, voix rauque, sans fièvre élevée : cause ?",
    ["Laryngite sous-glottique"],
    ["Aboiement", "Nuit", "Virus"],
    "Dyspnée inspiratoire",
    "La laryngite aiguë sous-glottique (virale) associe toux rauque aboyante, voix rauque et dyspnée inspiratoire, souvent la nuit, chez l’enfant de 1 à 3 ans. L’épiglottite donne une fièvre élevée et une hypersialorrhée.",
    SFP, saisie=unique("+Laryngite sous-glottique", "Épiglottite bactérienne", "Bronchiolite virale du nourrisson", "Inhalation de corps étranger bronchique")))
C(Carte("dra-w-causes-adulte", "359-16", "etiologies", "Causes d’insuffisance respiratoire aiguë", "single", 5,
    "BPCO connue, majoration de dyspnée et d’expectoration purulente : cause de l’IRA ?",
    ["Exacerbation de BPCO"],
    ["Crachats", "Tabac", "Bronches"],
    "Maladie connue",
    "Une majoration de dyspnée, du volume et de la purulence de l’expectoration chez un patient atteint de BPCO définit une exacerbation. Rechercher un facteur déclenchant et des signes de gravité.",
    SRLF, saisie=unique("+Exacerbation de BPCO", "Pneumothorax spontané", "Œdème pulmonaire cardiogénique", "Embolie pulmonaire sans signe de choc")))
C(Carte("dra-w-gravite-neuro", "359-06", "signes", "Gravité d’une détresse respiratoire", "single", 5,
    "Détresse respiratoire : signe de gravité imposant d’envisager l’intubation ?",
    ["Troubles de la conscience"],
    ["Glasgow", "Épuisement", "Somnolence"],
    "Neurologique",
    "Signes de gravité : troubles de conscience, respiration paradoxale, signes de lutte puis d’épuisement, bradypnée, signes de choc, hypercapnie avec acidose. Les troubles de conscience font discuter l’intubation.",
    SRLF, saisie=unique("+Troubles de la conscience", "Fréquence respiratoire à 22", "SpO₂ à 95 % sous 2 L/min", "Toux productive")))
C(Carte("dra-w-gravite-ph", "359-06", "biologie", "Gaz du sang et gravité", "truefalse", 6,
    "Gaz du sang d’une détresse respiratoire : vrai ou faux ?",
    ["Acidose hypercapnique = gravité"],
    ["pH", "PaCO₂", "Lactates"],
    "Épuisement",
    "Signes gazométriques de gravité : acidose respiratoire (pH < 7,35 avec hypercapnie), hypoxémie profonde malgré l’oxygène, hyperlactatémie. Une normocapnie chez un asthmatique en crise est un signe d’épuisement.",
    SRLF, saisie=vrai_faux("V Une normocapnie dans un asthme grave inquiète | Une normocapnie dans un asthme grave rassure",
                           "V L’hyperlactatémie est un signe de gravité | L’hyperlactatémie est sans valeur pronostique",
                           "V Un pH inférieur à 7,35 avec hypercapnie est grave | Un pH inférieur à 7,35 avec hypercapnie est banal")))
C(Carte("dra-w-moyens", "359-20", "prises-en-charge", "Supports ventilatoires", "single", 6,
    "Exacerbation de BPCO avec pH à 7,30 et PaCO₂ élevée : support de choix ?",
    ["Ventilation non invasive"],
    ["Masque", "Hypercapnie", "Acidose"],
    "Sans intubation",
    "La VNI est le support de première intention de l’exacerbation de BPCO avec acidose respiratoire (pH < 7,35). L’oxygénothérapie à haut débit est privilégiée dans l’IRA hypoxémique ; l’intubation en cas d’échec ou de contre-indication.",
    SRLF, saisie=unique("+Ventilation non invasive", "Oxygène au masque à haute concentration", "Intubation sans essai préalable", "Lunettes à 1 L/min et surveillance")))

# --- couverture 2026-12 (vague 3) ---
C(Carte("dra-z-pnx", "359-21", "prises-en-charge", "Pneumothorax compressif", "truefalse", 5,
    "Pneumothorax compressif suspecté : vrai ou faux ?",
    ["Exsufflation sans attendre la radio"],
    ["Tension", "Aiguille", "Collapsus"],
    "Geste immédiat",
    "Le pneumothorax compressif (détresse respiratoire, abolition unilatérale du murmure, tympanisme, turgescence jugulaire, hypotension) impose une exsufflation à l’aiguille sans attendre la radiographie, puis un drainage.",
    ERC, saisie=vrai_faux("V L’exsufflation se fait sans attendre la radiographie | La radiographie est exigée avant l’exsufflation",
                          "V Turgescence jugulaire et hypotension orientent vers la compression | Une hypertension artérielle signe la compression",
                          "V Le murmure vésiculaire est aboli du côté atteint | Le murmure vésiculaire est renforcé du côté atteint")))
C(Carte("dra-z-hemopt", "359-21", "prises-en-charge", "Hémoptysie grave", "single", 5,
    "Hémoptysie grave avec détresse respiratoire : orientation ?",
    ["Réanimation"],
    ["Abondance", "Gravité", "Embolisation"],
    "Orientation",
    "Une hémoptysie grave (abondance, retentissement respiratoire ou hémodynamique) impose une orientation en réanimation dans un centre disposant d’endoscopie et de radiologie interventionnelle (artériographie bronchique).",
    SRLF, saisie=unique("+Réanimation", "Service de pneumologie conventionnelle", "Retour à domicile sous acide tranexamique", "Consultation de pneumologie dans une semaine")))
C(Carte("dra-z-ce", "359-21", "prises-en-charge", "Corps étranger inhalé", "single", 5,
    "Enfant, toux brutale pendant un repas puis détresse respiratoire : geste spécialisé ?",
    ["Bronchoscopie rigide"],
    ["Pénétration", "Inhalation", "Extraction"],
    "Syndrome de pénétration",
    "Un syndrome de pénétration suivi de détresse respiratoire fait suspecter un corps étranger inhalé : extraction par bronchoscopie rigide en urgence (manœuvres de désobstruction si asphyxie).",
    SFP, saisie=unique("+Bronchoscopie rigide", "Drainage pleural en urgence", "Exsufflation à l’aiguille", "Ventilation non invasive prolongée")))

# --- couverture 2026-12 (vague 6) ---
C(Carte("dra-q-ca1", "359-16", "etiologies", "OAP sur FA", "single", 5,
    "Insuffisance respiratoire aiguë par OAP : facteur déclenchant fréquent ?",
    ["Fibrillation atriale rapide"],
    ["Rythme", "Déclencheur", "Décompensation"],
    "Facteur",
    "Causes fréquentes d’IRA de l’adulte : pneumonie, OAP (souvent déclenché par une fibrillation atriale rapide, un écart de régime, une ischémie), exacerbation de BPCO, asthme aigu grave, embolie pulmonaire, pneumothorax ; causes souvent intriquées chez le sujet âgé ; rechercher un facteur déclenchant.",
    SRLF, saisie=unique("+Fibrillation atriale rapide", "Hypokaliémie modérée", "Hypothyroïdie fruste", "Anémie ferriprive minime bien tolérée")))
C(Carte("dra-q-ca2", "359-16", "etiologies", "Pneumothorax", "single", 4,
    "Dyspnée brutale, douleur latérothoracique, abolition du murmure, tympanisme : cause ?",
    ["Pneumothorax"],
    ["Plèvre", "Air", "Tympanisme"],
    "Cause",
    "Abolition du murmure vésiculaire et tympanisme unilatéraux avec dyspnée et douleur brutales évoquent un pneumothorax.",
    SRLF, saisie=unique("+Pneumothorax", "Pleurésie", "Atélectasie", "OAP cardiogénique")))

# --- couverture 2026-12 (vague 7) ---
C(Carte("dra-j-enf1", "359-15", "etiologies", "Corps étranger", "single", 4,
    "Jeune enfant, toux brutale pendant un repas puis sifflement unilatéral : cause ?",
    ["Corps étranger inhalé"],
    ["Syndrome de pénétration", "Cacahuète", "Bronche"],
    "Cause",
    "Causes de détresse respiratoire de l’enfant : bronchiolite (nourrisson de moins de 12 mois en période épidémique après une rhinopharyngite), asthme, pneumonie, laryngite sous-glottique, épiglottite, corps étranger (syndrome de pénétration), causes cardiaques, métaboliques (acidocétose).",
    SFP, saisie=unique("+Corps étranger inhalé", "Bronchiolite", "Asthme du nourrisson", "Pneumonie franche lobaire aiguë à pneumocoque")))
C(Carte("dra-j-enf2", "359-15", "etiologies", "Polypnée métabolique", "single", 6,
    "Enfant polypnéique, poumons libres, polyurie et amaigrissement : cause ?",
    ["Acidocétose diabétique"],
    ["Kussmaul", "Glycémie", "Acidose"],
    "Cause",
    "Une polypnée sans anomalie auscultatoire doit faire évoquer une cause métabolique (acidocétose : respiration de Kussmaul) ou cardiaque.",
    SFP, saisie=unique("+Acidocétose diabétique", "Bronchiolite", "Asthme", "Laryngite sous-glottique aiguë")))

# --- couverture 2026-12 (vague 9) ---
C(Carte("dra-g-ce1", "359-07", "signes", "Corps étranger : intervalle libre", "truefalse", 5,
    "Inhalation de corps étranger chez l’enfant : vrai ou faux ?",
    ["Intervalle libre trompeur possible"],
    ["Syndrome de pénétration", "Endoscopie"],
    "Détresse",
    "Syndrome de pénétration : suffocation brutale, toux quinteuse, cyanose chez un enfant qui jouait ou mangeait ; il peut être suivi d’un intervalle libre trompeur ; il impose une endoscopie bronchique même si l’enfant va bien. Épiglottite : rare depuis la vaccination anti-Haemophilus b.",
    SFP, saisie=vrai_faux("V Un enfant asymptomatique après pénétration reste à explorer | Un enfant asymptomatique après pénétration ne s’explore pas",
                          "V L’épiglottite est devenue rare grâce au vaccin Hib | L’épiglottite est devenue plus fréquente grâce au vaccin Hib",
                          "F Une radiographie normale élimine le corps étranger | Une radiographie normale n’élimine pas le corps étranger")))
C(Carte("dra-g-age1", "359-02", "signes", "Nourrisson : épuisement", "single", 5,
    "Nourrisson en détresse respiratoire : signe d’épuisement ?",
    ["Apnées"],
    ["Bradypnée", "Gravité"],
    "Âge",
    "Signes de lutte chez le nourrisson : tirage, battement des ailes du nez, geignement expiratoire, entonnoir xiphoïdien, balancement thoraco-abdominal. L’épuisement se traduit par des apnées, une bradypnée, des troubles de conscience.",
    SFP, saisie=unique("+Apnées", "Tirage sus-sternal", "Battement des ailes du nez", "Geignement expiratoire")))

# --- couverture 2026-12 (vague 11) ---
C(Carte("dra-e-rcp1", "359-18", "prises-en-charge", "Étouffement : inconscience", "single", 4,
    "Victime d’obstruction des voies aériennes qui perd connaissance : action ?",
    ["Débuter la RCP"],
    ["Compressions", "Alerte", "Bouche"],
    "Action",
    "Obstruction complète chez un conscient : 5 claques dans le dos puis 5 compressions abdominales ; si la victime perd connaissance : alerter et débuter la réanimation cardiopulmonaire (compressions thoraciques).",
    ERC, saisie=unique("+Débuter la RCP", "Continuer les claques", "Position latérale de sécurité", "Attendre les secours")))

# --- couverture 2026-12 (vague 13) ---
C(Carte("dra-b-vni1", "359-20", "prises-en-charge", "VNI dans la BPCO", "single", 4,
    "Exacerbation de BPCO avec acidose respiratoire : support de première intention ?",
    ["VNI"],
    ["Hypercapnie", "Ventilation"],
    "Support",
    "La VNI est le support de première intention de l’exacerbation de BPCO avec acidose respiratoire (pH < 7,35), en l’absence de contre-indication (troubles de conscience, vomissements, instabilité, épuisement). Oxygénothérapie à haut débit nasal dans l’IRA hypoxémique ; intubation si échec ou contre-indication.",
    SRLF, saisie=unique("+VNI", "Oxygène à haut débit au masque", "Intubation d’emblée", "Lunettes à 6 L/min")))
C(Carte("dra-b-vni2", "359-20", "prises-en-charge", "Contre-indications de la VNI", "multiple", 4,
    "Contre-indications de la VNI ?",
    ["Troubles de conscience", "Vomissements", "Instabilité hémodynamique"],
    ["Intubation", "Protection"],
    "Contre-indications",
    "Contre-indications : troubles de conscience, vomissements ou encombrement important, instabilité hémodynamique, épuisement, pneumothorax non drainé.",
    SRLF, saisie=multiple("+Troubles de conscience", "+Vomissements", "+Instabilité hémodynamique", "Hypercapnie", "Âge > 75 ans")))
C(Carte("dra-b-vni3", "359-20", "prises-en-charge", "IRA hypoxémique", "single", 5,
    "IRA hypoxémique sans hypercapnie : support non invasif ?",
    ["Oxygène à haut débit nasal"],
    ["Pneumonie", "Humidifié"],
    "Support",
    "Dans l’IRA hypoxémique (pneumonie), l’oxygénothérapie nasale à haut débit humidifiée est le support non invasif de choix.",
    SRLF, saisie=unique("+Oxygène à haut débit nasal", "VNI en première intention", "Lunettes à 2 L/min", "CPAP à domicile")))

# --- couverture 2026-12 (vague 14) ---
C(Carte("dra-n-def1", "359-01", "signes", "Détresse respiratoire aiguë", "multiple", 5,
    "Détresse respiratoire aiguë : signes de gravité ?",
    ["Troubles de conscience", "Défaillance circulatoire", "Signes de lutte", "Cyanose"],
    ["Hypoxémie", "Épuisement"],
    "Gravité",
    "Insuffisance respiratoire aiguë : PaO2 < 60 mmHg (± hypercapnie) ; détresse : polypnée, signes de lutte, cyanose, signes d’épuisement, troubles de conscience, défaillance circulatoire.",
    SRLF, saisie=multiple("+Troubles de conscience", "+Défaillance circulatoire", "+Signes de lutte", "+Cyanose", "Toux sèche isolée", "Hoquet")))
C(Carte("dra-n-oap1", "359-13", "imagerie", "OAP à la radiographie", "multiple", 5,
    "OAP cardiogénique : signes radiographiques ?",
    ["Redistribution vers les sommets", "Opacités périhilaires", "Lignes de Kerley", "Cardiomégalie"],
    ["Ailes de papillon", "Pleural"],
    "Signes",
    "OAP cardiogénique : redistribution vasculaire vers les sommets, lignes de Kerley B, opacités alvéolaires périhilaires en ailes de papillon, épanchements pleuraux, cardiomégalie. Un OAP lésionnel (SDRA) donne des opacités plus périphériques, sans cardiomégalie ni redistribution.",
    SRLF, saisie=multiple("+Redistribution vers les sommets", "+Opacités périhilaires", "+Lignes de Kerley", "+Cardiomégalie", "Hyperclarté unilatérale", "Pneumopéritoine")))
C(Carte("dra-n-pnp1", "359-14", "imagerie", "Pneumonie à la radiographie", "single", 5,
    "Pneumonie franche lobaire : aspect radiographique ?",
    ["Opacité alvéolaire systématisée"],
    ["Bronchogramme", "Lobe"],
    "Aspect",
    "Pneumonie : opacité alvéolaire dense, homogène, systématisée (lobaire ou segmentaire), avec bronchogramme aérien ; le scanner est utile en cas de doute ou de complication.",
    SRLF, saisie=unique("+Opacité alvéolaire systématisée", "Syndrome interstitiel bilatéral", "Hyperclarté avec ligne pleurale", "Nodule excavé unique")))
C(Carte("dra-n-ce1", "359-10", "imagerie", "Corps étranger bronchique", "single", 5,
    "Enfant, histoire évocatrice, radiographie normale : conduite ?",
    ["Endoscopie bronchique"],
    ["Piégeage", "Inhalation"],
    "Conduite",
    "La radiographie (inspiration-expiration : piégeage) est souvent normale et n’élimine pas le diagnostic ; l’endoscopie bronchique reste indiquée si l’histoire est évocatrice (syndrome de pénétration).",
    SFP, saisie=unique("+Endoscopie bronchique", "Surveillance simple", "Antibiothérapie", "Kinésithérapie respiratoire")))
C(Carte("dra-n-ce2", "359-10", "imagerie", "Radiographie en expiration", "single", 5,
    "Corps étranger bronchique : signe sur le cliché en expiration ?",
    ["Piégeage aérique"],
    ["Clapet", "Distension"],
    "Signe",
    "Le cliché en expiration montre un piégeage (hyperclarté et distension unilatérale par mécanisme de clapet).",
    SFP, saisie=unique("+Piégeage aérique", "Opacité en verre dépoli diffuse", "Pneumopéritoine", "Cardiomégalie")))
C(Carte("dra-n-nn1", "359-11", "maladies", "Détresse respiratoire néonatale", "match", 5,
    "Nouveau-né : associer contexte et cause de détresse",
    ["Associer"],
    ["Radiographie", "Terme"],
    "Causes",
    "Retard de résorption du liquide pulmonaire (césarienne, à terme), maladie des membranes hyalines (prématuré), inhalation méconiale (post-terme, liquide méconial), hernie diaphragmatique (abdomen plat, anses dans le thorax), pneumothorax ; radiographie de thorax et échographie pulmonaire.",
    SFP, saisie=appariement(("Césarienne à terme", "Retard de résorption"), ("Grand prématuré", "Maladie des membranes hyalines"), ("Liquide méconial", "Inhalation méconiale"), ("Abdomen plat", "Hernie diaphragmatique"))))

# --- couverture 2026-12 (vague 16) ---
C(Carte("dra-r-ori1", "359-08", "signes", "Détresse respiratoire : orientation", "match", 4,
    "Associer élément clinique et orientation",
    ["Associer"],
    ["Jugulaires", "Brutal"],
    "Orientation",
    "Orthopnée, crépitants, turgescence jugulaire, reflux hépatojugulaire et œdèmes des membres inférieurs orientent vers un œdème pulmonaire cardiogénique ; dyspnée brutale avec facteurs de risque : embolie pulmonaire ; sibilants et antécédent d’asthme : asthme aigu grave ; fièvre et foyer : pneumonie ; BPCO connue : exacerbation.",
    SRLF, saisie=appariement(("Reflux hépatojugulaire", "OAP cardiogénique"), ("Dyspnée brutale après chirurgie", "Embolie pulmonaire"), ("Sibilants chez un asthmatique", "Asthme aigu grave"), ("Fièvre et crépitants localisés", "Pneumonie"))))
C(Carte("dra-r-inv1", "359-09", "biologie", "Détresse respiratoire : examens", "multiple", 4,
    "Insuffisance respiratoire aiguë : examens de première intention ?",
    ["Gaz du sang", "Radiographie thoracique", "ECG", "Ionogramme et NFS"],
    ["Hypothèse", "D-dimères"],
    "Stratégie",
    "Gaz du sang, radiographie thoracique, ECG, biologie (NFS, ionogramme) ; ensuite selon l’hypothèse : BNP et échocardiographie (OAP), D-dimères si probabilité faible ou intermédiaire puis angioscanner (EP), prélèvements microbiologiques si pneumonie.",
    SRLF, saisie=multiple("+Gaz du sang", "+Radiographie thoracique", "+ECG", "+Ionogramme et NFS", "EFR complètes", "Fibroscopie bronchique d’emblée")))

# --- couverture 2026-12 (vague 18) ---
C(Carte("dra-o-img1", "359-12", "imagerie", "Bronchiolite et radiographie", "unique", 3,
    "Bronchiolite typique du nourrisson : radiographie thoracique ?",
    ["Seulement si atypique ou fièvre élevée"],
    ["Diagnostic clinique", "Complication"],
    "Imagerie",
    "Le diagnostic de bronchiolite est clinique ; radiographie thoracique seulement si fièvre élevée, forme grave ou évolution atypique (pneumopathie, corps étranger, cardiopathie).",
    SFP, saisie=unique("+Seulement si atypique ou fièvre élevée", "Chez chaque nourrisson", "Scanner thoracique d’emblée", "Échographie pleurale et radiographie de principe")))
C(Carte("dra-o-hyp1", "359-03", "mecanismes", "Mécanismes de l’hypoxémie", "match", 4,
    "Mécanisme d’hypoxémie et caractéristique : appariez.",
    ["Appariement"],
    ["PaO2", "Gradient"],
    "Hypoxémie",
    "Hypoventilation alvéolaire : hypoxémie avec hypercapnie, gradient alvéolo-artériel normal. Effet shunt (anomalie ventilation/perfusion) : corrigé par l’O2. Shunt vrai (atélectasie, cardiopathie droite-gauche) : non corrigé par l’O2. Trouble de diffusion : aggravé à l’effort.",
    SRLF, saisie=appariement(("Hypoventilation", "Hypercapnie associée"), ("Shunt vrai", "Non corrigé par l’oxygène"), ("Effet shunt", "Corrigé par l’oxygène"), ("Trouble de diffusion", "Aggravé à l’effort"))))
C(Carte("dra-o-pom1", "359-04", "mecanismes", "Pompe ventilatoire", "multiple", 4,
    "Atteintes de la pompe ventilatoire ?",
    ["Atteinte de la commande", "Myopathie", "Cyphoscoliose", "Obésité morbide"],
    ["Hypoventilation", "Hypercapnie"],
    "Pompe",
    "Pompe ventilatoire : commande (intoxication, lésion du tronc), transmission (moelle, nerfs, jonction : myasthénie), muscles (myopathies), paroi (cyphoscoliose, obésité, volet). Son atteinte donne une hypoventilation alvéolaire avec hypercapnie.",
    SRLF, saisie=multiple("+Atteinte de la commande", "+Myopathie", "+Cyphoscoliose", "+Obésité morbide", "Embolie pulmonaire", "Pneumopathie franche")))
C(Carte("dra-o-sdra1", "359-05", "seuils", "SDRA : définition de Berlin", "multiple", 4,
    "SDRA (Berlin) : critères ?",
    ["Délai < 7 jours", "Opacités bilatérales", "PaO2/FiO2 ≤ 300 sous PEP ≥ 5", "Œdème non expliqué par le cœur"],
    ["Hypoxémie", "Lésionnel"],
    "Berlin",
    "SDRA (Berlin 2012) : délai < 7 jours après l’agression, opacités bilatérales non expliquées par une cause cardiaque ou une surcharge, PaO2/FiO2 ≤ 300 sous PEP ≥ 5 cmH2O (léger 200-300, modéré 100-200, sévère ≤ 100).",
    ARDS, saisie=multiple("+Délai < 7 jours", "+Opacités bilatérales", "+PaO2/FiO2 ≤ 300 sous PEP ≥ 5", "+Œdème non expliqué par le cœur", "Pression capillaire élevée", "Hypercapnie exigée")))
C(Carte("dra-o-mmh1", "359-05", "prises-en-charge", "Maladie des membranes hyalines", "multiple", 4,
    "Maladie des membranes hyalines : prévention et traitement ?",
    ["Corticothérapie anténatale", "Surfactant exogène", "Ventilation en pression positive"],
    ["Prématuré", "Poumon immature"],
    "Membranes hyalines",
    "Déficit en surfactant du grand prématuré : détresse précoce dès la naissance. Prévention par corticothérapie anténatale (bétaméthasone) en cas de menace d’accouchement prématuré ; traitement par surfactant exogène intratrachéal et ventilation en pression positive.",
    SFP, saisie=multiple("+Corticothérapie anténatale", "+Surfactant exogène", "+Ventilation en pression positive", "Antibiothérapie préventive isolée", "Diurétiques d’emblée")))

# --- couverture 2026-12 (vague 23) ---
C(Carte("dra-p-eti1", "359-15", "etiologies", "Détresse respiratoire de l’enfant", "match", 3,
    "Contexte et cause de détresse respiratoire : appariez.",
    ["Appariement"],
    ["Enfant", "Respiration"],
    "Étiologies",
    "Nourrisson de moins de 12 mois en période épidémique après une rhinopharyngite : bronchiolite. Enfant de 1 à 3 ans, syndrome de pénétration : corps étranger inhalé. Polypnée sans anomalie auscultatoire : cause métabolique (acidocétose). Stridor fébrile avec voix rauque : laryngite.",
    SFP, saisie=appariement(("Moins de 12 mois en épidémie", "Bronchiolite"), ("Syndrome de pénétration", "Corps étranger"), ("Polypnée, auscultation normale", "Acidose métabolique"), ("Stridor et voix rauque", "Laryngite"))))
C(Carte("dra-p-eti2", "359-15", "biologie", "Polypnée sans anomalie auscultatoire", "unique", 4,
    "Enfant polypnéique, auscultation normale : examen immédiat ?",
    ["Glycémie et cétonémie capillaires"],
    ["Enfant", "Acidose"],
    "Démarche",
    "Une polypnée sans anomalie auscultatoire doit faire évoquer une cause métabolique, en premier l’acidocétose diabétique : glycémie et cétonémie capillaires.",
    SFP, saisie=unique("+Glycémie et cétonémie capillaires", "Radiographie thoracique de face", "Test viral nasopharyngé", "Échographie cardiaque")))

# --- couverture 2026-12 (vague 24) ---
C(Carte("dra-n2-epi1", "359-17", "prises-en-charge", "Épiglottite : premiers gestes", "truefalse", 3,
    "Suspicion d’épiglottite chez l’enfant : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Larynx", "Enfant"],
    "Épiglottite",
    "Enfant assis, ne pas allonger, ne pas examiner la gorge (risque d’arrêt respiratoire), oxygène, transport médicalisé vers un bloc pour intubation par un expert, antibiothérapie IV. Laryngite sévère : adrénaline en aérosol si détresse importante, corticoïdes.",
    SFP, saisie=vrai_faux("V Garder l’enfant assis | Allonger l’enfant", "V Ne pas examiner la gorge | Abaisse-langue pour confirmer", "V Intubation par un expert | Intubation par le premier intervenant")))
C(Carte("dra-n2-adu1", "359-16", "etiologies", "Détresse respiratoire de l’adulte : causes", "match", 3,
    "Signe et cause de détresse respiratoire : appariez.",
    ["Appariement"],
    ["Dyspnée", "Examen"],
    "Orientation",
    "Abolition du murmure vésiculaire et tympanisme unilatéraux avec dyspnée : pneumothorax. Crépitants bilatéraux, orthopnée : OAP (rechercher un écart de régime ou un facteur déclenchant). Sibilants : asthme ou BPCO décompensée. Causes souvent intriquées chez le sujet âgé.",
    SRLF, saisie=appariement(("Tympanisme unilatéral", "Pneumothorax"), ("Crépitants bilatéraux", "Œdème pulmonaire"), ("Sibilants diffus", "Asthme aigu grave"))))

# --- couverture 2026-12 (vague 25) ---
C(Carte("dra-q2-enf1", "359-02", "scores", "Détresse respiratoire du nourrisson", "multiple", 3,
    "Signes de lutte respiratoire du nourrisson ?",
    ["Tirage intercostal", "Entonnoir xiphoïdien", "Battement des ailes du nez", "Balancement thoraco-abdominal"],
    ["Nourrisson", "Lutte"],
    "Signes de lutte",
    "Signes de lutte : tirage (sus-sternal, intercostal), entonnoir xiphoïdien, battement des ailes du nez, balancement thoraco-abdominal, geignement expiratoire ; cotés par le score de Silverman chez le nouveau-né. Épuisement : bradypnée, pauses, troubles de conscience. Fréquence respiratoire normale variable avec l’âge.",
    SFP, saisie=multiple("+Tirage intercostal", "+Entonnoir xiphoïdien", "+Battement des ailes du nez", "+Balancement thoraco-abdominal", "Hoquet", "Éternuements")))

# --- couverture 2026-12 (vague 29) ---
C(Carte("dra-w2-ceb1", "359-10", "imagerie", "Corps étranger bronchique", "truefalse", 2,
    "Corps étranger bronchique, imagerie : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Inhalation"],
    "Radiographie",
    "Corps étranger bronchique : syndrome de pénétration évocateur ; radiographie (inspiration et expiration) montrant une distension unilatérale par mécanisme de clapet, une hyperclarté ou une atélectasie ; une radiographie normale n’élimine pas le diagnostic. Bronchoscopie au moindre doute.",
    SFP, saisie=vrai_faux("V Radiographie normale n’élimine pas | Radiographie normale élimine le diagnostic", "V Distension par clapet | Pneumothorax bilatéral typique", "V Syndrome de pénétration évocateur | Fièvre élevée évocatrice d’emblée")))
C(Carte("dra-w2-ceb2", "359-10", "imagerie", "Examen de référence du corps étranger", "unique", 1,
    "Corps étranger bronchique suspecté : examen de référence ?",
    ["Bronchoscopie"],
    ["Enfant", "Inhalation"],
    "Référence",
    "La bronchoscopie (rigide chez l’enfant) confirme et extrait le corps étranger ; elle s’impose au moindre doute, même si la radiographie est normale.",
    SFP, saisie=unique("+Bronchoscopie", "Radiographie en expiration", "Scanner thoracique", "Échographie pleurale")))

# --- couverture 2026-12 (vague 30) ---
C(Carte("dra-x2-nn1", "359-11", "imagerie", "Imagerie de la détresse respiratoire néonatale", "unique", 2,
    "Détresse respiratoire néonatale : premier examen d’imagerie ?",
    ["Radiographie thoracique"],
    ["Nouveau-né", "Poumon"],
    "Première intention",
    "Radiographie thoracique en première intention (maladie des membranes hyalines, retard de résorption, inhalation méconiale, pneumothorax, hernie diaphragmatique) ; échographie pulmonaire au lit de plus en plus utilisée ; échocardiographie si suspicion de cardiopathie ou d’HTAP.",
    SFP, saisie=unique("+Radiographie thoracique", "IRM thoracique", "Scanner thoracique injecté", "Scintigraphie pulmonaire")))

# --- couverture 2026-12 (vague 31) ---
C(Carte("dra-y2-sdra1", "359-05", "seuils", "Classification de Berlin du SDRA", "match", 2,
    "Associer chaque gravité de SDRA à son rapport PaO2/FiO2.",
    ["Appariement"],
    ["Oxygène", "Poumon"],
    "Berlin",
    "Berlin : SDRA léger 200-300, modéré 100-200, sévère ≤ 100 (PEP ≥ 5 cmH2O). Chez le prématuré, maladie des membranes hyalines par déficit en surfactant, qui donne une détresse précoce ; corticothérapie anténatale en cas de menace d’accouchement prématuré.",
    ARDS, saisie=appariement(("SDRA léger", "200 à 300"), ("SDRA modéré", "100 à 200"), ("SDRA sévère", "100 ou moins"))))

# --- couverture 2026-12 (vague 32) ---
C(Carte("dra-z2-lar1", "359-17", "medicaments", "Laryngite sévère", "unique", 2,
    "Laryngite sévère de l’enfant : traitement en plus du corticoïde ?",
    ["Adrénaline en aérosol"],
    ["Larynx", "Enfant"],
    "Aérosol",
    "Laryngite sévère : corticoïde oral et adrénaline en aérosol si détresse importante. Devant une suspicion d’épiglottite : ne pas allonger, ne pas examiner la gorge, oxygène, transport médicalisé vers une équipe capable d’intuber (risque d’arrêt respiratoire).",
    SFP, saisie=unique("+Adrénaline en aérosol", "Antibiotique intraveineux", "Salbutamol en aérosol", "Antitussif")))
C(Carte("dra-z2-gds1", "359-06", "seuils", "Gaz du sang de gravité", "unique", 2,
    "Détresse respiratoire : gazométrie de gravité ?",
    ["pH < 7,35 et PaCO2 > 45"],
    ["Respiration", "Gaz"],
    "Acidose",
    "Gravité gazométrique : acidose respiratoire (pH < 7,35 avec PaCO2 > 45 mmHg), hypoxémie profonde malgré l’oxygène, hyperlactatémie ; signes cliniques de lutte et de retentissement (troubles de conscience, respiration paradoxale).",
    SRLF, saisie=unique("+pH < 7,35 et PaCO2 > 45", "pH 7,42 et PaCO2 38", "pH > 7,50 et PaCO2 < 30", "PaO2 à 95 mmHg")))

# --- couverture 2026-12 (vague 35) ---
C(Carte("dra-c3-epui1", "359-01", "signes", "DRA : épuisement", "multiple", 2,
    "Détresse respiratoire : signes d’épuisement ?",
    ["Respiration abdominale paradoxale", "Bradypnée secondaire", "Pauses respiratoires"],
    ["Réanimation", "Gravité"],
    "Épuisement",
    "Insuffisance respiratoire aiguë : définition gazométrique (PaO2 < 60 mmHg en air ambiant, avec ou sans hypercapnie) ; détresse respiratoire : définition clinique ; signes de gravité : troubles de conscience, signes d’épuisement (respiration abdominale paradoxale, bradypnée, pauses, hypercapnie), défaillance hémodynamique.",
    SRLF, saisie=multiple("+Respiration abdominale paradoxale", "+Bradypnée secondaire", "+Pauses respiratoires", "Polypnée à 25/min isolée", "Toux productive")))
C(Carte("dra-c3-epig1", "359-15", "maladies", "Épiglottite : signes", "multiple", 3,
    "Épiglottite de l’enfant : signes ?",
    ["Position assise penchée en avant", "Hypersialorrhée", "Fièvre élevée"],
    ["Enfant", "Larynx"],
    "Signes",
    "Causes de détresse respiratoire de l’enfant : bronchiolite (nourrisson de moins de 12 mois en période épidémique après une rhinopharyngite), laryngite sous-glottique (chez l’enfant de 1 à 3 ans : toux rauque, dyspnée inspiratoire), épiglottite (fièvre élevée, position assise penchée en avant, hypersialorrhée, dysphagie : ne pas allonger ni examiner la gorge), corps étranger, acidocétose (respiration de Kussmaul).",
    SFP, saisie=multiple("+Position assise penchée en avant", "+Hypersialorrhée", "+Fièvre élevée", "Toux aboyante sans fièvre", "Début progressif sur plusieurs semaines")))

# --- couverture 2026-12 (vague 36) ---
C(Carte("dra-d3-fr1", "359-02", "seuils", "Polypnée selon l’âge", "match", 2,
    "Âge et seuil de polypnée : appariez.",
    ["Appariement"],
    ["Enfant", "Respiration"],
    "Seuils",
    "Détresse respiratoire de l’enfant : polypnée selon l’âge (OMS) : > 60/min avant 2 mois, > 50/min de 2 à 12 mois, > 40/min de 1 à 5 ans, > 30/min après 5 ans ; signes de lutte (tirage, battement des ailes du nez, geignement expiratoire, balancement thoraco-abdominal, entonnoir xiphoïdien), signes d’épuisement (apnées, bradypnée, troubles de conscience).",
    SFP, saisie=appariement(("Avant 2 mois", "> 60/min"), ("2 à 12 mois", "> 50/min"), ("1 à 5 ans", "> 40/min"))))

# --- couverture 2026-12 (vague 37) ---
C(Carte("dra-e3-pomp1", "359-04", "mecanismes", "Pompe ventilatoire : hypercapnie", "unique", 2,
    "Atteinte de la pompe ventilatoire : anomalie gazométrique ?",
    ["Hypercapnie avec gradient alvéolo-artériel normal"],
    ["Respiration", "Muscles"],
    "Gazométrie",
    "Pompe ventilatoire : commande (centres respiratoires : intoxication aux opiacés, AVC du tronc), transmission (moelle, nerfs, jonction : SLA, Guillain-Barré, myasthénie), muscles (myopathies, diaphragme), paroi (cyphoscoliose, obésité) ; défaillance : hypoventilation alvéolaire avec hypercapnie (gradient alvéolo-artériel normal).",
    SRLF, saisie=unique("+Hypercapnie avec gradient alvéolo-artériel normal", "Hypoxémie avec hypocapnie", "Gradient alvéolo-artériel élevé isolé sans hypercapnie", "Alcalose respiratoire")))

# --- couverture 2026-12 (vague 38) ---
C(Carte("dra-f3-grav1", "359-06", "signes", "Détresse respiratoire : épuisement", "multiple", 2,
    "Détresse respiratoire : signes d’épuisement imminent ?",
    ["Bradypnée", "Respiration abdominale paradoxale", "Somnolence"],
    ["Poumon", "Gravité"],
    "Épuisement",
    "Détresse respiratoire aiguë : signes de gravité : tirage, balancement thoraco-abdominal (respiration paradoxale), cyanose, sueurs, troubles de conscience, signes d’hypercapnie (céphalées, astérixis) ; épuisement : bradypnée, pauses, respiration abdominale paradoxale, somnolence → intubation.",
    SRLF, saisie=multiple("+Bradypnée", "+Respiration abdominale paradoxale", "+Somnolence", "Tachypnée isolée à 22/min", "Toux sèche")))
C(Carte("dra-f3-enf1", "359-17", "prises-en-charge", "Corps étranger chez l’enfant : gestes", "unique", 2,
    "Nourrisson qui s’étouffe, toux inefficace et conscient : geste ?",
    ["Claques dans le dos"],
    ["Nourrisson", "Inhalation"],
    "Geste",
    "Obstruction des voies aériennes par corps étranger : toux efficace → encourager à tousser, ne rien faire d’autre ; toux inefficace chez un conscient : 5 claques dans le dos puis 5 compressions thoraciques chez le nourrisson (5 compressions abdominales de Heimlich après 1 an) ; inconscient : RCP.",
    ERC, saisie=unique("+Claques dans le dos", "Manœuvre de Heimlich abdominale", "Balayage digital à l’aveugle", "Position latérale et attente")))

# --- couverture 2026-12 (vague 39) ---
C(Carte("dra-g3-adu1", "359-18", "prises-en-charge", "Corps étranger chez l’adulte : Heimlich", "order", 2,
    "Adulte conscient qui s’étouffe, toux inefficace : ordre des gestes.",
    ["Ordre"],
    ["Adulte", "Inhalation"],
    "Gestes",
    "Obstruction totale des voies aériennes de l’adulte : encourager à tousser si toux efficace ; toux inefficace : 5 claques dans le dos, puis 5 compressions abdominales (Heimlich), alterner ; perte de connaissance : alerte et RCP (compressions thoraciques), vérifier la bouche.",
    ERC, saisie=ordre("Cinq claques dans le dos", "Cinq compressions abdominales", "Alterner les deux séries", "RCP si perte de connaissance")))

# --- couverture 2026-12 (vague 40) ---
C(Carte("dra-h3-oap1", "359-13", "imagerie", "OAP : radiographie", "truefalse", 2,
    "OAP sur radiographie du thorax : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Poumon", "Cœur"],
    "Radiographie",
    "OAP cardiogénique : redistribution vasculaire vers les sommets, lignes de Kerley, opacités alvéolaires péri-hilaires en ailes de papillon, épanchements ; un OAP lésionnel donne des opacités plus périphériques sans cardiomégalie.",
    SRLF, saisie=vrai_faux("V Redistribution vasculaire vers les sommets | Redistribution vasculaire vers les bases", "V OAP lésionnel aux opacités plus périphériques | OAP lésionnel aux opacités péri-hilaires", "F Cardiomégalie dans l’OAP lésionnel | Pas de cardiomégalie dans l’OAP lésionnel")))

# --- couverture 2026-12 (vague 41) ---
C(Carte("dra-i3-enf1", "359-15", "maladies", "Détresse respiratoire de l’enfant : causes", "match", 2,
    "Associer chaque détresse respiratoire de l’enfant à son contexte",
    ["Appariement"],
    ["Pédiatrie", "Urgence"],
    "Étiologies",
    "Bronchiolite : nourrisson de moins de 12 mois en période épidémique après une rhinopharyngite ; laryngite : enfant de 1 à 3 ans, dyspnée inspiratoire ; épiglottite : ne pas allonger ni examiner la gorge ; polypnée sans anomalie auscultatoire : cause métabolique (acidocétose : respiration de Kussmaul).",
    SFP, saisie=appariement(("Bronchiolite", "Nourrisson en période épidémique"), ("Laryngite", "Dyspnée inspiratoire de 1 à 3 ans"), ("Acidocétose", "Respiration de Kussmaul"), ("Épiglottite", "Ne pas allonger l’enfant"))))

# --- couverture 2026-12 (vague 42) ---
C(Carte("dra-j3-img1", "359-12", "imagerie", "Détresse respiratoire de l’enfant : imagerie", "truefalse", 2,
    "Imagerie d’une détresse respiratoire du nourrisson : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Nourrisson", "Respiration"],
    "Imagerie",
    "Le diagnostic de bronchiolite est clinique : pas de radiographie systématique ; radiographie thoracique si fièvre élevée, forme grave, évolution atypique, suspicion de corps étranger, pneumonie ou cardiopathie.",
    SFP, saisie=vrai_faux("V Bronchiolite : diagnostic clinique | Bronchiolite : diagnostic radiologique", "V Radiographie si évolution atypique | Radiographie inutile si évolution atypique", "F Radiographie dès une bronchiolite typique | Radiographie réservée aux formes atypiques")))
C(Carte("dra-j3-ceb1", "359-10", "imagerie", "Corps étranger bronchique : imagerie", "truefalse", 2,
    "Corps étranger bronchique : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Enfant", "Bronche"],
    "Corps étranger",
    "Radiographie thoracique en inspiration et en expiration : corps étranger radio-opaque, distension unilatérale par mécanisme de clapet (hyperclarté), atélectasie ; le cliché en expiration montre un piégeage ; une radiographie normale n’élimine rien : l’endoscopie bronchique (rigide chez l’enfant) reste indiquée si l’histoire est évocatrice et confirme et traite ; bronchoscopie au moindre doute.",
    SFP, saisie=vrai_faux("V Cliché en expiration : piégeage | Cliché en expiration : sans intérêt", "V Endoscopie rigide chez l’enfant | Endoscopie souple de référence chez l’enfant", "F Radiographie normale : endoscopie inutile | Radiographie normale : endoscopie si histoire évocatrice")))

# --- couverture 2026-12 (vague 43) ---
C(Carte("dra-k3-pompe1", "359-04", "mecanismes", "Pompe ventilatoire", "truefalse", 2,
    "Atteinte de la pompe ventilatoire : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Respiration", "Muscle"],
    "Hypoventilation",
    "Pompe ventilatoire : centres respiratoires (intoxication aux opiacés, lésion du tronc), transmission (moelle, nerfs phréniques), jonction neuromusculaire (myasthénie), muscles, paroi thoracique ; son atteinte donne une hypoventilation alvéolaire avec hypercapnie et gradient alvéolo-artériel normal.",
    SRLF, saisie=vrai_faux("V Hypercapnie | Hypocapnie", "V Gradient alvéolo-artériel normal | Gradient alvéolo-artériel élevé", "F Opiacés sans effet sur les centres | Opiacés déprimant les centres")))

# --- couverture 2026-12 (vague 44) ---
C(Carte("dra-l3-ce1", "359-17", "prises-en-charge", "Corps étranger : gestes", "order", 2,
    "Corps étranger chez l’enfant de plus de 1 an, toux inefficace : ordre des gestes",
    ["Ordre"],
    ["Enfant", "Étouffement"],
    "Gestes",
    "Obstruction des voies aériennes par corps étranger : toux efficace → encourager à tousser ; toux inefficace chez l’enfant conscient : 5 claques dans le dos puis 5 compressions abdominales de Heimlich après 1 an (5 compressions thoraciques chez le nourrisson), alterner jusqu’à expulsion ; perte de conscience : réanimation cardio-pulmonaire ; transport médicalisé vers un centre capable d’intuber pour les détresses ORL.",
    ERC, saisie=ordre("5 claques dans le dos", "5 compressions abdominales", "Alterner jusqu’à expulsion", "Réanimation si perte de conscience")))
C(Carte("dra-l3-adu1", "359-18", "prises-en-charge", "Corps étranger de l’adulte", "truefalse", 2,
    "Inhalation de corps étranger chez l’adulte : vrai ou faux ?",
    ["Vrai/Faux"],
    ["Adulte", "Étouffement"],
    "Gestes",
    "Obstruction partielle (toux efficace) : encourager à tousser, ne pas taper dans le dos ; obstruction complète chez un conscient : 5 claques dans le dos puis 5 compressions abdominales (Heimlich), en alternance ; si la victime perd connaissance : débuter la réanimation cardiopulmonaire (les compressions thoraciques peuvent désobstruer), regarder dans la bouche avant les insufflations.",
    ERC, saisie=vrai_faux("V Perte de connaissance : réanimation cardiopulmonaire | Perte de connaissance : Heimlich couché", "V Regarder dans la bouche avant les insufflations | Balayage digital à l’aveugle", "F Toux efficace : claques dans le dos | Toux efficace : encourager à tousser")))

# --- couverture 2026-12 (vague 45) ---
C(Carte("dra-m3-gaz1", "359-06", "signes", "Détresse respiratoire : gravité", "multiple", 2,
    "Détresse respiratoire aiguë : signes de gravité ?",
    ["Respiration abdominale paradoxale", "Astérixis", "pH < 7,35 avec PaCO2 > 45 mmHg"],
    ["Souffle", "Gravité"],
    "Gravité",
    "Signes de gravité : signes cliniques de lutte (tirage, balancement thoraco-abdominal), signes de retentissement (cyanose, sueurs, tachycardie), signes d’hypercapnie (céphalées, sueurs, astérixis, troubles de conscience), signes d’épuisement (bradypnée) ; gazométrie : hypoxémie profonde malgré l’oxygène, acidose respiratoire pH < 7,35 avec PaCO2 > 45 mmHg ; les troubles de conscience font discuter l’intubation.",
    SRLF, saisie=multiple("+Respiration abdominale paradoxale", "+Astérixis", "+pH < 7,35 avec PaCO2 > 45 mmHg", "PaO2 à 85 mmHg en air ambiant", "SpO2 à 97 % en air ambiant")))

# --- couverture 2026-12 (vague 47) ---
C(Carte("dra-o3-grav1", "359-06", "signes", "Détresse respiratoire : signes de gravité", "match", 2,
    "Associer chaque signe de détresse respiratoire aiguë à son type",
    ["Appariement"],
    ["Respiration", "Gravité"],
    "Gravité",
    "Signes cliniques de lutte (tirage, balancement thoraco-abdominal, battement des ailes du nez, polypnée > 30/min), d’épuisement (bradypnée, pauses), et de retentissement : hémodynamique (tachycardie, marbrures), neurologique (agitation, troubles de conscience qui font discuter l’intubation, astérixis) ; gazométriques : hypoxémie profonde malgré l’oxygène, hypercapnie avec acidose respiratoire (pH < 7,35).",
    SRLF, saisie=appariement(("Tirage intercostal", "Lutte"), ("Bradypnée avec pauses", "Épuisement"), ("Astérixis", "Hypercapnie"), ("Marbrures", "Retentissement hémodynamique"))))
C(Carte("dra-o3-ce1", "359-18", "prises-en-charge", "Corps étranger chez l’adulte : gestes", "order", 2,
    "Obstruction totale des voies aériennes de l’adulte conscient : ordre des gestes",
    ["Ordre"],
    ["Étouffement", "Gestes"],
    "Premiers gestes",
    "Obstruction complète chez un conscient (ne peut ni parler ni tousser) : appeler les secours, jusqu’à 5 claques dans le dos, puis jusqu’à 5 compressions abdominales (Heimlich), en alternance ; si la victime d’une obstruction des voies aériennes perd connaissance : RCP, les compressions thoraciques peuvent désobstruer ; obstruction partielle (toux efficace) : encourager à tousser, ne pas intervenir.",
    ERC, saisie=ordre("Encourager la toux si possible", "Cinq claques dans le dos", "Cinq compressions abdominales", "RCP si perte de connaissance")))

# --- couverture 2026-12 (vague 51) ---
C(Carte("dra-s3-tou1", "359-17", "prises-en-charge", "Enfant étouffé, toux efficace", "unique", 2,
    "Enfant qui s’étouffe avec une toux efficace : conduite ?",
    ["Encourager à tousser"],
    ["Enfant", "Corps étranger"],
    "Toux efficace",
    "Obstruction des voies aériennes par corps étranger chez l’enfant : toux efficace → encourager à tousser et surveiller ; toux inefficace et conscient : 5 claques dans le dos puis 5 compressions (thoraciques avant 1 an, abdominales après) ; inconscient : RCP ; transport médicalisé vers un centre capable d’intuber pour les détresses ORL, risque d’arrêt respiratoire.",
    ERC, saisie=unique("+Encourager à tousser", "Claques dans le dos", "Manœuvre de Heimlich", "Extraction au doigt à l’aveugle")))
C(Carte("dra-s3-par1", "359-18", "prises-en-charge", "Obstruction partielle de l’adulte", "unique", 2,
    "Adulte avec obstruction partielle des voies aériennes : conduite ?",
    ["Encourager à tousser"],
    ["Adulte", "Corps étranger"],
    "Obstruction partielle",
    "Obstruction des voies aériennes de l’adulte : partielle (toux, parole possible) : encourager à tousser, ne pas taper, appeler les secours si elle persiste ; obstruction complète chez un conscient : 5 claques dans le dos puis 5 compressions abdominales (Heimlich), en alternance ; perte de connaissance : RCP.",
    ERC, saisie=unique("+Encourager à tousser", "Heimlich immédiat répété jusqu’à expulsion", "Claques dans le dos", "Extraction à l’aveugle")))
C(Carte("dra-s3-ori1", "359-21", "prises-en-charge", "Syndrome de pénétration : orientation", "unique", 2,
    "Enfant stable après un syndrome de pénétration : orientation ?",
    ["Centre avec endoscopie bronchique"],
    ["Enfant", "Bronches"],
    "Orientation",
    "Un syndrome de pénétration (toux brutale pendant un repas ou un jeu) suivi ou non de détresse respiratoire fait suspecter un corps étranger : même si l’enfant est stable, il impose une orientation vers un centre disposant d’endoscopie bronchique (en réanimation si retentissement respiratoire) ; manœuvres de désobstruction si asphyxie.",
    SRLF, saisie=unique("+Centre avec endoscopie bronchique", "Radiographie thoracique seule puis retour à domicile", "Retour à domicile", "Kinésithérapie respiratoire")))

# --- couverture 2026-12 (vague 52) ---
C(Carte("dra-t3-hib1", "359-07", "etiologies", "Épiglottite : rareté", "unique", 2,
    "Épiglottite de l’enfant : raison de sa rareté actuelle ?",
    ["Vaccination anti-Haemophilus b"],
    ["Enfant", "Larynx"],
    "Raison",
    "Épiglottite : rare depuis la vaccination anti-Haemophilus influenzae b ; fièvre élevée, altération de l’état général, dysphagie avec hypersialorrhée, voix étouffée, position assise penchée en avant, bradypnée inspiratoire ; ne pas allonger ni examiner la gorge, transfert médicalisé.",
    SFP, saisie=unique("+Vaccination anti-Haemophilus b", "Antibiothérapie des angines", "Vaccination antipneumococcique", "Corticothérapie inhalée")))
C(Carte("dra-t3-pnm1", "359-09", "biologie", "Pneumonie grave : microbiologie", "multiple", 2,
    "Pneumonie grave de l’adulte : prélèvements microbiologiques ?",
    ["Hémocultures", "Antigénuries légionelle et pneumocoque", "Prélèvement respiratoire"],
    ["Poumon", "Germes"],
    "Prélèvements",
    "Stratégie étiologique d’une insuffisance respiratoire aiguë : gaz du sang, radiographie, ECG, biologie (NFS, BNP, troponine) ; prélèvements microbiologiques si pneumonie : hémocultures, antigénuries légionelle et pneumocoque, prélèvement respiratoire (expectoration, aspiration), PCR virales ; ensuite selon l’hypothèse (angioscanner, échocardiographie).",
    SRLF, saisie=multiple("+Hémocultures", "+Antigénuries légionelle et pneumocoque", "+Prélèvement respiratoire", "Coproculture", "ECBU")))
C(Carte("dra-t3-age1", "359-16", "etiologies", "IRA du sujet âgé", "unique", 2,
    "Insuffisance respiratoire aiguë du sujet âgé : particularité étiologique ?",
    ["Causes souvent intriquées"],
    ["Âge", "Respiration"],
    "Particularité",
    "Causes fréquentes d’IRA de l’adulte : pneumonie, OAP (rechercher un écart de régime, une ischémie, un trouble du rythme), exacerbation de BPCO, embolie pulmonaire, pneumothorax ou épanchement (abolition du murmure vésiculaire) ; causes souvent intriquées chez le sujet âgé ; rechercher un facteur déclenchant.",
    SRLF, saisie=unique("+Causes souvent intriquées", "Cause toujours unique", "Origine toujours infectieuse", "Origine jamais cardiaque")))

# --- surapprentissage 2026-12 (S4) ---
C(Carte("dra-ov4-bpco1", "359-19", "seuils", "BPCO hypercapnique : SpO2 cible entre 88 et 92 %", "unique", 8,
    "BPCO hypercapnique, exacerbation, SpO2 à {80-85} % : cible sous oxygène ?",
    ["Entre 88 et 92 %"],
    ["Risque d’hypercapnie sous oxygène", "Titration au débit minimal"],
    "Patient hypercapnique chronique",
    "Chez le BPCO hypercapnique, ou à risque d’hypercapnie (obésité morbide, maladie neuromusculaire), l’oxygène est titré pour une SpO2 entre 88 et 92 % : un excès d’oxygène aggrave l’hypercapnie (levée de la vasoconstriction hypoxique, effet Haldane, baisse de la commande ventilatoire). Sans risque d’hypercapnie, la cible usuelle est de 92 à 96 %. Gaz du sang de contrôle après la mise sous oxygène.",
    SRLF, saisie=unique("+Entre 88 et 92 %", "Entre 92 et 96 %", "Entre 94 et 98 %", "Plus de 98 %")))
C(Carte("dra-ov4-gr1", "359-06", "signes", "Respiration abdominale paradoxale : épuisement du diaphragme", "unique", 4,
    "FR à {34-40}/min, l’abdomen se creuse à l’inspiration : signification ?",
    ["Épuisement du diaphragme"],
    ["Respiration abdominale paradoxale", "Signe de gravité"],
    "Mouvement thoraco-abdominal asynchrone",
    "Une dépression de l’abdomen à l’inspiration (respiration abdominale paradoxale) traduit la fatigue du diaphragme, qui ne descend plus et est aspiré vers le thorax : signe de gravité qui annonce l’épuisement respiratoire. Avec les autres signes de gravité (tirage, polypnée, troubles de conscience, cyanose, bradypnée secondaire), il impose une prise en charge en réanimation et fait discuter la ventilation mécanique.",
    SRLF, saisie=unique("+Épuisement du diaphragme", "Obstruction laryngée", "Hyperventilation anxieuse", "Pneumothorax compressif")))
C(Carte("dra-ov4-vni1", "359-20", "prises-en-charge", "OAP cardiogénique avec détresse respiratoire : ventilation non invasive", "unique", 6,
    "OAP cardiogénique, polypnée, SpO2 à {85-89} % sous oxygène : support ?",
    ["Ventilation non invasive précoce"],
    ["Pression positive", "Réduit la précharge"],
    "Hypoxémie malgré l’oxygène",
    "OAP cardiogénique avec signes de détresse respiratoire (polypnée, SpO2 < 90 % malgré l’oxygène) : ventilation non invasive précoce (CPAP ou deux niveaux de pression), qui diminue le travail respiratoire, améliore l’oxygénation et réduit la précharge et la postcharge du ventricule gauche, avec les dérivés nitrés et les diurétiques. L’intubation est réservée à l’échec ou aux contre-indications (troubles de conscience, choc, vomissements).",
    SRLF, saisie=unique("+Ventilation non invasive précoce", "Intubation et ventilation mécanique d’emblée", "Lunettes nasales à 6 L/min", "Masque simple à 8 L/min")))
C(Carte("dra-ov4-ep1", "359-16", "maladies", "Dyspnée brutale, auscultation normale, œstroprogestatifs : embolie pulmonaire", "unique", 6,
    "Pilule œstroprogestative, dyspnée brutale, auscultation normale : hypothèse ?",
    ["Embolie pulmonaire"],
    ["Dyspnée sans anomalie auscultatoire", "Facteur de risque thrombotique"],
    "Poumons libres malgré la dyspnée",
    "Une dyspnée brutale avec une auscultation normale doit faire évoquer une embolie pulmonaire, surtout avec un facteur de risque (contraception œstroprogestative, chirurgie, immobilisation, cancer). Probabilité clinique (score de Wells ou de Genève), D-dimères si elle n’est pas forte, angioscanner thoracique sinon. L’asthme donne des sibilants, le pneumothorax une abolition du murmure vésiculaire.",
    SRLF, saisie=unique("+Embolie pulmonaire", "Crise d’asthme", "Pneumothorax", "Attaque de panique")))
C(Carte("dra-ov4-pomp1", "359-04", "mecanismes", "Hypoventilation alvéolaire pure : hypercapnie avec gradient alvéolo-artériel normal", "unique", 5,
    "Surdosage en opioïdes, bradypnée, somnolence : gazométrie attendue ?",
    ["Hypercapnie, gradient alvéolo-artériel normal"],
    ["Hypoventilation alvéolaire", "Poumon sain"],
    "Atteinte de la commande ventilatoire",
    "Le surdosage en opioïdes déprime la commande ventilatoire : hypoventilation alvéolaire pure, avec hypercapnie et hypoxémie proportionnelle, mais gradient alvéolo-artériel en oxygène normal car le poumon est sain. Un gradient élevé oriente au contraire vers une atteinte du parenchyme (shunt, inégalités ventilation-perfusion). Traitement : naloxone, assistance ventilatoire si besoin.",
    SRLF, saisie=unique("+Hypercapnie, gradient alvéolo-artériel normal", "Hypoxémie pure, gradient alvéolo-artériel élevé", "Hypocapnie, gradient alvéolo-artériel élevé", "Hypercapnie, gradient alvéolo-artériel élevé")))
C(Carte("dra-ov4-sdra1", "359-05", "maladies", "SDRA : sévérité selon PaO2/FiO2, modéré entre 100 et 200", "unique", 6,
    "Pneumonie, opacités bilatérales, cœur normal, ventilé, PaO2/FiO2 à {110-190} : diagnostic ?",
    ["SDRA modéré"],
    ["Œdème lésionnel", "Rapport entre 100 et 200"],
    "Hypoxémie intermédiaire",
    "SDRA (définition de Berlin) : début dans la semaine suivant l’agression, opacités bilatérales non expliquées par un épanchement, une atélectasie ou des nodules, œdème non expliqué par une insuffisance cardiaque ou une surcharge, hypoxémie sous PEP d’au moins 5 cmH2O. Sévérité selon PaO2/FiO2 : léger de 200 à 300, modéré de 100 à 200, sévère sous 100 mmHg. Causes fréquentes : pneumonie, inhalation, sepsis, pancréatite, polytraumatisme.",
    ARDS, saisie=unique("+SDRA modéré", "SDRA léger", "SDRA sévère", "OAP cardiogénique")))
C(Carte("dra-ov4-ohd1", "359-20", "prises-en-charge", "Hypoxémie sans hypercapnie malgré le masque : oxygénothérapie nasale à haut débit", "unique", 6,
    "Pneumonie, sans hypercapnie, SpO2 à {86-89} % sous masque à réserve : support ?",
    ["Oxygénothérapie nasale à haut débit"],
    ["Hypoxémie sans hypercapnie", "Échec de l’oxygène conventionnel"],
    "Insuffisance respiratoire hypoxémique",
    "Insuffisance respiratoire aiguë hypoxémique sans hypercapnie, avec hypoxémie persistante malgré l’oxygène au masque à réserve : l’oxygénothérapie nasale à haut débit (jusqu’à 60 L/min, FiO2 jusqu’à 100 %, gaz réchauffé et humidifié) est le support de première intention, en unité de surveillance pour ne pas retarder l’intubation en cas d’échec. La ventilation non invasive est surtout indiquée dans l’exacerbation hypercapnique de BPCO et l’OAP cardiogénique.",
    SRLF, saisie=unique("+Oxygénothérapie nasale à haut débit", "Lunettes nasales à faible débit, 3 L/min", "Masque simple à 6 L/min", "Intubation trachéale d’emblée")))
C(Carte("dra-ov4-bnp1", "359-09", "biologie", "Dyspnée aiguë chez un patient BPCO et cardiaque : NT-proBNP", "unique", 6,
    "BPCO et insuffisance cardiaque connues, dyspnée aiguë : dosage pour trancher ?",
    ["NT-proBNP"],
    ["Origine cardiaque ou respiratoire", "Valeur prédictive négative"],
    "Distinguer cœur et poumon",
    "Devant une dyspnée aiguë chez un patient à la fois BPCO et cardiaque, le dosage du BNP ou du NT-proBNP aide à trancher : une valeur basse (BNP < 100 pg/mL, NT-proBNP < 300 pg/mL) rend une insuffisance cardiaque aiguë très peu probable ; une valeur élevée la rend probable, à interpréter selon l’âge, la fonction rénale et le poids. L’échocardiographie et l’échographie pleuropulmonaire complètent.",
    SRLF, saisie=unique("+NT-proBNP", "Procalcitonine", "D-dimères", "CRP")))

# --- questions nouvelles v69 ---
C(Carte("v69-359-01", "359-08", "signes", "Nourrisson geignard", "unique", 6,
    "Nourrisson polypnéique qui geint : quel étage respiratoire est atteint ?",
    ["Alvéoles"],
    ["Pneumonie ou œdème", "Auto-PEP"],
    "Poumon profond",
    "Le geignement freine l’expiration pour garder les alvéoles ouvertes : il signe une atteinte parenchymateuse et la gravité.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Alvéoles", "Larynx", "Trachée", "Fosses nasales")))
C(Carte("v69-359-02", "359-14", "imagerie", "Coupole effacée", "unique", 6,
    "Opacité qui efface la coupole droite, bord du cœur net : quel lobe ?",
    ["Lobe inférieur droit"],
    ["Signe de la silhouette", "En arrière"],
    "Contact avec le diaphragme",
    "Une limite s’efface quand l’opacité la touche : diaphragme pour le lobe inférieur, bord du cœur pour le lobe moyen.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Lobe inférieur droit", "Lobe moyen", "Lobe supérieur droit", "Lingula")))
C(Carte("v69-359-03", "359-19", "seuils", "Lunettes à oxygène", "unique", 4,
    "Lunettes à oxygène : débit maximal utile ?",
    ["6 L/min"],
    ["Au-delà : masque", "Nez sec"],
    "FiO2 d’environ 40 %",
    "Au-dessus de 6 L/min, les lunettes assèchent sans augmenter la FiO2 : masque simple, puis masque à réserve (≥ 10 L/min).",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+6 L/min", "1 L/min", "15 L/min", "30 L/min")))

# --- questions nouvelles v70, lot 3 ---
C(Carte("v70-359-01", "359-01", "maladies", "Détresse respiratoire", "unique", 4,
    "Insuffisance respiratoire aiguë : quel seuil de PaO₂ ?",
    ["< 60 mmHg"],
    ["Air ambiant", "SaO₂ < 90 %"],
    "Repère",
    "PaO₂ < 60 mmHg, avec ou sans hypercapnie.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+< 60 mmHg", "< 90 mmHg", "< 80 mmHg", "< 30 mmHg")))
C(Carte("v70-359-02", "359-01", "mecanismes", "Détresse respiratoire", "unique", 4,
    "Hypoxémie avec PaCO₂ basse : quel mécanisme fréquent ?",
    ["Effet shunt"],
    ["Alvéoles perfusées non ventilées", "Hyperventilation"],
    "Repère",
    "Effet shunt : hypoxie-hypocapnie ; hypoventilation : hypercapnie.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Effet shunt", "Hypoventilation", "Erreur de dosage", "Apnée")))
C(Carte("v70-359-03", "359-02", "signes", "Détresse respiratoire", "unique", 5,
    "Score de Silverman : qui évalue-t-il ?",
    ["Nouveau-né"],
    ["Cinq items", "Geignement"],
    "Acteur",
    "Battement, balancement, tirage, entonnoir, geignement : 0 à 10.",
    ("Société française de pédiatrie · Détresse respiratoire", "https://www.sfpediatrie.com"), saisie=unique("+Nouveau-né", "Adulte asthmatique", "Femme enceinte", "Sujet âgé")))
C(Carte("v70-359-04", "359-07", "signes", "Corps étranger bronchique", "unique", 4,
    "Corps étranger bronchique : quel lobe est le plus souvent touché ?",
    ["Lobe inférieur droit"],
    ["Bronche droite verticale", "Atélectasie"],
    "Anatomie",
    "La bronche souche droite est plus large et plus verticale.",
    ("Société française de pédiatrie · Détresse respiratoire", "https://www.sfpediatrie.com"), saisie=unique("+Lobe inférieur droit", "Lobe supérieur gauche", "Lobe moyen seul", "Apex droit")))
C(Carte("v70-359-05", "359-07", "signes", "Corps étranger bronchique", "unique", 5,
    "Corps étranger incomplet à la radiographie en expiration : quel signe ?",
    ["Piégeage de l’air"],
    ["Hyperclarté unilatérale", "Clapet"],
    "Sémiologie",
    "Trapping expiratoire : poumon clair et distendu, médiastin refoulé.",
    ("Société française de pédiatrie · Détresse respiratoire", "https://www.sfpediatrie.com"), saisie=unique("+Piégeage de l’air", "Opacité ronde", "Épanchement pleural", "Calcification")))
C(Carte("v70-359-06", "359-07", "medicaments", "Corps étranger bronchique", "unique", 4,
    "Obstruction complète des voies aériennes à 5 ans : quelle manœuvre après les claques ?",
    ["Heimlich"],
    ["Cinq fois", "Après 1 an"],
    "Geste",
    "5 claques dorsales puis 5 compressions abdominales après 1 an, thoraciques avant.",
    ("Société française de pédiatrie · Détresse respiratoire", "https://www.sfpediatrie.com"), saisie=unique("+Heimlich", "Insufflation d’eau", "Trachéotomie", "Bouche-à-bouche")))
C(Carte("v70-359-07", "359-07", "medicaments", "Corps étranger bronchique", "unique", 5,
    "Nourrisson qui s’étouffe : quelle compression alterner avec les claques ?",
    ["Thoracique"],
    ["Moins de 1 an", "Tête en bas"],
    "Traitement",
    "5 claques dorsales, 5 compressions thoraciques ; jamais Heimlich avant 1 an.",
    ("Société française de pédiatrie · Détresse respiratoire", "https://www.sfpediatrie.com"), saisie=unique("+Thoracique", "Abdominale", "Cervicale", "Dorsale assise")))
C(Carte("v70-359-08", "359-08", "signes", "Détresse respiratoire", "unique", 4,
    "Dyspnée aiguë avec sibilants et thorax distendu : quelle cause ?",
    ["Asthme"],
    ["Débit expiratoire de pointe", "Sujet jeune"],
    "Sémiologie",
    "Exacerbation d’asthme : sibilants, DEP effondré.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Asthme", "Pleurésie", "Atélectasie", "Anémie")))
C(Carte("v70-359-09", "359-08", "signes", "Détresse respiratoire", "unique", 5,
    "Dyspnée aiguë à auscultation et radiographie normales : quelle hypothèse ?",
    ["Embolie pulmonaire"],
    ["Angioscanner", "Phlébite"],
    "Sémiologie",
    "Radiographie quasi normale et hypoxémie : embolie.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Embolie pulmonaire", "Pneumonie", "Pleurésie purulente", "Atélectasie complète")))
C(Carte("v70-359-10", "359-08", "signes", "Détresse respiratoire", "unique", 4,
    "Dyspnée inspiratoire avec cornage : où est l’obstacle ?",
    ["Larynx"],
    ["Tirage sus-sternal", "Œdème"],
    "Sémiologie",
    "Inspiratoire : laryngée ; expiratoire : bronchique.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Larynx", "Alvéoles", "Bronchioles", "Diaphragme")))
C(Carte("v70-359-11", "359-09", "biologie", "Détresse respiratoire", "unique", 4,
    "Dyspnée aiguë : quel BNP rend l’insuffisance cardiaque très improbable ?",
    ["< 100 ng/L"],
    ["NT-proBNP < 300", "Valeur négative"],
    "Seuil",
    "BNP < 100 ou NT-proBNP < 300 ng/L en aigu.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+< 100 ng/L", "< 400 ng/L", "< 1 000 ng/L", "< 2 000 ng/L")))
C(Carte("v70-359-12", "359-13", "imagerie", "Œdème pulmonaire", "unique", 5,
    "OAP ou SDRA : quel signe radiographique manque dans le SDRA ?",
    ["Cardiomégalie"],
    ["Taille du cœur", "Épanchements"],
    "Imagerie",
    "SDRA : opacités diffuses sans cardiomégalie ni surcharge.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Cardiomégalie", "Opacités bilatérales", "Syndrome alvéolaire", "Bronchogramme")))
C(Carte("v70-359-13", "359-13", "imagerie", "Œdème pulmonaire", "unique", 5,
    "Lignes horizontales aux bases, au-dessus des coupoles : quel nom ?",
    ["Lignes B de Kerley"],
    ["Septa épaissis", "Œdème interstitiel"],
    "Imagerie",
    "Œdème interstitiel des septa interlobulaires.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Lignes B de Kerley", "Lignes de Damoiseau", "Scissures accessoires", "Stries de Looser")))
C(Carte("v70-359-14", "359-14", "imagerie", "Pneumonie", "unique", 4,
    "Opacité alvéolaire : quel signe trahit les bronches restées claires ?",
    ["Clartés aériques ramifiées"],
    ["Condensation", "Air dans un poumon plein"],
    "Imagerie",
    "Bronchogramme aérien : bronches perméables au sein de la condensation.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Clartés aériques ramifiées", "Image en grelot mobile", "Ligne courbe à concavité haute", "Niveau liquide isolé")))
C(Carte("v70-359-15", "359-14", "imagerie", "Pneumonie", "unique", 5,
    "Opacité qui efface le bord droit du cœur : quel lobe ?",
    ["Lobe moyen"],
    ["Signe de la silhouette", "Antérieur"],
    "Anatomie",
    "Signe de la silhouette : lobe moyen (bord droit), lingula (bord gauche).",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Lobe moyen", "Lobe inférieur droit", "Lobe supérieur gauche", "Segment apical")))
C(Carte("v70-359-16", "359-19", "medicaments", "Détresse respiratoire", "unique", 4,
    "Masque à haute concentration : quel débit minimal ?",
    ["10 à 15 L/min"],
    ["Réservoir gonflé", "FiO₂ 60-90 %"],
    "Seuil",
    "Débit suffisant pour garder le ballon réservoir gonflé.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+10 à 15 L/min", "1 à 2 L/min", "3 à 4 L/min", "30 à 40 L/min")))
C(Carte("v70-359-17", "359-19", "medicaments", "Détresse respiratoire", "unique", 4,
    "OAP hypercapnique conscient : quel support en premier ?",
    ["Ventilation non invasive"],
    ["CPAP", "Contre-indiquée si coma"],
    "Traitement",
    "VNI (PPC ou aide inspiratoire) et traitement de la cause.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Ventilation non invasive", "Trachéotomie", "Oxygène à 1 L/min", "Intubation systématique")))
C(Carte("v70-359-18", "359-19", "medicaments", "Détresse respiratoire", "unique", 5,
    "Pneumonie très hypoxémique non hypercapnique : quel dispositif nasal ?",
    ["Oxygène à haut débit"],
    ["Jusqu’à 60 L/min", "Humidifié, réchauffé"],
    "Traitement",
    "Oxygénothérapie nasale à haut débit : 30-60 L/min, FiO₂ réglable.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Oxygène à haut débit", "Lunettes à 2 L/min", "Sonde gastrique", "Concentrateur de poche")))
C(Carte("v70-359-19", "359-21", "medicaments", "Détresse respiratoire", "unique", 4,
    "Asthme gravissime intubé qui s’aggrave brutalement : quel accident chercher ?",
    ["Pneumothorax"],
    ["Barotraumatisme", "Drainage"],
    "Traitement",
    "Pneumothorax sous ventilation : devient vite compressif.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Pneumothorax", "Embolie graisseuse", "Infarctus", "Anaphylaxie au latex")))

# --- questions nouvelles v70, lot 4 ---
C(Carte("v70-359-20", "359-01", "mecanismes", "Insuffisance respiratoire", "unique", 7,
    "Hypoxémie avec CO₂ élevé et poumons sains : quel mécanisme ?",
    ["Hypoventilation alvéolaire"],
    ["Commande ou muscles respiratoires défaillants", "Opioïdes, neuromusculaire"],
    "Repère",
    "Somme PaO₂ + PaCO₂ supérieure à 120 mmHg.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Hypoventilation alvéolaire", "Effet shunt", "Trouble de diffusion", "Embolie pulmonaire")))
C(Carte("v70-359-21", "359-02", "scores", "Détresse respiratoire du nouveau-né", "unique", 6,
    "Score de Silverman : quel total maximal ?",
    ["10"],
    ["Cinq critères", "Plus haut = plus grave"],
    "Seuil",
    "Chaque critère est coté de 0 à 2.",
    ("Société française de pédiatrie · Détresse respiratoire", "https://www.sfpediatrie.com"), saisie=unique("+10", "5", "15", "20")))
C(Carte("v70-359-22", "359-06", "signes", "Détresse respiratoire", "unique", 7,
    "Enfant polypnéique dont le tirage disparaît sans amélioration : que craindre ?",
    ["Épuisement"],
    ["Somnolence", "Pauses"],
    "Sémiologie",
    "Le calme trompeur précède l’arrêt respiratoire.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Épuisement", "Réponse au traitement", "Corps étranger expulsé", "Anxiété")))
C(Carte("v70-359-23", "359-09", "imagerie", "Détresse respiratoire", "unique", 7,
    "Échographie pulmonaire : que montrent des lignes B diffuses ?",
    ["Œdème interstitiel"],
    ["Queues de comète", "Bilatérales"],
    "Imagerie",
    "Le glissement et les lignes A évoquent un poumon aéré.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Œdème interstitiel", "Pneumothorax", "Poumon normal", "Hernie diaphragmatique")))
C(Carte("v70-359-24", "359-14", "imagerie", "Pneumonie", "unique", 7,
    "Opacité ronde pulmonaire chez un enfant fébrile : quelle bactérie ?",
    ["Pneumocoque"],
    ["Aspect pseudo-tumoral", "Fièvre brutale"],
    "Microbiologie",
    "Contrôle radiographique après traitement.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Pneumocoque", "Coqueluche", "Légionelle", "Klebsielle")))
C(Carte("v70-359-25", "359-18", "prises-en-charge", "Corps étranger des voies aériennes", "unique", 6,
    "Femme enceinte qui s’étouffe : où faire les compressions ?",
    ["Thorax"],
    ["Milieu du sternum", "Même chose chez l’obèse"],
    "Prise en charge",
    "Les compressions abdominales sont interdites chez elle.",
    ("ERC 2021 · Guidelines for Resuscitation", "https://doi.org/10.1016/j.resuscitation.2021.02.003"), saisie=unique("+Thorax", "Abdomen", "Dos seul", "Cou")))
C(Carte("v70-359-26", "359-18", "prises-en-charge", "Corps étranger des voies aériennes", "unique", 7,
    "Après une manœuvre de Heimlich réussie : que faire ?",
    ["Examen médical"],
    ["Lésion viscérale possible", "Fragment résiduel"],
    "Prise en charge",
    "Rupture de rate ou d’estomac décrites.",
    ("ERC 2021 · Guidelines for Resuscitation", "https://doi.org/10.1016/j.resuscitation.2021.02.003"), saisie=unique("+Examen médical", "Rien de plus", "Laxatif", "Jeûne de 48 h")))
C(Carte("v70-359-27", "359-19", "prises-en-charge", "Oxygénothérapie", "unique", 7,
    "Quel dispositif délivre une fraction d’oxygène précise et fixe ?",
    ["Masque Venturi"],
    ["Buse de couleur", "Utile chez l’hypercapnique"],
    "Prise en charge",
    "Les lunettes donnent une fraction qui dépend de la ventilation.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Masque Venturi", "Lunettes nasales", "Masque à réservoir", "Masque simple")))
C(Carte("v70-359-28", "359-21", "prises-en-charge", "Détresse respiratoire haute", "unique", 7,
    "Œdème laryngé, intubation et ventilation impossibles : quel geste ?",
    ["Cricothyrotomie"],
    ["Membrane sous le cartilage thyroïde", "Dernier recours"],
    "Prise en charge",
    "Abord en urgence par la membrane intercricothyroïdienne.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Cricothyrotomie", "Trachéotomie réglée", "Drainage pleural", "Aérosol seul")))

# --- questions nouvelles v70, lot 5 ---
C(Carte("v70-359-29", "359-08", "signes", "Insuffisance respiratoire aiguë", "unique", 7,
    "Bâillements, tirage puis respiration abdominale paradoxale : que craindre ?",
    ["Épuisement"],
    ["Pauses", "Somnolence"],
    "Sémiologie",
    "Ventilation à préparer immédiatement.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Épuisement", "Crise d’angoisse", "Reflux nocturne", "Rhinite")))
C(Carte("v70-359-30", "359-09", "biologie", "Insuffisance respiratoire aiguë", "unique", 6,
    "Pneumonie grave en réanimation : quel test viral faire toujours en hiver ?",
    ["PCR grippe"],
    ["Isolement", "Oseltamivir"],
    "Exploration",
    "Élargir au SARS-CoV-2 et au VRS.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+PCR grippe", "Sérologie EBV", "Culture du BK", "PCR HSV")))
C(Carte("v70-359-31", "359-17", "signes", "Détresse respiratoire de l’enfant", "unique", 7,
    "Laryngite ou épiglottite : quel signe classe en faveur de la seconde ?",
    ["Hypersialorrhée"],
    ["Enfant assis, penché en avant", "Fièvre à 40 °C"],
    "Sémiologie",
    "Vaccination Hib absente à rechercher.",
    ("Société française de pédiatrie · Détresse respiratoire", "https://www.sfpediatrie.com"), saisie=unique("+Hypersialorrhée", "Toux aboyante", "Voix rauque", "Rhinite")))
C(Carte("v70-359-32", "359-19", "medicaments", "Oxygénation", "unique", 6,
    "Oxygène au long cours et hypercapnie : quel effet d’un débit excessif ?",
    ["Carbonarcose"],
    ["Somnolence, sueurs, céphalées", "SpO₂ > 92 %"],
    "Traitement",
    "Baisser le débit progressivement, ne jamais couper.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Carbonarcose", "Anémie", "Hypothermie", "Hypotension isolée")))

# --- questions nouvelles v70, lot 6 ---
C(Carte("v70-359-33", "359-08", "etiologies", "Insuffisance respiratoire aiguë", "unique", 8,
    "Agriculteur fébrile et essoufflé six heures après du foin moisi : quelle cause ?",
    ["Pneumopathie d’hypersensibilité"],
    ["Récidive à chaque exposition", "Verre dépoli diffus"],
    "Étiologie",
    "Lymphocytose alvéolaire, précipitines.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Pneumopathie d’hypersensibilité", "Asthme professionnel", "Silicose", "Embolie")))
C(Carte("v70-359-34", "359-13", "imagerie", "Œdème pulmonaire", "unique", 7,
    "OAP débutant : que deviennent les scissures sur le cliché ?",
    ["Épaissies"],
    ["Œdème sous-pleural", "Lignes de Kerley"],
    "Imagerie",
    "L’interstitium se remplit avant les alvéoles.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Épaissies", "Déplacées en haut", "Effacées", "Calcifiées")))

# --- questions nouvelles v70, lot 7 ---
C(Carte("v70-359-35", "359-06", "signes", "Détresse respiratoire", "unique", 6,
    "Détresse respiratoire : à partir de quelle fréquence l’adulte est-il grave ?",
    ["30/min"],
    ["Une minute de comptage", "Phrases impossibles"],
    "Seuil",
    "Moins de 10/min est tout aussi inquiétant.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+30/min", "16/min", "20/min", "60/min")))
C(Carte("v70-359-36", "359-07", "prises-en-charge", "Corps étranger", "unique", 7,
    "Corps étranger bronchique : quel aliment est le plus souvent en cause avant 3 ans ?",
    ["Cacahuète"],
    ["Oléagineux", "Pneumopathie chimique"],
    "Nutrition",
    "Aucun fruit à coque entier avant 5 ans.",
    ("Société française de pédiatrie · Détresse respiratoire", "https://www.sfpediatrie.com"), saisie=unique("+Cacahuète", "Yaourt", "Pain mouillé", "Compote")))
C(Carte("v70-359-37", "359-11", "imagerie", "Détresse respiratoire du nouveau-né", "unique", 7,
    "Prématuré de 28 SA : quel aspect radiographique de la maladie des membranes hyalines ?",
    ["Verre dépoli et bronchogramme"],
    ["Petits volumes", "Surfactant absent"],
    "Imagerie",
    "Surfactant exogène et pression positive.",
    ("Société française de pédiatrie · Détresse respiratoire", "https://www.sfpediatrie.com"), saisie=unique("+Verre dépoli et bronchogramme", "Images aériques dans le thorax", "Opacités grossières en mottes", "Scissure épaissie")))
C(Carte("v70-359-38", "359-12", "imagerie", "Détresse respiratoire du nourrisson", "unique", 7,
    "Cœur gros et détresse respiratoire d’un nourrisson : quel examen en urgence ?",
    ["Échocardiographie"],
    ["Hépatomégalie", "Myocardite, coarctation"],
    "Exploration",
    "Sueurs aux biberons et mauvaise prise de poids orientent.",
    ("Société française de pédiatrie · Détresse respiratoire", "https://www.sfpediatrie.com"), saisie=unique("+Échocardiographie", "Scanner des sinus", "Transit œsogastroduodénal", "Test de la sueur")))
C(Carte("v70-359-39", "359-17", "prises-en-charge", "Détresse respiratoire de l’enfant", "unique", 7,
    "Nourrisson enrhumé, tirage modéré : quel geste simple faire en premier ?",
    ["Désobstruction du nez"],
    ["Respiration nasale exclusive", "Sérum physiologique"],
    "Prise en charge",
    "Réévaluer la fréquence ensuite, avant de décider.",
    ("Société française de pédiatrie · Détresse respiratoire", "https://www.sfpediatrie.com"), saisie=unique("+Désobstruction du nez", "Fluidifiant bronchique", "Corticoïde inhalé", "Aérosol d’antibiotique")))
C(Carte("v70-359-40", "359-21", "prises-en-charge", "Détresse respiratoire", "unique", 7,
    "Embolie pulmonaire avec choc et thrombolyse contre-indiquée : quel geste ?",
    ["Embolectomie"],
    ["Chirurgicale ou par cathéter", "Équipe spécialisée"],
    "Prise en charge",
    "ECMO si arrêt circulatoire.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Embolectomie", "Filtre cave seul", "Coronarographie", "Drainage pleural")))

# --- questions nouvelles v70, lot 9 ---
C(Carte("v70-359-41", "359-02", "signes", "Détresse respiratoire", "unique", 7,
    "Silverman : quel signe se note à l’expiration ?",
    ["Geignement"],
    ["Freinage glottique", "Nouveau-né"],
    "Sémiologie",
    "Cinq items cotés de 0 à 2.",
    ("Société française de pédiatrie · Détresse respiratoire", "https://www.sfpediatrie.com"), saisie=unique("+Geignement", "Battement des ailes", "Tirage", "Entonnoir xiphoïdien")))
C(Carte("v70-359-42", "359-14", "imagerie", "Pneumonie", "unique", 7,
    "Opacité du sommet droit : quel contour s’efface sur la radiographie ?",
    ["Bord médiastinal supérieur"],
    ["Scissure horizontale en limite basse", "Signe de la silhouette"],
    "Anatomie",
    "Lobe moyen : bord droit du cœur.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+Bord médiastinal supérieur", "Bord gauche du cœur", "Coupole gauche", "Aorte descendante")))
C(Carte("v70-359-43", "359-19", "medicaments", "Oxygénothérapie", "unique", 7,
    "Intoxication au CO : quel oxygène en premier ?",
    ["100 % au masque à réservoir"],
    ["SpO2 faussement normale", "Demi-vie raccourcie"],
    "Proportion",
    "Caisson hyperbare selon gravité.",
    ("SRLF · Insuffisance respiratoire aiguë", "https://www.srlf.org"), saisie=unique("+100 % au masque à réservoir", "2 L/min aux lunettes", "Air pressurisé", "28 % au Venturi")))

# --- questions nouvelles v70, lot 10 ---
C(Carte("v70-359-44", "359-11", "imagerie", "Détresse respiratoire néonatale", "unique", 7,
    "Nouveau-né : clartés digestives dans le thorax gauche, quel diagnostic ?",
    ["Hernie diaphragmatique"],
    ["Abdomen plat", "Pas de masque"],
    "Imagerie",
    "Hypoplasie pulmonaire.",
    ("Société française de pédiatrie · Détresse respiratoire", "https://www.sfpediatrie.com"), saisie=unique("+Hernie diaphragmatique", "Pneumothorax", "Maladie des membranes hyalines", "Laryngomalacie")))
C(Carte("v70-359-45", "359-11", "imagerie", "Détresse respiratoire néonatale", "unique", 7,
    "Césarienne à terme, polypnée, scissures visibles : quel diagnostic ?",
    ["Retard de résorption"],
    ["Guérit en 24-72 h", "Bonne tolérance"],
    "Imagerie",
    "Tachypnée transitoire.",
    ("Société française de pédiatrie · Détresse respiratoire", "https://www.sfpediatrie.com"), saisie=unique("+Retard de résorption", "Inhalation méconiale", "Pneumothorax", "Mucoviscidose")))
C(Carte("v70-359-46", "359-12", "imagerie", "Détresse respiratoire du nourrisson", "unique", 7,
    "Pneumonie du nourrisson avec bulles et épanchement : quel germe ?",
    ["Staphylocoque doré"],
    ["Toxine de Panton-Valentine", "Pneumatocèles"],
    "Microbiologie",
    "Réanimation.",
    ("Société française de pédiatrie · Détresse respiratoire", "https://www.sfpediatrie.com"), saisie=unique("+Staphylocoque doré", "VRS", "Mycoplasme", "Coqueluche")))
